---
title: How to Build an AI Code Review Agent — Daksh Gupta
description: AI Engineer 官方閱讀版，Greptile 創辦人談 AI code review agent 的架構設計、降噪與評測，附逐字稿
created: 2026-12-17
updated: 2026-12-17
source: https://ai.engineer/talks/4UtrRVtUN_g-build-ai-code-review-agent
published: 2026-10-26
tags:
  - coding-agent
  - ai-agent
  - testing
  - evaluation
---

> 本檔以 defuddle 取自 AI Engineer 官方閱讀頁，正文後附官方機器逐字稿（閱讀頁上的逐字稿為動態載入，故改由閱讀頁提供的 Transcript API `https://ai.engineer/api/data/transcript?slug=youtube-d5eae3de16d561028549&format=json` 取得 JSON，按約 22 秒或每 12 段合併成段落並加上 YouTube 時間連結，文字未改寫；機器逐字稿可能含專有名詞辨識誤差）。對應 YouTube 影片 ID `4UtrRVtUN_g`（`https://www.youtube.com/watch?v=4UtrRVtUN_g`，長約 18:27，2026-10-26 上傳）。`published` 取該影片在 YouTube 的上架日（美西時間）。閱讀頁為主辦方改寫版，細節以逐字稿原文與一手回查為準。

![](https://i.ytimg.com/vi/4UtrRVtUN_g/hqdefault.jpg)

## Slide chapters

29 slide and demo groups · Timestamps are approximate.

![Greptile title slide reading Building an AI code review agent, credited to Daksh from Greptile.](https://assets.ai.engineer/sites/aiecode2025/sha256/558e5267bd3f65b0ccf8e5f981e02a419c62313191ef4ce261d4587083041436.webp)

Building an AI code review agent 0:12 Daksh introduces Greptile’s agents, which review and test pull requests with full codebase context to find bugs, logical errors and code quality concerns, primarily in AI-generated code.

![Slide stating that more than 1% of GitHub pull requests go through Greptile each day, with NVIDIA, Coinbase, Scale, Vanta, Decagon and PostHog logos.](https://assets.ai.engineer/sites/aiecode2025/sha256/33cc0b560b7a20b7cf68157952162a010d5a172c9c8dd95c2698aa48e816ea21.webp)

Greptile usage and customer examples 0:31 Greptile reports handling more than 1% of GitHub pull requests each day. Six customer logos illustrate its reach; Daksh names NVIDIA’s CUDA codebase and Coinbase’s wallet as examples of the different codebases it reviews.

![Codebase context, running the code and choosing the right model for each task feed into reviewing and testing the pull request.](https://assets.ai.engineer/sites/aiecode2025/sha256/0f772d50c22be49b6cd342e6b9294bae1c4f02cc9dd2e25e6215055957797601.webp)

Why Greptile 1:20 Three inputs converge on pull-request review and testing: codebase context, sandboxed code execution, and task-specific model selection. Gupta frames these as capabilities to implement in your own review agent.

![Audience slide listing building your own review agent and choosing a review tool.](https://assets.ai.engineer/sites/aiecode2025/sha256/1467feb113adfcdb475b85cb2fe2c43127c2402995f922dd4ed6a1e19e119d06.webp)

Who this is for 2:30 The talk serves two audiences: people building their own review agent and teams choosing a review or testing tool. Understanding how these agents work helps buyers distinguish a good one from a great one.

![Section divider with the title Basic workflow and a short green accent line.](https://assets.ai.engineer/sites/aiecode2025/sha256/84289a572539a9dca5824715d8635d930bf0348cbd7ed99ceaf729a61bd3709a.webp)

Basic workflow 2:33 The walkthrough starts from scratch: build a review agent to address the validation bottleneck as engineers and other teams write more code with AI.

![Basic workflow slide showing an empty outlined box labeled Sandbox on the right.](https://assets.ai.engineer/sites/aiecode2025/sha256/6036e2890739fc63174ffb6e51271ac8a7a2db1292a3c152a2c9b130e1b036db.webp)

Basic workflow: sandbox 3:03 Gupta starts the code-review workflow with a sandbox to hold the agent. This initial build shows the environment as an empty box, before introducing what runs inside it.

![GitHub on the left sends a right-pointing arrow labeled PR webhook toward a Sandbox containing a green Agent box.](https://assets.ai.engineer/sites/aiecode2025/sha256/e6a7f8d91dc758baa02a09663a8797159e28f2122d56af9ffc9ed227ddaedd4a.webp)

Basic workflow: GitHub webhook to a sandboxed agent 3:24 A GitHub PR webhook sends pull-request contents to an agent running inside a sandbox. The agent reviews the code from a prompt, and GitHub’s review APIs carry its feedback back to the pull request.

![Statement slide reading You can build this in a day, with a short green accent line.](https://assets.ai.engineer/sites/aiecode2025/sha256/873c4227c5f4f7b173bbad288d68ab0eff01ccb9088d428f11fee1499e0a405f.webp)

You can build this in a day 3:55 Gupta presents a basic review agent as a one-day build: send it a pull request and get feedback about five minutes later. That working loop is a starting point, not proof that it reviews code well.

![Five review-agent problems: missed bugs, missing context, expensive reviews, nitpicky comments, and new bugs on every rerun.](https://assets.ai.engineer/sites/aiecode2025/sha256/319427affcca25e3d8e4794a07fcb2ee499ad6adb490c9f4ea074d7fb14695e1.webp)

Then you run it 5:45 A basic review agent can miss bugs and context, run up review costs, and produce nitpicks or fresh findings on every rerun of the same PR. Gupta warns that coding agents resolving every nitpick can leave overly defensive code.

![Section divider reading “1. Optimizing the prompt” beneath a short green accent line.](https://assets.ai.engineer/sites/aiecode2025/sha256/18b4b43f5210332fee6fe3c983ce8c18e53a96b6037bb8bbd0ced3fcc1a4fd73.webp)

1\. Optimizing the prompt 6:00 Gupta introduces prompt optimization as the first improvement to the code review agent, describing it as the lowest hanging fruit.

![Slide titled “The prompt” with two guidelines: look for specific bug types and skip the nitpicks.](https://assets.ai.engineer/sites/aiecode2025/sha256/33a46117eed06f8daa11c6828f0e7210317072ca9dcba79cdbce930c097d8fda.webp)

The prompt 6:13 Focus the review prompt on specific bug types drawn from past outages and incidents in your codebase. Define what counts as a nitpick, then explicitly tell the agent to skip those comments.

![Slide titled “Bugs are rare” showing a dense grid of gray dots with the caption “1,000 dots. One bug.” and an illustration label.](https://assets.ai.engineer/sites/aiecode2025/sha256/89321e3e341b60da32d75a03325d6404c2ae87e5c01b5bb03ce2a273f3228e62.webp)

Bugs are rare 6:53 One red dot among 1,000 illustrates why missed bugs can stay hidden. Gupta warns that a review agent can appear effective for a long time while missing catastrophic bugs, because those bugs occur so rarely.

![Workflow from historical PRs with known bugs to running the review agent and comparing with known bugs, with a prompt-tuning feedback loop.](https://assets.ai.engineer/sites/aiecode2025/sha256/839e2a7434864a474f1f4c945dbd3d5a80bcd49c9d775e9bbc1bc9d89215050e.webp)

A dataset of historical PRs 7:43 Run the review agent on historical PRs with known bugs, compare what it catches, and tune its prompt in a feedback loop. Keep updating the dataset as bug types change; past incidents cannot cover every new failure.

![White section slide with a short green accent above the heading “2. Model inversion.”](https://assets.ai.engineer/sites/aiecode2025/sha256/f42279d338103eda05d9de38a5dc2f465fc2214159152dd40bc002c0a24137c6.webp)

2\. Model inversion 9:00 Gupta introduces model inversion, motivated by his observation that Claude and Codex models produce different kinds of bugs.

![Claude and GPT / Codex author boxes feed a central model inverter, which points to GPT / Codex and Claude reviewer boxes.](https://assets.ai.engineer/sites/aiecode2025/sha256/da809cf794fafd04b6c0b87738683a1f45030dff3baec1b5626653cfcb2abe55.webp)

Different author, different reviewer 9:55 The model inverter routes Claude-authored code to GPT / Codex for review, and vice versa. Gupta recommends switching models because the same model can repeat its code-generation failures during review.

![Large green “~10%” above the statement “higher bug catch rate in our research.”](https://assets.ai.engineer/sites/aiecode2025/sha256/44ef0a8917b0ed0c54299104b80b24592be09cfac64ca6ba0bd737797e4df3ab.webp)

Reported ~10% higher bug catch rate 10:44 Greptile reports a ~10% higher bug catch rate in its research when a different model reviews the code than the one that wrote it. Gupta recommends this model inversion for code review.

![White section slide with a short green accent above the heading “3. Codebase context.”](https://assets.ai.engineer/sites/aiecode2025/sha256/98a7c8813635fdc461881f335a7279a56e227b655fd31c2eda9387ba6bbef1fa.webp)

3\. Codebase context 11:05 Gupta introduces codebase context as the third improvement to AI code review. He argues that broad grep-and-read searches are imprecise and costly, motivating more targeted retrieval.

![Diagram showing changed code in Repo A leading to a service and then an auth check in Repo B. Text states that the diff is only one part of the path and highlights false positives and missed bugs.](https://assets.ai.engineer/sites/aiecode2025/sha256/d68da3706309b2b06f76f4ee2e6082243cdd8ba85dea224fd622048d4500254c.webp)

Codebase context 12:03 Changed code in Repo A connects through a service to an auth check in Repo B. Reviewing only the diff risks false positives and missed bugs: catching an auth bypass requires knowing where the code runs in an authenticated environment.

![White slide with a small green accent above the large statement: Correct code can still do the wrong thing.](https://assets.ai.engineer/sites/aiecode2025/sha256/74f461619fd505eddfd4153c669d7a3947630663bb8f29d149e2cf9f4372d1cb.webp)

Correct code can still do the wrong thing 12:36 Bug-free code can still miss the author's intent. Gupta points to one- or two-sentence Slack requests: they give an agent little detail about what the author actually wants.

![Docs and tickets feed an MCP gateway, while the codebase feeds a codebase indexer; both paths supply a review agent.](https://assets.ai.engineer/sites/aiecode2025/sha256/87c1038dca8f894ce4eddf0dfa8900729cdfb8f6b71bd5166c41e223d06a293e.webp)

Two pieces of context 13:25 The review agent gets docs and tickets through an MCP gateway and codebase context through an indexer. Together, these inputs help supply the background knowledge developers rely on but may leave out of instructions.

![Periodic codebase crawls and telemetry from reverts and incidents feed a living wiki, which supplies a review agent inside a sandbox.](https://assets.ai.engineer/sites/aiecode2025/sha256/0a1c3bdddd9731625f4aebbaa51bd0a9ab42697ee902e6333b14260b65850236.webp)

A wiki the agent can use 13:48 Periodic codebase crawls and telemetry from reverts and incidents feed a living wiki. Greptile uses this wiki to supply company context to the sandboxed review agent and make its code searches more precise.

![Section heading reading “4. Autonomous testing” on a white background with a small green accent.](https://assets.ai.engineer/sites/aiecode2025/sha256/3cefb9e12103dcc26c0ad412c6b5bacb7acb0c4e003372c089e2e0a2f86339e7.webp)

4\. Autonomous testing 14:24 Gupta introduces autonomous testing: reading React changes can suggest the code is fine, yet rendering the UI may reveal an element hidden on an iPhone.

![A PR branch feeds a development server, then a browser agent showing a mobile viewport with a Continue button; an arrow leads to a bug report.](https://assets.ai.engineer/sites/aiecode2025/sha256/5cde7cf290cffccac76e0573670064eb3bf49eff1e3b03b3e9db2ba987984e43.webp)

Does the button work on an iPhone? 14:45 A browser agent clicks through a PR branch running on a dev server in a mobile viewport, then produces a bug report. The workflow targets UI problems that reading code alone can miss, such as a button hidden on an iPhone.

![A dev box contains a PR branch with dependencies and a running app. A flow map links auth code to a sign-in flow and checkout code to a purchase flow.](https://assets.ai.engineer/sites/aiecode2025/sha256/5de40599fc4139967ffea641a828b861a0ee012154c2d5c6c49600a4d0bee7a4.webp)

Two things to build 15:41 The dev box runs the PR branch with its dependencies; the flow map links code to user journeys, such as auth to sign-in. Together, they let the agent test flows end-to-end and use vision to spot mobile layout problems.

![White section slide with a short green dash above the heading “5. Cheaper models for some things.”](https://assets.ai.engineer/sites/aiecode2025/sha256/9c8eb3bfbbd311c9843d6f7519f786afa9938034e94ee4bb8b3be2f481566f99.webp)

5\. Cheaper models for some things 16:06 Gupta reserves frontier models for the most critical review tasks and uses smaller models for exploratory work and file reads to reduce the review agent’s running costs.

![Large green “$2–20” above “in tokens per review run,” followed by “And it runs on every push.”](https://assets.ai.engineer/sites/aiecode2025/sha256/1c2501e41e3915632e17e7bdc19ab503e4ba6a30570ec0e1bdf360c434423089.webp)

Token cost per review run 16:36 Each review run costs $2–20 in tokens—and runs on every push. Gupta describes reducing costs by reserving frontier models for critical tasks and using smaller models for exploratory work and file reads.

![PR diff flows to Plan review, then branches to Find context using a small model, Test user flows using a browser agent, and Analyze bugs using a frontier model. All branches converge on Submit review.](https://assets.ai.engineer/sites/aiecode2025/sha256/d1dd9717dd28b35805f2fc0aa76cfa761b347285391178dda54c69a6054b9c3d.webp)

A model for each subtask 16:42 Greptile plans a review from the PR diff, then splits the work three ways. A small model finds context, a browser agent tests user flows, and a frontier model analyzes bugs. The results come together in one review. In practice, Greptile uses 20 subtasks.

![Candidate files flow through a cheap model labeled Filter to Relevant context, then to a frontier model labeled Review + reason.](https://assets.ai.engineer/sites/aiecode2025/sha256/076034c8521306d48505a0aee261eb2fe5185ef7da195ac17516c646f982fe94.webp)

Fewer irrelevant file reads 17:33 Gupta suggests using a cheap model to filter candidate files before the frontier model reviews the code. That could reduce irrelevant file reads and save space in the frontier model’s expensive, limited cache.

![White closing slide with large greptile.com text and Daksh · Greptile attribution above the conference room banner.](https://assets.ai.engineer/sites/aiecode2025/sha256/94fa849cb4f5c75565c679695f2695e1aa98a22d14efd7ba9623a3b90c129298.webp)

Greptile closing slide 18:06 Daksh Gupta closes by offering to help developers build their own code review agent and pointing those who prefer a ready-made option to greptile.com.

Read the talk

## How to Build an AI Code Review Agent

![Codebase context, running code, and task-specific model selection support reviewing and testing a pull request.](https://ai.engineer/api/talk-essay-media/a9572534284a6f1fbea56fbbf74810555495b35732200324944dd617f93f3302)

Codebase context, running code, and task-specific model selection support reviewing and testing a pull request.

Daksh Gupta walks through the gap between a sandbox that posts PR comments and a useful reviewer: targeted bug detection, historical evaluations, different models for writing and reviewing, codebase context, autonomous testing, and selective inference spending.

From a talk by [Daksh Gupta](https://ai.engineer/speakers/daksh-gupta)

At a glance

### Ideas worth remembering

- Define the bug types worth catching and the nitpicks worth suppressing. Low-value comments can waste human attention and cause coding agents to add unnecessary defensive code.
- Evaluate reviewer changes against historical incident PRs, and keep adding new failure modes. Fewer comments or cheaper inference do not establish that the reviewer still catches important bugs.
- When you can identify which model wrote a change, try reviewing it with a different model family. Greptile reports about a 10% higher bug catch rate with this approach. The talk leaves the test population and baseline catch rate unspecified.
- A missing authentication check may be harmless if execution already passed through one. Greptile maps authentication flows across files so the reviewer can tell whether a change creates a bypass.
- A React button can look fine in a diff and be invisible on an iPhone. A running PR branch and a map of user flows let the reviewer test what users actually see.

01 [0:12 ↗](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=12s)

### A webhook gets you comments. Validation takes more.

When engineers—and increasingly their colleagues outside engineering—can generate code quickly, review becomes the bottleneck. Daksh Gupta, co-founder of Greptile, builds agents that review and test pull requests with codebase context. His starting point is practical: some companies have requirements specialized enough to justify building their own reviewer, and the first working version is surprisingly small.

![Five problems with a basic reviewer: missed bugs, missing context, expensive reviews, nitpicky comments, and new findings on every run.](https://ai.engineer/api/talk-essay-media/ff3dc40ff1c5049bac0e3b3a84e15456989a45242f6ff889ed083b2c19fb3c37)

Five problems with a basic reviewer: missed bugs, missing context, expensive reviews, nitpicky comments, and new findings on every run.

Put a coding agent in a sandbox. Connect GitHub or GitLab so that opening a pull request sends its contents to the agent through a webhook. Give the agent a prompt asking for a review, then post its feedback through the review API. **Codex** or **Claude Code** can supply the agent; Gupta recommends a model-independent harness, a choice that becomes important when the reviewer needs to use a different model from the code’s author. In his sketch, the PR receives feedback about five minutes later.

That proves the plumbing works. It also exposes several different failures:

- **Missed bugs:** The agent produces comments without necessarily finding the defects most likely to cause an outage or incident.
- **Missing context:** A change can depend on library behavior, architectural direction, or interactions across thousands of repositories. The PR contents alone do not explain those relationships.
- **High inference costs:** Gupta reports seeing internal implementations spend between $3 and $25 per pull request. Repeated exploration and file reading can quietly accumulate substantial token bills.
- **Nitpicky comments:** Technically correct but overly pedantic findings consume attention that should go to consequential problems.
- **An unstable stream of findings:** Running the reviewer again on the same PR can reveal another batch of issues, making the review feel as though it will never finish.

Nitpicks have a second cost beyond annoying humans. Review comments often become instructions for another coding agent, which attempts to resolve all of them without deciding whether each requested change is worthwhile. A pedantic suggestion can therefore turn into another layer of defensive code. The causal chain matters: noisy review does not merely hide useful feedback; it can actively steer implementation toward unnecessary complexity.

[0:12](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=12s) [0:42](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=42s)

02 [6:04 ↗](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=364s)

### Tell the reviewer which bugs matter—and what to leave alone

The cheapest improvement is to replace the generic review prompt with a more selective one. A request such as “Review this PR” and return comments in GitHub’s API format specifies the output shape, but says little about what deserves a comment. Gupta separates that missing guidance into two parallel instructions:

![Target specific bug types and skip nitpicks.](https://ai.engineer/api/talk-essay-media/ea8dc8a777de3eba973b4ed4e2b9d73ce95a5575274ff4fcd57c66c6296a3442)

Target specific bug types and skip nitpicks.

- **Search for specific failure types.** Examine previous outages and incidents, identify the kinds of mistakes the company repeatedly makes, and build a catalog. Ask the reviewer to look for those bug types rather than conducting an unrestricted search for anything questionable.
- **Define and exclude nitpicks.** Explain which technically defensible objections are not useful review findings. Gupta’s examples include demanding three levels of defensive checks or objecting to slightly untidy error handling without establishing a consequential failure.

The difficulty is knowing whether a quieter prompt is better. A small wording change can produce a large change in comment volume. Fewer comments might mean the agent stopped being pedantic, or it might mean the agent stopped catching real bugs. A reviewer can demonstrate the presence of a defect; a clean review cannot establish the absence of defects. Because catastrophic failures are rare, an apparently successful prompt change can remain in production for a long time before a serious miss becomes visible.

[6:04](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=364s) [6:34](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=394s)

03 [7:34 ↗](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=454s)

### Replay the pull requests that caused incidents

Historical incident PRs give prompt tuning a more useful test than comment counts. Start with the company’s incident records, collect the pull requests responsible for those failures, and run each candidate version of the reviewer against them. The question becomes concrete: how often does this version catch the bugs already known to have caused trouble? That comparison lets a team reduce noise while checking whether it has also lost detection ability.

![Historical pull requests with known bugs form a repeatable dataset for comparing review results and tuning prompts.](https://ai.engineer/api/talk-essay-media/b09a88636f474147a7f86284ac57055c115071b235d9b9654098e44b44460301)

Historical pull requests with known bugs form a repeatable dataset for comparing review results and tuning prompts.

The dataset needs to keep changing. Gupta estimates that about 80–90% of bugs repeat prior mistakes, which makes historical cases valuable, but coding agents also develop new failure modes. An evaluation set that covers yesterday’s mistakes can miss tomorrow’s. Broad coverage is difficult for an individual company because rare bug types require a very large number of PRs to encounter.

This is one of the advantages Gupta attributes to Greptile’s cross-company corpus: it can test changes against a much wider range of pull requests than most internal tools can. Internal incident data still gets a company meaningfully far, particularly on its own recurring problems. The limitation is coverage, not the usefulness of replaying known failures.

[7:34](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=454s) [8:04](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=484s)

04 [9:04 ↗](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=544s)

### Use a different model to review the code

Model independence now earns its place in the architecture. Gupta’s research found different error patterns in **Claude** and **GPT** models, including a greater tendency toward authentication bypasses in the GPT models he studied. His proposed explanation is that a model can carry similar blind spots into generation and review: the reasoning that failed to notice a problem while writing code may fail again while checking it.

![The slide reports an approximately 10% higher bug catch rate in Greptile’s research; experimental details are not shown.](https://ai.engineer/api/talk-essay-media/ad72f3f6d42f10670e8260d7f5ea73aa663d42efee0b73855591a69a5625b454)

The slide reports an approximately 10% higher bug catch rate in Greptile’s research; experimental details are not shown.

The correction is model inversion. If Claude Code wrote the change, route the review to a GPT model; use the opposite direction for GPT-written code. Gupta reports a 10% higher bug catch rate when flipping models. The talk does not specify the experimental conditions or whether that means a relative increase or percentage-point gain, so the result supports trying and evaluating cross-model review—not calculating a corresponding reduction in production incidents.

The routing problem is identifying what wrote the PR. Gupta describes fingerprints such as a `codex/` branch-name prefix or a Claude co-author attribution in PR or commit metadata. He estimates these clues cover about 80% of cases. Manually named branches and other exceptions make the rest harder. An internal catalog of coding-agent usage or telemetry from development machines can supply additional evidence, but the model’s identity is not always recoverable from the code submission alone.

[9:04](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=544s) [9:34](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=574s)

05 [11:04 ↗](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=664s)

### Authentication bugs require a map of the codebase

A reviewer can use a different model and still misunderstand the system it is reviewing. Greptile began as a codebase-context company, working on retrieval over large repositories. Gupta rejects the idea that `grep` alone solves that problem: imprecise search encourages the agent to read large quantities of files, then load their contents into model context. The expensive pattern is repeated search, file read, and cache write.

![Changed code reaches a service and an authentication check across repository boundaries.](https://ai.engineer/api/talk-essay-media/b44f5c8f3fa5c0ed4dff9990a55f1e993a4f095353b21a7066d548e5f531cb5b)

Changed code reaches a service and an authentication check across repository boundaries.

Greptile instead builds an internal knowledge base that catalogs the system’s parts. An authentication entry, for example, describes how authentication works, the flows involved, and the files that implement them. The entry helps the reviewer find the relevant code without reconstructing the entire subsystem through broad searches on every PR.

Authentication bypasses make the need for this context concrete. To decide whether a missing check is a bug, the reviewer needs to know whether execution has already entered an authenticated environment at that point in the codebase. A local code fragment does not necessarily answer that question. The flow and its surrounding files supply the relationship needed to distinguish a real bypass from a check that belongs elsewhere.

[1:12](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=72s) [11:04](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=664s)

06 [12:34 ↗](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=754s)

### A living wiki connects implementation, behavior, and intent

Code can run correctly and still implement the wrong thing. Gupta uses the image of Slack becoming an IDE: someone sends a sentence or two asking an agent to fix something, but those sentences leave much of the intended behavior unstated. The agent may misinterpret the request or make an arbitrary choice where a human colleague would draw on shared knowledge.

![Codebase crawls and telemetry from reverts and incidents feed a living wiki used by the sandboxed review agent.](https://ai.engineer/api/talk-essay-media/328abd8cc6adb46bec8fc50e7a1c1ef8823e5c98c6144cfe12aec64d1b1e2c68)

Codebase crawls and telemetry from reverts and incidents feed a living wiki used by the sandboxed review agent.

Tickets and documentation supply some of that missing knowledge. Jira or Linear can carry the work’s intent; Confluence or Notion can explain the product and its conventions; the codebase index explains the implementation. Engineers often underestimate how much accumulated organizational knowledge helps them fill gaps in a short request. Giving the agent access to these sources makes more of that background available during review.

How do those sources help both review quality and search cost? Greptile places a living wiki between the context sources and the agent. The wiki combines knowledge of the codebase, application behavior from production telemetry and logs, and roadmap information from documentation and tickets. It supplies background for reasoning about a change and helps direct code searches toward relevant files.

The two outputs matter separately. Organizational context helps the reviewer assess whether the change fulfills its intended purpose. More precise retrieval reduces the amount of code it needs to read to make that assessment. Gupta describes the goal emphatically as never reading an unnecessary file; the supported mechanism is the wiki’s guidance about where to look, rather than a demonstrated guarantee of perfect retrieval.

### One context layer, two uses

<svg width="690" height="714" aria-hidden="true"><defs><marker id="_R_1nmdl9lb6_" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M 0 0 L 8 4 L 0 8 z" fill="currentColor"></path></marker></defs><g><path d="M 575 129 L 575 186 L 450 241.70652173913044" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nmdl9lb6_)"></path><text x="575" y="174" text-anchor="middle"><tspan x="575" dy="0">Supplies</tspan> <tspan x="575" dy="16">implementation</tspan> <tspan x="575" dy="16">knowledge</tspan></text></g> <g><path d="M 345 129 L 345 186 L 345 233" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nmdl9lb6_)"></path><text x="345" y="182" text-anchor="middle"><tspan x="345" dy="0">Supplies observed</tspan> <tspan x="345" dy="16">application behavior</tspan></text></g> <g><path d="M 115 139 L 115 186 L 240 241.70652173913044" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nmdl9lb6_)"></path><text x="115" y="182" text-anchor="middle"><tspan x="115" dy="0">Supplies product and</tspan> <tspan x="115" dy="16">roadmap context</tspan></text></g> <g><path d="M 405.8735549132948 344 L 439.875 375 L 439.875 461.5 L 439.875 556 L 400.7202380952381 595" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nmdl9lb6_)"></path><text x="439.875" y="457.5" text-anchor="middle"><tspan x="439.875" dy="0">Supplies background</tspan> <tspan x="439.875" dy="16">context</tspan></text></g> <g><path d="M 284.1264450867052 344 L 250.125 375 L 250.125 406" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nmdl9lb6_)"></path><text x="250.125" y="379" text-anchor="middle"><tspan x="250.125" dy="0">Guides file selection</tspan></text></g> <g><path d="M 250.125 517 L 250.125 556 L 289.2797619047619 595" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nmdl9lb6_)"></path><text x="250.125" y="552" text-anchor="middle"><tspan x="250.125" dy="0">Supplies relevant file</tspan> <tspan x="250.125" dy="16">contents</tspan></text></g></svg>

**Codebase knowledge** sources — Subsystems, implementation flows, and the files involved.

**Production behavior** sources — Application knowledge from telemetry and logs.

**Documentation and tickets** sources — Product and roadmap information beyond the PR.

**Living wiki** context — Combines knowledge of the company, application, and codebase.

**Targeted code search** uses — Uses background knowledge to choose which files to read.

**Review agent** uses — Reasons with organizational context and retrieved code.

Independent source families feed the living wiki. Its information helps the reviewer understand the change and guides the retrieval of relevant code; the arrows show information flow, not a sequence of execution stages.

Read the diagram as text
- **Codebase knowledge.** sources — Subsystems, implementation flows, and the files involved.
- **Production behavior.** sources — Application knowledge from telemetry and logs.
- **Documentation and tickets.** sources — Product and roadmap information beyond the PR.
- **Living wiki.** context — Combines knowledge of the company, application, and codebase.
- **Targeted code search.** uses — Uses background knowledge to choose which files to read.
- **Review agent.** uses — Reasons with organizational context and retrieved code.
- Codebase knowledge → Living wiki: Supplies implementation knowledge.
- Production behavior → Living wiki: Supplies observed application behavior.
- Documentation and tickets → Living wiki: Supplies product and roadmap context.
- Living wiki → Review agent: Supplies background context.
- Living wiki → Targeted code search: Guides file selection.
- Targeted code search → Review agent: Supplies relevant file contents.

[12:34](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=754s) [13:04](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=784s)

07 [14:26 ↗](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=866s)

### Render the change and test the user flow

Reading React changes can leave the reviewer satisfied while the rendered interface is unusable on a phone. Gupta’s example is a button that technically appears in the application but is hidden on an iPhone or falls outside the initial visible area. Static review examines the implementation; running the application exposes the result the user actually encounters.

Greptile runs the customer’s stack in dependency-rich, configurable virtual machines and uses a computer-use agent to test it end to end. Two prerequisites make that possible:

- **Documented application flows:** The agent needs a map of behaviors to exercise, such as authentication and sign-up.
- **A reproducible development environment:** A sufficiently simple build script must start the stack with its required dependencies. Gupta describes helping customers prepare this environment as one of the trickier implementation tasks.

How do the environment and flow map fit together? The setup Gupta describes has a dev box running the PR branch with its dependencies, plus a flow map that tells the agent what paths to test. The running app supplies something the agent can operate; the map supplies the behaviors it should exercise. Vision models can then assess the rendered result, including the phone-layout problem that reading the changed files did not reveal.

![Two prerequisites for runtime testing: a PR branch with its dependencies and running app, and a map from code to user flows.](https://ai.engineer/api/talk-essay-media/26f738361bbb4f468d92780b708a396c9137a64abd779517d5ce76670884ef9a)

Two prerequisites for runtime testing: a PR branch with its dependencies and running app, and a map from code to user flows.

The useful change is from a judgment about source code to an observation about behavior: a button can exist in the implementation yet remain inaccessible in the rendered interface. Gupta is optimistic enough to call end-to-end QA nearly solved by improved computer use, but that is his assessment, not a coverage result established here. Even in this approach, documented flows and a working environment remain necessary inputs.

[14:26](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=866s) [15:43](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=943s)

08 [16:14 ↗](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=974s)

### Spend frontier inference on the decisions that need it

A context-aware agent that also runs the application can still be expensive. After describing autonomous testing, Gupta again puts a review in the range of several dollars to roughly $20. The next optimization is to stop assigning every subtask to a frontier model. He reports that frontier models account for about 20% of Greptile’s mix at the time of the talk, reserved for the most critical work, while smaller models handle much of the exploratory activity and file reading.

Where can a cheaper model take over without replacing the most consequential reasoning? Gupta’s illustrative split separates the jobs:

- **Finding context:** A small model locates useful information.
- **Testing user flows:** A lightweight computer-use model operates the application.
- **Analyzing and submitting the review:** A frontier model handles bug analysis, the review process, and submission.

The distinction is task-specific: finding a file and deciding whether a change contains a serious bug do not automatically need the same model or inference budget.

![Small-model context retrieval, browser-agent user-flow tests, and frontier-model bug analysis sit between planning and submitting a review.](https://ai.engineer/api/talk-essay-media/993f2623c8d192312235eb56cad49994cc69f30a68a0770b13883681d28336c2)

Small-model context retrieval, browser-agent user-flow tests, and frontier-model bug analysis sit between planning and submitting a review.

Greptile’s actual implementation divides the work into 20 subtasks, each with a specific set of models, and a small research team continually revisits those assignments. An internal implementation need not begin with that degree of specialization. Gupta suggests getting much of the benefit by replacing simple tasks with simple models first.

This brings the historical PR dataset back into the design. A smaller model can make a subtask faster and cheaper while quietly reducing the final reviewer’s ability to catch bugs. Without known failure cases to replay, the cost improvement is immediately visible and the quality regression may remain hidden until an outage. Model routing therefore needs evaluation of the resulting review quality, not just a lower token bill.

The final optimization targets what enters the frontier model’s context at all. A cheap model can inspect candidate context pieces and choose which ones to include. Gupta also proposes using a decision model to rerank those pieces before loading them into the frontier model’s cache. This is a proposed allocation mechanism: spend inexpensive inference selecting information so that the more expensive model reads less irrelevant material. In his framing, frontier-model cache is one of the system’s most expensive and scarce resources.

That leaves a concrete build-or-buy decision. A company with unusually specialized needs can build around its own incident history, application flows, and organizational context, but it also takes on environment setup, dataset maintenance, and model-selection work. Gupta closes by offering help to teams that choose to build. The small webhook prototype remains a useful beginning; the ongoing work is making its findings worth acting on at a cost the company can sustain.

[15:43](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=943s) [16:14](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=974s)

### Resources

#### Related talks

- [The Death of the Code Review: What the Data Actually Says — Laurie Voss, Arize AI](https://ai.engineer/talks/_mi3alkqy4s-death-code-review-what-data-actually-says)
	Extends the review-bottleneck discussion with false-positive filtering, multiple review passes, organizational quality standards, and evaluation of the reviewers themselves.
- [Why AI Didn't Actually Make You Ship Faster — Gabriel Spencer-Harper, Meticulous](https://ai.engineer/talks/HLTa7Vcs4X0-why-ai-didnt-actually-make-you-ship)
	Provides a complementary approach to runtime verification: replaying browser workflows and comparing visual changes, with explicit mechanisms for repeatability and test selection.
- [Evals for High-Stakes AI Agents — Doneyli De Jesus & Annabell Schäfer, Langfuse](https://ai.engineer/talks/obfPzbapMIM-evals-high-stakes-ai-agents-doneyli-de)
	Develops the evaluation work behind safe prompt and model changes, including representative datasets, expert labels, experiments, and quality gates.

[Transcript download](https://ai.engineer/api/data/transcript?slug=youtube-d5eae3de16d561028549&format=json)

Full transcript

Loading transcript…

---

## 官方機器逐字稿

[0:12](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=12s) Um, all right. My name is Daksh. I am one of the co-founders of a company called Greptile, and we build agents that review and test pull requests with the full context of the codebase. And by reviewing and testing these pull requests, we reveal bugs, logical errors, code quality concerns, primarily from AI-generated code. Now, to give you a sense of scale, many thousands of companies use Greptile every day. About one percent of all pull requests on GitHub go through us. And a variety of many different types of codebases, whether it's the CUDA codebase at NVIDIA or the wallet codebase at Coinbase, and many, many others. And every now and then, we meet a company where we are actually not the right code review or code testing product for them. Their needs are so specialized and so esoteric that it's actually more beneficial for them to build their own. And when that happens, we tend to help them for free. There's two reasons for this. One, we have a lot of specialized knowledge about how to do this really, really well. And second, we get to learn a lot about how we can serve

[1:12](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=72s) customers like those in the future. And in this presentation, I wanna tell you what we tell them, which is how to build a really great AI code review agent yourself. Now, there's kind of three things that people like about Greptile, and I'm gonna talk through how to implement those yourself. The first one is codebase context. When customers use Greptile on their pull requests, they find that it really understands their codebase. As a matter of fact, before we were a code validation company, we were a codebase context company. We were teaching language models from 2023 how to understand very large codebases. And as a result of that, we got very good at indexing code. Uh, the second thing that people like about Greptile is that it runs your code, in the sense it spins up your stack in a fully loaded dependency-rich sandbox, and it clicks around and tests things using computer use or through pressure testing API endpoints, and so on. And the third thing is we're actually very efficient allocators of inference. We pick the right model, the right quantity of inference budget for each subtask in the review and validation process. And as a result of that, we're able to get a lot more performance per

[2:11](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=131s) dollar than an internal tool could or any competitor could. So there's kind of two reasons that you would want this presentation. Uh, the first one is you want to build your own review agent. And the second reason, which is a bit more subtle, is if you're trying to pick a review or a testing agent for your company, and you want to understand what makes a good one and what makes a great one. All right. So let's dive right in. Now, blank slate. You are part of the platform team of your company, or you're just the, uh, local, uh, AI psychotic member of your team, and you want to build the review validator of your company. Um, company's writing lots of code. People are vibe coding. Uh, you have, of course, engineers vibe coding, some of them a little too close to the sun. Uh, you have marketing people writing code. And, uh, the new problem is the review bottleneck, the validation bottleneck. And so that's what you want to address. The first thing that you should do is you should get yourself a sandbox. There's many, many companies here that will sell you a sandbox. Uh, you can also just use Firecracker or something

[3:11](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=191s) like that. And you'll want to put an agent in that sandbox. Uh, the agent can be Codex or Claude Code. Personally, I recommend going model independent for reasons that I will get into. So you can use something like OpenCode or Pi as your harness. Those are both open source. And, uh, you will need to then connect your GitHub or your GitLab, have a PR webhook send it the contents of a pull request to when a pull request is opened. The agent can have some type of prompt that just says, "Hey, review this and send back some feedback." And then you can wire that back using GitHub's review APIs. Very simple. In fact, many people think that's actually all it takes to build a review agent. There's a few things that are gonna go wrong when you start using this. But what will happen is you will, in fact, have a pull request go live. The contents will go to an agent, and about five minutes later, you will get some feedback on your pull request. But here's what's going to go wrong in the time that it takes you to build this. The first one is you're gonna miss a lot of bugs. So it turns out that actually bugs are intractably large. They're... In fact, I saw a, a tweet not very long ago that, uh, said that bugs are fractally infinite, so you will never run out of, of

[4:11](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=251s) bugs in a particular piece of code. That's the first thing that's gonna go wrong, is you're gonna miss bugs. Of course, that's the one thing that your system needs to do, is to prevent at least very catastrophic outages and incidents. Second thing that's gonna happen is it's gonna miss context, and it's, it's going to misunderstand parts of how your codebase works. It maybe won't understand where you're going with your codebase. It won't understand how a specific part of it works. It maybe will not understand how one of your libraries works. It's possible you're one of those companies that never recovered from the microservices apocal- apocalypse of the 2010s, and so you just have thousands and thousands of repos, and you have to have context of all of them to be able to operate. So that's the second thing that's gonna go wrong. The third thing is it'll be very expensive. I think people are very surprised by this. So generally, from people we've seen try to do this, they'll find that they're spending between $3 and up to $25 per pull request on reviewing it using coding agents. And these tokens can add up really, really fast. Very quietly, they got very expensive.

[5:04](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=304s) The fourth problem they'll find is nitpicky comments. Now, this matters more than you might think. Nitpicky comments are comments that are technically correct but overly pedantic. There's two things that go wrong when you have nitpicky comments. If you are a... As a human reading those comments, they're very annoying. They're like a boy that cries wolf. You'll just see lots and lots of comments, and it'll be kind of annoying for you to just read through them and figure out which ones are just minor stylistic complaints and which ones are actually catastrophic problems. The second thing that will go wrong is they will wreck your codebase. Because typically, the way the review agents work is they'll leave comments on GitHub, and your coding agent picks them up and resolves them. And coding agents are not discerning. They're going to look at review comments just to address all of them. And you'll end up with extremely painfully defensive code, as we found the coding agents are particularly astute at writing. The next thing that'll go wrong is that every time you run a review agent on the same pull request, you will somehow find new bugs, in the sense that it will keep catching new things in the pull request very annoyingly, and you will... And like I said, bugs will appear to be fractally infinite. So the first thing that you

[6:04](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=364s) wanna do, the lowest hanging fruit, is you wanna optimize the prompt. You start it with a very simple prompt, something like, "Review this PR and then output the comments in GitHub's API schema format." Generally, there's two themes within the bugs. Look for specific bug types, and second, skip the nitpicks. And that's what you want to orient your prompt around. You'll want to ask for specific bug types, and you can kind of do some internal data science on existing outages and incidents that have happened in your codebase, and figure out what types of bugs you have the highest propensity to produce. Create a catalog of them, and then have your prompt look for those specific bug types. The second is you'll need to expressly tell it what a nitpick is and not to look for them. And nitpicks can be anything from asking why there isn't three levels of defense on this particular thing or why error handling is done in this slightly shoddy way. Now, the thing that you'll run into when you change these prompts is when you change a small thing in the prompt, it'll have a weirdly big impact on the number of comments that your agent is writing on your pull request. This is quite scary because it means you don't really know if it's missing a bug or

[7:04](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=424s) not. You don't know the counterfactual. The validation agents or really any reviewer or tester can, can tell you about the presence of bugs, but it unfortunately can't tell you about the absence of bugs. That's, that's sort of a, a limitation of the format. And what makes this particularly difficult are bugs are extraordinarily rare and getting rarer by the day. In fact, according to our data science, only about one out of every thousand pull requests has a generally catastrophic bug in it, or I mean one out of every thousand lines of code has a catastrophic bug in it. And so because these bugs are very rare, you might release a version of your agent that you think is very good, but it secretly misses a catastrophic bug in a pull request. You wouldn't know for a long time because you don't produce those bugs very often. And so that brings us to the second improvement. You will want a dataset of historical PRs. This is relatively easy if you're one of those companies that very nicely catalogs every time something goes wrong in your codebase. If you have that, then you'll have a list of pull requests that have caused outages and incidents in the past. You'll wanna catalog them and then essentially have any version of your review agent run through those and see with what

[8:04](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=484s) frequency it can catch those bugs. Now, this will allow you to tune the prompt a little bit more confidently. But at the same time, the interesting thing about bugs is, in a changing world, the topology and ontology of bugs changes over time. And so you'll need to have a real-time updating dataset. And this is tricky because unless you have millions and millions of pull requests, it's actually hard to have reasonably high coverage of bug types. It's true that about 80 or 90% of your bugs will be just repeats of prior mistakes, but increasingly, as coding agents get good, they're going to start making novel mistakes. They'll fail in new ways that we have not anticipated before. And so this is where you will start to hit limitations. Now, quick side note, this is kind of what we did at Greptile, except we actually have a lot of code from a lot of different companies, and we can test across a very, very large corpus of pull requests and therefore improve our agent very confidently. It's one of the reasons why we're able to eke out little bits of performance on the margins in ways that internal review agents can't. But you can get decently far, especially for your particular company, to do this with your internal data. The next thing you'll wanna do is model inversion.

[9:04](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=544s) So for... In case anyone was at, uh, my talk earlier this year in San Francisco at AI Engineer, I talked a lot about the ways in which coding agents fail. And I discovered an interesting pattern through that research, which is that the types of bugs produced by Claude models or Codex models are actually quite different from each other. And they're different in a number of ways. As an example, Claude models are something like three times more likely to produce one-off errors than GPT models. GPT models, on the other hand, are significantly more likely to produce auth bypasses than Claude models. And these are all just artifacts of the post-training, as far as I understand. Now, to prevent this, you'll find that if you're using the same model to review the code written by the same model, um, you'll actually have relatively fewer bugs caught because they fail in the same ways during review that they do during code generation. And so you'll want to invert the model. If you've used Claude Code to write the code, you'll want to use a GPT model to review it, and so on. Now, doing this is somewhat straightforward for the 80th percentile and quite tricky for the last 20. So

[10:04](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=604s) if you're using coding agents, you'll notice they leave some type of fingerprint to tell you what coding agent was used for a particular pull request. For instance, Codex will name branches in a codex/branch name format, or Claude is going to write a "Co-authored by Claude" in the PR description and commit message. And about 80% of the time, this will be true. In the final 20, when you happen to manually create a branch name or there was some other reason that a different coding agent was perhaps used, it's significantly harder to figure out which model was used during generation. And you have to develop some type of heuristic to figure out what are the signatures of models being used. Often, you might have an internal catalog where people report what coding agents they're using these days or have some type of telemetry that's coming out of your dev machines and, and your engineers' computers. We found that there's a 10% higher catch rate if you flip models. And this might sound very small, but you have to know that 10% is, in terms of incidents and outages, is actually quite a lot. That means that there's a 10% higher chance that something will go wrong if you're not using model inversion, which can be quite catastrophic. And so we highly recommend that you use some type of model inversion in your process.

[11:04](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=664s) The third improvement that you can make is codebase context. Now, this is something that I care a lot about. Before we were doing code validation, we were doing codebase context. Uh, we were trying to figure out better ways to do RAG over very large codebases. And even today, people consider grep to have effectively solved all of codebase context. I actually think that's not true for a number of reasons. One, grep is extremely imprecise. And second, it's very expensive. To give you some sense of scale, single-digit percentage points of GDP growth last year were inference. A very large percentage of inference was coding agents. And if you actually look at a coding agent trace, the vast majority of tokens used by coding agents are all the same: grep, file read, cache write for the file contents. That means a non-trivial percent of GDP growth is grep, file read, cache write. That's very bad. And this is because grep is very imprecise. It's reading files in very large quantities. And I don't know, there's perhaps some adverse incentives for companies paid by the token to figure out ways to burn more tokens. But even so, you'll find that you'll need to use slightly more surgical methods of figuring out where you should be reading. And the way we do this is we produce an

[12:04](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=724s) internal knowledge base where we essentially check across the entire codebase all the different parts, catalog them, and then index saying, "Okay, well, this is authentication. Here's how it works. Here are the flows. Here's a diagram of the flows. Here's every file that's involved." One example of where codebase context matters is, for instance, when you're trying to catch an auth bypass It's actually very difficult to figure out if an auth bypass has occurred because you need to have a pretty concrete understanding of whether you're in an authenticated environment when you're in that part of the codebase or not. And that's very tricky. And so you'll find that you will need some type of, uh, of sort of codebase context to be able to do this. Now, I've been very centered around the concept of bugs, but code can be very, very bad even if it's not buggy. For one, it can be terrible quality, but second, it can just not fulfill the expressed intent of the author. Recently, I saw a post that said that people were increasingly using Slack as their IDE. Now, I think that's a little funny, but at the same time, there's not that much ex- expressed intent in a Slack message. You're only saying maybe a sentence or two, if even, asking an agent to go and fix something, which means the,

[13:04](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=784s) there's a lot of ambiguity in your instruction. As a result of this, you might find that the coding agent has either misinterpreted your instructions or just it was too ambiguous and it didn't know exactly what to do. And so your correct code can actually still be quite wrong. Now, one of the ways in which we fight this is by giving agents increasingly more context. And we find that the two types of contexts that matter most are docs and tickets and, of course, the codebase from your codebase indexer or knowledge base. You can get remarkably far if you give it access to your Jira and Linear and then your Confluence or Notion or whatever it is that you store your docs. You'll find that there's a lot of tribal knowledge that is subconsciously helping you produce better code. And when you have agents do the same thing, it feels like they just don't know what's happening, um, because you over-- you underestimate how much depth of knowledge you yourself have.

[13:51](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=831s) Now, the way that Greptile approaches this problem is we actually disintermediate all of these context sources with a living wiki. This wiki is essentially a sort of world model of how your company works. It's everything that it knows about your codebase, everything it knows about your application through production telemetry, through logs, everything it knows about your roadmap from your documentation and your Linear tickets and so on and so forth. And it uses this wiki to supply context, both making the agent more context-aware and making its code searches significantly more precise because it will never read a file that it didn't need to read.

[14:26](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=866s) The last thing that you should do... All right, this might be four out of five. The next thing that you should do is autonomous testing. One of the things that we think about a lot is that, for instance, for UI changes, you might be able to read through a bunch of change files for React code and conclude that there's nothing wrong with the code. But in fact, when you render it, it might be, for instance, hidden on an iPhone. Now, this is one of the more technically difficult problems to solve. The way that we approach this at Greptile is we essentially build these dependency-rich sandboxes, which are completely configurable virtual machines. And we have customers, we work with them to essentially spin up their stack in these sandboxes, and then Greptile's agent uses computer use to test them end-to-end. If you haven't been paying attention, computer use has gotten very good, and it's, like, far better in these new generation of GPT models and Opus models than it was in the previous. For the first time, I think end-to-end QA is n-nearly solved. The thing that you need to do, though, is you've to document all the flows through your application. And second, you need to be able to have a sufficiently simple build

[15:25](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=925s) script so that the agent can spin up your stack in your environments. We have a team of forward-deployed engineers that help companies do this. We found that it's one of the trickier parts, unless, of course, you have very good dev boxes already, in which case, congratulations on working at Stripe. So... Oh, I-- this is the diagram I meant to show you. But yes, you will need a dev box. You will need PR branch and dependencies where you're running the app, and you'll need some type of flow map that says, "This is the auth code, and then this is the sign-up flow," and so on. And using this, your agent can now test your code end-to-end and use vision models to say, "Oh, like, this button technically appears, but it actually is hidden on iPhones," or, "It's not in the first fold on, uh, the iPhone Duo," et cetera. Now, if you do all of this, you'll find that the costs are still quite high. It can cost you anywhere from three bucks to fifteen to twenty to do a single pull request review. And the thing you'll want to solve for now is to use cheaper models for some things. Now, to me, frontier models are still, generally speaking, more capable than open source models. This has been true for some time, even though the rubber band is tightening. So our share today is about twenty percent frontier models for the most critical tasks, and then the long tail of tokens, which is exploratory, file reads, and so on, we use a variety of smaller models. And so if you do this, you can actually reduce the cost of running your review agent quite drastically. So this is sort of

[16:44](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=1004s) a illustrative example of what we do, which is we'll use a small model for finding context. We'll use a very lightweight computer use model for testing user flows, and then we use a frontier model for things like analyzing bugs, applying the review process, and for submission. In practice, we have actually 20 different subtasks, and each of them has a very specific set of models that we use for each of them. And we have a small research team that is constantly iterating exactly what models to use for what task. You can probably get seventy to eighty percent of the way there using something of this kind, where you just swap out very simple tasks with very simple models. Now, this is another example of it really helps to have a very large dataset. If you don't have a good dataset, you might be able to ha- trigger happily replace a lot of different sub-agents with smaller, faster models, and you won't know that it's, this agent is actually now quite a bit worse at catching bugs, and you'll only find out when it misses something that then causes an outage or incident.

[17:34](https://www.youtube.com/watch?v=4UtrRVtUN_g&t=1054s) And you'll also find that you can kind of combat this problem of overactive file reads using a cheap model that essentially looks through all of your context pieces and figures out which ones actually should be included. In theory, you should be able to use a decision model for this, something like Jev or the Decisions API, to do effective re-ranking on all of the different things and deciding what should be and shouldn't be loaded into frontier model cache, which is, in some ways, your most expensive and most scarce resource. If you do all of these things, you might be able to actually get quite far in building your own review agent. And if you do, please let me know. My email is daksh@greptile.com. I'd love to help you. And, uh, if you choose not to build it, then you can also just use our product, um, which is free in comparison. But, uh, thank you so much.
