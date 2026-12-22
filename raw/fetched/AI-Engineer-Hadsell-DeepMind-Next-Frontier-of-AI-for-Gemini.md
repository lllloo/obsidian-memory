---
title: "How Google DeepMind is researching the next Frontier of AI for Gemini — Raia Hadsell, VP of Research"
description: Raia Hadsell 介紹 DeepMind 的三個前沿方向：跨模態檢索的表徵、為不確定性建模的預測，以及會回應並記憶的生成世界
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/zZsTVBXcbow-google-deepmind-is-researching-next-frontier-ai
published: 2026-04-19
tags:
  - model-training
---

> [影片](https://www.youtube.com/watch?v=zZsTVBXcbow)，上架日以台灣時間計。場次：AI Engineer Europe 2026（2026-04-08 至 2026-04-10）。AI Engineer 官方閱讀頁由 defuddle 轉存，第 09 節與 Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=how-google-deepmind-is-researching-the-next-frontier-of-ai-for-gemini-raia-hadsell-vp-of-researc&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/zZsTVBXcbow/hqdefault.jpg)

## Slide chapters

21 slide and demo groups · Timestamps are approximate.

![AI Engineer Europe logo in white on a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/662e6feb7c6a5325ac062cc80d5ed3739650db14857eec00ce9d08ec5842de94.webp)

AI Engineer Europe 0:00 The AI Engineer Europe logo opens the session as the host introduces Raia Hadsell, VP of Research at Google DeepMind.

![Presenting sponsor Google DeepMind on a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/3a1da9c63a6fc33e6c0a820f29e72a18c4465c975be81a31960228eb282cbfe3.webp)

Presenting sponsor 0:05 Google DeepMind is the presenting sponsor.

![Platinum sponsors Braintrust, WorkOS and OpenAI on a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/58b108e6b4d864d88cadb326456d647157cb978b9dfa05abccde7a557dffcebd.webp)

Platinum sponsors 0:10 Braintrust, WorkOS and OpenAI are the platinum sponsors.

![Raia Hadsell's title slide, with a portrait and a collage of scientific and natural imagery.](https://assets.ai.engineer/sites/aiecode2025/sha256/04d78001033a18fe6e38d96d50770576694f31ccedbf14a5e0df0d817e3a878c.webp)

Frontier AI and the Future of Intelligence 0:50 Raia Hadsell introduces her talk after almost 13 years at DeepMind. Her title slide pairs her portrait with images of robotics, weather and nature.

![A watercolor tree accompanies DeepMind Frontier AI’s mission and three priorities: find root nodes, partner with the world, and solve problems worth solving.](https://assets.ai.engineer/sites/aiecode2025/sha256/8b5ff4156085d9acb90701b3e9c995bcdef2ccc752e7a882f0d1dd7807ffc8ec.webp)

DeepMind Frontier AI 3:18 Hadsell uses a tree to explain her search for root nodes: deep, unsolved problems whose solutions can enable downstream impact. Partners help find and solve them.

![Slide describing neurons that respond to a person or concept across modalities, alongside a neuron illustration.](https://assets.ai.engineer/sites/aiecode2025/sha256/52f8393e50701d79223a0ab224d3cfb1bcd69b97c54f9391cbe9ad4fa09d70cd.webp)

What is a Jennifer Aniston cell? 5:59 Hadsell uses Jennifer Aniston to illustrate how a small set of neurons can encode a person: her name, image, video or voice can activate the same cells, supporting recognition and retrieval.

![Slide connects concept-selective neurons with embedding layers and contrastive losses in AI models.](https://assets.ai.engineer/sites/aiecode2025/sha256/be95c36f96a9e185525697d0b39d12cf1234a5d0692c52e451b18ffcd70801fc.webp)

Jennifer Aniston cells and AI models 6:40 Hadsell connects concept-selective neurons to embedding models trained to encode concepts across modalities for retrieval and comparison. Contrastive losses organize those representations, which complement generative AI.

![Slide describes Gemini Embeddings 2 as an omnimodal, Gemini-derived representation function for retrieval.](https://assets.ai.engineer/sites/aiecode2025/sha256/d23c660131d81d7a3aabb98e0634132363c79c29c05724be3b19e249c7d0b00c.webp)

Gemini Embeddings 2 7:33 Hadsell introduces Gemini Embeddings 2 as an omnimodal, Gemini-derived representation function for retrieval. She describes embedding functions as a companion to generative AI: sometimes the task is retrieval rather than generation.

![Slide describing supported modalities, interleaved inputs, and flexible embedding dimensions.](https://assets.ai.engineer/sites/aiecode2025/sha256/171f340c851f690e3b3059ea1d1edf44177879c1f192c277ef299ca7bc8c738e.webp)

Gemini Embeddings 2: One Space to Rule Them All 8:59 Gemini Embeddings 2 combines modalities into one vector. Matryoshka representation learning allows a 256-dimensional retrieval sweep followed by re-ranking at 3,072 dimensions.

![Slide describing a unified semantic space for multimodal inputs, with an embedding model diagram.](https://assets.ai.engineer/sites/aiecode2025/sha256/d69b74f7e430e6f73f689b63153ad371cb4e89081b41fcc6f512e3afe925dedf.webp)

Gemini Embedding 2 9:27 Gemini Embedding 2 maps text, images, video, audio and PDFs into one semantic space. The diagram shows these inputs passing through an embedding model into a shared space. The model launched in preview on Vertex and the Gemini API.

![Dark image of raindrops making ripples on water.](https://assets.ai.engineer/sites/aiecode2025/sha256/20d01ac085ba9e35c9edce09f7f29e9f065375651f2d8ef4285f1554d9637863.webp)

Rainfall 10:00 A Met Office scientist asked whether AI could predict rainfall better than physics-based models, prompting Hadsell to bring the problem to DeepMind.

![GraphCast slide describing global forecasts up to 15 days, with an atmospheric grid and maps of wind, temperature, and humidity.](https://assets.ai.engineer/sites/aiecode2025/sha256/f96ccbe3e2481521fe5bbec0298cf91c131948c8e2b219ef7eaabdb28926da79.webp)

GraphCast (2024): Solving Global Weather Forecasting with AI 11:06 GraphCast uses a spherical graph neural network to predict the atmosphere worldwide up to 15 days ahead. The maps show wind speed, temperature and humidity—three of 100 predicted variables.

![GenCast slide explains forecast uncertainty and probabilistic sampling, illustrated by a distribution and multiple forecast paths.](https://assets.ai.engineer/sites/aiecode2025/sha256/5e5cd9ac4216c7354edf264dc3e688f95092ca6bc4694a5e1e171635dba7f22a.webp)

GenCast: Probabilistic Weather Forecasting 12:42 GenCast samples multiple possible forecasts to represent uncertainty. The spread matters especially at the tails, where users need to assess the risk of extreme weather.

![GenCast outperforms gold-standard forecasts on 97% of evaluations and takes eight minutes on a single chip versus hours on a supercomputer.](https://assets.ai.engineer/sites/aiecode2025/sha256/739983282f7b3303ff00fcaa3bca4397f4903e34f6ba82bbf6e580b850f1566c.webp)

GenCast accuracy and speed 13:13 GenCast outperformed gold-standard forecasts in 97% of evaluations. Hadsell says the comparison covered 1,300 benchmarks, and a 15-day forecast took eight minutes on one chip versus hours on a supercomputer.

![Diagram of FGN cyclone predictions, wind probability maps and hurricane forecasting news coverage.](https://assets.ai.engineer/sites/aiecode2025/sha256/6ced9a8bda0233425d7c9f73a4ea2623a5259f40d82a2e31e93bd4c5350ecb3f.webp)

Functional Generative Network for cyclones 13:42 FGN directly predicts cyclone tracks and wind speeds. The diagram turns 1,000 forecasts into four-day probabilities for three wind thresholds.

![Timeline of Atari, Go, StarCraft and MuJoCo research, with game and robotics examples.](https://assets.ai.engineer/sites/aiecode2025/sha256/4f8772c6082a92a4edcc0106eaf5e80ea0fd1911ea51a0b93360a73c3168b905.webp)

Games & Simulation for AGI Research 15:04 Hadsell traces world models back to DeepMind’s work on Atari, Go, StarCraft and MuJoCo robotics, then describes a shift from training agents toward creating environments.

![Veo slide describes video generation as non-interactive and not real-time, with photorealistic and non-photorealistic domains; the video area shows an error symbol.](https://assets.ai.engineer/sites/aiecode2025/sha256/91fceb327b76aad3d55efa548dc064ad59881ad3ccf26db8c502e747129ea013.webp)

Veo 16:32 Veo simulates real-world phenomena across photorealistic and non-photorealistic styles, but the slide marks it as neither interactive nor real-time. The video area shows an error symbol.

![Genie 3 slide lists interactive environments, long-horizon memory and promptable world events, with memory highlighted.](https://assets.ai.engineer/sites/aiecode2025/sha256/cb642bf92d4e6283fc58b9589b0d8cb517f52a241ca82f507435d149f652fe6f.webp)

Genie 3: Long Horizon & Memory 18:17 Genie 3 generates interactive 720p environments over multiple minutes. Hadsell describes flying back to a previously seen structure that the world remembers.

![Genie 3 slide highlights promptable world events and describes keyboard navigation and image or text prompting.](https://assets.ai.engineer/sites/aiecode2025/sha256/de181990924e65199fffcb8802810fc29c29a709e2407962c95f66ca2e614380.webp)

Genie 3: Promptable World Events 18:48 Genie 3 combines keyboard navigation with image or text prompts, letting users prompt a world while they are in it.

![Dark slide displaying the prompt: A person in a chicken suit runs by.](https://assets.ai.engineer/sites/aiecode2025/sha256/162d9437333d5c7d531ca072dbb4d6720bc2b2dac6c58f0dab829daa0bc9860c.webp)

Promptable World Event Example 19:08 Hadsell prompts the world she is navigating with “A person in a chicken suit runs by” and describes the world changing in response.

![Closing slide thanking the audience and announcing a 9 a.m. Gemma 4 session with DevX lead Omar Sanseviero, alongside a collage of scientific images.](https://assets.ai.engineer/sites/aiecode2025/sha256/53e7c700569e8f84870d0391e1cc3dddf7422e4ee4a61e23787e9b10adce719a.webp)

Thank you and Gemma 4 announcement 20:11 Hadsell closes by inviting the audience to hear DevX lead Omar Sanseviero discuss Gemma 4 tomorrow at 9 a.m.

Read the talk

## How Google DeepMind is researching the next Frontier of AI for Gemini

Raia Hadsell traces three directions for frontier AI: representations that retrieve across modalities, forecasts that model uncertainty, and generated worlds that respond and remember.

From a talk by [Raia Hadsell](https://ai.engineer/speakers/raia-hadsell)

Before you start: Basic familiarity with neural networks and vector similarity will help with the embedding example; the forecasting and world-model mechanisms are explained as they arise.

At a glance

### Ideas worth remembering

- Gemini Embedding 2 puts audio, images and text in the same semantic space, avoiding a separate step that maps representations together and can lose information.
- DeepMind’s Functional Generative Network predicts cyclone tracks, wind speeds and eye formation directly, eliminating the need to run a separate cyclone detector on a general weather forecast.
- Test a world model’s spatial memory by retracing a route and checking whether the starting point has changed. In Genie 3, the starting point looked unchanged after an origami lizard ran in one direction for a minute and returned.

01 [0:44 ↗](https://www.youtube.com/watch?v=zZsTVBXcbow&t=44s)

### A research path from philosophy to neural networks

What comes next for intelligence when the research agenda extends beyond language models? Raia Hadsell approaches that question through a career that began outside computer science. At the time of the talk, she describes almost 13 years at DeepMind and a role as a UK AI ambassador, helping connect government, academia and industry.

Her undergraduate work in the 1990s was in philosophy of religion. In the 2000s, she moved into computer science and completed her PhD with Yann LeCun, studying convolutional networks and neural networks for robots. In the following decade, she joined a DeepMind of roughly 30–40 people, working on Atari, Go, StarCraft and robotics. She now helps lead approximately 1,200 scientists and engineers across 10 labs. That trajectory connects the three research areas that follow: learning representations, predicting physical systems and building environments in which agents can act.

![Four images labeled by decade show a classical bust, a street with a small vehicle, colorful game screens, and a seated woman.](https://ai.engineer/api/talk-essay-media/5d1f8a697c6222f4a83340650ded98d25b9d3f004ae969dcedbe811b9c3527db)

A four-decade introduction, from the 1990s to the 2020s.

[0:44](https://www.youtube.com/watch?v=zZsTVBXcbow&t=44s) [0:58](https://www.youtube.com/watch?v=zZsTVBXcbow&t=58s)

02 [3:11 ↗](https://www.youtube.com/watch?v=zZsTVBXcbow&t=191s)

### Find the root problem

The immediate questions include which architectures should come next for **Gemini**, which problems AI can uniquely address, and how advances will change human and robotic intelligence as well as artificial intelligence. The research target is broader than a better model in isolation: people and the systems around them change as the technology changes.

Hadsell describes the approach as looking for **root nodes**. A foundational unsolved problem can support many downstream applications once it is resolved. Partners help both identify those problems and carry the resulting capabilities into practical uses. The selection criterion is also a responsibility: building AI for humanity’s benefit means choosing problems worth solving. Embeddings, weather forecasting and world models are three examples of this agenda that are not directly about language models.

[3:11](https://www.youtube.com/watch?v=zZsTVBXcbow&t=191s) [3:27](https://www.youtube.com/watch?v=zZsTVBXcbow&t=207s)

03 [5:18 ↗](https://www.youtube.com/watch?v=zZsTVBXcbow&t=318s)

### Recognize the concept, not just its presentation

Suppose you hear the name Jennifer Aniston, see her picture, watch a video of her or recognize her voice. The sensory inputs differ, but the person you recognize is the same. Hadsell introduces the neuroscience analogy of a Jennifer Aniston cell: not necessarily one neuron, but a small set of neurons responding to a particular person, thing or place. In her account, that representation is robust across modalities and supports rapid recognition, retrieval and comparison.

An **embedding model** aims for a related property in an artificial neural network. It encodes inputs into representations whose relationships remain useful when the presentation changes. The important output is not a newly generated description; it is a representation that lets a system compare inputs and retrieve relevant material.

**Contrastive losses** train those relationships, encouraging related examples to have compatible representations and distinguishing them from unrelated examples. Hadsell connects this to her PhD work on Siamese neural networks, an early approach to learning comparisons between inputs. The resulting capability complements generative AI: sometimes the next operation should generate something new, and sometimes it should retrieve something that already exists.

[5:18](https://www.youtube.com/watch?v=zZsTVBXcbow&t=318s) [5:31](https://www.youtube.com/watch?v=zZsTVBXcbow&t=331s)

04 [7:33 ↗](https://www.youtube.com/watch?v=zZsTVBXcbow&t=453s)

### One semantic space, adjustable vector sizes

[**Gemini Embedding 2**](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-embedding-2/) brings that idea to a model derived from Gemini and described by Hadsell as fully omnimodal. A unified semantic space removes the need to build separate representations for audio, vision and text and then map them together afterward. The intended benefit is an end-to-end representation that preserves information otherwise lost at those joining steps.

Hadsell describes a single vector representing up to 8K text tokens, 128 seconds of video, 80 seconds of audio or a full PDF, for retrieval, querying and agentic logic. For implementation, the March 2026 launch announcement specifies 8,192 text tokens, 120 seconds of video and PDFs of up to six pages; it does not establish the spoken 80-second audio limit. Those published limits should govern input preparation rather than the broader spoken account.

[**Matryoshka Representation Learning**](https://arxiv.org/abs/2205.13147), or MRL, makes the representation’s size adjustable. The same network learns nested representations, so a shorter prefix can support an inexpensive retrieval pass and additional dimensions can support a more expressive comparison. Hadsell’s example starts with 256 dimensions and then expands. This means using more coordinates from the learned representation—not recovering coordinates that were discarded when only a short vector was stored.

A retrieval implementation can therefore keep full vectors available while using their first 256 coordinates to shortlist candidates. This Python example takes already-computed MRL embeddings, normalizes the chosen coordinates for cosine similarity, and reranks the shortlist using the full representation:

python

```python
from math import sqrt

def cosine(a: list[float], b: list[float]) -> float:
    if len(a) != len(b):
        raise ValueError("Vector dimensions must match")
    norm_a = sqrt(sum(x * x for x in a))
    norm_b = sqrt(sum(x * x for x in b))
    if norm_a == 0 or norm_b == 0:
        raise ValueError("Cannot compare a zero vector")
    return sum(x * y for x, y in zip(a, b)) / (norm_a * norm_b)

def retrieve(
    query: list[float],
    documents: dict[str, list[float]],
    shortlist_size: int = 20,
    limit: int = 5,
) -> list[str]:
    if len(query) < 256:
        raise ValueError("Expected at least 256 dimensions")
    if any(len(vector) != len(query) for vector in documents.values()):
        raise ValueError("All embeddings must have matching dimensions")
    if not 0 < limit <= shortlist_size:
        raise ValueError("Require 0 < limit <= shortlist_size")

    shortlist = sorted(
        documents,
        key=lambda key: cosine(query[:256], documents[key][:256]),
        reverse=True,
    )[:shortlist_size]
    return sorted(
        shortlist,
        key=lambda key: cosine(query, documents[key]),
        reverse=True,
    )[:limit]
```

Only shortlisted documents receive the full-dimensional comparison. The richer pass cannot rescue a candidate excluded by the first pass, so shortlist size remains a retrieval-quality choice.

The broader aim is a shared semantic space that is both useful and economical to search. Hadsell describes the model’s quality as state of the art, without presenting a numerical embedding benchmark in this talk. Its role in the research agenda is clear: strong retrieval is a companion capability to strong generation.

[7:33](https://www.youtube.com/watch?v=zZsTVBXcbow&t=453s) [7:44](https://www.youtube.com/watch?v=zZsTVBXcbow&t=464s)

05 [10:00 ↗](https://www.youtube.com/watch?v=zZsTVBXcbow&t=600s)

### Learn to predict the atmosphere

The weather work began with a concrete question from a scientist at the UK Met Office: could AI predict rainfall better than physics-based models? Hadsell took the question back to DeepMind. Atmospheric simulation is difficult, but the team had a substantial learning substrate: four decades of global weather data. That made forecasting a tractable neural-network problem even though the underlying physical system remained complex.

[**GraphCast**](https://deepmind.google/blog/graphcast-ai-model-for-faster-and-more-accurate-global-weather-forecasting/) predicts atmospheric conditions around the globe. Hadsell describes a horizon of up to 15 days; the original GraphCast release documents a 10-day horizon. Its architecture uses a spherical graph neural network, which she illustrates as a structure surrounding Earth and representing the atmosphere from the surface into the lower stratosphere.

The model takes atmospheric state as input and predicts the next state **autoregressively**: predictions become inputs for subsequent forecast steps. Hadsell describes roughly 100 atmospheric variables, with wind speed, temperature and humidity as examples. The globe and three maps on the slide make the scope tangible: this is a prediction of a changing global field, not a single temperature or a text answer about tomorrow’s weather.

![GraphCast slide lists atmospheric prediction and traditional solver characteristics beside a gridded globe, with three colored world maps below.](https://ai.engineer/api/talk-essay-media/0571b8fd0a99691adef40c89f75e1e8054eeec86badae0807e81cefac20a3d13)

GraphCast forecasting overview with a spherical grid and three atmospheric maps.

[10:00](https://www.youtube.com/watch?v=zZsTVBXcbow&t=600s) [10:24](https://www.youtube.com/watch?v=zZsTVBXcbow&t=624s)

06 [11:42 ↗](https://www.youtube.com/watch?v=zZsTVBXcbow&t=702s)

### From a hurricane track to a distribution of risks

The Hurricane Lee demonstration follows a storm through the Atlantic: it pauses, turns north, accelerates and reaches Nova Scotia. Hadsell introduces it with a late-2024 reference, but the documented event was in September 2023. The animation shows nine days of the graph model’s predicted movement.

For Hurricane Lee, Hadsell reports that GraphCast pointed to Nova Scotia about nine days before landfall, while conventional forecasts settled on the province about six days ahead. Lee [had become a post-tropical cyclone before it made landfall](https://www.nhc.noaa.gov/data/tcr/AL132023_Lee.pdf#page=1).

The next model, [**GenCast**](https://deepmind.google/blog/gencast-predicts-weather-and-the-risks-of-extreme-conditions-with-sota-accuracy/), retains a mesh-based approach but makes the forecast **probabilistic**. Weather is chaotic, so the goal is not only to identify a likely outcome. A useful forecast must also describe the tails of the distribution—the less likely outcomes that may carry severe consequences. Producing possible futures makes that uncertainty available for weather prediction and decisions about risk.

Hadsell summarizes GenCast’s accuracy as winning 97% of approximately 1,300 comparisons. The published evaluation is more precise: GenCast outperformed ECMWF ENS on 97.2% of 1,320 variable-and-lead-time targets, using 2019 test data after training through 2018. This measures performance across evaluation targets, not the percentage of individual forecasts that were correct.

The reported eight-minute runtime on one Cloud TPU v5 is for one 15-day ensemble member, not the full ensemble. Hadsell contrasts this with hours on a large supercomputer for conventional forecasting. The computational difference matters alongside accuracy: a probabilistic forecast requires multiple members to represent alternative futures, so the cost of producing each member affects what can be run operationally.

[11:42](https://www.youtube.com/watch?v=zZsTVBXcbow&t=702s) [12:00](https://www.youtube.com/watch?v=zZsTVBXcbow&t=720s)

07 [13:37 ↗](https://www.youtube.com/watch?v=zZsTVBXcbow&t=817s)

### Make the cyclone a direct prediction target

The next change concerns what the network is trained to predict. Hadsell introduces **FGN**, which she expands as Functional Generative Network. Rather than predicting the weather and then attaching a cyclone detector as post-processing, this model incorporates cyclone recognition, categorization, trajectory, wind speed and eye formation directly into training.

| Approach | Prediction path |
| --- | --- |
| Weather forecast plus detector | Predict atmospheric conditions, then detect cyclones |
| Direct cyclone training | Train for cyclone properties within the network |

The distinction is where the application’s target enters the system. In the second approach, identifying and characterizing the cyclone is part of what the network learns to do, rather than only an interpretation of its output afterward.

Hadsell reports that the US National Hurricane Center has already used the model and is enthusiastic about the advantage it offers. Her account does not specify whether that use is experimental or part of routine operations. Worldwide adoption remains a hope for the coming years.

[13:37](https://www.youtube.com/watch?v=zZsTVBXcbow&t=817s) [13:53](https://www.youtube.com/watch?v=zZsTVBXcbow&t=833s)

08 [14:33 ↗](https://www.youtube.com/watch?v=zZsTVBXcbow&t=873s)

### Generate the environment, not just train the agent

World models emerge from a different strand of DeepMind’s history: Atari, Go, StarCraft and MuJoCo-type environments for robotics. Those settings let researchers study an agent’s actions and their consequences. Over time, the question widened from how to train the agent to how to create an effectively unbounded supply of environments for it.

**Genie 1** provided an early version of that capability. A requested world became a short 2D platformer environment that responded to left and right controls and allowed the player to jump around. Its worlds lasted only a few seconds, but their variety and responsiveness justified scaling the data, improving the method and training again on 3D games.

**Genie 2** extended the idea into 3D. Its environments were interactive, but interaction was too slow to be real time, and their appearance did not yet reach realistic, high-definition quality.

| Model | Generated environment | Limitation described in the talk |
| --- | --- | --- |
| Genie 1 | Varied, controllable 2D platformers | Lasted only a few seconds |
| Genie 2 | Interactive 3D worlds | Slow interaction; limited realism |

The progression separates several requirements that can otherwise collapse into the word “generation”: diversity, responsiveness, dimensionality and visual quality each have to improve.

Hadsell then introduces **Veo 3** as a turning point before moving to the newer world demonstrations. She does not give a Veo-to-Genie integration recipe; the emphasis shifts to what the generated environments now let a person do.

[14:33](https://www.youtube.com/watch?v=zZsTVBXcbow&t=873s) [14:51](https://www.youtube.com/watch?v=zZsTVBXcbow&t=891s)

09 [16:38 ↗](https://www.youtube.com/watch?v=zZsTVBXcbow&t=998s)

### A body inside the generated scene

The first request is a world in which the user walks down a muddy lane in Kent. It resembles somewhere near Hadsell’s home. Looking down reveals a body, and moving forward affects the water. Hadsell interprets this as more than reproducing the appearance of a lane: the model also produces aspects of engaging with that environment.

The next example switches from walking to skiing. The first-person view includes gloved hands and ski tips beneath a snowy slope and distant peaks. The change illustrates the breadth of interaction the system is being asked to support: a generated world needs to respond to how a participant moves through it, not merely offer different scenery.

![Gloved hands and ski tips appear below a snowy slope, distant mountain peaks, and a directional control indicator.](https://ai.engineer/api/talk-essay-media/97d453152dc7970c720f907105242f7131fda03f7e69eec2745aa4d22c71e134)

A first-person skiing demonstration in a snowy mountain landscape.

10 [17:39 ↗](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1059s)

### Extend a video into a world that remembers

The next demonstration begins with an artist’s short video. Its on-screen label changes from Original to Genie as [**Genie 3**](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/) continues the scene into an environment the user can explore. The artist supplied only the first few seconds; the generated continuation allows flight through the world.

Interaction includes bouncing off a structure, moving away and returning to it. In the selected frame, an orange aircraft approaches a large blue ring over a green landscape. The significant behavior is the ability to revisit the structure: an explorable environment needs previously encountered places to remain available as the viewpoint changes.

![An orange aircraft faces a large blue ring above a green landscape, with Genie 3 text and an upward-arrow indicator.](https://ai.engineer/api/talk-essay-media/50fed4e394a28ac7d15c1cfb94542bd1c5c3fbcfbd6cbe50df005d3171e9d032)

The Genie 3 flight demonstration approaches a large ring-shaped structure.

The memory test becomes more explicit with the prompt, “I'm an origami lizard in an origami world.” Hadsell describes running in one direction for a minute, returning to the starting point and finding the environment as it was before. This example tests **spatial consistency** alongside visual quality and control. The Genie 3 announcement describes consistency over a few minutes, so the demonstration supports a bounded memory capability rather than indefinite persistence.

[17:39](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1059s) [17:52](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1072s)

11 [18:50 ↗](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1130s)

### Change the world while someone is inside it

The final demonstration adds another kind of control: prompting the world during interaction. It begins with a walk in London, near the DeepMind office. Hadsell then supplies additional prompts and changes the environment repeatedly while remaining inside the experience. The world is no longer determined solely by the request that started it.

That suggests a different form of multiplayer interaction: one person could adversarially prompt another person’s world, altering the experience as they play. Hadsell presents this as a possible new gaming format. The educational possibility follows from the same capability—entering a world in order to learn about it, with the environment itself becoming part of the learning experience. Both are prospective applications of the demonstrated control.

Hadsell closes by pointing to a talk the following morning from her colleague Omar about **Gemma 4**, returning explicitly to language models after an agenda built around retrieving, forecasting and interacting.

[18:50](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1130s) [18:59](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1139s)

### Resources

#### From the talk

- [Gemini Embedding 2 launch announcement](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-embedding-2/) Article [7:33](https://www.youtube.com/watch?v=zZsTVBXcbow&t=453s) 2026-03-10
	Introduces unified embeddings for text, images, video, audio and PDFs, with launch limits and links to developer tools.
- [Matryoshka Representation Learning](https://arxiv.org/abs/2205.13147) Paper [9:00](https://www.youtube.com/watch?v=zZsTVBXcbow&t=540s) 2022-05-26
	Explains nested embedding dimensions and retrieval that uses smaller vectors for shortlisting before richer reranking.
- [GraphCast: Global weather forecasting](https://deepmind.google/blog/graphcast-ai-model-for-faster-and-more-accurate-global-weather-forecasting/) Article [10:56](https://www.youtube.com/watch?v=zZsTVBXcbow&t=656s) 2023-11-14
	Explains GraphCast's global forecasting approach and the historical Hurricane Lee example.
- [GenCast: Probabilistic weather forecasting](https://deepmind.google/blog/gencast-predicts-weather-and-the-risks-of-extreme-conditions-with-sota-accuracy/) Article [12:39](https://www.youtube.com/watch?v=zZsTVBXcbow&t=759s) 2024-12-04
	Introduces ensemble forecasts and explains the reported accuracy comparison and per-member computation time.
- [Genie 3: A new frontier for world models](https://deepmind.google/blog/genie-3-a-new-frontier-for-world-models/) Article [17:39](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1059s) 2025-08-05
	Describes real-time generated environments and the model's announced resolution, frame rate and consistency horizon.

#### Further reading

- [AI for tropical cyclone prediction](https://deepmind.google/blog/how-were-supporting-better-tropical-cyclone-prediction-with-ai/) Article 2025-06-12
	Introduces Weather Lab and experimental cyclone forecasting evaluated on historical storm observations.

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=zZsTVBXcbow&t=0s) [upbeat music] Our next speaker is VP of Research at Google DeepMind.

[0:19](https://www.youtube.com/watch?v=zZsTVBXcbow&t=19s) Please join me in welcoming to the stage Raia Hadsell. [upbeat music] [clapping]

[0:34](https://www.youtube.com/watch?v=zZsTVBXcbow&t=34s) Hello, everyone. Wonderful. Uh, what a lovely full room and good smiles. I heard the, uh, dig on Google there at the end. [laughing] I, I d- I did catch that.

[0:44](https://www.youtube.com/watch?v=zZsTVBXcbow&t=44s) Um, so my name is Raia Hadsell. Uh, I've been a part of, uh, DeepMind, uh, for the last, uh, almost 13 years, and I'm very happy to have AI Engineer come here to London.

[0:58](https://www.youtube.com/watch?v=zZsTVBXcbow&t=58s) I'm also, uh, very proud this year to be, uh, a UK AI ambassador, so I help the government, um, academia, industry sort of bridge those, those gaps. Um, and, uh, yes, I'm [REDACTED:origin] by birth, but I've been here for long enough, um, that I can count myself among the proud [REDACTED:origin] as well.

[1:20](https://www.youtube.com/watch?v=zZsTVBXcbow&t=80s) So I'm going to talk a little bit about frontier AI and the future of intelligence.

[1:26](https://www.youtube.com/watch?v=zZsTVBXcbow&t=86s) Uh, to start, a little bit of a, of a longer, um, introduction to who I am. Uh, it's good to be as old as I am. You get to look at this by the decades.

[1:35](https://www.youtube.com/watch?v=zZsTVBXcbow&t=95s) So in the '90s, I did my undergraduate degree in philosophy of religion. Um, was definitely not a, not a computer scientist yet. Um, uh, but I really enjoyed it, before you ask.

[1:50](https://www.youtube.com/watch?v=zZsTVBXcbow&t=110s) Uh, uh, yes, I learned a lot, and I'm glad that I did it. And no, it hasn't been very useful since. [laughing]

[1:57](https://www.youtube.com/watch?v=zZsTVBXcbow&t=117s) Um, in the 2000s, I did a bit of a pivot, uh, moved into computer science, uh, after some, some good advice from those close to me, and spent my PhD years in New York City working on, uh, convolutional networks, neural networks for robots, uh, with, uh, with Yann LeCun.

[2:17](https://www.youtube.com/watch?v=zZsTVBXcbow&t=137s) Uh, just a lot of fun. Um, I then in the 2010s made the decision to join a small group of, uh, curious, um, scrappy, uh, individuals working at DeepMind.

[2:32](https://www.youtube.com/watch?v=zZsTVBXcbow&t=152s) Um, it was a group of about, um, uh, 30, 40 people at the time. And, uh, we spent the rest of that decade working on things like Atari video games, uh, Go, StarCraft, and some robotics.

[2:46](https://www.youtube.com/watch?v=zZsTVBXcbow&t=166s) Um, a lot of fun. And, um, uh, now I am a VP, uh, within DeepMind. I help run about a group of about 1,200 scientists and engineers, um, across 10 labs.

[3:03](https://www.youtube.com/watch?v=zZsTVBXcbow&t=183s) Um, um, and, uh, we're working on a lot of different things. I'll tell you about three of those.

[3:11](https://www.youtube.com/watch?v=zZsTVBXcbow&t=191s) Um, so first, uh, frontier AI is, uh, an area where, um, we really are trying to make sure that we are staying in the front. So we're thinking about what are the next architectures that we're going to use for Gemini?

[3:27](https://www.youtube.com/watch?v=zZsTVBXcbow&t=207s) What are the next problems that only AI, uh, can really address? Um, and how are we going to build the future of intelligence? And that's thinking not just about artificial intelligence, but it's create the future of human intelligence as well, and even robotics intelligence as well.

[3:47](https://www.youtube.com/watch?v=zZsTVBXcbow&t=227s) Um, we are all on this, uh, journey together, and I think that it's important to think about how, how humans change as well as the technology. Um, our approach, we look for root nodes.

[3:59](https://www.youtube.com/watch?v=zZsTVBXcbow&t=239s) You know, we're not gonna waste time on the leaves. We're gonna really find for a big problem space that hasn't been solved, what are-- how deep can we go?

[4:08](https://www.youtube.com/watch?v=zZsTVBXcbow&t=248s) Find the deepest problems and solve those in order to then enable, um, a lot of downstream stream impact. Um, we partner, you know, really with the world. I really think about it very broadly and think about who are the partners that can help us find those root nodes and solve those problems, and also atta- you know, bring

[4:29](https://www.youtube.com/watch?v=zZsTVBXcbow&t=269s) it to the, to the leaf nodes, and solving problems that are worth solving. Um, the motto or the mission of DeepMind, um, is to build AI responsibly, uh, for the benefit of humanity, so I really take that seriously.

[4:43](https://www.youtube.com/watch?v=zZsTVBXcbow&t=283s) We want to build pro- build-- uh, solve problems that are worth solving. Um, all right. So, uh, we work in a lot of different areas within frontier AI, um, in DeepMind.

[4:54](https://www.youtube.com/watch?v=zZsTVBXcbow&t=294s) These are sort of some of the different, uh, categories. I'm not gonna tell you about all of them, so you can, uh, just, uh, maybe keep those a mystery.

[5:04](https://www.youtube.com/watch?v=zZsTVBXcbow&t=304s) Um, but I'll just pick out a couple. So first, in advanced models, um, I actually wanted to, uh, bring up, uh, an embedding model. So the theme of this talk overall is things that are not directly language models.

[5:18](https://www.youtube.com/watch?v=zZsTVBXcbow&t=318s) Um, and in the modeling space, I wanted to talk about embedding models. To start that out, I'll ask if anyone knows what a Jennifer Aniston cell is.

[5:31](https://www.youtube.com/watch?v=zZsTVBXcbow&t=331s) Aha, I got a few neuroscience-- neuroscientists in the room. So this is actually a concept from neuroscience, um, where we've discovered that, uh, there are not just a single cell, but a small number of neurons that will encode for a specific thing, as in a specific person, and that those combinations of neurons that only activate for that

[5:55](https://www.youtube.com/watch?v=zZsTVBXcbow&t=355s) one person or that one thing or that one place. Those cells are actually very robust. They, uh, activate regardless of modality. Um, and this is used by the brain very, very, very fast retrieval for recognition, um, and for comparison functions.

[6:14](https://www.youtube.com/watch?v=zZsTVBXcbow&t=374s) Uh, so that means that when I say the name Jennifer Aniston, or if I showed you a picture or a video, or if you even heard her voice, if you knew her, if you were enough of a fan, then those-- all those different modalities lead to the same set of cells activating.

[6:30](https://www.youtube.com/watch?v=zZsTVBXcbow&t=390s) Um, so we want that in a, uh, artificial neural network, um, for the same reason. We want fast retrieval, recognition, and comparison. Um, and so we can train what's called an embedding model, uh, in order to encode for those concepts, in order to be more robust, um, to different, uh, different ways the information can be presented, um,

[6:55](https://www.youtube.com/watch?v=zZsTVBXcbow&t=415s) and to be very, very good at sort of understanding what is the comparison between these different activations. Use contrastive losses. One of the reasons why I like this space is that because I did my PhD work in part looking at Siamese neural networks, which was an early way of understanding what is a contrastive loss function.

[7:17](https://www.youtube.com/watch?v=zZsTVBXcbow&t=437s) Um, and so these, these embedding, uh, uh, functions are really critical companion to generative AI. Sometimes we want to generate, sometimes we want to retrieve.

[7:33](https://www.youtube.com/watch?v=zZsTVBXcbow&t=453s) Um, so the group at Google has been working on this for a long time, and just recently we've actually released Gemini Embedding 2. So this is exciting to me because it really is sort of the, the ideal.

[7:44](https://www.youtube.com/watch?v=zZsTVBXcbow&t=464s) It is fully omnimodal. Um, it uses, uh, uh, it's derived from Gemini. Um, so it's got sort of that level of, of knowledge and understanding of the world. And it is-- and it allows extremely, extremely good retrieval.

[8:02](https://www.youtube.com/watch?v=zZsTVBXcbow&t=482s) Um, uh, in a little bit more, more detail then, um, why is it good that it is unified and multimodal? It means that you don't have to have different steps to try to bring things together and ma-map them together.

[8:17](https://www.youtube.com/watch?v=zZsTVBXcbow&t=497s) You can be truly end to end and not lose information by trying to combine audio information, visual information, text information together. Um, so you can get a single vector that represents text, uh, uh, up to eight thousand, eight K tokens, um, uh, a hundred and twenty-eight seconds of video, eighty seconds of

[8:41](https://www.youtube.com/watch?v=zZsTVBXcbow&t=521s) audio, um, and a full PDF. And together that can give you a lot of information. You can then use that, um, to be able, uh, to use it for retrieval, um, uh, for, for, for querying, um, for agentic logic and other things.

[9:00](https://www.youtube.com/watch?v=zZsTVBXcbow&t=540s) Um, we also use something called the matri- Matryoshka Representation Learning, MRL, um, and that allows us to have dif-- be able to have the same network but represent different, uh, dimensions.

[9:13](https://www.youtube.com/watch?v=zZsTVBXcbow&t=553s) So for instance, you could start out doing a retrieval, uh, using only, uh, two hundred and fifty-six dimensions for your embedding, and then you can expand that to get to more expressiveness.

[9:26](https://www.youtube.com/watch?v=zZsTVBXcbow&t=566s) Um, so, uh, this also-- this gives us-- we can demonstrate that we have-- this allows us to have a unified, um, semantic space, um, and really state-of-the-art quality. Uh, so, um, uh, just something that's come out recently that I think should-- it doesn't get talked about quite as often as language models, but it's really important as that,

[9:48](https://www.youtube.com/watch?v=zZsTVBXcbow&t=588s) uh, companion, I think. All right. Next, I wanted to quickly talk about another thing that is not a language model. This is not a language model at all. There's no language involved.

[10:00](https://www.youtube.com/watch?v=zZsTVBXcbow&t=600s) Um, and this is work that we've done on the weather. Uh, in London, it rains a lot. Um, and a few years ago, there was a, um, uh, a informatics, uh, scientist at the Met Office, Meteorological Office for the UK, the UK's weather agency, that said, "Can you predict better rainfall than our physics-based models, um, using AI?"

[10:24](https://www.youtube.com/watch?v=zZsTVBXcbow&t=624s) And I said, "I don't know. Interesting problem. Let me take this back to the team." Took this back to the team, um, at DeepMind. We started working on this, and we discovered, yes, you know what?

[10:35](https://www.youtube.com/watch?v=zZsTVBXcbow&t=635s) Predicting the weather, even though it is a very, very hard problem using a physics simulation of the atmosphere, is actually quite tractable for neural network models, given that we have forty years of data, forty years of global data on what the weather is.

[10:56](https://www.youtube.com/watch?v=zZsTVBXcbow&t=656s) Um, so a couple of years ago, we came out with GraphCast. Um, GraphCast, uh, predicts the, uh, predicts the state of the atmosphere up to fifteen days out, um, everywhere on Earth and for many different variables.

[11:12](https://www.youtube.com/watch?v=zZsTVBXcbow&t=672s) And this uses a spherical graph neural network. Uh, can think about this, uh, uh, en-encompassing the Earth and having nodes that go all the way from the surface of the Earth all the way up into the lower stratosphere.

[11:27](https://www.youtube.com/watch?v=zZsTVBXcbow&t=687s) Um, and we actually feed in and then predict in an autoregressively a hundred different atmospheric, uh, variables, for instance, uh, wind speed, temperature, and humidity, as shown here. Um, and this worked very well.

[11:42](https://www.youtube.com/watch?v=zZsTVBXcbow&t=702s) Here's a, a quick example. We were excited to see this, um, in late twenty twenty-four. This is Hurricane Lee, sort of comes into the Atlantic, pauses for a moment, and then takes a, takes a, a turn to the north, speeds up, and makes landfall on Nova Scotia.

[12:00](https://www.youtube.com/watch?v=zZsTVBXcbow&t=720s) Um, the total-- this total video is a- uh, nine days' worth, so that's how far the, the hurricane moves. And this is actually the output of the graph neural network.

[12:11](https://www.youtube.com/watch?v=zZsTVBXcbow&t=731s) That's its prediction. And the prediction that it made is accurate nine days out of where that landfall is going to be.

[12:20](https://www.youtube.com/watch?v=zZsTVBXcbow&t=740s) In comparison, the best gold standard models, um, uh, that are, that are physics-based were only accurate six days out as to where that landfall was going to be. When you're talking about a major hurricane hitting land, three days is really important.

[12:39](https://www.youtube.com/watch?v=zZsTVBXcbow&t=759s) Um, so with this we said, "Okay, this is important, and we're going to keep on pushing the science." So the team developed the next model. We called this GenCast, and the difference here is that this model, while also based on a mesh, um, is probabilistic, and it has a higher accuracy and a higher efficiency.

[12:58](https://www.youtube.com/watch?v=zZsTVBXcbow&t=778s) The weather is fundamentally chaotic, and we wanna know what's happening, um, on the tails, and so having a model that's probabilistic i- allows us to do that, allows this to be operationalized and used for actual weather prediction.

[13:12](https://www.youtube.com/watch?v=zZsTVBXcbow&t=792s) Um, GenCast also was more accurate, so when we compared it to 1,300 gold standard, uh, benchmarked weather forecasts, then this was more accurate 97% of the time, and it was also, uh, could be-- we could produce that 15-day forecast in eight minutes on a single chip instead of hours on a very large supercomputer.

[13:37](https://www.youtube.com/watch?v=zZsTVBXcbow&t=817s) So much different sort of space of the solution that we are proposing. Um, and just this last year, this team is relentless. They're constantly coming up with new models, um, and so the latest one is called FGN, uh, Functional Generative Network.

[13:53](https://www.youtube.com/watch?v=zZsTVBXcbow&t=833s) This directly predicts cyclones. Rather than predicting the weather and then having to add on a cyclone detector as sort of post-processing, this actually incorporates the, the categorization, the recognition of cyclones, their trajectory, their wind speed, and the formation of the eye directly into the network.

[14:13](https://www.youtube.com/watch?v=zZsTVBXcbow&t=853s) We train for that, which means that it's much better. Um, so this has already been used, um, in the US by the National Hurricane Center, um, and they are very, very excited by how much, um, of an advantage this now gives.

[14:26](https://www.youtube.com/watch?v=zZsTVBXcbow&t=866s) Um, so, uh, this, this will, uh, hopefully be used worldwide in, in the coming years.

[14:33](https://www.youtube.com/watch?v=zZsTVBXcbow&t=873s) All right. Lastly, I wanted to use the last few minutes to talk about, again, something that is not s- uh, language model based, so this is world models. Um, and this actually came out of work that DeepMind has done on games and simulation for a long time.

[14:51](https://www.youtube.com/watch?v=zZsTVBXcbow&t=891s) Um, we've been working on Atari, on Go, on StarCraft, um, and then on, you know, MuJoCo-type environments for robotics, because we wanted to understand, um, agency and the environment.

[15:05](https://www.youtube.com/watch?v=zZsTVBXcbow&t=905s) We started focusing more and more on not just the training the agent, but creating the in-- an, an infinite environment.

[15:14](https://www.youtube.com/watch?v=zZsTVBXcbow&t=914s) You know, when we-- when I did work on, uh, locomotion here, um, then... Oh, that's not playing well.

[15:25](https://www.youtube.com/watch?v=zZsTVBXcbow&t=925s) Maybe this will play. I'm gonna jump forward to Genie 1. So we wanted, uh, so this is Genie 1. It could only run for a few seconds, but you could say, "Hey, I want this type of a world," and then you could produce this little platformer 2D game environment where you could jump around for a few seconds,

[15:43](https://www.youtube.com/watch?v=zZsTVBXcbow&t=943s) and it would actually respond to whether you hit the, the left or the right, and it could produce a reasonable diversity of different-looking platformer type of worlds. This was enough to say, "Hmm, we might have something here.

[15:56](https://www.youtube.com/watch?v=zZsTVBXcbow&t=956s) Let's scale up. Let's scale up the data, um, and train again. Improve the method

[16:03](https://www.youtube.com/watch?v=zZsTVBXcbow&t=963s) and train again, now on 3D games." Then we produced Genie 2. Genie 2 is, uh, is interactive, but it's not yet real time, so you need to go awfully slowly.

[16:16](https://www.youtube.com/watch?v=zZsTVBXcbow&t=976s) Um, um, and it can, uh, produce 3D environments, but it couldn't do anything that was really real-world type of quality, uh, and, uh, uh, hi- more higher definition.

[16:29](https://www.youtube.com/watch?v=zZsTVBXcbow&t=989s) Um, so we were working on that, and then along came Veo 3. [audience cheering] All right.

[16:38](https://www.youtube.com/watch?v=zZsTVBXcbow&t=998s) Now [laughs] All right. Well, now I am out of time, but I will still take another, another minute or two to just show, show you these. Um, so this is saying that-- telling Genie, "I want a world where I'm walking down a muddy lane in Kent."

[16:58](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1018s) Um, uh, this looks not far from my house. The fun thing here is that you look down at yourself, and you realize that you actually have a body. You're actually interacting with the world.

[17:07](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1027s) It's a little bit odd to, uh, to know what's coming out of this model. It's really understood not just the appearance of a lane in Kent, but actually what it takes to engage with that, make the water move, and to walk forward.

[17:22](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1042s) Um, of course, it's not just scenes that are walking. We can very happily, uh, ski, um, uh, and so you can create an environment where you can engage with the world in so many different, different ways.

[17:39](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1059s) Um, here's an example where it says Original there. That's-- we started this, we prompted this with a fragment of video, and now it's changed to Genie, Genie 3. So this is an artist.

[17:52](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1072s) He made those-- that-- those first few seconds, and then we used that to prompt Genie and bring this world to life. He was so tickled to see that we could take a little snippet of his world that he had laboriously created and bring that to life in a way that means that you can fly through it.

[18:07](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1087s) You can bounce off of this thing, and it remembers that, oh, here's that, here's that weird structure there, and go back to that and fly through there. Um, so these environments are not only diverse and interactive.

[18:21](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1101s) High quality. They also have, uh, memory. So the prompt here was, "I'm an origami lizard in an origami world," [laughs] and this is what you get. And we use this as a nice little test that I can spend, you know, uh, I can spend a minute running in one direction, run back, uh, to the start, and everything is

[18:40](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1120s) exactly as it was at the beginning, um, because we have a really good memory. Working in these environments gives us consistency and control.

[18:50](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1130s) Um, and lastly, we have, uh, we're able to prompt this world as you're in it. So that means that, um, while I'm in a world that might be a little bit boring.

[18:59](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1139s) Here I am, you know, this is a world saying I'm walking down the [REDACTED:location] in London here,

[19:07](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1147s) uh, near the DeepMind office. Well, what happens if I prompt it at the same time? Then what happens? [laughing]

[19:15](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1155s) Ah. I've just changed the world that I'm in.

[19:19](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1159s) Can change it again. There we go. Immediately the world is, is, i- is different. And one more time just for fun. [laughing]

[19:33](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1173s) I love the idea of a new form of gaming where I could be adversarially prompting your experience of a world. It just creates a whole different sort of, um, entertainment, a whole world, a whole new frontier, um, that I think can be really amazing.

[19:52](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1192s) Not just for entertainment, but for education as well. Um, the ability to be able to go into a world in order to learn about it, I think is incredibly powerful, um, and may well be something that, that, that we see more and more of.

[20:06](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1206s) Um, and, uh, with that, I will, uh, say thank you. And just a quick call-out that tomorrow morning, um, my, uh, colleague Omar is going to talk about Gemma 4, which is a language model. [laughs]

[20:19](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1219s) All right. Thank you. [applauding] [upbeat electronic music]
