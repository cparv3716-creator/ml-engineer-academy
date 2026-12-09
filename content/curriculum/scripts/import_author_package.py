"""Stage specialist ZIPs without executing code or overwriting curriculum.

This is a local reviewer tool, not an upload service. All package paths and ownership
come from the trusted catalog/configuration. Applying a candidate is deliberately a
separate reviewed Git operation; stage creates diffs and explicit acceptance gates.
"""
import argparse
import ast
import difflib
import hashlib
import json
import re
import stat
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
MAX_FILES = 3000
MAX_MEMBER = 2 * 1024 * 1024
MAX_TOTAL = 40 * 1024 * 1024


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def unique_json(data):
    def pairs(items):
        result = {}
        for key, value in items:
            require(key not in result, f'duplicate JSON key: {key}')
            result[key] = value
        return result
    return json.loads(data, object_pairs_hook=pairs)


def load(path):
    return unique_json(Path(path).read_text(encoding='utf-8'))


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def safe_name(name):
    require(isinstance(name, str) and name and len(name) <= 220, 'invalid ZIP path')
    require('\\' not in name and ':' not in name and not name.startswith('/'), 'absolute/Windows ZIP path')
    parts = name.split('/')
    require(all(p and p not in ('.', '..') and not p.endswith((' ', '.')) for p in parts), 'ambiguous/traversal ZIP path')
    require(all(not re.match(r'(?i)^(con|prn|aux|nul|com[0-9]|lpt[0-9])(?:\.|$)', p) for p in parts), 'reserved Windows ZIP path')
    require(all(ord(c) >= 32 and c not in '<>"|?*' for c in name), 'invalid ZIP path character')
    require(str(PurePosixPath(name)) == name, 'noncanonical ZIP path')
    return name


def read_archive(path, require_package=True):
    """Bound decompression before extraction; reject links and case collisions."""
    require(Path(path).stat().st_size <= MAX_TOTAL, 'archive too large')
    files, seen, total = {}, set(), 0
    with zipfile.ZipFile(path) as archive:
        require(len(archive.infolist()) <= MAX_FILES, 'too many ZIP members')
        for item in archive.infolist():
            name = safe_name(item.filename.rstrip('/') if item.is_dir() else item.filename)
            key = name.casefold()
            require(key not in seen, 'duplicate/case-colliding ZIP member')
            seen.add(key)
            kind = stat.S_IFMT(item.external_attr >> 16)
            require(kind in (0, stat.S_IFREG, stat.S_IFDIR), 'ZIP special file/link rejected')
            require(not item.flag_bits & 1, 'encrypted ZIP rejected')
            require(item.file_size <= MAX_MEMBER, 'ZIP member too large')
            total += item.file_size
            require(total <= MAX_TOTAL, 'ZIP expanded size too large')
            require(item.file_size <= max(1, item.compress_size) * 200, 'ZIP compression ratio too high')
            if item.is_dir():
                continue
            with archive.open(item) as member:
                data = member.read(MAX_MEMBER + 1)
            require(len(data) == item.file_size and len(data) <= MAX_MEMBER, 'ZIP size mismatch')
            files[name] = data
    if require_package:
        require('package.json' in files, 'missing package.json')
    keys = {name.casefold() for name in files}
    for name in files:
        parts = name.casefold().split('/')
        require(not any('/'.join(parts[:i]) in keys for i in range(1, len(parts))), 'ZIP file/directory prefix collision')
    return files


def catalog(root):
    return {l['id']: l for t in load(root / 'manifest.json')['tracks'] for m in t['modules'] for l in m['lessons']}


def check_example(item, lesson_id, source):
    require(set(item) == {'id', 'lesson', 'code', 'stdout', 'dependencies', 'expectedError'}, 'example contract fields')
    require(item['lesson'] == lesson_id and isinstance(item['id'], str) and item['id'].strip(), 'example identity')
    require(isinstance(item['code'], str) and item['code'].strip(), 'empty code')
    require(item['code'] in source, 'example missing from candidate source')
    ast.parse(item['code'])  # parse only; never exec/eval/import package code
    require(isinstance(item['stdout'], str), 'expected stdout must be text')
    require(isinstance(item['dependencies'], list) and all(isinstance(d, str) for d in item['dependencies']), 'dependencies contract')
    error = item['expectedError']
    if error is not None:
        require(isinstance(error, dict) and set(error) == {'type', 'message'}, 'intentional-error contract')
        require(isinstance(error['type'], str) and re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*', error['type']), 'invalid exception type')
        require(isinstance(error['message'], str) and error['message'], 'intentional error requires exact message')


def stage(archive, ownership, destination, root=ROOT):
    """Never writes root. Output must be fresh and outside the curriculum tree."""
    root, destination = root.resolve(), destination.resolve()
    require(not destination.exists(), 'stage destination already exists')
    require(not destination.is_relative_to(root) and not root.is_relative_to(destination), 'stage must be outside curriculum')
    files = read_archive(archive)
    package = unique_json(files['package.json'].decode('utf-8'))
    require(set(package) == {'schemaVersion', 'packageId', 'authorId', 'lessons'}, 'package contract fields')
    require(package['schemaVersion'] == '1.0.0', 'package version')
    for field in ('packageId', 'authorId'):
        require(isinstance(package[field], str) and re.fullmatch('[a-z0-9]+(?:-[a-z0-9]+)*', package[field]), 'invalid package/author ID')
    config = load(ownership)
    require(config.get('schemaVersion') == '1.0.0', 'ownership version')
    owners = config.get('authors', {})
    require(isinstance(owners, dict) and package['authorId'] in owners, 'author not configured')
    claimed = []
    nodes = catalog(root)
    for author, ids in owners.items():
        require(isinstance(ids, list) and ids and all(i in nodes for i in ids), f'configure exact lesson IDs for {author}')
        claimed.extend(ids)
    require(len(claimed) == len(set(claimed)), 'overlapping author ownership')
    require(isinstance(package['lessons'], list) and package['lessons'], 'empty package')
    accepted, rows, seen_ids, example_ids = {'package.json'}, [], set(), set()
    from validate_interactions import check_sidecar
    from lesson_upgrade_tools import fences
    from assessment_utils import check_question
    for entry in package['lessons']:
        require(isinstance(entry, dict) and set(entry) == {'id', 'path', 'baseSha256', 'sha256', 'sidecar', 'examples', 'assessments'}, 'lesson entry fields')
        lid = entry['id']
        require(lid in owners[package['authorId']] and lid not in seen_ids, 'unowned/duplicate lesson ID')
        seen_ids.add(lid)
        lesson = nodes[lid]
        require(entry['path'] == lesson['path'], 'lesson path does not match catalog')
        paths = [entry['path'], entry['examples'], entry['assessments']]
        require(entry['examples'] == f'examples/{lid}.json' and entry['assessments'] == f'assessments/{lid}.json', 'registry path mismatch')
        if entry['sidecar'] is not None:
            require(entry['sidecar'] == f'interactions/{lid}.json', 'sidecar path mismatch')
            paths.append(entry['sidecar'])
        require(all(p in files for p in paths), 'missing declared package file')
        accepted.update(paths)
        candidate = files[entry['path']]
        require(digest(candidate) == entry['sha256'], 'candidate checksum mismatch')
        require(entry['baseSha256'] is None or isinstance(entry['baseSha256'], str) and re.fullmatch('[a-f0-9]{64}', entry['baseSha256']), 'invalid base checksum')
        source = candidate.decode('utf-8')
        from lesson_structure import check_lesson_structure
        check_lesson_structure(source, lesson)
        # Full static MDX/KaTeX validation remains a separate required gate.
        require(source.startswith(f'---\nid: {lid}\n'), 'candidate identity frontmatter')
        require(f'\nstatus: {lesson["status"]}\n' in source, 'candidate cannot change publication status')
        require(not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', source), 'source control characters')
        examples = unique_json(files[entry['examples']].decode('utf-8'))
        require(isinstance(examples, list), 'examples must be a list')
        for item in examples:
            check_example(item, lid, source)
            require(item['id'] not in example_ids, 'duplicate example ID')
            example_ids.add(item['id'])
        python_blocks = [code for language, code in fences(source) if language == 'python']
        from collections import Counter
        require(Counter(python_blocks) == Counter(e['code'] for e in examples), 'example registry/fence mismatch')
        questions = unique_json(files[entry['assessments']].decode('utf-8'))
        require(isinstance(questions, list), 'assessments must be a list')
        for question in questions:
            require(question['lesson'] == lid, 'assessment ownership')
            check_question(question, source)
            require(question['id'] not in example_ids, 'duplicate assessment ID')
            example_ids.add(question['id'])
        if entry['sidecar']:
            require(lesson['status'] == 'published', 'planned lesson sidecar needs backend publication coordination')
            check_sidecar(unique_json(files[entry['sidecar']].decode('utf-8')), lesson, source)
        live_path = (root / entry['path']).resolve()
        require(live_path.is_relative_to(root), 'live path escapes curriculum')
        live = live_path.read_bytes() if live_path.exists() else None
        current = digest(live) if live is not None else None
        comparison = 'unchanged' if current == entry['sha256'] else 'replacement-proposed' if current == entry['baseSha256'] else 'conflict'
        rows.append({'lessonId': lid, 'path': entry['path'], 'currentSha256': current, 'incomingSha256': entry['sha256'], 'baseSha256': entry['baseSha256'], 'comparison': comparison, 'published': lesson['status'] == 'published', 'exampleCount': len(examples), 'assessmentCount': len(questions), 'sidecarPresent': entry['sidecar'] is not None,
                     'gates': {'staticMdxKatex': 'pending', 'codeSecurityReview': 'pending', 'isolatedExecution': 'pending', 'independentEducationalReview': 'pending', 'registryReconciliation': 'pending', 'replacementDecision': 'pending'}})
    require(set(files) == accepted, 'undeclared package files (scripts, schemas and metadata cannot be imported)')
    # No bytes are written until the entire archive passes preflight.
    destination.mkdir(parents=True)
    for name, data in files.items():
        target = destination / 'incoming' / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    for row in rows:
        live_path = root / row['path']
        before = live_path.read_text(encoding='utf-8') if live_path.exists() else ''
        after = files[row['path']].decode('utf-8')
        diff = ''.join(difflib.unified_diff(before.splitlines(True), after.splitlines(True), fromfile='current/' + row['path'], tofile='incoming/' + row['path']))
        (destination / f'{row["lessonId"]}.diff').write_text(diff, encoding='utf-8')
    report = {'schemaVersion': '1.0.0', 'packageId': package['packageId'], 'authorId': package['authorId'], 'archiveSha256': digest(Path(archive).read_bytes()), 'ownershipSha256': digest(Path(ownership).read_bytes()), 'incomingFileSha256': {p: digest(b) for p, b in files.items()}, 'mode': 'dry-run-only', 'lessons': rows, 'applied': False}
    save(destination / 'report.json', report)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('--ownership', type=Path, required=True)
    parser.add_argument('--stage', type=Path, required=True)
    args = parser.parse_args()
    try:
        report = stage(args.archive, args.ownership, args.stage)
    except (ValueError, AssertionError, KeyError, UnicodeError, zipfile.BadZipFile) as error:
        parser.exit(2, f'Rejected package: {error}\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
