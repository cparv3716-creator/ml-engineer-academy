"""Reviewed transaction lifecycle with fixture-only validation adapters.

Real MDX compilation and Docker execution are tested separately. These tests
exercise apply/recovery logic without executing any incoming example on the host.
"""
import copy
import json
import subprocess
import zipfile
import pytest
import author_import_transaction as transaction
from import_author_package import ROOT, catalog, digest, load, save, stage


@pytest.fixture
def reviewed_proposal(tmp_path):
    lid = 'python-python-introduction'
    root = tmp_path / 'fixture-curriculum'
    lesson = catalog(ROOT)[lid]
    source = (ROOT / lesson['path']).read_bytes()
    record = next(r for r in load(ROOT / 'lesson-upgrades/index.json')['lessons'] if r['id'] == lid)
    examples = [r for r in load(ROOT / record['examplesBank']) if r['lesson'] == lid]
    questions = []
    for path in (ROOT / 'quizzes').glob('*.json'):
        bank = load(path)
        if isinstance(bank, list):
            questions += [q for q in bank if q.get('lesson') == lid and 'code' not in q]
    save(root / 'manifest.json', load(ROOT / 'manifest.json'))
    save(root / 'lesson-upgrades/index.json', {'lessons': [copy.deepcopy(record)]})
    save(root / record['examplesBank'], examples)
    save(root / 'quizzes/fixture-questions.json', questions)
    for name in (lesson['path'], f'lesson-upgrades/content/{lid}.mdx'):
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(source)
    sidecar = f'interactions/{lid}.json'
    save(root / sidecar, load(ROOT / sidecar))
    incoming = source + b'\nA reviewed fixture note for transaction testing.\n'
    files = {lesson['path']: incoming, sidecar: (ROOT / sidecar).read_bytes(), f'examples/{lid}.json': json.dumps([{**r, 'expectedError': None} for r in examples]).encode(), f'assessments/{lid}.json': json.dumps(questions).encode()}
    entry = {'id': lid, 'path': lesson['path'], 'baseSha256': digest(source), 'sha256': digest(incoming), 'sidecar': sidecar, 'examples': f'examples/{lid}.json', 'assessments': f'assessments/{lid}.json'}
    package = {'schemaVersion': '1.0.0', 'packageId': 'transaction-fixture', 'authorId': 'fixture-author', 'lessons': [entry]}
    archive = tmp_path / 'fixture.zip'
    with zipfile.ZipFile(archive, 'w') as output:
        output.writestr('package.json', json.dumps(package))
        for name, content in files.items():
            output.writestr(name, content)
    ownership = tmp_path / 'ownership.json'
    save(ownership, {'schemaVersion': '1.0.0', 'authors': {'fixture-author': [lid]}})
    target = tmp_path / 'stage'
    report = stage(archive, ownership, target, root=root)
    decision = {'decision': 'accept-incoming', 'currentSha256': digest(source), 'incomingSha256': digest(incoming), 'independentlyReviewed': True, 'teachingApproved': True, 'rubric': {key: 'Trusted fixture review evidence for transaction testing only.' for key in transaction.RUBRIC}}
    review = tmp_path / 'review.json'
    save(review, {'archiveSha256': report['archiveSha256'], 'reviewer': 'fixture-reviewer', 'codeSecurityApproved': True, 'files': report['incomingFileSha256'], 'lessons': {lid: decision}})
    for name in ('static-validation.json', 'execution-validation.json'):
        save(target / name, {'status': 'passed', 'archiveSha256': report['archiveSha256'], 'files': report['incomingFileSha256'], 'examples': []})
    return root, target, review, lid, source, incoming


def test_plan_synchronizes_registries_and_canonical_source_without_writes(reviewed_proposal):
    root, target, review, lid, before, _ = reviewed_proposal
    state = transaction.prepare(target, review, root)
    paths = {c['path'] for c in state['changes']}
    assert f'lesson-upgrades/content/{lid}.mdx' in paths
    assert 'quality-review-evidence.json' in paths
    assert 'manifest.json' not in paths
    assert (root / catalog(root)[lid]['path']).read_bytes() == before


def test_actual_file_apply_then_rollback_preserves_source_and_index(reviewed_proposal, tmp_path, monkeypatch):
    root, target, review, lid, before, after = reviewed_proposal
    calls = []
    monkeypatch.setattr(transaction.subprocess, 'run', lambda *args, **kwargs: calls.append(args[0]))
    journal = tmp_path / 'recovery.json'
    transaction.apply(target, review, journal, root)
    assert len(calls) == 2  # metadata and static-MDX validators, not Python execution
    assert (root / catalog(root)[lid]['path']).read_bytes() == after
    assert load(journal)['status'] == 'applied'
    assert load(root / 'quality-review-evidence.json')['reviews'][0]['specialistAuthorUpgraded']
    transaction.rollback(journal, root)
    assert (root / catalog(root)[lid]['path']).read_bytes() == before
    assert load(root / 'lesson-upgrades/index.json')['lessons'][0]['sourceSha256'] == digest(before)
    assert not (root / 'quality-review-evidence.json').exists()


def test_failed_validation_rolls_back_actual_file_mutations(reviewed_proposal, tmp_path, monkeypatch):
    root, target, review, lid, before, _ = reviewed_proposal
    def fail(*args, **kwargs):
        raise subprocess.CalledProcessError(1, args[0])
    monkeypatch.setattr(transaction.subprocess, 'run', fail)
    journal = tmp_path / 'recovery.json'
    with pytest.raises(subprocess.CalledProcessError):
        transaction.apply(target, review, journal, root)
    assert (root / catalog(root)[lid]['path']).read_bytes() == before
    assert load(journal)['status'] == 'rolled-back'


def test_missing_review_or_receipt_blocks_prepare(reviewed_proposal):
    root, target, review, _, _, _ = reviewed_proposal
    (target / 'static-validation.json').unlink()
    with pytest.raises(FileNotFoundError):
        transaction.prepare(target, review, root)
