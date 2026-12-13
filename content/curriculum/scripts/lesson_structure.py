"""Structural checks independent of editorial heading names or ordering.

Pedagogical approval is a reviewed decision, not a word-count/heading heuristic.
Static MDX/KaTeX and registry validators remain separate mandatory checks.
"""
import hashlib
import json
import re


def objective_ids(source):
    """Explicit stable objective declarations; headings may be natural/reordered."""
    without_code = re.sub(r'```[^\n]*\n.*?\n```', '', source, flags=re.S)
    declared = set(re.findall(r'Objective ID:\s*`([a-z0-9]+(?:-[a-z0-9]+)*)`', without_code))
    # Existing lessons use `stable-id`: objective prose under this heading.
    # Accept it regardless of where the section appears or what follows it.
    legacy = re.search(r'^## Learning objectives\s*\n(.*?)(?=^## |\Z)', without_code, re.M | re.S)
    if legacy:
        declared.update(re.findall(r'^\s*-\s*`([a-z0-9]+(?:-[a-z0-9]+)*)`:', legacy.group(1), re.M))
    return declared


def frontmatter(source):
    assert source.startswith('---\n'), 'missing frontmatter'
    parts = source.split('\n---\n', 1)
    assert len(parts) == 2, 'unterminated frontmatter'
    values = {}
    for line in parts[0][4:].splitlines():
        match = re.fullmatch(r'(id|title|status):\s*(.+)', line)
        assert match, 'unsupported frontmatter field or syntax'
        key, value = match.groups()
        assert key not in values, 'duplicate frontmatter field'
        if value.startswith('"'):
            value = json.loads(value)
        elif value.startswith("'") and value.endswith("'"):
            value = value[1:-1].replace("''", "'")
        values[key] = value
    assert set(values) == {'id', 'title', 'status'}, 'incomplete frontmatter'
    return values, parts[1]


def check_lesson_structure(source, lesson, status=None, check_prerequisites=True):
    assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', source), f'control character in {lesson["id"]}'
    metadata, body = frontmatter(source)
    assert metadata['id'] == lesson['id'] and metadata['status'] == (status or lesson['status']), 'frontmatter mismatch'
    assert isinstance(metadata['title'], str) and metadata['title'].strip(), 'missing frontmatter title'
    # Ignore fenced examples containing a literal Markdown title.
    prose = re.sub(r'```[^\n]*\n.*?\n```', '', body, flags=re.S)
    titles = re.findall(r'^# (.+)$', prose, re.M)
    # Catalog labels may be shorter than the authored teaching title.
    assert titles == [metadata['title']], 'missing or mismatched lesson title'
    assert objective_ids(source), 'missing explicit learning objective IDs'
    parents = ', '.join(f'`{p}`' for p in lesson['prerequisites']) or 'none'
    if check_prerequisites:
        assert f'Required lesson IDs: {parents}.' in prose, 'visible prerequisite drift'
    assert re.search(r'[A-Za-z].*[.!?]', prose), 'missing explanatory prose'


def code_not_applicable(root, lesson, source):
    """A conceptual unit may omit Python only through a source-bound declaration."""
    path = root / 'lesson-applicability.json'
    if not path.exists():
        return False
    data = json.loads(path.read_text(encoding='utf-8'))
    assert data['schemaVersion'] == '1.0.0', 'applicability version'
    declarations = data['lessons']
    assert len({x['lessonId'] for x in declarations}) == len(declarations), 'duplicate applicability lesson'
    record = next((r for r in declarations if r['lessonId'] == lesson['id']), None)
    if record is None:
        return False
    assert record['sourceSha256'] == hashlib.sha256(source.encode('utf-8')).hexdigest(), 'stale applicability declaration'
    assert record['code'] == 'not-applicable', 'unsupported applicability decision'
    assert isinstance(record['reason'], str) and len(record['reason'].strip()) >= 30, 'justify conceptual code exception'
    assert isinstance(record['reviewer'], str) and record['reviewer'].strip(), 'missing applicability reviewer'
    return True
