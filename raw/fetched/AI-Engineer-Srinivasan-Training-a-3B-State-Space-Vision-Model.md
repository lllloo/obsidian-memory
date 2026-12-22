---
title: "From Scratch to SOTA: Training a 3B State-Space Vision Model — Krishna Prasad Srinivasan, Sarvam"
description: Sarvam 的文件模型結合區塊級 OCR、state-space 語言骨幹與四階段訓練，處理稀缺而複雜的印度語文文件
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/T72nqdC92PM-from-scratch-sota-training-3b-state-space
published: 2026-09-24
tags:
  - model-training
  - evaluation
---

> [影片](https://www.youtube.com/watch?v=T72nqdC92PM)，上架日以台灣時間計。場次：AI Engineer World's Fair 2026（2026-06-29 至 2026-07-02）。AI Engineer 官方閱讀頁由 defuddle 轉存，導言與第 07 節從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-4c3b380366d1b7a5121f&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Sarvam’s document model combines block-level OCR, a state-space language backbone, and four stages of training. The engineering challenge is to turn scarce, complex Indian-language documents into faithful, useful machine-readable knowledge at an affordable inference cost.

![](https://i.ytimg.com/vi/T72nqdC92PM/hqdefault.jpg)

## Slide chapters

1 slide and demo groups · Timestamps are approximate.

![AI Engineer World's Fair title in white on a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/f1262899667d21f8fab0b090c1d1be7279204b46b4b2470d8b921a8b5e1cef7d.webp)

AI Engineer World's Fair 21:01 The closing card directs viewers to AI.ENGINEER beneath the event logo.

At a glance

### Ideas worth remembering

- Block-level OCR separates recognition from layout and reading order, letting a small model work inside a document harness.
- An SSM updates a fixed-size state token by token, so memory stays constant while compute grows linearly with sequence length.
- OCR training can build on language competence by adding vision before specializing in text recognition, then using verifiable rewards to refine the model.
- Language priors can resolve ambiguous images, but faithful extraction must preserve mistakes present in the source document.
- Sarvam offers on-premises OCR so government agencies can control where documents go and when their data is used.

01 [0:16 ↗](https://www.youtube.com/watch?v=T72nqdC92PM&t=16s)

### The knowledge exists; the machine-readable text does not

A document model cannot learn from knowledge that never became machine-readable. Krishna Prasad Srinivasan of Sarvam opens with that problem: Indian-language material exists, but much of it has never been digitized. He cites a language-distribution study placing Indian-language representation well below 1% of Common Crawl, despite India’s importance as a market for frontier models. Digitization is therefore both an immediate application and a way to create material for future training.

![Source frame: The knowledge exists; the machine-readable text does not](https://ai.engineer/api/talk-essay-media/6e77f072691f200b4013e2eba124c9f8bd5d956bf0cbaacbf22fecd23bd46b5c)

Source frame: The knowledge exists; the machine-readable text does not

The proposed tool is **Sarvam Vision**, a three-billion-parameter vision-language model for English and 22 official Indian languages, small enough to run on a single GPU. Srinivasan reports that it beats models 100 times larger on document AI. That comparison is a reported task-specific result; it does not establish superiority across general vision or language tasks.

The difficulty has three parts:

- **Coherent extraction:** A pile of recognized text is insufficient if its logical relationships disappear. The goal is knowledge extraction, which requires preserving how document components belong together.
- **Script representation:** The visible shapes in Indian scripts can correspond to complex combinations of Unicode elements. Recognizing a shape and producing the correct text representation require language competence as well as vision.
- **Scarce training data:** Most of the supported Indian languages are low resource, making the labeled examples needed to teach that mapping hard to obtain.

[1:41](https://www.youtube.com/watch?v=T72nqdC92PM&t=101s) [1:44](https://www.youtube.com/watch?v=T72nqdC92PM&t=104s)

02 [3:26 ↗](https://www.youtube.com/watch?v=T72nqdC92PM&t=206s)

### Separate page organization from block recognition

When development began in late 2025, the team saw most OCR vision-language models handling entire pages as monolithic inputs. Sarvam chose block-level OCR instead. A document harness supplies two distinct functions—layout and reading order—around the small recognition model. This divides the work: the surrounding system handles page organization, while the VLM recognizes individual blocks. Srinivasan describes subsequent 2026 releases as converging on this harness-plus-small-model approach.

![Source frame: Separate page organization from block recognition](https://ai.engineer/api/talk-essay-media/f0f39de7983474b7a86d7c2b00934e549ca1a7cf95800293875eb1b8e261d750)

Source frame: Separate page organization from block recognition

The language backbone makes a second departure: it uses a **state-space model**, or SSM. In the comparison presented here, transformer attention lets every token look at every other token, creating $L \times L$ interactions for a sequence of length $L$. An SSM instead carries a state through the sequence and updates it token by token. Its sequence-processing compute grows linearly, and the carried state stays constant in size as the sequence grows. Constant state memory should not be read as a claim that every part of training or inference consumes constant memory.

Why does the difference matter for OCR? A page can produce 5,000–10,000 visual tokens. All-pairs interactions become expensive at that length. The following comparison shows where earlier information lives: attention exposes interactions among tokens; the SSM carries information forward through an updated state. That compression can produce what Srinivasan calls “lossy recall.” Block-level recognition makes the tradeoff more acceptable for this application, in exchange for avoiding the high inference cost of long transformer sequences.

### All-pairs interactions versus carried state

**Token A** Transformer — Participates in attention with other tokens.

**Token B** Transformer — All-pairs attention creates L × L interactions.

**Token C** Transformer — Additional tokens expand the interaction set.

**State after token A** State-space model — Information is carried in a state.

**State after token B** State-space model — The next token updates the carried state.

**State after token C** State-space model — State size remains constant as the sequence grows.

The SSM reduces sequence-length costs by carrying a fixed-size state, accepting some loss of recall. The nodes illustrate the mechanisms rather than a particular model implementation.

Read the diagram as text
- **Token A.** Transformer — Participates in attention with other tokens.
- **Token B.** Transformer — All-pairs attention creates L × L interactions.
- **Token C.** Transformer — Additional tokens expand the interaction set.
- **State after token A.** State-space model — Information is carried in a state.
- **State after token B.** State-space model — The next token updates the carried state.
- **State after token C.** State-space model — State size remains constant as the sequence grows.
- Token A → Token B: Attention interaction.
- Token A → Token C: Attention interaction.
- Token B → Token C: Attention interaction.
- State after token A → State after token B: Update with token B.
- State after token B → State after token C: Update with token C.

[3:40](https://www.youtube.com/watch?v=T72nqdC92PM&t=220s) [3:43](https://www.youtube.com/watch?v=T72nqdC92PM&t=223s)

03 [6:08 ↗](https://www.youtube.com/watch?v=T72nqdC92PM&t=368s)

### Learn language before seeing a pixel

The four-stage curriculum begins with text, rather than document images. Sarvam reports pretraining the three-billion-parameter language backbone on 13 trillion tokens spanning English, Indian languages, math, and code. The purpose is a strong language prior: when the image leaves a word ambiguous, the model already knows which words fit the surrounding text.

![Source frame: Learn language before seeing a pixel](https://ai.engineer/api/talk-essay-media/b58b47abddb1087feaeeb7086b97fb10567f15a9bb283518650e7c0d15bbaf01)

Source frame: Learn language before seeing a pixel

Consider the talk’s half-blurred word example. Some of the word’s visible shape survives, but the image alone does not make the reading clear. Knowledge of the language constrains what could belong at that position, allowing the surviving visual evidence and surrounding text to resolve the ambiguity. The intended observable change is an ambiguous image becoming a readable word. It is an explanation of the training rationale, rather than a demonstrated before-and-after result.

The remaining stages add capabilities in order:

- **Continual pretraining:** 300 million image-text pairs teach the language model to interpret pixels and develop general vision capabilities.
- **Supervised fine-tuning:** 100 million OCR samples specialize that general VLM for English and all 22 Indian languages. The examples include tables, equations, and handwriting, so specialization extends beyond ordinary printed prose.
- **Reinforcement learning:** The final stage seeks improvements beyond what supervised fine-tuning achieves, using machine-verifiable OCR rewards.

[6:08](https://www.youtube.com/watch?v=T72nqdC92PM&t=368s) [6:12](https://www.youtube.com/watch?v=T72nqdC92PM&t=372s)

04 [7:58 ↗](https://www.youtube.com/watch?v=T72nqdC92PM&t=478s)

### The data engine feeds training; tests guide improvement

The curriculum itself is a familiar recipe. Sarvam’s claimed advantage lies underneath it: the data engine and evaluations. For most of the 22 languages, labeled data is not readily available. The team builds synthetic-data pipelines and derives training material from real documents, then uses evaluation performance to improve what goes into training. Evaluations have to measure usefulness to end users as well as leaderboard performance. The talk also points toward agentic vision capabilities in future releases, extending the work beyond the current OCR focus.

OCR is attractive for reinforcement learning because many correctness checks can run automatically. The described loop samples a group of outputs, scores them with unit tests, and reinforces performance relative to the group’s average before repeating. This is reinforcement learning with verifiable rewards, or **RLVR**. It makes repeated scoring scalable because the checks can run as software.

How does a test become a training signal? The diagram follows the group through scoring and reinforcement. The important relationship is the feedback: generating outputs is only the first step; their measured quality changes what the model is encouraged to produce in the next round.

### The OCR reward loop

**Sample a group** Generate candidate OCR outputs.

**Score with unit tests** Machine-verifiable checks assign rewards.

**Reinforce better performance** Use the group average as the value to beat.

Candidate outputs receive machine-verifiable scores; performance relative to the group average guides reinforcement, then sampling repeats.

Read the diagram as text
- **Sample a group.** Generate candidate OCR outputs.
- **Score with unit tests.** Machine-verifiable checks assign rewards.
- **Reinforce better performance.** Use the group average as the value to beat.
- Sample a group → Score with unit tests: Evaluate candidates.
- Score with unit tests → Reinforce better performance: Compare rewards.
- Reinforce better performance → Sample a group: Repeat.

[7:55](https://www.youtube.com/watch?v=T72nqdC92PM&t=475s) [7:58](https://www.youtube.com/watch?v=T72nqdC92PM&t=478s)

05 [9:58 ↗](https://www.youtube.com/watch?v=T72nqdC92PM&t=598s)

### From launch benchmarks to a human-in-the-loop workbench

Srinivasan reports state-of-the-art performance at launch on two global English document benchmarks, while acknowledging that later releases have improved the field’s English results. He separately reports a continuing lead across 22 Indian languages against frontier models. These are Sarvam’s reported comparisons; the promised public Indic benchmark, discussed later, was still forthcoming in the recording.

![Source frame: From launch benchmarks to a human-in-the-loop workbench](https://ai.engineer/api/talk-essay-media/9c0683a9841119b7e7b6dafa2830c2aeeb247839de07df1475938494a475c0d3)

Source frame: From launch benchmarks to a human-in-the-loop workbench

The model powers an agentic document workbench with human-in-the-loop digitization and extraction. Confidence scores expose uncertainty; block-level grounding connects extraction to document blocks; agentic proofreading supplies another review capability. Those features carry the block-based design into the user workflow, where a recognized result can be inspected before downstream use.

Insurers, banks, governments, and historical-preservation organizations are using Sarvam Vision to digitize more than 35 million pages across English and the 22 Indian languages, Srinivasan reports. That is the scale of the digitization work being undertaken, rather than a stated count of completed pages. Deployment options include an API, on-premises use, and the agentic platform. The presentation closes by describing pricing as highly competitive and general-purpose VLMs with broader vision capabilities as the next planned step.

[9:58](https://www.youtube.com/watch?v=T72nqdC92PM&t=598s) [10:01](https://www.youtube.com/watch?v=T72nqdC92PM&t=601s)

06 [12:39 ↗](https://www.youtube.com/watch?v=T72nqdC92PM&t=759s)

### Synthetic documents help, but extraction must stay faithful

The Q&A first broadens the multilingual claim: Srinivasan says competence across the 22 languages improves English as well, and suggests the effect applies beyond Indian low-resource languages. He keeps a proposed connection to coding outside this project’s scope. The model’s present job is extracting information and knowledge from documents.

Synthetic documents support both supervised fine-tuning and reinforcement learning. For RL, however, Srinivasan recommends complex real-world documents that support useful tests. The reward examples target different failure modes:

- **Character error rate:** Score the fidelity of recognized characters.
- **Table structure:** Check whether the output preserves the table’s organization.
- **Equations:** Test extraction of mathematical document content.
- **Language and grammar:** Apply checks pertinent to the language being processed.

The practical choice is to construct rewards around the document behavior that needs improvement, then use those rules for iterative training.

The planned public Indic benchmark covers 22 languages and documents from the 1800s through modern times. Its scope includes different layouts and document types: prose, poetry, literature, tables, and finance. Historical range and structural variety matter because useful document intelligence must handle more than contemporary, cleanly typeset text.

A later answer puts a crucial limit on the half-blurred-word example: language knowledge must help recover the document, without rewriting it. If the original contains a mistake, faithful OCR should preserve that mistake. Translation and transliteration therefore are not the extraction objective. Grammar rewards need to be understood alongside this fidelity requirement, rather than as permission to correct source text. Srinivasan also notes that transliteration-derived data is entering OCR training, while leaving its quality and usefulness unresolved.

07 [17:27 ↗](https://www.youtube.com/watch?v=T72nqdC92PM&t=1047s)

### Control over data makes digitization deployable

The final discussion connects three needs: document capability, training data, and sovereignty. Complex Indian-language paperwork needs a model that can process it. Digitizing that paperwork creates material for downstream training, which Srinivasan connects to a longer-term goal of personalized agents in users’ preferred languages. For governments and other sensitive users, adoption also depends on controlling where document data is sent and when and how it is used. On-premises availability gives that requirement a concrete deployment option.

The closing answers add two practical details. Srinivasan describes the training mix as 40% Indic, with the remainder English, math, code, and other material. Deployments across different states are processing regional-language, English, and mixed-language documents. A feedback pipeline has started, with training on deployment feedback described as an upcoming step. That returns the project to its original problem: making documents readable creates both immediate utility and a route to better training data.

## 主辦方機器逐字稿

[0:16](https://www.youtube.com/watch?v=T72nqdC92PM&t=16s) All right. Um, hi everyone. Good

[0:18](https://www.youtube.com/watch?v=T72nqdC92PM&t=18s) afternoon. I'm Krishna. Uh, and I'm a

[0:21](https://www.youtube.com/watch?v=T72nqdC92PM&t=21s) general manager at Servin. Um today I'm

[0:24](https://www.youtube.com/watch?v=T72nqdC92PM&t=24s) going to tell you how a three billion

[0:26](https://www.youtube.com/watch?v=T72nqdC92PM&t=26s) parameter model uh small enough to run

[0:30](https://www.youtube.com/watch?v=T72nqdC92PM&t=30s) on a single GPU gets state-of-the-art uh

[0:34](https://www.youtube.com/watch?v=T72nqdC92PM&t=34s) in document AI and beats models 100

[0:38](https://www.youtube.com/watch?v=T72nqdC92PM&t=38s) times larger in size.

[0:41](https://www.youtube.com/watch?v=T72nqdC92PM&t=41s) It is also a slightly unusual model in

[0:44](https://www.youtube.com/watch?v=T72nqdC92PM&t=44s) two ways. Firstly u the language model

[0:46](https://www.youtube.com/watch?v=T72nqdC92PM&t=46s) used is not a standard transformer. Um

[0:49](https://www.youtube.com/watch?v=T72nqdC92PM&t=49s) and the entire model building from data

[0:52](https://www.youtube.com/watch?v=T72nqdC92PM&t=52s) to training to compute uh was done end

[0:55](https://www.youtube.com/watch?v=T72nqdC92PM&t=55s) to end in India and for English and for

[1:00](https://www.youtube.com/watch?v=T72nqdC92PM&t=60s) 22 official Indian languages uh which I

[1:03](https://www.youtube.com/watch?v=T72nqdC92PM&t=63s) think uh are personally uh uh one of the

[1:05](https://www.youtube.com/watch?v=T72nqdC92PM&t=65s) hardest document intelligence problems

[1:07](https://www.youtube.com/watch?v=T72nqdC92PM&t=67s) uh in the world right now. Um this is

[1:10](https://www.youtube.com/watch?v=T72nqdC92PM&t=70s) how we went from scratch to SOTA.

[1:14](https://www.youtube.com/watch?v=T72nqdC92PM&t=74s) Who are we? Uh we are serv uh a

[1:16](https://www.youtube.com/watch?v=T72nqdC92PM&t=76s) sovereign foundation model company uh in

[1:19](https://www.youtube.com/watch?v=T72nqdC92PM&t=79s) India. We work across different

[1:21](https://www.youtube.com/watch?v=T72nqdC92PM&t=81s) modalities voice, text and vision. Uh in

[1:25](https://www.youtube.com/watch?v=T72nqdC92PM&t=85s) voice we have speech to text and

[1:27](https://www.youtube.com/watch?v=T72nqdC92PM&t=87s) texttospech models. In text we have uh a

[1:31](https://www.youtube.com/watch?v=T72nqdC92PM&t=91s) 30 billion and 100 billion parameter uh

[1:33](https://www.youtube.com/watch?v=T72nqdC92PM&t=93s) uh models and in vision we have a

[1:36](https://www.youtube.com/watch?v=T72nqdC92PM&t=96s) document intelligence model which is

[1:38](https://www.youtube.com/watch?v=T72nqdC92PM&t=98s) what we are going to talk about today.

[1:41](https://www.youtube.com/watch?v=T72nqdC92PM&t=101s) Um, India is largely missing from the

[1:44](https://www.youtube.com/watch?v=T72nqdC92PM&t=104s) machine readable world. Um, according to

[1:47](https://www.youtube.com/watch?v=T72nqdC92PM&t=107s) a published language distribution study,

[1:50](https://www.youtube.com/watch?v=T72nqdC92PM&t=110s) well under 1% of the common crawl uh

[1:54](https://www.youtube.com/watch?v=T72nqdC92PM&t=114s) corpus on which frontier models are

[1:56](https://www.youtube.com/watch?v=T72nqdC92PM&t=116s) trained uh have uh um Indian language

[2:00](https://www.youtube.com/watch?v=T72nqdC92PM&t=120s) representation.

[2:01](https://www.youtube.com/watch?v=T72nqdC92PM&t=121s) Now in several forums you may have heard

[2:03](https://www.youtube.com/watch?v=T72nqdC92PM&t=123s) Frontier Labs say that um India is their

[2:07](https://www.youtube.com/watch?v=T72nqdC92PM&t=127s) um India is one of their larger uh uh

[2:09](https://www.youtube.com/watch?v=T72nqdC92PM&t=129s) and fastly growing markets and to that

[2:13](https://www.youtube.com/watch?v=T72nqdC92PM&t=133s) end um India is still missing uh in

[2:16](https://www.youtube.com/watch?v=T72nqdC92PM&t=136s) terms of data from frontier models that

[2:19](https://www.youtube.com/watch?v=T72nqdC92PM&t=139s) uh um are being trained every day here.

[2:22](https://www.youtube.com/watch?v=T72nqdC92PM&t=142s) Now why is that? Uh primarily not

[2:25](https://www.youtube.com/watch?v=T72nqdC92PM&t=145s) because there is uh a lack of data or

[2:28](https://www.youtube.com/watch?v=T72nqdC92PM&t=148s) the knowledge does not exist. It is

[2:30](https://www.youtube.com/watch?v=T72nqdC92PM&t=150s) because the data has never been

[2:31](https://www.youtube.com/watch?v=T72nqdC92PM&t=151s) digitized and we are solving that

[2:34](https://www.youtube.com/watch?v=T72nqdC92PM&t=154s) problem at server.

[2:37](https://www.youtube.com/watch?v=T72nqdC92PM&t=157s) Um why is Indic document intelligence

[2:40](https://www.youtube.com/watch?v=T72nqdC92PM&t=160s) hard? Uh firstly the goal is that of

[2:44](https://www.youtube.com/watch?v=T72nqdC92PM&t=164s) knowledge extraction not just purely

[2:46](https://www.youtube.com/watch?v=T72nqdC92PM&t=166s) text extraction. Uh extracting pure text

[2:49](https://www.youtube.com/watch?v=T72nqdC92PM&t=169s) without logical coherence is

[2:51](https://www.youtube.com/watch?v=T72nqdC92PM&t=171s) meaningless. And secondly in index

[2:55](https://www.youtube.com/watch?v=T72nqdC92PM&t=175s) scripts the shape of uh the words and

[2:58](https://www.youtube.com/watch?v=T72nqdC92PM&t=178s) the language you see are very different

[3:01](https://www.youtube.com/watch?v=T72nqdC92PM&t=181s) from what a machine sees. that is Indian

[3:04](https://www.youtube.com/watch?v=T72nqdC92PM&t=184s) languages have a complex uh set of uni

[3:07](https://www.youtube.com/watch?v=T72nqdC92PM&t=187s) codes fused together to get right the

[3:09](https://www.youtube.com/watch?v=T72nqdC92PM&t=189s) language model needs to be strong at all

[3:12](https://www.youtube.com/watch?v=T72nqdC92PM&t=192s) 22 languages. Third, majority of Indian

[3:16](https://www.youtube.com/watch?v=T72nqdC92PM&t=196s) languages can be considered low resource

[3:18](https://www.youtube.com/watch?v=T72nqdC92PM&t=198s) due to which there is a lot of uh um

[3:22](https://www.youtube.com/watch?v=T72nqdC92PM&t=202s) lack in data today to train these

[3:24](https://www.youtube.com/watch?v=T72nqdC92PM&t=204s) models.

[3:26](https://www.youtube.com/watch?v=T72nqdC92PM&t=206s) Our answer to this is server vision

[3:28](https://www.youtube.com/watch?v=T72nqdC92PM&t=208s) India's first sovereign vision language

[3:30](https://www.youtube.com/watch?v=T72nqdC92PM&t=210s) model built from scratch. um a three

[3:34](https://www.youtube.com/watch?v=T72nqdC92PM&t=214s) billion parameter model with state space

[3:36](https://www.youtube.com/watch?v=T72nqdC92PM&t=216s) architecture

[3:38](https://www.youtube.com/watch?v=T72nqdC92PM&t=218s) data compute and training all of which

[3:40](https://www.youtube.com/watch?v=T72nqdC92PM&t=220s) done in India. When we started the

[3:43](https://www.youtube.com/watch?v=T72nqdC92PM&t=223s) initial work in late 2025 most VLMs uh

[3:47](https://www.youtube.com/watch?v=T72nqdC92PM&t=227s) in the OCR space were monolith VLMs. uh

[3:51](https://www.youtube.com/watch?v=T72nqdC92PM&t=231s) they performed page level OCR and we at

[3:55](https://www.youtube.com/watch?v=T72nqdC92PM&t=235s) the time took a contrarian bet to focus

[3:57](https://www.youtube.com/watch?v=T72nqdC92PM&t=237s) on block level OCR instead adding a

[4:00](https://www.youtube.com/watch?v=T72nqdC92PM&t=240s) document hardness around the model. Um a

[4:03](https://www.youtube.com/watch?v=T72nqdC92PM&t=243s) lot of models since then uh released uh

[4:06](https://www.youtube.com/watch?v=T72nqdC92PM&t=246s) uh recently in 2026 have converged onto

[4:09](https://www.youtube.com/watch?v=T72nqdC92PM&t=249s) the same uh hardness plus small model

[4:12](https://www.youtube.com/watch?v=T72nqdC92PM&t=252s) paradigm for OCR which shows a lot of

[4:14](https://www.youtube.com/watch?v=T72nqdC92PM&t=254s) value in the direction we uh set off.

[4:18](https://www.youtube.com/watch?v=T72nqdC92PM&t=258s) Serverom vision in particular uh has two

[4:20](https://www.youtube.com/watch?v=T72nqdC92PM&t=260s) hardness modules one for layout and one

[4:22](https://www.youtube.com/watch?v=T72nqdC92PM&t=262s) for reading hardness and a state space

[4:26](https://www.youtube.com/watch?v=T72nqdC92PM&t=266s) model uh VLM for block level OCR.

[4:31](https://www.youtube.com/watch?v=T72nqdC92PM&t=271s) Again um today uh why do we use state

[4:35](https://www.youtube.com/watch?v=T72nqdC92PM&t=275s) space and not a transformer? Um most OCR

[4:38](https://www.youtube.com/watch?v=T72nqdC92PM&t=278s) models today uh like general VLMs, open

[4:41](https://www.youtube.com/watch?v=T72nqdC92PM&t=281s) source VLMs like Quen, Gemma etc. are

[4:44](https://www.youtube.com/watch?v=T72nqdC92PM&t=284s) all transformers based. We took an

[4:46](https://www.youtube.com/watch?v=T72nqdC92PM&t=286s) alternate approach uh using an SSM. Why?

[4:51](https://www.youtube.com/watch?v=T72nqdC92PM&t=291s) Both are fundamentally sequenced models

[4:53](https://www.youtube.com/watch?v=T72nqdC92PM&t=293s) transformers and SSMs but with very

[4:56](https://www.youtube.com/watch?v=T72nqdC92PM&t=296s) different underlying mechanics. A

[4:58](https://www.youtube.com/watch?v=T72nqdC92PM&t=298s) transformer has every token look at

[5:01](https://www.youtube.com/watch?v=T72nqdC92PM&t=301s) every other token where the compute

[5:03](https://www.youtube.com/watch?v=T72nqdC92PM&t=303s) grows with square of the sequence

[5:06](https://www.youtube.com/watch?v=T72nqdC92PM&t=306s) length. Uh that is the L cross L

[5:09](https://www.youtube.com/watch?v=T72nqdC92PM&t=309s) interactions and the memory goes as the

[5:12](https://www.youtube.com/watch?v=T72nqdC92PM&t=312s) sequence grows as well. Now on the other

[5:15](https://www.youtube.com/watch?v=T72nqdC92PM&t=315s) hand, SSMs have a single state. They

[5:18](https://www.youtube.com/watch?v=T72nqdC92PM&t=318s) maintain a single state through the

[5:20](https://www.youtube.com/watch?v=T72nqdC92PM&t=320s) sequence updating it token by token. Now

[5:23](https://www.youtube.com/watch?v=T72nqdC92PM&t=323s) as compute grows only linearly, the

[5:26](https://www.youtube.com/watch?v=T72nqdC92PM&t=326s) memory stays constant for SSMS. Now why

[5:30](https://www.youtube.com/watch?v=T72nqdC92PM&t=330s) is this the right uh architecture for

[5:32](https://www.youtube.com/watch?v=T72nqdC92PM&t=332s) OCR? It really depends on the uh uh

[5:36](https://www.youtube.com/watch?v=T72nqdC92PM&t=336s) trade-offs here uh for long documents in

[5:38](https://www.youtube.com/watch?v=T72nqdC92PM&t=338s) particular which can lead up to uh uh 5

[5:41](https://www.youtube.com/watch?v=T72nqdC92PM&t=341s) to 10,000 uh visual tokens per page and

[5:46](https://www.youtube.com/watch?v=T72nqdC92PM&t=346s) quadratic complexity of you know uh

[5:48](https://www.youtube.com/watch?v=T72nqdC92PM&t=348s) compute and memory becomes very

[5:50](https://www.youtube.com/watch?v=T72nqdC92PM&t=350s) expensive for inference. On the other

[5:52](https://www.youtube.com/watch?v=T72nqdC92PM&t=352s) hand,

[5:54](https://www.youtube.com/watch?v=T72nqdC92PM&t=354s) um doing block level OCR with somewhat

[5:57](https://www.youtube.com/watch?v=T72nqdC92PM&t=357s) of a lossy recall using SSMs can be

[6:00](https://www.youtube.com/watch?v=T72nqdC92PM&t=360s) justifi justified to uh um avoid high

[6:04](https://www.youtube.com/watch?v=T72nqdC92PM&t=364s) compute costs imposed by transformers.

[6:08](https://www.youtube.com/watch?v=T72nqdC92PM&t=368s) So how do you actually train this? We

[6:12](https://www.youtube.com/watch?v=T72nqdC92PM&t=372s) built a staged curriculum four stages

[6:14](https://www.youtube.com/watch?v=T72nqdC92PM&t=374s) each uh building on the last um stage

[6:18](https://www.youtube.com/watch?v=T72nqdC92PM&t=378s) one is texton pre-training uh 13

[6:21](https://www.youtube.com/watch?v=T72nqdC92PM&t=381s) trillion tokens across English, Indian

[6:23](https://www.youtube.com/watch?v=T72nqdC92PM&t=383s) language, text, math and code. This

[6:26](https://www.youtube.com/watch?v=T72nqdC92PM&t=386s) builds the three billion parameters

[6:28](https://www.youtube.com/watch?v=T72nqdC92PM&t=388s) language backbone and a strong language

[6:32](https://www.youtube.com/watch?v=T72nqdC92PM&t=392s) prior is what lets the model resolve a

[6:35](https://www.youtube.com/watch?v=T72nqdC92PM&t=395s) smudged or an ambiguous text from the

[6:38](https://www.youtube.com/watch?v=T72nqdC92PM&t=398s) image. the same way you can read a half

[6:41](https://www.youtube.com/watch?v=T72nqdC92PM&t=401s) blurred word because you know which word

[6:43](https://www.youtube.com/watch?v=T72nqdC92PM&t=403s) is supposed to uh u be at the right

[6:46](https://www.youtube.com/watch?v=T72nqdC92PM&t=406s) place. So we focused on building the

[6:49](https://www.youtube.com/watch?v=T72nqdC92PM&t=409s) competence of the language model first

[6:52](https://www.youtube.com/watch?v=T72nqdC92PM&t=412s) uh before the model ever even sees a

[6:54](https://www.youtube.com/watch?v=T72nqdC92PM&t=414s) pixel. Stage two is where we performed

[6:58](https://www.youtube.com/watch?v=T72nqdC92PM&t=418s) continual pre-training uh on 300 million

[7:01](https://www.youtube.com/watch?v=T72nqdC92PM&t=421s) image text pairs. This teaches the

[7:03](https://www.youtube.com/watch?v=T72nqdC92PM&t=423s) language model general vision

[7:05](https://www.youtube.com/watch?v=T72nqdC92PM&t=425s) capabilities and teaches how to see how

[7:07](https://www.youtube.com/watch?v=T72nqdC92PM&t=427s) to interpret pixels and so on. Then

[7:10](https://www.youtube.com/watch?v=T72nqdC92PM&t=430s) comes stage three where we performed uh

[7:12](https://www.youtube.com/watch?v=T72nqdC92PM&t=432s) supervised fine-tuning on 100 uh uh

[7:15](https://www.youtube.com/watch?v=T72nqdC92PM&t=435s) million uh OCR uh samples. Now the um

[7:21](https://www.youtube.com/watch?v=T72nqdC92PM&t=441s) stage three is primarily focused on

[7:24](https://www.youtube.com/watch?v=T72nqdC92PM&t=444s) letting a general VM model become strong

[7:26](https://www.youtube.com/watch?v=T72nqdC92PM&t=446s) at OCR. What that includes is having

[7:30](https://www.youtube.com/watch?v=T72nqdC92PM&t=450s) diverse data across all 22 languages and

[7:33](https://www.youtube.com/watch?v=T72nqdC92PM&t=453s) English and also incorporating all kinds

[7:35](https://www.youtube.com/watch?v=T72nqdC92PM&t=455s) of uh uh document components such as

[7:39](https://www.youtube.com/watch?v=T72nqdC92PM&t=459s) tables and uh um equations and

[7:42](https://www.youtube.com/watch?v=T72nqdC92PM&t=462s) handwritten documents and so forth. Now

[7:45](https://www.youtube.com/watch?v=T72nqdC92PM&t=465s) and stage four is re reinforcement

[7:47](https://www.youtube.com/watch?v=T72nqdC92PM&t=467s) learning which helps push past the

[7:50](https://www.youtube.com/watch?v=T72nqdC92PM&t=470s) ceiling of whatever uh supervised

[7:53](https://www.youtube.com/watch?v=T72nqdC92PM&t=473s) fine-tuning is able to achieve. Here you

[7:55](https://www.youtube.com/watch?v=T72nqdC92PM&t=475s) will see this is a standard recipe.

[7:58](https://www.youtube.com/watch?v=T72nqdC92PM&t=478s) However, the moat here is the two things

[8:02](https://www.youtube.com/watch?v=T72nqdC92PM&t=482s) underneath the data layer and the eval

[8:05](https://www.youtube.com/watch?v=T72nqdC92PM&t=485s) layer. Um the first is the data engine.

[8:09](https://www.youtube.com/watch?v=T72nqdC92PM&t=489s) For most of the 22 languages, there is

[8:11](https://www.youtube.com/watch?v=T72nqdC92PM&t=491s) no label data available readily.

[8:13](https://www.youtube.com/watch?v=T72nqdC92PM&t=493s) When label data does not exist, building

[8:17](https://www.youtube.com/watch?v=T72nqdC92PM&t=497s) the data engine becomes hard. And that

[8:20](https://www.youtube.com/watch?v=T72nqdC92PM&t=500s) is something we have done extensively.

[8:22](https://www.youtube.com/watch?v=T72nqdC92PM&t=502s) We've built pipelines to create

[8:24](https://www.youtube.com/watch?v=T72nqdC92PM&t=504s) synthetic data and doc data from real

[8:26](https://www.youtube.com/watch?v=T72nqdC92PM&t=506s) documents and also helped

[8:30](https://www.youtube.com/watch?v=T72nqdC92PM&t=510s) build the uh pipeline for continuously

[8:33](https://www.youtube.com/watch?v=T72nqdC92PM&t=513s) improving the data that goes into

[8:36](https://www.youtube.com/watch?v=T72nqdC92PM&t=516s) training based on the eval performance

[8:38](https://www.youtube.com/watch?v=T72nqdC92PM&t=518s) and so on. So we are currently actively

[8:40](https://www.youtube.com/watch?v=T72nqdC92PM&t=520s) looking at the paradigm of RLMs um as uh

[8:44](https://www.youtube.com/watch?v=T72nqdC92PM&t=524s) uh we explore the agentic vision

[8:46](https://www.youtube.com/watch?v=T72nqdC92PM&t=526s) capabilities for our models in the

[8:48](https://www.youtube.com/watch?v=T72nqdC92PM&t=528s) upcoming releases. The second mode is

[8:51](https://www.youtube.com/watch?v=T72nqdC92PM&t=531s) the eval. You cannot reach

[8:53](https://www.youtube.com/watch?v=T72nqdC92PM&t=533s) state-of-the-art if uh um you cannot

[8:56](https://www.youtube.com/watch?v=T72nqdC92PM&t=536s) measure how well your model performs. We

[8:59](https://www.youtube.com/watch?v=T72nqdC92PM&t=539s) have curated extensive evals to ensure

[9:02](https://www.youtube.com/watch?v=T72nqdC92PM&t=542s) what we are measuring is truly sota and

[9:04](https://www.youtube.com/watch?v=T72nqdC92PM&t=544s) also truly meaningful in terms of

[9:06](https://www.youtube.com/watch?v=T72nqdC92PM&t=546s) usefulness for end uh uh users. So I

[9:11](https://www.youtube.com/watch?v=T72nqdC92PM&t=551s) want to take just a minute to dwell on

[9:13](https://www.youtube.com/watch?v=T72nqdC92PM&t=553s) our RL pipeline uh stage four because uh

[9:18](https://www.youtube.com/watch?v=T72nqdC92PM&t=558s) a lot of gain comes from RL. Essentially

[9:21](https://www.youtube.com/watch?v=T72nqdC92PM&t=561s) in OCR correctness is a machine readable

[9:24](https://www.youtube.com/watch?v=T72nqdC92PM&t=564s) problem right a lot of tests can be set

[9:26](https://www.youtube.com/watch?v=T72nqdC92PM&t=566s) up to uh um reward and score the models

[9:31](https://www.youtube.com/watch?v=T72nqdC92PM&t=571s) against uh uh these uh samples that you

[9:34](https://www.youtube.com/watch?v=T72nqdC92PM&t=574s) create. And in the world of

[9:37](https://www.youtube.com/watch?v=T72nqdC92PM&t=577s) deterministic OCR, these are all machine

[9:39](https://www.youtube.com/watch?v=T72nqdC92PM&t=579s) uh uh verifiable. Hence, RL gives us a

[9:43](https://www.youtube.com/watch?v=T72nqdC92PM&t=583s) major boost.

[9:45](https://www.youtube.com/watch?v=T72nqdC92PM&t=585s) Sample a group, score with unit tests,

[9:47](https://www.youtube.com/watch?v=T72nqdC92PM&t=587s) reinforce what the average uh uh value

[9:51](https://www.youtube.com/watch?v=T72nqdC92PM&t=591s) to beat is, and then repeat the process.

[9:54](https://www.youtube.com/watch?v=T72nqdC92PM&t=594s) And this makes RLVR for OCR very very

[9:56](https://www.youtube.com/watch?v=T72nqdC92PM&t=596s) scalable.

[9:58](https://www.youtube.com/watch?v=T72nqdC92PM&t=598s) Now after all the from scratch training

[10:01](https://www.youtube.com/watch?v=T72nqdC92PM&t=601s) we've done and the data effort we've

[10:03](https://www.youtube.com/watch?v=T72nqdC92PM&t=603s) made we were able to establish sot in

[10:06](https://www.youtube.com/watch?v=T72nqdC92PM&t=606s) two of uh the global English benchmarks

[10:09](https://www.youtube.com/watch?v=T72nqdC92PM&t=609s) one is CRB bench and the other is

[10:12](https://www.youtube.com/watch?v=T72nqdC92PM&t=612s) omnidoc bench at launch we were at 84.3

[10:16](https://www.youtube.com/watch?v=T72nqdC92PM&t=616s) on CR and then 93.2 into on omnidok

[10:19](https://www.youtube.com/watch?v=T72nqdC92PM&t=619s) bench. Um the models uh that have

[10:22](https://www.youtube.com/watch?v=T72nqdC92PM&t=622s) released since have moved the needle

[10:24](https://www.youtube.com/watch?v=T72nqdC92PM&t=624s) quite a bit and we'll soon have a a

[10:26](https://www.youtube.com/watch?v=T72nqdC92PM&t=626s) stronger model in the global leaderboard

[10:29](https://www.youtube.com/watch?v=T72nqdC92PM&t=629s) as well.

[10:31](https://www.youtube.com/watch?v=T72nqdC92PM&t=631s) Secondly and more importantly um on 22

[10:34](https://www.youtube.com/watch?v=T72nqdC92PM&t=634s) Indian languages we have an unbeaten

[10:37](https://www.youtube.com/watch?v=T72nqdC92PM&t=637s) lead even compared to all the frontier

[10:39](https://www.youtube.com/watch?v=T72nqdC92PM&t=639s) models such as Gemini and uh chat GPT

[10:42](https://www.youtube.com/watch?v=T72nqdC92PM&t=642s) and Opus and so on. And this is where

[10:45](https://www.youtube.com/watch?v=T72nqdC92PM&t=645s) we've extended the lead significantly

[10:47](https://www.youtube.com/watch?v=T72nqdC92PM&t=647s) and we remain uh uh strong compared to

[10:50](https://www.youtube.com/watch?v=T72nqdC92PM&t=650s) all of these newer models that have come

[10:52](https://www.youtube.com/watch?v=T72nqdC92PM&t=652s) in.

[10:53](https://www.youtube.com/watch?v=T72nqdC92PM&t=653s) Now server vision pars our agentic

[10:57](https://www.youtube.com/watch?v=T72nqdC92PM&t=657s) document intelligence workbench called

[10:59](https://www.youtube.com/watch?v=T72nqdC92PM&t=659s) aure where we enable

[11:03](https://www.youtube.com/watch?v=T72nqdC92PM&t=663s) human in the loop agentic digitizations

[11:06](https://www.youtube.com/watch?v=T72nqdC92PM&t=666s) uh and uh extractions and then

[11:08](https://www.youtube.com/watch?v=T72nqdC92PM&t=668s) injections for various uh downstream uh

[11:11](https://www.youtube.com/watch?v=T72nqdC92PM&t=671s) document intelligence problems. We

[11:13](https://www.youtube.com/watch?v=T72nqdC92PM&t=673s) provide confidence scores um and we uh

[11:16](https://www.youtube.com/watch?v=T72nqdC92PM&t=676s) have block level grounding and then also

[11:18](https://www.youtube.com/watch?v=T72nqdC92PM&t=678s) the ability to do uh agentic proof

[11:20](https://www.youtube.com/watch?v=T72nqdC92PM&t=680s) reading etc.

[11:23](https://www.youtube.com/watch?v=T72nqdC92PM&t=683s) Now benchmarks and soda are uh uh one

[11:27](https://www.youtube.com/watch?v=T72nqdC92PM&t=687s) thing they have their place. Today some

[11:29](https://www.youtube.com/watch?v=T72nqdC92PM&t=689s) of the largest enterprises in the world

[11:31](https://www.youtube.com/watch?v=T72nqdC92PM&t=691s) from insurance to banking to governments

[11:34](https://www.youtube.com/watch?v=T72nqdC92PM&t=694s) to historical preservation organizations

[11:37](https://www.youtube.com/watch?v=T72nqdC92PM&t=697s) are using server vision to digitize more

[11:40](https://www.youtube.com/watch?v=T72nqdC92PM&t=700s) than 35 million pages across English and

[11:43](https://www.youtube.com/watch?v=T72nqdC92PM&t=703s) uh uh 22 Indian languages. The model is

[11:47](https://www.youtube.com/watch?v=T72nqdC92PM&t=707s) available as API and on prem and then

[11:51](https://www.youtube.com/watch?v=T72nqdC92PM&t=711s) the agentic platform.

[11:54](https://www.youtube.com/watch?v=T72nqdC92PM&t=714s) So in conclusion until 4 months ago uh

[11:58](https://www.youtube.com/watch?v=T72nqdC92PM&t=718s) there was no sovereign model uh from

[12:00](https://www.youtube.com/watch?v=T72nqdC92PM&t=720s) India. Today we have server vision which

[12:03](https://www.youtube.com/watch?v=T72nqdC92PM&t=723s) was trained from scratch and has

[12:05](https://www.youtube.com/watch?v=T72nqdC92PM&t=725s) established sot um at a price point that

[12:08](https://www.youtube.com/watch?v=T72nqdC92PM&t=728s) is extremely competitive with uh all the

[12:11](https://www.youtube.com/watch?v=T72nqdC92PM&t=731s) other solutions including open and close

[12:14](https://www.youtube.com/watch?v=T72nqdC92PM&t=734s) source. Uh first we've started by uh uh

[12:17](https://www.youtube.com/watch?v=T72nqdC92PM&t=737s) solving some of the hardest problems for

[12:19](https://www.youtube.com/watch?v=T72nqdC92PM&t=739s) Indian language document intelligence.

[12:22](https://www.youtube.com/watch?v=T72nqdC92PM&t=742s) Soon uh we'll be releasing general

[12:24](https://www.youtube.com/watch?v=T72nqdC92PM&t=744s) purpose uh VLMs which are capable of

[12:26](https://www.youtube.com/watch?v=T72nqdC92PM&t=746s) much more uh uh vision capabilities and

[12:30](https://www.youtube.com/watch?v=T72nqdC92PM&t=750s) uh look forward to uh uh all of you

[12:32](https://www.youtube.com/watch?v=T72nqdC92PM&t=752s) trying out our models. Thank you.

[12:36](https://www.youtube.com/watch?v=T72nqdC92PM&t=756s) [applause]

[12:39](https://www.youtube.com/watch?v=T72nqdC92PM&t=759s) Happy to answer any questions. Yeah.

[12:48](https://www.youtube.com/watch?v=T72nqdC92PM&t=768s) Yes.

[12:49](https://www.youtube.com/watch?v=T72nqdC92PM&t=769s) >> Yes. Absolutely. Uh in general, the

[12:51](https://www.youtube.com/watch?v=T72nqdC92PM&t=771s) language capability of the 22 languages

[12:54](https://www.youtube.com/watch?v=T72nqdC92PM&t=774s) enhances English uh by quite a margin.

[12:57](https://www.youtube.com/watch?v=T72nqdC92PM&t=777s) And this is applicable to any low

[12:59](https://www.youtube.com/watch?v=T72nqdC92PM&t=779s) resource language, not just Indian low

[13:02](https://www.youtube.com/watch?v=T72nqdC92PM&t=782s) resource languages.

[13:05](https://www.youtube.com/watch?v=T72nqdC92PM&t=785s) >> Yeah.

[13:27](https://www.youtube.com/watch?v=T72nqdC92PM&t=807s) Right. Um we don't quite go in that

[13:30](https://www.youtube.com/watch?v=T72nqdC92PM&t=810s) direction with this model because this

[13:31](https://www.youtube.com/watch?v=T72nqdC92PM&t=811s) is a vision focused uh uh model wherein

[13:34](https://www.youtube.com/watch?v=T72nqdC92PM&t=814s) we are focused on extracting information

[13:36](https://www.youtube.com/watch?v=T72nqdC92PM&t=816s) or knowledge from documents. But yes,

[13:39](https://www.youtube.com/watch?v=T72nqdC92PM&t=819s) there could be uh some parallels to um

[13:42](https://www.youtube.com/watch?v=T72nqdC92PM&t=822s) helping models use general languages to

[13:46](https://www.youtube.com/watch?v=T72nqdC92PM&t=826s) speed up coding as well. But yeah,

[13:47](https://www.youtube.com/watch?v=T72nqdC92PM&t=827s) that's not the uh periphery of this uh

[13:50](https://www.youtube.com/watch?v=T72nqdC92PM&t=830s) uh work.

[13:53](https://www.youtube.com/watch?v=T72nqdC92PM&t=833s) Yeah.

[14:10](https://www.youtube.com/watch?v=T72nqdC92PM&t=850s) Right. Um so there are two things uh we

[14:13](https://www.youtube.com/watch?v=T72nqdC92PM&t=853s) uh create artificial documents synthetic

[14:15](https://www.youtube.com/watch?v=T72nqdC92PM&t=855s) documents as they are called for general

[14:18](https://www.youtube.com/watch?v=T72nqdC92PM&t=858s) post-raining uh that includes SFT and

[14:21](https://www.youtube.com/watch?v=T72nqdC92PM&t=861s) RL. Um however coming to your specific

[14:24](https://www.youtube.com/watch?v=T72nqdC92PM&t=864s) question on RL uh we don't uh you can

[14:27](https://www.youtube.com/watch?v=T72nqdC92PM&t=867s) generate uh synthetic documents there as

[14:29](https://www.youtube.com/watch?v=T72nqdC92PM&t=869s) well. However, um the best thing to do

[14:32](https://www.youtube.com/watch?v=T72nqdC92PM&t=872s) is to take real world documents complex

[14:34](https://www.youtube.com/watch?v=T72nqdC92PM&t=874s) enough that uh help you set up unit

[14:36](https://www.youtube.com/watch?v=T72nqdC92PM&t=876s) tests or different kinds of uh uh

[14:39](https://www.youtube.com/watch?v=T72nqdC92PM&t=879s) rewards, right? like say a a reward

[14:42](https://www.youtube.com/watch?v=T72nqdC92PM&t=882s) based on character error rate or a a

[14:45](https://www.youtube.com/watch?v=T72nqdC92PM&t=885s) reward based on table structure or a

[14:47](https://www.youtube.com/watch?v=T72nqdC92PM&t=887s) math equation or something uh that is

[14:49](https://www.youtube.com/watch?v=T72nqdC92PM&t=889s) pertinent to a language or like grammar

[14:52](https://www.youtube.com/watch?v=T72nqdC92PM&t=892s) rewards or so on and then help the model

[14:55](https://www.youtube.com/watch?v=T72nqdC92PM&t=895s) iteratively improve based on uh um rules

[14:58](https://www.youtube.com/watch?v=T72nqdC92PM&t=898s) that the model is able to produce at

[14:59](https://www.youtube.com/watch?v=T72nqdC92PM&t=899s) different uh u settings. Yeah. Yes.

[15:21](https://www.youtube.com/watch?v=T72nqdC92PM&t=921s) Sorry, did you say big fan of Chundra?

[15:24](https://www.youtube.com/watch?v=T72nqdC92PM&t=924s) >> All right. Uh, that's from a different

[15:25](https://www.youtube.com/watch?v=T72nqdC92PM&t=925s) lab. Uh, I'm also a big fan of the lab

[15:28](https://www.youtube.com/watch?v=T72nqdC92PM&t=928s) that produced Chundra. But yes, took

[15:30](https://www.youtube.com/watch?v=T72nqdC92PM&t=930s) your question uh on Indic benchmark.

[15:32](https://www.youtube.com/watch?v=T72nqdC92PM&t=932s) Yes, we will release the server indic

[15:34](https://www.youtube.com/watch?v=T72nqdC92PM&t=934s) benchmark that we have created for 22

[15:38](https://www.youtube.com/watch?v=T72nqdC92PM&t=938s) languages and it uh spans um a a huge

[15:42](https://www.youtube.com/watch?v=T72nqdC92PM&t=942s) time period starting from 1800s until

[15:45](https://www.youtube.com/watch?v=T72nqdC92PM&t=945s) modern day and also different kinds of

[15:46](https://www.youtube.com/watch?v=T72nqdC92PM&t=946s) layouts, different kinds of documents in

[15:49](https://www.youtube.com/watch?v=T72nqdC92PM&t=949s) Indian languages. You can imagine

[15:50](https://www.youtube.com/watch?v=T72nqdC92PM&t=950s) documents with pros, poetry, literature,

[15:53](https://www.youtube.com/watch?v=T72nqdC92PM&t=953s) uh tables, finance and all of those

[15:55](https://www.youtube.com/watch?v=T72nqdC92PM&t=955s) things. We'll soon release that

[15:57](https://www.youtube.com/watch?v=T72nqdC92PM&t=957s) benchmark uh in public as well.

[16:25](https://www.youtube.com/watch?v=T72nqdC92PM&t=985s) So translation is again uh

[16:27](https://www.youtube.com/watch?v=T72nqdC92PM&t=987s) transliteration is again not directly

[16:30](https://www.youtube.com/watch?v=T72nqdC92PM&t=990s) involved here because in OCR what we

[16:32](https://www.youtube.com/watch?v=T72nqdC92PM&t=992s) care about is high fidelity extraction

[16:35](https://www.youtube.com/watch?v=T72nqdC92PM&t=995s) right uh you want even if there is a

[16:37](https://www.youtube.com/watch?v=T72nqdC92PM&t=997s) mistake in an image you want that

[16:38](https://www.youtube.com/watch?v=T72nqdC92PM&t=998s) mistake to be extracted correctly and

[16:40](https://www.youtube.com/watch?v=T72nqdC92PM&t=1000s) not the model uh uh making changes at

[16:43](https://www.youtube.com/watch?v=T72nqdC92PM&t=1003s) whim uh hence that is not directly

[16:45](https://www.youtube.com/watch?v=T72nqdC92PM&t=1005s) applicable but yes uh what we see is a

[16:48](https://www.youtube.com/watch?v=T72nqdC92PM&t=1008s) lot of data that is coming through

[16:50](https://www.youtube.com/watch?v=T72nqdC92PM&t=1010s) transliteration for even OCR training

[16:52](https://www.youtube.com/watch?v=T72nqdC92PM&t=1012s) now and the um jury is out on what is

[16:56](https://www.youtube.com/watch?v=T72nqdC92PM&t=1016s) the quality of that data and how useful

[16:58](https://www.youtube.com/watch?v=T72nqdC92PM&t=1018s) it is etc

[17:00](https://www.youtube.com/watch?v=T72nqdC92PM&t=1020s) Yeah.

[17:27](https://www.youtube.com/watch?v=T72nqdC92PM&t=1047s) Right. Um there are few things to

[17:29](https://www.youtube.com/watch?v=T72nqdC92PM&t=1049s) consider. Um first is no other model

[17:33](https://www.youtube.com/watch?v=T72nqdC92PM&t=1053s) frontier uh closed source or open model

[17:36](https://www.youtube.com/watch?v=T72nqdC92PM&t=1056s) does well with complex Indian language

[17:39](https://www.youtube.com/watch?v=T72nqdC92PM&t=1059s) documents right so for a size of uh for

[17:43](https://www.youtube.com/watch?v=T72nqdC92PM&t=1063s) a country with 1.4 4 billion people you

[17:47](https://www.youtube.com/watch?v=T72nqdC92PM&t=1067s) want to be able to address their

[17:49](https://www.youtube.com/watch?v=T72nqdC92PM&t=1069s) day-to-day lives in uh uh terms of

[17:51](https://www.youtube.com/watch?v=T72nqdC92PM&t=1071s) document intelligence problems because

[17:53](https://www.youtube.com/watch?v=T72nqdC92PM&t=1073s) there is a lot of paperwork in India

[17:55](https://www.youtube.com/watch?v=T72nqdC92PM&t=1075s) right it is a up and cominging country

[17:58](https://www.youtube.com/watch?v=T72nqdC92PM&t=1078s) and it's still being digitized as we

[18:00](https://www.youtube.com/watch?v=T72nqdC92PM&t=1080s) speak and it's important that

[18:02](https://www.youtube.com/watch?v=T72nqdC92PM&t=1082s) representation or ability to digitize

[18:04](https://www.youtube.com/watch?v=T72nqdC92PM&t=1084s) the country exists to begin with.

[18:06](https://www.youtube.com/watch?v=T72nqdC92PM&t=1086s) Secondly on uh the training side what we

[18:10](https://www.youtube.com/watch?v=T72nqdC92PM&t=1090s) have uh uh done in particular is to

[18:14](https://www.youtube.com/watch?v=T72nqdC92PM&t=1094s) create data that can be added to a lot

[18:18](https://www.youtube.com/watch?v=T72nqdC92PM&t=1098s) of training downstream. So uh we are at

[18:20](https://www.youtube.com/watch?v=T72nqdC92PM&t=1100s) a very early stage in terms of AI

[18:22](https://www.youtube.com/watch?v=T72nqdC92PM&t=1102s) becoming you know a regular parts of our

[18:26](https://www.youtube.com/watch?v=T72nqdC92PM&t=1106s) lives and we need the data to start to

[18:29](https://www.youtube.com/watch?v=T72nqdC92PM&t=1109s) be able to eventually get to a place

[18:30](https://www.youtube.com/watch?v=T72nqdC92PM&t=1110s) where we can uh have personalized agents

[18:34](https://www.youtube.com/watch?v=T72nqdC92PM&t=1114s) in the language you prefer in language I

[18:36](https://www.youtube.com/watch?v=T72nqdC92PM&t=1116s) prefer and however I want in uh uh in

[18:39](https://www.youtube.com/watch?v=T72nqdC92PM&t=1119s) some so to do all of that we need to

[18:41](https://www.youtube.com/watch?v=T72nqdC92PM&t=1121s) start somewhere and the data needs to be

[18:43](https://www.youtube.com/watch?v=T72nqdC92PM&t=1123s) created and if the data is of good

[18:45](https://www.youtube.com/watch?v=T72nqdC92PM&t=1125s) quality then that helps the model become

[18:47](https://www.youtube.com/watch?v=T72nqdC92PM&t=1127s) sota and If a model is sot then uh from

[18:52](https://www.youtube.com/watch?v=T72nqdC92PM&t=1132s) uh insurance agencies to government

[18:54](https://www.youtube.com/watch?v=T72nqdC92PM&t=1134s) organizations to others who care about

[18:57](https://www.youtube.com/watch?v=T72nqdC92PM&t=1137s) sovereignity in AI right uh as a

[18:59](https://www.youtube.com/watch?v=T72nqdC92PM&t=1139s) government body I cannot have a model

[19:02](https://www.youtube.com/watch?v=T72nqdC92PM&t=1142s) deployed elsewhere and I don't know

[19:03](https://www.youtube.com/watch?v=T72nqdC92PM&t=1143s) where the data is going for uh uh the

[19:06](https://www.youtube.com/watch?v=T72nqdC92PM&t=1146s) transcriptions so I need to be able to

[19:09](https://www.youtube.com/watch?v=T72nqdC92PM&t=1149s) control where the data is sent and when

[19:11](https://www.youtube.com/watch?v=T72nqdC92PM&t=1151s) it is used how much it is used etc. So

[19:14](https://www.youtube.com/watch?v=T72nqdC92PM&t=1154s) sovereignity becomes very crucial and

[19:16](https://www.youtube.com/watch?v=T72nqdC92PM&t=1156s) hence this model really is now uh uh

[19:18](https://www.youtube.com/watch?v=T72nqdC92PM&t=1158s) like it's been what four months since we

[19:20](https://www.youtube.com/watch?v=T72nqdC92PM&t=1160s) launched and already we are we are

[19:22](https://www.youtube.com/watch?v=T72nqdC92PM&t=1162s) digitizing 35 million pages. So that is

[19:25](https://www.youtube.com/watch?v=T72nqdC92PM&t=1165s) that shows that the market was waiting

[19:27](https://www.youtube.com/watch?v=T72nqdC92PM&t=1167s) for something sovereign in this space

[19:28](https://www.youtube.com/watch?v=T72nqdC92PM&t=1168s) that can really kickstart uh the AI

[19:31](https://www.youtube.com/watch?v=T72nqdC92PM&t=1171s) digitization wave in India. So yeah

[19:34](https://www.youtube.com/watch?v=T72nqdC92PM&t=1174s) primarily like three aspects one on uh

[19:36](https://www.youtube.com/watch?v=T72nqdC92PM&t=1176s) sovereignity the other is the model uh

[19:39](https://www.youtube.com/watch?v=T72nqdC92PM&t=1179s) capability itself and the third is data

[19:41](https://www.youtube.com/watch?v=T72nqdC92PM&t=1181s) uh that is required to train these

[19:43](https://www.youtube.com/watch?v=T72nqdC92PM&t=1183s) models.

[19:54](https://www.youtube.com/watch?v=T72nqdC92PM&t=1194s) Yeah, it is it is uh um 40% uh indic and

[19:59](https://www.youtube.com/watch?v=T72nqdC92PM&t=1199s) then uh the rest is English and

[20:01](https://www.youtube.com/watch?v=T72nqdC92PM&t=1201s) comprises of math and code etc.

[20:08](https://www.youtube.com/watch?v=T72nqdC92PM&t=1208s) >> All right.

[20:09](https://www.youtube.com/watch?v=T72nqdC92PM&t=1209s) Just a curious question.

[20:24](https://www.youtube.com/watch?v=T72nqdC92PM&t=1224s) Um currently the uh the deployments

[20:28](https://www.youtube.com/watch?v=T72nqdC92PM&t=1228s) we've made uh with this model are in

[20:30](https://www.youtube.com/watch?v=T72nqdC92PM&t=1230s) different states uh uh trying to

[20:33](https://www.youtube.com/watch?v=T72nqdC92PM&t=1233s) digitize regional languages and along

[20:35](https://www.youtube.com/watch?v=T72nqdC92PM&t=1235s) with all the English and mixed language

[20:38](https://www.youtube.com/watch?v=T72nqdC92PM&t=1238s) uh uh documents and hence we'll soon uh

[20:42](https://www.youtube.com/watch?v=T72nqdC92PM&t=1242s) be able to train with the um uh feedback

[20:47](https://www.youtube.com/watch?v=T72nqdC92PM&t=1247s) we get from uh the current deployment.

[20:49](https://www.youtube.com/watch?v=T72nqdC92PM&t=1249s) So yeah, we have started that uh

[20:50](https://www.youtube.com/watch?v=T72nqdC92PM&t=1250s) pipeline as well.

[21:07](https://www.youtube.com/watch?v=T72nqdC92PM&t=1267s) >> [music]
