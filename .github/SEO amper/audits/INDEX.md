# AUDITS — index

Append-only. One row per applied change. `Outcome` is filled at the 7–28 day
read; "no data yet" is a valid entry, a fake number is not.

| Date | Video | Package | What changed | Applied | Evidence | Outcome |
|---|---|---|---|---|---|---|
| 2026-11-14 | `6puu22mg3FQ` | 13th Friday | Title 30 → 91; tags 33 → 37/446 (hand edit); desc 1,446; 15 hashtags; 6 chapters | yes | `13th Friday VOD - SEO LOCKED.txt` | Rank snapshot: #1 `tf2 vod`, #2 `tf2 horror reaction`, #3 `tf2 friday the 13th`; CTR no data yet |
| 2026-11-14 | `sW4CRhMHuSs` | Hallows | Title 36 → 86; desc 1,179; 15 hashtags; tags 35 / 485 | yes | `BACKLOG PROPOSAL - 2026-11-14.md` § APPLIED | 3.2% CTR pre-change (best in batch); post no data yet |
| 2026-11-14 | `toAYRDFkg7c` | Sick Silver | Title 39 → 87; desc 1,176; 15 hashtags; tags 36 / 499 | yes | same | no data yet |
| 2026-11-14 | `sUxGLH7raBI` | Delayed Fate | Title 32 → 82; desc 1,267; 15 hashtags; tags 36 / 496 | yes | same | 1.0% CTR pre-change; no data yet |
| 2026-11-14 | `9xqfVzKMtZE` | Phantasm | Title 45 → 87; desc 1,222; 15 hashtags; tags 36 / 499 | yes | same | 1.4% CTR pre-change; no data yet |
| 2026-11-14 | `12ggvP8wpeA` | Chill Killa | Title 75 → 86; desc 1,334; 15 hashtags; tags 34 / 493 | yes | same | 1.9% CTR pre-change; no data yet |
| 2026-11-14 | `fHIsJM358mQ` | VET | Title 65 → 66; desc 1,219; 15 hashtags; tags 35 / 482 | yes | same | 1.6% CTR pre-change; no data yet |
| 2026-11-17 | `IHLh_qV7vN0` | Blue Season | Title → 83; desc live 1,434; 15 hashtags; tags 36/440 | yes | `Blue Season VOD - SEO LOCKED.txt` + AMP review | no data yet; chapter label still differs |
| 2026-11-21 | `i-cLHOfiWmI` | Grand Theft | Title → 75 (proposal); desc 1,283; tags 35/437; hashtags 5 (Mode B) | **no** | `PROPOSAL - 2026-11-21 i-cLHOfiWmI - SEO LOCKED.txt` | pending approval |
| 2026-12-02 | live setup | 2026-12-02-live-setup | Title/desc/tags/hashtags/category/thumbnail brief proposed; no chapters (stream not run) | **no** | `proposals/2026-12-02-live-setup.md` | pending approval |
| 2026-12-03 | `93H-FnDq9Fs` | Smissmas Soon | Title 32 → 66 (matches line 1); desc 880 → 1,215 (hook + 5 supplied chapters); tags 36/446 unchanged; hashtags 15 unchanged | **no** | live public read + yt-dlp, 2026-12-03 | pending approval; <7 days, no verdict |

## Rules

- A row is added only after a `VERIFY` block exists, except proposal rows, which
  must say **no** in `Applied`.
- Never edit a past row to change a number. Add a later row.
- The `Evidence` column points at the file that proves the claim, not the file
  that proposed it.
- Outcome reads: +7 days (CTR/impr/AVD), +14 (traffic + decay), +28 (curve +
  learning). One line each.
| 2026-12-10 | `H_y7iSut2Cs` | Night of Smissmas | Title 43 → 73 A (+3 games); desc 1,060 → 1,447 (hook + real chapter labels); tags 23/265 → 34/426; hashtags 15 unchanged; chapters 5, placeholder out | **no** | live public read via yt-dlp + thumbnail frame, 2026-12-10 | pending approval; <1 day, no verdict |
| 2026-12-23 | live setup | 2026-12-23-live-setup-rustmas | Rustmas on Rust pre-show: title A 58; description 1,431; tags 34/429 raw; hashtags 5 Mode B; game Rust; Twitch title/category/drops enabled | **no** | live pages + caption status via YouTube player, Facepunch Rustmas 2026 devblog, Facepunch Twitch drops portal, 2026-12-23 | pending approval |
| 2026-12-28 | `RY12uTOYqtg` | 2026-12-28-RY12uTOYqtg | Where the Snow VOD amp: title 33 → 81 A; description with hook, 6 chapters, REDEEMER block, 15 hashtags; tags 38/436 → 34/430 | **no** | live player response + storyboard sheets, 2026-12-28 | pending approval |
