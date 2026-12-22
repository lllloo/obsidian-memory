---
title: "No Vibes Allowed: Solving Hard Problems in Complex Codebases"
description: Dex Horthy 說明刻意壓縮 context、針對性研究、明確的實作計畫與人審，如何讓 coding agent 在既有程式庫解難題
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/rmvDxxNubIg-context-engineering-for-complex-codebases
published: 2025-12-03
tags:
  - coding-agent
  - context-engineering
---

> [影片](https://www.youtube.com/watch?v=rmvDxxNubIg)，上架日以台灣時間計。場次：AI Engineer Code 2025（2025-11-19 至 2025-11-22）。AI Engineer 官方閱讀頁由 defuddle 轉存，Related talks 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://assets.ai.engineer/sites/aiecode2025/knowledge-corpus/objects/sha256/45/45fc256f4abb24f813508e13564505d60424f488af1141a442516d708552e238.json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/rmvDxxNubIg/hqdefault.jpg)

## Slide chapters

48 slide and demo groups · Timestamps are approximate.

![Slide lists correctness, completeness, size, and trajectory as context-window priorities.](https://assets.ai.engineer/sites/aiecode2025/sha256/f700a890eb8b011b61c97a4d596c9a7c35e4e468a266e2277610efbbefcd51de.webp)

Optimize the Context Window 5:06 The conversation so far shapes an agent’s next step. Optimize for correctness, completeness, size, and trajectory; the speaker warns that repeated mistakes and angry corrections can establish an unhelpful pattern.

![Slide ranks incorrect information and missing information as context problems.](https://assets.ai.engineer/sites/aiecode2025/sha256/68b6e1959fee0ac63a4c753329411cd1c2cded7d8ba59c007d00765ca081ed89.webp)

Context Problems Ranked 5:32 Incorrect information is the worst context problem, followed by missing information.

![Slide ranks incorrect information, missing information, and too much noise.](https://assets.ai.engineer/sites/aiecode2025/sha256/19574700234dc5fc24e82d4234979dc1a94664afd97cbb1d6b122773381a7e04.webp)

Context Problems Ranked: Complete List 5:39 Incorrect information is the worst context problem, followed by missing information and then too much noise.

![Performance equals correctness squared times completeness divided by size.](https://assets.ai.engineer/sites/aiecode2025/sha256/3c52935bcc285e5499630892c44be1d212e22e5e88a8f7470d00ade2ebc7b53e.webp)

Context Performance Equation 5:42 The illustrative equation squares correctness, multiplies it by completeness, and divides by context size. Horthy ranks incorrect information as the worst context problem.

![Slide quotes a claim that greater context-window usage leads to worse outcomes and references approximately 170,000 tokens.](https://assets.ai.engineer/sites/aiecode2025/sha256/404514ced1d445ec50af6b34f76fd76b45c39ca13c27e5028a051a35ad082cac.webp)

Context Window Usage 5:46 Dex Horthy cites Geoff Huntley’s view that using more of the roughly 170k-token context window worsens outcomes, making context size a constraint to manage.

![Black slide displaying the phrase “the dumb zone.”](https://assets.ai.engineer/sites/aiecode2025/sha256/2403823aa6aa383bc4aa4069d862360df405722a42ac636026f294c1fe6d0d37.webp)

The Dumb Zone 5:54 The speaker calls diminishing returns as a context window fills “the dumb zone”; when they appear varies by model and task.

![Diagram marks 40% context used and shows tokens reserved for compaction and output.](https://assets.ai.engineer/sites/aiecode2025/sha256/7e92eb65c2af82e95128e8b732b3d8acf2ea3f2d59031b40632c9e5b5f4f1bc9.webp)

The smart and dumb zones 6:01 In this Claude Code example, the speaker places the “dumb zone” beyond 40% context used, where returns may diminish depending on the task. The diagram reserves 23k tokens for auto-compaction and 32k for output.

![A large MCP tools block reaches the 40% context line, placing the user message below it.](https://assets.ai.engineer/sites/aiecode2025/sha256/32bc0e836823ec3382143ae96656558882dd9a0bf64c9923025206a0e8203786.webp)

MCP tools and context usage 6:14 System instructions, CLAUDE.md, built-in tools and MCP tools together use about 40% of the context window before the user’s request arrives. Horthy says returns can start to diminish around that point, depending on the task.

![Slide says results depend on task complexity and 40% is a good guideline.](https://assets.ai.engineer/sites/aiecode2025/sha256/e62bceb60d17140b1fc68a278eab5fcbb3e6de0569363f4659ac6f203096fb08.webp)

The 40% guideline varies 6:25 For Claude Code, the speaker uses 40% of context as a guideline for when returns may diminish. The threshold varies with the model and task complexity.

![Slide reads: Subagents are not for playing house.](https://assets.ai.engineer/sites/aiecode2025/sha256/96cefd967cba8a87e68369554288046b0516ea092f9139e4621d734dfe770990.webp)

Subagents are not for playing house 6:35 Use subagents to control context: a separate window can search a codebase and return succinct findings to the parent agent, instead of assigning agents human job roles.

![Slide says subagents, wielded correctly, manage context well.](https://assets.ai.engineer/sites/aiecode2025/sha256/a0c47d25f64f390b7f2be53825e5855d14098f9bec6f10b54f806698dff7d7be.webp)

Subagents manage context 7:24 A subagent can search the codebase in its own context window and return a file location, letting the parent read that file and get to work.

![Slide describes building the entire workflow around context management.](https://assets.ai.engineer/sites/aiecode2025/sha256/a66ef5cfc57689eabc341ecda04363317e43f93c502d49db9c3a748c6e0462ed.webp)

Frequent Intentional Compaction 7:41 Frequent intentional compaction organizes research, planning, and implementation around keeping the context window small.

![Research slide lists understanding the system, finding relevant files, and staying objective.](https://assets.ai.engineer/sites/aiecode2025/sha256/b5be43a51b1b0d0105bee0d8fea8240e6f1942e584fce9aa5efb5a4b89900897.webp)

Research 7:52 The research phase maps how the system works and finds relevant files while staying objective, without hunting for bugs.

![Research output compares working and broken icon display paths and lists code references.](https://assets.ai.engineer/sites/aiecode2025/sha256/5dab660e6c2e1801ec5db7d72e13d043cc7aafb00cebc28e6b02ccdee7b71c32.webp)

Component Usage Flow 7:56 The research output traces why Bash gets a terminal icon in the modal but a wrench in the message stream: the stream uses a default wrench and has no Bash-specific override.

![Plan slide calls for exact implementation steps, code references, and explicit testing steps.](https://assets.ai.engineer/sites/aiecode2025/sha256/3f36f0bcc0e6819015fba21bb1505b68273d46649d8db89ed896b97f0a26ffd1.webp)

Plan 8:07 The plan lays out implementation steps with filenames, lines and snippets, and specifies how to test after each change.

![Implementation slide advises writing the code, following a plan and keeping context under 40%.](https://assets.ai.engineer/sites/aiecode2025/sha256/f7c87688f5ee26179bf6049beb99708803c85a1fd9c855a94c78eae253bbb3f2.webp)

Implement 8:17 Run the implementation plan while keeping context under 40%. A detailed plan makes the coding step easier to execute.

![Section slide titled Putting this into Practice.](https://assets.ai.engineer/sites/aiecode2025/sha256/8f0755c2382a833b04456ad7f14639fea9542e6fd6061e9bd8f0e924c72fe8d5.webp)

Putting this into Practice 8:26 The talk moves from planning to a practical attempt to one-shot a fix in a 300,000-line Rust codebase for a programming language.

![Resource slide for a video about research, specifications and planning for coding agents, with a thumbnail and QR code.](https://assets.ai.engineer/sites/aiecode2025/sha256/05c5874d306f2fd06356ff1724f6e6b1ca08b7fe63b3b6955c6ca5ec0abf015d.webp)

Advanced Context Engineering for Coding Agents 8:30 The 1h27m episode follows an attempt to fix a 300,000-line Rust codebase, comparing plans made with and without research after discarding earlier research as bad.

![Slide introducing an attempt to one-shot a fix to a 300,000-line Rust codebase.](https://assets.ai.engineer/sites/aiecode2025/sha256/d560e90f6b6a2000ab1d028e33c6fa0b6da80253294549af51d66f9e935bcf3e.webp)

One-Shotting a Fix to a 300k Line Rust Codebase 8:36 The speaker attempted a one-shot fix to a programming language’s 300,000-line Rust codebase, comparing plans made with and without research after discarding research they judged poor.

![Black slide with the phrases “Sharding down the stack” and “Progressive Disclosure.”](https://assets.ai.engineer/sites/aiecode2025/sha256/ff6b19a1d619ca584060e6b65750fdf724fbc768d2851894cc05daed6b042bd4.webp)

Sharding down the stack 12:57 Split repository context across levels so an agent can pull in root context and relevant sub-context as it works.

![A hierarchy descends from organization and teams through repositories, products, modules, directories, and files.](https://assets.ai.engineer/sites/aiecode2025/sha256/b0910107341682039a1b34e6db75d6393be4640f57cea47fcf339c3c06428462.webp)

Codebase hierarchy 13:06 Context can be split across repositories and deeper levels, so an agent can load what it needs as it works. The diagram traces those levels from teams and repos down to files.

![A codebase hierarchy connects to a stack of repository, product, module, and directory context documents and tool calls.](https://assets.ai.engineer/sites/aiecode2025/sha256/c5562adc4e3f5627f3e7c9c0bbe75057c1b5f1a0401b843a6417338d14c0bb8c.webp)

Loading context at each level 13:19 The agent loads repository context, then pulls in product, module and directory context as needed, leaving room in the “smart zone” for work.

![Highlighted paths through a codebase hierarchy point to context marked “Now Out of Date” after shipping new functionality.](https://assets.ai.engineer/sites/aiecode2025/sha256/bf22a43defebc8bf19b532fa45ee1ce1b5ad64eb084884875baec9cab1c8d999.webp)

Context becomes outdated 13:38 Shipping a new feature can leave context across several levels of the codebase out of date, requiring parts of the internal documentation to be invalidated and rebuilt.

![Black slide reads, “You could make it part of your process to update this.”](https://assets.ai.engineer/sites/aiecode2025/sha256/720da95524a0ef8c39201200aa39d03af299a7219ac669eea4f360648a816f56.webp)

Updating context as part of the process 13:42 Every new feature can make internal documentation stale. You could use AI to refresh it as part of shipping each feature, but the speaker doubts teams will keep up with that routine.

![A rising curve passes categories labeled actual code, function names, comments, and documentation; the vertical axis has no label.](https://assets.ai.engineer/sites/aiecode2025/sha256/d2e4e08e0b54d03c969cf6656e97c67c10814ee6c254b9581fee06e64fbbdfec.webp)

Codebase sources 13:45 The speaker jokingly reveals what the unlabeled Y-axis measures: the amount of lies in a codebase. The curve rises from the code itself through function names and comments, then climbs most steeply toward documentation.

![Research subagents examine parts of a codebase and write a research document of 300–1,000 lines; the diagram marks 40% context used.](https://assets.ai.engineer/sites/aiecode2025/sha256/d92442af8463b3d01365906ec835c40a62f84c09408490508e21c305c88e7393.webp)

Research workflow and output 14:32 Subagents trace relevant paths through the codebase, from repositories down to individual files. The research command condenses their findings into a 300–1,000-line research.md. The example shows 40% of the context used.

![The slide advises discouraging opinions and avoiding implementation planning, and describes research as compression of truth.](https://assets.ai.engineer/sites/aiecode2025/sha256/25fc1d64f8a47120df097f5e95c4bbae2bd0f0884685c873d41b12fb3a70d462.webp)

Keep research objective 14:36 A research document should capture what the relevant code actually does. Keep opinions out of that snapshot and save decisions about how to change the code for the planning phase.

![A slide states that planning is leverage and compression of intent.](https://assets.ai.engineer/sites/aiecode2025/sha256/5e27db13f979bbb8a212741cc596ac2381a9af39532321c328d32111cc04a3eb.webp)

Planning and intent 14:40 Research condenses what the code does today. Planning condenses what you want to change into the exact steps to implement it. That’s where the speaker sees leverage.

![Planning slide calls for exact implementation steps, filenames, lines, snippets, and testing steps.](https://assets.ai.engineer/sites/aiecode2025/sha256/d4d614620ee74a93ca2b97662010b37775eae0db80e9090f86c610c5770a9c24.webp)

Plan 14:44 Make the plan specific enough to follow. For each implementation step, identify the files and lines involved, include relevant code snippets and spell out how to test the change.

![Research and a PRD, ticket, or bug report feed a create-plan command that produces a plan document.](https://assets.ai.engineer/sites/aiecode2025/sha256/b8c42ba210bdb979124d6d87580d175def8158b7857334d429783ecb79a12ae1.webp)

Creating a plan 14:47 The /create\_plan command combines what the research found in the codebase with what a PRD, ticket or bug report asks for. It produces plan.md. The diagram puts both the research and the plan at 300–1,000 lines each.

![Section slide titled On Mental Alignment.](https://assets.ai.engineer/sites/aiecode2025/sha256/d037effccd87b51dfa9c6e3dd4537d5b9e08c6f0eb4d0a085f4edf1c3acc6c00.webp)

On Mental Alignment 14:53 The talk turns to code review. Beyond checking correctness, the speaker argues that its most important job is keeping the whole team up to date on how the codebase is changing and why.

![A pyramid ranks mental alignment as most important, followed by correct solution, design discussion, finding bugs, and style.](https://assets.ai.engineer/sites/aiecode2025/sha256/064f9f1174b184ecaed2ea2aa757314b2f57a31176dd8ce80d3929e8f1381ac0.webp)

Code Review: Hierarchy of Needs 15:02 Mental alignment forms the base of the pyramid. Keeping everyone on the team clear about how the codebase is changing and why ranks above checking the solution, discussing design, finding bugs and debating style.

![Slide says reading thousands of lines of Go every week is hard.](https://assets.ai.engineer/sites/aiecode2025/sha256/672159f0165b9d70741d0f523aaeddf5545a8e6d30b76982a62715d6db247aa2.webp)

Reading Go code 15:12 As the team grows, reading thousands of lines of Go every week gets hard for one technical lead. The team still reviews all the code. The challenge is how the lead keeps up with every change.

![Slide says the speaker can read 300 lines of an implementation plan.](https://assets.ai.engineer/sites/aiecode2025/sha256/df835a21b8514b7a1f6c915beb7e76869edcb0b178f9cce63344ac0337f248ff.webp)

Reading an implementation plan 15:15 A 300-line implementation plan is manageable for the technical lead to read. It lets him follow what the team is building and why while the team continues to review the code itself.

![Slide says to catch problems early and maintain system understanding.](https://assets.ai.engineer/sites/aiecode2025/sha256/088d851716c9e5674864308fea49add7da957346221983a2ac75c36409dafa24.webp)

Catch Problems Early 15:30 Reading implementation plans gives the technical lead a chance to spot problems early and helps him keep track of how the system evolves across changes.

![Coding-agent thread proposes encoding the path to a zoomed node.](https://assets.ai.engineer/sites/aiecode2025/sha256/2a4a95780cdfecf7fe2f9c93be83ebf623da56a3c6be0210b5dfff2667ff92e4.webp)

SplitTree Encoding Task 15:33 Mitchell Hashimoto’s Amp thread opens with a specific Ghostty bug. SplitTree encodes the entire zoomed node. He asks the agent to store its path instead, and the agent starts by looking up the Path type in SplitTree.swift.

![Code diffs add Codable conformance to path types and remove automatic conformance from SplitTree.](https://assets.ai.engineer/sites/aiecode2025/sha256/7a0dbbd0271b1378eee2e05ae05d1301139548fbb37fe69e831168fee5295957.webp)

SplitTree Code Changes 15:38 The first diff makes Path and its left and right components Codable. The second removes SplitTree’s automatic Codable conformance so the agent can write custom logic to store the path to the zoomed node.

![The agent runs a build and reports that it passes.](https://assets.ai.engineer/sites/aiecode2025/sha256/4302eebfd43a1329caaac8c5b5877cea25e2d3bb6b7536e13362c6fbd357fde6.webp)

Reported Build Result 15:42 The agent runs zig build and reports that the SplitTree changes compile. A reviewer can see which check ran and what the agent reported. The thread excerpt shows no test of the zoom behavior itself.

![A post argues that agent threads or annotated plans show the order of implementation and surprises.](https://assets.ai.engineer/sites/aiecode2025/sha256/229b717b92e898b9c5d993eb9a51a303c813949123bdc7a161ed95d55a0a1742.webp)

Implementation Timeline 15:46 Dex argues that an agent thread or annotated plan gives reviewers a timeline a GitHub pull request alone can miss. They can follow the prompts, see what surprised the developer along the way and check how the work was tested.

![Implementation plan lists automated checks and manual verification criteria, followed by a search-path update.](https://assets.ai.engineer/sites/aiecode2025/sha256/64289810df42c5b327464713ab3c2c67018fed075f380b2b1f236cafdbf80aca.webp)

Plan Success Criteria 15:54 The plan pairs automated checks with manual UI tests. When the daemon is running but Claude is unavailable, the UI should show “Unhealthy - Configure”. Clicking it opens Claude’s path settings. When the daemon is stopped, the UI should show “Retry Connection”.

![Slide says the goal is confidence that the model will do the right thing and that checkboxes are not enough.](https://assets.ai.engineer/sites/aiecode2025/sha256/80ae950d958f704ccf3c60ddf161a900a1eea37c330c369e86c934573a5d11b2.webp)

Your Goal Is Leverage: Confidence 16:00 Can you read a plan and predict what code the model will change? A checklist can name every task and still leave that question unanswered. The speaker’s team started putting proposed code snippets in its plans.

![A plan lists integration, testing, schema, and template-building tasks as checkboxes.](https://assets.ai.engineer/sites/aiecode2025/sha256/6cdcb97a8369b6452ecb2d3d67d287484175f695c73b57bb6e096bef3f37709f.webp)

Checklist-Style Implementation Plan 16:06 The checklist specifies Claude’s temperature down to 0.2 and covers tests with and without an API key. Yet the task to load environment variables into the CLI leaves a reviewer guessing where and how the pipeline will change.

![A plan shows a pipeline update with TypeScript code for environment loading and prompt validation.](https://assets.ai.engineer/sites/aiecode2025/sha256/4144fd7d85b0ead5755f767b61cdfea317a4b238fae0c818a370b5bc2c2f0b7d.webp)

Implementation Plan with Code 16:10 The plan names pipeline.ts and shows the proposed TypeScript. A reviewer can see exactly when runPipeline would load the.env file, only if args.dotEnv is set, and that it would do so before validating the prompt type.

![Slide says leverage requires compression of intent and reliable execution.](https://assets.ai.engineer/sites/aiecode2025/sha256/ff993b1ac497a0058e9bad77b57f8ce6f7c66c89e520b178d5498b9a8d6d8766.webp)

Your Goal Is Leverage: Intent and Execution 16:16 A plan has two jobs. It should capture what the engineer wants concisely enough for a teammate to review and give the model enough detail to carry out the change reliably.

![A diagram shows reliability rising and readability falling as plan detail increases, with a marked sweet spot.](https://assets.ai.engineer/sites/aiecode2025/sha256/44b140f60602d9f7c28b8c8c425cbe0775be2967827b472b378fd66a5c01d834.webp)

Plan Readability and Reliability 16:23 In the speaker’s sketch, more detail improves reliability quickly at first, then yields smaller gains as readability falls. The dashed line marks the peak of the combined curve. Where that balance falls depends on the team and codebase.

![Slide connects reviewing research and plans with mental alignment.](https://assets.ai.engineer/sites/aiecode2025/sha256/4699cb82bf2fc60413d687c05924c5bf1c87087c6004f3d717850d9ac81f932d.webp)

Review for Mental Alignment 16:33 Reviewing the research and plan gives the team a shared understanding of the proposed change. The engineer reads the plan as the agent writes it and can ask a peer to check the approach before implementation.

![Diagram of research, planning, and implementation stages, with human review of the research and plan before implementation.](https://assets.ai.engineer/sites/aiecode2025/sha256/d201780e3ba4cb9cc70d8ee97feec7c71c6156d6e978eb80abf2ad47b989a534.webp)

Research, Planning, and Implementation 16:49 The agent delegates research and planning tasks to subagents. A human reviews research.md before the agent uses it to draft plan.md, then reviews that plan before the agent starts editing code.

![AI Engineer Code Summit logo and website on a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/60127967664be2a1c3925e92c7211c332630dae20f11b6ab7de9325dc6e999df.webp)

AI Engineer Code Summit 20:25 The closing card displays the AI Engineer Code Summit logo above the event website, ai.engineer.

Read the talk

## Context Engineering for Complex Codebases: Research, Plan, Implement, and Keep Humans Thinking

![Selected presentation frame from No Vibes Allowed: Solving Hard Problems in Complex Codebases – Dex Horthy, HumanLayer at 490 seconds](https://ai.engineer/api/talk-essay-media/ad04c37420652e40dbfadcefa10190f83df09a6c3ddcf7b0ab9765c7521b6e41)

Context Engineering for Complex Codebases: Research, Plan, Implement, and Keep Humans Thinking

Dex Horthy explains how intentional context compaction, targeted research, explicit implementation plans, and human review can help coding agents work more effectively in existing codebases without sacrificing team understanding.

From a talk by [Dex Horthy](https://ai.engineer/speakers/dex-horthy)

At a glance

### Ideas worth remembering

- Optimize an agent’s context for **correctness, completeness, manageable size, and constructive trajectory**; incorrect information is more damaging than missing information or excess noise. [4:52](https://www.youtube.com/watch?v=rmvDxxNubIg&t=292s)
- Use **intentional compaction** to preserve relevant findings, files, and implementation details while starting fresh context windows without repeating exploratory work. [2:52](https://www.youtube.com/watch?v=rmvDxxNubIg&t=172s)
- Treat **subagents** as isolated research contexts that return concise findings, not as fictional frontend, backend, or QA teammates. [6:34](https://www.youtube.com/watch?v=rmvDxxNubIg&t=394s)
- Ground research in the current code, then create explicit plans with concrete changes and tests; review those plans to maintain **mental alignment** and catch mistakes before they multiply. [13:57](https://www.youtube.com/watch?v=rmvDxxNubIg&t=837s)
- Scale the workflow to the task: simple changes may need no formal research, while complex or cross-repository work can benefit from deeper investigation and repeated compaction. [17:40](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1060s)
- Keep humans responsible for architectural reasoning and organizational change: coding agents can amplify sound judgment, but they cannot substitute for it. [10:00](https://www.youtube.com/watch?v=rmvDxxNubIg&t=600s)

01 [0:24 ↗](https://www.youtube.com/watch?v=rmvDxxNubIg&t=24s)

### Why existing codebases expose the limits of casual AI coding

![Selected presentation frame from No Vibes Allowed: Solving Hard Problems in Complex Codebases – Dex Horthy, HumanLayer at 78 seconds](https://ai.engineer/api/talk-essay-media/c83674416d2c2af6f5cb92ee286c456c59c5345c925eef7eaaa01e75cf8321ff)

Why existing codebases expose the limits of casual AI coding

Dex Horthy frames the central problem as a mismatch between apparent output and durable engineering progress. He describes AI-assisted software development that produces more shipped code while also creating rework, code churn, and technical debt. Straightforward greenfield projects may suit coding agents, but large, established systems present a different challenge: understanding existing architecture, navigating accumulated constraints, and making changes that do not simply create another cleanup project. [0:24](https://www.youtube.com/watch?v=rmvDxxNubIg&t=24s)

His proposed response is **context engineering**: improving what current models can accomplish by deliberately managing the information available in their context windows. Horthy says his three-person team spent eight difficult weeks changing how it collaborated and built software, ultimately reporting approximately two to three times more throughput. He presents that experience as a team-specific result and motivation for the workflow, not as a guaranteed outcome for every organization. [1:09](https://www.youtube.com/watch?v=rmvDxxNubIg&t=69s)

The objective extends beyond generating correct-looking code. Horthy identifies several requirements at once: agents must handle brownfield codebases and complex problems, avoid low-quality output, preserve **mental alignment** across the team, and meaningfully offload work to AI. Those goals can conflict when increased code generation outpaces human understanding, making collaboration and review part of the technical problem rather than an afterthought. [2:02](https://www.youtube.com/watch?v=rmvDxxNubIg&t=122s)

02 [2:52 ↗](https://www.youtube.com/watch?v=rmvDxxNubIg&t=172s)

### Treat the context window as a limited engineering resource

![Selected presentation frame from No Vibes Allowed: Solving Hard Problems in Complex Codebases – Dex Horthy, HumanLayer at 274 seconds](https://ai.engineer/api/talk-essay-media/106e484007daf196d04f1b3ebd2b19b6829a9e93ab3d481c4fccdeb016336964)

Treat the context window as a limited engineering resource

A common failure pattern begins when someone asks an agent to complete a task, repeatedly corrects its mistakes, and continues until the conversation becomes unwieldy. Restarting with a fresh context and clearer steering can help, but Horthy recommends a more deliberate technique: **intentional compaction**. The agent compresses useful information from an existing conversation into a reviewable Markdown document, allowing a new agent or context window to begin from the important findings without repeating the entire investigation. [2:52](https://www.youtube.com/watch?v=rmvDxxNubIg&t=172s)

The value of compaction depends on selecting information that materially affects the next decision. Searching for files, understanding control flow, editing code, and collecting test or build output all consume context, as do verbose tool responses. A useful compacted artifact should preserve the task, relevant files, and precise locations while removing unnecessary noise. Horthy characterizes coding models as stateless across the information not present in the current conversation, so the quality of their next action depends on the quality of the tokens available to them. [3:59](https://www.youtube.com/watch?v=rmvDxxNubIg&t=239s)

He evaluates context along four dimensions: **correctness**, **completeness**, **size**, and conversational **trajectory**. Incorrect information is the most damaging, followed by missing information and excessive noise; repeated failed attempts can also establish an unhelpful interaction pattern. His informal **dumb zone** describes degraded results as a context window fills: using Claude Code as an example, he suggests that diminishing returns may begin around 40 percent utilization, while emphasizing that the threshold varies with the model and task complexity. [4:52](https://www.youtube.com/watch?v=rmvDxxNubIg&t=292s)

### Intentional context compaction

**Existing context** Investigation and accumulated conversation

**Compacted artifact** Task, relevant files, and line numbers

**Fresh agent** Begins with compressed findings

A working conversation becomes a concise artifact that starts a new agent with relevant findings.

Read the diagram as text
- **Existing context.** Investigation and accumulated conversation
- **Compacted artifact.** Task, relevant files, and line numbers
- **Fresh agent.** Begins with compressed findings
- Existing context → Compacted artifact: Compress into Markdown.
- Compacted artifact → Fresh agent: Provide reviewed findings.

03 [6:34 ↗](https://www.youtube.com/watch?v=rmvDxxNubIg&t=394s)

### Use subagents and research-plan-implement to compress work

![Selected presentation frame from No Vibes Allowed: Solving Hard Problems in Complex Codebases – Dex Horthy, HumanLayer at 475 seconds](https://ai.engineer/api/talk-essay-media/bd6ccb9a979a7eebe35dc79451b8980bf4d8be87997a6b4a9631b8958345ad1e)

Use subagents and research-plan-implement to compress work

Horthy argues that **subagents** are most useful as a mechanism for controlling context, not as simulated organizational roles. Instead of assigning agents anthropomorphic titles, a parent agent can delegate a bounded investigation to a separate context window. That worker performs the expensive searching and reading, then returns a concise finding—such as the relevant file—so the parent can proceed without absorbing every exploratory step. [6:34](https://www.youtube.com/watch?v=rmvDxxNubIg&t=394s)

He builds on that pattern with **frequent intentional compaction**, organized into three practical phases: **research**, **plan**, and **implement**. Research establishes how the existing system actually works and identifies relevant files. Planning converts that understanding and the requested change into explicit steps, including filenames, code snippets, and a testing approach after each change. Implementation then executes the reviewed plan while keeping the active context focused. [7:28](https://www.youtube.com/watch?v=rmvDxxNubIg&t=448s)

The workflow is not an argument that these three labels are universally necessary or permanent. Horthy explicitly says that research-plan-implement may not remain the defining sequence; the enduring principles are compaction, context engineering, and avoiding overloaded context windows. He also rejects the idea that better results come from accumulating Markdown artifacts for their own sake: documents matter only when they accurately compress relevant truth or intent and improve execution. [17:40](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1060s)

### Research-plan-implement workflow

**Research** Identify relevant files and system behavior

**Plan** Specify changes, code snippets, and tests

**Implement** Execute the plan with low context

Context stays focused as investigated codebase truth becomes an actionable plan and then implementation.

Read the diagram as text
- **Research.** Identify relevant files and system behavior
- **Plan.** Specify changes, code snippets, and tests
- **Implement.** Execute the plan with low context
- Research → Plan: Convert findings into explicit steps.
- Plan → Implement: Run the prepared plan.

04 [11:54 ↗](https://www.youtube.com/watch?v=rmvDxxNubIg&t=714s)

### Ground research in live code and review plans before they become code

![Selected presentation frame from No Vibes Allowed: Solving Hard Problems in Complex Codebases – Dex Horthy, HumanLayer at 751 seconds](https://ai.engineer/api/talk-essay-media/de60f751a4c092360a0ba36313ce78c6fe46ae923276e524051d9cc32edd8980)

Ground research in live code and review plans before they become code

Persistent repository onboarding documents can give agents useful background, but they introduce a scaling problem. As a codebase grows, comprehensive instructions either become too long or omit important details, potentially consuming much of the effective context budget before the agent begins useful work. **Progressive disclosure** can improve this arrangement by distributing guidance across repository levels so an agent loads root-level information and only the additional context relevant to its current area. [11:54](https://www.youtube.com/watch?v=rmvDxxNubIg&t=714s)

Even carefully organized documentation can drift away from the implementation. Horthy therefore favors **on-demand compressed context**: steer the agent toward the relevant area, use targeted investigations to examine vertical slices of the system, and assemble a research document based on the current code itself. He describes this as compressing truth rather than relying on documentation that teams may fail to keep synchronized with shipped changes. [13:26](https://www.youtube.com/watch?v=rmvDxxNubIg&t=806s)

Planning then becomes **compression of intent**. A useful plan combines the research with a product requirement, bug report, or other requested change and specifies what will happen concretely enough for a human to assess the approach. Horthy says his team increasingly includes actual proposed code snippets because vague plans do not provide sufficient confidence about the resulting changes. The tradeoff is that longer plans can improve execution reliability while becoming harder to read, so each team must find a workable balance. [13:57](https://www.youtube.com/watch?v=rmvDxxNubIg&t=837s)

This review stage protects **mental alignment**: a shared understanding of how the system is changing and why. Horthy says code still gets reviewed, but reviewing plans can help technical leaders track evolving architecture and catch problems earlier without relying exclusively on large diffs. He also highlights the value of showing reviewers the implementation steps, prompts, and successful build evidence so they can understand the path behind a change rather than seeing only its final code. [15:03](https://www.youtube.com/watch?v=rmvDxxNubIg&t=903s)

05 [8:15 ↗](https://www.youtube.com/watch?v=rmvDxxNubIg&t=495s)

### Recognize the limits and scale the process to the problem

![Selected presentation frame from No Vibes Allowed: Solving Hard Problems in Complex Codebases – Dex Horthy, HumanLayer at 545 seconds](https://ai.engineer/api/talk-essay-media/55e52852bed4638bc55320caf7213ea37f8e05a8570408896f12d2302fc3dfcb)

Recognize the limits and scale the process to the problem

Horthy illustrates the approach with work on a 300,000-line Rust codebase for a programming language associated with Boundary ML. He describes comparing plans produced with and without research, discarding weak research outputs, and receiving a positive response to a proposed fix. In a separate extended session on BAML, he reports shipping 35,000 lines of code over seven hours, while explicitly noting that some of that volume came from generated code and updated golden files; one pull request was merged approximately a week later. These examples are presented as specific experiences, not controlled measurements or evidence that raw line counts equal productivity. [8:15](https://www.youtube.com/watch?v=rmvDxxNubIg&t=495s)

The limitations are equally important. An attempt to remove Hadoop dependencies from Parquet Java did not initially succeed, and Horthy says the collaborators ultimately returned to a whiteboard after identifying the system’s pitfalls. His conclusion is that AI cannot replace the underlying engineering judgment: it amplifies the thinking already invested in the task, and a misunderstanding in research can misdirect an entire implementation while a flawed plan can produce many flawed lines of code. [9:02](https://www.youtube.com/watch?v=rmvDxxNubIg&t=542s)

The appropriate amount of process depends on the change. Altering a button color may need only a direct instruction; a small feature may require a simple plan; work spanning multiple repositories may justify dedicated research followed by planning; especially difficult problems can demand still more context engineering. Horthy argues that learning this calibration takes repeated practice, recommends becoming proficient with one tool instead of continually optimizing across several, and identifies organizational adaptation as the longer-term challenge: teams need leadership, review practices, and shared workflows that prevent faster generation from becoming someone else’s cleanup burden. [17:40](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1060s)

### Related talks

- [12-Factor Agents: Patterns of reliable LLM applications — Dex Horthy, HumanLayer](https://ai.engineer/talks/8kMaTybvDUw-12-factor-agents) Dex Horthy
- [Don't Build Agents, Build Skills Instead – Barry Zhang & Mahesh Murag, Anthropic](https://ai.engineer/talks/CEvIs9y1uog-agent-skills) Barry Zhang · Mahesh Murag
- [AI Coding Workflow: From Product Idea to Tested Implementation](https://ai.engineer/talks/-QFHIoCo-Ko-ai-coding-workflow) Matt Pocock

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=rmvDxxNubIg&t=12s) [upbeat electronic music] Hi, everybody. [audience applauding] How y'all doing?

[0:23](https://www.youtube.com/watch?v=rmvDxxNubIg&t=23s) All right.

[0:24](https://www.youtube.com/watch?v=rmvDxxNubIg&t=24s) It's exciting. I'm Dex. Uh, as they did in the great intro, I've been hacking on agents for a while. Um, our talk, 12-Factor Agents at AI Engineer in June was one of the top talks of all time.

[0:34](https://www.youtube.com/watch?v=rmvDxxNubIg&t=34s) Uh, I think top eight or something, one of the best ones from, from AI Engineer in June. May or may not have said something about context engineering. Um, why am I here today?

[0:42](https://www.youtube.com/watch?v=rmvDxxNubIg&t=42s) What am I here to talk about? Um, I want to talk about one of my favorite talks from AI Engineer in June, and I know we all got the update from Igor yesterday, but they wouldn't let me change my slides, so this is gonna be about what Igor talked about in June.

[0:53](https://www.youtube.com/watch?v=rmvDxxNubIg&t=53s) Uh, basically that they surveyed 100,000 developers across all company sizes, and they found that most of the time you use AI for software engineering, you're doing a lot of rework, a lot of codebase churn.

[1:04](https://www.youtube.com/watch?v=rmvDxxNubIg&t=64s) Uh, and it doesn't really work well for complex tasks, brownfield codebases. Um, and you can see in the chart basically you are shipping a lot more, but a lot of it is just reworking the slop that you shipped last week.

[1:15](https://www.youtube.com/watch?v=rmvDxxNubIg&t=75s) So, uh, and then the other side, right, was that, uh, if you're doing greenfield little Vercel dashboard, something like this, then it's gonna work great. Uh, if you're going to go in a ten-year-old Java codebase, maybe not so much.

[1:29](https://www.youtube.com/watch?v=rmvDxxNubIg&t=89s) And this matched my experience. Personally, and talking to a lot of founders and great engineers, too much slop, uh, tech debt factory. It's just, it's not gonna work for our codebase.

[1:37](https://www.youtube.com/watch?v=rmvDxxNubIg&t=97s) Like, maybe someday when the models get better. But that's what context engineering is all about. How can we get the most out of today's models? How do we manage our context window?

[1:46](https://www.youtube.com/watch?v=rmvDxxNubIg&t=106s) So we talked about this in August. Um, I have to confess something. The first time I used Claude Code, I was not impressed. It was like, okay, this is a little bit better.

[1:54](https://www.youtube.com/watch?v=rmvDxxNubIg&t=114s) I get it. I like the UX. Um, but since then, we as a team figured something out, um, that we were actually able to get, you know, two to three X more throughput.

[2:02](https://www.youtube.com/watch?v=rmvDxxNubIg&t=122s) And we were shipping so much that we had no choice but to change the way we collaborated. We rewired everything about how we build software. Uh, it was a team of three.

[2:12](https://www.youtube.com/watch?v=rmvDxxNubIg&t=132s) It took eight weeks. It was really frickin' hard. Uh, but now that we've solved it, we're, we're never going back. This is the whole no slop thing. I think, I think we got somewhere with this.

[2:20](https://www.youtube.com/watch?v=rmvDxxNubIg&t=140s) Went super viral on Hacker News in September. Uh, we have thousands of folks who have gone onto GitHub and grabbed our, you know, Research, Plan, Implement prompt system. Um, so the goals here, which we kind of backed our way into, we need AI that can work well in brownfield codebases, that can solve complex problems.

[2:38](https://www.youtube.com/watch?v=rmvDxxNubIg&t=158s) No slop, right? No more slop. Uh, and we had to maintain mental alignment. I'll talk a little bit more about what that means in a minute. And of course, we want to spend-- with everything, we want to spend as many tokens as possible.

[2:48](https://www.youtube.com/watch?v=rmvDxxNubIg&t=168s) What we can offload meaningfully to the AI is really, really important. Um, super high leverage. So this is advanced context engineering for coding agents. Um, I'll start with kind of, like, framing this.

[2:59](https://www.youtube.com/watch?v=rmvDxxNubIg&t=179s) The most naive way to use a coding agent is to ask it for something and then tell it why it's wrong and resteer it and ask and ask and ask until you run out of context or you give up or you cry.

[3:09](https://www.youtube.com/watch?v=rmvDxxNubIg&t=189s) Um, we can be a little bit smarter about this. Most people discover this pretty early on in their AI, like, exploration, uh, is that it might be better if you start a conversation and you're off track that, uh, you just start a new context window.

[3:24](https://www.youtube.com/watch?v=rmvDxxNubIg&t=204s) You say, "Okay, we went down that path. Let's start again. Same prompt, same task, but this time we're gonna go down this path. And, like, don't go over there 'cause that doesn't work."

[3:31](https://www.youtube.com/watch?v=rmvDxxNubIg&t=211s) So, uh, how do you know when it's time to start over? If you see this- [laughing]

[3:39](https://www.youtube.com/watch?v=rmvDxxNubIg&t=219s) ... it's probably time to start over, right? This is what Claude says when you tell it it's screwing up. Um, so we can be even smarter about this. We can do what I call intentional compaction.

[3:50](https://www.youtube.com/watch?v=rmvDxxNubIg&t=230s) Um, and this is basically whether you're on track or not, you can take, uh, your existing context window and ask the agent to compress it down into a markdown file.

[3:59](https://www.youtube.com/watch?v=rmvDxxNubIg&t=239s) You can review this. You can tag it. And then when the new agent starts, it gets straight to work instead of having to do all that searching and codebase understanding and getting caught up.

[4:07](https://www.youtube.com/watch?v=rmvDxxNubIg&t=247s) Um, what goes into compaction? Well, the question is, like, what takes up space in your context window? So, um, it's looking for files. It's understanding code flow. It's editing files.

[4:18](https://www.youtube.com/watch?v=rmvDxxNubIg&t=258s) It's test and build output. And if you have one of those MCPs that's dumping JSON and a bunch of UUIDs in your context window, you know, God help you.

[4:27](https://www.youtube.com/watch?v=rmvDxxNubIg&t=267s) Uh, so what should we compact? I'll give more on the specifics here, but this is a really good compaction. This is exactly what we're working on, the exact files and line numbers that matter to the problem that we're solving.

[4:37](https://www.youtube.com/watch?v=rmvDxxNubIg&t=277s) Um, why are we so obsessed with context? Because LLMs are pu-- I actually got roasted on YouTube for this one. They're not pure functions 'cause they're non-deterministic, but they are stateless.

[4:46](https://www.youtube.com/watch?v=rmvDxxNubIg&t=286s) And the only way to get better, better performance out of an LLM is to put better tokens in, and then you get better tokens out. And so every turn of the loop when Claude is picking the next tool or any coding agent is picking the next tool, and there could be hundreds of right next steps and hundreds

[4:59](https://www.youtube.com/watch?v=rmvDxxNubIg&t=299s) of wrong next steps. But the only thing that influences what comes out next is what is in the conversation so far. So we're gonna optimize this context window for correctness, completeness, size, and a little bit of trajectory.

[5:11](https://www.youtube.com/watch?v=rmvDxxNubIg&t=311s) And the trajectory one is interesting because a lot of people say, "Well, the-- I, I told the agent to do something, and it did something wrong, so I corrected it and I yelled at it, and then it did something wrong again, and then I yelled at it."

[5:20](https://www.youtube.com/watch?v=rmvDxxNubIg&t=320s) And then the LLM is looking at this conversation, says, "Okay, cool, I did something wrong and the human yelled at me, and I did something wrong and the human yelled at me."

[5:26](https://www.youtube.com/watch?v=rmvDxxNubIg&t=326s) So the next most likely convers-- token in this conversation is, "I better do something wrong so the human can yell at me again." So what-- mind, be mindful of your trajectory.

[5:35](https://www.youtube.com/watch?v=rmvDxxNubIg&t=335s) If you were going to invert this, the worst thing you can have is incorrect information, then missing information, and then just too much noise. Um, if you like equations, there's a dumb equation if you want to think about it this way.

[5:46](https://www.youtube.com/watch?v=rmvDxxNubIg&t=346s) Um, Geoff Huntley, uh, did a lot of research on coding agents. Uh, he put it really well. Just the more you use the context window, the worse outcomes you'll get.

[5:55](https://www.youtube.com/watch?v=rmvDxxNubIg&t=355s) This leads to a concept, um, and a very, very, uh, academic concept called the dumb zone. So you have your context window. You have 168,000 tokens, roughly. Some are re-reserved for output and compaction.

[6:05](https://www.youtube.com/watch?v=rmvDxxNubIg&t=365s) This varies by model, um, but we'll use Claude Code as an example here. Around the forty percent line is where you're going to start to see some diminishing returns depending on your task.

[6:14](https://www.youtube.com/watch?v=rmvDxxNubIg&t=374s) Um, if you have too many MCPs in your coding agents, you are doing all your work in the dumb zone and you're never gonna get good results. People talked about this, I'm not gonna talk about that one.

[6:22](https://www.youtube.com/watch?v=rmvDxxNubIg&t=382s) Your mileage may vary. Forty percent is like it depends on how complex the task is, but this is kind of a good guideline. Um, so back to compaction, or as I will call it from now on, cleverly avoiding the dumb zone.

[6:35](https://www.youtube.com/watch?v=rmvDxxNubIg&t=395s) Um, we can do sub-agents. Um, if you have a front-end sub-agent and a back-end sub-agent and a QA sub-agent and a data, data scientist sub-agent, please stop. Sub-agents are not for anthropomorphizing roles, they are for controlling context.

[6:49](https://www.youtube.com/watch?v=rmvDxxNubIg&t=409s) And so what you can do is if you wanna go find how something works in a large codebase, um, you can steer the coding agent to do this if it supports sub-agents, or you can build your own sub-agent system.

[6:58](https://www.youtube.com/watch?v=rmvDxxNubIg&t=418s) But basically you say, "Hey, go find how this works." And it can fork out a new context window that is gonna go do all that reading and searching and finding and reading entire files and understanding the codebase, and then just return a really, really succinct message back up to the parent agent of just like, "Hey, the file

[7:15](https://www.youtube.com/watch?v=rmvDxxNubIg&t=435s) you want is here." Parent agent can read that one file and get straight to work. And so this is really powerful. If you wield these correctly, you can get good responses like this, and then you can manage your context really, really well.

[7:28](https://www.youtube.com/watch?v=rmvDxxNubIg&t=448s) Um, what works even better than sub-agents or like a layer on top of sub-agents is a workflow I call frequent intentional compaction. We're gonna talk about research, plan, implement in a minute, but like the point is you're constantly stay-- keeping your context window small.

[7:41](https://www.youtube.com/watch?v=rmvDxxNubIg&t=461s) You're building your entire workflow around context management. So comes in three phases, research, plan, implement, um, and we're gonna try to stay in the smart zone the whole time.

[7:51](https://www.youtube.com/watch?v=rmvDxxNubIg&t=471s) So the research is all about understanding how the system works, finding the right files, staying objective. Here's a prompt you can use to do research. Here's the output of, um, a research prompt.

[8:00](https://www.youtube.com/watch?v=rmvDxxNubIg&t=480s) These are all open source. You can go grab them and play with them yourself. Um, y- planning, you're gonna outline the exact steps. You're gonna include file names and line snippets.

[8:08](https://www.youtube.com/watch?v=rmvDxxNubIg&t=488s) You're gonna be very explicit about how we're gonna test things after every change. Here's a good planning prompt. Here's one of our plans. It's got actual code snippets in it.

[8:15](https://www.youtube.com/watch?v=rmvDxxNubIg&t=495s) Um, and then we're gonna implement. And if you've read one of these plans, you can see very easily how the dumbest model in the world is probably not gonna screw this up.

[8:22](https://www.youtube.com/watch?v=rmvDxxNubIg&t=502s) Um, so we just go through and we run the plan, and we keep the context low. As a planning prompt, like I said, it's the least exciting part of the process.

[8:29](https://www.youtube.com/watch?v=rmvDxxNubIg&t=509s) Um, I wanted to put this into practice. So working for us, uh, I do a podcast with my buddy, uh, Vaibhav, who's the CEO of a company called Boundary ML.

[8:36](https://www.youtube.com/watch?v=rmvDxxNubIg&t=516s) Uh, and I said, "Hey, I'm gonna try to one-shot a fix to your three hundred thousand line Rust codebase for a programming language." [laughs]

[8:44](https://www.youtube.com/watch?v=rmvDxxNubIg&t=524s) Um, and the whole episode goes in, it's like an hour and a half. Uh, I'm not gonna talk through it right now. But we built a bunch of research, then we threw them out 'cause they were bad, and then we made a plan, and we made a plan without research and with research and compared all the results.

[8:53](https://www.youtube.com/watch?v=rmvDxxNubIg&t=533s) It's a fun time. Uh, by-- That was Monday night. By Tuesday morning, we were on the show, and the CTO had like seen the PR and like didn't realize I was doing it as a bit for a podcast, and basically was like, "Yeah, this looks good.

[9:04](https://www.youtube.com/watch?v=rmvDxxNubIg&t=544s) We'll get it in the next release." He, I think he was a little confused. Um, here's the, the plan. But anyways, uh, yeah, confirmed. Works in brownfield codebases and no slop.

[9:15](https://www.youtube.com/watch?v=rmvDxxNubIg&t=555s) But I wanted to see if we could solve complex problems. [laughs] So Vaibhav was still a little skeptical. I sat down, we sat down for like seven hours on a Saturday and we shipped thirty-five thousand lines of code to BAML.

[9:24](https://www.youtube.com/watch?v=rmvDxxNubIg&t=564s) One of the PRs got merged like a week later. I will say some of this is code gen. You know, you update your behavior, all the golden files update and stuff.

[9:31](https://www.youtube.com/watch?v=rmvDxxNubIg&t=571s) But we shipped a lot of code that day. Um, he estimates it was about one to two weeks in seven hours, and, uh, so cool. We can solve complex problems.

[9:40](https://www.youtube.com/watch?v=rmvDxxNubIg&t=580s) There are limits to this. I sat down with my buddy Blake. We tried to remove Hadoop dependencies from Parquet-Java. If you know what Parquet-Java is, I'm sorry, [audience laughing] uh, for whatever happened to you to get you to this point in your career.

[9:53](https://www.youtube.com/watch?v=rmvDxxNubIg&t=593s) Uh, it did not go well. Uh, here's the plans. Here's the research. Uh, at a certain point, we threw everything out and we actually went back to the whiteboard.

[10:00](https://www.youtube.com/watch?v=rmvDxxNubIg&t=600s) We had to actually-- Once we had learned where were the, where all the foot guns were, we r- we went back to, okay, how is this actually gonna fit together?

[10:07](https://www.youtube.com/watch?v=rmvDxxNubIg&t=607s) Um, and this brings me to a really interesting point that, uh, Jake's gonna talk about later. Uh, do not outsource the thinking. AI cannot replace thinking, it can only amplify the thinking you have done or the lack of thinking you have done.

[10:19](https://www.youtube.com/watch?v=rmvDxxNubIg&t=619s) So people ask, "So, so Dex, this is spec-driven development, right?" No. Spec-driven development is broken. Not the idea, but the phrase. Um,

[10:32](https://www.youtube.com/watch?v=rmvDxxNubIg&t=632s) it's not well defined. This is Birgitta from ThoughtWorks. Um, and a lot of people just say spec, and they mean a more detailed prompt. Does anyone remember this picture?

[10:41](https://www.youtube.com/watch?v=rmvDxxNubIg&t=641s) Does anyone know what this is from? All right, that's a deep cut. Uh, there will never be a year of agents because of semantic diffusion. Martin Fowler said this in two thousand and six.

[10:49](https://www.youtube.com/watch?v=rmvDxxNubIg&t=649s) We come up with a good term with a good definition, and then everybody gets excited and everybody starts meaning it to mean a hundred things to a hundred different people, and it becomes useless.

[10:59](https://www.youtube.com/watch?v=rmvDxxNubIg&t=659s) We had an agent is a person, an agent is a microservice, an agent is a chatbot, an agent is a workflow. And thank you, Simon. We're back to the beginning.

[11:07](https://www.youtube.com/watch?v=rmvDxxNubIg&t=667s) An agent is just tools in a loop. Um, this is happening to spec-driven dev. I used to have Sean's, uh, slide in the beginning of this talk, but it caused a bunch of people to focus on the wrong things.

[11:17](https://www.youtube.com/watch?v=rmvDxxNubIg&t=677s) His thing of like, forget the code, it's like assembly now, and you just focus on the markdown. Very cool idea, but people say spec-driven dev is writing a better prompt, a product requirements document.

[11:26](https://www.youtube.com/watch?v=rmvDxxNubIg&t=686s) Sometimes it's using like verifiable feedback loops and backpressure. Maybe it is treating the code like assembly like Sean taught us. Um, but a lot of people is just using a bunch of markdown files while you're coding.

[11:37](https://www.youtube.com/watch?v=rmvDxxNubIg&t=697s) Or my favorite, I just stumbled upon this last week, uh, a spec is, uh, documentation for an open source library. So it's gone. It's-- As spec-driven dev is overhyped, it's useless now.

[11:48](https://www.youtube.com/watch?v=rmvDxxNubIg&t=708s) It's semantically diffused. Um, so I wanna t-talk about like four things that actually work today, the tactical and practical steps that we found working internally and with a bunch of users.

[11:58](https://www.youtube.com/watch?v=rmvDxxNubIg&t=718s) Um, we do the research, we figure out how the system works. Um, you remember Memento? This is the best, the best movie on context engineering, as Peter says it. [audience laughing]

[12:07](https://www.youtube.com/watch?v=rmvDxxNubIg&t=727s) This guy wakes up, he d-- has no memory. He has to like read his own [REDACTED:physical_attribute] to figure out who he is and what he's up to. [audience laughing] If you don't onboard your agents, they will make stuff up.

[12:17](https://www.youtube.com/watch?v=rmvDxxNubIg&t=737s) And so if this is your team, this is very simplified for most of you. Most of you have much bigger orgs than this. But let's say you wanna do some work over here.

[12:23](https://www.youtube.com/watch?v=rmvDxxNubIg&t=743s) Um, one thing you could do is you could put onboarding into every repo. You put a bunch of context, here's the repo, here's how it works. This is a compression of all the context in the codebase that the agent can see ahead of time before actually getting to work.

[12:36](https://www.youtube.com/watch?v=rmvDxxNubIg&t=756s) This is challenging because sometimes it gets too long. As your codebase gets really big, you either have to make this longer or you have to leave information out. And so as you, uh, are reading through this, you're gonna read the context of this big five million line monorepo, and you're gonna use all the smart zone just to

[12:53](https://www.youtube.com/watch?v=rmvDxxNubIg&t=773s) learn how it works, and you're not gonna be able to do any good tool calling in the dumb zone. So that's, uh, you can-- [laughs]

[13:01](https://www.youtube.com/watch?v=rmvDxxNubIg&t=781s) you can shard this down the stack. You can do the-- Just talking about progressive disclosure, you could split this up, right? You could just put a file in the root of every repo, and then, like, at every level, you have, like, additional context based on if you're working here, this is what you need to know.

[13:15](https://www.youtube.com/watch?v=rmvDxxNubIg&t=795s) Uh, we don't document the files themselves 'cause they're the source of truth. But then as your agent is working, you know, you pull in the root context, and then you pull in the sub-context.

[13:22](https://www.youtube.com/watch?v=rmvDxxNubIg&t=802s) And we won't talk about any specific... Like, you could use CLAUDE.md for this, you can use hooks for this, whatever it is. Um, but then you still have plenty of room in the smart zone 'cause you're only pulling in what you need to know.

[13:31](https://www.youtube.com/watch?v=rmvDxxNubIg&t=811s) Um, the problem with this is that it gets out of date. And so every time you ship a new feature, you need to kinda, like, cache, invalidate, and rebuild large parts of this internal documentation.

[13:42](https://www.youtube.com/watch?v=rmvDxxNubIg&t=822s) And you could use a lot of AI and make it part of your process to update this. Um, but I wanna ask a question. Between the actual code, the function names, the comments, and the documentation, does anyone wanna guess what is on the Y-axis of this chart?

[13:57](https://www.youtube.com/watch?v=rmvDxxNubIg&t=837s) Slop.

[13:57](https://www.youtube.com/watch?v=rmvDxxNubIg&t=837s) Slop. It's actually the amount of lies you can find [audience laughing] in any one part of your codebase. Um, so you could make it part of your process to update this, but you probably shouldn't 'cause you probably won't.

[14:08](https://www.youtube.com/watch?v=rmvDxxNubIg&t=848s) What we prefer is on-demand compressed context. So if I'm building a feature that me- relates to SCM providers in Jira and Linear, um, I would just give it a little bit of steering.

[14:17](https://www.youtube.com/watch?v=rmvDxxNubIg&t=857s) I would say, "Hey, we're going over in, like, this, like, part of the codebase over here." Um, and a good research, uh, prompt or, or slash command might take you-- or skill even, uh, launch a bunch of sub-agents to take these vertical slices through the codebase, and then build up a research document that is just a snapshot

[14:34](https://www.youtube.com/watch?v=rmvDxxNubIg&t=874s) of the actually true, based on the code itself, parts of the codebase that matter. We are compressing truth. Um, planning is leverage. Planning is about compression of intent. Um, and in plan, we're gonna outline the exact steps.

[14:48](https://www.youtube.com/watch?v=rmvDxxNubIg&t=888s) We'll take our research and our PRD or our bug ticket or our whatever it is, and we create a plan, and we create a plan file. So we're compacting again.

[14:55](https://www.youtube.com/watch?v=rmvDxxNubIg&t=895s) And I wanna pause to talk about mental alignment. Um, does anyone know what code review is for? [chattering] [laughs]

[15:04](https://www.youtube.com/watch?v=rmvDxxNubIg&t=904s) Mental alignment. Mental alignment. It's, it is about finding, making sure things are correct and stuff, but the most important thing is how do we keep everybody on the team on the same page about how the codebase is changing and why.

[15:14](https://www.youtube.com/watch?v=rmvDxxNubIg&t=914s) And I can read a thousand lines of Golang every week. Uh, sorry, I can't read a thousand. It's hard. I can do it. I don't want to. Um, and as our team grows, I-- all the code gets reviewed.

[15:23](https://www.youtube.com/watch?v=rmvDxxNubIg&t=923s) We don't not read the code. But I, as, you know, a technical leader in the, in the, on the team, I can read the plans, and I can keep up to date, and I can...

[15:30](https://www.youtube.com/watch?v=rmvDxxNubIg&t=930s) That's enough. I can catch some problems early, and I maintain understanding of how the system is evolving. Um, Mitchell had this really good post about how he's been putting his Amp threads on his pull requests so that you can see not just, "Hey, here's a wall of green text in GitHub," but, "Here's the exact steps.

[15:44](https://www.youtube.com/watch?v=rmvDxxNubIg&t=944s) Here's the prompts. And hey, I ran the build at the end and it passed." This takes the reviewer on a journey in a way that a GitHub PR just can't.

[15:51](https://www.youtube.com/watch?v=rmvDxxNubIg&t=951s) And as you're shipping more and more in two to three times as much code, it's really on you to find ways to keep your team on the same page and show them, "Here's the steps I did, and here's how we tested it manually."

[16:02](https://www.youtube.com/watch?v=rmvDxxNubIg&t=962s) Um, your goal is leverage, so you want high confidence that the model will actually do the right thing. I can't read this plan and know what actually is gonna happen and what code changes are gonna happen.

[16:11](https://www.youtube.com/watch?v=rmvDxxNubIg&t=971s) So we've, over time, iterated towards our plans include actual code snippets of what's gonna change. So your goal is leverage. You want compression of intent, and you want reliable execution.

[16:21](https://www.youtube.com/watch?v=rmvDxxNubIg&t=981s) Um, and so I don't know. I have a physics background. We like to draw lines through the center of peaks and curves. Uh, [laughs] as your plans get longer, reliability goes up, readability goes down.

[16:31](https://www.youtube.com/watch?v=rmvDxxNubIg&t=991s) There's a sweet spot for you and your team and your codebase. You should try to find it. Because when we review the research and the plans, if they're good, then we can get mental alignment.

[16:40](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1000s) Um, don't outsource the thinking. I've said this before. This is not magic. There is no perfect prompt. You still-- It will not work if you do not read the plan.

[16:50](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1010s) So we built our entire process around you, the builder, are in back and forth with the agent, reading the plans as they're created. And then if you need peer review, you can send it to someone and say, "Hey, does this plan look right?

[17:00](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1020s) Is this the right approach? Is this the right order to look at these things?" Um, Jake, again, wrote a really good blog post about, like, the thing that makes research plan implement valuable is you, the human, in the loop, making sure it's correct.

[17:11](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1031s) So if you take one thing away from this talk, it should be that a bad line of code is a bad line of code. And a bad part of a plan is-- could be a hundred bad lines of code.

[17:22](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1042s) And a bad line of research, like a misunderstanding of how the system works and where things are, your whole thing's gonna be hosed. You're gonna be telling-- sending the model off in the wrong direction.

[17:31](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1051s) And so when we're working internally and with users, we're constantly trying to move human effort and focus to the highest leverage parts of this pipeline. Um, don't outsource the thinking.

[17:41](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1061s) Watch out for tools that just spew out a bunch of Markdown files just to make you feel good. I'm not gonna name names here. Uh, sometimes this is overkill, and the way I like to think about this is like, yeah, you don't always need a full research plan implement.

[17:54](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1074s) Sometimes you need more, sometimes you need less. If you're changing the color of a button, just talk to the agent and tell it what to do. Um, if you're doing, like, a simple plan and it's a small feature, if you're doing medium features across multiple repos, then do one research, then build a plan.

[18:09](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1089s) Basically, the hardest problem you can solve, the ceiling goes up, the more of this context engineering compaction you're willing to do. Um, and so if you're in the top right corner, you're probably gonna have to do more.

[18:19](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1099s) A lot of people ask me, "How do I know how much context engineering to use?" It takes reps. You will get it wrong. You have to get it wrong over and over and over again.

[18:27](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1107s) Sometimes you'll go too big. Sometimes you'll go too small. Pick one tool and get some reps. I recommend against min-maxing across Claude and Codex and all these different tools.

[18:36](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1116s) Um- So I'm not a big acronym guy. Uh, we said spec-driven dev was broken. Uh, research, plan, and implement I don't think will be the steps. The important part is compaction and context engineering and staying in the smart zone.

[18:48](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1128s) But people are calling this RPI, and there's nothing I can do about it. So, uh, just be wary. There is no perfect prompt. There is no silver bullet. Um, if you really want a hypey word, you can call this harnage, harness engineering, which is part of context engineering, and it's how you integrate with the integration points on

[19:04](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1144s) Codex, Claude, Cursor, whatever, how you customize your codebase. Um, so what's next? I think the coding agent stuff is actually gonna be commoditized. People are gonna learn how to do this and get better at it, and the hard part is gonna be how do you adapt your team and your workflow in the SDLC to work in a

[19:21](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1161s) world where 99% of your code is shipped by AI? Uh, and if you can't figure this out, you're hosed because there's kind of a rift growing where, like, staff engineers don't adopt AI because it doesn't make them that much faster, and then junior mid-level engineers use a lot 'cause it fills in skill gaps, and then it also

[19:35](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1175s) produces some slop, and then the senior engineers hate it more and more every week because they're cleaning up slop that was shipped by Cursor the week before. Uh, this is not AI's fault.

[19:44](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1184s) This is not the mid-level engineer's fault. Like, if ... Cultural change is really hard, and it needs to come from the top if it's gonna work. So if you're a technical leader at your company, pick one tool and get some reps.

[19:54](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1194s) If you wanna help, we are hiring. We're building an agentic IDE to help teams of all sizes speed run the journey to 99%, uh, AI-generated code. Uh, if you ...

[20:04](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1204s) We'd love to, we'd love to talk if you wanna work with us. Uh, go, go hit our website. Send us an email. Come find me in the hallway. Uh, thank you all so much for your energy. [audience applauds] [upbeat music]
