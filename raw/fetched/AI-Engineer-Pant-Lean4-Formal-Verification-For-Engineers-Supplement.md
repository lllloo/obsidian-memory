---
title: "Your Code Has Bugs. Lean4 Has Proofs: Formal Verification for Engineers — Varun Pant（補漏段落）"
description: Varun Pant 演講官方閱讀頁落地時漏抓的段落（Resources），取自 2026-12-24 現行網頁
created: 2026-12-24
updated: 2026-12-24
source: https://ai.engineer/talks/lRa9sPaMyy4-youtube-a4fdf8b98776965fc286
published: 2026-08-28
tags:
  - coding-agent
  - testing
---

> 本檔補 [[AI-Engineer-Pant-Lean4-Formal-Verification-For-Engineers]] 落地時漏抓的官方閱讀頁內容（Resources）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer World's Fair 2026（2026-06-29 至 2026-07-02）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

#### From the talk

- [Strata setup and verification guide](https://raw.githubusercontent.com/strata-org/Strata/main/README.md) Reference [8:26](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=506s)
	The project README provides prerequisites, build commands, and an example verification invocation for experimenting with Strata. This is a practical next step for the shared-core proposal, separate from the talk’s invitation to try Lean in a browser.
- [Strata Architecture](https://raw.githubusercontent.com/strata-org/Strata/main/docs/Architecture.md) Reference [8:26](https://www.youtube.com/watch?v=lRa9sPaMyy4&t=506s)
	Explains dialect definitions, composition, transformations, and Strata Core. It distinguishes the broader engine architecture from the implemented verification-condition generator and SMT interface.

#### Related talks

- [Spec-Driven Development: Agentic Coding at FAANG Scale and Quality — Al Harris, Amazon Kiro](https://ai.engineer/talks/HY_JyxAZsiE-spec-driven-development-agentic-coding-at-faang)
	A companion on the specification-driven development workflow Pant introduces before adding formal proof.
- [Fuzzing in the GenAI Era](https://ai.engineer/talks/OMGPvW8TBHc-fuzzing-in-genai-era)
	A related testing topic to explore alongside Cedar’s randomized comparisons between implementation and model.
