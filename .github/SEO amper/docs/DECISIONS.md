# DECISIONS — what is settled, what is stale, what is open

Append-only. If a decision reverses, add a new row; never rewrite the old one.
Every entry names the evidence and the failure it prevents.

**Seeded:** 2026-12-01 from `AMP-REVIEW-2026-11-17.md`,
`BACKLOG PROPOSAL - 2026-11-14.md`, and the applied live reads in the LOCKED
files.

---

## 1. Settled

| ID | Decision | Evidence | Failure it prevents |
|---|---|---|---|
| D-001 | **Applied truth beats any file.** A fresh Studio re-read is the only proof of state. | The Nov 14 batch and Blue Season both had false `PROPOSAL ONLY` headers while the fields were live. | Agents "fixing" already-correct fields, or claiming success from a click. |
| D-002 | **`43 tags / 492 chars` is dead.** Working band: 34–37 tags, raw 410–447, Studio ≤500. | BACKLOG line 419: the bank scored **548/500**, Save disabled. Gold `6puu22mg3FQ` carries **37/446**. | Restoring an unsavable bank on every VOD, then dropping real tags to fit. |
| D-003 | **Titles are TF2-first:** `TF2 <theme> Fortress 2 (SlEEp): <games/hook>`. | Applied titles across six VODs; `6puu22mg3FQ` ranks #1 `tf2 vod`, #2 `tf2 horror reaction`, #3 `tf2 friday the 13th`. | Retitling live VODs to match obsolete `(SlEEp)`-leading drafts. |
| D-004 | **Hashtags: 15 is the shipped default; 3–5 is SOUL v3 doctrine.** Conflict is open (see §3). | Every applied VOD is 15; SOUL v3 says 3–5; Nov 21 package proposes 5 and flags it. | Blending the two and pretending one is the rule. |
| D-005 | **After Nov 7, seasonal tags rotate out.** `#ScreamFortress` seat → `#TF2`; `scream fortress` / `tf2 halloween` → `tf2 horror` + current content. | 13th Friday and Blue Season applied precedent; Scream Fortress 2026 ended Nov 7. | Dead seasonal tags eating budget and impressions. |
| D-006 | **One-off games do not become permanent keepers.** | `godzilla` was added on Delayed Fate and shipped — a documented exception, not a rule. | A one-night game taking a permanent slot forever. |
| D-007 | **0 captions = no transcript claims.** | `i-cLHOfiWmI` had 0 tracks; no line may be quoted. | Invented "Drew said" copy and ghost-tag checks against unread segments. |
| D-008 | **Chapters: 3–5, `00:00 TUNE`, zero-padded, ascending, never invented.** | 26–42-item auto-lists hurt scrub retention; two Blue Season/VET stamps remain unverified. | Wrong boundaries presented as fact. |
| D-009 | **Description block order is immutable.** Title line → hook → chapters → links → point block → site → TL;DR → hashtags. | Brand lock across every applied package; Nov 18 broke it. | Links above chapters, which buries the games and the chapters. |
| D-010 | **The click is the bottleneck, not the metadata.** Channel CTR 1.6% on 55.9K impressions / 28 days. | BACKLOG §1; Hallows 3.2% CTR on the fewest impressions. | Spending another month on tags while the thumbnail stays a raw menu. |
| D-011 | **A video under 7 days cannot convict a title, thumbnail, or format.** | SOUL v3 failure handling; Nov 18 VOD was 2.7 days old at review. | Verdicts from noise, and premature reverts. |
| D-012 | **No second video edits.** Named approval covers named fields only. | Approval ladder, hard walls. | "While I'm here" scope creep. |
| D-013 | **A live page ships the final title and a game category before Go Live; no placeholder.** The title field must equal description line 1. | 2026-12-02 live setup: title `Fortress 2 (SlEEp)` (19), description line 1 (81), category empty. | The first hour is indexed under a string nobody searches, and the page and description disagree. |
| D-014 | **Live copy is present tense; the VOD copy is past tense.** `This stream never happened` is a punchline, not a live disclaimer. | 2026-12-02 live setup pasted the Nov 18 VOD hook, including the line, into a live page. | A live viewer reads a replay hook and a line that says the stream is fake. |
| D-015 | **Title order is funky-name first:** `<funky name> Fortress 2 (SlEEp): <games/hook>`. The `TF2`-first order in `CANON.md` §4 is stale. | Drew, 2026-11-24 (`Hermes/profiles/seo-manager/memories/MEMORY.md:23`; `channel-rules/BASE-TEMPLATE-v7.md:60-64`). Live `93H-FnDq9Fs` and `Uf95PUpwh08` titles. | The checker and packages rejecting every current house title, or retitling live VODs back to `TF2`-first. |
| D-016 | **Preserve the live point-block asterisk form; do not normalize `*` ↔ `**`.** | `93H-FnDq9Fs` live description is single (`*Need...*`, `*TL;DR:*`); the 2026-12-02 draft was double. | A cosmetic normalization that touches a verbatim block and creates a false diff. |
| D-017 | **The site link sits in the link block as `REDEEMER: https://djbruhmane.github.io/`** after `CHECK OUT MY TWITCH:`; no standalone site line below the point block on new pages. Older pages keep their form (D-016). | Drew, 2026-12-28; live `h7-1tqhgPMI` (12/22) and `RY12uTOYqtg` (12/27) descriptions. | Agents pasting the retired site line below the point block and splitting the fixed block. |

**Supersession note (2026-12-03, appended — D-003 is not rewritten):** D-003
(`Titles are TF2-first`) is reversed by D-015. The `6puu22mg3FQ` search ranks in
D-003 stay true; the *pattern* does not. Read D-003 as history, not as the rule.
`CANON.md` §4 line 89 still prints the retired order and is **not** patchable by
this desk — `CANON.md` is outside the no-ask write list. A named edit is needed.

---

## 2. Stale artifacts — do not trust their status lines

| Artifact | Stale claim | Current truth | Status |
|---|---|---|---|
| `Scream Fortress Night VOD - SEO LOCKED.txt` | `(SlEEp)`-leading title; 43/492; 15 hashtags | Applied as `TF2 Sacred Scream Fortress 2 (SlEEp): …` (87), 36 tags / Studio 499. | Superseded |
| `Night C - 2026-11-03 - LOCKED.txt` | `(SlEEp) Night Show —`; 43/492 | Applied TF2-first (87), 36 / 499. | Superseded |
| `Godzilla VOD - SEO LOCKED.txt` | `(SlEEp) Delayed Fate:`; 43/492 | Applied TF2-first (82), 36 / 496. | Superseded |
| `Blue Season VOD - SEO LOCKED.txt` | `Status: PROPOSAL ONLY — nothing applied` | Title, tags (36/440), hashtags applied; description live at 1,434 with a different chapter label. | Header false |
| `13th Friday VOD - SEO LOCKED.txt` | 43/493 bank | Live is Drew's hand edit: **37/446**, 91-char title. | Superseded |
| `BACKLOG PROPOSAL - 2026-11-14.md` | `Status: PROPOSAL ONLY — nothing applied` | APPLIED section (§ after line 400) records all six saved and re-read. | Header false |
| `OpenCode Project - handoff-2026-11-10…md` | 43/492; 14/15 normal nights; `(SIEEp)` | 43/492 dead; applied is 15/15; `(SIEEp)` was a live-page error only. | Historical |
| `PROPOSAL - 2026-11-21 i-cLHOfiWmI` | `NOT APPLIED` | Still true — this one is actually a proposal. | Current proposal |
| `CANON.md` §4 | `TF2 <theme> Fortress 2 (SlEEp): …` is the house title order | Funky name first, per Drew 2026-11-24; live `93H-FnDq9Fs` and `Uf95PUpwh08`. | Stale — packages follow the live order; a CANON patch needs a named edit |

**Rule:** if a file's status line contradicts the APPLIED section or a verify
block, the APPLIED/verify block wins. Move the file to `archive/`; do not edit
its history.

---

## 3. Open — Drew's call

| ID | Question | Options | What unblocks it |
|---|---|---|---|
| O-001 | Hashtag count: 15 or 3–5? | A) Keep 15 (applied, safe). B) Move to 3–5 (SOUL v3, puts games in the visible three). | One line from Drew. Then patch CANON §5 and D-004. |
| O-002 | Is `godzilla` permanent or a one-off exception? | A) Permanent (it searches). B) Seat only when played. | Ratify 37/446 as the ceiling first. |
| O-003 | Blue Season chapter label fix: `00:05:15 TF2 Time` → `TF2 & TF2 Classified (TF2 Time)`? | A) Apply. B) Leave. | Named approval on that field. |
| O-004 | Two unverified stamps: Chill Killa Silver Pines `05:17:00`, VET Silver Pines `04:15:00`. | Confirm or move. | Exact frame / author stamp. |
| O-005 | Thumbnail system: who builds and A/B tests it? | Generator candidates, 1,000-impression floor. | Owner + first test variable. |
| O-006 | Next VOD lineup + exact chapter stamps. | — | Drew confirms games before packaging. |
| O-007 | `93H-FnDq9Fs` runtime is 10:03:24 but the last supplied stamp is `04:43:14`. Is the Silver Pines block the remaining ~5h20m, or is a stamp missing? | A) Stamp is right, long closer. B) A later boundary is missing. | One look at the VOD, or an author stamp. Proposal holds the five supplied stamps unchanged. |

---

## 4. How to add a decision

```text
| D-0NN | <decision in one sentence> | <file:line / live read / metric> | <the failure it prevents> |
```

A decision without evidence is a preference. Preferences go in the proposal, not
here.
