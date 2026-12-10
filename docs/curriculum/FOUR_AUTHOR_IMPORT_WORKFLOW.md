# Four-author staging workflow

Use an isolated branch rooted at preparation commit `8f30591`. Do not select the ChatGPT 3 partial package. Preserve the source inbox and historical preparation inventory.

## Prepare and inspect

Run `scripts/curate_four_authors.py --inbox INBOX --output NEW_EXTERNAL_DIRECTORY` with the curriculum Python environment. The output must not already exist. The safe archive reader preserves bounded extraction, path/ownership checks and quarantine limits. Only the final consolidated ChatGPT 4 62-lesson archive is selected; its older 29 lessons and backend source ZIP are not additional deliveries.

Read the candidates, original archive evidence and comparisons before execution. Incoming fence order and code are retained; prose-only MDX escapes, canonical titles, prerequisite declarations, objective IDs, retained numerical reasoning and retained regression fixtures are reconciled explicitly. Supporting executable HTML stays quarantined. No author script or compiled MDX is evaluated.

Run `node content/curriculum/scripts/audit-author-static.mjs DIRECTORY/static-input.json DIRECTORY/static-results.json` from the repository. Run `check-website-candidates.mjs DIRECTORY` against the trusted frontend contract. Both require all 222 candidates to pass.

## Isolated execution

Use `execute_four_author_candidates.py DIRECTORY --image LOCAL_IMAGE`. The image is pinned to its immutable SHA-256 ID, has only reviewed dependencies, and is never pulled implicitly. Each lesson runs in a disposable, nonroot guest with no network or host mounts, read-only root, dropped capabilities, memory/CPU/PID limits and temporary storage. Each example starts a fresh interpreter. Never run author code in the API or on the host.

The canonical synthetic CSV is streamed as a reviewed fixture. Core outputs compare exactly with pre-existing expectations. Intentional errors require explicit exception type and message. Failed receipts are not accepted. Optional native, GPU, model, cloud and missing-context examples remain labelled unexecuted. Timing observations are not portable expected values.

This integration encountered two machine-dependent benchmark captures and a signed-zero display discrepancy. `reconcile_four_author_benchmarks.py DIRECTORY` preserves the original failed receipt, qualifies only the observed timing boundaries and normalizes only the displayed rounded bias. Recompile and rerun after any source/code/registry change. Candidate sidecar files use UTF-8 LF before final frontend receipt hashing.

## Transactional apply and recovery

`stage_four_author_integration.py DIRECTORY` is a dry run. It requires exact 222-ID ownership, current source/registry/execution/frontend receipts and no canonical drift. Review the proposed file list.

On `codex/four-author-staging`, use `stage_four_author_integration.py DIRECTORY --apply --journal NEW_EXTERNAL_JOURNAL`. Original bytes are durably saved before any writes; canonical identity/assessment validation and strict MDX/KaTeX compilation must pass or the entire content transaction rolls back. Preserve the journal outside the repository.

Browser findings led to a second, prose/assessment-only amendment. `amend_four_author_staging.py DIRECTORY` is its dry run; `--apply --journal NEW_EXTERNAL_JOURNAL` applies only code-preserving prose changes and the reviewed Backpropagation assessment repair. The monitoring core checks were replayed against the changed source. Roll back this amendment journal before the original import journal.

For explicit recovery, use `author_import_transaction.py rollback JOURNAL`. Recovery refuses intervening changes; never reset or discard them. A complete rollback restores all original bytes and removes only transaction-created files.

## Regeneration and acceptance

Legacy authoring/rebuild scripts cannot silently overwrite an accepted specialist snapshot. Rebuild verifies immutable source, overlay, sidecar, registry and excluded-author hashes instead. Direct legacy publishers fail with an actionable message. Canonical validation independently checks Docker receipts against source/code hashes, exact stdout and intentional-error contracts. Host execution entry points refuse the staged specialist registry.

After apply, run the full curriculum suite, strict MDX/KaTeX compilation, frontend typecheck/lint/unit tests and production build. Test the production server on a dedicated local port. `docs/curriculum/four-author-browser/run-acceptance.cjs` captures seven lessons in desktop/mobile and light/dark. The companion Playwright config checks real Python/SQL execution, assessments and interactions. Capture and inspect screenshots; record failures rather than suppressing them.

Update the 285-ID integration tracker with source-bound evidence. Source integration, verified code, syntax-valid mathematics, browser checks and independent teaching approval are separate states. Commit the tested staging snapshot and report its exact commit. Do not push, merge, deploy or prepare the complete curriculum release until the final ChatGPT 3 package and release approval arrive.
