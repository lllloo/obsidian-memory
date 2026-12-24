---
title: "The Agents Were Fine. Everything Around Them Broke. — Joey Wang（補漏段落）"
description: Joey Wang 演講官方閱讀頁的補漏段落（Slide chapters、Ideas worth remembering）
created: 2026-12-24
updated: 2026-12-24
source: https://www.ai.engineer/talks/ktbAVYsAxpk-agents-were-fine-everything-around-them-broke
published: 2026-11-10
tags:
  - clippings
  - coding-agent
  - ai-agent
  - automation
---

> 本檔補 [[AI-Engineer-Wang-Agents-Were-Fine-Everything-Around-Them-Broke]] 落地時漏抓的官方閱讀頁內容（Slide chapters、Ideas worth remembering）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

## Slide chapters

23 slide and demo groups · Timestamps are approximate.

![Title slide for Joey Wang of Harvey at AIE Code Summit SF 2026. The subtitle asks what breaks when coding agents touch every repository you own.](https://assets.ai.engineer/sites/aiecode2025/sha256/b2ba9f45d26a0f2d2741a602f168302021a0c29f3638e5f176292d771dfc0006.webp)

10,000 agent PRs later, what broke wasn’t the agents 0:14 After 10,000 agent-written pull requests at Harvey, Joey Wang calls the agents “the easy part.” The talk follows what broke around them as they worked across the company’s repositories.

![Spectre reports 10,000+ agent-written pull requests merged across seven app repositories, about 45,000 tasks in October versus 10,000 in May, and about 460 people who used it in October.](https://assets.ai.engineer/sites/aiecode2025/sha256/e9a0871b01dbdade2fc3fb0766068add6f48afa26d018515018e730cd448299e.webp)

More than one task a minute 0:34 Spectre handled about 10,000 tasks in May and about 45,000 in October, when roughly 460 people at Harvey used it. Across its seven app repos, Harvey had merged 10,000+ agent-written PRs.

![Monthly task totals from May through October 2026 are approximately 10k, 15k, 24k, 28k, 29k and 45k. Code is the largest segment each month. The legend also describes data and analytics, triage and monitoring, and creative work.](https://assets.ai.engineer/sites/aiecode2025/sha256/cca64cc1c55c3cf92113db867457782d2d0c43fc83328c36746593a651dfe032.webp)

Not just code 0:53 Spectre went from about 10,000 tasks in May 2026 to about 45,000 in October. Code remained the largest category each month, even as teams used Spectre to answer data questions in Slack, triage incidents and storyboard marketing videos.

![A quotation from Harvey’s April 7, 2026 blog post “Building Spectre” lists durability, shared visibility, retries, cost accounting, multiple providers and collaboration as requirements. Its closing phrase, “the harness becomes the product,” is highlighted.](https://assets.ai.engineer/sites/aiecode2025/sha256/8501808452260436df0465ce12968d2b8a44e5abcf2ddd491fb0f944e515e1b1.webp)

The harness, not the model 1:15 When teams need to see what an agent did, retry failed tasks and track costs across providers, they rely on the software around the model. Harvey describes that shift in Spectre: “the harness becomes the product.”

![Five cards describe scoped tokens, validation, task triggers, shared policy and fair capacity. Beneath them, the slide explains that Claude Code, Codex and Cursor run inside Harvey’s sandboxes and that the surrounding layer Harvey built is what broke.](https://assets.ai.engineer/sites/aiecode2025/sha256/9af85356c5dd891c0f56bc5dfd8a2e32041d04fbe72dc0501a4bfb3d1336d5e6.webp)

Why build, when Claude Code and Cursor exist? 1:46 Harvey runs Claude Code, Codex and Cursor in its own sandboxes. The layer Harvey built around them gives each task a short-lived token and applies the same rules to every agent. That shared layer is what broke.

![Three numbered agenda items read “We stopped competing on writing code,” “We let any agent drive,” and “Then it broke.” A large black H fills the right panel.](https://assets.ai.engineer/sites/aiecode2025/sha256/7a8ba39c8e17d418cd9a11760889776a1287209182723761e497748916d2e69c.webp)

Three stories 2:28 Harvey stopped competing on code generation and built a system that any coding agent could drive. The third story follows what broke in the infrastructure Harvey built around those agents.

![Arrows from Claude Code, Codex, Cursor, ChatGPT Dots, Slack or web, and By hand point to Spectre. All six share one run record, one sandbox, and the same later stages. Notes describe skills and plugins, agents running inside the sandbox, and handing a session to the cloud and back.](https://assets.ai.engineer/sites/aiecode2025/sha256/35141c8b3061311e4388c6b7169c955f96ab0e1c97fbb86333011c01126655d0.webp)

Pick your agent interface 2:43 All six ways to start work lead to Spectre. Whichever interface an engineer chooses, the run has one record, one sandbox and the same later stages. The engineer can move the session from a laptop to the cloud and back.

![Six numbered cards describe event triggers, end-to-end validation with evidence on the pull request, a follow-up loop that fixes CI and keeps up with main, a shared review policy and queue, working-hours reminders, and agents arming auto-merge. The stages apply whichever agent wrote the code.](https://assets.ai.engineer/sites/aiecode2025/sha256/d3eb35baa621db36c08c2ff5b2f9b95427a05ff113c7dd9eef248bb76f094ab8.webp)

Writing the code is step one 3:46 Whichever agent writes the fix, it tests against a real stack and posts evidence on the PR. A follow-up loop fixes CI failures and keeps the PR current with main. Every PR enters one review queue. After approval, the agent arms auto-merge.

![Four in five agent pull requests merged into the team’s backend in October went through the follow-up loop.](https://assets.ai.engineer/sites/aiecode2025/sha256/e8afb978034b3f6f63dfbdcecc22746fb31dae9f9743a62159a36a6d66f1d29a.webp)

4 in 5 4:18 Of the agent-written PRs Harvey merged into its backend in October, 4 in 5 went through the follow-up loop. If a team can build only one stage after writing the code, Joey Wang recommends building that loop.

![Claude Code, Codex, Cursor and ChatGPT Dots point to one Spectre project with a charter, memory, skills, artifacts, role-based sharing and turn history. The speaker recommends the same audit trail, readiness check and validation across agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/eae9fc1df8b126981064e22337386c6e59c89f2034d778fd36073a3c65bc4765.webp)

One project holds what every agent needs 4:52 Four agents share one Spectre project where people write the charter, agents record what they learn, and the team pins skills. Wang’s personal view is that the audit trail, readiness check and validation should be the same across agents.

![Terminal examples show task creation, pull-request follow-up, arming auto-merge and publishing a report. Callouts explain how laptop agents, sandboxes and CI can invoke Spectre.](https://assets.ai.engineer/sites/aiecode2025/sha256/54d6eb65077126b2e3a3989b62750200436ff301dbacd4bfdd515c205118aee4.webp)

If you can click it, an agent can call it 5:32 Laptop and sandbox agents can use Spectre’s CLI to queue a task, keep a pull request current, arm auto-merge and publish a report. CI can use the same CLI to start or cancel tasks.

![Monthly command-line task starts rose from 1 in May 2026 to about 6,500 in October. The web app’s share fell from 40% to 19%. In October, about 1,700 pull requests merged from command-line tasks and 1,200 from web tasks.](https://assets.ai.engineer/sites/aiecode2025/sha256/f28f952ec0b51d501f0520665128ed477c9c4e64dff4ca07f253829ec7763ecc.webp)

Tasks moved out of the web app 5:59 Monthly command-line task starts rose from 1 in May 2026 to about 6,500 in October. The web app’s share of task starts fell from 40% to 19% as other ways of starting tasks grew faster. Web task volume held up.

![Four rows connect Claude Code, Cursor, ChatGPT Dots and an in-house orchestration agent to Spectre. The rows describe delegating work, requesting validation, answering questions and steering tasks. A filled grid represents sandboxes.](https://assets.ai.engineer/sites/aiecode2025/sha256/3ab5e9f9c2597297f17e25828a1d275fff002ae165481701e1948c188b9e234c.webp)

Agents started driving Spectre 6:36 Four agents used Spectre in different ways. Claude Code split one ticket into 10 milestones and handed 9 to Spectre. Each resulting task had its own sandbox for end-to-end validation.

![Submodule initialization takes about 76 seconds and cloning by reference takes about 5 seconds. Each node holds a bare clone, a background job publishes immutable generations, and each task fetches only its branch.](https://assets.ai.engineer/sites/aiecode2025/sha256/e0a9da1571d6f33ff5237d47fc8296f97fb30a03d1ef26ccfaa94fea4a782364.webp)

The slowest step wasn’t the model. It was git. 7:21 Before the agent read a line, Git checkout took about 76 seconds on average. Keeping a bare clone of every repo on each node cut that to about 5 seconds. Each task reuses the local clone and fetches only its branch.

One alert, nine hundred agents 7:39 One bug triggered an alert per workspace. A workflow tagged the agent on each alert, starting about 900 tasks from one channel in roughly four hours. At peak, all 27 nodes were busy. Repeat alerts now join the open investigation.

![One person created about 950 tasks in three hours. A filled grid shows the node pool at its autoscaling limit. About 380 sandboxes were pending, and other users’ tasks waited behind them.](https://assets.ai.engineer/sites/aiecode2025/sha256/75fe2b957355eb6c5bffbf6d5338af134dd5860b4ec3942e51922d575dd319d6.webp)

One person can fill the cluster 8:26 On October 23, one person submitted about 950 tasks in roughly three hours. With no per-person cap on concurrent sandboxes, the cluster hit its node limit. About 380 sandboxes were still pending, and everyone else’s work waited behind them.

Four days later: a fair launch queue 8:58 The queue reserves 40 slots for interactive work. Each person can run 25 tasks at once, or up to 50 when there’s room. In a synthetic 300-task burst, the queue cut concurrency from 240 to 20 and p95 task list latency from 1.7 s to 71 ms.

![Bars show tasks started on each month’s busiest day and the share that finished. On August 14, about 2,000 started and 89% finished. On November 4, about 4,400 started and 94% finished. A side panel lists four platform changes.](https://assets.ai.engineer/sites/aiecode2025/sha256/0f5f8af9bd1de6b33c5eecd2e0ad80344df94fcd88a503a543e84f1c4e0c8483.webp)

The next bursts were bigger, and finished 9:33 On Nov 4, about 4,400 tasks started, more than twice the Aug 14 peak of about 2,000. The share that finished rose from 89% to 94%. The team made several changes, so Wang couldn’t tell which mattered most.

![Pull request volume rose about 60% in one month. Merge waits grew from 15–30 minutes to over an hour, with 80 or more requests queued when the queue was switched off. The replacement workflow rebases each request on main, reruns CI and merges if checks pass.](https://assets.ai.engineer/sites/aiecode2025/sha256/912f20d73748256d01ba3f53adc3e4ea4bb40098d1b3160fb1d5c1c1ad484972.webp)

Merging became the bottleneck 10:06 Harvey saw about 60% more PRs company-wide in one month. Merge waits grew from 15–30 minutes to over an hour. With 80+ PRs waiting, Harvey switched off the queue. Each PR now rebases on main and reruns CI before merging. If main breaks, everyone’s CI breaks too.

![Monthly tasks started by automations rose from about 2,700 in May to 13,000 in October 2026. Alert triage and pull request reviews were the largest October categories. Guardrails included shutdown after five consecutive failures, cost budgets, expiry dates and duplicate-alert suppression.](https://assets.ai.engineer/sites/aiecode2025/sha256/315ac9e20a7145ab9f333568e8c1c60870185452afcee242942cb1e66456ca39.webp)

Agents that start work on their own 10:49 Agents running on a schedule or in response to events started about 2,700 tasks in May 2026 and about 13,000 in October. Alert triage and pull request reviews accounted for about 8,000 of October’s tasks.

![Three cards ask whether every channel could have an always-available agent, whether each pull request could demonstrate that it works before review, and how to merge when agents continually open new requests.](https://assets.ai.engineer/sites/aiecode2025/sha256/30f7b7839b70b587da7e7d4696cf0eaaea77eb190921ee37986456d5eeeafd2f.webp)

What I’m chasing next 11:39 Wang imagines an always-on agent in every Slack channel. How would teams keep up with merging if agents kept opening pull requests? He wants each PR to show it works before review. At the time, only one merge in 20 carried that proof.

![Three recommendations cover owning what happens after code is written, making every action callable by an agent and limiting the work any person, agent or alert can start. The speaker’s personal view is that the lasting work lies in the harness that runs, checks and merges code.](https://assets.ai.engineer/sites/aiecode2025/sha256/4d91438a90202dcb36bbda0fa53c81ead5c743df310bfee2738af5d0004808b8.webp)

What I’d do again 12:14 Joey Wang sees lasting value in the harness that runs, checks and merges code, whichever agent writes it. He’d make every action callable by an agent and cap how much work any one person, agent or alert can start.

![A dark thank-you slide shows the presenter’s role and a professional profile link. A footer says the talk’s figures came from the company’s own repositories and systems.](https://assets.ai.engineer/sites/aiecode2025/sha256/8708228710a4516bb4e66d18e22c60d652eaea25882fb7437b8ea080e3e40fa9.webp)

Thank you 12:47 Joey Wang invites people building similar systems to connect on LinkedIn. He credits Harvey’s own repositories and systems as the source for every number in the talk.

### Ideas worth remembering（標題原檔已有，以下為原檔缺的段落）

- A failed CI check can trigger another repair attempt without waiting for a reviewer. Spectre’s follow-up loop could read the failure and push a fix before the reviewer’s working day began.
