---
title: "Keep the Harness, Own Your Inference — Francisco Javier Arceo, Baseten"
description: Baseten 講者拆解自架推論時的工具分工、歷史還原、檔案引用、壓縮及分散式路由
created: 2026-12-17
updated: 2026-12-17
source: https://ai.engineer/talks/8qaJcrhTraA-keep-harness-own-your-inference
published: 2026-12-13
tags:
  - coding-agent
  - agent-framework
---

> [影片](https://www.youtube.com/watch?v=8qaJcrhTraA)，上架日以台灣時間計。AI Engineer 官方閱讀頁由 defuddle 轉存，導言與第 05 節從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-e1bd53c1d852b758fe2d&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

What does it take to run Codex or Claude Code against an open model on your own hardware? Francisco Javier Arceo follows a request through vLLM Agentic API, from the first tool call to a code patch, a compacted conversation and a two-pod Kubernetes deployment.

![](https://i.ytimg.com/vi/8qaJcrhTraA/hqdefault.jpg)

## Slide chapters

38 slide and demo groups · Timestamps are approximate.

![The workshop asks what happens between the harness and inference. Arrows connect a user request to Codex and then to working code. A QR code links to the workshop README.](https://assets.ai.engineer/sites/aiecode2025/sha256/030260e979079c30afaa4ea88f80b766b839bbd16152d5bf680e9eaabf0a4c9d.webp)

Keep the Harness, Own Your Inference 0:28 The diagram puts Codex between your request and working code. Francisco Javier Arceo asks what happens between Codex and OpenAI’s server and how open source can fit into that exchange.

![The words “Open source is freedom” appear over a darkened waving American flag, with “freedom” highlighted in blue.](https://assets.ai.engineer/sites/aiecode2025/sha256/612b0b25bbb14bbeb5735fd1c4d25690c9970a6b46db84c86b7f85a1dbfc63d1.webp)

Open Source Is Freedom 1:13 Arceo highlights “freedom” in blue over a waving American flag. For him, that freedom means developers can take a model’s weights, fine-tune or modify them, and choose how to serve the model.

![Highlighted arrows lead from Codex through the OpenAI API to the model. The initial input includes instructions, the task, available tools and limited context. Additional repository content comes from subsequent tool calls.](https://assets.ai.engineer/sites/aiecode2025/sha256/bd4265c731adeaf274805d62d0b0d88b88ad11e4a874c750159a870fcde69b60.webp)

How Codex Turns a Bug Report into a Patch Through the Agent Loop 2:49 In Arceo’s example, Codex starts fixing retry\_delay without sending the whole repository. It sends the task, instructions, tool definitions and initial context through the Responses API. The model requests tools, and Codex runs them locally to gather more context.

![Two highlighted arrows connect Codex to the repository. The example shows a search for retry_delay followed by a file read that returns file locations and source code.](https://assets.ai.engineer/sites/aiecode2025/sha256/d514de9afa7016b6a652893a21f7b7840f39c8cda3a3dbe357ad7e45d3757ca2.webp)

How Codex builds repository context through local tool calls 3:11 The model requests a tool call. Codex runs it in the workspace. Here, Codex searches for retry\_delay and reads the first 90 lines of retry\_client.py. The resulting file locations and source code become context for the model’s next turn.

![The diagram places retained conversation history beneath the OpenAI API and prompt caching beneath the model. History allows the task to continue, while caching reuses matching prompt computation and the model generates a new output.](https://assets.ai.engineer/sites/aiecode2025/sha256/2cc3e928d24f2685e8837e66d7f6a2fe3817460f79ff667557fab8802a9d54e0.webp)

Conversation history and prompt caching in the Codex agent loop 3:32 The Responses API can retain conversation history so Codex can send just the new turn. Separately, the inference engine can reuse computation for matching parts of the prompt. The model still generates a fresh response.

![Arrows connect the harness to inference through a central layer responsible for state, tools, execution and recovery. Four columns explain how open code supports tracing work, enforcing limits, experimenting with changes and studying future agent behavior.](https://assets.ai.engineer/sites/aiecode2025/sha256/8c58cf3ec72d41676f313126a2d0ab3a53c07596a1e05c775bc1570d00152596.webp)

Why open the agent server layer between harness and inference? 5:49 The server between the harness and inference handles state, tools, execution, and recovery. An open API lets you call it. Open code lets you trace a failed tool call, restrict file access, and test a fix.

![The left pane shows a You.com search returning 10 web sources. The right pane shows Claude Code first unable to answer a question from memory, then providing an answer after the user requests a web search. The Claude Code recording is selected beside a Codex recording tab.](https://assets.ai.engineer/sites/aiecode2025/sha256/dfbb054997f13133b94f51a372e6498f9ffe9f601dd5ae2adb59b3efb85e3e27.webp)

Server-side web search with Claude Code and Agentic API 6:09 Asked about GPT-5.6 from memory, the open-weight model in Claude Code comes up empty. When the user requests a web search, Agentic API runs it on the server. The trace shows You.com returning 10 web sources alongside the model’s new answer.

![Claude Code and Codex recording tabs appear above an embedded demonstration. The selected Claude Code recording pairs a server search trace on the left with the client conversation on the right.](https://assets.ai.engineer/sites/aiecode2025/sha256/6e9179fda96af8924bb2c4f0f8644af1256db757e8878d582c8feff763059cae.webp)

Server-side web search with Claude Code and Codex 7:02 In the Claude Code recording, Nemotron can’t explain GPT-5.6 from memory. When the user asks for a web search, the server queries You.com. The trace on the left shows 10 web sources, and Nemotron’s answer appears on the right.

![The right pane shows Claude Code initially unable to answer a question about GPT-5.6 from memory, followed by a request to search the web. The left pane reports HTTP 200 and 10 web sources from You.com, while the right begins an answer.](https://assets.ai.engineer/sites/aiecode2025/sha256/0481eeea698c61c895ff1215a05ae44be9a5a868021b1a0077974912803c1ac3.webp)

Claude Code compares a memory-only answer with Agentic API web search 7:11 Arceo chose a model trained before GPT-5.6 came out. Nemotron can’t explain it from memory. When Arceo asks for a web search, the Agentic API server on the left gets 10 web sources from You.com. Claude Code starts showing the answer on the right.

![After the memory-only response, the user requests a web search in the right pane. The left search-execution pane shows the GPT-5.6 query with no returned sources yet, at 13 seconds of the 56-second recording.](https://assets.ai.engineer/sites/aiecode2025/sha256/be532a4897e023c396f5cd017bfa7bc93829ab96d6d322d7a78dc2ba79ec7943.webp)

Claude Code initiates a You.com search through the Agentic API 7:47 Arceo chose a model trained before GPT-5.6 came out. In Claude Code on the right, Nemotron says it can’t answer from memory. When Arceo asks it to search the web, the Agentic API server on the left logs the You.com query for GPT-5.6.

![The server pane reports 10 web sources. At 38 seconds of the 56-second recording, the Claude Code pane displays a longer response about GPT-5.6 followed by a list of cited sources.](https://assets.ai.engineer/sites/aiecode2025/sha256/bd47c083d0640c0c674dc998bd024b426966a28d137f706e4234dbc1398fdf01.webp)

Claude Code displays a cited answer after Agentic API retrieval 8:47 The model couldn’t explain GPT-5.6 from memory. On the left, the Agentic API server gets 10 web sources from You.com and parses the HTML. On the right, Claude Code’s answer cites the same OpenAI and Wikipedia pages shown in the search results.

![The presentation returns to the two recording tabs above a paused, 56-second embedded video. Claude Code remains selected beside the Codex option, with the server trace and client conversation visible below.](https://assets.ai.engineer/sites/aiecode2025/sha256/05fcb4b40bf0b87de26f469157c0fae763b89f76fd1306d2676630d390963a4b.webp)

Claude Code and Codex recording options for server-side search 9:00 The model can’t explain GPT-5.6 from memory. When the user asks it to search, Claude Code runs locally while the server retrieves 10 web sources from You.com. Arceo recorded the same example in Codex.

![A conceptual diagram routes prompts through Codex to the highlighted Responses API, which connects to model inference and conversation state. Additional paths show conversation compaction, file processing, vector search, containers and tool execution. The Overview tab is selected.](https://assets.ai.engineer/sites/aiecode2025/sha256/c6f8dbc759ff9fedba6f90754538a286929b12b5595cc9de43dcc80a3882ded7.webp)

Codex sends a request to the Responses API, which coordinates model inference and tool execution. The Conversations API preserves state across turns so users can branch and chain conversations.

![The agentic server diagram highlights the path from the Responses API through Conversations and Compaction to Inference. The accompanying text explains how a smaller context preserves constraints, decisions and unfinished work.](https://assets.ai.engineer/sites/aiecode2025/sha256/88604fabc6150e2fb239a1670cac29463e88c6fd6038ec014e239f8b758cf3ab.webp)

Arceo’s diagram shows how the Responses API uses model inference to summarize a long conversation on the server. Check the model’s next action to see whether the summary preserved constraints, prior decisions and unfinished work.

![Highlighted arrows connect Files to File processing, Vector stores, Search and Tool execution. The diagram shows how indexed files supply evidence to the Responses API tool loop.](https://assets.ai.engineer/sites/aiecode2025/sha256/5ba2f79564e92aa0536bb0c730b9e50cd7aa125dc5622d538e0d6f47d6e6a463.webp)

The server splits uploaded files into chunks and indexes them in a vector store. The Responses API’s built-in file\_search tool combines keyword matches and vector similarity to bring relevant passages back to the model.

![The architecture diagram highlights a route from the Skills API through the Containers API to Tool execution. The side panel explains how an agent accesses bundled instructions, scripts and assets in its execution environment.](https://assets.ai.engineer/sites/aiecode2025/sha256/971085062bcb954ca3c1c5339772ef40c7d1b58faac35a8b37f4bed4e4315801.webp)

How the Skills API supplies procedures to containers 14:49 Arceo’s map traces a skill from the Skills API through the Containers API to tool execution. Uploading a Markdown file to a managed container, for example, puts the instructions where the agent can read them as it runs tools.

![Three columns show tools running inside API requests, history and compaction preparing the next inference round, and files progressing through parsing, chunking, embedding and indexing. Two rows below compare OpenAI and Anthropic capabilities.](https://assets.ai.engineer/sites/aiecode2025/sha256/419dfdc78e195270e65e32820501c98b31748acc0e0dbcb7effa9847e4beeb21.webp)

How APIs handle tool execution, context management and knowledge indexing 15:34 More of the work between model calls is moving from the client to the server. An API can run searches inside a request, compact conversation history for the next call, and index files for later retrieval.

![Hydrate is highlighted as the first of six steps spanning two inference rounds. An example pairs a saved response ID and new input with the reconstructed conversation, current instructions and tool definitions.](https://assets.ai.engineer/sites/aiecode2025/sha256/3515831478ee5bf7ce58f5733d173802dc697b78387c0ae0431ad7f5bc631796.webp)

How a saved response ID reconstructs context for a tool call 17:50 In Arceo’s walkthrough, Codex sends a saved response ID with a request to fix retry\_delay. The server uses that ID to rebuild the model’s input, so the model still sees “No new dependencies. Do not edit tests.”

![The Connect tab shows Python configuring an OpenAI client with a local Agentic API endpoint and loading the credential and model from environment variables. Subsequent tabs cover saving and continuing the task.](https://assets.ai.engineer/sites/aiecode2025/sha256/fc35413668d77d052bc20919d936e6687171d1c6947da482ae6acb393f5ca6ae.webp)

Connecting the OpenAI Python client to the Agentic API for response ID reuse 19:17 Arceo points the OpenAI Python client at a local Agentic API server. To continue the fictional Jira task, he explains how to send the first response’s ID with the new input, avoiding a repeat of the full prompt history.

![Side-by-side requests express the same task using OpenAI-compatible Responses and Anthropic-compatible Messages. Both feed into vLLM Agentic API for protocol adaptation, conversation state and tool orchestration above a configurable inference endpoint.](https://assets.ai.engineer/sites/aiecode2025/sha256/c9423d5f0090cee86ceee78e1f0b1608c4ddd956d2953890ef040502ca4eb090.webp)

OpenAI Responses puts “Fix the failing test.” in input. Anthropic Messages puts it in a user message. vLLM Agentic API adapts both formats, restores conversation state and coordinates tool calls. Feature support differs by API.

![Python sends one streaming Responses request asking why elastic net groups predictors. The file search tool targets a vector store, limits retrieval to five results and requests the search results in the response.](https://assets.ai.engineer/sites/aiecode2025/sha256/2abb9f611219c6a2517d57d6e7d2c66907e53db55d3edd017a3584c99c65ef20.webp)

Arceo’s Python client sends one streaming Responses request asking why elastic net groups predictors. Agentic API retrieves up to five matches from the specified vector store and feeds them to the model for the next inference round.

![The completed file search output lists three queries about elastic net and related optimization methods. The displayed result is glmnet.pdf with a retrieval score of approximately 0.939.](https://assets.ai.engineer/sites/aiecode2025/sha256/0d742fdbd0a4a9abd4557c206fa27e1717288f82471a70dfd1a1b62f8f1daa66.webp)

Inspecting elastic net file search queries and the retrieved PDF score 24:11 One server-side file search ran three queries about elastic net and returned glmnet.pdf with a retrieval score of about 0.939. Arceo says the full result included the passage he asked for.

![Three panels connect the Codex client’s code edits and test runs to server requests and tool outputs, then to vLLM token generation and streamed tool arguments. The recorded task goes from three failing tests to three passing tests with the tests unchanged.](https://assets.ai.engineer/sites/aiecode2025/sha256/fd63b2586639e55e5cb70f8c15ccc222ab1337c41e8e708cc1eb1c233dcbdb00.webp)

Tracing an elastic net bug fix across Codex, the Agentic API server and vLLM 25:19 In the recorded demo, Codex fixes elastic\_net\_penalty and the same three tests go from failing to passing. Three synchronized views show vLLM streaming tool-call arguments, Codex executing the tool and the Agentic API server receiving the output for the next inference round.

![Three synchronized panes show an empty Codex prompt on the left, the Agentic API server waiting for a request in the middle and vLLM waiting for inference on the right.](https://assets.ai.engineer/sites/aiecode2025/sha256/48bd65bc183d34a5e70e34c8fb4c5d0fd77b88e4538bbeb4e5c2b3ec97eb8c7e.webp)

Codex, Agentic API and vLLM before the first request 25:56 Arceo’s replay syncs the Codex terminal with HTTP traffic so you can follow a prompt from client to model. At 00:02, the prompt is empty, the Agentic API server is waiting for its first request, and vLLM hasn’t started inference.

![Codex asks for failing tests to be reproduced and the implementation repaired without changing tests or using the network. The server shows three input items and vLLM enters inference round 1 of 7.](https://assets.ai.engineer/sites/aiecode2025/sha256/122d22d3133e7b0e0a75b0ad767d19ea7dd55a8366da68bcf7840ff3bd19f36b.webp)

Codex submits the elastic-net repair task to Agentic API 26:48 Codex sends the Agentic API three input items, including a request to fix the elastic-net penalty without changing the tests. Codex controls the terminal while vLLM begins the first of seven inference rounds on a DGX Spark.

![In round 3 of 7, the Codex terminal shows test failures, Agentic API receives the penalty implementation as tool output, and vLLM streams arguments for comparing the current and swapped L1 and L2 weights.](https://assets.ai.engineer/sites/aiecode2025/sha256/d79a8aa5cc52d219bfcc0458c55dcdb4986f4c298ded3b9b5e341a024dc69ec7.webp)

Codex returns failing-test evidence as vLLM generates a diagnostic command 27:13 In round 3 of 7, the lasso and mixed-penalty tests have failed. Codex sends the implementation back to the Agentic API, and vLLM streams a Python command to compare the current formula with one that swaps the L1 and L2 weights.

![The Codex diff moves alpha from the L2 term to the L1 term and applies one minus alpha to L2. All three tests pass, the example penalty is 0.6475, and Agentic API reports round 7 of 7 complete.](https://assets.ai.engineer/sites/aiecode2025/sha256/9d140a7fba15b360423b5ff90b4ef7eed84898d2427cd9cd9f06ab12a09deb51.webp)

Correcting the elastic-net L1 and L2 weights passes all three tests 27:50 Codex fixes one line in penalty.py so alpha weights L1 and (1 − alpha) weights L2. All three unchanged tests pass, and the example returns a penalty of 0.6475. The synchronized API capture shows inference round 7 of 7 complete.

![The revealed answer recommends preserving the task, constraints, decisions and unfinished work, retrieving source documents and current policy again, and compressing duplicate logs and intermediate narration.](https://assets.ai.engineer/sites/aiecode2025/sha256/172972d2cdfdd8ba17931b20b8a93882a5f87dae7016086b874f32a5a8733031.webp)

Agent context compaction: what to preserve, retrieve and compress 28:52 Arceo asks what an agent needs for its next round. His rule of thumb is to keep the task, constraints, decisions and unfinished work, fetch source documents and current policy again, and condense duplicate logs and intermediate narration.

![The stored-ID compaction run retained the ticket reference and restrictions on dependencies and test edits. The full-history check retained a 12-second retry cap, immediate retry at zero, the standard-library restriction and the pending retry-delay implementation.](https://assets.ai.engineer/sites/aiecode2025/sha256/173f7aaabf13c8b448662f23b97975d8fda295c5a0b12b9f609067bcbbb39baa.webp)

Agentic API compaction and full-history checks retain task constraints 29:32 After stored-ID compaction, the agent repeated DEMO-742 and both restrictions on dependencies and test edits. A separate full-history check retained the 12-second retry cap, immediate retry at zero and the next step of implementing retry\_delay. Neither continuation edited files or ran tests.

![A client harness connects through a Kubernetes Service to two Agentic API gateway pods sharing PostgreSQL history and tools. An llm-d router connects the gateways to separate vLLM prefill and decode GPU pools.](https://assets.ai.engineer/sites/aiecode2025/sha256/22d679ace85d093b10c2e68eaeff0d40c4d284461e92697f90d30c181e9bdcee.webp)

Scaling Agentic API and vLLM independently on Kubernetes 30:04 A Kubernetes Service routes requests from the existing harness to two Agentic API pods that share PostgreSQL history and tools. An llm-d router sends inference to separate vLLM GPU pools, so the agent loop and model serving can scale independently.

![Agentic API sends context through llm-d to a decode routing sidecar. A prefill worker computes the prompt’s KV cache and transfers it to a decode worker, which streams generated output back to Agentic API.](https://assets.ai.engineer/sites/aiecode2025/sha256/a61624e8f389c49893ca2cefdc601b9e0bba645d507bfb8f3f44a27edcbc29be.webp)

Disaggregated vLLM prefill and decode routing with llm-d 32:04 llm-d selects a decode worker and, when the uncached prompt warrants it, a prefill worker. Prefill computes the KV cache and sends it to decode, which streams tokens back to Agentic API. The GPU roles can scale separately, but transferring the cache adds cost.

![A local harness exchanges requests with Agentic API, which manages a grid of cloud agents. One highlighted agent expands into a container workspace with files, dependencies and mounted skills for producing patches and test evidence.](https://assets.ai.engineer/sites/aiecode2025/sha256/ff6e940ff194bcf8994ca2937dde7f5a93006e8be92a240fc3c7be1cbb167c15.webp)

Proposed Agentic API architecture for equipping 10,000 cloud agents 33:19 Arceo proposes steering 10,000 cloud agents from a local harness. Agentic API would restore context, launch agents and track budgets. Each agent would get a container with repository files, dependencies and mounted skills to produce patches and test evidence.

![Agentic API branches a retained task into three parallel approaches covering a minimal patch, a refactor and edge cases. Each branch runs shell actions and tests, then sends evidence to a shared coordination step.](https://assets.ai.engineer/sites/aiecode2025/sha256/45433b6f5d99d2f49dfa3fa5a297fcd5739b6dda853ff838f5ff46f821782f9f.webp)

Agentic API swarm lifecycle for parallel patches and test coordination 34:21 In Arceo’s proposed workflow, three agents start from the same task and try a minimal patch, a refactor and an edge-case fix in separate containers. They bring patches, exit codes and test reports back together to decide what to try next.

![One orange prefix forks into eight blue continuations. The comparison shows N shared-prefix prefill operations without cache reuse versus one with full cache hits. New tokens and tool calls still require computation.](https://assets.ai.engineer/sites/aiecode2025/sha256/046a6e716d9cb62f2bc2e2d56cfd55b7dd6ac23b48fb88483d74b7f3be71bd55.webp)

Shared-prefix KV cache reuse across parallel agent branches 34:52 Eight branches share one starting context. With full KV cache hits, the model processes the identical prefix once instead of once per branch. New tokens and tool calls still cost compute, so the comparison covers prefill alone and gives no measured speedup.

![The closing slide invites contributors to bring integrations, failing workflows or experiments. GitHub and vLLM Slack links appear on the left, with a QR code for slides and demos on the right.](https://assets.ai.engineer/sites/aiecode2025/sha256/9d93d49ae137edc1eb9d7acb39c02c117d32fa703955958ea0735a1312f76ede.webp)

Contributing to the Open Agentic API Server 36:09 Arceo closes by inviting contributors to bring an integration, a failing workflow or an experiment to the open agentic server. He points to GitHub and the SIG Agentic API community in vLLM Slack. The QR code leads to the slides and demos.

![A Codex terminal shows a request to draw a French robot in the input field. The status line identifies the NVIDIA Qwen model and the Agentic API workspace.](https://assets.ai.engineer/sites/aiecode2025/sha256/3ddeea0581344c234a0aad75ce53d15a9d3ee1cafd77e06c52ad1835173f923b.webp)

Prompting NVIDIA Qwen Through Codex to Draw a French Robot 36:54 Arceo types “draw me like one of ur french bots” into Codex. The status line identifies NVIDIA’s Qwen model. He’s showing the client side of a temporary session running in YOLO mode, with inference on his DGX Spark.

![Below the image generation instructions, terminal checks report that the API key is unset and the OpenAI Python module is missing. Codex remains in progress.](https://assets.ai.engineer/sites/aiecode2025/sha256/748dac06517086231f2fa236cb079dafe7bdc4bd176d612d865ffb110d93182b.webp)

Codex Checks Image Generation Dependencies and Finds Missing Requirements 37:33 Codex finds the image-generation scripts, then checks whether it can run them. The shell reports that OPENAI\_API\_KEY is unset and Python can’t import openai. The Qwen session keeps working on the robot request.

![The terminal displays an ASCII robot wearing a beret and a moustache, labeled Le Grand Bot. Below the drawing, Codex explains the missing image generation requirements and offers a Pillow rendering as an alternative.](https://assets.ai.engineer/sites/aiecode2025/sha256/6ee3b8dd018c2ec9c2f78be2c88bcc9e5f634f7bdbf5fe79cb88b86fdae321d3.webp)

Codex Returns an ASCII Robot When Image Generation Is Unavailable 38:49 Codex draws LE GRAND BOT in ASCII, complete with a beret and moustache. With the built-in image tool unavailable and the CLI missing dependencies, it offers to draw a PNG with Pillow or help set up the CLI.

At a glance

### Ideas worth remembering

- A single coding-agent request can contain several inference rounds. Trace tool calls by executor to find out whether the gateway already ran a search or the harness still needs to run a command and return its output.
- A previous response ID reduces what the client sends over the network. The server still has to reconstruct the model input, and the amount of computation it can skip depends on cache reuse.
- A file-search result is easier to verify when it returns the requested passage and the source file ID. That distinction matters when two closely related documents, such as the `glmnet` and elastic-net papers, appear in the same answer.
- Keeping a failing test unchanged preserves an independent expectation while an agent edits the implementation. A diff can show that the agent corrected swapped terms, but establishing that the fix worked still requires the test result.
- Test compaction by resuming the task and checking that its constraints, unfinished work, sources and tool results survived. Keeping full execution history separately lets an engineer audit details that the next model call can safely omit.
- Prefill and decode can run in separate inference pods. Independently, keeping state restoration and tool orchestration on CPUs reserves GPU capacity for model execution. A server tool result can trigger another pass through both inference stages before the client receives an answer.
- Agents that branch from the same checkpoint may be able to reuse the computation for a common prompt prefix. The potential saving depends on how much input stays identical across branches and whether the serving layer can reuse the cache.

01 [0:12 ↗](https://www.youtube.com/watch?v=8qaJcrhTraA&t=12s)

### Who actually fixes the bug?

![Arrows connect the harness to inference through a central layer responsible for state, tools, execution and recovery. Four columns explain how open code supports tracing work, enforcing limits, experimenting with changes and studying future agent behavior.](https://ai.engineer/api/talk-essay-media/8c58cf3ec72d41676f313126a2d0ab3a53c07596a1e05c775bc1570d00152596)

The server between the harness and inference handles state, tools, execution, and recovery. An open API lets you call it. Open code lets you trace a failed tool call, restrict file access, and test a fix.

“Fix this bug, clanker.” In [Francisco Javier Arceo’s](https://franciscojavierarceo.dev/) opening example, Codex accepts the assignment and comes back with a diff. Somewhere between those two events, something had to open a file, inspect the implementation and edit the right lines. Which part of that work would you have to reproduce if you wanted to serve the model yourself? [2:12](https://www.youtube.com/watch?v=8qaJcrhTraA&t=132s)

Arceo, a Forward Deployed Engineer at Baseten at the time of the recording, likes the coding harnesses from the frontier labs. He also wants the freedom to choose, modify, fine-tune and serve the weights behind them. The complication is that the harness has come to expect quite a bit of behavior from the other end of the connection.

In the Codex example, the client establishes a session over a WebSocket and sends requests to the Responses API. A model generation can produce a tool call. What happens next depends on who owns that tool.

- **Client tools.** The server returns a request to do something in the working environment, such as open a source file or edit lines 20 through 55. Codex executes the operation and sends the result back for another round.
- **Server tools.** The server can execute a tool itself, feed the output back to the model and continue generating. Several inference rounds can happen before the harness gets an answer or a request that needs its attention.

The Responses server also remembers earlier turns. That lets the client send just the new material each time, saving it from transmitting an ever-growing transcript. Continuity between requests can help the inference system identify reusable prompt prefixes and key-value cache entries. Those are separate benefits. A small request on the wire can still turn into a large input for the model.

That hidden work is why Arceo wants an open implementation of the server. To investigate a bad patch, you may need to trace which tools ran, what they returned and which results reached the next model call. To enforce restrictions on execution, you need to know where the command will run. These are problems he took on as a maintainer of [vLLM Agentic API](https://github.com/vllm-project/agentic-api).

02 [6:11 ↗](https://www.youtube.com/watch?v=8qaJcrhTraA&t=371s)

### Give an open model a question it can’t answer from training

![The right pane shows Claude Code initially unable to answer a question about GPT-5.6 from memory, followed by a request to search the web. The left pane reports HTTP 200 and 10 web sources from You.com, while the right begins an answer.](https://ai.engineer/api/talk-essay-media/0481eeea698c61c895ff1215a05ae44be9a5a868021b1a0077974912803c1ac3)

Arceo chose a model trained before GPT-5.6 came out. Nemotron can’t explain it from memory. When Arceo asks for a web search, the Agentic API server on the left gets 10 web sources from You.com. Claude Code starts showing the answer on the right.

The first demonstration uses Claude Code, an open model served by vLLM on a DGX Spark with 128 GB of unified memory, and You.com for web search. Arceo deliberately picked a question about a GPT release that came after the open model’s training. He wanted a reason to make the server do some work. [7:10](https://www.youtube.com/watch?v=8qaJcrhTraA&t=430s)

On the first attempt, the model says it lacks the information and speculates about what the model family might be. Arceo then asks it to search the web. With the Agentic API server on the left and Claude Code on the right, the useful question is where the new information enters the conversation.

The server issues the search, fetches the full HTML and parses it. Claude Code eventually gets an answer with citations. The weights stayed the same. The second round had material from the web that the first round lacked.

How do you connect the harness to that stack? The [project quickstart](https://vllm-project.github.io/agentic-api/docs/latest/guides/quickstart) starts with a running, tool-capable model and a tool-call parser configured for it. The [project’s launcher example](https://vllm-project.github.io/agentic-api/) uses a vLLM instance on port 5050 and supplies the served model ID when starting Claude Code.

bash

```bash
agentic run claude \
  --upstream http://127.0.0.1:5050 \
  --model Qwen/Qwen3-30B-A3B-FP8
```

Use the model ID your server exposes. The corresponding Codex launcher is `agentic run codex`. Web search also needs a configured search provider. The **Qwen3-30B-A3B-FP8** model here belongs to the setup example, separate from the recorded search.

There are now two runtimes to account for. The harness has its own tools and working environment. The gateway has its own tools and can drive the model through multiple rounds. Even the harness can move off the laptop and run as a service. Once there’s a fleet of those services, Arceo says, “I hear Kubernetes whispering in the background.” [9:29](https://www.youtube.com/watch?v=8qaJcrhTraA&t=569s)

03 [9:59 ↗](https://www.youtube.com/watch?v=8qaJcrhTraA&t=599s)

### How a response API becomes a runtime

![A conceptual diagram routes prompts through Codex to the highlighted Responses API, which connects to model inference and conversation state. Additional paths show conversation compaction, file processing, vector search, containers and tool execution. The Overview tab is selected.](https://ai.engineer/api/talk-essay-media/c6f8dbc759ff9fedba6f90754538a286929b12b5595cc9de43dcc80a3882ded7)

Codex sends a request to the Responses API, which coordinates model inference and tool execution. The Conversations API preserves state across turns so users can branch and chain conversations.

Start with the ID returned by a response. A subsequent request can refer to it, leaving the server to reconstruct the earlier conversation. The Conversations API adds the ability to chain turns or branch from a common history. That gives the server a record of which earlier work belongs in a particular continuation. [10:29](https://www.youtube.com/watch?v=8qaJcrhTraA&t=629s)

Eventually the accumulated history can fill the model’s context window. The client can submit context for explicit **compaction**, or the server can trigger it automatically. In Arceo’s description, a separate generation summarizes the work so far and the server updates the state under a new identifier. The next turn can continue from that shorter version.

The Responses ecosystem also gives the server several ways to bring information and execution into a turn. Each takes a different piece of work out of the client.

- **Files and vector stores.** Upload a document and the service can split it into passages, embed them and build an index. File search can combine keyword matches with vector similarity, rerank the candidates and cite the source files in the answer.
- **Shell tools.** A service with a suitable execution environment can run a command or Python code and supply the result to the model. The harness can still have its own shell for work in the local checkout.
- **Skills and containers.** A managed container can hold a Markdown skill file, other uploaded files and the runtime needed to carry out the instructions. That gives a cloud agent somewhere to execute work that would otherwise depend on the user’s machine.

Once the API can retrieve documents and run tools, a recurring decision is what to put in front of the model next. Arceo sees scope for reinforcement learning to improve compaction decisions that earlier harnesses handled with hard-coded rules. He also offers a way to implement one form of memory. At the start of a session, search earlier conversations for relevant material and bring it forward. That’s a design you can reproduce with these primitives, though the details of how individual labs implement memory remain open. [15:29](https://www.youtube.com/watch?v=8qaJcrhTraA&t=929s)

04 [16:30 ↗](https://www.youtube.com/watch?v=8qaJcrhTraA&t=990s)

### Trace a retry-policy fix across two requests

A response object has an ID and an output. That output might contain an assistant message or a function call with arguments. A compaction produces its own identifier. The distinction becomes easier to follow with a Jira ticket that asks for a retry-delay fix and instructs the agent to read the policy first. [17:59](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1079s)

The server assembles the input for generation. Along with the ticket, the model gets two constraints. It must add no dependencies and leave the tests alone. The first output asks the client to use `cat` to read the policy file. At this point the model has requested the contents of the file. It still needs the client to supply them.

What crosses the connection on the way back? The client runs the command and returns an exit status of zero along with the policy text about retrying. That output becomes evidence for the next inference round. The difference between the command and its result is also a useful debugging distinction. A well-formed tool call alone tells you nothing about whether the file was successfully read.

How much of the original ticket does the client have to send again? The Python example boils down to keeping the first response’s ID and supplying it with the new input. Here `tool_result` represents the completed client call, including its output.

python

```python
first = client.responses.create(
    model=model,
    input=task,
    tools=tools,
)

next_turn = client.responses.create(
    model=model,
    previous_response_id=first.id,
    input=[tool_result],
    tools=tools,
)
```

The second request can be short because the server looks up the ticket, constraints and preceding tool call. The model still needs that context to interpret the result. [19:30](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1170s)

Agentic API accepts both the OpenAI Responses and Anthropic Messages formats. On the Responses path, resolving `previous_response_id` and rebuilding the earlier input is what Arceo calls **rehydration**. The [repository documentation](https://github.com/vllm-project/agentic-api) lists stateful Messages continuation as planned. A Claude Code client can use the gateway’s Messages tool loop without relying on the Responses continuation mechanism.

SQLite is enough for local persistence. PostgreSQL gives a distributed deployment a place to share state, and Arceo invites contributions on how to shard it. The choice of inference backend is separate. He describes deployments with vLLM, SGLang and NVIDIA Dynamo, plus an integration with the Kubernetes-native llm-d project. Whichever engine serves the weights, a useful memory system still needs somewhere to store conversations, a way to search them and a policy for compressing what goes into the next request.

05 [22:14 ↗](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1334s)

### Look up the policy and check the source

How would a model know which retry rule your organization gives priority? The policy lives outside the weights. In the previous trace, the client could simply read a known file. If the answer might be buried in a collection of documents, the server’s file-search tool gives the agent another way to find it. [22:14](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1334s)

Arceo configures a client with the service’s base URL and a placeholder API key, creates a vector store backed by Milvus and uploads a file. In his setup, creating the store creates an indexed table in Milvus. Large uploads can be transferred in chunks. Separately, the server prepares the document for retrieval by splitting the content into passages and embedding them.

The application can now request `file_search` and set how many results to insert into the model’s context. That’s enough to get retrieval-augmented generation working with the defaults. The service also exposes choices such as hybrid search, approximate nearest-neighbor search and reranking. Those become useful tuning options once you have queries and source documents from your own workload to evaluate against.

For a concrete check, Arceo asks for a particular passage about the elastic net, a regularization method. The search returns the requested snippet along with citation annotations and file IDs. He initially reads the citations as pointing into one file, then catches himself. There are two documents, one on `glmnet` and one on the elastic net. The file IDs let a reader check which source supplied the passage. [24:14](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1454s)

How well did those defaults hold up beyond one successful lookup? Arceo compares his team’s retrieval results with OpenAI’s across several datasets, which he identifies tentatively as NFCorpus, SciFact and ArguAna. He describes the results as broadly comparable. The useful comparison is between the two systems on each dataset. His account gives no scoring metric or query counts from which to infer an overall performance gap. [25:03](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1503s)

06 [25:03 ↗](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1503s)

### Find the swapped terms in penalty.py

The elastic net comes back as a coding problem. This time the target is `penalty.py`, and the demonstration exposes three parts of the system at once. Codex has the working copy, Agentic API coordinates the turns and persists state, and vLLM generates tokens. [25:33](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1533s)

That separation has a networking cost. Arceo describes work with the vLLM core community to align its Rust frontend with the Responses API so the request could go through a single gateway hop. The recorded setup makes the separate components visible.

The assignment is to run the unit test, reproduce the issue, inspect the file, fix the implementation without changing the test and report the observed results. A **Qwen** model runs on the DGX Spark. Arceo plays a recording for this part and, recalling somebody else’s demo trouble, jokes, “I am fault tolerant.” [26:52](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1612s)

As one inference round gives way to the next, vLLM emits tokens, the serving software parses the function calls and Agentic API carries the results forward. The place to check the diagnosis is the diff. Which parts of the elastic-net penalty changed? Arceo identifies an interchange of the L1 and L2 terms, and the patch switches them back. [27:36](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1656s)

Keeping the test fixed matters here. It preserves an independent expectation for the calculation while the agent changes the implementation. The result Arceo walks through is the patch. He doesn’t give the before-and-after test output, so the diff is the part of the fix we can assess directly.

07 [28:07 ↗](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1687s)

### What has to survive compaction?

A coding session accumulates commands, file contents, test output and successive attempts at a patch. Sending only the newest turn saves network traffic, but the model’s working context still fills up. Performance may deteriorate as the context approaches saturation. Agentic API supports automatic compaction, and the choice of what to keep is an open, domain-dependent problem. [28:07](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1687s)

Consider the retry ticket again. A useful summary should preserve the task, the prohibition on new dependencies and test edits, the work still outstanding, the policy the agent retrieved and the calls it already executed. Repetitive logs can shrink substantially. Losing the instruction to leave the tests alone would change the assignment even if the summary got the bug description right.

Can the next request still identify the job? In the compaction example, the server builds the next input from the compacted run and the original task message survives. Arceo can still find the Jira ticket. That’s a more useful check than asking whether the summary got shorter. [29:07](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1747s)

The server also retains the full execution history. That gives the next model call and a later investigation different views of the same run. The model can work from a compact summary while an engineer can still trace what happened, including calls and intermediate results that no longer merit space in the prompt.

08 [30:07 ↗](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1807s)

### Split prefill and decode across two Kubernetes pods

Arceo tried the next deployment on the same DGX Spark. He started two Kubernetes pods for inference, one for **prefill**, which processes the input prompt, and one for **decode**, which generates the next tokens. This is disaggregated serving on a scale small enough to follow a single request. [30:07](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1807s)

The client sends its new turn. Agentic API restores the conversation history, then llm-d’s endpoint picker and proxy route the assembled input to a prefill pod, where the engine can use its key-value cache. Decode proceeds from that processed input. If the model requests a server tool, its result has to enter the input for another round of prefill and decode before the client can get a final answer.

A separate deployment decision concerns which jobs need GPUs. Restoring history and coordinating tools require only a CPU in Arceo’s setup. Keeping those jobs apart from model execution lets the deployment reserve GPU capacity for inference. The tool itself can still cause work on the GPUs when its result becomes part of the next prompt.

There’s an implementation distinction for anyone reproducing this arrangement. The project’s [llm-d integration design](https://github.com/vllm-project/agentic-api/blob/main/docs/design/agentic-llm-d.md) exposes separate `hydrate` and `persist` operations around inference that llm-d routes itself. Once the request carries its history, the router can prefer an engine with a useful cache without requiring that engine to serve the next turn. Built-in tools that execute on the gateway require the full Agentic API gateway. The return path from decode explains why that distinction matters for a search request.

### How one request can pass through inference twice

**Coding harness** Client — Sends the new turn and receives the answer.

**Agentic API** CPU — Restores the conversation and assembles the model input.

**llm-d router** Routing — The endpoint picker and proxy select where to send the input.

**vLLM prefill pod** Inference — Processes the prompt and can reuse cached keys and values.

**vLLM decode pod** Inference — Generates tokens for a response or a tool call.

**Gateway tool execution** CPU — Runs the requested server tool and adds its output to the next input.

Follow the two paths out of decode. A completed answer can go back to the harness. A server tool call gives the gateway more input to route through prefill and decode, without waiting for another user turn.

Read the diagram as text
- **Coding harness.** Client — Sends the new turn and receives the answer.
- **Agentic API.** CPU — Restores the conversation and assembles the model input.
- **llm-d router.** Routing — The endpoint picker and proxy select where to send the input.
- **vLLM prefill pod.** Inference — Processes the prompt and can reuse cached keys and values.
- **vLLM decode pod.** Inference — Generates tokens for a response or a tool call.
- **Gateway tool execution.** CPU — Runs the requested server tool and adds its output to the next input.
- Coding harness → Agentic API: New turn and prior response ID.
- Agentic API → llm-d router: Restored history plus new input.
- llm-d router → vLLM prefill pod: Routes prompt to selected pod.
- vLLM prefill pod → vLLM decode pod: Processed prompt for generation.
- vLLM decode pod → Gateway tool execution: If generation requests a server tool.
- Gateway tool execution → llm-d router: Updated input for another prefill.
- vLLM decode pod → Coding harness: Completed answer via the gateway.

09 [32:26 ↗](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1946s)

### What could a fleet of agents share?

The two-pod deployment divides the work of serving a model. Arceo’s next proposal divides the work of solving a problem. Imagine multiple agents exploring different approaches, periodically comparing results and setting off again with what they’ve learned. He sees the subagents that Codex can already start for smaller assignments as a starting point for this kind of cloud orchestration. [32:26](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1946s)

In his proposed design, each branch gets an isolated task. A container supplies the dependencies for its tools, and skills can travel with the work. The agents need points at which they synchronize and exchange findings. That leaves room for each branch to explore independently between those meetings.

The inference opportunity is in the part of the prompt the branches have in common. If every agent starts cold, each one processes the same background material before it gets to its own task. Branching from a shared checkpoint could let the serving layer reuse the cached prefix and spend more of its compute on the diverging work. The savings depend on how much of that prefix the fleet can actually reuse. Arceo offers this as a design hypothesis for larger swarms, beyond what the two-pod demonstration tested. [34:25](https://www.youtube.com/watch?v=8qaJcrhTraA&t=2065s)

For people interested in working on those pieces, Arceo points to the [slides and demos](https://franciscojavierarceo.dev/presentations/keep-the-harness-own-your-inference/) and the `#sig-agentic-api` group in the [vLLM Slack](https://slack.vllm.ai/). Then he switches to a live Codex session.

10 [36:55 ↗](https://www.youtube.com/watch?v=8qaJcrhTraA&t=2215s)

### A live Codex session reaches a DGX Spark in New Jersey

“Draw me like one of your French bots.” Arceo gives the request to a temporary Codex session connected through Agentic API to the DGX Spark back at his home in New Jersey. This time the audience gets the client view alone. [36:55](https://www.youtube.com/watch?v=8qaJcrhTraA&t=2215s)

The remote Qwen model gets to work, and the terminal starts reporting trouble. An OpenAI key is unset and a module can’t be found. The session keeps going. Arceo has configured SQLite to hold the conversation state, the same local option he described earlier. He could have used PostgreSQL and a cloud deployment instead.

So what does the drawing request actually produce? An ASCII bot, complete with a mustache. The session managed a text sketch after running into the missing prerequisites. It’s a charmingly modest result for a demo that had floated the possibility of an image-generation tool. [38:34](https://www.youtube.com/watch?v=8qaJcrhTraA&t=2314s)

The wait was real, too. Arceo found his 128 GB machine slower than the hosted OpenAI service he was used to. He had also started a model on his laptop, but chose the remote Spark to save the audience some time. The familiar Codex interface survived the change of backend. The speed, available tools and fallback behavior were now his to account for.

### Resources

#### From the talk

- Arceo’s companion presentation brings together the recorded tool calls, PDF retrieval, stateful Responses and Kubernetes examples.
- Inspect the Rust implementation of conversation persistence, tool ownership and multi-turn execution, including which calls the gateway returns to the client.
- Set up an isolated desktop profile and verify shell execution and a follow-up turn. The guide explains why its tested configuration uses shell-based editing and disables native apply\_patch.

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=8qaJcrhTraA&t=12s) Cool, cool, cool. Thank you, everybody, for coming. My name is Francisco Arceo. Uh, I am an open-source enthusiast, a FDE at Baseten and clanker of harnesses. Um, and today I'm gonna talk about keeping the harness and owning your inference. And, you know, there's a lot of talk, uh, and a lot of activity with coding harnesses. Um, I love them. I use them from, from the frontier labs and, um, I think it's really important for

[0:42](https://www.youtube.com/watch?v=8qaJcrhTraA&t=42s) open source to also be really, really functional with these harnesses and with these tools. And so today I'm gonna talk about a little bit what happens between, you know, your, your client harness Codex or Claude Code and, you know, Anthropic or OpenAI's server, uh, and demystify a little bit of the, the, the mystery that happens between them. Um, so first of all, open source is freedom. I love America. I love open source. I love the ability to not have to trust

[1:12](https://www.youtube.com/watch?v=8qaJcrhTraA&t=72s) anybody or anything for how I do my job. And the ability to take weights, fine-tune them, modify them, serve them however you want, I think is an important aspect of the future of AI because, you know, it needs to be decentralized. And, you know, certainly my bias might be towards, uh, certain types of models, but I think everybody should be biased towards the models that they all care about, and they all need, and

[1:42](https://www.youtube.com/watch?v=8qaJcrhTraA&t=102s) they, they fit their purpose. And so it's really about, uh, empowering you and everybody to, to own their own inference and their own AI. And so, um, I wanna go on to start with like, uh, a kind of illustrative example, a thing that we probably all have done. You know, you go to Codex and you say, "Hey, I have a bug in my software and I wanna fix it." Right? I think everybody's probably done this at this point. Um, and so what happens, right? It's

[2:12](https://www.youtube.com/watch?v=8qaJcrhTraA&t=132s) usually like a three-step process. Let me point this. You know, "Fix this bug, clanker." And the Codex says, "Okay, I'm gonna go try it." And then it comes back with a patch, right? Some diff to say, "Hey, here's where the bug was," of whatever you said. But how does it do it? Um, you know, Codex is the client in this case, and OpenAI's API, the Responses API, is essentially the thing that you do when you connect to it, um, through a WebSocket request, uh, actually, and it

[2:42](https://www.youtube.com/watch?v=8qaJcrhTraA&t=162s) instantiates a session, and then it starts firing off, uh, POST requests to the Responses API. Uh, but what's behind that? Once you hit, you know, OpenAI's servers, they start using the weights, and the weights start doing things. What things are they doing? Tool calls. You've heard a lot about tool calls. Um, you know, thinking, uh, and then a bunch of other stuff, right? And then finally it concludes, sends that payload back to, uh, the client, and then the client, i.e. Codex, executes it. And what, what does it do? It says,

[3:12](https://www.youtube.com/watch?v=8qaJcrhTraA&t=192s) "Hey, read this tool." Um, you know, "Open this file, edit this, uh, line 20 through 55," or whatever. Um, and you can see on the right there's like the kinda example, uh, pieces of code it's executing, and then it continues this loop, and that's what people call the agent loop, right? Um, there's actually a server-side agent loop that happens, um, when it's actually using not just the tool call that it's gonna forward to the client, but

[3:41](https://www.youtube.com/watch?v=8qaJcrhTraA&t=221s) also tool calls that it does on the server. And we'll go a little bit about that in a, in a bit. Um, but on the server, there's a bunch of stuff that's happening. And with Responses API, OpenAI publicly talked about this. It's a stateful API. During your Codex session, part of the reason it's so fast is because one, they're using WebSockets to protocol. Two, they're actually only sending the turn. So at each, you know, uh, inference request, they're only sending the marginal payload, which is way better than just dumping

[4:11](https://www.youtube.com/watch?v=8qaJcrhTraA&t=251s) like a billion lines of, you know, Shakespeare and throwing it at, uh, over the network, right? Um, obviously, that's a lot better. And Anthropic recently, I believe last week, just announced message threads. Uh, and so now Anthropic has also adopted this pattern of only sending the marginal context at each turn during your, your clanking loop. And so that's what's happening. And then, uh, again, you know, you can use these things to not only improve network efficiency, you can also use them to help give you, uh, hints for key-value caching and prompt caching, right? We,

[4:41](https://www.youtube.com/watch?v=8qaJcrhTraA&t=281s) we kn- we know that that's pretty, pretty popular and standard now. Um, and I, I talked this, uh, about this a little bit, uh, before, but I wanna kinda to continue to emphasize, um, why is open machinery important? Um, that, that middle layer of the server is very opaque today. Um, and these server jar-- These servers are becoming increasingly agentic, uh, and so I think a lot of the frontier open source research needs to align itself with

[5:11](https://www.youtube.com/watch?v=8qaJcrhTraA&t=311s) agentic server research. Um, and I'll talk a little bit more about that and what that means. But we need to be able to actually trace the work. We need the observability to understand what's happening in these servers. We need the right guardrails and enforcement. NVIDIA's OpenShell projects and all of these sandbox projects that are emerging are really starting to, to hone in on this, and that's incredible. We need more research and open source, uh, community to collaborate to really make these things safe. Um, and then we n- we need to be able to i-i-investigate the failure

[5:41](https://www.youtube.com/watch?v=8qaJcrhTraA&t=341s) modes. Again, that comes with really good telemetry, uh, and really good visibility. Um, and then that's ultimately gonna get us to the future where we can continue to, to push the frontier, uh, in the open source and obviously in the private labs. So, um, here I have an example, um, of, you know, Agentic API, this vLLM project that I've been maintaining and leading, um- That's gonna essentially do server-side tool calling with an open-weight model. Um, I'm gonna back up in a second. Um, I

[6:11](https://www.youtube.com/watch?v=8qaJcrhTraA&t=371s) give an example here where this project supports both Claude Code and Codex using the Codex CLI. Um, you can actually wire this up to the Claude, uh, to the Codex desktop and, and will work. Um, but before I get that, I wanted to actually mention this QR code will give you instructions that you can use and point at your Clanker to actually set this up. Now, I will say, um, this example will require some local inference. So in, in this, uh, in this case, I use vLLM. Actually, Agentic

[6:40](https://www.youtube.com/watch?v=8qaJcrhTraA&t=400s) API is compatible with SGLang and Dynamo, uh, as well. And so, you know, you can use whatever open source inference you want. Eventually, we'll add support for Ollama. Um, you know, I, I really want people to feel like they can use whatever tools they want to the degree that's feasible within my capacity. Um, and then just wire it up to have access to your favorite, um, coding harness. So, uh, if you've had the chance to download that, please do. Um, you know what, what happens on the server and in this demo, and I'll hit

[7:10](https://www.youtube.com/watch?v=8qaJcrhTraA&t=430s) play. Let me expand this so we can see it. We'll do it with Claude Code, is we're gonna go through a web search. And this, I ran it on my vLLM, vLLM server on my Spark DGX with 128 gigabytes of unified memory, and I used You.com. Um, thanks for You.com for giving me, uh, free credits, and it's gonna do some web search. And this is a little bit, uh, old, but this was just before GPT-5.6 came out, and so I used a model that

[7:40](https://www.youtube.com/watch?v=8qaJcrhTraA&t=460s) was trained before GPT-5.6 to come out, and so I force it to make a web search tool call. When I prompt it in this example, you'll notice it doesn't have that information. Actually, right here, what you can see is-- Let me see. What is GPT-5.6? I do not have information because it's not in the memorized memory of the weights, right? It didn't learn that because GPT-5.6 did not come out. Now it speculates that, hey, maybe there is a, a

[8:09](https://www.youtube.com/watch?v=8qaJcrhTraA&t=489s) GPT-5.6 family or something. Um, but I think eventually I prompt it to, um, search m- uh, the web. And what we see in the Agentic API server here, um, because Claude Code is, Claude Code is on the right, and then the Agentic API server is here on the left. It goes and does a search and it, and there's a bunch of other junk. This kinda summarized the nice pieces of it, but it gets the full, full HTML and parses it and whatnot, and then, um, you know, eventually fires it back to

[8:39](https://www.youtube.com/watch?v=8qaJcrhTraA&t=519s) the harness. Um, and then it does the thing right here in this section and says, "Oh, yes, here's what GPT-5.6 is, and here's the citations for whatever," yada, yada, yada. Um, and we can kind of, uh, minimize that.

[8:59](https://www.youtube.com/watch?v=8qaJcrhTraA&t=539s) And, and again, the same-- Uh, actually going back, um, the same example is there for Codex. I just chose Claude Code for the first one because people like it. Um, and so the, the agent loop spans two runtimes here, the harness runtime, what's happening locally on the client, and then the server, which is the, the, the Agentic loop that's happening, right? And what's happening in the, in the, um, Agentic server is a lot, and I'll tell you a little bit more about it in a second. Um, but, you know, this doesn't have to stay locally. And in fact, managed agents are

[9:29](https://www.youtube.com/watch?v=8qaJcrhTraA&t=569s) now servers, right? So you can now have, you know, OpenAI managed agents, Anthropic managed agents. So what does that mean? They're taking the harness and deploying it as a server. You could have a fleet of these agents, and we'll talk more about that in a little bit. Um, starts to sound like a complete distributed system. And, you know, I hear Kubernetes whispering in the background. Um, and so this whole system gets pretty complicated, and this is kind of one version of it. This is taken from a publication that, uh, uh, um, I had in, in, in June in the Conference

[9:59](https://www.youtube.com/watch?v=8qaJcrhTraA&t=599s) on AI and Agentic Systems, um, where we talked a little bit about, um, the server-side agentic behavior that's emerging and particularly the Responses API. And obviously, OpenAI has made a lot of innovations since then and some, done some really extraordinary work. But what's implicit in the Responses API and why it's stateful is because, you know, they offer the prompt key cache value that you can use. Um, there's the client Codex harness and, you know, if we start to see it,

[10:29](https://www.youtube.com/watch?v=8qaJcrhTraA&t=629s) um, once you hit Responses API, it's not just inference, right? We think that it's just this, but it turns out there's some more stuff in it, right? There's actually the Conversations API, which is allow, allows you to, to, to branch and chain conversations. So you can actually, you know, um, iterate quite a bit. You'll actually see this behavior within the ChatGPT desktop app, um, on that, like, sidebar of conversations. So that's the Conversations API in action. Uh, it's really great. It's coupled with the Responses

[10:59](https://www.youtube.com/watch?v=8qaJcrhTraA&t=659s) API. Um, the Responses API, when you do, um, a turn, again, you just pass the ID, and it handles the state management. And I'll show an exact request about what that looks like in a second. Um, and now beyond the Conversations API, there's actually server-side compaction. So this is, uh, a sub-API under the Responses API protocol where you can pass the entire context, or it does auto compaction where OpenAI will auto compact for you.

[11:29](https://www.youtube.com/watch?v=8qaJcrhTraA&t=689s) And it was said earlier today, um, uh, by one of my colleagues actually, Philip, uh, during his talk, but, you know, compaction is RL'd, right? For a lot of, of, uh, frontier, you know, closed models. Um, so compaction's actually really great. I found it to work amazingly well on Codex, and so I, uh, you know, have probably way too long of, uh, coding sessions. Um, but it works. And we support this API, and, and, and we have implementations for it. And, you know, w- w-

[11:58](https://www.youtube.com/watch?v=8qaJcrhTraA&t=718s) it's, it's an area where people can research, explore, publish evidence And we support it, right? And we would definitely welcome, uh, that contribution if people are interested. So that's, that's the compaction API. It essentially increments the response ID, does a full one-off prompt summary of what happened in the past, and then updates it, right? That, that's kind of intuitive. Um, but, but then again, there's also more to the Responses API. There's a Files API that's used. If you use the, um, OpenAI

[12:29](https://www.youtube.com/watch?v=8qaJcrhTraA&t=749s) chat UI, when you upload a file, it actually is using its Files API under the hood, and as you're iterating and talking to, to ChatGPT, you might notice that it has memory. You might notice that it can search through a bunch of your files and cite tape, uh, cite them or annotate them,  and it uses this, and it uses its Vector Stores API to do that and index it, uh, embed and use, um, uh, not just vector similarity search, but actually hybrid search with keyword and vector similarity.

[12:59](https://www.youtube.com/watch?v=8qaJcrhTraA&t=779s) And they have a bunch of reranker parameters that you can have. We've implemented these things. We benchmark them. Um, and, and what's emerged, uh, ver-- and, and so this, uh, the, the reason the Files API is important is if you actually look at the Responses API design, it has a file search tool that you can use that gives you, like, the easiest RAG, uh, API you could ever get. Um, and because all the search is no longer happening on the client, you don't have to, like, partition, chunk, embed

[13:29](https://www.youtube.com/watch?v=8qaJcrhTraA&t=809s) all your data. You can just throw it off at OpenAI, and they do it for you. It's fantastic. I, I really recommend it. I like our version. I might be biased 'cause I built it. Um, but it's pretty good, and we benchmark it, and I think I have some, some, uh, examples on, uh, as well. And there's also more than just the search tool. There's also the shell tool. So you'll notice in ChatGPT, um, sometimes it'll actually execute Python functions, and it does it in a secure way, of course, but it's using its shell tool, and it's a tool available in the Responses API. So if you've ever

[13:59](https://www.youtube.com/watch?v=8qaJcrhTraA&t=839s) used the Responses API natively, you can actually see this and then execute it, right? And so again, just more patterns that the Responses API is doing a lot more on the server. Now, the Skills API recently emerged where you can essentially pass its skills. Um, that's coupled with the Containers API, and that allows, you know, tool execution again. So you can upload a skill to a container, you can add a, a, a, a runtime to that container, and then execute stuff, whatever kind of things that you feel,

[14:29](https://www.youtube.com/watch?v=8qaJcrhTraA&t=869s) and these are managed containers. Um, and that's really important because that starts to move us towards cloud agents. I don't know if you've opened up Codex recently, but if you open up Codex, you'll notice they have a sh-- a, a cloud environment that you can choose from, not just, um, your personal laptop anymore. Because now they can execute all of this stuff on a server somewhere, deployed as a container and like, and, and for the layperson, they just don't have to care. They're just like, "Well, it's a computer, whatever, it's happening, and it's doing the thing,

[14:59](https://www.youtube.com/watch?v=8qaJcrhTraA&t=899s) and it's giving me all this, this great results." And, and I, one, I love that. Two, we need to be able to understand how to kind of reproduce that because what's emergent is that you can start to scale these things out in a really powerful way.  And so, um, Containers, again, you can also upload files to them, and that's basically what you do. You take a Markdown file, like a skill, and then upload it as a file to the container and then execute it. And again, uh, Responses API has a bunch of tools. Um, the image generation is

[15:29](https://www.youtube.com/watch?v=8qaJcrhTraA&t=929s) another tool. I'm gonna give it a de- a live demo, uh, so long as the network is with me, uh, in a bit. And so the API is becoming the runtime, right? We can execute web search, file search, uh, a bunch of tools inside the API. Um, you know, the, the, um, the job becan- then be- becomes managing context, and the clankers can do this now, right? It used to be that Codex and Claude Code would do compaction and state management client side. But increasingly, that's moving to the server

[16:00](https://www.youtube.com/watch?v=8qaJcrhTraA&t=960s) because the models can RL on them, and they can do better than we can with our hard-coded approach, right? Um, but that was the early start. Um, and so this starts to build a really great knowledge base for us and, and then this knowledge base starts to contort into memory. So ChatGPT recently announced memory, um, that you can enable, and in, in, uh, in effect, it's basically, uh, a file search over your previous conversations that's run at the startup. And, and so you can kind

[16:30](https://www.youtube.com/watch?v=8qaJcrhTraA&t=990s) of like test and iterate, and you'll, you'll find that that's actually quite true, and we support the- these kind of primitives. And it's, uh, it's pretty exciting because, you know, uh, shedding a light on all of that intelligence is important, again, because it might seem like magic, but it's not. It's just computers and, and a little bit of code. Maybe not a little bit. Um, so what does a response look like? Uh, this is an example here. Um, you see the response ID demo right there, and you see an object which has its response, and there's the output. You see the

[16:59](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1019s) message, assistant, standard stuff that we'd see in content and arguments, right? Um, that's fine. And this is what a tool call looks like, right? We see the function call output call this thing. That's a retry policy. Um,  and then when we look at compaction, it's basically gonna say, "Let me take that old history and compact it," and it creates a new compact ID. That's CMP01 right there. Um, so it looks pretty much the same, but again, it's just the server's handling all these implementation

[17:29](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1049s) details, and that's important because, again, we can RL on them. And, in fact, Hugging Face recently announced, um, LoRA modifiers to open-weight models for specific harnesses. And it's intuitive, right? Because you can RL these things. If you can RL these things, then you can fine-tune them and have a LoRA modifier that you can put on top of whatever popular model. And I invite you to run it on vLLM Agentic API. So, um,  this is, uh, you know, and, you know, a kind of very concrete example where,

[17:59](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1079s) uh, we're gonna look through the inference, uh, generation of the Responses API and- Let's see. I think I m-missed a slide where the-- I set up the demo. So in the-- There's a demo here that I'm gonna go through where we're at a code base and there's a bug and, and there's some Jira ticket, and we're gonna say, "Hey, go fix this Jira ticket," and we're gonna find the function call and fix it. And let's see. Um, what it does, incoming request, selected fields, fixed retry delay, read policy.text first, right? That's the input.

[18:29](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1109s) Um, and this is what the context assembly looks like, uh, which is no new dependencies, do not edit tests. And this is essentially the, the, um, pass through. And then the LLM generates the, uh, the, uh, output. The tool call then says, "Hey, run the shell command cat policy." And so this is a tool call example where we're asking the client to execute, uh, a batch command, right? Cat, um, some file. Um,

[19:00](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1140s) so it does that. Actually runs the command, returns the output, right? It says, "Okay, uh, exit zero, retry after," you know, okay. And then it passes that back onto the next round, right? So there's a loop on the client, and then-- or there's interactions on the client, and then they fire off to the server. Um, and the example with OpenAI here is, okay, well, we actually can just instead of sending the full prompt history, again, send just the marginal. And so we see, hey, let me just initialize

[19:30](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1170s) the OpenAI client. This is Python, um, and some model. Um, let me create it. There's the first, and then we give, uh, an ID, right? And we print it, and it's just a response.id. That's the example, fake one. Uh, and then right here, we pass in the next ID, right? So again, this is just in code, what it looks like, everything I said before, nothing fancy. But this ends up compounding in a really powerful way, especially for long context sessions. Because I,

[20:00](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1200s) again, as I mentioned, I don't know about you, but I have some coding sessions or Codex sessions that are, like, probably a billion tokens at this point, um, and I keep going with it. Um, and so it's important to understand that there are benefits to, uh, compaction, key-value cache, and sending just the marginal turn. Um, and so, you know, again, state is an input to, to inference here. Uh, the persistence is important for all of the reasons I mentioned before. And let's go to the next slide.

[20:30](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1230s) And then again, these are the two API contracts. There's, uh, OpenAI, uh, Responses and Anthropic Messages, and vLLM Agentic API is there in between to help you normalize and handle that, uh, and do that state rehydration. We support SQLite, so you can run it locally on your machine, and we support PostgreSQL so you can actually support and, and, and distribute it and on, and scale it however you want and shard it. And if you wanna contribute how you wanna do sharding, we'll definitely welcome that. We support multi-tenancy. Um, we

[21:00](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1260s) definitely welcome other database providers. Uh, I maintain other projects with lots of other database providers, and so happy to, to welcome folks there. And again, your inference endpoint, um, where... Oops, uh, that way. Uh, the... Yes. Um, where we support SGLang, vLLM and llm-d and Dynamo. So for those who aren't familiar, llm-d is, is a Kubernetes native project that's supportive of, uh, a whole bunch of things actually, and we'll go i-into that in a little bit. Um, but works really well with vLLM and SGLang, uh, for agentic workloads in particular. It's really great. Um, and so the, the thing that to keep in mind here is that memory, and there's a lot of talk about memory because it's not so obvious

[21:44](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1304s) how the labs do this. Um, I think it's, it's an open area, uh, of research. Um, memory-- and actually, uh, oh, Anthropic recently published a, a blog post on memory that's really good. I, I invite people to read it. Um, you know, m-memory is now becoming a core system, uh, not just a single feature. I mentioned how we can do it today within vLLM Agentic API. Um, and there is a lot to it. You need, like, good search. You need a mechanism to maintain and manage your

[22:14](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1334s) conversations. Uh, if you want to make them persistent, then you need a, you know, like a database to do the persistence and then the, uh, search me-- primitives to actually support that. And then the compaction protocol, you also need to be able to do that really, really well. Um, so can the model know our retry priority? So this is about our demo and, um, yeah, basically, there's like some policy outside the model, right? And if we're answering, we wanna

[22:44](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1364s) retrieve the policy and check the source. Um, and that's file search. And so I'm gonna walk through example of what the OpenAI file search tooling looks like. Um, and here you can see the base URL and, you know, some fake API key and this vector store creation. You know, let's go with Milvus. Um, Milvus is great. Um, you know, this creates a table in Milvus with an index. Um, we upload our file, um, and create and poll, and this, it's, uh, a primitive to actually just

[23:14](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1394s) upload it. And, you know, if it's a big file, it'll partition it and chunk it and send it in bytes, um, so that, that, that can work nicely. Um, and this is the part that's really cool. Um, here, this is RAG, right? You might say like, "Well, where's the chunking? Where's the embedding? Where's my, you know, hybrid search? You know, where do I set all this stuff?" You don't have to. You know, the server handles it. Voila, right? Uh, which is great, and, you know, big kudos to OpenAI for making such a brilliant API design. Um,

[23:44](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1424s) and you know, here you can figure how many results you want before it injects it into the context, but that's, that's basically it, you know. And you can-- And there are further parameters that you can configure for re-ranking, whether you want hybrid search, whether you want, you know, approximate nearest neighbor search and whatever. Um, but you really don't have to. And you can, you can actually, um- For your own set of data, you know, tune your performance and do an empirical analysis. Um, as I mentioned, we've actually, um, done an

[24:14](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1454s) empirical evaluation of the default settings that we have out of the box, and they're pretty good. They're actually, uh, you know, on par with OpenAI, which is pretty great. Uh, I'll thank Codex for doing that. Uh, and this is an example where I took a paper published by Robert Tibshirani and Trevor Hastie, the GOATs of machine learning from decades ago that nobody remembers, uh, about the elastic net, which is a regularization method from, again, decades ago that nobody remembers, um, and asked it to parse out some stuff, and here it returned the exact snippet that we asked for, uh, in that example before. And it, it reports the

[24:43](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1483s) annotations. That would-- That's what, um, OpenAI refers to as citations. And there's the file citation primitives there, and the file ID, right? It's the same one 'cause the same file. Um, oh, actually, there are two files there. I'm sorry. Uh, and, you know, there's glmnet and the elastic net. Um,  and,

[25:03](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1503s) and you'll see here, this is actually our, our benchmark results compared to OpenAI on a couple retrieval benchmark datasets. Uh, I believe that's the NFCorpus, the SciFact, and ArguAna. Um, so there's some pretty, pretty comparable performance,  which is pretty cool, uh, for those of yous who are information retrieval nerds like myself. Um, and so now going back to the demo I talked about before, where we have some Codex client, we wanna fix this elastic net penalty in some, um,

[25:33](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1533s) piece of software called penalty.py, um, th-that actually probably executes the elastic net penalty term. Uh, and we're gonna use Codex to do that, and then we're gonna hit the server and, you know, do the inference generation. And so let me start this big. Oops. There we go. All right. Um, so just to, to anchor everybody here, there's the Codex client, there is the Agentic API server, and there's vLLM inference engine. And, um, I, I'll talk more a little about later. We've been working with the vLLM core community to make sure that we can have la-- actually isolate this into one server. So there's a Rust frontend project where we're working together with to make sure that we actually can align on the Responses API primitives so that actually you can just go through one gateway hop and not add a networking hop, and that's kind of exciting.

[26:22](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1582s) Um, uh, but there's a bunch of boring details that I'll, I'll save you from. So again, here we'll start off with our, um, uh, our clanker asking it to do something, right? We're gonna ask Codex to do anything. Let's see. We're gonna say, "Please run this unit test and reproduce the issue, inspect the, the file, and fix implementation without changing the test to show the observed results." And this is running with my, on my DGX Spark with a, a Qwen3.[unclear]-Flash-Next.

[26:52](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1612s) Um, I'm not doing a live demo. I actually will show you a live demo, but, uh, someone else had some issues earlier, so I am fault tolerant. Um,  yeah. And so we'll see the server. Look, there we go. So we saw a whole bunch of token generation happen here. Um, and this is from vLLM's engine actually generating the tokens. You can see it here. And this is the agentic loop and state persistence that's happening. Um, you can see the code diff there. Um, and there's a whole lot happening, right? You saw the inference

[27:22](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1642s) round. That's the next round happening, right? Um, and this is the stuff you're familiar with. But, but again, there's, there's all this junk happening here in this server beyond just, um, you know, the tokens that are being spat out. Let's see. We'll finish this up, uh, 'cause it's not super long. And you see the tokens it's generating. Token parsing is also super hard, and function parsing is, is super hard, so kudos to, to the vLLM community that, that maintains that. It is super, super difficult. And there you see the elastic net penalty term that it's fixing, right? Um, there, and there's the exact diff it tells you. And what did it have? It did, what? An L1 term instead of the L2? So it flipped the L2 and L1 term. So for those of you that know what that is, I love you. Uh, please be my friend. Um,

[28:07](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1687s) but if you don't, that's okay too. And so, um, so that's the, the simple demo that we're all familiar with. That's what Agentic API does. Um, I wanted to, again, reemphasize compaction, that in a single session, there's a whole lot happening. And the server, um, with the Responses API will eventually auto compact for you, right? And so you see your context starts to saturate. You might see your, your performance start to degradate. Um, but OpenAI, uh, brilliantly handled this for you. In Agentic API, we do handle this for you as well, um, by doing auto compaction and,

[28:37](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1717s) um, adhering to that API standard. Uh, but again, that's an open research area. So we do it one way. There are a lot of other ways to do it, and I-- it is an active area of research. I invite folks to, to tinker with it and see what works for them. Uh, obviously, that'll be always domain dependent. Um, so what needs to, to survive the next round in an auto compaction event, right? That's a, that's an important question. Um, you need to be able to preserve the task, uh, constraints, unfinished work, right? Uh, retrieve source documents and

[29:07](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1747s) execution of calls. And then, uh, you wanna be able to compress like log information that's really superfluous to actually your goal. Uh, and so in, in this example, you know, we did the compaction, and then, you know, it worked. And, you know, I'll, I'll save you the details, but we build the next input. Um, there, here, we're actually compacting it, and then the end result is here, which is like, oh, look, it retained the message. Um, so, you know, it, it does the thing, um, I promise you with the example. Um, and so again, the task

[29:37](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1777s) survived compaction. We see that it stored the compacted run. It found this Jira ticket, um, and the full history is retained, right? So on the server, we've actually retained the full execution history, which is nice and convenient for auditability, for traceability, for, you know, if you have an enterprise, you can actually, uh, centralize all that knowledge and be able to understand where there are gaps and, and have bots actually work together, uh, which is an emerging pattern for some. Um, so, uh, from one

[30:07](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1807s) machine to a Kubernetes fleet. So I talked a lot about using this with my Spark DGX. Uh, vLLM has been working with the llm-d community for a very long time, um, since llm-d was, was started with, uh, Google and IBM and, and Red Hat. Um- My former employer. And, you know, what you'll see here is a fleet of, uh, of Kubernetes pods that can work with, um, uh, with vLLM and Agentic API. In this case, I actually spun up two, two pods on my

[30:36](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1836s) DGX, uh, one for the prefill, uh, uh, and one for the decode. Uh, sorry, I hit the wrong button for the second time. And so, you know, to walk you through exactly what happened on that server, I mentioned before that the Responses API is stateful. So the first thing we do is rehydrate state. We add the full history in the server once you've sent the marginal turn, and then we use that for actual inference. Um, we route it with

[31:06](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1866s) llm-d's endpoint picker and their proxy to, uh, the right pod where we do prefill to, you know, use the key-value cache. And then once we're done, we route it back to, to, um, decode step. Actually, in this example, we do a tool loop where we go back and take that, that prefill, uh, take the tool, feed it back into the prefill, and then do the decode. Um, and that, that's kind of what's outlined here. And that-- this, this whole thing is called a disaggregated deployment. So for those of you who aren't familiar, disaggregated serving

[31:36](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1896s) is breaking down the different layers of inference because some workloads are more CPU-centric versus others that are GPU-centric. In this case, the Agentic API server is only CPU necessary, right? All that's just state hydration, tool calling, that's CPU-bound. So you can actually do better with your agentic workloads than wasting GPU cycles on any of that stuff. So it's really important for, for like maximizing the utility of your fleet, um,

[32:06](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1926s) to separate that. And, and here again, this kind of really, really outlines it, um, where we're gonna essentially use the llm-d router to, uh, the prefill of vLLM back into the decode, uh, and then back into this, uh, this loop here, um, and then pass it back to the client. Uh,

[32:26](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1946s) and so, um, so the harness is solved. We know how to do the harnesses. Cool. What's next? Swarms. Uh, OpenAI recently published, um, the Navier–Stokes candidate solution or something, right? Uh, and allegedly threw like $10 million of compute at it. What does that mean? They spun up thousands of agents as server-side agents, right? They, they-- it wasn't like 10,000 people staring at their computer collaborating, right? It was a bunch of

[32:55](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1975s) agents collaborating, synchronizing and updating and trying to figure out exploring alternative paths. And certainly there's, there's a lot of benefits to that. Um, you know, divide and conquer is a known pattern in computer science. Divide and conquer is a known pattern in humanity and how we approach things, right? Uh, and so this-- that's where the frontier is going. They already told us. And so the, the, the important work is to then figure out how we can adapt the open source community to do that. And so if we think about it, um, me speculating is like, okay, we need

[33:25](https://www.youtube.com/watch?v=8qaJcrhTraA&t=2005s) a local harness and, and Peter Steinberger, open-- uh, maintainer of OpenClaw, creator of OpenClaw, talks about this if you follow him on Twitter. He's amazing. I'm a huge fan. Um, and, and he's talked about this, right? Where he spins up thousands of Cloudflare Workers to just run tons of stuff. Uh, and you know, who knows what it's doing, but it's doing something. Uh, and my gut instinct tells me that's probably, uh, what's happening with these cloud agents and these agent fleets. Uh, I think Sam Altman likes to call them agent

[33:55](https://www.youtube.com/watch?v=8qaJcrhTraA&t=2035s) teams. I think the, the world has adopted agent swarms because I guess that sounds worse, uh, whatever. Uh, and so going back to like the APIs that we know, well, these things are using the Containers API, right? To specify the requirements and dependencies they might need to execute whatever tools they want for whatever tasks they might need, and they're probably uploading some skills that they delivered along the way or discovered along the way. And then they're collaborating together, right? Well, how do they collaborate? Probably they need to sync, just

[34:25](https://www.youtube.com/watch?v=8qaJcrhTraA&t=2065s) like we humans do. We, we go out and do tasks, come back together, communicate, and then go back and, and, you know, explore our own paths, right? And so, uh, you know, that's probably what's happening with these agent swarms, and it's important for us to figure out how to do that. Um, and there are obvious benefits to that, right? Like the more we can reuse the cache prefix, the better, right? Like every time you're starting from a cold start of an agent-based pathway, you're wasting a lot of

[34:55](https://www.youtube.com/watch?v=8qaJcrhTraA&t=2095s) compute. If we have a thousand agent swarms that start from an obvious checkpoint that feels intuitive to that agent, we're probably actually being very cost-conscious with that setting and just being time efficient. So to me, it seems quite obvious that like this branching phenomenon is going to be a continue, uh, you know, going to con- going to continue to be a common pattern, um, if it's not already. And so, you know, I-I'll say that like own the inference and help build this swarm. I think it's super important. Um,

[35:26](https://www.youtube.com/watch?v=8qaJcrhTraA&t=2126s) uh, you know, you can kind of give each branch its own isolated task to do at a starting point. My guess is eventually these agents start to do a lot of this configuration themselves rather than us initiating the do. Um, if you'll look, uh, at Codex today, you'll notice it starts to spawn its own agents for subtasks already. There's, there's, um, threads that happen within Codex already, and that's more of just specific tasks that you're asking it to like, "Hey, um, grep

[35:55](https://www.youtube.com/watch?v=8qaJcrhTraA&t=2155s) this file, make this tool call and whatever." And that's, that's just a thread happening, but actually it's starting to, um, spin up subagents, right? We're all pretty familiar with subagents, but, um, orchestrating even larger, uh, agents on the cloud is I think where it moves to next. And so I want to say thank you everybody. I'm gonna give actual a code demo very trivially showing that, that it worked with the Agentic API connecting to my Spark DGX back in New Jersey. Uh, but, um, I did want to at least say thank you folks, uh, for that. That's my

[36:25](https://www.youtube.com/watch?v=8qaJcrhTraA&t=2185s) link, uh, QR code to the slides and demo again. Uh, you can follow me on the Twitter or x.com. Um, that's the, the GitHub link, um, where you can find the community, the vLLM Slack. Please find us there in the SIG Agentic API. Um, AI is too important to be opaque. I really, really believe that it's important for everybody to be able to own their own AI. Um, and this is, you know, an example of how to, how to do the thing. Um, so let's go into the clanky bits.

[36:55](https://www.youtube.com/watch?v=8qaJcrhTraA&t=2215s) Okay. Um, so I'm gonna show this contrived, uh, demo YOLOing with my temp Codex session. Let's see. Draw me like one of your French bots. Sorry, Siri. Um, and so we're gonna take a look at what's happening here. So here I'm actually exposing what Codex is doing on the client. I'm not showing you what's happening on the server. You can believe me that it's doing the state hydration and we do the WebSockets 'cause I've already walked you through that stuff. But I wanna show you that, hey, look, it's actually clanking away on my Spark DGX. And

[37:25](https://www.youtube.com/watch?v=8qaJcrhTraA&t=2245s) you can see, um, here, again, as I mentioned, this is the NVIDIA, uh, Qwen model. My-- I say it's not that, that good. Um, and it's, it's doing it, right? You know, so look, OpenAI key not set, aiming module not found. It's, it's clanking away, having some trouble. Uh, I asked to draw me a, a, a bot. It's gonna output a bot in a second here, uh, as an ASCII diagram. And basically it's working. And it'll store, it'll store state management, uh, in a SQLite database. I could have configured a

[37:55](https://www.youtube.com/watch?v=8qaJcrhTraA&t=2275s) Postgres. I could have deployed this on, you know, Amazon or whatever cloud provider, EKS, doesn't matter. Um, but it's doing the thing, and it'll work. And you can actually-- There's demo on our repo of you actually connecting this to Codex desktop, and we have that working as well. And so that works pretty exciting. And so, uh, I invite you all to contribute, to engage, to say it sucks. Let me know on, on Instagram or whatever. I guess I'm not on that one, but whatever. Uh, if you wanna connect with me,

[38:25](https://www.youtube.com/watch?v=8qaJcrhTraA&t=2305s) definitely welcome you. Uh, and thank you for coming to my demo. Huh, two hands, no paint. Let me sketch you an ASCII while I check the good path. Oh, yeah. It'll output that in a second. There you go. There's a mustache.

[38:45](https://www.youtube.com/watch?v=8qaJcrhTraA&t=2325s) Cool. Any questions? Happy to, happy to answer anything. And it's not as fast as OpenAI because I'm running on 128 gigs of RAM compared to the clusters that they have of, of GPU compute. So, um, I'm at a disadvantage there. I also did spin this up locally on my M5, and you can see it here, uh, my, my Qwen model here locally. Um, but, uh, that's gonna take a little bit of time. Um, so to save you, I, I connected to, to my Spark DGX at home. Cool. All right. Well, I'll be outside, uh, if folks have

[39:22](https://www.youtube.com/watch?v=8qaJcrhTraA&t=2362s) questions. Otherwise, thank you very much.
