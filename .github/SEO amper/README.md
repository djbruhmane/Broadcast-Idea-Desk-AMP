# (SlEEp) Night Show — SEO / AMP data repository

Private source of truth for the metadata, packaging, and performance record of
**(SlEEp) Night Show** (`UCOO1k_PDmTEQT6TGnuIFuDA`).

This is not a folder of drafts. It is the system: one canon, one template, one
row per VOD, one decision log, and an audit trail that shows what was proposed
versus what actually went live.

---

## The one rule

**Applied truth beats any file that says otherwise.**

A `PROPOSAL`, a `LOCKED` file, or a status line is a snapshot of *intent*, not
evidence of *state*. The only proof a field is live is a fresh Studio re-read
pasted into `audits/`.

Two corollaries, learned the hard way:

1. **`43 tags / 492 chars` is not a real bank.** Studio scores it **548/500**
   with Save disabled. The working band is **34–37 tags, Studio 482–499**
   (gold standard `6puu22mg3FQ`: **37 / 446**). Never restore 43/492.
2. **No captions means no transcript claims.** If the video has 0 caption
   tracks, do not quote a line, do not "mine the transcript", do not ghost-check
   tags against a segment you cannot read.

---

## Map

| Path | What lives there | Rule |
|---|---|---|
| `AGENTS.md` | Operating contract for any agent working here | Read first |
| `MASTER-TEMPLATE.md` | The fill-in package builder for a new VOD | Start here every upload |
| `MASTER-TEMPLATE-LIVE.md` | Pre-show/live builder: final title, category, present tense, no chapters until the stream ends | Use before Go Live; convert with `MASTER-TEMPLATE.md` after |
| `MASTER-TEMPLATE-BARE.md` | Baseline VOD: fixed furniture and fill slots, 12 core hashtags, 20/24-tag base | Use when the VOD night is not written yet, then add only what happened |
| `MASTER-TEMPLATE-HOLIDAY-2026-12.md` | Holiday-season base: 12 hashtags + 0–3 seats, maxed 37-tag / 432-raw bank, season line through Jan 7, 2027 | Use 2026-12-24 → 2027-01-07; retire to `MASTER-TEMPLATE-BARE.md` after |
| `CANON.md` | Immutable brand assets, links, block order, verbatim furniture | Change only with Drew's named approval |
| `docs/DECISIONS.md` | Settled calls + every known stale claim | Append; never silently rewrite history |
| `templates/REPORTS.md` | Per-upload review, weekly audit, growth briefing, verify block | Output shapes, not suggestions |
| `templates/PRESHOW-EVENT-NIGHT.md` | Event/drop-night pre-show add-on: verified event block, live skeleton, no chapters | Use with `MASTER-TEMPLATE-LIVE.md` on Rustmas, Smissmas, drop nights |
| `data/vods.csv` | One row per VOD, machine-readable | The dashboard source |
| `data/package.example.json` | A complete package in the checker's format | Copy → fill → validate |
| `tools/check_package.py` | Counts and contract checks before paste | Fails loud, catches char drift |
| `audits/INDEX.md` | One line per audit, before → after | Never edit a past row, append |
| `proposals/` | One file per unapplied package, built from the template | A proposal is not proof. Delete only after its VERIFY lands |
| `ledger/MEMORY.md` | What actually works here | `date \| lesson \| evidence` |
| `ledger/PLAYBOOK.md` | Proven patterns + running experiments | Evidence bar: 2 VODs or 1 clear curve |
| `ledger/REJECTED.md` | Closed ideas and what reopens them | Cite before re-proposing |
| `archive/` | Superseded LOCKED files and proposals | Frozen. Do not treat as current |

Existing root-level `*LOCKED.txt`, `PROPOSAL*`, `BACKLOG*`, `AMP-REVIEW*` files
are **historical artifacts**. Move them into `archive/` once the data in
`data/vods.csv` is confirmed. Leave the header inside each file untouched so
the record stays honest.

---

## What to add to maximize the repo

Prioritized by usefulness per hour. Items 1–7 and 11–12 are scaffolded here;
8–10 are the next layer.

1. **A machine-readable VOD ledger** — `data/vods.csv`. Every field, every
   count, every metric, one row. This is what turns a pile of text files into a
   dataset you can query, chart, and diff.
2. **One master template** — `MASTER-TEMPLATE.md`. Nine elements, exact block
   order, counted budgets, placeholders, and a worked example.
3. **A canon file** — `CANON.md`. Links, handles, the point-system block, the
   TL;DR, the tag keepers. The things a future agent must never "improve".
4. **A decision log** — `docs/DECISIONS.md`. The ten contradictions already
   found are recorded with evidence and status, so nobody re-litigates them.
5. **Templates for every output** — `templates/REPORTS.md`. Review, weekly,
   growth, verify, audit file.
6. **A validator** — `tools/check_package.py`. Title length, first-60, tag raw
   chars, Studio estimate, hashtag order, chapter order, block order, banned
   terms. Run it before paste; run it in CI on every PR.
7. **The ledgers** — `ledger/MEMORY.md`, `PLAYBOOK.md`, `REJECTED.md`, seeded
   with what is already proven.
8. **Keyword library** — `docs/KEYWORDS.md`. Dated YouTube autocomplete
   clusters per game, plus the rank you actually hold (`tf2 vod` #1, etc.).
   Demand evidence, not vibes.
9. **Thumbnail briefs + assets** — `assets/thumbnails/<video-id>/`. The real
   bottleneck is CTR (channel 1.6%), not titles. Every brief gets the 120 px
   test, the one focal element, and the four-word cap.
10. **A CSV snapshot per month** — `data/snapshots/YYYY-MM.csv`. Metrics move;
    keep the month-end numbers so trend claims have a source.
11. **CI that enforces the contract** — the standalone `.github/workflows/validate.yml` named in the original repo is **not present** in this migrated copy. Run `python tools/check_package.py` locally, or wire the checker into the root `.github/workflows/`. Extend it with a CSV schema check if it earns its keep.
12. **A `CHANGELOG.md`** — template versions (`v3.1`, `v3.2`) with the failure
    each change prevents.

Optional GitHub features, only if they earn their keep: Issues for one audit
per VOD, Projects for the 7/14/28-day outcome loop, Releases for template
versions. Do **not** use the wiki — it forks the truth.

---

## Add a VOD in seven steps

Streaming now? Start from `MASTER-TEMPLATE-LIVE.md`: set the final title and
category before Go Live, use the present-tense hook, and add chapters only after
the stream ends.

Event or drop night? Layer `templates/PRESHOW-EVENT-NIGHT.md` on top: open the
official event page first, name the platform where drops count, and keep the
live page chapter-free.

Building a VOD and the night is not written yet? Start from
`MASTER-TEMPLATE-BARE.md`: paste the fixed blocks and fill only the slots. It
ships 12 hashtags and the 20/24-tag base; expand in its §6c.

Holiday season (through 2027-01-07)? Start from
`MASTER-TEMPLATE-HOLIDAY-2026-12.md`: the same fixed blocks, 12 hashtags ready
for up to 3 night seats, and a maxed 37-tag / 432-raw bank you trim to the
night.

1. Copy `MASTER-TEMPLATE.md` → `proposals/YYYY-MM-DD-<video-id>.md`.
2. Fill **Inputs** first: games actually played, length, publish date, caption
   count, thumbnail state. No guesses.
3. Build title → description → tags → hashtags → chapters in that order.
4. Run `python tools/check_package.py data/package.json` until it passes.
5. Get **named approval**: video ID + exact fields. "Fix it" is not approval.
6. Apply, reload, paste the `VERIFY` block into `audits/`.
7. Add the row to `data/vods.csv`. At 7–28 days, fill `Outcome` and the
   learning line. A change with no outcome read was decoration.

---

## Current state (latest entry 2026-12-24)

- **2026-12-24:** v3.8-holiday — `MASTER-TEMPLATE-HOLIDAY-2026-12.md`, the
  holiday-season base (12 hashtags + 0–3 seats, 37-tag / 432-raw bank, season
  line through Jan 7, 2027). No live field touched.
- **2026-12-23:** v3.6-event — `templates/PRESHOW-EVENT-NIGHT.md` and
  `proposals/2026-12-23-live-setup-rustmas.md` (Rustmas on Rust live setup;
  not applied). No live field touched.
- **2026-12-01 seed:** newest VOD package in this workspace was then
  **`gnWxCcnOI-4` — 2026-11-30**, status **REVIEW + PROPOSAL ONLY**
  (`proposals/2026-12-01-gnWxCcnOI-4.md`; not present in this migrated copy).
  Live metadata already carried a 79-char title with a `*VOD FIXED*` suffix,
  a 4-chapter block with a
  placeholder label (`TF2 Time`), 15/15 hashtags, and a hidden-tag bank that
  still held 6 Silver Pines ghosts and the `Smissmiss` typo. Title/description/tag
  edits proposed; none applied.
- **2026-12-01 seed:** prior package was **`i-cLHOfiWmI` — 2026-11-18**,
  status **PROPOSAL ONLY**, 30-char title, raw save-menu thumbnail, 3 ghost tags.
- **2026-12-01 seed:** last applied batch was **2026-11-14**, six VODs, verified live.
- **2026-12-01 seed:** gold standard **`6puu22mg3FQ`** — 91-char title,
  1,446-char description, 15 hashtags, 6 chapters, 37 tags / 446 raw.
- **2026-12-01 seed:** channel bottleneck **CTR 1.6%** on 55.9K impressions / 28 days.
  Metadata fixes impressions; the thumbnail fixes the click.
- **2026-12-01 seed:** open doctrine conflict **15-hashtag house lock vs SOUL v3's
  3–5**. See `docs/DECISIONS.md` D-004. Pick one and write it down.
- `data/vods.csv` is seeded through **2026-12-10**; uploads after that date are not
  yet in the CSV.

---

## Git hygiene

Private repo, but treat it as public anyway:

- Never commit cookies, session storage, tokens, `.env`, or browser profiles.
- Never commit raw VOD video. Use Git LFS for thumbnails over ~2 MB.
- Commit messages: `vod(<id>): apply title` / `audit(<id>): outcome read`.
- Tag template versions: `git tag template-v3.1`.
- Branch protection on `main`; work in `proposal/<id>` branches.

```powershell
git init
git add .
git commit -m "chore: seed SEO AMP repo with canon, template, ledger, validator"
git branch -M main
git remote add origin https://github.com/<you>/<repo>.git
git push -u origin main
```

---

## Folder tree

```text
.
├─ README.md
├─ AGENTS.md
├─ MASTER-TEMPLATE.md
├─ MASTER-TEMPLATE-LIVE.md
├─ MASTER-TEMPLATE-BARE.md
├─ MASTER-TEMPLATE-HOLIDAY-2026-12.md
├─ CANON.md
├─ CHANGELOG.md
├─ .gitignore
├─ .gitattributes
├─ .github/                  (not present in this migrated copy)
│  └─ workflows/validate.yml (standalone CI; use root workflows)
├─ docs/
│  ├─ DECISIONS.md
│  └─ KEYWORDS.md          (seed; add dated clusters)
├─ templates/
│  ├─ REPORTS.md
│  └─ PRESHOW-EVENT-NIGHT.md
├─ data/
│  ├─ vods.csv
│  ├─ package.example.json
│  ├─ package-live.example.json
│  └─ README.md
├─ tools/
│  └─ check_package.py
├─ audits/
│  └─ INDEX.md
├─ ledger/
│  ├─ MEMORY.md
│  ├─ PLAYBOOK.md
│  └─ REJECTED.md
├─ proposals/
│  └─ (one file per unapplied package)
├─ assets/
│  └─ thumbnails/<video-id>/
└─ archive/
   └─ (superseded LOCKED files, old proposals)
```

---

## Definition of done

A package is done when:

- all nine elements are scored, not just the easy ones,
- every length is counted by the validator, not estimated,
- every number is read this session and labeled `VERIFIED` or `ASSUMED`,
- the persona check ran and no canonical asset was touched,
- anything proposed beats what is live, or it was left alone and said so,
- the `VERIFY` block is pasted, or the failure is reported honestly.

There is no third state.
