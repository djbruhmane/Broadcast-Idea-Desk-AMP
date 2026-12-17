# BETTHAT

**STATUS: two different games. One is live. One never shipped.** Do not merge them.

## TWO GAMES — DO NOT MIX

| | BETTHAT (live) | BETTHAT AMP (never deployed) |
|---|---|---|
| Folder | `C:\Streamer.bot\BETTHAT\` · mirror `Z:\HERMES\PROJECTS\BETTHAT\` | `Z:\HERMES\PROJECTS\BETTHAT AMP\` — the AMP folder in this tree |
| Model | Free-form proposition, `Yes\|No` or any sides | Yes/No market only |
| Transport | Streamer.bot WS `ws://127.0.0.1:8080`, auth off, one socket, `DoAction` to one action id | Handler writes `betthat_state.js`; overlay and dock poll it every 1.5 s. No socket. |
| Commands | `!bet`, `!bet new`, `!bet resolve`, `!bet cancel`, `!bet help` | `!bet`, `!market` (open / lock / resolve / cancel). There is no `!market` on the live game. |
| Interfaces | Overlay + operator dock | `Overlay/betthat_overlay.html` + `Overlay/betthat_dock.html`, both on the same state file |
| State | `bet_state` v2, migrates v1; history to `history/rounds.jsonl` | `betthat_market` persisted global; per-user `points` var |
| Palette | Locked SlEEp hexes only | Locked SlEEp hexes only (declared in its dock), overlay file still uses off-palette rgba — see OPEN |
| Shipped? | **Yes.** v2 rules approved 2026-11-18 | **No.** Never deployed. Editing it changes nothing on stream. |

Source for the live game's ground truth: `betthat-live-ops` skill and `Z:\HERMES\PROJECTS\BETTHAT\README.md`. Source for AMP: `Z:\HERMES\PROJECTS\BETTHAT AMP\SETUP.md` and the overlay/dock files.

## LIVE GAME — HARD FACTS

- Live action: group `BET THAT`, name `MAIN`, id `c0159bee-faa3-4f5e-8842-afaf5c50fbaa`. One Execute C# sub-action `BET CODE`, id `4faac9d3-9391-4131-a326-460817f553b3`, type 99999. Its `byteCode` is base64 C# source.
- **Never recreate the action or the five commands.** New GUIDs break routing.
- OBS scene `OBS2023v1` (active) browser source: `file:///C:/Streamer.bot/BETTHAT/overlay/index.html`.
- Dock: `file:///C:/Streamer.bot/BETTHAT/dock/index.html`. Writes through `DoAction` to the same action id. No second socket.
- Config globals: `bet_min_bet` 10, `bet_max_bet` 0, `bet_tax_rate` 5 (percent), `bet_points_var` `points`.

## LIVE GAME — v2 RULES (approved 2026-11-18)

- 5% tax from global `bet_tax_rate`; no minting; residue by largest remainder.
- One-sided winner gets gross stake back. Tie (`!bet resolve tie`) and empty winner refund all.
- Overlay sends `sync` on connect to repaint mid-round. Chat commands stay authoritative alongside dock controls.
- `bet_state` v2 migrates v1 in place; history appends to `C:\Streamer.bot\BETTHAT\history\rounds.jsonl`.

## WORTH PORTING — LIVE → AMP (PROPOSALS, NOT DONE)

These are candidates identified from file comparison. None are applied. Each stays OPEN until Drew picks it.

1. **Largest-remainder residue** — live v2 assigns rounding residue deterministically; AMP's setup notes say winners split proportionally but don't specify residue handling.
2. **Tie + empty-winner refund** — live v2 handles both explicitly; AMP's resolve flow lists `yes` / `no` / `cancel` only.
3. **Overlay re-sync on connect** — live repaints mid-round from live state; AMP polls a static state file, so a mid-round refresh relies entirely on that file being current.
4. **One socket, one action** — live eliminated the second data path. AMP has two pollers on one file; it works, but it's a different failure mode.
5. **Append-only history** — live logs every round to `history/rounds.jsonl`; AMP has no equivalent in its file list.
6. **Off-palette overlay** — AMP's `betthat_overlay.html` declares rgba/white/yes-green/no-red variables at the top, while its dock declares the locked SlEEp hexes. Port the dock's palette block to the overlay if the AMP variant ever ships.

## OPEN

- Is AMP meant to be a prototype, a fallback, or abandoned? No file says which.
- Which of the six port candidates above actually matter, if any?
- Port direction could also run AMP → live (file-poll as a simpler failure mode). Undecided.

## DEPLOY DISCIPLINE (live only)

Archive the live tree and `C:\Streamer.bot\data\actions.json` with timestamps first. Edit live files first, mirror to Z: after. Patch only the one sub-action's `byteCode` by byte-level string replacement in `actions.json` (BOM preserved); verify decoded source equals the `.cs` and no other JSON field changed. Refresh the OBS browser source after deployment — toggling visibility reloads it.

## VERIFICATION NOTES

- Legacy `Framework64\v4.0.30319\csc.exe` rejects C# 6 syntax. Use Roslyn from the SDK with Framework refs.
- Compile with a stub `CPH` class and a public `args` field in a scratch copy; Streamer.bot supplies both at runtime.
- Test harness writes into the real history file — delete `history/rounds.jsonl` afterward.
- `browser_exec` forces reduced motion; set `Emulation.setEmulatedMedia` to no-preference before testing celebration animations.
