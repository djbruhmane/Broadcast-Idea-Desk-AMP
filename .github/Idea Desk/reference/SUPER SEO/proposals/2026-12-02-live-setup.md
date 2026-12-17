# LIVE SETUP — 2026-12-02 — (SlEEp) Night Show

```text
PROPOSAL ONLY — 2026-12-02 19:32 -05:00 — (SlEEp) NIGHT SHOW — LIVE SETUP
Status: NOT APPLIED. No Studio field edited.
Source: Drew's pasted description/tags + the Create stream screenshot.
VERIFIED: title field "Fortress 2 (SlEEp)" (19); description 1,088 chars;
          15 hashtags; 37 tags / 446 raw; category field empty in the screenshot.
ASSUMED: the night is TF2 -> TF2 Classic -> Silver Pines at Church Hill ->
         GTA 6 talk (the pasted description says so); the stream has not run yet;
         thumbnail and visibility are not visible in the screenshot.
```

---

## 1. Found

### 1.1 The live title is a placeholder, and it disagrees with line 1

| Field | Value | Problem |
|---|---|---|
| Live title | `Fortress 2 (SlEEp)` | 19 chars. Starts with `Fortress`, not `TF2`; no colon; no game; no hook. Fails CANON §4. |
| Description line 1 | `TF2 Grand Theft Fortress 2 (SlEEp): Silver Pines Sledge, TF2 Classic & GTA 6 Talk` | 81 chars. It is a different title. CANON §3 says line 1 must equal the title character for character. |

The first 60 of the description line is:

```text
TF2 Grand Theft Fortress 2 (SlEEp): Silver Pines Sledge, TF2
```

It cuts `TF2 Classic` after `TF2`. The 81-char line puts `GTA 6 Talk` outside the
first 60. Two promises, neither fully visible.

### 1.2 The category is empty

The screenshot shows **Category** blank: "Add your stream to a category so
viewers can find it more easily." A live stream with no category does not appear
in game browse. This is the highest-impact fix on the page and it has nothing to
do with tags.

### 1.3 The description is a VOD page pasted into a live page

The pasted description is 1,088 chars and reads as a finished stream:

- `TF2 opened`, `a salty TF2 Classic run took the middle`, `Silver Pines closed
  it out` — past tense.
- `This stream never happened.` — the last line of the hook. It is a punchline
  that revokes a bit. On a live page with no joke in front of it, it reads as
  "don't watch."
- The first 150 chars are the 81-char title line, a blank line, and 67 chars of
  hook. It cuts `Silver Pines` at `Silver Pin`.

A live viewer is being sold a replay of a stream that has not happened yet.

### 1.4 Hashtags: 15, brand-first

The block is Mode A, 15. The first three are `#drewdj4 #sleepnightshow
#trollshow`. The game seats — `#TF2 #TF2Classic #SilverPines` — are seats 13–15.
YouTube surfaces the first three hashtags above the title. The visible three
carry no game.

### 1.5 Tags: 37 / 446 raw, four ghosts

Studio's estimate is **491–508**. The high end is over 500; the field must be
read before saving.

| Action | Tag | Verdict | Why |
|---|---|---|---|
| − remove | `tf2 horror` | GHOST | no TF2 horror segment; Silver Pines is a separate game |
| − remove | `don't join team red` | GHOST | no DJTR reaction in this stream |
| − remove | `tf2 sfm horror` | GHOST | no SFM horror segment |
| − remove | `gta 6` | GHOST / WRONG-AUDIENCE | GTA 6 was discussed, not played; closed in `ledger/REJECTED.md` 2026-11-21 |
| + add | `tf2 classic gameplay` | KEEP | TF2 Classic played; keyword cluster |
| + add | `silver pines gameplay` | KEEP | Silver Pines played; biggest long-tail on the channel |

After the swap: **35 tags / 437 raw**, Studio estimate **481–498**. No ghosts.

### 1.6 No chapters — correct for live, wrong for the page

A live page cannot have timestamps for a stream that has not ended. That is the
one structural difference. The failure is that the rest of the page is already
in VOD tense, so the page is between two states. Pick one: live now, or VOD
after.

### 1.7 Thumbnail and visibility

Not visible in the screenshot. Do not assume either. Set a custom thumbnail and
confirm **Public** before Go Live.

---

## 2. Proposed

### 2.1 Title

| | Option A (recommended) | Option B (test) |
|---|---|---|
| Title | `TF2 Sledge Fortress 2 (SlEEp): Silver Pines, TF2 Classic` | `TF2 Grand Theft Fortress 2 (SlEEp): GTA 6 Drama, TF2 Classic & Silver Pines` |
| Chars | 56 | 75 |
| First 60 | complete title | `TF2 Grand Theft Fortress 2 (SlEEp): GTA 6 Drama, TF2 Classic` |
| Bet | niche-first: the TF2 / Silver Pines viewer stays | talk-first: GTA 6 Drama pulls a wider crowd |
| Wins when | the click should match the stream | the GTA 6 talk is the main draw and the open experiment is worth running |

**Recommendation: A.** It is fully visible on mobile, names the three games that
actually played, and keeps GTA 6 in the hook where `talk` is unambiguous. It does
not promise GTA gameplay.

**B is a test, not a default.** The playbook experiment — "GTA 6 Drama in the
title pulls talk-seekers without a gameplay bounce" — is still OPEN. One stream
cannot convict it.

### 2.2 Description — paste-ready for Option A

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

Counted: **949 chars**. First 150: full title, full route, and `GTA 6 drama tal`.
The game names are not cut.

If Option B is chosen, line 1 becomes B and the hook's first sentence must fit 73
chars. Use:

```text
Three games, one sledge: TF2, TF2 Classic, then Silver Pines.
```

That is 63 chars; the snippet has 10 chars left for the next clause.

### 2.3 Tags — paste-ready

```text
drewdj4,sleep night show,tf2,team fortress 2,tf2 classified,tf2 classic,tf2 funny moments,silver pines,metroidvania,survival horror,indie horror,horror games,scary games,funny gaming,funny moments,comedy,troll show,variety streamer,livestream,late night gaming,song requests,music requests,video requests,old head internet,internet culture,memes,dank memes,slavic gamer,sfm,tf2 vod,God,Loves,OG,tf2 classic gameplay,silver pines gameplay
```

**35 tags / 437 raw / Studio estimate 481–498.** If Studio reads over 500, cut
`God,Loves,OG` first (set dressing), then `comedy`, then `dank memes`; do not cut
a game that played to keep a show tag. Re-read the field's own counter.

### 2.4 Hashtags — Mode B

```text
#drewdj4 #sleepnightshow #TF2 #TF2Classic #SilverPines
```

5 total. `#TF2` becomes the third visible slot. This is the D-004 / O-001 bet, not
a proven win. If the house mode stays A, swap the last line to the 15-hashtag
block and keep the rest of the package.

### 2.5 Category

**Team Fortress 2** for the TF2 block. If Silver Pines runs long, switch the
category at the segment break and say it in chat. Do not change it mid-match.

### 2.6 Thumbnail brief

| Field | Value |
|---|---|
| Focal element | the sledge mid-swing, or Drew's face at the moment of the bit |
| Text | `CHURCH HILL` (2 words) — the title already says Sledge / Silver Pines |
| Brand | small `(SlEEp)` mark, corner |
| Promise | the Silver Pines sledge segment; no GTA 6 gameplay on the image |
| 120 px test | the sledge silhouette and `CHURCH HILL` still read |
| Banned | raw save menu, tiny text, red circles, arrows at nothing, fake UI |

### 2.7 Chat pin

```text
Sledge, salt, or GTA 6 drama — pick one.
```

No link. A real question, answerable in three words, in persona voice.

### 2.8 Post-stream

Add 3–5 real chapters above `GOD BLESS`, change the hook to past tense, keep the
title, keep the hashtag mode, add the playlist and end screen, pin a question,
cut three Shorts, then add the `data/vods.csv` row. Full sequence:
`MASTER-TEMPLATE-LIVE.md` §8.

---

## 3. Why this beats what is live

| Element | Live now | Proposed | What moves |
|---|---|---|---|
| Title | 19-char placeholder `Fortress 2 (SlEEp)` | 56-char A, fully visible, matches line 1 | Search and browse clarity |
| Description | 1,088, past tense, `This stream never happened`, first 150 cuts a game name | 949, present tense, full route in the first 150, no fake disclaimer | Snippet click and live retention |
| Tags | 37 / 446, 4 ghosts, Studio 491–508 | 35 / 437, 0 ghosts, Studio 481–498 | Removes wrong-audience pulls and the over-500 risk |
| Hashtags | 15, brand-first; games in seats 13–15 | 5, `#TF2` in the visible third slot | One game gets the visible slot |
| Category | empty | Team Fortress 2 | Game browse |
| Chat | no question | one pinned question | Chat participation |
| Thumbnail | not visible | brief, custom image | CTR |

The order matters: category and thumbnail are the reach levers. Tags are last.

---

## 4. Risks

- **Mode B is not proven.** D-004 / O-001 is open; Mode A is what shipped. This
  is a small-channel bet, not a result. Log it if it runs.
- **GTA 6 is a different audience.** Option A keeps it in the hook; Option B
  tests it in the title. One stream is weather, not a pattern.
- **Tag counter.** 437 raw estimates 481–498; 440 raw has read 490. If Studio
  reads over 500, cut `God,Loves,OG` first and re-read. CANON §6d's order puts
  the gameplay tags first; that conflicts with the "never cut a game that played"
  rule. Flag it.
- **The games are from the pasted base, not a fresh rundown.** If tonight is not
  TF2 -> TF2 Classic -> Silver Pines -> GTA 6 talk, replace the game names before
  Go Live. A pasted game that is not on tonight is a ghost.
- **The GTA 6 talk must happen.** If it is not planned, remove it from the hook
  and the title. Do not promise a segment the stream does not cash.
- **No chapters yet.** Do not invent stamps to fill the block. Add them after the
  stream.
- **The thumbnail is a brief, not an image.** No claim it exists.

---

## 5. Apply

```text
APPLY LIVE: category / title A / description / tags / hashtags / thumbnail brief / pinned chat
```

or

```text
APPLY LIVE: title B / description / tags / hashtags / thumbnail brief / pinned chat
```

Partial approval applies only the named fields.

---

## 6. Verification plan — only after a real apply

```text
VERIFY — LIVE SETUP 2026-12-02
TITLE       PASS / FAIL — re-read: "{{exact value}}" ({{n}} chars)
DESCRIPTION PASS / FAIL — re-read: "{{first 150}}..." ({{n}} chars)
TAGS        PASS / FAIL — re-read: {{n}}/500
HASHTAGS    PASS / FAIL — re-read: {{n}}
CATEGORY    PASS / FAIL — re-read: {{category}}
VISIBILITY  PASS / FAIL — {{Public / other}}
THUMBNAIL   PASS / FAIL — {{custom image / default frame}}
CHAT PIN    PASS / FAIL — {{question, no link}}
SCREENSHOT  {{path}}
```

A save is not a verify. Reload, then read the field.

---

## 7. What was not done

- No live field edited.
- No thumbnail generated.
- No chapters written; the stream has not run.
- No CSV row; this is not a VOD yet.
- No `VERIFY`; nothing was applied.

The package file is `data/package-live.example.json`; it passes
`python tools/check_package.py data/package-live.example.json` with 0 errors and
0 warnings. The reusable builder is `MASTER-TEMPLATE-LIVE.md`.
