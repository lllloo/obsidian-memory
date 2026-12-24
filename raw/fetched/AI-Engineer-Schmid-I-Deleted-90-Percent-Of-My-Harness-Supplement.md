---
title: "I deleted 90% of my harness (And It Got Better) — Philipp Schmid（補漏段落）"
description: Philipp Schmid 演講官方閱讀頁落地時漏抓的段落（正文章節 1 節、Resources），取自 2026-12-24 現行網頁
created: 2026-12-24
updated: 2026-12-24
source: https://ai.engineer/talks/AnUH-wLTizU-i-deleted-90-my-harness-it-got
published: 2026-12-07
tags:
  - coding-agent
  - ai-agent
  - agent-framework
  - evaluation
---

> 本檔補 [[AI-Engineer-Schmid-I-Deleted-90-Percent-Of-My-Harness]] 落地時漏抓的官方閱讀頁內容（正文章節 1 節、Resources）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

### The next experiment may replace Bash itself

Schmid expects tokens per solved task to become a bigger focus in 2027. He had already seen token use fall between Argon and Carbon. A more capable model can also make an awkward harness look perfectly serviceable on accuracy by spending extra turns finding its way around it. That makes the execution trace particularly valuable when the scores stop moving.

For his next six-month rebuild, one candidate is [Code Mode](https://www.philschmid.de/code-mode). The Python-in-Bash demonstration points straight at it. If the model keeps using the shell to launch a program, what would happen if the harness let it submit TypeScript or Python directly? A single `exec(code)` tool could run the program in a sandbox and give it access to functions backed by external services.

Structured results from Model Context Protocol (MCP) servers make that idea more practical. When the model knows the shape of a function’s return value up front, it can write the next function call using fields from that result. The program can wait for the first call, extract the relevant data and launch the next one, all within the same model turn.

Schmid’s companion article gives a concrete [example using Linear](https://www.philschmid.de/code-mode). A script fetches projects, uses their IDs to request issue lists in parallel, filters for unassigned issues and archives those issues. In the worked example, 12 projects and 42 matching issues mean 55 underlying API calls. The model receives a one-line summary. The intermediate lists stay in the program’s memory. That’s how an agent can make many more calls to external services than it makes to the model.

There’s also a security reason to explore this design. A compound Bash command can be difficult for the host application to interpret. With a TypeScript layer between the program and the services, the host can inspect each function call and its arguments, enforce permissions or pause for confirmation. The host still has to implement those checks. Choosing a language alone doesn’t secure the execution environment.

The practical experiment starts when a new model ships. Take a task your agent already solves, give the new model just one execution tool and compare the result with your existing harness. Check correctness, then count the turns, tokens and dollars it took to get there. If the model needs to see a screenshot, give it a way to see one. If it can already coordinate the edits itself, why keep asking it to come back for every file?

[12:44](https://www.youtube.com/watch?v=AnUH-wLTizU&t=764s) [13:15](https://www.youtube.com/watch?v=AnUH-wLTizU&t=795s)

#### Further reading

- [How Foundational Models Became Superhuman in Bash](https://www.philschmid.de/superhuman-bash) Article 2026-09-01
	Schmid’s earlier exploration of Bash, harness engineering and subagents provides background for the decision to rebuild around a shell.
