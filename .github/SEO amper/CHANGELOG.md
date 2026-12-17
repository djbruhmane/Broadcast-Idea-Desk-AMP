# CHANGELOG — template and canon versions

Semantic-ish: `vMAJOR.MINOR` where MINOR is a contract addition and MAJOR is a
breaking change to a locked block.

## v3.4 — 2026-12-03

`tools/check_package.py`. No live field touched.

**Changed**

- The title check accepts the settled funky-name-first order
  (`<funky name> Fortress 2 (SlEEp): …`) instead of requiring a `TF2` first
  token. It still requires `Fortress 2 (SlEEp)`, exactly one colon, and the
  brand before the colon.
- The block-order check accepts `*TL;DR:*` and `**TL;DR:**`. Live fields ship
  both; the checker was hard-coded to the double form.

**Prevents**

- A false FAIL on every current house title after Drew retired `TF2`-first on
  2026-11-24.
- A false FAIL on a description that preserves the live single-asterisk point
  block.

**Added**

- `proposals/2026-12-03-93H-FnDq9Fs.md` — Smissmas Soon package, not applied.
- D-015 (title order) and D-016 (asterisk form) in `docs/DECISIONS.md`.

**Open**

- `CANON.md` §4 still prints the retired `TF2`-first order. The package follows
  the live order; a CANON patch needs a named edit.

## v3.3-live — 2026-12-02

`MASTER-TEMPLATE-LIVE.md`, `data/package-live.example.json`, checker `phase`.
No live field touched.

**Added**

- A live/pre-show builder: final title and category before Go Live, present-tense
  hook, no chapters until the stream ends, post-stream conversion.
- A counted 150-char budget table for the title plus the first hook sentence.
- A live example: 56-char title, 949-char description, 35 tags / 437 raw, Mode B
  5 hashtags, 0 chapters. `check_package.py` passes with 0 errors, 0 warnings.
- `phase: "live"` / `--live` in the checker: 0 chapters allowed; VODs still
  require 3–6. A live package with chapters warns and still validates them.
- `proposals/2026-12-02-live-setup.md` — audit of the current live setup, not
  applied.

**Prevents**

- A 19-char placeholder title and an 81-char description line that do not match.
- An empty category on a live page.
- Pasting a past-tense VOD hook and `This stream never happened` into a live
  description.
- 15 hashtags whose first three are brand-only, so no game gets the visible slot.
- Four ghost tags (`tf2 horror`, `don't join team red`, `tf2 sfm horror`, `gta 6`)
  on a night with no such segments.
- A live package failing the VOD checker because it has no chapters yet.

**Corrected**

- `MASTER-TEMPLATE-BARE.md` TF2 spine count: 24 tags / 283 raw, not 282.
  "fortress" is 8 letters; the old arithmetic counted 7.

## v3.2-bare — 2026-12-01

`MASTER-TEMPLATE-BARE.md`. A cold-start base for a night with no context yet.
Adds no doctrine — `CANON.md` still wins every disagreement. No live field
touched.

**Added**

- Description scaffold that ships ~790 chars of verbatim furniture plus the
  chapter frame, leaving ~385–655 for title, hook and chapters inside the
  applied 1,176–1,446 band.
- Hashtags at **12/15** — canon core 12, intact and in order — with the three
  seats left empty on purpose.
- Tags in two tiers: **20** show tags (237 raw), **24 / 283 raw** with the TF2
  spine appended. Leaves 10–13 tags / 127–164 raw to reach the working band.

**Prevents**

- Game tags baked into a base, shipping as GHOSTs on any night that game did
  not play. The base names no game.
- Three live variants of the `*Need` / `**TL;DR:` furniture. The bare file uses
  canon's double form and says why.
- Loading the description with all 15 hashtags and all 37 tags before the night
  is known, then having to cut.

**Open, not decided here**

- Hashtags last vs first in the description block order (CANON §3).
- `TF2`-first title vs the handoff's never-lead-with-TF2.
- `00:00 TUNE` vs `00:00:00 TUNE` — CANON §7 states both forms. Bare uses
  zero-padded.

## v3.1 — 2026-12-01

Repo seed. No live field touched.

**Added**

- `MASTER-TEMPLATE.md` — nine-element package builder with counted budgets and a
  worked example (`i-cLHOfiWmI`).
- `CANON.md` — links, block order, verbatim furniture, tag working band,
  persona lines, never-list.
- `docs/DECISIONS.md` — 12 settled calls, 8 stale artifacts, 6 open questions.
- `docs/KEYWORDS.md` — dated autocomplete clusters and held ranks.
- `data/vods.csv` — 9 VODs, one row each.
- `data/package.example.json` + `tools/check_package.py` — counts and contract
  checks before paste.
- `templates/REPORTS.md` — review, weekly, growth, verify, audit shapes.
- `ledger/` — MEMORY, PLAYBOOK, REJECTED.
- `audits/INDEX.md` — 9 rows, outcome slots open.

**Corrected**

- `43 tags / 492 chars` recorded as unsavable (Studio 548/500). Working band is
  34–37 tags, raw 410–447, Studio ≤500.
- Title pattern recorded as TF2-first with `(SlEEp)` before the colon.
- Hashtag default recorded as 15/15, with the SOUL v3 3–5 doctrine logged as an
  open conflict (D-004), not silently resolved.
- `(SIEEp)` recorded as a historical live-page error, banned.
- False `PROPOSAL ONLY` status lines in Blue Season and BACKLOG recorded as
  stale.

**Known gaps**

- Two Silver Pines stamps unverified (Chill Killa `05:17:00`, VET `04:15:00`).
- Thumbnails/CTR have no owner or test log yet.
- `godzilla` keeper status unresolved.
- The Nov 18 package is still a proposal.

## v3.0 — 2026-11-17

`SOUL.md` v3 — channel manager scope: nine elements, sizing ladder, packaging,
retention, social, growth, playbook/rejected ledgers. Supersedes the v2 metadata
agent scope.

## v2.0 — 2026-11-10

Metadata system handoff: locked tag box, hashtag core, rotating game seats,
description layout. (Later debunked: the 43/492 bank.)
