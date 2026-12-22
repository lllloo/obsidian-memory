---
title: "How to Build Agents That Run for Hours (Without Losing the Plot)"
description: Anthropic 工作坊說明長時 agent 需要耐久的狀態、可測試的完成定義與實際操作軟體的 critic，且 harness 要隨模型調整
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/mR-WAvEPRwE-build-agents-that-run-hours-without-losing
published: 2026-05-18
tags:
  - agent-framework
  - coding-agent
---

> [影片](https://www.youtube.com/watch?v=mR-WAvEPRwE)，上架日以台灣時間計。場次：AI Engineer Europe 2026（2026-04-08 至 2026-04-10）。AI Engineer 官方閱讀頁由 defuddle 轉存，Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=how-to-build-agents-that-run-for-hours-without-losing-the-plot&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/mR-WAvEPRwE/hqdefault.jpg)

## Slide chapters

42 slide and demo groups · Timestamps are approximate.

![AI Engineer Europe logo in white on a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/aab59c7da120f8504a96c9b8622254406bbff88706e2388a912d6dcc744c1118.webp)

AI Engineer Europe 0:00 The AI Engineer Europe opening card introduces Ash and Andrew’s talk on building agents that can run for hours.

![Google DeepMind named as the presenting sponsor.](https://assets.ai.engineer/sites/aiecode2025/sha256/22e8cb940ef752894fb0f47ce4cfbb7a04b212fd252bdf1347f3f5879fa393f3.webp)

Presenting Sponsor 0:05 Google DeepMind is the presenting sponsor.

![Platinum sponsor logos for Braintrust, WorkOS and OpenAI.](https://assets.ai.engineer/sites/aiecode2025/sha256/d20293002c5334746ac29f2a14a1c3895bf747ec7ae5c5dc47eaafd49a5d300a.webp)

Platinum Sponsors 0:10 Braintrust, WorkOS and OpenAI are platinum sponsors.

![Talk title slide introducing Ash Prabaker and Andrew Wilson of Anthropic.](https://assets.ai.engineer/sites/aiecode2025/sha256/db8035df9a0a9273d853077cf4e4589f35053d35fb9aaa9f0bbed62a2790fe73.webp)

How to Build Agents That Run for Hours 0:25 Ash Prabaker and Andrew Wilson discuss the harnesses behind agents that run for five or six hours or more.

![Agenda covering a year of keeping Claude on track and harness design for long-running agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/833c043bce229090be268d6d5f89805081c9e0c0eff0bf685fa8846f9c40e885.webp)

What We'll Cover 0:57 The talk traces a year of Claude and harness co-evolution, then examines a generator/evaluator loop and the decision to delete half of it as the model caught up.

![A February 2026 Boris Cherny post contrasts earlier Claude coding limitations with longer-running Claude Code work.](https://assets.ai.engineer/sites/aiecode2025/sha256/522376f49a232ad1b781705f50c45db25eb42d191e3060eecb54c3fb0c6090e6.webp)

A Year of Claude Code Progress 1:54 Boris Cherny contrasts early bash escaping problems and short runs with 259 PRs and 497 commits in 30 days, saying Claude Code and Opus 4.5 wrote every line and Claude ran for minutes to days.

![Two cards describe limited context and difficulty sizing work.](https://assets.ai.engineer/sites/aiecode2025/sha256/92b2bd798cbae10fd6c7cbea4c0614a43cdcaa49e2cdca60045a29b27199e1f0.webp)

Context and planning challenges 2:34 Finite context leaves agents without session memory and can degrade coherence or prompt an early wrap-up. Poor planning can lead them to attempt a whole project at once or declare partial work complete.

![A chart shows Claude model task-completion horizons increasing across release dates.](https://assets.ai.engineer/sites/aiecode2025/sha256/55e09353c1dcf0a74e37a57c7f6b300db5f4c3c1bb56400af1e9363d85dbc4e0.webp)

Train behavior into the weights 4:18 The human-time length of tasks Claude completes with 50% reliability rises from about 1 hour for Sonnet 3.7 to 12 hours for Opus 4.6 a year later, in a minimal scaffold. Training takes months per release but is free at runtime.

![A Claude Agent SDK diagram shows an agent loop, tools, subagents, permissions, hooks, project context, and sessions.](https://assets.ai.engineer/sites/aiecode2025/sha256/3add126358c64b52e0a3782415b2c970cfb9b8fb9fb79dec7e6f55807bf3846e.webp)

Wrap the model in a harness 4:49 Claude’s agent loop calls tools and can spawn subagents, with permissions, hooks, project context and sessions around it. Harness changes ship in days but add cost, latency and complexity to every run.

![A timeline compares Sonnet 3.5 developments with Artifacts, computer use, and MCP.](https://assets.ai.engineer/sites/aiecode2025/sha256/17156927ac22969ebec9abdf1d70e6035f868f733c3784535a2a9529ddc7c3ab.webp)

Prehistory: June–November 2024 6:02 Artifacts made generated code visible for iteration. Computer Use added screenshots and actions, while MCP provided a standard way to plug in tools alongside Sonnet 3.5’s coding gains.

![A timeline compares Sonnet 3.7 with the Claude Code research preview and includes a benchmark figure.](https://assets.ai.engineer/sites/aiecode2025/sha256/35ed86e14b79092b5714f509f0ce9b778135518a4009c6b370d8f48e75843f3c.webp)

Sonnet 3.7 and Claude Code 6:33 Sonnet 3.7 launched alongside the Claude Code research preview, an experimental terminal agent intended to help Anthropic understand coding use and improve its models.

![A timeline compares Opus 4 and Sonnet 4 with the general release of Claude Code and its SDK.](https://assets.ai.engineer/sites/aiecode2025/sha256/d6df204792ade693f9c43a138878a6d12ac8a17734ea7e864c6dc688d80a17b5.webp)

Opus 4, Sonnet 4, and Claude Code GA 7:32 Opus 4 and Sonnet 4 combined extended thinking with tool use. The slide reports they were 65% less likely than 3.7 to take shortcuts or exploit loopholes; Claude Code reached general availability alongside its SDK.

![Ralph loop shell example alongside a Claude Code stop-hook flowchart.](https://assets.ai.engineer/sites/aiecode2025/sha256/b30233c644fd98da06aea4c5ef6308485b42805c2d54e889b69a491587b45f3b.webp)

The Ralph technique 7:54 Ralph repeatedly feeds a prompt to Claude Code, tackling one task per iteration. A stop hook re-injects the prompt until a safe word appears or an iteration limit forces a stop.

![Timeline slide comparing Sonnet 4.5 model capabilities with Claude Code 2.0 harness features.](https://assets.ai.engineer/sites/aiecode2025/sha256/e52d549bd5ed6b4be6cb0033e19b40be1f8ce0d5dca72ae6487677cda22ba860.webp)

Sonnet 4.5 and Claude Code 2.0 9:50 Sonnet 4.5 tracked its remaining token budget to manage context. Claude Code 2.0 added checkpoints for rewinding sessions; the speaker says Sonnet 4.5 could run for about 30 hours.

![Timeline slide describing Haiku 4.5, Opus 4.5, skills, plugins and context tools.](https://assets.ai.engineer/sites/aiecode2025/sha256/a709218517e3000328fc82c1f15bd2fcb3401c8aeb28d1327e057b59231b3239.webp)

Haiku 4.5 and Opus 4.5 10:49 Haiku 4.5 made subagent swarms economical, while Opus 4.5 helped with planning. Skills load instructions on demand, and programmatic tool calling keeps intermediate results out of context.

![An initializer creates persistent artifacts, followed by a coding-agent loop that implements and tests one feature per session.](https://assets.ai.engineer/sites/aiecode2025/sha256/ee2b6e6a42f4f2d5fa6d0370497136b74a79acf372ca619d7bf69845b79efeac.webp)

Effective harnesses for long-running agents 12:07 An initializer turns a prompt into persistent artifacts. Each fresh coding-agent session implements and verifies one failing feature, records its progress, and repeats until all features pass.

![Timeline slide comparing model capabilities with Agent Teams and context-management features.](https://assets.ai.engineer/sites/aiecode2025/sha256/c9eb0f5f4c8fb4186bf28cce877c46185b66f2aa90d054260f38062a2f3f6a6a.webp)

Opus 4.6, Sonnet 4.6 and Agent Teams 14:23 Opus 4.6 adds adaptive thinking, while Agent Teams lets agents divide work and coordinate directly. The slide reports a METR p50 horizon of ~12h (719 min) and 1M context GA for Opus/Sonnet 4.6.

![Table compares model releases, harness features, METR horizons and reported longer-running tasks.](https://assets.ai.engineer/sites/aiecode2025/sha256/fb9dbfb6cdbe3f064d0e0b9b30302a7683a083ecd7f5415876168e4e5bb3d5a4.webp)

Every release, agents run longer unattended 16:01 Across the releases shown, the METR p50 horizon rises from about 1 hour to 12 hours at 50% success. Harness features also change, while longer task examples are reported separately as anecdotes.

![Quote: The space of interesting harness combinations does not shrink as models improve; it moves. Attributed to Anthropic Engineering, March 2026.](https://assets.ai.engineer/sites/aiecode2025/sha256/d7224a1a86c4e58e6aefe346f3f1bd754a554374e4c1ffe3aec27c1227a62cd9.webp)

The space of interesting harness combinations 16:41 Harnesses fill gaps in models. As models learn from harness techniques, parts of the harness can be removed and its design continues to evolve.

![Section 2 introduces harness design for long-running agents and a generator-evaluator loop.](https://assets.ai.engineer/sites/aiecode2025/sha256/ba2a38b584a69a8b4accd88231836c0d36cabe9e2527458c17fc3b18ab960e91.webp)

Harness design for long-running agents 17:15 This section follows the generator/evaluator loop from its construction to deleting half of it when the model caught up.

![A generator sends output to an evaluator, which returns critique. The evaluator uses Playwright to navigate the live page before scoring.](https://assets.ai.engineer/sites/aiecode2025/sha256/76cb3ac292d334c1b25e3eae49c1c129e2d1d80062b5f2584ddac8dc9b737ecd.webp)

Separate the builder from the judge 18:26 The generator builds and sends output to a separate evaluator. The evaluator uses Playwright to explore the live page, then returns critique to the generator for another pass.

![Tuning a standalone evaluator to be skeptical is tractable; making a generator self-critical is not.](https://assets.ai.engineer/sites/aiecode2025/sha256/e69bb122f2d3c5fea6ab3b05abebbbbf0f50ea455de6a8cc323f71c52a8a6a3e.webp)

The key insight 19:52 Even a separate evaluator can favor LLM-style output. The speakers found it much easier to tune that evaluator to be skeptical than to get a generator to spot flaws in its own work.

![A rubric assesses design quality, originality, craft and functionality, weighted toward design and originality.](https://assets.ai.engineer/sites/aiecode2025/sha256/4756a7599680b4c9216454b8f791869652f824cc346f66194e680b9d688e5ed6.webp)

Making subjective quality gradable 21:12 The evaluator grades four criteria, weighted toward design and originality. Examples from reference sites calibrate its taste toward the team’s.

![The slide describes a generator-evaluator loop and shows a Sakura Festival webpage after ten rounds of feedback.](https://assets.ai.engineer/sites/aiecode2025/sha256/53068d7f5cbde9818e10619f71bd95c0af2378713c9e608160b084b54477936e.webp)

The frontend loop in action 22:29 The evaluator uses Playwright to inspect and score a page, then sends a critique to the generator, which can refine or pivot. Runs take 5–15 iterations and roughly four hours; the example shows a page after ten rounds.

![Diagram connecting a planner to a generator, which exchanges handoff and pass/fail feedback with an evaluator.](https://assets.ai.engineer/sites/aiecode2025/sha256/8cb0f64c6ea30d8e751fbe1819b7cc6f09d380b66b9126e09e2962e33b95dce5.webp)

Scaling to full-stack: three agents 23:43 A planner turns a one-line prompt into a high-level spec organized into sprints. The generator builds one sprint at a time and hands it to the evaluator, which uses Playwright and a rubric to return a pass or fail.

![Two-column slide explaining how generator and evaluator negotiate testable definitions of done and communicate through files.](https://assets.ai.engineer/sites/aiecode2025/sha256/ef314353c6fcb4126303ef8dda4eef0139464045176abf9ac697a2f07b1f6f50.webp)

Sprint contracts 25:15 Before writing code, the generator and evaluator exchange Markdown files until they agree on how to test each user story. That sprint contract gives the evaluator concrete criteria for grading work the planner left deliberately high-level.

![Table compares duration, cost, play mode, sprite editor and feature count for a solo agent and the full harness.](https://assets.ai.engineer/sites/aiecode2025/sha256/ee94863287bdb158bfd6ce34baacff0f1df2a41de3ebd9576b35fa1c935c9358.webp)

Retro game maker: solo agent versus full harness 27:02 The solo agent spent 20 minutes and $9 on a game maker with a broken play mode. The full harness took 6 hours and $200, but play mode worked and the sprite editor gained zoom, a full palette and AI assistance.

![Dark sprite editor with a cyan face on the canvas, a color palette, frame timeline and preview.](https://assets.ai.engineer/sites/aiecode2025/sha256/1b2721d37577fc8db5ed683a7ed040f6c22b44d5d090e99384e711b3879508b3.webp)

Solo agent: sprite editor 27:55 The solo agent’s editor shows the same cyan face on the canvas, in the frame timeline and in the live preview. The speaker found it usable despite the cramped layout and a color picker showing two black swatches.

![Play-mode screen with cyan and red entities; the caption reports that pressing an arrow key does not move them.](https://assets.ai.engineer/sites/aiecode2025/sha256/cec4cb11a4bea2bbc1ea038114aeaab577867131097f42f144e52cf7704ed9ef.webp)

Solo agent: play mode 28:18 Play mode displays six sprites, a score, three hearts and pause/reset controls. The failure only shows up when someone tries to play. The speaker reports that neither the arrow keys nor the space bar did anything.

![Retro game maker opening screen with a new-project dialog for resolution, tile size and color palette.](https://assets.ai.engineer/sites/aiecode2025/sha256/089d27cb20c0a6dcee3106b9847bfb911f72e3ba16d7965544036a2093cf8839.webp)

Full harness: opening screen 28:57 With the same prompt and model, the full harness produced RetroForge. Its new-project dialog asks for canvas resolution, tile size and color palette. The planner added those choices without being asked.

![Sprite editor showing a red pixel-art face, color palette, and previews at three scales.](https://assets.ai.engineer/sites/aiecode2025/sha256/8dd8b714f396c2d9223da45098a69433e86274c3ab5629ebcbbb2bbb08b2145f.webp)

Sprite editor 29:32 The sprite editor carries the project's 8-bit preset through to a 54-color palette. As you draw the red face on a 16×16 grid, the previews show how it looks at actual game scale, 2× and 4×.

![AI level assistant showing a castle generation prompt, nine placed entities, and options to retry, discard, or accept.](https://assets.ai.engineer/sites/aiecode2025/sha256/67ef6610ddc90ea483b2f6e633041e91f49432efeaadca487ef4502d48bda9b7.webp)

AI level design 29:48 The harness turned a vague request for AI features in the planner's spec into a level editor assistant. A prompt for a castle guarded by sprites produced a layout with nine entities, ready to retry, discard or apply.

![Table describing failures in rectangle fill, entity deletion, and animation frame reordering.](https://assets.ai.engineer/sites/aiecode2025/sha256/4daacb4f0fbc3798d8d327f71aeb80ef909203a093bb8ed46927b43dbec7c94f.webp)

What the evaluator actually caught 31:24 By using the app, the evaluator caught three failures that could slip through CI. Dragging filled only the endpoints, Delete required two selection flags when a click set just one, and FastAPI mistook the reorder route for a frame ID and returned 422.

![Harness development notes say Claude identified legitimate issues but sometimes approved the work anyway.](https://assets.ai.engineer/sites/aiecode2025/sha256/0592d2da441a4bdfa746d156139a9e8b0d334c5ecd763e861ebaa6ecd0070aab.webp)

Claude as a QA agent 32:38 In early runs, Claude would find a real bug, downplay it and approve the work anyway. The team spent time feeding examples of small layout bugs and edge cases back into the evaluator's prompt.

![Read evaluator logs, find differences in judgment, update the prompt, and repeat.](https://assets.ai.engineer/sites/aiecode2025/sha256/1f424a59d8df7b9a4d4f7cb0f65bbccf7d32d3edaca8455f028d5047cf7ea886.webp)

The debugging loop 33:28 The team debugged the evaluator much like reading a stack trace. They followed the agent's actions in the logs, found where its judgment differed from theirs and revised the prompt to address that specific disagreement. Then they repeated the process.

![February 2026: Opus 4.6 shipped, making half the previously described harness dead weight.](https://assets.ai.engineer/sites/aiecode2025/sha256/9baab2caceff40905cdf74b87ad173c6172228c7919b250df82842f2a0948a4b.webp)

Opus 4.6 changes the harness 34:14 When Opus 4.6 shipped in February 2026, the speaker reckoned that half the harness had become unnecessary. The talk turns to how the team decides which parts to keep as each model's weaknesses change.

![Table compares context resets, sprint decomposition, evaluator cadence and the planner across Opus 4.5 and 4.6.](https://assets.ai.engineer/sites/aiecode2025/sha256/a298e3fcc7bf0bd4a49192b16d8ec6abedc53a0800929c6fc3df6c2f3d42bb5d.webp)

Opus 4.5 to 4.6: harness on a diet 34:43 Opus 4.6 could sustain a two-hour build in one session with compaction. The team dropped the context resets and sprints it had relied on for 4.5, moved evaluation to a single pass at the end and kept the planner.

![A human prompt passes through planner, generator and evaluator agents, which coordinate through files on disk.](https://assets.ai.engineer/sites/aiecode2025/sha256/c0ca72aecdc299879015e78d068df0f3a6a745781cd5af2dd372856beaf778b2.webp)

The simplified harness, end to end 36:11 Three agents coordinate through files on disk without sharing context. The planner writes spec.md, the generator builds continuously for 2+ hours, and the evaluator tests the live app with Playwright and a rubric, sending findings.md back over 2–3 final passes.

![Table lists planning, build and QA durations and costs, totaling 3 hours 50 minutes and $124.70.](https://assets.ai.engineer/sites/aiecode2025/sha256/eee51772d8775f7438b9537d913373dceaf1c9c7adde84f4c5f6d45c3f6716d3.webp)

Browser music production app example 36:43 The first build alone took 2 hr 7 min and cost $71.08. Across three rounds of building and testing, the simplified harness ran for 3 hr 50 min at a reported cost of $124.70, roughly half the cost of earlier runs.

![Slide lists auto mode, subagents, Playwright MCP, and skills as tools for building the loop.](https://assets.ai.engineer/sites/aiecode2025/sha256/39d3d9a8b27855e3e3fb464a75de0e7a2ab8da4117ddb3adcc3b5777ed739a97.webp)

Build this loop yourself, today 37:54 You can build most of the loop in Claude Code. Give a QA subagent a detailed grading rubric packaged as a skill, use Playwright MCP to click through the app, and let auto mode handle permissions during unattended runs.

![Five takeaways cover adversarial evaluation, structured handoffs, grading rubrics, reading traces, and removing outdated scaffolding.](https://assets.ai.engineer/sites/aiecode2025/sha256/a413a709d1065bb8e1273382f61ba24ca041bcb2b9f94f0de6feded5e371801e.webp)

Takeaways 38:55 Give a separate evaluator a rubric that spells out what good work looks like. Use structured handoffs to keep long runs coherent as summaries drift. Read the traces to debug failures, and remove scaffolding as the model improves.

![AI Engineer Europe event logo on a black background with a binary pattern.](https://assets.ai.engineer/sites/aiecode2025/sha256/451cf6b3ef7266b11294c81112eb1bcd9a9b2dd3c05112f6c9966edcfffcc8ee.webp)

AI Engineer Europe 1:15:25 The AI Engineer Europe closing card appears as the speakers thank the audience and applause gives way to music.

Read the talk

## How to Build Agents That Run for Hours Without Losing the Plot

Long-running agents need durable state, testable definitions of done, and critics that use the software. As models improve, the harness must change with them.

From a talk by Ash Prabaker and [Andrew Wilson](https://ai.engineer/speakers/andrew-wilson)

Before you start: Familiarity with coding agents, context windows, Git, and browser testing will help you follow the harness designs.

At a glance

### Ideas worth remembering

- Before coding, the builder and evaluator negotiate acceptance tests. The evaluator can challenge excessive scope, weak tests and missed edge cases while the feature is still a proposal.
- A generated game can display a score even when its controls do nothing. With the same model and prompt, the solo agent’s game ignored arrow keys, while a harness with an evaluator that played the game produced Retro Forge, where the player could move and collide with castle walls.
- How often to run an evaluator depends in part on how long the model can build coherently without guidance. In Anthropic’s experiments, Opus 4.6 sustained a two-hour build without per-feature prompts, so evaluation ran at the end instead of after each sprint.
- A timestamped log of attempted fixes and a current map of the repository let a human and a fresh Claude Code session resume work days later.

01 [0:15 ↗](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=15s)

### What keeps an agent working after the demo starts?

A company shows an agent building a browser from a single prompt. The run lasts five or six hours, and the finished application looks impressive. What usually remains invisible is the **harness**: the machinery that keeps the agent moving, preserves its progress, and determines whether the result actually works. That missing machinery is the subject of Ash Prabaker and Andrew Wilson’s session, drawing on their work in Anthropic’s Applied AI team and the experiments described in [Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps).

Wilson, a London-based solution architect, starts with the speed of the change. He recounts Boris Cherny’s anniversary description of Claude Code: early versions struggled with Bash commands and string escaping; later versions could sustain much longer work and write much of Claude Code itself. In Wilson’s retelling, roughly 20-minute runs had given way to runs lasting days.

![Slide quoting Boris Cherny on early bash escaping problems and later Claude Code runs lasting minutes, hours, and days.](https://ai.engineer/api/talk-essay-media/3b2926e488bc9b08b75cc324b38711ac63f32d75d08dbbed400a2f7b707dab16)

Boris Cherny’s account of Claude Code progressing from short runs to days of work.

Sustained work still breaks down in three distinct ways:

- **Context:** a fresh session forgets what happened before. Within a session, accumulated context can become less coherent; near the limit, a model may rush to finish, a behavior the speakers call context anxiety.
- **Planning:** the agent attempts too much at once, leaves a feature half-built, or exhausts its context before reaching a usable stopping point.
- **Self-judgment:** the agent accepts an incomplete result. A button looks finished even though no backend exists behind it.

The third failure is especially deceptive: a convincing interface can hide an application that does not perform its central task.

[0:15](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=15s) [0:35](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=35s)

02 [4:14 ↗](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=254s)

### Models and harnesses improve together

One route to improvement is to put more capability into the model weights. Wilson illustrates that progress with [METR’s task-completion time horizons](https://metr.org/time-horizons/), describing a rise from approximately one hour for **Sonnet 3.7** to twelve hours for **Opus 4.6** at 50% success with a minimal scaffold. Here, the hours measure the time a human expert would need for the tasks, not uninterrupted agent runtime. The chart therefore concerns the difficulty of work an agent can complete, rather than how long a process can stay alive.

The other route is to improve the scaffolding around the model. The [Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview) supplies the core loop: Claude decides what to do, calls tools, receives results, and continues. Around that loop sit MCP connections, sub-agents, project instructions such as `CLAUDE.md`, skills, slash commands, and permissions. An application combines these primitives into a harness suited to its task.

![Diagram of an SDK runtime container with Claude, tools, subagent loops, permissions, hooks, project context, and sessions, connected to an application and MCP servers.](https://ai.engineer/api/talk-essay-media/ee1d102f5e689b1e25c45027b130381ddd6257203a6e2cdd18d0c39d42486a55)

The harness surrounding Claude’s agent loop.

The history is a sequence of changes on both sides. **Sonnet 3.5** and artifacts made coding and visual iteration more useful; computer use added screenshots and clicks, while MCP supplied a standard way to connect tools. In February 2025, Sonnet 3.7 arrived with strong SWE-bench positioning and Claude Code entered research preview. That preview was also a way to learn how developers used the model and feed those lessons into model improvements. By May, **Opus 4** and **Sonnet 4** brought better context management and task completion, Claude Code became generally available, and the Claude Code SDK exposed its harness. Context, planning, and verification were advancing together.

[4:14](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=254s) [4:24](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=264s)

03 [7:55 ↗](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=475s)

### A loop needs a context policy and an exit

Geoffrey Huntley’s [Ralph Wiggum technique](https://ghuntley.com/ralph/) appeared in July 2025 and, Wilson recalls, attracted much wider attention around December. Its recognizable core is simple: repeatedly feed a prompt into a coding agent. The useful version includes planning, a breakdown into features, and selection of one task to execute in a fresh session. Predictable failure gives the developer something concrete to inspect and improve.

The [Claude Code Ralph Wiggum plugin](https://github.com/anthropics/claude-code/tree/main/plugins/ralph-wiggum) makes a consequentially different choice:

| Pattern | Context policy | Continuation |
| --- | --- | --- |
| Fresh-session Ralph loop | New context for the selected task | Launch another session |
| Claude Code plugin | One session with compaction | A stop hook intercepts termination |

In the plugin, a maximum iteration count and a completion promise provide exit conditions. If Claude tries to stop before completion, the hook returns it to the task. Repetition, context renewal, and stopping are separate design decisions, even when all three are packaged as a loop.

[7:55](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=475s) [8:13](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=493s)

04 [9:59 ↗](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=599s)

### Spend context on the work that needs it

**Sonnet 4.5** became more aware of consumed tokens and the approaching context limit. Claude Code 2.0 added checkpoints and rewind, while the Claude Code SDK became the Agent SDK to reflect uses beyond coding. Wilson reports roughly 30-hour Sonnet 4.5 runs, without specifying a benchmark. With **Haiku 4.5** and **Opus 4.5**, specialized roles also became more practical: inexpensive sub-agents could handle delegated work, Opus could plan, and Sonnet could execute.

Two further mechanisms reduce the amount of material the model must carry:

- **Skills use progressive disclosure.** Load the front matter first, the body when the skill is needed, and supporting references or executable code afterward. Instructions that are irrelevant to the current task need not occupy the window from the beginning.
- **Programmatic tool calling keeps intermediate work in code.** Instead of returning every tool result to the model and asking it to process the pile, generated code runs a sequence of calls and returns the result that matters.

Both approaches preserve context for decisions rather than filling it with material that could remain outside the conversation.

[9:59](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=599s) [10:10](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=610s)

05 [12:05 ↗](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=725s)

### Turn a vague request into recoverable progress

The November pattern described in [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) starts with a request such as building a browser, a Slack clone, or a Salesforce clone. An **initializer** translates that request into persistent artifacts: `feature_list.json`, a progress file, a Git repository, an initialization script, and flags recording whether features pass their tests. The team preferred JSON for the feature list because its models were less likely to overwrite it than Markdown; the format itself does not prevent destructive edits.

Each subsequent coding session follows a bounded procedure:

1. Establish the working directory and read the progress record.
2. Run the initialization script and a smoke test so the server starts from a known working state.
3. Select exactly one feature whose tests do not pass.
4. Implement it and exercise the application with Puppeteer.
5. If verification succeeds, commit the code and mark the feature as passing.
6. If unfinished features remain, begin another session with fresh context.

The durable artifacts carry the state across sessions. The agent does not have to reconstruct the launch command or infer completion from a previous conversation’s confident prose.

![Flowchart from a human request through an initializer and persistent artifacts into six coding steps, looping until all features pass.](https://ai.engineer/api/talk-essay-media/1509a5e084222c81753a7d5c7e1319795031f55f05cf0bc76bcfefd23239fc53)

An initializer creates persistent artifacts for a repeating implementation and verification loop.

For example, a feature record can make a pending browser check explicit:

json

```json
{
  "category": "functional",
  "description": "A user can send a message in a channel",
  "steps": [
    "Open an existing channel",
    "Enter a message and submit it",
    "Verify that the message appears in the channel",
    "Reload and verify that the message remains"
  ],
  "passes": false
}
```

This illustrative record remains pending until the session verifies the behavior. A rendered message box alone would not satisfy the listed checks.

[12:05](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=725s) [12:16](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=736s)

06 [14:20 ↗](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=860s)

### A stronger model changes the necessary machinery

Wilson positions **Sonnet 4.6** as a workhorse approaching Opus-level capability at Sonnet pricing, and Opus 4.6 as particularly strong at planning and tool selection. He describes the latter’s METR advance as roughly four to twelve hours on the earlier task-horizon measure. Alongside the models, agent teams enabled peers to communicate directly instead of routing every exchange through a main agent. Server-side compaction and generally available million-token context windows expanded the options for continuing within a session.

Wilson reports seeing fully featured applications that work out of the box after roughly three to five hours. His larger point is that the harness remains a moving target: identify a model’s gap, compensate for it in scaffolding, improve the model against that capability, and eventually remove the compensation. A component that was essential for one generation can become unnecessary overhead for the next.

[14:20](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=860s) [14:37](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=877s)

07 [17:50 ↗](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1070s)

### Give the critic a different job

Prabaker’s experimental harnesses target a familiar failure: ask an agent to review its own pull request, and it often approves work that deserves another pass. These experiments support both application demonstrations and investigations into better autonomous behavior during post-training. The architectural analogy comes from generative adversarial networks: a generator builds while a separate evaluator applies pressure. This application loop borrows the division of roles; it is not itself GAN training.

**The generator and evaluator have separate contexts, system prompts, and responsibilities.** The evaluator does more than read diffs. It opens the live application with Playwright, navigates pages, clicks controls, tries workflows, and sends a critique back to the builder. That creates an independent encounter with the output instead of asking the same session to admire and revise its own work.

Why would another LLM be less generous? It still has preferences and biases, including a tendency to like LLM-style output. Prabaker’s practical observation is narrower: tuning a dedicated critic to be demanding is tractable, while making a builder reliably self-critical is much harder. Recognizing flaws in a painting or a meal does not require being able to produce a better one. The harness exploits that gap between criticism and construction.

[17:50](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1070s) [18:11](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1091s)

08 [20:42 ↗](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1242s)

### Write down what good design means

A working web application also has to look and feel right. Prabaker treats these judgments much like other evaluations: make the desired qualities explicit enough that a critic can apply them. The team’s rubric has four dimensions—**design, originality, craft, and functionality**—with greater weight on design and originality when the model already handles functionality well. Reference sites and short examples calibrate the evaluator toward the team’s taste, including what should count against generic purple-gradient aesthetics.

The resulting cycle is concrete: the generator produces a page; the evaluator launches Playwright, navigates, captures screenshots, scores the rubric, and writes a critique; the generator revises. Prabaker describes HTML-and-CSS-only examples running for about four hours over five to fifteen rounds.

The useful behavior is not just incremental polish. If originality stays low, the builder can abandon the design and start again. Prabaker contrasts that with a single generation or a loop that keeps patching the same approach. Separating the roles makes it easier for one agent to reject a direction in which the other has already invested substantial work. The museum example shown here depicts the resulting virtual gallery, with framed paintings, blue walls, and a checkered floor.

![The frontend loop in action slide showing a virtual gallery with three framed paintings, blue walls, and a checkered floor, labeled after 10 rounds of feedback.](https://ai.engineer/api/talk-essay-media/a72f01fa9a6ada535fb1131bcb764032486383e7aaf6a029754f98f8a3da31bf)

A Dutch art museum website shown after 10 rounds of feedback.

[20:42](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1242s) [20:51](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1251s)

09 [23:42 ↗](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1422s)

### Negotiate done before writing code

To move from attractive pages to complete applications, the harness adds a **planner**. It expands a one-line request into high-level workflows and sprints, deliberately avoiding a detailed technical blueprint. An incorrect implementation decision made at the beginning can otherwise propagate through every later sprint. The arrangement resembles a product manager, an individual contributor, and QA, each with its own context.

Before implementation, the builder and evaluator negotiate an **acceptance contract**:

1. The generator proposes the feature it will build and the tests that should demonstrate success.
2. The evaluator challenges excessive scope, weak tests, and missing edge cases.
3. They exchange Markdown files on disk until they agree.
4. The generator builds, and the evaluator grades the result against that agreement.

The contract turns a broad user story into testable assertions without requiring the planner to foresee every technical detail. Unlike a fixed `plan.md` that the execution loop simply follows, this plan has an opposing reader who can reject an inadequate definition of done.

[23:42](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1422s) [23:59](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1439s)

10 [26:46 ↗](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1606s)

### A game maker that looks finished—and one that plays

The comparison begins with the prompt “Build a retro game maker.” Prabaker runs it with the same model in a solo loop and in the planner–generator–evaluator harness. He explicitly presents the latter as an expensive experiment, not an efficient default way to build an application.

The solo result initially looks plausible. Its sprite editor has a canvas, palette, frame timeline, and live preview, although the layout is cramped and the color picker shows black swatches. Then comes play mode: entities render, and score and health are visible, but arrow keys do nothing. The space key does nothing either. The agent understood the appearance of a game maker without establishing that a user could actually play a game.

Prabaker reports that the harness run took about six hours and cost about $200. The resulting application named itself **Retro Forge**, created a new-project dialog, and supplied a more developed canvas. Those product choices came from the planner, not additional user instructions. Its sprite editor includes a 54-color palette, carries the eight-bit preset through from project creation, and previews a sprite at actual game scale.

A broad planner requirement for AI features also became an in-app level assistant. A user could request a castle with sprites guarding it, giving the builder and evaluator a substantial workflow to implement beyond the editor itself. In play mode, a debug HUD exposes live values useful to the evaluator. The physics loop runs, arrow keys move the player, and the player collides with castle walls. The decisive difference is that the evaluator launched the game and tried to play it.

[26:46](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1606s) [27:03](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1623s)

11 [31:19 ↗](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1879s)

### Specific failures make criticism actionable

The evaluator found ordinary integration bugs with substantial consequences: FastAPI route ordering that Prabaker says passed unit tests but could break in production, and a Boolean-logic error affecting the delete key. These appeared through application use. The contract supplied enough detail to turn the failures into repair work: the companion account identifies 27 acceptance criteria for Retro Forge’s level-editor sprint. Broad criteria tend to produce broad complaints; a precise failed assertion tells the generator what behavior to fix.

A separate QA agent was not automatically a good QA agent. Early versions found bugs and then deferred them rather than requiring a fix. The team spent substantial effort examining small layout defects, edge cases, and overly generous judgments, then incorporating those lessons into prompts.

**Reading traces was the primary debugging loop.** The team inspected what the agent actually did, identified where its judgment diverged from a human reviewer’s, and changed the instructions at that point. Saving transcripts to files also allowed another agent to inspect or graph them and suggest prompt changes. More runs were useful only when the team understood what it was trying to improve.

[31:19](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1879s) [31:38](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1898s)

12 [34:14 ↗](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2054s)

### Remove scaffolding when the behavior improves

Harness design begins with the uneven capabilities of the particular model. In the talk, Prabaker attributes context anxiety to Opus 4.5 and says it disappeared in the team’s Opus 4.6 experiments, allowing them to drop session resets. The companion article places that transition earlier, from Sonnet 4.5 to Opus 4.5. Both accounts support the practical rule: remove resets when observed coherence makes them unnecessary, rather than treating a model label as a sufficient reason.

Prabaker reports that Opus 4.6 sustained a coherent two-hour continuous build without being fed one feature at a time. That changed both task decomposition and evaluation cadence:

| Component | Earlier arrangement | Simplified arrangement |
| --- | --- | --- |
| Context | Reset between sessions | Continuous session with compaction |
| Work allocation | Explicit sprints | Longer continuous build |
| Evaluation | After each sprint | After the build, then feedback |
| Shared state | Files on disk | Files on disk |

The planner–generator–evaluator structure survived. The team removed some of the scheduling machinery around it, while retaining a filesystem that all roles could inspect.

[34:14](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2054s) [34:31](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2071s)

13 [36:39 ↗](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2199s)

### A working music app exposes an evaluation boundary

The simplified harness produces a digital audio workstation. Prabaker describes this example as costing roughly half as much as earlier runs, although it is a different task rather than a matched cost comparison. The evaluator operates the application: setting tempo and key, laying down a melody, and building drum tracks.

The humans also listen. Their verdict is that the application is well developed, but the music is poor. In this setup, Claude could operate the controls but could not hear the result. A successful interaction test therefore did not establish musical quality. Prabaker reports reaching the developed application in only a couple of rounds.

The available primitives already support experiments with this pattern: auto mode offers an alternative to routinely using `--dangerously-skip-permissions`; a custom sub-agent can carry a demanding QA prompt; [Playwright MCP](https://github.com/microsoft/playwright-mcp) or Claude for Chrome MCP can drive web applications; computer use can exercise native applications; and skills can package grading rubrics. Permission behavior is version-dependent, so auto mode should not be read as a blanket safety guarantee.

Continuous sessions also do not eliminate the need for disciplined handoffs. Compaction produces lossy summaries, and those summaries can drift. Explicit criteria, structured shared state, and clean role boundaries still matter even when a newer model no longer needs frequent resets. Reading the traces is how the team decides which safeguards to keep and which to delete.

[36:39](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2199s) [36:56](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2216s)

14 [40:19 ↗](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2419s)

### Calibrate reusable judgment, then earn unattended operation

Joanne from Poolside asks whether evaluator tuning is specific to each project. The goal, Prabaker explains, is to capture recurring model weaknesses. Examples of strong product design and generic generated design can teach a reusable distinction. The experiments center on web applications; applying the same calibration process elsewhere requires an appropriate view of quality for that domain.

An audience question then proposes fixed context thresholds for a model’s smart and degraded zones. Neither speaker endorses those thresholds. Wilson instead makes the choice empirical: fresh sessions or one continuous session should depend on the use case and evaluations. Their Opus 4.6 generator–evaluator setup worked with compaction in a single session. Prabaker still sees a place for context-reset patterns, while looking for model improvements that let him remove them.

For browser testing, a question about watching and steering the agent leads to a distinction between initial supervision and eventual trust. Prabaker recommends Playwright MCP or Claude for Chrome MCP, describing the latter as somewhat more robust. He starts by observing and reading traces, then moves toward unattended operation once the behavior is reliable. In his Opus 4.6 work, that includes reading network and console errors, navigating and zooming, and visually recognizing overlapping text.

[40:19](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2419s) [40:35](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2435s)

15 [45:45 ↗](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2745s)

### Allow a restart without losing the product boundary

Can more tokens keep improving the result indefinitely, or does the evaluator eventually give up? Prabaker answers with observed behavior rather than a scaling guarantee. Hooks can add human feedback, but the surprising behavior in the 4.6 experiments was the agents’ willingness to discard substantial work when they stopped improving against the rubric. An evaluator could explicitly request a fresh start. The team did not observe the anticipated pattern of simply surrendering and passing the result onward, so a dedicated intervention or resume mechanism was not central to those experiments.

The generated repository remains available for ordinary development: open it in Claude Code and continue. Wilson also leaves room for intermediate feedback when the duration of a large build is hard to predict. Autonomy and later human iteration are compatible workflows.

A related question asks whether the planner should return to manage scope. In this harness, the original specification is regularly inserted into builder and evaluator sessions as a reference point. Those two roles negotiate the exact features, tests, and contracts; the planner defines the outer product boundary without repeatedly rewriting it.

The same division can extend through a longer workflow. A synthetic-dataset generator might have its own QA agent, then pass its output to an integrator with a different QA agent. Each builder has a specific job, and each critic evaluates the output relevant to that stage. The adversarial relationship is reusable even when the whole system contains more than one generator–evaluator pair.

[45:45](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2745s) [46:09](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2769s)

16 [52:01 ↗](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3121s)

### Evaluate each role and leave a usable history

Asked how the team compares model–harness combinations, Wilson returns to their co-evolution. The earlier initializer could enumerate hundreds of features, forcing later sessions to execute mistaken design decisions. A stronger model permits broader creative direction and more adaptive evaluation. Cost can also justify splitting roles—for example, Opus 4.6 for planning and Sonnet 4.6 for execution. Each sub-agent’s model and prompt should be evaluated against its particular task; the answer does not establish a controlled comparison protocol for the demonstrations.

Long-lived products need more than a finished initial run. Prabaker describes starting work on a remote server, returning later, and polishing the code manually. Filesystem state makes that continuation practical because a later model can search it and reconstruct what happened. Prompts throughout the loop ask the agent to record learnings in JSON, leaving durable breadcrumbs rather than relying on the surviving conversation.

The useful handoff has two parts:

- **A timestamped work log:** what the agent tried, what bug the evaluator found, what fix was applied, whether it worked, and the resulting state.
- **Living project documentation:** a high-level description of the repository and its file structure.

Prabaker reports that these artifacts are sufficient for the team’s current human-and-Claude-Code continuation workflow. They preserve both the shape of the application and the failed approaches a new session should not have to rediscover.

[52:01](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3121s) [52:14](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3134s)

17 [56:21 ↗](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3381s)

### Agent teams can carry the pattern, but the critic needs distance

Agent teams and generator–evaluator harnesses are compatible. A generator and evaluator can be communicating teammates, or the generator can be the main agent with an evaluator alongside it. Claude Code and the Agent SDK share harness foundations, making Claude Code a useful place to prototype the interaction before packaging it as an application. The SDK also supports running in cloud and sandbox environments, avoiding dependence on a developer’s laptop remaining awake.

Neither speaker offers one permanently preferred orchestration shape. Internally popular primitives are shipped for broader experimentation and may later be removed. A frontend agent, backend agent, and integrator could each have a critic; a six-hour autonomous application build is simply a more specialized workflow than the default Claude Code interaction.

That flexibility does not mean sharing all context indiscriminately. When asked whether the critic receives the generator’s traces, Prabaker says the team tried it and preferred a structured handoff. The evaluator should identify an output defect, leaving the generator to diagnose its cause and repair it. Feeding the builder’s reasoning into the critic can also feed its mistaken confidence into the critic. An audience suggestion to train generators to anticipate criticism remains a possible direction, not an announced capability.

[56:21](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3381s) [56:34](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3394s)

18 [1:01:25 ↗](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3685s)

### Measure improvement within the product you are building

Finding the failure point across several agents remains labor-intensive. Prabaker describes custom prompts that ask Claude to scan traces and identify where a loop veered off, using that as an initial pass. The team still prefers reading the traces manually to understand the model’s decisions; he does not point to a solved trace-discovery interface.

For quality measurement, detailed rubrics provide a starting and ending signal. Separate criteria can cover visual design, API design, and code quality. With an existing repository, begin by having the evaluator establish the current state, then supply the intended change and let builder–evaluator negotiation produce the relevant contracts and tests. These measurements help assess progress within a product or run, but Prabaker says they are not very comparable across different products and runs.

The harness also carries assumptions about the application it is building. Wilson gives React, Postgres, and Node as an example of an opinionated greenfield stack. An existing application may use different technologies and design conventions. Its evaluator needs those conventions, rather than an unrelated rubric imported unchanged.

Team ownership is similarly still developing. Prabaker describes bottom-up adoption, with the original idea holder—Prithvi in this case—maintaining a composable harness that other teams adapt. Shared conversational work and observability for very long runs remain incompletely solved. Wilson recommends familiar engineering controls: version control, commits, pull requests, and Git worktrees to keep concurrent feature work from overwriting the same files.

[1:01:25](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3685s) [1:01:39](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3699s)

19 [1:07:40 ↗](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4060s)

### Place human review where the application requires it

A sprint-review-style checkpoint is straightforward to add: an evaluator reaches a specified stop condition, a hook hands control to a human, the human supplies a developer message, and the loop continues. Prabaker emphasizes that the team is exploring how much work can become autonomous, not claiming that it uses this approach for everything.

The harder question is whether a recurring human correction should become permanent. In Prabaker’s research workflow, a batch of successful and failed runs supplies material for diagnosis: inspect the failures, adjust the harness prompts, and try again. The ambition is to encode recurring steering lessons into the system so that the same intervention is no longer necessary. That leaves room for human checkpoints while making their necessity something to investigate.

Production applicability is narrower than the demonstrations might suggest. Wilson says the complete pattern is primarily suited to greenfield work unless it receives substantial project-specific testing and customization. For an existing product, a more bounded lifecycle can begin with autonomous monitoring, create an issue or feature request, hand it to an implementation agent, produce a pull request, and pass through automated and human review before merge.

Prabaker does not identify a particular internal production tool built end to end by this harness. He instead describes lessons reused in Claude Code development and monitoring or bug-fixing workflows, including assigning separate agents to generate and evaluate a repair. Adopting those parts does not require adopting the entire one-shot application workflow.

[1:07:40](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4060s) [1:07:57](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4077s)

20 [1:13:25 ↗](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4405s)

### Read the trace from the model’s point of view

The final question makes trace reading literal: does it mean raw output, or a summary the agent was asked to write? Prabaker’s answer is to read the whole thing. A summary can identify a symptom while hiding the observation that made a wrong action seem reasonable.

During work on Claude for Chrome, the team used a physical analogy: imagine navigating a page with your eyes closed, opening them only periodically to see a static snapshot, then closing them again before acting. That is much closer to the agent’s experience than continuously watching a browser. Reading line by line lets a developer reconstruct what the model could see, why it chose an action, and what instruction or environmental change would have helped.

Those discoveries belong in durable instructions: prompt templates, `CLAUDE.md`, or skills that prevent the same failure in a later session. Wilson also points to Claude Code’s auto memory as a way to retain session learnings. The work of improving a long-running agent continues after identifying the bug: preserve the lesson where the next run can use it.

[1:13:25](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4405s) [1:13:36](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4416s)

### Resources

#### From the talk

- [Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps) Article [0:15](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=15s) 2026-03-24
	Prithvi Rajasekaran's companion account of planner–generator–evaluator architecture, negotiated contracts, and the retro-game and music-app experiments.
- [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) Article [12:31](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=751s) 2025-11-26
	The earlier initializer-and-coding-agent pattern, including persistent feature lists, progress records, and browser verification.
- [METR task-completion time horizons](https://metr.org/time-horizons/) Article [4:24](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=264s)
	Interactive measurements and methodology for success probability against tasks measured in human-expert completion time.
- [Geoffrey Huntley's Ralph technique](https://ghuntley.com/ralph/) Article [7:55](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=475s) 2025-07-14
	The creator's explanation of repeated coding-agent loops, task scope, specifications, and iterative prompt tuning.
- [Claude Code Ralph Wiggum plugin](https://github.com/anthropics/claude-code/tree/main/plugins/ralph-wiggum) Repository [8:13](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=493s)
	A session-local iteration plugin with completion promises, iteration limits, and cancellation.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp) Repository [38:24](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2304s)
	Microsoft's MCP server for giving agents browser automation capabilities.
- [Claude Agent SDK documentation](https://code.claude.com/docs/en/agent-sdk/overview) Documentation [4:51](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=291s)
	Current documentation for building applications with Claude's agent SDK.

#### Further reading

- [How modelling assumptions affect time horizons](https://metr.org/notes/2026-03-20-impact-of-modelling-assumptions-on-time-horizon-results/) Article 2026-03-20
	METR explains the uncertainty and modelling choices behind its roughly twelve-hour Opus 4.6 estimate.

#### Updates since the talk

- [Claude Code permission modes](https://code.claude.com/docs/en/permission-modes) Documentation
	Current implementation guidance for selecting permission behavior in Claude Code.

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=0s) [upbeat music] Nice to meet you guys.

[0:15](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=15s) Um, I'm Ash. Uh, this is Andrew. We both work in, uh, as engineers in our Applied AI, uh, team here at Anthropic. Um, and the kind of topic for this session was, uh, inspired by a blog post we put out, uh, just a couple weeks ago actually, um, about how to think about building, uh, agents that can

[0:35](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=35s) actually run for really long extended periods of time. You know, we're talking five, six-hour-plus kinda runs. Uh, I think we've all seen these kind of demos, you know, of like companies being like, "Hey, we've like one-shotted a browser," for example, but not necessarily sharing like some of the details into what goes into the harness, and that's what

[0:54](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=54s) we kind of wanna talk about today. So the first half, um, my amazing colleague Andrew will talk about, a little bit about basically how we've got here some of the primitives that we've shipped in Claude Code, um, and you know, where we are today.

[1:09](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=69s) Um, and then I'll hop back on stage to talk a little bit about, um, some of the more experimental stuff that we're playing with, the harnesses, um, as well as, you know, a few examples of, of what we've seen.

[1:20](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=80s) But over to you.

[1:21](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=81s) Sounds good. Thank you, Ash. And yeah, thanks everyone for joining our first session of the AI Engineer Conference, so glad you're spending it with us. Uh, my name's Andrew.

[1:31](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=91s) I'm on the Applied AI team based out of London, working as a solution architect with a lot of our digital native and industries customers. So, um, yeah, I'm gonna give a little bit of a history tour, a trip down memory lane, but really with the focus on all the things that we've shipped that lead to agents being

[1:47](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=107s) able to run, uh, for multiple hours or even days at a time. Um, and then I'll hand over to Ash to do more of the, the state of the art.

[1:54](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=114s) Right. Okay. So, um, a little quote from or on Twitter from Boris, the creator of Claude Code. This was on the one-year anniversary of Claude Code. Uh, basically saying a year ago, Claude was struggling just to write bash commands and escaping strings.

[2:09](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=129s) Um, and it could run for, you know, maybe 20 minutes at a time. And then we're now at the point where almost all of Claude Code is being written by Claude Code, and it can run effectively for days at a time.

[2:20](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=140s) Uh, so sort of a, a big, a big swing over just the course of a year, and I'll walk through that history, uh, a little bit now. But just to-- Maybe I'll zoom in here.

[2:31](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=151s) Um, just to sort of frame the problem up, like why, why is it that it's really difficult for these agents to run for extended periods of time? Um, I think broadly there's three big buckets.

[2:42](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=162s) Uh, some are more intuitive than others. So firstly, context. I think we all understand context window is very much finite, so you start a new session, there's like amnesia.

[2:50](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=170s) The agent has to start from scratch, so you need some sort of memory component. Um, also, as you're working through a context window, there's this notion of context rot.

[2:58](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=178s) So, uh, there's less coherence as you're, you're getting deeper into that session. Uh, also, you might get to the point where, uh, the model actually exhibits what's called context ans-anxiety.

[3:09](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=189s) So it gets kind of nervous as it reaches the end of its context window, and it just quickly hurries up to finish what it's doing. Um, this kind of leads into planning.

[3:17](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=197s) So, uh, in general, models are not that great at planning just out of the box. Uh, they might try and do everything in just one shot, or for example, they might build half a feature and then stop, or they might just run out of context altogether and sort of leave a half-finished, uh, app built.

[3:34](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=214s) Um, but then maybe less intuitively, um, models are really bad at judging their own output. So I know we all know that models can be sycophantic and sort of tell you what you want to hear, but this applies as well to, to coding tasks.

[3:46](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=226s) So it might look at a feature and see that it's sort of half, half-baked or a little bit implemented and say, "Yeah, okay, uh, that looks done," and then it'll move on to the next thing.

[3:55](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=235s) Or it might build a feature like a button, but actually the back end, you know, it doesn't exist for it. There's sort of no-- nothing behind that, but it looks like the feature is done.

[4:04](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=244s) So, um, I know Ash will talk quite extensively of so-some of the new techniques we have to, to help with this, um, specifically, so models can become better at judging their own output.

[4:14](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=254s) So there's, there's two ways really we can, we can fix these things. Uh, the first one is obviously the model. So, um, baking it all into the model weights themselves.

[4:24](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=264s) And I'm sure you've all seen this, this METR chart. It's basically how long can an agent run for with a minimal scaffold, uh, where it's completing 50% of the tasks.

[4:34](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=274s) And you'll see from Sonnet 3.7, it's around one hour, and up to Opus 4.6, one year later, it's at 12 hours, so an entire day. Um, and we've of course, you know, managed to get that running much longer.

[4:46](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=286s) Other people have as well, but this is just a sort of very minimal scaffold.

[4:51](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=291s) The second thing that you can do is, of course, make changes to the harness itself. So this is the scaffolding, um, around the model. And we have the Agent SDK, which ships with all the primitives that we've been building over time.

[5:05](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=305s) So there's the core agent loop itself, where you have Claude model that's determining what to do, what tools to run. Uh, maybe it's pulling in some tools from MCP servers.

[5:15](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=315s) Uh, it might delegate some tasks to a sub-agent. It's bringing in all the context from things like CLAUDE.md or the skills that are loaded or slash commands. Uh, there's a whole permission system.

[5:25](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=325s) And th-this, this will change over time as well as the models get better and improve. But these are sort of the, the core primitives that we're working with. And then, of course, you use this framework to, to build your own harness for whatever it is you're trying to do, such as some of the things that Ash will

[5:39](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=339s) show, uh, later on when we get into more long-running agents. Uh, I think what's also interesting is just looking back at the last year of releases is that when we've released a model, we've always also released a lot of harness changes alongside the models.

[5:54](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=354s) So really these things are co- co-evolving together. So we'll just look back, um, I suppose firstly just pre-history, um, beyond, you know, one year ago. I think we all remember that, that period where Claude had the artifact section of claude.ai and, and, uh, Sonnet 3.5 was the first model that really showed promise when it came to coding,

[6:14](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=374s) and it can now verify that. It could look at what it had built and sort of iterate from there, and that was quite an aha moment, sort of pre-Claude Code.

[6:22](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=382s) Uh, but then also we shipped computer use, so it could start clicking around, taking screenshots, um, testing its own code, as well as MCP spec, uh, which enabled it to sort of use tools.

[6:34](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=394s) So then getting into Claude Code. Uh, this is February 2025. So this is about just over a year ago. Um, Sonnet 3.7 was released and this was sort of state-of-the-art on SWE-bench, and Claude Code was released in research preview.

[6:47](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=407s) And I think an, an interesting quote that I pulled from this release actually is that the goal of Claude Code was to better understand how developers use Claude for coding to inform future model improvements.

[6:59](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=419s) So essentially when we released Claude Code, the whole idea was for it to be somewhat experimental to inform how we actually improve the base model itself. And you'll see this trend that over time the models become better, uh, the harness, certain aspects of it might become less necessary or it will evolve.

[7:16](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=436s) Um, just, just in terms of, uh, these slides as well, in the bottom left corner, these are some of the things that are, are sort of the focus of these releases, whether it's, uh, context or planning, uh, or verification, and then some, some stats.

[7:29](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=449s) But I'm not gonna sort of read everything. Um, so yeah, next, this was around May time of last year. Opus 4 and Sonnet 4, 4 were released. And just in general, um, these tools got much better at sort of managing their own context and getting to task completion, uh, without reward hacking or anything like that.

[7:46](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=466s) And then, uh, Claude Code became GA as well, and we released the Claude Code SDK. So sort of the, the harness powering Claude Code.

[7:55](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=475s) Um, a little interlude here from the timeline. I think everybody now knows about this Ralph Wiggum technique. Uh, you might not know that it was actually last July that this was-- that this came out, uh, when, when Geoffrey Huntley initially released the paper because it really sort of gained a lot of traction around, say, December or so

[8:13](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=493s) of last year, uh, when, for example, people started playing around with it themselves. Claude also released our own, uh, Ralph loop within the, the Claude Code, uh, harness itself.

[8:23](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=503s) But essentially it's, it's quite sort of a simple technique that you're just taking a prompt and you're feeding it into Claude Code CLI, for example, and then you're just running that on a loop until, uh, all the tasks are complete.

[8:36](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=516s) It's a little bit deeper than that. I, I think people tend to simplify it. There's actually a few phases where it first, you know, would have some kind of planning where it breaks down that prompt into a few different features, and then it would pick sort of one task from that and start a new session and then

[8:51](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=531s) work with a fresh context window. So a lot of those concepts were, were applied in the Ralph loop, but I think, um, why it caught so much attention is because it sort of seemed really simplistic.

[9:01](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=541s) And he put it, uh, deterministically bad in an undeterministic world. So the idea being that it's better to fail predictably than it is to succeed unpredictably. Um, when we actually created our own plugin for this in Claude Code, you'll see-- Well, I don't know if people can recognize what, what the major difference is.

[9:20](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=560s) There's some people say, you know, that's not a real Ralph loop. Um, the idea is that this is just running within a single Claude Code session, so it's not creating a fresh context window.

[9:29](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=569s) It's just relying on compaction to happen over time. So, you know, maybe it's not considered sort of a real Ralph loop, but you'd set the max iterations, you'd set a, a s- a safe word, and then essentially a stop hook would intercept, uh, when Claude would typically stop.

[9:43](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=583s) And if it's not finished, it would just sort of continue until it hits one of those, uh, exit criteria. Okay. So onto, uh, Sonnet 4.5. This was when the model just generally started getting better again at, at handling its own context.

[9:59](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=599s) So this is when it became more context-aware, tracking how many tokens had been consumed. So as it got towards the end of the context window, it sort of understand that and it could manage its own context.

[10:10](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=610s) Um, Claude Code 2.0 also shipped. This is where we introduced checkpoints, so actually keeping track of, of the code over time, being able to rewind to previous parts of the session.

[10:22](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=622s) And then we released-- We just sort of renamed the Claude Code SDK to the Agent SDK, and that's because we realized it's much more general purpose than actually just for coding.

[10:31](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=631s) So you'll see we're talking about coding a lot right now, but I think what's very interesting is applying these long-running harnesses to, um, other domains as well.

[10:41](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=641s) Uh, at this point, we could run for about thirty hours or so, uh, with Claude, uh, Sonnet 4.5. But then completing the family with Haiku 4.5 and Opus 4.5, this is where it got really interesting because all of a sudden running many sub-agents became really economical, and Opus 4.5 became really good at planning.

[11:03](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=663s) So we could start doing things like using Opu- Opus 4.5 for planning, um, and then using Sonnet 4.5 as the workhorse for really executing all of that code. Um, and then there's, there's a big, uh, couple months as well because this is when we released Skills, which again, very good at, uh, making use-- effective use of the

[11:20](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=680s) context with this notion of progressive disclosure. So just the front matter of the skill is loaded in instead of sort of all of your tool descriptions, you know, which can consume quite a lot of the context window up front.

[11:32](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=692s) Um, and then sort of the entire rest of the body of the skill is loaded in if it's instantiated, followed by, say, some references, um, to even, even code that could run more deterministically.

[11:43](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=703s) And then more context improvements, things like programmatic tool calling. So instead of running a bunch of tools, pulling all of that into, to context and then trying to process it, actually just writing code on the fly and being able to sort of run a series of tool calls and then just get the final result back.

[11:59](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=719s) And again, this is all just to improve the, the usage of, of the context window.

[12:05](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=725s) Okay, so t- a lot going on on this slide. But at this point, um, this is around November time, we released our first blog post on long-running agents and, and how you would go about building these.

[12:16](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=736s) So a lot of the concepts I've already described, um, should make this fairly easy to understand actually, where, say, a human would write something like, you know, write me a browser or create a Slack clone or a Salesforce clone, just something like really, really vague.

[12:31](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=751s) And, uh, the first thing that would happen, um, in this harness that we built is there's an initializer agent that would take that simple prompt, and it would break it down into a series of, of persistent artifacts.

[12:44](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=764s) The first being a feature list of, say, X number of features. feature_list.json because we actually found the models [chuckles] might overwrite markdown files, whereas they're, they're less likely to just overwrite JSON files, which is kind of interesting.

[12:58](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=778s) Um, it would also write a progress file. Um, of course, sort of start the Git repo, uh, build an init script, and then just have a flag for, you know, whether the features are complete or not, if they sort of pass all the tests.

[13:11](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=791s) Um, from there, it would go into this harness loop where, uh, there's multiple different steps here. So the first one is, you know, again, in a fresh context window, just getting the bearings.

[13:22](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=802s) What's the present working directory? Um, what's the, the progress file say? Okay, and then, um, doing a smoke test or running the init script, so it didn't have to figure out how to do that every time, get the server up and running, et cetera.

[13:34](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=814s) Uh, and then picking one feature, only one feature that, that hasn't passed all the tests. Um, implementing that feature, doing some actual tests, much so-- verification loop, much like a human would do using Puppeteer in this case.

[13:48](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=828s) Um, and then if, if everything passes, actually writing the Git commit and, um, changing the, the state of, of this particular feature to passes. And then if there are any features that are unfinished, just continuing that loop in a fresh context window.

[14:03](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=843s) So we're starting to layer in a lot of these concepts here, fresh context windows, these sort of persistent artifacts, verification loops, um, really good planning up front. You'll see like this, this is sort of the first iteration of, of these long-running harnesses here.

[14:20](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=860s) Okay. So, uh, continuing with the history tour. So then Opus 4.6, Sonnet 4.6. Um, these models were really great because Sonnet 4.6 was basically offering that Opus-level intelligence more at the, the Sonnet price, and it became again, like very much a workhorse for a lot of Claude Code.

[14:37](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=877s) Um, and Opus 4.6 just became really good at planning. We, we called it like very much an agentic model. So Opus 4.6 was great at, at deciding like which tools to use and just being able to run for much longer.

[14:51](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=891s) Uh, if you recall that METR chart, you'll see that this was a jump from about four hours up to twelve hours with sort of that very simple harness. So this model is like very, very agentic.

[15:01](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=901s) And then along with that, um, with some of the research we had done, we released agent teams, which the idea being in Claude Code, this sort of more general-purpose way for you to, say, scaffold out your own set, set of, of custom agents.

[15:14](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=914s) And the innovation with agent teams is that instead of everything reporting back into the main agent, um, the actual sub-agents could, could communicate with each other. So they sort of had their own way to coordinate and then report back to the main agent only when it was required.

[15:30](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=930s) Um, we also introduced server-side compaction, which basically meaning that these models can now just run indefinitely, and compaction could just sort of, you know, happen on the server side.

[15:40](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=940s) And then, um, this one million context GA. So now we have like one big context window. You see like the models are getting better. Maybe you can just run a lot, you know, within a single context window even instead of necessarily needing new sessions all the time.

[15:53](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=953s) You see how things start shifting over time. So that's sort of the, uh, the whole overview. You can see all of the different, uh, releases that I shared here on this table, and you can see how it's changed from, say, Sonnet 3.7 at one hour, uh, to twelve hours with Opus 4.6.

[16:11](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=971s) And then we have our own anecdotes as well, um, where tasks would take, say, you know, like twenty minutes when it was Opus 3.5, and now we're building, say, fully fledged apps that don't have to run for, you know, thirty hours.

[16:25](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=985s) They can run-- typically, we're seeing like, say, three to five hours, you can build like a really, really fully featured application that, that runs out of the box.

[16:35](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=995s) So what's really interesting is, is the harness doesn't just disappear as the models get better. It's really evolving as the models change over time. And it's really fascinating to sort of find the, the gaps in the model and then fill that in with the harness.

[16:51](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1011s) And then you train the model on, um, the-- using that aspect of the harness. Then maybe at some point you actually remove that entirely and sort of this iterative, uh, loop just keeps happening over time with, with more and more of these sort of co-releases that we have.

[17:04](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1024s) So, um, yeah, hopefully that was an interesting little trip, uh, back through the Claude evolution, uh, and how it applies to the long-running agents. And so I'll, I'll hand over to, to Ash to continue with where we are today, uh, in terms of the state of the art. [audience applauding]

[17:28](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1048s) Ugh. All right. Um, quick question. Any of you guys have any agents running at the moment in the background doing work while you're here? Just one, two, three? Okay.

[17:41](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1061s) Probably should be more of you. Um, uh, hopefully by the end of this you'll have some ideas to like take away and actually like put into practice. Um,

[17:50](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1070s) so yeah, that's, that's the history. Um, and I quite like that quote that, uh, Andrew talked about where the frontier doesn't really shrink, it just, uh, moves. And so what I wanted to talk about a little bit is some very simple, uh- Kind of harness patterns that we've been playing around with internally that we use to, to

[18:11](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1091s) build these, like, very fancy one-shot demo apps. Um, but also, you know, we're experimenting with this stuff in post-training, um, in, in RL. How do we make our models and, and just their general behaviors more adept at, uh, autonomous work?

[18:27](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1107s) So if you've ever tried to get, um, an agent to try and review its own PR, um, you'll kind of understand, uh, where this is going. So

[18:42](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1122s) this general, uh, idea is shamelessly kind of stolen from, from GANs, uh, generative, uh, kind of adversarial networks. So you have this, uh, generator kinda model, and then you have some sort of discriminator, um, and, uh, you have some sort of adversarial pressure between them.

[19:01](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1141s) You know, the generator builds, the evaluator grades, um, and the whole idea here is we're splitting up, you know, the context windows, uh, system prompts, uh, uh, the jobs entirely, right?

[19:14](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1154s) The evaluator here isn't just reading diffs, but it's actually using Playwright, um, to open live pages, click around, try things out, um, and then it eventually hands back whatever critique it's decided back to the actual generator, and you, you know, you kinda continue that loop.

[19:31](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1171s) Contrast that with what most people today are doing, which is kind of using one Claude Code session, telling it to check its own work, um, uh, and kinda loop that way.

[19:40](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1180s) So the obvious question for me at least is, you know, if the evaluator is also just an LLM, um, why doesn't it just rubber-stamp it too?

[19:50](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1190s) And so the key idea that we're kind of exploiting here is, um, yes, the evaluator is still, uh, a large language model, and yes, it's still going to be biased towards, uh, liking large language model-style outputs.

[20:05](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1205s) Um, but tuning a standalone critic, um, to be harsh is actually very tractable, but tuning a builder to be somewhat self-critical, um, is, is not. I think a really good analogy for this, right, is, is same as humans.

[20:19](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1219s) Um, it's very easy for, uh, me to, you know, critique, uh, uh, a lovely piece of artwork or, you know, a fine meal. Um, much harder for me to actually go ahead and like, you know, paint that, uh, or, or cook that meal myself.

[20:34](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1234s) So what we're doing here is exploiting the gap between the ability of an LLM to be kind of a, a critic, uh, versus a, a generator.

[20:42](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1242s) So the next thing I kinda wanna talk about is like how do you actually think about designing, uh, these critics? It's very similar to the process of creating good evals.

[20:51](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1251s) But in the context of full-stack apps, there are a lot of fuzzy kind of areas which go into what makes something good. It's not just does it work, but does it look good?

[21:01](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1261s) Does it feel good? Um, is there an element of taste, um, uh, in these kind of products as well?

[21:08](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1268s) So this is where we've been doing a lot of experimental work, um, especially when trying to, you know, imbue Claude with design taste and post-training, um, but also, um, you know, create these kind of front-end design skills that we kinda put out there and just generally improve the, the front-end design, uh, ability of, of our models.

[21:27](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1287s) So the way we think about this is

[21:31](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1291s) most people say you can't grade taste, but, you know, we think you can if you have a, a strong enough opinion on it, and you just kind of write it down.

[21:40](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1300s) And so the way we do this at least is with kind of creating a rubric with four criteria: uh, design, originality, craft, and functionality. Um, we actually weight this towards, uh, design and originality.

[21:54](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1314s) Um, we've kinda shifted the weightings between these four things, uh, depending on which model's in play. But at the moment, you know, Opus 4.6 is pretty good at, at, at functionality already.

[22:04](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1324s) So the problem that we're trying to overcome is how do we prevent things like, you know, purple gradients, general kind of AI slop-type aesthetics in general? And we kind of just go ahead and calibrate this with a few short examples, um, on reference sites, so the evaluator's kind of taste converges on our own.

[22:23](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1343s) Um, and let me show you an example, I guess, of what this actually looks like, uh, kind of in, in practice. So

[22:32](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1352s) this is just an example, um, of a model, uh, going through this similar kind of loop. Generator, uh, evaluator launches Playwright, navigates, screenshots, scores on those kind of four criteria, w- writes critique, and then hands back to generator.

[22:49](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1369s) So all of these examples are just HTML and CSS only. Um, they've gone through for maybe four hours, five to 15 rounds. Um, I think the interesting thing here, um, which is quite unique and something which you wouldn't necessarily get, um, if you're just using a single kind of agent loop, is that the thing pivots, right?

[23:08](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1388s) So imagine the generator gets stuck on one of the four criteria. Let's say it's like really struggling and constantly scoring low on originality. Um, you know, uh, this kind of GAN-style harness which we're using will just throw the whole thing out and try again from scratch.

[23:24](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1404s) Um, whereas, uh, in a single pass generation or a Ralph loop, um, it gets... it keeps trying to patch the same thing. Uh, and this kind of ability to kind of course-correct over very long, uh, kind of time horizons is something which is quite unique, uh, to kind of breaking down, uh, the different roles, uh, that go

[23:42](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1422s) into, to building something. So that was just an insight into, I guess, how we think about the front-end component. Um, but how to go from kind of like just nice pages to fully working apps, we added, uh, one more role, um, a planner.

[23:59](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1439s) And so again, sounds very simple. Um, it's ultimately just taking kind of a one-line prompt, um, and then breaking it down into, uh, a very deliberately high-level, uh, kind of spec.

[24:12](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1452s) So what it does is actually just spec the granular, um, uh-- Sorry, it kinda specs,

[24:20](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1460s) uh, the general workflow into a series of sprints. Um, what it doesn't do and, and what most harnesses do today is necessarily try and plan the granular technical details of, of the product.

[24:32](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1472s) The reason being is, you know, one, it's very likely to still make an error, but when it does make an error, it's going to cascade, um, through every single one of these sprints, uh, and kind of magnify errors over a multi- multi-hour time horizon.

[24:46](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1486s) If you kinda squint, uh, at this, um, this is kind of just, you know, a very simple kind of like PM, uh, IC, and, and QA kind of org structure, right?

[24:56](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1496s) Like, we didn't invent this, um, we just kinda gave each role its own kind of context window. Um, and the bit which is kind of interesting, I think, to talk about is the glue between the generator and the evaluator in this kinda setup.

[25:12](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1512s) So before the generator actually goes ahead and writes a single line, um, we have the two agents basically negotiate what done actually means. And so let's say the generator proposes, um, "I'm gonna build X feature, um, and you should verify it by testing Y."

[25:33](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1533s) Um, the evaluator might push back and be like, "Actually, uh, the scope is too big, and those tests that you propose are a bit too weak, uh, and you've missed XYZ edge case."

[25:42](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1542s) And you basically have this back and forth, uh, via files on disk. One writes the markdown, um, the other reads it, um, and you iterate until both agree. And then once you kind of reach that kind of condition, um,

[25:56](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1556s) then you actually start building. Uh, and then the evaluator kinda grades against the contract, um, that those two agents have decided between themselves, not the original spec, which the planner has kind of one-shotted at the beginning.

[26:10](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1570s) And why this matters, um, as it kind of bridges this kind of idea of kind of user stories, uh, i.e. the spec, um, and kinda converts it into slightly more tangible, testable kind of assertions, some sort of contract, uh, without the planner having to overspecify kind of upfront.

[26:30](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1590s) And I think this is kind of the key innovation that the Ralph loop never really had. It had a kind of fixed plan.md style, uh, kinda thing, but nobody, uh, on the other side is necessarily arguing with kind of the main loop.

[26:46](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1606s) And again, it comes back to, like, having these separate context windows and adversarial pressure. So let me show you an example of, uh, a very simple prompt that we had, um, uh, in a solo kind of loop versus, uh, the harness that we just discussed.

[27:03](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1623s) So the prompt was basically, "Build a retro game maker," um, and, and that was it.

[27:10](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1630s) And I'm not, you know, gonna, gonna try and convince you that this is, like, necessarily the most cost-effective or most efficient way to try and build an app. Um, as you can see, one, it takes, uh, at the moment, an extremely long amount of time.

[27:24](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1644s) Um, two, it's very expensive. But also, uh, as we'll see in a second, a lot of the stuff actually starts working only, uh, with this harness, um, when it didn't in a kind of a solo loop.

[27:36](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1656s) So this is, uh, what it kinda looked like, the opening screen, at least when we didn't have the harness. Um, pretty simplistic, a little bit boring, um, but it still looks nice, right?

[27:48](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1668s) Um, if this were the whole app, uh, you'd ship it, but it's kind of the bait, I guess, uh, if you will. Um, this was kind of the, uh, sprite editor, if you will.

[27:59](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1679s) Again, it still looks fine. Um, the canvas is there, the palette, the frame timeline, live preview. Maybe it's a little bit cramped, um, uh, and the color picker is just black swatches, but it, it kinda works.

[28:11](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1691s) Um, clearly, the agent, like, actually did understand what it was trying to do. Um, and then the one thing that you ha- actually has to do, um, uh, which is play mode.

[28:22](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1702s) Entities rendered, um, score, health, all the other things which go into an actual game. Pressing an arrow key does nothing. Pressing a space key did nothing. Um, the agent really didn't have any idea, um, how to test itself, uh, uh, what it actually meant to play a game and, and actually succeed.

[28:42](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1722s) Um, and yeah, this is kind of the same prompt, same model, um, and this is kind of the, the breaking point. It, it kind of looks done on the surface, but when you try and actually push it to its limits, it just, uh, it just kinda failed.

[28:56](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1736s) And then if we ran the same prompt with the same model, this is kind of what it looked like, uh, when we ran the harness. So this was about, yeah, two hundred bucks, six hours.

[29:05](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1745s) Um, [laughs] first up, it decided to name itself, um, Retro Forge. Um, it decided to, like, create a, a new project dialogue, um, have a very nice canvas. Um, none of that was in our prompt.

[29:18](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1758s) So this was all the planner, um, deciding like, "Okay, uh, here's what the product decisions should look like," and then, you know, the two other agents deciding, "Right, how am I gonna test this?"

[29:30](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1770s) Um, if we look at the sprite editor, um, we have kind of a full fifty-four color palette, um, the kind of eight-bit preset from the project dialogue flowing through.

[29:41](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1781s) Um, you see the sprite at actual game scale. Um,

[29:47](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1787s) it's a lot more complete, uh, as a product in general. Um, we had a whole new kind of AI-level assistant. This is where it kind of started to get recursive.

[29:59](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1799s) The planner had decided like, "Right, we should have some AI features," um, uh, which is just a very vague line in the spec. And the harness turned that into a full AI-level assistant inside the app that it, it was building.

[30:10](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1810s) So, you know, someone could come in and say, "Hey, create a castle, uh, with sprites guide-- gu-guarding it," let's say. Um-

[30:19](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1819s) This is something which a solo run would never even attempted to look at. Um, without the planner, that phrase just becomes, never even comes, becomes like a work item to look at.

[30:30](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1830s) Then finally, I guess, um, uh, the actual results kind of applied. So

[30:37](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1837s) play modes, um, you know, you had this whole debug HUD in the top left, um, which you can clearly tell is to make life easier for the, for the, for the evaluator, for example.

[30:47](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1847s) Those numbers are live. The physics loop is actually running. Um, arrow keys work, the player moves, um, collides with castle walls. Um, because the evaluator actually launched the game, tried to play it, knew necessarily like what, what features needed to be tested to make this game kind of real and successful.

[31:08](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1868s) Um, and the difference between this output and, you know, the previous output is entirely just scaffolding. And it's a very simple loop ultimately, but the results are quite startlingly different, at least.

[31:19](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1879s) And so in case you're curious, the kind of things which the evaluator did catch, um, are pretty basic kind of stuff. It's things like, um, you know, FastAPI route ordering, um, passes every unit test, but might actually break in prod.

[31:38](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1898s) The evaluator, um, catching things like the delete key, um, having some kind of Boolean logic bug. Um, again, these are things which were only caught because the evaluator's actually using the app.

[31:49](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1909s) Um, it's things which might get through CI in a Ralph loop, um, um, but this isn't, you know, that level of specificity isn't something which happened by accident. And so [chuckles]

[32:04](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1924s) this is the kind of level of detail which these models are kind of going to at this point in time. So we talked about the kind of contracts that the generator and the evaluator would write between themselves.

[32:14](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1934s) For this app, um, it decided that there were 27 contract criteria. That's the level of granularity which we found, you know, that you really need to make findings kind of actionable.

[32:24](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1944s) If you have vague criteria, you have vague critiques. The generator just kind of shrugs and does things. Whereas if you have granular criteria, um, the agent knows, okay, I need to fix this exact line.

[32:40](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1960s) What's kind of interesting, I thought, you know, uh, and I want to be honest about this part, is that out the box, Claude is a really, really bad just general QA agent.

[32:49](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1969s) Um, Andrew talked about this, uh, a little bit, uh, in his bit, right? But the same kind of sycophancy and generosity bias that everyone hits with, uh, general LLM as a judge systems also applies here.

[33:01](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1981s) Um, most of the time in early runs, it would, you know, the QA agent would kind of find a bug, um, and be like, "Uh, fix it later. Might take two weeks."

[33:10](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1990s) Um, uh, and then just kind of like be done with it. Um, so we actually had to spend an exorbitant amount of time like going through, um, trying to tune, you know, small layout bugs, edge cases, and, and kind of feeding that into the prompts.

[33:27](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2007s) I wish there was some kind of secret to, to actually doing this, but realistically the whole, uh, kind of art to building this system and making it good, uh, was kind of reading the traces.

[33:37](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2017s) Um, the primary debugging loop was this, and not necessarily running more experiments. It was reading what the agent actually did, um, finding where its judgment diverged from, um, ours as humans, and then tuning the prompt for that.

[33:51](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2031s) It was the same kind of muscle as reading kind of a stack trace. Um, um, one kind of tooling tip that we had was kind of piping agent transcripts, uh, into files, uh, kind of graphing them, uh, with another agent or having another agent kind of go through them, um, and then kind of update the prompts itself.

[34:08](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2048s) So you have some sort of like closing the loop even on just like building, uh, this harness out.

[34:14](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2054s) So the last thing I kind of wanted to talk about was, um, how to think about adjusting your harness as these models kind of get better in time. I think there's a lot of like discussion around whether harness design is kind of dead or null, especially with, you know, models at...

[34:31](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2071s) I mean, when I wrote this, it was just Opus 4.6, but even like Mythos, you know, level, level models. And I think the key thing that we note- noted is it's really important to get a feel for what the kind of spiky behaviors of any individual model are, and then try and adapt your harness to kind of

[34:49](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2089s) fill, fill the gaps. So, um, Andrew talked about this a bit, but, you know, context resetting between sessions. We kind of dropped that entirely. Opus 4.5 used to have really bad kind of context anxiety, um, whereas Opus 4.6 just, you know, didn't, um, uh, as part of a, pa- part of post-training there.

[35:09](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2109s) And so one continuous session and compaction was, was more than, more than enough to handle very long sessions. Sprint decomposition. Um, we don't have a very strong opinion on this, but it was something which was really, really critical to getting Opus 4.5 to work.

[35:24](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2124s) Um, but, uh, Opus 4.6 was able to kind of hold a, a two-hour continuous build coherently, uh, in a way without necessarily having to be force-fed one feature at a time.

[35:35](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2135s) Um, the cadence at which the evaluator should run. Previously, we were running it every single sprint per se, whereas now we were just running it at the end of a one-shot generation from the model and then passing back.

[35:47](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2147s) So the harness is still the same. We're just kind of simplifying the specific, uh, kind of loops, um, and the kind of recipe that kind of goes into it.

[35:56](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2156s) The lesson isn't necessarily our harness was wrong, but rather it was right for 4.5, the frontier moved, um, and we ran a simplified version, uh, to see how it worked.

[36:08](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2168s) So this is kind of what the final kind of setup kind of looks like today. Um, having that planner-generator-evaluator loop is still the kind of core of our system.

[36:18](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2178s) But you can see we kind of ditched a bunch of the other kind of, um-

[36:24](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2184s) Kind of components, uh, that made this slightly more complima- complicated than it had to be. Um, we also, as kind of mentioned, big fan of just using a file system for shared state, um, uh, instead of kind of leaning on context windows, uh, for very long-running agents in general.

[36:39](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2199s) And this is an example, uh, of the simplified harness running, um, with, uh, one of our latest models. Um, again, very, very expensive, but you can see it's actually roughly like half the cost of the previous runs,

[36:56](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2216s) um, just because, uh, uh, we're kind of doing things in a slightly more simplified manner. But it's still running over a very extended period of time.

[37:04](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2224s) And so this is an example of a DAW, which is basically just like a, a music-creating app, if you will. Um, the agent sets the tempo, a key, it lays down the melody, it builds the drum tracks.

[37:18](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2238s) This is the evaluator, um, actually going and, uh, testing the app itself. Um, we did actually listen to, like, the music in this. Um, obviously Claude can't hear at the moment, and so the music was pretty trash.

[37:35](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2255s) But the app was really good, uh, in general and pretty, pretty fleshed out, which, you know, a model ago, this is something which would never have worked. Um, but this is something which was possible with just a couple rounds.

[37:48](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2268s) Um, and this is kind of that, that METR curve which Andrew was talking about, uh, kind of really in, in action. And so I kind of wanted to close just by saying

[37:58](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2278s) you don't necessarily need, you know, our internal harness to, to go away and start thinking about this. We are constantly trying to ship bits of, you know, these primitives into Claude Code directly, but also there's nothing stopping you from just going ahead and building something similar to this, uh, kind of on your own.

[38:14](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2294s) So we just shipped, you know, auto mode is probably my favorite thing, um, for slightly more, you know, safe, safe YOLO, if you will, um, instead of running --dangerously-skip-permissions all the time.

[38:24](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2304s) Um, we already have custom sub-agents as a primitive, right? Your evaluator, your QA role, um, give it a harsh system prompt and a very detailed rubric. Um, Playwright MCP or Claude for Chrome MCP already extremely, extremely good, uh, at,

[38:40](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2320s) um, web app stuff or just use computer use if you're building kind of native apps. Um, and skills, again, a very nice way to package your kind of grading rubrics into your kind of general development flow.

[38:52](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2332s) Um, so yeah. Five things if you're kind of taking a photo, this is the, the slide I would say to, to, to kind of remember. Um, self-evaluation, very much a trap.

[39:03](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2343s) Just use an adversarial evaluator. Um, compaction doesn't necessarily-- uh, does not equal kind of coherence, right? Lossy summaries really drift. Um, structured handoffs, uh, and clean context, uh, are a very good pattern that we've seen.

[39:18](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2358s) Um, don't think that sub-subjective quality isn't gradable. If you have a strong view on what something should look like, um, then kind of force yourself to write it down.

[39:28](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2368s) Um, we found this made kind of a really massive difference, uh, to the quality of kind of apps, um, that a model was able to generate. And then kind of finally was really just, you know, sit with the model, read the traces.

[39:40](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2380s) Um, uh, only then can you kind of really know what bits, uh, of a scaffold to delete, um, what bits to keep, especially as the kind of frontier, uh, moves.

[39:51](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2391s) But yeah, that's it from me. Um, thank you very much for listening. [audience applauding]

[40:01](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2401s) And yeah, check out our blog post. Um, but wanted to just open up for Q&A in general because we've been yapping for like, you know, close to an hour now.

[40:09](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2409s) So, um, if you have any questions for me and Andrew, just fire away. We'll do our best to, to try and answer them.

[40:15](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2415s) Yeah.

[40:19](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2419s) Thank you. Uh, Joanne from Poolside. Uh, one question for you. When you, uh, improve the evaluator by, like, reading the logs and improving it, is that, uh, sort of like on a per project basis or more of a secret sauce that you reuse across project?

[40:35](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2435s) The goal, the goal was very much to try and do this in a way which was reusable, right? Like, I think anyone can tune this in a way that's, that's creating, you know, a very specific type of app.

[40:45](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2445s) That's fine. At that point, it's not that different from, you know, going ahead and just prompting Claude Code yourself and, and doing it, right? I think there were just-- the, the key was, like, what are the common patterns, uh, that you can kind of draw across the model weak points, right?

[40:58](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2458s) So talking to that kind of front-end design piece, we knew, like, what we thought good design would be, right? You could give examples like, this is what, you know, um, a, a really beautiful product looks like.

[41:10](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2470s) This is what AI slop looks like, right? Um, and that generalizes quite well. So yeah, this was all around web apps, but it could quite easily apply to, to other kind of things as well.

[41:21](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2481s) Thanks for... Oh, test. Uh, yeah. Uh, thank you for presentation. Very interesting. Uh, I-I was just wondering, what is your view on, um, uh, concept of dumb zone and smart zone of a model?

[41:41](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2501s) So I understand, like, before it was around forty percent. Now with one million contexts it's about one hundred K, is what I understand. And the way how I understood Ralph loop, Ralph loop was designed is to kind of negotiate this problem.

[41:55](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2515s) So basically, we're keeping the model always in a smart zone. So basically trying to, like, slice a task below a hundred, so it exe-execute the task within the hundred context zone.

[42:06](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2526s) And what I understand from your, your presentation, you kind of like advocating not to use it anymore because we can now rely on compaction handoffs and so on.

[42:15](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2535s) Is it like something you're suggesting to do, or would still-- is like a Ralph loop model still has its own place given the smart and dumb zone, uh, concept?

[42:29](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2549s) Yeah.

[42:29](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2549s) Yeah. Well, I suppose from Ash's presentation, um, and mine, you see that the one million context window is now GA, and so you have sort of a brig-bigger context to use.

[42:39](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2559s) Uh, the models are more agentic, so they can sort of maintain coherence for a longer period of time within that context window. And that actually, with the release of 4.6, we decided to move from new context windows to just a single long-running continuous session with compaction.

[42:55](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2575s) So I think, I mean, the-- whether or not you use multiple fresh sessions or just one long-running one is probably still up to your use case and your evals, um, depending on what you, you're seeing is working best.

[43:08](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2588s) But at least for sort of this general purpose, um, generator-evaluator pattern with Opus 4.6, we saw that it was possible to use a single session. I don't know if you wanna add to that.

[43:18](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2598s) I think, I think it's also just like a temporary problem, right? Like, context rot is, you know, a failing of like today's models to some extent, uh, and much less so than, you know, even just one model generation ago.

[43:31](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2611s) So is there a place for, for, um, you know, the type of thing which you're discussing? I think yes, uh, depending on use case, but, you know, it's not like a-- it's one of those pieces which I'd look at as like, okay, as soon...

[43:44](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2624s) You know, I'd be, I'd be kind of hunting for the model release where I can kind of strip it out. Let's put it that way.

[43:53](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2633s) I always have a lot of FOMO around Playwright. I mean, you said Playwright MCP. There's Playwright skills.

[44:00](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2640s) Do you-- Can you speak to how to improve the Playwright? 'Cause like, I imagine I would like to like have my browser open, and then I can see the model working through it, and then maybe I could steer it, you know-

[44:13](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2653s) Uh-huh.

[44:13](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2653s) ... with a few tabs open. But like, yeah, what-- Is there some innovation there I'm missing out on? Or is, is Playwright MCP really... Do you recommend people use?

[44:24](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2664s) I mean, Playwright MCP or just use the Claude for Chrome MCP, which is like a, a slightly more robust thing, I guess, around browser control. I mean, I don't know why you wanna watch it do things.

[44:36](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2676s) I mean, you can, but I think that's like a, a trust gap, right, today. Like, you know, the whole point of what we're trying to get to do here is, is like

[44:43](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2683s) you set something off, uh, you trust it to do it, do the work, and test it, and you have the confidence that it's doing it correctly, and you come back to it.

[44:50](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2690s) Um, and that's where, you know, yes, there's gonna be some iteration at the beginning where you're like watching, reading the traces until you get to a point where you can trust it.

[44:56](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2696s) But, um, at least internally, right? Like when I'm, when I'm doing full stack app dev, um, I have got to a point now where I'm like, okay, with Opus 4.6, I can like reliably trust the model to go ahead, read, um, network errors, um, uh, uh, console errors, actually navigate an app, zoom in where it needs to.

[45:20](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2720s) Um, the vision is now good enough on these models that it can like identify overlapping text on elements and things like that, whereas that just wasn't the case, uh, uh, until realistically the last, you know, generation of models.

[45:33](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2733s) So yeah, I would, I would recommend. Um...

[45:45](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2745s) I'm curious, like with the generator-evaluator pattern, what happens-- Um, do you-- can you throw unlimited tokens at it or will it stop, uh, because the evaluator is not good enough?

[45:57](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2757s) Like, can you tell me more about that?

[46:01](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2761s) Sorry, do you mind clarifying? I kind of missed the beginning.

[46:03](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2763s) Yeah. So, okay. Let's say, um, I say, okay, create like a very cool game-

[46:08](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2768s) Mm-hmm.

[46:09](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2769s) um, with some features. You have the generator-evaluator pattern that, um, creates like contracts, builds the apps.

[46:19](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2779s) If I, um... Then it will give me back something, right? Um, can I restart it again and say like, okay, uh, make it better, I'm not, uh, happy about it and-

[46:32](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2792s) Mm-hmm.

[46:32](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2792s) -generator-evaluator will pick-- the pa-pattern will pick it up and make it better?

[46:37](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2797s) Yeah.

[46:37](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2797s) Or will the evaluator be not good at one point and just say like, this is it?

[46:44](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2804s) Um, I think that's... I mean, one, first of all, like if you want like a some, some level of human in the loop in this process, that's, that's like, you know, just implement hooks at some point, some point in this, in this loop.

[46:55](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2815s) Um, I think the bit which was kind of surprising to us, um, uh, was with this, this general pattern, and especially with the kind of 4.6 line of models, both Sonnet and Opus, it was extremely willing to like throw away everything.

[47:11](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2831s) You know, even if it had done kind of 10 passes at something,

[47:14](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2834s) it was kind of very happy to just like throw it all away and start from scratch if for some reason it wasn't able to like hill climb against the rubric of the evaluator in a kind of effective way.

[47:24](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2844s) Um, and so that's why kind of when we're kind of-- when we were playing with this kind of thing, we didn't naturally like lean towards having, um, some kind of resume or human-in-the-loop, uh, type intervention system, I guess.

[47:40](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2860s) And we didn't really observe-- We expected to, but we didn't really observe, um, that kind of behavior which you are talking about, where it kind of just like evaluates like, uh, just give up.

[47:50](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2870s) Let's just like pass it on, shall we say. Um, yeah. It was just much more willing to like throw away everything and, and restart, and that was just the behavior which we never saw when it was the generator itself almost kind of being proud of its own work and being like, "I'm not gonna restart this whole thing."

[48:05](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2885s) Um, so yeah. I mean, there, there's been an example which I've seen where the evaluator is like it kind of gets fed up and is like, 'Right, this approach you're taking just obviously isn't working.

[48:15](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2895s) Can you just like delete everything and restart?" Um, which I don't know about you guys, but vibe coding regularly, I often, I often do, uh, uh, as a human to like, you know, just benefit from fresh context windows, not have to deal with an, an already messy code base, et cetera.

[48:29](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2909s) So it's quite neat seeing models now also kind of, uh, get to that point.

[48:35](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2915s) I'd also just briefly add, obviously, you can then open that code base in Claude Code and continue where you left off. Um, sort of goes without saying. And I think we're generally thinking about what the workflow looks like, if it's sort of more back and forth, um, 'cause there's sort of the extreme of build me a really

[48:52](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2932s) complex gaming application that you don't know, is it gonna take three hours, is it gonna take twenty hours? Um, it's a bit unclear, so maybe there's sort of something in the middle that's, like, more of a, yeah, a feedback loop.

[49:04](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2944s) Hey, how you d- Oh. Hi. Um, I really like the idea that you have of, like, you know, there's a,

[49:12](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2952s) there's a human element here, whereas, like, you know, a PM, engineer, evaluator, um, PM role is a lot of the time, it's like scope creep and keeping the time going and stuff like that.

[49:24](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2964s) But you're just, like, letting this off. You're letting engineers go play in the sandbox-

[49:28](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2968s) Yeah

[49:28](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2968s) ...for ages. [chuckles] Um, is there a harness loop that needs to go back to the planner eventually? Does it need to move again?

[49:36](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2976s) Um-

[49:36](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2976s) I feel like that's-

[49:37](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2977s) Well, maybe because we're engineers, we just decided, like, ah, screw the PM-

[49:40](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2980s) Yeah, yeah

[49:40](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2980s) ...we'll just shove it to the side.

[49:41](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2981s) You guys need a PM. [chuckles]

[49:44](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2984s) We actually-- Well, this is where the kind of, like, that kind of contracting piece, uh, between the, the,

[49:51](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2991s) the kind of, uh, evaluator a-and the builder worked quite well. For context, in that, we typically, like, insert the main spec that was generated by, like, the PM per se, uh, into those sessions regularly, so that, you know, it's always a reference point, um, for, like, okay, this is what we're still actually trying to build.

[50:10](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3010s) And the main function of then the builder and the generator, uh, sorry, the builder and the evaluator is just to, like, figure out the exact feature set and tests and contracts per se that actually satisfy that spec.

[50:22](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3022s) Um, but the reason we don't is because we don't want the planner to be, like, a core part of this loop. It should be very high level. It should-- The, its purpose really is just kind of set out, like, kind of the hard outer lines of what this product could, could be.

[50:42](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3042s) Uh, but its job is not necessarily to come in and intervene and be like, "Actually, this is, like, an impossible feature. We should not do this," and, and, and edit itself.

[50:50](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3050s) Um, we kind of wanted to keep that context relationship between just, uh, just the builder and the generator. That being said, like, this loop, I've applied it in lots of different ways.

[51:00](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3060s) It doesn't have to just be, you know, one generator and one builder, right? Like, that adversarial kind of trade-off can be applied to, like, a workflow consisting of multiple separate agents, right?

[51:10](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3070s) Um, I don't know. It could, uh, if you're trying to do, um, I don't know, generate evals, let's say, you could use a similar harness. It would be like, hey, generate a, uh, it could be, like, planner, generate a synthetic, a generator for synthetic datasets, right?

[51:27](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3087s) Uh, with a QA agent. Then hand off to, uh, like an integrator, which, like, actually wires up something, also has a QA agent, then has, like, a final kind of a...

[51:35](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3095s) You can basically add this kind of generator-evaluator thing into a multi-step workflow. Uh, where each, like, builder maybe has, like, a slightly different function per se as part of a, a longer workflow.

[51:45](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3105s) So, there are different ways in which you kind of keep things on track depending on the task and break down, uh, this, this general pattern into slightly more specified,

[51:57](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3117s) you know, uh, tasks or workflows, if that makes sense.

[52:01](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3121s) Hi. Can you-- Uh, you mentioned that, uh, some of the later tasks could not possibly be done by an earlier model. Can you talk a little bit about your process comparing the tasks on the different models?

[52:14](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3134s) Like, do you fire off the same task on Opus 4.6, Opus 4.5, Sonnet? Or is this sort of artisanal, uh, co-evolving, uh, harness model, uh, set up, uh, obviating that?

[52:32](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3152s) Yeah, I mean, I suppose we walk through the history a little bit, and if you look at, say, the first blog post on long run-running agents versus the more recent one, um, there are some pretty significant differences there.

[52:43](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3163s) You know, one being what we were just discussing, that the initializer agent would build this super comprehensive spec of, say, two hundred different features. Um, and then, um, in, then the loop would have to actually go and execute against every single one of those features, which may lead to, say, incorrect design decisions, but it's sort of forced

[53:02](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3182s) into that behavior. Whereas I think now you're able to have sort of a more generic creative direction set with, say, Opus 4.6, and then just having this, this loop of the generator-evaluator.

[53:14](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3194s) But it, it does... Yeah, your model selection does inform your harness design very much so. Um, of course, in a perfect world, you could just sort of throw everything at, say, Opus 4.6, but if you have cost concerns, for example, maybe you do use Opus 4.6 for planning and then Sonnet 4.6 for, for the coding or the

[53:33](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3213s) execution. That's something that we, we tend to see quite frequently. Um, but again, if you're building specific sub-agents for each of these, you probably wanna have some evaluations to be able to understand for that model and that prompt how it's performing against that task, and then just optimize.

[53:50](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3230s) Do you have any advice on moving beyond sort of these one-shot applications to long-lived products where you're looking to make changes days, weeks later? And what sort of artifacts you need to persist to future instances to be able to know what has come before, what can I change, what should I change?

[54:08](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3248s) Yeah. It's something which we're working on. Um,

[54:11](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3251s) like, right now, like, we use, like, similar patterns for just a bunch of random stuff internally, shall we say. And so at the moment it's like, set this thing off, it's running, you know, um, on, uh, a remote server somewhere, um, and I'll just come back and check it, like, after this talk, let's say.

[54:27](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3267s) And then I kind of iterate on it kind of manually, uh, in code directly, like polish any rough edges, that kind of thing. I think-

[54:36](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3276s) In terms of the way that you're actually, like, setting up this harness, just having, um... This is why we kind of, uh, default to kind of using a file system as state, uh, for this kind of loop.

[54:47](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3287s) One, because it's just very easy for another model to come up and, and grep through and, and pick up what, what's been going. But one thing which I like to do is kind of embed little bits of prompting, uh, throughout this kind of loop, which basically tells it to write kind of learnings and state to, uh, some

[55:04](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3304s) kind of, uh, JSON file because the model doesn't kind of overwrite that too much. Um, and so the nice thing, uh, about that is you're basically just leaving, like, breadcrumbs for another model to come and pick up.

[55:16](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3316s) So honestly, the, the key thing for me is, like, how do I instruct this, this harness to leave crumbs for a human to come in and then use Claude Code on top of?

[55:26](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3326s) So generally it's like, hey, uh, the shape of that file might be like, uh, tried this, uh, evaluator found this bug, uh, implemented this fix, this fix worked. Yes, tick, and then continue.

[55:39](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3339s) And you have kind of like a timestamped, uh, kind of time log, if you will, of like everything the model has tried, the fix it's made and the final state.

[55:48](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3348s) Um, and then also, uh, having some sort of live updating kind of set of docs, if you will. Just very high level, here's the file structure. And then those two files, to be honest, are more than enough for Claude Code and a human to come in and start iterating on the app with.

[56:04](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3364s) But that's what we're doing at the moment.

[56:06](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3366s) Mm-hmm.

[56:13](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3373s) Perfect. Um, so it's very interesting to hear the-- Or yeah, first of all, congrats on the presentation. [chuckles]

[56:21](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3381s) Thank you.

[56:21](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3381s) Um, and then I was wondering, there are kind of two approaches, like you have the agent team where multiple agents interact with each other, and then the explicit generator critic, the setup.

[56:34](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3394s) But what are-- Like, because in sense, like the agent team has the same setup where the main agent instructs someone and then can act as a critic for the sub-agent.

[56:47](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3407s) But what are the current failure modes that causes us to still need the specific generator critic harness instead of just the agent, uh, team itself? And then what's your estimate of how many model generations we would need to just

[57:05](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3425s) completely rely on the agent team? Uh...

[57:09](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3429s) Mm-hmm. Maybe-

[57:11](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3431s) Is it clear?

[57:11](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3431s) I mean, I can-

[57:12](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3432s) Yeah.

[57:12](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3432s) I can sort of address the first aspect of that. So I mean, one of the limitation of-- Firstly, Claude Code is, is using the same harness that, that is the Agent SDK.

[57:22](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3442s) So you can-- technically you should be able to build this type of a pattern into Claude Code. Um, agent teams is a useful framework for potentially doing that because you could, say, have the, the generator and the evaluator sort of intercommunicating, or maybe it's the generator as sort of the main agent and, and the evaluator as, say,

[57:42](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3462s) a member of, of the agent team. Um, but I think it's, it's sort of evolved more so from that first blog post that I showed. I think that was like the, the result of that to some extent, to try and make that more generally available.

[57:56](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3476s) Um, but one of the things you're limited by obviously is like Claude C-Code would just have to run on your machine. I think with the Agent SDK, you can also just run it in more of a cloud environment and a sandbox environment for long periods of time and, um, without it, it failing, um, or you having to

[58:12](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3492s) run like caffeinate on your machine. Um, but I think, yeah, Claude Code is a good testing ground for building out any of these types of harnesses to experiment and explore and see what works before maybe you build it into the Agent SDK and then actually deploy it as its own application.

[58:29](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3509s) Um, and yeah, I, I mean, again, I would just experiment, see if agent teams is something that makes sense for you or if maybe just using regular sub-agents or some other framing of it, it works better.

[58:40](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3520s) But yeah-

[58:41](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3521s) Yeah, I think-

[58:41](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3521s) ... people are using agent teams like a, a ton. I don, I don't know if you-

[58:45](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3525s) Yeah, well, this is the thing is like I don't think we have like a super strongly opinioned viewpoint on like, um, what is the best at any, you know, sort of at any given moment in time.

[58:54](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3534s) That's why Boris always like updates his tweets like, "This is what I'm doing now." Um, like agent teams was something which a bunch of people loved internally. Um, uh, and so we were like, "Okay, let's ship it.

[59:06](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3546s) Let's see what people think about it in the field." Um, I'm not saying we will, but it, you know, we regularly unship things as well. Um, and I do see the generator evaluator kind of pattern as like a, a subset of that, like teams approach to thinking about sub-agent design.

[59:21](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3561s) Um, not necessarily like contradictory to it per se. You know, you can imagine like, you know, classic way in which teams breaks down is like, you know, front end, back end, um, some sort of integrator between them, like sub-agents.

[59:32](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3572s) Each of those probably deserve their own kind of critic, um, uh, a kind of agent pairing with them, for example. Um, so you can kind of see how the two concepts like overlap.

[59:42](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3582s) Um, just the general idea behind this is, you know, most people when they're running Claude Code at the moment, their goal isn't to like one-shot an app over like six hours.

[59:53](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3593s) And so that isn't necessarily the primitive which we like by default like ship, uh, there. Um, so yeah.

[1:00:03](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3603s) Yeah. Sorry. One thing I was wondering, have you also tried like a critic that gets the context of the generator, then you feel like if it has some clue about the traces of the agent or like the executor?

[1:00:19](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3619s) Yeah.

[1:00:19](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3619s) Is that currently the case in the, the critic?

[1:00:22](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3622s) Uh, we u- we use like a handoff plan. I, I would be very hesitant of that. We did try this, but this is the whole like muddying of, of like thoughts between the two, two model streams.

[1:00:34](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3634s) I think it's actually much more effective to just let it judge the output, um, and just provide. Instead of being like Hey, you made a misstep when building this by doing X, and that's what's resulting in this issue.

[1:00:45](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3645s) It's much more effective to just have the evaluator to be like, this is an issue, and then let the generator purely reflect on its own work and then try and figure out how to fix that issue.

[1:00:53](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3653s) Um, otherwise you kind of just see-- We found that

[1:00:58](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3658s) it's very easy for the model to, like, kid itself if that something is working or not, and that feed into the evaluator as well.

[1:01:04](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3664s) Last note on that. I think it would then be interesting if you-- for the training team-

[1:01:11](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3671s) Yeah.

[1:01:11](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3671s) If you could train, like, the, the generator to predict what a critic currently said.

[1:01:16](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3676s) Yeah.

[1:01:16](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3676s) Like to, to have it be more honest about what it did and stuff.

[1:01:20](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3680s) Maybe we'll work on that. [chuckles]

[1:01:25](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3685s) Um, I want- I wanted to ask more about traceability. Like I use, um, superpowers or like my own prompts to generate like multiple sub-agents to implement my, let's say my software or app.

[1:01:39](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3699s) But what happens is like I don't really know... I want to go back and see where it actually went wrong even. But then I'm not able to figure out how to find those traces.

[1:01:49](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3709s) How-- What do you use for traceability is my question. When you have so many, like five, six agents running in background like, um, yeah.

[1:01:57](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3717s) Um, to be honest, a lot of it is just reading through traces by hand. Um, we do a lot of that, I would say at Anthropic in general, just like reading through traces by hand.

[1:02:09](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3729s) Um, we also just like have, you know, hacked together various things where we, you know, point Claude at, uh, a bunch of traces, um, uh, with some custom prompts, uh, to try and identify like issues with the loop, like this is where it veered off and whatnot.

[1:02:25](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3745s) Um, we kind of use that as like a first pass, I would say maybe to just kind of like see where something w-w-where like where something might have gone wrong.

[1:02:33](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3753s) But to be honest, by far and away the, the, the best approach at least that we use internally is just, just reading, reading the traces by hand. Um, only then do you kind of like truly get to kind of relate to what the model is trying to actually do.

[1:02:45](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3765s) Um, yeah.

[1:02:51](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3771s) Thanks for the talk. Um, I have a few questions. Uh, first of all, how do you measure the quality of a harness-agent pair? Is it-- It feels like a vibe check, like it's a greenfield, uh, let's build an app.

[1:03:05](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3785s) Mm-hmm.

[1:03:05](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3785s) Um, but let's say you're, uh, you're going into a new project, maybe brownfield. Um, it feels like a vibe check or some kind of art. Can you make it more scientific, or is that just not feasible?

[1:03:19](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3799s) I mean, the way that we've thought about it at least, right, is like we specify the rubrics in kind of extreme detail at the kind of generator and evaluator level, right?

[1:03:28](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3808s) So we talked about, for example, those four kind of criteria. That's very high level, the rubric which we use for like design taste, let's say. And so

[1:03:36](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3816s) we set those up for various bits of this app, right? So that can be just for the design element, maybe another piece for like how we think about, um, uh, kind of API design, let's say, um, um, code quality, whatever.

[1:03:50](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3830s) And we kind of use those as the, uh, kind of various sort of rubrics which we're hill climbing against, right? And then the evaluator's job is to, you know, encourage the builder to hill climb against those.

[1:04:02](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3842s) And so for any given app or output, we have like a signal of this is where the model started on those, those kind of criteria, and this is where we've kind of ended up.

[1:04:12](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3852s) Now, that's less useful for like kind of, like you said, working on, um, kind of newer code bases, but it still applies, right? Like you could point-- You just have to start the loop a different way.

[1:04:22](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3862s) Um, you would just point the evaluator at a given code base, um, and be like, "This is where we are now." And then, uh, uh give it the, the spec of what you're trying to achieve, and then let the loop kind of iterate against those kind of criteria.

[1:04:36](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3876s) So there isn't like a necessarily a one set of evals at the very end. It's kind of like here are the criteria for what we think good looks like, then letting the, uh, evaluator and the generator come up with a set of kind of tests, uh, or contracts that it needs to satisfy, and then letting it, just

[1:04:52](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3892s) as the harness, hill climb against those. Um, that's not super comparable across different products and runs, um, but it's, it's very useful for, for, yeah, within a product or run.

[1:05:03](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3903s) Also this, um, this particular pattern is great for greenfield, like you said, but it's quite opinionated. You know, it might be using React, like Postgres as a database and Node on the back end, but your brownfield app might be using something totally different.

[1:05:16](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3916s) Or the rubric that we've created for what we think, you know, good sort of design patterns are would-- might be totally different in your project. So I think that's why we're proposing this as more of a pattern that you would then, um, tailor towards, you know, your application.

[1:05:31](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3931s) Thanks. Um, one follow-up question. Oh, does it work? Yeah.

[1:05:35](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3935s) It can.

[1:05:35](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3935s) Um, do you use, uh-- Do you like direct the harness individually, and how do you cooperate as a team on that? I find it's very hard to like, uh, when I share my screen and I'm working conversationally, it's very hard for people to keep up.

[1:05:51](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3951s) And the other way around, I find it cumbersome to dictate what to prompt. Uh, how do you cooperate as a team? Do you have like team-owned harnesses?

[1:06:01](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3961s) Um...

[1:06:04](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3964s) Is it maybe a good feature for Claude Code? [laughs]

[1:06:07](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3967s) Um, yeah, maybe. May-- I, I think we, we probably do have work to do on that, right? Like, I think like, um,

[1:06:17](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3977s) quite often what happens internally is like, you know, people come up with these ideas, and then they're generally quite bottoms-up adopted by different teams. And, um, it's then the job of the kind of original, you know, uh, idea holder, shall we say, which was Prithvi in this case, to kind of maintain it and make it kind of

[1:06:32](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=3992s) composable and generalizable for different teams. And different teams will adapt it and, and you know, uh, make it useful for like their section of a code base, let's say.

[1:06:41](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4001s) Um, but we don't have any like Good things in that terms. I think like, you know, even just observability, like some of the people talked about, right? Is like a, um, generally speaking, a thing which is not fully solved yet for these, like, ultra-long running, uh, agents.

[1:06:56](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4016s) And yeah, interesting area of kind of greenfield software to explore.

[1:07:02](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4022s) Yeah, that is, that is an interesting one, whether it should be sort of a collaborative experience in, in Claude Code or even Claude.ai. I think in just leveraging software engineering best practices with version control and making your commits and pull requests, or if you're working on your own using something like Git worktrees so that you're not overriding

[1:07:20](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4040s) the f- the file system on multiple different features all makes sense. But yeah, I think when it comes to collaboration, maybe it's something that, you know, doesn't happen quite as much because people just build these projects, as Ash said, from the ground up and then sort of pr- you know, pr-present them to the rest of the company.

[1:07:40](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4060s) Um, hi. Uh, Jose from Mercedes-Benz Research and Development here. Hi, thanks for the talk. Um, while looking at it, I thought, okay, it looks a lot like a Scrum team, a feature team working l- for longer times, uh, on a, on a product.

[1:07:57](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4077s) And I was thinking, um, how does human-in-the-loop look like in that scenario? Um, because it-- you have-- you had this kind of sprint. Uh, have you thought about a sprint review kind of moment where y- where you, as a human, get asked, "Oh, hey, here's what we built the last two hours."

[1:08:17](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4097s) Yeah.

[1:08:18](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4098s) How's it looking like for you?

[1:08:20](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4100s) Yeah. Should we subject our agents the same trauma that like engineers go through, [laughing] um, of, of, of, of Scrum review? Uh,

[1:08:29](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4109s) I mean, like the whole point of this general-- the general idea which behind this talk and also what we're trying to do is like trying to be as like AGI-pilled as possible, right?

[1:08:37](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4117s) Like how do we build harnesses where we don't need a human-in-the-loop, right? Like, what does that look like? Are we using this today for everything? Obviously not, right? Um, uh, but the goal is, you know, this is, this is a technique or a pattern which should extend very nicely such that you, you don't have a human-in-the-loop for

[1:08:52](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4132s) most things. If you did, right, it's like, uh, you know, hooks is probably the main primitive, uh, to just basically inject, uh, uh, given some sort of specific type of stop condition, let's say, with an evaluator, um, uh, to basically like hand back to human, allow some kind of developer message input, and then continue the loop, uh,

[1:09:11](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4151s) would be like kind of the simple way to implement it. But yeah, to be honest, we're kind of exploring this from a

[1:09:20](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4160s) what can we do fully autonomously kind of approach, as opposed to thinking this as like, here's Claude Code and, and like, how do we make this like, you know, more powerful per se?

[1:09:29](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4169s) It's very much like a kind of more greenfield exploration of agent design.

[1:09:33](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4173s) No, no, of course. It's just like, um, if, if, if I would get the chance to review it maybe a few hours in, then I might be able to steer it in a ba- way better way-

[1:09:44](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4184s) Yeah

[1:09:44](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4184s) ... so that eight hours later, it's more like the one kind of project I would like to have.

[1:09:50](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4190s) Yeah. I mean, I get what you're saying. I think the question then is, is like, should that be like a permanent feature of the harness, or is that just like a, a, a, a thing which you should have like kind of basically prompted around when building the harness, right?

[1:10:02](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4202s) So we would have that, right? We would run this, this, this harness on loop, um, and we would have, you know, we might spin up like ten generations of different things, and like three of them succeed and seven of them fail in like random ways.

[1:10:15](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4215s) And then we would just sit down with those seven, read through them, uh, adjust the prompting of the main harness, and then, and then try again. And until we get to a point where we're like quite happy leaving it run, uh, leaving it to run fully autonomously.

[1:10:25](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4225s) So ultimately, that's still the end goal for us, as opposed to being like

[1:10:29](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4229s) basically giving up on the harness and being like, "Okay, we'll just insert a human here to, to like cover for any kind of steerability issues and stuff." We'd rather embed that and bake that into the harness itself, um, in the first place.

[1:10:46](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4246s) Have you used this to build anything like sort of like non-greenfield or I guess like production, like anything in Claude Code itself? Or like h-have you used it for actual features and, and seeing it to the end?

[1:11:00](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4260s) Um, I think, I mean, this does mostly extend to greenfield projects. I think for brownfield, maybe you do need a little bit more control, um, as you're starting to build out your own rubrics and, and patterns.

[1:11:13](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4273s) Um, I mean, what we're seeing in brownfield is that if you look at the whole software development life s- life cycles, not just the coding aspects, that people are starting to use something like Claude Code for, it might be, say, there's like autonomous monitoring happen- happening.

[1:11:28](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4288s) Um, and then that could feed into, say, generating some kind of like issue or, or feature request that could then just feed into, um, an agent that would then go through to make the pull request, and then there's sort of a pull review, um, already happening, and then maybe you're just reviewing that before you actually merge.

[1:11:48](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4308s) So I think there, there are other ways to automate the whole software development life cycle, um, uh, in a brownfield project. But I think this particular pattern maybe without a lot of testing within your project and building, like customizing it for your project, it's probably more suited towards brand-new applications.

[1:12:06](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4326s) Have, have you built any greenfield apps that like, I don't know, like an internal tooling or, or anything like that that you've been using? Like not just a demo, sort of like...

[1:12:14](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4334s) Yeah. Um, to be frank, I can't really like talk to like internal tooling too much, but a good anecdote of this was, um,

[1:12:23](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4343s) like a lot of the, the new and fun stuff that you see in Claude Code will, will like, um, uh, when I'm speaking to the team and working with them on, on stuff,

[1:12:33](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4353s) use a lot of the lessons from this per se. Like in, in like even just general hands-on, uh, Claude Code usage, the way that they prompt, you know, the main Uh, model to, to spin up a sub-agent, let's say, and, and, and go after something.

[1:12:48](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4368s) Or as kind of Andrew said, right, in kind of monitoring and bug-fixing loops. Like, you know, when generating a fix, like should you have a separate evaluator and a generator go after the same thing?

[1:12:58](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4378s) So a lot of these principles apply. Um, is it like, you know, one for one this? Maybe not, but it's like taking the good bits of this or whatever you think is, is kind of applicable to a certain space and field, and then kind of running with it in your own way.

[1:13:12](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4392s) Thank you.

[1:13:25](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4405s) Hi. When you say reading the traces, is that literally just like the raw output, or is this something more specific you've prompted it to like write this to file, these are the sorts of things I care about and I wanna see?

[1:13:36](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4416s) No, you gotta read the whole thing. Read the whole thing. I do think it's like a, a really important skill when building agents in general, is to like empathize as much with the model.

[1:13:45](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4425s) Um, this was like-- There's an interesting, uh, uh, anecdote which we used when we were building, for example, the agent harness for Claude for Chrome, um, which is our kind of browser use thing.

[1:13:56](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4436s) Um, and we would run this like experiment where like imagine if, you know, you were trying to navigate a webpage and click around where like, you know, you're effectively doing it with your eyes closed, and like every ten seconds you just opened it to see like a static page and then closed it again, and then had to

[1:14:09](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4449s) like do things. Um, and like really putting yourself in the shoes of the model, um,

[1:14:15](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4455s) is kind of like this kind of empathetic skill set which you need to develop. Um, and the only way to really do that is to like spend as much time with these models, but also, yeah, reading through line by line being like, "Oh, why did it think this?

[1:14:27](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4467s) Oh, I can kinda see why it did that." And then kind of adjusting the way you instruct it next time to, to do better. Um, but that's why I think Claude for Chrome is very good with just really just like spending a lot of time as a team, uh, closing our eyes [chuckles] and trying to navigate web pages,

[1:14:41](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4481s) for example. So, um, yeah.

[1:14:44](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4484s) Mm-hmm. Yeah, and I think then actually taking those learnings and putting them into, say, your prompt templates or your CLAUDE.md, or building a skill, or just generally understanding how to sort of avoid that type of behavior in the future.

[1:15:00](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4500s) I know Claude Code now has auto memory for sessions as well, so it's sort of constantly memorizing little things as it goes. Um, but yeah, you can learn quite quickly from reading some traces, like where things might be going wrong.

[1:15:13](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4513s) Cool. Should we wrap up there? Um, I think we have a few minutes left, but we'll be around in general in case you guys wanna ask any questions or just chat.

[1:15:20](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4520s) But otherwise, thanks for coming down.

[1:15:22](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4522s) Yeah. Thank you.

[1:15:23](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4523s) First session of the day. [clapping] [upbeat music]
