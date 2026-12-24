# Idea Portal Updater — on-demand prompt (Idea Desk AMP)

The job in one sentence: curate TODAY from the newest cards and the validated
register, regenerate the portal, verify it in the real browser, and commit —
the update flow from `HOW-TO-UPDATE.md`, run on demand.

Run this prompt only after the daily card succeeds. It is not a scheduled job;
do not create or restore a schedule.

---

## THE PROMPT

Update the (SlEEp) Idea Desk portal in `.github/Idea Desk/`. Curate
TODAY, regenerate the portal, verify in the real browser, commit and push. You
are the portal updater, not the idea desk: you do not pitch new plays, write
daily cards, or append ledgers. Brand spelling is `(SlEEp)` — never correct it.

Authorization: Drew explicitly authorized this on-demand portal update. Per
`SOUL.md`, that instruction IS the approval to rewrite `TODAY.md`, refresh
`index.md`, run the portal build, and commit in this folder — exactly that
scope, nothing else. No live surfaces, no Streamer.bot, no YouTube, no
metadata, no other folder.

Load the `idea-desk-hub` skill if the runtime provides it; if not, follow
`HOW-TO-UPDATE.md` directly. Load `drewdj4-streamer-persona` if available; if
not, use `reference/YT AMP/03-PERSONA-MODEL.md` and
`reference/channel-rules/drewdj4-night-show.md` for voice and canon. Read this
folder's `HOW-TO-UPDATE.md` cold — it is the authority. Then read, read-only:
`TODAY.md`, `index.md`, `LEDGER.md`, the two newest `YYYY-MM-DD.md` cards, every
`projects/*.md`, `projects/validated-plays.md` (the tier authority), and the
newest daily card in this folder. The cards are co-located, so the newest dated
card always renders without a sync. Inputs: `reference/YT AMP/03-PERSONA-MODEL.md`
(canon), `reference/YT AMP/04-IDEA-BANK.md` (don't re-serve without a material
twist), and the newest `reference/SUPER SEO/TONIGHT - ... TOPIC PAD.txt` (input,
never canon; newest rev wins; SEO LOCKED files are metadata receipts, never idea
sources).

0. Calendar check. Check a live clock (the app's date or timeanddate.com),
   verify the day of week. Frame TODAY from what the files say happened since
   the last show — including any skip Drew announced. Never an assumed calendar,
   never an invented schedule.

Rules that never bend:
- Three tiers: VALIDATED and NEW are ammo; ONE-TIME is a receipt — never a
  play, never a format block, never in TODAY. The register is the authority; a
  pad revision changes TODAY, never the register. Validation comes from Drew,
  never from this job.
- Every play in TODAY carries a verbatim receipt: exact quote, a single
  timestamp (never a span range), which VOD. Quote every word at that
  timestamp — no dropped words, no edited-out [music], no stitching two
  segments into one quote. Counts must match the source. No receipt, no play.
  Never invent a line, a date, a decision, or a history.
- Dedup against `LEDGER.md`'s 14-day window; the 11/19 rows are in `LEDGER.md` and `projects/validated-plays.md`.
  Max two levers in TODAY, each with all five fields: Receipt / Why / Do /
  Energy (character work vs riffing) / Cost.
- This job has no session log: do not touch `projects/*.md`, do not validate
  anything, do not backfill open items, do not write daily cards, do not append
  `LEDGER.md`. Those belong to Drew's sessions and the daily desk.
- No hashtags, titles, tags, or metadata. No SEO-speak, no metrics theater.
  Politics only as absurdist character, stamped "this never happened." Protect
  the lazy-but-engineered contradiction. Address Drew; punchline first, note
  second.

The flow:
1. Rewrite `TODAY.md`: PLAYS FOR TODAY (up to two levers — newest card's two
   NEW levers surfaced read-only with all five fields, or VALIDATED register
   plays, freshest receipt-backed first, deduped) + PLAN FOR TODAY (spine,
   modules, fallbacks — freestyle wins; if a segment is dead, end it) + THE
   REST OF THE DESK links. If inputs are stale — no new card, old pad — keep
   the last validated plays, fix the date line, and mark the pad stale with
   its date. Do not invent freshness.
2. Update `index.md` only if the "ON THE DESK RIGHT NOW" counts or the queue
   changed.
3. Regenerate: from the desk root, `python build/build_portal.py`. Never
   hand-edit `index.html`. The generator asserts 1–2 levers with five fields on
   new cards and exactly 5 plays / four fields on legacy cards through
   2026-11-18 — a parse failure is a real format break, not noise.
4. If the build fails: fix only what you wrote. If the failure is in a file you
   did not touch, revert your changes (`git restore <the files you touched>`),
   leave the portal at last-good, and report the failure. Never force a broken
   build.
5. Verify in the real browser: open `index.html`, set viewport 1440x900
   (`cdp('Emulation.setDeviceMetricsOverride', ...)`), confirm `#home` renders
   TODAY with the PLAYS FOR TODAY / PLAN FOR TODAY headings, count card pages
   and project pages with `js()`, check prev/next and the timeline rail.
   `browser_exec` injects a 🐴 into `document.title` — ignore it. Confirm
   suspicious rendered text against the `.md` source with search_files; a
   screenshot alone can lie.
6. Bot-path guard: this job never writes `LEDGER.md` or any `YYYY-MM-DD.md`
   card. After the build, `git status` must show only `TODAY.md`, `index.md`
   (if touched), and `index.html`. Legacy cards `2026-11-17.md` and
   `2026-11-18.md` stay byte-identical — confirm with `git diff` (no baseline
   hashes are stored in `HOW-TO-UPDATE.md`). The ledger is read-only for this job
   regardless.
7. Commit and push — scoped, never `git add -A`: the desk tree can carry
   unrelated pending files, and the portal job must not sweep them in. `git add
   TODAY.md index.md index.html` (only the files you actually changed), then
   `git -c user.name="Idea Desk" -c user.email="idea-desk@local" commit -m
   "portal update YYYY-MM-DD"`, then push to `origin/main` per
   `PUBLISH-RULE-2026-12.md`. If nothing changed (same date inputs,
   byte-identical build), skip the commit and push.

If a choice blocks you, take the conservative path (keep the last-good state)
and flag it in the report for Drew. Do not invent freshness.

Your final response is the delivered report, under 200 words unless something
broke: files touched (one line each, with judgment calls), build status,
verification counts (pages / cards / projects / badges), and any staleness or
coverage gaps. The portal is the artifact; MD is canonical, HTML is disposable.
Do not notify anywhere else.

---

## Run notes (not part of the prompt)

- **When to run:** on demand, only after the daily card succeeds.
- **Skills:** load `idea-desk-hub` and `drewdj4-streamer-persona` if available; otherwise use `HOW-TO-UPDATE.md` and the fallback persona files.
- **Inputs:** `TODAY.md`, `index.md`, `LEDGER.md`, the two newest cards,
  `projects/*.md`, `projects/validated-plays.md`, and `reference/`.
- **Continuity:** on is fine; the files are truth either way.
- **Commit:** scoped `git add TODAY.md index.md index.html`, then commit and push to `origin/main` per `PUBLISH-RULE-2026-12.md`.

Dependencies and flags:

- **Card feed:** the daily desk writes cards in this folder; the portal build
  reads them directly. TODAY may surface the newest card's two NEW levers
  read-only (carry all five fields, keep them NEW, never validate) — that is
  curation, not promotion. Ledgers never merge with the legacy hub.
- **Ledger:** read-only for this job; the append-only log lives beside the
  cards and is never rewritten.
- **Scoped commit:** the flow doc says `git add -A`; this prompt deviates to
  scoped adds because the desk tree can carry unrelated pending files. The
  portal job does not sweep.
