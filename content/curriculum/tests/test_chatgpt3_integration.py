"""Final-author migration preserves the accepted 222 lesson sources and identities."""
import json,subprocess,hashlib
import pytest
from import_author_package import ROOT,load
from prepare_five_authors import ownership,execution_records


def test_snake_case_author_execution_evidence_is_normalized_without_losing_expectation():
    item={'exact_source':'print(2)','fence_index':3,'expected_stdout':'2\n','actual_stdout':'3\n','source_sha256':'original','exit_status':0}
    files={'evidence/execution/demo/fence-3.json':json.dumps(item).encode()}
    _,record=execution_records(files,'demo')[0]
    assert record['source']=='print(2)' and record['fenceIndex']==3
    assert record['expectedStdout']=='2\n' and record['actualStdout']=='3\n'
    assert record['sourceSha256']=='original'


def test_final_publication_changes_only_the_authorized_remaining_statuses():
    path=ROOT/'references/chatgpt3-staging.json'
    if not path.exists():pytest.skip('final author transaction not applied')
    base=json.loads(subprocess.check_output(['git','show','69fc6e4:content/curriculum/manifest.json'],cwd=ROOT.parents[1]))
    final=load(ROOT/'manifest.json');assigned=set(ownership(base)['agent-03']);changed=set()
    for t in base['tracks']:
        for m in t['modules']:
            for lesson in m['lessons']:
                if lesson['status']=='planned':
                    assert lesson['id'] in assigned
                    changed.add(lesson['id']);lesson['status']='published'
    assert len(changed)==26 and changed==set(load(path)['newPublications'])
    assert final==base
    lessons=[l for t in final['tracks'] for m in t['modules'] for l in m['lessons']]
    assert len(lessons)==len({l['id'] for l in lessons})==285
    assert all(l['status']=='published' and (ROOT/l['path']).is_file() for l in lessons)


def test_previously_accepted_four_author_lessons_and_sidecars_are_byte_preserved():
    rows=load(ROOT/'references/four-author-acceptance.json')['lessons']
    assert len(rows)==222
    for r in rows:
        assert hashlib.sha256((ROOT/r['path']).read_bytes()).hexdigest()==r['candidateSha256']
        assert hashlib.sha256((ROOT/'interactions'/f"{r['lessonId']}.json").read_bytes()).hexdigest()==r['candidateSidecarSha256']


def test_final_guard_rejects_a_rewritten_historical_source_baseline(tmp_path):
    from import_author_package import save
    from staged_content_guard import verify
    save(tmp_path/'references/four-author-staging.json',{'lessonIds':[],'chatgpt3SourceHashes':{'mathematics-demo':None}})
    save(tmp_path/'references/four-author-acceptance.json',{'lessons':[]})
    save(tmp_path/'references/chatgpt3-staging.json',{'baselineSourceHashes':{}})
    with pytest.raises(AssertionError,match='final source baseline drift'):
        verify(tmp_path)
