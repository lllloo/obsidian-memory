---
title: "Every Company Is Building Agents That Can't Work Together — Justin Schroeder（補漏段落）"
description: Justin Schroeder 演講官方閱讀頁的補漏段落（Slide chapters、導言、Ideas worth remembering）
created: 2026-12-24
updated: 2026-12-24
source: https://ai.engineer/talks/3Krz7Rdd4JI-every-company-is-building-agents-that-cant
published: 2026-11-10
tags:
  - clippings
  - ai-agent
  - agent-framework
---

> 本檔補 [[AI-Engineer-Schroeder-Standard-Agent-Specification]] 落地時漏抓的官方閱讀頁內容（Slide chapters、導言、Ideas worth remembering）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

## Slide chapters

24 slide and demo groups · Timestamps are approximate.

![Opening title of Justin Schroeder’s presentation.](https://assets.ai.engineer/sites/aiecode2025/sha256/9b262f2eebd2daf5b41e07b125aba860c90ccdcb1096842b51f12773ff63ac67.webp)

Standard Agents 0:00 Justin Schroeder opens with a puzzle that motivates his case for standardizing agents. Why are so many businesses building their own agents when conventional wisdom says a general-purpose agent should suffice?

![MCP servers and Markdown files feed a single general agent in the opening argument.](https://assets.ai.engineer/sites/aiecode2025/sha256/921255d4102c3369a4a9ff7788b724a59b6408b4343e3161af74e2949aa90b87.webp)

The prevailing wisdom 0:51 The conventional recipe gives a smart general agent access to tools through MCP servers and instructions through Markdown files. Schroeder observes that businesses are adopting MCP and still building their own agents.

![A photo of the repair shop accompanies three examples of its work.](https://assets.ai.engineer/sites/aiecode2025/sha256/cfc88d49cbf631b307c0ea28328280367dad044f91184c69ed882ac3417224b5.webp)

Processes at an HVAC repair shop 2:03 An HVAC shop has to check whether a warranty covers a repair and whether the claim came in on time. It also has to dispatch the right crews to each job and secure the necessary permits.

![The four columns give examples from an HVAC repair shop, a university, a cloud provider and work common to any organization.](https://assets.ai.engineer/sites/aiecode2025/sha256/755ea19cee83436e0895ce7490612822fe5b3b81a13da1459f843475014a31c1.webp)

Different organizations, different processes 2:43 An HVAC shop schedules crews, a university administers financial aid, and a cloud provider responds to incidents. All three also have work in common, like payroll and contract review, that AI has to handle reliably.

![Four labeled boxes describe the qualities a business wants from its own process.](https://assets.ai.engineer/sites/aiecode2025/sha256/d83a298c57c00d8f9f7c21076268699ce4084e5c35d2839efc3cab164bb3f598.webp)

What businesses want from their agents 4:11 Businesses want control over how an agent carries out their process. For a warranty claim, that means handling the same claim consistently over time while preserving the company’s voice and tone.

![The trust section explains the cost of giving an agent more freedom than its job requires.](https://assets.ai.engineer/sites/aiecode2025/sha256/9abe58c207e575ea73bb2d3fbd33a39597ff2b042b7e0f5e817b427ea864ceeb.webp)

Why broad capabilities can be a liability 4:27 An agent asked to file a warranty claim might create a new account if it can’t sign in to the portal. Schroeder uses that hypothetical to explain why he restricts an agent’s tools to what its job requires.

One warranty claim from email to decision 5:14 A claim email triggers the warranty agent to look up the equipment and check coverage. If the warranty covers it, the agent attaches photos and submits the claim. Otherwise, it asks the office.

![The warranty process gets its own messages, tools, prompt and model.](https://assets.ai.engineer/sites/aiecode2025/sha256/7f8fa478a8bcd1178deebfbab279527a82e059393296e21ca396cc70f4921916.webp)

What the warranty agent contains 6:15 Schroeder picks warranty claims out of five business processes and gives it a dedicated agent with its own messages, tools, system prompt and model. The agent can work through a claim over multiple turns and be evaluated on that job alone.

![An illustrative table gives each business process its own evaluation pass rate, cost per task and latency.](https://assets.ai.engineer/sites/aiecode2025/sha256/3e077fc6d93862c0457725c3dccafefc258b3846580d2764748a964e6fa2f870.webp)

Score each business process separately 6:34 Scoring each agent separately makes it easy to spot which job needs work. In this illustrative comparison, crew scheduling has the lowest eval pass rate (91%), the highest cost per task ($0.011) and the longest latency (3.1 seconds).

![A dedicated Gmail agent is contrasted with one skill among many in a general agent.](https://assets.ai.engineer/sites/aiecode2025/sha256/e1d57f90f7ab782f7fb7277650eb7bffad132a371542d3ffde7df055bba323be.webp)

Gmail skill and Gmail agent 7:50 Schroeder contrasts Gmail as one of 41 skills for Claude Opus 5.5 with Gmail as DeepSeek V4.1 Flash’s only job. He argues the dedicated agent costs less, can be evaluated on Gmail alone and can work under a larger agent.

![The harness slide surrounds the model, system prompt, tools and messages with responsibilities such as durable state and stop conditions.](https://assets.ai.engineer/sites/aiecode2025/sha256/785100421698cf28ad04c72687bdd06a73d0d66f89b9e307e5999c8c3669bd37.webp)

What sits inside a harness 9:30 The model, system prompt, tools and messages sit at the center of a much larger harness. It decides when the agent stops, coordinates parallel tool calls and saves enough state to resume after errors.

![Six existing protocols cover tool access, know-how, project instructions, agent communication and payments, with the harness left open.](https://assets.ai.engineer/sites/aiecode2025/sha256/00f692b617bf1ec5e706c5b752a9326f61b65c6b00915d6de00e7f3dacfa8c2d.webp)

Where the standards stop 11:58 MCP covers tool access, A2A covers communication between agents, and AP2 and x402 cover payments. Schroeder points out that at the time of the talk, no shared standard specified how the harness itself should run an agent.

![The four boxes name the benefits of sharing a standard agent specification.](https://assets.ai.engineer/sites/aiecode2025/sha256/637910f830e54f50b22b7e99112b8fdb57045f3ad7655ce8a46ce75477229ac0.webp)

What a specification buys 12:42 A shared spec gives coding agents a familiar way to build each new agent, saving time and keeping implementations consistent. Schroeder argues that agents could then run the same way across runtimes and combine into larger agents.

![The announcement slide gives the specification’s name and public site.](https://assets.ai.engineer/sites/aiecode2025/sha256/eb4c5b278d3db09a3cd58d6ec68e506b6fe7b4715d1d806c2341488281a4d7c8.webp)

The Standard Agent Specification 13:21 Justin Schroeder announces the open-source release of the Standard Agent Specification, his team’s proposal for a shared approach to building agents. The specification was available at standardagentspec.org on the day of the talk.

![Justin lists five goals for an agent that can move among hosts.](https://assets.ai.engineer/sites/aiecode2025/sha256/0b510b93fc0ae40a4a9df0c9e552319c09ca097b6fe152a77a319f013ead0838.webp)

Five properties for an agent 13:35 Schroeder defines an agent as deterministic software that uses unpredictable model outputs to pursue a goal. He argues that developers should be free to choose vendors while pairing each domain-specific agent with the model that works best for it.

![A nested diagram locates prompts, tools, hooks and the thread’s state within the package and runtime.](https://assets.ai.engineer/sites/aiecode2025/sha256/84cad2da0ee7a912110d42afde0284f57bff5a938806816175537d7ffe67486a.webp)

Runtime, package and thread 14:52 The runtime hosts an agent package that bundles the model, system prompt, tools, subagents, rules, hooks and effects. Inside that package, the thread holds the messages, files, code and decisions for a conversation.

![Rows pair the two sides of a conversation for an assistant, reviewer, relay and approval gate.](https://assets.ai.engineer/sites/aiecode2025/sha256/4cc352f55d57a71e319e80cb9f05bb47648d6d9bcc620410012b6e52c70b3725.webp)

Two sides of an agent conversation 21:00 Either side of a conversation can be a human, a prompt or a handler. Two prompts can act as worker and reviewer, while a handler can relay messages to a human without calling a model.

![The Gmail subagent example illustrates how a parent must provide a hook before the child can run.](https://assets.ai.engineer/sites/aiecode2025/sha256/d46b394fa2b249f7fef7f73f33df65e9356b33445c96440f007de6cd58d5c07b.webp)

Required parent hooks 23:24 The Gmail subagent declares a gmail\_context hook that shows new mail to the coordinator before the parent runs. You can inspect that requirement before adding the agent, and the agent won’t start if the hook is missing.

![A grid identifies the state and operations available to a running thread.](https://assets.ai.engineer/sites/aiecode2025/sha256/2a245b5cc271942c712652f04d09f8c905a9f7b72d0cf8542a18d6b13f465ad3.webp)

The thread owns its environment 25:04 Each thread has its own messages, file system, tools, subagents and key-value store. Tools, hooks, handlers and endpoints all use the same ThreadState interface to work with that environment, including running sandboxed code when permitted.

The runtime contract 27:23 The runtime advances each thread one step at a time. It saves the model’s response before executing tool calls, then saves the tool results before checking whether to stop.

![The production example shows a planning agent above frontend, graphics, systems and backend agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/edc6edc3f3e1bc002e6f37d98682ffbf2e6076fe695cb6f18ba2b79d9b2ac66f.webp)

A coding agent as a package 28:17 Architecture & Planning coordinates five branches of the coding agent, from Baseline to Backend & Data. Schroeder says the team could install additional agents like skills, each with the ability to execute its own tasks.

![The first runtime demonstrates the path from a local clone to a deployable agent.](https://assets.ai.engineer/sites/aiecode2025/sha256/bb28408036188d82ddbe5f6126fa7f5c35ff035674c7a46c65c16c945cbb27cd.webp)

Standard Agent Builder 29:27 Standard Agent Builder is the first runtime for the specification. Developers can clone it locally, ask a coding agent that already knows the spec to build an agent, then run it locally for free or push it to the team’s cloud for production.

The bicycle warranty assistant in the storefront 32:31 Ottoline’s support chat offers to check battery warranty coverage and arrange a replacement. Schroeder has typed that his battery won’t hold a charge, but the message is still waiting to be sent.

![The closing slide invites new runtimes, shared agents and feedback on the draft specification.](https://assets.ai.engineer/sites/aiecode2025/sha256/224c12f2e87cddf518ba16a6976219e176c73e6474050b49e49b3378c7c9f4fc.webp)

Build it with us 33:48 Schroeder invites developers to build another runtime, package and share domain-specific agents, and flag parts of version 0.2 that are hard to implement. He wants those implementation problems turned into issues and pull requests.

## What It Takes to Hand Someone a Working Agent（標題原檔已有，以下為原檔缺的段落）

At a glance

### Ideas worth remembering

- An HVAC warranty agent can look up equipment, attach photos and file a claim. If login fails, it has no tool to open a new account.
- Sharing an agent’s prompt and tools leaves the next host to decide how many steps it can take, how to run simultaneous calls and where to resume after a failure.
- A common file interface lets hosts change storage without changing the agent because it leaves the host free to decide how to read each file.
