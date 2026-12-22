---
title: "How Revolut Cut AI Coding Costs 90% With Self-Hosted Open Models - David Abitbol, Revolut"
description: Revolut 讓兩千名工程師預設使用自架 GLM：可預測的 token 花費、固定 GPU 上的延遲調校、圖片分流與沙箱控管
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/Ok6QdZHCcI8-revolut-cut-ai-coding-costs-90-self
published: 2026-10-29
tags:
  - coding-agent
  - llm-pricing
---

> [影片](https://www.youtube.com/watch?v=Ok6QdZHCcI8)，上架日以台灣時間計。場次：AI Engineer New York 2026（2026-10-12 至 2026-10-14）。AI Engineer 官方閱讀頁由 defuddle 轉存，Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-655a43f858f887d42e8c&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/Ok6QdZHCcI8/hqdefault.jpg)

## Slide chapters

9 slide and demo groups · Timestamps are approximate.

![Title slide reading 'Shipping like a startup, regulated like a bank' and 'Inside Revolut’s internal coding tools,' attributed to David Abitbol, Revolut, beside abstract blue and purple artwork.](https://assets.ai.engineer/sites/aiecode2025/sha256/afecd8ef486fe31c0f33cb811d188bc097892cad21b8ea1b550db02bdcb8638a.webp)

Shipping like a startup, regulated like a bank 0:17 David Abitbol introduces Revolut’s internal coding tools: startup-speed shipping under bank regulation. The technical focus is high-performance engineering and self-hosting open-source models on dedicated GPUs.

![Revolut overview slide with customer, market, valuation and revenue metrics arranged among promotional photographs and an app mockup; a presenter inset and conference branding surround the slide.](https://assets.ai.engineer/sites/aiecode2025/sha256/0727bd6930e301237157984df5b358841c7b1dd1068c631230cb4daaffd2ee29.webp)

Revolut: Results that speak for themselves 0:36 Revolut frames its engineering push against banking scale: 80M+ customers, 45+ live markets and $6BN+ in 2025 revenues, up 46% YoY. Abitbol connects that scale to an engineering culture focused on shipping products.

![Slide contrasting initial skepticism about frontier-model ROI with an open-source-first approach, predictable billing and selective frontier-model use. A dual-axis chart plots engineering lead time and coding time across 2025 and 2026.](https://assets.ai.engineer/sites/aiecode2025/sha256/7f2b9c8a79c89c74e4504d5f5436edc0dbc30a3affd372438ccd3c2b8379424b.webp)

AI adoption & impact 1:20 Revolut prioritized open-source models for predictable bills and kept GPT and Claude for tasks they do best. Both coding time and lead time trended down across 2025 and 2026. Revolut reports a 60% improvement in lead time.

![Slide prioritizing open-source models for predictable billing, with frontier models as exceptions. A chart shows declining engineering lead time and coding time; the slide claims 60% lead-time improvement.](https://assets.ai.engineer/sites/aiecode2025/sha256/e5d3360fe5ecbd0334811a71449e028efea357153bcf082114e72abe3d400629.webp)

AI adoption & impact 1:23 Revolut reports a 60% improvement in lead time, measured from when an engineer picks up a feature until it’s merged and ready to deploy. Lead time (green, days) and coding time (blue, hours) both fell after the April 2026 marker for self-hosted GLM.

![Metrics slide reporting 2,000 engineers served with GLM 5.3 on 56 B200 GPUs, a time-to-first-token target below three seconds, throughput above 200 tokens per second, and $0.30 per million input/output tokens with free caching.](https://assets.ai.engineer/sites/aiecode2025/sha256/eb0799f0fca2e8ad065cbe83c1f06a9aa40f64e948f7dd8cbc5364b069058b33.webp)

Metrics that matter for happy engineers 4:27 Revolut serves 2,000 engineers with GLM 5.3 on 56 B200s. It targets <3s to first token because complaints rise after 5s, with >200 TPS throughput and $0.30 per million input/output tokens—one-tenth its prior cost.

![Slide attributing most performance gains to tuning rather than more GPUs. It reports 76% higher requests per second and 88% lower time to first token on the same 56 B200 GPUs, alongside a load-versus-latency chart and a list of tuning techniques.](https://assets.ai.engineer/sites/aiecode2025/sha256/b97d3c5f0490a8fca58ac569906ed506f0d87ff454f5a92964ef633e5187e51c.webp)

Resist scaling, tune first 5:43 On the same 56 B200 GPUs, tuning from migration to stable TP8 raised requests per second 76% and cut time to first token 88%, from 14.26s to 1.68s. Lower load alone did not fix migration latency.

![Three columns contrast text descriptions producing code, visual mockups producing interfaces, and CLI versus app harnesses.](https://assets.ai.engineer/sites/aiecode2025/sha256/802d16ee1657d2d2b4c18454e5417a4117a54603cfb662fbb0a3a4724e8b45ec.webp)

Production Setup 8:23 Text models turn descriptions into code; vision models turn mockups into interfaces. Abitbol favors a smarter text model with separate image routing, then a CLI or app harness for the workflow.

![The speaker presents coding-agent compliance considerations: human-in-the-loop sandboxing, misuse and prompt-injection protections, data privacy, and analytics and logs for investigations and audits.](https://assets.ai.engineer/sites/aiecode2025/sha256/a1050d612245232dcdd529f5ebe123b51b853df48a456d7aa3573ac2e734e00d.webp)

For the CIO in the Room 9:20 Abitbol frames coding agents as human-supervised tools: sandbox approval rules constrain actions, data controls address retention and processing location, and logs support incident investigations and audits.

![Pale blue closing slide with Together AI branding at the upper left and large Thank you text at the lower left.](https://assets.ai.engineer/sites/aiecode2025/sha256/cb0f7479ff0a78a481c8b7abd189c1e19e0a2a708fde356d5e5d765b2fb920a3.webp)

Thank You 11:34 The talk ends with a brief thank-you and Together AI branding.

Read the talk

## How Revolut Cut Its AI Coding Invoice by 90% With Self-Hosted Open Models

![Slide listing 2,000 engineers, under three seconds to the first token, a target above 200 tokens per second and $0.30 per million tokens.](https://ai.engineer/api/talk-essay-media/a2be21fa4f24b37694ccc6c06f0c27c237f1e02c8d36e5835554fe9171f0e0ac)

Revolut’s operating targets and its reported token price. Abitbol describes the invoice as one-tenth of earlier spending.

David Abitbol explains how Revolut made self-hosted GLM the default for 2,000 engineers: predictable token spending, latency tuning on a fixed GPU fleet, separate routing for images, and sandbox controls for a regulated bank.

From a talk by [David Abitbol](https://ai.engineer/speakers/david)

At a glance

### Ideas worth remembering

- Coding time measures only part of the wait for a change to ship. Abitbol attributed some of the drop in lead time to AI handling work in the inbox, Jira and Confluence.
- Revolut’s self-hosting invoice was a tenth of its previous API bills. That compares invoices. Cost per task would also require matched workloads and the engineering cost of running the service.
- For Revolut’s interactive workload, time to first token mattered more than throughput beyond about 200 tokens per second. Revolut targets under three seconds to first token and reports cutting it to around 1.6 seconds on the same GPU fleet as demand increased.
- A model can fit on four GPUs and still leave too little memory for the key-value cache. At Revolut, serving concurrent coding requests made the extra cache space on eight GPUs worth testing.
- Self-hosting can preserve familiar coding harnesses while routing vision work separately. Production control also requires operation-level sandbox rules, deliberate data-location and retention choices, and logs useful for incident investigation.

01 [0:12 ↗](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=12s)

### Measure the feature’s journey, not just the coding

Revolut’s early coding-agent rollout had an awkward combination: some engineers were spending a thousand or even ten thousand a month, while the delivery gains were hard to justify. David Abitbol, who leads AI operations at the European digital bank, develops the alternative through an engineering-performance chart and the infrastructure needed to make AI use less constrained by individual budgets.

Abitbol describes a sample of roughly **2,000 engineers**. The chart’s date labels run from January 2025 through July 2026. The blue line measures coding time in hours on its own axis. The green line measures lead time in days, from picking up a feature until it is merged and ready to deploy. Coding can get faster while work elsewhere in the delivery process still takes days.

What changed when engineers first received AI access? The initial **Gemini** rollout in January 2025 let them use private company data with AI. Abitbol reports a 20% improvement in coding time and a 10% improvement in lead time, attributing the gains to less searching through Stack Overflow and documentation. The two chart lines make that distinction worth inspecting: the improvement in the coding portion was larger than the improvement across the feature’s full journey.

![Two lines show coding time in hours and feature lead time in days. The chart labels January 2025 through July 2026 and marks AI rollouts.](https://ai.engineer/api/talk-essay-media/7bd3255f89e8536906d539ae60cf2ae2af344b377586af5df4e72c76b8e5741a)

The chart uses separate axes for coding hours and lead-time days. The slide reports a 60% lead-time improvement, without specifying the comparison windows.

Experiments with Claude Code followed, then a wider rollout with strict budget limits. Its early impact was less convincing relative to the spending. That produced a concrete infrastructure question: could Revolut give engineers effectively unlimited tokens, so they could use AI “guilt-free,” at a fraction of the metered cost?

[0:12](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=12s) [0:31](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=31s)

02 [3:08 ↗](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=188s)

### Cheap tokens reach work outside the editor

Revolut began self-hosting open models around April and favored **GLM** for coding. Abitbol reports a 60% improvement in coding time and 70% in lead time. The slide labels lead time as a 60% improvement. It shows how both measures changed during the rollout, but gives too little detail about the comparison periods and aggregation to reconcile the two lead-time figures. The trends are observational. They do not isolate GLM’s effect from other changes at Revolut.

Abitbol connects the lead-time improvement to work outside the editor. Searching an inbox or working through Jira and Confluence takes time between picking up a feature and merging it. Engineers who save scarce tokens for coding still do that work by hand. With a larger allowance, they can use the same tools for both.

The resulting policy makes open models the priority and frontier models the exception. Revolut still uses Codex, Claude Code and Gemini; self-hosting does not require declaring those tools obsolete. The attraction is a flat infrastructure bill without monthly usage surprises, while retaining access to other models when their capabilities justify it.

[3:08](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=188s) [3:24](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=204s)

03 [4:25 ↗](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=265s)

### Keep the first token fast; do not chase throughput blindly

Serving those 2,000 engineers takes roughly **56 GPUs** in Abitbol’s account, hosting a GLM model he describes as having 800 billion parameters. That establishes the scale of the deployment, rather than a universal sizing rule: the rest of the talk shows how strongly the same fleet’s performance depends on workload and serving configuration.

The first service target is **time to first token**: how long a request waits before output begins. Revolut aims for less than three seconds. Beyond five seconds, [Abitbol says](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=284s), “my Slack inbox starts to blow up, and so we know that's the limit.”

Output speed after that first token matters less in the workflow he describes. Around 200 tokens per second is sufficient because engineers increasingly launch tasks in parallel and check back when they finish, rather than watching the stream of thinking tokens. Lower contention can still produce a spectacular number: after 5 p.m., he says, an engineer can see 800 tokens per second. But that off-peak experience is not the service target for a busy shared fleet.

The cost slide quotes **$0.30 per million tokens** for input and output, with cached tokens free. Abitbol says the invoice was one-tenth of what Revolut had spent with Anthropic and OpenAI. The 90% figure compares bills. The slide gives neither matched usage and billing periods nor the engineering cost of running the service.

04 [5:46 ↗](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=346s)

### The same fleet can behave like a different service

Abitbol warns that simply loading model weights onto GPUs can produce poor performance; serving settings need to match the workload. To show the difference, he introduces another chart: blue now means demand in requests per second, while red means time to first token. The question is whether the service can begin answering promptly as more requests arrive, without increasing the GPU count.

The serving chart follows the same **56 B200 GPUs** through the migration. Time to first token falls from **14.26 seconds** mid-migration to **1.68 seconds** once the service is stable. That is an 88% reduction in the wait before the first output appears, enough to bring it below the team’s three-second target.

![Serving chart for 56 B200 GPUs. Slide callouts report 76% higher request throughput and 88% lower time to first token.](https://ai.engineer/api/talk-essay-media/55c60eb70dc0497ab14698324e3be2a987f18a200905b1660c513a013bfe3ede)

On the same 56 B200 GPUs, Revolut reports 76% higher demand in requests per second from migration to stable operation. Time to first token fell from 14.26 seconds mid-migration to 1.68 seconds in stable operation.

On the same slide, Revolut reports **76% higher requests per second**. Abitbol describes the plotted demand as roughly three requests per second in April and more than seven in August. Those approximate readings do not establish the baseline for the slide’s 76% figure. The fleet served more requests while the wait for the first token fell.

[5:46](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=346s) [6:17](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=377s)

05 [7:14 ↗](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=434s)

### Tune context, precision and cache capacity together

Abitbol [opens his tuning list](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=434s) with a provocation. “First one, long context is a scam.” His advice is to test how much context the team actually needs. His slide contrasts **256k and 1M tokens**: longer context consumes more KV-cache capacity for little gain in this workload. That trade-off matters when the same GPUs must keep many engineers’ requests moving.

- **Quantization:** Abitbol favors `FP4` for the GPU generation he discusses and reports roughly 40% lower GPU footprint without a precision loss. However, the spoken comparison names a move from `FP4` to `FP8` while recommending `FP4`, leaving the direction inconsistent. Benchmark both formats on your workload before counting on a 40% saving.
- **Tensor parallelism:** Fitting the model is only the first capacity test. GLM can fit at `TP4`, yet leave insufficient room for the key-value cache used during inference. Abitbol suggests that `TP8` may work better, depending on workload size. The decision therefore includes space for serving active requests, not only space for model weights.
- **Cache hits:** For coding workloads, he sets a target above 90% cache hits. This makes cache reuse a first-class serving metric alongside request rate and latency, rather than an incidental optimization.

He also points to optimized speculative decoding and prefill-related optimizations, without developing their implementations. Those are further tuning directions, not individually measured explanations for the fleet-wide gain. The detailed example he does supply is the `TP4` versus `TP8` decision: a model that fits can still be configured poorly for the amount of work engineers ask it to handle.

06 [8:14 ↗](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=494s)

### Route images separately and keep the coding harness

The production discussion introduces a capability tradeoff. The GLM deployment described here is text-only. Abitbol would choose the stronger model for the main coding task and solve image recognition separately, rather than make vision support the deciding criterion for every request. A local router can send image-recognition work to a model such as Gemini while keeping GLM on the main task.

Which work goes to which model? The routing proposal below shows a branch by capability, not a sequence in which every request must pass through two models. The main task stays with GLM; image recognition takes the vision-capable route. Abitbol also reports that UI designers have made useful progress with a vision-capable model, although he gives no measured turnaround comparison for that work.

The agent harness is a separate choice from the model endpoint. Abitbol describes OpenAI-compatible endpoints with Responses API support, used through OpenCode, Claude Code and Codex, including the Codex app. In this setup, moving inference to self-hosted weights need not require abandoning the coding interface engineers already use.

### Route by capability rather than forcing one model to do everything

**Local router** Routes work according to the capability it needs.

**GLM** text — Handles the main task with the text-only coding model.

**Vision-capable model** vision — Handles image recognition; Gemini is one named option.

In Abitbol’s proposed local routing setup, the main coding task remains with GLM while image recognition goes to a vision-capable model. The branches show work assignment, not a mandatory two-model pipeline.

Read the diagram as text
- **Local router.** Routes work according to the capability it needs.
- **GLM.** text — Handles the main task with the text-only coding model.
- **Vision-capable model.** vision — Handles image recognition; Gemini is one named option.
- Local router → GLM: Main task.
- Local router → Vision-capable model: Image-recognition work.

[8:14](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=494s) [8:42](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=522s)

07 [9:24 ↗](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=564s)

### Make human oversight enforceable, then keep the logs

The closing infrastructure questions are for the CIO. Abitbol separates the origin of model weights from the destination of inference traffic: downloading a Chinese open model and running it on a US-based service does not require sending inference requests to a China-hosted endpoint. Hosting location is therefore a decision Revolut can make independently of where the model was developed.

For an EU-regulated bank, the next issue is what the coding agent can actually do. Abitbol describes Revolut’s coding tasks as human-in-the-loop work rather than autonomous agents. A sandbox makes that distinction operational by defining which operations may proceed and which are not allowed. His concrete example is allowing `grep` but not Gradle: the policy distinguishes individual tools instead of granting unrestricted execution and relying on a general promise of supervision.

The sandbox serves several purposes in parallel:

- **Human oversight:** Operation rules and approval features support the supervised workflow Abitbol wants regulators to see.
- **Internal misuse:** Restrictions also provide a shield against rogue use by people inside the company.
- **Prompt injection:** Abitbol remains concerned about injection, even while expressing confidence in more capable models. The need for restrictions does not disappear with that confidence.

Data location and retention are another pair of deployment requirements. Abitbol lists the US, EU, UK and Israel as locations acceptable under the data-equivalence arrangements he invokes, and says inference or GPU providers offer zero retention by default. These statements describe his compliance framing, not a blanket guarantee for every provider or regulated workload. The consequential deployment questions remain where inference data goes and what the selected service retains.

Finally, the service needs strong telemetry. If an incident occurs, the team must be able to go deep into the logs and reconstruct what happened; the same instrumentation also supports usage analytics. That is where the talk ends: inexpensive tokens still need controlled execution and an inspectable production system around them.

[9:24](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=564s) [9:51](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=591s)

### Resources

#### Related talks

- [GLM-5.2: Open Weights, Near-Frontier Intelligence — Zixuan Li, Z.ai](https://ai.engineer/talks/9JFGohx4E7U-glm-5-2-open-weights-near-frontier)
	Adds the model developer’s perspective on GLM, open-weight deployment, enterprise control and coding harnesses.
- [SWE-rebench: Lessons from Evaluating Coding Agents on Real Software Engineering Tasks — Ibragim Badertdinov, Nebius](https://ai.engineer/talks/wcUJWP6WpGM-swe-rebench-lessons-from-evaluating-coding-agents)
	Complements Revolut’s rollout metrics with task-level evaluation, including the effects of harness choice, caching, token costs and configuration drift.
- [Building Self-Learning Loops for Your Agent — Fuad Ali, Arize AI](https://ai.engineer/talks/fnuNVFgLjHA-building-self-learning-loops-your-agent-fuad)
	Develops the closing telemetry requirement into a concrete workflow for investigating failures with traces and code, proposing repairs, and comparing quality, latency and cost before release.

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=12s) My name is David. I lead AI operations at a company called Revolut. We have, uh, fifty minutes today together. We'll talk about high-performance engineering and self-hosting open source model on dedicated GPU. How does that sound?

[0:31](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=31s) Cool. So it's gonna be a technical one, so bear with me. Um, so maybe to start off, because I know this is the US and you may not know Revolut, uh, quick words about our company. We're a digital bank in Europe. We have eighty million customers. We're live in forty-five markets. We're the most downloaded financial app, uh, in Europe for the last year. And as of July, we're, uh, Europe's largest private company. Um,

[1:02](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=62s) so we're doing okay.

[1:07](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=67s) The, the emphasis of Revolut is, you know, shipping a lot of product, and so there's a high focus on engineering culture and, uh, excellence on that demand. And so we'll talk about that. So let's talk about some AI.

[1:22](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=82s) We have a chart here. Uh, you're gonna see two lines. This is a sample of two thousand engineers' performance over the last year. So the green line is gonna be lead time, so it's gonna be when an engineer picks up a feature until a feature is merged and ready to be deployed. The blue line is gonna be coding time. So the green line is in days, the blue line is in hours.

[1:48](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=108s) Just to reset the timeline in case people forget because AI moves really fast. Claude Code came out around February 2025, right? And that's the Claude Code Sonnet 3.7, the one that would delete your product database, right? Not the safe Claude and Codex that we have today. So bear in mind when we talk about adoption.

[2:09](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=129s) So what you see on this chart is, um, January '25, first introduced AI in the company, right? Um, Gemini. First time people were able to use private data within AI. Around February, we started playing around with Claude Code, and then January is when we first launched Claude Code at scale. What you see is, um, Gemini had ten percent improvements in lead time, twenty percent improvement in coding time, so that people no longer needed to look to Stack Overflow and, uh, reading

[2:38](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=158s) documentation. But then Claude Code, not so much impact at the time. So when we launched it, we were highly skeptical about the cost of AI. We were seeing engineers spend a thousand a month, ten thousand a month with not so much ROI. And so when we launched it, we launched it with, um, strict budget limits. And so we're looking at the next thing, right? So how can we provide unlimited tokens to our engineers so they can use AI guilt-free for a fraction of the cost? And so we

[3:08](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=188s) looked into open source. So around April 26 is when we started self-hosting open source model. We're a big fan of GLM for coding. So around that time, what you see, uh, April 26, GLM-5.1,

[3:24](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=204s) we see sixty percent improvement in, uh, coding time, seventy percent improvement in lead time. So dramatic impact. What do we learn from this? Well, there's more impact on the lead time than on the coding time. So what we find is the bottleneck for engineering is not necessarily coding. You can save a lot of time not having to dig through your inbox or messing with Jira and Confluence. And so when you have unlimited token, you're free to do that. You no longer have to save your tokens for

[3:54](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=234s) the end of the quarter or, uh, the most difficult task.

[3:59](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=239s) So where do we stand? Well, open source is now a priority at Revolut, and yet economics are favorable. The billing is flat. We don't have any bill shock any of the month. And the frontier is the exception. So obviously, we keep using Codex, Claude Code. The latest model are fantastic. Uh, Gemini are going very well as-- very good as well. But, um, we keep them as exception.

[4:25](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=265s) So how do we get there?

[4:28](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=268s) Some metrics that matter when you're self-hosting model. So to serve two thousand engineers, we roughly need fifty-six V200, and that's to, uh, host GLM-5.3. GLM is a, a big model, right? Eight hundred billion parameters.

[4:44](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=284s) What you want to aim for is sub three-second time to first token. This is empirical evidence. As soon as you exceed five second, my Slack inbox starts to blow up, and so we know that's the limit.

[4:59](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=299s) In terms of throughput, doesn't really matter as much, right? So we serve in terms of interactivity, two hundred token per second. People are fine. You don't need to go higher. Um, the way people work has changed. We no longer look at the stream of thinking tokens. People run task in parallel and check in when the task is done. But if you wanna have high throughputs and you're an engineer at Revolut, you just connect after five PM when no one is on GPU, and you can get eight hundred TPS, and then, you know, it's a dream.

[5:28](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=328s) In terms of cost, in terms of impact, uh, self-hosting GLM, our blended cost of token is thirty cents per million. And so our invoice is one-tenth of what we were spending on Anthropic and, um, OpenAI.

[5:46](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=346s) So there's a lot of tuning that goes into running open source models. If you just get GPUs and upload weights on a GPU and you start doing some inference, you're gonna get terrible performance. It's because your workload is gonna be very dependent Um, on the parameters that you set. So if you look all the way to the left of that chart, the blue line is gonna be demand, so that's requests per second. That's gonna be what's gonna be the bottleneck for your latency for your GPUs.

[6:17](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=377s) And the red line is what we're optimizing for. That's the time to first token. So when we started back in April, you could see requests per second around three, which is high but not so high, and time to first token over ten seconds, which is very slow. But the data that you see is the same number of GPU. We didn't increase GPU count with L56. And by the end, you see in August, requests per second were about over seven and time to first token

[6:47](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=407s) were around one point six. So we've had eighty-eight percent improvement in performance for seventy-six percent increased demand. So the learning from this is there's a lot of parameters that you can improve on, and you really need to resist scaling if you're looking to self-host a model. So let's talk parameters. There's no secret recipe, but the things you could consider are the following.

[7:14](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=434s) First one, long context is a scam. You really need to be mindful that even though you can serve one million token, two fifty-six, two fifty-six is really what you need.

[7:26](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=446s) Quantization, if you're running Blackwall generation GPU, you don't want to run anything higher than FP4. And the FP4 is best. Roughly going from FP4 to FP8 is a forty percent saving in GPU footprint for zero loss in, uh, precision.

[7:45](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=465s) Other parameters to consider, tensor parallelism. Even though GLM fits on, uh, TP4, you don't have enough key-value cache  and so maybe a TP8 works better depending on how large your workload is. And then on the more esoteric, um, check your cache hit. Coding task needs to be above ninety percent, uh, cache hit. And you can look into optimized spec decoding, uh, sequential prefill, PDD zag, all of these.

[8:14](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=494s) Cool. So now let's talk about, um, production setup. GLM obviously is a text-only model, which is a limitation for some people. The trade-off, I would say, uh, we would make every time is get the smarter model and figure out how to do image recognition another way. You can easily have a local router. OpenCodex is one where you would route any image recognition to Gemini or, uh, Luna and keep GLM for the main task.

[8:42](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=522s) If you really need some, uh, vision model, GLM5G Flash, uh, works really well. We have, uh, our UI designer, uh, making great use of it. Um, turnaround for, uh, UI product has gone a really, really long way.

[9:00](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=540s) And then the last one is gonna be about, uh, the harness. So all of these endpoints are gonna be OpenAI-compatible API with Responses API, and so you can use them inside OpenCode, uh, Claude, Codex. Codex app as well works really well. And so that's what we, uh, we recommend.

[9:24](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=564s) And then, um, last message, and this one is for the CIO in the room. There's been a lot of stigma in using Chinese, uh, open source model. So the thing to consider is you're not using the inference dedicated endpoint that goes to China. You're just getting the weights and putting them on a US-based service. So for data sharing side, uh, this is totally fine.

[9:51](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=591s) Revolut in particular, because we're a EU-regulated bank, we fall under the most, uh, strict regime in terms of compliance. And so what we find that works is all of these coding tasks are not considered autonomous agent. They're always with a human in the loop. And so how do you give, uh, reassurance that you have a human in the loop? You start by creating a sandbox that guarantees that. And the sandbox means now if you've used Codex Claude Code, it has a lot of

[10:21](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=621s) these features of approve for me. You just have to set the rules for the operations that you don't want to allow. So you can allow grep but not Gradle, for instance. And that's gonna give confidence, uh, to your regulator that it's not an autonomous agent that needs different, uh, supervision.

[10:39](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=639s) The sandbox also protects you from, uh, rogue use, right? You may have bad actor inside your company, and you want a shield, uh, for that. You'd be surprised what you find in, in a large company. And then the last one is prompt injection. Not, not so much a thing, um, now given how smart models are, but always a thing. In terms of data privacy, we spoke about it. So as long as the data sits in one of the countries that are in the Data Equivalence Framework, so US, EU, UK, Israel, you're

[11:09](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=669s) fine. You can get your GPUs there. All of your inference provider or GPU provider are gonna have zero data retention by default.

[11:19](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=679s) And then the last thing you need is a very strong, uh, open telemetry so that if you ever have an incident, um, you need to be able to go deep, uh, and look at the logs. Also gives you some, uh, yeah, analytics.

[11:37](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=697s) All right. Thanks, everyone. That was all for my talk.
