---
title: "An Agent That Fixes Its Own Mistakes — Saloni Gandhi & Ziwei Guo, LinkedIn（補漏段落）"
description: Saloni Gandhi & Ziwei Guo 演講官方閱讀頁落地時漏抓的段落（Slide chapters），取自 2026-12-24 現行網頁
created: 2026-12-24
updated: 2026-12-24
source: https://ai.engineer/talks/yH7_SIIgI-Y-agent-that-fixes-its-own-mistakes
published: 2026-11-10
tags:
  - clippings
  - ai-agent
  - evaluation
---

> 本檔補 [[AI-Engineer-Gandhi-Guo-Agent-That-Fixes-Its-Own-Mistakes]] 落地時漏抓的官方閱讀頁內容（Slide chapters）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

## Slide chapters

13 slide and demo groups · Timestamps are approximate.

![The words “Outcomes and Learnings” appear on two lines in large dark type at the upper left of a white slide.](https://assets.ai.engineer/sites/aiecode2025/sha256/2f46cd3d927d2e908eb9617aa1bbdc3f4f24f9cc17d0681a190a2cb2cdd61ce6.webp)

Outcomes and Learnings 23:26 Saloni introduces a lesson from the team’s work on RSI reliability. The quality of the evaluator mattered as much as the quality of the optimization system.

RSI production deployment and evaluation quality 23:56 LinkedIn shipped its first RSI-generated changes after human review and quantitative measurement. The team studied where its judge disagreed with reviewers, refined the rubric and reduced evaluation variance.

![Two charts summarize 180 human reviews. Agreement with the L1 judge was 55.7% for score 1, 57.5% for score 2 and 80.4% for score 3. Preferred job titles had the lowest agreement among dimensions at 33.3%.](https://assets.ai.engineer/sites/aiecode2025/sha256/1f734f45bd32cd2a848287f3d89f301acd617cabc5ead3d7add5f87265ff16bb.webp)

MU Eval L1 judge findings by score and dimension 25:08 Across 180 reviews, humans agreed with the L1 judge on 80.4% of score 3 decisions, but only 55.7% of score 1 and 57.5% of score 2 decisions. The judge struggled to distinguish weaker outputs. Agreement was lowest for preferred job titles at 33.3%.

MU Eval L1 judge findings and rubric recalibration 26:38 Of the 37 judgments reviewers flagged as too harsh, 31 gave a score of 1. The team proposed clearer partial-credit rules so the judge would reserve score 1 for substantially incorrect or unusable answers.

![A table covers formatting, title normalization, concurrent roles, seniority evidence, score 1 overuse and location preferences. Below it, human alignment rises from 57% to 64% and mean error falls from 0.96 to 0.74.](https://assets.ai.engineer/sites/aiecode2025/sha256/8bf15ef92e6cf5224af25fa314e6f9fdde8efbbcf9a6e3de5697eda096da0772.webp)

(L1) Judge Quality Improvements 28:28 The L1 judge gave “Full-time” a score of 1 solely for capitalization. The team revised the rubric to ignore harmless formatting, normalize job titles and clarify what counts as evidence. Human agreement rose from 57% to 64%, and mean error fell from 0.96 to 0.74.

![Four charts compare L2 reflections with human judgments by assigned cause, dimension and stated confidence. Reviewers agreed with 70% of model attributions, 50% of context attributions and 27% of rubric attributions. Agreement was 68% in the middle confidence band and 64% in the highest.](https://assets.ai.engineer/sites/aiecode2025/sha256/f2975d1dbebdce1a1e1a4d187073a16974d6fdb85a6225341f183a65fdad0d98.webp)

Human Review – RSI Reflection Findings 29:50 Reviewers agreed in 70% of the 72 cases where the reflection agent blamed the model, but only 27% of the 22 where it blamed the rubric. The agent had no way to flag an error by the L1 judge, so it sometimes blamed the rubric instead.

![Section divider headed “Quality Improvements” with the subtitle “RSI reflections and Judge.”](https://assets.ai.engineer/sites/aiecode2025/sha256/b4c9f79d9a0957a23e10aee75c6919a68a316b4d47b2fd45dcf5a492cb2daebd.webp)

Quality Improvements 31:26 The team wanted the L1 judge to score more like a human reviewer and the L2 reflection to identify what went wrong. A mistaken diagnosis could send a prompt change to the wrong part of the system.

![A table lists changes to the L1 and L2 judges. The chart shows overall human agreement rising from 77% to 80%. For verdicts that attributed the issue to the rubric, agreement rose from 22% of 37 cases to 62% of 8 cases.](https://assets.ai.engineer/sites/aiecode2025/sha256/ab4ae22a4107af0fb593e84dbb9ec7c90ba33852c939f3723fd7a8991f9536a1.webp)

RSI Reflection Quality Improvements 31:30 Once L2 could flag an L1 judging error, it blamed the rubric in 8 of 300 verdicts, down from 37 of 300. Human agreement with those rubric diagnoses rose from 22% to 62%. Across all verdicts, agreement rose from 77% to 80%.

![Bullets describe judge improvements and majority voting. Input and output metric boxes use placeholders for prompt updates, response quality and developer productivity. A held-out evaluation reports a mean score increase from 0.75083 to 0.82333 across 300 cases and a merge decision.](https://assets.ai.engineer/sites/aiecode2025/sha256/f78c13eeacf2d76e51b145cb3f5cbc0795578b692843f4db5afa393e9012c262.webp)

Measuring Impact 31:48 On 300 held-out cases, the optimized prompt raised the mean score from 0.75083 to 0.82333. The entire confidence interval for the gain cleared zero, so the prompt qualified for a merge. Response quality and developer productivity gains remain placeholders.

![White section divider with the large heading “Acceleration Plan” in the upper left.](https://assets.ai.engineer/sites/aiecode2025/sha256/3106134f99dfcef742f10a9cd61b617bd6d300957459ade9f93bef3d279b304b.webp)

Acceleration Plan 33:48 The speakers propose standardizing evaluation, reflection and optimization so other agent teams could reuse the self-improvement loop developed for user understanding.

![Four layers run from Base Agent at the bottom through Agentic Evals and Agentic Reflection to RSI Loop at the top. Annotations describe bespoke or one-off evaluations and say most agents lack the upper two layers.](https://assets.ai.engineer/sites/aiecode2025/sha256/0b656b0e4450919e206f5bf62d8136717a171269fcb2633cb3b8c54a4f9ec2bf.webp)

End-to-end Evals Current State 34:15 Some teams evaluate agents with fragile custom workflows or one-off checks. Reliable evaluations help agents diagnose failures. Most agents lack both that reflection step and the recursive self-improvement loop that builds on it.

![Four bullets describe the target agent, the improvement engine, closed-loop learning, and the goal of faster improvement. An equation expresses that goal as increasing the rate of change in agent performance over time.](https://assets.ai.engineer/sites/aiecode2025/sha256/8b5853f84c97542ff6a105ad1797048341c79b6d523c10f5b433dbf5efc1a421.webp)

Conclusion: Accelerating the Rate of AI Improvement 36:57 LinkedIn’s improvement engine diagnoses failures in its user understanding agent, proposes changes, and tests whether they help. The goal is a steeper performance curve as the agent improves faster over time.

![Large white text reads “Thank you.” on a navy background with a blue border and a LinkedIn logo in the lower right.](https://assets.ai.engineer/sites/aiecode2025/sha256/33ff996b207fc4c3d4e89c8cdce38f90ab26c0598c4b2be7d6cb98de1244c9a6.webp)

Thank you. 38:26 As the thank-you slide appears, the speaker closes with a question for recursive self-improvement: how can the team trust that its changes make the system better?
