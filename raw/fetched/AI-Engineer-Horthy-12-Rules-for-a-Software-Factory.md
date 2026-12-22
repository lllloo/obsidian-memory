---
title: "12 Rules for a Software Factory That Doesn't Ship Slop — Dex Horthy, Factory"
description: Dex Horthy 用 Slop Code Bench 與 PR 流程說明軟體工廠如何自動化實作、提早攔下問題並決定人審位置
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/-NFMsM2y0Vk-12-rules-software-factory-that-doesnt-ship
published: 2026-11-24
tags:
  - coding-agent
  - testing
---

> [影片](https://www.youtube.com/watch?v=-NFMsM2y0Vk)，上架日以台灣時間計。場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。AI Engineer 官方閱讀頁由 defuddle 轉存，導言從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-4a1d9f4b61ca9e15bfa6&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

A coding agent can pass today’s tests and leave tomorrow’s feature harder to build. Dex Horthy uses Slop Code Bench and a familiar pull request workflow to explain how teams can automate implementation, catch problems earlier, and decide where human review still matters.

![](https://i.ytimg.com/vi/-NFMsM2y0Vk/hqdefault.jpg)

## Slide chapters

40 slide and demo groups · Timestamps are approximate.

![Large white text on a blue-gray background reads “last summer factories were all the hype.”](https://assets.ai.engineer/sites/aiecode2025/sha256/815daabbdb3d6ceb028a5d480cf9b62dd10cb07af2b67dbba60363f54ddeb6e9.webp)

Last Summer’s Software Factory Hype 0:49 Amid last summer’s software factory hype, Horthy argued in June that engineers should still read the code. Models, he points out, tend to focus on getting the tests to pass.

![A “Read the Code!” talk thumbnail appears beside text saying the speaker is still a big fan of software factories.](https://assets.ai.engineer/sites/aiecode2025/sha256/ac1635284d4475c576d5132f76f93577e31b49caeaf6ca425a233dc3c3eafe45.webp)

Revisiting “Why Software Factories Fail” 2:02 Dex Horthy brings back his “Read the Code!” thumbnail and says he’s still a fan of software factories. He meant to flag choices that can make a factory fail.

![Large white text on a blue-gray background reads “software factories” is just good engineering.](https://assets.ai.engineer/sites/aiecode2025/sha256/ad071216a3f75169b460313d315231c7680ac8d80501b3c5531e458cd3312883.webp)

Software Factories Are Good Engineering 2:11 Dex Horthy describes the software factory mindset as standardizing engineering practices teams have used for years.

![A workflow diagram runs from issue tracking and implementation through a pull request, CI/CD checks, human testing and review, and production rollout. A blue arrow loops from the pull request back to implementation.](https://assets.ai.engineer/sites/aiecode2025/sha256/006d5c85695a7270db4caf0e3c414cbc9f87fefd4c0811481b0923bc647c0c95.webp)

A Software Factory Circa 2022 3:28 Engineers take work from an issue queue and open a pull request. If CI checks, human testing, or review find a problem, the change goes back for fixes. The team rolls ready changes into production with canaries and feature flags.

![Agentic software factory diagram with a thick purple arrow pointing from the monitoring and incident area toward the work queue.](https://assets.ai.engineer/sites/aiecode2025/sha256/79258f431c95a45874509f2343becbffb14f0febb006b3c32d6a00a70c0cb8a7.webp)

Route Incidents into the Factory 4:21 Horthy proposes routing production incidents from monitoring into the factory’s work queue so the on-call engineer can see a pull request with a proposed fix when paged.

![Factory diagram with red outlines around CI/CD checks, agentic code review, and agentic regression testing. Red arrows point back toward orchestration and the sandbox.](https://assets.ai.engineer/sites/aiecode2025/sha256/3c2d4c0d32c3f85e9226809414e20093e65413ec2950388d391c106e56c412d1.webp)

Backpressure in the Agentic Software Factory 4:55 CI/CD checks feed back into orchestration. Agentic code review and regression testing feed back into the sandbox. Agents can use that feedback to improve a change before human review.

![A dark slide says that agents help and much of what makes factories good has been around for decades. The words “good” and “decades” are highlighted.](https://assets.ai.engineer/sites/aiecode2025/sha256/bfbbb3a3729fb4ad99882f50d72e9256ac3c0400be8f3d31e9f1c563f864e68b.webp)

Agents Help 5:11 Dex Horthy wants agents to refine their work on their own and raise build quality. Much of what makes software factories work well, he says, comes from practices that have been around for decades.

![A dark slide titled “Just Like Context Engineering” with the line “We’ll distill out” centered underneath.](https://assets.ai.engineer/sites/aiecode2025/sha256/9e23689640debb6637e19c1fb36b5c6ae1c2ed4275c0758804b659fe084fc6c4.webp)

Just Like Context Engineering 5:24 Horthy recalls trying to distill what lasts in agent design from ideas like RAG, memory, state, and history. He now wants to do the same for software factories.

![A blue-gray slide with large white text reading “I’m also going to talk about slop.”](https://assets.ai.engineer/sites/aiecode2025/sha256/3b113a82d3c7dbc828f811387b38bfa9e4664349c24e65eba2ea119b9e5de2eb.webp)

I’m Also Going to Talk About Slop 5:42 Dex Horthy is about to walk through 12 practices for software factories. He’ll return to slop later with a project he’s been working on with swyx and other speakers.

![Large blue text on a dark slide reads “1. Loops = Forward Pressure + Backpressure.”](https://assets.ai.engineer/sites/aiecode2025/sha256/2a0db39eb8094af5916bcfbe082bb67ffeaa4148a952e9f0e0600fba6076d50b.webp)

1\. Loops = Forward Pressure + Backpressure 6:02 In Horthy’s coding loop, forward pressure starts work automatically and backpressure gets the easy fixes done before a human sees the result.

![The slide says unattended models struggle to maintain or improve codebase quality over time. The word “unattended” is highlighted in blue.](https://assets.ai.engineer/sites/aiecode2025/sha256/beab0c60efd4bb974961280f267e0bc45bf7daaa6f840f8564c6f45951197b8e.webp)

2\. Know your enemy 6:34 Agents have gotten good at solving one-off problems. Horthy urges developers to read the code if it needs to stay maintainable in three or six months, since unattended models struggle to maintain or improve codebase quality.

![A hand-drawn comparison shows a much longer 2026 arrow for solving one-off problems and a slightly longer 2026 arrow for improving codebase quality.](https://assets.ai.engineer/sites/aiecode2025/sha256/e18e70b3224d2ce62022831b38c43a2b68fdfdd148473b3ba5b1c9d261f735d2.webp)

One-off problem solving and codebase quality in 2025 and 2026 6:57 Horthy sketches a big jump from 2025 to 2026 in how well agents solve one-off problems and a small gain in how well they improve codebases. He cautions that hands-off feature work may do little for code quality over time.

![A three-stage diagram shows a Python code search tool gaining language support and more features as its code grows and the solution becomes unmaintainable.](https://assets.ai.engineer/sites/aiecode2025/sha256/50298cbf1d63f41ff9136237a3e21414ff920c3c97b097cbf37c304b592baf7d.webp)

How changing requirements degrade a codebase 7:13 A Python code search tool gains JavaScript and C++ support, then more features. The same two files grow as the solution becomes unmaintainable, illustrating how the benchmark tests a model’s ability to evolve a codebase over time.

![A horizontal dot plot compares round-two and prior-run models across ten code quality metrics, including maximum cyclomatic complexity, code duplication and maximum nesting depth.](https://assets.ai.engineer/sites/aiecode2025/sha256/a8ed53b6b6ac9af9bac898f4059560f3006a4970cd41b7bcb949a0f456c619b0.webp)

Code quality benchmark across model runs 7:53 Across the two model runs, maximum cyclomatic complexity has the widest spread on the plot, followed by code duplication. Kimi K3 (Baseten) sits farthest right on both rows.

![An article screenshot traces code-quality problems through three stages: problems in generated code, structure eroding through revisions, and models rewriting libraries they could reuse.](https://assets.ai.engineer/sites/aiecode2025/sha256/8daccf7d241a556ec9f06ec90c224c02dc41fb92bbc1a1371416bec96feb9771.webp)

Slop Is Moving Up the Stack 8:06 In Gabriel Orlanski’s article, code-level flaws are mostly fixed and models are getting better at preserving structure as specs change. His main concern now is that models rewrite libraries they could reuse.

![Side-by-side Claude code excerpts highlight a function returning value-and-error tuples in the earlier version and raising exceptions when a metadata fetch fails in the later version.](https://assets.ai.engineer/sites/aiecode2025/sha256/37e8a9cc7e273c3393c3fd04e52126745c7a17c271b6a8cebe2c74312396145f.webp)

From Error Tuples to Exceptions in Python 8:20 Both Claude and GPT moved away from returning (value, error) pairs. In the Claude example, Opus 4.7 returns an error string alongside None, while Opus 5.5 XHigh raises MvaultError for HTTP failures, network errors and invalid JSON.

![A slide about Claude and GLM highlights two Python 2 idioms in an Opus code excerpt: explicit inheritance from object and percent-style string formatting.](https://assets.ai.engineer/sites/aiecode2025/sha256/80b1f59a35f4f607b08d37ce0ffc2109cffc6257ece8b01660d92e38a4648449.webp)

Python 2 Idioms in Generated Python 3 8:43 Horthy spots two Python 2 habits in Claude and GLM’s Python 3 code: inheriting from object and formatting strings with %. Opus 5.5 XHigh favored % in 20 of 36 problems, up from 0 for Opus 4.6 and 3 for 4.7.

![A guidance excerpt describes how Claude Fable 5.2 handled duplicated code and nearby issues in small coding tasks. A boxed example prompt tells the model it owns the codebase and will continue building on it.](https://assets.ai.engineer/sites/aiecode2025/sha256/c0ef9d09be8f9c3f84f6d712d310765449eabf318280688aa25e56187ee55504.webp)

Say Who Owns the Code 9:00 In Anthropic’s tests on small coding tasks, Claude Fable 5.2 often merged duplicate code and made related fixes unprompted when told it owned the codebase. Horthy’s own benchmark was still running.

![A dark slide titled “2. Know your enemy” says unattended models struggle to maintain or improve codebase quality over time.](https://assets.ai.engineer/sites/aiecode2025/sha256/8c65f93c0d12269ea555361be88039c073b24e94dfa718346731944d8f509526.webp)

2\. Know Your Enemy 9:21 Unattended models struggle to maintain or improve code quality over time. For long-lived codebases, Horthy recommends planning before building so the team keeps its understanding of the system and the code.

![A workflow diagram links planning, implementation, testing, pull-request review, and deployment, with feedback through monitoring and user requests. Build and review are each labeled as taking hours or days.](https://assets.ai.engineer/sites/aiecode2025/sha256/71920502db8093bd9b0bcdf9f2645cf5ec872705cb784ebee5a8b426c1a3717f.webp)

A Software Factory Circa 2022 9:49 A pull request could send work back to the builder, while user requests and production incidents fed back into the team’s priorities. With builds and reviews each taking hours or days, teams used architecture reviews and sprint planning to reduce rework.

![Dark title slide reading “4. Don’t Over-Plan” with the subtitle “Seek leverage.”](https://assets.ai.engineer/sites/aiecode2025/sha256/2294a12526263cadd0bd4074842f62d4f48980cdb83624facb32c5f43fbd3ffc.webp)

4\. Don’t Over-Plan 10:07 For a small change, Horthy would try a two-sentence prompt and risk a couple of follow-ups. A five-hour spec might reduce the odds of rework but still take longer than fixing the first attempt.

![Three points illustrate a 50% chance of rework at 2 minutes, 10% at 5 hours, and roughly 0% at 20 hours, where the chart labels the approach as writing all the code by hand.](https://assets.ai.engineer/sites/aiecode2025/sha256/fb6d588d58006ed341aa36730f6d9f67da0a4f33d48634822734f15de972a545.webp)

Chance of Rework vs. Upfront Effort 10:28 In Horthy’s example, a 2-minute prompt has a 50% chance of rework, a 5-hour spec 10%, and 20 hours of hand coding roughly 0% from agent mistakes. How much time to invest depends on how hard the fix would be.

![A descending curve illustrates expected pain, defined as the probability of needing a change multiplied by how painful that change would be. An arrow marks the steep early drop and says roughly 80% of the expected pain goes away up front.](https://assets.ai.engineer/sites/aiecode2025/sha256/a0f6301d6d03f47dc657c50594a54d3bc5b6f2d74b83c0195e016f68b1548571.webp)

Expected Pain vs. Upfront Effort 10:54 In Horthy’s sketch, expected pain falls from 50% at 2 minutes of upfront work to 10% at 5 hours, an 80% drop, then levels off. He prioritizes database schemas during planning because they’re harder to change later than button colors.

![A slide displays the command to install the Show Me skill and lists 37.3K installs and 5.7K GitHub stars.](https://assets.ai.engineer/sites/aiecode2025/sha256/f676126d7d3119fd434d1a36655aedd665454cd65a2712c7020197cbd0c5bf66.webp)

Installing the Show Me Skill 11:15 Horthy’s Show Me skill gives agents a way to communicate visually with HTML mockups, tables, and charts. The slide shows how to install it from humanlayer/skills.

![A dark section slide reads “7. Fight Slop with Deterministic Tools.” The presenter raises a hand in the lower-left inset.](https://assets.ai.engineer/sites/aiecode2025/sha256/01364b1095c98a358c6cac2fe6c5829b0b4b4bdb58dcc617a6b0f2ce0bbf05e3.webp)

7\. Fight Slop with Deterministic Tools 11:37 Horthy recommends giving coding agents repeatable checks for code quality. For TypeScript, he points to Anti-Slop’s roughly 100 rules and Factory’s ESLint plugin.

![A repository README describes Factory’s open-source ESLint plugin and how custom lint rules guide AI coding agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/6f949ac48d8fae620da791690c0cb9267052f8e2e3bcb1e6b6023d59561d5cae.webp)

Factory-AI/eslint-plugin 11:56 Factory open-sourced a more generic version of its internal ESLint plugin to show how custom lint rules guide coding agents. The README says AI generated all the code in the repository.

![The slide lists vibe coding, prototypes, side projects, and feature flags as uses for quick, rough code.](https://assets.ai.engineer/sites/aiecode2025/sha256/f01d19a864eb54488c897ffc337f89eeec36fea7907ec8cacabbd96d55a340ad.webp)

8\. Slop is a Tool 12:11 A rough prototype behind a feature flag lets you find out whether people even want the feature before you spend time polishing the code. Horthy makes a similar case for vibe coding and side projects.

![The slide encourages letting models experiment and lists PostHog, Statsig, and LD as example tools.](https://assets.ai.engineer/sites/aiecode2025/sha256/166a97d59a6b3ee67d35b3a320f46d4def7b53a1dbb988f6b1f5da5f1cebe95e.webp)

9\. Let Models Experiment 12:30 Horthy suggests giving models access to feature flags through PostHog, Statsig or LaunchDarkly so they can try a change, see whether it performs better and decide what to keep.

![Four panels trace the move from emailed Git patches to centralized commits, then show how an AI-native forge brings plans, specs, prompts, designs, and sessions together with code changes.](https://assets.ai.engineer/sites/aiecode2025/sha256/0eb04acf474eca9ef71b34d2f4c7b330d28a45fe76d0c4dca3b085cbcb14ac84.webp)

The Forge Lifecycle 13:15 GitHub brought Git patches out of mailing lists and centralized commit management. Horthy wants an AI-native forge to do the same for specs, plans, prompts, designs and agent sessions, so you can trace the decisions behind a code change.

![An eight-layer architecture diagram runs from models and compute to team-owned repositories, skills, automations, and quality gates. Orchestration is highlighted, and a side panel shows governance across all layers.](https://assets.ai.engineer/sites/aiecode2025/sha256/1ee4a2d9dc059e067251430d7dda4808b7b3f627820cc5f83833c9dec30cecd3.webp)

Software Factory Building Blocks 13:52 Orchestration sits above the agent harness, coordinating fleets of agents, automations and engineer–agent sessions. Governance spans all eight layers, but teams still define their own quality gates because they know how to test their code.

![Dark slide describes software factories as a way of thinking about work and highlights the phrases “building blocks” and “a way of thinking.”](https://assets.ai.engineer/sites/aiecode2025/sha256/6c1fc328f208caa3b1b6c40f054d4217913144a1431eca6742605a9daec14f69.webp)

Software Factories as a Way of Working 14:14 You can buy the building blocks of a software factory. Horthy draws the line at verification: your team still has to decide what counts as working software and how to test for it.

![Dark slide calls for human involvement in stewarding the factory and product, then says the issue extends beyond software. “Diligent steward” appears in blue and “software” in orange.](https://assets.ai.engineer/sites/aiecode2025/sha256/a9de7f7e2af7ba2cda0b8ba808ca0eb4a128bad90a2077adb7e563abc3a78206.webp)

Human Stewardship Beyond Software 14:30 A software factory should help people get more out of their time. Horthy argues that people remain responsible for both the process they automate and the product it produces, a standard he extends beyond software.

![Blue-gray slide with large white text reading “Made in Collab with everyone here.”](https://assets.ai.engineer/sites/aiecode2025/sha256/7fc6a9d6da5c8ed32bafd304c028a3dbbffa10fa007bddecd8e407b61345072a.webp)

Made in Collab with Everyone Here 14:46 Horthy credits both Code Summit attendees and speakers with helping write the Anti-Slop Manifesto and invites the audience to read it and take part.

![Blue-gray section card with the centered heading “We Value:” above a blank body.](https://assets.ai.engineer/sites/aiecode2025/sha256/cfeec6dcc6b4595f633841b58e1260916267a710344b9cc9e3a5274176c6ba4a.webp)

We Value 15:03 Horthy introduces the Anti-Slop Manifesto’s priorities: outcomes over outputs, understanding over speed, and your own thinking over the model’s first draft. The goal is better work, not just easier work.

![White slide defines slop as work that takes less effort to produce than the audience is asked to spend understanding it. The opening clause is bold.](https://assets.ai.engineer/sites/aiecode2025/sha256/30840bae72edcd4de7c4e71542aecb0fe2f42190c89552f9523ef5be10398744.webp)

What Counts as Slop 15:44 Horthy defines slop by who does the work: the reader spends more effort understanding it than the author spent producing it. Using AI alone doesn’t qualify. The problem is handing off its output without taking responsibility for quality or the reader’s experience.

![White slide with the bold headline “AI cannot replace human judgement” and an empty body.](https://assets.ai.engineer/sites/aiecode2025/sha256/5a6ba03cd4caf4ba1029e389e0cdcbe131cefd0ed946a3dceab9e5e82fdd76b8.webp)

AI Cannot Replace Human Judgement 15:58 Horthy argues that AI amplifies human judgment, including poor judgment. The cost of producing a 1,000-line PR or a 10-page doc is approaching zero, but the effort required to review it stays roughly constant.

![Slide says companies are pushing their people to redefine what is humanly possible.](https://assets.ai.engineer/sites/aiecode2025/sha256/f814b0f5a46da061c985d454999c2263dafc54fea087250a6a32ee619ab2c2f6.webp)

A lot of slop comes from pressure 16:36 Horthy puts some of the blame on companies pushing employees to produce more than they thought humanly possible. He also points to two ways slop spreads: repeatedly working around problems and using tools that favor adding over removing.

![Slide says that as slop spreads through a team, the team loses the will to fight it and communication and quality worsen over time.](https://assets.ai.engineer/sites/aiecode2025/sha256/540a68f6888fa2f80bb4dd7cea6d3499181361cb8908d7264378a569af4a8e18.webp)

The more slop flying around a team 16:54 Slop compounds in two ways: the next agent copies what it finds in the team’s knowledge base, chat and code, while teammates grow less willing to clean it up. Horthy argues that both communication and quality deteriorate over time.

![Under a heading about unreviewed output, the slide describes one-shot prompts and vibe coding as high-leverage tools.](https://assets.ai.engineer/sites/aiecode2025/sha256/8e062ba6e498eccf67c15f51b995a56b8a63655e2b747d452639f6588c474c94.webp)

When unreviewed output can be useful 18:56 One-shot prompts and vibe coding can save time without every line getting reviewed. Horthy argues that the stakes should determine how much to review, and that slop becomes a problem when it undermines product quality or maintainability.

![Dark slide invites viewers to read and sign the manifesto and displays slopmanifesto.com in large, underlined cyan text.](https://assets.ai.engineer/sites/aiecode2025/sha256/a586c5d5b455db88ccd84e7f6bff66709f04f44472dec7438c792cef7d8f8691.webp)

Read & Sign the Manifesto 19:43 Horthy invites developers to read and sign the manifesto at slopmanifesto.com. Its principles spell out the human role in using AI safely and responsibly to create value for others.

At a glance

### Ideas worth remembering

- Automating intake changes how fast work arrives. Pair it with checks the agent can run and act on so routine fixes happen before a person reviews the result.
- A checkpoint benchmark asks whether today’s implementation leaves room for tomorrow’s requirement. The overall score and the code’s complexity, size, and interfaces answer different questions.
- Prioritize human review by how likely the work is to need changes and how costly those changes would be later. That can mean scrutinizing a hard-to-reverse schema before implementation, checking a result before release, or fixing a draft before a coworker reads it.

01 [0:12 ↗](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=12s)

### Passing today’s tests leaves tomorrow’s code

Getting the tests to pass gives a coding agent a clear target. It can hit that target and leave behind an abstraction that makes the next feature harder to add. Dex Horthy, whose team at HumanLayer had just joined Factory, had previously made the case for reading agent-written code on that intuition. This time he brought a result from Slop Code Bench, a benchmark that asks models to evolve a codebase across successive checkpoints. The best score he cited was about 16%. [1:24](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=84s)

A [Faros study](https://www.faros.ai/blog/ai-acceleration-whiplash-takeaways) Horthy cites reported a 31.3% increase in pull requests merged without review as AI adoption rose, along with longer and more numerous comments, more incidents per pull request, and more bugs per developer. The talk leaves the study’s sample and comparison baseline unspecified. For a software factory, the practical question is how review and testing keep pace when changes get cheaper to produce. [1:35](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=95s)

02 [2:11 ↗](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=131s)

### What starts the work and what sends it back

![A workflow diagram runs from issue tracking and implementation through a pull request, CI/CD checks, human testing and review, and production rollout. A blue arrow loops from the pull request back to implementation.](https://ai.engineer/api/talk-essay-media/006d5c85695a7270db4caf0e3c414cbc9f87fefd4c0811481b0923bc647c0c95)

Engineers take work from an issue queue and open a pull request. If CI checks, human testing, or review find a problem, the change goes back for fixes. The team rolls ready changes into production with canaries and feature flags.

A software factory standardizes a workflow that predates coding agents. Engineers and product managers decide what to build and record it in a tracker. Someone picks up an item, implements it, runs tests, and opens a pull request. A reviewer can try the change locally while continuous integration runs tests and linters. If the change needs work, it goes back for fixes. When it’s ready, canaries, staged rollouts, and feature flags control how it reaches users.

Users report breakage and ask for features, giving the team new work. When a customer is the first to catch a 3 a.m. failure, the team adds monitoring so the next failure can page an engineer sooner. Put an agent in the implementation step and those signals can also start work automatically. Horthy calls that **forward pressure**. A feature request could go straight to the factory. An incident could start work on a proposed fix, giving the on-call engineer a pull request to assess alongside the stack trace.

**Back pressure** gives the agent feedback it can act on before a human spends time on the change. Implementation can take minutes or hours while review and testing still take hours or days. Agent reviewers and agent-run tests can catch problems alongside CI and linters. Formal verification can help where the team can specify a property to prove. A feature from the tracker and a patch proposed during an incident can take the same path through review. The findings determine whether the change needs another pass or is ready for rollout.

### Which events start work, and what happens after review?

**Tracked item** Intake — The team records work it wants to build.

**Feature request** Intake — A request can go straight to the factory.

**Production incident** Intake — An incident can trigger work on a proposed fix.

**Agent implementation** The agent builds or revises the change.

**Pull request review and checks** Reviewers and automated checks assess the proposed change.

**Controlled rollout** Canaries, staged rollouts, or feature flags control exposure.

Three paths can start implementation. Once a pull request opens, review can send the change back for fixes or let a ready change proceed to rollout.

Read the diagram as text
- **Tracked item.** Intake — The team records work it wants to build.
- **Feature request.** Intake — A request can go straight to the factory.
- **Production incident.** Intake — An incident can trigger work on a proposed fix.
- **Agent implementation.** The agent builds or revises the change.
- **Pull request review and checks.** Reviewers and automated checks assess the proposed change.
- **Controlled rollout.** Canaries, staged rollouts, or feature flags control exposure.
- Tracked item → Agent implementation: Pick up work.
- Feature request → Agent implementation: Can start feature work.
- Production incident → Agent implementation: Can start work on a fix.
- Agent implementation → Pull request review and checks: Open a pull request.
- Pull request review and checks → Agent implementation: Return problems for fixes.
- Pull request review and checks → Controlled rollout: Proceed when ready.

[2:14](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=134s) [2:16](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=136s)

03 [6:24 ↗](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=384s)

### Slop Code Bench makes earlier decisions carry forward

![A guidance excerpt describes how Claude Fable 5.2 handled duplicated code and nearby issues in small coding tasks. A boxed example prompt tells the model it owns the codebase and will continue building on it.](https://ai.engineer/api/talk-essay-media/c0ef9d09be8f9c3f84f6d712d310765449eabf318280688aa25e56187ee55504)

In Anthropic’s small coding tests, telling Claude Fable 5.2 it owned the codebase often led it to merge duplicate code. It sometimes made related fixes unprompted. Horthy’s own benchmark was still running.

An agent can clean up a codebase when someone understands what’s there and can point it toward a change. Slop Code Bench asks what happens when the agent gets a series of requirements at successive checkpoints. Each new requirement lands on the code left by the previous one. Given the whole problem up front, the agent can design around all the requirements it already knows. In a checkpoint sequence, a new feature can expose a bad abstraction. The implementation then has to absorb the feature using that abstraction, centralize the logic, or remove the abstraction and make room for a better design.

What can you inspect beyond the overall score? Cyclomatic complexity counts independent paths through code. The share of high-complexity functions shows how widespread that branching is, while lines per symbol captures the size of individual code units. Slop Code Bench has 200 custom rules. Fifty draw on established practices, and many of the others came from comparing model-written code with pre-AI repositories. The benchmark also tests library and interface design. The reported headline score comes without a breakdown of how the checkpoints and quality measures contribute to it. [7:45](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=465s)

Two Python habits moved in different directions.

- **Error handling.** Models had learned to raise exceptions in situations where they used to return tuples. With a return value such as `(value, error)`, each caller has to inspect what came back. An exception lets the caller handle the failure with `try` and `except` or let it propagate.
- **String formatting.** Some flagged patterns had become more common than they were in models from about six months earlier. Horthy singled out **Claude** and **GLM** for reaching for `%s` formatting in Python 3 where he wanted f-strings.

One prompting suggestion was to tell **Fable** that it owns the codebase, on the theory that it might keep the code cleaner. Horthy had yet to test that suggestion, and benchmarking was underway during the talk. For software a team expects to maintain for months or years, his advice was to keep enough knowledge of the system to steer the cleanup it needs.

04 [9:27 ↗](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=567s)

### Plan around the cost of changing your mind

Architecture review and sprint planning give teams a chance to catch disagreements before implementation. The same calculation applies when an agent writes the code. Agreeing on what to build and how it fits the system can save another round of implementation, testing, and review. Faster generation makes one part of that round cheaper. You can still spend hours or days finding out whether you built the right thing.

Planning time counts, too. Horthy remembers spending six hours on a spec and wondering whether he could have just tried the change. For a small task, a two-sentence prompt and a couple of follow-ups may be enough. In his hypothetical comparison, even a five-hour spec can leave some revision after the build. Spending 20 hours writing the code by hand removes the chance of rework caused by an agent’s choices. Ordinary human mistakes are still possible.

Horthy calls the rule of thumb “expected pain.” Multiply the chance a decision will need to change by how hard it would be to change. You can revisit a button color once you see it. Changing a database schema later is much harder, so it deserves more scrutiny before the build.

[9:27](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=567s) [9:29](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=569s)

05 [11:02 ↗](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=662s)

### Show people the plan and give agents a way to test the build

- **People reviewing the plan.** Horthy’s `show me` skill produces HTML mockups, tables, and charts. A mockup makes a proposed interface concrete while the team can still change the plan. A table or chart puts options or results in view together.
- **Agents checking the build.** A browser, screenshots, or a video let an agent inspect the interface. With `curl`, it can see a service response. For an iOS app, the agent needs an environment where it can build, run, and test the app. Each attempt then produces something the agent can inspect and use to decide what to change before trying again.

[11:02](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=662s) [11:03](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=663s)

06 [11:37 ↗](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=697s)

### Encode recurring review feedback and give experiments room

A lint rule can flag a recurring code pattern before a reviewer has to point it out by hand. For TypeScript, Horthy points to the Anti-Slop repository, with roughly 100 rules, and to Factory’s ESLint plugin. Python teams can reuse the code-quality rules from Slop Code Bench. Putting those rules where the agent can run them lets it locate and revise a flagged pattern before a person reviews the change.

A rough prototype can answer whether anyone wants a feature before the team spends time polishing it. A feature flag controls who gets to try the change. Give an agent access to a flagging system such as PostHog or LaunchDarkly, and it can try an option, see how it performs, and use the result to inform what stays in the product.

Past agent sessions can also inform evaluations. For example, a team could turn a failure from an earlier session into an evaluation case, then see whether later attempts still run into it.

[4:50](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=290s) [4:52](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=292s)

07 [12:42 ↗](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=762s)

### Keep decisions near the code and define what correct means

GitHub gave teams a shared place for patches they once sent around by email. Agent work can bring back the manual relay. One engineer copies an answer into Slack. A coworker pastes it into their agent, sends the result back, and the first engineer pastes that result into the original session. Two people spend their time moving context between agents.

Unifying the forge means bringing code, designs, and decisions as close together as possible. A decision worked out in a session or written in Notion or Google Docs should be easy to find from the change it shaped. The next person can recover why the code took its current form.

- **Development environment.** A team can buy virtual machines or bring its own setup with the dependencies and tools its code needs.
- **Agent harness.** A team can adopt a full-featured harness or start with a minimal one and customize how the agent works.
- **Control plane.** This is where people collaborate on sessions and plans, schedule tasks, respond to events, and set rules for how the factory operates.

Where does verification fit among those pieces? A control plane can coordinate the work. The engineers who know each repository supply the checks that say whether the result is correct. In Horthy’s example of an organization with hundreds of engineers and hundreds of repositories, teams can share the infrastructure that runs the checks. The knowledge of which behaviors matter and how to test them still lives with the teams.

[12:42](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=762s) [12:44](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=764s)

08 [14:20 ↗](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=860s)

### The Anti-Slop Manifesto and the cost of attention

Horthy and his collaborators launched the Anti-Slop Manifesto to carry the same ideas beyond software. Its commitments start with “outcomes over outputs.” Preserve understanding as work gets faster, bring your own thinking to the model’s first draft, use AI to improve the work itself, and fix the system that keeps producing poor results. [Read the Anti-Slop Manifesto](https://slopmanifesto.com/).

A thousand-line pull request or a ten-page document can be cheap to generate. Reading it still takes attention. The manifesto calls it slop when the sender spends less effort producing something than they ask the recipient to spend understanding it. That imbalance is easy to create when a team is under pressure to produce more and sends a model’s first pass for someone else to make sense of.

The cost carries into the next task. A workaround left in the code, or a muddled explanation left in chat or the knowledge base, becomes material the next agent can read and copy. A tool inclined to add code may put a second workaround on top of the first. As those artifacts accumulate, people spend more attention deciphering them and have less appetite to push back.

[14:21](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=861s) [14:25](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=865s)

09 [17:01 ↗](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1021s)

### Own the work before you pass it along

The manifesto asks teams to build tools that make human intent easier to express and the resulting work easier to understand. Before implementation, look at the existing code, resources, and prior art to understand the problem. The people who ship the work own its intent, its design choices, and its consequences.

That responsibility applies to a Slack message or email as much as to a pull request. If an agent wrote something you’re about to share, make its role clear, check that the result is good enough for the recipient, and fix any problems before sending it. If you receive a draft that still needs that work, ask the sender kindly to review it first. Horthy has been on both sides of that exchange.

[17:14](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1034s) [17:19](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1039s)

10 [18:17 ↗](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1097s)

### Review where judgment can change the result

As models improve, Horthy says human review may move from much of the code to a plan, a design, or a result. Agent reviewers, linters, and verifiers can narrow what a person needs to inspect. A person still has to judge whether the work fits this problem and these users. Leave that judgment to the model, and you risk getting the same output anyone else could get. Which part a person should review depends on the stakes. [18:20](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1100s)

What shipped? Who uses it? How does it help them? Lines of code, merged pull requests, and agents running in parallel measure activity. A one-shot prototype earns its place if it answers a product question quickly. A change headed for a long-lived codebase deserves closer inspection when a workaround could make the system harder to maintain.

Teams are still learning how much review different changes need. As the tools improve, revisit which decisions a person should inspect before the work reaches the people who use it and the people who inherit it.

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=12s) Hi everybody. Uh I'm Dex. This is 12

[0:15](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=15s) Factor Factories. Uh which started as a

[0:17](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=17s) joke title, but then everyone started

[0:18](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=18s) calling it that. So uh and the war on

[0:20](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=20s) slop. Uh so thank you all for coming.

[0:23](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=23s) Um, I like to yap about coding agents on

[0:27](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=27s) the internet and like a year ago we did

[0:29](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=29s) the whole context engineering thing. Uh,

[0:31](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=31s) a lot of views on YouTube and up until

[0:33](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=33s) about a week ago, uh, I was the CEO and

[0:35](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=35s) co-founder at a company called Human

[0:36](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=36s) Layer, uh, the multiplayer coding agent

[0:38](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=38s) workspace. Uh, and for those of you who

[0:41](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=41s) are blessed to not be, uh, quite as

[0:43](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=43s) terminally online as, uh, some of us may

[0:45](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=45s) be, uh, we are now part of Factory,

[0:47](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=47s) which I'm very excited about and I will

[0:49](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=49s) be touching on during this talk. Uh, but

[0:50](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=50s) I want to get right into it. uh last

[0:52](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=52s) summer was all about this like you know

[0:55](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=55s) 3 months ago it feels like forever

[0:56](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=56s) factories were all the hype um and I

[0:58](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=58s) gave an intuition based talk back in

[0:59](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=59s) June of like we should probably still

[1:01](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=61s) read the code and here's how RL and

[1:03](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=63s) verifiers are working and like exactly

[1:06](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=66s) as um our friends at Google were saying

[1:08](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=68s) you know models really like just solving

[1:09](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=69s) the tests just getting them to pass um I

[1:12](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=72s) now have some data beyond just that

[1:13](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=73s) intuition um there's a benchmark called

[1:15](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=75s) slap code bench which we just released

[1:17](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=77s) actually today uh a bunch of new data on

[1:19](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=79s) uh from the lab at University of

[1:21](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=81s) Wisconsin. Um, but very unsaturated

[1:24](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=84s) benchmark. You know, GPT 5.5 got a 15%,

[1:27](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=87s) Astra, I think, scored 16.3. So, like we

[1:30](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=90s) are getting better at this, but there's

[1:31](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=91s) a lot of a lot of ways to go. I'll talk

[1:33](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=93s) all about that data in a sec. We of

[1:35](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=95s) course have the study from Feros of, you

[1:37](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=97s) know, 30% of PRs merging without review,

[1:39](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=99s) longer comments, more comments, more

[1:41](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=101s) incidents per PR, more bugs per

[1:43](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=103s) developer. Uh, and I I titled this talk,

[1:45](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=105s) I don't I don't think it was quite

[1:46](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=106s) correct. I said, why software factories

[1:48](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=108s) fail? And everyone said, "Oh, Dex is the

[1:50](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=110s) anti-software factory guy. Dex hates

[1:52](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=112s) software factories." I actually love

[1:54](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=114s) software factories. I'm a huge fan. Uh

[1:56](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=116s) the the title was probably more along

[1:58](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=118s) the lines of, you know, there are

[1:59](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=119s) certain things you could do in your

[2:01](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=121s) software factory that would cause it to

[2:03](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=123s) fail. And uh here's what those things

[2:05](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=125s) what I think those things might be. And

[2:07](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=127s) you know, please uh please don't do

[2:08](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=128s) them. Uh maybe the dark factory thing.

[2:11](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=131s) Um but I think the main takeaway here,

[2:13](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=133s) and I think we've heard this from a lot

[2:14](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=134s) of folks, uh is software factories is

[2:16](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=136s) just good engineering. um friend of the

[2:19](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=139s) friend of the friend of the pod friend

[2:20](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=140s) of the conference uh Lauren was talking

[2:22](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=142s) about this yesterday of like a lot of

[2:23](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=143s) this is just stuff we've been doing for

[2:25](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=145s) a long time actually Eno from factory

[2:27](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=147s) had a really the post is much longer but

[2:28](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=148s) it's like the factory mindset is about

[2:30](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=150s) how do we standardize our process not

[2:32](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=152s) just the output um and there's a whole

[2:34](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=154s) bunch of stuff we'll dig into there on

[2:36](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=156s) like how we're thinking about that um

[2:38](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=158s) but I try to kind of make the same point

[2:39](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=159s) right is like your standard software

[2:41](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=161s) factory is going to look something like

[2:43](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=163s) you have some engineers some product

[2:46](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=166s) managers maybe CEO or someone to drive

[2:49](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=169s) the vision and uh those people are going

[2:52](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=172s) to come up with stuff that we want to

[2:53](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=173s) build and they're going to put it in a

[2:55](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=175s) tracker. This is again this is preAI. A

[2:58](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=178s) lot of the things we hear about software

[2:59](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=179s) factories today were around for 30

[3:02](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=182s) years, right? You take stuff off the

[3:03](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=183s) tracker, you build it, you run some unit

[3:05](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=185s) tests, automated tests, maybe you poke

[3:07](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=187s) it locally. When you're ready, you make

[3:08](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=188s) a pull request. At that point, someone

[3:10](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=190s) might pull it down, uh interact with it,

[3:13](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=193s) test it. um your CI is going to run a

[3:15](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=195s) bunch of checks and static llinters and

[3:17](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=197s) like none of this is like that new uh

[3:19](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=199s) and if anything is wrong with it you

[3:20](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=200s) send it back you go fix the problems and

[3:23](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=203s) uh when it's actually ready to go to

[3:25](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=205s) prod we do some canaries and rollouts

[3:28](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=208s) and feature flags and all kinds of fun

[3:29](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=209s) stuff there uh and eventually it makes

[3:32](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=212s) contact with our users and uh I love our

[3:34](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=214s) users I love customers uh but uh they do

[3:37](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=217s) like to complain about things that are

[3:38](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=218s) broken and uh ask for stuff that we

[3:40](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=220s) haven't built yet uh and so that goes

[3:42](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=222s) back to the team uh and at some point

[3:44](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=224s) something breaks at 3 in the morning and

[3:46](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=226s) the customers are the first one to

[3:47](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=227s) figure it out. So we add monitoring so

[3:49](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=229s) that we can wake people up at 3 in the

[3:50](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=230s) morning and they can solve it before

[3:51](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=231s) anybody notices. Uh this is your preAI

[3:54](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=234s) software factory and the basic point is

[3:56](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=236s) like all you need to do to make this

[3:58](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=238s) agentic is replace someone builds the

[4:01](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=241s) thing with an agent builds the thing. Uh

[4:02](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=242s) so you have orchestration. I'm not going

[4:03](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=243s) to go into the details of the sandbox

[4:05](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=245s) and the model and all this stuff. Um but

[4:07](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=247s) you can incrementally build this up by

[4:08](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=248s) adding what I'll call forward pressure.

[4:11](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=251s) What causes work to start? Can we take

[4:13](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=253s) all of the feature requests and just

[4:14](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=254s) route them straight to our factory? Can

[4:16](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=256s) we take all of the incidents that happen

[4:17](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=257s) so that when I get paged at three in the

[4:19](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=259s) morning, I'm looking at a pull request

[4:20](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=260s) that we think is going to solve it, not

[4:22](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=262s) just uh a stack trace about what went

[4:25](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=265s) wrong. Um, so the forward pressure, what

[4:28](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=268s) causes new work to start, uh, and back

[4:30](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=270s) pressure, which is sort of like, okay,

[4:32](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=272s) cool. Now we can build things in minutes

[4:33](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=273s) or hours. Uh, but the review and testing

[4:36](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=276s) still takes hours or days if we're doing

[4:37](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=277s) it in the old way. So we bring in

[4:39](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=279s) agentic code review, agentic testing.

[4:41](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=281s) Anyone doing agent agents code reviewing

[4:43](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=283s) their poll requests?

[4:45](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=285s) Okay, I thought it would be a little bit

[4:47](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=287s) more, but that's pretty good. Y'all are

[4:48](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=288s) y'all are catching up. Um, and then we

[4:50](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=290s) invest heavily into our CI/CD and our

[4:52](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=292s) llinters and our doing like lean checks

[4:55](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=295s) on their code, like formal verification.

[4:57](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=297s) All right, hardcore. I like it. Um, so

[5:00](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=300s) the back pressure, how how do we let

[5:01](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=301s) agents hill climb to a better outcome

[5:03](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=303s) without needing to involve humans? How

[5:05](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=305s) do we just overall increase the quality

[5:06](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=306s) of what is coming out of our build step?

[5:09](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=309s) and agents help here, but a lot of what

[5:10](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=310s) makes software factories good is stuff

[5:13](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=313s) we've kind of had for decades. Uh, and

[5:15](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=315s) just like context engineering, uh, which

[5:17](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=317s) was a thing that I was talking about

[5:18](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=318s) last summer in like June of 2025, there

[5:21](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=321s) was all these ideas of like rag and

[5:22](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=322s) memory and state and history and all

[5:24](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=324s) this stuff. And we tried to like distill

[5:26](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=326s) out what are the timeless things that go

[5:28](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=328s) into building agents. Uh, and so I want

[5:30](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=330s) to distill out now some of like what I

[5:31](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=331s) think are the timeless things that go

[5:33](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=333s) into building and designing a software

[5:34](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=334s) factory. Um, because there's a lot of

[5:36](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=336s) noise and hype. Uh, like I said,

[5:38](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=338s) termally online, Twitter is going to

[5:39](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=339s) break your brain if you uh spend too

[5:41](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=341s) much time wondering what everyone else

[5:42](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=342s) is doing. Um, I'm also going to talk

[5:44](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=344s) about slop uh because I have a very fun

[5:47](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=347s) project that I've been working on with

[5:48](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=348s) Swix and a couple handful of other

[5:50](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=350s) speakers here. Uh, but we'll get to that

[5:52](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=352s) later. Um, we're going to do 12 great

[5:54](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=354s) practices for software factories. And I

[5:56](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=356s) think the first time I started talking

[5:57](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=357s) about this, it was only like nine, but

[5:59](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=359s) we are at 12 now. So, I'm very excited

[6:00](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=360s) about this. Um, I touched on this, but

[6:02](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=362s) loops was this concept that was very in

[6:04](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=364s) vogue. I think this is much more useful

[6:06](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=366s) if you think about the uh interplay of

[6:08](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=368s) forward pressure and back pressure. Um

[6:11](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=371s) so you know again very hyped up but the

[6:13](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=373s) actual tactical thing is like how do you

[6:15](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=375s) start work automatically and how do you

[6:17](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=377s) make sure that whatever comes out and is

[6:19](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=379s) touched by a human by the end all the

[6:21](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=381s) lowhanging stuff is already fixed. The

[6:22](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=382s) outcome is as good as it can be uh

[6:24](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=384s) autonomously. Uh number two I will call

[6:27](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=387s) know your enemy. I will still posit that

[6:29](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=389s) uh unattended uh models don't do a great

[6:32](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=392s) job of maintaining and improving

[6:33](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=393s) codebase quality over time. So if you

[6:35](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=395s) care about having a system that's going

[6:36](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=396s) to be still maintainable in three or six

[6:38](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=398s) months um I mean again I gave this talk

[6:41](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=401s) I said please read the code because a

[6:42](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=402s) lot of it is slop uh agents got really

[6:44](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=404s) good at solving one-off problems and

[6:46](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=406s) making video games and blender slop and

[6:49](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=409s) all this stuff. Uh I don't think you

[6:51](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=411s) know if you steer a model to fix your

[6:52](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=412s) codebase it can go fix your codebase but

[6:54](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=414s) then you have to know what is there and

[6:56](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=416s) what you want. Uh so if you are just

[6:58](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=418s) handsoff pushing features into the

[7:00](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=420s) machine, you may not find that it

[7:02](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=422s) autonomously will make things better

[7:04](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=424s) over time. Um back then I didn't have a

[7:06](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=426s) benchmark. Now I have a benchmark uh

[7:08](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=428s) that basically has the model solve

[7:10](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=430s) problems in checkpoints. Like a model

[7:12](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=432s) can clone all of Excel or Reddus in a

[7:14](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=434s) couple days uh maybe even a couple hours

[7:16](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=436s) now with like agent swarms. Uh but that

[7:18](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=438s) requires knowing the entire problem in

[7:20](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=440s) advance. And most of us don't write

[7:22](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=442s) software that way. Most of us ship a

[7:24](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=444s) feature and then ship another feature

[7:25](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=445s) and then ship another feature. And if

[7:27](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=447s) you're building by hand without AI,

[7:28](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=448s) along the way you say, "Oh, that's a bad

[7:30](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=450s) abstraction. We need to centralize this

[7:31](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=451s) or we need to remove this." And so this

[7:33](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=453s) is a benchmark that metals measures a

[7:34](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=454s) model's ability to evolve a codebase

[7:37](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=457s) over time. Um, and so Astra again is 16%

[7:41](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=461s) very unsaturated. Um, there's a bunch of

[7:43](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=463s) data here. I probably don't have time to

[7:44](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=464s) look at all of it, but we can look at uh

[7:46](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=466s) code quality metrics like uh cyclomatic

[7:49](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=469s) complexity, lines per symbol, high uh

[7:52](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=472s) the the percentage of functions that

[7:53](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=473s) have high complexity. There's more.

[7:55](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=475s) There's 200 custom rules. Uh 50 of them

[7:57](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=477s) are based on things we've been doing for

[7:58](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=478s) a while and a lot of them are custom

[7:59](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=479s) based on looking at code that models

[8:01](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=481s) write, comparing it to pre-AII repos. Um

[8:04](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=484s) I wrote a long article about I've wrote

[8:06](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=486s) a bunch. uh Gabe Waransky who runs the

[8:08](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=488s) lab that does this benchmark just uh put

[8:10](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=490s) up this paper today uh based on some of

[8:12](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=492s) the research we did with them. Uh

[8:14](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=494s) there's a bunch of stuff in here. I

[8:15](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=495s) probably don't have time to go through

[8:16](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=496s) all of it, but they also test the

[8:18](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=498s) model's ability to design good libraries

[8:20](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=500s) and interfaces. Uh the most the craziest

[8:22](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=502s) one here is like models did learn uh to

[8:25](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=505s) use exceptions instead of returning

[8:26](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=506s) tupils in Python. uh there was a lot of

[8:29](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=509s) patterns that were identified as like

[8:30](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=510s) probably not great uh that were way less

[8:33](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=513s) present in the you know six months ago

[8:35](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=515s) models than they are in today's models.

[8:37](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=517s) So it almost feels like we're like learn

[8:39](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=519s) the the slop is amplifying over time. Um

[8:42](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=522s) and Claude and GLM are now writing

[8:43](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=523s) Python 3 in Python 2 style. So we have

[8:46](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=526s) uh you know percent s uh format strings

[8:49](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=529s) are back and they will not use frrs by

[8:51](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=531s) default anymore. So things to be aware

[8:53](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=533s) of. You may not care about this. I care

[8:54](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=534s) about this. Um the jury is still out on

[8:56](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=536s) fable 5.2. I love reading the entropic

[8:59](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=539s) blog posts about like how to prompt the

[9:00](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=540s) new models. And so the allegedly if you

[9:02](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=542s) tell Fable it owns the codebase, it

[9:04](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=544s) should keep it clean. I haven't tested

[9:05](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=545s) this yet. We're running the benchmark in

[9:07](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=547s) the background right now. Uh but for

[9:08](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=548s) those of us not building FPS games,

[9:10](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=550s) shouts out to Ben. Built a cool game. Uh

[9:12](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=552s) you should go watch this video. It's

[9:13](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=553s) insane. Uh you should know your enemy.

[9:16](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=556s) You should understand that like work

[9:18](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=558s) with this in mind that if you need your

[9:20](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=560s) codebase to last a long time or your

[9:21](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=561s) codebase has been around for a long time

[9:23](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=563s) um we should probably maintain

[9:25](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=565s) understanding of the system and the

[9:27](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=567s) code. Um to do this we like to plan

[9:29](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=569s) before we build. Uh I highly encourage

[9:31](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=571s) this. You should do this. We used to do

[9:33](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=573s) this before in this old software

[9:34](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=574s) factory. people realize especially when

[9:37](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=577s) building things took uh hours or days

[9:40](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=580s) and when testing and reviewing things

[9:42](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=582s) took hours or days. Even if this part is

[9:44](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=584s) faster, this part is probably still slow

[9:45](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=585s) if you're doing it properly. We would

[9:47](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=587s) have architecture review and we would

[9:49](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=589s) have sprint planning and we would talk

[9:50](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=590s) as a team and we would align in the

[9:52](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=592s) hopes that we might decrease the percent

[9:54](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=594s) chance that we'd have to rework

[9:56](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=596s) something later. We wanted to be rather

[9:58](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=598s) sure that we're building the right thing

[9:59](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=599s) in the right way before we actually go

[10:02](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=602s) and spend time building it time in

[10:03](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=603s) tokens and then get to review and have

[10:05](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=605s) to rework it. Um, a lot of people uh

[10:08](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=608s) overdo this as well. I've overdone this

[10:10](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=610s) for sure where you spend six hours

[10:11](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=611s) working on a spec and you're like, I

[10:12](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=612s) feel like I could have just yoloed this.

[10:15](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=615s) Uh, because sometimes you can just yolo

[10:16](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=616s) two sentence prompt and if it's smaller,

[10:18](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=618s) you don't care. There's maybe a 50%

[10:20](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=620s) chance you send a couple more prompts

[10:21](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=621s) and then it's good. You could spend five

[10:23](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=623s) hours handwriting a detailed spec and

[10:25](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=625s) maybe there's a 10% of it you have to

[10:27](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=627s) change afterwards. Uh or you could write

[10:29](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=629s) all the code by hand in 20 hours and

[10:31](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=631s) then there's like a 0% chance well the

[10:32](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=632s) 0% chance you have to rework it because

[10:34](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=634s) of something the agent did. You know

[10:35](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=635s) people still make mistakes too. Um but I

[10:38](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=638s) think about this in terms of expected

[10:39](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=639s) pain like how likely will this have to

[10:41](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=641s) change later times how hard will it be

[10:45](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=645s) to change? Uh, I don't argue with the

[10:47](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=647s) model during planning about what color

[10:48](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=648s) the button is going to be, but I do want

[10:50](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=650s) to make sure we get like our database

[10:51](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=651s) schemas right and stuff like that. Um,

[10:53](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=653s) because that's really hard to change

[10:54](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=654s) later. So, based on your problem and

[10:56](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=656s) what you're doing and your codebase, you

[10:58](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=658s) should probably decide where on this

[10:59](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=659s) spectrum you want to land. Um, align

[11:02](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=662s) visually, uh, I published a skill called

[11:03](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=663s) show me, which is like optimized for

[11:05](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=665s) instead of reading walls of text, you

[11:07](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=667s) get HTML mockups, you get tables, you

[11:09](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=669s) get charts, you get all this stuff that,

[11:10](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=670s) you know, is optimized for, uh, the

[11:13](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=673s) human brain, which is very visual. Uh

[11:15](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=675s) we've been I think Kod has said you know

[11:16](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=676s) we've been running away from predators

[11:18](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=678s) and eating fruit for uh for millions of

[11:20](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=680s) years. We've only been reading text for

[11:22](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=682s) about 5,000. Uh anyways you can get this

[11:24](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=684s) got about 40,000 installs. Um you should

[11:26](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=686s) help agents test their work. Um

[11:28](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=688s) screenshots, browsers, videos, curl,

[11:30](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=690s) whatever you can do to help the agent.

[11:31](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=691s) Again, he'll climb against an outcome.

[11:33](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=693s) Give it an if you're building an iOS

[11:34](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=694s) app, make sure it can build, run, and

[11:36](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=696s) test that app in whatever environment

[11:37](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=697s) it's running. Um you should fight slop

[11:39](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=699s) with anyone here writing in TypeScript.

[11:42](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=702s) Okay, some people are feeling lazy. I

[11:44](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=704s) feel like it should be more than that,

[11:45](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=705s) but

[11:47](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=707s) um this is a repo from uh Dylan Moy,

[11:49](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=709s) who's a principal engineer at Cloudflare

[11:51](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=711s) Anti-Slop. If you haven't, if you're not

[11:52](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=712s) using this, you should go check it out.

[11:53](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=713s) It's 100ish rules on like stopping

[11:56](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=716s) agents from building slop. Uh factory

[11:58](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=718s) also has an ESLint plugin that I should

[12:00](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=720s) probably mention. Um and also again the

[12:02](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=722s) you can go slop fork all of the uh

[12:04](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=724s) Python code quality rules out of slop

[12:07](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=727s) codebench. This this exists for your

[12:09](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=729s) language. You should use it. Um slop is

[12:11](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=731s) a tool. Not all slop is bad. Vibe

[12:13](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=733s) coding, prototypes, side projects. If

[12:15](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=735s) you have something behind a feature

[12:15](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=735s) flag, you just need to like figure out

[12:17](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=737s) if people even want it uh before you go

[12:19](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=739s) put in the time. I think it's like it's

[12:20](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=740s) great. I don't think there's like always

[12:22](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=742s) always always every line of code has to

[12:24](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=744s) be perfect. Um you should give models a

[12:26](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=746s) feature flagging system uh post hog or

[12:29](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=749s) statig or launch darkly or whatever it

[12:30](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=750s) is. So they can try stuff and see if it

[12:32](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=752s) performs better and then make decisions

[12:33](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=753s) about uh what the right thing to be in

[12:36](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=756s) your tool. Uh you should compound over

[12:38](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=758s) time, eval everything, learn from past

[12:40](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=760s) sessions. Uh, and you should unify your

[12:42](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=762s) forge. Uh, what I mean by this is, you

[12:44](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=764s) know, we used to send git patches around

[12:45](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=765s) on mailing lists. I think Lionus and the

[12:47](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=767s) Linux people still do this, but most

[12:49](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=769s) people keep all their code in GitHub.

[12:51](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=771s) Um, and so before the ANA for Forge, we

[12:53](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=773s) have centralized patches, but uh we

[12:56](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=776s) still have uh people pasting like clawed

[12:58](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=778s) answers back and forth in Slack and

[13:00](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=780s) hopefully like not doing too many rounds

[13:03](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=783s) of that because it's like I copy out of

[13:04](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=784s) mine and send it to my coworker. He

[13:06](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=786s) paste it into his agent and then they

[13:07](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=787s) send it back to me and then I paste it

[13:09](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=789s) into my agent. maybe we get an answer.

[13:11](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=791s) So like centralizing all of your designs

[13:12](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=792s) and decisions and like whatever you have

[13:14](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=794s) in like notion and Google docs and

[13:16](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=796s) whatever it is uh should like you should

[13:18](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=798s) try to bring those things as close as

[13:19](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=799s) possible together so you can understand

[13:21](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=801s) not just the code about what something

[13:22](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=802s) was built but all the decisions that

[13:24](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=804s) went into it. Um you can't buy

[13:26](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=806s) everything. I think there's things in

[13:28](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=808s) this space that just cannot be

[13:29](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=809s) productized. Obviously you can buy VMs

[13:32](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=812s) or you can bring your own dev

[13:33](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=813s) environment I think is very personal to

[13:35](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=815s) most teams. Uh the harness of course you

[13:37](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=817s) can go get a frontier harness or you can

[13:38](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=818s) use something minimal like open code or

[13:40](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=820s) pi and customize the heck out of it. Uh

[13:42](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=822s) and then you have this control plane

[13:43](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=823s) picture of like how do you collaborate

[13:45](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=825s) on sessions and plans? How do you do

[13:47](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=827s) automations and scheduling? How do you

[13:48](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=828s) respond to events? All this governance

[13:50](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=830s) stuff. Uh part of the reason I'm really

[13:52](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=832s) excited to be working with factory on

[13:53](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=833s) all this stuff is like they have a much

[13:55](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=835s) bigger view of this picture and have a

[13:56](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=836s) lot more stuff solved here. uh but there

[13:59](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=839s) are parts especially at the top here is

[14:01](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=841s) like I don't think anyone can sell you

[14:03](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=843s) verification of your code because only

[14:04](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=844s) you know if you have hundreds of

[14:05](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=845s) engineers and hundreds of repos you have

[14:07](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=847s) those opinions and you know how to test

[14:09](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=849s) your code uh not just a black box you

[14:12](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=852s) can buy there are building blocks that

[14:13](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=853s) are undifferiated but the idea of

[14:15](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=855s) software factory I think is it's a way

[14:16](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=856s) of thinking about our work um so that's

[14:20](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=860s) software factories I also want to talk

[14:21](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=861s) about slop um it's factories are about

[14:25](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=865s) how do we increase human leverage right

[14:27](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=867s) how do we get the return on our time.

[14:29](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=869s) Uh, and I've talked a little bit about

[14:30](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=870s) why humans should be involved and like

[14:32](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=872s) what it means to be a diligent steward

[14:34](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=874s) of what we're building and what we're

[14:35](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=875s) doing. Um, but it's I think it's bigger

[14:37](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=877s) than just software. So, I'm very excited

[14:39](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=879s) to announce the uh anti-slop manifesto.

[14:42](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=882s) Um, which you can go if you go to slop

[14:44](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=884s) manifesto.com, you can read it. I'll put

[14:46](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=886s) their URL up later. Uh, but we built

[14:49](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=889s) this in collaboration with a lot of

[14:50](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=890s) people here, both attendees and

[14:52](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=892s) speakers. Uh, special shouts out to Swix

[14:54](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=894s) and Philip. Uh it has signers from uh

[14:57](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=897s) Zoom Info and uh I think XAI and OpenAI

[15:01](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=901s) and like there's a lot of cool people on

[15:03](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=903s) there. I I encourage you to go read it

[15:04](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=904s) and check it out uh and be a part of you

[15:06](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=906s) know but I'll tell you what's in it. Um

[15:09](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=909s) we value outcomes over outputs. We value

[15:12](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=912s) understanding over speed. We value our

[15:15](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=915s) own thinking over whatever the model

[15:17](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=917s) came up with as a first draft. Um we

[15:19](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=919s) value better work over easier work. Um,

[15:23](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=923s) we value improving the system over just

[15:25](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=925s) patching outputs. Um, and the things we

[15:28](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=928s) believe are that AI is the most useful

[15:30](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=930s) tool most of us have ever worked with.

[15:32](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=932s) But it can create a like a swarm of

[15:34](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=934s) agents can produce more work in a single

[15:36](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=936s) day than a human can review in their

[15:38](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=938s) entire career. Look at some of the math

[15:40](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=940s) stuff coming out of OpenAI. Um, slop is

[15:42](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=942s) when we put less effort into producing

[15:44](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=944s) something than we ask their consumer on

[15:46](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=946s) the other end to spend understanding it.

[15:49](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=949s) Um, and using AI doesn't necessarily

[15:51](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=951s) make something slop. Um, but it happens

[15:53](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=953s) when we pass off AI output without

[15:56](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=956s) taking responsibility for its quality or

[15:58](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=958s) for the reader's experience. Um, I

[16:00](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=960s) believe strongly been saying this for a

[16:02](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=962s) year now. AI cannot replace human

[16:04](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=964s) judgment. It can only amplify our

[16:06](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=966s) judgment or uh maybe perhaps our lack of

[16:08](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=968s) judgment in certain cases. Um, and the

[16:11](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=971s) slop is asymmetric. um the cost of

[16:13](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=973s) producing a th a thousand line PR or a

[16:15](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=975s) 10-page doc is approaching zero, but the

[16:18](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=978s) cost of reviewing it is still uh fairly

[16:20](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=980s) constant and slop proliferates when we

[16:23](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=983s) repeatedly work around problems instead

[16:25](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=985s) of solving them correctly. It comes from

[16:27](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=987s) tools that love to add and are not

[16:29](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=989s) biased towards subtracting. Um I'm not

[16:32](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=992s) going to name names. Uh but I I think a

[16:35](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=995s) lot of slop comes from pressure. Uh

[16:37](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=997s) companies are pushing their people to

[16:38](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=998s) redefine what is humanly possible. Um,

[16:42](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1002s) and I think slop compounds. So the more

[16:44](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1004s) slop sits in our knowledge base, in

[16:46](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1006s) chat, in code, the more of it the next

[16:49](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1009s) agent reads and copies. Um, and the more

[16:52](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1012s) slop flying around our team, the more we

[16:54](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1014s) lose the will to fight it. And

[16:56](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1016s) everything gets worse over time.

[16:57](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1017s) Communication and quality and all of

[16:59](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1019s) this. So, uh, as the sign we the

[17:01](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1021s) undersigned of the anti-slot manifesto.

[17:04](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1024s) H, guys, is it, uh, a little hot in

[17:06](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1026s) here? Uh, I might just have to pop off

[17:09](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1029s) the jack. There we go. Uh they couldn't

[17:11](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1031s) give me one of these with a factory logo

[17:13](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1033s) on it yet, but I'm sure it's coming

[17:14](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1034s) soon. Um thus we uh the anti-slop uh

[17:19](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1039s) undersigners resolve that human time and

[17:21](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1041s) attention is incredibly valuable. Uh so

[17:24](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1044s) we optimize for using it wisely. Uh we

[17:27](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1047s) fight slop because AI should make our

[17:29](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1049s) work better, not not uh not just easier.

[17:32](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1052s) Um we optimize our systems and tools and

[17:34](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1054s) products for the efficient elicitation

[17:36](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1056s) of human intent and for efficient human

[17:39](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1059s) understanding. Um, and we do our own

[17:41](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1061s) thinking when working with a model. Uh,

[17:43](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1063s) we explore resources, code, prior art.

[17:45](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1065s) We really want to understand the problem

[17:46](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1066s) before we actually get to work. Um, and

[17:48](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1068s) we own the intent and the taste and the

[17:50](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1070s) consequences of what we ship. However

[17:52](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1072s) much AI helps us to make it, we own it.

[17:55](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1075s) And when an agent wrote something that

[17:56](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1076s) we're sending somebody, we make that

[17:58](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1078s) clear and we actually make sure it's

[17:59](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1079s) good before we drop it in Slack or email

[18:01](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1081s) or whatever it is. Um, and when someone

[18:04](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1084s) sends us slop, this is also like we have

[18:05](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1085s) to we have to push back. we have to tell

[18:07](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1087s) people, you know, kindly,

[18:07](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1087s) empathetically, then ask them to like

[18:09](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1089s) review it first. Um, and most of us,

[18:11](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1091s) it's a journey. I've been I've been on

[18:13](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1093s) both sides of this one. Uh, so I've had

[18:15](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1095s) to have that note. Um, I believe there

[18:17](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1097s) will always be alpha in reviewing

[18:20](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1100s) something. Um, as models get better, we

[18:22](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1102s) may stop reading most of the code. Uh,

[18:24](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1104s) we may still review a plan or a design

[18:26](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1106s) or a result, but if you don't review

[18:28](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1108s) anything, if you bring nothing to the

[18:30](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1110s) table, no thinking, then you're just

[18:31](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1111s) going to get the same AI output as

[18:33](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1113s) everybody else.

[18:34](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1114s) um agent reviewers, llinters, verifiers,

[18:37](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1117s) they're very useful, but they are not,

[18:40](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1120s) excuse me, they are not sufficient. So,

[18:42](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1122s) for now, we'll still review some subset

[18:44](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1124s) of the outputs. Uh what subset of course

[18:46](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1126s) depends on the stakes. Um but what

[18:48](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1128s) shipped, who's using it, and how it's

[18:50](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1130s) helping them matters far more than lines

[18:53](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1133s) of code or PRs merge or god forbid the

[18:55](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1135s) number of agents were running in

[18:56](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1136s) parallel. Uh it's cool if it gets you to

[18:59](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1139s) the outcome. Um but unreed output isn't

[19:01](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1141s) always necessarily bad. You know, slop

[19:03](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1143s) is a cool oneshot prompts, um,

[19:06](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1146s) vibe coding, these are all like high

[19:08](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1148s) leverage things that are in the right

[19:09](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1149s) place. Slop is bad when it undermines

[19:11](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1151s) our outcome. If we want to make a good

[19:12](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1152s) product, a maintainable system, we want

[19:14](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1154s) to save people time and energy. Uh, if

[19:17](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1157s) slop undermines that, then it's bad. Uh,

[19:19](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1159s) and I guess finally, like none of us has

[19:21](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1161s) this figured out. Uh, we're each

[19:23](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1163s) relearning what we will and won't

[19:24](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1164s) accept. And there's no single right

[19:26](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1166s) answer here. You got to calibrate

[19:28](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1168s) yourself. Um, the world moves fast. Um

[19:30](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1170s) my goal here is these are principles

[19:32](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1172s) that we can use to embrace our important

[19:34](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1174s) human role in harnessing AI safely

[19:37](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1177s) responsibly in a way that creates value

[19:40](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1180s) for everyone um for many years to come.

[19:44](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1184s) So you can read and sign the manifesto

[19:45](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1185s) at slot manifesto.com.

[19:48](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1188s) Um TLDDR uh you know give a [&nbsp;__&nbsp;] care

[19:51](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1191s) about what you're doing. Um I'm going to

[19:54](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1194s) stick around for Tariq's talk but then

[19:56](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1196s) uh what is that slide? All right. I'll

[19:58](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1198s) be hanging in the hallway afterwards.

[19:59](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1199s) Um, come say hi. Uh, keep learning, keep

[20:02](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1202s) giving a [&nbsp;__&nbsp;] Uh, I'm excited to keep

[20:04](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1204s) building with y'all. Thank you so much.
