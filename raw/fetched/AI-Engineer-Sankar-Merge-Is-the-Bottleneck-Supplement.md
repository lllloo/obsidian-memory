---
title: "Merge Is the Bottleneck — Prasanna Sankar（補漏段落）"
description: Prasanna Sankar 演講官方閱讀頁落地時漏抓的段落（Slide chapters、正文章節 1 節），取自 2026-12-24 現行網頁
created: 2026-12-24
updated: 2026-12-24
source: https://www.ai.engineer/talks/TlOAhw9t5DA-merge-is-bottleneck
published: 2026-11-10
tags:
  - clippings
  - coding-agent
  - ai-agent
---

> 本檔補 [[AI-Engineer-Sankar-Merge-Is-the-Bottleneck]] 落地時漏抓的官方閱讀頁內容（Slide chapters、正文章節 1 節）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

## Slide chapters

7 slide and demo groups · Timestamps are approximate.

![A customer call, Sentry alert, slower CI, Figma comment and customer thread connect to a central icon. Beneath it is a task to fix the CSV export timeout mentioned on the call.](https://assets.ai.engineer/sites/aiecode2025/sha256/475548bd5a461bfc119b00e924a9bf7f71ecb9c306f0da0da97fdd0f1f310c42.webp)

Identifying work from customer and engineering signals 11:30 Sankar proposes that an agent could spot work in customer conversations, design comments and engineering signals. In the example, a customer call gives the agent a specific task: fix the CSV export timeout.

Sorting incoming signals by the attention they need 13:06 Only the “Needs you” path leads to a person. Handled work branches off, and noise fades into the background. Sankar explains why this matters: trying to fix every Sentry alert can create more pull requests than a team has time to merge.

![An orange line climbs in steps across an event grid labeled “Highest-impact work,” “All new events” and “Whole flow.” A green diamond is labeled “Accepted,” and an orange ring marks “Ignored” at a dip.](https://assets.ai.engineer/sites/aiecode2025/sha256/263f2cbc05692d71af44b2cda63a14537933e0f5127c926176a36a7f71b9c4cb.webp)

From highest-impact work to the whole flow 13:59 Sankar suggests treating an agent like a new hire: give it high-impact work first and ask it to check in often. The steps show its scope widening toward the whole flow as its work holds up, with a dip where you ignore its work.

From a customer call to an approved follow-up 16:03 A bot found the bug in the call transcript and tagged the engineer responsible. Sankar approved work on the bug, then approved the customer update the bot drafted after the fix shipped.

![A team icon sits inside a purple ring. Clockwise from the top, five icons represent customer experience, on-call, CI, project management and design.](https://assets.ai.engineer/sites/aiecode2025/sha256/ff182c04f4b908cd6b9c92b0586b0fcde8b79b533c99421fd4ff56683774e590.webp)

Five areas of work around a team 17:51 Five areas of work form a ring around the team. Sankar imagines automating recurring work in loops. If CI slows down, one loop would leave a tested fix ready for review while the team builds the next loop.

![Three parallel paths follow the same bends. Lane-following has frequent person icons, Autopilot has three, and Self-driving has none. Each path ends at a white diamond.](https://assets.ai.engineer/sites/aiecode2025/sha256/0e298eda27dafe2f5302e24f5f52f8406a1a487e9c74a642f27a8f323ecfa8f7.webp)

Human involvement in three levels of automation 18:35 On the same route, lane-following shows frequent human interventions, autopilot shows three, and self-driving shows none. Sankar’s team tracks where people spend their time to decide which bottleneck to tackle next.

![Large white text on the left reads “Build a self-driving company.” On the right, a gold radar sweep crosses teal contour lines. The top label reads “VORFLUX 2.0 AUTOBOTS.”](https://assets.ai.engineer/sites/aiecode2025/sha256/601bacc2fecce22f5da3677bcd6269ad4f455cbc3048fae1e6712a7403c8c26a.webp)

Build a self-driving company. 19:58 A gold radar sweep illustrates the goal Prasanna Sankar sets for small teams. In his closing remarks, he argues that teams can compete when each person pairs taste and judgment with the ability to get more done.

### Choose where to spend the next token

Sankar credited training focused on orchestration with making the manager role feasible. The main agent could plan and track sessions while subagents did the detailed work. On well-defined assignments, he found the outputs of frontier models increasingly hard to tell apart. Teams could bring existing coding subscriptions. For larger API users, he suggested sending well-specified work to open models to save money and reserving frontier models for judgment and communication. The manager still had to choose the next task within the team’s limits and show why it had chosen it.

Carried far enough, that division of labor suggested a company organized around recurring jobs. A customer call leads to a product fix. By the time an engineer picks up an alert, an investigation is under way. A slow build produces a tested change waiting for review. People spend more of their day designing the product and deciding which recurring job to automate next. Sankar described a zero-employee company as a direction to aim for. By his reckoning, ten people running a huge business would be close enough. Autobots still make mistakes, and some responsibilities still belong with people.

To choose the next engineering investment, Sankar borrowed an idea from studying driver interventions. Look for the situations in which a person still has to take over. Vorflux profiled where engineers spent their time. Repeated planning conversations pointed to a place to spend more compute before implementation. The beta call showed what an existing Autobot could pick up without Sankar taking a screenshot or starting a task. In a market where he saw companies growing unusually fast and facing intense competition, his bet was on small teams whose members own the work, exercise product judgment, and can enlist agents to carry their decisions through.

[17:00](https://www.youtube.com/watch?v=TlOAhw9t5DA&t=1020s) [17:03](https://www.youtube.com/watch?v=TlOAhw9t5DA&t=1023s)
