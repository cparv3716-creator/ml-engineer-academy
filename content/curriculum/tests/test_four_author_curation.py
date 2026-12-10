"""Formatting reconciliation must preserve code/math and pre-existing expectations."""
from curate_four_authors import safe_prose,expected_output,runtime_reason
from execute_four_author_candidates import screen
from lesson_upgrade_tools import fences


def test_mdx_prose_repairs_never_rewrite_fenced_python_or_math():
    source='A mapping {"x": 2} and token <UNK>. Already escaped \\{literal\\}.\n\n$J(w)=\\sum_{i=1}^n x_i$\n\n```python\nvalue={"x":2}\nprint(value)\n```\n'
    result=safe_prose(source)
    assert fences(result)==fences(source)
    assert '$J(w)=\\sum_{i=1}^n x_i$' in result
    assert '\\{literal\\}' in result and '\\\\{literal' not in result
    assert '&lt;UNK>' in result


def test_expected_output_cannot_be_replaced_with_conflicting_actual_values():
    assert expected_output({'expectedStdout':'False\n','actualStdout':'True\n'})[0]=='False\n'
    assert expected_output({'expectedStdout':'value','actualStdout':'value\n'})[0]=='value\n'


def test_runtime_boundaries_are_explicit_and_security_screen_blocks_dynamic_code():
    assert 'framework' in runtime_reason('import torch\nprint(torch.zeros(2))',{})
    assert screen('import subprocess\nsubprocess.run(["echo","x"])')==['subprocess']
    assert 'eval' in screen('eval("1+1")')
    assert screen('import numpy as np\nassert np.array([1,2]).sum()==3')==[]


def test_staged_snapshot_blocks_legacy_writes_and_detects_drift(tmp_path):
    import json
    import hashlib
    import pytest
    from staged_content_guard import verify,refuse_legacy_write
    def put(name,data):
        path=tmp_path/name;path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(json.dumps(data) if not isinstance(data,str) else data,encoding='utf-8')
        return hashlib.sha256(path.read_bytes()).hexdigest()
    assert verify(tmp_path) is False
    source=put('lessons/demo.mdx','accepted source')
    put('lesson-upgrades/content/demo.mdx','accepted source')
    side=put('interactions/demo.json',{'blocks':[]})
    bank=put('quizzes/four-author-examples.json',[])
    put('manifest.json',{'tracks':[]})
    put('references/four-author-acceptance.json',{'lessons':[{'lessonId':'demo','path':'lessons/demo.mdx','candidateSha256':source,'candidateSidecarSha256':side}]})
    put('references/four-author-staging.json',{'lessonIds':['demo'],'coreRegistrySha256':bank,'chatgpt3SourceHashes':{}})
    assert verify(tmp_path) is True
    with pytest.raises(AssertionError,match='legacy generation'):
        refuse_legacy_write(tmp_path)
    put('lesson-upgrades/content/demo.mdx','accidental rewrite')
    with pytest.raises(AssertionError,match='source drift'):
        verify(tmp_path)


def test_candidate_apply_is_blocked_before_writes_when_execution_is_unavailable(tmp_path):
    import pytest
    from import_author_package import save
    from stage_four_author_integration import metadata_plan
    save(tmp_path/'candidates.json',{'lessons':[]})
    save(tmp_path/'execution-results.json',{'lessons':[]})
    with pytest.raises(ValueError,match='exact four-author coverage'):
        metadata_plan(tmp_path)


def test_staged_execution_receipt_rejects_fabricated_pass_boolean(monkeypatch):
    import copy
    import pytest
    import validate_four_author_receipts as validation
    from import_author_package import ROOT,load
    path=ROOT/'references/four-author-execution.json'
    if not path.exists():pytest.skip('specialist staging not applied')
    receipt=copy.deepcopy(load(path))
    receipt['lessons'][0]['examples'][0]['stdout']='fabricated output'
    original=validation.load
    monkeypatch.setattr(validation,'load',lambda candidate:receipt if candidate==path else original(candidate))
    with pytest.raises(ValueError,match='exact output receipt drift'):
        validation.validate()
