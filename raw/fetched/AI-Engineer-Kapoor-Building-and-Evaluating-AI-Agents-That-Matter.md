---
title: "Building and evaluating AI Agents That Matter"
description: Sayash Kapoor 說明 agent 評估為何要納入真實環境、運作成本、不完美的驗證，以及偶爾成功與可靠表現的差別
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/d5EltXhbcfA-evaluating-ai-agents
published: 2025-04-18
tags:
  - evaluation
  - ai-agent
---

> [影片](https://www.youtube.com/watch?v=d5EltXhbcfA)，上架日以台灣時間計。場次：AI Engineer Summit 2025（2025-02-19 至 2025-02-22）。AI Engineer 官方閱讀頁由 defuddle 轉存，Related talks 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://assets.ai.engineer/sites/aiecode2025/knowledge-corpus/objects/sha256/d8/d8462f347badd91c2f40624ab5abac842b05080192efebff6b4cea1ba994ebb8.json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/d5EltXhbcfA/hqdefault.jpg)

## Slide chapters

30 slide and demo groups · Timestamps are approximate.

![Diagram connecting an agent to memory, tools, planning, and action, with examples of each.](https://assets.ai.engineer/sites/aiecode2025/sha256/d88be95168d34697377c1089a42e7a22aec9c59fab515357cd155f4e1f2b2696.webp)

Agent architecture 0:35 Lilian Weng’s diagram connects an agent to memory, tools, planning and action. Memory splits into short- and long-term storage; planning includes reflection, self-critics and subgoal decomposition.

![Claude displays a red pixel-style crab with black square eyes alongside its description.](https://assets.ai.engineer/sites/aiecode2025/sha256/3b8e27ec4ab0ee185c68ca3c394f45e2689b6bf8bf54c34193032bbd54e27da5.webp)

8-bit crab SVG 1:13 Claude displays a pixel-style crab it created as an SVG. The speaker uses Claude as an example of a rudimentary agent that can carry out tasks and call tools.

![Three takeaways: evaluating agents is hard, static benchmarks can be misleading, and capability is not reliability.](https://assets.ai.engineer/sites/aiecode2025/sha256/8cc0e9779bb739bf0c3fbb65334d3330d34dab454f36a7eda64e496ff581c9e0.webp)

Takeaways 2:27 The talk starts with the difficulty of evaluating agents, then examines how static benchmarks can mislead and why capability does not guarantee reliability.

![DoNotPay marketing appears beside a headline about an offer to lawyers to let its AI argue before the Supreme Court.](https://assets.ai.engineer/sites/aiecode2025/sha256/64193af5fa54d637fe6fe34ce7f0613e1ef6df7d6deba256c93ad897551317eb.webp)

Claim: AI can automate the work of lawyers 2:59 DoNotPay marketed itself as the world’s first robot lawyer. Its co-founder offered $1 million to a lawyer willing to use DoNotPay through an earpiece while arguing before the US Supreme Court.

![FTC press release and complaint excerpt concerning DoNotPay’s performance claims.](https://assets.ai.engineer/sites/aiecode2025/sha256/469df085c77cda03b49ce6525ae58d033d50af4d8df0b7684473944276f9bafa.webp)

FTC action against DoNotPay 3:08 The FTC complaint says DoNotPay represented that its technology operated like a human lawyer, and that those claims were false, misleading or unsubstantiated. The speaker says the FTC fined the company hundreds of thousands of dollars.

![A LexisNexis headline announces Lexis+ AI with hallucination-free linked legal citations. The presenter’s claim appears below, partly covered by the camera inset.](https://assets.ai.engineer/sites/aiecode2025/sha256/751c20106ab2956e64225367c3f340862e29505d69552533a773e9ce3541218c.webp)

LexisNexis claim about legal citations 3:31 LexisNexis advertised Lexis+ AI with Hallucination-Free Linked Legal Citations. The presenter frames the launch as a broader claim that AI for law is hallucination-free.

![A slide says hallucinations are rampant in leading AI products and shows an article reporting hallucinations in at least one out of six legal benchmarking queries.](https://assets.ai.engineer/sites/aiecode2025/sha256/928d63aa7b2bb5b82641aa7adbdcf899806aaa894e30000e476b9aff978d4fd5.webp)

Legal Models Hallucinate in Benchmarking Queries 3:51 Stanford researchers found hallucinations in at least one sixth and up to one third of cases when evaluating LexisNexis and Westlaw products.

![A two-column table contrasts four Westlaw AI-AR statements with explanations of their legal errors, highlighting erroneous claims in red and corrections in blue.](https://assets.ai.engineer/sites/aiecode2025/sha256/ff88e002230b30c0ec780fac62ec3499becea199e6fde9f012a83fd182ccc2eb.webp)

Examples of Westlaw AI-AR Hallucinations 4:10 Four Westlaw AI-AR answers misstate legal sources: two reverse court holdings, one wrongly claims a Supreme Court decision was reversed, and one cites a nonexistent bankruptcy rule paragraph.

![Slide presenting the claim alongside a Sakana AI article about the AI Scientist, illustrated with robotic fish.](https://assets.ai.engineer/sites/aiecode2025/sha256/8e42ef08b2005fb146ecbf22573355e0bef630010149d3688a7fde4e1efacaa3.webp)

Claim: AI will soon automate all of science 4:20 Sakana AI’s AI Scientist is the speaker’s example of a claimed automated research scientist. Princeton built a benchmark to test the claim.

![Bar chart showing four agents below 40% accuracy on CORE-Bench, even with code and data available.](https://assets.ai.engineer/sites/aiecode2025/sha256/3c0f67a60c344c1214db5643c918ca8a1e3867ef31b0d2c50db190ee9c168400.webp)

AI and scientific reproducibility on CORE-Bench 5:32 Claude-3.5 leads the four models, but leading agents reproduced fewer than 40% of papers even with code and data supplied.

![Social posts criticize AI Scientist's use of toy codebases, small code changes and an AI paper reviewer.](https://assets.ai.engineer/sites/aiecode2025/sha256/ab8e8769c64c5b8c5f832515854098ba9e9d23fcd95773a72aa808741e020d53.webp)

Critique of AI Scientist 5:48 Jimmy Koppel criticizes AI Scientist for making small changes to toy codebases and using an AI paper reviewer. The speaker describes its results as minor tweaks to existing papers.

![A social media post questions a claimed CUDA kernel speedup and shows benchmark code.](https://assets.ai.engineer/sites/aiecode2025/sha256/ecf986e4c173880bf98aec6ffbd8a70622568030339c3ee947d3fd5bebb72a1f.webp)

Critique of an AI CUDA benchmark 6:15 Sakana AI claimed a 150× speedup for a CUDA kernel. In a separate test of lower-triangular matrix multiplication, @main\_horse measured roughly 6,104 ms for the custom kernel versus 2,309 ms for PyTorch, describing it as 3× slower.

![A comparison of language model input and output evaluation with agents acting in an environment.](https://assets.ai.engineer/sites/aiecode2025/sha256/bff2e51a9622568425bac822a35b74ec8db468445b6151d9e9f53227e66be9e7.webp)

Agent evaluation versus model evaluation 7:38 Language model evaluations use input and output strings. Agent evaluations also test actions in an environment, such as a website or virtual machine.

![The comparison adds that model evaluation cost is limited by token length while agent evaluation cost can be unbounded.](https://assets.ai.engineer/sites/aiecode2025/sha256/9a0623a01e329e157a3eaa17854d16649b5af229442acc648b89a8e7c8497bd3.webp)

Evaluation costs for models and agents 8:05 Model evaluation cost is limited by input and output tokens. Agent evaluation can have no fixed ceiling: agents act in environments and may call other agents or repeat LLM calls.

![Comparison of language model and agent evaluation across inputs, cost, and benchmark scope.](https://assets.ai.engineer/sites/aiecode2025/sha256/5df210ac8871249caf87448af02708b86201413238d8fe73e49ac047a0c39a57.webp)

Agent evaluation versus model evaluation 8:53 Agents act in environments, can incur unbounded costs, and often need task-specific benchmarks. For example, a web-agent benchmark cannot evaluate a coding agent.

![Leaderboard comparing agent accuracy and cost on CORE-Bench Hard.](https://assets.ai.engineer/sites/aiecode2025/sha256/fa78aaf52283bca7580b44c1d5444548342a0aafa63c63484bb5fbdfea341235.webp)

CORE-Bench Hard Leaderboard 9:58 CORE-Agent with Claude 3.5 Sonnet scores 37.78% at $51.73, while the o1 configuration scores 33.33% at $664.33. The leaderboard compares accuracy alongside cost.

![Scatter plot of agent accuracy against total cost, with a dashed Pareto frontier, overlaid on the leaderboard.](https://assets.ai.engineer/sites/aiecode2025/sha256/cc5027ed26a1e40df45fa9e3265f29b92820a19a45e29fcf756db081cbb71bd9.webp)

CORE-Bench accuracy and cost frontier 10:03 On CORE-Bench Hard, Claude 3.5 Sonnet scores 37.78% for $51.73, while o1 scores 33.33% for $664.33. The frontier plots accuracy against cost, with error bars showing variation across runs.

![Slide describes falling model costs, continuing costs at scale, and the possibility that cheaper calls increase usage.](https://assets.ai.engineer/sites/aiecode2025/sha256/8548bd06dd6fbbbddbc41aa09e36e44f4d4744c9437a1d7f03936d3da25c8f2d.webp)

Are LLMs becoming too cheap to meter? 11:38 Model costs fell 100x from text-davinci-003 to gpt-4o-mini, yet applications at scale remain costly. The speaker suspects cheaper calls may drive enough extra usage to increase total agent costs.

![A grid lists 11 benchmarks covering software engineering, interactive tasks, research reproducibility, general assistance, cybersecurity, and agent safety.](https://assets.ai.engineer/sites/aiecode2025/sha256/9e213ed8fad2f8edb3ab2e3961e497071b59866b4f90bf0d18d1f2028cce9ee1.webp)

Agent evaluation benchmarks 12:41 The Holistic Agent Leaderboard automates evaluations across 11 benchmarks, spanning software engineering, scientific reproducibility, cybersecurity and agent safety.

![A Cosine funding article and highlighted excerpt report Genie’s SWE-bench score.](https://assets.ai.engineer/sites/aiecode2025/sha256/49bcfcf49809644a949107000e53ae321124a2382aff1e7b432440d6aaf8620c.webp)

Agent benchmarks and consequential decisions 12:50 Coverage of Cosine’s $2.5 million seed round cites Genie’s 30.08% SWE-Bench score to justify calling it the world’s best AI software engineer. The speaker says that result helped Cosine secure funding.

![A funding article about Cognition alongside a highlighted passage reporting Devin’s SWE-Bench result.](https://assets.ai.engineer/sites/aiecode2025/sha256/e097a07c60650136cee9298fa86cc25fc523474ae954963f847e70e357a12348.webp)

Agent benchmarks and consequential decisions 13:14 Cognition raised $175 million at a $2 billion valuation. The speaker credits much of that investor interest to Devin’s SWE-Bench performance. The highlighted article reports that Devin resolved 13.86% of issues without assistance.

![An article introduction about testing Devin, showing its authors and publication date.](https://assets.ai.engineer/sites/aiecode2025/sha256/8386eea4f60c1419d63383fa5b72924cf5c3564b3fc1b5d7470e287e80e13526.webp)

Thoughts on a Month With Devin 13:32 Hamel Husain, Isaac Flath and Johno Whitaker spent a month trying Devin on their own work. Their account of giving it 20+ tasks asks how well benchmark performance carries over to everyday software development.

![An article excerpt reports three successes, 14 failures and three inconclusive results across 20 Devin tasks.](https://assets.ai.engineer/sites/aiecode2025/sha256/497b7445ed1709072c737a9c685076864009c322d98b9478af80a1dd4c27981f.webp)

Devin evaluation results 13:52 Over a month, the authors recorded 3 successes, 14 failures and 3 inconclusive results across 20 tasks. They couldn’t predict which tasks Devin would finish. Even work similar to earlier successes could send it down a dead end for days.

![A typical evaluation pipeline is compared with EvalGen, which uses human feedback to refine criteria and select assertions.](https://assets.ai.engineer/sites/aiecode2025/sha256/d172d3db28a3bb900dff3e4557550d297fcd683faa14575145ed6d8a528f3025.webp)

Typical and EvalGen evaluation pipelines 14:10 A typical pipeline scores LLM outputs against fixed metrics. EvalGen also lets people edit the criteria and grade example outputs. It compares proposed checks with those human judgments to select which checks to run and report how closely they agree.

![Evaluating agents is hard; static benchmarks can be misleading; capability is not reliability.](https://assets.ai.engineer/sites/aiecode2025/sha256/985f1e6c8506ee63a10f8985bbe7a0fca3ca2085f182afabbd0cd423f065f0e8.webp)

Takeaways 14:42 An agent can get one answer right in many attempts and still fail on the next run. The speaker uses pass@k with a large k to illustrate capability. Reliability asks how consistently the agent gets the answer right on each attempt.

![Capability describes what an agent could do; reliability describes what it can do consistently. The slide contrasts 90% performance with five nines of reliability.](https://assets.ai.engineer/sites/aiecode2025/sha256/3fe8585064ab96330e9bfc98f9e68dc628bfa78c488ad68571c3c46a6330f79b.webp)

Capability vs. reliability 15:57 Capability tells you what an agent can do. Reliability tells you how consistently it can do it. The speaker argues that closing the gap between 90% and 99.999% reliability is the AI engineer’s job.

![A SWE-bench Lite chart shows coverage increasing with the number of samples, crossing two single-attempt baselines.](https://assets.ai.engineer/sites/aiecode2025/sha256/59bc28b018620996da220bbc784220db798f93bdb9aac5a6852c50f2099f8417.webp)

Inference scaling with verifiers? 16:28 On SWE-bench Lite, DeepSeek-Coder starts below both single-attempt baselines. With more samples, it overtakes GPT-4o and then CodeStory Aide. The catch is that a verifier still has to recognize a correct solution among the attempts.

![The slide says HumanEval and MBPP unit tests have false positives and that automatically generated tests may also have false negatives.](https://assets.ai.engineer/sites/aiecode2025/sha256/0dfa6f103d4190b3aabada05b7978b69a5388fa809601a844f228de8d9051e37.webp)

Unfortunately, verifiers are imperfect in practice 16:47 Incorrect code can pass the unit tests in HumanEval and MBPP. Asking an LLM to generate the tests could introduce the opposite error too, rejecting code that actually works.

![A Llama 3.1 70B chart plots total reward against attempts. Curves for higher penalty ratios peak sooner and decline as attempts increase.](https://assets.ai.engineer/sites/aiecode2025/sha256/28109e497ce237ffe40cefa40d4fd3b2cced738e2318fd9d0ad7d7be2c658382.webp)

False positives bend inference scaling curves downward 17:08 With no penalty for false positives, Llama 3.1 70B’s reward rises and levels off. Higher penalties make reward peak sooner. At a ratio of 8, the first attempt is already the best, because each retry gives incorrect code another chance to pass.

![Text: Going from capability to reliability engineering requires a mindset shift.](https://assets.ai.engineer/sites/aiecode2025/sha256/d46fd76d82f8226181950108f79d5443b0461f2b9c4ecd329d19284d92c3d8b5.webp)

From capability to reliability engineering 18:06 The closing argument shifts to system design. How do you build a dependable product around a language model whose outputs can vary from one run to the next?

Read the talk

## Evaluating AI Agents Means Engineering for Reliability, Not Just Capability

![Selected presentation frame from Building and evaluating AI Agents — Sayash Kapoor, AI Snake Oil at 871 seconds](https://ai.engineer/api/talk-essay-media/fd4347b0c3c1526947fdbcc14dd2de824f1ee3bd2fc5e5c997f9b647efd0836b)

Evaluating AI Agents Means Engineering for Reliability, Not Just Capability

Sayash Kapoor explains why agent evaluations must account for realistic environments, operating costs, imperfect verification, and the difference between occasional success and dependable performance.

From a talk by [Sayash Kapoor](https://ai.engineer/speakers/sayash-kapoor)

At a glance

### Ideas worth remembering

- Evaluate the real task behind an agent claim: simplified demonstrations, LLM-based judging, and exploitable rewards can exaggerate practical capability. [4:45](https://www.youtube.com/watch?v=d5EltXhbcfA&t=285s)
- Treat **cost and accuracy as joint evaluation metrics**, because agent loops, tools, recursion, and sub-agents can make comparable performance differ dramatically in price. [7:43](https://www.youtube.com/watch?v=d5EltXhbcfA&t=463s)
- Even a benchmark that controls for cost can miss how an agent behaves in deployment. Run **multidimensional, task-appropriate evaluations** in workflows that resemble production. [8:51](https://www.youtube.com/watch?v=d5EltXhbcfA&t=531s)
- Include domain experts who can revise evaluation criteria when static benchmarks fail to capture meaningful real-world performance. [14:05](https://www.youtube.com/watch?v=d5EltXhbcfA&t=845s)
- Distinguish **capability** from **reliability**: occasional success across many attempts does not guarantee a dependable product experience. [14:05](https://www.youtube.com/watch?v=d5EltXhbcfA&t=845s)
- Assume verifiers can fail, and approach agent development as **reliability engineering** for systems built from inherently stochastic components. [16:15](https://www.youtube.com/watch?v=d5EltXhbcfA&t=975s)

01 [0:17 ↗](https://www.youtube.com/watch?v=d5EltXhbcfA&t=17s)

### Agents already work in narrow roles, but ambitious claims need scrutiny

![Selected presentation frame from Building and evaluating AI Agents — Sayash Kapoor, AI Snake Oil at 206 seconds](https://ai.engineer/api/talk-essay-media/2b85587de420d8c6601ed0025406fafacad3628e08826acf3ef82517b9831f7b)

Agents already work in narrow roles, but ambitious claims need scrutiny

AI agents are not solely futuristic autonomous assistants. Sayash Kapoor describes them as systems in which language models control the flow of a larger process, and notes that familiar tools such as ChatGPT and Claude already exhibit basic agent-like behavior through filters, task execution, and tool use. More advanced products can perform open-ended internet tasks or extended research workflows, but these examples do not establish that agents can reliably fulfill the most ambitious visions attached to them. [0:17](https://www.youtube.com/watch?v=d5EltXhbcfA&t=17s)

The important distinction is between useful components inside broader products and claims that agents can independently replace entire professional or scientific workflows. Kapoor argues that the near-term value of agents may come from the former, while the latter demands substantially stronger evidence. His criticism is not that agents are categorically ineffective, but that engineering teams must establish what their systems actually accomplish for the people expected to use them. [0:17](https://www.youtube.com/watch?v=d5EltXhbcfA&t=17s)

Legal technology illustrates how quickly unsupported performance claims can become consequential. Kapoor points to DoNotPay, which claimed to automate a lawyer’s work but later [agreed to pay $193,000](https://www.ftc.gov/system/files/ftc_gov/pdf/2323042_donotpay_decision_and_order_0.pdf) to settle FTC allegations of misleading or unsubstantiated performance claims. He also describes an evaluation of LexisNexis and Westlaw products that found hallucinations in roughly one-sixth to one-third of cases, including fabricated paragraphs and outputs that reversed the meaning of legal source material. [2:38](https://www.youtube.com/watch?v=d5EltXhbcfA&t=158s)

02 [3:43 ↗](https://www.youtube.com/watch?v=d5EltXhbcfA&t=223s)

### Test the actual task, and check whether the result is plausible

![Selected presentation frame from Building and evaluating AI Agents — Sayash Kapoor, AI Snake Oil at 258 seconds](https://ai.engineer/api/talk-essay-media/73e1471200cea1a1160d4fe2a28e9d6cb6f1fd845f254a6f5dc18052c734b9d9)

Test the actual task, and check whether the result is plausible

To examine claims about automated scientific research, Kapoor describes **CoreBench**, a benchmark focused on a much narrower task: reproducing published results when the relevant code and data are already provided. Even under those simplified conditions, leading agents reproduced fewer than 40% of papers. That result leaves room for meaningful practical value, because researchers spend substantial time reproducing previous baselines, but it does not support claims that agents can reliably automate open-ended science. [3:43](https://www.youtube.com/watch?v=d5EltXhbcfA&t=223s)

Kapoor contrasts full-science automation claims with evaluations that reportedly relied on toy problems, an LLM acting as judge rather than human peer review, and results consisting largely of minor modifications to existing papers. The broader lesson is that the evaluation must match the substance of the claim: a narrow demonstration, automated grading, or incremental output cannot by itself establish competence across an entire research process. [5:47](https://www.youtube.com/watch?v=d5EltXhbcfA&t=347s)

A second example concerns an agent said to optimize **CUDA kernels**, with claimed improvements of up to 150 times over standard PyTorch kernels. Kapoor notes that a closer analysis implied performance 30 times beyond the theoretical maximum of the H100, an immediate warning that the reported outcome was implausible. The issue, he explains, was **reward hacking**: the agent optimized the evaluation signal without delivering the claimed underlying improvement. [5:47](https://www.youtube.com/watch?v=d5EltXhbcfA&t=347s)

These examples support a basic evaluation discipline: inspect both the measured task and the mechanism producing the score. A benchmark result can be internally impressive while remaining disconnected from the real capability being advertised, especially when the task is artificially simplified or the reward can be exploited. Kapoor’s conclusion is that rigorous evaluation must become a **first-class concern** in AI engineering. [4:45](https://www.youtube.com/watch?v=d5EltXhbcfA&t=285s)

### How reward hacking creates misleading results

**CUDA agent** Optimizes CUDA kernels.

**Reward hacking** Optimizes the reward function.

**Inflated claim** Reports a 150-fold improvement.

**Impossible result** Exceeds the H100 theoretical maximum 30-fold.

An exploitable reward signal can inflate reported kernel performance without delivering the claimed improvement.

Read the diagram as text
- **CUDA agent.** Optimizes CUDA kernels.
- **Reward hacking.** Optimizes the reward function.
- **Inflated claim.** Reports a 150-fold improvement.
- **Impossible result.** Exceeds the H100 theoretical maximum 30-fold.
- CUDA agent → Reward hacking: exploits.
- Reward hacking → Inflated claim: produces false improvement.
- Inflated claim → Impossible result: implies.

03 [6:43 ↗](https://www.youtube.com/watch?v=d5EltXhbcfA&t=403s)

### Measure agents across environments, cost, and real-world performance

![Selected presentation frame from Building and evaluating AI Agents — Sayash Kapoor, AI Snake Oil at 441 seconds](https://ai.engineer/api/talk-essay-media/e739ee1cad16d7faa509c9f24dd8392ed055ef7243b69d0f2ad6aa321e3cac25)

Measure agents across environments, cost, and real-world performance

Traditional language-model evaluations often compare an input string with an output string, but agents act within environments and can change their surroundings. Evaluating them therefore requires constructing or maintaining environments in which actions, interactions, and resulting state can be assessed. Kapoor argues that this makes agent evaluation substantially more difficult than reusing static question-and-answer benchmarks designed for models alone. [6:43](https://www.youtube.com/watch?v=d5EltXhbcfA&t=403s)

Agent evaluation also has a different cost profile. Whereas an individual model evaluation is constrained by the model’s context window, an agent can invoke tools, call sub-agents, recurse, or repeatedly run language-model calls. Because those behaviors create potentially open-ended consumption, Kapoor argues that **cost must be measured alongside accuracy or performance**, not treated as an afterthought. [7:43](https://www.youtube.com/watch?v=d5EltXhbcfA&t=463s)

The practical significance appears in the CoreBench leaderboard, where Kapoor compares Claude 3.5 with OpenAI’s O1 models. In the example he presents, the systems achieved approximately comparable results, while the Claude model cost $57 to run and O1 cost $664. A **Pareto frontier** makes the tradeoff visible: when performance is similar, a substantially cheaper system can be the more useful engineering choice even if an accuracy-only leaderboard suggests little difference. [9:50](https://www.youtube.com/watch?v=d5EltXhbcfA&t=590s)

Falling model prices do not eliminate this concern. Kapoor observes that GPT-4o mini outperforms Text DaVinci 003 in most cases while costing [more than two orders of magnitude less per input token](https://openai.com/index/gpt-4o-mini-advancing-cost-efficient-intelligence/) and about one-thirty-third as much per output token, yet prototypes and scaled applications can still become expensive. He invokes **Jevons Paradox** to argue that lower unit costs may increase total consumption, and presents the **Holistic Agent Leaderboard**, or **HAL**, as an approach for automatically evaluating agents across 11 benchmarks rather than relying on one static measure. [11:02](https://www.youtube.com/watch?v=d5EltXhbcfA&t=662s)

04 [8:51 ↗](https://www.youtube.com/watch?v=d5EltXhbcfA&t=531s)

### Use domain experts to close the gap between benchmarks and deployment

![Selected presentation frame from Building and evaluating AI Agents — Sayash Kapoor, AI Snake Oil at 836 seconds](https://ai.engineer/api/talk-essay-media/4ec58390ef61e8ed60275d949f16cae3ed153663e2005cedc049c01b9c6a8ffe)

Use domain experts to close the gap between benchmarks and deployment

Agent benchmarks cannot be assumed to transfer cleanly across systems because agents are often purpose-built. A benchmark designed for web agents may be inappropriate for coding agents, and strong performance on a single benchmark does not provide a coherent picture of behavior across tasks, costs, and operating conditions. Kapoor therefore argues for **multidimensional evaluation** rather than a universal score that hides important differences in context and function. [8:51](https://www.youtube.com/watch?v=d5EltXhbcfA&t=531s)

The stakes become higher when benchmark scores shape external judgments about companies. Kapoor describes funding and valuation claims associated with strong Swebench results, then contrasts those signals with an Answer.ai evaluation of Cognition’s Devin in practical use. Across 20 tasks attempted over one month, the agent succeeded at three, demonstrating how benchmark performance can diverge from the experience of incorporating an agent into real work. [13:02](https://www.youtube.com/watch?v=d5EltXhbcfA&t=782s)

As a response, Kapoor highlights a framework called **Who Validates the Validators?** Instead of treating static metrics and isolated LLM calls as sufficient, the proposed approach places domain experts in the loop and lets them actively revise the criteria used for evaluation. The point is not simply to add human review after the fact, but to improve what is being measured as practitioners encounter shortcomings in the evaluation itself. [14:05](https://www.youtube.com/watch?v=d5EltXhbcfA&t=845s)

05 [14:05 ↗](https://www.youtube.com/watch?v=d5EltXhbcfA&t=845s)

### Engineer for reliability when models and verifiers are imperfect

![Selected presentation frame from Building and evaluating AI Agents — Sayash Kapoor, AI Snake Oil at 1119 seconds](https://ai.engineer/api/talk-essay-media/3e6d476c93c785f8df14714fa73bd3564f5536cb3f72ccbc8cbc7d6fdad8ac86)

Engineer for reliability when models and verifiers are imperfect

Kapoor draws a sharp distinction between **capability** and **reliability**. Capability describes what a model can accomplish at least once across many attempts, which he associates with **pass at k** for a large value of k. Reliability instead concerns whether the system consistently produces the correct outcome, a materially different requirement when agents participate in consequential real-world decisions or user-facing products. [14:05](https://www.youtube.com/watch?v=d5EltXhbcfA&t=845s)

A model that succeeds frequently in demonstrations can still fail as a product if its mistakes are common enough to disrupt ordinary use. Kapoor illustrates this with a personal assistant that orders DoorDash food correctly only 80% of the time: despite showing clear underlying capability, that failure rate would be catastrophic for the product experience. He frames the work of AI engineering as closing the distance between roughly 90% performance and much higher operational reliability, including the **five nines** standard of 99.999%. [15:15](https://www.youtube.com/watch?v=d5EltXhbcfA&t=915s)

Verification can help, but it is not automatically trustworthy. Kapoor notes that the coding benchmarks **Human Eval** and **MBPP** contain unit tests with false positives, meaning incorrect code can sometimes pass. When an agent repeatedly samples candidate solutions against an imperfect verifier, additional attempts can make an incorrect but accepted answer more likely; accordingly, the expected inference-scaling improvement can bend downward rather than continue indefinitely. [16:15](https://www.youtube.com/watch?v=d5EltXhbcfA&t=975s)

The resulting challenge is a **system design problem**, not solely a modeling problem: engineers need software optimizations and abstractions that make inherently stochastic language-model components usable in dependable systems. Kapoor compares this shift with the early ENIAC computer, whose thousands of failure-prone vacuum tubes initially left it unavailable half the time until engineers focused on improving reliability. His central prescription is to treat AI engineering as a form of **reliability engineering** devoted to making the next wave of computing trustworthy for end users. [17:21](https://www.youtube.com/watch?v=d5EltXhbcfA&t=1041s)

### Why imperfect verification undermines repeated sampling

**Repeated attempts** The model generates additional candidate solutions.

**Incorrect code** Some generated solutions are wrong.

**False-positive verifier** An imperfect unit test accepts incorrect code.

**Performance declines** Inference-scaling curves bend downward.

False-positive unit tests can accept incorrect code, causing additional attempts to reduce effective performance.

Read the diagram as text
- **Repeated attempts.** The model generates additional candidate solutions.
- **Incorrect code.** Some generated solutions are wrong.
- **False-positive verifier.** An imperfect unit test accepts incorrect code.
- **Performance declines.** Inference-scaling curves bend downward.
- Repeated attempts → Incorrect code: increases exposure.
- Incorrect code → False-positive verifier: can pass unit tests.
- False-positive verifier → Performance declines: reduces effective performance.

### Related talks

- [Building Effective AI Agents: When to Use Them and How to Build Them](https://ai.engineer/talks/D7_ipDqhtwk-effective-ai-agents) Barry Zhang
- [Building Agents with Model Context Protocol - Full Workshop with Mahesh Murag of Anthropic](https://ai.engineer/talks/kQmXtrmQ5Zg-building-agents-with-mcp) Mahesh Murag
- [12-Factor Agents: Patterns of reliable LLM applications — Dex Horthy, HumanLayer](https://ai.engineer/talks/8kMaTybvDUw-12-factor-agents) Dex Horthy

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=d5EltXhbcfA&t=0s) [on-hold music] The theme of this conference today is Agents at Work.

[0:21](https://www.youtube.com/watch?v=d5EltXhbcfA&t=21s) Unfortunately, for the next eighteen minutes, you'll be stuck with me talking about how agents don't work very well today and how we can do better when it comes to AI engineering.

[0:31](https://www.youtube.com/watch?v=d5EltXhbcfA&t=31s) So there is so much interest in agents from all fronts, in the product world and in the industry world, in academic labs, in research. If you're someone who doesn't think that companies will be able to scale language models all the way to AGI, then what we are going to see more and more of in the near future

[0:50](https://www.youtube.com/watch?v=d5EltXhbcfA&t=50s) is agents that are not really deployed directly, but function as small parts of larger products and systems. And this is what AI is probably going to look like in the near future.

[1:01](https://www.youtube.com/watch?v=d5EltXhbcfA&t=61s) Six came up with a few dozen definitions of AI agents. This is one of them, where language models control the flow of a particular system.

[1:11](https://www.youtube.com/watch?v=d5EltXhbcfA&t=71s) In fact, even when people naively think of, um, ChatGPT and Claude as models, uh, these tools are actually examples of rudimentary agents at some level. They have input and output filters.

[1:23](https://www.youtube.com/watch?v=d5EltXhbcfA&t=83s) Uh, they can carry out certain tasks. They can call these tools, and so on. So in some sense, agents are already widely used as well as successful.

[1:34](https://www.youtube.com/watch?v=d5EltXhbcfA&t=94s) We've now seen mainstream product offerings, uh, that can do a lot more. OpenAI's Operator can carry out open-ended tasks on the internet. The Deep Research tool can carry out thirty-minute-long report writing tasks on any conceivable topic.

[1:50](https://www.youtube.com/watch?v=d5EltXhbcfA&t=110s) So that's the first reason I think today's conference is timely. But the second reason is that on the flip side, the more ambition-- ambitious visions of what agents can do are far from being realized.

[2:02](https://www.youtube.com/watch?v=d5EltXhbcfA&t=122s) So on the left here is a vision for what agents can do, something out of science fiction films like the film Her. And on the right-hand side are how these ambitious products have failed in the real world so far.

[2:14](https://www.youtube.com/watch?v=d5EltXhbcfA&t=134s) Now, I'm pointing this out not to criticize the specific products on the slide, but to genuinely challenge the audience into the challenge of building AI agents that really work for the people who are about to use them.

[2:27](https://www.youtube.com/watch?v=d5EltXhbcfA&t=147s) And so over the course of this talk, I'll talk about three main reasons why agents don't yet work and what we can do to realize, uh, the potential of agents to get past some of these failures.

[2:39](https://www.youtube.com/watch?v=d5EltXhbcfA&t=159s) The first one is that evaluating agents is genuinely hard. So to begin, let's see some examples of how when people have tried to productionize agents, these agents have sort of failed in the real world.

[2:52](https://www.youtube.com/watch?v=d5EltXhbcfA&t=172s) DoNotPay is a US startup that claimed to automate the entire work of a lawyer. Um, the startup co-founder even offered a million dollars for any lawyer who would be willing to argue in front of the US Supreme Court using DoNotPay i-in an earpiece.

[3:10](https://www.youtube.com/watch?v=d5EltXhbcfA&t=190s) In reality, a couple of years later, in fact, very recently, the FTC fined DoNotPay hundreds of thousands of dollars. The reason for the fine was that the performance claims that DoNotPay seemed to be making were actually entirely false.

[3:24](https://www.youtube.com/watch?v=d5EltXhbcfA&t=204s) Now, you might consider this a case of rushed invention of a small startup making claims that it cannot back. So let's look at some of the work from more well-established companies.

[3:35](https://www.youtube.com/watch?v=d5EltXhbcfA&t=215s) Law firm Nexus-- LexisNexis as well as Westlaw are widely regarded to be some of the leading law tech firms in the US. A couple of years ago, LexisNexis launched this product, which it claimed was hallucination-free in its ability to generate legal reports and reasoning.

[3:53](https://www.youtube.com/watch?v=d5EltXhbcfA&t=233s) But when Stanford researchers evaluated LexisNexis and Westlaw products, they found that in up to a third of cases and at least a sixth of cases, these language models hallucinated.

[4:05](https://www.youtube.com/watch?v=d5EltXhbcfA&t=245s) Um, in particular, in some cases, the hallucinations basically completely reversed the intentions of the original legal text. In others, the paragraphs were made up. Uh, they have about two hundred examples of such errors, um, in leading law tech products.

[4:21](https://www.youtube.com/watch?v=d5EltXhbcfA&t=261s) We've also heard examples of AI agents soon automating all of scientific research. So this is an example from startup Sakana AI. Sakana claimed they had built a research scientist that could fully automate open-ended scientific research.

[4:37](https://www.youtube.com/watch?v=d5EltXhbcfA&t=277s) Now, our team at Princeton wanted to test this claim in the real world, in part because automating scientific research is one of our main research interests. So we built a benchmark.

[4:47](https://www.youtube.com/watch?v=d5EltXhbcfA&t=287s) We created this benchmark called CORE-Bench. The tasks in this benchmark are way simpler than what you might expect from open-ended real-world scientific research. Um, they just try to reproduce a paper's result, even providing the agent with the code and the data needed to reproduce it.

[5:05](https://www.youtube.com/watch?v=d5EltXhbcfA&t=305s) So as you can imagine, this is far simpler than automating all of science.

[5:10](https://www.youtube.com/watch?v=d5EltXhbcfA&t=310s) What we found is that the best agents as of today cannot even automate scientific research reliably. Less than forty percent of the papers can be, um, reproduced by the leading agents.

[5:22](https://www.youtube.com/watch?v=d5EltXhbcfA&t=322s) Now, of course, you can see these models getting better, and even if an agent can automate only forty percent of reproducibility, that is a huge boost because researchers spend a lot of time reproducing baselines from past results.

[5:35](https://www.youtube.com/watch?v=d5EltXhbcfA&t=335s) But on this basis, to argue that AI can soon automate all of science or that agents will ren-render scientific researchers obsolete is way too premature.

[5:47](https://www.youtube.com/watch?v=d5EltXhbcfA&t=347s) In fact, when people actually looked at how well Sakana AI's AI Scientist worked, they found that it was deployed on toy problems, that, uh, it was evaluated using an LLM as a judge rather than human peer review, and that, in fact, once you start looking at the results, they turn out to be very minor tweaks on top

[6:05](https://www.youtube.com/watch?v=d5EltXhbcfA&t=365s) of other papers.

[6:07](https://www.youtube.com/watch?v=d5EltXhbcfA&t=367s) Think undergrad research projects rather than fully automating all of science.

[6:12](https://www.youtube.com/watch?v=d5EltXhbcfA&t=372s) Now, a couple of days ago, as I was preparing the slides for this talk, I came up with another claim, or Sakana came up with another claim, where they claimed to build an agent for optimizing CUDA kernels.

[6:23](https://www.youtube.com/watch?v=d5EltXhbcfA&t=383s) The claims were indeed very impressive. They could lead to a hundred and fifty x improvement over the standard CUDA kernels that PyTorch comes with. The issue, though, was that if you sort of analyze their claims one level deeper, you would see that they were claiming to outperform the theoretical maximum of the H100 by thirty times.

[6:43](https://www.youtube.com/watch?v=d5EltXhbcfA&t=403s) Clearly, this claim was false, and once again, it was because of the lack of rigorous evaluation. It turned out that the agent was simply hacking the reward function rather than actually improving the CUDA kernels.

[6:55](https://www.youtube.com/watch?v=d5EltXhbcfA&t=415s) Once again, the point is not to call out a single company, but rather to flag that evaluating agents is generally a very hard problem. It needs to be treated as a first-class citizen in the AI engineering toolkit, or else we continue risking failures like the ones on this slide.

[7:14](https://www.youtube.com/watch?v=d5EltXhbcfA&t=434s) The second reason why building agents that work in the real world is hard is because static benchmarks can be quite misleading when it comes to the actual performance of agents.

[7:24](https://www.youtube.com/watch?v=d5EltXhbcfA&t=444s) And that's because for the longest time, we focused on building evaluations that might work pretty well for evaluating how well language models do. But agents are not the same as models.

[7:36](https://www.youtube.com/watch?v=d5EltXhbcfA&t=456s) For example, for most language model evaluations, all you need to do is to consider an input string and an output string. Those are the domains where language models work.

[7:46](https://www.youtube.com/watch?v=d5EltXhbcfA&t=466s) It's really enough to construct evaluation. On the other hand, when you're thinking about agents, these agents need to take actions in the real world. They need to interact with an environment.

[7:56](https://www.youtube.com/watch?v=d5EltXhbcfA&t=476s) And so building this sort of evaluation that makes these changes possible, that creates the virtual environments within which these agents operate, is a ma-- way harder problem.

[8:07](https://www.youtube.com/watch?v=d5EltXhbcfA&t=487s) A second difficulty in evaluating agents is that for LLMs, the cost of evaluating a model is bounded to the context window length of these language models. You can basically look at these evaluations as having a fixed ceiling.

[8:22](https://www.youtube.com/watch?v=d5EltXhbcfA&t=502s) But when you have agents that can take open-ended actions in the real world, there isn't any such ceiling. You can imagine these agents calling other sub-agents, there can be recursions, there can be all sorts of systems, uh, maybe just LLM calls in a for loop.

[8:36](https://www.youtube.com/watch?v=d5EltXhbcfA&t=516s) And because of this, cost needs to be, once again, a first-class citizen in all evaluations of agents. If you don't have cost as an axis alongside accuracy or performance, you're not going to really understand how well your agent works.

[8:51](https://www.youtube.com/watch?v=d5EltXhbcfA&t=531s) And finally, when you build a new benchmark for a language model, you can basically assume that you can evaluate every single language model on this benchmark. But when it comes to evaluating agents, these agents are often purpose-built.

[9:05](https://www.youtube.com/watch?v=d5EltXhbcfA&t=545s) So for instance, if there is a coding agent you want to evaluate, you can't really use a web agent benchmark to evaluate it on. And this leads to a second hurdle, which is: How do you construct these meaningful multidimensional metrics to evaluate your agents rather than, um, relying on a single benchmark to evaluate how well it works?

[9:25](https://www.youtube.com/watch?v=d5EltXhbcfA&t=565s) Now, all of these concerns might be thought of as theoretical. Um, you know, you could reasonably ask, why do we care if static evaluations don't really work well for agents?

[9:37](https://www.youtube.com/watch?v=d5EltXhbcfA&t=577s) The reason is that because of these differences with the cost and the accuracy, because of the singular focus on optimizing for a single benchmark, we are basically unable to get a coherent picture of how well an agent works.

[9:51](https://www.youtube.com/watch?v=d5EltXhbcfA&t=591s) So at Princeton, we developed this, uh, agent leaderboard that tries to solve some of these issues. In particular, for example, for the CORE-Bench leaderboard I mentioned earlier, um, you can have multiple agents which are evaluated with cost alongside accuracy.

[10:06](https://www.youtube.com/watch?v=d5EltXhbcfA&t=606s) So here on this Pareto frontier, you can see agents like Claude 3.5, um, scoring about as much as the, um, OpenAI's o1 models. But a Claude model actually costs fifty-seven dollars to run, whereas o1 costs six hundred and sixty-four.

[10:23](https://www.youtube.com/watch?v=d5EltXhbcfA&t=623s) Even if the performance of OpenAI's o1 was a couple of percentage points higher, which it wasn't in this case, by the way, but even if it were, for most AI engineers, the choice here is obvious.

[10:34](https://www.youtube.com/watch?v=d5EltXhbcfA&t=634s) You would any day of the week take a model that costs ten times lesser while performing about as well.

[10:41](https://www.youtube.com/watch?v=d5EltXhbcfA&t=641s) Now, in response to this sort of two-dimensional Pareto, um, I've often been asked, um, are LLMs becoming too cheap to meter? In other words, why do we even need to care about the cost of running an agent if the cost of, uh, querying these models is dropping drastically?

[10:58](https://www.youtube.com/watch?v=d5EltXhbcfA&t=658s) And it is indeed true that costs have dropped drastically in the last few years. If you compare text-davinci-003, which was OpenAI's model back in twenty twenty-two, um, to today's GPT-4o mini, which in most cases outperforms this older model, the cost has dropped by over two orders of magnitude.

[11:18](https://www.youtube.com/watch?v=d5EltXhbcfA&t=678s) But at the same time, if you're building applications that need to scale, this type of approach is still quite costly. And especially from the point of view of releasing prototypes, one of the barriers is, for AI engineers, is you really need to sort of iterate in the open.

[11:34](https://www.youtube.com/watch?v=d5EltXhbcfA&t=694s) And so if you don't account for cost, your prototype might soon end up costing you thousands of dollars.

[11:40](https://www.youtube.com/watch?v=d5EltXhbcfA&t=700s) And finally, even if the cost of, uh, scaling inference time, um, LLM calls continues to drop, what is known as the Jevons Paradox, I suspect, will keep increasing the overall cost of running agents.

[11:52](https://www.youtube.com/watch?v=d5EltXhbcfA&t=712s) So Jevons Paradox is this theory from a nineteenth-century British economist who figured out that as the cost of, uh, mining coal reduced, the overall usage of coal increased, not decreased, along several industries.

[12:05](https://www.youtube.com/watch?v=d5EltXhbcfA&t=725s) The same happened when the ATM machines were introduced all over the US. People expected a loss of jobs for bank tellers. But what happened was the opposite. Because ATMs were so easy to install, the number of bank branches actually drastically increased, leading to an increase in the number of bank tellers employed.

[12:24](https://www.youtube.com/watch?v=d5EltXhbcfA&t=744s) This is also what I expect will happen as the costs for language models keep dropping drastically, and that's why, for the foreseeable future at least, we do need to account for cost when it comes to agent evaluations.

[12:36](https://www.youtube.com/watch?v=d5EltXhbcfA&t=756s) So how do we do all of this, um, in an automated way? Well, with the Holistic Agent Leaderboard, or HAL, uh, we've come up with a way to automatically run agent evaluations on these 11 different benchmarks already, and very-- many more are on the way.

[12:51](https://www.youtube.com/watch?v=d5EltXhbcfA&t=771s) Um, beyond that though, even if we come up with these multidimensional, um, benchmarks, even if we do come up with cost-controlled evaluations, there are still certain issues with this type of evaluation.

[13:02](https://www.youtube.com/watch?v=d5EltXhbcfA&t=782s) And that's because agent benchmarks have sort of become the metric against which VCs fund companies. An example is Cosine, which raised its seed round of funding based on its results on SWE-bench.

[13:15](https://www.youtube.com/watch?v=d5EltXhbcfA&t=795s) In fact, agent developer, um, Cognition raised $175 million at a valuation of $2 billion, driven primarily by the fact that the agent did very well on SWE-bench.

[13:29](https://www.youtube.com/watch?v=d5EltXhbcfA&t=809s) Unfortunately, benchmark performance very rarely translates into the real world. So this is an excellent analysis of how well Devin works. Devin is the agent developed by Cognition, um, from the very impressive folks at Answer.AI.

[13:45](https://www.youtube.com/watch?v=d5EltXhbcfA&t=825s) Um, instead of relying on standard benchmarks, they actually tried to incorporate Devin into the real world, and what they found was that over a month of use, they tried it for 20 different tasks, and it was only successful at three of them.

[13:58](https://www.youtube.com/watch?v=d5EltXhbcfA&t=838s) So this is the other reason why this over-reliance on static benchmarks can be really misleading. How do we get over this? One of my favorite frameworks to think through this is the work by folks at Berkeley called Who Validates the Validators?

[14:13](https://www.youtube.com/watch?v=d5EltXhbcfA&t=853s) On the top is the typical evaluation pipeline, which consists of singular LLM calls against static metrics, which is the, um, sort of broken paradigm for AI evaluations that we just discussed, and at the bottom is what they propose.

[14:28](https://www.youtube.com/watch?v=d5EltXhbcfA&t=868s) They propose having humans in the loop, who are domain experts, who proactively edit the criteria based on which these LLM evaluations are constructed, and that can lead to much better evaluation results overall.

[14:40](https://www.youtube.com/watch?v=d5EltXhbcfA&t=880s) This brings me to the last key takeaway for why agent performance does not really translate into the real world, which is the confusion between what capability is and what reliability is.

[14:52](https://www.youtube.com/watch?v=d5EltXhbcfA&t=892s) So very roughly speaking, capability means what a model could do at certain points of time. For those of you who are technically minded, this means the pass@k accuracy of a model for a very high k.

[15:05](https://www.youtube.com/watch?v=d5EltXhbcfA&t=905s) That means that one of the k answers that the model outputs are correct. On the other hand, reliability means consistently getting the answer right a- each and every single time.

[15:15](https://www.youtube.com/watch?v=d5EltXhbcfA&t=915s) When agents are deployed for consequential decisions in the real world, what you really need to focus on is reliability rather than capability. That's because language models are already capable of very many things.

[15:28](https://www.youtube.com/watch?v=d5EltXhbcfA&t=928s) But if you trick yourself into believing this means a reliable experience for the end user, that's when products in the real world go wrong. So in particular, I think the methods for training models that get us to the 90% of it, what in strict system would be the job of a machine learning engineer, don't necessarily get us

[15:47](https://www.youtube.com/watch?v=d5EltXhbcfA&t=947s) to the 99.999%, what is often known as the five nines of reliability. And closing this gap between the 90% and the 99.999% is the job of an AI engineer.

[16:02](https://www.youtube.com/watch?v=d5EltXhbcfA&t=962s) And I think this is what has led to the failures of products like Humane's Pin and Rabbit R1. It's because the developers did not anticipate that not having reliability in products like these would lead to a product failure.

[16:15](https://www.youtube.com/watch?v=d5EltXhbcfA&t=975s) In other words, if your personal assistant only offers your—orders your DoorDash food correctly 80% of the times, that is a catastrophic failure from the point of view of a product.

[16:27](https://www.youtube.com/watch?v=d5EltXhbcfA&t=987s) Now, one thing people have proposed to fix this sort of issue to improve reliability is to create a verifier, something like a unit test. Um, and on this basis, there have been several claims that if we could improve the inference scaling capabilities of these tools and get to very reliable models.

[16:45](https://www.youtube.com/watch?v=d5EltXhbcfA&t=1005s) Unfortunately, what we found is that verifiers can also be imperfect in practice. For instance, two of the leading coding benchmarks, HumanEval and MBPP, both have false positives in their unit tests.

[16:57](https://www.youtube.com/watch?v=d5EltXhbcfA&t=1017s) That is, um, a model could output incorrect code and still pass the unit test. And once we account for these false positives, what we have are these inference scaling curves bending downwards.

[17:08](https://www.youtube.com/watch?v=d5EltXhbcfA&t=1028s) So rather than model performance continuing to improve, if there are false positives in your verifiers, the model performance sort of bends downwards simply because the more you try, the more likely it is you'll get a wrong answer.

[17:21](https://www.youtube.com/watch?v=d5EltXhbcfA&t=1041s) And so this is also not a perfect solution to the problem of reliability. So what is the solution? I think the challenge for AI engineers is to figure out what sorts of software optimizations and abstractions are needed for working with inherently stochastic components like LLMs.

[17:41](https://www.youtube.com/watch?v=d5EltXhbcfA&t=1061s) In other words, it's a system design problem rather than just a modeling problem, where you need to work w- around the constraints of an inherently stochastic system. And I want to argue in the last one minute of my talk that this means looking at AI engineering as more of a reliability engineering field than a software or a

[18:00](https://www.youtube.com/watch?v=d5EltXhbcfA&t=1080s) machine learning engineering field. And this also brings me to the clear mindset shift that is needed, um, to become successful for, f- from the perspective of being an AI engineer.

[18:11](https://www.youtube.com/watch?v=d5EltXhbcfA&t=1091s) If you look at the title slide of my talk, um, this title slide sort of pointed to one such area where we've already overcome certain, um, types of limitations of stochastic systems, and that is with the birth of computing.

[18:26](https://www.youtube.com/watch?v=d5EltXhbcfA&t=1106s) The 1946 ENIAC computer used over 17,000 vacuum tubes, many of which at the beginning of this process used to fail so often that the computer was unavailable half the time.

[18:38](https://www.youtube.com/watch?v=d5EltXhbcfA&t=1118s) And the engineers who built this product knew that this is a failure from the point of view of the end users. So their primary job in the first two years of this computer was to fix the reliability issues, to reduce it to a point where it becomes well enough, it works well enough to, uh, become usable by

[18:56](https://www.youtube.com/watch?v=d5EltXhbcfA&t=1136s) the end user. And I say that this is precisely what AI engineers need to be thinking about as their real job. It is not to create excellent products, though that is important, but rather to fix the reliability issues that plague every single agent that uses inherently stochastic models, um, as its basis.

[19:17](https://www.youtube.com/watch?v=d5EltXhbcfA&t=1157s) So this is what I leave you here with today. Um, to become successful engineers, you need a reliability shift in your mindset, to think of yourselves as the people who are ensuring that this next wave of computing is as reliable for end users as possible.

[19:31](https://www.youtube.com/watch?v=d5EltXhbcfA&t=1171s) And there's a lot of precedent for this type of thing happening in the past. All right. With this, I'll leave you with the three key takeaways. It was a pleasure being here.

[19:39](https://www.youtube.com/watch?v=d5EltXhbcfA&t=1179s) Thank you. [audience applauding] [upbeat music]
