---
title: "Don't Trust Your AI Agents. Test Them Like a Scientist — Stephanie Jarmak（補漏段落）"
description: Stephanie Jarmak 演講官方閱讀頁落地時漏抓的段落（Resources），取自 2026-12-24 現行網頁
created: 2026-12-24
updated: 2026-12-24
source: https://ai.engineer/talks/A3FL_zTQKU0-dont-trust-your-ai-agents-test-them
published: 2026-10-23
tags:
  - ai-agent
  - testing
  - evaluation
---

> 本檔補 [[AI-Engineer-Jarmak-Test-AI-Agents-Like-A-Scientist]] 落地時漏抓的官方閱讀頁內容（Resources）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔與先前的補漏檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer New York 2026（2026-10-12 至 2026-10-14）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

#### From the talk

- [CodeScaleBench](https://www.sjarmak.ai/projects/codescalebench) Reference [0:41](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=41s)
	Jarmak built this public benchmark to study agents working across complex codebases and to cover developer tasks beyond bug fixing.

#### Further reading

- [Software factories are distributed systems](https://www.sjarmak.ai/writing/software-factories-are-distributed-systems) Reference 2026-08-16
	Jarmak describes a fix that passed automated review and was marked complete while its commits remained on an unmerged branch.
- [Software Factory Reliability](https://github.com/sjarmak/software-factory-reliability) Repository [Try it ↗](https://github.com/sjarmak/software-factory-reliability)
	Companion repository to Jarmak’s essay, with executable reliability patterns and fault drills for AI software factories.

#### Related talks

- [Agentic Search vs Vector Search for Coding Agents: We Ran the Eval — Braintrust](https://ai.engineer/talks/T3SS931wU0I-agentic-search-vs-vector-search-coding-agents)
	Pairs Jarmak’s coding-agent retrieval example with a comparison of agentic search and vector search.
- [How to Know When an AI Agent Can Work Unsupervised — Evan Kormos, Coinbase](https://ai.engineer/talks/_4Ph2dhmUFI-know-when-ai-agent-work-unsupervised-evan)
	Shares Jarmak’s closing question about when an agent can safely work unsupervised.
- [Fixing the PR Bottleneck — Matt Pocock, AIHero](https://ai.engineer/talks/LlgiOCmFG_w-fixing-pr-bottleneck-matt-pocock-aihero)
	Connects Jarmak’s discussion of human review capacity to the pull-request bottleneck.
