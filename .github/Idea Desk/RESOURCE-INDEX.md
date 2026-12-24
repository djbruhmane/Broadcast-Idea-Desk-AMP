# RESOURCE INDEX — Idea Desk AMP

This is the retrieval map, not the portal index. The portal's `index.md` is a
different file (the "THE DESK" page rendered into `index.html`). This file is
named `RESOURCE-INDEX.md` because Windows treats `INDEX.md` and `index.md` as
the same path; creating `INDEX.md` would overwrite the portal page.

Rule: open a Tier 2 file only when the current task names a reason. Do not
preload the archive "just in case."

## TIER 1 — always loaded (small)

- `AGENTS.md` — workspace operating contract.
- `SOUL.md` — persona canon: voice, territory, hard limits, desk format. Approved 2026-12-04; active.
- `MEMORY.md` — durable machine and workflow facts.
- `USER.md` — Drew's standing preferences and access rules.

## TIER 2 — read only when the task requires it

### Runbooks and authority

- `DAILY-DESK-PROMPT.md` — daily job prompt and setup notes. Open when running the daily desk.
- `PORTAL-UPDATER-PROMPT.md` — portal job prompt and setup notes. Open when running the portal updater.
- `HOW-TO-UPDATE.md` — portal authority: three tiers, file map, update flow, bot-path guard. Open before any portal update.
- `VALIDATION-CHECKLIST.md` — daily card and portal validation gates. Open before saving a card or committing a portal update.

### Desk state

- `LEDGER.md` — append-only play log, one line per run. Open before generating; read the 14-day window; append one line after. The 11/19 rows are in `LEDGER.md` and `projects/validated-plays.md`; there is no `(old)idea-desk/` ledger in this repository.
- `projects/validated-plays.md` — tier authority: VALIDATED, ONE-TIME, NEW. Open before proposing a callback or a TODAY play.
- `projects/betthat.md` — BETTHAT live/deployed game notes. Open only when a play touches BETTHAT.
- `projects/call-in-show.md` — call-in show format notes. Open only when a play touches the call-in segment.
- `projects/chat-games.md` — chat-game formats. Open only when a play needs a chat game.
- `projects/point-system.md` — point economy notes. Open only when a play spends or changes points.
- `projects/redeemsite.md` — redemption site notes. Open only when a play touches the redeem site.
- `projects/tts.md` — TTS notes. Open only when a play needs TTS.

### Historical cards

- `2026-11-17.md` through the newest dated card — daily cards. Open the last 14 days for dedup and callback history; open an older card only to verify a specific play or receipt.

### Portal artifacts

- `TODAY.md` — current portal briefing. Open for portal curation; it is not a source of new plays.
- `index.md` — portal "THE DESK" page (counts, queue, house rules). Open for portal counts; do not confuse it with this file.
- `index.html` — generated portal output. Open only to verify; never hand-edit.
- `build/build_portal.py` — portal generator. Run only for a portal update.

### Transcript captures

- `sources/yt_grand_theft.txt` — captured transcript for 11/21 Grand Theft (`i-cLHOfiWmI`). Open when verifying a receipt from that VOD.
- `sources/yt_night_before_smissmas.txt` — captured transcript for 12/01 Night Before Smissmas (`gnWxCcnOI-4`). Open for fresh receipts; note the 2:16:16 and 2:53:36 breaks.
- **Coverage gap (2026-12-24):** cards from 12/02–12/14 cite receipts from `93H-FnDq9Fs`, `otIUogmMW-Y`, `nHX1A80Ti-I`, and `SHkPUE_z1Og`; those captures are not saved under `sources/` in this copy. Save new pulls before citing them; do not invent the missing text.

### Archive and reference

- `reference/YT AMP/03-PERSONA-MODEL.md` — persona model, cast, voice. Open for voice or cast context.
- `reference/YT AMP/04-IDEA-BANK.md` — banked ideas. Open to avoid re-serving an idea without a material twist.
- `reference/YT AMP/raw/` — the `yt_*.txt` transcript files named in older notes are **not present** in this copy. The live captures are in `sources/`; open `reference/YT AMP/raw/` only for the JSON comment/bitbank files that are there.
- `reference/YT AMP/raw/comments-*.json`, `reference/YT AMP/raw/COMMENTS-SUMMARY.md` — comment signals. Open when a comment echoes a bit.
- `reference/YT AMP/raw/bitbank.json`, `bitbank.txt`, `persona-analysis.txt`, `persona-crosscheck.txt`, `audience-tabs.json`, `merged-performance.json`, `metadata-batch*.json` — supporting archive. Open only for a named lookup. `receipts-extra.txt` and `political-contexts.txt` are named in older notes but are **not present** in this copy.
- `reference/SUPER SEO/` — running bits, topic pads, SEO locked files, proposals. Open for callback material; topic pads are input, never canon; SEO LOCKED files and proposals are metadata receipts, never idea sources.
- `reference/SUPER SEO/TONIGHT - 2026-11-18 GTA 6 Eve - TOPIC PAD.txt` — newest topic pad, stale 11/18. Open only to confirm staleness; do not treat it as current.
- `reference/SUPER SEO/ledger/MEMORY.md`, `reference/SUPER SEO/ledger/PLAYBOOK.md` — SEO desk records, not the persona `MEMORY.md`. Open only for SEO provenance.
- `reference/SIGNAL/INVENTORY.md` — rig inventory. Open when an idea needs tech.
- `reference/channel-rules/drewdj4-night-show.md` — brand and voice canon. Open for brand facts; never output metadata.
- `reference/cron/jobs.json`, `reference/cron/daily-prompt.live.txt`, `reference/cron/portal-prompt.live.txt` — migration provenance. Open only for audit or diff.
- `reference/baselines/2026-11-29_daily-run.md`, `reference/baselines/2026-11-29_portal-run.md` — last known-good outputs. Open for the structural baseline or a diff; not canon.

### Skills (load via the `skill` tool when available)

- The `.opencode/skills/` and `.deepseek-v4.1-flash/skills/` folders named in older notes are **not present** in this repository.
- If the runtime provides `idea-desk-hub`, load it for portal work. If it does not, follow `HOW-TO-UPDATE.md`.
- If the runtime provides `drewdj4-streamer-persona`, load it for daily/voice work. If it does not, read `reference/YT AMP/03-PERSONA-MODEL.md` and `reference/channel-rules/drewdj4-night-show.md`.
- `drewdj4-broadcast-curator` is not present; use the channel-rules file for show look/read rules.

## Selection shortcuts

- Daily card: `DAILY-DESK-PROMPT.md` → `LEDGER.md` (14-day window) → `projects/validated-plays.md` → newest 2–3 transcripts → `reference/YT AMP/03-PERSONA-MODEL.md` and `04-IDEA-BANK.md` → `reference/SIGNAL/INVENTORY.md` only if the play needs tech.
- Portal update: `HOW-TO-UPDATE.md` → `PORTAL-UPDATER-PROMPT.md` → `TODAY.md` → `index.md` → `LEDGER.md` → two newest cards → `projects/*.md` → newest daily run log in `reference/baselines/`.
- Callback: `projects/validated-plays.md` first, then the source card and its transcript.
- Receipt check: open the specific `sources/yt_*.txt` (or `reference/YT AMP/raw/yt_*.txt` if present); search the timestamp; quote one contiguous line.
- Rig check: `reference/SIGNAL/INVENTORY.md`; if it is silent, mark the Cost line unverified.
