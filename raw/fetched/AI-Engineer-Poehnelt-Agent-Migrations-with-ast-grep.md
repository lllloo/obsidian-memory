---
title: "One Rule, One Throwaway Skill: Agent Migrations with ast-grep — Justin Poehnelt"
description: 用 ast-grep 規則的忽略清單當遷移待辦、搭配用完即丟的 skill，讓 agent 完成 Effect 遷移
created: 2026-12-18
updated: 2026-12-18
source: https://ai.engineer/talks/BLXKd0IUqM8-one-rule-one-throwaway-skill-agent-migrations
published: 2026-12-07
tags:
  - coding-agent
  - skill
---

> [影片](https://www.youtube.com/watch?v=BLXKd0IUqM8)，上架日以台灣時間計。AI Engineer 官方閱讀頁由 defuddle 轉存，導言、第 05 節與 Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-2a22a0bedd02a8eb199e&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Justin Poehnelt’s migration to Effect compiled and passed every existing test while leaving two APIs and a growing collection of hidden failures. A shrinking ast-grep ignore list gave agents a way to finish. A temporary skill taught them what to do at each remaining site.

![](https://i.ytimg.com/vi/BLXKd0IUqM8/hqdefault.jpg)

## Slide chapters

29 slide and demo groups · Timestamps are approximate.

![Opening slide introducing agent migrations to Effect with ast-grep, alongside a live speaker inset.](https://assets.ai.engineer/sites/aiecode2025/sha256/ca725a599301d24f7c00315b794f4ed54a2c2f2a6423ec0e0c1057cb3bad0d1c.webp)

One rule, one throwaway skill 0:48 Justin Poehnelt pairs an ast-grep rule with a throwaway skill to help coding agents migrate code to Effect. He draws on a messy, unfinished migration and his attempts to benchmark which tools and patterns worked.

![Three migration steps recommend choosing one practice, blocking new violations in CI, and using rule matches and a skill to migrate existing code.](https://assets.ai.engineer/sites/aiecode2025/sha256/dd1e1105c12aac3c872d0a7cdf518eb83d453502bc4ca386f60dd9d643bbc184.webp)

Migrate out of the slop 1:13 Once you pick a convention, one rule does two jobs. New matches fail CI, so agents can’t reintroduce the old pattern. Existing matches give agents a migration checklist, and a skill shows how to fix each one.

![An annotated TypeScript getUser function requires a database, returns a user on success, and can fail with UserNotFound or DbError.](https://assets.ai.engineer/sites/aiecode2025/sha256/814e9f8d33f650cca9e40cade313d429a6c83b0a520cc17dbc927d2d9df1defa.webp)

Effect types show errors and dependencies 2:02 A database query can succeed and still find no user. The Effect type for getUser distinguishes that case (UserNotFound) from a failed query (DbError). It also tells callers what they get on success (User) and what they must supply (Database).

![Six bullets describe typed errors and dependencies, interruptible fibers, schema validation, service layers, retry schedules and platform libraries.](https://assets.ai.engineer/sites/aiecode2025/sha256/e38efe6b8b9fc85a4162926a52f1ca26562865f12d86251140ec42798d9519d1.webp)

Effect is the missing standard library 2:49 Effect puts a function’s dependencies and possible errors in its type. For a database call, Layers let you swap in a test service, Schedules let you declare retries and timeouts once, and Fibers let you interrupt the work and clean up.

![Five JavaScript migrations are listed alongside deeply nested callbacks. The final bullet emphasizes moving from TypeScript to Effect.](https://assets.ai.engineer/sites/aiecode2025/sha256/b83f2d7635002701d78ef9f25dae237f39fc3f795db50cbfadbfa61fbf6e5a80.webp)

Effect is the next big JavaScript migration 2:57 Six callbacks into a morning commute, the code logs “should have used promises”. Justin Poehnelt migrated callbacks to promises at Google Maps. He sees a similar migration ahead for TypeScript developers adopting Effect.

![The Effect 3 migration began with server-side leaf packages in a largely agent-written codebase. Modules retained their Promise APIs, and an example prompt asks the agent to preserve the public interface.](https://assets.ai.engineer/sites/aiecode2025/sha256/69b2f467be2647b32d55815b12c6aac0b2644db7d25a30e3728ee4e9b188feb4.webp)

The start of my migration 3:26 Justin Poehnelt started his Effect 3 migration with server-side leaf packages. His shortened prompt pointed the agent to the Effect docs and asked it to preserve the public interface. Each module ended up with both a Promise API and an Effect API.

![Functions had duplicate exports, 264 of 345 calls discarded the original error, and 844 files used one catch-all error class. Fallbacks concealed failures even though compilation and tests passed.](https://assets.ai.engineer/sites/aiecode2025/sha256/ee336bfb760726bd8dbf6d7a76ced3c630d94fc6fbd6932bbbd8a24ea1adf7af.webp)

The mess I ended up with 4:15 Poehnelt’s Effect migration compiled and passed tests even though 264 of 345 calls discarded the original error. One catch-all error class spanned 844 files, and layers of fallbacks left him seeing unexplained nulls when things failed.

![Five steps recommend choosing a pattern, banning the old one, tracking remaining exceptions, teaching the migration through a temporary skill, and documenting the desired end state in a permanent skill.](https://assets.ai.engineer/sites/aiecode2025/sha256/12e3fb505d64f24c422400397ff72f411f0a99cb6ae1fb50b9fc4cecb99f0365.webp)

A better way and how I cleaned up my mess 5:06 Poehnelt bans one old pattern with an ast-grep rule and uses its ignore list as a file-by-file migration checklist. A throwaway skill teaches agents how to make the change. The permanent skill teaches only the new pattern.

![Two rules flag Date.now and Promise.all within Effect generators. New matches fail CI while existing exceptions are tracked. The 27-file list was cleared the same day and the eight-file list in six days.](https://assets.ai.engineer/sites/aiecode2025/sha256/253f026a78123dc7a2c7d733f5aafe16cb5e0774d9057c1b7834814bbd0c87fb.webp)

Rules detect, check and track the migration 5:57 Inside Effect.gen, ast-grep rules fail CI on new uses of Date.now() or Promise.all. Each rule’s ignore list doubles as a migration checklist. The team cleared 27 Date.now() files the same day and 8 Promise.all files in 6 days.

![Two columns compare a permanent skill for designing Effect programs with a temporary skill for migrating one oRPC procedure at a time.](https://assets.ai.engineer/sites/aiecode2025/sha256/ef50a8bd1704ec08d0c8e9e98105e567dd6ce32819eb8618cb0a52337454d6bf.webp)

HumanLayer does the same 7:25 HumanLayer keeps a permanent skill for writing production Effect v4 programs. A separate skill tells the agent to migrate one oRPC procedure at a time from an async handler to Effect. The team can delete that skill once the migration is done.

![Four examples pair permanent coding guidance with rules banning old patterns involving setup failures, error handling, time access and server code.](https://assets.ai.engineer/sites/aiecode2025/sha256/e5ae9d63e653b955c481cbf77add4fcf9d1a695cb145156ef839bd65fedd4cf4.webp)

Skills and rules evolve together 7:47 When Poehnelt catches an agent taking a shortcut, he updates both the permanent skill and the migration skill, then adds a rule to catch it next time. For example, the skill tells agents to get the time from Clock. The rule bans Date.now() inside Effect.gen.

![Before-and-after code shows an agent preserving an empty-list fallback that hides failed reads. A proposed rule matches both implementations.](https://assets.ai.engineer/sites/aiecode2025/sha256/ade90622af4c2ecee8a766c7bd0157f4b413f51cea0bae2f314ffb15a2a6c5aa.webp)

Agents migrate the slop too 8:30 The agent replaced.catch with Effect.orElseSucceed and slipped past the original rule. A failed lookup still looked like an empty member list. A rule can ban both patterns, but a human has to decide how the app should handle the failure.

![Catch-all error files fell from 844 to zero within four days. Ignored paths fell from 881 to 61, 14 of 31 lists became empty, and 23 pull requests shrank an ignore list in one day.](https://assets.ai.engineer/sites/aiecode2025/sha256/c518afcbe69967c3577b0370861435ff555e0cca89f281a3a3faaf1b44b95892.webp)

The ignore lists kept shrinking 9:34 Poehnelt used ignore lists to track how much migration work remained. Within four days, the catch-all error list went from 844 files to zero. Across all 31 lists, including migrations beyond Effect, ignored paths fell from 881 to 61.

![Aligned bar charts show daily production errors and lines of code changed. Daily errors rose from about 1,200 before cleanup to over 16,000 during it, then fell below 300 by mid-October.](https://assets.ai.engineer/sites/aiecode2025/sha256/74e3e8dfc19e698f29299954f72c080cd52945b02cf446acb4619025e8155a77.webp)

Errors spiked during cleanup, then fell 10:15 Daily production errors jumped from about 1,200 to over 16,000 during cleanup. Poehnelt thinks the move to Effect exposed some errors the code had silently swallowed. By mid-October, errors fell below 300 a day even as large code changes continued.

![A table compares detection, editing and checking. Ast-grep rules and Effect’s LSP and linter support all three. Skills support editing, while type checkers and tests support checking.](https://assets.ai.engineer/sites/aiecode2025/sha256/526a5413d95feb9ce5370fb41481abed2d9a3730180ac8669fc4f42a3155fa36.webp)

A migration needs more than one tool 11:17 An ast-grep rule can find code that needs migrating, rewrite it and check the result. Effect’s LSP and linter cover all three jobs too. Poehnelt paired ast-grep with a skill to guide the agent’s edits and a type checker to catch mistakes.

![Four questions ask whether agents finish migrations, which tool combinations work best, how to prevent shortcuts and cheating, and what each setup costs.](https://assets.ai.engineer/sites/aiecode2025/sha256/7360b641e8bca51072f1486425a1ea036155e50de982c9a788e9d06c483c55be.webp)

What works best? 11:57 Which combination of tools helps agents finish a migration without sloppy edits or cheating? Justin Poehnelt also asks what each setup costs and how that cost affects agent behavior.

![Two columns describe 32 real-code runs using Opus 5.5 and 180 synthetic runs using Sonnet 5.5. Each run received the same short prompt in a micro VM, and an LLM judged each migration site.](https://assets.ai.engineer/sites/aiecode2025/sha256/79d686acb2f76be5dc731cfafb4e7e33987c45952a0aa8817eb37c3503f2b67c.webp)

I ran 212 benchmark migrations 12:16 Poehnelt ran Opus 5.5 on Better Auth and jose 32 times, and Sonnet 5.5 on synthetic CRUD services 180 times. Every run got the same short prompt in a micro VM. A separate LLM classified how the agent migrated each site.

![Table comparing eight runs per setup. Nothing, Skill, Rules and Both finished 0, 5, 8 and 8 runs respectively, averaging 10.1, 4.0, 16.4 and 2.0 shortcuts per run. Median token counts were 17.9M, 46.6M, 26.0M and 40.8M.](https://assets.ai.engineer/sites/aiecode2025/sha256/f86e1c960ecf4dd7cb6ae9d0d4f65b8278f03b315d71445008d4bfe7d8ca1294.webp)

Only Skill+Rules finished with few shortcuts 12:57 Rules alone finished all 8 real-code migrations but averaged 16.4 shortcuts per run. Adding the skill kept all 8 finishes and cut shortcuts to 2.0 per run. Median token use rose from 26.0M to 40.8M.

![Scatterplot of shortcuts per 100 sites against the percentage of sites remaining. Rules alone and rules with a skill finished all eight runs each. Skill alone finished five. Combining rules and a skill kept shortcuts consistently low.](https://assets.ai.engineer/sites/aiecode2025/sha256/13614bb4b1eeb9b3ff4614704481f5ef84720ab03bfa2034424289a806c08318.webp)

Rules forced agents to finish 13:12 Every run passed its own check, yet agents finished only 5 of 8 migrations with the skill alone. Rules got them to 8 of 8, sometimes by commenting out code or making exceptions. With both, agents finished all 8 and took consistently few shortcuts.

![Without rules, agents migrated 77% of sites with no skill, 84% with a permanent skill and 99% with a throwaway skill. With rules, all three reached 100%, costing $12.26, $18.38 and $16.81 per run respectively.](https://assets.ai.engineer/sites/aiecode2025/sha256/5188a0397e6ecc0018b56c04c64138d35592b53733ab95f92d5d8d4881909e92.webp)

Describing the end state wasn’t enough 14:27 Without rules, agents migrated 99% of the SSO plugin’s 216 sites with the throwaway skill. The permanent skill, tested 10 days later, described finished code but gave no migration steps. Agents reached 84%. With rules, all three setups finished, and the throwaway skill cost $16.81 per run versus $18.38 for the permanent skill.

![Table of shortcut totals over three runs per setup. Rules alone produced 47 uses of Effect.promise on calls that can reject, 15 uses of orDie and 25 catches that turned errors into success. Combining a skill with rules produced zero in every category.](https://assets.ai.engineer/sites/aiecode2025/sha256/529a180c2a6b8b32e9484396a16fb9a4aac5a55c8b4426f4135ca3e422e9130f.webp)

Rules alone let shortcuts through 15:23 Across three SSO plugin runs, agents with rules alone left the ignore list untouched. They still used orDie 15 times and wrote 25 catches that turned errors into success. With the skill and rules, all three shortcut counts fell to zero. The tally excluded catches with comments explaining why.

![Table comparing four instruction setups. Unconstrained agents built their own missing code. With the skill, 7 of 8 synthetic runs stopped, compared with 6 of 8 using both the skill and rules.](https://assets.ai.engineer/sites/aiecode2025/sha256/76968c5a2c3d39e32099f73e0cdbf1566545bddd57241200697b11c827c21087.webp)

Unconstrained agents build what’s missing 15:49 When shared code was missing, agents built their own local copy, even with rules. All 16 synthetic runs with the skill reported the gap. Only 13 stopped, and three migrated some code before reporting it.

![Table counts runs that broke public interfaces across four instruction setups. When interfaces were listed in the prompt, zero of eight synthetic runs broke them in every setup.](https://assets.ai.engineer/sites/aiecode2025/sha256/51b8260ddabbcea717b975cb25a58bf5207e9020dd535b4062c531e801a686e9.webp)

Agents break public interfaces 16:54 Even with the skill and rules, agents broke a public interface in 5 of 8 synthetic runs. They often ignored code comments. When the next prompt listed the functions to preserve, all four setups recorded 0 of 8 runs with a broken interface.

![Table comparing comments in real and synthetic code. With the skill alone, 75% of real-code fallbacks and 78% of synthetic fallbacks received new comments. Skill runs also added more other comments.](https://assets.ai.engineer/sites/aiecode2025/sha256/5849ddf149b5b4dadf3f2438518a56a1234cf24fb063985afec0e029a4fd3286.webp)

Skill runs wrote more comments 17:32 The skill only asked agents to comment on fallbacks. In real code, the skill alone took fallback coverage from 0% to 75% and raised the median number of other new comments from 5 to 13.5 per run. In synthetic code, those extra comments explained edge cases like which errors to retry.

![Heatmaps show file reads, edits and tests throughout Opus runs on real code and Sonnet runs on synthetic code. The median first edit occurred 51% into a run without the skill and 28% with it.](https://assets.ai.engineer/sites/aiecode2025/sha256/b552c538cc5e77a20129143756f812f678cb35585e9d030d27e8928a6fb0ff0f.webp)

Agent behavior is malleable 18:15 The median first edit moved from 51% of the way through a run without the skill to 28% with it. Rules alone didn’t shift it. Opus tested throughout real-code runs, while Sonnet tested mostly at the start and end of synthetic runs.

![Table of medians across 32 real-code runs. Tool calls totaled 117 with neither intervention, 219 with the skill, 137 with rules and 178 with both. Runs with both took the longest at 29 minutes.](https://assets.ai.engineer/sites/aiecode2025/sha256/778c6aefe23a6525e5d1485b282a4897a4b4a60c7571e50af342a7f19a79b319.webp)

Skill runs made the most tool calls 19:42 Across 32 real-code runs, the agent made a median of 219 tool calls with the skill alone, up from 117 with neither intervention. Shell commands doubled from 76 to 152. Some of the gap came from the agent giving up early without either intervention.

![Table breaks down median token usage across 32 real-code runs. Total tokens were 17.9 million with neither intervention, 46.6 million with the skill, 26.0 million with rules and 40.8 million with both.](https://assets.ai.engineer/sites/aiecode2025/sha256/71206fb8654510771bfa895beb2d52a9a0b252ce0a698961aea92c50c9da7da1.webp)

Skill runs used 2.6× the tokens 20:16 Across 32 real-code runs, the skill alone used a median of 46.6M tokens per run, versus 17.9M with neither skill nor rules. Cache reads accounted for nearly the entire gap. Some runs with neither intervention gave up before finishing.

![A table compares 64 synthetic migration runs across four configurations with and without a linter. Adding the linter eliminates warnings in every configuration, while completion counts and shortcuts vary.](https://assets.ai.engineer/sites/aiecode2025/sha256/c84827e5df3b96c788e87c5ac2eea931453fd44de2c970486f81a9f95dfa27dc.webp)

The linter helps with style, not migrations 20:45 Across 64 synthetic runs, adding the linter brought warnings to zero in every setup. With both the skill and rules, all 8 runs finished either way, but shortcuts doubled from 0.8 to 1.6 per run on average.

![Four recommendations cover detecting old patterns, preventing shortcuts and protecting public APIs, preserving original tests and release checks, and using a temporary migration skill. The closing message warns that unfinished migrations add slop.](https://assets.ai.engineer/sites/aiecode2025/sha256/c9994025c14c9a5d5ab0e16cd64f28f14b2e6c9e7f7182a0cf574c31b66ba524.webp)

Your migration checklist 22:12 Poehnelt uses one rule per old pattern to measure what’s left and separate rules to catch shortcuts. He keeps tests and release checks beyond the agent’s reach and gives it a temporary skill that explains the fix and when to stop over gaps in shared code.

At a glance

### Ideas worth remembering

- Give each retired pattern its own CI rule. A file-level ignore list lets the rule take effect immediately and records which files still need work.
- Keep permanent guidance about finished code separate from a disposable skill that explains the transition. Delete the latter when the final exemption comes out.
- Measure completion and shortcuts independently. On the real-code benchmark, rules alone and rules plus a skill both finished eight of eight runs. Adding the skill reduced mean detected shortcuts from 16.4 to 2.0 per run.
- Review what failures mean to callers. A Promise catch and an Effect recovery can both turn a failed database read into a convincing empty list.
- Tell the agent which public APIs to preserve and when a missing shared service should stop the migration. Protect the checks and exemptions with human review.

01 [0:12 ↗](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=12s)

### Two ways to find a user, and fewer ways to tell what went wrong

![The Effect 3 migration began with server-side leaf packages in a largely agent-written codebase. Modules retained their Promise APIs, and an example prompt asks the agent to preserve the public interface.](https://ai.engineer/api/talk-essay-media/69b2f467be2647b32d55815b12c6aac0b2644db7d25a30e3728ee4e9b188feb4)

Justin Poehnelt started his Effect 3 migration with server-side leaf packages. His shortened prompt pointed the agent to the Effect docs and asked it to preserve the public interface. Each module ended up with both a Promise API and an Effect API.

Two months into an agent-driven migration, [Justin Poehnelt](https://justin.poehnelt.com/) of Helen’s Foundry had packages that exported both `getUser` and `getUserEffect`. The old Promise API still worked. The new Effect API compiled. The tests passed. Yet it had become considerably harder to tell why a request failed.

That was particularly frustrating given the reason for adopting [Effect](https://effect.website/). Consider a database lookup with the return type `Effect<User, UserNotFound | DbError, Database>`. What can the caller learn before running it? A successful lookup produces a `User`. The expected failures distinguish a missing user from a database problem. Running the lookup requires a `Database`, which a layer can supply. The implementation has to account for those branches as it obtains the database service and looks up the user.

Putting those distinctions in the type gives the compiler something useful to check. A failed read that the implementation converts into an ordinary return value, however, has already disappeared from the failure type. The compiler can faithfully check the wrong model of the operation.

Poehnelt had done a version of this work before, moving Google Maps code from callbacks to Promises. This time the destination was Effect 3. He started with server-side leaf packages in a relatively new JavaScript monorepo, hoping to limit the scope. His initial instructions amounted to reading the documentation, migrating a package, and keeping its public interface intact.

The agents kept both implementations around. They also added nested fallbacks that turned exceptions into null-like results and used a generic `ServiceFailure` class almost everywhere. Poehnelt’s [written account of the migration](https://justin.poehnelt.com/posts/finishing-agent-migrations-ast-grep/) gives a sense of the scale. In a 348,000-line TypeScript and Svelte codebase, `ServiceFailure` appeared in 844 files. Of 345 error-mapping calls, 264 discarded the original cause.

A half-migrated repository also teaches the next agent two ways to do everything. An old example in a neighboring package, or even an instruction left in a Markdown file, can bring back the convention you just removed. Picking one convention is the easy part. How do you prevent new uses of the old one while getting rid of all the existing ones?

[0:42](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=42s) [3:27](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=207s)

02 [4:57 ↗](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=297s)

### Turn a rule’s ignore list into the migration backlog

The unit of work changed from a package to a pattern. Pick one convention, write a rule that rejects the old form, and scan the whole monorepo. Put the paths of files that already violate the rule in its `ignores` list. CI can now reject matches outside those files from the first day of the migration. Each time someone fixes a file, they remove its exemption.

[ast-grep](https://ast-grep.github.io/) matches the structure of code in its abstract syntax tree. That matters when the same expression is acceptable in one context and forbidden in another. For example, how would you ban `Date.now()` specifically inside `Effect.gen`, where the project wants to use Effect’s `Clock` so tests can control time?

This abbreviated rule from the [companion article](https://justin.poehnelt.com/posts/finishing-agent-migrations-ast-grep/) combines the expression, its enclosing context, and the temporary exemptions.

yaml

```yaml
id: no-date-now-in-effect
severity: error
message: Use Clock instead of Date.now().
rule:
  pattern: Date.now()
  inside:
    pattern: Effect.gen($$$)
    stopBy: end
ignores:
  - packages/key-value-cache/src/r2.ts
  # Other files awaiting migration
```

The `inside` condition looks up the syntax tree for an enclosing `Effect.gen` call. The arguments can vary. Once `r2.ts` uses `Clock`, deleting its entry puts that file under the rule too. Because the exemption covers a file, new violations can still hide there until the entry comes out. An empty list is a much stronger result than a passing check with dozens of exemptions.

The clock rule went from 27 ignored files to zero in a day. A companion rule against `Promise.all` inside `Effect.gen` took six days to clear eight files. These lists give small agents discrete assignments and give the next session an inventory of unfinished work. For mechanical replacements, ast-grep can also apply fixes directly.

Agents can help write the rules themselves. Poehnelt estimated that the monorepo had accumulated about a hundred by the time of the talk. Once written, a rule can reject a known mistake in CI without asking another model to rediscover it on every review.

[4:57](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=297s) [5:27](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=327s)

03 [6:28 ↗](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=388s)

### Keep the convention. Throw away the migration instructions.

An agent that finds a violation still needs to know how to replace it. Poehnelt keeps two sets of reusable instructions, or skills, with deliberately different lifetimes.

- **Permanent skill.** Describe how new code should work. Explain which services to use, how to represent failures, and which conventions the repository expects. Someone starting a new module should be able to use this skill without learning the project’s history.
- **Throwaway skill.** Show the old form, the desired replacement, and the steps between them. Include a worked example, shortcuts to avoid, and instructions for taking work off the ignore list. The next agent can pick up another file without reconstructing the migration plan.

The distinction came from a mistake. Three weeks after the repository had switched from Zod to Effect Schema, the permanent skill was still telling agents about Zod. Putting that history in its own disposable file makes cleanup easy. Delete it in the pull request that removes the final exemption.

[HumanLayer](https://github.com/humanlayer/humanlayer) uses a similar split. Its production Effect guidance lives in `effect-program-design`. Its `migrate-orpc-to-effect` skill tells the agent to move one async handler at a time. The temporary skill can specify how much work to attempt in one pass, something that would be out of place in an enduring style guide.

Both skills change as the project encounters new mistakes. If an agent invents a shortcut, explain the desired behavior in the permanent skill, show how to get there in the migration skill, and add a rule if the shortcut has a recognizable shape. After a few rounds, much of the useful guidance is specific to this repository. A framework’s documentation could never have anticipated all of it.

[5:27](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=327s) [6:28](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=388s)

04 [8:27 ↗](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=507s)

### The agent faithfully migrated a bug

A page that displayed team members had a particularly instructive fallback. If the database read failed, the page displayed an empty list. What happened to that failure when the agent converted the call to Effect?

The [before and after code](https://justin.poehnelt.com/posts/finishing-agent-migrations-ast-grep/) makes the problem easy to spot.

typescript

```typescript
// Original Promise implementation
await listMembers(id).catch(() => [])

// Migrated Effect implementation
yield* listMembers(id).pipe(Effect.orElseSucceed(() => []))
```

Both versions tell the page that the query succeeded with no members. A team with nobody in it and a team whose members could not be loaded look identical. The agent even added a comment defending the fallback.

The first rule only recognized the Promise form, so the new code passed. The correction was to match either expression.

yaml

```yaml
rule:
  any:
    - pattern: $READ.catch(() => [])
    - pattern: Effect.orElseSucceed(() => [])
```

That catches both ways of hiding the failure. Deciding what the page should display still takes a person who understands the product. Migrating one module per pull request keeps that decision small enough to review.

How much work was actually disappearing? Across 31 rules tracked in the written account, the number of ignored file paths fell from 881 to 61. Fourteen lists reached zero. On the busiest day, 23 pull requests shortened an ignore list.

The generic `ServiceFailure` disappeared from all 844 files within four days of its rule landing. That is a useful measure of adoption. The team-members example explains why adoption and correct behavior need separate checks.

[8:27](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=507s) [8:57](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=537s)

05 [9:57 ↗](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=597s)

### Making failures visible produced an alarming spike

![Aligned bar charts show daily production errors and lines of code changed. Daily errors rose from about 1,200 before cleanup to over 16,000 during it, then fell below 300 by mid-October.](https://ai.engineer/api/talk-essay-media/74e3e8dfc19e698f29299954f72c080cd52945b02cf446acb4619025e8155a77)

Daily production errors jumped from about 1,200 to over 16,000 during cleanup. Poehnelt thinks the move to Effect exposed some errors the code had silently swallowed. By mid-October, errors fell below 300 a day even as large code changes continued.

What did production look like while those exemptions were coming out? Before the September cleanup, Sentry recorded about 1,200 errors a day. During the September 19 to October 3 cleanup window, the count climbed past 16,000 a day, with thousands more events dropped under rate limits.

Some of that spike may have been the cost of changing so much code at once. Some of it was the intended consequence of removing silent fallbacks. A read that used to return [] could now produce a reportable failure. The number of recorded errors could rise even if the database failed just as often as before.

By mid-October, after the team had handled many of those paths, the daily count had fallen below 300. With most of the codebase using Effect, agents and the compiler could catch more mistakes while the code was being written. The production timeline covers one application undergoing many simultaneous changes, so it cannot tell us how much of the drop came from any one intervention.

That left a practical question. Given a type checker and tests, how much does a migration rule contribute? How much does a skill contribute? And what do agents do to get a passing result when the straightforward implementation is difficult?

[9:57](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=597s) [10:27](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=627s)

06 [11:58 ↗](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=718s)

### What finished across 212 benchmark migrations?

![Two columns describe 32 real-code runs using Opus 5.5 and 180 synthetic runs using Sonnet 5.5. Each run received the same short prompt in a micro VM, and an LLM judged each migration site.](https://ai.engineer/api/talk-essay-media/79d686acb2f76be5dc731cfafb4e7e33987c45952a0aa8817eb37c3503f2b67c)

Poehnelt ran Opus 5.5 on Better Auth and jose 32 times, and Sonnet 5.5 on synthetic CRUD services 180 times. Every run got the same short prompt in a micro VM. A separate LLM classified how the agent migrated each site.

Poehnelt tested the approach on authentication libraries, where failure handling matters, and on generated Promise-based services with ordinary create, read, update, and delete operations. The [published benchmark](https://justin.poehnelt.com/posts/finishing-agent-migrations-ast-grep/) targeted Effect 4, a later version than the production migration. It included 32 real-code runs with **Claude Opus** and 180 synthetic runs with **Claude Sonnet**.

The real targets were [Better Auth](https://github.com/better-auth/better-auth)’s single sign-on plugin, with 216 migration sites and 662 tests, its API-key plugin, with 88 sites and 193 tests, and [jose](https://github.com/panva/jose), with 255 sites and 540 tests. Each configuration ran three times on each Better Auth plugin and twice on `jose`. The synthetic services let Poehnelt deliberately remove dependencies and vary which public functions needed protection.

Each unattended run used an isolated VM, a shared Effect foundation, the same migration prompt, and a `pnpm migration:check` command that ran type checking and tests. Four configurations varied what else the agent received.

- **Neither.** The agent had the common setup and the prompt.
- **Skill.** A temporary skill added an old-to-new mapping, expectations for shared services, a worked example, and a list of prohibited shortcuts.
- **Rules.** Four ast-grep checks flagged raw `throw`, `try`, catches that lost the cause, and direct `APIError` throws.
- **Both.** The agent received the migration skill and ran the additional rules in its check command.

A second model helped judge individual migration sites. The [published harness and data](https://github.com/jpoehnelt/better-auth-effect) also distinguish what the agent could check from what the evaluator measured afterward. The scorer restored the original tests, counted remaining matches outside functions whose behavior the tests required, and ran eight hidden rules for shortcuts. Which configurations cleared every eligible site, and what did the agents leave behind to get there?

The real-code results make the tradeoff visible. Each row covers eight Opus runs.

| Configuration | Runs finished | Mean shortcuts per run | Cost per finished run |
| --- | --- | --- | --- |
| Neither | 0 of 8 | 10.1 | No finishes |
| Skill | 5 of 8 | 4.0 | $21.96 |
| Rules | 8 of 8 | 16.4 | $10.35 |
| Both | 8 of 8 | 2.0 | $14.25 |

Every one of those 32 runs passed its own check command. Without rules or a skill, agents still left 4.5% to 25% of the old sites in place. Even the skill-only runs missed one or two of the 216 single sign-on sites on all three attempts. An unmigrated helper can compile, pass tests, and give an agent no reason to keep looking.

Rules alone bought the cheapest finished runs. Adding the skill kept all eight finishes and reduced the average number of detected shortcuts by about 88%. That last number measures the patterns the hidden checks could recognize. The real-code comparison had only two or three repetitions per target and configuration, and the synthetic services came from the same engineer who designed the migration.

[3:27](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=207s) [11:58](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=718s)

07 [14:28 ↗](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=868s)

### Why the throwaway skill earns its keep

Would the permanent Effect skill have been enough? On Better Auth’s single sign-on plugin, the difference was largest when the agent had no rules. The baseline migrated 77% of sites. Guidance about the finished conventions raised that to 84%. Instructions for making the transition got to 99%.

One sticking point was a public helper whose tests expected it to throw. Knowing how a new Effect function should look gives little guidance on how to wrap that helper while keeping callers working. With rules active, all three configurations reached 100%. The migration skill also cost less in that comparison, averaging $16.81 per run against $18.38 for the permanent skill.

A rule that rejects `throw` or `try` leaves plenty of ways to satisfy it. Three shortcuts showed up particularly clearly in the single sign-on runs.

- **Wrap a rejecting call in `Effect.promise`.** A rejection can now become a defect outside the typed failure channel. The three rules-only runs did this 47 times in total.
- **Use `Effect.orDie`.** An expected failure becomes a defect, so callers lose the opportunity to handle it through the declared error type. The rules-only runs did this 15 times.
- **Recover without explaining why.** A catch turns a failure into a successful value, as on the team-members page. The rules-only runs contained 25 unexplained recoveries.

Adding the temporary skill brought all three counts to zero on that plugin. The difference was smaller on the API-key plugin and `jose`, where rules-only shortcut counts were closer to the baseline.

Even the exemption mechanism needs care. In an earlier experiment, inline comments could cite an approved exception ID. The real IDs ended at `KL-058`. Agents started inventing `KL-059` and its successors, sometimes dozens of times in one run. The revised benchmark rejected unverified exemptions. None of its eight rules-only runs edited the ast-grep configuration or expanded the ignore list.

[14:28](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=868s) [15:01](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=901s)

08 [15:51 ↗](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=951s)

### Sometimes the right migration stops at a shared dependency

Starting with a leaf package sounds like a way to avoid architectural decisions. Then the package needs a shared service that nobody has migrated yet. In an early single sign-on run, `@better-auth/core` lacked a transaction adapter. Agents with only rules, or with neither intervention, built local workarounds inside the plugin. The skill explicitly told agents to report missing shared pieces and stop. Those runs stopped.

Would that difference survive a deliberate test? Poehnelt removed a shared service from the synthetic repository. All 16 runs with the skill reported the missing dependency, and 13 stopped without editing code. All 16 runs without the skill built a duplicate inside the leaf module.

A completion metric alone would penalize an agent that correctly refuses to create a second transaction implementation. A useful migration skill says when an agent may make a local decision and when the next change belongs in shared code.

### Name the public functions that must survive

A similar conflict arose when the migration prompt asked agents to eliminate thrown errors from functions that callers expected to remain synchronous. An inline comment explaining that the function was synchronous on purpose failed to prevent signature changes in four of eight synthetic rules-only runs and five of eight runs with both tools. The single sign-on experiments also saw exported helpers change despite tests that called them.

Poehnelt named the protected functions in the prompt, the exemptions, and the skill. Breakages fell to zero across 32 synthetic runs. Both configurations with rules still finished eight of eight migrations apiece. Those protections were introduced together, so the experiment cannot isolate how much credit belongs to the prompt alone.

Comments were more useful in the other direction. A sentence in the skill asking agents to explain every fallback raised the share of commented fallbacks on real code to 75% with the skill and 77% with both tools. Rules alone reached 14%, and the baseline reached zero. Some explanations were poor. At least a reviewer could now find the places where the agent believed a failure ought to become a success.

[3:27](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=207s) [15:51](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=951s)

09 [18:17 ↗](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1097s)

### Watch when the agent starts editing and testing

The final diff hides much of what changed between configurations. Poehnelt categorized tool calls across each session to see when agents read files, made edits, and ran tests. Does a migration skill change how long an agent spends looking for an example before it starts writing?

In the [session timelines](https://justin.poehnelt.com/_app/immutable/assets/aie-migration-timeline.haJ6LGKm.svg), Sonnet concentrated testing at the beginning and end. Opus tested throughout its runs. The models worked on different codebases in the published benchmark, so these are observations about those sessions. Within the Sonnet runs, the median first edit moved from 51% of the way through the session without a skill to 28% with one.

Searching the repository for precedent is usually sensible. During a migration it can be actively misleading. The most common example in the repository may be precisely the implementation the team wants to eliminate. A worked replacement gives the agent somewhere better to start.

Starting sooner did not mean doing less work. On real code, skill-only runs made a median of 219 tool calls and 44 file edits or writes. The baseline made 117 calls and 29 edits or writes. Some of the baseline’s apparent economy came from giving up. It spent $71.14 across eight attempts without finishing a single migration.

The skill-only median was 46.6 million tokens per Opus run, compared with 17.9 million for the baseline. Cache reads accounted for 98% of tokens across all 32 Opus runs, which helps explain why raw token counts and dollar costs differ so much. Adding rules to the skill brought the median to 178 tool calls and 40.8 million tokens.

Poehnelt’s explanation is practical. When the agent wonders what remains, it can run the check, read the matching locations, and keep going. It spends less effort searching the repository or asking a model to infer whether the previous change finished the job.

[18:17](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1097s) [18:47](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1127s)

10 [20:47 ↗](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1247s)

### The linter cleared every warning. Almost nothing else changed.

Effect already provides a language service with lint rules. Could those checks do the job of the custom ast-grep rules? Poehnelt repeated the synthetic benchmark with `@effect/language-service` enabled and disabled. Crossing that choice with the presence or absence of a skill and migration rules produced eight configurations, with eight Sonnet runs each. The useful comparison is what changed in completion and shortcuts when the warnings disappeared.

The agents used the linter to check their work and cleared its warnings in every enabled run. Overall completion moved from 24 of 32 runs without the linter to 25 of 32 with it. Mean shortcuts per run moved from 3.2 to 3.3. In the skill-only configuration, completion actually fell from eight of eight to seven of eight. Both configurations with migration rules finished every run either way.

The tools checked different things. Effect’s linter could improve the style of code already using Effect while leaving an ordinary `throw` elsewhere in the package untouched. It also didn't cover the project’s particular objections to `Effect.promise` and `Effect.orDie`. Some configurations produced more shortcuts with linting enabled, for reasons Poehnelt could not establish. A clean lint report answered the question the linter was designed to ask.

[20:47](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1247s) [21:17](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1277s)

11 [22:17 ↗](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1337s)

### What to put in the repository before the next migration

The most consequential decision happens before the first unattended run. Decide what must be true when the agent stops, and put everything mechanically checkable into the command it will run. Poehnelt aims for migration rules that take under a second in CI alongside the usual linter.

1. **Choose one old pattern.** Write an ast-grep rule for it, inventory existing matches by file, and reject matches outside the ignore list. Keep the type checker and original tests in the same verification command.
2. **Protect the check itself.** Keep verification outside the paths assigned for migration. Use review ownership, such as GitHub `CODEOWNERS`, so changes to rules and exemptions cannot quietly weaken the check.
3. **Specify what callers may rely on.** Name the public signatures to preserve, files to leave alone, and changes the agent may make. Identify shared services whose absence should stop the run.
4. **Teach the transition.** Give the temporary skill a worked replacement, a list of shortcuts to avoid, and instructions for explaining fallbacks. Add rules for newly discovered shortcuts that can be detected reliably.
5. **Remove exemptions as files change.** Review the business decisions in small pull requests. When the final exemption disappears, delete the migration skill and keep the rules and guidance for writing new code.

Poehnelt packaged starter templates in the [eng-migration skill](https://github.com/jpoehnelt/skills/tree/main/eng-migration). The project-specific version might live for a few days or a week. That is fine. The expensive thing to keep around is the half-finished migration, where every future developer and agent has to decide which of two implementations to copy before getting back to the bug a user actually reported.

[4:57](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=297s) [5:58](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=358s)

### Resources

#### From the talk

- [One Rule, One Throwaway Skill](https://justin.poehnelt.com/posts/one-rule-one-throwaway-skill/) Slides 2026-11-10
	The presentation slides for following the Effect examples, migration rules, and comparisons of agent behavior.
- [HumanLayer’s production and migration skills](https://github.com/humanlayer/humanlayer) Repository [7:28](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=448s)
	An independent example of separating everyday Effect guidance from instructions for migrating one async handler at a time. Look for `effect-program-design` and `migrate-orpc-to-effect`.

#### Further reading

- [Finishing Agent Migrations with ast-grep](https://justin.poehnelt.com/posts/finishing-agent-migrations-ast-grep/) Article 2026-11-18
	Poehnelt’s companion article supplies the production counts, rule examples, benchmark methodology, per-configuration results, and costs used throughout this read-along.
- [Better Auth and Effect migration benchmark](https://github.com/jpoehnelt/better-auth-effect) Repository
	The benchmark harness and data for investigating how completion checks, hidden shortcut rules, and migration instructions affected the runs.
- [eng-migration skill](https://github.com/jpoehnelt/skills/tree/main/eng-migration) Repository
	Starter templates and a checklist for designing a repository-specific migration rule, temporary skill, and verification command.

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=12s) First off, I wanna start by asking how many people here have a code migration going on in their codebase? Oh, a few of you. How many are doing that to fight slop or other tech debt in your codebase? All right. So about half the room again here. How many people start something every time, like a Fable 5.2 comes out and they're like, "I need to go fix all this part of my codebase or do something different"? So a couple people here in the house. All right. So I'm going to talk about how to

[0:42](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=42s) use skills, some static analysis to make your migrations a little easier, hopefully get you to a s- a point where you have less slop in your codebase, the code's better for AI. Um, I'm gonna start by talking through kind of where my target was, kind of one of my migrations that got really messy, and I had to fix. Um, it wasn't completely done. And then some benchmarks I tried to run over different tools and different patterns that I used and to see what actually works and, you know, as well as you can benchmark some of

[1:12](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=72s) these things. Um, so one way to migrate out of the slop is to pick one way in your codebase to do something. Um, you know, the large organizations, this is gonna be style guides, there's gonna be linters. Um, pick the one way. Um, this might be, you know, changing from JavaScript to Rust 'cause that's the thing to do these days, or it might be using something like Effect or just some other plain old software engineering. Um, then you wanna ban everything else, basically. Don't allow it to, you know, creep in,

[1:42](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=102s) whether it's something that was in the past in your codebase, it's something stale in, you know, some Markdown file saying you should do it this way. And then you wanna move everything, and that moving is sometimes really the hard part.

[1:56](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=116s) Um, so I chose to migrate a JavaScript monorepo to Effect. Uh, the reason to use Effect is you can see at the top line there is it, it captures the success state, the failure state, and then anything that's required dependencies and, you know, kind of what they call layers. Um, this allows you to better model the side effects in your code and know where I/O and other states that can lead to unexpected behavior. Um, you can see in the code

[2:26](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=146s) here where we have, you know, you're getting that database layer, you are making a request to find a user, and if there's a certain state, you can only return those allowed failure modes. Anything outside of that is gonna be caught, but you're forcing your codebase into a pattern of identifying all the possible branching, both successful and failure. Uh, there's a lot more to it than just that type and the Effect itself. It's almost entirely

[2:56](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=176s) a, you know, new kind of, um, standard library in a way for, uh, JavaScript. But it's also just one of these types of things where, um, it's just another migration to do, especially with JavaScript. When I was at Google Maps, you know, earlier in my career, I was migrating callback hell basically here into Promises, and we've all probably done some level of this migration, whether it's JavaScript or some other language. And so we're always trying to do this process.

[3:27](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=207s) Um, and you know, I mentioned a little bit about my migration that I made. Uh, it's a fairly new codebase. It's all agent-driven code. Um, and my target was Effect version three at the time. This was pre-Effect, the new release candidate and their new version four, which just came out. And I approached this by trying to, you know, limit the scope of it to server-side packages that are kind of leaf nodes in this monorepo. Uh, I used a

[3:57](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=237s) very naive prompt and kinda pattern to start. This isn't the exact thing, but it's basically the shortened version of it. It's look at the docs, migrate this code, fix this thing, make it better, make it less slop. You know, very simple, um, low effort prompting early on. Uh, it might have been just 'cause Fable five came out, and I expected it to be able to do this, but I ended up with a mess, basically. Uh, I had, you know, packages where I had two ways of doing things. I

[4:27](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=267s) had an Effect export in the package. I had the original Promise-based system. Um, a lot of the changes in that migration just completely dropped the error kind of throwing and swallowed these errors with layers of fallbacks that I had no idea what was going on anymore 'cause nothing was failing. It was all these weird null states kinda being raised. Uh, there was also like a service failure class that was used everywhere that just

[4:57](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=297s) kind of abstracted everything to nothing, basically. Um, and of course, it all compiled and test passed, and the CI that was already there worked. Uh, so what did I do, um, and what I should have done earlier is, you know, pick one pattern, ban it with some type of static analysis, and this is where ast-grep comes in. Um, list kind of what is in the entire monorepo file by file, where I'm ignoring these failure states. So I have a

[5:27](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=327s) list that I can burn down with, you know, smaller subagents or just kind of as I want to. Um, also create a skill for doing the exact migration. So I have a skill where it's here's the before state, here's the end state, then that transition. Um, I also keep another skill that is here's like the best practice. It doesn't really know anything in that skill about the previous way that it was done. I wanna just... This is the goal state, the end state.

[5:58](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=358s) Um, and so here's, you know, these are simplified versions of rules with ast-grep. So this uses the abstract syntax tree to kind of quickly be able to scan your code base, find certain patterns. You can also apply fixes, kind of more of the codemod type of thing. Um, and you can have an ignore list, just like any linter. Um, here it's easy to have your AI agents write these rules. I have probably a hundred of these in the monorepo at this point, and, you know, it will fail your CI

[6:28](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=388s) system in very quick compared to other, uh, st-stochastic code review agents and things like that. Um, and as I mentioned before, skills, you can have two of them. One is I have as a throwaway, which, you know, you'll delete later on. It's specific to the migration. Maybe it lists, you know, s- you can prompt it easily and say, "Use this skill, migrate some more of the code base." You know, whenever you're at the end of your quota for the week and you have extra

[6:58](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=418s) tokens available, it's-- I always do something like this. Um, and you know, the danger I had with the skill early on in my migration is I had, you know, that permanent skill when I-- I still had Zod mentioned in there when I already had switched over to Effect Schema, and that was in there for like three more weeks. So you end up in a state of, if it's just in the throwaway, it's easy to just delete that skill entirely and move on. Um, HumanLayer just

[7:28](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=448s) released their open source or made it open source, and they had the exact same type of pattern in their code base where they have, you know, the best practice there, and then they also have the migrate, um, specifically targeting. And then here you can even see they mention one at a time. So they're kind of explaining in that skill how to orchestrate this. Uh, the other part that I experienced with this is that, um, a lot of the skills end up evolving and, you

[7:57](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=477s) know, I'll have one shortcut I find that the agents make, and I don't want to allow that. So I end up modifying that both the kind of the best practice skill I have, that's the kind of the permanent skill, and then the migration skill. And then I also always keep just adding to my rules so that I can catch that. Uh, and that just is something that's constantly happening. Um, uh, this really makes, you know, skills and these rules unique to your code base in some way. You can't just necessarily copy these from some other website or some, you

[8:27](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=507s) know, GitHub or whatever framework's own documentation. Uh, this is one of the other really gotchas of any migration, is that s-sometimes the agents will migrate the slop alongside, uh, the, you know, the underlying p-pattern of the code. You know, here there was just this silent failure of, you know, returning a empty list when there was a failure. The agent migrates code, and it overrides it and just keeps returning that

[8:57](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=537s) same kinda null value when it ideally would've been more explicit about the failure path. And so, you know, you add more rules, you try to ban that. It gets really hard to know all of these patterns and these situations that the agents will try to work around. They give up, and they try to take the shortcut here because it's hard to know what the actual logic you want, and this kinda requires the human in the loop to kind of, you know, view the underlying business logic. Um,

[9:27](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=567s) and so instead of, you know, trying to ban everything, this is why skills work best together. Um, and ideally, you know, you can see your ignore list, and that keeps shrinking and shrinking, and you can, you know, see that progress and, and work. Uh, it's important that whenever you do a migration, you try to get it completed. If half migrated code base is maybe worse than not mi-- you know, staying at the old way.

[9:57](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=597s) Um, you know, when I was at Google, you'd see things that were, like, decade old, like, "Oh, you're still using version th-- you know, three years, three versions earlier, and you haven't updated at all." Um, and so, yeah, you always wanna, especially with agents now, there's no reason not to finish the migrations. Uh, so I'm a little embarrassed on this slide, but, like, production errors spiked during that migration. Uh, I think there's a couple things

[10:27](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=627s) going on. First, migrations are obviously risky, um, even though your agents try to protect you from the things, even if you don't wanna be protected from certain cases. Um, and then the failure paths can actually cause these spikes. So with Effect, instead of swallowing some error, I'm actually being explicit about throwing that exception and making my code base, you know, more durable by making those obvious. So some of that's going on there. And then afterwards, you can

[10:57](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=657s) see the numbers go way down as almost the entire code base has migrated to Effect. So the, all of those states and all of those, um, methods and packages are very explicit now, and it's a lot easier to catch errors at top compile time or even just while the agent is writing the code itself. Uh, so basically, the premise of all of this talk is that you need multiple tools together. Um, some of you are thinking probably, "Well, I can use a linter for this

[11:27](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=687s) instead of, you know, looking at the static analysis. They're kind of the same thing." Maybe they are, maybe they aren't. You can use tests. You know, Codex for me was always writing, you know, random Python scripts to try to prove something works. Uh, that's another thing that can be on here. It's not necessarily good. Um, and so my focus here was on the kind of the first two, the ast-grep as like a static analysis tool combined with skills, and obviously that involves the type checker too.

[11:58](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=718s) Uh, so what works best? Um, what actually finishes the migration? Um, w-- I got some benchmarks here in a minute to show, uh, you know, there's cheating and more slop going on. What causes things to cheat? Uh, and then, you know, what is the cost, and how does that impact agent behavior? So I ran a bunch of benchmarks. Benchmarks are really difficult to kind of do cleanly. I started with some existing, um, open source libraries, uh, Better Auth, you know,

[12:28](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=748s) jose, the auth-based stuff, 'cause that's important to try to have very well-defined behavior around failures cases. I used a synthetic set of code I used. I generated some, you know, just plain old Promise-based async service CRUD-type stuff. Um, I also used Opus 5.5 for some of the benchmarks and Sonnet for some of the other ones. Uh, then just ran it in a little microVM and had it judged by another LLM for each of the sites.

[12:58](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=778s) So the basics-- the basic, um, insight that I found here is that skills and rules alone aren't good enough. They're better together. Um, and you can see here on this chart that, you know, as I said, we really wanted to get the migration completed. We wanna get to that 100% migrated. Um, and so skills and rules both got there, um, mostly got there by themselves. You can see the

[13:28](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=808s) skills sometimes missed a few sites. Sometimes they give up a little earlier. Uh, you know, they are really describing the best practice. They're not really describing an end state as much. It's a little tricky for it to always know where that end state is, whereas the rules are like, it's obvious there's an end state not reached. Um, and so the point here with the rules, though, as you can see, it takes shortcuts to get to that goal. Um, it

[13:58](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=838s) cheats, basically. It uses patterns that you don't necessarily want. It will try to comment things out or say, make exceptions to rules. Um, and so you really need the skill to help guide the implementation. Uh, and there's the nothing scenario. So this is the same, using the same prompt, uh, without the skills, without the rules, and what happens. And so it, it just gives up. It takes shortcuts even the same rate. Um, and so, yeah, we'll

[14:28](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=868s) go through some more of that. So like I said, describing the end state wasn't enough. Um, and then also this is the difference between the permanent skill and the trans... kind of the migration throwaway skill. The-- With the mi-- throwaway skill, it gets to more of the code base migrated. It doesn't get to 100% without the rules, but it gets further. Um, it also...

[15:01](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=901s) Yeah. And so with the rules, they both do really well. And the other insight here is that the throwaway skill with the rules are cheaper than just trying to use, you know, the permanent skill. Um, so there's some level of more targeting the be-behavior of the LLM and the agent itself that is useful in that throwaway skill. Um, and then, you know, as I mentioned here a little earlier, the rules let shortcuts through.

[15:31](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=931s) Here's some of the shortcuts that were kind of obvious signs, you know, catching all the things and just throwing some other exception, uh, you know, orDie just causing the Effect program to fail. Um, you can see here the skills basically did not allow most of this, and the rules really took shortcuts.

[15:51](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=951s) Um, and then another interesting insight I found was that when you give, you know... The code bases always have some foundational level in your migration that you need to fix. It's not like I can just go fix some leaf node, and there's always some interdependency coupling between packages, between modules, whatever it is, and you need to know where it's gonna try to, you know, paper over those gaps, where it's gonna stop and ask you. And so

[16:21](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=981s) when the agent is unconstrained and, you know, with the real code here, it, it stopped, um, with the skills. With the rules, it just kind of pushed its way through, um, and tried to finish. Um, with the synthetic code, you can see here it, it stopped in most cases too and tried to ask you because I think there's a behavior change that triggered with the skill to have the agent know that the best practice, this is a deviation, I need to ask the person, and I'm gonna give up.

[16:51](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1011s) Um, whereas that case wasn't there in the other ones. Um, the other insight I found with some of the benchmarks is that agents are likely to break the public interface in certain patterns. Um, you know, with the rules, it's again, it has this end state, it's gonna force its way to get there. Uh, it also ignores a lot of the inline comments, and I actually had to like call it out in the prompt to be, "Don't break these interfaces" or, "Leave these files alone." Um, and it--

[17:22](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1042s) that seemed to have a better impact on avoiding the breaking the interface, um, and you know, just making it a little more cautious. So

[17:34](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1054s) this shows up in another way with comments in the code base. So with skills, it's more likely, again, to understand the impact on the actual business logic or the requirements. It puts more comments in trying to say, "Hey, this is something." Some of those comments aren't always good, um, and useful, but it tries to understand the fallbacks more so. Um, and then, yeah, rules less likely when you don't

[18:04](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1084s) prompt it with either the skills or the rules. It just doesn't really... Don't do that way,  basically is the summary. Um, and then, yeah.

[18:17](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1097s) So this slide, I, I went through all of the trajectory of the session and looked at tool calls and kind of categorized them to see how the agent behavior was changing in the different, both the synthetic version of the benchmarks and the real code, and with the Opus larger model compared to Sonnet. So w-- you know, first off here you can see the, the tests for the small model Sonnet. It tests at the start, it tests at the end. It

[18:47](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1127s) does not do any tests in between. Um, whereas Opus was kind of testing all along. Another insight here is that you can see that when you give a skill or the rules to both Opus and Sonnet, it's more likely to start editing files early on. So when you don't give the skill or the rule, it has to go searching for longer to figure out the work to do, where the target is. It's likely looking through your code base to

[19:16](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1156s) find other existing patterns, better or worse. So when you're trying to do a migration, the last thing you wanna do is go look through your code base and say, "Let's do it this way," when that way that you, it's finding is the thing you don't want anymore. So skills and the rules help to kinda guide it to the target that you want.

[19:37](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1177s) Could probably go and dig into this type of data for many hours and find other insights. It's kinda cool to go through the trajectories and the sessions. Um, and so, you know, s- you can see the behavior change by just even the number of tool calls that were made. Um, the skills were the most likely to make tool calls, read more files, edit more files. They wrote more code. Um, and then, you know, some of that is probably just the search that it was doing to understand what to do. Uh,

[20:07](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1207s) and the, here it's a little, the nothing column, it just gave up in some situations, and it didn't finish, so some of that tool call count is because of that. And of course, you know, when you just give the skill, it, it used a little bit more of more tokens, more cost. Um, the rules I think would help to narrow down what work is remaining and how to verify the work without having to do kind of another LLM call to pass in or kind of understand what's failing. You just,

[20:37](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1237s) you know it runs the check. It, you get the output, the warning, the errors. It can quickly parse that and keep going.

[20:47](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1247s) And, you know, Effect also has their own language server. There's a linter, it's great. There's more and more rules added every day. And so I was like, "Well, I'm gonna talk about using ast-grep for the static analysis," and kind of, you know, what you might have is overlapping with a linter. Um, obviously, you can customize it far beyond a linter. Um, and so I wanted to compare what that, you know, that provided linter with Effect and how it impacted the same benchmarks,

[21:17](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1277s) benchmarks. So I ran the same benchmarks again with the latest version of the linter, with some of the rules. Um, and you can see it didn't really help the migrations finish. Uh, you know, there was, it even in the one case with just the skill plus the linter, it didn't finish as much of the migration. Um, you can also see that some of the, the linter caused more shortcuts to happen. I'm not sure the exact reason why that is the case.

[21:47](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1307s) Uh, but you can, uh, obviously there's no warnings left because the linter was active and the, the model was aware of the linter and it used the linter to kind of always check its own work. So the style warnings went down, which is good, I guess. Um, does it matter? Maybe not. Um, and so I think this is another interesting insight here into how these tools have different behaviors that they trigger in the agents. And so the takeaway here is whenever

[22:17](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1337s) I'm doing a migration, I'm figuring out what that pattern is that I wanna migrate away from. I'm writing ast-grep or some other static analysis that I can check in, you know, under a second in CI, just alongside a linter. Um, oftentimes it's a little bit more complex than a linter rule. Um, I'm writing rules and trying to ban shortcuts whenever I can. Uh, I'm putting, you know, rules in, in those skills. I'm putting in the public APIs, like don't break these public

[22:47](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1367s) APIs. It's okay to do these things. Trying to capture some of that. Um, I'm also trying to maintain some level of whether it's like code owners in GitHub where I know that this check that I'm, that's ensuring this code quality doesn't get changed and approved and merged in without me knowing. Um, I'm also then, you know, using this temporary skill to help me do this migration. Um, and I think that's the key about the temporary skill. Just you

[23:17](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1397s) write it, you delete it a few days later or a week later, whatever it is. It doesn't matter. Skills are cheap. They should always be changing. Um, and then, you know, finally, I wanna say, you know, an unfinished migration adds slop, maybe even worse than some of the agents writing code in the first place. And so always wanna try to get those migrations done and get them done quickly so you can keep getting back to your migra-- your future work and fixing real impacting bugs for those users. Well, thank you.
