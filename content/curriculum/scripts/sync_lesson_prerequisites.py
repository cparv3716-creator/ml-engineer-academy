"""Keep visible requirements consistent without replacing authored explanations."""
import json
import re
from build_catalog import ROOT


def sync():
    manifest = json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))
    nodes = {l['id']:l for t in manifest['tracks'] for m in t['modules'] for l in m['lessons']}
    for lesson in nodes.values():
        if lesson['status'] != 'published':
            continue
        path = ROOT/lesson['path']
        text = path.read_text(encoding='utf-8')
        marker = 'Required lesson IDs: '
        requirements = ', '.join(f'`{lid}`' for lid in lesson['prerequisites']) or 'none'
        def replace(match):
            notes = match.group(1).strip()
            if notes.startswith(marker):
                notes = notes.split('\n\n',1)[1] if '\n\n' in notes else ''
            if notes == ', '.join(lesson['prerequisites']):
                notes = ''
            return '## Prerequisites\n'+marker+requirements+'.\n\n'+(notes+'\n\n' if notes else '')
        text = re.sub(r'## Prerequisites\n(.*?)(?=## )',replace,text,flags=re.S)
        path.write_text(text,encoding='utf-8',newline='\n')


if __name__ == '__main__':
    sync()
