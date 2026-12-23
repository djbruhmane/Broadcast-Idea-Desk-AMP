# MASTER TEMPLATE — LIVE / PRE-SHOW · (SlEEp) Night Show

**Version:** v1.0-live · 2026-12-02
**Use when:** the stream is scheduled or already live and the page has to earn
the click now.
**Then:** after the stream ends, convert the same page into the VOD package with
`MASTER-TEMPLATE.md`.
**Authority:** `CANON.md` wins every disagreement. This file is a surface
variant, not a new canon. It adds no link, title token, tag, or persona rule.

**The one structural deviation:** a live page has no chapters yet. CANON §3 and
§7 govern the VOD. A live page cannot carry timestamps for a stream that has not
ended. Add 3–5 real chapters the moment it ends. Do not invent a stamp to fill
the block.

**The one process rule this file exists for:** the final title and the category
go up **before** Go Live. A placeholder title spends the first hour of the
stream indexed under a string nobody searches. Editing it later does not give
that hour back.

**Event or drop night?** Layer `templates/PRESHOW-EVENT-NIGHT.md` on top of this
file: verify the event on the official page, name the platform where drops
count, and keep the live page chapter-free.

---

## 0. The one difference

| Element | Live page | VOD page |
|---|---|---|
| Title | final title, set before Go Live | same title; don't rename just because it ended |
| Hook | present tense, the route in order | past tense, what happened |
| Chapters | none until the stream ends | 3–5, `00:00:00 TUNE`, real stamps |
| Hashtags | one mode; Mode B puts a game in the visible three | same mode; do not switch silently |
| Thumbnail | custom image, set before Go Live | same image; never a raw save menu |
| Description length | ~900–1,100 | ~1,176–1,446 |

A live page is a storefront. A VOD page is a replay. The current failure is
pasting the replay into the storefront: past tense, no category, and a title the
description does not match.

---

## 1. Pre-flight in 60 seconds

1. **Category.** The first game actually played. If it is TF2, pick **Team
   Fortress 2**. An empty category is invisible in game browse, and that is the
   cheapest reach you will ever lose.
2. **Visibility.** Public. Check it before Go Live, not after.
3. **Title.** Final, ≤100 chars, no placeholder. Description line 1 must equal
   it character for character.
4. **Hook.** Present tense. The first sentence must fit the 150-char snippet
   after the title line.
5. **Tags.** No ghost tags. 34–37 entries, 410–447 raw, Studio's counter ≤500.
6. **Hashtags.** One mode only, last line.
7. **Thumbnail.** Custom, 120 px test, set before Go Live.
8. **Chat pin.** One real question, no link.
9. **After the stream.** Chapters, tense, playlist, pin, Shorts, CSV row.

If you only have time for three: **category, title, thumbnail.** Tags are the
least valuable surface on a live page.

---

## 2. Title

### 2a. House formula

```text
TF2 {{theme}} Fortress 2 (SlEEp): {{games / hook}}
```

### 2b. Constraints

- ≤ **100 characters**, counted.
- First **60** contains `TF2` + `(SlEEp)` + at least one game or the hook.
- One colon. No hashtag. No emoji. No double space.
- Aim for a **word boundary at 60**. YouTube's mobile card cuts around there; a
  cut in the middle of a game name looks like a typo.
- Name every game that matters. Do not repeat a game name.
- The promise must be cashed by the stream. If GTA 6 is talk, say talk.

### 2c. Build two options, different bets

| | Option A (recommended) | Option B (test) |
|---|---|---|
| Title | `TF2 Sledge Fortress 2 (SlEEp): Silver Pines, TF2 Classic` | `TF2 Grand Theft Fortress 2 (SlEEp): GTA 6 Drama, TF2 Classic & Silver Pines` |
| Chars | 56 | 75 |
| First 60 | complete title | `TF2 Grand Theft Fortress 2 (SlEEp): GTA 6 Drama, TF2 Classic` |
| Bet | niche-first: the TF2 / Silver Pines viewer stays | talk-first: GTA 6 Drama pulls a wider crowd |
| Wins when | you want the click to match the stream | the GTA 6 talk is the main draw and the open experiment is worth running |

**Why A is the default:** it is fully visible on mobile, names the three games
that actually played, and keeps GTA 6 in the hook where "talk" is unambiguous.
It does not promise GTA gameplay.

**Why B is a test, not a default:** GTA 6 is a large, competitive term and a
different audience. The playbook experiment — "GTA 6 Drama in the title pulls
talk-seekers without a gameplay bounce" — is still **OPEN**. If you run B, log
it. Do not call it a win from one stream.

**Never:** `Fortress 2 (SlEEp)` alone, `(SlEEp) Night Show`, a bare `LIVE`, or
any title the description's first line does not match.

---

## 3. Description

### 3a. Block order

```text
{{TITLE — exactly the live title}}

{{HOOK — 2–4 sentences, present tense}}

GOD BLESS
SUB: https://www.youtube.com/channel/UCOO1k_PDmTEQT6TGnuIFuDA?sub_confirmation=1
TIP: https://streamelements.com/drewdj45/tip
CHECK OUT MY TWITCH: https://www.twitch.tv/drewdj4

AYO YO YO! We got a Point System set up in chat for anyone to have fun with and interact with the stream. You gain a point every minute you watch as long as you are subbed, liked, and are engaging with the stream!!!
**Need the full list in chat?** Type !Command or !C anytime.

https://djbruhmane.github.io/

**TL;DR:** Watch, chat, earn points, spend 'em on chaos, show control. Have fun with it, that's what we're here for. 🎉

{{HASHTAGS — one mode, last line, nothing after it}}
```

No chapters in this block. Everything from `GOD BLESS` through the TL;DR is
verbatim CANON §3a; paste it, never retype it. The tip handle ends **`45`**.

### 3b. The 150-character snippet — do the math

```text
visible hook = 150 − title_chars − 2
```

| Title | Chars | Hook visible | First sentence max |
|---|---:|---:|---:|
| A | 56 | 92 | 92 |
| B | 75 | 73 | 73 |

The first sentence is the only part a browse viewer may read. Put the route in
order inside it. Do not spend it on "welcome back" or a list of links.

### 3c. Hook rules

- **Present tense.** "TF2 opens", "TF2 Classic turns the salt up", "Silver Pines
  closes it." Not "opened / took / closed."
- **Route in order.** TF2 → TF2 Classic → Silver Pines → the talk segment. No
  clock times unless the stream is scheduled and the time is real.
- **One chat question at the end.** A live page's job is to start chat. The
  question is the participation driver; the point block is canon furniture.
- **No `This stream never happened.`** It is a punchline, not a disclaimer. On a
  live page with no joke in front of it, it reads as "don't watch." Use it after
  a bit in the VOD, never as the hook's last line.
- **No housekeeping.** No "in this video", no "welcome back", no "testing audio."
- **No promise the stream does not cash.** If GTA 6 is talk, write "talk". Do
  not put GTA gameplay in the title or thumbnail.

### 3d. Filled example — TF2 → TF2 Classic → Silver Pines → GTA 6 talk

Use this shape. Replace the games if the rundown differs; do not ship a game the
stream is not playing.

```text
TF2 Sledge Fortress 2 (SlEEp): Silver Pines, TF2 Classic

Three games, one sledge: TF2, TF2 Classic, then Silver Pines at Church Hill. GTA 6 drama talk when the lobby breaks. Ranting, trolling, and chat chaos until the wheels come off. Chat, settle it: sledge, salt, or GTA 6?

GOD BLESS
SUB: https://www.youtube.com/channel/UCOO1k_PDmTEQT6TGnuIFuDA?sub_confirmation=1
TIP: https://streamelements.com/drewdj45/tip
CHECK OUT MY TWITCH: https://www.twitch.tv/drewdj4

AYO YO YO! We got a Point System set up in chat for anyone to have fun with and interact with the stream. You gain a point every minute you watch as long as you are subbed, liked, and are engaging with the stream!!!
**Need the full list in chat?** Type !Command or !C anytime.

https://djbruhmane.github.io/

**TL;DR:** Watch, chat, earn points, spend 'em on chaos, show control. Have fun with it, that's what we're here for. 🎉

#drewdj4 #sleepnightshow #TF2 #TF2Classic #SilverPines
```

**Counted:** title 56 · description 949 · hashtags 5 (Mode B) · tags 35 / 437 raw.

The first 150 shows the full title, the full route, and the start of the GTA 6
clause. The game names are not cut. That is the whole point of the budget.

---

## 4. Tags

Paste tight. **No spaces after commas.** Duplicates are a defect.

### 4a. Tier 1 — show tags. True of any night, never removed.

```text
drewdj4,sleep night show,funny gaming,funny moments,comedy,troll show,variety streamer,livestream,late night gaming,song requests,music requests,video requests,old head internet,internet culture,memes,dank memes,slavic gamer,God,Loves,OG
```

**20 tags / 237 raw.** No game names in here on purpose. A game tag in the base
is a ghost on any night that game did not play.

### 4b. Tier 2 — the TF2 spine. Append when TF2 played.

```text
tf2,team fortress 2,tf2 funny moments,tf2 vod
```

**+4 tags → 24 tags / 283 raw.** 42 chars for the four tags, 3 commas inside
them, one comma joining the tier to tier 1 (237 + 1 + 45 = 283). `tf2 vod` is
the defender; it holds #1 on `6puu22mg3FQ`.

### 4c. Tier 3 — this night's real seats

For a TF2 / TF2 Classic / Silver Pines night:

```text
tf2 classified,tf2 classic,silver pines,metroidvania,survival horror,indie horror,horror games,scary games,sfm,tf2 classic gameplay,silver pines gameplay
```

**+11 tags → 35 tags / 437 raw.** Studio estimate **~481–498**. This is the
worked example's band.

| Action | Tag | Verdict | Why |
|---|---|---|---|
| − remove | `tf2 horror` | GHOST | no TF2 horror segment; Silver Pines is a separate game |
| − remove | `don't join team red` | GHOST | no DJTR reaction in this stream |
| − remove | `tf2 sfm horror` | GHOST | no SFM horror segment |
| − remove | `gta 6` | GHOST / WRONG-AUDIENCE | GTA 6 was talked about, not played; closed in `ledger/REJECTED.md` 2026-11-21 |
| + add | `tf2 classic gameplay` | KEEP | TF2 Classic played; it is a keyword cluster |
| + add | `silver pines gameplay` | KEEP | Silver Pines played; biggest long-tail on the channel |

The genre tags (`metroidvania`, `survival horror`, `indie horror`, `horror games`,
`scary games`) are **true** for Silver Pines. They are not true for a TF2-only
night. `sfm` is a keeper only while SFM content is real; if there is no SFM
segment, it is the next cut after the show tags.

### 4d. If Studio reads over 500

The set is 437 raw; Studio estimate **481–498**. If Studio's own counter says
over 500, cut `God,Loves,OG` first — it is set dressing. Then `comedy`, then
`dank memes`. Do not cut a game that played to keep a show tag. Re-read the
field's counter; do not save on an estimate.

CANON §6d's cut order puts the two gameplay tags ahead of the show tags. That
conflicts with the "never cut a game that played" rule. Flag the conflict; do
not blend it silently.

---

## 5. Hashtags

Pick **one mode** and say which. Never both.

### Mode A — 15, house default

```text
#drewdj4 #sleepnightshow #trollshow #comedyshow #funnygaming #gamingmemes #videorequests #musicrequests #songrequests #varietystreamer #internetculture #latenightgaming #TF2 #TF2Classic #SilverPines
```

Count: 15 = core 12 + 3 game seats. First three locked. Hard cap 15.

### Mode B — 3–5, recommended for live

```text
#drewdj4 #sleepnightshow #TF2 #TF2Classic #SilverPines
```

Count: 5. First two locked. The remaining slots are the games that actually
played.

**Why B on a live page:** YouTube surfaces the first three hashtags above the
title. Mode A's first three are brand tags; Mode B's third is `#TF2`. The game
gets the visible slot. That is the only hashtag argument that touches live
reach.

**The conflict is real:** D-004 / O-001. Mode A is what has shipped; Mode B is
the small-channel bet. Pick one per upload, state it, and do not blend. If you
run B, log it as the open experiment — not a proven win.

**Banned:** the wrong brand token, a second brand hashtag, a game that did not
play, `#GTA6` on a talk-only night, 16+ total.

---

## 6. Thumbnail

The channel's ceiling is CTR — 1.6% on 55.9K impressions / 28 days (D-010). The
thumbnail is the lever, not the tags.

| Field | Value |
|---|---|
| Focal element | the sledge mid-swing, or Drew's face at the moment of the bit |
| Text | `CHURCH HILL` (2 words) — the title already says Sledge / Silver Pines |
| Brand | small `(SlEEp)` mark, corner |
| Promise | the Silver Pines sledge segment; no GTA 6 gameplay on the image |
| 120 px test | the sledge silhouette and `CHURCH HILL` still read |
| Banned | raw save menu, tiny text, red circles, arrows at nothing, fake UI |

Set it before Go Live. The default frame is not a thumbnail.

---

## 7. Chat pin

```text
Sledge, salt, or GTA 6 drama — pick one.
```

- A real question, answerable in three words, in persona voice.
- No link. A link-only pin reads as spam and kills the reply thread.
- Pin it at the start. Refresh it if the chat moves on.
- The point block stays verbatim. The question is the participation driver; the
  block is the running joke.

---

## 8. Post-stream conversion — the "further editing"

The stream ends; the page becomes the VOD. Do these in order:

1. **Add chapters** above `GOD BLESS`. 3–5, first `00:00:00 TUNE`, ascending,
   ≥10 s apart, real labels. If a stamp is unknown, merge the segment into the
   previous chapter and say so. Never invent one.
2. **Change the hook to past tense.** "TF2 opened… TF2 Classic… Silver Pines
   closed it at Church Hill…" Keep the title. If you change the title, update
   description line 1 and the JSON in the same edit.
3. **Keep the hashtag mode.** Do not switch A → B or B → A because the stream
   ended. If you switch, say it and log it.
4. **Playlist + end screen.** Add the VOD to the TF2 series playlist. Route the
   end screen to one previous TF2 VOD + Subscribe, not a three-video playlist.
5. **Pinned comment.** Within 24 hours, pin a real question the VOD raises. No
   link.
6. **Three Shorts.** The sledge moment, the saltiest TF2 Classic moment, the
   best GTA 6 line. Each title names the game. This is the T1 acquisition
   funnel.
7. **CSV row.** Only after the VOD is live and the fields are re-read. Fill
   `unknown` where you did not read.
8. **Run the VOD checker.** Fill `chapters`, set `phase` to `vod` (or remove it),
   and run `python tools/check_package.py data/package.json`.

---

## 9. Pre-flight checklist

- [ ] Category = the first game actually played (TF2 → Team Fortress 2)
- [ ] Visibility = Public
- [ ] Title is final, ≤100, first 60 at a word boundary
- [ ] Description line 1 equals the title exactly
- [ ] Hook's first sentence fits what is left of the 150
- [ ] The four canonical URLs pasted, not retyped — tip ends `45`
- [ ] Point block and TL;DR verbatim
- [ ] Tags: no ghosts, no duplicates, 34–37 / 410–447 raw, Studio ≤500
- [ ] Hashtags: one mode, last line, no game that did not play
- [ ] Thumbnail: custom, 120 px test, does not repeat the title
- [ ] Chat pin: a real question, no link
- [ ] After: chapters, tense, playlist, pin, Shorts, CSV

---

## 10. What this file does not decide

- **Hashtag mode.** D-004 / O-001 is Drew's call. This file recommends Mode B for
  live and says why; it does not rewrite CANON.
- **Title A vs B.** A is the safer niche bet. B is the open GTA 6 experiment.
- **The actual games.** They come from the rundown, not the last stream's
  description. A pasted game that is not on tonight is a ghost before it is a
  keyword.
- **The thumbnail image.** This is a brief. The generator's output is a
  proposal until Drew approves it.
- **Chapters.** They do not exist until the stream ends. No stamps, no guesses.
