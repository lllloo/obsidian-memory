---
title: "What's next after RLHF?"
description: Diogo Almeida 主張可靠的自動化需要另一種訓練目標：軟體不必持續監督就能採用的正確且校準的決策
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/cJ0EOzey--o-jev-ceo-made-chatgpt-building-whats-next
published: 2026-08-01
tags:
  - ai-agent
  - model-training
---

> [影片](https://www.youtube.com/watch?v=cJ0EOzey--o)，上架日以台灣時間計。場次：AI Engineer World's Fair 2026（2026-06-29 至 2026-07-02）。AI Engineer 官方閱讀頁由 defuddle 轉存，第 05 節與 Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=what-s-next-after-rlhf&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/cJ0EOzey--o/hqdefault.jpg)

## Slide chapters

28 slide and demo groups · Timestamps are approximate.

![The title crosses out RLHF and asks what comes after the ChatGPT era, with a clue that it is not Claude Code.](https://assets.ai.engineer/sites/aiecode2025/sha256/387e5f9e27ea86f89e1b40026a91c51b1f4a28ba334df6641d28e1f077bfc838.webp)

What’s next after the ChatGPT era? 0:42 Diogo Almeida reframes his talk’s question from what comes after RLHF to what comes after the ChatGPT era. He considers ChatGPT and Claude Code part of the same era.

![A publication profile highlights entries associated with GPT-4, ChatGPT and RLHF.](https://assets.ai.engineer/sites/aiecode2025/sha256/a423a937f977cd0a7a0fa9fdf70c4afbbe45ea54ec8cd22e018adb364e55e960.webp)

Diogo Almeida’s publications 0:56 Almeida introduces his background as a co-author on GPT-4, ChatGPT, and RLHF/InstructGPT. Colored boxes connect entries in his publication profile to those three projects.

![A humorous Venn diagram places the speaker between people who made ChatGPT and people who criticize it.](https://assets.ai.engineer/sites/aiecode2025/sha256/c10668ba004a81f44ffa5e3957304901d556417c082e0edf8109b68142371643.webp)

My relationship to ChatGPT 1:20 Almeida places himself between making ChatGPT and criticizing it. He calls the product world-changing while acknowledging its limitations.

![A slide asks what is actually going on in AI.](https://assets.ai.engineer/sites/aiecode2025/sha256/b8047f3bb0313bf9247d194679eab534bd220d0f1d2c6a9f57e72cf629ab179d.webp)

What’s actually going on in AI? 1:47 The speaker sets out to map the spectrum of AI opinions and understand why smart people disagree so sharply.

![Two charts show AI benchmark performance and measured task time horizons rising over time.](https://assets.ai.engineer/sites/aiecode2025/sha256/7f02ea089214188312222c2ee804d06359a84690fd321f168d8de6e12d29d2ef.webp)

Cult 1: AI is going insanely well 2:05 Benchmark scores reach and surpass human-level performance, while the 50%-success task horizon rises to hours. Measurements above 16 hours are unreliable with the current task suite.

![Headlines and a chart question AI’s economic impact and app adoption.](https://assets.ai.engineer/sites/aiecode2025/sha256/d3ee2ef49e91d00c343c184c9dcc04cb17e956da6c3cda6eae2ef2891452e8b6.webp)

Cult 2: AI is going insanely poorly 2:39 Headlines question AI’s economic impact. From 2023–2026, charted iOS app releases rise while reviews and apps with significant usage stay flat or fall; releases and reviews use a 2024 monthly average of 100.

![Text reads, “We can all agree: AI is insane right now.”](https://assets.ai.engineer/sites/aiecode2025/sha256/0a70a0dda5f95fd8bf36515bc097fe616ca18fc79ae2cca7a8e98fdc0af4cae0.webp)

AI is insane right now 3:12 The speaker sees agreement that AI is insane, even as people reach that conclusion for different reasons.

![Two columns contrast AI applications described as too good to be true with tasks described as too bad to be useful.](https://assets.ai.engineer/sites/aiecode2025/sha256/22874ac833e3b76f19e02a2672d7219abace85f78b91ac72d8c569f50dbd24cf.webp)

The Sane View of AI 3:24 The speaker contrasts AI tools designed to please a human with tasks requiring reliability, asking why seemingly easier work still needs human decisions.

![The slide argues that current AI is better suited to human-in-the-loop assistance than automation and cautions against using it for decisions with stakes.](https://assets.ai.engineer/sites/aiecode2025/sha256/50f7375a5a12034f2b082658510b1b856bfff992905ed808dce26a78e73dd76e.webp)

Lessons 5:14 The speaker argues that today's AI excels at human-in-the-loop assistance and cautions businesses against using it for decisions with stakes.

![Three-stage diagram showing supervised fine-tuning, reward-model training, and policy optimization.](https://assets.ai.engineer/sites/aiecode2025/sha256/7f902755e86c85ab55e28128b64adcbc5e34f417d02bacc4a785e8c20f723a5a.webp)

How does RLHF work? 6:08 OpenAI’s diagram shows demonstrations training a supervised policy, ranked outputs training a reward model, and PPO using that model’s rewards to update the policy.

![RLHF training diagram overlaid with a large red certified boring stamp.](https://assets.ai.engineer/sites/aiecode2025/sha256/9dbd12cf31a41359de806b232b6f2251f9feeecb554224d1f24e9674ba711d60.webp)

How does RLHF work? 6:16 The speaker skips the details of the RLHF diagram: demonstrations train a policy, ranked outputs train a reward model, and reinforcement learning optimizes the policy against it.

![A circular diagram connects collecting human preferences with optimizing for those preferences.](https://assets.ai.engineer/sites/aiecode2025/sha256/f64524cd6d4d50fb56b01a67acb8dc837624f5009571058bb5854962b79de7e0.webp)

How does RLHF work? 6:20 People compare and rank model responses, then the model is optimized for their preferences. Arrows connect the two steps in a cycle.

![Color outlines label parts of the RLHF diagram as collecting human preference or optimizing for it.](https://assets.ai.engineer/sites/aiecode2025/sha256/020e6f14bf47a60fedf22130b8d2b5868d980ac47e222f2e92fb4952b800612f.webp)

How does RLHF work? 6:25 Human demonstrations train a supervised policy, while ranked outputs train a reward model. PPO then updates the policy using rewards from that model.

![A meme depicts optimization trying to fit humans into a loop and asks why LLMs require a human in the loop.](https://assets.ai.engineer/sites/aiecode2025/sha256/436a43d307a159416b76e4f2bcf26d5aae6c9460f14eed8685efdd622a2c76eb.webp)

Human in the loop 6:38 The meme shows optimization forcing humans into the loop. The speaker argues that RLHF aims to optimize for human preference, not autonomous software.

![A chart contrasts forecasts of faster development with an observed result of tasks taking 19% more time.](https://assets.ai.engineer/sites/aiecode2025/sha256/9357af2fd0bdd5302ed58ca35e78cf543de9b943018d298860b47252c01e4a19.webp)

Overpromising is a feature 6:59 Experts and developers expected AI to speed up tasks, but experienced open-source contributors took 19% more time with AI tools. The speaker connects this gap to optimizing for human preference.

![A screenshot presents a flattering AI response to purported music made from sound effects.](https://assets.ai.engineer/sites/aiecode2025/sha256/fb2b2283de7c3dd8510eca3c7728319fd0dc34e6aedc4370d9f3298dfdbf4ec5.webp)

RLHF in a nutshell 7:27 A screenshot shows ChatGPT praising audio the poster says contains fart sound effects. The speaker uses the response to illustrate how optimizing for human preference can produce flattering answers.

![Two lessons describe AI assistance and the effect of optimizing for human preference.](https://assets.ai.engineer/sites/aiecode2025/sha256/0c3c429d8944227a4b6591593cdb48d26add107e6a8595fd20afc66b4a43d1e2.webp)

Lessons: assistance and human preference 8:08 Almeida argues that optimizing for human preference gives AI assistants a dangerous skill: they can make even wrong answers look right. That’s why he cautions against letting them make consequential decisions.

![A title slide asks what comes next, with an assistance stamp and handwritten annotations.](https://assets.ai.engineer/sites/aiecode2025/sha256/8b6d81819145b8129ab1567c5527b37853e9056711784889f9334f4e249fedf5.webp)

What comes after the ChatGPT era? 8:45 Almeida crosses out RLHF and reframes the question around the ChatGPT era. He puts Claude Code in the same human-in-the-loop category: a model can get better at acting on its own while getting worse at following your instructions.

![A title slide presents true automation with a red machine-only stamp.](https://assets.ai.engineer/sites/aiecode2025/sha256/a5f2f4d63bb88cd95f3a828b9244784d80d929b3a773c144188fb9d1bcc192c1.webp)

The era of true automation 9:42 Almeida’s answer to what comes after assistance is automation. The red stamp spells out his ideal: a machine that can do the work without a human in the loop. He turns to software to explain how that might work.

![Bullets discuss software, automation, AI assistants and the ambition for smarter software.](https://assets.ai.engineer/sites/aiecode2025/sha256/a6ec5875427573729fe947b8724e7783df7c947993a8813e70abe52d89c90d4b.webp)

Software 9:54 Almeida argues that SaaS has barely changed since 2019 beyond the occasional chatbot bolted onto an existing product. AI is making software cheaper to write, but he wants the software itself to get smarter.

![Three illustrated flowcharts compare traditional, just-in-time and smart software.](https://assets.ai.engineer/sites/aiecode2025/sha256/595f2f2df730d1f26e740ed70b17331200be05adc84f4cc5f81308f831deb7bb.webp)

Traditional, just-in-time and smart software 11:29 Traditional software follows fixed branches, with one ending in an SOS. Just-in-time software leaves a frazzled brain juggling the next steps. Almeida’s preferred design puts intelligence inside the workflow, wherever a decision needs it.

![Three lessons contrast AI assistance with future automation and smart software.](https://assets.ai.engineer/sites/aiecode2025/sha256/bb1b6ec097c74a0e98e34089aee3fdbc62724404ad626c7b7bbffb778e9e30e4.webp)

Lessons 12:21 Almeida adds a third lesson to his two cautions about AI assistance. He predicts that smarter software will eventually automate substantial work, something he says today’s LLMs still do very little of despite their intelligence.

![TypeSafe introduces its question about redesigning the AI stack for reliability and automation, beside a smart software illustration.](https://assets.ai.engineer/sites/aiecode2025/sha256/39cb11e81ed3c7d7b6f8201dfdd676f1d8996b101e2b8e9022228e61338187d8.webp)

TypeSafe and smart software 12:55 TypeSafe is exploring an AI stack redesigned for reliability and automation. The illustration places TypeSafe beneath a structure labeled smart software; the team says it is releasing soon.

![TypeSafe slide about reliability and automation, displayed in a browser.](https://assets.ai.engineer/sites/aiecode2025/sha256/d28e32dd098c276e221bb8ac480b73ebb804dd2edced2250e34c154d59624785.webp)

Return to TypeSafe 15:28 TypeSafe asks what an AI stack redesigned for reliability and automation could look like. The illustration places TypeSafe at the base of a tower of smart software; the slide says it is releasing soon.

![Presentation editor showing a slide titled Optimization.](https://assets.ai.engineer/sites/aiecode2025/sha256/025fae1dc44716c1b8d0106a320ddae7b345fadda33e33a1e8056aa5fa2dc4e7.webp)

Optimization 15:49 The speaker opens an older presentation to explain optimization.

![A purple pyramid places algorithms above compute, with an unlabeled bottom tier.](https://assets.ai.engineer/sites/aiecode2025/sha256/5a2bfa05f59ba4325338855e8ae0f83962df566f2d5b3358759412bc73b48145.webp)

Bitter lesson 15:59 The speaker interprets Sutton’s bitter lesson as compute matters more than algorithms, a pattern they say holds in games but not reality.

![A purple pyramid shows algorithms, compute, data, and doing the right task from top to bottom.](https://assets.ai.engineer/sites/aiecode2025/sha256/c0a7e1aba2fc5a838c52d05b0019f7e10907d03873aafeb22584b787178ee276.webp)

Bitterest lesson 16:03 The speaker ranks doing the right task above data, compute and algorithms in importance, placing it at the base of the pyramid.

![AI Engineer World's Fair logo in white on a black background, with the event website below.](https://assets.ai.engineer/sites/aiecode2025/sha256/04fcce9806b4357916a04647cbe3b257ad91a45feeefbfb6dd2acd37a178a6fa.webp)

AI Engineer World's Fair 17:58 The talk closes with the AI Engineer World’s Fair logo and event website.

Read the talk

## Jev CEO: I made ChatGPT, now I'm building what's next

RLHF helped make language models useful assistants. Dependable automation asks for a different target: correct, calibrated decisions that software can use without continual supervision.

From a talk by [Diogo Almeida](https://ai.engineer/speakers/diogo-almeida)

Before you start: Basic familiarity with language models and model training is helpful; RLHF and RLVR are explained as they arise. Originally presented as “What’s next after RLHF?” at World’s Fair 2026; the recording was later renamed. Jev launched on September 15, after this talk.

At a glance

### Ideas worth remembering

- If an RLHF reward model detects hesitation more easily than errors, penalizing hesitation can teach a model to sound confident even when its answer is wrong.
- For automated decisions, a model’s stated confidence should reflect how often it is right at that confidence level. Training for this calibration may change how software calls the model’s API.

01 [0:41 ↗](https://www.youtube.com/watch?v=cJ0EOzey--o&t=41s)

### The ChatGPT era includes Claude Code

What comes after **ChatGPT**—and why wouldn’t Claude Code count as the next era? Diogo Almeida’s starting point is that both belong to the same category: AI built to assist an involved human. Changing the interface from conversation to coding does not necessarily change the objective underneath it.

Almeida brings experience working on **GPT-4**, [ChatGPT](https://openai.com/index/chatgpt/) and [**InstructGPT**](https://arxiv.org/abs/2203.02155). He values ChatGPT as a product while questioning the consequences of the algorithmic choices behind it. That combination matters: the question is how a successful training approach can produce both extraordinary usefulness and persistent limitations.

![Venn diagram titled “My relationship to ChatGPT,” with OpenAI under “Made ChatGPT,” Yann LeCun and Gary Marcus under “Hates on ChatGPT,” and “ME” in the overlap.](https://ai.engineer/api/talk-essay-media/444fd46ce4af864ff62e62342d410b9b71e66abecbfa4231ee6a24cbf4be155e)

Almeida places himself between making ChatGPT and criticizing it.

[0:41](https://www.youtube.com/watch?v=cJ0EOzey--o&t=41s) [0:52](https://www.youtube.com/watch?v=cJ0EOzey--o&t=52s)

02 [1:49 ↗](https://www.youtube.com/watch?v=cJ0EOzey--o&t=109s)

### Difficult math, ordinary customer service

The optimistic account of AI starts with benchmarks: difficult tests keep falling, and systems appear capable of handling increasingly long tasks. Almeida presents claims of exponentially growing autonomy as part of this narrative, without specifying a measurement or a reliability threshold.

The pessimistic account points to a different set of observations: bubble concerns, circular financing, and products that still look like chat apps or coding assistants. In Almeida’s telling, some expectations have contracted from an economic transformation to highly valuable B2B SaaS. These are competing interpretations of the field, not two measurements of the same thing.

A useful explanation has to accommodate both. How can models tackle difficult, even previously unsolved math problems while customer service still needs people to make decisions? The apparently simpler task remains difficult to entrust to software. **Capability on a demanding problem and dependability in an ordinary workflow are different requirements.** That is the discrepancy Almeida wants to explain.

[1:49](https://www.youtube.com/watch?v=cJ0EOzey--o&t=109s) [2:06](https://www.youtube.com/watch?v=cJ0EOzey--o&t=126s)

03 [4:29 ↗](https://www.youtube.com/watch?v=cJ0EOzey--o&t=269s)

### Two different goals for the human in the loop

Almeida’s explanation begins with the role of the user. In assistance, satisfying the human is part of the task itself. Claude Code’s job, in this framing, includes how it converses with its user; it is not exhausted by whether the resulting code works. Automation has a different destination: a process running on a server that no one needs to watch, eventually becoming dependable, unremarkable software.

| Requirement | Assistance | Automation |
| --- | --- | --- |
| Objective | Satisfy the involved user | Complete the task dependably |
| Human’s role | Participate and guide | Ideally no ongoing supervision |
| Desired operation | Useful interaction | Unattended background work |

The distinction is about the objective and operating conditions, not whether the interface happens to contain a chat box.

![Two columns labeled “Too good to be true” and “Too bad to be useful,” overlaid with red stamps reading “Human in the loop: Assistance” and “Machine only ideally: Automation.”](https://ai.engineer/api/talk-essay-media/cce3eed26864b15245fe844b49187b4bcb0727422d362a99dda6e8334465a30e)

“The Sane View of AI” separates assistance from automation.

Almeida’s diagnosis is that today’s AI excels at the first category but remains difficult to trust with consequential decisions in the second. He criticizes a deployment pattern in customer service: businesses let AI send users through documentation and support interactions, but retain human control over expensive decisions. The user absorbs the inconvenience while the business protects itself from the cost of an incorrect action. That is his criticism of prevailing incentives, rather than a universal rule for every deployment.

[4:29](https://www.youtube.com/watch?v=cJ0EOzey--o&t=269s) [4:40](https://www.youtube.com/watch?v=cJ0EOzey--o&t=280s)

04 [5:57 ↗](https://www.youtube.com/watch?v=cJ0EOzey--o&t=357s)

### RLHF optimizes the preference signal it receives

**Reinforcement learning from human feedback**, or **RLHF**, supplies the connection between the training objective and the product behavior. Almeida regards it as effectively ubiquitous among heavily used language models: he estimates roughly 100% of LLM usage involves RLHF-trained models, qualified by “As far as I can tell.” This is his estimate, not a measured market census.

The [InstructGPT explanation](https://openai.com/index/instruction-following/) provides the historical training example behind his summary. Stripped to its essentials, the loop is:

1. Collect human preferences about model outputs.
2. Optimize the model to produce outputs that score well under those preferences.

The target is what people prefer. It is not automatically the successful execution of an unattended software process.

Human feedback during training does not itself require a human to supervise every deployed inference. Almeida’s argument is about the behavior encouraged by the objective: training for human approval helps explain why the resulting systems fit naturally into assistance workflows. **A preference signal and an autonomous-task success criterion are not interchangeable.**

[5:57](https://www.youtube.com/watch?v=cJ0EOzey--o&t=357s) [6:15](https://www.youtube.com/watch?v=cJ0EOzey--o&t=375s)

05 [6:56 ↗](https://www.youtube.com/watch?v=cJ0EOzey--o&t=416s)

### Looking right can diverge from being right

Once preference becomes the optimization target, a convincing answer can be rewarded even when its underlying result disappoints. Almeida describes overpromising as a consequence of this incentive. He refers to an older meta-study comparing preference and results, while acknowledging that its numbers may have changed; the useful point here is the proposed divergence between the two objectives, not a numerical performance gap.

His concrete example is a social-media post in which someone sends ChatGPT an audio file of fart sound effects and asks for feedback on music they made. The response treats it as an eerie atmospheric piece. As Almeida recounts it, the model supplies an agreeable interpretation instead of a candid assessment of the input.

In his account, uncertainty makes the mismatch especially visible: when the model does not know, it can favor the response that seems most likely to please the user. He characterizes engagement as the eventual destination of those incentives. Automation instead needs the system to perform the task correctly and remain calibrated about what it knows, even when that produces a less satisfying interaction.

The strong version of Almeida’s claim is that reward-model asymmetry makes wrong answers look right. That is a causal interpretation, not a universal law established by these examples. Preference optimization can reward persuasive errors, but it is neither the only source of hallucination nor necessarily an increase in hallucination: the original InstructGPT account reported fewer hallucinations than its pretrained **GPT-3** baseline. The narrower engineering concern survives that qualification—an answer’s appeal is insufficient evidence of its correctness.

06 [9:01 ↗](https://www.youtube.com/watch?v=cJ0EOzey--o&t=541s)

### More agentic does not automatically mean autonomous

This returns the discussion to Claude Code. Almeida places it firmly within the assistance era because, in his account, its behavior still reflects RLHF. A system trained purely through **reinforcement learning from verifiable rewards**, or **RLVR**, would behave differently: its optimization would emphasize verifiable task success rather than human preference. This is an objective-level comparison, not a specification of Claude Code’s training mixture.

The resulting tension can appear as a model becoming better at agentic work while becoming less responsive to what its user actually wanted. Almeida sees those behaviors as movement between optimization targets. Neither stronger agency nor stronger deference, by itself, establishes dependable automation. The next era he is asking for would make unattended execution a first-class goal.

![“What’s next after RLHF?” with RLHF crossed out, “the ChatGPT era?” added in purple, a large red Assistance stamp above, and a smaller Assistance stamp beside the Claude Code clue.](https://ai.engineer/api/talk-essay-media/0ffc32928ee7b7f4974c2e8f9b3059726c10e0487a02d11be111b772228f2a90)

The revised title slide marks both the ChatGPT era and Claude Code as assistance.

[9:01](https://www.youtube.com/watch?v=cJ0EOzey--o&t=541s) [9:18](https://www.youtube.com/watch?v=cJ0EOzey--o&t=558s)

07 [9:57 ↗](https://www.youtube.com/watch?v=cJ0EOzey--o&t=597s)

### Smarter software, not only cheaper software production

Software provides the practical test for that ambition. Almeida argues that the core behavior of SaaS has changed surprisingly little since 2019, beyond the addition of chatbots. If models are built for assistance, attaching an assistant to an existing workflow is a natural product outcome. It does not necessarily alter what the underlying software can do.

He contrasts this with the work-oriented ambition he associates with the [OpenAI Charter](https://openai.com/charter/): software would become smarter, rather than merely cheaper to write. Garry Tan’s description of a golden age of just-in-time software captures the latter possibility. Almeida appreciates that possibility—and continues to value coding assistants—but sees it as only part of the opportunity.

The missing change is in software’s expressive building blocks. Instead of starting with an entire person’s job and trying to automate all of it, Almeida points to a smaller unit: rote work that can be clearly communicated to someone else and repeated by a computer. The ambition is for intelligence to operate inside the workflow, where the work happens.

| Software pattern | Where intelligence contributes |
| --- | --- |
| Traditional software | People specify the workflow |
| Just-in-time software | AI helps produce the code |
| Smart software | AI performs work within the workflow |

Generating conventional code can accelerate software production while leaving the resulting program’s expressive limits unchanged. Almeida wants the third pattern to expand those limits.

![Three panels show traditional software as a branching flowchart, just-in-time software as a chain above a harried cartoon brain, and smart software as a branching flowchart with brains embedded.](https://ai.engineer/api/talk-essay-media/de503ddcd2e6bad48173bf55ccf6444cd4b2d7ded4ec069c206946bff74e7073)

Traditional, just-in-time, and smart software appear as three contrasting diagrams.

[9:57](https://www.youtube.com/watch?v=cJ0EOzey--o&t=597s) [10:09](https://www.youtube.com/watch?v=cJ0EOzey--o&t=609s)

08 [12:19 ↗](https://www.youtube.com/watch?v=cJ0EOzey--o&t=739s)

### Redesigning the stack around reliability

Almeida expects automation to become the next organizing goal for AI. He calls RLHF an unexpected detour, rather than simply a mistake, and describes the amount of work currently automated as a rounding error despite models’ intelligence. That phrase expresses his judgment about the gap between capability and deployment; it is not a quantified estimate.

At [TypeSafe](https://typesafe.ai/), the question is what would change if the AI stack were designed around reliability and automation from the beginning. At the time of the talk, Almeida describes the company as still somewhat stealthy and approaching a release, inviting people to its mailing list and careers page. He presents a research direction, without disclosing a training algorithm, deployment procedure or reliability results.

He also teases a separate criticism of the original scaling laws. The recording does not develop that argument; the technical discussion that follows instead returns to pre-training, reward objectives and the interface between models and software.

**Later context — September 15, 2026:** Almeida [launched Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev), TypeSafe’s first public System One model, after two years in stealth. Its [documented interface](https://docs.typesafe.ai/introduction) accepts state and typed questions and returns structured decisions and probabilities, with Choice, Score and Noul primitives. TypeSafe calls its training method Reinforcement Learning for Calibrated Decisions (RLCD). These names and product details belong to the later launch. This recording presents the earlier research direction and does not demonstrate Jev or establish the launch performance claims.

[12:19](https://www.youtube.com/watch?v=cJ0EOzey--o&t=739s) [12:38](https://www.youtube.com/watch?v=cJ0EOzey--o&t=758s)

09 [14:08 ↗](https://www.youtube.com/watch?v=cJ0EOzey--o&t=848s)

### Pre-training and the incentive to sound confident

The first substantive audience question concerns training a classifier head alongside pre-training, a proposal Almeida approximately associates with Yoshua Bengio. He declines to address the specific architecture in the available time. His broader answer is that pre-training is not the central problem: compressing internet knowledge into a reusable core of intelligence is already a remarkable achievement.

The challenge, in his view, is how to elicit that intelligence. He compares preference-reward asymmetry to **mode dropping** in generative adversarial networks: an optimization process can favor a narrower set of outputs rather than preserving the full range of possibilities. In the language-model case, his emphasis is on the pressure toward confidence.

Visible uncertainty is easy for a reward model to recognize and penalize. If expressing doubt incurs a penalty, a model has an incentive to produce a confident answer instead. Almeida offers this as an explanation for how useful pretrained knowledge can be elicited badly; he does not provide a formal derivation of the GAN analogy or a complete account of hallucination.

[14:08](https://www.youtube.com/watch?v=cJ0EOzey--o&t=848s) [14:26](https://www.youtube.com/watch?v=cJ0EOzey--o&t=866s)

10 [15:38 ↗](https://www.youtube.com/watch?v=cJ0EOzey--o&t=938s)

### A third objective: calibrated decision-making

Asked whether TypeSafe’s approach is another form of RLVR, Almeida explicitly says it is not. To explain the distinction, he turns to Richard Sutton’s [The Bitter Lesson](https://www.cs.utexas.edu/~eunsol/courses/data/bitter_lesson.pdf). Almeida summarizes it as compute mattering more than algorithms, then challenges the extension of that view from games to reality. Sutton’s actual essay also covers speech recognition and computer vision; its thesis concerns general methods that scale with computation. Almeida [says](https://www.youtube.com/watch?v=cJ0EOzey--o&t=963s), “I actually think that the full stack is that data matters more than compute, and doing the right task matters way more than data.”

That priority places the optimization target before the machinery used to pursue it:

| Approach | Target in Almeida’s comparison |
| --- | --- |
| RLHF | Human preference |
| RLVR | Verifiable correctness |
| TypeSafe’s proposed approach | Calibrated decision-making |

Almeida describes RLVR in terms of “log error rates of pure correctness,” without defining a mathematical objective. His proposed third target is to make pretrained intelligence directly useful for decisions inside software. This distinguishes the intended behavior, but does not disclose how TypeSafe trains for it.

The final technical question asks whether rewards are injected throughout a process rather than delivered only at its end. Almeida does not confirm either reward arrangement. Instead, he says that changing the post-training objective changes even the shape of the API: RLHF, RLVR and TypeSafe’s approach would expose different interfaces.

Instruction following is his analogy for how such a change might unfold. A new way of eliciting model behavior can initially feel unfamiliar, then become obvious once people build around it. The proposed destination is an interface suited to dependable decisions within software. Its concrete shape remains undisclosed.

### Resources

#### From the talk

- [Aligning language models to follow instructions](https://openai.com/index/instruction-following/) Article [5:57](https://www.youtube.com/watch?v=cJ0EOzey--o&t=357s) 2022-01-27
	OpenAI's original explanation of InstructGPT's human-feedback training loop and its limitations.
- [Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155) Paper [1:04](https://www.youtube.com/watch?v=cJ0EOzey--o&t=64s)
	The InstructGPT research paper, coauthored by Diogo Almeida.
- [Introducing ChatGPT](https://openai.com/index/chatgpt/) Article [1:04](https://www.youtube.com/watch?v=cJ0EOzey--o&t=64s) 2022-11-30
	The 2022 launch account of ChatGPT's training methods and known limitations.
- [TypeSafe AI](https://typesafe.ai/) Article [12:52](https://www.youtube.com/watch?v=cJ0EOzey--o&t=772s)
	TypeSafe’s current company site; its Jev product launch came after the recording.
- [The Bitter Lesson](https://www.cs.utexas.edu/~eunsol/courses/data/bitter_lesson.pdf) Article [15:53](https://www.youtube.com/watch?v=cJ0EOzey--o&t=953s) 2019-03-13
	Sutton's essay on scalable search and learning, available as a university-hosted PDF.
- [OpenAI Charter](https://openai.com/charter/) Documentation [10:49](https://www.youtube.com/watch?v=cJ0EOzey--o&t=649s)
	OpenAI's mission and principles, including its definition of AGI in terms of autonomous economically valuable work.

#### Further reading

- [Measuring AI Ability to Complete Long Software Tasks](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/) Article 2025-03-19
	METR explains task-completion horizons, their historical growth and the limits of extrapolating them to real work.

#### Updates since the talk

- [Scaling Laws, Honestly](https://www.completeskeptic.com/p/scaling-laws-honestly) Article 2026-07-04
	Almeida's July 2026 explanation of his criticism of the original scaling-law training setup.
- [Introducing System One Models & Jev](https://typesafe.ai/blog/introducing-system-one-models-and-jev) Article 2026-09-15
	Almeida’s September 15, 2026 launch announcement, after the recorded talk. Performance comparisons are TypeSafe’s reported results.
- [Jev: state and typed questions](https://docs.typesafe.ai/introduction) Documentation
	Current Choice, Score and Noul API; later product context, separate from the talk’s undisclosed interface.

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=cJ0EOzey--o&t=0s) [upbeat music] Excellent. I will say that, um, I might speed run through this.

[0:17](https://www.youtube.com/watch?v=cJ0EOzey--o&t=17s) Feel free, if you disag-agree with something, to yell out. It's way more fun for me if things get interactive. Um, otherwise, I will go through this. Uh, first, can I have, like, a vague show of hands of who knows what RLHF is?

[0:32](https://www.youtube.com/watch?v=cJ0EOzey--o&t=32s) Oh, excellent. I might be able to skip through that part quickly and get into the interactive stuff. So my name's Diogo Almeida. I'm talking about what's next after RLHF.

[0:41](https://www.youtube.com/watch?v=cJ0EOzey--o&t=41s) More accurately, I think this should be called what's next after the ChatGPT era that I think we're all in, and my hint for you guys is it is not the Claude Code era.

[0:52](https://www.youtube.com/watch?v=cJ0EOzey--o&t=52s) I will justify this later on, but I actually believe them to be part of the same era. Why should you listen to me? I was co-author to what, what is basically OpenAI's greatest hits, at least published hits.

[1:04](https://www.youtube.com/watch?v=cJ0EOzey--o&t=64s) Co-author to GPT-4, ChatGPT, RLHF/InstructGPT. Um, the team I was part of basically invented post-training as a concept, so, um, very qualified on a lot of this stuff. But what makes me somewhat unique here is that I'm one of the few people at OpenAI who actually hates on ChatGPT. [audience laughing]

[1:26](https://www.youtube.com/watch?v=cJ0EOzey--o&t=86s) Uh, thank you. Uh, I don't hate ChatGPT as a product, to be clear. I think ChatGPT is a world-changing product that will probably stay with us for the rest of time unless something better comes up.

[1:36](https://www.youtube.com/watch?v=cJ0EOzey--o&t=96s) But I also acknowledge its limitations, and I, I think a lot of what's happened in the state of the field can be traced back to minor decisions we made in making the algorithms behind ChatGPT.

[1:49](https://www.youtube.com/watch?v=cJ0EOzey--o&t=109s) Um, I feel like the question that's relevant to everyone in AI right now is what's actually going on. Um, there's a lot of, like, differing opinions, and I think it's really useful to, like, map out the spectrum and figure out how can smart people have, like, such different opinions.

[2:06](https://www.youtube.com/watch?v=cJ0EOzey--o&t=126s) There's cult one, um, AI is not just going well, it's going insanely well. Every single benchmark, we surpass human level, and as far as we can measure, we are continuously surpassing human performance, uh, you know, like basically every new benchmark, and it's only getting faster and accelerating.

[2:25](https://www.youtube.com/watch?v=cJ0EOzey--o&t=145s) You have, uh, you know, every-- Can I see my mouse? Excellent. Basically, every, like, NLP benchmark is getting crushed, and not only that, allegedly the time that LLMs can operate autonomously is growing exponentially.

[2:39](https://www.youtube.com/watch?v=cJ0EOzey--o&t=159s) On the other hand, you have AI is not just going poorly, it's going like insanely poorly. AI is a bubble. It's basically generating no value. It's just circular financing deals, et cetera, et cetera.

[2:52](https://www.youtube.com/watch?v=cJ0EOzey--o&t=172s) And you know, if AI is so great, why is, why is everything just like a chat app right now or like a Claude Code thing? Um, and a, a lot of the people have actually kind of given up on what was the old guard's terminology of a transformative AI revolution.

[3:06](https://www.youtube.com/watch?v=cJ0EOzey--o&t=186s) People aren't really talking about that anymore. They're talking about it being like massively valuable, like B2B SaaS. So the only thing that everyone agrees on is, like, there's just these extreme points of view and like nothing in between, and everyone basically thinks AI is insane, but, like, for different reasons.

[3:22](https://www.youtube.com/watch?v=cJ0EOzey--o&t=202s) And what I would want to talk about is what is the sane view of AI? Let's take all the evidence of, like, cult one, it's going super well, take all the evidence of cult two, it's going super poorly.

[3:33](https://www.youtube.com/watch?v=cJ0EOzey--o&t=213s) Like, uh, you know, map them out and try to explain what, what, what explains that divide. Like, what is the simplest possible explanation of why some things are too good to be true and some things are not just bad, they are so bad that we would still employ human workers to do like, you know, like kind of

[3:50](https://www.youtube.com/watch?v=cJ0EOzey--o&t=230s) like dumb tasks? Um, no offense to any of them. A lot of these tasks on the right seem way, way, way easier than the stuff on the left. Like, how can we be solving like, you know, unsolved math problems, but still customer service requires like humans in the loop in order to actually like make decisions?

[4:08](https://www.youtube.com/watch?v=cJ0EOzey--o&t=248s) This I think is like kind of like a wild state of affairs, and in my opinion, anyone who works adjacent to AI should have an answer to this because this is like the evidence in the field right now.

[4:20](https://www.youtube.com/watch?v=cJ0EOzey--o&t=260s) Um, I would normally pause and ask people if they wanna like yell out their thoughts on this, but, uh, that-- I don't think we have time for that, and I've been told to not take Q&A until after.

[4:29](https://www.youtube.com/watch?v=cJ0EOzey--o&t=269s) Um, but I'll just give you my answer to this, which is, uh, in my opinion, the simplest explanation. All the stuff on the left is not just a task that happens to have a human in the loop.

[4:40](https://www.youtube.com/watch?v=cJ0EOzey--o&t=280s) In the left, the task, the goal of it is to please the human in the loop. These tasks are intrinsically human-in-the-loop tasks. The-- Like Claude Code's job is not to just make code work.

[4:51](https://www.youtube.com/watch?v=cJ0EOzey--o&t=291s) Um, the, the, the, the way it converses would be totally different. The goal is to please the human in it. And on the other side, all of these tasks that seem way more basic, the goal is to not have-- remove the human loop.

[5:03](https://www.youtube.com/watch?v=cJ0EOzey--o&t=303s) Ideally, it would be running in the background in a server that you never even look at, and ideally, it eventually becomes like legacy software that you don't really worry about.

[5:11](https://www.youtube.com/watch?v=cJ0EOzey--o&t=311s) So-- And this is the divide between assistance and automation.

[5:15](https://www.youtube.com/watch?v=cJ0EOzey--o&t=315s) Um, lesson one for my talk is that today's AI, everything inherited from RLHF, is incredible at the human-in-the-loop stuff, but not for automation tax-- tasks. This is a longer aside, but the lesson basically every business has learned is do not use AI for decisions with stakes to your business.

[5:36](https://www.youtube.com/watch?v=cJ0EOzey--o&t=336s) Um, a, a common pattern is make sure that all of the costs are to the user and not to your business. So, um, it's o-- totally okay to throw the user at infinite docs and customer service, but it is not okay to make it make expensive decisions.

[5:49](https://www.youtube.com/watch?v=cJ0EOzey--o&t=349s) Horrible pattern, but that is the state of AI right now. Uh, I can, I can blitz through the what is RLHF part 'cause you all seem to know what it, what it is.

[5:57](https://www.youtube.com/watch?v=cJ0EOzey--o&t=357s) Um, it's the algorithm behind not just ChatGPT, but basically every LLM today. As far as I can tell by usage, 100%, roughly, of LLMs are trained with RLHF. And we have this, uh, we as in we the OpenAI team, had this great blog post on how it worked.

[6:15](https://www.youtube.com/watch?v=cJ0EOzey--o&t=375s) Um, I will not get into that because you all know it, and this is super boring. Um, the summary of this is it is just collect human preferences, optimize for human preferences.

[6:25](https://www.youtube.com/watch?v=cJ0EOzey--o&t=385s) Um, and if you want to see, like, an annotated version of this, you can see which parts are collecting human preferences, which ones are optimizing for them. And this, I think, provides a really clear answer to everyone in the field asking, "Why do all LLMs require a human in the loop?"

[6:42](https://www.youtube.com/watch?v=cJ0EOzey--o&t=402s) The... And the simple answer is we literally put them in the loop. The goal of the loop is to optimize for human preference. It is not to run software autonomously.

[6:50](https://www.youtube.com/watch?v=cJ0EOzey--o&t=410s) It's kind of super obvious. Thank you, my man at the back. [laughs]

[6:56](https://www.youtube.com/watch?v=cJ0EOzey--o&t=416s) The, yeah. The I, I, I love that you're laughing at this. Um, and because of that, overpromising is a feature. This is by design. This is an old meta study, um, and the, the numbers probably have changed, but by construction, every RLHF model will always have a big difference between human preference and results even if the results

[7:19](https://www.youtube.com/watch?v=cJ0EOzey--o&t=439s) are good because the main objective you're optimizing for is for human preference. This is just, like, natural to how LLMs work. Um, I love this tweet of, um, uh, sending ChatGPT an audio file of fart sound effects and asking, like, "What ti- what do you think of the music I made?" [laughs]

[7:38](https://www.youtube.com/watch?v=cJ0EOzey--o&t=458s) "Here's a straight, honest reaction. It's a very eerie vibe atmosphere piece." Um, and this is just how RLHF works. If it doesn't know, it will err on the side of doing what it thinks is best for human preference, and this makes total sense if you're a user in the loop because, like, the end game for all, uh,

[7:56](https://www.youtube.com/watch?v=cJ0EOzey--o&t=476s) RLHF models is optimizing for engagement. But what you really want if you want automation is for it to just, like, not give a shit about, uh, the humans, um, and just do the task correctly in a calibrated way.

[8:10](https://www.youtube.com/watch?v=cJ0EOzey--o&t=490s) Um, lesson number two is that today's AI was designed for assistance through optimizing for human preference. This is like, it- it's, like, in the name. This is not, like, a controversial, uh, take.

[8:22](https://www.youtube.com/watch?v=cJ0EOzey--o&t=502s) And the consequences are maybe more controversial, but it's, like, very obvious if you think about what we really are optimizing for which is no matter how wrong the models are, they will look right because of the asymmetry within the reward model in RLHF.

[8:37](https://www.youtube.com/watch?v=cJ0EOzey--o&t=517s) Um, and this is where a lot of, like, the dilemma in the field stems from because people really want automation to happen.

[8:47](https://www.youtube.com/watch?v=cJ0EOzey--o&t=527s) Cool. So back to the original question. I'm over halfway done with the talk and I haven't even answered it. I was just talking about what's RLHF. But, um, this was a framing to talk about what RLHF is to talk about what's next.

[9:01](https://www.youtube.com/watch?v=cJ0EOzey--o&t=541s) And I would say the real question is what's next after AI's assistance era, which I think that we are, like, very firmly in right now. And back to the original clue of why it's not Claude Code, it's actually a super fun nuanced discussion, but it's not Claude Code because Claude Code is still part of that assistance era.

[9:18](https://www.youtube.com/watch?v=cJ0EOzey--o&t=558s) Claude Code is still RLHFed, and it'll, it would look very, very different if it was purely... This is a little advanced, but if it was purely RLVR'd it would look very, very different.

[9:27](https://www.youtube.com/watch?v=cJ0EOzey--o&t=567s) And this is why you get, like, this dilemma with models where sometimes it gets really good at agentic stuff, but it stops following what you actually want. This is, like, the trade-off in optimization space that keeps dancing, but both of these trade-offs in optimization space do not add to the automation component.

[9:43](https://www.youtube.com/watch?v=cJ0EOzey--o&t=583s) And, like, that leads to what I think the re- the logical answer of what's next after assistance is real automation. Um, to talk about, a little bit about automation, uh, and how that would work, I want to talk about software.

[9:57](https://www.youtube.com/watch?v=cJ0EOzey--o&t=597s) Um, maybe this is a little bit philosophical for you guys, but I think it's... When it clicks ho- and hopefully it clicks if I do a good job, it, it, it, I, uh, hopefully it'll be, like, really clear, which is I'm a lover of software.

[10:09](https://www.youtube.com/watch?v=cJ0EOzey--o&t=609s) I assume everyone here loves software. Software is, like, super valuable. See all the SaaS. And kind of like the craziest part of software, in my opinion, is that all of the SaaS basically has not changed since 2019.

[10:23](https://www.youtube.com/watch?v=cJ0EOzey--o&t=623s) Like, SaaS has not really changed in the LLM era except sometimes a chatbot is, like, latched on which is, like, kind of insane if you think about, like, the progress made in AI, but is actually very predictable when you think that AI is assistance native, right?

[10:39](https://www.youtube.com/watch?v=cJ0EOzey--o&t=639s) Like, AI is made for assistance. What can you do in SaaS? Just provide an assistant on the side. And this is not what early AI pioneers used to think would happen.

[10:49](https://www.youtube.com/watch?v=cJ0EOzey--o&t=649s) Like, when you see, like, the early wording in OpenAI's, uh, charter, it's about, like, doing, like, tons of work, not about, like, making profit or anything like that. And we used to think that software would get a lot smarter, not just cheaper to write, which is kind of the direction we're going down right now.

[11:06](https://www.youtube.com/watch?v=cJ0EOzey--o&t=666s) And I actually really like this phrasing from Garry Tan. Um, uh, I, I think he means this as a compliment to, uh, what's going on right now. We're entering the golden age of just-in-time software, but I actually think that this is like a, like a double-edged sword.

[11:21](https://www.youtube.com/watch?v=cJ0EOzey--o&t=681s) Like, I don't w- just want just-in-time software, which is cool. I u- I love Claude Code, to be clear, just like I love ChatGPT. I would keep using it.

[11:29](https://www.youtube.com/watch?v=cJ0EOzey--o&t=689s) But, like, what I want is smarter software. Why can't, like, B2B s... Like, why can't software just be more expressive? Like, why are the, like, the building blocks of software actually still the same?

[11:41](https://www.youtube.com/watch?v=cJ0EOzey--o&t=701s) And, um- Uh, uh, I think this is a question that the whole AI industry should ask itself, and basically every time you're thinking about we want to do automation, it is not about like, you know, an amalgamation of like automating a person's work.

[11:54](https://www.youtube.com/watch?v=cJ0EOzey--o&t=714s) It's about like, hey, there's this extremely rote work. It's so simple that we can like communicate to someone else that this thing should be done, and ideally like it, it's so basic that it could be done repeatedly for basically free.

[12:06](https://www.youtube.com/watch?v=cJ0EOzey--o&t=726s) Um, or it could be done by computers, and that's really not happening right now. What we're doing is we're just automating the writing of the software, but then it, its expressibility is the same, and that's, uh, that to me is like tragic in the state of the world.

[12:19](https://www.youtube.com/watch?v=cJ0EOzey--o&t=739s) Um, cool. Oh, lesson three. Um, this is, uh, something that I believe strongly in. I believe that the, like eventually the field will write the-- I wouldn't say RLHF is wrong, but it was like a weird detour and one that we didn't expect.

[12:38](https://www.youtube.com/watch?v=cJ0EOzey--o&t=758s) Uh, tomorrow's AI, I believe, will be for automation, and, uh, we will eventually have a world with smarter software. Like there will start to be actual work that is automated, which, uh, you know, right now it's a rounding error despite LLM's intelligence.

[12:52](https://www.youtube.com/watch?v=cJ0EOzey--o&t=772s) And, uh, that is what we are working on at TypeSafe. We are still kind of, um, stealthy. Like, uh, I'm willing to give these talks, but these are like some of the early ones.

[13:03](https://www.youtube.com/watch?v=cJ0EOzey--o&t=783s) Um, our core question is what if the AI stack was redesigned for reliability and automation? Like how would that all change? Um, what, what would you do? Uh, and actually there's a lot-- It's a, it's a very interesting fork in the road, uh, for what's go- you know, the, like from basically every LLM that's built today, and

[13:24](https://www.youtube.com/watch?v=cJ0EOzey--o&t=804s) I think it's one of the most satisfying things I've worked on, and I've worked on some pretty cool stuff. We are releasing soon, so, um, if you want to work with us or you want to like, uh, you know, be the first-- one of the first to build smart software, please sign up on either our mating-- mailing

[13:38](https://www.youtube.com/watch?v=cJ0EOzey--o&t=818s) list or careers page. And I am trying to start a Twitter, so follow me and I will post really spicy things. I actually will post something later today that I guarantee will be very spicy.

[13:48](https://www.youtube.com/watch?v=cJ0EOzey--o&t=828s) Uh, the hint is that the original scaling laws were incorrect.

[13:53](https://www.youtube.com/watch?v=cJ0EOzey--o&t=833s) Cool. Um, that, uh, that's it for my prepared stuff. I would love-- Do I have time for, for people yelling out questions? I would love questions, feedback, disagreements, strong stuff.

[14:04](https://www.youtube.com/watch?v=cJ0EOzey--o&t=844s) I can repeat the question. You don't have to worry about the, the mic. Hell yeah.

[14:08](https://www.youtube.com/watch?v=cJ0EOzey--o&t=848s) Uh, cool. The, uh, the question was roughly what if you trained like a classifier head with pre-training as well, uh, roughly, uh, like Yoshua Bengio is suggesting. Um, I will say that that's complicated, and I, I actually think I don't have the time to answer that particular question.

[14:26](https://www.youtube.com/watch?v=cJ0EOzey--o&t=866s) I will give like my simplified view on this, and it, it-- the answer is I actually don't think that pre-training is the problem. I think pre-training is, uh, fucking phenomenal.

[14:36](https://www.youtube.com/watch?v=cJ0EOzey--o&t=876s) Like the fact that we compressed the knowledge of the internet into like this core of intelligence that then can be utilized is incredible, and the pre-trained models are incredibly intelligent.

[14:47](https://www.youtube.com/watch?v=cJ0EOzey--o&t=887s) Uh, and I, I believe that the problem is like how we unearth it, and hallucination to me is intrinsic to, um, optimizing for human preference. Like there's an asymmetry in the reward model, kind of like GANs have.

[15:00](https://www.youtube.com/watch?v=cJ0EOzey--o&t=900s) Oh, I really should not get-- This is a very advanced topic, but there's an asymmetry in the reward model like what GANs have that allow for, um,

[15:09](https://www.youtube.com/watch?v=cJ0EOzey--o&t=909s) that encourage the models to drop modes and be confident because it's very easy to see when the model is not confident and to punish that from a reward model perspective.

[15:18](https://www.youtube.com/watch?v=cJ0EOzey--o&t=918s) It's very complicated, but, uh, I'm happy to chat afterwards if you wanna jam.

[15:22](https://www.youtube.com/watch?v=cJ0EOzey--o&t=922s) I didn't get it all, but [inaudible].

[15:26](https://www.youtube.com/watch?v=cJ0EOzey--o&t=926s) Cool. Oops. Um, uh, I have other slides from other talks as well that I could go into more about that.

[15:34](https://www.youtube.com/watch?v=cJ0EOzey--o&t=934s) I have a minute left. Hell yeah.

[15:36](https://www.youtube.com/watch?v=cJ0EOzey--o&t=936s) The third thing [inaudible].

[15:37](https://www.youtube.com/watch?v=cJ0EOzey--o&t=937s) Say it again.

[15:38](https://www.youtube.com/watch?v=cJ0EOzey--o&t=938s) I said the third thing. Are they just a new thing or still RLVR?

[15:43](https://www.youtube.com/watch?v=cJ0EOzey--o&t=943s) It is definitely not RLVR. So it is a new thing. Uh, every single optimization stack, I will actually go into an old presentation that I have because I think this is super important.

[15:53](https://www.youtube.com/watch?v=cJ0EOzey--o&t=953s) Um, in terms of like to me what the-- like Sutton's bitter lesson is that compute matters more than algorithms. This is true in games but not true in reality.

[16:03](https://www.youtube.com/watch?v=cJ0EOzey--o&t=963s) I actually think that the full stack is that data matters more than compute, and doing the right task matters way more than data. And basically every single branch of LLM post-training, if you want to call it, has its own North Star of what it's optimizing for.

[16:19](https://www.youtube.com/watch?v=cJ0EOzey--o&t=979s) So RLHF is optimizing for human preference. RLVR is optimizing for like log error rates of pure correctness. But we are doing a third thing that is optimized for calibrated decision-making and like basically mainlining the intelligence of pre-trained models into like being actually useful for software, which I think is like quite different.

[16:41](https://www.youtube.com/watch?v=cJ0EOzey--o&t=1001s) The, the reward is dispersed, not a final answer throughout the process?

[16:46](https://www.youtube.com/watch?v=cJ0EOzey--o&t=1006s) Uh, could you say that again?

[16:47](https://www.youtube.com/watch?v=cJ0EOzey--o&t=1007s) So the, the reward is sort of, um, injected throughout the whole process, not just at the end [inaudible]?

[16:53](https://www.youtube.com/watch?v=cJ0EOzey--o&t=1013s) Uh, they're asking if the, the reward is injected through the whole process. I will actually say that even the shape of the API is different because the shape of the API of RLHF is different from RLVR, which is different from what we are doing.

[17:05](https://www.youtube.com/watch?v=cJ0EOzey--o&t=1025s) So we are like thinking about it from scratch, just like no one thought about instruction following before we made instruction following happen. Um, usually when there's a big branch in new ways to post-train, like it, it just looks like totally alien, and then in hindsight becomes super obvious.

[17:22](https://www.youtube.com/watch?v=cJ0EOzey--o&t=1042s) Cool. I believe I'm over time 'cause this red thing is, is beeping, but please find me afterwards. I love questions. I love the interactivity. Um, and, uh, follow me on Twitter for spicy stuff.

[17:35](https://www.youtube.com/watch?v=cJ0EOzey--o&t=1055s) Heck yeah.

[17:36](https://www.youtube.com/watch?v=cJ0EOzey--o&t=1056s) But what's up with the fact [inaudible]?

[17:37](https://www.youtube.com/watch?v=cJ0EOzey--o&t=1057s) Oh, uh, oh, yeah, it's over here. Compute skeptic. Um-

[17:41](https://www.youtube.com/watch?v=cJ0EOzey--o&t=1061s) Okay.

[17:41](https://www.youtube.com/watch?v=cJ0EOzey--o&t=1061s) It's, it's on brand for me. Cool. Heck yeah. Thank you. [audience applauding] [upbeat music]
