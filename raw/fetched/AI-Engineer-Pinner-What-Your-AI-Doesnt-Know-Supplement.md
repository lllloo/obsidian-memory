---
title: "What Your AI Doesn't Know: The Latest Trends in Agent Searches — Jeffrey Pinner, Exa（補漏段落）"
description: Jeffrey Pinner 演講官方閱讀頁落地時漏抓的段落（正文章節 1 節、Resources），取自 2026-12-24 現行網頁
created: 2026-12-24
updated: 2026-12-24
source: https://ai.engineer/talks/4P4T9fvAsmA-what-your-ai-doesnt-know-latest-trends
published: 2026-12-11
tags:
  - coding-agent
  - evaluation
---

> 本檔補 [[AI-Engineer-Pinner-What-Your-AI-Doesnt-Know]] 落地時漏抓的官方閱讀頁內容（正文章節 1 節、Resources）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

### The search asked for companies. Result three was a Reddit thread.（標題原檔已有，以下為原檔缺的段落）

The search asks for companies outside the US that dismantle used car batteries. The third result is a Reddit discussion about swapping batteries in the US.

#### Further reading

- [Scout search evaluation harness](https://github.com/exa-labs/benchmarks/blob/master/harness/scout.py) Reference
	The Python harness linked from Exa’s benchmark write-up for comparing search providers while keeping the surrounding agent implementation fixed.
