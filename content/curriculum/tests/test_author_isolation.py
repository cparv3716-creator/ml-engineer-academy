"""Opt-in real Docker acceptance using two repository-authored tiny fixtures."""
import json
import os
import pytest
from import_author_package import digest
from isolated_author_examples import run


@pytest.mark.skipif(not os.environ.get('AUTHOR_TEST_IMAGE'), reason='requires an explicitly pinned local Docker image')
def test_actual_container_stdout_and_intentional_error(tmp_path):
    stage = tmp_path / 'stage'
    incoming = stage / 'incoming'
    incoming.mkdir(parents=True)
    source = b'# Original trusted isolation fixture\n'
    (incoming / 'fixture.mdx').write_bytes(source)
    examples = [
        {'id': 'fixture-success', 'lesson': 'fixture', 'code': 'print(2 + 3)', 'stdout': '5\n', 'dependencies': [], 'expectedError': None},
        {'id': 'fixture-error', 'lesson': 'fixture', 'code': 'raise ValueError("deliberate fixture")', 'stdout': '', 'dependencies': [], 'expectedError': {'type': 'ValueError', 'message': 'deliberate fixture'}},
    ]
    (incoming / 'examples.json').write_text(json.dumps(examples))
    package = {'lessons': [{'id': 'fixture', 'path': 'fixture.mdx', 'sha256': digest(source), 'examples': 'examples.json'}]}
    (incoming / 'package.json').write_text(json.dumps(package))
    files = {p.name: digest(p.read_bytes()) for p in incoming.iterdir()}
    report = {'archiveSha256': 'trusted-test-fixture', 'authorId': 'fixture-author', 'incomingFileSha256': files}
    (stage / 'report.json').write_text(json.dumps(report))
    review = tmp_path / 'review.json'
    review.write_text(json.dumps({'archiveSha256': report['archiveSha256'], 'reviewer': 'fixture-test-harness', 'codeSecurityApproved': True, 'files': files}))
    receipt = run(stage, review, os.environ['AUTHOR_TEST_IMAGE'])
    assert len(receipt['examples']) == 2 and receipt['status'] == 'passed'
    assert (stage / 'execution-validation.json').is_file()
