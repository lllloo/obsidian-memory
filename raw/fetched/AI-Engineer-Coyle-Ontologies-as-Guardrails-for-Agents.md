---
title: "Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley"
description: Frank Coyle 說明在 agent 迴圈何處檢查領域規則、如何建立共用詞彙，以及知識圖譜能從單筆訂單推論什麼
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/438fSpJ-FjE-ontologies-as-guardrails-agents
published: 2026-11-29
tags:
  - ai-agent
  - knowledge-graph
---

> [影片](https://www.youtube.com/watch?v=438fSpJ-FjE)，上架日以台灣時間計。場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。AI Engineer 官方閱讀頁由 defuddle 轉存，導言與 Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-c8ca8bc32b26cdd0765b&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

An agent can produce a perfectly well-formed tool call that violates the rules of your domain. Frank Coyle shows where to check those rules in an agent loop, how to build a shared vocabulary, and what a knowledge graph can infer from a single order.

![](https://i.ytimg.com/vi/438fSpJ-FjE/hqdefault.jpg)

## Slide chapters

32 slide and demo groups · Timestamps are approximate.

![Frank P. Coyle’s title slide introduces ontologies as guardrails for agents, pairing probabilistic reasoning with logical constraints. A small network diagram appears beside the title.](https://assets.ai.engineer/sites/aiecode2025/sha256/614488dc879f05ac354752165f3cdc5b169bbe09ee0b5134bfa7820dd0ca4a5a.webp)

From Shared Language to Enforceable Contracts — Ontologies as Guardrails for Agents 1:38 Frank Coyle proposes using ontologies to turn a shared vocabulary into enforceable rules. An agent can reason probabilistically while logical constraints outside the agent govern what it can do.

![Two columns trace the history of neural agents and symbolic ontologies. A perceive, decide and act diagram illustrates how agents propose likely actions, while ontologies define what is permitted.](https://assets.ai.engineer/sites/aiecode2025/sha256/66d449ffba15465075ece000a9484da51e893f856d9ee7b05534e342ab505fcc.webp)

Two lineages 1:49 Coyle traces agents to early AI and ontologies to Aristotle’s categories. A neural agent uses what it perceives to propose a likely action. An ontology uses shared definitions and logic to determine which actions are permitted.

![Agent and ontology panels combine into a neurosymbolic system. The agent proposes actions and the ontology determines what is permitted, placing probabilistic reasoning within logical constraints.](https://assets.ai.engineer/sites/aiecode2025/sha256/97d7dfdfde98f56e865e72f7e5ed0905bcca4ddd1199ad5344bd8b5982de2300.webp)

The convergence: NeuroSymbolic AI 2:50 An LLM agent uses probabilistic reasoning to propose actions in a domain it only partly understands. The ontology supplies the logical rules that determine which of those actions are permitted.

![Questions about the intelligence of LLMs appear above an illustration of a computer user facing a luminous artificial intelligence.](https://assets.ai.engineer/sites/aiecode2025/sha256/89664484bfd49157f3b766c602173a3d73f949e4bf7d8537b64b7f7e60527c14.webp)

Why Do We Need Knowledge When Interacting with LLMs? 3:29 A glowing AI towers over a computer user, seemingly all-knowing. Why would a model that smart need guardrails? Coyle’s answer is that an LLM doesn’t store facts the way a database does.

![A three-dimensional landscape connects to a colorful multidimensional semantic space containing labeled clusters of related concepts.](https://assets.ai.engineer/sites/aiecode2025/sha256/dc8736b661d1c393e7c2c9027eff40d29d4c31fc8216328d63d984e58df39eda.webp)

LLMs Don’t Store Facts 3:59 Humans navigate three dimensions. An LLM represents meaning as points in hundreds to thousands of dimensions, where related concepts cluster together. Coyle explains why hallucinations are possible even when an answer fits those patterns.

![A brain processes input and output tokens. Below, a startled person watches a robot standing on Earth announce that it can loop.](https://assets.ai.engineer/sites/aiecode2025/sha256/ca850a6e6f1844be1a95451996a0b5bc7d5f55ed73c4a538bbb6b89bbd7409d5.webp)

LLMs Are Just “Brains in a Box” 5:24 Frank Coyle pictures an LLM as a boxed brain. Tokens go in, tokens come out. What scares the cartoon bystander is that an agent can repeat the process. As the little robot standing on Earth puts it, “I can LOOP!”

![Three panels illustrate sequence, conditional execution and looping. Two quotations below describe the importance of loops in AI agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/9aae2d237c73002b713084656e41e0ef7bbe86b8986fe080d5d188fb50fa7931.webp)

AI Has Rediscovered the Loop 5:57 In 1966, Böhm and Jacopini described how programs sequence steps, branch and repeat. Sixty years later, Coyle points to a twist. Developers write loops that prompt their agents, and the LLM can control whether the loop runs again.

![An illustrated agent sends instructions from an LLM to a toolbox and receives results. Characters representing code handle tokens and execute actions. A footer explains how ontologies can help constrain agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/175fcc2c4a2d476a26a2653b6eb1a6f9cf4c3f4bc086c897bd780b1b74a90b90.webp)

The Loop Behind the Scenes 7:34 The little workers are Python code. They turn your prompt into tokens, call the tools the LLM selects, and feed the results back to it. The code can carry out a bad instruction just as readily as a good one. That’s where ontologies can help.

![A circular loop becomes a five-stage pipeline that gathers context, reasons, acts, observes results and updates state. Arrows identify guardrail opportunities between stages and show output feeding the next pass.](https://assets.ai.engineer/sites/aiecode2025/sha256/065168c03925e66cefb5969959d19e9c9e237511b1d0e0b108d74b255872f14c.webp)

The Agent Loop Is a Data Flow 9:20 Unroll one turn of the agent loop and you can see where guardrails fit. Each arrow carries data between steps. You can check a proposed tool call before it runs or inspect the result before it feeds into the next turn.

![Agent-loop pseudocode highlights input validation before tool execution and output validation afterward. A sidebar identifies Pydantic for input checks and ontology-based methods for checking results.](https://assets.ai.engineer/sites/aiecode2025/sha256/d34f21c20b7da0204821ff8ede726e5753259f26f3218aec9de3ea8fdfcfb743.webp)

Positioning Guardrails in an Agentic Loop 9:53 Pydantic checks the shape of the model’s proposed tool call before the tool runs. Afterward, the loop checks whether the result makes sense against the ontology before adding it to the conversation for the next turn.

![Eight panels group hook events by session, prompts and turns, tool calls, subagents and tasks, context and memory, models, environment and user interaction. Orange highlights key events for screening prompts, checking tool calls and guarding completion.](https://assets.ai.engineer/sites/aiecode2025/sha256/5288a087934ef23c8e25fb2e120a3da7ec48f22f1c8c7b0a50252924cee30b7e.webp)

HOOKS = guardrail opportunities 11:39 Hooks let you add checks without editing the agent loop. The orange events show where to screen a prompt, approve a tool call before it runs, inspect its result, and check whether the agent or a subagent should stop.

![An outlined philosopher faces an orbital diagram beneath a question about being and a quotation from Aristotle’s Metaphysics.](https://assets.ai.engineer/sites/aiecode2025/sha256/42dea3307b519027ddb0de87c6c946290531078441a3da636cb04645f4d45881.webp)

Ontology — What Is the Nature of Being? Aristotle’s Metaphysics 13:51 A philosopher faces a diagram of planetary orbits. Coyle’s slide glosses the Greek τὸ τί ἦν εἶναι in English as “the what-it-is-to-be”: what makes something the kind of thing it is?

![A hot dog topped with mustard, pickles and vegetables sits against the Chicago skyline beneath the question “Is a hot dog a sandwich?”](https://assets.ai.engineer/sites/aiecode2025/sha256/577250fdd785536cc01fc23f98f66d7dd2d4e5905d6d3e5639bacd736a38fcc2.webp)

Is a hot dog a sandwich? 14:04 Swap the bun for two slices of bread. Is it still a hot dog? Frank Coyle uses the barbecue dispute to explain where an ontology starts. Agree on what each term means and which terms are synonyms before defining classes and attributes.

![Top-down expert definitions and bottom-up extraction from documents converge on a graph connecting customers, orders, refunds and products. Side panels list reusable vocabularies and knowledge sources.](https://assets.ai.engineer/sites/aiecode2025/sha256/8f68c25360850dc3528fa61a7ef76316575491b4adc471a2c3c6fb3763354afb.webp)

How to jump-start an ontology for your organization 16:37 Have experts define your business rules and mine customer questions and reviews for the terms people use. Combine both in one graph linking customers, orders, products and refunds. Reuse terms from Schema.org or FOAF where they fit.

![Two basketball illustrations compare setting a screen with using established semantic standards and rolling toward the basket with structuring relationships for action.](https://assets.ai.engineer/sites/aiecode2025/sha256/73ae6af3e1a9e3bec909e50a79f505665ff8486764c4b9b3ac7007555cc4171d.webp)

The Ontology Pick-and-Roll 17:38 The pick is to borrow established terms from Schema.org and domain ontologies. The roll is to connect those terms so an agent can interpret a user’s query and act on what they mean.

![Three columns illustrate FOAF for people, schema.org for orders and SKOS for hierarchical refund reasons. A shared identifier connects the customer examples.](https://assets.ai.engineer/sites/aiecode2025/sha256/f8a50ce72825c479f64cb52c9e4d3b028f0417326cdeef089568b035737039e7.webp)

Start a taxonomy by borrowing 18:04 Reusing ex:ana links Ana Ruiz’s FOAF profile to the schema.org order that lists her as its customer. SKOS organizes refund reasons into a hierarchy, with Damaged and WrongItem both under Issue.

![Onto-Explorer displays sample domains with Personal AI muse selected, an editable application description and 25 highlighted vocabulary keywords.](https://assets.ai.engineer/sites/aiecode2025/sha256/b89d27336f8c927011a8a6484a6bc6d5f5856315de5e6f9b62db420cea4f6f80.webp)

Onto-Explorer: Describe your domain 18:38 Onto-Explorer flags 25 words in the Personal AI muse sample. The description puts Childhood and Places under Memory, making broader and narrower useful terms to look for across 12 standard vocabularies.

![FOAF is selected in a ranked vocabulary list. The details explain its use for people and social connections, report 12 matching terms and show Person, Agent and Organization classes.](https://assets.ai.engineer/sites/aiecode2025/sha256/75faa9ce7b2537fd1c811f9f7e9f7ca4799babc140828f9ac95dd1b9eb92a8c1.webp)

Onto-Explorer: FOAF vocabulary 19:11 Onto-Explorer ranks FOAF first, with 12 matches among the 16 terms shown. The yellow labels pair words from the app description with existing class names, matching “member” to foaf:Person and “organization” to foaf:Organization.

![SIOC is selected in the vocabulary browser. Its description covers online communities and user accounts, with 11 matching terms and visible Site, Forum and Thread classes.](https://assets.ai.engineer/sites/aiecode2025/sha256/b9af3c345f6dae4bbf19b0761fc587f337157b46c082ed0c3dc8b3ed035ae76f.webp)

Onto-Explorer: SIOC vocabulary 19:49 Selecting SIOC shows that 11 of the 13 terms displayed match the app description. Onto-Explorer maps “community” to sioc:Site, for example. FOAF describes the person behind a post, while SIOC describes the account they use.

![PROV-O is selected in the vocabulary browser. The details explain tracking information origins and responsibility through Entity, Activity and Agent classes.](https://assets.ai.engineer/sites/aiecode2025/sha256/f097fb5070b0830f0890e397f8c3b5c0d03ee2b4ea98d8fdc4a9ebf7ed7bab79.webp)

Onto-Explorer: PROV-O provenance ontology 20:02 Selecting PROV-O shows how to trace a dataset’s history. The dataset is an entity, the work that produced it is an activity, and the person or software responsible is an agent. If you only need a creator and a date, Dublin Core is simpler.

![A hierarchy places EliteCustomer and GuestCustomer beneath Customer, which is a subclass of Person. RDF statements illustrate how an elite customer is also a person.](https://assets.ai.engineer/sites/aiecode2025/sha256/fce646825eaa95bf8ff05c0e5f8251538b34f782f672714c0485ee4b8f41f759.webp)

Ontology step 1: identify hierarchies 20:32 EliteCustomer and GuestCustomer are both subclasses of Customer. Linking Customer to the borrowed class foaf:Person with rdfs:subClassOf lets a reasoner infer that every member of either subclass is a person.

![The orders property connects the Customer domain to the Product range. From Ana ordering a mug, a reasoner infers that Ana is a customer and a person, and the mug is a product.](https://assets.ai.engineer/sites/aiecode2025/sha256/7217629c5595cc4140ead8dfba4efbb559c3599484bbb7813731558a722f5502.webp)

Ontology step 2: define properties 21:06 From one fact, Ana orders a mug, RDFS infers three more. The domain of ex:orders makes Ana a Customer, its range makes the mug a Product, and the class hierarchy makes Ana a Person. SHACL handles validation.

![Three diagrams illustrate transitive, inverse and functional OWL properties. Dashed arrows show inferred location, the reverse ordering relationship and equivalence between two customer identifiers.](https://assets.ai.engineer/sites/aiecode2025/sha256/e3d1d39b4d1c6e32765f02fea1c843810b19628760fe513f91ce7283602383aa.webp)

OWL: properties with behavior 22:04 Declare how a property behaves and OWL can infer that Denver is in the USA, that the mug Ana orders was ordered by Ana, and that two customer IDs for the same order refer to one person if placedBy is functional.

![The orders property has arrows to its creator, creation date and source. A note explains how an agent can use provenance to assess whether a definition is trusted and current.](https://assets.ai.engineer/sites/aiecode2025/sha256/97ea8aad851385f7f5479dfa6f928bda197cb62509a595b42ddc1748e2f39e33.webp)

Properties are entities too 23:17 The orders relationship can itself have a creator, creation date and source. An agent can check who defined the term and where it came from before deciding whether to trust the definition.

![Seven RDF triples appear beside a graph connecting a customer, another person, a phone, an order and a refund. Green nodes represent ontology or taxonomy terms, and purple nodes represent data.](https://assets.ai.engineer/sites/aiecode2025/sha256/001fb306f97bc34e83677c39445fb356ab1286316c354114a9af6d6ce828431f.webp)

Step 3: the knowledge graph 24:05 Each of the seven triples adds one labeled arrow to the graph. Follow refund7 to order A-91 and you can see that Ana placed it and it contained a phone. The green vocabulary terms classify Ana as an EliteCustomer and give the refund reason as Damaged.

![A Pydantic refund model blocks a tool call because its order identifier, amount and reason violate validation rules.](https://assets.ai.engineer/sites/aiecode2025/sha256/22a9ea8e4071bcaf3b476e61bfd9da576a7aa63fde66348a66d7c19246332cba.webp)

Pydantic as a Guardrail 24:37 Pydantic blocks the refund before the tool runs. The order ID 91 lacks the A- prefix, 900 exceeds the 500 cap, and changed mind isn’t one of the two reasons allowed by the SKOS taxonomy.

![A SHACL shape requires exactly one associated order and restricts refund reasons. An attempted write fails both checks.](https://assets.ai.engineer/sites/aiecode2025/sha256/8f8c88e1bb9acd53fbf6a9c799747c9a1fa8d4d139c2a0dfb517844998a03ac0.webp)

SHACL as a Guardrail 24:59 The refund shape requires exactly one order and limits reasons to Damaged or WrongItem. The agent supplies no order and uses ChangedMind, so the guardrail rejects the graph write for two violations.

![A SPARQL ASK query blocks an answer when the graph identifies a different customer. A missing record alone does not establish a contradiction.](https://assets.ai.engineer/sites/aiecode2025/sha256/4f7e0061bd3076648afe5106fb69a1dd05f7d89c5bd236a952170999facaabcb.webp)

SPARQL as a Guardrail 25:10 The agent says Raj placed order A-91. A SPARQL ASK query finds a different customer, Ana, and blocks the answer. With no record, ASK would return false: the claim would be unknown, not disproved.

![A SWRL rule derives automatic refund approval for an elite customer with a damaged item. A refund lacking the approval fact goes to human review.](https://assets.ai.engineer/sites/aiecode2025/sha256/917043b6f82efcf812c91305f038ec69a764412ee08919457d15ff06fffaeb6a.webp)

SWRL as a Guardrail 25:19 The agent wants to auto-approve refund9, but the guardrail sends it to a human because there's no AutoApproved fact. refund7 qualifies because the order came from an Elite customer and the item was damaged.

![Two panels introduce ODRL for permissions and conditions and PROV-O for recording who performed an action, when and using what sources.](https://assets.ai.engineer/sites/aiecode2025/sha256/1483cc0fafd15f5538691aaad8da77875ffb663a08f5f4646182317b5b207c00.webp)

What about policies and governance? 25:37 ODRL describes who may take an action and under what conditions. PROV-O records who actually took it, when, and what inputs they used.

![A PROV-O record links a refund to an activity, a software agent and a policy. An auditor's question and answer illustrate how the record supports an audit trail.](https://assets.ai.engineer/sites/aiecode2025/sha256/06c5d94a355a7103a1f6e300455f03a3b305f713d0bf242c83b38d631108ff51.webp)

PROV-O for provenance 25:44 An auditor can trace refund7 back to run 42, where the refund agent acted on behalf of Dr. C using refundPolicy. PROV-O links the refund, the run and the agent into an audit trail queryable with SPARQL.

![A quotation attributed to Sister Corita Kent encourages making things without judging success or failure. Two QR codes accompany the presenter's resources and public contact links.](https://assets.ai.engineer/sites/aiecode2025/sha256/140491e8c0aeee5134996020eceabd03dd491d302db56da52c4e691d20ef31a7.webp)

My Teaching Philosophy 25:51 Frank Coyle closes with Sister Corita Kent's Rule 6: focus on making things rather than judging each attempt as a win or a failure. He shares QR codes for OntoExplorer and CodeSupreme.

At a glance

### Ideas worth remembering

- Inspect the model’s stop reason before dispatching a tool. A completed answer, a token limit and a request for execution call for different handling.
- Check proposed arguments before execution and returned information before feeding it back to the model. Claude Code’s `PreToolUse` and `PostToolUse` hooks expose those opportunities.
- Build the vocabulary with domain experts and customer language. Reuse established terms where their meanings fit, then connect the definitions to actual facts in a knowledge graph.
- RDFS and OWL let a reasoner derive additional statements from existing facts. A single order can establish the buyer’s class, the product’s class and the corresponding inverse relationship when the ontology supplies the relevant declarations.
- Inference and validation can produce different outcomes from the same input. OWL can infer that two names identify one individual, while a SHACL count constraint can flag multiple values.
- Match the check to the claim. Pydantic can validate a refund field’s format, SPARQL can check graph relationships, logical rules can express policy, and provenance can explain where the supporting information came from.

01 [0:13 ↗](https://www.youtube.com/watch?v=438fSpJ-FjE&t=13s)

### What changes when a language model can loop?

In 1983, [Frank Coyle](https://www.frank-coyle.ai/) came to San Francisco for the West Coast Computer Faire. People were assembling boards and showing one another what they could do with a microprocessor. He recognizes much the same excitement around AI today. This time, the interesting engineering question is what happens when you give the software running on those chips the ability to decide what to do next.

Two traditions in AI have something to offer here. Agent research asks how a system can decide and act. Ontologies make explicit what exists in a domain and how its concepts relate. Coyle borrows Gruber’s definition of an ontology as a formal specification of a shared conceptualization. Combining those traditions gives him a working definition of **neurosymbolic AI**. Put probabilistic reasoning inside the system and logical constraints around it.

Why bother with the logical machinery if the model already knows so much? A language model learns from books, documents and websites. Its numerical representations place information in a high-dimensional space. Coyle uses a vector of 4,096 numbers as an example. Generating a plausible continuation from those learned representations gives you no guarantee that the model looked up or verified a particular fact. The capacity to imagine possibilities is useful. It also makes invented answers unsurprising.

In isolation, Coyle’s model is a brain in a box. Tokens go in. Tokens come out. The consequential change comes when a program acts on those tokens, feeds the result back and lets the model choose again.

That should sound familiar to anyone who remembers the old arguments over COBOL, Fortran and Lisp. Coyle invokes the structured programming result associated with Böhm and Jacopini. With suitable operations and state, sequence, conditional selection and iteration suffice to express general computation. The practical point for agent builders is that a model can now influence the branches and repetitions of a program. One generated answer can determine which operation runs, whose result in turn influences the next operation.

[0:13](https://www.youtube.com/watch?v=438fSpJ-FjE&t=13s) [0:43](https://www.youtube.com/watch?v=438fSpJ-FjE&t=43s)

02 [7:27 ↗](https://www.youtube.com/watch?v=438fSpJ-FjE&t=447s)

### Find the two places to check a tool call

Imagine the brain in the box surrounded by little characters doing all the work. The characters are Python code. One takes the user’s prompt, prepares the input and tells the model which tools are available. Given ten tools, the model might choose tool B and supply its parameters. At that instant, nothing has run.

The application runs B, collects the result and sends it back to the model. The model now has information it can use to write an answer, possibly with a little gratuitous praise for the genius who asked the question. Or the interaction can continue. Draw that `while` loop as a data flow and the places where the application can intervene become much easier to see.

What tells the application to run B? Inspect the reason the model stopped generating. It may have finished answering, reached its token limit or requested a tool. In Coyle’s stripped-down loop, only `tool_use` takes the execution branch. Everything else leaves the loop. That exit alone cannot tell the caller whether it received a complete answer.

The tool branch gives you two different checks. **Before execution**, inspect the proposed arguments. Do they have the shape the tool expects? **After execution**, inspect what came back. Does the result make sense given the relationships and rules of the domain? The distinction matters whenever running the tool changes something. A check that must prevent an action belongs before that action occurs.

Trace a successful call through the loop below. The stop reason controls whether the application enters the execution branch. The result travels back into the model as information for its next decision. The surrounding program controls both handoffs.

### Where can the application intervene?

**User request and available tools** The application prepares both inputs for the model.

**Call the model** The response includes a stop reason and may propose tool B with arguments.

**Inspect the stop reason** The application decides whether to take the tool branch.

**Leave the tool loop** The model may have finished or reached its token limit.

**Check the arguments** Validate the shape of the input proposed for B.

**Run tool B** Application code performs the operation.

**Check the result** Compare the output with the facts and rules of the domain.

Only a tool request reaches the execution path. On that path, the application can inspect the proposed arguments and the returned result before passing information onward.

Read the diagram as text
- **User request and available tools.** The application prepares both inputs for the model.
- **Call the model.** The response includes a stop reason and may propose tool B with arguments.
- **Inspect the stop reason.** The application decides whether to take the tool branch.
- **Leave the tool loop.** The model may have finished or reached its token limit.
- **Check the arguments.** Validate the shape of the input proposed for B.
- **Run tool B.** Application code performs the operation.
- **Check the result.** Compare the output with the facts and rules of the domain.
- User request and available tools → Call the model: Prompt and tool descriptions.
- Call the model → Inspect the stop reason: Model response.
- Inspect the stop reason → Leave the tool loop: Other stop reason.
- Inspect the stop reason → Check the arguments: tool\_use.
- Check the arguments → Run tool B: Proceed with checked arguments.
- Run tool B → Check the result: Tool output.
- Check the result → Call the model: Supply the accepted result on the next call.

[7:27](https://www.youtube.com/watch?v=438fSpJ-FjE&t=447s) [7:37](https://www.youtube.com/watch?v=438fSpJ-FjE&t=457s)

03 [11:35 ↗](https://www.youtube.com/watch?v=438fSpJ-FjE&t=695s)

### Use Claude Code hooks when somebody else owns the loop

![Eight panels group hook events by session, prompts and turns, tool calls, subagents and tasks, context and memory, models, environment and user interaction. Orange highlights key events for screening prompts, checking tool calls and guarding completion.](https://ai.engineer/api/talk-essay-media/5288a087934ef23c8e25fb2e120a3da7ec48f22f1c8c7b0a50252924cee30b7e)

Hooks let you add checks without editing the agent loop. The orange events show where to screen a prompt, approve a tool call before it runs, inspect its result, and check whether the agent or a subagent should stop.

If you wrote the loop, you can insert validation directly. If you’re working inside **Claude Code**, hooks expose events where your own processing can run without editing the underlying loop. Coyle cautions that the available events change over time. The useful question is which event fires while you still have the information and opportunity to act.

- **`UserPromptSubmit`** gives you a chance to process the user’s request as it arrives.
- **`PreToolUse`** fires when a tool is about to run. This is where you can examine the proposed inputs.
- **`PostToolUse`** gives you a chance to examine what the tool returned.
- **Session and permission events** provide additional opportunities to respond when a session starts or ends, or when the application requests permission.

A hook settles the question of *when* to check. You still have to tell the handler what counts as a valid order, a customer or an acceptable result. That turns out to be the harder part.

[11:35](https://www.youtube.com/watch?v=438fSpJ-FjE&t=695s) [12:06](https://www.youtube.com/watch?v=438fSpJ-FjE&t=726s)

04 [13:27 ↗](https://www.youtube.com/watch?v=438fSpJ-FjE&t=807s)

### Is a hot dog a sandwich?

After an earlier talk in Chicago, a woman told Coyle about a barbecue. Her husband was going to cook hamburgers and hot dogs but had forgotten to buy the hot dog buns. His perfectly reasonable engineering fix was to put each hot dog between two slices of bread. Apparently, this came close to ending the marriage.

Try the same question at a sandwich shop. Order a beef sandwich and see how happy you would be if somebody handed you a hot dog. A definition broad enough to settle the philosophical argument might still be a terrible rule for fulfilling orders.

Coyle suggests building up from the language people actually agree to use. Each step adds something the next one needs.

1. **Agree on a glossary and taxonomy.** Name the concepts, organize them and record synonyms. Different teams can keep their preferred words if they agree on what those words refer to.
2. **Define the ontology.** Specify classes, attributes and relationships precisely enough that software can reason about them.
3. **Populate a knowledge graph.** Record the actual people, products, orders and other facts that instantiate those definitions.
4. **Enforce constraints.** Use the definitions and facts to check what the agent proposes or returns.

The sandwich question matters because the first decision propagates. If the organization treats two categories as interchangeable, an impeccably implemented check can accept a substitution the customer never wanted.

[13:27](https://www.youtube.com/watch?v=438fSpJ-FjE&t=807s) [13:57](https://www.youtube.com/watch?v=438fSpJ-FjE&t=837s)

05 [16:38 ↗](https://www.youtube.com/watch?v=438fSpJ-FjE&t=998s)

### Borrow established terms with OntoExplorer

![FOAF is selected in a ranked vocabulary list. The details explain its use for people and social connections, report 12 matching terms and show Person, Agent and Organization classes.](https://ai.engineer/api/talk-essay-media/75faa9ce7b2537fd1c811f9f7e9f7ca4799babc140828f9ac95dd1b9eb92a8c1)

Onto-Explorer ranks FOAF first, with 12 matches among the 16 terms shown. The yellow labels pair words from the app description with existing class names, matching “member” to foaf:Person and “organization” to foaf:Organization.

Writing down expertise may sound like a return to expert systems. Coyle worked on those systems and remembers how difficult they were to scale. His proposal here has a narrower scope. Your organization already has people who know the rules of its own processes. Ask an expert to describe them from the top down. Then work from the bottom up by reading customer questions. Which terms keep appearing that the expert’s vocabulary leaves out?

There’s also no prize for naming everything yourself. Coyle, a basketball player, calls his borrowing strategy the ontology pick and roll. Pick useful terms from established vocabularies, then get on with building your own model.

- **FOAF**, or Friend of a Friend, supplies terms for people and social networks.
- **Schema.org** covers common business concepts, including orders and customers.
- **SKOS** supplies ways to describe concepts and organize them in relation to one another.

Which of those vocabularies would help with your particular domain? Coyle built [**OntoExplorer**](https://www.codesupreme.ai/ontologies) to help with that search. Enter a description, supply documents or choose one of the sample domains. The tool suggests relevant existing ontologies. In the example, FOAF has 12 related terms, and SKOS also appears. Selecting an ontology brings up a description of its purpose and some associated terms on the right.

The count gives you somewhere to start looking. The description helps you decide whether the vocabulary’s intended meaning fits your use. You still need the people who know the business to settle that question.

One particularly useful vocabulary concerns **provenance**, or where something came from. It distinguishes an entity, the activity that generated it and the human or software agent involved. Those distinctions will matter when somebody asks why a particular piece of knowledge deserves to influence an agent’s decision.

[16:38](https://www.youtube.com/watch?v=438fSpJ-FjE&t=998s) [17:07](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1027s)

06 [20:34 ↗](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1234s)

### What can you infer from Anna ordering a mug?

![The orders property connects the Customer domain to the Product range. From Ana ordering a mug, a reasoner infers that Ana is a customer and a person, and the mug is a product.](https://ai.engineer/api/talk-essay-media/7217629c5595cc4140ead8dfba4efbb559c3599484bbb7813731558a722f5502)

From one fact, Ana orders a mug, RDFS infers three more. The domain of ex:orders makes Ana a Customer, its range makes the mug a Product, and the class hierarchy makes Ana a Person. SHACL handles validation.

Once the terms have names, give them relationships. Start with a familiar object-oriented idea. In Coyle’s example, an `EliteCustomer` is a kind of `Customer`, and a `Customer` is a kind of `Person`. If you learn that someone is an elite customer, you can include them in a query about people without separately entering all three classifications.

Now give the relationship `orders` a definition. In RDF Schema, or **RDFS**, declare its *domain* to be `Customer` and its *range* to be `Product`. These declarations tell a reasoner what it can infer about the entities on either side of the relationship.

Take the fact that Anna orders a mug. You can write it as a triple, `Anna orders Mug`, with a subject, a predicate and an object. The domain declaration lets the reasoner infer `Anna rdf:type Customer`. The range declaration gives it `Mug rdf:type Product`. The class hierarchy then gives it `Anna rdf:type Person`. Nothing in that chain establishes that Anna is an elite customer. The subclass implication runs in the other direction.

That distinction is easy to miss when building guardrails. Declaring a domain and range lets the reasoner derive types from the presence of `orders`. If you want to reject a record because it lacks required information, you need a validation check that asks for that information.

### Three more things a relationship can mean

The **Web Ontology Language**, or OWL, lets you specify further properties of a relationship. Each declaration supports a different inference.

- **Transitive.** Suppose the geographic containment relationship is transitive. Denver is in Colorado and Colorado is in the USA. The reasoner can conclude that Denver is in the USA.
- **Inverse.** Declare `orderedBy` the inverse of `orders`. From `Anna orders Mug`, derive `Mug orderedBy Anna`. Both statements describe the same purchase from different perspectives.
- **Functional.** A given subject can have at most one distinct value for the property. If two names appear as its values, OWL can infer that they refer to the same individual, an identity expressible with `owl:sameAs`. Two names alone need not trigger a validation error.

What follows from the original order, and what requires an extra declaration? The branches below separate those inferences. You can already ask who ordered the mug by querying for the subject of `orders`. The inverse declaration lets the reasoner derive the reversed statement using `orderedBy`. The class hierarchy extends what you know about Anna independently of that reversal.

There’s one more useful feature of the graph representation. The property `orders` can itself be the subject of statements. You can record who defined it, when they created it and what source they used. That gives you provenance for the definition on which these inferences depend. The history of an individual purchase is a separate fact to record.

### One asserted order, four inferred statements

**Anna orders Mug** Asserted — The original fact in the knowledge graph.

**Anna is a Customer** Inferred — The subject receives the domain type.

**Mug is a Product** Inferred — The object receives the range type.

**Mug orderedBy Anna** Inferred — The inverse relationship exchanges subject and object.

**Anna is a Person** Inferred — Every customer in this ontology is a person.

Each arrow names the declaration needed for the inference. The customer and product classifications follow independently. Only the inference that Anna is a person needs the intermediate customer classification.

Read the diagram as text
- **Anna orders Mug.** Asserted — The original fact in the knowledge graph.
- **Anna is a Customer.** Inferred — The subject receives the domain type.
- **Mug is a Product.** Inferred — The object receives the range type.
- **Mug orderedBy Anna.** Inferred — The inverse relationship exchanges subject and object.
- **Anna is a Person.** Inferred — Every customer in this ontology is a person.
- Anna orders Mug → Anna is a Customer: Domain of orders is Customer.
- Anna orders Mug → Mug is a Product: Range of orders is Product.
- Anna orders Mug → Mug orderedBy Anna: orderedBy is the inverse of orders.
- Anna is a Customer → Anna is a Person: Customer is a subclass of Person.

[20:34](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1234s) [21:04](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1264s)

07 [24:19 ↗](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1459s)

### Choose a check that can actually catch the error

Return to the tool loop. Suppose the model proposes a refund. One field must match a regular expression. You can catch a malformed value immediately. But even a perfect match tells you very little about the purchase. Which check should run depends on what you need to establish.

- **Pydantic checks the application input.** Put the required pattern on the refund field. A value outside that pattern produces a validation error the application can catch before calling the tool.
- **SHACL checks the shape of graph data.** Specify minimum and maximum counts for values of a property. A minimum of one can catch a missing value. A maximum of one can flag multiple values where the application expects only one.

The maximum-count example explains why the distinction between inference and validation matters. Faced with two names, an OWL reasoner using a functional property may conclude that both names identify the same entity. A SHACL shape can flag the presence of multiple distinct values in the graph under examination. Decide which behavior your application needs.

- **SPARQL queries the knowledge graph.** To check a claim about Anna’s purchase, ask whether the graph supports the relationship between Anna and the mug. What you can establish depends on the facts and inferences available to the query. A missing match may simply mean the graph lacks the information.
- **SWRL expresses logical rules.** When a decision depends on a combination of facts, a rule can state what follows when those conditions hold. The application can use that conclusion when deciding how to handle a proposed action.

For governance, Coyle points to **ODRL** for expressing policy and **PROV-O** for describing provenance. Together with the earlier distinctions among entities, activities and agents, provenance gives an engineer a way to investigate where the information behind a decision came from. The application still has to connect these checks to the appropriate point in the loop and decide what to do when a check fails.

Coyle closes with Sister Corita Kent’s advice, popularized by John Cage, to learn by making things. The hot dog is a good first exercise. Write down the definition, put a few orders through it and see what your rules would let the shop serve.

[10:47](https://www.youtube.com/watch?v=438fSpJ-FjE&t=647s) [11:05](https://www.youtube.com/watch?v=438fSpJ-FjE&t=665s)

### Resources

#### From the talk

- [OntoExplorer](https://www.codesupreme.ai/ontologies) Reference [18:34](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1114s)
	Enter a domain description, supply documents or choose a sample domain to discover existing ontologies and inspect their terminology.

#### Further reading

- [Ontology guardrail workshop notebooks](https://github.com/frankc/compass_ai) Repository
	Coyle’s Jupyter notebooks include starter exercises and complete solutions for building ontologies and experimenting with guardrail rules.
- [KnowledgeGraphs](https://github.com/frankc/KnowledgeGraphs) Repository
	Explore a collection of Turtle triples about language models and software alongside Java code for RDFS inference.

## 主辦方機器逐字稿

[0:13](https://www.youtube.com/watch?v=438fSpJ-FjE&t=13s) Uh, thank you, everybody. Uh, good to see you all. Happy to be here in, in San Francisco. Great hotbed of technology. You know what? You know, I thought-- Like last night, I was thinking about this conference and about how we're all here, and the focus is on AI, right? That's what we're all up to. And it was back in nineteen eighty-three, and I came here to San Francisco because an

[0:43](https://www.youtube.com/watch?v=438fSpJ-FjE&t=43s) exciting technology was just exploding, just like it is here. And the event that brought me there was the, uh, the West Coast Computer Faire. And the West Coast Computer Faire was this faire with tables, and the big thing was the chip. So it was the begin-- It was when Intel released its 8080 chip, Motorola put out the 6502,

[1:14](https://www.youtube.com/watch?v=438fSpJ-FjE&t=74s) and all the young hackers were putting their boards together, and that's where Steve Wozniak came with Steve Jobs, showing how they put the board into the Apple II, and a great flood of excitement was around that. And I'm seeing the same thing here now, except we're not focused on the chip, we're focused on what the chip has given us, AI and large language models. So that's what my talk is about.

[1:45](https://www.youtube.com/watch?v=438fSpJ-FjE&t=105s) So we are in a world where AI has given us what I call two lineages. On one side, you have agentic AI, and this goes back to the early days of AI. John McCarthy defined the term artificial intelligence. Marvin Minsky had something called The Society of Mind, and people were beginning to explore these ideas. On the other side was ontologies.

[2:15](https://www.youtube.com/watch?v=438fSpJ-FjE&t=135s) Now, ontologies is, is a term that scares a lot of people. It comes... It, it goes back to the early days of the Greeks, Aristotle, the, the theory of being, right? And there were some, uh, changes over time, how people thought about Quine, the value of a bound variable. But Gruber's definition, a formal specification of a shared conceptualization. And that's what we need now, given the fact

[2:45](https://www.youtube.com/watch?v=438fSpJ-FjE&t=165s) that we are in the world of a probabilistic AI. So what we're seeing now is a, is a new term that's arising, neurosymbolic AI. So neurosymbolic AI combines the large language model universe of agents with more formal logical systems, uh, related to ontologies. So one way to think of it is probabilistic

[3:15](https://www.youtube.com/watch?v=438fSpJ-FjE&t=195s) reasoning on the inside, logical constraints on the outside.

[3:23](https://www.youtube.com/watch?v=438fSpJ-FjE&t=203s) So

[3:27](https://www.youtube.com/watch?v=438fSpJ-FjE&t=207s) why do we need this?

[3:32](https://www.youtube.com/watch?v=438fSpJ-FjE&t=212s) Why do we need knowledge to clarify things when interacting with the large language models? Aren't these guys super intelligent? Ev- Everybody talking about AGI, super intelligence, gonna take over the world. Why are we concerned about it? These things are so smart. Why do they need-- Why do they need guardrails? Well, the bottom line is LLMs, as you know, don't store facts. It's not a database. LLMs have consumed

[4:02](https://www.youtube.com/watch?v=438fSpJ-FjE&t=242s) all this knowledge that's out there, the web, documents, books, websites. Everything is brought into its little universe. And it turns out that it-- You may-- Well, thinking, I'm not quite sure I wanna go down that, that, that road, but it lives in a multidimensional space, a latent space defined by the embeddings. Your embeddings are four thousand ninety-six numbers. What do these numbers represent? They represent points in space, and that's where the

[4:32](https://www.youtube.com/watch?v=438fSpJ-FjE&t=272s) LLM is trying to make its decisions, trying to figure out what you want, okay? It's not looking up facts. Hallucinations are not

[4:45](https://www.youtube.com/watch?v=438fSpJ-FjE&t=285s) a flaw, they're part of the system because they're probabilistic. We are not little fact machines. We dream of the future. We think about things that are outside the realm of where we are. And so this is what LLMs are doing, whether we like it or not. So but one way I like to think about it is LLMs are just brains in a box. Tokens

[5:15](https://www.youtube.com/watch?v=438fSpJ-FjE&t=315s) in, tokens out. That's who they are. That's what they are. So the question now arises: Why are people so freaked out about large language models? It's gonna take over the world. This little guy is gonna, gonna dominate us. Why are we now thinking that way?

[5:41](https://www.youtube.com/watch?v=438fSpJ-FjE&t=341s) The answer is

[5:44](https://www.youtube.com/watch?v=438fSpJ-FjE&t=344s) these little guys can loop. We all talk about loops and stuff. What, what does loop-- What does the loop bring to the table? What does it bring to the equation?

[5:56](https://www.youtube.com/watch?v=438fSpJ-FjE&t=356s) Let's go back a few years. The early days of programming languages, people were having great battles. My programming language, COBOL, is the best programming language for data. No, Fortran is the best language for science. Lisp, oh, Lisp, the parentheses language of John McCarthy. This is the language for AI. Which is best? Two guys, Böhm and Jacopini,

[6:27](https://www.youtube.com/watch?v=438fSpJ-FjE&t=387s) did a proof. They said any language that has sequence, do this, do that, do that, conditionals, if then, and loops

[6:39](https://www.youtube.com/watch?v=438fSpJ-FjE&t=399s) are Turing-computable, meaning they are capable of computing anything that is possible that can be computed. So what we have done with these LLMs is we've given them the power to control loops, and that's why, since they can do anything that can be computed, people are a little concerned because you've got people using them, which, uh, which is the issue. But if you think about the loop as the paradigm, you have

[7:08](https://www.youtube.com/watch?v=438fSpJ-FjE&t=428s) Boris Cherny saying, "My job is to write loops," and Peter Steinberger of, uh, you know, the OpenClaw, "Design loops that prompt your agents." So I wanted to drill down a little bit on this concept, just to give you a context for where we're gonna go.

[7:27](https://www.youtube.com/watch?v=438fSpJ-FjE&t=447s) Behind the scenes, what does the loop look like? I'm gonna show you what a loop really looks like inside.

[7:37](https://www.youtube.com/watch?v=438fSpJ-FjE&t=457s) So if you think about it, there's our brain in the box sitting there on a table surrounded by these little characters. That's our Python code. That's the code that does things. And what's the job of this little guy on the left? His job is to take your prompt, turn it into tokens, and feed it into the brain in the box. Now, in addition to feeding in your prompt to the brain in the box, what's also being fed in is the fact that tools are

[8:07](https://www.youtube.com/watch?v=438fSpJ-FjE&t=487s) available. So we say, "Hey, LLM, here's what the user wants. Here are the tools I have available. What should I do?" Because these little guys don't have any clue what the user is asking. They're just turning it into tokens, feeding it in. LLM says, "Okay, here's what you want to do. You've given me ten tools. Use tool B, and here are the parameters that I want you to use. I can't do anything. I'm just the brain in the box, but you guys can."

[8:38](https://www.youtube.com/watch?v=438fSpJ-FjE&t=518s) So it passes that information, then they go off, they, they run the code, come back and say, "Here's the result." Feed it back into the LLM, who takes that result and turns it into a very nice, nicely worded, "Oh, you're such a nice person. You're such a genius. Uh, here's the, uh, here's your answer." Okay? So this is really how things work. So how does this help us with control and organization?

[9:09](https://www.youtube.com/watch?v=438fSpJ-FjE&t=549s) Think of the agent loop as a data flow.

[9:14](https://www.youtube.com/watch?v=438fSpJ-FjE&t=554s) Just take that

[9:17](https://www.youtube.com/watch?v=438fSpJ-FjE&t=557s) structure of a while loop, and if you split it out, you come, you come to what historically has been a very effective way to model systems, a data flow diagram. Been around since the '60s. But if you think of the loop as a data flow, then you now have the opportunity to put your guardrails between the steps of the loop, and that's where you can control

[9:47](https://www.youtube.com/watch?v=438fSpJ-FjE&t=587s) what may be happening with the LLM. Okay? So that's your guardrail opportunity. So if you look at a little code, here's just a while loop that calls, uh, that calls an LLM. It's a little, uh, a... what you'd be, be doing when you have an API. So you're basically making a call. You're passing the, the user's request in. Response comes out. And, and the way the LLMs work, when they stop, they tell you

[10:17](https://www.youtube.com/watch?v=438fSpJ-FjE&t=617s) why they stopped. So there's a stop reason. Com-- A number of stop reasons, and this is a very, uh, very foundational example. But there are a number of reasons why the LLM stops. One is, I've done what you want to-- what you asked me to do, or, you know, you've run out of tokens, so I'm stopping because I'm... you're not paying for more. Okay? Or you asked me to run a tool, and here's what you should do.

[10:47](https://www.youtube.com/watch?v=438fSpJ-FjE&t=647s) So there are a number of reasons why it stops. So you look at the reason, and you say, "Okay, if the stop is not equal to tool_use, something else I can get out of here. But if it is, then, okay, go make the tool call. Go make the tool call." So

[11:05](https://www.youtube.com/watch?v=438fSpJ-FjE&t=665s) it-- You can make the tool call, and then this gives you an opportunity to check. You can check, you validate the shape of the input going into the tool, and then when the tool does its work, you can examine the output and see if it matches the semantics of what you're doing and validate the result. And so there are some, some, uh, some tools I'm gonna show you about, SPARQL and SHACL and so forth, that can help you do this. Now, what's interesting is this has not been lost on the major frontier

[11:35](https://www.youtube.com/watch?v=438fSpJ-FjE&t=695s) models who give us a very significant feature called hooks. So hooks, think of the hook as the guardrail opportunity. So Claude and Claude ch... you know, Claude ch... Anthropic changes these over, over time, so you have to be careful. But right now, it, it, it's, it's a very interesting model. They launch events when you do any one of these things.

[12:06](https://www.youtube.com/watch?v=438fSpJ-FjE&t=726s) So there are session events. The session starts, the session ends. But over, when you're making prompts, UserPromptSubmit, you are be-- you can set up a hook so you're notified the user is submitting their prompt. Okay, opportunity to do some processing. There's a permission request. So all these things are available to you now without having to insert stuff into the code itself.

[12:36](https://www.youtube.com/watch?v=438fSpJ-FjE&t=756s) You can just define hooks. Um, af- so there's PreToolUse. Every time a tool is getting ready to call, a pre-tool event is fired, and you can catch that event and you can do something with it. PostToolUse, you can grab that event and do something with it. So just be aware of the, uh, the fact that these services are available

[13:07](https://www.youtube.com/watch?v=438fSpJ-FjE&t=787s) with, with Claude and with a number of the other, the other models.

[13:14](https://www.youtube.com/watch?v=438fSpJ-FjE&t=794s) Okay. So that's, that's part A of, of this talk, just kind of set things up, what the LLM is and how it works. Onto ontologies.

[13:27](https://www.youtube.com/watch?v=438fSpJ-FjE&t=807s) Okay. Ontologies is the big word. Aristotle, "All men by nature desire to know. What is the nature of being?" Okay, these are pretty heavy-duty philosophical questions, but I wanted to take a second here, and I want you guys to answer a very important ontological question that will set the stage for anything you wanna do with ontologies.

[13:57](https://www.youtube.com/watch?v=438fSpJ-FjE&t=837s) So put on your, your philosopher hat, and I'd like you to think about the answer to this question.

[14:07](https://www.youtube.com/watch?v=438fSpJ-FjE&t=847s) Is a hot dog a sandwich? Okay? Now, I gave this talk in Chicago. I, I gave part of it in Chicago. And after the talk, a, a woman came up to me and said, "You know, I was having a barbecue last weekend, and I, my husband was in charge of the barbecue, and he was gonna cook hamburgers and hot dogs. And when I got out there, I noticed that he forgot to buy the hot dog buns. And I said to him, 'Honey, there are

[14:37](https://www.youtube.com/watch?v=438fSpJ-FjE&t=877s) no hot dog buns here.' And he said, 'Don't worry. We'll just put the hot dog between two slices of bread and that'll be fine.'" And that was almost the end of their marriage, discussing what defines a hot dog. Okay? So the reason this is, this is significant is because when you're trying to build an ontology or knowledge base, get the definitions in place and have everybody agree on the definitions. 'Cause does anybody think hot

[15:07](https://www.youtube.com/watch?v=438fSpJ-FjE&t=907s) dog is a sandwich? How about not a sandwich? I mean, if you go into a sandwich shop and order a ham s- and order a beef sandwich, you're not gonna... If the g- a guy gives you a hot dog, or if you go in a hotdog stand and they're gonna give you a sandwich, you're gonna be upset. Okay. So I've created... I haven't created it, but I thought about approaching the, the problem with a ladder, sort of a hierarchy. At the bottom is technology, so, uh, taxonomy. So is a hot dog a

[15:37](https://www.youtube.com/watch?v=438fSpJ-FjE&t=937s) sandwich? Agree on your glossary. What is your... What are the terms that your organization uses for something? A lot of times there are different terms. Okay, that's fine. Define, define the synonyms. Okay? So once you have your techno- y- your taxonomy, then we're gonna move to the ontology, which is where we're gonna define classes and attributes that enables reasoning. Then from there, you can build a knowledge graph of the

[16:07](https://www.youtube.com/watch?v=438fSpJ-FjE&t=967s) actual facts, the actual details of your domain. And once that's done, you can think about adding guardrails, f- enforcing constraints and rules. So how do you go about jump-starting this process? Which is one of the problems that I'm kind of working on, 'cause a lot of people have a hard time getting started with this whole process. What I want you to be aware of is that there are a number of existing ontologies out there.

[16:38](https://www.youtube.com/watch?v=438fSpJ-FjE&t=998s) Schema.org, FOAF for Friend of a Friend. So, so the idea is take advantage of what h- is out there, what has been developed over time, and use, use that, use those terms. Um, and in a way, this m- this, this models expert systems. This may be, this is a way... You know, expert systems, I was involved in expert systems early on. And, uh, they kind of faded away because they didn't scale. But we're not having to

[17:07](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1027s) scale the expertise. The expertise is you in your organization defining the, defining the rules that are gonna be used for your processes, okay? And you can get it from, uh, top-down, get an expert to come up with the, the details, or you can do bottom-up. Look at what are your, what are your customers asking you? What are the terms they're using? That should be in, in your ontology.

[17:34](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1054s) So I like kind of crazy analogies. So I've created this. I used to play a lot of basketball. I call it the ontology pick and roll. Like any basketball players in here? Anybody? So you know the pick and roll. Somebody picks and then you roll. So the idea is you pick from, you pick from established terms and you roll to the hoop and get a slam dunk. The analogy is not perfect, but it's... Hopefully y- you'll, uh, it'll, it'll help you.

[18:04](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1084s) So, um, start by borrowing terms from existing ontologies. There's something called FOAF, Friend of a Friend, and it was modeled to es- to, uh, represent knowledge in social networks. Schema.org has a lot of stuff. Def- they define orders, customers, all the kind of standard stuff. And there's something called SKOS, which has, uh, conceptual, how to define concepts and arrange them. So take advantage

[18:34](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1114s) of this. So I recently put this little program together, which is available. You can go there now, OntoExplorer, on my, uh, website, Code Supreme AI, which is actually an homage to John Coltrane, who wrote, uh, Love Supreme. I don't know if you know any of you jazz people out there, but, uh, but this, this little program lets you, uh, lets you enter a description of your

[19:04](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1144s) domain, and also has a couple of sample domains that you can, uh, you can select, and it'll put some information up there. And then, uh, what you'll get is this little screen, and you can scroll down, and it'll give you the relevant existing ontologies that pertain to the description that you put in that text box. You can put documents in there, too. Just give you an idea of, of sources of naming, 'cause that is often the difficult part,

[19:34](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1174s) attaching the, the, the key names to your ontology. So you can see how in this little example, uh, looks like FOAF is-- had 12 terms that are, are related, and SKOS. And, and you can... I, I, I find it useful, or people find it useful 'cause you can scroll down, and when you hit each of these ontologies, it gives you a little description on the right, what they're, what they're designed to do and what some of the terms are that, you know, that are associated with it.

[20:04](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1204s) So here's another one. There's one for provenance, which is a big deal, uh, where things came from. And it has three core ideas, which are, the, have that, how in provenance you have entities, and you have activities that generate the entities, and then you have agents, either human or computer-based, that will-- that validate that. So that can be quite useful. So that's your taxonomy. What about the ontology part? The ontology part

[20:34](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1234s) means take these terms and define hierarchies. Hierarchies are huge. Human, human beings, we love hierarchies. We're always establishing hierarchies. Companies have hierarchies. Uh, services have hierarchies. So a person, customer... This is-- Think, just think object-oriented. This is object-oriented kind of stuff with hierarchies, subclasses. So a customer is a kind of person, and an elite customer is a kind of customer, and also a kind of

[21:04](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1264s) person. So

[21:08](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1268s) these are some of the things. And then you def- then you define your properties. So there are some tools available. There's something called RDFS. So let's say, uh, somebody-- You're trying to define the relationship between a customer and a product. So a customer orders a product. So you define this relationship, orders. Then with RDFS, you can say, "And whenever I see an order, I can infer that the crea- that the entity on the left side is a

[21:37](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1297s) customer, and the entity on the right side is a product." With this RDFS, the domain is customer, the range is gonna be a product. And now you're inferencing. You're creating new sets of, of triples, which is what the basis of, uh, you know, the knowledge graph is. And this now gives you additional information that lets you then establish queries about that.

[22:06](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1326s) With a technology called OWL, the, the, uh, the Web Ontology Language, with your properties, you can say, "This is a transitive property," which means if, uh,

[22:19](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1339s) if the, uh, if Colorado is in the USA and Denver is in Colorado, then I can infer that Denver is in the USA. The property transfers down. You can set up inverse properties. So often we define our relations in, in one way, like Anna, uh, orders a mug. But then you can specify, if you flip it, then the property changes to ordered by, and this lets you have established queries. Who's everyone, uh,

[22:50](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1370s) who ordered my, uh, w- where ordered by... You know, you can, you can change your phrasing. You- 'Cause your facts, uh, flip both ways. Then you can have functional properties, which means there's really only one, and if you have two terms, then owl:sameAs will merge them together, and two names will refer to one entity. And there are a number of things like that that you can do. Now, what's, what's interesting to me about this is that, that a lot of people don't

[23:20](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1400s) realize, is that the properties, if you go back to, you know, the entity-relationship diagrams of, of the, uh, of the relational database world, basically the relation just connected two things. In knowledge graphs, the relation or the relation is itself an entity which can have its own properties. So if I define a property called orders, then I can attach to that the creator. When was this

[23:50](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1430s) created? What's the source of this information? You can get provenance for all your relations in there. So this is a feature that you get when you set things up in this, in this, uh, in this format. And then the, uh, the next part is, is the knowledge graph, which is the facts that are in the system. Okay. So I just want to go over the tools real quickly. So these are some of the

[24:19](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1459s) supporting tools that are available. Pydantic, that can help you if the, the data is well-formed. SHACL, does the, the data fit the shape? SPARQL helps you ask, is the claim true? SWRL allows you to put rules in there, allowing defining the policy. So I've got a couple of slides, a little more detail, but basically, these are some of the guardrails that you can put in. So Pydantic will catch-- will let you catch validation errors. You say,

[24:50](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1490s) my, uh, my refund must have a field that is defined by a regular expression. So if the LLM gives you something that doesn't match, you can catch that. SHACL is a guardrail of the shape of your JSON, can check the shape, have min counts, max counts. These enforce your, enforce your fields. SPARQL is the query language for these, these relationships, and you can f-frame questions, ask about, ask

[25:19](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1519s) about the knowledge base. And then you can have rules, logical rules set up, this rule language. So all these things surround the ontology. So take advantage of this, uh, universe of, of terms. Okay. About running out of time, but what about policy and governance? There are other tools. Take a look at ODRL. Take a look at PROV-O for provenance. Do a search.

[25:50](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1550s) You'll get it all. So I'm gonna conclude here with my teaching philosophy, carry it forth. "Nothing i-- nothing is a mistake. There's no win and no fail, only make." This comes from Sister Corita Kent, was made popular by John Cage, avant-garde musician. So if you want the OntoExplorer and my site, there you go. Okay. Thanks a lot. Go forth, and when you have a hotdog, think ontology.
