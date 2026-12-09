"""Publication boundaries and honest optional framework examples."""
import ast
import json
import re
import subprocess
from validate import ROOT
from publish_advanced import OWNED


def test_all_assigned_catalog_lessons_are_published():
    manifest=json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))
    assigned=[l for t in manifest['tracks'] if t['id'] in OWNED for m in t['modules'] for l in m['lessons']]
    assert len(assigned)==94
    assert all(l['status']=='published' for l in assigned)
    records=json.loads((ROOT/'references'/'advanced-publication.json').read_text(encoding='utf-8'))['lessons']
    assert len(records)==91 and sum(r['cpuBlocks'] for r in records)==230


def test_completed_tracks_have_mixed_applied_assessments():
    bank=json.loads((ROOT/'quizzes'/'advanced-topic.json').read_text(encoding='utf-8'))+json.loads((ROOT/'quizzes'/'advanced-exercises.json').read_text(encoding='utf-8'))
    by_id={q['id']:q for q in bank}
    packs=json.loads((ROOT/'quizzes'/'assessments.json').read_text(encoding='utf-8'))['assessments']
    selected=[p for p in packs if p['id'].startswith('advanced-track-')]
    assert len(selected)==6
    for pack in selected:
        assert len(pack['questionIds'])==10
        assert {by_id[q]['type'] for q in pack['questionIds']}=={'mcq','coding','mathematical'}


def test_unassigned_track_metadata_matches_common_baseline():
    repo=ROOT.parents[1]
    result=subprocess.run(['git','show','5d35571:content/curriculum/manifest.json'],cwd=repo,check=True,capture_output=True,text=True,encoding='utf-8')
    old=json.loads(result.stdout)
    # Check the original Advanced AI contribution independently.
    snapshot=subprocess.run(
        ['git','show','44dea99:content/curriculum/manifest.json'],
        cwd=repo,check=True,capture_output=True,text=True,encoding='utf-8'
    )
    new=json.loads(snapshot.stdout)

    # Verify that its publications survive subsequent merges.
    current=json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))

    def published_ids(manifest):
        return {
            l['id']
            for t in manifest['tracks']
            for m in t['modules']
            for l in m['lessons']
            if l['status']=='published'
        }

    assert published_ids(new) <= published_ids(current)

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
