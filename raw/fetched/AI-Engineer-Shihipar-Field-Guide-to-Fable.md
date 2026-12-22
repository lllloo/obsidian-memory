---
title: "Field Guide to Fable"
description: Thariq Shihipar 說明 Fable 如何改變 agentic coding：更好的工具與較輕的限制、刻意的探索，以及實作變快後的取捨
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/9fubhllmsBU-field-guide-to-fable
published: 2026-07-07
tags:
  - claude-code
  - coding-agent
---

> [影片](https://www.youtube.com/watch?v=9fubhllmsBU)，上架日以台灣時間計。場次：AI Engineer World's Fair 2026（2026-06-29 至 2026-07-02）。AI Engineer 官方閱讀頁由 defuddle 轉存，Related talks 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://assets.ai.engineer/sites/aiecode2025/knowledge-corpus/objects/sha256/ed/edda4050c25eff4c6ef4df89167c2302ca6a097573da8704a22bbadd8b33e7b1.json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/9fubhllmsBU/hqdefault.jpg)

## Slide chapters

39 slide and demo groups · Timestamps are approximate.

![Illustrated map with branching paths leading toward flags and landmarks.](https://assets.ai.engineer/sites/aiecode2025/sha256/e61bcdd0b7e529d44715e6b1a95e9ab3ff7c9863fec0115b97571e1e8ad1c752.webp)

The Map is Opening Up 1:48 Fable feels like an RPG after the tutorial: the map opens into many paths to explore, which can also feel intimidating.

![Title slide with a stylized map and route.](https://assets.ai.engineer/sites/aiecode2025/sha256/95b04febe1b65eb98d7a33c209a4a7ed278d9071e3072804984ae4a94502665c.webp)

A Field Guide to Fable 2:04 The speaker introduces a guide to working with a new class of models, illustrated as a route across a map.

![Agenda listing Unhobbling Claude, Finding your Unknowns, Dealing with the Grief, and Being Unreasonable.](https://assets.ai.engineer/sites/aiecode2025/sha256/e388a6980daf12f8111692a3bd96e32947e09d159ded98ca81901e22a9d8395d.webp)

A Field Guide to Fable: Four Parts 2:08 The speaker condenses a series of articles into a four-part guide to working with a new class of models, starting with unhobbling Claude.

![Orange section slide with a jumping figure.](https://assets.ai.engineer/sites/aiecode2025/sha256/6620c49b6a6c2085afcbcee3d2409ac80a045925007fb46f116cd7e5fc76df86.webp)

Part 1: Unhobbling Claude 2:32 The first part introduces unhobbling Claude, with a figure leaping upward.

![The statement appears beside an illustration of a growing plant.](https://assets.ai.engineer/sites/aiecode2025/sha256/8a52ed49ff30ac4732149c5d29cce6bbbe0d48aae6d267823e410518da369257.webp)

Models are grown, not designed 2:37 Models develop through data, feedback and compute, and people learn about them through use. A growing plant stands beside a faint drafting grid.

![Text says that people contain models through the harness and the way they prompt them.](https://assets.ai.engineer/sites/aiecode2025/sha256/9b8e13c42ea0760b272df2930a7341e151962d9b7dffd40b836dae3653fe5bc3.webp)

What contains models is us 3:05 The harness and prompts we choose reflect our understanding of Claude. The speaker argues that understanding it better can help unleash it.

![A slide shows a social post containing an AI response that incorrectly claims no Pokémon names end in “aw”.](https://assets.ai.engineer/sites/aiecode2025/sha256/cec754f32630e3c0001ae47cc4462a12a28658e16cd09ab6da6511acc58380f6.webp)

Pokémon names ending in “aw” 3:38 A chat response suggests Oshawott, then claims no official Pokémon has an English name ending in “aw.” The speaker says Croconaw and Drednaw do.

![A Claude Code terminal shows a script finding Croconaw and Drednaw among Pokémon names ending in “aw”.](https://assets.ai.engineer/sites/aiecode2025/sha256/d8c8fcc38fd2a4bcfe35d535a0179739ea873d2e0b04b9ac3504ecaf4d48268c.webp)

Filter Pokémon names with a script 4:09 Claude Code fetches the Pokémon list and runs a Python script to check every name. Of the 1,350 entries in this demo, just two end in “aw”: Croconaw and Drednaw.

![The slide says Claude gets smarter in spiky ways, beside a drawing of a climber beneath an overhang.](https://assets.ai.engineer/sites/aiecode2025/sha256/408491d4309096d331657fdd8c28f588ac797dbef10f5a8d16a9d80a7ca111bf.webp)

Capability overhang 4:21 Claude gets smarter in uneven ways: code execution lets it fetch Pokémon names and filter for the two ending in “aw.” A climber beneath an overhang illustrates the capabilities still to discover.

![A diagram progresses from chat needing context, to Claude Code executing tasks, to Claude Tag acting proactively.](https://assets.ai.engineer/sites/aiecode2025/sha256/db7ac611de458d71d9163f0c48fd067da738e82896633eec29b35221d34c9a83.webp)

The evolution of agents 4:53 Chat relies on supplied context; Claude Code uses tools to build and search its own context. Claude Tag adds the ability to wake itself up and work proactively.

![The slide states that 80% of the Claude Code system prompt was removed, beside a crossed-out document illustration.](https://assets.ai.engineer/sites/aiecode2025/sha256/1fe58a78bb1039c700dcfb9b64d9c5215884cdc2bea426c3709115e50d0f01e7.webp)

Claude Code system prompt reduction 6:00 The team removed 80% of Claude Code’s system prompt, illustrating how a model’s needs change over time.

![A three-stage diagram compares small prompts with few tools and many examples, large prompts with many tools and examples, and smaller prompts with tool search and no examples.](https://assets.ai.engineer/sites/aiecode2025/sha256/b3ade664323f474f152de721836c0924cf611e4809395b9310d48b3dd960bbfe.webp)

System prompt design 6:11 The design moved from a small prompt with few tools and many examples to a larger prompt, then to a smaller prompt with tool search and no examples. The speaker says examples can constrain newer models’ imagination.

![Three stages progress from calling a question tool to interviewing the user and building an interview.](https://assets.ai.engineer/sites/aiecode2025/sha256/8fa930105f670ea0af8c669f3e0c82faf6e59b854a90dad42be3e5bc044460a2.webp)

AskUserQuestion 7:02 The speaker traces AskUserQuestion from Opus 4 barely calling the tool to Opus 4.5 interviewing users. With Opus 4.8 and Fable, they can build an HTML report with questions embedded.

![A diagram progresses from Markdown for itself to Markdown for you and HTML for decisions.](https://assets.ai.engineer/sites/aiecode2025/sha256/ee2dcd89d1fc94b4d15fe2866f4417c84c82870f789debcc07f7205776069ee8.webp)

How Claude communicates: Markdown to HTML 7:57 Claude’s output progresses from Markdown for the model to plans users can understand, then to in-depth HTML reports that support decisions.

![A dark slide compares the subject to biology rather than physics and references On the Biology of a Large Language Model.](https://assets.ai.engineer/sites/aiecode2025/sha256/7571096b9002a577d88a9f0c71d77e974e1c55c6abde2d2d252ba1758c733765.webp)

Closer to biology than physics 8:26 The speaker encourages treating Fable as an empirical, organic system: its rules are not fully known, so users build intuition through experience. The slide points to Anthropic’s paper on the biology of a large language model.

![Part 2 title slide with a figure holding a light among question marks.](https://assets.ai.engineer/sites/aiecode2025/sha256/535503256b458d328741582be0bbd1399d931cc0729bd2f077ee797824b60d58.webp)

Finding your Unknowns 9:03 Part 2 turns from unhobbling Claude to unhobbling yourself when working with Fable, illustrated by a figure holding a light among question marks.

![The title appears beside an illustration of a path through a circular map surrounded by darkness.](https://assets.ai.engineer/sites/aiecode2025/sha256/a0f455bba7bd79a8d181c758dd8b491902d4b55e35572e659b1eb17cdb557bb6.webp)

The Map is not the Territory 9:15 The speaker calls the plan, prompt, and spec a map of the codebase and its real-world constraints. An unknown is a decision Claude encounters in the territory that the map does not specify.

![A statement says Fable is bottlenecked by the speaker's ability to match the map and territory and find their unknowns.](https://assets.ai.engineer/sites/aiecode2025/sha256/c7387f31a004b3c4b95fbdcdc381da8b4b383c60683d6681c75fe7e1630e73f2.webp)

Finding my unknowns 9:59 The speaker sees finding unknowns as a bottleneck for Fable: its broad traversal can encounter decisions they have not specified.

![A four-quadrant matrix prompts the viewer to consider known knowns, known unknowns, unknown knowns, and unknown unknowns.](https://assets.ai.engineer/sites/aiecode2025/sha256/e985695364205e0801b4bdc78263f4284dae9d74a74776c29d68aa6e704a05ab.webp)

The Unknown Matrix 10:11 The matrix separates what you want and what you haven't figured out from assumptions too obvious to write down and questions you haven't considered. The speaker uses it to identify gaps that could change a prompt.

![Dark slide reading “Use Claude to find your Unknowns.”](https://assets.ai.engineer/sites/aiecode2025/sha256/9f81b130210aece32204692922408eb85fd6d9df308e69e597f200a7eda82eea.webp)

Use Claude to find your Unknowns 10:47 Claude or Fable can help uncover things you haven't considered that could change how you prompt.

![Example prompt asks for a blindspot pass to uncover unknowns when adding an authentication provider.](https://assets.ai.engineer/sites/aiecode2025/sha256/3727dba2263fcc303a8fbe1b46c90d4043692d1a8cc114038e1a06dc154262b2.webp)

Blindspot pass 10:58 A blindspot pass asks Claude to surface unknowns before adding an auth provider. The speaker suggests it might inspect the auth module or other context for gotchas.

![Example prompt requests four different dashboard design directions to react to.](https://assets.ai.engineer/sites/aiecode2025/sha256/c1e0705ce0d3da26c1d1799637f7dc9a77079bc66ffdfc5d7ce2244d8bb56420.webp)

Brainstorms and prototypes 11:50 Ask for four wildly different dashboard designs, then react to them. The examples help surface preferences that are hard to describe in words.

![Example prompt requests one question at a time, prioritizing answers that would change the architecture.](https://assets.ai.engineer/sites/aiecode2025/sha256/ddcded2c7ed4d0ccea5ac03e68bd2449dc97092549f9bc80a70d49ada0fd1afb.webp)

Interviews 12:27 Ask Claude to interview you one question at a time about gaps in your spec. Give it some context about the project and have it start with questions whose answers could change the architecture.

![Example prompt asks to reimplement a Rust rate limiter’s backoff behavior in a TypeScript API client.](https://assets.ai.engineer/sites/aiecode2025/sha256/a3c6fcb5eca800b3b84e9463feb65b661a88ba8418cadbda6e6f4c3398eb7edd.webp)

References 12:57 Give the coding agent existing code as a reference: this prompt asks it to carry a Rust rate limiter’s backoff semantics into a TypeScript API client.

![A prompt recommends recording deviations from a plan in implementation notes.](https://assets.ai.engineer/sites/aiecode2025/sha256/2d8f5ef1dd57d13746d546068bf9c858411d073df68489012ca3281067e3a51d.webp)

Implementation notes 13:34 When an edge case forces Fable off plan, ask it to take the conservative option, record the deviation in implementation-notes.md and keep going. You can review what changed and why afterward.

![A prompt requests an HTML report explaining changes and a quiz to check understanding.](https://assets.ai.engineer/sites/aiecode2025/sha256/998ca9bd386079a229fadbe174023f33b9e17e06c8e4c0321e3c26a029bea125.webp)

Quizzes 13:57 Ask Fable for an HTML report explaining what changed and why, with a quiz you have to pass at the bottom. The speaker uses it to check whether they can explain the work when opening or merging a pull request.

![Text says the most important part of working with Fable is staying in the loop, beside a circular person-and-terminal diagram.](https://assets.ai.engineer/sites/aiecode2025/sha256/02ac0fa58d4dc0ee3c8bea29dd898ac2e488d1a9387492986d4a7a8395fd09bd.webp)

Staying in the loop 14:14 Arrows run from a person to a terminal and back again. The speaker’s central advice for working with Fable is to keep checking that you understand the work and that it matches what you wanted.

![Part 3 title slide with a figure walking toward an opening.](https://assets.ai.engineer/sites/aiecode2025/sha256/f93ec8f43fe5a53ef6bf57f5b2f2021bdf0e41e2a87a9c9b896297a100416204.webp)

Dealing with the Grief 14:28 Part 3 turns from practical tips to the speaker’s first experience with Fable and the surprising sense of loss that came with the gains.

![The phrase appears beside an illustration of two people at computers, captioned as a 2019–2024 startup with about 30 people and 12 engineers.](https://assets.ai.engineer/sites/aiecode2025/sha256/6ee56d0adea3341bfeeccbb63b157d29421fa4f1a093361d3a71e08fd59bc2f5.webp)

The past is a foreign country 14:44 At a 30-person YC startup, roughly 12 engineers had to choose between speeding up the app and prototyping a feature. Revisiting the codebase a couple of weeks before the talk, the speaker found they could do in hours what would once have taken weeks.

![Text asks how one can avoid laughing or almost crying when work that took weeks can now be done in hours, beside an hourglass illustration.](https://assets.ai.engineer/sites/aiecode2025/sha256/dae96717eecf098fc802a5259be83694cec7f6c10bd6cb990e2d6f763a76e4d1.webp)

Hours instead of weeks 15:16 Work that might have taken weeks now takes the speaker hours. The speed makes them laugh and almost cry. They loved holding a whole codebase in their head, but they also remember late nights debugging and weeks of failed attempts.

![Slide says most projects fail and most startups go bankrupt, adding that failure is like water to us.](https://assets.ai.engineer/sites/aiecode2025/sha256/349324f70a76a07abc8f7dfd25b3c4b0fe07cfebc9f6325fc4a39db92bebbc97.webp)

Most projects fail 15:48 The speaker recalls late nights debugging and weeks of work without getting things to run. The waves beneath the text capture how familiar failure had become, like water to a swimmer.

![The words “The only way out is through” appear beside a swimmer heading toward a rising sun.](https://assets.ai.engineer/sites/aiecode2025/sha256/15b9e8bcb1c0f38a6c4dd4767ca19c6af89e52dfefdc81417038f402b9eb1880.webp)

The only way out is through 16:06 A swimmer heads toward the sun. For the speaker, learning to code with agents and Fable means staying involved, working through the difficulties and removing obstacles as they arise.

![Section title “Being Unreasonable” beneath an illustration of a person on a ladder reaching for a star.](https://assets.ai.engineer/sites/aiecode2025/sha256/0a0fb75a1897833636fa9af7b797c82b14574bc027bb1529401d804b6f439ed3.webp)

Part 4: Being Unreasonable 16:29 A figure reaches for a star from the top of a ladder. The final section introduces a habit the speaker values at Anthropic, questioning whether competing priorities really require a tradeoff.

![Slide says “Tradeoffs are not real” beside a downward dotted curve and a rising red dotted line.](https://assets.ai.engineer/sites/aiecode2025/sha256/9632d9c1f49339b77613006b2bdf9f79af9be567a22d1c52f9e8da0362adb1ce.webp)

Tradeoffs are not real 16:37 A red path breaks away from the downward curve toward a point higher on both axes. The speaker suggests trying to accomplish all the priorities and letting experience reveal which tradeoffs are unavoidable.

![A triangle connects Good, Cheap and Fast, with a check mark at each corner and a red diagonal stroke across it.](https://assets.ai.engineer/sites/aiecode2025/sha256/40f1d1f75ef352b1768168bf0b75e1ab89c0ddb33213a1021a17a3785471004f.webp)

Good, Fast, Cheap — Pick Three 17:15 Green checks mark all three corners of the triangle. The speaker argues that Claude and Fable give teams reason to aim for quality, speed and low cost together before assuming one has to give.

![Slide says the only way to prove agents work is to do the best work of our lives faster than ever before.](https://assets.ai.engineer/sites/aiecode2025/sha256/0d14919a1198e6b3a00aa3df3cfd34df0d207b29386cfffbc9a33d8dbef27cd0.webp)

The only way to prove that agents work 17:40 The speaker sets a high bar for agents. They should help people do their best work faster. The personal test is whether greater productivity leaves more time for the people they care about.

![The statement appears above two rows of dots, with two red dots highlighted.](https://assets.ai.engineer/sites/aiecode2025/sha256/9cbc9c6ecbe1227f1a7fbb90d0738bb785848e1dbda3072e595b2a1f49412797.webp)

Building is easier, generating value is still hard 18:21 Only two dots stand out in red across two rows of gray, and the last one is circled. The speaker says it can take many attempts to find something valuable, even as building gets easier.

![A winding path leads toward a grid of dots, several highlighted in red.](https://assets.ai.engineer/sites/aiecode2025/sha256/0296519563ab25d6e2b60fd1b754dd90510a0dce1eb4330a703156d5cbee2686.webp)

Go explore. Make it real. 18:58 A winding trail leads toward a grid of possibilities, with one red dot circled. The speaker closes by encouraging the audience to explore, try enough ideas to find something valuable and make it real.

![AI Engineer World's Fair logo on a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/8206e4325839827425874ea5062fd54cd9338a40bc7e59f0fea1f552f0ce359d.webp)

AI Engineer World's Fair 19:19 The AI Engineer World’s Fair logo and event website close the talk as applause gives way to upbeat music.

Read the talk

## A Field Guide to Fable: Uncover Capability, Surface Unknowns, and Rethink Engineering Tradeoffs

![Selected presentation frame from Field Guide to Fable — Thariq Shihipar, Anthropic at 145 seconds](https://ai.engineer/api/talk-essay-media/d55b0581b024f422585b665de2c0dca6818e7f8e05c4b344f979ce62f6edfc44)

A Field Guide to Fable: Uncover Capability, Surface Unknowns, and Rethink Engineering Tradeoffs

Thariq Shihipar explains how Fable changes agentic coding: better tools and lighter constraints expose latent capabilities, deliberate discovery keeps humans informed, and faster implementation makes ambitious work possible without making value creation automatic.

From a talk by [Thariq Shihipar](https://ai.engineer/speakers/thariq-shihipar)

At a glance

### Ideas worth remembering

- **Capability overhang** emerges when a model can accomplish more with the right harness, environmental access, and code execution than it can through unsupported conversation alone. [3:06](https://www.youtube.com/watch?v=9fubhllmsBU&t=186s)
- Reevaluate prompts and tools as models change: newer systems may benefit from fewer examples, fewer restrictive instructions, and more useful context. [5:14](https://www.youtube.com/watch?v=9fubhllmsBU&t=314s)
- Use the **map-versus-territory** framework to distinguish explicit requirements, recognized uncertainties, unstated assumptions, and issues nobody has considered. [8:33](https://www.youtube.com/watch?v=9fubhllmsBU&t=513s)
- Surface missing information through **blind spot passes**, contrasting prototypes, targeted interviews, and concrete reference implementations. [10:38](https://www.youtube.com/watch?v=9fubhllmsBU&t=638s)
- Maintain human accountability with **implementation notes** that document unexpected decisions and follow-up quizzes that verify understanding before a PR is created or merged. [13:31](https://www.youtube.com/watch?v=9fubhllmsBU&t=811s)
- When building gets faster, options that once competed for engineering time may all become feasible. **Value creation** still requires experimentation and judgment about which options are worth pursuing. [15:39](https://www.youtube.com/watch?v=9fubhllmsBU&t=939s)

01 [0:33 ↗](https://www.youtube.com/watch?v=9fubhllmsBU&t=33s)

### Model capability depends on the environment around it

![Selected presentation frame from Field Guide to Fable — Thariq Shihipar, Anthropic at 260 seconds](https://ai.engineer/api/talk-essay-media/40274749877019c349c095bd0b7795a18a3d86794aefd95d2a99a5c3d7304671)

Model capability depends on the environment around it

Thariq Shihipar, who works on Claude Code at Anthropic, frames Fable as an opening of possibilities that can feel exciting and disorienting. His field guide organizes that challenge around four ideas: **unhobbling Claude**, identifying unknowns, confronting the emotional consequences of changing how we code, and becoming less willing to accept inherited assumptions about tradeoffs. [0:33](https://www.youtube.com/watch?v=9fubhllmsBU&t=33s)

His starting point is that models are developed through data, feedback, and compute, while their practical behavior is also shaped by the **harness** and prompts surrounding them. Those surrounding choices encode our current understanding of the model, which means they can limit what it can accomplish. Improving the harness is therefore not merely a usability exercise: it can expose abilities that existing interaction patterns leave inaccessible. [1:46](https://www.youtube.com/watch?v=9fubhllmsBU&t=106s)

Shihipar calls the mismatch between latent and accessible ability **capability overhang**. In his example, a chat model struggles with a constrained question about Pokémon names, while Claude Code can fetch the relevant names, write a script, and filter them. The important mechanism is not perfect recall inside a conversation; it is the combination of a model with tools that let it gather evidence and execute a reliable procedure. [3:06](https://www.youtube.com/watch?v=9fubhllmsBU&t=186s)

The same distinction applies to coding. Instead of assuming progress requires a context window large enough to contain an entire codebase, Claude Code can use bash and environmental access to search for and assemble its own working context. Shihipar also points to proactive, multiplayer work in Claude Tag as another change in the interaction model, distinguishing agents that can initiate work from systems that act only after a user prompt. [4:13](https://www.youtube.com/watch?v=9fubhllmsBU&t=253s)

### Turning capability overhang into a reliable procedure

**Naming question** Find Pokémon names ending in AW

**Fetch names** Retrieve every Pokémon name

**Write script** Create an executable filtering procedure

**Filter results** Identify names ending in AW

Tool access converts a constrained naming question into an executable retrieval-and-filtering workflow.

Read the diagram as text
- **Naming question.** Find Pokémon names ending in AW
- **Fetch names.** Retrieve every Pokémon name
- **Write script.** Create an executable filtering procedure
- **Filter results.** Identify names ending in AW
- Naming question → Fetch names: retrieve relevant data.
- Fetch names → Write script: write filtering code.
- Write script → Filter results: execute the filter.

02 [5:14 ↗](https://www.youtube.com/watch?v=9fubhllmsBU&t=314s)

### Update the harness as the model changes

![Selected presentation frame from Field Guide to Fable — Thariq Shihipar, Anthropic at 406 seconds](https://ai.engineer/api/talk-essay-media/4c5e5b67e6e626d2cc282eff6bc3b318d8800a0de3803420d1e6e6a4689514c6)

Update the harness as the model changes

A harness that helped one generation can become restrictive for the next. Shihipar says the Claude Code team recently removed **80 percent of its system prompt**, describing a progression from small prompts with few tools, to larger prompts with extensive instructions and examples, and then back toward smaller prompts for newer models. The practical lesson is to reevaluate scaffolding against observed behavior rather than preserve it simply because it previously worked. [5:14](https://www.youtube.com/watch?v=9fubhllmsBU&t=314s)

For this newer class of models, examples can narrow the space of possible solutions because the model may be more imaginative than the examples supplied to it. Shihipar recommends providing **context rather than excessive constraints** and avoiding blanket prohibitions that earlier models needed. This is not a claim that all structure is unnecessary; it is an argument that the useful balance between instructions, examples, and freedom changes as capabilities change. [6:22](https://www.youtube.com/watch?v=9fubhllmsBU&t=382s)

The evolution of the ask user question tool illustrates how interaction patterns can expand unevenly. Shihipar says Opus 4 struggled to call the tool reliably, Opus 4.5 could interview a user about a specification, and Opus 4.8 and Fable could generate an HTML report with embedded questions. Outputs likewise progressed from Markdown, to plans intended for human understanding, to more detailed HTML reports. [6:22](https://www.youtube.com/watch?v=9fubhllmsBU&t=382s)

Shihipar describes this process as closer to **biology than physics**: empirical and organic, with useful intuitions but without a complete set of established rules. That characterization places a limit on prescriptive guidance. Engineers should expect to discover effective interfaces through experimentation with actual model behavior rather than assume a single permanent prompting formula. [7:26](https://www.youtube.com/watch?v=9fubhllmsBU&t=446s)

03 [8:33 ↗](https://www.youtube.com/watch?v=9fubhllmsBU&t=513s)

### Find the gaps between the specification and reality

![Selected presentation frame from Field Guide to Fable — Thariq Shihipar, Anthropic at 658 seconds](https://ai.engineer/api/talk-essay-media/1ceb669e4ffaf1d69d3cfb1703f7214a37770f13eb29df64fbe7a46005bd6f64)

Find the gaps between the specification and reality

Shihipar distinguishes the **map** from the **territory**. The map is the prompt, plan, or specification in the developer’s mind; the territory is the real codebase and its constraints. An unknown appears whenever the agent encounters a decision point in the territory that the map did not describe, and a more capable agent can encounter more such decisions precisely because it can traverse a larger problem space. [8:33](https://www.youtube.com/watch?v=9fubhllmsBU&t=513s)

He groups these gaps into **known knowns**, **known unknowns**, **unknown knowns**, and **unknown unknowns**. Known knowns generally appear in the prompt; known unknowns are recognized but unresolved questions; unknown knowns are assumptions or preferences that feel too obvious to write down; and unknown unknowns are considerations that have not entered the developer’s thinking at all. This framework shifts the bottleneck from merely producing code to identifying which decisions the agent cannot safely infer from an incomplete specification. [9:34](https://www.youtube.com/watch?v=9fubhllmsBU&t=574s)

One practical technique is a **blind spot pass**. Before working with an unfamiliar authentication provider, for example, Shihipar suggests having the model inspect relevant modules and available contextual sources, such as a Git diff or Slack, to uncover recurring pitfalls and missing knowledge. He presents the same approach as useful beyond software, including learning about color grading for video editing. [10:38](https://www.youtube.com/watch?v=9fubhllmsBU&t=638s)

For preferences that are easier to recognize than articulate, Shihipar recommends **brainstorms and prototypes**. A model can create an HTML page presenting four substantially different dashboard design directions, giving the developer concrete alternatives to react to. The mechanism is not that the model magically knows the desired design; it helps transform tacit preferences into explicit guidance through comparison. [11:36](https://www.youtube.com/watch?v=9fubhllmsBU&t=696s)

04 [11:36 ↗](https://www.youtube.com/watch?v=9fubhllmsBU&t=696s)

### Keep the human informed before, during, and after implementation

![Selected presentation frame from Field Guide to Fable — Thariq Shihipar, Anthropic at 853 seconds](https://ai.engineer/api/talk-essay-media/21812383071a503a988bb9ac4240cc1a3df50fd99dceeb0d72d4ea2175a33092)

Keep the human informed before, during, and after implementation

Once an initial direction exists, Shihipar recommends having the model conduct an **interview** to uncover decisions that remain unspecified. Supplying context about the person, the work, and the project’s current stage improves the usefulness of the questions, and directing the interview toward decisions that could change the architecture makes the exchange more consequential than a generic requirements checklist. [11:36](https://www.youtube.com/watch?v=9fubhllmsBU&t=696s)

A second technique is to provide **references** rather than rely exclusively on a written specification. Existing code can communicate the intended behavior even when it comes from another system or programming language, while an HTML mockup can serve as a reference for a React component. These artifacts give the model another representation of the intended destination and can reduce ambiguity that prose leaves unresolved. [12:39](https://www.youtube.com/watch?v=9fubhllmsBU&t=759s)

During implementation, Shihipar suggests asking Fable to record **implementation notes** whenever it encounters an unknown. Those notes reveal where the work diverged from the original map and provide context for understanding why the deviation occurred. Logging decisions does not eliminate uncertainty, but it makes consequential judgment calls more visible to the human responsible for the result. [13:31](https://www.youtube.com/watch?v=9fubhllmsBU&t=811s)

Afterward, he recommends having the model **quiz the developer** about what happened. This helps the human understand and represent the work when creating or merging a PR, rather than treating a completed implementation as sufficient evidence of comprehension. Across interviews, references, implementation notes, and quizzes, the consistent principle is to remain **in the loop** as the agent becomes capable of doing more independently. [13:31](https://www.youtube.com/watch?v=9fubhllmsBU&t=811s)

### Maintain human understanding throughout implementation

**Interview** Surface architecture-changing decisions

**References** Supply existing code or HTML mockups

**Implementation notes** Log unknowns and deviations during work

**Developer quiz** Check understanding before representing the work

Clarify architectural decisions, ground the work in references, document unknowns, and verify understanding afterward.

Read the diagram as text
- **Interview.** Surface architecture-changing decisions
- **References.** Supply existing code or HTML mockups
- **Implementation notes.** Log unknowns and deviations during work
- **Developer quiz.** Check understanding before representing the work
- Interview → References: then provide references.
- References → Implementation notes: begin work and log unknowns.
- Implementation notes → Developer quiz: finally verify understanding.

05 [14:40 ↗](https://www.youtube.com/watch?v=9fubhllmsBU&t=880s)

### Acknowledge the loss, challenge assumptions, and measure value

![Selected presentation frame from Field Guide to Fable — Thariq Shihipar, Anthropic at 920 seconds](https://ai.engineer/api/talk-essay-media/a2e51b01a853ef03913300561fb2d38008d7d6db4643b323a9619b06982ee070)

Acknowledge the loss, challenge assumptions, and measure value

Shihipar does not present the shift to agentic coding as an uncomplicated gain. Looking back at a startup he previously ran, he recalls being forced to choose between improvements such as application speed and new features because implementation could take months. Revisiting the codebase with newer tools, he found that work he believed would previously have taken weeks could be completed in hours, while also feeling grief over the changing role of writing code by hand and mentally holding an entire codebase together. [14:40](https://www.youtube.com/watch?v=9fubhllmsBU&t=880s)

That grief sits alongside memories of late-night debugging, prolonged failed efforts, and the difficulty of building software and startups. His response is neither to deny the attachment to traditional programming nor to claim that agentic coding has already solved every problem. Instead, he argues that there is still much to learn and that progress depends on understanding the model’s capabilities while maintaining human involvement. [15:39](https://www.youtube.com/watch?v=9fubhllmsBU&t=939s)

His final recommendation is to be **less reasonable** about inherited assumptions. Rather than immediately accepting a familiar prioritization tradeoff, teams can test whether better tools allow more objectives to be pursued together and force the actual constraint to reveal itself. As one personal example, Shihipar says he created the presentation deck in approximately four hours with Fable and was pleased with both the result and the speed. [15:39](https://www.youtube.com/watch?v=9fubhllmsBU&t=939s)

However, faster implementation is not the same as a successful product or meaningful impact. Shihipar explicitly distinguishes **building more easily** from **generating value**, which he says remains difficult and often requires many attempts. His broader ambition combines more productive work with less time spent working and more time with people he cares about, making the ultimate test of agentic tools their contribution to valuable outcomes rather than the novelty of the workflow itself. [16:56](https://www.youtube.com/watch?v=9fubhllmsBU&t=1016s)

### Related talks

- [Claude Agent SDK [Full Workshop] — Thariq Shihipar, Anthropic](https://ai.engineer/talks/TqC1qOfiVcQ-claude-agent-sdk-workshop) Thariq Shihipar

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=9fubhllmsBU&t=0s) [upbeat music] Please welcome to the stage member of technical staff at Anthropic, Thariq Shihipar. [upbeat music]

[0:33](https://www.youtube.com/watch?v=9fubhllmsBU&t=33s) Hey, everyone. I'm Thariq. Uh, I work at Anthropic on Claude Code. Uh, before we get started, we l- have a tradition on Claude Code where, uh, we take a selfie before a talk.

[0:42](https://www.youtube.com/watch?v=9fubhllmsBU&t=42s) So if you don't mind, if you strike a pose with me, I'll, uh, take a quick selfie at AI Engineer. [audience cheering]

[0:50](https://www.youtube.com/watch?v=9fubhllmsBU&t=50s) Okay, incredible. Well, uh, yeah, to kick things off, like we said, Fable is back. Um. [chuckles] [audience cheering]

[1:00](https://www.youtube.com/watch?v=9fubhllmsBU&t=60s) We're rolling it out later today. Uh, ke- stay tuned for exact timeline. Me and Cat Wu and Simon Willison will be doing a fireside chat at twelve thirty. We might have some updates for you then.

[1:13](https://www.youtube.com/watch?v=9fubhllmsBU&t=73s) Um, but Fable is a model I'm just so, so excited about. It's one of those Anthropic models where you just like, you're just gonna remember it. Like, Sonnet 3.5 new, Opus 4, Opus 4.5.

[1:27](https://www.youtube.com/watch?v=9fubhllmsBU&t=87s) It's a model that I just have a lot of, like, affection and excitement for. And the best way to describe Fable to me is, like, the, the map is opening up, you know?

[1:37](https://www.youtube.com/watch?v=9fubhllmsBU&t=97s) Like, you are playing, like, an RPG, and you've been on the tutorial, and now you get to the point where the, like, you know, the open world starts, right?

[1:46](https://www.youtube.com/watch?v=9fubhllmsBU&t=106s) And there's so much that you can do and explore, uh, but there's also-- it's also a little bit intimidating and confusing, right, 'cause there's so much you can do.

[1:56](https://www.youtube.com/watch?v=9fubhllmsBU&t=116s) And so what I wanted to do in this talk is give you guys a field guide to Fable, right? How do you work with this new class of models?

[2:07](https://www.youtube.com/watch?v=9fubhllmsBU&t=127s) So I've got four parts to it. I've been working on this as a series of articles and blog posts, uh, but, you know, when we announced Fable was coming out, I was like, "Okay, let me do, uh, all of this at once at the talk," uh, you know, uh, speed run.

[2:24](https://www.youtube.com/watch?v=9fubhllmsBU&t=144s) So there are four parts: unhobbling Claude, finding your unknowns, dealing with the grief, and being unreasonable. So first, unhobbling Claude. Um, I think something we say really often is that the models are grown, not designed, right?

[2:44](https://www.youtube.com/watch?v=9fubhllmsBU&t=164s) We don't wake up and be like, "We need ninety-nine percent on SWE-bench," right? Like, the models are, you know, something we, we grow carefully. We give it data and feedback and compute.

[2:55](https://www.youtube.com/watch?v=9fubhllmsBU&t=175s) Um, but ultimately, it's, you know, something that we-- it's a little bit organic, and we sort of figure out and learn with the model as we use it. And so, um, that, what that also means is that what contains them is us, right?

[3:11](https://www.youtube.com/watch?v=9fubhllmsBU&t=191s) The harness we put them in and the way we prompt them is basically, like, a function of our understanding of Claude, right? And by unhobbling it, I mean, how can we understand Claude better to unleash it?

[3:25](https://www.youtube.com/watch?v=9fubhllmsBU&t=205s) And we need to understand Fable more. So I think one of my points is that, you know, uh, we're still so early, and I think there's a lot more understanding in Fable, uh, to unlock.

[3:39](https://www.youtube.com/watch?v=9fubhllmsBU&t=219s) And, uh, [laughs] I think I'll give you a quick example about how models get smarter 'cause it's a little bit unintuitive, right? Like, there-- I saw this viral tweet a couple weeks ago being like, you know, "Why can't LLMs say which Pokémon end in A-W?"

[3:54](https://www.youtube.com/watch?v=9fubhllmsBU&t=234s) There are a thousand Pokémon, right, and turns out there are two who, whose names end in A-W: Croconaw and Drednaw, right? And it turns out if you ask, like, a normal chat model, it can't answer it, which is kind of confusing because, like, you know, it definitely knows all the names of the Pokémon, right?

[4:10](https://www.youtube.com/watch?v=9fubhllmsBU&t=250s) But if you, uh, ask Claude Code, it can, right? 'Cause what it does is that it fetches every Pokémon and writes a script to filter for A-W, right? And so this is what I mean by, like, unhobbling Claude.

[4:26](https://www.youtube.com/watch?v=9fubhllmsBU&t=266s) We call this capability overhang, right? Claude gets smarter in spiky ways. So it doesn't just remember every Pokémon and reason through it. But if you give it the code execution tool, it can find the two Pokémon that end with A-W, right?

[4:41](https://www.youtube.com/watch?v=9fubhllmsBU&t=281s) And so this is, I think, part of the challenge with Fable is figuring out this capability overhang. What is now possible? And I think this is, like, a discovery that I'm excited to go on with you.

[4:50](https://www.youtube.com/watch?v=9fubhllmsBU&t=290s) Uh, to make this a little bit clearer, I'm gonna talk about a few different examples of how models have progressed in the past. Um, one of the big examples obviously is, like, chat.

[5:01](https://www.youtube.com/watch?v=9fubhllmsBU&t=301s) You know, the chat models were f- had to be given context, right? Like, maybe you paste in your code base and maybe naively you might have thought, like, you know, the way we solve coding is by the context just gets really large, and I can just paste in my entire code base.

[5:14](https://www.youtube.com/watch?v=9fubhllmsBU&t=314s) You know, it'll be a hundred million context window. But it turns out that instead, if you give it arms, like you give it the Bash tool and ways to work with the environment, it can build and search its own context, and that's sort of like the insight that led to Claude Code, right?

[5:29](https://www.youtube.com/watch?v=9fubhllmsBU&t=329s) And so again, spiky, like a new, like, innovation kind of, right, in how we w- think about and work with the model. And then recently we, we rolled out Claude Tag, uh, and what sort of unlocked Claude Tag is its ability to work proactively and multiplayer.

[5:45](https://www.youtube.com/watch?v=9fubhllmsBU&t=345s) Uh, Claude Code, you know, is something that you have to prompt for it to do work, right? And, uh, this ability for Claude to wake itself up and do work is something that we think is unlocking the new wave of agents.

[5:58](https://www.youtube.com/watch?v=9fubhllmsBU&t=358s) But there's, there's more here. So

[6:00](https://www.youtube.com/watch?v=9fubhllmsBU&t=360s) For example, uh, we recently removed 80% of the system prompt for Claude Code, right? And this is one of the ways in which models, you know, and what they need, uh, changes over time.

[6:12](https://www.youtube.com/watch?v=9fubhllmsBU&t=372s) So originally, like, you know, maybe back in Th- Sonnet 3.5 new, the best practices for a system prompt was a small system prompt, few tools, and lots of examples, right?

[6:22](https://www.youtube.com/watch?v=9fubhllmsBU&t=382s) And then as the models get smarter, you can give them more information and more instructions, and they start following them. And so it's a larger system prompt with lots of examples and many tools, right?

[6:32](https://www.youtube.com/watch?v=9fubhllmsBU&t=392s) But most recently, we found this new class of models want fewer-- wa-want a smaller system prompt. The examples tend to constrain it, 'cause it's actually more imaginative than the examples we give it.

[6:45](https://www.youtube.com/watch?v=9fubhllmsBU&t=405s) And so, uh, and we try to give it cons- context and not just constraints. We really try and avoid being like, "Do not do this," um, which was really necessary for the previous models.

[6:56](https://www.youtube.com/watch?v=9fubhllmsBU&t=416s) Um, and so this is like, uh, a way that the system prompt is changing and, and probably will continue to change. Uh, another feature I really like is the AskUserQuestion tool.

[7:06](https://www.youtube.com/watch?v=9fubhllmsBU&t=426s) This was something I worked on when I first got to Claude Code. And, and it's, uh, when Claude, you know, a- is, is planning or wants to ask you a question, it can show you a multiple choice dialogue.

[7:17](https://www.youtube.com/watch?v=9fubhllmsBU&t=437s) Uh, for Opus 4, it could barely call it. I had to like, really tweak the tool to make sure that it was, uh, [laughs] that it would work, right? And then sometime at Opus 4.5, I was like, "Well, what if I asked it to like, you know, ask me 40 questions about this spec?"

[7:33](https://www.youtube.com/watch?v=9fubhllmsBU&t=453s) It could start interviewing me, right? And so its ability to ask questions jumped, right? And then most recently with Opus 4.8 and Fable, I can now build a whole HTML report with the questions embedded inside of them.

[7:47](https://www.youtube.com/watch?v=9fubhllmsBU&t=467s) And, uh, it's just like a whole new way of interacting with, uh, with Claude, right? And, and so this progression of like how Claude can a- get information from you has also changed.

[7:58](https://www.youtube.com/watch?v=9fubhllmsBU&t=478s) Um, speaking of which, uh, Markdown and HTML is something I've also talked a lot about. Um, you know, it turned-- initially, Markdown was a, uh, a good output for the model.

[8:07](https://www.youtube.com/watch?v=9fubhllmsBU&t=487s) Um, you know, it could show a little bit of rich information and then, you know, with Plan Mode, it started to be for you. Like, you could understand what Claude was about to do.

[8:17](https://www.youtube.com/watch?v=9fubhllmsBU&t=497s) Um, and now, you know, Claude can build you these in-depth HTML reports, right? And so again, a way of this, the model's getting smarter in a spiky way.

[8:28](https://www.youtube.com/watch?v=9fubhllmsBU&t=508s) I really like to emphasize that this is closer to a biology than a physics, right? It's still very empirical and very organic. Um, we don't know all the rules, but there is some sort of science behind it, right?

[8:40](https://www.youtube.com/watch?v=9fubhllmsBU&t=520s) Like, there is an intuition to build as well. And so I really, you know, encourage you to treat Fable like that. Uh, one of my favorite papers, uh, that at Anthropic that we've written is on the biology of a large language model.

[8:52](https://www.youtube.com/watch?v=9fubhllmsBU&t=532s) Um, all of our research papers are meant to be read by, you know, people of various degrees of technical expertise, but this is one of my favorites. So, uh, if you're looking to learn a little bit more, suggest you check it out.

[9:04](https://www.youtube.com/watch?v=9fubhllmsBU&t=544s) But so, uh, yeah, we talked about unhobbling Claude, but it turns out when you're working with Fable, you also need to unhobble yourself, right? And so one of the things that I think a lot about is that the map is not the territory, right?

[9:19](https://www.youtube.com/watch?v=9fubhllmsBU&t=559s) When I'm working on a coding problem, the plan and prompt and spec that I have in my mind is the map, right? But the territory is the actual code base, the real world, the constraints that Claude needs to navigate, right?

[9:34](https://www.youtube.com/watch?v=9fubhllmsBU&t=574s) And whenever Claude runs into something in the territory that's not in the map, I call that an unknown, right? Claude has to figure out what to do about it.

[9:41](https://www.youtube.com/watch?v=9fubhllmsBU&t=581s) It's a decision point that I haven't specified. And Fable is one of the first models where I felt that like, I really have to figure out my unknowns, because if not, it's gonna traverse such a large area that like it's going to run into a lot of them.

[9:57](https://www.youtube.com/watch?v=9fubhllmsBU&t=597s) So how do you figure out your unknowns? Um, [laughs]

[10:02](https://www.youtube.com/watch?v=9fubhllmsBU&t=602s) it-- I-- Fable is bottlenecked my abil- by my ability to match the map and the territory to find my unknowns. So a few, um, few ways to think about this.

[10:14](https://www.youtube.com/watch?v=9fubhllmsBU&t=614s) I like to think of it in a, um, a matrix. So like for any problem, I have a bunch of known knowns. This is usually like what I write in my prompt.

[10:21](https://www.youtube.com/watch?v=9fubhllmsBU&t=621s) What do I want, right? Then I have known unknowns, things that like I know I haven't-- don't really know yet, but I just haven't figured out yet. I can, um, uh...

[10:31](https://www.youtube.com/watch?v=9fubhllmsBU&t=631s) Yeah. Then I've got unknown knowns, like what's so obvious that I just wouldn't write it down, you know? But I, I'd know it when I see it, right? And then finally, unknowns unno- unknowns.

[10:40](https://www.youtube.com/watch?v=9fubhllmsBU&t=640s) What haven't I considered at all? What do I not know, right? Like, what is something that if I knew, could change how I prompt Claude?

[10:48](https://www.youtube.com/watch?v=9fubhllmsBU&t=648s) And, and luckily, you can use Claude, you can use Fable to find your unknowns. So I'm gonna go over a few examples of how I do that with Fable.

[10:57](https://www.youtube.com/watch?v=9fubhllmsBU&t=657s) Um, the first is I like to do what I call a blind spot pass. So I like to say something like, "Hey, I'm working on a new auth provider that I know nothing about.

[11:07](https://www.youtube.com/watch?v=9fubhllmsBU&t=667s) Uh, like in this code base, can you do a blind spot pass to help me figure out my relevant unknown unknowns and help me prompt better?" Right? And so this like might have Claude go through the, the auth module and figure out like, oh, you know, this is kind of like a hairy little, uh, dead end that

[11:23](https://www.youtube.com/watch?v=9fubhllmsBU&t=683s) comes up a lot. Maybe it searches my Git diff or Slack. I might tell it where there's context, right? So that I can learn about, you know, all the gotchas.

[11:31](https://www.youtube.com/watch?v=9fubhllmsBU&t=691s) And, and you can use this very broadly, right? You can use it to teach you about new fields. I, I recently did this for color grading when doing video editing.

[11:39](https://www.youtube.com/watch?v=9fubhllmsBU&t=699s) Um, 'cause I think this is really powerful and, and Fable is incredible at it. Um, in many ways the model knows more about, you know, almost everything than I do.

[11:49](https://www.youtube.com/watch?v=9fubhllmsBU&t=709s) I just need to get it out of it. Um, then I like to use brainstorms and prototypes. Uh, this helps me figure out my unknown knowns, right? Things like, especially for design, it-- for me it's like know it when you see it, right?

[12:02](https://www.youtube.com/watch?v=9fubhllmsBU&t=722s) So I might ask it to, uh, create a dashboard, um, and I tell it [laughs] I have no visual taste. Uh, make me an HTML page with four wildly different design decisions so I can react to them, right?

[12:13](https://www.youtube.com/watch?v=9fubhllmsBU&t=733s) And then, you know, you tweak this as you want, but like the idea is to sort of get an idea of like- What are the things that you, uh, you know, you can't describe in words, right?

[12:24](https://www.youtube.com/watch?v=9fubhllmsBU&t=744s) And, uh, like, work with the model to help figure that out.

[12:28](https://www.youtube.com/watch?v=9fubhllmsBU&t=748s) Uh, then fi- then interviews. So once I have an idea of like, you know, this is what I want to do, uh, there's probably still a lot of like, uh, unknowns here, right?

[12:39](https://www.youtube.com/watch?v=9fubhllmsBU&t=759s) Where I might not have considered something, I might not have specified it, and so I'll ask Claude to interview me, right? And it, uh, I'll give it a little bit more context.

[12:48](https://www.youtube.com/watch?v=9fubhllmsBU&t=768s) In any of these questions, like giving it a little bit more context about you and the work and the stage you're at, like, hey, yeah, prioritize questions that would change the architecture, is extremely helpful.

[12:58](https://www.youtube.com/watch?v=9fubhllmsBU&t=778s) Uh, then references. One of the best ways to give Claude a map is to give it another map, right? So instead of me writing out the spec, uh, I can just say, "Hey, here is some code that represents what I want to be done," right?

[13:13](https://www.youtube.com/watch?v=9fubhllmsBU&t=793s) It could be in a different, uh, system or language, uh, but just read this code, understand it, and then use that to start your work, right? And, uh, again, this can be in a lot of different ways.

[13:25](https://www.youtube.com/watch?v=9fubhllmsBU&t=805s) If I'm making a, a React component, I might have an HTML mockup that is my map, right, that I pass in as a reference. I think this is really, really powerful, and Fable is really incredible at it.

[13:35](https://www.youtube.com/watch?v=9fubhllmsBU&t=815s) Uh, something else I've, like, really appreciated is implementation notes. So if, uh, while you're running Fable, uh, and it runs into an unknown, ask it to log it, right?

[13:46](https://www.youtube.com/watch?v=9fubhllmsBU&t=826s) So that, um, you, uh, you can see where the deviations happened, and then you can sort of figure out why as well. You know, it'll usually give you some context about what happened.

[13:58](https://www.youtube.com/watch?v=9fubhllmsBU&t=838s) And then finally, I like to get Cl- uh, Fable to quiz me about what happened, uh, just to make sure I understand what I'm doing and I can represent this work, you know, when I'm creating a PR or merging it.

[14:08](https://www.youtube.com/watch?v=9fubhllmsBU&t=848s) Um, this is a really great way of, like, making sure that you're, like, really in the loop with Fable, and I think that's, like, one of the most important parts of Fable is, like, staying in the loop and making sure that you, uh, you get what you want.

[14:23](https://www.youtube.com/watch?v=9fubhllmsBU&t=863s) So, um, those are so- some of my tips for working with Fable. Uh, I also want to say that the first time I used a middle class model, uh, used Fable, I felt both a huge sense of, like, gain, but also a sense of loss, and I, I wanted to talk a little bit about that, you know?

[14:44](https://www.youtube.com/watch?v=9fubhllmsBU&t=884s) Um, uh, when I think about coding before LLMs, it feels like a foreign country. You know, like, I used to run a YC startup, about 30 people, and we're, we were just constantly forced into trade-offs because of how hard code was, right?

[14:58](https://www.youtube.com/watch?v=9fubhllmsBU&t=898s) Like, we could make the, the app fast, or we could try prototyping a new feature and, and this might take a month, or this would take two months, and so we had to choose, and it was just really, really hard.

[15:07](https://www.youtube.com/watch?v=9fubhllmsBU&t=907s) Um, and now I went back to that code base a couple weeks ago, and I thought about some of the things that I wanted to do, and, uh, it was just way easier.

[15:17](https://www.youtube.com/watch?v=9fubhllmsBU&t=917s) It was like the things that would have taken me weeks I could do in hours, you know? And, uh, at some point it's like, yeah, like, how can you not laugh?

[15:25](https://www.youtube.com/watch?v=9fubhllmsBU&t=925s) But also, how can you not cry hon- honestly? Like, it's like one of these things where, um, I really, really loved programming and writing code by hand. I love the feeling of, like, seeing the code base in my mind and, like, rotating it.

[15:39](https://www.youtube.com/watch?v=9fubhllmsBU&t=939s) But [laughs] I also remember just, you know, like, staying up late nights trying to debug, working on things for weeks without working, right? I just remember swimming in failure. I just remember that, like, the most of the projects I've ever worked on have failed.

[15:54](https://www.youtube.com/watch?v=9fubhllmsBU&t=954s) Most startups go bankrupt, you know? I think just overall programming and coding is extremely hard and [laughs] like, as much as I enjoy those highs, I, I can- cannot go back, right?

[16:07](https://www.youtube.com/watch?v=9fubhllmsBU&t=967s) And, uh, the way, my reflection here is like the only way out is through, right? There's still a lot to learn with agentic coding. There's a lot to learn with Fable.

[16:16](https://www.youtube.com/watch?v=9fubhllmsBU&t=976s) Uh, but I think if we try really hard and if we, like, stay in the loop, we unhobble it, uh, we can get there, you know? And we can come out on the other side, uh, with just, um, so much more.

[16:28](https://www.youtube.com/watch?v=9fubhllmsBU&t=988s) And so the last bit I wanted to talk about is, is the so much more part, right? I call this being unreasonable. Um, one of my favorite parts of Anthropic is that we believe that trade-offs are not real.

[16:44](https://www.youtube.com/watch?v=9fubhllmsBU&t=1004s) Um, like, I think that very often I, like, in my previous company, I was very used to being reasonable. So I'd, like, write down this list of priorities, and I'd be like, "Well, I guess we can prioritize this against this," right?

[16:56](https://www.youtube.com/watch?v=9fubhllmsBU&t=1016s) Um, and, uh, like, you know, that makes sense, so we'll, we'll, this will be our priority this quarter. But what if you, uh, just did all of it? [laughs] You know?

[17:04](https://www.youtube.com/watch?v=9fubhllmsBU&t=1024s) What if you forced reality to show you the trade-off, right? Um, this is something I've really valued at our culture in Anthropic, and, uh, my reflection going forward is that I'm gonna be a lot less reasonable. [laughs]

[17:16](https://www.youtube.com/watch?v=9fubhllmsBU&t=1036s) Um, I think one of, this, like, the math of Claude and Fable really changes how you think about trade-offs, and there are so many trade-offs that you make implicitly in your head, right?

[17:26](https://www.youtube.com/watch?v=9fubhllmsBU&t=1046s) Like good, fast, cheap. Now it's pick three, right? Um, I think that, like, the s- best way to, like, do more ambitious work is to, uh, like, reframe and make big, make ourselves more ambitious.

[17:41](https://www.youtube.com/watch?v=9fubhllmsBU&t=1061s) Because I think the only way to prove that agents work is to do the best work of our lives faster than ever before. Um, [laughs] you know, for example, I made this deck last night in about four hours with Fable.

[17:55](https://www.youtube.com/watch?v=9fubhllmsBU&t=1075s) I feel like it's a, it's a deck I really like, and I, I really enjoyed it, but I also, um, you know, did it really fast. Uh, and I think that if you're here, you know, at AI Engineer, the world is kind of looking at you to prove that AI works, right?

[18:08](https://www.youtube.com/watch?v=9fubhllmsBU&t=1088s) That it's not just, like, a fad or something, but that it can make us more productive and also save us time. And, and that's my resolution for this year is to work m- uh, be more productive, but work less and spend more time with people I really care about.

[18:22](https://www.youtube.com/watch?v=9fubhllmsBU&t=1102s) Uh, I think it's also worth calling out that building is easier, but generating value is still hard. And I think this is something that we run into, you know, as AI engineers sometimes where we think so much about the process of building and our, our setups, um, but the, the point is to generate value, right?

[18:42](https://www.youtube.com/watch?v=9fubhllmsBU&t=1122s) And, uh, there, it takes a lot of swings. It takes a lot of tries to find the valuable stuff, uh, but that really is the goal, and that's like, you know, again, what the world is looking to us to prove that AI can really transform it.

[18:58](https://www.youtube.com/watch?v=9fubhllmsBU&t=1138s) So to, to end, I just wanted to say, like, go explore, make it real, and, uh, yeah, be less reasonable. [laughs] Thank you. [audience applauding] [upbeat music]
