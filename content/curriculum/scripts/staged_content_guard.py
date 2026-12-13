"""Protect approved specialist source snapshots from legacy generators."""
import hashlib
import json
from pathlib import Path


def verify(root):
    receipt = root / 'references/four-author-staging.json'
    if not receipt.exists():
        return False
    data = json.loads(receipt.read_text(encoding='utf-8'))
    accepted = json.loads((root / 'references/four-author-acceptance.json').read_text(encoding='utf-8'))
    assert set(data['lessonIds']) == {r['lessonId'] for r in accepted['lessons']}, 'staged coverage drift'
    final_path = root / 'references/chatgpt3-staging.json'
    final = json.loads(final_path.read_text(encoding='utf-8')) if final_path.exists() else None
    final_rows = []
    if final:
        assert final['baselineSourceHashes'] == data['chatgpt3SourceHashes'], 'final source baseline drift'
        final_rows = json.loads((root/'references/chatgpt3-acceptance.json').read_text(encoding='utf-8'))['lessons']
        assert set(final['lessonIds']) == set(data['chatgpt3SourceHashes']) == {r['lessonId'] for r in final_rows}, 'final assignment coverage drift'
        assert hashlib.sha256((root/'quizzes/chatgpt3-examples.json').read_bytes()).hexdigest() == final['coreRegistrySha256'], 'final registry drift'
    for row in accepted['lessons'] + final_rows:
        for name in (row['path'], 'lesson-upgrades/content/' + row['lessonId'] + '.mdx'):
            assert hashlib.sha256((root / name).read_bytes()).hexdigest() == row['candidateSha256'], 'approved source drift: ' + name
        side = root / 'interactions' / (row['lessonId'] + '.json')
        assert hashlib.sha256(side.read_bytes()).hexdigest() == row['candidateSidecarSha256'], 'approved sidecar drift'
    registry = root / 'quizzes/four-author-examples.json'
    assert hashlib.sha256(registry.read_bytes()).hexdigest() == data['coreRegistrySha256'], 'approved example registry drift'
    nodes = {l['id']:l for t in json.loads((root/'manifest.json').read_text(encoding='utf-8'))['tracks'] for m in t['modules'] for l in m['lessons']}
    final_hashes = {r['lessonId']:r['candidateSha256'] for r in final_rows}
    for lid, historical in data['chatgpt3SourceHashes'].items():
        expected = final_hashes[lid] if final else historical
        path = root / nodes[lid]['path']
        assert (hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else None) == expected, 'excluded author 03 source drift'
    return True


def refuse_legacy_write(root):
    if (root / 'references/four-author-staging.json').exists():
        raise AssertionError('Specialist sources are staged; legacy generation is disabled. Use a reviewed content transaction.')
