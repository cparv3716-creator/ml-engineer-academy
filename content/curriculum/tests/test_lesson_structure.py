"""Natural teaching structure keeps identity, prerequisites and assessment links."""
import copy
import hashlib
import json
import pytest
from lesson_structure import check_lesson_structure, objective_ids, code_not_applicable
from assessment_utils import check_question

LESSON = {'id': 'fixture-natural-lesson', 'title': 'A natural lesson', 'status': 'published', 'prerequisites': ['python-functions']}
SOURCE = '''---
id: fixture-natural-lesson
title: "A natural lesson"
status: published
---

# A natural lesson

## Before you start
Required lesson IDs: `python-functions`.

## What you will discover
Trace the result and explain why it changes. Objective ID: `fixture-understand`.

## Work through a concrete case
Predictions let us compare the observed result with our reasoning.

## Try it, then explain your result
Why does a correct output still need an explanation?
'''


def test_natural_structure_requires_no_mechanical_headings_or_word_count():
    check_lesson_structure(SOURCE, LESSON)
    assert objective_ids(SOURCE) == {'fixture-understand'}
    question = {'id': 'question-one', 'lesson': LESSON['id'], 'type': 'mcq', 'prompt': 'What is checked?', 'answer': 'Reasoning', 'explanation': 'Explain why a result follows.', 'difficulty': 'beginner', 'learningObjective': 'fixture-understand', 'options': ['Reasoning', 'Length'], 'correctOption': 0}
    check_question(question, SOURCE)
    question['learningObjective'] = 'invented-objective'
    with pytest.raises(AssertionError, match='unknown learning objective'):
        check_question(question, SOURCE)


@pytest.mark.parametrize('old,new,message', [
    ('id: fixture-natural-lesson', 'id: someone-else', 'frontmatter mismatch'),
    ('status: published', 'status: draft', 'frontmatter mismatch'),
    ('title: "A natural lesson"', 'title: "Wrong title"', 'mismatched lesson title'),
    ('# A natural lesson', '# Wrong title', 'mismatched lesson title'),
    ('Objective ID:', 'Example ID:', 'learning objective'),
    ('Required lesson IDs: `python-functions`.', 'Required lesson IDs: none.', 'prerequisite drift'),
    ('id: fixture-natural-lesson', 'id: fixture-natural-lesson\nid: fixture-natural-lesson', 'duplicate frontmatter'),
])
def test_natural_structure_preserves_required_invariants(old,new,message):
    with pytest.raises(AssertionError, match=message):
        check_lesson_structure(SOURCE.replace(old,new), LESSON)


def test_objective_in_code_does_not_invent_an_assessment_target():
    assert 'fake-objective' not in objective_ids(SOURCE + '\n```text\nObjective ID: `fake-objective`.\n```\n')


def test_conceptual_exception_is_explicit_and_source_bound(tmp_path):
    assert not code_not_applicable(tmp_path, LESSON, SOURCE)
    record = {'lessonId': LESSON['id'], 'sourceSha256': hashlib.sha256(SOURCE.encode()).hexdigest(), 'code': 'not-applicable', 'reason': 'This unit assesses architectural decisions rather than executable Python.', 'reviewer': 'fixture-reviewer'}
    (tmp_path / 'lesson-applicability.json').write_text(json.dumps({'schemaVersion': '1.0.0', 'lessons': [record]}))
    assert code_not_applicable(tmp_path, LESSON, SOURCE)
    with pytest.raises(AssertionError, match='stale applicability'):
        code_not_applicable(tmp_path, LESSON, SOURCE + ' Changed.')


def test_old_objectives_do_not_require_the_original_heading_order():
    source = SOURCE.replace('## What you will discover\nTrace the result and explain why it changes. Objective ID: `fixture-understand`.', '## Learning objectives\n- `fixture-understand`: trace the result and explain why it changes.')
    assert objective_ids(source) == {'fixture-understand'}
    check_lesson_structure(source, LESSON)


def test_display_math_normalization_preserves_fences_and_expands_both_boundaries():
    import subprocess
    from import_author_package import ROOT
    script = """import {normalizeDisplayMath as n} from './scripts/static-content.mjs';
const source='$$a+b$$\\n$$a+\\nb$$\\n```python\\nprint(\"$$literal$$\")\\n```';
console.log(JSON.stringify(n(source)));
"""
    result = subprocess.run(['node', '--input-type=module', '-e', script], cwd=ROOT, capture_output=True, text=True, encoding='utf-8', check=True)
    assert json.loads(result.stdout) == '$$\na+b\n$$\n$$\na+\nb\n$$\n```python\nprint("$$literal$$")\n```'
