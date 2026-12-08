# Curriculum development status

Agent C owns `content/curriculum/**` and `docs/curriculum/**`. Branch: `codex/curriculum`.

## Milestone 1 — catalog foundation

- Completed: reviewed all 18 tracks; encoded topics and subtopics in `scripts/build_catalog.py`; strict manifest schema; explicit planned states; prerequisite graph generation.
- Developing: first two weeks of Python, execution checks and assessment system.
- Pending: deep NumPy/Pandas, mathematics, EDA, classical ML; advanced specializations and production projects.
- Known bugs: no execution or catalog validation performed yet.
- Tests executed: environment inspection only (Python 3.12.10; NumPy available).
- Integration: manifest paths are relative to this directory. Planned lessons intentionally have no file. Consumers must filter on status and must not offer planned lessons as readable.
- Decisions: no frontend/backend changes; no frontend integration assumed. Catalog is curriculum metadata, not an application API. Supplementary videos require verified titles and original URLs.
