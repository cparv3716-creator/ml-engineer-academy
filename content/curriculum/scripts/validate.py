"""Validate metadata and execute trusted curriculum examples. Never use on uploads."""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = ['Introduction', 'Learning objectives', 'Prerequisites', 'Why the concept exists', 'Real-world motivation', 'Intuitive explanation', 'Detailed theory', 'Mathematical formulation', 'Explanation of every symbol', 'Step-by-step derivation', 'Solved numerical example', 'Python implementation from scratch', 'NumPy implementation', 'Professional library implementation', 'Output interpretation', 'Visualization', 'Practical implications', 'Assumptions', 'Advantages', 'Limitations', 'Common mistakes', 'Comparison with alternatives', 'Coding exercises', 'Mathematical exercises', 'Quiz with answer explanations', 'Real-world mini-project', 'Interview questions', 'Revision summary', 'Further reading']


def check_manifest(manifest, root=ROOT):
    schema = json.loads((ROOT/'schema.json').read_text(encoding='utf-8'))
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(manifest)
    nodes, all_ids, paths = {}, set(), set()
    assert [t['order'] for t in manifest['tracks']] == list(range(18)), 'track order'
    for t in manifest['tracks']:
        assert t['id'] not in all_ids, f"duplicate ID {t['id']}"
        all_ids.add(t['id'])
        assert [m['order'] for m in t['modules']] == list(range(1, len(t['modules'])+1)), 'module order'
        for m in t['modules']:
            assert m['id'] not in all_ids, f"duplicate ID {m['id']}"
            all_ids.add(m['id'])
            for l in m['lessons']:
                assert l['id'] not in all_ids, f"duplicate ID {l['id']}"
                all_ids.add(l['id']); nodes[l['id']] = l
                assert l['id'] == l['slug'], f"slug mismatch {l['id']}"
                assert l['path'] not in paths, 'duplicate path'
                paths.add(l['path'])
                path = (root/l['path']).resolve()
                assert path.is_relative_to(root.resolve()), 'path escapes root'
                if l['status'] in ('draft', 'published'):
                    assert path.is_file(), f"missing authored file {l['id']}"
                if l['status'] == 'published':
                    text = path.read_text(encoding='utf-8')
                    assert f"id: {l['id']}" in text and 'status: published' in text, 'frontmatter mismatch'
                    assert text.startswith('---\n') and '\n# ' in text, 'missing title'
                    headings = re.findall(r'^## (.+)$', text, flags=re.M)
                    assert headings == SECTIONS, f"lesson structure {l['id']}"
                    assert len(text.split()) >= 650, f"short published lesson {l['id']}"
                    assert '```python\n' in text, f"no executable example {l['id']}"
    visiting, visited = set(), set()
    def visit(lid):
        assert lid in nodes, f'unknown prerequisite {lid}'
        assert lid not in visiting, f'prerequisite cycle at {lid}'
        if lid in visited:
            return
        visiting.add(lid)
        for parent in nodes[lid]['prerequisites']:
            visit(parent)
        visiting.remove(lid); visited.add(lid)
    for lid in nodes:
        visit(lid)
    return nodes


def validate(execute=False):
    manifest = json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))
    nodes = check_manifest(manifest)
    graph = json.loads((ROOT/'prerequisites.json').read_text(encoding='utf-8'))
    assert graph == {lid:l['prerequisites'] for lid,l in nodes.items()}, 'stale graph'
    for t in manifest['tracks']:
        assert json.loads((ROOT/'tracks'/f"{t['id']}.json").read_text(encoding='utf-8')) == t, 'stale track mirror'
    ids, questions, exercises, executed, example_lessons = set(), 0, 0, 0, set()
    for file in sorted((ROOT/'quizzes').glob('*.json')):
        data = json.loads(file.read_text(encoding='utf-8'))
        if not isinstance(data, list):
            continue
        for item in data:
            assert item['id'] not in ids, f"duplicate assessment/example ID {item['id']}"
            ids.add(item['id']); assert item['lesson'] in nodes, 'unknown related lesson'
            if 'code' in item:
                lesson_text = (ROOT/nodes[item['lesson']]['path']).read_text(encoding='utf-8')
                assert item['code'] in lesson_text, 'example drift from lesson'
                example_lessons.add(item['lesson'])
                if execute:
                    result = subprocess.run([sys.executable, '-I', '-c', item['code']], cwd=ROOT, capture_output=True, text=True, encoding='utf-8', timeout=30)
                    assert result.returncode == 0, f"{item['id']}: {result.stderr}"
                    assert result.stdout == item['stdout'], f"{item['id']}: expected {item['stdout']!r}, got {result.stdout!r}"
                    executed += 1
            else:
                for key in ('prompt','answer','explanation','difficulty','learningObjective'):
                    assert item.get(key), f'missing assessment field {key}'
                assert item['difficulty'] in ('beginner','intermediate','advanced')
                assert nodes[item['lesson']]['status'] == 'published', 'assessment references unfinished lesson'
                lesson_text = (ROOT/nodes[item['lesson']]['path']).read_text(encoding='utf-8')
                assert item['learningObjective'] in lesson_text, 'unknown learning objective'
                if item['type'] in ('coding','debugging','mathematical'):
                    exercises += 1
                else:
                    questions += 1
    published = [l for l in nodes.values() if l['status']=='published']
    assert {l['id'] for l in published} <= example_lessons, 'published lesson missing execution check'
    report = dict(tracks=len(manifest['tracks']), modules=sum(len(t['modules']) for t in manifest['tracks']), lessons=len(nodes), planned=sum(l['status']=='planned' for l in nodes.values()), draft=sum(l['status']=='draft' for l in nodes.values()), published=len(published), exercises=exercises, quizQuestions=questions, examplesExecuted=executed)
    print(json.dumps(report,indent=2))
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--execute', action='store_true', help='Run repository-authored trusted code blocks locally (not a sandbox).')
    args = parser.parse_args()
    validate(args.execute)
