"""Consistent machine-readable answer contracts for curated question banks."""
import re


def add_choices(item, correct_letter):
    choices = re.findall(r'([ABC]):\s*(.*?)(?=(?:;\s*|,\s*)[ABC]:|$)',item['prompt'],re.S)
    if len(choices) < 2 or correct_letter not in dict(choices):
        raise ValueError(f"Missing explicit choices: {item['id']}")
    item['options'] = [text.strip().rstrip('.;,') for _,text in choices]
    item['correctOption'] = [letter for letter,_ in choices].index(correct_letter)
    item['answer'] = item['options'][item['correctOption']]
    return item


def check_question(item, lesson_text):
    for field in ('id','lesson','type','prompt','answer','explanation','difficulty','learningObjective'):
        assert item.get(field), f'missing question field {field}'
    assert item['type'] in ('coding','mathematical','debugging','mcq','output-prediction'), 'unknown question type'
    assert item['difficulty'] in ('beginner','intermediate','advanced'), 'invalid difficulty'
    objectives = lesson_text.split('## Learning objectives\n',1)[1].split('## Prerequisites\n',1)[0]
    assert f"`{item['learningObjective']}`" in objectives, 'unknown learning objective'
    if item['type'] == 'mcq':
        assert len(item.get('options',[])) >= 2, 'MCQ requires explicit options'
        assert len(set(item['options'])) == len(item['options']), 'duplicate MCQ options'
        index = item.get('correctOption')
        assert type(index) is int and 0 <= index < len(item['options']), 'invalid correct option'
        assert item['answer'] == item['options'][index], 'MCQ answer mismatch'
