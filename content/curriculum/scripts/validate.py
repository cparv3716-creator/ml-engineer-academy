"""Validate metadata and execute trusted curriculum examples. Never use on uploads."""
import argparse
import json
import os
import queue
import re
import subprocess
import sys
import threading
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = ['Introduction', 'Learning objectives', 'Prerequisites', 'Why the concept exists', 'Real-world motivation', 'Intuitive explanation', 'Detailed theory', 'Mathematical formulation', 'Explanation of every symbol', 'Step-by-step derivation', 'Solved numerical example', 'Python implementation from scratch', 'NumPy implementation', 'Professional library implementation', 'Output interpretation', 'Visualization', 'Practical implications', 'Assumptions', 'Advantages', 'Limitations', 'Common mistakes', 'Comparison with alternatives', 'Coding exercises', 'Mathematical exercises', 'Quiz with answer explanations', 'Real-world mini-project', 'Interview questions', 'Revision summary', 'Further reading']


class ExampleRunner:
    """Reuse expensive imports but never share a fixture's global namespace."""
    def __init__(self, timeout=60):
        self.timeout = timeout
        self.responses = queue.Queue()
        environment = {**os.environ, 'OPENBLAS_NUM_THREADS':'1', 'OMP_NUM_THREADS':'1', 'MKL_NUM_THREADS':'1'}
        self.process = subprocess.Popen([sys.executable,'-I',str(ROOT/'scripts'/'example_worker.py')],
            cwd=ROOT,env=environment,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,
            text=True,encoding='utf-8',bufsize=1)
        def read():
            for line in self.process.stdout:
                self.responses.put(line)
            self.responses.put(None)
        self.reader = threading.Thread(target=read,daemon=True)
        self.reader.start()

    def __enter__(self):
        return self

    def run(self,item):
        self.process.stdin.write(json.dumps({'id':item['id'],'code':item['code']})+'\n')
        self.process.stdin.flush()
        try:
            line = self.responses.get(timeout=self.timeout)
        except queue.Empty as error:
            raise AssertionError(f"{item['id']}: exceeded {self.timeout}-second example limit") from error
        assert line is not None, f"{item['id']}: execution worker terminated unexpectedly"
        result = json.loads(line)
        assert result['id'] == item['id'], 'worker response mismatch'
        assert result['success'], f"{item['id']}: {result.get('error')}"
        return result

    def __exit__(self,*args):
        try:
            self.process.stdin.close()
        except BrokenPipeError:
            pass
        try:
            self.process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            self.process.kill()
            self.process.wait()
        self.reader.join(timeout=1)
        self.process.stdout.close()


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


def validate(execute=False, example_timeout=60):
    manifest = json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))
    nodes = check_manifest(manifest)
    graph = json.loads((ROOT/'prerequisites.json').read_text(encoding='utf-8'))
    assert graph == {lid:l['prerequisites'] for lid,l in nodes.items()}, 'stale graph'
    for t in manifest['tracks']:
        assert json.loads((ROOT/'tracks'/f"{t['id']}.json").read_text(encoding='utf-8')) == t, 'stale track mirror'
    ids, questions, exercises, executed, example_lessons = set(), 0, 0, 0, set()
    pending_examples = []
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
                pending_examples.append(item)
            else:
                for key in ('prompt','answer','explanation','difficulty','learningObjective'):
                    assert item.get(key), f'missing assessment field {key}'
                assert item['difficulty'] in ('beginner','intermediate','advanced')
                assert nodes[item['lesson']]['status'] == 'published', 'assessment references unfinished lesson'
                lesson_text = (ROOT/nodes[item['lesson']]['path']).read_text(encoding='utf-8')
                assert item['learningObjective'] in lesson_text, 'unknown learning objective'
                if item['type'] == 'mcq' and 'options' in item:
                    assert len(item['options']) >= 2 and len(set(item['options'])) == len(item['options']), 'invalid options'
                    assert 0 <= item['correctOption'] < len(item['options']), 'invalid correct option'
                    assert item['answer'] == item['options'][item['correctOption']], 'MCQ answer mismatch'
                if item['type'] in ('coding','debugging','mathematical'):
                    exercises += 1
                else:
                    questions += 1
    published = [l for l in nodes.values() if l['status']=='published']
    assert {l['id'] for l in published} <= example_lessons, 'published lesson missing execution check'
    assessments = json.loads((ROOT/'quizzes'/'assessments.json').read_text(encoding='utf-8'))['assessments']
    assert len({a['id'] for a in assessments}) == len(assessments), 'duplicate assessment ID'
    for assessment in assessments:
        assert assessment['status'] in ('planned','draft','published')
        assert set(assessment['questionIds']) <= ids, 'unknown assessment question'
        assert len(set(assessment['questionIds'])) == len(assessment['questionIds']), 'duplicate question in assessment'
        if assessment['status'] == 'published':
            assert assessment['questionIds'] and assessment['durationMinutes'] > 0, 'incomplete published assessment'
    projects = json.loads((ROOT/'projects'/'index.json').read_text(encoding='utf-8'))['projects']
    assert len({p['id'] for p in projects}) == len(projects), 'duplicate project ID'
    for project in projects:
        assert project['status'] in ('planned','draft','published')
        assert set(project['prerequisites']) <= set(nodes), 'unknown project prerequisite'
        path = (ROOT/project['path']).resolve()
        assert path.is_relative_to(ROOT.resolve()) and path.is_file(), 'invalid project path'
        if project['status'] == 'published':
            code = (ROOT/project['code']).resolve()
            assert code.is_relative_to(ROOT.resolve()) and code.is_file(), 'missing published project code'
        else:
            assert project['code'] is None, 'planned project must not imply a complete solution'
    videos = json.loads((ROOT/'references'/'campusx.json').read_text(encoding='utf-8'))['videos']
    for video in videos:
        assert video['titleVerified'] and video['title'] and video['verificationUrl'], 'unverified video title'
        assert re.fullmatch(r'[A-Za-z0-9_-]{11}',video['id']), 'invalid video ID'
        assert video['url'] == 'https://www.youtube.com/watch?v='+video['id'], 'video URL mismatch'
        assert set(video['lessonIds']) <= set(nodes), 'unknown video lesson'
    if execute:
        with ExampleRunner(example_timeout) as runner:
            for item in pending_examples:
                result = runner.run(item)
                assert result['stdout'] == item['stdout'], f"{item['id']}: expected {item['stdout']!r}, got {result['stdout']!r}"
                executed += 1
                print(f"PASS {item['id']}",flush=True)
    report = dict(tracks=len(manifest['tracks']), modules=sum(len(t['modules']) for t in manifest['tracks']), lessons=len(nodes), planned=sum(l['status']=='planned' for l in nodes.values()), draft=sum(l['status']=='draft' for l in nodes.values()), published=len(published), exercises=exercises, quizQuestions=questions, publishedAssessments=sum(a['status']=='published' for a in assessments), plannedAssessments=sum(a['status']=='planned' for a in assessments), publishedProjects=sum(p['status']=='published' for p in projects), plannedProjects=sum(p['status']=='planned' for p in projects), verifiedVideoTitles=len(videos), examplesExecuted=executed)
    print(json.dumps(report,indent=2))
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--execute', action='store_true', help='Run repository-authored trusted code blocks locally (not a sandbox).')
    parser.add_argument('--example-timeout', type=int, default=60, help='Per-example worker response limit in seconds, including library startup (1–300).')
    args = parser.parse_args()
    if not 1 <= args.example_timeout <= 300:
        parser.error('--example-timeout must be between 1 and 300')
    validate(args.execute, args.example_timeout)
