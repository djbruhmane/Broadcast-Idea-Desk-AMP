# MASTER TEMPLATE — (SlEEp) Night Show VOD package

**Version:** v3.1 · 2026-12-01
**Supersedes:** the per-night `*LOCKED.txt` copy-paste method.
**Use with:** `CANON.md` (immutable) and `tools/check_package.py` (counts).
**Baseline VOD:** stream over, night not written yet? Begin at
`MASTER-TEMPLATE-BARE.md` — fixed furniture and fill slots, 12 hashtags, 20/24-tag
base — then come back here for the counted budgets once the night is filled.

**Streaming now?** Start at `MASTER-TEMPLATE-LIVE.md` — final title and category
before Go Live, no chapters until the stream ends — then come back here to
convert the page into the VOD.

Copy this file to `proposals/YYYY-MM-DD-<video-id>.md`, fill every `{{ }}`,
delete the instruction lines, run the checker, then request named approval.
Nothing here is applied until a `VERIFY` block exists in `audits/`.

---

## STEP 0 — Inputs (fill before you write a word of copy)

No guessing. If a field is unknown, write `UNKNOWN` and say what would resolve
it.

| Input | Value |
|---|---|
| Video ID | `{{video_id}}` |
| Publish date / time | `{{YYYY-MM-DD HH:MM TZ}}` |
| VOD length | `{{H:MM:SS}}` |
| Night / theme name | `{{theme}}` (e.g. Blue Season, Grand Theft, Salty) |
| Games actually played, in order | `{{game_1}}` → `{{game_2}}` → `{{game_3}}` |
| Reaction / watch-along segment | `{{none / title + part + act + exact start}}` |
| Silver Pines area / progress | `{{area, boss, next stream}}` |
| Captions available? | `{{n tracks / 0 tracks}}` |
| Transcript lines worth stealing | `{{quote + timestamp / none}}` |
| Current title + chars | `{{live title}}` ({{n}}) |
| Current thumbnail | `{{what it shows / save menu / none}}` |
| Current description chars | `{{n}}` |
| Current tags raw / Studio | `{{n raw}} / {{n Studio}}` |
| Current hashtags | `{{n}} — {{list}}` |
| Current chapters | `{{n}} — {{stamps}}` |
| Current metrics (age < 7 days?) | `{{views · impr · CTR · AVD · % viewed}}` |
| Channel tier | `{{T1–T4, read this session}}` |

**Rules that fire here**

- VOD under 7 days old: no performance verdict on title, thumbnail, or format.
- 0 captions: no transcript quote, no "best line", no ghost-check from a segment
  you cannot read.
- `UNKNOWN` is allowed. An invented stamp is not.

---

## STEP 1 — Title

### 1a. House formula

```text
TF2 {{theme}} Fortress 2 (SlEEp): {{games / hook}}
```

### 1b. Constraints

- ≤ **100 characters**, counted by the checker.
- First **60** characters contain `TF2` + `(SlEEp)` + a game or the hook.
- One colon. No hashtag. No emoji. No ALL-CAPS chain.
- Name every game that matters. Do not repeat a game name.
- The promise must be cashed by the video.

### 1c. Build two options, different bets

| | Option A (lead) | Option B (alternate) |
|---|---|---|
| Title | `{{title_a}}` | `{{title_b}}` |
| Chars | `{{n}}` | `{{n}}` |
| First 60 | `{{first_60_a}}` | `{{first_60_b}}` |
| Bet | `{{curiosity / search / reaction / number}}` | `{{the other bet}}` |
| Wins when | `{{condition}}` | `{{condition}}` |

### 1d. Six shapes — pick the one that fits the footage

| Shape | Pattern | Use when |
|---|---|---|
| Curiosity gap | `…: Inside the {{payoff}} at Last` | A named payoff the audience wants |
| Number | `…: {{n}} Games and the {{thing}}` | Multi-game night, clear count |
| How-I | `…: How We Made It Through {{thing}}` | Survival / challenge segment |
| Mistake | `…: The {{thing}} Ate Our Run (Again)` | A genuine failure on camera |
| Transformation | `…: From {{start}} to {{end}}` | Continuity between two VODs |
| Versus | `…: {{game}} vs the {{thing}}` | Two games/segments compared |

If the best line is something Drew actually said, use his line. The best title
is usually already in the VOD.

---

## STEP 2 — Description

### 2a. Block order — do not reorder

```text
{{chosen title, character for character}}

{{hook — 2–4 sentences: games, what happened, persona voice}}

{{next-stream / event line, optional}}

{{chapters}}

GOD BLESS
SUB: https://www.youtube.com/channel/UCOO1k_PDmTEQT6TGnuIFuDA?sub_confirmation=1
TIP: https://streamelements.com/drewdj45/tip
CHECK OUT MY TWITCH: https://www.twitch.tv/drewdj4

AYO YO YO! We got a Point System set up in chat for anyone to have fun with and interact with the stream. You gain a point every minute you watch as long as you are subbed, liked, and are engaging with the stream!!!
**Need the full list in chat?** Type !Command or !C anytime.

https://djbruhmane.github.io/

**TL;DR:** Watch, chat, earn points, spend 'em on chaos, show control. Have fun with it, that's what we're here for. 🎉

{{hashtag block — last line, nothing after it}}
```

### 2b. The 150-character snippet — do the math

YouTube shows roughly the **first 150 characters** of the description. The title
line sits inside that budget. So:

```text
visible snippet = title line ({{n}} chars) + blank line + first (150 − {{n}} − 2) chars of the hook
```

Write the hook so its **first 60–75 characters** still make sense alone. Example:
a 75-char title leaves 73 chars of hook visible — about one clause. Put the
primary game and the promise in that clause.

A standalone 150-char "hook" only works if it is the *first* line, which breaks
the immutable title-line-first order. Treat the 150-char block as the hook
*paragraph*, not as what the viewer sees.

### 2c. Hook rules

- Primary keyword in the first sentence.
- Games named exactly as they appear in titles/tags.
- Describe what actually happened: game, map, class, area, bit.
- Persona voice, not keyword list.
- No "in this video we", no "welcome back", no housekeeping.
- `spread us around like some butter` is allowed as the share CTA. It is canon;
  it is also optional, so flag it if you add it to a block where it is new.

### 2d. Length

≤ **5,000**. Working range from applied VODs: **1,176–1,446**. A 900-char
description is usually a missing title line or missing chapters, not brevity.

---

## STEP 3 — Tags

### 3a. Assemble

```text
{{stable keepers — see CANON 6b}}
{{3–6 seats for THIS VOD}}
```

Paste tight — **no spaces after commas**. Duplicates are a defect.

### 3b. Budget

| Check | Value |
|---|---|
| Tag count | `{{n}}` (target 34–37) |
| Raw chars | `{{n}}` (target 410–447) |
| Studio estimate | `{{raw × 1.10–1.14}}` |
| Studio actual (must re-read) | `{{n}}/500` |

If raw > 447, cut in the CANON 6d order before touching a relevant game tag.
If Studio reads > 500, cut again; do not save and hope.

### 3c. Verdicts

For every tag you add or remove, one verdict:

`KEEP` · `TRIM` · `WRONG-AUDIENCE` · `GHOST` · `SIZE MISMATCH` · `CEILING-DUP`

| Action | Tag | Verdict | Why |
|---|---|---|---|
| − remove | `{{tag}}` | `{{GHOST}}` | `{{no such segment in this VOD}}` |
| − remove | `{{tag}}` | `{{TRIM}}` | `{{no demand / budget}}` |
| + add | `{{tag}}` | `{{KEEP}}` | `{{real game / autocomplete cluster}}` |

Ghosts and wrong-audience magnets come out first. A merely old tag that is still
relevant stays.

---

## STEP 4 — Hashtags

Pick **one mode** and say which:

### Mode A — house default

```text
#drewdj4 #sleepnightshow #trollshow #comedyshow #funnygaming #gamingmemes #videorequests #musicrequests #songrequests #varietystreamer #internetculture #latenightgaming {{#game1 #game2 #game3}}
```

Count: 15 = core 12 + 3 seats. First three locked. Hard cap 15.

### Mode B — SOUL v3

```text
#drewdj4 #sleepnightshow {{#game1 #game2 #game3}}
```

Count: 3–5, niche-first. State the conflict with the house lock out loud.

**Both modes:** no `#SlEEp`, no second brand hashtag, no game that was not
played, no hashtags in the title or tags field, never 16+.

---

## STEP 5 — Chapters

```text
00:00 TUNE
{{HH:MM:SS}} {{what happened}}
{{HH:MM:SS}} {{what happened}}
{{HH:MM:SS}} {{what happened}}
```

| Check | Pass condition |
|---|---|
| Count | 3–5 (6 at an event) |
| Start | `00:00 TUNE` |
| Format | zero-padded `HH:MM:SS` |
| Order | ascending, ≥10 s apart |
| Labels | real, not placeholders |
| Stamps | read or supplied — never invented |

If a segment's stamp is unknown, merge it into the previous chapter and say so.
A wrong boundary is worse than a merged block.

---

## STEP 6 — Thumbnail brief (build separately)

| Field | Value |
|---|---|
| Focal element | `{{one subject — character, sledge, boss, object}}` |
| Text | `{{≤4 words}}` — must NOT repeat the title |
| Brand | small `(SlEEp)` mark, corner |
| Promise | `{{what the click buys}}` — same video, no fake gameplay |
| 120 px test | `{{what still reads}}` |
| Banned | raw menu, tiny text, red circles, arrows at nothing, fake UI |

The thumbnail should **complete** the title, not repeat it. Title says "Sewers";
thumbnail says "SLEDGE TIME", not "Silver Pines Sewers".

---

## STEP 7 — Pinned comment

```text
{{a real question the video raises, answerable in three words, persona voice}}
```

- No link. A link-only pin reads as spam and kills the reply thread.
- Refresh within 7 days of publish.
- If the honest pin is a link, don't pin anything.

---

## STEP 8 — Playlist and end screen

| Surface | Proposal | Why |
|---|---|---|
| Playlist | `{{series playlist, newest first}}` | `{{the binge reason}}` |
| End screen | `{{video id + title}}` + Subscribe | `{{the continuation a viewer wants}}` |

A playlist with three videos is not a funnel. Don't route to it. While the
library is small: one next video + subscribe.

---

## STEP 9 — Evidence and risks

```text
EVIDENCE
  Live fields ......... {{what you read, where, timestamp}}
  Autocomplete ........ {{query → cluster, date}}
  Captions ............ {{n tracks}}
  Thumbnail ........... {{what the maxres frame shows}}
  House pattern ....... {{which prior VOD proves it}}

RISKS
  - {{risk}} → {{mitigation / the metric that would reverse it}}
  - {{doctrine conflict, if any}} → {{Drew's call}}
  - {{tag counter risk}} → {{drop order}}
```

Label every claim `VERIFIED` (read this session) or `ASSUMED` (inference).
Numbers without a source are banned.

---

## STEP 10 — Apply and verify

Approval must name the **video** and the **exact fields**. Partial approval
applies only the named fields.

```text
APPLY: title A / title B / description / tags / hashtags / chapters / all
```

Apply order: **title → description → tags → hashtags → chapters → save → reload
→ verify.** Copy the VERIFY block from `templates/REPORTS.md`, paste it into
`audits/YYYY-MM-DD-<video-id>.md`, then add the CSV row.

If a re-read mismatches: report FAIL for that field, show the diff, do not retry
destructive actions.

---

## STEP 11 — Outcome loop

| When | Read | Write |
|---|---|---|
| +7 days | CTR, impressions, AVD, % viewed vs channel median | `Outcome` in the audit file |
| +14 days | same + traffic sources | decay decision |
| +28 days | same + retention curve | `Learning` line + PLAYBOOK row if it earned one |

A change with no outcome read was decoration, not an experiment.

---

## Appendix A — worked example (PROPOSAL, not applied)

`i-cLHOfiWmI` · published 2026-11-18 · 8:04:05 · read 2026-11-21 07:19 EST.
This is the correct shape of a filled package. It is **not** evidence that
anything was applied.

**Inputs:** TF2 → TF2 Classic → Silver Pines (Church Hill); GTA 6 drama talk;
0 captions; raw save-menu thumbnail; live title 30 chars.

**Title A (75):**

```text
TF2 Grand Theft Fortress 2 (SlEEp): GTA 6 Drama, TF2 Classic & Silver Pines
```

First 60: `TF2 Grand Theft Fortress 2 (SlEEp): GTA 6 Drama, TF2 Classic`

**Description (1,282 chars as stored in `data/package.example.json`):**

```text
TF2 Grand Theft Fortress 2 (SlEEp): GTA 6 Drama, TF2 Classic & Silver Pines

GTA 6 drama, a salty TF2 Classic session, and Silver Pines Church Hill sledge time. Eight hours of rants, trolling, and chat chaos.

TF2 opens the night, then TF2 Classic turns the salt up. Silver Pines closes it at Church Hill — survival horror metroidvania, sledge in hand. Somewhere in there we got into the new GTA 6 drama and we had opinions. If the night hits, spread us around like some butter.

00:00:00 TUNE
00:05:56 TF2 TIME (CASUAL CHAOS)
02:42:22 TF2 CLASSIC: SALTY SESSION
04:37:03 SILVER PINES: CHURCH HILL SLEDGE TIME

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

**Tags (35 / 437 raw; Studio ~487):**

```text
drewdj4,sleep night show,tf2,team fortress 2,tf2 classified,tf2 classic,tf2 funny moments,silver pines,metroidvania,survival horror,indie horror,horror games,scary games,funny gaming,funny moments,comedy,troll show,variety streamer,livestream,late night gaming,song requests,music requests,video requests,old head internet,internet culture,memes,dank memes,slavic gamer,sfm,tf2 vod,God,Loves,OG,silver pines gameplay,tf2 classic gameplay
```

**Ghosts removed:** `tf2 horror`, `don't join team red`, `tf2 sfm horror` — no
DJTR/SFM segment.

**Hashtags:** Mode B, 5. Conflict with the 15-hashtag lock flagged.

**Chapters:** 4, all parsing, labels fixed, stamps untouched. GTA segment has no
stamp — do not invent one.

**Thumbnail:** Church Hill sledge frame, text `SLEDGE TIME`, small `(SlEEp)`
mark. No "GTA 6" on the image.

**Pinned:** `Chat, settle it — GTA 6 drama, TF2 Classic salt, or the sledge? Three words, go.`

---

## Appendix B — pre-paste checklist

- [ ] Title ≤100; first 60 has `TF2` + `(SlEEp)` + game/hook
- [ ] Description line 1 equals the title exactly
- [ ] Description block order matches CANON §3
- [ ] Links are byte-exact; tip ends `45`
- [ ] Point block and TL;DR are verbatim
- [ ] Chapters: 3–5, `00:00 TUNE`, ascending, zero-padded, no invented stamps
- [ ] Tags: no spaces after commas, no duplicates, raw 410–447, Studio ≤500
- [ ] Hashtags: one mode, 15 or 3–5, no `#SlEEp`, no unplayed game
- [ ] Thumbnail brief passes the 120 px test and does not repeat the title
- [ ] Pinned comment is a real question, no link
- [ ] Every number is read this session; every claim is `VERIFIED`/`ASSUMED`
- [ ] Approval names the video and the exact fields
- [ ] `check_package.py` exits 0
