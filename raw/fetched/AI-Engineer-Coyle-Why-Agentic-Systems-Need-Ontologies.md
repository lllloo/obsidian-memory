---
title: "Why Agentic Systems Need Ontologies"
description: Frank Coyle 說明形式化領域模型、圖推論與驗證如何在 agent 的提議動作造成代價前先加以約束
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/Sir59K8ZDPU-ontologies-for-agentic-systems
published: 2026-07-23
tags:
  - ai-agent
  - knowledge-graph
---

> [影片](https://www.youtube.com/watch?v=Sir59K8ZDPU)，上架日以台灣時間計。場次：AI Engineer World's Fair 2026（2026-06-29 至 2026-07-02）。AI Engineer 官方閱讀頁由 defuddle 轉存，Related talks 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://assets.ai.engineer/sites/aiecode2025/knowledge-corpus/objects/sha256/6b/6b7d7b08ba408e6262221540095e08743eda0731c0ba21f85cc6e92188237795.json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/Sir59K8ZDPU/hqdefault.jpg)

## Slide chapters

16 slide and demo groups · Timestamps are approximate.

![Title slide introducing agentic systems and ontologies, presented by Frank P. Coyle.](https://assets.ai.engineer/sites/aiecode2025/sha256/d5948415d778c51c6a6bfdaed2f53868123e62b90d2e4104a24e1e6755f3a406.webp)

Why Agentic Systems Need Ontologies 0:15 Frank Coyle introduces how agents and ontologies fit together, pairing probabilistic reasoning inside with logical guardrails outside.

![A quotation attributed to Sister Corita Kent introduces experimenting, building, and iterating.](https://assets.ai.engineer/sites/aiecode2025/sha256/16a4f25cbe6cc403e21074cbfbcd35c32e845fe0e83126692a350e662414a1fe.webp)

My Teaching Philosophy 1:07 Coyle uses Sister Corita Kent’s Rule 6 to frame learning as making: experiment with code, build to understand, and treat a first attempt as a step toward the next version.

![A comparison of the neural lineage of agents with the symbolic lineage of ontology.](https://assets.ai.engineer/sites/aiecode2025/sha256/f2316a0a9eb69c3de1ae9c57f62139b2ce54f8b0cb2dfa5fa09057be9d2f129e.webp)

Two Lineages 2:19 Agents perceive, decide and act; ontologies formalize a shared conceptualization. The slide contrasts probabilistic proposals with what symbols and inference permit.

![An agent and an ontology combine into a neurosymbolic system with formalized guardrails.](https://assets.ai.engineer/sites/aiecode2025/sha256/f769c15928831c3815712349c5b844cec7ed22d191c035b2f2a7c1bb7f77c80e.webp)

The Convergence: Neurosymbolic AI 4:21 The speaker presents neurosymbolic AI as a probabilistic agent operating within an ontology’s formal guardrails: the agent proposes, and the ontology permits.

![A graph connects customer, order, refund, and product entities with labeled relationships.](https://assets.ai.engineer/sites/aiecode2025/sha256/7ff446f224c8004da4e964f24ccaebb762cce1fd657a9dd7dc10f20e102e8a38.webp)

Ontology: Data as Graphs 5:22 The example models customers, orders, refunds and products as nodes. Labeled edges connect them: a customer places an order, which contains products and can be refunded.

![Top-down and bottom-up approaches meet around an example ontology, with suggested existing vocabularies to reuse.](https://assets.ai.engineer/sites/aiecode2025/sha256/63be3f8ddb755b2e8ba0b58239f106893d32cb058a3a1d770ba55a08d49a7167.webp)

How to build an ontology for your organization 8:16 Experts can define an ontology top down while entities and relationships are extracted bottom up from documents and reviews. Existing general and domain vocabularies can optionally be reused.

![Examples illustrate domain and range inference, transitive relationships, and a functional property.](https://assets.ai.engineer/sites/aiecode2025/sha256/0a2da84b5b779aa407a8ba866e9d01c3bba07de0d8049686a586013a4539eb3c.webp)

RDFS infers. OWL constrains. 9:11 RDFS infers that Bob is a teacher and Scooter a student from teaches. OWL closes an ancestor chain and infers that two values of the same subject's functional property identify one individual.

![A three-part autonomous loop connects perceive, decide, and act.](https://assets.ai.engineer/sites/aiecode2025/sha256/f608b7ff34a99e3e10cee7613b600f9cb150d1255b0ac27ed061f5f9d51230b4.webp)

What about Agents? 12:17 An agent cycles from perception to decision to action and back. The speaker proposes using ontology derivations and constraints to help agents.

![Sequence, conditional, and loop are presented alongside two quotations about designing loops for agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/242186d6f03c7db4391a4a88e04891a512ba005ec22dab2cdb0ba92493978e13.webp)

CS keeps rediscovering the loop 12:25 Böhm and Jacopini’s sequence, conditionals and loop form the speaker’s account of computation. He presents iteration as the final piece, then connects it to loops in agent design.

![Infinite loops, goal drift, and token costs are presented as risks, with symbolic rules proposed as guardrails.](https://assets.ai.engineer/sites/aiecode2025/sha256/b2e5ac4da2299d81d4b5182c8e95b767683a525d1c66cbe98fb9b1a075158c03.webp)

The loop is where it breaks 13:41 Agent loops can run indefinitely, drift from their goals, and drive up token costs. The slide proposes bounded symbolic rules as guardrails around the probabilistic engine.

![Pseudocode for an agent tool loop marks input validation before a tool call and ontology-based output validation afterward.](https://assets.ai.engineer/sites/aiecode2025/sha256/ce4cdf12c4fea3fa9674248ed0b95d885482303e80d50a4a7e599c2aa392bc2c.webp)

A Claude agent loop: call a tool, check stop\_reason, repeat 14:25 The loop checks whether Claude requested a tool, then runs it and adds the result to the conversation. Pydantic checks the input before execution; an ontology checks the output before it propagates.

![Three panels describe input validation, output validation, and side-effect-free agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/83c20592b53ee311aaf82a0781f09f5b43e960d2bcbb1ac120d2f2673f77b934.webp)

Two gates and a rule that makes them safe 18:21 Pydantic checks the tool call’s structure before execution; the ontology checks the result against domain rules afterward. A side-effect-free agent lets the result be rejected before changes reach the world.

![Table pairs English rules with OWL axioms and example errors.](https://assets.ai.engineer/sites/aiecode2025/sha256/cb17db4fc5d5b3724bf17b7b5d530f8d1d45af430b4ab59e3b98a97bfc265cf4.webp)

OWL catches what prose can't pin down 18:48 The slide pairs owl:oneOf with a fixed list of statuses to catch values such as “probably shipped.” It also presents a functional property as a check against a second refund.

![A flow from candidate triples through ontology checking to a verdict, followed by OWL property examples.](https://assets.ai.engineer/sites/aiecode2025/sha256/ec2a6a08d08582578d1f5117ad485272a5ba258f3a672bb19645ae6198e009e2.webp)

The reasoner as a validation layer 20:00 A reasoner checks LLM-generated triples against an ontology, then flags, rejects or sends violations for repair. The slide illustrates checks using transitivity, inverse relations, asymmetry, disjointness and domain or range.

![RDFS supplies vocabulary and OWL adds inference for declared constraints.](https://assets.ai.engineer/sites/aiecode2025/sha256/5c99c5e4e078533d7e928b1210fc5d505c9447d9a0c5043db64d9e4ce409a35c.webp)

The guardrail: ontologies, RDFS and OWL 20:17 Coyle proposes RDFS vocabulary and OWL inference as a bounded guardrail around the probabilistic loop: anti-patterns identify what to forbid, and ontology constraints specify what the thing is not.

![Closing slide with a message about making and the presenter's professional contact information.](https://assets.ai.engineer/sites/aiecode2025/sha256/5b089405756c7cbe930783a2d090e6a8d743e70631e82761387500fb6a678924.webp)

Thank you 20:27 Coyle closes with an invitation to keep making. He named his site Code Supreme after John Coltrane’s Love Supreme and says it includes music.

Read the talk

## Why Agentic Systems Need Ontologies

![Selected presentation frame from Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley at 1180 seconds](https://ai.engineer/api/talk-essay-media/2fd60e43d72a13a793dac4c3581bf8fbbc7e604b5cfae0ece4fb5ea4c2c49d40)

Why Agentic Systems Need Ontologies

Frank Coyle explains how formal domain models, graph-based inference, and validation can constrain probabilistic agents before their proposed actions produce costly or incorrect outcomes.

From a talk by [Frank Coyle](https://ai.engineer/speakers/frank-coyle)

At a glance

### Ideas worth remembering

- **Ontologies give agents an explicit domain model** of entities, properties, and relationships instead of relying entirely on probabilistic language generation. [3:49](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=229s)
- **Top-down and bottom-up modeling are complementary approaches**: experts can define core business concepts, while observed customer interactions can reveal additional entities and relationships. [5:23](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=323s)
- **RDFS and OWL add inference and constraints**, enabling systems to derive classifications, follow transitive relationships, and reason about relationships that permit only one value. [9:18](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=558s)
- **Validate tool results inside the agent loop** before accepting them; inconsistent outcomes can be returned to the model or escalated to a human. [14:39](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=879s)
- **Type checking and business-rule checking solve different problems**: Pydantic validates parameter structure, while ontologies can identify duplicate refunds, misdirected payouts, and invalid status values. [17:43](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1063s)
- **Delay side effects and control iteration** because agent loops can drift, run indefinitely, increase token costs, or commit incorrect changes before domain validation occurs. [13:13](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=793s)

01 [1:30 ↗](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=90s)

### Two traditions converge in agentic AI

![Selected presentation frame from Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley at 214 seconds](https://ai.engineer/api/talk-essay-media/6b51f871ade7fbe1e7ce530da24fc4864597dc0f3f125db47782ebd250c9a406)

Two traditions converge in agentic AI

Frank Coyle frames agentic systems as the convergence of two intellectual traditions: agents that perceive, decide, and act, and ontologies that describe the entities, relationships, and categories within a domain. His central argument is that useful autonomy requires more than a model that can generate plausible language; it also requires an explicit account of the world in which the agent operates. [1:30](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=90s)

An ontology provides a **formal, shared conceptualization** of that operating environment. Rather than leaving an organization’s assumptions implicit in prompts or scattered across application code, it identifies the concepts that matter and specifies how they relate. Coyle describes the combination of probabilistic language models with formal representations as **neurosymbolic AI**, joining neural-network capabilities with symbolic mechanisms such as rules and knowledge graphs. [3:49](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=229s)

The objective is not to eliminate the generative character of language models. Coyle treats their probabilistic, imaginative behavior as part of their value, while arguing that the same behavior makes them unreliable as the sole authority over domain-specific decisions. Symbolic structures can therefore serve as guardrails without replacing the model’s ability to interpret context and propose actions. [3:49](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=229s)

02 [5:23 ↗](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=323s)

### Build a domain model that can evolve

![Selected presentation frame from Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley at 521 seconds](https://ai.engineer/api/talk-essay-media/e2fba988eac2b0dda06a0302afc2108cf25f6ef158f938f36c857015f9ca8af3)

Build a domain model that can evolve

At its simplest, an ontology represents **entities**, their **properties**, and the **relationships** connecting them. Coyle associates this approach with graph-based data structures, where additional properties or relationships can be attached as the domain evolves. He contrasts that flexibility with relational schemas, which he characterizes as more restrictive when new kinds of information require structural changes. [5:23](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=323s)

A **top-down** approach begins with domain experts defining the important concepts and relationships. In a business setting, that might include purchase orders, customers, and customer representatives, together with their respective properties and interactions. Coyle connects this method to earlier expert-system work while noting a historical limitation of those systems: they struggled to scale. [5:23](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=323s)

A **bottom-up** approach instead extends the ontology using information encountered in practice, such as customer interactions and the entities or relationships those interactions reveal. Existing vocabularies can also reduce the need to invent terminology from scratch; Coyle points to schema.org, Dublin Core, social-network modeling, and DBpedia as examples of prior work that can inform a domain model. [6:38](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=398s)

03 [9:18 ↗](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=558s)

### Turn relationships into inference and constraints

![Selected presentation frame from Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley at 666 seconds](https://ai.engineer/api/talk-essay-media/9b6b3aec41c43185ba6ccf69c986d0938b122c2dba2477afd2708e5353305947)

Turn relationships into inference and constraints

A graph of named entities is useful, but Coyle emphasizes the additional value of technologies such as **RDFS** and **OWL**, which support inference and control over the graph. These mechanisms describe what relationships imply, allowing the system to derive information that was not explicitly entered as a separate fact. [9:18](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=558s)

For example, if a teaching relationship has the domain of teacher, a statement that Bob teaches scooter implies that Bob is a teacher. If all teachers are persons, the system can further infer that Bob is a person. If the same relationship has the range of student, scooter can also be classified as a student, expanding the system’s understanding through structured rules rather than additional model-generated guesses. [9:18](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=558s)

OWL-style properties extend this reasoning. A **transitive property** allows an ancestor relationship to carry across multiple generations: if Sue is an ancestor of Mary and Mary is an ancestor of Anne, Sue can be inferred to be an ancestor of Anne. A **functional property** permits only one value for a relationship; in Coyle’s example, two different names supplied for one person’s father imply that those names refer to the same individual. [10:29](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=629s)

Coyle presents these derivations and constraints as an auxiliary reasoning layer alongside the graph itself. That separation matters for agentic systems because the graph supplies domain facts, while the accompanying rules determine which conclusions or proposed relationships are consistent with the domain model. [9:18](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=558s)

### Infer classifications from a teaching relationship

**Bob teaches scooter** Asserted teaching relationship

**Bob is a teacher** Teaching domain is teacher

**Bob is a person** Every teacher is a person

**scooter is a student** Teaching range is student

Domain, subclass, and range rules derive additional facts from one relationship.

Read the diagram as text
- **Bob teaches scooter.** Asserted teaching relationship
- **Bob is a teacher.** Teaching domain is teacher
- **Bob is a person.** Every teacher is a person
- **scooter is a student.** Teaching range is student
- Bob teaches scooter → Bob is a teacher: Domain inference.
- Bob is a teacher → Bob is a person: Teacher implies person.
- Bob teaches scooter → scooter is a student: Range inference.

04 [3:49 ↗](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=229s)

### Place ontology checks inside the agent loop

![Selected presentation frame from Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley at 918 seconds](https://ai.engineer/api/talk-essay-media/4bdd4ba087ef5e27e0e26ef1e02adda6e94d5273f2a21ce7ed143a8dac356eb4)

Place ontology checks inside the agent loop

Agent loops give a system the ability to revisit a task, request tools, and continue iterating. Coyle links this pattern to established programming concepts—sequence, conditionals, and iteration—but stresses that loops introduce operational risks: they can become infinite, drift as agents interact, or accumulate significant token costs. Greater capability therefore also increases the need for explicit controls. [11:53](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=713s)

In his Claude agent example, the language model receives a prompt and information about an available tool. The model does not execute the tool itself; it proposes the call and its input parameters, after which application code inspects the model’s stop reason and executes the tool when the response indicates tool use. This distinction places responsibility for real-world execution in the surrounding system rather than in the model alone. [13:13](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=793s)

The critical intervention comes **after the tool runs and before its result is accepted**. Coyle proposes translating the returned information into a representation that a domain-aware validator can evaluate against the ontology. If the result is reasonable, the loop can continue; if it is inconsistent, the application can send the problem back to the model or involve a human. [16:15](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=975s)

This pattern treats ontology validation as part of the agent’s control flow, not merely as background documentation. The model contributes contextual interpretation and candidate actions, tools supply operational results, and the ontology provides a structured basis for deciding whether those results fit the organization’s established concepts and rules. [3:49](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=229s)

### Validate tool results inside the agent loop

**Model proposal** Tool call and input parameters

**Tool execution** Application executes requested tool

**Ontology validation** Check returned information against the domain model

**Accept result** Continue with a reasonable result

**Return to model** Explain why the result failed

**Human review** Escalate an unreasonable result

Application code executes proposed tool calls and checks returned information against domain rules.

Read the diagram as text
- **Model proposal.** Tool call and input parameters
- **Tool execution.** Application executes requested tool
- **Ontology validation.** Check returned information against the domain model
- **Accept result.** Continue with a reasonable result
- **Return to model.** Explain why the result failed
- **Human review.** Escalate an unreasonable result
- Model proposal → Tool execution: Execute proposed call.
- Tool execution → Ontology validation: Validate tool output.
- Ontology validation → Accept result: Reasonable.
- Ontology validation → Return to model: Unreasonable.
- Ontology validation → Human review: Escalate.

05 [13:13 ↗](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=793s)

### Separate type safety from business correctness

![Selected presentation frame from Why Agentic Systems Need Ontologies — Frank Coyle, UC Berkeley at 1104 seconds](https://ai.engineer/api/talk-essay-media/d75ae4f9c8f3c9e9d2160f31f53c1fe0dd023fbe891e49f0b01ec46d7527814a)

Separate type safety from business correctness

Coyle distinguishes **structural validation** from **semantic validation**. He recommends Pydantic for checking that incoming parameters have the expected types, then using the ontology to evaluate whether the resulting action or data makes sense within the domain. Correctly shaped inputs are necessary, but they do not establish that an operation respects business relationships or domain constraints. [17:43](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1063s)

He also recommends keeping agents free of consequential side effects until their proposed behavior has passed validation. In practical terms, an agent should not immediately alter a database or otherwise commit a change simply because a model proposed it. Running the proposal through ontology-based checks first makes it possible to reject or escalate a problematic action before it becomes durable. [16:15](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=975s)

The examples are concrete: a second refund on the same order, a payout routed to a support representative instead of the buyer, or an invented order status outside an allowed set such as paid, shipped, and refunded. Coyle argues that functional properties, disjoint categories, and constrained values make these failures more explicit than relying on natural-language instructions alone. [18:59](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1139s)

The proposed architecture is ultimately a layered one: probabilistic models interpret and propose, typed interfaces constrain inputs, tools perform execution, and **ontology-backed reasoning** checks domain consistency before important outcomes are accepted. Coyle presents this as a practical guardrail for agent behavior, while acknowledging that loops still require careful management because drift, runaway iteration, and token costs remain possible. [13:13](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=793s)

### Related talks

- [Pydantic is all you need: Jason Liu](https://ai.engineer/talks/yj-wSRJwrrc-structured-llm-outputs-with-pydantic) Jason Liu
- [Production-Ready RAG: Retrieval, Evaluation, and Failure Analysis](https://ai.engineer/talks/TRjq7t2Ms5I-production-ready-rag) Jerry Liu
- [GraphRAG: The Marriage of Knowledge Graphs and RAG: Emil Eifrem](https://ai.engineer/talks/knDDGYHnnSI-graphrag) Emil Eifrem

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=0s) [upbeat music] Um, okay, we're gonna launch here. [clears throat]

[0:15](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=15s) So my name, uh, is Frank Coyle. Um, I'm, uh, I'm an educator. I'm teaching at Berkeley now. I've been doing this, uh, computer science stuff for, oh, thirty, thirty-five years.

[0:26](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=26s) And, um, I'm inter-- And right now it's kind of a critical time for, uh, poor computer science students. They used to be the-- used to be the only game in town, degree was a guaranteed job, and now thanks to AI, it's not.

[0:40](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=40s) But then again, five thousand people are here. So AI and, and agents are, um-- [smacks lip] seem to be the way to go. So the question is: How do we leverage this new universe that we are moving quickly into?

[0:54](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=54s) And so I wanna talk about how agents and ontologies, ooh, big word, fit together. But before you-- before I do that, I wanted to, um, [smacks lip]

[1:05](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=65s) wanted to give you my, uh, my educational philosophy. [clears throat] And this comes from, uh, someone called Sister Corita Kent, and it was made popular by John Cage, who was a, uh, an avant-garde musician.

[1:19](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=79s) And you gotta think about this a little bit. "Nothing is a mistake. There is no win, there's no fail, there's only make." And more and more today, that's what's important.

[1:33](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=93s) Get down and make stuff, and that's how you're gonna learn, not by necessarily reading. I'm also a big fan of writing. My early career was in neuroscience. I'm kind of coming back into it now that, uh, agentic AI is bringing, uh, kind of cognitive science back.

[1:51](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=111s) But engage your senses. Get a notebook, get a pen, a pencil, draw pictures, write stuff down. Just don't type, because when you type-- when you're typing, your brain is thinking about the letters on the keyboard.

[2:06](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=126s) When you're writing in a book, your whole brain, your, your whole sen-- all, all your sensory systems are engaged, and you're gonna learn faster that way. Okay, onto our talk.

[2:21](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=141s) Agents and ontology. So there are two lineages here, and I wanna talk about both, give you a little philosophical background. Um,

[2:29](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=149s) agents, when did we start talking about agents? It well goes, goes back to the early initial days of AI. People like John McCarthy,

[2:39](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=159s) uh, uh, uh, uh, Selfridge, Marvin Minsky, Society of Mind. People started thinking about the fact that this new computing technology was going to lead us into some kind of artificial intelligence, which is a term that came in nineteen fifty-six when all these characters got together and tried to figure out where the future was going.

[3:00](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=180s) Okay? And the concept of an agent finally evolved, things that perceive and decide and then act, and that's what we're seeing now. Now, what about ontologies? Well, it turns out ontologies are not that new.

[3:14](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=194s) Okay? It was actually Aristotle who first came up with the concept of we need a philosophy of, of being. Like, whoa, kinda heavy. Um, but came up with categories of being, and this kind of relates to what people are doing now with graph databases and knowledge representation.

[3:33](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=213s) And there are a couple of other people who kind of formalized it. Uh, Van Quine was a philosopher, and then this guy Gruber, nineteen ninety-three. And I think this captures what

[3:45](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=225s) knowledge and, uh, graph technology really represents. It is a, a formal specification of a shared conceptualization, and that's what we wanna give to our agents. We wanna give them our concept-- our conceptualization of the universe, our universe, our domains.

[4:05](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=245s) Okay? And now what's happening is you're getting the convergence of something that is probabilistic, the agents, the LLMs, with the, the more formal representations that you have with ontologies.

[4:22](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=262s) And so this term is now being used, you're k- hearing this a lot, neurosymbolic AI. Sounds pretty fancy, but it's really neural networks tied into symbolic AI, which rule-based systems come under that category, um, as do the knowledge graphs that we're, that we're assembling.

[4:46](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=286s) And so what I'd like to argue is that neurosymbolic AI sort of represents a way to keep the LLM on its guardrails, because LLMs are by nature probabilistic.

[5:02](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=302s) People worry about hallucinations, but that's the feature. That's actually a feature of large language models. It's who we are. We hallucinate in a way. We imagine things that may not exist, and then we turn them into reality, and that's what large language models do in, in, in, in a way.

[5:21](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=321s) Okay? So let's just quickly overview what ontologies are. It's not-- They're not complicated. They're basically a representation of entities and their relationships to other entities, and these entities have properties.

[5:38](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=338s) And this whole concept of graph databases arose when p- people began to realize that relational databases, sticking data into tables, was too restrictive.

[5:53](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=353s) You wanted to add something new to a relational database, so you had to add a new column. Man, and then, and then you have to redo the whole structure.

[6:02](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=362s) With a, with a graph database, you can just attach another item. You can just attach a property. You can attach a relationship. Okay? So the question often arises, okay, I, I get it, I need to have an ontology to represent, in a formal way, what my organization is doing.

[6:20](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=380s) How do I do it? Okay, there are a couple of ways you can approach it. You can have a top-down approach or a bottom-up approach. Top-down approach is you get the experts together, and they sit down and analyze the domain, come up with the entities.

[6:35](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=395s) What do we have? We have purchase orders, we have customers, we have customer representatives. And we're gonna structure them, they have properties, these are the relationships. Okay, that's one way, and this models what we were doing back in the '80s when I was involved in expert systems.

[6:51](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=411s) Everybody thought expert systems was the way to do AI. Symbolic AI was the way to go. Companies rose, millions of dollars were spent. Uh, the, uh, the Japanese created this, uh, Future World project in the late '80s.

[7:09](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=429s) People in America w- my, my son was taking Japanese in school because of these expert systems, and... But they couldn't scale. They couldn't scale, and then we went into a kind of AI winter.

[7:23](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=443s) Where did neural networks came-- come from? Neural networks were put out there in the '60s, but they couldn't scale because we didn't happen to have NVIDIA, who was off making GPUs to make v- make reality of the v- of the video games fantastic.

[7:41](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=461s) And then someone said, "Let's turn these things over to the neural networks," and of course, that's kinda why we're here now. So,

[7:49](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=469s) the other way you can-- uh, that, that people are adding to or creating ontologies is, is from the bottom up. For example, customer reactions. What are the things the customers are involved in?

[8:03](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=483s) Hey, the, these entities, these relationships, let's add this to our ontology. Let's, let's add this information to the graph. Now, as, as a help,

[8:14](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=494s) it's helpful to be aware that there are existing taxonomies that people have been working on for the last fifteen to twenty years, things like Schema.org, which has a whole set of terms and relationships, so you don't have to reinvent the wheel.

[8:29](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=509s) In fact, you-- it's to your advantage to use some of these ontologies. FOAF, a Friend of a Friend, for modeling social networks. The Dublin Core, which was an early r- an early attempt to come up with terms for describing, uh, research papers and books and so forth.

[8:50](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=530s) So there's a whole series of things. In fact, Wikipedia is based on an ontology called DBpedia, so when you do a search on Wikipedia, it's looking things up in its giant graph database.

[9:02](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=542s) So this stuff has been out there underlying a lot of what we already do. So take advantage of these things that already exist.

[9:12](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=552s) Okay. Now, what do you do when you build your ontology? Okay, so what? I know the-- what these entities are, I know what their relationships are, they have properties.

[9:22](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=562s) How can I do anything with them? Well, there are other augmenting technologies, auxiliary technologies, things that we call-- things like RDFS, which is a technology, and OWL, which I'll talk more about.

[9:35](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=575s) So these have-- these kind of sit over to the side of your graph. So I'm not gonna talk about on-- I mean, ontology is a big word, and it's often confusing and used in many ways.

[9:46](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=586s) But think you have a graph data structure, okay? And you have the entities and relationships, but you want to apply some control over them, or you want to be able to make inference over them.

[9:58](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=598s) So for example, there is, uh, some terms in this technology called RDFS,

[10:06](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=606s) domain and range. So if I say, "Teaches has a domain of teacher," that means if I say, "Bob teaches Scooter," in my text, I can infer that Bob is a teacher.

[10:21](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=621s) And if I say, "All teachers are persons," then this statement lets me know if I say, "Bob teaches Scooter," now I know Bob is a person, Bob is a teacher.

[10:29](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=629s) What about Scooter? If I say, "Teaches has a range of student," that means, uh, the right side of the verb, then Scooter is a student. And now I have this extra information into my system.

[10:43](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=643s) OWL also has a series of, of, of properties that allow you to make some inferences. So a transitive property. Transitive property says, if Sue is an ancestor, like ancestor is a transitive property.

[11:00](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=660s) If Sue is an ancestor of Mary, and Mary is an ancestor of Anne, then Sue is an ancestor of Anne. Okay. This was not initially into my graph system, but with applying these functional properties, I can then add and augment the system with this extra data, so that's very useful.

[11:21](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=681s) Then there are some properties called functional properties, which means only one. So, has father is a functional property. You can only have one father. You can only have one mother.

[11:36](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=696s) That is a functional property. Okay? So that's, that can serve as a constraint. So when--

[11:44](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=704s) if you say, "Bob is my-- Bob is Jim's father, BB is Jim's father," well,

[11:53](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=713s) the inference here is that Bob and BB are two ways of representing the same individual, because that is a functional property. You can only have one. So these derivations and constraints don't sit in the graph.

[12:06](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=726s) They sit sort of on the side, and they can help- As we're gonna see, I'm gonna propose, when we deal with agents, how they can, they can help us out.

[12:18](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=738s) So what about agents? Everybody's talking about agents now, and everybody's talking about loops. Loops, loops, loops everywhere. Loops have been around for a long time. Back in the '60s, people were debating who has the best programming language, Fortran or COBOL?

[12:36](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=756s) "No, mine is better." "No, mine is better." "Oh, you don't know anything. You don't know what you're talking about."

[12:42](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=762s) Böhm and Jacopini in nineteen sixty-six came out and said, "Okay, there is no real difference in programming languages if they have three aspects." Sequence, I can put statement A, statement B, statement C.

[12:55](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=775s) Fine. I have conditionals, I can have if/then. And the last piece, I have a loop. If I have a loop, if I have iteration, if I take these three things, the, the language is what's called Turing complete, can do any-- can compute anything that,

[13:13](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=793s) uh, can be computed by computational devices from the work of Alan Turing. Okay? And now we're seeing this in agentic AI. Agents are now have loops. Loops give us the last piece in the equation of giving us a technology that is capable of doing anything that computational devices can

[13:38](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=818s) do. The danger, though, of loops is that they can break. If you're, if you're a programmer, you know, you all go into an infinite loop.

[13:50](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=830s) N-not good. Loops can drift as agents start talking to each other, things get all-- go off, off the rails. And loops can cost you money. Token counts crank up as the loops continue, so you don't-- you need to be careful, okay?

[14:09](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=849s) But in a way, we are revisiting some of the early stuff with symbolic AI. I would argue we're going back to the world of expert systems,

[14:20](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=860s) which is the symbolic part of the whole thing. So I want to show you an example using Claude agent. So a little code here. Don't get scared, but I know nobody does Python anymore, but y-you gotta look at what the agent's giving you, and you gotta, you gotta move in and, and manipulate it.

[14:39](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=879s) So here's a, here's a loop, while True, classic Python loop. Okay? And so we have a client. So we're actually-- So the first little chunk here that you see, resp, the response, this is just some code where we have a model, and we have, uh, we have a prompt that's part of, part of the messages, and we

[15:01](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=901s) have a tool, and we're s-- we're asking the LLM to

[15:08](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=908s) solve this problem using a tool. Now, here's the, here's the catch.

[15:14](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=914s) LLMs can't do anything. All they can do is give us the next word with a high probability. Amazingly, we can now have these conversations with it, but they can't do anything.

[15:25](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=925s) But we can give it a tool, and we can give it what we want and say, "How do you think this tool can help us get what we want?"

[15:36](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=936s) And then the LLM will set up the parameters

[15:41](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=941s) and come back to us and say, "Okay, here's my response. I can't execute this tool, but I know what the input parameters are. I know what your context is.

[15:53](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=953s) I know what your prompt is. So here is the call that you need to make of the tool, because I can't do it. I'm the LLM. I'm just locked in this box."

[16:03](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=963s) Okay? So the second box, the second chunk is

[16:08](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=968s) stop_reason. So stop_reason means the LLM has stopped for some reason. The, the reason here is that it can't do anything, and if the reason is tool_use, "Ah, now it's time.

[16:21](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=981s) Let's go execute that tool." So that second line, get tool, it takes the response, which is formulating the, the parameters and triggering the action. Okay. Now, there's stuff in red here.

[16:34](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=994s) This is where I think the LLMs and other, uh... I'm sorry, not LLMs, the ontologies and stuff can come in. So

[16:45](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1005s) if you look down there, a-after the, the tool is called, it said, "Tool runs," this is where ontologies could come in. The tool's gonna give us information. We put the information in a form that our, our, our, our validator can use.

[17:07](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1027s) And th-think about the validator as operating with this-- these ontologies about our domain. Then we can

[17:16](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1036s) make some sense of whether the response of the LLM is reasonable. So this is the loop. Call a tool, check the stop reason. If it's a reasonable result, then let's go with it.

[17:32](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1052s) If it's not reasonable, go back to the LLM. Say, "Oh, this is, this is not working," or get a human in the loop. But the idea is

[17:43](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1063s) to surround the input with checks. Now, I've got this-- Something that you, that you should be at least taking a look at if you're doing some of this coding is something called Pydantic.

[17:52](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1072s) Pydantic is a way to specify s-- the types of-- what you want the types of the parameters to be. Those of you who, who do know Python, know Python is a unstructured type language.

[18:06](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1086s) So you can have a variable X equals twenty, X equals hello, no problem. There's no typing. Pydantic adds typing to that. So you wanna check your types with Pydantic, and then check your results with the ontology.

[18:23](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1103s) So Pydantic at the door, ontology at the ledger, and pure agents... Oh, by the way, your agents should try to have no side effects.

[18:32](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1112s) That helps the whole logic, meaning they're not running off doing something, that they're, they're changing, they're changing things in a database. Not yet. You wanna run them through the ontology first and make sure that works.

[18:44](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1124s) Okay. I only got an- I've, I've got another... Just a short time. I'm gonna try to show you some of the things that, um, that you can... Some logical constructs from, from something called OWL, the, the, uh,

[18:59](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1139s) the Web Object Language for, for objects. So you have these functional properties, disjoint properties. I'll just put these... You can look at the slides. But essentially, the errors it can catch, look over in the, the right-hand column.

[19:12](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1152s) A second refund on the same order is a, is, is a problem. [laughs] Ontologies could catch it, whereas it's ver- it's very tricky to do that in, in English. A payout sent to the support desk instead of the buyer, okay?

[19:27](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1167s) You can catch that with an OWL disjoint property, where customer and support rep are two separate entities, okay? Uh, oneOf, made, a made-up value, like probably shipped. You can specify, you must have certain kinds of values.

[19:44](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1184s) So, uh, the status, paid, shipped, or refunded, nothing else. And when you're in the pure text world, this can get, this can get funky because the, the LLMs are, again, probabilistic and, um,

[20:00](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1200s) return some crazy stuff. Okay. Uh, so really what-- the point I wanna make here is use these reas- you can have a reasoner built on ontology to check, keep the LLM on track, have guardrails to keep it honest, okay?

[20:18](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1218s) And for the guardrails, I'm referring to these concepts relat- these support technologies with RDFS and OWL.

[20:29](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1229s) And my, my bottom line is nothing is a mistake. There's no win, no fail, only make. Okay. Feel free to reach out to me, [REDACTED:email_address]. I've got a, I've got a, I've got a little website, codesupreme.ai.

[20:44](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1244s) I'm a big fan of, if you're John Coltrane, has a, has a, some jazz called, uh, called Love Supreme, so I've named my site Code Supreme, and if you go there, I got some music, and it's all good.

[20:57](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1257s) Okay. Thanks very much. [audience applauding] 20 minutes. [outro music]
