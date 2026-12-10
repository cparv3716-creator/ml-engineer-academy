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
    for row in accepted['lessons']:
        for name in (row['path'], 'lesson-upgrades/content/' + row['lessonId'] + '.mdx'):
            assert hashlib.sha256((root / name).read_bytes()).hexdigest() == row['candidateSha256'], 'approved source drift: ' + name
        side = root / 'interactions' / (row['lessonId'] + '.json')
        assert hashlib.sha256(side.read_bytes()).hexdigest() == row['candidateSidecarSha256'], 'approved sidecar drift'
    registry = root / 'quizzes/four-author-examples.json'
    assert hashlib.sha256(registry.read_bytes()).hexdigest() == data['coreRegistrySha256'], 'approved example registry drift'
    nodes = {l['id']:l for t in json.loads((root/'manifest.json').read_text(encoding='utf-8'))['tracks'] for m in t['modules'] for l in m['lessons']}
    for lid, expected in data['chatgpt3SourceHashes'].items():
        path = root / nodes[lid]['path']
        assert (hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else None) == expected, 'excluded author 03 source drift'
    return True


def refuse_legacy_write(root):
    if (root / 'references/four-author-staging.json').exists():
        raise AssertionError('Specialist sources are staged; legacy generation is disabled. Use a reviewed content transaction.')
