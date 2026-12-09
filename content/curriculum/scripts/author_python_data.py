"""Render reviewed lesson records; no fabricated benchmarks or network examples.

Records are topic-specific explanations, executable solutions and hand-worked
reasoning. Existing published files are never overwritten.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def author(record):
    manifest=json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))
    lesson=next(l for t in manifest['tracks'] for m in t['modules'] for l in m['lessons'] if l['id']==record['id'])
    target=ROOT/lesson['path']
    assert lesson['status']=='planned' and not target.exists(), 'Preserve existing authored content'
    r=record
    objective=r['id']+'-apply'
    parents=', '.join(f'`{p}`' for p in lesson['prerequisites']) or 'none'
    code=lambda source:'```python\n'+source.strip()+'\n```'
    sections=[
        ('Introduction',r['intro']),
        ('Learning objectives',f"- `{objective}`: {r['objective']}\n- Predict the checked results before execution; explain why the boundary case differs from the ordinary case.\n- Choose an appropriate alternative and state the input assumptions."),
        ('Prerequisites',f'Required lesson IDs: {parents}.\n\n'+r.get('prereq','You need basic Python variables, functions, loops and collections. Read each example as a complete program; examples do not rely on notebook state from another lesson.')),
        ('Why the concept exists',r['why']),
        ('Real-world motivation',r['application']),
        ('Intuitive explanation',r['intuition']),
        ('Detailed theory',r['theory']),
        ('Mathematical formulation',r['math']),
        ('Explanation of every symbol',r['symbols']),
        ('Step-by-step derivation',r['walk']),
        ('Solved numerical example',r['numeric']),
        ('Python implementation from scratch','Start with a small, hand-checkable input. This complete block includes assertions that fail if the stated behavior changes.\n\n'+code(r['code'])),
        ('NumPy implementation',r.get('numpy','NumPy does not replace this Python language or workflow mechanism. Keep control and resource-management logic explicit; introduce arrays only when the data itself needs numerical vector operations. Wrapping this example in an array would not establish correctness or make its side effects safe.')),
        ('Professional library implementation',r['professional']+'\n\n'+code(r['library'])),
        ('Output interpretation',r['output']+'\n\nThe assertions finish silently on success. An AssertionError indicates a mismatch; silence is not a performance score. Each block is independently runnable with its stated dependencies. No external credentials, paid services or learner uploads are required.'),
        ('Visualization','Trace the small example on paper using this sequence:\n\n```text\n'+r['diagram']+'\n```\n\n'+r['walk']),
        ('Practical implications',r['practical']),
        ('Assumptions',r['assumptions']),
        ('Advantages',r['advantages']),
        ('Limitations',r['limitations']),
        ('Common mistakes',r['mistakes']),
        ('Comparison with alternatives',r['compare']),
        ('Coding exercises',r['exercise']+'\n\nAnswer: '+r['solution']+'\n\nRun this worked solution and then change one boundary input:\n\n'+code(r['solution_code'])),
        ('Mathematical exercises',r['math_exercise']+'\n\nAnswer: '+r['math_answer']),
        ('Quiz with answer explanations',r['quiz']+'\n\nAnswer '+r.get('correct','B')+'. '+r['quiz_explanation']),
        ('Real-world mini-project',r['project']+' Deliver the source, a reproducible input fixture, expected results and a short explanation of one rejected or ambiguous input. Separate observed results from assumptions; do not claim that a toy example proves production reliability.'),
        ('Interview questions',r['interview']),
        ('Revision summary',r['summary']),
        ('Further reading','\n'.join(f'- [{label}]({url}).' for label,url in r['references'])),
    ]
    title=r.get('title',lesson['title'])
    text=f'---\nid: {r["id"]}\ntitle: {json.dumps(title)}\nstatus: published\n---\n\n# {title}\n\n'+'\n\n'.join('## '+heading+'\n'+body for heading,body in sections)+'\n'
    assert len(text.split())>=650, f'Topic needs more explanation: {r["id"]}'
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(text,encoding='utf-8',newline='\n')


if __name__=='__main__':
    for filename in sys.argv[1:]:
        for record in json.loads(Path(filename).read_text(encoding='utf-8')):author(record)
