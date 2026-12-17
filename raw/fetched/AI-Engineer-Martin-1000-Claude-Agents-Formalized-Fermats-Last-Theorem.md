---
title: 1,000 Claude Agents Formalized Fermat's Last Theorem — Lance Martin
description: AI Engineer 官方閱讀版，Anthropic 的 Lance Martin 分享千個 agent 用 Git 與資料庫形式化費馬最後定理，附逐字稿
created: 2026-12-17
updated: 2026-12-17
source: https://ai.engineer/talks/wrfbI5eyLAI-1-000-claude-agents-formalized-fermats-last
published: 2026-11-25
tags:
  - ai-agent
  - coding-agent
  - claude-code
---

> 本檔以 defuddle 取自 AI Engineer 官方閱讀頁，正文後附官方機器逐字稿（閱讀頁上的逐字稿為動態載入，故改由閱讀頁提供的 Transcript API `https://ai.engineer/api/data/transcript?slug=youtube-b9e3768ed4478c8af35d&format=json` 取得 JSON，按約 22 秒或每 12 段合併成段落並加上 YouTube 時間連結，文字未改寫；機器逐字稿可能含專有名詞辨識誤差）。對應 YouTube 影片 ID `wrfbI5eyLAI`（`https://www.youtube.com/watch?v=wrfbI5eyLAI`，長約 18:43，2026-11-25 上傳）。`published` 取該影片在 YouTube 的上架日（美西時間）。閱讀頁為主辦方改寫版，細節以逐字稿原文與一手回查為準。

![](https://i.ytimg.com/vi/wrfbI5eyLAI/hqdefault.jpg)

## Slide chapters

29 slide and demo groups · Timestamps are approximate.

![Title slide crediting Lance Martin as Member of Technical Staff, with a black path highlighted in a branching diagram.](https://assets.ai.engineer/sites/aiecode2025/sha256/7eef7eb35aa1306ce1d4a362eda40eae1a2d286baef2a95d386603e95f6e4286.webp)

Exploring Claude’s Frontiers 0:19 Lance Martin opens with two stories about getting more out of Claude. The title slide traces one route in black through a fan of pale branches, with orange dots marking where the route starts and ends.

![Multi-agent section slide with gray branches radiating from an orange node and a bold black path curving downward.](https://assets.ai.engineer/sites/aiecode2025/sha256/dcc637f463314fbe1e300b07d0fbc86ce6475c0cfb4145ee5dc7a7df94eb7897.webp)

Multi-agent 0:25 Many paths fan out from one orange starting point, with a single route traced in black. The diagram opens Lance Martin’s first story about Claude, a multi-agent project on Fermat’s Last Theorem.

![The equation aⁿ + bⁿ = cⁿ has no positive whole-number solutions for integer n greater than 2. A timeline traces the theorem from Fermat’s note to a computer-checked proof in Lean.](https://assets.ai.engineer/sites/aiecode2025/sha256/cc02f2b5a67a49d91319a5d7c8d1987ebfaa32b7b756f84d087820c5a423d9b8.webp)

Fermat’s Last Theorem 0:33 Fermat’s one-line claim went unproven for more than 350 years. The 1995 proof depended on a link between elliptic curves and modular forms. The timeline ends in 2026 with the first complete computer-checked proof, using Lean to verify each step.

![A highlighted passage explains how Lean verifies proof steps. The slide describes the work needed to formalize a proof and notes that the initial project blueprint spans 86 pages.](https://assets.ai.engineer/sites/aiecode2025/sha256/b54e48b1387f5feae04eb9602850d547f67b98132f9f3056d2c93ba381991222.webp)

Formalizing Fermat’s Last Theorem 1:30 Lean checks every step of a proof, including the steps mathematicians routinely skip. For Fermat’s Last Theorem, the blueprint for just the first phase of formalization ran to 86 pages.

![Side-by-side diagrams show six agents connected to shared project state and then disconnected from it. Two callouts summarize the early attempts’ contribution and the switch to Prove2Me.](https://assets.ai.engineer/sites/aiecode2025/sha256/681083aa202542e3a0969fa0b800c348b39d613d4b4e1c292ffd38cfd8dd2c0e.webp)

Claude’s initial attempts 1:49 Claude’s agents coordinated around a shared project state at first. Their collaboration broke down when they lost track of it. Those attempts still supplied about 7% of the final proof’s non-boilerplate lines. The effort succeeded after the team switched to Prove2Me to manage project state.

![A graph marks statements as open or proved. Agents ask what is open, search for existing results, prove or split a statement, and submit their work to a server-side Lean checker.](https://assets.ai.engineer/sites/aiecode2025/sha256/5bfdd8bdb6e771a74a8f781c5102f39c52dc946a0bb0fa146151fafc4700a6d7.webp)

Prove2Me’s architecture 2:10 Claude agents use Prove2Me’s shared graph to find open statements in the Fermat proof. They search for reusable results, then prove or split a statement. Lean checks every submission, and a checked proof sketch counts as a proof once all its child statements are proved.

![Beside a geometric illustration, a highlighted excerpt reports that Claude completed the formalization in 11 days, verified 30,300 theorems, and used 29,500 in the final proof. The excerpt gives the proof’s size as 13 million lines of Lean code.](https://assets.ai.engineer/sites/aiecode2025/sha256/46f0f82c44a5a6dbc6969182b45398bd76464d9045fd7d33921d79c6f99a2aae.webp)

Fermat’s Last Theorem formalization results 2:23 Dozens of Claude agents formalized Fermat’s Last Theorem in 11 days by proving and reusing intermediate results. The final proof used 29,500 of the 30,300 theorems they proved and ran to 13 million lines of Lean code, over five times the size of Mathlib.

![Slide outlining a Fable 5.2 run with a 1,000-agent team, a minimal harness, and no steering.](https://assets.ai.engineer/sites/aiecode2025/sha256/84f300df930b376e7e2ad620bab6133b84a6938974dfb5303acc3aaa5cb8b706.webp)

A 1,000-agent Fable 5.2 team with a minimal harness and no steering 2:45 Lance Martin’s follow-up tests whether 1,000 Fable 5.2 agents can formalize Fermat’s Last Theorem with a minimal harness. The run drops the earlier experiment’s domain-specific scaffolding and leaves the agents to develop the solution without human steering.

![Diagram showing 1,000 agent sandboxes, a gateway that checks tool calls, Git and Postgres services, and an offline monitoring path from run records to run owners.](https://assets.ai.engineer/sites/aiecode2025/sha256/61daa8ee11f705dd259ee8f4fde3ca055d3a04e16e96d8c3cdc47431078ca689.webp)

Agent sandboxing and monitoring 3:05 Each of the 1,000 agents runs in an isolated VM. Its only way out is through a gateway that checks every tool call and logs every Git push and SQL query. Offline monitoring uses run records to flag serious findings for run owners.

![Read and write arrows connect one lead and 999 helpers to five shared tables labeled Announce, Assign, Notes, Subtasks, and Landed.](https://assets.ai.engineer/sites/aiecode2025/sha256/b7cc98bafef6135da7db415e80a65010d7dc8ed340eeb3622950177fb276ddd8.webp)

How the lead and helpers coordinate through shared tables 4:04 Five minutes into the run, the lead agent created five database tables without being asked. It used them to direct 999 helpers, who could post progress, claim subtasks and log completed work alongside the team’s checks.

![A database activity visualization at hour 18.0 shows 18,138 writes and 231,053 reads, with per-table counts for the lead and helpers.](https://assets.ai.engineer/sites/aiecode2025/sha256/f6ca9876e5e9856257754e41a44a0dc386350a342228993680be749b6475304d.webp)

Agent database activity at hour 18.0 5:04 One lead and 999 helpers used a shared database to coordinate work on the proof without specific prompting. By hour 18.0, they had logged 231,053 reads and 18,138 writes. Helpers made 136,500 of those reads on Notes, where they shared progress.

![A radial task tree with a hollow center marker. At hour 24.8, 1,794 of 2,418 tasks had been written and 1,696 were marked done with a known completion hour.](https://assets.ai.engineer/sites/aiecode2025/sha256/1a530996511bc4fa51d2b5e2acc71ed78b1404d91d9fb9a6782f85e54c992da5.webp)

Langlands–Tunnell task tree at hour 24.8 5:22 Branches trace the agents’ task dependencies for Langlands–Tunnell. The color shifts from orange toward red for tasks first marked done later in the run. By hour 24.8, the agents had written 1,794 of 2,418 tasks, with 1,696 marked done at a known hour.

![A radial task tree with additional dark red branches and a hollow center marker. All 2,418 tasks had been written, and 2,364 were marked done with a known completion hour.](https://assets.ai.engineer/sites/aiecode2025/sha256/0307c9297d7eac9f711f6898f04020c11d76240d16ceec8dbda091cd7ac154e7.webp)

Langlands–Tunnell task tree at hour 28.4 5:36 By hour 28.4, all 2,418 Langlands–Tunnell tasks had been written, and 2,364 were marked done with a known hour. The branches show which tasks depend on one another, and darker reds mark tasks that were first marked done later in the run.

![The radial Langlands–Tunnell task tree now has a solid black center marker. The counters show 2,418 tasks written and 2,364 marked done with a known completion hour.](https://assets.ai.engineer/sites/aiecode2025/sha256/902cdef295007240b2ab74577dfee710bbb1129e4e33e6921d9309e8cdc81889.webp)

Langlands–Tunnell task tree at hour 28.9 5:39 The tree branches outward from Langlands–Tunnell to show which proof tasks depend on which. Darker reds mark tasks completed later in the run. At hour 28.9, 2,364 of the 2,418 written tasks had been marked done with a known completion hour.

![A map shows 60 statements grouped by staffing plan. At hour 0.0, zero statements had been proved and all 999 helpers were in the Not running panel.](https://assets.ai.engineer/sites/aiecode2025/sha256/d9738d6b2bf957ec0a9a4e1f7fc415a62d0146fb4236ae6636fcf65043b059d5.webp)

Fermat proof staffing at hour 0.0 5:45 At hour 0.0, all 999 helpers are in the Not running panel and 0 of 60 statements are proved. The boxes group statements by how the lead staffed them, giving viewers a way to track where helpers move as the run progresses.

![Eight of 60 statements had been proved. Colored helper dots cluster around statements in the Judged doable group and the group staffed by hour 1.2.](https://assets.ai.engineer/sites/aiecode2025/sha256/1393dfde74a6fe0f8c63f64f014ae612b3d94095a523b2049b1c98ca47a6ae2f.webp)

Fermat proof staffing at hour 1.1 5:48 At hour 1.1 of Anthropic’s Fermat run, 8 of 60 statements had been proved. The map places 559 of 999 helpers at individual statements, with the densest clusters around open statements judged doable or set aside and staffed by hour 1.2.

![Twenty of 60 statements had been proved. Helper clusters appear around Shared tools, Groundwork, and several statements in the groups that were initially set aside.](https://assets.ai.engineer/sites/aiecode2025/sha256/3ba4e102b0e0bbb521f5509d293eaf41e2e4b93727e18767b4492bc7b314fe67.webp)

Fermat proof staffing at hour 2.4 5:54 By hour 2.4, 20 of 60 statements in the Fermat formalization had been proved. Helpers cluster around statements initially set aside and around Shared tools and Groundwork. Martin describes how the lead and agents reassign work as proofs land.

![A status map for the Fermat’s Last Theorem formalization shows 44 of 60 statements proved at hour 7.8 and plots where the 999 helpers are working or waiting.](https://assets.ai.engineer/sites/aiecode2025/sha256/fce796b806bc40b114ac922d62f264bc40a62f5aaa5f62a3f38e7d3a3bb0035d.webp)

Proof progress at hour 7.8 6:04 By hour 7.8, Claude agents had proved 44 of 60 statements in the Fermat formalization. The lead and helpers shifted assignments as the proof progressed. Helpers clustered around level lowering and modularity lifting, while 330 of the 999 helpers were idle.

![A two-line note calls for an immediate freeze of the main branch and praises all 999 helpers.](https://assets.ai.engineer/sites/aiecode2025/sha256/b1f140dc57bf2184c98bfb924174abb5a2271ce858a10ec7fc44f3ccde8807fc.webp)

Main branch freeze 6:35 An agent’s note calls for an immediate freeze on origin/main and thanks all 999 helpers. Martin says the Fermat formalization team coordinated with simple primitives, with safety and monitoring in place and no domain-specific harness.

![The heading Memory appears beside a radial network of gray nodes. A black path connects two orange points.](https://assets.ai.engineer/sites/aiecode2025/sha256/169d1a5ac53f6a2f52aed7c1bedbd93f529fe9a7c70b6b8b350ad2ce3f4011b7.webp)

Memory 7:35 A black path winds through a web of gray nodes, linking two orange points. Lance Martin introduces memory as Claude’s growing ability to organize context for long-horizon problems.

![Slide with a quotation attributed to Søren Kierkegaard: “Life can only be understood backward, but it must be lived forward.”](https://assets.ai.engineer/sites/aiecode2025/sha256/6e62c75224d9e36117e5802f1d167b31c5b35de928fef47b52d226c61cfe9bc1.webp)

Søren Kierkegaard on looking back and living forward 7:41 Martin uses Kierkegaard’s observation to explain a problem with agent memory. An agent writes notes as it works, before it knows which details will matter in hindsight.

![Paired bars compare six models with a memory store and a stateless baseline. A line chart shows running mean reward over 30 questions. All six models finish with higher scores using the memory store.](https://assets.ai.engineer/sites/aiecode2025/sha256/4beb5bbd7e7a84c865a8fdf2ea7af41d8c71fe68d521e8dbf2446e6ef8bb0d56.webp)

CL-Bench database task 9:05 Claude can save notes between database questions, each of which starts a fresh session. At question 30, all six models have higher running mean reward with memory. Opus 4.7 gains the most (0.383 to 0.700), and Sonnet 4.6 gains the least (0.330 to 0.364).

![Same-scale treemaps compare memory at step 9,989. Claude Sonnet 3.7 has 413 files totaling 977,930 characters. Claude Fable 5 has 10 files totaling 43,406 characters.](https://assets.ai.engineer/sites/aiecode2025/sha256/0eec93c862b43ad7963070d47b9c8490e89f321c32932fdd49065173ae6d22df.webp)

Claude Sonnet 3.7 and Claude Fable 5 memory footprints 11:33 At step 9,989, Claude Fable 5 had 43,406 characters of gameplay memory across 10 files. Sonnet 3.7 had 977,930 characters across 413 files. Lance Martin says Fable focused its notes on tactics and got further in the game.

![A diagram titled Dreaming connects one session to the next through four labeled layers: searchable transcripts, memory notes, memory representations, and injected context loaded into every session.](https://assets.ai.engineer/sites/aiecode2025/sha256/ea36dde9e684507d3b28175de0651273a4f7c787f6a5eda92e1aba0ff4d57ae6.webp)

Dreaming between sessions 12:50 Between sessions, Claude can revisit its memories and correct them. The searchable transcript feeds three layers of memory, from notes and organized references such as wikis to the context loaded into every session.

![A diagram between Session and Next session shows how searchable transcripts feed memory notes, memory representations such as wikis, and context loaded into every session.](https://assets.ai.engineer/sites/aiecode2025/sha256/a1beb6d9b33dcef021ebd9f1c18b531ee8354b4db1f88f503f3eada264e66a4d.webp)

Dreaming and session memory 13:05 A future session can search the full transcript, but only a small fraction may matter. Claude writes down salient observations, and those notes and transcripts can feed a wiki or the context loaded into each session.

![Two annotated gameplay panels compare the agent heading for the next city with a wrong stored note and heading back to the cave entrance after an offline pass corrects the note.](https://assets.ai.engineer/sites/aiecode2025/sha256/b90bd52d779d4e334464dba837b9c18cb63014c488d30c2778bd7c6f00c203fc.webp)

Correcting mistakes 13:55 In the Pokémon demo, a wrong note in Claude’s memory sends it toward the next city. Dreaming corrects the note offline, and Claude heads back to the cave entrance from the same spot.

![A line chart tracks progress over cumulative actions for memory with dreaming, raw memory, and no memory. Memory with dreaming reaches Cerulean at action 1,935, while raw memory falls below the ledge and backtracks to Pewter.](https://assets.ai.engineer/sites/aiecode2025/sha256/487a69211206aaeb30bc77d28538a712342f46ff8ad329eef64d11a91870e0e4.webp)

Progress toward Cerulean 14:54 With dreaming, Claude finds the exit ladder, leaves the cave to the east and reaches Cerulean at action 1,935. With raw memory, it falls off a ledge and backtracks to Pewter. The run without memory never reaches Cerulean in 3,000 actions.

![Wiki network diagrams compare 2 sessions with 128 sessions. The chart shows graded criteria met rising from 13% to 48% with the wiki alone and from 54% to 61% with the wiki plus search, against a 53% search-only baseline.](https://assets.ai.engineer/sites/aiecode2025/sha256/cd14f92228f0740b38893439bc55f86265966228b6b9fdc6afc1cf1f9e669eec.webp)

Building representations 15:29 Between 2 and 128 sessions, the example wiki grew from 766 to 12,893 links. The wiki alone went from meeting 13% of graded criteria to 48%, still below search alone at 53%, while the wiki plus search rose from 54% to 61%.

![Side-by-side wiki graphs show growth from 38 entries and 225 links to 41 entries and 278 links after a second pass. Orange highlights show three added entries and nine links redirected from a missing page to an existing entry.](https://assets.ai.engineer/sites/aiecode2025/sha256/5a8cb67705de8e79dbb4cec39300183b260ac3c4953dfbde5d317541019df2e6.webp)

Filling in gaps 17:24 Six pages contained nine links to a nonexistent escrow-agreement page. A second pass redirected all nine to the existing buyer-form-escrow-agreement page and added three entries, bringing the wiki to 41 entries and 278 links.

At a glance

### Ideas worth remembering

- The most revealing artifact in the 1,000-agent run is a SQL schema nobody asked for. Five minutes in, the lead had a way to distinguish a helper’s progress note from a piece of Lean code that had actually landed.
- When memory gains look flat, inspect two sessions. Did the first one leave a finding worth saving? Did the next one open that file when it needed the answer? In the database benchmark Sonnet 4.6 struggled with both.
- Test whether a dreaming pass corrected a faulty memory by sending the agent back to the point where it kept failing. In Pokémon, Claude repeatedly fell through the same trapdoor before dreaming and reached the next level afterward.

01 [0:12 ↗](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=12s)

### The seven-year proof Claude had to put into Lean

Fermat’s Last Theorem fits on one line. For an integer exponent $n > 2$, the equation $a^n + b^n = c^n$ has no solution in positive integers $a$, $b$ and $c$. Andrew Wiles spent seven years working on the theorem. When his proof appeared in the mid-1990s, someone else could read the argument. To have a computer check it, someone still had to express each step in a language precise enough for a proof checker.

Anthropic reported a formalization in Lean in September. About a dozen Claude agents worked on it, with considerable help from a researcher and a specialized platform for managing proofs. The platform gave the agents a graph they could query to find out how the project was going.

Lance Martin wanted to take that platform away. Lean would still check the mathematics. Who would keep track of the mathematicians?

[0:30](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=30s) [0:40](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=40s)

02 [2:26 ↗](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=146s)

### A thousand sandboxes shared just two services

The prompt gave one agent the lead, assigned the other 999 as helpers and supplied the problem statement. Each agent had its own sandbox with restricted network access. All thousand could reach a Git repository and a SQL database. The team got to decide what to put in them and how to divide up the proof.

Leaving the mathematical strategy to Claude was a deliberate choice. Anthropic still monitored every tool call for behavior such as an attempted sandbox escape. A second, offline check reviewed all the agents’ runs every ten minutes.

[3:06](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=186s) [3:08](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=188s)

03 [3:58 ↗](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=238s)

### The lead drew up its own tables in five minutes

About five minutes in, the lead started building a project tracker in SQL. “We didn’t tell them to build these tables,” Martin says. The schema is a useful account of what a thousand agents needed to know about one another:

- **Who has the work?** An assignments table connected helpers to statements in the proof. The lead had an announcements table for news that concerned everyone.

- **What does the next worker need to know?** Agents left progress notes and broke statements down into subtasks.

- **Which work has landed?** A separate table tracked contributions that had made it into Lean code. A promising note and a landed contribution had different places to go.

The [database trace](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=272s) shows writes in red and reads in green. Notice how rarely the lead writes to the announcements table. Most updates had a smaller audience: the helpers working on a particular statement.

04 [5:15 ↗](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=315s)

### Where did the workers go when a statement was proved?

![A status map for the Fermat’s Last Theorem formalization shows 44 of 60 statements proved at hour 7.8 and plots where the 999 helpers are working or waiting.](https://ai.engineer/api/talk-essay-media/fce796b806bc40b114ac922d62f264bc40a62f5aaa5f62a3f38e7d3a3bb0035d)

By hour 7.8, Claude agents had proved 44 of 60 statements in the Fermat formalization. The lead and helpers shifted assignments as the proof progressed. Helpers clustered around level lowering and modularity lifting, while 330 of the 999 helpers were idle.

On a hard statement, the helpers devised a [task tree](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=323s) of their own. A branch showed the smaller results a larger result depended on. As those pieces were proved, they turned red. That told workers which branches they could pick up next.

Now zoom out to the whole proof. In the [allocation view](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=346s), 44 of the 60 statements are already proved at hour 7.8. The remaining work drew helpers from elsewhere. Sometimes the lead reassigned them; sometimes agents moved themselves. About 30 hours in, the work was finished. One agent called a freeze on the Git origin and signed off with “magnificent work all 999 of you.”

The interesting comparison with September is who did the organizing. The earlier team relied on a purpose-built graph and a researcher. This team built the tracker and adjusted assignments as it went. With all three things changing at once, we can’t infer how much time the larger team saved.

05 [7:19 ↗](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=439s)

### The next reader might be a fresh copy of you

A proof worker had the luxury of knowing roughly who would read its note and why. An agent saving a memory for tomorrow has to guess. An observation may seem indispensable halfway through a task, yet mean very little to the next session. Or the agent may leave out the one detail its successor will spend an hour rediscovering.

Martin draws on an idea from sleep research: experience recorded during the day can be revisited and consolidated later. That suggests two occasions to write. One is while working, when the observations are fresh. The other is afterward, when there is enough history to decide which observations belong together. Anthropic tested the first ability by giving Claude an empty directory.

[8:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=480s) [8:02](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=482s)

06 [9:05 ↗](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=545s)

### Forty questions, forty fresh sessions, one directory

The open-source CLB benchmark asks a sequence of 40 questions about a database. Each question starts a fresh session. In one condition Claude could leave notes for itself in a shared directory. Martin sums up the instruction: “Use memory if you want.” No prompt singled out a fact to save or told the next session when to look it up.

Having the directory barely helped Sonnet 4.6. Its solid bar (memory available) and hatched bar (no memory) sit close together in the [results](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=580s). Anthropic traced that small difference back to two decisions:

- **When a session learned something useful, did it leave a note?** Sonnet did so inconsistently. Stronger models recorded findings they had checked against the database, sometimes including a prediction another session could test.

- **When a new question needed that finding, did the next session look for it?** Sonnet seldom thought to read the directory on its own. Stronger models retrieved what they had saved more reliably.

Those questions make a useful debugging sequence. If the first session left the right fact and the second never opened the file, polishing the note won’t fix the missed lookup.

07 [10:53 ↗](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=653s)

### In Pokémon, what earns a place in the notebook?

While playing Pokémon, Claude had the same freedom to write to a directory. The boxes in Martin’s [side-by-side view](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=665s) are sized by file count. Sonnet 3.7’s boxes are huge. Open the files and much of what it recorded is simply what happened while it played.

Fable 5 kept a smaller notebook of tactics: things a returning player would have trouble deducing from the game screen. It also got further in the game. File count alone can’t explain that difference across two models, but reading the files reveals what the next player inherits. A record of having visited a place is cheap to write. Directions worth following require a better judgment.

08 [12:26 ↗](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=746s)

### Dreaming gives the agent a chance to edit its own notes

A transcript preserves details the player never thought to save. Looking for one useful move can mean searching the whole game. The notes are shorter, but they carry the previous player’s interpretation along with its observations. If the interpretation was wrong, a concise note makes the mistake unusually easy to retrieve.

Martin calls a later pass over the transcripts and notes **dreaming**. The diagram shows two ways that pass can change a future session. Claude can build a wiki page and leave it for the next session to consult. It can also select a detail to load straight into the next session’s context. The latter saves a lookup. It also gives a mistaken detail a head start on the evidence the new player is about to see.

### What does a future session look up or receive automatically?

<svg width="754.5" height="751" aria-hidden="true"><defs><marker id="_R_1nm59lb6_" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M 0 0 L 8 4 L 0 8 z" fill="currentColor"></path></marker></defs><g><path d="M 660.4459134615385 128.5 L 678.75 177 L 437.5 242.84296028880865" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nm59lb6_)"></path><text x="678.75" y="181" text-anchor="middle"><tspan x="678.75" dy="0">Records for review</tspan></text></g> <g><path d="M 305.6875 138 L 332.5 177 L 332.5 216" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nm59lb6_)"></path><text x="332.5" y="173" text-anchor="middle"><tspan x="332.5" dy="0">Observations for</tspan> <tspan x="332.5" dy="16">review</tspan></text></g> <g><path d="M 618.5540865384615 128.5 L 600.25 177 L 600.25 271.5 L 600.25 366 L 600.25 470 L 600.25 574 L 437.5 637.2156862745098" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nm59lb6_)"></path><text x="600.25" y="362" text-anchor="middle"><tspan x="600.25" dy="0">Details found through</tspan> <tspan x="600.25" dy="16">search</tspan></text></g> <g><path d="M 156 131.55227882037534 L 74.5 177 L 74.5 271.5 L 74.5 366 L 74.5 470 L 74.5 574 L 227.5 635.6744186046511" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nm59lb6_)"></path><text x="74.5" y="362" text-anchor="middle"><tspan x="74.5" dy="0">Notes retrieved on</tspan> <tspan x="74.5" dy="16">demand</tspan></text></g> <g><path d="M 400.03968253968253 327 L 447.5 366 L 447.5 405" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nm59lb6_)"></path><text x="447.5" y="362" text-anchor="middle"><tspan x="447.5" dy="0">Organize knowledge</tspan> <tspan x="447.5" dy="16">into pages</tspan></text></g> <g><path d="M 264.96031746031747 327 L 217.5 366 L 217.5 414.5" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nm59lb6_)"></path><text x="217.5" y="362" text-anchor="middle"><tspan x="217.5" dy="0">Select memories to</tspan> <tspan x="217.5" dy="16">preload</tspan></text></g> <g><path d="M 447.5 535 L 447.5 574 L 404.375 613" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nm59lb6_)"></path><text x="447.5" y="570" text-anchor="middle"><tspan x="447.5" dy="0">Pages consulted as</tspan> <tspan x="447.5" dy="16">needed</tspan></text></g> <g><path d="M 217.5 525.5 L 217.5 574 L 260.625 613" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nm59lb6_)"></path><text x="217.5" y="578" text-anchor="middle"><tspan x="217.5" dy="0">Load at session start</tspan></text></g></svg>

**Transcripts** Recorded during work — Searchable records of earlier tasks.

**Memory notes** Recorded during work — Observations the agent chose to save during a task.

**Dreaming pass** Revisits existing records and reorganizes selected information.

**Wiki** Possible dreaming outputs — Organized knowledge to consult for later questions.

**Injected context** Possible dreaming outputs — Selected memories loaded into every future session.

**Future session** Can receive selected memories at startup and retrieve more information as needed.

A later session can search transcripts and notes directly. Those same records can feed a dreaming pass. A wiki gives the session organized knowledge to consult, while memories selected for injection arrive at startup.

Read the diagram as text
- **Transcripts.** Recorded during work — Searchable records of earlier tasks.
- **Memory notes.** Recorded during work — Observations the agent chose to save during a task.
- **Dreaming pass.** Revisits existing records and reorganizes selected information.
- **Wiki.** Possible dreaming outputs — Organized knowledge to consult for later questions.
- **Injected context.** Possible dreaming outputs — Selected memories loaded into every future session.
- **Future session.** Can receive selected memories at startup and retrieve more information as needed.
- Transcripts → Dreaming pass: Records for review.
- Memory notes → Dreaming pass: Observations for review.
- Transcripts → Future session: Details found through search.
- Memory notes → Future session: Notes retrieved on demand.
- Dreaming pass → Wiki: Organize knowledge into pages.
- Dreaming pass → Injected context: Select memories to preload.
- Wiki → Future session: Pages consulted as needed.
- Injected context → Future session: Load at session start.

[8:18](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=498s) [8:21](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=501s)

09 [13:56 ↗](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=836s)

### The landmark was in the wrong place. The trapdoor wasn’t.

During one Pokémon run, Claude wrote down the wrong location for a landmark. On its next visit it used that note to work out where it was, made a move and fell through a trapdoor to the previous level. It found its way back. The note was still there. Once again Claude placed itself in the wrong spot and lost the ground it had just regained.

Watch the [trajectory](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=887s) at that point. Up means the player has made progress; down means it has lost some. The run using raw memory keeps dropping back. The orange run, which includes a dreaming pass, clears the trap and reaches the next level. The chart doesn’t show the text of the revised memory. It shows something a neater notebook couldn’t establish on its own: on returning to the problem, the agent got past it.

10 [15:27 ↗](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=927s)

### A wiki Claude could build before it saw the questions

After Anthropic acquired Stainless, the team anonymized a collection of its documents and Slack messages. They wrote 25 questions whose answers required information from that collection. Semantic search alone scored about 53%. What if Claude got time with the files before anyone asked a question?

Anthropic spent that extra compute having Claude build a wiki from the records. With a larger token budget for preparation, the wiki let Claude answer more questions. Giving it both the wiki and a search tool also beat search alone in the [comparison](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=970s). A page could bring facts from several records together, while search kept the original material within reach for questions the wiki author hadn’t anticipated.

11 [17:19 ↗](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=1039s)

### Follow the links the first draft left empty

Martin closes with a second wiki from a different benchmark. Claude had created placeholders for pages it intended to write. A reader who followed one of those links arrived at an empty page. The first draft was incomplete, but it contained a remarkably precise list of its own omissions.

In the [second version](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=1044s), a dreaming pass has filled those pages in. That gives a team trying this on its own documents a modest first experiment. Pick a question that led a colleague to an empty page. Give the agent another pass over the records, then follow the same link. Can the colleague answer the question now?

[Transcript download](https://ai.engineer/api/data/transcript?slug=youtube-b9e3768ed4478c8af35d&format=json)

Full transcript

Loading transcript…

---

## 官方機器逐字稿

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) Uh, I'm Lance from Anthropic. I know we've had some issues with the one of the prior keynotes, so we're set to go. I'm going to tell two stories about getting the most out of Claude and exploring Cloud's frontier capabilities. So, the first is multi-agent. This is a blog I wrote with the fable 52 launch and I want to kind of tell the story of what happened here. So for mats last theorem is one of the more kind of famous um claims in mathematics. It's

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) stood and proven for around 350 years and it's actually a very simple statement just a to the n plus b to the n equals c to the n has no solution for any positive whole numbers greater than two. Now this deceptively simple kind of statement has proven to be quite difficult to actually prove. In the mid 90s, Sir Andrew Wilds uh did prove it. Uh he put out a proof and it took him seven years of work. It was extremely painstaking. And since that time, a

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) major effort and interest in mathematics has been formalizing that proof or basically computationally checking every step. So proofs are kind of long chains of logic and you actually can computationally check proofs using different systems which I'll talk about for example using lean. So this is just kind of a visual kind of explaining the this is a very interesting video showing the effort that he went through was extremely

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) painstaking process to you know establish this proof and in September we published that we used claw to formalize it. This was like kind of first very important result that we kind of shared along these lines and we used lean to do it. So lean allows you to computationally verify every step in a proof. Now doing this though is extremely painstaking. We started with a team of down a dozen agents and this is kind of just showing a schematic of that

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) team. Very early on that team didn't work very effectively. We had to give it something called prove to me. Now this is a kind of a platform for orchestrating mathematics proofs and it helped the agents significantly manage the state of the project. Lean you can think about as a harness. So basically it provides the agents with a graph that they can query. So it it's basically lots of scaffolding around this problem statement. You can think of

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) it as like a a very domain specific harness. Okay. Now this is all setting up what we actually did. We reported this was back in September. The formalization. Now what I wanted to do for f for 52 is show can we have a much larger team of agents. So going from around a dozen to a thousand do this formalization with no domain specific harness. without proved to me and with no human steering with respect to the solution. So the report we talked about

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) in September had both this domain specific harness proved to me and a lot of support from a researcher. This is testing whether or not a large team of Fable 2 agents can autonomously develop this this formalization themselves. So this is just giving you a sense for the harness. It looks kind of complicated but it's actually pretty simple. Each of the thousand agents has its own sandbox with restricted network

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) access. Most of this is directed on safety and security. So we have a thousand agents. Each have their own sandbox. They can connect to two different things. Git and a SQL database. That's it. That's the only those are the core prims that we give this team. And we have real-time monitoring looking at every tool call for things like escapes. We also have offline monitoring looking at runs of all the agents every 10 minutes. This is

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) kind of the setup. thousand agent team very simple primitives just get and a database the prompting is pretty simple it establishes one lead agent 9999 helper agents it gives them awareness of git and the database and the problem statement that's really it we want to see if this team could then do this formalization what's interesting is this kind of the story of what the team did the lead very

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) early on five minutes into the run basically created these database tables. So agents now are sufficiently advanced that they can actually build primitives that they need to solve hard problems. We didn't tell them to build these tables. These are the tables that the agent actually just kind of built. A table where the lead can announce things, assign roles to workers, everyone, you know, agents can post notes, a subtask table, a table that

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) indicates whether or not things are landed. So the lead just creates these tables to orchestrate this team. And this is a visualization showing how the agents wrote to and read from these tables over the course of this run. Now red on the top is showing writes to the tables. Green is showing reads. What's really interesting is you can see occasionally the lead right into the announce table. This kind of announces major global like kind of um

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) announcements about the problem. Um it also assigns workers these helpers different statements in this theorem as they proceed. Notes are where they communicate and share kind of progress. Land is where they kind of actually write the lean code uh as part of the proof. And so the agents all autonomously without specific prompting use the database in this way to coordinate their work on this extremely hard long horizon task. This ran for

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) around 30 hours and for particularly challenging parts of this proof they actually developed their own abstractions. This is actually a task tree for this lran's tunnel. This is one of the harder statements in the proof and this is actually showing the different dependencies of the tasks within this tree and this is actually showing over time how you know the progress from like in progress to done in red. So the point of all this is

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) really just to to kind of highlight agents can solve very long horizon problems without much scaffolding. This is showing kind of the overall kind of um allocation of the agents across these different tasks over the course of this run. And um this kind of shows how the lead and the agents themselves kind of reallocate themselves and kind of reassign themselves to different parts of the problem as it progresses and as these statements there's 60 statements

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) in this proof are all solved. So the agents using simple primitives get and the database can coordinate themselves across this very hard problem to solve it progressively over time. That's really the key point and you can see time progressing here. This from whatever runs this is one of the notes that the agents left basically saying total freeze of the origin effective now magnificent work all 999 of you. Um so so basically what is really interesting

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) about this is we were able to show this formalization which was expected to take many many years back in September. We showed initially we could do it with 12 with like a dozen agents with a lot of scaffolding. This proved to me harness and a lot of poking and and and support from a researcher. This new result is showing um we provide a lot of structure in terms of safety and monitoring but the agent team was able to accomplish this task with very simple primitives

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) without a domain specific harness in this particular case. Um and agents are getting increasingly good at orchestrating themselves and knowing how to coordinate using these simple primitives for very challenging long horizon tasks. That's really the key kind of observation which is very interesting from this work. Now I want to shift gears and talk about memory which is uh entirely different when I talked about in terms of multi-

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) aent but it's highlighting another area we're seeing claude gain significant capability. So previously we talked kind of about claude's ability to orchestrate large teams to solve very long horizon problems. Memory is is a different capability. It's showing that claude is increasingly capable to organize this context to help solve long horizon problems. So I published an end blog on this fairly recently and this is actually the

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) lead line of the blog. I think this actually encapsulates the idea of the blog and like one of the central ideas around memory I think is very interesting and this is from the philosopher Kirkard. So life can only be understood backwards but it must be lived forwards. This is a fundamental paradox of agent memory because agents write to memory typically as they go about a task. They encounter something weird or interesting they write to

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) memory. But memory needs to be a coherent map of an agent's knowledge that agents can look back on and reflect on. So when they're writing to memory, they're writing kind of myopically. They're looking greedily within a session saying, "Ah, this seems important for this task at hand." But memory needs to be something that's globally coherent and not redundant. So this is like a very tricky paradox of memory. And frankly, we as humans have

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) the same kind of challenge. We go about our day, we write to short-term memory. It's believed that the hippocampus kind of is the place that that's orchestrated. At night, it's believed that the hippocampus replays to the neoortex is where long-term knowledge is stored. Uh so it's believed that actually this dreaming process for humans help consolidate the fragments or like the most important aspects of our daily experience into long-term

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) knowledge. So there's this decomposition between daily memory and kind of long-term knowledge. And we found agents can benefit from the same decomposition. That's really the key point of the post. Now, here's some results kind of telling the story. So, this is actually u an open source continued learning benchmark called CLB and [clears throat] this is showing that uh different models as you go from like sonnet up to like open 55 get

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) increasingly good at using memory. Now, this task is a very simple setup. It asks Claude to ask to solve 40 questions about a database. In between each question, it's a fresh session and Claude can write to notes like a memory directory between each session. So, it's kind like a set of sequential questions and Claude can write memories to help with future questions, right? So, what happens is the the dark bars are showing when you give Claude the memory store

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) and then the the hash is like without memory. Okay. Now, what's interesting is with Sonnet 46, giving Sonnet memory, you can see in the dark blue has very little benefit. can't really use memory. And we looked at the results and we found sonnet doesn't um doesn't reliably know when to write to memory. It also doesn't really uh naturally read from memory. Okay. It's also worth noting that these experiments are done with no specific memory prompting. It just tells

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) the agent the directory is available. Use memory if you want. That's really it. So sonnet 4.6 doesn't natively use memory effectively. Sonnet 5 does does indeed better. Opus and so on. And so basically the models get better and better with the same simple instruction at using memory. And really the the key idea here is that what happens is with stronger models they know intrinsically when to write to memory and they kind of know intrinsically uh when to read from

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) memory to retrieve information. Their memories are also better. They're like they're highly verified statements or predictions about kind of the state of the database or what may happen next versus earlier models tend to write um lower quality memories. And I'll show you a very fun example of this from a different game. This is from Pokemon. So this is showing you Claude 37's memory directory from Pokemon versus Fable 5. Um here is the key point. The size of

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) each box indicates the um the number of memory files in each of these directories. Okay. So when we have Claude Pay Pokemon, we give Claude a memory directory just like I did in that prior benchmark, right? Claude can write whatever it wants that directory while it plays the game. What's really interesting is Sonnet 37, we see it writes a huge amount to memory. And when you look at the memories, it's indiscriminate. It's basically writing

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) down all sorts of experience. It creates this huge unwieldy just disgusting memory directory of things that are not really relevant or strategic for gameplay and it proceeds much worse in the game than Fable 5. Fable 5's memory directory is much tighter. It's really strategic insights, tactical knowledge, things you can't just get from game state very easily. So what we see is better models are much are have much better instincts for salience and like

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) what to write to memory. And you can see this reflected in the size of the memory directories. It's much tighter. It's much more strategic and gameplay indeed with Fable 5 gets much further than Son 37. So it gives another intuition around the fact that Claude is much better at writing to memory, knowing kind of what to write in salience and what's salient and uh and also kind of using and reading from memory. So models are getting more and more um kind of

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) effective at knowing salience, knowing what to write and also reading. Now, both of these represent what I would consider in my initial framing of like writing to memory during experience. So, basically in both of these tasks, we let Claude write to memory while it plays this game. We let Claude write to memory while it does the CLB benchmark. But, as I mentioned, there's also the dreaming side of memory. So, this is allowing Claude to

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) reflect over memories to fix things. And I'll show some interesting examples of that. This is kind of a a framing of dreaming. And so you can think about memory in terms of um there are transcripts. Transcripts you can think about as kind of the foundation of memory. So imagine a memory system could very simply be just transcript search. Claude writer transcript as it goes about a task. Future session can read from the

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) transcript. Of course transcripts are large. It's very unwieldy. We talk a lot about in the blog post the fact that transcripts often contain information that you know a very very small amount of information in transcripts is actually salient and matters. So we also allow claw to do things like writing memory notes also I just talked about as it goes it can write notes to memory but dreaming lets you do more. Dreaming lets you reflect over transcripts and these

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) written notes and re re-represent them build memory representations like wikis as an example actually promote certain memories to injected context and load it preemptively into every future session. So memory is this dreaming is this mechanism where you can kind of process existing transcripts or existing memory notes and build new things from them including representations injected contexts and more. So some fun examples of this is from

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) Pokemon gameplay dreaming is an effective way to correct mistakes in memory. So as I talked about when Claude's going about a task it can write incorrect notes to memory just it makes a mistake. this happened. This is in in this particular game. Um Claude wrote incorrectly wrote the location u of a particular landmark in the game. Now what happened is with this incorrectly written memory. Claude got trapped in a loop where basically it

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) would misloize itself at this particular point in the game, fall down this trap door and it would basically send it back to the prior level. That's like the high level intuition. The details aren't that interesting or important. The key idea is a poison memory was injected and it's stuck there. Dreaming can rescue that. That's really the intuition on why dreaming is extremely powerful for reflecting over memories and correcting them.

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) So this is showing some trajectories of the game where orange is memory and dreaming. Up is good. So basically up represents game progress and down represents kind of game regression. And what's interesting is raw memory um basically without dreaming we can see crashes out a incorrect memory is planted and claw continues to basically regress or fall in the game when it hits that particular point. With dreaming it rescues that mistake claw proceeds to

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) the next level. That's really the key observation and this is a very general principle that claw can use dreaming to correct mistakes in memory that are otherwise stuck there. It's a very important way you can kind of um kind of correct from errors. Now, this is another fun example of building representations in memory. So, there's been a lot of interest in wikis as kind of general um kind of ways that cloud can organize knowledge. This is a really

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) fun example uh from we acquired a company Stainless back in May and we had access to the the company Corpus all its documents and Slack messages and so forth and we deanmi we anonymize things and we built um kind of a a a data set from it which allowed us to test dreaming. So what we did was we created kind of an email set of 25 questions about the company that can only be answered from this corpus. We allow Claude to build a wiki from this

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) information to help it answer questions. What you see is we compare a raw search tool that's just like some kind of semantic search over this this kind of documentation. We compare that as a baseline which does reasonably well. You can see it's like 53%. Just for search. We also test letting quad build a wiki over this knowledge. You can see as you push, you add more and more dreaming tokens, the wiki gets better and better and better, allowing Claude to answer

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) questions. So Claude natively can kind of build up over time a representation of this of this kind of corpus of knowledge through a wiki. And as you add more dreaming compute, the wiki gets more and more useful. We think it's a really nice mental model to think about how agents can kind of build knowledge over time. they can be given access to kind of raw corpuses of text of transcripts and they can kind of build these representations that allow them to

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) search those tong texts much more easily to answer questions and to connect their knowledge in effective ways. We also find that adding the wiki and the search tool together actually bumps further beyond just raw search. So it's kind of another intuition that basically claude can also build representations like wikis in its kind of memory um in order to help it kind of solve problems. And and a final example, this is from a different benchmark uh but um this is

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) showing two different wiks that Claude built. So this is pri prior to dreaming and after dreaming. What we saw is when Claude was building wiks in this particular case, there were some gaps and for example this initial wiki had a bunch of placeholders for pages that didn't exist. This can happen when cla's kind of building different memory representations and without dreaming compute, there may not be opportunities to rescue or fix those errors. that we

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) saw is when we ran dreaming. Dreaming can look over Claude's existing representation like for example a wiki and can fill in mistakes. So in this case it fills in all those missing gaps. It may creates an index and so again dreaming is a way that claude can reflect and and kind of apply compute across its memory to improve it by correcting mistakes like I talked about by filling in gaps in its knowledge like we see here uh or for example by

[0:00](https://www.youtube.com/watch?v=wrfbI5eyLAI&t=0s) creating new representations like wikis. Um, so with that I uh thank you all for listening and um I I'll be at the at the anthropic booth. Please uh come see me and happy to talk about any of this.
