# Data visualization

Status: published educational project. Code and automated tests are included; this is not an application integration.

## Problem statement and business motivation
Communicate group summaries without concealing their denominators or suggesting causal effects.

## Dataset
datasets/study_sessions.csv; synthetic teaching fixture, CC0-1.0.

## Prerequisites
data-tools-series-dataframes-and-inspection. Python 3.12 or newer for the tested environment; see the curriculum README for dependency installation.

## Architecture
Validated CSV report → zero-based bars + labels + text description → accessible standalone SVG.

## Implementation steps
1. Read the complete solution and write the input/output contract in your own words.
2. Reimplement it in a separate learner directory, preserving edge behavior.
3. Run the normal example, then attempt empty/invalid inputs before reading the tests.
4. Compare against the reference solution and explain differences.
5. Record environment, command, inputs and results; do not invent success metrics.

## Complete code and execution
The complete runnable implementation is [code/visualization.py](code/visualization.py). From `content/curriculum` run:

```text
python projects/code/visualization.py study-report.svg
```

For visualization, choose a new output filename each time: existing files are intentionally not overwritten.

## Evaluation
Parse output as XML; verify labels 37.5/35.0 and n=2/3, n=3/3; manually inspect at narrow and wide sizes.

Run `python -m pytest tests -q` from the curriculum directory for automated checks. Rubric: correct normal behavior 40%, edge cases 30%, clear contract and limitations 20%, reproducible execution 10%. A solution must handle its critical failure cases to pass, regardless of total points.

## Expected deliverables
- Runnable source and dependency/environment record.
- One normal output plus tests of boundary and invalid input.
- A short explanation of denominators, types, assumptions and limitations.
- No private data or generated artifact committed by default.

## Common errors
Confusing missing with zero, assuming file paths are relative to the repository root, catching every exception silently, and claiming real-world quality from a tiny teaching example. Preserve the specific input validation and avoid `eval` for any input.

## Extension challenges
Recreate in Matplotlib or Plotly, show individual observations, and explain missingness in an adjacent panel.

Extensions are assessed separately; they are not included in the published solution or claimed test coverage.
