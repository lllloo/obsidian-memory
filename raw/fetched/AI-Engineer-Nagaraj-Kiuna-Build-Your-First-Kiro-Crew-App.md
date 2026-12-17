---
title: "Build Your First Kiro Crew App — Arundeep Nagaraj & Dan Kiuna, AWS"
description: 以一百筆模擬 issue 建立 Backlog Factory，從分類與重現到修復、獨立審查及人工合併
created: 2026-12-17
updated: 2026-12-17
source: https://ai.engineer/talks/5jxA7FRxFso-build-your-first-kiro-crew-app
published: 2026-12-16
tags:
  - coding-agent
  - automation
---

> [影片](https://www.youtube.com/watch?v=5jxA7FRxFso)，上架日以台灣時間計。AI Engineer 官方閱讀頁由 defuddle 轉存，略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-4c5694cb818d60ee46b1&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/5jxA7FRxFso/hqdefault.jpg)

## Slide chapters

32 slide and demo groups · Timestamps are approximate.

![The 4:30–5:30 PM workshop allocates about 10 minutes to introductions, 5 minutes to installation and sign-in, 40 minutes to three successive labs, and 5 minutes to wrap-up and Q&A. The labs are highlighted.](https://assets.ai.engineer/sites/aiecode2025/sha256/5d4740b62531f1ae247012cc8d544a0d8d4ddc99711acaa595aac6b59e70ae4e.webp)

Kiro Crew app workshop schedule and hands-on labs 1:35 Three labs take up about 40 minutes of the hour. The goal is to leave with a Kiro Crew app running on your laptop that triages incoming GitHub issues and turns them into reviewed fixes.

![Three agent interfaces pair a session list with a chat window. The examples show requesting a bug fix, checking whether triage of 100 issues is complete, and trying to recover one's place in a conversation.](https://assets.ai.engineer/sites/aiecode2025/sha256/bbf78f58bcaf4b5c9bcd8b8ea1fe9407d89d29fb8a5f1c92005a6a98ace8c82f.webp)

The limits of session lists and chat windows for tracking agent work 2:48 All three tools pair a session list with a chat window. Ask an agent to triage 100 issues and “Working on it...” tells you little about progress. You keep coming back to ask “Done yet?”

![Four panels map tasks to a list, tickets to a queue, stages to a board, and sequential steps to a pipeline. The highlighted pipeline moves from triage to reproduction, then between fixing and reviewing, before the user merges.](https://assets.ai.engineer/sites/aiecode2025/sha256/11127f0dc968c8ed5e3458700e55506ba6f66aed458220a3b858f2521f0a2f2e.webp)

Matching Kiro Crew app interfaces to tasks, tickets, stages and steps 3:57 Kiro Crew apps match the interface to the work. A queue shows which ticket comes next. The highlighted pipeline shows how a bug moves from triage to reproduction, then loops between fixing and review until you merge.

![A skill plus MCP forms an agent plugin. Adding cron jobs, memory, the harness API and a UI bundle produces an app with its own interface.](https://assets.ai.engineer/sites/aiecode2025/sha256/d389057098df69d6b84418c700c582bca37d20f77e6c83898a22150875f1b888.webp)

How an agent plugin becomes a Kiro Crew app 5:12 An agent plugin packages skills and MCP servers. A Kiro Crew app builds on that plugin with memory and its own UI. It calls the harness API and can use cron jobs to run tasks on a schedule.

![Three paired rows compare a computer operating system with Kiro Crew, an installed app with a Kiro Crew app, and an app store with Discover and Library.](https://assets.ai.engineer/sites/aiecode2025/sha256/8ae3ca9eadf2554d9f11de53d5f499f9d766052c08f8e8b0c5a6e2d20b173c4c.webp)

Kiro Crew as an operating system for agent apps 5:47 Your Kiro Crew app runs on Kiro Crew the way a Mac app runs on its operating system. Discover and Library play the role of the app store, where you can see which apps are available.

![The slide highlights approximately 195 new issues per day in the Kiro Crew repository over the preceding 30 days, citing a November 9 GitHub search.](https://assets.ai.engineer/sites/aiecode2025/sha256/e1872cd8c8fb9e40af8e6439692965fd0443bede9df36e93ce42dcd0539bd21e.webp)

Kiro Crew receives about 195 new GitHub issues per day 6:11 A November 9 GitHub search showed that Kiro Crew averaged about 195 new issues a day over the previous 30 days. The speaker says no single team member could keep up with that volume.

![An issue is classified as a bug or feature, followed by reproduction or triage, an iterative fix and review cycle, and a human merge. The triage sequence asks whether the problem is right, then applies the five whys and first principles.](https://assets.ai.engineer/sites/aiecode2025/sha256/a76257a0889d6e55558053bb8a331c9be7335fac88c6e2f24c730822e4704f3e.webp)

Kiro Crew’s software factory from issue triage to merge 6:38 The team reproduces bugs before fixing them. For feature requests, triage asks whether the team is solving the right problem and how urgently it needs to act. A fix can go through several rounds of review before you merge the pull request.

![Large text states that participants will build a custom Kiro Crew app during the session. A subtitle identifies the workshop app as their guide.](https://assets.ai.engineer/sites/aiecode2025/sha256/3dd4b02e6f6b3be55f693210b949d7b2bfab96a05119861fa9c3b4e39c84354c.webp)

Building a custom Kiro Crew app with the workshop guide 7:42 Participants will use the workshop app to guide them through building Backlog Factory, a custom Kiro Crew app that sorts a sample backlog of GitHub-style issues.

![The slide explains that the guide walks participants through every step, alongside a preview of the workshop app for building a first Kiro Crew app.](https://assets.ai.engineer/sites/aiecode2025/sha256/86ae49c89d4cd2d3b880cbe0de69b31d726a3b8f5e7c8310487d2dae6e43db4f.webp)

The Backlog Factory Workshop guide for building a Kiro Crew app 8:36 The Backlog Factory Workshop app walks you through building your first Kiro Crew app. The goal is to triage GitHub issues, flag those that need a maintainer’s input and let Crew resolve the ones it can handle.

![After cloning or extracting the repository, three numbered columns show how to choose Install from Path, select the workshop subfolder, then trust and enable the app in Library. An example shows the enabled app in the sidebar.](https://assets.ai.engineer/sites/aiecode2025/sha256/52c4ad79b2677fe324676baa33d474e848cf257f61e2635f50ad706ad59cbb76.webp)

Install and enable the Backlog Factory Workshop app in Kiro Crew 11:38 Clone or unzip the workshop repo, then use Discover’s Install from Path to select its /workshop subfolder. Trust and enable the app in Library. Backlog Factory Workshop appears in the sidebar as your guide to building a separate app.

![The Discover page has an External Registries panel open on the right. Below Add Registry, the Install from Path field accepts a local app directory beside an Install button.](https://assets.ai.engineer/sites/aiecode2025/sha256/e1923060725c18ede7a8904eb09aa8d878f17d18406d3313361a1d4404489429.webp)

Installing a Kiro Crew app from a local directory 15:49 In Discover, click the database icon at the top right to open External Registries. Under Install from Path, paste the path to your cloned repo, append /workshop, then click Install.

![The Backlog Factory Workshop details page displays a green Enabled badge beside the app name, with Disable, Sync and Uninstall controls below. The Library icon is highlighted in the sidebar.](https://assets.ai.engineer/sites/aiecode2025/sha256/2ca84a8f1e6a6f83a2f909f96d2487296a29c62f66b3218abb0b4d58652ed611.webp)

Verifying that Backlog Factory Workshop is enabled in Kiro Crew 16:49 The green Enabled badge confirms that Backlog Factory Workshop is ready to open from the left sidebar. The workshop guide walks you through building Backlog Factory, asks before changing a file and never writes to GitHub.

![Three paired boxes map an operating system to Kiro Crew, an app to a Kiro Crew app, and an app store to Discover and Library. Below, completed setup and app-building steps offer buttons to open a guide chat or copy its prompt.](https://assets.ai.engineer/sites/aiecode2025/sha256/557390d3dbc1bfa3d203199fb05363f82a20e981ea46aa6ca0f23f4cec7bd240.webp)

Kiro Crew’s Agent OS model and guided app setup 18:52 Think of Kiro Crew as the operating system, Backlog Factory as the app, and Discover and Library as the app store. Each step opens a fresh chat with the guide agent. It checks your setup in read-only mode and asks permission before installing the app.

![The workshop guide marks setup, app building and backlog sorting as done. Step 3 describes sorting issues into board lanes with verdicts and reasons. Step 4 begins by distributing bugs among helper agents to reproduce them.](https://assets.ai.engineer/sites/aiecode2025/sha256/a32c9cd57b081024f202004434493be7511c78c9f1922f77798211d06e364ed5.webp)

Building Backlog Factory, sorting issues and reproducing bugs with helper agents 19:15 The guide marks Lab 1’s backlog sort as done. Each mock GitHub issue gets a verdict and a one-line reason. In Lab 2, Backlog Factory splits bugs among helper agents that run jot locally and paste the actual output.

![Most issue rows offer Copy reply and Park it. A proposed subtasks feature is marked Product call and offers Agree, Build and Reject instead.](https://assets.ai.engineer/sites/aiecode2025/sha256/ed632c335079e9d15dc25c033b7a4d717b6c3ff2faf6061ab7cd58b6399570e6.webp)

Backlog Factory separates product decisions from requests for more information 20:40 The report “jot is really slow” lacks a note count and a command. You can copy a reply or park it. Backlog Factory recommends rejecting or deferring subtasks because they change the note model, but you can still choose Build.

![Step 3 is checked complete. Step 4 assigns bugs to helpers that run jot and record output. Step 5 pairs a fixer with a reviewer before a human merges the change. Step 6 introduces custom rules.](https://assets.ai.engineer/sites/aiecode2025/sha256/6885e041dbebc57afa92f2e3535b0e29bbbeb8c799c03d8fe3c23d058b5ed8a5.webp)

Backlog Factory workshop progression from triage to bug reproduction and review 21:58 Backlog triage is checked off. Next, each helper needs your permission to run jot locally and record the command and output. A fixer and a separate reviewer then work on a branch until the review passes. You read the diff and merge.

![The selected bug shows how a truncated notes file causes jot list to raise JSONDecodeError. Sorting, reproduction and diagnosis are complete, while the fix and review panel has no rounds yet.](https://assets.ai.engineer/sites/aiecode2025/sha256/a9685e0222bdcf0d01f0d15e1248848a10e768057500fd3b81233c86f2b03a77.webp)

Backlog Factory reproduces a JSON decoding crash in jot 23:31 Backlog Factory’s new reproducer runs jot list on a truncated notes file in the local clone. The command prints a raw traceback because main never catches the JSONDecodeError from load\_notes. Fix and review haven’t started yet.

![Steps 3 and 4 are checked off. Step 5 describes a fixer and reviewer working repeatedly on a local branch until review passes, leaving the user to inspect the diff and merge.](https://assets.ai.engineer/sites/aiecode2025/sha256/eb0b9eb4e1512b905956e459caedd764e8d086f34a56f8f34eb04649d9646e7f.webp)

Backlog Factory Workshop moves from bug reproduction to fix and review 24:00 With bug reproduction checked off, Step 5 introduces a fixer and a separate reviewer. They work on a local Git branch until the review passes. You still read the diff and merge the change yourself.

![The guide confirms the Git setup and describes a main agent creating a branch, a fixer writing a change and test, and a reviewer checking the diff and running tests. It asks for approval to install Lab 3.](https://assets.ai.engineer/sites/aiecode2025/sha256/8e4f35838095153751ea18259dcb2e3b31bc7bd62175cc97adb87e438c0097e3.webp)

Backlog Factory Lab 3 proposes a fixer and reviewer loop 24:41 The guide asks permission to replace Lab 2 with Lab 3. On a local branch, a fixer would write the fix and a test. A separate reviewer would check the diff and run the tests. They’d repeat until review passes, leaving you to read the diff and merge.

![The board reports 100 open issues, including 36 bugs, 44 features and 20 questions or documentation issues. The visible lanes show 41 in triage, 11 in fix and review, 21 needing user input and zero ready to merge.](https://assets.ai.engineer/sites/aiecode2025/sha256/eb64c854c4012edd0b693a5a639b1f4b73aa3528d6314ac6f2fcd97f4475eb52.webp)

Backlog Factory board shows 11 issues in fix and review and none ready to merge 25:23 Of 100 open issues, 11 are in fix and review. One reproduced bug gives two notes the same ID after a deletion. The presenter expects the agent’s proposed diffs to appear in Ready to Merge, which is still empty.

![Following a yes response, the guide lists replacing the app, rewriting the repository configuration and reinstalling Lab 3. A thinking indicator remains visible.](https://assets.ai.engineer/sites/aiecode2025/sha256/878eef42f30aa772a1d67d38d7e7a88042f5e8d6765d161dcc1cb2006f581848.webp)

Backlog Factory Lab 3 installation after user approval 26:00 After the presenter approves the swap, Kiro Crew copies the Lab 3 app over the old folder. That overwrites the repo.json it just wrote, so the guide writes it again to point Backlog Factory back at the workshop repo before reinstalling.

![Backlog Factory and Backlog Factory Workshop appear side by side among five enabled apps. A separate section below lists 19 disabled apps with Enable controls.](https://assets.ai.engineer/sites/aiecode2025/sha256/3cb5ca0b4e31284e8a2629a8723d5cecb9aeae2720fdffa2c19527174c2b4642.webp)

Kiro Crew Library lists Backlog Factory and its workshop as enabled 26:31 The presenter looks for Backlog Factory under Disabled, but it’s still one of five enabled apps. Backlog Factory Workshop has its own entry alongside it. The presenter decides to refresh the Library to double-check.

![Step 4 is checked after helper agents reproduce bugs and record command output. Step 5 describes a fixer and reviewer working on a local branch before the user reviews and merges the change.](https://assets.ai.engineer/sites/aiecode2025/sha256/1bfcf854b8c8cbd71b96bc0a210ac3c09b012d111a3201268173479c18135a40.webp)

Backlog Factory guide — Reproduce bugs and review fixes 27:00 Step 4 is checked off. Helpers run jot and record the command and output for each bug. Next, a fixer and a separate reviewer work on a local branch until the review passes. You read the diff and decide whether to merge.

![The dashboard counts 100 open issues, including 36 bugs, 44 features and 20 questions or documentation issues. The Needs you tab lists 19 issues with reasons and controls to copy a reply or park each issue.](https://assets.ai.engineer/sites/aiecode2025/sha256/20ac06e57f38d4030538e68f0f860a3dc2ca372caf2e158090dffaa7e171d006.webp)

Backlog Factory — 19 issues requiring human input 27:51 Backlog Factory flags 19 of 100 open issues for human input. Issue #39 lacks reproduction details, for example. You can copy a reply or park it. The presenter explains that Run now starts a Kiro Crew session that passes your choices to Backlog Factory and its subagents.

![A request to fix issue 7 produces one queued agent. The status panel reports that the agent needs 5 GB of free memory while only 2.3 GB is available.](https://assets.ai.engineer/sites/aiecode2025/sha256/8a7cd93d8738c39b8ee7f231db55b3be39030c19100a36443d1611fb12cad696.webp)

Kiro Crew queues a Backlog Factory fixer for insufficient memory 28:20 The fixer for issue #7 needs 5 GB of free memory. The host has only 2.3 GB, so Kiro Crew queues it. The presenter explains that you can also stop the subagents and ask Crew to run the fix in the main thread.

![Below the fix and review step, Step 6 explains how the guide changes a rule or lane and reinstalls the app. Step 7 packages the app as a ZIP file for another person to install from a local path.](https://assets.ai.engineer/sites/aiecode2025/sha256/1647c6d992a7aa1c23639ad285d5a386b376bd0f434a596eb384c659efaff526.webp)

Tell the guide what rule or lane you want. It edits the app’s skill and reinstalls the app so the change shows up on the next run. The workshop has you share backlog-factory.zip with a friend, who installs it using Install from Path. GitHub is another option.

![Six columns organize issues from Inbox through Triage, Reproduce, Fix and Review, Ready to Merge and Needs You. The board shows 11 cards in Fix and Review, zero ready to merge and 19 requiring human input.](https://assets.ai.engineer/sites/aiecode2025/sha256/fc92ce3b67237e89a2735e1254be42fe4006aac218abc2e85a32a8ef52785a92.webp)

Backlog Factory Kanban board for 100 open issues 30:07 Of 100 open issues, 11 are in Fix and Review, 19 need human input and none are ready to merge. A corrupt-file crash is marked as reproduced in Fix and Review. The Windows emoji bug sits in Needs You with the note “can't reproduce here”.

![Three numbered columns show how to build Backlog Factory, install and enable it through the Library, and run triage with tool approvals so each of 100 issues receives a lane and a reason. The lab is estimated at 13 minutes.](https://assets.ai.engineer/sites/aiecode2025/sha256/548f508fd389bcc2e3b776033c7b539f709395733458c4a51de8e236846791e8.webp)

Backlog Factory Lab 1 — Build the app and triage 100 issues 31:18 Lab 1 takes an estimated 13 minutes from setup through triage. The guide copies and installs Backlog Factory. Participants trust and enable it in the Library, then run triage and approve each tool. Each of the 100 sample issues gets a lane and a reason.

![The main agent splits bugs into batches, approved helpers reproduce them in parallel, and the main agent collects each command and its output on the board.](https://assets.ai.engineer/sites/aiecode2025/sha256/463cdd01604bb6fc7b4a31cae3d0393dba76df28c1debccf5de24a872b7a2574.webp)

Backlog Factory reproduces bugs with parallel helpers 32:08 The main agent splits bugs into batches so approved helpers can reproduce them in parallel. Each helper returns the actual jot command and its output, giving participants evidence they can check on the board.

![A checklist beside a review card shows a green review, a fix on an unpushed local branch, a manual merge and passing tests on main. Uncertain fixes go back for review.](https://assets.ai.engineer/sites/aiecode2025/sha256/e66a1c8ed2f5af7d82c185963a7f498363f769de929824bc7736ea7b65f991e6.webp)

Backlog Factory leaves reviewed fixes for a human to merge 33:17 The fixer and reviewer loop until the review turns green. The fix stays on an unpushed local branch while you inspect the diff. You can send it back or merge it yourself and check that tests pass on main.

![Two panels offer extensions. One maps documentation issues to the good first issue label. The other invites participants to describe their own idea to the guide for a dry run.](https://assets.ai.engineer/sites/aiecode2025/sha256/eab1d10867f6313ff269454edb3ed90b69f32967ae12e108528a48ab21f3a4e1.webp)

Customize Backlog Factory with new triage lanes or rules 33:44 Participants who finish early can add a triage rule that labels documentation issues as good first issues. They can also describe their own extension to the guide for a dry run only.

![The author pushes the app folder to a repository. A teammate clones it, installs the folder and grants trust locally. The Library screenshot shows where Backlog Factory should appear.](https://assets.ai.engineer/sites/aiecode2025/sha256/e33a87f6ca8bac5c3f6a8a8ee46c484f4bd44bdc9e74a0a89694a058bd1805a0.webp)

Push the app folder to your repo. A teammate clones it, installs the folder and decides whether to trust it on their laptop. The Library screenshot shows where to check that Backlog Factory appeared.

At a glance

### Ideas worth remembering

- A board can turn repeated status questions into a queue of decisions. Backlog Factory puts issues that need judgment in **Needs you** and passes the maintainer’s choices into the next agent session.
- Separate the problem in a feature request from the reporter’s proposed solution. A request to lowercase stored notes can be reframed as case-insensitive search, preserving the original text while solving the retrieval problem.
- Attach the command and observed output to a bug report so a maintainer can check what actually failed before authorizing a fix. Cases the available environment can’t reproduce need a route back to a person.
- Independent bug reproductions can run concurrently, but a dispatched subagent may still be queued for memory. Check the session state before assuming the work has started or the board has stalled.
- Approving work and accepting its result are separate decisions. In Backlog Factory, **Agree** authorizes a fixer–reviewer loop. A green review exposes the diff, and the maintainer decides whether to merge it.

01 [0:12 ↗](https://www.youtube.com/watch?v=5jxA7FRxFso&t=12s)

### Which issues are waiting for you?

Give an agent hundreds of issues to triage and a chat window quickly becomes a second job. You have to go back through sessions, ask which jobs finished and work out which ones are waiting for a decision. Meanwhile, the agents keep working.

[Arundeep Nagaraj](https://ai.engineer/speakers/arundeep-nagaraj) and [Dan Kiuna](https://github.com/nadetastic), then on the Kiro team at AWS, use a backlog to show what else can sit in that window. Amazon engineers originally built Kiro Crew on top of Kiro CLI, the terminal agent. Crew brings sessions, agents, memory, skills, timers and approvals into one application. Even the workshop slides were an HTML file they built with Crew.

The useful view depends on what you need to know. A list tells you what remains. A queue tells you which ticket comes next. A pipeline shows the steps a job has to complete. When hundreds of issues are at different stages, a board lets you see which ones need your attention.

Crew calls each of these interfaces an **app**. Chat and a task runner are two examples. The one to build here is [Backlog Factory](https://www.youtube.com/watch?v=5jxA7FRxFso&t=271s), where an issue moves across the board as agents gather evidence, propose a change and review it.

02 [4:57 ↗](https://www.youtube.com/watch?v=5jxA7FRxFso&t=297s)

### What a Crew app adds to an agent plugin

An agent plugin can bundle skills and Model Context Protocol (MCP) servers. A Crew app can package those capabilities with memory, scheduled jobs and a UI of its own. The app or its agent can call Crew’s harness API, the interface to the runtime that manages the work. That connection is what lets a button on a board start an agent session.

Nagaraj’s analogy is a desktop operating system. Crew provides the environment, individual apps decide how to present the work, and a built-in store lets people find and install them. The team had a reason to build its own app. Nagaraj estimated that the Crew repository was receiving about 195 issues a day at the time of the workshop.

In the team’s repository, incoming issues start with the `needs-triage` label. What happens next depends partly on the kind of request.

- **Bug reports** call for reproducing the failure, preparing a fix and taking the resulting pull request through to merge.
- **Feature requests** raise a product question first. Is this the right problem to solve now? The team uses the five whys to get at the underlying need, then reasons from first principles about what to build.

A separate decision cuts across both paths. Can Crew proceed on its own, or does a maintainer need to verify something? The workshop recreates that decision with a sample project and a local backlog, so everyone can experiment without changing the shared GitHub repository.

[4:57](https://www.youtube.com/watch?v=5jxA7FRxFso&t=297s) [5:27](https://www.youtube.com/watch?v=5jxA7FRxFso&t=327s)

03 [8:47 ↗](https://www.youtube.com/watch?v=5jxA7FRxFso&t=527s)

### Install the workshop guide from your checkout

![After cloning or extracting the repository, three numbered columns show how to choose Install from Path, select the workshop subfolder, then trust and enable the app in Library. An example shows the enabled app in the sidebar.](https://ai.engineer/api/talk-essay-media/52c4ad79b2677fe324676baa33d474e848cf257f61e2635f50ad706ad59cbb76)

Clone or unzip the workshop repo, then use Discover’s Install from Path to select its /workshop subfolder. Trust and enable the app in Library. Backlog Factory Workshop appears in the sidebar as your guide to building a separate app.

Start by installing Kiro Crew and signing in with a Kiro account. The labs consume model tokens, and the event’s credit offer has ended. The [workshop handout](https://github.com/kirodotdev-labs/sample-kiro-crew-app-workshop) lists Python 3.9 or newer to run the sample command-line tool. You need Git for the third lab, which creates a local branch. The first two labs also work from the [repository ZIP](https://github.com/kirodotdev-labs/sample-kiro-crew-app-workshop/archive/refs/heads/main.zip).

Clone [sample-kiro-crew-app-workshop](https://github.com/kirodotdev-labs/sample-kiro-crew-app-workshop) into a folder you can find again. There are two apps to keep straight. **Backlog Factory Workshop** is the guide you install first. **Backlog Factory** is the app you’ll build and run against the sample issues.

Where does a locally downloaded app enter Crew’s store? Open **Discover** in the left sidebar, click the database icon at the upper right to manage app sources, then choose **Install from Path**. Paste the full path to the `workshop` directory inside your checkout, such as `/Users/you/sample-kiro-crew-app-workshop/workshop`, and click **Install**. [15:45](https://www.youtube.com/watch?v=5jxA7FRxFso&t=945s)

Adding that path makes the guide available in the library. Open **Library**, show disabled apps if necessary, find **Backlog Factory Workshop** and enable it. Accept the trust prompt for that app. Once enabled, the guide gets its own entry in the sidebar.

Keep the two kinds of approval separate. Trusting an individual app lets its backend run. The [handout](https://github.com/kirodotdev-labs/sample-kiro-crew-app-workshop/blob/main/README.md) also recommends keeping command approval on **Normal**. Factory agents run shell commands as your user, so leave the prompts on and inspect each proposed command. The exercise needs no GitHub credentials, although credentials already stored on the machine may be within reach of those commands.

04 [16:59 ↗](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1019s)

### How the guide builds the second app

Open **Backlog Factory Workshop**, check off sign-in and verify the prefilled repository location. This time the field should point to the checkout itself, the folder containing `jot/`, `data/` and `checkpoints/`. The extra `/workshop` was for installing the guide.

Each lab starts with **Open Guide Chat**. It opens a session with the next set of instructions already filled in. The guide asks for approval, copies the next [checkpoint](https://github.com/kirodotdev-labs/sample-kiro-crew-app-workshop/tree/main/checkpoints) into `backlog-factory/` and installs that version. Each checkpoint contains the entire app at the end of a lab, so you can also pick up from a later step if you fall behind.

Nagaraj and Kiuna used conversations with Crew to generate the workshop experience. The checkpoints give everyone the same starting design. You can change it with familiar web tools. Kiuna describes a UI built with React or JavaScript and HTML, with Python or JavaScript as options for the backend. Here a small backend serves the board, and the three labs progressively give its cards more to show.

[15:45](https://www.youtube.com/watch?v=5jxA7FRxFso&t=945s) [16:59](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1019s)

05 [19:30 ↗](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1170s)

### Lab 1 — Sort 100 issues and explain each verdict

![Most issue rows offer Copy reply and Park it. A proposed subtasks feature is marked Product call and offers Agree, Build and Reject instead.](https://ai.engineer/api/talk-essay-media/ed632c335079e9d15dc25c033b7a4d717b6c3ff2faf6061ab7cd58b6399570e6)

The report “jot is really slow” lacks a note count and a command. You can copy a reply or park it. Backlog Factory recommends rejecting or deferring subtasks because they change the note model, but you can still choose Build.

At step three of the guide, open the purple **Backlog Factory** app. An empty board is the expected starting state. **Run now** launches the jobs that populate it. The input is `data/issues.json`, a set of 100 practice issues about [jot](https://github.com/kirodotdev-labs/sample-kiro-crew-app-workshop/blob/main/JOT.md), a small notes CLI. Each record has the fields you’d get from `gh issue list --json number,title,body,labels`. The factory reads the file locally and makes no GitHub calls. The model still needs a connection.

The main agent uses the `factory-triage` skill to classify issues, group duplicates and examine the problem behind each proposed solution. It asks whether the problem is worth solving, works through the five whys, then considers a fix from first principles. Each card gets a one-line reason. **Build**, **Reframe**, **Needs you** and **Reject** are common verdicts. Questions can receive **Answer**, and duplicate reports link back to the card that owns the underlying problem.

How much of that backlog actually requires a maintainer’s attention? The board groups the cards by stage and gives each lane a count. Kiuna had about 21 issues in **Needs you** in his example, alongside work in triage, fixing and review. [20:00](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1200s)

Open a card and compare its reason with the original issue. The [workshop answer key](https://github.com/kirodotdev-labs/sample-kiro-crew-app-workshop/blob/main/answer-key.md) makes a useful distinction between finding a duplicate and reframing a request.

- **Duplicate.** Issue #5 reports that searching for `groceries` misses a note containing `Groceries`. Issue #17 asks for case-insensitive search. One describes a failure and the other requests a feature, but fixing the search behavior addresses both. The key assigns #5 the owner card.
- **Reframe.** Issue #59 asks for an option to save notes in lowercase. That would destroy the user’s original capitalization. The underlying need is to find notes regardless of case, which brings the request back to the search problem in #5.

To check your run, compare `factory/board.json` with the answer key. The reference classification of all 100 issues includes 19 duplicates in **History** and six questions in **Triage**. The key expects 27 cards in **Needs you** when product decisions and requests for more information are counted together. Those are exercise targets, distinct from the count Kiuna saw in his run.

Kiuna tries **Reject**, **Agree** and **Park** on different cards, cheerfully admitting he’s picking at random for the demo. The important part comes on the next run. Crew takes those choices back into the analysis, so the list of unresolved decisions can shrink. An **Agree** also gives the later fixing stage an issue it can act on.

06 [21:00 ↗](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1260s)

### Lab 2 — Put the failing command on the bug card

A plausible reason for classifying a report as a bug still leaves a practical question. Can you make `jot` do what the reporter describes? Step four’s **Open Guide Chat** starts with a concrete requirement for the next version of the board. A bug card should carry the actual command and the output it produced. [21:00](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1260s)

In Kiuna’s session, Crew explains that it will remove files and use the Crew CLI to uninstall and reinstall the app with the new configuration. He approves the changes. This is the harness integration from the introduction in action. The guide session can change which version of the app Crew runs. An uninstall clears the app’s trust, so check **Library** and trust and enable the new installation again if prompted.

The second checkpoint adds `factory-reproduce` and helper agents that work through bugs in batches. Return to a bug card and look for the two pieces of evidence missing from the first version. Which `jot` command did the reproducer run, and what came back? Kiuna opens the updated app and finds the command paired with its failing output. [23:35](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1415s)

Consider issue #7, the [answer key’s suggested first bug](https://github.com/kirodotdev-labs/sample-kiro-crew-app-workshop/blob/main/answer-key.md) for the next lab. Two notes can end up with the same ID after a deletion. How do you make that happen? Point `JOT_FILE` at a fresh, disposable notes file and use this sequence with the installed CLI.

sh

```sh
jot add a
jot add b
jot add c
jot rm 2
jot add d
jot list
```

The first three notes get IDs 1, 2 and 3. Removing the middle note leaves two notes with IDs 1 and 3. The buggy `next_id()` uses the number of remaining notes plus one, so it assigns ID 3 to `d` as well. The final list contains two notes with ID 3. That also explains why other reports describe `done` or `rm` acting on the wrong note. They belong to the same bug group.

Now a maintainer can compare the reported symptom with an observed result before agreeing to a fix. The environment matters here. The [lab instructions](https://github.com/kirodotdev-labs/sample-kiro-crew-app-workshop/blob/main/README.md) put Windows-only cases under **Needs you**. A report the helper can’t verify locally still has a place on the board.

07 [24:04 ↗](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1444s)

### Lab 3 — Follow an approved issue into fix and review

![A request to fix issue 7 produces one queued agent. The status panel reports that the agent needs 5 GB of free memory while only 2.3 GB is available.](https://ai.engineer/api/talk-essay-media/8a7cd93d8738c39b8ee7f231db55b3be39030c19100a36443d1611fb12cad696)

The fixer needs 5 GB of free memory. Only 2.3 GB is available, so the job is still in the queue. There’s no fix to review yet.

Go back to **Backlog Factory Workshop** for step five. The third checkpoint adds `factory-fixer`, `factory-reviewer` and the `factory-fix-review` skill. If the guide seems stuck, check the session for an unanswered question or a trust prompt. After approving the update, Kiuna refreshes the library and enables Backlog Factory again.

The first thing he finds in **Ready to merge** is zero cards. Installing a reviewer hasn’t given it a change to review. He finds a card in **Needs you**, selects **Agree** and runs the factory again. The board starts a Crew session with the issue data and his selections. The main Backlog Factory agent then invokes its subagents.

If the board still looks unchanged, has the fixer actually started? In the [Crew session at 27:46](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1666s), the fixer has been dispatched, but its status is **queued**.

Kiuna attributes the wait to tight memory on his machine. The queued work can resume when memory frees up. His other option is to stop the subagent work and ask Crew to run it on the main thread. Parallel helpers let independent issues progress together, provided the machine has room to run them.

The live fixer was still queued when Kiuna explained the expected result. The [third lab](https://github.com/kirodotdev-labs/sample-kiro-crew-app-workshop) gives you a specific finish line to check for after the queue clears. One bug should reach **Ready to merge** with passing tests. The fixer writes its change on a local `factory/fix-<n>` branch. A separate reviewer reads the diff and runs the tests. If review fails, the fixer gets another turn.

For #7, the proposed correction in the answer key is to take the highest existing ID and add one. After deleting note 2, the highest remaining ID is still 3, so `d` gets 4. Repeating the original sequence gives the reviewer a direct way to check the fix. The [acceptance criteria](https://github.com/kirodotdev-labs/sample-kiro-crew-app-workshop/blob/main/answer-key.md) also require the nine existing tests and at least one new test to pass, the original reproduction to stop exhibiting the bug, and the reviewer to return `VERDICT: GREEN`.

A green card presents the proposed diff for your final decision. In this exercise, the equivalent of a pull request is the local branch, its diff and the review verdict. You can inspect the proposal inside Crew and run the merge yourself. The factory never opens a GitHub pull request or merges into your `main` branch.

08 [29:13 ↗](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1753s)

### Package the workflow for a teammate

The last two guide steps invite you to change the app and share it. You can replace the Kanban layout with a list, add a lane or connect another integration. The team’s own guide is a useful example of how far the UI can change. One app presents a checklist and opens prefilled chats. The other presents issues and collects decisions. Both run in Crew.

To hand off your version, zip the `backlog-factory/` app folder as the [workshop handout](https://github.com/kirodotdev-labs/sample-kiro-crew-app-workshop) suggests, or put the app in a GitHub repository and share it with a manifest. Crew can write that manifest for you, or you can configure it yourself. Publishing your app is a separate choice from giving the factory permission to modify a repository’s issues.

[29:13](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1753s) [29:43](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1783s)

09 [30:51 ↗](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1851s)

### What can run in parallel, and what still waits for you

Look back across the 100 practice issues and the figures describe different stages of work. Kiuna recalls about a dozen bugs in the fix/review stage in his example, each with a command and observed output. That count tells you how many bugs had evidence attached at that stage. It doesn’t tell you how many fixes passed review or got merged.

Which work can overlap? While the main agent continues sorting the backlog, helpers can reproduce independent bugs in parallel. For one approved change, the order matters. The reviewer needs a diff from the fixer, and its verdict determines whether the fixer tries again or a person gets a change to consider. [32:57](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1977s)

That leaves two distinct decisions for the maintainer. **Agree** lets the agents attempt the work. **Merge** accepts a particular change after you’ve seen it. Kiuna suggests that a team could add automatic merging under explicit conditions. The workshop stops at human review.

The answer key offers a good reason to inspect the diff even after a failure disappears. An empty or truncated notes file can make `jot` crash while loading JSON. A patch that treats every invalid file as an empty list might make the crash go away. The next save could overwrite the user’s recoverable notes. Does the change preserve the data? That’s a better final review question than whether the traceback is gone.

A smaller extension is to add a `good first issue` rule and a lane for the resulting cards. That gives a new contributor a place to start, even if the relevant issues arrived many sessions ago. It also answers the original question about chat. A conversation worked well for building the app. The board lets someone come back later and find the issue, the reason for its classification, the failing command and the proposed fix together.

### Parallel work across issues, ordered review within one fix

**Backlog Factory agent** Processes the backlog and the maintainer’s choices from the board.

**Reproduction helpers** Other eligible bugs — Run commands for independent bug reports in parallel.

**Bug cards** Other eligible bugs — Keep each command with the output it produced.

**Fixer** One approved issue — Prepares or revises the proposed code change.

**Reviewer** One approved issue — Checks the proposed change and returns a verdict.

**Ready to merge** One approved issue — Makes the reviewed diff available on the card.

**Maintainer** One approved issue — Inspects the diff and decides whether to merge.

The main agent can dispatch reproduction work while it processes other cards. Follow the approved issue down the other branch. A failed review sends that change back to the fixer. A green review hands the diff to the maintainer.

Read the diagram as text
- **Backlog Factory agent.** Processes the backlog and the maintainer’s choices from the board.
- **Reproduction helpers.** Other eligible bugs — Run commands for independent bug reports in parallel.
- **Bug cards.** Other eligible bugs — Keep each command with the output it produced.
- **Fixer.** One approved issue — Prepares or revises the proposed code change.
- **Reviewer.** One approved issue — Checks the proposed change and returns a verdict.
- **Ready to merge.** One approved issue — Makes the reviewed diff available on the card.
- **Maintainer.** One approved issue — Inspects the diff and decides whether to merge.
- Backlog Factory agent → Reproduction helpers: Dispatches bugs ready to reproduce.
- Reproduction helpers → Bug cards: Returns commands and output.
- Backlog Factory agent → Fixer: Dispatches an issue marked Agree.
- Fixer → Reviewer: Submits the proposed change.
- Reviewer → Fixer: Requests another pass if review fails.
- Reviewer → Ready to merge: Review goes green.
- Ready to merge → Maintainer: Presents the diff for final approval.

### Resources

#### From the talk

- The starter project includes the guide app, the jot CLI, 100 practice issues and setup instructions. Start here to run the three labs locally.

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=5jxA7FRxFso&t=12s) All right, folks. Um, welcome everybody. Um, this is going to be a session on build your first Kiro Crew app. If you haven't downloaded Kiro Crew already, um, there's a note on the slide that says go ahead and download it. With the amazing Wi-Fi that we have here, uh, one gig file might take a longer time to download. So, um, let's just go ahead and, uh, get started with that. Um, in the interim, uh, I'm gonna start with an introduction to my s-- uh, myself and, uh, Dan with me. Um, so I'm Arun. Um, I lead the customer success,

[0:42](https://www.youtube.com/watch?v=5jxA7FRxFso&t=42s) uh, team for Kiro at AWS, and I'm joined by Dan, um, who's also, uh, on my team. Um, and we'll talk about, um, a quick intro to what Kiro is and what Kiro Crew is. Um, we'll spend about five minutes to install and sign in, um, forty minutes to do the lab. Uh, this was the slide that got me pretty excited. We used Kiro Crew to build the slide deck, so it's an HTML file that's running through this deck right now. This is the best part about Crew.

[1:12](https://www.youtube.com/watch?v=5jxA7FRxFso&t=72s) Just recapping, uh, I am a part of the customer success team at, um, um, AWS, focused on Kiro. Dan's on my team. Um, we're gonna talk about, um, how to build your first Kiro Crew app. You're gonna walk away building an, uh, agentic software factory that triages, um, GitHub issues as they come in, uh, into full-blown, uh, reviewed fixes that can go into production. Um, so today's agenda, this is the best slide that I loved. I'm gonna be speaking only for ten minutes, um, hopefully.

[1:43](https://www.youtube.com/watch?v=5jxA7FRxFso&t=103s) Um, and then we're gonna spend about forty minutes working through different labs. Um, and we'll wrap it up with, like, Q&A. Um, but before we go in, what is Kiro Crew? Has anybody heard of Kiro Crew? Has anybody heard of Kiro? You don't count.  All right, cool. Um, Kiro Crew is basically, um, all of your AI agents in one place. Um, so chat sessions, agents, memory, skills, um,

[2:12](https://www.youtube.com/watch?v=5jxA7FRxFso&t=132s) timers and approvals, everything, um, is bundled into one single app. Um, we launched Kiro Crew, um, as an open source product, um, in August of this year. Um, it has about five K stars, um, on GitHub. Um, and this was a project that we started internally within Amazon. Um, cool story is that a bunch of Amazon engineers decided to, uh, build the Kiro Crew harness on top of Kiro CLI, which is our terminal-based agent. They came to us, and we were like, "Okay, let's

[2:42](https://www.youtube.com/watch?v=5jxA7FRxFso&t=162s) not waste any more time. Let's just release this as an external, uh, facing product as well." Um, so the problem today, right? Like, every agent, um, user interface or GUI, um, looks like this. It's this list of all the sessions that you have, um, and a chat window. Um, but we need to question ourselves. Is chat the right interface for all the work? Um, you can see the examples there, right? Like, and if you are triaging hundreds of issues, um, and the

[3:12](https://www.youtube.com/watch?v=5jxA7FRxFso&t=192s) agents are constantly working on it, uh, you have to constantly probe the agent to go back and ask if the job was done yet or not, right? Um, so the insight is that, like, you know, chat is not always the best interface for all types of work. Um, if you've got a laundry list of tasks, um, then the list view, um, works well. If you've got tasks of, you know, um, tickets in a q-- a queue works well. Um, if you've got different stages of tasks, then a board works

[3:42](https://www.youtube.com/watch?v=5jxA7FRxFso&t=222s) well. Um, and if you need an interface to, um, have like a series of steps, um, a pipeline kind of, um, view works well as well. Um, so each kind of works needs its own interface, and in Kiro Crew, that interface is called as an app.

[4:02](https://www.youtube.com/watch?v=5jxA7FRxFso&t=242s) So, um, I think I missed... Yeah. Apps that already run on Kiro Crew. Um, so we have a few apps that, um, we provide out of the box. Um, we've got a chat app, um, a task runner. Um, the one that you're going to be building today, um, is going to be the, uh, one that's highlighted. Um, I'm not sure if I can click on that because I don't see the option here. Um-

[4:30](https://www.youtube.com/watch?v=5jxA7FRxFso&t=270s) Yeah, with the mouse. Yeah. There we go. This is the Backlog Factory. Um, you know, you'll have the board view experience. Again, all of this is built in within Kiro Crew. Um, you'll see different issues that'll be in the triage section of the board. Um, and then you'll see all of the issues move between, uh, different stages, um, and ready to merge in, um, whatever needs your attention.

[4:57](https://www.youtube.com/watch?v=5jxA7FRxFso&t=297s) Okay. Um, so what is a Kiro Crew app? Um, before that, like, you know, let's talk about, like, what agent plugin is. Um, has everyone heard about, like, what a plugin is? Know what a plugin does? Yep. Perfect. So it's just a combination of, uh, skills and MCP servers, um, uh, packaged, um, as plugins for agents. Uh, but the app is, uh, a bundling mechanism that goes beyond the concept of a plugin. Um, it is an agent plugin, um,

[5:27](https://www.youtube.com/watch?v=5jxA7FRxFso&t=327s) which also has, like, you know, it could have cron jobs to invoke, uh, different tasks. Um, it has memory, um, and then the agent, um, or the app will go ahead and call the harness API. Um, and then you have an U- UI bundle which eventually gets to rendering your own app. Um, so an analogy is, um, if you are thinking about, you know, your operating system, um, Kiro Crew is basically your operating system. Um, the

[5:56](https://www.youtube.com/watch?v=5jxA7FRxFso&t=356s) apps on your Mac is the Kiro Crew app equivalent. Um, an app store is basically, you know, how you discover, um, and figure out what apps, uh, are there as a part of Kiro Crew. Um, our, our problem that we have with our own repo every day is we get about one ninety-five issues every day, and it's, uh, impossible for a-any human or any team member to keep up, um, with these type of issues. Um, so the job that we did was to

[6:26](https://www.youtube.com/watch?v=5jxA7FRxFso&t=386s) build our own software factory. Um, and what it does is, like, it takes an issue, and it goes through different stages of, um, life cycle, uh, depending on whether it's a bug or, or a feature request. If it is a bug, then, you know, we go ahead and reproduce the issue, um, and then a fix is created for it, and then, you know, um, uh, the PR is merged. If it is a feature request, um, it follows through the traditional triaging process, um, about, like, whether this feature is, um, something that needs to be prioritized ASAP.

[6:56](https://www.youtube.com/watch?v=5jxA7FRxFso&t=416s) Um, the triage mechanism involves, like, you know, is this the right problem that we need to be focused on? Um, what are the five whys and, and what are the principles that we need to apply before we commit, um, anything to the feature request as well? And our own repo runs this. Um, uh, we have, like, a series of labels. You can, um, go to, um, our Kiro Crew GitHub repository. You can, uh, take a real-time view just to confirm that I'm not saying anything that's inaccurate on the slide. Uh, but it flows through different stages and different labels. Um, as soon as an issue lands, you know, it gets into the needs-triage, um, and if, if a human is needed, it gets into it. If not, Crew goes ahead and auto-au-au-autonomously works on that issue.

[7:45](https://www.youtube.com/watch?v=5jxA7FRxFso&t=465s) All right. I'll hand it over to Dan, um, to talk about the custom Crew app that we're gonna focus on this session. All right. Thanks, Arundeep. Um, so yeah. So for this session, what we'll be doing is building a Crew app. Um, so hopefully everybody has been able to download and install Crew. Um, the idea behind this is to build a Backlog Factory. So the same idea that we've built for our own systems is where we have a sample app, um, that has a bunch of issues, uh, that are kind of marked similar to how GitHub would look like and how that, uh, app helps us go through that back- Backlog Factory to get the

[8:21](https://www.youtube.com/watch?v=5jxA7FRxFso&t=501s) issue to the right state. Whether it's, uh, needs to be categorized as a bug, a feature request, or maybe it needs some verification, it needs some confirmation from you as the maintainer, or if it's something that n- you know, Crew itself can actually just resolve for you and drive to completion. So the very first step is we will, um... So there should be a link. I don't know why it's not showing up here.

[8:47](https://www.youtube.com/watch?v=5jxA7FRxFso&t=527s) So if you go to this, uh, URL, um, and I'll-- maybe I'll just get that to it. Um, we'll sign in into a Kiro account. Um, so if you already have a Kiro account, you can just, you know, open up Kiro Crew right now and then, um, sign in with your exis-existing account. If you don't, you can sign up for a free account. Uh, I recommend using, uh, like, Google Sign In or GitHub if that... as your preferred method, and that should give you access to, um, get going. So if you've already kinda done that step, um, if, if you're having any issues there, just let me know, and I can come to help you out in a little bit.

[9:17](https://www.youtube.com/watch?v=5jxA7FRxFso&t=557s) And then once you've done that, um, you can also scan this QR code. Um, we're gonna provide you all with, uh, credits to, uh, get-- to be able to get through this lab, uh, because we-- you will be-- we will be using Kiro, and you will consume tokens. So we wanna make sure that you have, uh, ample amount to actually get through, uh, the lab. Um, the way it will work is whatever account that you're gonna log into, into the Kiro desktop app, you can do the same on Kiro, uh, web on your mobile phone. In that, uh, spreadsheet,

[9:48](https://www.youtube.com/watch?v=5jxA7FRxFso&t=588s) uh, just find one of the QR codes or one of the codes in there that, uh, doesn't have any claimed redemption on the very left, uh, of the, uh, the column, and then just, uh, first claim it. You can just type yes or however you wanna just refer you've claimed it, and then at the end of that same row, uh, there is a URL for redeeming the, the code. So that will take you to the Kiro, uh, web portal. Just log in, and then you'll get those credits there. Again, if you have an existing account, you can use that. You can also

[10:18](https://www.youtube.com/watch?v=5jxA7FRxFso&t=618s) create a new one. The key thing is whichever account you redeem those credits with is what you'll sign into Kiro Crew with, um, in order to utilize the, uh, the credits that we're providing today. And needless to say, uh, just use one row, uh, and, uh, claim one, um, one credit. Yep. Cool. How do you claim again? You just select it and hit that button? Yeah. If you scroll to the, uh-

[10:42](https://www.youtube.com/watch?v=5jxA7FRxFso&t=642s) To the very left, the first column should say redemption. Um, you can just say yes, so that way nobody else, like, you know, conflicts with, with that row. Yeah. And then there's a URL in the far right as well. Uh, one other thing to note is that, um, when you log in and you redeem the credits through the URL, um, the UI will still say zero out of fifty credits used, and it won't show the thousand credits. It's, it's hidden through a s- the-- through a different section on the UI called as bonus credits. So in case you're wondering where did the thousand credits go, it's just, like, right below that section.

[11:15](https://www.youtube.com/watch?v=5jxA7FRxFso&t=675s) Yep. Cool. Um, so once you get all that set up, um, and you're ready to get going, um, there is a repo. Uh, this is the-- where all the source-- where everything that we'll be working through today is hosted. Um, an easy way to do this, if you just Google search Kiro Labs, um, it should be the very first GitHub link, and then within that repo, there should be a, uh, within that organization, there should be a repo called, uh, sample-kiro-crew-app-workshop, or you can just,

[11:45](https://www.youtube.com/watch?v=5jxA7FRxFso&t=705s) uh, type in this whole URL that I have on the screen. Um, so once you do that, um, just, uh, clone that repo into your own specific folder that you prefer, uh, on your machine, and then we'll work from, from that location. We'll go through, uh, there's a, there's an app that we're gonna use to actually go through the workshop and then a secondary app that we'll actually be building, um, throughout the workshop.

[12:13](https://www.youtube.com/watch?v=5jxA7FRxFso&t=733s) So once you've kind of gotten to this step, just, uh, just let me know if you're still having issues. I'll give you all a few minutes to do that. All right. So where do we put the Kiro app? Sorry.

[12:35](https://www.youtube.com/watch?v=5jxA7FRxFso&t=755s) kiro.dev settings account. Where do I put the, uh, this key here? Yeah. So there should be a redemption URL, um, that's tied to this. Okay, got it. So you'll have to click on that. Okay. Um, you can finish it from the phone, and once you log in through the same account, it should be- Okay. -updated. Mm-hmm.

[13:03](https://www.youtube.com/watch?v=5jxA7FRxFso&t=783s) All right. Has anyone installed Kiro Crew already? You can check it. Still downloading? Raise your hands. Still downloading. Okay, we'll give it a second. Yeah. Just a reminder that, like, for the redemption of the credits, you don't need to have Kiro Crew app installed. You can start that in parallel. Um, the Kiro Crew app is required for you to log in and run through the steps of this workshop, and the login that you'll be using is the same account that you would have logged in when you redeemed the credits.

[13:40](https://www.youtube.com/watch?v=5jxA7FRxFso&t=820s) All right, so if you've already cloned the repo on your machine, so the next step is to now add the, the workshop app into Kiro Crew. Um, so open up Kiro Crew, and you will see a, on the left panel, a Discover, uh, option. So as it shows at, uh, step number one there. Um, and then what-- That will open up the, the kind of built-in, um, store for the apps that are shipped with Kiro Crew. So since this app is not shipped with Kiro Crew, we'll need to add it. And

[14:10](https://www.youtube.com/watch?v=5jxA7FRxFso&t=850s) so the, the location that you cloned your app into, you will take that path and then add /workshop to the end. And then there's a database icon where you will-- that you will use to enter that path to add the app to the registry or to the store.

[14:30](https://www.youtube.com/watch?v=5jxA7FRxFso&t=870s) And then once you do that, you'll be able to find it in the library. And then, um, you'll click on Install. You'll get a pop-up that asks you to trust, um, the app. And then once you trust it, you can enable the app. Um, and the name of the app will be Backlog Factory Workshop.

[14:56](https://www.youtube.com/watch?v=5jxA7FRxFso&t=896s) Sorry. So wherever you, uh, cloned the, the workshop, um, it's, it's, it's... Wherever you cloned the workshop, uh, take that path and then add a /workshop at the end, and then you will take that,

[15:16](https://www.youtube.com/watch?v=5jxA7FRxFso&t=916s) uh, and add it to the database. Let me see if I can just share my Kiro Crew from here. Might be even better. Yeah, so...

[15:45](https://www.youtube.com/watch?v=5jxA7FRxFso&t=945s) So on the left side here, you'll see this little Discover icon. Click on that, and then on the top r-right, there's that database icon, click that, and then you can Install from Path. So that path where you ins-- where you cloned the, the repo to, paste that there, and then just add /workshop to it, and then click Install. And then once you install it, you'll see it on the list, um, of apps.

[16:11](https://www.youtube.com/watch?v=5jxA7FRxFso&t=971s) Somebody had a question? But you should see an app on this list. You can just click on, uh, Install, and then once you click Install, it'll take you to a, a page, uh, similar to... Not that. That's the final page that looks like, uh, the details page that looks like this. And then just make sure it's enabled. Um, it'll, it'll likely ask you to trust the app once you do that. And once you get to this state where it's enabled, uh, for you, it will show up on the left, uh, nav bar here as Backlog Factory Workshop. And once you click on it, um, you're essentially good to go. Yeah, I can briefly go about it. Um, so some of the other apps are just, you know, other, you know, uh, versions or, uh, ideas that, you know, didn't make,

[16:59](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1019s) you know, were, were a way to expand your experience with just the chat. So by default, you know, AI, uh, most of the AI agents like Kiro Crew will be a chat. So for some of these, um, for example, um, you know, with really I'll, I'll, I kind of wanna focus on the, th-this app itself. It will take the UI of, um, you know, what, what, what the experience you want to be and kind of customize this. For example, in this workshop, um, this is the steps for the workshop itself. So once you get the app installed, you'll see something very

[17:29](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1049s) similar. Um, and then you can go through the steps. Um, it's completed for me since I've already gone through this workshop. Um, and just kind of click on the, um, Open Guide Chat, and it'll go through the process of actually building the app. So the final app we build will look like this. So, um, the app itself, uh, you know, you define the UI yourself. Because the app is part of our workshop, it's already opinionated. We just defined it. But there is a step towards the end of the workshop where you, you if you want to,

[17:59](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1079s) you can extend the UI yourself. You can add functionality. You can kind of rework it. Um, but it's all, um, the UI is just React or JavaScript and HTML for the most part. Um, and then with, with a back end that, you know, could be in Python or, um, JavaScript. And it is Crew generated. It's Crew generated, yeah. All this was generated with-

[18:19](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1099s) All this was generated by Kiro Crew, like- Yeah ... it was all conversational. Yep. All right, so if you've already gotten to this place, you can open up the Backlog Factory Workshop app. Um, click that. You'll see, uh, something very similar, but without all the checkboxes. Uh, you might already have some of these checkboxed, so go ahead and just, um, you know, uh... If you've already signed in, you can check that off. Um, this should already be pre-filled, um, but if-- Just confirm it's the same location as where you've actually cloned, uh, the repo that I shared, and then you can start working through, uh, these

[18:52](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1132s) steps. And as you work through these steps, I can come around and just see how people are going. So there are three labs. Um, so the, the first step is just, is just to confirm your setup. Um, it's pretty quick, but there are three labs. Um, the first lab is kinda setting up the, the, the, the core of the Backlog Factory. Uh, and then the, the two, lab two and lab three extend that functionality.

[19:17](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1157s) So in the meantime, what we'll do is, like, we'll go ahead and run the steps so that, like, everybody gets a feel of, like, how this is done, and then you can play around with it as well. All right. So, um, if you make it to step three, essentially what you'll see is this, uh, Backlog Factory app, um, with the purple icon, and, uh, it'll have a list of issues that, uh, you know, that are kind of mocked from, uh, what would be a legitimate, uh, GitHub, uh, repo. And so it'll group, um... I-i-- In, in the initial state, this will be blank, and so you'll see this Run now tab that you would click on, and that would run, uh, a few agents and a few jobs

[20:00](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1200s) to end up with this list. And so this list, um, you know, it, it groups them by, you know, what might need triage, uh, what's, uh, in the fix, uh, or review stage. And the more important one is, uh, the one that needs, you know, your opinion. So in my list here, I have about twenty-one of them, and so I can look at each of these, uh, issues, um, and then either choose to, uh, you know, park it or omit it. Um, there's a few other options for where I sort of agree, um, that, you know, whether it's a protocol or there's something else going on. Um,

[20:30](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1230s) there's also some options for rejecting, right? So, uh, this one is, uh, you know, do I agree or reject with this issue? Um, I can mark them. So for example, if I hit Reject, if I hit Agree, um, and then I park, uh... I'm just kinda randomly doing this. And then once I rerun this, um, it would go back and reanalyze this list, and it would reduce them, um, accordingly. So I'll go ahead and kinda demonstrate how step four would look like now. So I'll click on

[21:00](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1260s) Open Guide Chat, and this will start the, a new session where it'll have the pre-prompted, um, uh, steps from, from the workshop itself. And this is, these are the same instructions you would feed into Crew, um, into Kiro in order to build your own app. Um, so this is just an exampl-example prompt of what the next step should be. And from this step, what we're expecting the final outcome to be is that, um, we should see, you know, bugs with real commands and output. The, the,

[21:30](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1290s) the underlying tool, uh, called jot, in case you haven't gotten there yet, um, is a CLI tool. So one of the things that we want to see is, uh, ba-bugs, um, also have the actual real command and output, um, as an example. That way you can make your decision to allow or, or reject it. Um, again, this could be your own, you know, whatever implementation you want. So again, this is just an example prompt. Um, but based on what you're building for your own app, that would be the prompt that you give Kiro. Uh, with the end goal being our own app

[22:00](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1320s) that we can now use to triage our backlog of, of issues. So I'll go back to the session. It's gonna go through. So here it's asking me a few questions, um, and letting me know what it'll do. Uh, it'll remove some files and then run the Kiro Crew CLI command. So this is the s-- one of the slides where, uh, Arundeep mentioned earlier. The apps can also integrate with the Kiro harness. The, the session also integrates with the Kiro harness, so it'll actually go in and, you know, uh, uninstall the app for me and reinstall it with, um, whatever new configuration. So I'll go ahead and

[22:37](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1357s) I'll say yes. Um, we'll do it like that, and then it'll continue building the app for me. So once this step is done, back in the app that we're building, I should see, um, example commands with, uh, for the bugs. So I'll let that run through.

[22:57](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1377s) So window's still going. All right, so now, um, lab-- That step is completed, so we now have two agents. Um, so we have the Backlog Factory, um, agent, and now we have the reproducer, uh, which will help us, uh, with the CLI commands that we wanna see for bugs. So here we should... If we go back to the library, um, it's still showing here, so I think we're fine. So now the changes that we, we asked for it to do, so we see here the reproducer has the CLI

[23:35](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1415s) commands, um, and the output that's failing. Um, so we didn't have this with the initial version that we had. So we've had-- We've now, we have now added an agent to the, um, Backlog Factory app that reproduces and shows us an example output of, um, what the bug, what the bug is doing. Um, so as you are working through this workshop with this stage, you can now mark step four as complete, and then we'll move on to step five. So now step five is, uh, gonna add the

[24:04](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1444s) reviewer agent, um, which will run on a loop. So go ahead and open that or start up that step and let it run through.

[24:37](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1477s) Has anyone finished step three? Step one, still thinking. Step one, still thinking. Quite a while. Yeah. Maybe the Wi-Fi. The Wi-Fi and internet weren't helping us. At least the good news, you can still continue this after. Where do you click to get back to your steps? Um, so the app. So there's the... You should have these two apps now. You should have the Backlog Factory app and then the, the workshop-- Backlog Factory Workshop app. So that's the one. The workshop is the one that has-

[25:05](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1505s) Check the status of the- The trust. Yeah, the trust. Oh, yeah. [unclear]. I think it did, right? Yeah, down. [unclear]. Carrying on. Yep. So just click, uh, my, my view. Do you trust more? Or is it that way?

[25:25](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1525s) It wasn't asking. [unclear]. Yeah, like down there on that same part of the ask link. Um, yeah, it was just asking you a question. Let's go. Okay. Repo is missing a checkpoint [unclear]. Where is [unclear]? All right, step five is done, so I'll go ahead and just say yes. Um, again, it, it shows me exactly what it's gonna do as we're building this app, so I'll go ahead and say yes. You should have a very similar experience as you go through the workshop steps. Um, so we'll let that run.

[26:13](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1573s) All right. Now that it's done, um, I'll come back into the library, and then under the disable section... Uh, well, let's see. Did it not disable it this time? Let's see. Um. Still here, right? I think it takes a minute now. You said-- Okay. Yep. Um, okay, let me refresh just to be safe.

[26:37](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1597s) Yep. Now enable the Backlog Factory. Then now we come in here. Um, so for step five, uh, the outcome was that we'll see, um, some cards in the Ready to merge, uh, pile, and then you'll see the diffs of what the agent is proposing, uh, to, to do, depending on what that issue is, whether it's a bug or a feature request. So if you come back here, and we go to the Ready to merge, which ha-- currently has zero right now. Um, if I did, you know, run a triage and, um, as you work through the workshop, some of the issues that you selected might

[27:16](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1636s) be to a-allow or approve or proceed. Um, and I can find one here and say Agree, and then just let it run. And then now the, uh, agent, once this is complete, the, um, the review tab should have what the, what the diff of the code changes are. Yeah, so as it's running through, um, one thing you might notice on my screen there is that it's also invoking, um, sub-agents. So when I clicked

[27:46](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1666s) on... In the app itself, when I clicked on Run now, once I selected my options, uh, in this, uh, Needs, needs you pile, um, this, uh, starts a session in Crew, and that Crew takes that data from that pile and what options I selected, uh, invokes the backlog, uses the Backlog Factory agent, and that also invokes some sub-agents that were part of the app. So, uh, one of them is the, the fixer agent. As you can see here, it's queued. Um, right now

[28:16](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1696s) my memory is a little tight, so it's, uh, just kinda queued until, until that frees up. Um, but once it frees up, when it's free, it'll, it'll just continue processing. You can also just, uh, stop all sub-sub-processing and just ask it to just run it in the main, main thread as well. But once this is completed, um, we'll see now in this Ready to merge pile of the app that we've been building, uh, well, at least that you would build through this, uh, workshop. Um, it'll have cards for the issues that are ready to merge. It'll give a diff, um, and s-- you know, for you to just, you know, do a final approval of, and then go ahead and get it merged from here. Um, and the, the cool thing about this is, you know, we never had to leave Crew. You didn't have to go open up GitHub. You didn't have to go, uh, look at anything. It was all s-- kind of self-contained within this app view since you were

[29:04](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1744s) able to customize, uh, the UI to, to that specific, uh, job or tasks. All right. Since we're also kind of winding down on time here, um, the last two steps in this workshop, um, kind of invites you to, you know, go through and remix this into your own sort of, um, custom app. Um, you can add lanes, you can maybe tweak something that's already existing, um, and you can also share it. So any app that you develop in Crew can be shared, um, and y-you can just share it by pushing it to, to GitHub, um, and then giving it... There's a manifest that, uh, Crew can write for you,

[29:43](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1783s) but, you know, you can also configure yourself and then just share that with, with other users. So that's an extra step that you can take here. So in, in summary, uh, I know we kind of worked with two apps today. Uh, the main app was the one that we used for this, uh, workshop. The final app, um, that we were building from scratch really, um, is this a-- this view. Uh, as again, as I said, you can, you know, tweak this if you prefer more of a list view, if you prefer more of

[30:13](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1813s) like, uh, lanes. Um, this is kinda like lanes, but it's more like Kanban maybe. Uh, whatever view that you wanted to have. If you wanted to add more functionality, more integrations, um, you can go ahead and, uh, tweak the app as needed. Yeah, so more than a written guide of like how to build this app, we figured it'd be best that we create an app to guide you through the workshop. So that's the two different apps that you see.

[30:51](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1851s) All right, so the Backlog Factory that we built, um, again, tracks every issue in one board. Um, we had about a hundred issues, uh, that we mocked, uh, b-based on the sample CLI app that we, uh, called jot that, uh, we were working off of. It, uh, it first triages in three steps. It kind of reframes the problem to make sure is it a bug, is it a feature request, is it something that needs your opinion, um, or can we go ahead and just start building this, uh, uh, bug or feature request.

[31:20](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1880s) Uh, so the, the, the factory that we built, it then goes and sorts out through a hundred issues. This could be, you know, any number. It doesn't have to be a hundred. It could be fewer, it could be many, many more, uh, based on what that repo looks like. Again, it's just an, an example of how you can build, build an app. And then each of the, the cards had a reason. So it was a board that had, uh, cards that, uh, were s-- uh, essentially ev-- all the issues that we were, were tracking. And so each of those cards had more details about that issue, whether it's a bug, feature request, some more details. In, in the reproducer, uh, step, we had cards that kinda showed which of the CLI commands, uh, had a problem and an example output. And then we also had like a diff view for the cards that were in the ready to merge

[32:09](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1929s) pile. And so as I kinda mentioned earlier, the helpers, um, and also some of these subagents were all working in parallel. So as the main sort of, uh, agent was working through, any, any of the cards or issues, uh, that were part of the, you know, ready to be reproduced, uh, also ran in, uh, parallel. So we didn't have to wait for each issue to, to be reviewed one at a time.

[32:34](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1954s) Yeah, so one of the end states again, um, is you'd had-- you, you, you would, you would have had about twelve bugs in the Fixer review step, and then each of them, uh, in that example that I showed, did have a real command tied to it and what the output was that was classified as a bug just to, you know, just for additional, uh, verification and, uh, visibility.

[32:57](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1977s) And again, the fixer and reviewer ran right in a loop until, uh, it ran-- got to a green state. So once you marked an issue or a card to be reviewed, when you clicked on Agree, uh, the two subagents, the fixer and the reviewer, ran in a loop until we got to the end state that we wanted in order to merge the, the code change that we-- that would fix that bug or add that feature. And again, we, we, we-- the agent never merged anything for us. We, we would

[33:27](https://www.youtube.com/watch?v=5jxA7FRxFso&t=2007s) essentially merge it, uh, after our final review. But you can also-- Again, you can extend this to where if it meets certain checks or certain conditions and just have it, you know, automatically merge it for you as well. Um, again, the, the other... To take this app a bit further, uh, you can make it yours. Uh, you can add some new lanes or some new rules. For example, a, a common one might be like a good first issue to kinda like have it triaged, um, with that sort of label. Or you can come up with any idea that you have, um, in order to, you know, extend, extend the app. So back to the kind of original question of, you know, what is a Crew app and why is a Crew app, uh, you know, important or needed? Um,

[34:09](https://www.youtube.com/watch?v=5jxA7FRxFso&t=2049s) it's because, you know, chats, again, it's just text that you exchange back and forth with an agent, and sometimes that's not enough for what we're trying to do. So in our case here, you know, we could have done this with a chat, but the, you know, context could have been lost. You know, it's, you know, as, as the ch-- you know, chat grew, the, you know, older issues or older cards, you know, might have gotten lost in context. But with this, you know, customized view that we built to what we wanted, we were able to, you know, stay within, you know, our harness and, um,

[34:39](https://www.youtube.com/watch?v=5jxA7FRxFso&t=2079s) not have to, you know, lose context for, for us. And again, it could be a task list, it could be, you know, a ticket queue, um, stages for a board, and in our case, uh, a pipeline. Again, you can share this, clone it to a folder, push it up on GitHub repo if you f- see fit. Um, as you kind of keep building apps, you, you're welcome to share them with all of your colleagues. All right.

[35:08](https://www.youtube.com/watch?v=5jxA7FRxFso&t=2108s) Thank you, all. Um, so the s-source code is, uh, still up on that repo. It'll stay up there, so if you want to kind of continue working on this, uh, lab or share with others, uh, that, that, uh, sample app will remain there. Uh, you can learn more about Kiro Crew if this is your first time using Kiro Crew. Um, again, it's open source, so if you go to the kirodotdev, uh, repo/KiroCrew, um, you'll find all the source code there. Um, and you'll be able to also install it and start using it from the kiro.dev website. Uh, we also have docs. Um, specifically for apps, we have a section in our

[35:37](https://www.youtube.com/watch?v=5jxA7FRxFso&t=2137s) docs that covers the apps that we were talking about today. Um, and also, uh, guess also wanted to, to plug, uh, we do have a hackathon going on right now. Uh, this is our second year doing this hackathon, uh, calling it Kiroween. Uh, we launch it us- on Kiro, uh, right before Halloween on October third. Um, it has some pretty cool prizes, up to one hundred K, uh, cash prizes. I think the top winner can get up to, I wanna say thirty K. Um, so if you're interested in participating in a hackathon for

[36:07](https://www.youtube.com/watch?v=5jxA7FRxFso&t=2167s) Kiroween, uh, go ahead and scan that QR code. Um, it's open from now until around re:Invent week or December fourth, let me say. Um, there's different categories as well, and also tracks if you're a student, um, or, you know, part of a startup, um, or, you know, if you're specifically using Kiro Crew, which we just kinda went through today, uh, there's spec-special tracks for that. Um, and again, some pretty cool special prizes there. So I just wanted to let everyone know about that. And also, if you have any feedback for our workshop

[36:37](https://www.youtube.com/watch?v=5jxA7FRxFso&t=2197s) today, you can also scan the QR code, um, as well and give us, uh, just take a few minutes and, uh, just give us some feedback. Um, I think some people also wanted to get the Ki-Kiroween hackathon, so I'll go back to that.

[36:58](https://www.youtube.com/watch?v=5jxA7FRxFso&t=2218s) All right. Thank you, all. Um- Thanks, folks. Thanks for coming.
