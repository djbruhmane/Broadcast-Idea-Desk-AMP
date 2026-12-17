# THE DESK

Central index for the Idea Desk folder. Rolodex, not a website. The landing page is the desktop, dated cards are the daily runs, manila folders are ongoing projects. Every page you see in the portal is rendered from a Markdown source in this folder. The HTML is output. Throw it away and regenerate it — nothing live depends on it.

## HOW TO USE IT

- `#home` — this page. Start here.
- Dated cards — one per session, newest first. Left/right arrows flip them.
- Folders — ongoing projects. Touched only when there's a real update with a receipt.
- Every card and folder carries a SOURCE link to its `.md`. Edit the `.md`, regenerate, done.
- The timeline rail jumps straight to any date or folder.

## ON THE DESK RIGHT NOW

- Newest card: **2026-12-07** (one run, culture-led; no readable VOD since 12/01)
- Cards on file: **15** — 2026-11-17, 2026-11-19 and 2026-11-21 each hold two runs in one card, sources untouched
- Folders: **7**
- Desk save paths: byte-identical — `YYYY-MM-DD.md` and `LEDGER.md`

## HOUSE RULES

1. MD is canonical. HTML is disposable output.
2. No invented history. If it isn't in a receipt or a source file, it isn't on a page.
3. `(SlEEp)` is spelled exactly that way. Never corrected.
4. Ideas need receipts. Project updates need receipts. OPEN means OPEN.
5. BETTHAT (live, deployed) and BETTHAT AMP (never deployed) are two different games. Do not merge them.

## QUEUED, NOT BUILT

Adjacent work, out of scope for this pass: SlEEp-Thumbnails · hold-the-line / rob / crime overlays in detail · REDEEMSITE AMP deep-dive · Streamer.bot economy audit.

---

Landing page refresh = edit **this file only**, then run `python build/build_portal.py`. Nothing else needs touching.
