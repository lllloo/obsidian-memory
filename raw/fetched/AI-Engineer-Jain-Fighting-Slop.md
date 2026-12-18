---
title: "Fighting Slop — Ankit Jain, Aviator"
description: Aviator 九人團隊 PR 量翻四倍後，用六個做法把審查從逐行讀碼移到意圖、證據與決策
created: 2026-12-18
updated: 2026-12-18
source: https://ai.engineer/talks/Hs6nyeN5-bw-fighting-slop
published: 2026-12-04
tags:
  - coding-agent
  - testing
---

> [影片](https://www.youtube.com/watch?v=Hs6nyeN5-bw)，上架日以台灣時間計。AI Engineer 官方閱讀頁由 defuddle 轉存，導言、第 01 節段首的講者連結與 Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-cd07a1729e35ba69e196&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Aviator’s nine engineers went from merging about 100 pull requests a week to 400. Ankit Jain walks through three attempts to keep up with review and the six practices that emerged, from making agents disagree to giving humans ownership of the checks.

![](https://i.ytimg.com/vi/Hs6nyeN5-bw/hqdefault.jpg)

## Slide chapters

29 slide and demo groups · Timestamps are approximate.

![The speaker introduces the team's code review experience and discloses that the company sells the resulting tool. A caution to the audience appears in yellow.](https://assets.ai.engineer/sites/aiecode2025/sha256/090ca4cb543dcf5ab27fa5255d310a1a7763fd333a7f246dcd5b2b05a85066fe.webp)

Code Review and Commercial Disclosure 0:21 “So be suspicious of me” is the line Ankit Jain highlights in yellow. He’s about to recount a year of code review struggles at Aviator, which also sells the tool his team ended up with.

![A Swiss cheese diagram illustrates five layers of verification, including option comparison, deterministic guardrails, acceptance criteria, permissions and adversarial verification. An article reference and QR code appear below.](https://assets.ai.engineer/sites/aiecode2025/sha256/9f0fedfdbf378b4144da98594494c519cdd9efe87001be0a7ade0004127fb812.webp)

Code Reviews Are Dead 0:30 In his March 2026 Latent Space article, Ankit Jain proposes replacing human code review with five layers of verification. The Swiss cheese diagram shows why they work together: each check can catch mistakes that slip through the others.

![Section 01 introduces the team's experience with code review and three approaches it tried first.](https://assets.ai.engineer/sites/aiecode2025/sha256/f87ce8347407425dc36f72ff2a136462d0928a3467b7a55a399e3777750b6987.webp)

Our Battle with Code Review 1:24 In a year, Aviator’s nine engineers went from merging about 100 pull requests a week to about 400. The first of three approaches they tried was AI review. Bots left most of the comments. Many were nice-to-have suggestions, but the bots also caught bugs.

![A January 2026 slide describes the team's expectation that an agent would implement a written specification and reviewers would examine the specification instead of the code diff. The right side is blank.](https://assets.ai.engineer/sites/aiecode2025/sha256/6aaa8b19494623cf27fd72bf7420beded8c0be130bb6e4c2fb76871255bab854.webp)

Attempt 2 – Write the Specs 2:06 In January 2026, Aviator tried reviewing specs while AI wrote most of the code. Jain says assumptions in a spec can go stale during implementation. If reviewers stop reading the code, they can miss where it diverges from the spec.

![Three highlighted figures describe code review limits. Defect detection declines after 400 lines, attention declines after 60 minutes, and the team's median AI-generated pull request contains 640 lines.](https://assets.ai.engineer/sites/aiecode2025/sha256/edf0ef98b4f9f55364ee8a84cb970700f6630e50ed8cd72daf90294416dab936.webp)

But we were never good at it 5:09 Aviator’s median AI-generated pull request spans 640 lines. That’s 240 lines past the point where defect detection dropped in SmartBear’s 2006 study of 2,500 Cisco code reviews. Reviewers’ attention also fell off after 60 minutes.

![A single reviewer reads once from memory. The diff shows what changed.](https://assets.ai.engineer/sites/aiecode2025/sha256/13480321664757fa93c45c37a88cd417a8d8ddbc5270e276e2a1fd878856c5cb.webp)

The diff was a bad place to review 5:24 A diff shows what changed but leaves out why. One reviewer has to reconstruct the intent from memory and judge whether the code meets it in a single pass.

![A pull request with 18 review submissions and 14 discussion threads illustrates automated findings and human feedback about implementation, naming, and user communication.](https://assets.ai.engineer/sites/aiecode2025/sha256/27da1f22404caa15afdf07951792b7e1471f953dffe716ddf483d190d7277df1.webp)

What a review actually contains 5:39 The bot contributed 8 of 14 threads on PR #11318 and flagged the same query limit twice. Ankit Jain counted just one real bug, three rules the team had repeated before and two decisions, including whether to notify users when the bot extracted no comments.

![Two columns compare a coding rule about retrying failed operations with a decision about whether to notify users when no comments are extracted.](https://assets.ai.engineer/sites/aiecode2025/sha256/05a65c02175f9647632ce95be168fa63da61a8ace3d988ed2004413224bcea6c.webp)

Two kinds of review comment 6:24 Using GraphQLRetryableException so Celery retries is a rule a team can enforce. Should the bot notify the user on the pull request when it extracts no comments? Jain argues that fully automated review misses that judgment call.

![Six connected boxes outline a review process. Argue before opening a pull request, capture intent and criteria, codify repeated comments, prove each criterion with evidence, debate decisions, and own the rules.](https://assets.ai.engineer/sites/aiecode2025/sha256/fddd633b63f6288675d52cd05a88319ea2f40ff9f580ee08f2c3e48c24a95529.webp)

The new shape of review 6:58 Code review starts before the pull request. Agents challenge each other, the team records intent and turns recurring comments into automated checks, and each criterion needs evidence. Humans debate whether they’re building the right thing and own the rules.

![Argue is highlighted in yellow as the first of six review steps. The slide recommends letting agents argue before a pull request exists.](https://assets.ai.engineer/sites/aiecode2025/sha256/9b777ef8f726415383d6cc4d4e656ee8aefb38fae1c2c80e77efbf31a49fafc6.webp)

Argue — Let the agents argue before the PR exists 8:10 The first of six review steps happens before anyone opens a pull request. Jain gives two agents opposing goals: the coding agent defends its implementation while an independent review agent looks for defects.

![The review skill from attempt 3 now argues with the author's agent.](https://assets.ai.engineer/sites/aiecode2025/sha256/5d48d1f4e6270a7d80215d9adf653b410d277871f723496372d3a6a0593d3453.webp)

The review skill argues with the author's agent 8:23 Jain gave the self-review skill from attempt 3 an independent role. Before anyone opens a pull request, the coding agent defends its changes and the review agent looks for defects. The two agents can use the same model.

![A pull request review lists four issues with outcomes marked decided, won't fix, follow-up and human call.](https://assets.ai.engineer/sites/aiecode2025/sha256/b3e4055f13d8b6d9bd60ec3dea5794d512e5add4f81643afa45bf1ba225a6a48.webp)

Read what they disagreed about 8:55 Jain records how each disagreement between the coding and review agents ends so the next reviewer can tell an accepted risk from unfinished work. On PR #17741, the warning stays as is, the docs get a follow-up, and a human decides what to name the new key.

![Specifications take time, lack a feedback loop and drift from implementation. A highlighted line compares this process to the waterfall model.](https://assets.ai.engineer/sites/aiecode2025/sha256/b398567a49a5f75334311365a8b484022e5294fb221eac11c28723eafb418132.webp)

Why specifications fail 9:45 Ankit Jain’s team wrote specs but never went back to fix them when the implementation drifted. Without that feedback loop, Jain argues, developers are back to the waterfall model they moved away from over 20 years ago.

![Intent explains why a change is needed. Acceptance criteria describe expected behavior. Both apply to a one-line bug fix or a thousand-line feature.](https://assets.ai.engineer/sites/aiecode2025/sha256/3ed9ab3f701b66f295fd82eada948c4ebc2516338cf2c2fd6a2f3d447181dcb8.webp)

What can replace a specification? 10:37 Ankit Jain suggests capturing two things for every change, from a one-line bug fix to a 1,000-line feature. Intent explains why you’re making the change. Acceptance criteria describe how the software should behave afterward.

![An annotated coding-agent conversation links the initial request to intent and subsequent implementation decisions to acceptance criteria.](https://assets.ai.engineer/sites/aiecode2025/sha256/5b00bce59829bd06fc9fe381bea059b7d3ed3ac8b8e9b439fe75b616f8def9e3.webp)

Where intent and acceptance criteria live 11:09 The first prompt gives Claude Code the intent to rate-limit the exports endpoint. Jain recommends capturing the developer’s follow-up corrections as acceptance criteria, including reusing RateLimiter and leaving authentication to middleware.

![A six-step sequence highlights step three, Codify, above the instruction to turn repeated comments into rules.](https://assets.ai.engineer/sites/aiecode2025/sha256/878d507638157ff4bda11ad403bd154403765fb4cb9a4c03c893556996958481.webp)

Codify is the third of six steps. Jain’s team went through a year of code review comments to find recurring feedback on correctness and behavior that they could turn into reusable rules.

![Three connected boxes show how to reduce review comments, classify them and distill repeated feedback into rules.](https://assets.ai.engineer/sites/aiecode2025/sha256/9df5d432f681cd0944c51c6fc97d1fc66e7791383e79fa80e7feaa4579ada096.webp)

We mined our 1 year of comments 11:47 Aviator dropped bot summaries, empty comments and bare approvals from a year of code reviews. The team then sorted rules from proposals, one-off fixes and questions, and merged repeated feedback into a single rule for each recurring issue.

![Mining 11,400 review comments yielded 212 candidate rules and 64 approved invariants.](https://assets.ai.engineer/sites/aiecode2025/sha256/9e168d7d53831e38b74e025ae3fa7e5891fb8bdb040d8fce844b11707a665794.webp)

What came out 11:59 In a single scan of a year’s worth of code reviews, Aviator distilled 11,400 comments into 212 candidate rules. The team approved 64 as invariants, rules written in English that the code should continue to satisfy as it changes.

![A table defines an audit-log rule for actual configuration changes, its GraphQL and API scope, a two-save verification test and its origin in 23 review threads across 17 pull requests.](https://assets.ai.engineer/sites/aiecode2025/sha256/d0a17667234b85263de42efcac39f72265d01b2864bac833fe9be4d73df7219a.webp)

An invariant, defined 12:20 Change a repo or account setting, then save it again unchanged. The audit log should show just one new entry. The team traced this rule to 23 review threads across 17 PRs. Jain recommends assigning an owner to keep it current.

![A YAML rule flags Python requests calls that lack a timeout argument. A note traces the rule to feedback across nine pull requests.](https://assets.ai.engineer/sites/aiecode2025/sha256/0c8a6a03ea44e5fab0aeb713309ed0867285651a25c1c12624f6d1e21a06fd48.webp)

A review comment, compiled 13:25 Jain’s team turned feedback from nine pull requests into an ast-grep rule that flags calls to Python’s requests library when they omit a timeout argument. The team converted 19 of its 64 rules into deterministic checks.

![Large black text on a pale background reads “Every comment your team repeats is a guardrail you haven't written,” with the final phrase highlighted in yellow.](https://assets.ai.engineer/sites/aiecode2025/sha256/c34f3bfcd8cba4ec0dafb291cd6c2879339a1895ce797c1b08503faf06872731.webp)

Every comment your team repeats is a guardrail you haven't written 13:48 Repeated code review comments tell you which checks to automate. Jain’s team turned 19 of 64 rules into deterministic checks, including one that flags HTTP requests without a timeout.

![Four connected boxes show how to turn a criterion into a scenario, start a pull request preview environment, have an agent exercise it and capture screenshots, requests, responses and logs.](https://assets.ai.engineer/sites/aiecode2025/sha256/3ae390908f7e6b6112ff9ebc3180fd788073e3cf6f6ffe3227180b0c07b8cfd7.webp)

How a criterion gets proven 14:18 Aviator turns each acceptance criterion into a QA scenario and spins up a preview environment from the pull request. An agent runs the scenario and captures the screenshots, requests, responses or logs a reviewer needs to verify the behavior.

![Rule 38 passes. A queue settings screenshot and six evidence rows show that changing the configuration creates one audit entry, saving again without changes creates no additional entry, and the console reports no errors or warnings.](https://assets.ai.engineer/sites/aiecode2025/sha256/815c18b55878ec8f6b0b601edb3cf6ce252cfa51bc9ffd11abbeb717e81ce234.webp)

Verified with well-defined steps 14:40 The agent saves the queue settings twice. Both requests return 200, so it checks the audit log after each save. Changing the settings adds one entry. Saving them again unchanged leaves the count at one, verifying the “only when” part of Rule #38.

![Three columns describe decisions made while working with a coding agent, disagreements between review and coding agents, and changes prompted by failed verification. Each includes a retry behavior example.](https://assets.ai.engineer/sites/aiecode2025/sha256/7cc4a5ff71a9f69629a1f46f37668e6346cdbff569d6a07a416124280e1eef7c.webp)

Where decisions come from 15:50 The coding agent asks whether to retry 4xx responses but caps backoff at 10 minutes without asking. The review agent flags the risk of duplicate delivery. A preview run catches the code retrying a 429 immediately, ignoring Retry-After.

![Reviewers skim settled decisions, resolve issues agents could not settle, reopen decisions they would make differently, and discuss them with the author. The final action is highlighted in yellow.](https://assets.ai.engineer/sites/aiecode2025/sha256/000146d7e186766a88e4b27bd30e2431578531a82a35716d8f2aa5cfb73cf0f3.webp)

What you do with decisions the coding and review agents make 17:09 A pull request’s decision history lets you skim settled questions and resolve the ones agents left open. You can reopen even a settled decision. Talking it through with the author is how you learn how the system works.

![Responsibility shifts from line-by-line review to owning the rules that check the code and maintaining an understanding of the system. The last point appears in yellow.](https://assets.ai.engineer/sites/aiecode2025/sha256/d546655fb9f294d261b0007d5fc2f7f8ee450c9b97183954b2669689fe057b83.webp)

Responsibility now 19:31 As reviewers move away from reading every line, they take responsibility for the rules that check the code. Jain highlights a second duty in yellow. Engineers must still understand the system or risk accumulating what he calls “context debt.”

![Weekly pull request merges quadrupled. Median merge time fell from 2.1 days to 3.4 hours, human discussion threads per pull request fell from 6.2 to 1.3, and reverts per 100 pull requests fell 40%.](https://assets.ai.engineer/sites/aiecode2025/sha256/aadd75fa5787b6811b1abca639403c7b561d8c252456ec7f024e6b2393ffb859.webp)

The numbers 19:47 A year later, Aviator merged 4× as many PRs per week, and median time to merge fell from 2.1 days to 3.4 hours. Human discussion threads per PR fell from 6.2 to 1.3 as reviewers shifted from line-by-line corrections to design decisions.

![Two similarly sized pull requests are compared a year apart. Time open fell from five days to two hours and 25 minutes, and discussion threads fell from 14 to four. Review evidence expanded to include screenshots, requests and citations.](https://assets.ai.engineer/sites/aiecode2025/sha256/89ef36d840e84d36558571b25e1c2619d005b1a0bd9abdb28dd02da4a10491b6.webp)

Same size, a year apart 20:40 Two similarly sized PRs a year apart stayed open for 5 days and 2h 25m, respectively. The newer PR gave reviewers screenshots, requests and citations to check what worked, rather than just a green CI result, leaving a clearer audit trail.

![Five things to review are intent, which explains why a change exists, acceptance criteria, which define completion, invariants, which establish guardrails, decisions, which explain trade-offs, and evidence, which demonstrates that the change works.](https://assets.ai.engineer/sites/aiecode2025/sha256/d96b940794df19d62292d2ee874fe0718e8d3e2a06567e3692688ba7b225299b.webp)

Stop reading diffs. Read these instead 22:22 Jain distinguishes acceptance criteria, which describe how behavior should change, from invariants, the code quality rules every change must preserve. He asks reviewers to check why the change exists, weigh the trade-offs and examine proof that it works.

At a glance

### Ideas worth remembering

- Preserve the decisions made during implementation. A starting spec can go stale, and the final diff often hides why the team accepted a risk or deferred a fix.
- Separate acceptance criteria for the current change from invariants that apply across changes. Match each claim to evidence a reviewer can inspect.
- Before relying on a script to enforce a review rule, run it alongside model review and compare findings. In a single scan of a year’s review comments, Aviator distilled 200 candidates into 64 rules and converted 19 of those rules into deterministic checks.
- When verification fails, record whether the agent changed the code or changed the requirement. A later passing result alone can conceal a consequential decision.
- Manual code review gives engineers a way to check whether new verification rules catch the problems they expect. Aviator’s engineers spent the first month reviewing both the code and the rules.

01 [0:12 ↗](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=12s)

### Nine engineers, four times the pull requests

A year earlier, Aviator’s nine engineers were merging about 100 pull requests a week. Now they were merging 400. Somewhere along the way, the team had gone from humans writing code with AI assistance to AI writing most of the code with human assistance. The same nine people still had to review it.

[Ankit Jain](https://www.aviator.co/blog/author/ankitjain/) made the case for [killing the code review](https://latent.space/p/reviews-dead/) in Latent Space in March. Aviator was already experimenting with alternatives by then. The team eventually built a product around what it learned, a commercial interest Jain flags up front.

**First, add an AI reviewer.** Bots quickly accounted for most of the comments. Many were optional improvements, punctuated by the occasional real bug that made the whole exercise feel worthwhile. The more interesting change was in the comments humans still wrote. Most were about decisions.

**Next, review the spec.** In January, engineers tried writing specifications, letting AI generate most of the implementation and concentrating their review on the specifications. Implementation exposed assumptions that no longer held. The team rarely went back to correct the documents, and once people stopped reading the code, nobody caught the growing discrepancy. Aviator went back to reviewing diffs.

**Finally, move review ahead of the pull request.** The team wrote its own agent skill, supplied context specific to the codebase and added hooks so authors could run a review before submitting their work. The findings were better than the bot’s. By the time a human arrived, there were fewer issues to resolve. But the human still had to read the diff, and the agent’s findings largely disappeared with the coding session.

That third attempt came closest. The team had found a useful place to do the work. It was throwing away much of what the next reviewer needed to know.

[0:42](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=42s) [1:12](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=72s)

02 [3:49 ↗](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=229s)

### What are the humans doing in a code review?

![Six connected boxes outline a review process. Argue before opening a pull request, capture intent and criteria, codify repeated comments, prove each criterion with evidence, debate decisions, and own the rules.](https://ai.engineer/api/talk-essay-media/fddd633b63f6288675d52cd05a88319ea2f40ff9f580ee08f2c3e48c24a95529)

Code review starts before the pull request. Agents challenge each other, the team records intent and turns recurring comments into automated checks, and each criterion needs evidence. Humans debate whether they’re building the right thing and own the rules.

In a [2013 Microsoft study](https://www.sback.it/publications/icse2013.pdf) Jain cites, 44% of developers and testers ranked finding bugs as their top reason to review code. Only 14% of the comments researchers analyzed identified bugs. Those percentages count different things, but the discrepancy raises a useful question. What else are people getting out of all that reading?

For a team maintaining a shared system, review is one of the ways engineers build a mental model of each other’s work. A diff makes that surprisingly difficult. It shows what changed and leaves one reader to reconstruct the reasoning from memory. There’s also the sheer volume. Jain compares the [400-line limit per review](https://static0.smartbear.co/support/media/resources/cc/book/code-review-cisco-case-study.pdf) recommended in a 2006 Cisco study with a median of over 600 lines for the AI-era pull requests he describes.

Consider one pull request Jain reviewed. What kinds of work did its 14 discussion threads represent? Eight threads came from bots. Looking at the substance of the feedback, he counted just one real bug, three rules the team had already repeated in earlier reviews, and two decisions.

The repeated rules and the decisions call for different treatment. If everyone agrees on a coding standard, asking someone to remember it on every PR is expensive. If engineers disagree about an architectural choice, the conversation itself is valuable. Automating the whole review risks losing the part where teammates learn how their system works.

There’s some irony in Aviator’s solution. The team set out to kill one activity and ended up with six. **Argue, capture, codify, prove, debate and own.** Each preserves a different part of what a good review accomplishes. Teams can implement all six without buying Aviator’s product.

[3:49](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=229s) [4:19](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=259s)

03 [8:00 ↗](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=480s)

### 1\. Let the agents argue before a PR exists

The pre-submission review skill became an independent reviewer that could challenge the author’s coding agent. The two agents can use different models, although the important configuration choice is their goals. The reviewer looks for defects. The coding agent has a reason to defend its implementation and push back on proposed changes.

What should survive that exchange? Write down every disagreement and its outcome. Two perfectly reasonable outcomes can leave the current code untouched, yet mean very different things to the next engineer.

- **Accepted risk.** The agents found a concern, but addressing it would add complexity the team can live without. Leave the implementation alone and preserve the reasoning.
- **Follow-up.** The concern warrants a fix in a separate pull request. Keep a record so someone can find it again.

An agent inclined to fix everything can make the code more complicated in the process. Recording the disagreement gives a human reviewer a chance to challenge either outcome, even when there is no corresponding line in the diff to comment on.

[8:00](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=480s) [8:21](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=501s)

04 [9:27 ↗](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=567s)

### 2\. Capture intent while the requirements are changing

![Intent explains why a change is needed. Acceptance criteria describe expected behavior. Both apply to a one-line bug fix or a thousand-line feature.](https://ai.engineer/api/talk-essay-media/3ed9ab3f701b66f295fd82eada948c4ebc2516338cf2c2fd6a2f3d447181dcb8)

Ankit Jain suggests capturing two things for every change, from a one-line bug fix to a 1,000-line feature. Intent explains why you’re making the change. Acceptance criteria describe how the software should behave afterward.

A specification can still do useful work if somebody keeps it current. Aviator’s experiment failed on precisely that maintenance obligation. The implementation taught the team things that never made it back into the document. Freezing the requirements up front recreated much of the problem with waterfall development.

A lighter approach borrows two ideas from behavior-driven development. Both fit a one-line correction as readily as a thousand-line feature.

- **Intent** explains why the change exists. Start with the Jira ticket, the initial instruction to the agent or the specification the engineer supplied.
- **Acceptance criteria** describe how the result should behave. Extract them as the engineer clarifies requirements, corrects the agent or settles a question about what the software should do.

The starting request and the subsequent conversation contain different information. Saving only the first prompt reproduces the weakness of the frozen spec. Saving the behavioral decisions as they emerge gives the reviewer an up-to-date set of claims that can actually be checked.

[9:27](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=567s) [9:57](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=597s)

05 [11:18 ↗](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=678s)

### 3\. Turn a year of repeated comments into standing checks

Aviator mined a year of review comments, extracted the useful ones, classified which could become rules and merged similar suggestions. One pass produced **64 rules from 200 candidates**. The team calls these rules *invariants*. An acceptance criterion belongs to a particular change. An invariant describes a standard that should continue to hold across changes.

Writing an [invariant](https://docs.aviator.co/verify/concepts/invariants) in English gives the team a common way to describe everything from a simple lint check to a more complicated requirement. Each entry needs enough information for someone else to enforce and maintain it.

- **Rule.** What must hold?
- **Scope.** When and where does it apply?
- **Verified by.** What check would establish that it holds?
- **Provenance.** Which earlier feedback explains why the rule exists?
- **Owner.** Who will correct it when the codebase or the team’s judgment changes?

The English description can stay useful even as the implementation of the check changes. An agent can attempt to turn the rule into a deterministic script. Aviator first runs the script in **shadow mode**, applying both the model and the script to the same rule so their findings can be compared. Once the team is satisfied with the script, it promotes that check.

What does that conversion buy you? Take the rule that every request call must have a timeout. Aviator expressed it in `ast-grep`, which matches the structure of source code. The check can look for request calls that omit a timeout without asking a model to reconsider the policy on every PR.

That check answers a narrow question. Whether a particular timeout is appropriate, or how the application behaves when it expires, takes more evidence. Aviator converted **19 of its 64 invariants** into deterministic checks. AI helped the team build checks it could subsequently run predictably without fresh model judgment.

[11:18](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=678s) [11:48](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=708s)

06 [14:00 ↗](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=840s)

### 4\. Give each behavioral claim evidence a reviewer can inspect

The missing piece in Aviator’s spec experiment was a way to compare the promised behavior with the implementation. The new system takes the acceptance criteria, creates a verification plan, starts a server and directs an agent to exercise the application. This is recognizable QA work. The agent executes the plan and brings back observations for a reviewer to inspect.

For a single criterion, what would let you reconstruct what happened? In Jain’s example, the agent collects screenshots alongside the requests it made and the responses it received.

Together, those records let the reviewer connect what appeared in the interface to what the application sent and received. Other claims need different evidence. Network activity, test runs and traces can expose behavior the screen hides. A structural check such as the timeout rule can answer a question about the code directly. The reviewer still has to decide whether the observation covers the criterion.

A useful companion example is Aviator’s [public review of an Umami chart selector](https://app.aviator.co/showcase/1754). The feature lets users share a chart by keeping the selected metric in the URL. With an unfamiliar value such as `?metric=foo`, the application passed the value to the API, received a `400` and displayed an error. The run exposed a question for the team to settle. Should an old or hand-edited link fall back to the default chart?

[2:08](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=128s) [2:39](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=159s)

07 [15:06 ↗](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=906s)

### 5\. Review the decisions, including the ones hidden inside fixes

![Reviewers should skim settled decisions, resolve questions the agents could not settle and reopen choices they would make differently. The final line highlights discussing decisions with the author.](https://ai.engineer/api/talk-essay-media/99359b5dd660dc9add12b2397a589849579ff03ea09671ac0da16a84a8bf5d27)

What you do with decisions the coding and review agents make

There are three particularly good places to recover decisions. The first is the author’s conversation with the coding agent, where even a small correction can settle an ambiguity. The second is the argument between the coding and review agents. The third is easy to miss. When verification fails, the agent can change the implementation or revise the requirement. Both choices deserve a record.

By the time a person opens the PR, which calls still need attention? Aviator collects decisions in a file associated with the change. Some issues have an agreed resolution, some prompted a fix, and others carry a flag asking for human judgment.

Jain gives reviewers three jobs. **Skim** what is settled. **Settle** what the agents could not resolve. **Reopen** any call you would make differently, including one a human already made. That last permission matters. A decision marked settled can still be the most interesting thing to discuss with the author.

Consider the two ways out of a failed verification. A later passing result can obscure whether the software changed or the team changed its mind about what was acceptable. Recording both paths gives the reviewer a way to find that decision even after the failure disappears.

The record remains useful after merge. A team can pull together a week’s decisions for one feature, revisit a worrying pattern or give a new agent the reasoning behind an earlier choice. Promised follow-ups become easier to track. A decision that keeps coming up may be ready to become another invariant.

### Where did the decision behind a passing change come from?


**Author feedback** An engineer clarifies behavior or corrects the coding agent.

**Agent disagreement** The coding and review agents dispute a proposed change.

**Verification fails** The implementation and the expected behavior disagree.

**Change the code** Revise what the software does.

**Change the requirement** Revise what the check expects.

**PR decision record** Keep the choice and its outcome, including anything that still needs human judgment.

**Author and reviewer** Skim settled calls, resolve open questions and reopen decisions they dispute.

A failed check can prompt a change on either side of the comparison. Both paths feed the same review record, alongside decisions made independently during implementation and agent review.

Read the diagram as text
- **Author feedback.** An engineer clarifies behavior or corrects the coding agent.
- **Agent disagreement.** The coding and review agents dispute a proposed change.
- **Verification fails.** The implementation and the expected behavior disagree.
- **Change the code.** Revise what the software does.
- **Change the requirement.** Revise what the check expects.
- **PR decision record.** Keep the choice and its outcome, including anything that still needs human judgment.
- **Author and reviewer.** Skim settled calls, resolve open questions and reopen decisions they dispute.
- Author feedback → PR decision record: Capture clarifications.
- Agent disagreement → PR decision record: Record the resolution.
- Verification fails → Change the code: Correct the behavior.
- Verification fails → Change the requirement: Revise the expectation.
- Change the code → PR decision record: Document the fix.
- Change the requirement → PR decision record: Document the revised requirement.
- PR decision record → Author and reviewer: Present decisions for discussion.

[15:06](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=906s) [15:37](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=937s)

08 [18:15 ↗](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1095s)

### 6\. Give the guardrails an owner

Code ownership used to come with a fairly straightforward explanation. You wrote the code, so you were responsible for what happened to it. If someone outside your team submitted a change, a reviewer who owned that part of the system could take responsibility for accepting it. With agents writing most of the implementation, even the author may be unfamiliar with substantial parts of the result.

The model cannot take responsibility when something goes wrong. Jain wants teams to take explicit ownership of the rules and the machinery that verifies changes. That means knowing what each check covers, keeping its scope current and being able to revisit the original reasoning when the rule starts giving the wrong answer.

Engineers also need to understand what they are building and how its parts work together. Jain calls the accumulated loss of that understanding *context debt*. Discussing decisions with the people who made them helps the team keep its mental model current as the volume of changes rises.

[18:15](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1095s) [18:44](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1124s)

09 [19:50 ↗](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1190s)

### A year later, median time to merge fell to 3.4 hours

What happened as the same nine engineers went from roughly 100 to 400 merged PRs a week? Aviator reports that median time to merge fell from **2.1 days to 3.4 hours**. PR discussion threads decreased, and the team also counted fewer reverts.

The two declines mean different things. Fewer threads partly reflect where the conversation moved. Engineers still debated choices, but much of that discussion now happened around the decision record. Jain takes the drop in reverts as an encouraging quality signal. This is one team’s before-and-after experience, so it cannot isolate the effect of the review changes or tell us how many defects escaped.

In an individual PR comparison, Jain contrasts five days open with roughly two and a half hours. The more lasting change is what remains available afterward. Screenshots and references to captured requests let engineers show an auditor which behaviors they checked and what happened when they exercised them.

Review still takes engineering time. Much of it now goes into refining invariants, debating decisions and improving verification. Every week the team looks back at the testing and QA it still performed manually and asks which parts it can automate next.

[0:42](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=42s) [1:12](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=72s)

10 [21:13 ↗](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1273s)

### The first 90 days start with a month of double work

The awkward part of adopting this approach is that the old review process is initially one of the best ways to find out whether the new checks work. Jain describes a gradual handover.

1. **Month one.** Keep reviewing code. Review the rules too, and check that they catch what the team expects. Budget for doing both jobs.
2. **Month two.** As the checks start catching recurring problems, expect to make fewer manual corrections. Use disagreements to find rules that still need work.
3. **By the end of month three.** Assess whether reading the intent and inspecting the evidence now tells reviewers more than routinely working through the whole diff.

The suggested first exercise is smaller than Aviator’s year-long experiment. **Mine the last 1,000 review comments.** Ask an agent to extract recurring concerns, pick the top 20 and write them as checks. Put those checks in continuous integration so they run on every change. The team then has something concrete to compare against its existing reviews.

Eventually a reviewer should be able to answer five questions from the material accompanying a change. Why does it exist? How should it behave? Which standing engineering rules apply? What tradeoffs did the author and agents make? What evidence shows the result actually works? [Aviator Verify](https://www.aviator.co/verify) is the team’s implementation of that workflow.

The hardest question comes after all five. If this change causes trouble next week, does anyone on the team understand the system well enough to explain why? As Jain puts it, “You can’t outsource your understanding.”

[21:13](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1273s) [21:43](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1303s)

### Resources

#### From the talk

- [How to Kill the Code Review](https://latent.space/p/reviews-dead/) Article [0:12](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=12s) 2026-03-02
	Jain’s March essay in Latent Space sets out his earlier five-layer proposal. Compare its emphasis on specifications with Aviator’s experience keeping requirements current during implementation.
- [Aviator Verify](https://www.aviator.co/verify) Reference [22:43](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1363s)
	Aviator’s implementation includes public reviews showing acceptance criteria, standing rules, decisions and the evidence behind individual findings.

#### Further reading

- [Umami example review — Bounce rate and visit duration charts](https://app.aviator.co/showcase/1754) Reference
	Follow an unrecognized metric parameter from a shared URL to an API error and a visible dashboard failure. The example separates the observed behavior from the open decision about how to handle it.
- [Excalidraw example review — New canvas backgrounds](https://app.aviator.co/showcase/1682) Reference
	An example of a verification gap. No scenario opened a drawing with a previously saved background color, so the review left that preservation requirement uncovered.
- [Aviator Verify documentation on invariants](https://docs.aviator.co/verify/concepts/invariants) Documentation
	Practical guidance on turning recurring repository conventions into testable rules, limiting their scope, assigning owners and recording exceptions.

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=12s) All right. So I will be sharing some of our battles with the code reviews in the last one year, but we also sell a tool that we ended up with. So please be suspicious of me. I'll start with this. Uh, many of you already are familiar with Latent Space. I wrote an article for this in March, which is like ten months ago, so like, you know, in AI years, it's like ten years. Um, I talked about, like, how to kill code reviews. We talked about building multiple layers. I will not go

[0:42](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=42s) too far into details. If you're interested, you can scan the QR code. But, uh, the reason I'm sharing this is a big part of what I'm sharing today is going to be some of the learnings in the last ten months, once, uh, beyond what we shared here. So the year we went four X. So we are a very small team. We are nine engineers. Um, a year ago, we were mer-merging about a hundred PRs per week and, um, now we are doing about

[1:12](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=72s) four hundred. So one of the main things which has changed, which everyone already is familiar with, we moved from human-written code with AI assistance to now predominantly AI-written code with human assistance.

[1:27](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=87s) So let's start with the battle. So what did we try first? This is sort of like, I'm guessing most of you are already using an AI reviewer. We started kind of like, you know, testing how the AI reviewers work. Um, you know, you're seeing vast majority of the comments come from bots, some from humans. The reality is, a lot of comments from bots we got were sort of like nice to have, but it did find bug. But whenever you find bug, you feel excited. It's like, okay, this is actually working. An interesting observation

[1:57](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=117s) we had was once we started using AI reviewer, most of the comments that humans are providing are actually not about bugs or correctness, it's about decisions.

[2:08](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=128s) Then our second one was, okay, let's just write specs. The spec-driven development. This was back in January. You know, we write the specs, and then most of the code gets generated by AI. We just review the specs instead of the diffs. So it kind of like reduces, creates one better proxy. The reality was, when you're writing specs, there's a lot of assumptions you make. Eventually, when things get implemented, a lot of this gets stale. But the bigger issue is now if you stop reading the code, there are drifts that nobody flags. And

[2:39](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=159s) because of this, we ended up going back to the reviews. The intent was written down, but nothing really checked whether we are actually still consistent with the spec.

[2:49](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=169s) And then our third attempt. This was probably the most interesting and useful one. Uh, we actually created our own review skill. So instead of us doing a review after creating a pull request, we essentially had our skill, which is like everyone go review your own code before you even submit it as a pull request. And we added hooks and stuff, so it kind of like happened beforehand. So we found better findings than the bot. Now, because it's actually very contextual, we've added more context specific to

[3:19](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=199s) our code base into the skill. Uh, but the reality was we were still reading the diffs, but it was after the fact, which means obviously there were lesser bugs, there were lesser concerns. You can move a little bit faster, but we still are, you know, having to read the diff. And the other thing was any findings that the agent found in this review skill sort of like got lost with the sessions. We kind of like really never even back to it. So it was a better reviewer, but we were still reading the diffs. So-- But this kind of like provided us with

[3:49](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=229s) a little bit of like, you know, sense of where we can go with this. But before we get into it, let's quickly talk about why do we even do code reviews today. This is a study done like back in twenty thirteen by Microsoft. Forty-four percent of people asked, why do they do code reviews, they said to find bugs. But only fourteen percent of analyzed comments actually were bugs. So this thirty percent gap is the real gap that we're gonna talk about today. Code review is not about the code. Code review is not about

[4:19](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=259s) the code. It's not about finding bugs. It's for us to build mental models. Unless you're vibe coding a single project by yourself, please don't care. In that case, you don't even need a code review. But if you're working in teams, you want to build your mental models. You need to understand how things work. Code review is about knowledge sharing. It is about knowledge sharing. It's not about finding bugs.

[4:43](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=283s) So human code reviews also find real issues, so they are still valuable. However, we are really, really bad at it. If you think you're a really good reviewer, please go back and check how many times an incident happened because you missed something. And that's because beyond four hundred lines, your quality of reviews drop significantly. And this is not me saying. This is a study done back in two thousand six, long before AI became a thing. And with AI, now we are generating every PR... A median PR is over six hundred

[5:13](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=313s) lines. So what does that mean for our AI quality? You know, even though we are reviewing code today, but are we really reviewing the code today?

[5:22](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=322s) And the reason is diff was always a bad place to do the review. You have one reviewer reading from memory one time. Diff only ch-- tells you what was changed, but never why. So what a review actually contains, this is sort of like another example where we provided-- I provided some reviews. This is, uh, me reviewing PR our own, and there were like half of them from the bot. As you can see, what we started doing was like, let's try to categorize what kind of

[5:52](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=352s) review comments do we make. Not all reviews are-- Not all review comments are the same. There are bugs, some of them are noise, some of them are nice to have. But there are also rules, kind of like, okay, this is what our code stand-standards are. How do we actually like, you know, enforce those standards? And there's also decisions, which is like, how do we really understand the concepts? Are we actually doing arch-architectural conversations? So in fourteen threads, eight were bot threads, only one was real bug, uh, three were rules that we

[6:22](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=382s) have also repeated in the past, and two were actual decisions.

[6:27](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=387s) So again, there are two kind of reviews pro-- primarily. One is about, uh, the quality, the code quality, which is like, is it correct, is it following our standards? And the second is decision, which is an opinion of a developer. If you automate the entire review, you miss the decision part entirely. Which brings us to our framework. Okay, so I'll share a little bit about, you know, how we think about reviews. Take it or leave it. Everything I share here, you can actually do it yourself. You don't need to use Aviator or any

[6:57](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=417s) other product for that.

[7:00](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=420s) So it's a lot. We have six steps. I was like, "Okay, we're killing one thing and we're creating six." But hear me out. What we are trying to do here is like break it down into different parts of what a value review provides and build it back, back up again. So we first start with argue. Argue is now you have multiple coding agents arguing with each other. We have capture. By the way, all of these things will go in detail, so don't need to, you know, take too many notes. Um, we have

[7:30](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=450s) capture, which is about like actually being able to capture what's going on in a session. Codify is about repeating-- capturing everything that can be automatically chec-checked, like linters, but like smarter. Uh, prove is like actually proving everything that the change is supposed to do is working. And debate is where humans partici-participate the most, which is like really seeing are we making the right decisions? Are we building the right thing? And own is the ownership.

[8:00](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=480s) You know, models cannot really own anything. So unfortunately, humans are still responsible on the line too when things go wrong. So let's start with argue. Let the agents argue before a PR exists. This is sort of like similar to some of the things I mentioned from my attempt three, where we created a self-review skill.

[8:21](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=501s) Now we argue with our author's agent. So essentially, we created a skill which works independently. You can also use a third-party model. You don't have to use the same model. But essentially what you're doing is creating this argument where a coding agent and a review agent are arguing with each other with different goals. And this goals part is important. This is why kind of like having two different agents is useful. Because now the goals is for coding agent to hold its ground versus the review agent to find defects.

[8:49](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=529s) And this is the most important thing. Everything that they disagree about, we should write it down.

[8:57](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=537s) Today-- So in this case, here's, uh, what we dis-disagreed about and sort of like we started writing it down. In this case, you can see we are not just writing down the decisions, but we're also writing down what was decided. So for instance, if there are things where we are saying, "This is an accepted risk, we won't fix it." And it's okay because agents will always go and try to fix everything. Sometimes you don't need to fix it because you don't need that complexity. But there are also certain things where we say, "Oh, we'll actually follow up in a separate fix."

[9:27](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=567s) All of this information today gets lost in your sessions. And what I'm proposing is to be able to read these things. Which brings us to capture. We should capture the why and the how. A very common answer is spec. We also tried that. This was our attempt number two. The problem with specs is it requires time. I'm not saying specs are wrong, but it requires a certain discipline. As I mentioned, one of the-- our failure with specs was

[9:57](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=597s) that we never went and corrected it once it was broken. So what we are suggesting is if your specs are broken, you have to fix it. If you don't, then you're using a waterfall model. This is something we, you know, moved away from over twenty years ago. So that's why it's important to have a discipline of specs. In our case, we were not able to maintain it.

[10:20](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=620s) So what can replace spec? We talk about intent. Intent is why are we making a particular change, and an acceptance criteria, which is how it should behave. Some of you might be familiar with behavioral-driven development and sort of like these are the concepts taken from there. It's nothing new. This was again, twenty years old concepts. The beauty is it works for a single line change, and it works for a thousand line feature. You have the intent for everything. You have the acceptance behavior for everything. And these

[10:50](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=650s) already live in your sessions. You don't need to go and write it yourself. Intent is what you start with. Maybe it's a Jira ticket. Maybe it's something you tell your agent to get started working on. Maybe it's a spec file you provide. And acceptance criteria is every time you-- your agent starts to make a decision, every time you're kind of describing the behavior, that's the acceptance criteria you should capture. Today, we throw these away, and we lose this information.

[11:18](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=678s) Okay, codify. I'm gonna go a little bit faster. I think I'm running a little on time. Uh, turn repeated comments into rules. So as we mentioned, there are like two different kinds of comments. One is about correctness, one is about behavior. So what we did was we ended up mining one year of our previous comments and then started doing reduce, which is essentially identifying the comments which are more useful, extracting, classifying them, how many of them can be turned into rules, and eventually distilling it, which is merging

[11:48](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=708s) similar rules to create these guidelines. Now, these become your invariants. Essentially, what came out of those is out of two hundred candidates, we got sixty-four rules automatically created. This was only one scan. Imagine if you start doing this on a regular basis. So these are some of the examples of the rules. You can see many of them are rules you can imagine can be linters, but some things can be a lot more complex. The beauty of all of this is it creates one way to define the rules in English,

[12:18](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=738s) and you can maintain them over time, even if your code changes. So what goes in an invariant? It's a rule which describes what it's supposed to check, a scope where it's like, when does this rule apply? Verified by, it's like, how do you actually prove that this is working? Provenance, which is just tracking where this came from, so if you have to correct, you kind of like go back to the source. And owner, and this is the most important one. If you don't have an owner for a rule, this rule will

[12:48](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=768s) become stale. So it's-- m-make sure you always define ownership for these things. And the beauty of this is invariants get cheaper over time. You define an invariant one time. Um, what an agent can do now is take this rule and try to convert into a, a, a, in a script, which is, can be detected and checked in deterministically. You run this in shadow mode, where you're kind of like validating it with a model and validating with a, a, a deterministic script, and

[13:18](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=798s) finally you promote it. So what you've done here is essentially used AI to build more deterministic systems to check these rules.

[13:27](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=807s) So here's an example of one of the rules that we converted. Uh, as you can see, this is an ast-grep, if you folks are familiar with, which kind of like automatically detects, uh, that every request call we make has a timeout.

[13:40](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=820s) So out of the sixty-four rules we had, we were able to convert nineteen of them to deterministic, and now it runs predictably. It's, uh, easy to verify. So every comment your team repeats is a guardrail you haven't written. Every comment your team repeats is a guardrail you haven't written.

[14:00](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=840s) Okay, how do we prove that this actually works?

[14:05](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=845s) So this is kind of like where some of our system comes in. We kind of like, uh, take the acceptance criteria, create a plan, spin up a server, and then drive the agent to capture the evidence. What ends up happening is we... based on the type of rule, based on the type of behavior, you can capture different evidence. All you're doing here is sort of like somewhat similar to how we used to do QA, but now you're giving a plan to the agent to run it themselves. And our goal now is to make sure that the evidence looks correct.

[14:36](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=876s) So in this particular example, you can see kind of, uh, for a specific rule, there is like s-screenshot captures, request captures, responses. This is sort of like how an agent can convert a rule into automatic steps. And depending on what kind of criteria there is, you can also define different types of behavioral verification. You can take screenshots, you can request response, you can check request response, network activity, ast-greps, as I mentioned, as well as, uh, test runs and traces.

[15:06](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=906s) Okay, debate. This is where we come in, we as in humans. You know, this is something which I, uh, want-- one thing if you take away from here is that humans are always important in this loop. Do not completely remove that if you work in teams, you will lose your knowledge. And this is where we talk about how humans can participate in this cycle. So where do decisions come from? When you build, your agent is talking to you, most cases.

[15:37](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=937s) If you're running [unclear] factories, this might not be true. Uh, but most of you, if you're working on interactive sessions, you're working with your agent, you're providing feedback, you're making corrections. These are places where you're making these micro decisions.

[15:52](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=952s) When agents argue, which I already mentioned, if you're running a coding agent and a review agent, this is sort of like where the arguments are happening. And then when a verification fails, which is like all these rules that you've written down, all these criterias that you wrote down, if it fails, your agent is making certain behavioral changes, whether it's updating the requirements or updating the code change. In both cases, there are decisions being made, and these are the things which are worth surfacing.

[16:19](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=979s) So here's an example, like one particular file where we have a bunch of these decisions, um, on a particular PR. As you can see, I already shared some of these examples. Some things are decided, some things are fixed, but some things may require human judgment as well. We'll kind of like flag that, so it becomes something you need review. So we captured all of these decisions, but what do we do with them?

[16:44](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1004s) We can skim what is settled.

[16:48](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1008s) Settle what the agent could not, where they kind of required a human judgment.

[16:54](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1014s) And you reopen any call you would make differently. So there is a decision that something may-- like an agent made or a human made, now you can actually argue with it. The main thing you're doing here is, as a reviewer, you're having a discussion with the author, and this is where the collaboration becomes important. This is where you're learning about how systems work. This is where you're actually arguing with the decisions, and not just with a bot, but also with humans who are actually authoring the code.

[17:22](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1042s) So decisions outlive a pull request. You can analyze weekly. Now you have all of these decisions, you can say, "Okay, for this particular feature, this particular code change, give me all the decisions that were made for this week." Maybe there were some things that you might see as concerning and go back and visit why these decisions were made. You give it to your agent. Now agent knows these past decisions. This is sort of like the tribal knowledge we talk about. Now your agents have access to these micro decisions, sort of like a context which continues building

[17:51](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1071s) automatically. And follow-ups become easier to track. All of these, uh, decisions that you make as follow-up that will do it in a separate pull request now can be easily surfaced and tracked. And finally, this is where you can continue making better and better rules, which now essentially become the standards of your code change.

[18:15](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1095s) Ownership. You know, models unfortunately still today cannot own the code or mistakes they make. So the responsibility has moved. As authors, we used to own the code. It's like, okay, we wrote it, we are gonna own anything that happens to it. Now we don't even know what's written. And then we talked about the reviewers. They're sort of like the gating factors. They're the code owners. They're the ones who effectively still will own the code if somebody else from outside the team submits a review. But think about

[18:44](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1124s) ownership from a team. Now we can actually own the rules that verify whether the code works. So instead of thinking about owning the code, own the guardrails, own the rules, own these frameworks. So as humans, now our responsibility is not the line-by-line review. We can't keep up. If you are cr-- uh, still reading the code, I'm sure it still is working, but, like, imagine the quality degradation that is

[19:14](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1154s) happening, more reviews you have to deal with every day.

[19:19](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1159s) You-- We have to now own the rules that check the code. Instead of owning the code, own what is verifying the code, and maintain your understanding of the system. If we lose this understanding of the system, we don't know what we are building, we don't know how things work. This is where it creates our context debt. Okay, so a quick review of a year later, um, and the numbers kind of like where we are.

[19:50](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1190s) So as I already mentioned, kind of like we have 4x-ed our changes. Our median time to merge has gone down drastically. It's three point four hours, where it used to be two point one days. And also interestingly, the number of threads in the PRs have decreased. Now we are kind of like not finding as many correction mistakes, as many issues in the PRs. What we are doing is having these discussions in the, uh, uh, in the decisions we make. So our surface area itself has changed. We're still discussing many of these things, but they're happening at a different

[20:20](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1220s) surface level. It's not on line-by-line code. And the number of reverts have dropped. So that means our quality has now improved over a year ago, even though we are doing lesser reviews.

[20:36](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1236s) So don't need to read all of this. I kind of like already shared. This is an example of a pull request. Um, used to be open five days. It's like two and a half hours. Um, I think the most important thing is now we also have all of these proofs. We capture all of these screenshots, we have these [unclear] citations, which means now we all have better auditability than we had before. We can actually go to our auditors and show, like, all of these things were verified, and we have enough, uh, evidence that this works. And one of the most important things is we have changed our surface

[21:06](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1266s) from being the diff to reviewing the evidence, to reviewing the decisions.

[21:13](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1273s) So where our time goes now, we spend a lot of time refining these rules, these invariants. We debate a lot on the decisions, and we figure... try to learn more about how do we improve our verification systems. Everything that we manually do, testing, QA, anything today, we always go back every week and try to figure out how do we automate that. And this is not something which you can do immediately. This is something you have to build over time. First ninety days are the hardest. First month, we're just doing

[21:43](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1303s) double work. We are kind of reviewing the code. We are reviewing the rules. We're making sure everything is working. Second is kind of like where you start seeing, okay, like, you know, the, the, the rules are working. We're kind of like making lesser and lesser changes. Uh, by the end of month three, you will start seeing sort of like the intent and evidence, uh, is actually more valuable and more useful to review. So please start tomorrow. Mine your last one thousand review comments. Take the top twenty out of those

[22:13](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1333s) and write them as checks. You don't need to do all of this manually. You can just ask your agent to do all of it. I'm sure it will come up with rules. The main thing is just throw that in your CI. Let these rules run for every change. So please stop reading the diff. Read these inte- instead. The intent is why we... why the change exists. Acceptance criteria is how you know it actually... how it's supposed to behave. Invariants are the guardrails of the how. So difference between an acceptance criteria and invariants are invariants are code

[22:43](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1363s) quality rules. Acceptance criteria is the behavior change. And decisions is one of the most important things, which is your opinions, the trade-offs, all the things that we are doing. And evidence is the proof that we make. Here's a quick plug of Aviator Verify experience, where we capture the intent, the evidence, and the decisions. Um, you can always go check it out. And we are all on this together. Uh, we can outsource your thinking. You can't outsource your understanding. Thank you.
