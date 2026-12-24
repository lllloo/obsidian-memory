---
title: "Keep the Harness, Own Your Inference — Francisco Javier Arceo, Baseten（補漏段落）"
description: Francisco Javier Arceo 演講官方閱讀頁落地時漏抓的段落（Resources），取自 2026-12-24 現行網頁
created: 2026-12-24
updated: 2026-12-24
source: https://ai.engineer/talks/8qaJcrhTraA-keep-harness-own-your-inference
published: 2026-12-13
tags:
  - coding-agent
  - agent-framework
---

> 本檔補 [[AI-Engineer-Arceo-Keep-the-Harness-Own-Your-Inference]] 落地時漏抓的官方閱讀頁內容（Resources）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

#### Further reading

- [vLLM Agentic API quickstart](https://vllm-project.github.io/agentic-api/docs/latest/guides/quickstart) Reference
	Connect a tool-capable model to the gateway, check the upstream model ID and send a first Responses request before launching a coding harness.
- [Agentic API state services for llm-d](https://github.com/vllm-project/agentic-api/blob/main/docs/design/agentic-llm-d.md) Reference
	Follow the separate hydrate and persist steps around llm-d inference routing and check which requests require the full gateway’s tool orchestration.
