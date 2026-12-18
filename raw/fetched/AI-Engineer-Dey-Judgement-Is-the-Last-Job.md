---
title: "Judgement Is the Last Job — Ishaan Dey, Google DeepMind"
description: 從 Antigravity 開發經驗談模型變強時何時拿掉限制、外掛如何變核心功能，以及管理多 agent 的介面
created: 2026-12-18
updated: 2026-12-18
source: https://ai.engineer/talks/JNcLmpm7Gds-judgement-is-last-job
published: 2026-12-05
tags:
  - coding-agent
  - ai-agent
---

> [影片](https://www.youtube.com/watch?v=JNcLmpm7Gds)，上架日以台灣時間計。AI Engineer 官方閱讀頁由 defuddle 轉存，導言與 Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-1b90baf3fa8efeae1cb5&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Ishaan Dey draws on the development of Google Antigravity to explain when stronger models justify removing constraints, how a plugin became a core feature, and why a better interface for managing more agents might show less information.

![](https://i.ytimg.com/vi/JNcLmpm7Gds/hqdefault.jpg)

## Slide chapters

34 slide and demo groups · Timestamps are approximate.

![Title slide on a blue background with a portrait and attribution to Ishaan Dey, Antigravity, Google DeepMind.](https://assets.ai.engineer/sites/aiecode2025/sha256/65d01b8d1ed00664bcdf9fbece1a4108091b91649ab292761d863912e5d4a446.webp)

Judgement is the Last Job 0:18 As agents take on more of the work of building software, where do developers still need to exercise judgement? Ishaan Dey draws on his team’s experience shipping Antigravity at Google DeepMind.

![A single question in white text on black asks what remains for software engineering. The presenter appears in a smaller panel on the left.](https://assets.ai.engineer/sites/aiecode2025/sha256/c3be85765690347744de9ab90f09ca937b4f7a99f3a7ad5b9aee431d61c286b2.webp)

What’s left for software engineering? 0:48 Ishaan Dey says a sentence can become an operating system and a spoken request can produce a AAA game. With new ways to build software emerging at least once a year, what work still falls to the engineer?

![A rising chart of leverage over time shows Autocomplete in 2023/24, IDE + Chat in 2024/25, and Agent Manager in 2025/26, followed by a dashed box containing a question mark.](https://assets.ai.engineer/sites/aiecode2025/sha256/0da6ae718222b0c8411d5bebcbc5c9f0c289eea1a35d546754d1f09153b00b9a.webp)

Software development tools and increasing leverage 1:10 The code editor lasted decades. Dey now sees a new way of working emerge at least once a year. Each step up the chart gives developers more leverage, from autocomplete to chat in the IDE to managing agents. What comes next is still open.

![An arrow connects Ideate, labeled Direction, to a blue-outlined Build box labeled Iterate here.](https://assets.ai.engineer/sites/aiecode2025/sha256/36f8d2398e2d174188a54709290e8e5414d54b1c445ea4aaf584644578f4b393.webp)

How iteration shifts from planning an idea to building the product 1:35 When building was slow and expensive, teams refined ideas up front. The blue “Iterate here” label moves from Ideate to Build as faster builds let teams try the product, get feedback and decide what to change.

![Gray text reads “You can build anything” above the white question “What should you?”](https://assets.ai.engineer/sites/aiecode2025/sha256/5d26a0f168c9f050787d695f1d0cf599719d8ad6cee979428c7dd05704c25e50.webp)

What Should You Build? 2:07 Dey puts “You can build anything” in gray and “What should you?” in white. Trying a prototype can reveal details you missed, but it’s also easy to accept what gets built without asking whether it’s worth making.

![The word Judgement appears centrally among four excerpts discussing taste, qualitative decisions, experience and AI.](https://assets.ai.engineer/sites/aiecode2025/sha256/e44b5b5764809f1dcd5ca1a6c84047c30a3d9af04e68a591e0b8b5d36b1df974.webp)

Judgement and Taste 2:21 Dey asks how you decide what’s worth building. Mitchell Hashimoto describes taste as choosing well when there’s no objective metric. Karri Saarinen says you learn it through experience under constraints. Nan Yu questions whether your taste beats AI’s.

![Three circular arrows around the DeepMind logo connect frontier model research, product experimentation and daily internal testing by over 100,000 Google employees.](https://assets.ai.engineer/sites/aiecode2025/sha256/66859c7de0d14a684d030e56e65b0feecb64631c420939c56a22eeb2f174677a.webp)

DeepMind Research and Product Feedback Loop 2:40 DeepMind’s product team builds interfaces around frontier models. Over 100,000 Google employees test products internally each day. Dey points to how they use Antigravity as an example of the feedback that shapes what the team builds next.

![Gray text asks “What's possible now?” above the emphasized white question “What's almost possible?”](https://assets.ai.engineer/sites/aiecode2025/sha256/4777969c11e2dd21307381702870db17a2060b0df6c52f9bac157945c4443a3e.webp)

What’s Almost Possible? 3:51 Dey fades the first question to gray and highlights what’s just out of reach. As models got better at coordinating with each other, his team at DeepMind could put them to work together on more ambitious tasks.

![Large white text on black reads “Being ambitious ≠ adding more.”](https://assets.ai.engineer/sites/aiecode2025/sha256/87ba659a478be308753efa35e7418ba07488e96206a4b46f627e35f374c19c91.webp)

Being ambitious ≠ adding more 5:08 As models improve, you can put more agents to work together. Dey suggests another way to be ambitious: revisit old design decisions, like having users direct a coding assistant one small edit at a time.

![Two blue message bubbles alternate with two gray response bubbles on a black background. The bubbles contain no text.](https://assets.ai.engineer/sites/aiecode2025/sha256/7a6a5c96a0fe3173b022fa3faab908d4aa7337104b585ef989cc0bb38e72a837.webp)

Turn-based interaction with an AI agent 5:17 The alternating blue and gray bubbles show how Dey used to work with AI. He’d ask for a small change, such as editing a few files, and the model would finish it before taking the next instruction. A queue let him feed the model context one step at a time.

![Message bubbles are interspersed with four labeled events: CI failed, Review comment, Schedule 9:00 and Teammate pinged.](https://assets.ai.engineer/sites/aiecode2025/sha256/8bcb1fd3966fe74586120ad8c927a01d49edf70357804d994bbd8b949fefcedf.webp)

External events in an agent conversation 6:02 A CI failure, a review comment, a scheduled event and a teammate’s ping all arrive between messages. Dey suggests giving a long-running agent the user’s intent up front so it can decide what to do as events arrive.

![A blue outline surrounds a compact conversation. Below it, an “Asking you” indicator appears above a “Message the agent” field with a blue send button.](https://assets.ai.engineer/sites/aiecode2025/sha256/dd4f154c29e3fb718aa393ad94f17a012e44c3575ba64f3bdb7f9c7736dd5c6f.webp)

The agent asks for user input 6:09 The agent flags the conversation with “Asking you” and gives you a place to reply. Dey proposes passing your intent to the agent immediately so it can decide whether to delegate to other agents or finish its current task first.

![A dark design window contains one interface mockup with a blue button.](https://assets.ai.engineer/sites/aiecode2025/sha256/a60ee4a593630b06c0148aad0dfec97ea03cc4ad00ac03d668afdf4da8790c3c.webp)

Now — Single Design 7:17 A single interface mockup with a blue button sits in a familiar design window. Dey used to build each frame by hand. Now, agents might generate hundreds of options for him to review before he picks a direction to explore.

![A grid of different interface layouts fills the design window, with several elements highlighted in blue.](https://assets.ai.engineer/sites/aiecode2025/sha256/25469d50da4706d038886e90dadeaaa902b0b8f4ad62f55be740379a3bab82f7.webp)

Now — Multiple Design Variations 7:33 Blue highlights show how an element changes size and position across a grid of layouts. Dey used to build interfaces by hand. Now agents could generate hundreds of variations for him to compare before he picks one to develop.

![A feedback inbox lists issues beside a proposed fix for lost chat drafts, with test results, a video preview and approval controls.](https://assets.ai.engineer/sites/aiecode2025/sha256/43a42e95e18d49e9560c5c014dddb7b5545c47d4fa0307e755824acecfd42c12.webp)

Personal software 8:13 Dey imagines a personal inbox where agents pair user feedback with proposed fixes. One agent saves drafts per conversation so they survive a chat switch. Dey can check the test result and watch a demo before approving or skipping the fix.

![A shared sidebar redesign displays layout options, collaborator cursors and a comments panel with open and resolved feedback.](https://assets.ai.engineer/sites/aiecode2025/sha256/f01e7fe92ec43792402d9f3c5876a2ec900e178c901178c62b3613084418743e.webp)

Team tools 8:21 Dey imagines designers building their own tool to review demos together. Numbered pins tie feedback to a sidebar redesign. Ishaan tags the agent about how the sidebar collapses on small screens, and the agent reports a fix in v3.

![Eight labeled screenshots show Swarm, getting started, a progress timeline, a board, an overview, a graph, members and light and dark themes.](https://assets.ai.engineer/sites/aiecode2025/sha256/cc2a910383b7184ced4113a20fa413a92f991795caca4c859b92a43fa690a3d8.webp)

Antigravity Swarm 9:00 Swarm started as a plugin. Dey says Google learned from internal use and improved Antigravity itself. Here, a coordinator splits a dark mode rollout across agents that work in parallel and report back to one board.

![On a black background, “Create the right foundations” appears in gray above “Enable user ambition” in white.](https://assets.ai.engineer/sites/aiecode2025/sha256/555d73fa2a1edd226d6ac11d6f123315bf42a7ae9ceeec6de61719ec752a1f24.webp)

Enable user ambition 9:06 The slide dims the foundations and highlights what users can build on them. Google’s agent swarm started as a plugin. Dey says the team learned from its internal use and fed those lessons back into the core product.

![A five-tier pyramid rises from writing code through testing, debugging and code review to an unlabeled apex.](https://assets.ai.engineer/sites/aiecode2025/sha256/bc981bb4a7d029ac2608c1098f655729dae55d3fb093e529b6c87befa70f05e0.webp)

Software engineering task pyramid 9:20 Writing code forms the base of the pyramid, followed by testing, debugging and code review. Dey leaves the top blank and asks what humans still contribute as agents take on more of that work. He argues that human judgment becomes more important.

![Numerous dark interface cards with blue charts, switches, sliders and image placeholders overlap across the slide, covering most of the central text.](https://assets.ai.engineer/sites/aiecode2025/sha256/64fcc059aaabf0e1472b5c4521a7537203dd156929ae8858c76e1d8a0290dfe1.webp)

Overlapping dashboard visualizations 9:58 Dey imagines asking an agent to “make this slide better” and getting so many charts and dashboards that they bury the original text. Human judgment still matters because someone has to decide which problems are worth solving.

![The question “Problem Solved?” appears in large white text centered on a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/b4668febc4131cb5d5a26c858314bbe2fad1d76cc9c6d253b112222ca204bcff.webp)

Problem Solved? 10:02 Dey leaves just two words on the slide. Ask an agent to improve it and it might add dashboards or even rewrite the deck in Rust. Deciding which problems are worth solving still takes human judgment.

![A dense, dark interface mockup contains multiple columns, stacked panels, navigation items and blue controls.](https://assets.ai.engineer/sites/aiecode2025/sha256/15ca88818e5ec66e0d39d3a4f7388dcebddfef996279f447f22393a96f05f077.webp)

Ship everything 10:19 Asked to improve Antigravity’s Agent Manager, an agent might show every step in detail and give users a control for everything. Dey’s crowded four-column mockup illustrates the judgment call that remains. Which details actually help users?

![Large white text centered on a black background asks, “What does better even mean?”](https://assets.ai.engineer/sites/aiecode2025/sha256/dd1543ad2f83edeb3fb9e71203d7bce8bdd4d0e19609e627fc49e2e27ffd49eb.webp)

What does better even mean? 10:33 An agent might improve Antigravity’s Agent Manager by adding controls for every step. Users might find it easier to multitask if they saw only what the agent was doing now. Dey argues that teams need to define “better” at each iteration.

![A blue outline surrounds a detailed main panel containing stacked information cards and a blue control beside a navigation sidebar.](https://assets.ai.engineer/sites/aiecode2025/sha256/1faa4c927c896ea422b51c21e30900c52caa16e5f7bae4c29f2925070454c20e.webp)

Human decisions 10:51 The blue outline highlights a crowded activity panel in Agent Manager. Dey suggests showing just what the agent is doing now. That could spare users a wall of text and tool calls when they’re juggling several tasks.

![The blue-outlined main panel now contains a compact status indicator above a single larger information card.](https://assets.ai.engineer/sites/aiecode2025/sha256/292286e5d42223c5df0fd66353eeafa60b4bf10daa05e0d88955ea7d93fe6134.webp)

Human decisions 10:55 Dey proposes a simpler Agent Manager. A compact status line tells users what the agent is doing now, sparing them a wall of text and tool calls. That could make it easier to follow the agent while working on something else.

![A simplified interface has a narrow navigation sidebar with blue indicators and a spacious conversation area with a bottom input field.](https://assets.ai.engineer/sites/aiecode2025/sha256/87dda2e724a7351aba7b445b5a0576c4b7a2c2f620490596a6cf4501aa439da4.webp)

Human decisions 11:06 A narrow sidebar leaves most of the window for the conversation. Dey suggests summarizing what the agent is doing now so users can follow its progress without sifting through a wall of text and tool calls.

![The simplified conversation interface includes an action panel with a bright blue button and a larger input area with a circular blue control.](https://assets.ai.engineer/sites/aiecode2025/sha256/a3c920143681f36f32afb977451c98d857a53a0029c79a96e76762202f3fdd69.webp)

Human decisions 11:18 A compact action panel appears beneath the agent’s response, with one button highlighted in blue. Dey’s aim is to make the next decision easy to spot while users juggle multiple conversations.

![Antigravity groups 12 feedback items into four themes and offers two drafted fixes for review.](https://assets.ai.engineer/sites/aiecode2025/sha256/27ba4b232bd2a298257d2e07a1843de0c13ff632653d8aeb37e3a15eb2163124.webp)

Weekly feedback triage in Antigravity 11:32 In the demo, Antigravity groups 12 feedback items into four themes and drafts fixes for lost chat drafts and sidebar groups that jump on refresh. It asks whether to open both fixes for human review.

![Large white text centered on a black background reads “Try many things!”](https://assets.ai.engineer/sites/aiecode2025/sha256/376bd5822ced587aef165bfe3619e0b167f3074f1f352f210f45df6970fd3025.webp)

Try many things! 11:35 When a first version can take an instant to make, Dey argues for trying several directions before committing to one. The part worth slowing down for is deciding which one to pursue.

![The slide asks “What are we trying to achieve?” and “How does it feel?” beneath a statement distinguishing creation from completion.](https://assets.ai.engineer/sites/aiecode2025/sha256/3e949e654c66f7850a4e69b4850e9744fe6e4af31b1bb48e3c9e23ba2d1586cb.webp)

Just creating something ≠ you're finished 11:52 Dey offers two tests for a first version: does it accomplish what you set out to do, and how does it feel to use? Try alternatives quickly, then pick the direction that holds up and go deep on it.

![Three paired lessons connect challenging assumptions with rebuilding foundations, creating the right foundations with enabling user ambition, and making time to think with exercising human judgement.](https://assets.ai.engineer/sites/aiecode2025/sha256/ea4acb23b30a05ad3ecbae60dfec5f2dcab28d7930e1cb504ffabb731b155161.webp)

Rebuild foundations, enable ambition and use human judgement 12:21 Scaling up can mean rebuilding your foundations rather than adding more, so users can do things you never anticipated. As shipping gets faster, engineers need time to decide which experiments are worth pursuing in depth.

![Circular arrows connect frontier model research, product experimentation and daily testing by over 100,000 Google employees around the DeepMind logo.](https://assets.ai.engineer/sites/aiecode2025/sha256/08da433af1659aec4ce5300779d926d3dd78018ef031be29e41862bbd271170b.webp)

Google DeepMind’s Research and Product Feedback Loop 13:02 DeepMind turns frontier models into product experiments that over 100,000 Google employees test daily. The arrows close the loop by feeding that internal experience back into research.

![The Antigravity logo is surrounded by labels for knowledge work, MCP Apps, Auto Mode, Orchestrator, Remote Agents, Gemini 4 Carbon and Hydrogen, Voice Mode, Browser Use, /swarm, SSH and Plugin Marketplace.](https://assets.ai.engineer/sites/aiecode2025/sha256/a13e45fab5351c942f72a0a48e94901caead95d985eef0b62b4ef7af242f673d.webp)

Antigravity Features and Models 13:09 Dey highlights Antigravity announcements from the previous two weeks. Alongside Gemini 4 Carbon and Hydrogen, the team announced new ways to direct agents, from Voice Mode to /swarm, and an expansion into knowledge work.

![A five-tier pyramid has four dark, unlabelled lower tiers and a bright blue apex labelled Human judgement.](https://assets.ai.engineer/sites/aiecode2025/sha256/1d72612d1c4fb9bc2910881868b55741bc7fcb02b8f3614b2481058b1889e354.webp)

Human Judgement at the Top of the Pyramid 13:34 Only the pyramid’s blue tip carries a label: human judgement. As agents take on more of the work, Dey argues that engineers still have to decide which problems matter and what people actually want built.

At a glance

### Ideas worth remembering

- Revisit product decisions that compensate for model limitations. A queue that once helped a model handle small edits can withhold information a stronger agent could use to coordinate work.
- Separate delivery from execution. An agent that receives a follow-up immediately can still choose to finish its current task first, or it can delegate the new work.
- Extensions let users test ideas the product team hasn't anticipated. Antigravity's agent swarms began as a plugin before informing the core product.
- For someone following several agents, a summary of what each agent is doing may be more useful than extra controls and detailed tool calls.
- Use cheap prototypes to explore more directions. Reserve time to try them, decide which one serves the user and develop it further.

01 [0:12 ↗](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=12s)

### What changes when the first prototype is cheap?

![Three circular arrows around the DeepMind logo connect frontier model research, product experimentation and daily internal testing by over 100,000 Google employees.](https://ai.engineer/api/talk-essay-media/66859c7de0d14a684d030e56e65b0feecb64631c420939c56a22eeb2f174677a)

DeepMind’s product team builds interfaces around frontier models. Over 100,000 Google employees test products internally each day. Dey points to how they use Antigravity as an example of the feedback that shapes what the team builds next.

When building software was expensive, it made sense to spend a lot of time deciding what to build before committing engineers to it. Now you can have a working version of an idea early enough to use it while you're still figuring out whether the idea is any good.

That's a useful change for anyone designing a product. You can try the interaction, feel where it's awkward, get feedback and discover details you wouldn't have thought to specify. There's a catch. The first version can look sufficiently finished that you accept decisions you never consciously made.

[Ishaan Dey](https://www.ishaand.com/) works on [Google Antigravity](https://antigravity.google/), an interface for developers and knowledge workers to get work done with agents. His question is what happens to human judgment as agents take over more of the construction. People can reasonably disagree about what constitutes good taste. The harder habit to preserve is taking the time to decide what would be good for the particular person doing the work.

At Google DeepMind, the Antigravity team gets to explore that question from both ends. Proximity to model research lets the team try interfaces for capabilities that users will get later. It can also ship experiments to more than 100,000 people inside Google. What those people find to do with the product gives the team ideas for the next version.

[1:01](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=61s) [1:15](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=75s)

02 [3:21 ↗](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=201s)

### Let agents take on more of the coordination

A product team usually starts by understanding a problem well enough to set a target. With agents, the target can move while you're building. A useful design question at DeepMind is what the models can do today and what lies just beyond their reach.

Earlier in the year, the models got better at communicating with one another and coordinating work. The team built systems that let multiple agents tackle projects as ambitious as creating an operating system. Getting them to work together still required the product to prescribe quite a lot about how they did it.

As that ability improved, Antigravity could relax some of those constraints and let more agents work together. The result was its version of **agent swarms**, which Dey says had already proved useful inside Google and was available to Antigravity users by the time of the talk. The interesting design decision here is how much coordination the product still needs to impose once the agents can do more of it themselves.

[3:21](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=201s) [3:52](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=232s)

03 [5:06 ↗](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=306s)

### Should the next instruction wait in a queue?

Consider a much smaller product decision. You ask a coding agent to edit a few files. While it's working, you think of the next change. When should the model find out about it?

In a turn-based editor, a queue was a sensible answer. You could enter several instructions, and the product would deliver them one at a time as the model worked through them. For a model that struggled to handle the whole request at once, progressively supplying a limited amount of context made the work manageable.

Now an agent might run for a long time. Other tasks can proceed asynchronously, and external events can trigger new work. Holding your instruction in a queue also withholds information that a more capable agent could use to decide how to organize that work.

Dey proposes separating **when the agent hears the request** from **when it acts on it**. Give it the new instruction immediately. It might delegate to worker agents. It might equally well decide to finish the current task first. In that second case, the execution order looks just like the old queue, but the agent had enough information to choose it.

This is a proposal for rethinking the queue, and its merits depend on how well the model can make that choice. Keep designing around yesterday's limitations and the product can become obsolete. Count on abilities too far in the future and the design may be impractical. Rapid prototyping helps find the interval where it's worth rebuilding an old assumption.

### Who decides when the second request runs?


**A follow-up arrives** Turn-based queue — The agent is still editing files.

**The interface holds the request** Turn-based queue — The model continues with the limited context of the current turn.

**The model gets the next instruction** Turn-based queue — Work proceeds one request at a time.

**The same follow-up arrives** Proposed immediate delivery — The agent is still editing files.

**The agent knows both requests** Proposed immediate delivery — It can decide how to handle the new work.

**Delegate to workers** Proposed immediate delivery — Other agents can take on the new work.

**Finish the edit first** Proposed immediate delivery — The agent defers execution even though it already knows the request.

Follow the same follow-up instruction while a file edit is underway. The queue delays delivery. Immediate delivery gives the agent two possible ways to schedule the work, including the same order the queue would have imposed.

Read the diagram as text
- **A follow-up arrives.** Turn-based queue — The agent is still editing files.
- **The interface holds the request.** Turn-based queue — The model continues with the limited context of the current turn.
- **The model gets the next instruction.** Turn-based queue — Work proceeds one request at a time.
- **The same follow-up arrives.** Proposed immediate delivery — The agent is still editing files.
- **The agent knows both requests.** Proposed immediate delivery — It can decide how to handle the new work.
- **Delegate to workers.** Proposed immediate delivery — Other agents can take on the new work.
- **Finish the edit first.** Proposed immediate delivery — The agent defers execution even though it already knows the request.
- A follow-up arrives → The interface holds the request: Enqueue instruction.
- The interface holds the request → The model gets the next instruction: Deliver after the current turn.
- The same follow-up arrives → The agent knows both requests: Deliver immediately.
- The agent knows both requests → Delegate to workers: May assign the work.
- The agent knows both requests → Finish the edit first: May choose to wait.

[5:06](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=306s) [5:37](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=337s)

04 [7:03 ↗](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=423s)

### The swarm started as a plugin

![Eight labeled screenshots show Swarm, getting started, a progress timeline, a board, an overview, a graph, members and light and dark themes.](https://ai.engineer/api/talk-essay-media/cc2a910383b7184ced4113a20fa413a92f991795caca4c859b92a43fa690a3d8)

Swarm started as a plugin. Dey says Google learned from internal use and improved Antigravity itself. Here, a coordinator splits a dark mode rollout across agents that work in parallel and report back to one board.

A design tool can look much the same even as the work inside it changes completely. Dey used to create frames and assemble interfaces by hand. Now agents can produce hundreds of visualizations for him to look through before he picks a direction to explore in depth.

That reversal suggests a different way to design software for other people. The product team doesn't have to anticipate every useful workflow. It can give people enough freedom to build tools that fit the way they already work.

What would a dashboard look like if it only had to satisfy one person? In Dey's example, agents scan multiple feedback channels and information about bug fixes, then bring the results together in the arrangement he prefers. The fact that nobody else would choose quite that view is a perfectly good reason to let him make it himself.

The audience for an extension can grow quite a bit without ever including everyone who uses Antigravity.

- **A design team** can build a shared tool for collaborating visually on demos. Its members get to decide how they want to work together.
- **A specialist group** can develop plugins for its own field, as Google's science team has done.

Occasionally, an extension turns out to be useful enough to change the product itself. The agent swarm described earlier began as a plugin built through Antigravity's own extension system. Its use inside Google gave the team a working example to learn from as it developed swarms in the core product. That's a particularly valuable kind of feedback. Users can show the product team a capability they want by building it.

[7:03](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=423s) [7:32](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=452s)

05 [9:15 ↗](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=555s)

### The trouble with asking an agent to make something better

![The question “Problem Solved?” appears in large white text centered on a black background.](https://ai.engineer/api/talk-essay-media/b4668febc4131cb5d5a26c858314bbe2fad1d76cc9c6d253b112222ca204bcff)

Dey leaves just two words on the slide. Ask an agent to improve it and it might add dashboards or even rewrite the deck in Rust. Deciding which problems are worth solving still takes human judgment.

Software factories promise to let agents build more, verify their work more reliably and ship faster. Suppose all of that works. What should you ask the factory to produce?

Ask an agent to improve a presentation slide and you might get more visualizations, dashboards and colors. In Dey's telling, it might even rewrite the entire slideshow in Rust. The joke works because it's easy to imagine a great deal of competent engineering going into a problem nobody needed solved.

Take Antigravity's **Agent Manager** as it looked at launch, roughly a year before the talk. What could a user already see about an agent's work, and where would more detail help? One plausible redesign would expose every step in finer detail and give the user controls for everything the agent was doing.

That's a reasonable direction if the person sitting in front of the interface wants to inspect a particular run closely. It's also the sort of proposal a team could accept almost by default. The hard part of iterating quickly is deciding at each step whether that was the right thing to improve.

[9:15](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=555s) [9:22](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=562s)

06 [10:55 ↗](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=655s)

### What does someone managing several agents need to see?

Start with a different question. If you glance back at an agent while doing something else, can you tell what it's working on right now? A long stream of text and tool calls may contain the answer, but you have to reconstruct it every time you switch tasks.

The first simplification is to show the meaning of the agent's latest activity. The next is to simplify the surrounding interface so it's easier to divide your attention across tasks. Dey describes these iterations as bringing the design closer to the version of Antigravity in use at the time of the talk.

The tradeoff becomes clear once you pick the user's task. A detailed history helps someone investigate individual actions. A concise account of the current activity asks much less of someone trying to keep up with several things at once. Making multitasking easier was the design goal here. That goal gives the team a reason to leave information out of the main view even when it's cheap to put it in.

[10:55](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=655s) [11:22](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=682s)

07 [11:50 ↗](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=710s)

### Spend some of the time you save on choosing a direction

The upside of making a first version almost instantly is that you can try several genuinely different directions. Dey's advice is to pause long enough to use each one. What were you trying to achieve? How does it feel? Once you find a direction worth pursuing, go deep on it.

At Google, Dey credits the freedom to build specialized tools with contributions to YouTube, better video decoders and memory optimizations. The Antigravity team was moving quickly too, with a string of feature announcements in the two weeks preceding the talk. He sees plenty to celebrate in that pace.

The Agent Manager example gives a practical meaning to protecting human judgment. An agent could help build either interface. Someone still had to notice that asking people to read more about every action might make it harder for them to manage more agents. That's a decision worth making time for, however fast the implementation gets.

[11:22](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=682s) [11:50](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=710s)

### Resources

#### From the talk

- [Google Antigravity IDE](https://antigravity.google/product/antigravity-ide/) Reference [10:00](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=600s)
	Explore the development environment that includes Agent Manager and see how it presents agent work alongside the codebase.

#### Further reading

- [Gemini 4 Carbon and /swarm](https://antigravity.google/blog/gemini-4-carbon-in-google-antigravity/) Article 2026-11-10
	Google's announcement of the swarm capability Dey traces back to an internal plugin.
- [Expanding the Google Antigravity plugin ecosystem](https://antigravity.google/blog/plugin-ecosystem-momentum/) Article 2026-11-23
	Further reading on the extension ecosystem behind Dey's examples of users building specialized tools.

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=12s) Hey everyone. I'm Ishaan, and I work on Antigravity at Google DeepMind. Today, I'm gonna talk about the future of building products, what judgment looks like, and some lessons that we've learned from shipping Antigravity at Google.

[0:29](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=29s) So Antigravity is a tool to get work done with agents, and we're trying to make the best interface for developers and knowledge workers to do high intelligence tasks.

[0:42](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=42s) The software engineering we used to know has completely changed. We can do things now that we wouldn't have even dreamed of a year ago. A sentence can turn into an operating system, and my voice can create a AAA game. So what's left for us?

[1:01](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=61s) The tools we use have changed. We used to use the code editor. It's been around for decades, but now every year, if not more often than that, there's a new paradigm for how to do our work. It redefines what our work even looks like.

[1:15](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=75s) And on the side of building products, that's changed as well. We used to spend a lot of time upfront figuring out the right thing to make because building was expensive. It took a lot of time, effort, and resources, so we ideated more and invested more in that phase. This has completely flipped, where now you should still understand the problem you're trying to solve and how to go about it. But if you wanna make something, it can exist just like that.

[1:47](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=107s) You can try it, feel it, get feedback, and understand the nuances that you might not have realized about it before, and use that to inform how to move forward. This is exciting, but it's also a little bit deceptive. It's easier than ever to just turn our brains off and blindly accept what's made for us. So if anything can be made by anyone, then it's more important than ever to know what the right thing to even make is. Everyone has their own definition for what taste or

[2:17](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=137s) judgment looks like.

[2:20](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=140s) And I think that's okay. That's good because we all work in different ways, and we're all working towards different things. But by the end of this talk, I'm hoping that I can help you form a little bit of a clearer idea on what judgment and building products looks like to you. I've gone from the scale of working at startups to now at Google DeepMind, where the scale is-- it feels pretty incredible. We're making frontier models, and on the product side, we're able to use this internal frontier to build the

[2:50](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=170s) interfaces that will use the next steps everyone will see in intelligence. We're very close to the research, and we can experiment and iterate really fast and ship to over a hundred thousand people inside Google.

[3:05](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=185s) These people at Google are using Antigravity internally in really ambitious and unique ways, and this creates a really cool feedback loop where we can continue building and do awesome things. I wanna walk you through three big lessons that we've learned from this cycle.

[3:21](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=201s) So I think we've all seen this first pattern of the tools we use scaling up with intelligence. We used to build products in a pretty relatively straightforward way. We'd identify a problem, understand it deeply, and make something that people want with a clear target. Now that target is moving. The ceiling is going up for what's even possible to make, and with that, the possible value that you can create in the products that you build is changing as well.

[3:52](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=232s) So I'm always coming back to a few thoughts whenever I'm working of what we can achieve now and what's just past the edge of what we can achieve. And we've seen this look like two main ways in building at DeepMind.

[4:06](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=246s) As our models got better earlier in the year, they got better at communicating with and orchestrating each other. We created systems for teamwork for to do more ambitious work. We stepped up in intelligence to let users do more. At the time, it was awesome. You could create operating systems and really cool things we've never seen before, but it was also pretty prescriptive because the models needed it at the time. More recently, this has looked like our version of agent swarms. You could actually try this now in Antigravity. But this has be- been creating a ton of value inside Google for us.

[4:37](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=277s) People can be more ambitious. There's more agents working together, and we're able to relax the constraints to achieve more. You can bet that with the next models coming out, we'll see even more cool patterns and things we didn't expect. But I think we all already kind of knew this. We've been seeing this for the past few years, where all the tools we're using are just adding more and more new cool ways to scale up with intelligence. But the second way I've seen evolving with intelligence look is a

[5:06](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=306s) little bit trickier because being ambitious does not always mean adding more. Let's go back in time a little bit and walk together through a decision in the product. The way we used to use AI tools looked very much like a structured turn-based format like this. I would ask for some small scoped change, for example, editing a few files. The model would do it, and then we'd move on to the next thing step by step. It made sense at the time to be able to queue instructions so

[5:37](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=337s) the next things I wanted could be delivered to the model one at a time. They might not have been smart enough to get everything at once, but it made sense to give it limited context progressively so it could, you know, get the work done bit by bit. Fast-forward to now.

[5:53](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=353s) There's a lot more going on, long-running agents, asynchronous tasks, external triggers, and everything else we're doing. Things are looking more complicated, and the agents are also smarter. So maybe the decision we made in the past might no longer be correct. Maybe a better pattern looks like treating the agent more as an entity that can make better decisions and giving it user intent immediately, just like this.

[6:17](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=377s) Maybe it'll choose to orchestrate to a bunch of worker agents or do the task after we're done the current task at hand. It's smarter, so it can decide for itself. The decision we made in the past can easily become obsolete as intelligence grows, and you need to challenge your prior assumptions.

[6:36](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=396s) If we separate the timeline of what we can achieve into three clear parts, if you build too far in the past, it'll be obsolete. If you build too far for the future, it could be visionary but impractical. It's important for us to ideate quickly and work towards building in the right time window to create the most value. Challenge your past assumptions and rebuild your foundations to create good systems that scale with intelligence.

[7:03](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=423s) With these foundations, we've seen another really awesome pattern evolve or come out at Google, where we see the value in creating a platform for ambition. So something like this might sound familiar. I used to use design tools in a very manual way. I'd create frames, build user interfaces manually, and create things by hand. And the tool, if we look at how it changed from before to now, it looks pretty similar, but the way I use it has completely

[7:32](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=452s) flipped. Maybe now agents are creating hundreds of visualizations for me to go over very broadly before I go deeper into something.

[7:43](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=463s) Building software now doesn't always look like giving the user value in a very clear and deterministic way. Users can create their own leverage and make room for their own ambition. Let me walk you through how this has looked for us.

[7:57](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=477s) In our product, there's a lot of room for extensibility. People can build specialized tools that work for them, and this can often end up leading back into the product. I'll show you some examples. Personal software can come up where I can make a dashboard where agents will scan across feedback channels and bug fixes to show me all this information in a way that just I like. Maybe it'll look like software for my team, where designers can create the tool that works just for them,

[8:27](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=507s) where they can collaborate visually on demos. This can also branch out even more. The science team at Google is doing some awesome things with their science plugins. We're creating this platform for ambition for a wide range of users to create their own value and create their own leverage. And this can actually feed back into the product you're making at its core. The agent swarm example I mentioned earlier actually started as a plugin through our extensibility system. It's created a ton of value internally for us at Google, and by giving the

[8:56](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=536s) users surface area to explore and create value for themselves, we were able to learn from it and iterate in the product to make the core better.

[9:07](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=547s) Let your users be ambitious and watch it feed back into your product to m-- to create more value for everyone.

[9:15](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=555s) The last principle I want to go over kind of applies to all of this.

[9:22](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=562s) There's a lot of great talks at this conference about software factories. You know, it's really exciting. We can give our agents ways to build more, verify more reliably, and ship faster. It's exciting. But if all the parts of what software engineering used to look like get abstracted away, then how do we define what the remaining value in our human judgment is? I'll argue that human judgment is more important than ever. If I ask an agent to, say, make this slide better, maybe it'll add some

[9:52](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=592s) visualizations and a bunch of dashboards and cool colors and everything. Maybe it'll rewrite the whole slideshow in Rust.

[10:00](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=600s) So it'll solve every problem, but does every problem need to be solved? Take, for instance, what the Agent Manager looked like around a year ago when Antigravity first launched. If we want to make it better, to an agent that might look like adding a lot more detail. Ship everything. Add more detail into every single step the agent is taking and give the user knobs for everything. Might be better in some ways.

[10:31](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=631s) But it's blind-- it's easy to blindly accept the first thing that we're given. What does better even mean to us? If we're trying to make a better Agent Manager interface, maybe that looks a little bit different. Maybe we need to ship fast, but understand at each step of the iteration process what better actually means to us and what the next direction is.

[10:51](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=651s) Let's start here.

[10:55](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=655s) Better might mean simplifying the interface, only showing the user exactly what the latest thing the agent is doing semantically, so they're not shown a wall of text and tool calls that might not actually matter. Maybe it looks like simplifying the whole interface to give the user less cognitive load so that they can multitask easier and be able to achieve more in a different way.

[11:22](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=682s) So this kind of brings us closer to what Antigravity looks like today. All these steps along the process have brought us closer to what good means. And we're making a lot of improvements fast, so I'm excited you all-- for you all to see it. Now is the time to try many things. Be ambitious. It's more exciting than ever, and it'll actually get more exciting as the models get better.

[11:50](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=710s) Try many directions, but take a moment to think. Use your human judgment. Just because you're finished creating something first, which can be done in an instant, it doesn't actually mean you're done.

[12:02](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=722s) Think about what you're actually trying to achieve and how the thing you're making feels.

[12:07](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=727s) Iterate quickly, identify many directions you can go in and try them, but arrive at the right thing and go deep into that.

[12:17](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=737s) So make time to think, make room to think, and use your human judgment. To summarize, some of the lessons we've learned involve is scaling up with intelligence, which doesn't always mean adding more. It could mean rebuilding your foundations. Take these foundations and enable your users to be ambitious in new ways you might not have expected before. And at the end of all this, when we're shipping faster and faster, make room to think and protect the human side of software engineering.

[12:47](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=767s) At Google, this has led to some awesome things by creating a platform for ambition, improvements to YouTube, better video decoders, and memory optimizations.

[12:57](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=777s) As for DeepMind and Antigravity, it's a more exciting time than ever with new models coming out. And on the product side, we're also moving quicker than ever. These are just some of the feature launches we've announced in the last two weeks.

[13:14](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=794s) And we're continuing to use the principles we've covered today to work on the future of interfaces for higher intelligence. I'm excited for you all to see it, and I'll leave you with this. This new age of software engineering is actually worth celebrating. Agents might be doing more and more, but it's also more important than ever to solve real problems and use good product thinking. Protect your judgment and build things that people want. Thank you.
