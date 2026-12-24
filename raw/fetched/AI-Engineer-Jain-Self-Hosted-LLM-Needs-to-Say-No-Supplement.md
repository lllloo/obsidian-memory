---
title: "Your Self-Hosted LLM Needs to Say No — Harshul Jain & Parv Khatri（補漏段落）"
description: Harshul Jain & Parv Khatri 演講官方閱讀頁落地時漏抓的段落（Slide chapters），取自 2026-12-24 現行網頁
created: 2026-12-24
updated: 2026-12-24
source: https://ai.engineer/talks/ntVpbyDTYaQ-your-self-hosted-llm-needs-say-no
published: 2026-11-09
tags:
  - clippings
  - ai-agent
  - evaluation
---

> 本檔補 [[AI-Engineer-Jain-Self-Hosted-LLM-Needs-to-Say-No]] 落地時漏抓的官方閱讀頁內容（Slide chapters）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

## Slide chapters

41 slide and demo groups · Timestamps are approximate.

![Title slide for “Saying No.” by Harshul Jain and Parv Khatri. The subtitle introduces admission control when a coding agent overwhelms a self-hosted LLM.](https://assets.ai.engineer/sites/aiecode2025/sha256/7a833c8fd7930b20ab68d449a0cf20190ccfdcd6357b48547f259463ea555bd5.webp)

Saying No. 0:00 When a coding agent sends more requests than your self-hosted LLM can handle, admission control decides which requests get through.

![The orange Motivation card introduces the question of how much traffic infrastructure can admit. Three white cards follow for admission control, strategies and benchmarking.](https://assets.ai.engineer/sites/aiecode2025/sha256/dcca267ccbca07141816984a76f1aa9c01063d10158c35e3585a0ff2c16e0dcd.webp)

Four stops, one request’s journey 2:14 The orange card marks the starting question: why can the system admit only so much traffic? One request connects the next three stops: where the system decides whether to admit it, how it says no, and how to test whether the policy works.

![A user asks for help fixing a failing test. The model generates “The,” “test” and “expects” in sequence. The streamed answer explains that the test expects a sorted list.](https://assets.ai.engineer/sites/aiecode2025/sha256/8661523d99329e84eeb60f53176c35440c285382546d12d7cbdcf5950d63130f.webp)

Inference: a prompt goes in, an answer comes out 2:20 A user asks for help fixing a failing test. The model builds its reply one token at a time, using earlier tokens to choose the next, and streams back an explanation that the test expects a sorted list.

![A triangle connects quality, latency and throughput. The examples show interactive chat giving up throughput, asynchronous agents tolerating longer latency and high-volume real-time service trading away quality.](https://assets.ai.engineer/sites/aiecode2025/sha256/764bf5ae5de1ebba55bc2e8a94eab9b3c87295fee42829baccc801c38dcc3eb6.webp)

Infrastructure supports only so much throughput at your SLO 5:22 Interactive chat serves fewer users per GPU to preserve quality and latency. Async agents can wait longer, while high-volume real-time services can use smaller models. Each tradeoff still leaves a maximum load that meets the SLO.

![The OpenAI panel shows routers reaching a memory limit and names graceful load shedding as the follow-up. The Anthropic panel shows rising latency and server errors under insufficient compute and calls for earlier detection of capacity limits.](https://assets.ai.engineer/sites/aiecode2025/sha256/9926dabb263d3ce5a9014d13b2b212157f5bd59d092df07cc93ca18ee7194eed.webp)

Two public outages, two years apart 7:11 OpenAI cut incoming traffic after its routers hit memory limits. At Anthropic, Sonnet 4.5 slowed down before 5xx errors appeared. Both follow-ups point to deciding which requests to accept before they reach the engine.

![The pipeline highlights Admit between Client and Queue, followed by Route and Engine. Three panels show a request taking GPU memory immediately, waiting in a queue, or receiving a 429 response with a retry delay.](https://assets.ai.engineer/sites/aiecode2025/sha256/9b069dfc6fbc366244cd54673f6fb1bcb3a8750eb36118e287dfd49f3f54a64d.webp)

Both follow-ups point at the front door 8:48 Admission control sits between the client and the queue. Before a request takes GPU memory, it decides whether to start it now, queue it for later, or reject it. Here, a 429 tells the client to retry in 2 seconds.

![Three request timelines show a wait, a blue prefill block and a yellow decode segment that grows as tokens are generated. Brackets mark memory held from prefill through the last token. Request B has the longest decode and holds memory longest.](https://assets.ai.engineer/sites/aiecode2025/sha256/f9a6a14d840121491fa6d4123c6cc5671e24ef6d3dc0c6183ea82fe61b1a6581.webp)

A yes holds memory for the request’s whole life 10:12 Prefill builds the KV cache. Each output token grows it until the last token frees the memory. Request B’s longer answer holds memory longer than A’s or C’s. At admission, the engine can’t tell how long that will be.

Memory keeps growing after a request is admitted 11:33 As a request generates tokens, its KV cache grows. If GPU memory fills, the engine can drop the cache and rebuild it later, move it to CPU or disk, or cancel the request. Rejecting the request up front avoids wasting or delaying work.

![Three panels give reasons for self-hosting models. Privacy keeps code and prompts inside the network. Cost reflects owned or reserved GPUs. Control lets the team choose the model, version and serving setup.](https://assets.ai.engineer/sites/aiecode2025/sha256/bc6fd767cabd2d69d090b546822017d6e6a8145b6da3ced4215b2b522d34f2ab.webp)

More teams now host their own models 12:28 Teams self-host to keep code and prompts in-house, make costs predictable at volume and choose which model to run. They also take over a decision the API provider used to make: which requests their GPUs will serve.

![A person at a laptop sends one request at a time and pauses to read. Beside it, a coding agent sends dozens of calls for one task and retries on timeout. A slow call stalls the agent’s plan.](https://assets.ai.engineer/sites/aiecode2025/sha256/8a52a50f82577d453d771b57a67a9c7853f4e50adef41be9f6f26e4314c28aa4.webp)

Coding Agents changed what arrives 13:17 Serving stacks were tuned for people who pause to read between requests. A coding agent can make dozens of calls for one task, retry on timeout, and stall the whole plan while it waits for one slow call.

![For forty requests and eight slots, three panels show the tradeoffs. Queueing delays request starts, eviction discards a partial answer, and early refusal sends the caller a 429 response with a two-second retry delay.](https://assets.ai.engineer/sites/aiecode2025/sha256/afee6e21af0d82b09969a70f26d563cb9fb1fbaf69dc6abccdf2e932e7ded5bb.webp)

Forty requests, eight slots, three options 15:01 When forty requests compete for eight slots, queueing makes new arrivals wait. Evicting a running request discards its partial answer. Admission control can refuse a request early with a 429 and tell the caller to retry in two seconds.

![Four agenda cards run left to right. Fundamentals is checked, Admission control is highlighted in orange, and Strategies and Benchmarking follow.](https://assets.ai.engineer/sites/aiecode2025/sha256/70caa5eec7b35b0b9d9dcd7f2355bf021ec19c789558c9ec301a051241852d0f.webp)

Four stops, one request’s journey 15:30 A checkmark closes the section on capacity limits. The orange card marks the second stop, admission control. Where does the system decide whether to accept a request, and what information does it need?

![Section 02 asks where the decision to say no lives. It covers where the decision sits, what it returns to the client, and what it needs to see. A presenter tile appears on the right.](https://assets.ai.engineer/sites/aiecode2025/sha256/de313455328fe647f5b98eb3535ac7049a9d2af428dd90c4ef4e90bd2ea249ed.webp)

Admission control 15:41 Where in the serving stack should a system decide whether to accept a request? This section asks what information the system needs to make that call and what response the client receives.

![Five columns compare the agent, gateway, admission layer, router, and engine. The highlighted admission column uses request and engine state to decide whether to admit, defer, or reject a request.](https://assets.ai.engineer/sites/aiecode2025/sha256/fdbd6e86b379ea898a7cf11586b5f4925d5c4cbc7f819839ba94cb331f7c7659.webp)

Every layer decides something. None decides whether to admit 16:22 The gateway limits each key, the router picks a replica, and the engine checks capacity only after accepting work. A separate admission layer combines the request with engine state to decide whether to admit, defer or reject it.

![Arrows connect three panels. At ingress, a proxy or gateway can refuse a request. At the queue boundary, the engine scheduler picks the next batch. During decode, it can preempt work or reclaim KV cache.](https://assets.ai.engineer/sites/aiecode2025/sha256/d1ac10f3fac2c31bb650015bceb7af108fe31f8a50914c3ce6c2d2eb06a4fead.webp)

Three moments to decide, only one is in front of the engine 17:19 At ingress, a gateway can refuse a request before the engine accepts it. The scheduler sees more as it picks the next batch or reclaims KV cache during decode. Changing either decision means maintaining an engine fork.

The policy reads the request and the engine together 19:35 The gateway sees the request’s input length and any deadline. The engines see KV cache use and how long the oldest request has waited. The admission policy uses both views to admit, defer, or reject the request.

![Two columns list four request signals and four engine signals. Colored labels show which rules favor admission, deferral, or rejection. For example, a client over its share receives 429, while full replica pools trigger 529.](https://assets.ai.engineer/sites/aiecode2025/sha256/f57efa8310d816dccb130304d011524250277a03cf1e21fc492ea581be21ea1c.webp)

Eight metrics, each compared to a threshold 20:35 Admission control checks request details and live engine metrics. A client over its share gets a 429. The server returns 529 only when every replica pool is full. Queue age can reveal a burst of 40 calls in two seconds that a one-minute average misses.

![An HTTP 200 event stream appears beside three engine actions. The engine reserves KV cache for the prompt, adds the request to the decoding batch, and holds the memory until completion or disconnection.](https://assets.ai.engineer/sites/aiecode2025/sha256/fe85c4007dfd75aed3dc025b20de8c6496733c91d97c651f173ed4c7741a8bf4.webp)

Admit returns 200 and the stream starts 22:05 When the client receives HTTP 200 and tokens start streaming, the engine reserves KV cache for the whole prompt and adds the request to the decoding batch. That memory stays occupied until the request finishes or the client disconnects.

![Three cards explain how to time the stream from the first token, cancel by closing the connection, and use partial output to decide whether to retry or continue after a mid-stream failure.](https://assets.ai.engineer/sites/aiecode2025/sha256/353924d159656225269bbd8bb79221cc8e7c9c11be04c2fa31412e0454d922f9.webp)

Handling an admit: watch the stream, not the status 22:57 HTTP 200 only promises a start. Time the stream from the first token and close the connection to cancel. If the stream fails halfway through, no new status code arrives, so the client must decide whether to retry or continue with partial output.

![An HTTP 503 Service Unavailable response specifies a two-second retry delay. The policy panel explains that a running batch is expected to free enough KV cache soon and that queue age is rising during a burst.](https://assets.ai.engineer/sites/aiecode2025/sha256/4c3bf29c39f8c3e7f23b8ebf385d8bcd319287ee48a54cd78bd8ac2b9eaef736.webp)

Defer returns 503 with a Retry-After 23:59 During a burst, the engine estimates when a running batch will free enough KV cache for the request. Here the server returns 503 and tells the client to retry in two seconds. If capacity won’t return soon, the server rejects the request.

Handling a defer: wait the time, plus jitter 24:53 Without Retry-After, all ten agents retry together. When the server asks them to wait two seconds, each agent adds a small random delay to that wait. The server then receives the ten retries spread across time.

![The 429 card describes a client exceeding its share, with per-client load, concurrent calls, and quota as signals. The 529 card describes saturation across all replicas, with pool-level KV use and queue age as signals.](https://assets.ai.engineer/sites/aiecode2025/sha256/13b03008795774acc4cbf7f0e6bf73dca0353f342cb9765c7bf9fe3096109c72.webp)

Reject returns 429 or 529 25:38 A 429 tells the caller to reduce its own load because its tenant or session is using more than its share. A 529 means every replica is full, so the provider is rejecting requests from all callers.

![Section 03 asks how a system can say no and on what basis. A recap identifies the need for a layer that checks available capacity. A presenter tile appears on the right.](https://assets.ai.engineer/sites/aiecode2025/sha256/eef1990d8eb2e0bfce54fdc56bba2eba020cfe59cb2d4ec21ccb728a39704506.webp)

Strategies 27:30 The self-hosted LLM stack lacks a layer that checks capacity before accepting a request. Harshul Jain introduces admission control strategies for deciding when to turn a request away.

![Three cards compare a gateway rate limit that counts requests per key, a fixed proxy cap that counts requests in flight per replica, and a cost-aware policy that uses live engine state to defer or refuse work before it holds memory.](https://assets.ai.engineer/sites/aiecode2025/sha256/617abcfe2a6d09932a7e6183874617e519439208647fe9155ae3595c10c0010c.webp)

Counting requests does not measure load 28:18 A per-key rate limit protects fairness, and a fixed concurrency cap counts short and long calls equally. A cost-aware policy uses live engine state to estimate KV memory and token costs so it can defer or reject work before it takes up memory.

![Four cards show how to choose the unit to admit, the load signal to watch, the rule that makes the decision, and the action the client sees. Actions include admitting, deferring with Retry-After, and rejecting with 429.](https://assets.ai.engineer/sites/aiecode2025/sha256/751ade166c858e7f555f26ce72af72bd6310121b7ed895f608dd1d89e91ae54e.webp)

How to build a policy: four choices 29:52 First choose what to admit. A rule then uses a load signal to decide whether to admit the work, defer it with Retry-After, or reject it with 429. The unit constrains the signal: deadline slack only works for requests that carry a deadline.

![Orange squares mark admitted calls and gray squares mark deferred calls. In the per-request example, both sessions receive partial admission and neither finishes. With per-session admission, session A finishes and session B is deferred as a whole.](https://assets.ai.engineer/sites/aiecode2025/sha256/9330d4d3cc2452ee5529e702aad31d93674d5eb0de308fcdcab9aa6ae2ed97c9.webp)

Admit single requests or whole sessions? 31:33 In this example, two agent tasks need 20 calls each. Admitting about half of each task’s calls leaves both waiting for the rest. Admitting whole sessions lets A finish and gives B one answer for all 20 calls: try again later.

![Four cards compare a threshold, a dual gate, an optimizer and a formal bound. Each gives a research example, the cost per decision and the reported lift.](https://assets.ai.engineer/sites/aiecode2025/sha256/e7fa8c176d11709910039c57adf5b00313057fe2f69d2dca730d40d7406860ff.webp)

Four ways to make the decision 33:59 A threshold checks one signal, a dual gate requires two to agree, and a formal bound tests worst-case response time. All three examples make decisions in microseconds. QLM optimizes across queues with a linear program and takes about 5 seconds per decision.

![A matrix groups papers by objective, deadline or throughput, and admission unit, request or agent session. The highlighted deadline-per-session quadrant marks SAGA as a partial fit for the coding agent.](https://assets.ai.engineer/sites/aiecode2025/sha256/5f1b32d11333eb65fae20a0c232b2c3b580bd43d6fb5e435d0a086ad8379dac1.webp)

No paper fits a self-hosted coding agent 36:44 The coding agent needs admission decisions for an entire agent session against a deadline. SAGA is the only partial match in that quadrant. CONCUR, Continuum and ThunderAgent also work per session, but target throughput.

![Requests with deadlines lead to a formal bound. Without deadlines, a KV cache that stays below capacity leads to a queue threshold. If the cache fills, prefix reuse leads to a dual gate and no reuse leads to a KV threshold.](https://assets.ai.engineer/sites/aiecode2025/sha256/cc8df7c556c5963d669cda720dc229c633b4d0363c6512fcd6b62c773e9d7769.webp)

Decision tree: which rule fits your system 37:30 Requests with deadlines call for a formal bound. Otherwise, use a queue threshold if the KV cache never fills at peak load. If it fills, combine KV usage with cache hit rate when prefixes are reused, or use a KV threshold alone.

![Four cards call for measuring cluster capacity, defining the admission policy, replaying coding-agent traffic from 0.5× to 2× capacity and scoring goodput over all offered requests. The footer calls for running the same trace with and without the policy.](https://assets.ai.engineer/sites/aiecode2025/sha256/2a5f073fb7124815ef61084067e24bcb0953fc1816052113b8b24b807d20dcf9.webp)

A cluster and a policy: four things to run 39:13 Measure cluster capacity without admission control, then replay the same coding-agent trace with and without the policy at 0.5× to 2× capacity. Compare goodput across all offered requests and record the range of the signal the policy reads.

![Goodput divides the number of admitted requests meeting both latency targets by all requests offered. When 95% of traffic is refused, the chart shows 100% attainment among admitted requests and 5% goodput overall.](https://assets.ai.engineer/sites/aiecode2025/sha256/22fb16222a2c6fcf4a75c5e2fedb04205d55c9efa76b0a036989b38373ecc402.webp)

Score against everything offered, not only what you admitted 40:25 If a policy rejects 95% of traffic and every admitted request meets both latency targets, SLO attainment among admitted requests is 100%. Goodput is just 5% because the denominator includes every request that arrived.

![A two-column checklist covers capacity-relative load, calibrated deadlines, signal liveness, repeats and spread, parameter provenance, metric definition, and configuration. Signal liveness is highlighted and defined as the observed range of the quantity the policy reads.](https://assets.ai.engineer/sites/aiecode2025/sha256/e9a85345711494040299a215f8cd66b5fa114ec541f0e58478dc8b22900bfb16.webp)

Seven things every admission result should disclose 42:27 The speakers single out one omission across the papers they reviewed. None reported the range of values the policy actually saw. That range helps readers check whether the benchmark ever pushed the signal far enough to trigger the policy.

![A production library and a benchmark harness share a policy function that takes a request and the current state. It returns a decision to admit, defer, or reject. The harness runs against a real engine on GPUs and reports each policy’s cost.](https://assets.ai.engineer/sites/aiecode2025/sha256/756c4f83fd646d20297e0c9772a71b362c7b7a0303e9573fb228785b5ffc27bf.webp)

AdmitPerf: the policy you benchmark is the policy you deploy 43:58 AdmitPerf’s production library and benchmark harness call the same function to admit, defer or reject each request based on current state. The harness runs that code against a real engine on GPUs to compare what each policy costs.

![Five commands provision the engine, check that it serves requests, run each policy repeatedly, compare results, and shut down the deployment. Reusing the same engine holds the deployment constant across policy runs.](https://assets.ai.engineer/sites/aiecode2025/sha256/aa3c75e8f2be65a81f5cc1550caf3872172ed94918292c1b61cc788dacbfe9d5.webp)

Every policy faces the same deployment 45:07 AdmitPerf’s five commands start and check one vLLM deployment, run each policy repeatedly, compare results and shut it down. Keeping the engine running avoids minutes of model loading and holds the deployment constant across runs.

![A policy rejects requests when KV usage reaches 90%. Without a signal declaration, a missing reading defaults to zero and the policy admits every request. Declaring the signal makes the run stop at startup if the reading is unavailable.](https://assets.ai.engineer/sites/aiecode2025/sha256/f76ad3f3bfbeff36682ace420543a761fe3a2d2d0868fa11ff1da0275f8d91d4.webp)

A policy must declare the signals it reads 46:12 This policy rejects requests when KV cache usage reaches 90%. A missing reading defaults to zero, so the policy silently admits everything. Declaring kv\_used\_fraction as required makes AdmitPerf stop at startup if the signal is missing.

![A directory tree and table identify four outputs. The manifest describes the run settings, the summary gives metrics and their sources, the decision log pairs each admission decision with its observed state, and the outcome log records per-request timing and deadline verdicts.](https://assets.ai.engineer/sites/aiecode2025/sha256/a45de44e53d7a18ae8d047692d6ff0fadad9b7044f6ef64ae279ded666b7c717.webp)

Every decision is recorded with the state it saw 47:10 Each AdmitPerf run leaves four files. The manifest and summary document the setup and metric sources. Inspect decisions.jsonl to see what the policy saw when it acted, and outcomes.jsonl to check each request’s timing and deadline verdict.

![A three-row table compares admission policies. With at most two requests waiting, 63.1% were admitted and p95 time to first token fell from 2,285 ms to 951 ms. Goodput was 0.319 in both cases.](https://assets.ai.engineer/sites/aiecode2025/sha256/6208865264a2de6f0a4d0e68d263969e61c73b309ce7dd3ad5575a72d788b68e.webp)

Shedding 37% cut tail latency 2.4× at identical goodput 47:34 The no\_admission baseline accepted every request. Limiting the queue to two waiting requests reduced admissions to 63.1% and cut the 95th-percentile time to first token from 2,285 ms ±725 to 951 ms ±136. Goodput held at 0.319.

![Two cards show peak KV cache usage of 0.5% and peak queue depth of 24 requests. Queue depth exposed the pressure in this run.](https://assets.ai.engineer/sites/aiecode2025/sha256/12846080e818a7f6c2bd9f3165a090b1405de9af6de0ca4bb8bb63e55f23cd1a.webp)

The signal mattered more than the threshold 49:01 In the same run, KV cache usage barely moved and peaked at 0.5%, while the queue grew to 24 requests. A policy watching queue depth could detect the buildup that a cache-pressure policy would miss.

![A forty-cell grid shows four needed-first calls admitted in blue, 24 other admissions in orange and 12 deferred calls in outline. Three steps cover deciding at ingress, returning the appropriate status code and checking that the signal moves.](https://assets.ai.engineer/sites/aiecode2025/sha256/488330be148a6172baf82073f640215f7dc56506af7a3d084fd26bd313148af5.webp)

Same forty calls. This time something says no. 50:17 In this illustration, a gateway admits the four calls needed first plus 24 others. It defers the remaining 12 with a 503 and Retry-After so the agent can back off. The gateway makes the decision before calls reach the unmodified inference engine.

![Three captions explain the takeaway. Decide at ingress before committing memory, return 429, 503 or 529 with Retry-After, and measure the signal’s range under real load.](https://assets.ai.engineer/sites/aiecode2025/sha256/0ae3edd25da7ec0e7bbfe1ff26a9a48ea134a066be59da1e9c3dd6775f2f4475.webp)

Say no early. Say it clearly. Check that your no ever fires. 50:20 Reject requests at ingress before committing memory. Return 429, 503 or 529 with Retry-After, then measure the signal’s range under real load to check whether the admission policy can actually trigger.

![Under “Thank you,” two QR codes accompany AdmitPerf, a resource for LLM admission control, and LLM Inference at Scale, a handbook covering KV cache, attention, quantization and serving.](https://assets.ai.engineer/sites/aiecode2025/sha256/a3ba839eb8a9343ac198173b6e55ab456fc657ef36638d9f74a51815f794981a.webp)

Thank you. Questions and resources 51:17 The speakers close with two projects. They built AdmitPerf to test admission policies after spotting gaps while researching LLM Inference at Scale, their handbook on KV cache, attention, quantization and serving.
