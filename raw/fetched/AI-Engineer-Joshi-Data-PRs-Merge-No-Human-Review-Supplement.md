---
title: "60% of Our Data PRs Now Merge With No Human Review — Chetas Joshi, Robinhood（補漏段落）"
description: Chetas Joshi 演講官方閱讀頁落地時漏抓的段落（Slide chapters、正文章節 2 節），取自 2026-12-24 現行網頁
created: 2026-12-24
updated: 2026-12-24
source: https://www.ai.engineer/talks/MQiojLnK-E0-60-our-data-prs-now-merge-no
published: 2026-11-10
tags:
  - clippings
  - coding-agent
  - ai-agent
  - automation
---

> 本檔補 [[AI-Engineer-Joshi-Data-PRs-Merge-No-Human-Review]] 落地時漏抓的官方閱讀頁內容（Slide chapters、正文章節 2 節）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

## Slide chapters

30 slide and demo groups · Timestamps are approximate.

![Beside the subtitle “Building a Hybrid PR Reviewer Agent,” a schema-change pull request marked “CI passed” leads to the question “Safe to merge?”](https://assets.ai.engineer/sites/aiecode2025/sha256/fc70edc9398480928c0fcc9a5f3351dbbe4f46f31713f4787c006baa683812c2.webp)

Who Reviews the Bots? 0:00 A schema change can pass CI and still break a consumer three teams away. Robinhood’s Chetas Joshi introduces a hybrid PR reviewer to help decide whether a bot’s change is safe to merge.

![Arrows connect an AI coding assistant to a stack of data-pipeline pull requests and then to the Data Platform review team. The requests cover schema changes, pipeline code, configuration changes and data access grants.](https://assets.ai.engineer/sites/aiecode2025/sha256/7d96bc721380216c6b876bc882362ef7216d30a9a7a43036d0d5e6b1b9dffceb.webp)

AI now opens PRs at machine speed 2:01 An AI coding assistant can open a data-pipeline pull request in minutes. At Robinhood, schema changes and data access grants land in the same review queue. When requests pile up, the Data Platform team handles the backlog.

![A grid of incoming AI-opened pull requests points to a box labeled “CI checks,” with the caption “catch real bugs.”](https://assets.ai.engineer/sites/aiecode2025/sha256/d7aa885ec2fc0d30f2276cdd72fc73b1a3debd684e3a2f7c465350ae81e48deb.webp)

Platform context is the bottleneck 2:25 CI checks catch bugs as AI keeps opening pull requests. Deciding whether a change is safe to merge still depends on engineers who know who reads the affected table and how sensitive its data is.

![AI-opened pull requests pass through CI checks and enter a funnel labeled “the queue” before reaching reviewers with platform context. A goal box calls for an AI reviewer that keeps pace with incoming requests.](https://assets.ai.engineer/sites/aiecode2025/sha256/7f7b38d94070958f7d3aa672b39bb867695b35f3fea4ddf87cb8e366b6e3ff9c.webp)

Platform context is the bottleneck 2:50 CI catches bugs, but AI-opened pull requests still queue up for the few reviewers who know who reads a table and how sensitive its data is. The team wants an AI reviewer that can keep pace with incoming requests.

![Scripts check a pull request against the schema registry or data catalog and block it on failure. An agent judges the remaining questions and approves or escalates to a person. A callout links this division of work to lower AI costs.](https://assets.ai.engineer/sites/aiecode2025/sha256/49e9310df3733349460e05a68e61acde6d3e7df43497629338fbb2bf1574f7cc.webp)

Use AI only where proof runs out 4:39 Scripts check a pull request against sources like the schema registry. The agent judges the remaining risks and either approves the request or sends it to a person. Merging requires both passing checks and approval.

![Five connected markers list the reviewer, human boundaries, how it learns, results, and lessons. Below them, the slide assigns fact checks to scripts, judgment to an agent, and protected decisions to people.](https://assets.ai.engineer/sites/aiecode2025/sha256/e504f239b50e0ba5b688f5dc45f2a005cc13345d34c4dffa6d92a3eceecba118.webp)

Roadmap 4:47 Scripts check facts, an agent exercises judgment, and people make the protected decisions. Joshi then traces how the reviewer learns from human feedback, what results the team has seen, and what it learned.

![An ingestion pipeline carries a new column from an upstream table into a data lake table. The same pull request also widens an existing lake table column from int to bigint.](https://assets.ai.engineer/sites/aiecode2025/sha256/8d5d4fb846e9763dffaba3d8024394a9730540433841bc1a839fa68dc93d58fd.webp)

One PR, two schema changes 5:30 The pull request updates the ingestion pipeline to bring a new upstream column into the data lake table. It also widens an existing column in that table from int to bigint so it can hold larger values.

![The pipeline diagram shows a new column arriving in the lake table and an existing column widening from int to bigint. Arrows lead from the lake table to registered consumers recorded in lineage and to a dashed box asking whether anyone else reads the widened column.](https://assets.ai.engineer/sites/aiecode2025/sha256/752c727b0f3cca0b6c98a500f213092d5e5eac9fb81a16de8771196efa1c74d5.webp)

One PR, two schema changes 6:23 The PR brings a new upstream column into the lake table and widens an existing column from int to bigint. The lineage tool lists registered readers of the widened column. Who else might read it?

Layer 1 checks facts in live systems 7:46 Scripts use the schema registry to confirm the new column exists upstream and the data catalog to verify the table’s owner and PII labels. Both checks pass for this PR. If either fails, CI blocks the merge until the issue is fixed.

![A widened column points to two jobs recorded in lineage. Alongside it, a staging test uses mocked data at production volume to check cluster sizing and whether the job meets its freshness target.](https://assets.ai.engineer/sites/aiecode2025/sha256/25b00c91c6044a338adca85f5f4f30dfe5e3f3e858a7234596d67b58a68146d7.webp)

Checking downstream impact and performance 8:49 When a column widens, the script checks only the downstream jobs recorded in lineage. Before merge, a staging run uses mock data at production volume to check cluster sizing and whether the job meets its freshness deadline.

![The diff, PR description and commit messages feed an agent that reads, searches and lists repository files. Two callouts explain that intent cannot dismiss a finding and that Layer 1 handles live checks.](https://assets.ai.engineer/sites/aiecode2025/sha256/dae88669c97e72967165605cebfd143aa94580e372b86498cf702c8161d0cf8d.webp)

The agent starts with intent, then reads the code 10:58 The PR description and commit messages help the agent interpret the diff. It traces the change into pipeline code and access grants across the repo. If the code contradicts the author’s account, the code wins. Layer 1 handles live queries.

![Below the three rule categories, an arrow labeled “code walk” leads from pipeline definitions and access grants in the repository to consumers that lineage never recorded.](https://assets.ai.engineer/sites/aiecode2025/sha256/b5128cd5d2f3479f4b035112a44a1bdcc6ecc4a9ae36b994187636b3635811ea.webp)

The rules cover gaps, not facts scripts prove 11:47 The agent uses different rules for different changes. For schema changes, it searches pipeline definitions and access grants in the repository to find downstream consumers missing from lineage records.

![Solid arrows connect query engines A and B to a lineage tool. Engine C has a dashed red arrow marked “not published.” Each engine must publish its own lineage.](https://assets.ai.engineer/sites/aiecode2025/sha256/f95ceb03f42ebd9ef95d24f08aee41b49bbf4aea22fac2699aa7477cc5ed3936.webp)

Why lineage missed it 13:14 Query engines A and B publish their dependencies to the lineage tool. Engine C’s dashed red arrow marks a dependency it never published, so a downstream job that relies on the table can be missing from the catalog.

![Two panels show what a repository search covers. The agent can inspect pipeline code, access grants and jobs that read the tables. Ad hoc queries and dashboards can use the same tables outside its view.](https://assets.ai.engineer/sites/aiecode2025/sha256/11e4c0f06f362f1aaef52d4977ad6fbd7e2644bc5f9926152b502dce27d39465.webp)

“None found” doesn't mean “none exist” 14:22 The agent searched the repository and found an unregistered job that reads the table. Ad hoc queries and dashboards can read the same table outside the repo, so an empty search result applies only to the places the agent checked.

![The agent comments on specific lines, explains its reasoning and scores the risk. It either approves or escalates to a person. A pull request merges when Layer 1 checks pass and the agent or a human reviewer approves.](https://assets.ai.engineer/sites/aiecode2025/sha256/5006e71d7f6e634258091c46aa4c715cbdb1df2f71ed61e74dd45faa28784c48.webp)

A review ends with a decision 15:04 The agent scores the risk. If it finds no serious risk, it can approve. Otherwise, a human gets the line comments and the agent’s reasoning. The pull request merges when Layer 1 checks pass and either the agent or the human approves.

Update the downstream first, then merge 15:37 The agent flagged an unregistered job that could fail when writing bigint values to an int column. A reviewer confirmed the job ran in production, so the team widened the destination column to bigint before merging the PR.

![Four boxes trace the example from a flagged write-failure risk through confirmation that the downstream job is live. Its target column is widened to bigint first. The final box says the pull request then merges and deployment finishes without incident.](https://assets.ai.engineer/sites/aiecode2025/sha256/0ffb98603fbf495d1d5951c7c17320633fe2c19f5b93e7f6b30c861df7cd1706.webp)

Update the downstream first, then merge 16:35 The agent flagged an unregistered job whose writes could fail. A reviewer confirmed the job ran in production. The team widened its target column to bigint first, then merged the pull request and deployed without incident.

![Two amber cards assign sensitive data grants and changes to the meaning of data to a human reviewer. A green panel says the agent can approve other changes when checks pass and it is confident in its verdict.](https://assets.ai.engineer/sites/aiecode2025/sha256/54ed0c3e526c748110dc5576ea375553e0a1c956c1aaaad84f5de315f6b0e813.webp)

Some calls always stay with a person 17:23 The agent flags grants of access to sensitive data and migrations that change what the data means. A person decides both. The agent can approve other changes when the checks pass and it is confident in its verdict.

![Three cards identify decisions that require a person: grants of access to sensitive data, migrations that change what data means, and verdicts the agent lacks confidence in. The agent sends its risk assessment and reasoning with each case.](https://assets.ai.engineer/sites/aiecode2025/sha256/6cd5f4ac7c91c5e6192d8fa073a3b92078dfc045a1ced79d388280c8110f8790.webp)

Some calls always stay with a person 17:28 Even when checks pass, a person decides who gets sensitive data access, whether a migration should change what the data means, and how to proceed when the agent is unsure. The agent sends its risk assessment and reasoning with each case.

![Four connected boxes show the agent posting a verdict and reason, a person explaining their agreement or disagreement, daily collection of replies, and weekly rule edits by the person on call. An arrow carries the updated rules back to the next review.](https://assets.ai.engineer/sites/aiecode2025/sha256/bcc85823e57190913826357fca08b23fa5eff03ef5551cba1d4cf8f5ea7ba0a2.webp)

Humans teach the rules, by hand 18:21 The agent explains its verdict in a review comment. People reply with why they agree or disagree. Once a week, the person on call reads the replies collected each day and edits the rules the agent uses for its next review.

![A three-box diagram follows a column tagged as personal information from the source database through an ingestion pipeline. The pipeline encrypts the column before writing it to the data lake, where the proposed label is non-sensitive.](https://assets.ai.engineer/sites/aiecode2025/sha256/e029e01aecb68d03b72ce6c77abc05f7422b97226c7b9422e5558613552a192c.webp)

Context can remove a false alarm 18:55 The agent flagged a proposed non-sensitive label because the source column contained personal information. The missing context was where encryption happened: the pipeline encrypted the column before writing it to the data lake.

![The agent flags a proposed non-sensitive label because the source column contains personal information. In this example, a reviewer accepts the label because the pipeline encrypts the column before writing it to the lake. That condition informs future reviews.](https://assets.ai.engineer/sites/aiecode2025/sha256/c1ed492a890c05e1aec2130fff07551caa6c43b11fce34e5205b63f101d46e96.webp)

Context can remove a false alarm 19:41 The agent flagged a “non-sensitive” label because the source column contained PII. A reviewer accepted it because this pipeline encrypts the column before writing to the lake. That specific condition can prevent future false alarms.

Grade misses and false escalations 20:41 A miss lets a bad change ship. A false escalation sends a sound pull request to a human reviewer. Escalating every pull request may avoid misses, but it leaves reviewers with the same workload.

![A matrix compares agent approvals and escalations with whether a PR was fine or bad. Approving a bad PR is a miss. Escalating a fine PR costs reviewer time. The slide reports about 2% misses, mostly from gaps in the rules, and attributes most false escalations to missing context.](https://assets.ai.engineer/sites/aiecode2025/sha256/cbf7648b532075f413be003d5abead278974ef0c4caef95bf6e91d4d25bec09e.webp)

Grade misses and false escalations 20:54 A miss lets a bad PR ship. As of Aug 31, 2026, the miss rate was about 2%, mostly from gaps in the rules. Missing context caused most false escalations, sending sound PRs to human reviewers.

![Retagging columns as personal information moved them from an open copy to a restricted copy. A downstream reader still needed them in the open copy. The new review rule calls for searching the code for those readers before the change merges.](https://assets.ai.engineer/sites/aiecode2025/sha256/b4ada87d0e603e01fc49886a696824d7cb36bf2a43cd336d918000c2f1bbff78.webp)

A miss becomes a new rule 21:51 A privacy retag moved columns from the open copy to a restricted copy, breaking a downstream reader. The new rule tells reviewers to search the code for readers that still use those columns in the open copy before the retag merges.

![Script checks passed for a PR that widened a column from int to bigint. The agent found an unregistered job writing to an int column and escalated. A person confirmed the job was active, and the downstream table was updated before the PR merged.](https://assets.ai.engineer/sites/aiecode2025/sha256/6b79c5db270e83bbca7efb1d635526bde406de2a1ea832f3d7067058ead63558.webp)

The PR in three beats 23:05 The scripts passed a change from int to bigint. The agent traced the code and found an unregistered job that still wrote to an int column. A reviewer confirmed the job was live. The downstream table was fixed before the PR merged.

![As of August 31, 2026, the slide reports about 60% of data pipeline PRs merging without human review, 75% less manual review effort, 132 engineering hours saved per month and 30% fewer incidents tied to those PRs. Sensitive grants, migration intent and low confidence still prompt human review.](https://assets.ai.engineer/sites/aiecode2025/sha256/999f55cadf52de4cf7d685764daf6d5d091d10a776a225ac1d683d0c64ba5092.webp)

Review got lighter, not human-free 24:01 As of August 31, 2026, Joshi reports that about 60% of data pipeline PRs merged without human review. Manual review effort fell roughly 75%, saving about 132 engineering hours a month. Related incidents fell about 30%. People still review sensitive grants, migration intent and low-confidence cases.

![Scripts check live systems while an agent reviews code. They run independently and cannot see each other's results. A bottom callout explains that if either lane cannot finish, review waits for a human because there is no automatic fallback.](https://assets.ai.engineer/sites/aiecode2025/sha256/4314b51cfc0346c4395aafb9340716a357304ccedf622983d925216351c98d23.webp)

Two lanes that can't see each other 25:08 Scripts check live systems while the agent reviews repository files. Neither sees the other's results, and the agent can't run a live check itself. If either side can't finish, the PR waits for a human.

![In the proposed workflow, a classifier considers the whole pull request and decides how to review its files. The agent could call live checks and inspect repository code. A highlighted callout explains that this would give one system a view of the whole request.](https://assets.ai.engineer/sites/aiecode2025/sha256/1491e086e21cfc31bda09f8d41bd44588684eff7fc14fdedfdbc9d2217a4a599.webp)

Proposed: one entry point for the whole PR 25:56 The team proposes giving a classifier every changed file so it can decide which changes to review together or separately. The agent could then call live checks alongside repository tools. The team hasn't built this workflow yet.

![Three takeaways: use scripts first when facts can be verified, have the agent flag sensitive grants, migration intent and low-confidence cases for human judgment, and count false escalations alongside missed issues.](https://assets.ai.engineer/sites/aiecode2025/sha256/f8f515625e08627bd4ec3a02c57f5bfd336ffd99d56a2b335897a466a2c9101c.webp)

Keep proof cheap and judgment accountable 27:44 Joshi recommends using scripts for verifiable facts and having the agent flag sensitive grants, migration intent and low-confidence cases for people to decide. Count unnecessary escalations alongside missed issues to see whether automation actually saves reviewers time.

### The queue forms around the people who know the table（標題原檔已有，以下為原檔缺的段落）

A pull request at Robinhood proposed widening a column from `INTEGER` to `BIGINT`. All four checks passed. One table farther downstream, a job still had to squeeze the value back into an `INTEGER`. The first number big enough to justify the change would break that write.

For Chetas Joshi’s data platform team, a safe merge depended on finding that job and answering a question the code alone couldn’t settle. Was anyone still running it?

### An encrypted column changes the review question

A person can reply to the agent’s comment, agree or disagree, and explain why. The explanation gives the on-call engineer something specific to change. The team collects replies daily. Once a week the on-call engineer reads them and edits the review rules by hand. Those edits shape subsequent reviews without retraining the model. Using an incident-investigation agent to help with the weekly pass was still an idea.

In a separate PR, a source database marked a column as PII. The ingestion pipeline encrypted the column before writing it to the lake, and the author proposed a nonsensitive label for the lake copy. The agent saw a disagreement between the upstream and downstream labels and flagged it. The author pointed to comparable columns in other tables and asked the agent to consider how those columns were classified.

A human reviewer agreed with the author about this column. What happened between the source and the lake mattered to the decision. A future review could check where the pipeline applies encryption and how the team classifies comparable output before escalating a label mismatch. The decision here depended on encryption before this particular write. Encryption alone cannot settle the classification of another dataset.

[18:06](https://www.youtube.com/watch?v=MQiojLnK-E0&t=1086s) [18:09](https://www.youtube.com/watch?v=MQiojLnK-E0&t=1089s)
