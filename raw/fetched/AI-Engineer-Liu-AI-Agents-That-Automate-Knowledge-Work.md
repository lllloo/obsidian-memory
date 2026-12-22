---
title: "Building AI Agents that actually automate Knowledge Work"
description: Jerry Liu 說明文件自動化不只需要檢索，還要保留文件結構的工具，以及串起分析、人審與行動的工作流
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/jVGCulhBRZI-building-ai-agents-that-actually-automate
published: 2025-06-24
tags:
  - rag
  - ai-agent
  - automation
---

> [影片](https://www.youtube.com/watch?v=jVGCulhBRZI)，上架日以台灣時間計。場次：AI Engineer World's Fair 2025（2025-06-03 至 2025-06-05）。AI Engineer 官方閱讀頁由 defuddle 轉存，第 11 節與 Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=building-ai-agents-that-actually-automate-knowledge-work&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/jVGCulhBRZI/hqdefault.jpg)

## Slide chapters

28 slide and demo groups · Timestamps are approximate.

![Benefits of AI agents for knowledge workers alongside vendor screenshots and a question about RAG chatbots.](https://assets.ai.engineer/sites/aiecode2025/sha256/5886e82c02f2bb6924b0b2ebe6343bff2a1c334b2037db61aea83a2010727590.webp)

AI Agents Can Automate Knowledge Work 0:26 B2B SaaS vendors promise lower costs and better decisions from AI agents. The speaker asks what knowledge work automation means in practice, and whether it amounts to RAG chatbots.

![A diagram compares humans and agents working with documents, alongside a claim about enterprise data.](https://assets.ai.engineer/sites/aiecode2025/sha256/3a1cbf6fc6336b8c4f4274cf4387f3882d0c3c74e151135fdfdb24c414f0838c.webp)

The Alpha Is in Unstructured Data 1:00 The slide claims 90% of enterprise data lives in documents. It contrasts humans reading and writing those documents with AI agents reasoning and acting over unstructured context.

![Assistive and automation agents are contrasted above boxes describing tools and architecture.](https://assets.ai.engineer/sites/aiecode2025/sha256/0b932113148926859d7ea302bd6b313cf90213ae3f25bb8d42d7cdf81d2f28b2.webp)

The Unlock Is in the Tools and Architecture 1:49 Assistive agents help people get information faster; automation agents handle routine tasks in the background. Both need tools for context and external actions, plus architecture that encodes business logic.

![Three topics: document toolboxes, agent design patterns, and document agent use cases.](https://assets.ai.engineer/sites/aiecode2025/sha256/41d0faa2d168f57719d623b66ee1899b38eed61ed99e8d94c4f14ca36a288ba1.webp)

Building Advanced Document Agents 2:58 The talk moves from a document toolbox for interacting with unstructured documents to agent designs spanning assistance and automation, then brings them together in document agent use cases.

![Section title with a server and toolbox illustration, shown above a small stage view.](https://assets.ai.engineer/sites/aiecode2025/sha256/a09875c03b82b8edd50aa82314969915c55cea87d642ab955c1b049e95896449.webp)

Building a Document Toolbox 3:25 The first section looks at tools that let AI agents interact with large amounts of unstructured documents.

![Diagram showing data connectors, parsing, extraction and indexing feeding document tools for an agent.](https://assets.ai.engineer/sites/aiecode2025/sha256/9ec162b625d3459d0d6236cf0a9af4c78382e3057fad0e1e0a21ce2f337cce56.webp)

Building a Document Toolbox 3:30 Connectors, parsing, extraction and indexing prepare documents for an MCP server, which gives an agent SQL, vector retrieval and file tools.

![Document MCP server interfaces for file lookup, retrieval, structured querying and manipulation.](https://assets.ai.engineer/sites/aiecode2025/sha256/b9c2eb42c9f5a435db8c37082373b7d3ff4a6ea5af75922ba79bfbf0b8985de9.webp)

Tool Interfaces over Documents 5:07 A Document MCP server equips agents with file lookup, semantic retrieval, structured queries for aggregate insights, and functions for manipulating files.

![Lists complex document features beside an example research report with charts, tables and columns.](https://assets.ai.engineer/sites/aiecode2025/sha256/47d174f07c2d9d33a2ced08b3c0c8cf2bc95cd0aa35b9d41462d162b6fd55648.webp)

Issue: Complex Documents 5:53 A single page of Expedia research mixes stock charts, valuation tables and two columns of text. An agent has to make sense of those relationships before it can use the data. Even a strong LLM can fail if the parser gets them wrong.

![Comparison of traditional machine learning and vision-language model approaches to document parsing.](https://assets.ai.engineer/sites/aiecode2025/sha256/a0099c5312e62110c6627ab7732e733af06ad486055d6762a11efa167e2e48f0.webp)

VLM-Native Parsing and Extraction 6:25 Task-specific models can be accurate on familiar layouts. Vision-language models handle more variety, but a PDF screenshot alone is only a starting point. The team combines parsing heuristics with extra rounds of reasoning and validation to improve accuracy.

![Bar chart comparing general scores for document parsers, with several LlamaParse modes highlighted.](https://assets.ai.engineer/sites/aiecode2025/sha256/2320f8065f79325c737120d9b865ee1bf9901d6bd15bdbe2aa482e09ce306b2d.webp)

Parse Performance 7:21 The chart places 14 highlighted LlamaParse configurations above Mistral OCR and the other listed parsers on general score. Other LlamaParse configurations appear further down the ranking.

![Slide describing the difficulty of interpreting visually structured Excel sheets, alongside a synthetic profit-and-loss table.](https://assets.ai.engineer/sites/aiecode2025/sha256/505fa1198ea3a36dfb18f3947c0aaac2bae9f9b0de4946ce75df889b4416e9ea.webp)

Excel: The Spreadsheet Challenge 8:14 The profit-and-loss sheet uses visual grouping and gaps rather than a regular 2D table. The speaker argues that this structure defeats text-to-CSV and retrieval baselines.

![Slide lists spreadsheet normalization and agentic question answering, with a preview QR code and an upload screen.](https://assets.ai.engineer/sites/aiecode2025/sha256/77c1c95635ccb87c53180b6c5e4b8424bd010dc0d7b7556f6a26152e4fa3e7a7.webp)

Excel Agent: Capabilities and Preview 8:54 The Excel agent converts sheets into a normalized 2D format and answers questions over both original and normalized spreadsheets. The early-preview demo opens on a file-upload screen.

![The Excel agent slide accompanies a demo showing the source profit-and-loss spreadsheet.](https://assets.ai.engineer/sites/aiecode2025/sha256/3e33aee5976aa7ed9edca3e45616119b42ec9003338b83793d7582974bd7aa9a.webp)

Excel Demo: Source Spreadsheet 9:02 The demo shows a source profit-and-loss spreadsheet. The Excel agent transforms unnormalized sheets into a 2D format and supports questions over both the original and normalized versions; it is available in early preview.

![The Excel agent slide accompanies a demo showing processed rows and a CSV download option.](https://assets.ai.engineer/sites/aiecode2025/sha256/56639e7cbfaa9f6e93ef059e82a4aeeaf9acaeb2ab1e0067ff86e0b60e3a3b2c.webp)

Excel Demo: Normalized Output 9:09 The demo transforms a synthetic spreadsheet into a 2D table and offers a CSV download. The early-preview Excel agent also supports questions over spreadsheet cells.

![Bar chart compares Excel agent and code interpreter accuracy on complex financial sheets, with a human baseline near 90%.](https://assets.ai.engineer/sites/aiecode2025/sha256/7c9d997f66bbd5fd3e308dc10cc96ef8a3d52848a8d0b2bd75eafa16012d179e.webp)

Excel QA Benchmark 9:48 On a private dataset of synthetic Excel sheets, LlamaIndex’s agents scored around 95%, above the ~90% human baseline and both code interpreter comparisons.

![Excel pipeline uses reinforcement learning to understand sheet structure and specialized agents and tools for calculations.](https://assets.ai.engineer/sites/aiecode2025/sha256/f61096d63541725c957cbedac1e19e27d29b2540e06a51fc372cea215110a756.webp)

Special Release: Excel! 10:15 The Excel pipeline uses reinforcement learning to adapt to a sheet’s format and build a semantic map. Specialized agents then use tools over that map for arithmetic and data aggregation.

![Title slide for Agent Design Patterns: From Assistant to Automation UX, with an agent and interface illustration.](https://assets.ai.engineer/sites/aiecode2025/sha256/0529e5fd23bb424e412df3bb5503f8b4e70c6fc1b9838388ddd5e44bad8f0e11.webp)

Agent Design Patterns 11:17 Agent architectures range from explicitly defined control flows to unconstrained loops that receive tools and run.

![Assistant UX uses chat-oriented interaction, natural language or files, and human guidance to produce information or a knowledge artifact.](https://assets.ai.engineer/sites/aiecode2025/sha256/e0063f897742eb7818380a2c6a2ade244329b55358ded5bd404393ef44e55efe.webp)

Assistant UX 11:46 A human guides the agent through steps while the agent cycles through tools, producing synthesized information or a knowledge artifact.

![Assistant UX use cases include financial due diligence, customer support, and workplace search, alongside a report-generation demonstration.](https://assets.ai.engineer/sites/aiecode2025/sha256/6f90c2f229ffb438146ea47669a159d32136ec5dcdb7c4a0501cbb5d15b731b8.webp)

Assistant UX Use Cases 12:32 Assistant use cases include financial due diligence, customer support, and workplace search. The demo shows a user entering a request for a report about Tesla finance.

![Properties of batch document automation alongside a flow from documents through extraction, agents, tools, human review, and output.](https://assets.ai.engineer/sites/aiecode2025/sha256/18c6ba1f587324997f2bc4bc48946b09e73b2bf2c8d500c77d83fcc07c01a48b.webp)

Automation UX: Agentic Document Workflows 12:40 Document batches go through extraction and human review to produce structured results. Agents interact with tools during processing, with less human involvement at each step.

![Automation use cases include financial data normalization, datasheet extraction, patient record extraction, and invoice reconciliation.](https://assets.ai.engineer/sites/aiecode2025/sha256/13354ab1889150e428e511c25f71bc6428a34f4b550dd98c68771202be2c0243.webp)

Automation UX: Use Cases 13:35 Document automation spans financial data normalization, datasheet and patient record extraction, and invoice reconciliation. The speaker points to the open-source Invoice Reconciler example but skips the video.

![An invoice reconciliation application displays a list of contracts within a video on the automation use-case slide.](https://assets.ai.engineer/sites/aiecode2025/sha256/e31395159b3ff5fa2338f1c6a699a3d05425a9c12eab49e5d7c1e2d84e06c14b.webp)

Invoice Reconciliation Demo 13:46 The presenter skips a video of the invoice reconciler, an open-source example by Laurie Voss. The visible demo shows a list of contracts in the application.

![A diagram connects data to background automation agents and tools used by assistant agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/9440f696bfceb4e88baf71b1067ccf5a9fededcd47e78db94037adc03225cacb.webp)

Agent Backend and Frontend 14:00 Automation agents process data in the background and can provide tools for assistant agents, which serve as the human-facing interface.

![Section title introducing real-world document workflow automation use cases.](https://assets.ai.engineer/sites/aiecode2025/sha256/302f814eadb683849954c311cbbe277b3ea1f74c3e72852053f2a065b414ddd4.webp)

Document Agent Use Cases 14:59 The talk turns to real-world examples of document agents automating knowledge work.

![Carlyle use case showing Excel and PDF processing feeding retrieval tools and a due diligence copilot.](https://assets.ai.engineer/sites/aiecode2025/sha256/d32dbc49c47b4509b9fb0ac91deac0f884f36af52b1007025666723820f8f4be.webp)

Financial Due Diligence 15:12 Carlyle’s leveraged buyout workflow pairs automation with an analyst copilot. Agents normalize spreadsheets and extract PDF data, with people reviewing the results. Analysts can then query the structured data and generate reports.

![CEMEX use case showing a document index and retrieval tools supporting domain-specific chatbots.](https://assets.ai.engineer/sites/aiecode2025/sha256/9106993ab95b3e96558516d5448a4ae4f1d03d893c88d046edb58e1cfae6b18e.webp)

Enterprise Search Chatbots 15:58 CEMEX indexes SharePoint documents for specialized chatbots covering service, safety and technical datasheets. The bots break questions into smaller searches. CEMEX reports cutting setup for a new data and retrieval pipeline from weeks to minutes.

![Electronics datasheets flow through attribute extraction and an SQL tool to a design copilot.](https://assets.ai.engineer/sites/aiecode2025/sha256/eb778c9c440b28c09a49d9e2dbed5a1eb5d391bf0733518de8ad53d49223ffa1.webp)

Technical Datasheet Ingestion 16:28 An electronics company needs to standardize 100K+ parts across 30K+ datasheets from 300+ suppliers. The proposed workflow extracts attributes from diagrams, formulas and tables, checks them against company rules and puts the reviewed data in SQL for a design copilot.

![LlamaIndex platform overview with usage metrics and a grid of customer names and logos.](https://assets.ai.engineer/sites/aiecode2025/sha256/151c3480be9caa1c1e6ea4a2243a05c4edd12ab3a8d4034d264b792082e7b51e.webp)

The Leading Platform for Document AI 17:23 LlamaIndex closes by explaining how its focus has expanded from retrieval-augmented generation to automating document workflows. It reports 200M+ pages processed and says 300+ of the Fortune 500 use the platform.

Read the talk

## Building AI Agents That Automate Knowledge Work

Document automation needs more than retrieval: it needs tools that preserve document structure and workflows that connect analysis, human review, and action.

From a talk by [Jerry Liu](https://ai.engineer/speakers/jerry-liu)

Before you start: Familiarity with retrieval-augmented generation (RAG) and LLM tool calling will help you follow the architecture discussion.

At a glance

### Ideas worth remembering

- Semantic search can find relevant documents. Calculating aggregates across them requires extracting the data into a form the agent can query.
- Gaps in rows and columns can make a spreadsheet difficult to interpret as a table. LlamaIndex maps the sheet’s structure into specialized tools for normalization and question answering.
- A chat assistant can leave more decisions open because a person guides it. Background automation typically constrains the steps and waits for approval before sending results downstream.
- Structuring financial data in a background workflow lets analysts use a copilot to generate reports. Carlyle’s buyout workflow extracts data from spreadsheets, PDFs and presentations with human review.

01 [0:26 ↗](https://www.youtube.com/watch?v=jVGCulhBRZI&t=26s)

### Does knowledge work automation just mean RAG chatbots?

Increasing efficiency and improving decisions sound useful, but what does an agent actually do to deliver them? Does automating knowledge work mean building a RAG chatbot, or can it carry out the work that follows an answer? That is Jerry Liu’s opening question.

![Slide listing efficiency promises beside four vendor website screenshots and asking whether knowledge-work automation just means RAG chatbots.](https://ai.engineer/api/talk-essay-media/a1350972ca02ffc50e551c61f5f460c69165b6bc06e022f9129b0759d885e439)

Does knowledge-work automation just mean RAG chatbots?

The concrete setting is a worker reading documents to make decisions and take actions. Liu estimates that 90% of enterprise data lives in documents. Those documents include PDFs, PowerPoints, Word files, and spreadsheets: the material an investment banker or customer support worker must interpret before doing anything useful. Agents extend that sequence by analyzing large amounts of unstructured context, researching questions, synthesizing findings, and taking actions.

Two kinds of products follow from that possibility:

- **Assistive agents** help a human get information faster, usually through a chat interface.
- **Automation agents** perform routine tasks, potentially in the background, with less continuous human involvement.

Both work over knowledge, but they ask different things of the person using them.

[0:26](https://www.youtube.com/watch?v=jVGCulhBRZI&t=26s) [0:41](https://www.youtube.com/watch?v=jVGCulhBRZI&t=41s)

02 [2:20 ↗](https://www.youtube.com/watch?v=jVGCulhBRZI&t=140s)

### Tools expose capabilities; orchestration encodes the task

Either category needs two components: useful tools and an agent architecture. Tools connect the agent to external context and actions—the interface problem Liu associates with MCP and A2A. Orchestration determines how those capabilities serve the task. A general reasoning loop gives the model room to choose its next action; a constrained workflow expresses more of the business logic in explicit control flow.

**The document toolbox and the workflow solve different problems.** First, documents must become accessible through reliable operations. Then an architecture must coordinate those operations. The applications emerge from combining the two.

[2:20](https://www.youtube.com/watch?v=jVGCulhBRZI&t=140s) [2:32](https://www.youtube.com/watch?v=jVGCulhBRZI&t=152s)

03 [3:27 ↗](https://www.youtube.com/watch?v=jVGCulhBRZI&t=207s)

### Build the preprocessing layer behind the tools

A general interface such as Claude or ChatGPT still needs tools to interact with enterprise documents. Liu’s baseline here is **naive RAG**: retrieval followed by one-shot synthesis. A document agent needs that capability, but it may also need to locate a particular file, inspect its metadata, or manipulate it. Retrieval is one operation in a larger toolbox.

That toolbox depends on a preprocessing pipeline:

1. **Connect and synchronize.** Bring data from sources such as SharePoint, Google Drive, S3, and Confluence into an accessible representation. Synchronize permissions and metadata along with the content.
2. **Parse and extract.** Recover the meaning and structure of documents, including tables and charts.
3. **Index for the intended operations.** Store the resulting representations in a vector index, SQL tables, a graph database, or another suitable system.

The storage choice follows what the agent needs to do; a vector index is not the only possible destination.

Liu calls the resulting collection of interfaces a **Document MCP server**. Its purpose is broader than exposing a single retrieval endpoint:

| Operation | What it provides |
| --- | --- |
| Semantic search | Relevant content through fuzzy matching |
| File lookup | A file and its metadata |
| File manipulation | Operations on the files themselves |
| Structured querying | Aggregate insights over extracted data |

Processing and structuring the source material is what makes these interfaces useful. An agent cannot obtain dependable aggregate results merely because a tool has been given a convenient name.

[3:27](https://www.youtube.com/watch?v=jVGCulhBRZI&t=207s) [3:31](https://www.youtube.com/watch?v=jVGCulhBRZI&t=211s)

04 [5:56 ↗](https://www.youtube.com/watch?v=jVGCulhBRZI&t=356s)

### Preserve the structure that reasoning depends on

Complex documents are designed for human consumption. Embedded tables, charts, images, irregular layouts, headers, and footers all carry information that can disappear or become confused during parsing. If preprocessing damages that information, a stronger downstream model cannot reliably recover it. **Document understanding is part of the agent’s reasoning infrastructure.**

Traditional approaches often use task-specific models tuned for particular document classes. Language and vision models offer a more general starting point: even sending a screenshot of a PDF to a model can recover useful information. But Liu treats screenshot prompting as a baseline, not the complete solution. His approach interleaves traditional parsing with language and vision models, then spends additional test-time tokens on agentic validation and reasoning.

The parsing service described in the talk adapts models including **Claude Sonnet 3.5**, **Claude Sonnet 4**, **Gemini 2.5 Pro**, and **OpenAI GPT-4.1**. Liu claims its parsing modes outperform existing open-source and proprietary alternatives, but supplies no benchmark protocol or numerical results in this passage. The managed platform packages these capabilities as parsing, extraction, and indexing operations for the document toolbox.

[5:56](https://www.youtube.com/watch?v=jVGCulhBRZI&t=356s) [6:12](https://www.youtube.com/watch?v=jVGCulhBRZI&t=372s)

05 [8:15 ↗](https://www.youtube.com/watch?v=jVGCulhBRZI&t=495s)

### A spreadsheet is not necessarily a table

The [Spreadsheet Agent](https://www.llamaindex.ai/blog/introducing-the-spreadsheet-agent-in-private-preview) extends the toolbox to a familiar but difficult document format. Excel, Google Sheets, and Numbers contain much of the work people already do, yet a sheet need not be a clean two-dimensional table. The example in the talk has gaps in both rows and columns. Treating that arrangement as ordinary tabular data misses the structure that gives its cells meaning.

The agent transforms an unnormalized workbook into a normalized two-dimensional format and supports question answering over both the original and normalized versions. Described at the time as an early preview, it complements parsing, extraction, and indexing. The demonstration uploads a synthetic dataset, transforms it into a table, and then asks questions to obtain insights. The key work is understanding the spreadsheet’s semantic structure and making that understanding available through specialized tools.

For this task, Liu identifies an LLM with a code interpreter as the meaningful baseline, rather than RAG or text-to-CSV techniques. He reports the following approximate accuracy figures in the context of a private evaluation he describes as using synthetic Excel sheets:

| Approach | Reported accuracy |
| --- | --- |
| LLM with a code interpreter | Roughly 70–75% |
| LlamaIndex Excel agent | 95% |
| Human manual transformation | 90% |

These are reported evaluation results, not a general guarantee of spreadsheet performance. The talk does not give a sample size, a scoring definition, or a task breakdown that would isolate normalization accuracy from question answering.

![Bar chart comparing two LlamaIndex Excel agents with two OpenAI code interpreter configurations, with confidence intervals and a dashed human baseline at 90%.](https://ai.engineer/api/talk-essay-media/b612749b2b29e0afd59a97abfaa2401287e303cfdc105d5b7d6248a517ac34f1)

Excel agent and code interpreter benchmark results, with a human baseline.

[8:15](https://www.youtube.com/watch?v=jVGCulhBRZI&t=495s) [8:25](https://www.youtube.com/watch?v=jVGCulhBRZI&t=505s)

06 [10:17 ↗](https://www.youtube.com/watch?v=jVGCulhBRZI&t=617s)

### Turn spreadsheet structure into specialized tools

The mechanism begins with structure understanding. Liu describes using reinforcement learning and adapting to the document’s particular format to learn a **semantic map** of the sheet. He does not provide a training recipe or establish that the model learns new weights while processing each workbook. The useful architectural point is the intermediate representation: understand how the sheet is organized before asking an agent to operate on it.

That semantic map becomes a set of specialized tools supplied to the agent. Instead of discovering the entire structure and writing every operation from scratch, the agent reasons through capabilities derived from the map. General code generation remains a baseline that Liu expects to improve as models improve; the specialized tools help it handle spreadsheet structure in the meantime.

[10:17](https://www.youtube.com/watch?v=jVGCulhBRZI&t=617s) [10:28](https://www.youtube.com/watch?v=jVGCulhBRZI&t=628s)

07 [11:10 ↗](https://www.youtube.com/watch?v=jVGCulhBRZI&t=670s)

### Flexible assistants rely on human guidance

Once the document tools are available, the next decision is how much control flow to specify. At the constrained end, the application explicitly defines the steps. At the more open-ended end, it gives the model tools and lets it choose how to proceed. Liu places [ReAct](https://arxiv.org/abs/2210.03629), function calling, [CodeAct](https://arxiv.org/abs/2402.01030), and deep research in this latter family.

An assistant interface usually accepts natural-language input and either surfaces information or produces a unit of knowledge work. A flexible loop fits that interaction because the user can guide, correct, and coax the agent through the task. **More freedom for the agent can coexist with more human involvement.** The chat interface keeps the person available to steer execution, generalizing the familiar RAG chatbot into a broader working assistant.

[11:10](https://www.youtube.com/watch?v=jVGCulhBRZI&t=670s) [11:20](https://www.youtube.com/watch?v=jVGCulhBRZI&t=680s)

08 [12:41 ↗](https://www.youtube.com/watch?v=jVGCulhBRZI&t=761s)

### Constrain automation and preserve an approval boundary

Automation changes the interaction contract. Instead of helping a person obtain information one exchange at a time, the system processes a routine task through multiple steps. It can accept a batch of inputs, run in the background, or start when a person triggers it. Because the person is no longer steering every step, the architecture is usually more constrained.

Reduced involvement during execution does not mean removing review. Liu describes batch review near the end: the workflow produces structured results or decisions, and approval precedes routing to downstream systems through API integrations. That boundary separates a prepared result from an authorized external action.

Financial data normalization, datasheet extraction, invoice reconciliation, and contract review fit this pattern. Liu also points to Laurie Voss’s [Invoice Reconciler](https://github.com/run-llama/invoice-reconciler) as a community example, though he skips its video rather than demonstrating its implementation.

[12:41](https://www.youtube.com/watch?v=jVGCulhBRZI&t=761s) [12:51](https://www.youtube.com/watch?v=jVGCulhBRZI&t=771s)

09 [14:01 ↗](https://www.youtube.com/watch?v=jVGCulhBRZI&t=841s)

### Background automation can supply foreground assistants

The two interfaces can form layers of the same application. Automation runs in the background, performing extraction, transformation, structuring, and decisions, with human review still present. An assistant provides the foreground interaction over the resulting information.

This creates a useful composition: an automation pipeline processes unstructured context and exposes tools that a research assistant can use. The pipeline may itself need agentic reasoning to handle varied documents. But not every tool requires an agent; ordinary deterministic operations can remain ordinary tools. What matters is that the assistant receives usable capabilities over prepared data.

[14:01](https://www.youtube.com/watch?v=jVGCulhBRZI&t=841s) [14:15](https://www.youtube.com/watch?v=jVGCulhBRZI&t=855s)

10 [15:13 ↗](https://www.youtube.com/watch?v=jVGCulhBRZI&t=913s)

### Financial due diligence combines ingestion and a copilot

Liu’s Carlyle example combines both interfaces in a leveraged-buyout agent. The automation side ingests public and private financial material across Excel sheets, PDFs, and PowerPoints. Bespoke extraction algorithms turn those documents into structured information, with human review in the extraction process.

Only after that preparation does the analyst-facing copilot become useful. It works over the structured data to help teams obtain insights and generate reports. In this customer example, the assistant’s capabilities depend on the ingestion and review work behind it; the chat interface is the visible end of a larger document workflow.

[15:13](https://www.youtube.com/watch?v=jVGCulhBRZI&t=913s) [15:24](https://www.youtube.com/watch?v=jVGCulhBRZI&t=924s)

11 [15:59 ↗](https://www.youtube.com/watch?v=jVGCulhBRZI&t=959s)

### Enterprise search adds reasoning over collections

Enterprise search sits primarily on the assistant side. Define collections for different data sources, then provide task-specific agents over those collections. The reasoning layer expands retrieval into a process: break down the user’s query, research the relevant information, and synthesize an answer. The product still looks like a search or chat interface, but the work behind the response can involve several steps.

12 [16:30 ↗](https://www.youtube.com/watch?v=jVGCulhBRZI&t=990s)

### Datasheet ingestion turns business rules into structured output

The final example returns to automation: technical datasheet ingestion for an unnamed global electronics company. Historically, people had to process and review large numbers of these documents. The workflow encodes business-specific logic to parse each datasheet, extract the required information, match it against rules, and write structured results into SQL. The accompanying diagram connects datasheets to a LlamaCloud attribute extraction agent, a SQL tool, and a LlamaIndex design copilot.

![Workflow diagram for a global electronics company: datasheets flow into a LlamaCloud attribute extraction agent, then a SQL tool, and finally a LlamaIndex design copilot.](https://ai.engineer/api/talk-essay-media/06448c0c74e820fec55b8a629c0c195c4b6df824c16df5de9ec4fd2299074e43)

Technical datasheet ingestion connects attribute extraction, a SQL tool, and a design copilot.

Human review remains part of the workflow. Liu describes the potential to replace weeks of technical-writer work if the process can run end to end; he does not report a measured speedup. The substantive change is a complete path from source documents through business rules to structured output, with people reviewing the work instead of manually performing every extraction.

[16:30](https://www.youtube.com/watch?v=jVGCulhBRZI&t=990s) [16:42](https://www.youtube.com/watch?v=jVGCulhBRZI&t=1002s)

### Resources

#### From the talk

- [Introducing the Spreadsheet Agent](https://www.llamaindex.ai/blog/introducing-the-spreadsheet-agent-in-private-preview) Article [9:23](https://www.youtube.com/watch?v=jVGCulhBRZI&t=563s) 2025-06-05
	Launch article explaining spreadsheet normalization, semantic maps, specialized tools and the reported private evaluation.
- [LlamaIndex Invoice Reconciler](https://github.com/run-llama/invoice-reconciler) Repository [13:47](https://www.youtube.com/watch?v=jVGCulhBRZI&t=827s)
	Example application that matches invoices to contracts and flags discrepancies for review. Includes setup instructions and a warning about insecure demonstration credential storage.
- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) Paper [11:36](https://www.youtube.com/watch?v=jVGCulhBRZI&t=696s)
	Original research on interleaving reasoning with actions and observations.
- [Executable Code Actions Elicit Better LLM Agents](https://arxiv.org/abs/2402.01030) Paper [11:36](https://www.youtube.com/watch?v=jVGCulhBRZI&t=696s)
	Introduces CodeAct, using executable Python as an agent action space with interpreter feedback.

#### Updates since the talk

- [LLM APIs Are Not Complete Document Parsers](https://www.llamaindex.ai/blog/llm-apis-are-not-complete-document-parsers) Article 2025-07-24
	Liu's later explanation of hybrid document parsing, metadata preservation and operational requirements beyond screenshot prompting.

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=jVGCulhBRZI&t=0s) [upbeat music] Okay.

[0:15](https://www.youtube.com/watch?v=jVGCulhBRZI&t=15s) Hey, everyone. Uh, I'm Jerry, co-founder, CEO of LlamaIndex. It's great to be here. Um, and today my topic, uh, the talk ti-title is Building AI Agents that Actually Automate Knowledge Work.

[0:26](https://www.youtube.com/watch?v=jVGCulhBRZI&t=26s) So, basically, a big promise of AI agents these days is making knowledge workers more efficient. Um, I'm, I'm sure you've heard the, like, high-level business speak of this, um, and I copy and pasted a bunch of B2B SaaS vendors on the, on the right in terms of screenshots.

[0:41](https://www.youtube.com/watch?v=jVGCulhBRZI&t=41s) You know, increase operational efficiency, better decision-making through more data. But what does this actually mean, right? Does knowledge work automation actually just mean building RAG chatbots? And if not, what is the stack and what are the use cases that AI agents can actually do, um, in terms of automating knowledge work?

[0:59](https://www.youtube.com/watch?v=jVGCulhBRZI&t=59s) So, for us, a lot of our use cases and a lot of our core focus areas is basically automating knowledge work over unstructured data. Um, 90% of enterprise data lives within the form of documents, whether it is PDFs, PowerPoints, um, Word, and, uh, you know, as you'll soon see, Excel.

[1:17](https://www.youtube.com/watch?v=jVGCulhBRZI&t=77s) But humans, uh, have historically needed to basically read and write these types of docs, right? You have, you know, investment banker or someone, you know, kind of on the customer support side reviewing a lot of just unstructured data and using that documentation to basically make decisions and take actions.

[1:35](https://www.youtube.com/watch?v=jVGCulhBRZI&t=95s) For the first time, AI agents can actually reason and act over massive amounts of unstructured context tokens and, you know, do analysis, do research, syn-synthesize these insights, and actually take actions end to end.

[1:50](https://www.youtube.com/watch?v=jVGCulhBRZI&t=110s) And so for us, when we think about the use cases and the types of agents for automating knowledge work, they really fall into two main categories. There's what we call assistive agents, um, so those that are kind of more like a standard chat interface.

[2:03](https://www.youtube.com/watch?v=jVGCulhBRZI&t=123s) They help humans get more information faster. And then there's automation-type agents, agents that automate routine tasks, uh, can run in the background, maybe require a little bit less human-in-the-loop, and can take actions, um, that automate the routine operational stuff.

[2:20](https://www.youtube.com/watch?v=jVGCulhBRZI&t=140s) When we think about the stack that's required to actually build either the assistive or automation-type agents, there's two main components. There's really, really nice tools, um, and then there's a really nice agent architecture.

[2:32](https://www.youtube.com/watch?v=jVGCulhBRZI&t=152s) Uh, with MCP A2A these days, a lot of people are thinking about, "How do I build really nice tools that allow agents to interface with the external world to basically surface relevant context and let the agent take, uh, external actions?"

[2:45](https://www.youtube.com/watch?v=jVGCulhBRZI&t=165s) And a lot of the agent architecture, you know, there's very general reasoning loops as well, uh, as well as more constrained loops. It's basically, how do I encode the business logic, um, through an agentic workflow to help achieve the task?

[2:59](https://www.youtube.com/watch?v=jVGCulhBRZI&t=179s) So, for the purposes of this talk, we'll talk about three main things. Um, a lot of stuff to cover, so I'll probably, uh, pick up my clock speed a little bit.

[3:06](https://www.youtube.com/watch?v=jVGCulhBRZI&t=186s) But basically, there's building a document toolbox, um, which is how do I build really nice tools that allow, uh, you know, AI agents to interact with massive amounts of unstructured documents?

[3:15](https://www.youtube.com/watch?v=jVGCulhBRZI&t=195s) Um, two is agent design patterns. Um, so thinking about just at a high level the two categories of agents from assistance to automation. And three is bringing it together in terms of document agent use cases.

[3:27](https://www.youtube.com/watch?v=jVGCulhBRZI&t=207s) So first step is on building a document toolbox.

[3:31](https://www.youtube.com/watch?v=jVGCulhBRZI&t=211s) Basically, if you think about agents interacting with tools, um, and as LLMs get better, you're gonna have these very general front-end interfaces like Claude or ChatGPT. Um, agents need access to the right tools to basically interface with the external world.

[3:46](https://www.youtube.com/watch?v=jVGCulhBRZI&t=226s) And for the purposes of, you know, massive amounts of unstructured enterprise data, um, they basically need, uh, the right toolbox to interact with this data. It's basically a generalization beyond, uh, naive RAG, right?

[3:57](https://www.youtube.com/watch?v=jVGCulhBRZI&t=237s) RAG is just, uh, retrieval. I know this is a RAG workshop, um, but NAG-- RAG is just like retrieval and then one-shot synthesis. Um, a lot of what agents can do over your documents includes retrieval, but also includes other operations like file-based search, uh, manipulation, and more.

[4:14](https://www.youtube.com/watch?v=jVGCulhBRZI&t=254s) And one of the points I'm trying to make is that to basically create these tool interfaces in the first place, you need a really nice pre-processing layer. Um, so you need, you know, actual data connectors to your data sources, um, that basically sync data from your data source into a format that your agents can access.

[4:30](https://www.youtube.com/watch?v=jVGCulhBRZI&t=270s) Um, you know, could be SharePoint, Google Drive, S3, Confluence. It needs to sync permissions too, and the right metadata. You need the right document parsing and extraction piece. More on this in just a bit.

[4:41](https://www.youtube.com/watch?v=jVGCulhBRZI&t=281s) But you basically need actual, actually good understanding over your documents, over tables, charts, and more. And of course, you know, if you have a large collection of docs, you need it to index it in some way.

[4:52](https://www.youtube.com/watch?v=jVGCulhBRZI&t=292s) Um, it could be vector indexing into, you know, vector search. It could also be, uh, indexing into a SQL table. Uh, it could be GraphDBs. Uh, it could be anything.

[5:01](https://www.youtube.com/watch?v=jVGCulhBRZI&t=301s) So basically, uh, to ensure the data is high quality, you need this layer to actually process and stru-structure your documents and expose the right tool interfaces. In terms of the right tool interfaces, this is what I want to kind of, uh, define a term.

[5:14](https://www.youtube.com/watch?v=jVGCulhBRZI&t=314s) It's basically called like a Document MCP server. Um, again, it's like a generalization of this idea of RAG, right? If RAG is just one-shot vector retrieval, you kind of need like a set of tools, um, to basically equip an AI agent with, uh, to basically, uh, understand and manipulate different types of documents.

[5:33](https://www.youtube.com/watch?v=jVGCulhBRZI&t=333s) It could be, you know, doing semantic search to fuzzy find the relevant source of data. It could be file lookup to basically look up the right file metadata. Um, it could be manipulation to actually do operations on top of the files, and it could be structured querying, right?

[5:47](https://www.youtube.com/watch?v=jVGCulhBRZI&t=347s) Querying a, a more structured database to get aggregate insights over the types of data, um, that, that you've extracted out.

[5:56](https://www.youtube.com/watch?v=jVGCulhBRZI&t=356s) One, you know, top consideration, uh, when actually building this type of toolbox is, uh, complex documents. Uh, for those of you who follow our socials, we talk a lot about this type of issue where a lot of human knowledge is in the form of like really complicated PDFs, uh, and other formats too.

[6:12](https://www.youtube.com/watch?v=jVGCulhBRZI&t=372s) Embedded tables, charts, images, irregular layouts, headers, footers. This is typically stuff that's designed for human consumption and not machine consumption. And so, you know, if the documents are not processed correctly, no matter how good your LLM is, um, it will fail.

[6:26](https://www.youtube.com/watch?v=jVGCulhBRZI&t=386s) So we were probably one of the first people to actually realize that LLMs and LVMs could be used for document understanding. Um, if, uh, in contrast to more traditional techniques where you use kind of like hand-tuned and task-specific ML models to achieve, uh, kind of like document parsing over a specific class of documents, LLMs actually have a

[6:46](https://www.youtube.com/watch?v=jVGCulhBRZI&t=406s) much general layer of accuracy, um, that you can use to your advantage in just like understanding and inhaling any type of document with compli- uh, any type of complexity.

[6:56](https://www.youtube.com/watch?v=jVGCulhBRZI&t=416s) Um, ob-obviously, the baseline these days is you can just screenshot a PDF, feed it into ChatGPT or Claude. Um, it doesn't actually give you amazing accuracy, but it's a good start.

[7:06](https://www.youtube.com/watch?v=jVGCulhBRZI&t=426s) And so one of the kind of secret sauce like, uh, magic tricks we found was figuring out how to interleave LLMs and LVMs with more traditional parsing techniques and adding kind of test time tokens in terms of agentic validation and reasoning to really get a higher level of accuracy.

[7:23](https://www.youtube.com/watch?v=jVGCulhBRZI&t=443s) Um, and so, you know, we have a cloud service that does document parsing and is a core step of this document toolbox. Uh, we basically benchmarked, uh, our modes where we adapt, uh, you know, Sonnet 3.5, 4.0, uh, Gemini 2.5 Pro, 4.1 from OpenAI, and it basically outperforms all existing parsing benchmarks, um, and, and tools out there

[7:43](https://www.youtube.com/watch?v=jVGCulhBRZI&t=463s) in terms of open source to proprietary. Um, yeah.

[7:48](https://www.youtube.com/watch?v=jVGCulhBRZI&t=468s) So some of you might know us as a RAG framework. That's basically how we started. Um, you know, for those of you who don't know, we have this, uh, managed platform that is basically this gen AI native document toolbox.

[8:00](https://www.youtube.com/watch?v=jVGCulhBRZI&t=480s) Um, contains a lot of operations that you need to do on top of your docs. It could be document parsing, document extraction, uh, uses some of those, you know, kind of capabilities I just mentioned, and allows you to parse, extract, index data for all the set of tools I just mentioned.

[8:15](https://www.youtube.com/watch?v=jVGCulhBRZI&t=495s) One of the special releases that I actually wanna highlight today, um, and we just announced this in a blog post a few hours ago, is Excel capabilities to help complement this document toolbox.

[8:25](https://www.youtube.com/watch?v=jVGCulhBRZI&t=505s) A lot of knowledge work happens in Microsoft Excel and also Google Sheets and, you know, Numbers, and basically it's, uh, spreadsheets, right? But it's been unsolved by LLMs. Um, if you look at the document to the right, uh, neither RAG nor text to CSV techniques will actually work over this because it's not really a structured 2D

[8:44](https://www.youtube.com/watch?v=jVGCulhBRZI&t=524s) table. There's a bunch of gaps in the rows and gaps in the columns.

[8:49](https://www.youtube.com/watch?v=jVGCulhBRZI&t=529s) So we basically built an Excel agent, um, that's capable of taking unnormalized Excel spreadsheets and transforming them, um, into a normalized 2D format, and also allows you to do agentic QA, um, over, uh, both the unnormalized and normalized versions of the Excel spreadsheet.

[9:08](https://www.youtube.com/watch?v=jVGCulhBRZI&t=548s) Um, it's a pretty cool capability. I'll describe, uh, how it kinda works in just a bit. Um, but it's gonna complement our toolbox, right, in terms of, uh, more traditional document parsing, extraction, indexing, and it's available in, uh, early preview.

[9:23](https://www.youtube.com/watch?v=jVGCulhBRZI&t=563s) So if you just, uh, take a look at the video, it's also on our blog post. We basically uploaded that example synthetic dataset, transformed it into a 2D table, and you can also ask questions over it to basically get insights.

[9:35](https://www.youtube.com/watch?v=jVGCulhBRZI&t=575s) And it's really doing the heavy lifting of deeply understanding the semantic structure of the Excel spreadsheet, um, and then using that and plugging that in as specialized tools to an AI agent.

[9:47](https://www.youtube.com/watch?v=jVGCulhBRZI&t=587s) Um, the best baseline is not really RAG or text to CSV. Um, those both suck. Um, it's really just an LLM being able to write code. Um, so, uh, LLM with a code interpreter tool is a reasonable baseline, gets you to seventy, seventy-five percent accuracy.

[10:03](https://www.youtube.com/watch?v=jVGCulhBRZI&t=603s) Um, over like a private dataset of synthetic Excel sheets, uh, we basically were able to get this up to ninety-five percent. Um, it actually surpasses human baselines of ninety percent of a human trying to go and do the data transformation by hand.

[10:17](https://www.youtube.com/watch?v=jVGCulhBRZI&t=617s) Um, a brief note on how it works. Uh, it's a little bit technical, um, but, you know, more details are in the blog post. Um, first, we do some sort of structure understanding of the Excel spreadsheet.

[10:28](https://www.youtube.com/watch?v=jVGCulhBRZI&t=628s) So we do a little bit of RL, reinforcement learning. Um, you know, uh, we actually kind of adapt dynamically to the specific format of the document, um, and learn a semantic map of the sheet.

[10:41](https://www.youtube.com/watch?v=jVGCulhBRZI&t=641s) By learning a semantic map, uh, we can then translate this into, um, kind of a set of specialized tools that you provide to an agent. And so from an abstract perspective, you can kind of think about it as an agent could just write code from scratch.

[10:55](https://www.youtube.com/watch?v=jVGCulhBRZI&t=655s) Um, as LLMs get better, that will certainly become, um, an eas- like a, a kind of higher performing baseline. But in the meantime, we're helping it out by really providing, uh, a set of specialized tools over this semantic map, so it can reason over an Excel spreadsheet.

[11:10](https://www.youtube.com/watch?v=jVGCulhBRZI&t=670s) Great. Um, the next piece here is-- So we talked about a document toolbox. Uh, we talked about a lot of operations basically make this, uh, document toolbox really good and comprehensive.

[11:20](https://www.youtube.com/watch?v=jVGCulhBRZI&t=680s) So now that you plugged it into an agent, what are the different agent architectures and what are the use cases that are implied by them? Um, as many of you probably know from building agents yourselves, agent orchestration ranges from more constrained architectures to unconstrained architectures.

[11:36](https://www.youtube.com/watch?v=jVGCulhBRZI&t=696s) Um, constrained is basically you kind of more explicitly define the control flow. Unconstrained is like a ReAct loop, function calling, CodeAct, uh, whatever. You basically give it a set of tools and let it run.

[11:44](https://www.youtube.com/watch?v=jVGCulhBRZI&t=704s) Um, deep research is kind of the same thing.

[11:47](https://www.youtube.com/watch?v=jVGCulhBRZI&t=707s) Um, for us, we basically noticed there's two main categories of UXs. Um, there's more assistant-based UXs that can basically surface information and, um, help a human surface information or produce some unit of knowledge work through usually a chat-based interface.

[12:03](https://www.youtube.com/watch?v=jVGCulhBRZI&t=723s) It's usually chat-oriented, the input's natural language. Um, the architecture is a little bit more unconstrained. You know, it's basically a ReAct loop over some set of tools. Um, and it's inherently both unconstrained, but also with a higher degree of human-in-the-loop.

[12:18](https://www.youtube.com/watch?v=jVGCulhBRZI&t=738s) So the goal is, or the expectation is that the human is supposed to kind of guide and coax the agent, uh, along the steps of the process to basically achieve the task at hand.

[12:30](https://www.youtube.com/watch?v=jVGCulhBRZI&t=750s) There's a-- I mean, there's-- I'm sure many of you have built these types of use cases, and so this is just a very small subset. Um, but it's basically just, you know, your, uh, generalization of a, of a RAG chatbot.

[12:41](https://www.youtube.com/watch?v=jVGCulhBRZI&t=761s) There's a second category of use cases that I think is interesting, and I think a lot of folks are actually starting to build more into this space, which is, um, this automation interface.

[12:51](https://www.youtube.com/watch?v=jVGCulhBRZI&t=771s) So being able to actually, instead of, uh, providing some assistant or copilot to help a human get more information, um, processing routine tasks in a multi-step end-to-end manner. And usually, the architecture is a little bit different.

[13:05](https://www.youtube.com/watch?v=jVGCulhBRZI&t=785s) Um, it takes in some batch of inputs. Uh, it can run in the background, or it could be triggered ad hoc by the human. Um, the architecture is a little bit more constrained, which kinda makes sense, right?

[13:15](https://www.youtube.com/watch?v=jVGCulhBRZI&t=795s) If you want this thing to run more end-to-end, um, you need it to not just go off the rails. Um, and there's usually a little bit less human-in-the-loop at every step of the process, and usually some sort of like batch review in the end.

[13:27](https://www.youtube.com/watch?v=jVGCulhBRZI&t=807s) And the output is like structured results, integration with APIs, uh, decision-making. After approval, it'll just go route to the downstream systems.

[13:36](https://www.youtube.com/watch?v=jVGCulhBRZI&t=816s) Some of the use cases here include, you know, financial data normalization, datasheet extraction, invoice reconciliation, contract review, and more.

[13:47](https://www.youtube.com/watch?v=jVGCulhBRZI&t=827s) Um, I'll skip this video, but you know, there's some fun example of some community-based open source repos we built in this area, like the invoice reconciler by Laurie Voss.

[14:01](https://www.youtube.com/watch?v=jVGCulhBRZI&t=841s) A kind of general idea that we've em-em-emer-- that has emerged, and we've noticed as a pattern is, you know, oftentimes the automation agents can serve as a back end because it runs in the background, you know, can do the data ETL transformation.

[14:15](https://www.youtube.com/watch?v=jVGCulhBRZI&t=855s) There's still human-in-the-loop, but it's kind of the doing the thing where it needs to process and structure a lot of data, um, and do decisions in the background. And then assistant agents are kind of more front-end facing, right?

[14:27](https://www.youtube.com/watch?v=jVGCulhBRZI&t=867s) And so automation agents can structure, process your data, and provide the right tool interfaces, um, for assistant agents. Not every tool depends on agentic reasoning, but for a lot of these use cases, like for a very generalized data pipeline, um, where you're processing a lot of unstructured context, you might have automation agents go in and process your

[14:47](https://www.youtube.com/watch?v=jVGCulhBRZI&t=887s) data, provide the right tools for some sort of more, uh, research user-facing interface.

[14:56](https://www.youtube.com/watch?v=jVGCulhBRZI&t=896s) So we talked about building a document toolbox. We talked about, you know, the, the, the different categories of agentic architectures. And putting it together, um, here are some real-world use cases of document agents, and these are basically examples of agents that actually help automate different types of knowledge work.

[15:13](https://www.youtube.com/watch?v=jVGCulhBRZI&t=913s) So one of our favorite examples is a combination of both automation and assistant UXs for financial due diligence. Um, Carlyle is one of our, uh, favorite customers and, and partners.

[15:24](https://www.youtube.com/watch?v=jVGCulhBRZI&t=924s) Um, you know, they basically used, uh, some of the core capabilities that we have to build an end-to-end leveraged buyout agent. Um, you know, uh, it requires an automation interface to inhale massive amounts of unstructured public and private financial data, um, Excel sheets, PDFs, PowerPoints, go through some bespoke extraction algorithms with human-in-the-loop review.

[15:47](https://www.youtube.com/watch?v=jVGCulhBRZI&t=947s) And then once that data is actually structured in the right format, providing a copilot interface, uh, for the analyst teams to actually both get insights and generate reports over that data.

[15:59](https://www.youtube.com/watch?v=jVGCulhBRZI&t=959s) If you look at any enterprise search use case, that typically falls within the assistant UX. Um, Semux is one of our favorite, uh, customers in this space, where, you know, just being able to define a lot of different collections to different sources of data and providing more task-specific, specialized agentic RAG chatbots over your data, right?

[16:18](https://www.youtube.com/watch?v=jVGCulhBRZI&t=978s) Um, you know, it's basically a RAG, but you add like an agentic reasoning layer on top so that you can basically break down user queries, do research, and answer the question at hand.

[16:30](https://www.youtube.com/watch?v=jVGCulhBRZI&t=990s) And on the pure automation UX side, uh, we notice a lot of kind of use cases popping up around automa-automation and efficiency. And so one example is actually technical datasheet ingestion.

[16:42](https://www.youtube.com/watch?v=jVGCulhBRZI&t=1002s) Um, you know, we're working with a global electronics company. They have a lot of data sheets, uh, that need to be automatically processed and reviewed, and historically, it's taken a lot of human effort to actually do this.

[16:54](https://www.youtube.com/watch?v=jVGCulhBRZI&t=1014s) Um, so by creating the right end-to-end automation agent, you can basically encode the business-specific logic for parsing these types of documents, extracting out the right pieces of information, matching it against specific rules, and outputting the structured data into SQL.

[17:11](https://www.youtube.com/watch?v=jVGCulhBRZI&t=1031s) There's human-in-the-loop review, um, but if we're actually able to do this end-to-end, it transforms weeks of just like, you know, technical writer work, um, into an automated extraction interface.

[17:24](https://www.youtube.com/watch?v=jVGCulhBRZI&t=1044s) So that's basically it. Um, you know, for those of you who are less familiar, LlamaIndex is, uh, the most accurate, customizable platform for automating your document workflows with agentic AI.

[17:34](https://www.youtube.com/watch?v=jVGCulhBRZI&t=1054s) Um, our mission statement's evolved a little bit since the past few years. We're, uh, we're a very broad horizontal, uh, framework, oftentimes focused on RAG. Um, but if you're interested in some of the capabilities, uh, come talk to us, and then please come check us out at booth G11.

[17:48](https://www.youtube.com/watch?v=jVGCulhBRZI&t=1068s) Thank you. [audience applauding] [upbeat music]
