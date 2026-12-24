---
title: "AI Engineer 官方閱讀頁導言、場次與重點摘要（補漏彙整）"
description: AI Engineer 演講官方閱讀頁中原檔落地時沒收到的導言、場次名稱日期與重點摘要，依場次彙整，取自現行網頁內嵌資料
created: 2026-12-24
updated: 2026-12-24
source: https://ai.engineer/talks
published:
tags:
  - ai-agent
  - coding-agent
---

> 本檔彙整 39 場 AI Engineer 演講原檔落地時沒收到的三類短內容：導言（Lede）、場次（Event，活動名稱、日期、場地）、重點摘要（Ideas worth remembering）。2026-12-24 取各場現行官方閱讀頁 HTML，讀頁面內嵌的 `__NEXT_DATA__`（`talk.event`、`resources.article.dek`、`resources.article.keyTakeaways`），逐項比對原檔與既有補漏檔後只留缺的項目，英文原文未改。每場的來源頁列在該場標題下。正文段落的補漏另存於各場的 `-Supplement` 檔。官方頁沒有修改日期，無法確認這些內容是原檔落地時就有、還是之後才補寫。

## [[AI-Engineer-Avilla-Machine-Trust]]

來源頁：<https://ai.engineer/talks/_uyN-ie7L9g-machine-trust>
- Event: AI Engineer Code Summit 2026, 2026-11-10 to 2026-11-12, Hilton San Francisco Union Square

## [[AI-Engineer-Carson-One-Founder-Manages-20-Agents]]

來源頁：<https://ai.engineer/talks/BTtyguoPvBU-one-founder-manages-20-ai-coding-agents>
- Lede: At Untangle, Ryan Carson directs about 20 builders through one conversation with an engineering manager agent. When a feature is ready, the manager sends him a video. That is where he slows down.
- Ideas worth remembering（原檔缺的項目）:
	- A review limit tells the builder and reviewer when to escalate unresolved bugs. This workflow usually allows up to three reviews before important findings go to the manager agent. A child session of the builder runs QA.
	- Passing tests still leave a reviewer to judge whether the behavior on screen matches the PR’s intent. Read the PR summary first, then compare it with the test video.
	- Untangle’s paid trial tests whether agent operators can get a real pull request ready to merge in 16 hours. The top five candidates are invited to take the trial.

## [[AI-Engineer-Cefalu-Horthy-Stop-Prompting-Start-Delegating]]

來源頁：<https://ai.engineer/talks/OU0iA4Xo3Xw-stop-prompting-start-delegating>
- Lede: Ross Cefalu and Dex Horthy demonstrate how Factory Workstreams coordinate long-running coding agents. A feature with 22 merged pull requests shows why shared plans, isolated machines, recurring checks and a manageable review queue matter as much as the agents writing the code.

## [[AI-Engineer-Chin-Warning-This-Pull-Request-Contains-Graphic-Content]]

來源頁：<https://ai.engineer/talks/8DEN90VhnRo-warning-this-pull-request-contains-graphic-content>
- Lede: A passing test can tell you very little about the code under review. Stephen Chin and Cassandra Chin show how Tracetoon connects agent logs to the submitted changes, puts cheaper models to work checking the description, and turns the whole adventure into a comic.

## [[AI-Engineer-Clauson-Ship-More-as-a-Team-of-One-with-Kiro-Crew]]

來源頁：<https://ai.engineer/talks/dhlpFrzDyoU-ship-more-as-team-one-kiro-crew>
- Event: AI Engineer Code Summit 2026, 2026-11-10 to 2026-11-12, Hilton San Francisco Union Square

## [[AI-Engineer-Debois-Agents-Shipping-to-Same-Code]]

來源頁：<https://ai.engineer/talks/fTUinMqA1XQ-your-teams-agents-are-all-shipping-same>
- Lede: A merge to main can send every waiting pull request back through CI. Patrick Debois explores what it takes to deliver changes concurrently, from checking whether two edits agree on invoice units to deciding when a stuck agent needs a person at the keyboard.
- Ideas worth remembering（原檔缺的項目）:
	- A live workspace lets a reviewer pick up a stalled experiment with the agent’s files and context intact. When the options are clear, a choice recorded in a shared decision log may be enough.

## [[AI-Engineer-Dey-Judgement-Is-the-Last-Job]]

來源頁：<https://ai.engineer/talks/JNcLmpm7Gds-judgement-is-last-job>
- Event: AI Engineer Code Summit 2026, 2026-11-10 to 2026-11-12, Hilton San Francisco Union Square

## [[AI-Engineer-Finch-Building-a-Safe-Software-Factory]]

來源頁：<https://ai.engineer/talks/c3Zw3I_aowU-building-safe-software-factory>
- Event: AI Engineer Code Summit 2026, 2026-11-10 to 2026-11-12, Hilton San Francisco Union Square

## [[AI-Engineer-Fraser-Data-Team-Provides-Context-to-AI]]

來源頁：<https://ai.engineer/talks/jluFLznjXSo-new-job-data-team-is-providing-context>
- Event: AI Engineer Code Summit 2026, 2026-11-10 to 2026-11-12, Hilton San Francisco Union Square

## [[AI-Engineer-Friedman-Should-This-Merge]]

來源頁：<https://ai.engineer/talks/u97zh6Rx8to-should-this-merge>
- Event: AI Engineer Code Summit 2026, 2026-11-10 to 2026-11-12, Hilton San Francisco Union Square

## [[AI-Engineer-Galletta-Felisola-Caso-Stop-Chatting-With-Spreadsheets]]

來源頁：<https://ai.engineer/talks/ATMcd9tkhhc-stop-chatting-spreadsheets>
- Ideas worth remembering（原檔缺的項目）:
	- A review finding that changes a payment assumption should feed back into the plan. The user can dismiss findings that have no bearing on the decision.

## [[AI-Engineer-Gandhi-Guo-Agent-That-Fixes-Its-Own-Mistakes]]

來源頁：<https://ai.engineer/talks/yH7_SIIgI-Y-agent-that-fixes-its-own-mistakes>
- Lede: LinkedIn’s first GEPA-optimized prompt for its user-understanding agent reached production after measurement and human review. A separate review of the evaluators exposed a subtler error. The system could blame the scoring rubric when the judge had misapplied it.
- Ideas worth remembering（原檔缺的項目）:
	- A common rubric helps select a prompt edit, while held-out examples test whether it beats the old system on fresh inputs. LinkedIn’s first GEPA-optimized pull request also passed human review before release.

## [[AI-Engineer-Gonzales-Chang-Agentic-Code-Review-With-Omnigent]]

來源頁：<https://ai.engineer/talks/TqWEJhxcWzk-agentic-code-review-omnigent>
- Event: AI Engineer Code Summit 2026, 2026-11-10 to 2026-11-12, Hilton San Francisco Union Square

## [[AI-Engineer-Gupta-How-To-Build-AI-Code-Review-Agent]]

來源頁：<https://ai.engineer/talks/4UtrRVtUN_g-build-ai-code-review-agent>
- Event: AI Engineer New York 2026, 2026-10-12 to 2026-10-14, Sheraton New York Times Square Hotel

## [[AI-Engineer-Holmes-Your-AI-Agent-Is-Hiding-Its-Mistakes]]

來源頁：<https://ai.engineer/talks/pz74r-4dGfQ-your-ai-agent-is-hiding-its-mistakes>
- Event: AI Engineer New York 2026, 2026-10-12 to 2026-10-14, Sheraton New York Times Square Hotel
- Lede: Ben Holmes shows how Warp turns failed tool calls and repeated human corrections into pull requests for better agent skills, then uses later sessions to check whether the fixes helped.

## [[AI-Engineer-Jain-Fighting-Slop]]

來源頁：<https://ai.engineer/talks/Hs6nyeN5-bw-fighting-slop>
- Event: AI Engineer Code Summit 2026, 2026-11-10 to 2026-11-12, Hilton San Francisco Union Square

## [[AI-Engineer-Jain-Self-Hosted-LLM-Needs-to-Say-No]]

來源頁：<https://ai.engineer/talks/ntVpbyDTYaQ-your-self-hosted-llm-needs-say-no>
- Lede: One request to fix a failing test can turn into dozens of model calls. Harshul Jain and Parv Khatri show how to decide which calls reach the GPU, how an agent should handle a refusal, and how to measure the fraction of arriving requests that get an answer on time.
- Ideas worth remembering（原檔缺的項目）:
	- Splitting limited call capacity across agent sessions can leave every task unfinished. If two tasks need 20 calls each and capacity covers one task, admitting half of each leaves both waiting. Giving either session all its calls lets it finish.
	- A caller-specific limit calls for lower concurrency, while pool-wide overload calls for a longer wait, another provider or parking the task. Adding jitter to `Retry-After` spreads returning traffic out.

## [[AI-Engineer-Joshi-Data-PRs-Merge-No-Human-Review]]

來源頁：<https://www.ai.engineer/talks/MQiojLnK-E0-60-our-data-prs-now-merge-no>
- Lede: At Robinhood, a PR to widen an integer column passed every CI check. Following the value one table farther explains what a review agent can catch and why this particular merge still needed an engineer.

## [[AI-Engineer-Kanat-Alexander-Does-Code-Quality-Still-Matter]]

來源頁：<https://ai.engineer/talks/bU5gDVyu_28-does-code-quality-still-matter-it-depends>
- Event: AI Engineer New York 2026, 2026-10-12 to 2026-10-14, Sheraton New York Times Square Hotel

## [[AI-Engineer-Kephart-Build-Your-Own-Agent-Harness-with-eve]]

來源頁：<https://ai.engineer/talks/8ySD9XA19_Y-build-your-own-agent-harness-eve-vercel>
- Event: AI Engineer Code Summit 2026, 2026-11-10 to 2026-11-12, Hilton San Francisco Union Square

## [[AI-Engineer-Kiely-Inference-Engineering-for-Coding-Agents]]

來源頁：<https://ai.engineer/talks/u-Gy1PQ4dYw-inference-engineering-coding-agents>
- Event: AI Engineer Code Summit 2026, 2026-11-10 to 2026-11-12, Hilton San Francisco Union Square

## [[AI-Engineer-Konda-Sub-Agents-Are-a-Distributed-System]]

來源頁：<https://ai.engineer/talks/DxP5aW4VknQ-your-sub-agents-are-distributed-system-treat>
- Lede: A worker can return a confident verdict after skipping an investigation, or create a pull request and lose the reply. Girish Konda’s SAFE handoffs give the orchestrator a way to decide which evidence it can use, which operations it can repeat, and when it has to stop.

## [[AI-Engineer-Kumar-Build-Coding-Agent-Harness-From-Empty-Loop]]

來源頁：<https://ai.engineer/talks/hUCn9ZnXujQ-build-coding-agent-harness-from-empty-loop>
- Lede: Tejas Kumar builds a TypeScript coding agent that initially cannot read its own repository. Adding tools makes it capable enough to delete the project. The workshop develops permissions, usage budgets, context management and task phases, then puts the same machinery to work with a local IBM Granite model and a browser.

## [[AI-Engineer-Lebedev-Agents-Shipped-6000-PRs]]

來源頁：<https://ai.engineer/talks/bQp756z71R0-our-agents-shipped-6-000-prs-now>
- Event: AI Engineer Code Summit 2026, 2026-11-10 to 2026-11-12, Hilton San Francisco Union Square
- Lede: A scout found a bug. The Inbox opened a pull request. A reviewer suggested a fix. Then StampHog approved it. Alex Lebedev explains how PostHog closed that loophole and shows how he decides which fixes to ship on his own app.

## [[AI-Engineer-Leo-AFK-Engineering-Part-1-From-Terminal-to-Remote-Agents]]

來源頁：<https://ai.engineer/talks/GURwzKssTnk-afk-engineering-part-1-from-terminal-remote>
- Event: AI Engineer Code Summit 2026, 2026-11-10 to 2026-11-12, Hilton San Francisco Union Square

## [[AI-Engineer-Liu-Execution-Is-Free]]

來源頁：<https://ai.engineer/talks/bFcob2p6u3A-execution-is-free-ambitious-are-you>
- Event: AI Engineer Code Summit 2026, 2026-11-10 to 2026-11-12, Hilton San Francisco Union Square
- Lede: Everything Jason Liu designed for his 3D printer looked like “rectangles glued together.” He kept asking the AI to make them more beautiful. What finally helped was looking at the curves on sports cars. For the first time, he could describe a shape he wanted and tell whether the next design came closer.

## [[AI-Engineer-Luttrell-Williams-Hands-on-Gitar]]

來源頁：<https://ai.engineer/talks/d9EXwn1Eshs-hands-on-gitar-ai-code-verification-agent>
- Lede: Three pull requests change how a concert venue transfers, prices and scans tickets. Taylor Luttrell-Williams shows how Gitar finds a cancellation bug, checks a written pricing policy and diagnoses a failing test before an automated merge.

## [[AI-Engineer-Martin-1000-Claude-Agents-Formalized-Fermats-Last-Theorem]]

來源頁：<https://ai.engineer/talks/wrfbI5eyLAI-1-000-claude-agents-formalized-fermats-last>
- Event: AI Engineer Code Summit 2026, 2026-11-10 to 2026-11-12, Hilton San Francisco Union Square
- Lede: Anthropic gave Claude 999 helpers and a database. The lead used it to divide a proof into pieces small enough for the team to finish. In a Pokémon game, a single bad entry in Claude’s own notes was enough to send it through the same trapdoor again and again. Lance Martin opens up both runs to show what the agents wrote down and what happened when someone relied on it.

## [[AI-Engineer-Mathur-Rise-of-the-Agent-Workforce]]

來源頁：<https://ai.engineer/talks/1KedACPCONk-rise-agent-workforce-rethinking-agent>
- Event: AI Engineer Code Summit 2026, 2026-11-10 to 2026-11-12, Hilton San Francisco Union Square

## [[AI-Engineer-Meijer-Forget-AGI-Low-Hanging-Fruit]]

來源頁：<https://ai.engineer/talks/-ZQHi-OiED0-forget-agi-youre-surrounded-by-low-hanging>
- Event: AI Engineer Code Summit 2026, 2026-11-10 to 2026-11-12, Hilton San Francisco Union Square

## [[AI-Engineer-Meyer-DAntonio-Do-It-All-With-Devin]]

來源頁：<https://ai.engineer/talks/G5HSZdJKzCQ-do-it-all-devin>
- Lede: Charlie Meyer turned a Slack channel into a place where Devin could remember review preferences, chase blockers and report back when work shipped. Giovanni D’Antonio explains how Cognition trained a faster model for that kind of work and why grading the result remains so difficult.

## [[AI-Engineer-Nagaraj-Kiuna-Build-Your-First-Kiro-Crew-App]]

來源頁：<https://ai.engineer/talks/5jxA7FRxFso-build-your-first-kiro-crew-app>
- Lede: Arundeep Nagaraj and Dan Kiuna build Backlog Factory, a Kiro Crew app that sorts 100 practice issues, reproduces bugs at the command line and puts reviewed fixes on a board for a human to merge.

## [[AI-Engineer-Pant-Lean4-Formal-Verification-For-Engineers]]

來源頁：<https://ai.engineer/talks/lRa9sPaMyy4-youtube-a4fdf8b98776965fc286>
- Lede: Varun Pant explains how specifications, machine-generated proofs, and small independent checkers fit together—and how verification changes when production code lives in Rust rather than Lean.

## [[AI-Engineer-Poehnelt-Agent-Migrations-with-ast-grep]]

來源頁：<https://ai.engineer/talks/BLXKd0IUqM8-one-rule-one-throwaway-skill-agent-migrations>
- Event: AI Engineer Code Summit 2026, 2026-11-10 to 2026-11-12, Hilton San Francisco Union Square

## [[AI-Engineer-Sankar-Merge-Is-the-Bottleneck]]

來源頁：<https://www.ai.engineer/talks/TlOAhw9t5DA-merge-is-bottleneck>
- Lede: A coding agent could work for hours and still leave an engineer to test the feature, rebase the branch, and remember who wanted the fix. Prasanna Sankar traces how Vorflux took on those jobs and why its next problem was deciding which work to start.

## [[AI-Engineer-Schmid-I-Deleted-90-Percent-Of-My-Harness]]

來源頁：<https://ai.engineer/talks/AnUH-wLTizU-i-deleted-90-my-harness-it-got>
- Lede: Philipp Schmid compared four agent harnesses on roughly 350 tasks. Their scores looked much the same, yet one cost nearly half as much per task. The difference becomes clear when you watch a stronger model turn a sequence of file edits into a single script.

## [[AI-Engineer-Voss-Death-Of-Code-Review-What-Data-Says]]

來源頁：<https://ai.engineer/talks/_mi3alkqy4s-death-code-review-what-data-actually-says>
- Event: AI Engineer World's Fair 2026, 2026-06-29 to 2026-07-02, San Francisco

## [[AI-Engineer-Wang-Agents-Were-Fine-Everything-Around-Them-Broke]]

來源頁：<https://www.ai.engineer/talks/ktbAVYsAxpk-agents-were-fine-everything-around-them-broke>
- Lede: After 10,000 agent-written pull requests at Harvey, Joey Wang would build the CI follow-up loop first. He’d also put limits on what could start a task. One release bug sent about 900 agents after the same fix.

## [[AI-Engineer-Weitekamp-Recursive-Decision-Models]]

來源頁：<https://ai.engineer/talks/hFNbPmzzcEs-your-agent-doesnt-need-llm-every-decision>
- Lede: Raymond Weitekamp’s Recursive Decision Models put a classifier at the root of an agent. The same idea that helps a game character find a broken part lets a voice interface learn when it can switch workspaces before transcription finishes.
