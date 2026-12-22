---
title: "Understanding is the new bottleneck"
description: Notion 的 Geoffrey Litt 主張 agent 寫更多程式後，解說、測驗與自訂學習環境能幫開發者理解到足以決定下一步
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/WkBPX-oDMnA-understanding-is-new-bottleneck
published: 2026-07-11
tags:
  - coding-agent
  - ai-agent
---

> [影片](https://www.youtube.com/watch?v=WkBPX-oDMnA)，上架日以台灣時間計。場次：AI Engineer World's Fair 2025（2025-06-03 至 2025-06-05）；這是網站中繼資料所標，與上架日及內容不符，可能有誤。AI Engineer 官方閱讀頁由 defuddle 轉存，Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=understanding-is-the-new-bottleneck&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/WkBPX-oDMnA/hqdefault.jpg)

## Slide chapters

51 slide and demo groups · Timestamps are approximate.

![Title slide introducing Geoffrey Litt’s talk on understanding code.](https://assets.ai.engineer/sites/aiecode2025/sha256/aae0f4188411d30f595ddd104efd9232c9f5074f1fdb13482504f86344371ce0.webp)

Understanding is the new bottleneck 0:26 Geoffrey Litt, a design engineer at Notion, introduces his talk on understanding as a bottleneck.

![Slide states that it is important for humans to understand how the code works.](https://assets.ai.engineer/sites/aiecode2025/sha256/52bcd8c2fbeffbbebca91a1ab0a3bc065d0fe7ce674971c58525e15ae72d5b54.webp)

Humans should understand how code works 0:32 Geoffrey Litt argues that people still need to understand how code works, then polls the room on whether they agree. He says the question is becoming a real debate.

![Pull request summary shows 372 changed files and over 55,000 added lines.](https://assets.ai.engineer/sites/aiecode2025/sha256/130fb054558f4086d8479ad1cccdc8fb299145b50df75fa956ccd37b20000773.webp)

A large pull request 1:11 A pull request spans 372 files, with 55,219 additions and 3,027 deletions. The speaker uses this scale to illustrate how hard it is to keep up with agent-written code.

![Overview of code explainers, quizzes, and micro-worlds, each paired with an example screenshot.](https://assets.ai.engineer/sites/aiecode2025/sha256/e769a99ff114bce34ba9a4055d470cf3fe99d217b9940dca20ee780dff4b347d.webp)

How I understand agent code 1:31 The speaker uses explainers to learn how agent-written code works, quizzes to test their understanding, and micro-worlds to build a more intuitive sense of the code.

![Slide asks, “Why understand?”](https://assets.ai.engineer/sites/aiecode2025/sha256/774e8f8706e80b90a8f3625eb8dc960a5f691c9b351292e749ee65f406fe9d44.webp)

Why understand? 2:27 Before explaining how to understand agent code, the speaker asks why humans should bother understanding it and suggests many people get the answer subtly wrong.

![Slide reads “Understand to verify,” with “verify” in bold.](https://assets.ai.engineer/sites/aiecode2025/sha256/fc9493dfc1a6e6ee76daaf54fc6118c279c3850c34b0882a7269b3592c565def.webp)

Understand to verify 2:41 A common view is that humans need to understand agents’ work so they can catch mistakes and check correctness.

![A headline about code review alongside four social media posts discussing review and code quality.](https://assets.ai.engineer/sites/aiecode2025/sha256/defff3d18100dd9c118aac81e69e26e634646947a4a4b9e5273a862c49b7c778.webp)

Code review is the bottleneck 2:54 Four posts frame review or code quality as the bottleneck for coding agents. The speaker connects this framing to a common view of the human’s job: checking whether the agent’s work is correct.

![A person at a laptop and a hard-hat figure connected by two arrows; the person asks, “Correct?”](https://assets.ai.engineer/sites/aiecode2025/sha256/4c421954d91f5ec5622ba3a11de5db9e7b1286f3346a777c58ef1ce01585714f.webp)

Human-agent correctness loop 3:04 A human and an agent exchange work in a loop, with the human checking whether the agent’s output is correct against criteria such as the spec, production safety, and architecture.

![The human-agent loop gains a second arrow looping around the hard-hat figure, labeled “Correct?”](https://assets.ai.engineer/sites/aiecode2025/sha256/acd7e57268c217091a39502a34cd3429d46a3e6486eea249e4c8f47e2ba66474.webp)

Agent correctness loop 3:28 The human checks whether the agent’s work is correct; a second loop shows the agent checking its own work. The speaker says agents are improving at this with verification loops.

![The person and connecting arrows fade while the hard-hat figure and its correctness loop remain prominent.](https://assets.ai.engineer/sites/aiecode2025/sha256/9f76ebc944538770b7a9b69a320e34460918ad2ad715aaaeba68813b7d237ba4.webp)

Agent self-checking 3:36 The human and exchange arrows fade while the agent’s self-check loop remains prominent, illustrating the speaker’s view that humans play a decreasing role in checking correctness.

![The words “Understand to participate,” with “participate” in bold.](https://assets.ai.engineer/sites/aiecode2025/sha256/61a2dc39af7d3e6d889a18c70fb81e936ba28879bf0df96c501ac1a5eb745646.webp)

Understand to participate 4:06 Reviewing an agent’s work builds understanding that people carry into later loops, even as agents take on more correctness checking.

![Three successive human–agent feedback loops connected by arrows and lightbulbs.](https://assets.ai.engineer/sites/aiecode2025/sha256/7a3165e6dbb48f50857eb735ecee1a7298adfed3f02ec219866a2fef891d047e.webp)

Understanding lets you have the next idea 4:30 Each human–agent loop builds understanding that carries into the next, helping the person develop new ideas and participate creatively.

![A quotation from Margaret Storey describes how people can lose understanding of AI-generated code.](https://assets.ai.engineer/sites/aiecode2025/sha256/0f9ca2cdb025c7f1d93132d761e0bd9fac837410deff464d1cf71f674eee6865.webp)

Cognitive debt 5:26 Margaret Storey describes cognitive debt: even readable AI-generated code can leave people unable to understand a program’s purpose, implementation, or how to change it. The speaker warns that this can limit their ability to participate.

![A slide asks how to build human understanding when working with AI.](https://assets.ai.engineer/sites/aiecode2025/sha256/dee024c62866897efb948b9051e868e9b4fa06d31b774511064d76455b55d0f8.webp)

How do we build human understanding when working with AI? 6:01 Agents help people move fast, but keeping up with their work gets harder. The speaker steps back to ask how people build understanding in general.

![A slide asks how to build human understanding.](https://assets.ai.engineer/sites/aiecode2025/sha256/4934c030cb96429a8c0b3c5f4203d9a52671a24bd573f9da30a6b5c68d04f377.webp)

How do we build human understanding? 6:18 To keep up with AI agents, the speaker steps back to ask how people understand things in general and turns to education for ideas that can help us stay in the loop.

![A black-and-white photograph of children writing and working with materials on a classroom floor.](https://assets.ai.engineer/sites/aiecode2025/sha256/b2d3ba678777001ab563128d6a6ac51787eb3e2ff5ab7297274b8db3343cf6a3.webp)

Learning through activity 6:27 Children write and work with materials on a classroom floor as the speaker turns to education for ideas on staying in the loop as agents work.

![A list of three techniques: explanations, micro-worlds, and shared spaces; explanations is bold.](https://assets.ai.engineer/sites/aiecode2025/sha256/5532ca9ac99dbcd0dffb50e6900b05dd1679522260946e0469dc47e1ec19ba17.webp)

Techniques for understanding 6:43 The talk introduces three techniques for understanding, starting with explanations: an agent can explain its code changes instead of presenting only a diff.

![A programmer and an agent above the question, “What would the best explanation be?”](https://assets.ai.engineer/sites/aiecode2025/sha256/d5f61b7b842320811721f75a2a8d3593019097e98e95e2d09538a4058a348715.webp)

What would the best explanation be? 7:04 The speaker imagines a team spending a year creating a personalized curriculum for one code change, to rethink what an agent’s explanation could be beyond a raw diff.

![The Explain Diff command above a preview of a Zen Garden code explainer.](https://assets.ai.engineer/sites/aiecode2025/sha256/1267ea3a06c4c070f64eb6765ae4c455c0c29711dfd8976c6b0516e7501f13bc.webp)

Explain Diff 7:19 The speaker’s Explain Diff skill produces a code explainer document. This example explains a Zen Garden game’s change from a top-down to an isometric perspective.

![A pixel-art sand garden with rocks, shrubs, a teahouse and tool buttons.](https://assets.ai.engineer/sites/aiecode2025/sha256/f151ce963a8a2add8e9783f0a9c96ce00d80fb13dd87d963e5de8a14bcd5a2ed.webp)

Zen Garden example 7:29 A sand garden with raked patterns, rocks, shrubs and a teahouse introduces the speaker’s example: a game code change from top-down to isometric.

![A code explainer document titled “From Top-Down to Isometric: How the Zen Garden Gained Depth.”](https://assets.ai.engineer/sites/aiecode2025/sha256/4b44c3bd4a47a966d0a039e9c2f035330dc5ceb3e71037b1008d9313eb79e5ad.webp)

Code explainer doc 7:38 Before explaining how the Zen Garden gained depth, the document teaches readers how the game draws a rock. Phaser places it on a flat canvas where Y increases downward, a detail that matters when deciding which rock appears closer.

![A background section describing Phaser 3, its coordinate system and the garden’s rendering subsystems.](https://assets.ai.engineer/sites/aiecode2025/sha256/95d3fd77c0c53e90a1027b9547b860b37eac0dd9d7a408e14e127bec370df94a.webp)

Start with background 7:57 The explainer introduces Phaser’s flat canvas, coordinate system, and rendering subsystems before explaining the code change. Readers can skip or personalize familiar background.

![A document explains how 2D drawing techniques create an isometric illusion.](https://assets.ai.engineer/sites/aiecode2025/sha256/79766785eb26d1f4f000f252d898c2bf013751f5344c1221632e51b0eb67336f.webp)

Intuition before details 8:20 The explainer starts with the effect the commit aims to create. Four drawing tricks give a flat garden the appearance of depth. The first changes the garden’s nearly circular outline into a squashed ellipse.

![An ellipse diagram and slider illustrate how camera angle changes its apparent shape.](https://assets.ai.engineer/sites/aiecode2025/sha256/c7313547bcbc90c828ce0ba0cc7b3ac7ab3b13d450491d4c096a575c2c5277ac.webp)

Interactive figures: ellipse tilt 8:51 The slider lets readers lower the camera and see the garden’s vertical radius shrink. At 44° above horizontal, the concentric rings form ellipses about 1.4 times as wide as they are tall.

![A diagram shows two rocks on an elliptical garden with their screen positions and depths.](https://assets.ai.engineer/sites/aiecode2025/sha256/6a96de6fb9712d3c0a7d55d2758701f275ef845d5ce61459e68b2531b5398634.webp)

Interactive figures: depth ordering 8:58 Drag either rock and its depth tracks its Y coordinate. Rock B sits lower on screen at Y 170 than Rock A at Y 138, so B appears in front when they overlap. Drag B above A and the drawing order flips.

![A document explains garden shape constants alongside a code excerpt.](https://assets.ai.engineer/sites/aiecode2025/sha256/f5bc3091de858f4a247d815f7ffd7ccdf88d5d8f4073fe35649ae20984d2e0d9.webp)

Literate code diffs 9:29 The walkthrough groups changes by concept and explains why each snippet matters. Five constants define the garden’s shape and front rim. The mask and border now use the same ellipse, so they agree on where the garden ends.

![A slide says reading is hard work, followed by a smiling face with sweat emoji.](https://assets.ai.engineer/sites/aiecode2025/sha256/6a470e8d3cabc3018f264efa6afd874e9d083448552af555a7ac9f716cb07220.webp)

The problem: reading is hard work 10:06 The speaker thought they understood a pull request until a coworker asked a basic question they couldn’t answer. That experience prompted a search for a way to check understanding before sending code for review.

![A quotation from Andy Matuschak says books are surprisingly bad at conveying knowledge and readers often do not realize it.](https://assets.ai.engineer/sites/aiecode2025/sha256/6ae398875b5a99f0f56ec4f4f6924d5920662aff2ac92220da6cfe4f52bdcac1.webp)

Why books don’t work 10:31 Andy Matuschak argues that books often fail to convey knowledge and readers rarely notice the gap. The speaker sees the same risk in code review. You can finish reading an explanation and still be unable to explain the change.

![A Quantum Country essay shows a recall question about physical systems that can store a qubit, its answer, and review controls.](https://assets.ai.engineer/sites/aiecode2025/sha256/7c420ff03e60a2cd5329d2c428dadcdcf8ffdfe21aad6869fdcb681c8027117e.webp)

Quantum Country 10:43 Quantum Country asks readers to recall three physical systems that could store a qubit, reveal the answer, then mark whether they remembered. The review schedule brings the question back after one week, three weeks and three months.

![A code quiz marks an answer about foreshortening a garden ellipse correct and displays an explanation.](https://assets.ai.engineer/sites/aiecode2025/sha256/2cba5730e20f528e1331a81075a9bb69b3e12be80f868fe7b4ad533beda6105d.webp)

Quiz me on the code 11:02 The speaker takes a five-question quiz before sending AI-written code to teammates for review. The first question checks whether they can explain why flattening the garden into a 2.4:1 ellipse makes it look tilted.

![A quiz marks a random drawing-order answer incorrect, highlights the correct answer, and explains that the depth system is deterministic.](https://assets.ai.engineer/sites/aiecode2025/sha256/cb6f31a4eb620f76c6819201fa1fbd53006fbccab6150819624ae0c9992f4895.webp)

Quiz feedback on drawing order 11:12 The quiz marks random draw order wrong. In this isometric view, Rock B at Y=200 gets a higher depth value than Rock A at Y=60, so Phaser draws it later and it appears in front. With fixed depths, that order stays the same across frames.

![A learner and a hard-hat figure connected by circular arrows beneath the question, “Do I actually understand?”](https://assets.ai.engineer/sites/aiecode2025/sha256/58f10fa925d86b4b7c9e400d746b42bb1364f1c1129a14a73b96981991e9120d.webp)

A quiz is a speed regulator 11:26 Arrows loop between a person at a laptop and a figure in a hard hat. The quiz adds a pause to that exchange so the developer can check whether their understanding is keeping up with the AI’s work.

![The heading “/explain-diff” above a large QR code.](https://assets.ai.engineer/sites/aiecode2025/sha256/996f7c75a222fec6f5b3fe50346ce0a585fd480b3295c0cf4543ec964f3484c5.webp)

/explain-diff 11:40 The speaker invites the audience to scan the QR code and adapt the Explain Diff skill. One version produces HTML and the other produces a Notion page.

![Children with a drawing robot beside a Seymour Papert quotation comparing learning mathematics in Mathland to learning French in France.](https://assets.ai.engineer/sites/aiecode2025/sha256/389d86155bb8706b7b9ed01bdebf7843dd0f3a028735e585f7d2eccbc2a50f58.webp)

Living in Mathland 12:02 Seymour Papert imagined a place where children could pick up math the way they pick up French in France. The children pictured here programmed the Turtle robot to draw, learning math as they worked out how to make the shapes.

![A slide shows a dense technical definition and example of substitution beneath its heading.](https://assets.ai.engineer/sites/aiecode2025/sha256/66029721f19eb0c7c1545ef9a20bd50f27c4deb5ce4db23d34ab5db6ef20ab27.webp)

Abstract explanations can be hard to follow 12:36 The formal definition of substitution takes a paragraph. The example shows the operation in one step. Replace x with h(a,y) and z with b wherever they occur, and f(x,a,g(z),y) becomes f(h(a,y),a,g(b),y).

![A Prolog debugger displays program clauses, a stack, a timeline, and a note for the current step.](https://assets.ai.engineer/sites/aiecode2025/sha256/9f6309070fdd83cc09e7124988e137becf5f534a2ef9750993f259637608968e.webp)

An interactive debugger for a Prolog interpreter 13:11 Scrubbing back from step 16 to 15 reveals the goal and variable bindings just before Prolog finds that Orville is Homer’s grandfather. The highlighted fact changes, and a note attached to step 15 reappears.

![A slide shows a syntax-highlighted website migration script beneath the heading about abstract code being hard to follow.](https://assets.ai.engineer/sites/aiecode2025/sha256/3f5cfc6166a211510fe7397de617067472d708dbf5f7de6ed97bd0cb3b22239b.webp)

Abstract code can be hard to follow 13:49 Claude’s migration script appeared to work, but the speaker still couldn’t picture where the website’s files went. The script converts explicitly mapped layouts first, then scans the remaining top-level pages and skips destinations it already handled.

![A migration control panel shows running commands alongside the original website and an early destination preview.](https://assets.ai.engineer/sites/aiecode2025/sha256/c755bfc9a37690746f361212adbe1fc7c07f21cfad5f7f70e195494b0f097c5d.webp)

A control panel for porting a website 14:09 Geoffrey asked Claude to turn his migration script into a game he could step through. As the styling stage runs, he can watch the commands and compare his original Middleman site with the still largely unstyled Astro version.

![The migration panel reports completed content collections while showing source and destination website previews.](https://assets.ai.engineer/sites/aiecode2025/sha256/0f8a456cbaff77245c5aa5e4543263a60df90786fb191469632ec060d2523d86.webp)

Setting up content collections 14:18 Stage 3 copies blog posts, projects and standalone pages into Astro’s content folders. Both previews now share the yellow styling, and Geoffrey can check the commands against the destination file tree, which reports 47 changes.

![The migration panel reports that the blog listing was added, with the resulting page visible in the destination preview.](https://assets.ai.engineer/sites/aiecode2025/sha256/79192ad8efbb9ec94e7fcd29f92d91ae1d40370469caaad8d963ef95944be1ab.webp)

Adding the blog listing 14:29 The terminal reports that Astro’s homepage now lists the blog posts, and the right-hand preview shows the titles. Geoffrey gets to inspect the result of each step without running the commands himself.

![A slide states that agents can write code to help us understand code.](https://assets.ai.engineer/sites/aiecode2025/sha256/f0e5cfe0230cf2afc4eed17b182b75c60f42b98e45fa56f457ac1570d7a22663.webp)

Agents can write code to help us understand code 14:40 Geoffrey calls these small, purpose-built simulations microworlds. An agent can build one so a programmer can explore how a particular piece of code works, even if the simulation itself will never ship.

![Three people collaborate at laptops beneath two light bulbs.](https://assets.ai.engineer/sites/aiecode2025/sha256/f0f7789f93595ac7e5b3837bddd1281ea68a694a54790099a9b5851c0d68e222.webp)

Shared understanding enables communication 15:16 The talk shifts from understanding code alone to thinking together. Geoffrey gives a practical example of common ground at Notion: teammates who use the same names for parts of a system or interface can talk through ideas more easily.

![A shared task page presents an agent's plan for making deleted content visible.](https://assets.ai.engineer/sites/aiecode2025/sha256/9fb4ff7d8ecec9918ac3bd2fedf1bc097855199c2bdeecfa4fb088575f49c425.webp)

Understanding the problem together: the plan 15:39 Claude Agent lays out two ways to show deleted blocks. Both use the same underlying code, but one collapses deletions by default and the other expands them. Before choosing, Geoffrey asks MJ what users want.

![A shared thread asks an agent what users are saying about deleted content.](https://assets.ai.engineer/sites/aiecode2025/sha256/1a62cb2b59ed2c41cfd14f88a21a2de6c7e385191e354879b26ddd51f2484837.webp)

Asking an agent about user feedback 15:49 MJ doesn’t know what users want, so she tags Decagon Duet in the same task thread. Geoffrey can see the question and the agent’s working status alongside the problem they’re trying to solve.

![A Notion discussion summarizes users’ need to inspect deleted content.](https://assets.ai.engineer/sites/aiecode2025/sha256/0806fb3452740c37c0c152bfec605f5ea6b53a25eba2cb71ddae671ef1e4a05d.webp)

Understanding the problem together 16:06 Decagon Duet reports that about 71% of deletion/diff complaints in recent support conversations concerned checking the exact words removed. Only 18% seemed to favor a compact summary first. Three ticket excerpts show why the wording matters.

![A plan for showing deleted blocks alongside a teammate’s comment on its data model.](https://assets.ai.engineer/sites/aiecode2025/sha256/4d6f3341e2b894b2bbd748f8a5e25336baf386d3821b5d40dc43c1c0b9f7aeb3.webp)

Building plans together 16:27 Geoffrey asks Dan to review a plan in Notion that calls for saving a full snapshot of each deleted block. Dan suggests storing pointers instead. The team can debate the data model right alongside the proposal.

![The statement: It’s important for humans to understand how things work.](https://assets.ai.engineer/sites/aiecode2025/sha256/023634889cf389c2ac31a04ed8e130a4d74d04ef97e9a1e09fd2ac08cd2d271f.webp)

It’s important for humans to understand how things work 17:14 The speaker broadens the argument beyond developers understanding their code. Understanding how things work in general is something people may now have to actively defend.

![Alan Kay’s essay title above a drawing of two children using portable computers.](https://assets.ai.engineer/sites/aiecode2025/sha256/21e0ab132a53cd2f8c71538f1417a907c41f67e4e2df9bcff87af7f1999f9955.webp)

A Personal Computer for Children of All Ages 17:34 Alan Kay’s drawing shows two children using portable computers. In the vision the speaker describes, the kids learn physics by changing a video game’s code as they play it.

![An astronaut meme asks whether computers create simulations to help people understand complex concepts; another astronaut replies, “always has been.”](https://assets.ai.engineer/sites/aiecode2025/sha256/10d7f553144ed48cfe76050034681d3ef40cd8a50215e3f7c539dcf9f9dc2373.webp)

Dynamic simulations for understanding 18:19 One astronaut discovers that computers can help people understand complex ideas through simulations. The other replies, “always has been.” The joke is that AI is helping people rediscover one of personal computing’s original ambitions.

![Text says understanding how things work is important and that the right tools can help people understand better than ever before.](https://assets.ai.engineer/sites/aiecode2025/sha256/622a4f20d22041ab11d442f123877cd00ee3aa8aa7f958e47c81bbea8944386b.webp)

Understanding how things work 18:44 The closing argument goes a step further. With the right tools and some creativity, people could use AI to get more deeply involved in the work and understand it better than before.

![AI Engineer World's Fair logo in white on black, with the event website below.](https://assets.ai.engineer/sites/aiecode2025/sha256/ae194d81cfc6b7a3cc1af62a615ddf6944de3e591ff9bd2f66c7ee72ed412683.webp)

AI Engineer World's Fair 19:24 The AI Engineer World’s Fair closing card displays the event website after the speaker thanks the audience.

Read the talk

## Understanding is the new bottleneck

As agents write more code, explanations, quizzes, and custom learning environments can help developers understand enough to shape what happens next.

From a talk by [Geoffrey Litt](https://ai.engineer/speakers/geoffrey-litt)

Before you start: Familiarity with code changes and pull-request review is helpful; no knowledge of Prolog or isometric rendering is required.

At a glance

### Ideas worth remembering

- Even when an agent can verify its own work, understanding the implementation shapes which designs a developer can imagine next.
- An interactive figure can show how drawing order creates the illusion of depth before readers see the code diff. Dragging rocks in an isometric garden reveals how their coordinates and drawing order change together.
- A quiz on agent-written code can expose gaps in understanding that reading alone misses. Passing a five-question quiz before requesting peer review repeatedly caught those gaps.
- When reading a migration script leaves its effects unclear, stepping through each command while watching files move between the old and new sites can make the changes easier to follow.

01 [0:22 ↗](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=22s)

### How do you keep up with code you did not write?

If an agent can produce code faster than you can read it, how do you remain an effective developer? Geoffrey Litt, a design engineer at Notion, opens with the premise that people still need to understand how code works. His audience largely agrees, though he acknowledges the selection bias. The pressure behind the question is real: Litt invokes agents landing 50,000-line pull requests as an illustration of output that humans struggle to keep up with, not as a measured benchmark.

Reading every line is only one way to build that understanding. An agent can also write an explainer, generate questions that expose gaps in your knowledge, or build a small environment where you can explore the system directly. The same ability that makes code production accelerate can produce teaching materials tailored to the code you need to understand.

![Slide titled “How I understand agent code” with three labeled examples: Code explainers, Quizzes, and Micro-worlds.](https://ai.engineer/api/talk-essay-media/f33678406ab4c55b7d3c912bcf0e10a14a8f21f48af41fd834d292da17a9748c)

Three ways to understand agent code: code explainers, quizzes, and micro-worlds.

[0:22](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=22s) [0:35](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=35s)

02 [2:28 ↗](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=148s)

### Correctness is only one reason to understand

The familiar reason for human review is verification. An agent proposes a change; a person checks whether it matches the specification, threatens production, or fits the architecture. These are substantial questions, but they largely lead to an acceptance or rejection decision. Understanding, in this model, is what lets the reviewer decide whether the result is correct.

Agents can increasingly ask those questions too. With an appropriate verification loop, they can check their own work and return a result that already satisfies the request. Litt welcomes that prospect: when the intention is clear, receiving a correct implementation is better than receiving an incorrect one. He expects the human role in correctness checking to decrease.

![Diagram with a faded person at a laptop and faded connecting arrows, beside a dark hard-hat figure with a circular arrow labeled “Correct?”](https://ai.engineer/api/talk-essay-media/28fbcc3e66872d4b147d5ee8df8acc2a462ff0508454faae1b7873c70ce0371f)

The correctness loop remains prominent as the human review loop fades.

[2:28](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=148s) [2:42](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=162s)

03 [3:52 ↗](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=232s)

### What you learn changes the next iteration

It does not follow that better automated verification removes the need for human understanding. Development is not a single loop ending in a verdict. **Understanding enables participation in the next loop.** When you examine a change, you come away knowing something you did not know before. That knowledge affects the next idea you have, the next question you ask, and the next direction you choose.

A rich mental model lets you recombine concepts quickly. You can imagine an alternative design or notice an opportunity without first asking another person or agent to explain every relevant part. Someone several layers removed from the implementation can still contribute, but the ideas available to them differ from those available to someone who understands the machinery. Better agents do not eliminate this connection between knowledge and creative agency.

Litt connects this to **cognitive debt**, a term he credits [Margaret-Anne Storey with popularizing](https://margaretstorey.com/blog/2026/02/09/cognitive-debt/) and which [Simon Willison has also discussed](https://simonwillison.net/2026/Feb/15/cognitive-debt/). Like technical debt, an understanding deficit may remain tolerable for a while. A vibe-coding session can appear to be going well until you realize you no longer know what is happening well enough to participate meaningfully. The system has advanced, but your model of it has not.

[3:52](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=232s) [4:02](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=242s)

04 [5:56 ↗](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=356s)

### Turn a diff into a lesson

Keeping up does not require abandoning agents or returning to an earlier pace of development. It requires treating understanding as a teaching problem. Education already offers methods for helping people acquire new conceptual structures. A raw diff supplies the changed material; it does not necessarily supply the explanation a particular reader needs. A useful design question is: what would an exceptionally good, personalized curriculum for this one change look like?

Litt’s [Explain Diff skill](https://gist.github.com/geoffreylitt/a29df1b5f9865506e8952488eac3d524), which he says he and coworkers use regularly, applies that question to code changes. His example is a game for drawing zen gardens. The change replaces a top-down view with an isometric perspective. The skill produces an explainer document, which can be HTML, Markdown, or a Notion page. Litt prefers the collaborative page because teammates can comment and discuss the explanation together.

The explanation begins before the change itself:

1. **Establish the background.** Introduce the game engine, coordinate system, and relevant subsystems so the reader has the prerequisites for understanding the change. Skip or tailor material the reader already knows.
2. **Build intuition before showing details.** Explain that the goal is to make the garden feel three-dimensional using 2D drawing tricks. Examples and a clear statement of intent give the reader something to attach the implementation details to.
3. **Expose the mechanism through interaction.** Let the reader drag rocks in a small simulation while watching their coordinates and painting Z layers change. The movement connects the visible result to the values that determine it.

The demonstrated simulation lives inside a Notion HTML block, a feature Litt describes as having launched that morning. Interactivity needs a reason to exist: changing a rock’s position is useful because it reveals coordinates and drawing order. A widget that merely adds activity can become distracting clutter. Used selectively, interaction can convey a relationship that is difficult to grasp from static pictures alone.

Only then does the explainer reach the code. **Literate code diffs** introduce each file with prose and arrange the walkthrough in an order that teaches the change, rather than simply listing files. The accumulated background, intuition, and commentary make the patch easier to follow. The result can also work away from the development environment: Litt sometimes prints these documents and reads them at a café, effectively studying a small textbook about a pull request.

[5:56](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=356s) [6:02](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=362s)

05 [10:05 ↗](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=605s)

### Test understanding before requesting review

A good explanation still leaves room for false confidence. Litt once sent a pull request to a coworker believing he had read and understood it. She asked a basic question, and he could not answer. Reading had felt like understanding without producing the knowledge he needed.

That failure connects to Andy Matuschak’s [Why books don’t work](https://andymatuschak.org/books/): readers can fail to notice what they have not understood. Matuschak and Michael Nielsen’s [Quantum computing for the very curious](https://quantum.country/qcvc) embeds recall questions in an essay and revisits them through spaced repetition, with email reminders bringing readers back. These checks make passive reading harder to mistake for learning, though remembering an answer is not itself a guarantee of understanding or permanent retention.

Litt’s explainers end with five medium-difficulty questions. His personal rule is to pass the quiz before sending agent-written code to teammates for review. He reports that it repeatedly catches gaps he otherwise would have missed. Litt calls the quiz a **speed regulator**. He [asks](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=687s), “How do we make sure we're not just moving at the speed of correctness but also of understanding?”

The published Explain Diff skill has HTML and Notion output versions. That makes the explanation-and-quiz workflow something a developer can adapt to their own working environment, rather than a practice tied to the particular garden demonstration.

06 [11:57 ↗](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=717s)

### Learn the machine by exploring its state

An explanation teaches from outside a system. A **microworld** gives the learner an environment to inhabit. Litt draws on Seymour Papert’s idea of Mathland: if children learn French by living in France, what environment would let them learn mathematics through similarly direct experience? Programming the Turtle robot to draw offered such an environment. The intended outcome was a change in the child’s understanding, not merely a working robot.

Litt encountered a similar need while implementing a Prolog interpreter for his own learning. He introduces Prolog as somewhat like a database query language. Written descriptions of its mechanisms could feel complicated even when the underlying idea became straightforward once it clicked. He wanted a representation that would help those ideas become intuitive.

He had **Claude** build an ephemeral debugger specifically for his interpreter’s internals. Scrubbing through a timeline exposes execution step by step, with the state visible at each point. He also added comments on the timeline so he could preserve observations and remember what he had been thinking. Program, stack, timeline, and notes become parts of one environment for investigating the machine.

![Slide titled “An interactive debugger for a Prolog interpreter,” showing green text on black with Program and Stack panels, a timeline, and populated notes.](https://ai.engineer/api/talk-essay-media/d4d7fb74105bf56f2bb50e10aa4298c368fa9f19c7bcc8fa77b73fd260f38437)

A Prolog debugger displays program code, stack state, a timeline, and step notes.

The debugger helped him fix individual bugs, but its value extended beyond each repair. While investigating a narrow failure, he developed a broader feel for how the interpreter behaved. Litt describes this as peripheral understanding: knowledge gained around the immediate task that would be missing if he simply delegated the fix and received the corrected code.

[11:57](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=717s) [12:06](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=726s)

07 [13:50 ↗](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=830s)

### Make a migration visible as it happens

A website migration exposed the same gap between an apparently successful result and a useful mental model. Litt asked Claude for a script to move his personal website from one framework to another. The script seemed to work, but reading it did not give him a feel for the transformation. Files had moved; he did not yet understand the process.

His next request was for something closer to a video game in which he could perform the port himself. The interface placed the old website on the left and the new website on the right. Each press of Next advanced the migration, displayed the commands being run, and made another part of the new site come to life. File trees below the previews showed files moving.

The interface preserved some of the learning benefit of doing the migration manually while removing much of the mechanical work. Instead of treating the migration as a single opaque operation, Litt could follow its sequence and connect commands to visible changes. This is a distinct use of agent-generated software: build code that helps a person understand other code. The microworld does not need to be a product intended for release; its purpose can be the understanding developed by its user.

[13:50](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=830s) [13:58](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=838s)

08 [14:58 ↗](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=898s)

### Let the team learn in the same space

Individual understanding is not enough when a team needs to invent and build together. Effective communication depends on shared concepts: names for system components, interface elements, and the ideas behind them. A team needs opportunities to develop those concepts collectively.

One approach Litt describes is a shared chat thread containing several humans and agents. A developer asks a product manager what users want from a feature; the product manager brings an agent into the conversation to help answer. Both people can see the questions, responses, and context as they develop. Litt compares this to moving from separate one-to-one conversations into Slack channels: more of the work becomes visible to everyone participating.

A collaborative document provides a second shared surface. When Claude produces a plan, a developer can leave a comment on the relevant passage and invite a teammate into the discussion. The question and its answer remain attached to the idea being discussed, rather than isolated in a local file or private agent conversation.

Litt says his team builds substantial amounts of code within Notion because that shared context is valuable. He describes support for bringing Claude and Cursor into Notion as having launched the previous week. Those relative launch dates are his account at the presentation; [Notion’s July 2026 release notes](https://www.notion.com/releases/2026-07-01) document both External Agents and the HTML blocks used earlier.

[14:58](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=898s) [15:16](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=916s)

09 [17:01 ↗](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1021s)

### Build tools that develop the person using them

Explanations, microworlds, and shared spaces point toward an ambition larger than understanding code. Preserving people’s ability to understand how things work requires deliberate choices about what computers do for them. Litt connects that ambition to the origins of personal computing and Alan Kay’s essay A Personal Computer for Children of All Ages.

The pictured children can look, to a contemporary viewer, like children watching videos on tablets. But in the vision Litt describes, they are playing a game and changing its code to learn physics. The computer’s purpose is to develop the children’s capabilities. Litt presents AI as an opportunity to return to that educational ambition after computing’s departures from it.

Easier code generation makes ephemeral interfaces, simulations, debuggers, and playgrounds more practical to create for a particular learning need. Their value lies in what becomes understandable through using them. This possibility revives an old goal of computing: tools should expand what people can think about and do. With deliberate design, AI can put people more deeply into the work, equipped to understand it and shape its next iteration.

![Slide stating that humans need to understand how things work and that the right tools can help us understand better than ever before.](https://ai.engineer/api/talk-essay-media/23322f862b9515a19d5de4b1f41dc7eeb694e1ee3d047a3beb2ecdd80de12676)

With the right tools, we can understand better than ever before.

[17:01](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1021s) [17:06](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1026s)

### Resources

#### From the talk

- [Explain Diff skills](https://gist.github.com/geoffreylitt/a29df1b5f9865506e8952488eac3d524) Repository [7:20](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=440s)
	HTML and Notion prompts for explaining code changes through background, intuition, code walkthroughs, and quizzes.
- [From technical debt to cognitive debt](https://margaretstorey.com/blog/2026/02/09/cognitive-debt/) Article [5:23](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=323s) 2026-02-09
	Margaret-Anne Storey's account of how rapid development can erode a team's shared understanding.
- [Simon Willison on cognitive debt](https://simonwillison.net/2026/Feb/15/cognitive-debt/) Article [5:31](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=331s) 2026-02-15
	Willison connects Storey's argument to his own experience with unreviewed generated code.
- [Why books don't work](https://andymatuschak.org/books/) Article [10:32](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=632s) 2019-05-11
	Andy Matuschak examines why reading can produce a misleading feeling of understanding.
- [Quantum computing for the very curious](https://quantum.country/qcvc) Article [10:43](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=643s)
	An interactive essay by Andy Matuschak and Michael Nielsen that embeds spaced-repetition recall practice.

#### Further reading

- [Understanding is the new bottleneck](https://www.geoffreylitt.com/2026/07/02/understanding-is-the-new-bottleneck) Article
	Litt's written companion to the talk, with teaching examples and links.
- [Notion External Agents and HTML blocks](https://www.notion.com/releases/2026-07-01) Documentation 2026-07-01
	July 2026 release notes covering shared Claude and Cursor workflows and interactive HTML blocks.

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=0s) [upbeat music] What's up? Yeah. Thank you for coming to the Design Engineering track at AI.

[0:16](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=16s) Is everyone having fun? [audience cheering]

[0:18](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=18s) Yeah.

[0:18](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=18s) Yeah, I think this is gonna be a great track, so get excited.

[0:22](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=22s) All right, let's get going. Um, my name's Geoffrey Litt. I'm a design engineer at Notion currently, and I'm here to drop a hot take for this room maybe.

[0:35](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=35s) I think it is still important for people to understand how code works. [audience cheering] [chuckles]

[0:42](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=42s) Now, some of you might agree, some of you might disagree. Let's actually, let's do-- let's try a poll. I'm curious for this room. Raise your hand if you agree with that opinion.

[0:50](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=50s) Okay, maybe some selection bias. Any brave-- Okay, raise your hand if you disagree with this opinion.

[0:55](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=55s) Get out!

[0:55](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=55s) Wow, okay. We, uh, [chuckles] maybe we'll do a debate later. Yeah. I was hoping we'd be at the AI Engineer conference, so we'd have more bo-- Okay. I might be preaching to the choir here.

[1:06](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=66s) You know, I think we-- the reality is, though, we are entering an era where this is a legitimate question that people are debating, right?

[1:13](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=73s) Agents are writing tons of code for us. They're landing fifty thousand line PRs, and it is getting harder to keep up. We all feel this.

[1:22](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=82s) Now, I think the good news is, there are lots of ways to understand.

[1:27](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=87s) The, you know, the days of just reading code line by line, that's not the only way anymore. And what the point of this talk is about is, I want to share with you a bunch of the practices that I use to understand the code that my agents are writing for me.

[1:42](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=102s) This includes things like explainer docs teaching me about how my code works.

[1:47](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=107s) My agents write quizzes for me to, to test my understanding. Am I still really in the loop? Am I keeping up?

[1:55](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=115s) I have agents build me microworlds that I can inhabit to get this intuitive sense of how my code works that's deeper and richer than just a written document. And I think all of these are really exciting new possibilities that are open-- opening up for AI to help us understand better, not worse.

[2:13](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=133s) And so that's what the point of this talk is gonna be about, and I hope I can leave you with some techniques that you can take home and use yourself.

[2:22](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=142s) By the way, my timer isn't running. If you could get that running, that'd be great, so I know if I'm blabbering.

[2:28](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=148s) Okay, but let's start-- Let's back up for a sec. Before we talk about how, let's talk about why. Why bother understanding? This is, again, it's a question now, right?

[2:37](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=157s) And I think a lot of people get this subtly wrong.

[2:42](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=162s) So what a lot of people think of why do humans still have to understand, they think we understand to verify. The agents do dumb stuff. We've all seen it, and your job as the human is to keep them in line, right?

[2:53](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=173s) Make sure they don't screw up. When people say things like, "Code review is the new bottleneck," I think that's the first thing that pops into people's heads is correctness, checking.

[3:05](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=185s) There's this mental model that's like, "Hey, the agent's gonna give you something, and what's your job? It's to ask, 'Is this correct?'" Now, correctness can have lots of definitions.

[3:15](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=195s) Does it match the spec doc you gave it? Does it take down production? Is it well-architected? But fundamentally, those are all kind of thumbs up, thumbs down decisions, right?

[3:26](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=206s) And the thing is, over time, we've all seen it, the agents are also able to ask these questions, and they're getting better at it. You give it the right verification loop, and over time, this is the reality.

[3:38](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=218s) The, the role of humans in correctness checking is decreasing. And you know what? I actually don't hate that. If I have a clear idea of what I want to do and the agent does it correctly, instead of coming back to me with an incorrect thing, that's great.

[3:52](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=232s) I'm, I'm into it. So then I think people extend this and say, "You know what? That means as the agents get smarter and smarter and smarter, we, we don't have to understand at all, right?

[4:02](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=242s) Get out of the loop, man. Run the loop." And that's where I think people miss something really important.

[4:08](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=248s) There is a deeper reason to understand what's going on, and that's understanding to participate

[4:15](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=255s) because here's the thing, it's not just one loop.

[4:19](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=259s) When you review what's happening and get in the loop, you come away changed. You understand something, and that understanding is what you take to the next loop, and the next, and the next.

[4:32](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=272s) Your understanding of what's going on is the foundation for you having that next idea and being an active creative participant in a project. I think probably you've all, you've all felt even before AI, you know, the difference of the kinds of ideas that someone can have when they really understand what's going on versus when they're a

[4:50](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=290s) few layers removed are different. Because when you have rich conceptual structures in your head that you can fluently recombine really fast without going out to, like, ask some, some agent or some human how it works, that gives you the ability to fluidly take creative leaps, and that's the human part of the work, coming up with the next

[5:08](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=308s) idea and the next idea. So this is actually the real reason I think understanding matters, and this is not something that we can just wash away with better agents because if we wanna be active participants, you still gotta do this.

[5:23](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=323s) There's a great term maybe some of you have heard called cognitive debt that I think really captures this spirit well. It's an analogy to technical debt popularized by the scholar Margaret Storey.

[5:31](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=331s) Simon Willison also blogged about it. And I love this idea because similarly to tech debt, you might get away with it for a little bit, but at some point you get burned if your understanding degrades.

[5:42](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=342s) And maybe you've felt this. I know I've felt it. You're vibe coding, things are going well, and then at some point you realize, "Wait, I have no idea what's going on.

[5:49](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=349s) I basically can't participate anymore," right? You've built up too much cognitive debt.

[5:56](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=356s) Okay, so maybe it sounds like all of you were already convinced. We agree. We need to understand.

[6:02](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=362s) But how, right? We don't wanna live in 2023. We are using agents to move fast, and it is harder and harder to keep up. How do we do it?

[6:13](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=373s) I think to answer this question, we should actually take a step back and a-ask a more fundamental question, which is: how do we understand stuff in general?

[6:25](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=385s) Plot twist, this is not the first time that any human has asked this question. [laughs] There is a field. It's called education. [laughs] Now, when you think education, you might think of bad memories from sitting in lectures or whatever, but I think we can do better.

[6:37](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=397s) We can take inspiration from the best ideas that have ever been invented in education and use them to stay in the loop and understand. So that's what this talk is about.

[6:46](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=406s) We're gonna talk about three techniques. First, explanations.

[6:53](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=413s) So when an agent writes some code, it's an opportunity for it to explain the work to you, right? And the most naive explanation is, "Hey, here's the code diff."

[7:00](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=420s) That's the raw change, the material of what happened. But we can do, I think, much, much better.

[7:07](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=427s) What would the best possible explanation be? Like, if you sent a team away for a year to come up with a personalized curriculum just to explain this one code change to you, what would that look like?

[7:16](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=436s) I think this is a very generative question to ask.

[7:20](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=440s) So I've done a bunch of attempts at this. One is this skill I wrote called Explain Diff, which I use every day, and a lot of my coworkers do as well, and I wanna walk you through it.

[7:30](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=450s) So we're gonna go through a little example here. I'm working on a video game where you draw zen gardens, kinda de-stress. You know, could all use it these days.

[7:39](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=459s) And we made a code change to change the perspective of the game from top-down to isometric. And I-- when I run my skill, it produces a code explainer doc.

[7:48](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=468s) This can be an HTML file. It can be Markdown. I like to put them in Notion because I work there, but also because it's then collaborative, so my team can comment on it and talk about it.

[7:56](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=476s) And here's how it looks. We start with background. We do not start with what happened in this change. It starts by teaching me, "Hey, here's how this system works.

[8:07](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=487s) Here's the game engine we're using. Here's the coordinate system, right? Here's the subsystems." It makes sure that I'm sort of being led up to the point where I can even begin to understand what's going on here.

[8:17](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=497s) Obviously, you can skip this if you already know. You can personalize it to what you already know.

[8:23](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=503s) Second important principle is intuition before details. So before we start, you know, looking at code and stuff, it says, "Hey, the goal of this commit is to make the garden feel three-dimensional using only 2D drawing tricks."

[8:36](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=516s) You can think of this sort of as like a well-written commit message, a little deeper. Give me examples. Give me a feel for the essence before, you know, you throw a bunch of code at me, right?

[8:45](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=525s) This-- By the way, this is good teaching. This is what, like, good math teachers do.

[8:51](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=531s) Third, interactive figures. So where it makes sense, give me things to fiddle with and try. So with this change, it was, like, changing how we draw rocks. So I can drag around rocks in this little simulation, and it shows me the coordinates that are happening, how the Z layers of the painting are changing.

[9:07](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=547s) This, by the way, is actually using a new feature that Notion literally launched this morning of HTML blocks in Notion pages so agents can put interactive simulations into your Notion pages.

[9:16](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=556s) Pretty cool. I think you have to be careful with interactivity. It can just be a crutch, and it can be kind of slop, to be honest. But used tastefully, it can provide an understanding that's hard to achieve with just static pictures.

[9:30](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=570s) Okay, then we finally get to the code, right? Show me the code. But we don't just throw a list of files in order. We do what we-- what I call literate code diffs.

[9:39](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=579s) Give me prose. Explain it to me in the right order. Tell me before each file what's going on. And when you accumulate all this stuff, it's much, much easier to follow than just a raw diff.

[9:50](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=590s) Whoops. In fact, I print these out and take them to the coffee shop sometimes and just read them.

[9:56](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=596s) I find it really beautifully ironic that AI is actually taking this process where I was-- used to be, like, glued to my computer and my IDE, and now I can go to the café, and it's like I'm reading a textbook about this PR.

[10:05](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=605s) It's really cool. Okay, so there is one problem, which is that reading is hard, and I am lazy. [laughs] People are lazy. You know, there was this one time when I sent a PR to my coworker that I thought I had read the thing, I thought I understood, and she asked me the most basic question.

[10:22](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=622s) And I was like, "Oh, no. [laughs] I don't know." I clearly hadn't understood, right? I had fooled myself. So I thought, "How can I create a system where that never happens again?"

[10:32](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=632s) For inspiration, I look to the work of the researcher Andy Matuschak, who has this great line: "Books don't work." What he means by that is, it's really easy to read a book and not realize you didn't understand it.

[10:43](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=643s) So the-- so he and his collaborator, Nielsen, tried this thing where in an essay, there are interactive spaced repetition quizzes that test whether you actually remember what you just read.

[10:52](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=652s) And this is cool. It'll actually keep emailing you the quiz to make sure you remember it forever. But this is nice because you cannot get through this essay without understanding it [laughs] or at least without remembering it.

[11:03](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=663s) That's what I do with my code explainers. At the very bottom, there's a quiz, five questions, medium difficulty. And my rule is I don't send code to, uh, others on my team to review unless I can pass the quiz about what my agents wrote.

[11:18](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=678s) And it might sound kind of silly, but you should try it. It really is shocking the number of times this has caught me and made, and made me realize I didn't understand.

[11:27](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=687s) I think of it as sort of a speed regulator. Everything AI is speed up, speed up, speed up. There's all these incentives to go faster. How do we make sure we're not just moving at the speed of correctness but also of understanding?

[11:36](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=696s) And the quiz is that speed regulator. That's a system I can use for that.

[11:42](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=702s) I did, uh, just put this skill on the internet, so yeah, photo moment. If you want the Explain Diff skill, uh, take that QR code, try it out, make it your own.

[11:49](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=709s) It's really simple, actually. There's two versions of that QR code, one that outputs HTML, one that outputs Notion.

[11:57](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=717s) Okay. Second technique, microworlds. What does that mean? So this takes inspiration from the educator Seymour Papert.[laughs]

[12:06](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=726s) real visionary who had this idea of living in Mathland. And what that meant was, hey, kids learn French from living in France. Where do they go to learn math?

[12:15](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=735s) Is there a Mathland where you can learn intuitively math just by being there? So he did these great things with, this is a, a robot called The Turtle that kids programmed to draw stuff.

[12:25](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=745s) But the point isn't making robots, the point is they actually learn math by doing that programming. The, the point isn't the robot, it's the kids that are changed.

[12:34](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=754s) So how could we apply this to understanding code?

[12:38](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=758s) Here's one example. Last year, I was trying to implement, um, for my own learning, this interpreter for a programming language, Prolog, which is, think of it a little bit like a database query language.

[12:47](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=767s) And there's all these parts of it that look like this, where when you read them on Wikipedia, they seem really complicated. And then when you actually get what's going on, it's like, wait a second, that wasn't that hard to understand.

[12:56](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=776s) It just felt hard when I read it that way, right? How could we make it click more for my brain?

[13:02](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=782s) So I had Claude make me a microworld. This is a debugger, ephemeral UI that was built specifically to visualize the internal implementation of my programming language. What's happening here is that I'm scrubbing through a timeline that's running step by step, what's my interpreter doing?

[13:18](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=798s) It's visualizing all the state at every step. So I can kind of open the hood and see what's going on and start feeling it, you know?

[13:25](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=805s) And yes, I can u- I use this to fix bugs. I even added a little, um, [smacks lips] hard to see here, but there's a commenting feature where I can leave comments for myself on the timeline so I remember what I was thinking.

[13:36](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=816s) And I use this to fix, fix narrow bugs, but also, as I was fixing the bugs, I was getting a feel for the machine, right? That's something that if you just have an agent to go fix the bug, you don't get that peripheral vision.

[13:46](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=826s) If you live in a microworld, you do.

[13:50](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=830s) Another example, um, I was migrating my personal website from one framework to another, and first thing I did, I had-- I said, "Claude, write me a script to do it."

[13:58](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=838s) It did this. It seemed like it worked, and I read the script and I was like, "Ah, I don't know." Like, I, I just don't have a feel for what it's doing.

[14:06](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=846s) A bunch of files went a bunch of places it seems, right?

[14:10](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=850s) So what I did is I said, "Hey Claude, make me essentially a video game where I do the port myself." And the way this works is old website on the left, new website on the right.

[14:18](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=858s) I just click a button, next, next, next, and at each step it says, "Here's the commands I'm running." Your new website's coming to life step by step. You see it.

[14:26](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=866s) There's actually file trees down there where you can see files moving. And it's-- the, the result is it's kind of like if I did it manually, but I'm just clicking a button.

[14:35](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=875s) So I'm getting some of the benefit of doing it iteratively without the pain.

[14:42](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=882s) And I think the big takeaway here is agents can write code to help us understand code, where the point isn't building software to ship, it's building these little microworlds for us.

[14:51](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=891s) It's the Mathland, right? It's, it's a, it's a simulation of just this thing.

[14:58](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=898s) Okay. Quickly, the last topic, shared spaces. So far we've-- this has all been about me, solo understanding. But a lot of the time, I think the challenge is actually you're working on a team, and your whole team needs to understand together so you can actually jam and have creative ideas together.

[15:16](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=916s) We think a ton about this at Notion.

[15:19](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=919s) We believe that, you know, the shared understanding that exists between you and someone else is what lets you communicate effectively, whether that's names for parts of a system. It could be names for UI elements or concepts, right?

[15:33](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=933s) So we, we think a lot at Notion about how do you make tools that enable collective understanding.

[15:38](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=938s) Some things we're exploring, can you have multiplayer chat threads between multiple humans and agents together? So here, you know, I might ask a product manager on my team, "Hey, you know,

[15:49](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=949s) what, what are users asking for with this feature?" And she might say, "Hey, I don't know. Let's ask a different agent." And that agent comes in and talks to us.

[15:57](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=957s) And what's happening here is that instead of me and my PM both talking to our own agents, we're in a shared space. We can see each other's communication. It's kind of like, you know, going from one-on-one conversations to Slack channels, you know?

[16:09](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=969s) You see more of the behavior happening together, and you understand together.

[16:14](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=974s) Also, having documents that you can talk about together is a really powerful primitive. Here, you know, Claude made us a plan.

[16:21](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=981s) What if I have a question about that that I wanna discuss with my team? I can just leave a comment because this is in a collaborative space, not on my computer locally.

[16:29](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=989s) And then I can ask, "Hey, you know, what do you think about this?" And my teammate can chime in and, and we can talk about it right there, right?

[16:35](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=995s) I think having these spaces for shared discussion around ideas with our agents is really powerful for building up that collective understanding.

[16:44](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1004s) This, by the way, um, we just launched last week, the ability to bring coding agents into Notion, so Claude and Cursor can now live in Notion. And our team actually builds a lot of our code in Notion itself, mainly because of these benefits, because having it in a shared space is just so valuable.

[17:01](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1021s) Okay, so we've talked about these three techniques, and I wanna bring it back to the beginning.

[17:06](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1026s) You know, I think at the beginning I said it's important for humans to still understand how the code works, right? But I actually think it's much bigger than that.

[17:16](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1036s) I kinda think it's just important for humans to still understand how everything works. [laughs]

[17:22](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1042s) And maybe, you know, you all agree it sounds like. But this, I think, is being called into question now and is something we actually have to actively fight for.

[17:30](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1050s) The thing is, this is not a new battle. It actually hearkens back to the very origins of our field.

[17:36](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1056s) Alan Kay is one of the pioneers of personal computing, co-inventor of the modern GUI. And literally fifty years ago, he wrote this essay that I find very prescient, called "A Personal Computer for Children of All Ages."

[17:48](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1068s) It looks like two kids on iPads watching YouTube or something, [laughs] right? It's kinda crazy. This is fifty years ago, his vision. But that's not YouTube on the iPads. What he envisioned is, hey, these kids, they're playing a video game and they're modifying the code as they play it to learn physics.

[18:03](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1083s) So the point isn't the computer, it's the kids. The, the point of computers was to level us up as humans, right? And Alan has talked a lot about how it kinda feels like at some point computers detoured a bit from that vision.

[18:16](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1096s) But I think the exciting thing is maybe now's the time to bring that back.

[18:20](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1100s) Here's kind of the meme version of that. [laughs]

[18:23](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1103s) I think with AI, a lot of people are waking up to, oh my gosh, code is free. We can make ephemeral UIs, dynamic simulations to understand concepts. We can make debuggers, playgrounds.

[18:34](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1114s) And it's like, yes, that's great, and it's actually not a new idea. Like, this was the goal all along. And so I think the optimistic thing that I find really exciting is,

[18:45](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1125s) hey, it's still really important to understand how things work.

[18:48](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1128s) And with the right tools and the right mindset and the right creativity, we can actually understand better than ever before, not less. With AI, we can kind of empower ourselves more, not just taking ourselves out of loops, but actually putting ourselves more deeply in loops than we ever have before.

[19:05](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1145s) And I think that's a really exciting prospect, and I hope it's something that we all together as an industry figure out.

[19:12](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1152s) That's all I have for you today. Thank you so much. [audience applauding] [upbeat music]
