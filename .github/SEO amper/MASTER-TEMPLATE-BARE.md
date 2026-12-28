# MASTER TEMPLATE — BASELINE VOD · (SlEEp) Night Show

**Version:** v3.5-baseline · 2026-12-18
**Use when:** the VOD is being built and the night is not written yet. Paste the
fixed blocks; fill only what happened.
**Before Go Live:** use `MASTER-TEMPLATE-LIVE.md`. This file gets chapters only
after the stream ends.
**Authority:** live Studio read > `CANON.md` > this file. `MASTER-TEMPLATE.md`
keeps the full audit and counting discipline. No live field is touched.

**Current calls:** D-015 title order is funky-name-first (`CANON.md` §4 still
prints the retired TF2-first order). D-016 preserve an existing page's `*`/`**`
form; this baseline uses canon's double form for a new VOD. D-004/O-001 hashtags
default to Mode A / 15, with Mode B / 3–5 as an explicit reach switch, never a
blend. D-005 seasonal tags rotate out when the event ends.

**No game, map, class, guest, stamp, or metric is baked in.** A base that names
games ships a GHOST on any night they did not play.

**Fast path:** §3 title → §4 description → §6 hashtags → §7 tags → §9 checklist.
Everything else is the reason behind the paste blocks.

---

## 1. The budget

| Element | Baseline | Working band |
|---|---|---|
| Title | formula fixed, night half empty | ≤ 100; first 60 has a game or the hook |
| Description | fixed furniture + empty chapter frame | 1,176–1,446; ≤ 5,000 |
| Chapters | `00:00:00 TUNE` + 2–4 seats | 3–5; 6 at an event |
| Hashtags | Mode A core 12 + 3 game seats | 12–15; Mode B 3–5 switch |
| Tags | 20 show tags; +4 TF2 spine if TF2 played | 34–37; raw 410–447; Studio ≤ 500 |

The gap is deliberate. A full base leaves nowhere to put the night.

---

## 2. Fill only these

| Placeholder | Fill with | Rule |
|---|---|---|
| `{{SHOW NAME}}` | the night's name | 1–4 words; it headlines. No game unless it is the bit. No invented name. |
| `{{GAME 1}}`, `{{GAME 2}}`, `{{GAME 3}}` | games actually played, in order | exact name; no guesses; no duplicate. |
| `{{HOOK}}` | what actually happened | 2–4 sentences, past tense. Real bit, map, class, fail. No "welcome back", no housekeeping. |
| `{{WEEK}}` / `{{NEXT LIVE}}` | series week, next live day/time | only if real; delete if unknown. No wrong number. |
| `{{STAMP}}` / `{{LABEL}}` | a real `HH:MM:SS` and what happened | read or supplied; never invented; no placeholder. |
| `{{GAME TAGS}}` | 2–4 tags per game actually played | exact name, `<game> gameplay`, one autocomplete fragment. |
| `{{GAME HASHTAGS}}` | 1–3 games actually played | no unplayed game, no duplicate. |
| `{{PIN}}` | next live + week, or a real question | no link. |

`UNKNOWN` is allowed when you say what would resolve it. A guess is not.

---

## 3. Title — formula fixed, night half empty

```text
Game-led:
{{SHOW NAME}} Fortress 2 (SlEEp): {{GAME 1}}, {{GAME 2}} & {{GAME 3}}

Hook-led:
{{SHOW NAME}} Fortress 2 (SlEEp): {{HOOK — the actual bit}}
```

- **≤ 100 characters**, counted. First **60** carries a real game or the hook. If
  the night name eats the 60, shorten the night name, not `(SlEEp)`.
- `Fortress 2 (SlEEp)` before the colon. Exactly one colon. No `#`, emoji,
  ALL-CAPS chain, double space, or duplicate game.
- Funky-name-first is current (D-015). TF2-first is a superseded artifact; do
  not retitle a live VOD to match it.
- No game that did not play. The promise must be cashed by the tape: GTA 6 talk
  is "talk", not "gameplay". No "you won't believe", "gone wrong", or "LIVE"
  unless true.
- If Drew said a better line, use his line. A transcript quote needs captions.
- Over budget? Drop a game from the shape before you drop the hook, the night
  name, or `(SlEEp)`.

---

## 4. Description — paste-ready baseline

```text
{{TITLE — exactly the live title, character for character}}

{{HOOK — 2–4 sentences, past tense. Games in the order they played. What actually happened. Persona voice. No "welcome back", no housekeeping, no "in this video".}}

00:00:00 TUNE
{{HH:MM:SS}} {{FIRST ON-MIC LINE — if you have the stamp; otherwise the first real game/beat}}
{{HH:MM:SS}} {{BEAT}}
{{HH:MM:SS}} {{BEAT}}
{{HH:MM:SS}} {{CLOSER — the nearest, not the longest; split once at the plot move}}

{{NEXT LIVE — only if real: "Next live night: {{DAY}} at {{TIME}}." Otherwise delete this line completely.}}

GOD BLESS
SUB: https://www.youtube.com/channel/UCOO1k_PDmTEQT6TGnuIFuDA?sub_confirmation=1
TIP: https://streamelements.com/drewdj45/tip
CHECK OUT MY TWITCH: https://www.twitch.tv/drewdj4
REDEEMER: https://djbruhmane.github.io/
AYO YO YO! We got a Point System set up in chat for anyone to have fun with and interact with the stream. You gain a point every minute you watch as long as you are subbed, liked, and are engaging with the stream!!!
**Need the full list in chat?** Type !Command or !C anytime.
**TL;DR:** Watch, chat, earn points, spend 'em on chaos, show control. Have fun with it, that's what we're here for. 🎉

{{HASHTAGS — last line, one mode only, nothing after it}}
```

- Line 1 equals the title **character for character**.
- Block order is **title → hook → chapters → optional next live → GOD BLESS →
  point block → site → TL;DR → hashtags**. Never put links above chapters.
- Everything from `GOD BLESS` through `TL;DR` is verbatim canon. Paste it, never
  retype it. The tip handle ends **`45`**; the four URLs are exact.
- New VOD: use canon's double-asterisk form above. Editing an existing page:
  preserve its single or double form (D-016). Do not normalize a verbatim block.
- **150-character snippet:** `visible hook = 150 − title_chars − 2`. Put the first
  real game and the promise in the hook's first sentence. If it does not fit,
  shorten the title or the sentence; never move the title out of line 1.
- **Past tense, real route.** Games in the order they played. No game that did
  not play, no guessed map/class/guest/event, no "welcome back", no "in this
  video", no "we're live".
- **Working length 1,176–1,446; hard cap 5,000.** Under 900 usually means the
  title line, hook, or chapters are missing, not that it is concise.
- **No transcript quote on 0 captions.** No "best moment" or segment label read
  from a transcript you do not have.
- `spread us around like some butter` is allowed as the share CTA. It is canon
  and optional; add it only when the night earns it.
- Next live line only if real; a missing line beats a broken promise. Seasonal
  content is a seat, not a keeper; no dead event bit.

---

## 5. Chapters — real stamps or no chapter

```text
00:00:00 TUNE
{{HH:MM:SS}} {{FIRST ON-MIC LINE — if the stamp is real}}
{{HH:MM:SS}} {{BEAT}}
{{HH:MM:SS}} {{BEAT}}
{{HH:MM:SS}} {{CLOSER — nearest, not longest}}
```

- **3–5 total; 6 at an event.** First is `00:00:00 TUNE`. Zero-padded
  `HH:MM:SS`, ascending, ≥ 10 s apart. `TUNE` is ritual; do not cut it.
- **First on-mic line:** if the stamp is real, use it as chapter 2. `SHOW-GROWTH-2026-12.md`
  §2.1 recommends it: a stranger meets a person before the half-hour gap. It is
  not permission to invent a stamp.
- **Last chapter is the closest, not the longest.** If the closer runs for hours,
  split it once at the point where the show's plot moves.
- Labels tell a stranger what happened (`MELTED FORTRESS`, `YAPATHON`), not a
  placeholder (`TF2 Time`). Real series week number goes in the label for that
  beat, and in the pin.
- No 26–42 item auto-lists. No transcript-mined labels on 0 captions.
- Stamp unknown? Merge that segment into the previous chapter and say so. A wrong
  boundary is worse than a merged block.

---

## 6. Hashtags — pick one mode, leave it last

### Mode A — default, shipped, 12 core + 3 seats

```text
#drewdj4 #sleepnightshow #trollshow #comedyshow #funnygaming #gamingmemes #videorequests #musicrequests #songrequests #varietystreamer #internetculture #latenightgaming
```

Append only what actually played, up to three:

```text
#{{GAME1}} #{{GAME2}} #{{GAME3}}
```

**12 core + 0–3 game seats = 12–15.** Hard cap 15; a 16th voids all of them.
First three locked; 12 core stay in fixed order. A game that played belongs in a
seat, not in the core.

### Mode B — reach switch, 3–5, niche-first

```text
#drewdj4 #sleepnightshow #{{GAME1}} #{{GAME2}} #{{GAME3}}
```

**2 brand + 1–3 actual games = 3–5.** Drop unused game seats. First two locked.
Use this only when you want the game in the visible three: YouTube surfaces the
first three hashtags above the title, and Mode B's third is a game.

**Mode A is the shipped default; Mode B is the small-channel reach bet.** D-004 /
O-001 is Drew's call. Pick one per upload, say which, do not blend. If you run
Mode B, log it as the open experiment, not a proven win.

- Last line, nothing after it. Never in the title or tags field. Never a second
  brand hashtag.
- No `#SlEEp` (wrong token), no `#TeamFortress2` alongside `#TF2` (two slots,
  one meaning), no game that did not play, no unrelated trending tag, no 16+.
- A seasonal hashtag rotates out when the event ends. A dead seasonal tag is a
  GHOST.
- No game played? Mode A may ship the 12 core alone; Mode B needs at least one
  actual game to reach 3.

---

## 7. YouTube tags — base, spine, real seats

Paste tight. **No spaces after commas.** Duplicates are a defect.

### Tier 1 — show tags. True of any night, never removed.

```text
drewdj4,sleep night show,funny gaming,funny moments,comedy,troll show,variety streamer,livestream,late night gaming,song requests,music requests,video requests,old head internet,internet culture,memes,dank memes,slavic gamer,God,Loves,OG
```

**20 tags / 237 raw chars.** No game names in here on purpose. A game tag in the
base is a GHOST on any night that game did not play.

### Tier 2 — the TF2 spine. Append only when TF2 played.

```text
tf2,team fortress 2,tf2 funny moments,tf2 vod
```

**+4 tags → 24 tags / 283 raw chars.** `tf2 vod` is a defender; keep it.
`tf2 classified` and `tf2 classic` are Tier 3 unless that version actually played.

### Tier 3 — this night's real seats

- **2–4 tags per game actually played:** exact name, `<game> gameplay`, one
  autocomplete fragment that the tape actually delivers.
- **One tag per real named bit, map, class, segment, or running joke.** No tag
  for a bit that did not happen. A one-off game rides a seat; it does not become
  a permanent keeper.
- Seasonal event tags stay only while the event is live (D-005); rotate them out
  after, or they become GHOSTs.
- No game that did not play: no `tf2 horror` without TF2 horror, no
  `don't join team red` without the reaction, no `silver pines` on a night Silver
  Pines did not run.
- No banned/no-demand terms: `dj4`, `rant show`, `talk show`, `late night talk show`, `lets play`, `UNDERGROUND`, generic `funny`, `livestream 24/7`.

### Counts and cuts

| Check | Target |
|---|---|
| Tag count | 34–37 |
| Raw chars | 410–447 |
| Studio counter | ≤ 500 |
| Studio's scale | roughly 1.10–1.14× raw — read it, don't estimate |

If raw overshoots 447, cut set dressing first: `God,Loves,OG` → `comedy` →
`dank memes`. Never cut a game that played to keep a show tag. If Studio's own
counter reads over 500, cut again; do not save and hope. Never restore the
`43 tags / 492 chars` bank — Studio scores it 548/500.

Tags create impressions; they do not fix the click. If you only have time for
three things, fix the title, the first 150 characters, and the thumbnail.

---

## 8. Release settings that make it travel

| Surface | Baseline | Rule |
|---|---|---|
| Category | the first game actually played | `Team Fortress 2` if TF2; the actual game if not. An empty category loses free browse reach. |
| Visibility | Public | Check before publish, not after. |
| Pinned comment | schedule + week + question | No link. Refresh within 7 days. |
| Playlist | series spine, newest first | A three-video playlist is not a funnel. If it has fewer than four, don't route to it. |
| End screen | one next video + Subscribe | Not a three-video playlist. |
| Thumbnail | one focal element, 2–4 words, 120 px test | Completes the title; does not repeat it. No raw save menu, tiny text, red circles, arrows at nothing, or fake UI. |

Pinned comment, if the next live time is real:

```text
Next live: {{DAY}} at {{TIME}}. Week {{WEEK}} of {{SERIES}}. What should I check first?
```

If it is not:

```text
{{a real question the VOD raises, answerable in three words}}
```

The room's loudest ask is "when are you live again?" The first shape answers it
without a link. If the honest pin is a link, pin nothing. Never pin a link-only
comment; it reads as spam and kills the reply thread.

Thumbnail: one subject (character, sledge, boss, object, expression), 2–4 words
that complete the title, a small `(SlEEp)` mark in a corner, and a promise the
video actually cashes. It may be louder than the video; it may never be about a
different video. Set it before publish.

---

## 9. Pre-paste checklist

- [ ] Title ≤ 100; first 60 carries a game or the hook; one colon; no hashtag,
      emoji, or ALL-CAPS chain.
- [ ] Description line 1 equals the title exactly.
- [ ] Description 1,176–1,446; ≤ 5,000; first 150 shows a game and the promise.
- [ ] Chapters 3–5; `00:00:00 TUNE`; zero-padded; ascending; ≥ 10 s apart; real
      labels; no invented stamp; last chapter closest.
- [ ] Next live line is real or deleted. No invented date.
- [ ] Four URLs exact; tip ends `45`; point block and TL;DR verbatim; asterisk
      form matches the page you are editing.
- [ ] Hashtags: one mode, last line, 12–15 (Mode A) or 3–5 (Mode B); no unplayed
      game; no `#SlEEp`; no game in the tags field.
- [ ] Tags: 34–37; 410–447 raw; Studio ≤ 500; no spaces after commas; no
      duplicates; no GHOSTs; no 43/492 bank.
- [ ] Captions: if 0, no transcript quote.
- [ ] Pinned comment: real schedule or question; no link; refresh within 7 days.
- [ ] Playlist: series spine, newest first. End screen: one next video +
      Subscribe.
- [ ] Category = first game actually played; visibility = Public; thumbnail is
      custom, passes 120 px, and does not repeat the title.
- [ ] Named approval: video ID **and** the exact fields. Apply only those fields;
      reload; paste `VERIFY`; no second video "while I'm here."

There is no third state. A change with no outcome read was decoration.
