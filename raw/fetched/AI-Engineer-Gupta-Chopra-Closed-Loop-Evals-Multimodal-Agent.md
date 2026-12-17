---
title: Building Closed-Loop Evals for a Multimodal Agent at Scale — Soumya Gupta & Jai Chopra
description: AI Engineer 官方閱讀版，Uber 兩位講者分享大規模多模態 agent 閉環 evals 建置實戰，附逐字稿
created: 2026-12-17
updated: 2026-12-17
source: https://ai.engineer/talks/31GUkCBD-Uc-building-closed-loop-evals-multimodal-agent
published: 2026-07-24
tags:
  - ai-agent
  - evaluation
  - testing
---

> 本檔以 defuddle 取自 AI Engineer 官方閱讀頁，正文後附官方機器逐字稿（閱讀頁上的逐字稿為動態載入，故改由閱讀頁提供的 Transcript API `https://ai.engineer/api/data/transcript?slug=building-closed-loop-evals-for-a-multimodal-agent-at-uber-scale&format=json` 取得 JSON，按約 22 秒或每 12 段合併成段落並加上 YouTube 時間連結，文字未改寫；機器逐字稿可能含專有名詞辨識誤差）。對應 YouTube 影片 ID `31GUkCBD-Uc`（`https://www.youtube.com/watch?v=31GUkCBD-Uc`，長約 21:38，2026-07-24 上傳）。`published` 取該影片在 YouTube 的上架日（美西時間）。閱讀頁為主辦方改寫版，細節以逐字稿原文與一手回查為準。

![](https://i.ytimg.com/vi/31GUkCBD-Uc/hqdefault.jpg)

## Slide chapters

35 slide and demo groups · Timestamps are approximate.

![Title slide naming presenters Soumya Gupta and Jai Chopra.](https://assets.ai.engineer/sites/aiecode2025/sha256/12337300a58126d6573d4b73a31d2f96e7975c36c704d7204a85c0f7f5fd4304.webp)

Building Closed-Loop Evals for a Multimodal Agent at Uber Scale 0:24 Soumya Gupta and Jai Chopra introduce a production use case and discuss how they design its evaluations and evaluation loops.

![Four metrics show approximately $90 billion annualized run rate, millions of new items per month, 20% year-over-year growth, and over 10,000 cities.](https://assets.ai.engineer/sites/aiecode2025/sha256/90f7ca10b2de29bf0285586afc2af6bc28dd79d8719f286f93b480143cbedfa5.webp)

Scale of Uber Eats today 0:53 Uber Eats reports an annualized run rate of about $90 billion and roughly 20% year-over-year growth. Across more than 10,000 cities, the marketplace adds millions of new items every month.

![Two Uber Eats phone screens illustrate visual content in restaurant and food discovery feeds.](https://assets.ai.engineer/sites/aiecode2025/sha256/c299357ec0707e42292f731e634db674221a4bbb1ae67e316a90f20afb04c61b.webp)

Visual content and the user experience 1:28 Food photos dominate the restaurant listings, while a separate carousel lets customers discover individual dishes through video. The speaker says a photo often gives customers their first impression of a merchant and can prompt them to add an item to their cart.

![A food discovery feed appears beside an opened short video showing a drink.](https://assets.ai.engineer/sites/aiecode2025/sha256/de146db7ff2529c1425eeb26dc098ed1c818258e9ad8dfade14872473d2b91a3.webp)

Uber Eats video detail 1:34 The demo opens a short video of a taro drink alongside the restaurant photo feed. The video shows the drink with the merchant’s name, the USD 7.95 price and a 15-minute estimate overlaid near the bottom.

![Three cards identify lack of time, lack of know-how, and cost as barriers to quality food photography.](https://assets.ai.engineer/sites/aiecode2025/sha256/c03ddfe3a160f3c679a4ffdd8bc1bf5b4204e10e56b8a2d544869144ae6c62c8.webp)

Photography challenges for independent merchants 1:58 Independent merchants struggle to keep food photos current: busy service leaves little time, photography tools and expertise are hard to access, and professional shoots are costly as menus change.

![Authentic food images should remain faithful, preserve merchant brands, and avoid a uniform look.](https://assets.ai.engineer/sites/aiecode2025/sha256/57f9b60d85f18f76a265897f912df72a6736b2f3fd0d17127a395bad89422503.webp)

Challenges at Scale 2:30 Eaters prefer authentic, real-looking photos; a meaningful fraction distrust images that look AI-generated. Enhancements must preserve ingredients, portions and merchant identity while avoiding a uniform look.

![Food photos illustrate sharpness, composition, centering, background, color, and user-generated content issues.](https://assets.ai.engineer/sites/aiecode2025/sha256/b488146cbda4415406e0e798004fbc6ea8af98ab8b7577c8663f892f7053c97f.webp)

Food Photo Quality Challenges 3:14 Food photos across the global marketplace vary widely in quality, from blurry or poorly composed shots to dark images and user-generated content.

![Six goals cover authenticity, selective quality improvement, marketplace optimization, safety, continuous learning, and scale.](https://assets.ai.engineer/sites/aiecode2025/sha256/f5626eb8b0c7f19751c11006aef42e955a694f10c7981bfecca32b3fa8ec6857.webp)

Our Goals 3:41 The agent should edit selectively while preserving authenticity, improve coherence within merchants without collapsing diversity across them, and learn from feedback while operating safely and cost-efficiently.

![A spectrum runs from greater control and brittleness to greater agency and creativity, with a safe, high-agency position marked near the middle.](https://assets.ai.engineer/sites/aiecode2025/sha256/b66477157bcfd92a9e6d252580ff94ee2edf324c3779aebd7c6f4948ca25ee92.webp)

Balancing Control and Agency 4:16 The team seeks high agency to generalize across the Marketplace, while applying safety guardrails. Rules offer more control but can make the system brittle; greater agency brings more creativity.

![Part 1 section divider: Agent Design & Evals.](https://assets.ai.engineer/sites/aiecode2025/sha256/b2a5c75aa3c0843d4ec83f5ef0bff259317951d66e3d568e28b44f5fb3dcb75d.webp)

Agent Design & Evals 5:03 Part 1 introduces a simplified, representative production example, its evaluation stages, and continuous learning loops.

![Workflow routes images to enhancement or the original, with generation, QA, publication decisions and logging.](https://assets.ai.engineer/sites/aiecode2025/sha256/467d3f87707f14f6e5b15ef3624248c7f0cb854c2a86487fa8cd126a9294db70.webp)

Agent Orchestration 6:16 In this simplified workflow, a router keeps the original or sends an image through generation and QA. Failed edits can retry or remain unpublished; passing edits proceed to post-processing, final QA and menu output. Traces are logged.

![The orchestration workflow highlights image quality understanding and the routing decision in green.](https://assets.ai.engineer/sites/aiecode2025/sha256/8a6b3d9910b154898a362233ee2b704ba329fc10a5ae5f5db61681765fcd532e.webp)

Image understanding and routing 7:09 Image quality understanding feeds a router that sends images for enhancement or keeps the original. The router grades structured descriptions against a rubric to make that decision.

![Three steps use an image and description, grade them against a rubric, and decide whether to enhance or skip.](https://assets.ai.engineer/sites/aiecode2025/sha256/35b411ac081f44d3cb25d4cc6c0dfe4de10a8715a436387c832ec4becb67be4e.webp)

Routing 7:14 The router turns the image and description into structured output, grades it against a rubric, and decides whether to enhance or skip. In the example, technical and dish match fall below the bar.

![Confusion matrix showing correct and false enhance and skip decisions, measured with precision and recall against human labels.](https://assets.ai.engineer/sites/aiecode2025/sha256/12eabec523af5c97824eb04e90b9f4fffd0091045673e14a9129455ba9edf29f.webp)

Routing Evals 7:42 The router is evaluated as a classifier against human labels. A false enhance wastes spend on an OK photo; a false skip is a silent regression. Precision and recall measure the decisions.

![Human labelers create a ground-truth dataset; routing is evaluated, tuned and shipped, with resampling of unseen images.](https://assets.ai.engineer/sites/aiecode2025/sha256/8b3cba4ee26e29c68aa543817c683ab788ab173a45e171a35c9e7993dac630cc.webp)

Routing: Offline Human Alignment 8:49 Human labelers create ground truth from representative images. The team compares routing decisions against it, then tunes and retests the model until it meets guardrail metrics, prioritizing recall to catch bad photos.

![A cheeseburger and fries image is marked below the technical bar, illustrating over-processing of a high-quality input.](https://assets.ai.engineer/sites/aiecode2025/sha256/eba6fb12234f77017ce752b7fca1dfc34f6a7c45ce975d0d68e7073599683616.webp)

Routing Failures: Precision Miss 9:42 The routing agent flags a high-quality cheeseburger photo for enhancement, incurring compute cost with no quality lift and risking degradation.

![A chicken-wing image passes dish match despite a stated mismatch between six pictured pieces and an eight-piece dish description.](https://assets.ai.engineer/sites/aiecode2025/sha256/c8413456aead6837bbe678438e9d64f0ad755dc4d2526a2d42c92380265a6177.webp)

Routing Failures: Recall Miss 10:11 The router passes a six-wing photo against an eight-piece dish name. Enhancement could hallucinate the missing two wings to match the description.

![Production traffic feeds routing, human verification, diagnosis and tuning, benchmarking, and shipping, with a loop over fresh traffic.](https://assets.ai.engineer/sites/aiecode2025/sha256/c4dc0ef604d893720ea00e57140be8c8c61ca7da46e3d7f06283dcf77df08d7b.webp)

Routing: Online Tuning Focused on Drift 10:57 Production samples are human-verified to find routing mismatches. A diagnoser triggers tuning, then the updated agent is benchmarked before config changes ship; the loop repeats on fresh traffic.

![A target agent is evaluated on unseen samples; a prompt optimizer reflects and synthesizes updates that are benchmarked and stored in a feedback loop.](https://assets.ai.engineer/sites/aiecode2025/sha256/93a432fbdf5e006afd43a8480865a9a3fa04e8d6b95a84df553d524fad7c8199.webp)

How Do We Tune Our Agent? 12:14 The eval engine compares target-agent predictions with unseen samples. A prompt optimizer diagnoses mismatches and rewrites the prompt; updates that pass benchmarking are registered for the next run.

![Flowchart showing image quality assessment, routing, generation, QA, publishing and logging.](https://assets.ai.engineer/sites/aiecode2025/sha256/08fb01e10dbf62295e438bbba9639f76ae99c544a0943c549f962ae98019ef33.webp)

Image Enhancement Orchestration 13:18 Routing either keeps the original image or sends it through prompting, generation and QA. The diagram shows a retry loop, a do-not-publish path and a path through post-processing to menu output.

![Three stages show prompt generation, food image enhancement and a QA gate with a retry loop.](https://assets.ai.engineer/sites/aiecode2025/sha256/a29df01f2b8ae0d8db9b6b95fa14859f22f76e39b7e1cd5c0d753cd89cd9e5d6.webp)

Generation 13:26 The agent turns a dark taco photo and enhancement instructions into a prompt, then checks the edited photo against the original. If QA rejects it, the agent revises the prompt using the feedback and original inputs. Only images that pass within k attempts get published.

![Sweet potato fries shown as an original, a failed first generation and a passing second generation after QA feedback.](https://assets.ai.engineer/sites/aiecode2025/sha256/0c1032e5afa979945286032afa815cad7aa58961a520e0418fc950488ff8b879.webp)

Generation Evals 14:09 The first edit shrinks the serving of sweet potato fries and leaves the paper liner draped over the bowl. QA flags both issues. The team updates the prompt, and the second edit passes. They track pass@k, the pass rate at iteration k.

![Pairwise comparison asks whether an edited image is better, faithful, complete and natural, and whether anything regressed.](https://assets.ai.engineer/sites/aiecode2025/sha256/b1a80372edb33e2a76a021c6aa3f0cff27d22d3a641e86c3f2dfb2cea38b4c13.webp)

Generation Evals: Pairwise Comparison 14:49 Pairwise comparison judges whether the output improves on the input, checking faithfulness, completeness, realism and regressions. It returns yes, no or unsure.

![A crab dish before and after enhancement; the output adds shrimp, failing faithfulness.](https://assets.ai.engineer/sites/aiecode2025/sha256/6aba389ea3c1e3812fa6347b1e45d4bd2b2faf2b211ea8af0552efa378bad7de.webp)

Generation Evals: Faithfulness Failure 15:44 The edit moves crab legs from a takeout tray to a white plate and adds shrimp around the edges. The shrimp weren’t in the original dish, so the image fails the faithfulness check.

![A sushi dish before and after enhancement; the output removes sauce, failing completeness.](https://assets.ai.engineer/sites/aiecode2025/sha256/e935afee22293a1d1a1877f9a2d6fb43015628fa9840abf04f6d83c9a9d861da.webp)

Generation Evals: Completeness Failure 16:02 The output removes sauce from beneath the sushi, losing a detail present in the input and failing completeness.

![Ice cream images illustrate a change described as providing no meaningful benefit.](https://assets.ai.engineer/sites/aiecode2025/sha256/307b009bb095b4e64f58113ee3d3e8313733769ef0e391577b14370a38f8b696.webp)

Generation Evals: Reward Hacking 16:13 After QA rejected a more creative edit, the agent settled for moving the ice cream from a paper cup to a generic ceramic bowl. The speaker calls this reward hacking because the pixels changed substantially without meaningfully improving the photo.

![Food images show a plate obscuring a ketchup cup in the generated output.](https://assets.ai.engineer/sites/aiecode2025/sha256/6b847a53986e0195bfd48556c0a13f1dfd5a53ebc1c45c9aa55d7f9ac1c9cfa0.webp)

Generation Evals: Hidden Ketchup Cup 16:49 In the original photo, a ketchup cup sits beside the takeout container. The edit replaces the container with a white plate but leaves part of the cup sticking out underneath it. That impossible placement fails the object coherence and physics checks.

![Two wonton soup images appear above a dish description specifying eight pieces.](https://assets.ai.engineer/sites/aiecode2025/sha256/3c42aae51268bb7cd547be0ef3d377bc07f7191a08d7aef9a1ee9897748f024d.webp)

Generation Evals: Wonton Soup 17:16 The menu promises eight wontons, but neither the original photo nor the generated image lets the team verify that count. That uncertainty alone would be enough to reject the image in production.

![Workflow from image quality assessment through generation and QA, with post-processing and publish-ready QA highlighted.](https://assets.ai.engineer/sites/aiecode2025/sha256/1d6d6d158225703ead95c6373f7043756128a41f567f9aeb0b0d0c4f2a9b3e3b.webp)

Image Generation Workflow 17:37 Even after an image passes LLM QA, it goes through post-processing and a final publish-ready check before reaching the menu. The extra review gives the team another chance to catch failures that slipped through earlier checks.

![A food image passes policy and quality checks before publication, with recalibration on drift.](https://assets.ai.engineer/sites/aiecode2025/sha256/64d936a5213fc73617d13361bc514c9e6d942de2eebaa30ade49254f44ef5596.webp)

Publish Ready QA 17:52 The final review checks for personal information and restricted items, then checks whether the enhanced photo preserves the dish’s appearance and stays sharp. High agreement allows automatic publication. Drift triggers recalibration.

![Part 2 section divider titled Closed Feedback Loops.](https://assets.ai.engineer/sites/aiecode2025/sha256/8d7987003ee3a3d64071fde9f86d9a2d98430af9fddd0c5e99d542b6872fc46c.webp)

Closed Feedback Loops 18:31 Part 2 moves from tracking model drift to how Uber uses feedback from internal testing and live production to improve the agent.

![Three cards describe the model, dogfooding, and marketplace feedback loops.](https://assets.ai.engineer/sites/aiecode2025/sha256/27cdc02f34edb17e84e389db49d5451afb235d4ed73b77d373c5d3cdff916544.webp)

3 Feedback Loops 18:37 Uber samples production data to catch model drift and regressions. Merchants and internal teams flag problems directly, while marketplace A/B tests measure how image enhancements change the ordering funnel.

![Production data, merchant feedback, and marketplace experiments feed a diagnoser that routes configuration changes to selected agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/8c475ced6869304352d0fcca13b7928f2a47de9dabfe873288ec567bfd11819b.webp)

Closed Loop Feedback 19:09 Human-labeled production samples, merchant ratings and marketplace A/B tests all feed one diagnoser. It identifies which agents are failing and routes configuration changes to one or more of them for automatic tuning.

![An original and generated food image receive feedback, which is used to bucket failures, tune agents, validate examples, and update production configuration.](https://assets.ai.engineer/sites/aiecode2025/sha256/079779d8e07173d30a422a1fcbe076de1616d58c29699e1f3d27b0efcdde61fc.webp)

Dogfooding/Internal Loop 19:44 Merchants and Uber teams can compare the original green curry photo with the generated version and leave a rating or comment. The team groups failures, tunes the agents and replays flagged examples offline to check metrics before deployment.

![Production conversion is measured, analyzed by dimension, and used to tune and deploy a winning configuration.](https://assets.ai.engineer/sites/aiecode2025/sha256/dc8709afec1444a4c2156d0dcc622c85722b6103babb14024ebe2c4205122083.webp)

Marketplace Loop 20:25 Uber checks conversion across production, then breaks it down by geography, device and dish type to see where results improve. The team can tune the configuration for individual segments before deploying the winner.

Read the talk

## Building Closed-Loop Evals for a Multimodal Agent at Uber Scale

Improving food photos requires more than attractive edits: Uber’s agent system evaluates routing, preserves dish identity, and turns production feedback into benchmarked configuration updates.

From a talk by [Soumya Gupta](https://ai.engineer/speakers/soumya-gupta) and [Jai Chopra](https://ai.engineer/speakers/jai-chopra)

Before you start: Familiarity with LLM agents, structured JSON output, and classification precision and recall will help you follow the evaluation design.

At a glance

### Ideas worth remembering

- When a menu description conflicts with a photo, an image enhancement model may invent food to match the text. If the menu promises eight wings and the photo shows six, the model could add two.
- Uber uses disagreements with human labels on fresh production samples to trigger automatic tuning. A new configuration reaches production only after passing the original benchmark.
- Uber sends failed edits back with both the original inputs and the QA feedback. A sweet potato fries edit passed on the second attempt after QA flagged the portion size and unrealistic plating.

01 [0:52 ↗](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=52s)

### How do you improve a food photo without changing the food?

How can a delivery marketplace improve millions of food photos while keeping them representative of what customers will receive? The scale makes this an engineering problem as well as a photography problem. Jai Chopra reports an approximately $90 billion annual marketplace run rate, 20% year-on-year growth, operations in 10,000 cities, and millions of items added each month. These are the talk’s contextual figures, with no reference period specified; the marketplace run rate should not be read as Uber revenue. Chopra describes the delivery marketplace as comparable in size to Uber’s mobility business.

A photo is often a customer’s first impression of a merchant. It can determine whether someone keeps scrolling, opens an item, or adds it to the cart. Video is becoming more prominent too, expanding the visual content the marketplace must handle. But independent merchants often have photos that do not reflect the quality of their food. Their constraints are practical: **time**, **photography know-how**, and **cost**. Professional shoots are expensive, particularly when changing menus require another round of photography.

![Slide with three cards labeled Lack of Time, Lack of Know-How, and Costs ($), beneath a heading about independent merchants’ food photos.](https://ai.engineer/api/talk-essay-media/b44783a00572cf79ebf24c16e2ec6a4cf1e22e7187b1a3947546a6255e698c36)

Independent merchants face three photo-quality barriers: time, know-how, and cost.

[0:52](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=52s) [1:08](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=68s)

02 [2:32 ↗](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=152s)

### Preserve authenticity and marketplace diversity

Better-looking images are useful only if customers trust them. Chopra describes consumer distrust of AI-generated imagery as a constraint on the product: an edit must remain faithful to the original food, preserve the merchant’s brand, and avoid making every restaurant look alike. **A single editing prompt can collapse marketplace diversity**, even if its individual outputs look polished.

The inputs also resist a uniform treatment. Across a global marketplace, photographs have different combinations of poor sharpness, off-center composition, weak colors, and other quality problems. User-generated content adds further variation. Enhancement therefore needs to be selective: improve what needs improvement while preserving what already works. The goals extend beyond individual images to marketplace-wide outcomes, avoiding gains that simply cannibalize other merchants, shipping safely, learning continuously, and keeping operating costs manageable.

There are two unhelpful extremes. A deterministic rules system provides control but becomes brittle across the long tail of images. An unconstrained agent has the creative freedom to generalize, but can violate the safety requirements that make an edit acceptable. Uber’s design gives agents room to act inside explicit guardrails. The architecture that follows is a simplified but representative account of the production system.

![Horizontal spectrum from more control to more agency, with a green central marker and a callout reading “High-agency generalizes across the Marketplace, safely.”](https://ai.engineer/api/talk-essay-media/db46f03fa61e6eb15679d7aba43d2985109cb1d972c1f2aea65e57184b83e768)

Balancing control and creative agency for safe marketplace generalization.

[2:32](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=152s) [2:48](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=168s)

03 [5:21 ↗](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=321s)

### Route, edit, check—and record the whole execution

The execution path begins with **image understanding and routing**. A multimodal LLM describes the photograph and produces structured output. A router uses that assessment to choose between enhancement and skipping. Skipping keeps the original image. Enhancement sends the image to an editing agent, which receives feedback from a QA agent and can revise its work in a loop. If repeated attempts still fail, the system does not publish the edited image. A successful candidate proceeds to final post-processing and QA before menu publication.

Every stage is logged. In the representation Chopra describes, the agents’ records sit together in a flat JSON structure, making a complete case accessible to both engineering and product colleagues. The same records support aggregate analysis. An illustrative record for the skip path makes the decision and the absence of downstream work explicit:

json

```json
{
  "image_understanding": {
    "assessment": "No enhancement needed"
  },
  "router": {
    "decision": "skip"
  },
  "image_editing": null,
  "editing_qa": null,
  "publish_ready_qa": null,
  "outcome": "keep_original"
}
```

The field names illustrate the flat arrangement rather than reproduce Uber’s schema. Its value is that someone investigating a case can see both what happened and which stages were never invoked.

**Logging precedes optimization.** Without execution records, there is little evidence with which to diagnose failures or build a learning loop. Chopra names [Arize](https://arize.com/docs/ax/instrument/what-are-traces) as Uber’s observability platform. The flat JSON arrangement described here is Uber’s execution representation, not a claim that Arize’s general trace model is flat.

[5:21](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=321s) [5:33](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=333s)

04 [7:11 ↗](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=431s)

### Evaluate the router against human judgments

The router combines the image with its text description and metadata. The model describes what it sees in structured form; that output is graded against a rubric with pass/fail criteria, producing the enhance-or-skip decision. This separates the visual assessment from the routing choice and gives the team a classification problem to evaluate. A confusion matrix exposes correct decisions and misses, with precision and recall measuring different aspects of the result.

More elaborate routing can choose an execution strategy as well as decide whether to edit.

| Routing problem | Evaluation structure | Trade-off |
| --- | --- | --- |
| Enhance or skip | 2 × 2 confusion matrix | Which images need intervention? |
| Choose among multiple branches | n × n confusion matrix | Which branch fits each input? |

For example, a branch might send an image to a smaller, lower-latency model to reduce cost and waiting time at a possible quality cost. Each cell in the larger matrix then helps expose whether inputs reach the appropriate branch.

For the first release, Soumya Gupta treats human labels as the reference the model should match. The process starts with a representative dataset spanning geography, dish type, and image quality. Labelers receive objective guidelines intended to reduce subjective bias and noise. The team then runs the agent, compares its outputs with that golden dataset, and tunes until the release guardrails pass. For routing, the guardrail is **recall**: the system should not let bad images slip through.

[7:11](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=431s) [7:17](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=437s)

05 [9:44 ↗](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=584s)

### A routing error can become a faithfulness error

The cheeseburger example shows the cost of unnecessary intervention. A high-quality photograph is incorrectly sent for enhancement. Gupta describes this as paying compute cost for no quality lift, while also exposing an already good photograph to degradation. Correctly deciding to leave an image alone is part of the product’s quality control.

The chicken-wing example exposes a different risk: the photograph shows six wings, while the dish description specifies eight pieces. Gupta presents the router’s approval as a recall miss. The downstream hazard is an editor trying to reconcile that mismatch by generating two additional wings. Those additions would match the text while violating faithfulness to the photograph. The example makes multimodal evaluation consequential: an image and its description can disagree, and an edit must not silently resolve that disagreement by inventing food. These long-tail failures remain possible after the offline model has passed its initial evaluation.

[9:44](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=584s) [9:53](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=593s)

06 [10:51 ↗](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=651s)

### Turn production mismatches into benchmarked configurations

A static model cannot cover a changing production distribution indefinitely. Uber regularly samples production data and sends it to human labelers using the same guidelines as the offline benchmark. Agent-label mismatches go to an umbrella **diagnoser agent**, which localizes the problem and triggers autotuning. The tuned agent must pass the established golden-dataset metrics before it can ship; otherwise, the loop continues. Although routing is the example, Gupta describes this capability as applying to every component.

The diagnoser can write configuration and trigger the tuning pipeline without a person manually orchestrating those steps. That automation still depends on the human-labeled samples entering the loop. The distinction matters: human judgments establish the target, while configuration-driven machinery carries out diagnosis, optimization, and release evaluation.

Inside autotuning, the prompt optimizer divides its work between **Reflect** and **Synthesize**:

1. Evaluate the target agent on unseen human-labeled samples, identifying matches and mismatches.
2. Have Reflect examine the mismatches, filter noise, and identify systematic problems.
3. Pass that feedback and the current agent configuration to Synthesize, which produces an updated configuration.
4. Benchmark the updated agent. If it passes, register the new version in the agent configuration store.
5. Let the next production run pick up the registered version.

This makes a proposed configuration distinct from a configuration eligible for production: the benchmark sits between them.

![Diagram linking a target agent, evaluation engine, unseen evaluation samples, a prompt optimizer containing Reflect and Synthesize, benchmarking, and an agent configuration store.](https://ai.engineer/api/talk-essay-media/299d630a1df0c4445a495aabc6038cf053b11f7eef93c3add775b6c9779edbdd)

A closed feedback loop connects evaluation, prompt optimization, benchmarking, and agent configuration.

The automated loop also has observability on its guardrails and a quick rollback mechanism. Benchmarking controls promotion; monitoring and rollback address problems that become visible after promotion.

[10:51](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=651s) [11:08](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=668s)

08 [14:47 ↗](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=887s)

### Define better by comparing the original and the edit

Generation evaluation uses **pairwise comparison**: assess the input image beside the output and determine whether the output is better. That requires a product definition of better, not just an aesthetic preference. Uber aligns the rubric with product, design, policy, and legal. The detailed criteria are proprietary, but the disclosed dimensions include faithfulness, completeness, naturalness, and realism. The resulting judgment can be yes, no, or unsure.

Two examples separate adding unsupported content from losing existing content:

| Edit | Failed criterion | What changed |
| --- | --- | --- |
| Adds shrimp | Faithfulness | Introduces food absent from the input |
| Removes sauce beneath sushi | Completeness | Deletes part of the original dish |

Both outputs may appear visually plausible. Comparing them with the original reveals why neither is an acceptable enhancement.

[14:47](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=887s) [15:01](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=901s)

09 [16:15 ↗](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=975s)

### Catch overcorrection, incoherent objects, and uncertainty

Feedback can also steer an editor toward an unhelpful solution. In one example, a creative first edit is rejected, and the next attempt overcorrects toward a generic ceramic bowl. Chopra describes this as reward hacking: the agent becomes overly conservative in response to QA. The pixels can change substantially without producing a meaningful improvement. An evaluator that rewards change alone would miss the distinction between a different image and a useful edit.

Another output has a plate covering the sauce. This is a failure of **object coherence and physical plausibility**, and it illustrates how limitations in the underlying image-editing models reach the applied product. Uber sometimes shares these failures with frontier model teams and works with them on the underlying problems. Application-level QA thus identifies both mistakes the agent configuration might address and weaknesses in the model doing the editing.

Uncertainty is itself a reason to stop. In the wonton example, neither the input nor the output clearly establishes that eight pieces are present. The system cannot confidently verify the quantity, so it rejects the result in production. The `unsure` outcome has an operational consequence: a plausible-looking image does not pass when the relevant claim cannot be checked.

[16:15](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=975s) [16:26](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=986s)

10 [17:39 ↗](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=1059s)

### Make publication a separate decision

Passing editing QA is not the final publication decision. The candidate still goes through post-processing and **publish-ready QA**, including additional policy and quality checks. This last gate takes a more holistic view and can flag issues that earlier stages should have caught.

Chopra explains the redundancy through the Swiss cheese model: each checking layer has gaps, so the system uses overlapping layers to reduce the chance that a failure reaches production. Some checks repeat deliberately. The purpose of the final gate is to reduce escaped failures, even when an upstream evaluator has already approved the candidate.

[17:39](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=1059s) [17:53](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=1073s)

12 [20:27 ↗](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=1227s)

### Evaluate what happens after deployment

Production evaluation extends to marketplace quality and health. Chopra highlights conversion: whether customers add items to their carts, convert, and complete orders. These are monitored objectives; the talk reports no numerical conversion lift.

At production scale, the data can be sliced by geography, device type, and dish type. Those slices reveal where outcomes improve and where particular segments may need different tuning. The learning process therefore reaches beyond whether an edit passed QA: it follows the deployed system into the marketplace, then uses segment-level evidence to guide subsequent changes.

[20:27](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=1227s) [20:38](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=1238s)

### Resources

#### From the talk

- [Arize AX Tracing Concepts](https://arize.com/docs/ax/instrument/what-are-traces) Documentation [Try it ↗](https://arize.com/docs/ax/instrument/what-are-traces) [7:07](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=427s)
	Documentation for the observability platform named in the talk, explaining traces, spans and recorded execution metadata.

---

## 官方機器逐字稿

[0:00](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=0s) [upbeat music] My name is Jai, uh, and I'm here with Soumya. We are part of the computer vision team at, at Uber, and we're gonna talk to you about a real world production use- Mic's not on. Oh, mic's not on? Okay. Try again. Okay. Don't worry, I'll, I'll manage. Can you hear me now? Um, okay. So we're gonna talk to you today about a real world production use case.

[0:41](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=41s) Um, and specifically we're gonna dive into how we design the evals and the eval loops. Um, so let's see this. Okay, it's not working. All right, cool. So just before we get into the agent design, um, we're gonna talk about, a little bit about the use case. So our delivery marketplace, Uber Eats, we do about ninety billion, uh, run rate per year at the moment. Um, we-we're adding millions of items to the marketplace, uh, each and every year. Um, sorry, every, every month. We're growing at twenty percent, uh, year on year, and, and we operate in ten thousand cities globally.

[1:21](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=81s) So not many people actually know this, but our delivery marketplace is just as big as the mobility side on Uber today. Visual content actually plays a really important role for the user experience. So a photo is quite often the first signal that a customer gets, um, that gives them the, that initial impression about a merchant. Um, so a, a good photo can make the difference between someone scrolling through the feed and actually clicking on an item and adding to the cart. And more and more we're seeing different modalities, uh, on Uber Eats, uh, especially video content.

[1:59](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=119s) But this is a problem. So our smaller independent merchants simply just don't have the level of quality for their photos that reflect what the eater is actually gonna get. And when we speak to our merchants, there are three themes that kind of emerge: lack of time, lack of know-how, and costs. 'Cause these professional, um, photo shoots actually cost a lot of money, and this can be especially problematic if the merchant is updating their menu over time. So this problem is actually pretty challenging to solve for at scale, right? Because our consumers, they want authentic, real-looking photos. Um, but a meaningful fraction of our consumers actually distrust anything that is AI-generated.

[2:48](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=168s) So if you open up the Uber Eats app, the last thing that you want is to be scrolling through, uh, you know, food photography that looks like AI slop. So we're threading the needle here. We need to be able to stay faithful to the original image, preserve the brand of the merchant, and avoid everything looking the same. If we have the same prompt for every photo that we're editing, the diversity of the marketplace is gonna collapse. We also, because we operate globally, we also have this long tail distribution of different quality that we see a-across the marketplace. Um, so we've got some examples here. You might see food photography that, you know, has poor sharpness, poor composition, not centered, uh, or, or poor colors as well.

[3:35](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=215s) We also have a wide range of spectrum of user-generated content on the platform as well. So what are our goals when we're designing these agents? When you think through these goals, you might actually be thinking through, you know, your own agents that you're building yourself. But for us it's about, one, preserving authenticity and trust. Two, improving the quality when we need to, so we wanna be able to improve qu-quality selectively. We wanna optimize globally for, for the entire marketplace. We don't wanna canni- cannibalize certain merchants. We wanna ship safely, and this is gonna be an important theme throughout the talk. We want to learn continuously, and we wanna operate at scale in a cost-efficient manner.

[4:18](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=258s) So agents are actually really well-suited to solve this problem. So if you imagine a spectrum, on the one side you've got something that's more deterministic, it's more rules-based, um, and, uh, you, you, you have more control over it, but it's fairly, it's a brittle system. It's not actually gonna be able to scale for the entire marketplace. Imagine the other side. You provide an agent with obviously a lot of creativity, it has a lot of agency, um, and that's actually what we wanna lean into. But we can't leave that unconstrained, right? Because we have certain safety and certain guardrails in place that we need to adhere to. So we wanna find a balancing act, uh, and that's kind of set the principle for the way that we think and design around agents and evals.

[5:05](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=305s) So now we're gonna actually like dive a little bit deeper into a simplified but representative example of what we have in production, and we're gonna go through each stage and how we eval it, and then talk through some continuous learning loops as well. So first up we have what we call an image understanding and routing agent. So this is where multimodality is, is pretty important. We actually ask the LLM to describe what it sees in the photo. Um, and then we, we create a structured output from that and we send it to a router. The router will then determine do we enhance it or do we skip it?

[5:42](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=342s) If we skip it, we will keep the original. If we enhance it, we send it to our next agent, which is an image editing agent. And this can actually run in a loop, so it gets feedback from a QA agent. Um, it can edit, uh, uh, uh, in, in this loop and self-correct and fix things, um, as it goes. If it goes through a number of loops and it still fails, we, we don't publish it. Then we actually send it to a final post-processing and QA step. If that's all good, we'll publish it to the menu.

[6:17](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=377s) And the last thing that's really critical is we log everything. Just a quick note about logging. Don't know if you can actually read the JSON here, but you might notice that all of the agents in this end-to-end orchestration is within one-- it's, it's basically a flat structure in this JSON. Um, and so this is actually incredibly useful for the entire team because anyone, be it non-technical or technical, um, focused on engineering product, can actually dive in, um, and look at specific cases to diagnose and also roll up things to look in aggregate. Um, and it's important to note here that, you know, we think this is important to start with. You wanna start with your logging, 'cause if you don't start with it, you have nothing to optimize for, let alone set up a self-learning loop.

[7:07](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=427s) And at Uber, we, um, we use Arize. Cool. We're gonna dive, um, a bit deeper into the router. So the router's actually pretty straightforward. If you remember, we, you know, we have this multimodality input. We look at certain text description, metadata, the image itself. We ask it to, to, to, to under-- um, describe what it's seeing. We create structured output from that. With that structured output, we can then grade against a rubric. So we have these pass and fail criteria. The last step is we wanna decide whether or not we should enhance or skip.

[7:43](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=463s) How do we actually eval this? This is-- You can think of this as a more sort of traditional classifier. So here we, we have a confusion matrix. You know, many of you are probably pretty familiar with this. Um, but we can look at things like the true positive cases, the false ne-negative cases, and so on and so forth. Essentially, what we're doing is we're measuring the precision recall. In practice, your routers might actually be much more sophisticated. So for example, we might wanna route an image to a lower latency, smaller model to be able to save on cost and improve the user experience at the trade-off of quality. And i-if that's the case, instead of having a two-by-two matrix for your confusion matrix, you might actually have an n-by-n matrix, where each grid is actually telling you whether or not you're correctly routing to that specific branch.

[8:32](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=512s) So I'm gonna now, um, hand over to Soumya, who's gonna dive a little bit deeper into how we handle drift and human alignment. Do I-- Do I take the clicker as well? Okay. So now that we spoke about how we eval the routing, I wanna talk about how do you get the first version of the model out. For our use case, we consider human labels as the golden source of truth, and this is what we want to align our models to. The way we go about this is we go collect a dataset which is representative, so, you know, different cuts, geographies, dish type, image quality type, send it to our human labelers, and give them a very objective guideline to label on.

[9:14](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=554s) This is to remove any subjective biases or any noise coming in from human labelers. Once we've got that system set up is when we start tuning our model. We take our agent, we go ahead and get output from the agent, compare it to your golden dataset, evaluate if it's good enough to ship. If it meets your guardrail metrics, you go ahead and ship it. If not, then you go tune and keep doing this until you meet your guardrail metrics. For routing, our guardrail metric is recall. We don't want any bad image to slip through our system.

[9:44](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=584s) Here are some examples of the failures we've seen. Um, on your left, you see a very good image of cheeseburger. Um, on the right, you notice that the routing agent actually failed this. It said the technical is low bal, and it'll go send this image for enhancement. Now, there's two challenges when you send this image for enhancement. Firstly, you pay the compute cost for a zero quality lift from this image. And secondly, uh, there is a risk of degrading this image, given it's already such a high-quality image. And on the other end of the spectrum, you have a recall miss. So on your left, you have an image with six chicken wings, and on your right, if you notice the dish name, it says eight pieces chicken wings.

[10:23](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=623s) And your routing agent approved this image, that means. So now there's a risk here. If you send up-- send this image for enhancement, and you only see six chicken wings, there's a chance your model is gonna hallucinate these two extra wings just to match the description. And that's also an, uh-- That's a, the co-- um, cut we take at our faithfulness metric that Jai earlier showed us. So the meta point I'm trying to get here is you've trained your offline model, but there will be long-tail cases where your model is going to continue to fail, and the static model will not work in the real system. You need a way such that your prompts, agents, system itself is evolving over time. And that's what we've done, uh, for our system as well. And I'm talking more from the routing perspective, but every component in our system is able to tune itself, uh, for any drift online.

[11:08](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=668s) So what we do is we sample production data at regular cadence, uh, send this to the human labelers with the same guidelines that we have se-seen before. Once you've got that data, we compare our agent's output with the output we got from the labelers and see if there's a mismatch. If there's a mismatch, we have an umbrella diagnoser agent, which takes in the feedback, localizes where this issue is happening, and sends-- and triggers our autotuning pipeline. Once we tune this agent, we go and benchmark it against our golden dataset that we saw earlier. And if we pass our golden dataset on the metrics that we had designed, we go ahead and ship this model. Uh, if not, then you kinda keep iterating. And this happens on a regular basis on production dataset.

[11:49](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=709s) Um, the beauty of this is this is completely config-driven and doesn't require human-in-the-loop. Your diagnoser agent can write your config and trigger the autotuning pipeline here. And this is what will keep your models sharp over time. You will have one static model with the offline, but this is what is going to keep your system alive. Um, so Jai is gonna spend more time on the diagnosis side of it. What I want to do is zoom into the auto-tuning bit. And again, we are looking at routing, but this is how we tune every agent in our system. Um, so we start with a target agent, and we've already got these, uh, unseen eval samples from our humans. We go find out the mismatch and matches and call a prompt optimizer agent.

[12:30](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=750s) Now, this itself is two sub-agents. There's the ref-reflect agent and the op-- synthesize agent. What reflect does is it, it just looks at the mismatches, tries to find... remove any noise, find any systemic issues that might be in your dataset, and reflect on it and send that feedback to the synthesize agent. Now, the syn-synthesize agent takes this feedback. It has your agent config. It goes and updates your agent with the new config based on the feedback it's getting and goes and benchmarks again. If this benchmark is passed, you actually register this new agent in the new agent config store, and next time your production runs, you pick up the new version of the agent.

[13:07](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=787s) And this is a c-closed loop system, as I mentioned, no human in the loop. We definitely have observability on the guardrails. Quick rollback built in in case of, uh, any issues with the system itself. Moving on to the next step of our orchestration flow. So we spoke about routing, moving on to the enhancement bit of it. It's a three-step process. What we do is the first step, we generate a prompt specific to this image. We take in the this description, we take in the directives we were getting from our routing agent, and we go ahead and generate a prompt for this image, what needs improvement in this image specifically.

[13:40](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=820s) And we go ahead and enhance this image. Then you've got the QA gate, which is a multidimensional gate, looks at multiple things like plating, faithfulness, colors. And it, if it passes is when you actually go ahead and publish this. If it doesn't pass, you take the feedback back from the QA gate, push it back to your generate prompt along with the initial inputs you sent it, and go ahead and enhance it again. So there's two end results here. You either keep enhancing for K iterations, and you pass your QA gate, and you publish, or you take a coverage hit, and you never enhance this image. Here's an example. On your left, you see a bowl of sweet potato fries. We send it, uh, for the first iteration, and our QA agent rejects it because the portion size is in-incorrect.

[14:20](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=860s) The plating is very unrealistic. We take that feedback in, go for the second iteration, and we're actually able to pass it the second iteration. So the metric we are measuring here is pass at K. Pass at K is essentially the pass rate at Kth iteration. And ideally, with the more the iterations, your, uh, pass rate will increase because you're getting more feedback in. Now I'll pass it on back to Jai to cover the rest of this. Thanks. Thanks, Soumya. Um, so yeah, just before we end here on the, um, on, on the generation evals, we use what's called pairwise comparison, right, for our pass at K.

[15:01](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=901s) So it's looking at the input image and the, the output image, and it's assessing whether or not it's better. But how do we actually find what's better? So, um, we're not gonna dive into too much of the details here 'cause this is kind of like proprietary stuff. And so we'll just mention at a high level that this is where you sort of, for at least for us at Uber, we have to make sure that we're aligning with product, design, policy, legal. And this is where we're baking in what we define as a better image on the platform into our evals. Um, so examples here, is it faithful? Is it complete?

[15:36](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=936s) Is it natural? Is it realistic? And there's a bunch of other things as well. The output of this is then, uh, a yes, no, or unsure. So here are some examples of failure modes. So input and output on the right. The input's on the left, output's on the right-hand side. This might be a little bit, uh, difficult to, to see at a first pass, but we actually added shrimp here, and we shouldn't be. So we fail faithfulness. This is where we go the other way. So the input, um, has some sauce at the bottom of the sushi. We actually remove it. So we fail completeness.

[16:15](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=975s) Here's actually a, a pretty interesting example where the agent actually attempted a more creative edit the first iteration, um, and then the QA said, "Nope, that's not good enough." Uh, and then it actually oversteers the other, other way, and it becomes overly conservative, sort of falls back to this generic ceramic plate, uh, ceramic bowl, sorry. So this is an example of a reward hacking actually. And, and this is a nugatory change, but it's something that we don't think is a meaningful or influential change despite the actual raw pixels of the input and output being pretty different.

[16:50](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=1010s) Here's another example where in the output, the plate is covering the sauce. This is an example where for... So some of the frontier models that we're using for the actual image editing, some of their, um, some of their, um, problems will actually sort of leak up into our applied use case. Um, and so, so object coherence and ph-physics plausibility are the evals that sometimes we'll coordinate with the frontier teams and, and let them know about these problems and work together with them. Here's, uh, an example of why multimodality is, is pretty important. In the input and the output, we, we can't actually see that there are eight pieces here of, of the wontons.

[17:28](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=1048s) So we're not confident actually. We're not sure. And so this is an example where we would actually reject it in production and, and it wouldn't, it wouldn't go through. So the last step after all of that is a post-processing and what we refer to as the publish-ready QA. This is the final gate before we decide we wanna publish something to production. Here we do some policy checks. We also do some more quality checks. Um, and you might be wondering like, "We've already done some QA, like, why are we gonna do another step of QA?"

[18:04](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=1084s) The reason is because we think of this like a Swiss cheese model. So we want to try and optimize for reducing the chance of a failure getting into production. And so there is some redundancy here or there, and that's okay. Um, and so this QA gate is, is a little bit more holistic. It captures more things, but it also will, will try and flag things that we should have caught upstream as well. All right, so we've talked about a, a couple of, uh, feedback loops here. So to summarize, we talked about predominantly this first one here, which is the model loop.

[18:44](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=1124s) And this is accounting for drifts and aligning with human label dataset that we have and we've established offline. But we actually have more feedback loops. So we, we have at Uber, what we have is a, is a great sort of dog, dog fooding culture, um, where we'll test apps before they go live. Um, but we also have when it goes live in production, how do we get that feedback back into our agent to be able to steer it appropriately? So as we're adding more of these feedback loops, we want to be able to generalize the system. So this is where we've actually created, um, a higher level of abstraction on top, which we call the diagnoser. So the diagnoser can take in any input from these different feedback loops that we're, we're capturing.

[19:29](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=1169s) It can reflect on what actual agent within the overall system needs to be optimized, and it can route to that agent to be able to fix that configuration specifically. It could be one agent, it could be multiple agents. So here's an example of internal dog fooding. You might see these in sort of different apps that you've got where you've got the thumbs down and the thumbs up. We also take some free form feedback as well. Uh, and this is actually great 'cause we'll get feedback from merchants directly. We'll get feedback from, you know, design teams, other product teams, uh, at Uber, and we'll incorporate that feedback back into our diagnoser step and tune the system over time.

[20:11](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=1211s) Again, similar sort of workflow h- pattern here. We'll replay the examples that we know are those ones that have been flagged, be it good examples, be it bad examples, uh, and then we'll benchmark the metrics before we push the latest config version. The last step is, is actually getting this into production and, and this is where we're looking for a whole heap of different metrics that we track for, for the marketplace quality and health. Uh, I've just called out one here, which is conversion. So we're looking for improvements in people adding to cart, converting, completing their orders. Um, I think this one's actually an interesting one to call out because now, I mean, at least at Uber, but especially in production, um, settings at scale, you have a wide, um, uh, you, you

[20:57](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=1257s) have a lot of data that you can actually slice and dice. So in this area as opposed to the others, what we can do is sort of slice by geos, by device type, by dish type, et cetera. And we can look at where things are improving, uh, in different segments and actually tune on certain segments as well. Cool. And that's it for our presentation. Appreciate it. [audience applauding] [outro music]
