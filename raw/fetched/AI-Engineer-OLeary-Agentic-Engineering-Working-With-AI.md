---
title: "Agentic Engineering: Working With AI, Not Just Using It — Brendan O'Leary"
description: Brendan O'Leary 說明與 coding agent 協作要先決定委派什麼、整理 context，並在假設變成程式碼前審查研究與計畫
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/BEKc4P87XKo-agentic-engineering-working-ai-not-just-using
published: 2026-04-08
tags:
  - coding-agent
  - context-engineering
---

> [影片](https://www.youtube.com/watch?v=BEKc4P87XKo)，上架日以台灣時間計。場次：AI Engineer Europe 2026（2026-04-08 至 2026-04-10）。AI Engineer 官方閱讀頁由 defuddle 轉存，Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=agentic-engineering-working-with-ai-not-just-using-it-brendan-o-leary&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/BEKc4P87XKo/hqdefault.jpg)

## Slide chapters

26 slide and demo groups · Timestamps are approximate.

![Title slide: Agentic Engineering, Working With AI, Not Just Using It.](https://assets.ai.engineer/sites/aiecode2025/sha256/167a38fa4180b003f3c3ac3f305347e4618dfbb6bef65ab1d58089f88d20f0a5.webp)

Agentic Engineering 0:00 Brendan O’Leary asks engineers to articulate their AI workflow: what they hand off, what they keep, and how they decide between the two.

![Section divider: The Paradigm Shift, From autocomplete to teammates.](https://assets.ai.engineer/sites/aiecode2025/sha256/20f85f28b9a5ce8f21722a4c6f82d8e046eab540e78d0b1dd49d5859cda7756b.webp)

The Paradigm Shift 1:00 Brendan O’Leary frames the shift as moving from autocomplete toward working with AI as a teammate.

![Timeline from autocomplete in 2020 to copilots in 2022 and agents in 2025+, with a reported AI adoption statistic.](https://assets.ai.engineer/sites/aiecode2025/sha256/617f02332cdeb3386cf8b348ef5d9a4a828971bf0e9d222d46f3b457c0ffb037.webp)

The Paradigm Shift: From Autocomplete to Agents 1:14 The slide traces AI coding tools from completing lines in 2020 to suggesting functions in 2022 and executing tasks in 2025+. It cites Google’s DORA Report: 90% of tech workers now use AI at work.

![AI is described as an energetic, enthusiastic junior developer, alongside a quotation attributed to Armin Ronacher about working with machines.](https://assets.ai.engineer/sites/aiecode2025/sha256/2d42c4a1680bd7c05dd325c51c19f4e6fa8dd51b07e248ede29ad354e954744b.webp)

The Mental Model Shift 2:21 O’Leary frames an AI coding agent as an energetic, enthusiastic junior developer who is extremely well-read and often confidently wrong.

![Three cards describe the roles of the person, agent, and model, followed by a note that models are stateless.](https://assets.ai.engineer/sites/aiecode2025/sha256/416811e089dfd1115bac7079098970259b4f83a2ae029144aa8ce4009b121ffc.webp)

The Agent-Model Architecture 2:59 The slide divides work among your judgment, an agent in the IDE, and a cloud model. O’Leary cautions that agents lack business context and can produce code that is technically correct but contextually wrong.

![Context engineering slide says inputs determine outputs and includes a quotation attributed to Andrej Karpathy about supplying the right information for the next step.](https://assets.ai.engineer/sites/aiecode2025/sha256/f8feac2ebc0bffad8531a212bddcdc1e8ec99679eb5118768f54e9cf162a9e87.webp)

Context Engineering 4:26 Context engineering means giving the agent the information it needs for its next step. O’Leary notes that context adds cost because the chat history is sent again as input tokens.

![A slide compares illustrative costs at increasing token counts and says more context does not necessarily improve results.](https://assets.ai.engineer/sites/aiecode2025/sha256/c1e85b5c219552176c54e19ebe9129e1bc24711f5dcd783847fb42417c0176cc.webp)

Problem 1: Context is expensive 4:57 O’Leary explains that chat history is sent again as input with each request, adding cost. The slide contrasts 10K tokens at about $0.03 with 600K at $1.50+ and warns that more context can hurt results.

![A context utilization meter marks a suggested 50% threshold, alongside a warning about loading many MCP servers.](https://assets.ai.engineer/sites/aiecode2025/sha256/8466e3d9ed016dd959452d01b32f63839c032e9ed56a9cf35cf066e4a22a4b6e.webp)

Problem 2: More context makes the model dumber 5:20 O’Leary warns that enabled MCP servers add tokens and can push context past the slide’s suggested 50% threshold, where he says quality may degrade.

![A slide lists sources of bad context, including task mixing and outdated comments, and suggests starting a new session.](https://assets.ai.engineer/sites/aiecode2025/sha256/820dabea916fffbc5ac8f31bb29b1f43f6b3d89a51372f7010e9028952d3f1fd.webp)

Problem 3: Bad context poisons everything 5:59 An agent can treat stale comments, leftovers from another task or its own earlier mistakes as facts. Each response builds on those assumptions. O’Leary recommends starting a fresh session once you see the errors compounding.

![Three cards recommend one task per session, watching the context meter, and restarting when in doubt.](https://assets.ai.engineer/sites/aiecode2025/sha256/777da1a0ba3ca4b7d9834008e2bc67aca2b6bb437c851b196a2f1c163f800509.webp)

The habit that ties it together 7:12 O’Leary recommends one task per session and treats 50% context usage as a cue to wrap up or restart. If the agent goes off track, ask it to summarize progress so a new agent can pick up where you left off.

![A title slide introduces the research, plan, and implement workflow.](https://assets.ai.engineer/sites/aiecode2025/sha256/ed3f15addbe9b592a7adcd582f05ceccc6ca937a1d2f8431606897645926e53e.webp)

Research → Plan → Implement 11:18 O’Leary introduces a research, plan, implement loop to help avoid common mistakes when using AI for engineering.

![A comparison of jumping straight to code with researching, planning, and implementing.](https://assets.ai.engineer/sites/aiecode2025/sha256/e3ce790746b57b11d5a437593ba36e074ad423557adda0a75baa914b545794d7.webp)

The Classic Mistake 11:50 Brendan O’Leary warns that jumping straight to code can lead to wrong assumptions and wasted time. He recommends understanding the problem and laying out steps before implementation.

![Research activities and the contents of a research document, with Ask Mode recommended.](https://assets.ai.engineer/sites/aiecode2025/sha256/7e34081f5679b6f4164905dad7ce32d66bca8f720b2b5ba966ec329a2141f875.webp)

Phase 1: Research 13:44 Use Kilo’s Ask Mode to investigate the codebase without writing a solution. The resulting research document maps files, data flow, dependencies, and edge cases for a human to review before planning.

![Planning activities and the contents of a plan file, with Architect Mode recommended.](https://assets.ai.engineer/sites/aiecode2025/sha256/8d238074eb62e20372330e8fcd2cdac38bd9ef10526ad96df28fab8fb2246097.webp)

Phase 2: Plan 15:02 After reviewing the research, write a plan specifying scope, code changes, tests and rollback. O’Leary says that detail can enable a smaller, faster, or cheaper model to implement it.

![Implementation practices and the value of human review during research and planning.](https://assets.ai.engineer/sites/aiecode2025/sha256/e27ba2512b8736dff082ac35cbe190accfb6731189f421425e9f88066fcecfee.webp)

Phase 3: Implement 16:09 Start a fresh session to execute the plan with low context. Review each change and commit frequently; O’Leary treats local Git review as a first pass before colleagues review a pull request.

![A quotation attributed to Dex Horthy says AI amplifies the thinking a person has done or failed to do.](https://assets.ai.engineer/sites/aiecode2025/sha256/a4abb38abca65d9717342083ac5725396841858726b3e6b1c33492d183a995ce.webp)

AI Cannot Replace Thinking 17:12 Brendan O’Leary uses Dex Horthy’s observation to explain why the hard thinking should happen before implementation: AI amplifies both preparation and gaps in reasoning.

![Section title introducing modes, rules, and customization.](https://assets.ai.engineer/sites/aiecode2025/sha256/e9c58a318bed0dc6f7e6940d4781f51e8400d4174e6f72651972104e4a5bfd3e.webp)

Configuring Your Agent 17:32 O’Leary moves from the research–plan–implement workflow to configuring agents through modes, rules, and customization.

![Ask, Code and Architect modes alongside global, workspace and mode rules.](https://assets.ai.engineer/sites/aiecode2025/sha256/35dbe9f10045fc62e804b9c4b4acdb926d9be3aff09c7ee467fda85071317b54.webp)

Modes and Customization 17:43 Modes give the same model different roles: Ask for exploration, Architect for planning, and Code for implementation. Rules apply globally, to a workspace, or by mode.

![Settings for agent behavior, auto-approval and autocomplete, with a recommendation to tune defaults over time.](https://assets.ai.engineer/sites/aiecode2025/sha256/994d5fc4395f8cbccdea78e32e4eeeeeb5c4a2331506ef4b3afea1adc84f9b76.webp)

Top Settings & Configuration 18:27 Start with defaults and tune agent behavior and auto-approval as you learn. Auto-approval controls what the agent can do without intervention; background editing is experimental.

![Comparison of repository rules in AGENTS.md, task-specific skills and role-based modes.](https://assets.ai.engineer/sites/aiecode2025/sha256/eac0cdcbec4571a061386c1fb8fbcfca381653e8c645879dde435390346c4c6f.webp)

Mental Model for Agent Configuration 19:19 O’Leary separates agent configuration by when it applies. AGENTS.md supplies repository conventions and test requirements by default. Skills load on demand for tasks like code review, while modes change how the agent behaves as an architect, coder or debugger.

![Tips for context mentions, slash commands, code selection and autocomplete, plus options beyond the IDE.](https://assets.ai.engineer/sites/aiecode2025/sha256/c5a82817fa26c8d919009df1a6ca242845875932c82c28c39a2417da6b2ae6a6.webp)

Kilo Code Power User Tips 21:00 Kilo Code uses @ mentions and code selection to add context; slash commands start tasks or condense it. Autocomplete works in prompts and code, and Kilo Code extends beyond the IDE to the CLI, cloud agents and Slack.

![An overview of MCP, examples of servers and a note about their use of context.](https://assets.ai.engineer/sites/aiecode2025/sha256/ba457aebf51f23294f2a73c5cd6e875f31fb09d3cc130268efa733a7789e4656.webp)

Model Context Protocol (MCP) 22:45 MCP gives agents access to external tools, from GitHub APIs to current framework documentation. O’Leary recommends disabling unused servers because their tool descriptions consume prompt tokens on each interaction.

![Four ways to provide API context: an OpenAPI specification, Markdown, hosted documentation or an MCP server.](https://assets.ai.engineer/sites/aiecode2025/sha256/2530104ec1bf74570d19585e812878bc83906812c8c167c02cdf24407597fd2e.webp)

Working with Internal Platform APIs 24:34 Give Kilo an OpenAPI spec for standard REST APIs, Markdown for stable APIs, or hosted docs for frequently changing APIs. An MCP server suits complex, multi-step workflows.

![Slide recommends using parallel mode and Git worktrees to isolate Kilo's edits, then reviewing its work as a separate pull request.](https://assets.ai.engineer/sites/aiecode2025/sha256/f88e92a2e37484e27a56df40203ddebf6cd350ba28efd208a03b2e4336008b67.webp)

Working Alongside Kilo 25:21 Use Kilo’s CLI parallel mode to put the agent’s edits in a separate Git worktree while you work in the main directory. Then review its changes as a separate PR.

![Roadmap slide lists expanded product surfaces and priorities for feature depth, integration, and agent experience.](https://assets.ai.engineer/sites/aiecode2025/sha256/55d78181cc17c2e2a5a97910b8b6d8a9141cc75e9279c990581deb8a69d131c9.webp)

Roadmap 25:45 Kilo’s roadmap includes a re-architected JetBrains extension and a new CLI release, alongside VS Code and App Builder & Cloud Agents. Its focus is deeper features, better integration, and a consistent agent experience.

![Closing slide encourages practicing with one tool and trying a research, plan, and implement workflow; it ends with a question prompt.](https://assets.ai.engineer/sites/aiecode2025/sha256/28631cf9a92b67d0d6645fde7e2c0b2ded5ede69ea713cb7a71ecf2df995be38.webp)

Thank You 26:15 O’Leary recommends practicing with one tool to learn what models can and cannot be trusted to do, then trying Research → Plan → Implement on the next feature.

Read the talk

## Agentic Engineering: Working With AI, Not Just Using It

Effective collaboration with coding agents starts with deciding what to delegate, curating their context, and reviewing research and plans before assumptions become code.

From a talk by [Brendan O'Leary](https://ai.engineer/speakers/brendan-o-leary)

Before you start: Familiarity with Git, pull requests, and basic coding-agent use will help you apply the workflow.

At a glance

### Ideas worth remembering

- An agent may treat a wireframe’s placeholders as requirements unless the spec makes clear which details matter. That ambiguity led interns to carry Comic Sans into a working prototype.
- Correcting an agent leaves its rejected approach in the conversation. A fresh session with a human-checked summary keeps those decisions from creeping back into the code.
- A mistaken assumption in research can turn into hundreds of lines of bad code. O'Leary reviews the agent’s account of how the system works before it plans a change.
- A plan that spells out file changes, scope and test commands can leave a smaller, cheaper model enough information to implement the feature in a fresh session.

01 [0:00 ↗](https://www.youtube.com/watch?v=BEKc4P87XKo&t=0s)

### Can you explain your AI workflow?

How are you using AI in your work? An answer such as “it helps me code faster” leaves the engineering decisions unexplained. What do you hand off? What do you keep? How do you decide between them? Brendan O’Leary opens with these questions because adoption alone says little about whether a team has a useful collaboration workflow.

O’Leary estimates that 90% of engineers have used AI tools and perhaps half use them regularly. He does not identify a survey for those estimates. His practical question is whether that usage amounts to more than accepting completions throughout the day: can engineers articulate how they work with the system?

The progression he sketches changes the unit of delegation:

| Stage | What the developer hands over | What comes back |
| --- | --- | --- |
| Early 2020s: autocomplete | A partial line or function signature | A suggested continuation |
| 2022: copilots | A description of a function | A possible implementation |
| 2025 onward: agents | A task | File changes, test results, and potentially a pull request |

In this account, GitHub Copilot helped make code generation broadly useful. The later shift is from suggesting code to executing a sequence: decompose the task, identify affected files, make changes, run tests, and return work for review.

![The Paradigm Shift slide shows 2020 autocomplete, 2022 copilots, and 2025+ agents, with a highlighted AI-at-work statistic below.](https://ai.engineer/api/talk-essay-media/9c407efeabb68a8156544295a26be6de5bd9264fffdd8eb86bbbdb248d350b84)

From autocomplete to copilots to agents that execute tasks.

O’Leary invokes Flask creator Armin Ronacher’s distinction between using machines and working with them. You pick up a hammer, use it, and put it down. A coding agent occupies a different place in the workflow: it can carry work forward between your interventions. The playful comparison is another engineer who has read every Stack Overflow answer. That breadth is useful, but it does not settle who supplies judgment.

[0:00](https://www.youtube.com/watch?v=BEKc4P87XKo&t=0s) [0:11](https://www.youtube.com/watch?v=BEKc4P87XKo&t=11s)

02 [2:57 ↗](https://www.youtube.com/watch?v=BEKc4P87XKo&t=177s)

### Fast, well-read, and confidently wrong

Think of the agent as an energetic, enthusiastic, extremely well-read junior developer who can be confidently wrong. It works quickly, does not tire easily, and has no ego about rewriting something six times. It brings familiarity with many languages, frameworks, and patterns. Those strengths make it a capable contributor, but they do not give it your judgment.

**Technically correct code can still be contextually wrong.** The agent may not know the business constraint behind a requirement or why the team chose a particular architecture three months ago. Supplying those reasons is part of directing the work, not an optional supplement to the coding request.

![The Agent-Model Architecture slide has three boxes: You for direction and judgment, Agent running locally in the IDE, and Model running in the cloud. A warning below says models are stateless.](https://ai.engineer/api/talk-essay-media/8e661c60ba58f5845e65c297f34d89d0f0d572387f7e3127d162d25b6f90dff2)

You provide direction and judgment; the agent and model have separate roles.

O’Leary attributes to Ronacher a gain of more than 30% of his day through machine assistance. The talk supplies no measurement method or task breakdown; it connects that reported gain to knowing what to delegate and what to retain. The valuable habit is selective delegation followed by direction and review, rather than automatic acceptance of suggestions.

[2:57](https://www.youtube.com/watch?v=BEKc4P87XKo&t=177s) [3:09](https://www.youtube.com/watch?v=BEKc4P87XKo&t=189s)

03 [4:28 ↗](https://www.youtube.com/watch?v=BEKc4P87XKo&t=268s)

### Context can become a liability

This makes **context engineering** the first practical skill. O’Leary draws on Andrej Karpathy’s framing: fill the context window with what the agent needs for its next step. In a workflow that resends the conversation history, earlier material becomes input again on successive requests. Accumulating context therefore adds recurring token cost, not just a one-time expense when the material first enters the conversation.

O’Leary uses roughly 50% context-window occupancy as a warning point for declining quality, not a demonstrated model-independent threshold. His concern is that useful working space can disappear before you notice: enabled MCP servers, for example, can contribute tool information even when their capabilities are irrelevant to the task. The operational signal is to watch context consumption and output quality together.

Volume is only one problem. Unrelated tasks, outdated code comments, and abandoned decisions can all contaminate the working context. Suppose an agent has spent a long conversation pursuing the wrong approach. Correcting it does not remove that history. Earlier decisions remain available to influence later output, and rejected patterns can creep back into the implementation.

When repeated steering cannot get the work back on track, start a new session. The purpose is to stop carrying the failed path forward as part of every subsequent request. More context is useful only when it helps the next decision; beyond that, it can increase both cost and confusion.

[4:28](https://www.youtube.com/watch?v=BEKc4P87XKo&t=268s) [4:49](https://www.youtube.com/watch?v=BEKc4P87XKo&t=289s)

04 [7:11 ↗](https://www.youtube.com/watch?v=BEKc4P87XKo&t=431s)

### Persist, select, compress, and isolate

Context management consists of four complementary operations:

- **Persist:** Keep durable information outside the conversation in scratchpads, memory files, and [`AGENTS.md`](https://agents.md/). The information remains available without requiring the entire exploration to stay in the active window.
- **Select:** Bring in what the current step needs. Use file `@` mentions deliberately, disable unnecessary MCP servers, and curate the data the agent receives.
- **Compress:** Once a debugging investigation has established the problem and a proposed solution, summarize those findings. The implementation session needs the result of the investigation more than every turn taken along the way.
- **Isolate:** Separate unrelated tasks into different sessions or agents so their contexts do not accumulate together. O’Leary connects this benefit to the recent rise of parallel-agent workflows.

These operations preserve useful knowledge while controlling what participates in the next request.

[7:11](https://www.youtube.com/watch?v=BEKc4P87XKo&t=431s) [7:23](https://www.youtube.com/watch?v=BEKc4P87XKo&t=443s)

05 [8:48 ↗](https://www.youtube.com/watch?v=BEKc4P87XKo&t=528s)

### When a placeholder becomes a requirement

The same problem appears in ordinary engineering management. Early in his career, O’Leary managed engineers at a healthcare software company. The newly released iPad looked like a promising way to collect patient histories—the forms patients repeatedly fill out at a doctor’s office. He designed the proposed interface in Balsamiq, a wireframing tool whose deliberately rough presentation included Comic Sans and smiley-face placeholders.

He handed the wireframes to summer interns as a greenfield project. Weeks later, they returned a working prototype with Comic Sans and the placeholder graphics intact. They had implemented what the specification showed. O’Leary places responsibility on himself: he had not explained which details mattered, which were placeholders, or what problem the interface was meant to solve.

An agent handoff needs the same distinction between requirements and incidental material. O’Leary reduces the daily habit to a short procedure:

1. Keep one task in each session and watch the context meter.
2. If the work goes off track, ask the current agent to summarize it for a successor.
3. Read that summary and correct anything that does not match your understanding.
4. Start the new session with the checked summary.

The summary is itself a deliverable to review. Otherwise, restarting can simply transfer the same misunderstanding into a smaller context.

[8:48](https://www.youtube.com/watch?v=BEKc4P87XKo&t=528s) [9:06](https://www.youtube.com/watch?v=BEKc4P87XKo&t=546s)

06 [11:19 ↗](https://www.youtube.com/watch?v=BEKc4P87XKo&t=679s)

### Why research comes before code

Of the workflows collected at [Agentic Engineering for Humans](https://path.kilo.ai/), O’Leary repeatedly returns to **research–plan–implement**. It addresses a familiar mistake: asking an agent to implement a feature immediately, before either participant has established how it fits the existing system.

When he joined [Kilo Code](https://kilo.ai/), he rejected the idea of a website demonstration consisting only of a prompt followed by code streaming past. That makes an impressive visual, but generation speed can hide incorrect assumptions. The resulting rework wastes time and can leave developers convinced the tools are unhelpful.

Experience can also become stale. O’Leary uses the early Will Smith eating spaghetti videos as a reminder of how quickly AI capabilities change. Coding agents deserve fresh evaluation too—but under conditions that give them a chance to succeed. First establish a shared understanding of the problem, then lay out explicit steps, and only then generate the implementation. His paraphrase of Dex Horthy’s warning is that a small mistake in research can expand into a large amount of bad code. Review effort belongs upstream, before that expansion occurs.

[11:19](https://www.youtube.com/watch?v=BEKc4P87XKo&t=679s) [11:29](https://www.youtube.com/watch?v=BEKc4P87XKo&t=689s)

07 [13:45 ↗](https://www.youtube.com/watch?v=BEKc4P87XKo&t=825s)

### Turn understanding into an executable plan

Begin research in a mode that cannot jump ahead into editing. In the talk, Kilo’s `Ask` mode chats and can read permitted files but cannot write them. That restriction keeps the immediate objective on understanding the system. Identify current behavior, relevant files, established patterns, differences from similar features, data flow, and edge cases. Use the agent’s breadth to brainstorm cases you may have missed.

The output is a research document that you read and agree reflects the problem. This is the first review gate. A fluent explanation is not sufficient; the document needs to match your understanding of the system before it becomes the foundation for a plan.

Next, make the proposed change explicit:

1. Name the files to create or modify.
2. Describe the steps and expected effects on the system.
3. State what is in scope and what must remain unchanged.
4. Identify the tests to add or change and the commands that will verify the result.
5. Record the instructions in a plan file, often kept in a `Plans` directory.

Code snippets can help, but are optional; a plan need not prewrite the implementation. The planning slide also includes a rollback strategy, making reversal part of the preparation rather than an afterthought.

![Phase 2: Plan slide pairs outlining exact steps, including testing, and being explicit with a Plan File containing instructions, specific code changes, test commands, and a rollback strategy.](https://ai.engineer/api/talk-essay-media/eb46ce7bbccb60ac2af2e08513991a537cb69afed4d68cbebc22c2ac9b695f88)

A plan specifies changes, testing, scope, and a rollback strategy.

A sufficiently clear plan can make implementation suitable for a smaller, faster, or cheaper model. The reasoning has not disappeared: it has been concentrated in the research and planning phases, where a person can inspect it before many lines of code depend on it.

[13:45](https://www.youtube.com/watch?v=BEKc4P87XKo&t=825s) [13:57](https://www.youtube.com/watch?v=BEKc4P87XKo&t=837s)

08 [16:11 ↗](https://www.youtube.com/watch?v=BEKc4P87XKo&t=971s)

### Use Git as the first review

Start implementation in a fresh session with the reviewed plan as its execution context. This avoids dragging the whole research conversation into the coding phase. Review changes carefully and commit frequently, keeping each increment understandable.

O’Leary, who previously worked at GitLab, treats local Git review as his first pull-request review with the agent, before sending an actual PR to colleagues. A small command sequence makes that habit concrete:

bash

```bash
git status --short
git diff --stat
git diff
# After reviewing the changes, stage only the intended hunks.
git add -p
git diff --cached
```

The working-tree diff shows what changed; interactive staging selects the intended portions; the staged diff shows what the next commit will contain. Run the plan’s verification commands before committing.

**The highest-leverage human work happens during research and planning.** By implementation time, the difficult decisions should already be explicit. O’Leary returns to Horthy’s framing: AI amplifies the thinking you have done, including the consequences of not thinking something through. Faster implementation makes the quality of the earlier decisions more consequential.

[16:11](https://www.youtube.com/watch?v=BEKc4P87XKo&t=971s) [16:21](https://www.youtube.com/watch?v=BEKc4P87XKo&t=981s)

09 [17:34 ↗](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1054s)

### Configure roles, rules, and autonomy

Agent configuration can reinforce the workflow. O’Leary maps `Ask` to research, `Architect` to planning, and `Code` to implementation. Repository, workspace, or global rules then supply conventions that should hold across those roles. The agent cannot reliably follow project expectations that nobody has written down.

Decide separately how much work the agent may perform without interruption. Multiple agents may need worktrees so their changes can be merged locally before a PR. Approval settings should distinguish reading inside the workspace from reading outside it, and reading files from running tests or other tools. Start with permissions you understand and revisit them as experience reveals where intervention is useful.

Three configuration layers serve different purposes:

| Layer | Purpose | Typical contents |
| --- | --- | --- |
| Modes | Define the current role | Research, planning, implementation |
| `AGENTS.md` | Supply recurring project guidance | Conventions, build commands, test requirements |
| Skills | Supply a workflow when needed | A reusable task playbook |

Keep `AGENTS.md` focused on the minimum project knowledge an agent needs: how to build and test, which conventions to follow, and what to check before committing. Treat it as the agent’s project README rather than a store for every possible instruction.

Skills are better suited to recurring procedures such as making motion graphics with Remotion or compiling daily, weekly, or monthly changelogs. Their detailed instructions are brought in when the workflow is needed. O’Leary introduces the comparison using the name `SKILLS.md`; the [Agent Skills specification](https://agentskills.io/specification) uses the singular filename `SKILL.md`. The practical distinction is between compact standing instructions and task-specific playbooks.

[17:34](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1054s) [17:44](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1064s)

10 [20:57 ↗](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1257s)

### Make useful context easy to supply

Once the basic workflow is comfortable, interface shortcuts reduce the friction of maintaining it. O’Leary’s Kilo examples include:

- **Targeted references:** Use `@` mentions to bring in files, commits, and terminal output.
- **Session commands:** Use slash commands to start a new task or condense a growing context.
- **Selected code:** In VS Code, select a passage and use the right-click option to add it to Kilo Code, then ask questions or request a targeted edit.
- **Autocomplete:** Use completions for prompts as well as code.

These are ways to supply precise working material without manually reconstructing it in every request.

The same collaboration is expanding beyond the IDE to the CLI, mobile access, cloud agents, and Slack. O’Leary sees this as a change in availability: the agent can participate where the work is being discussed or directed, rather than only while someone is sitting in an editor.

[20:57](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1257s) [21:09](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1269s)

11 [22:47 ↗](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1367s)

### Add the tools the task actually needs

**Model Context Protocol**, or MCP, provides a way to expose additional tools to an agent. A model’s token input and output can participate in a larger loop in which tool calls inspect or affect the environment, such as running tests. The [GitHub MCP server](https://github.com/github/github-mcp-server) extends that environment with access to pull requests, comments, and issues. [Context7](https://github.com/upstash/context7) supplies current framework documentation, addressing the gap between a model’s training cutoff and later library changes.

The benefit comes with a context-management decision. O’Leary warns that exposed tool descriptions can become recurring prompt input. The amount depends on the client and its tool-loading strategy; it is not an unavoidable upfront cost for every MCP implementation. Still, unused integrations deserve scrutiny. In his example, a Postgres MCP connection adds little during frontend-only work that does not involve the database. Its tool information consumes context and can also suggest a database operation where none belongs. Disable it for that task.

Internal platform APIs do not automatically require a custom MCP server. O’Leary offers four options, chosen according to the information and workflow involved:

| Existing material or need | Integration approach |
| --- | --- |
| An API specification exists | Use the OpenAPI or Swagger specification |
| Documentation needs a readable local form | Store Markdown in the repository |
| Information changes frequently | Have the agent retrieve a reference URL |
| A workflow spans multiple steps and systems | Consider a custom MCP server |

Markdown can live in `AGENTS.md` or another referenced repository document. A live reference suits information that must be refreshed at use time. A custom server becomes useful when the agent needs coordinated actions across systems, rather than merely a description of an API.

[22:47](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1367s) [22:56](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1376s)

12 [25:22 ↗](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1522s)

### Keep the work reviewable, then get repetitions

Whatever tools supply the context, keep your changes separate from the agent’s work and review its contribution as a pull request. The closing technical slide contrasts editing conflicts with parallel work in Git worktrees. Separation makes the agent’s contribution identifiable, so you can inspect it with the same care you would give a junior engineer’s PR.

![Working Alongside Kilo slide contrasts editing conflicts with CLI parallel mode using git worktrees, shows separate human and Kilo work locations, and highlights reviewing Kilo’s work as a separate PR.](https://ai.engineer/api/talk-essay-media/42ddd4688fe686ede800fe43573bdd3c7c45f18b9d226ebfc673304c05160abd)

Isolate your work from Kilo’s and review its changes as a separate PR.

O’Leary closes the product discussion with Kilo’s expansion across working surfaces and its then-stated focus on OpenClaw and KiloClaw, aiming to make OpenClaw agents safer to use. He invites feedback on Kilo rather than presenting a security design or deployment procedure. For readers following that product direction now, the [KiloClaw documentation](https://kilo.ai/docs/kiloclaw/overview), checked August 28, 2026, marks the service as end of life, unavailable to new users, and approaching the end of support.

The final recommendation is to pick a tool and accumulate repetitions. Trust becomes calibrated through experience with what the model handles well and where it still needs your judgment. Try the research–plan–implement loop, review what happens, and adjust the next handoff. The reward O’Leary points toward is the renewed enjoyment some senior engineers report: delegating tedious work while spending more of their own attention on the harder engineering problems.

[25:22](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1522s) [25:35](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1535s)

### Resources

#### From the talk

- [Agentic Engineering for Humans](https://path.kilo.ai/) Documentation [11:19](https://www.youtube.com/watch?v=BEKc4P87XKo&t=679s)
	Practical guides to task decomposition, agent workflows, validation, and team adoption.
- [AGENTS.md](https://agents.md/) Documentation [7:23](https://www.youtube.com/watch?v=BEKc4P87XKo&t=443s)
	The project instruction-file convention for sharing commands and repository guidance with coding agents.
- [GitHub MCP Server](https://github.com/github/github-mcp-server) Repository [23:16](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1396s)
	GitHub's official MCP integration for repository, issue, and pull-request workflows.
- [Context7](https://github.com/upstash/context7) Repository [23:36](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1416s)
	Retrieves current library documentation and code examples for coding assistants.

#### Further reading

- [Advanced Context Engineering for Coding Agents](https://www.humanlayer.dev/blog/advanced-context-engineering) Article 2025-08-29
	Dex Horthy explains intentional compaction and research–plan–implement using concrete codebase examples.
- [Agent Skills specification](https://agentskills.io/specification) Documentation
	Defines SKILL.md, skill directories, metadata, and on-demand loading of workflow instructions.
- [Advanced tool use on the Claude Developer Platform](https://www.anthropic.com/engineering/advanced-tool-use) Article
	Explains tool discovery and deferred loading for keeping large tool libraries out of the initial context.
- [Google's 2025 DORA findings](https://blog.google/innovation-and-ai/technology/developers-tools/dora-report-2025/) Article 2025-09-23
	Survey findings on AI adoption, usage, and trust among nearly 5,000 technology professionals.

#### Updates since the talk

- [Using Agents](https://kilo.ai/docs/code-with-ai/agents/using-agents) Documentation
	Current Kilo documentation for built-in agents and their tool permissions.
- [KiloClaw end-of-life notice](https://kilo.ai/docs/kiloclaw/overview) Documentation
	Retained documentation for Kilo's hosted OpenClaw service, now closed to new users with support ending.

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=BEKc4P87XKo&t=0s) Let's talk a little bit about what I mean by agentic engineering, and let's maybe start with a question. If I were to ask you right now, how are you using AI in your work?

[0:11](https://www.youtube.com/watch?v=BEKc4P87XKo&t=11s) Could you actually really explain it? Not just, you know, it helps me code faster, it can write code really fast, but, like, the real workflow, what you hand off, what you keep, how you decide in between.

[0:26](https://www.youtube.com/watch?v=BEKc4P87XKo&t=26s) Most engineers can't, and that's a little wild to me because ninety percent of engineers are already using AI tools or have used them. Maybe only half of them are using them on a regular basis, but that's a number that's definitely growing all the time, and that's the current state.

[0:41](https://www.youtube.com/watch?v=BEKc4P87XKo&t=41s) So the question isn't whether your team is using AI. They are. The question is whether you're getting the most out of it, or you're just kind of auto-completing your way through the day.

[0:52](https://www.youtube.com/watch?v=BEKc4P87XKo&t=52s) That gap between using AI and being able to articulate how you work with it, that's what this talk is all about. And really, I think it represents a paradigm shift of how we think about AI.

[1:07](https://www.youtube.com/watch?v=BEKc4P87XKo&t=67s) And, you know, the history of AI and software engineering is moving, uh, very fast. It's also very surprisingly short, right? In the twenty-- early twenty twenties, we got tools that could finish the lines for you.

[1:19](https://www.youtube.com/watch?v=BEKc4P87XKo&t=79s) You'd type, you know, half of a function signature, and the model would guess the rest of it. You know, kind of like autocomplete on steroids. It's a neat trick.

[1:29](https://www.youtube.com/watch?v=BEKc4P87XKo&t=89s) And then in twenty twenty-two, models started to be able to suggest entire functions, right? You could describe what you wanted and chat with a model and maybe get a working implementation back.

[1:39](https://www.youtube.com/watch?v=BEKc4P87XKo&t=99s) And this is where GitHub Copilot first came on the scene and broke through, and millions of developers started using it. And for the first time, it was starting to seem like maybe AI wasn't a novelty, maybe it was generally useful.

[1:52](https://www.youtube.com/watch?v=BEKc4P87XKo&t=112s) But then in twenty twenty-five, something really broke. It's, you know, what we're living in now in twenty twenty-six. The, the models don't just suggest, they can execute. They can take a task and break it down and figure out which files need to be touched and make the changes and run the tests themselves and then come back with

[2:11](https://www.youtube.com/watch?v=BEKc4P87XKo&t=131s) an actual pull request. And so that's not just fancy autocomplete. It's not just a, a faster horse. It's a collaborator. It's a different way of working. And Armin, the creator of Flask for those Python folks here, put it, I think, perfectly.

[2:27](https://www.youtube.com/watch?v=BEKc4P87XKo&t=147s) We're no longer just using machines, we're now working with them. And that framing, I think, captures this real shift, right? Tools are things that you pick up and put down.

[2:38](https://www.youtube.com/watch?v=BEKc4P87XKo&t=158s) You use a hammer. You don't work with a hammer. But the AI coding agents we have today, they're kind of somewhere more in between, and they're maybe a little bit more like working with another engineer.

[2:51](https://www.youtube.com/watch?v=BEKc4P87XKo&t=171s) Now, it just happens to be an engineer who's read every Stack Overflow answer ever written.

[2:57](https://www.youtube.com/watch?v=BEKc4P87XKo&t=177s) And I think that needs a, a mental model shift, and this is the mental model I want you to carry through the rest of this video and honestly through the rest of your, you know, next couple years of your career in working with these tools.

[3:09](https://www.youtube.com/watch?v=BEKc4P87XKo&t=189s) I, I do think they're still tools, but we have to think about them differently. You kinda have to think about your AI agent as an energetic, enthusiastic, extremely well-read, often confidently wrong junior developer.

[3:25](https://www.youtube.com/watch?v=BEKc4P87XKo&t=205s) That junior developer is incredibly fast. They don't easily get tired. They don't have any ego about their code. They'll happily rewrite something six times if you ask them to.

[3:35](https://www.youtube.com/watch?v=BEKc4P87XKo&t=215s) And they have an astonishing breadth of knowledge. They've seen lots of languages. They've seen lots of frameworks. They've seen lots of patterns. But, and this is critical, what they don't have is judgment.

[3:47](https://www.youtube.com/watch?v=BEKc4P87XKo&t=227s) They don't know your business context. They don't understand the reasons why you made that very specific architectural decision three months ago. And they'll confidently write code that is technically correct and contextually wrong.

[4:01](https://www.youtube.com/watch?v=BEKc4P87XKo&t=241s) Armin also said that he's gained more than thirty percent of time in his day because the machine is doing a lot of the work. That's a real gain. But he's getting that thirty percent because he knows what he can hand off and what he has to keep for himself.

[4:15](https://www.youtube.com/watch?v=BEKc4P87XKo&t=255s) He's not just blindly accepting every suggestion, he's directing the work. And that's the difference between using AI and working with AI, and that's what agentic engineering actually means.

[4:28](https://www.youtube.com/watch?v=BEKc4P87XKo&t=268s) And so let's get tactical. If you're an engineer, how do we really get good at this? I think the number one thing to think about is context engineering. And here Karpathy says, you know, context en-engineering is a delicate art and science of, you know, filling the context window with just what needs to happen for the agent to

[4:49](https://www.youtube.com/watch?v=BEKc4P87XKo&t=289s) have the right context for the right iteration for the next step. And I think that's really critical for a couple of reasons. First, context is expensive, right? Every token you add into the context is gonna add cost because all of those things, that whole chat history is sent back in as, uh, input tokens every time that you

[5:10](https://www.youtube.com/watch?v=BEKc4P87XKo&t=310s) send it. And that, you know, can, can add up pretty quickly. And the other key is that more context doesn't always mean better results, and in fact, um, it can make the model actually dumber, right?

[5:26](https://www.youtube.com/watch?v=BEKc4P87XKo&t=326s) It's not just about the money. The quality can degrade as you get over about fifty percent full. And there's lots of things that can trap you here, and not the least of which are, you know, the facts that-- fact that MCP servers became so popular that we have a lot of these enabled all the time now.

[5:42](https://www.youtube.com/watch?v=BEKc4P87XKo&t=342s) Well, each one of those loads more and more context, uh, you know, more and more input co-- tokens in the context and, and that can be a real problem if you start to get into this dumb zone around fifty percent context.

[5:54](https://www.youtube.com/watch?v=BEKc4P87XKo&t=354s) And that also isn't the only problem because not only can more context be a problem, but bad context can be a problem and can poison everything. Right. So this ha-happens when you're maybe mi-mixing two different tasks that didn't really overlap, or you've kind of got some outdated comments either in the code or that you've made to the

[6:14](https://www.youtube.com/watch?v=BEKc4P87XKo&t=374s) agent, or even worse, what I've seen a lot of people do is they start walking down the road with an agent and then realize, [lip smacks] "Hey, we're down the wrong path.

[6:24](https://www.youtube.com/watch?v=BEKc4P87XKo&t=384s) We've made a lot of wrong decisions," and they try to steer the agent back. But the problem is, again, the agent is not doing real reasoning like you and I as a human, right?

[6:33](https://www.youtube.com/watch?v=BEKc4P87XKo&t=393s) It's taking all that context every time, and it may get lost in the middle or even see some of those negative things that you had before as still part of the context, and you see those negative patterns creeping back in if you're not careful.

[6:49](https://www.youtube.com/watch?v=BEKc4P87XKo&t=409s) That's why it's better, you know, to not let these things kind of compound, but also, you know, always start a new session once you realize things are kind of off the rails, right?

[6:59](https://www.youtube.com/watch?v=BEKc4P87XKo&t=419s) Because not only is context expensive, the more we have doesn't always mean better quality. In fact, at a certain point, there's a tipping point where it means worse quality, and bad context can corrupt the output.

[7:11](https://www.youtube.com/watch?v=BEKc4P87XKo&t=431s) So the real critical thing for engineers is to manage the context. And what does that mean? Well, one, I think it means persisting a lot of information outside of the context window so that we can bring it in, right?

[7:23](https://www.youtube.com/watch?v=BEKc4P87XKo&t=443s) So this is things like scratch pads for things we're working on, memory files, the AGENTS.md, those kinds of files that help the agents have context to what you're working on.

[7:35](https://www.youtube.com/watch?v=BEKc4P87XKo&t=455s) We also need to be very selective when we're selecting that context. So that means only pull in what's relevant for this step of the problem, right? Don't just pull in everything that might be useful.

[7:46](https://www.youtube.com/watch?v=BEKc4P87XKo&t=466s) And so that could mean, you know, things like bringing in the right @ mentions for files that we're referencing. That could mean making sure we don't have unnecessary MCP servers enabled.

[7:57](https://www.youtube.com/watch?v=BEKc4P87XKo&t=477s) Uh, and it means, you know, making sure that the agent has the right data and that we as a human have curated that data for the agent. And then as it's getting bigger and that, that window gets bigger, we want to summarize and trim and compress that context, right?

[8:12](https://www.youtube.com/watch?v=BEKc4P87XKo&t=492s) If we've gone through a whole big deep dive and debugging session with the agent and now we think we have the problem and the solution, well, that's great. It might be time to compress that context and just focus the agent back in on, okay, now we, we understand this problem, we're gonna go fix it.

[8:29](https://www.youtube.com/watch?v=BEKc4P87XKo&t=509s) Uh, and then the other most important thing is to isolate context, and I think this is why we've seen this huge rise in the past six or eight months of parallel agents, because splitting work across several agents or several sessions can help things not accumulate and really drive this kind of task separation.

[8:48](https://www.youtube.com/watch?v=BEKc4P87XKo&t=528s) And again, if you think about it, aren't these all of the same things that I would tell a brand-new engineering manager about, about managing a junior engineer? Like, the story I tell here is, uh, when I was early in my career, I spent a lot of time as an engineering manager and product manager before I went into

[9:06](https://www.youtube.com/watch?v=BEKc4P87XKo&t=546s) the dark arts of developer relations. [lip smacks] And in my first job ever as an engineering manager, I was at a healthcare software company, and there was this new thing coming out called an iPad, and that dates me a little bit.

[9:20](https://www.youtube.com/watch?v=BEKc4P87XKo&t=560s) Um, but it was, it was released in the market, and we thought this could be a great place to collect patient history, you know, that form you have to fill out every year at the doctor.

[9:28](https://www.youtube.com/watch?v=BEKc4P87XKo&t=568s) It's very critical to assessing a lot of your, you know, risk of disease, um, but having to fill out from scratch every time is, is not fun. And so I designed in this other archaic tool that some people may have heard of called Balsamiq, basically a wireframing tool, a wireframe of what this would look like.

[9:48](https://www.youtube.com/watch?v=BEKc4P87XKo&t=588s) Now, that wireframing tool used things like Comic Sans and, like, silly smiley face icons as placeholders and a lot of other stuff like that that you'd expect from just a wireframe.

[9:59](https://www.youtube.com/watch?v=BEKc4P87XKo&t=599s) And I handed that to a set of interns that we had working for us that summer, thinking this is a great greenfield project for them to take some time on.

[10:07](https://www.youtube.com/watch?v=BEKc4P87XKo&t=607s) And, you know, a few weeks later, I got back a working prototype, and the font was Comic Sans, and there were silly emoji placeholders, and that's because that's what the spec had in it.

[10:20](https://www.youtube.com/watch?v=BEKc4P87XKo&t=620s) And so, so whose fault was that? Obviously, it was not the interns' fault. It was my fault as an engineering manager for not giving the right context to those junior engineers as to what's important, what's not, and what we really need to focus on and what problem we're solving.

[10:37](https://www.youtube.com/watch?v=BEKc4P87XKo&t=637s) And so I think the habits that can tie all of that together are you don't need to think about all four of those things for every task. You just need to think about doing one task per session, keep an eye on your context meter, and if you're in doubt and it feels like things are off the rou-rails,

[10:53](https://www.youtube.com/watch?v=BEKc4P87XKo&t=653s) you're probably right, so start a new session. Ask it to summarize the session for a new agent. Turns out that AI's really great at writing prompts for AI. So if you've worked on something with an agent for a while, have that agent summarize where you're at.

[11:08](https://www.youtube.com/watch?v=BEKc4P87XKo&t=668s) You can now read it, make sure it matches with your understanding, and then start a new, uh, session with just that right context. Again, it's a little bit of art and a little bit of science.

[11:19](https://www.youtube.com/watch?v=BEKc4P87XKo&t=679s) So how do we put this into practice? Well, I think there's a lot of workflows. There's lots of things written out there that you can read. I've even compiled a lot of them at path.kilo.ai.

[11:29](https://www.youtube.com/watch?v=BEKc4P87XKo&t=689s) It's a-- where you can find, like, all of these kinds of trends and ideas and workflow patterns that have been talked about. But one I think I keep coming back to is, is maybe one of the simpler ones, and that's the research, plan, implement loop, right?

[11:45](https://www.youtube.com/watch?v=BEKc4P87XKo&t=705s) And I think this really helps us solve for a lot of, like, classic mistakes that people do when they pick up agentic engineering for the first time or pick up AI to help them try to do some engineering.

[11:57](https://www.youtube.com/watch?v=BEKc4P87XKo&t=717s) Um, and what most people do is say, "Hey, help me implement this feature. I want it to do X and Y." And, you know, these large language models are very good at outputting lots of code.

[12:08](https://www.youtube.com/watch?v=BEKc4P87XKo&t=728s) In fact, when I joined Kilo Code over a year ago, I made a pronouncement that we would never have our website be just prompt and a whole lot of code flying by.

[12:19](https://www.youtube.com/watch?v=BEKc4P87XKo&t=739s) Makes for a great demo, and you've seen lots and lots of coding agents that maybe that's how they show it off. But I think the reality is jumping straight into code like that can cause a lot of wrong assumptions.

[12:32](https://www.youtube.com/watch?v=BEKc4P87XKo&t=752s) It can waste even more time rather than saving time and just create a lot of frustration. And it really creates that kind of paradigm that we've seen where people are kind of anti-AI or think that AI is not a useful tool because they've jumped right in and gotten, you know, put garbage in and gotten garbage out.

[12:49](https://www.youtube.com/watch?v=BEKc4P87XKo&t=769s) Uh, or maybe it's been a while since they've used it, right? I mean, think of the, the Will Smith eating spaghetti when it comes to AI videos. That's come a long way in just the past two, three, four years.

[13:00](https://www.youtube.com/watch?v=BEKc4P87XKo&t=780s) You know, the same is true of the AI coding models, but you have to do what works to give them the best chance at getting a great result. And what that is, is first understanding the problem really well and making sure you and the AI agent can understand the problem really well, then laying out explicit steps for

[13:17](https://www.youtube.com/watch?v=BEKc4P87XKo&t=797s) implementing that, uh, that, those changes or fixing that problem, and only then do we jump to the implementation phase where we're writing code. And Dex Horthy has a great, uh, phrase that he says here, which is, "A bad line of research can potentially be hundreds of lines of bad code."

[13:35](https://www.youtube.com/watch?v=BEKc4P87XKo&t=815s) And so we're really gonna focus in on how do we get the research and the plan in place in order to ma- give ourselves the best chance of having great code come out.

[13:45](https://www.youtube.com/watch?v=BEKc4P87XKo&t=825s) So in that first phase, we're gonna use a tool that is only gonna be focused in on research. And so for Kilo, we call that Ask mode. And the reason we call it that is because the Ask mode can't actually do anything.

[13:57](https://www.youtube.com/watch?v=BEKc4P87XKo&t=837s) It can only chat. It can't write files. It can maybe read files if you let it, but it can't, you know, start trying to code a solution. And so instead of trying to code a solution from the beginning, we're gonna first try to understand the system.

[14:11](https://www.youtube.com/watch?v=BEKc4P87XKo&t=851s) You know, how does it actually work today? Where are the right files that are gonna be involved? What are the right paradigms that we wanna mirror, or how does this differ from something that we have already?

[14:22](https://www.youtube.com/watch?v=BEKc4P87XKo&t=862s) And, you know, just kind of learn where in the code base this is gonna go and, you know, how the data's gonna flow through the system and how it's gonna change with our change, as well as like any edge cases we can-- need to consider, right?

[14:36](https://www.youtube.com/watch?v=BEKc4P87XKo&t=876s) AI's really great at brainstorming, and so it can help you kind of brainstorm those things and make sure you've really covered all of your bases. And then once you're done that research, what's gonna come out of that is an actual output document that shows the, the details of that research that you can then read and basically agree

[14:56](https://www.youtube.com/watch?v=BEKc4P87XKo&t=896s) with and understand, hey, this, this matches my understanding of the problem. I think we're ready to move on to the plan.

[15:04](https://www.youtube.com/watch?v=BEKc4P87XKo&t=904s) And so then once we've reviewed that as a human, now we can say, okay, let's outline the next steps. What kind of, you know, files are we gonna create or na- or change?

[15:14](https://www.youtube.com/watch?v=BEKc4P87XKo&t=914s) Maybe there's some code snippets, but not always is it a good idea to have a code snippet in the plan. We are definitely gonna include like how is-- how are we gonna verify and know this change is correct?

[15:23](https://www.youtube.com/watch?v=BEKc4P87XKo&t=923s) What are the test, either changes or additions that we're gonna make to know that? And we're also gonna be really explicit at the pa- planning phase about what is in and out of scope, what is going to change, what isn't going to change.

[15:36](https://www.youtube.com/watch?v=BEKc4P87XKo&t=936s) And again, the output of that is gonna be a very clear plan file, right? You'll see a lot of repositories nowadays have a folder called Plans, right? And we wanna have that plan file be step-by-step instructions with specific changes that we're gonna make, that have test commands to verify it, that has a strategy for understanding how it's

[15:54](https://www.youtube.com/watch?v=BEKc4P87XKo&t=954s) gonna change the system. And it's gonna be very clear so that we can even use maybe a smaller, faster, or cheaper model to implement it because we've spent the time in the research and plan phase to really understand what we're gonna be doing once we get to implementing the change.

[16:11](https://www.youtube.com/watch?v=BEKc4P87XKo&t=971s) And when we come to implementing the change, we now can start over a new session and give it just the plan execution. It allows us to keep the context in that session very low.

[16:21](https://www.youtube.com/watch?v=BEKc4P87XKo&t=981s) It allows us to carefully review each change, and I think commit very frequently. Now, I used to work at a company called GitLab for many, many years, uh, so maybe I'm a little biased towards Git, but I think Git can be a huge helper here when it comes to helping you slowly iterate and understand the changes that

[16:39](https://www.youtube.com/watch?v=BEKc4P87XKo&t=999s) the agents are making. I treat Git on my local machine kind of like my own first pull request review with my agents before I maybe put up an actual pull request for my, uh, you know, for my colleagues to look at.

[16:55](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1015s) But I think, again, it's critical to understand here that human research at the planning-- or sorry, human time at the planning and research phases is really the highest, highest leverage use of your time.

[17:08](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1028s) By the time you're implementing, you wanna have all that hard thinking done. Uh, and that's really critical because again, going back to Dex Horthy, who's, who's spoken a lot on this subject, and, uh, I highly recommend you check out his You- you know, videos of him on YouTube talking about this.

[17:22](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1042s) He says very aptly that AI can't replace thinking. It can only amplify the thinking you've done or the lack of thinking you haven't done or h- you know, the fact that you haven't thought it through.

[17:34](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1054s) And so let's talk about how we configure our agents, kind of like one more step down from this, this, uh, paradigm of research, plan, implement to really make sure we do this.

[17:44](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1064s) So first, we talked about modes and customizations. We already talked about these modes, Ask, Code, Architect, these modes that are specialized and focused on the thing that we're trying to get done, right?

[17:55](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1075s) Architect is maybe for planning. Ask mode is for research. Code mode is for actually implementing. Uh, then we also wanna have, you know, a set of rules that make sense for our workspace, right?

[18:07](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1087s) For the, the repository we're in, uh, or maybe globally on our machine so that we understand, you know, that we have a certain set of rules that we always want to adhere to.

[18:18](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1098s) Uh, and agents are pretty good at loading in and understanding those rules, uh, but we have to have them written down for them to have those in their context, right?

[18:28](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1108s) And so I think a lot of the agent behavior then is-- are things that we wanna tweak as we're learning, right? How many-- Do we wanna do multiple agents at a time?

[18:37](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1117s) Do we want those agents to use worktrees so that we can then, again, merge them back in to our local, uh, repository locally before committing them to, to a pull request?

[18:50](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1130s) Uh, how much do we wanna auto-approve, right? So most agents have the ability to tune, you know, what are the things that it can do independently? What are the tools it can use independently?

[18:59](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1139s) Can it read files? Can it read files inside or outside of the workspace? Uh, can it run tests? You know, what can the agent do autonomously without your intervention versus what do you need to approve?

[19:11](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1151s) And I think this is something that you have to set up to be comfortable with in the beginning, and then also you need to be comfortable changing as you learn how to use these tools.

[19:21](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1161s) And I think a good mental model, um, for this agent configuration is maybe kind of three distinct buckets, right? We talked about m-modes, right? This is that, that role-based configuration, you know, a, a behavior of an agent that we want.

[19:35](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1175s) Uh, but there's two other really cr-- key things, and that is the AGENTS.md and then SKILLS.md that you'll hear about. Uh, and so what are those-- what's the difference between the two?

[19:45](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1185s) Well, the AGENTS.md is now quickly becoming the de facto standard for where all agents go kind of for their README, for the, like, always on rules and details about the project.

[19:57](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1197s) Uh, so I think it's critical that your project has an AGENTS.md with a minimal amount of information that an agent needs to know about, you know, what are the conventions that we're using?

[20:06](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1206s) What are the commands that we're using to get it built or tested? And, like, what are the requirements around testing, uh, or requirements that we need to be sure to check off before committing?

[20:17](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1217s) And then skills are kind of more of a specific workflow, right? So there's reusable kind of playbooks for agents. So if there's something that you're doing a lot, you're making motion graphics with Remotion often, or you're, um, you know, doing some sort of like, uh, daily or weekly or monthly change log compiling.

[20:38](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1238s) Those kinds of things are great to put in as skills that an agent can then pick up when it needs it to do those specific kinds of workflows. And so typically, those are on demand and you say, "Hey, let's use this skill for this task," versus the agents is almost always loaded into the context for the agent,

[20:57](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1257s) so it knows what's going on. And then, of course, I, I work at Kilo Code, and so I've got some power user tips there. Um, but I think some of these-- many of these apply, you know, depe-- regardless of which agent you're using.

[21:09](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1269s) But I think they're critical as you kind of get comfortable with those first kinds of paradigms, how do I now customize this and make it work for me? And one is @ mentioning for context.

[21:19](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1279s) So mentioning files or commits or, you know, things from the terminal that output. Those kinds of things and bringing them into the context quickly are really helpful. Uh, using slash commands to do things like starting a new task when we need to or condensing the context when it's getting too full.

[21:38](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1298s) Uh, those kind of quick commands can help us move a lot faster. Uh, we also can, if we're working in, in VS Code, uh, with Kilo Code, we can select, uh, a section of, of code and right click and say add to Kilo Code, and then that context is brought right in there, and I can then talk

[21:54](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1314s) or ask or, uh, questions about tho- that code or ask the agent to change a certain part about that code. Uh, and then of course, we have autocomplete built in as well, which I think is still useful, especially because we also have it not just in code, but as you're prompting.

[22:11](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1331s) And then kind of beyond the IDE, I think we're seeing, you know, also this shift this year in, you know, where else do I wanna be able to use this?

[22:20](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1340s) In the CLI, from my mobile phone, in a cloud agent, directly in Slack, right? The ability to kind of use these agents wherever you are is something that's becoming more expected, uh, of, of everyone and everyone's agents.

[22:34](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1354s) And I think that's a good thing. I think that means that we're starting to learn how we can use this, these agents, again, more like a collaborator that's everywhere that we need to be.

[22:47](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1367s) And then one other thing that I wanna talk about, um, are-- is getting other context things in. First of all, Model Context Protocol, right? Context is right in the name.

[22:56](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1376s) Um, the idea of this is, you know, fundamentally, these models originally can only, like, uh, receive input tokens and create output tokens, right? Uh, and slowly but surely, we've been enabling them to use tools where they can, you know, make tool calls out, uh, and affect things in the environment, like running tests.

[23:16](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1396s) Uh, the MCP, the concept of MCP basically expands this to say, "Hey, I wanna give the agent other tools," right? For instance, the GitHub MCP gives the agent a lot of tools to interact with the GitHub API, look up pull requests, um, look up comments, look up issues, and understand a lot more about your, your GitHub environment,

[23:36](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1416s) right? Um, or Context7 helps it look for up-to-date framework documentation because, of course, as you know, the LLMs kind of have a cutoff date where their knowledge cuts off, and then anything that's improved since then, they don't know about.

[23:51](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1431s) Um, so these MCP servers can be very helpful, and there's, there's thousands of them out there. Uh, but the concern is that every one of them is going to add at least some information, right?

[24:01](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1441s) Details about those tools that it has to the system prompt that gets sent every time, uh, you're having an interaction with an agent. And so you wanna make sure if you're not actually using that to disable it, right?

[24:13](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1453s) Let's say I have a Postgres MCP that connects to my database, and I'm doing a whole bunch of frontend work that doesn't involve the database at all. Well, that Postgres MCP is just gonna be wasted tokens and maybe even worse, tokens that help, you know, kinda confuse the agent and, and not understand that it's not supposed to

[24:29](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1469s) touch the database right now. Uh, so we wanna be really careful to not, like, overuse MCPs. And then another thing we hear from, um, enterprises a lot is how do we work with internal platform APIs?

[24:43](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1483s) Uh, and I think that, you know, there's kind of four different ways of doing that. One, if there's already an OpenAI, OpenAPI spec for it or Swagger spec, use that.

[24:53](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1493s) If there's not, then convert it to Markdown so that you can save that Markdown, you know, in the AGENTS.md or somewhere else in the repository to reference it. Uh, and if it's something that changes a little bit more frequently, maybe you do need to have like a reference URL that you can pull in, uh, and have the

[25:09](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1509s) agent go pull every time to see the latest and greatest. Uh, and then we've seen some customers who, you know, have complex multi-step, multi-system workflows where building their own MCP server might be the right choice.

[25:22](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1522s) But, you know, one way or another, I think the, the key is to when working alongside Kilo or any of these agents, you know, isolate your work from the agent's work and then review that agent's work as a pull request, right?

[25:35](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1535s) That helps you understand, you know, how can I, um, best review the code just like I would review a junior engineer's code?

[25:48](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1548s) And so that's really the presentation that I have on Kilo. We've got some exciting new features coming up. We've got, you know, expanded across all these surfaces. Uh, we also have a big focus on OpenClaw and KiloClaw and making a very safe way to use, um, OpenClaw agents.

[26:06](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1566s) Uh, and so if you haven't taken a look at Kilo, I've just-- little plug at the end here, visit kilo.ai, uh, and we'd love to get your feedback on what we're building.

[26:16](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1576s) And, you know, just kinda to give you, you know, where we go from here, again, I think you've kinda gotta pick a tool and get lots of reps, right?

[26:24](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1584s) We said earlier on that, you know, it's part art and part science, and I think that just means you need a lot of reps, right? To kinda get the feel for what can I trust the models to do and what can't I trust the models to do.

[26:36](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1596s) Uh, and then try this research plan implement feedback loop, see how that works for you. Um, and I think maybe you'll end up like some of these other senior engineers who have said, "Hey, look, I'm having more fun programming now than I've had in, in years and years," uh, as we, you know, farm out some of this

[26:54](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1614s) tedious work to AI agents and let our brains work on the harder engineering problems.

[27:01](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1621s) Thanks.
