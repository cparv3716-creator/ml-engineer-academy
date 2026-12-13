"""Package rejection, review gates and recovery; fixtures never replace real lessons."""
import copy
import json
import stat
import zipfile
from pathlib import Path
import pytest
from import_author_package import ROOT, catalog, digest, stage, safe_name, read_archive, unique_json
from isolated_author_examples import reviewed
from author_import_transaction import rollback, write_atomic


@pytest.fixture
def proposal(tmp_path):
    lid = 'python-python-introduction'
    lesson = catalog(ROOT)[lid]
    source = (ROOT / lesson['path']).read_bytes()
    from lesson_upgrade_tools import fences
    examples = [{'id': f'import-test-{i}', 'lesson': lid, 'code': code, 'stdout': '', 'dependencies': [], 'expectedError': None}
                for i, (language, code) in enumerate(fences(source.decode())) if language == 'python']
    files = {lesson['path']: source, f'examples/{lid}.json': json.dumps(examples).encode(), f'assessments/{lid}.json': b'[]',
             f'interactions/{lid}.json': (ROOT / f'interactions/{lid}.json').read_bytes()}
    package = {'schemaVersion': '1.0.0', 'packageId': 'fixture-package', 'authorId': 'fixture-author', 'lessons': [
        {'id': lid, 'path': lesson['path'], 'baseSha256': digest(source), 'sha256': digest(source), 'examples': f'examples/{lid}.json',
         'assessments': f'assessments/{lid}.json', 'sidecar': f'interactions/{lid}.json'}]}
    ownership = tmp_path / 'ownership.json'
    ownership.write_text(json.dumps({'schemaVersion': '1.0.0', 'authors': {'fixture-author': [lid]}}))
    return tmp_path, files, package, ownership


def archive(proposal):
    directory, files, package, _ = proposal
    path = directory / 'package.zip'
    with zipfile.ZipFile(path, 'w') as output:
        output.writestr('package.json', json.dumps(package))
        for name, content in files.items():
            output.writestr(name, content)
    return path


def test_dry_run_preserves_live_lesson_and_writes_sealed_diffs(proposal):
    directory, files, package, ownership = proposal
    before = (ROOT / package['lessons'][0]['path']).read_bytes()
    report = stage(archive(proposal), ownership, directory / 'stage')
    assert report['mode'] == 'dry-run-only' and not report['applied']
    assert report['lessons'][0]['comparison'] == 'unchanged'
    assert all(report['incomingFileSha256'][name] == digest(content) for name, content in files.items())
    assert (ROOT / package['lessons'][0]['path']).read_bytes() == before


@pytest.mark.parametrize('name', ['../a', '/a', 'C:/a', 'a\\b', 'a//b', './a', 'a/../b', 'CON.txt', 'a/nul', 'a.', 'a ', 'a:b', 'a\x00b', 'a?.json'])
def test_ambiguous_or_escaping_names_are_rejected(name):
    with pytest.raises(ValueError):
        safe_name(name)


@pytest.mark.parametrize('mutation', ['unowned', 'overlap', 'unknown-path', 'checksum', 'undeclared', 'code-drift', 'bad-sidecar', 'bad-status', 'duplicate-lesson'])
def test_package_rejections_leave_no_extraction(proposal, mutation):
    directory, files, package, ownership = proposal
    entry = package['lessons'][0]
    if mutation == 'unowned':
        package['authorId'] = 'unknown-author'
    elif mutation == 'overlap':
        ownership.write_text(json.dumps({'schemaVersion': '1.0.0', 'authors': {'fixture-author': [entry['id']], 'other': [entry['id']]}}))
    elif mutation == 'unknown-path':
        entry['path'] = 'lessons/python/other.mdx'
    elif mutation == 'checksum':
        entry['sha256'] = '0' * 64
    elif mutation == 'undeclared':
        files['scripts/evil.py'] = b'raise RuntimeError()'
    elif mutation == 'code-drift':
        records = json.loads(files[entry['examples']])
        records[0]['code'] = 'print("not in the lesson")'
        files[entry['examples']] = json.dumps(records).encode()
    elif mutation == 'bad-sidecar':
        value = json.loads(files[entry['sidecar']])
        value['blocks'][0]['kind'] = 'executeJavaScript'
        files[entry['sidecar']] = json.dumps(value).encode()
    elif mutation == 'bad-status':
        files[entry['path']] = files[entry['path']].replace(b'status: published', b'status: planned')
        entry['sha256'] = digest(files[entry['path']])
    else:
        package['lessons'].append(copy.deepcopy(entry))
    with pytest.raises((ValueError, AssertionError)):
        stage(archive(proposal), ownership, directory / 'stage')
    assert not (directory / 'stage').exists()


def test_case_collision_and_symlink_rejected(tmp_path):
    path = tmp_path / 'bad.zip'
    with zipfile.ZipFile(path, 'w') as output:
        output.writestr('package.json', '{}')
        output.writestr('PACKAGE.JSON', '{}')
    with pytest.raises(ValueError, match='colliding'):
        read_archive(path)
    with zipfile.ZipFile(path, 'w') as output:
        link = zipfile.ZipInfo('package.json')
        link.create_system = 3
        link.external_attr = (stat.S_IFLNK | 0o777) << 16
        output.writestr(link, 'outside')
    with pytest.raises(ValueError, match='link'):
        read_archive(path)


def test_duplicate_json_keys_are_rejected():
    with pytest.raises(ValueError, match='duplicate JSON'):
        unique_json('{"authorId":"trusted","authorId":"other"}')


def test_prefix_collision_and_compression_bomb_are_rejected(tmp_path):
    path = tmp_path / 'prefix.zip'
    with zipfile.ZipFile(path, 'w') as output:
        output.writestr('package.json', '{}')
        output.writestr('a', 'file')
        output.writestr('a/b', 'nested file')
    with pytest.raises(ValueError, match='prefix collision'):
        read_archive(path)
    with zipfile.ZipFile(path, 'w', compression=zipfile.ZIP_DEFLATED) as output:
        output.writestr('package.json', 'a' * 100000)
    with pytest.raises(ValueError, match='compression ratio'):
        read_archive(path)


def test_review_cannot_approve_edited_registry(proposal):
    directory, _, _, ownership = proposal
    target = directory / 'stage'
    report = stage(archive(proposal), ownership, target)
    review = directory / 'review.json'
    review.write_text(json.dumps({'archiveSha256': report['archiveSha256'], 'reviewer': 'second-reviewer', 'codeSecurityApproved': True, 'files': report['incomingFileSha256']}))
    reviewed(target, review)
    path = next((target / 'incoming/examples').glob('*.json'))
    path.write_text('[]')
    with pytest.raises(ValueError, match='seal every'):
        reviewed(target, review)


def test_drift_safe_rollback_restores_prior_bytes(tmp_path):
    import base64
    root = tmp_path / 'root'
    path = root / 'lessons/python/example.mdx'
    write_atomic(path, b'after')
    journal = tmp_path / 'journal.json'
    record = {'status': 'applied', 'changes': [{'path': 'lessons/python/example.mdx', 'before': base64.b64encode(b'before').decode(), 'beforeSha256': digest(b'before'), 'afterSha256': digest(b'after')}]}
    journal.write_text(json.dumps(record))
    path.write_bytes(b'concurrent edit')
    with pytest.raises(ValueError, match='intervening'):
        rollback(journal, root)
    assert path.read_bytes() == b'concurrent edit'
    path.write_bytes(b'after')
    rollback(journal, root)
    assert path.read_bytes() == b'before'
    assert json.loads(journal.read_text())['status'] == 'rolled-back'


@pytest.mark.parametrize('addition,passes', [('\nA static teaching note.\n', True), ('\n{process.exit()}\n', False), ('\n$$\n\\nonexistentcommand{x}\n$$\n', False)])
def test_staged_static_compiler_rejects_executable_mdx_and_invalid_math(proposal, addition, passes):
    import subprocess
    directory, files, package, ownership = proposal
    entry = package['lessons'][0]
    files[entry['path']] += addition.encode()
    entry['sha256'] = digest(files[entry['path']])
    target = directory / 'stage'
    stage(archive(proposal), ownership, target)
    result = subprocess.run(['node', str(ROOT / 'scripts/check-author-package.mjs'), str(target)], capture_output=True, text=True, encoding='utf-8', timeout=60)
    assert (result.returncode == 0) == passes, result.stderr
    assert (target / 'static-validation.json').exists() == passes
