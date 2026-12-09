"""Explicit reviewed content transactions, durable backups and drift-safe rollback.

Does not publish planned lessons or edit manifest/schema/tracks. Refuses ambiguous
registry moves; a reviewer must curate and restage conflicting proposals first.
"""
import argparse
import base64
import json
import os
import subprocess
import sys
from pathlib import Path
from import_author_package import ROOT, catalog, digest, load, require, save, safe_name
from isolated_author_examples import reviewed

RUBRIC = {'conceptualClarity', 'mathematicalCorrectness', 'codeExplanation', 'workedExamples',
          'exercisesAndSolutions', 'assessmentConsistency', 'limitationsAndReferences'}


def encode(data):
    return None if data is None else base64.b64encode(data).decode('ascii')


def write_atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + '.import-tmp')
    require(not temp.exists(), 'existing transaction temporary file')
    try:
        with temp.open('xb') as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp, path)
    finally:
        if temp.exists():
            temp.unlink()


def save_journal(path, state):
    write_atomic(path, (json.dumps(state, indent=2, ensure_ascii=False) + '\n').encode('utf-8'))


def rollback(journal, root=ROOT):
    state = load(journal)
    require(state['status'] in ('prepared', 'applied', 'interrupted'), 'transaction already rolled back')
    changes = state['changes']
    # Check every path before restoring any. Never erase intervening work.
    for change in changes:
        path = (root / safe_name(change['path'])).resolve()
        require(path.is_relative_to(root.resolve()), 'rollback path escape')
        current = digest(path.read_bytes()) if path.exists() else None
        require(current in (change['beforeSha256'], change['afterSha256']), 'rollback blocked by intervening edits')
        if change['before'] is not None:
            require(digest(base64.b64decode(change['before'], validate=True)) == change['beforeSha256'], 'corrupted recovery bytes')
    for change in reversed(changes):
        path = root / change['path']
        if change['before'] is None:
            if path.exists():
                path.unlink()
        else:
            write_atomic(path, base64.b64decode(change['before'], validate=True))
    state['status'] = 'rolled-back'
    save_journal(journal, state)


def prepare(stage, review_path, root=ROOT):
    report, review, package = reviewed(stage, review_path)
    for name in ('static-validation.json', 'execution-validation.json'):
        receipt = load(stage / name)
        require(receipt.get('status') == 'passed' and receipt.get('archiveSha256') == report['archiveSha256'] and receipt.get('files') == review['files'], 'missing/stale validation receipt: ' + name)
    decisions = review.get('lessons', {})
    nodes = catalog(root)
    replacements, example_records, question_records = {}, {}, {}
    for entry in package['lessons']:
        lid = entry['id']
        decision = decisions.get(lid, {})
        require(decision.get('decision') in ('retain-current', 'accept-incoming'), 'explicit per-lesson decision required')
        if decision['decision'] == 'retain-current':
            continue
        require(nodes[lid]['status'] == 'published', 'backend owns planned lesson publication')
        require(decision.get('independentlyReviewed') is True and decision.get('teachingApproved') is True, 'independent teaching approval required')
        require(set(decision.get('rubric', {})) == RUBRIC and all(isinstance(v, str) and len(v.strip()) >= 20 for v in decision['rubric'].values()), 'require review evidence for every rubric dimension')
        row = next(r for r in report['lessons'] if r['lessonId'] == lid)
        require(decision.get('currentSha256') == row['currentSha256'] and decision.get('incomingSha256') == entry['sha256'], 'decision checksum mismatch')
        current = root / entry['path']
        require(current.is_file() and digest(current.read_bytes()) == row['currentSha256'], 'live lesson changed; restage')
        replacements[entry['path']] = (stage / 'incoming' / entry['path']).read_bytes()
        # Accepted source becomes the canonical regeneration overlay too.
        replacements[f'lesson-upgrades/content/{lid}.mdx'] = replacements[entry['path']]
        sidecar_path = f'interactions/{lid}.json'
        sidecar = stage / 'incoming' / sidecar_path if entry['sidecar'] else root / sidecar_path
        from validate_interactions import check_sidecar
        require(sidecar.is_file(), 'retain or author a valid sidecar before replacing upgraded source')
        check_sidecar(load(sidecar), nodes[lid], replacements[entry['path']].decode('utf-8'))
        replacements[sidecar_path] = sidecar.read_bytes()
        example_records[lid] = load(stage / 'incoming' / entry['examples'])
        question_records[lid] = load(stage / 'incoming' / entry['assessments'])
    require(replacements, 'no accepted replacements')
    index = load(root / 'lesson-upgrades/index.json')
    ledger_path = 'quality-review-evidence.json'
    ledger = load(root / ledger_path) if (root / ledger_path).exists() else {'schemaVersion': '1.0.0', 'reviews': []}
    for lid, incoming in example_records.items():
        record = next((r for r in index['lessons'] if r['id'] == lid), None)
        require(record is not None, 'newly published lesson needs coordinated canonical-source registration')
        bank_path = record['examplesBank']
        bank = json.loads(replacements[bank_path]) if bank_path in replacements else load(root / bank_path)
        existing = [r for r in bank if r.get('lesson') == lid]
        require({r['id'] for r in existing} <= {r['id'] for r in incoming}, 'preserve existing example IDs or coordinate explicit removal')
        other_ids = {r['id'] for r in bank if r.get('lesson') != lid}
        require(not other_ids.intersection(r['id'] for r in incoming), 'example ID conflicts with other lesson')
        # Optional expectedError preserves the legacy success-only contract.
        # Incoming code has already passed the separate reviewed Docker gate.
        converted = [{k: v for k, v in r.items() if k != 'expectedError' or v is not None} for r in incoming]
        bank = [r for r in bank if r.get('lesson') != lid] + converted
        replacements[bank_path] = (json.dumps(bank, indent=2, ensure_ascii=False) + '\n').encode()
        # Assessment IDs can be referenced by assembled exams; do not remove them.
        incoming_questions = {q['id']: q for q in question_records[lid]}
        found = set()
        for path in sorted((root / 'quizzes').glob('*.json')):
            values = json.loads(replacements[path.relative_to(root).as_posix()]) if path.relative_to(root).as_posix() in replacements else load(path)
            if not isinstance(values, list):
                continue
            related = [q for q in values if q.get('lesson') == lid and 'code' not in q]
            require({q['id'] for q in related} <= incoming_questions.keys(), 'preserve all existing assessment IDs')
            if related:
                found.update(q['id'] for q in related)
                values = [incoming_questions[q['id']] if q in related else q for q in values]
                replacements[path.relative_to(root).as_posix()] = (json.dumps(values, indent=2, ensure_ascii=False) + '\n').encode()
        require(found == incoming_questions.keys(), 'new assessment IDs need explicit bank placement; curate before apply')
        record.update(sourceSha256=digest(replacements[record['path']]), exampleIds=[r['id'] for r in incoming], stdouts=[r['stdout'] for r in incoming], stage='specialist-reviewed-import')
        decision = decisions[lid]
        ledger['reviews'] = [r for r in ledger['reviews'] if r['lessonId'] != lid] + [{
            'lessonId': lid, 'sourceSha256': record['sourceSha256'], 'author': report['authorId'],
            'reviewer': review['reviewer'], 'packageId': report['packageId'], 'archiveSha256': report['archiveSha256'],
            'specialistAuthorUpgraded': True, 'independentlyReviewed': True, 'teachingApproved': True,
            'rubricEvidence': decision['rubric'], 'mathematicsVerified': decision.get('mathematicsVerified') is True,
            'mathematicalEvidence': decision.get('mathematicalEvidence'),
            'executionReceipt': load(stage / 'execution-validation.json'),
        }]
    replacements['lesson-upgrades/index.json'] = (json.dumps(index, indent=2, ensure_ascii=False) + '\n').encode()
    replacements[ledger_path] = (json.dumps(ledger, indent=2, ensure_ascii=False) + '\n').encode()
    changes = []
    for name, after in replacements.items():
        path = (root / safe_name(name)).resolve()
        require(path.is_relative_to(root.resolve()), 'transaction path escape')
        before = path.read_bytes() if path.exists() else None
        changes.append({'path': name, 'before': encode(before), 'beforeSha256': digest(before) if before is not None else None, 'after': encode(after), 'afterSha256': digest(after)})
    return {'schemaVersion': '1.0.0', 'status': 'prepared', 'archiveSha256': report['archiveSha256'], 'reviewer': review['reviewer'], 'changes': changes}


def apply(stage, review, journal, root=ROOT):
    require(not journal.exists(), 'journal must be new')
    require(not journal.resolve().is_relative_to(root.resolve()), 'keep transaction backup outside curriculum')
    state = prepare(stage, review, root)
    save_journal(journal, state)  # flushed atomic backup before the first mutation
    try:
        for change in state['changes']:
            path = root / change['path']
            require((digest(path.read_bytes()) if path.exists() else None) == change['beforeSha256'], 'concurrent edit detected')
            write_atomic(path, base64.b64decode(change['after'], validate=True))
        subprocess.run([sys.executable, str(root / 'scripts/validate.py')], cwd=root, check=True)
        subprocess.run(['node', str(root / 'scripts/check-mdx.mjs')], cwd=root, check=True)
    except BaseException:
        rollback(journal, root)
        raise
    state['status'] = 'applied'
    save_journal(journal, state)
    return state


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    for command in ('plan', 'apply'):
        sub = commands.add_parser(command)
        sub.add_argument('stage', type=Path)
        sub.add_argument('--review', type=Path, required=True)
        if command == 'apply':
            sub.add_argument('--journal', type=Path, required=True)
    commands.add_parser('rollback').add_argument('journal', type=Path)
    args = parser.parse_args()
    if args.command == 'rollback':
        rollback(args.journal)
    elif args.command == 'plan':
        state = prepare(args.stage, args.review)
        print(json.dumps({'mode': 'dry-run', 'paths': [c['path'] for c in state['changes']]}, indent=2))
    else:
        apply(args.stage, args.review, args.journal)
