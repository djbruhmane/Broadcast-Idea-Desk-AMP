# proposals/

One file per **unapplied** package, named `YYYY-MM-DD-<video-id>.md`.

- Start from `../MASTER-TEMPLATE.md`.
- Header must say `PROPOSAL ONLY` and the read timestamp.
- Run `python ../tools/check_package.py ../data/package.example.json` (or your
  filled copy) before asking for approval.
- When applied: update the header to `APPLIED — <timestamp>`, paste the VERIFY
  block, add the audit row and CSV row, then move the file to `../archive/` or
  leave it here with the applied header.

A proposal is not evidence. A verify block is.
