---
title: "Harness Engineering: How to Build Software When Humans Steer, Agents Execute"
description: OpenAI 的 Ryan Lopopolo 說明把需求寫明、在需要時才給 context、把反覆出現的人為回饋變成長期護欄的做法
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/am_oeAoUhew-harness-engineering
published: 2026-04-17
tags:
  - coding-agent
  - agent-framework
---

> [影片](https://www.youtube.com/watch?v=am_oeAoUhew)，上架日以台灣時間計。場次：AI Engineer Europe 2026（2026-04-08 至 2026-04-10）。AI Engineer 官方閱讀頁由 defuddle 轉存，導言與 Related talks 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://assets.ai.engineer/sites/aiecode2025/knowledge-corpus/objects/sha256/c2/c263fdc2854d04c8ce3bdd780df7106fc0e6e9b5d20fcc37078315f1300a140f.json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Ryan Lopopolo explains how to turn coding agents into reliable software-engineering collaborators by making requirements explicit, delivering context when it matters, and converting recurring human feedback into durable guardrails.

![](https://i.ytimg.com/vi/am_oeAoUhew/hqdefault.jpg)

## Slide chapters

8 slide and demo groups · Timestamps are approximate.

![AI Engineer Europe logo in white on black.](https://assets.ai.engineer/sites/aiecode2025/sha256/a320c411ccd1764b6ebf2d7d99a41583c61271292b1107ee7cdeb0e85588f544.webp)

AI Engineer Europe 0:00 AI Engineer Europe introduces a talk on harness engineering: how humans steer and agents execute.

![Presenting sponsor Google DeepMind on a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/993981476f0725ab77bc44f9eff7a4319f844528a85645c51ef3ac5e904b5c23.webp)

Presenting sponsor 0:05 Google DeepMind is the presenting sponsor.

![Platinum sponsors Braintrust, WorkOS, and OpenAI on a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/67625b8a626cea11d5e9f75c8fab717bce1f32d2298736bad9c3eefce916c231.webp)

Platinum sponsors 0:10 Braintrust, WorkOS, and OpenAI are the platinum sponsors.

![Three cards read: The models are good enough; Code is free; Your role is to unblock your team.](https://assets.ai.engineer/sites/aiecode2025/sha256/73ba40ba9bc7db8d2d8a046e14b632c4beafa696aa84b6e7d30182b1c011f800.webp)

Unblocking your team 4:55 Treat agent capacity like a team you need to lead: put structures in place that help concurrent agents do useful work over longer horizons.

![Three cards read: Human time; Human and model attention; Model context window.](https://assets.ai.engineer/sites/aiecode2025/sha256/a69961eaac542528348118862608f7b6321e46306a827338058d59c6ea647902.webp)

Scarce resources 5:12 People have limited time, models have a finite context window, and both have limited attention. The speaker recommends tracking where human time goes and automating tasks to free people for higher-value work.

![A presenter stands beside a slide asking, “What does it mean to do a good job?”](https://assets.ai.engineer/sites/aiecode2025/sha256/c5ed14b7cc771a5e86012fb4e8727276fdbc2515d5c3be2043478dbfadc43d02.webp)

What does it mean to do a good job? 10:37 The speaker describes defining good work for agents: investigate recurring mistakes, add guardrails, and document team expertise—such as how to write a good QA plan—so every engineer can use it.

![A presenter stands beside a Latent Space article about harness engineering, with a video thumbnail about OpenAI’s code review.](https://assets.ai.engineer/sites/aiecode2025/sha256/8264a7faeaa631bf02c4e022e1bce93a4de3ea5824dc5e431e81b6310699bc03.webp)

Harness engineering 18:53 The host introduces Ryan Lopopolo through his Harness Engineering article and Latent Space podcast episode, calling him a “token billionaire” spending over a billion output tokens a day.

![A QR code above the question, “What is your Working Setup?”](https://assets.ai.engineer/sites/aiecode2025/sha256/9425bff9375be50406a04d0ab41c71f456d425f28a33a7dbb5668f6e8e6dcbe4.webp)

What is your Working Setup? 20:40 The team starts with tickets, then gives Codex skills to launch the app and a local observability stack. Codex serves as the development entry point.

At a glance

### Ideas worth remembering

- When agents handle implementation, **human attention, model attention, context windows, compute, and token budgets** limit how much work engineers can delegate. [1:54](https://www.youtube.com/watch?v=am_oeAoUhew&t=114s)
- Convert tacit quality standards into **documentation, lint rules, structural tests, and specialized review agents** that detect and remediate recurring failures. [9:16](https://www.youtube.com/watch?v=am_oeAoUhew&t=556s)
- Provide **just-in-time context** through the development workflow instead of overwhelming agents with every requirement in the initial prompt. [24:04](https://www.youtube.com/watch?v=am_oeAoUhew&t=1444s)
- Use clear package boundaries, canonical shared utilities, and consistent repository patterns to conserve context and reduce merge conflicts. [21:26](https://www.youtube.com/watch?v=am_oeAoUhew&t=1286s)
- Start by expanding test coverage and automating the places where humans repeatedly wait, review, or fix the same problems. [30:28](https://www.youtube.com/watch?v=am_oeAoUhew&t=1828s)
- Extend agent support beyond code generation only by supplying the necessary **tools, process documentation, and acceptance criteria** for QA, operations, support, and production safeguards. [43:35](https://www.youtube.com/watch?v=am_oeAoUhew&t=2615s)

01 [1:54 ↗](https://www.youtube.com/watch?v=am_oeAoUhew&t=114s)

### The scarce resource is no longer implementation

![Selected presentation frame from Harness Engineering: How to Build Software When Humans Steer, Agents Execute — Ryan Lopopolo, OpenAI at 385 seconds](https://ai.engineer/api/talk-essay-media/29b1c7a9dea523a49defb54eaccf17a83a5deb8293a0e0e2cfe310bfad68d9a3)

The scarce resource is no longer implementation

Ryan Lopopolo frames **harness engineering** around a fundamental change in how software gets built: when agents can produce, refactor, maintain, and delete code, typing out an implementation stops being the principal constraint. In his account, the limiting factors become **human time**, **human and model attention**, and the **model context window**. The engineering challenge shifts from personally executing every task to deciding how to deploy available model capacity effectively. [1:54](https://www.youtube.com/watch?v=am_oeAoUhew&t=114s)

This changes the shape of engineering work. Instead of treating lower-priority improvements as permanently unaffordable, a team can delegate several candidate implementations and select one that solves the problem. Lopopolo gives localization and internationalization of internal tools as an example: capabilities that previously competed for scarce engineering attention become easier to incorporate when implementation can be delegated. This argument depends on available compute and token budgets; agent capacity is not presented as literally unconstrained. [1:54](https://www.youtube.com/watch?v=am_oeAoUhew&t=114s)

The new role looks less like managing a personal queue of coding tasks and more like acting as a staff engineer for a mixed team of people and agents. Engineers still determine which problems matter, what acceptable software looks like, and which structures enable sustained execution. The objective is not to abandon engineering judgment, but to apply that judgment to **systems design, delegation, and orchestration** rather than to each individual line of code. [1:54](https://www.youtube.com/watch?v=am_oeAoUhew&t=114s)

02 [6:56 ↗](https://www.youtube.com/watch?v=am_oeAoUhew&t=416s)

### Make quality legible and enforceable

![Selected presentation frame from Harness Engineering: How to Build Software When Humans Steer, Agents Execute — Ryan Lopopolo, OpenAI at 774 seconds](https://ai.engineer/api/talk-essay-media/65e80d342a61efc5134f853842c87dd8e266c28fc353c04355643bb506947896)

Make quality legible and enforceable

An agent cannot reliably reproduce a team’s standards if those standards exist only as tacit knowledge. Lopopolo points to documentation, architecture decision records, historical tickets, code reviews, and persona-oriented descriptions of successful work as the context that originally shaped a codebase. Harness engineering makes that context **legible to agents**, especially the many underspecified nonfunctional decisions involved in producing maintainable, reliable code. [6:56](https://www.youtube.com/watch?v=am_oeAoUhew&t=416s)

The practical mechanism is to turn recurring expectations into **durable guardrails**. Security and reliability reviewer agents can inspect proposed changes during CI; repository-specific lint rules can require retries and timeouts around network calls; source-level tests can enforce architectural properties or keep files below a chosen length so they fit more comfortably within model context. When a failure occurs, its error message should explain the expected pattern and the remediation, giving both humans and agents a concrete next action. [11:21](https://www.youtube.com/watch?v=am_oeAoUhew&t=681s)

A particularly important tradeoff is that building these safeguards can reduce short-term delivery speed. Lopopolo argues that teams should nevertheless investigate repeated mistakes, encode the missing requirement, and then step back once the problem has been addressed systematically. Team members with different strengths can contribute specialized standards once, allowing future agent executions to benefit from shared expertise in areas such as frontend architecture, reliability, scalability, and QA. [9:16](https://www.youtube.com/watch?v=am_oeAoUhew&t=556s)

03 [11:21 ↗](https://www.youtube.com/watch?v=am_oeAoUhew&t=681s)

### Deliver the right context at the right moment

![Selected presentation frame from Harness Engineering: How to Build Software When Humans Steer, Agents Execute — Ryan Lopopolo, OpenAI at 998 seconds](https://ai.engineer/api/talk-essay-media/f28b84f93a362e8936fdfb9604c9524263d5f2d58349a59da4863f2629c1d0eb)

Deliver the right context at the right moment

For Lopopolo, a useful harness is not an elaborate substitute for the underlying coding agent. Its essential job is **just-in-time context delivery**: presenting task requirements and quality expectations when they become relevant. Putting every rule into the initial prompt can overwhelm the agent, while long-running sessions and automatic compaction mean earlier instructions may eventually leave active context. Review comments, lint failures, test results, and skills can therefore refresh the relevant guidance throughout execution. [11:21](https://www.youtube.com/watch?v=am_oeAoUhew&t=681s)

His React example makes the sequencing concrete. An agent can first explore and prototype the desired interface without being burdened by every structural requirement. Later, linting or testing can require the implementation to decompose components into smaller, more stateless pieces and follow the team’s preferred dependency patterns. The agent then revises the existing patch against those newly surfaced constraints, preserving room for exploration while still enforcing the final standard. [24:04](https://www.youtube.com/watch?v=am_oeAoUhew&t=1444s)

The workflow starts with a ticket and a limited set of skills that let Codex launch the application, start local observability, and attach browser tooling. Rather than maintaining a sprawling catalog, Lopopolo says his team concentrates leverage in roughly **five to ten skills**, improving those interfaces while allowing underlying development infrastructure to evolve. He also favors integrating with first-party harnesses, arguing that their tools and invocation conventions benefit from being included in model post-training, while repository owners focus on steering observable behavior. [20:16](https://www.youtube.com/watch?v=am_oeAoUhew&t=1216s)

### Just-in-time React implementation

**Prototype interface** Explore and experiment with the UI.

**Run lint or tests** Surface structural requirements.

**Revise components** Make components smaller and more stateless.

**Submit patch** Send the revised implementation to GitHub.

Structural requirements arrive after exploration, when automated checks can guide revision.

Read the diagram as text
- **Prototype interface.** Explore and experiment with the UI.
- **Run lint or tests.** Surface structural requirements.
- **Revise components.** Make components smaller and more stateless.
- **Submit patch.** Send the revised implementation to GitHub.
- Prototype interface → Run lint or tests: defer constraints.
- Run lint or tests → Revise components: introduce requirements.
- Revise components → Submit patch: after revision.

04 [6:56 ↗](https://www.youtube.com/watch?v=am_oeAoUhew&t=416s)

### Design the repository and review process for agent throughput

![Selected presentation frame from Harness Engineering: How to Build Software When Humans Steer, Agents Execute — Ryan Lopopolo, OpenAI at 1330 seconds](https://ai.engineer/api/talk-essay-media/33be54215f00b59b1300e568a228e38de0c52e00ece404fce9f204fbc7823b97)

Design the repository and review process for agent throughput

Repository structure is part of the prompt. Lopopolo describes moving from an initially simple application repository to a **PNPM workspace with 750 packages**, organized around business domains and stack layers. The goal was to give agents concrete filesystem boundaries, enforce package privacy and dependency edges, and make most changes understandable within a limited subtree. Custom ESLint rules and structural checks also enforce shared utilities, deduplicated Zod schemas, and canonical implementations of common helpers. [21:26](https://www.youtube.com/watch?v=am_oeAoUhew&t=1286s)

Consistency reduces the amount of fresh context an agent must acquire in each part of the codebase. Lopopolo recommends standardizing recurring choices, such as bounded-concurrency helpers, instrumented commands, the ORM, programming language, CI scripts, and mechanisms for adding lint rules. In this framing, large-scale migrations become worthwhile because uniform patterns make the desired output easier for agents to predict and apply across the repository. [6:56](https://www.youtube.com/watch?v=am_oeAoUhew&t=416s)

High implementation throughput also changes code review. When engineers were producing several pull requests per day, large overlapping changes created merge conflicts, and waiting for human review kept pull requests open longer. The team responded by separating code more clearly and dedicating a weekly **garbage collection day** to converting recurring review complaints into documentation, automated checks, and specialized reviewer agents. Persona-specific reviewers examine changes on each push and surface sufficiently serious issues, reducing repeated synchronous human intervention. [36:46](https://www.youtube.com/watch?v=am_oeAoUhew&t=2206s)

However, automation should not turn review into an inflexible obstacle course. Lopopolo describes GitHub pull requests and repository Markdown files as the shared collaboration surface for humans and agents, with implementation agents allowed to acknowledge, defer, or reject feedback. Requiring every comment to be addressed can overwhelm the coding agent and optimize for minutiae instead of accepted, useful changes; the desired balance is meaningful enforcement without perfectionism. [28:32](https://www.youtube.com/watch?v=am_oeAoUhew&t=1712s)

### Turn review feedback into durable guardrails

**Review feedback** Identify recurring problems that obstruct merges.

**Document standards** Encode missing context in repository documentation.

**Automate review** Apply failing tests or persona-specific reviewer agents.

**Correct agent output** Surface documented requirements so agents self-heal.

Recurring review problems become documented standards and automated checks that reduce repeated failures.

Read the diagram as text
- **Review feedback.** Identify recurring problems that obstruct merges.
- **Document standards.** Encode missing context in repository documentation.
- **Automate review.** Apply failing tests or persona-specific reviewer agents.
- **Correct agent output.** Surface documented requirements so agents self-heal.
- Review feedback → Document standards: encode missing context.
- Document standards → Automate review: inform tests and reviewers.
- Automate review → Correct agent output: surface corrective guidance.
- Correct agent output → Review feedback: reduce recurring review problems.

05 [30:28 ↗](https://www.youtube.com/watch?v=am_oeAoUhew&t=1828s)

### Start with confidence, then expand beyond code generation

![Selected presentation frame from Harness Engineering: How to Build Software When Humans Steer, Agents Execute — Ryan Lopopolo, OpenAI at 2543 seconds](https://ai.engineer/api/talk-essay-media/ec6d0aaedf361d131ed0f7d04f8cdc1167221c8c09bbbba708e9fdf40fa7399f)

Start with confidence, then expand beyond code generation

For teams beginning the transition, Lopopolo offers two practical entry points. First, ask agents to write tests for existing behavior, improving confidence in the current system while making the codebase easier for agents to navigate safely. Second, inspect where human time actually goes—manual implementation, slow CI, flaky tests, or waiting for review—and automate those bottlenecks incrementally. The purpose is to move people toward defining, prioritizing, sequencing, and delegating work. [30:28](https://www.youtube.com/watch?v=am_oeAoUhew&t=1828s)

He estimates his own token use as roughly split among planning and ticket or documentation work, implementation, and CI activity. Importantly, he does not treat an automatically generated plan as inherently useful: approving an unread plan can lock an agent into bad instructions. If a plan materially governs execution, he recommends treating it as a separate, carefully reviewed artifact with human approval; otherwise, a sufficiently well-specified ticket should let the agent proceed directly. Spending model capacity in CI matters because generated code becomes valuable only when it can be accepted and move the product forward. [40:01](https://www.youtube.com/watch?v=am_oeAoUhew&t=2401s)

The longer-term vision extends beyond writing and reviewing code. Lopopolo describes discovering that artifact-level QA and smoke testing were initially weak because agents lacked the necessary documentation and tools to download, launch, and inspect built software. He broadens the target to user-feedback triage, operational incidents, preventing PII leakage in production logs, support runbooks, and critical user journeys. The limitation is explicit: each newly encountered part of the software lifecycle requires its own tools, process documentation, and acceptance criteria before agents can handle it reliably. [43:35](https://www.youtube.com/watch?v=am_oeAoUhew&t=2615s)

His final mental model is the **LLM as a fuzzy compiler**: specifications, documentation, tests, review standards, and architectural constraints determine which generated implementations are acceptable. Different models may produce different code, just as different compiler backends produce different machine instructions, but the surrounding structure should preserve the required properties. In that model, durable value resides less in any particular generated implementation than in the human-defined objectives and constraints that guide repeated execution. [41:55](https://www.youtube.com/watch?v=am_oeAoUhew&t=2515s)

### Related talks

- [Building Effective AI Agents: When to Use Them and How to Build Them](https://ai.engineer/talks/D7_ipDqhtwk-effective-ai-agents) Barry Zhang
- [Building Agents with Model Context Protocol - Full Workshop with Mahesh Murag of Anthropic](https://ai.engineer/talks/kQmXtrmQ5Zg-building-agents-with-mcp) Mahesh Murag
- [12-Factor Agents: Patterns of reliable LLM applications — Dex Horthy, HumanLayer](https://ai.engineer/talks/8kMaTybvDUw-12-factor-agents) Dex Horthy

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=am_oeAoUhew&t=0s) [upbeat music] Our next speaker is here to speak about Harness engineering: how to build software when humans steer and agents execute.

[0:24](https://www.youtube.com/watch?v=am_oeAoUhew&t=24s) Please join me in welcoming to the stage Member of Technical Staff at OpenAI, Ryan Lopopolo. [upbeat music] [audience applauding]

[0:40](https://www.youtube.com/watch?v=am_oeAoUhew&t=40s) Good morning, London. [audience applauding] I'm super excited to be here today. I'm Ryan Lopopolo, and for the last nine months, I have had the privilege of building software exclusively with agents.

[0:56](https://www.youtube.com/watch?v=am_oeAoUhew&t=56s) Uh, I am a token billionaire, and I believe that in order for us to get into our AGI future, we want everybody to be token billionaires, to use the models to do the full job.

[1:08](https://www.youtube.com/watch?v=am_oeAoUhew&t=68s) And what that means is to lean into the idea that the models are capable of being a full software engineer. And I've lived that experience by banning my team from even touching their editors, to have to work through the models in order to get the job done.

[1:25](https://www.youtube.com/watch?v=am_oeAoUhew&t=85s) And, uh, today I'm gonna talk to you a little bit about what it means to lean into that and operationalize the way you work, the codebases you live in, and the processes on your teams in order to get the agents to do the full job.

[1:40](https://www.youtube.com/watch?v=am_oeAoUhew&t=100s) I believe I'm preaching to the choir here when I say that the way we build software has changed. In the last six months, we have seen coding agents take over the world, and capability has continually advanced at a super fast pace to have these models and the harnesses within which they live take more complex actions, do more

[2:01](https://www.youtube.com/watch?v=am_oeAoUhew&t=121s) complicated work with higher reliability over longer time horizons. And the place we've gotten to here is that implementation is no longer the scarce resource of what it means to do the job of software engineering.

[2:15](https://www.youtube.com/watch?v=am_oeAoUhew&t=135s) Code is free. We have an abundance of code to solve the problems that we come across in our day-to-day as we run our teams, build software, and solve user problems.

[2:27](https://www.youtube.com/watch?v=am_oeAoUhew&t=147s) Hiring the hands on the keyboards as part of our teams is only constrained by GPU capacity and token budgets. And each engineer today in this room has access to five, 50, or 5,000 engineers' worth of capacity, twenty-four/seven, every day of the year.

[2:47](https://www.youtube.com/watch?v=am_oeAoUhew&t=167s) The only thing that needs to happen, our roles, is to figure out how to productively deploy these resources into our code and into our teams to make use of this new capacity.

[2:59](https://www.youtube.com/watch?v=am_oeAoUhew&t=179s) And in this world, skill sets are shifting more towards systems thinking, system design, and delegation in order to make use of this abundant capacity to produce code to solve problems.

[3:12](https://www.youtube.com/watch?v=am_oeAoUhew&t=192s) And there are three reasons that this happened, all of which happened in late 2025.

[3:19](https://www.youtube.com/watch?v=am_oeAoUhew&t=199s) For me, the magic moment was GPT-5.2, which, when it came out, was able to do the full job of a software engineer. The models at this point are good enough where they're isomorphic to you and I in terms of the ability to produce code at high quality that solve real user problems in real code bases.

[3:39](https://www.youtube.com/watch?v=am_oeAoUhew&t=219s) Code is free, and I know this is maybe a scary thing to hear because code carries maintenance burden, but it's free pr- to produce, free to refactor, and it is not a thing to get hung up on anymore.

[3:54](https://www.youtube.com/watch?v=am_oeAoUhew&t=234s) We think of code as burden because it, it's a synchronous attention drain on the human engineers on our team. But the models are incredibly patient. They are infinitely parallel, so the ability to produce, maintain, refactor, and delete code is no longer a forcing function on figuring out how to allocate resources on your engineering teams.

[4:16](https://www.youtube.com/watch?v=am_oeAoUhew&t=256s) So the sort of the AGI pill here is to believe that the models are capable of producing every line of code we could ever possibly need, figuring out when to delete them, figuring out when to refactor them or make them more reliable, and it's your role as software engineers to figure out how to unblock your team of

[4:35](https://www.youtube.com/watch?v=am_oeAoUhew&t=275s) agents and humans driving those agents from being able to drive them over long-horizon work to do the full job.

[4:44](https://www.youtube.com/watch?v=am_oeAoUhew&t=284s) The idea here is that every one of you is a staff engineer. You have as many team members as you can possibly drive concurrently and have tokens to support, and you need to look one day, one week, six months into the future to figure out what structures you need to put in place to productively harness this infinite

[5:05](https://www.youtube.com/watch?v=am_oeAoUhew&t=305s) capacity to produce code. The scarce resources in this world that we see today are three things: human time, human and model attention, and model context window.

[5:22](https://www.youtube.com/watch?v=am_oeAoUhew&t=322s) And in the world where human time and attention is scarce, the role is to think about where that time is going, figure out ways to productively automate it, and move that synchronous human time into higher leverage activities.

[5:40](https://www.youtube.com/watch?v=am_oeAoUhew&t=340s) In a world where human time is scarce and human time is required to produce code, we have a stack rank. Things are either P0s or P2s. Those P3s will never get done.

[5:53](https://www.youtube.com/watch?v=am_oeAoUhew&t=353s) However, in a world where code is free and infinitely abundant, all those P3s get kicked off immediately, maybe 4X in parallel. We pick one that solves the problem, and in it goes.

[6:07](https://www.youtube.com/watch?v=am_oeAoUhew&t=367s) I've had the privilege of building a ton of agents internally at OpenAI to improve the productivity of my coworkers. And when code is free, all these internal tools can have good localization and internationalization from day one.

[6:23](https://www.youtube.com/watch?v=am_oeAoUhew&t=383s) I can make tools that my colleagues in London, Dublin, Paris, Brussels, Zurich, and Munich are able to experience in their native languages without really having to trade against any of my other team's capacity in order to make high quality tools.

[6:40](https://www.youtube.com/watch?v=am_oeAoUhew&t=400s) We should be working with the assumption that the best parts of software engineering that we all know, live, and breathe are available in any product that we could ever build all the time.

[6:52](https://www.youtube.com/watch?v=am_oeAoUhew&t=412s) Humans no need-- no longer need to concern themselves with implementation. The important thing is not the code, but the prompt and the guardrails that got you there. This is why leaving breadcrumbs, documentation, ADRs, persona-oriented documentation around what a good job looks like, all the historical logs of tickets and code reviews, this is the process that got you

[7:14](https://www.youtube.com/watch?v=am_oeAoUhew&t=434s) and your teams to the code and products that you have today, and this is what is need-- needs to happen in order to get your agents there as well.

[7:23](https://www.youtube.com/watch?v=am_oeAoUhew&t=443s) Your job is to build systems, software, and structures that enable your team to be successful. And to do that, we need to make them legible to those agents that are driving the implementation.

[7:36](https://www.youtube.com/watch?v=am_oeAoUhew&t=456s) That means structuring them in a way that's native to the agents, writing them in a way that is respecting of scarce context, which is this other scarce resource here, and figuring out ways to make the tokens that are required to do the job easy to predict.

[7:51](https://www.youtube.com/watch?v=am_oeAoUhew&t=471s) That means making things the same as much as possible so we can limit the amount of attention the model needs to activate in order to do the job.

[7:59](https://www.youtube.com/watch?v=am_oeAoUhew&t=479s) Large scale refactoring in this world is free, so making things the same is something that you are all able to do. There's never gonna be a migration that hangs open for six months now that you can't get the last parts of the code base to do, because you can just fire off 15 agents to drive that work

[8:16](https://www.youtube.com/watch?v=am_oeAoUhew&t=496s) to completion. This is what it means to have a migration, right? We can finish them now. Come on. That's good. That's good. Clap. [clapping]

[8:28](https://www.youtube.com/watch?v=am_oeAoUhew&t=508s) There's sort of this, like, meta epistemological question here about, like, what it means to do a good job. And doing a good job as a software engineer is hard.

[8:38](https://www.youtube.com/watch?v=am_oeAoUhew&t=518s) It requires us years of being in the industry to fully internalize what it means to write high quality, maintainable, reliable code that our teammates are able to build on top of that is going to accrue leverage to the code base.

[8:52](https://www.youtube.com/watch?v=am_oeAoUhew&t=532s) To do a single patch well probably requires 500 little decisions along the way around the underspecified non-functional requirements that go into producing good code. The agents, the models during their training, have seen trillions of lines of code that make every possible choice of those non-functional requirements that you could ever imagine.

[9:16](https://www.youtube.com/watch?v=am_oeAoUhew&t=556s) So it's our job to specify those non-functional requirements, to write them down in a way that the agents can see this is what it is to do a good, acceptable job that's gonna produce a merge patch.

[9:28](https://www.youtube.com/watch?v=am_oeAoUhew&t=568s) And if the agents aren't doing that, it's our job to figure out ways to refine and restrict their output such that the code they write is acceptable. You can just simply say, "Do not produce slop."

[9:41](https://www.youtube.com/watch?v=am_oeAoUhew&t=581s) Don't accept slop. You won't get slop in your code base. But to do that requires taking short-term velocity hits in order to back up or double-click into a task to figure out what it is the agents are struggling with in your environment, put the guardrails in place so they stop making those mistakes,

[10:00](https://www.youtube.com/watch?v=am_oeAoUhew&t=600s) and then figure out ways to step back and spend your time on higher leverage activities once you solve some of the blockers in the short term.

[10:09](https://www.youtube.com/watch?v=am_oeAoUhew&t=609s) When I think about empowering my team in this way, everyone is an expert in what it is they bring. I have a diverse full stack team that is experts in front-end architecture, back-end scalability, being product-minded.

[10:23](https://www.youtube.com/watch?v=am_oeAoUhew&t=623s) And each one of those different personas fleshes out the skill set of my team by bringing a different understanding, a different set of solves for those non-functional requirements. Getting teammates to write those down actually means that every engineer driving agents gets the best of every single person on my team.

[10:42](https://www.youtube.com/watch?v=am_oeAoUhew&t=642s) I don't need to block on low signal code review in order to learn what it means to write a good QA plan. To have one engineer on my team document that in a durable way means every agent trajectory is going to get a good QA plan, and we can do this once in a high leverage way that

[11:01](https://www.youtube.com/watch?v=am_oeAoUhew&t=661s) we're able to stack on top of. So how can we get the agents to do a good job? What are some of the tools and techniques we have in order to essentially prompt inject our agents and continually remind them of what it means to make those specific choices that we expect around those non-functional requirements?

[11:21](https://www.youtube.com/watch?v=am_oeAoUhew&t=681s) And there's a bunch of ways we can do this. We can write good AGENTS.md files. However, with auto compaction, which is a thing that has continued to improve, GPT-5.4 and Codex is fantastic at auto compaction, I essentially never have to write /new anymore.

[11:38](https://www.youtube.com/watch?v=am_oeAoUhew&t=698s) I've got some pictures on my Twitter of me strapping my laptop into the back of my car so I can continue do-- running inference while I'm commuting to and from work.

[11:46](https://www.youtube.com/watch?v=am_oeAoUhew&t=706s) And in this world, you have to kind of build for that expectation that context will get paged out over time. We need to be continually refreshing context as the agent goes about doing a task.

[12:00](https://www.youtube.com/watch?v=am_oeAoUhew&t=720s) And the ways we can do that are by having reviewer agents look at the code along the way through the lens of what it means to be successful, right?

[12:09](https://www.youtube.com/watch?v=am_oeAoUhew&t=729s) We have security and reliability review agents in our code base that are continually running as part of every push in CI that look at those documentations and the proposed patch and do simple things like say, are there timeouts and retries on this bit of network code?

[12:26](https://www.youtube.com/watch?v=am_oeAoUhew&t=746s) Has the code that has been introduced have a secure interface that is impossible to misuse?

[12:32](https://www.youtube.com/watch?v=am_oeAoUhew&t=752s) I'm sure everyone here has been paged at some point for network code that failed in production causing an outage that could have been remediated by a retry and a timeout.

[12:42](https://www.youtube.com/watch?v=am_oeAoUhew&t=762s) And I know I'm guilty of putting that retry and timeout in, merging the bug fix, and otherwise ignoring that. I am not a reliable reviewer or author of code with respect to this non-functional requirement.

[12:56](https://www.youtube.com/watch?v=am_oeAoUhew&t=776s) However, taking the time to write some docs, write a lint that is bespoke to my code base that is gonna look at every time I call fetch to make sure that there's a retry and a timeout wrapped around it, means I've durably solved this problem, and I'm able to do it 'cause I lean on this axiom that

[13:14](https://www.youtube.com/watch?v=am_oeAoUhew&t=794s) code is free, that the agents are able to do a good job, that I can completely migrate the code base to solve this problem durably once and for all.

[13:23](https://www.youtube.com/watch?v=am_oeAoUhew&t=803s) And in order to kind of operate in this way, we need to step back and look at the durable classes of failures that the agents and the humans in the code base are making time after time, figure out why we're spending time on it, devise a solution to systematically eliminate this class of misbehavior, and then continue to

[13:45](https://www.youtube.com/watch?v=am_oeAoUhew&t=825s) observe, refine, and make additional choices on those non-functional requirements. One really neat trick I use here is that you can write tests about the source code as well that are separate from lints, right?

[14:00](https://www.youtube.com/watch?v=am_oeAoUhew&t=840s) If we know that context is limited, we can write a test that limits the fact that files are no longer than 350 lines. We're adapting our code base to the harness, to the models, to do a little bit of engineering to be context efficient and squeeze more juice out of the model capability that we have today.

[14:22](https://www.youtube.com/watch?v=am_oeAoUhew&t=862s) The other things we can think about are providing good error messages that give actual remediation steps to the model and to humans for how to proceed next. It's not enough to say we've got a lint failure because we're awaiting in a loop, or that we have an unknown at this deep part of the code base, and why

[14:43](https://www.youtube.com/watch?v=am_oeAoUhew&t=883s) is the model writing a function called isRecord? What we need to do is provide a prompt via a lint or a test failure that says, "No, no, no, you shouldn't have an unknown here at all because we parse, don't validate at the edge, and you certainly have a type here which was derived from Zod load-bearing infrastructure

[15:03](https://www.youtube.com/watch?v=am_oeAoUhew&t=903s) for our AI future." You can just prompt things. Everything I've talked about here today is a prompt. You can do this without touching the model weights at all.

[15:19](https://www.youtube.com/watch?v=am_oeAoUhew&t=919s) Kind of a funny digression here is it seems like each advancement we've had in the complexity of the way we write code to interact with these models comes from both increasing capability in the models and increasingly niche ways for injecting prompts into those models.

[15:37](https://www.youtube.com/watch?v=am_oeAoUhew&t=937s) Prompts, I'm sure you're aware, are prompts. Powers, prompts. Rules files, prompts. Skills, prompts. These lint error messages that I am talking about, prompts. Review agents that inject comments onto the PR that we require the agent to address before it is able to propose it for merge, prompts.

[15:57](https://www.youtube.com/watch?v=am_oeAoUhew&t=957s) You're gonna find lots of ways to insert prompts into your code, and one way you can do that is by embedding agent SDKs into your tests that are gonna review the code base for acceptability using prompts that get embedded into the code.

[16:13](https://www.youtube.com/watch?v=am_oeAoUhew&t=973s) And if I find myself spending a ton of time writing prompts, we can actually shell out to the agent for that as well. Uh, I've pointed Codex at all of the prompting cookbooks we have on the OpenAI developer guide and told it to synthesize a skill out of them for how to write prompts, which means when I

[16:31](https://www.youtube.com/watch?v=am_oeAoUhew&t=991s) find a need to write prompts in order to improve my agent performance locally in the code, I use the skill to write prompts that I wrote with the agent looking at the prompts to write the prompts [laughs]

[16:42](https://www.youtube.com/watch?v=am_oeAoUhew&t=1002s) . All the leverage that you're encoding in, in to your repository, your team, and the agents in this way stacks incredibly well. To kind of pull back to this idea that a single product-minded engineer on my team was able to give us a big lift.

[17:03](https://www.youtube.com/watch?v=am_oeAoUhew&t=1023s) They know what it means to write a good QA plan. To write a good QA plan, though, you have to document all the features that you have, the critical user journeys, and how users engage with your applications, web apps, APIs, and services.

[17:17](https://www.youtube.com/watch?v=am_oeAoUhew&t=1037s) Once you write those down on how to write a good QA plan with the expectation that all user-facing work has a QA plan, now a review agent is able to assert expectations around what it means to prove that you have effectively written the feature.

[17:33](https://www.youtube.com/watch?v=am_oeAoUhew&t=1053s) A QA plan indicates what media should be attached to the PR for the humans and agents to know that you've done a good job, which has the consequence of me trusting the output more, needing to shoulder surf the agent less, and removing myself from the loop even more to delegate more and more of the work to agents.

[17:53](https://www.youtube.com/watch?v=am_oeAoUhew&t=1073s) And all of this is just making sure the agents have the tools and tokens and context to do the full job, to remove myself from the need as a synchronous driver.

[18:07](https://www.youtube.com/watch?v=am_oeAoUhew&t=1087s) The models crave tokens. We can operationalize our code base to give them tokens to drive them forward using sub-agents and all these other techniques to refine the agent output.

[18:20](https://www.youtube.com/watch?v=am_oeAoUhew&t=1100s) I'm excited to let you all know today, in the way you all do, that you can just go build things. Do not hesitate to remove yourselves from the loop by getting the agents to do the full job, because they can.

[18:32](https://www.youtube.com/watch?v=am_oeAoUhew&t=1112s) Thank you.

[18:34](https://www.youtube.com/watch?v=am_oeAoUhew&t=1114s) Very excited to bring on our guest. We've got Ryan Lopopolo today. He just gave the keynote. Um, very exciting speaker. The [REDACTED:gender] is full send hyper engineering at OpenAI.

[18:46](https://www.youtube.com/watch?v=am_oeAoUhew&t=1126s) So, uh, a little bit of background. We did a Latent Space episode with him. We shipped it the other day. The, the story, he wrote this great article called Harness Engineering, and we're like, wow, this is pure gold.

[18:57](https://www.youtube.com/watch?v=am_oeAoUhew&t=1137s) We have him on the podcast. He's a token billionaire spending over a billion output tokens a day. That's like over $1,000. So, you know, [REDACTED:gender] is really living it.

[19:07](https://www.youtube.com/watch?v=am_oeAoUhew&t=1147s) Uh, we wanna keep this exciting, ask good questions, ask interesting stuff, ask things that people can learn from. But, you know, let's welcome Ryan onto the stage. [claps]

[19:20](https://www.youtube.com/watch?v=am_oeAoUhew&t=1160s) Hi, folks. How's it going? Excited to be here. Uh, London has been fantastic and, uh, excited to kinda walk through what it is, uh, that we do and how we work here.

[19:29](https://www.youtube.com/watch?v=am_oeAoUhew&t=1169s) I think you gotta come on this way.

[19:30](https://www.youtube.com/watch?v=am_oeAoUhew&t=1170s) Oh, I do. I do.

[19:31](https://www.youtube.com/watch?v=am_oeAoUhew&t=1171s) The camera is just here, so-

[19:32](https://www.youtube.com/watch?v=am_oeAoUhew&t=1172s) I got blinded by the QR code

[19:33](https://www.youtube.com/watch?v=am_oeAoUhew&t=1173s) ... it will be close to us.

[19:33](https://www.youtube.com/watch?v=am_oeAoUhew&t=1173s) So we're good. [laughs]

[19:35](https://www.youtube.com/watch?v=am_oeAoUhew&t=1175s) Okay. So background, we have about an hour. Um, scan this QR code. You should get Slido. Slido will let you ask questions. If you see interesting stuff, you can thumbs them up and we'll try to get through them.

[19:48](https://www.youtube.com/watch?v=am_oeAoUhew&t=1188s) Unfortunately, the first one, I can't super do, but let's just kick it off. Ryan, can you show us your actual working setup- [laughs] ... with no laptop? Um, so-

[19:57](https://www.youtube.com/watch?v=am_oeAoUhew&t=1197s) Uh, yeah, uh, here. Beach. [laughs] Margarita. Linear, right? [laughs]

[20:04](https://www.youtube.com/watch?v=am_oeAoUhew&t=1204s) Oh, wow. Um, I'll say watch, watch the podcast we put out. We go through some of the work. But if you wanna talk about it, I guess, without actually showing us what's your, what's your workflow like, what's your setup?

[20:14](https://www.youtube.com/watch?v=am_oeAoUhew&t=1214s) How do you, how do you approach a task?

[20:16](https://www.youtube.com/watch?v=am_oeAoUhew&t=1216s) Sure. So, uh, the way me and my team work is to start with tickets, right? We have chunks of work that we want to do, features we want to add to our apps, reliability work that we want to do.

[20:30](https://www.youtube.com/watch?v=am_oeAoUhew&t=1230s) Uh, we give that ticket to an agent along with a couple of skills that enable it to manipulate our app. Uh, we want the entry point to the development process to be Codex, not an environment which we build around it.

[20:44](https://www.youtube.com/watch?v=am_oeAoUhew&t=1244s) So we kinda do things, um, outside in, right? Like Codex is the entry point, the same way you would be, and we give it tools, we give it instructions on how to cook.

[20:53](https://www.youtube.com/watch?v=am_oeAoUhew&t=1253s) So rather than, like, creating a shell that our app and Codex gets spawned into, we have a skill that teaches Codex how to launch the app, that teaches Codex how to spin up that local observability stack to give it logging and telemetry.

[21:06](https://www.youtube.com/watch?v=am_oeAoUhew&t=1266s) We give it a skill that enables it to, uh, boot up Chrome DevTools and attach to the application with a, you know, local CLI that will connect via some daemon that we have.

[21:19](https://www.youtube.com/watch?v=am_oeAoUhew&t=1279s) So the whole way we have set up the repository and all of the local dev tools is for Codex to invoke them first. Um, that means we have kind of like a bunch of little mini harnesses within the code base that make it really easy for us to slot in additional guardrails.

[21:34](https://www.youtube.com/watch?v=am_oeAoUhew&t=1294s) Uh, you know, a big package of custom ESLint rules which get wired into every pnpm package in the workspace. We have another sort of local dev harness that allows us to add sort of like higher level wholesome tests that assert the structure of the code itself rather than, like, either the syntax or the behavior of the code.

[21:55](https://www.youtube.com/watch?v=am_oeAoUhew&t=1315s) Things like, you know, package privacy, dependency edges between different layers of our stack, these sorts of things. Uh, making sure that, you know, across multiple files, Zod schemas are deduplicated, that there's a single canonical implementation of like our async helpers, uh, these sorts of things.

[22:14](https://www.youtube.com/watch?v=am_oeAoUhew&t=1334s) Because, you know, the way we have seen the agents work is to sometimes optimize for local coherence of a package rather than using like our shared utilities and things like that.

[22:24](https://www.youtube.com/watch?v=am_oeAoUhew&t=1344s) So having observed that behavior, we kinda have built a bunch of little pseudo linter source code verification things that shake out some of that bad behavior, so the humans don't get distracted paying attention to that in reviews, stuff like that.

[22:39](https://www.youtube.com/watch?v=am_oeAoUhew&t=1359s) But, uh, the setup optimizes for the agent to do the job and for the humans to not have to keep track of the high churn in the code base.

[22:48](https://www.youtube.com/watch?v=am_oeAoUhew&t=1368s) Um, we kinda centralize our leverage around 5 to 10 skills. Uh, we don't go super wide on skills, preferring to make the existing skills better, because at least I find that the infrastructure within the repository, all the local developer tools, change super frequently, uh, and I don't really have the bandwidth to keep track of this.

[23:10](https://www.youtube.com/watch?v=am_oeAoUhew&t=1390s) So we hide all that complexity beneath the skills that the human has to invoke and let the agent just kinda figure it out. One, one kinda neat thing here is, um, when we moved from using, uh, Chrome DevTools Protocol directly to having this like daemon thing, like I didn't know that had happened for like three weeks.

[23:28](https://www.youtube.com/watch?v=am_oeAoUhew&t=1408s) Uh, it was like totally fine because Codex was able to do the thing, uh, you know, with the documentation and things that we had in place.

[23:35](https://www.youtube.com/watch?v=am_oeAoUhew&t=1415s) And part of this you can get more detail in your article. So some background, you wrote a great piece called Harness Engineering. There's a whole section in there on how you thought about skills, thousands of skills versus simplifying it to just quite a few.

[23:48](https://www.youtube.com/watch?v=am_oeAoUhew&t=1428s) But okay, uh, continuing on, how do you stop yourself from over-engineering harnesses? And a little bit of a similar follow-up is, do you often build small tools for yourself, if ever?

[24:01](https://www.youtube.com/watch?v=am_oeAoUhew&t=1441s) Uh, do you, do you build custom tools?

[24:04](https://www.youtube.com/watch?v=am_oeAoUhew&t=1444s) Yeah. So, uh, I think this is kinda gesturing in the direction of the bitter lesson here, right? Which is, how do I make sure the work that I do isn't like completely obsoleted by an increase in model capability?

[24:15](https://www.youtube.com/watch?v=am_oeAoUhew&t=1455s) And the way I have thought about that is doing sort of the bare minimum amount of context management to kind of pull in requirements, uh, for the agent to do an acceptable job over the course of its work.

[24:28](https://www.youtube.com/watch?v=am_oeAoUhew&t=1468s) And context is a thing that I don't think will ever be obsoleted, right? Like the, the models must be told, like- The requirements of the task, which guardrails to pay attention to, these sorts of things.

[24:40](https://www.youtube.com/watch?v=am_oeAoUhew&t=1480s) So a good harness is really operationalized around giving the model text at the right time so it can look at the work it has done and the information around what a good job looks like.

[24:51](https://www.youtube.com/watch?v=am_oeAoUhew&t=1491s) And, you know, fundamentally, the models are trained to follow instructions. All the harness should do is surface instructions to the model at the right time. So we do wanna minimize that too, right?

[25:03](https://www.youtube.com/watch?v=am_oeAoUhew&t=1503s) You don't wanna front load all those instructions because then you kind of like overwhelm the agent, but all of these sort of requirements around what a good job do need to be paid attention to over the entire course of a PR, right?

[25:15](https://www.youtube.com/watch?v=am_oeAoUhew&t=1515s) So figuring out ways to either defer or just-in-time surface those instructions is kind of what a, a good harness should do, right? If you know that, uh, you want your React components, right, to be decomposed so that they make good snapshot tests for individual, more stateless pieces, right, you don't need to load that up front.

[25:37](https://www.youtube.com/watch?v=am_oeAoUhew&t=1537s) Instead, you should kind of let the agent cook and prototype and experiment with the UI you wanna build, and then at lint or test time say, "Okay, you've done the work.

[25:46](https://www.youtube.com/watch?v=am_oeAoUhew&t=1546s) In order to finish it, you have to break this apart so that your components are small and as stateless as possible, and have local dependencies on hooks instead of prop drilling," or whatever it is that you want, uh, the code to look like.

[25:57](https://www.youtube.com/watch?v=am_oeAoUhew&t=1557s) And then the agent will say, "Oh, this is a new instruction for me. Let me take the patch as written, modify it to make sure that it adheres to the instructions," and then up it goes to GitHub.

[26:06](https://www.youtube.com/watch?v=am_oeAoUhew&t=1566s) And this sort of thing is not gonna be obsoleted by increases in model capability. It's really just about getting that right text, that right context to the agent at the right time.

[26:17](https://www.youtube.com/watch?v=am_oeAoUhew&t=1577s) Can we talk about an example of a good harness? So a lot of people are asking about the Codex model, the Codex harness. How does that compare to other harnesses?

[26:26](https://www.youtube.com/watch?v=am_oeAoUhew&t=1586s) So Claude Code, OpenCode, uh, how do you guys take these decisions into play? You don't work directly on Codex, but if there's you can-- if there's stuff you can speak about, about the Codex harness, what you guys see as you architect it out.

[26:40](https://www.youtube.com/watch?v=am_oeAoUhew&t=1600s) Yeah. So one thing that I think is super powerful is this notion that the labs are not just post-training the models, but post-training the models in the context of the harness in which they are primarily deployed in, right?

[26:53](https://www.youtube.com/watch?v=am_oeAoUhew&t=1613s) Like, the apply_patch tool or, like, the specific quoting semantics of how to invoke the bash tool are, like, in the loop for the post-training process for the harnesses from the labs, which means, like, there is leverage to be had by depending on these sort of, like, first party harnesses directly.

[27:10](https://www.youtube.com/watch?v=am_oeAoUhew&t=1630s) At least this is what I believe. Uh, and as such, kind of being able to direct through them via things like the SDK or manipulating the Codex app server directly means you kind of get to ride the wave of all that leverage in post-training.

[27:26](https://www.youtube.com/watch?v=am_oeAoUhew&t=1646s) Instead, focus on the parts that you care about, which is, like, what correct code looks like. Um, I kind of have high confidence that things like Claude Code and Codex will continue to get better.

[27:38](https://www.youtube.com/watch?v=am_oeAoUhew&t=1658s) Uh, that is the responsibility of, like, the teams working on these coding agents. So in my role, where I don't really want to focus on the coding harness at all, is figuring out ways to plug into them in ways that, um, kind of, like, steer the agent.

[27:55](https://www.youtube.com/watch?v=am_oeAoUhew&t=1675s) That means my job can k- sort of, like, move up to thinking about differences in model behavior between releases rather than deeply understanding the nuts and bolts of the harness.

[28:05](https://www.youtube.com/watch?v=am_oeAoUhew&t=1685s) Instead, I can think about what it means to, you know, drive the behavior that I want verse, uh, based on the observed behavior rather than, like, the inner mechanics of the thing.

[28:14](https://www.youtube.com/watch?v=am_oeAoUhew&t=1694s) It's a perfect follow-up to the next question, which is, uh, do you have any recommendations for collaboration platforms? So when you're in the software development life cycle, is there any platform that you use for agents, engineers, developers, all to collaborate on working on anything?

[28:29](https://www.youtube.com/watch?v=am_oeAoUhew&t=1709s) Any tips? Any tools?

[28:32](https://www.youtube.com/watch?v=am_oeAoUhew&t=1712s) Yeah. So in this world, it has largely been just markdown files in the repository and GitHub. They have been the primary sort of hub and spoke sort of thing.

[28:46](https://www.youtube.com/watch?v=am_oeAoUhew&t=1726s) If you think about collaborating on a document, like you open Google Docs, you write something, you ask for feedback, people comment, you apply suggestions, these sorts of things, this is kind of like a little clean room environment just for this work artifact that you're producing.

[29:01](https://www.youtube.com/watch?v=am_oeAoUhew&t=1741s) Like a PR kind of has a similar purpose, so we kind of treat that as a big hub and spoke broadcast domain where all of the agents and humans collaborate together.

[29:12](https://www.youtube.com/watch?v=am_oeAoUhew&t=1752s) Uh, and because we optimize for throughput, we don't block on any sort of, like, contribution to that. Like, folks can either review or not, agents can either review or not.

[29:21](https://www.youtube.com/watch?v=am_oeAoUhew&t=1761s) The implementation agent can acknowledge, defer, or reject any feedback that it gets, uh, really allowing each participant in the production of diffs to kind of make their own judgments around what it means to deliver, receive, respond to feedback.

[29:37](https://www.youtube.com/watch?v=am_oeAoUhew&t=1777s) Uh, and this has the nice property of, like, not putting the model in a box in a bunch of places. We want them to use their good reasoning sort of thing.

[29:47](https://www.youtube.com/watch?v=am_oeAoUhew&t=1787s) So being super prescriptive around, like, every bit of feedback must be addressed can kind of have this, like, catastrophic failure mode of your coding agent being bullied by all of the reviewers when really we want a bias toward code being accepted, not perfect, not drowning in minutia and these sorts of things.

[30:06](https://www.youtube.com/watch?v=am_oeAoUhew&t=1806s) How should people get started with using coding agents? People that have been using a lot of-- doing a lot of manually written code, how, how do they start to transition?

[30:15](https://www.youtube.com/watch?v=am_oeAoUhew&t=1815s) What should they offload? How do they kind of come over that barrier of, "Okay, I'm still checking every PR, I'm copy pasting from Codex"? W- How should, like, the average engineer start to use these tools?

[30:28](https://www.youtube.com/watch?v=am_oeAoUhew&t=1828s) I think there's two ways to approach this problem. One is to start using the coding agents to improve your confidence in the code itself as it is written today, right?

[30:39](https://www.youtube.com/watch?v=am_oeAoUhew&t=1839s) I think we would all agree that, like, more tests is probably a good thing, right? To assert the... Our programs are well specified and behave correctly as our users interact with them is a good thing.

[30:51](https://www.youtube.com/watch?v=am_oeAoUhew&t=1851s) Uh, and the agents are super good at looking at the existing code with some context around how it is meant to be used, and writing tests, uh, that assert that behavior.

[31:00](https://www.youtube.com/watch?v=am_oeAoUhew&t=1860s) So kinda using this to improve your confidence in the quality of the code will also increase the agent's ability to successfully navigate it, which means you don't have to worry as much around doing super detailed review of the agent output.

[31:16](https://www.youtube.com/watch?v=am_oeAoUhew&t=1876s) The other way to think about this is to look at how you are spending your time. Is it, you know, staring at your editor writing code? Is it waiting for tests to run?

[31:26](https://www.youtube.com/watch?v=am_oeAoUhew&t=1886s) Is it waiting for human review feedback? Is CI slow and you're, like, waiting on that? Maybe you have a ton of flaky tests. And using the agents to incrementally automate the parts where you are spending your time.

[31:40](https://www.youtube.com/watch?v=am_oeAoUhew&t=1900s) 'Cause ultimately, the high leverage parts of our jobs is to define the work that must be done, prioritize and schedule that work, and then effectively empower folks on our team to do that work.

[31:52](https://www.youtube.com/watch?v=am_oeAoUhew&t=1912s) Uh, and the more and more we can delegate and move into sort of this, like, sequencing and orchestration role, even if, if you just think about, like, managing your teams, right?

[32:02](https://www.youtube.com/watch?v=am_oeAoUhew&t=1922s) The more parallel and the more, like, deeper individual executions of those delegations we're able to do, right? If I put primitives in place that make it super easy to, like, spin up ways to res- respond to events on my Kafka queue, right?

[32:16](https://www.youtube.com/watch?v=am_oeAoUhew&t=1936s) Like, I don't really need to be in the weeds with every engineer making sure they, like, implement a consumer correctly, right? And these same sort of, like, building block style techniques apply really well to the agents and stack really well, too.

[32:29](https://www.youtube.com/watch?v=am_oeAoUhew&t=1949s) A fun one. How do you work with agents in your car? [laughs]

[32:34](https://www.youtube.com/watch?v=am_oeAoUhew&t=1954s) Um, so I have not used the new, uh, voice mode that launched in CarPlay, uh, recently. Uh, not ready for that. But, uh, usually what I'll do is kick off, um, a task, uh, right before I leave the office, uh, tether my laptop to my phone, buckle it into the backseat, and kinda let it cook in the

[32:54](https://www.youtube.com/watch?v=am_oeAoUhew&t=1974s) 30 minutes it takes me to get home. Uh, most of the time, with the skills we invoke that tell the agent, you know, you're operating on a task, you go until the tests are green, uh, you know, I don't have to reach back there and poke yes, continue onto the thing.

[33:06](https://www.youtube.com/watch?v=am_oeAoUhew&t=1986s) Uh, and I'm basically able to more fully saturate, you know, my day with token consumption. Um, the dream here is that I actually have 50 agents running 24/7, and I don't have to interact with them at all.

[33:21](https://www.youtube.com/watch?v=am_oeAoUhew&t=2001s) Uh, and the way to do that is to define the work well, figure out ways for it to automatically be scheduled, and remove myself from having to click the button, right?

[33:30](https://www.youtube.com/watch?v=am_oeAoUhew&t=2010s) Every time I have to type continue to the agent is, like, a failure of the harness to provide enough context around what it means to continue to completion.

[33:39](https://www.youtube.com/watch?v=am_oeAoUhew&t=2019s) Wow. Good, good statement at the end there. [laughs] Every time you have to interact with the agent is a failure. Okay, so the following question kind of scales this out, right?

[33:47](https://www.youtube.com/watch?v=am_oeAoUhew&t=2027s) As your org knowledge map scales, what practical steps do you have to, like, enable progressive disclosure? So as you have a larger and larger code base, as you have more people, how do you scale your agents to work better with this?

[34:01](https://www.youtube.com/watch?v=am_oeAoUhew&t=2041s) Yeah. So when I sort of initially started this project that I was working on, blank repository, create Electron app, right? You know, VEAP, single package, all this sort of stuff, and eventually ended up with a mess, right?

[34:16](https://www.youtube.com/watch?v=am_oeAoUhew&t=2056s) Because there's no package privacy that allows me to enforce invariants around what APIs are public versus which ones are not. The agent didn't have, like, concrete hooks in the file system to determine which domains were separate from the other ones.

[34:31](https://www.youtube.com/watch?v=am_oeAoUhew&t=2071s) So we ended up going, like, full 10,000 engineer organization heavy on the architecture, 750 packages in the pnpm workspace, isolated by business logic domain or layer of the stack, individual small util packages that encapsulate reusable functionality that we lint on being used, that we can encode leverage in.

[34:53](https://www.youtube.com/watch?v=am_oeAoUhew&t=2093s) And I do think that, like, in this world, even if you don't actually have microservices, structuring your repositories in ways that you can actually scope, like, the directory subtree you are looking in to be able to do most of the change helps.

[35:09](https://www.youtube.com/watch?v=am_oeAoUhew&t=2109s) Uh, and, you know, code in the file system is also text, which means it's effectively prompts that you're giving to your coding agent. Uh, so making the code as much the same as possible kind of makes it so that regardless of where in the repository your agent is looking, it develops a ton of transferable context, right?

[35:30](https://www.youtube.com/watch?v=am_oeAoUhew&t=2130s) Like, you should have one way to, like, do a bounded concurrency helper. You should have one way to construct a observable and instrumented side effectful command. You should have one ORM, right?

[35:44](https://www.youtube.com/watch?v=am_oeAoUhew&t=2144s) Like, you should have one programming language. You should have one way of writing CI scripts. You should have one way of adding additional lint rules, these sorts of things.

[35:50](https://www.youtube.com/watch?v=am_oeAoUhew&t=2150s) Because it means that, like, the tokens that you want the model to produce are easier to predict and more consistently predicted regardless of where it looks. Um, so I would say figure out ways to structure the code so it is local to a subtree in the repository for most of the ways you would interact with that system,

[36:08](https://www.youtube.com/watch?v=am_oeAoUhew&t=2168s) and then figure out a way to use these agents to completely migrate the code base to be the same. You know, empower someone on your team to be a dictator, to say, "This is the way it must be done," right?

[36:17](https://www.youtube.com/watch?v=am_oeAoUhew&t=2177s) Or, you know, figure that out together. And, you know, write it down, wr- m- evolve the code so that it reflects that reality, these sorts of things.

[36:26](https://www.youtube.com/watch?v=am_oeAoUhew&t=2186s) We've got a few questions on code review.

[36:28](https://www.youtube.com/watch?v=am_oeAoUhew&t=2188s) Sure.

[36:29](https://www.youtube.com/watch?v=am_oeAoUhew&t=2189s) How do you approach code review now that you have such high velocity? Uh, do you just not read the code? Do you just test, trust the test coverage? Uh, how do you write good tests?

[36:38](https://www.youtube.com/watch?v=am_oeAoUhew&t=2198s) How do you offload that stigma of, like, you know, you have a mental blocker, I need to manually check everything before I merge PRs?

[36:46](https://www.youtube.com/watch?v=am_oeAoUhew&t=2206s) So that same sort of idea where you have to look at where you're spending your time and figure out ways to spend less of it. Uh, you know, when we started, right, the first thing to do was figure out how to get the agent reliably producing code that we would accept.

[37:02](https://www.youtube.com/watch?v=am_oeAoUhew&t=2222s) And a big challenge we ran into is with each engineer producing three to five PRs per day, even on a team of three, merge conflicts were super miserable, right?

[37:13](https://www.youtube.com/watch?v=am_oeAoUhew&t=2233s) Because these PRs tended to be pretty big. We were working on the same parts of the code base. So that's where we moved in two directions. One was to, like, tree out the code a bit more to minimize these merge conflicts, but also minimize the amount of time PRs were open, so that we were, uh, reducing the

[37:30](https://www.youtube.com/watch?v=am_oeAoUhew&t=2250s) likelihood of a merge conflict actually occurring. And the reason PRs were staying open so long was because we needed code review, uh, because humans were being the blocker in this scenario.

[37:43](https://www.youtube.com/watch?v=am_oeAoUhew&t=2263s) So in order to do that piece automatically, I essentially asked every engineer on the team to take one day a week, Fridays, we called it Garbage Collection Day, where our entire job was to take every bit of slop we had observed over the course of the week that was making a PR difficult to merge, and figure out

[38:06](https://www.youtube.com/watch?v=am_oeAoUhew&t=2286s) ways to categorically eliminate it from ever happening in the first place, which is where we kind of started closing this loop between the feedback that humans were giving on the PR indicates some context failure on behalf of the agent, getting that into the repository, and then figuring out ways to automatically prompt inject the agent so that it

[38:24](https://www.youtube.com/watch?v=am_oeAoUhew&t=2304s) would self-heal when it produced this bad behavior. And this is kind of how you go from synchronous human time spent giving feedback as code review comments, to documentation in the repository, to automatically surfacing this documentation either via a failing test or a reviewer agent who is primed to review the code as written in the context of these

[38:44](https://www.youtube.com/watch?v=am_oeAoUhew&t=2324s) docs. But all of that happens by putting those docs in a single place that all these processes are able to attach to. Um, you know, we kind of asked folks to basically bucket the types of review feedback they were giving into, like, um, like the persona they were operating as.

[39:01](https://www.youtube.com/watch?v=am_oeAoUhew&t=2341s) Like front end architect, you know, reliability engineer, scalability sort of thing. And then basically for each of those personas, we spun up a review agent that gets triggered on every push that says, "Is this code good?

[39:13](https://www.youtube.com/watch?v=am_oeAoUhew&t=2353s) Surface any P2s or above that would block this PR from merging based on these documentation that says what good looks like." Uh, and with that, and just continuously appending to these files, we started to see slop reduced, reduced, reduced.

[39:28](https://www.youtube.com/watch?v=am_oeAoUhew&t=2368s) People have questions about your billion tokens. Where do you think those are split up? So how much of it is on code review? Where, where is the majority of that usage coming from?

[39:38](https://www.youtube.com/watch?v=am_oeAoUhew&t=2378s) And a follow-up, for people that are just getting started, say they have- they've jumped and done a $200 pro plan, right? If you had to cut your usage by a fifth, how should people maximize their usage, right?

[39:51](https://www.youtube.com/watch?v=am_oeAoUhew&t=2391s) You run into usage limits. Um, you know, you don't want to just copy paste a million lines of code every six hours, no prompt hit- prompt cache hit. But how should we, how should we think about that?

[40:01](https://www.youtube.com/watch?v=am_oeAoUhew&t=2401s) Yeah. So I would say probably a th- it's probably a third, a third, a third between, like, planning, ticket curation, documentation, implementation, and stuff that runs in CI.

[40:18](https://www.youtube.com/watch?v=am_oeAoUhew&t=2418s) Do you use plan mode?

[40:20](https://www.youtube.com/watch?v=am_oeAoUhew&t=2420s) Uh, we- uh, I've used ExecPlans, which was kind of like an early version of this that we published, which is sort of like a proto skill that says, "This is how you should structure a plan with milestones and acceptance criteria."

[40:32](https://www.youtube.com/watch?v=am_oeAoUhew&t=2432s) Um, haven't really used plan mode as part of the harness at all. My, my sort of expectation here is that I should be able to drop a ticket in and have it do the job anyway without diverting through a plan.

[40:43](https://www.youtube.com/watch?v=am_oeAoUhew&t=2443s) Uh, because most of the time I'm never gonna read it anyway. [laughs] Uh, so I find that if you do use a plan and you approve it without reading it at all, you're actually encoding a bunch of instructions that you don't necessarily want followed.

[40:55](https://www.youtube.com/watch?v=am_oeAoUhew&t=2455s) Uh, so if you are gonna use plans, my recommendation is to push those up as single PRs with just the plan, where you actually have human review every line of it and, like, block on human approval before they get merged and then kicked off.

[41:10](https://www.youtube.com/watch?v=am_oeAoUhew&t=2470s) Uh, because it's- you're effectively potentially wasting your time on a rollout with instructions that, like, are bad. Uh, so you wanna kind of, like, minimize the time that happens.

[41:20](https://www.youtube.com/watch?v=am_oeAoUhew&t=2480s) But I do think that, uh, kind of getting tokens to be spent in CI is a necessary part here because writing code no longer is the hard part. Like, getting code accepted and advancing the code and product forward is, like, what it takes to make that written code be valuable.

[41:38](https://www.youtube.com/watch?v=am_oeAoUhew&t=2498s) And, you know, we kind of have all heard the aphorism that, like, you know, senior engineers give good code reviews. Like, we expect our senior engineers as agents to do the same. [laughs]

[41:49](https://www.youtube.com/watch?v=am_oeAoUhew&t=2509s) Uh, someone asked, "Is code a disposable build artifact?"

[41:53](https://www.youtube.com/watch?v=am_oeAoUhew&t=2513s) Yes.

[41:53](https://www.youtube.com/watch?v=am_oeAoUhew&t=2513s) Yes. [laughs]

[41:55](https://www.youtube.com/watch?v=am_oeAoUhew&t=2515s) Uh, I think we, we touch on this with, uh, Symphony, which is sort of this agent orchestrator that we released. This idea that, you know, we can publish a library that's actually a super well-defined spec that the code is a compiled artifact of.

[42:11](https://www.youtube.com/watch?v=am_oeAoUhew&t=2531s) And I think, like, using LLM as fuzzy compiler is, like, an interesting mental model to have, right? Like, all of the context that we're putting in the code base for Harness engineering is effectively, like, constraints and optimization passes on which code is acceptable to build in the first place.

[42:31](https://www.youtube.com/watch?v=am_oeAoUhew&t=2551s) Uh, and this is pretty similar to, like, the static analysis and optimization passes that something like LLVM would do in the process of compiling Rust code. Uh, and sort of- Swapping out one model for another is sorta like changing your code generation backend from, you know, LLVM to Cranelift in the Rust compiler.

[42:52](https://www.youtube.com/watch?v=am_oeAoUhew&t=2572s) And you would expect that all of the sort of rules around what acceptable Rust code looks like produce valid, sound machine code out the back, even if the generation process is different and you end up with different x86 instructions.

[43:07](https://www.youtube.com/watch?v=am_oeAoUhew&t=2587s) So same sorta mindset for LLMs swapping out different models sorta thing. We want the structure around the code to basically limit

[43:17](https://www.youtube.com/watch?v=am_oeAoUhew&t=2597s) how it is written to things that would be acceptable to us.

[43:21](https://www.youtube.com/watch?v=am_oeAoUhew&t=2601s) At a high level, can you give us a picture of what future you're building for? Does context still matter? How do people do engineering? Harness engineering, context engineering. What does the future look like?

[43:35](https://www.youtube.com/watch?v=am_oeAoUhew&t=2615s) Sorta the, the future that I wanna build toward here is where

[43:40](https://www.youtube.com/watch?v=am_oeAoUhew&t=2620s) I'm able to take a token budget and a

[43:45](https://www.youtube.com/watch?v=am_oeAoUhew&t=2625s) quarter, a half, or a year's worth of work,

[43:50](https://www.youtube.com/watch?v=am_oeAoUhew&t=2630s) take the human input to rank what is most important, success metrics, reliability metrics, give it to the machines, and have them continually work and advance my product forward, uh, without sort of, you know, my hands explicitly on the wheels at all.

[44:06](https://www.youtube.com/watch?v=am_oeAoUhew&t=2646s) We ... As we have gone through, like, very early prototyping to internal alpha, internal beta, external alpha, I kinda have felt that, like, new parts of the software engineering process have kinda, like, started from zero, and we've had to build up capability.

[44:23](https://www.youtube.com/watch?v=am_oeAoUhew&t=2663s) Kinda like these, like, you know, pentagonal, like, personality charts, right? Where, like, I spike in this direction. Maybe I'm weak over here. And, you know, when we get to deployed software for the first time, right, the agent's ability to do, like, QA smoke testing on our built artifacts before they're promoted to distribution was weak.

[44:44](https://www.youtube.com/watch?v=am_oeAoUhew&t=2684s) We hadn't invested any time in this. There were no docs. There were no tools that the agents could use to, like, download the built artifact, launch it, poke around to make sure that our, like, most critical user journeys were well-validated and tested.

[44:56](https://www.youtube.com/watch?v=am_oeAoUhew&t=2696s) So because I don't wanna be touching the computer, we needed to figure out, like, ways for the agents to build themselves tools to do that part. Uh, and

[45:07](https://www.youtube.com/watch?v=am_oeAoUhew&t=2707s) there's a whole universe of software engineering outside of writing code, right? Like, I am triaging user feedback. I'm triaging pages. I am making sure that we don't have any PII leaking in the logs in production.

[45:20](https://www.youtube.com/watch?v=am_oeAoUhew&t=2720s) I'm making sure that, like, the Twitter vibes are good and people are enjoying my software, that, uh, our user operations staff are supported with well-written runbooks that allow them to triage and mitigate high-volume user issues.

[45:35](https://www.youtube.com/watch?v=am_oeAoUhew&t=2735s) And then moving that into the code itself so they don't happen in the first place. And

[45:40](https://www.youtube.com/watch?v=am_oeAoUhew&t=2740s) as I no longer have to produce code, like, my mind can shift to these other higher level or more squishy activities, but the agents are good enough to do these things, too.

[45:49](https://www.youtube.com/watch?v=am_oeAoUhew&t=2749s) And figuring out how to, like, write down the processes and the acceptance criteria becomes, like, the sort of, like, meta programming part of the job using these agents.

[45:57](https://www.youtube.com/watch?v=am_oeAoUhew&t=2757s) I think that's a great way to end it. What an exciting future. Give it up for Ryan, guys.

[46:01](https://www.youtube.com/watch?v=am_oeAoUhew&t=2761s) Thank you, folks. [audience applauds] [upbeat electronic music]
