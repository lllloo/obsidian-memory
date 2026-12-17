---
title: "Do it All with Devin — Charlie Meyer & Giovanni D'Antonio, Cognition"
description: Cognition 示範從 Slack 發起審查與回報，並談共享記憶、模型訓練和驗證器的評分漏洞
created: 2026-12-17
updated: 2026-12-17
source: https://ai.engineer/talks/G5HSZdJKzCQ-do-it-all-devin
published: 2026-12-14
tags:
  - coding-agent
  - evaluation
---

> [影片](https://www.youtube.com/watch?v=G5HSZdJKzCQ)，上架日以台灣時間計。AI Engineer 官方閱讀頁由 defuddle 轉存，略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-c357b94e1498afbffb01&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/G5HSZdJKzCQ/hqdefault.jpg)

## Slide chapters

11 slide and demo groups · Timestamps are approximate.

![A highlighted Slack message reports that the request-payment button in preview now requires banking setup. An 11-reply thread appears beneath it, followed by a message explaining that the issue blocks a demo.](https://assets.ai.engineer/sites/aiecode2025/sha256/de8d7e92b0bac135bbed839567740895cec542a8412939e004ab251e0b590582.webp)

Reporting a preview payment blocked by banking setup in Slack 15:35 Santiago can’t demo Request Payment because preview now requires him to set up banking first. He posts in Slack instead of sending a DM. The speaker says Devin automatically picks up the report and starts investigating.

![A Slack message asks whether a pull request follows the team's centralized server action rules. The linked preview describes an organization activation endpoint and six milestones.](https://assets.ai.engineer/sites/aiecode2025/sha256/6db696017a75b7df2c5a6e0a2e2655e1ec5400818627661c6277e1137a9c3e68.webp)

Asking Devin to review an intern’s pull request against server action conventions 16:23 Charlie asks Devin to review his intern’s PR #2373 for approval. He wants to know whether it follows the team’s new rules for centralized server actions. The next day, he asks Devin to run the app locally and send him a URL to try it.

![An open pull request describes an authenticated endpoint, two tables for recording events and payment requests, and six activation milestones. The migration adds tables and indexes.](https://assets.ai.engineer/sites/aiecode2025/sha256/1bc1dbc12b488f54c08e60efc3c21e9344b017cba914528028d80c9b53084327.webp)

GitHub pull request for an organization activation endpoint and milestone tracking 17:05 PR #2373 proposes a staff API for tracking six activation milestones. Charlie nearly dismissed the change on size alone. He describes a review skill Devin built for him and wonders whether his intern reused existing code.

![Below the earlier pull request discussion, a Slack message asks Devin to start the application locally and share a preview link. The pointer rests on the three-reply thread.](https://assets.ai.engineer/sites/aiecode2025/sha256/a3dfe28226a75c888474397dadd26dab65b0086853b81c9ed66d8be71c58d161.webp)

Requesting a local application preview from Devin in Slack 17:11 Below a request to review his intern’s PR, Charlie asks Devin to run the app locally and send him a URL. He explains why nontechnical teammates want a preview. They can see how their edits in Sanity would look in the new design.

![The article introduces mid-training before reinforcement learning. Bar charts show SWE-2 Flash improving on Inkling-Small from 0.9% to 20.0% on Terminal-Bench 4.0 and from 3.2% to 24.0% on FrontierCode 2.0.](https://assets.ai.engineer/sites/aiecode2025/sha256/7c2b647600976c06d4e520aa91fe24ae9d61b7c503df6ff06734019b27346372.webp)

SWE-2 Flash mid-training and benchmark gains over Inkling-Small 23:39 Cognition started with Thinking Machines’ Inkling-Small and added mid-training before reinforcement learning. SWE-2 Flash beat its base model on all three benchmarks, climbing from 0.9% to 20.0% on Terminal-Bench 4.0 and from 3.2% to 24.0% on FrontierCode 2.0.

![Three bar charts compare five models. SWE-2 Flash and SWE-2 respectively score 20.0% and 27.3% on Terminal-Bench 4.0, 60.1% and 73.0% on DeepSWE 1.1, and 24.0% and 23.8% on FrontierCode 2.0. Circles below show relative sizes of 1× and 10.1×.](https://assets.ai.engineer/sites/aiecode2025/sha256/ed89e35b6aa16a836beea6d6e9e3770104ecb8849fda24fecad71245dd2b00db.webp)

SWE-2 Flash benchmark scores and relative model sizes 24:04 SWE-2 Flash is about one-tenth the size of SWE-2. It scored slightly higher on FrontierCode 2.0 (24.0 vs. 23.8) but trailed on Terminal-Bench 4.0 (20.0 vs. 27.3) and DeepSWE 1.1 (60.1 vs. 73.0).

![Side-by-side simulated replays of the same Terminal-Bench task show SWE-2 Flash generating 800 tokens in 4.0 seconds at 200 tokens per second and SWE-2 generating 800 tokens in 13.3 seconds at 60 tokens per second.](https://assets.ai.engineer/sites/aiecode2025/sha256/9c2a7fcd97d1f6a29ef1724cdd1c59385050b8a52cb2fc14d1235f126261d6a6.webp)

SWE-2 Flash and SWE-2 generation speed on Terminal-Bench 4.0 24:36 Cognition replayed 800 tokens from each model’s run on the same Terminal-Bench task. At simulated speeds of 200 and 60 tokens per second, SWE-2 Flash took 4.0 seconds and SWE-2 took 13.3 seconds. Both runs continued past the sample.

![The left plot shows validation loss declining as training progresses from 1 billion to 30 billion tokens. The right plot compares token efficiency against a 1.0 baseline, with different data mixes ranging from roughly 0.8 to 1.17 times baseline efficiency.](https://assets.ai.engineer/sites/aiecode2025/sha256/29a82929abcc3e453608becdd4cd7ab0666c2f5999b6e643df16843ab479c635.webp)

SWE-2 Flash mid-training data mixes, validation loss and token efficiency 25:39 The validation loss curves nearly overlap from 1B to 30B tokens. The token efficiency chart makes the differences between SWE-2 Flash’s mid-training mixes easier to see. The best mixes reach about 1.16× baseline efficiency, while one stays near 0.8×.

![The Origins & Cyber section reports an ExploitBench score increase from 11.3% to 34.8%. It explains the decision to withhold public model weights and describes a proposed sharing program for trusted industry partners and research labs.](https://assets.ai.engineer/sites/aiecode2025/sha256/f647776cd9667c9842ce094ff5b2f1dfa250c8629f0a3f2d231e4c043e7084eb.webp)

SWE-2 Flash ExploitBench gains and controlled model-weight access 30:22 Training for cyber defense raised SWE-2 Flash’s ExploitBench score from 11.3% to 34.8%. Because attackers could use the same skills, Cognition held off on releasing the weights publicly and began building a program to share them with trusted industry partners and research labs.

![Three numbered cards present Scaling Without Slop, System One Models and Rewriting Critical Apps from left to right. A smiling robot beside the cards repeats the first theme in a speech bubble.](https://assets.ai.engineer/sites/aiecode2025/sha256/bb0fa0bf7a2a285aca24835927390b880e4113977730352bc00e464f7a6ff8c1.webp)

SWE-2 Flash video explainer for the AI Engineer Code Summit’s three 2026 themes 31:45 One prompt asked SWE-2 Flash for a cute Code Summit explainer in Cognition’s style. The video pairs each theme with a keynote speaker, then gives a smiling robot the punchline: “scaling WITHOUT slop. got it.”

![A windmill and timber houses with lit windows stand above a small dock on a block-built island. The viewer can orbit, zoom or pan around the scene.](https://assets.ai.engineer/sites/aiecode2025/sha256/d87bec4d4c9b682d4699c75bc38c3a880dcb94cb729e5e59178598ac11244de6.webp)

SWE-2 Flash builds Emberwick, a voxel valley at dusk 33:32 Asked to create some art, SWE-2 Flash built an interactive voxel island in about ten minutes, according to the presenter. Viewers can orbit, zoom and pan around a windmill and glowing timber houses overlooking a dock.

At a glance

### Ideas worth remembering

- A bug-fix workflow needs a destination for the result. After deployment, the agent can return to the original reporter for production verification or update the monitor that raised the issue.
- Separate sessions can act like one persistent teammate when they share a writable file store. In Meyer’s Slack setup, the automation owned that state, and periodic consolidation made related threads easier to retrieve.
- An agent acting with one person’s credentials may be able to read conversations that its audience cannot. Check who can see the reply as well as what the agent can retrieve.
- A reusable PR review can encode the risks specific to a system. For a public API, that can include considering fuzz tests for new endpoints, running two independent reviews and deduplicating findings before a human examines them.
- Faster token generation improves only one part of an agent’s turnaround time. Cognition reported at least three times the generation speed for SWE-2 Flash versus SWE-2, while complete reviews also require context retrieval, code inspection and potentially running checks.
- When a base model has seen little of a specialized workflow, extended pre-training can introduce proprietary examples before post-training emphasizes the desired behavior. Cognition used this approach for work such as bug reviews and Slack interactions.
- A verifier can reward visible activity while missing the user’s actual goal. For a broken payment button, an investigation and a status update are intermediate results. The decisive check is whether the user can click it again in the affected environment.

01 [0:13 ↗](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=13s)

### A 10 a.m. briefing on what slipped yesterday

The trouble with waking up to a mountain of Slack messages is that the rules for sorting them live in your head. [Charlie Meyer](https://charliemeyer.xyz/), a special projects engineer working on Devin Security at Cognition, had given himself another thing to remember. Every time he started an agent session, he had to keep track of which Slack channel, project or Notion document it belonged to.

His first move was to open a Slack channel called Charlie Devin, visible to anyone inside Cognition. He asked Devin to run an automation every morning at 10 a.m. and tell him what deserved his attention that day. [2:44](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=164s)

Devin kept a running list of tasks and blockers, carried forward unfinished work from the previous day and flagged deadlines that looked likely to slip. A hastily typed reminder was enough to add something to the queue. To pick up an old discussion, Meyer could ask for the relevant thread going back to the channel’s creation. That spared him the peculiar chore of asking one agent to find another agent’s session.

02 [4:14 ↗](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=254s)

### Who tells the customer the fix shipped?

A pull request merges. Someone still has to find the original report, tell the person who filed it and ask them to verify the fix in production. Meyer’s name for the engineer carrying those messages back and forth was *meat proxy*. His way out was to teach Devin what outcome belonged to each kind of incoming message. [4:43](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=283s)

- **Bug report.** A person or a monitor raises an issue. The intended outcome includes getting the fix deployed, then following up with the reporter for verification or marking the issue resolved in Sentry.
- **Recurring question.** Devin can find an answer Meyer already gave in another channel. Before reusing it, the agent can check for a newer decision from Meyer, a merge notification delivered by a webhook, or a change in the code or telemetry that makes the old answer stale.

Feature requests made the division of labor especially clear. Meyer wanted to keep deciding whether a feature belonged in the product and what quality bar it had to meet. Once he made that call, he could delegate the implementation and the work of telling customers and internal teams when the feature was available.

The same queue could answer a more useful question than what was due next. Which blocker could he clear in 30 seconds? Devin could consult Slack, Notion and other task sources to distinguish a missing PR review from a merge conflict or a problem that needed a meeting. [7:43](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=463s)

For the missing review, Devin could ping the reviewer itself. A conflict gave Meyer something concrete to work on. A design question stayed on the list for a longer conversation. Each answer identified who could move the work forward.

03 [8:44 ↗](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=524s)

### Teaching Devin what to look for in a public API review

A Slack thread link gave Devin the conversation behind a request. That might include a customer’s description of a problem, telemetry someone had pasted in, or a colleague’s agent asking for help. When feedback poured in from Pylon, Meyer could have Devin group duplicate reports and pass the useful ones into Charlie Devin for investigation. [8:44](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=524s)

Keeping every observation forever would make the useful ones harder to find. Meyer described a background process he called *memory and dreaming*. At the end of the day, Devin could revisit work in the channel, spot patterns across conversations, link related threads and consolidate the notes its agents shared. He could also tell it explicitly that a particular approach was worth repeating. [10:14](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=614s)

His review procedure for the public Devin API started with a brain dump. Keep the code simple. Reuse what’s already there. Then he remembered what made this API different. A mistake in a public endpoint could affect a huge number of customers. For a new endpoint, it might be worth fuzzing it, exercising it with unusual inputs to look for regressions and security problems.

Meyer gave that procedure a shorthand, *scrutinous review*. With those words and a PR link, Devin starts two subagents using different models. Each reviews the change independently. Devin then combines the findings, removes duplicates and tells Meyer which issues deserve his attention. That gives him a place to begin when a colleague drops a bare link into his DMs and asks for a review. [11:14](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=674s)

The agent also knew what to do after a release. When an API Meyer maintained reached production, Devin announced that it was ready and supplied documentation a teammate could send to the customer while the public docs caught up. In another exchange, a colleague’s agent came into Charlie Devin looking for a PR somebody else was working on.

04 [13:14 ↗](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=794s)

### A precautionary version bump and a still-broken button

For the demo, Meyer switched to a separate company environment he maintained. He had dropped a report about a Node.js remote code execution issue involving Brotli decoding into his channel, along with a three-word plea for help. The implied assignment was considerably longer. Check whether any of his applications were exposed and, if necessary, open a PR or bump a version to address it. [13:44](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=824s)

An earlier instruction had already given Devin permission to take a potential vulnerability through to a merged PR. Meyer said the applications turned out to be unaffected. Devin had nevertheless merged a version bump as a precaution, and Meyer then asked it to complete the remaining upgrades. A merged update alone would have told a teammate very little about whether the applications had been vulnerable.

How could somebody scanning the channel tell whether work was still underway? Meyer had taught Devin to react to the top-level message with a construction sign while it worked and a check mark when it finished. The reaction conveyed task status. The thread carried the explanation of what the investigation found.

The next report came from Santiago, a teammate who worked directly with customers. He could no longer click **Request Payment** in the preview environment. Previously, that fragment would have landed in Meyer’s DMs for him to turn into an investigation. Devin picked it up and posted a first pass. Meyer dictated follow-ups into his phone, and the exchange established that the problem was still unresolved. The useful result here was an investigation the two could continue together. [15:14](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=914s)

05 [16:14 ↗](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=974s)

### What was actually in that enormous pull request?

![Below the earlier pull request discussion, a Slack message asks Devin to start the application locally and share a preview link. The pointer rests on the three-reply thread.](https://ai.engineer/api/talk-essay-media/a3dfe28226a75c888474397dadd26dab65b0086853b81c9ed66d8be71c58d161)

Below a request to review his intern’s PR, Charlie asks Devin to run the app locally and send him a URL. He explains why nontechnical teammates want a preview. They can see how their edits in Sanity would look in the new design.

An intern sent Meyer a PR so large that, seeing it on his phone, he nearly dismissed it out of hand. He suspected the intern had written a pile of new code without checking what was already available. Devin had built him a review [skill](https://docs.devin.ai/product-guides/skills) that specifically looked for missed opportunities to reuse code. [16:14](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=974s)

The PR wouldn’t load onstage, but Meyer had the punch line. The bulk of the diff was database migrations. He’d way overreacted. The check for duplicated work was useful precisely because the size of the diff was such a poor way to answer that question. [17:34](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1054s)

For a teammate changing a design or drafting a blog post in Sanity, the question was simpler. What would the change actually look like in the app? Meyer asked Devin to start the application locally and brought up a [live preview](https://docs.devin.ai/work-with-devin/browser-previews) of the dashboard. A teammate could inspect it and ask for changes in the same Slack thread. [18:04](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1084s)

That let the person with the design opinion give feedback without first setting up a local content management system or finding a developer to operate it. Meyer acknowledged that the workflow took some getting used to and might offer little advantage to a solo developer. Its value grew with the number of people who needed to see the same work and weigh in.

06 [20:10 ↗](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1210s)

### A fresh session for every message, with one shared file store

An audience member wanted to know how Devin could recall conversations from months earlier. Was an MCP connector bringing all that history into the model? Meyer’s answer explains how the channel could feel like one continuing conversation even as the agents doing the work changed. [20:10](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1210s)

Meyer configured [auto-triage](https://docs.devin.ai/product-guides/auto-triage) so that every message in his channel started a Devin session. Every session could read and write the automation’s persistent file store. The auto-triage guide calls this shared storage a *scratchpad*. It can hold the identity of the original reporter, links between duplicate reports and a mapping from code areas to their owners. If somebody corrects a mistaken assignment, the automation can update that mapping for the next report. [20:24](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1224s)

There’s an important distinction for anyone trying to reproduce this setup. Devin’s [personal Memory and Dreaming feature](https://docs.devin.ai/product-guides/memory) keeps preferences and project lessons in a Git repository of Markdown notes for an individual user. Automation sessions don’t read or write those personal notes. The state Meyer’s agents shared belonged to the automation itself. The auto-triage guide now marks that feature as legacy and directs new incident and bug-report automations to [Devin Oncall](https://docs.devin.ai/product-guides/devin-oncall).

Access to other conversations came from a separate mechanism. A service user or personal access token let the session act on Meyer’s behalf within the permissions he had granted. That excluded threads he couldn’t enter, but it could include a DM or group chat that other people in Charlie Devin couldn’t read. A team adopting this pattern has to consider both what the agent may retrieve and who can see its reply.

So how does a fresh session know what to do with a PR link? The new message starts the work. The saved review instructions supply the criteria Meyer worked out earlier. The two reviewers can then work independently until Devin needs their findings for a single report.

### How a short Slack request launches two informed reviews

**Earlier instructions** Meyer explains his public API review criteria and gives the procedure a shorthand.

**Automation’s shared file store** Sessions can save what they learn here and retrieve it later.

**New Slack message** The review shorthand arrives with a PR link.

**New Devin session** The session applies the saved review procedure to this PR.

**First subagent** Independent reviews — Reviews the change independently.

**Second subagent** Independent reviews — Reviews the same change using a different model.

**One report for Meyer** Devin removes duplicate findings and highlights the issues worth his attention.

The current request and remembered criteria reach the same session by different routes. The two reviews share an assignment and meet again when Devin combines the findings.

Read the diagram as text
- **Earlier instructions.** Meyer explains his public API review criteria and gives the procedure a shorthand.
- **Automation’s shared file store.** Sessions can save what they learn here and retrieve it later.
- **New Slack message.** The review shorthand arrives with a PR link.
- **New Devin session.** The session applies the saved review procedure to this PR.
- **First subagent.** Independent reviews — Reviews the change independently.
- **Second subagent.** Independent reviews — Reviews the same change using a different model.
- **One report for Meyer.** Devin removes duplicate findings and highlights the issues worth his attention.
- Earlier instructions → Automation’s shared file store: An earlier session saves the criteria.
- New Slack message → New Devin session: Auto-triage starts a session.
- Automation’s shared file store → New Devin session: Supplies remembered criteria.
- New Devin session → First subagent: Assigns the PR.
- New Devin session → Second subagent: Assigns the same PR.
- First subagent → One report for Meyer: Returns findings.
- Second subagent → One report for Meyer: Returns findings.

07 [21:53 ↗](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1313s)

### How much of the wait is token generation?

![Side-by-side simulated replays of the same Terminal-Bench task show SWE-2 Flash generating 800 tokens in 4.0 seconds at 200 tokens per second and SWE-2 generating 800 tokens in 13.3 seconds at 60 tokens per second.](https://ai.engineer/api/talk-essay-media/9c2a7fcd97d1f6a29ef1724cdd1c59385050b8a52cb2fc14d1235f126261d6a6)

Cognition replayed 800 tokens from each model’s run on the same Terminal-Bench task. At simulated speeds of 200 and 60 tokens per second, SWE-2 Flash took 4.0 seconds and SWE-2 took 13.3 seconds. Both runs continued past the sample.

[Giovanni D’Antonio](https://www.giovannidantonio.com/) had also opened Slack one morning to find a demanding request. Cognition’s sales team wanted a model that was much cheaper and faster than the team’s previous work, with an American base model. The research team’s answer was **SWE-2 Flash**. [21:53](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1313s)

Cognition started with a sparse model from Thinking Machines. D’Antonio put its total parameter count at 276 billion. Sparsity matters to the comparison because only a subset of those parameters is active at any given time. He described Flash as roughly a tenth the size of **SWE-2**, with comparable performance on the benchmarks he presented, though he didn’t specify whether the size ratio referred to total or active parameters.

For somebody waiting on a review, the more immediate question was how far each model could get in the same amount of time. D’Antonio reported that Cognition had optimized Flash to generate tokens at least three times as fast as SWE-2. He illustrated the difference by giving both models the same Terminal-Bench task and letting them run. [24:53](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1493s)

The comparison illustrates a familiar annoyance in a live conversation, watching tokens appear while a colleague waits. The speed claim concerns generation. A complete review also involves retrieving context, inspecting code and possibly running checks, so the demonstration doesn’t establish a threefold reduction in total review time.

08 [25:36 ↗](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1536s)

### Why Cognition went back to pre-training

![The Origins & Cyber section reports an ExploitBench score increase from 11.3% to 34.8%. It explains the decision to withhold public model weights and describes a proposed sharing program for trusted industry partners and research labs.](https://ai.engineer/api/talk-essay-media/f647776cd9667c9842ce094ff5b2f1dfa250c8629f0a3f2d231e4c043e7084eb)

Training for cyber defense raised SWE-2 Flash’s ExploitBench score from 11.3% to 34.8%. Because attackers could use the same skills, Cognition held off on releasing the weights publicly and began building a program to share them with trusted industry partners and research labs.

The starting model had already been through pre-training and post-training. What would Cognition add before post-training it again? D’Antonio used the training curves to distinguish two phases of work. The first was **mid-training**, also called extended pre-training. It reused the basic pre-training approach to expand what the model knew. [25:36](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1536s)

In D’Antonio’s mental model, pre-training supplies knowledge and post-training teaches the model which parts to favor in a given situation. The distinction matters when the missing ingredient is experience with a particular kind of work. A model may have seen plenty of code and relatively few examples of how engineers handle a bug review report or work through a request in Slack.

Cognition used the extra training phase to introduce that kind of material, then post-trained the model to put more emphasis on Slack interactions and bug fixes. In this account, trying harder to reward a preferred behavior has limited value if the model has little relevant knowledge to draw on in the first place.

An audience member asked how to tell which tokens were new without access to the original training set. D’Antonio wanted a broad inventory of the original mix, such as whether it included audio, video or code. For the additional pass, he expected proprietary material to overlap less with the original corpus than another collection from the public internet would. That was his reason for accepting a rough inventory. It doesn’t establish that the two datasets were disjoint. [27:46](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1666s)

The team also trained for cybersecurity work, primarily for defense. The same capabilities could help an attacker, a concern that shaped how Cognition distributed the model. D’Antonio said the company kept the weights closed while offering to share weights and training methods with selected teams through a collaboration program. [30:06](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1806s)

09 [30:36 ↗](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1836s)

### What Flash picked up about Charlie from one request

The presenters had one laptop for the demos. D’Antonio sent Meyer a Devin session URL, and Meyer opened the conversation using Devin’s multiplayer feature. That let the audience follow the original requests alongside the artifacts they produced. [30:36](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1836s)

The first request was for a cute video explaining the summit in Cognition’s style. Flash produced a video covering the event, including workshops and keynotes. D’Antonio estimated that this particular run cost a few cents. What amused him was that the model had tried to be funny on its own. For the next request, he made the humor explicit.

He asked for a somewhat funny one-page PDF about Charlie. What could the agent find beyond a job title? The page included a changelog of Meyer’s work and a glossary of expressions he used in a customer project channel. D’Antonio said the single request took about three minutes to produce the profile. [32:23](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1943s)

The best detail was a reference to Meyer’s messages about blockers, the very workflow he’d just spent the first half of the session explaining. The two hadn’t coordinated that bit. A one-sentence prompt could produce a personal joke because the agent could draw on conversations outside that sentence.

After a brief example of artwork that D’Antonio said took about ten minutes, he encouraged teams with proprietary data to try mid-training and post-training on a small scale. He drew a practical distinction between getting an initial training setup working and operating one that can process trillions of tokens.

To show how to try Flash in the version of Devin onstage, D’Antonio opened a new session, selected SWE-2 Flash and asked what the audience should know about it. With the setting on high, the agent began researching the question online. The demonstration stopped there, with the search underway. [34:54](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2094s)

10 [36:12 ↗](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2172s)

### Who knows what a good training example looks like?

If the base model already knew about code and science, what could Cognition add that Thinking Machines hadn’t? D’Antonio placed his bet on the people who know the work. Given a choice of who should train a recipe model, he’d take somebody who’d spent a lifetime building a restaurant over an AI researcher in a San Francisco tower. [36:12](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2172s)

His point was that access to examples and the judgment to select good ones can matter more than an advantage in training mathematics. Meyer’s API review offers a small illustration of that judgment. A generic preference for simple code gets you partway there. Knowing how widely a public endpoint is used changes which tests you’d want a reviewer to consider.

### What Cognition checks in its own defenses

A security question brought Meyer back to the microphone. He described how Cognition uses multiple agents to assess its own systems under different access conditions. [37:58](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2278s)

- **Unauthenticated access.** What can somebody reach without signing in?
- **Test accounts.** Does the application keep one tenant’s data separate from another’s? Can an account move into other parts of the system or acquire privileges it shouldn’t have?
- **Dependencies.** The team examines its software bill of materials, including third-party components and their own dependencies. Meyer described a longer-term goal of mapping those relationships into a graph of the company’s threat model.

11 [39:45 ↗](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2385s)

### Why training data lineage mattered on a two-week deadline

The sales team’s request for an American model came up again in the Q&A. What did that constraint buy Cognition? The practical advantage D’Antonio identified was Thinking Machines’ documentation of where the training data came from across pre-training, mid-training and post-training. It gave Cognition a basis for deciding whether it trusted the starting model. [39:45](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2385s)

There was a deadline behind the choice. D’Antonio said Cognition had spent about five months using post-training to clean up unwanted behavior in SWE-2. He put the entire time to ship Flash at about two weeks. Those durations cover different scopes of work, but they explain why the team wanted a base model it was comfortable using from day one.

A model’s country of origin alone can’t tell an engineer which data went into it. The useful evidence in this case was the supplier’s account of that lineage. Asked whether the geographic requirement would become a standing rule, D’Antonio left that question open and pointed to the role regulators might play.

12 [42:27 ↗](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2547s)

### The hardest part of an evaluation is trusting the grader

The last audience question went straight to the failure mode of AI-assisted evaluation. If a model helps design a task and writes the verifier that grades it, how much confidence should you have that another model can’t earn the reward without doing the work? [42:27](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2547s)

D’Antonio had little confidence in handing that decision over to even the strongest models. An agent can build a mock environment and attempt the task. The verifier has to decide whether the result satisfies the intent of the task. If the scoring rule accepts a shortcut, optimizing for that score can teach the model to take the shortcut. That’s **reward hacking**.

Cognition still does substantial human review and grading, D’Antonio said. He wanted the people designing evaluations to do some of that boring work themselves before trying to scale it up. Attention to detail was important enough that the team looked for it in interviews. [43:21](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2601s)

His [guide to benchmarking](https://www.giovannidantonio.com/blog/science-of-benchmarking-part-1) offers a practical way to make that review possible. Save each task’s input, output, grade, latency, token use and cost before calculating an aggregate score. When two systems disagree on a task, those records let a reviewer investigate whether one system did better or the grader made a mistake.

He closed with a counterintuitive research idea he attributed to Anthropic. Deliberately teach the model to game a reward while trying to concentrate the learned behavior in a limited subset of its weights. Then disable those weights for production. D’Antonio presented this as a possible mitigation for reward hacking, with the reliability of the verifier still an open problem. [44:21](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2661s)

Consider the **Request Payment** report again. A grader could give credit for starting an investigation or posting a thoughtful reply. Santiago had supplied a much better test. Could he click the button in the preview environment again?

### Resources

#### From the talk

- Connect a workspace, link a user profile, start a session with a mention and check how thread syncing and Slack permissions work.
- [Devin Auto-triage](https://docs.devin.ai/product-guides/auto-triage) Documentation [20:24](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1224s)
	Explains the shared scratchpad, duplicate detection and routing behind the legacy automation Meyer used. The guide recommends Devin Oncall for new automations.

## 主辦方機器逐字稿

[0:13](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=13s) Okay. Hi, everyone. Um, I'm Charlie. I, uh, my official title at Cognition is, um, a Special Projects Engineer, but, um, for all intents and purposes, I work on our security product. Um, so all things, um, Devin Security, whether it be, um, code scanning, SCA, SAST, DAST, um, thinking about, um, validation, thinking about, um, and then, like, uh, more forward-thinking things like red teaming as well. Um, but I think today I wanted to show off kind of like the way that I work with

[0:43](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=43s) agents currently, um, specifically in Slack. I think that this is like a really interesting workflow, um, that I've kind of adopted and is particularly collaborative, especially in like, you know, large, large enterprises or large, large environments where, um, context is really important and you want to share context. Um, and I think that this is also something that, like, we then used, um, this kind of pattern to go and dogfood and build products internally that we're going to be releasing soon as well. So I think this is kind of like a hint for the future as, as to how we at Cognition internally are, are, are thinking about interfacing with agents,

[1:14](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=74s) um, both in web, both on Slack, both on, you know, other modalities as well as, um, as I'm sure you can take a guess as to where we're going there. Um, so really, like, this kind of starts with, um, when, once you join a company, uh, th-I just get so many pings. I wake up to like a trillion Slack messages, and it's just completely overwhelming. Um, and I don't really have a place to triage them. Um, a lot of people have their own ways of like making channel patterns and things like that, and it's just kind of frustrating for me. Um, and ultimately, I want my

[1:44](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=104s) agent to just tell me what I want to know, what is important for me. Um, and usually that sits in my head, and I want to offload that, um, as much as possible. Um, and ideally, my agent can do a lot of these things for me because my agent is already sitting in Slack, and so are all the humans as well. Um, and if I don't do this, it just becomes really, really, really, really frustrating and things are all over the place. And so, like, the existing workflow is usually, okay, I have to go and like manage, m-like usually spin up a session, and, and that session is like mentally linked

[2:14](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=134s) to a, to a Slack channel or some sort of project, maybe a Notion doc as well. Um, but it's very easy as, as you get pulled in many directions to just kind of lose focus and, um, and so I was like, I took a step back and I thought, okay, like, how can I, how can I kinda simplify this? And, and how can agents be important in this workflow? I really wanted to like automate this pain away. And so the kind of idea that came, came about is, okay, like, how can I have an agent extension of myself where humans and agents can go, um, learn about my opinions, learn about what I'm

[2:44](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=164s) working on, and then I can also triage effectively like myself and my own life, um, as much as possible. And, uh, so the way that I did this is I just started a Slack channel. This is, this is my Charlie Devin Slack channel. Um, and it's public for anyone w-w-within Cognition. And so, uh, what happens is I, I started by just saying, "Okay, hey, Devin. Um, every morning at ten AM, what I want you to do is I want you to kick off like a little automation, and I want you to go tell me, like, what are the things that are on

[3:14](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=194s) my mind for today." Um, and so it keeps, uh, a list of running to-dos, and it keeps lists of blockers. It tells me, you know, what is, what is particularly co-top of mind that I might have not have done, um, like the day before, or it might be slipping over the task deadline. Um, and so I can also just say things and maybe in the most sloppy English pos-possible, you know, remind me to go do something, and it will just go add it to the task queue. And I think the thing is here is that, like, this is a, a top-level agent that has a persistent memory, so it remembers everything within the

[3:44](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=224s) entire s-- uh, history of my Slack channel, which has existed since, I think, June. And I can go ask it for a thread literally anywhere since the inception, and it'll have the context instantly within the thread. Um, and so this is great, so I don't have to do a lot of, like, chasing of like, um, for example, you have to go ask an agent to go find sessions for the other a- for the other agent, and sometimes it can just be this like sprawling mess of, of communication and, and, and threads. And so if it's all in one place, and Slack is a great place to do that, um, like all agents have incredible tools to just do like

[4:14](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=254s) Slack searching, and it's actually quite, uh, quite good. Um, it's a great place for me to triage this information. Um, and so I think I've kind of, kind of mapped like what are the inputs that I get from Slack to like, how do I think about the outcome? And then I can go teach my, my, my Devin, my Devin agent that monitors this, like, okay, like, you see this thing, go do this thing, right? And what is my ideal outcome? And then the arrow is like me instructing the agent to, to do it, right? So like for a, a bug repor- a bug report ideally gets thrown in there

[4:43](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=283s) either by like some monitor or by a human that like encountered an issue and, you know, ideally, it, the, the fix is deployed, and then it goes back to the human that, that initiated it, or it goes back to like Sentry and marks it as resolved and says, "Hey, this is resolved." So I'm not meat proxying anymore. Like the, the PR has been merged, and then I go back into the channel, I say, "Hey, by the way, the PR has been merged. Can you go verify in production?" No, my agent just goes and does that for me. And so I have like basically taken myself out of the loop, and I am no longer a meat proxy. Yeah. So then the s-- like the second thing is like a general question.

[5:13](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=313s) Um, so like a lot of times there exists things that sit in my head and, and oftentimes I might have responded in some other channel, um, but I haven't written it down in a centralized like kn-knowledge source. But my agent is also in all of the Slack channels that I am in communicating with humans as well. So, um, if someone goes into my Charlie Devin Slack channel, the Charlie Devin can then go and say, "Hey, oh, like I already noticed that you responded to a human with this response, and this kind of pattern matches to that response. So, um, I can get ahead of the game before like Charlie can go and take a look, and I'll just respond with the correct answer." Um, and

[5:43](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=343s) this is, uh, again, particularly, uh, great when you have a, a memory system that lies underneath the entire Slack channel. So, um, you know, maybe I have an edit or an update or like maybe a, a new PR has changed the state. Um, it sees that PR has been merged because like w-we can listen to these webhooks and things like that. Um, and it'll always ensure that it has like the most up-to-date response either from like the human, me, when, when it's like a kind of decision, or like based on the state of the code base or, or whatever telemetry that we're looking at. Um, and then I think this is also the case for like, you know, feature asks and, and

[6:13](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=373s) investigation and triage. Um, all of this where it's like all I have to do is kind of define the mapping for the first time and then tell the agent, "Hey, like, generally this is how you should go think about, um, uh, improving this flow for the next time," um, and then it just produces the outcome for me. Um, so I, I, I go less from being like a, a meat proxy of like bug solutions and like PR merged to just like, "Hey, I want you to just own this outcome for me," and it will do the rest. Um, and, and so like oftentimes, like, um, I, I, I think

[6:43](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=403s) about this like, um, you know, I used to have to do a lot of the work of like, like, uh, of like actually going and thinking through the bug. Obviously, agents have like solved a lot of this. Um, but now I can basically abstract like most of this work, um, and, and take about-- think about like the planning of, of things that agents aren't particularly good at, which is like, should I go build this, right? Um, is this like in line with the product direction? And that's where like I have to-- I can now take the time and, and think about these things. Um, and I delegate the execution and the outcome and like the typical human meat proxying

[7:13](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=433s) of like relaying to, to, to customers and relaying to, um, internal teams that, you know, this feature has been deployed. Um, and so, uh, I can just think about like, you know, uh, uh, my code quality, my, um, like product direction, things like this. So especially for security, where, you know, we want to move really fast and, and, and build products that are, um, that are helping our customers like, you know, defend their systems. Um, I can think about like, okay, what is like the high level direction of this thing? And the, the agent kind of handles the rest. Um,

[7:43](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=463s) and so like I-- this is how I, I really just split it up, right? Um, I think another thing that, uh, is particularly good is because it knows like my task queue, both across like Notion, across Slack, um, and other, other data sources, I can basically just say like, "Yo, what is blocking me right now?" Um, and this could be as like mundane as, you know, I literally need a, uh, a review on a specific PR, and it knows that and can just tell me, "Hey, like this is a quick like thirty-second win. Go ping, uh, I'll go ping this person for you, get a PR review, and then, and then you'll be unblocked on this one."

[8:14](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=494s) Um, and then the other, the other blockers may be like, "Okay, you need to go schedule a meeting with this person and like think through this problem a little bit more." Um, so I can basically kind of just like say, "Hey, like what is like, what is a very quick win? What is like the, the thirty-second get it done?" And, and it'll, it'll tell me like, "Okay, here's, here's how you should think about it. Just pop from the task queue and just like go for it." Um, and so like this is an example of like, okay, like, right, I need a couple PRs reviewed. Like there's a couple conflicts. Like I can go just deal with this, um, and, and, and have fun. Um, and so I,

[8:44](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=524s) I think a couple things that I have, uh, I have learned that are like particularly good about this, this, th-this workflow, um, is that like because Slack has all of the context, um, I can just like link threads to my agent and it just has all of the entire thread, uh, in there. And so I will have, you know, the-- As you can see, Ashwin has also picked up on the Ashwin Devin. Um, so sometimes we'll have like the Ashwin Devin go to the Charlie Devin and, and like go do some work, and maybe the Ashwin Devin has like Ashwin's extension of his brain in there. Um, and then like we can kind of communicate in

[9:14](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=554s) some like weird amorphous, like out-of-body experience. Um, but, um, then like, uh, uh, this can take in threads from, from context from customers. It can take in threads from context from like, um, telemetry that gets pasted into Slack. Um, oftentimes, I, you know, I see a lot of patterns where people post like fire hoses of, from like, like Pylon to customer feedback. I can directly like triage and deduplicate all of the, um, the things that come in from Pylon and then say, "Hey, like go, what is actually useful?" And then it

[9:44](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=584s) gets put into Charlie Devin, and then my agent goes and takes a look at it. Um, so, uh, all this to say is like I work in Slack because that is where all the context exists. And then I have like, I give Devin the power to, to, to see everything that I, uh, act, uh, that I can see. It basically just acts as me, and it gets significantly smarter the more access it has. Um, and then I think the second piece that's really important, um, is shared memory. So, um, like I mentioned, um, like this like large Slack thread has

[10:14](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=614s) a persistent memory system that, um, Devin can like add to and append to, and then will also, like on occasion, it will go back and do like this thing called like memory and dreaming. Um, but basically, what that means is like at the end of the day, it'll go through and it'll s- it'll like look at all the work that I've done in that Slack thread and it'll say, "Hey," like it'll say like, "Hey, you know, I've, I've seen a couple patterns across this. Maybe I'm going to link these threads together. I'm going to consolidate the memory system so things don't get bloated and it's easier for me to search." Um, and then, um, then

[10:44](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=644s) I can go tell it to do a thing or like I liked a specific pattern, and it'll go remember that for the next time. So I think like a great example is, um, I started to build like my PR review workflow because I was like asked to go review this thing, and I, I basically just like brain dumped all of the things that I care about for this specific like, um, the, the De- the public Devin API that I maintain. Um, and I was like, okay, like what do I care about in, in the public like API? Like, okay, I care about like high code quality. I care about like don't repeating myself, like keeping it simple. Um, and then I think

[11:14](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=674s) I, I really realized that like, oh, you know, sometimes when people make changes in, in the public API, they don't, they don't realize that like the, the blast radius of this change, if we mess it up, is like, you know, uh, millions of customers having a, a poor experience, right? Um, and oftentimes, like you should go and like maybe even fuzz the, the, the new endpoint that is created to ensure that we're like, we're not introducing regressions or introducing security vulnerabilities. And so now, like I say, I, I tell Devin like, "Hey, when I say scrutinous review in the future and I throw in a PR link, do this." And so like my current flow is I say like, okay, like,

[11:44](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=704s) uh, run a subagent with like Opus 5.5 and then run another subagent with, with Astra. Um, and then w- I want you to do like independent scrutinous reviews, come back together, deduplicate your findings, and tell me what's important, um, so I can go and like actually think about this PR. And this is especially important, um, when I like, you know, people will kind of just like throw something in your DMs and be like, "Yo, review please," and you have literally zero context. Um, very frustrating experience, and this can kind of like de-risk a lot of that. Um, 'cause oftentimes, you know, you can go back and just-- It'll catch

[12:14](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=734s) something very obvious and give you like, "Hey, take a look. Maybe buy yourself thirty minutes and like get a coffee or something." Um And, um, so, like, I have done a lot of this, um, and like, like I mentioned, um, with agents being able to, like, communicate in Slack, then it'll also, like, respond, um, on my behalf and tell about milestones. So especially for me, it's like, okay, I, I was like, you know, maintaining this API, and it just got shipped to prod, and then, um, it went on my behalf and then said, "Hey, like, this is, uh,

[12:44](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=764s) this is ready to go. Here's some docs, by the way, that you can send to the customer, um, to tell them, like, w- about this new API before we update our public docs." Um, so that's, that's really great to get to, like, remove me out of the meat proxy loop and just, like, um, take away from the low-hanging fruit. Um, uh, that's not important. Um, and then I think the best part here too is that, like, people will also jump in with their agents. So here's, like, Jorge jumping in with his agent, um, speaking on his behalf, um, into my, into my Charlie Devin, asking for, like, the PR,

[13:14](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=794s) um, that someone else has been working on. So it's like this, this really fun collaborative experience, um, where, like, agents are communicating to agents. So, um, that's, like, kind of my spiel, actually. I'll, I'll kind of show off, like, uh, before we, we, we give that, uh, that QR code, I'll show off, like, my workflow in a kind of a, a, a demo environment of, like, a, like a separate company that I, I, I kind of like maintain, um, just to show, like, um, some, some interesting patterns and, and, like, the, the real human agent communication that I do. Um, so I think a great example is, like,

[13:44](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=824s) um, there was the, the, the, the Node RCE with Brotli, um, uh, decoding, and I literally just tell Devin, and I throw it in my, in my, in my Charlie Devin, and I say, "Yo, please help." Um, and I-- basically, like, the, the implication here is like, yo, can you go figure out, like, are any of my applications vulnerable to this thing? And then if so, can you, like, go and open a PR or do a version bump or, or whatever is necessary to remediate the, the vulnerability? Um, and it's really good, uh, to the point that

[14:14](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=854s) I, I-- it just, like, goes and, and, and spins thing up, spins up some things, um, and it, it literally without me asking, because I already have instructions to trust that if it sees a vulnerability that we, that we could be potentially vulnerable to, I trust it to go all the way to a merged PR. Um, and you can see it just, it just merged a version bump just in case, um, even though we actually weren't actually vulnerable, thank God. Uh, um, and then, yeah, I told it to, to merge and do all the version bumps, and then when it was done, so other people know that, like, you know, uh, the world is good, we're not

[14:44](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=884s) burning, uh, it just, like, hits a little check mark, uh, response there, uh, which is super great. And that was something that I told it. I was like, "Hey, I need to know-- I need to let other people know, um, the current status of work," and the best way for, for them is, like, top level, it's, like, check or, um, the other guy is, I like this construction thing. So, like, work in progress if the agent is still, like, working on a task, um, it'll do that. Um, and then I think, like, the, the final, like, powerful thing that I've, I've unlocked, um, here is it also

[15:14](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=914s) kind of empowers, um, non-technical people on your team to, like, use your brain and use your, your, your setup and learn, um, and then also potentially, like, contribute or get a head start on a feature that you haven't thought about. Um, so I think, for example, like, um, Santiago, this guy, he is a, um, he's like a non-technical person. He, he leads a lot of, like, the business, um, end of things and works directly with customers, and he's just like, "Yo, dude, in preview, I, I-- in our preview environment, I can't click Request Payment anymore." Um, and so, like, usually what that would be-- what

[15:44](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=944s) that would have to be beforehand is he would DM me that, I would take that, and I'd be like, "Oh, this is, like, a completely amorphous request. I have no idea how to respond to that." But automatically, my agent just picks up the work, um, and starts investigating into it. Um, I even like-- it, it gives me, like, a, a little, like, first pass at it, and then I just get lazy and, and start speaking into my phone.  And then it just reads what I'm, what I'm speaking, and then, like, oh, yeah, looks like, um, it hasn't been resolved yet. Um, and so, like, we worked through this.

[16:14](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=974s) Um, and then I think the final part of, like, really how do we empower, like, not, uh, like, people to collaborate together, um, I kind of, um, two more examples here, this is just from, uh, yesterday and today, is, um, the, like, PR review. So I showed off, like, my PR review in, in, in Cognition, but it's kind of, like, locked down, um, but I'm more willing to show this off. Um, so this is, like, me, um, this is me. I have, like, an intern rule, and, uh, I'm very scrutinous of, like, intern PRs, and he sent me, like, a thirty, like, a

[16:44](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1004s) thirty thousand diff PR. Uh, let me see if I can show this. Uh, I don't know if I'm logged in. Maybe. Um, and so, like, I look on my phone, and I see... Let's see. Oh, it's not loading. You slow internet. Ah.

[17:04](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1024s) Oh, well. It's not loading, but, um, I see a gigantic PR, um, on my, uh, uh, sitting in there, and I'm like, oh, my God, what did you-- what the hell did you just slop up, right? And, like, instinctively, I'm just like, okay, let's, let's just, like, disregard this completely. Um, but I have, like, my intern review, um, and my intern review, uh, effectively, like, an agent skill that, like, De- uh, Devin built for me already. Um, I have, like, my knowledge of, like, okay, um, this intern probably, like, didn't think critically about, like, reusing existing code.

[17:34](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1054s) Um, but turns out he was actually really smart, and it was just a bunch of database migrations, and I way overreacted. So that was great. Um, and then finally, I think a, a very, a very fun, fun, like, um, like, teaser is, is, um, uh, especially again for, like, non-technical people, um, they want to, like, do things like iterate on, um, iterate on our front end or iterate, like, just, like, change things around in Sanity and, like, and see how it looks in, in the new designs. Um, they want to write blog posts and things like that. And, like,

[18:04](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1084s) typically, what this would require is, like, you standing up a whole, like, Sanity instance and, like, people and logging in and dealing with, like, the-- dealing with that or, um, you would, like, I don't know, go have an entire developer own your, like, CMS system or your front-end system, or you would buy some external thing. But, like, really it's, it's just as fast as, like, I tell Devin, "Yo, can you start the application locally?" And then I just tell and, and people can go and collaborate in this thread, and we will work together, um, and you can, like, see, and we can just directly work on the dashboard right now. So, like, I have a live preview going, and I could,

[18:34](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1114s) uh, have my non-technical person go back into this thread, say, like, "Oh, I don't like this. I don't like this," and it, it'll-- we can all work collaboratively together all in one place in Slack where all the context lives. Um- And I'm empowering people with my extension of my brain and all the things that I care about. So, um, if something gets shipped, I'm at relatively high confidence that this is, like, a PR that I would, I would really like. Um, so yeah, that is like-- that's how I think about building with, uh, building with Devin, building with agents in Slack. Um, I would definitely try, uh,

[19:04](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1144s) out this workflow. It's, it took a little bit of time to, to adjust to. Um, and I think, you know, I think for like solo, solo development, maybe this isn't the best pattern. But, um, as you, as you start, like, mingling in threads and as you start, um, having more people that you need to collaborate with, I think this is incredibly powerful. Um, so yeah. Um, uh, with that, I-- there is a, um, before I hand this off to, to Gio, there is a, um, a QR code here. Um, and if you sign up, this will give you, um, like,

[19:34](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1174s) uh, uh, a code. And then if you sign up for a, I believe, uh, a Pro or a Max account, you can apply the, the code that you're, that you're given there, um, during Stripe Checkout. Or if you already have an account, um, you can apply it in your, in your billing settings. Um, so this will give you like a free two hundred dollars in, in credits. Um, so I'll, I'll leave this up there for a little bit before we, uh, before we hand it off to Gio, who will talk about some fun research stuff. Yeah. Um, and while, while you do that, um, curious if there's any

[20:04](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1204s) questions. Uh, I know I kinda just like blazed through things. Yeah. When, when you said that it has access to your entire Slack since June- Yeah. Are you doing something for memory? Is it using it from the MCP? How are you bringing over content?

[20:24](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1224s) Yeah. Um, yeah. So the, the question was, um, like, how does the memory work? Um, do I give it access to MCPs? And like, how do I-- how, how does it know everything all the way back from, from when the Slack channel was started? Yeah. So, um, like, tactically, what I did was I set up like a, an auto-triage automation on top of the Slack channel. So every single Slack message kicks off, um, a Devin session. And then that auto-triage automation, um, has a persistent file store, um, that all agents can then go and write to. Um, so that's like

[20:54](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1254s) the, the memory that every single agent that gets spawned off because of the Slack message, uh, has access to and can, like, read and write to. Um, and then secondly, that, uh, that Devin that is created, um, basically has like a, like a service user or like a personal access token, basically, that can like act as me. So anything that I have granted access through the platform, it can also do as me. Um, and this is great because this is also like a, a governable system, right? Um, so it can't go in and look at threads that I shouldn't be in. Um, and but it can also look at threads that, uh, maybe other

[21:24](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1284s) people aren't able to see and things like that. So, uh, if I have like a-- if I have a DM, I could reference a DM or a group chat, I can mess-- uh, reference a group chat, uh, and some people might not necessarily be able to see that. Um, so it like truly acts as me. Um, so yeah.

[21:46](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1306s) Sweet. All right. Thanks, folks. All right. This is awesome, and this is how we, by the way, work at Cognition. So yes, definitely check out a bit about Slack and, uh, a bit about, like, the way we apply AI to our every day. Now, what I want to talk is, uh, a step, a step before the application layer, which is like the intelligence layer. So at Cognition, we have a, a team, a

[22:23](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1343s) research team, and our whole goal is to train and give, like, very smart and cheap tokens to all the folks, uh, that then build applications on top of them. So one thing that I want first to give you is this QR code. Uh, if you scan this QR code, you will go to the, to a blog post. This is the blog post of our latest release, which is called SWE-2 Flash. The whole point of this model,

[22:53](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1373s) um, where is it? Here. Okay. SWE-2 Flash. Okay. The whole point of this model is, uh, being cheap and being extremely fast. So one day, I woke up, I opened my Slack, like Charlie did, and the salespeople were like, "Dude, we need a model. It needs to be way cheaper than what you built so far. It needs to be way faster than

[23:23](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1403s) what you have built so far, and it needs to be fully American." And I was like, "Okay.  This is not exactly how model training works, but let's make it work." So we took a base model called Inkling. Inkling-Small is a model from Thinking Machines. It has a parameter count of two hundred and seventy-six billion parameters. Uh, it's obviously like really, really sparse. And by sparse, it is basically

[23:53](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1433s) like how many of these parameters at any point in time are actually active? How much intelligence am I using at any point in time? We chose this model because it was basically the frontier at that time for a very z-- small American, uh, uh, model. And then we were like, "Okay, how much can we push it?" As you can see from the benchmark scores, uh, we pushed it a lot.  So SWE-2 Flash, uh, is basically one-tenth the size of our

[24:23](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1463s) other models, SWE-2, and has very, very comparable performance. What does this mean? So obviously, really smart. You can see this number, you can be impressed, but what does it mean in, uh, the every day? So first thing that it means is generation speed. So SWE-2 Flash is, uh, uh, extremely quick. And, uh, we made sure to optimize the inference to be at least three times as fast as SWE-2. So this is obviously a

[24:53](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1493s) demo, uh, picking like a real task, uh, on Terminal-Bench 4.0 and just letting both models run with it. You can clearly see the difference in speed. Why does this matter? Because if you are on Slack, or if you are doing PR reviews, or if you are collaborating with another teammate, you don't wanna wait inference to happen. Okay? Like, I think one of the most frustrating things that I've had living every day

[25:23](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1523s) and trying these models every day is just literally wait tokens to appear on my screen. This is a terrible expe-experience, and we want to minimize it as much as possible. So how did we train it? How did this happen? Oh, wow. I was talking really loudly. Um, so these are pretty curves, okay? And what we're trying to say here with pretty curves is that we had two steps during training. So we have the base model. The base model, it has a pre-training and post-training, and then we start having like to post-train it again. Before further

[26:05](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1565s) post-training, we added a step called mid-training or extended pre-training, in which we basically did, uh, a new version of pre-training that uses the same, uh, principal components in order to extend the knowledge of the model. So one easy mental map that helped me while I was learning all this stuff is that you should think about pre-training as a way to give knowledge to

[26:35](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1595s) the model. Okay? It just gives knowledge. This knowledge has-- is all the same. To the model, like, I don't really... The, the model doesn't really understand, okay, this knowledge is more important, this knowledge is less important. Then during post-training, we try to make some part of this knowledge more important to the model and some part of the, of the, uh, of the knowledge less important to the model. But if in the first place, the model didn't have that knowledge,

[27:05](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1625s) you can do as much post-training as you want, it wi- it will still not work. And so what we did is going back to square zero, do further post-training, teach it like new abilities, such as like the bug review reports or how to deal with Slack, right? Like, these are not data that  are easily available. Um, and then we post-train on top of it. So we told, we told the model, "Slack is really important.

[27:35](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1655s) Bug fix, bug fixes are really important." Uh, is that a question? Yeah. Questions interact- Yeah, yeah, yeah. Please. Yeah. So when you did the pre-- pre-training- Yeah. Do you need access to the original training-- pre-training set, or do you just create your own? Because don't you have to repeat it or something? Yeah, yeah. That's a, that's a very good question. Yeah, that's a very good... So the question was, uh, if you're doing mid-training, and so you're repeating pre-training, aren't you worried that you're gonna repeat the data and then, like, the model is gonna become stupid, I guess?

[28:07](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1687s) How, how, how do, do you keep track of roughly how much was the pre-training original- What's that? -pass and then how much is new versus retraining original again? Yeah. So how much... Yeah, how much the new pre-training actually, yeah. Um, the answer is yes and no, in the sense that you need to have a general understanding of what your original pre-training was doing. So like a general understanding can be, okay, this model had audio files in original pre-training. It had videos, it had some coding, right? So it's very, very general. It's just

[28:46](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1726s) like a general direction. Uh, but then the mid-train tokens, the reality is that it's unlikely that you're gonna repeat the same, right? Like you are probably... when you do a second pre-training, you don't look on internet, right? Like, you use proprietary data. Um, and so you can take an open source model, add up your proprietary data. You can do that through post-training or mid-training. Mid-training is way more efficient, and then you do post-training on top of it.

[29:17](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1757s) Um, so you don't really need to keep track super, um, precisely, but you need to have a general understanding. Perfect. Awesome. Then, um, one thing that now you all have on your, uh, new Devin is the ability to access SWE-2 Flash and play with it. Uh, as well as play with the other modes a-and other routers that we have available on Devin. One thing that, uh, we noticed while training this model is obviously that models are becoming better and better at cyber capabilities. And, uh, this is kind of becoming concerning. So concerning that at Cognition,

[29:59](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1799s) we literally are putting our best engineers on, uh, our security products. And, uh, and it's, it's something that also in research we're taking really seriously. Uh, so we did, uh, do a lot of cyber training, and the reason was like mari- mainly defensive purposes. But when you activate that word, then you open that Pandora's box, uh, it can be used in both ways. And so in this case, we like closed the, um, closed the weights, but having a program through which with like some particular teams and some particular

[30:36](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1836s) startups or enterprises we can collaborate on, and we will share like completely like our weights and our process. So yes. Now, I want also to show you a few things that Flash created. So the first one I was like, "Hmm, maybe like- I should show a video? Question mark. So b-by the way, this is a f-functionality of Devin called multiplayer. So since we couldn't have both

[31:06](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1866s) laptops, I just sent Charlie my link, my URL. Charlie just opened it and could see my conversation. Um, and so I just ask, "Create a cute video explainer of, uh, this, uh, Code Summit and use the Cognition style." And basically what it did, I-- There is nothing else. I literally just asked this. I literally just asked this and went on and created an entire, an entire video on, uh, what, what is this summit about,

[31:36](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1896s) what does it do, uh, what is in there. There is workshop, keynotes, um, and whatnot. And like, it's really cool because i-- you can see some glimpses. This is SWE-2 Flash, by the way. This is an extremely cheap model. This thing costed like, uh, some cents. Like that's it. Like, uh... And it was really impressive because then it, it had like some glimpses all, "Oh, is this [unclear]? I'm gonna kill it," right? And it was, uh, it was funny to see like the

[32:06](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1926s) model just trying to be funny and understand user intent of what I wanted this presentation to be. And it's very cool to see also, um... Where is the Charlie, the Charlie one? Oh, yeah. Okay, perfect. I asked it, "Can you..." This is also another one-shot prompt. I was like, "Can you create a one-page PDF of Charlie and, uh, make it somewhat funny?" And, uh, it just went on and said, "Hey, who is Charlie? A special project engineer who joined in April, headed the Devin Security." W-- And then I was like, "Okay, that's cool." Changelog, this is all that he has done so far, which is like very impressive as all AI

[32:53](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1973s) engineers know is like in terms of like context management. And then it was like speaking Charlie, a glossary, and, uh, Charlie likes to use these, uh, these,  this term in a customer project channel. And, uh, it could pick it up one shot in three minutes, [unclear], and just made fun of it. And, uh, you can notice like the blocker's message that it's actually

[33:23](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2003s) happening. We did not coordinate at all. This is one example of SWE-2 Flash in action. Obviously, SWE-2 Flash is also like a good, I guess, a coding and general like understanding. This also like took like ten minutes to do. And basically, what SWE-2 Flash was doing is just create some art of some sort. Uh, and, uh, it just went and did it.

[33:55](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2035s) Perfect. Um, I think that's, that's it. Uh, if you have any question, please like feel free to ask. But in general, what I would like you all to take away with this is that models, extremely small, extremely small models are becoming more and more efficient. And, uh, as they become more efficient, they are also easier to train. And if you have like your own, uh, proprietary data, it can actually be

[34:25](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2065s) extremely impactful to do a phase of mid-training and post-training to help out. There are some tools online. In general, like you can just create your stack with Claude. It's not super easy if you want to do like trillions and trillions of tokens, but again, like you can start and get started small. So thank you all. Thank you.

[34:50](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2090s) Can I [unclear] Devin [unclear] SWE-2 Flash? Yeah. Yes. So how can you use SWE-2 Flash in Devin? So you go in a new session. I don't know which org are you. And then you click SWE-2 Flash. You have slightly less action, and then you say, I don't know, like, uh, "What should we tell our crowd about SWE-2 Flash?" Uh,

[35:27](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2127s) and it just goes and he's like, "Okay, I, I probably want to be like really smart. I need, I need to make sure, since I, I put high, I need to make sure that the crowd, uh, it goes and knows everything about SWE-2 Flash," and so it's gonna go and research online. So this is how you can use it. I think you should have-- all of you should have it on your laptop. And do, do you need again the QR code? Let me just

[35:55](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2155s) go back here. Yeah. Perfect. Awesome. Are there any question? Research, non-research, curiosities, fun facts, stories? Yeah. Based on like your, you know, how you trained it, um, you said you did a bunch of like scientific and, uh, other code samples and stuff like that. Didn't Inkling-2 Small already have a bunch of that kind of coding and scientific information?

[36:30](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2190s) Yeah. So like... Or did you have to curate what you thought they didn't have or, uh? No. So thi-this is a great question. So, okay, you did all of this stuff. Y'all are smart, but also like Thinking Machines is smart. So how, how is it better? Um, the reality is that being smarter is not as important while training model as the data you have access to. And so like in general, um-

[37:01](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2221s) If you have a taste on the type of data, right, it's extremely important. So I would bet that someone who has spent, uh, all of his life, um, creating a restaurant is gonna create a better model to, uh, create cooking recipes than some AI researcher in the high tower in San Francisco. So the reality is that your experience on what looks good, as well as the data

[37:31](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2251s) you have access to, are way more important than all the math you can do, by far. Yeah. The math is available online. There is, like, Tech Report, uh, Kimi, Moonshot, and all those guys are really smart. So the, the math, the math is open at this point. Yeah.

[37:53](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2273s) Yes. Like, it was more like a security question. If you could tell me what the red team does. Oh, uh, I can't.  Um, I, um... Yeah, we are, uh-- We work with-- We have to, like, work within, like, legal boundaries. Um, I think, like, the-- I, I will say, like, um, the, the quickest way that you can, like, uh... This is, like, unofficial, obviously. But like, you know, uh, [unclear] DeepSeek is, like, open and available, right? Um, but, like, generally, the way that, like, we at, at Cognition are, are thinking about, like, security is that, like,

[38:28](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2308s) um, attackers are going to attack you with the absolute best stuff. Uh, so you should yourself, if you are not already, attacking yourself with the absolute best stuff that you currently have access to. Um, and then use many, many agents to do that. Um, what we do is we do, like, um, tests of, of, like, unauthenticated access. We also, you know, give agents access to, um, like, test accounts, and then we want to look for, like, uh, cross-tenancy lookups and things like that. Um, we look for lateral movement. We look for, um, um, like, uh,

[38:58](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2338s) privilege escalation and things like that. Um, and we even think about, like, you know, like, um, what are our third party or, like, even fourth party, um, fourth party-- Like, we, like, look through our entire SBOM, basically, and we're like, "Okay, like, uh, can we build a graph describing the entire threat model of our company, potentially? Um, how everything connects." Um, that's like a very high level about, like, how we-- what, what we do within, like, our harness to, to, um, to red team it properly. But, like, um, I, uh... Like, great places to start is there are like, uh, plugins for, like, Strix or, um, or

[39:28](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2368s) [unclear], and you can, like, plug in most models into those. Yeah. Back around. Um, why did you make it fully American, and is that gonna be the standard going forward? And also, what challenges did that present?

[39:54](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2394s) Yeah. So the que-question was why fully American? Um, so there are a couple of things. Uh, the first one is that the fact that it was created in America does give you a general sense of what training data were used. So I think one problem the way-- that regulators are finding is that obviously, like, it's really, really hard to access the lineage of the data that a model, uh, has w-gone through. And one thing the Thinking Machines did really well is to have the lineage really clearly spelled out in

[40:40](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2440s) case you were doing, like, large, uh, pre-training, large, uh, large mid-training, large post-training. And so it was really, uh, easy for us to say, "Okay, there is no weird stuff in here." Right? And I think in general, you can post-train a model to clean up the weird stuff, but it just takes so long, right? Like we did that for SWE-2. We really made sure that was, like, extremely cleaned up, but it took us, like, five months, right? And so if

[41:10](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2470s) your question is why fully American is that-- By the way, this model was shipped in, like, two weeks. So, uh, we were on a time crunch, and we were like, "Okay, who can we trust from moment zero? Okay, TML." Uh, and then we, we went with it. Yeah. Um, for the second question, which is, is this gonna be a standard going forward? This is to regulators to decide. Um, it definitely does

[41:40](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2500s) feel that this race is, uh, on some things a race to the top, on other things a race to the bottom. And, like, training data and safety is, uh, not taken seriously at the same level by all the parties involved in the race. Yeah. So it will be on regulators to decide. Um, yeah. Did I answer your question? Okay, awesome. I'm g-

[42:24](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2544s) Matt is getting a workout. Thank you. So I've got a question more related to eval design and specifically, uh, AI-assisted eval design. So I was wondering, in your perspective, how good, uh, AI-assisted eval design is right now in terms of how much you can trust that they're gonna have high-quality verifiers that don't lead to reward hacking, et cetera, et cetera.

[42:51](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2571s) That's a good question. Um, the reality is that you can't really trust any model right now, from the smartest to the not smartest.  Um, verifiers are extremely hard, and that's probably the main component of, uh, closing the loop, right? Like you do a task Once you do the task, uh, is it easy to arrive at the point in which a model is doing the task? I think so. At this point, models are really good at creating environments. They can mock

[43:21](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2601s) environments, whatever. So the task, you do it, and then at some point, you need to grade the task and see how well it did. Um, there are two ways in which you can do it. It can be a human that grades it, and you will be surprised about the amount of human review and human grading that we do internally. I think it's extremely, extremely important to be like yourself for as much as, as boring as it is. Actually, one thing that we look for in

[43:51](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2631s) our, like, interview process is, like, the attention to the detail. And unfortunately, we're not at the point in which you can delegate the attention to the detail, um, to a model. So a lot of human review, a lot of human grading, and then you try to scale yourself out. The second part, uh, kinda still, still a bit clunky. Wa-was it also about AI safety? Did I hear correctly? Okay. Um, but

[44:21](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2661s) yes, uh, evaluation is probably, like, the biggest problem right now. Um, and, uh, on the reward hacking point, there are ways in which, like, you can avoid reward hacking. There is this beautiful blog post from, uh, uh, our friends at Anthropic that talks about, like, GRAFT. And basically, what they try and do is, uh, actually teach the model to reward hack on purpose, but make it, like, localized

[44:50](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2690s) only in some parts of the weights, right? It's a, it's a public blog post. And then at the start or at pro-- in prod, you just turn those weights off. And so it's almost like as if you did, like, surgery and took away the, the ability to reward hack. That's, that's one thing that is cool. Uh, there are other, uh, possible, um, yeah, things you can do for reward hacking, but it's a big one.

[45:18](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2718s) I think they wanna get started, uh, building with Devin. So, uh- That's awesome. Yeah. Send feedback. Awesome. Thank you all. Thank you. All right.
