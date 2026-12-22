---
title: "12-Factor Agents: Patterns of reliable LLM applications"
description: Dex Horthy 把 agent 化約成結構化輸出、確定性執行、明確狀態與受控迴圈，並指出少量模型判斷在哪裡勝過放任的 agent
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/8kMaTybvDUw-12-factor-agents
published: 2025-07-04
tags:
  - ai-agent
  - agent-framework
---

> [影片](https://www.youtube.com/watch?v=8kMaTybvDUw)，上架日以台灣時間計。場次：AI Engineer World's Fair 2025（2025-06-03 至 2025-06-05）。AI Engineer 官方閱讀頁由 defuddle 轉存，導言、第 04 節與 Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://assets.ai.engineer/sites/aiecode2025/knowledge-corpus/objects/sha256/7e/7e3975337d9db4cce6a0dea30a1ac94062c5a806be4ccfa4e407936c33b2252a.json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Dex Horthy reduces an agent to structured model output, deterministic execution, explicit state, and a controlled loop—then shows where small doses of model judgment outperform a free-running agent.

![](https://i.ytimg.com/vi/8kMaTybvDUw/hqdefault.jpg)

## Slide chapters

77 slide and demo groups · Timestamps are approximate.

![Title slide reading Building Agents in 2025, with a speaker inset.](https://assets.ai.engineer/sites/aiecode2025/sha256/30d3726b32e3b7b77f95e750fddce7e709b21ffffc7f91f91541b49f83a4d67c.webp)

Building Agents in 2025 0:16 The speaker opens by asking the audience how many agents they have built.

![Seven steps in an agent-building journey, from initial design to reverse-engineering a framework and starting over.](https://assets.ai.engineer/sites/aiecode2025/sha256/b52a83dd30d0bd4dc02377216d0e4548c9cfcfd5944dfc86a1a1e5dba819d70e.webp)

The Agent Journey 0:46 A framework gets the speaker’s agent to 70–80% quality, but improving it means digging through the framework to understand its prompts and tools. He eventually starts over from scratch.

![The eighth step says the problem may not be a good fit for agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/32a0b9dceeace927cf2eec524de59207ae3eb385e4f4f44582cd4ee9599795ed.webp)

The Agent Journey: Step 8 1:02 After two hours specifying build steps for a DevOps agent, the speaker realized he could have written a bash script in about 90 seconds.

![A dark slide says the speaker and many audience members have been on this journey.](https://assets.ai.engineer/sites/aiecode2025/sha256/d47d749346eb072ddef92b00869c8bd2fab8c828f3f263cb16f4914faa468b02.webp)

A Shared Journey 1:34 After spending two hours detailing build steps, the speaker realized he could have written a bash script in about 90 seconds. He sees similar agent journeys in the audience.

![Four principles for applying modular agent concepts to existing code.](https://assets.ai.engineer/sites/aiecode2025/sha256/4ddfac8c570a4e4cd4b13c0828fbb467163276852e37a4697cc774a8a0317437.webp)

Principles of Reliable LLM Applications 2:08 The speaker found teams applying small, modular concepts to existing code instead of rewriting from scratch. He argues that an AI background is not required.

![Introduction to the Twelve-Factor App alongside its twelve factors.](https://assets.ai.engineer/sites/aiecode2025/sha256/8ba8f9512d8678d5a8dc6d5181197c942db6a185ab6c3fbbadc5d383c3d38e41.webp)

The Twelve-Factor App 2:22 The Twelve-Factor App lists practices for applications that run in the cloud. The speaker uses it as a model for naming patterns he has seen in AI agents.

![Project README introducing principles for reliable LLM applications, with a QR code.](https://assets.ai.engineer/sites/aiecode2025/sha256/a8c610a33b558de5f751a92e8800f5b736ceec5e9f3c12d34208e462d9f75d0b.webp)

12-Factor Agents 2:39 Inspired by 12 Factor Apps, the speaker collected twelve principles for building reliable LLM applications from his experience in the field. The public GitHub repository invites readers to help refine them.

![Two public posts reacting to an earlier discussion.](https://assets.ai.engineer/sites/aiecode2025/sha256/dfb3740f208102a91f5b6794e5eacd38ca2363419de222775fcc15cbc19d4a60.webp)

Social-Media Exchange 2:51 Ted Nyman calls the response validating; dex replies that he said what everyone was thinking. The speaker leaves the exchange without comment.

![Chart comparing GitHub star growth for 12-factor-agents and Model Context Protocol.](https://assets.ai.engineer/sites/aiecode2025/sha256/08e516675e0b290f9b5e327cf3aa79c9997bcbbe554d328e5fbada46d6d39c63.webp)

GitHub star growth 2:55 12-factor-agents reached roughly 4,000 stars in a month or two. The chart compares its rapid rise with the Model Context Protocol repository’s slower climb over six months.

![Slide asks how to improve frameworks, especially for builders who want speed and deep control.](https://assets.ai.engineer/sites/aiecode2025/sha256/4e2811677b0b98f87e1de9c14fe30244a5536c7cc7f3d7da761a7b8e70f2c127.webp)

Disclaimers 3:16 The speaker frames the talk as a wish list for improving frameworks for builders who need reliability, speed, and deep control.

![Slide asks the audience to question assumptions about agents, understand them from scratch, and build them with sound engineering practices.](https://assets.ai.engineer/sites/aiecode2025/sha256/9b6ea2491a233b4b0a65f554c20001fbe45418c90f57277f3b82928bf21fc87e.webp)

I want you to… 3:24 Rethink agents from first principles, then apply software engineering practices to build reliable agents.

![The speaker will mix up the order, move quickly, and provide QR codes at the end.](https://assets.ai.engineer/sites/aiecode2025/sha256/55ace3f7318661535360e3a0f16c58dab426a0a2879cc7f7edd00354412620d7.webp)

Talk order and pacing 3:41 The talk bundles some of the twelve factors and moves quickly. A QR code at the end lets viewers explore them later.

![Factor 1 is natural language to tool calls.](https://assets.ai.engineer/sites/aiecode2025/sha256/eec17acd9143269dcd63d4b4cdd253ee56adf54bd5193f631328311cd66ed72a.webp)

Factor 1: Natural language to tool calls 3:44 The first factor isolates one ability of an LLM. It can turn a sentence into structured JSON that describes a tool call, leaving the application to decide what happens next.

![An example request asks for a payment link for a meetup sponsorship.](https://assets.ai.engineer/sites/aiecode2025/sha256/3a0686bcd90e116fe92b8d8a2e1a3e2a786248a889529018066cc8f585aa0b7e.webp)

Payment link example 3:51 A single sentence gives the model an action, a recipient, an amount and a purpose. The task is to turn the request for a $750 payment link for Terri’s February meetup sponsorship into JSON.

![The slide says what happens to the JSON is covered by other factors.](https://assets.ai.engineer/sites/aiecode2025/sha256/374899a807e3ee340a37d03389f653e64bf297a8fb5eebbba67d7146ec544c24.webp)

JSON and other factors 3:56 Factor 1 ends when the model produces JSON. Developers can use that step in an existing application and decide separately how to act on the output. The remaining factors cover those decisions.

![Title slide reading “Tool Use” Considered Harmful.](https://assets.ai.engineer/sites/aiecode2025/sha256/c308803be44a1d152e85a24f50c08101ac28095923c53bd4081b54043d7e78c3.webp)

“Tool Use” Considered Harmful 4:38 The quotation marks matter. The speaker welcomes giving agents access to the world. He argues that the term “Tool Use” makes it sound as though the model acts on its own, obscuring the application code that performs the action.

![An LLM outputs JSON, deterministic code acts on it, and results may be fed back to the LLM.](https://assets.ai.engineer/sites/aiecode2025/sha256/8cce4726261e82fbb608133a3bfd94b6b5a78c772554021bc5b15dc13b091bc5.webp)

Tool Use 4:41 The LLM outputs JSON describing an action. Deterministic code carries it out. The application can then send the result back to the model, but that feedback step is optional.

![Code defines Issue, CreateIssue, and SearchIssues structures and their fields.](https://assets.ai.engineer/sites/aiecode2025/sha256/1c449116202debf7860991583a6533b937ccb852c55e7f8f560d7bb0dade9f8c.webp)

Issue Structures 4:49 The intent field tells the application which operation the model requested. CreateIssue carries an Issue with a title, description, team and assignee IDs. SearchIssues carries a query and a separate description of what to look for.

![Conditional code handles a payment-link intent, a wait intent, and an unknown intent.](https://assets.ai.engineer/sites/aiecode2025/sha256/7dbc638f17ce2d75959bf0a5c11899cf1e06443efcfe5e47d2aaf5bc9bbb115d.webp)

Handling Tool Intents 4:56 The application branches on nextStep.intent. A payment-link request passes the model’s parameters to Stripe and returns. The wait and unknown-intent branches contain only comments, leaving their behavior up to the developer.

![Slide states that there is nothing special about tools: they are JSON plus code.](https://assets.ai.engineer/sites/aiecode2025/sha256/388618ff0bad4c685dfbcba3dd126e7d4dd2e585a5038bc9182bc227c99d6527.webp)

Tools Are JSON and Code 5:00 The LLM emits JSON describing an action. Ordinary code takes that JSON, runs the action, and can feed the result back to the model.

![Section slide titled “Factor 8: Own your control flow.”](https://assets.ai.engineer/sites/aiecode2025/sha256/c108732ad7423f4075a054d1a613b9d34db4b68c740fde8f305a9bddd0492e7a.webp)

Factor 8: Own your control flow 5:04 Factor 8 shifts from how a tool runs to who decides what happens next. The speaker starts with the control flow developers already write in ordinary code.

![A directed graph connects if, else and while statements, with a loop on while.](https://assets.ai.engineer/sites/aiecode2025/sha256/9b405402a60e78428c0754765be930354cfae486426fb0dde9e49096def77fcc.webp)

60 years ago: Software is a directed graph 5:13 An if statement already gives you a directed graph. One arrow leads to else, another to while, and the arrow back to while shows how execution can repeat.

![An event or scheduled trigger starts a branching workflow with a loop and three endpoints.](https://assets.ai.engineer/sites/aiecode2025/sha256/ab4f2cf0c08d46a6a1a6e30f1cd73f5ccf277d3fe665f4c2c2513c8f6cf01a45.webp)

20 years ago: DAG orchestrators 5:21 An event or cron schedule starts a workflow with predefined branches and three possible endpoints. The speaker credits orchestrators like Airflow and Prefect with providing reliability guarantees by breaking work into discrete steps.

![A dashed path leads from an LLM through several nodes to a goal.](https://assets.ai.engineer/sites/aiecode2025/sha256/04df8af03ecf63e803b15525d4f947735d86973189958715a8b53d3eb9e0d3d5.webp)

The promise of agents 5:40 The promise is that you can give the LLM a goal and let it choose each step along the way. The dashed route passes through some of the available steps and skips others, leaving the developer free to specify the goal without wiring up every branch.

![Pseudocode repeatedly asks an LLM for the next step, executes it, and appends the result until the LLM returns a final answer.](https://assets.ai.engineer/sites/aiecode2025/sha256/2ed86b8a87ceab7cecfddaf8cb4438d2479eb689bacd97d304a534a000760d8b.webp)

Agent control loop 5:43 The loop starts with an event and asks the LLM what to do next. It records the proposed step, executes it, and adds the result to the context for the next call. If the model signals completion, the loop returns its final answer.

![An event enters a loop that chooses API, pipeline or database steps, incorporates results and produces a final answer.](https://assets.ai.engineer/sites/aiecode2025/sha256/0ba4785b27004f60211b9ea2d0ba3bbae4fe71c53b1aab854cef8d7cff41b7b0.webp)

Agent loop 6:14 In this example, the agent calls an API, starts a pipeline, then updates a database. Each result joins the running history the LLM sees before choosing its next action or returning a final answer.

![Slide stating that the approach does not really work.](https://assets.ai.engineer/sites/aiecode2025/sha256/d4c8bdbb04c0aece0ad7c1711fc2eee270a3db5534d93e252b4e84c9296b19f8.webp)

Turns out this doesn’t really work 6:22 The speaker says the simple agent loop becomes unreliable on longer workflows, largely because the context keeps growing. He argues that limiting how many tokens the model sees produces more reliable results.

![Slide identifying long context windows as the main issue.](https://assets.ai.engineer/sites/aiecode2025/sha256/c3c2e301b2d06824fa83263d0d1bd12acbccc3874c2a374fb38aebc03f613e02.webp)

Mostly: Long Context windows 6:28 A simple agent loop can handle a few steps, but the speaker says it becomes less reliable on longer workflows. He identifies the growing context window as the main reason.

![Slide claims that small, focused prompts and context yield better results even as context windows grow.](https://assets.ai.engineer/sites/aiecode2025/sha256/f2de81596a3b423e722cbf5d7a33b4b5114b132827b49bb2aa13e93fecf818e1.webp)

Focused prompts and context 6:41 Gemini can return an answer when you give it two million tokens. The speaker argues that even as context windows grow, keeping the prompt small and limiting the context will always produce more reliable results.

![Diagram shows a prompt determining the next step, a switch statement executing actions, accumulated context, and a loop leading to a final answer.](https://assets.ai.engineer/sites/aiecode2025/sha256/a4ffdd47a6475629c345211910227232ea29016aaff2a4c5e61685204660a4c7.webp)

Agent control loop 6:55 The prompt guides the model’s choice of next step. A switch statement routes its JSON to code that calls an API, starts a pipeline or updates a database. The result joins the context for another pass, or the agent can return a final answer.

![Slide lists break, switch, summarize, and judge as control-flow options.](https://assets.ai.engineer/sites/aiecode2025/sha256/a72ab91163f33af507caceda8cb4069720ffaa10b3ccad2061a21db9f3a09efb.webp)

Owning control flow 7:13 When you write the agent loop yourself, you decide when to stop or switch branches. You can also summarize the accumulated context or ask an LLM to judge the result before continuing.

![Slide calls for unifying execution and business state and launching, pausing, and resuming through simple APIs.](https://assets.ai.engineer/sites/aiecode2025/sha256/ae22646c6c4662131d81a63e85c815e0de259c14bdced13efed5638102f3d1ca.webp)

Unify execution and business state 7:20 Factors 5 and 6 pair the agent’s position in a workflow with its messages and pending approvals. The speaker recommends managing both together and exposing simple APIs to launch, pause and resume a run.

![Execution state includes the current step, next step, waiting status, and retry configuration.](https://assets.ai.engineer/sites/aiecode2025/sha256/6aff65b3b1ca8538d28e63d4d73d1d6a36f10d838255dd0e0a3d2ef2298eb656.webp)

Execution state 7:23 Execution state tells the workflow orchestrator where the agent is, which step comes next, whether it’s waiting and how to handle retries.

![Business state records the agent workflow so far, including messages, tool calls, and results.](https://assets.ai.engineer/sites/aiecode2025/sha256/0d16e61c9e0d03b607c8ea81b4a2d3c86ecf728604ccf49cd44fcae8f336b7c3.webp)

Business state 7:30 Business state records what’s happened in the workflow so far, including messages, tool calls and their results. It also tracks what the user sees and which actions still need approval.

![Slide listing launch, pause, and resume.](https://assets.ai.engineer/sites/aiecode2025/sha256/9e1678fb44559154e376cb296bc6ff423f1be5cf36bd60f13964a329e6e7c34b.webp)

Launch, pause, resume 7:36 The speaker proposes putting the agent behind a REST API or an MCP server so an application can launch a run, pause it while waiting for approval and resume it afterward.

![Diagram shows an agent launching, determining the next step, saving context for a long-running tool, and resuming with the result through a webhook.](https://assets.ai.engineer/sites/aiecode2025/sha256/0ca07eb11ed51797fd7bcfd731ce702ec690cc73ecf2c6ea283560382c566177.webp)

Launching and resuming an agent workflow 8:06 When a tool launches a long-running workflow, the agent saves its context in a database and pauses. A webhook returns the state ID and result. The agent reloads the context, appends the result and asks the LLM what to do next.

![Slide says building great agents requires flexibility and creativity, and advises: Don’t box yourself in.](https://assets.ai.engineer/sites/aiecode2025/sha256/1c4a995aec90c1b63f2821a0ac66dd1b6970b6fee57be2a0156d9f457914a753.webp)

Building great agents 8:27 The pause-and-resume example shows why the speaker wants developers to control the agent’s inner loop. They can decide when to interrupt a run, what context to save and how to bring a result back into the prompt.

![Slide introduces Factor 2: Own your prompts.](https://assets.ai.engineer/sites/aiecode2025/sha256/4911a176f25a8788f1fa01f2317aa6cddcf54f9a87b912ace6bc47814a0bcb0b.webp)

Factor 2: Own your prompts 8:34 Factor 2 shifts from controlling the agent’s execution to controlling the prompt it sends to the model. The speaker starts with why a framework-generated prompt can be an appealing starting point.

![Example code defines an agent and task, then runs the task; the slide labels the abstraction a black box.](https://assets.ai.engineer/sites/aiecode2025/sha256/867a7a522169dcd19c9411b727db14ef5885b52f47454602b2cd954388087bd4.webp)

Agent abstraction as a black box 8:39 The developer supplies a role, goal, personality, tools and task, then calls agent.run(task). The framework hides the prompt it builds. The speaker argues that improving quality beyond a certain point may require writing every token by hand.

![Slide states that LLMs are pure functions: tokens in, tokens out.](https://assets.ai.engineer/sites/aiecode2025/sha256/db1e9a81865209d9cf2cab11b42d607aa5ecd195dd3e4545e9f8baf8a8d2136e.webp)

LLMs are pure functions 9:17 The speaker models an LLM call as tokens in, tokens out. If you’re keeping the model fixed, the way to improve the answers your agent gets is to scrutinize the tokens you send it.

![Slide says the speaker does not know what is better but knows the audience wants to try everything.](https://assets.ai.engineer/sites/aiecode2025/sha256/b6b5bf6877eb40449cd6a609a43be33f8aceb336d5a831d428dfed3aa01b4685.webp)

Try everything 9:18 The speaker doesn’t know which prompt will work best for your agent. Controlling the prompt lets you vary more of its details, evaluate the results and find what works for your task.

![A single user message contains a deployment request, a tag-listing action, its result, and a request for the next step.](https://assets.ai.engineer/sites/aiecode2025/sha256/3c1915602c034af45bd84380479db10e8563b2818eb2e3d7255b2874ab2de58a.webp)

Agentic trace in a single user message 9:37 One user message gives the model the whole sequence so far. A Slack user asks to deploy the backend, the agent lists Git tags, and the tool returns three versions. The message ends by asking the model to choose the next step.

![A JSON-style trace and a tagged trace are compared at 87 and 57 tokens respectively.](https://assets.ai.engineer/sites/aiecode2025/sha256/c3615e615da4364525bd9ddce5cccca866f20f9355622acb2db4a5c408306393.webp)

Comparing context formats 9:57 The same arithmetic request and multiply call take 87 tokens (336 characters) as JSON and 57 tokens (182 characters) with tags. Changing how both the user input and tool call are formatted saves 30 tokens in this example.

![A slide lists prompt, memory, RAG, and agentic history under context engineering.](https://assets.ai.engineer/sites/aiecode2025/sha256/82a64e6f3db05cb93bfe4a4f5aa84138215e15dee529cdebf582032e255f6597.webp)

Everything is context engineering 10:17 Prompts, memory, RAG and agent history all shape which tokens reach the model. The engineering challenge is choosing the information the model needs to solve the user’s problem.

![Overlapping regions show prompt engineering, RAG, state and history, memory, and structured outputs in relation to context engineering.](https://assets.ai.engineer/sites/aiecode2025/sha256/3e481005deacbb3eb8aebff48d321e2458c2012644f1eb111f2fbc41a04d954a.webp)

Context engineering diagram 10:20 Prompt engineering, RAG, memory and state or history overlap inside context engineering. Structured outputs straddle the boundary, overlapping with prompt engineering while extending beyond the larger circle.

![The slide says the speaker does not know what is better, but the audience wants to try everything.](https://assets.ai.engineer/sites/aiecode2025/sha256/0afca7cd22a628116bf7b8c70be1e5cefe6e390680ec80a32e706a61e8cb2be6.webp)

Try everything 10:26 The speaker leaves open which approach works best. Controlling how you build context lets you experiment with different ways of supplying information to the model.

![Title slide: Factor 9, Compact Errors into context window.](https://assets.ai.engineer/sites/aiecode2025/sha256/d98de5bee7bfbc14fc1ed061765460d544ec17032d26e2cd599af1b6d67bb798.webp)

Factor 9: Compact Errors into Context Window 10:32 Factor 9 introduces a way to recover from a failed API call. Give the model the tool call and its associated error as context for another attempt.

![Diagram showing a tool error added to context, followed by a possible retry of the same tool.](https://assets.ai.engineer/sites/aiecode2025/sha256/b58b568a8e7cd0cb0cd2486e77f54fc08a1031dd818f9715ff45d0186b452614.webp)

Compact Errors into Context Window 10:58 When a tool returns an error, the agent adds both the call and the error to its existing context. The model then chooses its next step with that information and can try the same tool again.

![Slide asking, What about Spin-Outs?](https://assets.ai.engineer/sites/aiecode2025/sha256/3e33debad5a6291c27a117c1bbee3858c1f98b645b2dd87f2d6d950706084127.webp)

What about Spin-Outs 11:00 What happens when retries go wrong? The speaker describes an agent that keeps trying, loses track of its context and gets stuck in a loop.

![Slide advises clearing errors after a valid tool call, summarizing and redacting, and limiting loop count.](https://assets.ai.engineer/sites/aiecode2025/sha256/47c7613a8eca44855b2d76001d54fb0e9ff00cf9e65040af986a32cdeadcc7f9.webp)

Errors: Own your context window 11:14 Give the model a redacted summary of the error instead of a full stack trace. Clear pending errors once the model makes a valid tool call, and cap the number of retries so the agent can’t loop indefinitely.

![Section slide titled Factor 7: Contact Humans with Tools.](https://assets.ai.engineer/sites/aiecode2025/sha256/1954fc42ddcbb2aa21aba5c1ec106af0627a84eb1762da1e707f70249a8ac84c.webp)

Factor 7: Contact Humans with Tools 11:17 Factor 7 treats contacting a human as a tool the model can call. That changes the choice the model faces at the start of its response between calling a tool and writing a message to a person.

![A Tokyo weather question branches into a weather tool call or a response saying current information is unavailable.](https://assets.ai.engineer/sites/aiecode2025/sha256/be0212ce7ed890d15f3b67645d645b55f6a91db10b72e635189d3db32f22cd63.webp)

First-token choices 11:22 For the same Tokyo weather question, the model’s first token can send it down two very different paths. One starts a weather lookup. The other starts a disclaimer about lacking access to current information.

![A weather question branches to a weather lookup or a clarification request.](https://assets.ai.engineer/sites/aiecode2025/sha256/76c07c6b71716f980f84a5ddfd990fa7145d593950c42f98d7c7cd65367da65f.webp)

Tool calls for weather and clarification 11:41 Make asking the user a tool call too. Now both responses start with the same JSON token, and the function name carries the intent. The model can choose check\_weather or request\_clarification to ask whether the user means Tokyo, Japan.

![Diagrams compare planning and tool-calling loops with an outer loop involving human input and approval.](https://assets.ai.engineer/sites/aiecode2025/sha256/3379aa5e62cb198d09b4bbe28f99597efa68f1a5d4418100e9f7bdaec5680803.webp)

Gen 2 vs. Gen 3 agents 11:53 Both Gen 2 loops work toward a final response. The Gen 3 outer loop can ask a human for input or approval during a tool call, then use the tool response to decide whether to keep going or sleep.

![A slide says the speaker does not know which approach is better, but encourages trying everything.](https://assets.ai.engineer/sites/aiecode2025/sha256/27f59665d356a28f6e31be58ad6ccae2adea5e7b33a509a1155aa67bc638584a.webp)

Try everything 11:59 The speaker leaves open which agent loop works better and encourages builders to experiment with the different ways of bringing humans into the workflow.

![Email, Slack, web apps, and Telegram connect users to an agent workflow and support collaboration.](https://assets.ai.engineer/sites/aiecode2025/sha256/6155f6916c47b86d7140a2b3fac46dd2eca6a8be091d793d988a651544728e16.webp)

Trigger from anywhere 12:07 Email, Slack, an embedded web app or Telegram can start the same agent workflow. Those channels also let multiple people collaborate with the agent as it runs, without opening a separate chat for each agent.

![A prompt determines the next step, routes actions to deterministic code, adds results to context, and repeats until a final answer.](https://assets.ai.engineer/sites/aiecode2025/sha256/643ab5e3a880c541d17737c2f1bf33c490c02af44f7f845c403dd5ff280f5232.webp)

Agent loop structure 12:23 A prompt uses the current context to choose the next step. A switch statement routes the JSON choice to code that calls an API, starts a pipeline or updates a database. The result feeds back into context until the model chooses a final answer.

![An event passes through summarization and classification to small agent loops and goals.](https://assets.ai.engineer/sites/aiecode2025/sha256/6619f18f4720dd810cbc0273df20370c90c4a61bfdafd8fb9f5a30f4839fbf90.webp)

Micro-agents in a pipeline 12:28 A mostly deterministic pipeline can contain several small agent loops. Here, an event gets summarized, passes through one loop, then gets classified into one of two more. Each micro-agent can have 10–100 tools but take just 3–10 steps.

![A deployment pipeline moves from a merged pull request through development testing, a deploybot, production testing, and a possible rollback agent.](https://assets.ai.engineer/sites/aiecode2025/sha256/762bde6ac6ac2ed670b96281d79166b423178231dea0d966e1285a579e021a58.webp)

A micro-agent for deployments 12:40 HumanLayer keeps most of its deployment pipeline in deterministic CI/CD code. Once a merged pull request passes development tests, a deploybot proposes what to deploy first. Production tests then lead to completion or a separate rollback agent.

![Deployment workflow showing human feedback, backend and frontend deployment, production testing, and a rollback path.](https://assets.ai.engineer/sites/aiecode2025/sha256/159af7fc0e95869ee01794508e17b5f9a3f62379b631d7b9bae5d17cc72a996b.webp)

Deployment agent feedback loop 13:19 A reviewer rejects the frontend deployment and asks for the backend first. The agent changes the order, deploys both, then hands control back to deterministic code. If production tests fail, a separate rollback agent takes over.

![A deployment bot shows a rejected frontend request, an approved backend request, and a subsequent frontend request.](https://assets.ai.engineer/sites/aiecode2025/sha256/5bf43da64c631c3de938a5c415b2eafa30fda0c42c64bbf41b5ee760b43cfb90.webp)

Deployment approvals in Slack 13:23 In Slack, the reviewer rejects a Vercel promotion and asks to deploy the API first. Deploybot gets approval for tag\_push\_prod, then requests the Vercel promotion again. The screenshot ends before that final decision.

![Slide describing small focused agents with approximately 100 tools and 20 steps.](https://assets.ai.engineer/sites/aiecode2025/sha256/8d6dfd5a5ddaebe0413b1bf04013e53ca85765124f58f9cc21962bf04df74c17.webp)

Small focused agents 13:27 How small is a focused agent? The speaker considers roughly 100 tools and 20 steps manageable when the agent has clear responsibilities and can keep track of the context it needs.

![Slide asks what happens if large language models keep getting smarter.](https://assets.ai.engineer/sites/aiecode2025/sha256/eb7a5f9d499fd0e9822f004501a809c7724464039653f73a8d0a45d6754400b6.webp)

What if LLMs keep getting smarter? 13:34 The speaker imagines starting with a mostly deterministic workflow and letting an LLM make a few decisions. As models improve, an agent could take on larger tasks and eventually run an entire API endpoint or pipeline.

![A quotation attributed to Usama Bin Shafqat of the NotebookLM team describes magical AI-building moments near the edge of model capability.](https://assets.ai.engineer/sites/aiecode2025/sha256/d830afc0c15be36cc571c3a0a9821c8113bce001240622bdf0eb60ed538bdbdf.webp)

Building at the edge of model capability 14:16 NotebookLM’s Usama Bin Shafqat describes his most magical moments building AI as working near the model’s limits. The speaker turns that into a design challenge. Find a task the model gets right only some of the time, then engineer the system to make it reliable.

![A diagram shows context feeding a next-step decision, handling steps, and returning new context.](https://assets.ai.engineer/sites/aiecode2025/sha256/d565852e8ba0c56b8bf208cbd10ff5bd10e751001b2b8e9edf04378ea04b8f56.webp)

Factor 12: Make your agent a stateless reducer 14:26 The application owns the state. It passes the current context to the agent, which chooses the next step. The application handles that step and feeds the updated context back into the next decision.

![An article excerpt discusses composable libraries and contrasts frameworks with libraries.](https://assets.ai.engineer/sites/aiecode2025/sha256/5f1eafbc175b6835a3f6e52eeb5343a3dd9eefa92265a1d49375743ced462529.webp)

Library patterns: Why frameworks are evil 14:39 Who controls the workflow? The diagrams show a framework calling into your code and your code calling a library. The article argues for composable libraries that let you keep control of how the pieces fit together.

![A Sandi Metz article excerpt highlights the advice to prefer duplication over the wrong abstraction.](https://assets.ai.engineer/sites/aiecode2025/sha256/8623d34f39c7138c9b7225a181535651b47ba0c5652e2af649a2ac7140c4887b.webp)

The Wrong Abstraction 14:44 Sandi Metz advises keeping duplicate code when the alternative is a poor abstraction. The speaker applies that advice to agents, where developers are still figuring out which parts of their workflows should share an implementation.

![A slide displays the command npx create-12-factor-agent.](https://assets.ai.engineer/sites/aiecode2025/sha256/dcfe2ed1be578d74a533ea7f2455d5a0ed8f145c790da27ff809e520732fa988.webp)

Create a 12-factor agent 14:54 The speaker introduces a command-line tool his team is developing to scaffold a 12-factor agent. The idea is to give developers a starting point and let them own the generated code.

![Slide stating that agents don’t need Bootstrap.](https://assets.ai.engineer/sites/aiecode2025/sha256/4bc5669737bdf1ac70a1802cf9a7345f007510ef7c2d4f076298bad2bcec9a73.webp)

Agents don’t need Bootstrap 14:57 The Bootstrap analogy sets up a critique of agent frameworks. The speaker questions the value of a wrapper that keeps the underlying implementation out of developers’ hands.

![Slide says agents don’t need Bootstrap; they need shadcn.](https://assets.ai.engineer/sites/aiecode2025/sha256/fbd300c66229de6fc7348a95f25fc3e8f609f79ba1ce76cef5264dfef3b67d3a.webp)

Agents need shadcn 15:02 The shadcn analogy makes the alternative concrete. A tool scaffolds the agent, then developers take ownership of the code and can change how it works.

![Summary slide says agents are software and LLMs are stateless functions.](https://assets.ai.engineer/sites/aiecode2025/sha256/c5a5599268f86804d930c90b3bc3ff2a3b54502e4f7fb3bda46545e5e1ffb7a7.webp)

Agents and stateless functions 15:10 An agent can use familiar programming constructs like switch statements and while loops. Treating each LLM call as a stateless function puts the application in charge of supplying the context it needs.

![Four diagrams illustrate control flow, pause and resume, execution state, and a stateless reducer.](https://assets.ai.engineer/sites/aiecode2025/sha256/fdabbfe109a4e62dfa73934105b1b3ed2358704c4e89f4417bc1211f79232f54.webp)

Agent control flow and state 15:22 The application routes each model decision through a switch statement and saves the resulting state. A long-running tool can finish later and trigger a webhook, letting the agent resume from saved context while its next-step function stays stateless.

![Summary lists software, context engineering, state and control flow, the bleeding edge, and collaboration with people.](https://assets.ai.engineer/sites/aiecode2025/sha256/0f833d39a3d1e79fbc6210d7d0f4cc92eaa11676a9bcf4cd6712016fc682a2af.webp)

Summary 15:36 The speaker sees an opportunity to build better agents by carefully choosing what goes into the model and controlling what happens to its output. That means owning state and control flow and giving people ways to collaborate with the agent.

![The slide says there are hard things in building agents and recommends doing most of them anyway.](https://assets.ai.engineer/sites/aiecode2025/sha256/4d2940d730ddb9d8164188042ebed4d8d0d353bb03e5c3e725ceb9a5770ae864.webp)

Hard things in building agents 15:47 For now, the speaker recommends doing most of the difficult AI work yourself. Tools should handle the surrounding engineering so you can concentrate on getting prompts, control flow and tokens right.

![Diagram showing agent requests to humans through an A2H server and human events returned by webhook.](https://assets.ai.engineer/sites/aiecode2025/sha256/538bde0b0b52964e799c4519a71b1a2f7e24ff47ab230cc14992fa63fd638e8b.webp)

Agent-to-Human protocol v0 16:26 HumanLayer’s proposed A2H protocol lets an agent message a person or ask for approval to call a function. The return path closes the loop by sending human responses and conversation events to the application’s server via webhook.

![Slide reads, “But mostly I just love automating everything.”](https://assets.ai.engineer/sites/aiecode2025/sha256/5c34ec219066fbf20809d486d69e363b791b30501e87c7263524ef177ce198dd.webp)

I love automating everything 16:34 The speaker’s enthusiasm for automation extends beyond work. He’s built agents for everything from finding an apartment to handling internal business tasks at HumanLayer.

![Closing slide reads, “Thank you! Let’s go build!”](https://assets.ai.engineer/sites/aiecode2025/sha256/8a7a6b06e582da8a4f694a6377e955e559c23c7fc00c78d7cd5cdb98198ddd82.webp)

Thank you! Let’s go build! 16:44 The speaker closes 12-Factor Agents by thanking the audience and inviting attendees to continue the conversation about building agents and designing control flow in the hallway.

At a glance

### Ideas worth remembering

- Use an agent only where model-driven judgment adds value. If the correct procedure is already an exact sequence, deterministic code may be faster to build and easier to trust.
- Treat tool use as structured model output followed by application-controlled execution. Own the dispatcher, loop, branching, and termination rules.
- Persist execution and business state outside the model so long-running workflows can pause, receive callbacks, and resume through ordinary APIs.
- Context engineering means selecting and representing prompts, history, memory, retrieval, results, and errors—not filling the largest available context window.
- Embed focused three-to-ten-step agent loops inside deterministic workflows, with explicit human clarification, correction, and approval paths.
- Prefer tooling that generates inspectable, owned scaffolding and removes peripheral work without hiding prompts, context, state, or control flow.

01 [0:15 ↗](https://www.youtube.com/watch?v=8kMaTybvDUw&t=15s)

### The prototype works—until reliability matters

Agent frameworks can get a project to an exciting 70–80% quality bar quickly. The trouble begins when the remaining failures matter to customers. Horthy describes tracing through seven layers of a call stack just to discover how a prompt was assembled or how tools reached the model. At that point, the abstraction that accelerated the prototype can obstruct the work required to make it dependable.

![Captures the Makefile example as Horthy contrasts two hours of agent prompting with a Bash script that could be written in roughly 90 seconds.](https://ai.engineer/api/talk-essay-media/bd965168a23276ebc57905bc2007d3be52fb8bb385a4e18294799e281d955abb)

Captures the Makefile example as Horthy contrasts two hours of agent prompting with a Bash script that could be written in roughly 90 seconds.

His early DevOps agent supplied the cleanest warning. He gave it a Makefile and permission to run Make commands, but it executed the build steps in the wrong order. Two hours of prompt editing eventually specified the exact sequence. The resulting agent could follow the procedure, but the same procedure could have been a Bash script written in about 90 seconds. Once judgment has been designed out of a task, deterministic code is usually the simpler implementation.

Conversations with more than 100 founders, builders, and engineers led Horthy to a less theatrical model of production agents: they are mostly ordinary software with LLM decisions inserted where language understanding or flexible judgment earns its cost. Teams were not necessarily replacing their applications with new agent stacks. They were adding small patterns to existing code.

The resulting [12-Factor Agents guide](https://github.com/humanlayer/12-factor-agents) is therefore neither a demand for greenfield rewrites nor an attack on frameworks. Horthy treats it as a wish list for tools that preserve development speed while exposing the prompts, state, context, and control flow builders need to improve reliability.

[0:15](https://www.youtube.com/watch?v=8kMaTybvDUw&t=15s) [0:45](https://www.youtube.com/watch?v=8kMaTybvDUw&t=45s)

02 [3:44 ↗](https://www.youtube.com/watch?v=8kMaTybvDUw&t=224s)

### A tool call is JSON followed by ordinary code

The first useful primitive is natural language converted into structured data. A model receives a sentence and emits JSON describing an intended action. That conversion is separate from execution: the application still decides how to validate, dispatch, and run the requested operation.

![Illustrates the naive agent loop: event, model-selected action, result appended to context, and repetition until completion.](https://ai.engineer/api/talk-essay-media/97f404bd469a932f1b97000fbde829200c03eec1af2434ca90a1eae284ef4fa6)

Illustrates the naive agent loop: event, model-selected action, result appended to context, and repetition until completion.

This is the point behind Horthy’s deliberately provocative claim that “tool use” can be a harmful abstraction. He is not objecting to agents acting on external systems. He is objecting to language that makes the mechanism seem magical. The model emits JSON; deterministic code interprets it using a loop, switch statement, API client, or other familiar construct; the application may then return the result to the model.

The naive agent loop is compact: receive an event, ask the model for the next step, execute it, append the result to context, and repeat until the model says the task is done. The sequence generated during one run becomes a materialized graph, but the developer did not define that graph in advance.

Longer workflows expose the cost of that simplicity. Every result expands the context, and merely having room for a very large prompt does not guarantee a tight or reliable decision. Horthy’s claim is practical rather than benchmarked here: limiting and controlling the tokens sent to the model generally produces better results than indiscriminately accumulating history.

A useful working definition follows. An agent consists of four owned parts:

- **Prompt:** instructions for choosing the next step.
- **Dispatcher:** deterministic code that interprets the model’s structured output.
- **Context builder:** the logic that selects and represents what has happened.
- **Loop controller:** the rules for continuing, branching, summarizing, switching strategies, or stopping.

Owning these pieces lets the application add explicit breaks, branches, summaries, and model-based checks instead of accepting an opaque loop.

### The agent loop without the mystique

**Event or current state** A user message, outage, or prior tool result supplies the current task state.

**Model chooses next step** The prompt asks the model to emit a structured action or indicate completion.

**Deterministic dispatcher** A switch statement or equivalent code interprets the JSON.

**Curated context** The application records the useful result and determines what the next model call should see.

The model proposes a structured next action. Application code executes it, curates the resulting context, and decides whether another iteration should run.

Read the diagram as text
- **Event or current state.** A user message, outage, or prior tool result supplies the current task state.
- **Model chooses next step.** The prompt asks the model to emit a structured action or indicate completion.
- **Deterministic dispatcher.** A switch statement or equivalent code interprets the JSON.
- **Curated context.** The application records the useful result and determines what the next model call should see.
- Event or current state → Model chooses next step: Build prompt.
- Model chooses next step → Deterministic dispatcher: Structured output.
- Deterministic dispatcher → Curated context: Execution result.
- Curated context → Model chooses next step: Continue if needed.

[3:44](https://www.youtube.com/watch?v=8kMaTybvDUw&t=224s) [4:14](https://www.youtube.com/watch?v=8kMaTybvDUw&t=254s)

03 [7:14 ↗](https://www.youtube.com/watch?v=8kMaTybvDUw&t=434s)

### Persist state so long-running work can disappear and return

Once the loop is explicit, execution state and business state can live together in application-owned storage. Execution state includes the current step, next step, and retry counts. Business state includes messages, user-visible data, and approvals the workflow is waiting to receive. Keeping both available makes the agent’s progress inspectable in the same terms as the product experience.

![Useful state-model frame distinguishing execution state—steps and retries—from business state such as messages, displayed data, and approvals.](https://ai.engineer/api/talk-essay-media/2436243c71680574ce87330c6c1773da1cd0c28a60f8e5ed914487bb1d32d82b)

Useful state-model frame distinguishing execution state—steps and retries—from business state such as messages, displayed data, and approvals.

That state also enables ordinary launch, pause, and resume APIs. Put the agent behind a REST API or MCP server. When it starts a long-running operation, interrupt the loop and serialize its context into a database. The external operation eventually calls back with a state ID and result. The application reloads the stored state, appends the result, and invokes the model again.

The model does not need to remain alive or remember that asynchronous work occurred. From its perspective, the next invocation simply contains the prior state plus a new result. Durability belongs to the application, not to the model process.

### Pause and resume a long-running agent operation

**Incoming request** A REST or MCP request launches the workflow.

**Agent requests long-running work** The model selects an operation that will finish asynchronously.

**Persist context and state ID** The application serializes owned workflow state into a database.

**Receive result callback** The operation returns its result with the corresponding state ID.

**Restore and resume** The application reloads state, appends the result, and calls the model again.

Application-owned state lets the model loop stop while external work runs, then resume from a callback without relying on model memory.

Read the diagram as text
- **Incoming request.** A REST or MCP request launches the workflow.
- **Agent requests long-running work.** The model selects an operation that will finish asynchronously.
- **Persist context and state ID.** The application serializes owned workflow state into a database.
- **Receive result callback.** The operation returns its result with the corresponding state ID.
- **Restore and resume.** The application reloads state, appends the result, and calls the model again.
- Incoming request → Agent requests long-running work: Load context.
- Agent requests long-running work → Persist context and state ID: Interrupt loop.
- Persist context and state ID → Receive result callback: Wait outside model process.
- Receive result callback → Restore and resume: Look up by state ID.

[7:14](https://www.youtube.com/watch?v=8kMaTybvDUw&t=434s) [7:44](https://www.youtube.com/watch?v=8kMaTybvDUw&t=464s)

04 [8:14 ↗](https://www.youtube.com/watch?v=8kMaTybvDUw&t=494s)

### Reliability is largely a context-construction problem

Prompt-generating abstractions can provide an excellent starting point, but Horthy expects teams pushing beyond an initial quality threshold to inspect and edit the prompt directly. His argument is about experimental control: if model output depends on the input tokens, builders need enough access to vary those tokens, compare alternatives, and evaluate which construction works best.

![Provides the concrete error-handling lesson: do not blindly accumulate failures or full stack traces in the context window.](https://ai.engineer/api/talk-essay-media/164bd7d4000b4758c87d88201de33bfe1a9f5fde35a2c3e9ba44e005d1c80cfa)

Provides the concrete error-handling lesson: do not blindly accumulate failures or full stack traces in the context window.

Context deserves the same ownership. A standard messages array is one representation, not a law. An application can model events, conversation history, retrieved material, memory, and business state however it wants, then serialize the relevant information into one or more model messages. The goal is to communicate what happened so far with high density and clarity.

This folds several commonly separated mechanisms into one engineering problem:

- **Prompt instructions** define the decision the model should make.
- **History** records relevant prior actions and outcomes.
- **Memory** carries selected information across interactions.
- **Retrieval** inserts external material needed for the present decision.

All four ultimately become tokens in the current model input. The architecture may distinguish them for storage and maintenance, but the model receives a constructed context.

Errors show why indiscriminate history is dangerous. Returning a failed tool call and its error can help the model repair an invalid API request or respond to a temporary outage. Continually appending failures, however, can trap the loop in stale error context. Horthy recommends clearing pending errors after a valid action, summarizing prior failures when useful, and omitting entire stack traces unless their details actually help select the next step.

05 [11:13 ↗](https://www.youtube.com/watch?v=8kMaTybvDUw&t=673s)

### Put people in the control flow, then keep autonomy small

Human contact should be a first-class action rather than an exceptional escape hatch. Horthy recommends giving the model distinct intents such as completion, clarification, or escalation. Expressing that intent in natural language also moves an important choice to the beginning of generation, where the model decides what kind of interaction it needs before producing the rest of the action.

![Shows the deployment example returning to deterministic production tests or handing failure to a separate rollback agent.](https://ai.engineer/api/talk-essay-media/f29a176e621ad86dd0a5dd1451c013bfd0d5f522983b2036eb84c127d12e45d7)

Shows the deployment example returning to deterministic production tests or handing failure to a separate rollback agent.

The interface should meet people where they already work. Email, Slack, Discord, and SMS can carry approvals and corrections without forcing every user to keep another ChatGPT-style tab open. This does not make channel delivery trivial, but it treats human participation as part of the workflow rather than a handoff outside it.

The architectural companion is the small, focused agent: a loop of roughly three to ten steps embedded inside a mostly deterministic directed graph. Conventional code handles the predictable pipeline. The model handles a bounded region where natural-language interpretation, reprioritization, or recovery is useful.

HumanLayer’s deployment bot illustrates the pattern. Deterministic CI/CD code waits until a GitHub pull request is merged and development tests pass. A focused deployment agent then proposes the next action. If it proposes the front end first, a human can respond that the back end should go first. The model converts that correction into structured workflow state, proposes the back-end deployment, waits for approval, executes it, and then returns to the front end.

After successful deployment, deterministic code resumes and runs end-to-end tests against production. If deployment fails, a separate rollback agent can take over its own bounded responsibility. Horthy characterizes the resulting system as manageable even when the overall product has many tools and steps, because each agent receives a limited context and a clear job.

More capable models may gradually absorb larger parts of these pipelines. Horthy expects the boundary to move: start with deterministic software, insert LLM decisions, and expand their scope as reliability improves. The durable skill is learning to operate near the boundary of what a model can do consistently, then using prompts, context, state, control flow, and human judgment to make that difficult capability dependable.

### A focused deployment agent inside deterministic CI/CD

**PR merged and development tests pass** deterministic — Deterministic CI/CD reaches the deployment decision point.

**Agent proposes front-end deployment** agent — The model converts the deployment goal into the next structured action.

**Human requests back end first** human — A person changes the proposed order in natural language.

**Approve and deploy back end** agent — The agent proposes the corrected next step and the workflow executes it.

**Deploy front end** agent — The agent returns to the remaining deployment task.

**Run production end-to-end tests** deterministic — Control returns to deterministic code after successful deployment.

The model handles a bounded sequencing decision and accepts human correction; conventional code owns the surrounding pipeline and production tests.

Read the diagram as text
- **PR merged and development tests pass.** deterministic — Deterministic CI/CD reaches the deployment decision point.
- **Agent proposes front-end deployment.** agent — The model converts the deployment goal into the next structured action.
- **Human requests back end first.** human — A person changes the proposed order in natural language.
- **Approve and deploy back end.** agent — The agent proposes the corrected next step and the workflow executes it.
- **Deploy front end.** agent — The agent returns to the remaining deployment task.
- **Run production end-to-end tests.** deterministic — Control returns to deterministic code after successful deployment.
- PR merged and development tests pass → Agent proposes front-end deployment: Enter focused agent loop.
- Agent proposes front-end deployment → Human requests back end first: Request human review.
- Human requests back end first → Approve and deploy back end: Natural language to structured action.
- Approve and deploy back end → Deploy front end: Continue remaining work.
- Deploy front end → Run production end-to-end tests: Exit agent loop.

[11:13](https://www.youtube.com/watch?v=8kMaTybvDUw&t=673s) [11:43](https://www.youtube.com/watch?v=8kMaTybvDUw&t=703s)

06 [14:13 ↗](https://www.youtube.com/watch?v=8kMaTybvDUw&t=853s)

### Keep the model stateless and make the scaffolding yours

Horthy’s last factor describes the agent as effectively stateless: the application owns and supplies the state required for each step. He notes that the reducer terminology is imperfect for a multistep process, but the implementation lesson survives the naming dispute. Durable memory, workflow progress, and business records should not depend on an in-memory model session.

That preference shapes his desired tooling. Rather than a wrapper around hidden internal behavior, he wants generated scaffolding that developers can inspect, modify, and keep. The team was working on Create Twelve-Factor Agent with this model: generate an understandable starting structure, then let the developer own the resulting code.

The ending sharpens the division of labor. Supporting tools should remove peripheral operational work, leaving builders time for the difficult AI-specific decisions: prompt construction, context selection, control flow, and human collaboration. A framework that hides those decisions may remove precisely the controls needed to cross the production reliability gap.

Horthy also points to work on an A2H Protocol intended to consolidate how agents contact humans. That proposal remains only briefly described in the recording. The supported design principle is narrower: people improve agents when clarification, approval, and intervention are available through explicit actions and familiar communication channels.

The practical conclusion is intentionally ordinary. Use a model where converting language into a structured decision creates value. Keep state and execution in software you control. Build the smallest useful loop, let people participate, and expand autonomy only when the surrounding system can preserve reliability.

### Resources

#### From the talk

- [12-Factor Agents](https://github.com/humanlayer/12-factor-agents) Reference [2:14](https://www.youtube.com/watch?v=8kMaTybvDUw&t=134s)
	The public guide containing all twelve factors, examples, and project materials discussed in the talk.
- [Dex Horthy on X](https://x.com/dexhorthy) Reference
	The speaker profile supplied with the recording.

#### Further reading

- [12-Factor Agents talk page](https://ai.engineer/talks/8kMaTybvDUw-12-factor-agents) Reference
	The AI Engineer page for the recording, with chapters and a timestamped reading version.

#### Related talks

- [How We Build Effective Agents](https://ai.engineer/talks/D7_ipDqhtwk-effective-ai-agents)
	Barry Zhang likewise argues for avoiding agents when simpler workflows suffice and for keeping agent architectures simple.
- [Agents vs Workflows: Why Not Both?](https://ai.engineer/talks/8SUJEqQNClw-agents-vs-workflows-why-not-both)
	Sam Bhagwat examines the same architectural boundary between model-directed loops and structured workflows.
- [No Vibes Allowed: Solving Hard Problems in Complex Codebases](https://ai.engineer/talks/rmvDxxNubIg-context-engineering-for-complex-codebases)
	Dex Horthy develops the context-engineering side of this talk into a fuller workflow for managing difficult coding tasks.

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=8kMaTybvDUw&t=0s) [upbeat music] Who here is building agents?

[0:17](https://www.youtube.com/watch?v=8kMaTybvDUw&t=17s) Who here is-- leave your hand up if you built, like, ten plus agents. Anyone here built, like, a hundred agents? All right, we got a few. Awesome. Love it.

[0:26](https://www.youtube.com/watch?v=8kMaTybvDUw&t=26s) Um, so I think a lot of us have been on this journey of building agents. Um, and what happened with me was, you know, I decided I wanted to build an agent.

[0:33](https://www.youtube.com/watch?v=8kMaTybvDUw&t=33s) We figured out what we wanted it to do. Uh, we wanna move fast. We're developers, so we use libraries. We don't write everything from scratch. Um, and you get it to, like, seventy, eighty percent.

[0:41](https://www.youtube.com/watch?v=8kMaTybvDUw&t=41s) It's enough to get the CEO excited and get six more people added to your team. But then you kinda realize that seventy, eighty percent isn't quite good enough, and that if you wanna get past that seventy, eighty percent quality bar, you're seven layers deep in a call stack trying to reverse engineer how does this prompt get built

[0:57](https://www.youtube.com/watch?v=8kMaTybvDUw&t=57s) or how do these tools get passed in? Where does this all come from? Uh, and if you're like me, you eventually just throw it all away and start from scratch.

[1:03](https://www.youtube.com/watch?v=8kMaTybvDUw&t=63s) Um, or you maybe even find out that this is not a good problem for agents. I remember one of the first agents that I tried to build was, uh, a, a DevOps agent.

[1:11](https://www.youtube.com/watch?v=8kMaTybvDUw&t=71s) I was like, "Here's my Makefile. You can run make commands. Go build the project." Couldn't figure it out. Did all the things in the wrong order. I'm like, "Cool, let's fix the prompt."

[1:18](https://www.youtube.com/watch?v=8kMaTybvDUw&t=78s) And I-- Over the li-- next two hours, had more and more detail about what everything was and every single step and the exact-- And it's like I got to the point where I was like, "This is the exact order to run the build steps."

[1:27](https://www.youtube.com/watch?v=8kMaTybvDUw&t=87s) It was a cool exercise, but at the end of it, I was like, "You know, I could have written the bash script to do this in about ninety seconds."

[1:33](https://www.youtube.com/watch?v=8kMaTybvDUw&t=93s) Not every problem needs an agent. Um, and so I've been on this journey. I think a lot of you have been on similar journeys. Um, and what happened was is I went and talked, um, in trying to help people build better, more reliable agents.

[1:46](https://www.youtube.com/watch?v=8kMaTybvDUw&t=106s) I talked to a hundred plus founders, builders, engineers, um, and I started to notice patterns. One was that most production agents weren't that agentic at all. They were mostly just software.

[1:58](https://www.youtube.com/watch?v=8kMaTybvDUw&t=118s) But that there were these core things that a lot of people were doing. There were these patterns that were making their LLM-based apps really, really good. Um, and none of them were doing kind of a greenfield rewrite.

[2:08](https://www.youtube.com/watch?v=8kMaTybvDUw&t=128s) Rather, they were taking these small modular concepts that didn't have names and didn't have definitions, and they were applying them to their existing code. Um, and what's really cool about this is I don't think you need an AI background to do this.

[2:18](https://www.youtube.com/watch?v=8kMaTybvDUw&t=138s) This is software engineering 101. Well, probably not 101. But just like Heroku cr-- needed to define what it meant to build cl-- We didn't even call them cloud native back then, but this was how you built applications that could run in the cloud ten years ago.

[2:32](https://www.youtube.com/watch?v=8kMaTybvDUw&t=152s) Um, I decided to put together what I thought would be the twelve factors of AI agents, um, from everything that I've seen working in the field. Um, so we put up this GitHub repo.

[2:42](https://www.youtube.com/watch?v=8kMaTybvDUw&t=162s) You can go read it. Um, turns out a lot of other people agreed and felt the same thing. Um, so we were on the front page of Hacker News all day, two hundred K impressions on social.

[2:51](https://www.youtube.com/watch?v=8kMaTybvDUw&t=171s) Uh, I'm just gonna put this one up and no comment.

[2:55](https://www.youtube.com/watch?v=8kMaTybvDUw&t=175s) Um, and just for context, we got to, like, four thousand stars in, like, a month or two. Uh, there's fourteen active contributors. Um, it's very easy to read that thing and, and hear the talk and say like, "Oh, we're here.

[3:06](https://www.youtube.com/watch?v=8kMaTybvDUw&t=186s) This is the anti-framework talk." I am not here to bash frameworks. I would think of this as much as anything as a wish list, a, a list of feature requests, is how can we make frameworks serve the needs of really good builders who need a really high reliability and wanna move fast still?

[3:23](https://www.youtube.com/watch?v=8kMaTybvDUw&t=203s) Um, so what am I here to do? Uh, I want you to kind of forget everything you know about agents and kind of rethink from first principles how we can apply everything we've learned from software engineering to the practice of building really reliable agents.

[3:36](https://www.youtube.com/watch?v=8kMaTybvDUw&t=216s) Um, so we're gonna mix the order up a little bit. If you want all twelve factors in order, that's a thirty-minute talk, so we're gonna bundle some stuff together.

[3:41](https://www.youtube.com/watch?v=8kMaTybvDUw&t=221s) There will be a QR code at the end. You can go dig through it, uh, at your leisure. Um, factor one, the most magical things that LLMs can do has nothing to do with loops or switch statements or code or tools or anything.

[3:53](https://www.youtube.com/watch?v=8kMaTybvDUw&t=233s) It is turning a sentence like this into JSON that looks like this. Doesn't even matter what you do with that JSON. Uh, those are what the other factors are for.

[4:01](https://www.youtube.com/watch?v=8kMaTybvDUw&t=241s) But if you're doing that, that's one piece that you can bring into your app today. Um, factor four, this leads right to, uh... Did anyone read this paper, uh, "GOTO Considered Harmful," or maybe just heard about it?

[4:11](https://www.youtube.com/watch?v=8kMaTybvDUw&t=251s) I never actually read it. Uh, but it was all about we had this abstraction in the C programming language and a bunch of other programming languages at the time that said, "This thing GOTO, it makes code terrible.

[4:21](https://www.youtube.com/watch?v=8kMaTybvDUw&t=261s) It's the wrong abstraction. It-- No one should use it." I'm gonna go ahead and go out on a limb here and say tool use is harmful. And I put it in quotes because I'm not talking about giving an agent access to the world.

[4:31](https://www.youtube.com/watch?v=8kMaTybvDUw&t=271s) Obviously, that's super badass. But what I think is making things hard is the idea that tool use is this magical thing where this ethereal alien entity is interacting with its environment.

[4:42](https://www.youtube.com/watch?v=8kMaTybvDUw&t=282s) Because what is happening is our LLM is putting out JSON. We're gonna give that to some deterministic code that's gonna do something, and then maybe we'll feed it back.

[4:50](https://www.youtube.com/watch?v=8kMaTybvDUw&t=290s) But again, those are other factors. So if you have structures like this and you can get the LLM to output something that generates them, then you can pass it into a loop like this or a switch statement like this.

[5:00](https://www.youtube.com/watch?v=8kMaTybvDUw&t=300s) There's nothing special about tools. It's just JSON and code. Uh, that's factor four. Factor eight, and these are-- we're gonna do a couple kind of bundled together here. Owning your control flow.

[5:11](https://www.youtube.com/watch?v=8kMaTybvDUw&t=311s) Um, and I wanna take a step back and kinda talk about how we got here. Um, we've been writing DAGs in software for a long time. If you've written an if statement, you've written a directed graph.

[5:20](https://www.youtube.com/watch?v=8kMaTybvDUw&t=320s) Uh, code is a gr-graph. You may also be familiar with DAG orchestr-- Anyone ever use, like, Airflow or Prefect or any of these things? Um, so, like, this kind of concept of breaking things up into nodes gives you certain reliability guarantees.

[5:32](https://www.youtube.com/watch?v=8kMaTybvDUw&t=332s) But what agents were supposed to do, and I think a lot of people talk about this, and I think in some cases this is realized, is you don't have to write the DAG.

[5:39](https://www.youtube.com/watch?v=8kMaTybvDUw&t=339s) You just tell the LLM, "Here's the goal," and LLM will find its way there. And we model this as a really simple loop. You know, your LLM is determining the next step.

[5:48](https://www.youtube.com/watch?v=8kMaTybvDUw&t=348s) You're building up some context window until the LLM says, "Hey, we're done."

[5:53](https://www.youtube.com/watch?v=8kMaTybvDUw&t=353s) Um, so what this looks like kind of in practice is, you know, you have an event come in, you pass it into your prompt, uh, it says you wanna call an API, and you get your result, put that on the context window, pass the whole thing back into the prompt.

[6:05](https://www.youtube.com/watch?v=8kMaTybvDUw&t=365s) This is like the most naive, simple way of building agents. And the LLM's gonna call a couple steps, and then eventually it's gonna say, "Cool, we've done all the tasks from the initial event," which maybe was a user message asking it to do something, maybe it's an outage, um, but then we get our final answer.

[6:20](https://www.youtube.com/watch?v=8kMaTybvDUw&t=380s) And our materialized DAG is just these three steps in order. Um,

[6:25](https://www.youtube.com/watch?v=8kMaTybvDUw&t=385s) turns out this doesn't really work, uh, especially when you get to longer workflows. Mostly it's long context windows. There's o- other reasons you could poke at as well. Um, and people say, "Oh, like even as...

[6:34](https://www.youtube.com/watch?v=8kMaTybvDUw&t=394s) Like anyone put like two million tokens into Gemini before and like tried to see what happens?" Like you can do it. You'll get an answer. The API will return you something.

[6:42](https://www.youtube.com/watch?v=8kMaTybvDUw&t=402s) But I don't think anyone will argue with you that you will always get s- like tighter, better, higher reliability results by controlling and limiting the number of tokens you put in that context window.

[6:52](https://www.youtube.com/watch?v=8kMaTybvDUw&t=412s) Um, so it doesn't quite work, but we're gonna use that as our abstraction to build on. What's an agent really? You have your prompt, which gives instructions about how to select the next step.

[7:01](https://www.youtube.com/watch?v=8kMaTybvDUw&t=421s) You have your switch statement, which takes whatever the mo- model output JSON, uh, and does something with it. You have a way of building up your context window, and then you have a loop, uh, that determines when and where and how and why you exit.

[7:13](https://www.youtube.com/watch?v=8kMaTybvDUw&t=433s) Um, and if you own your control flow, you can do fun things like break and switch and summarize and LLM-as-judge and all this stuff. Um, and this leads right into kind of how we manage execution state and business state of our agents.

[7:25](https://www.youtube.com/watch?v=8kMaTybvDUw&t=445s) Um, a lot of tools will give you things like current step, next step, retry counts, all these like DAG orchestrators. They'll have these kind of concepts in them. Um, but you also have your business state.

[7:32](https://www.youtube.com/watch?v=8kMaTybvDUw&t=452s) What are the messages that have happened? What data are we displaying to the user? What things are we waiting on approval for? Um, and we wanna be able to launch, pause, resume these things like we do for any standard APIs.

[7:43](https://www.youtube.com/watch?v=8kMaTybvDUw&t=463s) Um, this is all just software. And so if you can put your agent behind a REST API or an MCP server, um, and manage that loop in such a way that normal request comes in and we load that context window to the LLM, um, we're gonna allow our agent to call long-running tool.

[8:00](https://www.youtube.com/watch?v=8kMaTybvDUw&t=480s) So we can interrupt the workflow, serialize that context window straight into a database, 'cause we own the context window. We'll get into that. Um, and then when we launch the workflow, um, eventually it's gonna call back with that state ID and the result.

[8:12](https://www.youtube.com/watch?v=8kMaTybvDUw&t=492s) We use the state ID to load the state back out of the database, and then we can append the result to the prompt and then send it right back into the LLM.

[8:19](https://www.youtube.com/watch?v=8kMaTybvDUw&t=499s) The agent doesn't even know that things happened in the background. Um, agents are just software, so let's build software. Um, and building really good ones ne- requires a lot of flexibility, and so you really wanna own that inner loop of, of how all that stuff is fitting together.

[8:33](https://www.youtube.com/watch?v=8kMaTybvDUw&t=513s) Um, that's unifying. That's pause and resume. Uh, factor two, this one is I think most people find first, is like you really wanna own your prompts. There's some good abstractions that if you don't wanna spend a lot of time handwriting a prompt, you can put stuff in and you'll get out, um, a really good set of primitives,

[8:51](https://www.youtube.com/watch?v=8kMaTybvDUw&t=531s) um, and a really good prompt. Like this will make you a banger prompt that like you would have to go to prompt school for like three months to build a prompt this good.

[8:58](https://www.youtube.com/watch?v=8kMaTybvDUw&t=538s) But eventually, if you wanna get past some quality bar, you're gonna end up writing every single token by hand. Um, because LLMs are pure func- functions, and the only thing that determines the reliability of your agent is how good of tokens can you get out.

[9:11](https://www.youtube.com/watch?v=8kMaTybvDUw&t=551s) And the only way-- The only thing that determines the tokens you get out other than like retraining your own model and something like that is being really careful about what tokens you put in.

[9:20](https://www.youtube.com/watch?v=8kMaTybvDUw&t=560s) Um, I don't know what's better. I don't know how you want to build your prompt, but I know the more things you can try and the more knobs you can test and the more things you can evaluate, the more likely you are to find something really, really good.

[9:29](https://www.youtube.com/watch?v=8kMaTybvDUw&t=569s) Um, owning your prompts. You also wanna own how you build your context window. Um, so you can do the standard OpenAI messages format, or in this moment where you're telling the LLM, pick the next step, your only job is to tell it what's happened so far.

[9:41](https://www.youtube.com/watch?v=8kMaTybvDUw&t=581s) You can put all that information however you want into a single user message and ask, "Hey, what's happening next?" Or put it in the system message. So you can model your event state, your thread model however you want, um, and stringify it however you want, and some of the traces that we use and some of the agents

[9:55](https://www.youtube.com/watch?v=8kMaTybvDUw&t=595s) we build internally, I'll get into that in a sec, um, might look like this. Um, but if you're not looking at every single token and if you're not optimizing the density and the clarity of the way that you're passing information to an LLM, you might be missing out on upside on quality.

[10:11](https://www.youtube.com/watch?v=8kMaTybvDUw&t=611s) So LLMs are pure functions. Token in, tokens out, and everything, everything in making agents good is context engineering. So you have your prompt, you have your memory, you have your RAG, you have your history struct.

[10:22](https://www.youtube.com/watch?v=8kMaTybvDUw&t=622s) It's all just how do we get the right tokens into the model so it gives us a really good answer and solves the user's problem. Solves my problem mostly.

[10:28](https://www.youtube.com/watch?v=8kMaTybvDUw&t=628s) Um, I don't know what's better, but I know you wanna try everything, um, so that's own your context building. Um, this one's a little controversial. Uh, that's why it's a, it's a standalone factor, and the way you make it good is by integrating it with other factors.

[10:42](https://www.youtube.com/watch?v=8kMaTybvDUw&t=642s) But you could, um, when the model screws up and it calls an API wrong or it calls an API that's down, um, you could take the tool call that it made and grab the error that was associated with it, put that on the context window, and have it try again.

[10:56](https://www.youtube.com/watch?v=8kMaTybvDUw&t=656s) Anyone ever had a bad time with this?

[10:59](https://www.youtube.com/watch?v=8kMaTybvDUw&t=659s) Seeing like this thing just like kinda spin out and like go crazy and lose context and just get stuck? Um, that's why you need to own your context window.

[11:07](https://www.youtube.com/watch?v=8kMaTybvDUw&t=667s) Don't just blindly put things on. If you have errors and then you get a valid tool call, clear all the error-- pending errors out. Summarize them. Don't put the whole stack trace on your context.

[11:15](https://www.youtube.com/watch?v=8kMaTybvDUw&t=675s) Figure out what you wanna tell the model so you get better results. Um, contacting humans with tools. This one's a little subtle, um, but I've seen... This is just like what I've seen in the wild.

[11:24](https://www.youtube.com/watch?v=8kMaTybvDUw&t=684s) Almost everybody is like avoiding this very important choice at the very beginning of output where you're deciding between tool call and message to the human. Um, if you can push that emphasis to a natural language token, you can, one, give the model different ways.

[11:38](https://www.youtube.com/watch?v=8kMaTybvDUw&t=698s) You can be, "I'm done," or, "I need clarification," or, "I need to talk to a manager," or whatever it is. And two, you push the intent on that first token generation and the sampling to something that is natural language that the model understands.

[11:51](https://www.youtube.com/watch?v=8kMaTybvDUw&t=711s) Um, so your traces might look like this if you're pulling in human input here. Um, this lets you build outer-- outer loop agents. I'm not gonna talk about this.

[11:57](https://www.youtube.com/watch?v=8kMaTybvDUw&t=717s) If you go on the site, there's a link to this, this post. I've written a lot about this. Um, I don't know what's better, but you should probably try everything.

[12:05](https://www.youtube.com/watch?v=8kMaTybvDUw&t=725s) Um, that's contacting humans with tools. It goes right along with trigger things from anywhere and meet users exactly where they are. People don't wanna have seven tabs open of different ChatGPT-style agents.

[12:15](https://www.youtube.com/watch?v=8kMaTybvDUw&t=735s) Just let people email with the agents you're building and let them Slack with the agents you're building, Discord, SMS, whatever it is. We see this taking off all over the place.

[12:23](https://www.youtube.com/watch?v=8kMaTybvDUw&t=743s) Um, and you should have small focused agents. So we talked about this structure and why it doesn't really work. So what does work? Um, the things that people are doing that work really well are micro agents.

[12:33](https://www.youtube.com/watch?v=8kMaTybvDUw&t=753s) So you still have a mostly deterministic DAG, and you have these very small agent loops with like three to ten steps. We do this at HumanLayer. We have a bot that ran- manages our deployments.

[12:42](https://www.youtube.com/watch?v=8kMaTybvDUw&t=762s) Most of our deploy pipeline is deterministic CI/CD code. But when we get to the point where the GitHub PR is merged

[12:50](https://www.youtube.com/watch?v=8kMaTybvDUw&t=770s) and the tests are passing on development, excuse me,

[12:55](https://www.youtube.com/watch?v=8kMaTybvDUw&t=775s) we send it to a model and say, "Get this thing deployed." It says, "Cool, I'm gonna deploy the front end." Uh, and then you can send that to a human.

[13:00](https://www.youtube.com/watch?v=8kMaTybvDUw&t=780s) A human says, "Actually, no, do the back end first." This is taking natural language and turning it into JSON. That is the next step in our workflow. Um, back end gets proposed, that gets approved, it gets deployed.

[13:10](https://www.youtube.com/watch?v=8kMaTybvDUw&t=790s) Then the agent knows, okay, I have to go back and deploy the front end. Once that's all done and it's successful, we go right back out into deterministic code.

[13:17](https://www.youtube.com/watch?v=8kMaTybvDUw&t=797s) So now we're gonna run the end-to-end test against prod if it's done. Otherwise, we hand it back to a little rollback agent that is very similar on the inside.

[13:25](https://www.youtube.com/watch?v=8kMaTybvDUw&t=805s) Um, I'm not gonna go into it, but here's it working in our Slack channel. Um, yeah, hundred tools, twenty steps, easy, um, manageable context, clear responsibilities. Um, a lot of people say, "What, what, what if LLMs do keep getting smarter?

[13:37](https://www.youtube.com/watch?v=8kMaTybvDUw&t=817s) What if I can put two million tokens in and it can do it?" Um, and I think we very much will see something like this where you start with a mostly deterministic workflow and you start sprinkling LLMs into your code, into your back end, into your logic.

[13:51](https://www.youtube.com/watch?v=8kMaTybvDUw&t=831s) Over time, the LLMs are able to do bigger, more complex tasks until this whole API endpoint or pipeline or whatever it is, is just run by an agent. That's great.

[14:00](https://www.youtube.com/watch?v=8kMaTybvDUw&t=840s) Uh, but you still wanna know how to engineer these things to get the best quality. This is someone from NotebookLM, and it's basically their take, and I think they did this well, is find something that is right at the boundary of what the model can do reliably, like that it can't get right all the time.

[14:13](https://www.youtube.com/watch?v=8kMaTybvDUw&t=853s) And if you can figure out how to get it right reliably anyways because you've engineered reliability into your system, then you will have created something magical, and you will have created something that's better than what everybody else is building.

[14:25](https://www.youtube.com/watch?v=8kMaTybvDUw&t=865s) So that's small focused agents. There's a meme here about stateless reducers. I guess someone actually tweeted at me, it's not a reducer, it's a transducer because there's multiple steps.

[14:33](https://www.youtube.com/watch?v=8kMaTybvDUw&t=873s) Um, but basically, agents should be stateless. You should own the state, manage it however you want. Um, so we're all still finding the right abstractions. Um, there's a couple blog posts I link in the paper, um, w- frameworks versus libraries.

[14:45](https://www.youtube.com/watch?v=8kMaTybvDUw&t=885s) There's a really old one from RubyConf about like, do we want duplication or is like, do we wanna fi- try to figure out these abstractions? Um, if you wanna make a Twelve-Factor agent, we are working on something called Create Twelve-Factor Agent because I believe that what agents need is not Bootstrap.

[15:00](https://www.youtube.com/watch?v=8kMaTybvDUw&t=900s) You don't need a wrapper around an internal thing. You need something more like shadcn, which is like scaffold it out, and then I'll own it, and I'll own the code and I'm okay with that.

[15:09](https://www.youtube.com/watch?v=8kMaTybvDUw&t=909s) So in summary, agents are software. You all can build software. Anyone ever written a switch statement before? [laughing]

[15:16](https://www.youtube.com/watch?v=8kMaTybvDUw&t=916s) While loop? Yeah. Okay, so we can do this stuff. LLMs are stateless functions, which means just make sure you put the right things in the context, and you'll get the best results.

[15:23](https://www.youtube.com/watch?v=8kMaTybvDUw&t=923s) Own your state and your control flow and just do it and just understand it 'cause it's gonna give you flexibility. And then find the bleeding edge. Find ways to do things better than everybody else by really curating what you put into the model and how you control what comes out.

[15:38](https://www.youtube.com/watch?v=8kMaTybvDUw&t=938s) Um, and my take, agents are better with people. Find ways to let agents collaborate with humans. Um, there are hard things in building agents, but you should probably do them anyways, at least for now, and you should do most of them.

[15:49](https://www.youtube.com/watch?v=8kMaTybvDUw&t=949s) Um, I think a lot of frameworks try to take away the hard AI parts of the problem so that you can just kinda drop it in and go, and, uh, I think it should be the opposite.

[15:59](https://www.youtube.com/watch?v=8kMaTybvDUw&t=959s) I think the tools that we get should take away the other hard parts so that we can spend all our time focusing on the hard AI parts, on getting the prompts right, on getting the flow right, on getting the tokens right.

[16:09](https://www.youtube.com/watch?v=8kMaTybvDUw&t=969s) So the reason why I'm here is like I do run a small business. Um, we have a startup where we try to help you do... A lot of what we do, we do in the open is open source, and I think it's really important, and we need to work on it together.

[16:21](https://www.youtube.com/watch?v=8kMaTybvDUw&t=981s) There's some other things that are hard but not that important and not that interesting, so that's what we're solving at HumanLayer. Um, working on something called A2H Protocol. Come find me if you wanna talk about this, but this is a way to get like consolidation around how agents can contact humans.

[16:36](https://www.youtube.com/watch?v=8kMaTybvDUw&t=996s) Um, but mostly I just love automating things. I've built tons and tons of agents internally for my personal stuff, for finding apartments, for all kinds of internal business stuff we do at HumanLayer.

[16:45](https://www.youtube.com/watch?v=8kMaTybvDUw&t=1005s) Um, so thank you all for watching. Let's go build something. I'll see you in the hallway track. Uh, I'd love to chat if you wanna riff on agents or building or control flow or any of this stuff.

[16:56](https://www.youtube.com/watch?v=8kMaTybvDUw&t=1016s) That's Twelve-Factor Agents. [audience clapping] [upbeat music]
