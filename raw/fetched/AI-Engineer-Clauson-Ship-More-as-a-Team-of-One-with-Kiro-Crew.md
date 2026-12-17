---
title: "Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro"
description: Doug Clauson 回顧個人並行開發的經驗，說明如何分派任務、處理審查分歧並試用合併後的成品
created: 2026-12-17
updated: 2026-12-17
source: https://ai.engineer/talks/dhlpFrzDyoU-ship-more-as-team-one-kiro-crew
published: 2026-12-11
tags:
  - coding-agent
  - automation
---

> [影片](https://www.youtube.com/watch?v=dhlpFrzDyoU)，上架日以台灣時間計。AI Engineer 官方閱讀頁由 defuddle 轉存，導言從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-ef1fe1ae51c80513c7c1&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Doug Clauson describes how the Kiro Crew team went from one agent session per developer to more than 50, what kept bringing work to a halt, and how the team changed its tests, reviews and release checks to keep up.

![](https://i.ytimg.com/vi/dhlpFrzDyoU/hqdefault.jpg)

## Slide chapters

16 slide and demo groups · Timestamps are approximate.

![An audience question asks who believes they are getting everything they can from their agents, with the key phrase emphasized in purple.](https://assets.ai.engineer/sites/aiecode2025/sha256/42130add1d0c974c7a6308806130fcf05735375bd73944bc0792486a7cccbe02.webp)

Are You Getting Everything You Can From Your AI Agents? 0:14 Doug Clauson asks for a show of hands. Who feels they’re getting everything they can from their agents and that AI has delivered on its promise for their team? He says very few hands go up, just as he’s come to expect.

![Three ascending bars compare anecdotal gains of 1.1–1.2× from adding AI to existing workflows with a median 4.5× normalized deployment velocity for frontier teams and gains exceeding 10× for some teams.](https://assets.ai.engineer/sites/aiecode2025/sha256/f518fcb66ddf217220a0e5a58ad33da304e3a6b6a652d4690d470cc6bd0d5c85.webp)

AI Workflow Changes and Deployment Velocity in Amazon Stores Pilots 1:30 Amazon teams reported an anecdotal 10–20% speedup from adding AI to existing workflows. In Amazon Stores pilots, teams that changed how they worked reached a median 4.5× their own historical baseline for normalized deployment velocity. Some exceeded 10×.

![The slide highlights “Are we doing this right?” beside a dimmed “What are you shipping next?” Three cards below cover merging 3,000+ pull requests per week, lessons learned and practical exercises with a workshop.](https://assets.ai.engineer/sites/aiecode2025/sha256/43dc3581aee8e326a09fa857dd17d724d448152d00f01b4b43bd79d22cf0726f.webp)

How Kiro Crew approaches merging over 3,000 pull requests a week 2:43 Teams that feel stuck with AI ask Doug Clauson, “Are we doing this right?” He sets the product roadmap aside to explain how the Kiro Crew team got to 3,000+ PRs a week and share a workshop on building your own software factory.

![Five boxes show Kiro IDE, CLI, Web, Mobile and Crew, with Crew highlighted. The slide explains that a team extended Kiro CLI and reports approximately 40,000 internal users in under two months.](https://assets.ai.engineer/sites/aiecode2025/sha256/e4f014e819425446e4ee5f2c9b541792fade97e5043ad8a36de6b23fe091b7ea.webp)

How a Kiro CLI extension became open-source Kiro Crew 3:07 Amazon engineers extended Kiro CLI to build MeshClaw. In under two months, about 40,000 Amazon developers were using it. The Kiro team extended it and released it as Kiro Crew, an open-source tool for running many Kiro agents at once.

![Weekly merged pull requests fluctuate from 654 in the week of August 3 to 3,343 in the week of November 2. The slide reports 16,500+ merges since launch and 330+ contributors. About one in ten pull requests adds a new feature.](https://assets.ai.engineer/sites/aiecode2025/sha256/01ae3576132c06338fb0af0cf1b7f16b2a3a5e238b37207ec6da95773d0602cd.webp)

Kiro Crew’s weekly pull request volume since its August 4 launch 4:42 Kiro Crew merged 987 pull requests the week of October 19 and 3,343 the week of November 2. Since launch, about 1 in 10 PRs added a new feature. The rest included tests, bug fixes and tweaks to existing features.

![Stages 1 and 2 are highlighted. One session waits for user input, while parallel sessions require repeated instructions about repository conventions. Both depend on the developer for feedback.](https://assets.ai.engineer/sites/aiecode2025/sha256/187a0b46331ed14d4be8c809c93a5b8aea8d0bc0b44b9e1eaea4acdcad4e9709.webp)

One agent waits for feedback on an auth refactor. Run several in parallel and you’re repeating that the repo uses pnpm. With every session waiting on the same developer, Clauson says his team topped out at two or three sessions per person.

![Stage 3 is highlighted. An arrow leads from a laptop where closing the lid stops scheduled jobs to an always-on remote machine where schedules keep running. The developer still reads every update.](https://assets.ai.engineer/sites/aiecode2025/sha256/013407aeaf9ca98c49b1c9628768097014e81ceb064a95bca00ed37755033eaf.webp)

Kiro’s memory and schedules stage moves scheduled work to always-on machines 7:42 Memory carried the team’s conventions into new sessions. Remote machines kept scheduled jobs running when laptops closed. Clauson’s team plateaued at 10–20 sessions because engineers still had to read every update and coordinate the work.

![The pipeline runs from triage through implementation and review to merge. In the example below, a small fix turns out to span three modules, so a person splits the work and replans it.](https://assets.ai.engineer/sites/aiecode2025/sha256/09a3e022ef10629e5632b0df9a9fbf417f98e79431ec97c8386396bc2e20e901.webp)

Why Kiro’s fixed agent pipeline requires human replanning 8:34 Kiro’s pipeline followed a fixed path from triage to merge. In Clauson’s example, a fix looks small at triage. When implementation reveals that the cause spans three modules, a person has to split the work and replan it.

![An illustrative bar chart across 50 sessions shows 6 tasks for defining goals, 4 for starting work, 18 for watching for problems, 12 for judging results and 10 for deciding what comes next. The longest bar points to the Ultra Mode orchestrator.](https://assets.ai.engineer/sites/aiecode2025/sha256/ec0a7fad0ca3ebc491ad937757592a6bc72468cf2d2f54e41d20f545c8a737d4.webp)

Kiro Ultra Mode orchestrates up to about 50 agents 9:37 In Clauson’s illustrative example across 50 sessions, watching for problems was the most common chore (18), followed by judging results (12). Ultra Mode, then in developer preview, put one agent in charge of monitoring the others and unblocking stalled work.

![The first of four lessons, Test everything, is highlighted. A doughnut chart shades one fifth of the ring purple to show that tests and checks take 20% of the team’s time. The slide explains that every change can be tested even when the team cannot read every change.](https://assets.ai.engineer/sites/aiecode2025/sha256/7b115a0f9ed8bb03e8fb0cc43cb7e72e12ebc92ce0cc4a9d0f4abc79b5d3c227.webp)

Kiro spends 20% of its time on tests and checks 10:58 Kiro’s developers can’t read every change, but they can run the same tests on each one. Doug Clauson says that’s what gives the team confidence to ship. Tests and checks take about 20% of the team’s time.

![Two code reviewers and four specialist reviews feed a single PR readiness verdict. Green leads to merge. Otherwise, prepare-pr fixes issues, replies and pushes changes for another review.](https://assets.ai.engineer/sites/aiecode2025/sha256/3d2d7e391dc701be2f8fdb933003c94aa51dc129df2244309d9e39f9ee878302.webp)

Kiro Crew’s six-reviewer pull request readiness workflow 12:14 Two code reviewers and four specialists each get one vote. A pull request needs all six green votes to merge. If any reviewer votes red, prepare-pr tries to fix the blockers, replies to comments and pushes changes for another review.

![Five review categories covering code, design, first principles, UX and security feed a single PR readiness verdict. Green leads to merge. Otherwise, prepare-pr fixes issues, replies and pushes changes back for review. A separate box identifies the review record as the team's responsibility.](https://assets.ai.engineer/sites/aiecode2025/sha256/0f0e43bf6ef0c1d8c0962c2c812e13dbae79642e1e68f24e361247d5148c30e0.webp)

Kiro Crew’s PR readiness workflow, feedback loop and review record 13:59 Kiro Crew merges a PR only if every reviewer votes green. Otherwise, prepare-pr tries to fix the issues and sends the changes back for review. Clauson’s team checks the review record and revises the process when it falls short.

![Lesson three, Teach it to subtract, is highlighted. Four progressively longer bars illustrate overengineering. A second panel recommends prioritizing features before building them, alongside fix, feature and bug labels.](https://assets.ai.engineer/sites/aiecode2025/sha256/8d59998290349d9674721a85972e273281ba104ea775ed85034e1471e2ff3020.webp)

Teaching Kiro Crew agents to remove unnecessary code and prioritize features 14:39 Kiro Crew teaches agents to look for code to delete during retrospectives. The team also ranks features before anyone builds them. Clauson says it’s become so cheap to say yes that users can lose sight of what the product is for.

![A left-to-right diagram runs from Fast gate through PR checks and Merge to a highlighted Release gate, where an agent drives the app. Security checks continue hourly, daily and continuously.](https://assets.ai.engineer/sites/aiecode2025/sha256/0822f3f7ab247477a3d1d88308d1dd78f3e6509f512221cad3d65da48689e763.webp)

Kiro Crew’s post-merge release gate and continuous security checks 15:42 After a PR merges, an agent installs and runs the app to test core flows before release. Kiro Crew checks against security guidance hourly, runs a daily AppSec review and keeps a penetration testing agent running around the clock.

![The slide identifies how people work as the bottleneck. Five boxes below name human attention, a laptop lid, a fixed pipeline, endless review and a loop that only adds.](https://assets.ai.engineer/sites/aiecode2025/sha256/db69a3b35d3be9a7e8101bc4def83142d0b94d14ba89283c70ae5c57268c7fe6.webp)

Five workflow bottlenecks that slow down coding agents 16:20 Doug Clauson’s agent stopped whenever he stepped away because he was its entire feedback loop. A fixed pipeline also left the agent stuck when work went off course. His team used Ultra Mode to adapt the workflow as it ran.

![The closing slide pairs a workshop invitation with a large QR code for building a Kiro Crew app step by step. Links below the invitation point to the code repository and installation instructions.](https://assets.ai.engineer/sites/aiecode2025/sha256/6ab9a00dda8e46fd54caa031aa259d6635ea57809ff1ce337a5e186895c747fe.webp)

Build a software factory with the Kiro Crew workshop 17:47 The QR code opens a step-by-step workshop for building a Kiro Crew app. To start smaller, install Crew and give it one chore. Clauson says the same free trial covers the IDE, CLI, web and mobile clients.

At a glance

### Ideas worth remembering

- Opening more agent sessions buys little concurrency if every session needs the same person to supply its next instruction. Memory removes repeated setup, schedules remove manual starts, and an always-on machine lets scheduled work survive a closed laptop.
- A fixed pipeline can automate routine handoffs and still stall when a small issue grows in scope. An orchestrator earns its place when it can spot the stall, judge the result and decide how to continue.
- Requiring every review comment to be resolved can keep a PR open indefinitely as each revision generates fresh suggestions. Give reviewers a stopping rule that distinguishes a broken build from a variable rename.
- An automated review record should let a developer answer two questions. Did the expected checks run, and did they produce the intended result? A failure on either count gives the team a reason to change the review process.
- Cheap implementation makes redundant code and marginal features easier to approve. Asking whether an existing cache can handle a new use case applies the same discipline as asking which requests should stay off the roadmap.
- A PR-level review and a release gate answer different questions. Downloading, installing and running the merged software lets an agent check whether core user flows still work across the combined changes.

01 [0:12 ↗](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=12s)

### Only one part of development got faster

![Three ascending bars compare anecdotal gains of 1.1–1.2× from adding AI to existing workflows with a median 4.5× normalized deployment velocity in Amazon Stores pilots after teams changed how they worked. Some teams exceeded 10×.](https://ai.engineer/api/talk-essay-media/9c78b535a695b6373f72ec7e24a7c4ac8cfd2653e52cc724c99f86d3a8d02efd)

AI Workflow Changes and Deployment Velocity in Amazon Stores Pilots

When Amazon teams first added coding agents to their existing development process, they got pretty good at shrinking one phase of the work. Writing code took less time. The rest of the process stayed much the same. Doug Clauson, a product manager on the Kiro team at the time of the talk, put the early gains at roughly 10–20%. [0:33](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=33s)

A June study inside Amazon Stores looked specifically at teams that had changed how they worked. Many slowed down before they sped up. Clauson reported that the median team reached **4.5 times its own historical development velocity**, after normalization, and some exceeded 10 times their baseline. Those figures compare the participating teams with their own past performance. They don't isolate the effect of any one change or establish what a typical team would gain by adopting an agent. [1:03](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=63s)

That left the question Clauson kept getting in product meetings from engineers who felt they'd hit a local maximum. What had somebody else figured out about working with agents that they hadn't? The team building Kiro Crew had a particularly useful way to investigate that question. It used the product to build itself.

02 [3:09 ↗](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=189s)

### What 3,000 pull requests in a week actually meant

Kiro offered an IDE, a command-line interface, and web and mobile clients. **Kiro Crew** grew out of an internal experiment by Amazon engineers who extended the CLI to make agents work more like personal assistants. Clauson estimated that around 40,000 Amazon developers adopted the internal tool in its first two months. The Kiro team extended it and released Crew as an open-source way to run many Kiro agents at once. [3:09](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=189s)

From the August 4 public launch through the talk, the project had merged about 16,500 pull requests, including more than 3,000 in the preceding week. The small core team accepted contributions from elsewhere inside Amazon and from outside the company. Those are project-wide counts. How did the weekly rate get that high?

The weekly chart tells the story in steps. Merge volume settled around 600–800 a week in the early months, passed 1,000 again around September 28, then hovered near 1,200 by Clauson's estimate before another jump. [5:10](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=310s)

Only about **one in ten** of those PRs added a feature. Much of the rest went toward tests, bug fixes and small irritations the team discovered as people used what it had already shipped. To understand the jumps in volume, the team tracked a different number internally. How many sessions could one developer keep working at the same time?

03 [6:56 ↗](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=416s)

### From one conversation to 20 sessions

The first CLI workflow was conversational. A developer typed, the agent worked, the agent stopped, the developer typed again. Opening a second or third session let the developer switch to another task while the first agent worked. Then all three needed an answer.

The team topped out at two or three sessions per person. As Clauson put it, “if you make yourself the feedback loop, you are now the bottleneck”. [7:26](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=446s)

Three changes removed different reasons for a session to wait.

- **Memory** let a new session start with the developer's conventions already available. The developer could skip explaining them again.
- **Schedules** let work start without someone sitting down to kick it off.
- **Remote execution** gave scheduled work an always-on machine. A schedule on a developer's laptop was only useful while the laptop was awake and connected.

That combination got Crew's developers to roughly 10–20 concurrent sessions apiece. Work could start on its own, but developers still had to connect the sessions to one another. Every handoff competed for the same person's attention. [8:26](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=506s)

04 [8:26 ↗](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=506s)

### What happens when a small issue turns into a big one?

The next step was a pipeline. Clauson had worked in aerospace, and the model he had in mind was an assembly line. Give work a standard route from one operation to the next and a person can stop arranging each handoff. He put the team's capacity at this stage somewhere around 20–40 sessions per developer.

Assembly lines struggle with nonstandard work. Suppose an issue looks small when it enters the pipeline, then turns out to need a much larger change. The prescribed next step may no longer make sense. Someone has to notice the stall and decide whether to restart the work or replan it. The developer who used to connect sessions was now on call to fix the line. Which of those decisions could another agent make?

**Ultra Mode** put an orchestrator in that position. Given what the developer wanted to accomplish, it defined a goal for the work, started agents, watched for trouble, judged results and decided what to do next when work got stuck. At the time of the talk, Ultra Mode was in developer preview behind a feature flag, with the source available in the open-source project. [9:37](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=577s)

Clauson reported that a Crew developer could now operate more than 50 sessions at once. That's a count of concurrent sessions, with no implication that each session produced a PR or that a developer became 50 times as productive. He could already see the next problem coming. Once orchestrators start working with other orchestrators, the team has to decide what they're allowed to do together and how to enforce those limits.

05 [11:00 ↗](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=660s)

### Tests can repeat forever. A review needs to end.

![The first of four lessons, Test everything, is highlighted. A doughnut chart shades one fifth of the ring purple to show that tests and checks take 20% of the team’s time. The slide explains that every change can be tested even when the team cannot read every change.](https://ai.engineer/api/talk-essay-media/7b115a0f9ed8bb03e8fb0cc43cb7e72e12ebc92ce0cc4a9d0f4abc79b5d3c227)

Kiro’s developers can’t read every change, but they can run the same tests on each one. Doug Clauson says that’s what gives the team confidence to ship. Tests and checks take about 20% of the team’s time.

At that volume, where does the confidence to ship come from? A developer might once have been able to read every change and explain what it did. A test can exercise the same behavior the same way on every change, even when nobody has time to inspect it again. Clauson estimated that the Crew team was spending around 20% of its time on testing at the time of the talk. [11:30](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=690s)

The team's first automated reviewer had a deceptively simple assignment. Review everything. The team's goal was to fix every comment. That got a laugh from the audience. [12:13](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=733s)

In Clauson's example, you submit a PR, get the feedback, fix it all and resubmit. The reviewer comes back with three things it didn't mention the first time and four comments on the things you just fixed. Submit again and it happens again. Every attempt to empty the list gives the reviewer fresh material.

Crew gave the review a stopping rule by separating **blocking** findings from **non-blocking** suggestions. A change that breaks the build has to be fixed before merge. A suggested variable rename can wait. A PR can now be ready to merge while the reviewer still has opinions about it.

06 [13:13 ↗](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=793s)

### Six reviewers vote. Developers inspect the review record.

![Five review categories covering code, design, first principles, UX and security feed a single PR readiness verdict. Green leads to merge. Otherwise, prepare-pr fixes issues, replies and pushes changes back for review. A separate box identifies the review record as the team's responsibility.](https://ai.engineer/api/talk-essay-media/0f0e43bf6ef0c1d8c0962c2c812e13dbae79642e1e68f24e361247d5148c30e0)

Kiro Crew’s PR readiness workflow, feedback loop and review record

A full review takes time, and an agent can often use feedback much sooner. Crew first runs a fast check for simple mistakes, such as putting files in the wrong folders. Once the change clears that gate, six reviewers get a say. [13:13](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=793s)

Each reviewer has a narrower job than the original catch-all agent.

- **Two code reviewers** use different model families. The team can draw on Anthropic, OpenAI and open-weight models. The intent is to give a second family a chance to catch something the first overlooks.
- **Design review** asks whether the proposed structure makes sense. If a PR adds a cache, could the existing cache serve the same purpose?
- **First-principles review** asks whether the change solves the underlying problem in the first place.
- **UX review** considers what a person can do with the result. If a PR introduces an error message, will the reader know what to do next?
- **Security review** checks the change as the team tightens its security requirements.

How do those judgments turn into a merge decision? Each reviewer gets one red or green vote. All six must be green to proceed to merge. A single red sends the PR to the repository's `prepare-pr` skill, which tries to resolve the outstanding issues. A five-to-one majority gets you the same outcome as six reds. [14:13](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=853s)

That left the developers with a different object to inspect. In Clauson's words, “What we are responsible for is the review record. Did it follow the process as we expected? And did we get the results we wanted?” If either answer was no, the team changed the review process. [14:41](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=881s)

### How six votes route a pull request

**Fast check** Catch simple mistakes such as files in the wrong folders.

**Two code reviewers** Reviewers — Different model families inspect the code.

**Four specialist reviewers** Reviewers — Design, first principles, UX and security each get a vote.

**All six green?**Each reviewer returns a red or green decision.

**Proceed to merge** Outcome — The PR clears review.

**Run prepare-pr** Outcome — The repository skill tries to resolve the issues.

The fast check comes first. The two code reviewers and four specialists each contribute a vote to the same decision. Only a unanimous green result takes the merge branch.

Read the diagram as text
- **Fast check.** Catch simple mistakes such as files in the wrong folders.
- **Two code reviewers.** Reviewers — Different model families inspect the code.
- **Four specialist reviewers.** Reviewers — Design, first principles, UX and security each get a vote.
- **All six green?.** Each reviewer returns a red or green decision.
- **Proceed to merge.** Outcome — The PR clears review.
- **Run prepare-pr.** Outcome — The repository skill tries to resolve the issues.
- Fast check → Two code reviewers: After the fast check.
- Fast check → Four specialist reviewers: After the fast check.
- Two code reviewers → All six green?: Two votes.
- Four specialist reviewers → All six green?: Four votes.
- All six green? → Proceed to merge: All green.
- All six green? → Run prepare-pr: Any red.

07 [15:01 ↗](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=901s)

### Remove unnecessary code, then test what users install

The proposed second cache is a good example of a problem that gets cheaper to create as agents get faster. Even if the new cache works, the team may now have two implementations to look after where one would do. Crew gave agents an explicit role devoted to removing code as development proceeded. [15:01](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=901s)

The roadmap needed the same treatment. Implementation cost used to force a choice among feature requests. Once it became easy to say yes to all of them, the team started to see a risk in Crew itself. Users could lose track of what the product was for amid the noise of everything being added. The team had to keep deciding what to leave out.

Even a well-chosen feature with six green votes still had to work alongside everything else that had merged. Before a release, an agent downloads the repository, installs the software, runs it and exercises the core user flows. The release gate checks the combined system from installation onward. [15:46](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=946s)

Security work also runs independently of the release schedule. An hourly check compares the software against the team's security guidance. A daily check covers application security review. A penetration-testing agent runs continuously. [16:01](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=961s)

08 [16:31 ↗](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=991s)

### Find the place work stops when you walk away

Clauson's closing diagnostic is to ask where you're preventing an agent from working. His first answer was painfully literal. “When I wasn't there, the agent stopped working.” [16:31](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=991s)

Close the laptop and lose a scheduled run? Move execution to an always-on machine. Come back to find that a small fix outgrew its plan? Give the orchestrator a way to change the plan. Find the reviewer still commenting on the changes you just made? Decide which findings actually block the merge.

Clauson expected the team’s answers to change again within a month. Try his diagnostic on your next task. Walk away, come back and find the first moment the work stopped. What did the agent need from you right then?

### Resources

#### From the talk

- The workshop linked by the QR code on Clauson’s closing slide. Use the starter app and practice issues to try triage, bug reproduction and review locally.

[Transcript download](https://ai.engineer/api/data/transcript?slug=youtube-ef1fe1ae51c80513c7c1&format=json)

Full transcript

Loading transcript…

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=12s) I'm gonna start with a question here today. How many people feel like they're getting everything that they could possibly get from their agents today? And that the promise of AI for your team has been delivered, and you're satisfied with where you are? Show of hands. This is about what I usually see. Like, there's very few people.

[0:33](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=33s) And for us at Amazon, it's actually the very same. Like, when we first started this process, what happened is, is we were seeing between ten and twenty percent gains, as I show on the chart over here, you know, one point one x to one point two x. And what we noticed was what was happening is, is teams were bolting AI onto a process that they already had. So they're taking their normal process they were doing, they're trying to attach some AI here, attach some AI there, and expecting that they're gonna get this massive result out of it. In addition, what we saw was teams were only shrinking the code generation phase.

[1:03](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=63s) And as you all know, you guys are all experts in this, the code generation phase has gotten better and better and better as time has gone on, but there's a lot more to software development than just code generation.  We did a study in June. I-I've published a blog post on-- or we published a blog post on it as well. And in the study, we looked at teams who changed how they worked in our Amazon Stores division, and we, we looked at what kind of returns were they getting on their AI investment. Many of these teams were going slower before they were able to go faster, but the median team was seeing a

[1:33](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=93s) four point five x return in, in terms of productivity improvement, and specifically what this was, was normalized development velocity against that own team's historical baseline. And we had some teams in the study who exceeded ten x, right? So we're talking significantly more productive. And what they did was just they changed the way they were working. But I see this still so often, and I s-- just by your show of hands, the same thing, right? Where people don't feel like that promise of AI has quite been delivered yet. Now, my name is Doug Clauson. I'm

[2:03](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=123s) a product manager on the Kiro team, and I've been on this AI dev tool journey really since the beginning. And I still see, like I said, teams who aren't quite getting what they expect. Now, as a PM on Kiro, I get asked literally the same two questions all the time. Like, this is a story of my life in meetings. What are you shipping next? And they wanna know, like, what are the new features? What new use cases might be enabled by those new features? And, you know, I can walk through that, and that's great. The other question, and oftentimes the more interesting one, because everybody

[2:33](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=153s) builds software slightly differently, is, are we doing this right? Like, people feel like they've hit some sort of local maximum, and they're scared that somebody else has figured out how to u-use the AI better than they have, and they're just gonna get surpassed. We're actually gonna spend today on the second question here, not the first question. And I'm gonna walk you through how one of our teams, our Kiro Crew team, is shipping now thousands of PRs per week, the big lessons we learned on the way, and sort of the process we went through to get to the where we are today. And then at the end of this, I'm gonna leave you with a

[3:02](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=182s) workshop that if you wanna try to build your own software factory in Kiro Crew, you can go and do that as well. Excuse me. Now, first off, just some bit of context on Kiro. So Kiro is an agentic development system that lets you plan, build, and ship software with AI agents. It works wherever you work. So up here I'm showing you we have an IDE client, a CLI, a web, and a mobile client, and then I just talked, uh, just briefly, we have Kiro Crew as well. Um, we support a variety of models. So we have both the Anthropic models and the OpenAI models in, in Kiro, as well as some open-weight models. I'll talk a little bit later how we use that and how that's been beneficial to us.

[3:40](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=220s) And just like the rest of AWS, we really push the barrier on cost performance. So when we start saving money, and we make the models cheaper to run and the agents cheaper to run, we end up passing those savings on to you. So we're really happy with where Kiro has gotten on that Pareto front of sort of cost performance and cost effectiveness.  Excuse me. Now, like I said, we're gonna spend the day talking about Kiro Crew, and Kiro Crew was built to run many Kiro agents at the same time. It's all open source. It actually started internally as an internal Amazon product where, uh, some

[4:10](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=250s) engineers grabbed our CLI, and they're like, "Hey, we wanna extend this." It was during the, the whole OpenClaw craze. If anybody is-- has their Mac minis at home, and they've been running those. It happened during that craze where people wanted to figure out how they could get these agents to be more like personal assistants. And so this MeshClaw product internally was developed, got around forty thousand new, uh, internal Amazon developers on it in the first two months. And so us at the Kiro team were like, "Hey, we should-- Since it was built on Kiro, we should take that and extend it and release it." And so we've done that now. And Kiro Crew is released.

[4:40](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=280s) It's open source. Uh, and if I talk about what, what have we seen with the Kiro Crew team and on our team in terms of building and developing this. We, we shipped on August fourth externally, and again, it's open source, so you can go look at all the source and look at all the PRs that came through. We go by one philosophy, that if we don't use it and love it, then we don't ship it. Since we launched, we've merged about sixteen thousand five hundred PRs with a very small team. Uh, just last week, there was over three thousand in a single week alone. Take

[5:10](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=310s) contributions from external, uh, entities, both internal to Amazon and then external to Amazon, people who just wanna contribute and k-take a good idea with open source. And if you look at the chart here, we sort of leveled out at around... You know, if you look at just our shipping speed, we sort of leveled out at around, uh, high hundreds, six hundred to eight hundred, sort of the first few months we-- after we shipped. And then you'll see in like nine twenty-eight, right? All of a sudden, we break a thousand again, and then we're sort of hovering around, I'll average it out in my head and say one point

[5:40](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=340s) two K-ish, right? And then you can see we made another step function improvement. And while I'm showing you PRs on this chart, what we really care about among the team is not necessarily the PRs, but we care about how many sessions can an individual developer operate at the same time. And I wanna be clear that, like, this is not a one-size-fits-all thing. So as I walk through this, uh, just keep that in mind that, that what works for us may not work for you, and so you should challenge, you know, what are you doing that you could take or you could learn from this. Uh, last thing on this one,

[6:10](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=370s) about one in ten of these is features. So I always get asked like, "Man, three thousand three hundred features? That's a lot of features in a week." Well, no, it's not all features, right? This is what shipping with speed looks like. Um, a lot of-- So I get asked, okay, if-- So about one in ten of these is a feature, so about ten percent. And so if ten percent are a feature, what are the other ninety percent? Well, they're, for us, it's tests. Tests is a big part of what we do. It's, uh, I'll say paper cut fixes for things we've already shipped that we're just sort of learning about how it's getting used, and we're

[6:40](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=400s) massaging it a little bit. Uh, it's bug fixes as well, and that's really what shipping at a high speed with velocity looks like, right? It, it's not all new features, but if you just think about ten percent are features, there's still hundreds of features, new features being shipped over this timeline. If I think about, um, sort of how do we evolve with our development cycle, we started, if, if I go back to when our CLI product initially launched, it was one session, one person. So I'm sure many of us experienced this when these new agents came out, and I was typing, and it would then work, and then it would stop working, and then I would type again, right? We'd just go back and forth. And then from that-- So that was one session, right? So we're trying to optimize sessions per person. Then we moved to parallel sessions, where instead of just running one session, I'm looking at, you know, maybe I'm running two or three, but I'm running

[7:26](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=446s) them in the same manner, right? And the problem with both of these is that if you make yourself the feedback loop, you are now the bottleneck, right? These agents got faster long before you're going to be able to keep up. And so these first two sessions, I'm just gonna kill in one chart here, where it's, you know, we got to two or three sessions per person, but we sort of topped out. Now, stage three introduced memory and schedules. And with a memory, a new session now all, now all of a sudden knows your conventions, right? So implicit memories. And then schedules make it so you don't have to kick all of the work

[7:56](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=476s) off on your own. Things can happen on a schedule. The thing we learned here was that schedules only help if your machine is on. So in the previous phases, most of our engineers were running locally, right? As I'm sure many of you do still today. But moving to remote ends up making it so you no longer have to worry about, is it going to run because I have an always-on machine? Something we're very good at at AWS, so obviously we are running remote. Um, but what happened then is this allowed us to sort of, I'll say, build up to between ten and twenty sessions, right? And then we sort of plateaued again.

[8:26](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=506s) We were unable to sort of break that barrier with just memory and schedules. Because much of what we were doing, uh, was still being the glue between the sessions, right? And then if we-- Our next phase was a pipeline, but not a CI/CD pipeline like you might be thinking, but instead more like an assembly line. Um, I actually have, uh, my previous life, I worked in aerospace, so a lot of assembly lines, and the hard thing with assembly lines is non-standard work, right? So if everything is exactly the same as it flows through the system, an assembly line works great. As soon as you get

[8:56](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=536s) non-standard work, all of a sudden it becomes difficult. And I'm sure all of you know this, but software doesn't follow the exact same path every time. And so what we found our own teams doing then was this... Sorry, this got us to maybe, like, thirty, twenty, thirty, forty sessions-ish. But what happened was, is our team was then trying to unblock the assembly line or the pipeline, right? So as things came up, if we thought something was a small issue and then it turned into a big issue, sometimes the assembly line would be stuck. Somebody would have to come in and unblock that thing. Maybe you restart it, maybe you

[9:25](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=565s) replan it. Um, and so this, this is only gonna carry us so far because, again, we are in the midst of the agent. We're blocking the agent more than the agent wants to work. And so what did we do for that? Well, we launched a thing called Ultra Mode. Um, Ultra Mode is still, just to be clear, if you go try it and you look for it, it's still in the developer, uh, preview, so it's behind a feature flag. But because it's open source, the code is all there. If you want to go try it, you can, you can try it out. Uh, as I said up front, if we don't love it, we don't ship it, so we're still sort of finishing, putting the finishing touches on this one. But I wanted to talk about it anyway because it takes you from being... What we did was, if you look at this, uh, middle part here, um, where we are the person

[10:07](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=607s) driving the effort, these are the things that we might have been doing. So watching for problems was one of the biggest ones, and then trying to fix the assembly line when the problem came up. Uh, maybe you're judging a result or you're deciding what to do next. What Ultra Mode does is it does that job for you, right? So you put an agent on top of your agents that then is responsible for doing that, defining the goal based on whatever you're trying to accomplish, starting things, watching for problems, unsticking things. And this got-- this is getting us today to fifty-plus sessions. And so if you think about

[10:37](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=637s) where we started with a single session and a single person, now if a single developer is doing fifty-plus sessions, that's how you get that sort of the volume in the PR chart I showed you earlier. And we can already see the next wall that's coming. Um, the orchestrators working with other orchestrators, and then the governance around what you want that to be and the guardrails become even more important, right?

[11:00](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=660s) So again, that's how we got the volume. Those were the five phases we went through. Um, Ultra Mode has been a game changer for us, as was the assembly line, and, and, uh, I invite you to try those ideas if you think they might work for you. The next thing I wanted to talk about, though, was how do we-- what did we learn from this? Like, what are the biggest things that prevented us from shipping quickly? The first one is test everything. And now this is no-- this is not a new lesson, right? Everybody in software knows this. We should be doing this. Um, but I still see people too often, um,

[11:30](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=690s) discount the value this is providing. And this is gonna build in with the next one I have behind this around reviews. Like, if you think about where do you get confidence to ship something, I think many people still feel like, "Hey, I get confidence because I looked at all the code, and I know exactly what that code does." Again, if you do that, like, maybe that's a good thing, but where we have gotten our confidence, and Amazon's always been very test-driven, um, is from the tests. Because you might not be able to look at something every time, but you can certainly test something every time in the exact same way

[12:00](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=720s) and test the result, right, and come out with the result. And so for us, again, quality really becomes a testing problem, and we're spending a significant portion of our time, around twenty percent, just on testing today. The other big thing we learned, and this is a, a bigger one and, and also a contentious topic, is, is reviews. So quick show of hands, how many people have done a review with an agent thinking that there's gonna be like one or two comments, and then you come back, and you're like, "Oh my God, like, this is terrible code," right? There's comments everywhere. We had the same problem. So we originally wrote a, a review agent that would review everything, and our goal was to fix every single comment. Well, as you guys-- I heard the laughter. So as you expect, you, you submit

[12:43](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=763s) changes. So you submit a PR, you get the feedback on that PR. You come back to-- You submit it again after you've fixed it. You come back, and now it's three new things that weren't even test-- weren't even told about before, and it's four things on the things you already fixed. You submit it again, and, and this cycle just continues to repeat. So what we've done with reviews is now we categorize the redu-reviews or triage them into blocking and non-blocking issues. So for example, something that breaks the build, um, if there's something obviously that breaks the build, that's a blocking thing, and we need to go fix that before we merge

[13:13](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=793s) this PR. Changing a variable name, not a big deal. We'll take care of that later, so we let those things slide through. The other thing that we've done with reviews  is we wanna have fast, fast feedback for an agent. And as you can see by the process here that I'll walk you through in a second, this is not that fast. Uh, and so we have a fast gate that really double-checks things really quickly to make sure that, like, things are in the right folders before we move on to our reviews. We have six reviewers actually that run. Two code reviewers, both in different models with different model families. Um, intended-- And the

[13:43](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=823s) intent there is to really find-- to make sure you don't have a model gap, right? So that the model wasn't trained on something that we don't catch. This is where we use the, um, Anthropic and OpenAI models or an open-weight model to be those, uh, levers. We run a design review that asks, "Does this thing have the right shape?" Meaning, do-- Is what I'm building, like if I'm adding another cache in this PR, can the cache I already have take care of this issue or not? We have a first-principles review that says, "Is this change addressing the real problem?" Um, we have a UX review as well

[14:13](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=853s) that if you're making a-- let's say you're creating a new error message, we have an agent decide whether or not that error message, the human will know what to do with that error message based on what you've, we've published. And then we're consistently tightening our security posture. Now each one of these reviewers gets one vote. It's either yes or no. It's red or it's green. If everything's green, it goes on to merge. If not, we go to a prepare-pr skill that's in the repo, so you can check the skill out if you want. And that prepare-pr skill then tries to resolve the issues as we go.

[14:41](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=881s) The third lesson-- And sorry, on the reviews, one more thing. Like I said, we've stopped reviewing code a long time ago. We have moved on, and what we're responsible for is not the code itself. See if this actually goes back. It does. What we are responsible for is the review record. Did it follow the process as we expected? And did we get the results we wanted? If not, we fix the review process.

[15:01](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=901s) Two other things. So, um, one, the over-engineering problem. So we have a specific role to teach our agents to subtract, not just add. And so we try to remove code from the process as we go to prevent that over-engineering. And we use that same philosophy on our roadmap as well, where saying yes is becoming very cheap or has become very cheap, right? It's very easy for us now with code to say like, "Yes, I'll do that, and I'll do all of these things." Whereas we used to have to be very particular about what we were gonna build. The problem with just saying yes all the time is that you might lose your product

[15:31](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=931s) shape, and we're already seeing this in, in Kiro Crew that it's moving so fast and so quickly that you don't want your users to get caught in the noise. And so again, use the same principle on the roadmap is what we do. And then last thing on lessons is you're not done once you merge a PR, right? There's still other phases. And so for us, merging is not the last check that we do. Instead, we run a release gate where the agent will download the repo, it installs it, runs it, and then checks the core flows to make sure that the overall system is still in good shape before we would

[16:01](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=961s) do a release. And then we do security all the time as well. So we have, uh, every hour, every day, and always on. Every hour against our security guidance, every day against an AppSec review, and then an always-on pen test agent. So again, merging is not the end of the process. You have to crunch everything down. So I'm gonna come back to where I started. Um, are you getting everything from your agent? And many of us don't feel like we are yet. And what I'm gonna offer here today or what I've tried to offer is the agent was fast enough to work on

[16:31](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=991s) this a long time ago, and it's only getting better and better and better. And so what, what we have been doing is challenging how we work and figuring out like where are we preventing the agent from working as quickly as possible. And I've given you numerous examples today. Again, I'll just call out a couple of them here. So it started with our attention span, right? When I was the feedback loop, I could no longer ship because I was the feedback loop. When I wasn't there, the agent stopped working. The laptop lid closing, all of a sudden you lose your connection. Moving to remote can solve that, right? The fixed pipeline with a

[17:01](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=1021s) fixed shape that can't respond when things go slightly off path. Again, how do you fix that? You-- we fixed it with an orchestrator, Ultra Mode. The endless reviews that I think I've gone into probably more depth than you were interested in, but, uh, the endless review cycle and then the loop that only adds, right? The loop that only adds things to it and doesn't try to subtract.

[17:22](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=1042s) And so I'll leave you with-- I also wanna be clear that, like, this is going to be a continual, uh, adjustment, right? This is not-- Like this may be what works for us today. I promise you in another month we're gonna find something else that works and we're gonna continue to evolve significantly. But like I said in the beginning, the pace that we're finally able to deliver at, I feel like for us is that finally we're h- we're meeting that promise of AI and, and but I still see this disparity among other teams. And so like I said, I'm gonna leave you with this. If you're interested, uh, in trying Kiro Crew and building

[17:52](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=1072s) your own software factory, uh, scan this QR code. It's a workshop. Um, we have a pretty generous free trial on Kiro, so you can go sign up for a free trial. Go install Kiro Crew, um, and you'll be off and running. Uh, and if you don't-- If you wanna try-- Like I said, if you wanna try Kiro Crew, you can do that. The same free trial works across all of the products. So the IDE, the CLI, the web client, the mobile client, uh, try them all with that free trial. And with that, I'm excited to see what you all build. I appreciate the time. Thank you. Enjoy the rest of the conference.
