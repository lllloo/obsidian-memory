---
title: "Build the Workshop Before the Software Factory — Armin Ronacher, Earendil"
description: Armin Ronacher 以 Pi 的 session 說明模型變強後同一組工具能跑更久，主張先建工坊做出人能理解與維護的軟體
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/JNexz3Tbiu8-build-workshop-before-software-factory
published: 2026-11-23
tags:
  - coding-agent
  - agent-framework
---

> [影片](https://www.youtube.com/watch?v=JNexz3Tbiu8)，上架日以台灣時間計。場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。AI Engineer 官方閱讀頁由 defuddle 轉存，導言從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-ff956d111cc4a79eec3d&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

In Armin Ronacher’s Pi sessions, better models ran longer and needed fewer corrections with the same core tools. The workshop is his way of putting that extra capacity toward software people can understand, maintain, and make work together.

![](https://i.ytimg.com/vi/JNexz3Tbiu8/hqdefault.jpg)

## Slide chapters

15 slide and demo groups · Timestamps are approximate.

![Page 02 presents three points about the push to build software factories, the need to learn the tools in the workshop, and the goal of making excellent software.](https://assets.ai.engineer/sites/aiecode2025/sha256/a7902d66eb20c0c4f9ad8b749dec315324aab5e1828ac8b92e9ae8f86f731af3.webp)

Before the factory, the atelier 0:49 Ronacher likens coding agents to power tools. He argues for learning to use them in the workshop before scaling up production, with more ambitious, higher-quality software as the goal.

![Page 03 says better models superseded many prompting ideas and increased what the speaker could do with the same basic Pi harness.](https://assets.ai.engineer/sites/aiecode2025/sha256/583e92f2025a46a5eadc08c8861c819477183c7603eb005731a02c293977d0f1.webp)

The machine got better 1:20 Pi’s core tools stayed the same for about a year, yet Armin Ronacher could do much more with them. He credits better models, which made most of his prompting techniques unnecessary.

![Two horizontal bar charts compare four models. Corrections fall from 8.5 to 3.9 per 100 prompts, and Escape-key aborts fall from 13.1 to 7.2.](https://assets.ai.engineer/sites/aiecode2025/sha256/49cee3c05d1ef761740c8cc38106dadff6d37a08fb1cba728de23b69cd678959.webp)

I step in less with every model 2:41 In Ronacher’s March–November 2026 Pi sessions outside temp folders, both rates fell with each successive model. Per 100 prompts, corrections flagged by keywords fell from 8.5 to 3.9 and Esc aborts fell from 13.1 to 7.2.

![Two charts compare 90th-percentile agent work time and tool calls per prompt across five models. Opus 5.5 has the longest work time at 14 minutes, and GPT-5.6 has the most tool calls at 54.](https://assets.ai.engineer/sites/aiecode2025/sha256/4d0f197c047206e44306a7210a39563a33cb56d3eb6e7a1d26eb48025f38f4a0.webp)

How far one prompt carries, by model 3:12 In Ronacher’s March to November 2026 Pi sessions, 90th-percentile work time per prompt ranged from 2.4 minutes on Opus 4.6 to 14 minutes on Opus 5.5. GPT-5.6 led in tool calls at the same percentile, with 54 per prompt.

![Stacked bars compare tool-call shares across four models. The read tool accounts for 30% to 38% of calls in the three GPT rows and 6% for Opus 5.5, whose largest category is Bash text utilities at 43%.](https://assets.ai.engineer/sites/aiecode2025/sha256/ecda2e75e5fad92a1bdd6bc73759a5b40bb16b138600a5192653e2d73dcd4f64.webp)

Tool use by model, same harness 3:57 In Ronacher’s Pi sessions with the same harness, the three GPT models used the read tool for 30–38% of calls. Opus 5.5 used it for 6% and ran Bash text utilities such as sed and grep for 43% of its calls.

![Three numbered points describe limited human attention, faster project starts with ongoing challenges in finishing and maintenance, and growing load on third-party services.](https://assets.ai.engineer/sites/aiecode2025/sha256/5869c6d81d23a6a6008b289aaeb6c42dc38b294d4580556fb07506c656222e32.webp)

The human did not 4:40 Coding agents make projects quick to start. Finishing and upkeep still take time, and human attention sets the pace for Armin Ronacher. More agent activity puts extra load on GitHub, npm, and other websites.

![Daily prompts range from 103 to 190. Daily agent-hours rise from 6 in March to 43.7 for November 1–9, with parallel agent activity counted separately.](https://assets.ai.engineer/sites/aiecode2025/sha256/4f664dadd9c47aa93ba323424cdbf447fd92fb6b83df17d1d943851021136748.webp)

Agent-hours per day and my prompts per day 6:10 Ronacher’s daily prompts fluctuated between 103 and 190. His agent time rose from 6 hours per active day in March to 43.7 on Nov 1–9. The total adds up time across parallel sessions.

![Cumulative project starts rise from 24 in March to 141 in October. The monthly count of projects worked on for at least five days ranges from 6 to 13.](https://assets.ai.engineer/sites/aiecode2025/sha256/07a4e74664744dc8e1522e8162aee4a2a64099df18889dc83037fd0483274341.webp)

Projects started and projects I keep working on 7:02 Armin Ronacher’s tally of Git repositories he’d started climbed from 24 in March to 141 in October. Over the same period, the monthly count of projects he worked on for at least five days ranged from 6 to 13.

![Page 10 lists being able to say “not like this,” distinguishing true skill from agent skill, and pacing work according to one’s understanding.](https://assets.ai.engineer/sites/aiecode2025/sha256/cb6ef5a60d1d88822e3b2c5371ecda38f89a39874d9ad7ff472102b1e17fc3f7.webp)

What the workshop needs 8:01 Engineering judgment means spotting a bad approach even when an agent meets its goal. Ronacher asks for a short summary before verification so he can understand what the agent is doing while it finishes.

![Page 11 warns that building your own can harm the ecosystem and that Wildwuchs harms interoperability. It highlights open protocols, specifications, and file formats, then notes that collaboration moves at a human pace.](https://assets.ai.engineer/sites/aiecode2025/sha256/7598d0b95cc81fe4295039893369719f82e0bf0a3a8801e13f19bf28a49a28c4.webp)

Resist the temptation 11:08 Different tar implementations read the same archive differently. As agents make custom tools easier to build, Ronacher argues that keeping them compatible still depends on people agreeing on what shared formats mean.

![Page 12 calls for more verified software, more software that runs faster, and more software written in memory-safe languages.](https://assets.ai.engineer/sites/aiecode2025/sha256/7d26b9c7cac3ee4fef2b114b6e2eef1cfd4ee0e24194416cde8d78e6cf04bbb2.webp)

Spend the power on excellence 13:30 Ronacher wants software to run faster and use less memory. He points to Rust as a way to write more memory-safe code and sees verification as a route to more stable software, even though the tools are still immature.

![Slide 13 describes runs that outlast their process and human attention, durable waits for human replies, and scheduling inference and compute.](https://assets.ai.engineer/sites/aiecode2025/sha256/9574a59168e3596c8de5fafc1df5bf64c6d7340a8e71a4fe34f655ead5693e47.webp)

Durability: suspend and come back 14:59 Ronacher proposes agent runs that survive process restarts and can resume when a human replies hours later. If flex inference goes minutes without a token, he’d suspend the agent and its sandbox to save compute.

![Slide 14 explains how Codemode runs loops and concurrent tool calls on the harness side, bypasses model context for those calls, and stores state in the transcript.](https://assets.ai.engineer/sites/aiecode2025/sha256/517b89fa463e4fc503d0b4b2d9d4d4de2eb620b3b29db9640667a43b1ba2d480.webp)

Codemode: expressiveness in the tool call 16:48 Codemode lets an agent use JavaScript to call the harness’s own tools in loops or in parallel. The harness runs the workflow without routing each call through the model’s context and keeps state in the transcript.

![Slide 15 proposes calling classifiers from Codemode and loops to handle subjective tasks at scale and return choices and scores.](https://assets.ai.engineer/sites/aiecode2025/sha256/4f348c5072e92ef4ee28848e078a0d5ce7e7e5565d9d848b722618f6329dc5fb.webp)

Classifier models (Fev, Clef, …) 18:12 Ronacher proposes using a Codemode loop to triage 3,000 support requests. At each decision point, a classifier returns choices and scores the loop can use to assign work to an agent or ask the customer for more detail.

![The closing slide asks “We can build anything, but should we?” above a grayscale ocean.](https://assets.ai.engineer/sites/aiecode2025/sha256/699fac3d682e51a8311c6d65364ff431432c8d32868b20e38b0baa61cd343435.webp)

We can build anything, but should we? 19:17 Over a grayscale ocean, Armin Ronacher’s closing slide asks what’s worth building when so much is possible. He urges developers to make software more enjoyable and more ambitious.

At a glance

### Ideas worth remembering

- Counting new repositories can overstate how much software a developer can maintain. As his agents worked longer, Ronacher started 141 projects in a year but kept committing regularly to about 10 to 15.
- A short HTML summary just before verification gives reviewers a chance to question the agent’s approach while it finishes the work.
- An agent harness can save resources by suspending work while it waits for inference. A second saving comes from using code mode to let a classifier handle repeated routing decisions inside a program.

01 [0:12 ↗](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=12s)

### What better models can do with the same tools

A CNC machine or a 3D printer can change what an artist is willing to attempt. Armin Ronacher opens with that picture of a workshop. Better tools make harder work feasible, and the person using them still decides what’s worth making and whether the result holds together. Coding agents offer engineers the same chance to raise their ambitions.

Earendil’s Pi coding agent still offered the same core tools it had the previous December, yet Ronacher could do considerably more with it. He had relied on the Pi Auto Research plugin to help an agent keep working toward a goal such as improving performance. With a stronger model, he found the agent could pursue that kind of goal without the plugin. The useful change came from what the model could do with the harness, the software that gives the model its tools and runs its calls.

[0:12](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=12s) [0:24](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=24s)

02 [2:38 ↗](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=158s)

### Fewer corrections and longer runs

Ronacher filtered his own Pi sessions to those using the default toolset. The total number of corrections he made fell across successive models, and he described a similar trend in how often he stopped a run. Filtering kept the toolset comparable. The figures describe how his everyday use of Pi changed, with tasks that could vary across models.

How long did the longer tasks run? Ronacher used the 90th percentile, the duration at or below which about nine in ten runs fell. For tasks he gave a single earlier **Opus** model in December, that point was about two and a half minutes. With later models it reached 14 minutes or more. A two-minute run is easy to watch at the terminal. A run that keeps working for a quarter of an hour changes when it makes sense to check in. [Runtime comparison, 3:13](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=193s)

The newer models also favored Bash over the other tools even though Pi’s configuration stayed the same. Code mode was starting to show up in the tool-use comparison as well. Ronacher left some models out of that comparison because he had too few sessions for them.

03 [4:37 ↗](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=277s)

### Starting 141 projects and returning to 10–15

![Cumulative project starts rise from 24 in March to 141 in October. The monthly count of projects worked on for at least five days ranges from 6 to 13.](https://ai.engineer/api/talk-essay-media/07a4e74664744dc8e1522e8162aee4a2a64099df18889dc83037fd0483274341)

Armin Ronacher’s tally of Git repositories he’d started climbed from 24 in March to 141 in October. Over the same period, the monthly count of projects he worked on for at least five days ranged from 6 to 13.

Human attention still paces the work. A new model makes it easy to try building a 3D game or automating a task. Every project someone keeps brings decisions and upkeep with it. The extra activity also lands on shared infrastructure. Ronacher points to more repositories and commits on GitHub and describes operators of long-established websites facing volumes of agent requests they were unprepared for.

Ronacher’s prompt count stayed in roughly the same band over the year, around 120 to 190 per day depending on the month. Agent activity on his behalf went from less than the length of his workday to several times that length, with November still in progress when he showed the chart. Roughly the same number of prompts was setting much more work in motion.

How many projects did that activity leave him tending regularly? Ronacher created 141 Git repositories over the year. The number he worked on regularly stayed around 10 to 15. He counted projects he returned to and committed to on more than five days. The rising cumulative count captures how often he got an idea started. The flatter count tracks where he kept spending attention. In an informal survey, friends described a similar difficulty keeping up with projects. [Repository comparison, 6:47](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=407s)

One friend tried automating maintenance on an open source project. Incoming issues fed an agent that could review work, commit changes, and send the result back. The friend eventually turned it off. He cared less about the project by then and wanted to spend his tokens elsewhere. The automation could handle an issue. Keeping it running still depended on whether the project mattered enough to spend resources on it.

04 [7:58 ↗](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=478s)

### Push back while the approach can still change

An agent can satisfy each request and leave behind a system whose features fit together poorly. In Ronacher’s reinforcement learning analogy, completing an immediate goal gives a clear signal of success. Add enough individually successful features and you can end up with the car from *The Simpsons*. Someone who understands the system has to spot when the next feature adds complexity that will make later changes harder.

On a project they work on together, Ronacher’s son can now send him pull requests using the same prompting system. Ronacher sees a clear difference in the resulting contributions and puts it down to engineering experience. That experience matters when a team has to make a consequential decision. Asking the agent can produce an answer quickly. Evaluating it takes enough understanding of the software and the problem to know when to push back. Sometimes that means slowing the work to a pace the team can follow.

As his commit volume rose, Ronacher looked through his sessions for a point where he could review the approach before the run finished. He now prompts the agent to produce a short executive summary on a typeset HTML page just before verification, typically about 70% of the way through the run. The agent continues with verification while he reads its account of the work. He often uses that account in place of reading the code, and the timing gives him a chance to question an implementation decision while the run is still in flight.

[8:11](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=491s) [8:13](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=493s)

05 [11:11 ↗](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=671s)

### Independent implementations need shared formats

![Page 11 warns that building your own can harm the ecosystem and that Wildwuchs harms interoperability. It highlights open protocols, specifications, and file formats, then notes that collaboration moves at a human pace.](https://ai.engineer/api/talk-essay-media/7598d0b95cc81fe4295039893369719f82e0bf0a3a8801e13f19bf28a49a28c4)

Different tar implementations read the same archive differently. As agents make custom tools easier to build, Ronacher argues that keeping them compatible still depends on people agreeing on what shared formats mean.

Ronacher likes being able to write more code in-house and carry fewer dependencies. The trouble starts when independently written tools have to read each other’s files. He points to a crafted tar archive that different tar implementations interpret differently. The input stays the same, yet the result depends on which reader opens it.

Agents make it easier to write a new reader or writer. Interoperability still depends on people agreeing on what a file may contain and what those contents mean. Open formats, specifications, and protocols give independent implementations a common target. Imagine every team building its own Photoshop-like editor. Each editor can work well on its own files while diverging enough that two teams can no longer exchange a document.

The same choice comes up when changing an open source project. Ronacher has seen how easy it has become to fork a project and have an agent make a local change. Taking the change upstream means working it out with other maintainers. When the change affects how people use a shared tool, that conversation can keep the improvement available to everyone who depends on it.

[11:19](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=679s) [11:26](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=686s)

06 [13:31 ↗](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=811s)

### Better verification, lower memory use, and safer code

- **Verification.** Ronacher sees more people attempting verified software and considers it a promising route to more stable systems. Establishing that software satisfies the properties engineers care about is still difficult, and the tooling leaves substantial work to do.

- **Native applications.** After years of watching desktop software consume RAM for things he barely valued, Ronacher welcomes developers trying native implementations for apps they might once have shipped in an Electron wrapper. Speed and memory use become goals worth spending the new engineering capacity on.

- **Memory safety.** Agents lower the cost of trying a language like Rust for developers who might have passed it over. Ronacher sees that as timely as capable models get better at finding security issues. The agent makes an existing engineering option easier to choose.

[13:36](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=816s) [13:38](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=818s)

07 [15:01 ↗](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=901s)

### Durable agents can stop and resume

When a two-minute run ends early, someone can restart the agent and tell it to continue. An overnight batch of thousands of issues makes manual restarts impractical. Ronacher wants an agent that can restore itself and create workflows that can also stop, suspend, and resume. Both the agent run and the work it orchestrates need enough recoverable state to pick up after an interruption.

Suspension can also make cheaper inference scheduling practical. In Ronacher’s example, flex scheduling offers a discount on raw token prices and may leave the run waiting several minutes for tokens. If the agent and its sandbox stay active through that wait, other resources keep costing money. A harness that can suspend both and resume them when work can proceed could capture the inference discount while reducing idle resource use. [Flex scheduling example, 16:21](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=981s)

08 [16:49 ↗](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1009s)

### Code mode puts repeated decisions inside the workflow

![Slide 14 explains how Codemode runs loops and concurrent tool calls on the harness side, bypasses model context for those calls, and stores state in the transcript.](https://ai.engineer/api/talk-essay-media/517b89fa463e4fc503d0b4b2d9d4d4de2eb620b3b29db9640667a43b1ba2d480)

Codemode lets an agent use JavaScript to call the harness’s own tools in loops or in parallel. The harness runs the workflow without routing each call through the model’s context and keeps state in the transcript.

Bash remains a general-purpose tool for Pi. Workflows that combine subagents, tools, and specialized decision models give the harness another job. Ronacher credits Cloudflare with the idea of giving the agent JavaScript alongside Bash. The agent writes a program that calls tools from JavaScript, with loops and branches running inside the program. That lets the harness run large batches of calls while keeping thousands of tool definitions and repeated tool-call exchanges out of the language model’s context. Ronacher said Pi and Codex could already coordinate large groups of tool calls this way.

A classifier gives the program a cheap, fast way to answer a narrow question. That makes some decisions practical to repeat at a scale where asking the coding model each time would be too slow or expensive. Ronacher also points to a separate benefit of using the classifier for those decisions. It avoids the penalty he associates with running without an active cache.

Take a queue of 3,000 incoming customer support requests. Which work happens once, and which decisions repeat for every request? In Ronacher’s proposed workflow, the coding agent writes the routing program once. For each request, the program calls the classifier at its decision point and uses the result to choose a branch. It can hand the request to an agent for work or ask the customer for more information. Ronacher estimates that making those decisions through the coding agent could take hours. Putting them inside the program moves that repeated work to the classifier. [Support queue example, 18:48](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1128s)

The ability to build more leaves engineers with more choices about what to build at all. Ronacher closes by asking what they can make more ambitious and more enjoyable when they spend that capacity selectively.

### Routing 3,000 support requests in code mode

**Coding agent** Setup — Writes the workflow on demand.

**3,000 incoming requests** Input — Customer support requests enter the workflow.

**JavaScript workflow** For each request — Runs the routing logic for each request.

**Classifier** For each request — Evaluates the routing condition.

**Branch in workflow** For each request — Uses the classifier’s decision to route the request.

**Send to an agent** Possible routes — An agent takes up the request.

**Ask the customer** Possible routes — Request more information from the customer.

Where does the coding agent hand off the repeated work? It writes the routing program once. The classifier supplies each routing decision, and the program acts on it by following one of two branches.

Read the diagram as text
- **Coding agent.** Setup — Writes the workflow on demand.
- **3,000 incoming requests.** Input — Customer support requests enter the workflow.
- **JavaScript workflow.** For each request — Runs the routing logic for each request.
- **Classifier.** For each request — Evaluates the routing condition.
- **Branch in workflow.** For each request — Uses the classifier’s decision to route the request.
- **Send to an agent.** Possible routes — An agent takes up the request.
- **Ask the customer.** Possible routes — Request more information from the customer.
- Coding agent → JavaScript workflow: Creates.
- 3,000 incoming requests → JavaScript workflow: Supplies requests.
- JavaScript workflow → Classifier: Calls with a routing question.
- Classifier → Branch in workflow: Returns a decision.
- Branch in workflow → Send to an agent: Route to agent.
- Branch in workflow → Ask the customer: Need more feedback.

## 主辦方機器逐字稿

[0:01](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1s) [music]

[0:12](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=12s) Uh my name is Amin Ronaha and I want to

[0:15](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=15s) share with you a little bit the lessons

[0:17](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=17s) that we have learned from building

[0:18](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=18s) software with Asians. And in particular,

[0:21](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=21s) I want to make a strong case for um not

[0:24](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=24s) so much building the factory as building

[0:26](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=26s) the artillery or workshop. And um I want

[0:30](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=30s) to show some data with this from our own

[0:32](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=32s) usage. But in particular I want to

[0:33](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=33s) explain what I mean by building the

[0:36](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=36s) atilier or the workshop prior to

[0:38](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=38s) building the software factory. And um I

[0:42](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=42s) think everybody here is being use has

[0:44](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=44s) been using agents for quite a while and

[0:46](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=46s) you have probably noticed that uh it is

[0:48](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=48s) we're sort of on an exponential curve in

[0:49](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=49s) in what we can do with them. Um, but the

[0:54](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=54s) comparison that I want to give here is

[0:55](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=55s) that you can be an amazing artist and

[0:57](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=57s) use the greatest and latest technology

[0:59](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=59s) from CNC machines to 3D printers to just

[1:02](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=62s) very good power tools and it can

[1:04](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=64s) increase the ambition of what it can do

[1:05](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=65s) with your art. And I think we can also

[1:07](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=67s) look at software a little bit in that

[1:09](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=69s) sense. Uh, so less about building much

[1:12](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=72s) more software and just building way more

[1:14](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=74s) ambitious and high quality software. Um,

[1:18](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=78s) so I'm going to show you a little bit of

[1:19](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=79s) what I mean by that. Um and um you might

[1:24](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=84s) know that Arendel is working on a py

[1:26](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=86s) coding agent. So we have obviously a

[1:28](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=88s) little bit of a horse in the race here

[1:29](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=89s) of how we're looking at this. Um but I

[1:31](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=91s) think what is probably quite interesting

[1:32](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=92s) is that the pi coding agent has not

[1:34](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=94s) really changed in a year on the core

[1:37](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=97s) harness. It still has the same tools

[1:38](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=98s) today as it did uh in December last

[1:41](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=101s) year. And I think this is interesting

[1:44](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=104s) because it has become much more powerful

[1:46](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=106s) purely as a fact of the models getting

[1:48](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=108s) better. Um, so I'm much more capable

[1:50](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=110s) today of what I can do with Pi without

[1:52](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=112s) any changes landing in the core

[1:54](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=114s) functionality of what the harness is

[1:56](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=116s) doing. And I think this is an

[1:58](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=118s) interesting thing to reflect on because

[1:59](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=119s) it means that we are all simultaneously

[2:01](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=121s) getting better even without landing any

[2:03](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=123s) significant changes in how we're doing

[2:05](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=125s) this. And um, you might have remembered

[2:09](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=129s) throughout the last year and a half

[2:11](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=131s) maybe that there were a lot of ideas of

[2:13](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=133s) how you can prompt the machines better

[2:14](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=134s) or how you can do some interesting

[2:16](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=136s) tricks with the harness. very few of

[2:18](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=138s) them are still necessary. For me, a good

[2:20](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=140s) example here is that I was in love with

[2:22](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=142s) PI Auto Research, which was a plug-in

[2:23](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=143s) that basically allowed an agent to drive

[2:25](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=145s) towards a goal like improving

[2:27](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=147s) performance. But if you use a present

[2:28](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=148s) day state-of-the-art model, you actually

[2:30](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=150s) discover that an entire plugin is no

[2:32](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=152s) longer necessary. So there's a lot that

[2:34](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=154s) is just happening in the models that is

[2:36](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=156s) dramatically improving how we're doing.

[2:38](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=158s) So these machines are getting better.

[2:40](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=160s) Um, and I just want to show this from a

[2:42](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=162s) couple of graphs from basically my PI

[2:45](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=165s) sessions where I filtered them out to be

[2:47](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=167s) have nothing but the default set and the

[2:49](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=169s) total amount of corrections and I used

[2:51](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=171s) Chef to analyze this. The total amount

[2:53](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=173s) of corrections that I had to do uh got

[2:55](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=175s) down and down and down with every single

[2:57](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=177s) model that got better and better. So,

[2:59](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=179s) I'm I'm pushing back a lot less against

[3:02](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=182s) the the the the agent um with the latest

[3:05](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=185s) model than I did in December last year.

[3:08](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=188s) Um the same thing like how often I'm

[3:09](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=189s) aboarding it. Um and I think this to me

[3:13](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=193s) was the most interesting way in which I

[3:15](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=195s) sort of analyzed my sessions which is

[3:16](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=196s) the average. So this is the P90th

[3:18](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=198s) percentile but on the 90th percentile of

[3:21](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=201s) how long an agent was running in

[3:23](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=203s) response to a task that I gave it with

[3:25](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=205s) Opus 4.6 in December last year was about

[3:28](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=208s) two and a half minutes. And now with the

[3:30](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=210s) latest models they are on the 90th

[3:32](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=212s) percentile running for 14 minutes and

[3:33](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=213s) more. And that does actually change

[3:35](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=215s) something about how you want to work

[3:36](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=216s) with a harness. But really again,

[3:39](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=219s) nothing in pi has changed. And still I'm

[3:41](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=221s) I'm seeing this sort of different

[3:43](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=223s) behavior of of how I'm using this. Um,

[3:47](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=227s) and this probably you have noticed in

[3:50](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=230s) one form or another. If you're still

[3:51](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=231s) using an agent, we kind of see what it's

[3:53](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=233s) doing. You probably noticed that the

[3:55](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=235s) present day agents are much more likely

[3:56](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=236s) to use bash than any of the other tools

[3:58](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=238s) that are being provided. But again,

[4:00](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=240s) nothing has changed in how we configured

[4:02](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=242s) harness. It's just that there's a lot

[4:03](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=243s) more emergent behavior coming from the

[4:05](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=245s) models. What's missing here is Astra and

[4:07](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=247s) Soul. They actually look very similar to

[4:09](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=249s) Opus from my testing. I just didn't have

[4:11](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=251s) enough data in my test set um to show

[4:14](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=254s) this nicely. Um

[4:17](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=257s) I you will notice that there's a little

[4:19](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=259s) purple thing here. I want to talk about

[4:20](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=260s) this in the end which is sort of code

[4:21](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=261s) mode is sort of slowly creeping up. Um

[4:24](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=264s) but the the core of this is um even if

[4:28](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=268s) you have a piece of infrastructure

[4:30](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=270s) nowadays that is sort of there and is

[4:32](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=272s) doing a good job, it's still changing as

[4:34](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=274s) a result of the models. Um what has not

[4:37](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=277s) changed in the last year um at least

[4:39](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=279s) this is the case for me and I think this

[4:40](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=280s) is the case for for a lot of people is

[4:42](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=282s) that we're still humans. We're still

[4:44](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=284s) limited by our fundamental capabilities.

[4:46](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=286s) Um, and as we're being more ambitious

[4:48](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=288s) and we're doing more with these

[4:49](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=289s) machines, um, we're I'm not I don't want

[4:52](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=292s) to say like we're the bottleneck, but we

[4:53](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=293s) are the thing that paces what they can

[4:55](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=295s) do. Um, and in particular, human

[4:58](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=298s) attention is for me at least the

[5:00](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=300s) limiting factor. And I'm noticing this

[5:02](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=302s) with largely in how coding agents

[5:05](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=305s) deployed in teams. um that this is

[5:09](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=309s) sort of a stable amount of like

[5:11](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=311s) attention that we have that we have to

[5:13](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=313s) work with and um starting new project is

[5:16](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=316s) getting incredibly easy with these

[5:17](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=317s) agents and I think like particularly

[5:19](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=319s) when a new model comes out we're all

[5:20](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=320s) super excited of trying the latest and

[5:22](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=322s) greatest thing you can do from 3D games

[5:23](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=323s) to um new ways in which we automate

[5:26](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=326s) things but maintaining them has not

[5:28](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=328s) really gotten easier um but we're also

[5:31](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=331s) increasingly taxing a lot of external

[5:33](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=333s) systems that actually in many ways are

[5:35](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=335s) not supposed to be part of this

[5:36](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=336s) revolution. Um, I think we all know that

[5:39](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=339s) GitHub has a lot more commits being

[5:41](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=341s) pushed up there and a lot more

[5:42](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=342s) repositories, but I know quite a few

[5:45](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=345s) people who have wellestablished old

[5:47](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=347s) websites on the internet that found a

[5:49](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=349s) new life for agents and they are totally

[5:51](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=351s) not ready for the new volume that's

[5:52](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=352s) coming from from us kind of directly

[5:54](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=354s) hitting them. So I I just want to

[5:56](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=356s) caution a little bit here in saying that

[5:58](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=358s) when we are pushing things, we're also

[6:00](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=360s) accidentally simultaneously all of us

[6:02](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=362s) pushing things um which we're not really

[6:05](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=365s) ready for for what agents are doing. Um

[6:09](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=369s) and this to me I think is an interesting

[6:11](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=371s) graph because the number of pro prompts

[6:14](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=374s) that I'm actively pushing over the year

[6:16](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=376s) is is sort of flat. I know that like in

[6:19](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=379s) some months it's a little bit higher, in

[6:21](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=381s) some months it's a little bit lower, but

[6:22](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=382s) they're they're alternating between 120

[6:25](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=385s) 190 something like this prompts uh that

[6:28](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=388s) I'm pushing per day. Um but you can see

[6:31](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=391s) that the time that the agent was active

[6:34](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=394s) for my use went from like less than my

[6:37](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=397s) working day to many times my working

[6:39](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=399s) day. Um and this November is not even

[6:42](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=402s) over, right? So you can see that this is

[6:44](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=404s) taking an exponential curve up. Um, and

[6:47](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=407s) this here is the number of projects.

[6:48](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=408s) This is Git repositories that I've

[6:50](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=410s) created over the last year. And this is

[6:51](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=411s) like obviously cumulatively going up. So

[6:53](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=413s) I have 141 different projects that I

[6:55](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=415s) started. But the number of projects I'm

[6:57](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=417s) committing on a regular cadence to um

[7:00](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=420s) which means like I'm committing for more

[7:01](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=421s) than five days to and I'm returning to

[7:03](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=423s) them also um is is pretty much flat with

[7:06](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=426s) with between 10 15 something like this.

[7:10](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=430s) Um and I have I have done this sort of

[7:11](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=431s) an informal survey with a bunch of my

[7:13](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=433s) friends as well and this seems to be a

[7:15](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=435s) common trend that actually maintaining

[7:17](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=437s) something regularly is tricky and um I

[7:20](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=440s) had this discussion with a friend of

[7:21](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=441s) mine uh and sort of in relation to this

[7:23](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=443s) graph and he said like well actually I

[7:24](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=444s) have an open source project that is now

[7:26](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=446s) fully automated so uh there's a issue

[7:29](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=449s) tracker coming in there's a there's an

[7:31](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=451s) agent that's set up to autoreview commit

[7:33](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=453s) and send it back and that is maybe a way

[7:35](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=455s) to scale up so you take the human out of

[7:37](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=457s) the whole thing but actually he also

[7:39](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=459s) turned it off because eventually he

[7:41](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=461s) didn't care about the project as much

[7:42](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=462s) anymore and he wanted his token specs to

[7:44](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=464s) use them for other things. Um so our

[7:47](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=467s) attention to an open source project

[7:49](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=469s) matters even if maybe we have automated

[7:51](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=471s) entirely. So if we stop using something

[7:53](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=473s) where we have a tendency to no longer

[7:55](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=475s) actually actively take care of it.

[7:58](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=478s) Um, so if we're pushing towards and I

[8:01](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=481s) would make this argument first figuring

[8:03](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=483s) out how to make a really good workshop

[8:05](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=485s) to build really high quality software,

[8:07](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=487s) there's a question of what matters. And

[8:09](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=489s) I think for me the three most important

[8:11](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=491s) things to matter is on the one hand to

[8:13](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=493s) to really know when to push back against

[8:16](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=496s) what an agent is doing, telling it that

[8:18](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=498s) this is the wrong way of doing it. And I

[8:21](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=501s) think that this is a crucial skill

[8:23](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=503s) because an agent is really rewarded in

[8:27](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=507s) just completing a goal. And it is very

[8:30](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=510s) easy to look at if it has succeeded in

[8:32](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=512s) this goal or not. Um and this we can

[8:35](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=515s) sort of see it in the same way as the

[8:36](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=516s) the RL environment maybe is rewarding

[8:38](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=518s) the the model during training. Um but

[8:41](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=521s) that doesn't mean that what is being

[8:42](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=522s) actually delivered is something that we

[8:43](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=523s) are intrinsically happy with over a

[8:45](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=525s) longer period of time. And this becomes

[8:49](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=529s) tricky the more and more commits we're

[8:51](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=531s) doing. The larger and larger the

[8:52](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=532s) software is going. It's very easy to

[8:54](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=534s) basically create the Simpson car of all

[8:55](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=535s) the features in a software. Um but

[8:57](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=537s) actually having something that

[8:58](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=538s) intrinsically fits together where the

[9:00](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=540s) internal complexity of a system does not

[9:02](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=542s) is like um explode uh still requires us

[9:06](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=546s) to um to to work with it as it's

[9:10](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=550s) working. And I I like to call this like

[9:13](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=553s) true skill versus agent skill. Um there

[9:16](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=556s) is clearly a difference between someone

[9:19](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=559s) who is an experienced software engineer

[9:20](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=560s) working with an agent and someone who is

[9:23](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=563s) not an experienced software engineer.

[9:24](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=564s) And um I think for me the the truest

[9:27](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=567s) form of this is that uh my son is now

[9:29](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=569s) sending me pull requests on a project

[9:31](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=571s) that we're doing together. And there's a

[9:32](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=572s) very clear quality difference in what

[9:34](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=574s) his contributions are because he is not

[9:37](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=577s) as software engineer. Um but we're using

[9:39](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=579s) the same system to prompt it, right? Um

[9:43](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=583s) and I have I've noticed this myself in

[9:46](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=586s) situations, but I' i've heard this also

[9:48](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=588s) particularly from a lot of others. It is

[9:50](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=590s) actually a very frustrating experience

[9:52](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=592s) if you're in a situation where it really

[9:54](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=594s) matters and other people in the room are

[9:56](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=596s) basically just going to the agent to

[9:58](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=598s) answer a question and no longer have a

[10:00](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=600s) really under good understanding of

[10:02](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=602s) either what the system is doing or that

[10:04](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=604s) the fundamental problem that they're

[10:06](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=606s) working on they actually comprehend. Um

[10:09](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=609s) so there is a lot of value in still

[10:11](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=611s) understanding what you're doing. Um that

[10:14](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=614s) also means that you kind of have to

[10:16](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=616s) moderate the speed in which you're doing

[10:17](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=617s) things to still work within your

[10:20](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=620s) understanding. And one of the ways in

[10:21](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=621s) which I started doing this as my commits

[10:23](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=623s) started going through the roof basically

[10:26](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=626s) was I I looked into how are my

[10:28](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=628s) trajectories of sessions going and can I

[10:31](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=631s) hook myself into a part before the end

[10:34](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=634s) of it to find a consistent way for me to

[10:37](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=637s) evaluate what's going on. And so for

[10:38](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=638s) instance, I started um basically

[10:41](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=641s) prompting the agent that before it's

[10:42](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=642s) going towards the verification, which is

[10:44](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=644s) typ typically around 70% of it to start

[10:47](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=647s) producing a really nice short executive

[10:49](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=649s) summaries and a nice type set HTML page,

[10:52](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=652s) they can really understand what it's

[10:53](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=653s) doing as it's finishing. Um particular

[10:56](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=656s) with newer models, it's no longer quite

[10:58](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=658s) as horrible to read the text that comes

[11:01](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=661s) out of it. Um but this is one way in

[11:03](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=663s) which I found to balance out that I'm

[11:05](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=665s) basically no longer reading the code in

[11:07](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=667s) a lot of cases. Um and this I think is

[11:11](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=671s) something that increasingly is more

[11:12](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=672s) important to me is to to to also show up

[11:16](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=676s) with a little bit of a a guidance

[11:19](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=679s) towards um not writing all the software

[11:23](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=683s) over and over. Um I'm a huge believer in

[11:26](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=686s) using fewer dependencies and writing

[11:28](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=688s) more code yourself. So I really like the

[11:30](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=690s) agent revolution for for that element of

[11:34](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=694s) it. Um but in German we have this word

[11:36](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=696s) called vilvs which basically means

[11:38](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=698s) uncontrolled growth and uncontrolled

[11:41](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=701s) growth in software that is supposed to

[11:43](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=703s) work together can have a lot of really

[11:45](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=705s) negative consequences. Um, you might

[11:48](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=708s) have seen a blog post that was going

[11:49](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=709s) around recently about a tar archive that

[11:52](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=712s) is has been crafted in a way that

[11:54](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=714s) different tar implementations read it in

[11:57](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=717s) different ways. And um I think this is a

[12:00](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=720s) bit of a problem now. Um we for us to

[12:04](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=724s) work together we we really want to have

[12:06](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=726s) standards. We want to have uh common

[12:08](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=728s) specifications. We want to have common

[12:09](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=729s) file formats. And we now can basically

[12:12](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=732s) make an age and implement any format we

[12:14](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=734s) want. But there are going to be these

[12:16](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=736s) differences and what really makes it

[12:19](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=739s) hard for us to agree on standards and

[12:21](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=741s) what what makes us work together on

[12:23](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=743s) something often is not a technical

[12:25](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=745s) challenge as much as it is a problem of

[12:27](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=747s) how do people agree on what is supposed

[12:29](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=749s) to be in this file format and how is it

[12:30](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=750s) supposed to be implemented and how is it

[12:32](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=752s) supposed to be interpreted because there

[12:34](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=754s) can be multiple interpretations of it.

[12:36](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=756s) Um and I really think that these open

[12:37](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=757s) protocols and file formats are really

[12:39](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=759s) important aspect. Um, you can imagine

[12:41](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=761s) there is a future where we all have our

[12:43](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=763s) own little Photoshop clones, but we'll

[12:44](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=764s) no longer be able to send file formats

[12:46](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=766s) to each other because we have diverged

[12:49](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=769s) too much. Um, and this really comes down

[12:52](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=772s) to this part that collaboration between

[12:53](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=773s) humans is as hard as it has ever been.

[12:56](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=776s) And this is slowing us in a way down,

[12:59](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=779s) right? Um, and I think it's it's

[13:02](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=782s) important to sometimes resist this

[13:03](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=783s) temptation of just having the agent

[13:06](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=786s) solve the problem and just taking a step

[13:08](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=788s) back and figuring out if this is maybe

[13:09](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=789s) one of those problems where we should be

[13:11](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=791s) working together with other people. Um,

[13:13](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=793s) it is for me coming from an open source

[13:15](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=795s) background fascinating to see how little

[13:18](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=798s) actual human collaboration is happening

[13:20](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=800s) in open source projects now and how many

[13:22](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=802s) more projects end up with gazillions of

[13:24](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=804s) forks because it's just easier to have a

[13:27](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=807s) fork happen than to try to upstream

[13:30](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=810s) changes.

[13:31](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=811s) Um, so I want to make a very strong

[13:33](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=813s) argument for uh building software that

[13:36](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=816s) strives towards excellence. And I

[13:38](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=818s) understand that this is hard. Um, we

[13:40](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=820s) have, I think, seen a pretty big

[13:42](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=822s) explosion recently of verified software.

[13:44](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=824s) Um, it's also very clear that this is in

[13:46](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=826s) itself hard. The the the technology

[13:48](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=828s) stack is not right there yet where this

[13:50](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=830s) works. But I think it is one of those

[13:52](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=832s) areas where it's really worth pushing

[13:53](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=833s) towards and seeing if this is maybe

[13:55](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=835s) something that can help us over time

[13:57](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=837s) creating more more stable software. Um,

[14:01](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=841s) I really am very happy with seeing so

[14:04](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=844s) many people wanting to build

[14:05](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=845s) fundamentally faster and more memory

[14:07](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=847s) efficient software. I think is a great

[14:09](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=849s) development. Um, for years I was very

[14:12](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=852s) frustrated with um, how little my RAM

[14:15](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=855s) usage actually goes to things that I

[14:16](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=856s) think are worthwhile and now there's a

[14:19](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=859s) significant trend of people trying to

[14:21](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=861s) rebuild things in a native language

[14:23](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=863s) rather than for instance just building

[14:24](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=864s) another electron wrapper. Um, so all of

[14:26](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=866s) those things are really cool

[14:28](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=868s) developments. Um, but they are in many

[14:30](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=870s) ways still building up on technology we

[14:32](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=872s) have created before times. Um, I really

[14:34](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=874s) like Rust. I like that there is now a

[14:37](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=877s) trend towards building memory safe

[14:38](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=878s) software. I think you've probably all

[14:40](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=880s) been exposed to what happens with um

[14:44](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=884s) yeah good models finding security

[14:46](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=886s) issues. So there's a strong argument

[14:48](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=888s) towards that. Um and it it now has also

[14:51](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=891s) led to people that would never have

[14:52](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=892s) picked that language before to actually

[14:54](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=894s) give it a try because it delivers some

[14:56](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=896s) value that now can in quote come for

[14:58](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=898s) free. Um

[15:01](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=901s) on the last part I want to talk a little

[15:03](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=903s) bit about maybe there is something where

[15:05](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=905s) harness can do something and this is

[15:06](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=906s) less so much for me to say hey here's a

[15:09](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=909s) thing that a path that we are on is to

[15:11](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=911s) give you some idea of maybe where some

[15:13](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=913s) of the challenges are as we're pushing

[15:15](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=915s) this task to be much more longunning. Um

[15:18](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=918s) the first one is if if if you have a

[15:20](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=920s) task that only takes two minutes to run,

[15:22](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=922s) you're kind of willing to babysit it and

[15:24](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=924s) if it breaks and uh it it ends early or

[15:28](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=928s) it doesn't run to completion or you have

[15:29](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=929s) to restart the agent to just restart it

[15:32](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=932s) manually and tell it to continue, right?

[15:34](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=934s) So it's like we have we have largely

[15:35](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=935s) been working in environment for quite a

[15:37](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=937s) while where that was acceptable. If you

[15:40](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=940s) now have automated agents running on

[15:43](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=943s) thousands of issues overnight, you want

[15:45](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=945s) to have an agent actually be able to

[15:47](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=947s) restore itself. And so we're pretty big

[15:50](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=950s) believers on this concept of durable

[15:51](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=951s) agents. Also durable agents that create

[15:53](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=953s) durable workflows where they orchestrate

[15:55](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=955s) themselves in a way where you can start

[15:57](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=957s) it, stop it, you can suspend it, you can

[15:59](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=959s) bring it back. And this not just because

[16:01](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=961s) we have this longer running tasks but

[16:03](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=963s) also because there's a lot of

[16:04](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=964s) inefficiency in what we're doing and um

[16:07](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=967s) we are all compute constrainted uh we

[16:10](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=970s) are all uh constrainted in terms of the

[16:13](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=973s) cost of inference and being able to be a

[16:15](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=975s) little bit more intelligent about how

[16:16](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=976s) we're doing this. I think it's really

[16:18](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=978s) interesting and I wish more people would

[16:19](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=979s) be pushing towards that. For instance,

[16:21](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=981s) if you pay raw token cost, you get a

[16:23](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=983s) pretty significant discount on flex

[16:24](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=984s) scheduling. What that means that maybe

[16:26](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=986s) for minutes no token is coming, right?

[16:28](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=988s) And so then you want to suspend your

[16:30](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=990s) agent, you want to suspend also your

[16:31](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=991s) sandbox and actually not waste the other

[16:35](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=995s) resources that also expensive. So this

[16:37](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=997s) is one part where I do think beyond the

[16:40](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1000s) quality of the models because the models

[16:42](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1002s) are getting so good now, we might want

[16:43](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1003s) to rethink a little bit of how we are

[16:46](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1006s) using these uh resources intelligently.

[16:49](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1009s) And the second thing is um you probably

[16:53](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1013s) know that when when when pi came out

[16:57](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1017s) there was a pretty big um motivation to

[17:00](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1020s) just say like bash is everything that

[17:01](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1021s) you have to run and this is still

[17:02](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1022s) largely what we believe. Um but now we

[17:06](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1026s) also see that there is um an emergence

[17:09](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1029s) of um desire to orchestrate sub agents,

[17:12](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1032s) a desire to use models which are not

[17:15](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1035s) LLMs like decision models or or

[17:17](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1037s) classifier models like Jeff. And in

[17:20](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1040s) those cases you need to start composing

[17:22](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1042s) workflows. Um and um this I think

[17:25](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1045s) originally came from the folks from

[17:27](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1047s) Cloudflare say like in in instead of

[17:30](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1050s) having thousands of tools being put into

[17:33](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1053s) the code um into the context, what if we

[17:36](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1056s) just give the agent in addition to

[17:38](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1058s) JavaScript in addition to bash

[17:40](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1060s) JavaScript to run and have all the tool

[17:42](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1062s) calls that the agent would natively do

[17:44](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1064s) happen via JavaScript then he can

[17:46](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1066s) orchestrate them better. And this has

[17:48](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1068s) gone from a curiosity I think in many

[17:50](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1070s) ways to something that is fundamentally

[17:52](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1072s) shockingly useful. And this means that

[17:55](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1075s) now the harness in many cases and this

[17:57](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1077s) is definitely the case already in codeex

[17:58](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1078s) uh you can do it in pine and many other

[18:00](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1080s) harnesses at this point you can have the

[18:02](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1082s) harness orchestrate very large

[18:03](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1083s) invocations of tool calls uh without

[18:06](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1086s) having to go through the inefficient

[18:08](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1088s) context and this does require a little

[18:10](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1090s) bit of a rethinking of how you're doing

[18:12](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1092s) things. Um, and it also allows you to to

[18:15](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1095s) use classifier models. And I think this

[18:16](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1096s) is the other big part that really

[18:19](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1099s) changed how I was looking at how far I

[18:21](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1101s) can push certain technology because

[18:23](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1103s) you're not being penalized for not

[18:26](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1106s) having an active KB cache. Um, but

[18:28](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1108s) they're also very cheap and very fast

[18:31](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1111s) and they allow you now to take certain

[18:33](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1113s) problems that previously were just too

[18:35](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1115s) expensive or too slow to do to have a

[18:37](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1117s) decision model do this. And the way I

[18:40](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1120s) think you should be thinking on this is

[18:42](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1122s) that when you have code mode, what the

[18:44](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1124s) harness can do is it can create a little

[18:46](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1126s) workflow that can have decision points

[18:48](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1128s) along the way where if you for instance

[18:50](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1130s) have to crunch through 3,000 incoming

[18:53](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1133s) customer support requests and you have

[18:55](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1135s) to make decisions along the way. If this

[18:56](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1136s) is being sent towards having an agent

[18:59](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1139s) work on it towards requiring more

[19:01](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1141s) feedback from a customer, you can have

[19:02](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1142s) the agent create basically an ondemand

[19:05](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1145s) workflow and then for every single if

[19:07](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1147s) condition that it's doing, it's just

[19:08](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1148s) going through Jeff and then you can

[19:10](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1150s) crunch through thousands of issues for

[19:12](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1152s) very little time in no time in your

[19:14](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1154s) coding agent where previously that would

[19:15](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1155s) have taken you hours. Um so with this um

[19:20](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1160s) I just want to leave this idea now that

[19:23](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1163s) we can build everything maybe we should

[19:25](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1165s) not um but we should really I think push

[19:28](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1168s) towards much more enjoyable and um in

[19:32](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1172s) many ways much more ambitious software

[19:34](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1174s) than we have been doing before. Thank

[19:36](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1176s) you.
