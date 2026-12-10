"""Register reviewed advanced lessons; never publishes a missing source or draft.

This is a content publication tool, not a frontend integration. Python blocks
marked ``python optional`` are syntax checked, explicitly not execution evidence.
"""
import ast
import json
import re
from pathlib import Path
from assessment_utils import add_choices

ROOT = Path(__file__).resolve().parents[1]
OWNED = {'deep-learning', 'nlp-generative', 'specialized', 'software-engineering', 'mlops', 'portfolio'}
EXISTING = {'deep-learning-backpropagation-and-chain-rule', 'nlp-generative-rag-evaluation', 'mlops-model-serialization'}


def publish():
    from staged_content_guard import refuse_legacy_write
    refuse_legacy_write(ROOT)
    manifest = json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))
    examples, exercises, quizzes, records = [], [], [], []
    changed_tracks=[]
    taxonomy = (ROOT/'taxonomy.md').read_text(encoding='utf-8')
    for track in manifest['tracks']:
        if track['id'] not in OWNED:
            continue
        changed = False
        for module in track['modules']:
            for lesson in module['lessons']:
                path = ROOT/lesson['path']
                if lesson['id'] in EXISTING or not path.exists():
                    continue
                text = path.read_text(encoding='utf-8')
                assert '\nstatus: published\n' in text, 'source must be reviewed for publication'
                sections = dict(re.findall(r'^## ([^\n]+)\n(.*?)(?=^## |\Z)', text, re.M|re.S))
                prefix = lesson['id']
                assert f'`{prefix}-apply`' in sections['Learning objectives']
                blocks = re.findall(r'```python\n(.*?)\n```', text, re.S)
                assert blocks, 'a published lesson needs an executed CPU example'
                for i, code in enumerate(blocks, 1):
                    ast.parse(code)
                    assert re.search(r'\bassert\s|\bassert_(?:allclose|array_equal)\(',code), 'independent result check required'
                    examples.append(dict(id=f'{prefix}-check-{i}',lesson=prefix,code=code,stdout='',dependencies=['numpy','scipy','scikit-learn']))
                optional = re.findall(r'```python optional\n(.*?)\n```',text,re.S)
                for code in optional:
                    ast.parse(code)
                for suffix, heading, kind in [('coding','Coding exercises','coding'),('math','Mathematical exercises','mathematical'),('quiz','Quiz with answer explanations','mcq')]:
                    body = sections[heading].strip()
                    match = re.search(r'Answer(?: ([ABC]))?[:.]',body)
                    assert match, f'missing worked solution {prefix}/{heading}'
                    answer = body[match.end():].strip()
                    item = dict(id=f'{prefix}-{suffix}',lesson=prefix,type=kind,prompt=body[:match.start()].strip(),answer=answer,explanation=answer,difficulty='intermediate' if kind!='mathematical' else 'advanced',learningObjective=f'{prefix}-apply')
                    if kind=='mcq':
                        add_choices(item,match.group(1))
                    (quizzes if kind=='mcq' else exercises).append(item)
                lesson['status']='published'
                lesson['estimatedMinutes']=120
                changed = True
                taxonomy = re.sub(rf'(`{re.escape(prefix)}`[^\n]*\()(planned|draft)(\))',r'\g<1>published\3',taxonomy)
                records.append(dict(id=prefix,path=lesson['path'],cpuBlocks=len(blocks),optionalFrameworkBlocks=len(optional)))
        if changed:
            changed_tracks.append(track)
    # Do not write partial mirrors when a later source fails preflight.
    for track in changed_tracks:
        write(ROOT/'tracks'/f"{track['id']}.json",track)
    write(ROOT/'manifest.json',manifest)
    (ROOT/'taxonomy.md').write_text(taxonomy,encoding='utf-8',newline='\n')
    for name, data in [('advanced-examples',examples),('advanced-exercises',exercises),('advanced-topic',quizzes)]:
        write(ROOT/'quizzes'/f'{name}.json',data)
    write(ROOT/'references'/'advanced-publication.json',dict(schemaVersion='1.0.0',baseline='5d35571',lessons=records))
    assemblies_path=ROOT/'quizzes'/'assessments.json'
    assemblies=json.loads(assemblies_path.read_text(encoding='utf-8'))
    assemblies['assessments']=[a for a in assemblies['assessments'] if not a['id'].startswith('advanced-track-')]
    for track in manifest['tracks']:
        if track['id'] not in OWNED:
            continue
        lids={l['id'] for m in track['modules'] for l in m['lessons']}
        selected=[q['id'] for q in quizzes if q['lesson'] in lids][:5]
        selected += [q['id'] for q in exercises if q['lesson'] in lids and q['type']=='coding'][:3]
        selected += [q['id'] for q in exercises if q['lesson'] in lids and q['type']=='mathematical'][:2]
        if selected:
            assemblies['assessments'].append(dict(id='advanced-track-'+track['id'],title=track['title']+' applied assessment',type='module',status='published',durationMinutes=90,questionIds=selected,passPercent=70,policy='First attempt without worked solutions. Explain corrections; coding tasks require boundary checks. Suggested 70% plus repair of critical input failures; practice, not a validated credential.'))
    write(assemblies_path,assemblies)
    print(f'Registered {len(records)} advanced lessons, {len(examples)} executable checks, {len(exercises)+len(quizzes)} worked assessment items.')


def write(path,data):
    path.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8',newline='\n')


if __name__=='__main__':
    publish()
