"""Render reviewed, topic-specific author records; update only owned lesson entries.

Run a batch's author_*.py source to reproduce its MDX, scoped mirrors and banks.
This is for trusted educational authors, never learner submissions.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OWNED = {'mathematics', 'ml-foundations', 'preprocessing', 'dimensionality',
         'supervised', 'ensembles', 'unsupervised', 'evaluation'}


def publish(records):
    manifest_path = ROOT / 'manifest.json'
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    nodes = {l['id']: (t, l) for t in manifest['tracks'] for m in t['modules'] for l in m['lessons']}
    bank_path = ROOT / 'quizzes/math-ml-examples.json'
    quiz_path = ROOT / 'quizzes/math-ml-topic.json'
    exercise_path = ROOT / 'quizzes/math-ml-exercises.json'
    examples = json.loads(bank_path.read_text()) if bank_path.exists() else []
    questions = json.loads(quiz_path.read_text()) if quiz_path.exists() else []
    exercises = json.loads(exercise_path.read_text(encoding='utf-8')) if exercise_path.exists() else []
    selected = {r['id'] for r in records}
    examples = [x for x in examples if x['lesson'] not in selected]
    questions = [x for x in questions if x['lesson'] not in selected]
    exercises = [x for x in exercises if x['lesson'] not in selected]
    touched = set()
    for r in records:
        track, lesson = nodes[r['id']]
        assert track['id'] in OWNED
        objective = lesson['id'] + '-apply'
        parents = ', '.join(f'`{p}`' for p in lesson['prerequisites']) or 'none'
        sections = [
            ('Introduction', r['intro']),
            ('Learning objectives', f"- `{objective}`: {r['objective']}\n- Reproduce the worked calculation, check the implementation and identify its assumptions."),
            ('Prerequisites', f'Required lesson IDs: {parents}.\n\nFollow these concept dependencies rather than treating catalog display order as a proof of readiness.'),
            ('Why the concept exists', r['why']),
            ('Real-world motivation', r['application']),
            ('Intuitive explanation', r['intuition']),
            ('Detailed theory', r['theory']),
            ('Mathematical formulation', r['formula']),
            ('Explanation of every symbol', r['symbols']),
            ('Step-by-step derivation', r['derive']),
            ('Solved numerical example', r['numeric']),
            ('Python implementation from scratch', 'The small implementation exposes the operations rather than hiding them in an estimator. Assertions check independently calculated values or mathematical invariants.\n\n```python\n'+r['code'].strip()+'\n```'),
            ('NumPy implementation', r['numpy']),
            ('Professional library implementation', r['library_text']+'\n\n```python\n'+r['library'].strip()+'\n```'),
            ('Output interpretation', r['output']),
            ('Visualization', r['visual']),
            ('Practical implications', r['practice']),
            ('Assumptions', r['assumptions']),
            ('Advantages', r['advantages']),
            ('Limitations', r['limitations']),
            ('Common mistakes', r['mistakes']),
            ('Comparison with alternatives', r['comparison']),
            ('Coding exercises', r['exercise']),
            ('Mathematical exercises', r['math']),
            ('Quiz with answer explanations', f"{r['quiz'][0]}\n\nA: {r['quiz'][1]}\n\nB: {r['quiz'][2]}\n\nAnswer: {r['quiz'][3]}. {r['quiz'][4]}"),
            ('Real-world mini-project', r['project']),
            ('Interview questions', r['interview']),
            ('Revision summary', r['summary']),
            ('Further reading', '\n'.join(f'- [{label}]({url})' for label,url in r['references'])),
        ]
        text = f'---\nid: {lesson["id"]}\ntitle: {json.dumps(lesson["title"])}\nstatus: published\n---\n\n# {lesson["title"]}\n\n'
        text += '\n\n'.join(f'## {heading}\n' + ('' if heading == 'Prerequisites' else '\n') + body for heading,body in sections)+'\n'
        assert not any(ord(c) < 32 and c != '\n' for c in text), f'Control character in {lesson["id"]}'
        assert len(text.split()) >= 650, (lesson['id'], len(text.split()))
        path = ROOT / lesson['path']
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8', newline='\n')
        lesson['status'] = 'published'
        lesson['estimatedMinutes'] = r.get('minutes', 100)
        touched.add(track['id'])
        for i, code in enumerate((r['code'], r['library']), 1):
            examples.append(dict(id=f'{lesson["id"]}-checked-{i}', lesson=lesson['id'], code=code.strip(), stdout='', dependencies=['numpy','scipy','scikit-learn']))
        prompt,a,b,answer,explanation = r['quiz']
        options = [a,b]
        questions.append(dict(id=lesson['id']+'-concept-check', type='mcq', prompt=prompt,
            options=options, correctOption=0 if answer=='A' else 1,
            answer=options[0 if answer=='A' else 1], explanation=explanation,
            difficulty='intermediate', lesson=lesson['id'], learningObjective=objective))
        for field, kind in [('exercise', 'coding'), ('math', 'mathematical')]:
            prompt, answer = r[field].split('Answer:', 1)
            exercises.append(dict(id=lesson['id']+'-'+kind+'-practice', type=kind,
                prompt=prompt.strip(), answer=answer.strip(), explanation=answer.strip(),
                difficulty='intermediate', lesson=lesson['id'], learningObjective=objective))
    def write(path, data):
        path.write_text(json.dumps(data, indent=2)+'\n', encoding='utf-8', newline='\n')
    write(manifest_path, manifest)
    for track in manifest['tracks']:
        if track['id'] in touched:
            write(ROOT/'tracks'/f'{track["id"]}.json', track)
    write(bank_path, examples)
    write(quiz_path, questions)
    write(exercise_path, exercises)
    taxonomy = ROOT / 'taxonomy.md'
    source = taxonomy.read_text(encoding='utf-8')
    for lid in selected:
        lesson = nodes[lid][1]
        source = source.replace(f'`{lid}` — {lesson["title"]} (planned)', f'`{lid}` — {lesson["title"]} (published)')
    taxonomy.write_text(source, encoding='utf-8', newline='\n')
    print(f'Rendered {len(records)} lessons; validate before committing publication.')
