---
title: "Your Team's Agents Are All Shipping to the Same Code at Once — Patrick Debois（補漏段落）"
description: Patrick Debois 演講官方閱讀頁落地時漏抓的段落（Slide chapters），取自 2026-12-24 現行網頁
created: 2026-12-24
updated: 2026-12-24
source: https://ai.engineer/talks/fTUinMqA1XQ-your-teams-agents-are-all-shipping-same
published: 2026-11-10
tags:
  - clippings
  - coding-agent
  - ai-agent
---

> 本檔補 [[AI-Engineer-Debois-Agents-Shipping-to-Same-Code]] 落地時漏抓的官方閱讀頁內容（Slide chapters）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

## Slide chapters

32 slide and demo groups · Timestamps are approximate.

![Three pull requests build and test in parallel, then queue to merge into main one change at a time before deployment.](https://assets.ai.engineer/sites/aiecode2025/sha256/9899339aee445b5553a5ca5a2c8994841d25eaf56f68afccedeef3761ea09225.webp)

Continuous delivery gave us the pipeline 0:00 The pipeline builds and tests three pull requests in parallel. At the merge step, your change enters main while the other two wait. Deployment follows from main.

![A terminal illustration lists three agents in separate Git worktrees. One person tracks each agent's intent, manages the merge queue and resolves conflicts.](https://assets.ai.engineer/sites/aiecode2025/sha256/cc0635645032fc1987554717c5c756776dde6c527b35a871f849b6af171da6f0.webp)

The solo factory 0:34 Three agents work in separate Git worktrees on the billing API, the auth UI and search. One developer keeps track of each agent’s intent, decides what merges next and fixes the occasional conflict.

![Three cards show one person working with their agents, people exchanging skills and playbooks while working separately, and people collaborating on a running task.](https://assets.ai.engineer/sites/aiecode2025/sha256/6df4b91b659da4e3b674c06be2f58f1e598439cf5103405c471313fe96b14f5c.webp)

Single-player, shared, multiplayer 1:03 In single-player work, one person directs their agents. Teammates can exchange skills and playbooks while each still works alone. Multiplayer begins when they work together on the same running task.

![On the left, five colored paths converge on one main branch. On the right, four people connect to one board to plan, steer, review and hand off agent work.](https://assets.ai.engineer/sites/aiecode2025/sha256/6b9cd7d48df904e6edb7fece78c741b9abc9d70c362b73a1aa9668f2d364e984.webp)

Agents work together. People work with them. 1:35 Five agent paths converge on one main branch. Four people share a task board where they plan, steer, review and hand off the work their agents are running.

![A factory sends a widening stream of colored changes toward one main branch and one person. The slide reports an increase at Anthropic from 2,500 to over 30,000 merged changes per day between May and September 2026.](https://assets.ai.engineer/sites/aiecode2025/sha256/7430bbf759bf801c93ce10fdd9ee286783d8117e7779a7fb90e36e3b44a98408.webp)

Factory on. Here comes the firehose. 1:56 Anthropic went from 2,500 merged changes a day in May 2026 to 30,000+ in September. The diagram shows where that pace can expose a bottleneck: a widening stream of changes reaches one main branch and one person.

![Two agents edit the same lines, and the failed merge goes back to a person. A second diagram shows three agents trying to port one backend to different targets.](https://assets.ai.engineer/sites/aiecode2025/sha256/a23ac43c63729c217961c0c6c5bc477270b34dd703a7f2464a08f8b8db95f95a.webp)

Resolving merge conflicts all day 2:19 Two agents edit the same lines in invoice.ts, leaving a person to resolve the merge. In an Anthropic lab experiment, three agents try to port one backend to different targets. One agent’s change can undo another’s.

![As three pull requests land in succession, the fourth rebases three times. A loop shows each rebase sending work through CI again before it reaches the main branch.](https://assets.ai.engineer/sites/aiecode2025/sha256/24959900d91d6b363af12129badc59ab375156da6258422e210f36dd70b2f6d6.webp)

Rebase, rerun CI, repeat 2:41 Each time a pull request lands on main, the remaining PRs rebase and rerun CI together. As the first three land, the fourth rebases three times. Those repeated full runs slow CI and make releases take longer.

![From week 1 to week 12, stacked bars for feature tickets, agent incidents, and factory upkeep grow above a dashed line marking one person’s review capacity.](https://assets.ai.engineer/sites/aiecode2025/sha256/32cf32a0167b28c03f7737686a116508288be1225a74d800374113436b931624.webp)

The PR queue only grows 3:07 Feature tickets, agent incidents and upkeep all compete for one reviewer’s time. From week 1 to week 12, the stack rises above the dashed line marking that person’s capacity. The shaded work waits for approval.

![Under pipeline delivery, “exception” is crossed out. An arrow points to “routine” under concurrent delivery. The slide urges designing for conflict when people and agents share one main branch and one board.](https://assets.ai.engineer/sites/aiecode2025/sha256/2bbd0c5b2272cc8c806311738b474a3e1ec986a53d48bca24588bd6040a6bb1c.webp)

Conflict becomes routine in concurrent delivery 3:29 Pipeline delivery treats conflict as an exception. When people and agents share one main branch and one board, Debois argues that teams should build conflict handling into their everyday workflow.

![Six linked panels move from an epic through modules, an import graph, a file, a function, and a keystroke. The first three show how a planner divides work for approval. The last three show how agents coordinate edits.](https://assets.ai.engineer/sites/aiecode2025/sha256/20a58de332af8a1d121db4416f17641e645f08c97eab2c53eac603c61926c34e.webp)

Agents split the work so nothing needs untangling 3:48 A planner splits the work by path or module, and you approve the split. Within a module, agents can lock a file or merge simultaneous keystrokes. Debois reserves function-level splits for files several agents need to edit.

![One agent claims a task first, and a second moves on. A shared board lists the paths people and agents plan to edit and flags two agents claiming the same path before coding begins.](https://assets.ai.engineer/sites/aiecode2025/sha256/6293410728acbeafff634441a1690428be74555ed121127abd33a8dd0a29f141.webp)

Claim the work before anyone writes it 4:43 A1 claims task #42 first, so A3 moves on. Different tasks can still touch the same files: people and agents post the paths they plan to edit, and the shared board flags A3’s overlap with A1 on billing/api before either writes code.

A Git branch forks code. An agent forks a view of reality. 5:16 Each agent starts from a machine snapshot, calls replayable copies of external APIs, and creates test records on its own database branch. Its scratchpad stays private. Changes to the shared AGENTS.md go through pull request review.

![Five panels show an agent waiting, starting over, rejoining the queue, repairing its plan or renegotiating scope. The last two are highlighted as ways to preserve work.](https://assets.ai.engineer/sites/aiecode2025/sha256/cd2592be7adf67aec35492cee529b5fdcd5856306f72d359234cddb2d6d6bc01.webp)

When two agents collide, they replan instead of stalling 5:55 Waiting or re-queuing costs B time; retrying discards its work. B can keep that work if the runtime flags the conflict and B revises its plan, or if A and B agree on who takes which part.

![Two agents edit nearby functions in one file. Six panels illustrate manual resolution, rerunning after the first change lands, merging by function, agent resolution, live editing and early conflict warnings.](https://assets.ai.engineer/sites/aiecode2025/sha256/6652e7ac248a90041437075926ab6882d4b30ced716ca95bda50089c716d42c0.webp)

On a conflict, the agent reruns, so nobody hand-merges 6:27 Agent A edits total(). Two lines below, B edits format(). If the edits conflict, the default is to land A’s change and rerun B on the updated main. For frequently edited files, merging by function can keep both edits.

![Agent A changes a total from dollars to cents while agent B’s invoice page still assumes dollars. Their changes merge cleanly and tests pass, yet the invoice is 100 times too large. The lower diagram records B’s dependency, checks it at merge and reruns B.](https://assets.ai.engineer/sites/aiecode2025/sha256/7a19b2b1d84f1bae292acc08afc135fae6bbf54a71611694a7de658eb7d018be.webp)

Agents check merges for intent, not just conflicts 7:19 Agent A changes total() to return cents. Agent B’s invoice still treats it as dollars. Both tests pass, yet $1,299 becomes $129,900. Recording B’s assumption lets a merge check catch the change and rerun B on the new main.

Merge trains test in parallel, so main keeps moving 8:18 The queue tests A, A+B and A+C in parallel. When A+B fails, A and C can land without waiting for B. B’s agent retries on the updated main, while the release train batches the merged changes for a separate deploy gate.

![A stack places concurrent coding agents above tools for source control, CI, review, merging and tickets. Below, it asks whether factories could coordinate changes. Four quotation cards discuss source control and CI, Git hosting, pull requests and issue tracking.](https://assets.ai.engineer/sites/aiecode2025/sha256/b55aabb5e34fe53b04af3dff45015606ff6ec323efa0c6af01e22056bdade957.webp)

A new infra layer is growing under the agents 9:04 Many agents can write code at once, but their merges still compete to update the same Git reference. Debois sees tools for testing, reviewing and merging those changes taking shape. Could software factories coordinate them?

![The word “board” is highlighted in lime above a prompt to follow who starts shared work, who joins, who decides, who reviews and who is told.](https://assets.ai.engineer/sites/aiecode2025/sha256/c22c65c21587932b7aa01c4f37c3d10f6cf71b26622f3fd7b6113953eb0f84ad.webp)

One board. 9:38 Most work can run solo. When a task needs several people, one shared board lets the team see which changes are coming, who’s doing the work, and who needs to decide, review, or hear about it.

![Six agent timelines converge on one person. Short solid blocks mark work, and long striped stretches mark time spent waiting for a person.](https://assets.ai.engineer/sites/aiecode2025/sha256/9a26b72aee2fc16ff8649fb31efaf98883cb0468d9915e09ca8233ffcf9ab9e7.webp)

Your agents need your attention, all the time 10:06 Six agents work in parallel, yet each one’s short bursts of work give way to long waits for the same person. Anthropic puts that waiting time at about 80% of interactive session time.

![An arrow links a billing chat to an export ticket. The ticket records two decisions from the chat: deliver CSV first and PDF later, and include refunds.](https://assets.ai.engineer/sites/aiecode2025/sha256/0a315405249d9c24c62d62e5c789f63e617d0d905825aae59df05b28b6a8d0d6.webp)

The agent joins the chat. The state lands on the ticket. 10:21 Raj tags the billing agent in the team’s chat. It opens BIL-142 and records Ana’s requirement to include refunds alongside Raj’s decision to ship CSV first and PDF later. Three questions remain before the plan and checks.

The agent asks three questions, so every agent builds to one target 11:01 Ana answers the agent’s three questions once. Ticket BIL-142 turns her answers into checks every agent can use: the CSV must include the columns finance needs, cover only the last 90 days and show refunds as negative rows.

![Three cards show a ticket waiting weeks for an engineer, a quickly built prototype that engineering declines, and a shared workflow that keeps the person with the problem involved alongside engineering.](https://assets.ai.engineer/sites/aiecode2025/sha256/28854f9c783c0e0e5785964b977d41c4fe31a8d8309abda5cc98bcff0534e60c.webp)

Anyone with the problem can jump in and build 11:33 Tickets could wait weeks for an engineer, while vibe coding could produce a quick prototype engineering wouldn’t accept. A shared workflow lets the person with the problem build alongside engineering from the start.

![A list shows how agents handle settled, low-risk and routine questions. Beside it, a finance decision card highlights the origin-country option for a refund VAT question. The ticket resumes with that answer.](https://assets.ai.engineer/sites/aiecode2025/sha256/bd21d71a4d33efeb9c9c0a875c497329dca6522c554ee7f3b4dc42955cd6ad91.webp)

Only real decisions reach a person, as options to pick from 12:51 The agent looks up past decisions, acts when mistakes cost little, and batches routine questions daily. For BIL-142, it gives Ana in Finance a choice of VAT rules for refunds. She picks the recommended origin country, and work resumes.

![An arrow leads from Ana to a team ledger that records completed work, her refund decision, a blocker and the next task. A second arrow shows that each new agent reads the ledger first.](https://assets.ai.engineer/sites/aiecode2025/sha256/e3ccfd58b098606b50fc05854e6deb6a1cf87d53255bbf76240d04d6c5b8ab09.webp)

Every decision goes into the team’s ledger 14:35 Ana chooses the origin country for refund VAT. The team appends her answer and name to the ledger in one line. Each new agent reads it before starting work. The team turns the decision into a skill only if it recurs.

![After testing and outcome verification, low-risk changes ship, medium-risk changes get a canary rollout, high-risk changes receive more checks, and critical changes require a person’s approval. A side panel lists rollback measures.](https://assets.ai.engineer/sites/aiecode2025/sha256/26e9d409e87ef2b25eef6a35559b1163f4ed945d454a75d61bcd40bfb257bdf8.webp)

Spend people’s review where the risk is 15:04 After tests and outcome checks, low-risk edits ship. For BIL-142, the endpoint gets a limited rollout; refund rows get extra checks. Only critical changes, such as payment flows, wait for human approval.

![Arrows connect a reader agent to five audiences. Engineers see an API change, support learns how refunds affect totals, sales sees which exports are available, marketing gets the delivery timeline, and the requester gets confirmation and an invitation to reply.](https://assets.ai.engineer/sites/aiecode2025/sha256/7ab89f6bb108d7771ac9019b1c0bd8cf161cb3f5cccade95766bc7898d4c0495.webp)

Update every person’s context, in their own words 18:01 A reader agent turns the same billing change into five updates tailored to each audience. Support learns why refunds can change invoice totals, sales knows which exports to promise, and Ana gets confirmation that BIL-142 shipped and an invitation to flag problems.

![A registry lists versioned skills and their owners. People join when a skill is missing, a change affects another team’s commitment, or critical work needs sign-off. A return arrow shows how recurring answers become tested skills with owners.](https://assets.ai.engineer/sites/aiecode2025/sha256/c183d7343b2cd55d79a352c97f5e33c5242f426764bd85fca0ecbf97524fa53f.webp)

Skills for the routine. People for the exceptions. 18:54 One person and their agent can ship routine work using the team’s skills. People step in when no skill fits, another team’s commitment changes, or critical work needs sign-off. Recurring answers become tested skills with owners.

![Two panels distinguish work on a single product change from work on shared skills, review policy, evaluations and workflows. Arrows trace a personal prompt becoming a team rule and ask who can promote it, who maintains it and how others can object.](https://assets.ai.engineer/sites/aiecode2025/sha256/9750ac9f321707cbc848cd294fdf1c8c434a6f5ccf5892abb3b9aa86febb7ec4.webp)

Some of the team now builds the factory, not the product 19:19 A prompt that works for one developer can become a rule every agent follows. The team needs to decide who can promote it, who maintains it and how others can object, then give the platform team a budget for that work.

![The left column traces concurrent code changes from splitting work through verification on one main branch. The right column traces shared decisions from starting work through review and communication. An owner decides and a ledger records the decision.](https://assets.ai.engineer/sites/aiecode2025/sha256/c504dac95138b16d4aeac546c5ce17bf21c62f10aac08f2d5ee2144253344e3e.webp)

One main for the agents. One board for the people. 20:00 Agents isolate, adapt and verify parallel changes as they converge on one main branch. People use a shared board to steer the same work, with an owner making each decision and a ledger recording it.

![Personal-agent examples appear on the left. The right column imagines an agent answering a review request, accepting risk in a teammate’s name and negotiating a handoff with another agent. A quotation below highlights waiting for approval.](https://assets.ai.engineer/sites/aiecode2025/sha256/021898995636fc5aff781a4039355bfb51c924a65d92a1ad7dc18e7d9b4902a5.webp)

Next: your agent shows up as you 20:21 Debois imagines a personal agent answering review requests, accepting risk in your name and negotiating handoffs with another agent. That raises a question for the team about which decisions still need your approval.

![The slide assigns locking, merge queuing and memory to the factory and judgment to the person. In the diagram, a person labeled “you” connects a board to three highlighted paths that converge on main.](https://assets.ai.engineer/sites/aiecode2025/sha256/93587695c2e30a2458f225e7e7d9ce1878b95c8562273b5f2e4ef40b347bcf9b.webp)

Brace yourself. 20:52 Three highlighted paths connect one person on the board to the same main branch. As the software factory takes over locking, queuing merges and keeping track of past work, the person’s role shifts to exercising judgment.

![Viewers are invited to try a software factory on real work and notice where they intervene and what they need to trust. Beside a QR code, three rows point to the factory, a feedback channel for the slides and the research sources.](https://assets.ai.engineer/sites/aiecode2025/sha256/dbd4d9f5450d699da6bc2a1abc5cbca3394a814c9de9c27fc3a446ca79a09a39.webp)

Thank you. 21:58 Debois suggests trying a software factory on real work and tracking where you still intervene and what you have to trust. He points viewers to Tessl Factory, offers the slides in exchange for feedback and shares the research behind the talk.
