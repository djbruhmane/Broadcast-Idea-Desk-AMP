# CANON — (SlEEp) Night Show

Immutable assets and verbatim blocks. If a recommendation would change anything
in this file, it is not an optimization — it is a brand decision and it waits
for Drew's explicit named approval.

**Status:** seeded 2026-12-01 from applied live reads (2026-11-14 → 2026-11-17).
**Authority order:** live Studio re-read > this file > `MASTER-TEMPLATE.md` >
any `LOCKED` / `PROPOSAL` / `BACKLOG` file.

---

## 1. Identity

| Field | Value |
|---|---|
| Channel | `(SlEEp) Night Show` |
| Handle | `drewdj4` |
| Channel ID | `UCOO1k_PDmTEQT6TGnuIFuDA` |
| Persona | Drew (showrunner) + Egg (bot co-host); Anita and Mikey are cast |
| Show type | Late-night variety / comedy gaming VOD, retro-TF2 spine |
| Brand token | **`(SlEEp)`** — capital S, lowercase l, capital E, capital E, lowercase p |

**Spelling traps, enforced:**

- `(SlEEp)` — correct.
- `(SIEEp)` — capital I. **Banned.** Historical live-page error only.
- `#SlEEp` — **banned.** The hashtag is `#sleepnightshow`.
- `(SlEEp)` never appears with a space inside the parentheses.

---

## 2. Canonical links — exact characters

```text
https://www.youtube.com/channel/UCOO1k_PDmTEQT6TGnuIFuDA?sub_confirmation=1
https://streamelements.com/drewdj45/tip
https://www.twitch.tv/drewdj4
https://djbruhmane.github.io/
```

- The tip handle ends in **`45`**. That is not a typo. Never "fix" a handle.
- No trailing slash on the Twitch URL. No `www` on the StreamElements URL.
- These four strings are pasted, never retyped.

---

## 3. Description block order — immutable

```text
1. Title line          (must equal the chosen live title, character for character)
2. Hook                (2–4 sentences: games, what happened, persona voice)
3. Chapters            (00:00 TUNE first, ascending, zero-padded)
4. Optional next-stream / event line
5. GOD BLESS + SUB / TIP / CHECK OUT MY TWITCH / REDEEMER
6. Point-system block
7. TL;DR
8. Hashtag block       (last line, nothing after it)
```

Links and the point block must **never** sit above the chapters. That was the
Nov 18 failure.

### 3a. Furniture, verbatim

```text
GOD BLESS
SUB: https://www.youtube.com/channel/UCOO1k_PDmTEQT6TGnuIFuDA?sub_confirmation=1
TIP: https://streamelements.com/drewdj45/tip
CHECK OUT MY TWITCH: https://www.twitch.tv/drewdj4
REDEEMER: https://djbruhmane.github.io/
AYO YO YO! We got a Point System set up in chat for anyone to have fun with and interact with the stream. You gain a point every minute you watch as long as you are subbed, liked, and are engaging with the stream!!!
**Need the full list in chat?** Type !Command or !C anytime.
**TL;DR:** Watch, chat, earn points, spend 'em on chaos, show control. Have fun with it, that's what we're here for. 🎉
```

Do not reflow, re-capitalize, shorten, add a tax, or "clean up" the point
system. It is a running joke with a fixed block.

---

## 4. Title — house pattern

```text
TF2 <theme> Fortress 2 (SlEEp): <games / hook>
```

| Rule | Value |
|---|---|
| Hard max | **100 characters**, counted |
| First 60 | Must carry `TF2` + `(SlEEp)` + at least one game or the hook |
| Token order | `TF2` first; `(SlEEp)` before the colon |
| Colons | Exactly one |
| Hashtags | None, ever |
| Emoji | None |
| Game names | Every game that matters; no duplicate game names |
| Bait | None. The title may be louder than the video; never about a different video |

**Why TF2 first:** the applied house style ranks. `6puu22mg3FQ` is #1 for
`tf2 vod`, #2 for `tf2 horror reaction`, #3 for `tf2 friday the 13th` after the
retitle. Old `(SlEEp)`-leading strings are superseded artifacts — do not retitle
live VODs to match them.

---

## 5. Hashtags

### Mode A — house default (what has actually shipped)

**15 total = core 12 + 3 game seats.** Hard cap 15; a 16th silently voids all
of them.

Core 12, fixed order:

```text
#drewdj4 #sleepnightshow #trollshow #comedyshow #funnygaming #gamingmemes #videorequests #musicrequests #songrequests #varietystreamer #internetculture #latenightgaming
```

- First three are locked in that order.
- `#musicrequests` is retained by default (15/15 observed on every applied VOD).
- The 3 seats are the games that actually played: e.g. `#TF2 #TF2Classic #SilverPines`.
- Never in the title. Never in the tags field. Never a second brand hashtag.

### Mode B — SOUL v3 doctrine

**3–5, niche-first.** `#drewdj4 #sleepnightshow` stay first; the remaining slots
go to the literal games, because those are what the browse viewer searches.

**This conflicts with Mode A.** SOUL v3 supersedes the old 15-hashtag lock;
applied behavior still uses 15. The conflict is logged as D-004 in
`docs/DECISIONS.md` and is **Drew's call**, not an agent's. Pick one per upload,
state which you used, and do not blend them.

### Banned hashtags

- `#SlEEp` (wrong token)
- `#TeamFortress2` alongside `#TF2` (two slots, one meaning)
- Anything for a game not played (`#BuckshotRoulette` on Blue Season)
- Unrelated trending tags
- 16+ total (voids the block)

---

## 6. Tags — working bank, not a myth

The `43 tags / 492 chars` bank **cannot be saved**. Studio scores it **548/500**
and disables Save. It is a historical claim, not an asset.

### 6a. Observed working band

| Reference | Tags | Raw chars | Studio |
|---|---:|---:|---:|
| Gold `6puu22mg3FQ` | 37 | 446 | valid |
| Nov 14 batch | 34–36 | ~432–447 | 482–499 |
| Nov 18 live `i-cLHOfiWmI` | 36 | 440 | ~490 |
| Working target | 34–37 | **410–447** | **≤500** |

Studio's counter runs ~**1.10–1.14×** raw (440 raw → 490 Studio). Validate raw,
then verify the field's own counter before saving.

### 6b. Keepers (stable core)

```text
drewdj4, sleep night show, tf2, team fortress 2, tf2 classified, tf2 classic,
tf2 funny moments, silver pines, metroidvania, survival horror, indie horror,
horror games, scary games, funny gaming, funny moments, comedy, troll show,
variety streamer, livestream, late night gaming, song requests, music requests,
video requests, old head internet, internet culture, memes, dank memes,
slavic gamer, sfm, tf2 vod, God, Loves, OG
```

### 6c. Per-VOD seats (swap 3–6)

Real games and real content clusters from *this* VOD only. Examples:
`cheese rolling`, `don't join team red`, `tf2 horror`, `tf2 sfm horror`,
`silver pines gameplay`, `tf2 classic gameplay`, `godzilla`.

- One-off games may ride a seat. They do **not** become permanent keepers.
  (`godzilla` is the one documented exception — D-006, unresolved.)
- `tf2 vod` is a defender tag. It stays; it holds #1.

### 6d. Cut order when Studio reads over 500

1. `tf2 classic gameplay`
2. `God,Loves,OG`
3. `silver pines gameplay`
4. `comedy`
5. `dank memes`

### 6e. Banned / no-demand terms

`dj4` (substring of `drewdj4`) · `rant show` · `talk show` ·
`late night talk show` (covered by `variety streamer` + `late night gaming`) ·
`lets play` · `UNDERGROUND` · `stalker` / `cgm` / `oni` / `yomi` while the
budget binds · generic `funny` · `livestream 24/7` · anything for a game not
played.

Tag verdicts are one of: **KEEP / TRIM / WRONG-AUDIENCE / GHOST / SIZE MISMATCH
/ CEILING-DUP**. A GHOST is a fake claim and comes out first.

---

## 7. Chapters

- **3–5** (6 at an event night). Long auto-lists hurt scrub retention.
- First chapter is **`00:00 TUNE`**.
- Format `HH:MM:SS`, zero-padded, ascending, at least 10 s apart.
- Label = what happened, not a placeholder (`Tf2 Time` is a placeholder).
- **Never invent a stamp.** A wrong boundary is worse than a merged block. Ask
  for the exact timestamp and wait.
- No captions = no transcript-mined chapter names.

---

## 8. Persona lines that are canon

| Line | Use |
|---|---|
| `spread us around like some butter` | The share CTA. Not "like and subscribe." |
| `Whatever you do, do it great.` / `catch y'all later.` | Sign-off |
| `This never happened.` | Revokes a bit, after a joke |
| `Kill every spy. Decloak every spy. Burn every spy...` | Spy rage, aimed at the game |
| `Hey, it's me, Gabe Newell. I'll refund everything.` | Rare cameo |
| `Just FYI, it's a joke.` | The soften |
| `The egg has no chassis.` | Ends body/identity probes. Overuse is a documented failure |

**Never mint canon.** A new line is `NEW BIT — needs Drew`, not house style.

---

## 9. Never list

- No `(SIEEp)`, no `#SlEEp`, no second brand hashtag.
- No 60-hashtag blocks, no ocean tags, no fake phrases.
- No one-off game made permanent without Drew's call.
- No hashtags in the title or the tags field.
- No tag set over 500 by Studio's counter.
- No invented stamps, metrics, games, guests, or claims.
- No promise the video does not cash — no fake GTA gameplay on a talk segment,
  no fake LIVE, no fake guest.
- No bought traffic, engagement pods, comment spam, or keyword stuffing.
- No transcript quote when captions are 0 tracks.
- No editing a second video "while I'm here."

---

## 10. Change control

1. Propose the edit in one line, with the failure it prevents.
2. Drew approves the exact field or string.
3. Update this file **and** `docs/DECISIONS.md` in the same commit.
4. Bump `CHANGELOG.md` if the change affects the template.

A rule without a failure behind it is decoration.
