---
title: "AFK Engineering (Part 2): Gemini Managed Agents — Philipp Schmid, Google DeepMind（補漏段落）"
description: Philipp Schmid 演講官方閱讀頁落地時漏抓的段落（Resources），取自 2026-12-24 現行網頁
created: 2026-12-24
updated: 2026-12-24
source: https://ai.engineer/talks/8y9S9nh60zQ-afk-engineering-part-2-gemini-managed-agents
published: 2026-12-10
tags:
  - coding-agent
  - agent-framework
---

> 本檔補 [[AI-Engineer-Schmid-AFK-Engineering-Part-2-Gemini-Managed-Agents]] 落地時漏抓的官方閱讀頁內容（Resources）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

#### Further reading

- [Credentials API for Gemini Managed Agents](https://www.philschmid.de/managed-agents-credentials) Article 2026-09-28
	Schmid’s TypeScript example binds a read-only GitHub token to remote MCP and a separate API key to a sandbox environment variable. It also demonstrates rotation with \`credentials.update\`.
- [Building Managed Agents That Use GitHub Without Exposing Your Token](https://www.philschmid.de/managed-agents-gh) Article 2026-07-17
	A Python example using the GitHub CLI, a dummy token and outbound header transformations. Follow-up calls show how to reuse an installed CLI independently of conversation history.
