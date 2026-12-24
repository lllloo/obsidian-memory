---
title: "Build a Coding Agent Harness From an Empty Loop — Tejas Kumar（補漏段落）"
description: Tejas Kumar 演講官方閱讀頁落地時漏抓的段落（Resources），取自 2026-12-24 現行網頁
created: 2026-12-24
updated: 2026-12-24
source: https://ai.engineer/talks/hUCn9ZnXujQ-build-coding-agent-harness-from-empty-loop
published: 2026-12-03
tags:
  - coding-agent
  - ai-agent
  - agent-framework
---

> 本檔補 [[AI-Engineer-Kumar-Build-Coding-Agent-Harness-From-Empty-Loop]] 落地時漏抓的官方閱讀頁內容（Resources）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

#### Further reading

- [How to Build a Coding Agent Harness From an Empty Loop](https://tej.as/blog/how-to-build-a-coding-agent-harness) Article 2026-11-04
	Kumar's companion walkthrough includes TypeScript excerpts, tool definitions, cache configuration, the assumptions behind the phase forecasts and an additional implementation with persistent HTTP sessions.
- [Ollama's Anthropic API compatibility](https://docs.ollama.com/api/anthropic-compatibility) Documentation [Try it ↗](https://docs.ollama.com/api/anthropic-compatibility)
	Explains how to point the existing client at a local inference server and which provider-specific features require different handling.
- [basically-ai-harness](https://github.com/TejasQ/basically-ai-harness) Repository [Try it ↗](https://github.com/TejasQ/basically-ai-harness)
	The branch-by-branch TypeScript code from Kumar's earlier browser-agent talk. It develops guardrails, verification and authentication handling around an agent that initially reports a false success.
- [AI Software Factories Were a Mistake: We're Not There Yet](https://tej.as/blog/ai-software-factories-were-a-mistake) Article 2026-12-04
	Kumar's subsequent reassessment gives a practical counterpoint to the closing prediction. His own factory accumulated 70 tickets in progress, exposing problems with human decisions, verification and unfinished work.
