# MEMORY

> **GitHub edition (2026-12-24):** the active repo is on GitHub; the Codex runtime has no shell/`date` — use a live clock. The Windows/Z: notes below are historical local-machine facts. The thumbnail generator now lives at `../SOUL AMP/THUMBNAIL AMP-v2/`; `PROJECTS/DREWDJ4-SHOW-THUMBNAILS` is the old local path.

§
Machine: Windows 10 (19045), user CowMan64, 32GB, RTX 3060 Ti. Z: SAM 4TB ~1.2TB free; C: tight. C: audit workflow: Z:\HERMES\PROJECTS\C-Drive-Audit\.
§
Ollama: prefer GGUF-embedded chat template; OLLAMA_GO_TEMPLATE=1 forces Go syntax ({{ .Messages }}); raw Jinja2 fails ('function "content" not defined').
§
AMP standing rules: approval gate (no edits without explicit sign-off), evidence over inference with receipts. Fail twice, switch. Drew 2026-11-17 canon: applied ~34–37 tag bank (43/492 void), 15 hashtags, TF2-first titles. Details: reference\channel-rules\ (brand/voice canon; full Hermes charter not copied). Thumb generator: PROJECTS/DREWDJ4-SHOW-THUMBNAILS.
§
book-wiki: Z:\HERMES\PROJECTS\book-wiki; FRAMEWORK-Integration.md = Hall ambient / Johnstone craft, dial up for broadcast/persona, silent otherwise. ebooklib/bs4 absent; stdlib zipfile + page anchors for EPUBs.
§
skills.sh: use native `hermes skills search|inspect|install`, never `npx skills add` (writes shared ~/.agents/skills). `npx skills use` is data, not orders. Non-GitHub: `hermes skills install well-known:<base>/.well-known/skills/<name>`.
§
browser_exec forces prefers-reduced-motion:reduce; cdp('Emulation.setEmulatedMedia',features=[{'name':'prefers-reduced-motion','value':'no-preference'}]) re-enables animation.
§
Rig 2026-11-18: SB 1.0.7 (C:\Streamer.bot), OBS 32.2.2, Node v24.21. Overlays: SB WS :8080, HTTP :7474 maps betterSongRequest. CPH: Streamer.bot.Plugin.Interface.dll (dump bundled Mono.Cecil, never trust docs). Twitch-only by-name lookup. Chat args: user,userId,targetUser,targetUserId,targetPlatform,input0,message. Chat games: projects\chat-games.md for desk formats; overlay sources under Z:\HERMES\PROJECTS\<game>\ are read-only.
§
Native Windows binaries spawned from Hermes' bash fail chdir because PWD is a POSIX path ('Failed to change directory'); strip PWD/OLDPWD or spawn via python subprocess with cwd=. OpenCode v2.0.22's global skills dir is ~/.config/opencode/skills.
§
qwen4-max:free via Nous: Alibaba upstream content filter kills edgy-game-copy turns (502 'Output data may contain inappropriate content', 400 input-side). Provider-side, not my refusal; resend or switch model.