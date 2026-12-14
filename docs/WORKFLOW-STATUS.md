# Legacy workflow status

The GitHub Actions failures retained for this repository are workflow-validation
failures: each discovered workflow was a zero-byte file, and each failed run had
zero jobs. The empty files implement no Python tests, builds, Pages deployment,
security analysis, or release. The source files and Git history remain preserved.

The initial archival commit moved the four empty files out of GitHub's active
`.github/workflows` directory, preserving their exact bytes under the names below.
Their Git blob identity is `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`.
Existing failed runs remain historical evidence; this does not turn them green.

| Original discovered path | Preserved placeholder |
|---|---|
| `.github/workflows/gh-pages (2).yml` | `docs/legacy-workflow-placeholders/gh-pages (2).yml.disabled` |
| `.github/workflows/gh-pages.yml` | `docs/legacy-workflow-placeholders/gh-pages.yml.disabled` |
| `.github/workflows/python (2).yml` | `docs/legacy-workflow-placeholders/python (2).yml.disabled` |
| `.github/workflows/python.yml` | `docs/legacy-workflow-placeholders/python.yml.disabled` |

Run `python -B tests/test_scaffold_workflows.py` from the repository root.
The test runs all three scaffold scripts in temporary directories, checks
that the empty templates stay under the archive directory, and runs each
script again to verify that it preserves existing user content.
This check covers scaffold generation only. Wheel builds, Windows executable
packaging and signing, and Pages deployment still require separate validation.

## Validation history

- On October 1, 2026, `3f29f49` moved the four zero-byte files without changing
  any of the 444 tracked Python files. The archived files defined no jobs.
- On December 14, 2026, `115ab25` changed the three scaffold scripts and added
  `tests/test_scaffold_workflows.py`. All three entry points passed the fresh
  and repeat generation checks on Windows with Python 3.12.10 and redirected
  cp1252 output. The configuration file survived the repeat run in each case.
  `git diff --check` passed.

Future build or deployment work must first supply real packaging/docs assets,
reproducible dependencies and meaningful tests. Any added workflows should use
minimum job permissions, verified action pins and bounded execution, following
Robert's development preferences and the actual workload.
