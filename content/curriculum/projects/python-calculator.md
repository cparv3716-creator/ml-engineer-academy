# Python calculator

Status: published educational project. Code and automated tests are included; this is not an application integration.

## Problem statement and business motivation
Make arithmetic available through a predictable command-line contract without executing input as code.

## Dataset
Command-line numeric operands; no dataset.

## Prerequisites
python-functions. Python 3.12 or newer for the tested environment; see the curriculum README for dependency installation.

## Architecture
Parse operation and two floats → validate → compute → display or explicit CLI error.

## Implementation steps
1. Read the complete solution and write the input/output contract in your own words.
2. Reimplement it in a separate learner directory, preserving edge behavior.
3. Run the normal example, then attempt empty/invalid inputs before reading the tests.
4. Compare against the reference solution and explain differences.
5. Record environment, command, inputs and results; do not invent success metrics.

## Complete code and execution
The complete runnable implementation is [code/calculator.py](code/calculator.py). From `content/curriculum` run:

```text
python projects/code/calculator.py divide 7 2
```

For visualization, choose a new output filename each time: existing files are intentionally not overwritten.

## Evaluation
Result 3.5; division by zero, invalid operations, nonfinite inputs and overflow must fail.

Run `python -m pytest tests -q` from the curriculum directory for automated checks. Rubric: correct normal behavior 40%, edge cases 30%, clear contract and limitations 20%, reproducible execution 10%. A solution must handle its critical failure cases to pass, regardless of total points.

## Expected deliverables
- Runnable source and dependency/environment record.
- One normal output plus tests of boundary and invalid input.
- A short explanation of denominators, types, assumptions and limitations.
- No private data or generated artifact committed by default.

## Common errors
Confusing missing with zero, assuming file paths are relative to the repository root, catching every exception silently, and claiming real-world quality from a tiny teaching example. Preserve the specific input validation and avoid `eval` for any input.

## Extension challenges
Add decimal arithmetic as an explicit mode and test rounding rules.

Extensions are assessed separately; they are not included in the published solution or claimed test coverage.
