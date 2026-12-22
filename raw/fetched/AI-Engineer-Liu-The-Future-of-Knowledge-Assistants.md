---
title: "The Future of Knowledge Assistants"
description: Jerry Liu 描繪知識助理從可靠的文件處理、agentic 查詢執行到協作的 agent 服務的演進，並以能否上線為主要限制
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/zeAyuLc_f3Q-future-of-knowledge-assistants
published: 2024-07-14
tags:
  - rag
  - ai-agent
---

> [影片](https://www.youtube.com/watch?v=zeAyuLc_f3Q)，上架日以台灣時間計。場次：AI Engineer World's Fair 2024（2024-06-25 至 2024-06-27）。AI Engineer 官方閱讀頁由 defuddle 轉存，第 01 節與 Related talks 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://assets.ai.engineer/sites/aiecode2025/knowledge-corpus/objects/sha256/1c/1c344fd9cc4b45833b67924470645b19243a417cd34bd5be854057b3545482b3.json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/zeAyuLc_f3Q/hqdefault.jpg)

## Slide chapters

33 slide and demo groups · Timestamps are approximate.

![AWS is the innovation sponsor; MongoDB, Google Cloud, and Neo4j are platinum sponsors.](https://assets.ai.engineer/sites/aiecode2025/sha256/a64d5b85d307a910323dcfa07ce7e06b923f85d265ceb5a45a4abcd6d20574cf.webp)

Innovation and Platinum Sponsors 0:10 AWS is the innovation sponsor; MongoDB, Google Cloud, and Neo4j are platinum sponsors.

![Title slide for Jerry Liu's June 26, 2024 talk.](https://assets.ai.engineer/sites/aiecode2025/sha256/7dea6772507b02960d42334e60e97326f50a4479e5c8072fc53e53114a15cfaf.webp)

The Future of Knowledge Assistants 0:18 Jerry Liu, co-founder and CEO of LlamaIndex, opens his June 26, 2024 talk on the future of knowledge assistants.

![Four use cases: document processing, knowledge search and question answering, conversational agents, and workflow automation.](https://assets.ai.engineer/sites/aiecode2025/sha256/b5d2cbe1aa161325d6ec34f304a7d18efd648756f25aa10f643eef12c4de030d.webp)

Enterprise Use Cases 0:27 Enterprise LLM uses range from extracting document fields and answering questions with sources to agents that retain conversation history and workflows that read an inbox and send an email.

![A knowledge base answers questions with sources; a conversational assistant accepts varied tasks and produces answers, structured output, or reports.](https://assets.ai.engineer/sites/aiecode2025/sha256/904a894fd34af723b3c35ee1d3dfdc18e6a1dd703dd94f1bd8045921edce7cc8.webp)

Building a Knowledge Assistant 1:34 A knowledge base can answer a question and cite its sources. Liu wants a conversational interface that also accepts complex questions or vague research tasks and returns a short answer, structured output or a research report.

![Slide reading “RAG was just the beginning,” with brain and tools icons.](https://assets.ai.engineer/sites/aiecode2025/sha256/c049055768cde279b2e506e3b2a2c5704df1be277e88d80e0c50cf509a41ffd3.webp)

RAG was just the beginning 1:38 The speaker presents RAG as a starting point, with additional techniques making knowledge assistants more sophisticated.

![Basic RAG pipeline from data through text splitting, indexing, retrieval and prompting to a response, with limitations listed above.](https://assets.ai.engineer/sites/aiecode2025/sha256/6c2600428d494d5f06349b9c1fcc9731a1abd14794c32d631a73a75e94715eca.webp)

Knowledge Assistant with Basic RAG 1:57 Basic RAG splits text, indexes it and passes the top five retrieved results to a simple question-answering prompt. This setup struggles to plan complex queries, can’t call tools and has no memory between requests.

![Slide describes limitations of naive RAG and asks whether it can become a context-augmented research assistant.](https://assets.ai.engineer/sites/aiecode2025/sha256/8505d5e084e3b4f375a84235051a3c15268de1b8e4deaa8b412badaff018e253.webp)

Can we do more? 2:27 Liu argues that naive RAG amounts to a search system that leaves many questions unanswered. He asks whether an assistant could use retrieved context to tackle broader research tasks.

![Diagram shows data passing through processing and an index to an agent and response.](https://assets.ai.engineer/sites/aiecode2025/sha256/5305458b9ac57599877311b3f4ebad2ede3ffc3cd91f571267427ce85ce3a5bf.webp)

A Better Knowledge Assistant: Data and Retrieval 2:59 Liu’s first step is to improve how the assistant processes and indexes data. Those pieces form the retrieval tool that feeds the agent. He argues that reliable data processing matters for production even without a sophisticated agent.

![An agent uses retrieval and other tools, with tool use, memory, query planning and reflection.](https://assets.ai.engineer/sites/aiecode2025/sha256/d1b0846dc6676a47c2b8b70ff6fec3fb9b6c22983788d57d174506cd34080abb.webp)

A Better Knowledge Assistant: Single-Agent Query Flows 3:12 A single agent can plan a query, consult a retrieval tool or other services, remember context and reflect on the results before answering. Liu proposes using existing data services as tools to help the agent understand more complex requests.

![An orchestrator coordinates RAG and SQL agents and passes work to a reflection agent before a response.](https://assets.ai.engineer/sites/aiecode2025/sha256/746722b967cd723dffa89a988df1812fe770bd40d5b42eb63147fdf8266862b6.webp)

A Better Knowledge Assistant: Multi-Agent Task Solvers 3:25 In Liu’s four-agent example, an orchestrator receives the task and exchanges information with separate RAG and SQL agents. It then passes the work to a fourth agent for reflection before the response goes out.

![Section title: Advanced Data and Retrieval.](https://assets.ai.engineer/sites/aiecode2025/sha256/ae21a004b72dc659b942bf287e4c5ce169f7c04f9f4f2a8274231e76ca3b2cd1.webp)

Advanced Data and Retrieval 3:35 Liu begins the first of three steps for improving a knowledge assistant with a question of data quality. How good can an LLM application be if its underlying data is poor?

![Raw data passes through processing to produce clean data for applications including chat, copilots and agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/ca0c557aaab9033bddcfef4769dfb15a5e8a323087dbfd35ff72e339a7e751ff.webp)

Data Quality for LLM Apps 3:58 Production LLM apps need a processing layer that turns raw, unstructured or semi-structured data into clean input. Chatbots, copilots, autonomous agents and structured extraction all depend on that step.

![Parsing, chunking and indexing prepare data for an agent to generate a response.](https://assets.ai.engineer/sites/aiecode2025/sha256/cc48f8e9943a9c7351e49a39e6992a4c8ec0c4cce5a52df602ecc1718b631a67.webp)

Data Processing Components 4:09 Parsing, chunking and indexing happen before the agent generates a response. Together they turn the source documents into an index the agent can consult when answering a question.

![A financial table and messy PyPDF extraction illustrate how poor parsing can affect a RAG pipeline.](https://assets.ai.engineer/sites/aiecode2025/sha256/91bdc638cac7be6eec52205a0bb3309dfd6cfec410eb8bbf5ddbb759e7a3a59c.webp)

Parsing: Current State 4:16 PyPDF flattens AXA’s financial table into a stream of numbers and source notes. It even splits the U.S. insurance ranking of 16 across two lines. Losing those relationships can lead a RAG system to invent answers.

![A Caltrain schedule illustrates the claim that good parsing can reduce hallucinations.](https://assets.ai.engineer/sites/aiecode2025/sha256/0b99da8dd307e24c65884df5d0ac7cfb6b7186a86a36edf0339ed9fad59a3782.webp)

Good Parsing Improves Performance 4:50 Caltrain’s weekend timetable leaves Tamien blank for train 237 and lists 1:05p for train 241. Preserving that gap helps an LLM match times to the right train, even without advanced indexing or retrieval.

![Parsed Caltrain schedule beside a statement that good parsing helps reduce hallucinations.](https://assets.ai.engineer/sites/aiecode2025/sha256/ee3a0d6601bef421e834f125df3f9fbfe9dd8611e863c171a507e67957ca2663.webp)

Good Parsing Itself Improves Performance 5:09 LlamaParse keeps the station rows and train columns aligned in plain text. The speaker reports that the model could return the correct times for a given column, while the PyPDF version led to frequent hallucinations.

![A PDF branches into text nodes linked to a table, text chunk, and image.](https://assets.ai.engineer/sites/aiecode2025/sha256/5c0cfa894d4d522feb05aaf0876dc0ff96edc64765a82a55b73e05344b208eaa.webp)

Advanced Parsing + Advanced Indexing 5:32 A hierarchical index gives each kind of content in a PDF its own route back to the source. A summary can point to a table, individual sentences to a larger text chunk, and captions to an image.

![Title slide reading Advanced Single-Agent Flows, with small brain and tool icons.](https://assets.ai.engineer/sites/aiecode2025/sha256/c6cff6769106a1b170fd294a6876a1017d144f9dd48a1b00de183090ebc15ea3.webp)

Advanced Single-Agent Flows 6:10 The talk shifts from improving retrieval to what a single agent can do beyond one LLM call, starting with how it understands and plans a query.

![A spectrum from agent ingredients—routing, conversation memory, one-shot query planning and tool use—to full agents using ReAct or dynamic planning and execution. The slide associates simpler approaches with lower cost and latency and advanced approaches with higher cost and latency.](https://assets.ai.engineer/sites/aiecode2025/sha256/c4386b3e93d17e552d0f39fb406466cc834fb0bdb8a4ba67a76549a1cf68cdd3.webp)

From Simple to Advanced Agents 6:21 A basic RAG system can add routing, conversation memory, one-shot query planning or tool use individually. The speaker places full agents using ReAct or dynamic planning and execution at the higher-cost, higher-latency end of the spectrum.

![Agentic RAG slide describing data interfaces as tools and reasoning loops, with a diagram of retrieval, agent capabilities, and response.](https://assets.ai.engineer/sites/aiecode2025/sha256/ae8be71447bcc8ef3d5f3e021db95391b5d9cfc5ba9be0b98e44dffc7a0cf0e0.webp)

Agentic RAG 7:47 The agent treats retrieval as one tool among many. It plans which tools to call, uses memory and reflection to guide subsequent calls, and can follow a sequence, a branching tree or a graph of decisions to answer complex questions.

![Remaining Gaps slide states that specialist agents can do better on focused tasks and that agents increasingly interact with services that may themselves be agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/9272cca89e9496b19dc25703b940a45900d564184a0844fb76d01d59b7cde089.webp)

Remaining Gaps 8:53 Give a single agent a thousand tools and it will likely struggle, the speaker argues. Specialists tend to do better on focused tasks, and some of the services an agent calls may themselves be agents.

![Slide 23 explains that specialist agents can handle a broader range of tasks and that agents increasingly interact with services that may themselves be agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/22ecdd4610a0ae834396b5311c1f70635ba3fd0605dd54c8b7a098822e2844cf.webp)

Remaining Gaps 9:25 An agent can call a specialist through the same kind of service interface it already uses. That opens up a way to combine agents, each focused on a narrower set of tasks, into a knowledge assistant.

![Section title slide reading “Multi-Agent Task Solvers” with a brain emoji and crossed tools beneath the heading.](https://assets.ai.engineer/sites/aiecode2025/sha256/fde08e55ec9c4faf1f68173219e5464d72c5aab82f555c9d54692b1ded94d4e9.webp)

Multi-Agent Task Solvers 9:34 This section explores how a knowledge assistant can combine several specialist agents to solve a larger task.

![Slide 25 lists specialization, parallelization and cost or latency as motivations. A diagram shows agent role components alongside five robots labeled Product Manager, Architect, Engineer, Project Manager and QA. The diagram obscures the ends of two challenge lines.](https://assets.ai.engineer/sites/aiecode2025/sha256/5fec26e795bcf312299dab001200ff65e34dfcd79480e9df7d36181591e9d94a.webp)

Multi-Agent Motivation and Use Case 9:47 A software team illustrates how agents can specialize by role, each with its own tools, model and prompt. Multiple copies of the same agent can also work in parallel. The design challenge is deciding how tightly to constrain the workflow.

![Slide presents agents as microservices, with a diagram connecting a user, control plane, message queue, and three agent services.](https://assets.ai.engineer/sites/aiecode2025/sha256/efe87d1fa8a6e96d101628746d368ee457bb0df430f86b56bc03f47a61296bf0.webp)

Announcing Llama Agents (Preview) 11:39 The Llama Agents preview proposes a path from notebook code to reusable microservices. A control plane decides what happens next and exchanges messages with three agent services through a shared queue.

![Slide outlines agent services, message-queue communication, explicit and implicit orchestration, and agent communication diagrams.](https://assets.ai.engineer/sites/aiecode2025/sha256/335ff01cfb37b50a46f8347740997490127b1e30d5fbef198bbd04bf6728c48f.webp)

Llama Agents: Architecture 12:36 Each agent runs as a separate service and communicates through a shared message queue. The control plane can follow a workflow the developer specifies or let an LLM decide which tasks to delegate as the situation changes.

![A terminal shows a command to start the Llama Agents monitor.](https://assets.ai.engineer/sites/aiecode2025/sha256/13fe1b02ceb3565706198f1cf98b03ba44b36cd9efe63625af2653f691c094af.webp)

Launching the Llama Agents monitor 13:27 The presenter types the monitor command with the local control plane at 127.0.0.1:8013. The demo uses a basic RAG pipeline with a query rewriting service and a retrieval agent. No monitor output is visible yet.

![A terminal interface shows a question about Uber's 2021 revenue growth.](https://assets.ai.engineer/sites/aiecode2025/sha256/9594d1897d32e97841e864ea0f9514191cce5fd3edaad5445723c2bbc0b0f5af.webp)

Entering a revenue question 13:45 The presenter types a question about Uber’s 2021 net revenue growth into a Llama Agents demo. The pipeline splits the work between a service that rewrites the question and an agent that searches for relevant information.

![The Llama Agents monitor lists two agents and shows a completed task in the default agent's service details.](https://assets.ai.engineer/sites/aiecode2025/sha256/088d6257d5718471c5fafc2cafe8fd64ba3eae299449da6816ecff26dcfd2be1.webp)

Inspecting the completed agent task 13:56 The monitor lists the query rewriting and retrieval agents separately. The default agent’s service details show one task received and one completed. The speaker explains that the agents communicate through an API.

![A close-up of the monitor shows the revenue question and part of an agent-generated response.](https://assets.ai.engineer/sites/aiecode2025/sha256/38641c33e357a07909c63fcf9c329ffe120c5e6ab6d989da2e89b07a8ca23b79.webp)

Viewing the agent's response 14:05 The monitor pairs the original question with the retrieval agent’s answer. It reports that Uber’s net revenue rose from $11.1 billion in 2020 to $17.5 billion in 2021, approximately 57% year over year.

![A terminal interface lists three services and two math tasks, with an answer entered for the selected task.](https://assets.ai.engineer/sites/aiecode2025/sha256/464924728631facbea2586cf19f799d0414d73e1cb0e22e492ad73cf782f8147.webp)

Human service demo 14:56 A human service appears alongside two agents in the same interface. It has two math questions waiting for answers. The presenter has selected 3 + 3 + 3 and typed 9 into the response field.

![Llama Agents alpha preview announcement with a QR code and a repository link.](https://assets.ai.engineer/sites/aiecode2025/sha256/515d392b3cbc7dfa683c2391789c94d29a4a7a3230222a06c5418b73e5e0efc4.webp)

Llama Agents alpha preview 15:06 The presenter announces the Llama Agents alpha preview and directs viewers to the GitHub repository. The Discussions tab lays out the public roadmap, and the launch includes a dozen tutorials on building agent services.

![LlamaCloud waitlist announcement with a QR code.](https://assets.ai.engineer/sites/aiecode2025/sha256/ad7822087fd74f11291d6c2f658d8d37b56670b48f0c977229d49096aba94771.webp)

LlamaCloud waitlist 16:00 The closing slide invites viewers to join the LlamaCloud waitlist via QR code. The speaker highlights a use case for developers focused on data quality: parsing, chunking and indexing PDFs with embedded charts, tables and images.

Read the talk

## Beyond Basic RAG: Building Knowledge Assistants That Can Plan, Remember, and Collaborate

![Selected presentation frame from The Future of Knowledge Assistants: Jerry Liu at 94 seconds](https://ai.engineer/api/talk-essay-media/ab40bd2006f07b6466794ba3eb8831c985160356d1c848fe06f768eec0f94500)

Beyond Basic RAG: Building Knowledge Assistants That Can Plan, Remember, and Collaborate

Jerry Liu outlines a progression from reliable document processing to agentic query execution and coordinated agent services, with production readiness as the organizing constraint.

From a talk by [Jerry Liu](https://ai.engineer/speakers/jerry-liu)

At a glance

### Ideas worth remembering

- A useful **knowledge assistant** must handle varied tasks and output formats; basic RAG alone does not provide robust planning, service interaction, or conversational memory. [1:14](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=74s)
- Preserving document structure during **parsing** can prevent tables and schedules from becoming misleading model inputs, reducing hallucinations before more advanced retrieval is introduced. [4:11](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=251s)
- **Agentic RAG** extends retrieval with tool use, query planning, and persistent state, enabling workflows that span multiple documents and both structured and unstructured data. [6:57](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=417s)
- **Specialist agents** can avoid overwhelming one model with hundreds or thousands of tools and may create opportunities for parallel execution and lower-cost, faster models. [9:07](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=547s)
- A production-oriented multi-agent architecture treats agents as independent services coordinated through a message queue and control plane, with either explicit workflows or model-directed delegation. [11:00](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=660s)
- The proposed Llama Agents architecture is explicitly **alpha-stage**, and reliable orchestration, service boundaries, communication protocols, and integration remain active design challenges. [10:04](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=604s)

01 [0:14 ↗](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=14s)

### A knowledge assistant must do more than retrieve passages

![Selected presentation frame from The Future of Knowledge Assistants: Jerry Liu at 113 seconds](https://ai.engineer/api/talk-essay-media/58266a7f840bb81b97e7dd60c94080c67ab233892cb3b67c6aa621624a8c28d6)

A knowledge assistant must do more than retrieve passages

Jerry Liu, Co-Founder & CEO of LlamaIndex, frames **knowledge assistants** as interfaces that accept many kinds of work, from straightforward questions to ambiguous research tasks, and return outputs ranging from concise answers to research reports or structured data. This framing expands beyond document search into systems that can preserve conversational context, interact with services, and potentially take actions on a user’s behalf. [0:14](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=14s)

A basic **RAG** pipeline can be assembled from parsing, sentence splitting, chunking, top-k retrieval, and a single model response, but Liu argues that this convenience obscures important production limitations. Naive pipelines can mishandle source documents, struggle with broad or complex queries, lack sophisticated service interactions, and remain stateless across conversations. [1:14](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=74s)

The proposed progression has three layers: stronger data and retrieval modules, more capable single-agent query flows, and coordinated multi-agent task solving. The ordering matters: agent orchestration cannot substitute for usable source data, while better retrieval alone does not provide planning, memory, or reliable coordination across specialized capabilities. [2:12](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=132s)

02 [3:02 ↗](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=182s)

### Production quality begins with document structure

![Selected presentation frame from The Future of Knowledge Assistants: Jerry Liu at 292 seconds](https://ai.engineer/api/talk-essay-media/5cd685875c9cefcd29879b61d9ddf773cb5ccf0e3129f868ad9e8faba5d99f34)

Production quality begins with document structure

Liu identifies **parsing, chunking, and indexing** as the core components of the data-processing layer. Its job is to transform raw, unstructured, or semi-structured material into a representation that an LLM application can actually use, because retrieval and answer quality remain constrained by the quality of the underlying information. [3:02](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=182s)

Parsing is especially consequential when documents contain layouts that cannot be reduced safely to a flat text stream. Liu describes a financial report in which poor PDF extraction collapses a table, blending numbers with surrounding text; when the model encounters that damaged representation, the resulting answer can contain hallucinations even if the subsequent retrieval machinery is otherwise sophisticated. [4:11](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=251s)

His Caltrain weekend-schedule example illustrates the mechanism more concretely: a parser that preserves the spatial organization of the timetable allows the model to associate train times with the correct columns, whereas a parser that destroys that structure produces unreliable answers. The practical implication is that improved parsing can reduce hallucinations before any advanced indexing, retrieval, or agent behavior is added. [4:11](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=251s)

The same concern extends to enterprise document collections containing embedded charts, tables, and images. Liu presents LlamaParse and Llama Cloud in connection with processing these materials and handling decisions around parsing, chunking, and indexing, while also noting that document-quality improvements remain useful even for teams that do not want to adopt agents. [5:11](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=311s)

### How document structure improves answers

**Caltrain timetable** Weekend schedule with spatially organized columns.

**Structured parsing** Preserve the spatial layout of timetable information.

**Correct train times** Return the time associated with the requested column.

Preserved timetable layout makes the correct train times accessible during question answering.

Read the diagram as text
- **Caltrain timetable.** Weekend schedule with spatially organized columns.
- **Structured parsing.** Preserve the spatial layout of timetable information.
- **Correct train times.** Return the time associated with the requested column.
- Caltrain timetable → Structured parsing: parse while preserving layout.
- Structured parsing → Correct train times: associate times with columns.

03 [6:04 ↗](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=364s)

### Single agents turn retrieval into a planned, stateful workflow

![Selected presentation frame from The Future of Knowledge Assistants: Jerry Liu at 432 seconds](https://ai.engineer/api/talk-essay-media/cfb2bdf19c372f70eba9865c0bec0bbbca69ccee0eadd9d7db8d614b90e38ae8)

Single agents turn retrieval into a planned, stateful workflow

Once the data layer is reliable, Liu’s next step is to move beyond a single prompt that merely synthesizes retrieved passages. In **Agentic RAG**, the model participates in understanding the request, deciding which services to consult, and planning how to combine their outputs, rather than forwarding every question directly to the same vector database. [6:04](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=364s)

The core ingredients are **function calling and tool use**, **query planning**, and **conversation memory**. Plans may execute sequentially or follow a DAG, while persistent conversation state lets the application revisit what a user previously needed instead of treating each request as an isolated event. [6:57](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=417s)

Liu describes a function-calling or React-style while loop as the most stable agent reasoning pattern he has observed, while also identifying DAG-based and tree-based planning as more elaborate alternatives. These approaches can support comparisons across multiple documents, combine structured and unstructured data through a common tool-oriented interface, and deliver more personalized question answering. [8:03](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=483s)

Additional capability introduces tradeoffs: simpler components generally come with lower cost and lower latency, whereas more extensive agent systems increase sophistication and operational complexity. The appropriate design therefore depends on whether a given task actually needs richer planning, tool interaction, or collaboration rather than assuming maximal agent behavior is always preferable. [6:04](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=364s)

04 [8:03 ↗](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=483s)

### Specialized agents address the limits of a single generalist

![Selected presentation frame from The Future of Knowledge Assistants: Jerry Liu at 589 seconds](https://ai.engineer/api/talk-essay-media/649176a7a6aa6bdddf1c7ece25498cbad7df2ba48a1b5fb4fddbf11b8cb6e6df)

Specialized agents address the limits of a single generalist

A single agent cannot reliably absorb an unlimited range of responsibilities. Liu uses the example of giving one agent 1,000 tools: with current model capabilities, the agent is likely to struggle, which motivates assigning narrower responsibilities and smaller tool sets to **specialist agents**. [8:03](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=483s)

A multi-agent system can compose those specialists into a broader task-solving workflow while allowing each participant to operate within a more focused scope. Separate agents can also process independent work in parallel, and an agent limited to roughly five to ten tools may be able to use a weaker, faster model instead of requiring one highly capable agent to reason across an enormous tool catalog. [9:07](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=547s)

These benefits are presented as potential improvements in reliability, latency, and cost rather than guaranteed outcomes. Production systems still need to decide how much autonomy agents should have, whether their interactions should remain unconstrained or follow explicit rules, and what service architecture can support dependable operation beyond notebook-based functions. [10:04](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=604s)

05 [10:04 ↗](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=604s)

### Treat agents as services, not notebook functions

![Selected presentation frame from The Future of Knowledge Assistants: Jerry Liu at 856 seconds](https://ai.engineer/api/talk-essay-media/2b2b4b3703f072b7cb4db0ddcbefbcb63b2d00a861ec0abc42e6f7f4d013f22f)

Treat agents as services, not notebook functions

Liu introduces **Llama Agents** as an alpha-stage approach that represents each agent as an independent **microservice**. The objective is to move from agents implemented as notebook functions toward deployable services that encapsulate their own logic, communicate through a shared interface, handle multiple requests, and can be reused across different tasks. [11:00](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=660s)

In the proposed architecture, agents may be implemented with LlamaIndex or another framework and then deployed as separate services. A **message queue** carries interactions between them, while a **control plane** coordinates execution; orchestration can either follow explicitly defined service flows or rely on an LLM orchestrator to delegate work according to the current state. [12:06](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=726s)

The demonstration deliberately starts with a modest RAG workflow: one agent rewrites an incoming query, and another performs search and retrieval before returning a response. Additional services could provide reflection, other tools, or a general tool service, but the central lesson is that even familiar retrieval logic becomes operationally different when its components communicate through an API protocol and can serve concurrent requests. [13:00](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=780s)

The limitations are important: Liu explicitly describes Llama Agents as an alpha feature and identifies communication protocols, integration with other community work, and the project roadmap as ongoing areas for feedback. The talk therefore presents multi-agent microservices as a developing production architecture, not as evidence that every knowledge assistant already requires or benefits from a complete multi-agent deployment. [10:04](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=604s)

### Service-based RAG request flow

**Incoming query** A client submits a query.

**Query rewrite agent** Process and rewrite the original query.

**Retrieval agent** Search and retrieve using the rewritten query.

**Final response** Return the retrieval agent's output.

Two agent services rewrite a query and retrieve information before returning a response.

Read the diagram as text
- **Incoming query.** A client submits a query.
- **Query rewrite agent.** Process and rewrite the original query.
- **Retrieval agent.** Search and retrieve using the rewritten query.
- **Final response.** Return the retrieval agent's output.
- Incoming query → Query rewrite agent: submit query.
- Query rewrite agent → Retrieval agent: pass rewritten query.
- Retrieval agent → Final response: output response.

### Related talks

- [Production-Ready RAG: Retrieval, Evaluation, and Failure Analysis](https://ai.engineer/talks/TRjq7t2Ms5I-production-ready-rag) Jerry Liu
- [GraphRAG: The Marriage of Knowledge Graphs and RAG: Emil Eifrem](https://ai.engineer/talks/knDDGYHnnSI-graphrag) Emil Eifrem
- [Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley](https://ai.engineer/talks/Sir59K8ZDPU-ontologies-for-agentic-systems) Frank Coyle

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=0s) [on-hold music] Um, hey, everybody. I'm Jerry, co-founder and CEO of LlamaIndex, and I'm excited to be here today to talk about the future of knowledge assistants.

[0:22](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=22s) So let's get started. Um, first, you know, everybody's building stuff with LLMs these days. Uh, some of the most common use cases we're seeing throughout the enterprise include the following.

[0:33](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=33s) Uh, it includes like document processing, tagging, and extraction. It includes knowledge search and question answering. If you followed our Twitter for the past like year or so, basically, you know, we've talked about RAG probably seventy-five percent of the time.

[0:46](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=46s) Uh, and also just you start generalizing that question answering interface into an overall conversational, um, agent that can not only, you know, do a one-shot querying search, but actually store your conversation history over time.

[1:00](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=60s) And of course, this year, um, a lot of people are excited about building agentic workflows that can not only synthesize information, but actually perform actions and interact with a lot of services to basically get you back the thing that you need.

[1:14](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=74s) So let's talk about specifically this idea of building a knowledge assistant, which, you know, we've been very interested in since the very beginning of the company. The goal is to basically build an interface that can take in any task as input and get back some sort of output.

[1:29](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=89s) So the input forms could be, you know, a simple question, it could be a complex question, it could be a vague research task, and the output forms could be a short answer, it could be a research report, or it could be a structured output.

[1:41](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=101s) RAG was just the beginning. Uh, last year, I said that RAG was basically just a hack, and there's a lot of things that you can do on top of RAG to basically make it more advanced and sophisticated.

[1:51](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=111s) If you build a knowledge assistant with a very basic RAG pipeline, you run into the following issues. First is a naive data processing, uh, pipeline. You know, you put it through some basic parser, uh, do some sentence splitting, chunking, do top-K retrieval, and then re- you realize, you know, even if it took you ten minutes to set

[2:09](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=129s) up, that it's not suitable for production. It also just doesn't really have a sense of being able to understand more complex, broader queries, so query understanding and planning. There's also no, uh, kind of more sophisticated way of interacting with other services, and it's also stateless, so there's no memory.

[2:29](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=149s) So in this setting, we have said, you know, RAG is kinda boring, uh, if it's just the simple RAG pipeline. It's really just a glorified search system on top of some retrieval methods that have been around for decades, and there's a lot of questions and tasks that naive RAG can't give an a- answer to.

[2:45](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=165s) And so one thread that we've been pulling a lot, a lot on is basically figuring out how to go from simple search and naive RAG to building a general context-augmented, uh, research assistant.

[2:57](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=177s) So we'll talk about these three steps with some cool feature releases, you know, in, in the mix. Um, but the first step is basically advanced data and retrieval modules.

[3:06](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=186s) Even if you don't, you know, care about the fancy agentic stuff, you need good core data quality modules to basically help you go to production. The second is advanced single agent query flows, building some agentic RAG layer on top of existing data services as tools to basically enhance the level of query understanding that your QA interface provides.

[3:26](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=206s) And then the third, and this is quite interesting, is this whole idea of a general multi-agent task solver, where you extend beyond even the capabilities of a single agent towards multi-agent orchestration.

[3:37](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=217s) So let's talk about advanced data and retrieval as a first step. The first thing is that any LLM app these days is only as good as your data, right?

[3:49](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=229s) Garbage in, garbage out. If you're an ML engineer, you've heard that, uh, kind of statement many times. Um, and so this shouldn't be net new, but it applies in the case of LLM app development as well.

[3:59](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=239s) Good data quality is a necessary component of any production-grade LLM application, and you need that data processing layer to translate raw, unstructured, semi-structured data into some form that's good for your LLM app.

[4:11](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=251s) The main components of data processing, of course, are parsing, chunking, and indexing.

[4:18](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=258s) And let's start with parsing. So some of you might have seen these slides already, but basically, the first thing that everybody needs to build some sort of proper RAG pipeline is you need a good PDF parser, okay?

[4:29](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=269s) Or a PowerPoint parser or some parser that can actually extract out those complex documents into a well-structured representation instead of just shoving it through PyPDF. If you have a table in a financial report and you run it through PyPDF, it's gonna destroy and collapse the information, blend the numbers and the text together, and what ends up happening

[4:48](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=288s) is you get hallucinations. And so one of the key things about parsing is that even good parsing itself can improve performance, right? Even without advanced indexing retrieval, good parsing helps to re- reduce hallucinations.

[5:01](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=301s) A simple example here is we took the Caltrain schedule, right, the weekend schedule for Caltrain, parsed it through LlamaParse, one of our offerings, and through some well-structured document parsing format, because the LLMs can actually understand well spatially laid out text, when you ask questions over it, I know the text is a little faint, it's totally fine, I'll

[5:19](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=319s) share these slides later on, you're able to actually, uh, get back the correct train times for a given column. Versus if you shove it into PyPDF, you get like a whole bunch of hallucinations when you ask questions over this type of data.

[5:32](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=332s) So that's step one. You want good parsing, and you can combine this, of course, with advanced indexing modules to basically, you know, uh, model heterogeneous data within a document.

[5:43](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=343s) Uh, one announcement we're making today is, you know, we opened up LlamaParse a few months ago. It has like tens of thousands of users, tens of millions of pages processed, gotten very popular.

[5:51](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=351s) And in general, if you're an enterprise developer that has a bucket of PDFs and wants to shove it in and not have to worry about some of these decisions, uh, come sign up.

[5:59](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=359s) Uh, this is basically what we're building on the Llama Cloud side.

[6:04](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=364s) The next step is advanced single-agent flows. So, you know, we have good data retrieval quality-- or sorry, good data retrieval modules, but in the end, right now, we're still using a single LLM prompt call.

[6:16](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=376s) So how do we go a little bit beyond that into something more interesting and sophisticated?

[6:22](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=382s) We did this entire course with, uh, you know, Andrew Ng at DeepLearning.AI, and we've also written extensively about this, uh, in the past few months. But basically, you can layer on, um, different components of agents on top of just a basic RAG system, uh, to build something that is a lot more sophisticated in query understanding, planning, and

[6:42](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=402s) tool use. And so the way I like to break this down, right, because they all have trade-offs, is on the left side, you have some simple components that come with lower cost and lower latency, and then on the right, you could build full-blown agent systems that can, you know, operate and even work together with other agents.

[6:57](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=417s) Some of the core agent ingredients that we see that are pretty fundamental towards building, uh, QA systems these days include, uh, function calling and tool use, uh, being able to actually do query planning, whether it's sequential or in some style of a DAG, and also maintain, uh, conversation memory over time.

[7:14](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=434s) So it's a stateful service as opposed to stateless.

[7:19](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=439s) We've pioneered this idea of Agentic RAG, where it's not only just, you know, RAG as a single LLM prompt call where the whole responsibility is to just synthesize the information, but to actually use the LLMs extensively during the query understanding and processing phase, where not only are you just directly feeding the query to a vector database, in

[7:38](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=458s) the end, everything is just an LLM interacting with a set of data services as tools, right? And so this is a pretty important framework to understand because at the end of the day, you're going to have in any piece of LLM software, LLMs interacting with other services, whether it's a database or even other agents as tools, and

[7:56](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=476s) you're going to need to do some sort of query planning to basically figure out how to use these tools to solve the task that you're given. We've also talked about agent reasoning loops, right?

[8:06](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=486s) Probably the most stable one that we've seen so far is some sort of while loop over function calling or ReAct. But we've also seen fancier agent papers arise, um, that basically deal with, like, DAG-based planning, planning out an entire DAG of decisions, or tree-based planning.

[8:21](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=501s) You know, you plan out an entire set of possible outcomes and try to optimize there.

[8:26](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=506s) The end result is that if you're able to do this, uh, you're able to build personalized QA systems, um, that are capable of handling more complex questions. For instance, comparison questions across multiple documents.

[8:38](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=518s) Being able to actually maintain the user state over time, so you can actually revisit the thing that they were looking for. Being able to, for instance, look up information from not only unstructured data, but also structured data by treating everything as a data service or a tool.

[8:54](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=534s) But, you know, there are some remaining gaps here. First of all, you know, we've kind of had some interesting discussions with other people in the community about this, but a single agent generally cannot solve an infinite set of tasks.

[9:07](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=547s) Um, if anyone's tried to give, like, a thousand tools to an agent, the agent is going to struggle and generally fail, at least with current model capabilities. And so one principle is that specialist agents tend to do better if the agent is a little bit more focused on a given task, uh, given some input.

[9:22](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=562s) And then the second gap is that agents are increasingly interfacing with services that, you know, may be other agents actually. And so we might want to think about a multi-agent future.

[9:33](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=573s) So let's talk about multi-agents and what that means for this idea of knowledge assistants. Multi-agent task solvers.

[9:42](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=582s) First of all, why multi-agents? Well, we've mentioned this a little bit, but they offer a few benefits beyond just a single agent flow. First, they offer this idea of being able to actually specialize and operate over a, you know, focused set of tasks more reliably so that you can actually stitch together different agents that potentially can work

[10:02](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=602s) together to solve a bigger task. Another benefit or set of benefits is on the system side. By being able to have, you know, multiple copies of even, like, the same LLM agent, you're able to parallelize a bunch of tasks and, um, and able to do things a lot faster.

[10:19](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=619s) The third thing is that actually with a multi-agent framework, instead of having, you know, a single agent access, like, a thousand tools, you could potentially have each agent operate over, like, you know, five to ten tools and therefore use a weaker and faster model.

[10:32](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=632s) And so there are actually potential cost and latency savings.

[10:36](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=636s) There are, of course, some fantastic multi-agent frameworks that have come out in the past few months, and many of you might be either using those or kind of building your own.

[10:44](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=644s) And in general, some of the challenges in building this reliably in production include, uh, one, being able to, you know, um, either let the agents kind of operate amongst themselves and build some, some sort of, like, unconstrained flow, or actually being able to inject some sort of constraints between the agents.

[11:00](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=660s) So you're basically explicitly forcing an agent to operate in a certain way given a certain input. The second is when you actually think about having these agents operate in production, currently, the bulk of agents are implemented as functions in a Jupyter notebook, and we might want to think about defining the proper service architecture for agents in production

[11:19](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=679s) and what that looks like. So today, you know, I'm excited to launch a preview feature of a new repo that we've been working on, uh, called Llama Agents. Um, and it's an alpha feature, but basically, it represents, uh, agents as microservices, right?

[11:36](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=696s) So, you know, in addition to some of the fantastic work that a lot of these multi-agent frameworks have done, the core goal of Llama Agents really is to think about every agent as just, like, a separate service and figuring out how these different services can operate together, communicate with each other through a central, uh, API, uh, you

[11:53](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=713s) know, communication interface, and then also, uh, work together to solve a given task, um, that is, you know, scalable, can handle multiple requests at once, um, is easy to deploy to, you know, different types of services.

[12:06](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=726s) Um, and basically, each agent can encapsulate a set of logic but still communicate with each other and actually be reused across different tasks. So it really is really thinking about how do you take these agents out of a notebook and into production.

[12:20](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=740s) And it's an idea that we've had for a while now, but we see this as a key ingredient in helping you build something that's production-grade, uh, a production-grade knowledge assistant, um, especially, you know, as the world gets more agentic over time.

[12:33](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=753s) So the core architecture here is that, you know, every agent is just represented as a separate service. Um, you can write the agents however you want, basically, you know, with, uh, LlamaIndex, with another framework as well, and we have some of the interfaces to basically build a custom agent, and then you're able to deploy it as a

[12:50](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=770s) service, and basically the agents can interact with each other via some sort of message queue, and then the orchestration can happen between the agents via, like, a general control plane, right?

[13:00](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=780s) We took some of the inspiration from, you know, existing resource allocators, uh, for instance, like Kubernetes or just, like, other kind of, like, open source, like, um, systems-level projects.

[13:10](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=790s) And the orchestration can be either explicit, so you explicitly define these flows between services, or it can be implicit, right? You can have some sort of LLM orchestrator just figure out what tasks to delegate to, uh, given the, given the current state of things.

[13:26](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=806s) And so one thing that I want to show you basically is, uh, figuring out h- or just showing you how this relates to this idea of knowledge assistants, right?

[13:34](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=814s) Uh, because we think that multi-agents are going to be a core component of this, and this is basically a demo that we whipped up showing you how to run Llama Agents, um, f- uh, on a basic RAG pipeline.

[13:47](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=827s) This is a pretty trivial RAG pipeline. There is, like, uh, a query rewriting service, right, and then also some sort of, uh, default agent, um, that basically just does RAG, like search and retrieval.

[13:57](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=837s) Um, and you can also add in other components and services like reflection. You could have other tools as well, or even a general tool service. And the c-core demo here is really showing that, you know, given some sort of input, they're communicating through, uh, with each other through some sort of, like, API protocol.

[14:14](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=854s) And so this allows you to, for instance, launch a bunch of different client requests at once, handle, you know, tasks, uh, requests from different directions, and basically have these agents operate a- um, as, like, an encapsulated microservice, right?

[14:27](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=867s) And so the query rewrite agent takes in some sort of query, processes it, rewrites it into some, uh, new query, and then, you know, the second agent will basically take in this query, do some search and retrieval, and, um, basically output a final response.

[14:40](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=880s) If you built a RAG pipeline, all this stuff, like the actual logic should be relatively trivial, but the goal is to basically show you how you can turn something even that's tr- uh, even something that's trivial into a set of services that you can basically deploy, right?

[14:54](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=894s) Um, and this is just, like, another example that's basically a backup slide that basically, again, highlights the fact that you can have multiple agents, right? And they all operate and work together, um, to basically achieve a given task.

[15:08](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=908s) So, you know, the QR code is linked. First of all, this is in alpha mode, right? And so we're really excited to basically share this with the community. We ha- we're very public about the roadmap, actually, so check out the Discussions tab about what's actually in there and what's not.

[15:23](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=923s) We're launching with, uh, dozens of, uh, a dozen basically initial tutorials to show you how to basically build a set of, like, microservices that basically help you, you know, build that production-grade, uh, agentic knowledge assistant workflow.

[15:36](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=936s) And, uh, there's also a repo linked that I think should be public now. Um, you know, in general, we're pretty excited to get feedback from the community about what a general communication protocol should look like, how we basically integrate with some of the other, you know, awesome work that the community has done, and basically, uh, help achieve

[15:53](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=953s) this core mission of, again, building something that's production-grade and a multi-agent assistant.

[16:00](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=960s) And this is just the last component, um, which, uh, I already mentioned, but basically if you're interested in, like, the data quality side of things, like, let's say you don't care about agents at all and you just care about data quality, uh, we're opening up a wait list for Llama Cloud more generally so that you're able to,

[16:15](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=975s) you know, deal with all those decisions that I mentioned, the parsing, chunking, indexing, and ensure that, you know, your bucket of PDFs with embedded charts, tables, images is processed and parsed the right way.

[16:27](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=987s) Um, and if you're an enterprise developer with that use case, uh, come talk to us. So that's basically it. Thanks for your time, and hope you enjoyed it. Okay. [upbeat music]
