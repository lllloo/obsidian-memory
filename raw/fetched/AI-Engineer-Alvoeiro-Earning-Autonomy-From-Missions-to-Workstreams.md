---
title: "Earning Autonomy: From Missions to Workstreams — Luke Alvoeiro, Factory"
description: Factory 分享如何讓 agent 接手持續進件，按規格、PR 與合併分段放權，追蹤上線後的修補
created: 2026-12-17
updated: 2026-12-17
source: https://ai.engineer/talks/PEkRWqhBbl4-earning-autonomy-from-missions-workstreams
published: 2026-12-12
tags:
  - coding-agent
  - automation
---

> [影片](https://www.youtube.com/watch?v=PEkRWqhBbl4)，上架日以台灣時間計。AI Engineer 官方閱讀頁由 defuddle 轉存，導言與第 06 節從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-3a60d000cd103dc7ef0f&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Factory’s coding agents could already work for days on an approved plan. Luke Alvoeiro explains what it took to let them pick up recurring work, share what they learned and earn permission to merge their own changes.

![](https://i.ytimg.com/vi/PEkRWqhBbl4/hqdefault.jpg)

## Slide chapters

21 slide and demo groups · Timestamps are approximate.

![A circular diagram connects signals, changes, validation, shipping and learning. Changes are highlighted in orange. Droids run the loop around the clock while humans govern outcomes.](https://assets.ai.engineer/sites/aiecode2025/sha256/fa484600a3272c62e28cf93be31856a587dc2d84e35874aa8dfad9ee1ed32860.webp)

Factory’s continuous software delivery loop under human oversight 0:58 Droids turn signals such as a Sentry alert or a Slack idea into changes, validate and ship them, then learn from production. The loop runs around the clock, with humans governing the outcomes.

![Five numbered cards explain how transparency reveals agent actions, modularity fits existing workflows, governance gives accountable teams control, efficiency enables scaling, and frontier models improve the platform.](https://assets.ai.engineer/sites/aiecode2025/sha256/3b10663cf85cc3475d8128fc00ab6ab4ed9ac92750a3f9eaf180f77b0ce734b1.webp)

The five foundations of Factory’s software engineering platform 1:26 Teams can see what agents did and why, fit the platform to existing workflows and decide how to assemble it. Factory also designed the platform to scale efficiently and improve as the underlying models do.

![A white line says Factory does not sell the finished factory. An orange line emphasizes that it sells the building blocks and tools to compose them.](https://assets.ai.engineer/sites/aiecode2025/sha256/01cb02e23b0978bf50ab1ea622300feeb04fc4d9306b8ca7ea7a174b0069198f.webp)

Factory’s building blocks and tools for composing a software factory 1:39 Factory sells components and tools so each company can assemble its own software factory. Alvoeiro says people set priorities and decide how much autonomy Droids earn as they demonstrate the quality of their work.

![Four boxes connected by arrows show the Missions workflow. Describe a goal, debate scope, approve the plan, then build for days or weeks. The final step is outlined in orange. A caption explains that clear, verifiable goals could lead to completed work.](https://assets.ai.engineer/sites/aiecode2025/sha256/9707bd44f684db10471ce7e5bb9a95b9fb684029b4516aae8a38f49d5907a31f.webp)

Factory Missions workflow from goal definition to days or weeks of work 2:16 You described a goal, debated scope with the orchestrator and approved the plan. Missions then handled implementation for days or weeks. With a clear, verifiable goal, you could come back to completed work.

![Four connected steps lead from describing a goal through debating scope and approving a plan to building for days or weeks. Missions rarely requested further input.](https://assets.ai.engineer/sites/aiecode2025/sha256/70c65e425226c4d40fbb8c63a967138f0619388f00ebe487e1c974497abc7757.webp)

Why Factory Missions assumed everything could be planned up front 2:59 Once you approved the plan, Missions could build for days or weeks and ask for input only in extreme cases. That put the planning burden up front, which suited migrations and large coding projects but few other kinds of work.

![The approved plan contains 60 features. The after-review bar extends to 200+ features, with an orange segment marking work beyond the approved scope.](https://assets.ai.engineer/sites/aiecode2025/sha256/5b69215918eedc858bf61aeab73beed00d3a47b71ac04d8a3cb0e01bde7bcd08.webp)

Review expanded mission scope from 60 to over 200 features 3:15 Adding adversarial review at every milestone grew one mission from 60 approved features to over 200. The orange portion of the bar shows work nobody approved, which drove up token costs and stretched the timeline.

![An orange circle labeled “you” sits across a dotted divider from three dimmer circles labeled “team.” The caption explains that teammates could not build on what the mission learned.](https://assets.ai.engineer/sites/aiecode2025/sha256/e9eadbabe24d7ed9159335c82a67efdcb901b9ad7030e244b5132fd0109682e0.webp)

Mission context stayed with one person 3:46 A dotted line separates the person running a mission from three teammates. Keeping context with one person worked for a single project, but the rest of the team couldn't build on what the mission had learned.

![Two columns map threads to agents, cores to compute, processes to workstreams, schedulers to orchestrators, shared memory to shared context, and barriers to validation.](https://assets.ai.engineer/sites/aiecode2025/sha256/8f81a645a19d51a80661585a741bcb5629b7a45343a1abf5a5b11bfa40aec903.webp)

How operating system concepts map to agents and software workstreams 4:00 Running dozens or hundreds of agents raises familiar operating system problems. Alvoeiro compares agents to threads and workstreams to processes. An orchestrator schedules work, shared context carries state, and validation acts as a barrier for parallel work.

![Three boxes show an extra inference request, a bloated tool result and a cache miss per turn, multiplied by thousands of turns in a run lasting days.](https://assets.ai.engineer/sites/aiecode2025/sha256/8652db5dce64adf2a5d56d4196e00c4bb30e41195001db940da89f10833234f0.webp)

How per-turn inefficiencies compound over thousands of agent turns 4:25 An extra inference request, an oversized tool result or a prompt cache miss can recur thousands of times over a days-long run. That accumulated waste led Factory to rethink its agent harness.

![The upper flow alternates model requests and individual tool calls. The lower flow shows the model writing a program that calls several tools and returns only the output it needs.](https://assets.ai.engineer/sites/aiecode2025/sha256/9308a1883ae6e9909bada5b758b6f56ceabc4d57e95feb99e3304cef504f1af0.webp)

Sequential versus programmatic tool calling 4:56 With sequential calls, the model sees every raw result and must respond before the next tool runs. In Code Mode, the model writes a small program that makes all the calls and prints only what the model needs.

![For the same 300 tool calls, direct calls require 30 model requests and about 1 million tokens read. One script requires two model requests and 61,000 tokens read, reporting 150 tickets moved with zero failures.](https://assets.ai.engineer/sites/aiecode2025/sha256/e5679a64b298a18550c59b0bfd4c82530543112e451510ce795bbc375246ea24.webp)

Direct calls versus one script for moving and verifying 150 Linear tickets 5:09 Moving and verifying 150 Linear tickets takes 300 tool calls either way. By returning only progress and the final result, one script cuts model requests from 30 to 2 and tokens read from about 1 million to 61,000 in this example.

![Two scatterplots show pass rate increasing upward and cost decreasing to the right. Droid reaches 57.6% at $0.79 with GPT-6.1 SOL and 65.2% at $4.73 with Opus 5.5. The slide reports 24% lower cost per passed task than OpenCode and Devin on Opus 5.5.](https://assets.ai.engineer/sites/aiecode2025/sha256/a88246145800496694713b7832873702dc05bd2d64da139f4864630d8dbe2fc6.webp)

Terminal-Bench 4 pass rates and costs for Droid and competing agents 5:23 Droid had the highest pass rate in both comparisons, reaching 57.6% at $0.79 with GPT-6.1 SOL and 65.2% at $4.73 with Opus 5.5. On Opus, Factory reports a 24% lower cost per passed task than OpenCode and Devin.

![Automation runs, user requests and Linear webhooks feed a control plane that assigns each agent a separate sandbox. The sandboxes can run in Factory’s cloud, a customer VPC, Kubernetes or EC2.](https://assets.ai.engineer/sites/aiecode2025/sha256/c7db0e22919396fd81c842b1f24012961f9e959e8e053eee05282e81065aa055.webp)

Factory’s control plane provisions one sandbox per agent 5:43 An automation, user request or Linear webhook starts a task in a fresh sandbox. Factory’s control plane can run many agents at once, each with its own repos, tools and dependencies, on Factory’s cloud or infrastructure the customer already runs.

![A triage agent collects and deduplicates signals before placing them in a queue. A specification agent takes the next item and passes its specification to a pull request agent. The slide describes these hard-coded handoffs as rigid and expensive to run.](https://assets.ai.engineer/sites/aiecode2025/sha256/a0602ec38db57b7f8f369c985af501f067017e6d5c93375bb6f375e613bc2fa1.webp)

Rule-based agent pipeline from triage to pull requests 6:52 Factory’s first design required a triage agent to deduplicate signals and queue them. A second agent wrote a spec for the next item, and a third opened a pull request. Alvoeiro says hard-coding every handoff made the pipeline expensive to run and hard to adapt.

![A checkout reliability goal, identity, environment and memory feed an orchestrator instructed to delegate, assign one owner per area and reuse agents. Four branches show a checkout test, billing specification, authentication refactor and pull request review. The billing specification awaits user input.](https://assets.ai.engineer/sites/aiecode2025/sha256/f9cab9eeb1052d83f28b0774956eefad512679f0fcfc66773795fbed776f6c99.webp)

How a Workstream orchestrator delegates a standing goal to agents 7:22 To keep checkout reliable, the orchestrator assigns one agent per area and reuses that agent when more work comes in. The billing spec waits for your input while the checkout test, auth refactor and PR review keep running.

![After the user identifies two Slack channels for bug reports, the diagram connects those channels, Sentry errors and Linear tickets to an orchestrator. Every 30 minutes it collects reports, removes duplicates and weighs each issue against the Workstream goal.](https://assets.ai.engineer/sites/aiecode2025/sha256/86402a25f06b50255412152974b492b75a08a441e8cafca019b5f31143472818.webp)

Workstream bug triage across Slack, Sentry and Linear every 30 minutes 8:45 Once you identify the two Slack channels where most bugs come in, the orchestrator can check them every 30 minutes against Sentry errors and Linear tickets. It combines reports of the same bug into one proposed change and weighs it against the Workstream’s goal.

![The L3 dial accompanies a workflow from triage through an orchestrator and parallel workers. Specifications and pull requests proceed automatically, while a person approves the merge. The counter shows two merged pull requests.](https://assets.ai.engineer/sites/aiecode2025/sha256/f748c809d4a1108c0a1e8acaaea7e201dc8cadab2fea97ac05e68e28cc19b387.webp)

Workstream autonomy at L3 with human merge approval 9:27 At L3, workers write specs and open PRs automatically. The same worker keeps fixing its change until CI passes, and you approve the merge. Alvoeiro recommends removing one checkpoint at a time as the work consistently meets your standards.

![The dial points to L4. Specifications, pull requests and eligible merges are automatic. Workers continue fixing changes until CI passes, and the counter shows eight merged pull requests.](https://assets.ai.engineer/sites/aiecode2025/sha256/54475d5b8d39271e0a589a62107bac604883b6920694676551ac0bce3d689119.webp)

Workstream autonomy at L4 with automatic merging 9:45 Owners remove one human checkpoint at a time as specs and PRs prove reliable. At L4, workers write specs, open PRs and keep fixing their own changes until CI passes. The Workstream merges eligible PRs automatically, with eight merged in this example.

![Pull requests from people or Workstreams undergo code review, security review and QA against a live preview. After review threads are resolved, a risk judge applies policy from the development branch. Only passing changes merge.](https://assets.ai.engineer/sites/aiecode2025/sha256/614308df3db78f2610c7d462701895bacc8bad4d8b45668259559a690af760be.webp)

Factory’s pull request validation gates and risk judge 11:32 PRs from people and Workstreams face the same code review, security review and live-preview QA. Once every review thread is resolved, a risk judge applies policy from the development branch. The PR can’t supply its own rules, and the judge never sees its thresholds.

![An illustrative chart plots the share of merged changes needing no revert or follow-up fix over time. The rising AI-written curve crosses the horizontal human-written baseline at the marked L4 threshold and continues above it. No numerical scale is shown.](https://assets.ai.engineer/sites/aiecode2025/sha256/76c6c8659fdd13d8a19c0f75a3fd16ba1e1ffd8d02e74c6b56f040cf2fbd4ffa.webp)

Regret-free merge rates for AI-written and human-written pull requests 12:45 Factory compares the share of AI-written and human-written changes that merge without ever needing a revert or follow-up fix. The illustrative chart marks the crossover as the threshold for L4 automatic merging, when AI-written changes start breaking things less often than human ones.

![Factory merged about 800 pull requests in one week in October. Droid wrote 99% and reviewed 100%, while Workstreams generated 52%. Two fully autonomous Workstreams merged 53 pull requests for Slack bug reports and 40 for flaky tests and CI health.](https://assets.ai.engineer/sites/aiecode2025/sha256/67b536346b934e15fd314fb060714fb3384d5601f1a827e03afb68ed9851a60b.webp)

Factory’s weekly pull request volume and Workstream contribution 13:29 Of the roughly 800 PRs Factory merged in one week in October, Droid wrote 99% and reviewed 100%. Workstreams produced 52%. Two fully autonomous Workstreams merged 53 PRs fixing bugs reported in Slack and 40 addressing flaky tests and CI health.

At a glance

### Ideas worth remembering

- Adversarial review can expand a project’s scope when every finding becomes more implementation work. In one Factory Mission, adding review at every milestone grew the plan from roughly 60 features to more than 200, increasing both runtime and token use.
- When a sequence of tool calls needs little judgment between steps, a model-generated program can execute the calls and return only the useful result. Factory’s example of moving 150 Linear tickets used about 60,000 tokens in Code Mode versus roughly a million with ordinary tool calling.
- Reviewing the spec, the pull request and the merge separately lets a team grant autonomy one decision at a time. Accurate triage can justify less supervision of proposed work while a human still controls merging.
- An automated reviewer can build and test the proposed branch while reading approval policy from mainline. That separation prevents a pull request from changing the rules used to judge itself.
- A passing review tells you what the checks caught. Tracking the share of merged changes that avoid reverts and follow-up fixes lets a team compare agent-written and human-written PRs on production outcomes before enabling automatic merges.
- Code authorship, automatic intake and permission to merge measure different kinds of autonomy. Track which changes the system initiated and how many human checkpoints remain, even when an agent already writes most of the code.

01 [0:13 ↗](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=13s)

### Who decides what a coding agent picks up?

A Sentry alert can tell you something broke. Someone on Slack might have an idea for how the software should change. Both are **signals** in [Luke Alvoeiro’s](https://github.com/lukealvoeiro) vocabulary. Either can start a piece of engineering work, provided someone decides it matters enough to pursue.

Alvoeiro, who led Factory’s core agent team at the time of the talk, describes a software factory as a system that runs around the clock under the company’s control. It takes signals from places people already work, turns them into changes, validates those changes and learns from what happens in production. A bug report and a feature idea can follow the same process and produce very different results. [0:42](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=42s)

In the teams Alvoeiro saw getting the most out of Factory’s coding agent, **Droid**, people still made two consequential decisions. They chose which signals deserved attention and how far the agent could take each change on its own. The second decision got easier once they could watch the agent work at each checkpoint.

02 [2:06 ↗](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=126s)

### A 60-feature Mission grows past 200

Factory’s earlier product, **Missions**, concentrated the human discussion at the beginning of a project. You described the goal, went back and forth with an orchestrator until you agreed on scope, then approved a plan. Agents could spend days or weeks implementing it. For a migration or a large feature with a clear, verifiable finish line, you could often come back to completed work. [2:06](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=126s)

That arrangement assumed you could settle most questions up front. Once implementation began, the interface discouraged interruptions, and the agents had little opportunity to ask you questions. If the work itself revealed a decision you needed to make, the most useful conversation was already over.

A second problem came from what Alvoeiro calls “the models getting really, really good.” [3:06](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=186s) Factory had added adversarial review at every milestone. The reviewers were good at finding problems, and those findings became more work. In the Mission he describes, the scope grew from roughly 60 features to more than 200. The token bill and the time to finish grew with it.

Even a successful Mission left most of its accumulated context with the person who started it. The next engineer couldn’t easily build on what it had learned. At the scale of dozens or hundreds of agents, Factory recognized a familiar set of operating-system problems. How do you schedule work, run many jobs safely at once and share state between them? [4:06](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=246s)

03 [4:18 ↗](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=258s)

### Fewer model round trips, more places to run

An agent that runs for thousands of turns pays repeatedly for small inefficiencies. An unnecessary inference request adds a wait. A bloated tool result gives the model more tokens to process. A prompt cache miss makes it process material again. Factory started by changing the harness, the software that manages how Droid interacts with models and tools. [4:18](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=258s)

Consider moving 150 Linear tickets from one project to another. How often does the model need to get involved once it knows which tickets to move and where they belong?

- **Ordinary tool calling.** The agent calls a tool, waits for the model to process the result and then calls the next tool. Alvoeiro puts this run at roughly 30 inference requests and a million tokens.
- **Code Mode.** The model writes a small program that executes the tool calls and prints only the information the model needs. For the same ticket move, Alvoeiro reports about 60,000 tokens. [4:48](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=288s)

The program still has to move the tickets. What disappears from the model’s workload is the need to read intermediate results and decide to keep going. In this example, the useful result is whether the move succeeded. Factory also tunes the harness for differences in how individual models fail.

A faster Droid still had to contend with every other Droid on the one computer that ran a remote Mission. Add more agents and they compete for the same files and system resources. Factory needed the available compute to grow with the amount of work. [5:45](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=345s)

An **Environment** is a reusable definition of a sandbox, including the repositories, tools and dependencies a Droid needs to start. One control plane coordinates the sandboxes. The company can run them inside its own virtual private cloud on EC2, Kubernetes or infrastructure it already operates, keeping control of its code, data and network.

04 [6:45 ↗](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=405s)

### A standing goal replaces the fixed plan

Factory’s first attempt at coordinating all that compute was a directed acyclic graph, or DAG, with strict rules for how agents fit together. It ran into much the same trouble as Missions. The prescribed arrangement was expensive to run and didn’t adapt well to different kinds of work. [6:45](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=405s)

Alvoeiro’s definition of a [Workstream](https://docs.factory.com/workstreams/overview) is short. “It's a standing goal with a team of agents to support it.” [7:15](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=435s) Along with that goal, the Workstream keeps an identity, an environment and memory. It initially runs as its creator with that person’s access. As the work grows beyond one person, the organization can move it to a service account with its own credentials. The creator stays on as a member.

The orchestrator acts like a scheduler. Its instructions are to delegate first, give each agent an area of ownership and send new tasks to an existing owner whenever they fit. That last rule lets the team take on more work without having to decide the full division of labor at the outset.

You can hand over tasks as you think of them and get back to your own work while the orchestrator distributes them. Agents report back when they finish, hit a blocker or discover something that changes the overall plan. The last two cases reopen precisely the conversation that Missions made difficult. [8:15](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=495s)

05 [8:32 ↗](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=512s)

### Two Slack channels, one proposed fix, three checkpoints

![Factory’s dial is set to L4. The workflow automatically creates specifications and pull requests, then merges eligible changes after checks pass.](https://ai.engineer/api/talk-essay-media/54475d5b8d39271e0a589a62107bac604883b6920694676551ac0bce3d689119)

At L3 a person still approves the merge. At L4 that last handoff disappears. The worker still has to fix failures until the checks pass.

At some point the orchestrator may ask how you decide what to work on. Suppose the answer is that bug reports come through two Slack channels. Now the Workstream has enough information to set up a recurring intake and triage job. [8:32](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=512s)

Every 30 minutes, the job pulls reports from both channels, checks them against existing Linear issues and Sentry alerts, and weighs the distinct problems against the Workstream’s goal. A Slack complaint and a customer error report describing the same bug can become a single proposed change. The first deliverable is a specification you can correct before anyone writes code.

Once you approve the spec, the same worker opens a pull request, addresses review comments and sees it through continuous integration (CI) until it’s ready to merge. How many times should that worker have to wait for you?

At **L1**, the Workstream pauses for human review when it creates the spec, at the pull request and again before merging. At **L4**, it merges automatically by default. The owner sets the level for that Workstream. [9:29](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=569s)

Those pauses let you assess different abilities. Consistently accurate specs tell you how well the agent chooses and scopes work. Pull requests that routinely meet your quality bar tell you how well it implements that work. For a Workstream responsible for CI health, you can use that evidence to decide whether to relax the next checkpoint without committing to automatic merges on day one.

06 [10:18 ↗](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=618s)

### What belongs in the shared folder

Separate sandboxes keep agents from fighting over working files. A Workstream also needs a place where they can deliberately share what they learn. Its shared file system serves two purposes that are easy to see in different examples. [10:18](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=618s)

**Carry lessons into future changes.** A Workstream notices that other engineers are shipping related work. It can set up an automation to fetch their PRs, examine the changes and read the review comments. Agents incorporate what they learn into shared memory and versioned skills, so another worker can use that feedback on its next PR.

**Combine findings from concurrent work.** Ask why checkout got slower. The orchestrator can send dozens of agents to investigate different leads and tell each one where to write its results. They all have access to the same folder, so the orchestrator can collect and reconcile the findings. [11:01](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=661s)

07 [11:34 ↗](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=694s)

### The branch under review can’t set its own rules

Even at L4, implementation and approval are separate decisions. Factory runs code review, security review and dedicated QA against a live preview for every pull request. Only after every review thread is resolved does a risk judge decide whether the change is safe to approve. [11:34](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=694s)

Which version of the repository should the judge trust? It needs the proposed branch to see what would ship, so it gets the exact diff and a checkout it can build and test. It reads the approval policy from mainline. A PR can propose a change to the rules, but that change can’t influence the decision on the PR itself.

### What reaches the risk judge, and when?

**Proposed branch** Contains the change that would ship.

**Platform reviews** Code review, security review and QA on a live preview.

**Mainline branch** Holds the policy in force for this decision.

**Risk judge** Can build and test the branch, then decide whether it is safe to approve.

Resolving the review threads lets the judge start. The proposed branch supplies the code to evaluate, while mainline independently supplies the rules for approval.

Read the diagram as text
- **Proposed branch.** Contains the change that would ship.
- **Platform reviews.** Code review, security review and QA on a live preview.
- **Mainline branch.** Holds the policy in force for this decision.
- **Risk judge.** Can build and test the branch, then decide whether it is safe to approve.
- Proposed branch → Platform reviews: Undergoes review and QA.
- Platform reviews → Risk judge: Can start once all threads are resolved.
- Proposed branch → Risk judge: Supplies diff and checkout.
- Mainline branch → Risk judge: Supplies approval policy.

08 [12:04 ↗](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=724s)

### What happens after a pull request merges?

![An illustrative chart marks the point at which AI-written changes exceed the human baseline for merges that need no revert or follow-up fix.](https://ai.engineer/api/talk-essay-media/76c6c8659fdd13d8a19c0f75a3fd16ba1e1ffd8d02e74c6b56f040cf2fbd4ffa)

Factory’s proposed threshold for automatic merging depends on what happens after release. The curves illustrate the decision rule without reporting measured rates.

A review system has two useful sources of feedback. One tells you which advice changed the code. The other tells you what escaped review. Factory runs them on separate schedules. [12:04](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=724s)

- **Weekly review analysis.** A Droid mines review comments, identifies the ones authors actually acted on and incorporates those into the review guidelines.
- **Daily production analysis.** Droids investigate reverts, hotfixes and new Sentry errors, then trace them back to the pull requests that caused them. Those failures become fresh signals for the system.

Factory tracks the **regret-free merge rate**, the share of merged changes that never need a revert or a follow-up fix. It compares that share for Droid-written and human-written PRs side by side. Alvoeiro’s proposed threshold for L4 is that agent-written changes measurably break things less often than human-written ones. He gives neither the observed rates nor the follow-up window, so the comparison defines a decision rule without establishing how far either group cleared it. [12:33](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=753s)

The same Workstream machinery supports two products with very different stopping conditions. **Migrate** gives the one-shot migrations that suited Missions a dedicated experience. **Continuous Remediation** keeps taking in new problems for as long as they appear.

09 [13:31 ↗](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=811s)

### Who wrote the PR, and who noticed the work?

In one week in October, Alvoeiro reports, Factory shipped roughly 800 pull requests to its development branch. Droid wrote 99% of those PRs and reviewed all of them. That still leaves a separate question. How often did a person have to notice a signal and start the work? [13:31](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=811s)

At the time of the talk, Alvoeiro put the share of Factory’s shipped PRs originating in Workstreams at **52%**. Some of those Workstreams ran fully autonomously. He reported 53 merges per week from one that handled bugs in a dedicated Slack channel and about 40 per week from another that dealt with flaky tests. [14:02](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=842s)

A human can pick up a bug and have Droid write the entire fix. A Workstream can pick up the same bug automatically and still wait for a human to approve the spec. Both count as Droid-written work. Only the second counts as Workstream intake, and even that says little about how many human decisions remain. That’s why Alvoeiro tracks the share of work flowing through Workstreams alongside the checkpoints each one still needs.

Engineers still choose the signals, assign goals and owners, maintain skills and review guidelines, and decide how much autonomy each Workstream gets. Alvoeiro’s closing diagnostic is “can you name and track your signals?” [14:52](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=892s)

Write down the Slack reports, failing CI jobs, error spikes and neglected tickets that sit around until somebody notices. Pick the one that consumes the most of your team’s time. Give it to a Workstream at L1 and set up validation. Now you can watch what it picks up, what it proposes and what happens to the fixes after they merge before you decide which checkpoint to relax.

### Resources

#### From the talk

- Walk through starting a Workstream, choosing where agents run, finding shared documents and reviewing pull requests. The guide also explains when a single session is a better use of tokens.

## 主辦方機器逐字稿

[0:13](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=13s) Hi, everyone. Uh, I'm Luke. I lead our core agent team here at Factory. Uh, today I wanna talk about autonomy and why, uh, the teams that are getting the most out of coding agents are not actually the ones that are handing over, like, the most work on day one. It's instead the folks who are ramping up autonomy gradually, one checkpoint at a time, until what they have starts to resemble a software factory. So for those who don't know us, uh, Factory is a platform, uh, that builds Droid and then a, a whole, like, surface for software engineering and building

[0:42](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=42s) software o-on top of that coding agent. Hundreds of thousands of developers use us around the world at companies like NVIDIA, T-Mobile, uh, and Adobe. What these companies' engineers are building with us is, is really like a software factory, a system that runs twenty-four/seven and builds software under the company's control. Uh, and that's a loop that takes in signals from wherever information is already available, turns them into changes, validates them, uh, and then learns from what production shows. A signal is really like anything that tells

[1:12](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=72s) you how your software should evolve. So that could be, you know, a Sentry alert or someone's idea on Slack. Every signal goes through the same stages, so you standardid-- you standardize the, the process, not the output. So we built that platform on five foundations. It has to be transparent, modular, governable, efficient, and frontier.

[1:36](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=96s) Most people picture a software factory as this kind of like lights out building where, uh, there's no people inside of it, requirements come in one end, and merged PRs come out the other. And, and really what we saw firsthand in the field is that that's not the case. The best ones aren't set up like that. They're built around people instead. Uh, humans decide what matters and how much to trust Droids over time, and those Droids earn their keep as they deliver more work that's higher quality. Every company's software factory looks very different to each other. So what we, what we

[2:06](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=126s) sell is not really this factory, it's the tools and the building blocks to compose them. Now it's, it's worth kind of looking at how we got here in the first place. Back in April, one of our flagship products was Missions, which was one of, like, the first multi-agent, uh, products to really take, like, a bite out of the human attention bottleneck that existed in, in software engineering. You describe a goal, you'd, like, argue with the orchestrator until you were aligned, you'd approve the plan, and then it would go handle implementation for, like, days

[2:36](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=156s) or even weeks. When the goal was clear and verifiable, you really could come back to, like, completed work pretty consistently. But as more teams adopted it, we heard some consistent, like, pieces of feedback. The first was how Missions asked you to work. The product assumed that you could plan everything up front, and then it would just work. Uh, and the UX sort of suggested that you shouldn't interrupt them. Missions didn't really, like, ask you any questions or provide, like, an interactive surface for that, uh, communication between you and the agent once it was starting implementation.

[3:06](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=186s) So this suits, like, migrations and big, uh, big coding, like, feature projects, but it didn't really fil-- fit the bill for, like, most kinds of other work. The second was cost and time, and that came from h-honestly, like, the models getting really, really good. I'm sure you've all seen now adversarial review is really, really good at finding these issues in your code. And so, uh, at the time, we were adding adversarial review into every milestone's boundary. That just kind of, like, grew the scope of that mission from something

[3:36](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=216s) like sixty features to over two hundred. And so you ended up having a token bill and a timeline that matched that. And then the last one was that Missions were keeping their context to one person. So that was fine for, like, a single project, but it meant that the rest of the team couldn't really build on what that mission had learned. So we went back to the drawing board, and one mental model kept on coming up. When you have, like, an org that is running dozens or hundreds of agents at a given point in time, you

[4:06](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=246s) actually have, like, a lot of the, the, the problems that operating systems back in the day solved: how to schedule work, how to run what many things at once safely, and how to share state. So every operating system starts with a thing that actually does the work, and we wanted to revisit the agent itself. Long-horizon agents run for thousands of turns, and every inefficiency across of those gets multiplied. So you could have, you know, an extra inference request that's unnecessary or a, a tool result that's pretty bloated or a prompt cache miss. All those things compound over time and lead to waste. So we decided to make some pretty significant changes to the harness itself. The biggest one was programmatic

[4:48](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=288s) tool calling, also known as Code Mode. Instead of calling one tool, waiting on the model, and then calling the next, we have the model write the small program that executes all those tools in one go and then prints out only what's relevant. So there's this example here where you have a hundred and fifty Linear tickets that are getting moved from one project to another. Done the normal way, that's like thirty inference requests, a million tokens, but as one model-generated program, you actually only have, like, sixty K tokens. It runs much faster, and the model only

[5:18](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=318s) sees what is actually relevant to the task, the, the, the fact whether it was, like, successful or not. So this layer of the OS is where being frontier and efficient matters the most. A new model lands every few weeks, and no two fail, fail the same way. So we tune our harness in such a way that evens out this jaggedness across all these different models. The result is that Droid is now, you know, higher quality at a lower cost than every other coding agent on the market.

[5:45](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=345s) Now, you have a faster agent, but that d- that doesn't really give you, like, a step function increase in, in how much work gets done inside of your system. For that, you need many agents running at once, and they need somewhere to run. Remote Missions were kind of held back by, by this, like, fundamental limitation in the system where there was one computer that handled all the work. But to run a software factory, you need, uh, compute that scales with the volume of work in the system. Otherwise, every agent is, is fighting for the same files or system resources. And so that's why we

[6:15](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=375s) build Environments, which are reusable definitions of the sandboxes that your Droids need, complete with the repos, tools, and dependencies that they, that they need to get started with. The system is governable, so there's one comp-- control plane, uh, that orchestrates all these sandboxes together wherever you need them. They can run inside of your own VPC on, on EC2, Kubernetes, whatever compute you already operate. So your code, your data, and your network are in your control. Compute becomes pluggable, just like we made the

[6:45](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=405s) BYOK options and Auto Model, uh, options that we provide, uh, make-- that, that provide sort of like this, like, model pluggable layer. So now we had agents that were cheap enough to run all the time and the compute to run many at once. Uh, and so then the next question was: how do we orchestrate all of this work? At first, we tried making, like, this DAG, very complex system of agents composed together by, like, these very h- like, strong rules, and it didn't really work. You end up having a lot of the same problems that plagued

[7:15](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=435s) Missions, uh, in the first place because it was too rigid, and as a result, it was too expensive to run, and it didn't generalize well. So what we landed on instead is something that we call a Workstream. It's a standing goal with a team of agents to support it. It has this goal, it has an identity, a, an environment that it runs on, and memory. A new Workstream runs as you, and it has your access. When it outgrows one person, it can be moved to a service account with its own credentials. So you stay on as

[7:45](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=465s) a member, but the work keeps ha- uh, happening under an identity that the, the org actually controls. At the center of every Workstream is an orchestrator, and its job looks a lot like a scheduler in an OS. Unlike the graph that we started with, it assembles its agents in whatever way is most natural for the model. So the instructions are pretty short, right? It's like, uh, delegate first, give each agent an area of ownership, and then for tasks that can fall into an existing area of ownership, delegate to those.

[8:15](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=495s) You start by talking to it. Uh, you just kind of hand things over as you think of them, and then it fans out the work so that then, uh, you can get the, the control back to you. Uh, agents report back when they finish, when they get blocked, and when there's something that changes the plan overall. But the Workstream doesn't just stop there because it takes on more on its own, and it learns from your habits. At some point, the orchestrator may ask you how you decide what to work on, and it learns that maybe bugs are coming from two Slack channels.

[8:46](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=526s) So here, it can set up an intake and a triage listener. Every thirty minutes, it can go in and pull in those reports from those channels, dedupe them against, you know, existing Linear issues or, uh, Sentry ex- Sentry alerts that already exist, and then weigh each of those against the Workstream's goal. So a Slack complaint and a, a customer error report become one change. The output of triage is a spec that you review and, uh, you, you're capable of, like, weighing in on before any code gets written.

[9:17](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=557s) Once you approve a spec, the same worker opens a PR, stewards it until it's merge-ready, uh, and then makes sure that, you know, review, uh, comments, and CI are passing. So each one of those stages actually maps to an autonomy level in this system. At L1, the Workstream pauses for human review at the spec creation, at the PR, and before hitting merge. But, you know, as you level up that-- those, uh, levels of autonomy, you can get to L4, where you're auto-merging everything by default. The owner gets to set the level, but the confidence to raise it comes from watching the work. So when proposed changes are accurate or PRs consistently

[9:58](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=598s) merge at the quality that you'd expect, that's actually your cue to move to the next checkpoint. And so that becomes the dial for you. You don't need to decide on day one whether you trust a coding agent to own your, your, like, CI health Workstream off the bat. You just need to trust it to, uh, to, like, unlock the next checkpoint.

[10:18](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=618s) So in a factory, an agent that starts from scratch repeats the same mistakes the last one already did. And so we built Workstreams to have a shared file system. Agents are, are encouraged to keep memory and versioned skills, and so their PRs get better over time. They're also proactive, and they go looking for context that they're missing. So for example, say that your Workstream notices that other people are shipping related changes. It sets up an automation that pulls in their PRs, analyzes

[10:47](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=647s) what they've been working on and what comments they've been receiving in those PRs, and then incorporates them into their memory and skills. So what one agent learns, others can use, and nothing starts cold. That folder is also how agents work together on a project. When the orchestrator spawns an agent, it's capable of telling, you know, each agent where does it, where, where do, where does its results sort of belong inside of this shared folder? And so every agent can read and write to the same place. If you ask it, uh, a Workstream why checkout got slower, for example, it can send dozens of agents out to track down all of those different leads that you have, and then ultimately, each one can write its findings to the folder, and

[11:31](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=691s) the orchestrator can merge them. Now, you still need a barrier between implementation and merging, and for us, that barrier is platform-level validation. Every PR gets code review, security review, and dedicated QA against a live preview. And so once every review thread is resolved, a risk judge then goes in and decides whether it's safe to approve or not. The judge gets the exact diff and a checkout of the branch so it can, like, build and test it. Uh, but ultimately, it reads its policy from our mainline branch so that the change can't rewrite the rules that it's being judged

[12:04](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=724s) by. Every week, a Droid mines the review comments and goes through, figures out which one authors have actually acted on, and then pulls them, pull, pulls those into, like, review guidelines so that the, the loop sort of improves over time. We also have Droids that every day run and analyze reverts, hotfixes, new Sentry errors, for example, and traces them back to the PRs that, that cause them. And so that also is a signal into this same loop.

[12:33](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=753s) What we're really hill climbing on here is the regret-free merge rate, the share of changes that merge and never need a revert or a follow-up fix. We measure it for Droid-written and human-written PRs side by side, and it's the same way that we let, like, self-driving cars onto the road. We didn't just give them the green light. We only, uh, did so once they crashed less often than human-driven ones did. And so once AI-written changes break things less often than human ones, and you can actually measure that, then you can let them merge,

[13:03](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=783s) and that's the bar for turning a Workstream to L4. Workstream is now, like, the platform that we build new features on top of. So Migrate is the first one. It sort of fulfills a niche in our product, um, uh, like, framework for, for what Missions used to be, this, like, dedicated one-shot migration experience. And Continuous Remediation is the second, where it follows that circular shape that Workstreams are best suited for because there the work never ends.

[13:31](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=811s) We run Factory, uh, on top of Workstreams ourselves, and so this is what it actually looks like in production. In a week in this past October, we shipped about eight hundred pull requests in our dev branch, and Droid wrote ninety-nine percent of them and reviewed all of them. Now, work landed in one of two ways. It was either a human picking up a signal manually, uh, or increasingly nowadays, it's a Workstream picking it up, uh, automatically, triaging it against the goal of the Workstream, and then ultimately writing a spec and merging it.

[14:02](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=842s) Fifty-two per-percent of PRs that we ship right now are coming from Workstreams themselves, and some of these are operating on full autonomy. So for example, the one that, uh, fixes bug reports from a dedicated Slack channel merges fifty-three PRs per week. Another one is our flaky tests Workstream, which merges about forty.

[14:22](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=862s) Fully autonomous PRs aren't really the only thing worth tracking, though. Uh, what matters a lot more is the progression. How much of your work flows through Workstreams, and how many checkpoints does each one still need? As more work flows unrestricted, your engineers become the regulators of this system. They decide, you know, what signals to watch, uh, what are the goals and the owners of those, what are the skills and review guidelines that you need in order to keep this code high quality, and how much autonomy each Workstream gets. And so there's just one question that

[14:52](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=892s) tells you, you know, whether, whether you have a software factory or faster engineers, and that is, can you name and track your signals? Every team already has them. You have bug reports in Slack, you know, failing CI jobs, error spikes, tickets that nobody ever picks up, but most of them wait on a person to notice. And so my ask to all of you is to write them down and then pick the one that you waste the most time on. Give it to a Workstream on L1 and then set up our validation experience, and then you're well on your way to building

[15:21](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=921s) software that improves itself with all the signals that you choose to track. Thanks, everyone, and I'll be around to answer any questions today.
