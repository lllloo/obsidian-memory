---
title: "Evals Are Not Unit Tests — Ido Pesok（補漏段落）"
description: Ido Pesok 演講官方閱讀頁落地時漏抓的段落（Resources），取自 2026-12-24 現行網頁
created: 2026-12-24
updated: 2026-12-24
source: https://ai.engineer/talks/L8OoYeDI_ls-evals-are-not-unit-tests
published: 2025-08-06
tags:
  - ai-agent
  - evaluation
  - testing
---

> 本檔補 [[AI-Engineer-Pesok-Evals-Are-Not-Unit-Tests]] 落地時漏抓的官方閱讀頁內容（Resources）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer World's Fair 2025（2025-06-03 至 2025-06-05）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

#### Further reading

- [Eval-driven development: Build better AI faster](https://vercel.com/blog/eval-driven-development-build-better-ai-faster) Article 2024-10-17
	Pesok and colleagues explain v0's grading methods, user-feedback loop and evaluation reports for pull requests.
- [Introducing the v0 composite model family](https://vercel.com/blog/v0-composite-model-family) Article 2025-06-01
	A contemporaneous account of v0's retrieval, model routing and automated error correction, with internal evaluation results.

#### Updates since the talk

- [Braintrust experiments](https://www.braintrust.dev/docs/evaluate/run-evaluations) Documentation [Try it ↗](https://www.braintrust.dev/docs/evaluate/run-evaluations)
	Current guidance for running evaluations in code or CI and comparing recorded results.
