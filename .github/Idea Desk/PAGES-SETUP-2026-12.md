# PAGES SETUP — the Markdown, the HTML, and GitHub Pages, 2026-12

**Written:** 2026-12-16. Answers three questions: does the Markdown link to the HTML, is the HTML current, and will the portal stay up to date if this repository is served as a GitHub Pages site.

---

## 1. Does the Markdown link to `index.html`?

**No — and that is by design.** A search of the portal's own sources (`index.md`, `TODAY.md`, every dated card, `projects/*.md`, `HOW-TO-UPDATE.md`, `RESOURCE-INDEX.md`, `AGENTS.md`, `VALIDATION-CHECKLIST.md`, `PORTAL-UPDATER-PROMPT.md`) finds no Markdown link to `index.html`. The only files that mention `index.html` are the instruction documents, and `projects/redeemsite.md` / `projects/betthat.md`, which talk about a different site (the Redeems menu at `djbruhmane.github.io`, not this portal).

The relationship runs the other way: `index.html` carries `data-src="…"` on each page, linking out to the `.md` source it was rendered from. So there is no Markdown-to-HTML link to update. What would need refreshing is `index.html` itself, and it is generated, not edited.

## 2. Is `index.html` current?

**No.** It is at least the build that includes the **2026-12-07** card (index.md's "Newest card" line says so). Today's card `2026-12-16.md` — and therefore its two levers — is **not** in it. To bring it current, the generator has to run:

```
python build/build_portal.py
```

from `.github/Idea Desk/`. **This session had no shell**, so that command was not run. I checked the new card against the generator's own rules by reading `build_portal.py`:

- The generator globs `????-??-??.md` and parses every match. `2026-12-16.md` matches; `2026-12-16-BRIEFING.md`, `AUDIT-2026-12-16.md` etc. do **not** (the pattern requires `.md` straight after the day), so the extras will not be parsed as cards.
- `parse_daily()` looks for `THE READ`, `1 BET`, `1 KILL`, `1 QUESTION`, and 1–2 `LEVER` blocks with `Receipt`/`Why`/`Do`/`Energy`/`Cost`. The new card has two levers, all five fields each, no legacy `5 PLAYS` marker — that is the home-desk format branch in the script.
- `load_marks()` reads `projects/validated-plays.md` for `- MARK: … | TIER: …` lines; it does not match any of today's titles, so no badge is rendered.
- The build asserts `"Sleep" in doc_html` must be false; no portal source contains that capitalised string. It also asserts `"Sire Drew Augustus the Fifth"` is still `ONE-TIME` (it is) and that every page id appears in the output (they will).

So the card should parse and the build should pass — but that is a reading, not a run. **The first real execution will be in the GitHub Actions workflow below.**

## 3. GitHub Pages — what was added

A new workflow was added: **`.github/workflows/pages.yml`**. It does four things on every push to `main` (and on manual dispatch):

1. Checks out the repository.
2. Runs `python3 ".github/Idea Desk/build/build_portal.py"` to rebuild `index.html` from the Markdown.
3. Copies the portal's sources to a staging folder `public/` — `index.html`, every `.md` at the desk root, `projects/*.md`, and an empty `.nojekyll`.
4. Publishes `public/` as a GitHub Pages artifact and deploys it.

Weight: this does not commit the rebuilt `index.html` back into the repository. The Markdown stays canonical; the site is rebuilt from it on every push.

### To turn it on (one-time, in the GitHub web UI)

1. **Settings → Pages → Build and deployment → Source: GitHub Actions.**
2. Push to `main`, or run **Actions → Idea Desk portal → Run workflow**.
3. The site is at `https://<account>.github.io/<repo>/` (or at `https://<account>.github.io/` if the repo is named `<account>.github.io`, which it is not here — `djbruhmane.github.io` is the separate Redeems site).

**Requirements and caveats:**
- GitHub Pages on a **free** plan requires a **public** repository. On a **private** repository it needs a paid plan. The workflow's build job runs either way and will show the portal build result in the Actions log; only the deploy job needs Pages enabled.
- GitHub Pages cannot serve a branch subfolder like `.github/Idea Desk/` from a branch source at all — the branch source only offers the repository root or `/docs`. That is why the workflow stages the folder into `public/`.
- The workflow's first run is the first real test of the generator on this copy of the repository. If it fails, the log will name the failing `SystemExit` message from `build_portal.py` (bad lever fields, out-of-order sections, a page id missing, the brand check).

### What it means for "download the repo"

- After `git pull` (or a fresh clone after the next push), the Markdown — including today's card — is in the repository. `index.html` is **not** updated until the generator runs (locally, or by the workflow).
- You can open `index.html` locally after building; it is a single file with its CSS inlined and works offline, using hash routes (`#home`, `#day/2026-12-16`, `#project/validated-plays`, `#doc/how-to-update`).
- `index.md` is still the "THE DESK" landing source; its counts (15 cards, 7 folders) will be stale until someone runs the portal updater. The portal updater job is on demand by `SOUL.md`'s own rule; this session did not rewrite it.
- The old standalone `Redeems` site (`djbruhmane.github.io`) is a different repo and is untouched by this workflow.