"""Source-bound integration provenance; never infer independent teaching approval.

The legacy quality-tracker.json is preserved as the original upgrade checkpoint.
This additive ledger separates specialist review and actual browser evidence.
"""
import argparse
import hashlib
import json
from pathlib import Path
from import_author_package import ROOT, catalog, load, save
from validate_interactions import check_sidecar


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def build(root=ROOT, browser_path=None):
    nodes = catalog(root)
    upgrades = {r['id']: r for r in load(root / 'lesson-upgrades/index.json')['lessons']}
    executions = {r['lessonId']: r for r in load(root / 'references/lesson-upgrade-execution.json')['lessons']}
    staged_path = root / 'references/four-author-acceptance.json'
    staged = {r['lessonId']:r for r in load(staged_path)['lessons']} if staged_path.exists() else {}
    staged_runs_path = root / 'references/four-author-execution.json'
    staged_runs = {r['lessonId']:r for r in load(staged_runs_path)['lessons']} if staged_runs_path.exists() else {}
    final_rows = root/'references/chatgpt3-acceptance.json'
    if final_rows.exists():
        staged.update({r['lessonId']:r for r in load(final_rows)['lessons']})
        staged_runs.update({r['lessonId']:r for r in load(root/'references/chatgpt3-execution.json')['lessons']})
    evidence_file = root / 'quality-review-evidence.json'
    evidence = load(evidence_file) if evidence_file.exists() else {'reviews': []}
    reviews = evidence['reviews']
    assert len({r['lessonId'] for r in reviews}) == len(reviews), 'duplicate lesson review'
    assert all(r['lessonId'] in nodes for r in reviews), 'unknown reviewed lesson'
    review_by_id = {r['lessonId']: r for r in reviews}
    browser = load(browser_path) if browser_path and browser_path.exists() else {}
    sessions = browser.get('sessions', [])
    rows = []
    for lid, lesson in nodes.items():
        path = root / lesson['path']
        source_hash = sha(path)
        sidecar_path = root / 'interactions' / f'{lid}.json'
        sidecar_hash = sha(sidecar_path)
        upgrade, execution, review = upgrades.get(lid), executions.get(lid), review_by_id.get(lid)
        current_upgrade = bool(upgrade and upgrade['sourceSha256'] == source_hash)
        code_verified = bool(current_upgrade and execution and execution['sourceSha256'] == source_hash and set(execution['exampleIds']) == set(upgrade['exampleIds']))
        author_row, author_run = staged.get(lid), staged_runs.get(lid)
        specialist_current = bool(author_row and author_row['candidateSha256'] == source_hash)
        if specialist_current:
            actual = author_run.get('examples', []) if author_run else []
            code_verified = bool(current_upgrade and author_run and author_run.get('passed') is True and author_run.get('sourceSha256') == source_hash and actual and all(x['passed'] for x in actual) and {x['id'] for x in actual} == set(upgrade['exampleIds']))
        structural = False
        authored_kinds = set()
        if sidecar_hash and source_hash:
            interaction_data = load(sidecar_path)
            check_sidecar(interaction_data, lesson, path.read_text(encoding='utf-8'))
            authored_kinds = {b['kind'] for b in interaction_data['blocks']}
            structural = True
        review_valid = bool(review and source_hash and review.get('sourceSha256') == source_hash)
        specialist_run = review.get('executionReceipt', {}) if review_valid else {}
        if specialist_run.get('status') == 'passed' and specialist_run.get('archiveSha256') == review.get('archiveSha256'):
            actual_ids = {r['id'] for r in specialist_run.get('examples', []) if r['lessonId'] == lid and r['passed'] is True}
            code_verified = bool(current_upgrade and set(upgrade['exampleIds']) == actual_ids)
        independent = bool(review_valid and review.get('reviewer') and review.get('reviewer') != review.get('author') and review.get('independentlyReviewed') is True)
        # These flags require explicit review evidence; syntax compilation does not
        # verify mathematical reasoning, and an author cannot self-certify independence.
        mathematics = bool(independent and review.get('mathematicsVerified') is True and review.get('mathematicalEvidence'))
        teaching = bool(independent and review.get('teachingApproved') is True and review.get('rubricEvidence'))
        current_sessions = [s for s in sessions if s['lessonId'] == lid and s.get('sourceSha256') == source_hash and s.get('sidecarSha256') == sidecar_hash]
        by_viewport = {s['viewport']: s for s in current_sessions}
        browser_tested = bool(current_sessions)
        scripted_passed = bool(current_sessions) and all(s.get('accepted') is True for s in current_sessions) and all(v in by_viewport and by_viewport[v].get('accepted') is True for v in ('desktop', 'mobile'))
        browser_accepted = scripted_passed and all(by_viewport[v].get('visualReviewPassed') is True for v in ('desktop', 'mobile')) and browser.get('productionBuildPassed') is True
        rows.append({'lessonId': lid, 'contentPublished': lesson['status'] == 'published', 'sourceSha256': source_hash,
                     'originalContentAvailable': source_hash is not None, 'codexUpgraded': current_upgrade,
                     'specialistAuthorUpgraded': bool(specialist_current or (review_valid and review.get('specialistAuthorUpgraded') is True and review.get('packageId'))),
                     'independentlyReviewed': independent, 'mathematicsVerified': mathematics,
                     'codeVerified': code_verified, 'codeVerificationScope': ('reviewed specialist Docker registry; optional examples excluded' if specialist_current or specialist_run else 'trusted core registry; optional frameworks excluded') if code_verified else 'pending',
                     'sidecarVerified': structural, 'sidecarVerificationScope': 'v1 structure and source line ranges; browser rendering separate' if structural else 'pending',
                     'browserTested': browser_tested, 'browserAcceptedDesktopAndMobile': browser_accepted,
                     'browserScriptedChecksPassedDesktopAndMobile': scripted_passed,
                     'browserEngineSnapshot': browser.get('engineSnapshot') if browser_tested else None,
                     'browserViewports': {v: {'accepted': s.get('accepted') is True, 'checks': {k: c['status'] for k, c in s['checks'].items()}, 'screenshots': s['screenshots']} for v, s in by_viewport.items()},
                     'teachingApproved': teaching,
                     'mathematicalWalkthroughAuthored': 'derivation' in authored_kinds,
                     'codeWalkthroughAuthored': 'codeWalkthrough' in authored_kinds,
                     'interactiveConfigurationAuthored': bool(authored_kinds)})
    fields = ['contentPublished', 'originalContentAvailable', 'codexUpgraded', 'specialistAuthorUpgraded', 'independentlyReviewed', 'mathematicsVerified', 'codeVerified', 'sidecarVerified', 'browserTested', 'browserScriptedChecksPassedDesktopAndMobile', 'browserAcceptedDesktopAndMobile', 'teachingApproved', 'mathematicalWalkthroughAuthored', 'codeWalkthroughAuthored', 'interactiveConfigurationAuthored']
    return {'schemaVersion': '1.0.0', 'baseline': '46e952a', 'scope': 'All catalog IDs. Historical Codex author review is not independent teaching approval. Browser evidence is engine/source/sidecar-specific; authored content and independent teaching approval remain separate.', 'summary': {'lessons': len(rows), **{field: sum(r[field] for r in rows) for field in fields}}, 'lessons': rows}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--browser', type=Path, default=ROOT.parents[1] / 'docs/curriculum/browser-evidence/results.json')
    args = parser.parse_args()
    tracker = build(browser_path=args.browser)
    save(ROOT / 'quality-integration-tracker.json', tracker)
    print(json.dumps(tracker['summary'], indent=2))
