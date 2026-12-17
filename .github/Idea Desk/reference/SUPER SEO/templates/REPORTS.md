# REPORTS — output contracts

Copy the block, fill it, do not redesign it. These shapes exist so two sessions
produce comparable numbers.

---

## 0. Proposal header (every unapplied package)

```text
PROPOSAL ONLY — {{YYYY-MM-DD}} — (SlEEp) NIGHT SHOW — {{video_id}}
Status: NOT APPLIED. No Studio field edited. Read {{YYYY-MM-DD HH:MM TZ}}.
Source: {{live page / Drew rundown / Studio / captions}}
VERIFIED: {{what was actually read this session}}
ASSUMED: {{what is inference, and what would prove it}}
```

If anything gets applied, the header changes to `APPLIED — <timestamp>` **and** a
VERIFY block is pasted below it. Never leave a false status line.

---

## 1. Per-upload review (the default, every upload)

```text
UPLOAD REVIEW — {{title}} ({{video_id}}, {{publish date}})
Read {{date/time}} · Tier {{T1-T4}} · Metadata {{n}}/100 → proposed {{n}}/100
Working: Title {{n}}/30 · Desc {{n}}/25 · Chap {{n}}/20 · Tags {{n}}/15 · Hash {{n}}/10

ELEMENT SCORES (0-10)
  Title            {{n}}  {{what it is / what it costs}}
  Thumbnail        {{n}}  {{or ⚠️ not provided}}
  Description      {{n}}  {{one line}}
  Tags             {{n}}  {{n}}/500 chars, {{n}} verdicts below}}
  Hashtags         {{n}}  {{n}} tags}}
  Chapters         {{n}}  {{valid / invalid: reason}}
  Pinned comment   {{n}}  {{or none}}
  Playlist         {{n}}  {{where it sits, or nowhere}}
  End screen       {{n}}  {{what it routes to}}

TOP 3 FIXES — ranked by impact, not tidiness
1. {{element}} — {{now}} → {{becomes}}. Moves: {{metric}}
2. {{element}} — ...
3. {{element}} — ...
BELOW THE LINE: {{one clause each, and why it waits}}

TAG AUDIT: KEEP {{n}} · TRIM {{n}} · WRONG-AUDIENCE {{n}} · GHOST {{n}} · SIZE-MISMATCH {{n}}
  remove: {{exact tags}} — {{verdict}} — {{why}}
  add:    {{exact tags}}

AMPED PACKAGE — {{only the elements you are touching, in §2}}
PERSONA CHECK — {{any line that pushes the character, and the tradeoff}}
```

**Score anchors:** 10 = would be top of niche at this size; 7 = competent, one
clear improvement; 4 = actively costing clicks/watch time; 1 = working against
the video.

**Impact formula:** `(impressions it can change) × (how far off it is) ÷ (effort)`.
Ties go to a live promise (title, thumbnail, first frame) over housekeeping.

---

## 2. AMPED PACKAGE (only the elements being changed)

```text
AMPED PACKAGE — {{title}} ({{video_id}})
Read {{date/time}} · Score {{before}}/100 → {{after}}/100
  (Title {{n}}/30 · Desc {{n}}/25 · Chap {{n}}/20 · Tags {{n}}/15 · Hash {{n}}/10)

TITLE (≤100; hook + games inside the first 60)
Current  ({{n}}): {{...}}
Option A ({{n}}): {{...}}
  Why A: {{what it fixes, why it sounds native}}
Option B ({{n}}): {{...}}
  Why B: {{the different bet, when it wins}}

DESCRIPTION (≤5,000; first 150 is the snippet)
Current ({{n}}) → Proposed ({{n}})
{{full paste-ready copy, blocks in house order}}

TAGS
Current {{n}} raw / Studio {{n}} → Proposed {{n}} raw / Studio ~{{n}}
+ add: {{...}}
- remove: {{...}}

HASHTAGS {{current}} → {{proposed}} (Mode A 15 / Mode B 3–5)
CHAPTERS [{{valid / invalid: reason}}]
LINKS [{{exact / mismatch}}]
RISKS {{...}}

APPLY: title A / title B / description / tags / hashtags / chapters / all
```

---

## 3. VERIFY (after any apply)

```text
VERIFY — {{video_id}}
TITLE       PASS / FAIL — re-read: "{{exact value}}" ({{n}} chars)
DESCRIPTION PASS / FAIL — re-read: "{{first 150 chars}}..." ({{n}} chars)
TAGS        PASS / FAIL — re-read: {{n}}/500
HASHTAGS    PASS / FAIL — re-read: {{n}}
CHAPTERS    PASS / FAIL — {{reason}}
LINKS       PASS / FAIL — {{reason}}
SCREENSHOT  {{path}}
AUDIT FILE  {{path}}
CSV ROW     {{added / updated}}
```

A save is not a verify. Reload, then read the field.

---

## 4. Weekly audit

```text
WEEKLY AUDIT — week of {{date}}
CHANNEL RECORD  {{tier, subs, last-10 CTR/AVD, top 3 traffic}}
HEALTH          {{the one number you would defend in an argument this week}}
WINS            {{what moved, with the number}}
CONCERNS        {{what didn't move, with the number. Worst first.}}
TOP 3 PRIORITIES {{impact-ranked, same rule as above}}
DECAY           {{videos 14-90 days old that need a refresh, or "none"}}
OPEN EXPERIMENTS {{what is running, what it needs to conclude}}
MEMORY          {{lines written to MEMORY/PLAYBOOK/REJECTED, or "no signal yet"}}
```

---

## 5. Growth briefing (monthly)

```text
GROWTH BRIEFING — {{month}}
PERFORMANCE READ  {{≤150 words: what the data says about the ceiling,
                   and whether the ceiling moved}}
3 IDEAS
  1. ACQUISITION — {{name}} · hook: "{{line}}" · format {{n}},{{series/one-off}}
     · rung {{T}} · cost {{hours}} · 14-day read: {{the number}}
  2. RETENTION   — {{same fields}}
  3. {{ACQ or RET}} — {{same fields}}
1 EXPERIMENT
  Hypothesis {{what you believe and why}} · variable {{the single thing that changes}}
  · metric {{one}} · floor {{impressions/days}} · stop rule {{when to kill it}}
  · log {{PLAYBOOK.md row}}
PLAYBOOK DELTA — {{what this month proved · retired · reversed}}
DEEP-DIVE      — {{the one structural decision for the next 90 days, and the tradeoff}}
```

An idea is not an idea until it has all six: title shape/hook, format, persona
fit, size rung, cost in hours, and a 14-day read.

---

## 6. Audit file (one per applied change)

```text
# {{video_id}} — {{publish date}}
Read {{date/time}} · Score {{before}} → {{after}}

## Found
{{current fields: scores, the two or three things actually wrong}}

## Proposed
{{the amp; which option Drew took, if he has}}

## Applied and verified
{{VERIFY block, pasted as it ran}}

## Outcome
{{filled at the 7-28 day read: CTR/AVD before and after, or "no data yet"}}

## Learning
{{one line, or "no signal yet"}}
```
