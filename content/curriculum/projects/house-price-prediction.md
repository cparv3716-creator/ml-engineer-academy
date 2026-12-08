# House price prediction

Status: planned. This is a project specification, not a completed implementation.

## Problem statement and business motivation
Build and evaluate a reproducible house price prediction workflow that informs a clearly stated decision. Define the target, prediction time, users and error costs before training.

## Dataset
California Housing via sklearn fetch_california_housing; district median values, not individual sale prices. Verify source and redistribution terms. Data is not bundled. Before implementation, record source URL, version/date, license, checksum, schema, sensitive fields and allowed use. Dataset availability and terms require review; no fabricated observations or results are supplied.

## Prerequisites
Python, tabular analysis, leakage-safe splitting, relevant modeling track and evaluation. Exact lesson prerequisites will be assigned when the implementation is authored; an empty prerequisite list is not a claim that this is beginner-ready.

## Architecture
Permitted data → schema/provenance audit → task-appropriate split → baseline → proposed model/system → independent evaluation → versioned deliverables. Production projects additionally require tested deployment and rollback evidence.

## Implementation steps
1. Settle the data rights, target and prediction-time contract.
2. Create a small reproducible input and baseline with an explicit split policy.
3. Implement preprocessing and the relevant model/system without crossing evaluation boundaries.
4. Run the evaluation below and inspect failure slices.
5. Package tested source, environment, provenance and a limitations report.

## Complete code
Pending. No runnable solution, training result, integration or deployment is claimed.

## Evaluation
District-level MAE/RMSE with geographic split, mean baseline, residual maps; avoid individual-home claims.

## Expected deliverables
Source, rerunnable checks, data manifest, environment record, baseline comparison, actual evaluation output and limitations/model card. Production variants require observed operational evidence as well.

## Common errors
Data leakage, unverified licenses, test-set tuning, unsupported performance claims, exposing private data, and confusing a prototype with production evidence.

## Extension challenges
Investigate distribution shift, resource costs, subgroup failures and reproducibility under an independently recreated environment after the core implementation passes.
