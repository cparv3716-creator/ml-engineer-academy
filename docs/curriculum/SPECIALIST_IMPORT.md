# Current intake status

Four raw author packages have now arrived; they have not been imported. The exact five-author manifest-based ownership map and complete audit are in [FIVE_AUTHOR_INTEGRATION_PLAN.md](FIVE_AUTHOR_INTEGRATION_PLAN.md). Its current intake findings supersede the original no-packages checkpoint below. The confirmed 42-preset frontend registry is pinned in references/confirmed-experiment-presets.json; author-invented presets remain invalid. No validation rule is bypassed for source packages or evidence assets.

---

# Specialist author package integration

This workflow preserves `46e952a` and never regenerates the 226 upgraded lessons.
No specialist package has arrived. Five actual author identities and their exact
lesson assignments must be configured by the coordinator in a local copy of
`content/curriculum/imports/ownership.template.json`. Empty or overlapping assignments
are rejected; no five-way split is assumed. The backend owns publication of the 59
planned lessons. Staging does not change catalog statuses.

## Package contract

A ZIP contains only `package.json` and the files it declares. Paths are relative
to `content/curriculum`; there is no wrapper directory. Text is UTF-8 with LF.

```json
{
  "schemaVersion": "1.0.0",
  "packageId": "author-one-batch-one",
  "authorId": "coordinator-assigned-author",
  "lessons": [{
    "id": "python-python-introduction",
    "path": "lessons/python/python-python-introduction.mdx",
    "baseSha256": "SHA256_OF_EXISTING_SOURCE_OR_NULL_FOR_ABSENT_SOURCE",
    "sha256": "SHA256_OF_INCOMING_SOURCE",
    "sidecar": "interactions/python-python-introduction.json",
    "examples": "examples/python-python-introduction.json",
    "assessments": "assessments/python-python-introduction.json"
  }]
}
```

Use actual lowercase SHA-256 values; the explanatory strings above are not valid
checksums. `sidecar` may be null for staging, but accepting a replacement still
requires a valid incoming or retained sidecar. Every Python fence is registered
exactly once, including optional framework snippets. Example records contain
`id`, `lesson`, `code`, `stdout`, `dependencies` and `expectedError` (null, or
`{"type":"ValueError","message":"exact message"}`). Expected output is exact,
including newlines. An intentional runtime error is not treated as a passing
successful example. Syntax-error teaching fences currently require curation
before staging. Dependencies are declarations, never installation instructions.
Assessment records use the existing question contract and real objective IDs.

## Stage and compare

From `content/curriculum`, with its validation venv:

```powershell
.venv/Scripts/python.exe scripts/import_author_package.py C:/incoming/author.zip --ownership C:/incoming/ownership.json --stage C:/incoming/review-author-one
node scripts/check-author-package.mjs C:/incoming/review-author-one
```

Staging is a dry run: it validates ownership, exact paths, checksums, UTF-8,
registry coverage, answer consistency and sidecar ranges. It extracts only after
the whole archive passes preflight, outside the live curriculum. It rejects ZIP
traversal, links, special files, Windows aliases/ADS, encryption, collisions,
undeclared scripts, excessive expansion and oversized members. Static compilation
rejects executable MDX and validates KaTeX without evaluating generated code.
Read each `.diff`, source, registry and sidecar. Compare both versions on clarity,
mathematical correctness, complete workings, executable outputs and practice.
Length and heading counts do not establish stronger teaching. Preserve the better
sections from both versions in a curated candidate, repackage it and restage.
Never edit a sealed stage in place. A conflict is a review outcome, not permission
to overwrite. New metadata, shared schemas and publication status changes are
outside the import contract.

## Code and independent teaching review

A trusted reviewer, distinct from the author, creates a local `review.json` with:

- `archiveSha256` from `report.json`, `reviewer`, `codeSecurityApproved: true`;
- `files`: the complete `incomingFileSha256` map, after inspecting those bytes;
- `lessons`: an object keyed by lesson ID. Each decision is `retain-current` or
  `accept-incoming`; accepted records include `currentSha256`, `incomingSha256`,
  `independentlyReviewed: true`, `teachingApproved: true` and a `rubric` object.

The seven rubric keys are `conceptualClarity`, `mathematicalCorrectness`,
`codeExplanation`, `workedExamples`, `exercisesAndSolutions`,
`assessmentConsistency`, and `limitationsAndReferences`. Each value is specific
review evidence (at least 20 characters), or a justified not-applicable finding.
The JSON is a trusted reviewer attestation, not cryptographic proof of identity
or an automatic independent-review claim. Review code, imports, filesystem and
network behavior, resource use and dependency provenance before approving runs.

To record an independent mathematical sign-off, an accepted lesson decision also
needs `mathematicsVerified: true` and specific `mathematicalEvidence`. Rubric prose
or KaTeX syntax success alone does not set that tracker field. Acceptance records
the actual package author, reviewer, source hash, rubric and execution receipt in
`quality-review-evidence.json`; rebuild the additive integration tracker afterward.

## Isolated execution

```powershell
.venv/Scripts/python.exe scripts/isolated_author_examples.py C:/incoming/review-author-one --review C:/incoming/review.json --image python@sha256:ACTUAL_LOCAL_IMAGE_DIGEST
```

Use an independently inspected, prebuilt local image containing the reviewed
dependencies. The adapter never pulls images or installs packages. It requires a
digest, no network, no host mounts, nonroot execution, read-only filesystem,
limited CPU/memory/PIDs, dropped capabilities and a deadline with forced cleanup.
It checks exact stdout and exception type/message, then writes a sealed receipt.
No host-Python fallback is provided. Docker is an isolation layer, not a claim
that hostile arbitrary code is safe; this CLI runs reviewer-approved code only.
GPU, paid APIs, external services and missing dependencies remain blocked until
their separately approved environment is available. Failed runs emit no passing
receipt. Old receipts cannot approve modified source or registries.

## Plan, apply and rollback

```powershell
.venv/Scripts/python.exe scripts/author_import_transaction.py plan C:/incoming/review-author-one --review C:/incoming/review.json
.venv/Scripts/python.exe scripts/author_import_transaction.py apply C:/incoming/review-author-one --review C:/incoming/review.json --journal C:/incoming/transaction-one.json
.venv/Scripts/python.exe scripts/author_import_transaction.py rollback C:/incoming/transaction-one.json
```

`plan` is read-only. `apply` accepts only existing publications with current-source
hashes, both validation receipts and explicit independent teaching approval.
It synchronizes the accepted MDX, regeneration overlay, sidecar, existing example
bank and upgrade index. Existing example/question IDs are preserved; question
changes update their original banks. New assessment IDs or unregistered canonical
sources require explicit coordinated bank/source registration before acceptance.
Intentional runtime errors can be staged, isolated-tested and retained in the
optional expectedError registry field. Successful legacy records remain unchanged.
The trusted repository runner requires exact exception type/message and preserves
stdout before the deliberate error; an unexpected or missing exception fails.
Author-package code still runs first through the reviewed isolated Docker gate.
Missing optional runtimes are blockers, never successful execution claims.

Before changing any file, apply saves all prior bytes in an external journal.
It then runs the full curriculum and static MDX/KaTeX validators; failures trigger
rollback. A crash leaves a recoverable journal. Rollback first checks every path
and refuses to overwrite later edits. Keep the journal private and retain it
until the reviewed Git commit is accepted. Source changes invalidate old quality
receipts; add new review/provenance evidence rather than carrying old approval.
Commit accepted batches locally after reviewing the diff. Do not push, merge or
deploy. Git review and coordinator approval remain separate from this local CLI.
