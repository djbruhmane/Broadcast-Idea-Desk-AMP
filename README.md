# The Desk — repository layout

This repository holds two connected working systems for **(SlEEp) Night Show** / `drewdj4`. Both were migrated here from a local machine; both are live working documents, not archives.

**`.github/` is a container here, not GitHub configuration.** Only `.github/workflows/blank.yml` and `.github/workflows/pages.yml` are real GitHub configuration. Everything else under it is content. That is unusual and is deliberate: the paths are preserved from the migration, and moving them would break internal path references throughout both systems.

---

## The two projects

### `Idea Desk/` — the ammunition desk

What to do on air, what not to repeat, and why. Produces a dated card per run: two levers at most, each with a verbatim receipt from a real broadcast, plus one theory, one thing to cut, and at most one blocking question.

The discipline that makes it work: **every idea needs a verbatim quote, one timestamp, one VOD.** No receipt, no idea. Plays carry one of three statuses — VALIDATED (repeatable), ONE-TIME (canon, but happened once, never a format), NEW (candidate).

- Start at `Idea Desk/SOUL.md` — persona canon, voice, hard limits, the desk format.
- Then `Idea Desk/AGENTS.md` (boundaries) and `Idea Desk/RESOURCE-INDEX.md` (what to open when).
- Run a desk from `Idea Desk/DAILY-DESK-PROMPT.md`; the run shape and naming rules are in `Idea Desk/IDEAL-DESK-TEMPLATE.md`.
- Getting the tape out of YouTube: `Idea Desk/RUNBOOK-2026-12.md`.

### `SEO amper/` — the packaging and measurement system

What the broadcast ships in: title, description, tags, hashtags, chapters — plus one row per VOD with the numbers that came back.

Its one rule: **applied truth beats any file.** A `PROPOSAL` or `LOCKED` header is a snapshot of intent, never evidence of state. The only proof a field is live is a fresh re-read pasted into `audits/`.

- `CANON.md` (immutable brand assets), `docs/DECISIONS.md` (settled calls and known-stale claims), `MASTER-TEMPLATE.md` (the package builder).
- `data/vods.csv` — the dashboard source, one row per upload.
- `tools/check_package.py` — counts and contract checks before paste.

---

## How they fit together

They are the same show seen from two ends. The desk decides what happens on air; the packaging system decides how the recording of it is found and clicked. They share one persona canon, one brand spelling `(SlEEp)`, one set of links, and one hard rule against invented facts.

**They should read each other and currently do not.** `SEO amper/data/vods.csv` knows which uploads exist and whether they have captions; the desk needs exactly that fact at the start of every run and instead has been inferring it. `Idea Desk/projects/validated-plays.md` knows which bits are already burned; packaging needs that before it writes a hook. The one-line fix is proposed in `Idea Desk/AUDIT-2026-12-16.md` §8 and is still open as of `Idea Desk/AUDIT-2026-12-24.md`.

---

## Layout

```
.github/
├─ workflows/blank.yml        Placeholder CI. Runs echo; validates nothing.
├─ workflows/pages.yml        Rebuilds and deploys the Idea Desk portal on push.
├─ Idea Desk/                 Content project A — the ammunition desk
│  ├─ Tier 1:   AGENTS.md, SOUL.md, MEMORY.md, USER.md
│  ├─ Runbooks: DAILY-DESK-PROMPT.md, PORTAL-UPDATER-PROMPT.md,
│  │            HOW-TO-UPDATE.md, VALIDATION-CHECKLIST.md,
│  │            IDEAL-DESK-TEMPLATE.md, RUNBOOK-2026-12.md
│  ├─ State:    LEDGER.md, TODAY.md, index.md, index.html (generated)
│  ├─ Cards:    YYYY-MM-DD.md
│  ├─ projects/ ongoing folders, incl. validated-plays.md (tier authority)
│  ├─ sources/  transcript captures
│  ├─ reference/ read-only archive (persona model, idea bank, SUPER SEO, rig)
│  └─ build/    build_portal.py + theme.css
└─ SEO amper/                 Content project B — packaging and measurement
   ├─ CANON.md, MASTER-TEMPLATE{,-LIVE,-BARE}.md, AGENTS.md
   ├─ data/       vods.csv, package*.json
   ├─ docs/       DECISIONS.md, KEYWORDS.md
   ├─ ledger/     MEMORY.md, PLAYBOOK.md, REJECTED.md
   ├─ audits/     INDEX.md + frames/
   ├─ tools/      check_package.py (copied from the reference archive 2026-12-24)
   ├─ proposals/  2026-12-23-live-setup-rustmas.md
   ├─ archive/, assets/thumbnails/, templates/REPORTS.md
   └─ *.txt       historical LOCKED / PROPOSAL / BACKLOG artifacts

   The root copy now carries `proposals/` and `tools/check_package.py`
   (the checker was copied from the reference archive on 2026-12-24).
   The standalone `.github/workflows/validate.yml` named by its README is
   not present; the only workflows are `blank.yml` and `pages.yml`.
```

**Known gaps in the migrated copy:**

- `SEO amper/tools/check_package.py` is now present at the root copy; the reference copy under `Idea Desk/reference/SUPER SEO/tools/` remains the historical source.
- `SEO amper/proposals/` is present and carries the 2026-12-23 Rustmas live-setup proposal.
- `.github/workflows/validate.yml` is not present in this migrated copy; the root repository's only workflows are `.github/workflows/blank.yml` and `.github/workflows/pages.yml`. The SEO README now says so.

Details in `Idea Desk/AUDIT-2026-12-24.md`.

---

## Conventions

- **Dated cards:** `YYYY-MM-DD.md`. The portal generator globs this pattern and asserts a locked card shape on every match — a malformed card **fails the build**, loudly and by design.
- **Never name a non-card with a leading date.** `2026-12-16-BRIEFING.md` is safe today only because it does not match the glob; `BRIEFING-2026-12-16.md` is the correct form for any dated extra.
- **Standing documents** carry a topic and a month: `SHOW-GROWTH-2026-12.md`, `RUNBOOK-2026-12.md`. Revised by adding a new dated file, never by rewriting history.
- **`LEDGER.md` is append-only.** Never edit or delete a row.
- **`(SlEEp)`** is spelled exactly that way. Capital S, lowercase L, two capital E's, lowercase p. Never `(SIEEp)`, `(sleep)` or `(SLEEP)`. `build_portal.py` fails the build if it finds `Sleep`.
- **`FILE.md` (Idea Desk) and `FILE.MD` (SEO amper)** are empty upload artefacts from the migration. Inert. Documented here so nobody spends time on them.
- **`Idea Desk/reference/SUPER SEO/`** is a second copy of the `SEO amper/` material, inside the read-only `reference/` archive. The root `SEO amper/` has the live records (`data/vods.csv`, `docs/DECISIONS.md`) and the `reference/` copy's `tools/check_package.py` is the only copy of that checker here. Which copy is authoritative for a given edit is not written down anywhere — treat the root copy as live and the `reference/` copy as historical.

---

## Where to start

| You want to… | Open |
|---|---|
| Understand the show's voice and the desk's rules | `Idea Desk/SOUL.md` |
| Produce today's ammunition | `Idea Desk/DAILY-DESK-PROMPT.md` |
| Know what is settled vs stale in packaging | `SEO amper/docs/DECISIONS.md` |
| See what happened and what it did | `SEO amper/data/vods.csv` |
| Know which bits are already burned | `Idea Desk/projects/validated-plays.md` |
| Get captions out of YouTube | `Idea Desk/RUNBOOK-2026-12.md` |
| Read the current state of the repository | `Idea Desk/AUDIT-2026-12-24.md` |
| Read the 2026-12-16 full briefing | `Idea Desk/2026-12-16-BRIEFING.md` |
| Know how the MD relates to `index.html` and GitHub Pages | `Idea Desk/PAGES-SETUP-2026-12.md` |
| Plan festive, winter-season content | `Idea Desk/FESTIVE-LINEUP-2026-12.md` |

---

## History

Migrated from a local Windows machine (`Z:\OpenCode AI\Idea Desk AMP`, `Z:\HERMES`) and uploaded to GitHub in six commits, December 16–17. Paths beginning `Z:\` in the older documents are historical from that machine and do not exist here. `Idea Desk/reference/baselines/` holds the last known-good outputs from the scheduled-cron era; the desk is now on-demand only and there is no schedule.