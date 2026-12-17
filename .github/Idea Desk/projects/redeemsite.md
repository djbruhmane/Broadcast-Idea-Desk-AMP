# REDEEMSITE AMP

**STATUS: built, static, audited 2026-11-17, live at <https://djbruhmane.github.io/>. Two accessibility hotfixes and a `data.js` resync shipped 2026-11-18.**

## WHAT IT IS

A copy-to-clipboard stream menu for `Drewdj4`: every chat command, redeem and game, with point cost, cooldown and status. The job is finding a command and copying it mid-stream, so the cards lead with the command name and pin cost to the same row. Search is sticky; sections are collapsible.

`data.js` is the only content file. It is hand-edited — the site does not read live point balances. The money numbers on the cards are display values, not account state.

## FILES

| File | Role |
|---|---|
| `index.html` | The deployed file, 1,230 lines. Byte-identical to what the live URL serves. |
| `index-AMPED.html` | Redesign proposal dated 2026-11-17. Its own header says "NOT the live file," and it is not deployed — `https://djbruhmane.github.io/index-AMPED.html` returns 404. Keeps `src="data.js?v=4"` and the whole `window.MENU` contract. |
| `data.js` | The content contract: 16 sections, 146 items, `updated: "2026-11-09"`. Header says it is the only file you ever edit. |
| `AMP-DESIGN-NOTES-2026-11-17.md` | The audit, rationale and change list behind `index-AMPED.html`. |
| `Prompt.txt` | The redesign brief. Lines 20–798 embed an older, simpler 798-line copy of `index.html`; it is not the file on disk. |

## CONTENT SNAPSHOT — `data.js`

- 16 sections, 146 items: 25 `new`, 3 `updated`, 44 `disabled`, 74 with no badge.
- Costs are per card and support a number, `FREE`, `?` (TBC), or a string like `20pt stake`.
- Intro states 1 point per minute watched; `!c` prints the quick list in chat.
- Links: Twitch, YouTube, Discord.
- Ledger-adjacent sections exist (`Egg Cohost` 18 items, `Utility` 8, `Mod & Broadcaster Tools` 14) but this page did not verify each command against Streamer.bot.

## WHAT THE 11-17 AUDIT FOUND

- **Palette:** the live file declares the nine allowed values at `index.html:26-34`, but also carries off-palette hex and rgba literals. The amped file uses palette-derived rgba and `color-mix()` only, and a source scan found no off-palette values.
- **Contrast:** the Updated badge is bone on solid amber at 4.07:1, below AA for 0.68 rem bold. The amped file switches it to `--amber-soft` with an amber inset rail, about 13.4:1.
- **Motion:** the live sun-wheel CSS animation loops every 210 s. The amped file drives the masthead wheel, footer wheel and section marks from the same throttled `--year-angle` clock as the canvas.
- **Not verified:** no rendered screenshot, no runtime or frame-rate measurement, no touch check, and no effective-contrast test over the moving canvas. Both inline scripts passed `node --check`; the HTML parse found no tag mismatches.

## DEPLOYMENT

- **Live URL:** <https://djbruhmane.github.io/> — the Bog Terminal stream menu.
- **Host:** GitHub Pages, repo <https://github.com/djbruhmane/djbruhmane.github.io>.
- **Serving branch:** `Redeems`, at the repo root. `main` holds only `README.md`, so site files committed there do not reach the live URL.
- **Workflow, confirmed 2026-11-18:** edit → commit on `Redeems` → push → Pages rebuild. The `cf8a411` push was serving the new file about 40 seconds later.
- **Verified:** live `index.html` SHA256 `405884c3…e182` matches the folder copy exactly. Live `data.js` matches the folder copy line for line — identical SHA256 once CRLF is normalized; the folder copy is CRLF, the served file LF. Live page renders 146 cards.

### `data.js` resynced 2026-11-18

Live and folder had drifted. Both gaps are closed in commit `11b5741`:

- **Egg Cohost label:** `EggBot` is correct. Live already said it; the folder said `StreamLinkr` and now matches.
- **2026-10-29 changelog entry:** removed from both. Live still carried a truncated `"Tone pass "` stub; the folder had the full sentence. There is no entry now.

**Changelog rule, from Drew:** a line is for a shipped change to the menu — a command, a price, a section. Voice and tone editing does not get an entry, and anything that reads like AI filler gets cut.

## HOTFIXES SHIPPED 2026-11-18

Commit `cf8a411` on `Redeems`, two changes only:

- **Updated badge contrast:** `.b-updated` moved off bone-on-solid-amber (4.07:1, failed AA at 0.68 rem bold) to `--amber-soft` with an amber inset rail. Measured 13.43:1 on the live page.
- **Cooldown label:** the `⏱` emoji became an inline SVG clock plus `<span class="sr-only">Cooldown: </span>`, so a screen reader hears the word instead of a stray symbol. `.cool` is `inline-flex` with an 11 px icon.

Checked on the live URL: 146 cards, no console errors, search filters 146 → 2 → 146. The rest of the 11-17 audit (off-palette literals, the 210 s sun-wheel loop, the `index-AMPED` migration) is untouched.

## OPEN

- Does `index-AMPED.html` ship, or does `index.html` stay canonical? It is not deployed today.
- Is `updated: "2026-11-09"` the real last content change, or just the last hand-edit? It still says 11-09 after the 11-18 resync, which only removed a changelog line.
- Are the 44 disabled items intentionally parked, or stale listings?
- Who edits `data.js`, and is there a review step before a commit goes live?
- Do the menu card costs match current Streamer.bot redeem costs? Not checked.
- Off-palette hex/rgba literals and the 210 s sun-wheel loop remain live. Cosmetic and motion only; neither blocks reading or copying a command.

## UPDATE RULE

Read the files before writing anything here. Record exact paths and what each file actually does. Mark unknowns OPEN.
