---
title: "Why Cloudflare Became a Neolab — Michelle Chen, Cloudflare"
description: Cloudflare 的 Workers AI 從押注小模型轉向服務超大模型，再用快速的決策與抽取模型替單次 LLM 呼叫備妥證據
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/cYcYfM9Mvwo-why-cloudflare-became-neolab
published: 2026-11-27
tags:
  - ai-agent
  - automation
---

> [影片](https://www.youtube.com/watch?v=cYcYfM9Mvwo)，上架日以台灣時間計。場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。AI Engineer 官方閱讀頁由 defuddle 轉存，導言從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-2bb34ac1a80cfea1f082&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Cloudflare built Workers AI around a bet on small models, then pivoted to serving trillion-parameter models. Fast decision and extraction models gave its distributed GPUs a job that fit the original bet. In a live CI triage demo, Clef and Clairic prepare the evidence for a single LLM call.

![](https://i.ytimg.com/vi/cYcYfM9Mvwo/hqdefault.jpg)

## Slide chapters

26 slide and demo groups · Timestamps are approximate.

![A request can hit a nearby cache. Only a cache miss has to travel to the origin.](https://assets.ai.engineer/sites/aiecode2025/sha256/cb15052cb2c8a1f8aa6cded4b1522672fa7e807bac550fa49801a6e99f34cb6a.webp)

How the CDN shortens a request 1:47 A request can hit a nearby cache. Only a cache miss has to travel to the origin.

![Orange points on a world map show the distributed infrastructure that later became a place to run code.](https://assets.ai.engineer/sites/aiecode2025/sha256/39ae4a80f3f5534a5b579ba078b03b54c637aa6ffe0e3d0f49890bba0dad594d.webp)

Why a fast CDN needs a wide footprint 2:07 Orange points on a world map show the distributed infrastructure that later became a place to run code.

![Three milestones show how developers gained more ways to run code in each location.](https://assets.ai.engineer/sites/aiecode2025/sha256/ecfa23da2622ce1aa951a35f0e2d50e6690ac0d3f95058f79fe1df71b18845ad.webp)

From functions to stateful code and containers 2:44 Three milestones show how developers gained more ways to run code in each location.

![The storage timeline adds a key-value store, object storage and SQL alongside Workers.](https://assets.ai.engineer/sites/aiecode2025/sha256/676a1e8f0a19f3ba082f5d278d9ec6f516739f60b587a058f54b65a53809cf1d.webp)

Putting data next to compute 3:38 The storage timeline adds a key-value store, object storage and SQL alongside Workers.

![White markers overlay Cloudflare’s network map to show where it added GPU capacity.](https://assets.ai.engineer/sites/aiecode2025/sha256/ba0b123bc0c5ecdca088755d8d5b40440aa1adfd77bd6823d031e020e76e2653.webp)

Workers AI puts GPUs in the network 4:36 White markers overlay Cloudflare’s network map to show where it added GPU capacity.

![Chen states the assumption behind putting GPUs near users.](https://assets.ai.engineer/sites/aiecode2025/sha256/fd0c942f6630b8f09c49505cdf0cd6cda95888531e20adcf69d78a6da2c5d46c.webp)

The original small-model bet 4:55 Chen states the assumption behind putting GPUs near users.

![The bars rise from 7 billion parameters to 2.8 trillion across five open-weight model releases.](https://assets.ai.engineer/sites/aiecode2025/sha256/c410a80950e14d1963af7c7c1a22c36e0ca51687e099cc648b8392122028fcfc.webp)

Frontier models grew instead 5:18 The bars rise from 7 billion parameters to 2.8 trillion across five open-weight model releases.

![Cloudflare learned to serve three families of large models on its platform.](https://assets.ai.engineer/sites/aiecode2025/sha256/3566e720c1615dcce37173b8c5254806df571c7cf87d3ec1f1e1a1387e9143ed.webp)

Serving giant models 6:05 Cloudflare learned to serve three families of large models on its platform.

![The diagram places a question mark after infrastructure, compute, storage and models.](https://assets.ai.engineer/sites/aiecode2025/sha256/1cca76fc170afc4abb4272e6e94d09e34791a7e6dd15ada5770150e7adf2c917.webp)

A missing piece in the agent platform 6:40 The diagram places a question mark after infrastructure, compute, storage and models.

![An LLM writes a sequence of tokens. The decision model scores the allowed answers in one pass.](https://assets.ai.engineer/sites/aiecode2025/sha256/e70154d68b83497515c510c9adc92a9f3aa51bb9df04b135ff6534a2d13cfbde.webp)

One pass instead of one token at a time 8:05 An LLM writes a sequence of tokens. The decision model scores the allowed answers in one pass.

![Urgency, routing, invoice totals and delivery times precede the one task that needs free-form writing.](https://assets.ai.engineer/sites/aiecode2025/sha256/a11b508dfb7937c8f8fdb3dfdeadafdccf85e30eaacaa053a4f8e6ca0f1cb67d.webp)

Which steps really need an LLM? 8:31 Urgency, routing, invoice totals and delivery times precede the one task that needs free-form writing.

![Small models decide, classify and extract. Large models handle the writing, reasoning and planning.](https://assets.ai.engineer/sites/aiecode2025/sha256/3a1c94438db9ce1496104f6bd70469721515fa8c9636319455f432ae97b129ff.webp)

Divide work by the kind of answer needed 9:04 Small models decide, classify and extract. Large models handle the writing, reasoning and planning.

![A short inference makes the network trip a larger fraction of response time. The two bars compare centralized and nearby GPUs.](https://assets.ai.engineer/sites/aiecode2025/sha256/09d9d41c00672f9863d734b3c0cee6691a858aa33efd6fa99b1a8dc3956c8a2e.webp)

Network distance matters again 9:25 A short inference makes the network trip a larger fraction of response time. The two bars compare centralized and nearby GPUs.

![The timeline runs from Jev’s release on September 15 to Cloudflare shipping Clef on October 1.](https://assets.ai.engineer/sites/aiecode2025/sha256/99af8c446fefcd4ea6e801d40223f6241621248ba8ee1546407e74f84a500554.webp)

Two weeks from experiment to Clef 9:51 The timeline runs from Jev’s release on September 15 to Cloudflare shipping Clef on October 1.

![A short code example turns a customer’s checkout complaint into an urgency flag and a team assignment.](https://assets.ai.engineer/sites/aiecode2025/sha256/60ee0fac8f7671b17e0b1798997a9b7c844702488deb3295ba8d172162eb8f83.webp)

Clef makes a decision over an API call 10:31 A short code example turns a customer’s checkout complaint into an urgency flag and a team assignment.

![The bars compare response time. Chen’s slide reports a 20-fold speedup and an 83% lower price per million input tokens for this comparison.](https://assets.ai.engineer/sites/aiecode2025/sha256/763fb379bb2adb1cba86ba86da0a9f65e5f5c5a51ee317123da387a6dbb49a89.webp)

Clef versus an LLM on the same decision 10:58 The bars compare response time. Chen’s slide reports a 20-fold speedup and an 83% lower price per million input tokens for this comparison.

![An urgency flag has an enumerated answer. An invoice amount or shipping date can take values the developer cannot list in advance.](https://assets.ai.engineer/sites/aiecode2025/sha256/b55bb80d6f55512d795084dc2e80b2822bb71bd248390beaf8c36964a3755fe7.webp)

Decisions versus values 11:20 An urgency flag has an enumerated answer. An invoice amount or shipping date can take values the developer cannot list in advance.

![Four columns distinguish extracting a value, calculating one, estimating a range and forecasting an interval.](https://assets.ai.engineer/sites/aiecode2025/sha256/9cc1f10663ed19b053e62c433cad59ed4130fd79fbf29dce9231060653d10752.webp)

Clairic handles open-ended values 11:46 Four columns distinguish extracting a value, calculating one, estimating a range and forecasting an interval.

![The API example requests an invoice ID, a due date and a numeric total from unstructured input.](https://assets.ai.engineer/sites/aiecode2025/sha256/bb888746c5b1ae1f2c3704dd4a56bb4dc1889a7003ab53c02e906729a257cdc1.webp)

Extracting typed values from an invoice 12:41 The API example requests an invoice ID, a due date and a numeric total from unstructured input.

![The fifth box adds Clef and Clairic to Cloudflare’s infrastructure, compute, storage and model-serving products.](https://assets.ai.engineer/sites/aiecode2025/sha256/a8af9bb15535066e857b4d81b68ec42d92f4350b094dc53f15d8a5b78105219a.webp)

Where the new models fit 13:02 The fifth box adds Clef and Clairic to Cloudflare’s infrastructure, compute, storage and model-serving products.

![One pull request has two red jobs, one caused by a bug and one by a flaky test. The agent has 40 tools to investigate.](https://assets.ai.engineer/sites/aiecode2025/sha256/1e12014baf37be181404d3820e56f13e4fd803bd0f4e08b485b251d7a2e70889.webp)

Should the agent rerun CI or fix the code? 14:07 One pull request has two red jobs, one caused by a bug and one by a flaky test. The agent has 40 tools to investigate.

![The large model repeatedly selects tools and reads their output, bringing all 40 tool descriptions into each turn.](https://assets.ai.engineer/sites/aiecode2025/sha256/f6e27a7251395ff766ac05975646c12a63891374b0a4c3b7152b41413e66b3b5.webp)

The all-LLM baseline 14:28 The large model repeatedly selects tools and reads their output, bringing all 40 tool descriptions into each turn.

![Clef selects a smaller tool set. Code fetches the evidence. Clairic extracts six fields to send to the final model call.](https://assets.ai.engineer/sites/aiecode2025/sha256/819e53da2dc83c01b469bd025a8c32f86442fa02d14bb51b77840e60eb405ffb.webp)

Preparing the evidence before the LLM call 14:55 Clef selects a smaller tool set. Code fetches the evidence. Clairic extracts six fields to send to the final model call.

![In the live waterfall, the hybrid path has finished in 8.1 seconds while the all-LLM path continues making calls.](https://assets.ai.engineer/sites/aiecode2025/sha256/5fdeb4761746d02514a7d9ec6c6ca8f8d4c1fee9bd3e2150de625e7bbab3dd9d.webp)

The hybrid path reaches a diagnosis first 16:21 In the live waterfall, the hybrid path has finished in 8.1 seconds while the all-LLM path continues making calls.

![The recorded comparison shows 17.2 seconds versus 9.2 seconds, five LLM calls versus one, and 94% fewer LLM tokens.](https://assets.ai.engineer/sites/aiecode2025/sha256/f2b8cf59b98e7a4874964ecb4eaaa5ea840bf2a7c5bf732a2d816121dde34052.webp)

Earlier CI run measured cost, tokens and time 17:07 The recorded comparison shows 17.2 seconds versus 9.2 seconds, five LLM calls versus one, and 94% fewer LLM tokens.

![The final grid includes tool-call guardrails, fraud screening, search routing, operational tickets and support claims.](https://assets.ai.engineer/sites/aiecode2025/sha256/8948b8b22e3c329a12925bebf809beffc9c5dff6f6ee2d3cb565dedc494ec89e.webp)

Applications beyond CI 17:58 The final grid includes tool-call guardrails, fraud screening, search routing, operational tickets and support claims.

At a glance

### Ideas worth remembering

- The payoff from nearby inference depends on how much of the wait is network transit. A one-pass decision can make that share large enough to matter again.
- The hybrid CI workflow cuts LLM work in two places. It moves tool selection and API orchestration out of the repeated model loop, then sends extracted error details to the one remaining LLM call.

01 [0:01 ↗](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1s)

### The CDN put computers near users

A content delivery network sits between the user and the origin server. It can serve cached content close to the user and apply security checks along the way. Cloudflare built out its own distributed infrastructure for that job starting in 2010. Once those computers were in place, what else could developers run on them? Michelle Chen, a Cloudflare group PM working on Workers AI, starts the model-training story with that question.

Workers, launched in 2017, let developers run serverless functions on that infrastructure. In Chen's description, a Worker starts in milliseconds, executes code and goes away. Developers could run a short burst of work without renting a whole VM between requests. Durable Objects added stateful compute, and Containers followed in 2025 for workloads that needed a more VM-like environment.

Developers were already using that compute for projects such as static sites. KV, R2 object storage and the D1 database gave full-stack applications a place to keep data across requests, on the same platform that ran their code.

[0:12](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=12s) [0:20](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=20s)

02 [4:08 ↗](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=248s)

### Workers AI bet on small models, then began serving large ones

As ChatGPT took off in 2023, Cloudflare added GPUs to its network and launched Workers AI. The first models were small enough to fit on hardware distributed around the world. The bet was that models would get smaller and faster, so the network round trip would account for more of the wait. Running inference near the user would cut that part of the request.

The models Cloudflare served grew from [Llama 2’s 7 billion parameters at launch](https://blog.cloudflare.com/workers-ai/) to trillion-parameter models. Training larger models on more data offered a way to improve generalization, so labs kept pushing scale. As inference took up more of the wait, network proximity mattered less. Cloudflare debated whether serving those models made sense, then started offering them in March 2026 and went on to add **GLM** and **DeepSeek**. Developers could call a serverless API and get tokens back.

Large models fit the developer platform. An agent could wake up on Workers and Durable Objects, run a task, use Cloudflare storage and call a hosted LLM, then sleep when it had no work. That was Cloudflare’s idea of an agent cloud. Serving large models filled a gap in that stack even as the original case for fast inference near users remained open.

[4:08](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=248s) [4:13](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=253s)

03 [7:36 ↗](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=456s)

### A one-pass decision model made network latency matter again

![An LLM writes a sequence of tokens. The decision model scores the allowed answers in one pass.](https://ai.engineer/api/talk-essay-media/e70154d68b83497515c510c9adc92a9f3aa51bb9df04b135ff6534a2d13cfbde)

An LLM writes a sequence of tokens. The decision model scores the allowed answers in one pass.

“All that’s missing is the east wind.” For Chen, it arrived in September 2026 with a closed-source decision model that demonstrated the **System 1** approach. An autoregressive LLM generates one token at a time. The decision model processes the input in a single forward pass and returns a result the application can act on. For choices that fit that form, inference can be quick enough that network transit matters again. [8:05 in the recording](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=485s)

The closed release meant Cloudflare couldn’t host the model on its network. It came out on September 15, and Cloudflare began experimenting with its own version on September 18. The team spent about a week deciding whether it could live up to the expectations that came with building models. They committed on a Friday evening, trained **Clef** over 48 hours that weekend and launched it the following week.

Clef gives application code a decision it can act on. A long-running agent can use that result to make a bounded choice, such as which tools to consider for a task, and keep moving. Each choice handled this way takes work off the larger model, which stays available for tasks that need broader reasoning.

04 [11:21 ↗](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=681s)

### Clairic turns messages and images into typed fields

An email, a social post or a Slack message rarely arrives with the fields an agent needs already filled in. After Clef, Cloudflare applied the one-pass approach to that problem. **Clairic** takes unstructured input, including images, and returns the requested fields in a typed JSON object. Depending on the field, it can pull a value straight from the input, compute it, estimate it or forecast it.

The fields give code values it can pass to the next step. In one possible handoff, Clairic reads the input, Clef makes a bounded choice using the extracted values, and an LLM works out what the agent should do next. Cloudflare shipped four models in three weeks, including Clairic. The ability to train its own models gave Cloudflare a way to supply a capability when an outside model was unavailable to host.

[11:21](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=681s) [11:23](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=683s)

05 [13:47 ↗](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=827s)

### A failed CI build, two ways to reach a diagnosis

A pull request has a failed CI build, and the agent assigned to triage it has 40 tools available. In the all-LLM path, GLM picks a tool, receives the result and uses it to decide what to call next. Each trip through the model carries the full tool list again. When a tool returns hundreds of lines of logs, those can go straight into the context too.

The hybrid path uses the speed-oriented **Clef Flash** variant to narrow the tool list, from 40 to perhaps 10 in Chen’s example. Clairic reads the request and extracts the pull request number. The shortlist tells the application which tools to consider, and the pull request number identifies what to fetch. Application code makes the API calls and collects the results.

Clairic’s second call reads the returned logs. A log might run 300 to 600 lines, so Clairic pulls out the error, its message and the affected lines of code. The final LLM call uses those details to work out what happened and what to do. The first Clairic call makes the fetch possible. The second reduces what the LLM has to read, and the diagnosis now depends on the details that survive that extraction.

### Where does each triage path call the LLM?

**GLM** All-LLM — Chooses the next tool from a list of 40 on each pass.

**Selected tool** All-LLM — Returns data the model uses on its next pass.

**Clef Flash selects tools** Hybrid — Narrows the 40-tool list to a shortlist, such as 10 candidates.

**Clairic reads the request** Hybrid — Extracts the pull request number.

**Application code calls APIs** Hybrid — Executes the calls and collects their results.

**Clairic reads the logs** Hybrid — Extracts the error, its message and the affected lines of code.

**Final LLM call** Hybrid — Uses the extracted details to diagnose the failure and decide what to do.

In the all-LLM path, each tool result returns to GLM for another decision. In the hybrid path, two distinct inputs feed the API step, and Clairic reduces the returned logs before the final LLM call.

Read the diagram as text
- **GLM.** All-LLM — Chooses the next tool from a list of 40 on each pass.
- **Selected tool.** All-LLM — Returns data the model uses on its next pass.
- **Clef Flash selects tools.** Hybrid — Narrows the 40-tool list to a shortlist, such as 10 candidates.
- **Clairic reads the request.** Hybrid — Extracts the pull request number.
- **Application code calls APIs.** Hybrid — Executes the calls and collects their results.
- **Clairic reads the logs.** Hybrid — Extracts the error, its message and the affected lines of code.
- **Final LLM call.** Hybrid — Uses the extracted details to diagnose the failure and decide what to do.
- GLM → Selected tool: Tool call.
- Selected tool → GLM: Tool result.
- Clef Flash selects tools → Application code calls APIs: Tool shortlist.
- Clairic reads the request → Application code calls APIs: Pull request number.
- Application code calls APIs → Clairic reads the logs: Returned logs.
- Clairic reads the logs → Final LLM call: Extracted error details.

[14:08](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=848s) [14:13](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=853s)

06 [16:02 ↗](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=962s)

### The hybrid run finishes first

![The recorded comparison shows 17.2 seconds versus 9.2 seconds, five LLM calls versus one, and 94% fewer LLM tokens.](https://ai.engineer/api/talk-essay-media/f2b8cf59b98e7a4874964ecb4eaaa5ea840bf2a7c5bf732a2d816121dde34052)

The recorded comparison shows 17.2 seconds versus 9.2 seconds, five LLM calls versus one, and 94% fewer LLM tokens.

Chen starts both paths live on conference Wi-Fi. The hybrid path finishes while the all-LLM path is still going. Where does the time go? The waterfall chart shows the System 1 stages taking much less time than the purple LLM generation bars. Chen reports the same answer on this failure, with six LLM calls in the baseline versus one in the hybrid path and about 40,000 LLM tokens versus 1,800. [Watch the live run at 16:02](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=962s)

In an earlier run away from the conference Wi-Fi, the hybrid path took 9.2 seconds versus 17.2 seconds for the all-LLM path. Chen reported 72% lower cost, about 94% fewer tokens and a drop from five LLM calls to one for that run. Those figures describe this CI triage task. The practical gain for an inference provider is that shorter prompts and fewer LLM calls can free up model capacity for other requests.

07 [17:59 ↗](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1079s)

### Routing, fraud checks and support tickets

![The final grid includes tool-call guardrails, fraud screening, search routing, operational tickets and support claims.](https://ai.engineer/api/talk-essay-media/8948b8b22e3c329a12925bebf809beffc9c5dff6f6ee2d3cb565dedc494ec89e)

The final grid includes tool-call guardrails, fraud screening, search routing, operational tickets and support claims.

- **Decisions with Clef.** Choose where to route a request or classify a case for a fraud, spam or phishing check.
- **Extraction with Clairic.** Turn a web page or support ticket into fields that application code can use.

Clairic was in early preview at the time of the talk, with a further release planned.

The two pivots solved different problems. Serving large models gave developers the inference their agents needed on Cloudflare’s platform. Training fast decision models gave those agents work they could do close to users, where network latency mattered again. Cloudflare had to make each decision with the pieces it had at the time. Chen ends by putting that choice to the audience. What are you going to build today?

## 主辦方機器逐字稿

[0:01](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1s) [music]

[0:12](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=12s) Hi everyone, my name is Michelle Chen.

[0:14](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=14s) I'm so excited to be here today at AI

[0:16](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=16s) Engineer Code Summit chatting a little

[0:17](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=17s) bit more about why Cloudflare became a

[0:20](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=20s) Neolab. So at Cloudflare, I am the group

[0:22](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=22s) PM here. I run on the product team

[0:24](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=24s) working on products like workers AI, AI

[0:26](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=26s) search, AI gateway as well. And so today

[0:29](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=29s) we're going to go through this little

[0:30](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=30s) journey of how Cloudflare came to be.

[0:32](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=32s) You might have heard that we launched

[0:33](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=33s) and trained some models recently. I'm

[0:35](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=35s) going to tell you a little bit more

[0:36](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=36s) about why and what you can be doing with

[0:39](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=39s) it. And so we're going to go through a

[0:40](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=40s) little bit of a philosophical journey.

[0:42](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=42s) Uh when I was preparing for this talk, I

[0:44](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=44s) wanted to use this quote and then

[0:46](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=46s) Anthropic like launched a blog post last

[0:48](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=48s) weekend and used my quote, but I'm still

[0:50](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=50s) going to use it anyways. Um so the quote

[0:53](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=53s) goes

[0:56](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=56s) in one second. Um the quote is from

[0:58](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=58s) Kerkagard and it says life can only be

[1:01](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=61s) understood backwards but it must be

[1:02](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=62s) lived forwards. And I think this is

[1:04](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=64s) really really apt quote here for us

[1:06](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=66s) because at Cloudflare we're a

[1:08](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=68s) 16-year-old company and we've done so

[1:10](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=70s) many things over the years but somehow

[1:12](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=72s) we got all some of the pieces right and

[1:13](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=73s) we ended up having to become a Neolab.

[1:16](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=76s) So we're going to go through a little

[1:17](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=77s) bit journey. The first thing we're going

[1:18](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=78s) to do is look backwards and talk through

[1:23](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=83s) why Cloudflare had to uh became a

[1:25](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=85s) Neolab.

[1:28](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=88s) Give me one second here.

[1:32](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=92s) Perfect. We're gonna go backwards and

[1:35](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=95s) talk through why Cloudflare became a

[1:36](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=96s) Neolab. So, Cloudflare is a 16-year-old

[1:40](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=100s) CDN company. We just celebrated our 16th

[1:43](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=103s) birthday uh at birthday week this year

[1:46](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=106s) uh in September.

[1:49](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=109s) And we first started as a CDN. So, as a

[1:51](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=111s) CDN company, what you have to do is you

[1:53](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=113s) have to serve content as quick to your

[1:55](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=115s) users as possible. you sit between the

[1:57](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=117s) users request and the origin and you

[2:00](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=120s) help uh sit in the middle and you can do

[2:02](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=122s) things like cache and protect do

[2:03](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=123s) security and things like that. So that's

[2:05](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=125s) kind of how Cloudflare started. But

[2:08](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=128s) Cloudflare's infrastructure had to be

[2:10](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=130s) adaptable in order to become the CDN.

[2:12](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=132s) And so what we did was 16 years ago in

[2:14](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=134s) 2010, we launched with our own

[2:16](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=136s) infrastructure. Our fast CDN had to be

[2:18](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=138s) everywhere. And this looks really

[2:20](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=140s) different than a traditional hyperscaler

[2:22](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=142s) where compute is centralized in US- East

[2:24](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=144s) one or US West one. Cloudflare's

[2:26](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=146s) infrastructure is a completely different

[2:28](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=148s) paradigm. We have data centers all

[2:30](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=150s) around the world as close to the user as

[2:32](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=152s) possible. And this is really important

[2:34](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=154s) in becoming a CDN. But now we have these

[2:37](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=157s) computers basically running as close to

[2:38](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=158s) the user as possible. So we thought to

[2:40](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=160s) ourselves, what else can we be doing

[2:42](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=162s) with these computers that people would

[2:43](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=163s) want to build with? And so came. We

[2:47](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=167s) started launching these compute

[2:48](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=168s) primitives as well. And so in 2017, we

[2:51](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=171s) launched a product called workers, which

[2:52](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=172s) is basically like serverless functions

[2:54](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=174s) that you can run. It contrasted VMs at

[2:57](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=177s) that time where you had to rent a whole

[2:59](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=179s) machine and pay for the whole machine.

[3:01](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=181s) Either you're using it or not using it.

[3:03](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=183s) And so with workers, you just execute

[3:05](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=185s) some code and then the worker goes away.

[3:07](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=187s) You don't have to pay for it. It takes

[3:08](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=188s) milliseconds to start up, not seconds as

[3:10](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=190s) well. And then we followed with other

[3:12](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=192s) compute primitives like durable objects

[3:14](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=194s) which are more stateful. And then in

[3:15](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=195s) 2025, we launched containers as well

[3:17](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=197s) because there are some workloads that do

[3:19](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=199s) need something like a VM and we want all

[3:20](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=200s) of those workloads to be able to run on

[3:22](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=202s) Cloudflare. So now you know 2017 start

[3:25](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=205s) of our developer platform we have these

[3:27](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=207s) compute primitives people started using

[3:29](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=209s) it people started building more like

[3:31](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=211s) static websites and things like that so

[3:34](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=214s) we thought to ourselves how do we

[3:35](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=215s) elevate this and take it to the next

[3:37](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=217s) level so we introduced storage as well

[3:41](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=221s) and so we have these storage primitives

[3:42](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=222s) on Cloudflare's developer platform we

[3:44](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=224s) have KV we have R2 do object storage we

[3:47](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=227s) have databases like D1 as well and the

[3:49](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=229s) idea here is that people should be able

[3:51](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=231s) to build full stack applications

[3:53](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=233s) all on Cloudflare stateful applications

[3:55](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=235s) where people can go on and start

[3:57](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=237s) building um full applications and web

[4:01](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=241s) apps and platforms on Cloudflare's

[4:03](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=243s) developer platform. So we have this

[4:05](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=245s) infrastructure, we added compute

[4:06](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=246s) primitives to it, we added storage

[4:08](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=248s) primitives to it and then came 2023. And

[4:12](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=252s) if you guys remember what happened in

[4:13](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=253s) 2023, chat GPT kind of blew up a little

[4:16](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=256s) bit and it changed how we think about

[4:18](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=258s) AI, right? And I remember it being

[4:22](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=262s) birthday week and uh three weeks before

[4:24](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=264s) birthday week a lot of us sat together

[4:25](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=265s) in a room and we were like what should

[4:27](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=267s) we do now that chat GPT is on the rise?

[4:29](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=269s) What can Cloudflare play in here with

[4:31](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=271s) our infrastructure and our primitives in

[4:33](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=273s) order to be in this AI game? So in 2023

[4:38](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=278s) we launched a product called workers AI

[4:39](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=279s) where we added GPUs to our network. And

[4:42](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=282s) so again this is really distributed

[4:44](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=284s) where GPUs are running as close to the

[4:46](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=286s) user as possible. It's not centralized

[4:48](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=288s) like a US East1 hyperscaler for example,

[4:50](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=290s) but it's running as close to the edge as

[4:52](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=292s) possible. And we had a hypothesis when

[4:54](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=294s) we started workers AI. Our hypothesis

[4:57](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=297s) was that models were going to get

[4:59](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=299s) smaller, so that network latency was

[5:01](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=301s) going to become more and more important.

[5:04](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=304s) We launched with small models that could

[5:05](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=305s) fit on our small hardware around the

[5:07](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=307s) world that were super distributed. And

[5:09](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=309s) we thought that people would have models

[5:11](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=311s) get better and faster and smarter and

[5:13](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=313s) that network latency was going to play a

[5:15](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=315s) much more bigger impact here.

[5:18](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=318s) Well, uh actually the opposite happened

[5:20](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=320s) and models got larger and larger. So we

[5:23](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=323s) went from something like 7 billion

[5:25](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=325s) parameters which was frontier scale at

[5:27](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=327s) the time to being the three trillion

[5:29](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=329s) parameter models that were getting

[5:30](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=330s) launched. And I think this is not so

[5:33](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=333s) shocking when you look back in time

[5:35](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=335s) because you know as we're on the way to

[5:37](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=337s) AGI um if you're following scaling law

[5:40](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=340s) as you train on more data as the models

[5:42](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=342s) get larger they're more generalizable

[5:44](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=344s) and so on the path to AGI it makes sense

[5:46](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=346s) that we're pushing the frontier of

[5:47](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=347s) research here in order to get larger and

[5:50](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=350s) larger and smarter models.

[5:52](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=352s) So this goes against our hypothesis

[5:54](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=354s) right that the models were going to get

[5:56](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=356s) smaller. the models actually ended up

[5:57](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=357s) being larger and the network latency

[5:59](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=359s) mattered less and less. So what did we

[6:01](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=361s) do?

[6:03](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=363s) We ended up

[6:06](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=366s) pivoting. So Cloudflare got really good

[6:08](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=368s) at serving these giant models as well.

[6:10](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=370s) So in March 2026, we launched Kimmy and

[6:12](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=372s) then we followed up with GLM and

[6:14](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=374s) DeepSeek and these large trillion

[6:16](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=376s) parameter models um hosted on our

[6:18](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=378s) infrastructure. And so this is

[6:19](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=379s) serverless. People hit an API call and

[6:21](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=381s) get a token back. It actually took us a

[6:23](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=383s) while in order to decide to do this,

[6:26](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=386s) right? We March 2026 is actually pretty

[6:29](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=389s) late in the game to to serving these

[6:30](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=390s) model, but we were trying to make a

[6:32](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=392s) conscious decision here on does this

[6:34](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=394s) actually make sense for us to be serving

[6:35](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=395s) it. It didn't really fit with our

[6:37](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=397s) infrastructure story, but it fit very

[6:38](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=398s) well with the developer platform.

[6:42](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=402s) So in 2026, we had all these primitives

[6:45](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=405s) in place. We had the infrastructure

[6:47](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=407s) which is unique to Cloudflare running

[6:49](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=409s) close to users. We had compute

[6:50](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=410s) primitives where people were building

[6:52](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=412s) agents on top of so workers and durable

[6:54](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=414s) objects right as your agent needs to

[6:56](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=416s) complete a task it goes on and it spins

[6:59](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=419s) and does a task and then sleeps when it

[7:00](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=420s) doesn't. We had storage primitives so

[7:02](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=422s) your agents can actually interact with

[7:04](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=424s) data and storage and then we had models

[7:07](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=427s) these large models that were powering

[7:08](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=428s) agents. And so all of this fit into the

[7:11](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=431s) Cloudflare agent cloud story. And so we

[7:13](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=433s) started telling this narrative that we

[7:15](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=435s) want to be the agent cloud. We want

[7:16](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=436s) agents to be deployed on us powered by

[7:19](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=439s) models on us using our compute and data

[7:21](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=441s) primitives all built on our

[7:22](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=442s) infrastructure and our network. But it

[7:24](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=444s) never felt quite right. We felt like we

[7:27](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=447s) were always missing a piece here because

[7:29](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=449s) the infrastructure pattern didn't

[7:31](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=451s) necessarily fit in with what workers AI

[7:33](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=453s) was designed for.

[7:36](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=456s) And so I'm going to sit here and give

[7:37](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=457s) you my second philosophical quote, which

[7:39](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=459s) is a risk considering that I'm a girl in

[7:42](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=462s) Chinese and AI, but I'm going to give

[7:43](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=463s) you this Chinese quote anyways. Um,

[7:46](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=466s) [laughter]

[7:47](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=467s) and uh, it basically says,

[7:51](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=471s) which means everything is ready here.

[7:53](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=473s) All that's missing is the east wind.

[7:56](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=476s) And one of the things uh about this is

[7:58](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=478s) like you can't really predict where the

[8:00](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=480s) wind is going to come from or how it's

[8:01](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=481s) going to come, but you need to be very

[8:03](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=483s) reactive when it happens. And so in

[8:05](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=485s) September 2026, the east wind came.

[8:08](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=488s) Types safe launched a model called Jev

[8:10](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=490s) and introduced this idea of system one

[8:12](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=492s) models and it contrasted what we

[8:14](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=494s) typically knew with LLMs which were auto

[8:16](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=496s) reggressive and taking a long time to

[8:18](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=498s) generate tokens. It scales quadratically

[8:21](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=501s) etc. A system one model is a completely

[8:23](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=503s) different paradigm where it actually

[8:25](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=505s) just takes one forward pass through the

[8:27](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=507s) inputs and generates an output that you

[8:30](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=510s) can use to make decisions with it.

[8:33](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=513s) And so I really think that this came

[8:34](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=514s) down to perfect timing. I think people

[8:36](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=516s) were starting to get fed up a little bit

[8:38](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=518s) with LLMs because they were so costly.

[8:40](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=520s) It cost so many tokens. It's s time

[8:43](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=523s) consuming and I don't know about you but

[8:44](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=524s) when I read a reasoning trace sometimes

[8:46](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=526s) my blood pressure rises when the LLM

[8:48](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=528s) doesn't get the right the things right.

[8:49](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=529s) And so I think we were sending

[8:51](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=531s) everything to LLMs and started getting

[8:52](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=532s) frustrated with it. And so when this

[8:54](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=534s) system one and Jev paradigm started

[8:56](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=536s) coming on board, we were like this makes

[8:58](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=538s) so much sense for us to adopt, right? We

[9:00](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=540s) don't have to send every request to an

[9:02](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=542s) LLM. We can send some of it to a system

[9:04](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=544s) one model. And so the system one models

[9:07](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=547s) actually end up taking work off of the

[9:09](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=549s) giant LLMs and you give it to the small

[9:11](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=551s) fast models and the two are supposed to

[9:12](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=552s) work in tandem. They're supposed to

[9:14](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=554s) complement each other and get to the end

[9:16](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=556s) goal faster. And so if you look we are

[9:19](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=559s) back at these small and fast models

[9:21](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=561s) right this was the original workers AI

[9:24](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=564s) hypothesis

[9:26](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=566s) and so Cloudflare was not wrong here we

[9:29](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=569s) actually were just early with these

[9:31](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=571s) small and fast models the network

[9:32](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=572s) latency became important again we want

[9:35](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=575s) the model to be responding fast but also

[9:37](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=577s) the network latency to be even faster

[9:39](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=579s) and so we decided to do something here

[9:42](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=582s) but Jev was closed source cloudflare

[9:46](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=586s) couldn't actually host the Jev models

[9:47](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=587s) and take advantage of our

[9:48](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=588s) infrastructure. So what did we decide to

[9:51](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=591s) do? We built our own version of Jev. So

[9:54](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=594s) Jev launched on September 15th. Um on

[9:56](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=596s) September 18th, just three days later,

[9:58](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=598s) we started experimenting and we launched

[10:00](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=600s) our version of Jev. Uh our first

[10:02](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=602s) experiment of it. And then it took us a

[10:04](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=604s) week of deliberation to decide do we

[10:06](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=606s) actually want to be going into this

[10:08](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=608s) Neolab territory. It's completely new to

[10:11](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=611s) us. We don't know what we need to know

[10:13](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=613s) it. you know, are we going to set the

[10:15](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=615s) expectation that we're want to be a NEO

[10:16](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=616s) lab and are we going to live up to those

[10:18](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=618s) expectations? But we decided to do it. I

[10:21](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=621s) remember on a Friday evening, we were

[10:22](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=622s) like, let's just go for it. And we did

[10:24](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=624s) it. And we ended up training the model

[10:26](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=626s) over 48 hours over the weekend. And then

[10:28](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=628s) we launched it the following week. And

[10:29](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=629s) so we ended up with a model called KFF.

[10:33](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=633s) KFF gave power back to the agents to be

[10:35](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=635s) able to make decisions on their own. So

[10:37](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=637s) agents could ask act more autonomously.

[10:40](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=640s) You didn't need to have a LLM reason

[10:42](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=642s) through for minutes on if it should make

[10:44](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=644s) this decision or not. You also didn't

[10:46](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=646s) need to put a human in the loop and be

[10:47](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=647s) interrupted by like a human's sleep

[10:49](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=649s) schedule when you want your agents to be

[10:50](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=650s) running 24/7. So you can now

[10:52](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=652s) programmatically in code decide make

[10:55](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=655s) decisions for your agent to take action

[10:57](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=657s) on.

[11:00](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=660s) So these decision models countered LLM

[11:02](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=662s) models because they were a lot faster

[11:04](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=664s) and they were also a lot cheaper as

[11:05](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=665s) well. And so it actually as an inference

[11:07](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=667s) provider takes a lot of pressure off the

[11:09](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=669s) LLMs as well because the LLMs were

[11:11](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=671s) reserved for work for meaningful work

[11:13](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=673s) whereas the cleft and uh decision models

[11:15](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=675s) could be used for fast um intuitive

[11:18](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=678s) thinking and work right

[11:21](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=681s) and so we also went back and thought to

[11:23](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=683s) ourselves you know what else do agents

[11:26](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=686s) and people use for LLMs for that are

[11:29](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=689s) overkill. So we came up with decisions

[11:31](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=691s) and um there must be other workloads out

[11:34](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=694s) there that are unsuitable for an LLM

[11:36](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=696s) both because they are either too

[11:38](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=698s) expensive or take too long or maybe that

[11:40](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=700s) it just would get the answer wrong

[11:42](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=702s) because the auto reggressive nature of

[11:43](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=703s) an LLM means that it would hallucinate.

[11:46](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=706s) So we also launched a model 3 weeks

[11:48](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=708s) later called cleric. We actually ended

[11:50](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=710s) up launching four models in the span of

[11:52](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=712s) three weeks. So I think we did pretty

[11:54](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=714s) good job as a new lab. Um but cleric is

[11:56](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=716s) a new model paradigm. So it's completely

[11:58](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=718s) new. We're calling it an extraction

[12:00](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=720s) model, but it's a system one model in

[12:02](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=722s) that in the sense that it is just as

[12:04](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=724s) fast and just as cheap, but it is also

[12:06](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=726s) doing like one forward pass through the

[12:08](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=728s) user. And the purpose of cleric is when

[12:10](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=730s) you're interacting with the world,

[12:11](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=731s) you're not interacting in perfectly

[12:13](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=733s) typed JSON objects, right? Sometimes

[12:15](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=735s) you're getting an email, a tweet, a

[12:17](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=737s) Slack message, but those people are not

[12:19](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=739s) filling out perfect forms for you to

[12:20](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=740s) extract inputs in out of. So what cleric

[12:23](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=743s) does is it can take unstructured input

[12:25](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=745s) and it can extract, compute, estimate

[12:28](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=748s) and forecast values from those inputs

[12:30](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=750s) and it gives you back a perfectly typed

[12:32](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=752s) JSON objects which means the agents are

[12:34](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=754s) able to do things with it. So we're kind

[12:36](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=756s) of giving agents the ability to read

[12:38](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=758s) here and take action with cleft as well.

[12:43](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=763s) And so in code again you're giving

[12:45](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=765s) cleric you know typed values from

[12:47](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=767s) unstructured data. You can pass it in

[12:49](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=769s) whatever kind of unstructured data. It

[12:50](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=770s) can also take image input as well. And

[12:52](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=772s) so you can just tell it to read

[12:54](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=774s) basically what's in text here, pass it

[12:56](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=776s) to KFT, decide what to do with this

[12:58](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=778s) text, and then pass it to an LLM to

[13:00](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=780s) decide what to do with the agent.

[13:04](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=784s) And so Cloudflare had to become a Neolab

[13:06](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=786s) here. This was our missing bit. We had

[13:08](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=788s) the infrastructure. We had the compute

[13:10](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=790s) primitives. We had the data primitives.

[13:11](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=791s) We had the large models powering the

[13:13](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=793s) agents. But in order to take advantage

[13:15](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=795s) of all of that and our infrastructure

[13:17](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=797s) that we were built on, we had to be a

[13:19](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=799s) new lab and ship these system one models

[13:20](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=800s) that fit perfectly with our

[13:22](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=802s) infrastructure. And I think one of the

[13:23](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=803s) more important things is that we're not

[13:25](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=805s) limited to this. Being a new lab means

[13:27](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=807s) that we can create what we are missing,

[13:30](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=810s) right? It means that we're not uh if

[13:32](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=812s) we're missing a system one model because

[13:34](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=814s) we're um at risk of it things being

[13:36](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=816s) closed sourced or regulatory risks or

[13:38](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=818s) things like that, we can actually create

[13:40](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=820s) and invent things. So I think being a

[13:41](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=821s) Neolab has actually opened a lot of

[13:43](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=823s) doors for Cloudflare to do more in the

[13:45](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=825s) AI world.

[13:47](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=827s) So we went through backwards. We went

[13:49](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=829s) through a little bit of a history

[13:50](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=830s) lesson. I want to go forwards as well. I

[13:52](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=832s) want to teach you guys what you guys can

[13:54](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=834s) be doing with KF and Cleric. And I'm

[13:56](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=836s) cognizant that I am at AI engineer code

[13:58](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=838s) summit. So in a in a room full of

[14:00](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=840s) developers and engineers, how can you

[14:02](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=842s) guys leverage KFF and cleric and system

[14:04](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=844s) one models in order to better use your

[14:06](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=846s) workflows?

[14:08](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=848s) So we'll do a quick demo here. Um it is

[14:11](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=851s) an let's think you have an agent you're

[14:13](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=853s) triaging like a CI build that went wrong

[14:15](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=855s) right um let's say you have 40 tool

[14:18](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=858s) tools that are available to this agent

[14:20](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=860s) you have your PR that went wrong um and

[14:22](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=862s) then you have your agent maybe it's

[14:23](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=863s) running PI durable on a durable object

[14:25](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=865s) says all of this is built on cloudflare

[14:28](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=868s) so this is the setup here tech typically

[14:30](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=870s) what you would do is you would take an

[14:32](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=872s) LLM and in the LLM would take a tool

[14:33](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=873s) make a tool call the tool call would go

[14:35](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=875s) back to the LLM the LM would make

[14:37](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=877s) another tool call etc etc until the

[14:39](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=879s) issue is resolved So this is like five

[14:41](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=881s) back and forths with GLM 5.3. You're

[14:44](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=884s) sending 40 tools every single time and

[14:47](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=887s) maybe you're blowing up the context,

[14:48](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=888s) right? Because you're sending the same

[14:49](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=889s) kind of inputs back and forth to the

[14:51](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=891s) LLM. And so what if we augment this with

[14:54](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=894s) system one models

[14:57](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=897s) with system one models? Uh this could

[14:59](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=899s) look a lot different. And so let's say

[15:01](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=901s) we were we want speed. So we pick cleft

[15:03](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=903s) flash. Cle can actually help you prune

[15:05](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=905s) your tool list. Maybe it only needs 10

[15:07](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=907s) out of the 40 tools that are available.

[15:09](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=909s) So you only need to pick 10 of those.

[15:10](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=910s) Then let's say you take cleric and you

[15:13](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=913s) use it to extract the values from the

[15:15](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=915s) input. So it can get the PR number

[15:17](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=917s) without reasoning and thinking about it

[15:18](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=918s) too long. Um and then let's say you just

[15:20](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=920s) you know orchestrate some code here to

[15:22](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=922s) execute these API calls and uh you can

[15:25](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=925s) actually just you know get those answers

[15:27](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=927s) back. Then you ask cleric again um to

[15:29](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=929s) pull the data from the logs. So normally

[15:31](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=931s) when you're using with working with an

[15:33](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=933s) LLM you probably just paste in all of

[15:35](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=935s) the logs right like all 300 600 lines of

[15:37](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=937s) logs. But Cleric can actually just go

[15:39](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=939s) through and read those and say, "Here's

[15:41](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=941s) the exact error. Here's the error

[15:43](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=943s) message. Here are the lines of code it's

[15:45](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=945s) affecting." And you're basically

[15:46](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=946s) shrinking your context a lot. And then

[15:48](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=948s) finally, you use an LLM to actually do

[15:50](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=950s) take action and um make decisions and

[15:54](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=954s) take action and extract values all

[15:56](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=956s) together. This same agent can run the

[15:58](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=958s) system one. So let's do a little bit of

[15:59](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=959s) a live demo. Let's see how it goes.

[16:02](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=962s) We're going to have to click run both

[16:03](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=963s) here. And this is a live demo. And uh I

[16:06](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=966s) will say that

[16:08](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=968s) Cloudflare our workers AI is uh has a

[16:12](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=972s) very dal usage pattern. So we're in the

[16:14](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=974s) middle of the workday. So we'll see how

[16:15](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=975s) this how this goes. But it'll give you

[16:17](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=977s) some illustrative example here of how it

[16:19](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=979s) goes. Uh and we're also dealing with

[16:21](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=981s) conference Wi-Fi. So so bear with me

[16:23](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=983s) here. All right. The system one model

[16:25](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=985s) side finished already and the all LLM

[16:28](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=988s) one is is going. So I think even

[16:30](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=990s) illustratively you can see that the uh

[16:33](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=993s) system one set of models is a lot faster

[16:36](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=996s) even by just this simple waterfall

[16:38](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=998s) chart. You can see that the system one

[16:39](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=999s) part takes so much less time than the uh

[16:42](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1002s) actual generation which is the purple

[16:44](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1004s) bars here. And I think they both ended

[16:46](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1006s) up getting to the answer at the end. So

[16:48](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1008s) the quality was not affected but it took

[16:51](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1011s) a lot less time. It was a lot cheaper.

[16:53](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1013s) Six LLM calls versus one. 40,000 LLM

[16:56](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1016s) tokens versus 1,800. And so you can see

[16:59](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1019s) how you can use these kind of system one

[17:01](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1021s) and system two models even in like

[17:03](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1023s) developer workflows in order to get you

[17:05](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1025s) to your answer faster.

[17:09](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1029s) So the same answer, but it took a

[17:11](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1031s) fraction of the LLM time and cost.

[17:13](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1033s) Right? I ran this when we were not doing

[17:15](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1035s) conference Wi-Fi, but we had about 9.2

[17:18](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1038s) seconds and 17.2 seconds on the LLM. It

[17:21](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1041s) was almost two times faster. It was 72%

[17:25](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1045s) less expensive. We shrunk our LLM calls

[17:28](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1048s) from five down to one and it was about

[17:30](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1050s) 94% less tokens. And so this is an

[17:34](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1054s) illustrative example of how you could be

[17:36](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1056s) using these system one and system 2

[17:38](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1058s) models in tandem. It's not intended to

[17:41](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1061s) completely replace your LLM usage, but

[17:43](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1063s) it can augment it and make it better by

[17:45](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1065s) making allowing you to free up time and

[17:48](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1068s) compute for your other more important

[17:50](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1070s) tasks here. And you can h now do you

[17:53](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1073s) know higher concurrency tasks because

[17:54](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1074s) these models are able and capable to do

[17:57](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1077s) so much more.

[17:59](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1079s) And so that was one illustrative

[18:00](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1080s) example. I just wanted to flash on the

[18:02](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1082s) screen really quickly as well. What else

[18:03](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1083s) are people building with cleft and

[18:04](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1084s) cleric right? There's a lot of um

[18:06](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1086s) routers that you can build and in making

[18:09](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1089s) decisions there. Um there's fraud that

[18:11](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1091s) we've been seeing a lot like spam or

[18:13](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1093s) fishing. It can make decisions on there.

[18:15](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1095s) With Cleric, you can use it to extract

[18:17](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1097s) data from like web pages or support

[18:19](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1099s) tickets and things like that. So, I'm

[18:21](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1101s) excited to see uh we actually have a new

[18:23](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1103s) launch coming out for Cleric. Uh we

[18:24](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1104s) released an early preview, but it's

[18:26](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1106s) coming out. So, I think these use cases

[18:27](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1107s) will grow as uh people are trying it out

[18:30](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1110s) more and more. But the idea is that

[18:32](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1112s) there's so much in the world. We're not

[18:34](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1114s) limited to just LLMs. Now, these new

[18:36](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1116s) paradigms have been introduced and I

[18:38](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1118s) think we should all take advantage of

[18:39](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1119s) that and try building with it.

[18:42](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1122s) And so we went backwards, we went

[18:44](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1124s) forwards. But I think the most important

[18:45](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1125s) thing here is that we go onwards, right?

[18:48](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1128s) We have to be very reactive in this

[18:50](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1130s) industry. Love it or hate it. Things

[18:53](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1133s) just change on a whim. You know, if we

[18:56](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1136s) as Cloudflare um back in the day said

[18:58](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1138s) our hypothesis was wrong, uh we have to

[19:01](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1141s) go and actually pivot and start serving

[19:04](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1144s) these giant LLMs in order to take

[19:06](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1146s) advantage of the fact that we want to be

[19:07](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1147s) an agent cloud and that it makes sense

[19:09](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1149s) for our story. when an east wing wind

[19:12](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1152s) comes and we need to um have decision

[19:15](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1155s) models because it fit perfectly with our

[19:17](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1157s) infrastructure story, we had to pivot

[19:19](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1159s) and be a neolab as well. So it's not

[19:21](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1161s) it's one thing to sit here and look back

[19:23](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1163s) but the more important thing is that we

[19:25](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1165s) took what we had in stride and moved

[19:27](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1167s) forwards.

[19:29](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1169s) So I'll leave you with one last quote

[19:30](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1170s) here

[19:33](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1173s) which is a story from tool story. Uh

[19:35](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1175s) remember then there's only one time that

[19:37](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1177s) is important now. It is most important

[19:39](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1179s) time because the only time when we have

[19:41](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1181s) any power and so I'll leave you with

[19:43](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1183s) this quote and a question of what are

[19:45](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1185s) you going to build today.
