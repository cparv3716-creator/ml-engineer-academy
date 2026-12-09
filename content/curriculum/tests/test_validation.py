"""Meaningful negative checks: the validator must reject corrupted catalogs."""
import copy
import json
import pytest
from jsonschema import ValidationError
from validate import ROOT, check_manifest, ExampleRunner


@pytest.fixture
def manifest():
    return json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))


def first(manifest):
    return manifest['tracks'][0]['modules'][0]['lessons'][0]


def test_current_manifest(manifest):
    assert len(check_manifest(manifest)) == 285


def test_status_typo_is_rejected(manifest):
    first(manifest)['status'] = 'complete'
    with pytest.raises(ValidationError):
        check_manifest(manifest)


def test_unknown_prerequisite_is_rejected(manifest):
    first(manifest)['prerequisites'] = ['does-not-exist']
    with pytest.raises(AssertionError,match='unknown prerequisite'):
        check_manifest(manifest)


def test_cycle_is_rejected(manifest):
    first(manifest)['prerequisites'] = [first(manifest)['id']]
    with pytest.raises(AssertionError,match='cycle'):
        check_manifest(manifest)


def test_duplicate_id_is_rejected(manifest):
    module = manifest['tracks'][0]['modules'][0]
    module['lessons'].append(copy.deepcopy(module['lessons'][0]))
    with pytest.raises(AssertionError,match='duplicate ID'):
        check_manifest(manifest)


def test_published_missing_file_is_rejected(manifest, tmp_path):
    first(manifest)['status'] = 'published'
    with pytest.raises(AssertionError,match='missing authored file'):
        check_manifest(manifest, root=tmp_path)


def test_path_traversal_is_rejected(manifest):
    first(manifest)['path'] = '../outside.mdx'
    with pytest.raises(ValidationError):
        check_manifest(manifest)


def test_unknown_field_is_rejected(manifest):
    first(manifest)['pubished'] = True
    with pytest.raises(ValidationError):
        check_manifest(manifest)


def test_execution_worker_captures_stdout_and_resets_globals():
    with ExampleRunner(timeout=30) as runner:
        first_result = runner.run({'id':'first','code':'x = 2\nprint(x)'})
        assert first_result['stdout'] == '2\n'
        second_result = runner.run({'id':'second','code':'assert "x" not in globals()'})
        assert second_result['stdout'] == ''
        with pytest.raises(AssertionError,match='deliberate failure'):
            runner.run({'id':'error','code':'raise ValueError("deliberate failure")'})
