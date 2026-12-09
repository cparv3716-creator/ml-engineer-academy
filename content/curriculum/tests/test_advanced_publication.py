"""Publication boundaries and honest optional framework examples."""
import ast
import json
import re
import subprocess
from validate import ROOT
from publish_advanced import OWNED


def test_unassigned_track_metadata_matches_common_baseline():
    repo=ROOT.parents[1]
    result=subprocess.run(['git','show','5d35571:content/curriculum/manifest.json'],cwd=repo,check=True,capture_output=True,text=True,encoding='utf-8')
    old=json.loads(result.stdout)
    new=json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))
    assert [t for t in new['tracks'] if t['id'] not in OWNED]==[t for t in old['tracks'] if t['id'] not in OWNED]


def test_optional_framework_blocks_are_labeled_and_syntactically_valid():
    record=json.loads((ROOT/'references'/'advanced-publication.json').read_text(encoding='utf-8'))
    for lesson in record['lessons']:
        source=(ROOT/lesson['path']).read_text(encoding='utf-8')
        optional=re.findall(r'```python optional\n(.*?)\n```',source,re.S)
        assert len(optional)==lesson['optionalFrameworkBlocks']
        if optional:
            assert 'execution is not claimed' in source
        for code in optional:
            ast.parse(code)
