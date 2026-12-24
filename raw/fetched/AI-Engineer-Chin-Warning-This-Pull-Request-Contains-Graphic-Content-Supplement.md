---
title: "Warning: This Pull Request Contains Graphic Content — Stephen Chin & Cassandra Chin（補漏段落）"
description: Stephen Chin & Cassandra Chin 演講官方閱讀頁落地時漏抓的段落（Resources），取自 2026-12-24 現行網頁
created: 2026-12-24
updated: 2026-12-24
source: https://ai.engineer/talks/8DEN90VhnRo-warning-this-pull-request-contains-graphic-content
published: 2026-12-15
tags:
  - coding-agent
  - evaluation
---

> 本檔補 [[AI-Engineer-Chin-Warning-This-Pull-Request-Contains-Graphic-Content]] 落地時漏抓的官方閱讀頁內容（Resources）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

#### Further reading

- [Relate browser playground](https://relatedb.ai/playground/) Reference
	Run queries against sample graphs in the browser and inspect how following a relationship brings connected facts into a result.
- [Tracetoon’s 61-PR evidence graph evaluation](https://tracetoon.ai/evidence-graph-61.html) Reference
	A separate comparison with the original workflow, including a worked example, judging method, cost per PR and the Codex factual-error regression.
- [Tracetoon versus the coding agent alone](https://tracetoon.ai/vs-native.html) Reference
	A different baseline for estimating cost. The report explains how long-session context and caching affect savings, and why checks and reviews can cost extra in a fresh session.
