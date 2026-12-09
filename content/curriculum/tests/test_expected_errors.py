"""Intentional runtime errors never hide unexpected or missing failures."""
import pytest
from validate import ExampleRunner


def test_expected_runtime_error_preserves_output_and_requires_exact_type_and_message():
    with ExampleRunner(timeout=30) as runner:
        code = 'print("before failure")\nraise ValueError("deliberate")'
        item = {'id': 'trusted-error-fixture', 'code': code, 'expectedError': {'type': 'ValueError', 'message': 'deliberate'}}
        result = runner.run(item)
        assert result['stdout'] == 'before failure\n' and result['success'] is False
        for expected in ({'type': 'TypeError', 'message': 'deliberate'}, {'type': 'ValueError', 'message': 'other'}):
            with pytest.raises(AssertionError, match='intentional error mismatch'):
                runner.run({**item, 'expectedError': expected})
        with pytest.raises(AssertionError, match='intentional error mismatch'):
            runner.run({**item, 'code': 'print("no exception")'})
        with pytest.raises(AssertionError, match='ValueError'):
            runner.run({'id': 'unexpected-error-fixture', 'code': code})


def test_legacy_success_and_explicit_null_expected_error_still_work():
    with ExampleRunner(timeout=30) as runner:
        assert runner.run({'id': 'legacy', 'code': 'print(7)'})['stdout'] == '7\n'
        assert runner.run({'id': 'explicit-success', 'code': 'print(8)', 'expectedError': None})['stdout'] == '8\n'
