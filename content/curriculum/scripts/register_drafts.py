"""Register reviewed draft sources without changing any catalog status."""
import json
import re
from build_catalog import ROOT
from assessment_utils import add_choices

DRAFTS = {
    'python-lambda': ('python-lambda-apply',90),
    'python-recursion': ('python-recursion-apply',120),
    'python-modules-and-packages': ('python-modules-apply',120),
    'python-exception-handling': ('python-exceptions-apply',120),
    'python-file-handling-and-context-managers': ('python-files-apply',120),
    'python-iterables-and-iterators': ('python-iterators-apply',120),
    'python-generators': ('python-generators-apply',120),
    'data-tools-broadcasting-and-vectorization': ('broadcasting-apply',120),
    'data-tools-merge-join-and-concat': ('pandas-joins-apply',120),
    'data-tools-sql': ('sql-analysis-apply',150),
}


def register_drafts():
    manifest = json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))
    nodes = {l['id']:l for t in manifest['tracks'] for m in t['modules'] for l in m['lessons']}
    records, examples, questions = [], [], []
    for lid,(objective,minutes) in DRAFTS.items():
        if nodes[lid]['status'] == 'published':
            continue  # Retain the editorial source, but retire its draft listing.
        if nodes[lid]['status'] != 'planned':
            raise ValueError(f'Draft source cannot silently promote or replace {lid}')
        path = f'drafts/lessons/{lid}.mdx'
        text = (ROOT/path).read_text(encoding='utf-8')
        ids = ', '.join(f'`{p}`' for p in nodes[lid]['prerequisites']) or 'none'
        text = re.sub(r'Required lesson IDs: [^\n]+',lambda _:f'Required lesson IDs: {ids}.',text,count=1)
        (ROOT/path).write_text(text,encoding='utf-8',newline='\n')
        records.append(dict(id=lid,status='draft',path=path,learningObjective=objective,
            estimatedMinutes=minutes,prerequisites=nodes[lid]['prerequisites']))
        for i,code in enumerate(re.findall(r'```python\n(.*?)\n```',text,re.S),1):
            examples.append(dict(id=f'draft-{lid}-example-{i}',lesson=lid,code=code,stdout=''))
        sections = dict(re.findall(r'^## ([^\n]+)\n(.*?)(?=^## |\Z)',text,re.M|re.S))
        for kind,heading in [('coding','Coding exercises'),('mathematical','Mathematical exercises'),('mcq','Quiz with answer explanations')]:
            body = sections[heading].strip()
            answer = re.search(r'Answer(?: ([ABC]))?[:.]',body)
            if not answer:
                raise ValueError(f'Missing worked draft answer: {lid}, {heading}')
            explanation = body[answer.end():].strip()
            question = dict(id=f'draft-{lid}-{kind}',lesson=lid,type=kind,
                prompt=body[:answer.start()].strip(),answer=((answer.group(1)+'. ') if answer.group(1) else '')+explanation,
                explanation=explanation,difficulty='intermediate',learningObjective=objective)
            if kind == 'mcq':
                add_choices(question,answer.group(1))
            questions.append(question)
    for name,data in [('index.json',dict(schemaVersion='1.0.0',drafts=records)),('examples.json',examples),('assessments.json',questions)]:
        (ROOT/'drafts'/name).write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8',newline='\n')


if __name__ == '__main__':
    register_drafts()
