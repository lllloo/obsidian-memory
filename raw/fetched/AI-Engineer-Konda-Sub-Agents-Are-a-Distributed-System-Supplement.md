---
title: "Your Sub-Agents Are a Distributed System. Treat Them Like One. — Girish Konda（補漏段落）"
description: Girish Konda 演講官方閱讀頁落地時漏抓的段落（Slide chapters），取自 2026-12-24 現行網頁
created: 2026-12-24
updated: 2026-12-24
source: https://ai.engineer/talks/DxP5aW4VknQ-your-sub-agents-are-distributed-system-treat
published: 2026-11-10
tags:
  - clippings
  - ai-agent
  - agent-framework
---

> 本檔補 [[AI-Engineer-Konda-Sub-Agents-Are-a-Distributed-System]] 落地時漏抓的官方閱讀頁內容（Slide chapters）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

## Slide chapters

25 slide and demo groups · Timestamps are approximate.

![AI Engineer Code Summit 2026 title slide naming Girish Konda as a principal software engineer at Microsoft. A contact QR code appears beside the speaker credit.](https://assets.ai.engineer/sites/aiecode2025/sha256/ffabc93035c5b42e0edac78fdaf18e605c4d14d16739698f82da255fd1af6f0e.webp)

Sub-Agents Are a Distributed System (And Nobody Gave You a… 0:00 Girish Konda asks what one agent can assume about the state of the work when another hands it a task. In a distributed system, those assumptions depend on a consistency model.

![The architecture slide contains only the heading “Sub-agents are a distributed system” above an empty diagram area. The words “a distributed system” appear in red.](https://assets.ai.engineer/sites/aiecode2025/sha256/03f96124e3a96a8d71a86d106a828a92c4d157ac8726c2d255a39c7f69b1aca1.webp)

Sub-agents are a distributed system 0:43 Konda introduces the architecture with a handoff. An orchestrator splits one task among three sub-agents. They work in parallel and read the same shared state.

![An orchestrator assigns tasks to three workers. They read and write shared state, call external systems, and return results along red arrows. The orchestrator merges the results into one answer.](https://assets.ai.engineer/sites/aiecode2025/sha256/f322da2269e37d2ebc95ad951781c21f674965f7e3b5241eff9099c3f1f2afdb.webp)

Sub-agents are a distributed system 1:19 An orchestrator assigns tasks to three workers. As they run concurrently, the workers read and write shared state, and their tool calls can change a database or trigger a release. The orchestrator merges their results into one answer.

![A table compares usual handling with sub-agent behavior. Partial failure can look like success, dirty reads arise from shared context, unbounded fan-out starts another worker, and retries repeat the whole task.](https://assets.ai.engineer/sites/aiecode2025/sha256/c81cf02dd8c5016396e895e0e3d9a829d4e80aba8619e7fe9d7219fd23ba5dc0.webp)

Four failures we already know. 2:23 A sub-agent that fails halfway through a task can still return text that looks like success. Workers sharing context read each other’s guesses. An orchestrator can miss overload and add workers. Retries rerun the task, side effects included.

![An arrow orders three failure models from easier to harder to handle. A process stops, a reply is lost or late, or a component returns a wrong answer. The last card is highlighted and labeled arbitrary (Byzantine).](https://assets.ai.engineer/sites/aiecode2025/sha256/d204b37c339081dcc111fea4ff6858b53d5d02daa3b8899a906a2784517bfd8b.webp)

Plan for worse than crash-stop. 3:30 A crash-stop gives the caller a clear failure. A lost or late reply leaves it waiting. A half-finished sub-agent comes closest to the hardest case, Byzantine failure, because it can give a fluent but wrong answer.

![Comparing telemetry with known-benign data, matching a familiar title, and reading nothing all produce the same green “Benign · 0.94” label. A footnote identifies the score as illustrative.](https://assets.ai.engineer/sites/aiecode2025/sha256/9b143b67d22ea49ddf4b6df24806f338ef6db887fb28829a4de1ce182453e4e2.webp)

A half-finished sub-agent does not raise. 4:31 In this example, the orchestrator sees the same “Benign · 0.94” result whether the sub-agent compared telemetry against known-benign data, matched a familiar title, or read nothing. The score gives no clue which check ran.

![At timeout, a worker could still be running, have crashed, or have finished with its reply lost. Two examples show slow initialization mistaken for failure and a timeout overwriting a crash exit code. The slide advises recording the outcome as unknown and preserving the cause.](https://assets.ai.engineer/sites/aiecode2025/sha256/267cce614d285e2007f3ce2fe39d8dde8b621a4847582e83b3ce001c1e1b5582.webp)

You cannot tell slow from dead. 5:52 When a call times out, the server may still be working, may have crashed, or may have finished and lost the reply. MCP Pacemaker gave initialization its own timeout and preserved the crash exit code when a call timed out after the server died.

![A partial result records that the logs were read and the comparison is still pending. Beside it are A2A task states and an MCP error flag. A banner distinguishes a negative finding from an inability to check.](https://assets.ai.engineer/sites/aiecode2025/sha256/73944da47954bf3004310059c476e6d7bd1e41c2366db212d9508f8ce38d632f.webp)

Make failure a value. 6:20 In Konda’s example, a sub-agent returns a partial result. It read the 09:00–09:05 logs but never ran the comparison with known-benign data. Recording the unfinished check keeps the caller from mistaking it for a negative finding.

![A triage agent puts an unmeasured claim of an 80% error-rate drop into shared context. Two other agents reuse it in a review note and a runbook step. The merge counts three agreeing artifacts.](https://assets.ai.engineer/sites/aiecode2025/sha256/b3b04c549ff384fb46d7090c93f1bf7031eca23a0a2c19ffa588601ed051280c.webp)

One shared context, no isolation. 7:33 In this example, a triage agent writes “Error rate fell 80%” into shared context without measuring it. Two agents reuse the claim in a review note and a runbook step. At merge time, all three artifacts agree because they share one source.

Three agents agreeing is not a quorum. 8:54 With five replicas, reading from three guarantees that at least one took part in the latest write to three. When three agents read the same guess from shared context, their unanimous vote counts one source three times.

![Five rows describe linearizable, sequential, causal, session and eventual guarantees. A bracket marks causal consistency and session guarantees as the basis for SAFE. A separate box says shared context has no stated guarantee.](https://assets.ai.engineer/sites/aiecode2025/sha256/32b871c2352e43f1073cef819d111803de046da7022cc6780ad0ac8b669770dc.webp)

Pick a consistency model on purpose. 9:14 Shared context gives sub-agents no stated consistency guarantee. Konda builds SAFE on causal consistency and session guarantees because both can stay available during a network split when each client sticks to one orchestrator.

![Four stacked rows spell SAFE: sourced reads, at-most-once effects, fan-out budgets and explicit outcomes. The final row classifies a timeout as unknown and retains its cause.](https://assets.ai.engineer/sites/aiecode2025/sha256/dd587eb7aa97716709fd8ef555250cad6b01d0527d03752ce73bd2e1b611eebb.webp)

SAFE hand-offs: the model I use. 11:00 Konda’s sub-agents use fresh, sourced facts, require single-use approval for each write and reserve capacity before dispatching work. If a write times out, they record the outcome as unknown, keep the cause and read back the result.

![Slide 12 shows the title “Provenance is causal metadata.” and a sourced reads label above an empty example area.](https://assets.ai.engineer/sites/aiecode2025/sha256/31c8605d13b33e7ec22294d6e0e9e17fbc8d80b5e2516bbd43cd62ba040f94ea.webp)

Provenance is causal metadata. 11:34 One agent can mistake another agent’s guess for a fact. With sourced reads, the agent passing along a claim records where and when it read it, so the next agent can trace the claim to its source.

![A telemetry claim is current as of 09:05, read at 09:06 and used for a decision at 09:07. With a five-minute freshness limit, the timeline marks it stale at 09:15.](https://assets.ai.engineer/sites/aiecode2025/sha256/eb3751214355ece8a3c3cd5d0b2a321a3837703fc58bd15c2e9c8d9e4e191a51.webp)

Provenance is causal metadata. 12:00 The 09:06 telemetry read covers data through 09:05. Under the example’s five-minute limit, the data is fresh enough for the 09:07 decision. By 09:15, even an agent repeating the summary needs to read the source again before deciding.

![A lost reply leads to a retry and a second write. Three cards explain that skipping retries can lose an effect, retrying can duplicate it, and an idempotency key can deduplicate repeated attempts.](https://assets.ai.engineer/sites/aiecode2025/sha256/1dbbc221d2edd97ac476f159102ec12e7d41059305f8ced637895b11af3ed8a8.webp)

A retry runs the whole task again. 14:03 The tool writes, but its reply gets lost. When the orchestrator retries the task, the sub-agent calls the tool again. An idempotency key lets the tool recognize the repeated call and skip the second write.

Replaying the handshake and confirming side effects 14:53 After a restart, the bridge can replay the initialize handshake. An unanswered write may already have happened. Give each effect an ID, approve that action once, and use the ID to check whether the write took effect.

![Client 1 pauses past its lease expiry. Client 2 acquires a new lease, and storage accepts its write with fencing token 34. When client 1 resumes, storage rejects its write carrying the older token 33.](https://assets.ai.engineer/sites/aiecode2025/sha256/9e0e1f59095018e6434bc729e038298305cad8d1dc7ed6c8acd2cbfc7d82142a.webp)

A resumed worker can be a stale worker. 15:32 Client 1’s lease expires while it’s paused. Storage accepts Client 2’s write with fencing token 34 and remembers that number. When Client 1 resumes and writes with token 33, storage rejects the write because it has already seen 34.

![Arrows from many npx sessions converge on one shared package cache. A lock error caused every session to fail. A separate tool result reports an API rate limit in text that the model reads and the orchestrator may overlook.](https://assets.ai.engineer/sites/aiecode2025/sha256/be170a2ccbe9131128d47fe7af2da84ea1e63989055c5071ad75f2343de81a7b.webp)

The orchestrator cannot see the limits. 17:14 Concurrent npx sessions shared one package cache and all failed on its lock. A tool can report an API rate limit in text the model reads. The orchestrator may miss that signal and start the next worker anyway.

![The gate admits two cold starts at a time. After 15 seconds in the queue, a start can proceed without the gate. At the session cap, a request waits up to 10 seconds before refusal counts as a failure. A callout says to reserve capacity before the asynchronous start.](https://assets.ai.engineer/sites/aiecode2025/sha256/4ef37f858026992f0ddba9ce5d341efa33673ba29f9c7eed0be8877dec903adc.webp)

Queue, bound the wait, show the refusal. 18:19 MCP Pacemaker’s default gate admits two cold starts at a time. After 15 s, a queued start can bypass it. At the session cap, a 10 s timeout triggers a refusal that counts as a failure. Reserving slots before async starts prevents overbooking.

![A validator checks schema, evidence and freshness and recomputes results before allowing the next step. It refuses a claimed drop in error rate because 10 errors in 1,000 and 6 in 600 both equal 1.0%.](https://assets.ai.engineer/sites/aiecode2025/sha256/beef8fafb6763af73eaa180171c7f81dfcdf82491343a6c301a496c95e78e3f6.webp)

Check sub-agent output in code. 19:27 In this example, a validator recomputes the error rate before accepting a sub-agent’s claim. It rejects the claimed drop because 10 errors in 1,000 requests and 6 in 600 both yield 1.0%.

![Three columns list the limits of SAFE’s guarantees, the costs of consistency and freshness checks, and two cases where SAFE is a poor fit: human-reviewed drafts and peer agents without an orchestrator.](https://assets.ai.engineer/sites/aiecode2025/sha256/694a9b27c0fb93765cd2013c4840e75095038b1c782ddd4bac8e3d3af85e9671.webp)

What SAFE does not do. 21:22 SAFE assumes one orchestrator. It favors consistency over write availability, and each freshness check costs a read. Teams still have to design rollback. For drafts a person reviews before any action, most of SAFE is overhead.

![Three numbered lines advise treating every hand-off as a network call, returning an explicit status, and starting from SAFE and enforcing it in code.](https://assets.ai.engineer/sites/aiecode2025/sha256/e3e286a2a84e60686b93447a0dc6dd6ca8c79389489ee41a621c385809b24768.webp)

Three things to take away. 21:54 Like a network call, a sub-agent hand-off can fail halfway or return twice. An explicit status keeps the orchestrator from treating partial, stale or unknown results as complete. Start with SAFE, adapt it to the system and enforce it in code.

![The left column lists MCP Pacemaker, an article, an Internet-Draft and two talks. The right column cites the MCP and A2A specifications and the RFC sections covering HTTP 429 and 503.](https://assets.ai.engineer/sites/aiecode2025/sha256/a8540ccacd4c960c5d5a584113b08b9d2f71ab036b7df4945bb26c8adbdfde46.webp)

Sources — code, writing, talks and standards 22:31 Konda lists his own work on the left, including MCP Pacemaker and an Internet-Draft. The right column points to MCP for tool errors, A2A for task states and idempotency, and the RFC sections for HTTP 429 and 503.

![Two columns cite work on event ordering, replication, remote procedure calls, consensus, sagas, locking and consistency models. Entries include authors and titles.](https://assets.ai.engineer/sites/aiecode2025/sha256/8dbde05561ebcfabb688e2b6d6cfb15ce163fa2d1ef0a4e38571b5c615e20420.webp)

Sources — distributed systems 22:50 Konda’s reading list starts with Lamport’s 1978 paper on how to order events across a distributed system. Later entries address what a session can guarantee when replicas disagree and how to coordinate access with distributed locks.

![A large thank-you heading appears above the reminder to treat every hand-off as a network call. The speaker’s profile links appear on the left and a QR code labeled “Let’s connect” appears on the right.](https://assets.ai.engineer/sites/aiecode2025/sha256/f0e3abb858d147b80fa6ed108639585b095e67baba290a53af18000eddbb70ce.webp)

Thank you 22:55 Girish Konda closes with a rule for sub-agents: “Treat every hand-off as a network call.” He lists his GitHub and LinkedIn profiles and displays go.girishkonda.com beneath a contact QR code.
