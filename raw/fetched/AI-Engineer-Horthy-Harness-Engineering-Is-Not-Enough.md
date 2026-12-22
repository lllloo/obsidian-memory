---
title: "Harness Engineering is not Enough: Why Software Factories Fail"
description: Dex Horthy 指出 coding agent 縮短實作卻沒人量可維護性，主張先看懂訓練訊號，再把人的判斷移到流程前段
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/Ib5GBkD555M-why-software-factories-fail
published: 2026-07-24
tags:
  - coding-agent
  - agent-framework
---

> [影片](https://www.youtube.com/watch?v=Ib5GBkD555M)，上架日以台灣時間計。場次：AI Engineer World's Fair 2026（2026-06-29 至 2026-07-02）。AI Engineer 官方閱讀頁由 defuddle 轉存，第 02 節與 Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=harness-engineering-is-not-enough-why-software-factories-fail&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/Ib5GBkD555M/hqdefault.jpg)

## Slide chapters

102 slide and demo groups · Timestamps are approximate.

![Slide stating that everyone is racing to put AI coding into production.](https://assets.ai.engineer/sites/aiecode2025/sha256/21db6ae46edcd137cbf461edef56770cd9bfdbd19bf11fafbe80913f0e43bcae.webp)

Racing to put AI coding into production 0:52 The speaker frames the talk around the rush to put AI coding into production.

![Two posts discuss designing loops that prompt coding agents, alongside an inset of a speaker holding a microphone.](https://assets.ai.engineer/sites/aiecode2025/sha256/fd1f7dd69bedc1830b09dce7c1231a7cb5748eaa58773dede0d9618b0512f860.webp)

Loop engineering 1:01 Addy Osmani describes setting a purpose and letting an agent iterate until complete; Peter Steinberger calls for designing loops that prompt agents.

![Article excerpt describes a software factory where agents write and test code without human code review.](https://assets.ai.engineer/sites/aiecode2025/sha256/858373b65d3c8285ba7ecaecf2a623772265e8d12ffe1a0fe1995a2016508143.webp)

StrongDM's software factory 1:05 StrongDM’s software factory uses specs and scenarios to drive agents that write code and run harnesses without human review. Its rule of thumb calls for at least $1,000 in tokens today per human engineer.

![Dark slide reads: just spend more tokens; you are the bottleneck.](https://assets.ai.engineer/sites/aiecode2025/sha256/58013f2ed8416811e11767a8967bced929287cb3a8aba75e230a8409f106646e.webp)

Spend more tokens 1:12 The speaker describes a prevailing AI coding narrative: spend more tokens because you are the bottleneck.

![Three statements about models, code, and unblocking teams appear above an article titled Harness engineering: leveraging Codex in an agent-first world.](https://assets.ai.engineer/sites/aiecode2025/sha256/682193c119d7cbcbd10ef954719299c93ad24e4a079d3a054f620f3d10b406eb.webp)

Harness engineering and the prevailing narrative 1:16 The slide pairs a harness engineering article with claims that models are good enough, code is free, and teams need unblocking. Horthy presents this as part of a prevailing push to ship more.

![Text reads: At the same time, we're starting to see the cracks.](https://assets.ai.engineer/sites/aiecode2025/sha256/8bea3852bf974b8e88e89a6b676430dbedf896e54e3f1f299202b879b7e302e2.webp)

Starting to see the cracks 1:20 The speaker points to outages from coding-agent mishaps as cracks in the push to ship more code.

![A presenter stands beside an embedded slide reading Act III and Slow the fuck down.](https://assets.ai.engineer/sites/aiecode2025/sha256/5d2b46f027b43ffc220d9a9c74b58101c3257de6205bf02222c55e5ae1c3c8ca.webp)

Act III: Slow down 1:25 Mario Zechner calls for slowing down as coding-agent mishaps cause outages at companies that should be able to avoid them.

![An embedded slide shows a Financial Times headline reporting that an Amazon service was taken down by an AI coding bot.](https://assets.ai.engineer/sites/aiecode2025/sha256/079920ac3faebe4f64fda0161f528e11ef50841ff20dafd5d0cde1d50f7b024e.webp)

Everything feels broken: AI coding bot incident 1:30 The speaker cites a Financial Times report on an Amazon outage as an example behind Mario’s call to slow down. Amazon blamed user error, not AI error, for the incident involving Kiro.

![An embedded slide shows a Business Insider headline about an Amazon reset after code mishaps and lost orders.](https://assets.ai.engineer/sites/aiecode2025/sha256/cf60fbeb1dd959168bca576d2aa2b60a7b4f85cce07d159f195a32faa8ffb597.webp)

Everything feels broken: Amazon code mishaps 1:33 Mario Zechner pairs an Amazon lost-orders headline with a call to slow down as coding-agent outages emerge.

![A quote attributed to Matt Pocock says codebases are falling apart faster than ever, alongside his portrait.](https://assets.ai.engineer/sites/aiecode2025/sha256/fb05e8b33404db65e9ee69b47aac2bb658a7e0db390af8b1a85c8444e6156870.webp)

Codebases are falling apart faster 1:36 Matt Pocock warns that codebases are falling apart faster than ever, as the speaker describes cracks appearing amid pressure to ship more code.

![Faros AI report cover stating that engineering throughput is rising alongside bugs, incidents, and rework.](https://assets.ai.engineer/sites/aiecode2025/sha256/6ffd3707776e091b4d098192894426e6391a9197e899385b6dc552f44e9ab9ff.webp)

The Acceleration Whiplash 1:40 Faros AI’s report draws on two years of data from 22,000 developers and says bugs, incidents, and rework are rising faster than engineering throughput.

![Report graphic showing more and longer review comments and more pull requests skipping review.](https://assets.ai.engineer/sites/aiecode2025/sha256/a7e11c8f076d1dffcbd3363c7dadf38716ecc0948088b6e9754ae86282394249.webp)

Code quality before merge 1:47 Faros AI associates high AI adoption with more review comments per PR and longer comments, while 31.3% more PRs skip review entirely. The graphic draws on telemetry from 22,000 developers across 4,000 teams.

![Report graphic showing increases in incidents and bugs associated with high AI adoption.](https://assets.ai.engineer/sites/aiecode2025/sha256/549acdded08300dcccf36d0d8e0d17553906b5bbf24b8566d0e8b13b64b17ad7.webp)

Production quality 1:56 The Faros report associates high AI adoption with 242.7% more incidents per PR and 54% more bugs per developer. Its dataset spans 22,000 developers across 4,000 teams.

![Text reads: “you’re holding it wrong (you’re not).”](https://assets.ai.engineer/sites/aiecode2025/sha256/f6d6e5f16eb3512b193b1152bd160fea877ea3ca6212ed264236c030f006adf2.webp)

You're holding it wrong 2:01 Horthy pushes back on the idea that rising incidents and bugs are simply a matter of using AI coding tools wrong.

![Text reads: “well, maybe you are” and “but that’s not the point.”](https://assets.ai.engineer/sites/aiecode2025/sha256/31fa01aa31edc7768879e35a90641c17fc577ef9d42f102d27c17ca10245ec3e.webp)

That's not the point 2:07 Horthy jokes that users may be holding AI wrong, but pushes back on treating that as the only explanation for declining review quality and rising incidents.

![The speaker says he has spoken about working with AI better, alongside images from previous talks and a claim of over one million views.](https://assets.ai.engineer/sites/aiecode2025/sha256/c98406c858ccb5df7efe18d96631bb5c560f6655553ec1439d19af316c475cad.webp)

How to hold it better 2:15 Horthy points to his previous talks on working with AI, which he says have drawn roughly a million YouTube views combined.

![The slide presents claims that tokenmaxxing failures are a skill issue, suggesting more tokens and letting go of reading the code.](https://assets.ai.engineer/sites/aiecode2025/sha256/c6134dc682b919b270750560a0a20542fcab472c7a7818103a3fc38b73b6e61a.webp)

As engineers, we’ve been told 2:27 Horthy describes the advice engineers hear when tokenmaxxing fails: treat it as a skill issue, spend more tokens, and let go of reading the code.

![The slide suggests sprinkling the words “adversarial review” on enough PR bots.](https://assets.ai.engineer/sites/aiecode2025/sha256/0ef52995ab058de4641ed530b0a7b8a431db91a46e35be639aafb2d0e6a94cfe.webp)

With enough harness engineering 2:32 The speaker mocks the idea that adding “adversarial review” to enough PR bots makes harness engineering sufficient. He argues the underlying issue is model training.

![The slide lists 10–100 times more software, high quality, and no code reviews.](https://assets.ai.engineer/sites/aiecode2025/sha256/662996afdf36c2f59299658598e59939adb4380f4dc45269100a51ff336410e4.webp)

The best of both worlds 2:39 Horthy challenges the promise that harness engineering can produce 10–100x more software at high quality without code reviews.

![A slide states, “this is not a skill issue.”](https://assets.ai.engineer/sites/aiecode2025/sha256/5058a96888152fca416ab2c9bd984dd772f5f3330634e73275139fd0e6a8a7c3.webp)

This is not a skill issue 2:47 The speaker argues that harness engineering and repeated loops cannot solve what he sees as a model training issue.

![A slide reads, “no amount of harness engineering or loopsmaxxing can solve.”](https://assets.ai.engineer/sites/aiecode2025/sha256/9fc9dcd3c720299af95bdb5c4d07fe0063fefefc203cede2a4635065811787a1.webp)

No amount of harness engineering 2:52 Can teams ship high-quality code 10 to 100 times faster and skip code review? The speaker challenges the idea that better agent harnesses or more rounds of automated review can deliver all three.

![Slide stating that the issue is fundamentally a model training issue.](https://assets.ai.engineer/sites/aiecode2025/sha256/f3d314b07d3d9c727ba43dd5f09b4f84e9701ddd76d061ece1e74ac4409e0414.webp)

A model training issue 2:56 The speaker traces the limits of automated code review back to how coding models are trained. That puts a ceiling on what teams can fix by changing the harness around a model.

![Slide calls for understanding coding model training, better benchmarks, and moving faster safely.](https://assets.ai.engineer/sites/aiecode2025/sha256/99c585e361439812b770278d2f5145182ca367f66774e2afd1ba9c9702918569.webp)

The harness is not enough 3:12 The talk will examine how coding models are trained, where current benchmarks fall short, and what better ones might measure. The practical question is how teams can move faster safely in the meantime.

![Slide introduces the journey, landmines, new techniques, and the next chapter of agentic coding.](https://assets.ai.engineer/sites/aiecode2025/sha256/4bb0926a51d6ef5d26f3b44f5d8625f55390fda06002da42707fd4c6d8fd0f48.webp)

There’s hope 3:27 The speaker turns from the limits of coding agents to the pitfalls the team encountered and the techniques they’ve been developing with users and customers. Those experiences inform where agentic coding could go next.

![Slide lists loops, harness engineering, and software factory.](https://assets.ai.engineer/sites/aiecode2025/sha256/a8f8db360e7d5a9ac36be5e171048528375195f9b832efa71ed27eb1d5245e47.webp)

Words used here 3:35 The speaker pauses on three terms that have come up so far, then starts with the history of the software factory to put loops and harness engineering in context.

![Slide says software factory was defined at a 1968 NATO conference and begins its account around 2022.](https://assets.ai.engineer/sites/aiecode2025/sha256/861855ea66707f2056002c2718da8fcec48a6acfe980342217a30cc76413dffa.webp)

Software factory: 1968 to 2022 3:40 The speaker dates the definition of software factory to a 1968 NATO conference, then jumps to around 2022 to establish how teams built software just before AI coding tools entered the picture.

![Diagram of software planning, building, testing, review, deployment and feedback loops, with annotations about reducing rework and review time.](https://assets.ai.engineer/sites/aiecode2025/sha256/6cb6acff00247a4c1f3c20af5c35ee79c49905902a604e43d9ebae037bf6e165.webp)

A Software Factory Circa 2022 5:44 A failed pull request check sends work back to the builder. After deployment, user complaints and incidents feed back into planning. With builds and reviews each taking hours or days, the diagram suggests an hour of planning could cut a six-hour review to 20 minutes and reduce rework.

![Diagram of a software workflow from product requests and engineering through building, testing, review, deployment and monitoring.](https://assets.ai.engineer/sites/aiecode2025/sha256/ca8293f2da45573ce9129222ebca8ad79c43622a5b6f8a4e3c78198d8bdb347b.webp)

A Software Factory Circa 2022 5:59 The speaker uses the 2022 workflow to ask what changes when an agent takes over the build. Building may drop to minutes or hours, while human review and testing can still take hours or days if teams keep both steps.

![Text says “someone builds the thing” becomes “agent builds the thing.”](https://assets.ai.engineer/sites/aiecode2025/sha256/970de53b05e0eff8182136b3cb7e7f7a84502262dd779f6fcefa6b7cf8623f50.webp)

An Agent Builds the Thing 6:02 The first change to the 2022 software factory is a single substitution. An agent takes over implementation, while people still test and review the changes.

![Software workflow with an agent stack for building and testing; building takes minutes or hours while human testing and review still take hours or days.](https://assets.ai.engineer/sites/aiecode2025/sha256/800e05a9d4341f929290b1f831e2ebbb4d3c267234d5757bf0a6214d340a0ae8.webp)

The Agentic Software Factory 6:05 An agent can turn a queued task into a pull request in minutes or hours. Human testing and code review still take hours or days, making them the likely bottleneck on the way to production.

![Agentic software factory diagram adds agentic code review and regression testing under a heading about routing incidents into the factory.](https://assets.ai.engineer/sites/aiecode2025/sha256/af8c516d4a0ebc440b27cd8e785816532eac762120749583fba0ac0bdedfd733.webp)

Route Incidents Into the Factory 6:21 Agents now help with code review and regression testing. The speaker proposes feeding production incidents straight into the work queue so an engineer could wake up to a pull request with a possible fix.

![Agentic factory diagram with a user feedback routing heading and a highlighted incident path toward the work queue.](https://assets.ai.engineer/sites/aiecode2025/sha256/f3065e1c1d1f0c53c7afa417bd7feb95e965c408f3293c21037d56fda437de06.webp)

Route User Feedback Into the Factory 6:36 The purple arrow sends monitoring incidents directly toward the work queue. The speaker proposes the same shortcut for user complaints and feature requests so agents can start building what users ask for.

![Agentic factory diagram highlights inputs to the work queue and asks how quickly people can review changes.](https://assets.ai.engineer/sites/aiecode2025/sha256/562feb17ba33a65f0ff41fca3bcb97a9e3ca62009e5f84caf04b62ec6580327e.webp)

Queue Capacity and Review Speed 6:44 User requests and production incidents now feed the same queue as work from the team. The green boxes highlight two limits on throughput: how much work people can queue and how quickly they can test and review the resulting changes.

![Title slide: the lights-off software factory.](https://assets.ai.engineer/sites/aiecode2025/sha256/edaa7652f851320261c84c72a90b95e35b39a35890b2081e21ff9e029dceef12.webp)

The lights-off software factory 6:58 The next section considers what happens when a team stops reading the code its agents produce and relies on testing, monitoring and rollout controls instead.

![Excerpts from articles about StrongDM’s software factory and Dan Shapiro’s levels of AI adoption.](https://assets.ai.engineer/sites/aiecode2025/sha256/0c5849558b1ad0e8a7a3bf7b7922b833eacc7f81a3532fb6cfa9bfe02eb5964c.webp)

Software factories and the dark factory 7:01 StrongDM’s AI team describes a working example of what Dan Shapiro calls the Dark Factory. Specs and scenarios guide agents that write code and run test harnesses. The team’s rules prohibit humans from writing or reviewing the code.

![Software factory diagram with arrows highlighting testing, review, monitoring and deployment.](https://assets.ai.engineer/sites/aiecode2025/sha256/3948f9c8bdde5362120891bbe9c8cdb496514568dfacaca04a5b7c20cdd1e842.webp)

Investing in the lights-off software factory 7:05 The human testing and review steps disappear. Green arrows show where the team would invest instead, from agentic code review and regression testing to CI/CD checks, deployment and production monitoring.

![Software factory diagram highlighting the people who supply work to the queue.](https://assets.ai.engineer/sites/aiecode2025/sha256/609902a21ebf2210efd2902141eb16650abd7463d032c366f2bc7156bf72be08.webp)

Filling the software factory queue 7:11 Executives, product managers and engineers feed the same queue as user complaints and production incidents. With agents handling implementation, review and testing, the question becomes how much work people can put into that queue.

![Title slide: why software factories fail.](https://assets.ai.engineer/sites/aiecode2025/sha256/c7f15002ff2ff848307f5c9593c874b67f332d2b789d364645110166a6ec82d6.webp)

Why software factories fail 7:23 The speaker challenges the premise that once a team automates software delivery, its main job is to keep the agents busy.

![Slide stating that the following discussion is not about vibe coding.](https://assets.ai.engineer/sites/aiecode2025/sha256/7ce9a4cb5359bee6f2923da7e29427bd2823ab110883a2e075672a44ea379cc4.webp)

Aside on vibe coding 7:30 The speaker sets vibe coding aside before examining what happens when a team relies on agents to maintain an existing system.

![An Addy Osmani post displays the words “Agentic Code Code Review.”](https://assets.ai.engineer/sites/aiecode2025/sha256/d74810128656fe3cb479410a324c67e93ec3f7e8c980e471e4a838d3d75ec9ce.webp)

Agentic Code Code Review 7:33 The speaker introduces an Addy Osmani post to explain why advice about coding agents can differ so much between side projects and enterprise software.

![An Addy Osmani quote contrasts a small vibe-coded side project with maintaining an old enterprise system and says much advice comes from one group telling the other how to live.](https://assets.ai.engineer/sites/aiecode2025/sha256/b88518a57a581eb627ab4ecb96a64d64855a920826369b8bcd66ec919f6c7d94.webp)

Different constraints, different advice 7:49 Addy Osmani contrasts a side project a dozen people will ever run with keeping a ten-year-old enterprise system alive for another quarter. He argues that much of the advice circulating between those groups ignores how little their constraints overlap.

![Brownfield codebases are traditionally about 10 years old, but agents may struggle after 3–6 months.](https://assets.ai.engineer/sites/aiecode2025/sha256/166e699dbad7f3156c82d17f567336f4fcc643fb2dd8acaa384d9b4c91c437ad.webp)

This is not about vibe coding 8:10 HumanLayer focuses on hard problems in complex codebases. While “brownfield” traditionally suggests a system around 10 years old, the speaker thinks agents can start struggling after just 3–6 months at today’s shipping pace.

![Slide says the team tried the lights-off approach in July 2025.](https://assets.ai.engineer/sites/aiecode2025/sha256/9cb06ec6aded3f46d84f7c48939586d2b4936f4c03008898947b154b202b32d8.webp)

July 2025: trying lights-off 8:18 In July 2025, the HumanLayer team tried running its software factory fully hands-off. The speaker draws on that experience to explain where agents began to struggle.

![Slide says a serious lights-off factory attempt may encounter a problem an agent cannot solve, even with sophisticated prompting.](https://assets.ai.engineer/sites/aiecode2025/sha256/e13878d7c99f539772c3fd1726841b35727bd75418a3c0b8ee6d271f7212b7a3.webp)

Problems agents cannot solve 8:31 The speaker says teams that run lights-off for months will probably hit an issue their agent can’t solve, even with sophisticated prompting. Engineers then have to debug a codebase they may have stopped reading months earlier.

![Text describes investigating an unread codebase while the site was down, users were upset, and the developer was miserable.](https://assets.ai.engineer/sites/aiecode2025/sha256/6f31b5849d9ba0f8d1cb870646d95260ce70ed268c6769b509d458253705668e.webp)

Investigating a broken site 8:43 Three months after you stopped reading the codebase, you have to dig back in to find what broke. While you struggle through the unfamiliar code, the site stays down and users get angry.

![Text states that models cannot maintain or improve codebase quality over time.](https://assets.ai.engineer/sites/aiecode2025/sha256/e7841cfeddcf1a617fd4bcb55492d7bb094e13f6b7db731c295026a74081c997.webp)

Models and codebase quality 8:54 Dex argues that models need substantial human guidance to maintain or improve a codebase over time. One sign of trouble is how hard it gets to change one part without breaking another.

![Text describes difficulty changing one part of a codebase without breaking others, alongside a photo of Martin Fowler and a reference to shotgun surgery.](https://assets.ai.engineer/sites/aiecode2025/sha256/df32a4d5c5a29a06718b9bd4e096179ed97c9322f3ff8fb25d6f5dcf1a397567.webp)

Maintainability and shotgun surgery 9:07 As maintainability declines, even a change in one place risks breaking other parts of the codebase. Dex connects that difficulty to a code smell Martin Fowler calls “Shotgun Surgery.”

![Four book covers: Clean Code, Refactoring, The Pragmatic Programmer, and A Philosophy of Software Design.](https://assets.ai.engineer/sites/aiecode2025/sha256/ec963d958411cfa6065f4e1e63b9de0b02e138f474c324908db7ccf8e2b70327.webp)

Books on maintainability 9:12 Dex points to four books for a deeper look at maintainability, from Clean Code to A Philosophy of Software Design. He notes that the latter’s author, John Ousterhout, is speaking at the conference that week.

![Slide asking why models cannot do software maintainability.](https://assets.ai.engineer/sites/aiecode2025/sha256/c364017f65521478d2852b36efdb49a0ac77ebb8a332232a2df7223fa7c2e72f.webp)

Why Can’t Models Do Software Maintainability? 9:24 Dex turns from defining maintainability to asking why models still struggle with it, even as they get better at solving individual coding problems.

![Text says models are better in some ways and about the same in others.](https://assets.ai.engineer/sites/aiecode2025/sha256/ddba325cb17535ba70054cd0717f0edddadc2a1b04da51d7c56c31a065545685.webp)

Better in Some Ways 9:31 Dex says models are much better than their 2024 and 2025 counterparts at one-off tasks like building a marketing site. He sees little progress in improving codebase quality, though he says there’s no good benchmark to measure it.

![Hand-drawn arrows compare 2025 and 2026 progress in solving one-off problems and improving codebase quality.](https://assets.ai.engineer/sites/aiecode2025/sha256/a2d58e8d1c3f0585339e644c8d9fa8293dbc4d98e64c10fad5f18d8bc5f6e0b0.webp)

One-Off Problems and Codebase Quality 9:36 The 2026 arrow for solving one-off problems towers over its 2025 counterpart. The arrow for improving codebase quality barely extends past 2025. The sketch captures Dex’s impression of uneven progress, without benchmark scores.

![The speaker says the claim cannot be proved because there are no good benchmarks, but the audience may share the impression.](https://assets.ai.engineer/sites/aiecode2025/sha256/0491a074f8ff45ad1038eed6a5ad01fb261591353a32d09749809dad5e27e868.webp)

No Good Benchmarks 9:57 Dex says he can’t prove how much models have improved at maintaining code quality because he lacks a good benchmark. He asks whether longtime coding-agent users share his impression that the code gets harder to work with over time.

![Title slide reading “The first great coding agent.”](https://assets.ai.engineer/sites/aiecode2025/sha256/f4053f1c9f7a0334b097259a3a278d0be266e734a1e0465fd9e3b10f26f50443.webp)

The first great coding agent 10:09 To understand why coding agents can make a codebase harder to maintain over time, the speaker starts with a question. What made Claude Code take off when other command-line agents already existed?

![Chart shows Claude Code annualized run-rate revenue rising from launch in May 2025 to continued growth in May 2026, with labeled points of $0.5 billion, $1.0 billion, and $2.5 billion.](https://assets.ai.engineer/sites/aiecode2025/sha256/3bd1f587f61e821afde746451272ae712f572657b404bdc3fc71a87436422614.webp)

Claude Code annualized run-rate revenue 10:12 Claude Code launched publicly in May 2025. Its annualized revenue run rate doubled from $500 million in September to $1 billion in November, then reached $2.5 billion in February 2026. The chart shows continued growth through May.

![Slide names Aider and Codebuff as earlier CLI agents and lists read, write, edit, grep, and Bash tools.](https://assets.ai.engineer/sites/aiecode2025/sha256/62acd6c6647a9b78689c85ea0434c6996c280d7cd1e56949a3e7c113a6f1079e.webp)

CLI agents before Claude Code 10:20 Aider and Codebuff already let agents read, write, edit and search files and run Bash commands. The overlap leaves a question about Claude Code’s success. What did it do differently with the same tools?

![Slide answers that a model lab trained a model against the harness, listing read, write, edit, grep, and Bash.](https://assets.ai.engineer/sites/aiecode2025/sha256/1a5b73473e78815cdd9dc84d8c3291f7615e8a41e732b48ab9b120dc48017051.webp)

Training a model against the harness 10:32 The speaker argues that Claude Code was the first time a model lab trained its model in the same harness it shipped to users. The model learned to call tools like Grep, Edit and Bash repeatedly as it worked through a task.

![Code Summit thumbnail shows two presenters over a software interface with the title “OpenAI Codex: The future of coding agents.”](https://assets.ai.engineer/sites/aiecode2025/sha256/c030250ae08303b98b26134d209c366408ec8948123e6b7cbbf84bc5f3898467.webp)

OpenAI Codex: The future of coding agents 10:47 The speaker cites an OpenAI Code Summit talk to explain the advantage of owning both the model and the harness. Teams with access to the model weights can use reinforcement learning to train the model inside their own harness.

![Slide lists token generation steps alongside an attention visualization.](https://assets.ai.engineer/sites/aiecode2025/sha256/4dd1e8d3119dfbc2bf70e45f7791d0fbc3bdaccc11b7cb40e63cd62e75a5bf84.webp)

Next-token predictors 11:04 Calvin French-Owen’s slide traces the generation loop: tokens become embeddings, pass through feed-forward and self-attention layers, and produce a distribution to sample from. The process then repeats.

![A context stack feeds an LLM that chooses between Edit and Write actions.](https://assets.ai.engineer/sites/aiecode2025/sha256/9028cfda8af2ca732390a0374d834bd70f9eafa4f7cd83521984c336f2cf5023.webp)

Current context and the next step 11:12 The agent feeds its accumulated instructions, messages and tool calls into the LLM. In this example, the diagram marks Edit() as the right next step and Write() as the wrong one.

![Title slide introducing a brief explanation of coding-agent reinforcement learning.](https://assets.ai.engineer/sites/aiecode2025/sha256/d3099e2c7526f1dd45dc6183264f4e7cca206e540ef7847ec2097c1b5e90a1f3.webp)

Coding agent RL in 60 seconds 11:19 The speaker sets out to explain reinforcement learning in a minute. Give a coding agent several attempts at the same problem, score each attempt against tests, then update the model weights to make successful behavior more likely.

![Example trajectories are scored for correctness, concision, and verification.](https://assets.ai.engineer/sites/aiecode2025/sha256/50b46e4aac60bf7a6f9d4ca00b4be84d2fc677cb43bb5fcb7f49198d7dfea679.webp)

RL step 2: grade 11:34 Multiple attempts at the same problem are scored for correctness, concision, and verification. Reinforcement then makes good behavior more likely.

![SWE-Bench Multilingual uses roughly 15-minute tasks from open-source repositories and binary rewards based on fail-to-pass and pass-to-pass tests.](https://assets.ai.engineer/sites/aiecode2025/sha256/a24304121f4b9aad08bc9e99eabbd091672f088e31cf432dc669d0a76ec94316.webp)

SWE-Bench Multilingual 11:57 SWE-Bench Multilingual uses roughly 15-minute tasks from open-source projects. An attempt earns 1 only if the failing tests start passing and the previously passing tests keep passing. Otherwise it earns 0.

![A real SWE-Bench Multilingual problem from fastlane/fastlane.](https://assets.ai.engineer/sites/aiecode2025/sha256/5213550f0fba9e7f6e0dda380d6f94a0dc7ca77f4eb7b9511af2d6fde04774f7.webp)

A Real SWE-Bench Multilingual Problem 12:01 The example comes from fastlane/fastlane, a Ruby project where a missing nil check triggered an exception. The benchmark gives the agent the code from before the human fix and a test patch that specifies the expected behavior.

![A fastlane issue describes a ZipAction crash when optional include and exclude parameters are omitted; the benchmark also supplies a repository and base commit.](https://assets.ai.engineer/sites/aiecode2025/sha256/4e08aa3c36e373d69b449b2021ffc1e3da74bd50f5182dd73480b7af105ebf74.webp)

Problem Statement and Starting Code 12:12 The agent gets the GitHub issue and a checkout of fastlane from before the human fix. Its task is to stop ZipAction from calling empty? on nil when the caller omits the optional include and exclude parameters.

![A hidden test checks that the optional include and exclude attributes default to empty arrays.](https://assets.ai.engineer/sites/aiecode2025/sha256/004e874715bdf9274a0eb88ff633414f67ad56ec514e15493506af55f5e4ac32.webp)

Hidden test patch 12:19 The hidden test from the human pull request creates a ZipAction runner with only a path. Avoiding the crash alone won’t satisfy the grader. Both include and exclude must default to empty arrays.

![The grader applies hidden tests, runs regression and new-feature checks, and awards one only if both pass.](https://assets.ai.engineer/sites/aiecode2025/sha256/913e150b5eee6f511f13809cd34cb386009305b6244ecdcdfb64b197000de6e7.webp)

Grading workflow: patch and hidden tests 12:43 The harness saves the agent’s changes as a patch, resets the test files and applies the hidden tests. The agent earns 1 only if the existing tests still pass and the new tests now pass. A failure in either suite earns 0.

![Slide says models are trained to pass tests without a penalty for poor program design or eroding maintainability.](https://assets.ai.engineer/sites/aiecode2025/sha256/9225f5ba6ab1fb335ad2e75bd888b2e12ce1e8597ffda36009db9f862c5a0089.webp)

Passing tests without a maintainability penalty 12:51 Two fixes that pass all the tests earn the same reward, even if one leaves the code much harder to maintain. This grading system gives the model no incentive to choose the better design.

![A TypeScript function parses a JSON string in a try-catch, logging a failure and returning undefined on error.](https://assets.ai.engineer/sites/aiecode2025/sha256/11943cc215f69ef19eadf56ba80da48ac45f6998029f2e6239c1810f3552db86.webp)

Test-passing code example: JSON parsing 12:57 When JSON parsing fails, getUserConfig logs a generic message and returns undefined. The speaker questions whether the try-catch belongs here, a design decision that passing tests alone can leave unresolved.

![A TypeScript code fragment casts user data through unknown to any and assigns a legacy ID.](https://assets.ai.engineer/sites/aiecode2025/sha256/015ddffee8accfc08314660f446a802e14ddb2cb35853d9711cfe3280e672ddc.webp)

Test-passing code example: type casting 13:02 updateProfile accepts an object whose type declares only a name. Casting it through unknown to any bypasses type checking so the function can set legacyId to 999 on the original object. The tests can pass despite that shortcut.

![Slide reads: If you can’t verify it, training gets way harder.](https://assets.ai.engineer/sites/aiecode2025/sha256/2a21d38bfaee7ad2e4bf24c27539981bd55883678eeee53474709ef7ce93e821.webp)

Verification and training 13:11 How do you train a model to write maintainable code? If the grader can’t tell which changes make future work harder, it can’t reliably reward the model for avoiding them.

![Slide states that verifying code quality and maintainability is orders of magnitude harder than checking that code runs and tests pass.](https://assets.ai.engineer/sites/aiecode2025/sha256/cb87648cb6723d32def2797969d17d8d77fb49915155305f71f78615451133b4.webp)

Verifying maintainability is harder 13:17 A test run can show whether a patch works today. The speaker argues that verifying maintainability is orders of magnitude harder because the cost of a poor architectural decision can take months or years to surface.

![The cost of bad architecture is measured in months and years.](https://assets.ai.engineer/sites/aiecode2025/sha256/2bceab7d86c3310fbb88d3630982cd0ddcc26378c2b563f8625118426494cdd5.webp)

The cost of bad architecture 13:23 Tests can tell you right away whether code runs. It can take months or years to discover how hard that code is to maintain, which makes maintainability much harder to teach a coding agent.

![A timeline shows a short training episode and costs discovered months later, with no reward signal reaching across the gap.](https://assets.ai.engineer/sites/aiecode2025/sha256/ffdd5cefc66073126c1f2e388e7a3cbafecff6ffcd73478ca6a037073eb289c7.webp)

The reward-signal gap 13:35 An agent writes a patch in minutes and earns a reward when the tests pass. If the architectural cost surfaces months later, it’s hard to trace that feedback back to the decision the agent made during training.

![Text anticipates a comment from a YouTube viewer.](https://assets.ai.engineer/sites/aiecode2025/sha256/1b5b42d4efd31e79f4b94acc6c845aed61e075a02a1ee47e6e64a96a408f5b72.webp)

A note for the comments 13:39 Anticipating a YouTube objection, the speaker pauses to explain why benchmarks can offer clues about how to train coding agents even though benchmarks and training verifiers need separate datasets.

![A Venn diagram compares benchmarks and verifiers, sharing code writing, tests, and rewards.](https://assets.ai.engineer/sites/aiecode2025/sha256/ed4853a0dbe7268453d0ee30e3e89858b32ce3fc299bb578888de5116f02056d.webp)

Benchmarks and verifiers 13:43 Benchmarks measure performance on open data held out of training. Verifiers teach the model through thousands or millions of runs on closed data. Both follow the same loop of writing code, running tests and assigning a reward.

![SWE-Bench Multilingual uses roughly 15-minute tasks in open-source repositories and binary rewards based on test results.](https://assets.ai.engineer/sites/aiecode2025/sha256/4573d75175321c910d4979c0d84d3eab87a8ad0d4ea28c20bf0b895eb0ec3d2a.webp)

SWE-Bench Multilingual 13:47 On roughly 15-minute tasks in open-source repositories, a patch earns a binary reward based on two checks. Previously failing tests must pass, and previously passing tests must keep passing.

![Comparison of SWE-Marathon and DeepSWE task durations, project types, and behavioral evaluation.](https://assets.ai.engineer/sites/aiecode2025/sha256/62f54dca7a3a8535c52eebe03da2d9bdb2b51f25a0d386eeefbdd11ffcb57f15.webp)

SWE-Marathon and DeepSWE 14:05 SWE-Marathon gives agents 4–400-hour tasks to recreate projects like Redis or Excel and scores behavior across 18 reward channels. DeepSWE caps runs at 90 minutes and checks whether new features work in existing open-source repositories.

![Frontier Code uses multi-PR tasks, pre-patch test failures, and a judge model evaluating explicit code-quality rules.](https://assets.ai.engineer/sites/aiecode2025/sha256/fb261c9a3e3a5ca3a3136f86dbbd27f021d0fc20bbe16f09a74955cde41594c9.webp)

Frontier Code 14:24 Cognition’s Frontier Code spans multiple pull requests. It penalizes agents whose new tests already pass before the patch, then uses a judge model to check the patch against explicit code quality rules.

![The slide argues that if a model knew what good code looked like, it would write it initially.](https://assets.ai.engineer/sites/aiecode2025/sha256/296424b23a9debee945616e7abee1f5739af62577196adab760e04cdf0e27f04.webp)

Limits of model judgments 14:36 The speaker argues that a model that could reliably recognize good code would probably write it in the first place. Review agents and extra tokens can improve the baseline, but reinforcement learning still limits what models can learn to judge.

![Review agents and more tokens can raise the floor, but remain constrained by what can be taught during reinforcement learning.](https://assets.ai.engineer/sites/aiecode2025/sha256/abf05d81cc698572aa0477574fe27cb34e224deeafc0b8ea9281891281a23eac.webp)

Limits of models judging quality 14:44 If a model knew what good code looked like, it would probably write it in the first place. Review agents and extra tokens can raise the floor, but their judgment still depends on what we can teach during reinforcement learning.

![For now, we are stuck reading the code, but we can still move pretty fast.](https://assets.ai.engineer/sites/aiecode2025/sha256/b0c9311baba71a645e2975a477084b52166b5d5be0bbbf739762cecec258e6df.webp)

Reading the code while moving fast 14:51 For now, the speaker argues, engineers still need to read the code agents write. Teams can keep human review in the workflow and still move quickly.

![You could just keep YOLOing until GPT-7.](https://assets.ai.engineer/sites/aiecode2025/sha256/305f6ae9587cc5a3bf8110af7ebee5f4783a78267b23fd9bab437437e195d792.webp)

Keep YOLOing until GPT-7 14:55 GPT-7 is the punchline. You could keep firing off prompts and hope a future model eventually makes human code review unnecessary.

![Bitter lesson be damned. We have problems to solve.](https://assets.ai.engineer/sites/aiecode2025/sha256/2e231a207daf31488b4922d5a6efd4e6124497323830a7daa43dde883f91b710.webp)

Problems to solve 15:02 The speaker turns from waiting for better models to a problem teams can tackle today. How do you bring back human code review without letting it drag on?

![Software workflow from requests and incidents through agent development, review, testing and deployment.](https://assets.ai.engineer/sites/aiecode2025/sha256/b4ac026f5626202e07c07392f244cdfd9fc9cc00ebb655026b767ad7a488a4ac.webp)

Turning the Lights Back On 15:06 The speaker proposes restoring human review to a workflow where an agent builds the change and automated checks surround the pull request. After deployment, user requests and incidents from monitoring feed the next round of work.

![Software factory diagram showing planning, human development, testing and review loops.](https://assets.ai.engineer/sites/aiecode2025/sha256/25d2e9c23c05503332af7a6e702bd46a0b9497bb4350910d405756d341032253.webp)

A Software Factory Circa 2022 15:10 In this 2022 example, a pull request can send work back to the developer. An hour spent on architecture and sprint planning up front could reduce rework and cut a six-hour review to 20 minutes.

![Text slide: let's find leverage; AI can help with this too.](https://assets.ai.engineer/sites/aiecode2025/sha256/4c29933f4faf8be5d1e366849cf0a75a970b3760ba3354175a813e309798fbc0.webp)

Let's Find Leverage 15:17 Where can AI save reviewers time? The speaker starts with planning, using AI to help clarify a change before anyone has to review the code.

![Agent workflow with product planning focused on the problem, success measures, desired behavior and mockups.](https://assets.ai.engineer/sites/aiecode2025/sha256/78137b2472abed1958e57b94434b8990351714a46c3c8bf71724b26e51a15bec.webp)

Optimizing the Software Factory: Product 15:20 Before an agent builds a feature, the team defines the problem, how to measure success and how the feature should behave, sometimes with mockups. A human still reviews the code. Small changes can go straight to the agent.

![Agent workflow adds architecture planning for system design, component contracts, data models and constraints.](https://assets.ai.engineer/sites/aiecode2025/sha256/87ac5e48ea13e681771a6645e4ed3b07cf61026deb6700fe6e2d9f011071a308.webp)

Optimizing the Software Factory: Architecture 15:31 Small tasks can go straight to the coding agent. For larger changes, the team follows product review with an architecture pass to agree on how components fit together, what data they exchange and which constraints apply.

![Example read-only API contract describing a milestone catalog and user and organization data structures.](https://assets.ai.engineer/sites/aiecode2025/sha256/dd744fa285ff6db45bf1d51a3c61379b7676264f9b553ed0463898d72baef268.webp)

Architecture Contract Example 15:47 The adoption API returns a shared milestone catalog and raw user and organization records. The client computes curves, funnel percentages and medians from those records, then fetches individual user details on demand.

![Software factory diagram with added examples of program-design decisions.](https://assets.ai.engineer/sites/aiecode2025/sha256/e4b45b75e654233694502bb38860dace669ab9175b42bf66f919200fbcbdafe5.webp)

Optimizing the lights-on software factory 16:02 Program design adds a step between architecture and agent implementation. The team works out method signatures, call stacks, dependency injection and where to test the code before the agent builds it and opens a pull request.

![A public post describes planning with interfaces and call stacks, above an example call graph.](https://assets.ai.engineer/sites/aiecode2025/sha256/44627dad6b1684e62db4bb34e315f8e5b10364c067946b8175dc0612422076a9.webp)

Planning with call graphs 16:16 Dillon Mulroy adds call graphs to plans that already describe types, interfaces and their boundaries. His example traces an HTTP request through LinkCatalog to storage and redirect services, giving both the developer and the agent a path to follow.

![Vertical slices overlay the horizontal implementation layers, marking stubs, mocks, wiring, migration, business logic, and error handling.](https://assets.ai.engineer/sites/aiecode2025/sha256/f9889fc7ad388ca8eaa53600841afffbfc5e8c959b31bb15fb2bcbe4775d32e7.webp)

Horizontal implementation phases 16:38 The horizontal plan builds 1,200 lines of code one layer at a time, from database to frontend. The green vertical slices show how to wire up parts of several layers with stubs and mocks, then check business logic and error handling as work progresses.

![A checklist of automated and manual verification steps for an onboarding workflow.](https://assets.ai.engineer/sites/aiecode2025/sha256/237e7200a07cea005d1db01ae569f28422d2f2ba0f2d326d2f7a512730e18997.webp)

Validation 16:45 All four automated checks are marked complete. Three manual checks remain open to verify that onboarding updates the right Resend contact fields, connecting a tracker doesn’t restart automation, and only the full path reaches the day-1 branch.

![The slide argues that the problem is too many bad pull requests, rather than too many pull requests.](https://assets.ai.engineer/sites/aiecode2025/sha256/d9cd18928eb18277cdb402abfa854ee68170fce357f88671dfcf7b0879abe160.webp)

Too many bad PRs 17:09 The speaker argues that rework is what overwhelms reviewers. A pull request that matches the agreed plan is easy to read through. Even 20% rework, he says, takes a toll on both the reviewer and the author.

![A pie diagram illustrates speedup from model-assisted planning, coding, review and testing.](https://assets.ai.engineer/sites/aiecode2025/sha256/5ad83e6046dbb2a9df1ead2cdb8e4b96b097fffbcddc739895b246a5ce0d4de5.webp)

Model-assisted planning and alignment 17:31 The speaker credits AI with gathering information faster during planning and writing code faster. Agreeing on the design up front also shortens review and rework, leaving engineers time to read and take responsibility for the code.

![The slide acknowledges discouragement and calls on engineers to solve the constraints.](https://assets.ai.engineer/sites/aiecode2025/sha256/1b883817b64dce66cbf3d7f95440902cad9d2ca80b152d1f3728e6f38a6ac2ae.webp)

Engineering constraints 18:02 Giving up the dream of never reading code again can feel discouraging. Horthy asks engineers to treat what models can and can’t do as design constraints and figure out how to work within them.

![Use loops, solve hard problems and seek leverage.](https://assets.ai.engineer/sites/aiecode2025/sha256/9c343e816b7c65ffbb2d834ff77dfa2de8379cf45f67788f4391719b821e2e9b.webp)

Closing advice 18:10 Horthy recommends using loops where they give engineers leverage on hard problems. The challenge is to find where those loops help given the limits of the model.

![HumanLayer is an AI IDE and collaboration platform, with building blocks for a faster, safer software factory and better quality verifiers.](https://assets.ai.engineer/sites/aiecode2025/sha256/afdaa28f0ce0f52023a28bb42d7fe118d4f2f918f90b30730c56a45a670e8710.webp)

HumanLayer 18:19 Horthy describes HumanLayer as a shared AI development workspace for teams using Claude Code and Codex. He presents better tools for verifying software quality as an upcoming addition.

![A task workspace lists artifacts and sessions beside a task summary.](https://assets.ai.engineer/sites/aiecode2025/sha256/68db079a7099d139366324e2cf8b5bddd7e81f5ca59284c329ecd9840261abed.webp)

HumanLayer task workspace 18:27 One shared task brings together two engineers’ research, design and implementation sessions. Alongside the files, a summary explains how notification deduplication kept a 30-second freshness check from running during audio playback testing.

![A slide seeks design partners and founding engineers and provides a contact address.](https://assets.ai.engineer/sites/aiecode2025/sha256/c8f01954818508764ad05a48d6f2faedeba04dbca806f1f3f6d104e5dd5b1553.webp)

Help build HumanLayer 18:35 HumanLayer invites prospective design partners and founding engineers to contact its founders. Horthy says the engineering roles are in San Francisco.

![Closing slide with links to the slides and HumanLayer, a small-team offer, a message about complex codebases, and a thank-you.](https://assets.ai.engineer/sites/aiecode2025/sha256/de1045c15ce38254ffbc6f152dbe412569c53c2a4a08e5af47155cccfea8f7a7.webp)

Slides and HumanLayer 18:51 Horthy shares the talk slides and invites small teams to try HumanLayer for free. He closes by urging engineers to tackle hard problems in complex codebases and thanking the audience.

![AI Engineer World's Fair title card in white on a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/cc06ec8ae105a14a9b3737c011e459c79726d4f882f13cebc4e6d0d2dc53eb52.webp)

AI Engineer World's Fair 19:11 The AI Engineer World’s Fair end card closes the recording with the conference website.

Read the talk

## Why Software Factories Fail

Coding agents can shorten implementation while leaving maintainability unmeasured. Safer acceleration starts with understanding the training signal, then moving human judgment earlier in the development process.

From a talk by [Dex Horthy](https://ai.engineer/speakers/dex-horthy)

Before you start: Familiarity with pull requests, automated tests, and coding agents will help; the reinforcement-learning workflow is explained as it appears.

At a glance

### Ideas worth remembering

- Skipping code review can move the work into an outage, when an engineer has to relearn months of unfamiliar code while users wait.
- A patch can earn the full test reward despite needless exception handlers or type casts. The maintenance cost may surface months after the training episode ends.
- FrontierCode penalizes agent-written tests that already pass before the fix. Those tests have yet to demonstrate that they catch the original bug.
- Agreeing on types, method signatures and call graphs before implementation lets reviewers check the agreed design instead of renegotiating it in a pull request.

01 [0:47 ↗](https://www.youtube.com/watch?v=Ib5GBkD555M&t=47s)

### When faster coding meets production

What happens when a team stops reading the code its agents produce? [StrongDM’s software factory](https://www.strongdm.com/blog/the-strongdm-software-factory-building-software-with-ai) offers an ambitious example: agents implement and validate software without human code review. Humans still specify intent and constraints, but the surrounding narrative pushes further—spend more tokens, remove the human bottleneck, and ship more.

Production introduces a harder test. Dex Horthy recalls Mario’s warning at AI Engineer Europe that coding-agent mishaps were causing outages at companies that should know how to avoid them. He also cites [Faros AI’s engineering findings](https://www.faros.ai/blog/ai-acceleration-whiplash-takeaways), describing more and longer review comments, more unreviewed merges, and rising incidents and bugs per developer. These are reported warning signs, not proof that coding agents caused every deterioration.

![Slide titled “Production quality is declining,” with red bars and percentage increases for incidents and bugs.](https://ai.engineer/api/talk-essay-media/b476b37548eb931d9487a87aee8423ebc3555522edc80b5c8fcb8b81d6d114e0)

Faros report slide showing increases in production incidents and bugs.

The promise Horthy challenges is 10–100× faster development with high quality and no human code review; it is not a measured result. Better prompts, more loops, and adversarial review bots may improve a workflow, but **a harness cannot by itself repair a missing training objective**. To understand the limit, follow the software factory from its feedback loops into the reward signals used to train coding models, then back into a workflow that preserves human ownership.

[0:47](https://www.youtube.com/watch?v=Ib5GBkD555M&t=47s) [1:06](https://www.youtube.com/watch?v=Ib5GBkD555M&t=66s)

02 [3:37 ↗](https://www.youtube.com/watch?v=Ib5GBkD555M&t=217s)

### The factory already had loops

Horthy traces the term software factory to a 1968 NATO conference, but starts his working model with an ordinary team before widespread AI coding. Engineers, product managers, and leadership decide what should happen. A tracker such as Linear or Jira records that work as a state machine. Someone selects a task and implements it, with automated or manual testing along the way.

A pull request introduces another checkpoint: automated checks, human code review, and sometimes someone pulling down the change to test it. Failures send the work back to implementation. Once deployed, the change reaches users, whose bug reports and feature requests return to the team. Monitoring provides another feedback path, including the incident that wakes an engineer during the night. Production is part of the development loop, not its endpoint.

In Horthy’s baseline, implementation and review can each take hours or days. That makes discovering disagreement during review expensive. Architecture proposals, sprint planning, and team discussion move decisions earlier, reducing the likelihood of rework and the amount of reasoning a reviewer must reconstruct from the finished code. The next wave of factory claims—companies saying agents now produce 75% of their code—changes who implements the work, but does not automatically remove this need for alignment.

![Diagram connecting team roles, implementation, testing, pull requests, production, users, and monitoring, with planning loops and build and review durations.](https://ai.engineer/api/talk-essay-media/7e04c355fb4c01e246b4da3fd75f4cb279d013767d449fb02e828f76f386b73d)

The software factory diagram adds architecture proposals and sprint planning to its feedback loops.

03 [6:01 ↗](https://www.youtube.com/watch?v=Ib5GBkD555M&t=361s)

### Automation moves the bottleneck

Replace the human implementation step with an agent backed by orchestration, a harness, a sandbox, a model, and perhaps computer use. In Horthy’s comparison, agent implementation takes minutes or hours while human review and testing still take hours or days. Agentic code review and regression testing speed up the checking stage, but review can remain the limiting step.

The same factory can accept more inputs automatically. Monitoring can route an incident into a coding task, allowing an engineer to wake up to a proposed fix rather than an untouched alert. User feedback can go straight into the implementation queue. Neither path establishes that the resulting patch is correct: the remaining human work is deciding how much to request and how quickly to review and test the results.

The lights-off proposal, which Horthy introduces with a credit to Dan Shapiro, removes code reading from that remaining work. Investment shifts toward testing, monitoring, rollout controls, and the other systems surrounding implementation. If those safeguards are sufficient, throughput becomes a question of how much work people can ask the agents to do. The maintenance problem appears when those safeguards fail to reveal what the codebase is becoming.

[6:01](https://www.youtube.com/watch?v=Ib5GBkD555M&t=361s) [6:12](https://www.youtube.com/watch?v=Ib5GBkD555M&t=372s)

04 [7:25 ↗](https://www.youtube.com/watch?v=Ib5GBkD555M&t=445s)

### The cost of returning to unread code

The constraints matter. Horthy invokes Addy’s distinction between a small side project and an established enterprise system: advice that works for one may be irrelevant to the other. His concern at [HumanLayer](https://www.humanlayer.com/) is solving hard problems in complex, existing codebases. Such a codebase need not be an old Java application. Horthy suggests that rapidly changing repositories can become difficult for agents after three to six months, an observation from his experience rather than a universal threshold.

HumanLayer tried full lights-off development in July 2025. Horthy describes the eventual recovery problem: an issue resists better prompting, research, and attempts to reproduce it, so a person must investigate code they stopped reading months earlier. While users experience downtime, the engineer has to recover both system behavior and lost familiarity with its implementation. The time saved by skipping review can return as difficult incident work.

**Maintainability means being able to change one part of a system without unexpectedly breaking others.** Horthy connects the problem to Martin Fowler’s shotgun surgery code smell and points toward software-design work such as John Ousterhout’s. His diagnosis is that models do not reliably maintain or improve codebase quality over time without substantial human steering.

Better performance on an isolated bug or a new marketing site does not establish better long-term maintenance. Horthy explicitly acknowledges that he cannot prove his broader quality claim with the available benchmarks. It is an experience-based diagnosis and an evaluation gap: the tests that show agents improving at individual tasks do not yet settle what happens to a repository after sustained autonomous development.

[7:25](https://www.youtube.com/watch?v=Ib5GBkD555M&t=445s) [7:34](https://www.youtube.com/watch?v=Ib5GBkD555M&t=454s)

05 [10:13 ↗](https://www.youtube.com/watch?v=Ib5GBkD555M&t=613s)

### Why training in the harness matters

Consider Claude Code’s rise. Horthy cites $4 billion and, tentatively, $9 billion in revenue within a year, without specifying an accounting basis. Those figures serve as a growth anecdote, not a verified business comparison. His technical question is more useful: why did this agent stand out when Aider and Codebuff already offered tools for reading, writing, editing, searching with `grep`, and running `bash`?

Horthy attributes the difference to training a model against the same harness distributed to users. In his account, Claude Code marked the first such integration by a model lab. The advantage is not merely having the right tool names; training can make the model better at choosing and sequencing those tools in an agentic loop. He cites an OpenAI talk arguing that a harness builder unable to update model weights through reinforcement learning is disadvantaged relative to a builder controlling both the model and its environment.

Using slides credited to Calvin French-Owen, Horthy reduces each agent step to its essential interface: the context window enters the model, and the next action emerges. The harness controls the environment and what comes back into context. Training changes which actions the model is likely to choose. That distinction makes the reward attached to a successful coding attempt consequential.

[10:13](https://www.youtube.com/watch?v=Ib5GBkD555M&t=613s) [10:24](https://www.youtube.com/watch?v=Ib5GBkD555M&t=624s)

06 [11:21 ↗](https://www.youtube.com/watch?v=Ib5GBkD555M&t=681s)

### What passing tests teaches

A simplified coding-agent reinforcement-learning loop generates multiple attempts at the same problem, records their traces, and scores the results. Weight updates make rewarded behavior more likely and unsuccessful behavior less likely. Horthy introduces [SWE-bench Multilingual](https://swe-agent-bench.github.io/multilingual.html) as an example of this task shape. He characterizes its tasks as roughly 15-minute problems with binary rewards for fixing the issue without regressions, mentioning repository work such as Redis, jq, and Django.

The worked example is a Ruby issue in fastlane: a missing `nil` check causes a failure and stack trace. Horthy walks through the following evaluation procedure:

1. Check out the base commit from before the historical human fix.
2. Keep both the reference solution and the behavioral test patch hidden from the model.
3. Let the agent attempt the fix and save its patch.
4. Undo the agent’s edits to test files, preventing it from obtaining success by weakening or commenting out tests.
5. Apply the held-out test patch and run both the existing and new tests.
6. Award the reward only if both sets pass.

The reference solution and the held-out tests have different roles: the agent proposes the implementation, while the evaluator checks behavior using tests the agent did not control.

**This reward procedure measures passing behavior, not the future cost of changing the implementation.** A patch can satisfy the tests without receiving any penalty for poor program design or eroded maintainability. Horthy’s examples are unnecessary exception handlers and expedient type casts, with the latter credited to Vaibhav. These shortcuts illustrate the gap between making a test green and making the system easier to work in.

[11:21](https://www.youtube.com/watch?v=Ib5GBkD555M&t=681s) [11:33](https://www.youtube.com/watch?v=Ib5GBkD555M&t=693s)

07 [13:11 ↗](https://www.youtube.com/watch?v=Ib5GBkD555M&t=791s)

### Architecture sends its bill later

An execution failure can appear during the coding episode. Bad architecture may impose its largest costs months or years later, when another change exposes tangled dependencies or forces widespread edits. Horthy describes verifying maintainability as far harder than checking whether code runs and tests pass. The difficulty is also one of credit assignment: how should a later maintenance failure alter the reward for a particular earlier coding decision?

![Timeline with a training episode and passing tests at left, connected by a dotted line to “REAL COST” and “MONTHS LATER” at right.](https://ai.engineer/api/talk-essay-media/11ef73fc63f871097779ea02aeb15a0596e67db9fc8e4ad53b649807d417b78d)

A short training episode is separated from architectural costs discovered months later.

Longer and richer evaluations begin to address this gap. Benchmarks and training verifiers must use separate datasets, as Horthy acknowledges; their similar task structures nevertheless help explain what kinds of behavior can be evaluated. His examples progress from longer tasks to more demanding acceptance criteria.

| Evaluation | What it adds in Horthy’s account |
| --- | --- |
| [SWE-Marathon](https://arxiv.org/abs/2606.07682), from Abundant AI | Very long tasks and richer reward channels |
| [DeepSWE](https://deepswe.datacurve.ai/), from Datacurve | Large, original tasks in open-source repositories |
| [FrontierCode](https://cognition.com/blog/frontier-code), from Cognition | Multi-PR tasks, test checks, and quality judgments |

Horthy describes SWE-Marathon through roughly 400-hour tasks and an Excel-feature-cloning example; these are his characterizations of its scope. DeepSWE’s tasks are written afresh rather than taken from completed historical changes. That originality addresses one route to contamination, although it does not independently establish what every model has seen during training.

FrontierCode adds a particularly useful check: agent-written tests should fail against the pre-patch code. Otherwise, the tests have not demonstrated that they detect the behavior the patch is meant to repair. A judge model also assesses adherence to code-quality rules. Horthy remains skeptical that model judgments alone can resolve the maintenance problem: review agents and extra tokens can raise the floor, but their ceiling still depends on what models can learn from the available training signals.

[13:11](https://www.youtube.com/watch?v=Ib5GBkD555M&t=791s) [13:29](https://www.youtube.com/watch?v=Ib5GBkD555M&t=809s)

08 [14:48 ↗](https://www.youtube.com/watch?v=Ib5GBkD555M&t=888s)

### Turn review back on, then move decisions earlier

Future models may overcome these limitations. For current work, Horthy’s response is to restore human code review and make it less expensive through earlier planning. The objective is not to abandon automation: use AI to prepare the decisions that would otherwise surface as objections to a completed patch.

Start with **product review**. Establish the problem, the desired behavior, and any mockups needed to make that behavior concrete. Horthy shows a recent feature mockup as an example of this level of discussion. Small changes can still go directly to the agent; the workflow does not require a large design exercise for every edit.

Next, review **system architecture**: component contracts, data models, constraints, and how the systems fit together. An architecture document creates a shared high-level picture before implementation. But agreeing on that picture does not settle all the design decisions the agent will face inside the program.

[14:48](https://www.youtube.com/watch?v=Ib5GBkD555M&t=888s) [15:01](https://www.youtube.com/watch?v=Ib5GBkD555M&t=901s)

09 [15:59 ↗](https://www.youtube.com/watch?v=Ib5GBkD555M&t=959s)

### Design the program before slicing the implementation

**Program design** fills the gap between architecture and code. Inspect the types, method signatures, program layout, call stacks, and interactions that will realize the architecture. Horthy emphasizes that getting the high-level architecture right is not enough to leave all remaining choices to the model. He cites Dylan Mulroy’s use of call graphs in planning as a concrete way to examine those interactions.

Then plan **vertical slices**: the implementation order, coordination across repositories, and checks between phases. The plan should explain how the work will progress across the system and how each stage will be tested. Horthy contrasts this with the horizontal plans models often produce, referring to his AI Engineer Miami talk for the fuller treatment. In this recording, the examples focus on documents that make the tests and intermediate steps explicit.

Horthy’s practical estimate is that 30 minutes of planning and alignment can save hours of review, not a controlled measurement of the workflow. The mechanism is straightforward: resolve consequential choices while they are still cheap to change, so reviewing the implementation becomes checking agreed decisions rather than discovering and debating them for the first time. That makes reading every line more feasible.

[15:59](https://www.youtube.com/watch?v=Ib5GBkD555M&t=959s) [16:09](https://www.youtube.com/watch?v=Ib5GBkD555M&t=969s)

10 [17:01 ↗](https://www.youtube.com/watch?v=Ib5GBkD555M&t=1021s)

### Review overload is also a rework problem

A queue of pull requests is not just a volume problem. A well-aligned PR lets the reviewer recognize the decisions already discussed and verify their implementation. A misaligned one forces both reviewer and author back into design work. Horthy uses a PR needing 20% rework as an illustrative case of substantial intellectual and emotional burden, not a measured average. Even a mostly usable patch can be expensive if the remaining changes require difficult negotiation and reconstruction.

AI-assisted planning can shorten alignment by gathering the relevant information. Prior agreement can shorten review, and agents can shorten implementation. These gains reinforce one another when the stages fit together: humans still read the changes and own the code, but they spend less time repairing avoidable misunderstandings after implementation.

[17:01](https://www.youtube.com/watch?v=Ib5GBkD555M&t=1021s) [17:15](https://www.youtube.com/watch?v=Ib5GBkD555M&t=1035s)

11 [17:54 ↗](https://www.youtube.com/watch?v=Ib5GBkD555M&t=1074s)

### Build within the constraints

The engineering task remains to solve problems under the constraints that actually exist. Models are strong at some parts of development and weak at others. Horthy’s closing advice is to use loops where they help, seek ways to multiply engineering effort, and keep tackling difficult problems without assuming that automation has removed the need for judgment.

He presents HumanLayer as an AI IDE and collaboration platform supplying building blocks for this kind of software factory. Its shared workspace is compared to Figma for Claude Code and Codex, with workflows intended to support the planning and review process described here. Better software-quality verifiers are presented as forthcoming, not as a demonstrated solution already in place.

![Slide headed “HumanLayer is,” followed by three statements about collaboration, a faster and safer software factory, and software quality verifiers.](https://ai.engineer/api/talk-essay-media/71bc32ea8fe3bf5d1dd41b369823b34f39ed959b80c24638874e20aeb5a5ee23)

HumanLayer’s slide describes an AI IDE and collaboration platform, software factory building blocks, and better software quality verifiers.

At the close, Horthy invites design partners and founding engineers in San Francisco, says the slides are available, and describes HumanLayer as free for small teams at the time of the talk. The proposed direction is collaborative, model-assisted engineering: make hard changes in complex codebases while retaining enough understanding to maintain what gets shipped.

[17:54](https://www.youtube.com/watch?v=Ib5GBkD555M&t=1074s) [18:06](https://www.youtube.com/watch?v=Ib5GBkD555M&t=1086s)

### Resources

#### From the talk

- [StrongDM's software factory](https://www.strongdm.com/blog/the-strongdm-software-factory-building-software-with-ai) Article [1:06](https://www.youtube.com/watch?v=Ib5GBkD555M&t=66s)
	StrongDM describes its approach to agent implementation, scenario validation, and replacing human code review.
- [Faros AI's 2026 engineering findings](https://www.faros.ai/blog/ai-acceleration-whiplash-takeaways) Article [1:37](https://www.youtube.com/watch?v=Ib5GBkD555M&t=97s)
	A telemetry-based summary of throughput, review burden, bugs, and production incidents across AI-adoption periods.
- [SWE-bench Multilingual](https://swe-agent-bench.github.io/multilingual.html) Article [11:41](https://www.youtube.com/watch?v=Ib5GBkD555M&t=701s)
	Introduction to a benchmark of software issue-resolution tasks across nine programming languages.
- [SWE-Marathon](https://arxiv.org/abs/2606.07682) Paper [13:53](https://www.youtube.com/watch?v=Ib5GBkD555M&t=833s) 2026-06-05
	A benchmark of 20 long-horizon technical tasks with human reference solutions and multilayer verification.
- [DeepSWE](https://deepswe.datacurve.ai/) Documentation [14:04](https://www.youtube.com/watch?v=Ib5GBkD555M&t=844s)
	Datacurve's benchmark of original engineering tasks, with task examples, methodology, and a live leaderboard.
- [Introducing FrontierCode](https://cognition.com/blog/frontier-code) Article [14:16](https://www.youtube.com/watch?v=Ib5GBkD555M&t=856s)
	Cognition explains evaluation of code mergeability through tests, scope constraints, and quality rubrics.
- [HumanLayer](https://www.humanlayer.com/) Demo [18:43](https://www.youtube.com/watch?v=Ib5GBkD555M&t=1123s)
	An AI coding workspace for collaborative research, design, planning, and implementation.

#### Further reading

- [Skill Issue: Harness Engineering for Coding Agents](https://www.humanlayer.com/blog/skill-issue-harness-engineering-for-coding-agents) Article
	HumanLayer's discussion of harness configuration and practical coding-agent workflows.

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=Ib5GBkD555M&t=0s) [upbeat music]

[0:25](https://www.youtube.com/watch?v=Ib5GBkD555M&t=25s) What's up, everybody? How we doing? [audience cheering] Guys, give it up for all the great speakers today so far. [audience applauding]

[0:33](https://www.youtube.com/watch?v=Ib5GBkD555M&t=33s) Um, all right. This is, uh, Harness Engineering is Not Enough and Why Software Factories Fail. And we're gonna click maybe. Ooh.

[0:47](https://www.youtube.com/watch?v=Ib5GBkD555M&t=47s) Oh, that's way too many slides. Hold on, guys. Okay. Um, so we're all racing to put AI coding into production, and, uh, there's been lots been said about loop engineering, and, uh, we should probably write more loops, and, uh, yeah, I don't know, I guess we're doing loops now. [laughing]

[1:06](https://www.youtube.com/watch?v=Ib5GBkD555M&t=66s) Uh, StrongDM built a lights-off software factory where nobody even reads the code, and the prevailing narrative is we should just spend more tokens. You are the bottleneck. The models are good enough.

[1:18](https://www.youtube.com/watch?v=Ib5GBkD555M&t=78s) Code is free. Just ship more stuff. But at the same time, we are starting to see the cracks. Our friend, uh, Mario at AI Engineer Europe begged us to slow down because companies that should not be having outages because of coding agents are having outages due to coding agent mishaps.

[1:37](https://www.youtube.com/watch?v=Ib5GBkD555M&t=97s) Um, codebases are falling apart faster than they ever have before. And our friends at Faros AI actually even did a report since we all picked up all these AI coding tools in January, maybe February.

[1:48](https://www.youtube.com/watch?v=Ib5GBkD555M&t=108s) Um, pull request, code review quality is way down. We're having more comments, longer comments, and tons of PRs being merged without any review at all. Incidents are way up, bugs per developer are way up, and, uh, many people will tell you that you're holding it wrong.

[2:04](https://www.youtube.com/watch?v=Ib5GBkD555M&t=124s) That's the only reason. You're not. Well, maybe you are- [laughing] ... but that's not the point. Um, I've spoken a lot about how to hold it better when it comes to working with AI.

[2:15](https://www.youtube.com/watch?v=Ib5GBkD555M&t=135s) Uh, probably a million views on YouTube at this point across a bunch of different talks. Um, and the basic thing is, like, as engineers, we've been told that if token maxing isn't working, then it's a skill issue.

[2:27](https://www.youtube.com/watch?v=Ib5GBkD555M&t=147s) You just need to spend more tokens. Uh, let go of reading the code. That with enough harness engineering, if we maybe sprinkle some magic words, adversarial review, on enough of our, uh, PR bots, that we can get the best of both worlds.

[2:42](https://www.youtube.com/watch?v=Ib5GBkD555M&t=162s) Ten to a hundred x faster, high quality, and nobody has to do that thing we all hate called code review. Uh, I'm here to convince you today that this is in fact not a skill issue, that no amount of harness engineering or loops maxing can solve what is fundamentally a model training issue.

[3:00](https://www.youtube.com/watch?v=Ib5GBkD555M&t=180s) That's why we say the harness is not enough. Um, and to understand this, we kind of have to grapple and dig into how coding models are trained. I'm gonna talk about what I think the shortcomings are with some of the current benchmarks and what better ones might look like, and we'll talk about how to move faster safely

[3:16](https://www.youtube.com/watch?v=Ib5GBkD555M&t=196s) in the meantime. Um, it's gonna sound like a rant, uh, but there is hope here. Uh, I'm gonna talk about our journey and a bunch of the landmines we've hit, uh, building in this world, a bunch of exciting new techniques that we've been working with, uh, a lot of our users and customers to de- develop, and I

[3:29](https://www.youtube.com/watch?v=Ib5GBkD555M&t=209s) think how we all as a community get to the next chapter of agentic engineering after whatever this thing that we're in. Um, so we use a lot of words here.

[3:37](https://www.youtube.com/watch?v=Ib5GBkD555M&t=217s) I'm gonna zoom out a little bit. I wanna give you kind of like a brief history of the software factory. Um, and there's actually... I don't-- I, I, I just learned this last week.

[3:44](https://www.youtube.com/watch?v=Ib5GBkD555M&t=224s) Uh, it was-- the term software factory was defined at a NATO conference in nineteen sixty-eight. Uh, we're gonna start around twenty twenty-two, like right before AI started coming around.

[3:53](https://www.youtube.com/watch?v=Ib5GBkD555M&t=233s) Um, and basically in a typical twenty twenty-two software factory, you will have some people building stuff. You'll have engineers, you'll have PMs, maybe you have some sort of leadership team that is driving the vision here, and they all decide that stuff needs to get done.

[4:07](https://www.youtube.com/watch?v=Ib5GBkD555M&t=247s) And so you put it in a Tracker, a Linear, a Jira, a Beads, some sort of state machine that tracks what needs to be done, and then someone goes and grabs something off of there, and they build the thing.

[4:17](https://www.youtube.com/watch?v=Ib5GBkD555M&t=257s) And there may be some automated testing in that process, maybe some ma- manual testing in that process. At a certain point, we make this pull request thing. Says, "Okay, cool, we gotta run a bunch of checks, automated stuff.

[4:27](https://www.youtube.com/watch?v=Ib5GBkD555M&t=267s) A human's gonna review the change and review the code, and perhaps we might even have, uh, a human pull it down and test it somehow." And if anything goes wrong here, we loop back to someone builds the thing, uh, and eventually we're ready for prod.

[4:39](https://www.youtube.com/watch?v=Ib5GBkD555M&t=279s) And so we ship it to production, and once it's in prod, it makes contact with our users. And users do, uh, a thing that, uh, we all love. Uh, users love to complain.

[4:51](https://www.youtube.com/watch?v=Ib5GBkD555M&t=291s) I, I love our users. Uh, but yeah, they're gonna ask for things, they're gonna find bugs, they're gonna file feature requests, uh, and that goes back to your team.

[4:58](https://www.youtube.com/watch?v=Ib5GBkD555M&t=298s) You might also add monitoring. And so, uh, you know, what do we want more than anything else? We wanna wake up engineers at three in the morning when something breaks, so they can get dragged out of bed to try to go fix it.

[5:08](https://www.youtube.com/watch?v=Ib5GBkD555M&t=308s) Uh, and we go on and on in this loop, uh, and we ship a bunch of code. Um, and one thing that we noticed here is that, uh, teams figured this out decades ago, is that this someone builds the thing step is usually going to take hours or days in most cases.

[5:24](https://www.youtube.com/watch?v=Ib5GBkD555M&t=324s) And the review part will also take hours or days for large things. And so teams started doing these upfront planning, architecture proposals, sprint planning, and they would collaborate this o- on, on these things as a team, uh, with the hopes that we might decrease the percent chance that something would need to be reworked, that we would be

[5:41](https://www.youtube.com/watch?v=Ib5GBkD555M&t=341s) able to re- reduce the time spent in reviewing every line of code because we aligned on everything ahead of time. This brings us to the agentic software factory. Uh, every company and their mother is talking about how they built a coding agent factory that ships seventy-five percent of their code now.

[5:59](https://www.youtube.com/watch?v=Ib5GBkD555M&t=359s) Uh, literally everybody.

[6:01](https://www.youtube.com/watch?v=Ib5GBkD555M&t=361s) Uh, and so if we look at the software factory from 2022, uh, we just replace someone builds the thing with an agent builds the thing, and we have an orchestration and a harness and a sandbox and a model and computer use, and I'm not gonna get into, like, the details of that.

[6:12](https://www.youtube.com/watch?v=Ib5GBkD555M&t=372s) You can watch 100 talks about that this week, I'm sure. Um, but now the building part takes minutes or hours, but this human part still takes hours or days if you're gonna review the code and you're gonna test the changes.

[6:23](https://www.youtube.com/watch?v=Ib5GBkD555M&t=383s) And so we bring in agentic code review, and we bring in agentic regression testing, uh, and it makes this part faster, but it's probably still the bottleneck. But we can do more loops here.

[6:32](https://www.youtube.com/watch?v=Ib5GBkD555M&t=392s) Why not? Let's do some more loops. So we can route all incidents straight into the factory. Why does someone need to get woken up, uh, and try to fix it when they could just wake up to a pull request and, uh, maybe that fixes the issue for you?

[6:43](https://www.youtube.com/watch?v=Ib5GBkD555M&t=403s) You can take all the user feedback and just stick it straight into the factory so that, uh, people ask for stuff and it gets built. And now your only job is how much things can you stuff into the queue of stuff to do, and how fast can you review and test the changes?

[6:58](https://www.youtube.com/watch?v=Ib5GBkD555M&t=418s) Which brings us, of course, to I'm sure you know, the lights-off software factory, where basically Dan Shapiro coined this, is we no longer read the code. We say, "You know what?

[7:06](https://www.youtube.com/watch?v=Ib5GBkD555M&t=426s) This is going great. That code review thing, no thanks. We're just not gonna do that anymore." Uh, and we invest into all these other parts of the system, your, your testing, your monitoring, your rollout, everything else.

[7:17](https://www.youtube.com/watch?v=Ib5GBkD555M&t=437s) We just write more code and build those systems better, and now our job really is just how m- how much stuff can we ask the agent to build?

[7:25](https://www.youtube.com/watch?v=Ib5GBkD555M&t=445s) I am going to posit that this does not work, uh, and this is why software factories fail. Um, as, as an aside, what I'm going to say has nothing to do with vibe coding.

[7:34](https://www.youtube.com/watch?v=Ib5GBkD555M&t=454s) So Addy had this, uh, great post. I'm gonna just go literally take his quote verbatim, "A developer vibe coding a side project a dozen people will ever run, and a team keeping a 10-year-old enterprise system alive for another quarter share almost no constraints worth naming.

[7:50](https://www.youtube.com/watch?v=Ib5GBkD555M&t=470s) And most of what you hear on the internet is one of these groups of people telling the other group of people how to live their lives."

[7:56](https://www.youtube.com/watch?v=Ib5GBkD555M&t=476s) So if you love vibe coding, please go on. Um, at HumanLayer, what we care about is how do we help people solve hard problems in complex codebases? Um, we use the word brownfield a lot, which historically has meant, like, some 10-year-old Java thing.

[8:10](https://www.youtube.com/watch?v=Ib5GBkD555M&t=490s) I actually think agents really start to struggle after maybe three to six months, especially with the pace at which we can ship now. Um, you can ask me how I know this, and I will tell you that it is because in July 2025, we tried this.

[8:22](https://www.youtube.com/watch?v=Ib5GBkD555M&t=502s) We went full lights off and, uh, if you have tried this seriously for a number of months, you probably found at least one issue that the agent couldn't solve.

[8:31](https://www.youtube.com/watch?v=Ib5GBkD555M&t=511s) Even with your most advanced prompting, you do research, you do reproductions, you just-- you have to go and dig into that codebase that you stopped reading three months ago to try to figure out what's broken.

[8:42](https://www.youtube.com/watch?v=Ib5GBkD555M&t=522s) And in the meantime, your site was down, your users were pissed, and you were-- if you were like me, you were probably miserable reading all this slop code that you let s- s- slip into your system.

[8:51](https://www.youtube.com/watch?v=Ib5GBkD555M&t=531s) And what I wanna get to is basically models have a shortcoming. Um, they can't maintain and improve codebase quality over time, not without a, a decent amount of human steering.

[9:01](https://www.youtube.com/watch?v=Ib5GBkD555M&t=541s) Um, and when I say maintainability, I'm basically talking about issues like it becomes really, really hard to make a change in one part of the codebase without breaking other parts of the codebase.

[9:10](https://www.youtube.com/watch?v=Ib5GBkD555M&t=550s) This is Martin Fowler's shotgun surgery textbook code smell. Um, I'm not gonna say much more about maintainability. There's a bunch of books that you can go read about it.

[9:17](https://www.youtube.com/watch?v=Ib5GBkD555M&t=557s) In fact, John Ousterhout is actually here speaking this week, so you can go ask him in person about the philosophy of software design if you want to. Um, but it brings us to this question of, like, why can't models do software maintainability?

[9:28](https://www.youtube.com/watch?v=Ib5GBkD555M&t=568s) Um, and you may also be saying, "But Dex, you know, surely the models have gotten much better since then." Um, they've gotten better in some ways, but they're still about the same in others.

[9:37](https://www.youtube.com/watch?v=Ib5GBkD555M&t=577s) Um, if you wanna solve one-off problems or vibe code a new mar- marketing site, yes, they got way better since 2025 and 2024. But as far as improving codebase quality, I think, uh, they have not gotten much better.

[9:49](https://www.youtube.com/watch?v=Ib5GBkD555M&t=589s) Now, I cannot prove this because there are no good benchmarks for a model's ability to maintain codebase quality, and I'll get into, like, where we're going with that. Um, but if you've worked with coding agents for a while, a lot of people are posting about this, it's just like you probably have this vibe that they, they generally

[10:04](https://www.youtube.com/watch?v=Ib5GBkD555M&t=604s) make things worse over time and make the codebase harder to work in. And to figure out why this happens, I wanna zoom out to the first great coding agent.

[10:13](https://www.youtube.com/watch?v=Ib5GBkD555M&t=613s) Why did Claude Code go from nothing to four billion, and I think now they're at nine billion in revenue in under a year? 'Cause there were great CLI agents before Claude Code.

[10:24](https://www.youtube.com/watch?v=Ib5GBkD555M&t=624s) You had Aider, you had Codebuff. There was a bunch of tools in this category. They had all the same tools, read, write, edit, grep, bash. Um, so what was the difference?

[10:31](https://www.youtube.com/watch?v=Ib5GBkD555M&t=631s) The difference was, was that the-- this was the first time that a model lab trained a model against the harness that they were gonna distribute it to users in.

[10:40](https://www.youtube.com/watch?v=Ib5GBkD555M&t=640s) Um, and it got really, really good at-- this is just some of the tools, but it got really, really good at calling these sorts of tools in an agentic loop.

[10:47](https://www.youtube.com/watch?v=Ib5GBkD555M&t=647s) In fact, the OpenAI team did a talk in November about basically if you are a, uh, harness builder and you don't own the model weights and you can't RL the model in your harness, you will always be at a disadvantage compared to somebody who owns both the model and the harness.

[11:05](https://www.youtube.com/watch?v=Ib5GBkD555M&t=665s) Um, and I'm gonna cite a couple slides from my buddy Calvin French-Owen, who was a MTS on Codex during the initial launch. Um, but LLMs are just next-token predictors.

[11:13](https://www.youtube.com/watch?v=Ib5GBkD555M&t=673s) Uh, this is a slide from over a year ago where basically as you're doing your agentic loop, context window goes in, next step comes out. And, uh, we're gonna try to do this.

[11:21](https://www.youtube.com/watch?v=Ib5GBkD555M&t=681s) I haven't actually timed this, but we're gonna see if we can do coding agent reinforcement learning in 60 seconds. So what we're gonna do if we wanna train a model to get better at tool calling, better at solving software problems, we're gonna generate a bunch of-- we're gonna give it a problem, and we're gonna generate a bunch

[11:33](https://www.youtube.com/watch?v=Ib5GBkD555M&t=693s) of traces. Try to solve the problem a bunch of different times. We're gonna score them all on correctness and did the test pass and all this stuff. Uh, and then we're gonna reinforce.

[11:41](https://www.youtube.com/watch?v=Ib5GBkD555M&t=701s) We're gonna make the bad behavior less likely, and we're gonna update the weights to make the good behavior more likely. Um, this, one of the classic ones here is SWE-bench Multilingual.

[11:50](https://www.youtube.com/watch?v=Ib5GBkD555M&t=710s) Uh, they're about 15-minute tasks. They're from open source repos like Redis, jq, and Django and all this stuff, and they have binary one or zero rewards on did you fix the problem you were trying to fix, and did you do it without breaking anything else?

[12:03](https://www.youtube.com/watch?v=Ib5GBkD555M&t=723s) Um, and we look at actually a real problem from one of these benchmarks. This is fastlane, which is a Ruby project. Um, basically there was some issue where we weren't checking for nil, and we have a stack trace blow up because you have a null pointer exception.

[12:13](https://www.youtube.com/watch?v=Ib5GBkD555M&t=733s) And in this, um, in this benchmark, you have a base commit that we're gonna check out before the issue was solved by a human in the past. We're gonna give it a test patch that says, "Here's what the behavior should be afterwards."

[12:25](https://www.youtube.com/watch?v=Ib5GBkD555M&t=745s) We have a golden patch. Both these are hidden from the model. Uh, and so we have the agent go try to solve the problem. We store its patch. We undo all the changes it made to any test files, 'cause I'm sure you've seen models comment out tests just to get things working.

[12:38](https://www.youtube.com/watch?v=Ib5GBkD555M&t=758s) And then, um, we're going to apply our golden test patch, uh, and then we're gonna run the test. Old test and did the new test pass, and if they both pass, then, uh, then we get the reward.

[12:48](https://www.youtube.com/watch?v=Ib5GBkD555M&t=768s) Otherwise we don't. Um, and so models are trained to get the test to pass. There's no way in this system that we can penalize it for poor program design or for eroding the maintainability of our systems.

[12:57](https://www.youtube.com/watch?v=Ib5GBkD555M&t=777s) That's why we get things like this, try-catches around things that probably don't need a try-catch, or things like this. I think Vaibhav gave us this example earlier of casting things to other things just so the model can just, just, it just wants to get the test to pass.

[13:11](https://www.youtube.com/watch?v=Ib5GBkD555M&t=791s) Um, and so if you can't verify the, uh, maintainability of the code, it gets way harder to train on this stuff. Um, so you remember this picture. Verifying code quality and maintainability is orders of magnitude harder than the code runs and the test pass because the cost function of bad architecture is measured in months and years.

[13:29](https://www.youtube.com/watch?v=Ib5GBkD555M&t=809s) If you have a coding episode and then you only find out months later that like, oof, somebody vibed this a little bit too hard, it's really hard to propagate that reward signal back across the gap.

[13:39](https://www.youtube.com/watch?v=Ib5GBkD555M&t=819s) And now the frontier is getting better slowly, and since I know someone's gonna be in the YouTube comments about this, yes, I know benchmarks and verifiers are different and they actually have to be separate data sets, but they're shaped the same and the, the structure of these benchmarks is directionally correct, so we're gonna look at these as

[13:53](https://www.youtube.com/watch?v=Ib5GBkD555M&t=833s) like, what is the future of evaluating code maintainability? Um, there's a really cool one called SWE-Marathon from Abundant AI where they do like four hundred hour tasks of like clone all of Microsoft Excel, every single feature.

[14:04](https://www.youtube.com/watch?v=Ib5GBkD555M&t=844s) Uh, and they have some sophisticated reward channel stuff. Uh, DeepSWE from Datacurve is also like large tasks on OSS repos that are not actually in the training set 'cause they were never actually built in the real world.

[14:16](https://www.youtube.com/watch?v=Ib5GBkD555M&t=856s) Uh, and then you have Frontier Code from Cognition, um, which is multi-PR tasks. They do interesting things like, hey, if the model writes tests that don't fail on the pre-patch code, then it gets penalized.

[14:26](https://www.youtube.com/watch?v=Ib5GBkD555M&t=866s) And then we have a judge model that says, "Okay, uh, did this follow all of our code quality rules?" Um, so we're getting better, but I think models judging quality can only go so far.

[14:34](https://www.youtube.com/watch?v=Ib5GBkD555M&t=874s) Uh, 'cause if the new model-- if the model knew what good code looks like, it would probably write it in the first place. Uh, and review agents and throwing more tokens at the problem, it can raise the floor, um, but we're still constrained by what we can teach during RL.

[14:48](https://www.youtube.com/watch?v=Ib5GBkD555M&t=888s) Um, and so I will, I will posit that for now we're stuck reading the code, uh, but we can still move pretty fast. And of course, there's a world where this is solved, uh, in the future, and if you wanna just keep YOLOing prompts until you get to GPT-7 and you don't have to think about this, by

[15:01](https://www.youtube.com/watch?v=Ib5GBkD555M&t=901s) all means, please. Uh, but bitter lesson be damned, we've got some problems to solve, so let's engineer our way out of this. Um, so turning the lights back on, we're gonna put the code review back.

[15:11](https://www.youtube.com/watch?v=Ib5GBkD555M&t=911s) Uh, we're gonna embrace this approach of like how do we plan up front to reduce the chance that we have a long or a difficult review process. We're gonna find leverage.

[15:19](https://www.youtube.com/watch?v=Ib5GBkD555M&t=919s) We're gonna use AI to help with this. Um, the first thing we're gonna do is we're gonna do some sort of product review, understanding what problem we're solving, what's the desired behavior, maybe looking at mock-ups.

[15:28](https://www.youtube.com/watch?v=Ib5GBkD555M&t=928s) Here's a product review I was working on yesterday with a mock-up of a new feature. Um, once we have our product review, we're gonna... And by the way, we don't-- small stuff still just goes straight to the agent.

[15:37](https://www.youtube.com/watch?v=Ib5GBkD555M&t=937s) Um, but once we have the product review, we're gonna also do architecture, system architecture. A lot of people have been doing this for a while, component contracts, data models, constraints.

[15:45](https://www.youtube.com/watch?v=Ib5GBkD555M&t=945s) Um, this is an example of a doc that we build to understand how these systems are gonna fit together and what's like the high-level picture of it. From there, we do something, uh, that I think is really under-emphasized in, uh, agentic coding these days, which is program design.

[15:59](https://www.youtube.com/watch?v=Ib5GBkD555M&t=959s) I think people assume that once you get the architecture right, the model can just cook. Um, but we're all-- I-- we often look into the types and the method signatures, the program layout, and the call stacks.

[16:09](https://www.youtube.com/watch?v=Ib5GBkD555M&t=969s) And so here are some examples. I don't think you'll be able to read this one, but this is like the level of abstraction we're at, is how are we actually gonna lay this stuff out and how are these systems gonna interact?

[16:17](https://www.youtube.com/watch?v=Ib5GBkD555M&t=977s) Uh, Dylan Mulroy from Cloudflare talks a lot about how he's using these call graphs as part of his planning process. I think this is exactly right. Um, and then once we've done the proto- program design, we can do this thing called vertical slices, um, which is the order of implementation, multi-repo coordination, how are we gonna build this

[16:33](https://www.youtube.com/watch?v=Ib5GBkD555M&t=993s) across our entire system, and how are we gonna check it along the way? I've talked a little bit about how models have horizontal plans. I won't go too deep into it.

[16:40](https://www.youtube.com/watch?v=Ib5GBkD555M&t=1000s) If you want to learn more about this, you can go watch our talk from AI Engineer Miami. Um, couple shots of a doc like this going through the tests and the steps in between each phase.

[16:49](https://www.youtube.com/watch?v=Ib5GBkD555M&t=1009s) Um, the main idea here is thirty minutes over here in pre-planning and alignment can save you hours in review. And so it's actually feasible to still read every line of code.

[17:01](https://www.youtube.com/watch?v=Ib5GBkD555M&t=1021s) Um, we'll skip this part. Uh, basically the, the summary here is like you don't have too many PRs. If you're drowning in PRs, you actually have too many bad PRs, um, because a good PR is a joy to, to review.

[17:15](https://www.youtube.com/watch?v=Ib5GBkD555M&t=1035s) It's, it's-- you're just reading through it like, "Yep, this is great. This is what we discussed. This is what we talked about." Um, but even if a PR needs twenty percent rework, which is generous for a lot of AI, AI vibe coded slop, um, it's an em- it's an emotional and intellectual burden on both the reviewer and

[17:31](https://www.youtube.com/watch?v=Ib5GBkD555M&t=1051s) the submitter. Um, and so if you use model-assisted planning and alignment, your alignment is shorter 'cause you used AI to get all the information at once, your code review is faster because you aligned up front, and your coding is faster 'cause AI did it.

[17:44](https://www.youtube.com/watch?v=Ib5GBkD555M&t=1064s) And so you're now you're actually really moving faster, but you're still reading everything and you're still owning the code. So closing advice, um, it's easy to hear all this and be a little bummed out.

[17:54](https://www.youtube.com/watch?v=Ib5GBkD555M&t=1074s) Uh, I really like the world where we just YOLO everything and we can just like not have to ever read code ever again. But, uh, we're engineers, and these are just constraints, and models are good at certain things, and they're not good at other things.

[18:06](https://www.youtube.com/watch?v=Ib5GBkD555M&t=1086s) And so go figure out how to solve problems given a set of constraints. Uh, use loops. They're great. Go solve hard problems. Seek leverage. Um, if you want help with this, um, we're building HumanLayer.

[18:17](https://www.youtube.com/watch?v=Ib5GBkD555M&t=1097s) HumanLayer is an AI IDE and collaboration platform. It's building blocks for your software factory, um, and soon to be better vi-verifiers for software quality. Um, we've got sort of a Figma for Claude Code and Codex style collaborative workspace.

[18:31](https://www.youtube.com/watch?v=Ib5GBkD555M&t=1111s) It walks you through the workflows for doing this sort of work. And, uh, we are talking to design partners. We are hiring founding engineers here in San Francisco. And, uh, these slides are live.

[18:43](https://www.youtube.com/watch?v=Ib5GBkD555M&t=1123s) You can go get them right now. You can try HumanLayer at humanlayer.com. Uh, it's free for small teams. Go solve hard problems and complex codebases. Thank you all for your energy. [audience applauding] [upbeat music]
