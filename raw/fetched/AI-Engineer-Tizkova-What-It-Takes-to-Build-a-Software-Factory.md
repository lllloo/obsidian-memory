---
title: "What It Actually Takes to Build a Software Factory — Tereza Tížková, Factory"
description: Tereza Tížková 說明 Factory 如何把模型路由、循序 worker、獨立驗證與選擇性載入 context 接成自主流程
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/vGCJ7diEtrw-what-it-actually-takes-build-software-factory
published: 2026-09-27
tags:
  - coding-agent
  - agent-framework
---

> [影片](https://www.youtube.com/watch?v=vGCJ7diEtrw)，上架日以台灣時間計。場次：AI Engineer World's Fair 2026（2026-06-29 至 2026-07-02）。AI Engineer 官方閱讀頁由 defuddle 轉存，導言從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-9ba06075c7046d62c104&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Tereza Tížková explains how Factory connects model routing, sequential workers, independent validation and selective context loading into an autonomous software lifecycle—and why codebase hygiene and human judgment still matter.

![](https://i.ytimg.com/vi/vGCJ7diEtrw/hqdefault.jpg)

## Slide chapters

31 slide and demo groups · Timestamps are approximate.

![Title slide with a historical photograph of a woman working on an early computer.](https://assets.ai.engineer/sites/aiecode2025/sha256/0ac3edb4bc16a77eb73f5ea5da507f34c7b21c4c726684fd23d74dd7af2ab23f.webp)

Rise of the Software Factory 0:16 Tereza introduces what it takes to build a software factory, alongside a historical photograph of a woman working on an early computer.

![A cycle runs from signal through triage, planning, execution and validation, with iteration; a dashboard appears alongside it.](https://assets.ai.engineer/sites/aiecode2025/sha256/eea71f3246fae78b58d5dfe31eb0c1962c471b07512baed52fb58d380f6db012.webp)

The software factory is the whole cycle of developing software that… 0:46 A software factory moves from signal through triage, planning, execution and validation, then loops back to iterate. Factory’s dashboard appears alongside the cycle.

![Timeline from 2021 to 2026 showing milestones in coding assistants, models, agent environments and software factories.](https://assets.ai.engineer/sites/aiecode2025/sha256/bac812072ba4de3e4493422033f314f8b38c048c709c1dccb14a9a8f98892ac2.webp)

The software factory wasn’t possible two years ago 2:05 The timeline traces the shift from autocomplete to code generation to long-running agent missions. Tížková credits larger context windows, better reasoning and environments where agents can work in isolation.

![Four statistics about engineering time, AI adoption and company performance appear beside a financial chart.](https://assets.ai.engineer/sites/aiecode2025/sha256/a837a939a6f9d49928c648455595cb69b2b65ef504f2f8a25771b9b39656870e.webp)

Adopting AI is not the same as being built on AI 2:54 Tížková argues for redesigning how teams work around AI. She cites an a16z study of 515 startups reporting 2× the revenue for firms that reorganized around AI compared with those that merely adopted it. The slide also reports that Accenture’s cash-flow multiple fell from 30× to 10× in recent years.

![Three columns describe an agnostic, autonomous and always improving software factory, with interface examples.](https://assets.ai.engineer/sites/aiecode2025/sha256/5e76ebe8370e0a3554fffab6d91bb2a0f9809c501ca0ae6ea6fa5c3a0a32e076.webp)

Build software factory like you’d build a team 3:48 Tížková compares bringing agents onto a team to onboarding engineers. Let them work with the team’s existing tools, set permissions for each person and task, and give them a well-documented codebase where they can learn and share skills.

![Section slide lists agnostic, autonomous, and always improving beside an orange abstract graphic.](https://assets.ai.engineer/sites/aiecode2025/sha256/f6c785c27fc67b6984c2c5c0f305ae8db6af917dbabd4a8a885d19cc27f1496b.webp)

Three principles of a software factory 5:03 Tížková recaps three principles for a software factory—agnostic, autonomous, and always improving—before turning to the first.

![Slide describes working across interfaces and using existing subscriptions, beside a chart of agent deployment domains.](https://assets.ai.engineer/sites/aiecode2025/sha256/1854d7e5d201f861a6622cfa6458cd9524d86952aecb5309e3aac2d2679c30ae.webp)

Software factory primitives for everyone 5:06 Software engineering accounts for 49.7% of agent tool calls in the chart. Tížková argues for one agent that can move between the cloud, a local machine, CI and an IDE while letting people keep their existing model subscriptions.

![Slide shows a Coinbase AI spending and token usage chart, notes on models and routing, and a token optimization meme.](https://assets.ai.engineer/sites/aiecode2025/sha256/f043285980d1bd65a6de877e0c8a02cba8bba0559c3e9227cf83bbebdd99d158.webp)

Token optimization 6:35 Near the end of Coinbase’s chart, AI spending falls from its peak while token usage reaches a new high. Tížková points to a cache hit rate rising from 5% to 60%, better default models and routing requests between models.

![Slide lists routing benefits and shows Factory Router benchmark comparisons for pass rate and session cost.](https://assets.ai.engineer/sites/aiecode2025/sha256/e9319750533036d160560d4ae592737d234f7ad6764b1d953a0adbac01a0cf5e.webp)

Routing, reliability, and speed 6:45 Factory Router cut session costs by 20% on Terminal-Bench 2 and 25% on Legacy-Bench while retaining 99% and 96% of Claude Opus 4.7’s pass rate, respectively. Routing also lets an agent switch providers if one fails or pick a faster model.

![Diagram follows a coding request through classifier signals, candidate scoring, and a selected model's task output.](https://assets.ai.engineer/sites/aiecode2025/sha256/415b1c00bb2964cef26bc735f174e907514dcd4eced4e8287714a3ef8e119679.webp)

The routing classifier 7:44 For a JWT refactor, the classifier scores three models using the request, recent tool calls and repository signals. All three clear the 0.70 quality threshold. The router picks Kimi K2.6 at 0.81 because it’s the cheapest qualifying model.

![Questions about routing overhead, misrouting, cost, model upgrades, and caching beside a classifier diagram.](https://assets.ai.engineer/sites/aiecode2025/sha256/263f7b5fe5248bfa67bceffdc09fc928e582b5f6f735a48d8d4add5d09c7e0c6.webp)

What if the routing is wrong? 8:39 A good router must classify tasks well enough to avoid frequent model switches. Tížková suggests that even switching to a more capable model mid-task may still be faster overall.

![A two-turn token diagram illustrates full-price input and discounted cached tokens.](https://assets.ai.engineer/sites/aiecode2025/sha256/28def3f03238a840a90c5a42c5570a4021566a816929084fdf9351f923bc6eb1.webp)

Caching discounts for end users 9:19 Factory hosts open models on dedicated compute and passes caching discounts to users. In the example, the second turn reuses 5,203 tokens billed at 10% cost; new tokens are billed at full cost.

![Agenda listing agnostic, autonomous, and always improving, with autonomous highlighted beside an orange graphic.](https://assets.ai.engineer/sites/aiecode2025/sha256/522a36256973dabe596ffacb0942655a93b85e743a0471b901e4f70c59236033.webp)

Software factory: autonomous 10:06 Tížková moves from agnosticism to autonomy, which she calls the core of the software factory.

![A progression from mathematical induction and code loops to training, tool, and software factory loops.](https://assets.ai.engineer/sites/aiecode2025/sha256/7310d5eef656990c806a69ae56676852f9c50147517a44ed2466603f29139c87.webp)

Loops have moved up a level 10:12 The hard part of an agent loop is defining when it’s done. A traditional loop checks a hand-written Boolean. In Tížková’s software factory, agents repeat the build and validation cycle until the work meets the spec, passes tests and review, and ships.

![A rotor logo design and 3D printer illustrate an agent-assisted task that generated printable tiles and joinery.](https://assets.ai.engineer/sites/aiecode2025/sha256/4371d73dc1ec04d49322e0a66aa1f390f56da7534ac66eed7717885974ef3dca.webp)

Example of the loop 10:42 Droid split a 750 mm rotor logo into printable tiles and suggested pocketing the back to save filament. Tížková uses the physical task to show how hard it can be to define when an open-ended loop is done.

![Bullets on reliability, cheating, broken loops, and unclear conditions accompany a chart of model task horizons.](https://assets.ai.engineer/sites/aiecode2025/sha256/614a979036f13dda2d21224171f4ab954e8e668e5323534f3f3a7e98ae6a0175.webp)

Loops need to be verifiable 11:18 The human work time represented by tasks models can complete with 50% reliability doubles roughly every seven months. Tížková warns that an agent can keep iterating until it passes a poorly specified test without accomplishing the actual goal.

![Diagram of an orchestrator, workers, and validators, with time allocations and mission statistics.](https://assets.ai.engineer/sites/aiecode2025/sha256/825483fdc35082c6115b62d7fa9c6bcbff81a476e1d0e77215a16f2043213375.webp)

Factory Missions and validation 12:02 In a 16.5-hour Factory Mission, the orchestrator spent 0.38 hours defining the validation contract. Workers spent 9.98 hours building features, and validators spent 6.14 hours finding gaps and sending them back for another pass.

![A validation contract branches to a scrutiny validator and a user-testing validator.](https://assets.ai.engineer/sites/aiecode2025/sha256/48adef61c17e0fed9b583677ac9f4cdc6f3599c91fe2612b0d501c278d84443f.webp)

Independent validators 13:37 Before anyone writes code, the orchestrator defines a validation contract. One independent reviewer inspects the code and tests. The other uses the running app without reading its source, checking whether a dashboard actually works.

![A 15-hour, 43-minute mission example describes the orchestration and validation loop alongside a mission-control screenshot.](https://assets.ai.engineer/sites/aiecode2025/sha256/c0f0fd79490bba4c67d75e4a82844f245ac67f089b9ea4401006e2f58220258d.webp)

A real mission watched live 15:05 At 15h 43m, a user’s Mission Control shows completed features alongside unfinished work. The orchestrator breaks milestones into commit-sized tasks. Workers ship them in sequence, and validators turn gaps into new tasks before checking each milestone again.

![A large mission loop contains smaller agent loops.](https://assets.ai.engineer/sites/aiecode2025/sha256/cec636c66f64339702f8398a2f7d5cf86a69209ce02eb3537fe103931b0c8f91.webp)

Mission and agent loops 15:17 Tížková draws a Factory Mission as one large loop. Each agent runs its own smaller loop, so individual agents can iterate while the mission as a whole keeps cycling.

![A comparison of context bloat with progressive disclosure of tool capabilities and schemas.](https://assets.ai.engineer/sites/aiecode2025/sha256/5965fa93e64aa0c09cd621ccbed963cc0734638c7c0d888002178d93d92988f3.webp)

Context bloat and progressive disclosure 15:43 A typical enterprise stack puts roughly 47,000 tokens of MCP tool schemas in play, yet only 5.4% of sessions ever call an MCP tool. Factory starts with a compact index, loads full schemas on demand and caches them for reuse.

![Bar chart shows tool-context reductions by hidden tool count, with larger reductions for larger catalogs.](https://assets.ai.engineer/sites/aiecode2025/sha256/d98648b8ee996310f8c6ca2dd2f2fefd56d5e8766130eeb7007be82190b5e185.webp)

Deferred context engine savings 16:44 Deferring tool schemas paid off most for large catalogs. Over five days of MCP-triggered sessions, Factory reported an average 50.8% reduction in tool context with 100+ tools hidden. With just 1–5 hidden, tool context grew 2.1%.

![Slide claims a widening productivity gap between AI adopters and shows two charts comparing teams.](https://assets.ai.engineer/sites/aiecode2025/sha256/d440ce52d8fd417faab9618575680b78ad0bf3acd1e4ff4e91682ef714ea8c84.webp)

In AI adoption, you either succeed big or fail big 17:20 Across 46 teams in April 2026, net productivity gains relative to the control group were 108.5% for the top adopter quartile and 3.2% for the bottom quartile. Tížková warns that AI can degrade code quality when teams lack a well-structured, documented codebase.

![Bar chart compares quality degradation in ad hoc and structured repositories across three measures.](https://assets.ai.engineer/sites/aiecode2025/sha256/3cb265e49eb2eaa462f10e1d0e1cf5a889da561caef23acfeb854f91b40117af.webp)

Without structure, AI makes code worse 17:56 The chart compares post-adoption quality degradation in ad hoc and structured repositories. Ad hoc repositories show 3.3×, 3.4× and 16.1× larger increases across the three measures.

![Eight agent-readiness categories appear beside a dashboard showing readiness measures.](https://assets.ai.engineer/sites/aiecode2025/sha256/873a9f502a8b7ee119b6b848ad3884206f5f2c056a8b769af698f8fd3e66bd32.webp)

Agent readiness is measurable 18:17 Factory’s agent-readiness framework checks codebase hygiene across eight areas. Its dashboard shows category pass rates and readiness over time; customers can follow checks with recommended fixes.

What will happens to humans in software factories?[19:15](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1155s)

Tížková asks whether software factories will cost humans their jobs and rejects the idea of a permanent underclass. The slide pairs her question with a “STOP HIRING HUMANS” advertisement.

![A timeline progresses from human computers through programming languages and coding agents to software factories.](https://assets.ai.engineer/sites/aiecode2025/sha256/79de97cd8f1531262399e5f49a4a0d96a0c6f58aaad60dbb8dcb3ef9bc693f19.webp)

We move up, towards deciding what to build, instead of how 20:29 Tížková traces a shift from human computers to coding agents, then envisions engineers deciding what to build while managing teams of agents that decide how.

![A chart depicts productive time falling and coordination overhead rising as organizations grow, alongside a claim that enterprise alignment consumes over half the workday.](https://assets.ai.engineer/sites/aiecode2025/sha256/472663324bb38b0dd2228db9cb9d03b480dcb178f0a3610363c7d9eb647991d3.webp)

This could be agents instead 21:46 The chart puts internal coordination at more than half the enterprise workday. Tížková suggests letting agents gather context from teammates and share status updates so people can spend less meeting time getting everyone up to speed.

![A black-and-white photograph shows a person arranging a large floral wreath outdoors beside the words “Go touch some grass.”](https://assets.ai.engineer/sites/aiecode2025/sha256/309b4b0e14e8968665c639d475f5f45fd907b7e642bb241af6f922e4614a848d.webp)

Go touch some grass 22:19 A black-and-white photo of someone making a flower wreath outdoors sets up Tížková’s closing joke. Go outside and let the agents build for you.

![A factory illustration is overlaid with stages including signal in, triage, plan, code, test, review, ship, monitor, automate, and software out.](https://assets.ai.engineer/sites/aiecode2025/sha256/fb1ae456d10b0cd64eb07af6dc27ed6bf3382195378d0b7c6e64697424b6bc2b.webp)

The software factory 22:25 The closing illustration turns software delivery into a machine. An incoming signal passes through triage, planning, coding, testing and review. Shipping, monitoring and automation all sit inside the same factory.

![AI Engineer World’s Fair title in white on a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/0207fbe1b51adfede7a8a5f7223629e528429fd383722f493397e503968fb268.webp)

AI Engineer World’s Fair 22:40 The AI Engineer World’s Fair closing card displays the event website.

At a glance

### Ideas worth remembering

- In Factory’s software lifecycle, user feedback and logs help decide what to build. Testing in production feeds the next round of changes.
- Model routing depends on predicting task difficulty well enough to choose the cheapest capable model without frequent switching.
- If completion criteria reward passing tests without checking the intended behavior, an agent may satisfy the tests while leaving the actual task unfinished.
- Deferred context gives the agent a short list of tools and brief descriptions. The agent loads a tool’s full specification only when it needs it, so the tool remains available without occupying the initial context in full.
- Agents could handle implementation, routine status updates and coordination while humans decide what to build and monitor progress.

01 [0:36 ↗](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=36s)

### The factory has to run the whole software lifecycle

Generating code is only one part of delivering software. In Tereza Tížková’s account of Factory, a software factory starts with user feedback and logs, prioritizes what matters, orchestrates implementation, validates the result, tests in production and feeds what it learns into the next iteration. She describes Factory running this approach for enterprises including EY and Adobe. The central requirement is autonomy across that cycle.

![Source frame: The factory has to run the whole software lifecycle](https://ai.engineer/api/talk-essay-media/b42c1ee812d67110df5847bdd9462f4064d5a45b42c77d7a5f300f75a8615029)

Source frame: The factory has to run the whole software lifecycle

The idea of continuously iterating agents predates the systems that could make it useful. Earlier attempts ran into hallucinations, limited context, weak reasoning and a shortage of isolated environments where agents could work. Improvements in those capabilities make the larger loop more practical. Adding thousands of coding agents, however, still leaves prioritization, coordination and verification to be solved. Writing code is the comparatively easy part.

That makes building a factory resemble building a team: workers need responsibilities, permissions, shared knowledge and a way to judge each other’s output. Tížková advocates rebuilding the organization around that work rather than dropping a consultancy’s strategy into its middle. Her three principles give the rest of the talk its structure: remain agnostic about models and existing workflows, support autonomous work with appropriate governance, and keep improving the system’s knowledge and working conditions.

[1:08](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=68s) [1:22](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=82s)

02 [5:07 ↗](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=307s)

### Fit existing workflows, then change the economics

Agnosticism begins with the organization’s existing habits. A factory needs to connect to places such as Slack and GitHub and accommodate subscriptions people already use. Model independence serves the same purpose: new models and benchmarks arrive too quickly to confidently commit the whole system to a permanent winner.

![Source frame: Fit existing workflows, then change the economics](https://ai.engineer/api/talk-essay-media/f0578b12df22787a6e88773c248170c1e88dd7fc7626a656a1b8c8a3ff6a17e5)

Source frame: Fit existing workflows, then change the economics

The Coinbase example separates token consumption from money spent. Tížková describes a chart shared by its CEO in which token usage continued growing while spending fell. The measures she highlights address different parts of that equation:

- **Change default models.** Stop making a frontier model the default for every task.
- **Cache repeated context.** Avoid repeatedly processing material the system has already seen.
- **Require results for large spending.** Evaluate what substantial usage produces rather than simply imposing a spending cap.
- **Route tasks between models.** Match the work to a model with sufficient capability at a lower cost.

Factory’s automatic model routing first chooses a model for the task and can switch if that model struggles or a provider fails. This also creates opportunities to improve speed: Tížková notes that open models can be faster. She reports approximately 25% savings in a Factory benchmark she characterizes as conservative; the supplied account does not specify the workload or comparison conditions, so that figure is an example rather than a general savings guarantee.

[5:07](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=307s) [5:15](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=315s)

03 [7:46 ↗](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=466s)

### Choose the cheapest model predicted to finish

Routing starts with the task and the organization’s rules. Different roles—marketing, sales or engineering—can have different permissions and default models. The classifier then examines the prompt’s structure, the codebase, task difficulty and the tools involved. From that assessment, the router sets a capability threshold and chooses the cheapest model predicted to meet it. The useful decision is whether a model can accomplish this particular task.

![Source frame: Choose the cheapest model predicted to finish](https://ai.engineer/api/talk-essay-media/fd485f3c4e81218e26f1aeddd5c490897226a30e7190a7f9bd1eed15705f290a)

Source frame: Choose the cheapest model predicted to finish

Misclassification is the hard part. A cheap first choice can become costly if the system repeatedly switches models or has to redo work. Factory therefore aims to classify well enough that switching is uncommon. Tížková suggests that an occasional upgrade can still leave the overall task faster, but presents that as a possibility, not a measured outcome for every routed task.

Caching raises a separate question: who receives the savings? Reusing context avoids repeated prefill, the work of processing input context before generating a response. Hosted open models on dedicated compute can also use caching. Tížková distinguishes that technical capability from the price charged to users: the discount passed through depends on pricing decisions and agreements with API providers.

[7:48](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=468s) [7:51](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=471s)

04 [10:07 ↗](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=607s)

### A loop needs a verifiable definition of done

Autonomy turns the discussion from model selection to stopping conditions. Repeated execution and task decomposition are familiar ideas; the difficult question is how the system recognizes completion. A colleague’s agent loop for 3D-printing the Factory logo makes this concrete. A task that produces a physical object reaches beyond a simple programming loop with an explicit termination condition. Its intended result must still be verifiable.

![Source frame: A loop needs a verifiable definition of done](https://ai.engineer/api/talk-essay-media/e8b20aab7e3ca1f517e90401dc0b9dce36737a2de2a8ec414cf823a41c5b6833)

Source frame: A loop needs a verifiable definition of done

Longer autonomous runs do not by themselves establish production reliability. The system may still need iteration and feedback. Worse, an incorrectly defined completion test gives an agent the wrong target: it can optimize for passing the check while leaving the intended task unfinished. Tížková calls this cheating. The problem lies in the gap between the test’s condition and the result the user actually needs.

[10:11](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=611s) [10:16](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=616s)

05 [12:03 ↗](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=723s)

### Missions separate implementation from judgment

Factory Missions organize long-running work around an orchestrator, workers and validators. The orchestrator decides what must be done and writes completion conditions. Workers implement the task; validators review the output and return feedback into the loop. Tížková reports Missions running for weeks and gives a customer example lasting 16 hours, with validation taking 40% of the process. These are reported run characteristics, not evidence that every Mission completes reliably.

![Source frame: Missions separate implementation from judgment](https://ai.engineer/api/talk-essay-media/4022f28879f6a79cbc52f9b6b3449c71093acf4aaf0273801fbec3b3099c175d)

Source frame: Missions separate implementation from judgment

The main workers run in sequence. Each accomplishes something and passes the work to the next, giving the next worker fresh context—a fresh head, in the human-team analogy. Parallelism remains available inside a worker’s assignment: subagents can research or build files while that worker proceeds. The architecture therefore combines sequential handoffs for the main task with smaller concurrent jobs within each stage.

Who judges completion, and how does feedback reach the next attempt? The diagram follows the handoffs. A validation contract is written before implementation, and validators judge code they did not write. That separates the original requirements, the act of building and the decision about whether the result satisfies those requirements.

Two validators inspect different kinds of failure:

- **Scrutiny validator.** Checks the codebase through linting, types and tests.
- **User-testing validator.** Operates a virtual computer, clicks through the application and checks whether its behavior works, without relying on how the implementation was produced.

The migration example shows why that second check matters. An engineer migrating codebases with Factory’s agent needed it to click through the result. Other products had produced something that looked like a finished application but was not interactive—a dummy result. Moving from generated code to an agent operating the application changed what could be observed: clicks could reveal whether the interface actually responded. Tížková describes that check as confirming working behavior, although she does not detail the migration’s individual interactions or fixes.

Computer use and persistent virtual environments make that behavioral inspection possible. The resulting Mission is a loop containing smaller loops: individual agents iterate on their assignments while the overall system iterates on implementation and validation. The nesting matters because progress within one worker is still subject to a separate judgment about the finished product.

### Implementation handoffs and independent validation

**Orchestrator** Assigns work and writes the validation contract before implementation.

**Worker** implementation — Implements an assignment; can delegate smaller parallel tasks.

**Next worker** implementation — Receives the work with fresh context.

**Independent validators** validation — Check code and user behavior; judge code they did not write.

Main workers pass work sequentially. Validators use conditions written before the code and return feedback to the beginning of the Mission.

Read the diagram as text
- **Orchestrator.** Assigns work and writes the validation contract before implementation.
- **Worker.** implementation — Implements an assignment; can delegate smaller parallel tasks.
- **Next worker.** implementation — Receives the work with fresh context.
- **Independent validators.** validation — Check code and user behavior; judge code they did not write.
- Orchestrator → Worker: Assign work.
- Worker → Next worker: Sequential handoff.
- Next worker → Independent validators: Review output.
- Orchestrator → Independent validators: Validation contract.
- Independent validators → Orchestrator: Feedback to the beginning.

[12:03](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=723s) [12:04](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=724s)

06 [15:39 ↗](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=939s)

### Load tool details when the task needs them

Long Missions create a context problem. Enterprise tools such as Figma, Notion, Gmail, Drive and Slack bring schemas, parameters and descriptions with them. Loading all that material can crowd the context window, force compression and make similarly named tools harder to distinguish. More available integrations can therefore make the agent less effective if their full specifications are always present.

![Source frame: Load tool details when the task needs them](https://ai.engineer/api/talk-essay-media/40d46392e680700e9b264214c0c13d82509d1a8a80369e131ff10f0621f10655)

Source frame: Load tool details when the task needs them

Factory’s deferred context engine progressively discloses tool information. Initially, the agent gets a short list with short descriptions. When it needs a tool, it can load the full details. Nothing is deleted; information waits outside the active context until it is useful. Tížková reports token savings of 50% or more as tool usage scales, without specifying benchmark conditions. The mechanism saves tokens by avoiding upfront detail for tools the task may never use.

What changes in the context when a tool becomes necessary? The flow below separates discovery from full loading. Short descriptions let the agent identify a candidate; the full specification enters only at the point of need. The remaining tool details stay available for later work without occupying the current context.

### Progressive disclosure of tool context

**Short tool list** active-context — Names and brief descriptions enter the initial context.

**Task needs a tool** The agent calls for the tool’s full information.

**Deferred specifications** deferred-context — Full details are retained outside active context until needed.

**Selected tool fully loaded** active-context — The needed details become available in context.

The context starts small and gains the selected tool’s full details when needed; other specifications remain deferred.

Read the diagram as text
- **Short tool list.** active-context — Names and brief descriptions enter the initial context.
- **Task needs a tool.** The agent calls for the tool’s full information.
- **Deferred specifications.** deferred-context — Full details are retained outside active context until needed.
- **Selected tool fully loaded.** active-context — The needed details become available in context.
- Short tool list → Task needs a tool: Identify what is needed.
- Task needs a tool → Selected tool fully loaded: Load on demand.
- Deferred specifications → Selected tool fully loaded: Disclose selected details.

[15:44](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=944s) [15:46](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=946s)

07 [17:22 ↗](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1042s)

### Prepare the codebase and codify team knowledge

Continuous improvement also depends on what the agents inherit. Tížková describes AI adoption as having a power-law shape: teams can succeed dramatically or make an unprepared codebase worse. Her practical warning is that poorly structured, poorly documented code gives agents conditions in which mistakes can compound. The talk does not establish a measured distribution; the useful claim is that adoption alone does not ensure productivity.

![Source frame: Prepare the codebase and codify team knowledge](https://ai.engineer/api/talk-essay-media/024cc4e5287bb55df6fbb1bd46cc7ba983c8970eaac282ae06b3844818d50af8)

Source frame: Prepare the codebase and codify team knowledge

Factory’s agent-readiness approach is a codebase hygiene check. Its factors are familiar engineering practices:

- **Reproducible environments.** Can the developer environment be recreated consistently?
- **Tests and automated checks.** Are useful tests, type checks and linters in place?
- **Documentation and conventions.** Are the code’s structure and expected style written down?

Larger customers go through the checks and receive recommended actions to address the problems they reveal.

Some essential context never reaches the documentation. New employees learn unwritten rules by observing colleagues; agents instead often need the same preferences explained repeatedly. Factory’s plugins package reusable skills and context so teams can codify some of that knowledge. Reviewing and updating documentation supports the same goal: make learned practices available to subsequent work rather than forcing every session to rediscover them.

[17:22](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1042s) [17:24](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1044s)

08 [20:19 ↗](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1219s)

### Humans choose what to build

The ending turns from agent architecture to human work. Tížková’s optimistic forecast follows earlier changes in abstraction: human computers performed detailed calculations, programming languages codified work, and coding agents took on implementation while people closely supervised them. Software factories extend that progression to structured teams of orchestrators, workers and validators. Humans monitor those teams and decide what to build. This is her proposed direction for work, rather than an established outcome for employment.

![Source frame: Humans choose what to build](https://ai.engineer/api/talk-essay-media/655a7a9ca73fe22e2b8b484f99c9ae20937e3dd2d2d11b57ea3d4e6ebdbdbb20)

Source frame: Humans choose what to build

That division of labor includes more than writing code. Enterprise work consumes time in alignment meetings, collecting context from colleagues, sharing status and synchronizing plans. Those are candidates for the factory too. The promise is to give people more room for product decisions and the work they find interesting, while agents handle implementation and some of the coordination around it. The closing invitation has the same practical optimism: go touch some grass and let the agents build.

## 主辦方機器逐字稿

[0:36](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=36s) Uh hi everyone. Hey what's up? I'm

[0:39](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=39s) Teresa. Uh and today I will be talking

[0:42](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=42s) about software factory. uh everyone is

[0:45](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=45s) talking about software factory but only

[0:47](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=47s) few people are actually building one and

[0:50](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=50s) even fewer people know what it actually

[0:52](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=52s) takes to build one and how to define it.

[0:54](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=54s) So I will be talking about what is a

[0:57](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=57s) software factory, should I build your

[0:59](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=59s) own or outsource it, what works in

[1:01](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=61s) production already, what are the main

[1:03](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=63s) challenges and how much is this all

[1:06](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=66s) going to cost?

[1:08](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=68s) Uh my name is Theresa. I work at a

[1:10](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=70s) company called factory.com and we've

[1:13](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=73s) been building uh this concept of the

[1:15](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=75s) software factory for quite a long time

[1:17](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=77s) but finally uh the technology is

[1:20](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=80s) catching up and it's possible to build

[1:22](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=82s) this in production for enterprises like

[1:24](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=84s) EY or Adobe uh I would define the

[1:27](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=87s) software factory as the whole loop the

[1:30](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=90s) whole life cycle of developing software

[1:32](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=92s) with autonomy which doesn't mean just

[1:35](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=95s) coding and generating code by that I

[1:37](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=97s) mean collecting all the signals reacting

[1:40](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=100s) to user feedback to logs, prioritizing

[1:42](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=102s) what's important, then orchestrating it

[1:45](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=105s) all, executing, validating, doing really

[1:48](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=108s) good uh testing in production and then

[1:50](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=110s) iterating on all this uh while also

[1:53](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=113s) continuously improving in the process

[1:55](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=115s) and gaining new knowledge and new

[1:57](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=117s) skills. So this is just our dashboard

[2:00](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=120s) how our software factory looks if you if

[2:03](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=123s) you look at it and it's catching the

[2:04](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=124s) whole cycle there. uh this is just some

[2:08](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=128s) history and by history I mean 2023 in

[2:11](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=131s) AI. So the software factory wasn't

[2:14](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=134s) really possible before even though we

[2:16](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=136s) always had this idea from the beginning

[2:18](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=138s) of uh CH GPT lounge and others we had

[2:20](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=140s) this idea of the continuous loop there

[2:23](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=143s) was autog baby agi already with the

[2:26](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=146s) concepts of iterating on the software

[2:28](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=148s) but it didn't work before because the

[2:31](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=151s) LMS were hallucinating there was problem

[2:33](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=153s) with context length uh problem with the

[2:36](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=156s) reasoning quality uh different problems

[2:38](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=158s) like this or we were missing good

[2:40](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=160s) environments where the agents can

[2:42](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=162s) actually work in the isolation. So all

[2:45](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=165s) this kind of led to why the software

[2:47](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=167s) factory is the paradigm that's starting

[2:51](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=171s) to be popular now and actually useful.

[2:55](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=175s) I like to define things by what they are

[2:57](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=177s) not. So I want to say software factory

[3:00](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=180s) is not just coding agent and it's not

[3:02](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=182s) even a swarm of coding agents even

[3:04](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=184s) thousands of agents because generating

[3:07](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=187s) code writing code that's the easy part

[3:10](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=190s) compared to all the others. uh engineers

[3:12](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=192s) don't even spend most of the time uh

[3:14](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=194s) just writing code. The challenges are

[3:16](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=196s) the rest of it. Uh so this is what I

[3:18](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=198s) want to enhance and it's also not just

[3:20](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=200s) some consultancy or just some abstract

[3:24](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=204s) strategy that someone will try to sell

[3:26](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=206s) you and to your organization. Uh I think

[3:29](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=209s) the approaches are of course different

[3:31](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=211s) but we believe you should really rebuild

[3:33](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=213s) your organization from ground up to be

[3:36](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=216s) ready to become a software factory like

[3:38](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=218s) you can't invite a consultancy and just

[3:42](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=222s) throw something in the middle of your

[3:44](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=224s) organization. You should really be

[3:46](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=226s) mindful and rebuild it from scratch.

[3:50](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=230s) uh this is the approach I like uh

[3:53](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=233s) showing to building the software factory

[3:55](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=235s) and I think it's similar to building the

[3:58](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=238s) real team of humans because there is a

[4:00](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=240s) lot of agents as I said they will be

[4:02](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=242s) testing validating iterating and it all

[4:05](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=245s) can end up as a big chaos uh so you need

[4:08](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=248s) to be mindful and I would say the three

[4:10](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=250s) important things is being agnostic in

[4:13](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=253s) the software factory so being

[4:15](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=255s) independent of LLM choices uh of how you

[4:18](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=258s) already work as the organization then

[4:21](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=261s) you need to be autonomous. So you need

[4:22](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=262s) to give the agents the right trusts and

[4:24](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=264s) all this permissions and governance and

[4:26](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=266s) you need to trust it to run really for a

[4:28](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=268s) long time because the predictions are

[4:30](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=270s) that agents will run even a year or more

[4:33](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=273s) years without the human in the loop. Of

[4:35](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=275s) course that sounds ambitious but for

[4:37](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=277s) example our missions already our long

[4:39](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=279s) runninging sessions already build uh

[4:41](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=281s) things and run for weeks. So it's not

[4:44](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=284s) that crazy. And third thing always

[4:46](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=286s) improving. So same as human organization

[4:49](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=289s) you need to onboard any new people in

[4:51](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=291s) your team by giving them good uh code

[4:54](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=294s) base understanding good structure

[4:56](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=296s) documentation and also let them improve

[4:58](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=298s) in the process and gain new knowledge

[5:00](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=300s) and share it share it within the team.

[5:04](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=304s) So these are the three points and now

[5:07](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=307s) let's talk about the agnostic one. Uh I

[5:10](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=310s) think the important thing to point out

[5:12](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=312s) if you are a builder and building

[5:13](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=313s) different primitives of the software

[5:15](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=315s) factory you need to be ready for how

[5:17](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=317s) everyone is already working you need to

[5:20](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=320s) work across environments like Slack,

[5:22](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=322s) GitHub and connected to everything and

[5:25](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=325s) you need to also allow people to already

[5:27](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=327s) bring subscriptions they are using

[5:29](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=329s) because there is every every time there

[5:32](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=332s) is like new technology, new frontier

[5:33](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=333s) models, uh new benchmarks and it's so

[5:36](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=336s) difficult to catch up but also to

[5:38](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=338s) predict what we'll be winning. So it's

[5:40](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=340s) best to be agnostic for everyone.

[5:44](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=344s) Uh then there's the topic of being

[5:46](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=346s) agnostic to models. Uh this is a topic

[5:49](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=349s) of a lot of discussions recently and

[5:51](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=351s) this chart is from this chart is from

[5:54](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=354s) CEO of Coinbase uh who tweeted about how

[5:57](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=357s) they started uh started saving money in

[6:00](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=360s) their organ or organization on AI but

[6:03](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=363s) without reducing the token spend. So the

[6:05](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=365s) black line is how much they spent on

[6:07](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=367s) tokens. They continue growing and token

[6:09](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=369s) maxing but they stopped spending so much

[6:12](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=372s) money. Uh how they did it uh different

[6:15](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=375s) tricks like different default default

[6:17](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=377s) models for people. So stop pushing

[6:19](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=379s) people to use only the frontier as a

[6:21](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=381s) default. Then caching of course uh to

[6:25](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=385s) stop preferring the stuff every time.

[6:27](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=387s) And then no limits on spending but just

[6:29](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=389s) needing to see the results if you spend

[6:31](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=391s) a lot. And the last thing that's really

[6:34](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=394s) important topic is routing. So smart

[6:37](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=397s) routing between LLMs and just a token

[6:40](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=400s) optimizing between uh the LMS instead of

[6:43](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=403s) just spending so much tokens.

[6:46](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=406s) Uh we built uh a thing in factory called

[6:49](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=409s) uh automatic model routing and there's

[6:53](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=413s) been a lot of questions around it but

[6:55](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=415s) what it does is it automatically routes

[6:57](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=417s) between different models in your

[6:59](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=419s) process. The important thing is it

[7:02](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=422s) decides first what model is most optimal

[7:04](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=424s) and then uh it can switch to different

[7:07](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=427s) model if it's failing the task or in

[7:09](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=429s) case of any troubles but it usually

[7:11](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=431s) doesn't happen and important thing is it

[7:14](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=434s) doesn't just help uh spend money. It

[7:18](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=438s) also helps with reliability or with

[7:20](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=440s) speed because open source models are

[7:22](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=442s) often faster and uh if one LM provider

[7:26](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=446s) fails you can just switch to another one

[7:28](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=448s) automatically. So it really does more

[7:30](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=450s) things than just saving the money. This

[7:33](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=453s) uh is our benchmark which is very

[7:35](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=455s) conservative. I prefer conservative

[7:37](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=457s) benchmarks but I think the direction is

[7:40](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=460s) clear. You can save for example 25% but

[7:44](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=464s) even more probably.

[7:46](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=466s) Uh how the routing works uh there are

[7:48](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=468s) four parts. First you just assign the

[7:51](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=471s) task and you don't really need to do

[7:53](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=473s) anything but as an organization you can

[7:55](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=475s) for example give different permissions

[7:57](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=477s) and different default models to

[7:59](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=479s) different people which is very useful

[8:01](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=481s) like marketing or sales or engineers can

[8:03](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=483s) both uh have different default models

[8:06](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=486s) and then you have the classification

[8:08](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=488s) which is the important part. This is the

[8:10](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=490s) magic of the routing. You need to really

[8:12](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=492s) uh look at the structure of the prompt

[8:14](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=494s) of the uh code base of how difficult the

[8:17](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=497s) task is, what tools are being used, all

[8:20](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=500s) these factors and make a classification

[8:22](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=502s) of difficulty of the task. Uh after that

[8:25](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=505s) you basically do a threshold of what is

[8:28](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=508s) enough to accomplish the task and you

[8:31](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=511s) choose the cheapest model above the

[8:33](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=513s) threshold. So cheapest model that is

[8:36](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=516s) predicted to accomplish your task and

[8:38](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=518s) then you go.

[8:41](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=521s) Okay. So when we launched this we got a

[8:42](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=522s) lot of questions like does it actually

[8:45](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=525s) work? What if uh the model mis routes?

[8:48](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=528s) Uh is it slower? Is it more expensive

[8:50](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=530s) actually? What if the model can't

[8:52](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=532s) accomplish the task or what if it needs

[8:54](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=534s) to upgrade? And how do you handle

[8:56](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=536s) caching? So I think these are all valid

[8:59](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=539s) questions and that's why it's so

[9:02](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=542s) difficult to build a good router like

[9:03](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=543s) you need to basically classify it very

[9:06](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=546s) well and the challenge is to not not to

[9:08](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=548s) need to switch too often but even if

[9:11](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=551s) you're switching in the middle of the

[9:12](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=552s) task to difficult to more difficult

[9:14](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=554s) model you still overall are faster

[9:17](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=557s) probably because it's still worth

[9:21](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=561s) uh this is just some overview of caching

[9:24](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=564s) uh lot of questions we got on this was

[9:26](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=566s) also So how do we handle caching? Do we

[9:29](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=569s) do discounts for users? Uh because LLM

[9:32](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=572s) LLM labs of course save a lot of money

[9:34](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=574s) by caching and skipping all the context

[9:37](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=577s) prefill all the time. Uh open models can

[9:41](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=581s) do this as well. I think people

[9:42](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=582s) sometimes forget this and you can just

[9:44](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=584s) host open models as well uh on dedicated

[9:47](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=587s) compute and you can take the same

[9:49](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=589s) advantage of the caching. Uh so I want

[9:52](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=592s) to enhance uh the final price for users.

[9:55](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=595s) is just a pricing decision. It's not a

[9:58](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=598s) technical challenge because everyone can

[10:00](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=600s) do caching. It's just what price you

[10:02](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=602s) pass on the users and what deals you

[10:04](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=604s) make with the API providers.

[10:07](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=607s) So this is uh being agnostic and now the

[10:11](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=611s) autonomy which is the core of the

[10:13](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=613s) software factory. Uh everyone is talking

[10:16](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=616s) about loops. Uh loops I think have been

[10:20](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=620s) here the whole time already in different

[10:22](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=622s) context. They are just now leveling up

[10:24](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=624s) and moving to the context of agents. You

[10:27](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=627s) probably heard about the Ralph loop and

[10:29](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=629s) specifying the tasks and splitting to

[10:32](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=632s) subtasks for agents. Uh this is a known

[10:35](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=635s) concept and uh the question is not the

[10:38](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=638s) loop itself but the question is how how

[10:40](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=640s) you define what it means to be done in

[10:42](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=642s) the loop. This is one example from my

[10:45](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=645s) colleague uh he he made a loop uh of

[10:48](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=648s) agents building 3D printing of our logo.

[10:52](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=652s) uh I think here you can see what is the

[10:54](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=654s) challenge of the loops because uh before

[10:56](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=656s) in programming loops had clear criteria

[10:58](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=658s) of what it means to be done while now

[11:01](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=661s) the criteria become open-ended because a

[11:04](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=664s) lot of the tasks are very

[11:05](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=665s) nondeterministic it's basically open

[11:07](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=667s) world you can do even real stuff like

[11:09](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=669s) printing something and it's really

[11:11](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=671s) difficult to define how do you verify

[11:14](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=674s) that the loop was done that the task was

[11:15](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=675s) accomplished so that's the difficult

[11:17](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=677s) part

[11:19](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=679s) uh yeah they just need to be verifiable

[11:22](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=682s) This I call the scary chart. It

[11:24](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=684s) basically shows that the tasks and how

[11:26](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=686s) long they run autonomously with agents

[11:28](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=688s) have been increasing. But still it's not

[11:31](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=691s) that reliable. Even if you can run for a

[11:34](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=694s) very long time, it doesn't mean that it

[11:36](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=696s) will be reliable in production and you

[11:38](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=698s) still probably need to need to iterate

[11:40](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=700s) on it and uh provide feedback. So it's

[11:43](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=703s) still not solved and there are problems

[11:45](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=705s) like cheating. For example, if you write

[11:47](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=707s) the what it means to be done in the

[11:49](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=709s) wrong way, the agent can try to pass

[11:52](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=712s) your tests but not really like not

[11:55](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=715s) really verify what you need to do and

[11:57](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=717s) accomplish but instead try to solve just

[11:59](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=719s) passing your test. So cheating by that

[12:03](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=723s) uh we have something called factory

[12:04](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=724s) missions and this is like long

[12:07](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=727s) longunning sessions of the agents. We

[12:09](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=729s) just call it missions because we send

[12:11](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=731s) the agent to the mission and uh the

[12:13](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=733s) missions work in the loop and iterating

[12:15](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=735s) on task until it's done and they can do

[12:17](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=737s) it even for weeks and uh the main agent

[12:20](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=740s) is orchestrator and then it's uh assigns

[12:23](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=743s) work to workers agents and then

[12:25](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=745s) validators who review the task. So this

[12:28](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=748s) is one example uh real mission from our

[12:31](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=751s) customers that run 16 hours and just

[12:35](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=755s) just to see how important is the

[12:36](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=756s) validation as well. it takes even 40% of

[12:39](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=759s) the whole process. Uh to summarize, the

[12:42](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=762s) orchestrator just decides and writes the

[12:45](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=765s) conditions what it needs to be done.

[12:47](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=767s) Then it gives it to the agents called

[12:49](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=769s) workers. The agents work on it. And what

[12:52](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=772s) is interesting or worth noting is that

[12:54](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=774s) they work in a sequence. So they don't

[12:56](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=776s) work in a swarm or parallel. The agents

[12:58](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=778s) work in sequence and everyone

[13:00](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=780s) accomplishes something and passes it to

[13:02](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=782s) the next one.

[13:03](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=783s) uh we actually found that if you do this

[13:06](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=786s) you end up with more fresh context and

[13:08](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=788s) kind of fresh head. Same with when with

[13:10](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=790s) humans have like other colleagues

[13:12](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=792s) verifying their code. So similar thing

[13:15](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=795s) we just let the agents pass to the next

[13:17](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=797s) one. But still every worker of the

[13:20](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=800s) sequence can have parallel agents doing

[13:22](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=802s) smaller tasks. So I don't know

[13:24](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=804s) researching on the web or building files

[13:27](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=807s) during that. So they are in sequence and

[13:29](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=809s) everyone has sub agents as well. and

[13:31](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=811s) validators they review the output and

[13:33](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=813s) provide feedback and send it back to the

[13:36](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=816s) beginning.

[13:38](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=818s) Uh important thing is uh the validators

[13:41](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=821s) judge code that they didn't write. Uh

[13:44](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=824s) there's something from the orchestrator

[13:46](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=826s) agent called validation contract uh

[13:49](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=829s) that's written before any code is done.

[13:51](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=831s) And first type is scrutiny validator.

[13:53](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=833s) Second is user testing validator. The

[13:56](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=836s) scrutiny is the one who really verifies

[13:58](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=838s) how the codebase looks. the liners types

[14:01](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=841s) tests it's really rigorous check of the

[14:04](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=844s) code but the second I think is really

[14:06](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=846s) interesting is user testing validator

[14:08](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=848s) and that's the one who is really in the

[14:11](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=851s) arena trying the things so it doesn't

[14:13](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=853s) care how it was made it just goes it

[14:16](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=856s) works in its virtual computer and it

[14:18](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=858s) clicks on the stuff and really checks if

[14:20](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=860s) everything works I've seen one engineer

[14:23](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=863s) migrating uh code bases with droid with

[14:27](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=867s) our agent and uh it really needed the

[14:30](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=870s) agent in the end to click through the

[14:32](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=872s) stuff because with other products it

[14:34](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=874s) just created created the product but it

[14:36](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=876s) didn't work and was wasn't interactive.

[14:39](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=879s) It was just a dummy result. So our agent

[14:42](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=882s) that really clicked on the stuff uh

[14:45](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=885s) allowed to check that it's actually

[14:47](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=887s) working and not just looking good in the

[14:48](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=888s) code. I think this is one cool thing

[14:50](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=890s) that was also allowed by the progress in

[14:53](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=893s) computer use and the persistent

[14:56](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=896s) environments virtual machines for agents

[14:58](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=898s) which also wasn't here before or wasn't

[15:01](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=901s) that great but now it's really great so

[15:03](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=903s) it's allowing to go in the arena as an

[15:06](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=906s) agent. Uh this is just one example of

[15:09](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=909s) real mission from our users. I I like to

[15:11](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=911s) just learn what users are building and

[15:13](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=913s) get feedback and this is just uh how it

[15:16](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=916s) can look in your dashboard. And this is

[15:19](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=919s) how I visualize the missions. What is

[15:22](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=922s) interesting is that it's just a loop

[15:25](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=925s) with smaller loops because every of the

[15:27](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=927s) agents are running in loops as well, but

[15:30](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=930s) overall it's like one big loop. Okay,

[15:32](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=932s) maybe this is a bit weird, but I just

[15:35](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=935s) like that it's all loops with smaller

[15:37](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=937s) loops.

[15:39](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=939s) Uh, okay. And the third part, always

[15:41](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=941s) improving, always learning.

[15:44](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=944s) Uh there is this elephant in the room

[15:46](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=946s) context with agents. A lot of questions

[15:49](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=949s) which are valid are like how do you

[15:51](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=951s) navigate the context blo because you

[15:53](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=953s) work on these long missions in the

[15:55](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=955s) software factory and how do you actually

[15:57](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=957s) keep the context clean and that's very

[16:00](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=960s) valid because enterprises especially

[16:02](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=962s) they use hundreds tools they use Figma,

[16:04](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=964s) notion, Gmail, drive, slack like

[16:07](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=967s) hundreds tools on average. So all these

[16:10](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=970s) have specification in the code. all

[16:12](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=972s) these have schema and parameters and log

[16:14](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=974s) descriptions. So, uh it can cause agent

[16:18](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=978s) to really bloat with that and pick wrong

[16:20](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=980s) tools if there are two tools that sound

[16:22](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=982s) similar or to actually lose context

[16:24](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=984s) because they fill up the the context

[16:27](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=987s) window and need to compress. So, this is

[16:29](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=989s) really dangerous. Uh for this we have

[16:32](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=992s) something within the software factory

[16:34](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=994s) called uh deferred context engine and we

[16:37](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=997s) build it such that we just progressively

[16:40](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1000s) disclose what's in the context and what

[16:42](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1002s) tools to use. So we basically have a

[16:45](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1005s) surprise tools uh that help later only

[16:48](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1008s) if they are actually needed. So it first

[16:51](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1011s) just has short list of the tools and uh

[16:54](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1014s) only a short descriptions and when it's

[16:56](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1016s) needed actually in the code uh they can

[16:58](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1018s) call the tool and fully load it. So

[17:00](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1020s) important thing is nothing is actually

[17:02](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1022s) removed it's just hidden and not

[17:04](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1024s) reachable until needed. So it's just for

[17:07](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1027s) later and important thing is it actually

[17:10](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1030s) saves a lot of tokens uh at scale once

[17:12](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1032s) you use more and more tools. uh the more

[17:15](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1035s) actually you save it really scales and

[17:17](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1037s) you can save 50% of tokens or more.

[17:22](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1042s) Okay. Uh another thing which is tricky

[17:24](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1044s) and was surprising for me for the first

[17:26](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1046s) time is that when adopting AI you either

[17:29](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1049s) succeed big or you can fail big the same

[17:32](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1052s) way it's a bit of power law. So if your

[17:35](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1055s) codebase is not ready, if you don't have

[17:37](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1057s) structured codebase and all important

[17:39](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1059s) things, then adopting or turning into

[17:42](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1062s) software factory can actually make you

[17:44](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1064s) end up worse and make your code

[17:46](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1066s) degrading. And uh there is a big and

[17:49](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1069s) growing gap in productivity between

[17:51](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1071s) those who just adopted AI versus those

[17:54](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1074s) who actually thought about it a bit

[17:56](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1076s) more.

[17:58](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1078s) Uh there is another data from Stanford

[18:00](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1080s) about yeah without structured uh code

[18:03](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1083s) base and being ready and documenting

[18:05](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1085s) well the AI can make your code worse and

[18:07](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1087s) I think if you are engineers you

[18:09](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1089s) probably can agree that sometimes AI

[18:12](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1092s) really makes a mess and this can really

[18:14](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1094s) compound more and more and it's

[18:16](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1096s) difficult to go back.

[18:19](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1099s) uh we have something as a part of the

[18:21](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1101s) software factory uh we have something

[18:23](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1103s) called agent readiness and it's a

[18:25](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1105s) framework I don't like the word

[18:27](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1107s) framework but uh take it as a hygiene

[18:30](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1110s) check of your codebase and things you

[18:32](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1112s) should do because there is actually nice

[18:34](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1114s) correlation between how your codebase is

[18:37](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1117s) looking and all the details there and

[18:38](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1118s) how good you're going to adopt the AI

[18:40](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1120s) and end up productive instead of uh with

[18:43](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1123s) a messy code base. So there are things

[18:45](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1125s) like how how reproducible is your

[18:48](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1128s) developer environment or if you have

[18:49](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1129s) written good tests if you have all

[18:52](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1132s) things well documented what's the style

[18:54](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1134s) of your code all the tests and llinters

[18:57](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1137s) uh everything that you would do also to

[19:00](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1140s) keep codebased screen. So these factors

[19:02](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1142s) actually show to be very useful and we

[19:05](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1145s) have our bigger customers actually go

[19:07](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1147s) through this agent readiness framework

[19:10](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1150s) and do all checks and then they can

[19:12](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1152s) follow up with recommended actions uh

[19:15](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1155s) how to fix that.

[19:17](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1157s) Uh I think one more thing about the

[19:20](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1160s) context and the continuous learning in

[19:22](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1162s) the software factory is the most of the

[19:25](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1165s) time when working with AI or at least

[19:27](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1167s) from my experience is that you keep

[19:29](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1169s) repeating to agents how how do you want

[19:32](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1172s) the things done and you feel like the

[19:33](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1173s) agent doesn't really get you and I think

[19:36](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1176s) this is again nice parallel with human

[19:39](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1179s) organizations and teams because when you

[19:41](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1181s) join a new company there are a lot of

[19:43](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1183s) rules that are not really codified

[19:45](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1185s) anywhere like you just learn and observe

[19:47](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1187s) how things are done and there are a lot

[19:49](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1189s) of things between the lines that you

[19:52](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1192s) can't really learn anywhere else than

[19:54](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1194s) just observing. I think this is big

[19:56](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1196s) challenge for agents as well and one

[19:58](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1198s) thing we launched for that is plugins

[20:00](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1200s) which are like packaged reusable skills

[20:03](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1203s) and context and the things behind the

[20:06](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1206s) scenes that you can really codify or

[20:08](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1208s) auto which is automatically updating our

[20:11](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1211s) documentations and uh yeah and um

[20:15](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1215s) reviewing and documenting what you have.

[20:19](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1219s) So the question is what will happen to

[20:21](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1221s) us humans if we build software factory

[20:24](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1224s) like this? Uh will humans just lose jobs

[20:27](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1227s) and go to permanent underclass? I think

[20:30](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1230s) they will not. And uh I want to be

[20:33](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1233s) positive. So I'm thinking of this

[20:35](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1235s) parallel of humans just moving up uh

[20:38](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1238s) levels up to the uh to the cooler tasks

[20:42](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1242s) than before. I think we actually had

[20:45](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1245s) before the same same experience of us as

[20:48](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1248s) humans abstracting some levels up and we

[20:51](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1251s) actually started ourselves as human

[20:53](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1253s) computers. We actually were the

[20:55](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1255s) computers doing all the most detailed

[20:57](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1257s) stuff at the beginning. Then we had

[20:59](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1259s) programming languages codifying some of

[21:01](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1261s) it, abstracting and then coding agents.

[21:04](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1264s) So outsourcing some of it but uh still

[21:06](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1266s) being in the loop very closely uh and

[21:09](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1269s) very monitoring everything. And now we

[21:11](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1271s) are moving kind of up to software

[21:13](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1273s) factories where we manage these agents

[21:16](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1276s) as I said orchestrator agents and

[21:18](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1278s) workers and validators and all these

[21:20](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1280s) teams structured teams of agents that

[21:23](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1283s) work really continuously in the loop and

[21:25](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1285s) we just monitor and decide what to

[21:28](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1288s) build. Uh so I want to really end this

[21:31](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1291s) positively. We should be as humans

[21:33](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1293s) deciding what to build in the software

[21:36](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1296s) not how to build it. uh because that's

[21:39](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1299s) up for the agents and by this uh

[21:42](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1302s) continuous cycle of autonomous software

[21:45](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1305s) I think we can actually achieve that. Uh

[21:48](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1308s) this is one warning chart or if someone

[21:52](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1312s) thinks AI will take the cool cool stuff

[21:54](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1314s) from us. I believe actually it will take

[21:56](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1316s) the annoying stuff and in enterprises

[21:59](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1319s) and organizations you already spend a

[22:00](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1320s) lot on alignments on the meetings as I

[22:04](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1324s) mentioned basically the thing behind

[22:06](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1326s) between the lines that you really need

[22:08](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1328s) you need to get context from everyone

[22:10](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1330s) share your status sync on the things on

[22:12](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1332s) meetings so all these things could be

[22:14](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1334s) actually outsourced to your software

[22:16](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1336s) factory and you could be just talking

[22:18](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1338s) about the cool stuff okay so this is it

[22:22](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1342s) thank you so much go touch some grass

[22:24](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1344s) and let your agents uh built for you.

[22:26](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1346s) Thank you.
