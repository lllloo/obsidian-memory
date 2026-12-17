---
title: "Building a Safe Software Factory — Andrew Finch, Sonar"
description: Andrew Finch 從跨專案審查、漸進發布到上線後持續掃描，說明何時介入產品取捨
created: 2026-12-17
updated: 2026-12-17
source: https://ai.engineer/talks/c3Zw3I_aowU-building-safe-software-factory
published: 2026-12-10
tags:
  - coding-agent
  - testing
---

> [影片](https://www.youtube.com/watch?v=c3Zw3I_aowU)，上架日以台灣時間計。AI Engineer 官方閱讀頁由 defuddle 轉存，導言從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-5b6f4d4aae13c815cb7e&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Coding agents can write changes faster than engineers can review them. Andrew Finch explains how Sonar thinks about four connected loops that help teams decide what to merge, what to roll back and which mistakes they can prevent the next time around.

![](https://i.ytimg.com/vi/c3Zw3I_aowU/hqdefault.jpg)

## Slide chapters

18 slide and demo groups · Timestamps are approximate.

![A horizontal timeline traces Andrew Finch’s work from driver experience and navigation at Uber through AI-enabled primary healthcare at Forward to building Gitar for AI code review at Sonar.](https://assets.ai.engineer/sites/aiecode2025/sha256/bcce1a0ba514d59b8c2d0ddc4d0fa358122c152ef071ef60a6a0d0ae1dff78d9.webp)

Andrew Finch’s Engineering Career from Uber to Forward and Sonar 0:26 Andrew Finch worked on the driver experience and navigation at Uber, then helped build an AI-enabled primary care system at Forward. He now builds Gitar, Sonar’s AI code review product.

![The Software Factory appears in large white text on a dark background. The progress indicator advances from Intro to Factory.](https://assets.ai.engineer/sites/aiecode2025/sha256/1364bb9bfce53a2f94dc32ae5a65ab5107784062886f9ee395b0d728f1068c40.webp)

The Software Factory 0:50 Finch calls the software factory “the hottest buzzword in our industry right now.” To explain what teams are trying to build, he starts with how they developed software before AI.

![A circular diagram connects inputs, planning for complex work, building, review and merge, and production deployment. Inputs are highlighted in green, with product specifications, feature requests, tickets and messages feeding into them.](https://assets.ai.engineer/sites/aiecode2025/sha256/b3f0de7f217dd2debf779cc4ca605c747f1ea85bc6f846942a3be8910329c331.webp)

The Software Development Lifecycle 1:07 In Finch’s pre-AI development loop, a feature request may need a plan before coding starts. The change goes through review and CI before the team merges and deploys it. User feedback, bug reports and monitoring alerts become the next inputs.

![Purple labels connect triage agents to inputs, planning agents to planning, coding agents to building, AI code review and merge queues to review, and progressive delivery to deployment. AI monitoring accompanies the feedback path back to inputs.](https://assets.ai.engineer/sites/aiecode2025/sha256/de062208b84477b4ab12fb20e1b9549da6ccc29d8da7676283a2bc3d913de027.webp)

Automation Across the Software Development Lifecycle 2:24 As coding agents take on more of the build, Finch sees the bottleneck shifting to code review. Teams are starting to use AI there, too. After deployment, user feedback and monitoring alerts feed the next round of triage.

![A large centered question asks, “How do we make the factory safe?” The word “safe” is emphasized in italic type.](https://assets.ai.engineer/sites/aiecode2025/sha256/81ce31dc4d4fd7add60fd47f09e3e9566193f462fb6732dcbea8fbb43c167812.webp)

How Do We Make the Software Factory Safe? 3:20 Finch asks what layers of verification would give teams confidence that the software they ship works as expected and is free of bugs and security vulnerabilities.

![The quotation “Code is abundant, confidence is not.” appears beside a circular portrait. The slide attributes it to Tariq Shaukat, CEO of Sonar.](https://assets.ai.engineer/sites/aiecode2025/sha256/d270d4c5154b4cae141570002586cd774222d31bab7235d693218d796d8a4fa0.webp)

Code Abundance and the Confidence Gap 3:45 Sonar CEO Tariq Shaukat says, “Code is abundant, confidence is not.” Andrew Finch explains why Sonar wants checks at multiple stages of development to catch bugs and security flaws and verify that software works as expected.

![A software delivery cycle connects inputs, planning, building, review and merge, and deployment. A blue PR checks loop feeds back into review and merge, while an orange post-deployment loop returns feedback to inputs.](https://assets.ai.engineer/sites/aiecode2025/sha256/b0ca5c1ec06990403adb64c3b0944258a33ba9f5ce0cc908363ebde4448d2d94.webp)

Defense in depth through PR checks and post-deployment feedback 4:22 Finch shows two of Sonar’s four feedback loops. PR checks help reviewers decide whether to merge a change. After deployment, user feedback and monitoring alerts become inputs for the next round of planning.

![Blue arrows connect CI checks, AI code review, agent fixes and pushing a revision in a repeating circle. The counter shows one revision on a pull request, and the right panel lists the checks that run on every revision.](https://assets.ai.engineer/sites/aiecode2025/sha256/2c5cda25fc87f1cf7b17990e610929fd032888d90930b96127a1e0d7501b734c.webp)

The pull request review loop repeats until checks pass 5:00 An agent can respond to review comments by pushing a fix to the same pull request. Every revision reruns CI, AI code review and any additional checks. The loop ends when all checks pass.

![One pull request branches into nine checks whose lines converge on the right. The ninth row adds end-to-end testing in a real browser below security review.](https://assets.ai.engineer/sites/aiecode2025/sha256/6b157a795333b6f951bd83292f3a3f65c6c8fc23d4ae179ac24bb81b75de4d30.webp)

Expanding pull request review beyond the diff to end-to-end testing 7:03 Finch expands a single AI code review into nine checks on the same pull request. Before merging, a team can verify that the change meets the ticket, catch conflicts with other open PRs and test a web app in a real browser.

![Nine review and testing paths branch from one pull request and converge on the right. A tenth row beneath browser testing adds risk assessment based on how widely the change could affect the system.](https://assets.ai.engineer/sites/aiecode2025/sha256/2b274f12209ffaa2c8efe04102a56f92e254800cb9c2d1f2a3ff2a6c823d487e.webp)

Ten pull request checks including change risk assessment 7:18 Finch proposes ten checks for a single pull request. The tenth estimates the change’s blast radius and rates the risk as low, medium, or high. That rating can help the team decide whether the PR needs human review.

![Five rows connect AI code review, static analysis, functional validation, security review and testing to their recorded results. The results converge on a merge gate that applies team-defined criteria to the current revision and requires fresh evidence after each push.](https://assets.ai.engineer/sites/aiecode2025/sha256/17d25b351c8b5f48ad5f4f1a29d8265a30f1a4235de594760e3fc4c50117a9c1.webp)

How five layers of pull request evidence inform the merge decision 8:21 Passing tests alone won’t clear the merge gate. On each push, the gate checks fresh evidence from five layers against the team’s criteria. The rationale goes on the pull request. Missing evidence is not a pass.

![Four ascending cards progress from assigning every pull request a risk band to blocking high-risk changes or missing evidence, automatically approving qualifying low-risk changes, and automatically merging approved low-risk changes with passing checks.](https://assets.ai.engineer/sites/aiecode2025/sha256/67660fd1f52de983559470bd7f6d441dbafa0392c03e19a38048d24e34b4bd35.webp)

Four stages of pull request automation from risk analysis to auto-merge 8:36 Start by assigning every PR a risk level. Block merges when risk is high or evidence is missing. Some teams then auto-approve qualifying low-risk changes and auto-merge them once checks pass, freeing reviewers to focus on riskier changes.

![An orange loop connects verification, rollout and feature flags, monitoring and root-cause analysis. Production logs, traces and metrics inform rollout decisions, while AI monitoring traces alerts and outages to their causes and fixes.](https://assets.ai.engineer/sites/aiecode2025/sha256/1d52ffd86bfbceb59e1ffec165bc5f46891809edcb11b066b848bb7ec7f42827.webp)

Post-deployment verification, agentic rollout control and AI monitoring 10:07 In Finch’s proposed loop, agents could use production logs, traces and metrics to decide whether to widen a rollout or turn off a feature flag. AI could also help trace an outage to its root cause and find a fix.

![A green loop runs from a schedule to scanning the main branch, recording findings and opening a remediation pull request. Repeating pull-request checks across the codebase catches new rules affecting older code, newly disclosed vulnerabilities and gradual increases in duplication or complexity.](https://assets.ai.engineer/sites/aiecode2025/sha256/b58543130b648c5b2effdb3d2dda9cc6ca271fdc3e0f6aa1fd59c65ddc904566.webp)

Scheduled codebase scans and the maintenance loop 10:51 A rule added today can flag code merged last year. Finch’s maintenance loop reruns pull request checks across the main branch on a schedule, catching newly disclosed vulnerabilities and gradual increases in duplication or complexity. Findings can trigger a remediation PR.

![Loop 4 cycles through collecting, curating, serving and learning from knowledge. The adjacent list covers architecture decisions, product intent, coding standards, past failures and patterns to follow or avoid.](https://assets.ai.engineer/sites/aiecode2025/sha256/cffdb6e2c6fbc342530c9e4fe6bb5c2596ec799b48e79c99acb1d959008b4784.webp)

How the knowledge loop feeds the software factory 11:24 The knowledge loop collects and curates product specs and lessons from past code reviews and outages. It feeds them back to agents in the other loops so they know which patterns to copy and which mistakes to avoid.

![A dotted line connects the knowledge loop to the build stage. The example without context takes three review laps and two fixes before merge. With team knowledge, it takes one review lap, saving two laps.](https://assets.ai.engineer/sites/aiecode2025/sha256/42f3dcf2d40c4d715dd896684ec02a185ccd3de0e6f908c1a56630a6d647072f.webp)

Coding agent review cycles with and without team knowledge 12:24 Feed lessons from past code reviews and outages into the build so the coding agent can catch issues on its first pass. In Finch’s example, the change goes from three reviews and two fixes to one review before merge.

![The slide asks “So what is our role in the factory?” The progress bar highlights Humans after Knowledge and before Outro.](https://assets.ai.engineer/sites/aiecode2025/sha256/9ea68869e6c72869e7827a26ea920e89f9e1426df314a04d039677fc2e5be555.webp)

What role do human engineers play in the software factory? 12:38 Could a software factory run unattended if all the automation worked? Finch thinks it’s probably too soon. Human engineers still need to step in. As he puts it, “the factory runs dim, not dark.”

![The heading “Software Factories” appears above a horizontal progress line connecting eight sections from Intro to Outro. Outro is highlighted on slide 19 of 19.](https://assets.ai.engineer/sites/aiecode2025/sha256/a67742f893ffb9c67c2dd14512cef888932995e320fe017753f9f2c715103278.webp)

Software Factories — closing slide for Building a Safe Software Factory 14:09 Finch closes with what it takes to build a safe software factory. Engineers design the factory itself and give its agents the reasoning behind product decisions and trade-offs.

At a glance

### Ideas worth remembering

- A passing test leaves several review questions open. Compare the PR with its ticket, check whether it breaks code in other repositories and look for conflicts with changes still under review.
- Automatic blocking, approval and merge are separate decisions. Record findings, vulnerabilities, quality results and estimated blast radius on the PR so the team can reserve automatic merging for approved, low-risk changes of specified types.
- Production logs, traces and metrics can inform whether to widen a rollout, roll it back or disable a feature flag. Finch described agent-led rollout decisions as experimental and kept engineers responsible for handling exceptions.
- Scheduled whole-codebase scans catch two blind spots in PR review. Rules and vulnerability disclosures can change after merge, and duplication or complexity can accumulate too slowly to stand out in one diff.
- Giving coding agents curated lessons from reviews and outages before implementation can save a round of fixes. Engineers supply the product intent and tradeoffs that make those lessons useful on the next change.

01 [0:13 ↗](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=13s)

### Automation follows the bottleneck

![Purple labels connect triage agents to inputs, planning agents to planning, coding agents to building, AI code review and merge queues to review, and progressive delivery to deployment. AI monitoring accompanies the feedback path back to inputs.](https://ai.engineer/api/talk-essay-media/de062208b84477b4ab12fb20e1b9549da6ccc29d8da7676283a2bc3d913de027)

As coding agents take on more of the build, Finch sees the bottleneck shifting to code review. Teams are starting to use AI there, too. After deployment, user feedback and monitoring alerts feed the next round of triage.

When a coding agent finishes a feature, somebody still has to decide whether the change does what the ticket asked for and whether it’s safe to ship. Speed up implementation enough and the work starts piling up in review. That’s the bottleneck Andrew Finch encountered from his vantage point as a staff software engineer working on Gitar, Sonar’s AI code review product.

The familiar development cycle helps explain what happens next. Product specs, feature requests and tickets go through planning as needed. Engineers write code, open a pull request (PR) and put it through review and continuous integration (CI). Once the change merges and deploys, user feedback, bug reports and monitoring alerts become inputs for the next round of work.

AI review follows coding agents into that cycle. Finch was also seeing teams automate deployment monitoring, rollout decisions, ticket and incident triage, and planning. With agents making decisions at so many points, where can engineers check that the resulting software actually works? As Finch put it, quoting Sonar’s CEO at [3:47](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=227s), “Code is abundant, confidence is not.”

Sonar’s approach is defense in depth. Pull request checks catch problems while changes are still cheap to fix. Production verification gets a look at the deployed software. Maintenance revisits code that already passed review. A fourth loop shares what the organization has learned with the agents doing all three jobs.

02 [4:44 ↗](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=284s)

### Loop 1 · Widen the scope of pull request review

![Nine review and testing paths branch from one pull request and converge on the right. A tenth row beneath browser testing adds risk assessment based on how widely the change could affect the system.](https://ai.engineer/api/talk-essay-media/2b274f12209ffaa2c8efe04102a56f92e254800cb9c2d1f2a3ff2a6c823d487e)

Finch proposes ten checks for a single pull request. The tenth estimates the change’s blast radius and rates the risk as low, medium, or high. That rating can help the team decide whether the PR needs human review.

An agent can already take a review comment, push a fix and send the PR through checks again. That can go around and around until the PR turns green. The interesting design choice is what green should mean while the team still has a relatively cheap opportunity to catch a mistake. [4:51](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=291s)

Alongside CI, AI code review and static analysis, Finch proposes widening the set of questions a review can answer.

- **Functional validation.** Compare the requirements in the ticket with what the PR implements. Which requested behaviors does the change actually address?
- **Team conventions and prior experience.** Check the code against team rules and best practices. Company documentation, earlier reviews and past outages can explain why a particular implementation deserves scrutiny.
- **Cross-repository checks.** Look for code in another repository that this change could break.
- **Cross-PR analysis.** Look through other open PRs for conflicting changes. This catches a different problem from breaking code that already exists elsewhere.
- **Security review.** Check for vulnerabilities, exposed secrets and problems in dependencies.
- **End-to-end testing.** For a web app, open it in a browser, click through the relevant interactions and see whether the app behaves as expected.

One more question changes who needs to review the PR. If the change goes wrong, how much of the system could it affect? An estimate of that **blast radius** can help classify the PR as low, medium or high risk. The team can then use the classification to decide whether a human needs to take a look.

03 [7:41 ↗](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=461s)

### What evidence earns an automatic merge?

Every pushed fix changes the code under consideration, so at least some of the checks run again. Their results converge at the **merge gate**, the point where the team decides whether this revision can merge. What does the gate need beyond a passing test? [7:58](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=478s)

Record the actual review findings, quality gate results, vulnerabilities and risk level on the PR. The gate can compare those findings with criteria the team sets for a mergeable change. A reviewer can then inspect the same evidence behind the decision, including concerns a passing test leaves open.

Finch had seen teams delegate three distinct decisions. A gate can **block** a merge when the evidence fails the team’s criteria. Some teams also **auto-approve** low-risk changes. A narrower policy can **auto-merge** selected types of PRs once they’re both low risk and approved. Keeping approval and merge separate lets a team automate one without granting the other, leaving reviewers more time for risky changes.

04 [9:16 ↗](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=556s)

### Loop 2 · Check the rollout against production behavior

After deployment, the question changes from whether the PR met the team’s criteria to whether the software behaves as expected in production. An agent can read production logs, traces and metrics to make that comparison. Finch described this use of AI as experimental at the time of the talk. [9:16](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=556s)

The comparison can inform a decision about how many users get the change. An agent might widen the rollout, roll back the deployment or turn off a feature flag. Outage monitoring gives agents a separate job. They can follow alerts, help engineers work out what caused an outage and assist with a fix. Engineers still need to be ready to handle incidents and exceptional rollbacks.

05 [10:18 ↗](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=618s)

### Loop 3 · Recheck code that already passed review

![A green loop runs from a schedule to scanning the main branch, recording findings and opening a remediation pull request. Repeating pull-request checks across the codebase catches new rules affecting older code, newly disclosed vulnerabilities and gradual increases in duplication or complexity.](https://ai.engineer/api/talk-essay-media/b58543130b648c5b2effdb3d2dda9cc6ca271fdc3e0f6aa1fd59c65ddc904566)

A rule added today can flag code merged last year. Finch’s maintenance loop reruns pull request checks across the main branch on a schedule, catching newly disclosed vulnerabilities and gradual increases in duplication or complexity. Findings can trigger a remediation PR.

What triggers a review when nobody has touched the code? The maintenance loop runs on its own schedule alongside feature development. It scans the codebase using many of the same tools as PR review, including static analysis and security checks. If a scan finds a problem, it can open a remediation PR, bringing the proposed fix back through ordinary review. [10:18](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=618s)

A second pass can find something the original reviewer had no way to catch. A team might introduce a rule after the code merged, or a newly published vulnerability might affect code that hasn’t changed since its last review. The scan applies what the team knows today to what’s already in the repository.

There’s also a problem of scale. A little duplication or complexity can be hard to spot in any one PR. Let it accumulate across many changes and the pattern becomes easier to see in a scan of the whole codebase. Here the advantage comes from looking at more code at once, even if the rules haven’t changed.

06 [11:27 ↗](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=687s)

### Loop 4 · Get review lessons to the agent before it writes code

Suppose an earlier outage taught the team something a reviewer now knows to look for. When should the coding agent learn it? If that knowledge first reaches the agent in a review comment, the team has already spent one pass finding the problem and still has a fix to check. [11:27](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=687s)

The knowledge loop collects lessons from reviews and outages alongside company documentation, product specifications and business decisions. The team curates that material and makes it available to agents across the other loops. Review is both a source of new knowledge and a place to use it again.

The most useful route may be the one back to implementation. With the lesson available on the first attempt, the coding agent has a chance to avoid the issue altogether. Finch expects that to mean fewer rounds of review and repair.

### How can a lesson from one review prevent another round of fixes?

**Company knowledge** Documentation, product specs and business decisions

**Past outages** What the team learned from production failures

**Curated knowledge** Collect and select guidance for agents to reuse

**Coding agent** Apply the lesson on the first attempt

**PR review** Check proposed code against what the team has learned

**Production verification** Check deployed behavior against expectations

**Scheduled maintenance** Revisit the existing codebase

Follow a review lesson back through curation to the coding agent. The same guidance can reach the reviewer, production checks and scheduled maintenance independently.

Read the diagram as text
- **Company knowledge.** Documentation, product specs and business decisions
- **Past outages.** What the team learned from production failures
- **Curated knowledge.** Collect and select guidance for agents to reuse
- **Coding agent.** Apply the lesson on the first attempt
- **PR review.** Check proposed code against what the team has learned
- **Production verification.** Check deployed behavior against expectations
- **Scheduled maintenance.** Revisit the existing codebase
- Company knowledge → Curated knowledge: Supplies requirements and decisions.
- Past outages → Curated knowledge: Contributes incident lessons.
- PR review → Curated knowledge: Contributes review lessons.
- Curated knowledge → Coding agent: Guides implementation.
- Coding agent → PR review: Submits proposed code.
- Curated knowledge → PR review: Informs later reviews.
- Curated knowledge → Production verification: Shares relevant context.
- Curated knowledge → Scheduled maintenance: Shares relevant context.

07 [12:41 ↗](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=761s)

### Where engineers still intervene

If all four loops work, can the team turn out the lights and leave the factory running? Finch’s answer at [12:41](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=761s) is that “the factory runs dim, not dark.”

Engineers still audit risky changes, inspect the evidence behind a decision and verify that the software actually works. They handle exceptions during rollbacks and incidents. Finch is particularly skeptical of agents’ ability to review architecture, another place he would keep engineers involved.

Then there’s the work of supplying the why. A check can compare a PR with a ticket, but somebody has to explain the product intent, the tradeoffs the team accepted and the business decisions behind those requirements. Engineers help put that knowledge into the system. They also build the factory itself, including the rules that decide which changes can ship without them.

[Transcript download](https://ai.engineer/api/data/transcript?slug=youtube-5b6f4d4aae13c815cb7e&format=json)

Full transcript

Loading transcript…

## 主辦方機器逐字稿

[0:13](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=13s) Uh, my name is Andrew, and I'm excited to talk to you today about the Safe Software Factory. Uh, but first, a little bit about me. Uh, I am a Staff Software Engineer at Sonar. I work on Gitar, which is Sonar's AI code review product. Uh, and previously, I was at, uh, Uber working on the driver trip experience and navigation. Uh, and then after that, I was at a health tech startup called Forward for a little while, uh, building a sort of an AI-enabled primary healthcare system.

[0:52](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=52s) Okay, so the software factory, this is like the hottest buzzword in our industry right now. Everyone's talking about software factories. Everyone's trying to build a software factory. And the question is-- well, oh, well, so first of all, um,  most of you probably know what this is already. Um, but if you don't, I'll just give a really quick overview. Uh, this is sort of the, the main software development life cycle loop, uh, as it existed before the AI era. So we have, uh, inputs, basically product specs, feature requests, tickets,

[1:39](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=99s) things like that. Um, we take those into the planning step if they're-- especially if they're complicated. Uh, and then we, then we build, then we write the code. Uh, and then we, um, uh, put up a PR, and that PR gets, uh, reviewed, and it goes through CI, and then it eventually merges. Uh, and then we deploy that to production, and then users interact with our software, and they give us

[2:08](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=128s) feedback, or they find bugs, um, or we might also get some monitoring or, and alerts as well. And then those go back in as more inputs, and the, the cycle continues. A-and so, um, in the, in the era of agentic coding and AI, automation has followed every bottleneck. So the bottleneck used to be the, the coding part, the building. Um, now with coding agents, that's been automated.

[2:39](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=159s) Um, and now the bottleneck has sort of shifted over to the, that review step, and we're starting to introduce, uh, AI code review systems for that. Um, and then-- and we're seeing, uh, AI systems and automation happen really at every step of this now. Uh, so we're starting to see AI systems for monitoring deployments, controlling rollouts, triaging, uh, triaging, you

[3:09](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=189s) know, tickets and incidents, planning. And so this, this here is the sort of software factory that we're, that we're creating. And, and so the question that we all have now is: how do we make this factory safe, right? Uh, in other words, how can we introduce enough layers of verification into this so that we can trust that the software coming out of it is-- it works as ex-expected, it's free of bugs, free of security vulnerabilities?

[3:47](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=227s) Um, our CEO, s-- uh, Tariq said recently, "Code is abundant, confidence is not." So what I'm gonna talk about today is just how we at Sonar have been thinking about, uh, how to introduce, uh, confidence, uh, at, at all sort of, all different points within this software factory.

[4:11](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=251s) And, uh, we're approaching this, this challenge with a defense in depth approach that comes from adding more loops, you might not be surprised to hear. And I'm gonna talk about four of them today in particular. So there's the loop one, which is the PR checks loop. Uh, loop two, uh, which is the post-deploy verifications loop.

[4:38](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=278s) Loop three, uh, which is the maintenance loop. And loop four, which is the knowledge loop, and this is kind of a, kind of a special loop. Uh, so first, I'm gonna talk about loop one, the PR checks loop. So this is the loop that we probably all have in, in some form. Uh, you put up a PR, it goes through some CI checks, it gets a code review. Nowadays, it's probably getting an AI code review as well. Um, but we're starting to see a lot more automation being introduced here as well. So we're starting to see agents pushing fixes to

[5:14](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=314s) respond to the code review comments. Um, and this loop kind of goes around and around until the PR turns green. And there's actually a lot more that we can be doing here, um, because catching a problem at this point is still cheaper than after it merges into the codebase. Uh, so we have a, a real opportunity here to widen this review past the sort of normal tests and code review that most of us do. So of course, we have AI code review. We can also do static analysis here. Many of us do that. Uh, we could do

[5:57](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=357s) what's called functional validation. So this is where we can look at, uh, what the ticket asks for and see if the PR actually addresses those things. Um, we can look at rules that the team may set for coding conventions, uh, see if, uh, best practices, things like that, see if the PR is a-adhering to those.

[6:24](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=384s) We can look at knowledge. So this can be knowledge accumulated from company documentation, from things that have been learned on past code reviews or past outages. Uh, we could do cross-repo checks, so we could actually look at other repositories and see if anything in, in this PR, uh, will break or cause something to break in another repository.

[6:49](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=409s) Uh, we could do cross-PR analysis, so we can look at all the other open PRs as well and see if there's anything, uh, in this PR that conflicts with one of those. We could do security review, check for vulnerabilities, secrets, dependencies.

[7:10](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=430s) We could do end-to-end testing. So for example, if this is a web app, we could open up in a browser and, and click around and see if it works as expected. Um, and finally, we can do risk assessment. So we could sort of, uh, look at this and compute, uh, the blast radius and sort of categorize this into, like, low, medium, or high risk, and that can actually help us determine if this is a PR that a human even needs to look at, at all.

[7:41](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=461s) And so all of these things can flow into this, this sort of decision, this merge gate, this decision of whether this PR is mergeable. And of course, uh, every time a, a fix is pushed, all of these run again, at, at least in some degree. And, and with all of this, it's important to gate the-- that merge decision, not just on the fact that a test ran or that it passed, but on the evidence. So that would be things like the actual code review findings, the results of the quality gates, uh, any vulnerabilities, um, the risk level. So all of that can be, uh, basically fed into this merge gate and checked against criteria that the, the team can set for what is a mergeable PR.

[8:28](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=508s) And when you record that evidence, uh, to the PR, it just makes this, uh, the merge gate much stronger. And so what we're seeing now, uh, with teams who do this well, uh, is that they can actually delegate more and more trust, uh, to this type of automation on the PR review. Uh, so we're seeing teams begin to turn on not just automatic merge blocking, but, uh, even auto-approve, in some cases for low risk changes, a-and even auto-merge for certain types of PRs that are, that are low risk and approved.

[9:07](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=547s) And this can just free up a lot of review bandwidth for human reviewers to review the, the more high risk changes. Okay. So now, um, I'm gonna talk about loop two, which is our post-deploy verification loop. Uh, so this is, I would say, very much in its early stages right now. People are experimenting with all kinds of things here. Um, but the idea is that once your code is deployed, uh, you can have-- you, you can build AI systems to check, uh, to read, like, production logs, traces, and metrics, and see if your code is actually behaving as you expect it

[9:46](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=586s) to in production. And then from there, you can actually, um, uh, we're starting to see things like agentic rollout, where agents can decide whether to widen a rollout or roll back, turn a feature flag off. And you can also do, uh, AI outage monitoring, so you can, uh, monitor alerts and, uh, use AI systems to help you, uh, root cause and fix outages.

[10:18](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=618s) Okay. Uh, so moving on to loop three. Uh, so this is what I call the maintenance loop. Uh, this is kind of a, a parallel loop that runs alongside your main software development, uh, life cycle loop. And this is where we continuously scan the codebase on some schedule, and we check for a lot of the same things that we check for on the PR. We, we could do code review, static analysis, security checks, et cetera. And then we can-- if we find an issue, we can open up a

[10:48](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=648s) remediation PR to address that. And this lets us catch things that we couldn't catch in the PR. So for example, you could imagine, um,  maybe a new rule was introduced after code merged, or a new vulnerability was published after code merged. Um, or even something like slow drift, where you, you slowly get duplication or complexity building up that you can't really see on a single PR. Uh, you can catch

[11:17](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=677s) these kinds of things here with these, uh, with the continuous codebase scans. Okay. And so finally, we move over to the knowledge loop. And, and this is becoming-- We're seeing this become a very important, uh, loop for a lot of companies. Um, every company has a lot of knowledge, documentation, product specs, um, business decisions, um, and the agents do a better job if they have that knowledge, right? So,  this loop basically

[11:56](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=716s) collects all that knowledge from different sources, as well as things that were learned on prior code reviews and from prior outages. It's curated, and then it can be, uh, fed into all of the other loops, all of these other agents, um, so they can, uh, do a better job.

[12:19](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=739s) And, and for example, this is really powerful with your coding agents because if they have some of this knowledge, they can probably do a better job the first time, fewer issues, um, and then you'll, you'll wind up with basically fewer review laps at the, uh, review stage.

[12:41](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=761s) Okay. So what does this mean for our role as human software engineers in this factory? Uh, you might be asking, "Okay, so if, if we nail all of this, can we just, uh, turn the lights out and run a dark factory?" Uh, and I would say probably not, not right now. Uh, I like to say the factory runs dim, not dark. It's still very important for us to  intervene in places where our

[13:11](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=791s) expertise is, is really important. Uh, so that would be things like auditing risky code, um, verifying that evidence, verifying things are actually working as expected, handling exceptions like rollbacks and incidents, uh, reviewing architecture. Agents are not very good at this yet, I would argue. Um, and

[13:40](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=820s) supplying the why or, or helping to build that knowledge that, that powers all these agents and all these loops. Supplying the product intent, the trade-offs, the business decisions, things like that. And of course, we engineer the factory ourselves, right? We're, we're-- we've sort of moved into this era where we're, we're building the software factory as a whole.

[14:07](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=847s) So with that, I hope that gave you sort of a framework for how to think about, um, not just how to build your software factory, uh, but how to build a safe software factory. So thank you. That's all.
