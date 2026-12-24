---
title: "How Anthropic Merges 30,000 Code Changes a Day — Manish Kapur & Addy Osmani（補漏段落）"
description: Manish Kapur & Addy Osmani 演講官方閱讀頁落地時漏抓的段落（Resources），取自 2026-12-24 現行網頁
created: 2026-12-24
updated: 2026-12-24
source: https://ai.engineer/talks/AnsXWH2_EBU-anthropic-merges-30-000-code-changes-day
published: 2026-10-28
tags:
  - coding-agent
  - testing
  - automation
---

> 本檔補 [[AI-Engineer-Osmani-Kapur-Anthropic-Merges-30000-Changes-Day]] 落地時漏抓的官方閱讀頁內容（Resources）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer New York 2026（2026-10-12 至 2026-10-14）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

#### From the talk

- [Software Factories, Light and Dark](https://addyosmani.com/blog/software-factories/) Article [2:26](https://www.youtube.com/watch?v=AnsXWH2_EBU&t=146s)
	Osmani’s factory framing provides context for the discussion of repeated software work and degrees of human involvement.

#### Further reading

- [Human judgment doesn't leave the software factory. It relocates.](https://addyosmani.com/blog/human-judgment-doesnt-leave-the-software/)Article 2026-08-21
	Develops the practical tradeoffs behind verification budgets, human handoffs and granting autonomy as checks earn trust.
- [Agent Skills](https://github.com/addyosmani/agent-skills) Repository [Try it ↗](https://github.com/addyosmani/agent-skills)
	Reusable engineering workflows offer concrete examples of encoding review standards, testing practices and quality gates for coding agents.

#### Related talks

- [In the Land of AI Agents, the Verifiers Are King](https://ai.engineer/talks/VrpEyglYgeU-in-land-ai-agents-verifiers-are-king)
	Expands Sonar’s layered verification approach and its placement throughout the development lifecycle.
- [Rebuilding CI for AI-Scale Commit Volume — Gautam Korlam, Sonar](https://ai.engineer/talks/7b9tov5Uc5s-rebuilding-ci-ai-scale-commit-volume-gautam)
	Explains the CI capacity, integration and approval problems that arise as agent-generated changes multiply.
