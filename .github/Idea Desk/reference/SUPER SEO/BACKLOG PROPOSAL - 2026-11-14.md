# BACKLOG PASS — 6 VODs, metadata rebuild
**Audit date:** 2026-11-14 · **Status: PROPOSAL ONLY — nothing applied.**
**Gold standard:** `6puu22mg3FQ` (13th Friday). Not touched in this pass.

---

## 1. Read this first — the real bottleneck

I pulled YouTube Studio for all six. Here is what the channel actually looks like:

| # | VOD | Views | Impressions | **CTR** | AVD | % viewed | Peak CC |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | VET Fortress 2 (Nov 12) | 322 | 3.5K | **1.6%** | 16:41 | 16% | 10 |
| 2 | Chill Killa (Nov 10) | 333 | 3.0K | **1.9%** | 27:49 | 14% | 13 |
| 3 | Phantasm (Nov 7) | 340 | 4.5K | **1.4%** | 18:06 | 9% | 7 |
| 4 | Delayed Fate (Nov 5) | 427 | 5.0K | **1.0%** | 24:47 | 13% | 13 |
| 5 | Sick Silver Tongued (Nov 3) | 433 | 4.2K | **1.2%** | 16:34 | 10% | 9 |
| 6 | Hallows of Sorrow (Nov 1) | 331 | 1.7K | **3.2%** | 17:51 | 5% | 8 |

Channel, last 28 days: **55.9K impressions → 1.6% CTR → 4.4K views.**

That is the whole story. Metadata does two jobs: it wins impressions (search/suggested) and it wins the click (title + thumbnail). Right now the channel gets **a few thousand impressions per VOD and converts about 1 in 60 of them.** A perfect title on a 1.6% CTR still loses 98 clicks out of 100.

**Honest framing:** this pass will fix the *impression* side — game names, search terms, structure — and it will sharpen the title half of the click. It will not fix a 1.6% CTR on its own. That is a thumbnail problem, and it's the single highest-leverage thing left on this channel. Flagging it once; I'm not going to keep repeating it.

One more useful number: **Hallows has the best CTR in the set at 3.2%** — double everything else — on the *fewest* impressions. That video was already doing something right on the click.

---

## 2. What each night actually played (verified)

I pulled the auto-transcripts and cross-checked against the chapters and the locked packages. Some of the current descriptions are wrong — they were copy-pasted between nights.

| VOD | Actually played | Note |
|---|---|---|
| VET | TF2 → Cheese Rolling → Silver Pines | ✅ description correct |
| Chill Killa | TF2 / TF2 Classic → Cheese Rolling → **Don't Join Team RED Pt 9 Act 2** → Silver Pines | ✅ correct, but had zero usable chapters |
| Phantasm | Scream Fortress 2026 finale → TF2 Classic → Silver Pines | ✅ correct |
| Delayed Fate | Scream Fortress + TF2 Classic → Godzilla DAMM Remastered → Silver Pines | ✅ correct. Auto-chapters were wrong about the Godzilla time; locked package was right |
| Sick Silver Tongued | TF2 → TF2 Classic → Media Requests → Silver Pines | ✅ correct |
| Hallows | Scream Fortress XVIII → Pilgrim → Project Reclaimer w/ Hath | ✅ correct |

Two tag-set problems found along the way:
- The four newest VODs (Nov 5–12) all carry **the same 33-tag set**, which dropped `scream fortress` even though three of them actually contained Scream Fortress content.
- The two oldest still carry 38–39 tags of the older bank.

---

## 3. The house pattern I used

```
TF2 <theme> Fortress 2 (SlEEp): <games / hook>
```

- `TF2` literal token in position 1 — that's the search term people type.
- Theme keeps the show's flavour name (`Hallows of Sorrow`, `Chill Killa`, `Sick Silver Tongued`).
- `Fortress 2` trademark retained.
- `(SlEEp)` before the colon, so the brand lands inside the first 60.
- Everything after the colon is the game list — this is what mobile truncates, so nothing essential lives there.

Trade-off you should know: this pushes the brand from position 1 to position ~25. The 13th Friday video did the same and it's now ranking #2 for `tf2 horror reaction` and #12 on the exact DJTR phrase. That's the evidence I'm working from.

---

## 4. VOD 1 — VET · `fHIsJM358mQ` · 6:25:15 · Nov 12
**Now:** 322 views · 3.5K impressions · 1.6% CTR · 16:41 AVD

**Current title:** `VET Fortress 2 (SlEEp): TF2, Cheese Rolling & Silver Pines` — 65 chars. A stranger has no idea what "VET" means.

**Proposed title (66):**
```
TF2 Veterans Day Fortress 2 (SlEEp): Cheese Rolling & Silver Pines
```
First 60: `TF2 Veterans Day Fortress 2 (SlEEp): Cheese Rolling & Silver`

**Alternates:**
- `TF2 VET Fortress 2 (SlEEp): Cheese Rolling & Silver Pines` — keeps the in-joke, 61 chars
- `TF2 Veterans Day Fortress 2 (SlEEp): 6 Hours of Cheese Rolling` — 62

**Description (1,219 chars):**
```
TF2 Veterans Day Fortress 2 (SlEEp): Cheese Rolling & Silver Pines

Veterans Day night on the Sleep Night Show. TF2 ran clean, Cheese Rolling turned into a physics crime scene, and Silver Pines closed the night in the woods with one WiFi router fighting for its life. This stream never happened.

00:00 TUNE
00:05:55 Technical Difficulties
00:50:27 TF2
02:49:31 Cheese Rolling
04:15:00 Silver Pines

GOD BLESS
SUB: https://www.youtube.com/channel/UCOO1k_PDmTEQT6TGnuIFuDA?sub_confirmation=1
TIP: https://streamelements.com/drewdj45/tip
CHECK OUT MY TWITCH: https://www.twitch.tv/drewdj4

AYO YO YO! We got a Point System set up in chat for anyone to have fun with and interact with the stream. You gain a point every minute you watch as long as you are subbed, liked, and are engaging with the stream!!!
**Need the full list in chat?** Type !Command or !C anytime.

https://djbruhmane.github.io/

**TL;DR:** Watch, chat, earn points, spend 'em on chaos, show control. Have fun with it, that's what we're here for. 🎉

#drewdj4 #sleepnightshow #trollshow #comedyshow #funnygaming #gamingmemes #videorequests #musicrequests #songrequests #varietystreamer #internetculture #latenightgaming #TF2 #CheeseRolling #SilverPines
```

**Tags — 42 / 477 chars** (drop `scream fortress`, `tf2 halloween`; add `cheese rolling`):
```
drewdj4,dj4,sleep night show,tf2,team fortress 2,tf2 funny moments,silver pines,metroidvania,survival horror,indie horror,horror games,scary games,funny gaming,funny moments,comedy,troll show,rant show,talk show,late night talk show,variety streamer,livestream,late night gaming,song requests,music requests,video requests,old head internet,internet culture,memes,dank memes,slavic gamer,sfm,lets play,stalker,cgm,oni,yomi,God,Loves,OG,tf2 classified,tf2 classic,cheese rolling
```

**Why the markers:** "Redeek hub" typo is gone (whole link block replaced). `This stream never happened` earns its place here — the WiFi genuinely died on camera.

---

## 5. VOD 2 — Chill Killa · `12ggvP8wpeA` · 7:58:02 · Nov 10
**Now:** 333 views · 3.0K impressions · 1.9% CTR · 27:49 AVD

**Current title:** `Chill Killa Fortress 2: Don't Join Team RED Part 9 & Silver Pines (SlEEp)` — 75. Actually decent already; just missing the TF2 token up front.

**Proposed title (86):**
```
TF2 Chill Killa Fortress 2 (SlEEp): Don't Join Team RED Part 9 Reaction & Silver Pines
```
First 60: `TF2 Chill Killa Fortress 2 (SlEEp): Don't Join Team RED Part`

**Alternates:**
- `TF2 Don't Join Team RED Part 9 Reaction Fortress 2 (SlEEp): Silver Pines` — 76, keyword in first 20
- `TF2 Chill Killa Fortress 2 (SlEEp): Don't Join Team RED 9 & Silver Pines` — 77

**Description (1,334 chars):**
```
TF2 Chill Killa Fortress 2 (SlEEp): Don't Join Team RED Part 9 Reaction & Silver Pines

TF2 Classic brings the Chill Killa chaos, then the 2-hour watch-along of Don't Join Team RED Part 9: DOWNFALL (Act Two) — the TF2 SFM horror act the whole timeline is on. Cheese Rolling does its thing and Silver Pines closes the night in the woods.

00:00 TUNE
00:12:40 TF2 & TF2 Classic (Chill Killa Fortress 2)
02:10:46 Cheese Rolling
03:13:14 REACTION: Don't Join Team RED Part 9 (DOWNFALL Act Two)
05:17:00 Silver Pines

GOD BLESS
SUB: https://www.youtube.com/channel/UCOO1k_PDmTEQT6TGnuIFuDA?sub_confirmation=1
TIP: https://streamelements.com/drewdj45/tip
CHECK OUT MY TWITCH: https://www.twitch.tv/drewdj4

AYO YO YO! We got a Point System set up in chat for anyone to have fun with and interact with the stream. You gain a point every minute you watch as long as you are subbed, liked, and are engaging with the stream!!!
**Need the full list in chat?** Type !Command or !C anytime.

https://djbruhmane.github.io/

**TL;DR:** Watch, chat, earn points, spend 'em on chaos, show control. Have fun with it, that's what we're here for. 🎉

#drewdj4 #sleepnightshow #trollshow #comedyshow #funnygaming #gamingmemes #videorequests #musicrequests #songrequests #varietystreamer #internetculture #latenightgaming #TF2 #DontJoinTeamRed #SilverPines
```

**Tags — 42 / 493 chars** (drop `tf2 halloween`, `rant show`, `lets play`; add `don't join team red`, `cheese rolling`):
```
drewdj4,dj4,sleep night show,tf2,team fortress 2,scream fortress,tf2 funny moments,silver pines,metroidvania,survival horror,indie horror,horror games,scary games,funny gaming,funny moments,comedy,troll show,talk show,late night talk show,variety streamer,livestream,late night gaming,song requests,music requests,video requests,old head internet,internet culture,memes,dank memes,slavic gamer,sfm,stalker,cgm,oni,yomi,God,Loves,OG,tf2 classified,tf2 classic,don't join team red,cheese rolling
```

---

## 6. VOD 3 — Phantasm · `9xqfVzKMtZE` · 7:38:02 · Nov 7
**Now:** 340 views · 4.5K impressions · 1.4% CTR · 18:06 AVD

**Current title:** `Phantasm of Sacred Scream Fortress 2 (SlEEp)` — 45. Punny, but no TF2 token and no game list.

**Proposed title (87):**
```
TF2 Sacred Scream Fortress 2 (SlEEp): 2026 Halloween Finale, TF2 Classic & Silver Pines
```
First 60: `TF2 Sacred Scream Fortress 2 (SlEEp): 2026 Halloween Finale,`

**Alternates:**
- `TF2 Scream Fortress 2026 Finale Fortress 2 (SlEEp): TF2 Classic & Silver Pines` — 81
- `TF2 Phantasm of Sacred Scream Fortress 2 (SlEEp): 2026 Halloween Finale` — 76

**Description (1,222 chars):**
```
TF2 Sacred Scream Fortress 2 (SlEEp): 2026 Halloween Finale, TF2 Classic & Silver Pines

Scream Fortress 2026 signs off with one last Halloween run, TF2 Classic brings the custom weapons, and Silver Pines closes the night in the woods. Low-energy night, high-energy games — we ran the full card.

00:00 TUNE
00:06:20 Scream Fortress 2026 Finale
01:26:00 TF2 Classic (Classified)
03:41:23 Silver Pines

GOD BLESS
SUB: https://www.youtube.com/channel/UCOO1k_PDmTEQT6TGnuIFuDA?sub_confirmation=1
TIP: https://streamelements.com/drewdj45/tip
CHECK OUT MY TWITCH: https://www.twitch.tv/drewdj4

AYO YO YO! We got a Point System set up in chat for anyone to have fun with and interact with the stream. You gain a point every minute you watch as long as you are subbed, liked, and are engaging with the stream!!!
**Need the full list in chat?** Type !Command or !C anytime.

https://djbruhmane.github.io/

**TL;DR:** Watch, chat, earn points, spend 'em on chaos, show control. Have fun with it, that's what we're here for. 🎉

#drewdj4 #sleepnightshow #trollshow #comedyshow #funnygaming #gamingmemes #videorequests #musicrequests #songrequests #varietystreamer #internetculture #latenightgaming #TF2 #ScreamFortress #SilverPines
```

**Tags — 43 / 492 chars (locked bank, unchanged):**
```
drewdj4,dj4,sleep night show,tf2,team fortress 2,scream fortress,tf2 halloween,tf2 funny moments,silver pines,metroidvania,survival horror,indie horror,horror games,scary games,funny gaming,funny moments,comedy,troll show,rant show,talk show,late night talk show,variety streamer,livestream,late night gaming,song requests,music requests,video requests,old head internet,internet culture,memes,dank memes,slavic gamer,sfm,lets play,stalker,cgm,oni,yomi,God,Loves,OG,tf2 classified,tf2 classic
```

**Note:** current description says "Scream Fortress 2026 **off** with one last Halloween run" — missing the word "signs". Fixed.

---

## 7. VOD 4 — Delayed Fate · `sUxGLH7raBI` · 7:15:00 · Nov 5
**Now:** 427 views · 5.0K impressions · **1.0% CTR (worst in the set)** · 24:47 AVD

**Current title:** `Delayed Fate Fortress 2 (SlEEp)` — 32. No TF2 token, no games, no hook. Four games in this VOD and the title names zero.

**Proposed title (82):**
```
TF2 Godzilla Melee Fortress 2 (SlEEp): Scream Fortress, TF2 Classic & Silver Pines
```
First 60: `TF2 Godzilla Melee Fortress 2 (SlEEp): Scream Fortress, TF2 `

**Alternates:**
- `TF2 Delayed Fate Fortress 2 (SlEEp): Godzilla Melee, TF2 Classic & Silver Pines` — 82, keeps the night's name
- `TF2 Godzilla Destroy All Monsters Fortress 2 (SlEEp): Four Games, One Night` — 78

**Description (1,267 chars):**
```
TF2 Godzilla Melee Fortress 2 (SlEEp): Scream Fortress, TF2 Classic & Silver Pines

Four games, one night, zero brakes. Scream Fortress 2026 opens the booth, TF2 Classic runs the customs, Godzilla: Destroy All Monsters Melee Remastered tears the roof off, and Silver Pines closes the night in the woods. HEATED.

00:00 TUNE
00:05:20 Scream Fortress 2026 + TF2 Classic
03:42:08 Godzilla: Destroy All Monsters Melee Remastered
05:18:28 Silver Pines

GOD BLESS
SUB: https://www.youtube.com/channel/UCOO1k_PDmTEQT6TGnuIFuDA?sub_confirmation=1
TIP: https://streamelements.com/drewdj45/tip
CHECK OUT MY TWITCH: https://www.twitch.tv/drewdj4

AYO YO YO! We got a Point System set up in chat for anyone to have fun with and interact with the stream. You gain a point every minute you watch as long as you are subbed, liked, and are engaging with the stream!!!
**Need the full list in chat?** Type !Command or !C anytime.

https://djbruhmane.github.io/

**TL;DR:** Watch, chat, earn points, spend 'em on chaos, show control. Have fun with it, that's what we're here for. 🎉

#drewdj4 #sleepnightshow #trollshow #comedyshow #funnygaming #gamingmemes #videorequests #musicrequests #songrequests #varietystreamer #internetculture #latenightgaming #TF2 #GodzillaMelee #SilverPines
```

**Tags — 43 / 491 chars** (drop `rant show`; add `godzilla`):
```
drewdj4,dj4,sleep night show,tf2,team fortress 2,scream fortress,tf2 halloween,tf2 funny moments,silver pines,metroidvania,survival horror,indie horror,horror games,scary games,funny gaming,funny moments,comedy,troll show,talk show,late night talk show,variety streamer,livestream,late night gaming,song requests,music requests,video requests,old head internet,internet culture,memes,dank memes,slavic gamer,sfm,lets play,stalker,cgm,oni,yomi,God,Loves,OG,tf2 classified,tf2 classic,godzilla
```

**Note:** Godzilla is the highest-volume search term in this entire backlog, and it is currently absent from both the title and the tags. That's the cheapest win in the batch.

---

## 8. VOD 5 — Sick Silver Tongued · `toAYRDFkg7c` · 8:01:45 · Nov 3
**Now:** 433 views · 4.2K impressions · 1.2% CTR · 16:34 AVD

**Current title:** `Sick Silver Tongued Fortress 2 (SlEEp)` — 39.

**Proposed title (87):**
```
TF2 Sick Silver Tongued Fortress 2 (SlEEp): Scream Fortress, TF2 Classic & Silver Pines
```
First 60: `TF2 Sick Silver Tongued Fortress 2 (SlEEp): Scream Fortress,`

**Alternates:**
- `TF2 Sick Silver Fortress 2 (SlEEp): Scream Fortress, TF2 Classic & Media Requests` — 82
- `TF2 Silver Tongued Fortress 2 (SlEEp): Scream Fortress 2026 & Silver Pines` — 74

**Description (1,176 chars):**
```
TF2 Sick Silver Tongued Fortress 2 (SlEEp): Scream Fortress, TF2 Classic & Silver Pines

Scream Fortress is still live, TF2 Classified is in the mix, the media requests get out of hand, and Silver Pines takes us into the woods. Three games, one booth, no brakes.

00:00 TUNE
00:36:54 TF2
02:34:38 TF2 Classic
03:08:55 Media Requests
05:12:15 Silver Pines

GOD BLESS
SUB: https://www.youtube.com/channel/UCOO1k_PDmTEQT6TGnuIFuDA?sub_confirmation=1
TIP: https://streamelements.com/drewdj45/tip
CHECK OUT MY TWITCH: https://www.twitch.tv/drewdj4

AYO YO YO! We got a Point System set up in chat for anyone to have fun with and interact with the stream. You gain a point every minute you watch as long as you are subbed, liked, and are engaging with the stream!!!
**Need the full list in chat?** Type !Command or !C anytime.

https://djbruhmane.github.io/

**TL;DR:** Watch, chat, earn points, spend 'em on chaos, show control. Have fun with it, that's what we're here for. 🎉

#drewdj4 #sleepnightshow #trollshow #comedyshow #funnygaming #gamingmemes #videorequests #musicrequests #songrequests #varietystreamer #internetculture #latenightgaming #TF2 #ScreamFortress #SilverPines
```

**Tags — 43 / 492 chars (locked bank, unchanged):**
```
drewdj4,dj4,sleep night show,tf2,team fortress 2,scream fortress,tf2 halloween,tf2 funny moments,silver pines,metroidvania,survival horror,indie horror,horror games,scary games,funny gaming,funny moments,comedy,troll show,rant show,talk show,late night talk show,variety streamer,livestream,late night gaming,song requests,music requests,video requests,old head internet,internet culture,memes,dank memes,slavic gamer,sfm,lets play,stalker,cgm,oni,yomi,God,Loves,OG,tf2 classified,tf2 classic
```

---

## 9. VOD 6 — Hallows of Sorrow · `sW4CRhMHuSs` · 8:02:31 · Nov 1
**Now:** 331 views · 1.7K impressions · **3.2% CTR (best in the set)** · 17:51 AVD

Best click-rate on the channel. Its chapters are already clean and hand-made — this one only needs the title token and the padding fix.

**Current title:** `Hallows of Sorrow Fortress 2 (SlEEp)` — 36.

**Proposed title (86):**
```
TF2 Hallows of Sorrow Fortress 2 (SlEEp): Scream Fortress, Pilgrim & Project Reclaimer
```
First 60: `TF2 Hallows of Sorrow Fortress 2 (SlEEp): Scream Fortress, P`

**Alternates:**
- `TF2 Hallows of Sorrow Fortress 2 (SlEEp): Scream Fortress, Pilgrim & Reclaimer w/ Hath` — 89
- `TF2 Scream Fortress Final Fortress 2 (SlEEp): Pilgrim & Project Reclaimer w/ Hath` — 83

**Description (1,179 chars):**
```
TF2 Hallows of Sorrow Fortress 2 (SlEEp): Scream Fortress, Pilgrim & Project Reclaimer

Scream Fortress 2026 opens the night, Pilgrim makes the pilgrimage, and Project Reclaimer brings 128-player Halo 3 chaos with Hath. Three games, one booth, no brakes.

00:00 TUNE
00:09:26 Scream Fortress 2026
01:25:42 Pilgrim's Pilgrimage
06:14:21 Project Reclaimer w/ Hath

GOD BLESS
SUB: https://www.youtube.com/channel/UCOO1k_PDmTEQT6TGnuIFuDA?sub_confirmation=1
TIP: https://streamelements.com/drewdj45/tip
CHECK OUT MY TWITCH: https://www.twitch.tv/drewdj4

AYO YO YO! We got a Point System set up in chat for anyone to have fun with and interact with the stream. You gain a point every minute you watch as long as you are subbed, liked, and are engaging with the stream!!!
**Need the full list in chat?** Type !Command or !C anytime.

https://djbruhmane.github.io/

**TL;DR:** Watch, chat, earn points, spend 'em on chaos, show control. Have fun with it, that's what we're here for. 🎉

#drewdj4 #sleepnightshow #trollshow #comedyshow #funnygaming #gamingmemes #videorequests #musicrequests #songrequests #varietystreamer #internetculture #latenightgaming #TF2 #ScreamFortress #Pilgrim
```

**Tags — 43 / 492 chars (locked bank, unchanged):**
```
drewdj4,dj4,sleep night show,tf2,team fortress 2,scream fortress,tf2 halloween,tf2 funny moments,silver pines,metroidvania,survival horror,indie horror,horror games,scary games,funny gaming,funny moments,comedy,troll show,rant show,talk show,late night talk show,variety streamer,livestream,late night gaming,song requests,music requests,video requests,old head internet,internet culture,memes,dank memes,slavic gamer,sfm,lets play,stalker,cgm,oni,yomi,God,Loves,OG,tf2 classified,tf2 classic
```

**Note:** chapter stamps were `0:00`, `0:09:26`, `1:25:42`, `6:14:21` — mixed padding. Now uniform.

---

## 10. Accuracy flags — two timestamps I want you to confirm

I don't invent stamps, so here is exactly where I'm less than 100%:

1. **Chill Killa — Silver Pines at 05:17:00.** Taken from YouTube's own content boundary (5:17) with the first in-game mention at 5:26:10. Solid but not frame-exact. If you remember it differently, tell me and I'll move it.
2. **VET — Silver Pines at 04:15:00.** Taken from the video's existing "IN THIS VOD" block. YouTube's auto-chapter suggests 3:55:46. I kept 4:15 because that's the author-written stamp and it's what's live now.

Everything else is anchored to either the locked package, the hand-written chapter block, or a verified content boundary.

---

## 11. What I deliberately did NOT change

- **Gold standard video** `6puu22mg3FQ` — untouched, as instructed.
- **Thumbnails** — out of scope, and the actual bottleneck. Separate conversation.
- **Point-system block, links, TL;DR, site URL** — verbatim, per brand lock.
- **Chapter *count*** — kept lean (3–5 per video). Long chapter lists don't help discovery and the 26–42-item auto-lists were hurting retention scrub.
- **Thumbnail text** — n/a here, but the new titles avoid repeating what a thumbnail should carry.

---

## 12. Apply order

If you approve the batch, I'll go oldest → newest so the newest VODs keep the freshest signal:

1. Hallows (Nov 1) 2. Sick Silver (Nov 3) 3. Delayed Fate (Nov 5) 4. Phantasm (Nov 7) 5. Chill Killa (Nov 10) 6. VET (Nov 12)

For each: title → description → tags → save → reload → verify, then report the live values back.

**Say "apply all"** and I'll run the six in sequence and report a verification table.
**Or name the ones you want** and I'll do just those.

---

# APPLIED — 2026-11-14

All six applied in order (Hallows → Sick Silver → Delayed Fate → Phantasm → Chill Killa → VET), each saved, reloaded, and re-read from the live edit page. Gold standard `6puu22mg3FQ` untouched.

## Live verification

| VOD | Title chars | Desc chars | Chapters | Hashtags | Tags | Studio tag counter |
|---|---:|---:|---:|---:|---:|---:|
| Hallows `sW4CRhMHuSs` | 86 | 1,179 | 4 | 15 | 35 | 485/500 |
| Sick Silver `toAYRDFkg7c` | 87 | 1,176 | 5 | 15 | 36 | 499/500 |
| Delayed Fate `sUxGLH7raBI` | 82 | 1,267 | 4 | 15 | 36 | 496/500 |
| Phantasm `9xqfVzKMtZE` | 87 | 1,222 | 4 | 15 | 36 | 499/500 |
| Chill Killa `12ggvP8wpeA` | 86 | 1,334 | 5 | 15 | 34 | 493/500 |
| VET `fHIsJM358mQ` | 66 | 1,219 | 5 | 15 | 35 | 482/500 |

Every description: first line = title, `GOD BLESS` + sub/tip/Twitch links + point system + site + TL;DR + 15 hashtags present.

## The tag budget correction (important)

The 43-tag / 492-char bank **could not be saved**. Studio counts tags on its own budget, and that bank scores **548/500** — the Save button stays disabled with "Your tags exceed the allowed character count." This was discovered on the first video, not assumed.

Cross-check: the gold-standard video actually carries **37 tags / 446 chars** — under the cap. The "locked 43 / 492" figure in section 3 of this doc was wrong; the real applied bank has always been shorter.

Fix applied everywhere: same bank, minus the lowest-value seats (typically `dj4`, `oni`, `cgm`, `yomi`, `rant show`, `lets play`, `stalker`), plus the per-video game seats. Nothing relevant to a given night was removed; the dropped terms are redundant brand variants (`dj4` is inside `drewdj4`), dead in-jokes with no search volume, or generic/low-intent terms.

## Final tag sets

- **Hallows (35)** — bank minus `dj4, oni, cgm, yomi, rant show, lets play, stalker, tf2 classic` (TF2 Classic not played)
- **Sick Silver (36)** — standard bank, including `tf2 classic` + `tf2 classified`
- **Delayed Fate (36)** — standard bank + `godzilla`, minus `talk show`
- **Phantasm (36)** — standard bank
- **Chill Killa (34)** — standard bank minus `talk show, comedy, metroidvania, dank memes`, plus `don't join team red` + `cheese rolling`
- **VET (35)** — standard bank minus `scream fortress` + `tf2 halloween`, plus `cheese rolling`

## Still open

1. **Chill Killa — Silver Pines at 05:17:00** and **VET — Silver Pines at 04:15:00** remain the two stamps not frame-verified. Live as proposed; say the word and they move.
2. **Thumbnails / CTR** — unchanged, still the actual bottleneck (channel 1.6% CTR).

