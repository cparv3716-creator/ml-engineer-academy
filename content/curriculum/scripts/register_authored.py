"""Register hand-authored guides and their assertion-based execution checks."""
import json
import re
from build_catalog import ROOT, build

GUIDES = {
    'data-tools-array-creation-dimensions-and-shape': ('numpy-shape', ['python-basic-problem-solving'], 180),
    'data-tools-series-dataframes-and-inspection': ('pandas-audit', ['data-tools-array-creation-dimensions-and-shape'], 210),
    'mathematics-limits-and-derivatives': ('derivatives', ['python-functions'], 120),
    'mathematics-conditional-probability-and-bayes-theorem': ('bayes', ['python-functions','python-sets'], 120),
    'eda-data-leakage': ('leakage', ['data-tools-series-dataframes-and-inspection'], 120),
    'supervised-simple-linear-regression': ('linear-regression', ['mathematics-limits-and-derivatives','eda-data-leakage'], 180),
    'deep-learning-backpropagation-and-chain-rule': ('backprop', ['supervised-simple-linear-regression'], 150),
    'nlp-generative-rag-evaluation': ('rag-eval', ['mathematics-conditional-probability-and-bayes-theorem','eda-data-leakage'], 150),
    'mlops-model-serialization': ('artifact', ['supervised-simple-linear-regression'], 120),
}


def register():
    manifest = build()
    examples, exercises, questions = [], [], []
    for t in manifest['tracks']:
        for m in t['modules']:
            for lesson in m['lessons']:
                if lesson['id'] not in GUIDES:
                    continue
                prefix, prereqs, minutes = GUIDES[lesson['id']]
                text = (ROOT/lesson['path']).read_text(encoding='utf-8')
                lesson.update(status='published', prerequisites=prereqs, estimatedMinutes=minutes)
                for i, code in enumerate(re.findall(r'```python\n(.*?)\n```', text, re.S), 1):
                    assert 'assert ' in code or 'assert_allclose(' in code, f"missing independent check {lesson['id']} block {i}"
                    examples.append(dict(id=f"{prefix}-example-{i}", lesson=lesson['id'], code=code, stdout='', dependencies=['numpy','pandas','scikit-learn','scipy']))
                sections = dict(re.findall(r'^## ([^\n]+)\n(.*?)(?=^## |\Z)', text, re.M|re.S))
                for suffix, heading, kind in [('coding','Coding exercises','coding'), ('math','Mathematical exercises','mathematical'), ('quiz','Quiz with answer explanations','mcq')]:
                    body = sections[heading].strip()
                    match = re.search(r'Answer(?: ([AB]))?[:.]', body)
                    if not match:
                        raise ValueError(f"Missing worked answer in {lesson['id']}: {heading}")
                    prompt = body[:match.start()]
                    answer = ((match.group(1) + '. ') if match.group(1) else '') + body[match.end():].strip()
                    item = dict(id=f'{prefix}-{suffix}', type=kind, prompt=prompt.strip(), answer=answer.strip(), explanation=answer.strip(), difficulty='intermediate' if suffix != 'math' else 'advanced', lesson=lesson['id'], learningObjective=prefix+'-apply')
                    (questions if suffix=='quiz' else exercises).append(item)
    for name, data in [('guide-examples.json',examples),('guide-exercises.json',exercises),('guide-topic.json',questions)]:
        (ROOT/'quizzes'/name).write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8', newline='\n')
    (ROOT/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8', newline='\n')
    build()


if __name__ == '__main__':
    register()
