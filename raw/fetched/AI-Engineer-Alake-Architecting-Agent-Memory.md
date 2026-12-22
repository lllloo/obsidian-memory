---
title: "Architecting Agent Memory: Principles, Patterns, and Best Practices"
description: MongoDB 的 Richmond Alake 說明 agent 記憶不只是存對話紀錄，還需要檢索、context 挑選與讓過往互動影響後續行動
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/W2HVdB4Jbjs-architecting-agent-memory-principles-patterns-best
published: 2025-06-27
tags:
  - memory
  - ai-agent
---

> [影片](https://www.youtube.com/watch?v=W2HVdB4Jbjs)，上架日以台灣時間計。場次：AI Engineer World's Fair 2025（2025-06-03 至 2025-06-05）。AI Engineer 官方閱讀頁由 defuddle 轉存，Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=architecting-agent-memory-principles-patterns-and-best-practices&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/W2HVdB4Jbjs/hqdefault.jpg)

## Slide chapters

31 slide and demo groups · Timestamps are approximate.

![Memory connects stateless, prompt, and response concepts with stateful, persistence, and relationships.](https://assets.ai.engineer/sites/aiecode2025/sha256/fd23a02f642483fd7cf583edff825d4254c673172acd2af763b5583270b46e3a.webp)

Memory 0:55 The speaker frames memory as a way to make stateless applications stateful, reduce prompt engineering through persistence, and help agents build customer relationships.

![A timeline progresses from LLM-powered chatbots through RAG chatbots and AI agents to agentic systems.](https://assets.ai.engineer/sites/aiecode2025/sha256/3eb6adb16412558ccc0ca3ed6f28b795e4d7377de158c4dbd976ae33d032a3f7.webp)

Form Factor Evolution 1:23 The speaker traces a shift from LLM chatbots to RAG with domain-specific knowledge, then to agents with reasoning and tool use, and systems combining agents, tools, and other components.

![Four levels progress from minimal agents through controlled flows and specialized workflows to autonomous agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/c0590b4a35426486c7fc9b751c0a526ba6b9f2a1a15de1c52620cd296712f3f9.webp)

The Agentic Spectrum 2:02 The spectrum moves from an LLM running in a loop through fixed flows and routing, to agents that choose steps and use tools independently with minimal human intervention.

![An AI agent is described through environmental awareness, perception, action, cognitive abilities, and memory.](https://assets.ai.engineer/sites/aiecode2025/sha256/81490d159dd2dedc0c3b3d8f1971a28835c64371590c92152a4de99cad2317a7.webp)

AI Agents 2:55 An AI agent perceives its environment, acts through tools, and uses foundation models for cognitive abilities. The speaker highlights its short- and long-term memory.

![Diagram connecting an AI agent to perception, tools, planning, and short- and long-term memory.](https://assets.ai.engineer/sites/aiecode2025/sha256/9cd228fbc5db1e4828f19ba48f1fd3156482682199372676565d220192496ea8.webp)

AI Agent Architecture 3:28 The agent links perception, tools, planning, and memory. Short-term memory connects to working memory and cache; long-term memory connects to a conversation store, episodic memory, entity memory, a data store, and a knowledge base.

![Agent architecture diagram highlighting short- and long-term memory, including working memory, cache, conversation store, entity memory, episodic memory, and a knowledge base.](https://assets.ai.engineer/sites/aiecode2025/sha256/6283b52f691c4ae51fa165894552ade3833a462a472fd815dcb3fa47660d28ce.webp)

AI Agent Memory 3:40 The agent’s memory branches into short- and long-term forms, from working memory and cache to conversation and episodic memory, entity memory, and a knowledge base.

![Slide defining artificial intelligence and artificial general intelligence.](https://assets.ai.engineer/sites/aiecode2025/sha256/96a4993baf2a496b6abf12934cae936309221e8ad899d6db66a89b260c3e6fad.webp)

AI and AGI Definitions 4:17 AI aims to create computational intelligence that convincingly mimics human cognitive abilities. The slide sets a higher bar for AGI, which would outperform humans on most tasks traditionally considered solvable by human intelligence.

![Illustrated brain and a list of human memory types, including sensory, working, semantic, episodic and procedural memory.](https://assets.ai.engineer/sites/aiecode2025/sha256/f6562ac99547f62606272b0d25d721ad521eed6269caa73deedfbbf33f7a01a8.webp)

Human Memory 4:55 A stylized brain maps several forms of human memory. The speaker uses them, including memory for routines and skills, to motivate memory in AI agents.

![Cropped slide reading “Agent Memory,” with a dark overlay at the lower left.](https://assets.ai.engineer/sites/aiecode2025/sha256/eb034aec874c46c0a8a68bcc008330ee03b8e0de06485cba04d960fd0d37dff4.webp)

Agent Memory 5:51 Agent memory lets an application carry state from one step to the next. The engineering challenge is deciding which accumulated information belongs in the model’s context window.

![Definition of memory management as organizing, persisting, and retrieving information for AI agents across interactions and sessions.](https://assets.ai.engineer/sites/aiecode2025/sha256/83ca27bd34d5f94671c624d6f6038614cc58ad76e1c29fffc96b51543dbaaaec.webp)

Memory Management 6:29 Memory management organizes, persists, and retrieves information across interactions. The speaker emphasizes pulling relevant memory into the context window and structuring it to support relevant responses.

![Six components: generation, storage, retrieval, integration, updating, and forgetting; retrieval is highlighted and deletion is crossed out.](https://assets.ai.engineer/sites/aiecode2025/sha256/479be07c2972e71dea9ee3ce423d140437c0c3184fa4f45aa106f8159d880abb.webp)

Core Components of Agent Memory Management 7:00 Retrieval gets special emphasis among the six components because agents need relevant memories in context. For the final component, Alake crosses out deletion and argues for building mechanisms that let agents forget.

![Diagram connecting MongoDB Atlas, memory types, context management, and a language model.](https://assets.ai.engineer/sites/aiecode2025/sha256/421de1d282ee2a24eba436c9ceec5699a40d85ead77c1d049c7e68a9fe22afc0.webp)

Memory Management System 8:41 MongoDB Atlas supplies storage and search for both short- and long-term memory. A separate context management system takes the retrieved memories, adds them to the model’s context and passes the result to the LLM.

![Diagram linking memory components, context management, working memory, external data, and MongoDB retrieval.](https://assets.ai.engineer/sites/aiecode2025/sha256/5d118c45913b756f2f47e6636e6a6d6f2a762370b98e01fdccd01b59faabb50b.webp)

AI agent memory components 9:06 An agent’s persona, past conversations, tool definitions and other memories all feed into the same context manager. MongoDB provides storage and search, while the context manager brings retrieved information into the LLM’s working memory.

![Title slide introducing forms of memory in AI agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/e6bc48fe581bcad0e7af33083b23e5ccd6a035ff875006375b58ab7d4ddb6766.webp)

Forms of Memory in AI Agents 9:11 Alake moves from the overall memory architecture to the individual forms of memory an agent can use and how developers can implement them.

![Slide describing persona memory, its contents, use, and schema.](https://assets.ai.engineer/sites/aiecode2025/sha256/bd4f575c14b3afd99bdcc2fca4a23900c346d0dcf9610739751bccd8e5a18720.webp)

Persona 9:49 Persona memory gives an agent a consistent identity across sessions. A record holds its name, role, goals and background, with vector embeddings so the system can retrieve that information by meaning.

![Database view showing example persona documents and their fields.](https://assets.ai.engineer/sites/aiecode2025/sha256/d3dc7e005441b4f657ed6bdca3561204c84ce7c6575b9a26f01f5092e627f180.webp)

Persona Collection Example 10:12 Two of the four MongoDB persona documents are visible. Monday is a general-purpose agent, while Betty the Assistant manages schedules and answers queries. Both records pair goals and background with a 256-element embedding.

![Slide describing toolbox memory, its contents, use, and schema.](https://assets.ai.engineer/sites/aiecode2025/sha256/7c380402aaa8794d60dbeca199c3b788de0b35efeb7caa198b3aef27dbf475f8.webp)

Toolbox Memory 10:31 Alake proposes storing tool schemas and embeddings in MongoDB. Just before calling the LLM, the agent can search for tools relevant to the request and load only their definitions into context.

![MongoDB collection displaying a weather tool definition, parameters, embeddings, and example queries.](https://assets.ai.engineer/sites/aiecode2025/sha256/81104502157c2afbcf4756fbe0baa752b81a9de6c124ff81c76a6d0ab215b0a4.webp)

Toolbox database example 11:02 MongoDB stores the get\_weather function’s schema alongside a 256-element embedding and three example queries. The agent can search this toolbox for relevant tools before calling the LLM.

![Slide describing conversation memory, its contents, usage, and schema.](https://assets.ai.engineer/sites/aiecode2025/sha256/2e93e32c8bd40ce6c356221cb989b63c6ae70a59108dfbeef9b3be1cba45f273.webp)

Conversation memory 11:31 An agent can follow a conversation across turns by storing each message with its role, timestamp and conversation ID. Together, those fields preserve who said what, in which conversation and in what order.

![Database records showing user and assistant messages with timestamps, conversation identifiers, and memory fields.](https://assets.ai.engineer/sites/aiecode2025/sha256/68a37874dbfe2fe195131c2e754819c0e965b3ae299a8aa9da1f89bff9766ab9.webp)

Conversation memory database example 11:47 The Apple stock question and the assistant’s $204.60 USD reply have separate timestamps but share a conversation ID. The user record also has two empty fields the speaker is experimenting with as signals for when to forget a memory.

![Workflow memory stores process state, history, and context for multi-stage agent operations.](https://assets.ai.engineer/sites/aiecode2025/sha256/133b5d6b43535d852194a97ca82190ed30615a4319e83e4a5eb50e8e62420a7e.webp)

Workflow Memory 12:10 Workflow memory tracks the current stage of a process and how the agent got there. If step three fails, the agent can retrieve that history on its next run and ask the LLM to try another path.

![A database record showing a tool execution step, its result, timestamps, outcome, and user query.](https://assets.ai.engineer/sites/aiecode2025/sha256/dd8d6055fe5803229e2641fcb83db2bff50eddde40d0ebd4da03540e3ce6fe7c.webp)

Workflow Memory Example 12:35 The workflow record ties a request for Apple’s stock price to one get\_stock\_price call. It captures the result of 205.35 USD, the execution timestamp and a null error field, then marks the overall run as successful.

![Database view of an agent record with tools, persona, memory settings, and related fields.](https://assets.ai.engineer/sites/aiecode2025/sha256/9d05349bc14e2a28c14dccc2be0e492a11daf748fe3245fe6054d881f99067dd.webp)

Agent registry example 12:53 One MongoDB document pairs the Monday persona with weather and stock-price tools. It also records the agent’s instructions, general memory mode, private tool access and a limit of 20 steps.

![Entity memory stores facts and associated data about entities an agent interacts with.](https://assets.ai.engineer/sites/aiecode2025/sha256/f8e0b18789dcb004b086cf4166cd1584540858ee9c12d12d46cffe85e494e266.webp)

Entity memory 13:00 Entity memory ties facts to the person or system an agent interacts with. The same approach covers people, other agents, software and APIs.

![Working memory is the LLM context window, containing active context and retrieved information, with limited capacity and requiring selection of information.](https://assets.ai.engineer/sites/aiecode2025/sha256/b9681beb798a76c404f5529a9852108d4b62ee19a9fe000776577f9fd77efd0c.webp)

Working memory 13:03 The LLM’s context window holds the current conversation, retrieved memories and intermediate reasoning steps. The slide gives a capacity of 8K–128K tokens, so the agent has to choose what to include for each completion.

![Title slide presenting MongoDB as a memory provider for agentic systems.](https://assets.ai.engineer/sites/aiecode2025/sha256/f803771b9ef6c37b062f9e0b22b07758533404f5e6b484e0edc51681a88063f1.webp)

The Memory Provider for Agentic Systems: MongoDB 13:18 The speaker distinguishes memory management tools like MemGPT, Mem0 and Zep from the underlying memory provider. He positions MongoDB as the foundation for building a custom memory system suited to each agent.

![Voyage AI embedding models include general-purpose text and multimodal models and domain-specific code, legal and finance models; rerankers include standard and lite.](https://assets.ai.engineer/sites/aiecode2025/sha256/260df89de4e1c118e5b6e1bcb24a82152519b291b43f091d80a28b7719ff4386.webp)

Voyage AI’s Models 13:52 Voyage AI offers general-purpose text and multimodal embeddings alongside specialized models for code, law and finance. The speaker says embeddings and rerankers can help reduce hallucinations in RAG and agentic systems.

![A before-and-after diagram compares separate retrieval components with a MongoDB and Voyage AI workflow combining data, embeddings, vector search and reranking before the LLM.](https://assets.ai.engineer/sites/aiecode2025/sha256/f26584b588c050d94216e2d8dd3b4b0c3abed4dafa95df3344620253bcdb3bc5.webp)

Before and after: MongoDB and Voyage AI retrieval 14:24 The original workflow connects separate databases, an embedding model and a reranker. MongoDB planned to bring Voyage AI’s models into Atlas so developers could handle data storage, embedding, vector search and reranking together before passing context to the LLM.

![A MongoDB timeline runs from the flexible document model in 2007 to integrated AI retrieval in 2025, highlighting scalability, security and running anywhere.](https://assets.ai.engineer/sites/aiecode2025/sha256/813d27130d2a57ab2691e5dfd562a2f32fa8215aeb2e2f031823dc65f5510c6c.webp)

MongoDB: built for change 15:03 MongoDB’s timeline starts with its flexible document model in 2007 and Atlas in 2016. It marks vector search in 2023 and integrated AI retrieval in 2025, adding embedding models and rerankers to the database’s capabilities.

![A photograph of Hubel and Wiesel beside a diagram of a cat viewing a stimulus while an electrode records brain activity.](https://assets.ai.engineer/sites/aiecode2025/sha256/b5a9e9cf537a733dc109c2a4f85a61bbb402c6b84765a5d6a75215b7396dcaa0.webp)

Hubel and Wiesel’s visual cortex experiment 15:52 An electrode records activity in a cat’s visual cortex as it looks at a tilted bar. The speaker connects the hierarchy of visual features, from edges to contours to abstract shapes, to the design of convolutional neural networks.

![A panel photograph shows five people seated together, with an arrow pointing to the leftmost panelist. The caption identifies Dr. Tengyu Ma as Chief AI Scientist at MongoDB.](https://assets.ai.engineer/sites/aiecode2025/sha256/8cdb5400e1fe13936d8294da9ebd41466113bba19b4a8d77c3fbaa9e93c5a09f.webp)

Dr. Tengyu Ma, Chief AI Scientist, MongoDB 16:55 The arrow identifies Voyage AI founder Tengyu Ma at the far left of the panel. The speaker describes bringing neuroscientists and application developers together to explore what human memory can teach people building AI agents.

Read the talk

## Architecting Agent Memory: Principles, Patterns, and Best Practices

Agent memory requires more than saving chat history: it needs retrieval, context selection, and records that let earlier interactions shape later actions.

From a talk by [Richmond Alake](https://ai.engineer/speakers/richmond-alake)

Before you start: Familiarity with LLM context windows, retrieval-augmented generation, and tool calling will help you follow the architecture and examples.

At a glance

### Ideas worth remembering

- A stored failure can change an agent’s next attempt if the application retrieves it before planning begins. The model can then consider a different path with the failed step already in context.
- A database can preserve an entire conversation. A separate memory policy determines which exchanges to bring back and how to organize them in the model’s context window.

01 [0:29 ↗](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=29s)

### From stateless responses to persistent relationships

How do you turn a stateless AI application into one that remembers its users? Repeating instructions in every prompt can establish behavior for a single interaction, but continuity requires persistence. Richmond Alake opens with three connected changes: stateless applications become stateful, repeated prompt setup gives way to persistent information, and isolated responses become relationships across interactions. The intended result is an agent that is **believable, capable, and reliable**.

![A central Memory box connects Stateless, Prompt, and Response on the left to Stateful, Persistence, and Relationships on the right.](https://ai.engineer/api/talk-essay-media/ac6e7dfd183f6d92302e4e7155db919cd1101b83f567b86ebcf490d67cf8bd05)

Memory connects stateless prompts and responses to statefulness, persistence, and relationships.

The progression begins with LLM chatbots such as **ChatGPT**, then retrieval-augmented generation, or **RAG**, which supplies domain-specific knowledge for more relevant responses. In Alake’s account, scaling compute and data helped bring reasoning and tool use into the picture, leading to agents and agentic systems. He treats agency as a spectrum, using levels of self-driving capability—and his encounter with Waymo—as an analogy. At one end is an LLM running in a loop; farther along are systems with tools and greater freedom to act under minimal prompting.

His working definition combines perception of an environment, cognition through an LLM, action through tools, and short- or long-term memory. Memory supplies continuity for reflection, interaction, proactive behavior, and responses to changing circumstances. Alake, a [MongoDB AI/ML developer advocate](https://www.mongodb.com/events/mongodb-ai-engineer-worlds-fair), develops that architecture through MongoDB examples throughout the talk.

[0:29](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=29s) [0:56](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=56s)

02 [3:48 ↗](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=228s)

### Retention time is only one dimension of memory

Short-term and long-term describe how long information remains useful, but they do not describe everything the application needs to remember. Alake also names conversational memory, entity memory, knowledge, data stores, caches, and working memory. These categories distinguish information by its role in the system. His motivation comes from human recall: if AI aims to reproduce aspects of human intelligence, the ability to retain and recover information is an architectural concern. That is a useful analogy, rather than a complete definition of intelligence.

The human comparison adds semantic, episodic, and procedural memory alongside short-term, long-term, and working memory. Alake asks whether anyone can do a backflip to make procedural memory concrete: knowing a routine or skill differs from remembering a fact or an event. He associates that skill with the cerebellum in a simplified biological account. The engineering implication is to consider distinct representations for different kinds of retained information, rather than treating every memory as another chat message.

![An illustrated brain labeled with memory categories sits beside a list including sensory, long-term, working, semantic, episodic, and procedural memory.](https://ai.engineer/api/talk-essay-media/b3eadf725d45563791c6b8fa615b714dc7c3d1566646b2187f4ed882c05fd0eb)

Human memory categories illustrated as an analogy for agent memory.

[3:48](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=228s) [3:56](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=236s)

03 [5:53 ↗](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=353s)

### Stored information becomes memory when it informs execution

**Agent memory is persistent state that can inform a later execution step.** An agent accumulates information, retains it, and brings it back when deciding what to do next. Storage alone is therefore insufficient: the application needs a memory-management system that organizes what enters the model’s context window. A large context window provides room for relevant memories; it is not a reason to insert the entire database. Selection and structure determine whether retained information helps produce a relevant response.

Alake outlines a lifecycle of generation, storage, retrieval, integration, update, and deletion. He then argues for exploring **forgetting mechanisms**: memory management should consider which experiences remain salient, not only whether records exist. The talk offers this as a design direction, without supplying a forgetting algorithm. The human-memory analogy does not remove an application’s need to delete data when required. Within this lifecycle, retrieval receives the most attention because it connects accumulated information to the next decision.

RAG already provides a familiar version of that connection, and retrieval need not mean vector search alone. Different information needs call for different search methods. MongoDB is Alake’s proposed provider for those capabilities, rather than a prerequisite for RAG. **Agentic RAG** changes who controls access: expose retrieval as a tool, and the agent can choose when to request information instead of relying entirely on a fixed retrieval step before every response.

[5:53](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=353s) [6:08](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=368s)

04 [8:37 ↗](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=517s)

### Persist persona, retrieve the tools needed now

Alake positions MongoDB as a **memory provider**: a storage and retrieval foundation on which developers can build memory behavior. His open-source companion project, [Memorizz](https://github.com/RichmondAlake/memorizz), pronounced “Memoriz” in the talk, collects patterns for the memory types he introduces. Persona is the first example. After criticizing ChatGPT’s recent personality changes, he identifies the underlying goal as worthwhile: agents should have characteristics that make interactions believable and relationships more continuous. Persona memory represents those characteristics in database records.

Toolbox memory addresses a different constraint: the model does not need every available tool definition in every request. Alake attributes a rough guideline of 10–21 tool schemas to OpenAI. Treat that as his historical account, not an API limit; the [current function-calling guide](https://developers.openai.com/api/docs/guides/function-calling) gives a soft suggestion of fewer than 20 initially available functions and recommends evaluating tool counts. The architectural pattern is to keep the full toolbox outside the context window and retrieve a relevant subset before calling the LLM.

The toolbox procedure is straightforward:

1. Store tool definitions as documents, including names, descriptions, and JSON parameter schemas.
2. Search those records for tools relevant to the current request.
3. Supply the selected definitions to the LLM for its next decision.

The selected slide also includes embedding vectors in the toolbox schema. Retrieving a definition makes a tool available to the model; it does not itself execute the tool.

![A TOOLBOX folder graphic beside bullets describing its contents, usage, and schema, including tool names, descriptions, parameters, and embedding vectors.](https://ai.engineer/api/talk-essay-media/49dcdcbd7667abac9d77a606b6a50d4b326131b6bc714f469a5dfb28413a244a)

Toolbox memory stores tool definitions, parameters, and embeddings for discovery and execution.

This pattern depends on two complementary database properties: documents can represent different memory structures, and retrieval can match the information need. Alake lists graph, vector, text, and geospatial capabilities in MongoDB. Tool discovery is one use of that flexibility; the same storage foundation can hold persona records and other kinds of memory without requiring them all to share one shape.

[8:37](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=517s) [9:01](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=541s)

05 [11:33 ↗](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=693s)

### Conversation history needs retrieval signals

Conversational memory stores the back-and-forth exchanges familiar from ChatGPT or **Claude**. Alake’s records include timestamps and a conversation ID, then add recall recency and an associated conversation ID. Those extra fields are intended as memory signals: metadata that could help a management system reason about when information was recalled and how conversations relate. He connects them to his experimental work on forgetting in Memorizz. The fields show what the system can record; they do not establish a completed forgetting policy.

[11:33](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=693s) [11:45](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=705s)

06 [12:12 ↗](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=732s)

### Use a failed execution as context for the next attempt

Workflow memory supplies the clearest feedback example. An agent executes step one, then step two, then fails at step three. That failure is experience worth retaining. Store it, retrieve it during the next execution, and use it to inform the LLM that it should avoid repeating the failed step or explore another path. **The adaptation occurs through retrieved context**, with no model-weight update described. A retained failure can influence another attempt; it does not guarantee that the next attempt succeeds.

A compact Python representation makes the boundary between recorded experience and pending action explicit. Here, `workflow-1` is a teaching identifier for the three-step workflow. The next prompt includes its failed step, but no retry has occurred:

python

```python
import json

workflow_memory = [
    {
        "workflow_id": "workflow-1",
        "steps": [
            {"step": 1, "outcome": "success"},
            {"step": 2, "outcome": "success"},
            {"step": 3, "outcome": "failure"},
        ],
    }
]

def build_retry_prompt(workflow_id, memories):
    prior_attempts = [
        memory for memory in memories
        if memory["workflow_id"] == workflow_id
    ]
    return (
        f"Plan another attempt at {workflow_id}.\n"
        "Use the recorded outcomes to consider an alternative "
        "to the failed step. No retry has executed yet.\n"
        f"Prior attempts:\n{json.dumps(prior_attempts, indent=2)}"
    )

next_prompt = build_retry_prompt("workflow-1", workflow_memory)
```

In a persisted implementation, the retrieval supplies the relevant workflow records from the database. The essential operation is the same: prior outcomes become input to the next decision.

The database example on screen is an expanded document in `memorizz.workflow_memory`, with a tool execution step, arguments, a result, timestamps, and an outcome. Its visible outcome is success, while the spoken example concerns failure. Both belong in execution history: workflow memory records what happened so that later decisions can use that experience.

![Database view titled memorizz.workflow_memory showing an expanded document with a tool execution step, arguments, result, timestamps, and outcome.](https://ai.engineer/api/talk-essay-media/953773ad225b34b8387361994bc6414a7bdeb43127d4b3ae4a0c0f1f1576e31f)

A workflow memory document records a tool execution and its outcome.

Alake then names episodic memory and long-term memory, followed by an **agent registry** that stores agent information, including its tools and persona. Entity memory is another category, though it receives no detailed implementation walkthrough. These examples are patterns to study: Alake explicitly describes Memorizz as experimental and educational.

[12:12](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=732s) [12:22](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=742s)

07 [13:18 ↗](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=798s)

### Separate the memory provider from memory management

The distinction between infrastructure and behavior matters when choosing an architecture. Alake cites [MemGPT](https://arxiv.org/abs/2310.08560), [Mem0](https://github.com/mem0ai/mem0), and [Zep](https://arxiv.org/abs/2501.13956) as tools focused on memory management, while positioning MongoDB as a provider for custom solutions.

| Layer | Responsibility |
| --- | --- |
| Memory provider | Store records and expose retrieval capabilities |
| Memory management | Decide what to retain, retrieve, and integrate |

His practical point is that applications do not all need the same memory policy. A common data foundation can support different choices about how memory informs an agent.

That retrieval emphasis leads to MongoDB’s [acquisition of Voyage AI](https://www.mongodb.com/company/newsroom/press-releases/mongodb-announces-acquisition-of-voyage-ai). Alake describes its text and multimodal embedding models and rerankers as ways to improve retrieval and reduce hallucinations. He calls the models market-leading, but supplies no benchmark task, model version, or measured hallucination reduction. These are vendor claims about the intended benefits, not demonstrated results from the workflow example.

The roadmap then moves more retrieval work toward the database. Alake forecasts bringing Voyage AI embedding models and rerankers into MongoDB Atlas within a few months, with the ambition of relieving developers of chunking and retrieval-strategy work. This is a prospective integration in the recording, not a deployment walkthrough. It supports the broader product promise he closes this portion with: helping developers build AI features quickly and securely while the surrounding technology changes.

[13:18](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=798s) [13:33](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=813s)

08 [15:37 ↗](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=937s)

### Borrow architectural ideas from the study of memory

The closing returns to biology through David Hubel and Torsten Wiesel, whose work on visual information processing earned them a share of the [1981 Nobel Prize in Physiology or Medicine](https://www.nobelprize.org/prizes/medicine/1981/summary/). Alake describes their visual-cortex research in terms of hierarchical representations: edges, contours, and more abstract shapes. He uses that account to explain how neuroscience inspired ideas associated with convolutional neural networks and applications such as face and object detection. The analogy is architectural: studying a biological system can suggest useful computational structures without requiring software to reproduce the whole brain.

For agent memory, Alake proposes a similar exchange between disciplines. He recounts a recent meeting with Tengyu Ma, whom he introduces as MongoDB’s chief AI scientist and Voyage AI’s founder, alongside neuroscientists and Charles Packer, a coauthor of MemGPT associated with Letta. One participant, Kenneth, is described as a longtime researcher of the brain and memory. The meeting supplies the talk’s final direction: bring people who study memory together with people who implement agent systems. Nature offers ideas for what to retain, how to recall it, and how experience might guide future action; developers still have to turn those ideas into explicit mechanisms.

[15:37](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=937s) [15:41](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=941s)

### Resources

#### From the talk

- [Memorizz](https://github.com/RichmondAlake/memorizz) Repository [9:21](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=561s)
	Richmond Alake’s experimental Python framework for persistent agent memory, with installation instructions and examples.
- [MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560) Paper [13:18](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=798s) 2023-10-12
	The original MemGPT paper explains how an agent manages information across memory tiers beyond its immediate context window.
- [Mem0](https://github.com/mem0ai/mem0) Repository [13:18](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=798s)
	A memory layer for personalized AI assistants and agents, with an open-source implementation and setup examples.
- [MongoDB’s Voyage AI acquisition announcement](https://www.mongodb.com/company/newsroom/press-releases/mongodb-announces-acquisition-of-voyage-ai) Article [13:53](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=833s) 2025-02-24
	The February 2025 announcement outlines MongoDB’s acquisition of Voyage AI and plans to integrate embedding and reranking models.

#### Further reading

- [Zep’s temporal knowledge-graph architecture](https://arxiv.org/abs/2501.13956) Paper
	Explains Zep’s use of Graphiti to combine conversations and structured business information while retaining temporal relationships.

#### Updates since the talk

- [OpenAI function-calling guide](https://developers.openai.com/api/docs/guides/function-calling) Documentation
	Current guidance for defining tool schemas, controlling initially available tools and handling function calls.
- [MongoDB Automated Embedding](https://www.mongodb.com/docs/vector-search/crud-embeddings/automated-embedding/) Documentation
	Documents automatic embedding generation for indexed text and queries using Voyage AI models. The inspected documentation labels this feature Preview.

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=0s) [upbeat music] In the next ten to fifteen minutes, here's, uh, I guess, my promise to you.

[0:20](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=20s) I'm going to give you some information that will be high level. There will be some practical component to it, but

[0:29](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=29s) this information I'll give you within the next six month will be very relevant, and it will put you in the best position to build the best AI applications, to build the best agents that are believable, capable, and reliable.

[0:42](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=42s) Nothing on this screen. I know. [laughs] We, we, we gon' get there. [laughs]

[0:48](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=48s) You know what? Just for you. Thank you. There we go. You're welcome. So we're gonna be talking about memory. Um,

[0:56](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=56s) we're gonna be talking about the stateless applications that we're bui- building today, and how we can make them stateful. We're gonna be talking about the prompt engineering that we're doing today, and how we can reduce that by focusing on persistence.

[1:11](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=71s) We're gonna be turning the responses in our AI application and making our agents build relationship with our customers, and all of it is gonna be centered around memory.

[1:24](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=84s) So I'm gonna do a very quick evolution of what we've been seeing for the past two to three years.

[1:33](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=93s) We started off with chatbots, LLM-powered chatbots. They were great. ChatGPT came out November 2022, and yeah, exploded. Then we went into RAG. We gave these chatbots more domain-specific relevant knowledge, and they gave us more personalized responses.

[1:50](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=110s) Then we begin to scale the compute, the data we're giving to the LLMs, and they gave us emerging capabilities, right? Reasoning, uh, tool use. Now we're in the world of AI agents and agentic systems,

[2:04](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=124s) and the big debate is what is an agent, right? What is an AI agent? I don't like to go into that debate because that's like asking what is consciousness.

[2:14](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=134s) Um, it's a spectrum. The agenticity, and that's a word now, agenticity- [laughs]

[2:21](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=141s) ... of, uh, of an agent is it is a spectrum, so there are different levels.

[2:28](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=148s) I came here and I saw Waymo, and to me it was pure sorcery. We don't have that in the UK, and there are different levels of, um, self-driving, so you can look at the agentic spectrum in that respect.

[2:38](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=158s) We have a minimal agent, where it's an LLM running a loop. Great. Then you have, uh, level four is autonomous agent. A bunch of agents that have access to tools.

[2:48](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=168s) You ... They can do whatever they want. They're not prompted in any way or a minimal way. But this is how I see things, as a spectrum. So what is an AI agent?

[2:58](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=178s) It's a computational entity with awareness of its environment through perception, cognitive abilities through an LLM, and also can take action through tool use. But the most important bit is there is some form of memory, short term or long term.

[3:15](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=195s) Memory is important. It's important because we're trying to make our agents reflective, interactive, proactive, and reactive, and autonomous, and every, most of this, if not all, can be solved with memory.

[3:30](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=210s) Um, I work at MongoDB, and we're gonna make ... we're gonna connect the dots. Don't worry. So this is all nice and good. This is what, what you look at if you, um, double-click into one AI agent is...

[3:41](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=221s) But the most important bit to me is... I- I'll go to slide. People are taking pictures, sorry.

[3:48](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=228s) All right, let's go. The most important bit is memory, and when we talk about memory, the, the easy way you can think about it is short-term, long-term, but there are als- there are other distinct forms, right?

[3:56](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=236s) Um, conversational, entity memory, knowledge, data store, cache, working memory. We're gonna be talking about all of that today. So these are the high level concepts.

[4:05](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=245s) But let me go a little bit meta.

[4:09](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=249s) Why we're all here, um, today in this conference is because of AI, right? We're all architects of intelligence. The whole point of AI is to build some form of computational entity that surpasses hu- human intelligence or mimics it.

[4:23](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=263s) Then AGI, we're focused on making that intelligence surpass humans in all tasks we can think of. And if you think about the most intelligent humans you know,

[4:36](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=276s) what determines their intelligence is their ability to recall. It's their memory. So if we, if AI or AGI is meant to mimic human intelligence, it's a no-brainer, no pun intended, that we need memory within the agents that we're building today.

[4:50](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=290s) Does anyone disagree? Good. I would have kicked you out. [laughs]

[4:56](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=296s) Um, okay, let's go. So humans, you, in your brain right now, you have these, you have this. This is not what it looks like, but it's close enough. You have different forms of memory, and that's what makes you intelligent.

[5:06](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=306s) That's what makes you retain some of the information I'm gonna be giving you today. There is short-term, long-term, working memory, semantic, episodic, procedural memory. Um, in your brain right now, there is something called the cerebellum.

[5:19](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=319s) I always get the word wrong, but that's where you store most of the routines and skills you can do. Can anyone here do a backflip?

[5:27](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=327s) Really? [laughs] Wow. You should see my excitement. Um,

[5:32](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=332s) your, the information or the knowledge of that backflip is actually stored in that part of your brain. So I heard it's 90% confidence, by the way. [laughs]

[5:41](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=341s) That is actually... [laughs] It is, right? [laughs] I'm not gonna do one, but. But it's stored in that part of your brain. Now, you can actually mimic this in agents, and we're g- I'm gonna show you how.

[5:53](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=353s) But now we're talking about agent memory. Agent memory is the mechanisms that we are implementing to actually make sure that states persist in our AI application-

[6:08](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=368s) Our agents are able to accumulate information, turn data into memory, and have it inform the next exe- execution step. But the goal is to make them more reliable, believable, and capable.

[6:22](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=382s) Those are the key things. And the core topic that we are going to be working on as AI memory engineers is on memory management. We're gonna be building memory management systems.

[6:37](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=397s) And memory management is a systematic process of organizing all the information that you're putting into the context window. Yes, we have, like, large context window, but that's not for you to stuff all your data in.

[6:49](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=409s) That's for you to pull in the relevant memory and structure them in a way that is effective, that allows for the response, um, to be relevant.

[6:58](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=418s) So these are the core components of memory management: generation, storage, retrieval, integration, update, and deletion. There's a lie here, because you, you don't delete memories. Humans don't delete their memories, except if it's traumatic one and you wanna forget.

[7:14](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=434s) But we really should be looking at implementing forgetting mechanisms within the memory management systems that we're building. You don't want to delete memories, and there are different research papers that are looking at how to implement some form of forgetting within agents.

[7:28](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=448s) But the most important bit is retrieval, and we get into the MongoDB part.

[7:35](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=455s) This moving around, um, this is RAG. It's very simple, right? Because we've been doing it as AI engineers. Um, MongoDB is that one database that is core to RAG pipelines, because it gives you all the retrieval mechanisms.

[7:51](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=471s) RAG is not just vector. Vector search is not all you need. You need other type of search, and we have that with MongoDB, anything you can think of. You're gonna be hearing a lot about MongoDB in this, um, in this conference today.

[8:04](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=484s) But this is what RAG is, and you level up, you go into the world of agentic RAG, right? You give the retrieval capability to the agent as a tool, and now it can choose when to call on information.

[8:19](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=499s) There's a lot going on. I'll, I'll send this somehow to you guys, or you can come to me and I'll, um, LinkedIn it to you. Add me on LinkedIn and just ask for the slides and I'll send it to you.

[8:31](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=511s) Richmond Alake on LinkedIn. Um, this is memory.

[8:37](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=517s) MongoDB is the memory provider for agentic systems, and when you understand that we provide the developer, the AI memory engineer, the AI engineer, all the features that they need to turn data into memory to make the agents believable, capable and reliable, you begin to understand the importance of having a technology partner like MongoDB on your AI

[9:01](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=541s) stack. So these are... This is the same, um, image, but just a bit more focused on all the different memories. I'm gonna skip through this slide 'cause I go into a bit of detail.

[9:13](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=553s) Um, I'm also gonna give you a library. I'm working on a open source library. I'm ashamed of the name. I was trying to be cool when I came up with it.

[9:21](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=561s) It's called Memoriz. [laughs] Um, you can type that on Google, you'll find it, but it has all the design patterns of all of this memory that I'm showing you, all these memory types and that I will show you as well.

[9:34](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=574s) But there are different forms of memory in AI agents and how we make them work. So let's start with persona. Is, is anyone here from OpenAI?

[9:43](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=583s) Leave. I'm joking. [laughs] Um, well, a couple, a couple months ago, right? So they, they gave ChatGPT a bit of personality, right? Um, and they didn't do a good job. [laughs]

[9:56](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=596s) But they are going in the right direction, which is we are trying to make our systems more believable, right? We're trying to make them more human. We're trying to make them create relationship with the consumer, with the users of our systems.

[10:09](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=609s) Persona memory helps with that, and you can model that in MongoDB, right? This is Memoriz. You... If you spin up the library, it helps you, um, spin up all of this, um, different type of memory types.

[10:23](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=623s) So this is persona. Um, I have a little demo if we have time. Um,

[10:29](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=629s) but this is persona memory. This is what it would look like in MongoDB. Then there's toolbox. Um, the guidance from OpenAI is you should only put, uh, the schema of maybe 10 to 21 tools in the context window.

[10:45](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=645s) But when you use your database as a toolbox where you're storing the JSON schema of your tools in MongoDB, you can scale. Because just before you hit the LLM, you can just get the relevant tools using any form of search.

[11:01](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=661s) So that's toolbox. That's mem- that's a toolbox memory, and that's what it would look like, right? You store all... This is how you model it in, uh, MongoDB. You store all the information of your JSON schema.

[11:13](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=673s) Now you're beginning to understand that MongoDB gives you that flexible data model. The document data model is very flexible. It can adapt to whatever data, whatever model you want your data to take, whatever structure, and you have all of the retrieval capabilities, graph, vector, text, geospatial query, in one database.

[11:33](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=693s) Conversation memory is a bit obvious, right? Back and forth conversation with, uh, ChatGPT, with Claude. You can store that in your database as well, in MongoDB, as conversational memory, and this is what that would look like.

[11:45](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=705s) Timestamp, timestamp, and you have a conversation ID. And you can see something there called recall recency and associate conversation ID, and that's my attempt at implementing some memory signals.

[11:58](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=718s) Um, but... And that's goes into the forgetting mechanism that I'm trying to implement in my very famous library Memoriz. Um, I'm gonna go through the next slides a bit quicker because I wanna get to the end of this.

[12:12](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=732s) Workflow memory is very important. You build your agentic system, they execute a certain step. Step one, step two, step three, it fails. But one thing you could do is the failure is experience.

[12:22](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=742s) It's a learning experience. You can store that in your database. I see you nodding. You're like, "Yeah." Um, you can store that in your database, and you can then pull that in in the next execution to inform the LLM to not take this step or explore other paths.

[12:36](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=756s) You can store that in MongoDB as well. You can model that because what you have with MongoDB is that memory provider for your agentic system, and that's what... This is what that looks like when you model it.

[12:46](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=766s) An example of it, anyway. So we have episodic memory, we have long-term memory, we have an agent registry. You can store the information of your agent as well. Um, and this is how I do it.

[12:57](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=777s) Uh, you can see the agent has tools, persona, all the good stuff. There's entity memory as well. So there's different forms of memory. And the memory re- the Memoriz library is very experimental and educational, but it, it encapsulates some of the memory and implementation and design patterns that I'm thinking of on an everyday basis, that we're thinking

[13:18](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=798s) of in MongoDB. So MongoDB, you probably get the point now, the memory provider for agentic systems. There are tools out there that focus on memory management. Um, MemGPT, Mem0, Zep, they're great tools.

[13:33](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=813s) But after speaking to some of you folks and some of our partners and customers here, there is not, there is, there is not one way to solve memory, and you need a memory provider to build your custom solution to make sure the memory management systems that you're able to implement are effective.

[13:53](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=833s) So we really understand the importance of managing data or managing memory, and that's why earlier this year, we acquired Voyage AI. Now they create the best,

[14:06](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=846s) no offense, over there, embedding models in the market today. Voyage AI embedding models are... We have, uh, text, multi-modal, we have re-rankers, and this allows you to really solve the problem or at least reduce AI hallucination within your RAG and agentic systems.

[14:25](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=865s) And what we're doing, and what we're focused on, the mission for MongoDB, is to make the developer more productive by taking away the considerations and all the concerns around managing different data and all the process of chunking retrieval strategies.

[14:41](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=881s) We, we put that into the database. We are redefining the database. And that's why in a few months, we're gonna be pulling in Voyage AI, the embedding models and the re-rankers into MongoDB Atlas, and you will not have to be writing chunking strategies for your, um, for your data.

[15:00](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=900s) I see a lot of people nodding, yeah. That's good. So MongoDB is a, i- is a household name, to be honest. We've, um... I watched MongoDB IPO back when I, back when I was in university.

[15:11](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=911s) I bought the stocks when I was in university, um, three, just three. I only had about £100. Um, I was broke. But

[15:21](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=921s) we are very focused, and we take it very seriously making sure that you guys can build the best AI products, AI features very quickly in a secure way. So MongoDB is built for the change that we are gonna experience now, tomorrow, in the next couple years.

[15:37](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=937s) I wanna end with this. You know who these two guys are?

[15:41](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=941s) Damn. Okay. This is Hubel and Wiesel. They won a Nobel Prize, um, in the late '90s, but they did some research on the visual cortex of cats. Um, they experimented with cats.

[15:53](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=953s) They, that... This probably wouldn't fly now, but back in the '50s and '60s, things were a bit more relaxed. But they found out that the visual cortex of the brains between cats and humans actually worked by learning different hierarchies of representation, so edges, contours, and abstract shapes.

[16:11](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=971s) Now, people that are in deep learning will know that this is how convolu- convolutional neural network works. And the research that these guy- these guys did inspired and informed convolutional neural networks.

[16:24](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=984s) That's face detection, object detection. It's, it all comes from neuroscience. So we are architects of intelligence, but there is a better architect of intelligence, it's nature. Nature's created our brains.

[16:37](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=997s) It's the most effective form of intelligence and, well, some humans that I meet, but it's the most effective form of intelligence that we have today, and we can look inwards to build this agentic system.

[16:47](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=1007s) So last week, Saturday, myself and Tengyu, he's the chief AI scientist at MongoDB, also the founder of Voyage AI, we sat with these three guys in the middle, are neuroscientists.

[16:59](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=1019s) Kenneth has been exploring human brain and memory for over twenty years. And, and over here is Charles Packer. He's the creator of MemGPT or Letta. And we are having this conversation.

[17:11](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=1031s) And once again, we're mirroring how we're bringing neuroscientists and application developers together to solve and push us on the path of AGI. So that's my talk done. Check out Memoriz, and you can come talk to me about memory.

[17:27](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=1047s) Add me on LinkedIn if you want this presentation. Thank you for your time. [upbeat music]
