"""Common layout helpers for topic-specific, reviewed educational records."""
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from author_python_data import author


def lesson(id, *, intro, theory, intuition, code, library, result, reasoning,
           exercise, solution, solution_code, quiz, explanation, mistakes,
           application, limits, compare, reference, **extra):
    """Keep every substantive explanation and checked result in authored data."""
    record=dict(
        id=id, intro=intro,
        objective=f"apply {id.split('-',1)[1].replace('-',' ')} to a small reproducible problem, verify the result, and diagnose the failure described below",
        why=application+' The aim is to replace an implicit assumption with an explicit, inspectable operation. Before adopting the technique in a larger pipeline, establish what one input item means and what should happen when it is missing, invalid or repeated.',
        application=application,
        intuition=intuition,
        theory=theory,
        math='The relevant calculation or logical invariant in this lesson is: '+reasoning,
        symbols='All quantities in the worked example refer to the small values explicitly shown, not a real study or a measured production workload. Counts refer to records or operations; units such as bytes, seconds and rows must not be interchanged. Python indexing starts at zero, and a half-open slice excludes its stop position.',
        walk=reasoning+' First write the intended result without running code. Next evaluate the expression or operation on the smallest valid input. Finally inspect the boundary assertion and explain which assumption it tests. Preserve the original input when comparing two implementations so mutation does not accidentally change the experiment.',
        numeric=reasoning,
        code=code, library=library,
        professional=compare+' The second block is independent: it imports its own dependencies and constructs its own input. Read the API call together with its arguments, because a method name alone does not specify ordering, missingness, copying or error behavior.',
        output=result,
        diagram=extra.pop('diagram','declared input -> checked operation -> expected result\ninvalid or ambiguous input -> explicit policy or error'),
        practical=application+' Save the transformation with the input schema and the checks, rather than keeping only a final screenshot. A colleague should be able to rerun the same small fixture and explain any changed result after an upgrade.',
        assumptions=extra.pop('assumptions','The examples use trusted, small, in-memory teaching inputs and Python 3.12 or later. They do not establish throughput, independence of observations or suitability for confidential data. Validate external input before applying the operation; type annotations and illustrative schemas do not enforce themselves.'),
        advantages=extra.pop('advantages',intuition+' The explicit checked result makes the operation easier to review, teach and change than a long notebook with hidden state.'),
        limitations=limits,
        mistakes=mistakes,
        compare=compare,
        exercise=exercise,solution=solution,solution_code=solution_code,
        math_exercise='Without executing the program, explain the following result and identify its denominator or invariant: '+reasoning,
        math_answer=reasoning+' The important step is preserving the same definition of an observation throughout the calculation; changing the definition can produce a different, equally executable answer to a different question.',
        quiz=quiz,quiz_explanation=explanation,
        project=extra.pop('project',application+' Extend the worked exercise to two normal inputs and one edge case. Specify the accepted input fields, the expected output shape or type, and the behavior when an assumption fails.'),
        interview=extra.pop('interview','How would you distinguish a correct result from a result that happens to look plausible? Answer: '+mistakes+' Demonstrate the difference with the smallest counterexample, then add an assertion that fails for the incorrect implementation.'),
        summary=intro+' Remember the checked outcome: '+result+' The main caution is: '+limits,
        references=reference,
    )
    record.update(extra)
    return record


def write(records):
    for record in records:author(record)
