# PRESHOW — EVENT / DROP NIGHTS · (SlEEp) Night Show

**Version:** v1.0-event · 2026-12-23
**Use when:** tonight's live page is built around a time-limited game event or a
platform drop campaign — Rustmas, Smissmas, a Twitch/Kick watch-time campaign, a
new update.
**Use with:** `MASTER-TEMPLATE-LIVE.md` owns the live-page rules. This file is the
event/drop add-on. `CANON.md` wins every disagreement.
**No chapters before the stream ends.** This is a pre-show page, not a VOD.
**Worked example:** `proposals/2026-12-23-live-setup-rustmas.md`.

---

## 1. Verify the event before writing a line

Do not write an event date, drop window, reward, or "last chance" from memory or
from a search summary. Open the official page first.

| Fact | Where it has to come from |
|---|---|
| Event name and spelling | official game devblog / Steam news, dated |
| Start and end | official page, with timezone; never guess |
| What happens in-game | official page — presents, stockings, calendar, loot, map, etc. |
| Drops: platform + rule | official drops page. Say which platform. Twitch/Kick watch time does not count on YouTube. |
| Tonight's game(s) | Drew's rundown or the last live page's "coming up" line — never assumed |
| Chat layer | only what the last live page or rundown says is actually running |
| Next stream date/time | only if real; omit the line otherwise |

`OBSERVED` from a search result is not enough for a live page. Open the official
page and label the fact `VERIFIED` in the proposal. If it is not verified, leave
it out.

---

## 2. The event hook — four sentences, in this order

1. **Promise** — `{{EVENT NAME}} has landed in {{GAME}}: {{EVENT DETAIL}}, {{what the viewer gets}}.`
   It must fit the visible snippet: `150 − title_chars − 2`. Put the game and the
   event in this sentence. Do not spend it on vibes.
2. **Room** — one line in the show's voice. No housekeeping, no fake catchphrase.
3. **Event + drops** — the official window, the in-game thing, and the platform
   where drops count. "On Twitch and Kick" is honest; "everyone watching gets
   drops" is not when YouTube watch time does not count.
4. **Chat layer + greeting** — what is running tonight, then the seasonal line.
   If the title says "Casino", call it play-money in the hook. No fake deadline.

**Rules**

- Present tense. No "welcome back", no "we're live", no "in this video", no
  `This stream never happened`.
- No event date, drop rule, or reward without an official read.
- No expired event. If the event has ended, remove its sentence and its tags.
- No game that is not in tonight's rundown.
- Four sentences is the ceiling. The first sentence is the 150-snippet promise;
  the rest is room and detail.

---

## 3. Title

Funky-name-first is current (D-015). Two shapes:

```text
{{SHOW NAME}} Fortress 2 (SlEEp): {{EVENT / DROPS / HOOK}}

{{EVENT NAME}} Fortress 2 (SlEEp): {{GAME / EVENT / DROPS}}
```

- **≤ 100 characters**, counted. First **60** ends on a word boundary and carries
  the game plus the event.
- `Fortress 2 (SlEEp)` before the colon. Exactly one colon. No `#`, emoji,
  ALL-CAPS chain, double space, or duplicate.
- A funky title that gets cut mid-word at 60 loses to a clean search-first title.
- Build two options:
  - **A** — funky name + click. Recommended when A is fully visible in the first
    60 and still names the game/event.
  - **B** — search-first. The alternate bet; use when the event name and game
    need to lead.
- No promise the stream does not cash. No "LIVE" unless the stream is live. No
  expired event.

---

## 4. Live description skeleton — no chapters

```text
{{TITLE — exactly the live title, character for character}}

{{HOOK — four sentences above, present tense}}

{{SEASONAL SIGN-OFF — current live line, e.g. 🎄 Smissmas is live. Whatever you do, do it great. Delete when stale}}

GOD BLESS
SUB: https://www.youtube.com/channel/UCOO1k_PDmTEQT6TGnuIFuDA?sub_confirmation=1
TIP: https://streamelements.com/drewdj45/tip
CHECK OUT MY TWITCH: https://www.twitch.tv/drewdj4
REDEEMER: https://djbruhmane.github.io/
AYO YO YO! We got a Point System set up in chat for anyone to have fun with and interact with the stream. You gain a point every minute you watch as long as you are subbed, liked, and are engaging with the stream!!!
**Need the full list in chat?** Type !Command or !C anytime.
**TL;DR:** Watch, chat, earn points, spend 'em on chaos, show control. Have fun with it, that's what we're here for. 🎉

{{HASHTAGS — one mode, last line, nothing after it}}
```

- **No chapters.** Add 3–5 real stamp chapters after the stream ends.
- Line 1 equals the title **character for character**.
- Everything from `GOD BLESS` through `TL;DR` is verbatim canon. Paste it; never
  retype it. Tip ends `45`. Four URLs exact.
- New page: double-asterisk form above. Editing an existing page: preserve its
  form (D-016).
- No next-live line unless the date and time are real.
- Keep the live page lean. If it climbs past the VOD band, cut event detail —
  never the fixed block.

---

## 5. Hashtags — pick one mode

- **Mode A, default:** 12 core + up to 3 game/event seats = 12–15, last line.
- **Mode B, reach switch:** `#drewdj4 #sleepnightshow` + 1–3 game/event tags =
  3–5. The third slot is then the game.
- On an event night, Mode B is the reach bet because the game/event gets the
  visible third slot. It is still D-004 / O-001, Drew's call. Pick one, say
  which, never blend. Log it if you run B.
- No hashtag for a game that did not play, no expired event hashtag, no hashtag
  that implies a drop platform the page does not deliver, no `#SlEEp`, no 16+.
- Hashtags are the last line. Never in the title or tags field.

---

## 6. Tags

- Start from `MASTER-TEMPLATE-BARE.md` §7 Tier 1: **20 show tags / 237 raw**.
- Append the TF2 spine (`tf2,team fortress 2,tf2 funny moments,tf2 vod`) only
  when TF2 actually played.
- Event/game seats: 2–4 per game/event that is actually on the page. Use exact
  official names and the current year. Seasonal tags are timed seats, not
  keepers; they become GHOSTs the day the event ends.
- Chat-layer seats: only features the live page or rundown says are running
  (`chat games`, `play money casino`, `fishing minigame`, etc.). No invented
  feature label.
- Working band: **34–37 tags / 410–447 raw / Studio ≤ 500**. A 34-tag, ~430-raw
  set is safer than a 37-tag set that estimates over 500.
- No game played? No game tag. No event live? No event tag. No 43/492 bank.
- If Studio's own counter reads over 500, cut set dressing first (`God,Loves,OG`
  → `comedy` → `dank memes`); never cut a game that played.

---

## 7. Live surfaces

| Surface | Set before Go Live |
|---|---|
| YouTube game/category | the game actually being played tonight, not the brand default |
| Visibility | Public |
| Twitch / Kick | if simulcasting, same game category; confirm drops are enabled so watch time counts where the drops are claimed |
| Chat pin | one real question, answerable in a few words, no link |
| Thumbnail | custom, one focal element, 2–4 words, passes 120 px; completes the title, does not repeat it |
| Chapters | none yet |

---

## 8. Pre-flight checklist

- [ ] Event name, window, rewards and drop platform read on the official page
      this session.
- [ ] Hook's first sentence fits `150 − title_chars − 2`.
- [ ] Title ≤ 100; first 60 ends clean and names the game/event; one colon.
- [ ] Description line 1 equals the title; no chapters; fixed block verbatim.
- [ ] Drop line names the platform where watch time counts.
- [ ] Hashtags one mode, last line; no unplayed game, no expired event tag.
- [ ] Tags 34–37 / 410–447 raw / Studio ≤ 500; every tag true tonight.
- [ ] YouTube game/category, visibility, thumbnail and pin set before Go Live.
- [ ] If simulcasting, Twitch/Kick category set and drops visibly enabled.
- [ ] Anything not verified is omitted or marked `UNKNOWN` — never guessed.
- [ ] Named approval before any live-field edit. After the stream: add real
      chapters, change to past tense, and convert with `MASTER-TEMPLATE-LIVE.md`
      §8.

There is no third state.
