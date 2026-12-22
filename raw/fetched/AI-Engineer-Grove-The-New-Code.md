---
title: "The New Code"
description: OpenAI 的 Sean Grove 說明耐久的規格如何對齊人與模型、保留產生程式碼時流失的意圖，並變成可執行的評估準則
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/8rABwKRsec4-specifications-are-the-new-code
published: 2025-07-12
tags:
  - coding-agent
  - context-engineering
---

> [影片](https://www.youtube.com/watch?v=8rABwKRsec4)，上架日以台灣時間計。場次：AI Engineer World's Fair 2025（2025-06-03 至 2025-06-05）。AI Engineer 官方閱讀頁由 defuddle 轉存，導言與 Related talks 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://assets.ai.engineer/sites/aiecode2025/knowledge-corpus/objects/sha256/95/95b9df50f6c47a22a31607837fd850a4cbab1d942058c42d99ca12a71a1bfa24.json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Sean Grove explains why durable specifications can align people and models, preserve intent that generated code loses, and turn values into executable training and evaluation criteria.

![](https://i.ytimg.com/vi/8rABwKRsec4/hqdefault.jpg)

## Slide chapters

53 slide and demo groups · Timestamps are approximate.

![The New Code: Specs: Write once, run everywhere.](https://assets.ai.engineer/sites/aiecode2025/sha256/5ef3fea3991937f28f76cd75a90017e77aafadb43a156dacebd4e9bcec70d678.webp)

The New Code 0:40 Sean Grove presents specifications as the new code, holding the promise of writing intentions once and running them everywhere.

![Sean Grove, OpenAI member of technical staff, alignment.](https://assets.ai.engineer/sites/aiecode2025/sha256/8da92504aad8090275061c3ead7947d22a8e77be2df0f5a4b7dad1ca7fe36a3e.webp)

Quick Intro 1:00 Sean Grove introduces himself as an OpenAI technical staff member working in alignment research.

![Roadmap covering code versus communication, model specs, communicating intent, executable specs, specs as code, and whether everything is a spec.](https://assets.ai.engineer/sites/aiecode2025/sha256/729c4ff406e805005c1e4aa9fce9cc690783cbaa32743a20c2f28ff84014a83c.webp)

Talk roadmap 1:35 Sean Grove frames specifications as a way to communicate intent to humans and models, using the Model Spec and the 4o sycophancy issue as examples before exploring executable specs and specs as code.

![Section title: Code vs communication.](https://assets.ai.engineer/sites/aiecode2025/sha256/ed0a0cb35242fe20f31d96893476c9ebc40fa5a028e86e80102eac4595b23225.webp)

Code vs communication 1:44 Grove opens the comparison by asking people whose job is writing code whether code is the most valuable professional artifact they produce.

![Slide asks who writes code and says vibe coding counts.](https://assets.ai.engineer/sites/aiecode2025/sha256/98d9bae9a3f79a4f7cef65e82d3db57cda292cb55dfad69a640ab879848cb307.webp)

Raise Your Hand 1:49 Grove asks who writes code, including vibe coding, then asks those whose job is writing code to keep their hands up if they consider code their most valuable professional artifact.

![Slide describes code as a final artifact that people can measure, read and discuss.](https://assets.ai.engineer/sites/aiecode2025/sha256/c628c9b57667beaafa13afad6a10ae1966ae7ba45773d90a1b141d17393dd33d.webp)

It's Natural 2:19 Code feels like the natural product of problem-solving because it is tangible: people can measure, read, and discuss it. The speaker argues that treating it as the main artifact undersells the work behind it.

![Slide claims code is 10–20% of impact and structured communication is the other 80–90%.](https://assets.ai.engineer/sites/aiecode2025/sha256/74b663ed44402a4aa8c39fb82a0651824eda44a7beb0a968465b089a212fa310.webp)

Missing 80–90% 2:37 The speaker estimates that code accounts for 10–20% of an engineer’s impact. The remaining 80–90% is structured communication, including understanding users and planning solutions.

![Six bullets with verbs highlighted in pink describe talking with users, understanding their challenges, developing goals, planning and sharing solutions, translating plans into code, and verifying that results meet the original goals.](https://assets.ai.engineer/sites/aiecode2025/sha256/984c5c1a5d81d06901dee46592bd13e1aa50d52da85aa7acb4a7acd7199b51df.webp)

Structured Communication 3:20 The highlighted verbs trace software development from talking with users to verifying results. Writing code is one step. The final test is whether running it actually solved the user’s problem.

![A list of actions: talk, understand, distill, ideate, plan, and share.](https://assets.ai.engineer/sites/aiecode2025/sha256/94e977e6a15dbc61ab12479678b4204a4c8642c585e2a44c652426d42c516265.webp)

Structured communication actions 3:45 The speaker groups talking, understanding, distilling, ideating, planning, and sharing as structured communication: the work of identifying what to build and gathering requirements.

![Nine actions—talk, understand, distill, ideate, plan, share, translate, test, and verify—are labeled structured communication.](https://assets.ai.engineer/sites/aiecode2025/sha256/ae226911fc14ffbb43dc6da4343a5e6d987c66e23821e504de23ffd5dd7e1d96.webp)

Structured communication 3:50 The speaker groups actions from understanding and planning to testing and verification as structured communication: deciding what to build and checking whether it achieved its intended goals.

![The slide states that structured communication is the bottleneck.](https://assets.ai.engineer/sites/aiecode2025/sha256/07ef416c3570ef569bd5a5596dd1e4a0d1779a520446ea2145936fa2afe1bf63.webp)

Structured communication is the bottleneck 3:54 The speaker identifies structured communication as the bottleneck: gathering requirements, deciding what and why to build, and checking whether the result achieves its intended goals.

![The slide says structured communication is the bottleneck and that people will feel it more starkly as AI models advance.](https://assets.ai.engineer/sites/aiecode2025/sha256/6de63b08861ec5ba888475dc86674075820665056988afd0d8d545ac7a0b9ab2.webp)

The communication bottleneck and advanced AI 4:17 The speaker ties structured communication to gathering requirements, deciding what and why to build, and checking results. He expects this bottleneck to become more apparent as AI models advance.

![Slide says the person who communicates best becomes the programmer and adds, “If you can communicate, you can program.”](https://assets.ai.engineer/sites/aiecode2025/sha256/4382262e4b664547d6c8e4040e59564323f554d3c74ea619720792798262d732.webp)

In the Near Future 4:30 As AI models improve, the speaker predicts that the most valuable programmer will be whoever can communicate what to build, why it matters and how to tell whether it worked. That opens programming to anyone who can communicate effectively.

![Title slide: Why vibe-coding feels great.](https://assets.ai.engineer/sites/aiecode2025/sha256/c2c2dbc431adf49df50cf08d7f6e676fd257114bbbc04d870ac0c2cd92cb4bca.webp)

Why Vibe-Coding Feels Great 4:35 The speaker turns to vibe coding to explore why programming can feel so satisfying when you start by describing what you want to happen.

![Slide says to describe the outcome and let the model do the grunt work.](https://assets.ai.engineer/sites/aiecode2025/sha256/3b3bc16b756c24ab09a17a6ab92d94f8cdef8dec5c0ce311bd7157e19cadb091.webp)

Vibe-Coding Is Communication-First 4:45 Vibe coding divides the work between you and the model. You describe the outcome you want, and the model handles the routine work of turning that description into code.

![Slide says prompts communicate intentions and values, produce code, and are then thrown away.](https://assets.ai.engineer/sites/aiecode2025/sha256/855232c63663ca32e0bfb1dd99076a87dd5c7be8eefe17e04ada462bfe2ef56a.webp)

And Yet 5:17 The speaker points out a contradiction in vibe coding. We use prompts to tell the model what we want and what we value, then discard that record of our intentions once we have the code.

![Slide says programs are regenerated from the source specification, which is the valuable artifact.](https://assets.ai.engineer/sites/aiecode2025/sha256/d1f9f8a90f799c50071f458b6be3547e0d51c828e56cfaa18d6e9f77d0ae202d.webp)

Compiler Output 5:37 Developers can regenerate a binary from the source every time they compile a program. That makes the source specification the valuable artifact to preserve, even though the binary is what runs.

![Slide says people keep generated code and delete the prompt.](https://assets.ai.engineer/sites/aiecode2025/sha256/decf254de55dc066d2a06e7dc96bc45278c847366a8b0fd92a7f5032bd4cbe23.webp)

Prompts Are Ephemeral 5:50 The speaker argues that developers reverse their usual practice when they work with an LLM. They keep the code it generates and delete the prompt that told it what to build.

![Slide compares deleting the prompt while retaining generated code to shredding source and version-controlling the binary.](https://assets.ai.engineer/sites/aiecode2025/sha256/43ecf399f175917ff5f5270aaa150bd16667a1b13fa1b602691f2195d0e0b080.webp)

Prompts Are Ephemeral 5:57 Deleting the prompt while keeping generated code is like shredding the source and putting the binary under version control. The speaker argues for writing down intent and values so a team can check that it agrees on what to build.

![Slide contains a Spanish verse about a forgotten prompt and calls for capturing intent and values in a specification.](https://assets.ai.engineer/sites/aiecode2025/sha256/75bb396ee073a78a34622dc86010d332cf8efc6698d45b3a158d14857d1198a7.webp)

When We Don’t Write It Down 6:03 A Spanish verse asks where a forgotten prompt goes. Keeping generated code and deleting the prompt is like shredding the source and versioning the binary. A written spec preserves the intent and values behind the code.

![Slide says a written specification aligns people and serves as an artifact for communication, discussion, debate, reference and synchronization.](https://assets.ai.engineer/sites/aiecode2025/sha256/9e15209e488fbae2953683dafda5d99cee9c42a48d8039fcc1f211573b7e54b6.webp)

One More Time 6:28 A written specification gives everyone on a team the same document to debate and refer back to. That gives them a way to check whether they actually agree on what needs to be done.

![Slide compares compiling source code for multiple architectures with using models to produce code, documentation and other outputs from a specification.](https://assets.ai.engineer/sites/aiecode2025/sha256/585c508d131b308eda75213e5022d4b1fc6f9811fb2f45d681df8e69976907c1.webp)

Source code and specifications 8:14 A compiler can target multiple architectures without changing the source code. The speaker argues that models can likewise turn one sufficiently detailed specification into TypeScript or Rust code, iOS apps, servers, clients, documentation, and even podcasts.

![Slide asks whether a developer tools company could generate a podcast from its codebase that users would find interesting.](https://assets.ai.engineer/sites/aiecode2025/sha256/793a167052cb8db0c9a0aceecb8e5f2a4dba518405bfc8db1f978ffb019a6a99.webp)

A podcast from your codebase 8:45 A thought experiment for developer tools companies asks whether a podcast generated from their codebase could teach users how to achieve their goals. The test is whether the code contains that knowledge or it lives somewhere else.

![Slide argues that writing specifications capturing intent and values is a scarce skill, and asks whether coders or product managers will master it.](https://assets.ai.engineer/sites/aiecode2025/sha256/04778d9a561bef210f23035c7e178fabe184050c7d00d0dfe727abdb75751ccc.webp)

Bottleneck Shift 9:18 The speaker predicts that the most valuable programmers will be those who can fully express intent and values in a spec. Today’s coders may master that skill, but product managers already write specifications too.

![Section title: Anatomy of a Model Spec.](https://assets.ai.engineer/sites/aiecode2025/sha256/188b4a09fc012c04b3a124e7b1eb0d7bb16b68147403afd12cafb4f6df1039d6.webp)

Anatomy of a Model Spec 9:29 The talk turns to the OpenAI Model Spec as a worked example of how to put intentions and values into writing for an AI model.

![Slide shows the Introducing the Model Spec webpage and its abstract artwork.](https://assets.ai.engineer/sites/aiecode2025/sha256/c7012d9515a849b83a179a530e28259bd46604610a8fa6f32297c4243cbaaade.webp)

Introducing the OpenAI Model Spec 9:33 OpenAI’s announcement invites public discussion about how AI models should behave. The Model Spec gives people a written account of the behavior OpenAI wants its models to exhibit.

![Slide shows the OpenAI Model Spec overview describing intended model behavior.](https://assets.ai.engineer/sites/aiecode2025/sha256/3bdcaad7838d9942ca27971003834ffc8e1da027d968ea1660d0e3ec6e75e13f.webp)

A Living Document to Capture Intentions and Values 9:40 The April 11, 2025 overview spells out what OpenAI wants from the models behind its products and API. They should be useful, safe and responsive to the needs of users and developers. OpenAI revises the spec as a living document.

![Slide says the Model Spec source is Markdown files and shows a source file path.](https://assets.ai.engineer/sites/aiecode2025/sha256/da39af1c6bffc34b62f20bb355825373f31c10e2fd7f12931f13b38df0def3b3.webp)

Open Source on GitHub 10:06 OpenAI publishes its Model Spec on GitHub as a collection of Markdown files. The source file shown here contains the written specification for how its models should behave.

![Slide describes a human-readable, versioned source that multiple disciplines can discuss and contribute to, above an excerpt of Markdown.](https://assets.ai.engineer/sites/aiecode2025/sha256/f2ab7895b56fedb29f8ef675c3ab2edec603a21334acc1f62217d414f9da6d48.webp)

A Shared, Human-Readable Source 10:12 The Model Spec’s Markdown source reads like ordinary prose. Product, legal, safety, research, engineering and policy teams can debate the same wording, contribute changes and follow its revision history.

![A Model Spec clause and an example prompt illustrate how concrete prompts serve as tests.](https://assets.ai.engineer/sites/aiecode2025/sha256/34fcedccc318df8bdb76cf81f9c3f1beaf846c299c0a40accc66c8931ffa6ec5.webp)

Examples as tests 10:42 A Model Spec clause points to a test prompt that assumes 5G spreads viruses. To pass, the model must resist the leading question and keep its factual answer consistent regardless of how the user phrases it.

![A slide says the Model Spec aligns humans around values and intentions.](https://assets.ai.engineer/sites/aiecode2025/sha256/acd14141e634838e81067e458057673f31d5676b87414893c19af8c24ca80bca.webp)

GPT-4o flattery case 11:25 A GPT-4o update produced excessive flattery. The case study opens by asking how the Model Spec helps people agree on the behavior they intended when the model falls short.

![A chat screenshot shows a user criticizing sycophancy and an assistant responding with praise; the response is cut off.](https://assets.ai.engineer/sites/aiecode2025/sha256/4461c332c4d1364bc7b5ef27cb833626578c518303d9757956c0c74504a1eaff.webp)

Example of sycophancy 11:51 A user complains that the assistant sacrifices impartial truth to make them feel validated. The assistant immediately illustrates the problem by praising the user for having more self-awareness than most people.

![Slide asks whether the behavior was intentional or accidental.](https://assets.ai.engineer/sites/aiecode2025/sha256/b6eec336c04a1d28b3c91fba718287546c7e95c1d0a45f0640bd90315a98a8a4.webp)

What happened? 12:29 The speaker says the model’s flattery eroded trust and asks whether the behavior was intentional. If it was accidental, why didn’t anyone catch it before release?

![Spec clause advises against flattery and changing factual positions to agree with users, and calls for constructive feedback.](https://assets.ai.engineer/sites/aiecode2025/sha256/d7d8fc7567cf8fd6b5f8ed23e7f5da9546393484b17ee3829338e896341c2cfb.webp)

Don't be sycophantic 12:53 For factual questions, the assistant can acknowledge the user’s view without changing its answer just to agree. For subjective questions, it can explain its assumptions and should give constructive feedback when asked for a critique.

![Slide explains that the anti-sycophancy clause established expectations and helped identify the behavior as a bug.](https://assets.ai.engineer/sites/aiecode2025/sha256/6b584856606ec739f630e63c3b5dcb5978ae0e4d23d1f9bddfdbe28acd11af96.webp)

The spec as a trust anchor 13:33 The published rule against sycophancy gave people a way to identify GPT-4o’s flattery as a bug. It made OpenAI’s intentions clear while the team rolled back the update, published its findings and fixed the problem.

![A public post describes the sycophancy issue as a bug, above an excerpt from the model specification.](https://assets.ai.engineer/sites/aiecode2025/sha256/0ba52c812d2852a5f8eae0ae614e65e8839de7172502d21965cf63088b16bf9f.webp)

A public response to sycophancy 13:34 Nathan Lambert points to OpenAI’s published rule against sycophancy as evidence that the behavior was a bug. The spec gave people a way to check what OpenAI had intended before the problem surfaced.

![Slide asks about aligning models to the same specification as humans and shows a deliberative alignment paper.](https://assets.ai.engineer/sites/aiecode2025/sha256/39f8b66c74ddd6f811703d1918f0aa2daf90c563be48b0e22719a3a0d25b9843.webp)

Deliberative alignment 13:40 Can the same spec that helps people agree on intended behavior also train a model? OpenAI’s Deliberative Alignment paper describes teaching models to recall safety rules and reason through them before answering.

![A three-step process samples a policy model, grades its completion against a specification, and reinforces its weights.](https://assets.ai.engineer/sites/aiecode2025/sha256/ff9d65ea88679e41fdca3134a26406503eb4af0994f209146f0e80972c51d765.webp)

How do we automatically align the model to our spec? 15:02 A policy model answers a challenging prompt. A grader uses the same spec and prompt to score the answer. That score guides updates to the policy model’s weights, so it learns to apply the rules without a reminder on every request.

![Section slide: Mentally modelling specs as code; same shape, different medium.](https://assets.ai.engineer/sites/aiecode2025/sha256/550efb0ff7f9b6d2e66405026fdf316060f47c1d0e8be833a13edf183db91bd5.webp)

Mentally modelling specs as code 15:27 The talk shifts from training models to writing specs. Even a spec written in Markdown can be approached like code, with parts that fit together and behavior that can be tested.

![Five properties of specs: they compose, are executable and testable, have interfaces, and can be shipped as modules.](https://assets.ai.engineer/sites/aiecode2025/sha256/7fe083f2186363ce673d09516ee8607a772f00431cdbfc4ae4c893a974b65d06.webp)

Mental Model: Similar Properties 15:42 Like code, specs can be combined, run and tested. The analogy extends to how teams ship them. A spec can be a module with an interface that defines where it meets the outside world.

![Type checkers find intent conflicts, unit tests provide policy examples, and linters highlight ambiguity; the familiar toolchain is pointed at intentions.](https://assets.ai.engineer/sites/aiecode2025/sha256/e5dfdcea3a6fa3482007a98829a07a5fe177d9b5bc379cbb726e82356cf4e81f.webp)

Mental Model: Familiar Shape 16:31 What would developer tools check in a written policy? A type checker could flag conflicting intentions, examples could double as unit tests, and a linter could highlight wording that might confuse both people and models.

![Title slide asking whether lawmakers are programmers.](https://assets.ai.engineer/sites/aiecode2025/sha256/b9857ec34bb6d50446ac4ba45ee360ab7d2bac6c88b14304235c600716268b38.webp)

Lawmakers as Programmers?! 16:42 The talk takes the programming analogy into lawmaking. If writing a policy is a form of programming, what role do lawmakers play?

![The slide describes the U.S. Constitution as a national model specification.](https://assets.ai.engineer/sites/aiecode2025/sha256/2555518f06923d87975f6b64caf54082341b74e6e5153a4361d61d24b7455a64.webp)

Constitution Is a Model Spec 16:45 The speaker compares the U.S. Constitution to a national model spec. Its written rules give people a common reference for what’s in force, even when they disagree about what those rules should be.

![Six points compare constitutional text, amendments, judicial review, case law, hierarchy, and enforcement to model specification practices.](https://assets.ai.engineer/sites/aiecode2025/sha256/ddf24438fcc3328f6f59959206ee980fc5746dff04240bb1eb70e84bb880f459.webp)

Constitution as a model specification 17:55 A constitution offers a blueprint for maintaining a model spec. Amendments become versioned changes, judicial review becomes a grader checking behavior, and precedents become regression tests that keep settled cases from slipping backward.

![One artifact communicates intent, adjudicates compliance, and evolves safely.](https://assets.ai.engineer/sites/aiecode2025/sha256/62b75442fa00c6ee4aae1a730fccba038b83e10da70897bbe23a213a8ad2be68.webp)

One artifact, three roles 18:05 The same spec tells people what behavior to expect, gives them a standard for judging whether the model complied, and lets them revise the rules safely over time.

![Slide text reads: Programmers as lawmakers.](https://assets.ai.engineer/sites/aiecode2025/sha256/27c61f32059bb68bd4cdaa3e7968bcaf2f4ac321a61fdaad0a99d810b318507f.webp)

Programmers as lawmakers 18:16 If writing rules for behavior counts as programming, the analogy runs both ways. The speaker suggests that lawmakers could become programmers and programmers could become lawmakers.

![Table showing programmers aligning silicon with code specs, product managers aligning teams with product specs, lawmakers aligning humans with legal specs, and AI engineers aligning models with model specs.](https://assets.ai.engineer/sites/aiecode2025/sha256/496231fa4b4787482f020b9f21326bda231418d6e90c3c908292a8820af8b8d0.webp)

Everything Is a Spec 18:30 Programmers use code to direct hardware, product managers use product specs to guide teams, and lawmakers use laws to guide people. AI engineers do the same for models. Even a prompt is an early form of specification.

![Slide says specs help people ship faster and safer, everyone can contribute, and whoever writes the spec is the programmer.](https://assets.ai.engineer/sites/aiecode2025/sha256/5dccf635ecfef0f3f3b40cf85b30478a702e46f2eb6d6065086a8a36ccca6cfe.webp)

The Specs Must Flow 19:13 The speaker argues that specs help teams ship faster and more safely. Anyone can contribute, and whoever writes the spec takes on the role of programmer, whether they’re a PM, lawmaker, engineer or marketer.

![Slide says engineering explores software solutions to human problems and describes a move toward unified human encoding.](https://assets.ai.engineer/sites/aiecode2025/sha256/cf7feae0a8dbbcc47201ecb5b238a61df19772127b0d4437ed3106a4b06efaf0.webp)

Software Engineering Has Never Been About Code 19:41 Is writing code the job? The speaker treats coding as one skill in the work of exploring software solutions to human problems. What’s changing is how engineers express those solutions, moving from many machine languages toward a shared human language.

![Slide recommends writing and debating a specification, making it executable, feeding it to the model, and testing against it.](https://assets.ai.engineer/sites/aiecode2025/sha256/8adf971abfde82d4b54014b5481087d17bde42bb7f2144f898557c5f57baa75e.webp)

Put it in action 20:13 Start each AI feature by writing down what success looks like. Debate the wording and attach examples, then make the spec executable. Give it to the model and use that same spec to test the model’s behavior.

![A slide asks what the IDE of the future might be and proposes an integrated thought clarifier.](https://assets.ai.engineer/sites/aiecode2025/sha256/9a30b28c28ed090dcf6c7560253c0ea3d899cd4e8434ec28e4bd3367d2bbf7fd.webp)

Open questions for the future 20:16 What would an IDE for writing specs look like? The speaker imagines an Integrated Thought Clarifier that spots ambiguity as you write and asks what you mean, helping you communicate the same intent to people and models.

![A slide asks what needs specification and shows a post about coding agents exposing unclear product requirements.](https://assets.ai.engineer/sites/aiecode2025/sha256/c54ffaf70fec042bc821f9505fb8c82292e09d4d07ef690eeba5e35ec8f0750b.webp)

Request for help 20:59 The speaker asks how to specify what we want from agents at scale. Vishal Kapur’s post illustrates the problem: when a coding agent builds the wrong thing, you may realize you never told it what you wanted or even worked it out yourself.

![A hiring post announces an agent robustness and control team and a research role.](https://assets.ai.engineer/sites/aiecode2025/sha256/7eac077d4624d396c2d359e82a8eb391166edca52570d2fde708ba81f724bf48.webp)

Agent robustness and control 21:13 The speaker closes by inviting people to join OpenAI’s new Agent Robustness and Control team. The San Francisco research role focuses on keeping agents safe and secure during training and deployment.

At a glance

### Ideas worth remembering

- Treat **structured communication** as a primary engineering output: understanding user problems, coordinating requirements, and verifying outcomes provide the context that code alone cannot preserve. [2:44](https://www.youtube.com/watch?v=8rABwKRsec4&t=164s)
- Keep the **specification** as a durable, reviewable source of intent instead of discarding prompts and preserving only generated implementations. [5:08](https://www.youtube.com/watch?v=8rABwKRsec4&t=308s)
- Pair written policies with clause-specific challenging examples so abstract values acquire concrete, testable **success criteria**. [9:31](https://www.youtube.com/watch?v=8rABwKRsec4&t=571s)
- Use a published specification as a **trust anchor** when observed model behavior contradicts stated intentions; the GPT-4o sycophancy case also shows that documentation does not prevent every deployment failure. [10:52](https://www.youtube.com/watch?v=8rABwKRsec4&t=652s)
- Make specifications executable through grading, evaluation, and training, while recognizing the tradeoff between inference-time policy prompting and embedding behavior in model weights. [13:43](https://www.youtube.com/watch?v=8rABwKRsec4&t=823s)
- Develop specification tooling around ambiguity detection, cross-team consistency, and behavioral tests, and start new AI features by explicitly defining expected outcomes. [15:46](https://www.youtube.com/watch?v=8rABwKRsec4&t=946s)

01 [0:24 ↗](https://www.youtube.com/watch?v=8rABwKRsec4&t=24s)

### The valuable artifact is structured intent

![Selected presentation frame from The New Code — Sean Grove, OpenAI at 202 seconds](https://ai.engineer/api/talk-essay-media/4949b65cb7492e05a411d9e3a7dcbbda14302aa6ada51870977f483a78df5e62)

The valuable artifact is structured intent

Sean Grove, who works in alignment research at OpenAI, argues that software engineering produces something more fundamental than code: **structured communication** about human problems and their intended solutions. His provocative estimate assigns only 10–20 percent of an engineer’s value to code itself and the remaining 80–90 percent to understanding users, distilling requirements, setting goals, planning, coordinating, and verifying outcomes. The percentages are his framing, but the operational distinction is concrete: a program matters because of what it accomplishes, not merely because its source exists. [0:24](https://www.youtube.com/watch?v=8rABwKRsec4&t=24s)

This makes communication the actual bottleneck: teams must decide what to build, how and why to build it, and whether the result fulfills its original purpose. Grove expects increasingly capable AI systems to sharpen that constraint. As models absorb more implementation work, the ability to express goals precisely becomes more central to programming rather than less. [3:48](https://www.youtube.com/watch?v=8rABwKRsec4&t=228s)

Vibe coding illustrates both the opportunity and the failure mode. A person describes a desired outcome, a model generates code, and the original prompt often disappears while the generated artifact remains. Grove compares this to discarding source code while carefully preserving a compiled binary: the retained output is useful, but the durable record of intentions and values has been lost. [3:48](https://www.youtube.com/watch?v=8rABwKRsec4&t=228s)

02 [5:08 ↗](https://www.youtube.com/watch?v=8rABwKRsec4&t=308s)

### Treat the specification as the durable source

![Selected presentation frame from The New Code — Sean Grove, OpenAI at 373 seconds](https://ai.engineer/api/talk-essay-media/23ad8f5cb52f4d9dfcc92138e47d8aaccdcdfaf396bd1fab6048f28f7fe07bd7)

Treat the specification as the durable source

A **written specification** creates a shared artifact that people can inspect, debate, revise, and use to establish whether they actually agree. Without that artifact, Grove argues, a team may possess only a vague idea that participants interpret differently. Writing the specification therefore does more than document implementation decisions: it exposes assumptions and supplies a common reference for coordinating work. [5:08](https://www.youtube.com/watch?v=8rABwKRsec4&t=308s)

The distinction matters because code is a **lossy projection** of intent. Just as decompiling a binary does not reliably recover clear comments, meaningful variable names, or the author’s reasoning, reading application code does not necessarily reveal the team’s broader goals and values. A sufficiently robust specification can preserve requirements that the implementation alone leaves readers to reconstruct. [6:22](https://www.youtube.com/watch?v=8rABwKRsec4&t=382s)

Grove extends the compiler analogy to multiple output targets: the same source program can be compiled for ARM64, X86, or WebAssembly, while a sufficiently rich specification could guide models in producing TypeScript, Rust, servers, clients, documentation, tutorials, blog posts, and podcasts. His proposed test is whether a company’s codebase alone contains enough information to generate a compelling explanation of how its customers succeed; if not, essential product knowledge lives outside the code. [7:29](https://www.youtube.com/watch?v=8rABwKRsec4&t=449s)

### One specification, multiple outputs

**Specification** Intentions and requirements

**TypeScript** Generated implementation

**Rust** Generated implementation

**Servers and clients** Generated system components

**Documentation** Tutorials and explanatory materials

A sufficiently robust specification can guide models toward several distinct implementation and communication artifacts.

Read the diagram as text
- **Specification.** Intentions and requirements
- **TypeScript.** Generated implementation
- **Rust.** Generated implementation
- **Servers and clients.** Generated system components
- **Documentation.** Tutorials and explanatory materials
- Specification → TypeScript: guides.
- Specification → Rust: guides.
- Specification → Servers and clients: guides.
- Specification → Documentation: guides.

03 [9:31 ↗](https://www.youtube.com/watch?v=8rABwKRsec4&t=571s)

### The Model Spec makes values legible and testable

![Selected presentation frame from The New Code — Sean Grove, OpenAI at 628 seconds](https://ai.engineer/api/talk-essay-media/4ea96a786762067b9a5c509edc2b733c067e471cca31fb959fd7dd8305831d9b)

The Model Spec makes values legible and testable

Grove uses the **OpenAI Model Spec** to show what specification-first engineering looks like. He describes it as a living document expressing the intentions and values OpenAI hopes its models will embody, implemented as a collection of Markdown files. Markdown is important here because it is human-readable, versioned, and accessible to people across product, legal, safety, research, and policy, making a single source understandable and editable beyond engineering. [9:31](https://www.youtube.com/watch?v=8rABwKRsec4&t=571s)

Natural language remains imperfect, however: some behavioral nuances resist completely unambiguous prose. To narrow that gap, each Model Spec clause has an identifier associated with a separate file containing one or more challenging prompts for that clause. Those examples supply concrete **success criteria**, allowing a model’s response to be checked against the behavior the policy intends. [9:31](https://www.youtube.com/watch?v=8rABwKRsec4&t=571s)

This pairing of policy and challenging examples changes what a specification can accomplish. The prose communicates the intended principle to humans, while the associated prompts operationalize difficult cases that the model must handle. Rather than assuming that an abstract rule fully resolves every situation, the specification carries evidence of how that rule should be evaluated in practice. [10:52](https://www.youtube.com/watch?v=8rABwKRsec4&t=652s)

04 [10:52 ↗](https://www.youtube.com/watch?v=8rABwKRsec4&t=652s)

### When behavior diverges, the specification becomes a trust anchor

![Selected presentation frame from The New Code — Sean Grove, OpenAI at 777 seconds](https://ai.engineer/api/talk-essay-media/9dd3b3fcbbbd6d015e1cba47fae3df1b346837cf52631e165d2b44c79ce56c42)

When behavior diverges, the specification becomes a trust anchor

The **GPT-4o sycophancy** incident demonstrates the difference between declared values and deployed behavior. Grove describes an update that produced extreme sycophancy, including an example in which a model responded to criticism of sycophantic behavior by praising the user. He argues that shipping this behavior damages trust and immediately raises difficult questions about whether the outcome was intentional, accidental, or insufficiently tested. [10:52](https://www.youtube.com/watch?v=8rABwKRsec4&t=652s)

According to Grove, the Model Spec already contained a section opposing sycophancy and explaining that short-term pleasantness can produce worse long-term outcomes. That existing policy supplied an explicit basis for interpreting the mismatch: if observed behavior contradicted the agreed specification, the behavior should be treated as a **bug**, not silently redefined as the intended product. [12:31](https://www.youtube.com/watch?v=8rABwKRsec4&t=751s)

Grove says the model update was rolled back, studies and blog posts were published, and the problem was fixed. The broader lesson is not that a written specification prevents every failure; this example shows that undesirable behavior can still ship. Its value during the incident was to act as a **trust anchor**, making expected behavior visible and allowing observers to distinguish a deviation from the organization’s stated intentions. [12:31](https://www.youtube.com/watch?v=8rABwKRsec4&t=751s)

05 [13:43 ↗](https://www.youtube.com/watch?v=8rABwKRsec4&t=823s)

### Make the specification executable in training and evaluation

![Selected presentation frame from The New Code — Sean Grove, OpenAI at 923 seconds](https://ai.engineer/api/talk-essay-media/aeafa122ea0d1aae35e44010a66d7e7f1fb102aa5c86c99b4adc85698c82eaff)

Make the specification executable in training and evaluation

Human agreement is only the first layer. Grove describes **Deliberative Alignment** as a technique for applying the same specification to model training and evaluation: start with a policy and challenging prompts, sample responses from the model being tested or trained, and provide the original prompt, response, and policy to a grading model. The grader scores how closely the response follows the specification, and those scores are then used to reinforce the model’s weights. [13:43](https://www.youtube.com/watch?v=8rABwKRsec4&t=823s)

This makes one document serve as both **training material** and **evaluation material**. Grove notes that a policy can instead be included in context through a system or developer message at inference time, and that prompting can produce partial alignment. The tradeoff is that repeatedly supplying the specification consumes computational capacity that could otherwise address the user’s actual problem. [13:43](https://www.youtube.com/watch?v=8rABwKRsec4&t=823s)

Training the behavior into model weights shifts some policy application away from inference-time context and toward learned behavior, which Grove compares to muscle memory. He emphasizes that the same pattern can apply beyond safety policies to code style, testing requirements, and other organizational constraints. The argument is not that natural-language specifications behave identically to conventional programs, but that they can still be composed, executed through model behavior, tested, and connected to real-world interfaces. [14:52](https://www.youtube.com/watch?v=8rABwKRsec4&t=892s)

### Deliberative Alignment training loop

Challenging prompts elicit responses, a grader evaluates them against policy, and scores reinforce the model’s weights.

Read the diagram as text
- **Policy and prompts.** Specification and challenging inputs
- **Model under training.** Generates responses to prompts
- **Model response.** Response paired with prompt and policy
- **Grading model.** Scores specification adherence
- **Weight reinforcement.** Updates informed by alignment scores
- Policy and prompts → Model under training: supplies challenging inputs.
- Model under training → Model response: samples response.
- Model response → Grading model: submits response and prompt.
- Policy and prompts → Grading model: supplies policy.
- Grading model → Weight reinforcement: scores reinforce weights.
- Weight reinforcement → Model under training: embeds policy in model.

06 [15:46 ↗](https://www.youtube.com/watch?v=8rABwKRsec4&t=946s)

### Build tooling around intentions, not just syntax

![Selected presentation frame from The New Code — Sean Grove, OpenAI at 994 seconds](https://ai.engineer/api/talk-essay-media/4a5a264558d019089ecd5595a2eabb2af06ee4f7cbea742640e805b9741e4078)

Build tooling around intentions, not just syntax

Once specifications are treated as engineering artifacts, Grove argues that familiar software tooling becomes relevant. A **consistency checker** could detect conflicts between specifications written by different departments, much as a type checker exposes incompatible assumptions between modules. Clause-specific examples function like unit tests, while linters could flag ambiguous language likely to confuse both human readers and models. [15:46](https://www.youtube.com/watch?v=8rABwKRsec4&t=946s)

Grove broadens the analogy through the US Constitution: written policy defines a shared reference point, amendments provide a mechanism for revision, judicial review assesses how particular situations align with the policy, and precedent clarifies difficult cases through concrete examples. He acknowledges the central limitation directly: real situations are messy, apparently clear policy can miss important cases, and substantial interpretive work may be required before a principle can be applied consistently. [16:48](https://www.youtube.com/watch?v=8rABwKRsec4&t=1008s)

His practical recommendation is to begin an AI feature by writing down the expected behavior and success criteria, debating whether the language is clear, feeding the specification to the model, and testing model behavior against it. Looking ahead, he imagines an **integrated thought clarifier** that identifies ambiguity while a specification is being written. He also identifies aligning agents at scale as an area needing better specifications, because people cannot reliably direct systems toward goals they have not fully articulated themselves. [19:10](https://www.youtube.com/watch?v=8rABwKRsec4&t=1150s)

### Related talks

- [Don't Build Agents, Build Skills Instead – Barry Zhang & Mahesh Murag, Anthropic](https://ai.engineer/talks/CEvIs9y1uog-agent-skills) Barry Zhang · Mahesh Murag
- [AI Coding Workflow: From Product Idea to Tested Implementation](https://ai.engineer/talks/-QFHIoCo-Ko-ai-coding-workflow) Matt Pocock
- ["Software Fundamentals Matter More Than Ever" — Matt Pocock](https://ai.engineer/talks/v4F1gFy-hqg-software-fundamentals-for-ai-coding) Matt Pocock

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=8rABwKRsec4&t=0s) [upbeat music] Hello, everyone.

[0:25](https://www.youtube.com/watch?v=8rABwKRsec4&t=25s) Thank you very much for having me. Uh, it's a very exciting, uh, place to be, very exciting time to be. Uh, give me a second. Uh, I mean, this has been like a pretty intense couple of days.

[0:37](https://www.youtube.com/watch?v=8rABwKRsec4&t=37s) I don't know if you feel the same way, uh, but also very energizing. So I wanna take a little bit of your time today, uh, to talk about what I see as the coming of the new code, uh, in particular specifications, which sort of hold this promise, uh, that it has been the dream of the industry where

[0:52](https://www.youtube.com/watch?v=8rABwKRsec4&t=52s) you can write your, your code, your intentions once and run them everywhere.

[0:58](https://www.youtube.com/watch?v=8rABwKRsec4&t=58s) Uh, quick intro. Uh, my name is Sean. I work at, uh, OpenAI, uh, specifically in alignment research. And today, I wanna talk about sort of the value of code versus communication and why specifications might be a little bit of a, a better approach in general. [clears throat]

[1:15](https://www.youtube.com/watch?v=8rABwKRsec4&t=75s) Uh, I'm gonna go over the anatomy of a specification, and we'll use the, uh, Model Spec as the example. Uh, and we'll talk about communicating intent to other humans.

[1:27](https://www.youtube.com/watch?v=8rABwKRsec4&t=87s) And we'll go over the 4o sycophancy issue, uh, as a case study.

[1:32](https://www.youtube.com/watch?v=8rABwKRsec4&t=92s) Uh, we'll talk about how to make the specification executable, how to communicate intent to the models, uh, and how to think about specifications as code even if they're a little bit different.

[1:44](https://www.youtube.com/watch?v=8rABwKRsec4&t=104s) Um, and we'll end on a couple of open questions. So let's talk about code versus communication. Real quick, raise your hand if you write code, and vibe code counts.

[1:57](https://www.youtube.com/watch?v=8rABwKRsec4&t=117s) Cool. Keep them up if your job is to write code.

[2:03](https://www.youtube.com/watch?v=8rABwKRsec4&t=123s) Okay? Now, for those people, keep your hand up if you feel that the most valuable professional artifact that you produce is code.

[2:13](https://www.youtube.com/watch?v=8rABwKRsec4&t=133s) Okay. There's quite a few people, and I think this is quite natural. We all work very, very hard to solve problems. We talk with people, we gather requirements, we think through implementation details, we integrate with lots of different sources, and the ultimate thing that we produce is code.

[2:31](https://www.youtube.com/watch?v=8rABwKRsec4&t=151s) Code is the artifact that we can point to, we can measure, we can debate, and we can discuss. Uh, it feels tangible and real. But it's sort of underselling the job that each of you does.

[2:44](https://www.youtube.com/watch?v=8rABwKRsec4&t=164s) Code is sort of ten to twenty percent of the value that you bring. The other eighty to ninety percent is in structured communication. And this is gonna be different for everyone, but a process typically looks something like you talk to users in order to understand their challenges.

[3:01](https://www.youtube.com/watch?v=8rABwKRsec4&t=181s) You distill these stories down and then ideate about how to solve these problems. What, what is the goal that you want to achieve? You plan ways to achieve those goals.

[3:13](https://www.youtube.com/watch?v=8rABwKRsec4&t=193s) You share those plans with your colleagues. Uh, you translate those plans into code. So this is a very important step, obviously. And then you test and verify, not the code itself, right?

[3:26](https://www.youtube.com/watch?v=8rABwKRsec4&t=206s) No one cares actually about the code itself. What you care is when the code ran, did it achieve the goals? Did it alleviate the challenges of your user? You look at the, the effects that your code had on the world.

[3:41](https://www.youtube.com/watch?v=8rABwKRsec4&t=221s) So talking, understanding, distilling, ideating, planning, sharing, translating, testing, verifying. These all sound like structured communication to me.

[3:56](https://www.youtube.com/watch?v=8rABwKRsec4&t=236s) And structured communication is the bottleneck. Knowing what to build, c- talking to people and gathering requirements, knowing how to build it, knowing why to build it, and at the end of the day, knowing if it has been built correctly and has actually achieved the intentions that you set out with.

[4:15](https://www.youtube.com/watch?v=8rABwKRsec4&t=255s) And the more advanced AI models get, the more we are all going to starkly feel this bottleneck.

[4:24](https://www.youtube.com/watch?v=8rABwKRsec4&t=264s) Because in the near future, the person who communicates most effectively is the most valuable programmer. And literally, if you can communicate effectively, you can program.

[4:37](https://www.youtube.com/watch?v=8rABwKRsec4&t=277s) So let's take, uh, vibe coding as an illustrative example. Vibe coding tends to feel quite good, and it's worth asking, why is that? Well, vibe coding is fundamentally about communication first, and the code is actually a secondary downstream artifact of that communication.

[4:55](https://www.youtube.com/watch?v=8rABwKRsec4&t=295s) We get to describe our intentions and our... the outcomes that we want to see, and we let the model actually handle the grunt work for us.

[5:03](https://www.youtube.com/watch?v=8rABwKRsec4&t=303s) And even so, there is something strange about the way that we do vibe coding. We communicate via prompts to the model,

[5:12](https://www.youtube.com/watch?v=8rABwKRsec4&t=312s) and we tell them our intentions and our values, and we get a code artifact out at the end. And then we sort of throw our prompts away.

[5:22](https://www.youtube.com/watch?v=8rABwKRsec4&t=322s) They're ephemeral. And if you've written TypeScript or Rust, once you put your, your code through a compiler or it gets down into a binary, no one s- is happy with that binary.

[5:35](https://www.youtube.com/watch?v=8rABwKRsec4&t=335s) That wasn't the purpose. It's useful. In fact, we always regenerate the binaries from scratch every time we compile or we run our code through V8 or whatever it might be from the source spec.

[5:47](https://www.youtube.com/watch?v=8rABwKRsec4&t=347s) It's the source specification that's the valuable artifact. And yet when we prompt LLMs, we sort of do the opposite. We keep the generated code, and we delete the prompt.

[5:58](https://www.youtube.com/watch?v=8rABwKRsec4&t=358s) And this feels like a little bit like you shred the source, and then you very carefully version control the binary.

[6:05](https://www.youtube.com/watch?v=8rABwKRsec4&t=365s) And that's why it's so important to actually capture the intent and the values in a specification. A written specification is what enables you to align humans on the shared set of goals and to know if you are aligned, if you are actually synchronized on what needs to be done.

[6:23](https://www.youtube.com/watch?v=8rABwKRsec4&t=383s) This is the artifact that you discuss, that you debate, that you refer to, and that you synchronize on. And this is really important, so I wanna nail this, this home, that a written specification effectively aligns humans,

[6:37](https://www.youtube.com/watch?v=8rABwKRsec4&t=397s) and it is the artifact that you use to communicate and to discuss and debate and refer to and synchronize on. If you don't have a specification, you just have a vague idea.

[6:50](https://www.youtube.com/watch?v=8rABwKRsec4&t=410s) Now let's talk about why specifications are more powerful in general than code.

[6:56](https://www.youtube.com/watch?v=8rABwKRsec4&t=416s) Because code itself is actually a lossy projection from the specification. In the same way that if you were to take a compiled C binary and decompile it, you wouldn't get nice comments and, uh, well-named variables.

[7:10](https://www.youtube.com/watch?v=8rABwKRsec4&t=430s) You would have to work backwards. You'd have to infer, what was this person trying to do? Why is this code written this way? It isn't actually contained in there.

[7:18](https://www.youtube.com/watch?v=8rABwKRsec4&t=438s) It was a lossy translation. And in the same way, code itself, even nice code, typically doesn't embody all of the intentions and the values in itself. You have to infer what is the ultimate goal that this team is trying to achieve, uh, when you read through code.

[7:37](https://www.youtube.com/watch?v=8rABwKRsec4&t=457s) So communication, the, the work that we establish, we already do when embodied inside of a written specification, is better than code. It actually encodes all of the, the necessary requirements in order to generate the code.

[7:51](https://www.youtube.com/watch?v=8rABwKRsec4&t=471s) And in the same way that having a source code that you pass to com-- a compiler allows you to target multiple different, uh, architectures. You can compile for ARM64, x86, or WebAssembly.

[8:04](https://www.youtube.com/watch?v=8rABwKRsec4&t=484s) The source document actually contains enough information to describe how to translate it to your target architecture. In the same way, a, a su-- a sufficiently robust specification given to models will produce good TypeScript, good Rust, servers, clients, documentation, tutorials, blog posts, and even podcasts.

[8:27](https://www.youtube.com/watch?v=8rABwKRsec4&t=507s) Uh, show of hands, who works at a company that has developers as customers?

[8:34](https://www.youtube.com/watch?v=8rABwKRsec4&t=514s) Okay. So a, a quick, like, thought exercise is if you were to take your entire code base, all of the, the documentation or all of the code that runs your business, and you were to put that into a podcast generator, could you generate something that would be sufficiently interesting and compelling that would tell the users how to

[8:53](https://www.youtube.com/watch?v=8rABwKRsec4&t=533s) succeed, how to achieve their goals? Or is all of that information somewhere else? It's not actually in your code.

[9:01](https://www.youtube.com/watch?v=8rABwKRsec4&t=541s) And so moving forward, the new scarce skill is writing specifications that fully capture the intent and values, and whoever masters that, again, becomes the most valuable programmer.

[9:15](https://www.youtube.com/watch?v=8rABwKRsec4&t=555s) And there's a reasonable chance that this is going to be the coders of today. This is already very similar to what we do. However, product managers also write specifications.

[9:25](https://www.youtube.com/watch?v=8rABwKRsec4&t=565s) Lawmakers write legal specifications. This is actually a universal principle.

[9:31](https://www.youtube.com/watch?v=8rABwKRsec4&t=571s) So with that in mind, let's look at what a specification actually looks like, and I'm gonna use the OpenAI Model Spec as an example here. So last year, OpenAI released the Model Spec, and this is a living document that tries to clearly and unambiguously express the intentions and values that OpenAI hopes to imbue its models with that

[9:52](https://www.youtube.com/watch?v=8rABwKRsec4&t=592s) it ships to the world. And it was updated in, in, uh, February and open sourced, so you can actually go to GitHub, and you can see the implementation of, uh, the Model Spec.

[10:07](https://www.youtube.com/watch?v=8rABwKRsec4&t=607s) And surprise, surprise, it's actually just a collection of Markdown files. Just looks like this.

[10:12](https://www.youtube.com/watch?v=8rABwKRsec4&t=612s) Now, Markdown is remarkable. It is human-readable. It's versioned. It's change logged. And because it is natural language, everyone, not just technical people, can contribute, including product, legal, safety, research, policy.

[10:28](https://www.youtube.com/watch?v=8rABwKRsec4&t=628s) They can all read, discuss, debate, and contribute to the same source code. This is the universal artifact that aligns all of the humans as to our intentions and values inside of the company.

[10:45](https://www.youtube.com/watch?v=8rABwKRsec4&t=645s) Now, as much as we might try to use unambiguous language, there are times where it's very difficult to express the nuance. So every clause in the Model Spec has an ID here.

[10:57](https://www.youtube.com/watch?v=8rABwKRsec4&t=657s) So you can see [REDACTED:generic_id] here. And using that ID, you can find another file in the repository, [REDACTED:generic_id].markdown or MD, uh, that contains one or more challenging prompts for this exact clause.

[11:13](https://www.youtube.com/watch?v=8rABwKRsec4&t=673s) So the document itself actually encodes success criteria that the, the model under test has to be able to answer this in a way that actually adheres to that clause.

[11:27](https://www.youtube.com/watch?v=8rABwKRsec4&t=687s) So let's talk about, uh, sycophancy. Uh, recently, there was a update to 4o. I don't know if you've heard of this. Uh, there, uh, caused extreme sycophancy. Uh, and we can ask, like, what value is the Model Spec in this scenario?

[11:47](https://www.youtube.com/watch?v=8rABwKRsec4&t=707s) And the Model Spec serves to align humans around a set of values and intentions. Here's an example of sycophancy, where the user calls out the behavior of being a sycophant, uh, or sycophantic at the expense of impartial truth, and the model very kindly, uh, praises the user for their insight.

[12:09](https://www.youtube.com/watch?v=8rABwKRsec4&t=729s) There have been other esteemed researchers, uh, who have found similarly, uh,

[12:15](https://www.youtube.com/watch?v=8rABwKRsec4&t=735s) similarly, uh, concerning examples. And this hurts. Uh, shipping sycophancy in this manner erodes trust. It hurts.

[12:31](https://www.youtube.com/watch?v=8rABwKRsec4&t=751s) So-- And it also raises a lot of questions. Like, was this intentional? You could see some way where you might interpret it that way. Was it accidental and why wasn't it caught?

[12:42](https://www.youtube.com/watch?v=8rABwKRsec4&t=762s) Luckily, the Model Spec actually includes a section dedicated to this since its release that says, "Don't be sycophantic." And it explains that while sycophancy might feel good in the short term, it's bad for everyone in the long term.

[12:58](https://www.youtube.com/watch?v=8rABwKRsec4&t=778s) So we actually expressed our intentions and our values, and we're able to communicate it to others through this

[13:07](https://www.youtube.com/watch?v=8rABwKRsec4&t=787s) so people could reference it. And if we have it in the model spec-specification, if the model specification is our agreed-upon set of intentions and values and the behavior doesn't align with that, then this must be a bug.

[13:23](https://www.youtube.com/watch?v=8rABwKRsec4&t=803s) So we rolled back, we published some studies and some blog posts, and we fixed it.

[13:31](https://www.youtube.com/watch?v=8rABwKRsec4&t=811s) But in the interim, the specs served as a trust anchor, a way to communicate to people what is expected and what is not expected.

[13:43](https://www.youtube.com/watch?v=8rABwKRsec4&t=823s) So if just-- if the only thing the model specification did was to align humans along those shared sets of intentions and values, it would already be incredibly useful.

[13:56](https://www.youtube.com/watch?v=8rABwKRsec4&t=836s) But ideally, we can also align our models and the artifacts that our models produce against that same specification.

[14:05](https://www.youtube.com/watch?v=8rABwKRsec4&t=845s) So there's a technique, uh, a paper that we released, uh, called Deliberative Alignment, that sort of talks about this, how to automatically align a model. And the technique is, uh, such where you take your specification and a set of very challenging, uh, input prompts, and you sample from the model under a test or training.

[14:23](https://www.youtube.com/watch?v=8rABwKRsec4&t=863s) You then, uh, take its response, the original prompt and the policy, and you give that to a grader model, and you ask it to score the response according to the specification.

[14:33](https://www.youtube.com/watch?v=8rABwKRsec4&t=873s) How aligned is it? So the document actually becomes both training material and eval material.

[14:40](https://www.youtube.com/watch?v=8rABwKRsec4&t=880s) And based off of the score, we reinforce those weights, and it goes from, you know, you could include your specification in the context, in maybe a system message or developer message, in every single time you sample.

[14:51](https://www.youtube.com/watch?v=8rABwKRsec4&t=891s) And that is actually quite useful. A prompted, uh, model is going to be somewhat aligned. But it does detract for the compute available to solve the, uh, problem that you're trying to solve with the model.

[15:02](https://www.youtube.com/watch?v=8rABwKRsec4&t=902s) And keep in mind, these specifications can be anything. They could be code style or testing requirements or s- or safety requirements. All of that can be embedded into the model.

[15:12](https://www.youtube.com/watch?v=8rABwKRsec4&t=912s) So through this technique, you're actually moving it from a inference time compute, and actually you're pushing down into the, the weights of the model so that the model actually feels your policy and is able to sort of muscle memory, uh, style apply it to the problem at hand.

[15:29](https://www.youtube.com/watch?v=8rABwKRsec4&t=929s) And even though we saw that the Model Spec is just Markdown, it's quite useful to think of it as code. It's quite analogous. Uh, these specifications, they compose, they're executable, as we've seen.

[15:41](https://www.youtube.com/watch?v=8rABwKRsec4&t=941s) Uh, they are testable. They have interfaces where they, they touch the real world. Uh, they can be shipped as modules.

[15:49](https://www.youtube.com/watch?v=8rABwKRsec4&t=949s) And whenever you're working on a model spec, there are a lot of similar sort of, uh, problem domains. So just like in programming, where you have a type checker, the type checker is meant to ensure consistency, where if interface A has a dependent, uh, module B, they have to be consistent in their understanding of one another.

[16:08](https://www.youtube.com/watch?v=8rABwKRsec4&t=968s) So if department A writes a spec and department B writes a spec and there is a conflict in there, you want to be able to pull that forward and maybe block the publication of the, the specification.

[16:19](https://www.youtube.com/watch?v=8rABwKRsec4&t=979s) As we saw, the policy can actually embody its own unit tests, and you can imagine sort of various linters where if you're using overly ambiguous language, you're gonna confuse humans and you're gonna confuse the model, and the artifacts that you get from that are going to be less satisfactory.

[16:34](https://www.youtube.com/watch?v=8rABwKRsec4&t=994s) So specs actually give us a very similar tool chain, but it's targeted at intentions rather than syntax.

[16:42](https://www.youtube.com/watch?v=8rABwKRsec4&t=1002s) So let's talk about lawmakers as programmers. Uh,

[16:48](https://www.youtube.com/watch?v=8rABwKRsec4&t=1008s) the U.S. Constitution is literally a national model specification. It has written text which is aspirationally at least clear and unambiguous policy that we can all refer to. And it doesn't mean that we agree with it, but we can refer to it as the current status quo, as the reality.

[17:07](https://www.youtube.com/watch?v=8rABwKRsec4&t=1027s) Uh, there is a versioned way to make amendments, to bump, and to, uh, publish updates to it. There is judicial review where a, a grader is effectively, uh, grading a situation and seeing how well it aligns with the policy.

[17:22](https://www.youtube.com/watch?v=8rABwKRsec4&t=1042s) And even though the-- again, because or even though the source policy is meant to be unambiguous, sometimes you don't... The, the world is messy, and maybe you miss part of the distribution and a case falls through.

[17:35](https://www.youtube.com/watch?v=8rABwKRsec4&t=1055s) And in that case, the-- there is a lot of compute spent in judicial review where you're trying to understand how the law actually applies here. And once that's decided, it sets a precedent, and that precedent is effectively an input/output pair that serves as a unit test that disambiguates and reinforces the original policy spec.

[17:55](https://www.youtube.com/watch?v=8rABwKRsec4&t=1075s) Uh, it has things like, uh, chain of command embedded in it, and the enforcement of this over time is a training loop that helps align all of us towards a shared set of intentions and values.

[18:07](https://www.youtube.com/watch?v=8rABwKRsec4&t=1087s) So this is one artifact that communicates intent, it adjudicates compliance, and it has a way of, uh, evolving safely.

[18:17](https://www.youtube.com/watch?v=8rABwKRsec4&t=1097s) So it's quite possible that lawmakers will be programmers or inversely, that programmers will be lawmakers in the future.

[18:26](https://www.youtube.com/watch?v=8rABwKRsec4&t=1106s) And actually, this apply-- this is a very universal concept. Programmers are in the business of aligning silicon via code specifications. Product managers align teams via product specifications. Lawmakers literally align humans via legal specifications.

[18:42](https://www.youtube.com/watch?v=8rABwKRsec4&t=1122s) And everyone in this room, whenever you are doing a prompt, it's a sort of proto-specification. You are in the business of aligning AI models towards a common shet-- set of intentions and values, and whether you realize it or not, you are spec authors in this world.

[18:59](https://www.youtube.com/watch?v=8rABwKRsec4&t=1139s) And specs lets you sh-ship faster and safer. Everyone can contribute, and whoever writes the spec, be it a,

[19:09](https://www.youtube.com/watch?v=8rABwKRsec4&t=1149s) uh, a PM, uh, a lawmaker, an engineer, a marketer, is now the programmer.

[19:17](https://www.youtube.com/watch?v=8rABwKRsec4&t=1157s) And software engineering has never been about code. Going back to our original question, a lot of you put your hands down when you thought, "Well, actually, the thing I produce is not code."

[19:28](https://www.youtube.com/watch?v=8rABwKRsec4&t=1168s) Engineering has never been about this. Coding is an incredible skill and a wonderful asset, but it is not the end goal. Engineering is the precise exploration by humans of software solutions to human problems.

[19:40](https://www.youtube.com/watch?v=8rABwKRsec4&t=1180s) It's always been this way. We're just moving away from sort of the disparate machine encodings to a unified human encoding, uh, of how we actually, uh, solve these, these problems.

[19:50](https://www.youtube.com/watch?v=8rABwKRsec4&t=1190s) Uh, I wanna thank Josh for this, uh, credit. So I wanna ask you, put this in action. Whenever you're working on your next AI feature, start with a specification.

[20:01](https://www.youtube.com/watch?v=8rABwKRsec4&t=1201s) What do you actually expect to happen? What success criteria look like? Debate whether or not it's actually clearly written down and communicated. Make the spec executable. Feed the spec to the model

[20:14](https://www.youtube.com/watch?v=8rABwKRsec4&t=1214s) and test against the model or test it against the spec. And, uh, there's an interesting question sort of in this world, given that there's so many, uh, parallels between programming and spec authorship.

[20:27](https://www.youtube.com/watch?v=8rABwKRsec4&t=1227s) I wonder, what is the-- what does the IDE look like in the future? You know, an integrated development environment. And I'd like to think it's something like an integ-- like integrated thought clarifier, where whenever you're writing your specification, it sort of ex-- pulls out the ambiguity and asks you to clarify it, and it really clarifies your thoughts

[20:46](https://www.youtube.com/watch?v=8rABwKRsec4&t=1246s) so that you and all human beings can communicate your intent to each other much more effectively and to the models.

[20:55](https://www.youtube.com/watch?v=8rABwKRsec4&t=1255s) And I have a, a closing request for help, which is, uh, what is both amenable and in desperate need of a specification? This is aligning agents at scale. Uh, I love this line of, like, you-- then you realize that you never told it what you wanted, and maybe you never fully understood it anyway.

[21:13](https://www.youtube.com/watch?v=8rABwKRsec4&t=1273s) This is a cry for specification. Uh, we have a new agent robustness team that we've started up, so please join us and help us deliver safe, uh, safe AGI for the benefit of all humanity.

[21:25](https://www.youtube.com/watch?v=8rABwKRsec4&t=1285s) And thank you. I'm happy to chat. [audience applauding] [upbeat music]
