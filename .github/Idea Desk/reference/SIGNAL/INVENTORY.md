# Signal — Stack Inventory

Authoritative per SOUL.md. The file is truth; memory is a cache.
Markers: ✅ verified · ⚠️ unverified / needs re-verify · ❌ missing/broken · 🔄 changed since last check.
Seed built by Hermes 2026-11-19; **re-verified by Signal 2026-11-19 during the Full-Stack Show Audit** (see `AUDIT-2026-11-19/`).

## Core stack — verified 2026-11-19 (Signal, read-only)

| Tool | Role | Version | Last verified | Method | Status |
|---|---|---|---|---|---|
| Streamer.bot | Chat bot / actions / alerts hub | 1.0.7 | 2026-11-19 | exe FileVersion (Signal) | ✅ |
| OBS Studio | Scenes / encoder / broadcast | 32.2.2 | 2026-11-19 | exe FileVersion (Signal); latest stable 33.0.1 — migration proposed, held | ✅ |
| StreamLinkr-Desktop | AI co-host app | 5.0.1 | 2026-11-19 | exe FileVersion (Signal) | ✅ |
| streamlinkr-bot.exe | Co-host bot runtime | 22.22.2 | 2026-11-19 | exe FileVersion (Signal) | ✅ |
| TAWMAE extension | Loyalty economy engine | DLL 1.9.0 / handler v2.0.1 | 2026-11-19 | log prefixes + `TAWMAE HANDLER.txt` read (upgraded 2.0.0→2.0.1 on 11-13) | ✅ |
| Ollama | Local LLM server | client 0.40.16 | 2026-11-19 | `ollama --version` (seed); server NOT running at audit | ⚠️ server state off-air |
| Node.js | Runtime (overlays / tooling) | system v24.21.0; PATH hits Hermes' v26.12.1 first | 2026-11-19 | `node --version` + `where node` + direct exe check | ✅ resolved: `C:\Program Files\nodejs` = v24.21.0 (canonical system install); `Z:\HERMES\Hermes\tools\node-26.12.1-win32-x64` shadows it on PATH |
| Process Lasso | CPU priority / GPU scheduling rules | unverified | 2026-11-19 | installed at `C:\Program Files\Process Lasso` | ⚠️ version unverified |

## OBS plugins — verified 2026-11-19 (details: AUDIT-2026-11-19/OBS-REPORT.md §4)

shaderfilter 2.6.0 (🔄 2.6.1 available — crash driver, update proposed) · move-transition 3.2.1 (🔄 3.2.2) · obs-multi-rtmp 0.7.4.4 (🔄 0.7.4.5) · **input-overlay ❌ MISSING** (DS4 source dead; install 5.1.1 for OBS 32) · composite-blur 1.6.0 · retro-effects 1.1.0 · source-copy 0.3.0 ✓ · advanced-masks 1.6.0 · stroke-glow-shadow 1.5.3 · 3d-effect 0.1.4 · gradient-source 0.3.2 · scene-notes-dock 0.3.0 · spectralizer (archived upstream, final 1.3.4) · waveform ⚠️ · aitum-multistream config leftover (DLL gone).

## Supporting — audit-verified 2026-11-19 unless noted

| Item | Role | Notes | Status |
|---|---|---|---|
| `qwen-heretic:latest` | Production co-host model | Frozen tag, digest prefix `115919681e5a`. Never retag/rebuild. Needs `think:false` per call. Ollama off at audit — residency unverified | ⚠️ |
| `Z:\OllamaModels` | Model store | Machine-level `OLLAMA_MODELS`; stale user-level var can shadow it | ✅ exists |
| StreamLinkr preload | Auto-launches Ollama + preloads production tag | Verify via `/api/ps` when live | ⚠️ |
| StreamLinkr engagement | Second "egg" wallet + wheel/lotto/subathon/quiz | config.db + engagement.db read 11-19. Watchtime faucet OFF (YT 11-07, Twitch 11-10). Challenge wheel CHAOS WHEEL preset, 120 spins. Lotto dormant, subathon idle. `!switchgame` drains this wallet — decision pending | ✅ read / 🔄 wallet decision open |
| TTS chain | Voice redeems / karaoke | Voice **SuperClonica** (log-verified, 284 fires). `tts_server.py` not running at audit; TTS Karaoke used 18× in window. Engine details still open | ⚠️ partial |
| Alerts | Follow/sub/raid visuals | TAWMAE better-alerts (tawmae.xyz) + SSN multi-alerts + StreamElements overlays — all present as OBS browser sources | ✅ sources verified |
| `stream-launcher.ps1` (StreamLauncher) | Mode switching / warmup | `stream-night.ps1` retired | ⚠️ not exercised this audit |
| SB WebSocket :8080 / HTTP :7474 | Overlay bus / betterSongRequest | settings.json verified 11-19: WS 8080 auth off (password set but not enforced — value withheld), HTTP 7474 maps `betterSongRequest` → Documents\better-song-request-streamerbot-1.4.0 | ✅ |
| Retro overlays | Show look | Documents\OBS OVERLAYS: grid/rain/woods/glitch-logo/starting-soon/retro-brb — all files present | ✅ |
| DREAMGLASS overlays | OBS browser sources | Handoff doc 11-11 exists; not individually re-verified this audit | ⚠️ |
| BETTHAT | On-stream betting | **Deployed v2 2026-11-18** (zero-sum, 5% tax, no mint). Overlay path verified in live scene. Not yet debuted on stream | ✅ |
| Chat Games | Blackjack/Hangman/Trivia/Slots/Crime/Rob/HTL/RhymeTime/Battleship/GtT/Pokemon/Arena | Configs read 11-19; **Blackjack OBS source path ❌ broken** (old 1.0.4 Desktop path); others verified present | 🔄 |
| Redeem site | Public command menu | djbruhmane.github.io; local == live (sha256 match). **~30 cards drift from live config** — see Economy Report §6 | 🔄 |

## Hardware — verified 2026-11-19 (Signal)

| Item | Value | Status |
|---|---|---|
| CPU | 13th Gen Intel Core i9-13900K (OBS crash header) | ✅ |
| GPU | RTX 3060 Ti, 8192 MiB, driver 621.24; idle at audit 1271 MiB used / 62.5°C | ✅ |
| RAM | 32,496 MB (OBS logs); 12.9–17.6 GB free at OBS start across the week | ✅ |
| OS | Windows 10 19045 rev 6466 (OBS crash header) | ✅ |
| C: | **24.2 GB free** / 254.8 GB (was 22.4 at seed) | ✅ tight — check before installs |
| D: | 149 GB free / 1 TB (games; redeem sound files live here — paths verified) | ✅ |
| G: | **59 GB free** / 2 TB; G:\OBS RECORDING holds 425.5 GB / 178 files, last recording 2026-09-08 | ✅ |
| Z: | 1480 GB free / 4 TB (SAM) | ✅ |
| Network | Wi-Fi 6 (Intel AX200) — both streams ride it; 0.1% lag last show | ✅ measured |
| Capture | No capture card (aja/decklink modules fail = no hardware). DS via DeSmuME, phone via BlueStacks window captures | ✅ inferred from logs/sources |

## Settled — do not re-ask

- Discord (2026-11-19): the suggestions channel exists. Drew pastes items to Signal manually, always. Signal never connects to, reads, or posts to Discord. No gateway, no tokens, no integration work — Drew installs and updates the SOUL by hand (Bot Mode paste).
- Audio routing (2026-11-19, from OBS loaded-scene filters): MIC + = WASAPI input → NVIDIA Audio Effects → 13 VST stages (FabFilter/Gullfoss/True Iron/RIDER/PSP/Volcano/limiter). TUNES = WASAPI **process** output capture → mastering chain + ducking. Game captures carry their own audio VST chains + 4 chaos shaders (dragon/rainbow/spooky/matrix). Remaining questions: what `DESKSTOP SAFE+` was meant to capture (fails every session), and the physical mic/interface model.

## Gaps — interview Drew, one question at a time

1. ~~Audio routing~~ — mostly answered above; remaining: DESKSTOP SAFE+ purpose, mic/interface hardware model.
2. TTS engine details: confirm `tts_server.py` engine/voice config behind SuperClonica.
3. ~~Alerts~~ — answered (TAWMAE better-alerts + SSN + SE). Remaining: which alert sounds Drew actually wants firing.
4. ~~Capture hardware~~ — answered: none; emulators only. Confirm no console plans.
5. ~~Canonical Node~~ — resolved (see core stack).
6. **Wallet decision:** `!switchgame` (and Egg games) charge StreamLinkr eggs whose faucet is off. Rewire to TAWMAE, re-enable SL faucet, or bridge? (Economy Report P1-2.)
7. Egg runtime commands not in config.db (`!rank`, `!menu`, `!command`) — need a live observation.
8. Anything in the stack not listed here (music bot beyond betterSongRequest + StreamLinkr song queue, multistream tools beyond obs-multi-rtmp).

## Audit trail

- `AUDIT-2026-11-19/ECONOMY-REPORT.md` — point economy deep dive (prices, cooldowns, payouts, states, site diff, balances, ranked fixes).
- `AUDIT-2026-11-19/OBS-REPORT.md` — OBS deep dive (config, plugins, logs, crashes, ranked updates with disk cost).
- `AUDIT-2026-11-19/SHOW-FORMAT-AND-BUILD-IDEAS.md` — format levers + build proposals.
- Working data (JSON extracts, log mining results) in the same folder. All audit activity was read-only; no live config, action, or scene was modified.