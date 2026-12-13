"""Validate metadata and execute trusted curriculum examples. Never use on uploads."""
import argparse
import json
import os
import queue
import re
import subprocess
import sys
import threading
from collections import Counter
from pathlib import Path
from prerequisite_policy import requirements
from assessment_utils import check_question
from lesson_structure import check_lesson_structure, code_not_applicable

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
        expected = item.get('expectedError')
        if expected is None:
            assert result['success'], f"{item['id']}: {result.get('error')}"
        else:
            assert isinstance(expected,dict) and set(expected)=={'type','message'}, 'intentional-error contract'
            assert not result['success'] and result.get('raised')==expected, f"{item['id']}: intentional error mismatch; expected {expected!r}, got {result.get('raised')!r}"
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
                assert l['path'] == f"lessons/{t['id']}/{l['slug']}.mdx", 'lesson path does not match track and slug'
                assert l['path'] not in paths, 'duplicate path'
                paths.add(l['path'])
                path = (root/l['path']).resolve()
                assert path.is_relative_to(root.resolve()), 'path escapes root'
                if l['status'] in ('draft', 'published'):
                    assert path.is_file(), f"missing authored file {l['id']}"
                if l['status'] == 'published':
                    text = path.read_text(encoding='utf-8')
                    check_lesson_structure(text, l, check_prerequisites=False)
                    assert '```python\n' in text or code_not_applicable(root, l, text), f"no executable example or reviewed conceptual exception {l['id']}"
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
    from validate_interactions import validate as validate_interaction_data
    interaction_report=validate_interaction_data()
    from validate_four_author_receipts import validate as validate_isolated_receipts
    validate_isolated_receipts()
    validate_isolated_receipts(prefix="chatgpt3", expected_count=63)
    manifest = json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))
    nodes = check_manifest(manifest)
    assert {lid:l['prerequisites'] for lid,l in nodes.items()} == requirements(manifest['tracks']), 'prerequisite policy drift'
    audit = json.loads((ROOT/'references'/'prerequisite-audit.json').read_text(encoding='utf-8'))
    assert audit['reviewedLessons']==len(nodes), 'incomplete prerequisite audit'
    assert {r['id']:r['after'] for r in audit['lessons']} == {lid:l['prerequisites'] for lid,l in nodes.items()}, 'stale prerequisite audit'
    assert sum(len(t['modules']) for t in manifest['tracks']) == 54, 'integration module count changed'
    assert len(nodes) == 285, 'integration lesson count changed'
    assert sum(l['status']=='published' for l in nodes.values()) >= 24, 'lost baseline publication'
    assert all(l['status'] in ('planned','draft','published') for l in nodes.values()), 'invalid publication state'
    publication_path = ROOT/'references'/'advanced-publication.json'
    if publication_path.exists():
        publication = json.loads(publication_path.read_text(encoding='utf-8'))
        advanced_tracks = {
            'deep-learning', 'nlp-generative', 'specialized',
            'software-engineering', 'mlops', 'portfolio'
        }
        advanced_nodes = [
            l for t in manifest['tracks']
            if t['id'] in advanced_tracks
            for m in t['modules'] for l in m['lessons']
        ]
        assert sum(l['status']=='published' for l in advanced_nodes) == 3+len(publication['lessons']), 'unregistered advanced publication'
    graph = json.loads((ROOT/'prerequisites.json').read_text(encoding='utf-8'))
    assert graph == {lid:l['prerequisites'] for lid,l in nodes.items()}, 'stale graph'
    for t in manifest['tracks']:
        assert json.loads((ROOT/'tracks'/f"{t['id']}.json").read_text(encoding='utf-8')) == t, 'stale track mirror'
    ids, questions, exercises, executed, example_lessons = set(), 0, 0, 0, set()
    pending_examples = []
    question_ids = set()
    for file in sorted((ROOT/'quizzes').glob('*.json')):
        data = json.loads(file.read_text(encoding='utf-8'))
        if not isinstance(data, list):
            continue
        for item in data:
            assert item['id'] not in ids, f"duplicate assessment/example ID {item['id']}"
            ids.add(item['id']); assert item['lesson'] in nodes, 'unknown related lesson'
            if 'code' in item:
                if item.get('expectedError') is not None:
                    expected = item['expectedError']
                    assert isinstance(expected,dict) and set(expected)=={'type','message'}, 'intentional-error contract'
                    assert isinstance(expected['type'],str) and re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*',expected['type']), 'intentional-error type'
                    assert isinstance(expected['message'],str) and expected['message'], 'intentional-error message'
                lesson_text = (ROOT/nodes[item['lesson']]['path']).read_text(encoding='utf-8')
                assert item['code'] in lesson_text, 'example drift from lesson'
                example_lessons.add(item['lesson'])
                pending_examples.append(item)
            else:
                assert nodes[item['lesson']]['status'] == 'published', 'assessment references unfinished lesson'
                lesson_text = (ROOT/nodes[item['lesson']]['path']).read_text(encoding='utf-8')
                check_question(item,lesson_text)
                question_ids.add(item['id'])
                if item['type'] in ('coding','debugging','mathematical'):
                    exercises += 1
                else:
                    questions += 1
    published = [l for l in nodes.values() if l['status']=='published']
    assert {l['id'] for l in published if not code_not_applicable(ROOT,l,(ROOT/l['path']).read_text(encoding='utf-8'))} <= example_lessons, 'published lesson missing execution check'
    for lesson in published:
        source = (ROOT/lesson['path']).read_text(encoding='utf-8')
        assert Counter(re.findall(r'```python\n(.*?)\n```',source,re.S)) == Counter(e['code'] for e in pending_examples if e['lesson']==lesson['id']), 'unregistered Python block'
        parents = ', '.join(f'`{p}`' for p in lesson['prerequisites']) or 'none'
        assert f'Required lesson IDs: {parents}.' in source, 'visible prerequisite drift'
    assessments = json.loads((ROOT/'quizzes'/'assessments.json').read_text(encoding='utf-8'))['assessments']
    assert len({a['id'] for a in assessments}) == len(assessments), 'duplicate assessment ID'
    for assessment in assessments:
        assert assessment['status'] in ('planned','draft','published')
        assert set(assessment['questionIds']) <= question_ids, 'unknown assessment question (examples are not questions)'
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
    published_examples = len(pending_examples)
    draft_examples, draft_questions, draft_count = check_drafts(nodes)
    pending_examples.extend(draft_examples)
    if execute:
        assert not (ROOT/'references/four-author-staging.json').exists(), 'Specialist staging forbids host execution. Rerun execute_four_author_candidates.py in the isolated Docker environment; validate.py checks source-bound receipts separately.'
        with ExampleRunner(example_timeout) as runner:
            for item in pending_examples:
                result = runner.run(item)
                assert result['stdout'] == item['stdout'], f"{item['id']}: expected {item['stdout']!r}, got {result['stdout']!r}"
                executed += 1
                print(f"PASS {item['id']}",flush=True)
    report = dict(tracks=len(manifest['tracks']), modules=sum(len(t['modules']) for t in manifest['tracks']), lessons=len(nodes), planned=sum(l['status']=='planned' for l in nodes.values()), draft=sum(l['status']=='draft' for l in nodes.values()), published=len(published), exercises=exercises, quizQuestions=questions, publishedAssessments=sum(a['status']=='published' for a in assessments), plannedAssessments=sum(a['status']=='planned' for a in assessments), publishedProjects=sum(p['status']=='published' for p in projects), plannedProjects=sum(p['status']=='planned' for p in projects), verifiedVideoTitles=len(videos), examplesExecuted=executed, publishedExampleBlocks=published_examples,editorialDrafts=draft_count,draftQuestionItems=draft_questions,draftExampleBlocks=len(draft_examples))
    print(json.dumps(report,indent=2))
    return report


def check_drafts(nodes):
    index = json.loads((ROOT/'drafts'/'index.json').read_text(encoding='utf-8'))
    assert index['schemaVersion'] == '1.0.0', 'draft schema version'
    drafts = index['drafts']
    assert len({d['id'] for d in drafts}) == len(drafts), 'duplicate draft ID'
    examples = json.loads((ROOT/'drafts'/'examples.json').read_text(encoding='utf-8'))
    questions = json.loads((ROOT/'drafts'/'assessments.json').read_text(encoding='utf-8'))
    assert len({x['id'] for x in examples+questions}) == len(examples+questions), 'duplicate draft item ID'
    source_by_id = {}
    for draft in drafts:
        assert draft['id'] in nodes and nodes[draft['id']]['status']=='planned', 'draft changed catalog availability'
        assert draft['status']=='draft', 'invalid editorial draft status'
        assert draft['path']==f"drafts/lessons/{draft['id']}.mdx", 'invalid draft path'
        assert draft['prerequisites']==nodes[draft['id']]['prerequisites'], 'draft prerequisite drift'
        source = (ROOT/draft['path']).read_text(encoding='utf-8')
        source_by_id[draft['id']] = source
        check_lesson_structure(source, nodes[draft['id']], status='draft')
        assert f"`{draft['learningObjective']}`" in source, 'missing draft objective'
        blocks = re.findall(r'```python\n(.*?)\n```',source,re.S)
        assert blocks and Counter(blocks)==Counter(e['code'] for e in examples if e['lesson']==draft['id']), 'draft execution coverage'
        assert len([q for q in questions if q['lesson']==draft['id']])==3, 'draft assessment coverage'
    for example in examples:
        assert example['lesson'] in source_by_id and example['code'] in source_by_id[example['lesson']], 'unknown draft example'
        assert 'assert ' in example['code'] or 'assert_allclose(' in example['code'], 'draft example needs an independent check'
    for question in questions:
        assert question['lesson'] in source_by_id, 'unknown draft question lesson'
        check_question(question,source_by_id[question['lesson']])
    return examples,len(questions),len(drafts)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--execute', action='store_true', help='Run repository-authored trusted code blocks locally (not a sandbox).')
    parser.add_argument('--example-timeout', type=int, default=60, help='Per-example worker response limit in seconds, including library startup (1–300).')
    args = parser.parse_args()
    if not 1 <= args.example_timeout <= 300:
        parser.error('--example-timeout must be between 1 and 300')
    validate(args.execute, args.example_timeout)
