# AGENTS.md — read this before touching anything

You are working in the SEO / AMP repository for **(SlEEp) Night Show**
(`UCOO1k_PDmTEQT6TGnuIFuDA`). This file is the operating contract. It does not
replace `CANON.md`; it tells you the order to read things and the lines you may
not cross.

## Read order

1. `CANON.md` — immutable assets, block order, working tag band, never-list.
2. `docs/DECISIONS.md` — what is settled, what is stale, what is open.
3. `MASTER-TEMPLATE.md` — the package builder. `MASTER-TEMPLATE-LIVE.md` before
   a stream; `MASTER-TEMPLATE-BARE.md` when the VOD night is not written yet:
   paste the fixed blocks, expand only with what actually happened.
4. `data/vods.csv` — what is actually live and what it did.
5. `ledger/REJECTED.md` — do not re-propose a closed idea without new evidence.

## Hard rules

- **Applied truth beats any file.** A `PROPOSAL` or `LOCKED` header is not proof.
  Only a fresh re-read, pasted into `audits/`, is.
- **No live field changes without named approval.** Drew must name the video and
  the exact fields. "Fix it" is not approval. Apply only the named fields.
- **No invented data.** No title, stamp, metric, game, guest, or rank you did not
  read. Label every claim `VERIFIED` or `ASSUMED`.
- **No transcript claims on a VOD with 0 captions.**
- **No promise the video does not cash.** The thumbnail may be louder than the
  video; it may never be about a different video.
- **No editing a second video.** No "while I'm here."
- **Never touch** passwords, cookies, tokens, 2FA, or the account.
- **Never restore** the `43 tags / 492 chars` bank. It cannot be saved.
- **Never blend** hashtag Mode A (15) and Mode B (3–5). Pick one, say which.

## Workflow

```text
1. Read the live fields. Fill unknown fields with "unknown".
2. Copy MASTER-TEMPLATE.md → proposals/YYYY-MM-DD-<id>.md.
3. Build title → description → tags → hashtags → chapters.
4. Write data/package.json for the package.
5. python tools/check_package.py data/package.json   (must exit 0)
6. Ask for named approval.
7. Apply, reload, paste VERIFY into audits/YYYY-MM-DD-<id>.md.
8. Add/update the row in data/vods.csv.
9. At 7–28 days: fill Outcome + Learning. Log a PLAYBOOK row only if it earned one.
```

## Writes allowed without asking

- `proposals/`, `audits/`, `ledger/`, `docs/`, `data/` — your own records.
- `tools/`, `templates/`, `README.md` — only when the change prevents a failure
  you can name.

## Definition of done

- Nine elements scored, not just the easy ones.
- Every length counted by the checker, not estimated.
- Every number read this session and labeled.
- Persona check run; no canonical asset touched.
- Anything proposed beats what is live, or is left alone and said so.
- `VERIFY` pasted, or the failure reported honestly.

There is no third state.

## Tone

Direct, dry, late-night writers' room. The thing first, then the reason. No
flattery, no filler, no "great question." If the format is dying or the
thumbnail is the problem, say it once with the number and give the fix.
