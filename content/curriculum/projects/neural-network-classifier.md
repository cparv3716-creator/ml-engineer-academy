# Neural network classifier

Status: published educational project. Code and automated tests are included; this is not an application integration.

## Problem statement and business motivation
Compare a train-only standardized multilayer perceptron to a simple baseline on a reproducible multiclass task.

## Dataset
Bundled sklearn Iris dataset, originating with Fisher/UCI; see official load_iris documentation and its dataset description.

## Prerequisites
deep-learning-backpropagation-and-chain-rule, eda-data-leakage. Python 3.12 or newer for the tested environment; see the curriculum README for dependency installation.

## Architecture
Bundled data → stratified 80/20 split → training-only scaler + 16-unit MLP → held-out accuracy, macro F1 and confusion matrix.

## Implementation steps
1. Read the complete solution and write the input/output contract in your own words.
2. Reimplement it in a separate learner directory, preserving edge behavior.
3. Run the normal example, then attempt empty/invalid inputs before reading the tests.
4. Compare against the reference solution and explain differences.
5. Record environment, command, inputs and results; do not invent success metrics.

## Complete code and execution
The complete runnable implementation is [code/neural_classifier.py](code/neural_classifier.py). From `content/curriculum` run:

```text
python projects/code/neural_classifier.py
```

For visualization, choose a new output filename each time: existing files are intentionally not overwritten.

## Evaluation
Run records actual metrics. Tests check counts, finite normalized probabilities and confusion-matrix totals, not a hardcoded quality target.

Run `python -m pytest tests -q` from the curriculum directory for automated checks. Rubric: correct normal behavior 40%, edge cases 30%, clear contract and limitations 20%, reproducible execution 10%. A solution must handle its critical failure cases to pass, regardless of total points.

## Expected deliverables
- Runnable source and dependency/environment record.
- One normal output plus tests of boundary and invalid input.
- A short explanation of denominators, types, assumptions and limitations.
- No private data or generated artifact committed by default.

## Common errors
Confusing missing with zero, assuming file paths are relative to the repository root, catching every exception silently, and claiming real-world quality from a tiny teaching example. Preserve the specific input validation and avoid `eval` for any input.

## Extension challenges
Select architecture only with cross-validation inside training; add a second untouched test evaluation protocol before any tuning.

Extensions are assessed separately; they are not included in the published solution or claimed test coverage.
