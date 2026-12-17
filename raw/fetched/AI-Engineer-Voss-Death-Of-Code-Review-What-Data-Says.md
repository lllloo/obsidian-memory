---
title: The Death of the Code Review: What the Data Actually Says — Laurie Voss
description: AI Engineer 官方閱讀版，Arize AI 講者以數據檢視 AI 寫碼下 code review 瓶頸與演變，附逐字稿
created: 2026-12-17
updated: 2026-12-17
source: https://ai.engineer/talks/_mi3alkqy4s-death-code-review-what-data-actually-says
published: 2026-09-30
tags:
  - coding-agent
  - testing
  - evaluation
---

> 本檔以 defuddle 取自 AI Engineer 官方閱讀頁，正文後附官方機器逐字稿（閱讀頁上的逐字稿為動態載入，故改由閱讀頁提供的 Transcript API `https://ai.engineer/api/data/transcript?slug=youtube-459d7ff58475ac5b98d1&format=json` 取得 JSON，按約 22 秒或每 12 段合併成段落並加上 YouTube 時間連結，文字未改寫；機器逐字稿可能含專有名詞辨識誤差）。對應 YouTube 影片 ID `_mi3alkqy4s`（`https://www.youtube.com/watch?v=_mi3alkqy4s`，長約 24:40，2026-09-30 上傳）。`published` 取該影片在 YouTube 的上架日（美西時間）。閱讀頁為主辦方改寫版，細節以逐字稿原文與一手回查為準。

![](https://i.ytimg.com/vi/_mi3alkqy4s/hqdefault.jpg)

## Slide chapters

42 slide and demo groups · Timestamps are approximate.

![Title slide reading “The Death of the Code Review.”](https://assets.ai.engineer/sites/aiecode2025/sha256/fdcc51c339a26db6ea2134b365afd3e0d74567e7db66bd8b0ad02c412d5af5f7.webp)

The Death of the Code Review 0:17 Laurie Voss introduces a talk on code review. She leads developer relations at Arize AI and thinks about how to test AI.

![Slide asks, “What are we talking about today?”](https://assets.ai.engineer/sites/aiecode2025/sha256/6eb9ad7321cba4da6ef5c5fb2884090fc55590cd502dea189debff5b3a765789.webp)

What are we talking about today? 0:40 Laurie Voss introduces the review bottleneck: AI agents speed up code production, while human review has stayed at the same speed. She considers skipping review or automating it.

![Slide lists 741% more lines of code written and 30% more software shipped.](https://assets.ai.engineer/sites/aiecode2025/sha256/b27e232a4477ea1bdf9954355f4953751aa754579a932dca8290fb5e190f5c40.webp)

The bottleneck by the numbers 1:33 Voss cites a study of over 100,000 GitHub developers: those using autonomous agents wrote 741% more code, while software shipped rose 30%. The authors identified review as the bottleneck.

![Slide says coding 8x faster to ship 1.3x faster is a gigantic waste of effort.](https://assets.ai.engineer/sites/aiecode2025/sha256/fa54c9f008edd0f81db6f06d6692537faea6bdf8627b1c61a9620f39aebf231e.webp)

Coding faster versus shipping faster 1:56 In a study, developers who enabled autonomous agents wrote nearly 8x more code but shipped 30% more software. Voss identifies human code review as the bottleneck.

![Slide says the cost of producing plausible code has collapsed, but the cost of knowing whether to trust it has not.](https://assets.ai.engineer/sites/aiecode2025/sha256/c3d80b64a2b0a1b79e5323474717c5f57ed0ece815cd27ba345ded8e0467bb57.webp)

The cost of trusting code 2:17 Code is cheaper to produce, but knowing whether to trust it remains expensive. Voss points to human review as a constraint, especially for sensitive code with a blast radius.

![Slide states, “Generation is no longer the bottleneck.”](https://assets.ai.engineer/sites/aiecode2025/sha256/99ea67844f2c639969993a45e4af98c2ed985da4497bc49747381889c6d52c0a.webp)

Generation is no longer the bottleneck 2:41 Voss cites Stripe and Anthropic’s reported migration of a 50-million-line Ruby codebase in one day, work estimated at over two months for a team, to illustrate the speed of code generation.

![Slide stating, “You can't just review harder.”](https://assets.ai.engineer/sites/aiecode2025/sha256/d593e455aeba9479c5ee819141ddca7d8cc67828b4e6d0f91f2ffae450ad9c80.webp)

You can't just review harder 3:19 Voss says full-time code review risks burnout. She cites a Cisco study: reviewers found defects less effectively above 400 lines in one sitting, and effectiveness fell sharply above 450 lines per hour.

![Slide stating that reviewing a 10k-line pull request takes three to four days.](https://assets.ai.engineer/sites/aiecode2025/sha256/2b556af0285b6d9a5c1c8d365eec72eb5e4968ad80faae73dfeea328afd1a81b.webp)

Reviewing a 10k-line pull request 4:10 At the study’s review pace, Voss estimates that one 10,000-line agent pull request would take three to four working days for a human to review.

![Slide stating, “Some people just stopped reading the code.”](https://assets.ai.engineer/sites/aiecode2025/sha256/1f133c239f5cdccb0f2c00b2be6da9eeb19ec5eb355d2dce910965e19f470130.webp)

Some people stopped reading the code 4:47 Voss says some people have stopped reading code entirely. He cites Peter Steinberger’s argument for designing loops that prompt coding agents and Andrej Karpathy’s case for taking humans out of the loop.

![Slide attributing to OpenAI the statement that humans may review pull requests but aren't required to.](https://assets.ai.engineer/sites/aiecode2025/sha256/73d2becf9b21ecacd65319c8f3c8c34c4b6288f010cd27c010cf2ceb0b96049d.webp)

Human pull request review 5:10 In OpenAI's internal product experiment, agents handled almost all review and human review was optional. Voss notes that OpenAI did not disclose what the product did or release it as open source.

![Slide stating, “Automate the reviews entirely.”](https://assets.ai.engineer/sites/aiecode2025/sha256/b73201b23101fe6d9f0a57104eddda75de298f76a2a01368bc9134ac641dc167.webp)

Automate the reviews entirely 5:55 Voss describes agent-to-agent review as a possible substitute for human inspection. Its reliability depends on what the review loop can see.

![Slide stating, “Passes tests is not the same as mergeable.”](https://assets.ai.engineer/sites/aiecode2025/sha256/a1dc73f26255de5e2cd0f3eb6c1e78d47bfd703ebd0fd146b91384b42ad82f10.webp)

Passing tests is not the same as mergeable 6:38 METR asked four open-source maintainers to review PRs that had passed SWE-bench’s grader. They judged about half mergeable; failures involved code quality and breaks outside the test suite.

![Slide states: Tests don't capture everything.](https://assets.ai.engineer/sites/aiecode2025/sha256/d88e2a5a6b7eb844c648389c81448603925d591e649eb70e2c1673aa9cdd428f.webp)

Tests don't capture everything 7:25 METR’s maintainers judged about half of the reviewed SWE-bench-passing PRs mergeable. Failures included code quality and breakage outside the test suite; agents had no chance to iterate on feedback.

![Slide proposes a benchmark for asking, “would you merge this?”](https://assets.ai.engineer/sites/aiecode2025/sha256/65fabd54f35c683f382f2d7a31c5a1e65afc9657d86700a13591ced78a97078b.webp)

A benchmark for “would you merge this?” 8:02 Cognition’s FrontierCode asks whether maintainers would merge a change. More than 20 maintainers contributed 150 tasks, graded on correctness, regression safety, scope, test quality and maintainability.

![Slide reports Fable 5 at 80.3% on SWE-Bench Pro and 29.3% on FrontierCode.](https://assets.ai.engineer/sites/aiecode2025/sha256/0244649fd1802517f5c79aede9a2bf2fb65c57366d2cf93bc162658eb286c3fb.webp)

Mergeable is a much harder test 8:31 Fable 5 scores 80.3% on SWE-Bench Pro and 29.3% on FrontierCode’s hardest slice. FrontierCode’s review rubric checks maintainability, test quality, regression safety and scope alongside correctness.

![Slide states: If you figure out mergeability, the models will train on it.](https://assets.ai.engineer/sites/aiecode2025/sha256/03c3701c9f97a3129a7a2664594cf43846fb0c7572d1087dcfcb11906f4de57e.webp)

Models will train on mergeability 9:09 Voss argues that a benchmark for genuine mergeability would do more than measure coding models: it could also become a training signal for them.

![Slide states that anything cheap to verify gets beaten and gets trained on.](https://assets.ai.engineer/sites/aiecode2025/sha256/e90dd96326a2495d2d01c081ddbfec52518cf0f923443adc91dccc5811bb2d3d.webp)

Anything cheap to verify gets beaten 9:34 Voss argues that compilers and test suites provide cheap verification that model trainers can train against. A mergeability benchmark could likewise become a training signal.

![Slide states: Whoever writes the definition of good writes next year's models.](https://assets.ai.engineer/sites/aiecode2025/sha256/819027b54b58ca8631915bf1b84e8231762031d5c2bf4ea63d7b1515877b64fc.webp)

Whoever writes the definition of good 10:07 Voss argues that reliable tests for maintainability, scope discipline, and regression safety could become training signals, shaping future model behavior.

![Slide asks who is actually doing automatic reviews at scale.](https://assets.ai.engineer/sites/aiecode2025/sha256/757c4e632941f3cbaeffa13b99bb14ed4fda72b1250b0bd7bfd8a97418124d56.webp)

Automatic reviews at scale 10:49 Laurie Voss says GitHub Copilot’s reviewer has completed 60 million reviews and accounts for more than one in five code reviews on GitHub. Cursor also reviews code at scale.

![Slide states that the primary task is managing false positives.](https://assets.ai.engineer/sites/aiecode2025/sha256/e0b66dc0e6a3882547a32783ad357a78443175827c25470be579cb2498f04ed0.webp)

Managing false positives 11:32 Cursor’s first reviewer ran eight passes and shuffled reviewer order to filter false positives. An automated reviewer that flags good code as bad risks being ignored.

![Slide reads: Multi-pass gets results.](https://assets.ai.engineer/sites/aiecode2025/sha256/b4e46b20d968c7b978998bdd67eced0bd82ec3a849b28ecb83b31c127ca80512.webp)

Multi-pass gets results 12:13 A Peking University team tested multiple review passes and kept findings they agreed on, raising review quality by up to 44%. The approach helps filter false positives that can make reviewers easy to ignore.

![Slide says they had to tell it to trust the code less.](https://assets.ai.engineer/sites/aiecode2025/sha256/5e193c370dda31e626c40e1748476d52c31439da1fe852604c4744002fa2318a.webp)

Trust the code less 12:35 Cursor rebuilt its reviewer to reason over diffs and use tools. The team also had to prompt the model to be suspicious of code instead of approving it by default.

![Slide says reviewers do not just review; they patch.](https://assets.ai.engineer/sites/aiecode2025/sha256/2eed3a24e1728e563c7f1e0d049aa99f47216b25e501cdedbc2757357cf6ece4.webp)

Reviewers also patch 13:13 Cursor’s reviewer can spawn a fix agent from its findings, write a patch, and return a diff for a human to approve.

![Slide asks whether the human accepted it, describing that as everyone's metric.](https://assets.ai.engineer/sites/aiecode2025/sha256/e24c8bfdb59c72da796fd10f385089c4ed1c0630d41cffcb4df9a99df57de47b.webp)

Human acceptance as a metric 13:45 Review vendors measure success by human acceptance. Cursor calls this resolution rate, which Voss says rose from 52% to over 70%.

![Slide asks whether any human review can be avoided.](https://assets.ai.engineer/sites/aiecode2025/sha256/cd7f333aef4053ed64f06b706b3944033de7ac4bf34a9aed09a6587aab305960.webp)

Can you get away without any human review? 14:49 Voss points to a C compiler experiment where 16 agents worked without humans approving code as written. A human still built the systems that reviewed and checked it.

![Slide states that there was still a human on the loop.](https://assets.ai.engineer/sites/aiecode2025/sha256/56900d56967400241017a224fd68e871c286b2f567ae1c91b89aa6808a1520b8.webp)

There was still a human on the loop 15:20 In Carlini’s C compiler experiment, agents wrote code without human approval, but a human wrote the test harness and feedback systems that checked their work.

![Slide says a million lines of Rust were produced and nobody read the diff.](https://assets.ai.engineer/sites/aiecode2025/sha256/4053fe685dca6b63b9a577bb9bbeb330497eda63d10ebe4b96f404479cf7a12c.webp)

A million lines of Rust 15:56 Agents ported Bun’s runtime from Zig to Rust in six days, producing about a million lines of code. Nobody read the diff. Bun used its existing test suite to judge the port, and 99.8% of the tests passed.

![Slide compares 13,044 unsafe blocks in the port with 73 in a comparable hand-written project.](https://assets.ai.engineer/sites/aiecode2025/sha256/530ff90516858333fdfb40da385505835f4135c854e1e4320e4ede5befe28bd0.webp)

Thirteen thousand assertions nobody checked 16:39 Bun’s Rust port contained 13,044 unsafe blocks, compared with 73 in a similar hand-written project. Each block asks the author to vouch for memory safety. Tests of the public interface weren’t designed to check those assumptions.

![Slide introduces the costs of skipping review.](https://assets.ai.engineer/sites/aiecode2025/sha256/41378c605bd4b7293ad39a18e53235af8a813191ed37b6e8986ae1c276a487d3.webp)

What skipping review actually costs 17:26 Voss turns to the work OpenAI did to automate review. Codex checks its own changes, then calls in other agents to review those reviews. OpenAI also made it possible for Codex to run each revision, inspect the UI and read the logs.

![Slide says OpenAI spent every Friday on slop reduction.](https://assets.ai.engineer/sites/aiecode2025/sha256/b8c1ddb5bbb9f97d10d29386e4563a4518e652113d39a8dab1df1efef90b4743.webp)

OpenAI spent every Friday on slop reduction 18:09 For a while, engineers on OpenAI’s Codex project spent every Friday cleaning up AI-generated code by hand. When they couldn’t keep up, they trained agents to find and remove the same kinds of problems.

![Slide reads: No, we can't get away without humans.](https://assets.ai.engineer/sites/aiecode2025/sha256/bf3255ca09cb976d1b67583c8e5f3b467a69ccf82b9f7175c33e1a8d0a225046.webp)

We can't get away without humans 18:39 Voss argues that people still have to build the system that reviews code. He introduces Dexter Horthy, who spent six months urging developers to ship agent-written code without reading it, then publicly withdrew that advice.

![Slide quotes “Please, please read the code” above a conference image stating that six months without reading code did not end well.](https://assets.ai.engineer/sites/aiecode2025/sha256/3510f71d9353582992877f0753fb8a9f27e55fe3119a122b2243d8965ac0fa1a.webp)

Please, please read the code 18:58 In the conference photo, Dexter Horthy tells developers to read the code. His team tried skipping that step for about six months and ended up replacing large parts of the system. Voss presents this as one team’s experience.

![Slide reads: Tests verify what someone encoded.](https://assets.ai.engineer/sites/aiecode2025/sha256/5ea34997c7685820e9ebc18ef3978b68650a3ac3a0d41c38d2df65718a89e0cd.webp)

Tests verify what someone encoded 19:25 A change can pass every test and still break a dependency nobody thought to check. Voss gives the example of a module that three external users and a forgotten cron job still rely on.

![Slide reads: The human moves up a level.](https://assets.ai.engineer/sites/aiecode2025/sha256/b16a5c6587f1fa1265b0cd305600ad06d30ed1253fdf0a92d3f270d2ae7e5deb.webp)

The human moves up a level 19:51 People increasingly define what good code looks like and tune the systems that review it. Voss says direct human checks persist when correctness is expensive to verify, a mistake could have wide consequences or someone must sign off.

![Slide says someone must review the reviewer and quotes an Anthropic warning that the action is not hardened against prompt injection and should review only trusted pull requests.](https://assets.ai.engineer/sites/aiecode2025/sha256/381146f29105a83b5c78b6ef713b53016b0e8aaf9bcf8eab7964fa3941dd5118.webp)

Review the reviewer 20:33 Humans still need to check the systems that review their code. Anthropic warns that its automated security reviewer is vulnerable to prompt injection and should only review trusted pull requests.

![Slide states that automated reviewers can be misled 88% of the time.](https://assets.ai.engineer/sites/aiecode2025/sha256/3d822ed7b2f96694af1f1394896b8afd52a9227f47c9435eef4db50f52d65063.webp)

Automated reviewers can be misled 21:05 In a study Voss cites, vulnerable code paired with an innocent-looking commit message fooled an autonomous review agent in 88% of attempts. The same attempts passed human review 35% of the time.

![Slide stating that the last reviewer is production.](https://assets.ai.engineer/sites/aiecode2025/sha256/6c594d7f736a919196f54ea8496d653c70824b011fb4dd02b8f22107c17a14f2.webp)

The last reviewer is production 21:46 When machines handle every pre-merge review, production gives teams one last check. Voss recommends tracing what the system actually did, step by step, under real-world conditions.

![Slide calling evals the last line of defense, with a humorous subtitle.](https://assets.ai.engineer/sites/aiecode2025/sha256/59594555af61aa583e6440415a8016df6e41dcf0689e86059991d214dd0b0d16.webp)

Evals are your last line of defense 22:18 For teams shipping automatically reviewed code, Voss sees production evals as indispensable. They check how the deployed system behaves in actual use, even after it has passed pre-merge review.

![Slide stating that teams can go faster at a higher level of abstraction.](https://assets.ai.engineer/sites/aiecode2025/sha256/73abf9a09ab2109ba9c2192754c231adb71a4c3b17bd425917c837d5d4e1bde8.webp)

A higher level of abstraction 22:38 Voss argues that teams can move faster when humans shift from reading code line by line to directing the review system. Someone still has to check its benchmarks, classifiers, rubrics, test suites and evals.

![Slide stating that winning teams will be able to trust what they shipped.](https://assets.ai.engineer/sites/aiecode2025/sha256/b853c43c0f0ddd141bf3e7b7caa599d1d65287b8eb80fd7b943732d93b83ad94.webp)

Trust what they shipped 23:05 Voss predicts that the teams with an edge will be able to show why they trust what they shipped. That means having evidence that the benchmarks, rules and tests behind their automated reviews deserve that trust too.

![Section slide titled What to do now.](https://assets.ai.engineer/sites/aiecode2025/sha256/3d95007e301aceb15f501d11d51e57ab51fcf6880a8579aa274aa1c58c510169.webp)

What to do now 23:24 Voss closes with a practical recommendation. Stop reviewing individual pull requests and put that time into building a reliable review system. Give agents explicit quality criteria, company context and domain knowledge to work with.

![Closing slide with a QR code, social media contact, and watch party invitation.](https://assets.ai.engineer/sites/aiecode2025/sha256/c783b0bae9da4462ee21d401b385c7544d6f4e15d81a9f017cf25821af8cf5e9.webp)

Thanks 24:06 Voss signs off with a Bluesky handle, a QR code and an invitation to a World Cup watch party at 5pm that day.

Read the talk

## The Death of the Code Review: What the Data Actually Says

![Selected presentation frame from The Death of the Code Review: What the Data Actually Says — Laurie Voss, Arize AI at 126 seconds](https://ai.engineer/api/talk-essay-media/9b30855dcb3415be66a2bcf2a87c5d3bc10cb2fb87474aaba4aa878ac9c63b6e)

A slide reads, “Coding 8x faster to ship 1.3x faster is a gigantic waste of effort.”

Laurie Voss examines the gap between generating code and shipping software, the mechanisms behind automated review, and the human judgment needed to build systems worth trusting.

From a talk by [Laurie Voss](https://ai.engineer/speakers/laurie-voss)

At a glance

### Ideas worth remembering

- Faster generation shifts the constraint toward deciding which changes deserve to ship; human inspection has attention and burnout limits.
- Mergeability includes regression safety, scope, test quality and maintainability. Passing existing tests establishes only part of that decision.
- Cursor had to teach its reviewer to suspect plausible-looking code and filter out false alarms. A reviewer that reports every suspicion gets ignored.
- Humans can set acceptance criteria for coding agents without approving each change. In Anthropic’s C compiler project, a human wrote the tests and feedback system that evaluated the agents’ code.
- A passing test suite may say nothing about the obscure cron job that depends on a module an agent wants to delete. Reviewers need that dependency information before approving the change.

01 [0:12 ↗](https://www.youtube.com/watch?v=_mi3alkqy4s&t=12s)

### Why code volume grows faster than releases

Code can arrive much faster than a team can decide whether to trust it. Laurie Voss, Head of Developer Relations at Arize AI and co-founder of npm Inc., opens with a study tracking more than 100,000 GitHub developers and matching their activity against telemetry showing when they began using AI. For interactive coding agents alone, the [researchers found](https://cepr.org/voxeu/columns/writing-code-versus-shipping-code-productivity-effects-across-generations-ai-coding) that lines of code increased more than sevenfold while releases rose 20%. The roughly 30% increase in releases covered all three generations of tools together. Voss focuses on code review as one reason the gains shrink between writing and shipping.

Generating a change and accepting responsibility for it consume different resources. Agents increase the amount of code entering the pipeline; they do not automatically increase the capacity of the people checking it. Establishing trust remains expensive, particularly when a change touches sensitive code or can damage systems beyond the immediate task.

The migration examples make that imbalance concrete. Voss cites Stripe and Anthropic launch materials reporting a 50-million-line Ruby migration in one day, against an estimate of more than two months of team work. Bun reported moving more than a million lines from Zig to Rust in six days. Generating changes at that scale creates an urgent question: what would justify accepting them?

[0:12](https://www.youtube.com/watch?v=_mi3alkqy4s&t=12s) [0:42](https://www.youtube.com/watch?v=_mi3alkqy4s&t=42s)

02 [3:12 ↗](https://www.youtube.com/watch?v=_mi3alkqy4s&t=192s)

### A 10,000-line PR meets a human attention limit

The obvious response is to assign developers more review work, perhaps making it their entire job. But sustained inspection has limits. Voss cites a Cisco study conducted over ten months, covering 2,500 reviews and 3.2 million lines of code. Reviewers became less effective at finding defects beyond roughly 400 lines in one sitting, with effectiveness dropping sharply above 450 lines per hour. These figures describe that study’s conditions rather than a universal limit for every codebase.

Follow one 10,000-line agent PR through that constraint. At 450 lines per hour, reading it requires more than 22 hours; Voss estimates three or four working days for a real review. That is one change from one agent. Running several agents increases incoming work without increasing a reviewer’s attention, while turning developers into full-time reviewers adds the burnout problem. “Review harder” does not close the throughput gap.

![Selected presentation frame from The Death of the Code Review: What the Data Actually Says — Laurie Voss, Arize AI at 253 seconds](https://ai.engineer/api/talk-essay-media/1ca483cc239b9d498295e51559971a23bb639a121928a84df1952b9e6deb7019)

A slide says it takes three to four days to review a 10k-line pull request.

An alternative changes the unit of human work. Peter Steinberger’s proposal is to design the loops that prompt coding agents, rather than continually prompting them yourself. Voss connects this with Andrej Karpathy’s argument for removing humans from the execution loop. The engineering question becomes whether the loop can inspect enough of the system to make a trustworthy decision.

[3:12](https://www.youtube.com/watch?v=_mi3alkqy4s&t=192s) [3:42](https://www.youtube.com/watch?v=_mi3alkqy4s&t=222s)

03 [5:13 ↗](https://www.youtube.com/watch?v=_mi3alkqy4s&t=313s)

### Passing the grader does not settle “Would you merge this?”

OpenAI’s internal-product experiment takes loop design seriously. Starting from an empty repository, agents produced about a million lines of code and approximately 1,500 merged PRs over five months, with three engineers. Even the agent-review scaffolding was agent-written. Human PR review was optional, and most review work happened between agents. The product’s purpose and source were not disclosed in the account Voss describes, limiting what other teams can conclude about where the approach transfers.

The bet is that loop design can substitute for direct inspection. Its effectiveness depends on visibility: a check can judge only what it can observe. Tests supply an inexpensive proxy for quality, but passing the tests establishes less than a maintainer’s decision to merge.

![Selected presentation frame from The Death of the Code Review: What the Data Actually Says — Laurie Voss, Arize AI at 422 seconds](https://ai.engineer/api/talk-essay-media/0a715ed9b74561afbc22e5e319bf7d626aa09ee9403d6ed25ad54ab779940291)

A slide reads, “Passes tests is not the same as mergeable.”

METR tested that gap by hiring four active maintainers from projects represented in SWE-bench to inspect PRs that had already passed its grader. Maintainers considered only about half mergeable. Rejections included code-quality problems and changes that broke behavior outside the test suite. The agents could not revise their work after feedback, so this measures first-pass mergeability rather than the eventual outcome of an iterative contribution. For the question of removing humans entirely, however, requiring maintainer feedback would restore the checkpoint being tested.

Cognition’s FrontierCode is introduced around the maintainer’s actual question: “Would you merge this?” Voss describes more than 20 maintainers creating 150 tasks from their repositories, each representing more than 40 hours of expert work. The evaluation broadens the decision beyond the requested behavior:

- **Behavioral correctness:** Does the change do what the task requires?
- **Regression safety:** Does it preserve other behavior?
- **Scope discipline:** Does it stay within the intended task?
- **Test quality:** Are its checks useful?
- **Maintainability:** Is the resulting code suitable for the repository’s future?

[Anthropic reports](https://www-cdn.anthropic.com/d00db56fa754a1b115b6dd7cb2e3c342ee809620/Claude%20Fable%205%20%26%20Claude%20Mythos%205%20System%20Card.pdf) that Claude Fable 5 scored 80% on SWE-bench Pro and 29.3% on FrontierCode Diamond. On Diamond, GPT-5.5 scored 5.7% at the same reasoning effort. The two benchmarks test different tasks, so the gap between scores cannot isolate the effect of a single review skill.

[5:13](https://www.youtube.com/watch?v=_mi3alkqy4s&t=313s) [5:43](https://www.youtube.com/watch?v=_mi3alkqy4s&t=343s)

04 [9:12 ↗](https://www.youtube.com/watch?v=_mi3alkqy4s&t=552s)

### A review standard can become a training signal

A mergeability benchmark would do more than rank models. Voss draws on Sarah Guo’s explanation of why coding models improved quickly: compilers and test suites provide cheap verification. A training process can repeatedly generate candidates, check them and use the results to improve subsequent behavior. Making maintainability, scope discipline or regression safety similarly checkable would give model trainers additional targets.

![Selected presentation frame from The Death of the Code Review: What the Data Actually Says — Laurie Voss, Arize AI at 591 seconds](https://ai.engineer/api/talk-essay-media/50d1a4e38919482557b5cc03bc02750e4fa4287507c125f9bf84eecc6ca39e9b)

A slide reads, “Anything cheap to verify gets beaten, gets trained on.”

That makes writing the rubric consequential. Behavior rewarded by today’s evaluator can become behavior produced by tomorrow’s model. Voss points to **CriticGPT**, trained by OpenAI in 2024 to find bugs in model-written code, as prior work: humans assisted by the model outperformed either humans or the model alone. Better review assistance can improve the feedback used to train coding systems.

Completeness remains the hard part. A machine-checkable rubric can capture useful parts of human review without capturing every reason a maintainer would reject a change. Voss treats a comprehensive mergeability standard as future work, then turns to the narrower review systems already operating in production.

[9:12](https://www.youtube.com/watch?v=_mi3alkqy4s&t=552s) [9:42](https://www.youtube.com/watch?v=_mi3alkqy4s&t=582s)

05 [11:11 ↗](https://www.youtube.com/watch?v=_mi3alkqy4s&t=671s)

### Automated reviewers must earn attention before they can repair code

Automated review is already a substantial production workload. Voss reports 60 million reviews by GitHub Copilot’s reviewer, accounting for more than one in five reviews on GitHub. That establishes widespread use; useful individual findings still require careful engineering.

Cursor’s architecture exposes several mechanisms for improving those findings:

- **Repeated inspection:** Its first reviewer ran eight passes over each diff and shuffled reviewer order because order affected the results.
- **Agreement filtering:** Multiple passes can discard false positives. Voss cites a Peking University study reporting up to a 44% improvement in review quality from keeping findings on which passes agreed.
- **Directed investigation:** The rebuilt reviewer reasons over the diff, calls tools and chooses where to dig.
- **Default suspicion:** The model needed instructions to assume something might be wrong, rather than accept plausible-looking code at first glance.

False positives matter because every reported issue spends a developer’s attention. Repeatedly flagging correct code teaches people to ignore the tool. Default suspicion addresses a separate failure: declining to investigate because the change looks reasonable. A useful reviewer must search actively while keeping its eventual reports selective.

Review is also joining repair. Cursor’s reviewer can spawn a fix agent from a finding, write a patch and return a diff for human approval. Running the code to demonstrate that the reported bug is real is described as a next step Cursor wants to take. Repair reduces the work between finding and resolution, but approving the patch remains a human decision.

Where does the human remain when review produces a repair? The flow below follows a diff through investigation, a finding and a proposed patch. The checkpoint has moved: the developer receives a repair to approve, while the reviewer and fix agent perform the intervening work.

Other vendors address different parts of the problem:

- **CodeRabbit:** Voss reports more than 13 million requests reviewed, illustrating the scale of dedicated review services.
- **Greptile:** A repository-wide graph helps the reviewer follow a change into distant code.
- **Graphite:** Accepted and rejected suggestions form an evaluation set for improving the reviewer.

Human acceptance supplies the common feedback signal. Cursor calls its measure the resolution rate and reports raising it from 52% to over 70%. These companies tune their harnesses against developers’ judgments at scale. Acceptance tells them whether people take a suggestion; it does not independently prove the resulting software correct. Humans still review the reviews.

### A review finding becomes a proposed repair

<svg width="230" height="589" aria-hidden="true"><defs><marker id="_R_3f8dd9lb6_" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M 0 0 L 8 4 L 0 8 z" fill="currentColor"></path></marker></defs><g><path d="M 115 100 L 115 131 L 115 162" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_3f8dd9lb6_)"></path><text x="115" y="135" text-anchor="middle"><tspan x="115" dy="0">Inspect</tspan></text></g> <g><path d="M 115 273 L 115 304 L 115 335" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_3f8dd9lb6_)"></path><text x="115" y="308" text-anchor="middle"><tspan x="115" dy="0">Spawn from a finding</tspan></text></g> <g><path d="M 115 427 L 115 458 L 115 489" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_3f8dd9lb6_)"></path><text x="115" y="462" text-anchor="middle"><tspan x="115" dy="0">Return a patch</tspan></text></g></svg>

**Code diff** The proposed change enters review.

**Investigate and report** Reason over the diff, call tools and decide where to dig.

**Fix agent** Write a patch from the review finding.

**Human approval** Inspect and approve the returned repair diff.

Investigation and patch generation happen before the human checkpoint; the developer still approves the returned diff.

Read the diagram as text
- **Code diff.** The proposed change enters review.
- **Investigate and report.** Reason over the diff, call tools and decide where to dig.
- **Fix agent.** Write a patch from the review finding.
- **Human approval.** Inspect and approve the returned repair diff.
- Code diff → Investigate and report: Inspect.
- Investigate and report → Fix agent: Spawn from a finding.
- Fix agent → Human approval: Return a patch.

[11:11](https://www.youtube.com/watch?v=_mi3alkqy4s&t=671s) [11:41](https://www.youtube.com/watch?v=_mi3alkqy4s&t=701s)

06 [14:42 ↗](https://www.youtube.com/watch?v=_mi3alkqy4s&t=882s)

### Bun’s port exposes what a passing test suite leaves unresolved

Nicholas Carlini’s C compiler experiment separates being “in the loop” from being “on the loop.” Sixteen agents built a compiler in Rust over about 2,000 sessions, and it could compile the Linux kernel. Humans did not approve each code change, but a human built the test harness and feedback systems that judged the work. Removing per-change approval still left human judgment embedded in the machinery.

Bun’s migration develops the earlier throughput example into a review problem. Agents ported about a million lines from Zig to Rust in six days. The existing test suite served as the gate, and 99.8% of it passed. When the agents deleted the old Zig code in one giant PR, another robot flagged the deletion as “AI slop.” The mismatch is funny, but also useful: judging whether a diff looks plausible is different from checking whether a migration has completed.

Closer inspection changed what the passing tests meant. Voss reports 13,044 `unsafe` blocks in the Rust port, compared with roughly 74 in a comparable human-written codebase. In her explanation, these blocks place responsibility for memory-safety assumptions on the author. Their count does not prove that many defects exist; it identifies safety obligations that successful public-interface tests do not establish.

![Selected presentation frame from The Death of the Code Review: What the Data Actually Says — Laurie Voss, Arize AI at 1014 seconds](https://ai.engineer/api/talk-essay-media/97f5667a7de8ae247ba42308476620332ee1a0c11a2700d7809ecfc86a05e862)

A slide reads, “Thirteen thousand assertions nobody checked,” with smaller figures beneath.

The sequence matters. Agents changed the implementation language. Existing tests checked much of the observable behavior, and those tests largely passed. Inspection then revealed thousands of internal safety assertions outside what the suite was designed to assess. Behavioral compatibility and unresolved safety obligations can coexist. The gate did real work, but it could not answer every question raised by the new implementation.

[14:42](https://www.youtube.com/watch?v=_mi3alkqy4s&t=882s) [15:12](https://www.youtube.com/watch?v=_mi3alkqy4s&t=912s)

07 [17:28 ↗](https://www.youtube.com/watch?v=_mi3alkqy4s&t=1048s)

### OpenAI moved review into execution, logs and recurring cleanup

Returning to OpenAI’s experiment reveals the infrastructure behind optional human review. Codex reviews its changes, calls additional agents to review those reviews and continues until every agent reviewer is satisfied. The system can boot at every change, letting an agent run it, inspect the UI and check whether a bug was fixed. Access to the logging stack adds information that a diff alone cannot supply.

What can this review loop see? The diagram separates the proposed change from the running application and its logs, then shows additional agents inspecting the review. Agreement supplies the stopping condition. Execution and logging broaden the evidence available before the reviewers reach it.

Accumulated low-quality code required another mechanism. For a period, humans spent every Friday cleaning up “AI slop.” That recurring manual work did not scale, so agents were trained to identify and remove it. The response was to improve the inspection and cleanup system rather than ask the same people to try harder.

Experience can still force a reversal. Voss recounts Dexter Horthy spending six months advocating shipping without reading the code, then publicly retracting that advice after large parts of the system had to be ripped out and replaced. His plea, “Please, please read the code,” gives an operational counterexample to assuming that successful generation makes inspection unnecessary.

Some reasons to preserve code live outside its tests. Voss uses a module with three external users and an obscure cron job depending on that module as examples. A change can satisfy the visible task while deleting something another system still needs. Human checkpoints therefore tend to survive where correctness is expensive to establish, consequences are large or someone must accept responsibility for the result.

### Execution evidence feeds a loop of reviews

<svg width="612.5" height="644" aria-hidden="true"><defs><marker id="_R_1nmdt9lb6_" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M 0 0 L 8 4 L 0 8 z" fill="currentColor"></path></marker></defs><g><path d="M 392.625 92.52293031566408 L 497.5 131 L 497.5 162" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nmdt9lb6_)"></path><text x="497.5" y="135" text-anchor="middle"><tspan x="497.5" dy="0">Boot at each change</tspan></text></g> <g><path d="M 182.625 92.52293031566408 L 77.75 131 L 77.75 217.5 L 77.75 304 L 162.5 338.39130434782606" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nmdt9lb6_)"></path><text x="77.75" y="221.5" text-anchor="middle"><tspan x="77.75" dy="0">Inspect own changes</tspan></text></g> <g><path d="M 497.5 273 L 497.5 304 L 372.5 345.8478260869565" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nmdt9lb6_)"></path><text x="497.5" y="308" text-anchor="middle"><tspan x="497.5" dy="0">UI and bug behavior</tspan></text></g> <g><path d="M 267.5 263.5 L 267.5 304 L 267.5 335" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nmdt9lb6_)"></path><text x="267.5" y="308" text-anchor="middle"><tspan x="267.5" dy="0">Runtime evidence</tspan></text></g> <g><path d="M 303.5558823529412 427 L 334.125 466 L 309.26016746411483 505" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nmdt9lb6_)"></path><text x="334.125" y="470" text-anchor="middle"><tspan x="334.125" dy="0">Call more reviewers</tspan></text></g> <g><path d="M 225.73983253588517 505 L 200.875 466 L 231.44411764705882 427" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_1nmdt9lb6_)"></path><text x="200.875" y="462" text-anchor="middle"><tspan x="200.875" dy="0">Continue until</tspan> <tspan x="200.875" dy="16">satisfied</tspan></text></g></svg>

**Proposed change** Codex reviews its own changes.

**Bootable application** evidence — Run the changed system, inspect the UI and check the bug.

**Logging stack** evidence — Expose runtime information to the agent.

**Codex review** Inspect the change using available evidence.

**Additional agent reviews** Review the reviews; continue until all reviewers are satisfied.

The running application and logs broaden what Codex can inspect; additional agents review its reviews until all reviewers are satisfied.

Read the diagram as text
- **Proposed change.** Codex reviews its own changes.
- **Bootable application.** evidence — Run the changed system, inspect the UI and check the bug.
- **Logging stack.** evidence — Expose runtime information to the agent.
- **Codex review.** Inspect the change using available evidence.
- **Additional agent reviews.** Review the reviews; continue until all reviewers are satisfied.
- Proposed change → Bootable application: Boot at each change.
- Proposed change → Codex review: Inspect own changes.
- Bootable application → Codex review: UI and bug behavior.
- Logging stack → Codex review: Runtime evidence.
- Codex review → Additional agent reviews: Call more reviewers.
- Additional agent reviews → Codex review: Continue until satisfied.

[17:28](https://www.youtube.com/watch?v=_mi3alkqy4s&t=1048s) [17:58](https://www.youtube.com/watch?v=_mi3alkqy4s&t=1078s)

08 [20:29 ↗](https://www.youtube.com/watch?v=_mi3alkqy4s&t=1229s)

### The code under review can influence the reviewer

Moving human judgment into a review system creates another review task: checking that system itself. Voss cites Anthropic’s automated security reviewer README warning that the action is not hardened against prompt injection and should review only trusted PRs. A reviewer reading attacker-controlled material can be influenced by that material while deciding whether it is safe.

In a [study Voss describes](https://arxiv.org/html/2603.18740v1), misleading descriptions of vulnerable changes fooled Claude Code in 15 of 17 cases (88%) when attackers could refine their framing. In a separate test with a single attempt per change, GitHub Copilot was fooled in 12 of 34 cases (35%). These rates belong to that attack setup, rather than automated review generally. Within it, the framing influenced acceptance despite the underlying vulnerability.

![Selected presentation frame from The Death of the Code Review: What the Data Actually Says — Laurie Voss, Arize AI at 1268 seconds](https://ai.engineer/api/talk-essay-media/6171da3ac661488de390d32befe68b78b6ffcbbbd912279113deaaa8de412ba0)

A slide reads, “Automated reviewers can be misled 88% of the time.”

Confident presentation compounds the problem because coding agents can supply reassuring explanations alongside faulty code. The review system has to evaluate the change without inheriting its author’s confidence. Evaluating reviewers is itself unsettled: Voss notes benchmark scaffolds leaking answers and disagreement over how to measure review quality. The grader needs scrutiny alongside the code it grades.

[20:29](https://www.youtube.com/watch?v=_mi3alkqy4s&t=1229s) [20:59](https://www.youtube.com/watch?v=_mi3alkqy4s&t=1259s)

09 [22:00 ↗](https://www.youtube.com/watch?v=_mi3alkqy4s&t=1320s)

### Production is the last reviewer; the practical work is the harness

Once pre-merge review is automated, production behavior becomes the final check against reality. Voss calls it the “last reviewer standing.” The useful object of inspection is the trajectory: what the system actually did, step by step, while interacting with the real world. A passing pre-release test cannot substitute for observing those consequences after deployment.

![Selected presentation frame from The Death of the Code Review: What the Data Actually Says — Laurie Voss, Arize AI at 1310 seconds](https://ai.engineer/api/talk-essay-media/76401daf77557c078289fd86e6bb06a40325bd50891271f0cb846b599bd23763)

A slide reads, “The last reviewer is production.”

Code review becomes an engineered system with several things to inspect: benchmarks, classifiers, rubrics, test suites and evaluations. Humans move from reading every line to designing and supervising those mechanisms. Each layer still needs someone to decide whether it deserves trust.

The closing instruction—“stop reviewing PRs”—is deliberately provocative after the failures just described. Voss’s practical recommendation is to spend human judgment building a reliable review harness: codify what good means, supply company context and domain knowledge, and give agents rules and evaluations they can work against. The earlier exceptions still matter. Expensive correctness checks, large consequences and accountability justify human intervention.

The proposed payoff is greater shipping capacity from judgment applied higher in the system, rather than repeated over every diff. This is a direction for teams to pursue, not a measured speedup guaranteed by the examples. The goal is to explain, with evidence, why the software you shipped deserves trust.

### Resources

[Transcript download](https://ai.engineer/api/data/transcript?slug=youtube-459d7ff58475ac5b98d1&format=json)

Full transcript

Loading transcript…

---

## 官方機器逐字稿

[0:12](https://www.youtube.com/watch?v=_mi3alkqy4s&t=12s) Hello, everybody. Thank you for following on a session about the death of the code review with a session about the death of the code review.  Uh, who knows how scheduling decisions get made, but, uh, [REDACTED] decided it would be funny for those two to be back to back. Uh, hi. Uh, I'm Laurie. I'm Head of Developer Relations at Arize AI. Uh, some of you may remember me from when I used to co-found npm Inc. These days, I think about AI and how to test it. Uh, I'm here to talk about a problem that everyone is seeing right now. The rise of AI agents has dramatically increased how fast developers can produce code, uh, but the speed at which humans can review code... Uh, yeah, I am having a talk right now. Thank you. That was very good, [REDACTED]. Uh, the te- the speed at which humans can review code has stayed exactly the same. Um, and that is creating a new bottleneck that everybody is feeling. Engineering teams across the industry are feeling it. Uh, so what can we do about it? Some

[1:12](https://www.youtube.com/watch?v=_mi3alkqy4s&t=72s) options are, uh, we could skip human review entirely. Uh, some folks are trying that. Can we automate reviews reliably? Some folks are trying that too. Uh, what we're doing-- going to do today, what I'm going to do for you, is I'm going to look at what the industry is really doing right now, uh, and try to figure out what you can do, uh, today when you leave the room. So let's start with two numbers. Uh, recently, three economists tracked more than a hundred thousand GitHub developers, uh, matched them against telemetry that showed exactly when each one started using AI. Uh, the developers who turned on autonomous agents wrote seven hundred and forty-one percent more code, but only thirty percent more software shipped. Uh, that is the scale of the problem right there. They were writing code nearly eight times faster, uh, but their actual shipped software only rose by a third. Uh, and the authors of the study are blunt that review was the bottleneck. Um, the problem is that the route to production still runs through humans, uh,

[2:13](https://www.youtube.com/watch?v=_mi3alkqy4s&t=133s) and the human steps, uh, in particular code review, uh, choke everything downstream. Um, producing code is suddenly a whole lot cheaper. Knowing whether to trust it is still very expensive, especially if you have, uh, sensitive code with a blast radius. Um, how can we bring that second number down and thus bring this, the amount of software that we ship back into line with the amount that we can code? Uh, let's zoom out first. Let's be clear that the problem is real. Generation is no longer the bottleneck. Uh, Stripe and Anthropic's launch materials for Fable this year reported migrating a fifty-million-line Ruby code base in a single day, uh, which is work that they'd estimated would take over two months for a team. Um, Bun, which is now part of Anthropic, reported that they migrated over a million lines of Zig, uh, to Rust in six days. Uh, and of course, all of us in this room are feeling this on a smaller scale. Uh, our agents are generating whole apps, and we're just sort of hitting the merge button and feeling guilty

[3:12](https://www.youtube.com/watch?v=_mi3alkqy4s&t=192s) about the fact that we haven't read these code diffs, and we're just sort of hoping that it works. Uh, we can't possibly keep on going like that. Um, so the obvious answer, and the answer some people are trying, is you just review more. You take people whose job was previously to review code as well as write code and just say, "Review code all the time. This is your job now." Uh, and that doesn't work, uh, partly because that's really boring and those people burn out really fast, um, but also the numbers say that we can't. Um, the best study we have on this was done, uh, two decades ago at Cisco. Um, over ten months, they took two and a half thousand reviews. They took three point two million lines of code. Uh, and the study says that reviewers stop finding defects effectively if they try to read more than four hundred lines of code in one sitting, and their effectiveness completely falls off a cliff, uh, if they try to review more than four hundred and fifty lines of code in an hour. Uh, if you do the math on that mean-- that means that a

[4:12](https://www.youtube.com/watch?v=_mi3alkqy4s&t=252s) ten-thousand-line agent pull request at that pace would take three or four working days to get a real human review. That is one pull request from one agent, ten thousand lines is, uh, absolutely, you know, absolutely an expectable number of, of lines of code, uh, for an agent that is doing a lot of work for you. Uh, and a developer can now run a dozen agents at once, um, although I'm-- tend to be suspicious of the people who do. Um, so we can't just review harder, and we're all feeling that too. The people who are trying to review harder are burning themselves out. So what is the alternative? Uh, some people have decided to just stop reading the code entirely. Uh, Peter Steinberger, who is the creator of OpenClaw, uh, says that you shouldn't be prompting coding, coding agents anymore. You should be designing the loops that prompt your agents. Uh, Andrej Karpathy, who is one of OpenAI's founding engineers, has made the same argument about taking yourself out of the loop, uh, because the human in the loop is holding the system back. Uh,

[5:13](https://www.youtube.com/watch?v=_mi3alkqy4s&t=313s) but this goes beyond bold claims on Twitter. Uh, in February this year, OpenAI published an account of building an internal product, uh, with, in their words, "no manually written code." They started with a completely empty repository, uh, and agents wrote everything. Five months later, they had about a million lines of code, about fifteen hundred merged pull requests, uh, pull requests, uh, and they'd done-- used three engineers to do this. Uh, even the scaffolding of the agent to review the agent and stuff like that was also written by agents. What they said was, "Humans may review pull requests, but they are not required to. Uh, we've pushed almost all review effort towards being handled agent to agent." I think the interesting thing about the OpenAI experiment is that they did not tell us what the product did, and they did not review an open-- they did not release an open source product saying, "And this is how we did it, and this is how you should do it," which suggests to me that there are still holes in that strategy. Um, but it is one possibility. If OpenAI, OpenAI

[6:13](https://www.youtube.com/watch?v=_mi3alkqy4s&t=373s) says that you can do it, maybe you can do it. Um- But one poss-- so agent-- OpenAI says that's one thing you can do. The bet there is that loop design substitutes for inspection. Uh, whether you can build a loop that is good enough, uh, to review all of your code for you depends entirely on what the loop can see. Uh, but that is an enormous caveat. What exactly can the loop see, and is it reliable enough to do code reviews? For years, the industry's proxy for, uh, reliable re-- for quality has been whether the tests passed, uh, because that is what the benchmarks measured. In March this year, uh, a research group called METR, who you've probably heard about before, uh, tested that proxy directly. They hired four active maintainers of open source projects, uh, from the same open source projects that SWE-bench tests against, and they got them to look at, uh, PRs that had already passed SWE-bench's grader.

[7:13](https://www.youtube.com/watch?v=_mi3alkqy4s&t=433s) So SWE-bench said, "This pull request is, is good enough to merge," and they got the open source reviewers to look at exactly the same PR and say, "Is it really good enough to merge?" And it was only good enough to merge about half of the time. Uh, and the failures weren't about correctness because obviously, the PRs were passing all of the tests. They were about code quality, and they were about changes that quietly broke other code, things external to the test suite. Uh, one caveat that METR mentions is that the agents got no chance to iterate on feedback. So a human, uh, contributor obviously being told that their PR isn't gonna get merged, get another go at it, they can take another swing. Uh, but that caveat doesn't real- isn't really relevant to our purposes because that's just putting a human in the loop, and what we're trying to see is whether or not we can take the human out of the loop entirely. Uh, Cognition, the makers of Devin, uh, built a benchmark around the maintainer's actual question, which is, "Would you merge this?" Uh, they called it FrontierCode, and they launched it in

[8:12](https://www.youtube.com/watch?v=_mi3alkqy4s&t=492s) June. Um, more than twenty maintainers built a hundred and fifty tasks from their own repositories, each one over forty hours of expert work. Um, Frontier Bench grades behavioral correctness, regression safety, scope discipline, test quality, and maintainability. This is a human review rubric, uh, made machine checkable. Um, and what they found was that Fable 5, before it got pulled and then unpulled, uh, scores eighty-eight percent on SWE-bench Pro, but only twenty-nine percent on the hardest slice of, uh, FrontierCode. So the same model on the same surface with the same job does fifty-one points less, uh, less well if you're asking not does it pass the tests, but whether or not, uh, you would actually merge the result. Um, and this isn't one model having a bad day. On the same set of tests, uh, GPT 5.5 scores under six percent. So the strongest models we have are nowhere near, uh, passing human review reliably. So somebody has to

[9:12](https://www.youtube.com/watch?v=_mi3alkqy4s&t=552s) write down what mergeable actually means. That is cl-- it's clear that we haven't done that yet. Uh, the moment they do, something will happen. Sarah Guo, who is a prominent investor in AI, uh, wrote about it and said that solving for-- that solving for that benchmark, a benchmark of genuine mergeability, uh, will be a critical turning point in the development of coding models. Um, in the essay where she was talking about this, she made clear why co-- models got so good so fast at generating code, and that is because a compiler is a free verifier. A test suite is a free verifier, and anything that you can verify cheaply, you can train against until you beat it, and that is what has been happening, uh, at the major model trainers. Uh, so a benchmark of mergeability, if we could, if we could make one, wouldn't only be a measurement, it would immediately become a training signal for the Frontier models. Uh, which means maintainability, scope discipline, regression

[10:12](https://www.youtube.com/watch?v=_mi3alkqy4s&t=612s) saf-safety. The moment somebody comes up with reliable tests for those, the big models will be trained on them. Uh, and whoever writes today's review standard is writing next year's default model behavior. Uh, we have some prior art here knowing we have seen this happen already, uh, which is that in twenty twenty-four, OpenAI trained a model called CriticGPT to catch bugs in model-written code. Uh, human reviewers working on it beat the model alone, uh, and the human alone. Um, so OpenAI built a model to review the models in order to clean the training, and it created a training signal that's now built into the models. It made the models better almost instantly. But mergeability standards are still in the future right now. We do not have a good rubric that captures everything that a human decides, uh, to, uh, consider when they are deciding whether something is mergeable. And I promised you something that you can do today. Um, so who is actually running automated

[11:11](https://www.youtube.com/watch?v=_mi3alkqy4s&t=671s) review right now? Uh, one company is GitHub. GitHub is-- uh, Copilot's reviewer has done sixty million reviews and now accounts for more than one in five, uh, code reviews on all of GitHub. So machine review of pull requests is the mainstream default, uh, on the world's largest code host. That is more than an experiment. That is a large production, uh, a large production deployment. Uh, Cursor is also doing an enormous amount of code review. Cursor, uh, has published its reviewer's architecture, so we know how they're doing this. Um, and the details tell you what the job really is. The first version of their reviewer, uh, would run eight review passes over each diff, uh, and then shuffle the order of the reviewers, uh, to review the code again and again, uh, because the order in which it did those reviews changed the outcome of those reviews. What they were doing was filtering for false positives because a reviewer, an automated reviewer that flags something as bad when it's actually good,

[12:12](https://www.youtube.com/watch?v=_mi3alkqy4s&t=732s) uh, is going to get ignored. Um, and it's not just Cursor who's doing this, there's research about it. Uh, a team at Peking University tested the same idea independently. Run several review passes, see-- keep what they agree on, uh, and they found that it revie- raised review quality by up to forty-four percent. Uh, the multi-pass trick keeps getting rediscovered because, uh, false positives are the thing that kill a reviewer, and it actually works. So then Cursor rebuilt, uh, their code reviewer, um, so that the model reasons over the diff, calls tools, and decides where to dig. Um, and my favorite detail from the rebuild, uh, was that they had to tell the model to be more suspicious of the code. Uh, the model tended to look at the code and say, "Well, that looks good to me, so ship it," which is exactly what a human would do in that situation. Uh, they had to tell it, "Don't trust the code by default. Assume there is something wrong with it." Um, and somewhere in that sentence is a whole, is a whole talk about what a good review actually is. Uh, it is about

[13:12](https://www.youtube.com/watch?v=_mi3alkqy4s&t=792s) being suspicious by default. Um, the next thing that's happening is that review is starting to fuse with repair. Cursor's reviewer now spawns a fix agent from its own findings, so it doesn't just flag the bug, uh, it writes a patch, uh, and it hands you back, uh, a diff to approve. Uh, you approving that diff is obviously another code-- is another human in the loop, but we don't want humans in the loop. Um, the next thing Cursor wants to do is the reviewer running the code to prove its own bug report is real. Um, the line between reviewing and rewriting is getting very thin indeed. Um, and GitHub and Cursor are by no means the only vendors getting into this game. It is, uh, getting very crowded in there. There's a ton of companies, uh, in the field. Uh, CodeRabbit is the largest dedicated reviewer, has now reviewed over thirteen million code requests. Uh, Greptile builds a graph of your whole reposi- of your whole repository so that the reviewer can see how a change lands in distant code. Uh, Graphite builds its evaluation set

[14:12](https://www.youtube.com/watch?v=_mi3alkqy4s&t=852s) from which of its own suggestions developers accept or reject. Uh, but the thing to notice, uh, about what every one of them is doing is that all of them are using the same metric as their definition of success, which is, is a human accepting my answer? Uh, Cursor calls it the resolution rate, and it has driven it from fifty-two percent to over seventy percent. Um, the reviewers are trained on human accept or reject judgment every day at scale. They are training their harnesses to get better at the definition of good as defined by human acceptance. That is a preview of what the models are going to do, except these companies have already shipped it. So the status quo is you can generate code automatically, you can review the code automatically, but humans still need to review the re- the reviews. Can you skip that part entirely? Can you get the human entirely out of the loop? Uh, there are two prominent projects that I've-- that have tried so far that I've heard of. Uh, in February this year, Anthropic's Nicholas Carlini had sixteen

[15:12](https://www.youtube.com/watch?v=_mi3alkqy4s&t=912s) agents build a C compiler from scratch in Rust. Uh, it was able to compile the Linux kernel, uh, across about two thousand sessions with no human in the loop. But if you read that experiment closely, uh, it's true that there was no human in the loop, uh, no human approving the code as it was written, but there was absolutely a human on the loop. The system, uh, that reviewed the code, the system that checked whether the code was doing what it was supposed to do, all of that, uh, was written by a human. Um, the test harness, the feedback systems, all of that stuff, um, it was automated testing with tests that took a human to write them. Um, Carlini's own warning when he wrote about it was that it is easy to watch the tests pass and assume that the job is done, uh, and that it rarely is. Another very widely publicized experiment which I als- which I already mentioned briefly in passing was when Bun ported its entire, uh, runtime from Zig to Rust. That was about a million lines of code by agents in six days. Obviously, no human read that diff. Um, the

[16:12](https://www.youtube.com/watch?v=_mi3alkqy4s&t=972s) gate for that experiment was the existing test suite. Ninety-nine point eight percent of the test suite passed, um, so the test did real work. Uh, a fun fact about that experiment is that the PR, uh, where they, uh, where the agents decided that they, they were done with all of the Zig code and they deleted all of the Zig code in one giant PR was flagged by another robot as, "This is AI slop. You can't possibly delete all of your code." Uh, which I thought was a fun aside. Um, but there are some big caveats on that Bun experiment. Somebody looked carefully at the ported code, and it has thirteen thousand and forty-four unsafe blocks. Uh, in a comparable human-written, uh, uh, Rust code base of that size, uh, you would see about seventy-four. So three orders of magnitude more unsaf-- memory unsafe blocks. An unsafe block is a place where the author asserts rather than proves, uh, that memory is being handled correctly. So the test suite can certify behavior at the public interface.

[17:12](https://www.youtube.com/watch?v=_mi3alkqy4s&t=1032s) Um, it cannot certify thirteen thousand assertions that the test suite was never designed to look for. So they took humans out of the loop for sure, uh, but there's now no, no knowing what is lurking under the surface of their Rust as a result. So let's go back to OpenAI, who have pushed this the furthest, because they show what skipping human review costs. They didn't delete review, they moved it. Uh, Codex reviews its own changes, uh, then calls in more agents to review those reviews, um, in a loop until every agent reviewer is satisfied. OpenAI made Codex bootable at every single change so that Codex can actually run a copy of Codex, look at it, look at the UI, see if the bug is being fixed. Uh, and they exposed the whole logging stack to the agent. Um, and a line from their write-up says exactly what the Cisco study said, which is that when something failed, the fix was almost never to try harder. It didn't work sometimes. Uh, and one detail that you'll recognize from your own week is that for a while on this project, they had to spend every Friday cleaning up AI slop, uh, by hand as humans. Um- So that eventually didn't scale, and so they trained agents to look for AI slop and get rid of the AI slop.

[18:30](https://www.youtube.com/watch?v=_mi3alkqy4s&t=1110s) Uh, review didn't disappear, is the lesson of this, of, of this experiment. Uh, it got rebuilt as a system, and that system is built by humans. So can you skip the human entirely? Uh, someone who tried it for real and then changed his mind is Dexter Horthy. Uh, he spent six months telling people not to review the code. He famously did that at AIE last year. Um, he told people, "Just ship. Let the agent do its thing." Uh, and in March this year, on stage, uh, he took that back. Uh, he said, "I was wrong. Please, please read the code. We tried not reading the code for like six months. It did not end well. We had to rip out and replace large parts of that system." That is not a benchmark. That is somebody who ran this experiment for real, tried it with real code on a real system, uh, and retracted his remarks. Uh, OpenAI is running, uh, lived with the results, um, and reversed in public. Uh, so Sarah Guo, uh, in the same write-up that I mentioned earlier, talked about why

[19:30](https://www.youtube.com/watch?v=_mi3alkqy4s&t=1170s) that happens. Passing the test never told you that the change was the right change. It never told you that this module exists because there are three external users of this module. Uh, it never told you that there's this cron job that nobody will admit to writing that relies on that module existing. Um, there is context outside of the test suite that the tests don't, uh, can't find. So in everything that we've looked at so far, the human, uh, checkpoint is continuing to survive. It is moving around, uh, but it is surviving in predictable places. One is where correctness isn't cheaply checkable. Another is where, uh, the blast radius is large. In security-conscious environments, every time you tell people, "Oh, we can just get rid of human review," you would get an immediate no. Uh, wherever someone has to put their name on the result. Uh, but what's happening is the human role isn't disappearing. It is moving up the stack, possibly several levels up the stack, from inspecting the code directly to

[20:29](https://www.youtube.com/watch?v=_mi3alkqy4s&t=1229s) designing and tuning the systems that inspect the code and designing the definition of good. Which raises the obvious question, who reviews those systems? If you've built a system that does your reviews for you, how do you do the meta review of your reviewer? Um, and the answer won't surprise you. It is humans. Uh, Anthropic ships an automated security reviewer, and in its README, it has a huge caveat, uh, which is, "This action is not hardened against prompt injection attacks, uh, and should only be rev- used to review trusted PRs." So Anthropic's code reviewer, uh, can be talked out of its findings by the very thing that it is reviewing. Um, and that is a finding that has been reproduced. In study in March this year reinforced, uh, that vulnerable code dressed up in an innocent commit message, uh, fooled an autonomous review agent in eighty-eight percent of attempts. Uh, the same attempts, uh, sent to a human reviewer, uh, passed only thirty-five percent of the time. So you f- you take the human out of the loop, uh,

[21:29](https://www.youtube.com/watch?v=_mi3alkqy4s&t=1289s) you don't just lose a reviewer, you lose the thing that was hard to fool. So automated reviews fall for confidently framed bad code, and confidently framed bad code is exactly the kind of code that agents are very good at producing. They're very like, "This is good, and I am ready." Uh, and they, uh, are wrong sometimes. Um, and the other problem is the field doesn't even agree yet on how to grade these graders. Uh, benchmark scaffolds have been caught leaking answers. Researchers disagree on how to review quality at all. Um, which leaves one reviewer that you can't automate and you can't skip, which is production. Uh, once the pre-merge review is all machines, watching what the code actually does becomes the last reviewer standing. Um, once the code ships, the test result stops being the interesting thing. The trajectory does. What the system actually did step by step, uh, when it ran against the real world. Uh, I'm not going to give a pitch for Arize here. There are enough pitches for Arize at this conference.

[22:30](https://www.youtube.com/watch?v=_mi3alkqy4s&t=1350s) Uh, but if you're shipping automatically reviewed code, then systems in production that review what it actually does in the wild become indispensable. Um, so after all that evidence, after all of that review of what the world is doing about automated code reviews, where I land is that code review isn't completely dead, but it is changing an enormous amount. Uh, it is being rebuilt as an engineered system. Humans are moving from being the engine that drives a code review, uh, reading code line by line, uh, to its pilots. Uh, and given the numbers that we opened with, that is probably the right trade. Every layer of that system, the benchmark, the classifier, the rubric, the test suite, the evals, is itself unreviewed until somebody decides that that is their job. Um, and the teams that win the next few years won't be the ones that generate the most code. They'll be the ones who can say with evidence why they trust what they shipped. Uh, and I opened by promising you that I would give you something practical, that you could walk away with something

[23:30](https://www.youtube.com/watch?v=_mi3alkqy4s&t=1410s) that you can do today. Uh, and that is to stop reviewing PRs. Um, it is the wrong level of abstraction for twenty twenty-six. Your human judgment is extremely valuable, but it can be made to scale much further than it is scaling right now. Uh, pour your precious time into building, uh, a reliable review harness. Codify your definitions of good, your company context, your domain knowledge, and then, uh, crank up the agents to work with that. You can go much faster than one-third faster, uh, if you concentrate your efforts higher up the stack of reviewers, rules, and evals. Uh, I hope this look at what the industry is doing today has helped you what to... helped you decide what you should do and what to expect next. Uh, and thank you so much for your time and attention.
