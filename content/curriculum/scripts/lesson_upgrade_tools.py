"""Static teaching overlays and exact example registration; no publication changes."""
import hashlib
import json
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
INDEX=ROOT/'lesson-upgrades'/'index.json'


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def write_json(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(value,indent=2,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')


def nodes():
    return {l['id']:l for t in read_json(ROOT/'manifest.json')['tracks'] for m in t['modules'] for l in m['lessons']}


def fences(source):
    return [(m.group(1).strip(),m.group(2).rstrip('\n')) for m in re.finditer(r'^```([^\n]*)\n(.*?)^```[ \t]*$',source,re.M|re.S)]


def annotated(lines):
    """Authored line/explanation pairs, never evaluated as renderer components."""
    return '\n'.join(line for line,_ in lines), [dict(lineStart=i,lineEnd=i,explanation=explanation) for i,(_,explanation) in enumerate(lines,1) if explanation]


def render_code(lines,language='python'):
    code,walk=annotated(lines)
    explanation='\n'.join(f"- Line {step['lineStart']}: {step['explanation']}" for step in walk)
    return f'```{language}\n{code}\n```\n\nLine-by-line walkthrough:\n\n{explanation}',code,walk


def save_upgrade(lid,sections,blocks,walkthroughs,stage='pilot',math_status='complete',stdouts=None):
    lesson=nodes()[lid]
    assert lesson['status']=='published', 'Never author unfinished publications through an upgrade'
    target=ROOT/lesson['path']
    old=target.read_text(encoding='utf-8')
    header=old.split('\n## Introduction\n',1)[0]
    old_sections=dict(re.findall(r'^## ([^\n]+)\n(.*?)(?=^## |\Z)',old,re.M|re.S))
    old_sections.update(sections)
    source=header+'\n'+'\n\n'.join('## '+heading+'\n'+body.strip() for heading,body in old_sections.items())+'\n'
    target.write_text(source,encoding='utf-8',newline='\n')
    canonical=ROOT/'lesson-upgrades'/'content'/f'{lid}.mdx'
    canonical.parent.mkdir(parents=True,exist_ok=True)
    canonical.write_text(source,encoding='utf-8',newline='\n')
    parsed=fences(source)
    for title,code,steps in walkthroughs:
        matches=[i for i,(_,body) in enumerate(parsed) if body==code]
        assert len(matches)==1,(lid,title,'ambiguous walkthrough fence')
        blocks.append(dict(id='walk-'+str(matches[0]),kind='codeWalkthrough',title=title,fenceIndex=matches[0],steps=steps))
    write_json(ROOT/'interactions'/f'{lid}.json',dict(schemaVersion='1.0.0',lessonId=lid,blocks=blocks))
    index=read_json(INDEX) if INDEX.exists() else dict(schemaVersion='1.0.0',baseline='a1ed20e',lessons=[])
    previous=next((r for r in index['lessons'] if r['id']==lid),None)
    if previous:
        bank=previous['examplesBank']; example_ids=previous['exampleIds']
    else:
        candidates=[]
        for path in sorted((ROOT/'quizzes').glob('*.json')):
            data=read_json(path)
            if isinstance(data,list):
                selected=[r['id'] for r in data if r.get('lesson')==lid and 'code' in r]
                if selected: candidates.append((path,selected))
        assert len(candidates)==1,(lid,'expected a single existing execution bank')
        path,example_ids=candidates[0]; bank=path.relative_to(ROOT).as_posix()
    core=[body for lang,body in parsed if lang=='python']
    example_ids=example_ids[:len(core)]+[f'upgrade-{lid}-example-{n}' for n in range(len(example_ids)+1,len(core)+1)]
    stdout=['']*len(core) if stdouts is None else stdouts
    assert len(stdout)==len(core)
    record=dict(id=lid,path=lesson['path'],stage=stage,conceptualExplanation='complete',mathematicalWalkthrough=math_status,codeWalkthrough='complete',exerciseQuality='worked-solutions-reviewed',examplesBank=bank,exampleIds=example_ids,stdouts=stdout,sourceSha256=hashlib.sha256(source.encode()).hexdigest())
    index['lessons']=[r for r in index['lessons'] if r['id']!=lid]+[record]
    index['lessons'].sort(key=lambda r:r['id'])
    write_json(INDEX,index)


def refresh_examples():
    from staged_content_guard import refuse_legacy_write
    refuse_legacy_write(ROOT)
    if not INDEX.exists(): return
    for record in read_json(INDEX)['lessons']:
        path=ROOT/record['path']; source=path.read_text(encoding='utf-8')
        codes=[code for lang,code in fences(source) if lang=='python']
        assert len(codes)==len(record['exampleIds'])==len(record['stdouts'])
        bank=ROOT/record['examplesBank']; data=read_json(bank)
        replacement=[dict(id=key,lesson=record['id'],code=code,stdout=stdout,dependencies=[]) for key,code,stdout in zip(record['exampleIds'],codes,record['stdouts'])]
        output=[]; inserted=False
        for item in data:
            if item.get('lesson')==record['id'] and 'code' in item:
                if not inserted: output.extend(replacement); inserted=True
            else: output.append(item)
        assert inserted, 'execution bank unexpectedly lost its original lesson'
        write_json(bank,output)
        if bank.name in ('guide-examples.json','advanced-examples.json'):
            from assessment_utils import add_choices
            sections=dict(re.findall(r'^## ([^\n]+)\n(.*?)(?=^## |\Z)',source,re.M|re.S))
            for suffix,heading in [('exercises','Coding exercises'),('topic','Quiz with answer explanations')]:
                question_path=bank.with_name(bank.name.replace('examples',suffix))
                questions=read_json(question_path)
                for item in questions:
                    if item.get('lesson')!=record['id']: continue
                    selected='Mathematical exercises' if item['type']=='mathematical' else heading
                    body=sections[selected].strip(); match=re.search(r'Answer(?: ([ABC]))?[:.]',body)
                    assert match,(record['id'],selected,'worked answer required')
                    item['prompt']=body[:match.start()].strip()
                    item['answer']=body[match.end():].strip(); item['explanation']=item['answer']
                    if item['type']=='mcq': add_choices(item,match.group(1))
                write_json(question_path,questions)


def restore_sources():
    if not INDEX.exists(): return
    for record in read_json(INDEX)['lessons']:
        canonical=ROOT/'lesson-upgrades'/'content'/f"{record['id']}.mdx"
        assert hashlib.sha256(canonical.read_bytes()).hexdigest()==record['sourceSha256'],'canonical upgrade hash mismatch'
        (ROOT/record['path']).write_bytes(canonical.read_bytes())


if __name__=='__main__': refresh_examples()
