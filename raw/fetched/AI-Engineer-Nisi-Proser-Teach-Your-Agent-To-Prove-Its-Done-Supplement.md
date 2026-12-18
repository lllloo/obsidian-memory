---
title: Teach Your Agent to Prove It's Done — Nick Nisi & Zack Proser（補漏段落）
description: Nisi 與 Proser 演講官方閱讀頁的補漏段落：把行為轉成可重跑的回饋，Playwright 候補名單驗證例
created: 2026-12-18
updated: 2026-12-18
source: https://ai.engineer/talks/q4WC4TowkBo-teach-your-agent-prove-its-done
published: 2026-10-18
tags:
  - coding-agent
  - ai-agent
  - testing
---

> 本檔補 [[AI-Engineer-Nisi-Proser-Teach-Your-Agent-To-Prove-Its-Done]] 落地時 defuddle 漏抓的官方閱讀頁 04 節。2026-12-18 取現行官方網頁 HTML，依頁面目錄的章節 id 截出該節，移除內嵌 SVG 後以 defuddle 轉 markdown，圖片的 `/api/` 相對路徑改成絕對網址，文字未改。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。

04 [28:04 ↗](https://www.youtube.com/watch?v=q4WC4TowkBo&t=1684s)

### Turn behavior into repeatable feedback

Some behavior is difficult for a model to inspect directly. Nisi describes a canvas game in which a ball moves inside a circle and can escape through a slit. As a simplified debugging aid, printing the ball’s coordinates on each iteration could reveal an unexpected jump across the screen. The useful observation is the change in position, made available in a form the agent can analyze.

For Midnight Snack, the illustrated Playwright proof starts with an empty waitlist, fills in an email, clicks the join button, and checks the status and displayed email. That establishes the immediate UI behavior. The earlier failure shows why a complete persistence proof also needs to inspect storage or reload and check the entry again. Once captured as a test, the same scenario can be rerun after later changes.

![Candidate during the explanation of the Playwright waitlist assertions.](https://ai.engineer/api/talk-essay-media/e5e077d1933d35f7777e4822e7d53383f1b7c36f69f077c5dc1dfa9cf61cfaca)

Candidate during the explanation of the Playwright waitlist assertions.

A screenshot alone is weaker evidence if it shows a state reached through an impossible path or hides side effects. Run the intended journey from start to finish, and make failures informative: an error that explains what failed and the state leading up to it gives the agent something to act on. “System error nine,” offered by an audience member, makes a good joke and a poor repair instruction.

The aim is to constrain the result without prescribing every implementation step. Proser suggests giving the agent a destination and a command that establishes when it has arrived. Within that boundary, the agent can explore a fix and rerun the check. Detailed failures can drive another attempt while the developer is occupied elsewhere.
