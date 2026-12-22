---
title: "How We Solved Agent Building — Andrew Qu, Vercel"
description: Vercel 的 Andrew Qu 回顧資料 agent 從貼上 schema、分範圍的 agent、沙箱檔案系統、可重用 skill 到 Eve 的幾次重寫
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/9dYcwOkpCE8-we-solved-agent-building
published: 2026-09-15
tags:
  - ai-agent
  - agent-framework
---

> [影片](https://www.youtube.com/watch?v=9dYcwOkpCE8)，上架日以台灣時間計。場次：AI Engineer World's Fair 2026（2026-06-29 至 2026-07-02）。AI Engineer 官方閱讀頁由 defuddle 轉存，導言與 Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-515e6deda971f9eda9eb&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Andrew Qu follows Vercel’s data agent from a pasted Snowflake schema through scoped agents, a sandboxed file system, reusable skills, and Eve. Each rewrite changes how the agent finds context, recovers from mistakes, and uses company knowledge.

![](https://i.ytimg.com/vi/9dYcwOkpCE8/hqdefault.jpg)

## Slide chapters

27 slide and demo groups · Timestamps are approximate.

![Vercel title slide for We Solved Agent Building, presented by Andrew Qu.](https://assets.ai.engineer/sites/aiecode2025/sha256/552862e7ae3e5e4dc1c27ab1cc7e8e7f1c046cd2e35748d4abcfac84291cecef.webp)

We Solved Agent Building 0:15 Andrew Qu introduces Vercel’s approach to agent building and his work across internal engineering and external experimentation.

![Six panels introduce AI SDK, AI Gateway, Fluid Compute, Sandbox, Workflow, and Chat SDK.](https://assets.ai.engineer/sites/aiecode2025/sha256/3c6be5e73a3089a0eb9d3c91bb3cd74343310e841e0c8e1ff928142311cc8ddc.webp)

Vercel AI Products 0:34 Qu says AI SDK gives model providers a shared interface. Vercel’s other tools support model fallbacks, secure code execution, pricing for idle time, and resumable workflows.

![An excerpt about Microsoft's early goal highlights the phrase a computer on every desk.](https://assets.ai.engineer/sites/aiecode2025/sha256/077f9777aed051291ee2c3385191a5fd578e9307d7ead93265248a7abefe2145.webp)

A Computer on Every Desk 1:44 Andrew Qu uses Microsoft’s early goal of a computer on every desk to ask whether every desk could have an agent.

![Centered text reads An agent on every desk.](https://assets.ai.engineer/sites/aiecode2025/sha256/f3b1b8d6139b95bdf126561b8679285e3e6969628c0079884c2344c5f6390009.webp)

An Agent on Every Desk 2:08 Andrew Qu explored this idea with Vercel’s data team, which had to interrupt its work to query and analyze data for colleagues in marketing and sales.

![A user question passes through a giant prompt and a one-shot model call to a naive answer.](https://assets.ai.engineer/sites/aiecode2025/sha256/8e4f5dd21900072dfac714a071bdd7109031c5bb4fe4ecca244e673233e12de4.webp)

V0: The Mega Prompt 3:34 The first version put a question and Snowflake schema into one large prompt and made a single model call. Qu then ran the generated SQL himself.

![TypeScript code calls generateText with a prompt to write SQL from a question and schemas.](https://assets.ai.engineer/sites/aiecode2025/sha256/4afc273aaafaa5ca413c7dc7b6750616b94dc9ac4915339ce2c1bf0b0f7a5b72.webp)

SQL Generation Prompt 3:49 The first version sends a question and schemas in one prompt and asks the model for SQL. Qu then copied the generated SQL and ran it himself to test whether the model could produce valid queries.

![Code chains query, planning, SQL, and reporting calls with scoped tools.](https://assets.ai.engineer/sites/aiecode2025/sha256/fe58eff2c90e01f674221e71febdafea877b177bfc0160cfca9c889a709246ec.webp)

Chained subagents 5:11 D0 chains query, planning, SQL, and reporting calls, each with its own prompt and scoped tools. Each call passes its output to the next, creating a loop from question to answer.

![A user question enters shared context connected to query, execution, planning, and reporting modes, leading to an answer.](https://assets.ai.engineer/sites/aiecode2025/sha256/968dc52b37c25715f22ff62e81f06e85e1011a43e03888bedc1f8ef66df7ac9b.webp)

One agent, many modes 5:57 One agent shares context across query, planning, execution and reporting modes. It can look back on its work and retry planning before reporting an answer.

![Code selects prompts and active tools by agent mode; the execution section is partially visible.](https://assets.ai.engineer/sites/aiecode2025/sha256/85648f15d727f112b4d8dcd27366eb24f7b5a4d738cd3ad341747e921adf9f5d.webp)

Active tools by mode 6:34 Within one generateText call, prepareStep selects a prompt and tools by mode. The agent can search schemas in query mode and validate plans in planning mode. Qu says the team thought it was passing 30% of its evals, but early users asked questions it hadn’t anticipated.

![A question feeds an agent connected to workspace tools, context, scratch space, and outputs, producing an answer or artifact.](https://assets.ai.engineer/sites/aiecode2025/sha256/6b8970dab10152005055c578c6ab6158b5f1aaf9c5d4ebd8e9d0a35a7e2b2a6a.webp)

The agent got a workspace 7:33 Claude Code and Opus 4.5 receive a question and work with tools, context, scratch space and outputs in a workspace, which produces an answer or artifact.

![Code queries an agent about API errors and lists file, SQL, cost, and visualization tools.](https://assets.ai.engineer/sites/aiecode2025/sha256/416b181996af728ad91ddec42cfd9b97aa6e6ed03d2b4536bb6601f825f65486.webp)

Claude Code agent example 8:08 The example asks Claude Code to investigate an API error spike using file, SQL, cost-estimation and visualization tools. Qu says the agent can explore and write work as needed.

![A black slide with the centered statement, “You can just use a File System.”](https://assets.ai.engineer/sites/aiecode2025/sha256/a2e8da057d0fa26d2f0a1ffa741372f6a0e836f9c189c4fe6ee2981800748aee.webp)

You can just use a File System 8:41 Claude Code’s local execution inspired the team to let an agent explore and write using a file system.

![A user question flows to a data agent connected to a file system, search API, web API, Snowflake context, Bash sandbox, and answer or artifact.](https://assets.ai.engineer/sites/aiecode2025/sha256/c31ffe2ee7a81855456c9f8ae70f03f67b4a505cc0247cb42fbbcd7326b3f5b0.webp)

File system agent 8:50 A single data agent can explore files, query APIs, consult Snowflake context and run Bash commands to answer a question or produce an artifact. Qu says Vercel’s eval score roughly doubled with this setup.

![TypeScript code creates a sandbox and Bash tool with semantic-layer files, then passes the tools to text generation.](https://assets.ai.engineer/sites/aiecode2025/sha256/4a9e1252064226fe1ec92169fa60e48726a569532e71c944971a8805cd8626b0.webp)

Sandbox and Bash tool example 9:35 The TypeScript example creates a sandbox, attaches the semantic layer as files and passes the resulting Bash tools to generateText alongside the user’s query. The agent can then read, write and execute files in the sandbox.

![A Vercel blog post describes simplifying a text-to-SQL agent to use Bash and direct file access.](https://assets.ai.engineer/sites/aiecode2025/sha256/2917531c75896e4a0d956d9819140e914800d444e64439607f77db20886cda1c.webp)

We removed 80% of our agent’s tools 9:55 Vercel stripped its text-to-SQL agent down to Bash and direct file access. Qu says the simpler agent answered many questions the earlier version had failed.

![Several example data questions feed into a data agent, followed by distillation into a skill.](https://assets.ai.engineer/sites/aiecode2025/sha256/e9bf7d8f193b1f96c826b5c086d2f95a42476010a593955e45e446feb6ddb3ac.webp)

Patterns show up 10:07 A recurring job distills recent data queries into skills, giving future agent runs context from earlier work. Qu says the team has roughly 100 skills, from aggregations to specific data lookups.

![TypeScript code creates a skill tool and Bash tools, then supplies them to a tool-loop agent.](https://assets.ai.engineer/sites/aiecode2025/sha256/e2febc3470605f6c33bad65d2f7431db0a21535abe72b1bc94d9b88a374cb17b.webp)

Skills and Bash tool example 11:08 The example loads a skills directory, passes its files and instructions to the Bash tool, and gives both the skill and Bash tools to a tool-loop agent.

![A flowchart progresses from a simple prompt through subagents, agent modes, Claude Code, the file system and skills to an unknown next step.](https://assets.ai.engineer/sites/aiecode2025/sha256/054efcbcda3efd9e081bf351510af82df7a883a2052f18f40bbd24b9f2a4a8af.webp)

Agent development progression 11:21 Qu traces a path from a simple prompt through subagents, agent modes, Claude Code, the file system and skills, then asks how developers can start from the latest insights instead of rebuilding them.

![A question about building Next.js for agents sits beside an example Next.js project tree.](https://assets.ai.engineer/sites/aiecode2025/sha256/e018a97546d5584c3e354154a485375bd4c45f704d2d3dac338ecf3780941665.webp)

Next.js for agents 12:03 Qu proposes applying Next.js file conventions to agents: developers would declare skills, tools and channels in folders, and the framework would build an agent from them.

![An announcement graphic introduces Eve as Next.js for agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/5660bc7af9697c6bb56c0c9ef7f29c64304743d8fc19280541b408aa186233c8.webp)

Announcing Eve 12:44 Qu introduces Eve, an agent framework for starting from a template and adding custom knowledge, tools and channel integrations.

![A diagram shows runtime components for workflows, models, sandboxing, connections and tools alongside supported channels.](https://assets.ai.engineer/sites/aiecode2025/sha256/0341ae18ee9f91e0bfb6374564d5633daad99e583e438c04a41f96cfbeb5ff5d.webp)

Agent runtime and channels 13:02 Vercel Workflows checkpoints the agent’s progress so it can pause between messages and resume when one arrives. The runtime handles model calls, isolated execution and tools, while Chat SDK connects the agent to channels such as Slack and GitHub.

![A project tree organizes agent instructions, tools, subagents, skills and a channel.](https://assets.ai.engineer/sites/aiecode2025/sha256/d197eb097b35ac85d8bc1b3529bcb7411957a1d061a20e792e3f0b1643ca4c80.webp)

Example agent project structure 13:49 The rewritten agent groups instructions, tools, subagents, skills and a Slack channel in one file tree. Qu says this structure makes the agent easy to compose and iterate on.

![A social media post describes a benchmark comparing agents built on Eve with Claude Code, accompanied by a small results chart.](https://assets.ai.engineer/sites/aiecode2025/sha256/2f4a328fd1c69cdc5b9647b9544c1fa5d5e01604291019bd7da4b2af5dd85db5.webp)

Eve benchmark post 14:11 Ora asked agents to figure out how to integrate with products across multiple domains. In its benchmark using Fable and Haiku, Ora reports that agents built on Eve took 7% fewer steps and achieved roughly twice the native success of Claude Code.

![An agent run shows tool calls and a summary of completed tasks in the Vercel dashboard.](https://assets.ai.engineer/sites/aiecode2025/sha256/6efa89fa08ca657daca09756eef2d84cf9ae5711beb378ab2da8cc895ab49bfb.webp)

Agent run observability 14:43 The run shows three Linear issues, a Salesforce update approval prompt, and a completion summary. The side panel exposes a tool call’s criteria and output.

![A Vercel slide displays the Eve website address.](https://assets.ai.engineer/sites/aiecode2025/sha256/06c50470c8f275f5ec3d1746cf49d535ab50f9eb2aa498b3435a232eec454353.webp)

Get started with Eve 14:59 Andrew Qu points to eve.dev as a starting point: clone a template, deploy it, and self-host if needed. He encourages teams to build agents with company-specific knowledge.

![A Vercel thank-you slide lists Andrew Qu and his social profiles.](https://assets.ai.engineer/sites/aiecode2025/sha256/1aea3d338c05889237a36cf2defe0876d94976b95573f1f0847a4bc918df1c5d.webp)

Thanks 17:08 Andrew Qu shares his social profiles and invites attendees to chat outside.

![White AI Engineer World's Fair logo centered on a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/f180df864a5b2fd68ff08a80f18e0bf34350f99f2adbb8eceefe2debc983352d.webp)

AI Engineer World's Fair 17:25 The AI Engineer World’s Fair closing card appears after Qu thanks the audience and invites them to chat outside.

At a glance

### Ideas worth remembering

- Automate the complete question-to-answer workflow: interpreting data relationships, executing and revising SQL, and explaining the result.
- A summary-only handoff can leave a SQL agent without the context to revisit a mistaken join. One stateful agent could return to exploration when execution exposed the mistake.
- Exposing the semantic layer as files lets an agent search it inside a sandbox with familiar file operations and bash. Vercel also uses a few custom tools.
- Turning common queries into reusable skills carries context from earlier runs into later ones. A recurring job produced roughly 100 such skills.
- Eve assembles agents from folders of skills, tools and channels. D0 still needed to know how Vercel customers relate to their web properties to choose what to query.

01 [0:12 ↗](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=12s)

### From agent infrastructure to a data-team bottleneck

[Andrew Qu](https://www.andrewqu.com/), Vercel’s Chief of Software, begins with the infrastructure surrounding agents. The AI SDK supplies a common interface across model providers; he contrasts changing one line with replacing 300–400 lines of provider-specific code. Model fallbacks, secure execution, durability, and resumability address other operational needs. His internal experiment asks what useful business work those capabilities can support.

![Recording frame at 95 seconds](https://ai.engineer/api/talk-essay-media/ead6122664feae253c44a40136e94185e6d7e997f1cfb1cccd7275bb5e827732)

Recording frame at 95 seconds

The ambition was “an agent on every desk.” At [1:46](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=106s), that ambition turns into a practical search: ask people in marketing, sales, finance, and legal what they dislike doing. The strongest candidate comes from the data team, which is lean and growing more slowly than the company’s demand for analysis.

A question about a customer or product interrupts a data scientist’s existing work. They must write a query, process its output, analyze the result, and return a recommendation. Meanwhile, customer data, analytics, metrics, and sales information still need to be aggregated and made usable. Qu and the VP of data therefore target the whole question-to-answer workflow: completing individual requests should stop consuming so much of the team’s time.

02 [3:46 ↗](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=226s)

### Generating SQL becomes an end-to-end workflow

The first prototype, introduced around [3:46](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=226s), tests a small capability before automating the surrounding work. A dump of the Snowflake schema goes into a large system prompt with a question. The model returns SQL, and Qu copies it into the database interface and runs it himself. The result gives him enough confidence to continue improving the context and harness, while execution still depends on a person.

![Recording frame at 230 seconds](https://ai.engineer/api/talk-essay-media/6cbc705a508f202ade5ee84b0dbc6d0835c31679b18102d724cc09625860123f)

Recording frame at 230 seconds

A useful answer requires several kinds of work:

- **Interpretation and exploration:** Understand the question, inspect the semantic layer, and find the join patterns that connect the relevant entities.
- **Execution and revision:** Run SQL, then revisit it if execution fails or the query is too expensive.
- **Reporting:** Turn the results into visualizations, written analysis, or a retrospective.

Generated SQL is an intermediate artifact. Execution can reveal that the earlier interpretation needs to change.

At [4:48](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=288s), the second version gives those phases separate agents. **D0**, the data science agent, becomes a chain covering query interpretation, planning, execution, and reporting. Each specialist has a dedicated system prompt and tools restricted to its job. Schema exploration, for example, can read entity YAML and search schemas before passing its findings onward.

This version removes the manual SQL copying and completes the loop from question to answer. The architecture expresses the workflow through explicit handoffs: each stage does its assigned work, then gives the next stage enough information to continue. That is a real improvement in automation, but the contents of those handoffs become the next design problem.

03 [5:47 ↗](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=347s)

### One agent can revisit the decision that failed

The chain passes only a summary and a small snippet of preceding work to each downstream agent. At [5:47](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=347s), the redesign begins with a different requirement: let the system look back through its work and reconsider how it reached its current state. D0 becomes one agent that shifts among planning, building, executing, and reporting while retaining the broader working context. Qu describes a possible maximum of 100 steps for that run.

![Recording frame at 391 seconds](https://ai.engineer/api/talk-essay-media/82fb3a8dbed6b6dd1653b2cb3ed07ba051ad2b61f5103feb1182a5863e02618a)

Recording frame at 391 seconds

Follow the join-error case through this change. An execution attempt exposes a problem with how the query connects entities. The single agent can return to exploration, read more of the semantic layer, reconsider the relationship it chose, and try execution again. The important change is the direction of travel: a failure can send the same run backward to investigate an earlier decision, with its reasoning history still available.

How does retaining history change recovery? The diagram shows exploration and execution inside one run, with an error returning the agent to the information that can explain it. Reporting follows the result, rather than forcing every execution attempt directly into a reporting stage.

Confidence in that recovery loop leads to a small rollout among trusted users, avoiding very critical workloads. The verdict is “awful.” The team had been pleased to pass 30% of its evaluations—“we thought we were cooking”—but employees ask questions the team had not anticipated. Manually mapping each new scenario into the system does not look scalable.

### Recovery within one D0 run

**Explore relationships** same-run — Read the semantic layer and determine join patterns.

**Build and execute SQL** same-run — The same agent moves from planning into execution.

**Report the result** same-run — Explain or visualize the query output.

Keeping the working history lets an execution or join error trigger more exploration before another attempt.

Read the diagram as text
- **Explore relationships.** same-run — Read the semantic layer and determine join patterns.
- **Build and execute SQL.** same-run — The same agent moves from planning into execution.
- **Report the result.** same-run — Explain or visualize the query output.
- Explore relationships → Build and execute SQL: Use the discovered join patterns.
- Build and execute SQL → Explore relationships: Execution or join error: read more and reconsider.
- Build and execute SQL → Report the result: Turn results into an answer.

04 [7:18 ↗](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=438s)

### Put the semantic layer where the agent can explore it

At [7:48](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=468s), **Claude Code** used with **Opus 4.5** provides a different reference point. It answers many questions that trouble the custom agent. Qu attributes much of its advantage to an ordinary environment: a file system with a minimal set of operations for listing files, reading them, and running bash.

![Recording frame at 546 seconds](https://ai.engineer/api/talk-essay-media/65244fa11479878ee880cd4876b2b7414ae5c1a456a0c878f76b0ef2739a710c)

Recording frame at 546 seconds

The proposed mechanism is familiarity and freedom to investigate. Models are well trained on these operations, so the harness can let them explore and write intermediate work instead of prescribing every discovery through a specialized tool. A few tools can support many sequences of work; the agent chooses the sequence as it learns what the question requires.

D0 is rebuilt in a sandbox containing the whole semantic layer. Bash, `grep`, file reads, and file writes let it inspect that material, while a few additional tools handle Vercel-specific capabilities. In the join-error example, the recovery loop now has a searchable working environment: the agent can return to the dumped definitions and investigate what it misunderstood. The semantic layer is available as files to explore, rather than only through the earlier narrow schema tools.

Qu reports that the evaluation score roughly doubles through the progression from the single agent to the Claude Code SDK and then the purpose-built file-system agent. The model and harness both changed, and the talk gives no evaluation methodology that separates their contributions, so this is a reported improvement in the combined system. The implementation he describes is small: attach a bash tool to a sandbox and supply files the agent can read, write, and execute.

The newly successful questions encourage broader access within Vercel and a public write-up. Qu calls it a “banger blog post” and says it accounted for 70% of Vercel’s website traffic during the week he wrote it. That is the moment the internal experiment becomes a pattern other builders want to adopt.

05 [9:47 ↗](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=587s)

### Repeated questions become knowledge for the next run

Broader use produces thousands of queries a day. At [10:17](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=617s), the next opportunity comes from repetition: customer metrics, sales metrics, npm downloads, product lookups, and billing questions often share the same shape even when their subjects differ.

![Recording frame at 662 seconds](https://ai.engineer/api/talk-essay-media/8f644924818549c3cb21be84b4bc52810a15b3b4a98ec6e92161333e672bee34)

Recording frame at 662 seconds

A recurring job takes recent queries and tries to distill them into skills. Qu reports roughly 100 skills covering aggregation and specific lookups. A new run previously began with the semantic layer and system prompt; a skill adds contextual knowledge from work already done. The persistence is in reusable files that later runs can use, rather than a described model-retraining process. The talk leaves skill validation and selection unspecified.

What crosses from one run to another? The diagram separates the stream of recent questions from the reusable skills folder. It makes the accumulation visible: the recurring job turns repeated work into additional starting context, so each new run need not rediscover every familiar procedure.

Qu also mentions [skills.sh](https://skills.sh/) for discovering and running agent skills. Inside Vercel, however, the larger distribution problem is D0 itself. Employees keep forking it at different stages of development, inheriting whichever architecture existed at the time. A framework could let the next builder begin with the latest insight instead of repeating the whole journey.

### Recent queries become reusable starting context

**Recent queries** Repeated aggregations, product lookups, billing requests, and other questions.

**Recurring distillation job** Attempts to turn recurring query patterns into skills.

**Skills folder** Roughly 100 skills preserve context from prior work.

**New agent run** Starts with reusable knowledge alongside the system prompt and semantic layer.

The recurring job carries knowledge across runs by adding skills to the file-system environment.

Read the diagram as text
- **Recent queries.** Repeated aggregations, product lookups, billing requests, and other questions.
- **Recurring distillation job.** Attempts to turn recurring query patterns into skills.
- **Skills folder.** Roughly 100 skills preserve context from prior work.
- **New agent run.** Starts with reusable knowledge alongside the system prompt and semantic layer.
- Recent queries → Recurring distillation job: Supply recent work.
- Recurring distillation job → Skills folder: Distill common patterns.
- Skills folder → New agent run: Carry prior context forward.

06 [11:38 ↗](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=698s)

### Eve turns the working pattern into file conventions

At [12:09](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=729s), the framework analogy is Next.js. File conventions let developers declare application structure while the framework determines how pages, functions, and caching fit into infrastructure. For agents, the proposed conventions are folders for skills, tools, and channels. Builders supply knowledge, capabilities, and ways to interact; the framework composes them.

![Recording frame at 824 seconds](https://ai.engineer/api/talk-essay-media/2e2f7bed5e48cf49cacbead0281ac7615515a00e7655c46b2cc9c4d99c925b3f)

Recording frame at 824 seconds

**Eve**, released two weeks before the talk, packages that approach. A sample template supplies the starting agent, which builders extend with custom knowledge, tools, and familiar channels. The architectural distinction is between those channels and the runtime that performs the work.

The runtime has several parallel responsibilities:

- **Durability:** Support work that must continue or resume. The integrated Vercel path uses Vercel Workflows.
- **Isolated execution:** Give executable work an isolated environment. Vercel Sandbox supplies this part of the hosted setup.
- **Model access:** Allow different model interfaces, including an adapter for OpenAI’s Responses API.
- **Connections:** Reach other systems through adapters and connectors. Vercel Connect generates short-lived OAuth tokens.

The open adapter options named in the talk include Postgres, OpenAI’s Responses API, Docker, and other connectors. These examples are not all assigned to a particular runtime responsibility. The talk does not develop the underlying persistence, isolation, or token protocols.

D0 is rewritten in Eve while the framework is being built. The resulting agent is expressed through system instructions, skills, and tools, replacing more convoluted structures behind earlier versions. The maintainability benefit is that the pieces shaping behavior are easy to compose and iterate on.

One beta partner rebuilds a service-testing agent that visits websites, installs services, and attempts to use them. Qu reports fewer steps, better success, and better insights than the partner obtained with an off-the-shelf coding agent. This is a qualitative comparison without numerical results or test conditions, illustrating the intended value of a purpose-built agent rather than establishing a general performance advantage.

At [14:44](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=884s), deployment on Vercel adds visibility into the work itself: agent runs, tool calls, individual steps, estimated costs, and possible optimizations. Those views expose the path to an answer, giving builders something more useful to inspect than the final response alone. Qu closes the product introduction with [eve.dev](https://eve.dev/), where builders can clone a template, deploy it, or self-host if needed.

07 [15:00 ↗](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=900s)

### Company knowledge makes the automation useful

The ending returns to the choice to build D0. At [15:30](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=930s), database connectivity gives way to the harder question of business understanding. Vercel had tested vertical agents that could connect to Snowflake and run queries. Its own agent’s distinguishing ingredient was specific company knowledge: customers have websites and web properties, and useful analysis requires knowing how those entities relate and when to query particular information.

That explains why a semantic layer and reusable procedures matter so much. The agent needs guidance about what the company’s data means and how the business uses it. Qu regards packaged agents as useful to try, but recommends building a custom agent with as much company-specific knowledge as possible when seeking deeper value. This recommendation grows from Vercel’s experience rather than a comparison covering every organization.

Vercel has roughly 20 internal agents that Qu considers to have found useful roles:

- **Marketing:** Retrospectives and identifying whom to contact.
- **Legal:** An initial contract redline when a new negotiation arrives.
- **Data:** Answering data questions through the data science agent.

The scope of the legal example matters: the agent produces a first redline, one contribution to the negotiation.

The data-team example reaches its most useful outcome here. Individual questions no longer consume so much of the day, and the team can spend more time improving Snowflake performance, adding missing data sources, and filling gaps it previously could not address. Qu reports time savings and greater productivity without measured hours. The concrete organizational change is the shift from repeatedly writing requested queries toward improving the system that supports future analysis.

The invitation extends to companies of different sizes and to work in HR, finance, and sales. Start with tasks people dislike or spend too much time doing, then supply the knowledge needed for that particular job. Eve is Qu’s preferred way to assemble those agents; the lesson from D0 is why the assembly must include the company’s own relationships and procedures.

### Resources

#### From the talk

- [skills.sh](https://skills.sh/) Reference [11:09](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=669s)
	The destination Qu names for discovering and running agent skills, a practical next step for exploring reusable capabilities.
- [Eve](https://eve.dev/) Reference [15:00](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=900s)
	Qu’s starting point for cloning an agent template, adding company knowledge and tools, and choosing deployment or self-hosting.

#### Related talks

- [Don't Build Agents, Build Skills Instead](https://ai.engineer/talks/CEvIs9y1uog-agent-skills)
	Develops the complementary idea of reusable procedural knowledge, including file-based skills and selective loading of their contents.
- [Why We Killed Our Multi-Agent Pipeline — Subbiah Sethuraman and Abhilash Asokan, ZS Associates](https://ai.engineer/talks/u6jJcIFDLE4-why-we-killed-our-multi-agent-pipeline)
	A companion topic for examining the decision to replace specialized agent handoffs.

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=12s) Hey everyone, thanks for coming. I'm

[0:15](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=15s) Andrew. I'm the chief of software at

[0:17](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=17s) Verscell

[0:19](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=19s) and I'm here to talk to you about how we

[0:21](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=21s) solved agent building at Verscell. I'm

[0:24](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=24s) the chief of software. So I work on a

[0:26](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=26s) mix of internal engineering, external

[0:28](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=28s) experimentation, and generally being at

[0:30](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=30s) the frontier and building new libraries,

[0:32](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=32s) frameworks, and technologies. For those

[0:34](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=34s) of you that don't know Verscell,

[0:37](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=37s) Verscell builds a gentic infrastructure

[0:39](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=39s) so people can build what's next. We get

[0:42](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=42s) started in the web world helping people

[0:43](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=43s) ship websites and web apps without

[0:46](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=46s) having to worry about the infrastructure

[0:47](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=47s) that doesn't make their app any better.

[0:49](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=49s) It can scale to a million and scale down

[0:50](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=50s) to zero effortlessly. But we're seeing a

[0:53](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=53s) change in what people want to build. You

[0:55](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=55s) know, people started by building pages,

[0:57](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=57s) but now we see them want to build

[0:58](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=58s) agents. And we've been embarking on a

[1:00](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=60s) similar journey to make it easy for

[1:02](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=62s) people to build agents and agentic

[1:05](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=65s) applications easier. We built this thing

[1:08](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=68s) called the AIDK. So instead of needing

[1:10](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=70s) to switch out 300 400 lines of provider

[1:13](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=73s) specific code, you're just going to

[1:14](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=74s) switch out one line of code and we have

[1:16](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=76s) the same model interface underlying for

[1:18](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=78s) all these different providers.

[1:21](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=81s) We built a lot of other tools to make it

[1:22](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=82s) easier to have model fallbacks, secure

[1:25](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=85s) code execution, better pricing when it's

[1:27](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=87s) inactive and waiting for responses, as

[1:29](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=89s) well as for durability and resumability.

[1:32](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=92s) And I'm here to talk to you about how I

[1:35](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=95s) went on this crazy experiment roughly a

[1:37](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=97s) year ago that led to a aentic explosion

[1:41](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=101s) at Verscell and led to a really cool

[1:43](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=103s) thing that we built recently

[1:46](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=106s) about uh this is 1980. Uh, Bill Gates

[1:49](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=109s) before my time had this quote saying he

[1:52](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=112s) imagined there would be a computer on

[1:53](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=113s) every desk and in every home. You know,

[1:55](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=115s) that was probably pretty contrarian then

[1:57](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=117s) and today it seems like very normal to

[2:00](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=120s) have that happen. And me and the CTO had

[2:03](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=123s) this thought, you know, instead of a

[2:06](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=126s) computer on every desk, could we

[2:08](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=128s) potentially have an agent on every desk?

[2:10](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=130s) You know, today we only really use

[2:13](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=133s) agents for coding and technical

[2:15](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=135s) workloads, but we're starting to see

[2:17](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=137s) expansion into things like design,

[2:19](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=139s) product management, and other verticals.

[2:22](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=142s) And this was maybe about a year ago, so

[2:24](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=144s) I would say I'm pretty early to this,

[2:25](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=145s) but that was when it was like sonnet 4

[2:27](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=147s) and things weren't as sophisticated as

[2:29](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=149s) they were today. And I tried to actually

[2:32](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=152s) explore this out, see what we could do

[2:34](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=154s) about it. I went around to various job

[2:36](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=156s) functions at Verscell, marketing, sales,

[2:39](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=159s) finance, legal, and I asked them, what

[2:41](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=161s) do you hate most about your job? And the

[2:45](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=165s) most compelling use case I heard was

[2:47](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=167s) that the data team, they were growing.

[2:50](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=170s) They were a very lean team, but Versel

[2:52](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=172s) was growing faster. You know, they had

[2:54](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=174s) so much more data from customers,

[2:56](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=176s) analytics, metrics, sales. They just had

[2:59](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=179s) to keep on aggregating and keep on

[3:01](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=181s) making available for themselves to use.

[3:05](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=185s) And at this time, if you think about

[3:07](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=187s) what the data science people ever have

[3:08](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=188s) to do, whenever someone from marketing

[3:10](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=190s) or sales has a question about a customer

[3:12](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=192s) or product, the data science team has to

[3:15](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=195s) drop everything they're doing, write the

[3:17](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=197s) query, process it, do an analysis, and

[3:19](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=199s) come back with some recommendation on

[3:21](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=201s) what to do. And this was really killer

[3:24](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=204s) to productivity. You know, the data team

[3:26](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=206s) did not want to drop everything and just

[3:28](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=208s) write queries all day. And so I worked

[3:29](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=209s) with our VP of data to try to build a

[3:31](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=211s) better way for them to operate this way.

[3:36](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=216s) And so if you think about the very first

[3:37](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=217s) thing you would ever do if you want to

[3:39](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=219s) try to use AI to solve a problem, you

[3:41](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=221s) may just build like a huge mega prompt.

[3:43](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=223s) You know, you just have a question, you

[3:46](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=226s) pass into an LM, you have it respond,

[3:48](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=228s) and that's it. You know, this was how

[3:50](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=230s) the first version really looked.

[3:51](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=231s) Honestly, I asked them for a dump of of

[3:54](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=234s) the snowflake schema. I pasted it into a

[3:57](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=237s) system prompt with a question and then

[3:59](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=239s) when it generated SQL I actually copy

[4:01](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=241s) and pasted that in and just ran it

[4:02](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=242s) myself. You know I just want to see are

[4:04](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=244s) the models good enough today in order to

[4:06](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=246s) write valid SQL given some decent

[4:09](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=249s) structure. And I would say this gave us

[4:11](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=251s) a little bit of confidence that you know

[4:13](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=253s) models today aren't that good but maybe

[4:15](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=255s) we can harness engineer or make the

[4:17](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=257s) context around it a little better and

[4:19](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=259s) give us some more guardrails to operate

[4:21](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=261s) a little better.

[4:22](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=262s) And so if you actually think about what

[4:24](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=264s) a data scientist actually needs to do

[4:25](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=265s) when they get a question, you know, they

[4:27](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=267s) have to process the question, they may

[4:29](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=269s) have to explore the semantic layer and

[4:31](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=271s) actually figure out what the join

[4:32](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=272s) patterns are. They will actually go and

[4:34](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=274s) execute the SQL. They may go back and do

[4:37](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=277s) that again if the SQL did not execute or

[4:39](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=279s) was too expensive. And they'll

[4:40](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=280s) eventually report on it, including

[4:42](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=282s) visualize the data, maybe write some

[4:44](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=284s) paragraphs, maybe do a retro, maybe do

[4:46](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=286s) some other stuff.

[4:48](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=288s) And so if you think about those

[4:49](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=289s) different phases, me and the VP of data

[4:51](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=291s) tried to sit down and map those out into

[4:53](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=293s) specific agent workloads. And so the

[4:55](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=295s) second version of this data science

[4:57](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=297s) agent uh called D0. I'm going to

[4:59](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=299s) reference D0 from now on is you ask a

[5:02](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=302s) question. We have a query agent that

[5:04](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=304s) passes on a query to the planning agent

[5:06](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=306s) that will then have an execution agent

[5:08](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=308s) etc. And if you chain all of these

[5:11](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=311s) together, you actually get something

[5:12](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=312s) that looks like this where each agent

[5:14](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=314s) has a very dedicated system prompt

[5:16](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=316s) focused to what that does with tools

[5:18](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=318s) scoped to exactly that function. So

[5:20](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=320s) example here, you can see that for the

[5:23](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=323s) first one, the planning agent has a read

[5:25](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=325s) entity YAML and a and a search schemas

[5:29](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=329s) tool. And so it will only use those

[5:32](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=332s) capabilities until it has an answer to

[5:34](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=334s) pass on to the planning agent and then

[5:36](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=336s) to the SQL agent and then to reporting.

[5:38](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=338s) And this was getting better. You know,

[5:40](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=340s) we were able to get away from having to

[5:42](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=342s) copy and paste a SQL and have to come

[5:45](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=345s) back and report on it. It was now

[5:46](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=346s) actually doing like the end to end loop

[5:48](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=348s) from question to answer.

[5:51](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=351s) But we started hitting some walls with

[5:54](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=354s) this architecture. And around this time

[5:56](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=356s) we came to the conclusion that you know

[5:58](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=358s) what you actually need is you need one

[5:59](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=359s) agent with all the mega context within

[6:01](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=361s) it and for it to sort of manage its own

[6:04](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=364s) memory. You know this was around the

[6:06](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=366s) time when we realized that you want to

[6:10](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=370s) actually have the agent be able to look

[6:11](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=371s) back on what it's done sort of reflect

[6:13](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=373s) and figure out the steps that got to get

[6:15](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=375s) here. And with the previous model you

[6:17](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=377s) may have noticed that the only thing

[6:18](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=378s) that the next agent gets is a summary

[6:21](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=381s) and a small snippet of the previous

[6:22](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=382s) thing that was done. Now this way you

[6:24](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=384s) can imagine that you have one mega agent

[6:27](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=387s) and internally it manages its own state.

[6:29](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=389s) At some points it's planning, some

[6:31](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=391s) points it's building, some points it's

[6:32](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=392s) executing and some points it's

[6:33](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=393s) reporting. And this is sort of what it

[6:36](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=396s) looked like. You know you have one big

[6:38](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=398s) AI call maybe max steps 100 and you give

[6:42](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=402s) it the ability to manage its own state

[6:44](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=404s) based on where it's at inside of its

[6:46](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=406s) execution journey. And so you can see

[6:48](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=408s) similar tools, you can see a similar

[6:50](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=410s) shape, but the best part about this is

[6:51](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=411s) if it ever ran to an error when

[6:53](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=413s) executing or joining, it could go back

[6:55](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=415s) and explore more or it could go and read

[6:57](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=417s) more and figure out what it was doing

[6:59](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=419s) wrong. And it was very good at this

[7:01](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=421s) point. We were pretty confident in the

[7:04](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=424s) actual system at hand and we actually

[7:06](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=426s) spread it to a few trusted members ever.

[7:08](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=428s) You know, this is a very powerful tool

[7:10](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=430s) and we didn't really want to put in the

[7:11](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=431s) hands of the wrong people or people that

[7:12](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=432s) were using very critical workloads. So,

[7:15](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=435s) we got to a few people's hands and the

[7:17](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=437s) immediate response was it was awful. You

[7:18](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=438s) know, we thought we were cooking. We

[7:20](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=440s) thought this was, you know, nailing 30%

[7:22](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=442s) of our evals, but we couldn't have

[7:24](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=444s) anticipated some of the questions that

[7:25](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=445s) were being asked. And for us to spend

[7:27](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=447s) more time manually mapping out some of

[7:29](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=449s) these scenarios, it didn't seem like a

[7:32](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=452s) very scalable way to do this.

[7:35](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=455s) And then claude code and opus 4.5 came

[7:39](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=459s) out. Well, more like Opus 4.5 came out

[7:41](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=461s) and it in tangent with claw code which

[7:43](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=463s) is so powerful. You know they sort of

[7:46](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=466s) unlocked the concept of a file system

[7:48](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=468s) agent and we on the side were like wow

[7:52](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=472s) clawed code and Opus 4.5 is basically

[7:55](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=475s) AGI compared to what we had before. You

[7:57](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=477s) know it would answer most of our

[7:58](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=478s) questions without even without even

[8:02](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=482s) missing a beat um compared to the

[8:03](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=483s) handgrown agent we had. And when we

[8:05](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=485s) tried to step back and wonder what we

[8:07](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=487s) were doing wrong and why this was so

[8:08](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=488s) much better, we realized that the big

[8:11](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=491s) unlock was that it was just a file

[8:13](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=493s) system. You know, we it had a very

[8:15](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=495s) minimal set of tools, list file, read

[8:17](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=497s) file, run bash, and we gave a few more

[8:20](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=500s) here for uh our own data agent use case.

[8:24](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=504s) But the biggest thing was it was able to

[8:26](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=506s) use the tools that agents are well

[8:28](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=508s) trained on and was able to explore and

[8:30](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=510s) write work where it needs to. you know,

[8:32](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=512s) we weren't giving it claw code was not

[8:35](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=515s) giving it a very prescriptive set of

[8:36](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=516s) tools. It was sort of just letting it go

[8:38](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=518s) wild and explore emergent behavior. And

[8:41](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=521s) so from this, we learned that you can

[8:43](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=523s) really just use a file system. You know,

[8:45](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=525s) we we saw the learnings from claw code

[8:47](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=527s) and how powerful it was given that it

[8:49](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=529s) just executes locally. And we tried to

[8:52](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=532s) rebuild it in a way that was very cloud

[8:54](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=534s) codeesque. You know, it was now going to

[8:56](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=536s) run in a sandbox. That sandbox would

[8:58](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=538s) dump the whole semantic layer into it.

[9:00](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=540s) You could the agent would be able to

[9:02](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=542s) grab, bash, read file, write file all

[9:04](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=544s) around to figure out what it needs and

[9:06](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=546s) we would just sprinkle a few tools on

[9:07](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=547s) top to make sure it could do everything

[9:08](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=548s) that is versel specific.

[9:12](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=552s) And this was actually the biggest unlock

[9:14](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=554s) ever. You know, the leap from single

[9:17](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=557s) agent to cloud code SDK and then from

[9:19](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=559s) cloud code SDK to file system agent in

[9:22](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=562s) general, fine-tuned or purpose-built for

[9:25](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=565s) our use case was an amazing leap. At

[9:27](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=567s) this point, we were starting to get

[9:28](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=568s) ready to give it away to more people at

[9:31](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=571s) Versell.

[9:32](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=572s) And at this point, the eval score

[9:35](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=575s) basically doubled. And I wrote this uh

[9:37](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=577s) this is basically how it looks. Um it's

[9:39](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=579s) very simple. You just give it a bash

[9:41](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=581s) tool. We have a nice helper called bash

[9:42](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=582s) tool on npm and you attach it to a

[9:45](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=585s) sandbox and you can attach files to the

[9:46](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=586s) sandbox for it to read, write and

[9:48](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=588s) execute.

[9:50](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=590s) And after this revelation and after I

[9:52](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=592s) saw that we were passing so many of the

[9:54](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=594s) questions that we failed to do before, I

[9:56](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=596s) wrote this banger blog post. It's uh

[9:58](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=598s) it's actually up today. And the week

[10:01](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=601s) that I wrote this, it was responsible

[10:02](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=602s) for 70% of our versel.com traffic. So

[10:05](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=605s) you know it's a banger. And after that,

[10:09](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=609s) the next logical step was that we want

[10:12](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=612s) to figure out the common use cases we

[10:14](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=614s) had. So by then we've already sort of

[10:16](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=616s) let a leash on all of our cell and we

[10:19](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=619s) were getting thousands of queries a day

[10:21](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=621s) from people wanting everything from

[10:23](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=623s) customer metrics sales metrics number

[10:25](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=625s) metrics npm downloads and it turns out

[10:28](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=628s) that a lot of these queries are actually

[10:30](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=630s) the same in shape you know there's only

[10:31](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=631s) so many ways you can do an aggregation

[10:33](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=633s) only so many ways you can look up a

[10:34](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=634s) product only so many ways you can do

[10:36](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=636s) billing info and so we actually have a

[10:38](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=638s) recurring job that takes the most recent

[10:40](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=640s) queries and tries to distill them into a

[10:42](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=642s) skill and right now we have roughly 100

[10:44](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=644s) skills that do a mix of aggregation all

[10:47](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=647s) the way through looking up specific data

[10:49](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=649s) about certain people. And we found this

[10:51](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=651s) very effective because if you think

[10:53](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=653s) about every new agent run, it sort of

[10:55](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=655s) just starts from nothing. You know,

[10:56](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=656s) there's really no pre-established

[10:58](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=658s) context besides, you know, the semantic

[11:00](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=660s) layer and the system prompt. But with a

[11:02](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=662s) skill, it already starts off with a lot

[11:04](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=664s) of contextual knowledge that has

[11:05](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=665s) otherwise already been done.

[11:09](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=669s) And this is roughly how it looks. It's

[11:11](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=671s) very similar to the previous one, but

[11:12](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=672s) the inclusion of a skills folder is

[11:14](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=674s) actually very powerful. Um, we also

[11:16](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=676s) built this tool at Verscell called

[11:17](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=677s) Skillsh. It's the most popular way to

[11:19](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=679s) find agent skills and run them yourself.

[11:23](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=683s) And I I'm saying all this because this

[11:25](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=685s) journey is something that most of you

[11:27](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=687s) may hit once in a while where you start

[11:29](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=689s) from something simple and you gradually

[11:30](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=690s) add complexity and you eventually hit a

[11:32](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=692s) system in which you can ship to prod.

[11:35](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=695s) And I'm telling you this because at

[11:37](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=697s) every step along building this agent,

[11:39](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=699s) someone Everell was agent curious and

[11:42](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=702s) they tried to fork off of my DZero agent

[11:45](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=705s) and build their own. And at every step,

[11:47](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=707s) we sort of had a better way to do

[11:49](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=709s) something that was not previously known.

[11:51](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=711s) And we were wondering like what if

[11:53](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=713s) people today could start from the very

[11:55](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=715s) last insight and not have to ever start

[11:57](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=717s) from just a simple prompt or from

[12:00](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=720s) reinventing best principles from first

[12:03](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=723s) principles.

[12:04](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=724s) And so we actually thought what if we

[12:06](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=726s) built the Nex.js for agents. For those

[12:09](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=729s) that don't know, Nex.js is a popular web

[12:11](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=731s) framework that Verscell built that

[12:13](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=733s) invented this thing of file system uh

[12:16](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=736s) framework defined infrastructure. You

[12:18](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=738s) don't have to worry about where things

[12:19](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=739s) go. You just have to write files in the

[12:22](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=742s) right conventions and it automatically

[12:24](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=744s) declares where they should go. Your

[12:26](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=746s) pages go to the CDN. Your serverless

[12:28](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=748s) functions go there. Your caching goes in

[12:30](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=750s) the middle. And we thought, you know,

[12:32](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=752s) building agents should be this simple.

[12:34](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=754s) You should only have to create a skills

[12:35](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=755s) folder, a tools folder, a channels

[12:37](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=757s) folder, and you should be able to just

[12:39](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=759s) declare these very easily. And the

[12:40](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=760s) framework should know exactly how to

[12:42](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=762s) make an agent out of it.

[12:45](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=765s) And that's why two weeks ago we released

[12:46](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=766s) Eve. Eve is a agent framework like the

[12:49](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=769s) next.js GS for agents where it's very

[12:51](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=771s) easy from just starting with a sample

[12:53](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=773s) template to having a fully agent ready

[12:56](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=776s) and being able to add in your own custom

[12:57](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=777s) knowledge, your own custom tools and

[12:59](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=779s) even integrated into the channels that

[13:01](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=781s) you are familiar with.

[13:04](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=784s) This is roughly what we think an agent

[13:05](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=785s) actually looks like. You know, an agent

[13:07](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=787s) has a runtime and it has channels. And

[13:09](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=789s) in that runtime, you're going to have

[13:10](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=790s) durability. You're going to want to run

[13:12](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=792s) things in an isolate environment. You're

[13:14](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=794s) going to want to call into different

[13:15](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=795s) models. And you're going to want to have

[13:16](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=796s) connections. And we built this with open

[13:19](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=799s) source in mind. You know, we built Eve

[13:21](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=801s) so you can plug in your own open source

[13:22](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=802s) adapters for Postgress, OpenAI's uh

[13:25](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=805s) responses API, Docker, other connectors.

[13:28](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=808s) But we also made it incredibly easy to

[13:30](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=810s) deploy in Verscell. The only thing here

[13:32](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=812s) you see different is that everything

[13:33](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=813s) here is using a Verscell product that

[13:35](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=815s) we've been building over the years in

[13:36](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=816s) order to make it easy to build these

[13:38](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=818s) experiences. Versell workflows for

[13:40](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=820s) durability, sandbox for secure

[13:42](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=822s) execution, and Verscell connect,

[13:44](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=824s) something we just released to make it

[13:45](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=825s) easy to generate short-lived ODC tokens

[13:48](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=828s) for connections.

[13:51](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=831s) And we actually rewrote the whole D0ero

[13:53](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=833s) agent in Eve as we were building Eve and

[13:56](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=836s) from the convoluted structures behind

[13:57](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=837s) the scenes that you did not see from the

[13:59](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=839s) code. Um, this is roughly how the file

[14:01](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=841s) system looks. It's very simple. You have

[14:02](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=842s) a bunch of system instructions, a couple

[14:05](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=845s) skills, a couple tools, and it's very

[14:07](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=847s) easy to compose this into a real agent,

[14:09](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=849s) and it's very easy to iterate on. We

[14:12](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=852s) actually gave this out to a few beta

[14:13](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=853s) customers before we actually fully

[14:15](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=855s) released it two weeks ago at our London

[14:16](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=856s) event. And this one company that

[14:18](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=858s) partners closely with us, Aura. They've

[14:20](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=860s) rebuilt their agent that's sort of like

[14:22](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=862s) a mini claw to go and test people's

[14:25](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=865s) services. It goes to websites, installs

[14:27](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=867s) them, it tries to use them. And they've

[14:30](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=870s) seen incredible success on building

[14:33](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=873s) their own agent from the ground up using

[14:35](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=875s) Eve compared to using an off-the-shelf

[14:37](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=877s) cloud code. Fewer steps, better

[14:40](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=880s) successes, as well as better insights.

[14:45](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=885s) And when you deploy Eve to Verscell, you

[14:47](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=887s) get observability observability out of

[14:49](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=889s) the box. You can see here that you get

[14:50](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=890s) all the agent runs, you see all the tool

[14:52](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=892s) calls, you see each step it takes as

[14:55](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=895s) well as maybe some estimated costs and

[14:56](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=896s) some optimizations you could potentially

[14:58](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=898s) take.

[15:00](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=900s) And you can get start today at eve.dev.

[15:03](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=903s) You can just clone it and you can just

[15:04](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=904s) start a template, deploy easily,

[15:06](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=906s) self-host if you need. And the reason

[15:08](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=908s) why I bring this up is because I hope

[15:10](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=910s) that there will be more and more

[15:12](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=912s) business specific use case agents. You

[15:15](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=915s) know, before we built Ezero, we actually

[15:17](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=917s) battle tested a lot of the industry

[15:20](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=920s) well-funded startups that were doing

[15:22](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=922s) these vertical agents that were

[15:24](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=924s) dedicated to taking your Snowflake

[15:26](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=926s) instance and making it so their agent

[15:28](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=928s) could run Snowflake queries against it.

[15:31](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=931s) But we found out that what really makes

[15:33](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=933s) this agent good is it has a lot of very

[15:36](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=936s) specific uh company knowledge. You know,

[15:39](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=939s) the way that Versel is a web- based

[15:41](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=941s) company. We have a lot of customers that

[15:43](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=943s) have websites and web properties. That

[15:45](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=945s) goes a lot deeper into when you should

[15:48](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=948s) query for what and what things link to

[15:50](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=950s) what. And so a lot of these

[15:52](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=952s) off-the-shelf agents, they're great.

[15:54](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=954s) They're good to try, but I think if you

[15:56](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=956s) really want to get the most juice out of

[15:57](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=957s) a squeeze, you should really try to

[15:58](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=958s) build your own agent and add in as much

[16:00](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=960s) company specific knowledge as you can.

[16:03](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=963s) Today, you know, we've had 20 roughly

[16:06](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=966s) decently PMF agents adversel that range

[16:09](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=969s) from anything from marketing retros to

[16:13](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=973s) figure out who to reach out to to the

[16:15](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=975s) first ever red line of a contract when

[16:18](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=978s) legal sees a new negotiation all the way

[16:20](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=980s) to my data science agent helping with

[16:22](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=982s) with data queries. And that goes to show

[16:26](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=986s) that we ever have been very

[16:27](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=987s) agent-filled. You know, all of this

[16:30](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=990s) stuff is actually saving us a lot of

[16:32](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=992s) time. The data team has never been more

[16:34](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=994s) productive. They have more time to go

[16:36](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=996s) and improve the performance of

[16:38](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=998s) Snowflake, to add new data sources that

[16:40](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=1000s) were missing, to fill in the gaps that

[16:42](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=1002s) they previously did not have time to

[16:43](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=1003s) because they were so busy writing

[16:45](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=1005s) queries. And I think it's never been

[16:48](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=1008s) easier for you at your big, small,

[16:50](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=1010s) medium-sized company to sort of automate

[16:53](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=1013s) away some of the things that you do not

[16:55](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=1015s) want to do or some of the things that

[16:56](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=1016s) you're spending too much time doing. You

[16:58](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=1018s) know, I think a lot of HR, finance,

[17:00](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=1020s) sales can be somewhat automated with

[17:04](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=1024s) agents. And I think Eve is the best way

[17:06](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=1026s) to build said agents today.

[17:09](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=1029s) And these are my socials. Thank you all

[17:11](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=1031s) for coming and listening. I'm Andrew and

[17:13](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=1033s) I'll be around if you want to chat

[17:15](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=1035s) outside.

[17:31](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=1051s) >> [music]
