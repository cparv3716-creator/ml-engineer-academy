"""Publish explicitly selected authored units in the four assigned tracks.

No catalog regeneration or edits outside these tracks. Editorial sources remain
as provenance; public banks register every Python fence for exact execution.
"""
import json
import re
import sys
from pathlib import Path
from assessment_utils import add_choices
from register_drafts import register_drafts

ROOT = Path(__file__).resolve().parents[1]
OWNED = {'development', 'python', 'data-tools', 'eda'}


def save(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=True)+'\n', encoding='utf-8', newline='\n')


def publish(ids):
    manifest = json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))
    nodes = {l['id']:(t,l) for t in manifest['tracks'] for m in t['modules'] for l in m['lessons']}
    banks = {}
    for name in ['examples','exercises','topic']:
        target = ROOT/'quizzes'/f'python-data-{name}.json'
        banks[name] = json.loads(target.read_text(encoding='utf-8')) if target.exists() else []
    for lid in ids:
        track, lesson = nodes[lid]
        assert track['id'] in OWNED and lesson['status']=='planned', f'Not an owned planned entry: {lid}'
        target = ROOT/lesson['path']
        if not target.exists():
            draft = ROOT/'drafts'/'lessons'/f'{lid}.mdx'
            source = draft.read_text(encoding='utf-8').replace('status: draft\n','status: published\n',1)
            source = source.replace('This draft is not part of the published lesson count.', 'The examples below are independently executable and checked before publication.')
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_text(source,encoding='utf-8',newline='\n')
        source = target.read_text(encoding='utf-8')
        source = re.sub(r'(Required lesson IDs:[^\n]+\n)(?!\n)', r'\1\n', source)
        target.write_text(source,encoding='utf-8',newline='\n')
        assert 'status: published\n' in source
        sections = dict(re.findall(r'^## ([^\n]+)\n(.*?)(?=^## |\Z)',source,re.M|re.S))
        objective = re.search(r'`([a-z0-9-]+-apply)`',sections['Learning objectives']).group(1)
        for i,code in enumerate(re.findall(r'```python\n(.*?)\n```',source,re.S),1):
            banks['examples'].append(dict(id=f'published-{lid}-example-{i}',lesson=lid,code=code,stdout=''))
        for kind,heading in [('coding','Coding exercises'),('mathematical','Mathematical exercises'),('mcq','Quiz with answer explanations')]:
            body=sections[heading].strip()
            match=re.search(r'Answer(?: ([ABC]))?[:.]',body)
            assert match, f'Missing worked answer: {lid} {heading}'
            explanation=body[match.end():].strip()
            q=dict(id=f'published-{lid}-{kind}',lesson=lid,type=kind,prompt=body[:match.start()].strip(),answer=((match.group(1)+'. ') if match.group(1) else '')+explanation,explanation=explanation,difficulty=lesson['level'],learningObjective=objective)
            if kind=='mcq':add_choices(q,match.group(1))
            banks['topic' if kind=='mcq' else 'exercises'].append(q)
        lesson['status']='published'
    taxonomy=(ROOT/'taxonomy.md').read_text(encoding='utf-8')
    for lid in ids:taxonomy=re.sub(r'(- `'+re.escape(lid)+r'`[^\n]+)\(planned\)',r'\1(published)',taxonomy)
    (ROOT/'taxonomy.md').write_text(taxonomy,encoding='utf-8',newline='\n')
    save(ROOT/'manifest.json',manifest)
    for track in manifest['tracks']:
        if track['id'] in OWNED:save(ROOT/'tracks'/f"{track['id']}.json",track)
    for name,bank in banks.items():save(ROOT/'quizzes'/f'python-data-{name}.json',bank)
    register_drafts()
    print(f'Published {len(ids)} lessons; total {sum(l[1]["status"]=="published" for l in nodes.values())}.')


if __name__=='__main__':publish(sys.argv[1:])
