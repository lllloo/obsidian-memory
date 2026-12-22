---
title: "Building Great Agent Skills: The Missing Manual"
description: Matt Pocock 從觸發方式、內部結構、行為引導與有紀律的刪減四個面向，說明如何評估與改進 agent skill
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/UNzCG3lw6O0-building-great-agent-skills
published: 2026-06-30
tags:
  - skill
  - coding-agent
---

> [影片](https://www.youtube.com/watch?v=UNzCG3lw6O0)，上架日以台灣時間計。場次：AI Engineer World's Fair 2026（2026-06-29 至 2026-07-02）。AI Engineer 官方閱讀頁由 defuddle 轉存，導言、第 01 節與 Related talks 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://assets.ai.engineer/sites/aiecode2025/knowledge-corpus/objects/sha256/1a/1a4fa38866ce9643731d29f4c91f1d9ce0e942a3de288f6365fa9fc813b05189.json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Matt Pocock explains how to evaluate and improve agent skills through four design concerns: invocation, internal structure, behavioral steering, and disciplined pruning.

![](https://i.ytimg.com/vi/UNzCG3lw6O0/hqdefault.jpg)

## Slide chapters

44 slide and demo groups · Timestamps are approximate.

![Title slide: The Missing Manual: How To Write Great Skills, by Matt Pocock. The presenter appears at right.](https://assets.ai.engineer/sites/aiecode2025/sha256/e35bf7f464e1d4ecef22d60410084d95598a1b17452fb336981e95611e11f5d1.webp)

The Missing Manual 0:16 Matt Pocock introduces his guide to writing skills and argues that distinguishing good skills from bad ones is becoming more important.

![Slide reads “just one more skill bro,” with the presenter at right.](https://assets.ai.engineer/sites/aiecode2025/sha256/07a7164817dfcfb6ca1b909d5e1c96bef0d56465add037624f24822916fbe423.webp)

Just one more skill bro 1:31 Pocock jokes about adding one more skill as organizations struggle to turn operating procedures into things agents can do.

![Slide displays mattpocock/skills, with the presenter at right.](https://assets.ai.engineer/sites/aiecode2025/sha256/2185a026e9c2d9d9909bb35466a1f00225b935247568884aea31ec953f7429dd.webp)

Matt Pocock’s skills repository 1:38 Pocock feels some guilt as the creator of a popular skills repository and wants to help its users get out of “skill hell.”

![Slide asks “What’s missing?” with the presenter at right.](https://assets.ai.engineer/sites/aiecode2025/sha256/ad248d5d4e464e9e46e1913df7f2b74258b795d11354bd9f3c312a32369f85f1.webp)

What’s missing? 1:51 Pocock argues that people lack a shared rubric for judging and improving skills. He promises a checklist to help fill that gap.

![Slide asks “What makes a skill great?” with the presenter at right.](https://assets.ai.engineer/sites/aiecode2025/sha256/f36a6a74846dc4bf34af5fc66851bfe605e27bd92d571efe0dda1337ec08edfe.webp)

What makes a skill great? 1:57 The speaker argues that skills lack a shared rubric and introduces a checklist for assessing and improving them.

![Slide reads “A Skill Checklist,” with the presenter at right.](https://assets.ai.engineer/sites/aiecode2025/sha256/061de2f2d4a0df7f22d227a3ac46e097f17d8984864ba2e16b1a4cf40e3a35bf.webp)

A Skill Checklist 2:14 The speaker introduces a checklist for evaluating whether a skill does what it says and finding ways to improve it.

![A numbered list: Trigger, Structure, Steering, and Pruning.](https://assets.ai.engineer/sites/aiecode2025/sha256/7095a5ed7492c9b54f536420317340e625476692a4f9e06bf48c29a0ea7b715d.webp)

Skill checklist 2:23 The checklist examines how a skill is invoked and structured, how it steers an agent, and how to prune irrelevant material once it works.

![mattpocock/skills versus obra/superpowers.](https://assets.ai.engineer/sites/aiecode2025/sha256/5674b9f6e127cb6e103f6e5da546f99769aec2ef01034e7915c8266fb3931ed7.webp)

Skills comparison 3:23 Pocock prefers to invoke his skills himself; Superpowers is primarily model-invoked. His approach reduces agent context load but increases his own cognitive load.

![Description followed by an arrow to SKILL.md.](https://assets.ai.engineer/sites/aiecode2025/sha256/aca7dcf4cbf5f11c8ae658f6855da6ff99f7b2216f669281595059a7942284f1.webp)

Description and skill file 4:00 For a model-invokable skill, the agent uses the description in its context to decide whether to invoke it, then reads SKILL.md for the full instructions.

![The words Context Pointer and optional.](https://assets.ai.engineer/sites/aiecode2025/sha256/cd7a4ec94cf94871320b6bf702028de4afafdefe809851244f557924a597d7c5.webp)

Optional context pointer 4:47 A skill’s description can act as a context pointer to its file. The pointer is optional; some skills omit it and can only be invoked by the user.

![An editor shows the highlighted description and opening text of a codebase design skill.](https://assets.ai.engineer/sites/aiecode2025/sha256/78709edab0fb5a01096bf024ac371febb784770b20dc96be16c72644121f259c.webp)

Codebase design skill description 4:54 The codebase-design skill is model-invokable: its highlighted description enters the agent’s context window and describes when to use its deep-module vocabulary.

![An editor shows a Grill Me skill with disable-model-invocation set to true.](https://assets.ai.engineer/sites/aiecode2025/sha256/b298a0137403ec4672ff46d6ec4264947bbd023e2a5af71144398820fc605003.webp)

User-invoked skill example 4:59 Grill Me sets disable-model-invocation: true, keeping its description visible to the user but out of the agent’s context.

![Tip 1: Decide whether a skill is user-invoked or model-invoked.](https://assets.ai.engineer/sites/aiecode2025/sha256/4ccf4db6536a2bc5287727d90255607c8c02f4b128065461dae14afb6d8fe909.webp)

Choose how a skill is invoked 5:10 Model-invoked skills give the agent another option, but each description adds to its context load. User-invoked skills put the choice on the user.

![Model-invoked points to context load.](https://assets.ai.engineer/sites/aiecode2025/sha256/e13520bbc83a593822db6deed692c52b2e0823b57d4dd0ff4e1499f6ad2d08b6.webp)

Model invocation and context load 5:21 Each model-invoked skill adds a description to the agent’s context, consuming tokens on every request and giving the agent another thing to consider.

![A comparison of Matt Pocock's skills and Superpowers.](https://assets.ai.engineer/sites/aiecode2025/sha256/dfad058e8a1378f8a4b4172a1392bbb296f07c3be922cbfc814a2f8b94d2a54d.webp)

Comparing skill collections 5:51 Superpowers uses primarily model-invoked skills. Pocock prefers to invoke his skills himself, keeping agent context smaller while taking on more cognitive load.

![Why do I prefer user-invoked?](https://assets.ai.engineer/sites/aiecode2025/sha256/04207a12c0601ac434f912bba811baae1015be76f525bc018d3a366f5201301f.webp)

Preference for user invocation 6:31 The speaker prefers user-invoked skills for control: a model may skip a relevant skill. The tradeoff is more cognitive load on the user, who must understand the skills deeply.

![Context pointer points to unpredictability.](https://assets.ai.engineer/sites/aiecode2025/sha256/c3b76b444b9a5dd3abf84f9fb4e5fe5f51198814c2cf258f247205917a353521.webp)

Context pointers and unpredictability 6:38 A model may not follow a context pointer or invoke a relevant skill. The speaker prefers user invocation to avoid that uncertainty, accepting more cognitive load for the user.

![Steps are the step-by-step procedure; reference is supporting information.](https://assets.ai.engineer/sites/aiecode2025/sha256/b8a288fa972433e484d9af040447f48eeea0b1f92018d4da849baf4666a4dd2c.webp)

Steps and reference 7:37 A skill can contain steps that define its procedure, reference material that supports those steps, or just one of the two.

![Three steps: find relevant context, confirm test seams, and write the PRD.](https://assets.ai.engineer/sites/aiecode2025/sha256/8458c98f98326a3e0ff72638d3a02c9fee74a79a0cbd67af5559dc0d526914a4.webp)

Steps for writing a PRD 8:09 The To PRD skill finds relevant context, confirms test seams with the user as a human checkpoint, then writes the product requirements document.

![Two reference items: what a test seam is and a PRD template.](https://assets.ai.engineer/sites/aiecode2025/sha256/9c96bc5ffc57465c25a8834c550b192fca41d3efd0b3f921352f3927dd9fa66d.webp)

PRD reference material 8:27 The PRD-writing skill uses two references: an explanation of test seams and a Markdown template for writing the PRD.

![Tip 2: Structure skills into steps and reference.](https://assets.ai.engineer/sites/aiecode2025/sha256/860b48a1f7050af6d30e50be2c92432406640fbbb951438b07a34f41066329db.webp)

Structure skills into steps and reference 8:43 When writing a skill from scratch, identify and write its steps, then put the reference material those steps need in a separate part of the skill.

![Tip 3: Make SKILL.md as small as possible.](https://assets.ai.engineer/sites/aiecode2025/sha256/50283006f9565125ff25b1e67b153a7c2afe85da875592fc6f88609bce5e1ed5.webp)

Make SKILL.md as small as possible 8:57 Move branch-specific reference material out of the main SKILL.md. The speaker says smaller skills are easier to maintain and audit and reduce token costs.

![Branches: different ways skills can be used.](https://assets.ai.engineer/sites/aiecode2025/sha256/e68e421fc495cafe180df2f3b3ebd9c919bd172806fb1a403aa210db23089f33.webp)

Branches 9:35 A skill can have different branches of use. Reference material used in only one branch is a candidate for removal from the main SKILL.md.

![The /to-prd skill lists reference material on test seams and a PRD template.](https://assets.ai.engineer/sites/aiecode2025/sha256/99dd66cdeffd130ba648c67b6b7787dcfa2ab885d3abfbd35ae0471f5a2808d2.webp)

/to-prd reference material 9:49 The /to-prd skill always needs the PRD template and probably needs test seam guidance every time too. Since the skill has only one branch, the speaker suggests keeping both in SKILL.md.

![Slide lists CONTEXT.md and ADR templates under /domain-modeling.](https://assets.ai.engineer/sites/aiecode2025/sha256/c1940e652a7d1abaffe787b8c1b06e47bd4551a1bba5fd7214e8654a6b911383.webp)

Domain modeling templates 10:16 The domain-modeling skill may update a local glossary, create architectural decision records, or do neither. Its templates therefore do not need to be included in the main skill.

![Slide lists Context Pointer and External Reference under SKILL.md.](https://assets.ai.engineer/sites/aiecode2025/sha256/562e93a00b63ab25e52bdef50748ef5e3e2f510938a944924a8f0b3131c2195c.webp)

SKILL.md references 10:49 A context pointer in SKILL.md directs the agent to a separate, bundled reference file when needed. This keeps branching reference material out of the main skill file.

![Tip 4: Hide branching reference material behind context pointers.](https://assets.ai.engineer/sites/aiecode2025/sha256/dc8fd2ec52bdb49f144423a371dc9c03e8ea716aea9a97b10cc055774ba7f4d9.webp)

Hide branching reference material 11:25 Keep SKILL.md small by moving references for each branch into separate files bundled with the skill. Context pointers let the agent pull in the material it needs for the path it takes.

![Failure Mode 1: The agent doesn't do what I want.](https://assets.ai.engineer/sites/aiecode2025/sha256/60f10a68b2189e237c4f1d54956e59935addeb1adfe307688a0e850ec6361a61.webp)

Failure mode: the agent doesn't do what I want 12:12 The talk turns from structuring a skill to steering the agent. The first failure mode is familiar to skill authors who think they’ve specified a task clearly, only to watch the agent skip it.

![Tip 5: Use leading words.](https://assets.ai.engineer/sites/aiecode2025/sha256/a8fe4e18421fa7db790148cb770c929c2adc77d4a190d4365a93875daca7751d.webp)

Use leading words 12:20 A leading word is a short expression that packs a lot of meaning into a small space. Choose one that captures what you want the agent to do and put it directly in the skill.

![Slide links Leading Word to Reasoning Tokens and Changes Behavior.](https://assets.ai.engineer/sites/aiecode2025/sha256/381c25822d0d0be71dbe19bc87f9864cd4f85b003862a2fad7a618919f90c5cc.webp)

Leading word 12:35 The speaker proposes a feedback loop. The agent repeats a term from the skill in its reasoning and output. That repetition can reinforce the intended approach and change how the agent acts.

![Slide identifies the problem as the agent coding layer by layer; the speaker appears at right.](https://assets.ai.engineer/sites/aiecode2025/sha256/957aeb0cba0cfc41b2c90bc3e49085467b6acb2ebd88efcb670d3a741eda4317.webp)

The Agent Codes Layer-By-Layer 12:58 Given a large task, an agent might build the entire database layer, then the schemas, API endpoints and front end in turn. That delays the chance to get something small working and gather feedback early.

![Slide names vertical slice as a leading word; the speaker appears at right.](https://assets.ai.engineer/sites/aiecode2025/sha256/e6ac07602824e2a8b06fe231a2d559bf97d867266c2052106c50c4fac332bca2.webp)

Leading Word: Vertical Slice 13:34 Use the familiar development term “vertical slice” to steer the agent toward getting one small piece working across layers first. Repeat the phrase throughout the skill so it carries that instruction into each step.

![Slide links a thin vertical slice to better implementation plans; the speaker appears at right.](https://assets.ai.engineer/sites/aiecode2025/sha256/6eeab5bc7d668c0ade495a23ce3eba24604d2c78401653600b6f2b9ddc596724.webp)

Vertical Slice 14:03 Look for “a thin vertical slice” in the agent’s reasoning trace. The speaker treats that wording as a sign the agent has picked up the intended approach and expects it to produce better implementation plans.

![Tip 5 advises using consistent leading words; the speaker appears at right.](https://assets.ai.engineer/sites/aiecode2025/sha256/e83a1418e3c41058bb3d07e4593636c54f3cf7c5208275bc17705b51868edd9f.webp)

Use Consistent Leading Words 14:26 Repeat the same leading words throughout a skill and check whether the agent adopts them in its reasoning. If its behavior still misses the mark, try a more specific phrase or ask the agent to suggest alternatives.

![Failure mode 2 states that the agent did not do enough legwork; the speaker appears at right.](https://assets.ai.engineer/sites/aiecode2025/sha256/05fc05ec24fd40a7ba0cc612dc1f7e29979964d02087f50514f01e9f8f75150b.webp)

The Agent Didn’t Do Enough Legwork 14:55 An agent can follow every step and still give one too little attention. It might ask too few clarifying questions or barely explore the codebase before moving on.

![Plan mode slide lists asking clarifying questions and creating a plan; the speaker appears at right.](https://assets.ai.engineer/sites/aiecode2025/sha256/42541678675239eb56a54fdebca616fe05f73b5f7542b36063c9a9a724724322.webp)

Plan Mode 15:17 In every implementation the speaker tried, the agent could see that writing a plan was the end goal. It would ask a couple of questions, then rush into drafting the plan.

![Slide shows /grill-with-docs followed by an arrow to /to-prd, with the presenter at right.](https://assets.ai.engineer/sites/aiecode2025/sha256/42123f6090ca43c3566ecffc322354b07bc84c9e99f4a00972597e7ef5aa2987.webp)

Grill with Docs to PRD 16:02 The speaker splits planning into two skills. The agent sees only /grill-with-docs while it asks clarifying questions. Once that skill finishes, the speaker runs /to-prd to turn the answers into a plan.

![Tip 1: Increase legwork by hiding future steps. The presenter appears at right.](https://assets.ai.engineer/sites/aiecode2025/sha256/40d33800064c58142499290bb157357a1cc2ee428f2a48c808805b08a087a735.webp)

Increase legwork by hiding future steps 16:18 When a step needs extra attention, show the agent only that step. Keeping the eventual goal out of sight can help it spend longer on the work at hand. The speaker reserves this technique for steps that need it.

![Failure Mode 3: Massive Skills. The presenter appears at right.](https://assets.ai.engineer/sites/aiecode2025/sha256/f9dcca9c7e185065979557936ab3539ec05672eea4cc1665b9758335d4bdaa50.webp)

Massive Skills 16:57 The speaker opens the section on pruning with oversized skills. He treats their size as a symptom of other problems and starts by looking for duplicated instructions.

![Tip 4: Don’t repeat yourself. The presenter appears at right.](https://assets.ai.engineer/sites/aiecode2025/sha256/3de7b33740972bb916dbd2097b83643429fd309453a12d34bb26303aa6f4d49f.webp)

Don’t repeat yourself 17:05 Give each instruction, template or definition a single home across the skill and its reference files. A PRD template or an explanation of a test seam only needs to appear once.

![Failure Mode 5: Sediment. The presenter appears at right.](https://assets.ai.engineer/sites/aiecode2025/sha256/38fe291c2ab1217b0ad9f9f3f52cd5fc217c9f4828260eb632c9cd499afcd10c.webp)

Sediment 17:40 Contributors keep adding to a shared Markdown file but hesitate to edit or delete each other’s work. The speaker calls the resulting buildup of often irrelevant or poorly organized material sediment.

![Tip 7: Use the deletion test. The presenter appears at right.](https://assets.ai.engineer/sites/aiecode2025/sha256/b90bfd118cefa43b6ae68fe043d98a40bbf1e89305e9caa2a535f8220019aae6.webp)

Use the deletion test 18:55 Ask what the agent would do if you removed an instruction. The speaker suggests it would probably still write a good, detailed commit message without an entire paragraph telling it to do so.

![A numbered list: Trigger, Structure, Steering, and Pruning.](https://assets.ai.engineer/sites/aiecode2025/sha256/c22169c9eec18512a1cf434723e03a7f1c1984e929d6056e3ebb814fcffe4439.webp)

Four stages of skill review 19:06 Start with when the skill triggers and how it’s structured. To check steering, look for key words from the instructions in the agent’s reasoning traces. Finish by pruning instructions that have no effect.

![A slide announcing an AI Coding Crash Course.](https://assets.ai.engineer/sites/aiecode2025/sha256/ebbda634d47e5ccf956296f6134d42cd658f8540f09ba2554690ee7c1ca25e74.webp)

AI Coding Crash Course 20:17 The speaker closes by pointing viewers to his newsletter at aihero.dev. He plans to release an introductory course on using AI in software engineering in the next few months.

At a glance

### Ideas worth remembering

- Check four aspects of a skill by examining when it runs (**trigger**), how its instructions are organized (**structure**), how they direct the agent (**steering**) and which ones you can delete without changing behavior (**pruning**). [1:50](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=110s)
- Choose invocation deliberately: model-invoked skills increase **context load** and selection uncertainty, while user-invoked skills increase the operator’s **cognitive load**. [4:23](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=263s)
- Organize skills into **steps** and **reference**, and place branch-specific templates behind context pointers instead of loading them on every invocation. [7:22](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=442s)
- Use consistent **leading words**, such as **vertical slice**, to express the intended working style compactly and inspect reasoning traces for evidence that the agent adopted it. [12:23](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=743s)
- When an agent rushes an important intermediate phase, consider separating that phase into its own skill so later objectives do not prematurely redirect its attention. [15:12](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=912s)
- Keep skills small by removing duplicated material, accumulated **sediment**, stale references, and **no-ops** that deletion tests suggest do not change behavior. [16:18](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=978s)

01 [0:00 ↗](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=0s)

### Why more skills do not necessarily produce better agents

![Selected presentation frame from Building Great Agent Skills: The Missing Manual at 154 seconds](https://ai.engineer/api/talk-essay-media/f1f3dc08b616f3d57a08feea783b609cd8b3cd1f708280f906c5d3508c78d5dd)

Why more skills do not necessarily produce better agents

The central problem with agent skills is not scarcity. Developers can download, contribute to, and assemble many different skills, yet still struggle to understand how those pieces work together or distinguish effective skills from ineffective ones. Pocock calls this condition **skill hell**: an accumulation of apparent capabilities that does not reliably produce the promised results. [0:00](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=0s)

The problem extends beyond individual developers. Organizations may have operating procedures they want agents to perform, but without a clear understanding of how to translate those procedures into effective skills, the availability of skills does not automatically become operational value. The missing ingredient, Pocock argues, is a shared rubric for assessing what makes a skill work. [0:51](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=51s)

His proposed rubric has four parts: **trigger**, which determines how a skill is invoked; **structure**, which governs how its instructions and supporting material are organized; **steering**, which shapes agent behavior; and **pruning**, which removes unnecessary material after the skill works. Together, these categories turn skill quality into a set of concrete design decisions instead of a vague judgment about whether a prompt seems useful. [1:50](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=110s)

02 [3:28 ↗](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=208s)

### Choose who bears the burden of invoking a skill

![Selected presentation frame from Building Great Agent Skills: The Missing Manual at 294 seconds](https://ai.engineer/api/talk-essay-media/d396f7533d3acedea0f0110cced6994bbb286c6845cd079da5864a58689617e3)

Choose who bears the burden of invoking a skill

A skill can be invoked explicitly by its user, or it can be made available for the model to select on its own. For **model-invoked skills**, the skill description enters the agent’s context and acts as a **context pointer**: the agent can use that description to decide whether to read the associated skill.md file. A skill can instead omit that model-visible pointer, making it available only when the user deliberately invokes it. [3:28](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=208s)

Model invocation increases convenience, but that convenience has a recurring cost. Every model-visible skill adds another description to the context, consuming tokens on requests and presenting the agent with another option to consider. Pocock describes this as **context load**. If an environment contains 100 model-invoked skills, the agent must carry 100 corresponding descriptions. [5:17](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=317s)

User invocation shifts that burden away from the agent and onto the person operating it. The agent receives less ambient context, but the user must remember which skills exist and recognize when to call them. Pocock describes this opposing cost as **cognitive load** and contrasts the primarily model-invoked orientation of superpowers with his preference for directly controlling when his own skills run. [5:17](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=317s)

There is also a reliability tradeoff: a model may decline to follow a context pointer even when its associated skill appears well suited to the task. Pocock prefers explicit invocation because it removes that particular uncertainty and avoids having to evaluate whether the model selects skills at the intended moments. However, he does not present either invocation style as universally superior; each relocates cost and responsibility. [6:16](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=376s)

### Where invocation shifts the burden

**Model-invoked** Model invocation — Agent sees the skill description.

**Context load** Model invocation — Descriptions consume tokens and attention.

**Selection uncertainty** Model invocation — The agent may ignore a relevant pointer.

**User-invoked** User invocation — User explicitly selects the skill.

**Cognitive load** User invocation — User remembers available skills and timing.

Model invocation adds context load and selection uncertainty; user invocation shifts responsibility to the user.

Read the diagram as text
- **Model-invoked.** Model invocation — Agent sees the skill description.
- **Context load.** Model invocation — Descriptions consume tokens and attention.
- **Selection uncertainty.** Model invocation — The agent may ignore a relevant pointer.
- **User-invoked.** User invocation — User explicitly selects the skill.
- **Cognitive load.** User invocation — User remembers available skills and timing.
- Model-invoked → Context load: increases.
- Model-invoked → Selection uncertainty: introduces.
- User-invoked → Cognitive load: increases.

03 [7:22 ↗](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=442s)

### Separate procedural steps from supporting references

![Selected presentation frame from Building Great Agent Skills: The Missing Manual at 477 seconds](https://ai.engineer/api/talk-essay-media/bf93e913909bcf4ad9b56783a03cae519924c4d23c12c5ec10cb72a88f13986e)

Separate procedural steps from supporting references

Pocock breaks most skills into two basic units: **steps** and **reference**. Steps describe the procedure the agent should follow, while references provide the information needed to carry out that procedure. A skill can consist entirely of one category, but identifying the distinction makes it easier to determine what belongs in the workflow and what merely supports it. [7:22](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=442s)

His 2PRD skill illustrates the pattern. Its procedure finds relevant context, confirms test seams with the user, and writes a product requirements document. The confirmation step creates a human checkpoint around testing. Supporting those steps are two references: an explanation of what a test seam is and a product requirements document template. [7:22](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=442s)

The main skill.md file should remain as small as the task permits because shorter skills are easier to maintain, audit, and load into context. The key structural question is whether a piece of reference material is needed every time. In 2PRD, the PRD template and test-seam explanation align with a single recurring workflow, so Pocock treats both as reasonable candidates to remain inside the main file. [8:24](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=504s)

A branching workflow calls for a different arrangement. Pocock’s domain modeling example may update a local glossary named context.md, create architectural decision records, or do neither. Since the associated templates are not universally required, they can live in separate files bundled with the skill. The main skill.md then uses conditional context pointers to load each **external reference** only when its branch becomes relevant. [9:28](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=568s)

04 [11:29 ↗](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=689s)

### Steer behavior with leading words and focused phases

![Selected presentation frame from Building Great Agent Skills: The Missing Manual at 794 seconds](https://ai.engineer/api/talk-essay-media/c9821b0f76d3069f194c56650ff6aeb9ceb5f40e4ef1e3228a4a94844db32b6f)

Steer behavior with leading words and focused phases

A skill can state an intended outcome and still fail to produce the desired behavior. Pocock’s primary steering technique is to use **leading words**: compact terms or phrases that carry substantial meaning and can recur throughout the skill. His proposed mechanism is that the agent repeats those terms in its reasoning and output, reinforcing the intended approach as it works. [11:29](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=689s)

His example addresses an agent that implements software horizontally, completing the database, schemas, API endpoints, and frontend as separate layers. Rather than relying only on a lengthy warning against that pattern, the skill can consistently emphasize **vertical slice**. That phrase directs attention toward getting a small end-to-end implementation working before expanding it, and its appearance in reasoning traces offers a practical signal that the agent has adopted the intended framing. [12:23](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=743s)

The value of leading words depends on consistency rather than reducing an entire skill to a slogan. Pocock recommends repeating concise, meaningful terminology throughout the instructions and experimenting with stronger alternatives when behavior remains misaligned. Agents can also help generate candidate phrases, but the important test is whether the terminology actually appears in the agent’s work and changes the resulting plan. [13:15](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=795s)

A separate steering problem arises when an agent rushes through an intermediate phase because it can already see its final objective. Pocock observes this in plan mode: the agent asks a few clarifying questions and then quickly produces a plan. His alternative separates clarification into a skill called grill with docs and follows it with 2PRD, so the agent sees only the current phase. Hiding later steps can increase **leg work** where deeper investigation matters, although he explicitly notes that splitting every skill into individual phases is unnecessary. [14:15](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=855s)

### How leading words steer implementation

**Leading word** Repeat vertical slice in the skill.

**Reasoning trace** Agent repeats the intended framing.

**Implementation plan** Plan a thin vertical slice.

**Working increment** Get something small working, then expand.

A repeated phrase moves from skill instructions into agent reasoning and then shapes the implementation plan.

Read the diagram as text
- **Leading word.** Repeat vertical slice in the skill.
- **Reasoning trace.** Agent repeats the intended framing.
- **Implementation plan.** Plan a thin vertical slice.
- **Working increment.** Get something small working, then expand.
- Leading word → Reasoning trace: reappears in.
- Reasoning trace → Implementation plan: shapes.
- Implementation plan → Working increment: prioritizes.

05 [16:18 ↗](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=978s)

### Prune duplication, sediment, and instructions that change nothing

![Selected presentation frame from Building Great Agent Skills: The Missing Manual at 1060 seconds](https://ai.engineer/api/talk-essay-media/8c4aa655230e19dbbd0c26590f07079c6524539e9f3284c4983d2ca6d4e6fc2c)

Prune duplication, sediment, and instructions that change nothing

Once a skill works, its remaining size becomes an object of scrutiny. Pocock treats oversized skills as a symptom that other design failures may be present rather than as a useful property in itself. The first corrective is **single source of truth**: procedural instructions, templates, and definitions should not be duplicated across steps or supporting reference material. [16:18](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=978s)

Another failure mode is **sediment**, the gradual buildup that occurs when multiple contributors keep adding material to a shared markdown file without removing or reorganizing earlier contributions. The remedy begins with structure: determine whether each addition applies to every branch, move branch-specific information into the relevant external reference, and remove material that is irrelevant or stale. [17:07](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1027s)

The final target is the **no-op**: an instruction that looks useful but does not meaningfully change what the agent would have done anyway. Pocock gives the example of a paragraph demanding a long, detailed commit message when the agent might produce an adequate message without that paragraph. A practical deletion test asks what changes if the instruction disappears; if behavior remains effectively unchanged, the text may not justify its context cost. [18:05](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1085s)

The complete review returns to the same four questions: whether the trigger balances context load against cognitive load, whether the structure separates steps from branch-specific references, whether leading words and phase boundaries produce the intended behavior, and whether pruning removes duplication, sediment, and no-ops. Pocock presents this as a repeatable framework for improving existing skills and evaluating community-authored ones before relying on them. [19:03](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1143s)

### Related talks

- [AI Coding Workflow: From Product Idea to Tested Implementation](https://ai.engineer/talks/-QFHIoCo-Ko-ai-coding-workflow) Matt Pocock
- ["Software Fundamentals Matter More Than Ever" — Matt Pocock](https://ai.engineer/talks/v4F1gFy-hqg-software-fundamentals-for-ai-coding) Matt Pocock
- [Don't Build Agents, Build Skills Instead – Barry Zhang & Mahesh Murag, Anthropic](https://ai.engineer/talks/CEvIs9y1uog-agent-skills) Barry Zhang · Mahesh Murag

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=0s) Hello, friends. I was dearly hoping to be able to come to the AI Engineer World's Fair, but family matters have intruded, and I'm not able to make it. However, I will not be leaving you empty-handed.

[0:09](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=9s) I'm going to give you the talk that I would have given in San Francisco. This talk is called The Missing Manual: How to Write Great Skills, and I think that the ability to distinguish good skills from bad skills is only getting more important.

[0:22](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=22s) As developers, we seem to be pretty talented at finding different forms of hell for us to go to. In, like, a few years ago, we had tutorial hell, which is where you would go into a bunch of tutorials trying to learn something, not be able to piece it together and sort of, ugh, just get into this cycle

[0:38](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=38s) you couldn't get out of. We had framework hell, where every other 10 minutes, there was a JavaScript framework being announced, and, you know, you had to learn the hot new thing all the time.

[0:48](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=48s) And now, I think we have another version of hell, which is skill hell. Skill hell is where you have all of these skills available, freely available, that you can download, contribute to, you can figure out on your own.

[0:59](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=59s) But you don't really know how the pieces all work together. You can't tell a good skill from a bad skill. And this means that people are trying to piece together these frameworks, trying to try everything that's out there all at once, and they sort of can't, or rather, they don't get the results that the skills themselves promise.

[1:15](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=75s) This is true at an individual level, but it's also true at an organization level, too. Organizations have no way or no understanding on how to build good skills, how to take their operating procedures and turn them into things that an agent can do.

[1:28](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=88s) And if you don't do that, then it's hard to get the bounty that skills can offer. Just one more skill, bro. That kind of seems like what we're saying.

[1:37](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=97s) And I feel a bit of guilt here, too, because we have Matt Pocock Skills, which is my skills repo, which is one of the most popular engineering skill sets out there.

[1:45](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=105s) And so I feel like I want to help the people who use my skills get out of skill hell. So how do we do it? How do we get out of this?

[1:51](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=111s) Well, what is actually missing here? Well, in my opinion, the thing that we're missing is we don't know what makes a skill great. We can't yet look at a skill and go, "Okay, this skill is doing these good things and these bad things."

[2:04](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=124s) There's no shared rubric, no framework for looking at a skill and making it better. And so that's what I'm gonna give you in this talk. I'm gonna give you a skill checklist, a checklist of things you can look at inside the skill to make sure that it's doing what it says it's doing and ways you can improve

[2:19](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=139s) it, ways you can write skills. This checklist looks like this. We start with the trigger of the skill, how the skill is invoked, and the decisions that you need to design there.

[2:29](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=149s) Then the internal structure of the skill, how the skill is actually composed and laid out internally. Then number three is how do you actually steer using the skill? How do you get the skill to tell the agent what to do?

[2:42](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=162s) And then four, how do you make the skill as small as possible? Because once we've got a working skill, we then need to m- basically minimize it, prune out all of the irrelevant stuff, prune out all of the no-ops.

[2:53](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=173s) There's one handy advantage of me not being in the room with you, which is you can immediately go and try this out because I've encoded all of this into a new skill in my repo called Writing Great Skills.

[3:03](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=183s) So if you've got an immediate use case for this, th- just go to this, my skills repo. You know, just close this browser, get out of here, and go and use this skill to either improve your skills or write great new ones.

[3:14](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=194s) But let's start going through the checklist then. We have number one, the trigger, the way the skill is invoked. And in order to talk about this, I'm actually going to do a bit of comparison here, which is that my skills are often compared to another set of extremely popular engineering skills called Superpowers.

[3:28](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=208s) And I'm really often asked the question, "How do your skills compare to Superpowers? What's the difference between them?" To understand that, we need to understand the difference between user-invoked and model-invoked skills.

[3:39](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=219s) Anytime you have a skill, you can always invoke it manually. So the skill sits on your file system. The agent will just be able to pull up the skill and understand what's in there.

[3:49](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=229s) And you can always do that by communicating that to the agent. It doesn't always look like this forward slash, depending on the harness, but you can always user-invoke your skills.

[3:58](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=238s) Another way that skills can be invoked is by the agent itself. These are called model-invokable skills or model-invoked skills. You can take a description, so the description of the skill always ends up in the agent's context, and the agent can look in that and go, "Okay, based on that description, I'm going to invoke the skill," and I

[4:17](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=257s) end up reading the SKILL.md file, which is where the meat of the skill is, into my context window. That's how you invoke a skill. That's what happens when a skill is invoked.

[4:26](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=266s) So this description serves as a kind of context pointer. It sits in the agent's context, pointing to another file where the agent can go if it wants more context.

[4:35](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=275s) For that context pointer, you don't need to put it into the agent's context. It can just be invisible from the agent, and that is what we call a user-invokable skill.

[4:45](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=285s) So some skills can only be invoked by the user because they don't have this context pointer. It's optional. For instance, we can see in my code base design here, this is a model-invokable skill.

[4:55](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=295s) It has a description that ends up in the agent's context window. But if we look at my Grill Me skill instead, we can see it has disable-model-invocation: true.

[5:04](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=304s) This means that this little description here will only show to the user. It won't be visible to the agent. So this then is tip number one. Decide if your skill is user-invoked or model-invoked.

[5:14](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=314s) Now, you might think that model-invoked skills are better, right? Because either the model can invoke it itself or the user can invoke it. It's more flexible. But every time you add a model-invoked skill into your agent's environment, it increases what I'm gonna call the context load on that agent.

[5:31](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=331s) It adds a new description, which is costing you tokens on every request, but also adding a different thing for the agent to think about. So if you have 100 model-invoked skills, that's gonna be 100 descriptions inside the context for your agent.

[5:45](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=345s) So it seems to make sense then to either tamp down the number of model-invoked skills or to just use all user-invoked skills. But user-invoked skills have a different load, which is the more user-invoked skills you have, the higher cognitive load on the user.

[6:00](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=360s) In other words, the more things the user needs to keep in their head, the more, um, skill you require from the pilot. And so if we compare Matt Pocock skills to Superpowers, Superpowers is primarily model-invoked skills.

[6:13](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=373s) It gives the agent superpowers. Whereas my skills, I much prefer to be in full control. That means I get to keep the context load on the agent as small as possible, but it does impose more of a cognitive load on me.

[6:27](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=387s) So I need to understand the skills really deeply in order to get the most use out. So why have I done this? Why did I prefer user-invoked skills? Well, every time you have a model-invoked skill, it-- basically, you get a cost in unpredictability.

[6:42](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=402s) Because every time you have a context pointer pointing from one resource to another, the model may just choose not to follow it. You know, even if it's absolutely perfect for the task, it may just choose not to invoke the skill.

[6:55](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=415s) I much prefer removing that level of unpredictability, imposing a bit more cognitive load on the user, and what you get is just

[7:03](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=423s) You- you're removing a class of problem from even being a problem. Because this unpredictability leaves people to need to eval their skills to make sure they're being called at the right time, which is, uh, really nasty, and it's a problem that I prefer to avoid.

[7:16](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=436s) But what I'm hoping to show you here is that model-invoked skills and user-invoked skills both have their own costs. So it's not an easy decision which one you choose.

[7:24](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=444s) So that then is the trigger, how the skill gets invoked. Now let's talk about the structure, the internal layout of the skill. I think of there as being two main units that you need to put into most skills.

[7:37](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=457s) These two units are the steps and the reference. The steps are the step-by-step procedure that the skill is going to walk through, and the reference is any supporting information that helps it walk through those steps.

[7:49](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=469s) You can have skills that have no steps and are only reference, and you can have skills that are no reference and only a set of simple steps to walk through.

[7:58](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=478s) But if you start thinking of skills as composed of these two units, it really helps just break them down a lot more. If we look at an example, one of my skills called To PRD creates a product requirements document out of the current context window.

[8:10](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=490s) It's got three steps in it. So it finds the relevant context, it confirms the test seams with the user, so there's like a little human in the loop checkpoint there just to make sure we're not doing anything weird with the testing, which I find really important, and then we write the product requirements docu- To handle those three

[8:28](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=508s) steps, we've got two bits of reference material. We've got a little bit of reference on what is a test seam, and then we've got a product requirements document template.

[8:37](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=517s) So, uh, just a literal Markdown template which is used to write the PRD. So this is a great way to write a skill from scratch. You work out if you need some steps, then you write those steps, then you work out what reference material those steps need, and you put it in a separate little spot in the

[8:53](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=533s) skill which is for reference material. However, there's a really important constraint that we need to think about, which is tip number three, we want to make the main SKILL.md file as small as possible.

[9:04](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=544s) Every skill is composed of its description and then a SKILL.md file, and then any reference material that branches off that. And this SKILL.md file, if we make it small, then we're saving in a bunch of different ways.

[9:16](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=556s) Smaller skills are just easier to maintain, easier to audit, fewer words to think about. And every time you shave off a word, that is a token shaved that-- multiple tokens shaved from your skill's cost.

[9:28](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=568s) So I do believe that small skills are really important both for maintainers and for users. One really useful way you can make your skill smaller is by thinking about the different branches of the skill, the different ways the skill can be used.

[9:42](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=582s) Because if you have reference material that's only used in one branch, then that's a candidate for being removed from the main SKILL.md. For instance, if we look at my To PRD here, we have two pieces of reference material, what is a test seam, and the PRD template.

[9:56](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=596s) Well, we need the PRD template every single time because we are always creating a PRD, and we probably also need the what is a test seam information every time because we're always asking about the test seams.

[10:07](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=607s) So To PRD, there's only one branch, and all the reference material belongs on that branch, so it probably also belongs in the SKILL.md file. However, if we look at a different skill of mine, which is domain modeling, domain modeling does two things.

[10:20](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=620s) It updates a local glossary called context.md, and then it also creates architectural decision records. In other words, it's doing two different things. Or it might actually choose to do neither of these, in which case it doesn't need the template and it doesn't need the ADR template either.

[10:37](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=637s) So in other words, domain modeling has two or maybe three branches, and this means that we don't need to include the ADR template or the context.md template into the main skill.

[10:47](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=647s) They can be moved into separate zones. The way you do that is you have the SKILL.md file, then you put it behind a context pointer, and you point the context template to a separate Markdown file inside the skills folder.

[11:01](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=661s) That context pointer literally just says, "If you need the template or if you need to update the context.md file, go to this file," and I call that an external reference.

[11:11](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=671s) It's a reference that's external to the SKILL.md that you can just easily reference, the agent can pull in very easily because it's bundled along with the skill. So this is a technique you can use for making the SKILL.md as small as possible, which is-- has so many benefits.

[11:26](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=686s) Hide branching reference material behind context pointers. In other words, if you feel like your skill is gonna be used in lots of different ways, then take the reference material that's relevant for those branches and hide them behind context pointers.

[11:38](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=698s) So that is structure. We need to think about making the SKILL.md super-duper small. We need to think about the branches in our skill, moving material out behind context pointers.

[11:48](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=708s) And we need to think about steps and reference, which are the two main units inside a skill. Let's go next to steering, the actual ways we get the agent to do what we want it to do.

[11:58](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=718s) And for me, steering comes down to one really cool technique, which is the kind of main thing I want you to get from this talk. This technique fixes this issue, which is the agent doesn't do what I want.

[12:11](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=731s) In other words, I specify something in the skill, I think that I've been clear, and then it just doesn't do the thing. Now, I think the main reason this happens is because you're not using a technique called leading words.

[12:23](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=743s) The idea of leading words, or leitwort if you like literary theory, I suppose, is that there are certain words that Pack in a bunch of meaning into a very small space.

[12:33](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=753s) These leading words are really powerful with agents because you put the leading word in the skill itself, in the text, and then the agent will repeat the leading word back to itself as part of its operations, as part of its thinking tokens, and as part of its output to you.

[12:49](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=769s) And then, because it's re-emphasizing that word, and that word hopefully describes what you want from the agent, that then goes and changes its behavior. Let's make this more concrete with an example.

[13:00](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=780s) So let's imagine that we have a problem, which is a classic problem with agents, which is that they code layer by layer. In other words, if you give them a big tranche of work to do, they will generally code up all of the database layer, then all of the schemas, then all of the API endpoints, then all

[13:15](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=795s) of the front end. They don't do the sort of typical, um, human thing, which is to seek feedback early on, get something small working, and then expand out from there.

[13:25](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=805s) Now, we can try to encourage the agent to do that by just saying, you know, "Don't code layer by layer. Um, make sure that you create a small slice first and then go from there."

[13:33](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=813s) But what if instead we used a leading word? We said, "Vertical slice" is our leading word. We want to slice up the work, instead of horizontal slices, into vertical slices.

[13:44](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=824s) A vertical slice is a pretty well-known terminology in development, and so this will hopefully trigger the agent's priors, and it will understand what we mean. We don't just have to, like, have a two-word skill where it just says, "Vertical slice."

[13:56](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=836s) What we're doing is we're packing lots of meaning into a relatively short phrase that we then repeat throughout the skill. The cool thing about this technique is you can know if it's worked because you say, "Vertical slice" in your skill, and then you'll notice in the reasoning traces that it's saying, "Okay, we're gonna do this as a

[14:11](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=851s) thin vertical slice," then you should get better implementation plans. Everyone I've explained this technique to sort of feels like, "Oh yeah, I've been doing that for a while. I've been using these little phrases to try to encourage the agent to do what I want."

[14:25](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=865s) All I'm asking you now is to use those consistently within your skills and watch in the thinking traces as the agent adopts your way of doing it. So often, if the agent isn't doing what you want, you need to make your leading words more consistent, more powerful, and look for others.

[14:42](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=882s) Because, you know, English is a pretty wide API in terms of different functions you can call, different things you can experiment with, and there are many leading word candidates out there, and agents are actually pretty good at helping you think of them.

[14:54](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=894s) Another little lever you can use with agents is sometimes the agent just doesn't do enough legwork. What I mean by this is that, okay, we're on a step, let's say, and maybe the step is to ask clarifying questions or to explore the code base, and the agent just doesn't do enough of it.

[15:13](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=913s) It doesn't put enough effort into that particular step. A real classic case of this, and something that I have found almost everywhere it exists, is plan mode. Because in plan mode, we have two steps.

[15:24](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=924s) We have ask clarifying questions and then create a plan. And what I have found in every single implementation of plan mode I've tried is the ask clarifying questions just, you know, doesn't ever do enough legwork.

[15:36](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=936s) It sees that its ultimate goal is to create a plan, and so it just does a small amount of legwork with ask clarifying questions, asks you a couple of things, and then eagerly creates the plan.

[15:46](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=946s) So what was my solution here? Instead of doing plan mode, I instead have a skill called Grill with Docs, which is kind of my ask clarifying questions phase. And then I split that up into a separate skill.

[15:59](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=959s) So I split the planning into its own skill. So Grill with Docs now is its own skill where the agent only sees that part of the process, and then after Grill with Docs completes, we then go and do To PRD.

[16:12](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=972s) In other words, we have step one and step two, but the agent only sees one step at a time. So this is a really cool technique for increasing legwork on the step that you're on by hiding the future goal, hiding the future steps.

[16:26](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=986s) It's not always necessary to split skills into individual steps, but in particular cases where you really want an extra chunk of legwork, it really-- there's no technique like it.

[16:37](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=997s) It works very, very well. So that is steering, using leading words to capture what you want in small, reusable tokens, and then making sure that it's doing the right amount of legwork per step.

[16:48](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1008s) So let's head now into pruning. Now, pruning really is just a quick-fire set of failure modes, different things that you can get wrong. And the first is fairly obvious, is we do not want massive skills.

[17:00](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1020s) Massive skills are usually a kind of symptom of something else going wrong, so a symptom of one of these other failure modes. And the first one is pretty simple.

[17:09](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1029s) Don't repeat yourself. You need to make sure you're watching out for duplication. And in general, I like to have every part of the skill to have a single source of truth.

[17:19](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1039s) In other words, if you have a piece of reference material like the PRD template, let's say, or something even smaller, like what is a test seam, you make sure that you don't repeat that in several places or, like, cover multiple steps in multiple places.

[17:32](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1052s) Just make sure each part has a single source of truth and you're not repeating yourself, even across reference material too. The next way that skills get big is via sediment.

[17:41](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1061s) And sediment is just a classic thing when people are working on the same set of docs, really, which is that everyone starts contributing to a shared Markdown file. People add their own stuff.

[17:54](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1074s) They don't feel brave enough to delete and modify anyone else's. And so you just end up with this huge amount of sediment with often irrelevant material for the skill, especially stuff that hasn't been laid out properly.

[18:05](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1085s) With a skill with a lot of sediment, you really need to look at structure. That's the first thing you need to do. You need to make sure that the stuff that's been added is relevant for all branches.

[18:14](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1094s) If it's not, then move it into the correct branches. Or if it's just totally irrelevant, maybe just remove it or kill it. Or maybe there's stuff in there that's totally stale, in which case you just need to kill it dead.

[18:24](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1104s) The next failure mode is really common when an agent writes your skills, which are no-ops, so things inside the skill that appear to do something but don't actually influence the agent's behavior inside the context of the skill.

[18:38](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1118s) Let's imagine we have an implement skill and we have an entire paragraph of the skill that tells the agent to write a long detailed commit message. What would happen if you just deleted that paragraph?

[18:48](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1128s) Well, the agent would probably still write a decent, like, long commit message. People ask me a lot how I get my skills so small, and it's just using these techniques, using deletion tests, using, um, making sure that I compact things into leading words, I don't have anything irrelevant in there, and I don't have any sediment.

[19:06](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1146s) And that finally brings us to the full sweep of things. Number one, we check the trigger. We make sure that it's firing at the right times. We check whether we're imposing context load or cognitive load.

[19:17](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1157s) With structure, we think about branches. We think about, um, uh, structuring things into steps and reference. And we make sure that, uh, material that's only relevant for one branch is outside of the main SKILL.md.

[19:29](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1169s) For steering, we're thinking about condensing text down into leading words and watching those leading words appear in the reasoning traces. And we're also thinking about legwork. Should we break this skill down further to increase its focus on the current phase by hiding the future phase from it?

[19:46](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1186s) And with pruning, we're doing a final pruning pass over the entire skill, watching out for sediment, watching out for crud, and watching out especially for no-ops. Now, all of this stuff, the best way to get started with this framework is inside this skill, inside the Writing Great Skills skill.

[20:02](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1202s) You can check it out from [REDACTED:username]/skills, download it, uh, use it to improve your own skills, and maybe even use it to run over some community, uh, authored skills so that you can check that the skills that you're actually pulling in are any good.

[20:15](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1215s) If you wanna follow along with my stuff, then I have a newsletter up on aihero.dev, and my plans for the next few months are to release an AI coding crash course, which is an intro to a lot of the stuff I've been talking about and how you get off the ground working with engineering and AI.

[20:30](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1230s) I hope that what I've given you is enough to help you escape from skill hell, or at least try to make the bitter journey out of there. I'm so sorry not to be able to attend in person, but thanks for watching.

[20:41](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1241s) I'll see you very soon
