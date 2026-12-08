# SQL analysis

Status: published educational project. Code and automated tests are included; this is not an application integration.

## Problem statement and business motivation
Move aggregation toward stored data and understand the SQL distinction between rows and non-NULL values.

## Dataset
datasets/study_sessions.csv loaded into an ephemeral in-memory SQLite table.

## Prerequisites
python-basic-problem-solving, data-tools-series-dataframes-and-inspection. Python 3.12 or newer for the tested environment; see the curriculum README for dependency installation.

## Architecture
Validate CSV → parameterized inserts → primary-key-constrained table → GROUP BY query → Python parity check.

## Implementation steps
1. Read the complete solution and write the input/output contract in your own words.
2. Reimplement it in a separate learner directory, preserving edge behavior.
3. Run the normal example, then attempt empty/invalid inputs before reading the tests.
4. Compare against the reference solution and explain differences.
5. Record environment, command, inputs and results; do not invent success metrics.

## Complete code and execution
The complete runnable implementation is [code/sql_analysis.py](code/sql_analysis.py). From `content/curriculum` run:

```text
python projects/code/sql_analysis.py
```

For visualization, choose a new output filename each time: existing files are intentionally not overwritten.

## Evaluation
SQL report must equal the Python report exactly; COUNT(*) includes rows whose minutes are NULL, COUNT(minutes) does not.

Run `python -m pytest tests -q` from the curriculum directory for automated checks. Rubric: correct normal behavior 40%, edge cases 30%, clear contract and limitations 20%, reproducible execution 10%. A solution must handle its critical failure cases to pass, regardless of total points.

## Expected deliverables
- Runnable source and dependency/environment record.
- One normal output plus tests of boundary and invalid input.
- A short explanation of denominators, types, assumptions and limitations.
- No private data or generated artifact committed by default.

## Common errors
Confusing missing with zero, assuming file paths are relative to the repository root, catching every exception silently, and claiming real-world quality from a tiny teaching example. Preserve the specific input validation and avoid `eval` for any input.

## Extension challenges
Add a mentor table and compare one-to-many vs many-to-one joins; test row multiplication explicitly.

Extensions are assessed separately; they are not included in the published solution or claimed test coverage.
