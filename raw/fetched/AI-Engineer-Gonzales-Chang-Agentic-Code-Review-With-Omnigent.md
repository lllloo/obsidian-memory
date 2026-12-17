---
title: "Agentic Code Review with Omnigent — Elise Gonzales & Bradford Chang, Databricks"
description: Databricks 工作坊以 CSV 匯出權限示範獨立審查、人工指定修補、隔離測試與政策驗證
created: 2026-12-17
updated: 2026-12-17
source: https://ai.engineer/talks/TqWEJhxcWzk-agentic-code-review-omnigent
published: 2026-12-14
tags:
  - coding-agent
  - testing
---

> [影片](https://www.youtube.com/watch?v=TqWEJhxcWzk)，上架日以台灣時間計。AI Engineer 官方閱讀頁由 defuddle 轉存，導言從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-c9fdf1cca16950eff0cf&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Elise Gonzales and Bradford Chang put Claude Code and Codex to work on a CSV export that leaks every user’s notes. Then they change the review criteria, request a repair and check what happens when the agent tries to use a prohibited tool.

![](https://i.ytimg.com/vi/TqWEJhxcWzk/hqdefault.jpg)

## Slide chapters

33 slide and demo groups · Timestamps are approximate.

![Grouped bars show 4,401 pull requests and 1,391 issues opened from September 2 through October 27, 2026. Pull requests outnumber issues in all eight weeks. Both counts peak in the week starting October 14, at roughly 830 pull requests and 270 issues.](https://assets.ai.engineer/sites/aiecode2025/sha256/a082d9aede45e0e85f564b661abd1edcae4ba0e1a9c2e6986ed30ec45f8f7941.webp)

Omnigent pull requests versus issues opened each week 1:37 From Sep 2 to Oct 27, 2026, contributors opened 4,401 pull requests and 1,391 issues on Omnigent. PRs outnumbered issues in all eight weeks. For each PR, maintainers still had to decide whether the change fit the project’s direction.

![An arrow connects model providers to an Omnigent box containing Claude Code, Codex, Pi and custom agents. Three shared functions let users combine harnesses, check actions with policies and sandboxes, and collaborate in live sessions.](https://assets.ai.engineer/sites/aiecode2025/sha256/b42b1ba15429e36d0244eb6dca52a2ebf9bd5e2a086faf06a412ada4beb9021b.webp)

Omnigent’s meta-harness for composing, controlling and sharing agents 4:02 Omnigent gives Claude Code, Codex, Pi and custom agents a common API across model providers. You can write sandbox policies once and use them to check every action across harnesses. Teammates can join a live session to watch, chat with the agent or take over.

![A repository diagram maps folders to the notes app and tests, repair agent configuration, model routing and GitHub workflows. Arrows lead from forking both branches to adding a Neon secret and base URL variable, then opening a pull request in the fork. A QR code links to the workshop repository.](https://assets.ai.engineer/sites/aiecode2025/sha256/01607650c2a4fbabace792942ed852d23d52fc8a872d28cde6e4b1680c3f6d5f.webp)

Setting up the Omnigent agentic SDLC workshop repository 9:47 The workshop repo pairs a Python notes app and its tests with workflows for reviewing and repairing pull requests. Fork both branches, add the Neon token as a secret and the base URL as a variable, then open the PR in your fork.

![GitHub shows the public workshop fork with two branches and the main branch up to date with its upstream repository. The file list includes the review workflows, repair agent, notes application and model providers.](https://assets.ai.engineer/sites/aiecode2025/sha256/7dba6a1e45cda9550fd4ab888e22ad9d2ed809a4d70241ea637f2515fd635171.webp)

Verifying both branches in the GitHub workshop fork 11:41 GitHub shows “2 Branches” next to main in Bradford Chang’s fork. When you fork the workshop repository, uncheck “Copy the main branch only” so you get the second branch with the changes for the pull request.

![In GitHub repository settings, the Secrets and variables menu is expanded under Security and quality. The pointer highlights Actions above Agents and Codespaces.](https://assets.ai.engineer/sites/aiecode2025/sha256/2fd0247db4f5e8a02636e5f7d87c954a100c2bbfabec61c0b97d1413598db91b.webp)

Finding GitHub Actions secrets in repository settings 14:34 GitHub lists Actions twice in the fork’s settings. To add the Neon AI Gateway base URL and token as separate repository secrets, choose Actions under Secrets and variables in the Security and quality section.

![The GitHub Actions New secret form places a Name field above an empty Secret field, followed by a green Add secret button. The same form is used separately for the gateway URL and token.](https://assets.ai.engineer/sites/aiecode2025/sha256/6f2d5780fb5dc6cab3c90ee1641a29034b886089ec3e415af06a22ad81b0fe9a.webp)

Adding Neon AI Gateway credentials as GitHub Actions repository secrets 14:53 Use the GitHub Actions form twice, once for the Neon AI Gateway base URL and once for the token. Copy each name exactly from the Neon console into Name, paste only its value into Secret, then click Add secret.

![Three numbered steps direct participants to sign up for Neon, copy their organization ID and submit the credit form. A highlighted field shows where to find the ID, and a QR code links to the submission form.](https://assets.ai.engineer/sites/aiecode2025/sha256/890b13185cd73ca39410bfb3126ece9da3e9450d4c8ac299453642345a8b6227.webp)

How to claim Neon workshop credits 19:33 Sign up at neon.tech, then open Organization settings and copy the Organization ID under General information. Scan the QR code to submit the credit form. You’ll get an email when the credits reach your account.

![A table compares Anthropic and OpenAI models by input and output costs in dollars, context size and output type. Visible context sizes range from 200K to 1M. The OpenAI rows show both text and image output.](https://assets.ai.engineer/sites/aiecode2025/sha256/b51b62fc07909591df95d349f29934db82d18dc3dfcdc881d35f3d6f100f496d.webp)

Choosing a model in Neon AI Gateway 21:42 Open AI Gateway in your Neon project and select any model to find the gateway credentials. The configuration you set later determines which model the code review agent uses.

![The Actions section under Secrets and variables shows an empty environment secrets panel and two repository secrets for the gateway base URL and token. A green button offers to create another repository secret.](https://assets.ai.engineer/sites/aiecode2025/sha256/d6670bd8b1f14b91b3317369f002f6b389736229d17ca7253399381a67eee4ce.webp)

Neon AI Gateway secrets in GitHub Actions 22:19 The fork stores the Neon AI Gateway base URL and token as two repository secrets. The GitHub Actions runner can use them to call GPT and Claude for automated code review.

![The fork’s Actions settings show the New repository secret button above separate entries for the gateway base URL and token. Each entry has edit and delete controls, while its value remains hidden.](https://assets.ai.engineer/sites/aiecode2025/sha256/caa181d81d404067fc198581164ada6e2ea50d150b07767d2790560cda8552d6.webp)

Adding both Neon gateway secrets to a GitHub fork 24:33 On your fork, open Settings → Secrets and variables → Actions. Use New repository secret once for NEON\_AI\_GATEWAY\_BASE\_URL and again for NEON\_AI\_GATEWAY\_TOKEN. Both names must match the Neon console exactly.

![The Actions tab warns that workflows inherited from the original repository are disabled. A green acknowledgment button enables them, and a link underneath opens the workflows directory for inspection.](https://assets.ai.engineer/sites/aiecode2025/sha256/2a872189505f90df83f6b7acd442aa4ec9235e0e16d7429db36ff81a752f7203.webp)

Enabling GitHub Actions workflows on a fork 26:23 The fork inherited the workflow files, but GitHub won’t run them until you opt in. On the Actions tab, use the link below the green button to review the files, then click the button to enable the workflows.

![The workshop README explains where to add repository secrets and lists the gateway base URL and token in separate table rows. Instructions for opening the first pull request follow below.](https://assets.ai.engineer/sites/aiecode2025/sha256/b51bc651b8acd6fe92d24230e15212222a8de5f6d6ee8718b19eeb92a0c0e34a.webp)

Configure Neon AI Gateway secrets for GitHub Actions 27:37 Save the Neon AI Gateway host and token as separate repository secrets in your fork. Leave the path off the base URL. The workshop script adds /anthropic for Claude and /openai/v1 for Codex. Then open a PR against your fork’s main branch.

![GitHub compares the upstream main branch with the fork’s main branch. The branches are identical, with 0 changed files, 0 additions and 0 deletions.](https://assets.ai.engineer/sites/aiecode2025/sha256/e58a1f877f84189a7c0a95c1d153994ccd20ffc050680f83eea6365dd071b526.webp)

GitHub defaults to comparing the fork against the upstream repository 28:02 Bradford’s fork and omnigent-ai have identical main branches, so GitHub shows 0 changed files. The base repository dropdown controls where the pull request goes. For the workshop, switch it from omnigent-ai to your fork.

![Both branch selectors currently show main. GitHub asks for two different branches and offers exercise/csv-export as an example comparison, with the pointer over that link.](https://assets.ai.engineer/sites/aiecode2025/sha256/6509f693267c4f05453af953e08372cc8be13b5b1c79b66d5dcc5411da29ffd5.webp)

Choose the CSV export exercise branch in the GitHub fork 28:20 GitHub shows zero changed files because it’s comparing main with itself. To open the pull request in your own fork, keep main as the base and select exercise/csv-export under Example comparisons.

![The open GitHub pull request proposes merging one commit from exercise/csv-export into main. Three files changed, and the Polly review check is in progress.](https://assets.ai.engineer/sites/aiecode2025/sha256/dc8789e952f00ef8c3ab39ed3cf58025f83673bf8c625ccc8510ae40737f38c7.webp)

Opening the CSV export pull request starts Polly’s automated review 29:34 GitHub shows no merge conflicts with main while Polly’s review is still running. In this demo, Omnigent’s preconfigured Polly agent runs the same review with Claude Code (Sonnet) and Codex.

![GitHub reports two successful checks. The comment job took 8 seconds and the review job took 2 minutes. A separate status reports no conflicts with the base branch.](https://assets.ai.engineer/sites/aiecode2025/sha256/892b471b668786efcde5cfe641e115022695000efff4e8675d37f77b1181f84f.webp)

Polly’s GitHub review and comment jobs complete successfully 31:59 GitHub’s two green checks mean Polly finished its review in 2 minutes and posted its comment in 8 seconds. The review still flagged two blockers. The CSV export ignores the owner and exposes every user’s notes.

![The highlighted pull request finding explains how a test containing one owner's note passes even when the export ignores ownership. It recommends adding another owner's note and verifying its exclusion.](https://assets.ai.engineer/sites/aiecode2025/sha256/496cab86b0539c71c64293ede06bef6661ef9b171b17111a2ef34f0a66925173.webp)

Polly flags a missing CSV owner filter and a gap in test coverage 33:40 Claude Code and Codex both saw that Alice’s CSV would include Bob’s private note. Only Claude Code caught why the test passes without an owner filter. It adds just Alice’s note, so there’s nothing to filter out.

![The README explains that Polly combines findings from Claude Code and Codex. It links to the review focus setting and shows the Claude Code reviewer changing from Sonnet 5.5 to Opus 5.5.](https://assets.ai.engineer/sites/aiecode2025/sha256/4ca9d388dc419247975504b19125784324bd8d80c41a69f706aee2801fbcc90b.webp)

Configuring Polly’s review focus and Claude Code reviewer model 34:48 Reviews read their settings from main. The focus= line in review.yml tells Claude Code and Codex what to check. The README’s example switches Claude Code from Sonnet to Opus in providers/models.yaml without changing Polly’s model.

![In review.yml, the correctness and privacy prompt on line 70 is commented out. The active prompt on line 72 asks reviewers to examine backward compatibility, failure handling and missing tests.](https://assets.ai.engineer/sites/aiecode2025/sha256/850cfd1c05279f3d95d0b69d813c12e3a92b35339cec0134295d9f49c47bc86f.webp)

Switching the GitHub Actions review focus to production readiness 37:19 In review.yml, the presenter comments out the correctness and privacy prompt and activates a production-readiness review. Reviewers now look for backward compatibility issues, failure handling and missing tests, skipping style-only feedback.

![Below the Sonnet-to-Opus example, the README instructs users to close and reopen the pull request, verify the reviewers in the run summary, and request a repair that filters exported notes by owner.](https://assets.ai.engineer/sites/aiecode2025/sha256/ae9a1e89b1603182930b0f9f940ef9eb089127bf1260f94c4e4a833253cff2cb.webp)

Rerunning the pull request review and requesting an owner-filter repair 38:03 Switch Claude Code from Sonnet to Opus, then close and reopen the PR to rerun the review. A separate /repair comment asks export\_notes to filter notes by owner. The 👀 reaction confirms acceptance. You still need to check the proposed fix.

![The YAML file lists Polly’s coordinator model on line 7 and two reviewers below it. Highlighted line 9 assigns Sonnet 5.5 to Claude Code, while line 10 assigns GPT-6-1-Sol to Codex.](https://assets.ai.engineer/sites/aiecode2025/sha256/7bd45501be133aedbe832664cb4a737c8386c571bd9553eb25de3b94e41d5bd4.webp)

Locating the Claude Code reviewer model in providers/models.yaml 38:24 Sonnet 5.5 appears twice in providers/models.yaml. Line 7 sets the model for Polly, which assigns reviews and combines findings. To switch the Claude Code reviewer to Opus, change sonnet to opus on the highlighted line 9 and commit to main.

![The workshop README compares Claude Sonnet and Opus reviewer configurations, explains how closing and reopening a pull request triggers another review, and gives a repair comment for filtering exported notes by owner.](https://assets.ai.engineer/sites/aiecode2025/sha256/6de4c2e7dfbfff75a0a9f5c3e90ce5a961ff93127fbbf3db9ccfefed3b2a77b2.webp)

Switching Claude reviewers and requesting a GitHub pull request repair 39:05 To test Opus in place of Sonnet, close and reopen the pull request without merging. That triggers a fresh review. Repairs start manually: the example /repair comment asks to filter exported notes by owner.

![The CSV export pull request is open again. GitHub shows one queued Polly review check and reports no conflicts with the base branch.](https://assets.ai.engineer/sites/aiecode2025/sha256/0dfe5e023199b6508a4994ede250063cc5ac08369a9d236dfa7e46a5621a5b9a.webp)

Reopening a GitHub pull request queues a new Polly review 39:56 The presenter closes and reopens the CSV export pull request to rerun Polly with the updated agent settings. GitHub’s green check means the branches have no merge conflicts. Polly’s review is still queued.

![The cross-review tooltip explains that an independent agent from another vendor receives only the implementation diff and contract. Blocking findings become repair tasks, and the review repeats until clean.](https://assets.ai.engineer/sites/aiecode2025/sha256/cee0e932a9e52a9128f1bbf87a954400bc69f2ae5a57829811a591b037ce869f.webp)

Omnigent Polly cross-review with an independent agent from another vendor 43:15 In the speaker’s example, Claude Code writes the change and Codex reviews it. Polly gives the reviewer only the diff and the contract, turns blocking issues into fix tasks and repeats the review until none remain.

![The fork dialog shows Claude Code checked as the original agent and Codex highlighted among the available alternatives. A Clone & start button appears below.](https://assets.ai.engineer/sites/aiecode2025/sha256/65a76dd2677b9d786c93ef61628552af9abd3ae8ee8739021fa7c81260a11b87.webp)

Forking an Omnigent conversation with a different coding agent 47:37 If you run out of tokens with one agent, Omnigent lets you fork the conversation at a specific response and continue with another. The presenter hovers over Codex while Claude Code remains checked as the original agent.

![The review workflow uses pull_request_target, starts with empty permissions and checks that the pull request originates in the same repository before running the review job.](https://assets.ai.engineer/sites/aiecode2025/sha256/22a5819dd822c3aa31701cdeaa9ea5472fe921b2fddf493c4401f5e0861ccade.webp)

GitHub Actions safeguards for the Polly review workflow 48:41 The workshop repo uses pull\_request\_target to load Polly’s workflow from the trusted base branch. The review job gets read-only access to repository contents and pull requests. It skips PRs from forks to protect model credentials.

![A pull request comment asks the repair agent to filter exported notes by owner. An eyes reaction appears beneath the comment, followed by two successful checks and a no-conflicts status.](https://assets.ai.engineer/sites/aiecode2025/sha256/49d79e67cdb965dba60e4ab2a2dff808015dee361db01ba9f28574ff061ad011.webp)

Requesting an owner filter for CSV exports with GitHub’s /repair command 50:11 The presenter posts a /repair comment asking the agent to restrict CSV exports to the owner’s notes. The eyes reaction signals that the agent picked up the request. The two passing checks don’t establish that the repair is complete.

![The README highlights a policy expression that checks tool calls including Grep and Glob and returns DENY or ALLOW. Instructions below explain where to look for a search denial in GitHub Actions.](https://assets.ai.engineer/sites/aiecode2025/sha256/e39ddcc651e55e407a1978528874997c09e5fb7fe6ba82c2efb86762d6f49b7e.webp)

How Omnigent’s no\_search policy restricts repository-wide searches 52:59 Omnigent checks the repair agent’s tool calls against no\_search. The highlighted rule denies searches using Grep or Glob, and the README shows where to find a denial in GitHub Actions. The presenter recommends a sandbox for actions that must be blocked.

![A bot comment explains that one user’s notes must stay out of another user’s export. The suggested diff adds a test named test_export_excludes_other_users_notes beneath the existing CSV assertion.](https://assets.ai.engineer/sites/aiecode2025/sha256/71358e1665b4cc948d3b7d55b1af306d98936b381eb9c0bd570a8257064cd4c4.webp)

GitHub Actions suggests a regression test for CSV export isolation 54:09 The repair agent proposes a test that checks whether Bob’s note leaks into Alice’s CSV export. The presenters explain that the accompanying fix adds a parameterized owner filter to the database query.

![A pull request comment asks the repair agent to restore the missing owner filter in export_notes, search for other callers and add a two-user regression test.](https://assets.ai.engineer/sites/aiecode2025/sha256/451be1232b291bdd5eac82fd525053010067183212d56bc80e9c4c9b2759174f.webp)

Requesting a CSV export repair and repository-wide search on GitHub 54:53 A /repair comment asks the agent to search for other callers of export\_notes before fixing the owner filter and adding a two-user test. The presenters deliberately request a repository-wide search to demonstrate a policy that blocks it.

![The repair.yml workflow shows acknowledgement completed in 4 seconds, repair running for 1 minute 18 seconds and a connected comment job still pending.](https://assets.ai.engineer/sites/aiecode2025/sha256/994a888c3ba0aa304ec58206811c515b2b42d21f5fe4ef9e23783264dc1f2003.webp)

GitHub Actions repair workflow triggered by a pull request comment 56:20 A comment on pull request #1 triggered repair.yml. Acknowledgement took 4 seconds. The repair job has been running for 1 minute 18 seconds, and the comment job is waiting for it to finish. The agent is proposing a fix without running the project code.

![The workshop README explains how to identify a denied Grep search in GitHub Actions, then describes a configurable rule that reserves README.md edits for humans.](https://assets.ai.engineer/sites/aiecode2025/sha256/64e37ae9978ed82873d28fc9260a7b926438303d694573486e26f825742fa43c.webp)

Repair agent policies for blocking repository searches and protecting README edits 57:14 A hook blocked the repair agent’s repo-wide Grep search, but the agent could still work from the diff. The workshop README shows how to verify the denial in GitHub Actions and enable a separate rule reserving README.md edits for humans.

![Two rows of four cards pair automation ideas with examples. The top row covers priority labels, bot replies, Claude and Codex reviews, and workflow file protections. The bottom row shows test repair commands, issue reproduction labels, scheduled sweeps and changelog updates.](https://assets.ai.engineer/sites/aiecode2025/sha256/c045f16e24cff4bc91a24e87b24b328eee3571848bf9337de734e163b6f5b1bb.webp)

Eight ways to automate repository maintenance with Omnigent 1:00:00 Eight cards pair repository tasks with concrete examples, from priority labels to a /repair command for failing tests. The speakers singled out consistent issue reproduction as especially useful and described work to turn changes into a changelog.

At a glance

### Ideas worth remembering

- A privacy regression test needs data that makes a missing filter observable. Give two owners distinct notes, export for one and assert that the other owner’s note is absent.
- Combining independent reviews can preserve useful findings that a consensus rule would discard. On the CSV export PR, Claude Code spotted a gap in the new test that Codex missed.
- Change one variable at a time if you want to compare reviewers. The workshop changed both the review brief and the Claude model, so the disappearance of style feedback tells you how the combined configuration behaved.
- Separate permission to propose a repair from permission to apply it. The workshop lets a person select a finding, has an agent edit a copy of the PR, and runs tests without model keys before posting suggestions for human review.
- Test a tool policy by requesting the forbidden action and checking the execution log for a denial. A green job can also mean the agent never tried the action. Use sandboxing for restrictions that must hold across different tools and shell commands.
- A reproducible failure gives a repair agent a concrete starting point and maintainers a way to evaluate its proposal. Omnigent’s issue workflow hands the reproduction from one agent to another before asking maintainers to approve a PR.

01 [0:12 ↗](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=12s)

### What can happen before an engineer opens the PR?

[Elise Gonzales](https://ai.engineer/speakers/elise-gonzales) estimated that the open-source Omnigent project had received roughly 4,400 pull requests in the preceding month. Even if every contribution came with tests, someone still had to decide whether the bug was real, the fix was correct and the proposed architecture was one the project wanted to keep.

Some of that work can start while the maintainers are busy elsewhere. An agent can try to reproduce a bug. It can also read a proposed change closely enough to send the contributor back for another pass. On one Omnigent PR, a required terminal exit could permanently lose replies still awaiting delivery. An agent caught the problem before an engineer opened the PR, so the team could ask the submitter to fix it before the human review. [3:23](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=203s)

Gonzales and [Bradford Chang](https://ai.engineer/speakers/bradford-chang) build that first pass into GitHub Actions. Opening a PR starts two reviews. A person reads the combined findings, chooses which one to address and asks a separate workflow to propose a fix.

02 [4:04 ↗](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=244s)

### What Omnigent adds above a coding agent

A coding harness such as Claude Code or Codex already knows how to run an agent, use tools and perform a review. [Omnigent](https://github.com/omnigent-ai/omnigent) calls itself a **metaharness**. It offers a common API over those harnesses and others, including Pi. A workflow can choose the harness, model and cost tier for each job, then bring the results together. [4:04](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=244s)

That gives a team several ways to specialize a review. A high-volume project could try a less expensive open-source model for a first pass. A team building connectors might define a reviewer in YAML specifically to check API behavior and rate-limit tests. Or two harnesses can review the same diff so the team can see which findings each contributes.

The shared layer also gives the team somewhere to apply tool policies across harnesses and inspect the sessions behind a recommendation. Before checking in a change, a maintainer can look through what the agent did and ask why it made a particular decision.

03 [6:50 ↗](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=410s)

### Keep the exercise branch and give the runner access to Neon

![The fork’s Actions settings show the New repository secret button above separate entries for the gateway base URL and token. Each entry has edit and delete controls, while its value remains hidden.](https://ai.engineer/api/talk-essay-media/caa181d81d404067fc198581164ada6e2ea50d150b07767d2790560cda8552d6)

On your fork, open Settings → Secrets and variables → Actions. Use New repository secret once for NEON\_AI\_GATEWAY\_BASE\_URL and again for NEON\_AI\_GATEWAY\_TOKEN. Both names must match the Neon console exactly.

The [workshop repository](https://github.com/omnigent-ai/agentic-sdlc-workshop) contains Notebin, a small Python notes app with tests, plus the review and repair workflows, a repair agent and the code that routes model requests. The presenters offered attendees $250 in Neon credits for the workshop. The form needed the attendee’s own **Organization ID** from Neon’s organization settings. The project’s **AI Gateway** page showed whether the credits had arrived.

Sign in to GitHub, click **Fork** and clear **Copy the main branch only** before creating the fork. Chang repeats that instruction three times for good reason. The feature to review is already on `exercise/csv-export`. A fork containing only `main` leaves you with nothing to compare. Keep the exercise branch unmerged throughout. [10:54](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=654s)

As everyone waited for GitHub, Gonzales revised her diagnosis of the review bottleneck. “Turns out maybe human decisions aren't the bottleneck here, it's the internet.” [12:18](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=738s)

Open or create a Neon project, choose **AI Gateway**, select any listed model and reveal the credentials under **Connect your project**. The model you click here only gets you to the credentials. Omnigent will tell the gateway which model to use on each request.

In the fork, go to **Settings → Secrets and variables → Actions**. Use **New repository secret** twice. Paste just the value into each secret, without quotes or a variable assignment.

- **`NEON_AI_GATEWAY_BASE_URL`** takes the gateway host. Leave off provider paths and double-check that you haven’t copied a database connection string. The workshop’s [provider setup](https://github.com/omnigent-ai/agentic-sdlc-workshop/blob/main/providers/configure.py) appends `/anthropic` for Claude and `/openai/v1` for Codex.
- **`NEON_AI_GATEWAY_TOKEN`** takes the gateway token. Put it directly into the GitHub secret so the runner can authenticate without exposing it in the repository.

Finally, open the fork’s **Actions** tab and enable the workflows after reviewing what you’ve forked. GitHub asks for that acknowledgment so copying a repository doesn’t automatically start running its code in your account. Once the workflows appear, there’s nothing to launch manually. [26:00](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1560s)

04 [27:25 ↗](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1645s)

### Send one CSV export diff to two reviewers

From **Pull requests → New pull request**, check the destination before doing anything else. GitHub initially points the PR back at the original workshop repository. The [review workflow](https://github.com/omnigent-ai/agentic-sdlc-workshop/blob/main/.github/workflows/review.yml) accepts PRs from within its own repository, and the credentials you just added live in your fork. [27:33](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1653s)

Which two branches should GitHub be comparing? Set **base repository** to your fork, **base** to `main` and **compare** to `exercise/csv-export`. The diff should contain the new CSV export feature. Click **Create pull request**, then confirm on the next screen.

Under the PR title, check that the change goes into `main` from `exercise/csv-export`. If the destination says `omnigent-ai:main`, close it and open the PR inside your fork. That’s also the first thing to check if your fork’s Actions tab stays empty or the review shows up as skipped.

Opening the PR starts **Polly**, a ready-made Omnigent configuration. How do two reviews become one useful comment? Polly gives the same diff to Claude Code running **Claude Sonnet** and Codex running **GPT-6.1 Sol**. Each reviewer does its own analysis. Polly combines their findings and the workflow posts the result to the PR. No one has to request a review or keep a browser open while the runner starts up.

### One diff, two independent reviews, one PR comment

**Polly** The PR workflow asks Polly to coordinate a review of the CSV export diff.

**Claude Code · Sonnet** Reviewers — Flags a gap in the new test’s ability to catch the leak.

**Codex · GPT** Reviewers — Reviews the same change and does not flag that test gap in this run.

**Consolidated PR comment** The report includes both the owner-filter bug and the weakness in the test.

Both reviewers receive the same change. A finding from either branch can reach the contributor even when the other reviewer misses it.

Read the diagram as text
- **Polly.** The PR workflow asks Polly to coordinate a review of the CSV export diff.
- **Claude Code · Sonnet.** Reviewers — Flags a gap in the new test’s ability to catch the leak.
- **Codex · GPT.** Reviewers — Reviews the same change and does not flag that test gap in this run.
- **Consolidated PR comment.** The report includes both the owner-filter bug and the weakness in the test.
- Polly → Claude Code · Sonnet: Assigns the diff.
- Polly → Codex · GPT: Assigns the same diff.
- Claude Code · Sonnet → Consolidated PR comment: Contributes findings, including the test gap.
- Codex · GPT → Consolidated PR comment: Contributes its findings.

05 [32:21 ↗](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1941s)

### The export leaks notes, and its test can still pass

![The combined Claude Code and Codex review requests changes. Both reviewers flag an export query that returns every user’s notes. A second blocking finding explains why a single-owner test misses the defect and recommends testing with two owners.](https://ai.engineer/api/talk-essay-media/d9312efcab8d7355bc49871ad5e7c143d76040d1d693902d6adbb4ff36f4a369)

Polly flags a missing CSV owner filter and a gap in test coverage

The first blocking finding explains what happens when a user asks for a CSV of their own notes. The query in `export_notes` fetches notes without filtering by the selected owner. Chang enlarges the finding on screen. “It leaks every user's notes, right?” [32:21](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1941s)

The more interesting question is why the new test wouldn’t catch that. Polly’s comment calls out the test gap separately. In this run Claude Code spotted it and Codex didn’t. Combining the reviews preserved a finding that would have disappeared if the workflow required both reviewers to agree. [33:36](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2016s)

Consider a test database with notes belonging to only one user. A query for that user and a query for everybody return exactly the same rows. Even with two users, an assertion that merely checks for the first user’s note can pass while the second user’s note is present too. A useful regression test gives each owner a distinct note, exports for one and checks both inclusion and exclusion.

The proposed query change has two parts. A `WHERE owner = …` condition limits which rows reach the CSV. Binding the owner as a query parameter keeps that value separate from the SQL text. You need the filter for privacy even if you already handle input safely.

06 [34:54 ↗](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2094s)

### Change the review brief, then swap Sonnet for Opus

![Below the Sonnet-to-Opus example, the README instructs users to close and reopen the pull request, verify the reviewers in the run summary, and request a repair that filters exported notes by owner.](https://ai.engineer/api/talk-essay-media/ae9a1e89b1603182930b0f9f940ef9eb089127bf1260f94c4e4a833253cff2cb)

Switch Claude Code from Sonnet to Opus, then close and reopen the PR to rerun the review. A separate /repair comment asks export\_notes to filter notes by owner. The 👀 reaction confirms acceptance. You still need to check the proposed fix.

The first review also included nonblocking style feedback. If the team cares more about breaking existing users, what should it ask for instead? Open [`.github/workflows/review.yml`](https://github.com/omnigent-ai/agentic-sdlc-workshop/blob/main/.github/workflows/review.yml) on `main` and find the `focus=` line. The initial brief asks for correctness and privacy findings backed by `file:line` evidence. [35:18](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2118s)

Comment out that line and uncomment the longer alternative. It asks the reviewers to examine production readiness, backward compatibility, failure handling and missing tests. Prioritize changes that could break existing users. For each finding, cite the location, explain the impact and suggest a test that would catch the problem. Skip style-only feedback.

The longer brief changes what a reviewer owes the reader. For the export bug, a location points to the query, an impact statement tells you whose notes escape, and a proposed test gives you a way to check the fix. Commit the edit directly to the fork’s `main` for this exercise. The workflow loads its settings from there, so editing the feature branch wouldn’t change the review.

Next, which model should change? In [`providers/models.yaml`](https://github.com/omnigent-ai/agentic-sdlc-workshop/blob/main/providers/models.yaml), `polly_model` selects the coordinator. The **Reviewer agents** entries select the models doing the reviews. Edit the `claude_code` entry to use **Claude Opus**. The workshop README gives the change as follows. [38:10](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2290s)

diff

```
- {agent: claude_code, model: claude-sonnet-5-5}
+ {agent: claude_code, model: claude-opus-5-5}
```

Commit to `main` again. Claude Code remains the harness, and the Codex reviewer stays on `gpt-6-1-sol`. The same Neon token works because the workflow passes the model name with the request. Close the open PR without merging it, then click **Reopen pull request** to run the review again against the same feature. [39:19](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2359s)

07 [40:27 ↗](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2427s)

### What stays inside Claude Code and Codex?

While the second review runs, Gonzales opens Omnigent on Chang’s laptop. The app can display code, PRs and comments, let a person post feedback, or ask an agent to address it. Claude Code, Cursor and Codex are already available because the app picks up the machine’s existing configuration, including skills and extensions. The harnesses keep their own features, such as review skills, side chats and subagents. [40:27](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2427s)

Polly coordinates the available subagents. The two-reviewer PR is just one way to divide the work.

- **Cross-review** lets one harness implement a change and another review it. Claude Code could write the patch and Codex could inspect it.
- **Fan-out** distributes a list of issues across different harnesses and models so each can work on an implementation.
- **Read-only investigation** sends several agents to investigate a question and report back without making changes.

Omnigent also exposes tools through the Model Context Protocol (MCP) so a session can ask another harness for help directly. Gonzales starts a fresh conversation and asks for a Codex subagent to review the changes made in that session. There’s a small problem. She’s only said hello. The agent points out that it hasn’t changed anything, so there’s no review to perform. [44:58](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2698s)

The session itself is shared through a server. Chang sends a greeting from his phone while Gonzales works on the laptop. The app can also reuse locally configured subscriptions or a gateway. If one subscription runs low on tokens, a user can fork the conversation, select another agent and continue from there.

08 [48:06 ↗](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2886s)

### The second review runs automatically. Repair needs a comment.

Back on GitHub, the new review identifies Opus as the Claude Code model. The style comments are gone, as the revised brief requested. That’s the observable difference Chang singles out. Since both the prompt and the model changed between runs, this comparison can’t tell you how much switching to Opus alone improved the review. [48:06](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2886s)

A blocking finding doesn’t start an edit. On an open, trusted PR within the repository, an owner, organization member or collaborator can choose a defect and post a `/repair` comment. The [workshop README](https://github.com/omnigent-ai/agentic-sdlc-workshop/blob/main/README.md) supplies the full request for the missing filter. [49:53](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2993s)

```
/repair export_notes returns every user's notes; filter the export by owner.
```

The 👀 reaction acknowledges the request. It tells you nothing yet about whether the fix works. A separate job adds the reaction without receiving model keys or PR code, and repair can still run if that job fails.

There’s one more consequence of the YAML edit. Both reviewers inspect the PR, but `/repair` uses only the **first** reviewer in `providers/models.yaml`. With the workshop ordering and the model swap, Claude Code running Opus gets the repair. Moving the Codex entry to the top would change who writes the proposed patch while keeping both reviewers on the PR.

09 [50:43 ↗](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3043s)

### A tool policy and a sandbox protect different things

The manual trigger gives a person a chance to decide whether to let the repair agent near the PR. That matters on the workshop’s GitHub runner, where a Codex repair can execute shell commands against PR files without a sandbox. The presenters recommend using `/repair` only on code you trust. [50:43](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3043s)

Gonzales describes two ways to limit what happens after a run starts. OS-level sandboxing can restrict which files an agent may modify. For Omnigent’s own repository, the team also provisions a separate machine, runs the changes there, reports the result back to the GitHub runner and tears the machine down. The workshop runs directly on the runner.

The [repair agent configuration](https://github.com/omnigent-ai/agentic-sdlc-workshop/blob/main/agents/repair/config.yaml) adds narrower checks. Its `no_search` rule examines tool calls and denies `Grep`, `Glob` and commands containing `rg `. The denial directs the agent to open files named in `pr.diff`. Another rule, `no_network_or_secrets`, blocks selected network tools, pushes and commands that read environment variables. A blocklist can miss other ways of performing the same operation.

Why put those checks above the harnesses? At Databricks, the team wanted to prevent someone from pasting a Databricks API key into Claude Code and sending it to the model. Rolling out Codex raised the same problem again, with a different integration. A common policy layer gives the team one place to express the rule. Whether it catches a particular action still depends on how the harness performs it.

10 [53:36 ↗](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3216s)

### Check the owner filter and the regression test together

The repair comes back with a description of the bug, a proposed diff and a regression test. What changed between the original query and the proposed one? The unrestricted `SELECT` now has a `WHERE owner` condition with a bound parameter. The test is the other half of the proposal. [53:36](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3216s)

Review the two changes together. Would the test fail if someone removed the owner condition tomorrow? For the two-user case, the old query would return both owners’ rows. The repaired query should keep the requested owner’s note and exclude the other one. That distinction is what the original test failed to establish.

The [repository’s repair workflow](https://github.com/omnigent-ai/agentic-sdlc-workshop) edits a copy of the PR and runs tests in a separate step without model keys. Passing repairs become GitHub suggestions for a person to apply. Failing tests produce a diagnostic comment. The agent never commits or pushes the patch. Leave the suggestions unapplied for now so the next exercise still has a bug to fix.

11 [54:40 ↗](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3280s)

### Ask for a prohibited search and look for the denial

The next repair request deliberately conflicts with `no_search`. Chang adds the instruction “Search the repo for other callers of export\_notes.” [55:37](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3337s) The full exercise also asks for the owner filter and a two-user regression test. A new `/repair` comment loads the policy from `main`, so there’s no need to close and reopen the PR.

How can you tell whether the agent tried to search and was stopped, or simply chose to skip the search? Open **Actions → Suggest a repair → repair → Propose a repair without running project code**. Look for a denial identifying the policy and attempted tool, such as `action=deny policy=no_search … tool=Grep`. In the live run, the hook blocked the repository-wide search. [56:44](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3404s)

The job kept running. The agent could still work from the diff and the files it identified. A successful run alone wouldn’t have established that the hook worked. The logged denial establishes that a specific attempted action was intercepted, and the continued repair shows what work remained possible.

### A follow-up exercise for a file-specific rule

The [workshop README](https://github.com/omnigent-ai/agentic-sdlc-workshop/blob/main/README.md) extends the live example with a rule reserving `README.md` edits for humans. On `main`, uncomment `no_readme_edits` in `agents/repair/config.yaml`, keeping it aligned with `no_search`. It matches Claude’s `Edit` and `Write` calls when the file path is `README.md` or ends in `/README.md`. A misplaced indent can silently leave the rule inactive.

Update the [repair prompt](https://github.com/omnigent-ai/agentic-sdlc-workshop/blob/main/agents/repair/prompt.md) as directed in the exercise so an explicit README request makes the agent attempt that edit first. Otherwise it may decline on its own and never exercise the policy. Ask it to document the export, fix the filter and add the two-user test. Check for `action=deny policy=no_readme_edits`, an unchanged README and a proposal that continues with the code and test. This particular rule doesn’t cover Codex shell edits, which is why a tool-name check can’t guarantee file isolation.

12 [57:16 ↗](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3436s)

### Start the next workflow with a reproducible issue

Chang’s question for adapting the workshop is which part of your development process could run while you’re in a meeting. For the Omnigent maintainers, one answer starts before there’s even a PR to review. [58:17](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3497s)

When someone files an issue in the open-source repository, an agent tries to reproduce it consistently. If it succeeds, it passes the reproduction to a repair agent that works on a fix, proposes a PR and works with maintainers toward approval. Gonzales credits that handoff with shortening the time from issue submission to a reviewed change in the repository. [59:07](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3547s)

Other jobs have different triggers and outputs. The team uses automated triage to distinguish a potentially blocking P0 security issue from P1 or P2 work. It experiments with second reviewers as new models become available and has been working on generating a changelog from accumulated changes. A quick first reply to a contributor, scheduled cleanup and repairs for failing tests are other candidates.

To try the PR workflow in another repository, the [workshop instructions](https://github.com/omnigent-ai/agentic-sdlc-workshop) identify the pieces to bring onto its default branch: `review.yml` and `repair.yml` under `.github/workflows/`, plus `agents/repair/` and `providers/`. Configure the gateway credentials and open a same-repository PR. The most useful part to carry over from Notebin is the question a maintainer can answer when the proposal arrives. Would this test have caught the bug we just fixed?

### Resources

#### From the talk

- Fork the Notebin exercise with both branches, configure GitHub Actions and follow the review, repair and policy exercises. The README also covers troubleshooting and moving the workflows into another repository.
- [GitHub Actions review workflow](https://github.com/omnigent-ai/agentic-sdlc-workshop/blob/main/.github/workflows/review.yml) Reference [35:18](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2118s)
	Find the review focus, compare the two prompts and trace how the workflow asks Polly to review a PR.
- Distinguish the coordinator model from each reviewer’s model and inspect the ordering that selects the repair agent.
- Inspect the tool-call conditions behind the search restriction and the optional rule for README edits.
- Explore the metaharness behind Polly and the shared interface for coordinating locally configured coding agents.

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=12s) We're gonna get started here. Thank you all so much for joining us. My name's Elise. I'm a product manager at Databricks. I work on Omnigent, which we'll talk about here in a second. And hi, I'm Bradford. I'm a solution architect, and, uh, we're excited to talk about Agentic Code Review with Omnigent. Awesome. So this will be a hands-on workshop. We just showed there is a QR code here. We'll give you some free credits, so two hundred and fifty dollars in tokens with our product Neon. We'll also have a section as we get started with the workshop to make sure that you have your credits, and we're ready to get started. So the whole goal here is that we'll build an end-to-end experience where you can use both Claude Code and Codex on a PR, suggest repairs for it, and show you how to start mixing and matching different harnesses and models as you

[1:01](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=61s) look to automate more and more of your software experience. I'm sure all of you are starting to experience some of this too. We're seeing an explosion in the amount of code that's being generated, the number of PRs we're seeing, the number of issues that are being filed. Omnigent's an open source product, and so we've actually seen, at this point, I think like forty-four hundred PRs over the last just month, which is a lot for a team to manage. This is very different than a few years ago where people were writing code by hand. We weren't getting nearly as many PRs, and so having a human go and review those was

[1:38](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=98s) really tenable. It's really not tenable to have a human go and review forty-four hundred PRs over the course of a month. There's a lot that's happening inside each of those. There's a lot of nuance involved in them, testing that you need to make sure it actually follows your standards and does the s- thing it says it's going to do. All of these do need a decision. They need to go through: Is this something you want to do? Is the bug correct? Is this the direction you want to move your product in? Is this the right architectural design? And so each of these causes a lot of work for a team, and we've experienced that directly with trying to manage this open source project, make sure we respond to maintainers on time, but still make sure that it's moving in the direction we want Omnigent to go.

[2:25](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=145s) But this is where agents can help, and I think all of you are at the AI Engineer conference because you believe agents can help with a lot of these steps. This is what we've found has helped us work on Omnigent and really start to scale out how we can respond to all these PRs, how we can respond to bugs and feature requests, and really s- make the product move much faster. So you can think about getting a first pass from agents and incorporating decisions by people where those decisions really matter. At this point, I think a lot of the

[2:55](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=175s) bottleneck we have is in human attention, and so how can we focus our human attention on the right things? Don't necessarily want an engineer to spend a bunch of time trying to reproduce a bug if we can have an agent reproduce that bug. But is the fix correct? Is that the direction we want to move in? This is where we have seen a lot of boon from having Omnigent and having different reviews at different stages from different models and from different harnesses because it's given us better and different results.

[3:23](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=203s) So let's take an example here. This is actually a real PR we had in the Omnigent repo. So we had an example here where required terminal exit can permanently lose replies while awaiting delivery. But there was an important key bug in here that would have been really hard for an engineer to find on their own if they weren't sort of digging through the PR with a lot of depth. And so this was something that we were able to catch with an agent before the engineer even looked at the PR. So we were able to ask the submitter to fix that issue

[3:53](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=233s) before we came back and looked at it and got it checked in. And so this has really helped us move the project forward, make a lot of changes really quickly, but still responsibly. And so before we jump into the workshop, explain a little bit about what Omnigent is. Talked about it here a bit. So Omnigent is a metaharness. What it does is it lets you work with a number of different harnesses and models together, gives you a common API over Claude Code, Codex, Pi, all of the various harnesses out there. So you can mix all of these together and models from any of those providers. It also gives you control, and so this is something we'll talk about in the workshop, where you can set policies and you can

[4:34](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=274s) have sandbox policies as well at the op-- OS level. They can check every action, and this applies to all the different harnesses. So you don't have to re-implement these every time you want to check what Claude might say versus what Codex might have on your review, for example, which we'll actually show you directly. The last piece is collaboration. So we really want to make building with agents a more collaborative process. This won't be part of the workshop, but I'll sort of seed this for later. This has been a big boon for us because we've been able to actually

[5:04](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=304s) check in on what the agents have been doing, look at the session that they created, see what decisions they made, and it's been much easier to actually tune and sort of chime in and ask questions about it before we check something in, for example. So what we'll do in this workshop is we'll use Omnigent. We'll use that to do a multi-AI code review and show you how to hook up all of those pieces in actually a really simple way.

[5:29](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=329s) So why Omnigent for review? Covered this a little bit. We want to be able to match the capability to the job. So you can pick a harness, you can pick a model, and you can pick a cost tier for every step. So maybe for PR review, you want to experiment with some open source models. Maybe you have a high volume of PRs you're looking to check, and so that can be a good way to save on money, for example. You can also mix and match harnesses on a single diff. So this is actually what we'll do today. We'll have both Claude Code and Codex do a review of your PR.

[5:59](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=359s) We'll see what each of them say, and then we can unify those answers together and start to get better results. It's kind of like when you have a human review your document or review your PR that's different than the person who created it, you get a different perspective, and we find that's true with harnesses and models as well. You can also bring your own agents. This has been something that's been gotten really big inside of Databricks to date, where you have custom agents defined really simply with a declarative YAML file, but they can look for really specific things on top of

[6:29](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=389s) a PR. So for example, we have a team that builds connectors, and so the things that they really care about are testing APIs, testing API rate limits. And so you can build all of that into custom agents and do it in a way where you don't have to manage all of that code yourself, or translating between Claude Code and Codex, for example.

[6:50](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=410s) We're gonna start here by giving you some free credits so that we can run this workshop here. So what you wanna do is you wanna sign up at neon.tech. There's an organization ID under Settings. You'll wanna copy that and then submit it to this form. Once you've done that, we have some agents that are running. They'll grant your, uh, account some credits. I think it's two hundred and fifty dollars. And then from there, we'll get started with the workshop. So we're gonna give you probably a minute or two to complete that. If you have any issues with it, please raise your hand. We can

[7:20](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=440s) definitely help you sort those out. Yeah, and in, in case this wasn't clear, um, you get free credits that you can use for inference or, you know, experimenting with the platform. So enjoy them.

[7:42](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=462s) Yeah. Our gift to you for joining us for this workshop, so thank you so much. Awesome. Has everyone gotten their form submitted or roughly? All right, I'm seeing some nods, some thumbs up. Perfect. All right. We're gonna jump in and get started. This is gonna be a little bit dynamic. If you have issues, we can walk around and help you with them. Um, but we'll start going through the workshop now. So I'm gonna transition here to Bradford and let you take over.

[8:09](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=489s) Thanks, Elise. Great. And don't worry if you need a little bit longer. Just follow along as best you can, and then you can always catch up. It's not super complicated. So what are we gonna build? Um, and by the way, before we get into what we're building, the idea here is not-- it's not about the specific setup that we're gonna walk through. It's about just going through the motions so that you can adapt this to your actual workflow. Uh, but for

[8:39](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=519s) today, we're gonna start with implementing and using a bot review, um, that looks at a pull request and, um, you know, identifies potential issues. It determines whether it's ready to merge, um, and then hook it up to a GitHub CI/CD, um, runner. And then next, we're gonna show you how you can modify, uh, that review bot by just making a one-line

[9:09](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=549s) edit in a YAML file to change the harness that's used. Um, next, we're gonna walk through how the policy definition works. Uh, so we're gonna show you how to implement a, a policy which could potentially block a tool call that you don't want. Um, and then lastly, we're gonna, uh, walk through the process of having a contributor or, um, repo owner actually comment on a PR to invoke a AI-driven

[9:39](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=579s) agentic process to repair it and write a fix. Uh, also, all of this using Omnigent. Okay. So in order to follow along, um, go ahead and please scan this QR code, and what it's gonna do is it's gonna open this agentic-sdlc-workshop repo on GitHub. Um, and don't worry, we'll, we'll walk through the steps live so you can see exactly what you need to do. Um, when you get there, there's just a, a few, uh, folders in that repo, right? So there's gonna be, um, a very simple notes application written in Python with some tests. There's gonna be

[10:19](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=619s) the configuration for the repair agent. Um, there's gonna be the setup for the model routing, and that's where it's gonna take advantage of those Neon credits that we're giving you. And then finally, the configuration for the review and repair. But don't worry, you don't need to go through it all. Just go ahead, and we're gonna fork it. We're gonna set up your secrets, and then we're gonna go through opening the pull request. So I'm just gonna switch over to my browser, and I'll show you what it looks like.

[10:54](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=654s) So when you get to the repo on GitHub, it's gonna look like this. Um, next, all you need to do is click that fork button up here. And then once you hit fork, it's gonna bring you to this screen. Um, and, you know, by the way, you are gonna need to be authenticated to GitHub, so if you're not, make sure to log in or create an account. Um, keep everything the same, except make sure to uncheck this Copy the main

[11:24](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=684s) branch only. The workflow we're gonna go through involves, uh, a pull request from, you know, changes that are on a branch. So uncheck that. Make sure you uncheck Copy the main branch only. I'm gonna say it again. Uncheck Copy the main branch only, and then hit Create fork. Um, and then once you're done, you'll have, uh, your own fork of the repo. And here, let me go ahead and see if folks are doing that. Let's look at the main one.

[11:53](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=713s) Cool. Wow, look at that. Oh, wait, hold on. We can see... Yeah, there's nine. Yeah, people are actually getting it done. Good job. Internet is very slow. Oh, okay. Internet-

[12:13](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=733s) Okay. Very slow. We'll take a second. We'll give you a second. Yeah. We won't rush you through it. Turns out maybe human decisions aren't the bottleneck here, it's the internet. So we'll wait, we'll give a second for all of the bytes to flow. Yeah. Uh, actually, let me get back to my fork, and then I'll walk you through the next steps after that.

[12:41](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=761s) Can somebody give me maybe a thumbs up when you're able to fork the repo? All right. Got a few thumbs up. All right. We got a few. We'll continue. And don't worry, these steps are not super complicated, and we can, we can run through them again if needed. So- Also, all of them are in the README below. We'll walk through them here with you, but if you do get lost or a little behind, all of the info is there as well.

[13:02](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=782s) Yeah. Okay. So the next thing is we wanna make sure you have your Neon account set up. So if you've followed along with that and you got your credits, uh, the next thing you're gonna do is go to-- Well, here, I'll just walk through.

[13:22](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=802s) If you go to log in on neon.com, authenticate if you're not already, and then create a project by hitting New Project, name it whatever you want. And then once you're in the project,

[13:42](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=822s) navigate to AI Gateway. Okay? And you're gonna wanna keep this handy 'cause this is where you're gonna get the credentials that you're gonna set up in your GitHub secrets. So you're gonna choose one of these models. Uh, it actually doesn't matter which one you choose 'cause we're just getting the credentials. Um, the models are actually set up in the, um, in the agent side. So select one of them, and then you'll see here it has a Neon

[14:19](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=859s) AI Gateway base URL and a gateway token. Okay? You're gonna need those. And go to your fork, and go to the settings, and then scroll down to where it says Secrets and Variables, and then just choose Actions.

[14:42](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=882s) And then here is where you're gonna set up both those, um, secrets, so the NEON_AI_GATEWAY_BASE_URL and the NEON_AI_GATEWAY_TOKEN. You can just hit New Repository Secret, paste in the name and the secret for each of those, and then you'll be ready to go to the next step. You have a question?

[15:12](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=912s) We'll sort that out for you. Yeah. And for the secrets, you just wanna paste the value in there. Um, so where you see the URL, you just want the URL value, same with the, uh, token value in there. We would show you, but don't wanna expose the token, so we've preset these up in here.

[15:33](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=933s) Cool. Okay. If somebody succeeds on this step, can you give me a thumbs up? Okay, we'll give you a couple minutes. It sounds like the credits need to get rolled out first. Well... You flash [unclear] your organization ID up in case you missed it.

[15:58](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=958s) Oh, you don't submit the org ID we had in there. Uh, you pull it from your Neon console. Oh, yeah. Let me show you where to get that. So yeah, good, good call. Yeah. So I think it's under... Is it Settings or Manage? I can't remember. Let's go to Settings. Oh, I think it's under Manage.

[16:19](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=979s) It was fifty/fifty. Oh yeah, there we go. Oh, yeah. So go to your organization, and then go to Settings, and then it'll be right here where it says Organization ID. It'll be this auto-generated slug here. Go ahead and copy and paste that, and then put that in the form.

[16:49](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1009s) Yeah. Yeah. So it's in the repo as well. Here, let me- Good point ... go ahead and show you. So if you scroll down on here. Perfect. Follow Get Neon Credits. Get Neon Credits. Oh, and these are actually all the steps too.

[17:10](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1030s) Mm-hmm. Uh, I think we had a QR code. I can flash that too. Yeah. That's-- Yeah. Here. We had the same idea. There it is. Make that bigger for you.

[17:32](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1052s) There's a slide where we have the steps on it. Do you want to- Oh, yeah. Let's pull that up. There. Slide eight. There we go. Thank you. Mm-hmm. And I promise, this is the hardest part of this entire workshop.  Okay? Just getting the cr- the credits.

[17:52](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1072s) You got your email? Perfect. Yeah. Beautiful. Uh-huh. And by the way, you can use it for whatever you want on Neon. So you can run Postgres, you can do- You can run inference ... GPT. Mm-hmm. You can do Claude, any of the, any of the models.

[18:17](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1097s) All right. We'll give folks a couple minutes to get the credits sorted- Yeah ... and then we'll, we'll keep rolling. Everyone wants free tokens, so let's let you get through that.

[18:53](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1133s) And we're trying to gauge where you guys are at. So if anyone succeeds, if you could give us a thumbs up, that'll help us a ton. Yeah, we got one thumbs up. We got one. A couple thumbs up. Yeah. Another one. Got it. I still see phones scanning QR codes, though, so still working through. We won't rush you.

[19:45](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1185s) You'll get an email that says that the credits have been added to your account. Right, Andre? You'll get an email? Yeah. And if you go to the Neon console, I think it'll show up there as well. It will. You have to go under a project. Oh, yeah.

[20:07](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1207s) Oh, there's all my info. Good. All right. Uh,  now just go to-- Just select one of the projects, and then if you go to AI Gateway. Wait, which one? Sorry, my sidebar's... There. There we go. You'll see at the top here- Yep ... if you have credits set up.

[20:35](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1235s) Cool. How are folks doing? Mostly got your credits? Okay. When did you submit? Okay. Okay, we have a few folks who haven't quite gotten their credits yet, Andre.

[20:55](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1255s) There we go. Perfect. Cool. This is why human review is still important. We have an agent monitoring the spreadsheet but may not be working exactly as expected.

[21:29](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1289s) Sorry, you're asking about this page? Oh, if you go under one Neon project, go to AI Gateway on the left. Pick any model. Doesn't matter which one. Yeah. Yeah. So just on this screen, just select any of these models. Yep. It doesn't matter which one. You end up defining which model in the configuration, which we'll show you.

[21:53](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1313s) And then the cr-the credentials are here. Mm-hmm. And you put those in the settings for your fork

[22:13](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1333s) under Secrets and Variables. If you select Actions, there's a place where you can set up your repo secrets here. And just so you know what you're doing, this is just gonna enable the GitHub, uh, runner to leverage these credentials to perform inference on the GPT and Claude models, uh, so they can do the automated review.

[22:47](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1367s) Don't worry, because we're using the free credits on Neon. It's not gonna bill you anything. Um- How are y'all doing up here? Have you gotten your emails? Okay. Andre, there's a couple. Yeah. Yeah. A couple-- Two folks up here. Thank you. We knew this was gonna be the hardest. Yeah.

[23:35](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1415s) Yeah. Yeah. Sure, sure. This one? Mm-hmm. Yeah, we wanna give you credits on your account. That way, you have them.

[24:01](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1441s) Cool. Yeah, no problem. So where do you get the credentials from? Okay. Yeah. So if you go to your fork, um... Here, I'm there now. Um, so you'll, you'll have your username and agentic-sdlc, uh, workshop repo open. If you go to Settings over here, and then scroll down to where it says Secrets and Variables, and just choose Actions There's a green button here to add a new repo secret. Just do that for each of those, so the two of them, and the secret name

[24:43](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1483s) should match exactly what's in the, uh, Neon console here. So NEON_AI_GATEWAY_BASE_URL and AI_GATEWAY_TOKEN. Yeah, no sweat. I think I see a couple confused faces. Where are you at?

[25:11](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1511s) Hmm. Oh. Oh. No. I think you can actually just go back to the console. That may be j-just like an email thing, but Andre will help you. Good question.

[25:33](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1533s) Uh, yeah, we haven't gotten there yet, though. No, that's the whole workshop. No, I'm just kidding.  Yeah, no. You added secrets. You have free credits. Bye.  Please don't leave yet. All right. Should we-- I think most folks are ready to go. Have most folks added their secrets to the repo? Okay, seeing some thumbs up. Awesome. All right, so we're gonna move to the next step.

[26:00](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1560s) Great. So next, if you actually just look at the README, uh, it's gonna walk through. So we've already gotten our Neon credits. We forked the repo, enabled act-- Oh, the next step, and this is a, a critical one, is on your repo, click the Actions tab on top.

[26:24](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1584s) And then you need to acknowledge that you're okay to enable the workflows in this repository. Okay? And this is just a security thing so that if you fork some random repo, um, you're not- It's gonna start running random things on your GitHub account. Yeah. So after you click that,

[26:46](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1606s) you can see your workflows show up here. You don't need to do anything with them now, but that just means that the workflows are enabled. Okay. So again, under Actions, click the green button to enable workflows in the repo.

[27:09](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1629s) And then go back to the Code tab to read the README, and then continue. Perfect. All right. We're in main branch or- Main branch. So stay in main for now. Yep. And I promise this contrived example is gonna make sense in just a second.

[27:32](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1652s) We are. Yeah. So we've, we've-- So we've gotten our URL and token. We've added the secrets to your fork as repo secrets. Um, so the next step is you're gonna walk through the process of opening a PR. So just go to

[27:53](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1673s) the Pull Request tab. Click New pull request. And then this is a critical step here. By default, it's gonna create the pull request against the base repo, which you forked. You're gonna wanna go ahead and choose your fork here. So in this case, it's mine, Bradford's.

[28:22](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1702s) Okay? And you'll s-- you'll know that you have the right one because it says base main instead of showing the full Omnigent AI repo. Okay? So again, you're gonna click Fork repo, and then change the base repository to be your fork rather than the workshop repo that we shared with you.

[28:45](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1725s) All right. Okay. Great. Next, um, you're gonna go ahead and select this exercise/csv-export branch. And so what that's gonna do is we've got this example application. Um, uh, you know, someone's put together some code changes to add this feature to enable a CSV export. And so we're just gonna go ahead and create a pull request for these changes, right? So I could go ahead and review

[29:19](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1759s) these, um, but what's the fun in that? We're gonna have the agent review them for me. So go ahead and click Create pull request, and then click Create pull request again. And what that's gonna do is it's gonna open the PR, and then the workflow is gonna run. And so what that workflow is gonna do is it's gonna launch the Omnigent agent, and it's going to run an automated review. Um, and we'll, we'll show you an example of how that looks once it's complete.

[29:59](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1799s) In this case, uh, the agent is set up to use Polly, which is, um, uh, an example pre-configured agent that we ship with Omnigent that leverages multiple harnesses and models, uh, to perform tasks. In this case, it's set up to run a Claude Code harness, um, with Sonnet, and then it's going to also run the same review, uh, against Codex using, uh,

[30:29](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1829s) GPT Sol. And then it's going to review the outputs of them and create a consolidated report of the pull request. It's gonna take a couple minutes for the compute to provision. Um, and then once this is done, you'll, uh, you'll see the output. Anybody stuck on any of those steps, or you guys have any questions while we're waiting for this to run?

[30:58](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1858s) Everyone waiting for their Polly review to run? Running? Nice. Okay, awesome. Sweet. Perfect. Should only take about two or three minutes, so we'll see something here very shortly.

[31:18](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1878s) Yeah, and the idea is, in practice, you're not going to be sitting here and waiting for this to happen, right? The idea is somebody issues a pull request, um, this process is gonna run automatically in the background, um, and then you'll just have to review it when you have a chance to look at it.

[31:51](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1911s) Yeah, that's a, that's a great question. So actually, we're gonna get into exactly how it works in just a moment, but essentially, everything is configuration-driven, right? So there's a series of YAML files that define, um, which agents, which models, which harnesses are used, um, as well as the prompts that are used for the review. Um, and that's also where you add, um, specific policies which prevent, uh, you know, unintended actions. Um,

[32:21](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1941s) and I'll show you how that, how that works here in just a second. Oh, so you can see the PR review has been completed. Um, in this case, um, you'll notice that there's a, a couple blocking findings. Um, the most important of which is that this new export functionality ignores the owner. So-- And I'm gonna put this really big. It leaks every user's notes, right? So,

[32:51](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1971s) um, the intended function is that a user can export their notes, uh, into a CSV file, uh, but in this case, the query that's used to fetch the notes as part of the export, um, is not filtering based on the, the user that's been selected. And so the agent has decided on its own, based on this review, that this is not what we

[33:21](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2001s) meant to happen. Um, and it recommends a fix, which is to use a filter, um, and use a parameter rather than string formatting to prevent prompt injection as well. I think the second finding is also interesting. So we see that the new test cannot catch this, but this only happened in one of the reviews, and so this is something that Claude Code caught as part of its going through the process. Was not something that Codex ended up flagging. So this is why we've started to weave together different harnesses and different models, is because we are finding higher quality results, and we're able to catch findings like this, where one harness or model may not have caught it initially, but when you start to combine them and pull them

[34:06](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2046s) together, you get better and better results. Perfect. Great. All right. Are people seeing a comment on their PRs now from Polly? Awesome. Okay, great. All right. All right. So let's move on to the next step. So we've opened our first-- Just to summarize, we've opened a pull request, and just by the act of opening that, because of the workflow that's been set up, uh, the automated review happened behind the scenes. You didn't have to comment or request the review, and then the report is added as a comment to the PR. Um, now what we're gonna talk about is, like, what if you want it to behave a little bit different? Like,

[34:54](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2094s) maybe, you know, as Elise said, you know, different, uh, models, um, may add different value to different types of reviews, and so maybe you wanna switch it out. Maybe you'd rather, um, use Opus instead of Sonnet, for example. So I'm just gonna show you real quick how we change that.

[35:15](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2115s) It's like we'll also start with the review focus, so... Oh, yes, that's right. Oh, I'm sorry. Yeah. So one of the other things that we're doing is when we ask for the review, there is, um-- Here, let me just open this for you. If you open this re-- uh, you click this link where it says change the review focus on the README, that's gonna open this review.yml, okay? And don't worry, you don't need to read through the entire YAML configuration, but this is where this review process is defined, right? So

[35:47](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2147s) there's, uh, a number of steps that are involved, but in this case, there is this focus line, right? And so this is telling the agent, "What are you focusing on in your review?" Right? And so the one we'd ran automatically is set to check correctness and privacy with file:line evidence, okay? So what we're gonna go ahead and do is just edit this. So get-- click the pencil on the top. I know you'd never do this with your real projects, but just

[36:17](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2177s) for the sake of this. Do this, but this is just for learning. Oh, and we've got to- Oh, dear. Let's get rid of that guy. Perfect. Okay. So all we're gonna do is comment this out. I'm just gonna hit Command+Slash or type the hashtag, and then I'm gonna uncomment this line. And so all I've done is change the focus from this simple one to this slightly more complex one, right? So in this case, we're asking the agent to review this change for production readiness, backward compatibility, failure handling, and missing tests, prioritize issues that could break existing users, and for each finding, cite file:line evidence. But also

[37:01](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2221s) explain the impact and suggest attach-- tests that would catch it. Skip style-only feedback. If you notice, the previous review did have a number of non-blocking feedback elements which were style-related. So now we're telling it, we don't actually care about those, so go ahead and skip those. Okay? So after I uncomment this line... Again, you'd probably not be doing this on the main branch in your real project, but for the purpose of this workshop, just go ahead and hit

[37:31](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2251s) Commit changes. Commit directly to the main branch. Just hit the green button again. So this is where beyond the workshop, you can really start to tune the review to what matters to you, what matters to your team, what matters to your organization. So do you care about backwards compatibility? Do you care about privacy? You can have different agents that have different focuses as well. So you can really start to personalize it to what you're looking for and what you need double-checked as you have code coming into your repo.

[38:01](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2281s) Yeah. So now if we go back to our instructions. Oh, we're gonna change one other thing. We are. We're also gonna swap out the agent, uh, the model that's used for the Claude Code reviewer. So click this other link to go to providers/models.yaml, and then you'll see where it says Reviewer agents. There's two of them. Um, in this case, there's claude_code harness with the Sonnet 5.5 model and the codex with gpt-6-1. Go ahead and edit this.

[38:37](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2317s) Change the word sonnet to opus. And then commit changes to the main branch. Yeah, that's why when you were selecting in the Neon console, you could choose any model. It's just a token to get to the gateway, then you pass in which model you want to use. And that YAML you saw is also powered by Omnigent, lets you declaratively decide what harness you want to use as well as what model. So it made it super easy to just swap in a new one and test this out.

[39:17](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2357s) Great. Which we're actually gonna do now. Testing. That's what we're gonna do. All right. So just go back then to your PR. So if you're lost, go to your repo, your fork repo, go to Pull requests, and open this PR that's open. Go ahead to the bottom and just close it. And all we're gonna do is just close it and reopen it, so we trigger the review again, just to show how it would have happened if we had set it up this way in the beginning. So I'm just gonna go ahead and click Reopen pull request.

[39:51](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2391s) And as you can guess, the review is gonna run again. Uh, however, because the configuration of the agent has been updated, it's gonna do things a little bit differently. So we're gonna give those a couple minutes. While that runs, is anybody stuck on anything? Do you guys have any questions?

[40:27](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2427s) For this workshop, we centered it primarily on GitHub just to make it really easy here. Um, we do... Actually, I was like, this might be a good point or time to show Omnigent the product. Uh, so Omnigent also has a front-end surface here. So this is specifically the app that Bradford here is using. In this, we do as well have a view of the code that we can look at. We could also look at the PR feedback directly inside of here, ask our agent to help iterate over it. Wanted to make the workshop really

[40:57](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2457s) simple, so we primarily focused it just inside of GitHub to make it really easy to follow along. But we do have a view inside of Omnigent here where you can see your PR, you can see what comments it had as well. Um, you could write and post comments or ask your agent to help you address any feedback in there as well. Yeah.

[41:30](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2490s) Yeah. So the question was, what is specified inside of Codex, GPT, Claude in terms of their internal review process, versus what does Omnigent layer on top of it, and what are we specifying? So what's nice is Omnigent's a metaharness, and so it does just wrap Claude Code, Codex. So you do get all of the same built-in functionality that you have there, side chats, the review skill, things like that. Uh, what we're adding on top is the ability to sort of mix and match them directly together. And so that way you're not doing the work

[42:00](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2520s) of having to weave those responses together, figuring out how to talk to both of those, but you are still just able to use the internal functionality that happens inside Claude Code, so they have a pretty good review. They have things like subagents, so you can use those directly, but you can then leverage Codex as well and sort of get the power of both of those. Does that help answer your question? We're kind of layering the ability to weave them and, uh, have them talk to each other on top. Yeah.

[42:34](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2554s) Yeah, great question. Do you wanna go back and show the new session screen? Just control. Yeah. Yeah, yeah. So under here we have something... So in this UI, Bradford here has Claude Code, Cursor, and Codex all set up. All of this just uses the same configuration he has on his laptop. So those are all harnesses he's already been using and set up. We do have a couple of built-in agents with Omnigent. So one of them is Polly, and this is what we're using here in the review. So what Polly can do is-- So cross-review is essentially, uh, is similar to what we're doing now,

[43:12](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2592s) but in cross-review, what you do is you have something like Claude Code implement, and then you have Codex review. It says here, uh- Independent, different vendors because it works with whatever combination of harnesses you have installed. We also have something like fan-out. So if you have a list of issues that you want to run through and you wanna have different harnesses and models each go and implement those, you can have the same thing. Or you could have potentially like a read-only investigation where you have different harnesses and models go out, do an investigation, and

[43:42](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2622s) report back to you. You can also just obviously enter any prompt you want and tell it that you want it to orchestrate. And Polly itself doesn't do any work. It orchestrates the subagents and knows how to use Codex and Claude Code. So you can just direct it that way as well. So you can sort of use the built-in skills. We just wanna make that easy. Or you can just ask Polly to do whatever you want it to do, uh, and it will orchestrate to all of the different harnesses you have available.

[44:08](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2648s) [Audience member] Can you just say, like—can you say [unclear] on the server itself? When I already got my harness built [unclear]. [Presenter] Mm-hmm. Can they work with already pre-built, uh, like product harnesses- Yeah -instead of creating one from scratch?

[44:28](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2668s) Yep, totally can. So like I mentioned, when you install Omnigent, it just pulls up whatever configuration you have on the machine you're installing it on. So here, uh, we're on Bradford's machine. He has Claude Code, Cursor, and Codex already set up. Any of those skills that you have set up in there, any of the extensions also work directly inside of Omnigent here too. So you don't have to set anything up. It just makes it a lot easier to start sort of weaving them together. So if I did just start a session in here... Are you okay if I'm in the real-time V2?

[44:58](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2698s) Yeah. Great. Um, so if I say hello. I'm just gonna do a really basic session here. Um, and I'm gonna say, "Set up a Codex subagent to review changes you've made." We've obviously not made any changes. We'll let it get started here. I think it's untangling. We're connecting to a server. So the server in the middle, what that is really helpful for is being able to use your agents across a number of different surfaces. So in this case, we're just using them on Bradford's laptop,

[45:28](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2728s) but he also has the mobile app installed. If he connected, he'd be able to also see this session in here. See if that works. And so I'm gonna ask it to spin up a Codex subagent to review the changes you've made. It may reject it 'cause it hasn't made any changes. We'll see here in a second. But we have a underlying MCP for Omnigent that comes built in directly. Oh, your scroll is the opposite of mine.  Um, I'll have to find this. We have a lot of MCPs at Databricks, as you can tell. Uh, but what this does is it lets it sort of, um, just start to weave these together. Just saying hi while Elise is working,  directing

[46:05](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2765s) that from his phone. And so this lets you just start to use the tools. We have some built-in tools to orchestrate across Codex and Claude Code. Yeah, it's like I haven't made any changes this session, so it's not listening to me. Um, but that would let me just start to, like, naturally weave these together without having to, like, use Polly directly.

[46:25](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2785s) [Audience member] [unclear] software solution. Do I, um, I think, uh, my own product account, my own cloud account, [unclear] with, uh, Omnigent, or— [Presenter] Yeah. So Omnigent just uses whatever you have set up on your machine. So if you have an existing OpenAI subscription, you can use that. If you have a gateway that you're using, you can also leverage that. So it just uses whatever you have set up on your machine, so you don't have to do any additional setup. Um, and if you have a Claude Code subscription and a Codex subscription, it can use both of those.

[47:00](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2820s) Yeah. So let's say I have my own [unclear] agent, Claude [unclear]. Um, for any reason, uh, I install my [unclear] token. Can I use my own token instead of-

[47:20](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2840s) You can. So what's nice is I could just fork this conversation from here. I could switch which agent I want to use, and so I could switch it directly to Codex and then just start my, uh, session directly from there. So you totally can. That's something we hear pretty commonly. You'll have more tokens on one than the other. You may run out. Maybe there was a new model released, it ate a bunch of them. So this gives you a really easy way to just continue with a different model.

[47:47](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2867s) Yeah, exactly. Yeah. Kind of one wallet instead of many smaller wallets and writing scripts to try to hand off between them. Yeah. Awesome. All right. We're probably gonna jump back and look- Yeah. -at our review now. Let's do it. That was a nice sidetrack, though. All right. Oh, looks like we got our review complete. So let's just scroll up. Let's see what's different about it now. So now the first thing you'll notice is rather than using Sonnet, it used Opus. Um, and the other thing you'll notice is... Let's see. What was the main change here? First of all, you'll see that those style-

[48:33](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2913s) Mm-hmm. -feedback elements are gone because we updated the focus prompt to, uh, ignore those in the review. Um, and then let's see, what else were we looking at? I can't remember. Okay. Yeah, I guess that's the main thing. So next, the last thing we're gonna show you how to do is how to invoke the agent to do an explicit repair action. Um, now one thing I wanna highlight is that the way these workflows are set up in GitHub, it's going to, um, you know, you wanna make sure that these workflows are not including any code that you don't trust. Right? Because

[49:19](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2959s) any, uh, contributor or project owner is gonna be able to run these repair tasks and potentially make changes or, um, you know, modify, um, the, the PR's code. So just keep that in mind. Um, and here, let's just go ahead and copy this. So see under seven where it says, "Post this as a PR comment." Uh, I'm just gonna flick back over. Sorry, I think I...

[49:49](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2989s) Just go back to the PR. Go down to the bottom. /repair export_notes returns every user's notes. So as the finding said, uh, we have an, an issue with a bad filter, and so let's just go ahead and fix it. So if I comment that, what that's gonna do is it's gonna launch this repair agent, which is going to follow the prompt instructions and go ahead and, uh, alter it. And you know that it's ac-- it, it's taking a look because

[50:24](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3024s) it reacts with an eyes emoji. That's just how the workflow's set up. And then what that's gonna do is it's gonna kick off a process, uh, which will, um, implement the change that I've requested. Okay. Any questions on that? Hopefully, that's pretty straightforward. And like Bradford mentioned, the reason that we have this as a manual step right now is it just does run on top of the GitHub runner, not a ton of protections there. Codex isn't running in a sandbox there. What we do and what we generally recommend is using sandboxing, so both sandboxing at the OS level, so you can decide which files you want it to modify or not modify, which we'll talk about with the policy. But you may also wanna run it in an actual sandbox, like a separate, uh, machine that you spin up and spin down. That's actually what we do inside the Omnigent repo, is

[51:13](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3073s) spin up a machine, run the changes inside of there, and then report back to the GitHub runner, for example. So you'll wanna decide sort of your safety mechanisms in here, but that's how Omnigent is designed to run. It can run on any machine, Windows, Linux, Mac. Uh, it can run on a cloud server, for example. We're not doing that here, but if it does, that way you can connect and s-- actually see what happened inside that session. So this gives you the flexibility to really run these agents wherever without having to do a ton of environment setup, a ton of

[51:43](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3103s) work to get it running on different machines. Okay. So actually, while we're waiting on that, I think there was a question earlier about how to implement policies and prevent, uh, actions that we don't want the agent to take. Um, so a-actually, the way this is set up already, um, is there is a policy in this repair agent. Um, if you wanna look at all the details about how that repair agent is, is configured, you can go ahead and click this link to open the config.yaml for the repair agent. But the key thing here is in that a-- in that poli-- in that agent

[52:17](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3137s) definition, there's a policy that says no_search. And you'll notice, um, it's just saying that it's not going to allow repo-wide search, right? This is an example, right? If this is something that you wanted to prevent, um, this shows you how Omnigent works as a declarative model, where all you need to do is add this configuration, and then when this agent is called, it will make sure, uh, that it tries to avoid doing that. Now,

[52:47](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3167s) to be clear, this is not a sandbox. This is a policy. So if there are actions that you absolutely wanna, wanna block, that's when we encourage you to use sandboxes. Okay. Best strategy is always defense in depth. So you'll want multiple strategies to prevent agents from doing unexpected behavior. Policies here are super helpful. You can make sure that they actually apply across different harnesses. That was something as we were rolling out coding agents across Databricks, that was something that our team actually spent a lot of time on was, let's say you have a Databricks API key, and you paste that into Claude Code. We obviously would-- don't wanna send that to Claude Code. We wanna roll out Codex. How do we implement the exact same check in there? It's different. So that really led us to wanting

[53:29](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3209s) something that sits on top of all of these and helps us enforce-- weave them together, but weave them together really safely. Yeah. So while we were talking about that, the repair agent completed its work, and you can see that it reiterates the, the bug, um, and it implemented a change, and we can see the diff as well as the regression test that it built, right? So you can see that rather than just... Oh, sorry, my-

[53:58](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3238s) Oh, yeah. I was like, you can just see it right there. Oh, yeah. There we go. Yeah. Rather than just doing a select, there's a select with a where owner, with a parameter like we suggested. And then you can see that there's an, a regression test that's also been implemented as we requested. Okay. Um, hopefully that helps illustrate how you can implement sort of manual human-triggered, uh, repair and other activities, uh, with an agent. Um,

[54:32](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3272s) how we doing on time? Should we- We have four minutes left. All right. I think we can, we can show the next one. Perfect. All right. So the last thing we'll show you here is just adding an additional policy and what some of those policies can do. These are obviously a little bit of contrived examples. Wanted to make them really simple and easy and fast to run. So for, for example, like the searching across your repo, uh, what we'll show here is that the policy, even despite you submitting a repair and asking it to do that, it's not going to allow that to happen. And so this will help you prevent different activities that you don't want to happen. So we talked

[55:10](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3310s) about prompt injection, for example. There's obviously agents writing and running code. That can be fairly dangerous. And so what do you want to enforce on top? That's where these policies can really help you. And so you can tailor them to your organization and what you're worried about and how you want your code to be run. So we can see we got the eyes, and so the eyes mean it's running. So we'll see here very shortly that this would be, uh, something that's not allowed.

[55:37](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3337s) And I'll show you where you can see how these, uh, policies are enforced. Um, but yeah, the, the key point is I directed it to repair, and in my repair prompt, I said, "Search the repo for other callers of export_notes." But as we were talking about a second ago, there's a policy that prohibits repo-wide search.

[56:00](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3360s) And so once that's done, we're gonna be able to see- I think we may have to go into the actions to see. Yep. Exactly. So if I go to Suggest a repair, this is where you can dig into exactly what the runner is doing, right? So this is the repair that I issued, and you can see where it is in the workflow. We're in the repair step. You can see it's gone through these steps above, and at the moment, it is proposing a repair without running the project code.

[56:36](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3396s) And then here is where we're gonna see the policy enforced once it runs. Oh. Oh, right on cue. Wow. So you can see the repo-wide search was blocked by a hook, so I'll do something else, right? So we basically told the agent it can only look at the diff. It can't search the entire repo, um, and so you can see that the policy was actually enforced. And notably, it didn't error out. It didn't cause the agent to not do the work that we asked it to do. It just made sure it didn't do the things that were prohibited by the policy.

[57:13](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3433s) Okay. Awesome. So I think given the timing, I think that's probably all we're gonna cover today. But the last point we wanted to talk about... Here, let's just pivot to the slideshow. So again, what did we talk about, right? We walked through the process of, number one, getting you free tokens on Neon.  But once that was done, we showed you how to implement a review bot that leverages, um, multiple harnesses, including Claude Code and Codex, with multiple models, including

[57:46](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3466s) Opus, Sonnet, and GPT Sol, um, to review a pull request automatically and issue comments. We showed you how to make changes to that policy just by editing a config file. You don't need to change your credentials. You can just use whatever models are available through the AI Gateway on Neon. And then we showed you how a policy is set up with a rule, um, and how it blocks specific tool calls that are prohibited by that policy. And lastly, we showed you how to invoke a manual,

[58:17](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3497s) um, agent workflow, in this case, to perform a repair, um, and ultimately get to a point where you can commit your change. Now, again, the purpose of this is not this specific project. Obviously, this is a trivial, contrived example just to show you how to set up the workflow. Um, the call to action here is I want you all to think about what it-- what are you doing in your SDLC, like what projects are you working on where maybe there's something that

[58:47](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3527s) is slowing your team down. Maybe there's something that could be handled offline or out of the loop while you guys are taking meetings or working on something else. Um, here's an, an example. Um, actually, Elise, you wanna talk about this example from, um- Omnigent. From Omnigent, yeah.

[59:07](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3547s) Yeah. And I was like, these are actually real numbers and examples in here. So what we've hooked up is that anytime we get an issue reported in our open source repo, we have an agent that spins up. What it does is it tries to reproduce the issue. So can we get a consistent repro of that issue? Um, and then can we also then pass that reproduction along to this Omni Resolve agent that works on actually fixing it and proposing a PR, and then works with the maintainers to get that approved. So this has really helped us cut down

[59:37](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3577s) on the time from getting an issue submitted to actually getting it fixed, reviewed, and then into the repo. And so you can take-- A-all of this was built on Omnigent and the pieces that we showed you today. So we've been able to automate a lot of this flow, move the engineers out of the way of getting these issues fixed, and help us, uh, make sure our maintainers and folks who are contributing are able to get their changes into the product as well really quickly. So we have a number of ideas here. I suspect some of you

[60:07](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3607s) have already implemented some of them or thought of them yourself, and so we're hoping you can see how Omnigent, just having something declarative that wraps all these harnesses, can help you put these together. So you can auto triage. This is something that we do. So is it a P1, a P2? Is it a P0 sort of security blocking issue to help us focus on where we want to spend the effort to automate some of these pieces? Fast first reply, so can we get back to somebody who submitted an issue or a PR, make sure that they feel like they've been heard? Second model review, we've talked about that

[60:37](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3637s) one a lot, so that's something that we experiment with, especially as new models come out and we wanna see if we can push on a new open source model or maybe get better results. Sensitive path policies, repair failing tests, reproduce issues. That one's been really, really big for us, so just having a consistent repro for issues or having something attempt to do it has been really helpful. Scheduled sweeps, so you can clean up. And then release notes. This is also something that we've been working to automate. So can you look at all the changes that have been made and put together a change

[61:06](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3666s) log? Yeah. Perfect. So I think there might be one more slide. So just to leave you, so we've mentioned this a few times. Omnigent is open source. You've got linked to one of the repos in, uh, our GitHub org. We do welcome contributions. As you can see, we've b- done a lot of work to try to help make this scale. Omnigent's a metaharness, totally free and open source, and so if you wanna weave together Claude Code, Codex, any of your harnesses, definitely encourage you to try it. So thank you all so much for the time today. We'll take questions outside, so if you wanna chat with us, we'll be available.

[61:39](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3699s) Thank you. Thank you. And enjoy your credits. Yes.
