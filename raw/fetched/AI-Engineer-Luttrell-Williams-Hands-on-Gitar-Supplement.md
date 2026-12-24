---
title: "Hands-on Gitar: An AI Code Verification Agent for Your CI — Taylor Luttrell-Williams, Sonar（補漏段落）"
description: Taylor Luttrell-Williams 演講官方閱讀頁落地時漏抓的段落（Resources），取自 2026-12-24 現行網頁
created: 2026-12-24
updated: 2026-12-24
source: https://ai.engineer/talks/d9EXwn1Eshs-hands-on-gitar-ai-code-verification-agent
published: 2026-12-17
tags:
  - coding-agent
  - testing
---

> 本檔補 [[AI-Engineer-Luttrell-Williams-Hands-on-Gitar]] 落地時漏抓的官方閱讀頁內容（Resources）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

#### Further reading

- [Get started with Gitar AI code review](https://www.sonarsource.com/developers/blueprints/get-started-with-gitar/) Reference 2026-06-14
	Luttrell-Williams’s GitHub setup guide explains repository access, initial scans, inline findings, failure classification and how a requested fix arrives as a new commit.
- [Set up Gitar AI code review on Azure DevOps](https://www.sonarsource.com/developers/blueprints/set-up-gitar-ai-code-review-on-azure-devops/) Reference 2026-09-21
	A worked TypeScript example separates the compilation failure from other review findings and follows a repair commit through an Azure Pipelines rerun.
