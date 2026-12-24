---
title: "How One Founder Manages 20 AI Coding Agents at Once — Ryan Carson（補漏段落）"
description: Ryan Carson 演講官方閱讀頁落地時漏抓的段落（Slide chapters），取自 2026-12-24 現行網頁
created: 2026-12-24
updated: 2026-12-24
source: https://ai.engineer/talks/BTtyguoPvBU-one-founder-manages-20-ai-coding-agents
published: 2026-11-09
tags:
  - clippings
  - coding-agent
  - ai-agent
---

> 本檔補 [[AI-Engineer-Carson-One-Founder-Manages-20-Agents]] 落地時漏抓的官方閱讀頁內容（Slide chapters）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer New York 2026（2026-10-12 至 2026-10-14）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

## Slide chapters

4 slide and demo groups · Timestamps are approximate.

![A tangled line straightens into an arrow above the Untangle website address. The X logo sits above the presenter’s profile link.](https://assets.ai.engineer/sites/aiecode2025/sha256/525abcd95370ac782eae63c3032558e35d567031ffe87162881e894f5a08250a.webp)

Untangle’s website and the presenter’s X profile 0:12 A tangled line straightens into an arrow above Untangle’s website. Beside it, the X logo marks founder Ryan Carson’s profile.

![A human sets weekly priorities. A manager agent assigns Linear tickets to builder agents, who work with a reviewer. Each change proceeds through code and tests, a QA check, a video recording and a human typing “Ship it.”](https://assets.ai.engineer/sites/aiecode2025/sha256/1af633d43a442dba7fb5d86743c4c1d38876b080a3938e868ba2ac61c50ef913.webp)

The org chart 5:37 A human sets weekly priorities. The manager agent assigns one builder per Linear ticket, with 20 builders working at once. Each change needs tests, a QA check and a video showing it works before a human types “Ship it”.

![Ten humans each work with a manager agent. The agents coordinate and send ready work to a merge manager agent, which queues changes in GitHub for merging into main in order.](https://assets.ai.engineer/sites/aiecode2025/sha256/5cfccd4eb4a001e8cf5a12b93c48ee363db116d098cc0fb2aaaa1ad521ef6415.webp)

The team 9:47 At Untangle, 10 people each work with a manager agent. The agents coordinate with each other and hand ready pull requests to a merge manager, which queues them in GitHub so they merge into main in order.

How we hire 14:04 An agent ranks 45-minute videos of candidates using agents to ship a feature in an app they maintain. The top five get a fixed fee and up to 16 hours to prepare a pull request in Untangle’s codebase. Only the finalist gets a call.
