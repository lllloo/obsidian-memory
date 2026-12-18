---
title: "The Rise of the Agent Workforce: Rethinking Agent Infrastructure — Ankit Mathur, Databricks"
description: Databricks 給 agent 隔離的工作環境副本，平行測試修法、保留學到的東西並調查資安事件
created: 2026-12-18
updated: 2026-12-18
source: https://ai.engineer/talks/1KedACPCONk-rise-agent-workforce-rethinking-agent
published: 2026-12-08
tags:
  - ai-agent
  - agent-framework
---

> [影片](https://www.youtube.com/watch?v=1KedACPCONk)，上架日以台灣時間計。AI Engineer 官方閱讀頁由 defuddle 轉存，導言與 Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-a4bf24fa6c91354b7571&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Ankit Mathur explains how Databricks gives agents isolated copies of a working environment so they can test competing fixes for a broken pipeline, retain what they learn and investigate a security incident in parallel.

![](https://i.ytimg.com/vi/1KedACPCONk/hqdefault.jpg)

## Slide chapters

22 slide and demo groups · Timestamps are approximate.

![Databricks title slide reading “The rise of the agent workforce” with Ankit Mathur credited below. The words “agent workforce” appear in teal.](https://assets.ai.engineer/sites/aiecode2025/sha256/c1435c3c3c6ec0b5d832d11bf53b5f3972ef720eaef50f456c0efb82a41ade68.webp)

The Rise of the Agent Workforce 0:18 Ankit Mathur introduces the infrastructure Databricks is building for the next generation of agents his team envisions. He starts with chess to ask how computers get better than humans at a task.

![A chessboard with each side represented by a king, a rook and a pawn.](https://assets.ai.engineer/sites/aiecode2025/sha256/3505399928c63dc97a11db1aab98186c4bee4fccacc3779273f091498d5c1ccd.webp)

Starting Chess Position with a King, Rook and Pawn on Each Side 0:51 Even with just six pieces on the board, choosing a move means weighing the opponent’s possible replies. Mathur argues that computers surpassed humans at chess largely because they could explore those possibilities more effectively.

![Three chess positions labeled 5%, 5% and 95% appear above successive rows of smaller boards showing alternative moves.](https://assets.ai.engineer/sites/aiecode2025/sha256/6eca7b44bc03506bd9d7acdfd0c15f5e0b3012918b1bf1ce230596bbbc6d015b.webp)

Exploring alternative chess moves and their possible continuations 1:51 White’s pawn and king moves are each labeled 5%, and the rook move 95%. Each move branches into two possible positions, then four, then eight. A computer can play out these alternatives and evaluate where each leads.

![A single white dot appears above the label Single threaded beneath a heading about how most people solve problems.](https://assets.ai.engineer/sites/aiecode2025/sha256/67b042c0d75dc2ddfa7a92fcce0b125834d4e733391b7a52753ce116ab3cdae3.webp)

Single-threaded problem solving 1:59 The lone white dot represents one engineer focused on one problem at a time. Mathur says that before AI, companies typically brought in more people to solve more problems in parallel.

![Three lines branch from a common starting point to three turquoise circles above the label Basic agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/991fd781de5511ac8faee000eb41246245429d277f5b3417751061e927f2d742.webp)

Basic agents 2:27 One engineer can use basic agents to work on three tasks at once. Each branch still follows a single thread. Mathur says running those tasks in parallel helps the engineer explore new product ideas and ship faster.

![A branching diagram expands from one starting point through three intermediate nodes and nine smaller nodes to multiple rows of turquoise endpoints.](https://assets.ai.engineer/sites/aiecode2025/sha256/fe550b72d37b7572ee9345a16889b1e0791a5131dee13094e88d3e528e668726.webp)

Teams of agents 2:51 Three paths split into nine, and each of those splits again. Mathur argues that a team of agents can explore more ways to solve one problem by following several paths at once.

![A centered question asks how to give agents a realistic world to explore, with “a realistic world” highlighted in teal.](https://assets.ai.engineer/sites/aiecode2025/sha256/701b7db3b6a4b3d2dc552a67baa4ed6660f44f6ecf1bcee5929d8fd030878866.webp)

How do we give agents a realistic world to explore? 3:05 Mathur highlights “a realistic world” in teal. If several coding agents explore different ways to solve the same problem while you step away, how do you tell whether they’re making progress?

![Five gray branches merge into an extended teal Main timeline. A shorter red timeline labeled My PR ends well behind Main.](https://assets.ai.engineer/sites/aiecode2025/sha256/2d8155936865a101a8200d8a6cfa9a36011a20dee328072159a14bb758ffea74.webp)

Software factories demand a new model of validation 3:58 Five branches merge into Main, leaving My PR behind. If teams merge tens of PRs a minute or more, a branch could be stale the moment you create it. Mathur suggests moving most verification to after the merge.

![A red Simulation branch curves upward from a continuing teal Production timeline. Both environments contain code, database and folder icons, with the simulation’s code highlighted in red.](https://assets.ai.engineer/sites/aiecode2025/sha256/bc739e544af97a2d60d6b17a0bc0f5422c25a9f56ff7db1751ff0b75ee6d2f0f.webp)

Don't test. Simulate. 4:35 Mathur proposes an alternative to writing hundreds or thousands of unit tests. Give an agent a copy of production’s code, database and files so it can try changes on a separate branch while production keeps running.

![A production data pipeline timeline marks a branch point in red, with an agent above it and a message reporting that the pipeline failed.](https://assets.ai.engineer/sites/aiecode2025/sha256/53a162cff2e4a3c45971c42e13b93c12a21ef3dae39c98c24f5f76d41319fff3.webp)

Production data pipeline 4:46 The red circle marks where Databricks branches the data platform so an agent can investigate a failed pipeline. In production, repeating a write can change the result, and even a costly read can disrupt other workloads.

![Two red branches leave the production pipeline to investigate upstream pipeline health and inspect recent pipeline code edits. The live production timeline continues independently.](https://assets.ai.engineer/sites/aiecode2025/sha256/b8dd57e0eba10bed1cb09f4e2183a11a63d7a384e4792d2d29b0185b4040fda5.webp)

Branch the data platform 5:36 Mathur’s team branched tables, compute, and governance together. Starting from the same point in time, agents can check upstream pipeline health on one branch and inspect recent code edits on another while production keeps running.

![A green-outlined panel displays the Neon logo above the Lakebase name beneath the Postgres-native agent platform heading.](https://assets.ai.engineer/sites/aiecode2025/sha256/0c1ee7c482319e68695c2209e47cd71922a6c68a36d5749559ff5e6fee0d864d.webp)

Built on Postgres-native agent platform 6:53 Mathur introduces Lakebase alongside Neon, the branchable Postgres database that Databricks services and agents share. The team then extended branching to agent memory, sandboxes, file systems and hosting.

![Conversation history stored in Neon branches into conversations A and B. A new reply is highlighted in A while B retains the original history.](https://assets.ai.engineer/sites/aiecode2025/sha256/5b0386ba334ccc2d2cf54e7a48ca08396f65eaf6b381e90b7f6cf207cc66ae98.webp)

Branch the conversation 7:49 Neon’s database branching lets two forks of an agent inherit the same conversation history. A new reply in branch A leaves branch B unchanged.

![Agents record conversations and save memories in Lakebase. A dreaming process distills and consolidates conversations and existing memories into updated memories.](https://assets.ai.engineer/sites/aiecode2025/sha256/02952ead03d590fc10123d93d55fdad1c71833b4b97b3d02416b55726f31fdc2.webp)

Memory is an unstructured database for agents 8:24 Agents record conversations and save memories in Lakebase. The overnight “Dreaming” process uses another agent to review both, flag conflicts, and write back consolidated memories the whole team can recall.

![Compute A and Compute B each run Postgres with RAM and local NVMe. Neon storage separates their writes above a common shared history.](https://assets.ai.engineer/sites/aiecode2025/sha256/a0ea87e238ad9fbb3d5deeefee7691799cfb13ff1d08d95d56a5c55e361e8041.webp)

Separate compute from storage 10:56 Compute A and Compute B each run Postgres with their own RAM and local NVMe. Neon keeps their shared history in a separate storage layer and uses copy-on-write so changes on one branch leave the other untouched.

![A sandbox directory branches into two copies. Branch A shows modified notes and a new findings file, while branch B retains the original notes and plan.](https://assets.ai.engineer/sites/aiecode2025/sha256/6ba6b769743976453e0fe84588879e3e890edbc7ff1fbb10cdcd651ff5b960ec.webp)

Branch a local filesystem and modify files independently in branch A 11:45 Mathur found that branched agents were less effective without the original files. In his outage example, both branches inherit notes.md and plan.md. Branch A edits notes.md and adds findings.md while branch B keeps the originals.

![Compute A synchronizes its local cache with remote Filesystem A. Filesystem B branches from A and attaches to Compute B, which has its own local cache.](https://assets.ai.engineer/sites/aiecode2025/sha256/f25a66f6ea60b642436ddaf80dbc466aae079d61b33a5197f73720dae8407234.webp)

Branchable sandbox storage. 12:51 Smart Sync moves data between Compute A’s local cache and remote Filesystem A. Compute B attaches to a branch of that filesystem and uses its own cache. Mathur says this cuts branching time while keeping the original agent responsive.

![An agent's conversation, memory and storage split into branches A and B. Branch A continues along a highlighted timeline, while branch B ends at an X.](https://assets.ai.engineer/sites/aiecode2025/sha256/680f31c61d92659b310979b867225c287b13df76cf171af5283c409213887025.webp)

Branch the whole working state. 13:03 Both branches inherit the agent’s conversation, memory and storage. The agent can explore two paths from the same starting point, drop branch B and keep working on branch A.

![An investigation workspace containing captured evidence connects to an agent and a horizontal timeline marked with four points.](https://assets.ai.engineer/sites/aiecode2025/sha256/3f5e1c4a94ef66224c9852510dc1265360a644e9aea158db4dda4f09ec502fb8.webp)

Example: Agentic Security 13:40 Why is network traffic suddenly leaving the control plane? In Mathur’s example, investigators use the evidence captured in a workspace to build an incident timeline. The agent works from that same evidence.

![An agent branches from an investigation workspace to explore whether a deployment introduced a new integration or a compromised identity is accessing data.](https://assets.ai.engineer/sites/aiecode2025/sha256/03f706a06ff2e91d018a0399f10197dbd088529801d07e992f56c510833df282.webp)

Two paths to investigate a new integration or a compromised identity 15:12 Why did traffic suddenly start leaving the control plane? In Mathur’s example, the agent branches from a shared incident timeline to test two theories in parallel. Did a recent deployment add an integration, or is a compromised identity accessing the data?

![A red branch leads from the investigation timeline to an isolated copy of conversation, memory and storage, where credential use is traced and access is linked to egress. The source workspace continues independently.](https://assets.ai.engineer/sites/aiecode2025/sha256/abb51cd96b73de08a836c0c46e79a414d3da29308a7f51cf4d8567280ed09d6f.webp)

Branch the investigation 15:25 A second agent gets an isolated copy of the first agent’s conversation, memory, and storage. While the original investigation continues, the second agent traces credential use and links data access to outbound traffic.

![The statement “Your infrastructure needs to be branchable” appears above the Neon logo and a line splitting into three paths.](https://assets.ai.engineer/sites/aiecode2025/sha256/fb8e3bb7b2521755752e93362cc5ac120ad35122ea3853af9b9960f474d9a23b.webp)

Your infrastructure needs to be branchable 16:27 One line splits into three paths, each with the same starting point. Mathur says Databricks is building infrastructure with Neon so agents can branch the entire state and test different theories with less risk if one goes wrong.

At a glance

### Ideas worth remembering

- To test competing pipeline fixes, Databricks branched tables, compute and governance. Agents could change and rerun upstream code in isolation and return the results of ten parallel investigations.
- Shared memory needs a way to keep findings provisional. An offline agent flags conflicts and consolidates team notes, while a branch can retain a proposed memory until its broader usefulness is clear.
- Neon's copy-on-write branches share database history and separate new writes. A branchable sandbox extends that isolation to the notes, plans and scripts agents rely on to continue an investigation.
- An incident timeline makes a useful fork point. Agents can pursue competing explanations immediately, with the scope of safe experimentation depending on whether the service under investigation can also be isolated.

01 [0:13 ↗](https://www.youtube.com/watch?v=1KedACPCONk&t=13s)

### What would it take to explore software the way a computer explores chess?

A chess computer can play out a move, evaluate the resulting position, then try a different move from the same board. Each move opens up more choices. For Ankit Mathur, who works on AI infrastructure at Databricks, the interesting part of computer chess is how effectively a machine can explore those alternatives.

Chess gives the computer a world it can simulate safely and a way to judge its position. Many of the math problems agents do well on also have an answer they can verify. What would give a software agent the same freedom to experiment and find out whether it was right?

An engineer with agents might already have three tasks going at once. A team of agents working on **one problem** offers a different opportunity. Each agent can pursue a different solution, provided it can start from a realistic version of the problem and check what happens when it makes a change.

Consider a pull request branched from `main`. Tests give the author some confidence about how the change behaves against that starting point. Now imagine a software factory merging tens of pull requests a minute. By the time an agent starts work, its branch may already be out of date. Passing tests there tells you progressively less about how the change will interact with everything else that just landed. [3:43](https://www.youtube.com/watch?v=1KedACPCONk&t=223s)

At that rate, Mathur would consider moving much of the verification to after the merge. He also questions how far writing hundreds or thousands more unit tests will get you. His proposal is to give an agent a faithful reproduction of the production code and the agent running there. Once you can reproduce that environment, you can give many competing ideas a place to run.

02 [4:43 ↗](https://www.youtube.com/watch?v=1KedACPCONk&t=283s)

### Testing ten theories about a broken pipeline

![Two red branches leave the production pipeline to investigate upstream pipeline health and inspect recent pipeline code edits. The live production timeline continues independently.](https://ai.engineer/api/talk-essay-media/b8dd57e0eba10bed1cb09f4e2183a11a63d7a384e4792d2d29b0185b4040fda5)

Mathur’s team branched tables, compute, and governance together. Starting from the same point in time, agents can check upstream pipeline health on one branch and inspect recent code edits on another while production keeps running.

Databricks runs tens of thousands of data pipelines. When one breaks, a business can lose a day of operations. A partially broken pipeline presents a particularly awkward problem for an agent trying to fix it. Repeating a write may apply its effects twice if the operation isn't idempotent. Even a read can consume enough compute to disrupt production workloads that still work.

Suppose the agent suspects the failure started upstream. The experiment it wants to run is to change the upstream pipeline's code and run it again. What has to come along with the code for that experiment to be useful and safe? Databricks branched the **tables, compute and governance** of the data platform. [5:13](https://www.youtube.com/watch?v=1KedACPCONk&t=313s)

The agent can now run the changed upstream job against the branch's data and check whether the downstream problem clears up there. That experiment would ordinarily call for several engineers to review the risks of touching a live upstream dependency. In isolated environments, agents can investigate ten ideas in parallel and report which changes worked in their copies to a coordinating agent or a human.

Previously, a language model would return a plausible theory in text. A human still had to figure out how to apply it and see what happened. Branching moves that experiment into the agent's hands. The result is evidence from a rerun that can inform a production fix. Fully automatic repair remained the team's goal.

03 [6:43 ↗](https://www.youtube.com/watch?v=1KedACPCONk&t=403s)

### Which parts of an investigation should the whole team remember?

![Agents record conversations and save memories in Lakebase. A dreaming process distills and consolidates conversations and existing memories into updated memories.](https://ai.engineer/api/talk-essay-media/02952ead03d590fc10123d93d55fdad1c71833b4b97b3d02416b55726f31fdc2)

Agents record conversations and save memories in Lakebase. The overnight “Dreaming” process uses another agent to review both, flag conflicts, and write back consolidated memories the whole team can recall.

Databricks built its Postgres-native agent platform around [Neon's branchable database](https://neon.com/docs/introduction/branching), using it for both application services and agents. The team then added memory, sandboxes, file systems and agent hosting, with the aim of making each part branchable.

Conversation history gives the simplest example of what a fork should do. A new agent inherits the exchange up to the moment it branches. Its next reply belongs to its own conversation. The platform can also let one team member inspect another's work without making every new reply part of both conversations.

### How an agent team sleeps on its notes

Agents also keep an unstructured store of memories. Some come from synthesizing earlier conversations and context. Others come from an agent explicitly saving something it wants to remember. As those notes accumulate, old information goes stale and different agents record conflicting accounts. How does anything useful make it back to the team?

The system does what Mathur likens to dreaming overnight. A separate agent uses offline compute to examine conversations, flag conflicts and consolidate the notes that team members wrote as they worked. Everyone on the team can then recall information from the resulting memory database. Databricks uses this with its Slack agents and with agents investigating difficult data platform issues in parallel. [8:42](https://www.youtube.com/watch?v=1KedACPCONk&t=522s)

Consolidation still leaves a judgment call. A finding may be useful only to the agent pursuing one hypothesis. Because the memory database itself can branch, that agent can **propose a memory** and keep working with it locally. If the finding proves useful more broadly, the team can merge it back later. Deciding what generalizes remains a separate problem.

Mathur saw quality suffer as more agents pursued different goals against shared memory. He compares the dilemma to dynamic programming. If another agent has already explored a path, you'd usually like to reuse what it learned and spare the next agent the work. Occasionally you want the next agent to try that path again. Keeping a finding provisional leaves room for both decisions.

04 [10:42 ↗](https://www.youtube.com/watch?v=1KedACPCONk&t=642s)

### How Neon shares the past and separates new writes

How can two agents inherit the same conversation and then see different histories after each sends a reply? Neon runs Postgres compute separately from the storage layer that holds the shared history. That separation lets two compute instances work from the same starting data while keeping their writes apart. [10:42](https://www.youtube.com/watch?v=1KedACPCONk&t=642s)

With **copy-on-write**, the branches share the data that existed at the fork. [Neon's branching guide](https://neon.com/docs/introduction/branching) describes subsequent writes as deltas, the changes specific to each branch. Follow one reply through the two database views below. Agent A sees the inherited conversation plus A's reply. Agent B sees the same earlier conversation plus B's reply. Neither needs a fresh physical copy of all the old messages to append a new one.

### What each agent can read after the fork


**Shared conversation history** Messages stored up to the point where the agents branch.

**Compute A writes** A — Agent A appends its next reply.

**Compute B writes** B — Agent B appends its own reply.

**Conversation A** A — Earlier messages plus A's reply.

**Conversation B** B — Earlier messages plus B's reply.

Both conversation views include the shared history. Each new reply contributes to only one view, so the two agents can continue independently.

Read the diagram as text
- **Shared conversation history.** Messages stored up to the point where the agents branch.
- **Compute A writes.** A — Agent A appends its next reply.
- **Compute B writes.** B — Agent B appends its own reply.
- **Conversation A.** A — Earlier messages plus A's reply.
- **Conversation B.** B — Earlier messages plus B's reply.
- Shared conversation history → Conversation A: Inherited messages.
- Shared conversation history → Conversation B: Inherited messages.
- Compute A writes → Conversation A: A's changes only.
- Compute B writes → Conversation B: B's changes only.

05 [11:14 ↗](https://www.youtube.com/watch?v=1KedACPCONk&t=674s)

### The next agent needs the files, too

Databricks found that branched agents were less effective when they started without the original agent's files. Agents working in sandboxes write notes and scripts, then use those files to work through problems well beyond the code testing a sandbox might originally have been built for.

Take an outage investigation. By the time an agent has ten plausible paths to explore, it may already have written a plan and collected notes. Each new investigator needs those files. Once one of them discovers something and revises the plan, the other nine should still be able to follow the original. That requires a file system that can branch with the agent.

A new sandbox can start its own compute and attach to storage. The catch is how often agents use files. Putting every file access on the far side of a network makes ordinary work expensive. How can the next sandbox pick up the existing files while the current agent keeps working at local speeds? Databricks built a process to synchronize a local cache with a remote cache.

The local cache lets the running agent keep frequently used files close to its compute. Synchronizing with the remote cache makes the file system available to branch for a second sandbox. Mathur reports that this reduced the time to branch while keeping everyday file access practical for the original agent.

There are now two things to account for in any investigation. One is the agent's working state, including its conversation, memories and files. The other is the software it acts on. The pipeline example required Databricks to go beyond the sandbox and branch the data platform itself. The same question comes up whenever an agent depends on another service.

[11:14](https://www.youtube.com/watch?v=1KedACPCONk&t=674s) [11:45](https://www.youtube.com/watch?v=1KedACPCONk&t=705s)

06 [13:15 ↗](https://www.youtube.com/watch?v=1KedACPCONk&t=795s)

### One incident timeline, two competing explanations

![An agent branches from an investigation workspace to explore whether a recent deployment introduced a new integration or a compromised identity is accessing the data.](https://ai.engineer/api/talk-essay-media/132e488bb52aace2e5df2129fae22b4b0877aac8f277f04caa3c7c0479839d4a)

Two paths to investigate a new integration or a compromised identity

Mathur expects teams that use agents to generate code to put agents to work monitoring it for vulnerabilities as well. Imagine a monitoring agent notices a sudden burst of outbound network traffic from the control plane. The first job is to assemble an incident timeline. [14:15](https://www.youtube.com/watch?v=1KedACPCONk&t=855s)

During a serious incident, people come online together to pursue ten, fifteen or twenty theories at once. An hour saved identifying the cause is an hour less spent exposed to it. In Mathur's example, the investigation forks as soon as the agents have a common timeline.

- **A recent deployment.** Did a code change introduce an integration that would explain the new traffic? One agent can inspect the deployed code for that change.
- **A compromised identity.** Is someone using a compromised identity to access the data? A second agent can pursue that possibility while the first investigates the deployment.

Each investigation inherits the original agent's conversation, memory and storage at the fork. Both start with the work that went into the timeline, and either can revise its own account as new evidence comes in. In some cases Databricks can also branch the service under investigation. How freely an agent can experiment depends on how much of that environment it can isolate.

The advantage Mathur wants to preserve is an agent's tenacity. It can try a theory, check the result and keep going when the theory falls apart. Requiring a person to approve each experiment interrupts precisely that work. Branching reduces the consequences of a mistaken experiment enough to let more of the investigation run on its own. That's the infrastructure bet behind Databricks' agent teams. Give every investigator the benefit of the work already done and a place to be wrong independently.

### Resources

#### From the talk

- [Branching in Neon Postgres](https://neon.com/docs/introduction/branching) Documentation [10:42](https://www.youtube.com/watch?v=1KedACPCONk&t=642s)
	Explains copy-on-write branches, independent writes and parallel query testing. It also covers a practical issue when combining results from branches that inherit the same sequence values and can generate identical row IDs.

## 主辦方機器逐字稿

[0:13](https://www.youtube.com/watch?v=1KedACPCONk&t=13s) All right. Super excited to be here. My name's Ankit. I'm from Databricks. Uh, I work on AI infrastructure there, and today I'm gonna talk about, uh, the rise of the agent workforce and how we're building our agent infrastructure to support what we think is the next generation of agents. I wanted to start by taking a step back and, and thinking about how we help computers become good at other things, uh, better even than humans. And one of the games I grew up playing a lot was chess. Uh, it's one of the great examples of something where

[0:43](https://www.youtube.com/watch?v=1KedACPCONk&t=43s) computers became way better than humans a long time ago. But I think it's important to think about why that happened and how we can apply those lessons today. One of the biggest, you know, to summarize at a high level, a lot of work went into it, the biggest thing that agents were able to do, that computers were able to do, was explore the space of decisions much more effectively than humans. For most complex problems, there's actually a bunch of different ways you can solve the problem, and at each turn, you can kind of th-think of three more

[1:13](https://www.youtube.com/watch?v=1KedACPCONk&t=73s) decisions that you can make. And really it's the exploration of that space that all of us are engaged in. All of us who solve hard problems are engaged in the search space for what's an amazing product, what's the right solution to this math problem, and et cetera, right? Uh, and I think we've seen some really exciting progress from the labs like Anthropic, OpenAI, and Google on solving problems that are well-formed. So, you know, if you think about chess, it can be modeled effectively. You can evaluate your position. Uh, you can actually play simulate it. You can try

[1:43](https://www.youtube.com/watch?v=1KedACPCONk&t=103s) different moves and safely think about all the different alternatives. Similarly with math problems, often the ones that agents are really good at solving, they-- you can actually verify if you got the result right. Uh, and how do we then take that mindset and apply it to the problems that we actually face day to day? I think, like, let's-- a lot-- everyone here is an engineer, so let's take it to engineering for a bit. Uh, I think, you know, if you take it to the pre-AI days, uh, most people think about solving a

[2:13](https://www.youtube.com/watch?v=1KedACPCONk&t=133s) single problem, and they're kind of single-threaded on that problem for the time that they're writing code on it. Uh, and, you know, as a company if-- or a product, if you wanted to solve more problems, you brought in more people. And the very basic version of agents just helps create leverage for that engineer. Now you can be single-threaded on three things at the same time, and ultimately that helps you explore new product ideas, ship faster, iterate faster, and that's obviously very exciting. But it's, it's not actually close to what we needed to do to win at chess or

[2:43](https://www.youtube.com/watch?v=1KedACPCONk&t=163s) any of these other problems. What we're seeing at the absolute frontier are these teams of agents that are able to make significant progress by exploring the decision space more effectively. So how do we move towards that world where we actually have these teams of agents that are coherently attempting to solve problems? It's actually quite complex, and we think it requires a little bit different type of infrastructure. Specifically, I think an important question to ask is: How do we give agents a realistic world to explore? Because in other

[3:13](https://www.youtube.com/watch?v=1KedACPCONk&t=193s) problems, we're able to help define that world very effectively. But even in software engineering, we actually really struggle to do that. Like, just consider this movement towards software factories, right? Where you're away from the, from the agents, and you're actually operating a bunch of agents that are working on a problem. How do you validate that those agents are effective? Like, before you had a branch, uh, you had main, you branched your PR off of that. Maybe you have an agent working on that PR, and you have some reasonable assertion that

[3:43](https://www.youtube.com/watch?v=1KedACPCONk&t=223s) this is kind of a sim-- you know, you have some assu-- like some tests or something like that, that help you guide your development. But if you're actually merging tens of PRs a minute or even more, right? Like if you play out the future of factories of agents building code and software, your PR is just out of date the moment you branched. The, the moment you started, you're already out of date, and so it demands a different m-mindset of thinking of how do we verify these things. You actually might wanna move most of your verification to post-merge.

[4:13](https://www.youtube.com/watch?v=1KedACPCONk&t=253s) And so that kind of brings me to this a little bit radical idea. I, I don't think we should try to write hundreds or thousands of unit tests. Instead, I want to explore this idea of simulating reality. Can I give my agent a faithful reproduction of what's actually there in the real world, in my production code, in my production agent, and let it work on that? And with-- when you can do that, you can actually do that at scale. If you find a way to simulate reality, then you can actually do that

[4:43](https://www.youtube.com/watch?v=1KedACPCONk&t=283s) across lots of different explorations. At Databricks, one of the big things that people do on our platform is build data pipelines. We've got tens of thousands of data pipelines on Databricks. Uh, and the biggest problem that happens with pipelines is that they break. Um, and in this era of agents, what people want is they wanna fix those broken pipelines with agents because these are serious business problems that they-- that are, you know, pr-- uh, caused by a broken pipeline. If a pipeline breaks, that business can't operate that day. Uh,

[5:13](https://www.youtube.com/watch?v=1KedACPCONk&t=313s) and so this becomes a major emergency. But, like, how do you actually validate this with an agent? Do you trust it on your production data pipeline? It, it's pretty risky because writes might not be idempotent. Even reads might be extremely expensive and affect other use cases in production, right? Sometimes it's not fully broken, it's just partially broken. One of the things we started doing was building on top of branchable infrastructure. And so what we did was we branched the entire data platform. We branched the tables, the

[5:43](https://www.youtube.com/watch?v=1KedACPCONk&t=343s) compute, the governance, and we gave the agents a place where they can actually play with the data platform and explore different hypotheses. And these hypotheses can be ambitious. Like, can I investigate if the upstream pipeline is healthy? Maybe I can do that by changing the pipeline code and running it again. In any reasonable data platform, you wouldn't do that with an upstream pipeline unless you had a bunch of engineers take a look at it and make sure it was super safe. With our branched data platform, you can actually do that now, so it can investigate a bunch of different

[6:13](https://www.youtube.com/watch?v=1KedACPCONk&t=373s) things. So we can investigate ten ideas in parallel with our agents, actually get to a faithful conclusion about whether it fixed the real data pipeline, and then make that assumption, make that assertion back either to a main agent or to a human. And what we saw before was happening was that people would just like-- LLMs would give us text back, some human would take a look at it and be like, "Okay, this might be an interesting theory." Then they would go apply that theory in some way, and ultimately, that became more of this like AI-assisted version of fixing the

[6:43](https://www.youtube.com/watch?v=1KedACPCONk&t=403s) data pipeline. But really where we wanna go is, is, is hands-off, full, full auto for this kind of problem. And we were, we were struggling to do it without this branchable infrastructure. So how do we do it? I'm gonna talk a little bit about that in this talk. Uh, we built this on top of our Postgres-native agent platform, which started with the Neon Database, which is a branchable database that gives us a single place that we can actually use for our services and for our agents. And then we added in a bunch of really

[7:12](https://www.youtube.com/watch?v=1KedACPCONk&t=432s) core agent primitives that allow us to build sophisticated different types of agents. Uh, and those are ones that are probably familiar to all of you, things like memory, things like sandboxes, file systems, and ways to host those agents. And these low-level primitives, we can buil-- we can build with them, but the key is that we made just all of them branchable. So you can branch the entire reality of stuff that's built on this platform for us, for ourselves. Uh, so how do we actually do that? Well, let me walk it through like kind of case by case. The first thing is just the database,

[7:42](https://www.youtube.com/watch?v=1KedACPCONk&t=462s) right? And, you know, we can take an example of application services, but here I'm gonna talk about just even storing the conversation state for, for an agent. When you fork or branch an agent, you actually might wanna inherit the history, and you might even, if you have a team of agents, give access to a given member of that team to what the other tea-- members of the team are doing. Uh, and we found the database to be a convenient abstraction for this. Uh, the key was that, hey, like when a new reply comes in on the, on the branched agent, it shouldn't necessarily change anything about the other one. Uh,

[8:12](https://www.youtube.com/watch?v=1KedACPCONk&t=492s) and this is possible because Neon has a branched database. But then we actually found that agents need more than just structured databases. Of course, they need structured databases, but they also like to do this, you know, write these things called memories. And memories are, you know, at, at a very high level, they compile down to an unstructured database for agents. There are two ways that memories get generated. The first is just by synthesizing the context and the conversations that someone's already had with them, and the second by agents ac-actually explicitly

[8:42](https://www.youtube.com/watch?v=1KedACPCONk&t=522s) saving content to an unstructured place. The key thing here is that you actually wanna consolidate and distill that information. There's a ton of information coming in through there, and if you just give that, you know, if you just let it kind of go on its own, you have problems of staleness, you have conflicts in the information, and all of those can be extremely damaging to teams. So we have this thing that basically dreams overnight. We use offline compute, uh, and it takes the conversations, a different agent essentially highlights

[9:12](https://www.youtube.com/watch?v=1KedACPCONk&t=552s) things that are conflicts and consolidates the ad hoc notes that were written by various members of the team. And then all members of the team can actually recall from that memory database, and you can use this in a bunch of different ways. We use this within our Slack agents, but we also use this when we're launching a parallel set of agents to investigate a deep issue, for example, in the data platform. Now, how does branching come into this? Well, some of the agents, like in many of the use cases, they propose memories, and it's not

[9:42](https://www.youtube.com/watch?v=1KedACPCONk&t=582s) clear whether those memories generalize to the actual broader set of agents or if that's a specific thing for just that agent. And so with the branchable database for memory, which is built on top of this Neon database, we can actually just propose that memory somewhere in there, and that branch can continue to iterate, and at some point, we can find a way to merge it back in if it's necessary. Uh, we found this to be a fle- an important layer of flexibility because without the ability to completely branch the memory, we found it was very hard to maintain the memory for a

[10:12](https://www.youtube.com/watch?v=1KedACPCONk&t=612s) team of agents. Especially as you increase parallelism, you can ac-actually experience like significantly reduced quality if all the agents are pursuing different goals. Uh, I, I, I like to think a little bit of it as an, as like kind of similar to dynamic programming, right? If you've explored a branch of exploration, and then you have a different agent that happens upon that same pathway, it's very damaging to like always revisit that, but sometimes you want to. And so the ability to propose a memory is extremely important to us. How is all of this kind of

[10:42](https://www.youtube.com/watch?v=1KedACPCONk&t=642s) branchable database possible? Well, the way that Neon does this is it separates compute from storage. Compute, uh, for Postgres is running in some separate place, and then we actually have the shared history and the storage in a different layer. And what that lets us do is copy-on-write for branching. So when we have a branched version of the database, you can actually have A's, uh, you know, compute A's writes separated from compute B, and that's the kind of the core layer of infrastructure that allows us to build these applications on top of that database.

[11:14](https://www.youtube.com/watch?v=1KedACPCONk&t=674s) But then we found, you know, obviously, agents are far more than storage, and, and branching storage wasn't enough. We also found that as they were running in sandboxes, agents like to take notes on stuff and write down scripts and use those to actually iterate on various kinds of problems. It, it, it's one of the most exciting things about agents that I've found, that they're able to generalize this capability that's needed maybe for testing code and, and things like that, and solve other more broader general problems using that same cons-construct.

[11:45](https://www.youtube.com/watch?v=1KedACPCONk&t=705s) But then when you branch it, you actually need to give the future agent a similar context. If you-- We found that when we started the branched agents without the same files that that agent had to begin with, it just wasn't as effective. So when you're investigating an outage, for example, with an agent, you might have notes and plans, and a future branch of that agent might update those notes. It might find new things. But we don't want that to go back because we're actually exploring ten different pathways at the same time. Uh, so building a branchable file system was extremely important

[12:15](https://www.youtube.com/watch?v=1KedACPCONk&t=735s) and allowed us to build what we call a branchable sandbox. Because then what we can do is we can launch that sandbox compute, and, and that's a hard problem in and of itself. It's not one we're gonna talk about today, but that compute can be attached to storage, and critically, the agents actually really aggressively leverage files very often. Uh, and so it can be very painful to make all your storage fully remote. Uh, and so the really core piece of what we've been building here is a syncing process between what we call a local cache and the

[12:45](https://www.youtube.com/watch?v=1KedACPCONk&t=765s) remote cache. Uh, and, and then what that allows us to do is as we're able to make progress on that, when we want to branch, we can actually branch a second sandbox, use that similar file system, and it reduces our latency for, for branching while also keeping performance of the regular agent reasonable. So what this allows us to do at a high level is branch the entire working state, and this gives us the platform layer to actually go do that. Now, this isn't

[13:15](https://www.youtube.com/watch?v=1KedACPCONk&t=795s) obviously sufficient. You're gonna wanna branch even more. If you're building on top of software, you wanna find a way to branch that too. And so this is along the lines of how we're thinking, right? Like we-- the data platform was built on top of some of these things, but there's a lot more that we've been able to branch there as well. Uh, but we're really excited about this layer for just even building agents. And just to like kind of separate a little bit even from software development, like another thing a lot of us are spending a lot of time thinking about is security. Uh, I mean,

[13:45](https://www.youtube.com/watch?v=1KedACPCONk&t=825s) just taking a step back, I think this is probably the single most important thing for any product that anyone sells at this point because trust is kind of the most important thing that we're selling when we work with other people. And, uh, with agents being the ones who generate the vulnerabilities, uh, it's kind of impossible to find a different solution than having agents be the ones who are monitoring for those exact vulnerabilities in your code. So you should be thinking about how you can build an agent factory that's detecting security issues in your code base.

[14:15](https://www.youtube.com/watch?v=1KedACPCONk&t=855s) Um, and so this is something we're spending a lot of time on, spending a lot of time on. So typically, what happens in a security incident? Well, let's say you suspect something, an agent might be always looking for it. Why, why is there this like network traffic that's egressing all of a sudden from my control plane? Well, I can assemble an incident timeline, and that's obviously the first step in an investigation. But anyone who's been a part of a serious security invest-- investigation knows that time is of the essence. It's a perfect problem for parallelism, and that's exactly what you do when a security incident

[14:45](https://www.youtube.com/watch?v=1KedACPCONk&t=885s) happens. You bring everyone online, so you can explore ten, fifteen, twenty different theories at once. Because an hour earlier that you can, you can detect the real issue i-is an hour that you're actually more safe. So, okay, what if we did that with a branchable agent? Let's say there's two paths to investigate. Uh, so, you know, the agents assemble the incident timeline, and now you can ask two questions. Hey, did a recent deployment intro-introduce some kinda new integration? Like, maybe I can go look at the code, or I can

[15:15](https://www.youtube.com/watch?v=1KedACPCONk&t=915s) explore a totally different theory. Is a compromised identity accessing this data? And the core thing that we are able to do here is we branch that whole original agent that was starting the investigation. And then the new one is able to work in a completely isolated copy of the world. And in some cases, when we're able to, we can even branch the actual service that we're investigating. Uh, and so when you have this isolated copy of conversation, memory, and storage, you can fully explore that security risk and, and let the agent loop on its own. And that's kind of the

[15:45](https://www.youtube.com/watch?v=1KedACPCONk&t=945s) key thing here. The way that these agents are good is that they're able to loop, verify, try new theories. I think Andrej Karpathy said it really well. They're far more tenacious than any human probably in the history of software. And so they're able to just... But like we keep getting in the way by inserting ourselves as an approval layer. Uh, and so this is a solution that we think helps with that. Just like take away the consequences of making a mistake a little bit. Branch the entire state

[16:15](https://www.youtube.com/watch?v=1KedACPCONk&t=975s) so that you're not actually, you know, worrying about that same risk. And then you-- we've, you know, we've been able to find this to actually, uh, come to a reasonable conclusion as well. So what does this all add up to? For us, we think that your infrastructure needs to be branchable, and that's what we're building with Neon, with Databricks, uh, and we're super excited about that branchable future because we think that teams are going to be the next generation of agents, both for software and the way that we actually build products.

[16:45](https://www.youtube.com/watch?v=1KedACPCONk&t=1005s) Thank you.
