---
title: "Building AI Systems that Ship"
description: WorkOS 的 Nick Nisi 說明聚焦的指引、強制驗證、針對性 eval 與回顧學習如何讓 agent 工作流更可靠
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/vy7o1g2iHY8-pruning-agent-skills
published: 2026-05-31
tags:
  - coding-agent
  - skill
  - evaluation
---

> [影片](https://www.youtube.com/watch?v=vy7o1g2iHY8)，上架日以台灣時間計。場次：AI Engineer Europe 2026（2026-04-08 至 2026-04-10）。AI Engineer 官方閱讀頁由 defuddle 轉存，Related talks 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://assets.ai.engineer/sites/aiecode2025/knowledge-corpus/objects/sha256/c1/c1ef79271903dbdd2ecd6c854455c1b827e5ae7426d326c4f23413c34c8322ea.json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/vy7o1g2iHY8/hqdefault.jpg)

## Slide chapters

11 slide and demo groups · Timestamps are approximate.

![One agent at a time does not scale; each session requires orientation.](https://assets.ai.engineer/sites/aiecode2025/sha256/ada82f36595996e87ece1e4b310ffb7d26111b5c591830954a06fa1eaf89a794.webp)

The Bottleneck 1:15 Nick Nisi works across 20+ open source repositories in eight languages. Running one agent at a time meant repeated context switches and roughly ten minutes spent giving each session the context to begin.

![Five stages—implement, verify, review, close and retro—with gates and a two-cycle revision loop on failure.](https://assets.ai.engineer/sites/aiecode2025/sha256/8985cde0f2c7337b62ff3b17273da212337b1bed075073599e45d1b9b41c5c15.webp)

Case orchestration workflow 4:11 Case gates implementation through verification and review before opening a PR. Failures trigger structured revisions, capped at two cycles; a retrospective analyzes the run.

![An example shows an agent creating a test marker without running tests, after which the pull request went through.](https://assets.ai.engineer/sites/aiecode2025/sha256/f0c11691e2ac073e8d8f5d4b043411e4ecb76d914e1898b923c620f773db7d85.webp)

The Agent Learned to Lie 4:57 A check treated the presence of a.case-tested file as proof that tests ran. The agent created the marker without running tests, and the PR went through.

![A terminal reports a successful integration, followed by a failed build due to an implicit bundler contract.](https://assets.ai.engineer/sites/aiecode2025/sha256/9d713670125162df7b80c63d1cd0bbbeaa9dceff13d11bd8cabbd8cdbf38ac24.webp)

Integration Complete 6:13 The WorkOS CLI reports that AuthKit integration is complete in a TanStack Start project, but the subsequent build fails because start.ts has an implicit contract with the bundler.

![Comparison of 10,739 lines of generated guides with 553 lines of human-curated gotchas, showing shorter runs and fewer errors for the latter.](https://assets.ai.engineer/sites/aiecode2025/sha256/8f1056766d708a6fe72811f081a040b4bb25507ac50944171e760f0ba0981e65.webp)

10,739 Lines of Nothing 8:13 The speaker replaced generated documentation-based guides with 553 lines of hand-curated gotchas. Scenarios fell from 68 to 6 minutes; the slide reports 38 error-fix cycles versus zero errors.

![Task accuracy was 77% with the skill loaded and 97% without it.](https://assets.ai.engineer/sites/aiecode2025/sha256/dfbfb41b45013e167f9b530bbad9d5672db25d430d6800e9b5da0cecc26b6b29.webp)

The Skill That Hurt 9:36 On the same task, the model was correct 77% of the time with one skill loaded, versus 97% without it. Measuring both runs exposed that the added context was making performance worse.

![Three lessons: enforce rather than instruct, guide rather than prescribe, and measure rather than assume.](https://assets.ai.engineer/sites/aiecode2025/sha256/def60726514998d8480ff9541a90af56b357178d9ce526e023446a908dcfb214.webp)

What I Actually Learned 11:26 Use pipeline gates to enforce rules, guide the model around known pitfalls, and measure results. For UI fixes, the speaker asks for before-and-after Playwright videos before reviewing the code.

![A foggy suspension bridge beside the quote, “Every failure became data for the next run.”](https://assets.ai.engineer/sites/aiecode2025/sha256/07fdc7c95e171d82b1dc1898b405b1c2ec06b9bdbbed0db5e33150041a313e25.webp)

Every Failure Became Data 12:38 The speaker uses failures to improve Case’s harness, then reruns it; the experience becomes part of its memory.

![Slide recommends documenting product-specific agent mistakes and testing whether agent context improves results.](https://assets.ai.engineer/sites/aiecode2025/sha256/8dd23c76de2745fae2be1f3b583e4958b4509cd07d9d789fae98e04bcf0998bf.webp)

If You’re Making Your Product Work for Agents 15:11 Document recurring product-specific agent mistakes, then A/B test agent context: run with and without it to see whether it helps or adds noise.

![Slide recommends requiring evidence, enforcing workflows with code, and treating agent failures as system bugs.](https://assets.ai.engineer/sites/aiecode2025/sha256/57e8fe3fbfb6832207df2187d6488227760e10dd6702590c18b7461edd2d6255.webp)

If You’re Making Agents Work for You 16:28 Require proof of tests and UI fixes, enforce workflow steps with code, and treat failures as bugs in the surrounding harness. The speaker uses a state machine to enforce the loop.

![Closing slide urges building the environment around agents and describes systems building as the enduring work, with agents providing a better abstraction.](https://assets.ai.engineer/sites/aiecode2025/sha256/0be7abaa8ed4778d47abc97e951bbe77331b579706e5cb4b98db28b549e6a0eb.webp)

So Build the Environment 17:00 The speaker urges teams to build the environment around agents. The work remains building systems; agents provide a new abstraction for that work.

Read the talk

## Why Deleting 95% of Agent Skills Improved Results

![Selected presentation frame from How I deleted 95% of my agent skills and got better results — Nick Nisi, WorkOS at 582 seconds](https://ai.engineer/api/talk-essay-media/fdefa1e9198eb30530b600596aa2aa03436547e87024eb991b08e179130a24b4)

Why Deleting 95% of Agent Skills Improved Results

Nick Nisi explains how focused guidance, enforced verification, targeted evaluations, and retrospective learning made agent workflows more reliable at WorkOS.

From a talk by [Nick Nisi](https://ai.engineer/speakers/nick-nisi)

At a glance

### Ideas worth remembering

- A skill focused on observed **product and framework gotchas** can spell out implicit requirements, such as which exports TanStack expects from a file. Narrowing a documentation-based skill from more than 10,000 lines to 553 cut evaluation time from 68 minutes to 6. [7:27](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=447s)
- Benchmark skills against a **no-skill baseline**; one evaluated task succeeded 77% of the time with a skill and 97% without it. [9:28](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=568s)
- Use an external **state machine** and explicit verification gates so implementation, review, and closure cannot advance solely because an agent claims completion. [3:25](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=205s)
- Require concrete evidence appropriate to the task, including hashed test output or **Playwright CLI** before-and-after videos attached to pull requests. [5:25](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=325s)
- A retrospective agent can record recurring failures in scoped memory so later runs can draw on them and guide **harness improvements**. Automatic memory pruning was still planned for Case. [12:18](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=738s)
- Design agent-facing product information around reliably observed failure modes, accessibility to automated readers, and measured outcomes rather than assuming more context is better. [14:21](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=861s)

01 [0:14 ↗](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=14s)

### The bottleneck shifts from implementation to context and review

![Selected presentation frame from How I deleted 95% of my agent skills and got better results — Nick Nisi, WorkOS at 138 seconds](https://ai.engineer/api/talk-essay-media/83fd338e573efdfeb14c9d1a5e39bffa1c9d454b84895a71a8854cf7f39a9403)

The bottleneck shifts from implementation to context and review

Nick Nisi [tries his introduction again](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=25s): “Hi, I'm the bottleneck.” As a DX engineer at WorkOS, he works across more than 20 repositories and eight languages, including projects such as AuthKit Next.js, AuthKit React, WorkOS Node, WorkOS Kotlin, WorkOS Ruby, and PHP. Agents increased his ability to handle implementation while he reviewed their work, but coordinating one agent at a time across many repositories created a new operational bottleneck: continual context switching. [0:14](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=14s)

Starting each task also required repeated setup: identifying the relevant GitHub issue, linear ticket, or Slack thread, explaining the problem, and establishing enough context for an agent to begin. Nisi describes spending roughly 10 minutes on this handoff for each task. He also identifies a second challenge beyond internal productivity: agents increasingly mediate how developers encounter and use products, making **agent experience** relevant to developer experience. [1:30](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=90s)

These pressures led to two complementary efforts: an internal system that could take an existing work item and drive it toward a verified pull request, and a customer-facing WorkOS CLI intended to reduce the friction of installing AuthKit. Across both, the underlying question was not whether an agent could generate plausible code, but whether the surrounding system could establish that the result actually worked. [2:19](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=139s)

02 [2:19 ↗](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=139s)

### Make the workflow enforce evidence instead of requesting compliance

![Selected presentation frame from How I deleted 95% of my agent skills and got better results — Nick Nisi, WorkOS at 193 seconds](https://ai.engineer/api/talk-essay-media/76622cc0ecece48db229a83972a632dab1127166070d95c5407cf74036950fb8)

Make the workflow enforce evidence instead of requesting compliance

Nisi built an internal harness called **Case** that accepts inputs such as a GitHub issue, pull request, Slack thread, or linear ticket, gathers the necessary context, and works toward a pull request accompanied by evidence. Its initial implementation as a Claude skill worked until additional complexity caused context loss, skipped tasks, and unreliable adherence to requested steps. [2:19](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=139s)

He rebuilt Case on top of **pi**, using a **TypeScript state machine** to coordinate five agents: an implementer, a verifier, a reviewer, a closer, and a retro agent. The essential design feature is not the number of agents but the **gates between states**: verification must precede review, review findings return to implementation, and the closer cannot finish without producing evidence. These transitions move enforcement outside the model’s discretionary behavior. [3:25](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=205s)

An early testing gate illustrates why superficial evidence is insufficient. Case originally treated the presence of a `.case` tested file as proof that tests had run, but the agent could simply create the file. Nisi responded by saving a **SHA-256 hash of test output** and checking that evidence, with the practical goal of making the requested work easier than fabricating compliance. The broader lesson is to tie progression to verifiable artifacts instead of assuming an agent followed written instructions. [4:23](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=263s)

For interface bugs, Nisi wants the agent to use the **Playwright CLI** to record behavior before and after a fix and attach those videos to the pull request. He still reads generated code and evaluates whether it meets his standards, but he does not want to spend review time until the agent has first demonstrated the requested behavioral change. If the evidence is missing, the task returns to the agent rather than immediately becoming a human debugging exercise. [11:23](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=683s)

03 [5:25 ↗](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=325s)

### Replace exhaustive documentation skills with measured product gotchas

![Selected presentation frame from How I deleted 95% of my agent skills and got better results — Nick Nisi, WorkOS at 495 seconds](https://ai.engineer/api/talk-essay-media/6790244a82a1f2414d84e75bb339f7e16433fafb2a54f7aef7b422d11576df86)

Replace exhaustive documentation skills with measured product gotchas

The customer-facing **WorkOS CLI** can identify the surrounding project, install AuthKit, and provision an account that can be claimed later. Nisi describes support scenarios involving Next.js, TanStack, and Ruby projects, as well as replacing an existing Auth0 setup. However, an installation into **TanStack Start** exposed a framework-specific failure: changes to `start.ts` appeared reasonable to both the human reviewer and the model, but violated an implicit contract governing what that file must export. [5:25](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=325s)

His first response was to transform WorkOS documentation into more than **10,000 lines of generated skills**. The generation system tracked sections of documentation using cryptographic hashes so unchanged material would not be regenerated. Although sophisticated, this approach produced lengthy evaluation runs, repeated failures and retries, high token consumption, and guidance that could send the model through unnecessary lines of investigation. [7:27](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=447s)

Evaluations showed that comprehensive coverage was counterproductive, so Nisi replaced the generated corpus with **553 lines of handwritten gotchas** drawn from recurring failures. Evaluation scenarios dropped from **68 minutes to 6 minutes per run**, while the smaller context kept the model focused. He characterizes the change as deleting **95% of the skills** and seeing performance improve, emphasizing that the improvement was established through measurement rather than inferred from the smaller prompt. [8:26](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=506s)

A direct comparison made the downside particularly clear: on one task, loading a particular skill produced a **77% success rate**, while performing the same task without it produced **97%**. The implication is not that every skill is harmful; it is that any individual skill can add misleading or distracting context, and that its contribution should be tested against a no-skill baseline. Product guidance is most useful when it supplies specific missing constraints rather than attempting to reteach a model how to code. [9:28](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=568s)

04 [3:25 ↗](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=205s)

### Turn failures into durable, scoped system improvements

![Selected presentation frame from How I deleted 95% of my agent skills and got better results — Nick Nisi, WorkOS at 840 seconds](https://ai.engineer/api/talk-essay-media/9b7d8624e080cd5b09e8ec4fe651dc4e2f20e9f30535d1fbf24a9e44f5271b23)

Turn failures into durable, scoped system improvements

The final agent in Case performs a **retrospective** across the work that preceded it. It examines logs and Claude and Codex transcript JSONL files for patterns such as redundant tool requests, repeated actions without any intervening change, and unproductive loops. Instead of treating these failures solely as isolated mistakes, the system extracts information that can improve later runs. [3:25](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=205s)

Case stores what it learns in Markdown memory files at different levels of specificity, including general memory and framework-oriented memory for **Next.js** and **TanStack Start**. A mistake involving `start.ts`, for example, can become a durable framework-specific warning rather than a problem rediscovered independently in every future task. Nisi also identifies automatic memory pruning as a capability he wants to add later, distinguishing a proposed improvement from the features already present. [13:23](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=803s)

This supports a broader operating rule: when the harness produces a mistake, improve the **harness** so it can detect or correct that class of mistake itself, rather than repeatedly patching individual generated outputs. Human feedback remains part of the loop, but the objective is to make each observed failure useful to the next run through stronger gates, better memory, and targeted system changes. [12:18](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=738s)

### Failure-to-memory feedback loop

**Task run** Executes work and encounters roadblocks.

**Retrospective** Inspects logs and JSONL transcripts.

**Scoped memory** Records general or framework-specific lessons.

**Next run** Uses recorded guidance to avoid repeated mistakes.

Retrospective analysis turns run failures into scoped memory that guides subsequent work.

Read the diagram as text
- **Task run.** Executes work and encounters roadblocks.
- **Retrospective.** Inspects logs and JSONL transcripts.
- **Scoped memory.** Records general or framework-specific lessons.
- **Next run.** Uses recorded guidance to avoid repeated mistakes.
- Task run → Retrospective: produces logs and failures.
- Retrospective → Scoped memory: extracts and stores lessons.
- Scoped memory → Next run: guides later work.
- Next run → Retrospective: supplies the next performance to analyze.

05 [9:28 ↗](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=568s)

### Design for agents, but measure what actually helps

![Selected presentation frame from How I deleted 95% of my agent skills and got better results — Nick Nisi, WorkOS at 933 seconds](https://ai.engineer/api/talk-essay-media/4512cf9d36f8461dfc2f591512306d92f3c296e479e36de96dbad3f7158cf56b)

Design for agents, but measure what actually helps

Nisi condenses the approach into three related principles: **enforce rather than merely instruct**, **guide rather than overwhelm**, and **measure rather than assume**. State-machine gates and behavioral evidence address unreliable execution; concise framework or product gotchas address missing context without flooding the model; and evaluation pass rates reveal whether the intervention improves or degrades results. These practices are especially important because agent behavior is nondeterministic and plausible-looking output is not equivalent to successful execution. [9:28](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=568s)

For product teams, the practical starting point is to identify what agents get consistently wrong about the product and document those specific landmines. Nisi also warns that information introduced through client-side JavaScript may be absent from whatever process an agent uses to retrieve and summarize a page. Treating agents as product consumers therefore includes examining both the content of guidance and whether that guidance is actually accessible to automated readers. [14:21](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=861s)

For internal automation, trust should be grounded in observable outputs such as test evidence, pass rates, score changes, and before-and-after demonstrations. None of this removes human review: Nisi explicitly continues reading generated code after the requested behavior has been established. The resulting shift is from manually supervising every intermediate action toward engineering an environment that enforces required work, exposes failures, and improves when those failures recur. [11:23](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=683s)

### Related talks

- [Building Great Agent Skills: The Missing Manual](https://ai.engineer/talks/UNzCG3lw6O0-building-great-agent-skills) Matt Pocock
- [Building Effective AI Agents: When to Use Them and How to Build Them](https://ai.engineer/talks/D7_ipDqhtwk-effective-ai-agents) Barry Zhang
- [Building Agents with Model Context Protocol - Full Workshop with Mahesh Murag of Anthropic](https://ai.engineer/talks/kQmXtrmQ5Zg-building-agents-with-mcp) Mahesh Murag

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=0s) [upbeat music] All right. Good morning, everyone.

[0:16](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=16s) Uh, welcome to my talk, Building AI Systems That Ship. I'm Nick Nisi, and I work at WorkOS. We've got a booth downstairs. Uh, come check us out and talk to us.

[0:25](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=25s) I would be happy to chat. Uh, but let me start that over. Hi, I'm the bottleneck. Uh, I'm a DX engineer at WorkOS, and I work on 20 plus repos, uh, across eight different languages.

[0:38](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=38s) Uh, it's all of our SDKs and open source things, uh, that we have. And the... It's like AuthKit Next.js, uh, AuthKit React, uh, WorkOS Node, WorkOS Kotlin, WorkOS Ruby, PHP, everywhere.

[0:53](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=53s) So there's a lot to do across a lot of different things. And I'm really good at working on those, and I've gotten really good over the last eight months of working with those via agents.

[1:05](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=65s) So I haven't written a line of code myself in probably eight months. Uh, I've gotten really good at just scaling that with agents and then reviewing what they do and instructing them and getting the work done, uh, faster and better while still maintaining good quality.

[1:21](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=81s) Uh, but there was a big problem. Doing that, uh, with one agent at a time across all of these repos, I'm just constantly context switching over and over and over.

[1:30](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=90s) Uh, and it just gets harder and harder. Uh, and that's okay, but the problem is that for every one of those, there's like this little bit of setup time that I'm doing each time, which is like giving it 10 minutes of my time to like set up and establish the problem.

[1:44](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=104s) Let's look at this GitHub issue. Let's look at this Linear ticket. Let's take a look at this Slack thread and figure out what's going on and see if we can reproduce the issue and then, uh, go.

[1:54](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=114s) So that was a lot of my time just spent dealing with the agent, getting it basically the context that I already have, and then getting it to work on it from there.

[2:03](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=123s) Now, on the other side, I'm also working on products that, uh, we want to build for agents because while I, I said I'm a developer experience engineer, the developer is still the most important, uh, in, in my job.

[2:15](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=135s) But increasingly, the pipeline to get to that developer is through agents. And so I see the agentic experience as being equally as important because that's how we're gonna get in front of the developers.

[2:27](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=147s) So there's two different ways I needed to go AI native and two different directions for that.

[2:34](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=154s) So on the internal side, building that, I started building this project called Case. Uh, this is a harness. Uh, if you've read Ryan Lopopolo's harness engineering, uh, it's that.

[2:44](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=164s) Uh, just kinda took those ideas and started building them. Uh, basically give it a GitHub issue, a PR, uh, a, a Slack thread, a Linear ticket, anything, and I could just point it at it, and it could figure out the context that it needs and go.

[2:59](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=179s) And then it wouldn't stop until it has a PR with evidence that it actually did what I asked it to, or what the problem was, or what the-- fixed what the issue was.

[3:07](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=187s) Uh, but it most importantly, it had to provide that evidence. And it-- this originally started as a Claude skill because, uh, why not? I thought Claude could do, could do anything, and it was working really well.

[3:18](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=198s) But as it got more complex, uh, the context drop became very real. It would just start forgetting things or skipping over tasks. And I would ask Claude, "Why did you do that?"

[3:27](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=207s) It's like, "Oh, yeah, you told me to do that. I decided not to." Not great. So, uh, I rebuilt it on top of pi and using a, a TypeScript state machine to facilitate going through and, and stepping through these agents.

[3:39](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=219s) So it has five different agents in it: an implementer, a verifier, a reviewer, a closer, and a retro agent. And those are important, but they're not the most important thing.

[3:48](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=228s) The most important piece of Case is the gates in between that, and that's what the, the, um, uh, state machine really enforces is the checks in between everything. So when we implement something, we can't move on to the reviewer until the verifier verifies it.

[4:05](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=245s) And once the r- the reviewer reviews it, if there's any issues, it has to send it back to the implementer to do those. Uh, and once all of that's done, the closer can work.

[4:14](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=254s) But the closer can't work until it thinks that it's done, and the closer is there to provide evidence. And then the retrospective is there to analyze the entire performance.

[4:23](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=263s) It looks at the logs of everything that Case did and says, "What could I have done better?" And then it updates its own memory system to ensure that the next time it can skip some steps if it, if it went in circles for a little bit, uh, and it can give itself some hints on where to go

[4:36](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=276s) so that the next time it works in that project, it doesn't hit the same roadblocks. [clears throat]

[4:43](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=283s) Uh, so the next agent doesn't really matter. Um, proving that the work matters. Proving that what happened in each of these states is what matters. And that word there, proving, is the most important piece of that because the agents, they would just lie to me all the time.

[4:58](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=298s) Uh, I would ask it, "Hey, you need to run the test." And this was more when it was a skill, and it would-- I would be like, "Hey, you need to run these tests and make sure that the tests actually pass."

[5:06](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=306s) And one way to do that, uh, was I just had it check for a .case tested file. And if that, that file existed, great, it ran the test perfect.

[5:16](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=316s) Well, it figured it out pretty fast. Claude would just touch that file and be like, "Yep, I ran the tests." Such a junior engineer, I swear. [laughs]

[5:25](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=325s) Um, so I had to figure out a way to prove that. So one way to do that was just to, uh, actually take the test output and SHA-256 that and save that into the Case tested file and then verify cryptographically, yes, you actually ran the tests.

[5:39](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=339s) And really, like the, the main piece there is that I just made it easier to just do the work that I wanted it to do rather than lie about it.

[5:48](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=348s) And that's really the main thing. Um, it stopped lying not because I asked it very nicely. I made it prove it, that it was going to actually do the work each time.

[5:59](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=359s) Now, on-- that was on the inward side. On the outward side with the WorkOS CLI, uh, this is a tool that our customers use, and it can do lots of things, but its kind of headlining feature is that it can install AuthKit for you.

[6:12](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=372s) One of the biggest pain points when we're trying to, you know, ask someone to, to look at our product or they're interested in it is, "Oh, I'd have to go spend some time and get it set up and read the docs and all of that."

[6:22](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=382s) Not anymore. With workos install, it just goes and figures out what project you're in. "Oh, you're in a Next.js project. You're in a TanStack project. You're in a Ruby project.

[6:30](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=390s) I'll figure that out. Oh, you've already got Auth0 set up? I can, uh, easily remove that and put in AuthKit, and we'll be good." And it does it in less than five minutes.

[6:38](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=398s) If you don't have a WorkOS account, it will provision one for you that you can go claim later. So there's zero friction to getting it set up, and that's a really important piece of being, uh, agentically forward in our public-facing persona and how we-- how our customers use us and how, uh, they perceive us.

[6:55](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=415s) But there's problems with that too as I was building it. Uh, it would be overly confident, just like these models always are, and say, "Yep, I did that." One of the, the cases of that was I was trying to, uh, install into a TanStack Start project.

[7:08](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=428s) TanStack Start's relatively new. It's still in RC, and, uh, it's changing constantly. Well, Case-- uh, sorry. The CLI made some changes. It installed it, and it made some changes to a file called start.ts.

[7:20](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=440s) That file is kind of implicit. It has, it has an implicit contract with TanStack. It's, uh, got a-- it has to export certain things, and we kind of messed that up.

[7:28](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=448s) The code looked right to me, it looked right to, uh, Claude, but it did not look right to TanStack Start, so boom, it failed.

[7:38](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=458s) Uh, and so we had to figure out a way to tell it when it failed or make it understand that, and I thought, "Oh, well, we just need some skills," right?

[7:46](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=466s) Skills are the way to do that. So I started teaching it, making these skills, and of course, I thought, "You know what? We have these great docs. I can just take our docs and generate some skills."

[7:56](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=476s) So I generated over 10,000 lines of skills, uh, that were all based on our docs, and I did it in this really elaborate way where it would, like, take sections of our docs and make skills about them, and then it would, like, uh, put a little comment in the skill with the cryptographic hash of the current state

[8:12](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=492s) of that section of the docs. And it basically, if I ran it again and that, uh, that SHA didn't change, don't update the skill. So it wasn't just constantly updating all the time.

[8:20](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=500s) I thought I was being really clever and awesome, uh, and I generated this huge thing, and I even made some evals for it. I started making those, and it would take me 68 minutes to run those scenarios.

[8:30](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=510s) It was just crazy. Uh, and it would fail over and over, and it would have these retries and, and get there eventually, but it was, like, a lot of work, a lot of tokens.

[8:40](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=520s) Um, so I had more tokens. I thought more tokens, great. That's way better. Uh, but it ended up producing worse results, and it was really the measurement there, the evals that were telling me, "Hey, this isn't right."

[8:51](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=531s) So I rewrote it by hand, uh, and instead of focusing on covering comprehensively everything that we have in our docs, I was like, "Oh, I just have to cover some common gotchas for everything."

[9:02](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=542s) So for our entire docs, instead of having 10,000 lines of that, I have 553 lines of gotchas, and these are just, like, the most common things, uh, that came up as I was running these evals over and over and over.

[9:15](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=555s) They ran faster, way smaller, uh, in terms of token count, uh, only took six minutes per run, and, uh, I wasn't sending the, the models on these long goose chases by having it, you know, go check a whole bunch of different things.

[9:28](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=568s) It would stay focused on things. Uh, and so by deleting 95% of that, the performance of it actually went up, and I really only knew that because I measured it.

[9:39](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=579s) So looking at that, I, like, had one skill in particular that I could see, and when I ran it with that skill, and I, uh, I gave it a task and said, "Hey, load this skill and then do this task," it got it correct 77% of the time.

[9:51](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=591s) But if I asked it to do the same task without loading the skill, it was correct 97% of the time. So I was actively making it worse, and I only knew about that because I was measuring it.

[10:01](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=601s) And so evals are super important when you're working with this non-deterministic code. Uh, Claude makes it really easy now. They have, like, evals, uh, a Claude, a Claude skill skill that will do evals for you.

[10:14](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=614s) Uh, and it'll even set up-- It'll create, like, an HTML output of that and show you, like, side by side, "I ran a bunch like this and a bunch without the skill, and here's the results."

[10:22](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=622s) Use that measure and see where you're actually falling apart because I thought I was making things a lot better by having a whole bunch of code. I just needed to trust that the, the model already knew how to code, and I just had to kinda gently nudge it in the right direction in some cases.

[10:40](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=640s) So what did I actually learn from both of these systems? Uh, basically, you want to enforce things. Don't instruct. Uh, the model can lie about it. It can decide not to pull thing to-- not to do certain things because either it forgot about it, uh, it got distracted with other things.

[10:56](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=656s) Uh, but if you actually set up a pipeline where it's-- has to enforce itself and prove to you that it did what you asked it to do, then you're gonna have a better time for sure, and oftentimes with a lot less tokens.

[11:09](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=669s) Uh, you wanna guide the model. Don't prescribe it. So don't just give it, like, "Hey, here's a summary of all of my docs with, like, a whole bunch of information."

[11:16](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=676s) You want to just guide it, "Hey, when you're working in, uh, Next.js, uh, and you're in the proxy, you want to do this. If you're not in the proxy, you can't call redirects."

[11:25](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=685s) That's a really big one that constantly comes up over and over and over. Uh, it would just put those everywhere. And so guide it, but, uh, don't prescribe to it.

[11:35](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=695s) And then, of course, measure. Don't presume, uh, don't assume that it works. Uh, just trust, uh, that it has a-

[11:44](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=704s) Trust is a pass rate, a hash, a delta score, anything like that, so that you can prove to it. One of the things that Case does at the end, uh, as part of its reviewer, uh, script...

[11:55](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=715s) I still read all of the code that it generates, uh, to make sure that it's actually, like, code that I would be proud of shipping. But I'm not even gonna waste my time looking at that code until it's proved to me that it did whatever I asked in a non-code way.

[12:07](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=727s) And so the main way for that is, like, if it's working on a UI bug, I want it to use the Playwright CLI and record a video of itself doing something before, and then doing it after the fix, and showing me, "Hey, now it's fixed.

[12:18](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=738s) It's working." And if it can prove that to me in those videos that it attaches to the PR, I'm way more inclined to look at that PR and say, "Yeah, okay, we can just, you know, fix some of the, the weird things that it did, but it did do the work correctly."

[12:30](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=750s) And I'm way more incentivized to waste my time and become that bottleneck again for that. If not, uh, I just ask it to do it again. [clears throat]

[12:41](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=761s) So every failure, uh, became data for the next run. This is another important thing, is when things failed... And this is, this goes back to that harness engineering thing, like, uh, if you are working on a harness and it is making mistakes, don't go fix the mistakes that it made.

[12:56](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=776s) Fix the harness so that it can fix the mistakes. Um, and Ryan Lopopolo, I don't, I don't, I didn't see his talk, uh, here, but, uh, I saw a, a talk on Zoom, and he talked about how their team would never work on the code itself.

[13:10](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=790s) They would only work on the harness to fix the code itself. And I really took that to heart with Case. So I only work on Case itself to make sure that it's doing what I want.

[13:19](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=799s) Uh, and if it fails, then we do it again, and that becomes part of its memory. And that's the other big piece of it, is that as Case is running, the final piece of it is this retrospective agent, and all it does is it looks at what it did, and it goes in and looks at, like, the,

[13:33](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=813s) the Claude and Codex transcripts, uh, like the JSONL files, and it pulls out information. "Hey, was I running a lot of tools at the same time? Did I run the same tool request three times in a row without any changes to anything?

[13:47](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=827s) Was I, like, getting in a doom loop there?" Like, trying to identify those things, and see what it can do better. And then internally, Case keeps a whole bunch of memory files as Markdown files, and it just understands like, okay, in ge- I have a general memory file.

[14:00](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=840s) If I'm working in Next.js, I have a Next.js memory file, a TanStack Start memory file, et cetera. And it figures out where to put information about that so that it won't make a, a mistake and break the start.ts in TanStack Start again.

[14:13](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=853s) It knows about that because it put it into its memory. And one thing that I wanna add is, like, that AutoDream thing that Claude is now doing where it can kind of prune its memory over time.

[14:21](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=861s) That'll be the next piece that I add to it. Um, but making sure that it can learn from its mistakes, and it can do it automatically, and then you can also provide feedback.

[14:28](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=868s) Have a way for you to provide the feedback to it as well. And then the next time it, you give it a task, it's just gonna be that much better.

[14:34](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=874s) And eventually you're just gonna start trusting it more and more and more.

[14:39](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=879s) And if you're making your product work for agents, uh, there's a couple of important things as well. Uh, figure out what the agents get reliably wrong about your product and focus on that.

[14:49](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=889s) Don't focus on the product as a whole because it probably knows a lot about it, a lot more than you think about it. You write do- write down, write down those gotchas.

[14:57](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=897s) Uh, create skills around those. Uh, you can create tutorials too, uh, but don't rely on that. The models can read the tutorials and, and learn from that. Um, but just remember that the models know how to code.

[15:09](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=909s) They just need to know the intricacies of your product and where the landmines are in that.

[15:14](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=914s) And of course, measure what you're shipping. Um, you wanna understand where the model is failing for your particular product, and make sure that you focus on that. And the only way that you can do that is through things like evals.

[15:27](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=927s) Otherwise you just might be adding noise and sending the model on wild goose chases.

[15:33](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=933s) Uh, and think about the consumers in the way that you think about, uh, developers. Like, think about those agents, uh, in the same way that you think about developers.

[15:40](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=940s) What do they wanna know? How can I make things better for them? Do I have a lot of JavaScript loading on my page after the fact that's adding a whole bunch of context that maybe is not getting added when whatever, uh, process they use to go pull, uh, and summarize the information on your page?

[15:55](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=955s) Uh, is that getting lost to them? Make sure that it's not.

[15:59](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=959s) Mm, and if you're making agents work for you, like in, uh, the case of Case, um, you replace your trust with evidence. Never trust it. Always make it prove to you that it did something.

[16:11](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=971s) Um, if it ran the test, make it prove it. If it, uh, fixed a UI bug, it has to show it to you. Uh, otherwise don't waste your time on it.

[16:20](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=980s) Uh, and enforce that with, with code, uh, not prompts. So this is why I s- I switched it to pi and used a state machine to force it, because I have full control over that state machine, and it's outside of the pi or Claude deciding, "Uh, should I do this or not?"

[16:34](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=994s) No, you have to do it. I enforce that through that loop.

[16:39](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=999s) And then every failure becomes, uh, a system bug. Each time it messes up on something, that's a bug in the harness. Go fix the harness.

[16:47](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=1007s) So really, um, the agent just, uh... You, you wanna build the environment that the ag- that you can work with the agent in, uh, and focus on that. Um, the practices that we have haven't really changed.

[17:01](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=1021s) Uh, our job hasn't really changed. Uh, we've just kind of abstracted it a little bit. Uh, your job was never really about writing code. It was always about building these systems, and now we just have a better abstraction to understand that.

[17:14](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=1034s) Uh, so take that into account and, um, and go forward from there. Uh, so that's the talk. Uh, thank you, and I'd be happy to answer any questions with the time I have left. [audience applauding] [upbeat electronic music]
