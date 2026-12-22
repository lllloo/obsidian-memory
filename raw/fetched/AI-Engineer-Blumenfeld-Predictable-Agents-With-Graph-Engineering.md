---
title: "Make Your AI Agents Predictable With Graph Engineering - Zachary Blumenfeld, Neo4j"
description: Neo4j 的 Zachary Blumenfeld 示範把成功的執行編譯成 skill，檢查規則、分流例外並記錄判斷在何處介入決策
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/g_NgCLTibiM-make-your-ai-agents-predictable-graph-engineering
published: 2026-11-03
tags:
  - ai-agent
  - knowledge-graph
---

> [影片](https://www.youtube.com/watch?v=g_NgCLTibiM)，上架日以台灣時間計。場次：AI Engineer New York 2026（2026-10-12 至 2026-10-14）。AI Engineer 官方閱讀頁由 defuddle 轉存，導言與 Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-446ff4c3f307d2bffaa9&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

A loan agent can reach the right decision and still leave a reviewer wondering whether it followed policy. Zachary Blumenfeld of Neo4j shows how to compile successful runs into a skill that checks the rules, routes the exceptions and records where judgment entered each decision.

![](https://i.ytimg.com/vi/g_NgCLTibiM/hqdefault.jpg)

## Slide chapters

18 slide and demo groups · Timestamps are approximate.

![Neo4j introduces predictability, governance and portability as goals for agent systems.](https://assets.ai.engineer/sites/aiecode2025/sha256/4df583847131c6594f00f8cb40efdfb2eb3dea83e53beb8ed80157d743b4c3ac.webp)

Graph engineering for agents 0:11 Neo4j introduces predictability, governance and portability as goals for agent systems.

![A note connects the new term to earlier work on state machines, workflows and knowledge graphs.](https://assets.ai.engineer/sites/aiecode2025/sha256/dc1f3f840e6cd713fcdc762f42188b6247c92fbf47d0cea7f098d819a6acb377.webp)

Where graph engineering came from 0:58 A note connects the new term to earlier work on state machines, workflows and knowledge graphs.

![The second view emphasizes the graphs that specify control flow and reusable procedures.](https://assets.ai.engineer/sites/aiecode2025/sha256/eeea1217188f1dc7c96e8aca6c0028037e576bc0a3981abe594ae2f9388b091f.webp)

Three roles a graph can play 2:41 The second view emphasizes the graphs that specify control flow and reusable procedures.

![The final column separates the graph from the runtime used to execute it.](https://assets.ai.engineer/sites/aiecode2025/sha256/afc16bd155e695e3dae41312eda0cc6a71a97598a2963be681fda802762c1bc1.webp)

Predictability, governance and portability 3:30 The final column separates the graph from the runtime used to execute it.

![A grid compares orchestration approaches in LangGraph, Agent Development Kit and other frameworks.](https://assets.ai.engineer/sites/aiecode2025/sha256/7729273e51c5d388ad10eb93feaecb7c1b53d4b313cb0e1886c1524974c4622c.webp)

Graphs in the runtime 3:52 A grid compares orchestration approaches in LangGraph, Agent Development Kit and other frameworks.

![Examples connect context, temporal memory, evidence and policy to the questions an agent can answer.](https://assets.ai.engineer/sites/aiecode2025/sha256/8ba84ba4fa7fa71473ad5045aac1b6bfb36cce625bf4f5efe152eb5dc5a71714.webp)

Graphs in the data 4:14 Examples connect context, temporal memory, evidence and policy to the questions an agent can answer.

![A diagram separates agent runtimes from the layer that stores context, memory and reusable skills.](https://assets.ai.engineer/sites/aiecode2025/sha256/f2e56407fa71a069d80dea3d85f58cfe2fbf79970b6abe0b6794ee5c15878650.webp)

The knowledge layer 4:36 Neo4j puts the graph between systems of record and agent runtimes. Business rules, memory and reusable skills live together, so agents built with different frameworks can access the same knowledge through standard interfaces.

![The platform diagram places agent applications above graph tools, databases, analytics and virtual graphs.](https://assets.ai.engineer/sites/aiecode2025/sha256/aa83d2fbcbfae6b768e77f5579faedcdd4243b4a95024189f36eeab51f2a8a10.webp)

Building the knowledge layer 5:13 Neo4j’s database, analytics and virtual graphs form the foundation. Tools above them load and explore data from multiple sources. The Graph AI layer then gives agents memory and a shared context graph.

![A graph connects conversations and messages with reasoning steps, tools and longer-term knowledge.](https://assets.ai.engineer/sites/aiecode2025/sha256/392bf2b7921aa21603bb5bb660b189d0ddb8cfe3272e858d98389a7a6c990da9.webp)

Linking memory and context 6:00 Follow a message into the reasoning trace it triggered, then through a tool call to the organization it retrieved. The same graph links that organization to a person mentioned in the conversation, connecting the agent’s actions to enterprise knowledge.

![The Agent Instruction Protocol diagram turns a written skill into linked execution steps.](https://assets.ai.engineer/sites/aiecode2025/sha256/609911188ea14635edf5cf7083db33a244fa9f8808a83847c2afc9c991582734.webp)

Compiling a skill into a graph 6:26 Neo4j’s Agent Instruction Protocol turns a written SKILL.md and its supporting files into a graph of decisions, routes and executable steps. Validation and functional tests send the draft back for revision if it misses the author’s intent or restricts the agent too much.

![A bar chart and table compare task results with and without a compiled procedure.](https://assets.ai.engineer/sites/aiecode2025/sha256/813ad67455fe83befd8af02217a59e0753cb8bb900df901458117ed820ed823f.webp)

SkillsBench results 7:28 Across 27 SkillsBench tasks with five trials each, Claude Sonnet’s pass rate rose from 53.3% with human-curated skills to 67.4% with AIP. Mean reward rose from 0.599 to 0.705. AIP won 12 tasks, tied 13 and lost two.

![Three panels trace skill distillation from a workspace memory graph to an agent skill package.](https://assets.ai.engineer/sites/aiecode2025/sha256/ad565106a337d8e81e477b42a27c6e4e8a1ca450222de146ac91012af8a302ec.webp)

From memory graph to agent skill 8:08 NAMS derives a skill’s steps and dependencies from a recorded execution trace. The LLM only writes descriptions from cited sources. Each step links back to the memory graph, so teams can spot drift and repair individual steps as the underlying data changes.

![An asset management case study pairs a sample answer with figures for research and deployment.](https://assets.ai.engineer/sites/aiecode2025/sha256/d7c6d24ed5c0cfd80b743f610ad83907c585224302cf1a4154a7bebd3320340b.webp)

An audit trail for investment answers 9:20 One asset had three identifiers. Arhasi brought records from Snowflake, Salesforce and Databricks into a Neo4j graph for a US asset manager. Gemini answers regulatory reporting questions using only graph data, with a decision trace for every value.

![A configuration graph shows how Uber identifies dependencies and exposes the graph through MCP.](https://assets.ai.engineer/sites/aiecode2025/sha256/13839efba60bd637d5d33373369eb6221e05f82b2341c3a2ccd9e6a6ccbfc2a4.webp)

Checking changes before deployment at Uber 10:11 Conflicting rules across Uber teams left qualified drivers without rides. Uber encoded those rules as graph relationships that agents check before deployment. Failed changes roll back, and a single MCP server gives the CLI, IDE and model access to the graph.

![The Meridian Lending Intelligence demo starts with a business plan upload for underwriting.](https://assets.ai.engineer/sites/aiecode2025/sha256/961f819cdfe7879f278cb04aae0e01d5db6a0a01a336b3c12d9915c043bd62eb.webp)

Submitting a business plan 11:53 The Meridian Bank demo starts with a bakery’s business plan uploading as a PDF. It’s the first step in reviewing whether the bank should approve the loan.

![A closer view follows edges between a risk flag, a policy and earlier decisions.](https://assets.ai.engineer/sites/aiecode2025/sha256/39297599d055d6a10ace9b8cdedd44a7658d6e2248972e8f72e208d01044987b.webp)

Tracing a sample loan decision 12:35 The assistant recommends declining Rosa’s Bakery’s $400,000 loan. The request is about 6.27 times annualized net cash flow, above Meridian’s 3.5× limit. The graph connects the business plan and bank records to policy checks and earlier decisions.

![The skill document lays out the steps for executing a procedure in the AIP runtime.](https://assets.ai.engineer/sites/aiecode2025/sha256/e33377082f2bef286845e360da599aed9bd5cb1812bd6f5c0630d720a942c142.webp)

Reading the agent skill 14:46 Blumenfeld’s team compiled successful loan reviews into a YAML graph inside SKILL.md. Scripts check the evidence, the model assesses cases routed for review, and a person answers any question that falls below its confidence threshold.

![The full example lists checks for identity, fraud, debt coverage, exposure, delinquency and tenure.](https://assets.ai.engineer/sites/aiecode2025/sha256/c39febccdb0416a16a8c6eede9eefc371726fd8bb24706061d7c48c10275164d.webp)

Lending rules and judgment calls 15:14 Lantern Mutual’s six hard rules determine whether a loan is automatically declined, sent for assessment or automatically approved. A separate safeguard sends any decline for a customer of five years or more to a person before filing.

At a glance

### Ideas worth remembering

- A context graph preserves the path one run took. Distilling a procedural graph from successful runs gives future agents a reusable skill while keeping each step linked to its history.
- In the loan skill, hard policy rules can approve or deny an application before the decision model runs. Moving that routing into scripts reduced the work the model had to do on each application.
- Storing the allowed routes alongside actual run paths lets a reviewer trace one decision and identify branches that have never been exercised.

01 [0:12 ↗](https://www.youtube.com/watch?v=g_NgCLTibiM&t=12s)

### Three graphs answer different questions about an agent

Where should the logic for an agent’s work live? A framework such as LangGraph can put it in the runtime. Nodes do work, and edges carry state to the next node. The machinery is familiar from state machines and workflow graphs. Blumenfeld uses *graph engineering* to describe a practice that also lets an agent pick up a procedure stored alongside its data.

- **Execution graph.** What runs next? Agents and routers are nodes in the harness that executes the workflow.
- **Context graph.** What happened on a particular run? A decision trace connects the steps an agent took to the records involved in that decision.
- **Procedural graph.** What paths does the task allow? A step can call a script, ask a model for a decision, escalate to a person or validate an output. Many runs can follow the same procedure.

The last two graphs work together. An explicit procedure constrains the choices available to the agent. A trace lets a reviewer inspect which choices it made. Packaging the procedure as a skill also gives it a life outside the original runtime. Another harness that can run the skill can use the same routing logic.

[1:02](https://www.youtube.com/watch?v=g_NgCLTibiM&t=62s) [1:32](https://www.youtube.com/watch?v=g_NgCLTibiM&t=92s)

02 [4:32 ↗](https://www.youtube.com/watch?v=g_NgCLTibiM&t=272s)

### A knowledge layer connects decisions to records

Neo4j places a knowledge layer between agents and their sources. Those sources can include tables in Databricks, BigQuery or Snowflake as well as a collection of Markdown files. The database stores the connected data. Memory tools around it load and retrieve that data, giving different runtimes a common place to find records and the procedures that use them.

A context graph keeps three kinds of memory together. Conversation history preserves the immediate exchange. Entities extracted from conversations or source records supply longer-term memory. Decision traces capture the steps and tool calls the application recorded. With those links, a reviewer can start at a question, find the run it prompted and follow a step back to the entity it used. [Neo4j Agent Memory](https://neo4j.com/labs/agent-memory/)

[4:02](https://www.youtube.com/watch?v=g_NgCLTibiM&t=242s) [4:32](https://www.youtube.com/watch?v=g_NgCLTibiM&t=272s)

03 [6:32 ↗](https://www.youtube.com/watch?v=g_NgCLTibiM&t=392s)

### Compile a written skill, then distill one from past runs

What changes when a written skill becomes a graph? Neo4j’s workshop research started with a `SKILL.md` file and its scripts, references and assets. The compiler represented decisions and routing points as nodes and translated some prose instructions into deterministic scripts. Where the agent once had to read a paragraph and work out what to do, a step in the graph could now invoke a particular script.

The experiment required the agent to run the graph. Across tasks in fields including physics, computer science and physical training, the team found that [Claude Sonnet’s mean task reward](https://vldb.org/2026/Workshops/VLDB-Workshops-2026/Agents%2BGraphs/AgentGraph26-4.pdf) rose from 0.599 with human-written skills to 0.705 with compiled graphs across 27 tasks. Experiments with newer models were still under way.

The memory graph offered a second starting point. A successful run already contains examples of decisions and tool calls. Distilling a skill from those traces lets each procedural step retain links to the runs and records it came from. If a tool call changes, a reviewer can inspect its origin, compare versions and decide whether to edit the skill. The Neo4j Agent Memory Service (NAMS) is the reference architecture for this approach.

[6:32](https://www.youtube.com/watch?v=g_NgCLTibiM&t=392s) [7:02](https://www.youtube.com/watch?v=g_NgCLTibiM&t=422s)

04 [9:31 ↗](https://www.youtube.com/watch?v=g_NgCLTibiM&t=571s)

### When the applicable rule depends on linked records

Two customer examples illustrate why it helps to store logic alongside the data it governs. The teams may use different tooling from the Neo4j Labs project.

- **Asset-management audits.** An audit report may draw on compliance documents and databases that identify the same entity by different names or ticker symbols. Before applying a rule, the agent has to resolve which records refer to the entity under review. A reviewer can then follow the match behind the report.
- **Vehicle eligibility at Uber.** Blumenfeld illustrates the configuration problem by asking which rule applies to a car component in a particular area when the relevant data is scattered across microservices. Uber’s case study gives the operational consequence. A driver can pass onboarding with a vehicle that dispatch considers ineligible for the local product, leaving the driver approved but receiving no rides. Linking the two services’ requirements lets a validation check catch the mismatch. [Uber’s configuration graph](https://neo4j.com/customer-stories/uber/)

[9:01](https://www.youtube.com/watch?v=g_NgCLTibiM&t=541s) [9:31](https://www.youtube.com/watch?v=g_NgCLTibiM&t=571s)

05 [11:00 ↗](https://www.youtube.com/watch?v=g_NgCLTibiM&t=660s)

### Two successful loan reviews take different paths

The loan demo begins with an uploaded business plan and a question about whether to approve a new loan. The plan is a PDF, represented by the orange data in the graph. It connects to past transactions, lending policy and earlier decisions pulled from Databricks. Following those links can uncover a prior loan or an earlier mistake that bears on the application. The agent can explain its answer with a trail back to the records it used.

What happened when the agent ran the review twice? Each conversation has a decision trace with timestamps and tool calls. The two chains differ in length because one run found a precedent. That is a sensible reason for paths to diverge. The difficulty is that the trace explains the divergence only after the fact. The written instructions leave the agent free to choose its route on the next application.

Consider the fork between approving a loan and sending it to a person. An instruction to escalate when uncertain leaves that choice to the agent’s estimate of its own confidence. Here the scores were uncalibrated. A reviewer seeing a high score had little basis for estimating how often an automatic decision at that confidence would be right.

[11:00](https://www.youtube.com/watch?v=g_NgCLTibiM&t=660s) [11:30](https://www.youtube.com/watch?v=g_NgCLTibiM&t=690s)

06 [14:30 ↗](https://www.youtube.com/watch?v=g_NgCLTibiM&t=870s)

### A runnable loan skill separates hard rules from judgment calls

Using the AIP library, the team compiled the successful runs into a graph described in YAML. The skill packages that graph with execution scripts, assets and the source lending policy. The policy gives a reviewer something to check the implementation against. The YAML lets different tools read the same procedure, including the tool that displays its steps as a graph.

A small command-line interface lets the agent invoke the whole skill. Which applications still need a decision model? Scripts check the hard policy rules first. Those checks can approve an application, deny it or leave it open. Only the third case calls the decision model, whose task covers a risk-tier choice, whether there is material exposure, and an approve-or-deny outcome.

A later router handles escalation. A case requiring human review goes to a person. On the other branch, the agent writes a report and the procedure runs the report through a check-and-lint loop. Applications can still follow different paths. The command now applies the routing rules, so the agent can concentrate on the work assigned to it at each step.

### Which applications reach the decision model?

**Check hard rules** Scripts apply the lending policy to the application.

**Automatic approval** The application meets a rule for approval.

**Automatic denial** The application meets a rule for denial.

**Call the decision model** The decision involves risk tier, material exposure and an approve-or-deny outcome.

The initial policy check has three exits. Two settle the decision automatically. The third reserves model judgment for a case the hard rules leave open.

Read the diagram as text
- **Check hard rules.** Scripts apply the lending policy to the application.
- **Automatic approval.** The application meets a rule for approval.
- **Automatic denial.** The application meets a rule for denial.
- **Call the decision model.** The decision involves risk tier, material exposure and an approve-or-deny outcome.
- Check hard rules → Automatic approval: Rule approves.
- Check hard rules → Automatic denial: Rule denies.
- Check hard rules → Call the decision model: Rules leave the case open.

[10:30](https://www.youtube.com/watch?v=g_NgCLTibiM&t=630s) [11:00](https://www.youtube.com/watch?v=g_NgCLTibiM&t=660s)

07 [17:42 ↗](https://www.youtube.com/watch?v=g_NgCLTibiM&t=1062s)

### Compare the routes allowed with the routes actually taken

Where did judgment enter a particular loan decision? The skill saves each run and its individual steps in the graph. The inspector shows the run’s status, what was approved or denied and which branches it took. A reviewer can distinguish an outcome settled by policy from one that needed the model. Across runs, the same comparison reveals something a collection of decision letters would miss entirely: a branch that the procedure allows but no recorded application has taken.

The live run was still waiting on the network, so the timing comparison came from a few earlier runs. With the larger model working directly over the data graph, the agent answered correctly nearly every time and took 2.7 minutes. Adding the AIP procedure nearly halved that time with the same model. Once scripts handled routing, the team could use the smaller **Haiku** model for the remaining work, reducing model time and cost further. These were demo runs, so the timings describe this loan task under those conditions.

For the implementation, Blumenfeld points to the code and agent-memory projects on the [closing resource slide at 20:01](https://www.youtube.com/watch?v=g_NgCLTibiM&t=1201s).

### Resources

#### From the talk

- [Neo4j Agent Memory](https://neo4j.com/labs/agent-memory/) Documentation [8:31](https://www.youtube.com/watch?v=g_NgCLTibiM&t=511s)
	Follow the links between a conversation, its recorded tool calls and the entities each step used.
- [Neo4j AuraDB](https://neo4j.com/product/auradb/) Reference [19:42](https://www.youtube.com/watch?v=g_NgCLTibiM&t=1182s)
	The managed database Blumenfeld points to for storing and querying the connected records used in the demo.

#### Further reading

- [Distil and download a skill](https://neo4j.com/labs/agent-memory/tutorials/skills-quickstart/) Reference
	Try the preview NAMS workflow for turning recorded experience into a downloadable skill.
- [Uber’s Config Knowledge Graph](https://neo4j.com/customer-stories/uber/) Reference [10:00](https://www.youtube.com/watch?v=g_NgCLTibiM&t=600s)
	See how a vehicle can pass onboarding yet fail dispatch eligibility, and how Uber validates configuration changes across those services.

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=g_NgCLTibiM&t=12s) Uh, we're gonna talk about graph engineering today. How many people have heard about that term, graph engineering? Okay, so, so a fair amount of the room. And then just so I understand, how many people here are familiar with Neo4j and have used Neo4j? Okay, so we got a few people. So that's good for, uh, just letting me know

[0:33](https://www.youtube.com/watch?v=g_NgCLTibiM&t=33s) who we're talking to today. Um, so just some history on some of the verbiage that's being used. Uh, there was a tweet that went out, uh, by Peter Steinberger, I think, uh, earlier this year in the summer, uh, that talked about graph engineering, and it was almost like, is this sort of a new discipline that's happening as this evolution from prompt engineering and context engineering? Uh, and there's a lot of hype around this. Um, and the name for this is new, but the

[1:02](https://www.youtube.com/watch?v=g_NgCLTibiM&t=62s) mechanisms are not really new. They-- we've always known in computer science generally about state machines and workflow graphs and knowledge graphs and all these different things. What's changing is really how we think about them in reference to agents. Um, and what I'm gonna talk to you about today is just how we think about graph engineering, and I'm gonna offer you a little bit of a new perspective on this. So if we actually try to define what graph engineering is, I think a good definition is it's just the

[1:32](https://www.youtube.com/watch?v=g_NgCLTibiM&t=92s) practice of designing agent work as an explicit graph. So where nodes do work and edges effectively route state between them. And I tend to think of it in terms of three different types of graphs. We have our general execution graphs, which you're probably very familiar with. So these are the workflow graphs with routers and agents as actual nodes, uh, that happen with inside of an agent harness. But there's other ways that we can think about

[2:02](https://www.youtube.com/watch?v=g_NgCLTibiM&t=122s) graph engineering too that overlap with this. So that includes context graphs. These are decision traces, instances of what's happened, and how it connects to other data inside of your domain. And then there's also something that I'd call more procedural graphs. So this is almost like having a skill or procedural knowledge as a graph, where the steps might not be actual agents, but they might be steps inside of, uh, uh, a way of doing something, basically a

[2:32](https://www.youtube.com/watch?v=g_NgCLTibiM&t=152s) procedure. So different calls, maybe a step for a decision model, steps for different agents, whether to escalate, validation steps, and these sorts of things. And I'm really gonna focus on these last two because I think we don't talk about them enough, and I think by understanding these, you can actually get a little bit at what the first graph is trying to do as well, but in a very portable and efficient way. So graph engineering lets agents really take on bigger, more complex

[3:02](https://www.youtube.com/watch?v=g_NgCLTibiM&t=182s) work, and that's why we care about it. And really, if you were to split it up, I think in terms of the benefits that a graph offers agents in this, uh, context, it would be predictability, so being able to constrain a path that an agent takes, making sure that the re-- the answer is basically accurate from a task that it's doing, um, and having an explicit graph. The ability to govern, control, and guide what the agent does and audit it, so you can understand what it's doing and make it better next time. And then

[3:32](https://www.youtube.com/watch?v=g_NgCLTibiM&t=212s) the third one, which is gonna be interesting that we'll talk about, is how do we actually make graph engineering portable? And instead of thinking about a graph as something that happens in the runtime, it could be something that you can store and actually move between different runtimes and have inside of a knowledge layer, which gives you more interoperability and allows you to have a very simple stack. Um, and in the runtime, when we think about the graph, it's really like a piece of orchestration. So we're probably, all of us or a, a large portion of us are probably familiar

[4:02](https://www.youtube.com/watch?v=g_NgCLTibiM&t=242s) with LangGraph, ADK, um, and all these other agent frameworks, um, even to a certain extent, Anthropic’s multi-agent research and, and some other stuff fits inside of graph engineering. Um, and what I'm gonna talk about today is actually what happens when we take that sort of graph and we put it next to our data as context graphs and some of the things that I was talking about before. Um, and really when you do this, as I was saying, you add this portability

[4:32](https://www.youtube.com/watch?v=g_NgCLTibiM&t=272s) layer. You add the ability to take all of this knowledge and make it work basically with any type of runtime. So that's what I'm gonna go over today. Um, and this is what we're doing at Neo4j, is we're defining this knowledge layer, and this knowledge layer sits between systems of record that you would ordinarily retrieve data from. So Databricks, BigQuery, Snowflake, these types of places. It could be documentation, it could be Obsidian, these, these Markdown files. Um, and then can we create

[5:02](https://www.youtube.com/watch?v=g_NgCLTibiM&t=302s) standard protocols and artifacts that live inside of that layer that then you can take a graph engineering process and make it available to any runtime or any agent? Um, and the way our product works, just so you know, at Neo4j, uh, is we have our core database, and then we have a ton of other AI stuff on top of it. Uh, so the database and the analytics layer, um, I'm gonna be showing some of this throughout my talk, uh, but what I'm really gonna be

[5:32](https://www.youtube.com/watch?v=g_NgCLTibiM&t=332s) focusing on is this top layer where we talk about sort of this agentic brain or these other memory tools that wrap around the database. So just know that as I go through, I'm gonna be showing you data being loaded into the database that's gonna constitute our knowledge layer. It's gonna come from multiple different sources. Um, but a lot of the sort of extensions of that tooling and some of the experimental things that I'm gonna show you exist as sort of this Graph AI that hooks into that and loads data in and out of that thing.

[6:02](https://www.youtube.com/watch?v=g_NgCLTibiM&t=362s) Um, so what we're doing at Neo4j and kind of how we're thinking about this, we start with this concept of a context graph, which has different types of memory from short-term memory, which is gonna be like your conversation history, your long-term memory being entities that are extracted from that or from your data, and then reasoning or decision traces inside of that. And one of the interesting things that we've been looking at from a research perspective, and this really started out

[6:32](https://www.youtube.com/watch?v=g_NgCLTibiM&t=392s) not so much at that graph, but actually at individual skill level. There was a paper that, uh, we wrote earlier this year that we published in a workshop, and we were really trying to ask the question, can we take procedural knowledge, whether it be from past decisions or even something like a skill like we have here, and compile it down to a graph? And what we came up with was a process of taking written material, often a SKILL.md file and the scripts and the references and assets, and

[7:02](https://www.youtube.com/watch?v=g_NgCLTibiM&t=422s) moving that into an actual graph structure, which is what you see on that other side. And the result of doing this and giving the agent the access to that graph structure, which has different nodes, again, representing inside of the skill decisions, different routing points, different scripts that have to be executed, um, taking prose and compiling them down to, to deterministic scripts. When we do that and we force the agent to sort of run that graph, what we see is

[7:31](https://www.youtube.com/watch?v=g_NgCLTibiM&t=451s) increases in, uh, task reward and performance. So this was, uh, from a while ago. I am still working on updating it to the latest models. Um, but we were able to use a smaller model, in this case, I think it was Sonnet, um, and now we're, we're onto Haiku as a matter of fact. But, uh, we were seeing even for really challenging tasks over diverse fields in physics and computer science and, um, various i- security, uh, physical training, a whole t- a whole ton of

[8:01](https://www.youtube.com/watch?v=g_NgCLTibiM&t=481s) things, um, is this overall increase in task reward, um, performance when we were able to switch over to this. And our PMs, uh, Will Lyon, who works on our labs team, actually took this idea and said, "Well, if we can do that with skills, maybe we can do it too with these memory graphs." So you can actually take that context graph that I was showing you earlier and distill a skill from that and have it still be connected in the same

[8:31](https://www.youtube.com/watch?v=g_NgCLTibiM&t=511s) graph over to all of your past decision traces and data. And so then you get those performance benefits, but you also have all this provenance that goes back from every step. It's versioned, it's tracked, and you have governance over time where you can assess drift, you can understand where certain tool calls are coming from and their history. A human can go through actually inside of NAMS, Neo4j Agent Memory Service, which is our reference architecture for this. There's a QR code there, and there will be another one at the end, um, and be able to

[9:01](https://www.youtube.com/watch?v=g_NgCLTibiM&t=541s) understand like exactly how this works, edit it, change it, do all sorts of cool stuff with it. Um, so again, what we're talking about now are these artifacts that you can move around. I mean, this thing makes a skill, right? And so any agent harness that can take that skill can now be running these graphs and doing all of this logic. Um, and we have various customers that are using us for graph engineering types of tasks. I'll go quickly because we're, we're

[9:31](https://www.youtube.com/watch?v=g_NgCLTibiM&t=571s) starting to run out of time. Um, and even though they're not-- may not be using exactly the labs project that they, that we have, uh, we have consultancies which are working with other asset managers, uh, for tough problems in compliance. Uh, so being able to write audit reports, for example, where you have data that might come from multiple sources. How do you automate that but do it in a way that's governed and trustworthy? So you have compliance documentation. You might have entities with different ticker symbols and names from different

[10:00](https://www.youtube.com/watch?v=g_NgCLTibiM&t=600s) databases, and those all need to be resolved. And so giving your agent these graphs that express the logic that you need to do on besides the data basically allows you to automate those things in a trustworthy way. Um, and we have other people, uh, such as Uber, that do this with configuration graphs. Uh, so basically if you have, um, you can imagine if you have drivers across the country, uh, compliance and regulations for different areas geographically vary greatly, um, and they come from this sprawl

[10:30](https://www.youtube.com/watch?v=g_NgCLTibiM&t=630s) of microservices that you need to pull data from to figure out like, okay, well, what is it for each area, for each component of a car, for example. Um, and so being able to express that logic and have it sit aside the data, um, also helps them operationalize some of these things effectively. So I'm gonna jump to a demo now. It-- I'm gonna warn you in advance, it's gonna be quite a lot and I'm gonna jump through it kinda quickly. Um, but it's very interesting and what I'm gonna show you is how we can use that AIP

[11:00](https://www.youtube.com/watch?v=g_NgCLTibiM&t=660s) library that I was talking about before, uh, to compile a skill and actually get a task that was not governed very well and took very long to run, basically cut its cost by like a hundred percent and then run it a lot, lot faster. Um, and of course it's a, it's a demo, it's not a formal research proposal, but you can go there and look at the code. It's all, it's all very transparent. Uh, so this is going to be an example for a loan, um, a loan approval process. So

[11:30](https://www.youtube.com/watch?v=g_NgCLTibiM&t=690s) inside of a loan approval process, there's lots of policies that have to be followed obviously. I'm not a financial expert, but many of you in the room are. Um, and so there's probably gonna be a policy doc. There's gonna be a systems of steps that have to be followed exactly, and then you need your agent to be able to explain those steps very clearly, articulate them, and really get the answer right as if it was a human reviewing. Um, and the first thing you can do, like I was saying before, and I don't have time to probably run this all live and the Internet's gonna be slow,

[12:00](https://www.youtube.com/watch?v=g_NgCLTibiM&t=720s) so luckily I, I have this preloaded. Um, and basically the question that was asked was, "Should we approve this new loan for [the bakery]?" And in this case, you know, we have a business plan that's in a PDF that was uploaded. Um, and that is-- let's see. Um, the business plan is the orange data. So if I was to scroll out here, you can see it here in the graph. That connects also to data that we pulled from Databricks, from past

[12:30](https://www.youtube.com/watch?v=g_NgCLTibiM&t=750s) transactions, lending policy data, and past decisions that were actually made. And with that, the agent can crawl over all that information and basically realize that this person either had a loan before or there was a mistake before or something happened before, and come up with an audit trail for that and basically post a solution, uh, very, very quickly. Um, and this is g- a great start. Just in terms of like resolving data and being able to follow policies and understand how

[13:00](https://www.youtube.com/watch?v=g_NgCLTibiM&t=780s) things connect, uh, this is great. One of the issues with this is-- and I can show you a graph kind of of what this looks like. This is an example of me running more of these policies. Um, and if I zoom in, I have a conversation here, and then I have my, my reasoning trace that exists inside of this graph. And all of these steps are timestamped and they have tool calls. Uh, what can happen is if I, uh, look at this happening

[13:30](https://www.youtube.com/watch?v=g_NgCLTibiM&t=810s) twice-- I think this is the right query. Um, this is, this is two decision chains, so it's gonna be a little bit hard to see. Let me zoom in. Um, they-- they're of different lengths, you'll notice. So one is longer than the other. Um, in this case it was 'cause it found a precedent in one, um, basically something else that had happened before. But the, the problem with this is that if you run these over and over again, there's nothing actually like enforcing that the agent follows an exact path. You might have a skill or

[14:00](https://www.youtube.com/watch?v=g_NgCLTibiM&t=840s) something that will say like, "Do these things." Uh, but then there's other problems where it's like there's these decision steps where it's approve or deny is a simple one, or approve it or send to a human to review. And those decision steps as well come with confidence scores. Uh, or you say like if you're confident about it, if you're not confident about something, but those decisions aren't calibrated. So it would be great to like even take some of this and send it to something like a TypeSafe, you know, Jev type of model as well, uh, to be able to do some of those things. Uh,

[14:30](https://www.youtube.com/watch?v=g_NgCLTibiM&t=870s) so what you can do is you can scrape all of this and you can compile it into a graph-shaped skill, which is what we did here. Um, and that graph-shaped skill, if I go here, you're not gonna be able to see it, um, but that's okay that you don't see a lot of the detail here. The important part is that we sort of compiled all the information down from those successful runs that we did, even though they were a little bit inconsistent, and we put them into this graph YAML shape inside of this skill. And this skill, even though you probably have

[15:00](https://www.youtube.com/watch?v=g_NgCLTibiM&t=900s) trouble seeing, has scripts, it has assets here, it has sometimes other reference resources. It doesn't for this one. Um, it also has source documentation around the policy, uh, that you're supposed to do for the loan. So there's a-- so there's basically a ton of stuff in here for traceability, um, but then also telling the agent how to run the skill. But the great thing is, once the skill's in this YAML format, we can port it into all this different tooling, including inside of a graph, 'cause it's all sort of this

[15:30](https://www.youtube.com/watch?v=g_NgCLTibiM&t=930s) deterministic format. And in a graph it looks kinda like this thing here. So let me-- actually, let me just run this, run this sucker again. Um, this is kinda what it looks like. So you have all of these steps out here, and then basically what I just did is I wrapped a small CLI around this so the agent can say, "Hey, run the skill." And instead of the agent deciding all the routing steps, it's just done programmatically. Uh, we took a

[16:00](https://www.youtube.com/watch?v=g_NgCLTibiM&t=960s) lot of that policy down and we put a lot of it into these execution scripts. Um, basically what's happening here if, if I was just to sum it up, uh, there's an execution that basically looks at, "Hey, d- do we meet certain hard rules around policies?" Um, after that it's routed. If it's not auto-approved or denied based on that, it's routed to a decision model like Jev or TypeSafe. Um, and I can even probably show you a little bit of a clearer

[16:30](https://www.youtube.com/watch?v=g_NgCLTibiM&t=990s) view here. Um, and it's given that, that model is given like a risk tier choice. Um, let me make that a little bigger. Hold on.

[16:41](https://www.youtube.com/watch?v=g_NgCLTibiM&t=1001s) Um, whether or not there's, there's some exposure material and then like an outcome of whether or not you're approving or denying. And then the rest of this, um, will basically follow down into writing a report, whether or not you need to escalate to a human review as this router, and then if not, basically the agent's gonna write a report and there's a circulation here to sort of check and lint that report. Um, so once you do this and you sort of get the model going where, okay, well, now we have this CLI that we can just run this thing

[17:12](https://www.youtube.com/watch?v=g_NgCLTibiM&t=1032s) in, um, well, now I can go in here and then maybe I can-- probably don't have time to run this whole thing again, but I will give it a shot. Um, I'll see if it goes and picks this up. It takes about two minutes to run. Uh, but the idea, I guess, while this is running, and it should pick up the, uh, AIP skill, which, which it is here. Um, once you have it in this format, not only can you have the agent run this very quickly,

[17:42](https://www.youtube.com/watch?v=g_NgCLTibiM&t=1062s) uh, you can track the runs. So for example, um- If I was to look at a single run, I can run this again. I could basically persist the runs inside of the graph. Um, so this is a run of that skill with like individual steps that it ran. Um, and then, uh, I can just persist these over time. I can examine how well they work. So from a governance perspective, um, I have a little inspector here that I built really quickly. You can look at the status of all

[18:12](https://www.youtube.com/watch?v=g_NgCLTibiM&t=1092s) these. You can look at how a specific one ran, what was approved, what was denied inside of the process, what branches it took. Um, and then once you have a graph, you can even do these cool observability things where you can ask, well, like what branches were taken and which branches weren't taken, um, which is very interesting from a governance perspective. It failed ever, um, all these cool different things, and all of that is stored besides your data. Um, and so in none of this, we're not like creating a loop

[18:42](https://www.youtube.com/watch?v=g_NgCLTibiM&t=1122s) right inside of our agent. All we're doing here is basically giving it a CLI to run this like programmatic skill that we compiled from documentation, or in this case, from our memory graph. Um, and this might take a while to run just because of the, the internet. But what I will show you is I-- we ran this a few times, um, and what we saw is just running, I was using Fable, so my organization already yells at me for this enough, so I'm just spending a bunch of money.

[19:12](https://www.youtube.com/watch?v=g_NgCLTibiM&t=1152s) Um, but like just using Fable alone on the graph, and it was correct, uh, you know, pretty much every time, but it took two point seven minutes. When we add the procedure, it, it almost cut in half just using AIP. And then because we had the procedure, we can use a simpler model like Haiku, and then we can cut the model time down even more. And then of course, you know, the cost just goes way down. So 'cause you're taking all of that load, right, of having to figure out all the routing, all the stuff you're doing, you're putting into these execution scripts, these Jev models and everything,

[19:42](https://www.youtube.com/watch?v=g_NgCLTibiM&t=1182s) um, which makes everything just much, much more efficient. Um, and this is gonna take too long to run. Uh, it's mostly internet. You can see here about half a minute or two minutes wall clock on average down from like seven and a half. All right, so anyway, um, I'll end it here. So I wanna give you some resources to check out if you're interested in this type of stuff. Aura is our cloud service offering where you can get the database that I was showing you before. You get a hundred dollars of

[20:12](https://www.youtube.com/watch?v=g_NgCLTibiM&t=1212s) free credits. We have NODES coming up, which are-- is a speakers event. There's a startup program, and then all the code that I was referencing and the other projects that I was using to hook up to your agent memory, all that sort of stuff is down there. So I'll leave this up for a second until someone kicks me off, and I guess that's it for me for now.
