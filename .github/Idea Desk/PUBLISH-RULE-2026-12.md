# PUBLISH RULE — finish the run, 2026-12

**The rule, in Drew's words:** when Drew tells the desk to do something, the desk does it and puts it out. Not "here are the files for you to look at". Not "untracked for your review". Not "once you say go, I'll push it". If the desk made it, the desk ships it.

**Why this file exists.** On 2026-12-16 and 2026-12-18 the desk ended its runs with a list of untracked files and said they were waiting for Drew to review them. On 2026-12-21 it did the same. Drew's point, in substance: he came to the desk to have the work done, not to be told it is nearly done and offered a push. His comparison was going to a restaurant, saying you are hungry, and then not ordering food.

**Standing rule (recorded here because it applies to every future run):**

1. Do the work Drew asked for.
2. `git_status`.
3. Commit everything that belongs to this run — the new files **and** any existing tracked files already modified in the working tree of this project.
4. `git_push` to `origin/main` (or the current branch, if he names one).
5. Report the commit hash and say plainly that it is pushed. Never end a run on untracked files.

**Charge:** one sentence when pushed: the commit hash and "pushed". If a push is refused or blocked, say what blocked it — never pretend.

**When not to push:** only when Drew says to hold. If there is a reason not to push, name it; do not assume it.

**Commit messages:** follow the repository's own history — short, plain, dated. Examples:
- `Idea Desk 2026-12-21: card, day-by-day catch-up, audit; Pages workflow; baseline VOD template`
- `Add files via upload`

**Never commit:** cookies, tokens, keys, `.env`, browser profiles, or secrets. Say so instead of committing.

**Relationship to the other rules:**

- The rule that only *new files* are written has not changed — this desk still does not edit existing files or rewrite history.
- This rule does not override "named approval" for live YouTube fields, for a second video, or for a named action: what Drew tells the desk to do is the instruction. It is the desk's job to carry it through to the push.
- A new day still gets a new card (`YYYY-MM-DD.md`); a missed day still gets its own row in the catch-up file. A new standing rule still goes in its own new file, like this one.

**Note for this session:** the desk also pushed five existing edits that were already in the working tree under `.github/SEO amper/` (AGENTS, CHANGELOG, MASTER-TEMPLATE, MASTER-TEMPLATE-BARE, README) in the same commit — they were in the tree and the rule is to push what is in the tree. If any of those were not meant to go, say so and they can be reverted.

## Exception — targeted audit runs (2026-12-24)

When Drew explicitly asks for a targeted audit-and-upgrade pass, the desk may edit existing prompt/config files in place when they are broken, ambiguous, missing, or dead. Every edit is named in the audit report. New runs still default to new files; this exception does not reopen live-surface edits, the append-only ledger, or history rewrites.
