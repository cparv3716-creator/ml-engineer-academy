"""Independent approval must not be manufactured from authored metadata."""
import json
from pathlib import Path
from build_integration_tracker import build
from import_author_package import ROOT


def test_all_ids_have_distinct_provenance_and_verification_states():
    tracker = build()
    assert tracker['summary']['lessons'] == 285
    staged = (ROOT/'references/four-author-staging.json').exists()
    final = (ROOT/'references/chatgpt3-staging.json').exists()
    assert tracker['summary']['contentPublished'] == (285 if final else 259 if staged else 226)
    assert tracker['summary']['codexUpgraded'] == (285 if final else 259 if staged else 226)
    assert tracker['summary']['codeVerified'] == (285 if final else 259 if staged else 226)
    assert tracker['summary']['sidecarVerified'] == (285 if final else 259 if staged else 226)
    assert tracker['summary']['specialistAuthorUpgraded'] == (285 if final else 222 if staged else 0)
    for field in ( 'independentlyReviewed', 'mathematicsVerified', 'teachingApproved', 'browserTested'):
        assert tracker['summary'][field] == 0
    assert all(not r['teachingApproved'] for r in tracker['lessons'])


def test_browser_failure_is_tested_but_not_accepted_and_stale_hash_is_ignored(tmp_path):
    base = build()
    row = next(r for r in base['lessons'] if r['lessonId'] == 'python-python-introduction')
    sidecar = ROOT / 'interactions/python-python-introduction.json'
    import hashlib
    session = {'lessonId': row['lessonId'], 'sourceSha256': row['sourceSha256'], 'sidecarSha256': hashlib.sha256(sidecar.read_bytes()).hexdigest(), 'viewport': 'desktop', 'accepted': False, 'checks': {'python': {'status': 'failed'}}, 'screenshots': ['actual.png']}
    evidence = tmp_path / 'browser.json'
    evidence.write_text(json.dumps({'sessions': [session]}))
    tracker = build(browser_path=evidence)
    assert tracker['summary']['browserTested'] == 1
    assert tracker['summary']['browserAcceptedDesktopAndMobile'] == 0
    session['sourceSha256'] = 'stale'
    evidence.write_text(json.dumps({'sessions': [session]}))
    assert build(browser_path=evidence)['summary']['browserTested'] == 0
