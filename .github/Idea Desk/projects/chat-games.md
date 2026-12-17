# CHAT GAMES (OBS OVERLAYS)

**STATUS: three games documented from their own wiring guides. All three are installed under `C:\Streamer.bot\Chat Games\` and have written state or logs during the 11-12 → 11-17 run. Whether each command is still attached in the current Streamer.bot action list was not verified here.**

Each build is one self-contained `CPHInline` action with one Execute C# sub-action. No extensions, no second process. The overlay installs itself on first run, is version-stamped, and backs up the old file to `.v<old>.bak`. All three read the channel's points var; identity is always `platform:userId`.

## HOLD THE LINE

| Field | Value |
|---|---|
| Entry | `hold_the_line.cs` action + `holdtheline_overlay.html` overlay |
| Install | `C:\Streamer.bot\Chat Games\Hold The Line\Overlay\` |
| Commands | `!hold` (start / go / join / next / top / help / again), `!place`, `!remove`, `!forfeit` — four commands, one action |
| Transport | `holdtheline_state.json`, rewritten every step; local OBS browser source. `WIRING.md` documents no socket and no external extension. |
| Currency | Ante and payouts on the persisted `points` var; in-game coins are separate and never touch points. Deputy win pays 10 points by default. |
| Status | Installed and running: `HTL-log-2026-11-14.txt` and `holdtheline_state.json` both stamped 2026-11-14 01:23. |
| Notes | One global game at a time; only the starter can place, remove or forfeit; 3 lanes × 6 units; overlay is the v6 DreamGlass field console, 600 px, top-left. |

Source: `Z:\HERMES\PROJECTS\hold-the-line\WIRING.md`, `README.md`, `hold_the_line.cs`.

## ROB

| Field | Value |
|---|---|
| Entry | `rob.cs` action + `rob_overlay.html` overlay |
| Install | `C:\Streamer.bot\Chat Games\Rob\Overlay\` |
| Commands | `!rob @target` — one command, one action, no subcommands |
| Transport | `rob_state.json` polled every 500 ms |
| Currency | Points var resolved `currency_ProductSettings` → loyalty globals → `points`. Cross-platform robs are blocked: separate ledgers, no house funding. |
| Status | Installed and running: `rob_state.json` and leaderboard stamped 2026-11-14 02:27; `ROB-log-2026-11-12.txt`. Settings: Enabled true, FreeGame false, Twitch + YouTube on, Kick off. |
| Notes | Twitch can resolve any name. YouTube and Kick need `targetUserId` or an Add Target Info action — the "I can't see them" reply is documented behaviour. Repo command id is the real `1f4bfbfb-f4a0-432b-9c25-63c5d846e6e9`. |

Source: `Z:\HERMES\PROJECTS\rob\WIRING.md`, `rob.cs`.

## CRIME

| Field | Value |
|---|---|
| Entry | `crime.cs` action + `crime_overlay.html` overlay |
| Install | `C:\Streamer.bot\Chat Games\Crime\Overlay\` |
| Commands | `!crime` — one command, one action, no subcommands |
| Transport | `crime_state.json` polled every 500 ms |
| Currency | Same points-var resolution as Rob; platform-scoped, so a crime on Twitch never touches a YouTube balance |
| Status | Installed and running: `CRM-log-2026-11-17.txt` and `crime_state.json` both stamped 2026-11-17 01:22 — the newest activity of the three. Settings: Enabled true, FreeGame false, Twitch + YouTube on, Kick off. |
| Notes | DREAMGLASS theme. No `backdrop-filter` on purpose: an OBS browser source only sees its own page, so the blur would blur nothing. |

Source: `Z:\HERMES\PROJECTS\crime\WIRING.md`, `crime.cs`.

## SHARED PLUMBING

- Settings live in the install folder (`HTL-Settings.json`, `ROB-Settings.json`, `CRM-Settings.json`), are re-read on every run, and need no recompile to edit.
- Overlay previews take `?position=center`, `?position=right`, `?debug=1`, and `?demo=1`.
- Daily logs land in `C:\Streamer.bot\Chat Games\Logs\` as `HTL-`, `ROB-`, `CRM-log-YYYY-MM-DD.txt`.
- Recreating a Streamer.bot command changes its GUID. The C# constants are the routing; a silent command is usually a stale id.
- The game state is in memory. A Streamer.bot restart mid-game keeps the ante debited and pays nothing out.

## ALSO INSTALLED, NOT AUDITED

`C:\Streamer.bot\Chat Games\` also holds Battleship, Blackjack, Classic Chat Gamble, Hangman, RhymeTime, Slot Machine, Trivia, and StreamUP Games Pokémon. Overlays and state files exist; none were read for this page, so purpose and status stay OPEN.

## OPEN

- Which of these are attached to live commands right now, and which are installed but parked?
- Are the other eight installs still played, or dead weight?
- DreamGlass is the sanctioned look for overlays but sits outside the portal's locked palette. Confirm that split is intentional.
- Who owns `flavor.json` and `leaderboard.json` edits, and how often are they refreshed?
- Do the three share anything beyond the points var — cooldowns, strikes, a common leaderboard?

## UPDATE RULE

One block per game, with the real entry file, transport, currency, live/never-shipped status, and a source path. Names alone are not evidence of purpose.
