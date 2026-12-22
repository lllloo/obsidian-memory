---
title: "Harnesses in AI: A Deep Dive"
description: Tejas Kumar 示範工具、護欄、context 管理、確定性驗證與安全介入，如何不改 prompt 就讓瀏覽器 agent 站穩
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/C_GG5g38vLU-ai-agent-harnesses
published: 2026-05-18
tags:
  - agent-framework
  - ai-agent
---

> [影片](https://www.youtube.com/watch?v=C_GG5g38vLU)，上架日以台灣時間計。場次：AI Engineer Europe 2026（2026-04-08 至 2026-04-10）。AI Engineer 官方閱讀頁由 defuddle 轉存，Related talks 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://assets.ai.engineer/sites/aiecode2025/knowledge-corpus/objects/sha256/37/37bc5765821b9e6ecd84881546a669c38bd51f4fa6edb1f62da04080b9b893ef.json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/C_GG5g38vLU/hqdefault.jpg)

## Slide chapters

49 slide and demo groups · Timestamps are approximate.

![AI Engineer Europe logo in a white frame on black.](https://assets.ai.engineer/sites/aiecode2025/sha256/099222ed3a40508baa117281b8765de70d74bc7dbd514791aa20e7c7d38d1c4f.webp)

AI Engineer Europe 0:00 The AI Engineer Europe opening card introduces Tejas’s talk on AI harnesses.

![Google DeepMind named as presenting sponsor.](https://assets.ai.engineer/sites/aiecode2025/sha256/94b8a83e75af54cd32eb742cc8be01b92271ca2d2903fa413c8fdc796bc24862.webp)

Presenting sponsor 0:05 Google DeepMind is the presenting sponsor.

![Braintrust, WorkOS and OpenAI named as platinum sponsors.](https://assets.ai.engineer/sites/aiecode2025/sha256/68dd09a71cc5a34236e56abd767a4cddd36fa2ed5d21068615234bd7c845b4f6.webp)

Platinum sponsors 0:10 Braintrust, WorkOS and OpenAI are platinum sponsors.

![IBM logo on the presentation screen, surrounded by the conference broadcast layout.](https://assets.ai.engineer/sites/aiecode2025/sha256/f640c50c02f09023680f63f0b6297c10b9b50a10e4e70b6e97ca4f6d80067d26.webp)

IBM 0:42 Tejas introduces himself as an AI developer advocate at IBM, where he says the team trains frontier models and builds harnesses.

![Title slide: AI Harnesses, From first principles.](https://assets.ai.engineer/sites/aiecode2025/sha256/c9540b5230ed5b32615cab71660af47e4814eac9ac40c2c7dc3681f59784344c.webp)

AI Harnesses: From first principles 1:25 The speaker introduces AI harnesses from first principles, noting that the term means different things in machine learning and AI.

![Slide asking Why Harness?](https://assets.ai.engineer/sites/aiecode2025/sha256/9589971f3ed314d260604c8eb5717bc072ae948e07ff46c24f5c82fc1e45f20d.webp)

Why Harness? 1:44 Kumar frames reliability as the reason to use harnesses: rented models are black boxes with variables users cannot control.

![Slide with the word Reliability.](https://assets.ai.engineer/sites/aiecode2025/sha256/fbabe9bf6114132af8b4a1fd2b9b118f33c49dc3220db873d0c4a2b230d3626f.webp)

Reliability 2:38 Tejas frames reliability as the goal of a harness: making agents do what they are meant to do despite variables in rented black-box models.

![Slide asking What Harness? with the subtitle From first principles.](https://assets.ai.engineer/sites/aiecode2025/sha256/5f359519c50a6fb5c443d94f077f8948332395e392b2708ccfc001577185cd6d.webp)

What Harness? 3:01 The talk turns from why harnesses matter to what a harness is, starting from first principles.

![Close-up of climbing rope threaded through a metal device attached to a harness.](https://assets.ai.engineer/sites/aiecode2025/sha256/58a89c5d0a5a523468703c9c0ee9ca860da539434657398866b0f3af5b6919c9.webp)

Climbing harness 3:09 A climbing harness gives Tejas Kumar a concrete starting point: climbers anchor themselves to something stable so they cannot drift too far.

![Slide lists evaluation harnesses for ML engineering and agent harnesses for AI engineering.](https://assets.ai.engineer/sites/aiecode2025/sha256/7f1817dfea71fa08f4ee87d473fc85265102e32b8ad6c2cf98f52d762050456d.webp)

What Harness? 3:55 An eval harness tests model outputs against inputs, much like a test suite and runner. The talk focuses on the agent harness used in AI engineering.

![Title slide reading Agent Harness.](https://assets.ai.engineer/sites/aiecode2025/sha256/18f2026d714ac37d3a213bb486921e74cfee91303fbaa2331d0e9746d80a99e9.webp)

Agent Harness 4:02 The speaker defines an agent harness as everything around the model that grounds it in reality and connects it to a stable environment. Claude Code is one example.

![Agent harness components: tool registry, model, context management, guardrails, and agent loop.](https://assets.ai.engineer/sites/aiecode2025/sha256/11a4f60776d7eca995a510a931cb2dbf39c167a02a6c53327928559aeaca9e08.webp)

Agent Harness 5:10 An agent harness surrounds the agent loop with a tool registry, model, context management and guardrails. A max-step limit can stop a run after a set number of tool calls.

![Code sets an agent task, opens a browser session, runs the agent loop, logs results, and closes the session.](https://assets.ai.engineer/sites/aiecode2025/sha256/6081c21fbe0d0ce59a4d4de142088d7b52962279fa1e03f77fe79a4c9a12c193.webp)

Agent demo entry point 6:38 The demo gives GPT-3.5 Turbo a Hacker News upvote task, opens a browser session, and runs the agent loop with tools and context before logging results and closing the session.

![Code specifies an older model and a task to upvote an eligible Hacker News story.](https://assets.ai.engineer/sites/aiecode2025/sha256/9b31bb811fc181d96b4783308ac4afa9ab60d7fc0ccf6e3aca14d5ddba19e457.webp)

Agent model and task 6:54 The demo pairs GPT-3.5 Turbo with a prompt to upvote the highest-ranked unvoted Hacker News story. The speaker says he will keep the prompt unchanged during the demo.

![TypeScript class opens a Chromium browser session and provides navigation and URL methods.](https://assets.ai.engineer/sites/aiecode2025/sha256/2a6f324d0cd4a340e02ffc2c0781ea5a6dbab16c70be35332aaf55ed37a7ff61.webp)

Hacker News agent demo 7:33 The demo asks an agent to upvote the highest-ranked Hacker News story it has not voted on. Its browser session uses Playwright to launch Chromium, create a page, and navigate; the task and tools then enter the agent loop.

![Browser session code shows navigation, URL retrieval, and page text extraction methods.](https://assets.ai.engineer/sites/aiecode2025/sha256/a4dea69bdf802e8660dd7b354f3beb8340a81a268771105cefb76d02bae0725e.webp)

Browser session methods 7:38 The demo wraps Playwright in a browser session: it opens Chromium, creates a page, navigates to URLs, and reads up to 4,000 characters of page text.

![Code opens a browser session, creates tools and context, runs the agent loop, and closes the session.](https://assets.ai.engineer/sites/aiecode2025/sha256/a5101dcc3bbceda0e5e82211e06056f5093868195272d63183f969c09deef6e1.webp)

Running the agent 7:51 The demo opens a browser session, passes it to the tools, and builds context from the task. It then runs the agent loop, logs the result, and closes the session in a finally block.

![TypeScript code defines tool registry types and begins a browser navigation tool definition.](https://assets.ai.engineer/sites/aiecode2025/sha256/35132b61d2c47874ea10c8a53cdea99758f7221bd5a13729d5bcab32c42f813b.webp)

Creating browser tools 8:12 createTools takes a browser session and builds a tool registry. The browser navigation tool starts with a name, description, and parameters; the speaker explains that execution calls the tool in the runtime.

![A browser navigation tool specifies a URL parameter and calls the session navigation method.](https://assets.ai.engineer/sites/aiecode2025/sha256/016e265da550e891af36aaf0b72b14fb600ecc20d0ba90b7b96370f8f2b4f26a.webp)

The browser\_navigate tool requires a URL string and passes it to session.navigate when executed.

![Code creates an initial message list from a system prompt and user task.](https://assets.ai.engineer/sites/aiecode2025/sha256/9a62e04fbb9aa22e0618e4630b3fb846cfea9b9799063515644e7d1815d1d65e.webp)

Creating the agent context 8:28 createContext returns just two messages. The system prompt tells the agent when to use tools, and the user message supplies the task. The entry point passes both messages to runLoop alongside the model and tools.

![Agent loop code checks for a stop response and returns the answer and trace.](https://assets.ai.engineer/sites/aiecode2025/sha256/1e23ae5503808c80f207c0ac007ebceb446099f848495f0adb033c157faec5f8.webp)

Returning the agent’s answer 8:49 When the model signals stop, the loop records a final answer event and returns the message content, the iteration count and the full trace. The result also identifies the model as the reason the loop stopped.

![Agent loop code shows the final-answer return and the start of the tool-call branch.](https://assets.ai.engineer/sites/aiecode2025/sha256/2ba631ccbe10b21fe9385a9302558c7e555c65edbae1cd09b9d64d6cfa1f2f0b.webp)

Handling tool calls 8:53 The model’s finish reason determines what happens next. A stop returns the answer immediately. A tool\_calls response starts a fresh list of tool events and loops through each requested function by name.

![Code executes each requested tool, records its result, and adds the result to the message history.](https://assets.ai.engineer/sites/aiecode2025/sha256/1b9b9a9ad5eadaeed86d0c47f26cf01999479d2597e5be742150033d05c6b75c.webp)

Executing and recording tool calls 8:58 The loop looks up each tool by name and runs it with the parsed arguments. It records the result or error twice, once in the trace for inspection and once in the message history so the model can use it on the next turn.

![Terminal output shows an agent navigating to Hacker News, retrieving stories, clicking an upvote link and reporting that it upvoted the highest-ranked story. The model stops after four iterations.](https://assets.ai.engineer/sites/aiecode2025/sha256/fab1aa24b8a4cead8f7b03461417d264d3291b1c2fbd60fa630c6362b2360dce.webp)

Hacker News agent run in four iterations 9:46 The agent opens Hacker News, fetches the stories and clicks an upvote link. On the fourth iteration it reports that it upvoted LittleSnitch for Linux. It never checks whether the vote went through.

![A Sourcetree diff for agent/7-index.ts highlights the new defaultGuardrails import and the updated runLoop call that passes guardrails alongside the model, messages and tools.](https://assets.ai.engineer/sites/aiecode2025/sha256/5febeb5a34d83d2c29c453431efa90f9cb01b7d70beb1b84397e4aa40d03560c.webp)

Adding guardrails to the agent loop 10:14 The first harness change adds one argument to runLoop. The diff imports defaultGuardrails and passes it between messages and tools, giving the loop a set of checks to apply as it runs.

![The TypeScript editor shows GuardrailResult and GuardrailFn types, maxIterations and maxMessages checks that return failure reasons when limits are reached or exceeded, and the beginning of combineGuardrails.](https://assets.ai.engineer/sites/aiecode2025/sha256/bb2f7b974e20d8fcd6d3cc146f1c6f578e3c209cc2afe4cb8c74dba50b4c65aa.webp)

Iteration and message limits in TypeScript 10:31 The two checks have different thresholds. maxIterations fails as soon as the count reaches its limit. maxMessages fails only when the message count exceeds its limit. Tejas uses the first to stop the loop and the second to trigger context compression.

![Code highlights the message-count guardrail above a function that combines guardrail checks.](https://assets.ai.engineer/sites/aiecode2025/sha256/8c141b63fd693edf8a79c9415fa48eae2c1ee13abcbe1d0b852c1922666470e0.webp)

Combining guardrails 10:37 The highlighted check rejects a message list that exceeds its limit. combineGuardrails runs each check in order and returns the first failure, including its reason. The agent can proceed only if every check passes.

![Code combines an iteration limit of 15 with a message limit of 50.](https://assets.ai.engineer/sites/aiecode2025/sha256/6acc86971d4ee49acb3007bc4333c47a1ec12f345bfadaed72a3c2c7dce3388d.webp)

Default guardrails 10:43 The demo sets the default limits at 15 iterations and 50 messages. By combining the two checks into one function, the agent loop can apply both with a single call.

![A source-control diff imports default guardrails and passes them to the agent loop.](https://assets.ai.engineer/sites/aiecode2025/sha256/773ce386341e0c51491b465b5c5cb1a1805ce1e18dabde60bd3fb6a8b113b1a1.webp)

Passing guardrails to the loop 10:50 The entry point imports defaultGuardrails and passes it to runLoop between the messages and tools. That puts the choice of guardrails alongside the code that prepares the agent’s context and tools.

![A loop diff adds context trimming and guardrail imports, a trimming flag, and a guardrail parameter.](https://assets.ai.engineer/sites/aiecode2025/sha256/7a4682c5bd733a8393b08a587caa7f121df44eb96c37df8ceced1bc6ded05eea.webp)

Agent loop changes 10:53 runLoop now accepts a guardrail function and imports a helper to trim context. The loop sets a 20-message context limit and adds a flag to each iteration’s trace so it can record whether it dropped older messages before the call.

![A loop diff trims messages, records whether trimming occurred, and stops if a guardrail fails.](https://assets.ai.engineer/sites/aiecode2025/sha256/0ca19cb9a88fa67f4b4ddcf5af9b2fe751d854f5fcba7562877eeae5fdd22fb9.webp)

Trimming context and checking guardrails 11:00 Before each model call, the loop trims the message list and compares its length before and after. It then checks the remaining messages and iteration count. If a guardrail fails, the loop returns the reason and trace without calling the model.

![A loop diff adds the context-trimmed flag to answer and tool-call trace entries.](https://assets.ai.engineer/sites/aiecode2025/sha256/a715f303b6f1c2c906298c97354fdbb96acb1612c4e8e984cab1271d58af1b41.webp)

Recording context trimming 11:08 Both paths through the loop now record contextTrimmed alongside contextSize. Whether the model answers or calls a tool, the trace shows how many messages it saw and whether the loop dropped older ones before that call.

![Code preserves the first two messages and retains recent messages within a limit.](https://assets.ai.engineer/sites/aiecode2025/sha256/9880d7e8c32ca82fb42a7968aa0149420d5c7be67028eb4d3f0de73336d4f39f.webp)

Context trimming 11:36 If the message list exceeds the limit, trimContext keeps the system prompt and original user task, then fills the remaining slots with the newest messages. The code drops the middle of the conversation without summarizing it.

![A code diff replaces session and loop setup in the entry point with a harness call.](https://assets.ai.engineer/sites/aiecode2025/sha256/ee8b2474733fe170a855b98b5896b5be0b900dfc7ff29d86709036f91207f6e7.webp)

Extracting the harness 12:01 The entry point hands the task and model to runHarness, then prints the result. The diff moves browser setup and cleanup, tool and context creation, and the guarded agent loop behind that one function call.

![The entry point defines a browser task and passes it and a model to the harness.](https://assets.ai.engineer/sites/aiecode2025/sha256/fabebbef178d16527a1e90b4fc6000357aaf05c42a2424afe7a74ce58f7116e6.webp)

Harness entry point 12:10 The entry point is down to 19 lines. It still defines the model and tells the agent which Hacker News story to upvote, but a single call to runHarness now handles execution. The last line prints the result.

![The harness opens a browser session, creates tools and context, runs the loop, and closes the session.](https://assets.ai.engineer/sites/aiecode2025/sha256/f70f1cf402697c9ee482d3ac1553579ee697ecc1ee6c109a51e635f03f1bcd1a.webp)

Running the harness 12:21 runHarness opens a browser session, builds the tools and task context, then passes both to the agent loop with the model and default guardrails. The finally block closes the browser even if the loop throws an error.

![Code editor showing harness imports and the start of runHarness.](https://assets.ai.engineer/sites/aiecode2025/sha256/53a170f47c7d02a5dd548d52820453a5abaaa3e5cfd23982d0f0f6c8602c0aad.webp)

Harness components 12:36 The harness brings together the browser, tools, context, guardrails and agent loop. Its result pairs the loop output with the task and model. The speaker flags the next problem: the agent claimed it had upvoted a story when it hadn’t.

![Source control diff adding verification options and result types to the harness.](https://assets.ai.engineer/sites/aiecode2025/sha256/0c6d373d9d1c58b1f91ebff0e842eb56cf7e442b60acbe1f5d677b73a601ce75.webp)

Verification types 12:49 The diff adds an optional verifier and an attempt limit to the harness. A verifier returns a pass/fail decision, a reason and an optional fatal flag. The harness result now records how many attempts ran and whether verification took place.

![Source control diff adding a verification callback and a three-attempt limit to the harness call.](https://assets.ai.engineer/sites/aiecode2025/sha256/51de53e562f7a840eb6b0d365635b6ab2a2aca7924eea036ac3af6c0e6d10929.webp)

Configure verification 12:59 The Hacker News demo passes a third argument to runHarness. It selects verifySuccessfulUpvote and caps the run at three attempts total. The speaker makes this change in TypeScript while keeping the prompt the same.

![Source control diff showing a loop that verifies each harness attempt and stops on success, fatal failure, or the attempt limit.](https://assets.ai.engineer/sites/aiecode2025/sha256/a4e86c59cc530c7bc46ea601128c7f349023e975d0b9c2d8273c4f54e0438b08.webp)

Harness retry logic 13:15 runHarness now delegates each try to runHarnessAttempt. If verification fails, the harness replaces the agent’s answer with the verifier’s reason. It retries only when the failure is nonfatal and another attempt remains.

![Code showing a harness retry loop and its verification-based return conditions.](https://assets.ai.engineer/sites/aiecode2025/sha256/d0fb2f8535c10a1c48e2d380974fd251914d727756631eea949c47635be908dd.webp)

Harness retry loop 13:49 The highlighted loop counts whole harness attempts. It defaults to one attempt, and the demo allows up to three. The harness returns early if there’s no verifier, the check passes or the verifier flags a fatal failure.

![Collapsed verification helpers above code that opens a browser session for a harness attempt.](https://assets.ai.engineer/sites/aiecode2025/sha256/ca717ff3de88a9be961f30e96c5c149fbb907abc841cc63dfa5c8dad38eba462.webp)

Harness attempt overview 13:59 Each runHarnessAttempt opens a browser session. The speaker explains how the separate, deterministic verifySuccessfulUpvote function checks the agent’s trace for a successful upvote click and can flag a failed login early.

![Code checks a recorded browser click and returns a successful verification.](https://assets.ai.engineer/sites/aiecode2025/sha256/a0731fa0d18b74df6ed613e019501813d6730341c781a78ba72fc688a1c14e2f.webp)

Successful upvote verification 14:17 The harness checks the agent’s tool history for an upvote click. It only reports success if the click lands back on the Hacker News homepage or /news.

![Code checks the agent trace for a login redirect and returns a failure if one is found.](https://assets.ai.engineer/sites/aiecode2025/sha256/73724d24fbcf670db3192133fc6b18f1195b41776d92be1836302b08ffdc008c.webp)

The verifier treats two login problems as fatal. Either the harness failed to log in, or a browser action landed on a login screen and the upvote never completed. If it finds neither, it still reports a missing successful click.

![Terminal trace shows an agent reaching a login screen and failing to complete an upvote.](https://assets.ai.engineer/sites/aiecode2025/sha256/e4e64df599d627eec1ef1fb70a39d7a40ba80b7d57495f0374018c855d925419.webp)

Harness reports the failed upvote 15:21 The agent clicked the top story’s upvote button and stopped after four iterations. The harness checked where the click landed, detected a login screen and marked the attempt as failed.

![Agent loop code highlights the call to the login handler before the trace is recorded.](https://assets.ai.engineer/sites/aiecode2025/sha256/dc23f0181ea571d21eacd6dcd8760ab3aca9b8528a5bc10eca3ad1ac4b357c16.webp)

Just before recording each tool-calling iteration, the agent loop calls the login handler if one is configured. On a login page, the harness fills in the credentials and submits the form. Elsewhere, the handler does nothing.

![Code in an editor shows a login handler adding an authentication message to the agent loop.](https://assets.ai.engineer/sites/aiecode2025/sha256/bb6dc93ebb9470d18c4b0130a7ec53251f8034c165bf2c751e408321bca0278b.webp)

Reporting authentication to the agent 16:50 When the login handler returns an event, the loop records it in the tool history and adds a user message to the agent’s queue. The message tells the agent it’s logged in and directs it back to Hacker News.

![A terminal launches an agent configured to upvote a Hacker News story.](https://assets.ai.engineer/sites/aiecode2025/sha256/5918dacbd9db7640b25925843b50efd1746b084518c5bb0661ff96433c657dd1.webp)

Launching the agent 16:59 The presenter runs npm run agent to try the Hacker News upvote again with the login handler in place. The terminal shows the model and task before any browser actions appear.

![Terminal output shows browser actions, automatic login handling and a successful upvote verification.](https://assets.ai.engineer/sites/aiecode2025/sha256/4962243dba8f02ef5e447a04f846b7e0965a7456704f9461c43a21aeeb0e7ae0.webp)

Agent run result 17:09 The first click triggered an automatic login. The agent returned to Hacker News, fetched the stories again and upvoted LittleSnitch for Linux, ranked second. The harness verified the click after six iterations in one attempt.

Read the talk

## AI Agent Harnesses: Building Reliability Around an Unreliable Model

![Selected presentation frame from Harnesses in AI: A Deep Dive — Tejas Kumar, IBM at 321 seconds](https://ai.engineer/api/talk-essay-media/072e4025113a80d0225233f8cadf0777770cd072528a81bbdbe0617d62fed338)

AI Agent Harnesses: Building Reliability Around an Unreliable Model

Tejas Kumar explains how tools, guardrails, context management, deterministic verification, and secure intervention turn an unreliable browser agent into a grounded system without changing its prompt.

From a talk by [Tejas Kumar](https://ai.engineer/speakers/tejas-kumar)

At a glance

### Ideas worth remembering

- An **agent harness** is the controlled infrastructure around a model, including tools, context management, guardrails, execution loops, and verification; it is not merely the agent loop itself. [4:11](https://www.youtube.com/watch?v=C_GG5g38vLU&t=251s)
- When an agent encounters a login wall and still reports success, **deterministic verification** of browser state and tool history can replace false confidence with an accurate failure. [9:24](https://www.youtube.com/watch?v=C_GG5g38vLU&t=564s)
- **Guardrails** can cap the number of iterations and messages in an agent run. With the basic context compression method, only selected information carries forward. [10:22](https://www.youtube.com/watch?v=C_GG5g38vLU&t=622s)
- A harness can handle authentication programmatically, access credentials outside the prompt, and inform the agent after the login flow succeeds. [15:16](https://www.youtube.com/watch?v=C_GG5g38vLU&t=916s)
- Handling login in the browser agent’s harness let it upvote the first Hacker News post without changing the task prompt or system prompt. [6:13](https://www.youtube.com/watch?v=C_GG5g38vLU&t=373s)
- Enterprise retrieval applications and **dynamically generated harnesses** illustrate a described practical application and a speculative future direction, respectively; only the browser workflow is demonstrated in the talk. [17:03](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1023s)

01 [1:17 ↗](https://www.youtube.com/watch?v=C_GG5g38vLU&t=77s)

### Why an agent needs a harness

![Selected presentation frame from Harnesses in AI: A Deep Dive — Tejas Kumar, IBM at 190 seconds](https://ai.engineer/api/talk-essay-media/92e48a40fcb8e155531d1446d3c27755a878a055a0fb8712421dfe7d51d6df9b)

Why an agent needs a harness

An AI application often depends on rented inference, limited context windows, and a model whose internal behavior its builders cannot directly control. Tejas Kumar frames the central engineering problem as **reliability**: an agent should perform its assigned job even when the underlying model is a black box and its outputs are nondeterministic. The harness addresses what the surrounding system can control rather than assuming the model alone will behave predictably. [1:17](https://www.youtube.com/watch?v=C_GG5g38vLU&t=77s)

The physical analogy is an anchor: a climbing harness connects a person to something stable and limits how far they can drift. In AI engineering, an **agent harness** is everything around the model that grounds its behavior in a stable, controlled environment. Kumar distinguishes this from a machine-learning harness used primarily to run inputs through models and assess outputs; his subject is the runtime infrastructure surrounding an acting agent. [3:13](https://www.youtube.com/watch?v=C_GG5g38vLU&t=193s)

This distinction also clarifies that a harness is not simply an **agent loop**. The loop is one component, while the harness includes the surrounding structures that govern how the agent acts, what resources it can consume, and whether its claimed result is actually true. In some designs, an outer harness loop can even manage repeated runs of an inner agent loop. [4:11](https://www.youtube.com/watch?v=C_GG5g38vLU&t=251s)

02 [4:11 ↗](https://www.youtube.com/watch?v=C_GG5g38vLU&t=251s)

### The working parts of a grounded agent

![Selected presentation frame from Harnesses in AI: A Deep Dive — Tejas Kumar, IBM at 354 seconds](https://ai.engineer/api/talk-essay-media/5bb92d03f338de96229b00eabdd08b60536646b0be4825477e8b4b00788afb0f)

The working parts of a grounded agent

Kumar identifies several recurring components: a **tool registry**, a model, context-management primitives, guardrails, an agent loop, and a verification step. Coding systems such as Claude Code, Cursor, and Codex illustrate the pattern through tools that can read files, write files, and execute bash commands. A harness coordinates these capabilities around a model rather than treating tool access as sufficient by itself. [4:11](https://www.youtube.com/watch?v=C_GG5g38vLU&t=251s)

**Context management** keeps the agent operating within practical limits, while **guardrails** constrain behavior such as excessive tool calls or repeated attempts. Kumar describes a maximum-step rule that terminates a run once it exceeds a specified threshold. These controls establish boundaries in application code instead of relying on the model to police its own resource consumption. [4:11](https://www.youtube.com/watch?v=C_GG5g38vLU&t=251s)

**Verification** closes the gap between an agent saying it succeeded and the external system demonstrating that it did. For a coding agent, Kumar gives examples such as running lint and tests after the work is complete. The broader principle is that success should be checked against evidence available in an environment the application controls, not accepted solely because the model declared the task finished. [5:19](https://www.youtube.com/watch?v=C_GG5g38vLU&t=319s)

03 [6:13 ↗](https://www.youtube.com/watch?v=C_GG5g38vLU&t=373s)

### A minimal browser agent exposes the failure mode

![Selected presentation frame from Harnesses in AI: A Deep Dive — Tejas Kumar, IBM at 552 seconds](https://ai.engineer/api/talk-essay-media/87fe49b4c4efc1ca1261845f7c1bbf1184e068f5281d36b47cbc5a509b76f050)

A minimal browser agent exposes the failure mode

The demonstration assigns a browser agent a specific task: visit Hacker News and upvote the first post. Kumar deliberately selects **GPT-3.5 Turbo** as an older model and commits to leaving both the task prompt and system prompt unchanged. The experiment isolates the effect of engineering the surrounding runtime: if the outcome improves, the improvement comes from the harness rather than stronger prompting. [6:13](https://www.youtube.com/watch?v=C_GG5g38vLU&t=373s)

The initial implementation uses **Playwright** directly to launch Chromium, create a browser context and page, and navigate through ordinary browser automation. A browser session is passed into a set of tools defined with a name, description, parameters, and executable implementation, following the tool structure Kumar attributes to OpenAI's SDK. The initial context consists only of a basic system prompt and the user's task. [7:26](https://www.youtube.com/watch?v=C_GG5g38vLU&t=446s)

An initial **agent loop** repeatedly requests a response, stops when the model signals completion, and appends events to a trace. On its first run, the agent reaches Hacker News, clicks an upvote control, encounters a login screen, and nevertheless reports success. The concrete defect is not merely that authentication is missing: the system has no independent mechanism to distinguish an attempted click from a completed upvote. [8:22](https://www.youtube.com/watch?v=C_GG5g38vLU&t=502s)

### How an unverified browser action becomes a false success

**Hacker News** Agent opens the target site.

**Upvote click** Agent clicks the voting control.

**False success** Agent reports completion without verification.

The initial agent mistakes attempting an upvote for completing one.

Read the diagram as text
- **Hacker News.** Agent opens the target site.
- **Upvote click.** Agent clicks the voting control.
- **Login screen.** The attempted vote requires authentication.
- **False success.** Agent reports completion without verification.
- Hacker News → Upvote click: attempts vote.
- Upvote click → Login screen: redirects.
- Login screen → False success: still reports success.

04 [9:24 ↗](https://www.youtube.com/watch?v=C_GG5g38vLU&t=564s)

### Add limits, preserve evidence, and verify failure honestly

![Selected presentation frame from Harnesses in AI: A Deep Dive — Tejas Kumar, IBM at 656 seconds](https://ai.engineer/api/talk-essay-media/b8c5a02f726b08fd94a4b4081fcc79a2e6acc4ee8e48a67f6761560f795b112b)

Add limits, preserve evidence, and verify failure honestly

The first incremental improvement introduces two explicit guardrails: **maximum iterations** and **maximum messages**. Exceeding the iteration limit stops execution; exceeding the message threshold triggers context compression. The loop also records metadata such as context size, making the runtime's interventions observable alongside the existing event history. [9:24](https://www.youtube.com/watch?v=C_GG5g38vLU&t=564s)

The demonstration's compressor preserves the system prompt, the user prompt, and the two most recent messages while removing the intervening history. Kumar explicitly describes this strategy as **basic and naive**, noting that better approaches exist. Its value in the demonstration is conceptual clarity: context control is implemented as deterministic application behavior, but aggressively discarding intermediate messages can sacrifice potentially relevant state. [11:15](https://www.youtube.com/watch?v=C_GG5g38vLU&t=675s)

Kumar then moves the orchestration into a function called **run harness**, initially changing the organization rather than the behavior. A subsequent revision introduces a verification function and a maximum-attempt setting: an outer harness loop can run an inner attempt up to three times. This layering demonstrates why the harness is more than the agent loop, because policy and retry limits are enforced around the underlying execution. [12:09](https://www.youtube.com/watch?v=C_GG5g38vLU&t=729s)

The verifier inspects the accumulated tool history rather than trusting the model's summary. It rejects a run when an automatic-login tool reports failure or when the browser remains on a login URL without a successful recovery, even if the agent claims the upvote happened. At this stage the task still fails, but it now **fails truthfully**: the system can distinguish a real unresolved problem from an invented success. [13:11](https://www.youtube.com/watch?v=C_GG5g38vLU&t=791s)

05 [15:16 ↗](https://www.youtube.com/watch?v=C_GG5g38vLU&t=916s)

### Handle authentication outside the model

![Selected presentation frame from Harnesses in AI: A Deep Dive — Tejas Kumar, IBM at 958 seconds](https://ai.engineer/api/talk-essay-media/71e0d83788fdb3366d0a9d667bb28eccd80105d9c6a62aa852d79f7ad347d01b)

Handle authentication outside the model

The final improvement adds a **login handler** that checks the browser's current URL during each agent-loop cycle. When the browser is not on a login page, the handler returns without intervening. When the browser reaches a login page, the harness fills credentials into the form and submits it through deterministic browser automation. Kumar notes that the credentials could come from an environment variable rather than being embedded in a prompt. [15:16](https://www.youtube.com/watch?v=C_GG5g38vLU&t=916s)

This placement matters: authentication is performed **by the harness, not by the agent**. The surrounding runtime can access the required secrets, execute the login procedure programmatically, and append a message telling the agent that authentication has been handled. The model remains responsible for pursuing the task, while application code handles the predictable, sensitive transition that previously caused the agent to fail. [16:07](https://www.youtube.com/watch?v=C_GG5g38vLU&t=967s)

With the handler in place, the demonstration opens Hacker News, reaches the login flow, authenticates, completes the upvote, and reports success after six iterations. Kumar additionally checks the resulting page and observes that an unvote action is available, providing external evidence that the upvote occurred. The task prompt and system prompt remain unchanged throughout, so the demonstrated improvement comes from **guardrails, deterministic intervention, and verification** around the model. [17:03](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1023s)

### Deterministic authentication inside the agent loop

**Check browser URL** Login handler runs inside the agent loop.

**Notify agent** Harness adds an authentication message.

**Complete upvote** Agent finishes the requested browser action.

**Confirm outcome** Available unvote action confirms success.

The harness resolves login programmatically before the agent completes the requested upvote.

Read the diagram as text
- **Check browser URL.** Login handler runs inside the agent loop.
- **Detect login page.** Authentication is required.
- **Submit credentials.** Harness fills and submits the login form.
- **Notify agent.** Harness adds an authentication message.
- **Complete upvote.** Agent finishes the requested browser action.
- **Confirm outcome.** Available unvote action confirms success.
- Check browser URL → Detect login page: identifies authentication page.
- Detect login page → Submit credentials: triggers form submission.
- Submit credentials → Notify agent: records completed login.
- Notify agent → Complete upvote: agent continues.
- Complete upvote → Confirm outcome: enables unvote.

06 [6:13 ↗](https://www.youtube.com/watch?v=C_GG5g38vLU&t=373s)

### Where harness engineering leads—and where the example stops

![Selected presentation frame from Harnesses in AI: A Deep Dive — Tejas Kumar, IBM at 629 seconds](https://ai.engineer/api/talk-essay-media/d2f52d8ae755148e26c0bd4bd8c1f21cfa87e87ef54761492b40196db3afe508)

Where harness engineering leads—and where the example stops

Kumar argues that a strong harness can make a less expensive or smaller model useful by compensating for nondeterminism with stable application logic. His browser demonstration supports a bounded version of that argument: an older model completes one specific workflow after the runtime gains authentication handling and outcome verification. It does not establish that every task can be made reliable this way, nor does the example compare multiple harness designs or provide broader performance measurements. [6:13](https://www.youtube.com/watch?v=C_GG5g38vLU&t=373s)

He also describes **Open RAG**, an open source project at IBM that he says is deployed in enterprise environments to perform RAG operations over sources including Teams, calls, PDFs, and invoices. In this account, harness engineering supports asking questions over sensitive, siloed internal data with enterprise-level security. The transcript identifies the intended role of the harness but does not detail the project's security architecture or provide independently measured results. [18:02](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1082s)

Finally, Kumar presents **dynamically generated harnesses** as a speculative future direction: before attempting a task such as buying a flight ticket, an agent might create its own task-specific constraints and verification structure. He compares the idea to an expanded form of plan mode and imagines a system anticipating where it might hallucinate before acting. This is a proposed possibility, not a demonstrated capability or a confirmed prediction. [19:07](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1147s)

### Related talks

- [Building Effective AI Agents: When to Use Them and How to Build Them](https://ai.engineer/talks/D7_ipDqhtwk-effective-ai-agents) Barry Zhang
- [Building Agents with Model Context Protocol - Full Workshop with Mahesh Murag of Anthropic](https://ai.engineer/talks/kQmXtrmQ5Zg-building-agents-with-mcp) Mahesh Murag
- [12-Factor Agents: Patterns of reliable LLM applications — Dex Horthy, HumanLayer](https://ai.engineer/talks/8kMaTybvDUw-12-factor-agents) Dex Horthy

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=C_GG5g38vLU&t=0s) [upbeat music] Hello, everybody.

[0:16](https://www.youtube.com/watch?v=C_GG5g38vLU&t=16s) Everybody's head turned up. Hello. Hi. Hey. How was lunch? Was it good? Yep. Yeah. You didn't like it, huh? It's like British food. Anyway, hi, I'm Tejas. Uh, I'm-- I'll be your s- first speaker this afternoon.

[0:28](https://www.youtube.com/watch?v=C_GG5g38vLU&t=28s) Tejas, that's pronounced like contagious. Uh, don't worry, I'm not. Um, hopefully, my, my joy in AI is... Uh, and I've had the privilege of working at a number of different places over my career in one form or the other.

[0:38](https://www.youtube.com/watch?v=C_GG5g38vLU&t=38s) It's just been an absolute joy to learn from the best. Uh, today, I'm a AI developer advocate at IBM, uh, where we, we do things with AI, believe it or not.

[0:47](https://www.youtube.com/watch?v=C_GG5g38vLU&t=47s) We train frontier models, we build harnesses. It's, it's really, uh, it's a fun lab to work in. Um, but that's not what I'm here to talk to you about today.

[0:54](https://www.youtube.com/watch?v=C_GG5g38vLU&t=54s) Today, I'm here to talk to you about AI harnesses. AI harnesses. Before I move forward, I would love to just have a show of hands. Um, how many of you are, like, confident in your understanding of AI harnesses?

[1:05](https://www.youtube.com/watch?v=C_GG5g38vLU&t=65s) Like, you're like, I could present this on stage today. Look around. Look around. No, seriously, look around. That's why we're doing this talk. Okay? This is my hope. I want you to-- If I ask you this at the end of the talk, right, I want you to be like, "Oh, I, I, I get it now."

[1:18](https://www.youtube.com/watch?v=C_GG5g38vLU&t=78s) That's the whole point. I have literally nothing to gain from this other than I, I shared knowledge. Okay? Um, because also this term is kinda everywhere. You may have heard it used like fifty-two thousand times today.

[1:28](https://www.youtube.com/watch?v=C_GG5g38vLU&t=88s) Um, and it means different things to different people. 'Cause, like, in the machine learning world, it means, like, a glorified test suite for machine learning models. But in the AI, in the AI world, it means something different.

[1:37](https://www.youtube.com/watch?v=C_GG5g38vLU&t=97s) And so today, we're gonna understand this in detail. It's a deep dive, but it's eighteen minutes long. So let's, let's move forward. Um, I wanna start by talking about why harness, like, why do we use harnesses?

[1:47](https://www.youtube.com/watch?v=C_GG5g38vLU&t=107s) And the reason for this is because we pay rent to companies that give us compute, give us inference, give us tokens in return. Some of you maybe work for companies that have frontier models like Anthropic or Google or whatever, and you may be, what was the term?

[2:02](https://www.youtube.com/watch?v=C_GG5g38vLU&t=122s) Token billionaires, yeah. Um, I'm not that. Uh, I am maybe with Watson, uh, models, but, but a-- the vast majority of us aren't token billionaires. We, we pay rent.

[2:12](https://www.youtube.com/watch?v=C_GG5g38vLU&t=132s) We literally pay twenty dollars a month for Claude Pro, um, and then you get a context window that's limited, and you get, like, you know, you, you don't get the full hog, so to speak.

[2:20](https://www.youtube.com/watch?v=C_GG5g38vLU&t=140s) And the model you rent is, is a black box. Like, they could at any time, I'm not saying they do, but they could, if Opus is somehow not available, they could serve you Sonnet even though it says Opus.

[2:30](https://www.youtube.com/watch?v=C_GG5g38vLU&t=150s) You would never know, right? Um, and so it's just a big-- there's too many variables that we cannot control. So why harness? Because the name of the game with harness is reliability.

[2:41](https://www.youtube.com/watch?v=C_GG5g38vLU&t=161s) Um, I really hope I'm not supposed to stand in front of this white line, uh, and then I'm just not in the camera. Anyway, whatever. Um, it's reliability. It's, it's making sure that the agents we build do what they do, period.

[2:54](https://www.youtube.com/watch?v=C_GG5g38vLU&t=174s) Irrespective of the black box model, irrespective of the, of the, the thing we rent, and so on. Okay? Now that we understand why harness, let's talk about what a harness even is from first principles.

[3:04](https://www.youtube.com/watch?v=C_GG5g38vLU&t=184s) Like, let's, let's take it all the way back to harnesses that we know and understand. Uh, if you've ever, uh, you know, climbed a mountain or something, or you've seen someone, this is a harness.

[3:13](https://www.youtube.com/watch?v=C_GG5g38vLU&t=193s) It's, like, mountain climbers literally will, like, harness themselves to what? To a mountain because it's stable, and they can't go off the rails, literally. Um, it, it-- they, they anchor themselves in something stable so that they can't drift too far.

[3:28](https://www.youtube.com/watch?v=C_GG5g38vLU&t=208s) Okay? That's, that's what a harness is by design. When you have-- Any dog owners here? You have dogs? You, you walk your dog on a harness. Okay? That's-- Why?

[3:36](https://www.youtube.com/watch?v=C_GG5g38vLU&t=216s) Because your dog doesn't go and bankrupt you with tokens. Okay? [audience laughing] Um, that's, that's what a harness is. Um, but the problem is, if we think about what harness, there's really two types.

[3:48](https://www.youtube.com/watch?v=C_GG5g38vLU&t=228s) Th-there's one from the machine learning world, which as I mentioned, is kind of like a test suite and a test runner. Um, you give a model some inputs, and you see the quality of the outputs.

[3:55](https://www.youtube.com/watch?v=C_GG5g38vLU&t=235s) That's not, this is not ML engineer Europe. Uh, we're gonna talk today about the agent harness that is common in AI engineering. Okay, so what, what is an agent harness?

[4:05](https://www.youtube.com/watch?v=C_GG5g38vLU&t=245s) An agent harness, and, and this is kind of the money shot here. The agent harness is-- I'm not making money off this. It's just an expression. The, the agent harness is everything around the model that gives it grounding in reality.

[4:19](https://www.youtube.com/watch?v=C_GG5g38vLU&t=259s) It's literally the thing that ties it to a stable environment, okay? An agent-- So Claude Code, for example, can be considered an agent harness, and some of you will say, "Oh no, it's a coding agent."

[4:27](https://www.youtube.com/watch?v=C_GG5g38vLU&t=267s) Absolutely, it's a coding agent, but it's a harnessed coding agent. An agent harness has more or less the same typical suspects, moving parts. Number one, it's got a tool registry.

[4:40](https://www.youtube.com/watch?v=C_GG5g38vLU&t=280s) Um, almost ev-- Like so Claude Code, Cursor, Codex, they have tools to read from the file system, to write, to execute bash commands, right? They have a tool registry.

[4:47](https://www.youtube.com/watch?v=C_GG5g38vLU&t=287s) They have a model, and some of them allow you to choose a model, some of them allow you to not. They have a model. They have primitives for managing context.

[4:55](https://www.youtube.com/watch?v=C_GG5g38vLU&t=295s) Um, almost every harnessed agent runtime today will compact its own context, right? That's, that's, that's the job of the harness. Um, guardrails are another part of a harness. For example, max steps.

[5:08](https://www.youtube.com/watch?v=C_GG5g38vLU&t=308s) Anyone using max steps? Do not do more than five tool calls. That's a guardrail, and so if, if you do that, you just kill the, kill the run, right?

[5:16](https://www.youtube.com/watch?v=C_GG5g38vLU&t=316s) Um, an agent loop is another part of an agent harness, which is crazy. This is where some people I've spoken to preparing this talk, um, will say, "Wait, isn't a harness just the agent loop?"

[5:25](https://www.youtube.com/watch?v=C_GG5g38vLU&t=325s) No, it's the stuff around the agent loop. In fact, it could be a loop around your agent loop. It could be an M loop, and we'll look at that a little bit in some code.

[5:34](https://www.youtube.com/watch?v=C_GG5g38vLU&t=334s) And then finally, there's a verify step. Uh, this is, for example, in a coning-- coding agent. After the work is done, a verify step would be, "Hey, let's en-- let's run lint, let's run tests, let's make sure nothing broke."

[5:45](https://www.youtube.com/watch?v=C_GG5g38vLU&t=345s) Right? So almost every-- I'll use code, coding agents as an example, but you could have a harness for anything. Uh, and it's, it's amazing 'cause it really grounds black box models in a stable environment that you control.

[5:57](https://www.youtube.com/watch?v=C_GG5g38vLU&t=357s) Okay? I'd like to show you a demo, and what we're gonna do together is we're gonna build a harness, a barebon-- baby's first harness. Let's call it a poor man's AI harness together, so we understand from first principles how this works.

[6:10](https://www.youtube.com/watch?v=C_GG5g38vLU&t=370s) We're gonna build a computer-use agent

[6:12](https://www.youtube.com/watch?v=C_GG5g38vLU&t=372s) That has a job. The job is go to Hacker News and upvote the first post, okay? It's a computer-use-- It's a browser-use agent. We're going to use a really bad model intentionally.

[6:21](https://www.youtube.com/watch?v=C_GG5g38vLU&t=381s) We're using GPT-3.5 Turbo, which is like 2023, right? Um, but we're going to harness it so that it can actually do the job, and we're gonna save money. So let's-- Uh, I've spoken too much.

[6:32](https://www.youtube.com/watch?v=C_GG5g38vLU&t=392s) Uh, let's just get into the demo. Uh, and, and so let's-- Welcome to my project. This is my project. Hello, everybody. Um, this is the entry point. Can you see that?

[6:42](https://www.youtube.com/watch?v=C_GG5g38vLU&t=402s) Is it too... Yeah. You want it bigger? Let's do bigger. Okay. So this is not-- Actually, this room is too bright. Let's do light mode. It's, uh, I... It's not my nature, but sometimes.

[6:55](https://www.youtube.com/watch?v=C_GG5g38vLU&t=415s) That's better, yeah? Okay. So we have, we have a model, and we're trying an old... I'll just... Sorry. Uh, we [laughing]

[7:03](https://www.youtube.com/watch?v=C_GG5g38vLU&t=423s) We-- Shouldn't have seen that. Uh, no, we'll, we'll try an old model. And this is the prompt. This is the, this is the task. This is literally my prompt.

[7:10](https://www.youtube.com/watch?v=C_GG5g38vLU&t=430s) Upvote a story. I just described it. Um, for the purpose of this demo, we will not change the prompt at all because a lot of us think, "Hey, my agent is not doing what it's supposed to do, so I just need to prompt it harder."

[7:22](https://www.youtube.com/watch?v=C_GG5g38vLU&t=442s) Right? That's not always true. I need to change the system prompt. We're not gonna touch any prompts here. We're just going to build a harness, and the outcome will change.

[7:29](https://www.youtube.com/watch?v=C_GG5g38vLU&t=449s) Um, we, we log some things to the console, and then we start a browser session. Okay, what's a browser session? It's literally just Playwright, not Playwright MCP, like Playwright, Playwright, where this is just a class I made with an open method that launches Chromium and gets a context and makes a page and then navigat-- We're just literally

[7:44](https://www.youtube.com/watch?v=C_GG5g38vLU&t=464s) calling the Playwright functions, yeah. This is, this is just traditional engineering. Um, so we create a session, we open the session, meaning a browser window and a context, and then we create our tools, and we give that browser session to the tools, and we create a context, and we give the task, meaning the prompt here, to the

[8:01](https://www.youtube.com/watch?v=C_GG5g38vLU&t=481s) context. Now, createTools is literally what it sounds like. It's here. There's just some types, and createTools is a function that takes a browser session and gives you, like, tools.

[8:11](https://www.youtube.com/watch?v=C_GG5g38vLU&t=491s) And these tools are not-- I didn't invent this. This is from OpenAI's SDK, okay? So you have, um, the name, the description, parameters, and execute, a way you actually call the tool in your runtime.

[8:20](https://www.youtube.com/watch?v=C_GG5g38vLU&t=500s) And, and there's just tools for-- I made this. It's very easy. Um, so that's my tools. And then createContext. You may think, "Whoa, context engineering." Absolutely not. It's-- This is my context.

[8:30](https://www.youtube.com/watch?v=C_GG5g38vLU&t=510s) There's nothing here. It's just a system prompt, literally the most basic system prompt and the user's task. This is basic, basic. And then we have runLoop, which is just running the agent in a loop.

[8:41](https://www.youtube.com/watch?v=C_GG5g38vLU&t=521s) So what it's doing here, we can actually just look at this too. Um, while (true), so it is an agent loop, and we get a response from the agent, and we see if the response says stop, meaning if the LLM says, "I'm done," then we return the value.

[8:56](https://www.youtube.com/watch?v=C_GG5g38vLU&t=536s) If we get any other response, we don't do anything except add these events into a trace. So we just push history into a big list of history. Does it make sense?

[9:05](https://www.youtube.com/watch?v=C_GG5g38vLU&t=545s) And so that's all we're doing here. This is just a loop where we just collect events until we're done. Okay? So this is super basic. Now let's see how it works.

[9:12](https://www.youtube.com/watch?v=C_GG5g38vLU&t=552s) So I'm gonna come over here, and I'm going to do... Are you okay, sir? Do you need water? I'm going to npm run agent. Um, and so it's gonna open Chromium.

[9:22](https://www.youtube.com/watch?v=C_GG5g38vLU&t=562s) It's gonna... Okay, Hacker News. So far, so good. Click upvote. Oh, no. So we, we hit a login screen, and then it kind of panicked and crashed. Um, but look, it, it lies.

[9:31](https://www.youtube.com/watch?v=C_GG5g38vLU&t=571s) You see this? Um, this is a problem. And so what's the solution? Prompt it harder. No. Change the system prompt. Always log in with these credentials included in the system prompt.

[9:41](https://www.youtube.com/watch?v=C_GG5g38vLU&t=581s) No. Um, so how do we then solve this? And look, we-- Because of my logging, we can actually see it just clicks the upvote button and then considers it a success.

[9:51](https://www.youtube.com/watch?v=C_GG5g38vLU&t=591s) Doesn't verify. This is the job of a harness, okay? So now incrementally, we're going to slowly start building a harness. Um, and so let's just mo-- I'm not gonna write code here.

[10:01](https://www.youtube.com/watch?v=C_GG5g38vLU&t=601s) I'm not gonna live code because we don't write code anymore. We inspect diffs, right? Anyone write code by hand? You don't. Maybe, actually, you do belong here. Anyway, so, um, [laughing]

[10:11](https://www.youtube.com/watch?v=C_GG5g38vLU&t=611s) I'm kidding. So this is, um, this is the first change we're going to make. This was our index file, and we have this runLoop that I showed you, but now we're gonna add one thing to it, which is default guardrails.

[10:22](https://www.youtube.com/watch?v=C_GG5g38vLU&t=622s) We're gonna create some guardrails, okay? Um, what do our guardrails look like? Well, let's go and look at it in the editor, um, with guardrails over here. And so we have some types, but these are our guardrails.

[10:32](https://www.youtube.com/watch?v=C_GG5g38vLU&t=632s) We have two. maxIterations, meaning if you do more than six steps, I'm gonna kill you. And maxMessages, meaning if you have more than this many messages, I will compress the context.

[10:41](https://www.youtube.com/watch?v=C_GG5g38vLU&t=641s) These are just guardrails, okay? A little utility to combine them, and we just-- we can compose them here. We can do, like, as many as we want. So now let's go back to our changes.

[10:51](https://www.youtube.com/watch?v=C_GG5g38vLU&t=651s) That's the guardrails. We-- If we go back to the agent loop, we actually use the guardrails here in this diff, and so we include the guardrail functions, and we can see that here what we're doing is we're checking how many messages have we accumulated, and we just, like, trim the context if it's too much.

[11:07](https://www.youtube.com/watch?v=C_GG5g38vLU&t=667s) Um, but what I did wanna show you is here at the end, um, we, we push context size. We-- Just some more metadata about what we've done with our guardrails, okay?

[11:16](https://www.youtube.com/watch?v=C_GG5g38vLU&t=676s) Um, our context compressor is extremely basic and extremely naive. This is what it does. Um, let me actually open this with syntax highlighting to spare you. Um, this is what it does.

[11:26](https://www.youtube.com/watch?v=C_GG5g38vLU&t=686s) So what we're doing is if we always keep the system prompt and the user prompt and the most recent two messages. So if the guardrail is triggered, we always remove everything after the system prompt and the user prompt in the middle, and we keep the last two messages.

[11:40](https://www.youtube.com/watch?v=C_GG5g38vLU&t=700s) This is super naive. Don't do th-- There's better ways, but this is we're-- babies first. We're g- we're getting there. So we- we're starting to have a harness, but it's not called a harness, but this is really, like, a h- a pregnant harness.

[11:51](https://www.youtube.com/watch?v=C_GG5g38vLU&t=711s) Like, it's almost born, okay? And so what we're gonna do is let's just call it a harness now. So I'm gonna show you another diff where we... Here, check this out.

[12:00](https://www.youtube.com/watch?v=C_GG5g38vLU&t=720s) Index. We've deleted almost everything, um, and we've moved it into this file called harness. Uh, let's go look at our entry point now. In index, it's, it's all gone.

[12:09](https://www.youtube.com/watch?v=C_GG5g38vLU&t=729s) So the prompt is there, but this is-- it's like nineteen lines of code, and we just have runHarness. We've taken all the logic from here and hidden it in a function called runHarness.

[12:18](https://www.youtube.com/watch?v=C_GG5g38vLU&t=738s) And as you would expect, runHarness does exactly the same thing as we did in the index, okay? Nothing new is here except maybe, like, a print function, which is just console.log.

[12:25](https://www.youtube.com/watch?v=C_GG5g38vLU&t=745s) Is this clear so far? Yeah, we just moved stuff. Now that we have something called a harness, we can actually use it. And let's solve the problem of lying first before we solve the problem of logging in as me.

[12:36](https://www.youtube.com/watch?v=C_GG5g38vLU&t=756s) Yeah, because it says I, I upvoted, it did not. I want to know. So what we're gonna do is we're gonna add some guardrails and, and have it tell the truth, like, "If you failed, tell me the truth."

[12:46](https://www.youtube.com/watch?v=C_GG5g38vLU&t=766s) Um, how might we do that? Well, we'll check it out here. So many, many things changed, um, or not, I don't... Hang on a second.

[12:59](https://www.youtube.com/watch?v=C_GG5g38vLU&t=779s) Yeah, okay. D-did, many, many things changed. So we runHarness, and we added a third argument here, which is a verify step and maxAttempts. maxAttempts goes to our guardrail.

[13:07](https://www.youtube.com/watch?v=C_GG5g38vLU&t=787s) So if, if you took more than three tries to do this, just give up. And if we go to the harness, we added a lot of things, um, that are just manual code.

[13:16](https://www.youtube.com/watch?v=C_GG5g38vLU&t=796s) This is not different prompt. This is my logic. Um, the main logic is runHarness no longer wraps over the code we moved, but we move that to a different function called runHarnessAttempt.

[13:28](https://www.youtube.com/watch?v=C_GG5g38vLU&t=808s) So if we, if we come to run harn-- Let's go here. I need to check the branch out, sorry. Yeah. So now if we go to runHarnessAttempt, I'll collapse this, I'll collapse this, I'll collapse all of these.

[13:42](https://www.youtube.com/watch?v=C_GG5g38vLU&t=822s) And if we go to runHarnessAttempt, now this is the same thing from our index. We just moved it into a function called runHarnessAttempt because our main runHarness is just a loop that runs no more than three times.

[13:52](https://www.youtube.com/watch?v=C_GG5g38vLU&t=832s) Okay? Is this clear? So we're just enforcing the max steps, but at the harness level for safety. Um, then we have runHarnessAttempt that calls it. We have this function called verifySuccessfulUpvote.

[14:03](https://www.youtube.com/watch?v=C_GG5g38vLU&t=843s) I wrote this. I'm-- This is deterministic. That's what I wanna show you. What does this do? Well, we see if-- Do you remember we were tracing in the agent loop?

[14:12](https://www.youtube.com/watch?v=C_GG5g38vLU&t=852s) We're just adding history events. So we reflect on that, and we see if there was a browser click on the upvote, and if it's successful, but really successful, then we say true.

[14:22](https://www.youtube.com/watch?v=C_GG5g38vLU&t=862s) But there's a huge but here, which is we have now cases for failed login. If there's a tool named harness auto login, and if the message starts with failed, then we return early, and we say, "No, no, this failed."

[14:33](https://www.youtube.com/watch?v=C_GG5g38vLU&t=873s) We're, we're removing the lie, okay? Similarly, unrecovered login redirect. We look over our agent loops tools that we've been pushing into, um, and if we see that the harness auto login didn't run, and now we're on the page that is the login URL, then again, we just fail, okay?

[14:52](https://www.youtube.com/watch?v=C_GG5g38vLU&t=892s) Um, and so what, what we're doing is we're just adding, like, if this happened, if this happened, just, just fail, return early. Is this clear? This is what a harness does.

[14:58](https://www.youtube.com/watch?v=C_GG5g38vLU&t=898s) And so let's run this now with the harness, uh, npm run agent. And now it's gonna go on Hacker News, and we're gonna repeat the same cycle, okay? It's gonna come here, and now it's still failed, but look, it stopped lying because our harness checks the tool history and actually sees what happened.

[15:16](https://www.youtube.com/watch?v=C_GG5g38vLU&t=916s) This is what a harness is supposed to do. Great. This is already, like, half the battle won because step one to solving a problem is admitting you have one, okay?

[15:25](https://www.youtube.com/watch?v=C_GG5g38vLU&t=925s) Test-driven development vibes. So now that we- we're failing correctly, we can succeed, and I'd like to show you that in the last diff, and then we'll finish the talk here.

[15:34](https://www.youtube.com/watch?v=C_GG5g38vLU&t=934s) So number four, um, we have a whole new function. It's called login handler. Uh, I'll add some syntax highlighting here so you don't go blind, uh, but here, createLoginHandler.

[15:44](https://www.youtube.com/watch?v=C_GG5g38vLU&t=944s) This is, this is all it does. It runs every agent loop just before we push to the traces, and it-- This is what it do. It checks the browser session's current URL, and if we're not on a login page, it just says, "Cool.

[15:54](https://www.youtube.com/watch?v=C_GG5g38vLU&t=954s) I didn't, I-- Return. I have nothing for you." This computationally is not costly at all, right? If you're not on the login page, but if you are on the login page, then it-- we fill in a temporary...

[16:04](https://www.youtube.com/watch?v=C_GG5g38vLU&t=964s) This can be an environment variable. It can be secure. You get the idea. But we fill in credentials and submit the button programmatically from the harness, not from the agent, deterministically and securely because this file has access to any secrets I want it to, right?

[16:19](https://www.youtube.com/watch?v=C_GG5g38vLU&t=979s) And so this fi-- How, how is this called? Well, this is called in the agent loop. So if we go back to our agent loop, and notice we were pushing traces, yeah, this is where we push the traces.

[16:28](https://www.youtube.com/watch?v=C_GG5g38vLU&t=988s) Just before, if we have a login handler, we call the login handler just before this in the agent loop. What does the login handler do? Well, if we're not on a login page, it does nothing.

[16:38](https://www.youtube.com/watch?v=C_GG5g38vLU&t=998s) If we are on a login page, then it quickly will inject credentials and submit the form and then take you back. It will also add, as we can see here, it pushes a message into the queue saying, "Hey, I'm the harness.

[16:48](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1008s) I logged in. You're good now." Is this clear? Yeah? So the, the harness is, is, is literally harnessing the agent to something stable, something deterministic. That's what it's for, okay?

[16:58](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1018s) Let's run this now and see what happens. So npm run agent. It's gonna open Hacker News, and when it gets to the login, now that harness step, it logged in, and it upvoted the first one, and it closed.

[17:11](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1031s) Amazing. So successfully upvoted A Little Snitch for Linux, uh, rank two, uh, succeeded after six iterations, and I can click this and go into Hacker News and actually see.

[17:20](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1040s) Indeed, look, it, it was upvoted, um, and it-- I can unvote now, which means it was upvoted, right? And so, um, the agent used the computer, logged in as me with my harness that I just made here on stage.

[17:30](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1050s) That's the purp-- Is this clear so far? Do you understand now the role of a harn-- Look at you nodding. This is m-music to my ears. Fantastic. Something to my eyes.

[17:38](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1058s) I don't know the... It's beauty to my eyes? Kinda weird. We don't have a expression for that. Let's land the plane. I'm done. I think my work here is done.

[17:47](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1067s) What does this look like in practice? Why, why do I care so much about harnesses? Because they run the world. Models are non-deterministic, and you wanna do more with less.

[17:54](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1074s) You wanna use a cheap model. Use, like, Qwen or something, or even something smaller. Use gpt-oss. It's free, and with a great harness, you can go very far.

[18:02](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1082s) That's why. At IBM, we create a open source project that we deploy in the enterprise that allows very large companies, huge companies, in their private, like, data-sensitive areas to perform RAG operations on all kinds of things, Teams calls and PDFs and invoices.

[18:18](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1098s) Um, we, we built-- It's called OpenRAG, and it's, it's RAG-- I don't know if RAG is cool or not anymore, but OpenRAG has a hell of a harness that provides enterprise-level security to, like, asking questions with internal, very, very siloed data, and, and that's kinda where the harness engineering comes in.

[18:33](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1113s) So let's summarize. We covered a lot of content. Was it a deep di-- I think it was a deep dive. It was a deep dive in, like, eighteen minutes or so.

[18:40](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1120s) Um, we went pretty far. Uh, I sh-- It's not-- It should not be lost on you that I did not touch the prompt once. I did not change a system prompt.

[18:48](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1128s) We just built a harness, and the outcome radically changed. And of course, we can add secrets, we can add tokens. Um, yeah, we did a lot. In the end, I hope you understand what a harness is, the value it can present, and how you can use it.

[19:01](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1141s) What's next? Um, look, I, I don't have a crystal ball like everyone else here, um, but it's not lost on me that 2025 was the year of agents, yes?

[19:12](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1152s) Uh, 2026 is the year of harnesses, I'm pretty sure. Everybody, l- how many times is this word used here? Um, I think, I would hope, I think it would be pretty cool if 2027 was the year of dynamic on-the-fly generated harnesses.

[19:26](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1166s) How cool would that... Like, you tell an agent, "Hey, do this for me. Buy me a flight ticket," whatever it may be, and then before doing the work, the agent creates a harness.

[19:34](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1174s) This is similar to plan mode, any of you using plan mode, but, but on steroids. The, the agent creates an actual harness, self-aware. It knows, oh, I can maybe hallucinate here.

[19:42](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1182s) I can maybe... Creates a harness, does the job, and returns back to you, guardrailed and everything. That is so cool. Dynamic on-the-fly harnesses. I would-- I think this is honestly the next logical step towards AGI, and I would love to see it.

[19:53](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1193s) I don't know if this is just me being, uh, you know, c-c-weird guy with ideas, but, um, I think that's kind of the direction. So with that, um, I'm almost out of time.

[20:01](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1201s) I would be really remiss if I didn't spend the last, like, thirty seconds saying thank you so much. The slides are on GitHub, uh, as, uh, am I, uh, and so I'd love to chat more.

[20:08](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1208s) Thank you. [audience applauding] [upbeat music]
