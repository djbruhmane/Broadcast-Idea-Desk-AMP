# Bogcast Overlay Overhaul Pack

A portable collection of the combined Bogcast broadcast overlays. Every HTML file is self-contained: no companion assets, no libraries, nothing to install. Copy the one you want, point an OBS Browser Source at it, and toggle it with your existing hotkey.

## Files

- `bog-stack.html` — the original stacked build. Kept as the baseline rollback.
- `bog-stack-v2.html` — palette-refined all-in-one stack (Olive, Sage and Void from PALETTE.md v2.1), with `?haze`, `?logoSize` and `?face`.
- `bog-stack-v3.html` — Signal Glass V3: glass instrument detailing, cool-cyan horizon accents, frame pacing fixed. The circular surround around the portrait has been removed.
- `bog-stack-ascii.html` — Deadwater ASCII: the landscape, treeline and perspective floor rebuilt as character art, with amber and cool-blue accents.
- `bog-stack-polissia.html` — Полісся (Polissia): the original TRON-style vector landscape and motion restored, Ukrainian alphabet rain, and small counted-thread embroidery patterns along the lower banks.

## OBS

Add the chosen file as a Browser Source at 1920 × 1080, and use the source visibility hotkey to toggle it. Suggested URLs:

```text
bog-stack-polissia.html?speed=0.7
bog-stack-ascii.html?speed=0.7
bog-stack-v3.html?speed=0.7
bog-stack-v2.html?speed=0.7
```

All files keep their URL parameter support. Useful shared parameters:

- `?speed=N` — dilate all time (0.05–4)
- `?fps=N` — frame cap, default 30; `?fps=0` uncaps
- `?diag=1` — corner readout of rate / cap / draw cost
- `?transparent` — clear the page behind the canvas so gameplay shows through
- `?scan=1` / `?fx` — CRT scanlines, with or without the vignette
- `?glow=0` — drop the bloom passes
- `?rs=N` — render resolution scale, `?dpr=N` — device pixel ratio
- `?logoSize=N` — one dial for both logo layers (wall at N, face at ~0.91 × N)
- `?face=0..1` — how much of the portrait's dark fill to keep (0 = fully hollow)
- `?grid=0`, `?woods=0`, `?rain=0`, `?stinger=0` — drop individual layers

Polissia adds `?theme=amber|blue`, `?alphabet=ascii` (Latin instead of Cyrillic glyphs) and `?density`.

Refresh the browser source cache after replacing a file.

## Provenance

Copied from the Bogcast V3 working project. These are standalone HTML snapshots for convenient transfer and archival; no build step or external resources are required, and every layer needed to rebuild or restyle any of them is inlined in the file.
