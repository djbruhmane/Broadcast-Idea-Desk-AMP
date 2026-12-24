# How to update the desk

Read this first. Any future session can pick the desk up cold from this file. The portal is a rolodex rendered from Markdown. You edit Markdown, you regenerate HTML, you commit. You never hand-edit `index.html`.

## WHERE THIS LIVES

The whole desk is now in ONE folder: `.github/Idea Desk/` in this repository. Cards, ledger, sources, register, portal build and HTML all sit together. There is no `(old)idea-desk/` snapshot in this repository; the 11/19 rows are in `LEDGER.md` and `projects/validated-plays.md`, read-only.

## THE HOUSE STYLE — THREE STATUSES

Every play takes something Drew already did spontaneously on stream and engineers it into a repeatable, integrated show format. A structured callback to a proven moment, not a new invention. Name the spontaneous moment and the repeatable shape it gets. If the idea could exist without a verbatim receipt from a real stream, cut it.

- **VALIDATED** — repeatable. Proven moment engineered into a format. Eligible for callbacks and TODAY plays.
- **ONE-TIME** — canon, but it landed because it happened once. Record the receipt. Never propose it as a play, never a format block, never in TODAY. Reference only if it comes up naturally.
- **NEW** — a freshly engineered play with a receipt, not yet validated by Drew. TODAY candidate, labelled NEW.

"Engineer into format" applies to VALIDATED and NEW only. ONE-TIME bits are receipts, not ammo. The register is `projects/validated-plays.md`; it is the authority on which tier a bit sits in.

## FILE MAP

| Path | Role | Touch? |
|---|---|---|
| `TODAY.md` | Today's briefing. PLAYS FOR TODAY + PLAN FOR TODAY. Default view. | Yes — rewrite each session |
| `index.md` | Landing page source. Editorial intro, rules, counts. | Yes — refresh landing here only |
| `index.html` | Generated portal. Single file, hash-routed, offline. | Never by hand |
| `YYYY-MM-DD.md` | Daily cards. One per session, two formats parse (below). | Yes — append new card or add a run |
| `LEDGER.md` | Dedup log: `date \| play titles \| VOD ids`. | Append one line only. Never reorder |
| `projects/*.md` | Ongoing project folders, incl. `validated-plays.md`. | Yes — only on real updates |
| `HOW-TO-UPDATE.md` | This file. | Yes, when the workflow changes |
| `build/build_portal.py` | MD + LEDGER → `index.html`. Stdlib only. | Yes, if structure changes |
| `build/theme.css` | Locked palette, single source of truth. | Rarely. Palette is immutable |
| `sources/yt_*.txt` | Fetched transcripts. | Yes — new VOD captions |

## WHERE THE MATERIAL COMES FROM

Inputs live under `reference/` in this folder.

| Source | What it gives | Rule |
|---|---|---|
| `reference/YT AMP/03-PERSONA-MODEL.md` | Voice, receipts, recurring cast, political doctrine | Canon. Read before writing a card. |
| `reference/YT AMP/04-IDEA-BANK.md` | Ideas already banked | Don't re-serve unless materially twisted. |
| `reference/YT AMP/raw/yt_*.txt` | Verbatim transcripts, newest first (when present) | The only source for receipts. Never invent a line. |
| `reference/YT AMP/raw/comments-*.json`, `COMMENTS-SUMMARY.md` | The room quoting a bit back | Signal, not proof. |
| `reference/SUPER SEO/TONIGHT - ... TOPIC PAD.txt` | The show pad | Input to TODAY, never canon. Newest rev wins. |
| `reference/SUPER SEO/* - SEO LOCKED.txt` | Titles, descriptions, hashtags | Metadata desk. Never lift into an idea page. |

Two boundaries: a pad revision changes TODAY, never the register; validation comes from Drew, not a pad. SEO files are receipts for what shipped, not idea sources.

## RUN ORDER (ON DEMAND)

Run the daily desk first, validate it, then run the portal updater. Neither job
is scheduled; do not create or restore a schedule.

- **Daily Idea Desk** — `DAILY-DESK-PROMPT.md`. Writes the dated card, appends
  `LEDGER.md`, fetches transcripts to `sources\`.
- **Idea Portal Updater** — `PORTAL-UPDATER-PROMPT.md`. Curates TODAY from the
  newest card + register, rebuilds the portal, commits only the portal-owned
  files.

A re-fire is a SECOND RUN, not a fresh card: append a `SECOND RUN — <time> EST`
section, add a new ledger line, use different levers, never overwrite. The
11/19 rows are already in `LEDGER.md` and `projects/validated-plays.md`; there
is no separate legacy hub ledger in this repository.

## THE UPDATE FLOW

1. **Load context, read-only.** Check a live clock (the app's date or timeanddate.com). Read `TODAY.md`, `index.md`, `LEDGER.md`, the two newest cards, every `projects/*.md`, and this file. Don't work from memory.
2. **Daily card.** Create `YYYY-MM-DD.md` for today, or append. Format: THE READ, **2 LEVERS MAX** (each Receipt / Why / Do / Energy / Cost; culture-led levers lead with `Evidence:` or `Source:` plus URL, date, and checked date instead of a VOD Receipt), 1 BET, 1 KILL, 1 QUESTION. Cards through 2026-11-18 use the legacy 5-play/4-field format; both parse. Every VOD idea needs a verbatim receipt. Two runs in a day = append `SECOND RUN — <time> EST`, never a second date file.
3. **LEDGER.** Append one line per run. The 14-day dedup depends on it. Never edit old rows.
4. **Project folders.** Touch only on a concrete change with a receipt. Mark unresolved OPEN. ONE-TIME entries stay in their own section.
5. **TODAY + landing.** Rewrite `TODAY.md` from the newest card and register — PLAYS FOR TODAY, PLAN FOR TODAY. Never surface ONE-TIME as a recommendation. Update `index.md` only if counts changed. If inputs are stale, fix the date line, mark the pad stale, don't invent freshness.
6. **Regenerate and verify.** From this folder: `python build/build_portal.py`. Open `index.html` in a real browser, check card/project counts with `js()`, confirm the newest cards render with real titles. A parse failure is a real format break, not noise. On GitHub, `.github/workflows/pages.yml` also rebuilds and deploys the portal on push; the local build remains the source of truth.
7. **Report and commit.** List files touched. Commit **scoped** (`git add` only what you changed) — `git -c user.name="Idea Desk" -c user.email="idea-desk@local" commit -m "..."`, then push to `origin/main` per `PUBLISH-RULE-2026-12.md`. Never sweep unrelated files.

## VERIFY THE PATHS AFTER EVERY BUILD

Paths must stay put or the portal build breaks. Daily cards write to `YYYY-MM-DD.md` and append `LEDGER.md`. Legacy cards `2026-11-17.md` / `2026-11-18.md` and the old rows of `LEDGER.md` stay byte-identical; only new rows are appended. Check with `git diff` (or `sha256sum` where available) when auditing. Do not move these paths.

## NAVIGATION CONTRACT

- Hash routes: `#home` (TODAY, default), `#desk` (index), `#day/YYYY-MM-DD`, `#project/<slug>`, `#doc/how-to-update`.
- Left/right arrows flip; prev/next at the foot of each card.
- Timeline rail lists cards newest first; prev/next walks oldest → newest.
- Every page links back to `#home` and out to its own `.md` source.
- New project page = drop a `.md` in `projects/`. No wiring needed.

## NEVER

- Hand-edit `index.html`.
- Invent a receipt, a date, a decision, or a history.
- Correct `(SlEEp)`, touch the immutable point-system block, or move canonical URLs.
- Change a live surface from this folder. This is the proposal layer.
- Merge BETTHAT with BETTHAT AMP. The AMP folder is never-deployed.
- Add off-palette colors, gradients, glassmorphism or emoji to the portal.
- Propose a ONE-TIME bit as a play or put it in TODAY.
