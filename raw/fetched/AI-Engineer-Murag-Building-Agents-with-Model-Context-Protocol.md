---
title: "Building (Agents) with Model Context Protocol"
description: Mahesh Murag 的工作坊說明 MCP 如何標準化工具與資料存取、劃分模型、應用與使用者的控制權，以及未解的安全與治理問題
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/kQmXtrmQ5Zg-building-agents-with-mcp
published: 2025-03-02
tags:
  - mcp
  - ai-agent
---

> [影片](https://www.youtube.com/watch?v=kQmXtrmQ5Zg)，上架日以台灣時間計。場次：AI Engineer Summit 2025（2025-02-19 至 2025-02-22）。AI Engineer 官方閱讀頁由 defuddle 轉存，Related talks 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://assets.ai.engineer/sites/aiecode2025/knowledge-corpus/objects/sha256/8f/8f6797f684437dfad0367883cdf4785704f63889e3605c73145d540e28ebebc4.json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/kQmXtrmQ5Zg/hqdefault.jpg)

## Slide chapters

50 slide and demo groups · Timestamps are approximate.

![Anthropic title slide introducing Model Context Protocol and integrating LLMs with tools and data.](https://assets.ai.engineer/sites/aiecode2025/sha256/688e3be25c31fa507f4afde59d8daab9a60599f1ba231536560a75ff1baad98c.webp)

Model Context Protocol 0:13 Mahesh Murag introduces MCP for integrating LLMs with tools and data, and outlines the talk’s coverage of its philosophy, adoption patterns, and roadmap.

![Models are only as good as the context provided to them.](https://assets.ai.engineer/sites/aiecode2025/sha256/0fcb9329c5be49886f65ae90db60e3e4c35d22283f59d3ce4bb34a29bf014de4.webp)

Motivation 1:14 Murag traces MCP’s motivation to a shift from manually pasting context into chatbots to giving models hooks into data and context, making systems more powerful and personalized.

![MCP connects AI apps and agents with tools and data sources; a comparison shows the roles of APIs, LSP and MCP.](https://assets.ai.engineer/sites/aiecode2025/sha256/e1f41733aa1d0afc2acc2ec6f92dce6b9149821e12a24c9830abd5f361819870.webp)

What is the Model Context Protocol? 1:53 Like APIs for web backends and LSP for coding tools, MCP standardizes how AI applications interact with external systems through prompts, tools, and resources.

![Three AI applications each use separate custom implementations, prompt logic, tool calls and data access.](https://assets.ai.engineer/sites/aiecode2025/sha256/bf8fd9a87804f11d239db176aef2ad200a69fbcc0f0d2e9d6059856af31840b9.webp)

Without MCP: Fragmented AI Development 3:26 Anthropic saw teams build separate integrations: each AI app had its own implementation, prompt logic, tool calls and data access.

![MCP clients connect through database, CRM and version control servers to their respective systems.](https://assets.ai.engineer/sites/aiecode2025/sha256/c86696d76b895fd9ecca8fe195d804e5ddaf9eaa0d383f587eb6c4149c34d125.webp)

With MCP: Standardized AI Development 4:15 MCP clients connect through specialized servers to databases, CRM systems, and version control software. Each server exposes operations such as fetching data, managing contacts, or committing changes.

![MCP benefits for application developers, tool developers, end users, and enterprises.](https://assets.ai.engineer/sites/aiecode2025/sha256/12e13bd1eea0d9bf6df2e14e02200e82f9554e65a824cc486cc7eccb6283d486.webp)

With MCP: Standardized AI Development 5:30 MCP aims to give clients and servers a shared integration layer. In an enterprise, one team can maintain a data interface as an MCP server for other teams to use in their AI apps.

![MCP ecosystem participants include AI applications, server builders, enterprises, and open-source contributors. An audio-dropped notice overlays the top.](https://assets.ai.engineer/sites/aiecode2025/sha256/06a1daf7ae56914b4c38638caf3501d2570b7e6ff822d8a63d526fb359053645.webp)

The MCP Ecosystem is Growing Fast 8:00 IDE agents use MCP to bring in context from external systems such as GitHub and documentation sites. The speaker estimates about 1,100 community-built servers have been published open source.

![Section title: Building with MCP, with a confidential label in the footer.](https://assets.ai.engineer/sites/aiecode2025/sha256/622159747757b851f684c4a723afcbcbcf6479c732337357b3e2e67c18ad25da.webp)

Building with MCP 9:37 The talk turns to what it means to build with MCP and the protocol’s core concepts.

![An MCP client and server exchange tools, resources, and prompts; examples show how each primitive is controlled and used.](https://assets.ai.engineer/sites/aiecode2025/sha256/036ac769872e5922a73815d80e7756ac403b9e65010835086b078413f8198b7f.webp)

MCP Deep-Dive 9:47 An MCP server exposes tools, resources, and prompts to a client. The model invokes tools, the application controls resources, and users invoke predefined prompts.

![A desktop assistant begins analyzing repository issues beside a GitHub issue list.](https://assets.ai.engineer/sites/aiecode2025/sha256/1039f8df35b1acd67d86ceadcdb6e26b6088c4e766f3cca473e85c597aebbb95.webp)

MCP in Action: Issue Triage Request 22:50 In Claude for Desktop, an MCP client, the presenter asks Claude to identify high-priority issues in the Anthropic Python SDK repository. The repository’s open issue list appears alongside the request.

![A desktop assistant displays an issue-list tool result and starts prioritizing issues beside a GitHub issue list.](https://assets.ai.engineer/sites/aiecode2025/sha256/97c2d55daf0b7c433ccdc7ac2accdf3189e244e2f2c0d092dbbe63f5b0097905.webp)

MCP in Action: Issue Analysis 22:56 Claude for Desktop calls a GitHub issue-listing tool and begins prioritizing the Python SDK’s open issues, starting with API error handling.

![Claude displays prioritized SDK issues beside a GitHub issues list.](https://assets.ai.engineer/sites/aiecode2025/sha256/e3812f151aa876340ea9e64b9f69a143ed8182359ea6d9c65cc105c8c4c4f963.webp)

MCP in Action: Prioritizing Issues 23:47 Claude ranks GitHub SDK issues, then the user asks it to add the top three to an Asana project. The speaker says Claude uses prior context to help choose priorities.

![Claude begins listing Asana workspaces while the GitHub issues list remains visible.](https://assets.ai.engineer/sites/aiecode2025/sha256/78478de6e61b1210ac9dc5eca9dfad8cd1ce835c6937bcf09eac51c63ee7b267.webp)

MCP in Action: Finding a Workspace 24:15 Asked to add the top three priority issues to an unnamed Asana project, Claude begins by listing available workspaces while the GitHub issues remain visible.

![Claude creates an SDK issue task alongside the Asana project list.](https://assets.ai.engineer/sites/aiecode2025/sha256/22586533849f24d2cc918129a592ea8fa03baac2f0aa199e56c7d9e4c37ba0d6.webp)

MCP in Action: Creating a Task 24:33 Claude finds the Asana project by listing workspaces and searching projects, then creates an API error handling task that appears in the project list.

![Claude lists three priority issues while their tasks appear in Asana.](https://assets.ai.engineer/sites/aiecode2025/sha256/70b24c2195a864f8a621a7e160773ffe3cb6d47f3422da0e071506a7390969dd.webp)

MCP in Action: Adding Prioritized Tasks 24:42 Claude searches Asana workspaces and projects, then creates priority tasks. The project list shows fixes for error codes and a dependency alongside prompt caching.

![Claude confirms an assignment and due-date change beside the updated Asana task list.](https://assets.ai.engineer/sites/aiecode2025/sha256/7cbb4ff4b082512c55835d4a11ec145e4767ab10753cec1d08efaf2d71dcc280.webp)

MCP in Action 25:23 Claude summarizes three prioritized Asana tasks, then assigns the prompt caching task to Mahesh Murag and changes its deadline to one week. The updated assignment and date appear in Asana.

![Windsurf uses maps and pizza-ordering tools to complete a delivery request.](https://assets.ai.engineer/sites/aiecode2025/sha256/b085761a08f8ccf284e427f3e150b6cf67bd9b7c3c3fdee97b25f179525a2c74.webp)

MCP in Action: Windsurf tools 25:54 One pizza request triggers two MCP tools in Windsurf. Cascade looks up the Exafunction office with Google Maps, passes the Mountain View address to the pizza-ordering tool, then reports an estimated delivery time of about 25 minutes.

![An LLM connects input and output with retrieval, tools, and memory.](https://assets.ai.engineer/sites/aiecode2025/sha256/87d2d6f38a2778c7c4b6a35bd4a4f609097b8acd010d4b87908906c630585697.webp)

Building Effective Agents with MCP 27:10 An augmented LLM connects input and output to retrieval, tools, and memory. MCP standardizes those connections so agents can query data, call tools, and maintain state.

![A code editor shows definitions for research and fact-checking agents and their server connections.](https://assets.ai.engineer/sites/aiecode2025/sha256/6a288bb41531c6ad3b5e2a055fbd4b593064298740bb36258294b07cb4b08b20.webp)

Research and fact-checking agents 30:35 The Python demo defines a search agent to collect up to 10 sources and a fact checker to cross-reference claims. Both connect to Brave, fetch, and filesystem servers.

![A task file requests a sourced report on quantum computing's impact on cybersecurity.](https://assets.ai.engineer/sites/aiecode2025/sha256/7e11e589f7e2f4f74fc54e8c0be294c88732884151190364b2c424cb9b596117.webp)

Quantum computing cybersecurity research task 30:56 The task file asks the agent to research encryption threats, quantum-resistant cryptography, timelines and industry preparations, then synthesize authoritative sources into a cited report.

![Code defining a web research agent that gathers sources and saves them to the filesystem.](https://assets.ai.engineer/sites/aiecode2025/sha256/5826811a5f97fa4b99237314e3665100a6c0046979bf8ed2b633f1a9934e55e8.webp)

Research agent 31:29 The searcher gets three MCP servers by name. Brave finds sources, Fetch retrieves their contents, and the filesystem lets the agent save up to 10 sources. Its instructions also call for a structured summary with source URLs.

![Code defining a fact-checking agent and beginning a report-writer definition.](https://assets.ai.engineer/sites/aiecode2025/sha256/703218273ee8b096bdf86967d976ff85d5ac9652595de57f05ca3abceb837a72.webp)

Fact-checker agent 32:04 The fact-checker uses the same Brave, Fetch and filesystem servers as the searcher. Its instructions change the job to cross-checking claims, verifying dates and statistics, and flagging contradictions in the research.

![Code defining a report writer and reading the research task from a file.](https://assets.ai.engineer/sites/aiecode2025/sha256/7a96b18a53631846e51877eeae486ce8285075c6feb46d88a44375f18c76a3a2.webp)

Report-writer agent 32:19 The writer gets only the filesystem and Fetch servers. It draws on the research and fact-checking to produce a formatted report with citations and save it to disk. The Python code then reads the research assignment from task.md.

![Code configuring an orchestrator with the research, fact-checking, and writing agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/0ecfd5706bd0688bc054ae0233049997fef367dae859adeaca23e279bb433f3d.webp)

Research orchestrator 32:40 The orchestrator takes the assignment from task.md and builds a full plan around three available agents, the searcher, fact-checker and writer. The code sets a five-iteration limit and specifies output/execution\_plan.md for the plan.

![A code editor shows searcher tasks for researching quantum computing and cybersecurity.](https://assets.ai.engineer/sites/aiecode2025/sha256/d8df90c2fd75f62a78f7abd0d9644724d96f768362ea251b7353197fba2733ee.webp)

Research execution plan 33:26 The first step assigns three tasks to the same searcher. It will gather sources on quantum threats to encryption, investigate quantum-resistant cryptography, and collect timeline predictions and evidence of how industry is preparing.

![A code editor shows fact-checker tasks for validating claims, timelines, and proposed solutions.](https://assets.ai.engineer/sites/aiecode2025/sha256/f1efc905788935304698290380d18a9aff12032e1728fbe99bdfb8cce5a9e9bf.webp)

Fact-Checking Plan 33:33 Before the writer takes over, the plan asks the fact-checker to cross-reference claims about quantum computing and encryption, compare forecasts and industry statistics across sources, and validate the technical details of proposed solutions.

![A code editor shows writer tasks for analyzing threats, documenting solutions, and making recommendations.](https://assets.ai.engineer/sites/aiecode2025/sha256/44aff0dfa2d3440904ea1068aacd76d9e229f572e6613d2d4da1f8491c156a58.webp)

Report-Writing Plan 33:40 The plan asks the writer to analyze threats to current encryption, document how far quantum-resistant solutions have progressed, and recommend actions for different sectors. Saving the formatted report is a separate step.

![Python code defines a report writer agent, its instructions, and its available servers.](https://assets.ai.engineer/sites/aiecode2025/sha256/8d6c818fe1f32399b1e341c02935e32a99b89ec596a34d0cb95ac62df860ffec.webp)

Writer Agent Configuration 33:48 The writer gets its assignment and its tools in one Python definition. Its instructions call for a clear, well-structured report with citations, and its MCP server list gives it access to fetch and the filesystem.

![Windsurf shows agent code and a terminal result about Kyber.](https://assets.ai.engineer/sites/aiecode2025/sha256/60177933620f39ea2bce2b0334c00ecc64788dcd545883440cce82ba1f3e1c23.webp)

Research workflow output 34:39 The running search returns a Reddit question about quantum threats to cryptography, then a result from the Kyber project. Above the terminal, the fact-checking instructions tell the next agent to cross-reference claims and flag contradictions.

![Windsurf shows agent code and a terminal search request for quantum-resistant cryptography recommendations.](https://assets.ai.engineer/sites/aiecode2025/sha256/e4d30080adc285deb80a04c3922b40a990f8471140672419fa054a6a09eca8c8.webp)

Agent search tool call 34:44 The terminal shows the agent calling brave\_web\_search for the most recent NIST report on quantum-resistant cryptography. It requests 10 results through an MCP server that the presenter says the community built.

![Windsurf shows agent code and a terminal message confirming that a report file was written.](https://assets.ai.engineer/sites/aiecode2025/sha256/d6f315ed1cc2d486f30ce1b05b2f10df201780fd34926ec178e2472ad9984c59.webp)

Report written 34:52 The terminal confirms that the workflow saved a draft to output/quantum\_security\_report.md. The presenter says the agents will keep working on it in the background.

![Windsurf shows an expanded output folder containing research sources and a report, alongside the write confirmation.](https://assets.ai.engineer/sites/aiecode2025/sha256/073b656fb779244cb8f2c51212a8c2b9daef4bf8bbf4f963a8f3a8bda4d820ac.webp)

Generated sources and report 35:17 Expanding output reveals four research files under sources, including kyber\_research.txt. The Markdown report sits alongside that folder, so the presenter can open the draft separately from the material the searcher collected.

![Windsurf displays the title and executive summary of a generated report on quantum computing and cybersecurity.](https://assets.ai.engineer/sites/aiecode2025/sha256/c29d98782488e92c73cf90a882eb7c563470579dce96e3e92b2bbae7fb9a3b25.webp)

Quantum security report 35:23 The presenter opens the generated Markdown draft. Its executive summary estimates that quantum computing could break widely used encryption methods within the next 5–15 years and introduces recommendations for organizations to reduce that risk.

![Windsurf displays a quantum cybersecurity report and terminal recommendations for cryptographic planning and transition.](https://assets.ai.engineer/sites/aiecode2025/sha256/0cba2999337f62d84090f012353f41d450c6e483feecbfb40e04907fd1393a2b.webp)

Quantum cybersecurity research report 36:50 The research agent reports finishing while the plan still shows In Progress. The final terminal output records 149.06 seconds of research and recommends planning a gradual transition to quantum-resistant technologies while monitoring developments.

![Python code defines a search agent with research instructions and access to search, fetch, and filesystem servers.](https://assets.ai.engineer/sites/aiecode2025/sha256/108884122b2ae3e0384851f727d7bac1e82f70e8c52828722b36b8cedd85a2be.webp)

Research agent definition 38:44 The searcher gets three MCP servers and a concrete assignment. It must find authoritative sources, visit promising URLs, summarize its findings with citations and save up to 10 sources individually. The framework runs the agent loop.

![Code configures an orchestrator with search, fact-checking, and report-writing agents, then runs a research task.](https://assets.ai.engineer/sites/aiecode2025/sha256/7eda57ef3b087c9b8957f94023386f474be3d69beda8d7880c96e1c2f1d66780.webp)

Research agent orchestration 40:05 The script reads task.md before creating the orchestrator, then passes it the file’s contents via message=task. The orchestrator has up to five iterations to coordinate a searcher, a fact-checker, and a report writer.

![A structured plan assigns quantum cybersecurity research and verification tasks to agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/6d988d3612db1fd12072c2ca822ef3fcc42200d80d2030cb512e94edc40c7aff.webp)

Generated research plan 41:27 The plan gives the searcher three lines of inquiry into quantum computing and cybersecurity: threats to encryption, quantum-resistant cryptography, and industry timelines and preparations. The fact-checker then cross-references the technical claims.

![A browser displays a list of MCP server integrations, including Cloudflare and Stripe.](https://assets.ai.engineer/sites/aiecode2025/sha256/b89aa626d204b7b3a6f96fd39a9d168ebf13b260bbfc28340f48152137c8cce4.webp)

MCP server integrations 51:18 The MCP servers README pairs each integration with the actions it exposes. Cloudflare covers deploying and configuring resources, Grafana covers investigating incidents, and Stripe gives agents access to its API.

![A server requests inference from a client; sampling parameters include model preferences, system prompt, temperature, and maximum tokens.](https://assets.ai.engineer/sites/aiecode2025/sha256/3cb82efcc121169a78a10252f8d246e8c1a7d0fe9848b8efbd364f29f0263e33.webp)

Sampling 53:22 With MCP sampling, the server asks the client to run inference. The server can suggest a model, system prompt, temperature, and token limit while the user’s application retains control over security, privacy, and cost.

![A user and language model connect to a chain of components that each act as both client and server.](https://assets.ai.engineer/sites/aiecode2025/sha256/4343bfcd708a8ca7d46a49188b2da61e85ab41b9f25004d300da2da1420ed192.webp)

Composability 56:16 An MCP component can serve the application that calls it and act as a client when it calls the next component. The diagram repeats that arrangement three times, with requests and responses traveling along the chain.

![An application and LLM connect to an orchestrator agent, which connects to analysis, coding, and research agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/95bd313344444e27a22e0f7c9dd4067b3e539fa4b96dc4536fdf9edbcb138355.webp)

Building Effective Agents with MCP 1:11:39 The proposed design combines sampling and composability. An orchestrator serves the application and acts as a client to analysis, coding, and research agents. The application keeps control of inference across the chain.

![A slide introduces remote MCP servers and authentication with an embedded Inspector demo.](https://assets.ai.engineer/sites/aiecode2025/sha256/6ea0050e6f1b986f64fc69be016c7d5b6b8e854e396db6b969ec9fcc0c7ab8bf.webp)

Remote MCP Servers + Auth 1:13:28 A 22-second MCP Inspector demo introduces authentication for remote servers. It opens with SSE selected and a server URL entered. Inspector is still disconnected, with no requests or server notifications recorded.

![MCP Inspector shows SSE transport and a disconnected server connection.](https://assets.ai.engineer/sites/aiecode2025/sha256/87483a4cd8e793f49e5747f52c1e87b2da62abfd092df2137642e1fb393faf2c.webp)

Connecting to a remote MCP server 1:13:36 The presenter enters the URL for a Slack MCP server, selects SSE, and clicks Connect in Inspector. The screen still shows Disconnected. The presenter explains that the server then handles the OAuth 2.0 handshake with Slack.

![A Slack authorization screen lists the access requested by an MCP server.](https://assets.ai.engineer/sites/aiecode2025/sha256/6472ebfd9405666dabb6d658f634e04ef5d3a8bb97ad74446a2a49c3dfa4eb9b.webp)

Slack authorization 1:14:21 Slack spells out what the MCP server can read, including the user’s identity and messages in public and private channels. Once the user approves access in the browser, the server holds the OAuth token.

![Slack asks the user to grant an MCP server access to workspace information.](https://assets.ai.engineer/sites/aiecode2025/sha256/5c87fd2274b1fa6cd155f75d44d5360ebd5b8d392c136eeb1284cb3a9e50fcde.webp)

Slack authorization 1:18:16 Slack asks the user to allow or cancel access to the Development Environment workspace. Mahesh says the authorization flow already worked in Inspector at the time of the talk, while the spec was still in draft and SDK changes were pending.

![A registry API diagram illustrates discovery, centralization and verification of server metadata.](https://assets.ai.engineer/sites/aiecode2025/sha256/d46a0dc6b2dd7b54c8e787bcff959438f943a9d13cb19e415f1d754c67ff6ac3.webp)

An Official MCP Registry API 1:21:57 A proposed Registry API would give agents one place to discover and verify MCP servers across npm and PyPI. The sample records show which version each server runs and whether it communicates over stdio or SSE.

![An agent searches a registry for a Grafana server, invokes it and uses logs to suggest a fix.](https://assets.ai.engineer/sites/aiecode2025/sha256/9ecfa42aacb4f5276545155134169f6d623c8151f58c5d25176fd4da28540f68.webp)

An Official MCP Registry API: Agent Discovery 1:35:48 A user asks for a bug fix based on Grafana logs. In this example, the agent finds the official Grafana server in the registry, installs and invokes it, then queries the logs to suggest a fix. The agent chooses its tool as the task unfolds.

![A hypothetical Shopify example shows an agent discovering server metadata through a well-known file.](https://assets.ai.engineer/sites/aiecode2025/sha256/0d4f2e76d9707ba6fb17f6553aa1c6f072ab41941212f7a0b574721ca05876a3.webp)

Server Discovery 1:39:17 In this hypothetical example, an agent checks Shopify’s own domain for a.well-known/mcp.json file. The file would list store and admin servers, their endpoints, capabilities and OAuth requirements so the agent could connect and update the store.

![The slide lists connection lifetimes, streaming, namespacing and elicitation as further topics.](https://assets.ai.engineer/sites/aiecode2025/sha256/d8acfdf81a9a793853a8b0c9f59d606fd96905123adc12ad68791355e5067004.webp)

And a lot more 1:41:25 The MCP team was exploring how connections could become stateful, how servers could stream data to clients, and how to avoid naming conflicts across servers. Elicitation would let a server ask the user for missing context when it needs it.

![Closing slide invites contributions to open-source MCP and lists social contact links; one line is obscured.](https://assets.ai.engineer/sites/aiecode2025/sha256/c77c7b6fa051fd76dbec4c5f618581573620032b0b16b2433c956d3bb5000c2f.webp)

Keeping in Touch 1:43:48 Mahesh closes by inviting contributions to the open-source MCP project. He suggests reaching out on LinkedIn and jokes that he won’t reply on Twitter.

Read the talk

## Building Agents with Model Context Protocol: Context, Control, and Composable Capabilities

![Selected presentation frame from Building Agents with Model Context Protocol - Full Workshop with Mahesh Murag of Anthropic at 292 seconds](https://ai.engineer/api/talk-essay-media/29672628128da522f3058dc2937ec1ca2ce216b79f39fb8dc3faddf887c50f15)

Building Agents with Model Context Protocol: Context, Control, and Composable Capabilities

Mahesh Murag explains how Model Context Protocol standardizes access to tools and data, separates model, application, and user control, and creates a foundation for more capable agents while leaving important security, observability, and governance challenges unresolved.

From a talk by [Mahesh Murag](https://ai.engineer/speakers/mahesh-murag)

At a glance

### Ideas worth remembering

- **MCP standardizes the connection between AI clients and external systems**, reducing duplicated integrations while allowing specialized teams to own and maintain shared data or tool interfaces. [2:59](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=179s)
- **Tools, resources, and prompts divide control among the model, application, and user**; deterministic application behavior remains possible without placing every interaction inside an LLM loop. [9:40](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=580s)
- **MCP complements agent frameworks rather than replacing them**: frameworks still manage orchestration, context, memory, model choice, and iterative execution while MCP supplies interoperable capabilities. [16:52](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1012s)
- **Sampling and composability enable richer agent architectures**, but the protocol does not automatically solve error propagation, observability, debugging, or direct server-to-server data transfer. [53:01](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3181s)
- **Remote authorization increases the importance of server trust and governance** because the server holds the access token. Practices for permission elevation, least privilege and tool annotations are still evolving, as are some operational conventions. [1:08:17](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4097s)
- **Registries and service-owned discovery metadata could help agents find new tools**, but autonomous discovery requires verification, approved-server controls, version-aware evaluation, and clear separation between proposed capabilities and existing functionality. [1:20:21](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4821s)

01 [0:35 ↗](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=35s)

### Why agents need a shared context layer

![Selected presentation frame from Building Agents with Model Context Protocol - Full Workshop with Mahesh Murag of Anthropic at 131 seconds](https://ai.engineer/api/talk-essay-media/88b6ba6d81027caa6e574a78a843a5449e49f37cdbfe072ccb8579848d0b4421)

Why agents need a shared context layer

The starting point for **Model Context Protocol (MCP)** is that a model’s usefulness depends heavily on the context available to it. Earlier AI applications often required people to copy and paste information from other systems; more capable applications instead connect directly to relevant data and tools. MCP is presented as an open protocol for making those connections consistent across AI applications, agents, and external systems. [0:35](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=35s)

The design draws inspiration from **Language Server Protocol (LSP)**: a language server can be implemented once and used by compatible development environments rather than rebuilt separately for every editor. MCP applies the same interoperability idea to AI applications. Without a shared interface, each application or internal team may invent its own prompting, tool integration, data access, and permission patterns, producing an expensive many-to-many integration problem. [1:41](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=101s)

In this architecture, an **MCP client** connects to an **MCP server**, which exposes access to systems such as databases, Salesforce, local files, and Git. Application builders gain a reusable integration surface, while tool and API providers can publish one server for multiple compatible clients. Within an enterprise, a team responsible for a vector database or retrieval system can maintain its own server while other teams build applications against that shared interface, creating a separation of responsibilities resembling microservices. [4:16](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=256s)

02 [2:59 ↗](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=179s)

### Three primitives, three kinds of control

![Selected presentation frame from Building Agents with Model Context Protocol - Full Workshop with Mahesh Murag of Anthropic at 802 seconds](https://ai.engineer/api/talk-essay-media/32029570778d3306761783fff9c9d0336838fecd93877e821ac34fd8c21b1792)

Three primitives, three kinds of control

MCP organizes server capabilities into **tools, resources, and prompts**. Tools are **model-controlled**: the server describes available operations, and the model determines when an operation is appropriate. Those operations can retrieve information, update databases, write files, or take actions in external applications. Murag suggests tools are especially useful when the right moment to retrieve information is uncertain; if a database call should happen deterministically every time, the application can make that call directly instead. [2:59](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=179s)

Resources are **application-controlled** data such as files, images, text, or JSON. They can be static or generated dynamically using information from the user or client. Claude for Desktop presents resources as attachments that a person can select, while applications can also decide to attach relevant resources automatically. Resource subscriptions add another useful behavior: a server can notify a client when a resource changes so the application can refresh its state or inform the user. [10:43](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=643s)

Prompts are **user-controlled** templates for recurring interactions. Murag highlights Zed’s slash-command pattern, where a short command and pull-request identifier expand into a more complete instruction for the model. Teams can likewise encode preferred document-question-answering formats or transcript presentation rules as reusable server-provided prompts, leaving the user to decide when a particular workflow should run. [12:57](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=777s)

Although many capabilities could technically be represented as tools, the distinction is architectural: MCP is intended to coordinate the model, the application, and the user rather than route every decision through the model. Applications can invoke server functions deterministically without involving an LLM, and a tools-only agent may not need resources or prompts at all. Those additional primitives become more valuable when a user-facing interface needs to display plans, attach context, or offer explicit commands. [14:04](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=844s)

03 [16:52 ↗](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1012s)

### From interoperable tools to orchestrated agents

![Selected presentation frame from Building Agents with Model Context Protocol - Full Workshop with Mahesh Murag of Anthropic at 2075 seconds](https://ai.engineer/api/talk-essay-media/b4a2e28b65602e0976a9f2c7e9c73fc9cfdbeaaf953aedd5627dc7b09ae80cb7)

From interoperable tools to orchestrated agents

A practical demonstration combines **GitHub** and **Asana** through Claude for Desktop. Given a repository, the model selects a GitHub tool to list issues and summarizes or prioritizes them using other context available in the application. When asked to add high-priority issues to an Asana project, it discovers the relevant workspace and project before creating tasks. The important architectural point is that independently built servers can participate in one workflow while the client retains its own interaction design and contextual knowledge. [23:00](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1380s)

Murag describes an agent as an **augmented LLM running in a loop**. Retrieval, tools, and memory extend the model’s capabilities; the loop lets it pursue a goal, invoke an operation, inspect the result, and continue. MCP supplies a standardized connection to those capabilities, but it does not replace an agent framework’s responsibilities for orchestration, context management, memory, model selection, or the behavior of the loop itself. Existing frameworks can connect through adapters instead of requiring a complete redesign. [16:52](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1012s)

The **MCP-Agent** example, built around an open-source framework from Last Mile AI, divides a research task into a researcher, a fact-checker, and a report writer. The first two receive access to Brave, Fetch, and FileSystem servers, while the writer receives FileSystem and Fetch without the search capability. An orchestrator creates a plan, assigns steps to the appropriate sub-agents, and combines their work. This demonstrates capability assignment by role and lets the application developer concentrate on the task and coordination rather than implementing every underlying integration. [29:39](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1779s)

This separation does not eliminate practical design choices. Builders still decide which model fits a task, how to compress or summarize growing context, whether multiple agents run sequentially or in parallel, and how results reach the user. Tool catalogs also introduce context pressure: Murag describes practical limits in terms of dozens or hundreds of tools and proposes searching over tool descriptions or progressively exposing hierarchical tool groups instead of placing thousands of tools directly in the prompt. [36:32](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2192s)

### Role-specific research orchestration

**Orchestrator** Plans and assigns work

**Researcher** Brave, Fetch, FileSystem

**Fact-checker** Brave, Fetch, FileSystem

**Report writer** Fetch and FileSystem

An orchestrator plans sequential research, verification, and synthesis using distinct agent capabilities.

Read the diagram as text
- **Orchestrator.** Plans and assigns work
- **Researcher.** Brave, Fetch, FileSystem
- **Fact-checker.** Brave, Fetch, FileSystem
- **Report writer.** Fetch and FileSystem
- Orchestrator → Researcher: assigns research.
- Researcher → Fact-checker: information is verified.
- Fact-checker → Report writer: verified material is synthesized.

04 [53:01 ↗](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3181s)

### Sampling and composability extend the architecture

![Selected presentation frame from Building Agents with Model Context Protocol - Full Workshop with Mahesh Murag of Anthropic at 3253 seconds](https://ai.engineer/api/talk-essay-media/3cec5dc80947866a52631ec44ff127eb74612f0ccea09b2af559fc1064daa6ba)

Sampling and composability extend the architecture

**Sampling** reverses the usual direction of an AI application’s requests: an MCP server can ask its client to obtain an LLM completion instead of hosting a model or implementing its own model integration. The server may provide prompts and request preferences such as model size, temperature, or maximum tokens. The client still decides whether to honor the request, which preserves its control over model choice, privacy, cost, and suspicious or excessive inference requests. [53:01](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3181s)

**Composability** means the distinction between client and server is logical rather than physical: one component can serve an upstream application while acting as a client of downstream services. A research agent, for example, can appear as a server to Claude for Desktop and then call separate file, fetching, or web-search servers. Combining composability with sampling suggests a hierarchy in which specialized agents delegate work while inference requests flow back toward the application controlling the model. Murag explicitly presents the more elaborate hierarchical arrangement as a future possibility rather than an already established deployment pattern. [55:34](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3334s)

These richer interactions go beyond a simple request for data because protocol features can support server-to-client communication, resource notifications, and multistep exchanges. However, composability does not solve compounding errors: each intermediate component must validate, structure, and consolidate downstream results before passing them onward. Requests for user input may need to travel back through the chain, and network leadership or decision-making is left to the application architecture rather than prescribed by MCP. [58:09](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3489s)

The protocol also does not guarantee visibility into every downstream service. An upstream server may function as a black box, and observability depends on what builders choose to expose through logs or metadata. Murag points to **Inspector** as a way to inspect connections and logs, but acknowledges that debugging conventions and broader best practices are still developing. Likewise, direct server-to-server data transfer that avoids routing large payloads back through the client is not described as a first-class supported capability. [1:03:42](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3822s)

05 [44:37 ↗](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2677s)

### Remote access, authorization, and operational boundaries

![Selected presentation frame from Building Agents with Model Context Protocol - Full Workshop with Mahesh Murag of Anthropic at 4509 seconds](https://ai.engineer/api/talk-essay-media/df57b9c2b137ed09993f1d900e13265f42057565de7c71e75edea2b8fc77c3eb)

Remote access, authorization, and operational boundaries

The workshop distinguishes local integrations using **standard IO** from remote integrations demonstrated over **SSE**, while emphasizing that MCP itself is **transport-agnostic**. In the remote Slack example, Inspector connects to a server URL, the server coordinates an **OAuth 2.0** authorization flow, the user approves access in a browser, and the server holds the upstream OAuth token while providing the client with a session token. The goal is to let the application and model run separately from the infrastructure exposing the external service. [1:12:57](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4377s)

This arrangement deliberately places substantial responsibility on the server because it is closest to the protected application and can regulate access to that application’s data. Murag argues that authentication, authorization, and potentially service-specific retry or logging behavior often belong near the server, particularly when a client has never encountered that server before. He also acknowledges that the allocation of retry logic and related infrastructure responsibilities remains unsettled and may depend on what server builders and agent frameworks choose to own. [44:37](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2677s)

The security implications are not abstract. Because servers may hold sensitive tokens and expose write operations, users must be selective about which servers they trust. The initial authorization approach discussed does not support permission elevation out of the box, and Murag says practices for least privilege and broader data governance are still emerging. Proposed **tool annotations**, such as whether an operation is read-only or can write, could help clients distinguish riskier actions, but are presented as an area under consideration rather than a completed guarantee. [1:08:17](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4097s)

Operational stability also remains an application responsibility. Existing package versions can help pin server behavior, but changes to tools, descriptions, prompts, or resources can still disrupt established workflows even when client and server continue to follow the protocol. Murag recommends treating new server versions as inputs to the same tool-use evaluations already needed for agents: test whether the model selects the appropriate tool, handles responses correctly, and behaves consistently across versions. [51:12](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3072s)

### Remote Slack authorization flow

**MCP client** Connects to the remote server

**Slack MCP server** Coordinates authorization

**Slack authorization** Provides callback URL

**Browser approval** User authorizes access

**Token separation** Server holds OAuth token; client receives session token

The remote server coordinates browser authorization, retains the Slack credential, and returns a client session token.

Read the diagram as text
- **MCP client.** Connects to the remote server
- **Slack MCP server.** Coordinates authorization
- **Slack authorization.** Provides callback URL
- **Browser approval.** User authorizes access
- **Token separation.** Server holds OAuth token; client receives session token
- MCP client → Slack MCP server: connects using server URL.
- Slack MCP server → Slack authorization: initiates OAuth handshake.
- Slack authorization → Browser approval: callback opens for user approval.
- Browser approval → Token separation: approval establishes server and client tokens.

06 [1:21:42 ↗](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4902s)

### Discovery can expand agents, but governance must expand with it

![Selected presentation frame from Building Agents with Model Context Protocol - Full Workshop with Mahesh Murag of Anthropic at 5975 seconds](https://ai.engineer/api/talk-essay-media/a9d06af352014afcb3ae9a84ef1cb69dbc4b1c39f60df37ea0d46db91844f873)

Discovery can expand agents, but governance must expand with it

Murag describes an **MCP registry** as a proposed hosted metadata service developed in the open. Its purpose is to organize a fragmented ecosystem by describing where servers live, which transport they use, who created them, whether they are verified, and how their capabilities change across versions. The registry is intended to sit above existing distribution mechanisms such as npm and pypi, while also accommodating remotely hosted endpoints, private registries, Docker-based packaging, and application-specific marketplaces. At the time described in the talk, this registry is under development rather than an already available system. [1:21:42](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4902s)

For agents, discovery introduces the possibility of **dynamically acquiring capabilities**. Murag imagines a coding agent asked to investigate Grafana logs even though it was not originally configured with a Grafana integration: the agent could search a registry, identify an appropriate verified server, connect to it, and continue the task. This is presented as a forward-looking example of agents discovering tools during execution, not evidence that the complete workflow already exists or is safe by default. [1:35:39](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5739s)

Dynamic installation creates a corresponding governance problem because an agent might otherwise execute arbitrary server code or obtain excessive access. Suggested controls include privately hosted registries, approved-server lists, intermediary discovery tools that filter available integrations, and verification of official publishers. Murag distinguishes confidence in a model’s ability to choose relevant tools from confidence in the trustworthiness of unfamiliar servers, and says the latter depends on infrastructure and practices that are not yet fully established. [1:37:24](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5844s)

A complementary discovery idea uses **.well-known** metadata on a service’s own domain to advertise an MCP endpoint, available capabilities, and authentication requirements. Murag presents a hypothetical Shopify example, explicitly noting that the displayed URL is not real. He also sketches a hybrid agent that uses structured MCP interfaces when available and computer-use interactions for interfaces without suitable APIs. Other open roadmap questions include short-lived versus stateful connections, streaming, tool-name collisions, logical tool grouping, and proactive server behavior. [1:38:57](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5937s)

### Related talks

- [Don't Build Agents, Build Skills Instead – Barry Zhang & Mahesh Murag, Anthropic](https://ai.engineer/talks/CEvIs9y1uog-agent-skills) Barry Zhang · Mahesh Murag
- [[Full Workshop] Reinforcement Learning, Kernels, Reasoning, Quantization & Agents — Daniel Han](https://ai.engineer/talks/OkEGJ5G3foU-rl-quantization-agents) Daniel Han
- [Claude Agent SDK [Full Workshop] — Thariq Shihipar, Anthropic](https://ai.engineer/talks/TqC1qOfiVcQ-claude-agent-sdk-workshop) Thariq Shihipar

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=0s) [upbeat music] Hey, everyone.

[0:16](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=16s) Hello.

[0:17](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=17s) Hello. Thank you all for coming. Uh, my name is Mahesh, and I'm on the Applied AI team at Anthropic. I'm really excited to see a very full room, and very excited that you chose me over OpenAI. [laughing]

[0:30](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=30s) Thank you very much. So today, we're gonna be talking about MCP, Model Context Protocol. Um, this is more of a talk than a workshop, but I'll do my best to keep it interactive.

[0:44](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=44s) If you wanna ask questions, uh, feel free to do so, and I'll do my best to answer them. Um, today we're gonna talk about the philosophy behind MCP and why we at Anthropic thought that it was an important thing to launch and build.

[0:58](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=58s) Uh, we're gonna talk about some of the early traction about, uh, o-of MCP in the last couple of months. Um, and then some of the patterns that allow MCP to be adopted for AI applications, for agents, um, and then the roadmap and where we're going from here.

[1:15](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=75s) Cool. So our motivation behind MCP was the core concept that models are only as good as the context we provide to them. Um, this is a, a pretty obvious thing to us now, but I think a year ago, when most AI, uh, assistants or applications were chatbots, uh, you would bring in the context to these chatbots by

[1:35](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=95s) copy-pasting or by typing, um, or, uh, kind of pasting context from other systems that you're using. But over the past few months, in the past year, we've seen these evolve into, uh, systems where the, the model actually has hooks into your data and your context, which makes it more powerful and more personalized.

[1:54](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=114s) And so we saw the opportunity to launch MCP, which is a, an open protocol that enables seamless, seamless integration between AI apps and agents, and your tools and data sources.

[2:08](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=128s) The way to think about MCP, uh, is by first thinking about the protocols and systems that preceded it. APIs became a thing, um, a, a while ago to standardize how web apps interact between the front end and the back end.

[2:23](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=143s) It's a, uh, a kind of protocol or layer in between them that allows them to translate requests, uh, from the back end to the front end, and vice versa.

[2:32](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=152s) And this allows the front end to get access to things like servers and databases and services. LSP came later, and that standardizes how IDEs interact with language-specific tools. Uh, LSP is a big part of our inspiration, um, and it's called Language Server Protocol, and allows an IDE that's LSP compatible to go and, uh, talk to and figure

[2:54](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=174s) out the right ways to interact with different features of coding languages. You could build a Go LSP server once, and any IDE that is LSP compatible can hook into all the things about Go when you're, you're coding in Go.

[3:09](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=189s) So that's where MCP was born. MCP standardizes how AI applications interact with external systems, and does so in three primary ways, um, and three interfaces that are part of the protocol, which are prompts, tools, and resources.

[3:27](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=207s) So here was the, the land before-- the lay of the land before MCP that Anthropic was seeing. Um, we spend a lot of time with customers and people trying to use our API to build these agents and AI applications.

[3:40](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=220s) And what we were seeing is across the industry, but also even inside of the companies that we were speaking to, there was a ton of fragmentation about how to build AI systems in the right way.

[3:52](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=232s) One team would, uh, kind of create this AI app that hooks into their context with this custom implementation that has its own custom prompt logic with different ways of bringing in tools and data, and then different ways of federating access to those tools and data to the agents.

[4:08](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=248s) And if different teams inside a company are doing this, you can imagine that the entire industry is probably doing this as well.

[4:16](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=256s) The world with MCP is a world of standardized AI development. You can see in the left box, um, which is the, the world of an MCP client, and there's some client examples here, like our own first-party applications.

[4:31](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=271s) Um, recently, applications like Cursor and Windsurf, uh, agents like Goose, which was launched by Block, all of those are MCP clients. And there's now a standard interface for any of those client applications to connect to any MCP server with zero additional work.

[4:49](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=289s) An MCP server on the right side, uh, is any, uh, it, it's a wrapper or a, a way of federating access to various systems and tools that are relevant, uh, to, to the AI application.

[5:01](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=301s) So it could be a database, um, to query and fetch data and to kind of give the LLM access to, to databases and records. It could be a CRM like Salesforce, where you want to read and write to something that is hosted on a remote server, uh, but you want the LLM to have access to it.

[5:18](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=318s) It could even be things on your local laptop or your, your local system, uh, like version control and Git, where you want the LLM to be able to connect to the APIs that run on your computer itself.

[5:32](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=332s) So we can talk about the, the value that we've seen for different parts of the ecosystem over the, the past few months. The value for application developers is once your client is MCP compatible, you can connect it to any server with zero additional work.

[5:49](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=349s) If you're a tool or API provider, or someone that wants to give LLMs access to the data that matters, you can build your MCP server once and see adoption of it everywhere across all of these different AI applications.

[6:03](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=363s) And just a quick aside, the way I like to frame this is, uh, before MCP, we, we saw a lot of the N times M problem, where there were a ton of different permutations for how these folks interact with each other, how client applications talk to servers.

[6:16](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=376s) Um, and MCP aims to flatten that and be the layer in between the application developers and the tool and API developers that wanna give LLMs access to these data.

[6:26](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=386s) For end users, obviously this leads to more powerful and context-rich AI applications. Um, if you've seen any of the demos on, uh, on Twitter with Cursor and Windsurf, um, even our own first-party applications, you've seen that these systems are, um, uh, kind of context-rich, and they actually know things about you and can go and take action in

[6:46](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=406s) the real world. And for enterprises, there's now a clear way to separate concerns between different teams that are building different things on the roadmap. You might imagine that one team, uh, that owns the data infrastructure layer has a vector DB or a RAG system that they want to give access to, to other teams building AI apps.

[7:08](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=428s) In a pre-MCP world, what we saw was every single individual team would build their own different way of accessing that vector database, um, and deal with the, the prompting and the actual chunking logic that goes behind all of this.

[7:21](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=441s) But with MCP, an enterprise can have a team that actually owns the, the vector DB interface and turns it into an MCP server. They can own and maintain and improve that, publish a set of APIs.

[7:33](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=453s) Um, they can document it, and then all of the other teams inside their company can now build these AI apps in a centralized way where they're moving a lot faster without needing to go and talk to that team every time that they need access to it or, or need a way to get that data.

[7:48](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=468s) And so you can kind of imagine this is like a world with microservices as well, where, uh, different people, different teams can own their specific service, uh, and the entire company and the roadmap can move a lot faster.

[8:03](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=483s) Cool. So let's talk about adoption. Um, this is something that's been really exciting over the past couple of months. Um, it kind of comes up in almost every Anthropic conversation with, uh, people that we work with and a lot of our customers.

[8:15](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=495s) Um, this, this slide covers a few different personas. Um, but we can start with the, the AI applications and the IDEs. Um, this has been really exciting

[8:25](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=505s) recently, and it provides this really nice way for people that are coding in an IDE to provide context to that IDE while they're working. Um, and the agents inside those IDEs go and talk to these external systems, uh, like GitHub, like documentation sites, et cetera.

[8:41](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=521s) We've also seen a lot of development on the, the server side. Um, I think to date there are something like eleven hundred community-built servers, uh, that folks have built, um, and published open source.

[8:53](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=533s) There are also a bunch of servers built by companies themselves. Just built one as an example. Uh, there are folks like,

[9:01](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=541s) uh, and, and a bunch of others that have published official integrations for ways to hook into their systems. There's also a ton of adoption, uh, on the open source, uh, side as well.

[9:10](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=550s) So people that are actually contributing to the core protocol and the infrastructure layer around it. So those-

[9:19](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=559s) bit about what it actually means to build with MCP and some of the core concepts,

[9:44](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=584s) uh, that are part of the protocol itself.

[9:49](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=589s) Here's kind of the view of the, the world, uh, of, of how to actually build with MCP. So on the, the left side, you have the MCP client that invokes tools, that queries for resources, and interpolates prompts, um, and, and kind of fills prompts with useful context for, for the model.

[10:09](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=609s) On the server side, the server builder exposes each of these things. They expose the tools, the resources, and the prompts in a way that's consumable by any client that connects to it.

[10:19](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=619s) So let's talk about each of these components. A tool is maybe the most intuitive and, and the thing that's developed the most over the past few months. A tool is model-controlled, and what that means is the server will expose tools to the client application, and the model within the client application, the LLM, can actually choose when the

[10:40](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=640s) best time to invoke those tools is. So if you use Claude for Desktop or any of these agent systems that are MCP compatible, uh, usually the way this works is you'll interpolate various tools into the prompt.

[10:52](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=652s) Uh, you'll give descriptions about how those tools are used as part of the server definition, and the model inside the application will choose when the best time to invoke those tools are.

[11:02](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=662s) And these tools are, are kind of, uh, the pos-possibilities are kind of endless. I mean, it's, uh, read tools to retrieve data. It's write tools to go and send data to applications or, or kind of, uh, take actions in various systems.

[11:15](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=675s) Uh, it's tools to update databases, to write files on your local file system. Uh, it's kind of anything.

[11:21](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=681s) Now we get to, to resources. Um, resources are data exposed to the application, and they're application-controlled. What that means is the server could define, uh, or create images. It could create text files, um, JSON.

[11:36](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=696s) Maybe it's keeping track of, you know, the actions that you've taken with the server within a JSON file, and it exposes that to the application, and then it's up to the application how to actually use that resource.

[11:48](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=708s) Resources provide this rich interface for applications and servers to interact that go just beyond you talking to a chatbot using text.

[11:59](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=719s) So some of, some of the use cases we've seen for this are files where the server either, uh, surfaces a static resource or a static file, or a dynamic resource where the client application can send the server some information about the user, about the file system that they're working in, and the server can interpolate that Into this

[12:19](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=739s) more complex data structure and send that back to the client application. Inside Claude for Desktop, uh, resources manifest as attachments. So we let people, when they're interacting with the server, uh, go and click into our UI and then select a resource, and it gets attached to the chat and optionally sent to the model, uh, for whatever they're--

[12:40](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=760s) the, the user is working on. But resources could also be automatically attached. You could have the model decide, "Hey, I see that there's this list of resources. This one is super relevant to the task we're working on right now.

[12:51](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=771s) Let me automatically attach this to the chat or send it to the model, uh, and then proceed from there."

[12:57](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=777s) And finally, prompts. Prompts are user-controlled. We like to think of them as the tools that the user invokes as opposed to something that the model invokes. Um, these are predefined templates for common interactions that you might have with this specific server.

[13:13](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=793s) A really good manifestation of this I've seen is in the IDE called Zed, where you have the concept of slash commands, where you're talking to the LLM, to the agent, and you say, "Hey, I'm working on this PR.

[13:24](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=804s) Can you, uh, go and summarize the, the work that I've done so far?" And you just type slash GHPR, uh, you give it the PR ID, and it actually will interpolate this longer prompt that's predefined by Zed inside of the, the MCP server, and it gets sent to the LLM, um, and you generate this really nice full

[13:42](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=822s) data structure, uh, or full prompt, uh, that you can then send to the LLM itself. A few other common use cases, uh, that we've seen are different teams have these standardized ways of, uh, let's say, doing document Q&A.

[13:55](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=835s) Uh, maybe they have formatting rules. They have, you know, uh, inside of a transcript, they'll have a different speakers and different ways they want the data to be presented.

[14:04](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=844s) They can service that or, uh, surface that inside the ser-- uh, server as a prompt, and then the user can choose when it makes the most sense to invoke.

[14:15](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=855s) Cool. I'll pause there. Any questions so far about these various things and how they, they all fit together? Yeah. In the back. [background noise]

[14:34](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=874s) Yeah. I, I think we-- A, a big part of MCP-- Sorry. The question is: why aren't resources, uh, modeled in the same way as tools? Why couldn't they have just been tools?

[14:43](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=883s) Um, a, a big part of the thinking behind MCP broadly is it's not just about making the model better, it's about actually, uh, defining the ways that the application itself can kind of interact with the, the server in these richer ways.

[14:57](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=897s) And so tools are typically model-controlled, and we wanted to create a clean separation between what's model-controlled and application-controlled. So you could actually imagine an application that's MCP-compatible decides, uh, when it wants to put a resource into context.

[15:12](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=912s) Maybe that's based on predefined rules. Uh, maybe that's based on it, it makes an LLM call and makes that decision. But we wanted to create a clean separation for the client builder and the server builder for what should be invoked by the, the model and what should be invoked by the application.

[15:29](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=929s) Uh, I saw you go first. Yeah. Glasses.

[15:32](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=932s) So, so the first example on the tools is to receive slash server. So vector database and...

[15:39](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=939s) Would that be-- Is that protocol super fast compared to just, like, using any tools to connect to Python or something?

[15:49](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=949s) Yeah. Um, the question is: are tools the right way to expose, let's say, a vector database to, to model? Um, the answer is kind of up to you. Uh, we think that these are really good to use when it's kind of ambiguous when a tool should be invoked.

[16:05](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=965s) Um, so maybe the LLM sometimes should go and call a vector DB. Uh, maybe sometimes it already has the information in context, and sometimes it needs to go talk to, uh, maybe it needs to go ask the user for more information before it does a search.

[16:19](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=979s) Um, so that's probably how we think about it. If, if it's predetermined, then you probably don't need to use a tool. You just always call that vector DB.

[16:28](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=988s) Uh, sorry, sir.

[16:29](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=989s) So the, the most things, uh, MCP is able to do, the more important authorization and authentication becomes. How are people dealing with this right now? Like, they just inject them as part of the, one of the parameters?

[16:41](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1001s) Or is MCP going to provide some way to connect apps with MCP?

[16:45](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1005s) I'm gonna get to that one later, um, 'cause it's very relevant, and we have a lot to say.

[16:52](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1012s) So I may have missed this, I'm deaf. Um, but, so if you've gone down the route of using an agentic framework, which did tool calling, um, as you progress, would you just wrap the MCP with a tool if you had a existing solution?

[17:08](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1028s) Call a tool and the tool-

[17:11](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1031s) Yeah, I think the-- it sounds like the broader question is: how does MCP fit in with agent frameworks? Um, cool. Yeah, I mean, the answer is they, they kind of complement each other.

[17:21](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1041s) Um, actually, LangGraph just this week released a bunch of connectors for-- or I think they're called adapters for LangGraph agents to connect to MCP. So if you already have a system built inside LangGraph or another agent framework, uh, if it has this connector to MCP servers, you can expose those servers to the agent, uh, without having to

[17:40](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1060s) change your system itself as long as that adapter is installed. So we don't think MCP is gonna replace agent frameworks. Uh, we just think it makes it a lot easier to hook into servers, tools, prompts, and resources, uh, in a standardized way.

[17:54](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1074s) Okay. So like answer method. The framework was a tool, and the tool could call MCP. So going forward, many of the tools would just be a wrapper for an MCP call.

[18:05](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1085s) Yeah. The, the framework could call a tool, and that tool could be exposed to that framework from an MCP server if the adapter exists. Does that make sense? Yeah.

[18:16](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1096s) Cool. I'll take one more if there are. Uh, yeah.

[18:32](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1112s) So the, the question is kind of does MCP release-- re-replace an agent framework, and why still use one? Um, I don't think it replaces them. Um, I think parts of it, it might replace the parts, uh, related to bringing context into the agent and calling tools, uh, and invoking these things.

[18:53](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1133s) But, uh, a lot of the agent framework's value, I think, is in the knowledge management and the, the agentic loop, um, and how the agent actually responds to the data that's brought in by tools.

[19:06](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1146s) Um, and so I would think that there is still a lot of value in something where the agent framework defines how the LLM is running in the loop and how it actually, uh, decides when to invoke the tools, uh, and reach out to other, other systems.

[19:20](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1160s) But I don't think MCP as a protocol itself fully replaces it. MCP is more focused on being the standard layer to bring that context to the agent or to the agent framework.

[19:32](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1172s) Yeah. I don't know if that's the, the most clear answer, but, uh, that, that's the one that we've at least seen so far. Uh, that might change as MCP evolves.

[19:41](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1181s) Cool. Sorry. I saw one more, which I'll take, and then I will move on if that exists. Yeah.

[19:48](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1188s) Yes. So for the, the design decision behind that, you think that tools, resources from previous taking all this temporary discussion in, in a state where state comes from a-- from user input and via prompts, they can be immutable.

[20:09](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1209s) The resources are all immutable tools because of the requirement. So why do you prefer to use text tools that require resources and prompts? So I mean, for me, just fulfilling, but for you guys, I know that you've thought about this a lot.

[20:28](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1228s) Uh.

[20:30](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1230s) Yeah. So the question is why do resources and prompts exist, and why isn't this all baked into tools? Because you can serve a lot of the same context via tools themselves.

[20:41](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1241s) Um, so I think we, we touched on this a little bit, but, um, there's actually a lot more protocol capabilities built around resources and prompts, uh, than what I'm talking about here.

[20:50](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1250s) So part of your question was, aren't resources and prompts static? Can't they just be served as static data as part of a tool? Uh, in reality, resources and prompts in MCP can also be dynamic.

[21:01](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1261s) They can be interpolated with context that's coming in from, uh, from the, the user or from the application, uh, and then the, the server can return a dynamic or kind of customized resource or customized prompt based on the task at hand.

[21:15](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1275s) Another kind of really valuable thing we've seen is resource notifications, where the client can actually subscribe to a resource, and anytime that resource gets updated by the server with new information, with new context, the server can actually notify the client and tell the client, "Hey, you need to go update the state of your system or surface new

[21:33](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1293s) information to the user." But the, the broader answer to your question is, yes, you can do a lot of things with just tools, but MCP isn't just about giving the model more context.

[21:46](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1306s) It's about giving the application richer ways to interact with the, the various capabilities the server wants to provide. So it's not just you wanna give a, a standard way to invoke tools.

[21:56](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1316s) It's also, if I'm a server builder, and I want there to be a standard way for people to talk to my application, uh, maybe that's a prompt. Maybe I, uh, you know, I have a, a prompt that's like a five-step plan for how someone should, uh, invoke my server, and I want the client applications or the users

[22:16](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1336s) to have access to that. That's a different paradigm because it's me giving the user access to something as opposed to me giving the tool access to something. Um, and so I, I kind of tried to write this out as model-controlled, application-controlled, and user-controlled.

[22:30](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1350s) The point of MCP is to give more control to each of these different parts of the system as opposed to only just the model itself.

[22:40](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1360s) Yeah, I hope that, that kind of makes sense.

[22:45](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1365s) Cool. All right. Um, let's see what this actually looks like. The, the Wi-Fi is a bit weird. Hopefully, this works. Cool. So what we're looking at is Claude for Desktop, which is an MCP client.

[22:58](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1378s) Um, let me try to pause as this goes through. So Claude for Desktop, which is on the left side, an MCP client, and on the right side, I'm working inside of a GitHub application.

[23:07](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1387s) Um, let's say I'm a repo maintainer for the Anthropic Python SDK. I need to get some work done. What I'm doing here is I give, uh, the Claude for Desktop app the URL of the, the, uh, repo I'm working in, and I say, "Can you go and pull in the issues from this GitHub repo, and help me

[23:24](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1404s) triage them or help suggest the ones that, that sound most important to you?" The model, Claude, automatically decides to invoke the list issues tool, which it thinks is the most relevant here, uh, and actually pulls-- calls that and, and pulls these into context and starts summarizing it for me.

[23:42](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1422s) You'll also notice that I told it to triage them, so it's automatically using what it knows about me from my previous interactions with Claude, maybe other things in this chat or in this project, to, uh, kind of intelligently decide, here are the top five that sound most important to you based on what I know about you.

[23:59](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1439s) And so that's where they interplay between just giving models tools and actually the application itself having other context about who I am, what I'm working on, the types of ways I like to interact with it, um, and, and those things interplay with each other.

[24:13](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1453s) The next thing I do is can you-- I, I ask it, "Can you triage the top three highest priority issues and add them to my Asana project?" Um, I don't give it the name of the Asana project, but, uh, Claude knows that it needs to go and find that information auto-- uh, autonomously.

[24:28](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1468s) So I've also installed an Asana server and has-- that has, like, thirty tools. It first decides to use list workspaces, then search projects. It finds the project, and then it starts invoking tools to start adding these as, as tasks inside Asana.

[24:44](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1484s) So this might be a pretty common application that you like to use, but the, the things I wanna call out are, one, I didn't build the Asana server or the GitHub server.

[24:53](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1493s) These were built by the community. Each of them are just a couple hundred lines of code. Um, primarily it's a way of surfacing tools to the server, and so, uh, it's not a ton of additional logic to build.

[25:04](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1504s) I, I would expect they could be built in an hour. Um, and they're all kind of playing together with Claude for Desktop being the central interface. It's really powerful to have these various tools that someone else built for systems that I care about all interplaying on this application that I like to use every single day.

[25:22](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1522s) Claude, uh, Claude for Desktop kind of becomes the central dashboard for how I bring in context from my life, and I actually, like, run my day-to-day. Um, and so inside Anthropic, we've been using things like this a ton to go and reach out to, you know, our, our Git repos to, uh, even make PRs or to bring

[25:40](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1540s) in context from PRs, and MCP is the standard layer, uh, across all of those.

[25:50](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1550s) Cool. And so just to close that out, um, here's Windsurf, and it's an example with using different servers, but it's Windsurf's own application layer for connecting to MCP. They have their own kind of UI inside of their agent.

[26:04](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1564s) Uh, it's their own way of talking to the MCP tools. Um, other applications don't even call them MCP tools. For example, Goose calls them extensions. Um, it's really up to the application builder how to actually bring this context into the application.

[26:17](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1577s) The point is that there's a standard way to do this, uh, across all of these applications.

[26:24](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1584s) Awesome. So, so far we've talked about, um, how to bring context in and how MCP brings context into a lot of AI applications that you might already be familiar with.

[26:35](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1595s) But the thing that we're most excited about and starting to see signs of is that MCP will be the foundational protocol for agents broadly. Um, and there's a few reasons for this.

[26:46](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1606s) One is the, the actual protocol features and the capabilities that we're gonna talk about in just a second. Um, but it's also the, the fact that these agent systems are becoming better, the, the models themselves are becoming better, and they use the data you can bring to them, uh, in increasingly effective ways.

[27:03](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1623s) And so we think that there's some really nice tailwinds here. Um, and, and let's talk about how or why we think that this is gonna be the case.

[27:13](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1633s) So, um, you might be familiar with the, the blog that we put out, uh, my friends Barry and Erik put out a couple months ago called Building Effective Agents.

[27:21](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1641s) And one of the core things in the blog, um, that one of the first ideas that was introduced is this idea of an augmented LLM. It's an LLM, uh, in the, the traditional way that it takes inputs, it takes outputs, um, and it, it kind of uses its intelligence to decide on some actions.

[27:39](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1659s) But the augmentation piece are those arrows that you see going to things like retrieval systems, to tools, and to memory. Um, so those are the things that allow the LLM to query and write data to various systems.

[27:53](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1673s) It allows the LLM to go and invoke tools and respond to the results of those tools in intelligent ways. And it allows the, the LLM to actually have some kind of state, such that every interaction with it isn't a brand-new fresh start.

[28:06](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1686s) It actually kind of keeps track of the progress it's made as it goes on. And so MCP fits in as basically that entire bottom layer. Um, MCP can federate and make it easier for these LLMs to talk to retrieval systems, to invoke tools, to bring in memory, and it does so in, uh, a, a standardized way.

[28:26](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1706s) It means that you don't need to pre-build, um, all of these capabilities into the agent when you're actually building it. It means that agents can expand after they've been, uh, programmed, even after they've been initialized and are starting to run, to start discovering different capabilities, uh, and different interactions with the world, even if they weren't programmed or

[28:48](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1728s) built in to start. Um, and, and the, the core thing in the blog, or one of the simpler ideas in the blog, is agent systems at its core aren't that complicated.

[28:59](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1739s) They are this augmented LLM, uh, concept running in a loop where the augmented LLM goes and does a task. It kind of works towards some kind of goal. It, uh, invokes a tool, looks at the response, and then does that again and again and again until it's done with the task.

[29:16](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1756s) And so where MCP fits in is it gives the LLM, the augmented LLM, these capabilities in an open way. Uh, what that means is even if you as an agent builder don't know everything that the agent needs to do from the time-- at the time that you're building it, uh, that's okay.

[29:33](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1773s) The, the agent can go and discover these things, uh, as it's interacting with the system and as it's interacting with the real world. You can let the users of the agent go and customize this and bring in their own context and their own ways that it-- they want the agent to touch their data.

[29:46](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1786s) And you as the agent builder can focus on the core loop. You can focus on context management. Uh, you can focus on how it actually uses the memory, what kind of model it uses.

[29:56](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1796s) The agent can be very focused on the actual interaction with the LLM at its core.

[30:03](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1803s) Um, so I wanna talk about-- a little bit about what this actually looks like in practice. Um, let me switch over to screen sharing my screen.

[30:16](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1816s) Cool. So to talk about this, um, we're gonna be talking about this framework, this open source framework called mcp-agent that was built by our friends at Last Mile AI.

[30:26](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1826s) I'm just using it as a really clean and simple example of how we've seen some of these agent systems, uh, kind of play in with, uh, MCP. So I'm switching over to my code editor.

[30:38](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1838s) I'll make this bigger. And what you see here is a pretty simple application. Um, the entire thing is maybe eighty lines of code. Um, and I'm defining a, a set of agents inside of this Python file.

[30:51](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1851s) The, the overall task that I want this agent to achieve is defined in this, uh, this task.md. And, uh, basically, I want it to go and do research about quantum computing.

[31:02](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1862s) Uh, I want it to give me a research report about quantum computing's impact on cybersecurity. And I tell it a few things I want. I want to go look at the internet, synthesize that information, and then give that back to me in this nicely formatted file.

[31:15](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1875s) And so what mcp-agent, the framework, lets us do is define these different sub-agents. The first one I'm defining is what's called a research agent, where I give it the task that it's an expert web researcher.

[31:28](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1888s) Um, its, its role is to, uh, you know, go look on the internet, to go visit some nice URLs, and to give that data back in a nice and structured way in my, uh, file system.

[31:38](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1898s) And you'll see on the bottom is I've given it access to a few different MCP servers. I've gave it access to Brave for, uh, searching the web. I've given it a fetch tool to actually go and pull in data from the internet, and I've given access to my file system.

[31:52](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1912s) I did not build any of those MCP servers, um, and I'm just telling it the name, and it's gonna go and invoke them and install them, and making sure-- make sure that the agent actually has access to them.

[32:04](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1924s) The next one, similarly, uh, is a fact-checker agent. It's gonna go and verify the information that's coming in from the research agent. Um, and it's using the same tools, Brave, Fetch, and File System.

[32:15](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1935s) Um, and these are just MCP servers that I'm giving it access to.

[32:20](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1940s) And finally, there's the research report, uh, writer agent, and that actually synthesizes all the data, uh, looks at all the references and the fact-checking, and then produces a report for me in this nice format.

[32:31](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1951s) This time, I'm only giving it the file system and fetch tools or servers. Um, I don't need it to go look at the internet. I just need it to process all the data, uh, that it has here.

[32:56](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1976s) Um, and it knows what servers each of them have access to. And then once I kick it off, the first thing it's gonna do is go and form a plan.

[33:04](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1984s) Uh, a plan is just a series of steps for how it should go and interact with all these systems and the various steps you should take, uh, until it can call the task done.

[33:13](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1993s) So, as an example, the, the first step, it's gonna go and look at authoritative sources on quantum computing, um, and it's gonna invoke the searcher agent in, in various different ways.

[33:24](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2004s) It knows-- Uh, it creates this plan based on the context about the agent's task, about the servers it has access to, uh, and so on. The next step is maybe it goes and verifies that information, uh, by focusing on the fact-checker agent specifically.

[33:39](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2019s) And then finally, it intends to use the writer agent to go and synthesize all of this.

[33:45](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2025s) The kind of, uh, core piece of this is MCP becomes this abstraction layer where the agent builder can really just focus on the task specifically and the way that the agent should interact with the systems around it, as opposed to the agent builder having to focus on the actual servers themselves or the tools or the data.

[34:05](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2045s) It just gives, uh, it kind of declares this in this really nice declarative way of this is what your task is supposed to be, and here are the servers or tools that you have available to you to go and accomplish that task.

[34:17](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2057s) And so just to close out that part of the demo, I'm just gonna kick this off. Um, and what's gonna be going on in the background is it's gonna start doing some research.

[34:27](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2067s) Uh, it's invoking the search tool, uh, the, the search agent, and then it's gonna invoke the fact-checking agent, and you'll t-start to see these outputs, uh, appear on the left side of the screen.

[34:38](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2078s) Um, and so this is a pretty simple demo, but I think it's a very powerful thing for agent builders because you can now focus specifically on the agent loop and on the actual core capabilities of the agent itself and the tasks that the a-- the sub-agents are working on, as opposed to on the server capabilities and the

[34:55](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2095s) ways to provide context to those agents. The other really nice piece of this, which is obvious, is we didn't write those servers. Uh, someone else in the community built them.

[35:04](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2104s) Maybe, uh, the, the most authoritative, you know, source of research papers on quantum computing wrote them. Um, but all we're doing is telling our agents to go and, uh, interface with them in a specific way.

[35:17](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2117s) And so you start to see the, the outputs form. The-- It looks like the searcher agent put a bunch of sources in here. Um, it's already started to draft the, uh, the actual final report, and it's gonna continue to iterate in the background.

[35:31](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2131s) Cool.

[35:33](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2133s) Have you seen people try to adapt something like this to their proprietary data and like their databases and other things like that with some cultural things?

[35:41](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2141s) Definitely. Yeah. Um, so the question is, have we seen agent systems, uh, also working for proprietary data? Uh, the really nice thing about MCP, again, is that it's open, and so you can actually run MCP servers, uh, on-- inside your own VPC.

[35:56](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2156s) Um, you can run it on top of, uh, on your, your employees', uh, individual systems or laptops themselves. Uh, so the answer is, is definitely yeah.

[36:05](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2165s) Yeah.

[36:06](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2166s) So, um, just to be a quick question. First of all, you're saying that the

[36:10](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2170s) Yeah.

[36:32](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2192s) So, uh, the question is, what does it mean to separate, uh, the agent itself and now the capabilities, uh, that other folks, uh, kind of give to it? The- I, I think the answer kind of varies.

[36:43](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2203s) Um, some of the ways that we've seen to improve agent systems are, uh, you know, what kind of model do you use? Is it actually the right model for the specific task?

[36:51](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2211s) If you're building a coding agent, probably you should use, use Claude. Um, and there's also things like context management or knowledge management. How do you store the, the context and summarize it or compress that context as the context window gets larger?

[37:06](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2226s) There's orchestration systems, like if you're using multi-agent, are they, uh, in series? Are they in parallel? And so there's a lot more that you can focus on based on your task, uh, in that sense, as well as, uh, the interface itself.

[37:18](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2238s) Like, how is the surface to the user? And the separation is then, uh, maybe you build a bunch of your own MCP servers for your agent that are really, really customized to what you wanna do.

[37:30](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2250s) But when you wanna expand the context to what the rest of the world is also working on or the systems that exist in the rest of the world, that's where MCP fits in.

[37:38](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2258s) Like, you don't need to go and figure out how to hook into those systems. That's all pre-built for you.

[37:46](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2266s) Uh, let's do, yeah, that anyway.

[37:49](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2269s) Uh, most of the what we call tools here, like, have directly like one specific function. So we call them tools, but it's like bi-functionals, one thing. Are people building agents on top of agents exposing them as MCP accounts?

[38:04](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2284s) I don't know what tools he uses. Like, I give him my inbox. I don't know what happens with it. I know that it gets cleaned up. So are people using MCP in this kind of way, like, only, like, one endpoint as a, as a leverage, that the agent knows what tools it's using under?

[38:19](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2299s) Yes. Uh, there's a slide that we'll get to, um, which is exactly that. Um-

[38:24](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2304s) I'm sorry if this is-

[38:25](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2305s) No, you're good. No, no, that's great. Um, really good questions. Let's-- I'm gonna do this side of the room because I didn't, yeah.

[38:30](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2310s) Yeah, um, so I, I don't know what conditions, like, for instance, uh, source of error.

[38:51](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2331s) Yeah. Um, not a ton of this is specific to Last Mile. I think it's a really great framework. Um, it's called mcp-agent, and specifically what they worked on is they saw these things come out.

[39:04](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2344s) One, one was the agents framework. There's really simple ways to think about agents. Then they saw MCP, which is there are really simple ways to think about bringing context to agents.

[39:12](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2352s) Um, and so they built this framework which allows you to implement the various workflows that were defined in the agents blog post using MCP and using these really nice declarative frameworks.

[39:23](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2363s) So what's specific to mcp-agent, the, the framework, is, uh, these, these different components or building blocks for building agents. So one is the concept of an agent. Um, an agent, as we've talked about, is an augmented LLM running in a loop.

[39:39](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2379s) So when you invoke an agent, you give it a task, you give it tools that it has access to, and the framework takes care of running that in a loop.

[39:47](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2387s) It takes care of the LLM that's under the hood and all of those interactions. And then using these building blocks, you go a layer above, and you hook those agents together, uh, in different ways that are more agentic, and those are described in the paper.

[39:59](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2399s) But one of the things in the, in the blog post was this orchestrator workflow, uh, example. So that's what I've implemented here, which is I've initialized an orchestrator agent, which is the one in charge of planning and keeping track of everything.

[40:12](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2412s) And then I give it to, uh, give it access to these various sub-agents, uh, using all of these nice things that are part of, uh, mcp-agent. That being said, it's open source.

[40:20](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2420s) Like, it's not that I'm blessing this is the right way to do it necessarily, but it's a really simple and elegant way of doing it. Uh, sorry, there are a lot.

[40:28](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2428s) Yeah. [background noise]

[40:52](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2452s) Yeah. Uh, so the question is: How do resources and prompts fit in in this case? Uh, the answer is they don't. Um, th-this example was more focused on the agentic loop than giving tools to them.

[41:02](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2462s) I would say resources and prompts come in more where, uh, the user is within the loop. So you might imagine, instead of me just kicking this off as a Python script, I have this nice UI where I'm talking to the agent, and then it goes and does some asynchronous work in the background, and it's a chat interface

[41:18](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2478s) like what you might see with Claude. In that case, the chat interface, the application could, uh, you know, take this plan that I just showed you and surface this to me as a resource.

[41:30](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2490s) The application could have this nice UI on the side that says, "Here's the, the first step, the second step, the third step," and it's getting that as the server surfaces it to, uh, surfaces the plan to it as, as this kind of format.

[41:43](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2503s) Uh, prompts could come in if, um... There, there's a few examples, but you could say, uh, a slash command to summarize all of the steps that have occurred already.

[41:54](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2514s) You could say, slash summarize, uh, and there's a predefined prompt inside of the server that says, "Here's the right way to give the user a summary. Here's what you should, uh, provide to the LLM when you go and invoke the summarization prompt."

[42:07](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2527s) Uh, so the answer to your question is it doesn't fit in here, but there are ways it could. Yeah. Okay, I'll take, like, two more. Let's go with you.

[42:14](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2534s) Uh, does this, uh, introduce any, like, new workflows with, as it relates to, like, evaluations, uh, in, in, in this, uh, in this case? If you're, if you're surfacing a bunch of different tools, uh, is there, um, any sort of like MCP-native way to evaluations to understand if it's choosing the right tool or

[42:38](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2558s) just, just plug this into your normal eval process?

[42:43](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2563s) I think the answer-- So the question is, how does this fit into evaluations, uh, in particular evals related to, uh, assessing tool calls and, and that's being done the right way?

[42:52](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2572s) I think, um, largely it should be the same as it is right now. Um, there is potential to have MCP be even a standard layer inside evals themselves. I, I probably need to think this through, but, uh, you can imagine that, uh, there's an MCP server that surfaces, you know, the, the same five tools, and you give

[43:16](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2596s) that server to one set of evals. You also, uh, y-- let's say you have one eval system running somewhere to eval, like, th-these five different use cases, and you have a different eval system.

[43:25](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2605s) The MCP server could be the standard way to surface the tools that are relevant to your company, to both of them. Um, but largely, I think it's similar to how it's been done already.

[43:34](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2614s) Yeah. Uh, in the white.

[43:38](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2618s) I actually approach that same theory. Uh, the first thing is like I'm starting to see the infrastructure side of this. So say that this is a private void as well as, uh, making server that is full permission.

[43:52](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2632s) Like, are these tools like as a global server start creating that everybody's interfacing with? Or do you think that is-

[44:03](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2643s) Um, I'll get to that.

[44:06](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2646s) Okay. One is, I feel like the client and server sort of, like, theory had to be similar. Um, because a lot of the stuff that you showed on the back side, um, how would you say that stuff like, I don't know, authentication, like retry logic, or, or all of that stuff, is that all on the client side,

[44:26](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2666s) like with feature frameworks, or does that just go right out? Is that more agent, or is that maybe server side? I think I'm gonna hear on where this is working.

[44:37](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2677s) Yeah. Um, I can address part of this. So the, the question is where-- what is the separation between a lot of the, uh, the logic that you need to implement in these systems?

[44:47](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2687s) Where should it sit? Should it sit with the client or the server? And the specific examples are things like retry logic, authentication. Um, I'll get to auth in a bit, but on things like retry logic, um, I think my personal opinion, and I think this remains to see-- be seen how it shakes out, is a lot of

[45:03](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2703s) that should happen on the server side. Um, the server is closer to the end application and to the end system that's actually, uh, running somewhere, and therefore the server should have more control over the interactions with that system.

[45:17](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2717s) A big part of the design principle is ideally MCP supports clients, uh, that have never seen a server before. They don't know anything about that server before the first time it's connected, and therefore, they shouldn't have to, uh, know the right ways to do retries.

[45:32](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2732s) They shouldn't have to know, you know, how to do logging in the exact way that the server wants, uh, and things like that. So the server is ideally closer to the end application, and, and it's the one that's, uh, the end of service, and it's the one that's implementing a lot of that business logic.

[45:44](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2744s) Is that a consequence of kind of, kind of a lot of these agent infrastructure frameworks have a lot less value because most of the logic is structured?

[45:55](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2755s) It depends. Um, I don't have a, a really strong opinion or take on, on where the agent frameworks themselves go. Um, I could see one counterargument being that you don't always want the server builders to have to deal with that logic either.

[46:09](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2769s) Um, like maybe the server builders wanna just focus on exposing their APIs and like letting all the agents do the work. Um,

[46:18](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2778s) and yeah, honestly, I don't have a really strong take on that. Yeah.

[46:24](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2784s) Um, is there a best practice as to how many agents you can use?

[46:29](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2789s) Yeah, that's a, a really good question. I'm glad you asked that. Um, so a lot of the questions that we get-- So sorry, the question here is: Is there a best practice or a limit to the number of servers that you expose to an LLM?

[46:39](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2799s) Um, in practice, the models of today, I think, are, uh, good up to like fifty or a hundred tools. Like, Claude is good up to a couple hundred in my experience.

[46:49](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2809s) Um, but beyond that, I think the, the, the question becomes how do you search through or expose tools in the right way without overwhelming the context window, especially if you have thousands?

[46:59](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2819s) Um, and I think there are a few different ways. Like one of the ones that's exciting is a tool to search tools. Um, and so you can imagine a tool abstraction that, uh, implements RAG over tools.

[47:10](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2830s) Uh, it implements fuzzy search or keyword search, um, based on, you know, the entire library of tools that's available. Um, that's one way. Um, we've also seen like hierarchical systems of tools.

[47:20](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2840s) So maybe you have a group of tools that's, uh, you know, finance tools. You have like read data, then you have a group of tools that's for writing data, and you can, uh, progressively expose those groups of tools based on the current task at hand, as opposed to putting them all in a system prompt, for example.

[47:36](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2856s) So there are a few ways to do it. I don't think everyone's landed on one way. Um, but the answer is there's technically no limit if you implement it the right way.

[47:45](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2865s) Okay, uh-

[47:47](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2867s) I don't know if you're gonna get into this, but have you-- Is there like a, a methodology or best practice of like, I have an idea, what's the steps I could take, like first define the server, first define my prompts and resources?

[47:59](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2879s) Like, are you gonna kind of walk through like a step-by-step process to build this server? Do you have that documented somewhere?

[48:06](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2886s) Yeah. I'm, I'm not gonna go through it yet, but, um, we do have that documented. So the question is like, what are the right steps to approach building an MCP server?

[48:14](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2894s) What's the order of operations? Um, we actually have this entire docs page that's like, how do you build an MCP server using Claude or using LLMs? Um, all the servers that we launched with in November, um, I think there were like fifteen of them.

[48:27](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2907s) I wrote all of those in like forty-five minutes each with Claude. Um, and so it's like really easy to approach it, and I think tools are typically the best way for people to start grokking what a server is, uh, and then going to prompts and resources from there.

[48:41](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2921s) Do you have share links to-

[48:43](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2923s) Yeah, definitely. I'll share links later. Yeah. In the red.

[48:46](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2926s) I guess that begs the question then, uh, but scanning the background-

[48:50](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2930s) At what point do we need servers where it's kind of a generic boilerplate model where

[49:20](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2960s) Yeah, so the question is, if a lot of these servers are simple, can LLMs just generate them automatically? The answer is yes. Um, if you guys have heard of Cline, which is one of the most popular IDEs that's open source, it has like thirty K stars on GitHub.

[49:35](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2975s) They actually have an MCP auto generator tool inside the app. You can just say, "Hey, I wanna start talking to GitLab. Can you make me a server?" And just auto generates on the fly.

[49:44](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2984s) Um-

[49:44](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2984s) So that's really should-- We should really not focus here on servers unless there's some special sauce that can't be handled at all.

[49:52](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2992s) That being said, I, I think that that works for like the simpler servers, like the ones that are closer to just exposing an API, but there are more complex things that you wanna do.

[50:00](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3000s) You'll wanna have logging or, or logic for data transformations. Um, but the answer is yeah, for the more simple ones, I, I think that's a pretty nor-normal workflow. Yeah.

[50:10](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3010s) Are you talking to any of GitLabs, Googles,

[50:16](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3016s) data that state for them?

[50:21](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3021s) Yeah. So the question is, are we talking to the actual owners of the services and the data? Answer is yes. Um, a lot of them-- A lot of the servers actually are official and public already.

[50:32](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3032s) So if I just scroll through official integrations, these are like real companies like Cloudflare and Stripe that have already built official versions of these. Um, we're also talking to, to bigger folks, um, but I can't speak to that yet.

[50:47](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3047s) Are they available to be [door closing]

[50:49](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3049s) They might also host the servers remotely. Yes. Yeah. Like, they'll build it, and then they'll also maybe provide the infrastructure to expose it. Yeah. In the back.

[50:59](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3059s) You described the practices you've seen that you've already

[51:06](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3066s) in-

[51:07](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3067s) Uh, you're asking about versioning as it relates to the protocol or to servers?

[51:11](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3071s) Servers.

[51:13](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3073s) Yeah. So, uh, the question is, how do we do best practices for versioning? Uh, all these servers are, uh, so far a lot of them are TypeScript packages or on NPM or on PIP.

[51:23](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3083s) Um, therefore, they also have version-- package versions associated with them. And so there shouldn't generally be, uh, code-breaking changes. There should be a pretty clear upgrade path. Um, but yeah, I don't think we actually have best practices just yet for what to do when a server itself changes.

[51:41](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3101s) Um, for something like-- Uh, I mean, generally, I think it might break the workflow, but I don't think it breaks the application if the server changes since, uh, as long as the, the client and server are both following the MCP protocol, the, the tools that are available might change over time or they might evolve.

[51:58](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3118s) Uh, but the model can still invoke those in intelligent ways. For resources and prompts, uh, they, they might break users' workflows if those resources and prompts changes, but, like, they'll still work, um, as long as they're being exposed as part of the MCP protocol with the, the right list tools, call tools, list resources, et cetera.

[52:16](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3136s) I don't know if that answers your question, though.

[52:18](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3138s) I was thinking more on the, the fuzzy side. If your tool changes, your tool change, then it ends up changing.

[52:26](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3146s) Right. Um, I think using versioning, uh, of the packages in-- themselves makes sense for that. And then I'm gonna talk a little bit about a registry, and, uh, having a registry-- MCP registry layer on top of all of this will also help a lot with that.

[52:41](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3161s) Yeah. Okay, I'll take one more and then continue. Yeah.

[52:45](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3165s) That forms a-- Because we were discussing those extensions, distribution of the server. So I wonder how I think about, especially for people who integrate,

[52:58](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3178s) because it's quite important.

[53:01](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3181s) Yeah. Question is, how are we thinking about distribution and extension system? I'll get there too.

[53:06](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3186s) Yeah.

[53:07](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3187s) Cool. Let's, let's keep going. So, um, back to...

[53:23](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3203s) So we've talked about one way to build effective agents, and I, I showed how to do that using the mcp-agent framework. Now I wanna talk about the actual protocol capabilities that relate to agents and building agentic systems.

[53:37](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3217s) Um, with the caveat that these are capabilities in the, the protocol, but, uh, it's still early days for how people are using these. And so I think a lot of this is gonna evolve, but these are some early ideas.

[53:47](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3227s) So one of the most powerful things that's underutilized about MCP is this, uh, paradigm called sampling. Sampling allows an MCP server to request completions, um, AKA LLM inference calls from the client, um, instead of the server itself having to go and implement interaction with an LLM or to go, you know, host an LLM or call Claude.

[54:10](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3250s) So what this actually means is, you know, in typical applications, the one that we've talked about so far, it's a client, um, where you talk to it, and then it goes and invokes-

[54:32](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3272s) Server, uh, to have some kind of capability to get user inputs and then decide, "Hey, I actually don't have enough input from the user. Let me go ask it for more information."

[54:41](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3281s) Uh, or, "Let me go formulate a question that I need to ask the user to give me more information." And so there's a lot of use cases where you actually want the server to have access to intelligence.

[54:51](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3291s) And so sampling allows you to federate these requests by letting the client own all interactions with the LLM. They can-- the, the client can own hosting the LLM if it's open source.

[55:02](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3302s) They can own, uh, you know, what kind of models it's actually using under the hood. And the server can request inference using a whole bunch of different parameters. So things like, um, model preferences, maybe the server says, "Hey, I actually really want, you know, specifically this version of Claude," uh, or, "I want a big model or a

[55:20](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3320s) small model. Uh, do your best to, to get me one of those." Um, the, the server obviously will pass through a system prompt and a, a task prompt to the client, um, and then things like temperature max tokens it can in request.

[55:33](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3333s) Uh, the client doesn't have to listen to any of this. The client can say, "Hey, uh, this looks like a malicious call. Like, I'm just not gonna do it."

[55:41](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3341s) And, uh, the client has full control over things like privacy, over the, the cost parameters. Maybe it wants to limit the server to, you know, a certain number of requests.

[55:51](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3351s) Um, but the point is, this is a really nice interaction because one of the design principles, as we talked about, is oftentimes these servers are gonna be something where the client has never seen them before.

[56:00](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3360s) It, it knows nothing about them, yet it still needs to have some way for that server to request intelligence. Um, and so we're gonna talk about how this builds up a little bit to agents, but just, uh, putting this out there as something you should definitely explore, uh, 'cause I think it's a bit underutilized thus far.

[56:18](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3378s) Cool. One of the other kind of building blocks of this is the idea of composability. So I think someone over there asked about composability, which is a client and a server is a logical separation.

[56:31](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3391s) It's not a physical separation. And so what that means is any application or API or agent can be both an MCP client and an MCP server. So if we look at this, this very simple diagram, let's say I'm the user talking to Claude for Desktop on the very left side, and that's where the LLM lives.

[56:48](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3408s) And then I go and make a call to an agent. I say, "Hey, can you go, uh, you know, find me this information?" I ask a research agent to go do that work.

[56:56](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3416s) And that research agent is an MCP server, but it's also an MCP client. That research agent can go and invoke other servers. Uh, maybe it decides it wants to call, you know, the file system server, the fetch server, the web search server.

[57:09](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3429s) Um, and it, it goes and, uh, makes those calls and then brings the data back, does something with that data, and then brings it back to the user. So there's this idea of, of chaining and of these interactions kind of hopping from the user to a client-server combination to the next client-server combination, uh, and so on.

[57:28](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3448s) And so this allows you to build these really nice, complicated or complex architectures, um, of, of different layers of LLM systems, where each of them specializes in a particular task that's particularly relevant as well.

[57:42](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3462s) Any questions about composability? I'll, I'll touch on, uh, agents as well soon. Yeah.

[57:46](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3466s) Yeah, quick question. [muffled] How do you think about that structure [muffled]

[57:58](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3478s) compounding errors [muffled] issue with it?

[58:10](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3490s) Yeah. So the question is: how do you deal with compounding errors if, uh, the system itself is, is complex and multilayered? I think the answer is the same as it is for complex hierarchical like agent systems as well.

[58:21](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3501s) Um, I don't think, uh, MCP necessarily makes that more or less difficult. Um, but in particular, um, yeah. In, in particular, uh, I think it's up to each successive layer of the, the agent system to, uh, deal with information, uh, or controlling data as it's structured.

[58:41](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3521s) So, like, to be more specific, you know, the, the third node there, the, the kind of the middle client-server node, uh, should collect data and fan in data from all of the other ones that it just reached out to, and it should make sure it's up to par or meets whatever data structure, JSON spec, uh, it needs

[58:56](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3536s) to before passing that data to the system right before it. Um, but I don't think that's special to MCP. I think that is true for, uh, all of these like multi-node systems.

[59:07](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3547s) Um, it's just this provides like a, a nice interface between each of them. Does that answer your question?

[59:11](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3551s) Yeah.

[59:12](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3552s) Cool. Sorry, I saw other hands. [muffled]

[59:16](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3556s) So if I go to the bottom of the layer, so model, model role is just to give the JSON or the thing is, uh, on top of that, if we are going to contract to solve via MCP, what are [muffled] ultimately, it seems like

[59:30](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3570s) any API can be, uh, either, uh, an MCP server, it can be an HTTP server also. What are the benefits for me if I'm hosting an MCP server or just a API as a contract for you?

[59:45](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3585s) Yeah. The, the question is, um, why are these-- and why do they have to be MCP servers as opposed to just a regular HTTP server? Um, the, the answer in this case for composability and like the layered approach is that each of these can basically be agents.

[59:59](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3599s) Um, like in, in the system that you're kind of talking about here, uh, it-- I, I think that there's-- there are, there are reasons for a bunch of protocol capabilities like resource notifications, like server-to-client communication, the server requesting, uh, more information from the client that are built into the MCP protocol itself, so that each of these interactions

[1:00:21](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3621s) are more powerful than just data passing between different nodes. Like, let's say each of these are agents. Like, the first agent can ask the next agent for, you know, a specific set of data.

[1:00:30](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3630s) It goes and does, does a bunch of asynchronous work, talks to the real world, brings it back, and then sends that back to the first client, which, um, that might be multi-step.

[1:00:39](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3639s) It might take multiple interactions between each of those two nodes. Um, and that's a more complex interaction that's captured within the MCP protocol that not-- might not be captured if it were just regular HTTP servers.

[1:00:52](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3652s) Let's say Google API or the file system that were MCP or just a content, it will be result with the same, right?

[1:00:59](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3659s) I think that the point I'm trying to make is that, uh, each of these-- So you're, you're asking, like, if, uh, the Google API or the file system things were just APIs, like regular non-MCP servers.

[1:01:12](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3672s) But MC-- Making it an MCP server in this, at least in this case, allows you to capture those as, uh, agents. As in, like, they're more intelligent than just, you know, exposing data to the LLM.

[1:01:22](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3682s) It's like the-- Each of them has autonomy. Um, you can give a task to the second server, and it can go and make a bunch of decisions for how to pull in richer data.

[1:01:31](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3691s) Um, you could, in theory, just make them regular APIs, but you lose out on, like, these being independent autonomous agents, each node in that system, in the way it interacts with the, the task it's working on.

[1:01:42](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3702s) Yeah.

[1:01:43](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3703s) So in terms of controlling flow-ups or independent groups and, uh, rate limits, is that just handled by the first server you call, or is there a more global way of managing them?

[1:01:53](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3713s) Yeah. Um, kinda depends t- on, on the builders, but I, I do think it's federated, uh, because the LLM is at the application layer. Um, and so that has control over, uh, how random rate limits work or how it should actually interact with the LLM.

[1:02:08](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3728s) Uh, it doesn't have to be that way. Like, in theory, if the server builder, like the first node, wanted to own the interaction with a specific LLM, maybe it's running open source on that specific server, it could be the one that controls the LLM interaction.

[1:02:22](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3742s) Uh, but in the example I'm giving here, the LLM lives at the very base layer and at the application layer, and it's the one that's controlling rate limits and control flow and things like that.

[1:02:30](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3750s) So quick follow-up is that supposing we want to pull from the, uh, previous client, right, and it's the last client that wants to pull from the previous client and it wants some user input, would that have to go all the way back?

[1:02:42](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3762s) Uh, if it wants user input, it does have to go all the way back. Yeah.

[1:02:45](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3765s) All the way back.

[1:02:46](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3766s) And MCP does allow you to pass those interactions all the way back and then all the way back forward. Yeah. Um, I'm gonna go on this side first. Yeah.

[1:02:55](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3775s) Um, do you have to elect a primary? Like, I'm zooming out a little bit, but if there's a discrepancy, it's this flat. Like, is there room for a tiebreak?

[1:03:06](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3786s) Uh, yeah. The question is, how do you elect a primary and how you make decisions in network? Uh, the answer is it's kind of up to you. I don't-- I'm not opining on, like, network systems themselves or how, uh, you know, these, these, like, logic-

[1:03:19](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3799s) But it's not a requirement?

[1:03:21](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3801s) It's not a requirement. It's not part of the protocol itself. It's just that MCP enables this architecture to exist.

[1:03:26](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3806s) Okay.

[1:03:26](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3806s) Yeah.

[1:03:28](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3808s) How does observability [in audible] with the file system first [in audible]

[1:03:42](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3822s) So, um, I think the idea-- So the question is, how do you do observability? How do you know the, the other systems that are being invoked? Uh, from a technical perspective, there's no specific reason that the application or the user layer would know about those servers.

[1:03:56](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3836s) Um, in theory, for example, like the, the first client application or, or the first MCP server you see there, uh, is kind of a black box. Like, it makes the decisions about if it wants to go invoke other sub-agents or, or other services.

[1:04:09](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3849s) And I think that's just how, like, the internet layer, like APIs work today. Like, you don't exactly know always what's going on behind the hood. The protocol doesn't opine on how observability should work or enforcing that you need to know the interactions.

[1:04:22](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3862s) That's really up to the, the builders and the ecosystem itself.

[1:04:25](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3865s) Just building on that, like, debugging sounds like a nightmare [laughs] where it's like, uh, just-- And, and so-- And not even, not even composability. Even without composability, it's like, uh, how do you-- Do you guys have best practices on this where now you don't even know, like you're calling a server that's created by somebody else?

[1:04:46](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3886s) Uh, yeah, you're right. If you call an API, you don't know what-- If I call a certain API, I don't know exactly what that API is gonna do. Like, uh, you know, based on the interface or how they describe the docs.

[1:04:58](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3898s) Mm-hmm.

[1:04:58](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3898s) Um, but the MCP server, if it's more than just a, like a wrapper on AI-- APIs that already exist, um,

[1:05:08](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3908s) like how can you tell-- how can you debug the kind of,

[1:05:12](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3912s) uh, that if you don't actually know what's even going on [in audible]

[1:05:16](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3916s) Yeah. So the question is, how do you actually make MCP servers debuggable, um, especially if it's more than just a wrapper around an API and it's actually doing more complex things?

[1:05:25](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3925s) The answer is it, uh, the protocol itself doesn't enforce like specific observability and, and interactions. It's kind of like incentive alignment for the server builder to expose useful data to the client.

[1:05:37](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3937s) Um, it-- The MCP does of course, have ways for you to pass metadata, um, between the, the client and the server. And so if you build a good server that has good debugging and, and actually provides that data back to the client, you're more likely to be useful and actually like have a good UX.

[1:05:53](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3953s) Um, but the protocol itself doesn't kind of en-enforce that, if, if that's kind of what you're asking. Um, which I think is the same answer for APIs. Like, people will use your API if it's ergonomic and it's good and it makes sense and provides you debugging and logs.

[1:06:06](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3966s) Um, so we think servers should do that. I think we do have best practices. Um, I don't know off the top of my head, but I can follow up with that.

[1:06:12](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3972s) So, so I guess somebody already asked this, but for best practices in building MCP servers, um, this kinda goes into that too, right? 'Cause now we're just talking about API wrapper, but when you're talking about resources and the prompts and the other stuff that you brought up, again, there's a whole lot of other things that, you know,

[1:06:27](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3987s) something goes wrong, okay, was it the res-- what was the resource I was given? Uh, it wasn't there. [door closing] I spelled the wrong tool.

[1:06:36](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3996s) Yeah.

[1:06:36](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3996s) Uh, it sounds like those are the kind of things that they are still developing, like best practices on how to build this.

[1:06:42](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4002s) That's right.

[1:06:42](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4002s) You can't have-- Like, best practices are still emerging. These are emerging practices. It's just too new.

[1:06:48](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4008s) Yeah. I, I think the answer is we will get there, like either Anthropic or like MCP builders themselves or the, the community will start to converge on best practices.

[1:06:55](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4015s) But I agree with you that there needs to be best practices on how to debug and stuff.

[1:07:00](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4020s) This is more of a, a, an observation to other architectural patterns that we have. If you have a microservice architecture with lots of microservices that you have to have a trace, and you have the techie that's going all the way through, and it's only when you need that microservice upstream to have reasoning that you're now turning it

[1:07:18](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4038s) into agentic. So I think there are patterns that we have that are analogous to what we're doing here. It's just like finally we're bringing in, "Hey, we also want this service to now reason."

[1:07:31](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4051s) That, that's exactly right. Yeah, just comment on, like, this is very similar to microservices, except this time we're bringing in intelligence, but there are patterns that exist that we should be drawing from.

[1:07:39](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4059s) Yeah. Um, yeah.

[1:07:41](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4061s) So I am like, uh, just refers to a REST API server, I can exhibit parameters potentially. Is there something similar for these MCP servers in the sense that let's say you have like a web search MCP server, and, um, you know, LLM says, "Yeah, uh, maybe you tell the LLM, 'Okay, go to Google and use web search,'

[1:08:02](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4082s) and you want to limit, for example, the number of pages."

[1:08:06](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4086s) Do you expect that to happen in natural language or, um, you know, by parameters and conditions we expect to create limits?

[1:08:17](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4097s) Yeah. The question is, um, let's say that the client wants some amount of control or influence over the server itself or the tool call, like, uh, limit the number of web pages you go and look like-- look at.

[1:08:27](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4107s) How do you do that? So yeah, one suggestion is by doing that via the prompt, like that's an obvious one that you can do. Uh, one thing we're thinking about is something called like tool annotations.

[1:08:37](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4117s) Um, these extra parameters or metadata that you can surface, uh, in addition to the regular tool call or specifying the tool name to influence something like, can you limit the number of tools, uh, or limit equals five.

[1:08:49](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4129s) That's something that the server builder and the tool builder inside that server would have to expose, uh, to be invoked by the, the client. But we're thinking about, at least in the protocol, a standard, uh, a couple of standard fields that could, could help with this.

[1:09:03](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4143s) So one example that comes to mind is maybe the server builder exposes a, uh, tool annotation that's read versus write. And so the client actually can now know, "Hey, is this tool gonna take action, or is it only just like read-only?"

[1:09:16](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4156s) Um, and I think the opposite vice versa of that is what you're talking about, where, uh, is there a way for the server to expose more parameters for how to control its behavior?

[1:09:25](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4165s) Yeah.

[1:09:26](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4166s) So when, um, along the lines of debugging here, realistically, you have local traces, you have logs. Um, has anyone wrote a, a MCP tool to help diagnose control chains of retrieval code and logs and, uh, looking through the problem?

[1:09:42](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4182s) Yeah. So question on, like, on DevX and how to actually, you know, look at the logs and actually respond to them. So one, um, shout-out is we have something called Inspector in our repo, and Inspector lets you go look at logs and actually make sure that the connections to servers are making sense.

[1:09:58](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4198s) So definitely check that out. I think your question is, uh, could you build a server that debugs servers? I'm pretty sure that exists, and I've seen it where it goes and looks at the standard IO logs and goes and make changes to, to make that work.

[1:10:10](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4210s) Um, I've seen servers that go and set up the desktop config to make this work. So yeah, the answer is definitely you can have loops here. I'll take the last one, uh, and then I'll come back to these at the end.

[1:10:19](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4219s) Okay. So this is not what [inaudible] It's similar to how a person would look at a server as asking for guidance. How do you think about like, uh, server security and, um, accounts that won't talk to you because you might be spam or something.

[1:10:37](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4237s) What do you think that server logs itself, uh, security information? Because [inaudible]

[1:10:47](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4247s) to be the next stage of this, I figure accounts.

[1:10:50](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4250s) But should be able to do everything [inaudible]

[1:10:56](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4256s) Yeah. The question is around governance and security and who makes the decisions about what a client gets access to. Um, I think a lot of that should be controlled by the server builder.

[1:11:06](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4266s) Um, we're, we're gonna talk about Auth very shortly, but that's a really big part of it. Like, uh, there should be a default way in the protocol to-- There, there is a default way in the protocol to do authorization authentication.

[1:11:18](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4278s) Um, and that should be a control layer to the end application that the server is connecting to. Um, and yeah, I think that's the design principle is like you could have not malicious clients, but clients that wanna ask you for all the information, and it's the server builder's responsibility to control that flow.

[1:11:35](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4295s) Yeah. I'm gonna keep going, and then I'll make sure to get back to questions in just a sec. Um, so I think we basically have covered this, but the com-combination of sampling and composability, um, I think is really exciting for a world with agents.

[1:11:50](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4310s) Um, specifically where if I'm an end user talking to my application and chatbot, uh, I can just go talk to that, and it's a orchestrator agent. That orchestrator agent is a server, and I can reach out to it from my Claude for Desktop, but it's also an MCP client.

[1:12:04](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4324s) And it goes and talks to an analysis agent that's an MCP server, a coding agent, another MCP server, and a research agent as well. And the-- this is composability, and sampling comes in where I am talking to Claude from Claude for Desktop, and the-- each of these agents and servers here are federating those sampling requests through the

[1:12:25](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4345s) layers to get back to my application, which actually controls the interaction with Claude. Um, so you get these really nice hier-- Well, they will exist. They don't exist yet, but you will get these really nice hierarchical systems of agents.

[1:12:39](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4359s) And sometimes these agents are gonna live, you know, on the public web, or they won't be built by you, but you'll have this way to connect with them while still getting the privacy and security and control that you actually want when you're building these systems.

[1:12:51](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4371s) Um, so in a sec, we're, we're about to talk about, uh, what's next and registry and discovery. Um, but this is kind of the vision that I personally really wanna see, and I think we're gonna get there, um, of this, like, connectivity layer while there are still being guarantees about who has control over the specific interactions in

[1:13:08](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4388s) each of these. Okay. I'll, I'll get to questions in, in a sec. I'm just gonna keep going. So we've talked about a few things. We've talked about how people are using MCP today.

[1:13:19](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4399s) Um, we've talked about how it fits in with agents. Um, there's a lot of really exciting things that a lot of you have already asked about, uh, that are on the roadmap and coming very soon.

[1:13:27](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4407s) So one, uh, is remote servers and auth. So, um, let me pause this to say what's going on. So first, um, this is Inspector. Uh, this is the application I was just talking about, where, um, it lets you, you know, install a server and then see all the kinds of various interactions.

[1:13:45](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4425s) Uh, Inspector already actually has auth support. So we added auth to the protocol about, uh, two, three weeks ago. We then added to Inspector. It's about to land in all the SDKs, uh, so you should go and, and check for that as soon as it's available.

[1:13:58](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4438s) But basically what we're doing here is we provide a URL to an MCP server for Slack. Um, this is happening over SSE, which, uh, as opposed to standard IO, SSE is the, the best way to do remote servers.

[1:14:11](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4451s) Um, and so I just give it the link, uh, which is on the left side of the screen there, and then I hit Connect.

[1:14:20](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4460s) And what happens now is that the server is orchestrating the handoff between the server and Slack. It's doing the actual authentication flow, and the way it's doing that is, uh, the protocol now supports OAuth 2.0, and the server deals with the handshake where it's going out to the Slack server, getting a callback URL, giving it to the

[1:14:42](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4482s) client. The client opens that in, in Chrome. The user goes through the flow and clicks, "Yeah, this sounds good. Allow." Uh, and then the server holds the actual, uh, OAuth token itself.

[1:14:53](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4493s) Um, and then the server, uh, federates the interactions between the user and, and the Slack application by giving the client a session token for all future interactions. Um, so the highlight here, and I think this is the number one thing we've heard since day one of launch, is this will enable remotely hosted servers.

[1:15:12](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4512s) This means servers that live on a public URL, um, and can be discoverable by people through mechanisms I'll talk about in a sec. But you don't have to mess with standard IO.

[1:15:21](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4521s) You can have the server fully control those interactions, those requests, and they're all happening remotely. The, the agent and the LLM can live on a completely different system than wherever the server is running.

[1:15:32](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4532s) Uh, maybe the server is an agent if you bring in that composability pie-piece we just talked about. Um, but this, I think, is gonna be a big, like, explosion in the number of servers that you see because it removes the DevX friction.

[1:15:42](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4542s) It removes the fact that you as a user even n-need to know what MCP is. You don't even need to know, you know, how to host it or how to build it.

[1:15:49](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4549s) It's just there. It exists like a website exists, and you just go visit that website. Cool. So any questions on remote servers actually? 'Cause I know a lot of people are interested in this.

[1:15:59](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4559s) Uh, when you're using the auth protocol, are you also controlling the scope of

[1:16:03](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4563s) Yeah.

[1:16:04](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4564s) People do an adaptation of it. Um, say like to increase the level of access that they have sometimes. So like is there textual limits here to control the scope?

[1:16:15](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4575s) Yeah. I think the question is, um, does our support of OAuth also allow for, it sounds like scope change or like-

[1:16:23](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4583s) A-a-again, starting off with basic permissions, but allowing people to request elevated permissions-

[1:16:29](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4589s) Yeah.

[1:16:30](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4590s) And for those to be respected through the server protocol.

[1:16:33](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4593s) Yeah. Um, like elevating from basic to advanced permissions. I think in the first version of it, it does not support it out of the box, but we are definitely interested in evolving our support for auth.

[1:16:43](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4603s) Thank you.

[1:16:44](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4604s) Yeah.

[1:16:44](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4604s) I'm not sure if this is true. But you said that the server then holds the token. I just want to know if it's

[1:16:57](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4617s) So, uh, the question is, uh, isn't it a bad thing that the server holds the actual token? I think if you think about the design principle of the server being the one that actually is closest to the end application of Slack or wherever you want the data to exist, like let's say Slack itself, uh, builds a public

[1:17:18](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4638s) MCP server and decide-- decides the way that people should auth into it, uh, I think Slack will want to control the actual interaction between that server and the Slack application.

[1:17:28](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4648s) Um, and then the, the way that-- I, I think the fundamental reason for this is clients and servers don't know anything about each other before they start interacting. Um, and so giving the server more control over how the interaction with the final application exists, um, I think is what allows there to be a separation.

[1:17:49](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4669s) Does that kinda make sense?

[1:17:51](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4671s) Um, yeah. I mean, I guess is it correct for me to be particular about which MCP servers I auth through given that the server will own the tokens?

[1:18:06](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4686s) Yes. Uh, you should be judicious about what servers you connect to. I think that's true for all web apps today as well.

[1:18:26](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4706s) For what servers they have access to. But yes, trust of servers is gonna be increasingly important, um, which we'll talk about with the registry in just a second.

[1:18:34](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4714s) So is the vision for, uh, servers to be like RESTful APIs, um, or is it to complement? Like I understand that we could sit on top of the RESTful API, but is the vision that you don't expose anything on the server

[1:18:54](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4734s) like a RESTful API and it's focused with what you want to like have built?

[1:19:00](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4740s) Yeah. The question is: how does this fit in with RESTful APIs, and does it interact? I think, uh, MCP is particularly good when there's, uh- I don't know, data transformations or some kind of logic that you wanna have on top of just the, the interaction over REST.

[1:19:14](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4754s) Um, maybe that means there are certain things that are better for LLMs than they would be for just a regular old client application that's talking to a server. Uh, maybe that's the way that the data is formatted.

[1:19:24](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4764s) Maybe that's the amount of context you give back to the model. Um, you get a request, uh, you, you get something back from a server, and you say, "Hey, Claude, like, these are the five things you need to pay attention to.

[1:19:35](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4775s) This is how you should handle this interaction after this." The server is controlling all that logic and surfacing it. RESTful is gonna still exist forever, and that's gonna be more for those stateless interactions where you're just going back and forth.

[1:19:46](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4786s) You just want the data itself. Yeah. Noah?

[1:19:54](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4794s) About MCP, one of the things that like when it comes to things like regressions on our tools here, um, they like change like prompt descriptions or

[1:20:03](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4803s) Mm-hmm. [background noise]

[1:20:03](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4803s) when it comes to wrapping our tools into MCP, how do we kind of think about regressions for evals? How do like, you know, like DSPy-style optimizations so that way our tools are called correctly?

[1:20:18](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4818s) Like how complex [background noise]

[1:20:21](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4821s) Yeah. Um, the question is: how do we think about regressions as servers change, as tool descriptions change? How do we do evals? Um, so a couple of things. One is we're gonna talk about the registry in just a sec, but I, I-- this is probably something we talked about with versioning, where you can pin a registry, and

[1:20:40](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4840s) as it changes, you should test that new behavior. Um, I think that this doesn't change too much about the evals, evals ecosystem around tools. Um, you might imagine, like a lot of the customers that we work with, we help them go and build these frameworks around how their agent talks to tools, and that's, you know, what's the

[1:20:57](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4857s) right way? What-- When should you be triggering a tool call? How do you handle the response? Um, these are preexisting evals that exist or should exist. Um, I think MCP makes it easier for people to build these systems around tool calls, but that doesn't change anything about how robust these evals need to be.

[1:21:15](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4875s) Um, but it does make it easier, right? Because you could, at, at least the way I think about it is like I have my MCP server one point O, my builder, my developer publishes one point one, and then I just run one point one against the exact same evals framework, and it provides this really nice like diff,

[1:21:28](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4888s) I guess. Um, yeah, I don't think it changes too much about the needs of, of building evals themselves. Yeah, just the ergonomics.

[1:21:35](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4895s) Hey, can I confirm, is this available right now? I looked at your roadmap, and it still says that it's on the roadmap.

[1:21:41](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4901s) Um, it's in the draft spec. It's in-- There's an open PR in the SDKs, so it's like, I would say days away. [background noise]

[1:21:50](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4910s) Yeah. Uh, it is in Inspector, though. It's like fully implemented in there, so check it out. Cool. I wanna go to registry because, uh, a lot of questions about registry.

[1:21:59](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4919s) So a huge, huge thing that we've seen over the past two months is there's no centralized way to discover and pull in, uh, MCP servers. You've probably seen the, the servers repo that we launched.

[1:22:10](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4930s) Uh, it's kind of a mess. Um, there, there are like a bunch that we launched, there are a bunch that our partners launched, uh, and then like one thousand that the community launched, and then a whole bunch of different ecosystems have spun up around this, um, which is pretty fragmented.

[1:22:23](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4943s) And part of the reason is like we didn't think it would grow this fast, um, and so we weren't quite ready to, to do that. But what we are working on is an official MCP registry API.

[1:22:34](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4954s) This is a unified and hosted metadata service, uh, owned by the MCP team itself, but built in the, the open. Um, that, that means the schema's in the open.

[1:22:43](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4963s) The actual, uh, development of this is completely in the open, uh, but it lives on an API that we're, we're owning just for the sake of there being something hosted.

[1:22:51](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4971s) And what it allows you to do is have this layer above the various package systems that already exists, where MCP servers already exist and are deployed. These are things like NPM, uh, PyPi.

[1:23:03](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4983s) Um, we've started to see other ones, uh, uh, develop as well around Java and Rust and Go. But the, the point is, a lot of the problems that we've been talking today-- talking about today, like, uh, you know, how do you discover what the protocol for an MCP server is?

[1:23:16](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4996s) Is it standard IO? Is it SSE? Does it live locally on a file that I need to go and build and install, or does it live at a URL?

[1:23:25](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5005s) Uh, who built it? Are they trusted? Uh, was this verified by, you know, if Shopify has an official MCP server, did Shopify bless this server? Um, and so a lot of these problems, I think, are gonna be solved with a registry.

[1:23:37](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5017s) Um, and we're, we're gonna work to make it as easy as possible for folks to port over the e-entire ecosystem that already exists for MCP servers. Uh, but the point is, this is coming, uh, it's gonna be great, and we're very excited about it because I think a huge problem right now is discoverability, and people don't know

[1:23:54](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5034s) how to find MCP servers, and people don't know how to publish them, uh, and, and where to put them. Um, so we're very, very excited about this. And the last thing I'll touch on is, is versioning, uh, which a lot of people are asking about.

[1:24:05](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5045s) But you can imagine that this has its own versioning, where there's this log of, hey, what's changed between this and this? Like, uh, maybe the, the APIs themselves didn't change, but I added a new tool, or I added a new tool description or changed it, uh, and this allows you to capture that within this central ecosystem or,

[1:24:22](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5062s) uh, metadata service.

[1:24:23](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5063s) When [background noise]

[1:24:25](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5065s) When? Um, soon. I, I-- It's under development. We're actually working with, uh, Block, for example. Like, they're one of the open source folks that we work pretty closely with on MCP.

[1:24:36](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5076s) Um, but it's coming. There's a spec, and I've, I've read it. [background noise]

[1:24:44](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5084s) Yeah. So question is: can companies host their own registry? Yeah, we think of it, I think, kind of like Artifactory, where there's a public one, there's, there's an open registry.

[1:24:52](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5092s) You can still obviously do your own. Um, the nice artifact of this as well is, uh, there are ecosystems like Cursor or like VS Code, uh, where you could hook into-- If you have an existing application and marketplace that you work with, you just hook into the API as like a second set of servers.

[1:25:08](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5108s) But we are not gonna opine on what the UI for that necessarily looks like. We're just providing the data.

[1:25:16](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5116s) To, uh, putting something in the registry that's not even an NPM or Python module, it's just that SSE endpoint?

[1:25:23](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5123s) Uh, yes. Yeah. Uh, that's a great point because, yeah, not all of these need to live on NPM. I think, uh, yeah, the answer is yes. Basically, we can just let you put in a URL as long as it's, like, trusted and, and you provide more metadata.

[1:25:39](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5139s) Oh, sorry. Yeah.

[1:25:40](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5140s) Similar question. How do you think about, uh, like, not like this, and I think about maintaining a fleet of ten thousand machines that

[1:25:59](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5159s) When you say execution, um, do you mean, like, how to actually surface these tools and, like, let them be built? Or, like, can, can you say more about that?

[1:26:09](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5169s) More like, you know, if it's not integrated, it's not backed by, how, how do I try out the tool?

[1:26:16](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5176s) As essentially the Docker image.

[1:26:19](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5179s) Yeah, I mean, it could actually just be Docker. We, like, work really closely with Docker themselves, and they have a-- an exact mirror of that repos-- the servers repo, but it's all Docker images, and they've done the whole build system.

[1:26:31](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5191s) Uh, so it literally could just be Docker. Um, there's also a world where it's entirely remote servers. Like, maybe you self-host, and you don't want anyone to deal with building, uh, so you just publish it at a URL as well.

[1:26:43](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5203s) Yeah.

[1:26:44](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5204s) What's your extension for you considering that there's payments or permission boundaries?

[1:26:51](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5211s) Payments and permission boundaries. So haven't thought about payments yet. Um, it's not something we're thinking about right now. Permission boundaries, um, what do you mean by that? Does that mean, like, who gets to install or, like, look at one of these servers?

[1:27:06](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5226s) Usually, you wanna follow the principle of least privilege.

[1:27:11](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5231s) You know, Dropbox does a great job of scopes, okay? It's not everyone. So we, you know, we kinda trace the core data governance [door closing] of the seed developer.

[1:27:23](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5243s) But when you bring up data governance, that's the first time I just wanna make a decision.

[1:27:31](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5251s) Yeah, it's a good question. I think we've touched on this a bit, and this sounds a little bit separate from the registry API or, like, maybe parallel. Um, honestly, I, I think best practices are still emerging.

[1:27:42](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5262s) That, that's the real answer. Like, people are still figuring out the right way to do data governance around this. Um, so yeah, I don't really have, like, a-- like, the authoritative answer on this just yet.

[1:27:53](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5273s) What do you think about other model, uh, production services using their, uh, registry? Because they can obviously opinionate it. Like, do you know where, where like Claude recognizes these servers better than other models?

[1:28:07](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5287s) Or can everybody talk about other models?

[1:28:15](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5295s) Um, so I think our philosophy or, like, the principle maybe generally about open source is we built it, we launched it, and we want our products to be the world's best MCP clients, but they're not gonna be the world's only MCP clients, and we are totally fine with that.

[1:28:31](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5311s) Uh, we have and are talking to other foundational model providers. Can't comment on, like, who, but, uh, the, the point is this is open, and we intend for it to be open, and if that creates more competition, um, that's broadly good, and I think it's good for users, and it's good for developers.

[1:28:47](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5327s) Um, so I think there will be periods of time where Claude and our first-party services and APIs are the best. Uh, that might always-- not always be the case, and I think that's, that's fine, and that's a good thing as well.

[1:28:58](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5338s) But, um, yeah, we'll, we'll talk to other model companies if they're down.

[1:29:03](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5343s) Um, just doubling down on that one for the last one. What-- So is there an advantage to using your models in MCP right now? Or is there-- Can I just swap in someone else, and it's not really

[1:29:15](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5355s) Uh, there is no specific advantage rela-relating to MCP, uh, that requires you to use Claude with MCP. Claude is just better for many reasons, but, like- [laughing] That's--

[1:29:28](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5368s) I mean, it's true. Uh, but that's, that's more about, like, Claude is just really good at tool use and agentic work, and that's not about fun-- something fundamental with MCP itself, at least for now.

[1:29:38](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5378s) Um, so you mentioned, like, uh, the client is the great client. I'm just wondering if you have any instances where the server is kind of performing some action on the client.

[1:29:49](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5389s) Um, when I think about it, it seems like the application code of the client is calling the server, but that's actually-

[1:29:59](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5399s) Yeah. Um, the question is, like, how do we think about servers being more proactive or initiating connections to the client? So, uh, there's a lot that we're thinking about here for server-initiated actions.

[1:30:12](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5412s) So the simplest one that we can think about, uh, that already is supported is server-initiated notifications. When a resource changes or the server is maintaining a file or a log list, and it wants to tell the client, "Hey, I just made an update to this," or a new, uh, a new resource is available.

[1:30:27](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5427s) Um, when it comes to sampling, there isn't something in the protocol just yet for the server initiating sampling from scratch, um, where maybe it, it makes some decisions on its own, and it's-- it reaches out.

[1:30:38](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5438s) Uh, that's-- that is something we're going to build, um, where the server will say, "Hey, actually, like, completely unrelated, like, you didn't ask me any questions, but I wanna start this interaction with you," um, and it reaches out to the client, and the client is ready to receive those messages.

[1:30:51](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5451s) Follow-up is, like, the server can have access to the client. I'm just wondering how it would,

[1:30:59](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5459s) like, call, or is it supposed to have it?

[1:31:03](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5463s) The, the server reaching out to the client would happen if, like, the system itself decides it needs something, like deterministically. Maybe it-

[1:31:10](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5470s) Predefined.

[1:31:11](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5471s) Not, not even predefined. It could be event-driven. It could be like it just got a request from a user from o-- some other system, got an API request, and it initiates the client thing.

[1:31:18](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5478s) Uh, also, if you think about composability, the server could, in theory, also be a client and have its own LLM that it controls. Uh, so that's another reason why it could initiate connections.

[1:31:27](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5487s) Yeah.

[1:31:35](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5495s) There will be like a practical guidelines. If that was for an existing API, like either you could have one that does standard IO calls the API from your local server, just creates their own like SSE MCP server.

[1:31:54](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5514s) I mean, do you have any guidelines for that or-

[1:32:00](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5520s) Yeah. The question is guidelines, uh, between standard IO and SSE. The answer is like MCP is transport agnostic. Um, so the actual like behavior and the interactions between the client and server don't matter about, uh, you know, the, the fundamental nature of like the underlying transport.

[1:32:16](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5536s) That being said, the divide that we've seen so far is local or in-memory communication happens over standard IO, and remote is gonna happen over SSE. Um, and I think that's the pattern that makes most sense.

[1:32:27](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5547s) But, uh, again, it's, it's transport agnostic. If you wanna build your own transports, uh, and support them with MCP, you can easily do that.

[1:32:35](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5555s) We add some way for clients to communicate without having to go through the agent's model. There are so much that we could do,

[1:32:47](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5567s) uh, to rely on, um, Claude, uh, for doing that task.

[1:32:53](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5573s) Yeah.

[1:32:54](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5574s) Most we have read all the repositories and then the ones that we have been using the last two years.

[1:33:00](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5580s) Yeah.

[1:33:01](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5581s) Uh, the first call of giving my, uh, average employees, it is like two thousand times.

[1:33:07](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5587s) Yeah. Question is, does the, the model have to be in the loop to interact with the server? The answer is no. Uh, the server exposes a standard set of APIs or, um, that's probably the wrong word to use, but a standard set of functions.

[1:33:18](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5598s) So call tools, list tools, call resources, list resources. Um, the, the client application can call those deterministically. Um-

[1:33:25](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5605s) But if you want like two different apps, like two different tools to transfer information remotely, there's this way that this would text. And it is something like a firewall that it's like, imagine like the first one is a pretty big JSON and just gives you a tap.

[1:33:38](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5618s) And then the other MCP is able to get that tap and access the JSON, and the model doesn't even see the full JSON.

[1:33:45](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5625s) Oh, interesting. Are you talking about like server to server communication perhaps as well?

[1:33:49](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5629s) Um, so that would be like, imagine that you have a tool that says like, give me my cost structure.

[1:33:54](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5634s) Mm.

[1:33:54](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5634s) One that is like global. It's like close all my cost structure. The, the, the communication between the both tools will have to read the text through the model.

[1:34:04](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5644s) Mm.

[1:34:04](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5644s) This one is done.

[1:34:05](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5645s) I see. Yes, yes.

[1:34:06](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5646s) Long list, and it will pass it to the second one. I just want to say like, well, this is the list, but we just want to have a firewall next year.

[1:34:14](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5654s) So the second one is like, okay, give me the list.

[1:34:17](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5657s) Yeah.

[1:34:18](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5658s) And that's what we think they want.

[1:34:19](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5659s) I don't think there's a built-in way in the protocol to do this today. Um, a lot of the interactions do have to go back to the client before it allows the tools to talk to each other.

[1:34:29](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5669s) And the main reason for that is servers don't really know that other servers exist for the most part. Uh, that being said, I-- pretty sure it's possible, like it's pretty flexible, so I, I think you could make that happen.

[1:34:39](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5679s) It's just not like a first-class thing that we support.

[1:34:43](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5683s) Follow-up, I think that it's quite also, um, my understanding of the model comes with the-- due to this idea of JSON tool calls. It takes the schema, the model generates the arguments based on that schema, and then

[1:34:55](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5695s) Mm-hmm.

[1:34:57](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5697s) And, um, there's been like this recent research that involves trying to use like code generation to generate Python code, which is like functions will actually execute the code instead of, um, generating new JSON schema.

[1:35:10](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5710s) So to me, it sounds like there's, there's a bet that like this function calling JSON schemas will evolve, but it has those downsides like what, what you just mentioned.

[1:35:19](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5719s) Um, with like this code approach, I generate code that can save the output in a variable. I don't need to see all the text in each and every-- can pass it to another function and so on.

[1:35:28](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5728s) So, um, what's your opinion on, on that kind of things? How does this code generation, for example, fit in the model-conscious召 code versus some tools to the MCP?

[1:35:39](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5739s) To be quite honest, I don't know or like I, I don't have a strong opinion on this. Um, but yeah, happy to chat with you after.

[1:35:45](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5745s) Yeah.

[1:35:45](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5745s) If that makes sense. Okay, I'm gonna keep going. Um, I wanna talk about real quick why registry is, is amazing, um, besides the reasons of ergonomics and verification, all that stuff we've talked about.

[1:35:56](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5756s) But for agents specifically, uh, an MCP server registry allows you to make agents self-evolving. What that means is you can dynamically discover new capabilities, new data on the fly without act- having to know anything about those from the time that that agent was initialized or programmed in the first place.

[1:36:15](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5775s) So if you're a user, and you have this general coding agent that knows exactly how you work and knows the systems that you usually already have access to, and it has a control flow that really works well for you, you say, "Can you go check my Grafana logs?

[1:36:28](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5788s) Uh, I think something's wrong with them, and can you go fix this bug?" Uh, let's say the agent wasn't programmed to know that the Grafana, uh, server existed. So it's gonna go talk to our registry.

[1:36:37](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5797s) It's gonna do a search for an official verified Grafana server, uh, that has access to the right APIs. Uh, and then it's gonna install or invoke that server. Maybe it lives on, uh, remote over SSE.

[1:36:49](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5809s) Uh, and then go and do the actual querying and go and fix, fix the bug. Um, so this is a pretty simple example, but the point is, as Barry mentioned in his talk a couple of days ago at this conference, agents are gonna become self-evolving by letting them discover and choose their own tools.

[1:37:04](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5824s) And that makes that augmented LLM system that we've talked about even more powerful because you don't have to prepackage these. You don't have to predefine these. The agent itself will go out and look for them and make itself better.

[1:37:15](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5835s) It gives itself context. Um, and I just wanna close that loop because I think that's gonna be really powerful, and, and I'm really excited for that.

[1:37:23](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5843s) When I see that, that looks amazing. Also, the registry, I think people think about that.

[1:37:29](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5849s) My client now installed an essentially arbitrary code on my machine. How are you thinking about getting some control of some integrated, some enterprise systems control over what actually happens on the machine?

[1:37:40](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5860s) Yeah.

[1:37:40](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5860s) Especially to the cross-client, right? Say it's a client problem.

[1:37:46](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5866s) I want to kind of vice versa. I guess I'll come next. Peter can comment on my thoughts and something you found.

[1:37:52](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5872s) Yes. The question is: How do you enforce control over arbitrary servers, arbitrary access? I think the Artifactory example is a really common one. Like, you'll-- You can self-host registries and federate which ones are approved or not approved.

[1:38:04](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5884s) Um, you could also, instead of using, let's say, if we had a search API, you could have a whitelist of specific servers and allow there to be a tool in between, uh, where that agent has to go through that tool, and the tool filters which servers it has access to.

[1:38:19](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5899s) Um, there's also the concept of verification, uh, like we'll, in the registry, figure out how to do this, but, uh, allowing there to be an official Shopify server, an official Grafana server, um, which of course helps with this just a little bit.

[1:38:30](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5910s) But largely, it, it will follow similar things to like Artifactory and enterprise tools as they exist today.

[1:38:39](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5919s) State. Digital theme parks are becoming common.

[1:38:43](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5923s) This?

[1:38:44](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5924s) Yeah.

[1:38:44](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5924s) This is the future. Yeah. Not something that I currently am using, but I don't think it's very far away.

[1:38:52](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5932s) Do you think we've, uh, trust agents enough yet?

[1:38:57](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5937s) I trust agents to do it correctly from a functional perspective. I don't trust yet, like, the, the servers themselves because there isn't, like, a great registry and all that kind of stuff.

[1:39:08](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5948s) But the Claw-- or, like, again, uh, models are, are good enough already at, like, deciding which tools to use among hundreds. Uh, so I do trust that part of it.

[1:39:17](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5957s) Cool. Um, we're getting close to time, so I'm gonna keep going. There's another complement to server discovery, uh, that's different from a registry, and that is the concept of a .well-known.

[1:39:27](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5967s) Um, on the top here, this is not a real URL, but let's say Shopify had a .well-known/mcp.json, and that provided this, this nice interface for, you know, "Here's Shopify.

[1:39:39](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5979s) We have an MCP endpoint that you should know about." Uh, it has the resources and tools capabilities, and you auth with it, uh, using OAuth 2.0. And what that means is, if I'm a user and I talk to my agent and I say, "Hey, help me go manage my store on shopify.com."

[1:40:05](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=6005s) And so this is a really nice complement to the registry, where the registry is focused on discovery and verification and the ability for people to find tools from scratch.

[1:40:16](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=6016s) But if you also wanna go with top-down approach, where you know you wanna talk to Shopify or you, uh, have an agent that's going and looking around on the internet, um, it can go and check this, uh, .well-known as a verified way of, "Hey, these tools do exist, and, uh, this is how you use them," and, and

[1:40:32](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=6032s) that's really powerful. And a specific thing that I'm particularly excited about is there's a really nice complement to computer use. Um, Anthropic released computer use model in October, uh, or just our regular model is a computer use model.

[1:40:44](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=6044s) And what it allows you to do is go and click around in these systems and these UIs that it's never seen before that don't have APIs that it can go and interact with.

[1:40:52](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=6052s) But what if you could have that plus mcp.json? There's a predefined way for that agent to go and call the APIs that are surfaced by shopify.com. But for the long tail where that doesn't work, it can use computer use.

[1:41:06](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=6066s) It can click around on the UI, it can go log in, it can go interact with buttons, and I think the world where those coexist inside one agent is the future, and I think that's something we're thinking about.

[1:41:17](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=6077s) Um, I'm sure other people are thinking about it as well, and I think MCP is gonna be a, a big part of that.

[1:41:25](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=6085s) Cool. I'm gonna keep going, and I'll take questions at the end. Uh, actually, this is the last slide. But, uh, besides everything that we've talked about today, uh, there's a lot more things that we're thinking about in the medium term.

[1:41:34](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=6094s) Um, this is roughly in order of, uh, how much we're thinking about it right now. But, uh, there's a big discussion, this is a bit granular, about stateful versus stateless connections.

[1:41:44](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=6104s) Right now, MCP servers are somewhat stateful. They, they hold state around the connection between the server and client. Uh, but a lot of folks are interested in these more short-lived connections where the client can disconnect from an MCP server, go offline for a little bit, come back later, and continue the conversation or, or the request, uh, i-in

[1:42:02](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=6122s) the same way without having to re-provide data. So we're working on this, um, idea around maybe that there's a bifurcation between the more basic capabilities, where it's the client asking the server for things, versus, uh, capabilities where the server is asking clients for things.

[1:42:17](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=6137s) And, uh, I think this is gonna be really elegant, but, uh, you can imagine for more advanced capabilities like sampling or server-to-client notifications, they use something like SSE, which requires there to be a long-lived connection.

[1:42:30](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=6150s) But for short-lived things where it's just say, "Hey, can you help me invoke this tool?" Uh, maybe that's a, a more short-lived like HTTP or a regular request that doesn't require a long-lived connection.

[1:42:40](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=6160s) Streaming, big one we're thinking about, is, um, how do we stream data and actually have, like, chunk-- multiple chunks of data arrive at the client from the server over time, uh, how to f- uh, support that first class in the protocol.

[1:42:52](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=6172s) Namespacing, uh, which is also somewhat relevant to agents and, and registries as we've been talking about. But right now, tools, if you install ten servers, they have tools of the same name.

[1:43:02](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=6182s) There is conflict, uh, often, and, like, there isn't a great way right now to separate that other than, like, appending the server plus the tool name before you surface it.

[1:43:10](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=6190s) I think the registry is gonna help a lot with this, but we also wanna f- uh, kind of allow this to exist first class in the protocol, uh, and maybe even allow people to create these, like, logical groups of different tools that are prepackaged into, uh, a really nice, like, package of, I don't know, finance tools that

[1:43:26](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=6206s) are specific to these finance services that people care about. Uh, and finally, I think someone asked about this over there, but, uh, proactive server behavior, uh, elicitation, where the server is either event-driven or has some kind of deterministic system where it decides it needs to go and ask the user for more information or notify them about something.

[1:43:45](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=6225s) Uh, we're just trying to figure out better patterns for that existing in the protocol.

[1:43:48](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=6228s) Okay. One minute left today.

[1:43:49](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=6229s) Cool. That's my talk. Uh, my name is Mahesh. Uh, you can reach out at [REDACTED:email_address], LinkedIn. I don't really use Twitter, but I felt compelled to put it on there.

[1:43:59](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=6239s) I'm not gonna respond to you on Twitter, though. Um- [laughs] But yeah. Thanks so much for listening. This was really great. [applause] [upbeat music]
