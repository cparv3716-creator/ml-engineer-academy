"""Teaching-critical distinctions in generated statement walkthroughs."""
import ast
from guided_code import explain,is_generator,walkthrough
from refresh_code_walkthroughs import without_generated_walks


def test_generator_body_is_deferred_not_executed_by_creation():
    node=ast.parse('def values():\n    yield 2').body[0]
    assert is_generator(node)
    assert 'first next/iteration request' in explain(node)
    assert 'suspend' in walkthrough('def values():\n    yield 2')[1]['explanation']


def test_nested_generator_does_not_make_outer_function_a_generator():
    node=ast.parse('def outer():\n    def inner():\n        yield 2\n    return inner').body[0]
    assert not is_generator(node)


def test_function_signature_preserves_variable_arguments_and_defaults():
    node=ast.parse('def wrapper(value=2,*args,**kwargs):\n    return value').body[0]
    explanation=explain(node)
    assert 'value=2, *args, **kwargs' in explanation


def test_item_assignment_is_explained_as_mutation_not_name_rebinding():
    explanation=explain(ast.parse('values[0]=2').body[0])
    assert 'mutate an existing object' in explanation


def test_async_call_is_distinguished_from_running_the_body():
    explanation=explain(ast.parse('async def fetch():\n    return 2').body[0])
    assert 'awaited or scheduled' in explanation


def test_decorator_and_docstring_are_not_explained_as_function_calls():
    steps=walkthrough('@tracked\ndef calculate(value):\n    """Explain value."""\n    return value')
    assert 'decorator' in steps[0]['explanation']
    assert 'does not print' in steps[2]['explanation']


def test_generator_return_is_not_explained_as_another_yielded_item():
    steps=walkthrough('def values():\n    yield 2\n    return 3')
    assert 'StopIteration.value' in steps[2]['explanation']


def test_walkthrough_refresh_retains_following_authored_lab_and_code():
    source='Keep this explanation.\n\n```python\nvalue=2\n```\n\n### Guided code walkthroughs\nOld generated steps.\n\n### Guided teaching lab\nKeep these hints and worked solution.'
    cleaned=without_generated_walks(source)
    assert 'Old generated steps' not in cleaned
    assert 'Keep this explanation.' in cleaned
    assert '```python\nvalue=2\n```' in cleaned
    assert 'Keep these hints and worked solution.' in cleaned
