"""Small static lesson compositor; topic-specific teaching lives in batch sources."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]


def author(track, slug, **s):
    lid = f'{track}-{slug}'
    manifest = json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))
    lesson = next(l for t in manifest['tracks'] for m in t['modules'] for l in m['lessons'] if l['id']==lid)
    parents = ', '.join(f'`{p}`' for p in lesson['prerequisites']) or 'none'
    sections = [
        ('Introduction',s['intro']),
        ('Learning objectives',f"- `{lid}-apply`: {s['objective']}\n- Reproduce the worked example, check its assumptions, and explain a failure case before applying the method to new data."),
        ('Prerequisites',f'Required lesson IDs: {parents}.\n\n'+s.get('prereq','Read the linked foundations first. The core lab uses small, explicitly synthetic inputs on a CPU, with no dataset download or paid service. Shapes, labels and expected values are stated in the example.')),
        ('Why the concept exists',s['why']),
        ('Real-world motivation',s['use']),
        ('Intuitive explanation',s['intuition']),
        ('Detailed theory',s['theory']),
        ('Mathematical formulation',s['math']),
        ('Explanation of every symbol',s['symbols']),
        ('Step-by-step derivation',s['derive']),
        ('Solved numerical example',s['numeric']),
        ('Python implementation from scratch','The assertions are independent checks of the worked calculation. Successful execution is silent.\n\n```python\n'+s['code'].strip()+'\n```'),
        ('NumPy implementation',s.get('numpy_note','The array version makes the batch or state dimensions explicit; check the result rather than relying on broadcasting to choose the intended computation.')+'\n\n```python\n'+s['numpy'].strip()+'\n```'),
        ('Professional library implementation',s['framework']),
        ('Output interpretation',s['output']),
        ('Visualization','```text\n'+s['visual']+'\n```\n\n'+s.get('visual_note','Trace one observation through these stages. Write the value or shape at each arrow; the diagram describes the computation, not a deployed service.')),
        ('Practical implications',s['practical']),
        ('Assumptions',s['assumptions']),
        ('Advantages',s['advantages']),
        ('Limitations',s['limits']),
        ('Common mistakes',s['mistakes']),
        ('Comparison with alternatives',s['compare']),
        ('Coding exercises',s['exercise']),
        ('Mathematical exercises',s['problem']),
        ('Quiz with answer explanations',s['quiz']),
        ('Real-world mini-project',s['project']),
        ('Interview questions',s['interview']),
        ('Revision summary',s['summary']),
        ('Further reading','\n'.join(f'- [{title}]({url}).' for title,url in s['refs'])),
    ]
    title=s['title']
    source=f'---\nid: {lid}\ntitle: {json.dumps(title)}\nstatus: published\n---\n\n# {title}\n\n'+'\n\n'.join(f'## {heading}\n{body}' for heading,body in sections)+'\n'
    assert len(source.split()) >= 650, (lid,len(source.split()))
    path=ROOT/lesson['path']; path.parent.mkdir(exist_ok=True,parents=True)
    path.write_text(source,encoding='utf-8',newline='\n')


def torch_example(description,code):
    return description+'\n\nCPU PyTorch example; install the CPU build in an isolated environment. This block is included in the executable checks.\n\n```python\n'+code.strip()+'\n```'


def optional_example(description,code):
    return description+'\n\nOptional framework example: requires the named package. Syntax is checked, but execution is not claimed unless the batch evidence explicitly records it. No pretrained weights are downloaded by this snippet.\n\n```python optional\n'+code.strip()+'\n```'
