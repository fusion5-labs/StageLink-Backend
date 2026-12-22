# GitHub-ready StageLink backend assembly verification

This distribution is for a **new, empty Git repository**, not a delta against any
pre-existing StageLink Git checkout.

- Input ZIP: `StageLink-backend-main (2).zip`, **407 original file paths**.
- Source folder layout is intentionally preserved: `backend/`, `contracts/`, `docs/`,
  `infra/`, `packages/`, `.github/` and the project entrypoint files.
- **406 source files** remain byte-for-byte unchanged after assembly.
- **1 source file (`README.md`)** is intentionally replaced by the team's GitHub-ready
  presentation README. The exact original README bytes remain in
  `docs/reference/README_FROM_UPLOADED_SOURCE.md`.
- **No original source path is deleted or moved** in the full final result.
- Additional files include this validation report, root contribution/ownership guides,
  repository-level scripts, a PR template and an `.editorconfig`.
- The team must merge stages **00 -> 01 -> 02 -> 03 -> 04 -> 05** in that order.
- Final assembled source and Git stage checks are provided in the outer distribution.
- This is **file/checksum and local-Git integration validation**, not a runtime or live-service test.

In the final assembled repository, run:

```bash
python3 scripts/validate_repo_structure.py --stage full
```

From the extracted outer distribution, run `python3 verify_division.py` and
`python3 verify_git_integration.py` for staged integrity checks.
