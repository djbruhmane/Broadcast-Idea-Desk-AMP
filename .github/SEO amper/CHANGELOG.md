# CHANGELOG — template and canon versions

Semantic-ish: `vMAJOR.MINOR` where MINOR is a contract addition and MAJOR is a
breaking change to a locked block.

## v3.9-redeemer — 2026-12-28

`CANON.md` §3/§3a, `tools/check_package.py`, templates, `docs/DECISIONS.md`
(D-017), `proposals/2026-12-28-RY12uTOYqtg.md`, `data/package-RY12uTOYqtg.json`.
No live field touched.

**Changed**

- The site URL is now part of the GOD BLESS link block as
  `REDEEMER: https://djbruhmane.github.io/` (after `CHECK OUT MY TWITCH:`), with
  no standalone site line below the point block — the form live on 12/22 and
  12/27. New pages use it; older pages keep their form (D-016).
- `check_package.py` block-order check accepts the REDEEMER form and the old
  site-below form (site URL must sit between GOD BLESS and TL;DR).
- Templates (`MASTER-TEMPLATE*.md`, `templates/PRESHOW-EVENT-NIGHT.md`) carry
  the new block.

**Added**

- `proposals/2026-12-28-RY12uTOYqtg.md` — Where the Snow VOD enhancement:
  title A 81, description with hook + 6 chapters + REDEEMER block, 34 tags /
  430 raw, Mode A 15 hashtags. Not applied.

## v3.8-holiday — 2026-12-24

`MASTER-TEMPLATE-HOLIDAY-2026-12.md`. A holiday-season base template for VODs
from 2026-12-24 through 2027-01-07 (last Smissmas / Rustmas night). No live
field touched.

**Added**

- Holiday base: title formula fixed with a holiday night-name frame; a
  season-voiced description frame in CANON §3 order with a date-bound `🎄`
  line; **12 core hashtags** in the description ready for 0–3 night seats; a
  maxed **37-tag / 432-raw** holiday bank (20 show + 4 TF2 spine + 4 Smissmas
  + 9 rotation seats) with a verified swap bench and per-night trim rule.
- Worked fill from `SHkPUE_z1Og` (12/14): the bank trimmed 37 → 34 tags for the
  night.

**Changed**

- `README.md` map, seven-step path, current state, and folder tree point to the
  holiday template.

**Prevents**

- Rebuilding the tag field from a 20-tag skeleton every night during the season.
- Shipping fewer than 12 hashtags or more than 15.
- Keeping Smissmas tags, the `#Smissmas` seat, or the `🎄` line past Jan 7.
- Copying a rotation seat (`rustmas`, `cheese rolling`, `tf2 classic`) onto a
  night it did not air.

**Open, not decided here**

- Hashtag count: Mode A 15 or Mode B 3–5 — D-004 / O-001 (this template follows
  the 12-hashtag Mode A base).
- `CANON.md` §4 still prints the retired TF2-first title order.

## v3.7-audit — 2026-12-24

`tools/check_package.py` copied from `Idea Desk/reference/SUPER SEO/tools/` into
the live root copy. No live field touched.

**Fixed**

- Title first-60 check now requires `Fortress 2` (the funky-name-first house
  pattern per D-015) instead of `TF2`, which rejected current titles such as
  `Smissmas Soon Fortress 2 (SlEEp)`.
- Placeholder chapter check now catches `Video uhh` as well as `TF2 Time`.
- README current-state and CI notes updated to stop claiming a standalone
  `.github/workflows/validate.yml` that is not in this migrated copy.

## v3.6-event — 2026-12-23

`templates/PRESHOW-EVENT-NIGHT.md`,
`proposals/2026-12-23-live-setup-rustmas.md`. No live field touched.

**Added**

- Event/drop-night pre-show add-on: verify event facts on the official page,
  name the platform where drops count, write a four-sentence live hook, and
  keep the live page chapter-free.
- 2026-12-23 Rustmas on Rust live proposal: Option A 58-char title, 1,431-char
  live description, 34 tags / 429 raw, Mode B 5-hashtag reach switch,
  YouTube game Rust, Twitch title/category/drops, chat pin and thumbnail brief.
- `templates/PRESHOW-EVENT-NIGHT.md` linked from `MASTER-TEMPLATE-LIVE.md`,
  `README.md`, and `audits/INDEX.md` (proposal row, Applied **no**).

**Changed**

- Live copy now puts Twitch/Kick drops on their platforms, not on YouTube:
  "watch-time drops on each" plus "link Steam to Twitch or Kick."
- Rustmas event facts are read from Facepunch's 17 December 2026 devblog and
  the Facepunch Twitch drops portal, not carried from the older OBSERVED note.

**Prevents**

- A live page that promises drops to viewers who cannot claim them on YouTube.
- An event date, reward, or "last chance" invented from a search summary.
- A pre-show hook that spends the 150-character snippet on vibes before it names
  the game, event, or drop platform.
- Tags that keep expired seasonal seats after the event ends.

**Open, not decided here**

- Hashtag count: Mode A 15 or Mode B 3–5 — D-004 / O-001.
- The brief's "revenue-track games" label is not verified; the package uses the
  12/22 live page's names (new chat games, play-money casino, Fishing season).
- Whether TF2 opens tonight; optional tag variant in the proposal.

## v3.5-baseline — 2026-12-18

`MASTER-TEMPLATE-BARE.md`. A baseline VOD builder for a finished stream whose
night is not written yet. No live field touched.

**Added**

- A fill-only table: show name, games in order, hook, week, next live, stamps,
  labels, game tags, game hashtags, pin. No game, map, class, guest, or stamp is
  baked into the base.
- A paste-ready description frame in CANON §3 order, including the optional
  next-live line after chapters and the fixed point block. Title line 1 is still
  the only line that must match the live title exactly.
- A first on-mic chapter seat when a real stamp exists, from
  `SHOW-GROWTH-2026-12.md` §2.1. It is a recommendation, never a licence to
  invent a stamp.
- A release sheet: category, pinned schedule/question with no link, series
  playlist, one-video end screen, and the 120 px thumbnail rule.
- A counted pre-paste checklist covering title, description, chapters, hashtags,
  tags, pinned comment, category, thumbnail, and named approval.

**Changed**

- Title order follows D-015 (funky night name first). `CANON.md` §4 still prints
  the retired TF2-first order; this file names the conflict instead of blending
  it.
- Hashtag default stays Mode A / 15 (12 core + 3 game seats); Mode B / 3–5 is
  labelled the reach switch, not blended. D-004 / O-001 is still Drew's call.
- Tag base stays 20 show tags / 237 raw; +4 TF2 spine = 24 / 283 raw. Tier 3
  expands only with games and bits that actually played.
- The optional next-live line now sits after chapters, per CANON §3.
- Existing live pages preserve their `*` or `**` point-block form (D-016); new
  VODs use canon's double form.
- `README.md`, `MASTER-TEMPLATE.md`, and `AGENTS.md` now point to this file as
  the baseline VOD path, not a pre-show cold start.

**Prevents**

- A baseline that names games and ships GHOST tags on any night they did not
  play.
- A title that leads with `TF2` and buries the actual night name, or a title line
  that does not match description line 1.
- A description that promises a next live date nobody supplied, or a pinned
  comment that is a link and kills its own replies.
- A tag set below the 34–37 / 410–447 band because there was no slot for real
  games, or a 43/492 bank restored past Studio's ceiling.

**Open, not decided here**

- Hashtag count: Mode A 15 or Mode B 3–5 — D-004 / O-001.
- CANON §4 title order still needs a named live-copy patch.
- Whether the first on-mic chapter earns a permanent slot beyond the three-to-five
  band.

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
