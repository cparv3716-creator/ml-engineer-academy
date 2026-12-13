"""Guard integration invariants and previously incorrect learning boundaries."""
import copy
import json
import hashlib
import shutil
import subprocess
import sys
import pytest
from assessment_utils import check_question
from prerequisite_policy import requirements
from validate import ROOT, check_drafts, check_manifest, validate


def catalog():
    return json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))


def ancestors(graph,lid):
    found = set()
    for parent in graph[lid]:
        found.add(parent)
        found.update(ancestors(graph,parent))
    return found


def test_every_lesson_has_reviewed_synchronized_requirements():
    manifest = catalog()
    graph = requirements(manifest['tracks'])
    actual = {l['id']:l['prerequisites'] for t in manifest['tracks'] for m in t['modules'] for l in m['lessons']}
    assert len(graph) == 285 and graph == actual
    assert actual == json.loads((ROOT/'prerequisites.json').read_text(encoding='utf-8'))
    for lid,parents in graph.items():
        assert lid not in ancestors(graph,lid)
        for parent in parents:
            assert not any(parent in ancestors(graph,other) for other in parents if other != parent)


@pytest.mark.parametrize('lesson,forbidden', [
    ('mathematics-basic-algebra-and-functions','python-advanced-python-descriptors-and-concurrency'),
    ('portfolio-python-projects','mlops-security-and-responsible-ai'),
    ('nlp-generative-tokenization-and-n-grams','deep-learning-transformers'),
    ('specialized-trend-seasonality-and-stationarity','specialized-transfer-learning'),
    ('specialized-agent-environment-states-actions-and-rewards','specialized-ranking-metrics'),
    ('data-tools-sql','data-tools-sqlalchemy'),
    ('evaluation-train-validation-test-splitting','supervised-roc-auc-and-pr-auc'),
])
def test_unrelated_advanced_units_are_not_hidden_ancestors(lesson,forbidden):
    graph = requirements(catalog()['tracks'])
    assert forbidden not in ancestors(graph,lesson)


@pytest.mark.parametrize('lesson,required', [
    ('deep-learning-backpropagation-and-chain-rule','deep-learning-neural-networks-and-forward-propagation'),
    ('supervised-simple-linear-regression','mathematics-partial-derivatives-and-chain-rule'),
    ('supervised-naive-bayes','mathematics-conditional-probability-and-bayes-theorem'),
    ('python-generators','python-iterables-and-iterators'),
])
def test_required_foundations_are_reachable(lesson,required):
    assert required in ancestors(requirements(catalog()['tracks']),lesson)


def test_drafts_do_not_change_publication_counts():
    manifest = catalog()
    nodes = {l['id']:l for t in manifest['tracks'] for m in t['modules'] for l in m['lessons']}
    statuses = {lid:l['status'] for lid,l in nodes.items()}
    examples,questions,count = check_drafts(nodes)
    from register_drafts import DRAFTS
    pending = {lid for lid in DRAFTS if nodes[lid]['status']=='planned'}
    index=json.loads((ROOT/'drafts'/'index.json').read_text(encoding='utf-8'))
    assert {d['id'] for d in index['drafts']} == pending
    assert count==len(pending) and questions==3*count
    assert {e['lesson'] for e in examples}==pending
    assert sum(l['status']=='published' for l in nodes.values())>=24
    assert len(nodes)==285
    assert {lid:l['status'] for lid,l in nodes.items()} == statuses


def test_mcq_requires_explicit_choices_and_consistent_answer():
    question = json.loads((ROOT/'quizzes'/'guide-topic.json').read_text(encoding='utf-8'))[0]
    nodes = {l['id']:l for t in catalog()['tracks'] for m in t['modules'] for l in m['lessons']}
    text = (ROOT/nodes[question['lesson']]['path']).read_text(encoding='utf-8')
    check_question(question,text)
    missing = copy.deepcopy(question)
    del missing['options']
    with pytest.raises(AssertionError,match='requires explicit'):
        check_question(missing,text)
    wrong = copy.deepcopy(question)
    wrong['answer']='unsupported option'
    with pytest.raises(AssertionError,match='answer mismatch'):
        check_question(wrong,text)


def test_integration_validation_without_execution():
    report = validate()
    assert (report['tracks'],report['modules'],report['lessons'])==(18,54,285)


def test_cycle_between_different_lessons_is_rejected():
    manifest = catalog()
    lessons = manifest['tracks'][0]['modules'][0]['lessons']
    lessons[0]['prerequisites'] = [lessons[1]['id']]
    lessons[1]['prerequisites'] = [lessons[0]['id']]
    with pytest.raises(AssertionError,match='cycle'):
        check_manifest(manifest)


def test_planned_file_can_be_absent(tmp_path):
    # Exercise schema semantics independently of current publication coverage.
    manifest = catalog()
    lesson = manifest['tracks'][0]['modules'][0]['lessons'][0]
    shutil.copytree(ROOT/'lessons',tmp_path/'lessons')
    fixture_path=tmp_path/lesson['path']
    assert fixture_path.resolve().is_relative_to(tmp_path.resolve())
    fixture_path.unlink()
    lesson['status']='planned'
    assert not fixture_path.exists()
    assert lesson['id'] in check_manifest(manifest,root=tmp_path)


def test_well_formed_but_misassigned_path_is_rejected():
    manifest = catalog()
    manifest['tracks'][0]['modules'][0]['lessons'][0]['path'] = 'lessons/python/wrong-unit.mdx'
    with pytest.raises(AssertionError,match='path does not match'):
        check_manifest(manifest)


def test_rebuild_preserves_reviewed_requirements_and_draft_statuses(tmp_path):
    workspace = tmp_path/'curriculum'
    shutil.copytree(ROOT,workspace,ignore=shutil.ignore_patterns('node_modules','.venv','__pycache__','.pytest_cache'))
    def snapshot():
        return {p.relative_to(workspace).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
                for p in workspace.rglob('*') if p.is_file() and p.suffix in ('.json','.mdx','.md')}
    before = snapshot()
    subprocess.run([sys.executable,str(workspace/'scripts'/'rebuild.py')],cwd=workspace,check=True,
                   # Rebuild now restores hundreds of reviewed source overlays and
                   # their example banks. Keep the full hash comparison, allowing
                   # bounded time for that larger filesystem workload on Windows.
                   capture_output=True,text=True,timeout=300)
    assert snapshot()==before, 'regeneration changed reviewed requirements or authored sources'
