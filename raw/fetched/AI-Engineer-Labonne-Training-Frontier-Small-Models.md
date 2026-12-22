---
title: "Everything I Learned Training Frontier Small Models"
description: Liquid AI 的 Maxime Labonne 說明記憶體、延遲與窄任務如何改變小模型的做法，從 embedding 預算到抑制重複迴圈的訓練
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/fLUtUkqYHnQ-everything-i-learned-training-frontier-small
published: 2026-04-29
tags:
  - model-training
---

> [影片](https://www.youtube.com/watch?v=fLUtUkqYHnQ)，上架日以台灣時間計。場次：AI Engineer Europe 2026（2026-04-08 至 2026-04-10）。AI Engineer 官方閱讀頁由 defuddle 轉存，Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=everything-i-learned-training-frontier-small-models&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/fLUtUkqYHnQ/hqdefault.jpg)

## Slide chapters

26 slide and demo groups · Timestamps are approximate.

![AI Engineer Europe logo in white on a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/24e440bf5dfd4ecccd4fffdc9ef9243be07fff10b16e87c6b80fbc594828e3ea.webp)

AI Engineer Europe 0:00 AI Engineer Europe opens the recording.

![Presenting sponsor Google DeepMind in white on a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/e0a2733394b9e76d5cbcc292edcb1e7d0d4305725368334cfa74aa4dc6f38f30.webp)

Presenting sponsor: Google DeepMind 0:05 Google DeepMind is the presenting sponsor.

![Braintrust, WorkOS and OpenAI logos under the heading Platinum Sponsors.](https://assets.ai.engineer/sites/aiecode2025/sha256/6716387cf631390cba3a8db41e8c23f1c008f88567c9389ef6612448c1777a2f.webp)

Platinum sponsors 0:10 Braintrust, WorkOS and OpenAI are platinum sponsors.

![Scatter plot comparing total and active parameters for text, vision and audio models.](https://assets.ai.engineer/sites/aiecode2025/sha256/115ceade7a0078ac2d72c1784054fa6b3b291b8ec764f3fed1ed591c46942073.webp)

Liquid AI model sizes 0:51 Liquid’s text, vision and audio models range from 350M to 24B total parameters. The 8B and 24B models use substantially fewer active parameters than their totals.

![Three cards describe edge models as memory-bound, task-specific and latency sensitive, with under 3B parameters and sub-100ms responses.](https://assets.ai.engineer/sites/aiecode2025/sha256/1efc3606d3402fb46dfb0c4d18130259258717c5790b13c1be45d3834c4447c5.webp)

Characteristics of edge model deployment 0:59 Hardware constraints on phones and cars keep edge models small. The slide pairs fewer than 3B parameters with task-specific use and sub-100ms responses.

![Three cards describe edge models as memory bound, task specific, and latency sensitive, with sub-100ms responses.](https://assets.ai.engineer/sites/aiecode2025/sha256/f5b07ee4839f369be00da0ef3fcdb9b546cd4d7963f71045306aea490a2d97f6.webp)

Characteristics of edge model deployment 1:48 Hardware limits give edge models low knowledge capacity. They focus on specific tasks and can adapt to new data, while latency-sensitive uses call for sub-100ms responses.

![Three cards describe memory, task specificity, and latency; the latency card says fast prefill is a requirement.](https://assets.ai.engineer/sites/aiecode2025/sha256/ed349f9078cb13e2baedae89e4014eeaed7b5ae1c4676ec1075a5c4293be08f1.webp)

Edge model deployment and fast prefill 2:00 Edge models have limited knowledge capacity, can be adapted to specific tasks, and need fast prefill for latency-sensitive deployment.

![Side-by-side layer diagrams compare Gemma 3 270M and Qwen3.5-0.8B.](https://assets.ai.engineer/sites/aiecode2025/sha256/5ed506c37abcf76dc9038beec1b659276f7b31ed21bcd01a5e69f8841b91a7e5.webp)

Gemma 3 and Qwen 3.5 architectures 2:32 Both models use hybrid attention: Gemma combines sliding-window attention with GQA, while Qwen combines gated DeltaNet with gated attention. Their diagrams show 18 and 24 layers, respectively.

![Gemma and Qwen diagrams show embedding shares of 63% and 29%, effective sizes of 100M and 600M, and a distillation annotation.](https://assets.ai.engineer/sites/aiecode2025/sha256/7bf39eaec23d6894af112236981da376a6e51b9d681a4e14779ec7acbc242ab3.webp)

Embedding parameters and effective model size 3:19 Embeddings account for 63% of Gemma’s parameters and 29% of Qwen’s, leaving effective sizes of 100M and 600M. The speaker attributes the large embeddings to distillation from teachers with large vocabularies.

![The 16-layer architecture diagram labels the effective size as 287M and embeddings as 19% of model parameters.](https://assets.ai.engineer/sites/aiecode2025/sha256/851285f4c63d31b54b1c4da6a9575091c3bf53973af83c79cc309f05b7f7e76f.webp)

LFM2.5-350M architecture and effective size 4:19 LFM2.5-350M uses a 16-layer hybrid architecture with a 3:1 mix of short convolutions and GQA. Embeddings account for 19% of model parameters; the slide puts its effective size at 287M.

![The LFM2.5 architecture is linked to profiling on Ryzen HX 370 and Galaxy S24 Ultra devices and to inference metrics.](https://assets.ai.engineer/sites/aiecode2025/sha256/bf5a5460f81a761c461b1a39e10808991f3ed0ae9a95c504fc0735cab78e6281.webp)

On-device profiling 4:27 The team profiled LFM2.5-350M on Ryzen HX 370 and Galaxy S24 Ultra hardware, using inference metrics to guide architecture and operator choices.

![The LFM2.5 architecture points to a diagram of a gated short convolution block with linear and Conv1D layers.](https://assets.ai.engineer/sites/aiecode2025/sha256/d0b75a9596068dd9625edbc23cd94983fcd2060fc7983a7ad8c0a65a9cddb765.webp)

Gated short convolution block 4:53 LFM2.5-350M uses a 3:1 ShortConv/GQA mix across 16 layers. The gated block splits a linear projection into B, x and C paths around a Conv1D layer; the speaker says short convolutions are fast.

![A decode cost chart compares ShortConv with sliding window attention, GDN, GLA and GQA; ShortConv has the lowest displayed ratio.](https://assets.ai.engineer/sites/aiecode2025/sha256/d164326ee4a0e8763ec175502c4ced026e893b9b6e6758494d8d000c01244529.webp)

Operator cost ratios on M4 Max CPU 5:00 LFM2.5-350M uses a 3:1 ShortConv/GQA mix across 16 layers. On the M4 Max CPU decode chart, ShortConv has the lowest cost ratio among the operators compared.

![Bar charts compare prefill speed, decode speed, and memory use for five models on AMD Ryzen and Snapdragon CPUs.](https://assets.ai.engineer/sites/aiecode2025/sha256/b0cc2a0c1c099026523e0a5ccc4c77c94a1e942dcfe1144306162a52689ac07b.webp)

CPU inference metrics 5:27 LFM2.5-350M leads prefill and decode on both CPUs, with memory use near the low end. The 4-bit llama.cpp comparison uses a 2K-token input; the models differ in size.

![Line chart compares model output throughput across concurrency levels; LFM2.5-350M has the highest plotted throughput.](https://assets.ai.engineer/sites/aiecode2025/sha256/63d035110015b246d8caff59fab6bfd7f6bbfe6e18615cf56f300438d7b0e344.webp)

GPU inference speed vs. concurrency 5:55 With SGLang, LFM2.5-350M leads the plotted models as concurrency rises, reaching just over 40K output tokens per second at concurrency 4096. The test uses 1024 input and 256 output tokens.

![A pipeline shows pre- and mid-training on 28 trillion tokens followed by supervised fine-tuning, preference alignment, and reinforcement learning.](https://assets.ai.engineer/sites/aiecode2025/sha256/731b7a974415d123b7830982da0e22a4d8cd179ce94127b005dfd829158e667c.webp)

LFM2.5 training recipe 6:09 LFM2.5 uses 28T tokens in pre- and mid-training, then moves through supervised fine-tuning, preference alignment, and reinforcement learning to produce instruction-following responses and thinking traces.

![Three plots compare optimal tokens per parameter, parameter count, and token count against training FLOPs, marking Chinchilla and LFM2.5.](https://assets.ai.engineer/sites/aiecode2025/sha256/acbb57e9b1ff5f0c871d46981e1fb555a3983145f6dc7de62ee62f48cf41c745.webp)

Pre-training a 350M model on 28T tokens 6:30 Roberts et al.’s test-time scaling curves favor more tokens per parameter than Chinchilla as training compute grows. The speaker says LFM2.5-350M’s 28T tokens still fall short of their predicted optimum.

![Six bar charts compare LFM2.5-350M with four other small models across knowledge, instruction-following, data-extraction, and tool-use benchmarks.](https://assets.ai.engineer/sites/aiecode2025/sha256/c63df0acd3da3905d769deb3bbd6e08f3605f4206080be8f4a814f4bbfbe1945.webp)

More pre-training works at the smallest scale 7:30 LFM2.5-350M leads the five-model comparison across six benchmarks covering knowledge, instruction following, data extraction, and tool use.

![A post-training pipeline from supervised fine-tuning through preference alignment to reinforcement learning, with feedback about cold-start SFT data.](https://assets.ai.engineer/sites/aiecode2025/sha256/7e572efde5f3d3272d91529d33dd92252816521097518871d935b206a57860df.webp)

Post-training small vs. big models 9:17 Small models use the same stages: task-specific SFT, preference alignment and narrow-task RL. When RL struggles, the speaker suggests adding similar cold-start examples to the SFT mix and trying again.

![A recipe response repeats an ingredient, illustrating doom looping associated with small models, reasoning traces and complex tasks.](https://assets.ai.engineer/sites/aiecode2025/sha256/470c17654acd855c81820645d5281132002b0d9723308d8d397011aefa5970e1.webp)

New problem: doom looping 10:40 A recipe repeats “1 cup coconut milk” to illustrate doom looping. The speaker flags small models, reasoning and complex tasks as conditions where repetition is especially problematic.

![Prompts feed sampled and zero-temperature policy outputs to an LLM jury, which selects chosen and rejected answers for heuristic filtering.](https://assets.ai.engineer/sites/aiecode2025/sha256/5475c2b8e9b766abe5ddea6df2354638f247e52ca8088d0c2570ac534807a905.webp)

On-policy data generation for DPO 11:34 The policy model generates five sampled responses and one at temperature zero. An LLM jury selects chosen and rejected answers, which then pass through heuristic filtering.

![A response to 2 + 2 has its final answer extracted and compared with the ground truth of 4, yielding a correct result.](https://assets.ai.engineer/sites/aiecode2025/sha256/791c66f53bb26fe0a39a61a1ef8d07c4ec3eb8cab23ce2e054fa3476941b6635.webp)

Reinforcement learning and repetition penalty 12:55 The final answer is extracted and checked against ground truth for a verifiable reward. A response without a final answer receives no positive reward; training also adds an n-gram repetition penalty.

![Bar chart for LFM2.5-1.2B-Thinking showing doom loop ratios of 15.74% after midtraining, 14.98% after SFT, 4.32% after DPO, and 0.36% after RL.](https://assets.ai.engineer/sites/aiecode2025/sha256/85f84b3138736d954be8996e036651af5433191e24a23c1f5ce442930598265e.webp)

Doom loop ratio (%) 14:24 Across benchmarks, LFM2.5-1.2B-Thinking’s doom loop ratio barely changes after SFT, then falls from 15.74% after midtraining to 4.32% after DPO and 0.36% after RL.

![Diagram connecting terminal, search, OpenClaw and RLM environments with reference and policy models, rewards, group computation and a loss.](https://assets.ai.engineer/sites/aiecode2025/sha256/44a509f310fef13462f53b93c24b9b8f61db111b2871a05f25a885482e88c026.webp)

Agentic Reinforcement Learning 15:28 The diagram routes policy outputs through environments and group reward computation to update the policy. The speaker proposes web search to help small models compensate for limited knowledge capacity.

![Takeaways: edge models have unique challenges, agentic tools offer opportunities, and the team is working on LFM3.](https://assets.ai.engineer/sites/aiecode2025/sha256/80995be74d84e847ca4b454ab386ddc65e86c944b10be0ceebce39e5f9c9a221.webp)

Takeaways 17:07 Edge models pose distinct research and production challenges. The speaker says they often perform well with agentic tools, a pairing he considers underexplored. He invites the audience to help build LFM3.

![Thank-you slide with the speaker's social profiles.](https://assets.ai.engineer/sites/aiecode2025/sha256/78d434e21fa2f7ba415485e884c60aaade7d8c26fe00ba69a15596b109e43281.webp)

Thank you 17:48 The speaker closes with his X and LinkedIn profiles. The audience Q&A opens with a question about how to choose between small and large models in everyday workflows.

Read the talk

## Everything I Learned Training Frontier Small Models

Memory limits, latency, and narrow tasks change how small models should be built—from embedding budgets and device profiling to preference training that suppresses repetitive loops.

From a talk by [Maxime Labonne](https://ai.engineer/speakers/maxime-labonne)

Before you start: Familiarity with language-model parameters, token generation, and the distinction between pre-training and fine-tuning will help.

At a glance

### Ideas worth remembering

- When a small model struggles to learn a task during reinforcement learning, it may need examples of that task earlier in supervised fine-tuning.
- For preference training, a temperature-zero answer can expose repetition loops that more diverse samples avoid. Liquid ranked it alongside five sampled answers and used the best and worst as the preferred and rejected examples.

01 [0:15 ↗](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=15s)

### What fits on a phone or in a car?

What should a model retain—and what should it do exceptionally well—when it has to run on a phone or inside a car? Maxime Labonne approaches that problem as Liquid AI’s head of pre-training. The models he describes span 350 million to 24 billion parameters, with text, vision, and audio variants available on Hugging Face. At the time of the talk, Liquid had recently released a 450M vision-language model and updated its 350M text model.

On-device deployment imposes three connected constraints:

- **Memory:** The available hardware limits model size, which in turn limits how much knowledge the model can store.
- **Task specificity:** Limited capacity makes specialization valuable. Summarization or tool use can be a better target than general-purpose conversation.
- **Latency:** Interactive workloads need fast inference and enough throughput to keep the application responsive.

**Small models are not simply scaled-down large models.** Their architecture and training must allocate a limited budget toward the capabilities the deployment actually needs.

![Three cards describe low knowledge capacity, easy training and adaptation to new data, and fast prefill requirements. Below, the slide states that edge models are not just scaled-down versions of bigger models.](https://ai.engineer/api/talk-essay-media/6799fa467a7f2fa8f570dc94570976b75611747772f6b695cbd93dc7a083ff43)

Edge models: memory bound, task-specific, and latency sensitive.

[0:15](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=15s) [0:26](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=26s)

02 [2:28 ↗](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=148s)

### Where the parameter budget goes

The smallest members of larger model families already use hybrid architectures. **[Gemma 3 270M](https://developers.googleblog.com/introducing-gemma-3-270m/)** combines sliding-window attention with grouped-query attention, or **GQA**. **[Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B)** combines gated DeltaNet with gated attention. But Labonne’s first concern is not their sequence-processing blocks: it is the share of the model occupied by embeddings.

Labonne reports that embeddings account for 63% of Gemma 3 270M’s parameters and 29% of Qwen3.5-0.8B’s parameters. He calls the remaining budget the model’s effective parameters: the blocks available for reasoning and knowledge processing beyond the embedding layer. Embeddings still perform useful work, including representing a broad vocabulary; the design question is whether that vocabulary deserves so much of a tiny model’s memory footprint.

Labonne attributes these large embedding allocations to distillation from teachers with large vocabularies. Carrying that vocabulary into the student preserves a substantial embedding matrix even as the rest of the network shrinks. His proposed opportunity is to allocate more of the same memory footprint to the non-embedding network rather than inherit every architectural proportion from the teacher.

[2:28](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=148s) [2:38](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=158s)

03 [3:59 ↗](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=239s)

### Choose operators on the target hardware

**LFM2** also uses a hybrid architecture, combining short convolutions with GQA. Labonne reports an embedding share of about 19% for the LFM2 configuration shown. That leaves more of its parameter budget for the rest of the network. The team selected the architecture by implementing candidate operators on two target devices and profiling their actual performance.

The resulting **gated short-convolution block** was particularly attractive for latency. In the presented operator comparison, short convolutions cost less than sliding-window attention, gated DeltaNet, gated linear attention, and GQA. The important design step is to measure the operators where they will run: an appealing theoretical architecture is not enough if its kernels are expensive on the deployment hardware.

The CPU comparison covers an AMD Ryzen AI Max+ 395 and a Samsung Galaxy S25 Ultra; the slide labels the phone platform Qualcomm Snapdragon Gen4. It compares prefill, decode, and memory using `llama.cpp`, 4-bit quantization, and 2K input tokens. Labonne reports faster inference and lower memory use for LFM2, while explicitly noting that the compared models differ in size. These are deployment comparisons, not a controlled isolation of architecture at equal parameter counts.

![CPU inference metrics slide with grouped bars for AMD Ryzen AI Max+ 395 and Qualcomm Snapdragon Gen4, comparing models using llama.cpp, 4-bit quantization, and 2K input tokens.](https://ai.engineer/api/talk-essay-media/401d9cb2985c68b74399bdf5e0ef49b6edaa801372bab345584ac2c887bfb78a)

CPU inference comparisons for prefill, decode, and memory.

The GPU comparison extends the argument to serving: Labonne reports strong aggregate throughput even at high concurrency. The companion measurements use an H100 SXM5 with BF16 and SGLang 0.5.9, 1,024 input tokens, up to 256 output tokens, and sustained concurrent requests. This measures serving throughput, which is distinct from the latency of one request.

[3:59](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=239s) [4:16](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=256s)

04 [6:07 ↗](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=367s)

### A 350M model trained on 28 trillion tokens

The **LFM2.5** recipe uses familiar stages: pre- and mid-training, supervised fine-tuning, preference alignment, and reinforcement learning. The surprising choice is the training budget. Liquid trained **[LFM2.5-350M](https://huggingface.co/LiquidAI/LFM2.5-350M)**, a 350-million-parameter model, on 28 trillion tokens. That is a training-token count, not a claim of 28 trillion distinct tokens.

That budget can look excessive through the lens of [Chinchilla’s compute-optimal training study](https://arxiv.org/abs/2203.15556). But a fixed training-compute optimum is not a ceiling on useful training. Labonne reports that performance continues to improve as the number of pre-training tokens grows. He connects that observation to Roberts and colleagues’ [Test-Time Scaling Makes Overtraining Compute-Optimal](https://arxiv.org/abs/2604.01411), which considers training and inference together, including inference sampling.

In Labonne’s application of those newer scaling laws, even 28 trillion tokens falls short of the proposed optimum for the 350M model. The practical implication is that more pre-training can remain valuable at very small scales. Small models also cost less to train than substantially larger ones, making continued training an accessible way to improve a model whose deployment size must remain fixed.

The next comparison is between the post-trained **LFM2-350M** and LFM2.5-350M, so it does not isolate the effect of additional pre-training. Labonne reports improvements across several capability categories:

| Capability | Evaluation |
| --- | --- |
| Knowledge | GPQA Diamond |
| Instruction following | IFBench |
| Data extraction | CaseReportBench |
| Tool use | BFCL, tau2-bench |

For this model, the explicit priorities are data extraction and tool use. Leading code or mathematics performance is less important than being reliably useful at the tasks people will actually assign to a 350M model. **Choose capabilities instead of aiming for average performance everywhere.**

[6:07](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=367s) [6:12](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=372s)

05 [8:31 ↗](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=511s)

### Adapt the stages to limited capacity

Small and large models can share the same post-training stages without using those stages in the same way. For **supervised fine-tuning**, Labonne recommends a narrow target. Taking an available model and fine-tuning it to call one particular function is an excellent fit: the narrower the task can be made, the more directly the training can develop the required behavior.

For **preference alignment**, Liquid uses an on-policy, length-normalized form of direct preference optimization, or **DPO**. Labonne values this stage for broad improvements in response quality: the model’s answers improve in ways that are not captured solely by benchmark scores.

**Reinforcement learning** is effective even at very small scales in Labonne’s experience, but its learning signal can be narrow. Using many environments and tasks helps the model generalize. Small models are also sensitive to their cold start: the SFT mixture should contain examples resembling the tasks the model will later face during RL.

When an RL task fails to train well, the remedy may begin before RL:

1. Check whether the SFT mixture contains similar tasks and examples.
2. Consider whether the task is too complex for the model’s current capabilities.
3. Add appropriate cold-start examples and repeat supervised fine-tuning.
4. Retry RL and check whether learning improves.

Poor RL progress is useful feedback about the earlier training mixture, not merely a reason to keep running the same optimization longer.

[8:31](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=511s) [8:43](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=523s)

06 [10:41 ↗](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=641s)

### Make repetitive failures into rejected answers

A **doom loop** occurs when a model repeats a sequence of words indefinitely instead of completing its answer. The recipe response shown in the talk shows that this is not confined to mathematical reasoning. Still, three risk factors compound: a tiny model, reasoning mode, and a task that is too difficult. A small reasoning model tackling very hard mathematics is especially exposed.

Liquid’s first intervention happens during preference alignment, beginning with on-policy data generation. The policy model—the model being trained—generates its own candidate answers, allowing the training data to expose its particular failures:

1. Start with roughly one million prompt samples.
2. Generate five rollouts per prompt using temperature sampling. Diversity increases the chance that at least one answer avoids looping.
3. Generate one additional rollout at temperature zero, which the team expects to expose looping more readily.
4. Send all six responses to an LLM jury for scoring.
5. Select the highest-scoring response as `chosen` and the lowest-scoring response as `rejected`.

The goal is for a looping response to become the rejected side of a preference pair. The flowchart also includes heuristic filtering after selection, although the talk does not specify those filters.

![Flowchart routes prompts through policy models at positive and zero temperature, then through an LLM jury to chosen and rejected answers and heuristic filtering.](https://ai.engineer/api/talk-essay-media/5c6e1e0ab714d2c3924e0c1a1c7d19f7df0d495ecd7668559dae7e770a246e4a)

On-policy data generation for DPO.

The selection step can be expressed directly in Python. It consumes scored rollouts; generation and jury scoring happen before this function. A tied best and worst score provides no preference signal, so the function returns no pair:

python

```python
from collections.abc import Sequence

def select_preference_pair(
    prompt: str,
    scored_rollouts: Sequence[tuple[str, float]],
) -> dict[str, str] | None:
    if len(scored_rollouts) != 6:
        raise ValueError("Expected five sampled rollouts and one greedy rollout")

    rejected, worst_score = min(scored_rollouts, key=lambda item: item[1])
    chosen, best_score = max(scored_rollouts, key=lambda item: item[1])

    if best_score == worst_score:
        return None

    return {"prompt": prompt, "chosen": chosen, "rejected": rejected}
```

This selection does not itself detect repetition. It depends on the jury assigning worse scores to the failed answers so that preference training receives the intended signal.

[10:41](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=641s) [10:57](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=657s)

07 [12:46 ↗](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=766s)

### Reward completion, penalize repetition

Preference training teaches the model to favor better responses over its own looping failures. The second intervention uses **reinforcement learning with verifiable rewards**, supplemented by an **n-gram repetition penalty**. For a mathematics task, the reward process tries to extract the final answer. A rollout that never produces a final answer cannot receive a positive correctness reward. That already creates pressure against endless repetition.

The repetition penalty adds a direct cost for repeated sequences, while temperature sampling keeps RL rollouts diverse. Together, these mechanisms address both the training signal and the supply of candidate responses: loops are less attractive to optimize toward, and the model has more opportunities to produce a successful alternative.

For **[LFM2.5-1.2B-Thinking](https://www.liquid.ai/blog/lfm2-5-1-2b-thinking-on-device-reasoning-under-1gb)** on difficult tasks across multiple benchmarks, Labonne reports a doom-loop rate of approximately 15–16% after mid-training. SFT barely changes the rate, despite having no doom-loop examples in its training data. DPO substantially reduces looping, and subsequent RL makes it almost nonexistent in his reported evaluation. The talk does not specify the full prompt set, decoding settings, output limits, or loop detector, so those stage comparisons should be read within that evaluation.

Labonne also reports a doom-loop rate above 50% for Qwen3.5-0.8B in reasoning mode under difficult-task use. He points to online complaints as well; a matching controlled comparison is not established here. His broader response is to optimize the architecture and the entire training stack for edge models, including failure modes that become more severe when capacity is small.

[12:46](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=766s) [13:05](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=785s)

08 [15:28 ↗](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=928s)

### Move knowledge and context into tools

Agentic reinforcement learning offers another way to work within a small model’s capacity. Memory limits restrict stored knowledge; in Labonne’s account, that makes unsupported answers more likely. Web search changes the task from recalling every fact to finding the information needed for an answer. A tiny model can retrieve knowledge instead of relying entirely on what its parameters retain.

From his experience, small models can perform well on agentic tasks. The critical capability is then reasoning well enough to use tools reliably: deciding what to look up, interpreting the result, and continuing the task. Long context presents a related opportunity. A [recursive language-model environment](https://arxiv.org/abs/2512.24601) can let the model use Python to work with an input outside its immediate context, rather than requiring it to process everything directly in one pass. Labonne presents this as a route around weak long-context capabilities, not as a measured Liquid implementation in this talk.

This makes edge-model design interesting both scientifically and in production: limitations can be addressed through the surrounding system as well as through the weights. Labonne sees small-model agentic workloads as underexplored, with large models not necessarily the best fit for every deployment. At the time of the talk, Liquid was developing **LFM3** and testing further architectural and training ideas.

[15:28](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=928s) [15:40](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=940s)

09 [17:59 ↗](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1079s)

### When to deploy locally—and what distillation may miss

The first audience question asks how to choose between small and large models in a workflow. Labonne identifies three reasons to use a local small model:

- **Offline operation:** A car cannot always depend on a reliable internet connection.
- **Latency:** Local inference can be attractive when response time is central to the workload.
- **Privacy:** Finance, healthcare, and other regulated settings can favor keeping processing on the device.

When the questioner clarifies that they mean his personal workflow, Labonne distinguishes making these models from using them: he builds them for other people and does not necessarily use them in his own workflow.

The final question returns to doom loops. Could a larger model first learn to avoid looping through RL, then pass that behavior to a smaller model through distillation—saving the student from repeating the anti-loop training stages? Labonne says experiments are needed. He suspects distillation alone would not completely solve the problem because it can resemble SFT, the stage that barely reduced looping in his earlier example.

He leaves room for the distillation formulation to matter, but offers no tested recipe. His expectation is that additional training batches would still be needed to prevent recurrence. A capable teacher may supply useful behavior; the small student still needs to be evaluated and trained against its own failures.

[17:59](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1079s) [18:07](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1087s)

### Resources

#### From the talk

- [LFM2.5-350M model and usage examples](https://huggingface.co/LiquidAI/LFM2.5-350M) Repository [6:28](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=388s)
	Model weights, architecture details, inference examples and tool-calling formats for Liquid's 350M text model.
- [Test-Time Scaling Makes Overtraining Compute-Optimal](https://arxiv.org/abs/2604.01411) Paper [6:56](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=416s) 2026-04-01
	Roberts and colleagues jointly optimize model size, training tokens and inference sampling under an end-to-end compute budget.
- [Training Compute-Optimal Large Language Models](https://arxiv.org/abs/2203.15556) Paper [7:11](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=431s)
	The original Chinchilla study of model size and training-data allocation under a fixed training-compute budget.
- [Qwen3.5-0.8B model card](https://huggingface.co/Qwen/Qwen3.5-0.8B) Repository [2:28](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=148s)
	Architecture, model weights, thinking-mode benchmarks and deployment instructions for Qwen3.5-0.8B.

#### Further reading

- [LFM2.5-350M release and benchmarks](https://www.liquid.ai/blog/lfm2-5-350m-no-size-left-behind) Article 2026-03-31
	Training-token budget, task benchmarks and deployment measurements for LFM2.5-350M.
- [Google's introduction to Gemma 3 270M](https://developers.googleblog.com/introducing-gemma-3-270m/) Article
	Explains Gemma 3 270M's embedding budget and intended use in specialized, locally deployed applications.
- [LFM2.5-1.2B-Thinking release](https://www.liquid.ai/blog/lfm2-5-1-2b-thinking-on-device-reasoning-under-1gb) Article 2026-01-20
	Liquid's reasoning-model release describes its training approach and benchmark results.
- [Recursive Language Models](https://arxiv.org/abs/2512.24601) Paper
	Research on processing long inputs through an external environment and recursive model calls.

#### Updates since the talk

- [Antidoom: Final Token Preference Optimization](https://www.liquid.ai/blog/antidoom) Article 2026-07-07
	A July 2026 follow-up introduces a targeted training method for reducing repetitive loops in reasoning models.

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=0s) [upbeat music] Hi everyone.

[0:15](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=15s) My name is Maxime Labonne. Uh, in this presentation, I want to talk about the lessons I've learned, uh, pre-training small models. Um, so for context, I work at Liquid AI as head of pre-training.

[0:26](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=26s) At Liquid, we mostly focus on edge models for on-device deployment. And as you can see here, we have models from three fifty million parameters to, uh, twenty-four billion parameters.

[0:38](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=38s) So this is very, very small. And, um, yesterday we released our new VLM, uh, four, uh, fifty M and, uh, the week before we released the new version of the, uh, three fifty M model for text.

[0:51](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=51s) Um, so this is what we do. We work across text, uh, vision and audio and, uh, yeah, the models are available on Hugging Face if you want to try them out.

[1:01](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=61s) Um, in this presentation I want to talk about what separates small models and big models, and there are three main characteristics I want to talk about. So first of all, uh, the small models, they are memory-bound, um, because the hardware is, is what it is, right?

[1:17](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=77s) On a phone, in a car, et cetera. Uh, we can't really use super big models, uh, which is why we try to keep the, the size quite small. And because of that, we have low knowledge capacity compared to bigger models.

[1:29](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=89s) Uh, then the models are task specific, which is great because if you have a small knowledge capacity, you can at least focus on one thing very well. And so that means that they are usually not general purpose chatbots like ChatGPT.

[1:42](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=102s) They are a lot more narrow in terms of focus, and they can do something like summarization and tool use very, very well. Uh, so that's the second aspect. Uh, and the final one is that it's very latency sensitive, and that means that you need to have very, very fast, uh, throughput.

[2:00](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=120s) So all these characteristics are very important and we'll see in this presentation how they play with each other and how we can do better. Um, but the main lesson I want you to retain from this presentation is that small models are not just scaled-down versions of bigger models.

[2:14](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=134s) They also have their unique challenges, and we will see about how we do it, um, in this presentation. The first thing I want to talk about is the model architecture because there's a lot of interesting things that we can do here for edge models.

[2:28](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=148s) Um, I want to first talk about, uh, Gemma 3 two hundred seventy M and Qwen 3.5 zero point 8B. So these models are the smallest version of their respective family.

[2:38](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=158s) And you can see that both of them, they adopt a hybrid architecture. Uh, Gemma 3, uh, has sliding-window attention and GQA hybrid. Um, Qwen 3.5 has a new architecture with, uh, gated, um, DeltaNet and gated attention.

[2:53](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=173s) This is great because this is a lot faster. But what I'm interested in here is actually the embedding layer because if you look at, uh, the size of the embedding layer compared to, uh, all the parameters of the model, you see that actually Gemma 3 two hundred seventy M is mostly an embedding layer.

[3:08](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=188s) Uh, it's sixty-three percent of the total parameters. And even Qwen 3.5 zero point 8B it's, it's still like twenty-nine percent of the parameters. Um, so that's not super efficient because, uh, the effective parameters, the parameters that are really used for reasoning, for knowledge capacity and all that stuff, um, are not the embedding parameters.

[3:29](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=209s) Um, they are-- it's the rest. So the effective size is actually a lot smaller and it means that you could squeeze more reasoning and, uh, more performance from the same memory footprint.

[3:39](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=219s) Um, and the reason why they do that is because they use distillation, uh, to train the models. Um, so they distill these models like those are the, uh, student models and they have teacher models with a huge vocabulary, uh, sizes and this is why, um, we have these super big, um, embedding layers.

[3:59](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=239s) All right. Uh, let's talk about the LFM2 architecture now. As you can see, the LFM2 architecture is actually not that different, uh, in terms of, um, just layers. We also have like a hybrid architecture and this time we have short convolutions and, uh, GQA.

[4:16](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=256s) Um, and I want to talk a bit about-- Well, first you can see that, um, the embedding layer is actually a lot smaller compared to the others. It's like nineteen percent of the parameters.

[4:25](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=265s) So we have more effective, uh, parameters which is great. And I want to talk about how we created this architecture and we did on-device profiling. So instead of doing more like theoretical work, uh, we decided to say like, "Okay, let's try to really implement it on the target hardware."

[4:42](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=282s) So we had two target hardware here and, uh, we wanted to see how it performs in real life to be able to optimize, um, the architecture, find the right operators here.

[4:53](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=293s) And the thing that we found is this gated short convolution block that you can see here. And why this is nice, it's because it's very, very fast. Uh, the short conv are a lot faster than all the alternatives that you can see here, uh, compared to sliding window attention from Gemma 3, the gated DeltaNet from Qwen 3.5,

[5:13](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=313s) uh, gated linear attention and, uh, grouped-query attention. You can see that, uh, the cost ratio is really in favor of short conv which is great because we said that, um, this is very latency sensitive.

[5:23](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=323s) So this is exactly what we want. So this is quite theoretical, but if we look in practice, um, and we profile, uh, the inference of these models, you can see here on the two CPU, um, the AMD Ryzen, um, Max plus three nine five and the, uh, Samsung Galaxy S25 Ultra.

[5:42](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=342s) Um, all these models don't have necessarily the same size, but it gives you a rough picture and you can see that the short conv really allow LFM2 architecture to be a lot faster and also use, uh, less memory.

[5:54](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=354s) Um, so that's great. And you can see also GPU. It's not really just for CPU, but also on GPU you can see that it has a lot of, uh, throughput, uh, even at very high, uh, concurrency levels.

[6:07](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=367s) All right. Let's talk a bit about training now. So, [clears throat]

[6:12](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=372s) the LFM2.5 training recipe is quite similar to what you can five-- find, uh, elsewhere in terms of stages. We have pre and mid training on twenty-eight trillion tokens. We have, uh, supervised fine-tuning, preference alignment, and reinforcement learning.

[6:28](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=388s) And here you can see I'm talking about twenty-eight trillion tokens, and I said that we released a model of, um, three fifty M parameters last week. Um, so yeah, we pre-trained a three fifty million parameter model on twenty-eight trillion tokens.

[6:43](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=403s) If you're familiar with, uh, Chinchilla scaling laws, that might sound a bit weird because we're supposed to be compute optimal at like, I, I don't know, like maybe one billion, not, not even one, uh, trillion parameter, I mean.

[6:56](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=416s) Um, but it's actually not the case and we see that the performance still, um, grows when you scale the number of pre-training tokens. And there was a super interesting paper by Roberts et al., uh, published last week about the test time scaling laws.

[7:11](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=431s) And you can see here how LFM2.5-350M compares to their new scaling laws. You can see Chinchilla scaling laws here and the new ones that they proposed, uh, here. And actually, we did not pre-train the models on enough tokens.

[7:25](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=445s) We should pre-train even more, uh, to be, uh, optimal according to their laws. But this is cool because more pre-training works, and it works even at the smallest scale, which is great because these models are a lot cheaper to train than, uh, much bigger models.

[7:40](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=460s) And here you can see a comparison. It's not just for pre-training, it's like post-training, uh, models. And, um, you can see that the LFM2.5 model is, uh, significantly better than the, the previous version, LFM2-350M on a lot of different benchmarks.

[7:57](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=477s) So you have, uh, knowledge with GPQA Diamond, you have instruction following with IFBench, you have CaseReportBench, which is data extraction, and also a lot of tool use with BFCL and, and tau2-bench.

[8:09](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=489s) Um, with this model, it's only three fifty million parameters, so what we wanted to do is we wanted the model to be very, very good at data extraction and at tool use.

[8:19](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=499s) And the rest, if it's not the best model at-- in code, it doesn't matter. Like, people don't use it that way anyway. Same for math. I think it's really nice to try to target some capabilities and not try to be like average on everything.

[8:31](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=511s) All right. Let's talk exactly about that. Post-training, um, small and big models, what the difference. Um, we have pretty much the same stage, so this is not really in terms of stages that we see a difference.

[8:43](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=523s) It's more about how you do it. So for supervised fine-tuning, it's better if you're actually quite narrow and you focus on some task. Um, it's true for general purpose post-training, but it's also true if you do fine-tuning.

[8:55](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=535s) So you can take one of these models on Hugging Face and just fine-tune it for your use case. And for example, you have a use case where you have a, a particular function that you want to call.

[9:04](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=544s) This is great. This is a excellent use case. Like, the more narrow you can, um, you can find it or design it, uh, the better it is. Then we have preference alignment.

[9:14](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=554s) So during post-training, we have our, um, own, uh, on-policy length normalize direct preference optimization algorithm that we quite like. And preference alignment is very nice because it brings you general improvements.

[9:27](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=567s) It's not just about benchmarks. It's really like overall, after preference alignment, the model is better, it sounds better, and this is really nice to be able to, um, just improve it overall.

[9:39](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=579s) And finally, we have reinforcement learning. And reinforcement learning is extremely efficient, even at very small scale. It's a really, really important technique that we use everywhere. And the main thing is that it's very narrow in terms of focus, so you want to have like as many environments, as many tasks as possible and make sure that, um, you

[9:59](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=599s) generalize well thanks to this. Um, and then for small models in particular, they're quite sensitive to cold start SFT data. So if you have a particular task in reinforcement learning, it's always good to have similar samples and a similar task in your supervised fine-tuning mixture.

[10:18](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=618s) And this is good feedback that you can see during reinforcement learning. Something doesn't train very well, it's probably because you are missing some, uh, cold start SFT data. Maybe the task is too complex.

[10:28](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=628s) There are different reasons. But, um, you can try to start again, uh, from the supervised fine-tuning, uh, stage, add your data, and then see if it improves anything.

[10:41](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=641s) All right. But there's a new problem, uh, with small language models that you might have encountered even with bigger ones, and this is Doom looping. So the problem with Doom looping is, as you can see here, it's going to start repeating a sequence of words over and over and over and over again, and it just like never

[10:57](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=657s) stops. Um, so this is a problem all the time, but it's particularly a problem if you have small models, if you have reasoning models, and if you have complex tasks.

[11:07](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=667s) If the task is basically too complex for the model. Hopefully, this recipe is not too complex for this model, but this can happen anywhere. And you have the three of them at the same time.

[11:17](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=677s) So if you have a tiny reasoning models on like super difficult math task, this is the perfect recipe to have a lot of Doom loops. Um, so this is a unique challenge that you find with small models, uh, to give you a concrete example.

[11:33](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=693s) And here I can talk about like how we solve it. The first thing is that we solve it during the preference alignment stage, and in particular for the data generation part that we do.

[11:45](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=705s) So here you can see the pipeline that we use, uh, to do the data generation, the on-policy data generation for preference alignment. So we start with prompts for like one million samples to give you a rough idea, and then we use the policy model, the model that we want to train, with temperature sampling, and we just generate

[12:04](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=724s) five rollouts. Because we use temperature sampling, these rollouts tend to be a lot more diverse, and we expect that not all of them will, uh, have Doom loops. At least one should not Doom loop, right?

[12:17](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=737s) And on the other hand, we generate just one extra, uh, rollout with a policy model with temperature zero. And this one we think that it's going to Doom loop And then we give everything to LLM jury to score all the, um, rollouts.

[12:33](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=753s) We pick the best one. The one with the highest score is the chosen answer, the one with the worst score as the rejected answer. And the idea is that if we have some Doom loop here, the response for the Doom loop will be rejected.

[12:46](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=766s) So we will train the model during preference alignment to not Doom loop. And this is quite effective. So this is solution number one. And then we have solution number two, and this one is about using reinforcement learning with verifiable rewards, and we add a bit of n-gram repetition penalty.

[13:05](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=785s) Uh, but you can see that with reinforcement learning with, um, verifiable rewards, it's a very nice way to actually, um, solve this issue. Because if you have a question, like a math question like this one,

[13:20](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=800s) you are going to try to extract the final answer. If you do not have a final answer, uh, you won't get a positive reward. So this is already being taken care of during, um, reinforcement learning with verifiable rewards.

[13:35](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=815s) But on top of that, you can add a bit of repetition penalty to make sure that, um, you are going to generate more, like less Doom loops in general.

[13:45](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=825s) And same thing, we also use temperature sampling here, so the rollouts are also quite diverse, and it just is less likely that you are going to get like a lot of Doom loops, uh, all the time.

[13:57](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=837s) So this is the, the second, uh, solution, and that allowed us to, uh, really reduce the Doom loop ratio. So this is a real example with, uh, LFM2.5-1.2B-Thinking, which is a small model.

[14:11](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=851s) It's a reasoning model. And on top of that, we threw really hard task at it. So you can see that after mid-training, the Doom loop ratio that we calculated across like a lot of benchmarks was about fifteen percent, um, or even sixteen percent.

[14:27](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=867s) And then after SFT, it, it barely moves. Like SFT is not the right stage to fix this. Um, we didn't have Doom loop, uh, examples during the SFT stage, but it's not enough, uh, to get rid of this issue.

[14:40](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=880s) Um, after DPO, so that was a first solution, um, it really reduces quite a lot, and you can see that after reinforcement learning the problem is almost non-existent. If today you try to do the same thing with, um, Qwen 3.5-0.8B in reasoning mode, you will see a lot, a lot, a lot of Doom loops, like over fifty

[14:59](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=899s) percent of Doom loops. Just something that people complained about online, and that also shows that the Qwen 3.5, like this tiny model, is just a scaled-down version of bigger models.

[15:09](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=909s) And this is not the approach that we're taking here at Liquid. We want to say, "Okay," like the edge models, they are their own thing. And, um, this is also a way to just optimize the entire architecture, the entire pre-training stack to make sure that, uh, we treat them as, um, as best as possible.

[15:28](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=928s) And finally, I want to talk about, uh, next stage, next steps for, uh, all these, uh, small models with agentic reinforcement learning. The final characteristic I didn't mention here is about, uh, being memory bound.

[15:40](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=940s) If you're memory bound, it means that you have low knowledge capacity. If you have low know- low knowledge capacity, it means that you're going to hallucinate a lot. But a nice way to solve this issue is just providing like web search tools to the model.

[15:53](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=953s) If you have a tiny model that is able to Google everything that you, um, throw at it in terms of like knowledge questions, you're going to have like much, much better performance, uh, than if you just rely on the, uh, base models.

[16:07](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=967s) And same thing with, um, a, a lot of problems that you can, uh, throw at the model. I think that from experience, these tiny models are actually very good at agentic task, and this is how we should use them.

[16:19](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=979s) Um, it doesn't matter if, um, they don't have the knowledge capacity of big models. What they truly need is really good reasoning capabilities to make sure that they are able to use these tools in a reliable manner.

[16:34](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=994s) And another point that I haven't mentioned here is that small models are also not very good at long context capabilities. But it's okay, because if you have like a recursive, um, language model environment, then you can use Python and, and like basically take a shortcut, uh, to, to solve this issue.

[16:52](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1012s) So most of the issues that you find with small language models can actually be fixed in different ways. It just requires more creativity. It just requires thinking about this problem, not like you would think about it, uh, from a bigger model perspective.

[17:06](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1026s) Uh, but everything about this is fixable. All right, so in conclusion, some takeaways. Um, I hope I convinced you that edge models have unique challenges, and they are actually interesting from scientific point of view and also production point of view.

[17:21](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1041s) Um, if you combine them with agentic tools, they tend to perform really, really well, and this is something that is currently underexplored. We talk about agentic workloads with really big models, but it's not necessarily, um, the best use case.

[17:35](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1055s) It's not necessarily the best fit all the time. And, uh, yeah, finally, we're working on LFM3, and we have like a, a ton of crazy experiments and, uh, ideas to try.

[17:45](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1065s) So, um, come work with us if you're interested, uh, in this space. Thank you everyone. [audience applauding]

[17:58](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1078s) Yes.

[17:59](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1079s) Um, can you share a bit about how you use these models in your workflow and how, how you make the decision about when to use a big model or a small model?

[18:07](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1087s) Yeah, this is a, a good question. So the question is like how we use this model in the workflows and, uh, how we decide between small models and big models.

[18:15](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1095s) So the, the main idea here is that you will try to use the small models when you don't have a internet connection, for example. So in-car deployment is a good example of that because y- you can't have like a reliable internet connection, so it makes sense.

[18:31](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1111s) Uh, latency is also a big one. If you have a workload that is very latency sensitive, uh, small models running locally are always going to be better. And another one is, is privacy.

[18:42](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1122s) If you use a regulated environment, um, if you work in finance or healthcare, this is also a good one.

[18:47](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1127s) Yes. Like in, in your specific workflow is the question. Like do you use-

[18:50](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1130s) It-- I make the models, so I... Like, I make the models for other people.

[18:56](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1136s) Okay.

[18:56](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1136s) But, uh, like in my workflows, like not necessarily. Yes.

[19:00](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1140s) Have you tried for Doom looping, have you tried like... You, you, you talked about how Qwen 3.5 is a scaled down version of a bigger one.

[19:07](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1147s) Yep.

[19:07](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1147s) Have you seen, uh, the work that you do with RL and all this, uh, re- reduction of Doom looping on a bigger model, uh, be able to be distilled into a smaller model without having to re- redo the steps?

[19:19](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1159s) It's a good question. I think we need to do some experiments to see like if, uh, just distilling from a bigger model translates well in terms of Doom looping.

[19:27](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1167s) I would say no. I, I don't think so because I think it would be too close to SFT. It depends like how you do this distillation. If you stop K and you have like enough, uh, K, maybe this is, uh, good enough.

[19:40](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1180s) Um, but I, I think that it would not completely be solved, and you would still need like several batches to make sure that it doesn't happen again.

[19:48](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1188s) Okay.

[19:48](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1188s) Right. Yeah. All right. I, I think I should quit, but, um, I, I'll be around if you, you have oth- other questions. Thank you very much.

[19:55](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1195s) Thank you. [audience applauding] [outro music]
