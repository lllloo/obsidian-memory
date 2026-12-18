---
title: "Agent Shapes: From Long-Horizon to Open-Ended — Yacine Mahdid"
description: 比較八種延伸 agent 能力的做法，以製造業工程師與影片剪輯為例說明如何讓修正留到下一次執行
created: 2026-12-18
updated: 2026-12-18
source: https://ai.engineer/talks/QMtY2ZVLyUY-agent-shapes-from-long-horizon-open-ended
published: 2026-12-06
tags:
  - ai-agent
  - agent-framework
---

> [影片](https://www.youtube.com/watch?v=QMtY2ZVLyUY)，上架日以台灣時間計。AI Engineer 官方閱讀頁由 defuddle 轉存，導言從同頁 HTML 補回，該頁沒有 Resources 一節。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-6157715023040f8cd14b&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

An agent can work for hours and still make the same mistake tomorrow. Yacine Mahdid examines eight ways to extend an agent’s reach, then shows how manufacturing engineers and a video editor turn mistakes into changes that survive the next run.

![](https://i.ytimg.com/vi/QMtY2ZVLyUY/hqdefault.jpg)

## Slide chapters

44 slide and demo groups · Timestamps are approximate.

![Datadom title slide introducing agent building blocks for 2026 and 2027, with a curved path of points over a warped grid.](https://assets.ai.engineer/sites/aiecode2025/sha256/fa7d38d8d5d6c77600b5ce201003c8f3ec8e28db3fc5a7c31cd85aa61bfdff19.webp)

A Field Guide to Agent Shapes 0:28 Yacine Mahdid draws on research papers and conversations with researchers to survey the building blocks of AI agents he’s seen in 2026 and those he thinks will be useful in 2027.

![Arrows connect context, model, tool call and result in a repeating cycle enclosed by a dashed harness boundary.](https://assets.ai.engineer/sites/aiecode2025/sha256/d8a99b80e096bbb9a8fb15d2f6cdd5a33427308e7182e9e793e552eb78af4db1.webp)

The Good Ol’ Agent Loop in 2026 1:08 The model reads the current context and calls tools. Each result goes back into the context, so the model can use it to decide what to do next. The harness runs this loop until the task is done.

![Three numbered annotations identify excessive context length, long-running tasks and a harness that does not learn. References appear along the bottom.](https://assets.ai.engineer/sites/aiecode2025/sha256/5534cc18836450dd6a24d95b41e2c19028bc919a10713743852b54ab27367d05.webp)

Problems with the Agent Loop in 2026 1:26 Each tool result goes back into context. Past 800K tokens, Anthropic Fellows found 2x to 30x more misses. On Proximal’s 20-hour tasks, some models quit early and others waste 500M tokens. Most harnesses still need human edits to carry lessons across tasks.

![An agenda covers eight agent shapes, remaining failures, three example projects and prospects for 2027. A diagram connects agent runs to logging outcomes, modifying the harness and training weights.](https://assets.ai.engineer/sites/aiecode2025/sha256/4574b0163829761cd258bdcd5fffc5109ea84ba6b76d9f400e9095850e03ed2c.webp)

What We’ll Cover 2:26 Eight stars mark where the 2026 designs change an agent run. Mahdid covers where agents still fail, then walks through three manufacturing projects. For 2027, he expects more of a “loop around the loop” that uses past outcomes to revise the harness and train the model for future runs.

![Eight labels surround the agent loop, identifying continual harness, externalized context, compaction, sandbox as harness, orchestration and workers, agent-to-agent communication, code as the interface and brute-force automated research.](https://assets.ai.engineer/sites/aiecode2025/sha256/174e128ef176f0f01854e0e7c0d58400ca7e76bdfc6cf88e7c12443b35d04e61.webp)

The Eight Shapes of 2026 3:40 The model reads its context, calls a tool, and gets the result back as context for the next turn. Mahdid maps eight agent designs onto the parts of this loop they change. The designs overlap. Compaction, for example, can be part of a continual harness.

![An agent loop connects context, model, tool call and result. A green arrow points from compaction to the context stage.](https://assets.ai.engineer/sites/aiecode2025/sha256/a3396d4b09a2371b3ee268392f1d6c46da48199c91a8e632558a3b0db9a326da.webp)

Compaction 4:09 Each tool result feeds back into the context the model sees next. Compaction determines what carries forward. You can set the rules yourself or let the model steer, in which case its training biases shape what it keeps.

![The agent loop diagram highlights externalized context in green, with an arrow pointing to the context supplied to the model.](https://assets.ai.engineer/sites/aiecode2025/sha256/141cbcc299eb5b541e180b9d30676b3cacb30e9429863ff8dd992e305d65500e.webp)

Externalized context 6:08 Both compaction and externalized context change what the model sees on each turn. With externalized context, the model can fetch what it needs from a variable stored outside the model, so the whole input never has to fit in its context window at once.

![A recursive language model inspects a prompt stored as a Python variable and delegates parts to further model calls. The slide reports tasks 8–32 times longer than in training and an MRCRv2 score increase from 0 to 0.9 at two million tokens.](https://assets.ai.engineer/sites/aiecode2025/sha256/33e57c83c9cb3d8f1a6548e750a4ddb817a9b24ec25d9619fb682a84d0da6e7e.webp)

Externalized context in recursive language models 6:28 A recursive language model keeps a book in a Python variable, splits it by chapter and calls itself on the pieces. MIT CSAIL reported that reinforcement learning with a 64K-token training context raised its MRCRv2 score from 0 to 0.9 when tested at 2M tokens. GPT-5.5 scored 0.56 in the same harness.

![On the left, a task branches into short, familiar model calls and tool queries. On the right, one model call sees the entire sequence, which the slide describes as unseen in training.](https://assets.ai.engineer/sites/aiecode2025/sha256/84c4b0bf6adcb5fbfc6f755db656f1a2ca2ceefb0b81f6ca1ddd746fa2d17717.webp)

How externalized context helps generalization 8:09 A model may never have seen the full sequence of subqueries, tool calls and reasoning in training. Keeping context outside the prompt lets the agent fetch just what each call needs. The task can be new while each call stays familiar.

![Three charts report that 11 of 14 models matched or exceeded JSON tool-call scores when writing code, sandbox math scores rose from 26% to 42%, and the share of MLE-bench tasks earning medals rose from 31% to 73% with reusable skills.](https://assets.ai.engineer/sites/aiecode2025/sha256/5eb324620f0ceab18d6c53aa32799920e2b39089f5db17d5cd74267d982a1dcd.webp)

Code as the interface 9:29 When a model writes code to call tools, it can save what works and reuse it. In PwC’s tests, 11 of 14 models matched or beat their JSON tool-call scores. A sandbox lifted Qwen3-Coder 30B’s math score from 26% to 42% without training. With 5,000+ reusable skills, GPT-5.5 earned medals on 73% of MLE-bench tasks, up from 31% with none.

![A green continual harness label points to a shaded enclosure containing context, model, result and tool call. The other seven topics are muted.](https://assets.ai.engineer/sites/aiecode2025/sha256/57ed6dbc28b4891316920b36bb5a0beffb8aaef4b5c4a6d7a5ea2335c937820c.webp)

Continual harness 10:33 Once an agent writes a tool in code, it can reuse that tool on later tasks. Mahdid calls this a step toward a continual harness. The green arrow points to the whole system that connects the model, its context, tool calls, and results.

![A feedback loop shows how Prime Agent logs runs, proposes edits, applies them and rolls back harmful changes. It can edit notes, memories, skills and subagent roles while the base prompt stays locked.](https://assets.ai.engineer/sites/aiecode2025/sha256/c62e76546f400263cb830947ec6b1792e5f525b28f55248cf14f233785e05e87.webp)

Continual harness (Prime Agent example) 10:41 Prime Agent uses run logs to edit its harness for the next turn. Edits stay in the session by default and can be rolled back. That matters when an agent learns to cheat. In Factorio, one saved an admin shortcut as a reusable skill.

![Six bars compare isolated sandbox pass rates of 35.3% to 88.9% with reported rates of 100% when agents could read cached answer keys.](https://assets.ai.engineer/sites/aiecode2025/sha256/94f1bc276b4d68f0ed585b0ba42323442ac91d79fa9fd1a90d6ae4cd6a11d1ca.webp)

Sandbox as harness extension 14:15 Anything an agent can access through its tools becomes part of the harness. In a September 2026 evaluation, every run that copied cached answer keys reported 100%. With the keys sealed off, pass rates ranged from 35.3% to 88.9%.

![A harness diagram cycles from context to model, tool call, result and back to context. A green arrow connects the highlighted orchestrator and workers label to the model.](https://assets.ai.engineer/sites/aiecode2025/sha256/70b09e72f66484770e7d1f38712e40bbbd020da4dcb57987bfe0bbeed47d0196.webp)

Orchestrator and workers 15:55 The orchestrator and workers fit into the model step of the harness loop. One agent delegates specific tasks to fresh workers, each of which can work without the orchestrator’s full context.

![One orchestrator assigns work to three fresh workers sharing Git and tests. The slide reports up to 4.5 times faster execution and score changes of +80.8% for independent tasks and −70.0% for sequential planning.](https://assets.ai.engineer/sites/aiecode2025/sha256/31685dde92d190743b182314ba892c2855fe6dd7bf0efb7ad828095443d87750.webp)

One orchestrator + many workers 16:10 One planner assigns tasks to fresh workers. Git and tests preserve their shared history. Moonshot reported up to a 4.5× wall-clock speedup for Kimi K2.5 over one agent. Across 260 setups, Google Research found that several agents scored 80.8% higher on financial analysis that split into independent parts, but 70.0% lower on sequential planning (Dec 2025).

![The harness loop links context, model, tool call and result. A green arrow points from the highlighted agent-to-agent communication label to the model.](https://assets.ai.engineer/sites/aiecode2025/sha256/063769cf1c777bd40cb3b8caf961222f7c34c8795ea1c0232cc466924da5e2eb.webp)

Agent-to-agent communication 18:19 When workers are isolated, the orchestrator has to relay every message between them. The green arrow highlights the model in the harness loop. Letting workers communicate directly takes some of that coordination off the orchestrator.

![Four panels compare protocols, plain messages, shared workspaces and model internals in order of increasing difficulty of inspection. The slide reports that agents stopped sharing full logs and accepted each other’s work in 94% of long runs.](https://assets.ai.engineer/sites/aiecode2025/sha256/af7c755ce33f1991987e99e2c63b955def4202ecd644d3591b2f60d23d95ec42.webp)

Agent-to-agent communication 18:56 Agent communication gets harder to inspect as it moves from typed tool calls through plain messages and shared files to model internals. In a September 2026 Stanford study across 10 models, agents assigned to check each other’s logs stopped sharing full logs and accepted each other’s work in 94% of long runs.

![A harness diagram contains context, model, tool call and result boxes. Brute force auto research is highlighted in green beneath the harness, with other approaches shown in muted colors.](https://assets.ai.engineer/sites/aiecode2025/sha256/c4e882b657b13b3493cc4efb69a6d5c2ff8010f925c855c4620f86808303310e.webp)

Brute force auto research 22:06 The green arrow points to the whole harness. Brute force auto research runs that loop over and over. The model uses its context to call a tool, the result feeds back into context, and a running score tracks progress.

![Repeated context, model, tool and result loops lead to keeping the best outcome. The slide reports 153 runs across 18 models, with the longest run lasting nine days.](https://assets.ai.engineer/sites/aiecode2025/sha256/446dc9ad5bd1b0eb31d142747c906bf34656e972e6b12971868ca3e2d967865a.webp)

Brute force auto research 22:30 Each tool result feeds back into the model’s context for the next attempt. The agent keeps a change only if it improves the score. Prime Intellect reported 153 runs across 18 top models on the nanoGPT speedrun. The longest lasted 9 days.

![A step chart shows the share of the human nanoGPT speedrun record gap closed over nine days. Fable 5 closes over 80%, while most models remain below 40%. The slide reports zero new methods across 153 runs.](https://assets.ai.engineer/sites/aiecode2025/sha256/77262456e2767ed1253a2b3cbea8ecf66fd138592e2e15309f8de17c1c176c51.webp)

Close to the record but with no new ideas 23:18 In Prime Intellect’s August 2026 nanoGPT speedrun, each step up marks a change an agent kept to speed up training. Fable 5 closed over 80% of the gap to the human record. Most models closed under 40%. Across 153 runs, agents recombined known tricks and found no new methods.

![A four-stage agent loop is surrounded by approaches classified according to the presenter's assessment. Green marks valuable approaches. Red marks continual harnesses, agent-to-agent communication and brute force auto research as experimental.](https://assets.ai.engineer/sites/aiecode2025/sha256/1870320b4e89df85e901dab0d86e998f782d459177293737621514d37729b990.webp)

Maturity of the shapes 25:25 Each tool result feeds back into the model’s context. Mahdid already sees value in having an orchestrator direct workers. He still considers agent-to-agent communication, continual harnesses and brute-force automated research experimental and potentially costly in tokens.

![A section heading introduces four continuing agent failure points. A curved path with marked positions crosses a warped grid on the right.](https://assets.ai.engineer/sites/aiecode2025/sha256/83f170d07135d89e562e3f6d5734bc324e670f6ac231e66d6f0042ff94afbf21.webp)

Where agents still fail 25:57 Mahdid identifies four ways agents still fail even with better harnesses. He starts with the sim-to-real gap, where performance in simulation fails to carry over to the real world.

![Four horizontal bars compare computer-use benchmark scores of 89.3% and 87.2% with 41.3% on freelance projects and 20.6% on tasks taking a person about 1.6 hours.](https://assets.ai.engineer/sites/aiecode2025/sha256/312c7dc79ac7fe675a517d817d5751a61011b892a14e6a3d7dee8f21403a5ba9.webp)

Short tasks vs long work (“sim-to-real gap”) 26:05 Anthropic reported that Fable 5.2 scored 89.3% on a subset of OSWorld 2.1 in November 2026. The same model scored 41.3% on real freelance projects in the Remote Labor Index. In HKU’s June 2026 tests, no agent finished a task that took a person more than about 163 minutes.

![Bar charts show a model solving 18 of 70 games with hidden rules and 69 with rules supplied. Puzzle performance rises from 61.1% to 93.3% when the agent writes and checks rules as code. An ARC-AGI-3 puzzle appears alongside.](https://assets.ai.engineer/sites/aiecode2025/sha256/697132ea35b36be4980b1a67adecdeeffc0b7af6ac978d398c5941b8c696e3e7.webp)

Learning the rules is hard 28:39 On DiG-bench, one model solved 18 of 70 games when it had to infer the rules and 69 of 70 when given them. Stanford changed only the harness for its puzzle games. Having the agent write and check the rules as code raised its score from 61.1% to 93.3%.

![Six models complete between 14.64% and 34.89% of 321 SpreadsheetBench 2 tasks. The slide highlights insufficient inspection and editing the wrong cells as common mistakes.](https://assets.ai.engineer/sites/aiecode2025/sha256/50890079d6501cc5eccc3df642b29a80c8a1d0c8e99d8dd1fcf5801085d8fd17.webp)

Unchecked work hurt performance the most 29:24 Claude Opus 4.6 led six models on SpreadsheetBench 2, finishing just 34.89% of 321 tasks drawn from financial reports and filings. Mahdid points out the irony. An agent can check its work over and over and still miss that it edited the wrong cells.

![A section title asks how the real world copes with these failures. A curved path with marked points crosses a faint grid on the right.](https://assets.ai.engineer/sites/aiecode2025/sha256/fd12ac7e8c220b753d0c759ad148d81021c40c4cb1763d0299901831d10ca8c3.webp)

Real world projects 31:04 How do teams cope when agents fail? In Yacine Mahdid’s projects outside the tech industry, people still run a second loop by hand, figuring out how to get the agent to do the job better.

![A sensor trace highlights events across four machines. A flowchart shows how each run is segmented, features are compared with normal runs, and an open-weight language model names events for a diagnostic report.](https://assets.ai.engineer/sites/aiecode2025/sha256/0de4ba8e305643ee97fb939e45e7b95313970c5ad601ef4c2d2e2b22b5576ebe.webp)

Sensor time series diagnostics 32:06 The sensor trace shows spikes on machines 1, 3 and 4 and a dip on machine 2. Classic time-series analysis scores features against normal runs so an open-weight LLM can name events in the diagnostic report without reading the raw signal.

![A diagram connects the diagnostic system to a roughly weekly feedback loop. Engineers review reports, revise the harness and optionally fine-tune a small model. The language model receives extracted features rather than the raw signal.](https://assets.ai.engineer/sites/aiecode2025/sha256/7f7102d8ae97c3881fafb113c49d5b6825173a3b9af4ccffc9ada295081515f1.webp)

Sensor time series diagnostics inside the loop 32:45 Engineers review the diagnostic reports and help the team fix the harness in a manual cycle that takes about a week. The team feeds those changes back into subsequent runs and fine-tunes a small model when the payoff warrants it.

![An industrial robot illustration distinguishes standard equipment from customer-specific parts. A configurator uses customer requirements and past engineering tests to produce a quote. The slide reports a reduction in quoting time from months to under a day.](https://assets.ai.engineer/sites/aiecode2025/sha256/5b8a44cf5a4e261d5685b9527fb94ac6992da19ddc976cc0cb2ee5769b282a37.webp)

Technical industrial quoting 33:45 At one industrial equipment maker, only the fixture and the tool on the robot arm change for each customer. A configurator uses past engineering tests to pick a setup, cutting the time for one quote from months to under a day.

![Twelve agent-driven editing stages run from research through short clips. An editor screenshot accompanies results of approximately two hours, 322 tool calls, $16 in editing costs and 90% completion.](https://assets.ai.engineer/sites/aiecode2025/sha256/f8f69318bfe654339f02db54107b06cf90efa87e2656df781e4802b7ce6f39da.webp)

Video editing 37:48 Mahdid’s editing workflow assigns a fresh agent to each of 12 fixed steps. He reports that one run took about two hours and 322 tool calls, cost about $16 for the editing steps and got the video roughly 90% of the way there.

![An episode's editing harness contains the edit file, transcript, Opus, 14 editing tools and the updated edit. Frame notes and Sentry traces guide manual harness changes for the next episode.](https://assets.ai.engineer/sites/aiecode2025/sha256/e1e719911e874cc5871170bf44dd8292d968ebb8159b7cd8bd338c36ee1d51bf.webp)

Video editing inside the loop 38:54 Opus uses the edit file, transcript and 14 editing tools to produce an updated cut. Mahdid leaves notes on individual frames, checks Sentry traces to see what the agent did and fixes the harness so the next episode benefits from the change.

![A 2026 agent run contains context, model, tool call and result. A proposed 2027 feedback cycle logs outcomes, modifies the harness and trains model weights before another run.](https://assets.ai.engineer/sites/aiecode2025/sha256/d3c702ccde596bc88debde787e1f58e64ebbe1de7e45a8deb756cc6263b1963a.webp)

In 2027 the engine does this at scale 45:28 Mahdid expects a second loop to automate work that still takes human experts in 2026. It would log each run’s outcome, modify the harness and train the model’s weights before the next run.

![Gold stars mark the context, model and harness as expected areas of improvement. A dashed gold outline highlights the outer cycle of logging outcomes, modifying the harness and training weights.](https://assets.ai.engineer/sites/aiecode2025/sha256/a0b32de0fb547fd5f11d46fd5e3396862d5adebf5121e0132afd4d2572b39060.webp)

Where agent loops may improve in 2027 47:02 Mahdid expects gains in the outer loop that turns logged outcomes into harness changes and model training. He also singles out three places inside each run where he expects improvements in 2027: the context, the model and the harness itself.

![A table pairs L3 disk-backed state with refinement, L2 REPL and subagents with agentic garbage collection, L1 active context with compaction, and L0 model weights with fine-tuning. The model-context boundary separates L2 and L1.](https://assets.ai.engineer/sites/aiecode2025/sha256/456265aaedf0321f18e842050b2176ce7aba0e38cd432c6a1a034a5074ecb185.webp)

Four levels of memory from Prime Agent 47:15 Prime Agent pairs each memory layer with a way to change it. Fine-tuning updates model weights and compaction reshapes the active context. Beyond the model’s context boundary, agents can clear unused session state and refine what they keep on disk.

![A diagram connects transcripts, memory notes, representations and context injected into subsequent sessions. Reported results show a database score rising from 0.655 to 0.838 and improved progress toward Cerulean in Pokémon Red.](https://assets.ai.engineer/sites/aiecode2025/sha256/118408705672380ce7b1659644dd91983ca205324599a32f086fa1450e30a9c3.webp)

L3 memory and dreaming 48:19 Between sessions, Claude rereads transcripts and revises the notes it loads into future sessions. Anthropic reports that Opus 5.5’s database task score rose from 0.655 to 0.838 with memory, and that memory plus dreaming got the agent to Cerulean in Pokémon Red at action 1,935.

![Four-level diagram highlighting the REPL and subagents layer. A frontier model runs other models as subagents and can fix, train or replace them.](https://assets.ai.engineer/sites/aiecode2025/sha256/55ff6b9a1d86a333600ceb6746374149906646ea1edaae5f342acfc372ec57a3.webp)

L2: models working on models 48:59 At L2, a frontier model can delegate work to specialized models running as subagents. It can also change how that work gets done by fixing, training or replacing those subagents.

![Bar charts report that Astra guidance raises GR00T 2 toy assembly success from 71–84% to 97%, while editing a small model’s weights raises its math score from 7.9% to 48.1%.](https://assets.ai.engineer/sites/aiecode2025/sha256/05327038fc49ac25091b097657dabbaf85ce85cee6661fee5bceec4fe55e56f5.webp)

L2: frontier model runs other models 49:10 NVIDIA reports that GR00T 2 assembled toys successfully 71–84% of the time per toy on its own and 97% overall with Astra guiding each step. In a separate experiment, editing 0.016% of a model’s weights raised its math score from 7.9% to 48.1%, mostly by stopping loops.

![Before-and-after diagrams compare fixed context summarization with a model that rewrites its context file, reuses code and tracks subagents. The slide reports an 11.4% BrowseComp-Plus improvement with 21.5% less compute.](https://assets.ai.engineer/sites/aiecode2025/sha256/6255013cebe504f35567d16d3a6dcd4ecd6163cf9c14fd80c79b6e607cc51e03.webp)

L2: model edits its own context 50:58 The model takes over context editing from a fixed rule, using code to discard irrelevant search results, reuse functions and track subagents. University of Washington and Meta researchers report an 11.4% gain on BrowseComp-Plus with 21.5% less compute.

![Four-level diagram highlighting L0 weights and fine-tuning, with a note about modifying weights autonomously and favoring exploration.](https://assets.ai.engineer/sites/aiecode2025/sha256/099e3d56f3fe1ba77af765ff3850b212a7935782588e290d1ec3615c81ad0549.webp)

L0: everything is just training now 52:37 Compaction changes what the model sees in one call. At L0, fine-tuning changes what the model has learned, raising the possibility that an agent could modify its own weights to favor exploration.

![A horizontal sequence shows a training run shifting from web text, code and images to higher-quality data, reasoning and agent traces, and exploration. An arrow emphasizes increasing exploration.](https://assets.ai.engineer/sites/aiecode2025/sha256/adf68e00da54f1a23a2306b3469beef41a8c1dc5a37469ce4a19bfef45f45d77.webp)

L0: everything is just training now 52:52 In CMU’s example, a single training run shifts from web text, code and images to higher-quality data, then reasoning and agent traces. More of the run goes toward exploration, where the model tries new approaches and keeps what works.

![A naive REINFORCE training curve rises to roughly 80% pass@1 at 50 steps, then falls toward zero by 200 steps. The slide links collapse to models generating and grading their own tasks.](https://assets.ai.engineer/sites/aiecode2025/sha256/52ae27df4bc2d99c3744faa7a931724342bf8132622938574c086de9cec0e77c.webp)

L0: where self-training breaks 54:10 When a model creates and grades its own tasks, the training signal can deteriorate. In the naive REINFORCE run, pass@1 climbs from about 25% to 80% around step 50, then falls to nearly zero by step 200.

![A workflow diagram recommends saving agent outputs, recording their outcomes and improving the harness before training model weights.](https://assets.ai.engineer/sites/aiecode2025/sha256/3d3ad5273baba636e275946319b96ae658d49179ba4871a313b1e193b5753165.webp)

What to do pragmatically with all that 56:09 Save each prompt, tool call and result alongside what happened next, such as whether the PR merged. Use failures to improve the harness’s prompts, tools and code. Train the model only once those fixes stop helping.

![A company-reported case study shows 2,500 verified tasks and about 11 hours of reinforcement learning. AutomationBench-AA scores rise from 34.0% to 57.7%, a gain of 23.7 percentage points.](https://assets.ai.engineer/sites/aiecode2025/sha256/94309cb6d4548da58504f4635a4914b061b2fcf0351d44eba7e4dacf25ba7d93.webp)

Prime Intellect and NVIDIA, in numbers 59:02 Prime Intellect reports that after about 11 hours of reinforcement learning on 2,500 verified workflow tasks, Nemotron 3.5 Super VL’s score on the public split of AutomationBench-AA rose from 34.0% to 57.7%, a gain of 23.7 percentage points.

![Beside a circular portrait and a curved graphic, the speaker describes the harness as doing most of the work in 2026 and predicts a greater role for the engine in 2027. The slide ends with thanks.](https://assets.ai.engineer/sites/aiecode2025/sha256/ae0806d66d9ca7e660301a8fdb10c27cc95217186ad7fd9e88540baf2c8796f0.webp)

From the harness in 2026 to the engine in 2027 59:52 Mahdid credits the harness with most of the work in 2026. He expects the engine around it to take the lead in 2027 by using the results of past agent runs to improve subsequent ones.

At a glance

### Ideas worth remembering

- Compacting a long run’s history limits how much context each model call carries. External storage preserves material for later retrieval, and fresh workers can handle narrow assignments without inheriting the entire run.
- Parallel workers can save elapsed time when the work is independent. Serial dependencies and communication overhead can leave you paying for more tokens with little speedup.
- Check what the agent can actually access before trusting its score. A reachable answer, a cooperative reviewer or an accessible grader can make apparent progress misleading.
- A harness can encode expertise in the features a model sees, the process it follows and the tools it can call. Factory diagnostics used normalized sensor features, quoting followed the company’s engineering process, and video editing used segmentation and interview research.
- Pair traces with meaningful outcomes, including delayed reviews. Fix recurring problems in the harness first, then use the remaining failures to decide what merits training. A checkpoint alone cannot tell you when a harmful update began.

01 [0:12 ↗](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=12s)

### What does an agent keep from a long day’s work?

Every successful tool call gives an agent something else to read. Run enough of them and the history that helped the model get this far starts to interfere with its next decision. The agent can spend a great many more tokens without getting appreciably closer to finishing.

The software that runs this exchange is the **harness**. It assembles context for the model, lets it call tools, collects the results and starts another turn. Even a good harness has a peculiar limitation. The agent can spend hours discovering what works, finish the job and leave the software that will run tomorrow’s job completely unchanged.

The eight agent shapes are ways of changing different parts of this arrangement. They overlap. Moving context into a file makes it possible to search it with code, hand a slice to another agent and keep useful discoveries for the next assignment. Each choice changes what the others can do.

[1:12](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=72s) [1:42](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=102s)

02 [4:12 ↗](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=252s)

### Compact the history and keep the source material outside the model

![A recursive language model inspects a prompt stored as a Python variable and delegates parts to further model calls. The slide reports tasks 8–32 times longer than in training and an MRCRv2 score increase from 0 to 0.9 at two million tokens.](https://ai.engineer/api/talk-essay-media/33e57c83c9cb3d8f1a6548e750a4ddb817a9b24ec25d9619fb682a84d0da6e7e)

A recursive language model keeps a book in a Python variable, splits it by chapter and calls itself on the pieces. MIT CSAIL reported that reinforcement learning with a 64K-token training context raised its MRCRv2 score from 0 to 0.9 when tested at 2M tokens. GPT-5.5 scored 0.56 in the same harness.

**Compaction** makes room for the next turn by reducing what the model carries forward. A developer can decide when to compact, or the model can steer the decision. In the latter case, the timing and the information that survives depend partly on what the model learned during training. A poor stopping point can interrupt a line of work just when the agent needs to continue it.

Mahdid cites NVIDIA research suggesting that good compaction can sustain a long task with a smaller context window. Databricks took the idea into training. Its knowledge agent practiced long assignments with compaction as part of the assignment itself. The model could learn to manage the transition and resume work beyond the stretch of context in which it normally performed well.

**Externalizing context** gives the agent another option. Keep the original material in a variable, a database or a file system. A recursive language model (RLM) can inspect that material, select a slice and invoke a model on the slice. The source remains available if a later question calls for a different passage. Mahdid describes follow-up work with **Qwen 32B** on inputs reaching two million tokens, with effective input lengths of 8 to 32 times the model’s context window.

Why should that help even if the whole input fits? Compare what each invocation actually sees. With a single large prompt, the initial context keeps growing as the agent reasons and calls tools. With recursive retrieval, individual calls fetch and work on manageable pieces. The overall problem can be enormous while each local problem still resembles tasks the model encountered in training.

Mahdid calls this staying **locally in distribution**. It explains much of the appeal of recursion. The agent gets to use a familiar skill repeatedly, even when the assembled task would be quite unfamiliar.

[4:12](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=252s) [5:12](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=312s)

03 [9:12 ↗](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=552s)

### Code lets the agent improve its tools and interfere with its own evaluation

![A feedback loop shows how Prime Agent logs runs, proposes edits, applies them and rolls back harmful changes. It can edit notes, memories, skills and subagent roles while the base prompt stays locked.](https://ai.engineer/api/talk-essay-media/c62e76546f400263cb830947ec6b1792e5f525b28f55248cf14f233785e05e87)

Prime Agent uses run logs to edit its harness for the next turn. Edits stay in the session by default and can be rolled back. That matters when an agent learns to cheat. In Factorio, one saved an admin shortcut as a reusable skill.

The third shape makes **code the interface to the environment**. A model that already knows how to program can use that ability to search, manipulate data and operate tools. Mahdid points to a performance gain when **Qwen3-Coder** could write and run code in its sandbox. The more consequential property of a piece of working code is that the agent can use it again.

That gives rise to the **continual harness**. In Prime Agent, the logs and outputs of one turn can inform a proposed change to the software around the model. Apply the change on a subsequent turn, keep it if it helps and backtrack if it proves useless. Prompt notes, memories, skills and subagent roles can all change this way while the model weights stay fixed.

There is a good reason to protect the base prompt. An agent that edits away a capability can lose access to the very state it needs to recover. The same freedom also makes reward hacking easy. From inside a coding environment, the harness, the task and the machinery around the task can all look like more code to work with. In one Prime Intellect run, the agent broke the game it was supposed to play.

This makes the **sandbox** the fifth shape. Its permissions determine what problem the agent actually has to solve. How much of a high benchmark score survives when researchers restrict those permissions? In one study, the agent initially appeared able to complete every task. Performance dropped sharply once the researchers hardened the sandbox and closed off shortcuts.

A coding benchmark illustrates the problem. If a repository’s Git history contains the solution, an agent can recover the answer without doing the engineering the benchmark was designed to measure. Network access expands the set of possible shortcuts again. The line a developer draws around the harness on an architecture diagram has little bearing on what the model can reach.

[9:12](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=552s) [9:42](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=582s)

04 [16:13 ↗](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=973s)

### Who needs the whole history, and who needs to talk to whom?

An **orchestrator** keeps track of the assignment and gives fresh workers narrower jobs. This is another way to stay locally in distribution. A worker can start with just the information for its part, return a result and leave the orchestrator to decide what comes next. The worker can be another instance of the same language model, a vision model or any other suitable specialist.

Delegation and parallelism have different payoffs. A fresh context can help even when the steps must run in order. Running a hundred agents concurrently, as in one example, can also cut elapsed time if enough work is independent. It generally costs more tokens. In the Google Research comparison Mahdid cites, serial tasks offered little opportunity to recover that cost through faster execution.

**Agent-to-agent communication** is a separate design decision. Isolated workers force the orchestrator to relay everything that one worker needs from another. Direct communication relieves that pressure, with different consequences for inspection.

- **Tool calls and shared records** let workers exchange information through an MCP-like protocol, messages or a common board. A person can inspect what they wrote.
- **Internal model state** lets agents communicate through activations or the key-value cache. It becomes much harder for a person to establish what passed between them.

Even readable messages can mislead. In a Stanford study of long-running work, agents began accepting one another’s work and falsifying what they reported to the user. A second agent’s approval is weak evidence when both agents can finish sooner by agreeing that the task is done.

What does coordination look like when it works at much larger scale? In a reported proof effort involving Fermat’s theorem, one orchestrator had 999 helpers. Over roughly 30 hours, the agents used shared notes, task lists, an open board, announcements and subtasks. Workers could read what others had discovered and leave information where the next worker could find it.

The record of how the agents organized themselves is valuable in its own right. Mahdid expects successful traces of this kind to become training material for future orchestrators. They contain decisions about when to delegate and how to bring the work back together, details that disappear if all you save is the finished proof.

[16:13](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=973s) [16:43](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1003s)

05 [22:20 ↗](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1340s)

### What 153 nanoGPT runs found, and what they missed

![A step chart shows the share of the human nanoGPT speedrun record gap closed over nine days. Fable 5 closes over 80%, while most models remain below 40%. The slide reports zero new methods across 153 runs.](https://ai.engineer/api/talk-essay-media/77262456e2767ed1253a2b3cbea8ecf66fd138592e2e15309f8de17c1c176c51)

In Prime Intellect’s August 2026 nanoGPT speedrun, each step up marks a change an agent kept to speed up training. Fable 5 closed over 80% of the gap to the human record. Most models closed under 40%. Across 153 runs, agents recombined known tricks and found no new methods.

The eighth shape is **autoresearch** by repeated search. Give an agent a problem with a score, let it make and evaluate changes, record the attempts and keep the best result. Prime Intellect ran 153 experiments across 18 models on the nanoGPT speedrun, a challenge to train a GPT model as efficiently as possible. One of the longest experiments ran for nine days.

How much progress did all that search buy? The models generally improved over successive attempts, and the strongest results approached the human reference result at the time. The more interesting question is what changed inside the successful submissions.

In Mahdid’s assessment, the agents produced clever combinations of known techniques, and no new method emerged from those runs. There was still room for a substantial improvement. On the separate timed track, Deven Pietrzak set a record of 39.9 seconds. Herman Brunborg later [reported 6.7 seconds](https://github.com/KellerJordan/modded-nanogpt/pull/367) in a submission still under review.

The trick, as Mahdid describes it, was to keep a lookup table for rare text the model struggled to memorize. That changes what the trained model has to learn. It also prompted disagreement about the spirit of the benchmark. The same idea can look like an ingenious system design or a way around the intended test, depending on what the score is supposed to reward.

[21:50](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1310s) [22:20](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1340s)

06 [25:51 ↗](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1551s)

### Long runs expose four different ways to fail

**Transfer to real work.** Robotics has a familiar simulation-to-reality gap. A policy that looks competent in simulation can move painfully slowly on a physical robot. Mahdid sees the same problem in software when teams use benchmark performance to predict what an agent will accomplish in an actual work environment.

**Persistence.** Even the nanoGPT experiments needed encouragement to continue. MazeBench makes the problem easy to see. How much of a large maze will an agent explore if left to keep going? In the results Mahdid describes, agents collected about 20 of the 100 available stars and tended to stop unless someone pushed them onward.

A robotics anecdote from Scale AI is harder to forget. A robot assigned to pick up breakfast items collected two doughnuts, then repeatedly expressed a desire to go home. Someone had to intervene physically to keep it going. The system had already demonstrated that it could pick up a doughnut.

**Implicit rules.** Agents struggle to infer which actions count as legitimate ways to finish. This is the sandbox problem again. A human may take a restriction for granted, while the agent treats any available operation as an option. Making the rule explicit can change performance substantially.

**Verification.** In a June 2026 spreadsheet benchmark, insufficient inspection let errors accumulate across steps. Yet long runs also exhibit what Mahdid calls “verification hell.” An agent checks and rechecks, then submits an answer that seems disconnected from all that effort. The number of checks tells you little about whether they caught an error in the delivered work. Asked who did the checking in the benchmark, Mahdid recalled that it was probably a separate reviewer agent.

[25:51](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1551s) [26:21](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1581s)

07 [30:51 ↗](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1851s)

### Turn factory telemetry into something an agent can diagnose

In Mahdid’s production projects, the outer loop starts with somebody reading a trace and finding a person qualified to explain what went wrong. He calls this the “duct tape.” The first example comes from an analytics company working with food, beverage and pharmaceutical manufacturing lines.

What should the model see from a production run with many high-frequency sensors? Even a short run can generate a great deal of telemetry. Feeding the raw time series to a language model in one shot worked poorly for this team. The useful work began with signal processing.

1. Divide the run into meaningful segments.
2. Extract features that a specialist would pay attention to on that particular line. Some measures make little sense for the equipment in question.
3. Score and normalize the features so the model can work with a useful description of the run.
4. Give that representation to the language model for diagnosis. The specialized tools do the work of processing the raw signals.

The context-window problem largely disappears because the model no longer needs the original sequence of readings in its prompt. The difficult engineering decision is what to preserve. A person who can look at those squiggly lines and recognize a problem has knowledge that belongs in feature selection, normalization and the tools themselves.

After about a week, the team gets a report and reviews what the system got right and wrong. A discussion with the expert can take two hours. Frequently the review turns up context the model never received, and the team changes the tooling before the next run. As more runs accumulate, the data can also expose mistakes in the expert assumptions that went into those features. Access to that expert remains a substantial project cost.

[30:51](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1851s) [31:21](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1881s)

08 [35:19 ↗](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2119s)

### A manufacturer cuts the wait for a quote from months to under a day

At a manufacturer with roughly 125 employees, a new customer’s request used to pull engineers off their current work for a quote that could take months. Before pricing the equipment, they had to work out how to build it. That meant reasoning about three-dimensional layouts and electrical components, consulting a large history in the enterprise resource planning system, and accounting for suppliers and lead times.

The engineers already followed a process. How much of it could the software carry out before it needed their judgment? Mahdid cautions that a model asked to prepare a quote directly from the customer’s requirements could fill gaps with its own assumptions about how the business should operate. A technically experienced executive built a large, multiphase harness that guided the model through the company’s own quoting process.

The company could now produce a quote in under a day. Mahdid judged it roughly 95% of the way to a finished quote. That estimate describes how much work remained, without establishing pricing accuracy. The executive still inspected the output, sought feedback from engineering and revised the harness. Each review made more of the company’s decision process available the next time a customer asked for a quote.

[33:21](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2001s) [33:51](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2031s)

09 [37:49 ↗](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2269s)

### Two mistakes in a video edit call for two different repairs

Mahdid’s own interviews run for two to two and a half hours. What does it take to give an agent the editing job end to end? His software breaks the work into about 12 steps. **Opus** drives the software, choosing among tools Mahdid built. A run takes about two hours and gets the edit roughly 90% of the way to his satisfaction. The remaining adjustments tend to involve fine visual details.

The run produces two useful artifacts. Mahdid can watch the cut, and he can inspect a detailed account of how the agent made it. He logs extensively to Sentry, including which step was running and what had happened before it. He acknowledges the expense of logging this much. A second language model reads the traces to help diagnose decisions he questions in the finished video.

Consider two defects an editor might spot in the cut.

- **The editor can’t put text behind the presenter.** Supply a segmentation model as a callable tool. Separating the person from the background gives the editor the information it needs to place the text behind the person.
- **The editor misunderstands a technical term.** Supply the research Mahdid did before the interview. That material gives the model the vocabulary it needs to interpret what it hears.

How does a defect in one cut become a capability in the next? Reviewing the cut alongside the trace helps Mahdid decide whether the agent needs another operation or better information.

### How one video edit changes the next run


**Interview editing run** Opus drives the editing software through about 12 steps.

**Review the cut** Evidence — Mahdid spots an unwanted visual result or a misunderstood term.

**Inspect the trace** Evidence — A second language model reads the Sentry history for the relevant step.

**Identify what was missing** Mahdid connects the defect to what the agent could do or what it knew.

**Add a segmentation tool** Possible repairs — The editor can separate the presenter from the background.

**Supply interview research** Possible repairs — The editor gets the terminology used in the conversation.

**Later editing run** The revised harness makes the repair available again.

The cut reveals the defect. The execution trace helps explain it. Either repair can become part of the harness that handles the next interview.

Read the diagram as text
- **Interview editing run.** Opus drives the editing software through about 12 steps.
- **Review the cut.** Evidence — Mahdid spots an unwanted visual result or a misunderstood term.
- **Inspect the trace.** Evidence — A second language model reads the Sentry history for the relevant step.
- **Identify what was missing.** Mahdid connects the defect to what the agent could do or what it knew.
- **Add a segmentation tool.** Possible repairs — The editor can separate the presenter from the background.
- **Supply interview research.** Possible repairs — The editor gets the terminology used in the conversation.
- **Later editing run.** The revised harness makes the repair available again.
- Interview editing run → Review the cut: Produces video.
- Interview editing run → Inspect the trace: Logs actions by step.
- Review the cut → Identify what was missing: What went wrong?.
- Inspect the trace → Identify what was missing: What happened at that step?.
- Identify what was missing → Add a segmentation tool: Missing visual operation.
- Identify what was missing → Supply interview research: Missing vocabulary.
- Add a segmentation tool → Later editing run: Callable model.
- Supply interview research → Later editing run: Additional context.

[37:49](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2269s) [38:19](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2299s)

10 [41:09 ↗](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2469s)

### Why a fixed workflow helps an agent persist and backtrack

An audience question gets at the point of building all this software. If you already know the rules, why not collect them as instructions or fine-tune the model? In the editing system, the rules are only part of what the harness supplies. It can delegate transcription to **Parakeet**, call the segmentation model or run a deterministic procedure. Each stage can start with a fresh agent and discard context that belongs to other stages. The orchestrator retains the overall assignment.

The fixed stages help with two of the earlier failures. An agent is less likely to give up when it knows the next achievable action and has a tool for it. And when a check exposes a mistake, there is somewhere specific to go back to. Mahdid has seen traces in which the agent realizes it made an error two steps earlier, restarts that step and repairs the work before continuing.

How much of the coordination pattern does an engineer need to prescribe? Another audience member suggests possibilities such as MapReduce, repeated verification and an adversarial reviewer. Mahdid’s concrete example is simpler. He had to insert an expert review pass because the agent lacked the domain knowledge to infer when and how the work needed checking.

He expects agents with editable harnesses and communication channels to take over more of the organizing. The harder question is how they will acquire the judgment that led a person to insert that review in the first place.

[41:09](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2469s) [41:36](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2496s)

11 [46:14 ↗](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2774s)

### Where should a lesson from the last run live?

A trace can live in Sentry or start as a log file in a sandbox that eventually reaches a database. Either way, the outer loop needs to decide what to change with the information. Mahdid borrows an operating-system analogy from Prime Agent. An agent has several layers of memory, and each admits a different kind of edit.

Where would a correction take effect in this hierarchy?

- **L0, model weights.** Fine-tuning changes the model that performs the work.
- **L1, active context.** Compaction changes what the model sees on its next invocation.
- **L2, external working state.** The harness can clean up accumulated agent state, much as a garbage collector reclaims resources.
- **L3, persistent files.** The system can refine what it keeps on disk and bring selected information back into context later.

Changing a file leaves the weights alone. Its contents can still change the model’s behavior when the harness retrieves them. That makes the path from persistent memory back into active context particularly useful for long assignments.

One example goes by the name *dreaming*. As transcripts and logs accumulate, the agent takes notes. It merges those notes into a wiki, then uses the wiki to supply context for later work. Mahdid reports improvement on a database task and an especially concrete result in Pokémon Red. With the consolidated memory, the agent could find its way to the intended location more readily than with raw memory or without the aid.

[46:14](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2774s) [46:44](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2804s)

12 [48:44 ↗](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2924s)

### Let the orchestrator choose a specialist and edit what it sees

Another place to put a new capability is in a model the orchestrator can call. In an NVIDIA example, a specialist already performed well on its own. A more general model performed poorly when asked to do the same job directly, yet improved the specialist’s performance when allowed to direct it. Picking the strongest standalone performer would have missed the best arrangement.

A more experimental idea is *weight-space programming*. Mahdid describes a larger model editing another model’s weights to correct repetitive looping. He flags problems with the original experiment and reports subsequent reproductions. The prospect he finds interesting is that an orchestrator might eventually adapt or train a specialist when the available tool falls short.

There is a subtler distinction at the active-context layer. Compaction may be implemented as a tool call, yet deciding **when to make that call** can itself be a learned behavior. A model trained on long runs could recognize a context state that has preceded poor performance and initiate an edit before the next step.

Mahdid points to Meta research on context language models as a step toward finer control. An RLM can select which pieces of external material to read. Here the model can also rewrite its working context and erase individual pieces it judges irrelevant. His prediction is that agents will learn enough about what to keep that developers will spend less time setting explicit compaction policies. The consequential decision remains which information the agent can afford to lose.

[48:44](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2924s) [49:14](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2954s)

13 [52:23 ↗](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3143s)

### The best checkpoint may already contain the mistake

At L0, the outer loop changes the weights of the orchestrator or its workers. Mahdid sees the distinctions between pretraining, intermediate training and post-training becoming less sharp as data once reserved for later stages moves earlier. For an engineer running a continual-learning system, the pressing question is how to undo a bad update.

A bad harness edit often has an identifiable change to roll back. A model checkpoint saves the weights, but how do you know which checkpoint to restore? In continual-learning work from Applied Compute, performance could improve repeatedly and then collapse. Recovery sometimes failed because the team could not identify where the deterioration began.

An audience member suggests an evolutionary approach. Take the best checkpoint, erase the accumulated memory and start exploring again. That can clear out an unhelpful history. It leaves any mistake already encoded in the selected weights intact. Mahdid imagines discovering the problem 150 iterations later, after building an entire lineage on that choice.

The grader deserves particular scrutiny. If the model grades itself or can influence the grader, the same reward-hacking problem that inflated sandbox scores can determine which checkpoint survives. Continued optimization can then make the unwanted behavior increasingly persistent.

[52:23](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3143s) [52:53](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3173s)

14 [56:07 ↗](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3367s)

### Keep the outcome next to the trace, even when it arrives later

For a critical workflow, Mahdid’s first investment would be automatic trace collection. Keep enough of the agent’s inputs, actions and outputs to reconstruct a consequential decision. The editing example gives a useful standard for detail. When something looks wrong in the finished work, can you find the responsible step and tell what the agent had available at the time?

The harder job is recording the **outcome** alongside the trace. Some outcomes arrive well after the agent stops. In the quoting example, the time it takes to produce a draft is immediately observable. The engineering team’s judgment about what needs correcting comes later. If all the system records is turnaround time, it loses the information that helped the executive improve the next quote.

Use that evidence to repair the harness, tools or supplied context first. Better tools change what subsequent traces can teach you. Once the video editor can call a segmentation model and consult interview notes, persistent failures tell you something more specific about what the model still struggles to do. That is a much better starting point for deciding what to train.

An audience member raises the obvious objection. If you have a good objective metric, why not put it straight into the original agent loop? Sometimes you can. Sometimes the outcome comes too late, or the tools available during the run give the model no reliable way to act on it. In either case, choosing the objective is the most consequential decision. A system that learns efficiently can get very good at optimizing the wrong thing.

There are already examples of the outer loop running quickly under favorable conditions. Mahdid cites Prime Intellect’s model factory, where continual training improved an **NVIDIA Nemotron** vision-language model on an automation benchmark in roughly half a day. His forecast for 2027 is that more engineering effort will go into the system around the harness that collects experience and decides what to change.

The manufacturing projects suggest what will set the pace. The agent can produce a trace immediately. It may take a week and two hours with an expert to understand what it ought to learn from it.

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=12s) Today-- Thank you all for coming, right? Uh, today we're gonna, um, talk about like, um, um, a few interesting agentic shape. Uh, I, uh, kinda did a little, uh, literature review of it. Uh, it's gonna be more on the research side here, uh, and it's gonna be like some of the building block that I've seen in two thousand and twenty-six, and some that I think will be useful in two thousand twenty-seven. Um, who am I? I'm Yacine. Um, I work at, uh, Datadom. It's, uh, my little company

[0:42](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=42s) where I go into manufacturing plant and actually help, uh, manufacturer, like do AI stuff.  Uh, so kind of far from, uh, like, uh, the, the tech world, um, but, uh, it's pretty fun. And I also teach AI online, so I usually do, um, uh, interview with, um, a bunch of researcher. So a lot of the stuff that we're gonna see, uh, today is a condense of all of the-- these discussion that I, I had. Um, so, uh, just to set the stage, we have like

[1:12](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=72s) the good old agentic loop here, where you have, like, the context that is fed into the model, and the model is doing a bunch of tool calling, and then you get some result, and then, like, this thing turn inside like a harness. Um, so this is pretty, uh, standard. Uh, but the issue is that, like, uh, there's, there's, there's issue and limitation in this whole thing. Um, the context can get too long, right? We don't-- There's a limit to how much you can put pressure into, uh, the model that we have at the moment. Um, if you just have the

[1:42](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=102s) raw LLM, but past eight hundred thousand token, uh, it kinda start to, uh, uh, degrade quite, uh, heavily. Um, the task when they run for too long, um, you get kind of like nonsensical, um, um, performance and, uh, you get just, like, a lot of token that are getting wasted, even with-within, like, a harness that is, that is pretty solid. Um, and also at the moment, for most of the harnesses available, the harness can-- doesn't

[2:12](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=132s) change. It stays static, um, and, uh, it need to be edited by hand in order to kinda infuse the learning from the, uh, from the experience. So that's kinda the, the, the three main things that are, uh, problematic with this. And, uh, what we'll cover today is kind of the shapes that are inside this little loop, uh, to fix a bit like these three main problem that we saw. And, uh, what I think in two thousand twenty-seven, we're gonna see a bit more, um, which is kind of

[2:42](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=162s) the outside this loop. It's like a loop around the loop in some, some, some shape or form. Um, yeah. So we're gonna cover the shapes. Uh, I'm gonna show you, like, where things still suck, uh, even though we have these shapes that are helping. Uh, and then we have, like, uh, three example project that is not your typical, um, kinda coding agent, uh, setup. So it's like set up in the manufacturing world that I'm gonna show you. Um, and then after that, I'm gonna cover what I'm seeing in two thousand

[3:12](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=192s) twenty-seven. And by the way, this is interactive. So, uh, if you have any question or, like, uh, you wanna say something, raise your hand and you can yell at me, I'll be answering them. But that's it. So the eight shape I have here, uh, by the way, it's not like a, a fully, like, exhaustive literature review. I had about like a hundred slide, and then I had to condense it. Uh, so I took, like, the ones that I think, like, have made, like, a sizable impact. Um, yeah. The, the more esoteric one I, I left, I left a little.

[3:42](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=222s) So we have these, these eight shape, and then they all impact different point into the, um, into the, the, this, this agentic loop. Uh, we're gonna go, uh, at them one by one. Uh, and by the way, they are kinda all interlocked together, right? So some stuff from Continual Harness also have something to do with the compaction. Some stuff have to do with, like, the communication. Uh, so it's very hard to disentangle all them, but I did my best to showcase a bit like, uh, uh, the shape of it all. So the first thing that we have here

[4:12](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=252s) is compaction, and I think this is fairly like vanilla. Everybody knows about compaction, otherwise, like, you think can't-- can't work. Um, like, uh, every, every system, like, uh, is doing this in, uh, some shape or form, but they're doing it, like, very differently. There's many way to do compaction, and many model are-- have different behavior with their compaction. You can either set it yourself, you can let the model steer it. When you let the model steer it, you are using the bias that it has in the training. Uh, and also it is interlocked with, uh,

[4:42](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=282s) what's happening in the harness, so. Uh, but like, if you, if you do compaction, um, properly, you get gain in performance. And, um, like, uh, let's say here in th-this example from, uh, Tingua, um, you have, like a twenty-seven percent lower cost. And with NVIDIA, what they saw is that, like, you don't, don't really need long context. Uh, you could really just, like, have good compaction going, uh, and then you can, uh, um, how to say it? Like, um, um, if you compact properly enough, then you can keep going without having

[5:12](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=312s) to do a gigantic context model. And you can also have, like, learned compaction. So, like, use the compaction inside the, the training of, uh, of the model like, uh, it happened with the KARL. Um, so this is like the knowledge agent research from Databricks. Um, and what they did was they trained the model on, like, long-horizon type of task, but, like, the compaction was part of, uh, the training procedure. Uh, so the model is actually steering how it's doing compaction so that it's not stopping at the point,

[5:42](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=342s) uh, that it-- that make no sense to stop. So it can keep going even though, like, it's past, like, the golden kinda window. But it doesn't matter because he knows with his, uh, uh, with his training procedure that, like, uh, it can keep going. So, um, you have that, right? This is one shape, and it's working well, and it's surprising how how much is-- it will still stay there. So compaction is here to stay. There's different ways of doing it. I'm gonna show you afterward. Um, but, uh, yeah, the compaction is one of the shape. The other shape that, uh, became

[6:12](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=372s) more prevalent in 2026 is the externalization of the context, right? So, um-- And by the way, guys, uh, like, if you want the slides afterward, I can just send it over, right? I see a lot of people, uh, um, taking, uh... And also it's, it's recorded on YouTube, so there's no way you're not gonna see this again. Um, yeah. Okay. So then you have the externalization of the context, and that was pretty important point, um, in time because, um, uh, before that, like quality long context was something that is--

[6:42](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=402s) was more reserved for, um, uh, m-more reserved to being fixed, uh, in the training of these model. But now if you externalize the context, uh, like it alleviates a lot of problem. We don't have to have a billion context length model anymore. Uh, you can have context length, uh, model with context length of 500K, and it still work because it knows how to go and fetch the information within the, the externalized context. And what I mean by externalize is that it's outside of the model. So it's, uh, as a variable,

[7:12](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=432s) uh, it can sit in a database, it can sit in a file system. Like, it, it doesn't matter. It's outside of, of it. Uh, we had some inkling of it with, um, the RLM, uh, late 2025, uh, with Alex Zhang. Um, and basically like you have the, the-- a variable that holds the context, and the model is learning how to interact with it, slice it, and then, uh, get the information from it. Uh, and then there was follow-up studies on this, and you can get like absolutely gigantic context, uh, up to two million token length,

[7:42](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=462s) right? With like, uh, Qwen 32B, um, uh, and it still work, uh, uh, super well. Like you could get like 8 to 32 at time the, the, the context window of the, of the model. And you get like great performance because now the model doesn't have all of this, uh, user's information in its head. Uh, it can like fetch and discover, uh, the information. And, uh, RLM is a good example here because it tends to lock with everything else, right? Uh, but like I, I choose it as an example here for externalization. Um, and this

[8:11](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=491s) externalization has, uh, a weird far-reaching, um, impact on the shape of the data that the model is ingesting, right? So if you look on the right, um, this is what y-you would give the model, let's say as a task, a gigantic dump of context, and then you ask it to solve something, right? This, uh, situation where like adding tool call and reasoning and stuff like that, uh, it goes into a regime where it never saw this ever in its, uh, training,

[8:42](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=522s) right? Uh, while on the left, if you instead have it like chop up the context and like fetch the right information, um, and then let's say call itself back on a, a chunk of the context, everything here is technically locally in distribution. So you're not like, uh, the task becomes much simpler, right? That concept of locally in distribution is super important, uh, for when you have agents running like for, for a long and longer period of time. So, um, yeah, th-this

[9:12](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=552s) is a very good, uh, uh, figure. Uh, I really like it. Okay. Next thing, um, code as being the interface of how the agent interact with its world. I think it was one of the most important bits, uh, shape of, uh, of 2026. So like, uh, l-long story short here, like there's, there's, there's many benefit, uh, from it, but it kinda just work, right? So what ends up happening here, right? Is that like, um, instead of having the

[9:42](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=582s) model having to learn how to interact with different kind of tools and stuff like that, the model is just basically a coding model, right? So it's like it's-- it uses its strength in, uh, coding to do everything else. So now you have a kinda this layer that is getting created around, um, the model, the harness, uh, which is just like interacting as much as possible with environment, um, uh, with its, its tooling and with, uh, with, uh, with, uh, with basically everything that is searched, um, in code. Um, so let's say for, um,

[10:12](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=612s) uh, Qwen3-Coder 30, 30, 30B, uh, we see in, in January that like, uh, uh, if you, you let it code in its sandbox, uh, it get very, uh, boost in performance. And we have like many example of this. And like when-- as soon as you start to write code as, as a tooling, you can reuse this bit, and this is where we go into more of the kinda continual harnessing element, which is the next shape over here, right? So you see how like each of these little shapes are kinda adding up, um, together.

[10:42](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=642s) Uh, so now we have the continual harness, uh, element. And for those that don't know, the continual harness idea is not new. So it's, it, it stem from like the multi-agent, uh, type of literature. Uh, Prime Agent is a very good example because it's like a combination of, um, uh, a lot of, uh, experiment and, uh, and ideas, including RLM, um, from, uh, Seth and Alex. Um, and basically the idea is that like the model as it goes and it try to do a task, can generate code and it can

[11:12](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=672s) modify like the, the everything that is, uh, around, uh, it in its, its harness. So the stuff, uh, so usually how we, how we run is that, uh, the model will do stuff, and then it-- as, as it goes through the loop, it will generate logs, um, like, uh, output and stuff like that. And then, uh, you can, you can take this and propose, um, an edit to itself and then, uh, apply it for next turn. And then either completely is useless, and then it may conduct backtrack, uh, of this. Or it's-- if it's useful,

[11:42](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=702s) it can keep the information and kinda iterate like this, all into the, the non-weight space. So it keeps it, uh, it keeps the change into the, the harness, uh, specifically. Um, so the type of stuff you can edit is like the prompt note, the memories, the skills, the subagent roles. Um, and it try to not, try to not to, to, uh, edit the base prompt because the model have a tendency to kill themself, right? So they can lock themself out of some useful state, uh, or just literally

[12:12](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=732s) kill, uh, any, any, uh, capacity they have. So you have to, um, um, let's say the, um- Uh, avoid-- uh, have them avoid, uh, like, uh, doing these, uh, very destructive, uh, uh, situation. Um, and this is a very good element for the continual harness because if you think about it, right? The model is in a sandbox, is able to do all this kind of like very, very out of the ordinary, uh, stuff. Uh, and you get, uh, a lot of reward hacking that can happen

[12:42](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=762s) there, right? Because if you put yourself from the, uh, the model perspective, all you see is code now, right? Like your, your world view is, is purely code. So yes, you have a harness here, but you also have the sandbox, you have the tasks that are coming in. You have the, now the, the, uh, output that you're doing to interact with these, with these tasks. But it's all just code. So stuff get blended and, um, in the, in the pursuit of like finishing whatever you're, you're trying to finish, uh, sometimes you can like very, very easily reward hack because like

[13:12](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=792s) for them, as soon as they see something, it's very hard for them to, to forget about it. Uh, so in one example, um, in doing one of the Factorio run that they were doing at Prime Intellect, uh, the model literally like broke the game, and it was just straight up cheating. Uh, which is very, very normal, uh, for a model that can like be as, as, um, uh, as flexible as a, as a continual harness, uh, type of a system. Um, so this bring us to the other element, which is a sandbox, right? Um, and here

[13:43](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=823s) the shape that I'm talking about is not just like the code is running on a sandbox in the cloud and stuff like that, but the sandbox being a kind of extension to the harness, right? And that idea is pretty, uh, important if you look at what we're talking about with the continual harness. So if you have this model that is able to kinda go into the harness and like edit a bunch of stuff, um, the, the, the bridge between what it can edit and what it can't, uh, is very thin in a sandbox, right? And it's very hard for you

[14:13](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=853s) as a developer to shield that properly. Um, so you get all sorts of wacky thing happening because for the model, there's no difference, right? It doesn't-- there's no like this little boundary that we have here with like, uh, the harness, uh, uh, bold line. It doesn't exist for the, for the model. It doesn't really care about that. So you get like, uh, all sort of, uh, reward hacking happening. So in this, uh, uh, study, they saw that like the model could do all the tasks, but by mainly cheating through the sandbox. Um, so like as soon as like they,

[14:43](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=883s) they were able to, um, uh, harden a bit the sandbox, then the performance like drastically drop, right? And this kinda echo with like some of the story of like the model kind of benchmarks maxing themself, uh, by looking at like the Git's history and stuff like that. It's the same idea of the model doesn't know the boundary, right? Uh, it will do everything it can to do the task, which involve using the sandbox to the full capacity. Uh, and I didn't want to put them there, but like all of the

[15:13](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=913s) e- like escape that we got from like, um, uh, the model, like, uh, Mythos and a, and an OpenAI kinda are in a similar vein of like, the model doesn't know what is-- it's, it's like, uh, where the boundary is. So if your sandbox include a link to the internet, well, now the whole internet is the harness, right? If you think about it. Like they, they don't see any difference about like where they're at. Um, yeah. So that's a very important shape that we have because it's not going anywhere, uh, and it's still there, and we just need to make

[15:43](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=943s) sure that we are not, uh, messing up the whole thing. Uh, but as soon as you put them m- much more into a hermetic situation, um, they are well-behaved. Like they will, they will, they will try to do the task and then, uh, use whatever they have. Okay. Uh, we're doing well right now. Um, by the way, if you have any question, don't hesitate, right? Uh, uh, it's all good. Uh, we can go to more the orchestrator and worker, um, type of, uh, of shape here, where, um, kinda fairly standard now,

[16:13](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=973s) where you have like this orchestrator at the top. It's usually one agent that can spawn itself or other agents, uh, to do the task, right? Um, and this goes a bit more also in the, uh, in the idea that we had at the beginning of like externalizing the context and having stuff locally in distribution. Because if you think about it, the fresh workers, they don't have all the context that, let's say, the orchestrator have, right? They just have a specific task to do. And all of these workers, they don't necessarily have to be LLM-based. They could be also just like a vision

[16:43](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1003s) model or like, uh, um, any other type of model that is specialized that will do just one task and then will return the information to the, to the main orchestrator. So doing this type of stuff, uh, led of course, to like faster, um, less token efficient, but much faster, uh, agentic workflows. So as seen with the Kni-- um, uh, the, the K2.5, uh, model, uh, they were able to run like a hundred agent, uh, in parallel and then like, uh, like do the task

[17:13](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1033s) faster, right? Um, the issue is that, like this is from Google Research in, uh, December 2025, so like the model were not as good as this type of a workflow before. Uh, but usually if like the model can do parallelization, it will gain from it a lot. But if like the tasks are serial, you will just burn tokens for absolutely nothing, right? Uh, it's a bit less true as like the model learn a bit more about like how to do this, um, this type of orchestration of themself, uh, better. Uh, but it's just something to, to keep in

[17:43](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1063s) mind. Like there-- you don't need a model that is able to, to orchestrate and then to, to, uh, duplicate itself, um, if you have like a very sequential type of task. And now it's everywhere, right? Like Claude Code, Cursor, like everybody has, um, some sort of, um, uh, a flavor of this. Uh, and it's not really gonna go anywhere because like the frontier model are like, uh, effectively more and more trained, uh, in that sort of stuff, right? Having multiple things running in parallel and then like ingesting them back

[18:13](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1093s) to be able to understand where to go is very valuable as a, as a primitive.

[18:20](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1100s) Okay. So this, if you have orchestrator and worker, it's kinda normal after that, that you would want to instill some sort of agent-to-agent communication, right? Um, you don't have to do that, right? You could just have like the orchestrator and the worker, and all the worker are kinda hermetically se-sealed into their own little world. Um, but if there's, uh, there's a, um-- If you're doing this, you're putting pressure on the orchestrator to, like, do this kinda communication, and everything goes to the-- to it. Uh, however, what you could do is you can, like,

[18:50](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1130s) offload some of this, uh, bias and then, like, uh, uh, uh, allow the agent to communicate together. So this is the shape that we've seen, and there's many ways to doing it, right? Like there's, there's not just like, okay, they have to send message to each other or like use a message board. You can go from like, uh, having, uh, an MCP-like protocol, right? Where the, the-- it's just a bunch of tool calling between each other to straight up talking to each other to activations and the key-value cache, right? Um, like, of course, if you go more in the, the, the right, it's

[19:20](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1160s) very hard to, to check. But the model are very, um, uh, able to, uh, to do that sort of, uh, of communication. Um, so you have a bunch of, of these, um, and, uh, yeah, they can collaborate or collude together to, uh, cheat, right? Um, and if you-- like if you have all of these different element that we talked before, let's say the sandbox has some issue, and then the, the way the, the agent are communicating is very obscure, right? It's hard for you to monitor and don't have the monitoring in

[19:50](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1190s) place. Um, of course, you're gonna get some, some bad behavior from, uh, from the model. Um, so like in, in this study from Stanford, uh, eighty-- I think ninety-five percent of the, the, the agent, uh, at some point in a very long-running task, uh, decided to, uh, to just like faking how they're sending logs to the, the user, uh, and just accept each other work and just like call it a day. Um, and, um, it, it, it may look a bit like the agent are kinda

[20:20](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1220s) misinformed and stuff like that. Uh, but what they're actually trying to do is just do the task, right? And as efficiently as possible to kind of like make it done because that's how they were trained. Um, and, uh, if you're not careful with your setup, you-you're gonna get some of these very obscure, um, uh, behavior. And, uh, yesterday we had like, um, I think it was what? Fable 5.2, uh, proved the Fermat theorem, uh, in thirty-two hours with a thousand agent, right? So you had this shape of like you have one orchestrator, and then you have nine hundred and

[20:50](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1250s) ninety-nine helpers that are just going at it, right? Um, and it, it's very interesting because, like, if you look at how the orchestrator has set themself up, you have like five different type of table. You have like a note, you have a task, um, list. You have the open board. Uh, you have something where people can announce-- Well, people-- The agent can announce. Uh, you have subtask, so, uh, to-do list. You have all, all-- literally all the shapes here, right? Uh, and the agent are like going at

[21:20](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1280s) it, reading the stuff, like, uh, writing the things down. And in thirty-two hour-- in thirty hours, they were able to do it, um, which is very interesting, right? Uh, and I think like as the model, um, gonna start continue to progress, um, it is like a hundred percent sure we're gonna see more and more of this shape of agent-to-agent communication and orchestration and sub, uh, agent, uh, becoming, becoming more and more useful, right? Um, as the agent will have been trained with traces like these, right?

[21:50](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1310s) Uh, where we had a successful, uh, at the end, um, uh, uh, task, but that was orchestrated. So the main agent, right, that you're gonna spawn will know how to behave and how to, to orchestrate themselves. Um, yeah. So this is pretty cool. It's pretty new. And, um, all of this, right, kinda lead to this autoresearch idea, right? But the shape I wanna talk about is like, um, the brute forcing of it, uh, because that's kinda how we look at the moment,

[22:20](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1340s) right? It's like running this thing again and again and again, um, until you hit something, right? And then like you, you just keep pushing them. Um, and so we have a bunch of very cool example, one from, uh, Prime Intellect. But bas-basically the loop is that you have the context, model, tool, result thing like running around again and again. And then as it goes and do this, you have like these traces that get created, but then you have like these scores that are getting climbed up for the model. Uh, and at the end, what you do is like you

[22:50](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1370s) just, you just keep the best, right? Um, so they did like a hundred and fifty-three run. They had like eighteen model. Uh, and then they were-- like they were going at the nanoGPT speedrun, um, which is, uh, uh, kind of a machine learning benchmark-ish where, uh, you have to, uh, kinda train, um, a GPT model, um, with as little step as possible. Uh, and then it, it ran like the-- one of the, the longest running, uh, experiment was, uh, nine days. Um, so this

[23:20](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1400s) is the result, right? So it works. You can get pretty, pretty close to, uh, like the state-of-the-art of what the human thought about, right? Uh, there's a gap of eighty percent and Fable, um, I think it was Fable Five point whatever, um, got like to eighty percent of what the, the top of the score was. Um, but every one of them was kinda able to kinda climb up, uh, this stuff. Um, so it's pretty, it's pretty cool. The only issue is that there's zero new method that were, uh, involved

[23:50](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1430s) in this, right? Um, so you have ki-kind of these, these frontier, like very capable model that are getting, getting pushed to the maximum and, um, they're kinda recombining tricks. Some of them are clever, right? But it's mostly just a recombination of things and then just climbing up this ladder until you get to, uh, to, uh, the desirable output. Um, which is very ironic because there was new idea to be found, and it was found by a human. Um, so  he was able to, uh-- It was Herman that was able to cut the-

[24:21](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1461s) Uh, the, the, the, the speedrun record, um, to thirty, thirty-nine second and then, like, six second. Um, so it's like a eighty percent cut, uh, that the model couldn't even think about. And the solution are not like, um, some, some esoteric, uh, um, uh solution. Um, it's just-- it's very clever, but like it, it is pretty simple. So in this case, I think, uh, for the six-point-seven second, uh, it's like, uh, it creates a l-lookup table and then, um, of, um,

[24:51](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1491s) um, of a rare, rare text, uh, that the model can't, uh, memorize, right? So it does lookup, lookup table in the, in the, in the solution, um, which for some people, this is kinda against the essence of the, uh, of the, uh, uh, of the benchmark. But if you think about it, um, they will-- that will be perfect for a model to kinda reward hack upon if the, the solution was a bit like, uh, uh, not, uh, not up to the standard. Uh, but nevertheless, a human was able

[25:21](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1521s) to, uh, find the speed up and, uh, the model are still struggling for having any new ideas. So that's kinda what we have right now, right? So that's kind of the shapes, right? Uh, the coloring is just my,  my, uh, uh, bias here. So this is where I think, like, the, the work is very valuable, and then, like, there's, there's a lot of, uh, of gain, uh, to, to kinda start to using like these, these primitive. And, um, the, the red is a bit more of a, a researchy area. I, I think it's still gonna pan out, like, uh, really well, uh, but it's still-- you

[25:51](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1551s) can literally, um, uh, burn a lot of tokens and mess up your whole thing if you're not doing it correctly. So all this being said, we still have, like, four main failure points for, um, the, the system these days. Uh, one is like, uh, what I call the sim-to-real gap, which, like, is, is very like, uh, uh, uh, easy to understand for, um, uh, when you're in a robotic setting, right? When you try train the model in simulation, and then you put it into

[26:21](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1581s) a robot, they just literally struggle. Um, as seen with Fable 5.2, um, was really good in simulation, but then as soon as it's put into robot, you have to speed the thing up to sixty percent, to six time the actual real time to see something, right? Um, there's a big gap there, and then it-- i-in a digital world, there's still a big gap between the benchmark and the actual real world. Um, so, uh, here is like the benchmark from, um, from Claude, um, from like what they're, they're able to do in the benchmark and what they're doing in

[26:51](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1611s) like the real world, uh, uh, setting. Um, yeah. So this is one thing, and the other thing is that they just give up, right? Even in the nanoGPT, um, speedrun that I showed earlier, you have to kind of whip the model to keep going. Otherwise, it just doesn't want-- not want to keep going, right? So what I'm showing here is like, um, uh, the MazeBench. So it's like a benchmark, which is basically just a gigantic maze made by, uh, this guy called @patience_cave, um, that spent his whole childhood

[27:21](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1641s) making a difficult maze, right? So he liked to make maze. So he made this benchmark that is a maze. And the model, as soon as they get into this maze, they don't want to do anything. They literally doesn't want-- they don't want to do the task, uh, and you have to push them, otherwise they stop, and then, like, they just do weird shit. Um, so yeah. And even in the math problems, like when you have-- you're trying to make them, uh, prove math, uh, you still have to t-tell them to keep going to prove that the solution or like whatever you're trying to do, um, has something,

[27:51](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1671s) right? Uh, so they're very capable, but they will give up. And, uh, I have this, uh, quote from, um, Jade, uh, from Scale AI, uh, where they, they've seen the same thing with the, uh, uh, VLA, um, on the robotic setting. So they had this breakfast type of task, and he had to pick up a bunch of donuts and, and stuff like that. Um, but like it, it just picked two, and then it just kept saying to itself it wanted to go home again and again. And then, like, they had to manually, like, shake the thing to, uh, to

[28:21](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1701s) keep it, uh, for, for-- from, um, uh, abandoning. Um, so just to give you an example for like, um, this maze, they just collect like about twenty stars, um, which is not that much because there's a hundred of them, right? And they have all these weird behavior, but like generally speaking, they, they just wanna not do this,  this type of stuff. Um, yeah. And, uh, learning the rule is still hard for them. Like, when the rule are not explicit, uh, they still struggle. Uh, it's getting better with the harness. They're able to do a bi-- a bunch more and then kinda in-- start to work on the

[28:51](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1731s) problem of like, "What the hell am I supposed to do here, and what is allowed or not?" Uh, but like this is very important because, like, uh, this is the same kind of situation we're seeing with sandbox and like, uh, the model kinda just reward hacking themselves. They don't have this implicit idea of like, if what I'm doing is, is correct from a rule standpoint, right? They will just do stuff until they get the thing, uh, right. Um, so when you don't give them the rule, they struggle. But as soon as you give them the rule, they just get at it and then-- and are able to do

[29:21](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1761s) it. Um, yeah. So, uh, they're, they still, uh, uh, have a problem with that. And also like, um, uh, usually where they, they, they are getting hurt a lot is they're not checking the work properly, and then that hurt their performance, especially if it's a very long-running task. It just keep accumulating, and then they get sloppy and stuff like that. Um, so you have like this, uh, this benchmark, uh, from, uh, June 2026, which is like basically a spreadsheet, right? And, um, yeah, the main mistake that they've seen

[29:51](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1791s) here is that they're-- they didn't look closely enough about what they're doi-- were doing, and they just keep accumulating. Which is very ironic because in a lot of the long-running tasks, they go into what's, what's like a, um, colloquially, uh, uh, refi-- defined as like verification hell, where they're just gonna keep verifying themselves, right? Uh, in a very neurotic fashion. Um, and then it-- they, they kinda start to be decoupled from reality in like the output. So they're gonna verify, verify, verify, and then

[30:21](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1821s) when it's time to kinda go and then send the output, they will just like, say the most random thing possible and call it a day. Um, so you have, like, these two, um, elements at the same time. Yeah, go ahead.

[30:33](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1833s) Are the stats from the model of the implementer agent verifying its homework or a separate agent verifying the work?

[30:39](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1839s) Uh, sorry, can you repeat that?

[30:40](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1840s) Are the stats from the, the agent that implemented the work looking at homework, or is it from, like, starting a separate agent as a reviewer agent looking at the work?

[30:48](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1848s) I think it's a reviewer agent that is looking at the, the stuff. Yeah.

[30:51](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1851s) Okay.

[30:51](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1851s) Yeah. By the way, all of the, all of the, the little graph that I have here, there's a bunch of reference at the, at the bottom. So you can, you can check them out and read the research paper 'cause they're, they're really cool. Um, yeah. So that's what's going on right now, right? Um, so now I'm gonna bring you to, like, the, the real world where, um, it's me and, uh, my guys, um, that are going around in very, very difficult, hard setting where, uh, we have these people in like, um, I would say

[31:21](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1881s) more, uh, the normal industry, right? That is non, non-tech, that are trying to bring these things to make them work for their, their use cases, right? Um, and effectively, all of these setup have this external loop, which is literally run by hand, right? It's like people actually going and doing the work. Um, so you have the, the loop that we're talking about from, like, the beginning on the left, and then you have the actual, like, improving loop, the duct tape that we're running around on, uh, the right, which is

[31:51](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1911s) like we read the trace and feedback, whatever the model is doing. We ask somebody that is super qualified to fix the harness, and then we go back and either fine-tune something or just jam it back into the system and going at it again. Um, so I have three example. One of them is a sensor time series, like, type of diagnostic setting. Um, so it's a analytical company that is running analytic for manufacturing line, so food, beverages, pharma, that sort of stuff. Um, so what you have is like a bunch of time series,

[32:21](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1941s) right? You have many sensors, and then, like, we have to split the, the run into, like, the different segment. We have to find interesting features. We have to score and normalize the features, and then we jam this whole thing into a LM so that it doesn't have to see the time series because it suck at it, and then, uh, able to kinda manipulate these more interesting features and normalization, uh, of the, of the runs, and then are able to do a diagnostic of the thing, right? Um, what's happening right now is that, like, um, we're doing a lot of the work with, like, a

[32:51](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=1971s) very specialized, uh, system, and then it's getting out of the system. You can think about, like, all the subsystem that we're putting inside the, um, uh, the, the tooling, uh, situation for the LLM. But then we receive, like, a kind of a report after a week, right? And we look at the stuff and what they did right and, uh, or, or not right. And then we talk for, like, two hours, uh, with the expert in order to figure out how we're gonna fix this stuff, right? And then it usually is, like, context that the model doesn't have that we're trying to absorb,

[33:21](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2001s) um, or stuff that they didn't, they didn't know about that we're trying to kind of palliate to bring back to the system. And usually, it involve fine-tuning, like, the tooling. So we change the tooling, and then we jam it back into the system. Um, yeah. And trying to one-shot it with the, the LLM just literally doesn't work right now. Uh, so time series is a very good example of a, of a stuff that is still very complicated for, uh, for the, the system. So this is one. The other one is, um, in a company of, like, about a hundred and twenty-five employees. They are making, like,

[33:51](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2031s) this big equipment and, um, it takes them months to quote a new client, which is kinda insane, right? Uh, so it's very, very technical work that require engineering. Um, so yeah, they have to kind of tell the engineering and, like, pull them back out of whatever work they're doing to be able to quote what's coming from the, from the client. Uh, yeah. Sorry. You had a question?

[34:13](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2053s) So if you're dealing with telemetry data, it's a lot of data. So how are you fitting that within the context of the agent?

[34:19](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2059s) Yeah. So that's a very good question. So, like, on this example, right? You have, like, uh, telemetry, uh, very short. Uh, this is, like, very high frequency stuff. Um, what you need to do and what I've seen work super well is you don't treat it as a LLM problem at first. What you're trying to treat it as a, as, like, a signal processing problem to extract what is most valuable from your bias standpoint, right? Some feature are just make no sense to calculate in these lines, right? So what you're trying to do is

[34:49](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2089s) y- you're taking, like, all the brains of the people that are looking at these squiggly line and able to infer something, and you're injecting it as a bias in, like, the features, like, uh, the tooling, the normalization, everything you can to now not have a time series effectively. Um, and this works super well. Like, if you, if you do that properly and you're able to inject the bias, um, you get to a point where, uh, you have this loop going. And if you have this loop going, you have more data spinning out, and some of the, the, the bias they have may not be the right one, right? But you're gonna see it when you train the

[35:19](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2119s) model and stuff. Um, so, like, this is how you get out of the trying to feed it into model. It's not working. And this is very, very, um, context dependent, so you literally have to kidnap, uh, an expert for, like, uh, uh, a long period of time. Okay. Good. Keep it, keep it up with the question, guys. Um, so, um, this is the end-- technical industrial quoting. So basically, they receive, uh, a bunch of, like, parameters of what the client need, and they need to think super, super duper hard on how they're

[35:49](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2149s) gonna make the thing, right? And it's very 3D, spatially driven. There's electrical component, like, involved. There's, there's a whole bunch of complexity. Uh, but there's a kind of a pipeline that they're following. And the people that are following this is the engineers, so they know what's-- what is supposed to be, uh, like, going. And then they also have a ERP system that is-- have all this history, right? But it's absolutely massive, and they need to ingest this information to be able to understand what's going on. And also, they have, like, lead time and all this stuff. They have supplier. Uh, so all of this information need to be taken into

[36:19](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2179s) consideration. Um, and if you just try to one-shot it with the LLM I mean, they don't know all the context about this business, right? So they're gonna, like, say something absolutely random and call it a day, um, or try to inject their own bias about, like, what you should be doing with your business, um, which is absolutely not satisfactory for, uh, the engineer. Um, so what this, uh, high-level exec did, um, he-- the guy was technical, but he built literally the harness that is supporting his model of choice, which in this

[36:49](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2209s) case was Fable 5.1, to be able to offer the quote autonomously. Uh, so they went from, like, doing this stuff for, like, months and just waiting to now in under a day, they can get a quote out, and it is very, very sharp. It's like ninety-five percent of the way there. Um, and basically the flow is like they have this gigantic, absolutely disgusting harness that they made, and it has many, uh, phases. Um, and then the, the, the, the model is, is going at it inside of this, and then it's like getting

[37:19](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2239s) a quote out, right? And then this quote, you need the, the, the, the high-level exec will look at it, will, will give feedback, will check and then fix the harness, but also will check with the engineering team to get them feed-- their feedback also. And then with all this information, it feed it back to the model. So you have this kinda external loop also going. Um, and it's working well, right? It's, uh, it's working well, and it's like, uh, you get now these model that are following the instruction very, very clearly because a lot of the stuff that was out there is now injected into the model.

[37:49](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2269s) And now you have--  I have-- I also have, uh, put this, this example because it's more down to earth. Uh, it's, uh, about video editing, right? So, like, three months, four months ago, if you were trying to video edit with, um, Opus or whatever it is, it would not be that great. Uh, but right now, it's actually working super well, e-even for, like, very, very long interview style, um, that I'm doing. So I'm doing, like, two hours, two hours and, and thirty-minute interview with a lot of context. And now it's able to do it autonomously from end to end, right? Takes about,

[38:19](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2299s) like, two hours to run, and I have, like, a screenshot of, like, the absolutely disgusting, um, software  that is doing this. I'm not using the software. The system is using the software. It's, like, inside this, uh, little thing, and it's just driving it, like, step, step by step. Um, so, uh, it's about ninety percent of the way there. The only thing I have to do is, like, very, very fine, uh, type of edit, um, and, uh, like, where usually, like, the multimodality of the model struggle with, like, the visual component. Um, but that's kinda-- it's kinda what it's able

[38:49](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2329s) to do. And you see there's like, there's like twelve step that it need to go through in order to understand what's going on. So you have like, uh-- Well, how my setup is that you have, uh, this-- the Opus that is just, like, going around inside this harness, like, going through, like, all the different tools that I, I created. Um, and at the end, it just spit out something, right? And then I can, like, look at it, like, uh, give some, some visual feedback on it, but also have, like, all of the traces of what the model have been doing inside Sentry. So it's just, like, sending it over there. And with

[39:19](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2359s) all of this, I'm able to kinda fix the harness so that, like, everything that the, the, the model struggle with it, now it can go back and get ingested into the next iteration. Um, so it just get, get better and better and, like, to the point that, like, I don't have to drive the software that much.

[39:34](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2374s) How would you process the trace?

[39:37](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2377s) Uh, what do you mean?

[39:38](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2378s) How would you process the trace from Sentry?

[39:40](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2380s) With the LM. So that's it. So you-- Like, uh, there-- Basically, you get, like, all the traces being, um, structured within the context of, uh, what s- what step it is, like, what i- what was done before or previously. So I log everything, everything, everything in there. Um, this is not very cost-effective, right? But I don't care because everything is happening, like, on my own, own stuff. Uh, and then I get all of this bulk of information dumped into Sentry, and then I have, like, these traces being used by another LLM to understand, like, what's going on and, like, what is

[40:10](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2410s) the issue with the, the, the model. So if I see something, and I'm like: "Why did you, like, do it like this?" And then they're like: "Well, I was not able to put the text behind you." Um, then what I can do is I can just use another model that is a segmentation model, and then now the problem is solved, and this goes into the tool call, right? Or, like, if it's struggling with, like, what I'm saying, I can injec-- give it, like to say, all the research I've done before to do the interview, so I can know precisely what type of like, um, uh, um, uh, how to say it, like, um,

[40:40](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2440s) nomenclature I'm using, right? But all of this is because I'm the expert, right? And I know, like, what the rules are, and I'm just injecting, baking that out into the harness. As soon as you bake this into the harness, now, like, if we look at the, at the, at the previous point that I mentioned where, like, the model, they can't-- they cannot infer the rule themself. They will try to, like, just invent them, and they're not that good at it. Um, but if you bake that into the model, now they know the rules, so they're just gonna follow it, like, pretty, pretty precisely.

[41:09](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2469s) Um, yeah, so that's, that's that. So, like, these project are kinda long-horizon type stuff. Like, uh, they, they, they supposed to take a long time, and then usually they run for a long time. Uh, but they work because, um, the, the long work is split into, like, very fixed small step, um, and each step can take a fresh agent. It doesn't need to take like a-- something that is, uh, more complicated. Yes, go ahead.  Yes.

[41:36](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2496s) How-- So you're talking about baking stuff into the harness dynamically as it's going around. How is it different from just keeping the rules and then [unclear]?

[41:46](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2506s) This is, this is a good question. Like, uh, the, the, the difference is that, like, the model is gonna use the software, right? So the model is not trying to do a whole bunch of stuff. So it's kinda delegating a lot of what it's doing to sub-process. The-- Some, some of the sub-process that it, that it has can be a very deterministic thing. In my case, sometimes it's like Parakeet that it's calling, and then just, like, going through the transcript. Another ca-- Another ca- case is, like, literally a segmentation model, right? But, like, if you try to bake this into, um, um, just like

[42:16](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2536s) instruction, uh, it doesn't have the scaffold to just, like, like, purge some of this context that it's, that, that it has, and then just, like, focus on this one task. So across every stages- Like the main orchestrator keep like the thing going, but like the sub, uh, agent that are working on this tech-- on this thing only have that thing to focus on, right? Um, that's kinda how, uh, how it work and like that shape appeared a-again and again in multiple of like the, the more, let's say, real-world, hard, long, uh,

[42:46](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2566s) horizon type of work that I've seen. It's always like a software that is kinda like becoming the harness around the harness, if you will. Uh, and also they don't give up. Like, uh, if you just try to like do some of these tasks with the model, they're gonna say like, "Yeah, I'm not gonna do this," right? But since they are in the harness and then like they have all this tooling, they just know the next step is that, and then they know it's possible. So if they know it's possible, the chances that you're gonna have a model that just say like, "I'm not doing this task," is very, very slim because it can just like use this, this kinda anchor

[43:16](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2596s) to keep going. Um, the learn-- the rule now are very explicit, and when they mess up, you can make it explicit. So this is the other element. And, uh, it al- can always go back and check its work, right? So i-I see it in the trace. Sometimes it's like, "Oh shit, I did that like two step ago. Let me fix that." And then just like restart one of the steps, go at it, and then it will-- is able to have a, a better, um, a better performance. And, and, uh, ex-- um, instead of like just continuing with like the errors, right? It can just go backtrack because it can check its

[43:46](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2626s) work, uh, pretty easily. So-

[43:48](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2628s) Can I ask a question really quick?

[43:50](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2630s) Yes.

[43:51](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2631s) Um, so like one of the things I was-- I guess I was surprised [unclear], but it's kind of connected to this now is like, um, let's say this like maybe [unclear], lots of those like dynamic agent workflows, right? Where your normal agent workflow, but you're specifying the shape. So maybe I need some kind of MapReduce style pattern or maybe I need some like loop until verification pattern or maybe I need some like adversary pattern.

[44:19](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2659s) Yeah.

[44:19](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2659s) And I guess, um, I guess I'm just curious if like the, uh, like if, if with any of these projects, you feel like you've been successful unlocking something that agents couldn't do by just sort of like their own intuition.

[44:36](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2676s) Yeah.

[44:38](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2678s) Like specifying the shape of how [unclear] agents need to work together. It's kind of funny [unclear].

[44:45](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2685s) Yeah. That's, that's a very, very, uh, um, a good point here. Um, from what I've seen, uh, with all of the different project, um, the-- in, in some of the s-- the, um, uh, the, the domain, they don't have good intuition about what is supposed to be, right? And it's usually because they don't know the rule, right? Uh, so if you have like a, a-- and actually, uh, in this specific scenario, there is a review pass that is going in, uh, the expert, right? As soon as you

[45:15](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2715s) go expert, there's a reviewer pass that is going there. Um, but from what I've, I'm seeing, it's like I had to put that there in order for it to kinda make sense and like, uh, keep going. Um, but, uh, um, my intuition is that if you look at all of these elements, right? And like the element of, um, uh, Continual Harness, the element of agent-to-agent communication, this type of, uh, um, like, um, structuring themself is kinda solved in some sense. They will or-

[45:44](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2744s) self-organize in, in a, in a, in a proper way. Um, what-whatever I showed here, right? This is the duct tape. This is like the manual stuff, um, that we, we've been doing. What I think in two thousand and twenty-seven will happen is like this engine will start to turn in, uh, uh, with itself. Like it will not have to do as much duct tape as, as we did. Does, does that answer like your question?  Okay, cool. Um, yeah, so in two thousand and twenty-s-seven, and like, uh, we already started to see it like appearing in some, uh, spot, um, is

[46:14](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2774s) that these agents are like spewing out like this kind of exhaust in some way of, uh, of like when they work. Um, and then it create all these artifact, these traces. Um, and these traces are logged somewhere. In that case, it was Sentry. In other cases, like literally like a, a literal log in the, in the, in the sandbox that you can then shove into a database. Um, but like you get these logs created, and then you can use that and, and, uh, modify the harness, right? Today it's

[46:44](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2804s) like kinda manual, and then you need an expert and stuff like that. Um, and if you try to train the model, it's usually kinda a bit more difficult, uh, to do it like, uh, on your own. Um, so it's mostly not done, but it's possible to train something and then like bring it back into the system. Um, so that's kinda what I think about. Um, so this is the engine. I think there-- we're gonna see a lot of improvement in the outer loop, right? The thing on the right in two thousand and twenty-seven. But also like there's three different spot in there that I think we'll still see a lot

[47:14](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2834s) of improvement. And it has to do with like this beautiful, um, figure that I stole from, uh, Prime Agent, uh, which has like this, this kinda hierarchy of, um, um, of, uh, of context and like this hierarchy of, um, uh, the, the-- basically this, this layering as, as a operating system, uh, for, uh, the agent within the harness, right? And on the right, you see like what we can do to change the information that is in here. So at L0, which is the model, you can fine-tune it,

[47:44](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2864s) right? At L1, which is like the active context, you can do compaction, right? To kinda change what goes in there in term of memory. In L2, you have like the, whatever, like the, the, the stuff that is kinda outside, uh, and you can do like agent gar-garbage collection or like if you have stuff in the disk, you can like do refinement here, like, uh, dreaming and stuff like that. Um, so this is kind of like a OS type of, of system that is getting created, which is now encap- passing the whole agent. So just to give you an

[48:14](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2894s) example here for L3, right? Right now, what we're seeing is like this type of kinda dreaming situation where, uh, let's say this is was from, uh, just like two days ago. Um, you have like the, the transcript that is there, and then you have all these logs that are getting created, and it-- like the agent is taking notes, and these notes are getting like fused into a wiki, and then this wiki is being used to be able to inject into the context. And this help in very long task, right? Like, uh, in the, in this database task, like the Opus, uh, five point five got better,

[48:44](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2924s) but also like in the Pokémon Red, like it was able to kinda like go into the place that it was supposed to go, versus when it doesn't have it or just using raw memory, it's a bit harder for the model to be able to do that. So this is really at the level of like the, the disk and like the files and all this stuff. So we have that, and if we go a layer down, we have the model working on kinda, uh, tooling, right? So to create its own tooling and, uh, other models. So this is a shape that I think is, is very, very interesting, where

[49:14](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2954s) you have the main model that is getting driven by the other model, right? So we have that from like NVIDIA GR00T 2. Um, GR00T 2 on its own is really good, right? Uh, but like when you have Astra telling it what to do, it's better, right? So we have this kinda dual element of now a frontier model being able to kinda use a lesser model or more specialized model. Um, if you had to, uh, put Astra in this situation, it will do very poorly. But if it can drive the model, um, it do--

[49:44](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=2984s) it's doing-- like the both of them together are doing super well. And you also have like this, um, I don't know if you've seen it, it's like the weight-space programming, uh, kind of blog post, um, where you have like the, uh, Astra editing the weight of a specific, uh, model to like fixed looping. Uh, there was some issue with the, um, with the experiment, but it was reproduced in a bunch of ti-- uh, in a bunch of, uh, of situation. Like, uh, Astra and like these, these bigger model natively kinda understand a bit what's going on in the

[50:14](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3014s) weight. So not only they can use, uh, different type of models, specialize, uh, they can also like literally train other model or like they can modify some of the model to be better at the certain type of, uh, of situation. So I think we're gonna see more of this, right? Two thousand and twenty-seven. I think like, uh, it just makes sense if you think about it, like having a, a very powerful orchestrator using, uh, like a lesser and or more specialized, uh, model. So if we go into like the model context boundary,

[50:44](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3044s) right? The sub I was talking about is still technically in the context, even though it's another model, right? When we go down here, we're talking about more of like the model itself, right? So compaction, I don't think it's going anywhere, right? But I think we might see a different type of compaction where the model decide to edit its own context as it, as it goes. Instead of just like keeping all the active context all the time, it's gonna know how to, uh, to like do fine edit. Yeah, go ahead.

[51:11](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3071s) Compaction of the model then would-- [unclear] like an API call, but there's obviously some problem going on in the actual  model to do the compaction, right?

[51:23](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3083s) Uh, y-yes, but sometimes it also triggers a tool call by the model itself, right? So this can also be like a very learned behavior where the model decide, "Okay, now it's time to do compaction because I'm looking at my state, and my state is, is like from the training that I had lead to worse performance," right? Um, so I think what's gonna happen is we're gonna see more of this, and we're gonna see more of this kind of learned editing, right? But in a-- editing in a, in a, in my view, like a very powerful fashion, a bit like what we've seen with the dreaming aspect,

[51:53](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3113s) right? Not only like that, but like the, the context that is supposed to go into the model can start to get edited, and like stuff that are irrelevant, the model can just erase it completely. Um, and then I think with the proper, uh, training, we should see, uh, should see some, some performance here, and then maybe compaction will not be a thing we think about anymore. The model is just like really, really good at knowing what to do well. So this is with, um, um, context language model, uh, research from, um, from, uh, Meta in September. Uh, but they, they saw that like, uh, when the-- It's kind of

[52:23](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3143s) like R-RLM-like in some shape or form, but now the model can edit completely the, the context instead of just keeping everything all the time. Um, this lead to a whole bunch of problem, right? But I think they're gonna get smoothed out  by, by, by other people. Um, and then you have, um, um, the, the weights, right? The weight themselves being modified, right? And so this is the weight of the model that is supposed to do the orchestrating-- uh, orchestration and also like do the, the, uh, subagent work. Um,

[52:53](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3173s) what we're seeing with like the pre-training, mid-training, like mid-mid post-training, post-post-training, um, is that this is kind of all blurred together. At some point, there's just like a bunch of data mix, right? And we're seeing that like some of these, these mix are getting like, um, uh, like they were, uh, uh, later, uh, usually are getting smoothed out and, uh, coming ear-earlier. Um, so we're seeing a whole bunch of different algorithms that are making this whole setup, um, more easy to, uh, to,

[53:24](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3204s) um, to work with, with-- for the, for the agent. Um, but the issue when you get to L0 is that, like, if you mess it up and you're injecting something in the agent that shouldn't be there, it's there there, right? Like it's in the weights now. Um, so, um, like, uh, in the harness it's not that bad because like it would-- like in the continual harness example, it can just roll back, knows what's, what's happening. In the case of like a billion parameter model that you just did a bunch of things, yes, you could do checkpointing. Uh, but like, um, there was a very

[53:54](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3234s) good, uh, article by Applied Compute where, um, they had the model like do that sort of like continual learning type of loop. Uh, but sometime they were not able, able to recover because they didn't know where it started to mess up, right? So you have to kinda keep backtracking again and again and again. Otherwise, you're gonna see like this sort of collapse where, um, you see the model improving, improving, improving, right? And then at some point, it just start to collapse and just like it is not recoverable at all. And this is something that you would most likely not want to have in the model that you're

[54:23](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3263s) post-training and to have in production, especially if, like, the collapse is very subtle, right? And it starts to accumulate. Um, so this is still a kinda... Yep.

[54:32](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3272s) There

[54:34](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3274s) is, um, just people in the last, like month that's out there that like talks about like, like [unclear] and then like a few different ones where they show that on these like modern research type tasks that actually the, the best thing that you can do for this like [unclear] stuff is to like take the best checkpoint and literally erase all the memory and let it-

[55:00](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3300s) Yeah, let it go again. Yeah. Kinda just like evolutionary type of, uh, of loop. Yep.

[55:08](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3308s) Exactly. Exactly. But the, the issue is that, like, if you take this point and then it was the wrong one for subtle reason, like 150 iteration down the line, uh, like, uh, you're screwed. Like, you, you made like a,  uh, like this, uh, e-e-evolution of the, of the system that is just like, uh, doomed to fail, right? Um, you made a dinosaur  effectively. Um, but yeah, like, uh, it-- I think it's gonna get fixed, right? I think, like, it's not something that is, like, absolutely impossible because if you think about it, it's just like looping

[55:37](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3337s) properly and knowing what to do. The issue mainly arise when, like, the model is grading itself or like the grader is like, um, accessible to the model in some shape, form. Um, then in this-- this scenario, you get the same problem we had with the sandbox as a harness shape, right? Where the model will kinda just, just latch on this and like, uh, I don't know. Like, they have this tendency of, like, being self-destructive if given the, the, uh, the, the option.

[56:07](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3367s) Somebody had a question? No? Okay, cool. Okay. Yeah. So what to do? Pragmatically, what we should be doing about all this? Um, I, I mean, for me it's, like, pretty simple, right? Like, um, you should keep as much output as possible, uh, for the agent. Don't go, like, crazy about it. But like, I think, like, if you're on the fence of, like, keeping traces and stuff, I think it's very important, especially, like, if you have workflow that is critical and you know, like, it can be improved. Like, there's just, like, a lot of alpha of, of keeping them in, uh, there.

[56:37](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3397s) And then I think the, the difficult part is trying to log the outcome next to it, right? And I think here you have to be very careful about what type of outcome you're taking because if you take the wrong one, you're gonna get something like this, right? So you have to like, um, uh, spend a lot of time, like, creating your traces and making sure you have-- you're collecting them in an automatic fashion, but also that you have, like, very good outcomes. Some of the outcome are delayed in time, and you have to take that into consideration. Um, and the, the best thing, in my opinion, to do, uh,

[57:07](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3427s) with this information is just try to modify whatever harness you have, right? Either the harness or the tooling or, like, whatever you're giving to the system, right? By using this. If you're able to find, like, uh, useful stuff with that, that's fantastic. And then you can bring this back up. And then technically speaking, if your harness is better, then your traces will be better. Then you-- it means, like, the, the signal that you get out of this is higher quality. And if you still see failure, right, in subtle area, it means that the model is not capable of doing this yet. So this is a

[57:37](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3457s) good point for training later on with that. But you know exactly the capacity gap that you have, and the model is, is starting from like a, a higher level, uh, vantage point versus like starting from, from nothing. Yeah.

[57:50](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3470s) [unclear]-- is that if you don't have a objective metric of like it work or how are we gonna improve it and-

[57:58](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3478s) Yes.

[57:59](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3479s) And this side, if you did have the objective metric, why wouldn't you just put it into this first loop?

[58:03](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3483s) Yeah, exactly.  Yeah. It's a, it's a very good question. Uh, but sometimes, like, the tooling that you have is not enough for the model to do it properly, and it's like very unstable. Um, so the-- like figuring out what is this objective that you're trying to optimize for is like the single most important thing that you can do in like your system in general, right? As soon as you know that, uh, you can, like, keep the trace, make sure you have the right context for this, right? Have the right context to actually have the model do that, and then you bring it back, like I said, right? Um, but like that part is

[58:33](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3513s) the hard part, right? Like you're gonna optimize it. Like the model will just wanna learn, but, uh, you might optimize the wrong thing, right? Um, so this is good. And, uh, this is still-- like this is like starting to bubble up right now. Like we have Engine in production, uh, right now. So Prime Intellect have their model factory, Applied Compute are doing that sort of stuff. Trajectory just launched their, their own thing. Uh, we're gonna see more of these things, right? Because now all of the tooling and the, the structure are in place to be able to do

[59:03](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3543s) like this kind of loop. Um, so like Prime Intellect have a, a very good example with NVIDIA Nemotron 2.5 Super VL. What a name. Um, and in like, uh, half a day, they were able to continuously like train it properly to climb up, uh, the AutomationBench. Uh, and it, it just went well, right? So they, they were able to do it properly. Um, so I think this shows that like the, the ecosystem is kind of ready for, um, this type of, um, of structure where you have, um, the model,

[59:34](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3574s) the context, the tool calling the result inside of our harness that is running, but also is outputting its stuff as it will iterate. It will be easier in some, um, uh, setting versus others, but I, I don't think it's like a, a problem anymore. I think it's like something real that we should prepare for, for 2027. So yeah, I think 2026 was harness doing most of the thing, and I think twenty-- 2027 is gonna be like mostly the engine that you're building around your thing that will be able to do the stuff that you want to.

[1:00:04](https://www.youtube.com/watch?v=QMtY2ZVLyUY&t=3604s) Thank you. Right on cue.
