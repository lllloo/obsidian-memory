---
title: "Warning: This Pull Request Contains Graphic Content — Stephen Chin & Cassandra Chin"
description: Chin 父女現場版以 Tracetoon 展示 PR 描述如何連結改動與驗證，附二十筆 PR 的評測口述
created: 2026-12-17
updated: 2026-12-17
source: https://ai.engineer/talks/8DEN90VhnRo-warning-this-pull-request-contains-graphic-content
published: 2026-12-15
tags:
  - coding-agent
  - evaluation
---

> [影片](https://www.youtube.com/watch?v=8DEN90VhnRo)，上架日以台灣時間計。AI Engineer 官方閱讀頁由 defuddle 轉存，略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-0c84beaaf9696e9f0346&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/8DEN90VhnRo/hqdefault.jpg)

## Slide chapters

34 slide and demo groups · Timestamps are approximate.

![Stephen Chin and Cassandra Chin introduce an illustrated story about a pull request, a graph and code review.](https://assets.ai.engineer/sites/aiecode2025/sha256/acef0acb3087c4f9238c9be60be9b49ee4e3393e0d872c14084ede41083cbbaa.webp)

Warning: This Pull Request Contains Graphic Content 2:12 Stephen and Cassandra Chin introduce a graph-based approach to code review. The problem starts when an AI agent writes a pull request at the end of a job, after repeated context compression has erased details of what it did.

![Alex wants a story to take to the next conference. Mira asks him to bring a pull request she can review.](https://assets.ai.engineer/sites/aiecode2025/sha256/f4fee78a905ef57fd1eab021b468f183e95e41274565ba5ad820ef2c6818b838.webp)

A case study worth the conference hoodie 3:19 Alex wants to speak at the next AI Engineer conference and earn the hoodie on display. He’s already promised a company case study. Mira gives him a place to start with a pull request she can actually review.

![The factory map places requests, agents, the trace archive, evidence gathering, review and spending at different stations.](https://assets.ai.engineer/sites/aiecode2025/sha256/95409c804cf825322e0ae002d90a307f06ed8f2dacab54d70ab5ba3b260fca1f.webp)

Inside the Token Factory 3:56 The Token Factory turns software development into a workshop. Alex and his agents work above the requests desk, with a trace archive between them and the ledger. Pip gathers evidence and Mira reviews the work. The team is struggling with token costs.

![Mira asks why the change was made and what was checked as Alex points out that the release is waiting.](https://assets.ai.engineer/sites/aiecode2025/sha256/448d0eace927f375f12165186e766df662cd505384865b62d0e236b5e7ff3545.webp)

Why a finished patch still waits for approval 4:36 Alex says the code is ready and the release is waiting on his PR. Mira redlines the description because she can’t tell why the change was necessary or what Alex checked. She won’t approve it until she can trust the explanation.

![The table pairs preview links, command attribution and earlier work with the details a reviewer needs to understand each change.](https://assets.ai.engineer/sites/aiecode2025/sha256/010a970cf9db8372f7676c8dbc7d1341b4518c54353e8209ed4201ee21101d72.webp)

Three questions behind Tracetoon PR #8 5:00 Cassandra’s AI-generated PR description missed details Mira needed to review the patch. How can agents relay preview links? When does the leading cd target determine command attribution? And why doesn’t viewing a commit SHA establish authorship?

![A robot celebrates token consumption while Ledger points out that each new review costs money and the patch is still blocked.](https://assets.ai.engineer/sites/aiecode2025/sha256/ed2aa0b8020850ccc585d9c5da8000b35a2ccc0cbd0f6f3f9366554ff450e911.webp)

What another round of review costs 5:48 Alex examines his token billionaire card while a robot celebrates amid flying coins. A long receipt spills across the counter. Ledger points across the room and protests that every re-review costs money and the pull request is still stuck.

![Alex and Pip sort through scattered records to connect the logs with the version that shipped.](https://assets.ai.engineer/sites/aiecode2025/sha256/bf91f002c5d392a77f5d641367eb4c9bfb502daa41b1afa52a9153f7b7636b8a.webp)

Which request, edit and test belong together? 6:50 Alex and Pip spend the evening piecing together the pull request’s history. One tracks down the logs while the other checks what actually shipped, so they can match each test to the edit and request it belongs to.

![Pip discovers that the shell logged its working directory before running cd, explaining why another repository’s tests appeared in the pull request.](https://assets.ai.engineer/sites/aiecode2025/sha256/e48e53b7655a0dff41063629cd1d4a5f55cd1091bb685acc2f43c428a554f712.webp)

A directory change put tests in the wrong repository 7:03 The shell logged its working directory before running cd. That directory change carried over to subsequent commands, so the pull request credited tests from another repository to this one.

![Mira points out that the passing check ran on an earlier version, sending the description back for another review.](https://assets.ai.engineer/sites/aiecode2025/sha256/3e710011f14ac880c24cc91b0f7229a50f89428208028c24bb31fc4fbeb47a35.webp)

When the passing check predates the latest edit 7:24 Mira spots a second problem. The check passed before Alex’s latest edit. Until he reruns it, the result says nothing about whether the revised code passes, leaving Alex facing another rewrite and review.

![Alex presents Tracetoon to the team as a way to generate descriptions from their agents’ work.](https://assets.ai.engineer/sites/aiecode2025/sha256/fb476ee4714a802d03063c4c1976bcfd611385f3f19e36fec918b74559a96f0b.webp)

Turning agent traces into a pull request description 8:02 Alex introduces Tracetoon as a way to turn the team’s coding agent traces into pull request descriptions. The team proposes adopting the open source tool and contributing what they learn back to the project.

![Tracetoon finds agent sessions, decisions and recorded checks, then drafts a description and illustrates it as a comic.](https://assets.ai.engineer/sites/aiecode2025/sha256/28a6879d237132d6efde40e78eb12600756e470702fd33ecd5ae163d04704f60.webp)

How Tracetoon reads the history of a branch 8:10 Tracetoon pulls the branch’s agent sessions from Codex or Claude logs and distills decisions and recorded checks into fresh context for drafting and reviewing the PR. The comic illustrates Tracetoon’s own PR #17.

![The flowchart moves from branch traces to research, drafting and review. Unresolved evidence sends the draft back for more context.](https://assets.ai.engineer/sites/aiecode2025/sha256/2691bdc77fb8c0eecd207aa2f25d937ff13b41c0350f83d58aa9f2c72c6b5151.webp)

The original Tracetoon review loop 8:49 Tracetoon narrows the agent traces to the branch, then researches, drafts and reviews the PR description. If the evidence leaves a claim unresolved, the reviewer sends the draft back for more context. That cycle can repeat even as the draft gets richer.

![Alex reads the new draft while the robot qualifies its claim that the work has been checked.](https://assets.ai.engineer/sites/aiecode2025/sha256/85c473995ba6533a055c655320ba8ce6186ebddae18d0330e7c3a41f8124e158.webp)

A polished draft still needs checking 9:39 Alex finally has a PR explanation good enough to give him hope of making his talk. The reviewer robot celebrates the polished draft, then hedges on the part that matters most: “Almost certainly checked!”

![A claim that no later run was recorded appears above the command that chained typechecking and tests. Later edits still need validation.](https://assets.ai.engineer/sites/aiecode2025/sha256/bc18f36fc36f6c52203ee3769c0e87ee52f25127c03ff77ae31313d30239f1ca.webp)

A missing test run that was in the trace 9:55 The PR claims no later passing run was recorded. The slide’s && shows that the typecheck passed before the tests ran. That establishes neither the test result nor whether subsequent edits work.

![Ledger counts three previous reviews while Alex asks why refining the wording keeps increasing the bill.](https://assets.ai.engineer/sites/aiecode2025/sha256/cd7eec0aabccc2cd84272c765859dcbed47e5b461ac6267e6fdd71bc04b89e76.webp)

The price of another review 10:27 Ledger has already paid for three reviews, and Alex keeps revising the wording as the bill climbs. Rolls of paper pile up around the conveyor belt while Mira’s queue grows and Alex loses sleep.

![Mira returns the lower-cost draft because it lost the rationale and missed an exception.](https://assets.ai.engineer/sites/aiecode2025/sha256/70fefa30b36f41496e90e53fb79f4bf0072245067b4872d00c72fa7bd1c88227.webp)

What the cheaper writer left out 10:37 Alex switches to a cheaper writing model to cut costs. Mira hands the draft back because it leaves out the reasoning behind the change and misses an exception. The lower price still buys a draft that needs another review.

![Ledger gives Alex one bounded attempt before freezing the agent budget.](https://assets.ai.engineer/sites/aiecode2025/sha256/c8c659e514e875c04a36b4c319409cbd4f12758cf08219ed256625f871ede38f.webp)

One last attempt within the budget 11:25 With one hand on the lever, Ledger gives Alex one last, limited attempt before freezing the agent budget. Alex needs to produce something reviewers can assess or lose the case study for his conference talk. The release is also at risk.

![Mira identifies the missing relationships between facts as Pip proposes preserving those connections.](https://assets.ai.engineer/sites/aiecode2025/sha256/4f58824ab33216a604926050faf1a6af5d355c2923e7e0dcbaa52d55d99158f4.webp)

The records exist, but their connections are missing 11:37 The table is covered in records. Mira points out that the team has the facts but keeps losing the relationships between them. Pip holds up a link as the speakers introduce the idea of using a graph to preserve those relationships.

![The architecture diagram places Neo4j’s embedded graph database and Cypher queries inside the CLI, with no separate graph server.](https://assets.ai.engineer/sites/aiecode2025/sha256/254ad70f2932790efccb5dfc89072a6a38920b123633df6b41955f09ca19c6cc.webp)

Relate inside the Tracetoon CLI 11:50 Tracetoon embeds Relate, Neo4j’s graph database for agents, inside the CLI. The Rust database can run in-process via WebAssembly, so Tracetoon can query the graph with Cypher offline without provisioning a server.

![Arrows connect a request, its rationale, an edit and the submitted code. A fresh receipt identifies the content a check covered.](https://assets.ai.engineer/sites/aiecode2025/sha256/10092259e25556790e0e78b86fb50986cd06ee8c5c091e6f4042ebf82d51bae0.webp)

An evidence graph for the submitted change 13:28 The graph traces a request and its rationale through the edit that made it into the submitted change. A recorded run leaves open whether later edits intervened. A fresh receipt ties the check to the exact content submitted.

![Archy hands Alex a package containing just the relevant evidence and its sources.](https://assets.ai.engineer/sites/aiecode2025/sha256/0697afe8e66261952dbac24e9c97a77bce4ce20c333c881f50c7df1d14c71bf3.webp)

A smaller packet of evidence for each change 14:15 Archy hands over a single packet from a roomful of archives. Relate gives Tracetoon just the evidence for the change, along with its sources, so the agent can draft a pull request without digging through all the logs.

![The diagram gathers rationale, code and checks for command attribution into a brief with behavior, reasoning and sources.](https://assets.ai.engineer/sites/aiecode2025/sha256/8c6bc3ac3a64443367d6eb2169a60a8293a9c6b25fb58f09bac630190d51eeb4.webp)

From a graph neighborhood to a writing brief 14:52 The graph starts with a change and pulls its rationale, code and checks into one brief. For command attribution, the timing matters. The working directory (cwd) is recorded before the command, so the brief flags the cd target or a repo-root mention.

![The graph feeds a writer and two focused reviewers. Their findings converge before checks, a preview and human approval.](https://assets.ai.engineer/sites/aiecode2025/sha256/e26849f35ffbb27a4c9d3074a4d5ac371ce03bcea7ace1ea8dc4f0e9688b2515.webp)

The speakers found that cheaper models hurt writing quality, so they kept a Sonnet-class writer and ran two Haiku-class reviewers in parallel. Both use the draft and the same evidence brief. Their findings feed into corrections, checks, a preview and human approval.

![One reviewer checks claims against the evidence while the other searches for missing changes. They combine their findings.](https://assets.ai.engineer/sites/aiecode2025/sha256/f609652e6bb1d709b43f8dd964f95cb36a574e7ad87e35558f4319126b7ccd22.webp)

Splitting accuracy and completeness checks 17:09 One reviewer checks whether the evidence supports each claim in the draft. The other looks for changes the draft left out. They work from the same brief and combine their findings, catching both overstatements and omissions.

![Mira asks for the rationale, the exception and the checks that passed before making the final decision.](https://assets.ai.engineer/sites/aiecode2025/sha256/31abda4567b09dbe540c3b95005c47e27d463977704695c847f0e4c70405a719.webp)

What Mira still needs to know 18:27 Alex returns with connected evidence, but Mira still has three questions before she decides on the PR. Why did the code change, what’s the exception, and which checks passed?

![The table explains the shell directory, the repository exception, a typecheck and 71 tests, and where to start reading the code.](https://assets.ai.engineer/sites/aiecode2025/sha256/a5028751a2f87ca409608e25b5b9dd84774f15b117a604d2bdc96e648a03916a.webp)

A reviewable answer for Tracetoon PR #8 18:38 The logged cwd reflects the shell before cd runs. PR #8 points Mira to the leadingCd exception in correlate.ts when the target is in the repo or the command mentions a root. The submitted content passed typechecking and all 71 tests.

![Mira knows what changed and where to begin. Alex can explain which checks apply to the submitted version.](https://assets.ai.engineer/sites/aiecode2025/sha256/e5d212d4bd5040bda8fda21f69d7f5dde538dfe7ef2388f2bc838b895640477c.webp)

Reviewing code instead of rebuilding its history 19:07 Mira can start reviewing the code because she knows what changed, why it changed and where to look. Alex can explain which checks cover the version he submitted.

![The benchmark chart compares original and graph-based drafts. Claude rises from 74.2 to 76.2 and Codex from 82.4 to 86.8 on the 100-point composite.](https://assets.ai.engineer/sites/aiecode2025/sha256/b533b8f201a8ffb26dc0cef4cb12f3a116c76bf4d3846149021104ac06bfec1f.webp)

How the graph workflow changed PR quality scores 19:15 Across 20 pull requests, the graph workflow improved both models’ quality scores on a 100-point scale. Claude gained 2 points, from 74.2 to 76.2, while Codex gained 4.4 points, from 82.4 to 86.8.

![The graph workflow lowers mean drafting costs by 38% for Claude and 41% for Codex. The chart excludes evaluator judging and human time.](https://assets.ai.engineer/sites/aiecode2025/sha256/b4132906fde940826db3df3a121f89734194340bf41605f6e761d3ec667fb110.webp)

Mean drafting cost per pull request 19:48 The graph workflow cut mean drafting cost per PR by 38% for Claude, from $0.69 to $0.43, and 41% for Codex, from $0.32 to $0.19. These totals cover the whole drafting workflow but exclude evaluator judging and human time.

![Ledger backs the workflow after seeing higher quality and lower drafting costs. Alex turns his spending card into a bookmark.](https://assets.ai.engineer/sites/aiecode2025/sha256/2eaf5bb60f730e1ebd401595cc9b7b6a643a238eff8217caf7a8071527a11aff.webp)

A budget case for better descriptions 20:12 Better PRs and lower drafting costs win over Ledger, the badger who controls the budget. Alex slips his billionaire card into a book as a bookmark, turning a badge of high spending into a souvenir.

![The slide calls for preserving connections and timing, retrieving facts for the selected change and giving focused reviewers the same brief.](https://assets.ai.engineer/sites/aiecode2025/sha256/9430f0195169539470193ddece35cbd2c72cfd12d70e47392c36544c6c22f78a.webp)

Three ways to use the evidence 21:06 Keep track of where evidence came from and when checks ran. Use the graph to retrieve facts relevant to the change, then give the PR writer and each focused reviewer the same compact brief.

![A conference screen pairs lower drafting costs with higher quality scores for Claude and Codex.](https://assets.ai.engineer/sites/aiecode2025/sha256/64c4988a1d0c519eb00616e7421bd4a12c4e431aba5884aa3b9db7b4ae669f72.webp)

The Token Factory presents its results 21:20 Alex presents Tracetoon and Relate’s PR drafting results. Claude’s total drafting cost fell 38% as quality rose from 74.2 to 76.2. Codex’s cost fell 41% as quality rose from 82.4 to 86.8.

![Mira congratulates Alex on the case study as the factory team applauds.](https://assets.ai.engineer/sites/aiecode2025/sha256/45430dc22ec3474b8c131a166a8458523c2d22dd4f06c388864283ad54642c13.webp)

Alex earns the conference hoodie 21:37 Alex finally gets his AI Engineer hoodie as the factory team applauds. The badger gets the closing joke about the savings on PRs: the company can now afford the applause.

![The closing panel asks authors to connect the evidence and give reviewers a useful story, with links to Tracetoon and Relate.](https://assets.ai.engineer/sites/aiecode2025/sha256/461e1fcd56b369eb7af145d8cb79613442b817c93cd7fb3d8a18ba42be6abd68.webp)

Making the next pull request easier to review 22:04 The speakers close by asking PR authors to connect the evidence into a story reviewers can follow. Cartoons are optional, and the tool skips them when a project’s contribution rules prohibit images in PRs.

At a glance

### Ideas worth remembering

- A passing test supports a claim about the submitted code only when the run covers that version. If an edit came later, report the earlier result as history or rerun the check.
- A logged working directory tells you where a shell started. Inspect `cd` targets and explicit repository paths before discarding a command as unrelated to the branch.
- Overlapping checks establish that both commands ran. To decide whether either validated a fix, compare its timing with the relevant edit instead of inferring a sequence from the order of log entries.
- Connecting a change to its request, rationale and checks in deterministic code lets a PR writer work from a compact brief. Tracetoon builds that brief in memory without spending model tokens on log research.
- Accuracy review works from the draft back to the evidence. Completeness review works from the change back to the draft. Tracetoon could run those checks in parallel with two cheaper reviewers while keeping a stronger writer for the explanation.

01 [0:12 ↗](https://www.youtube.com/watch?v=8DEN90VhnRo&t=12s)

### What the finished code leaves out

A coding agent can run the tests, watch them pass, make one more edit and still tell the reviewer that everything passed. The first three things really happened. The trouble is the last edit. Which version did the tests cover?

[Cassandra Chin](https://ai.engineer/speakers/cassandra-chin) came to this problem through a study of college students learning to code with AI. When a student handed in a finished program, the instructor had little idea how long the work took, what the student asked the agent to do or how much of the result they understood. Cassandra built [Showtail](https://github.com/Tingsters/Showtail) to turn records of the agent session into a report an instructor could read.

A pull request has much the same problem. By the time you ask an agent to write one, it may have compressed its conversation several times. The distinction between a check it planned to run, one it ran earlier and one it reran after a fix can get lost along the way. [Tracetoon](https://tracetoon.ai/) goes back to the records of the work. It can also make a short comic about how the work went.

[0:53](https://www.youtube.com/watch?v=8DEN90VhnRo&t=53s) [7:30](https://www.youtube.com/watch?v=8DEN90VhnRo&t=450s)

02 [3:10 ↗](https://www.youtube.com/watch?v=8DEN90VhnRo&t=190s)

### Mira wants to know what actually ran

In [Stephen Chin](https://github.com/steveonjava) and Cassandra’s comic, Alex works at the Token Factory. He wants a good enough engineering story to get onstage at AI Engineer and, more importantly, get the hoodie. First he has to get his PR past Mira.

Mira starts redlining. Who approved this? What changed? What did anyone check? The characters are fictional, but the PR is Cassandra’s own **Tracetoon PR #8**. The generated description needed to explain preview links, how the project attributed commands to a repository and which work had happened earlier. Some of that information was missing. Some of it was wrong.

Cassandra was already using Tracetoon to write PRs for Tracetoon. That gave her a steady supply of examples to improve it on, at some expense. When she declared herself a token billionaire, Stephen wanted to know how much of that spending went through accounts he paid for. Cassandra’s reply at [6:42](https://www.youtube.com/watch?v=8DEN90VhnRo&t=402s) was “Well, let's not get into the details.”

Back at the factory, Alex and his sidekick Pip track down the first error. The description had explained away a command as running in the wrong directory. To decide where it ran, you need to distinguish two ways of setting a working directory.

- **A command’s `cwd` setting** supplies the working directory for that invocation. It tells you where its shell starts.
- **A successful `cd` inside the shell** changes the directory for subsequent commands in that shell. The starting directory in the log can remain perfectly accurate even if the work happens somewhere else.

Imagine a shell starting one directory above the repository and running `cd repo && bun test`. Filter the log solely by the starting directory and you could discard a test that ran inside the repo. Even after you recover the run, there’s a second question. Did the author change the code again afterward? If so, that passing result belongs in the history of the work until a fresh run establishes what passed on the submitted version.

03 [8:04 ↗](https://www.youtube.com/watch?v=8DEN90VhnRo&t=484s)

### A fresh reviewer can still get the order wrong

Tracetoon’s original workflow starts by finding the **Codex** or **Claude** session logs relevant to the branch. It distills those traces into fresh context, leaving behind the accumulated tool calls that would otherwise follow the coding agent into the writing task. A research step gathers the facts, a writer drafts the description, and a reviewer checks it. The writer revises with additional context and can go around again.

It was tempting to drop the reviewer once the writer had the right material. In Stephen’s experiments, even **Opus** produced factual errors and overstated what the work established in a single pass. Review caught enough of those mistakes to earn its place. Then one slipped through.

At [10:01](https://www.youtube.com/watch?v=8DEN90VhnRo&t=601s), Cassandra points out a claim that the logs contained no later passing run. What timing did the traces actually establish? The test suite, `bun test`, and the TypeScript check, `bun x tsc`, ran in parallel.

Both commands ran. Their overlap gives you no basis for treating one as a rerun after the other finished. To claim that a check covered a fix, you need to place that check relative to the edit it was supposed to verify. Reading two entries in sequence can manufacture an order the work never had.

Meanwhile the factory’s finance badger was threatening to freeze the budget. Switching everything to cheaper models saved money, but the writing suffered. In Stephen’s trials, writers below the **Sonnet** class tended to produce procedural lists. **Haiku** could enumerate the work and still leave Mira to work out why the change mattered. Paying for a stronger model on every draft and every review got expensive.

04 [11:49 ↗](https://www.youtube.com/watch?v=8DEN90VhnRo&t=709s)

### Relate puts the code, the reason and the check together

![The architecture diagram places Neo4j’s embedded graph database and Cypher queries inside the CLI, with no separate graph server.](https://ai.engineer/api/talk-essay-media/254ad70f2932790efccb5dfc89072a6a38920b123633df6b41955f09ca19c6cc)

Tracetoon embeds Relate, Neo4j’s graph database for agents, inside the CLI. The Rust database can run in-process via WebAssembly, so Tracetoon can query the graph with Cypher offline without provisioning a server.

Pip’s idea was a graph. Cassandra had Stephen pegged at [11:55](https://www.youtube.com/watch?v=8DEN90VhnRo&t=715s). “And of course, it's a graph solution by the graph guy.”

Stephen was giving the Tuesday audience a preview of [Relate](https://relatedb.ai/), ahead of its planned Wednesday announcement at NODES. It’s an open-source graph database written in Rust that runs inside the application. Tracetoon’s [implementation](https://tracetoon.ai/) bundles it as WebAssembly in the command-line tool, so the branch graph can live in memory without a separate database server or a trip to a cloud service.

What should the writer receive for one change? Start with the submitted code. Find the agent edit that matches it, the request behind that edit and the reasoning that led to the chosen implementation. Then bring in the recorded run that checked the submitted content. Those connections let Tracetoon give the writer a short **evidence brief** in place of a whole session to investigate.

The useful unit of retrieval is a *neighborhood* around the change. For PR #8, that means putting the code that interprets `cwd` beside the corresponding shell command and the point where `cd` ran. A reviewer can now compare the attribution rule with the invocation that exercised it. Stephen also suggests community detection with the Louvain algorithm as another way to group related nodes. The neighborhood approach is the one he walks through here.

The [project’s description of the graph](https://tracetoon.ai/) fills in how those links are made. Tracetoon matches agent edits to hunks in the branch diff and asks for help when a session match is ambiguous. Relate’s BM25 text index helps associate commit sentences with the code they describe. Cypher queries can then ask which request led to a change or whether a check passed after the last edit. A matching edit is evidence of where the code came from. It can’t prove authorship on its own.

05 [15:24 ↗](https://www.youtube.com/watch?v=8DEN90VhnRo&t=924s)

### One strong writer and two cheaper reviewers

![The graph feeds a writer and two focused reviewers. Their findings converge before checks, a preview and human approval.](https://ai.engineer/api/talk-essay-media/e26849f35ffbb27a4c9d3074a4d5ac371ce03bcea7ace1ea8dc4f0e9688b2515)

The speakers found that cheaper models hurt writing quality, so they kept a Sonnet-class writer and ran two Haiku-class reviewers in parallel. Both use the draft and the same evidence brief. Their findings feed into corrections, checks, a preview and human approval.

The original setup needed Sonnet-class models on both sides of the review. With the relevant facts already together, a cheaper model could check the description much more effectively. Asking it to write the whole thing still produced the prose Stephen disliked. The best tradeoff the team found was to keep a Sonnet-class writer and give two Haiku-class reviewers different jobs in parallel.

The two reviewers read in opposite directions. **Accuracy** starts with a sentence in the draft and looks for evidence that supports it. **Completeness** starts with a behavior in the change and looks for the sentence that explains it. A perfectly accurate description can leave out the exception that makes the code work.

Where can the work run concurrently, and where does it have to come back together? Both reviewers can start from the same draft and supporting material. In the [documented Tracetoon workflow](https://tracetoon.ai/), their findings merge into one list for the writer to apply in a single edit pass.

Finding that division of labor was itself expensive. Cassandra started by testing one PR at a time, then moved to roughly 20 subagents testing PRs concurrently. The models ran in the cloud, but the processes and traces still piled up locally. Stephen recalls having to raise the Linux process limit more than once.

### Two ways to check the same draft

**Branch evidence** The relevant code, rationale and recorded checks.

**Sonnet-class writer** Explains the change from the brief.

**Accuracy review** Parallel Haiku-class reviews — Can the evidence support each claim in the draft?

**Completeness review** Parallel Haiku-class reviews — Which changed behaviors or exceptions did the draft omit?

**Writer revises** Applies the combined findings to the PR description.

The reviewers share the draft and its evidence. Neither waits for the other’s verdict. Their findings meet at revision, where the writer can correct an overstatement and restore an omitted exception together.

Read the diagram as text
- **Branch evidence.** The relevant code, rationale and recorded checks.
- **Sonnet-class writer.** Explains the change from the brief.
- **Accuracy review.** Parallel Haiku-class reviews — Can the evidence support each claim in the draft?
- **Completeness review.** Parallel Haiku-class reviews — Which changed behaviors or exceptions did the draft omit?
- **Writer revises.** Applies the combined findings to the PR description.
- Branch evidence → Sonnet-class writer: Facts for drafting.
- Branch evidence → Accuracy review: Supporting records.
- Branch evidence → Completeness review: Behaviors to cover.
- Sonnet-class writer → Accuracy review: Claims to verify.
- Sonnet-class writer → Completeness review: Description to compare.
- Accuracy review → Writer revises: Unsupported claims.
- Completeness review → Writer revises: Missing details.

[10:53](https://www.youtube.com/watch?v=8DEN90VhnRo&t=653s) [15:24](https://www.youtube.com/watch?v=8DEN90VhnRo&t=924s)

06 [17:52 ↗](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1072s)

### What changed in the description of PR #8

![The table explains the shell directory, the repository exception, a typecheck and 71 tests, and where to start reading the code.](https://ai.engineer/api/talk-essay-media/a5028751a2f87ca409608e25b5b9dd84774f15b117a604d2bdc96e648a03916a)

The logged cwd reflects the shell before cd runs. PR #8 points Mira to the leadingCd exception in correlate.ts when the target is in the repo or the command mentions a root. The submitted content passed typechecking and all 71 tests.

The graph also took a whole job away from the models. Collecting records from the logs, connecting them and writing out the brief all happen in memory with deterministic code. Given the same evidence, the preparation step produces the same brief without spending model tokens. The models can start with the facts already assembled.

Back to Mira’s review at [18:22](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1102s). Could the new description explain why a command belonged to the repo, when the usual rule had an exception and what passed on the actual submission?

- **Why the directory looked wrong.** The logged `cwd` described the shell *before* `cd` ran. The description connected that observation in the log to the code handling the command.
- **When to look beyond `cwd`.** The revised account called out two cases worth checking even when the starting directory looked wrong. The `cd` target could be inside the repository, or the command itself could mention a repository root.
- **What passed.** All 71 tests passed on the submitted content. The description tied the result to the version Mira was reviewing.

The useful part of that last sentence is *on the submitted content*. Seventy-one passing tests on an earlier revision would give Mira the same count and a different answer.

07 [19:22 ↗](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1162s)

### What the graph bought across 20 pull requests

Stephen’s [benchmark at 19:22](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1162s) compared the graph implementation with **Tracetoon’s original workflow**. The team used 20 different PRs, tried multiple models, repeated runs and ran judges in parallel. How much did the descriptions improve, and how much did they cost to produce?

On the judges’ 1–100 quality scale, Stephen reported a gain of 2 points for Claude and 4.4 points for Codex. He reported lower PR-generation costs on both, including a 41% reduction for Codex relative to the original workflow. The precise Claude reduction is unclear in the presentation.

The modest score gains came with a cost difference big enough to change Cassandra’s mind. At [19:59](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1199s), she put it plainly. “I wasn't completely sold on the graph implementation until it saved me money.”

There’s a reason to measure factual errors separately from overall preference. In the project’s [separate 61-PR graph evaluation](https://tracetoon.ai/evidence-graph-61.html), covering 12 repositories and three drafts per PR per setup, judges preferred the graph drafts on both platforms. Yet confirmed factual errors per PR fell from 0.84 to 0.47 on Claude Code and **rose from 0.16 to 0.33 on Codex** against the same model without the graph. The project also reports that it used part of that collection to tune the brief. A more appealing draft can still give Mira a new mistake to find.

In the comic, the finance badger is finally happy. Alex gets to present with Archie, the Relate mascot. And yes, he gets the hoodie.

08 [22:02 ↗](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1322s)

### When to leave the comic out

Cassandra had a particularly effective incentive to keep working on Tracetoon. Every time she finished another change, she got another cartoon. A maintainer receiving a drive-by contribution might feel differently.

By default, Tracetoon reads the destination project’s contribution rules and leaves out the comic if the repository prohibits images or other media in PRs. You can also turn comics off with `tracetoon config set comic off`. To inspect what the writer would have to work with, the [project guide](https://tracetoon.ai/) gives a useful starting point in `tracetoon prepare --json`. It produces the branch brief before you publish anything.

[22:02](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1322s) [22:32](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1352s)

09 [23:36 ↗](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1416s)

### At Kids Day, the agent gets a camera

The closing example returns to teaching. For AI Engineer Kids Day, Cassandra and Stephen had found a small robot that could drive, pick up objects and, crucially, send back pictures from an integrated camera. They’d already tried the exercise at AGNTCon San Jose Kids Day a couple of weeks earlier.

The kids connect over Bluetooth, retrieve a camera image and send it to Claude with a goal. Claude interprets the scene, locates an object and plans a sequence of commands to move the robot closer to the goal. The robot also has a small onboard machine-learning library for object recognition. Claude can help the kids program that, too, giving them a way to try recognizing objects directly on the robot.

[23:36](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1416s) [23:53](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1433s)

### Resources

#### From the talk

- The open-source PR generator. Inspect how it prepares branch evidence, checks descriptions and handles repository contribution rules.
- Cassandra’s earlier project captures the prompts, decisions and edits behind a student’s submission and lets the student share a sanitized report.
- The embedded Rust graph database behind Tracetoon’s evidence brief. Explore the implementation and its Cypher query support.

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=8DEN90VhnRo&t=12s) Hey, thanks so much. Um, super excited to be speaking at AI Engineer SF Code. Um, we have a lot of exciting content, so we're gonna talk about how you can improve your PRs, the quality of the PRs, the cost reduction in tokens of pull requests. We're also-- We have some surprise announcements midway through the talk, which, you know, I think it's, it's always fun to throw in surprise announcements. It was a surprise for my boss too. Um, and, um, I'm really happy to be talking.

[0:42](https://www.youtube.com/watch?v=8DEN90VhnRo&t=42s) Um, Cassandra is the author of the Tracetoon project, which we're gonna talk about. And why don't you kind of explain to folks what inspired you to write Tracetoon? Um, well, first, what is Tracetoon? It improves the quality of your pull requests. The speed of innovation with AI technologies is as fast as ever, but it's gotten much harder to collaborate on GitHub because you write all this amazing code, it's AI-generated, but when you finally get to your pull requests, it hallucinates on the testing. It says things which didn't actually happen, and that doesn't reflect the code you wrote. So I wanted to write something which could improve the

[1:23](https://www.youtube.com/watch?v=8DEN90VhnRo&t=83s) quality of your pull requests and actually reflect all your hard work. And as an added bonus, it also can create comics. So it can create a small, funny comic which reflects what was in your pull request. I didn't just get to writing Tracetoon overnight. It actually started with this different idea about, like, six months ago. I was invited to help out with a research study to help college students learn how to use AI. And one of the

[1:52](https://www.youtube.com/watch?v=8DEN90VhnRo&t=112s) challenges we found is there's no way to record or see the students' work. The students use AI to code, and when they submit their final project, it's just software. It doesn't reflect anything about how many hours they spent or what kind of prompts did they use, and did they understand the content. So for this, I actually wrote a different project called Showtail, but basically it just records your agent traces and puts it together in a report which

[2:22](https://www.youtube.com/watch?v=8DEN90VhnRo&t=142s) a teacher or someone could see. And I built all this foundational technology because I was recording agent traces. It's not something you really think about. I wanted to, like, transfer this knowledge of this technology to pull requests because when you're writing a pull request, uh, if you write it the normal way with AI, you have worked really hard on this program, and you suddenly ask it to write a pull request. It

[2:52](https://www.youtube.com/watch?v=8DEN90VhnRo&t=172s) kind of tries to remember what you did, but actually, as you're working, it keeps compressing its context, and then the more it compresses its context, the more it hallucinates and forgets. So it's all bad stuff. So at the end, it comes up with a pretty bad PR. Okay. And since we have a project which both improves your PRs and also generates cartoons, it's only fitting that we describe and we talk about it with a cartoon. Okay. So the protagonist of our, our story is Alex. Um, he really, really aspires to be, of course, an AI Engineer speaker to get the, the cool, um, AI Engineer, um, hoodie. You, you could see, you could see

[3:40](https://www.youtube.com/watch?v=8DEN90VhnRo&t=220s) Shawn or swyx on stage with this in the keynote, right? I think he needs one of these for his entrance tomorrow. I'm missing a cool hoodie like that. I have lots of AI Engineer T-shirts, but not the hoodie yet. Exactly. The backpack's not, not quite as good as a hoodie. And the way he's gonna get his amazing hoodie is by improving the quality of his work and having a great use case at the Token Factory. So Patrick Debois was talking a lot about software factories like dark factories, how you can improve your process. Um, our poor buddy Alex and his agents have a lot of trouble in their factory with cost. And anybody here have token cost issues in your company? No, no, no, no. Absolutely not.

[4:24](https://www.youtube.com/watch?v=8DEN90VhnRo&t=264s) And probably you see more than enough slop- AI slop PRs per day than you wanna look at, which confidently declare that everything is done correctly, it's accurate, and it's infallible. It's actually like the motto of this conference. I saw like AI slop written everywhere.

[4:44](https://www.youtube.com/watch?v=8DEN90VhnRo&t=284s) But Mira, who is the PR reviewer here, and she's looking over things. You can see she's already redlining this PR. No good. Why is this approved? Who, who approved this? What was changed? What was checked? And poor Alex is already sweating at this PR review because what he put in the PR and what Mira needs don't match. And so this is, this is pretty common, like you don't get the right factual claims. You get overstatements in your

[5:14](https://www.youtube.com/watch?v=8DEN90VhnRo&t=314s) PR where it claims things which are not entirely true. And this is a, a real PR, actually, Cassandra's PR number eight from the Tracetoon project, where it needs to know about preview links, command attribution, earlier work, all clearly spelled out in the PR. And the, the AI-generated PR just didn't have the right content or was invalid in different ways.

[5:34](https://www.youtube.com/watch?v=8DEN90VhnRo&t=334s) It was a pretty fun project to build 'cause as I was building it, I would submit PRs, and then I would use Tracetoon j- to generate the PRs, so it would get better over time. Yeah. And then I, I, I kind of software factorized it and spent a lot of tokens. All right, we'll get to that later. Okay. So poor Alex. D-Does anyone, does anyone know what the Token Billionaire Club is?

[5:57](https://www.youtube.com/watch?v=8DEN90VhnRo&t=357s) Heard of it. Okay, just heard of it. Yeah. Okay. So- The way I like to think of it is like if you're spending a billion tokens a week, which is the criteria to join the AI Engineer Tokens Club, you may not be incredibly efficient. You may. But you've probably learned a lot, right? When you're doing that much AI, you're probably doing agent harnesses because you can't possibly do it with one Claude instance. You need like multiple Claude or Codex instances. You probably learned a lot. But I, I don't think Alex is happy to be

[6:28](https://www.youtube.com/watch?v=8DEN90VhnRo&t=388s) a token billionaire at his company. He should be very happy because I'm a token billionaire. All right. Congratulations for Cassandra. Now, now how much of that was spent on accounts I pay for? Well, let's not get into the details. Okay. We'll, we'll, we'll skip over that. So the poor Alex is killing his finance department with all these PRs and re-reviews, and trying to go back through the evidence and construct what happens by going through the PRs, getting help from his [unclear], Pip, who's one of our major characters in the story, and then figuring out what happened. And they-- after a lot of research, they figured out that the, the PR lied. It was in the wrong directory. So a CWD does it for just the command, a cd changes

[7:14](https://www.youtube.com/watch?v=8DEN90VhnRo&t=434s) it for all subsequent commands. It broke that, um, logic, and the PR gave the wrong explanation of why things were attributed in the wrong place. And now that they've solved that, maybe, maybe they're okay now, right? I hope so. Okay. So here's a second problem which happens quite a bit, is misstatements about the order of things happens. And just because you've fixed something, if you haven't rerun all the checks, your PR could be inaccurate because it states things which were checked before the latest code change. Um, very frequent open source projects. I contribute to Hermes Agent, a whole bunch of open source. And you often see that the, um, AI PRs can't actually confidently say they tested everything because they've tested on a version or with criteria, but they haven't

[8:00](https://www.youtube.com/watch?v=8DEN90VhnRo&t=480s) actually checked everything. So maybe we have a solution for this. Everyone should use Tracetoon. It'll fix it. Okay. So Alex starts using Tracetoon in his own company. It's a tool, gives you better context. We chat about this, and one of the unique things it does that Cassandra mentioned is it's, it's not relying upon the context which is built up in your, um, coding loop. It pulls back in the agent context from your, your Codex, your Claude, your actual logs, um, distills that and feeds that in as a, a new set of context to do the judging off of. And therefore,

[8:41](https://www.youtube.com/watch?v=8DEN90VhnRo&t=521s) it's just getting the important information and not kind of this accumulated tool calls and other stuff which builds up in your context. So great idea, and this is the basic flow of how it works. So what it does is it scopes traces to the branch, and then it researches and drafts. You can think of each of these steps as different agents working together. Then it reviews the description, and it revises the p-pr, PR again with more context. And it goes through this loop to try to revise the PR with more context until it thinks it's good enough.

[9:17](https://www.youtube.com/watch?v=8DEN90VhnRo&t=557s) Yeah. And like the, the reviewer is an important step. So, um, PRs generated without a review process contain m-many more factual errors, a lot more overstatements, and just invalid points. So, um, at least in the current generation of models, even with Opus, you're not getting perfect PRs if you're just asking for a PR, even with the right context. It simply makes mistakes along the way. So that, that is an original... That is a required part of building, um, highly accurate PRs. So

[9:48](https://www.youtube.com/watch?v=8DEN90VhnRo&t=588s) maybe, maybe Alex is good. He's got a, a real explanation. All the details are checked out by the reviewer robot. Uh-oh. It looks like we still hit an issue. Yeah. I mean, it's an AI, so it still like hallucinates on the check sometimes. It claims that no later passing run is recorded, but what the traces actually showed is that it ran a bun test at the same time as a bun x tsc. These shouldn't be run at the same time, or else it's not really checking it. So that's where it failed.

[10:22](https://www.youtube.com/watch?v=8DEN90VhnRo&t=622s) Yeah. And look, this is a common AI issue, right? But both were run, but what was the order they were run in if they were run in parallel? So another PR. Our finance badger is very upset about all this repeated work and rework in the, in the factory. Maybe cheaper writers can do it, right? We just, we just stick Haiku on the, on the reviewing.

[10:45](https://www.youtube.com/watch?v=8DEN90VhnRo&t=645s) Just save some cost. Do you think that's gonna do a good job? Maybe everything should be cheaper. Maybe. Maybe. So when you, when you put cheaper writers on it, you get, again, lower quality, and so you're saving cost. But, um, on... And you know, through a lot of testing, um, typically the, the problem is, um, anything below like a Sonnet Terra class model actually can't construct good writing. It ends up being bulleted lists and very procedural. So if you're using Haiku or Luna, they're quite bad at that. Um, but it's more expensive the more-- the larger the model that you're running, both for

[11:23](https://www.youtube.com/watch?v=8DEN90VhnRo&t=683s) the writing and the reviewing phases. So you end up with a lot of cost. So our badger guy is very upset. He's gonna freeze the budget. Poor Alex might be out of a job here and definitely is not gonna get that hoodie. It's very sad. But Pip has an idea. I wonder what idea that could be.

[11:44](https://www.youtube.com/watch?v=8DEN90VhnRo&t=704s) I know, I know. Maybe, maybe something to do with graphs. Okay. So, um, we have a new solution to the problem. And of course, it's a graph solution by the graph guy. And, um, this is also... You, you're the first in the world to hear about this, um, new, new announcement. So this is a new open source embedded database, been written in Rust from the ground up, designed for agents from the beginning. So it's designed to run in-process with your memory. It's very, very lightweight. You can run it in a browser, you can run it in-process with, um, Wasm. And, um, it, it basically is designed for these sort of scenarios where you have a, a graph-shaped

[12:29](https://www.youtube.com/watch?v=8DEN90VhnRo&t=749s) problem, but you don't wanna pay the cost of running a graph database, running a server, or even sending information out to the cloud. Um, and we're, we're announcing this Wednesday is the launch date at, um, at NODES around this... What, what day of the week is today? Tuesday. Oh, oh no.

[12:50](https://www.youtube.com/watch?v=8DEN90VhnRo&t=770s) Okay. So everyone put your phones away. Um, so it's, it's g- officially getting announced tomorrow. If you happen to take a picture and put it on social media, I will violently follow you and retweet it. 'Cause a- again, like my boss is already upset I'm announcing it a day early, so why not roll with it and, and go with it? So this is our, our new graph database, which we're officially announcing tomorrow. Um, it's called Relate, and it solves this particular class of problems really well. Um, and

[13:24](https://www.youtube.com/watch?v=8DEN90VhnRo&t=804s) the way it does it is by giving you a better evidence graph. So basically this, this sort of problem, when you're trying to correlate facts, you're aligning it with code samples, you're trying to figure out how all these different pieces fit together, it's, um, it's basically a problem of structuring the information so it's, it's together, and then constructing a brief that even a Haiku writer could get perfect, right? So if you, if you give the agents the right information,

[13:54](https://www.youtube.com/watch?v=8DEN90VhnRo&t=834s) even a, a cheaper model will get the right facts and the right, um, information correct. And you can see here that for like a given trace, you can... you have the recorded run, the edits, the request, the rationale. You know what change was submitted, you have the fresh receipt. And you take all this context, and then you construct this into a, um, a brief, which then helps your agents to get really high quality PRs. And, and now you're not carrying the weight of like all these logs and all this information that the agent needs to go through. You just have a

[14:24](https://www.youtube.com/watch?v=8DEN90VhnRo&t=864s) small subset of evidence that your application needs to review to generate a PR. And our, our buddy, um, that little mascot guy is called Archie. Um, actually future AI Engineer event will probably have plushies of Archie, T- TBD. Um, and he's, he's working from-- He's providing the evidence pack, which replaces that whole step of doing all this mining into the logs. So sounds good, right?

[14:52](https://www.youtube.com/watch?v=8DEN90VhnRo&t=892s) It does. Okay. So we have also connected facts. This is another problem with trying to pull information together. So basically there's a, a bunch of good graph algorithms. This is a neighborhood approach by pulling the code, the why, and the checks together and putting them together in the brief. Um, another good algorithm is using community grouping, which groups related nodes and clusters together, or the Louvain algorithm. And, um, again, this gives all the information together. So the earlier one about the cd and the cwd, if you

[15:24](https://www.youtube.com/watch?v=8DEN90VhnRo&t=924s) put all that together in the same c- code area for the review, it very quickly figures out what the relationship is when they were called, what the code was, to give an accurate and effective answer. And the other thing you can do with this is now we can reduce the cost of our, um, writers and our, and our reviewers. So in the original system, it was basically required to have Sonnet-level reviewers, writers to write the briefs, and then Sonnet-level reviewers to do

[15:54](https://www.youtube.com/watch?v=8DEN90VhnRo&t=954s) the reviewing. Um, with this system, with a, a better evidence brief, um, y- you can use a cheap reader and writer for the whole thing, but the quality suffers on the writing. So the optimal strategy is you use a Sonnet class model for the writing, and then you use a Haiku class model for the reviewer, and you do multiple reviewers in parallel. So in this case, we have two focus reviewers. One is doing accuracy and completeness, and we, we

[16:24](https://www.youtube.com/watch?v=8DEN90VhnRo&t=984s) target them at different tasks so that they're both reviewing different things in parallel, and you get an answer back very quickly. So, um, how, how many tokens do you think I spent to get to this answer? A billion. I, I wish it was only a billion.  I think, I think this was the equivalent of, of five max accounts for, for a couple weeks. But that's, that's all good iterative development and figuring out what optimal strategies are. And then the long tail, if, if people are saving tokens on their PRs, it's worth it, right? So that's, that's what being a token billionaire is about, right? You, you spend so that your employer or people using your open source product or your product benefit by, by the improved productivity and, um, cost savings down the line.

[17:09](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1029s) Initially, I was just running these tests on one PR at a time sequentially, but then we super condensed it and had like 20 subagents testing PRs for maximum token spend. Yeah. Ba- basically, the, the harness is enough to take down a, like a high-end machine just on all of the parallel processes and, and traces going on, and of course, you know, all cloud, all cloud on the LLM side. Um, I, I think I also exceeded the max processes Linux can support and had to bump that up a couple times. So fun stuff. Okay. So now we've checked the claims against evidence. We found the missing things, and we found a more cost-effective way to build a brief, right? So we're using

[17:52](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1072s) cheaper workers with a higher quality brief as input. The nice thing about the graph solution is the, the majority of your cost in most applications is either, um, paying for LLMs in, in cost, in token cost, or waiting for LLMs on runtime, right? 'Cause they take quite a lot of runtime. The whole graph front end which builds the brief is deterministic. So all the data, all the collection from the logs, all the brief preparation, and the actual, like, um, dump of the brief all happens in memory, um, very quickly,

[18:22](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1102s) and that all is deterministic logic. It's not LLM logic. So again, that saves a lot on what you're doing. And now we get back to Mira. Show me why. Show me the exception, how it passed. We have all this connected data, so now we can answer the question definitively. And here is the PR output for PR eight with Mira. So why? So the log CWD describes the shell before cd runs, so it figured out that relationship. The cd target's in repo or

[18:52](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1132s) the command mentioned a root, so that's an exception that it calls out. It passed all 71 tests, checked on submitted content, so we know the right ordering and when the content was submitted. And then it correlated the inspection with the log. So, like, this is what you'd want out of a high-quality PR. Mira's very happy with her explanation. Alex is also doing his job. And we have empirical benchmarks to show that this actually works. So, um,

[19:22](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1162s) this is across, um, 20 different PRs benchmarked on a bunch of different models with multiple runs and judges run in parallel. Um, and of course, different iterations to get to this point. And, um, you get a two-point qualitative lead on a scale of one to 100 with Claude, a 4.4 qualitative lead on Codex with the graph implementation versus the original implementation. So it is higher quality, but the real winning is on the cost. So the cost of the

[19:51](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1191s) PRs went down on Claude about 30 per- one percent—38%. On Codex, 41%. I find the cost the most surprising. I wasn't completely sold on the graph implementation until it saved me money. So now you get both. We get a quality win, and we also get a, um, cost-saving win, and the badger is very happy about the cost-saving win. Finally, something where the finance guys are really happy about the outcomes from development work. And actually, I think in most companies, the finance guys are much more involved in, in development now. They're looking over all our shoulders at the LLM costs.

[20:34](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1234s) And that, that billionaire... Does that make a good bookmark, the billionaire card? It's pretty heavy. It's heavier than a credit card. I think it might make a better paperweight than a bookmark. Yeah. Yeah. Actually, it's, it's nicely done. I, I'd highly recommend, you know, ask the organizers or the folks at the help desk and then submit to the AI millionaire card if you're, um, in the million category or, or in the billion per week category of spend. I think it's, it's 10 billion for company projects, like if you're doing something across teams. So most of you probably qualify or come close to qualifying just by being in the room here. Okay. And then we've kept the connections, right? We've done the provenance and the check

[21:13](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1273s) writing. We've retrieved all the neighborhood facts, built a graph, all of it. Compact brief with a focused review to get a better outcome. And here's, here's Alex with, with Archie, the, the Relate mascot, with better PRs, total lo- total lower cost, and having an amazing presentation at AI Engineer maybe later this week.

[21:39](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1299s) Plus the hoodie. So he finally, he finally got his AI Engineer hoodie. If I don't see this as swag with the organizers for the next event, I'll be very, very disappointed. We actually... We did a bunch of iterations on the design of what they should do for the swag. Um, so I think, like, AI Engineer logo in front with a hoodie is the, is the best design, right? I think so.

[21:59](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1319s) Yeah. All right, so now the badger's happy. Alex is happy. We have better PRs, and you too can have better PRs. So the Tracetoon project, you can see it at tracetoon.com. It's open source. That's Cassandra's project. So if you have any feedback or ideas on improving it, please give her feedback and improvements. Um, it-- the main goal of it is to get better PRs, but the toons are a lot of fun. Having cartoons for all your PRs. You, you, you

[22:32](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1352s) enjoyed that even when you were developing it, right? Yeah, 'cause every time I work on the project, I get back another cartoon, so I just keep working on it. Um, it is careful if... It, it checks the contribution agreement for the project you're submitting to. If it's an open source project or a project which actually describes, it doesn't allow, well, cartoons or images in PRs. If it al- if it disallows any sort of media schematics or things in a PR, it will not submit a cartoon for you. It will save you the embarrassment of getting a cartoon submitted when there's a clear policy violation. And, um, it's also a feature you can turn off if you don't want the cartoons. And, um, also try Relate,

[23:10](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1390s) the new Relate... It's at relatedb.ai. Um, even though it doesn't launch till tomorrow evening, um, the website's live. You can give it a try, and it is amazing for these sorts of projects. Like, if you're building something where you can benefit from smarter intelligence or, like, connected data inside of your agent loop, it's super easy to deploy and integrate with your app and just make stuff super simple. So-

[23:36](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1416s) We are also running AI Engineer Kids Day this weekend. So for anyone who has kids, nieces, or nephews, you can come. Uh, it's associated with the main event, so you can find it on the website. The kids will learn how to program with AI and also control robots with AI. Yeah. The, the robot part's really cool. So, um, it... I, I think one of the areas which has been lagging, I, I know like Fable 5.2 supposedly is the best for robots now, but it's, it's been lagging in, um, uh, good use cases and, and adoption of AI for robotic control. But one of the cool things is we found for the kids workshop a robot self-contained. You can, you can drive it. You can pick up objects. It has a little LCD on top, but more importantly, it has an integrated camera. And

[24:23](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1463s) so the kids hook up to it in Bluetooth. They can get images, send those to Claude, have it process the scene and say, "Okay, there's an object here. This is the goal. This is what you need to do." And then it plans out a strategy with multiple commands to try to get as close as possible to the goal. So I think it's, it's cool, and it also works well with some of the, um, onboard ML. There's a, a small ML library onboard where it can recognize objects and do things, and that also is something that Claude can program. So the kids had a lot of fun

[24:53](https://www.youtube.com/watch?v=8DEN90VhnRo&t=1493s) with this. We tried it out a couple weeks ago at AGNTCon San Jose Kids Day, and then this Saturday, bring your kids, and then we're gonna do it again here at AI San Francisco, um, Code. All right. So thanks everyone for joining us. Enjoy the rest of the conference and the party today, and, um, thank you.
