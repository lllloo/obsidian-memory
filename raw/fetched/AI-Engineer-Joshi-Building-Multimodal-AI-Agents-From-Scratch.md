---
title: "Building Multimodal AI Agents (From Scratch)"
description: MongoDB 的 Apoorva Joshi 示範文件助理除了視覺模型，還需要工具迴圈、保留視覺脈絡的檢索與延續對話的記憶
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/640KMYtxCeI-building-multimodal-ai-agents-from-scratch
published: 2025-06-27
tags:
  - rag
  - memory
  - ai-agent
---

> [影片](https://www.youtube.com/watch?v=640KMYtxCeI)，上架日以台灣時間計。場次：AI Engineer World's Fair 2025（2025-06-03 至 2025-06-05）。AI Engineer 官方閱讀頁由 defuddle 轉存，Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=building-multimodal-ai-agents-from-scratch&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/640KMYtxCeI/hqdefault.jpg)

## Slide chapters

57 slide and demo groups · Timestamps are approximate.

![Title slide introducing Apoorva Joshi and the multimodal AI agents workshop.](https://assets.ai.engineer/sites/aiecode2025/sha256/f9bc6752b9a697041b6c9c4bcf0c51be837f4a0bb6b112925d9f7af0de95ec30.webp)

Building Multimodal AI Agents (From Scratch) 0:21 Apoorva Joshi introduces a workshop where participants will build their own multimodal AI agent from scratch.

![Apoorva Joshi introduces her MongoDB role, previous data science work, and interests.](https://assets.ai.engineer/sites/aiecode2025/sha256/4bdcd8c3b2e46b13abf0bcc22adccef1df4ae8f6d3c9517ff52d77e8c69e663e.webp)

whoami 0:44 Apoorva Joshi leads the workshop and builds AI developer workshops at MongoDB. She previously spent about six years as a data scientist in cybersecurity.

![Agenda covering AI agents, their components, multimodality, building a multimodal agent, and questions.](https://assets.ai.engineer/sites/aiecode2025/sha256/6858ea1f55c71a21ac06fa4aaf13a6b4f2e429eb431509a8fcbad03f410a7b78.webp)

Agenda 1:47 The workshop covers AI agent concepts and multimodality, then combines them to build a multimodal AI agent from scratch in Python.

![Section title: What are AI Agents?](https://assets.ai.engineer/sites/aiecode2025/sha256/6e44a23f86fbdf17c75b1bc4e7c53b94f8f9d69c27f6663e6b4afd4d815cacee.webp)

What are AI Agents? 2:32 The speaker opens the section by asking what AI agents are, why they are needed, and how much experience the audience has with them.

![An AI agent uses an LLM to reason, plan, and execute and iterate with tools.](https://assets.ai.engineer/sites/aiecode2025/sha256/a86993347a281f8e5a4857265f5c3f52c3d31abeae407bcc4d658374133ec6ab.webp)

What is an AI agent? 3:01 The speaker defines an AI agent as a system that uses an LLM to reason through a problem, plan a solution, and execute and revise the plan using tools.

![Diagram of a prompt passing through an LLM to an answer, alongside the slide's stated limitations of simple prompting.](https://assets.ai.engineer/sites/aiecode2025/sha256/d1d7431cdcd273a5238924d4aac757c82d2b908538af71c015e1254144406b07.webp)

Simple prompting 3:27 The speaker describes simple prompting as relying on pretrained knowledge, with limitations in handling missing information, complex tasks, personalization, and revision.

![Diagram showing a knowledge base providing context to an LLM, with the slide's stated benefits and limitations of retrieval-augmented generation.](https://assets.ai.engineer/sites/aiecode2025/sha256/243e299746084840d8b638465287816d5879cbbb793dd0c15a55bf702c10dd3d.webp)

Retrieval-Augmented Generation 4:11 RAG supplies an LLM with context from a knowledge base, giving it relevant information and allowing light personalization. The slide says it still cannot handle complex, multi-step tasks or refine its responses.

![An agent diagram connects an LLM with tools, memory, actions and results. The slide lists capabilities and higher cost and latency.](https://assets.ai.engineer/sites/aiecode2025/sha256/d8ce973c2b2468f6f6e5cf8cfd3e9243a284fa12545cb7f238239c9124cbdd12.webp)

AI agents 5:05 An agent uses tools and past interactions to decide what to do next, feeding results back into the LLM. This supports complex tasks and personalization, with higher cost and latency.

![Four criteria: unstructured complex tasks, high latency tolerance, acceptable non-deterministic outputs and long-term personalization.](https://assets.ai.engineer/sites/aiecode2025/sha256/82e27c4d4a677b4bcca6c096cf0b8621f90888851256df64fcb0f47db711e61f.webp)

When to use AI agents? 6:20 Consider an agent if the steps in a complex task are hard to predict. Other reasons to consider one include high latency tolerance, acceptance of varying outputs, or a need for long-term personalization.

![Section title: Components of an AI Agent.](https://assets.ai.engineer/sites/aiecode2025/sha256/25c4c8599d0a87d715ebc35755277fa78070bcc5184fb6556e3a3c811effcf77.webp)

Components of an AI Agent 7:18 The speaker introduces the components that help explain how AI agents work.

![Components listed: perception and planning and reasoning.](https://assets.ai.engineer/sites/aiecode2025/sha256/01d30ce1c5390125cdd5251fac497ebdef3fddfa4b83443f39562bf4fd39a245.webp)

Components of an AI agent 7:19 Perception gathers information about the agent’s environment. Planning and reasoning help the agent work through a problem and decide how to solve it.

![Components listed: perception, planning and reasoning, and tools (actions).](https://assets.ai.engineer/sites/aiecode2025/sha256/f8771df2b8e9563a8402d97f9c50e7aa6bbcba5885b327eb6cd8bd83b5e0e6a9.webp)

Components of an AI agent 7:29 Once an agent gathers information and works out a plan, it needs a way to act. Tools provide external interfaces that let the agent carry out those actions.

![Components listed: perception, planning and reasoning, tools (actions), and memory.](https://assets.ai.engineer/sites/aiecode2025/sha256/f354a4610a36df4b68b8dd2bf53e68d0bc16d31b82fd05931f4db8acc6f9760d.webp)

Components of an AI agent 7:39 An agent typically has four components. Perception gathers information, planning and reasoning turn it into a plan, tools let the agent act, and memory helps it learn from past interactions.

![Section title: Perception.](https://assets.ai.engineer/sites/aiecode2025/sha256/b0c7f377e5b6c89e69d15037588617fd0b7cf1f3c0d2d35023cad981cef9fced.webp)

Perception 8:18 The first component gets a closer look. How does an agent gather information from its environment, whether through a user interaction or an incoming message?

![Perception gathers information about the environment through text, images, speech, multimodal inputs, and physical sensors.](https://assets.ai.engineer/sites/aiecode2025/sha256/a0000efb15515952be8d1b2207dc907f64f0a62ab08f89612f9d6919505366bf.webp)

Perception 8:22 An agent can gather information from text, images, speech, physical sensors or a combination of inputs. An email or Slack message can trigger the agent even when nobody is interacting with it directly.

![Section slide titled Planning and reasoning.](https://assets.ai.engineer/sites/aiecode2025/sha256/6ffa0de49ec8e2c22b29d6cea53e2e125fa7a652df2aa81c1f1512759dc21653.webp)

Planning and reasoning 8:59 The workshop moves from what an agent takes in to how its language model decides what to do with a user’s request.

![A neural network labeled LLM is equated with a brain labeled the agent’s brain.](https://assets.ai.engineer/sites/aiecode2025/sha256/ce03cdfa4b9fdb92702df42aad4df79360a02b9cffabdf4f8a29ee5a379ff5d8.webp)

LLM as the brain of the agent 9:20 The diagram equates the LLM with the agent’s brain. Given a user request, the model decides how to approach the problem. Prompts guide that planning and reasoning.

![Planning without feedback creates a static action plan from an initial understanding of the problem.](https://assets.ai.engineer/sites/aiecode2025/sha256/9c307bab016003fc107b0b2e2922569b8fba742f76df66b60543ccbedfd5150b.webp)

Planning without feedback 9:28 The LLM makes a plan from its initial understanding of the problem and sticks to it. Neither tool results nor information from its own reasoning prompt it to revise the plan.

![Four panels compare few-shot and zero-shot prompting with chain-of-thought versions using a ball-counting problem.](https://assets.ai.engineer/sites/aiecode2025/sha256/06b5797f5e1a43b79c665ae67838abaa1577c2124a6e8630728d7b89c0dc6684.webp)

Chain-of-thought prompting examples 9:53 Both direct prompts give the wrong answer, 8. A worked example or the instruction “Let’s think step by step.” gets the model to halve 16 twice, first to find 8 golf balls and then 4 blue ones.

![Planning with feedback refines an execution plan based on past actions.](https://assets.ai.engineer/sites/aiecode2025/sha256/a233aa372f68ea31aa08926a7ec539a6e7215e370fc9744da03b8c594df93a38.webp)

Planning with feedback 10:36 An agent can revise its initial plan as it works. Each tool result or earlier reasoning step gives the model information it can use to decide what to do next.

![ReAct combines reasoning traces and actions, adjusting plans using information from tools; an example shows a sequence of searches and observations.](https://assets.ai.engineer/sites/aiecode2025/sha256/bb5cfd07e7928fc60d22dd4516313dde75258587a261ad3f3a56071b574c2cbf.webp)

Planning with feedback: ReAct 10:43 ReAct alternates reasoning, action and observation. When a search for Front Row fails, the model uses a suggested match, Front Row (software), to try again and finds that keyboard function keys can control it.

![Section divider titled Tools.](https://assets.ai.engineer/sites/aiecode2025/sha256/8ae4b5b7d5da5d38013865119bf88da68a1421d193f8071de371e28cf783e569.webp)

Tools 11:18 The talk moves from how an agent plans its next action to the tools it uses to interact with the outside world.

![Tools are interfaces agents use to interact with the external world; examples include search, weather APIs, vector databases, and specialized ML models.](https://assets.ai.engineer/sites/aiecode2025/sha256/646b47dea606b79bd1e280ebd56782f7af9979b9a1e5f12704991c071e23de01.webp)

Tools 11:40 Tools give an agent access to resources beyond the model. An agent can search Wikipedia, check a weather API, query a vector database or call a specialized machine learning model.

![A Python weather function takes a city string and returns a fixed temperature.](https://assets.ai.engineer/sites/aiecode2025/sha256/dce0cfa6b6511af4b2b338f5c41c3a5cceeb430776d563f87c515927d7edd168.webp)

Define the tool 11:42 The model decides when to call get\_weather and which city to pass. The application runs the Python function. This example always returns 44F, regardless of the city.

![A weather function is shown alongside a schema specifying its name, description, and city string parameter.](https://assets.ai.engineer/sites/aiecode2025/sha256/f85019f126128ad51f929e6d7a0d5804565b8d65cd67a21f04e1b410dada875c.webp)

Define the tool schema 12:16 The Python function shows what runs. The JSON schema alongside it tells the model which tool to call, what it does and what input to supply. The city parameter in get\_weather maps to a string described as a city name.

![Section title slide reading Memory.](https://assets.ai.engineer/sites/aiecode2025/sha256/d0b4ad9af934231c5ef0bd2766143c0232b8bdd5374bcc9313e97043b30ba5ab.webp)

Memory 12:47 The final component is memory, which lets an agent store and recall past conversations and learn from those interactions.

![Diagram contrasts insights from one conversation with insights gathered across multiple conversations over time.](https://assets.ai.engineer/sites/aiecode2025/sha256/cc5510981773adaed3fc8f605c112524ab2cfeebfa6407696822a536e3199a53.webp)

Short-term and long-term memory 12:52 Short-term memory lets an agent recall information from a single conversation. Long-term memory draws on multiple conversations over time, letting the agent learn from past interactions.

![A QR code and link to a talk about managing agent memories.](https://assets.ai.engineer/sites/aiecode2025/sha256/3a0e3ec3cc576aaeb91d1a3a372d6f377fece7cef4fce1e20bb3461848fabd3e.webp)

How to CRUD agent memories 13:54 The lab covers short-term memory. For a deeper look at creating, reading, updating and deleting agent memories, the speaker shares a QR code and short URL for an earlier talk.

![A user asks an agent about the weather in San Francisco.](https://assets.ai.engineer/sites/aiecode2025/sha256/5cb9e8e34403e64af837567558f44deca4e3880c35a3b05070c20d4f326bb38f.webp)

How agents work: user query 14:10 The walkthrough starts with a user asking for today’s weather in San Francisco. The question goes directly to the agent, which receives the request in natural language.

![A user sends a weather question to an agent, which forwards it to an LLM.](https://assets.ai.engineer/sites/aiecode2025/sha256/19d507e4c7e6244438e4798c03f88d460b68ca1b037e9cce4f0760207139e581.webp)

How agents work: forwarding to an LLM 14:16 The agent forwards the user’s weather question unchanged to a large language model (LLM). The two arrows show where the model fits into the application, with the agent handling the user’s request and passing it to the model.

![An agent sends a weather question to an LLM, which selects a weather API and city argument.](https://assets.ai.engineer/sites/aiecode2025/sha256/c9c0675e7574e3507de06d70c2ae2e8928077a9bc1694db881325d2a0c839688.webp)

How agents work 14:58 The LLM has access to a weather API, a search API and memory. For this question, it selects the Weather API, interprets SF as San Francisco and sends the agent a structured tool request with the city argument.

![The agent calls the weather API with San Francisco as the city argument.](https://assets.ai.engineer/sites/aiecode2025/sha256/6f5f8d659cdaa6e97311f6563f6c8fc98592b115f7b776a8af0185228eb5dd06.webp)

How agents work 15:00 The LLM supplies the tool name and arguments. The agent’s own code executes the call, sending San Francisco as the city parameter to the Weather API.

![The weather API returns a temperature of 72F to the agent.](https://assets.ai.engineer/sites/aiecode2025/sha256/beb1b4e530839f724c8add39e18af3eab67b0c4c8b0d6691761bba3788fbfebe.webp)

How agents work 15:19 In this example, the Weather API returns a temperature of 72°F to the agent. The agent then passes the result to the LLM, which can decide whether it has enough information to answer or needs another tool call.

![The agent forwards the weather API's temperature response to the LLM.](https://assets.ai.engineer/sites/aiecode2025/sha256/65f2123895fd534f9e94bd5cc518cc556c20d655697f9e66b0c3d082144ac179.webp)

How agents work 15:28 The LLM selects the Weather API and supplies San Francisco as the city. The agent executes the call and passes the 72°F result back to the LLM, which can request more information or generate an answer.

![The LLM generates a sunny, 72F weather response, which the agent sends to the user.](https://assets.ai.engineer/sites/aiecode2025/sha256/20df6633e15bcae15265a3dcb6a392e5baf8dc5942c6968b69a02d2377d7913e.webp)

How agents work 15:43 The LLM turns the weather result into a sentence, and the agent forwards it to the user. The example answer describes San Francisco as sunny and 72°F, although the API response shown contains only the temperature.

![Section title slide reading “Multimodality.”](https://assets.ai.engineer/sites/aiecode2025/sha256/f90b1ad7ba3468a5331c583d649da3942744532450c95b74781296f8b4814017.webp)

Multimodality 16:04 The talk moves from how agents call tools to how models work with different kinds of data, including text, images, audio and video.

![Definition of multimodality as processing, understanding, and sometimes generating text, images, audio, video, and other data.](https://assets.ai.engineer/sites/aiecode2025/sha256/4873f8ae696c5515792e6f106d4832e1c94a433d38b683ae5c7a9ce665f514a2.webp)

What is multimodality? 16:05 Multimodal models can process and understand several kinds of data, including text, images, audio and video. Some can also generate them. The lab focuses on text and images.

![Title slide introducing real-world examples of multimodal data.](https://assets.ai.engineer/sites/aiecode2025/sha256/3509d226224ce8fc0f2f425e88920ae0824bc176d72358d8a6e86971b6968553.webp)

Real-world examples of multimodal data 16:41 This section introduces documents that combine images and text. The speaker points to research papers and financial reports, where graphs and tables appear alongside written analysis.

![Text, images, audio and video pass through a multimodal embedding model to produce a vector.](https://assets.ai.engineer/sites/aiecode2025/sha256/eb535193a505a435c72c818ba059e55035d52caacfed2d177ff4397991740ac0.webp)

Multimodal embedding models 17:11 A multimodal embedding model converts text, images, audio or video into numerical vectors. Those vectors let a search system retrieve different kinds of content together.

![Examples of text, image, and voice interfaces in AI assistants.](https://assets.ai.engineer/sites/aiecode2025/sha256/bc080f5470f3b5034cd1751fceea3686387900c3b70ef468926f1ca4abc38e99.webp)

Multimodal assistant examples 17:39 DeepSeek shows a typed question about self-attention. In Claude, a user attaches a screenshot and asks for an explanation of an equation. The speaker identifies ChatGPT’s voice mode as another way to interact with an assistant.

![Multimodal data and embedding models combine with multimodal language models augmented with tools and memory.](https://assets.ai.engineer/sites/aiecode2025/sha256/2e061fc631edaa6e902e4ca1662ccb4a5b1855db1435f1b897da2064fadf53ad.webp)

Multimodal Agents 18:01 A multimodal agent combines embedding models with an LLM equipped with tools and memory. The tools let the LLM search across data such as charts, documents and audio, then reason over what it finds to solve a problem.

![A slide introduces building a multimodal AI agent.](https://assets.ai.engineer/sites/aiecode2025/sha256/44d7289cbab7eb001505513467b98ab16124a053ed83cce093399623edb048f3.webp)

Let’s build a multimodal AI agent! 18:17 The hands-on portion begins with a simple agent built from scratch. The speaker strips away abstractions to show what it takes to give a multimodal LLM tools to search and reason over different kinds of data.

![Objectives: answer questions about documents with mixed modalities and explain charts and diagrams; an arrow points to a reaction image.](https://assets.ai.engineer/sites/aiecode2025/sha256/f567705e802e762d94627a53742901cc4c99114756058857611bb8a4aefed6e6.webp)

Objectives 19:11 The agent has two jobs: answer questions across a collection of documents and explain charts and diagrams. The second build highlights the catch: the documents mix different kinds of content, so the agent must search across modalities.

![Documents are split into text, images and tables; text is chunked, images and tables are summarized, and a text embedding model produces embeddings.](https://assets.ai.engineer/sites/aiecode2025/sha256/7b4b35a2adbb772117ed7042fb97d0c0e7f1fbdbaee15ed971047a66759eff19.webp)

Preparing mixed modality documents for retrieval 19:36 An ML model separates documents into text, images and tables. The pipeline splits text into chunks and summarizes images and tables in words. A text embedding model then turns both the chunks and summaries into searchable vectors.

![Documents are split into text, images and tables; chunked text and the other elements feed a multimodal embedding model.](https://assets.ai.engineer/sites/aiecode2025/sha256/e188c1c79432eebc48423e17025b050cef37cda41d77e0a2df0450c249c8f3fb.webp)

Preparing mixed modality documents for retrieval 20:35 A multimodal embedding model removes the summarization step. The pipeline still extracts text, images and tables separately and chunks the text, but it sends the images and tables directly to the same model that embeds the text chunks.

![Two limitations: context loss due to chunking and complex element extraction pipelines.](https://assets.ai.engineer/sites/aiecode2025/sha256/a1c7f64351c37d6a4fe21deee3f4d8ac111fc465b46031a589cf5b52132c7f73.webp)

Limitations 20:59 Both retrieval approaches can lose context where one text chunk ends and the next begins. They also require a complex pipeline to identify and extract the different elements in each document.

![CLIP routes images and text through separate vision and text trunks, alongside a plot of their embeddings.](https://assets.ai.engineer/sites/aiecode2025/sha256/dc209e013f66815f888f47713cd07dd97d86ae04e61de3a2dae43f6c80a01d72.webp)

CLIP-based embedding models 22:31 CLIP encodes images and text through separate networks. The plot illustrates a modality gap: an image of a passage and its transcription sit far apart, while unrelated texts can end up closer together.

![A diagram shows visual and text query or document inputs passing through voyage-multimodal-3 to produce an embedding.](https://assets.ai.engineer/sites/aiecode2025/sha256/04b760a5476e9bf5258fbf543b352896267b21a916975376fe6747065a407e0b.webp)

Enter VLM-based embedding models 22:46 The vision-language model voyage-multimodal-3 uses one encoder for visual and textual content. A query or document can contain both, and the model produces a single embedding that represents their features together.

![Documents are converted to screenshots and passed through a multimodal embedding model to produce embeddings.](https://assets.ai.engineer/sites/aiecode2025/sha256/a53544cd452374621ab7398902b79cd13ae5ba7d7d7f6bea702b42f570e9fd35.webp)

Screenshots are all you need 23:15 A multimodal embedding model takes a screenshot of a document and encodes its text, images and tables together. This preserves the relationships between them and simplifies preparation for retrieval.

![Section title: Multimodal Agent: Data Preparation.](https://assets.ai.engineer/sites/aiecode2025/sha256/f670e800ce7f67d643a889e7bdb04831e41c672ccd576229d8b813a6fedf1df0.webp)

Multimodal Agent: Data Preparation 24:02 This section introduces how to prepare the documents the agent will use to answer questions, starting with converting each document into screenshots.

![Documents become screenshots, which are stored in blob storage and embedded; image IDs and embeddings go to MongoDB.](https://assets.ai.engineer/sites/aiecode2025/sha256/e38aa45908bb5787540cc183d4b4e9c74c1e00cf2168f57e9f6a88bcc2550f61.webp)

Document preparation pipeline 28:08 Each document page becomes a screenshot. The demo stores images locally, with blob storage as a production option. MongoDB stores each image ID alongside the embedding that voyage-multimodal-3 generates from the screenshot.

![Title slide reading Multimodal Agent: Agent Workflow.](https://assets.ai.engineer/sites/aiecode2025/sha256/eff76e56d5fe993a6267d8e4f7f8fc5ed27509578428ac1b9f5bd5b9b9757967.webp)

Multimodal Agent: Agent Workflow 31:41 The focus shifts from preparing documents to handling a user’s question. The agent uses a multimodal embedding model for retrieval and a multimodal LLM to interpret text and images together.

![The agent retrieves image IDs through vector search, fetches images from blob storage, and sends the question and images to the multimodal model.](https://assets.ai.engineer/sites/aiecode2025/sha256/e03a8368f338cb32d7ce2066ea7b7845afb90be4d681c919ba7fb68251cc5305.webp)

Multimodal agent workflow 33:09 The agent forwards the user’s question to a multimodal LLM. When the LLM requests vector search, the agent gets matching image IDs, fetches the images from blob storage and sends them back to the LLM with the question.

![A user sends a question to an agent.](https://assets.ai.engineer/sites/aiecode2025/sha256/901772fb07d43073164a449abd93f38a649f435ae55385532dab40f183e7b24d.webp)

User question to agent 33:40 The user’s question starts the workflow. The speaker explains that the LLM may be able to answer directly, without calling a tool, if the user simply wants a summary of an image they supplied.

![Title slide reading “Multimodal Agent: Memory Management.”](https://assets.ai.engineer/sites/aiecode2025/sha256/f9775e392c6456f3838fb2bf5f3f4c30d15c46a49972738b7d4fb96b154a8ded.webp)

Multimodal Agent: Memory Management 34:00 The workshop turns to short-term memory, which lets the agent follow a conversation across multiple turns. A session ID distinguishes one conversation from another.

![A user sends a question and session ID; MongoDB retrieves session history, which accompanies the question to the LLM.](https://assets.ai.engineer/sites/aiecode2025/sha256/2edee4d4ce2a6b3eff8021b8be4308422872e6cbd5f7be6ce282d3169a458c5f.webp)

Agent short-term memory flow 34:26 The agent uses the session ID to retrieve previous turns from MongoDB. It sends that history alongside the new question to the LLM, which uses the conversation context to decide whether to call a tool.

![A lab link and QR code alongside notes about reference documentation, code placeholders, and the solutions notebook.](https://assets.ai.engineer/sites/aiecode2025/sha256/d06f62e4be2f70083e9dfc4a3efb512f56535b16bde96191f3f45f89e469bc3e.webp)

Hands-on lab instructions 35:27 Open mdb.link/multimodal-lab on a laptop and follow the GitHub README to get set up. The books icon marks reference documentation, marks where to write code, and solutions.ipynb contains the worked solutions.

Read the talk

## Building Multimodal AI Agents (From Scratch)

A document assistant needs more than a vision model: it needs a tool loop, retrieval that preserves visual context, and memory that carries the conversation forward.

From a talk by [Apoorva Joshi](https://ai.engineer/speakers/apoorva-joshi)

Before you start: Basic Python and familiarity with LLM prompts are sufficient; prior experience with retrieval-augmented generation will help with the retrieval sections.

At a glance

### Ideas worth remembering

- An agent earns its extra cost and latency when the next step is hard to predict and depends on what earlier tools returned.
- The model selects a tool and supplies its arguments. Application code runs the function and returns the result so the model can decide what to do next.
- Embedding a whole page keeps a chart and its surrounding prose together without extracting and summarizing each visual element separately.
- Page screenshots still lose context across page breaks. Storing page numbers lets retrieval expand a match to the preceding and following pages.
- When vector search returns only image references, the application must fetch the screenshots from storage and send them to the multimodal model with the question and conversation history.

01 [0:16 ↗](https://www.youtube.com/watch?v=640KMYtxCeI&t=16s)

### What makes an assistant an agent?

What does it take to build an assistant that can reason about a request, use tools, and work with images as well as text? Apoorva Joshi’s workshop approaches that question in plain Python, starting with the components before assembling a multimodal agent. Joshi is an AI-focused developer advocate at MongoDB, with a background in cybersecurity data science. The workshop moves from agent fundamentals to multimodality, then into a hands-on implementation.

![Agenda slide listing AI agents, components of an AI agent, multimodality, building a multimodal AI agent, and Q&A.](https://ai.engineer/api/talk-essay-media/3db5571dd9ffc6436b95400c0fc39c63eef0a2430168617198053ac4af17912a)

Workshop agenda: AI agents, their components, multimodality, and building a multimodal agent.

An **agent** uses an LLM to reason through a problem, create a plan, and execute and revise that plan with tools. The useful distinction is how much responsibility the application gives the model for deciding what happens next.

[0:16](https://www.youtube.com/watch?v=640KMYtxCeI&t=16s) [1:09](https://www.youtube.com/watch?v=640KMYtxCeI&t=69s)

02 [3:25 ↗](https://www.youtube.com/watch?v=640KMYtxCeI&t=205s)

### Choose how much autonomy the task needs

Joshi distinguishes three interaction patterns:

| Pattern | Information available | How work proceeds |
| --- | --- | --- |
| Simple prompting | Pretrained, parametric knowledge | Answer the supplied prompt |
| Retrieval-augmented generation | External information added as context | Retrieve information, then answer |
| Agent | Tools, their results, and past interactions | Select actions and revise the next step |

In the simple prompting baseline, the model has no external source for missing information. RAG supplies that information and can support light personalization when the retrieved sources contain relevant user context. In Joshi’s comparison, neither baseline supplies the autonomous, multistep feedback loop that lets an agent change its approach after seeing a result. The agent makes those sequencing decisions itself.

**Use agents when the task warrants their additional cost and latency.** Planning, tool use, and correction can require repeated model calls. Good candidates include workflows whose steps are difficult to predict, tasks that tolerate slower responses and variable outputs, and applications that benefit from personalization over time. The same input need not produce the same result; Joshi notes that an agent’s sequence of decisions amplifies this variability. Joshi [makes](https://www.youtube.com/watch?v=640KMYtxCeI&t=369s) an exception for the workshop. “But we are building an AI agent today, so for today, let's just throw an agent at the problem, a simple problem.”

![AI agents slide showing tools and memory connected to an LLM, an action-result feedback loop, three benefits, and higher cost and latency.](https://ai.engineer/api/talk-essay-media/80bbbe2f4702a601a31acdcd0407a524436a0574adf2a2456da4cfba810b8af0)

AI agents combine tools, memory, and an action-result loop, with higher cost and latency.

03 [7:12 ↗](https://www.youtube.com/watch?v=640KMYtxCeI&t=432s)

### Inputs, plans, and feedback

The agent has four components: **perception** gathers information, **planning and reasoning** determine an approach, **tools** act on the outside world, and **memory** retains past interactions. The resemblance to human problem-solving is intentional: these components give the software enough autonomy to carry out a task.

Perception begins with inputs. A person might submit a query, or an email or Slack message might trigger the application. Text is one input format; images, voice, and video expand what the agent can observe. This implementation limits its scope to text and images.

The LLM supplies planning and reasoning, guided by a prompt. Joshi first describes **planning without feedback**: the model forms a plan from its initial understanding without revising it in response to tool outcomes. She presents chain-of-thought prompting in this category. A zero-shot instruction asks the model to work step by step; a few-shot prompt supplies worked examples that guide its approach to the next problem.

**Planning with feedback** lets new observations change the next action. The workshop uses [ReAct](https://arxiv.org/abs/2210.03629), which interleaves reasoning and acting:

1. Determine an action that could advance the task.
2. Execute the selected tool.
3. Return the result as an observation.
4. Use that observation to decide what to do next.
5. Continue until the model can produce a final answer.

The operational difference is the return path: tool results become inputs to another decision, rather than merely outputs of a fixed plan.

[7:12](https://www.youtube.com/watch?v=640KMYtxCeI&t=432s) [7:22](https://www.youtube.com/watch?v=640KMYtxCeI&t=442s)

04 [11:21 ↗](https://www.youtube.com/watch?v=640KMYtxCeI&t=681s)

### The model requests a tool; Python executes it

Tools can expose weather and search APIs, vector stores, or specialized machine-learning models. They are usually represented as functions. A tool-capable LLM can select a function and supply its arguments, but **the application must execute the function**. A generated tool call is a request for an action, not evidence that the action happened.

The model also needs a tool schema: the function’s name, a description of its purpose, and its parameters with types and descriptions. Joshi mentions JSON schemas and MCP as ways of exposing tool definitions. Her weather example accepts a city as a string. In Python, that contract can be represented directly:

python

```python
weather_schema = {
    "name": "get_weather",
    "description": "Get today's weather for a city.",
    "parameters": {
        "type": "object",
        "properties": {
            "city": {
                "type": "string",
                "description": "The city to get weather for.",
            }
        },
        "required": ["city"],
    },
}
```

This describes the available operation. The weather client and the code that dispatches a model’s request to it remain separate responsibilities.

![Tools slide with a weather function on the left and a schema defining its name, description, and city parameter on the right.](https://ai.engineer/api/talk-essay-media/60087fbff634832632bcc2dea352ece84a5504e8a300f59ebc292e9571f7b5ea)

A weather tool function alongside its tool schema.

[11:21](https://www.youtube.com/watch?v=640KMYtxCeI&t=681s) [11:46](https://www.youtube.com/watch?v=640KMYtxCeI&t=706s)

05 [12:50 ↗](https://www.youtube.com/watch?v=640KMYtxCeI&t=770s)

### Follow a weather question through the loop

Memory completes the component model. **Short-term memory** stores and retrieves information within one conversation. **Long-term memory** stores, updates, and retrieves information across conversations, supporting personalization over time. The lab implements short-term memory; cross-conversation learning is outside its scope.

Consider the workshop’s weather question: what is the weather in San Francisco today? The agent is the surrounding software system, which forwards that query to an LLM. The model has descriptions of weather and search tools, along with past interactions. It selects the weather tool and extracts San Francisco as the city argument.

Python then calls the weather API with the selected arguments and returns the API’s response to the model. At that point, the model can request another tool if it still needs information, or generate a natural-language answer from the returned temperature. This is the complete feedback loop: request, execution, observation, and a new decision. The model never has to be the component that performs the network request.

[12:50](https://www.youtube.com/watch?v=640KMYtxCeI&t=770s) [12:55](https://www.youtube.com/watch?v=640KMYtxCeI&t=775s)

06 [15:57 ↗](https://www.youtube.com/watch?v=640KMYtxCeI&t=957s)

### Retrieve documents and interpret figures

Multimodality extends the inputs a model can process and, depending on the model, the outputs it can generate. Research papers, financial reports, organizational reports, and healthcare documents routinely mix prose with graphs, images, and tables. Understanding these documents requires preserving relationships across those forms of information.

Two model roles matter:

- **Multimodal embedding models** turn different input types into vectors for retrieval through methods such as vector search, hybrid search, or graph-based retrieval.
- **Multimodal LLMs** interpret those inputs and generate responses. Joshi cites **DeepSeek**, **Claude**, and **ChatGPT** voice mode as examples of the broader multimodal model landscape; supported input and output formats depend on the particular model.

Give a multimodal LLM tools for searching multimodal data, then let it use the results to solve a problem, and the tool loop becomes a multimodal agent.

The Python assistant has two objectives: answer questions over a large document corpus, and explain or analyze a chart or diagram supplied by the user. Joshi’s everyday example is taking a screenshot of an equation in a research paper and asking Claude to explain it. The additional challenge for this agent is searching a corpus where text, images, and tables are interleaved. Before the agent can reason about a relevant figure, the retrieval system has to find it without stripping away its context.

![Objectives slide with two bullets, green emphasis on mixed modalities, and an arrow pointing to a reaction image.](https://ai.engineer/api/talk-essay-media/675dde08aff18c57bb321d628fef4451f3cc25253da30c25c66e12ce87075b9a)

Answer questions about documents with mixed modalities and explain charts and diagrams.

[15:57](https://www.youtube.com/watch?v=640KMYtxCeI&t=957s) [16:08](https://www.youtube.com/watch?v=640KMYtxCeI&t=968s)

07 [19:39 ↗](https://www.youtube.com/watch?v=640KMYtxCeI&t=1179s)

### What extraction pipelines lose

A text-only RAG pipeline typically chunks documents, embeds the chunks, and retrieves relevant chunks as context. Mixed documents require additional handling. Joshi names [LlamaParse](https://developers.llamaindex.ai/llamaparse/parse/) and Unstructured as tools for extracting text, images, and tables, then describes two ways to make the extracted elements searchable.

| Pipeline | Text handling | Image and table handling |
| --- | --- | --- |
| Convert to text | Chunk and embed text | Summarize, then embed summaries |
| Embed multiple modalities | Chunk and embed text | Embed visual elements directly |

The first path brings everything into the text domain, using a text embedding model for both prose and visual summaries. The second uses a multimodal embedding model for the extracted elements. Both still depend on separating the document into pieces.

That separation creates two costs. **Context can disappear at boundaries**: a caption, chart, and explanatory paragraph may no longer travel together. Parent-document retrieval and metadata pre-filtering can help reintroduce relevant context during retrieval or generation. **Preprocessing gains more stages**: element detection and extraction come before chunking and embedding, and the summary-based path may add another LLM call. Each stage becomes another part of the pipeline to maintain.

[19:39](https://www.youtube.com/watch?v=640KMYtxCeI&t=1179s) [19:54](https://www.youtube.com/watch?v=640KMYtxCeI&t=1194s)

08 [21:57 ↗](https://www.youtube.com/watch?v=640KMYtxCeI&t=1317s)

### Embed the page with its layout intact

There is also a representation problem. **CLIP** uses separate networks to encode text and images. Joshi describes a **modality gap** in which unrelated items of the same modality can be closer in vector space than related items across modalities. An irrelevant text item may therefore be closer to a text query than a relevant image is.

The alternative is to embed a screenshot containing the text and visual elements together. Joshi motivates this with VLM-based embeddings and a more unified representation. The chosen model, [**Voyage Multimodal 3**](https://blog.voyageai.com/2024/11/12/voyage-multimodal-3/), uses shared-transformer vectorization. That model-specific architecture should not be read as a guarantee that every VLM eliminates modality separation. The practical benefit here is concrete: the embedding input retains the page’s text, figures, tables, and their visible arrangement. Joshi argues that this simplifies preprocessing and improves retrieval, but supplies no workshop-specific retrieval measurement.

The ingestion pipeline becomes:

1. Render each document page as a separate screenshot.
2. Save the screenshot locally for the lab; use blob storage such as S3 or Google Cloud Storage for a production deployment.
3. Generate a multimodal embedding of the screenshot.
4. Store that embedding and the image’s path or reference in MongoDB.

**The vector database stores the embedding and the reference, not the raw screenshot.** Rendering a PDF page means capturing the complete page, rather than extracting only the figures embedded within it. The file remains in local or blob storage, ready to be fetched after retrieval.

[21:57](https://www.youtube.com/watch?v=640KMYtxCeI&t=1317s) [22:12](https://www.youtube.com/watch?v=640KMYtxCeI&t=1332s)

09 [26:01 ↗](https://www.youtube.com/watch?v=640KMYtxCeI&t=1561s)

### A page preserves local context, not the whole document

Why take a screenshot of every page? The purpose is to preserve continuity between prose and visual elements so they can be retrieved together, rather than to save storage space. An audience question exposes the remaining boundary: a page is still only part of a document. Joshi favors a complete page over a small paragraph chunk, while recommending metadata pre-filtering and other familiar retrieval techniques when more context is needed. The lab uses distinct pages; overlapping captures are a possible extension.

Why not pass the entire PDF to the model? Joshi invokes the [lost-in-the-middle problem](https://arxiv.org/abs/2307.03172): a large context window does not ensure that the model will find and use relevant information buried inside it. That motivates selective retrieval without establishing that page screenshots always outperform whole-document input. To preserve continuity across retrieved pages, store page numbers and document metadata, then expand a match to nearby pages—for example, the previous two and next two pages.

The choice of Voyage Multimodal 3 is not essential to the agent loop. Asked why that model was selected, Joshi points to the VLM-based embedding approach and avoiding the CLIP-style modality gap she described. Another suitable model could fill the retrieval role. Audio and video require their own representations and processing; screenshots fit this workshop because text and figures naturally coexist on document pages.

A second question asks whether VLM embeddings must be less accurate than embeddings from **Ada 002** because of presumed model-size differences. No such comparison is established. Joshi notes that VLMs can also be large and offers to point participants toward benchmarks, without giving a measured result. Running a model locally has the same practical constraint as running an LLM locally: select one that fits the machine’s hardware.

Finally, an audience member asks about combining text, images, and a time series that is weakly aligned with the other modalities. A shared vector space may not make those records meaningfully close. Joshi suggests treating the time series as features and using a different retrieval strategy. This is a design direction for disparate data, not an implemented time-series solution or a claim that time series cannot be embedded.

[26:01](https://www.youtube.com/watch?v=640KMYtxCeI&t=1561s) [26:08](https://www.youtube.com/watch?v=640KMYtxCeI&t=1568s)

10 [31:38 ↗](https://www.youtube.com/watch?v=640KMYtxCeI&t=1898s)

### Search for references, then fetch the images

At runtime, the agent sends the query to a multimodal LLM. The embedding model finds relevant pages; this second model interprets their text and images. Joshi tentatively names [**Gemini 2.0 Flash Experimental**](https://ai.google.dev/gemini-api/docs/models/gemini-2.0-flash) for this role. The historical experimental endpoint is now shut down, so reproducing the architecture requires an available model with image input and tool-calling support.

The assistant exposes one tool: vector search. Its retrieval branch follows a specific sequence:

1. The LLM requests vector search and supplies arguments.
2. Application code executes the search.
3. The search returns references to matching screenshots.
4. Application code loads those screenshots from local or blob storage.
5. The next model call includes the images, original query, and conversation history.
6. The model produces an answer or continues the tool loop.

The extra image-loading step is essential. Returning a file reference does not give the model the image’s contents. Images already available to the conversation accompany subsequent calls, whether the model is choosing another tool or generating its answer.

Retrieval is optional. If the user supplies an image and asks for a summary, the model may already have everything needed to respond. It can answer directly without calling vector search. The same assistant therefore supports both corpus questions that require retrieval and image questions that do not.

[31:38](https://www.youtube.com/watch?v=640KMYtxCeI&t=1898s) [31:51](https://www.youtube.com/watch?v=640KMYtxCeI&t=1911s)

11 [34:02 ↗](https://www.youtube.com/watch?v=640KMYtxCeI&t=2042s)

### Persist the conversation around the tool loop

Short-term memory makes the assistant coherent across turns. Each query carries a **session ID** that identifies its conversation. Before asking the model what to do, the application retrieves previous turns for that session and includes them alongside the current query and any retrieved context. History can change the tool decision itself: the answer may already be available from an earlier exchange.

After generating an answer, the application appends the current user query and response to the same session. The essential database operations can be expressed with a MongoDB collection passed into two Python functions:

python

```python
def load_history(collection, session_id: str) -> list[dict]:
    session = collection.find_one({"_id": session_id})
    return session["turns"] if session else []

def save_turn(
    collection,
    session_id: str,
    query: str,
    response: str,
) -> None:
    collection.update_one(
        {"_id": session_id},
        {
            "$push": {
                "turns": {
                    "$each": [
                        {"role": "user", "content": query},
                        {"role": "assistant", "content": response},
                    ]
                }
            }
        },
        upsert=True,
    )
```

Call `load_history` before the model loop and `save_turn` after an answer has been generated. User queries and model responses are the minimum persisted history. Tool calls and their outcomes can also be retained; Joshi additionally mentions recording reasoning traces where available.

[34:02](https://www.youtube.com/watch?v=640KMYtxCeI&t=2042s) [34:14](https://www.youtube.com/watch?v=640KMYtxCeI&t=2054s)

12 [35:23 ↗](https://www.youtube.com/watch?v=640KMYtxCeI&t=2123s)

### Build the loop in the notebook

The hands-on portion begins with the lab’s GitHub README: open the lab on a laptop and follow its setup instructions. Then choose how to work through the implementation:

- **`lab.ipynb`:** fill in the code exercises, using the inline reference documentation marked with a books emoji.
- **`solutions.ipynb`:** work through the prefilled code and explanatory comments.

The solutions are also available to consult while completing the exercises. The final slide shows the lab entry point and code-placeholder guidance.

![Slide showing mdb.link/multimodal-lab above a QR code, plus notes for reference documentation, CODE_BLOCK_N placeholders, and solutions.ipynb.](https://ai.engineer/api/talk-essay-media/e5673a1d7678f18b1ff002183adb413c8ec129c7d625fb9845949982866b9b72)

Hands-on lab link and guidance for reference documentation, code placeholders, and the solutions notebook.

Joshi closes by encouraging participants to ask the instructor team for help and use the solutions when stuck. The next step is to connect the pieces in Python: page ingestion, tool dispatch, image loading, and session persistence. The recording hands that implementation work to the reader at the notebooks.

[35:23](https://www.youtube.com/watch?v=640KMYtxCeI&t=2123s) [35:37](https://www.youtube.com/watch?v=640KMYtxCeI&t=2137s)

### Resources

#### From the talk

- [Voyage Multimodal 3 architecture and evaluation](https://blog.voyageai.com/2024/11/12/voyage-multimodal-3/) Article [28:02](https://www.youtube.com/watch?v=640KMYtxCeI&t=1682s) 2024-11-12
	The model’s original announcement explains interleaved text-image embeddings, document screenshots, and retrieval evaluations.
- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) Paper [10:40](https://www.youtube.com/watch?v=640KMYtxCeI&t=640s) 2022-10-06
	The original reasoning-and-acting pattern combines action selection, external observations, and updated plans.
- [LlamaParse documentation](https://developers.llamaindex.ai/llamaparse/parse/) Documentation [19:54](https://www.youtube.com/watch?v=640KMYtxCeI&t=1194s)
	Documentation for extracting structured content from PDFs, scans, tables, and charts.

#### Further reading

- [MongoDB multimodal agents lab](https://github.com/mongodb-developer/multimodal-agents-lab) Repository
	Python workshop materials with exercise and solution notebooks, screenshot assets, and a Codespaces setup guide.
- [Mind the Gap](https://arxiv.org/abs/2203.02053) Paper 2022-03-03
	Research on why image and text representations can occupy separated regions within a shared embedding space.
- [Lost in the Middle](https://arxiv.org/abs/2307.03172) Paper 2023-07-06
	Experiments showing how relevant information’s position affects question answering and retrieval from long contexts.

#### Updates since the talk

- [Gemini 2.0 Flash lifecycle and capabilities](https://ai.google.dev/gemini-api/docs/models/gemini-2.0-flash) Documentation
	Official model documentation records the shutdown of the Gemini 2.0 Flash variants.

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=640KMYtxCeI&t=0s) [upbeat music] Hi, everyone.

[0:16](https://www.youtube.com/watch?v=640KMYtxCeI&t=16s) Um, thanks for taking the time to be here today. Um, welcome to this workshop where you will learn about agents, multimodality, and hopefully get to build... Not hopefully, you will build, uh, a multimodal agent of your own from scratch.

[0:32](https://www.youtube.com/watch?v=640KMYtxCeI&t=32s) Uh, whose first workshop of the day? How many? Show of hands. Okay, first workshop. How many people already been in a workshop? Oh, wow. Like really proactive, overachieving crowd.

[0:44](https://www.youtube.com/watch?v=640KMYtxCeI&t=44s) Great to see that. All right. Um, with that, here's a little bit about me. I'm Apoorva. Uh, I'll be your lead instructor for today. I'm also joined by, um, my awesome team here.

[0:57](https://www.youtube.com/watch?v=640KMYtxCeI&t=57s) We have Richmond. He's waving at you. There's Rafa back there. He's waving at you as well. There's Thibaut, and we have Mikiko. Um, but yeah, g- here's a bit about me.

[1:09](https://www.youtube.com/watch?v=640KMYtxCeI&t=69s) Uh, I'm Apoorva. I'm currently an AI-focused developer advocate at MongoDB, which means I spend a lot of my time building, uh, workshops like this one for AI developers like you, uh, to help them build AI applications of their own.

[1:24](https://www.youtube.com/watch?v=640KMYtxCeI&t=84s) Uh, prior to this role, I spent about six years working as, uh, a data scientist in the cybersecurity space. And outside of work, I like to read a lot.

[1:33](https://www.youtube.com/watch?v=640KMYtxCeI&t=93s) I try to yoga pretty regularly, or used to try to till I, uh, [laughs] busted my knee a while ago. Uh, and I'm always on a mission to, um, visit as many local coffee shops as I can in whichever city I'm in.

[1:46](https://www.youtube.com/watch?v=640KMYtxCeI&t=106s) So this is what the next hour and twenty minutes is going to look like. Uh, we'll be going over key concepts of AI agents, discuss what multimodality is, and finally, we are gonna put the two together and build a multimodal AI agent from scratch using good old Python.

[2:04](https://www.youtube.com/watch?v=640KMYtxCeI&t=124s) And since this is a relatively short workshop session, um, this is what you can expect. Uh, we are going to focus on getting concepts down, um, and we'll see what we have time for.

[2:15](https://www.youtube.com/watch?v=640KMYtxCeI&t=135s) Based on my practice sessions, uh, I believe you get about fifty-five minutes to an hour to actually take your time to write code or just, like,

[2:26](https://www.youtube.com/watch?v=640KMYtxCeI&t=146s) get a really good understanding of how, uh, multimodal agents work in code. So just wanted to, uh, set that expectation there.

[2:35](https://www.youtube.com/watch?v=640KMYtxCeI&t=155s) And with that, let's get started. So let's first answer two questions. What are AI agents, and why do we need them? But even before I get into that, uh, how many of you already have some experience with AI agents?

[2:50](https://www.youtube.com/watch?v=640KMYtxCeI&t=170s) Okay, there's some of you. Hopefully, there'll be something new for you, uh, at this workshop. And for those of you who are new to the concept, there's a lot of stuff coming your way.

[2:59](https://www.youtube.com/watch?v=640KMYtxCeI&t=179s) So, uh, apologies for that, or not. Okay, so here's my definition of an AI agent. Um, I like to define an AI agent as a system that uses a large language model, I'll be referring to this as an LLM, uh, to reason through a problem, create a plan to solve, uh, the problem, and execute and iterate on

[3:21](https://www.youtube.com/watch?v=640KMYtxCeI&t=201s) the plan with the help of a set of tools.

[3:25](https://www.youtube.com/watch?v=640KMYtxCeI&t=205s) So in the past two years or so, uh, we have seen three main paradigms for interacting with LLMs. There's simple prompting, RAG, and agents. So let's briefly, uh, talk about each of these because this will help us build an intuition for, uh, when you want to use an AI agent versus something else.

[3:44](https://www.youtube.com/watch?v=640KMYtxCeI&t=224s) So with simple prompting, you're simply asking, uh, the LLM questions and expecting the LLM to rely on its pre-trained, or as we call it, parametric knowledge, uh, to answer these questions.

[3:55](https://www.youtube.com/watch?v=640KMYtxCeI&t=235s) So this means the LLM cannot answer questions, um, if the information required to answer them is not present in its pre-trained knowledge. It cannot really handle complex queries, and it cannot provide personalized responses or even refine its responses.

[4:12](https://www.youtube.com/watch?v=640KMYtxCeI&t=252s) With RAG, uh, how many of you have built a RAG application? Okay, some of you. So, you know, with RAG, you take this up a notch. You augment the LLM's knowledge with information from external data sources.

[4:25](https://www.youtube.com/watch?v=640KMYtxCeI&t=265s) And as you can imagine, this solves some problems where you can now be, uh, reasonably certain that the LLM has, uh, the information required to, uh, answer user questions and also incorporate some basic light personalization if it's given access to the right sources of information.

[4:43](https://www.youtube.com/watch?v=640KMYtxCeI&t=283s) But this still doesn't equip the LLM with the ability to handle, uh, complex, uh, multi-step tasks or to self-refine its responses, but that's okay because not all tasks might require this capability.

[4:58](https://www.youtube.com/watch?v=640KMYtxCeI&t=298s) And finally, uh, 2025 is the year of agents. So if you need-- uh, if you have complex multi-step tasks or need, uh, deep personalization, any sort of adaptive learning in your applications, then you'd want to use AI agents.

[5:13](https://www.youtube.com/watch?v=640KMYtxCeI&t=313s) So with AI agents, what we've done is given LLM the agency to determine the sequence of steps required to, uh, complete a particular task. And they do this by taking actions with the help of tools that you provide them and reasoning through the result-results of these tool executions and also its past interactions, um, to inform what to

[5:36](https://www.youtube.com/watch?v=640KMYtxCeI&t=336s) do next. And this is what makes agents extremely flexible and capable of handling a wide variety of complex tasks. But the... Yeah. Sorry, will you share these, uh, the presentation?

[5:47](https://www.youtube.com/watch?v=640KMYtxCeI&t=347s) Yes, it will be shared. The you- uh, recordings will be up on YouTube as well. So yeah. Uh, the one thing to note here, though, is that agents come with, uh, higher cost and latency.

[5:58](https://www.youtube.com/watch?v=640KMYtxCeI&t=358s) After all, you're expecting LLMs to do all the heavy lifting of, uh, thinking through the problem, coming up with a plan of action, uh, executing, um, the actions, rectifying its responses.

[6:09](https://www.youtube.com/watch?v=640KMYtxCeI&t=369s) So my word of caution here is only use agents if you need to. Don't complicate whatever it is you're trying to build. But we are building an AI agent today, so for today, let's just throw an agent at the problem, a simple problem.

[6:24](https://www.youtube.com/watch?v=640KMYtxCeI&t=384s) Okay. So to summarize, use agents for complex tasks that don't have a structured workflow, or where the series of steps required to solve the problem is hard to predict, or tasks that have a high latency tolerance, as I was just mentioning, or for tasks where it's acceptable for, uh, your application or system to return non-deterministic outputs, which

[6:47](https://www.youtube.com/watch?v=640KMYtxCeI&t=407s) means, um, the same, uh, result is not guaranteed for the same out- inputs. And this is true for any application that uses LLMs, but this effect is especially amplified, uh, in agentic workflows.

[7:00](https://www.youtube.com/watch?v=640KMYtxCeI&t=420s) And finally, tasks that might benefit from any sort of personalization or adaptive behavior over a long period of time, all of these are fair game for AI agents.

[7:12](https://www.youtube.com/watch?v=640KMYtxCeI&t=432s) Now let's talk about the different components of AI agents, just to get a better understanding of, uh, how these systems work.

[7:22](https://www.youtube.com/watch?v=640KMYtxCeI&t=442s) So an agent typically has four main components. There's perception, which is how, uh, agents gather information about their environment. Planning and reasoning, which helps, um, the agent reason through a problem and come up with a plan to solve it.

[7:38](https://www.youtube.com/watch?v=640KMYtxCeI&t=458s) Then there's tools, which are external interfaces that help the agent act upon and solve a problem.

[7:45](https://www.youtube.com/watch?v=640KMYtxCeI&t=465s) And memory, which helps agents learn from past interactions. And if you are passionate about memory, we have Richmond, who knows a lot about this topic, so definitely, uh, catch him, um, after or during the presentation.

[8:00](https://www.youtube.com/watch?v=640KMYtxCeI&t=480s) So all of this sounds a bit like a human, doesn't it? But that's the whole goal of agents. The goal with, uh, LLM-based agents is to give, uh, these systems the autonomy to carry out complex tasks, much like we humans do.

[8:12](https://www.youtube.com/watch?v=640KMYtxCeI&t=492s) So it's not a surprise that the components kind of resemble how we, um, think through problems and go about the world.

[8:21](https://www.youtube.com/watch?v=640KMYtxCeI&t=501s) So let's dive a bit deeper into each of these components.

[8:25](https://www.youtube.com/watch?v=640KMYtxCeI&t=505s) Let's talk about perception first. So perception, as I said, is the mechanism by which agents gather information about their environment. And this happens via some form of inputs, whether it's, uh, a user like you interacting with the agent or triggered by something else, like an email or a, a Slack message.

[8:43](https://www.youtube.com/watch?v=640KMYtxCeI&t=523s) And text inputs have been the most common form of, uh, interacting with LLMs and agents so far. But over the past few months, we've seen, um, images, voice, video also being part of this, uh, perception mechanism for agents.

[8:57](https://www.youtube.com/watch?v=640KMYtxCeI&t=537s) And in today's workshop, we'll be working with two of these, which is text and images.

[9:03](https://www.youtube.com/watch?v=640KMYtxCeI&t=543s) The next component we have is planning and reasoning.

[9:07](https://www.youtube.com/watch?v=640KMYtxCeI&t=547s) And shocker, [chuckles] the component that helps, uh, agents plan and reason is LLMs. So given a user query, it's the LLM's job to determine how to go about, uh, solving the problem.

[9:19](https://www.youtube.com/watch?v=640KMYtxCeI&t=559s) But they can't do all of this on their own. They need some guidance, and the way to provide guidance, uh, at this point is to, um, prompt the LLM.

[9:29](https://www.youtube.com/watch?v=640KMYtxCeI&t=569s) And you can start simple by prompting the LLM to create a plan of action based on its initial understanding of the problem, and this is what we call planning without feedback, since the LLM doesn't really modify, uh, its initial plan of action based on information gathered from tool outcomes or its own reasoning traces.

[9:48](https://www.youtube.com/watch?v=640KMYtxCeI&t=588s) And a common design pattern for this kind of planning is chain of thought.

[9:54](https://www.youtube.com/watch?v=640KMYtxCeI&t=594s) And chain of thought is as simple as prompting the LLM to think through a problem step by step without, um, directly jumping to, uh, giving the user an answer.

[10:04](https://www.youtube.com/watch?v=640KMYtxCeI&t=604s) And you can do this in two ways, uh, in a zero-shot manner, where you literally prompt the LLM, like, tell it, like, "Let's think step by step," or you can do this in a few shot manner, where you're providing examples of how the LLM should go about thinking through a problem, so that the next time you give

[10:19](https://www.youtube.com/watch?v=640KMYtxCeI&t=619s) it another problem, it'll, uh, use your examples to guide its reasoning process.

[10:26](https://www.youtube.com/watch?v=640KMYtxCeI&t=626s) Then there's planning with feedback, where you can prompt the LLM to, uh, adjust and refine its, uh, initial plan based on new information, again, obtained from, uh, tool outcomes or based on its own, uh, previous reasoning.

[10:40](https://www.youtube.com/watch?v=640KMYtxCeI&t=640s) And a common design pattern that you will implement today is, uh, ReAct, which is short for reasoning and act. And what we do in this pattern is you prompt the LLM to generate

[10:53](https://www.youtube.com/watch?v=640KMYtxCeI&t=653s) verbal reasoning, uh, traces and also, uh, tell you the actions that it'll take to solve the task. And then after each action, we ask the LLM to make an observation based on, uh, the information that it gathered from that tool execution and think through that and plan what to do next.

[11:10](https://www.youtube.com/watch?v=640KMYtxCeI&t=670s) And this continues until the LLM determines that, "I have the final answer," and that's when it'll exit that execution loop and provide the answer to the user.

[11:21](https://www.youtube.com/watch?v=640KMYtxCeI&t=681s) Then the next thing we have is tools. And tools are essentially interfaces for, uh, agents to interact with their external world in order to, uh, achieve their objectives. And these tools can range from simple APIs such as, I'm sure you've seen, uh, examples of weather and search APIs, to, uh, vector stores, to even specialized machine learning models.

[11:46](https://www.youtube.com/watch?v=640KMYtxCeI&t=706s) And tools for LLMs are typically defined as functions. And most recent LLMs have been trained to identify... Uh, when a function should be called, and also the arguments for a function call.

[11:57](https://www.youtube.com/watch?v=640KMYtxCeI&t=717s) But the one thing to note is, um, the LLM doesn't actually execute the function. This is something, uh, we will have to implement in our code.

[12:07](https://www.youtube.com/watch?v=640KMYtxCeI&t=727s) And in addition to actually defining the function, uh, you typically also need to provide, uh, the LLM a function or tool schema. And this basically is just a JSON file, or with, um, MCP servers, you might have seen a different way of, uh, defining, uh, tools.

[12:24](https://www.youtube.com/watch?v=640KMYtxCeI&t=744s) But essentially, you're providing, um, the name of the tool to call, a description of what the tool does, and the pa-parameters that the tool takes, and also their types and descriptions.

[12:35](https://www.youtube.com/watch?v=640KMYtxCeI&t=755s) So, for example, I have a weather tool here, and in my tool schema, I'm saying, uh, the name of the tool, the description, I'm saying, uh, the input that it takes as a city, the type is string, and, uh, the description of that parameter.

[12:50](https://www.youtube.com/watch?v=640KMYtxCeI&t=770s) And finally, uh, the last component is memory.

[12:55](https://www.youtube.com/watch?v=640KMYtxCeI&t=775s) This component is what allows AI agents to store and recall past conversations, uh, and enables them to learn from these interactions. And memory, if you think of human memory, it's a pretty nebulous concept.

[13:06](https://www.youtube.com/watch?v=640KMYtxCeI&t=786s) There's so many different types of memory. If you ask a psychologist, they'll tell you, uh, all about that. But, uh, I'm not a psychologist, so [chuckles] uh, I think of it in pretty primitive terms.

[13:16](https://www.youtube.com/watch?v=640KMYtxCeI&t=796s) Uh, I think of it in as two broad categories. Uh, one is short-term, which deals with storing and retrieving information from a single conversation, and then there's long-term, which deals with storing, updating, and retrieving information, um, ha- obtained over multiple conversations had with the agent over a longer period of time.

[13:38](https://www.youtube.com/watch?v=640KMYtxCeI&t=818s) And this is really what, um, enables agents to personalize their responses over a long period of time. But in today's lab, we'll implement short-term memory for our multimodal agent.

[13:50](https://www.youtube.com/watch?v=640KMYtxCeI&t=830s) And again, if you wanna learn more about this, uh, nebulous and extensive topic, then here's a talk that I gave a few months ago. Uh, so I'll leave this here for a few seconds, but if you wanna talk to someone live, then talk to me, Richmond, Mikiko, uh, anyone from our team.

[14:11](https://www.youtube.com/watch?v=640KMYtxCeI&t=851s) Moving on. Okay. So let's take an example and understand how, how all of these components work together, right? So the first thing that happens is a query comes into the agent here.

[14:23](https://www.youtube.com/watch?v=640KMYtxCeI&t=863s) Uh, I'm asking this agent what's the weather in San Francisco today?

[14:28](https://www.youtube.com/watch?v=640KMYtxCeI&t=868s) The agent forwards the query to an LLM. So think of agent, uh, agents as a software application or system with different components, one of them being, uh, one or more LLMs.

[14:41](https://www.youtube.com/watch?v=640KMYtxCeI&t=881s) And the LLM, in this case, has access to a set of tools. In this case, it has access to a weather and search API and also its past interactions or memories.

[14:50](https://www.youtube.com/watch?v=640KMYtxCeI&t=890s) So based on the tools it has access to, in this case, for this query, the LLM might, uh, decide that the weather API would be the most suitable to get information about this query, and it'll also parse out the arguments for this tool from the user query.

[15:07](https://www.youtube.com/watch?v=640KMYtxCeI&t=907s) And like I mentioned, the-- your agent also needs to have code to actually execute the tools, so we have that in our agent. It's going to make a call to the weather API, uh, with the arguments extracted by the LLM, get a response back from the API, forward that to the LLM.

[15:25](https://www.youtube.com/watch?v=640KMYtxCeI&t=925s) And at this point, the LLM has two options. It can either decide that it needs to-- needs more information and decide to call more tools, or it can be like, "I have the final answer.

[15:35](https://www.youtube.com/watch?v=640KMYtxCeI&t=935s) Uh, I'm gonna generate that now." So in this case, it has the temperature in San Francisco, so it might be like, "I know the answer." It generates a natural language response, and that gets forwarded to, uh, the user.

[15:47](https://www.youtube.com/watch?v=640KMYtxCeI&t=947s) So that's kind of the full flow of how, uh, a tool calling, simple tool calling agent works.

[15:57](https://www.youtube.com/watch?v=640KMYtxCeI&t=957s) The other thing we need to talk about today, which is the more interesting part, uh, I believe, is multimodality b-because we are, after all, building a multimodal agent.

[16:08](https://www.youtube.com/watch?v=640KMYtxCeI&t=968s) So what is multimodality? Multimodality in the context of machine learning or AI is the ability of machine learning models to process, understand, and at this point, uh, even generate different types of, uh, data, such as text, images, audio, video, et cetera.

[16:26](https://www.youtube.com/watch?v=640KMYtxCeI&t=986s) And like I mentioned, in today's lab, we'll be working with two of these modalities, which is text and images.

[16:33](https://www.youtube.com/watch?v=640KMYtxCeI&t=993s) So here are some real-world examples of data that contains a combination of, uh, images and text, just to give you some inspiration for, uh, the kind of problems and domains you can apply your learnings from today too.

[16:45](https://www.youtube.com/watch?v=640KMYtxCeI&t=1005s) So there's graphs, tables, and then there's these types of data interweaved with text. So think of research papers, financial reports, any sort of organizational reporting, uh, which typically has, like, some graphs, analysis, and text, um, all combined together or healthcare documents.

[17:05](https://www.youtube.com/watch?v=640KMYtxCeI&t=1025s) The list is virtually endless. There's a lot of, uh, a lot of real-world, um, data looks something like this.

[17:13](https://www.youtube.com/watch?v=640KMYtxCeI&t=1033s) So to make sense of this type of data, we currently have two classes of multimodal machine learning models. And the first type of models we see are multimodal embedding models.

[17:23](https://www.youtube.com/watch?v=640KMYtxCeI&t=1043s) And the job of these models is essentially to take, uh, multiple types of data as input and generate embeddings for them so that all of these diverse data types can be searched and retrieved together using techniques like vector search, hybrid search, graph-based retrieval, whatever retrieval mechanism you want.

[17:43](https://www.youtube.com/watch?v=640KMYtxCeI&t=1063s) And the other class of models is multimodal LLMs, which can, um, be... DeepSeek does that at this point, Claude, uh, OpenAI, um, like ChatGPT has a voice mode. So- The job of these LLMs is to take all of these different data types as input and also generate, uh, outputs in these different data formats.

[18:04](https://www.youtube.com/watch?v=640KMYtxCeI&t=1084s) Now, if you give a multimodal LLM tools to search through multimodal data and use its reasoning capabilities to make sense of this information and to solve, uh, complex problems, what you have at your hands is a multimodal agent.

[18:20](https://www.youtube.com/watch?v=640KMYtxCeI&t=1100s) So let's build that. Enough talk. Let's actually talk about the agent that we are going to build today.

[18:27](https://www.youtube.com/watch?v=640KMYtxCeI&t=1107s) So we are gonna start with something simple. Uh, we are gonna,

[18:31](https://www.youtube.com/watch?v=640KMYtxCeI&t=1111s) um, remove as many abstractions as possible, uh, start with very simple objectives, uh, and build an agent from scratch. You get a really good understanding of what it really takes to, uh, build a multimodal agent in practice.

[18:46](https://www.youtube.com/watch?v=640KMYtxCeI&t=1126s) So our agent has two simple objectives, the first one being answer questions about a large corpus of documents, and then also given a chart or diagram, help the user, uh, make sense of it by explaining and analyzing that, uh, figure.

[19:00](https://www.youtube.com/watch?v=640KMYtxCeI&t=1140s) I do this all the time when I'm reading research papers. I'll just take a screenshot, pass it to Claude, and be like, "Explain that equation," especially with all those, like, mathematical symbols and whatnot.

[19:10](https://www.youtube.com/watch?v=640KMYtxCeI&t=1150s) Sounds pretty reasonable, easy. Not quite. There's a small catch, and the catch is we want to search our documents with mixed modalities. So in our case, our corpus is going to be, uh, documents that have text interleaved with things like images and tables.

[19:30](https://www.youtube.com/watch?v=640KMYtxCeI&t=1170s) And that complicates things because, uh, retrieving the right information from mixed modality documents is not a trivial problem.

[19:39](https://www.youtube.com/watch?v=640KMYtxCeI&t=1179s) The challenge lies in actually preparing the corpus of documents for search and retrieval. So typically, for text-based documents, if you've built a RAG application, you chunk up those documents, embed those chunks, and then, uh, retrieve relevant chunks to pass as context to an LLM.

[19:54](https://www.youtube.com/watch?v=640KMYtxCeI&t=1194s) But you can't really do this when you have images and tables in your documents. And one way to do this, there's so many tools out in the market. There's like LlamaParse, Unstructured, that use, uh, vision transformers or object recognition models to first identify and extract the different elements.

[20:11](https://www.youtube.com/watch?v=640KMYtxCeI&t=1211s) Like they'll extract text, images, tables separately. Then you chunk the text as usual, but you summarize the images and tables instead, and then basically convert everything to the text domain by, uh, creating embeddings of the text chunks and summaries using a text embedding model.

[20:28](https://www.youtube.com/watch?v=640KMYtxCeI&t=1228s) I know that's already a mouthful, but you'll see how to simplify this process using a new type of models. I'll just get to that in just a little bit.

[20:38](https://www.youtube.com/watch?v=640KMYtxCeI&t=1238s) Another technique similar to the previous one is that you still extract the text and non-text elements, you chunk the text, but instead of summarizing the images and tables, you would embed all of these, like the text chunks, images, and tables using a multimodal embedding model because, uh, it has the capacity to, um, understand and embed all of

[20:59](https://www.youtube.com/watch?v=640KMYtxCeI&t=1259s) these different data types. I already see some, some of you losing me because these, uh, pro-data processing pipelines are pretty complex, and they ha- they come with their own limitations, right?

[21:12](https://www.youtube.com/watch?v=640KMYtxCeI&t=1272s) They sound promising, but they have, um, mainly these two limitations. So the first one is that they face the same drawbacks, uh, that you see with chunking. So to me, the biggest problem with chunking is, uh, the loss of context at the chunk boundaries, which is why techniques like parent document retrieval, metadata pre-filtering are becoming popular, where

[21:31](https://www.youtube.com/watch?v=640KMYtxCeI&t=1291s) you add back context that was lost during chunking at either retrieval or generation time. Also notice how complex these, uh, processing pipelines were, right? You need an object recognition model, uh, to extract the elements.

[21:46](https://www.youtube.com/watch?v=640KMYtxCeI&t=1306s) Another, potentially another LLM call to, um, actually summarize these elements in addition to chunking and embedding, which is already one too many steps.

[21:57](https://www.youtube.com/watch?v=640KMYtxCeI&t=1317s) Another limitation with a lot of, uh, multimodal embedding models lies in the architecture of, uh, the models themselves. So until recently, the architecture of most multimodal embedding models, at least for text and images, was based on OpenAI's CLIP model.

[22:12](https://www.youtube.com/watch?v=640KMYtxCeI&t=1332s) Um, and what happens in this architecture is text and images are, um, passed through separate networks for generating the embeddings of these data types.

[22:24](https://www.youtube.com/watch?v=640KMYtxCeI&t=1344s) And this results in something, uh, we call a modality gap, where irrelevant items of the same modality end up, uh, close to each other rather than, uh, relevant items of different modalities.

[22:36](https://www.youtube.com/watch?v=640KMYtxCeI&t=1356s) So in a CLIP model, for example, text vectors of irrelevant text might appear close together in vector space rather than, uh, text and images corresponding to related subjects, and that's a problem.

[22:50](https://www.youtube.com/watch?v=640KMYtxCeI&t=1370s) But this has changed with the advent of, uh, vision language model or VLM-based, uh, architectures. So in this architecture, both moda-modalities are vectorized using the same encoder, and this ensures that both text and visual features are treated as part of a more unified representation than as distinct components.

[23:13](https://www.youtube.com/watch?v=640KMYtxCeI&t=1393s) So with these models, all you really need is a screenshot of documents containing whether it's purely images, purely text, or an, a combination of text, images, tables, et cetera.

[23:25](https://www.youtube.com/watch?v=640KMYtxCeI&t=1405s) And this is what, uh, because of that unified architecture, it ensures that the contextual relationships between, uh, text and visual data is preserved. So as you can imagine, this greatly simplifies the data processing pipeline for multimodal data and also ensures that you get, uh, better retrieval quality, uh, because you're no longer separating these texts and images.

[23:47](https://www.youtube.com/watch?v=640KMYtxCeI&t=1427s) So basically, given a document containing a combination of text and images, you simply take a screenshot of it, pass it through a multimodal embedding model, and the embedding that you get from that makes this data ready for retrieval.

[24:01](https://www.youtube.com/watch?v=640KMYtxCeI&t=1441s) Pretty straightforward process there. So let's quickly look at some of the... how some of the key features of the agent that we are going to build is work, and then we can go implement these in code.

[24:14](https://www.youtube.com/watch?v=640KMYtxCeI&t=1454s) So let's talk about the dep- data preparation pipeline for, uh, the corpus of documents that our agent is going to use to answer questions. So, like I mentioned, the first thing we are going to do is, um, for each document in our corpus, we are gonna convert that into a set of screenshots, and in our case, each,

[24:33](https://www.youtube.com/watch?v=640KMYtxCeI&t=1473s) uh, screenshot is going to represent a page in the document.

[24:38](https://www.youtube.com/watch?v=640KMYtxCeI&t=1478s) We'll then store the screenshots locally, but if you were to do this in production, then you might want to store them to some form of blob storage, like S3, uh, Google Cloud Storage, whatever, uh, your preferred cloud provider is.

[24:51](https://www.youtube.com/watch?v=640KMYtxCeI&t=1491s) And we'll also note the path to where the image is stored,

[24:56](https://www.youtube.com/watch?v=640KMYtxCeI&t=1496s) and then store this as metadata along with the embeddings of the screenshots generated using a multimodal embedding model, and store these into a vector database.

[25:08](https://www.youtube.com/watch?v=640KMYtxCeI&t=1508s) So in our lab, we'll use the latest multimodal, uh, embedding model from Voyage AI, and we'll use MongoDB as a vector database, because I work at MongoDB. [laughs] Uh, not that... [laughs]

[25:20](https://www.youtube.com/watch?v=640KMYtxCeI&t=1520s) So one thing to... important thing to note here that we are not storing the raw screenshots. Yes.

[25:26](https://www.youtube.com/watch?v=640KMYtxCeI&t=1526s) Yeah, one quick question.

[25:27](https://www.youtube.com/watch?v=640KMYtxCeI&t=1527s) Yeah.

[25:27](https://www.youtube.com/watch?v=640KMYtxCeI&t=1527s) Um, so you are retrieving the documents into screenshots. There are screenshots or you're picking up the screenshots from your document and sending into the...

[25:45](https://www.youtube.com/watch?v=640KMYtxCeI&t=1545s) So, okay, so say I have a PDF containing multiple pages. Each page in the PDF, I'm going to take a screenshot of it, and each screenshot is going to be saved separately in blob storage, and references will be stored as metadata along with embeddings in the vector database.

[26:01](https://www.youtube.com/watch?v=640KMYtxCeI&t=1561s) Okay. And why do you have to take the screenshot of each page? Is it to save the space or?

[26:08](https://www.youtube.com/watch?v=640KMYtxCeI&t=1568s) Uh, so like I showed you two methods before, right? Like, to be able to use the image and table data, uh, for reasoning, you need to, uh, be able to retrieve that document that contains all of that together.

[26:21](https://www.youtube.com/watch?v=640KMYtxCeI&t=1581s) And the reason I'm taking a screenshot is to preserve, like the continuity between the text elements and the image elements, so all of them can be retrieved together as context.

[26:30](https://www.youtube.com/watch?v=640KMYtxCeI&t=1590s) So this is, is worse than chunk- chunks, uh-

[26:32](https://www.youtube.com/watch?v=640KMYtxCeI&t=1592s) What's that?

[26:33](https://www.youtube.com/watch?v=640KMYtxCeI&t=1593s) I mean, a screenshot for each page-

[26:36](https://www.youtube.com/watch?v=640KMYtxCeI&t=1596s) Mm-hmm

[26:36](https://www.youtube.com/watch?v=640KMYtxCeI&t=1596s) ... loses the context of, of the whole, I mean, document.

[26:39](https://www.youtube.com/watch?v=640KMYtxCeI&t=1599s) But then with chunking it's worse because you have like a very, uh... usually you're keeping like two paragraphs together or something. So, like slightly better, you would alway... of course, maybe want to augment this method with metadata pre-filtering, other methods that you use for traditional chunking.

[26:55](https://www.youtube.com/watch?v=640KMYtxCeI&t=1615s) But I still think one page is better than two paragraphs or a small paragraph of text. Yeah. Do you want overlapping segments here as well, just like you do with text chunking?

[27:04](https://www.youtube.com/watch?v=640KMYtxCeI&t=1624s) Uh, yes. Yeah. So when you... So here, we'll take screenshots of like distinct pages, but, uh, if you want that continuity, you might want to like keep some overlap as well.

[27:14](https://www.youtube.com/watch?v=640KMYtxCeI&t=1634s) Yeah.

[27:14](https://www.youtube.com/watch?v=640KMYtxCeI&t=1634s) How is this-

[27:15](https://www.youtube.com/watch?v=640KMYtxCeI&t=1635s) Good point

[27:15](https://www.youtube.com/watch?v=640KMYtxCeI&t=1635s) ... better than giving it the full PDF at once?

[27:18](https://www.youtube.com/watch?v=640KMYtxCeI&t=1638s) Uh, because LLMs have like that lost in the middle problem. So if you give it... Like just because you have a large context window doesn't mean you should flood it, because they still have the problem of searching through like the full...

[27:30](https://www.youtube.com/watch?v=640KMYtxCeI&t=1650s) a large document to find the right, uh, information. So you're trying to-

[27:34](https://www.youtube.com/watch?v=640KMYtxCeI&t=1654s) Is the relation between these different screenshots really maintained after the

[27:38](https://www.youtube.com/watch?v=640KMYtxCeI&t=1658s) Uh-

[27:38](https://www.youtube.com/watch?v=640KMYtxCeI&t=1658s) ... after the

[27:39](https://www.youtube.com/watch?v=640KMYtxCeI&t=1659s) Yeah. I think as, as she was pointing out, either you'd have to like, uh, maybe structure it a little differently to have some overlap or store some additional metadata to maintain that continuity, like page numbers or...

[27:51](https://www.youtube.com/watch?v=640KMYtxCeI&t=1671s) And whenever you're retrieving a page, you could do something like retrieve the previous two, next two pages, things like that. Yeah.

[27:59](https://www.youtube.com/watch?v=640KMYtxCeI&t=1679s) Thank you.

[27:59](https://www.youtube.com/watch?v=640KMYtxCeI&t=1679s) Any more questions?

[28:01](https://www.youtube.com/watch?v=640KMYtxCeI&t=1681s) Yes.

[28:01](https://www.youtube.com/watch?v=640KMYtxCeI&t=1681s) Yeah.

[28:02](https://www.youtube.com/watch?v=640KMYtxCeI&t=1682s) Uh, you talked about Voyage Multimodal 3. Like why-

[28:04](https://www.youtube.com/watch?v=640KMYtxCeI&t=1684s) Mm-hmm

[28:05](https://www.youtube.com/watch?v=640KMYtxCeI&t=1685s) ... why that one versus others?

[28:07](https://www.youtube.com/watch?v=640KMYtxCeI&t=1687s) Uh, any VLM based model really. Like the whole point is to show you that CLIP-based models have that. I'm not using a CLIP-based model because it has a modality ga- uh, yeah, modality gap.

[28:16](https://www.youtube.com/watch?v=640KMYtxCeI&t=1696s) But any VLM based model is very good. Yeah. So this works for text and image. Yeah. Are there more like video- Right. Yeah ... voice? Like, uh, yep, 100%.

[28:29](https://www.youtube.com/watch?v=640KMYtxCeI&t=1709s) So this doesn't really deal with that, but essentially you could, um, extend this concept to different modalities. It's just I typically don't see like video or audio occurring with text.

[28:43](https://www.youtube.com/watch?v=640KMYtxCeI&t=1723s) Like I just chose this because, uh, like images, uh, figures typically, uh, occur with text, but... So yeah, screenshots might not apply to other modalities. There are different ways to handle it.

[28:55](https://www.youtube.com/watch?v=640KMYtxCeI&t=1735s) Today we are only focusing on images and text. Uh, okay, two more questions. [laughs] Okay. Yeah.

[29:00](https://www.youtube.com/watch?v=640KMYtxCeI&t=1740s) So VLM, um, I, I guess this, uh, is different from the large language model, right? So it has, I guess, smaller parameters than large language model, then-

[29:10](https://www.youtube.com/watch?v=640KMYtxCeI&t=1750s) Yeah

[29:10](https://www.youtube.com/watch?v=640KMYtxCeI&t=1750s) ... performance is a bit less, I guess. Is it-

[29:12](https://www.youtube.com/watch?v=640KMYtxCeI&t=1752s) Um, it's just, it's still a large-

[29:16](https://www.youtube.com/watch?v=640KMYtxCeI&t=1756s) It depends on language to language.

[29:17](https://www.youtube.com/watch?v=640KMYtxCeI&t=1757s) Mm-hmm.

[29:17](https://www.youtube.com/watch?v=640KMYtxCeI&t=1757s) For example, like we make an embedding from the VLM-

[29:20](https://www.youtube.com/watch?v=640KMYtxCeI&t=1760s) Mm-hmm

[29:20](https://www.youtube.com/watch?v=640KMYtxCeI&t=1760s) ... text, and then if you make an embedding from the, um, uh, let's say, um, Ada 002, which is bigger parameters, then performance probably, accuracy probably less.

[29:32](https://www.youtube.com/watch?v=640KMYtxCeI&t=1772s) VLMs tend to get pretty big too. So they're basically-

[29:35](https://www.youtube.com/watch?v=640KMYtxCeI&t=1775s) Oh, okay

[29:35](https://www.youtube.com/watch?v=640KMYtxCeI&t=1775s) ... still large models. They just can handle like images and text, but they're still gr- pretty sizable models. [laughs] Yeah. And I could point you to s- to some benchmarks that show that they're still good at even purely text or purely image data, and then a combination of both.

[29:50](https://www.youtube.com/watch?v=640KMYtxCeI&t=1790s) How to run it on local?

[29:51](https://www.youtube.com/watch?v=640KMYtxCeI&t=1791s) What's that?

[29:52](https://www.youtube.com/watch?v=640KMYtxCeI&t=1792s) How to run it, uh, run in the local machine, I guess.

[29:55](https://www.youtube.com/watch?v=640KMYtxCeI&t=1795s) Um, like you'd find a model that works with your hardware specifications, just like a, an LLM, right? Like, not all LLMs can be run on your machine. So it would be similar to those.

[30:05](https://www.youtube.com/watch?v=640KMYtxCeI&t=1805s) Yeah Um, no, that was one

[30:09](https://www.youtube.com/watch?v=640KMYtxCeI&t=1809s) Let's skip one

[30:09](https://www.youtube.com/watch?v=640KMYtxCeI&t=1809s) Okay. One more.

[30:11](https://www.youtube.com/watch?v=640KMYtxCeI&t=1811s) Yeah, so in this case, you're using multimodal retrieval, right?

[30:14](https://www.youtube.com/watch?v=640KMYtxCeI&t=1814s) Mm-hmm.

[30:15](https://www.youtube.com/watch?v=640KMYtxCeI&t=1815s) It is true that your image and text is strongly aligned to the modalities. But what if you have a modality that's really weakly aligned to the time series, right?

[30:23](https://www.youtube.com/watch?v=640KMYtxCeI&t=1823s) So which means your latent space, they're not really close. How do you handle those?

[30:26](https://www.youtube.com/watch?v=640KMYtxCeI&t=1826s) Sorry, can you say that again?

[30:27](https://www.youtube.com/watch?v=640KMYtxCeI&t=1827s) If you have a modality that's, kind of, not strongly aligned with the rest of the modalities, like for the whole time series, right?

[30:34](https://www.youtube.com/watch?v=640KMYtxCeI&t=1834s) Mm-hmm.

[30:34](https://www.youtube.com/watch?v=640KMYtxCeI&t=1834s) If you embed it into the same latent space, they are not, like, really close to each other.

[30:39](https://www.youtube.com/watch?v=640KMYtxCeI&t=1839s) Yeah.

[30:40](https://www.youtube.com/watch?v=640KMYtxCeI&t=1840s) So in those situations, how do you handle it?

[30:43](https://www.youtube.com/watch?v=640KMYtxCeI&t=1843s) Um, so like time series data with text? Like, I'm, I'm trying to understand, like, a situation where you would have totally disparate-

[30:50](https://www.youtube.com/watch?v=640KMYtxCeI&t=1850s) So it could be like you have like a text, um, image and a time series too.

[30:53](https://www.youtube.com/watch?v=640KMYtxCeI&t=1853s) Mm-hmm.

[30:53](https://www.youtube.com/watch?v=640KMYtxCeI&t=1853s) And that time series data may not be really aligned with the rest.

[30:55](https://www.youtube.com/watch?v=640KMYtxCeI&t=1855s) Yeah.

[30:56](https://www.youtube.com/watch?v=640KMYtxCeI&t=1856s) And that means when you retrieve them-

[30:58](https://www.youtube.com/watch?v=640KMYtxCeI&t=1858s) Yeah

[30:59](https://www.youtube.com/watch?v=640KMYtxCeI&t=1859s) ... they don't really go very well. So how do you handle those?

[31:02](https://www.youtube.com/watch?v=640KMYtxCeI&t=1862s) Yeah, I think time series data, typically you don't even, like, use embeddings for it. It's to... It's just like you treat them like any other features like you would for traditional ML models.

[31:11](https://www.youtube.com/watch?v=640KMYtxCeI&t=1871s) You definitely want like a different, uh, retrieval strategy for those. It'd be hard to put them in the same, uh, yeah, vector space as text and images. So you might need to work with like different retrieval methodologies.

[31:23](https://www.youtube.com/watch?v=640KMYtxCeI&t=1883s) Okay.

[31:24](https://www.youtube.com/watch?v=640KMYtxCeI&t=1884s) Yeah. All right. Uh, I'm gonna move, uh, forward here very... Like, in a few minutes, we will hit the hands-on portion. So if we have more questions, just, um, call out to our team, and we'll take more questions then.

[31:38](https://www.youtube.com/watch?v=640KMYtxCeI&t=1898s) Cool? All right. Um, okay. Okay, let's quickly talk about the workflow of our agent. We looked at a random example before, but let's talk about the agent you are buil- you're going to build.

[31:51](https://www.youtube.com/watch?v=640KMYtxCeI&t=1911s) So query comes in, agent forwards the query to a multimodal LLM. So note we are going to use a multimodal embedding model for retrieval, but we also need a multimodal LLM.

[32:01](https://www.youtube.com/watch?v=640KMYtxCeI&t=1921s) We are going to use, I think, Gemini 2.0 Flash Experimental, some long name. Uh, but yeah, basically we need that LLM because once we give it like, um, that interleaved document with text and images, we need, uh, an LLM that can make sense of both these modalities.

[32:19](https://www.youtube.com/watch?v=640KMYtxCeI&t=1939s) So that's why I'm using that LLM. It has, uh, just one tool, which is a vector search tool to, uh, retrieve those multimodal documents and also its past interactions and memory.

[32:31](https://www.youtube.com/watch?v=640KMYtxCeI&t=1951s) So based on the query, the LLM can decide to call the vector search tool, and if it does that, it'll return the name of the tool and the arguments, um, to use to call the tool.

[32:42](https://www.youtube.com/watch?v=640KMYtxCeI&t=1962s) Again, the agent has code to actually call the tool, so it calls the vector search tool. And typically, if you're working with text-based data, you get the, uh, documents back directly from, uh, vector search.

[32:55](https://www.youtube.com/watch?v=640KMYtxCeI&t=1975s) But in this case, what we are gonna get back is references to the screenshots. Remember, we didn't store those in the vector database. Those are in our local or blob storage.

[33:05](https://www.youtube.com/watch?v=640KMYtxCeI&t=1985s) So then our agent needs to have that additional step of using those image references to actually get the screenshots from blob storage, and then it's going to pass those images along with the original user query and, uh, any past conversational history to the multimodal LLM.

[33:21](https://www.youtube.com/watch?v=640KMYtxCeI&t=2001s) So each time an LLM call is made, whether it's to determine what tools to call or generate the final answer, uh, the images are also going to be passed along with the query and conversation history to the LLM.

[33:35](https://www.youtube.com/watch?v=640KMYtxCeI&t=2015s) Then it generates an answer, and that gets, uh, returned back to the user.

[33:41](https://www.youtube.com/watch?v=640KMYtxCeI&t=2021s) And finally, depending on the query, the LLM might also decide that it doesn't need to call a tool. So for example, if the user is simply asking like, "Hey, summarize this image," it might not need to, uh, call a tool.

[33:53](https://www.youtube.com/watch?v=640KMYtxCeI&t=2033s) So in that case, it'll say, "I don't need to call tools." It'll simply generate an answer, and that gets forwarded to the user.

[34:02](https://www.youtube.com/watch?v=640KMYtxCeI&t=2042s) Um, and the final thing, um, let's talk about the memory management mechanism for our agent because this is important for it to actually have, uh, coherent multi-turn conversations with the user.

[34:14](https://www.youtube.com/watch?v=640KMYtxCeI&t=2054s) So like I mentioned before, we'll be implementing short-term memory for the agent, and the way this works is each user query is associated with a session ID, just as some identifier to distinguish between different conversations.

[34:29](https://www.youtube.com/watch?v=640KMYtxCeI&t=2069s) So given a user query, we obtain its session or conversation ID, and we query a database consisting of previous turns in the conversation to get that, uh, chat history for that session.

[34:41](https://www.youtube.com/watch?v=640KMYtxCeI&t=2081s) And each time, again, in addition to, like, the context, we also pass in that, uh, chat history just so the LLM can use that as additional context to determine if it need, it even needs to call tools or not.

[34:55](https://www.youtube.com/watch?v=640KMYtxCeI&t=2095s) And then when the LLM generates a response, the other thing that happens is we add, uh, this current response and the current, um, query back to the database to add on to, uh, the history for that session.

[35:08](https://www.youtube.com/watch?v=640KMYtxCeI&t=2108s) Now, you can also log, uh, tool call, their outcomes, any, um, reasoning traces from the LLM, but at a minimum you at least want to be logging, uh, the LLM's response and the user queries themselves.

[35:23](https://www.youtube.com/watch?v=640KMYtxCeI&t=2123s) And finally, that is enough talking from me. You... I'll be quiet for the rest of, uh, the workshop. We have about forty-five or s- forty-five-ish minutes. So head over to that link, uh, to access the hands-on lab.

[35:37](https://www.youtube.com/watch?v=640KMYtxCeI&t=2137s) Recommend running that on your laptop. So instead of QR, that QR code, uh, actually type in that URL. This should take you to a GitHub repo. Uh, follow the instructions in the README to get set up for the lab.

[35:49](https://www.youtube.com/watch?v=640KMYtxCeI&t=2149s) That should take about ten minutes, and then you have two options. Um, you can either... There are two notebooks in there. One is called lab.ipynb. And if you actually want to, if you're in the mood to actually write code right now, that's the notebook you'll be using.

[36:05](https://www.youtube.com/watch?v=640KMYtxCeI&t=2165s) You'll have, you'll see reference documentation in line in the notebook indicated by that books emoji that tells you, "Use this documentation, fill in your code." You can do that.

[36:15](https://www.youtube.com/watch?v=640KMYtxCeI&t=2175s) If that sounds too daunting, there's also a notebook called, called solutions.ipynb that has all the code prefilled. So you can just run through that notebook, read the comments to get an understanding of, uh, how the agent works.

[36:29](https://www.youtube.com/watch?v=640KMYtxCeI&t=2189s) But whichever option you use, I'm here, my team is here. Just call on us to, uh, if you have any questions. And yeah, for anyone actually filling in the code, you can also refer to the solutions.

[36:41](https://www.youtube.com/watch?v=640KMYtxCeI&t=2201s) Don't get too frustrated if you get stuck. Uh, we don't want that. All right. So

[36:47](https://www.youtube.com/watch?v=640KMYtxCeI&t=2207s) I'm shutting up now. Um, let's go ahead and build that agent. [clapping] [outro music]
