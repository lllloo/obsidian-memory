---
title: "Make your LLM app a Domain Expert: How to Build an LLM-Native Expert System"
description: Anterior 的 Christopher Lovejoy 以臨床資格審查為例，說明專家審閱、失敗資料集與量測過的知識變更如何改善 LLM 決策
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/MRM7oA3JsFs-make-your-llm-app-domain-expert-build
published: 2025-07-29
tags:
  - evaluation
  - ai-agent
---

> [影片](https://www.youtube.com/watch?v=MRM7oA3JsFs)，上架日以台灣時間計。場次：AI Engineer World's Fair 2025（2025-06-03 至 2025-06-05）。AI Engineer 官方閱讀頁由 defuddle 轉存，Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=make-your-llm-app-a-domain-expert-how-to-build-an-llm-native-expert-system&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/MRM7oA3JsFs/hqdefault.jpg)

## Slide chapters

23 slide and demo groups · Timestamps are approximate.

![Title slide for a playbook on building a domain-native LLM application, presented by Christopher Lovejoy.](https://assets.ai.engineer/sites/aiecode2025/sha256/7d8ca6dc5da3dd041d905f64f0b8b91a34c7fca7bead521351dd123d85558249.webp)

Own your vertical 0:18 Christopher Lovejoy introduces a playbook for domain-native LLM applications, drawing on eight years in medicine and seven years building AI systems with medical expertise.

![Anterior describes its clinical reasoning tools alongside a team photograph and organization logos.](https://assets.ai.engineer/sites/aiecode2025/sha256/f3a4ff58d81912954c7ff0bc04cc2fa51a701fe71eadca6b2ce59225a5aea110.webp)

Anterior overview 0:47 Anterior builds clinical reasoning tools for healthcare administration. Lovejoy says it serves insurers covering about 50 million people in the US; the slide pairs the team with its backers and alumni affiliations.

![A system for incorporating domain insights is presented as more important than the sophistication of models and pipelines.](https://assets.ai.engineer/sites/aiecode2025/sha256/7b3edfc1a4fd1f877fcc925f61eb3e7b00be3c5d714d42fe2abee81b345b1299.webp)

Our bet for vertical AI applications 1:21 Anterior bets that incorporating domain insights matters more than model and pipeline sophistication. The speaker says models need to understand the context of a particular industry and customer.

![A diagram connects production review, performance insights, a clinical product manager, engineers, and failure-mode evaluation in an improvement cycle.](https://assets.ai.engineer/sites/aiecode2025/sha256/2d4fd4cddc25bfe2c314d690106e3f060aabb98f34bde1535d5719a5faec7666.webp)

Clinical AI improvement cycle 1:55 A clinical PM uses production insights to prioritize failure modes. Clinical and AI engineers make changes and evaluate their impact, then submit improvements for the PM to decide what goes live.

![The slide asks why applying LLMs to specialized industries is difficult and answers: the last mile problem.](https://assets.ai.engineer/sites/aiecode2025/sha256/0769d1d8d69e8ab2d9ff7e6a2da6a826662b47068002698ccdfd48489015cc48.webp)

The last mile problem 2:24 The speaker calls giving an AI system context and understanding of a customer’s industry-specific workflow the last mile problem.

![An annotated question about documentation, unsuccessful treatment, conservative therapy, and a six-week duration.](https://assets.ai.engineer/sites/aiecode2025/sha256/795abf74759414a980b6e424aee77d2cda151de0d9aa4ba173fba5827294cc99.webp)

Ambiguities in a clinical review question 3:30 The clinical question hinges on what counts as conservative therapy, how much improvement counts as success, and how explicitly the record must document at least six weeks of treatment.

![A system for incorporating domain insights is shown as more important than the sophistication of models and pipelines.](https://assets.ai.engineer/sites/aiecode2025/sha256/ba5238f737b54930d2ac5ce0f11bcf9595cc1d2d77710eb8e0f81ae01f9b0b1d.webp)

A bet for vertical AI applications 5:03 The speaker bets that a system for quickly translating domain insights into the pipeline and iterating matters more than model and pipeline sophistication.

![KLAS case study reports an initial F1 score of 95.73% for approving care.](https://assets.ai.engineer/sites/aiecode2025/sha256/fe54ffb0a8520409a32413735441bf3fdb15a5b642ac91b2537cc836fa87bb1b.webp)

Initial care approval performance 5:27 The care approval system reached a 95.73% F1 score on its initial results. The speaker says performance had saturated around 95%, prompting investment in the pipelines.

![KLAS case study shows F1 score improving from 95.73% to 99.24% after eight weeks.](https://assets.ai.engineer/sites/aiecode2025/sha256/07016b01356008c097938569af476e01a852d8dee3eb5aaac885bff5da475581.webp)

Care approval performance after eight weeks 6:02 For a specific customer, care-request approval improved from 95.73% to 99.24% F1 after eight weeks of iteration using the system described in the talk.

![Workflow connects production outputs, performance insights, clinical and AI teams, and failure-mode evaluation in an improvement loop.](https://assets.ai.engineer/sites/aiecode2025/sha256/096c86a23f3cfabdf4a7f5711e2e2dc935678ddadaec1226a34d799c1ddb6de4.webp)

Adaptive domain intelligence engine 6:31 The workflow turns production reviews into performance insights. A clinical PM prioritizes failure modes, engineers make and evaluate changes, and the PM decides which improvements go live.

![A workflow connects production review and performance insights with clinical prioritization, engineering changes, evaluation, and deployment decisions.](https://assets.ai.engineer/sites/aiecode2025/sha256/b39a6fd000c47995b3a1ce7836e5f818f9b596e072d3c14f5b7daa6f80abb30d.webp)

Adaptive domain intelligence engine 6:57 Production review generates performance insights. A clinical PM prioritizes failure modes, engineers test changes against an evaluation, and the PM decides what goes live.

![Section title: Measuring domain-specific performance.](https://assets.ai.engineer/sites/aiecode2025/sha256/3ec20cee3d5b4b24f0151a77eda8daefb5f440cd887ec43a2dfaadce2b5c015e.webp)

Measuring domain-specific performance 7:04 The talk turns to measuring how the current pipeline performs before discussing improvements.

![Examples of metrics for healthcare, legal, finance, and education applications.](https://assets.ai.engineer/sites/aiecode2025/sha256/9034cc568469811f6dd8a7c3eb1605d25a6e46ba32a9d108fb9cd8d85fce6693.webp)

Define user-centered metrics 7:08 Choose metrics with customers and domain experts. For medical necessity review, customers care about minimizing false approvals; for contract analysis, the metric might be missed critical terms.

![Horizontal bars rank failure modes by the number of false approvals.](https://assets.ai.engineer/sites/aiecode2025/sha256/14fb7cd69b8c5e1d391c5e9094ee7e5dce039de87b53def904ff8a34f56b53c3.webp)

Failure modes and false approvals 10:02 Chronological reasoning errors account for the most false approvals, followed by anatomical location errors. Ranking failure modes by their contribution to false approvals tells the team which problems to tackle first.

![A workflow connects production review, performance insights, clinical and engineering teams, and evaluation, with measurement and improvement regions outlined.](https://assets.ai.engineer/sites/aiecode2025/sha256/43ade384256fadc6d25d87c758a9e5165ea697d3eb15da9eb42cb81b6a4566db.webp)

Measurement and improvement workflow 10:42 Production reviews generate performance insights for a clinical PM to prioritize. Clinical and AI engineers make changes and evaluate their impact; the PM decides whether to make improvements live.

![Three grids illustrate datasets for clinical reasoning, medical record extraction, and rules interpretation.](https://assets.ai.engineer/sites/aiecode2025/sha256/0cc2bcacffe529ec5db27f87475eec370cb2a47eed82a7bbb0f603f50afde3f0.webp)

Failure mode datasets enable targeted product iteration 10:53 Labeling production failures creates datasets engineers can use to test improvements against specific failure modes, including over-inference, table extraction, and logic representation.

![Line chart compares performance on five failure modes across pipeline versions v2.1 through v3.2.](https://assets.ai.engineer/sites/aiecode2025/sha256/bf3543166f213c0b35b2f00f6d945eacba2d2105ce0e729ea51e70b11ad74a18.webp)

Failure mode performance across pipeline versions 11:27 Handwriting and checkbox extraction scores jump at v3.0, followed by anatomical-location reasoning at v3.1. Tracking each failure mode across releases also helps detect regressions.

![Diagram connecting domain-expert tooling, application pipelines, a knowledge base, and domain evaluations.](https://assets.ai.engineer/sites/aiecode2025/sha256/7c74a3e9c109ba5b8ec2b7112ebb8e5e266dc645200261270917359f05dbbd1b.webp)

Empowering domain experts with tooling and evals 12:00 Domain experts suggest pipeline changes and new knowledge. Domain evals help decide whether to make those suggestions live, while the pipeline retrieves relevant knowledge from the knowledge base.

![Diagram connecting domain-expert tooling, application pipelines, a knowledge base, and domain evaluations.](https://assets.ai.engineer/sites/aiecode2025/sha256/b4d91cf82ecc00654784063e65281f3d42d9b75d42f7bf42c8f3a2d3fab2744c.webp)

Empowering domain experts with tooling and evals 12:08 Domain experts propose pipeline changes and new knowledge. Domain evals assess what goes live, while the pipeline retrieves relevant knowledge in real time.

![Domain expert reviews lead to performance metrics, failure modes, and suggested improvements.](https://assets.ai.engineer/sites/aiecode2025/sha256/dbe360d5064f54d66d5f30256495fa1ae32d53a8ea661874ed56a1506588ede5.webp)

Outputs of domain expert reviews 14:24 Domain expert reviews produce performance metrics, reveal failure modes, and suggest improvements in one process.

![Section slide reading “Putting it together.”](https://assets.ai.engineer/sites/aiecode2025/sha256/533834865a00ebf81f7710ccb515d71e03652327b0f256cba17ca2c856fc4ea1.webp)

Putting it together 14:38 An audience question prompts the speaker to explain that the expertise needed depends on the workflow and what it optimizes for.

![Section slide reading “Putting it together.”](https://assets.ai.engineer/sites/aiecode2025/sha256/d0dba4644ddf2729b92a32c3e923912aeb1388f083fa950ea21a7588316b3ce7.webp)

Putting it together 14:42 The expertise needed depends on the workflow and goal. For clinical reasoning, the speaker recommends someone with extensive clinical experience, ideally a doctor.

![Production outputs are reviewed for performance insights; a clinical product manager prioritizes failure modes, engineers make changes and evaluate them, and the manager decides whether to deploy.](https://assets.ai.engineer/sites/aiecode2025/sha256/1d4021fe992ef7152866d878047841378d4c09f0a73aefc2e9343c20c905f816.webp)

Measurement and improvement loop 16:45 Domain experts review production outputs. A clinical PM prioritises failure modes, engineers test changes against a failure-mode dataset, and the PM decides whether to make them live.

Read the talk

## Make your LLM app a Domain Expert: How to Build an LLM-Native Expert System

A clinical eligibility question shows how expert review, failure datasets and measured knowledge changes turn customer context into better LLM decisions.

From a talk by [Christopher Lovejoy](https://ai.engineer/speakers/christopher-lovejoy)

Before you start: Familiarity with LLM prompts, evaluation datasets and production releases will help; no medical background is required.

At a glance

### Ideas worth remembering

- A record showing that physical therapy began eight weeks ago can still leave six weeks of treatment undocumented. The model needs the customer’s rule for what a reviewer may infer from gaps in the record.
- At Anterior, clinicians record whether a decision was correct and what caused each error. Counting false approvals by cause tells engineers which failures to tackle first and gives them production cases to test fixes against.
- A clinician can propose missing knowledge while reviewing the case that exposed the gap. Testing the addition against similar failures and broader evaluation sets helps the team decide whether to release it.

01 [0:15 ↗](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=15s)

### Can the model understand this customer's workflow?

What does an LLM need to understand before it can make a useful decision in a specialized industry? Christopher Lovejoy approaches that question as a doctor turned AI engineer: he describes eight years training and working in medicine, followed by seven years building AI systems that incorporate medical expertise. His work included tech-enabled home care at Cera Care, whose contemporary [company announcement](https://www.cerahq.com/newsroom/cera-delivers-one-patient-home-visit-every-second--as-it-reaches-c.-$500-million-in-annualised-revenues) reported approximately $500 million in annualised revenues—the milestone he calls ARR in the talk.

At the time of the presentation, Lovejoy worked at [Anterior](https://www.anterior.com/), a New York-based, clinician-led company building clinical reasoning tools for health insurance and healthcare administration. Lovejoy says its insurer customers covered about 50 million US lives. That is the customers' coverage population, not a count of patients evaluated by the AI.

**The system for incorporating domain insights matters more than the sophistication of the models and pipelines.** This is Anterior's bet about vertical AI: capable reasoning still needs the context of a particular industry, customer and workflow. The surrounding system must capture that context and make it usable quickly. In Lovejoy's schematic, a domain-expert product manager sits at the center; in healthcare, that means a PM with clinical expertise.

![Slide comparing a system for incorporating domain insights with the sophistication of models and pipelines, separated by a greater-than sign.](https://ai.engineer/api/talk-essay-media/b45b3893bf75a446220089041d658ff4a51591a709ba7646a49c5c2d2864d54d)

The bet for vertical AI: incorporating domain insights matters more than model and pipeline sophistication.

[0:15](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=15s) [0:34](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=34s)

02 [2:17 ↗](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=137s)

### The last mile inside a clinical question

The **last mile problem** becomes concrete in a case processed by Anterior's AI, **Florence**. A patient presents with right knee pain, and their doctor recommends knee arthroscopy. To assess whether the treatment is appropriate, Florence must answer several questions. One asks whether there is documentation of unsuccessful conservative therapy for at least six weeks. This is the criterion in the example, not a universal coverage rule.

Each part of that apparently straightforward question hides a separate judgment:

- **Conservative therapy:** Relative to surgery, physiotherapy, weight loss and other non-invasive interventions may be conservative options. Medication is less straightforward: in one context it is conservative treatment; in another it is the more aggressive option.
- **Unsuccessful:** Symptoms may improve significantly without disappearing. Does success require complete resolution, or is partial improvement sufficient? If partial improvement counts, somebody must define the threshold.
- **Documentation for at least six weeks:** A note saying physical therapy began eight weeks ago establishes a start date. It does not explicitly establish that treatment continued or was completed. The workflow must define how much the reviewer may infer from silence in the record.

The difficulty is not merely recognizing medical terms. It is applying the customer's interpretation of those terms to incomplete evidence.

![Florence clinical-case slide asking about documented unsuccessful conservative therapy for at least six weeks, with colored underlines and handwritten questions pointing to key terms.](https://ai.engineer/api/talk-essay-media/84222ff083c19a9f89524f564bbd9a35e57117539a0446bebd85650f79b10f70)

A clinical eligibility question annotated with ambiguities around documentation, success, and conservative therapy.

[2:17](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=137s) [2:26](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=146s)

03 [5:06 ↗](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=306s)

### From a strong baseline to contextual refinement

The engineering challenge is to translate discoveries like these into pipeline context, then iterate. Stronger models improve the starting point, but they do not supply every customer-specific interpretation. Lovejoy reports that substantial pipeline work reached a plateau around 95% on Anterior's care-request approval task, and that iteration through the domain-feedback system brought performance to roughly 99%. The [companion slides](https://chrislovejoy.me/assets/pdfs/Domain-native%20LLM%20application.pdf) clarify the measure: F1 rose from 95.73% to 99.24% after eight weeks with a specific customer. The talk calls this accuracy; the slides label it F1, and neither supplies a sample size or evaluation protocol.

Lovejoy also points to a recent [KLAS Points of Light recognition](https://klasresearch.com/report/points-of-light-2025-case-study-25-removing-inefficiencies-during-prior-authorization-using-an-ai-enabled-clinical-reasoning-engine/3785). The practical lesson he draws is that models already reason well enough to establish a strong baseline, while the remaining work requires more context. Anterior calls its surrounding system the **Adaptive Domain Intelligence Engine**: it converts customer-specific domain insights into performance improvements through two connected activities, measurement and improvement.

[5:06](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=306s) [5:22](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=322s)

04 [7:10 ↗](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=430s)

### Measure consequential errors, then explain them

Begin by defining the few outcomes customers care about most. In medical necessity review, Anterior's customers want to minimize **false approvals**: approving care that was not needed can expose a patient to unnecessary treatment and leave the insurer paying for it. Domain experts and customers define these metrics together, translating a broad business goal into an outcome that can guide engineering work.

| Workflow | Priority outcome |
| --- | --- |
| Contract analysis | Minimize missed critical terms |
| Fraud detection | Minimize dollar loss from fraud |
| Education | Improve test scores |

These examples force a useful choice: if only one or two metrics could improve, which would matter most to the user? Alongside that choice, build a **failure-mode ontology**—a structured account of the ways the application can fail.

For medical necessity review, Anterior uses three broad categories: **medical record extraction**, **clinical reasoning** and **rules interpretation**. Each contains more specific subtypes, refined as the team learns from cases. Domain experts need to lead this process. Someone examining traces in isolation may identify technical patterns while missing the workflow context that makes an output wrong.

Capture correctness and failure type in the same review session. Anterior's internal dashboard places the patient's record and the applicable guidelines on the right, with the AI's decision and reasoning on the left. A clinician marks the output correct or incorrect; an incorrect output also receives a failure-mode label. Keeping these judgments together lets the reviewer explain the error while the evidence and decision are still in view.

Those paired labels connect engineering problems to customer consequences. Plot false-approval count on the horizontal axis and failure modes on the vertical axis. The resulting ranking tells the PM which kinds of errors contribute most to the outcome the team wants to reduce. Prioritization now has a concrete basis: address the failure modes responsible for the most false approvals first.

[7:10](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=430s) [7:21](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=441s)

05 [10:35 ↗](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=635s)

### Turn production failures into evaluation datasets

The same labels also produce datasets for improvement. Lovejoy argues that cases drawn directly from production better represent the application's incoming data than synthetic cases. His example handoff is a set of 100 cases from the preceding week that share a prioritized failure mode. An engineer can work against that set and repeatedly measure whether the relevant behavior improves.

A small TypeScript representation makes the selection explicit. Each reviewed production case retains its identifier, correctness judgment and failure category, so a targeted dataset can be selected without reconstructing the review:

typescript

```typescript
type FailureMode =
  | "medical_record_extraction"
  | "clinical_reasoning"
  | "rules_interpretation";

type ReviewedCase = {
  caseId: string;
  reviewedAt: string;
} & (
  | { correct: true; failureMode: null }
  | { correct: false; failureMode: FailureMode }
);

function selectFailureCases(
  reviews: readonly ReviewedCase[],
  mode: FailureMode,
  startInclusive: Date,
  endExclusive: Date,
): ReviewedCase[] {
  return reviews.filter((review) => {
    const reviewedAt = Date.parse(review.reviewedAt);
    return (
      !review.correct &&
      review.failureMode === mode &&
      reviewedAt >= startInclusive.getTime() &&
      reviewedAt < endExclusive.getTime()
    );
  });
}
```

This selects the case references for an evaluation set; the evaluation still needs the associated inputs and expert judgments.

Track each failure dataset across **pipeline versions**, with performance score on the vertical axis. Because these datasets were selected for failures, their initial scores are low by construction. A release focused on one category should produce an improvement in its series; subsequent releases may improve other categories. Keeping all the series visible also reveals regressions that a single aggregate score could hide.

![Line chart titled “Failure mode datasets enable targeted product iteration,” with performance score (%) against pipeline version and five colored series showing different improvement patterns.](https://ai.engineer/api/talk-essay-media/0930a37eb3b06c06f128268736c6924ef8879de5d2b98ddeae296f9ef30cded7)

Failure-mode performance tracked across pipeline versions.

[10:35](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=635s) [10:41](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=641s)

06 [12:02 ↗](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=722s)

### Let clinicians propose knowledge changes

Experts can participate in improvement as well as measurement. Give a nontechnical reviewer a way to suggest changes to the pipeline or add domain knowledge that the pipeline can use. Evaluate each suggestion against the targeted failure sets and broader evaluation sets before deciding whether it should go live. The proposed knowledge enters an experimental path first; its usefulness is a question the evaluations must answer.

Anterior extends the same review dashboard with a domain-knowledge addition button. The clinician already has the case in view, has judged correctness and has identified the failure mode. Now they can propose the missing context. In one example, the model concludes that there is no suspicion of a condition even though the patient has that condition. A clinician can supply the relevant medical interpretation of suspicion. In another, the reasoning depends on a scoring system that the model cannot access; the reviewer can propose adding that system to the available knowledge.

Release may be gated automatically by evaluations or include a human approval step. Lovejoy describes a possible same-day cycle: a production case arrives, a clinician identifies the missing knowledge, the team evaluates the addition, and the change goes live if the results support it. The speed comes from preserving context through the process. One expert review supplies **performance measurements, failure-mode labels and suggested improvements** together.

[12:02](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=722s) [12:16](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=736s)

07 [14:40 ↗](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=880s)

### Who reviews, and what tooling do they need?

An audience question makes the term domain expert more precise: how much expertise is enough? Match the reviewer to the workflow and the quality being assessed. For clinical reasoning, Lovejoy would ideally choose an experienced doctor with expertise in the relevant specialty. Simpler tasks may be appropriate for a more junior clinician. The essential qualification is experience doing the actual workflow—whether as a nurse, doctor or another relevant practitioner.

The next question concerns bespoke versus off-the-shelf tooling. Anterior's tooling is bespoke. Lovejoy favors building it when review outputs are consequential and feed several parts of the platform, because the review interface must integrate closely with the rest of the system. The rationale is the role of those outputs in measurement and improvement, rather than customization for its own sake.

Finally, reviewers can be internal experts or customers. Anterior typically begins by hiring people in-house to generate the initial review data needed for iteration. Customers may also want to validate the AI themselves. In that situation, the same kind of review interface can become a customer-facing product, although Lovejoy presents customer-operated validation as a possibility rather than the default arrangement.

[14:40](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=880s) [14:45](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=885s)

08 [16:43 ↗](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1003s)

### Give engineering a target and the PM a release decision

The complete workflow puts the domain-expert PM between production evidence and engineering action:

1. **Review production decisions.** Experts assess the AI's outputs and generate metrics and failure labels.
2. **Prioritize a failure mode.** The PM uses its contribution to customer-valued outcomes to decide what deserves attention.
3. **Set a measurable target.** Assign an engineer a particular failure dataset and a performance threshold. Lovejoy's illustrative target is to raise performance on that dataset from 0% or 10% to 50%; it is not an overall application accuracy target.
4. **Experiment against the dataset.** The engineer changes prompts, changes models or tries fine-tuning, using repeated evaluations to measure progress.
5. **Return the change and its impact.** Once the target is met, the engineer gives the PM the proposed changes and evaluation results.
6. **Decide whether to release.** The PM weighs those results alongside effects elsewhere in the product before approving production deployment.

The targeted dataset makes the engineering assignment concrete, but meeting its threshold does not settle the broader release decision.

This is the operational meaning of a self-improving domain-native application: live customer cases supply the context, expert reviews turn that context into measurements and proposed changes, and evaluations guide iteration under a domain-expert PM. More powerful models remain useful, but the ongoing work is to give the product a more nuanced understanding of the workflow in which its decisions will be used.

![Takeaways slide with five bullets about domain-native LLM applications, an adaptive domain intelligence engine, expert review, customer workflows, and a self-improving process; presenter inset overlaps the final bullet.](https://ai.engineer/api/talk-essay-media/5e257db00330c2d719c3d0e6aee8c6d0baae1382bbbc552ebea1d20da9ccf867)

Takeaways connect the last-mile problem with domain expertise, production data, and continuous improvement.

[16:43](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1003s) [16:49](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1009s)

### Resources

#### From the talk

- [KLAS Points of Light 2025: Anterior and HealthHelp](https://klasresearch.com/report/points-of-light-2025-case-study-25-removing-inefficiencies-during-prior-authorization-using-an-ai-enabled-clinical-reasoning-engine/3785) Article [6:10](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=370s) 2025-05-13
	Public summary of a prior-authorization collaboration involving Anterior and HealthHelp. Detailed findings require access.

#### Further reading

- [Own your vertical: A playbook for building a domain-native LLM application](https://chrislovejoy.me/llm-native-expert-system) Article 2025-05-13
	Lovejoy's companion page for the June 4, 2025 presentation, with recording and slide links.
- [Own your vertical — presentation slides](https://chrislovejoy.me/assets/pdfs/Domain-native%20LLM%20application.pdf) Slides
	The clinical example, domain-expert feedback workflow and customer-specific F1 improvement presented in the talk.
- [How to build a custom AI review dashboard](https://chrislovejoy.me/review-dashboard) Article 2025-07-18
	Practical guidance on presenting clinical context, reducing reviewer friction and collecting correctness judgments, failure labels and suggested improvements.

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=0s) [upbeat music] Hi, everybody.

[0:15](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=15s) So I'm Christopher Lovejoy. I'm a medical doctor turned AI engineer, and I'm gonna share a playbook for building a domain-native LLM application. Uh, so I spent about eight years, um, training and working as a medical doctor, and then I've spent the last seven years building AI systems that incorporate medical domain expertise.

[0:34](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=34s) Um, and I did that at a few different startups. So I worked at a, a health tech startup called Cera Care, um, doing tech-enabled home care. Uh, the startup recently hit 500 million ARR.

[0:44](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=44s) Um, worked at various other startups, and I currently work at Anterior. And Anterior is a New York-based clinician-led, uh, company. We provide clinical reasoning tools to automate and accelerate, uh, health insurance, um, and healthcare administration.

[1:01](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=61s) Uh, we serve about 50 million... We serve, uh, health insurance providers that cover about 50 million lives, uh, in the US, and we spend a lot of time thinking about what does it mean to build a domain-native LLM application, whether it's in healthcare, um, or otherwise.

[1:16](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=76s) And that's what I'm gonna talk about today. And in particular, our bet really is that when it comes to vertical AI applications, the system that you build for incorporating your domain insights is far more important than the sophistication of your models and your pipelines.

[1:30](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=90s) So the limitation these days is not, like, how powerful is your model and whether it can, uh, reason to the level that you need it to. It's more can your model understand the context, um, in that industry for that particular customer, uh, and perform, perform the reasoning that it needs to?

[1:46](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=106s) And the way that you enable that and the way that you, uh, kind of iterate quickly with your customers is by building the system around it, and there's various components to that, and that's what I'm gonna talk about.

[1:57](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=117s) So this is the kind of high-level schematic, and we're gonna go through each of these parts, um, throughout the talk. Uh, as you'll see, right in the middle there's the, the PM, um, and this is...

[2:07](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=127s) You know, in our experience, it makes sense for this to be a domain, um, expert, um, product manager. So in our context, it's clinical. Um, and I'm gonna go through, go through this in more detail shortly.

[2:17](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=137s) But first, I think it's worth taking a quick step back and asking, you know, why is it so hard to successfully apply large language models to specialized industries?

[2:26](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=146s) We think it's because of the last mile problem, and what I mean by the last mile problem is, is this problem that I, I kind of touched on just now around, uh, giving the model and your, your kind of AI system more generally context and understanding of the specific workflow for that customer, for that industry.

[2:42](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=162s) Um, and I'm gonna illustrate that with an example, um, from a clinical case that we've processed. Our AI Anterior is called Florence, and a [REDACTED:age] [REDACTED:gender] patient, uh, presented with right knee pain.

[2:59](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=179s) The doctor recommended a knee arthroscopy, and as part of deciding whether this treatment was appropriate, whether the doctor made a, an appropriate decision, Florence needs to answer various questions.

[3:09](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=189s) Uh, one of those questions is, is there documentation of unsuccessful conservative therapy for at least six weeks? Um, and, you know, on the surface of it, that might seem relatively simple.

[3:19](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=199s) I mean, I appreciate maybe not a lot of doctors in the room, so you might not know necessarily what conservative therapy is. But, um, actually, there's a lot of kind of, like, hidden complexity in answering a question like this.

[3:31](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=211s) So for example, you know, conservative therapy, um, typically what we mean by conservative therapy is when there's some kind of option for, uh, you know, a more aggressive treatment, maybe a surgical operation.

[3:42](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=222s) That's like the, the, you know, the surgical treatment, and then if you're deciding not to operate and you wanna try something conservative first, that's like the conservative therapy. So it might be, you know, do physiotherapy, uh, lose weight, um, do kind of, you know, non-invasive things that might, uh, help resolve the problem.

[3:58](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=238s) But actually, there's some amb-- there's still some ambiguity there because, uh, you know, in some cases, giving medication might be a conservative therapy. In some cases, that's actually the more aggressive treatment, and there's something else that's more conservative.

[4:08](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=248s) Um, so there's one layer of ambiguity there. Then when we talk about unsuccessful, um, well, what does unsuccessful mean? Let's say that somebody has, uh, some knee pain, they do some treatment, and their symptoms improve significantly, but they don't, like, fully resolve.

[4:22](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=262s) So is that successful? Do we need, like, a full resolution of symptoms, or is it just, like, a partial resolution is enough? If it's partial, like, at what point is that enough to be quantified as successful?

[4:32](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=272s) Um, so again, there's kind of complexity and nuance with, with how that's interpreted. And then finally, documentation for at least six weeks. Again, you know, documentation, are we saying that the medical record said they started physical therapy eight weeks ago, then it's never mentioned again?

[4:48](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=288s) We can therefore assume that they've been doing it for, for eight weeks? Uh, or do we need, like, explicit documentation that they started treatment, they did it for eight weeks, and, you know, it, it is completed?

[4:59](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=299s) Uh, where, where do, where do we kind of, like, draw the line there in terms of what we can infer?

[5:06](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=306s) Um, and yeah, just kind of coming, coming back to echo our point. So this is really our bet, that the system is more important. Uh, we believe that in every vertical industry, the, uh, you know, the team, the company that wins is the one that builds the best system for taking those domain insights and quickly translating them

[5:22](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=322s) into the pipeline, giving it that context, and, and iterating, um, to create those improvements.

[5:30](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=330s) Um, and we also, uh, you know, found... I guess, to talk to this counterpoint, the models, I mean, models obviously are important, um, and the, the progress in models makes it easier to have a good starting point, but that's only getting you up to a certain baseline.

[5:42](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=342s) And we found we kind of hit a saturation around, like, 95%, uh, level. So we invested a lot of time and effort in improving our pipelines. Um, obviously, 95% is still, still pretty reasonable, and this is at performing the, like, primary task that our, our AI system does, which is approving these care requests, um, in a health

[5:59](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=359s) insurance context. Um, so we're at 95%, and we then iterated based on this system, um, that I'm gonna walk through, and we've really got to, you know, kind of almost silly accuracy of, like, 99%.

[6:10](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=370s) Uh, we got this KLAS Points of, um, Light award a few weeks ago for this. Um, and really what we found here and what we observed is that the, the models reason very well.

[6:21](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=381s) They get to a great baseline. But if you're in an, in an industry where you really need to eke out that, like, final mile of performance, um, you need to be able to then kind of give the model, give the pipeline that, that context.

[6:33](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=393s) Uh, so how do we do that? Well, we call this our Adaptive Domain Intelligence Engine, and what this is performing is it's taking customer-specific domain insights, and it's converting them into performance improvements, um, and kind of building a system around that.

[6:49](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=409s) And there's broadly two main parts to this. The first part is the measurement side of things. So, you know, how is, how is our current pipeline doing? Um, and then the rest of this is the, uh, improvement side.

[7:01](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=421s) So I'm gonna talk first a bit about... more about measurement in, in more detail, and then, and then a bit about improvements. So measuring domain-specific import, uh, performance.

[7:10](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=430s) The first thing, um, and I think, you know, a lot of this is, is really just kind of back practice, best practice more generally. But, um, the first step is to define what is it that your users really care about as metrics.

[7:21](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=441s) So in a health context, obviously, I've been talking about medical necessity reviews. Um, this is our bread and butter. And there, the customers really care about false approvals. They want to minimize false approvals because a false approval where you've approved care means that, you know, a patient who didn't need the care might get given some care they

[7:36](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=456s) don't need. And obviously, from an insurance provider point of view, they're then paying for treatment that they don't necessarily want to pay for. Um, and often defining these metrics is like a collaboration between the domain experts in your company and the customers to kinda, like, really translate what are the metrics that you care about.

[7:50](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=470s) There might be, like, one or two, or, like, usually, there's a few metrics that matter most. So in a few other industries, like legal, when you're analyzing contracts, it might be that you really wanna minimize the number of, uh, missed critical terms when you're, when you're identifying these clauses in the contract.

[8:03](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=483s) For fraud detection, your top-line metric might be something like preventing, um, dollar loss from fraud. You know, education, it might be you wanna optimize for test score improvements. Um, I think it's, it's definitely a helpful exercise to push yourself to think of, like, really, if I'm optimizing for, like, one or two metrics, what is, like, the metric

[8:18](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=498s) that is most important? Um, and then what you can also do hand-in-hand with that, um, which is very helpful, uh, just going off the bottom there a little bit, but, uh, is designing a Failure-mode ontology.

[8:32](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=512s) And what I mean by this is taking the task that you're performing and identifying what are all the different ways in which my AI fails. And it might be at the level of, like, higher order categories.

[8:41](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=521s) So for example, here we've got medical record extraction, clinical reasoning, and rules interpretation. We found that for medical necessity review, these are the three broad categories, the three broad ways in which the AI can fail.

[8:51](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=531s) And then within those, there's various, like, different subtypes. Um, and this is an iterative process. There's, like, various techniques for doing this. Um, I think it, it's important here to bring in your domain experts.

[9:01](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=541s) I think one failure mode is that you have somebody kind of looking at your AI traces in isolation and coming up with these, um, who don't necessarily have the context on how things are, are working.

[9:09](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=549s) I think this is a, a step that's critical to have domain experts, uh, leading this process.

[9:15](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=555s) Um, but really, I think the, the big value add is when you do both of these at the same time, um, together. Because what this gives you, uh, and, and this is a, this is a dashboard that we've built internally.

[9:26](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=566s) I, I appreciate the text might be a little bit small. Um, but essentially, on the right-hand side, you have a patient's medical record. You also have the guidelines that are...

[9:33](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=573s) the record is being appraised against. On the left-hand side, you have the AI outputs. Um, so this is the decision that it's made, the reasoning behind its decision. And what we enable our domain experts to do here, enable our clinicians, is they can come in, they can mark whether it's correct or incorrect.

[9:48](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=588s) And if it's incorrect, then this box here is for, um, defining the failure mode. So from that ontology we just saw on the slide before, they can say, "This failed in this way."

[9:57](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=597s) And doing those at the same point and having your domain expert sit at that point doing both of these is, uh, super valuable because it then enables you to understand things like this.

[10:08](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=608s) So on the X-axis here, we have number of false approvals. That's the metric that we really care about in our context. And then we have the different failure modes on, on the, uh, Y-axis.

[10:16](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=616s) And obviously, that tells us that if we want to minimize our false approvals, and we want to, like, optimize for this, this top North, North Star metric that we care about, these are what we wanna address first, like, kind of in this order, um, which as a PM is then a useful piece of information to help you

[10:30](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=630s) prioritize, uh, the work that you want to do.

[10:35](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=635s) So that's the measure side of things. I'm now gonna go on to talk about the, um, the improvements,

[10:41](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=641s) um, and particularly with this domain-specific context. So

[10:48](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=648s) what that also gives you, this kind of failure mode labeling we talked about before, is you get these ready-made datasets that you can iterate against. And these datasets are super valuable because they're coming directly from production data, which means you know that they're representative of the kind of input data distribution that you're going to see, more so

[11:05](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=665s) than synthetic data would be. Uh, and you can now, you know, when you, you had those priorities on the previous slide, we saw which sort of failure modes were causing the most false approvals.

[11:14](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=674s) We can then pick that dataset of, you know, a hundred cases that came through prod in the last week that had this particular failure mode. You can give that to an engineer, an engineer can iterate against it, and you can keep on testing, "Okay, how is my performance against that particular failure mode right now?"

[11:29](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=689s) And that lets you do something like this, where on the X-axis here we have the pipeline version. On the Y-axis, we have the performance score. Um, by definition, on these floors, we're, we're starting very low for each of these, like, failure mode datasets.

[11:40](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=700s) But every time you increment your pipeline version, maybe you spent some time focusing on this particular failure mode, and, and you were able to get a big jump in performance.

[11:47](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=707s) Um, and then you can see the other ones also jumping up as well, um, on kind of subsequent releases. And you can also use this to then track that you're not regressing on any particular failure mode as well.

[11:56](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=716s) Um, so it's a useful, useful, uh, visualization to be able to make.

[12:02](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=722s) And you can then go one step further and actually bring your domain experts into the kind of improvements in the iteration itself. And what that looks like is creating this tooling that enables a domain expert, who's not necessarily technical, to come in.

[12:16](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=736s) They can then suggest changes to the application pipeline. They can also suggest new domain knowledge that's made available to the pipeline. And obviously, they're the best positioned to be making these kind of, um, you know, opinions of what sort of domain knowledge might be, might be relevant.

[12:30](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=750s) And then you have your pipeline in the middle that's ready to use those if it wants to. And on the right-hand side, you have those domain evals, which might be these failure set evals.

[12:37](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=757s) You might have more generic eval sets as well. And they can then tell you in a data-driven way, okay, given this domain knowledge suggestion from a domain expert, should that go live in the platform?

[12:47](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=767s) And now it's in production, and, and then, um, you know, it should be improving the performance for, for live customers. Um, and this whole loop can happen very quickly.

[12:54](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=774s) So for example, and I think actually on the next slide... Yeah, I'll just show, um, so this is the dashboard we saw before, but this is with this extra button, which is like a domain knowledge addition button.

[13:05](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=785s) And so again, we're keeping the same context. We have, uh, you know, a domain expert, a clinician coming in here. They're reviewing the case. They're saying, is it correct?

[13:12](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=792s) Is it incorrect? They're saying, what's the failure mode? And now they can say, "I think this domain knowledge would be helpful for the application's performance." And, uh, you know, it might be, I think in this case, I appreciate it might not be that easy to read, but, um, the model's kind of making some, some mistake related to

[13:28](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=808s) understanding suspicion of a condition because the patient, like, has the condition, and it says, oh, there's no suspicion of the condition. Um, but actually they, they have it. And like, there's, there's, like, you could give some information to the model for the medical context of how we interpret suspicious or suspicion as a word that would then influence

[13:44](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=824s) the answer. Um, or it could be that maybe the reasoning, uh, uses some kind of scoring system, and you realize actually the model doesn't have access to that scoring system.

[13:51](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=831s) You could, again, you could add that as domain knowledge, um, to continually build out what the, what the model can handle. And what that helps with... Yeah, in term- in terms of kind of the iteration speed from that, you can do that.

[14:04](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=844s) Maybe you wanna let your evals automatically let that go in, or maybe you want to, um, have some kind of human-in-the-loop, but it just means that you can have this very quick process.

[14:11](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=851s) This prod case comes through, you analyze it, you, um, by a, a, through a clinical lens, and then the same day, you've essentially fixed it because you've added the domain knowledge that should solve it.

[14:20](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=860s) You can prove that with the evals, and then it's live.

[14:26](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=866s) And what this means is that, you know, these domain expert reviews that are really kind of powering a lot of the insights you're getting here are giving you three main things.

[14:32](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=872s) They're giving you performance metrics, they're giving you these failure modes, and they're giving you these suggested improvements, um, all in one.

[14:40](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=880s) Yep.

[14:40](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=880s) Can you define domain expert? Like, what level are we talking about?

[14:45](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=885s) Yeah, good question. So the question is, um, how do you define a domain expert? Like what level of, of expertise do you need here? I think it really depends on the specific, like, workflow that you're doing, um, and what you're kind of optimizing for.

[14:55](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=895s) So in our context, if you're optimizing for clinical reasoning and the quality of the clinical reasoning, you therefore want somebody with, like, as much clinical experience, ideally a doctor.

[15:04](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=904s) Um, you know, ideally, they have relevant expertise in the specialty that you're dealing with. Uh, but it, but it kinda really depends on your use case. It might be that there's actually simpler things we also, um, can, can do, in which case, that level of expertise is not necessary, and you could have, you know, like a more

[15:19](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=919s) junior clinical person. But the, the idea being that it's either, like, a nurse or a doctor or, or somebody that has experience of doing this workflow in, in the real world.

[15:27](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=927s) Okay.

[15:27](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=927s) Does that make sense? Yeah, another question. Can you elaborate a little bit more on the tooling for the domain experts? Like, is this bespoke tooling or using, like, off-the-shelf?

[15:35](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=935s) Yeah, this is, this is bespoke tooling, and I think in general, my, my philosophy on this is that if you, if you're really placing a lot of weight on what you're kind of generating, and this feeds into your system in various other different ways in the kind of ways I'm describing, it probably makes most sense to do

[15:51](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=951s) this with bespoke tooling that you build yourself because it's, you wanna integrate it into the rest of your platform, and it, it's just generally gonna be, um, you know, easier to do that if you're, if you're kinda, like, doing everything yourself.

[16:00](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=960s) Yeah.

[16:01](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=961s) And then are, are these use... Like, are your domain experts users, or are you paying them to come in and eval or?

[16:08](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=968s) Yeah, great question. Um, I think it ca- it can be both. Um, we... Like, in our experience, typically we start with, we, we will hire some people in-house who will kind of come and do this for us to give us this initial data so that we can do that iteration.

[16:20](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=980s) I think there's definitely a world in which the customer themselves might also want to do validation of your AI, and they might actually do this kind of process themselves, in which case, this then becomes a customer-facing product for them to, to use as well.

[16:32](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=992s) Um, yeah. Uh, okay. So- I love the questions, but we're gonna reserve time for Chris to keep going. Yeah. Sounds good. And, and I'm just, um, this is the last couple slides now as well.

[16:43](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1003s) So putting everything together, uh, this is the overall flow. And

[16:49](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1009s) essentially, what this, what, what this can look like is, you know, you have your production a- application. It's generating these decisions, these AI outputs. You're having your domain experts review that, giving these performance insights.

[16:59](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1019s) That's things like the metrics, the failure modes. Uh, you then have your PM, your kind of domain expert PM, who sits in the middle. They then have this rich information on, okay, what should I prioritize based on the failure modes, based on the metrics?

[17:11](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1031s) They can then turn to an engineer and say, um, "I want you to fix this failure mode because I really care about it, and I want you to fix it up to this performance threshold."

[17:18](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1038s) So they can say, "Right now, you know, in production, we're getting 0% or 10% on this particular dataset. I want you to go away and work on this until you get to 50%."

[17:26](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1046s) And then the engineer can go and, um, you know, run different experiments, have different ideas of how they might improve this, changing prompting, changing models, doing fine-tuning, all this kind of thing.

[17:35](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1055s) They then have a very tight iteration loop because they have these ready-made failure mode datasets. They can run the eval. They can see the impact of those, um, evals, and then once they've kind of done that loop and they're, they're hitting the percentage that they need, they can then go and give that back to the, the PM

[17:48](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1068s) and say, "Hey, here are the changes I made. This is the impact." The PM can then, um, take that information and make some decision about going live. They can take the, those, uh, eval metrics.

[17:58](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1078s) They can look at the kind of wider context of what this change might impact elsewhere in the product, um, and then decide whether to go live, uh, with that in production.

[18:07](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1087s) So final takeaways just to wrap up. Um, you know, to build a domain-native LLM application, you need to solve the, the last mile problem. This isn't solved by just using more powerful models or more sophisticated pipelines.

[18:19](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1099s) Uh, you need what we call an adaptive domain intelligence engine. Domain experts can power this system by reviewing the AI outputs to generate metrics, to generate failure modes, and to generate suggested improvements.

[18:29](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1109s) And this is really powerful because it takes production data live from kind of inside your customer's context, and it uses that to give your LLM product the nuanced understanding of the customer workflows and continually iterate towards that and eke out the, the kind of final performance, um, performance level.

[18:43](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1123s) And the end result is you have this self-improving, data-driven process that can be managed by a domain expert PM sitting in the middle. Um, so thank you for your attention.

[18:53](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1133s) Um, uh, I... If you're interested in kind of vertical AI applications or, like, evals and AI product management more generally, I've written about that, um, at my website, chrislovejoy.me.

[19:03](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1143s) Uh, always interested to talk about this, so feel free to drop an email at [REDACTED:email_address]. And we're also hiring as well at the moment, so check out anterior.com/company for open roles.

[19:11](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1151s) Thank you. [upbeat music]
