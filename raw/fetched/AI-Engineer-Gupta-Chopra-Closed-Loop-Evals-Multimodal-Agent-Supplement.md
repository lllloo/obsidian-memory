---
title: Building Closed-Loop Evals for a Multimodal Agent at Scale — Soumya Gupta & Jai Chopra（補漏段落）
description: Uber 閉環 evals 演講官方閱讀頁的補漏段落：修圖生成的 K 輪 QA 回饋迴圈，與 diagnoser 接收內測回饋
created: 2026-12-18
updated: 2026-12-18
source: https://ai.engineer/talks/31GUkCBD-Uc-building-closed-loop-evals-multimodal-agent
published: 2026-07-24
tags:
  - ai-agent
  - evaluation
  - testing
---

> 本檔補 [[AI-Engineer-Gupta-Chopra-Closed-Loop-Evals-Multimodal-Agent]] 落地時 defuddle 漏抓的官方閱讀頁 07、11 兩節。2026-12-18 取現行官方網頁 HTML，依頁面目錄的章節 id 截出該節，移除內嵌 SVG 後以 defuddle 轉 markdown，圖片的 `/api/` 相對路徑改成絕對網址，文字未改。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。

07 [13:20 ↗](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=800s)

### Generate an image-specific edit, then feed back its failures

Once an image reaches enhancement, the system generates a prompt specifically for it. Prompt generation takes the description and the routing agent’s directives about what needs improvement. The resulting prompt drives image enhancement, followed by a multidimensional QA gate that examines properties such as plating, faithfulness, and colors.

A failed candidate returns QA feedback to prompt generation **alongside the original inputs**. The next attempt therefore has both the initial task and evidence about what went wrong. This is a bounded loop: within K iterations, the system either obtains a candidate that passes the editing gate or accepts a coverage hit and produces no accepted enhancement. It does not have to publish an edit merely because it spent compute generating one.

In the sweet potato fries example, the first edit fails QA for incorrect portion size and unrealistic plating; the second edit passes after receiving that feedback. Gupta calls the metric **pass at K**, describing it as the pass rate at the Kth iteration and expecting additional feedback to improve acceptance. The talk does not specify whether the aggregate rate is cumulative through K attempts or measured only at iteration K, so that definition must be made explicit before implementing the metric.

11 [18:33 ↗](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=1113s)

### Extend diagnosis beyond the model evaluation loop

The human-label loop handles drift and alignment with the offline benchmark, but it is only one source of feedback. Internal testing before launch and experience with the live product produce additional signals. To accommodate them, Uber places the diagnoser above the individual agents: it accepts feedback from different loops, identifies which component needs improvement, and routes configuration work to one or several agents.

Internal testing collects thumbs-up and thumbs-down judgments as well as free-form feedback. Merchants, design teams, and other Uber product teams contribute observations that feed back into diagnosis and tuning. Before pushing the latest configuration, the system replays flagged examples—including good examples as well as bad ones—and benchmarks the metrics. A complaint can trigger investigation, but configuration promotion still depends on replay and evaluation.

![Dogfooding/Internal Loop slide showing original and generated green curry images, thumbs feedback, a freeform feedback collection step, and a four-step workflow ending with pushing the latest configuration to production.](https://ai.engineer/api/talk-essay-media/8f1b21b86ccaba71e1a644f06fd819651c4865d935094db756813cb06e05a2cb)

Internal feedback feeds failure analysis, agent tuning, replay, and configuration updates.
