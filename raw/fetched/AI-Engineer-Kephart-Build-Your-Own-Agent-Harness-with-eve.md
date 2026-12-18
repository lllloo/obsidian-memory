---
title: "Build Your Own Agent Harness with eve and Vercel — Owen Kephart, Vercel"
description: 用 eve 打造公司共用的 Slack agent，示範個人憑證、可跨機器續跑的 session 與人工核准
created: 2026-12-18
updated: 2026-12-18
source: https://ai.engineer/talks/8ySD9XA19_Y-build-your-own-agent-harness-eve-vercel
published: 2026-12-09
tags:
  - ai-agent
  - agent-framework
---

> [影片](https://www.youtube.com/watch?v=8ySD9XA19_Y)，上架日以台灣時間計。AI Engineer 官方閱讀頁由 defuddle 轉存，導言與 Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-c950496d26da083dc6f5&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Owen Kephart builds a Slack bot that converts temperatures, runs a multiplayer flag quiz and waits for human approval. Along the way, he shows how eve handles the harder parts of sharing an agent across a company, from per-user credentials to sessions that can outlive the machines running them.

![](https://i.ytimg.com/vi/8ySD9XA19_Y/hqdefault.jpg)

## Slide chapters

29 slide and demo groups · Timestamps are approximate.

![Example requests ask a company agent about quarterly revenue, a flaky checkout test, paid time off and a failed deployment.](https://assets.ai.engineer/sites/aiecode2025/sha256/1710a714ac04188648bdc7a2fda6cefc08365e7a22f3e523503bd9c4ca41f29e.webp)

eve at Vercel 2:29 Vercel employees tag @v in Slack to ask how much PTO they get or to fix a flaky checkout test. The same eve-powered agent can look up policies in Notion and check Vercel logs and Datadog during incidents.

![Five cards describe company agents, software factories, in-app agents, agents as a service and personal agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/3618f0e90c1c57136a9f99b814838c17a560113e0cde153f5c47c2b4f24b2849.webp)

What people build with eve 4:10 People use eve for everything from company agents in Slack to personal agents with their own memory. Kephart’s software factory example turns GitHub issues, customer complaints or Slack messages into reviewed draft pull requests.

![A file tree shows the agent configuration, instructions, tools and skills beside TypeScript code defining a tool that reads a handbook page.](https://assets.ai.engineer/sites/aiecode2025/sha256/5160379cd899551ea7c162a8234f135fa8cbbe9ea3dae470f51474ca48339eb2.webp)

Your agent/ is a directory 6:05 In eve, you can see which tools an agent has by looking in tools/. Each filename gives a tool its name. The selected file, read\_page.ts, tells the model what the tool does, requires a page string and passes it to readHandbookPage.

![Large centered text asks how people reach the agent.](https://assets.ai.engineer/sites/aiecode2025/sha256/d33b81184d857ffee13edacdb6ca2b178e32f52377fe73d032346e516b84bc09.webp)

How do people reach it? 7:10 On your laptop, you talk directly to the agent’s process. Once you roll it out company-wide, people need to reach it where they already work. If your team works in Slack, the agent needs to live there too.

![Highlighted TypeScript code lets an agent respond when it can help without a direct mention. An example Slack thread shows the assistant answering a paid-time-off question.](https://assets.ai.engineer/sites/aiecode2025/sha256/fc54318db060440830103d55e1bb12b6b593767a47754f7a2b93a921873d3161.webp)

eve: Channels 9:20 Chad asks about PTO in Slack without tagging the bot. By default, that wouldn’t start a session. Kephart adds a couldHelp check so the assistant can jump into the thread with an answer citing time-off.md.

![Three cards compare a shared service account, broad access that exposes more operations, and narrow access that limits usefulness.](https://assets.ai.engineer/sites/aiecode2025/sha256/aadd13c934f321be7e2e97251dc8cbc6ea311132a19983032a4d3569665fe645.webp)

What permissions does it have? 10:19 A shared service account gives everyone the same permissions through the agent. Give it broad access and anyone can see the sales pipeline or open pull requests. Limit it to what’s safe for everyone and the agent can do very little.

![A Notion connection configured for per-user authentication appears beside a chat request and a private prompt to connect Notion.](https://assets.ai.engineer/sites/aiecode2025/sha256/f3092800922bf8ace513f917349a3635671c693e89d76a506489d1ac784d6e42.webp)

eve: First-class identity and auth — Sign-in prompt 12:21 When Owen asks the assistant to summarize his workshop outline, eve shows him a private Notion sign-in prompt. The framework enforces per-user authentication, so once Owen connects, the agent can read only pages he can see.

![Highlighted authentication code accompanies a chat where the assistant explains that a participant can access only Notion pages shared with them.](https://assets.ai.engineer/sites/aiecode2025/sha256/ee881ad1f2228c6cd662a9195477e075dbb4b7bf194c4cc2345a980d3d673174.webp)

eve: First-class identity and auth — Per-user access 13:04 Ben asks for Owen’s other documents in the same thread where Owen connected Notion. By default, eve uses the asker’s own permissions. The assistant can’t list any of those documents because none are shared with Ben.

![Local session files are contrasted with a grid of company sessions inside an always-on virtual machine, with only a few sessions highlighted as active.](https://assets.ai.engineer/sites/aiecode2025/sha256/cf936b4703527447cbdeaa7647d63bfe7e1d8ff7a4ce335c58e1f1d2ac7b56f3.webp)

Where does it run? 15:06 A laptop runs the agent only while you’re there, but a company needs any session available at any time. An always-on VM sized for a 9 a.m. rush could sit idle at 1 a.m.

![A workflow timeline records model calls, an expense-policy lookup and a wait for approval. An adjacent chat presents approval and denial buttons for a ticket expense.](https://assets.ai.engineer/sites/aiecode2025/sha256/b356e91952d8ce0ce60fba4d675a2a584fdf519747734d4def01cb78bf1af7a0.webp)

eve: Workflows and serverless compute 15:45 The ticket costs over $500, so eve checks the expense policy and pauses for a manager’s approval. Saving each workflow step in an event log lets eve release its compute while it waits.

![A single sandbox per session contains the agent loop, tools, model-executed code and credentials, with the credentials highlighted in orange.](https://assets.ai.engineer/sites/aiecode2025/sha256/ad84609c48d9cf9449f6067209049dd9ff2b102b6885f1a333261ca0e2cc50a8.webp)

What is the execution model? 17:25 Kephart sketches a design he advises against: one sandbox per session runs the agent loop, tools and code the model generates. The orange lock highlights what else would sit alongside that code: credentials for external services.

![The host process holds the agent loop, tools and credentials. It sends commands to a sandbox containing shell commands and files, and receives results back.](https://assets.ai.engineer/sites/aiecode2025/sha256/73506b7091005758cbf49a3a71950ec5d6d79da71bf741c1ede9b3169590eca7.webp)

eve: Separate harness from compute 19:14 eve keeps the agent loop, tools, and credentials on the host. The sandbox runs shell commands and sends results back. Those commands can’t read the host’s credentials directly, though a tool could still print them.

![A question about quarterly revenue branches to a finance skill reporting revenue and a new sales skill incorrectly reporting bookings.](https://assets.ai.engineer/sites/aiecode2025/sha256/734e6787656b166d37ff7086514a4176815664b2bbf41f6ff7cde05726cc4dc9.webp)

How do I avoid breaking things? 21:23 A broad description can steer a Q1 revenue question to the new sales-reports skill. The agent then reports $6.8M in bookings instead of the $4.2M in revenue that finance-metrics would return.

![Five cards describe AI SDK for the agent loop, AI Gateway for model access, Connect for per-user credentials, Workflow SDK for durable execution and Vercel Sandbox for isolated code execution.](https://assets.ai.engineer/sites/aiecode2025/sha256/45c59a1fca505aa99d494a2b1f4b8c916dfe47768cc0c35b6642cdbfb35c1faa.webp)

What Vercel handles 22:43 On Vercel, AI Gateway gives eve one key for model access, while Connect handles credentials per user. The AI SDK runs the agent loop, Workflow SDK handles durable execution, and Vercel Sandbox isolates code. You can swap in your own components or self-host eve.

![A terminal displays the command npx eve@latest init before execution.](https://assets.ai.engineer/sites/aiecode2025/sha256/7aee72f9ca3e0ce8d1e040cc4c4c1abc4307f6cfe32e2c237b9996948bd09cd4.webp)

Initialize an eve project 26:44 Owen types npx eve@latest init. He recommends putting your name in the project name, as in aie-owen, because the Slack bot inherits it. That makes your bot easier to spot in the shared workshop channel.

![After creating an agent, the presenter asks eve to add a Celsius-to-Fahrenheit conversion tool. The interface shows the request being delegated to the agent editor.](https://assets.ai.engineer/sites/aiecode2025/sha256/aec08fb89e0b4afa59a33a4a160afb3db5ee044ee4332ea5790d62b89e029790.webp)

Ask eve to add a temperature conversion tool 27:36 Owen asks his new agent to add a Celsius-to-Fahrenheit tool in plain English. With self-modification enabled in eve dev, eve delegates the request to its agent editor, which starts working on the change.

![A terminal shows a manual conversion of 65°F to about 18.3°C and a tool call converting 20°C to 68°F.](https://assets.ai.engineer/sites/aiecode2025/sha256/b682f65f5322a2a94519b5a6f2e70e956f8032ad4c21825e4f9998c67796f5cf.webp)

Switching to Claude Opus 5.5 and testing eve’s temperature conversion tool 28:49 Kephart switches eve from GPT-6 Luna to Claude Opus 5.5. His first test runs the conversion backwards, so eve calculates 65°F ≈ 18.3°C by hand. Asking for 20°C in Fahrenheit triggers the new tool, which returns 68°F.

![The Slack connection form shows managed configuration, 24 selected bot scopes, enabled triggers and 10 selected trigger event types.](https://assets.ai.engineer/sites/aiecode2025/sha256/69ef4fdd74f7fc2518aa72437884f89d2bffb6fe4926b4cb7cf93d2d0765c098.webp)

Configuring Slack in Vercel Connect 29:46 The form shows owen-kephart-testing, while Kephart directs attendees to the vercel-aie-demos workspace. The configuration has 24 bot scopes selected and triggers enabled to forward 10 types of Slack events to the project.

![Terminal showing a request for four challenging answer choices per flag and a record of who answered each question. The agent editor has finished while the main agent continues processing.](https://assets.ai.engineer/sites/aiecode2025/sha256/2a95f47f6163fe40bd8629fc67aaae65a978265734cb7e4095faaf03e4ce12da.webp)

Building a Slack flag emoji quiz with four choices and response tracking 34:16 Kephart asks eve for a hard Slack flag quiz with four choices per question and a record of who answered. The agent editor searches eve’s bundled docs for ask\_question and finishes in 1min 5s while the main agent keeps thinking.

![Terminal reporting that the quiz has been deployed and can be tried with the next message. The agent offers to change how responses and tallies are handled.](https://assets.ai.engineer/sites/aiecode2025/sha256/4eba42b9c983a9e222d96dcafe56d5e50da0f0ef1af32f91cef3f83f6da646d5.webp)

Flag quiz deployment confirmation 36:16 The agent says the deployed quiz will be ready for the next message. It offers to let everyone in a thread answer each question or keep a tally across conversations. Kephart asks, “@aie-owen, can we do a flag quiz?”

![Terminal window in front of Slack showing the completed quiz deployment and an empty command prompt.](https://assets.ai.engineer/sites/aiecode2025/sha256/99a0f14fffc7b007728a682e05746b90feb725fb86e9927d65050919cd0db598.webp)

Returning to the terminal after the quiz 37:57 With the flag quiz deployed, Kephart returns to the terminal and proposes requiring human approval for temperature conversions. The model can request a conversion, but it can’t approve its own request.

![A terminal shows approval rules for the temperature conversion tool and a deployment command installing project dependencies.](https://assets.ai.engineer/sites/aiecode2025/sha256/1bd4dd6cec8a4cb18b577485f1f1f5aacba60232c787a89d897228c17c9c506b.webp)

Deploying human approval for Celsius-to-Fahrenheit conversions in Slack 39:32 Owen Kephart runs /deploy with the approval rule still untested. He explains that eve blocks each conversion until a human approves it, so the model can’t bypass the check. In Slack, only the requester can approve by default.

![The terminal displays a deployment confirmation beneath the explanation of who can approve temperature conversions.](https://assets.ai.engineer/sites/aiecode2025/sha256/c97138ca462ad3adc2affe695ce67770382cc1df0bf8d584115278bf54d77f38.webp)

Agent deployment confirmed 42:05 eve confirms the agent’s deployment but flags the new approval rule for temperature conversions as untested. Kephart can test it locally because Slack and the terminal share the same agent. Each interface shows its own approval prompt.

![The host process contains the agent loop, tools and credentials. Commands travel to a sandbox containing shell commands and files, and results return to the host. The sandbox contains no secrets or environment variables.](https://assets.ai.engineer/sites/aiecode2025/sha256/8f3a06015de961ea551748d59bee311e54c6941299877c23f31f7d0b708be8f6.webp)

eve: Separate harness from compute 45:26 eve keeps the agent loop, tools and credentials on the host. The host sends shell commands to the sandbox and gets results back. A simple tool call like converting temperatures can run without waking the sandbox.

![The upper terminal displays a request to evaluate Slack thread replies with a model and an error explaining that the search provider is unavailable to the team. The lower terminal begins a request to remove web search.](https://assets.ai.engineer/sites/aiecode2025/sha256/e01dbc093e7ad13c119dd6fc4a135febd57942c54ad2b0a3f50711e82bc9e277.webp)

A search provider restriction blocks the Slack reply request 48:36 Kephart wants a model to decide when the bot should reply in a Slack thread without an @mention. The gateway blocks the call because Exa is outside the team’s permitted providers, so he starts asking Pi to remove web search from the agent.

![The upper terminal answers a greeting and lists capabilities. Below, a manifest inspection locates web search under a subagent and displays the main agent's tools.](https://assets.ai.engineer/sites/aiecode2025/sha256/c5bbb0af2772aaa0c60444e7ecb1c07e9e0a933ddf708f50d2c446a1f770e29a.webp)

The agent responds while a subagent retains web search 49:58 eve answers “hi” and offers to look things up online. The compiled manifest lists web\_fetch on the main agent and web\_search only on a subagent. Kephart then asks for a model to decide when the bot should reply in a Slack thread without a mention.

![A partially entered prompt asks the agent to judge reply relevance with a model. The lower terminal examines whether the subagent's default search tool can be overridden.](https://assets.ai.engineer/sites/aiecode2025/sha256/e11010ab5aa53dc844d066dd9ebe6c2d1f7405f31da3f36828534d6b5548109b.webp)

Retrying the relevance request and investigating subagent overrides 50:17 Kephart retypes the request for a model to judge which Slack thread replies deserve an answer. In the lower pane, a coding agent checks whether it can override the self-modification subagent’s web search tool without replacing the whole subagent.

![The agent proposes checking each thread reply with a model, always answering direct mentions, and asks whether to try the workaround or correct the setting first. The lower terminal continues investigating extension configuration.](https://assets.ai.engineer/sites/aiecode2025/sha256/840ede7465ddc794f07751294c1db25f9b2723c85c9feeef7c6749b3b799e569.webp)

Proposed fallback for deciding when the Slack bot replies 50:54 eve proposes passing every Slack thread reply through a model while always answering direct mentions. It asks whether to fix the setting first, since the workaround would require finding the right files and Slack setup on its own.

![A highlighted terminal prompt asks the bot to assess whether Slack thread replies warrant a response. A second terminal shows the same request being processed.](https://assets.ai.engineer/sites/aiecode2025/sha256/066134df4f10e0b2f95cc3dbbf20d79c2c54b38dc7a7498e44282d8645c8d414.webp)

Using a model to assess Slack thread relevance 52:41 Kephart copies the request from eve into π: have a model decide which Slack thread replies warrant an answer, even without a bot mention. π is still working; the demo hasn’t shown the bot responding yet.

At a glance

### Ideas worth remembering

- A shared Slack thread needs per-request authentication. When a second person asks a connected tool for data, resolve credentials against that person’s identity so they cannot inherit the first participant’s access.
- A durable record of step starts, completions and outputs lets an agent release compute while it waits for approval. A later click can wake a different process and give it enough history to resume the same session.
- Keep model-written scripts away from credential files. For services that support it, an external proxy can add authentication to outbound requests without exposing the token to the sandbox.
- A new skill’s description can redirect requests away from a working skill elsewhere in the project. Run existing session evaluations after adding tools or skills, and check which capabilities the model selected.
- Enforce approval between a proposed tool call and its execution. Show the human the proposed arguments, then test for both the tool request and the approval request. A correct final answer can hide a skipped tool or a missing approval.
- Test channel behavior separately from agent behavior. A session evaluation can confirm that an approval was requested, while a Slack interaction test checks whether a person can see the request and act on it.

01 [0:12 ↗](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=12s)

### When a slow Slack bot becomes an incident

![Five cards describe company agents, software factories, in-app agents, agents as a service and personal agents.](https://ai.engineer/api/talk-essay-media/3618f0e90c1c57136a9f99b814838c17a560113e0cde153f5c47c2b4f24b2849)

People use eve for everything from company agents in Slack to personal agents with their own memory. Kephart’s software factory example turns GitHub issues, customer complaints or Slack messages into reviewed draft pull requests.

At Vercel, a slow response from the company Slack bot can be enough to open an incident. Employees use it to analyze data, write code, look up expense policies in Notion and investigate production problems using Vercel logs and Datadog. When the bot behaves strangely, it gets in the way of people trying to do their jobs.

[Owen Kephart](https://github.com/OwenKephart), an engineer working on [eve](https://github.com/vercel/eve) at Vercel, traces the framework back to a proliferation of internal agents. People wanted to automate their own work without waiting on another team. Eventually, enough of them were solving the same engineering problems that it made sense to share a framework. A public beta followed in June. By the workshop, the team had shipped a 1.0 release candidate and was still anticipating the final release.

The company bot is one way to use that framework. Another takes GitHub issues, customer complaints and Slack messages as inputs, turns them into proposed software changes and gives people a structured way to review them. Both need a harness, the code around the model that receives requests, supplies tools and controls what happens when the model wants to act.

[2:03](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=123s) [2:34](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=154s)

02 [4:33 ↗](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=273s)

### A model loop you can inspect in the filesystem

![A file tree shows the agent configuration, instructions, tools and skills beside TypeScript code defining a tool that reads a handbook page.](https://ai.engineer/api/talk-essay-media/5160379cd899551ea7c162a8234f135fa8cbbe9ea3dae470f51474ca48339eb2)

In eve, you can see which tools an agent has by looking in tools/. Each filename gives a tool its name. The selected file, read\_page.ts, tells the model what the tool does, requires a page string and passes it to readHandbookPage.

The core of a local agent is a `while` loop. Start with instructions, a set of callable tools and any skills the agent can load on demand. Send a request to the model and read the streamed response. If it contains only text, return that reply. If the model requests tools, execute them and continue the loop with the results. Context compaction and session resumption add complications, but this is enough to explain the basic behavior. [4:47](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=287s)

Where would you look to change what the model can do? In eve, the [project layout](https://github.com/vercel/eve) gives each part of the loop a predictable home.

- **Configuration and instructions.** `agent/agent.ts` can select the model and runtime settings. `agent/instructions.md` supplies the always-on instructions.
- **Tools.** A file under `agent/tools/` defines a description, an input schema and the code to execute. The filename supplies the tool name.
- **Skills.** Files under `agent/skills/` hold procedures the agent can load when it needs them.

Adding ten tools leaves ten files a developer can inspect. A coding agent can use the same conventions to find where a change belongs. The eve team runs authoring evaluations to check that agents can still work effectively in an eve codebase as the framework evolves. That matters later, when the workshop agent starts editing its own source.

03 [7:03 ↗](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=423s)

### Who gets a reply, and whose permissions does it use?

![Three cards compare a shared service account, broad access that exposes more operations, and narrow access that limits usefulness.](https://ai.engineer/api/talk-essay-media/aadd13c934f321be7e2e97251dc8cbc6ea311132a19983032a4d3569665fe645)

A shared service account gives everyone the same permissions through the agent. Give it broad access and anyone can see the sales pipeline or open pull requests. Limit it to what’s safe for everyone and the agent can do very little.

A local process already has someone sitting in front of it. A Slack bot needs to receive messages at an endpoint, authenticate incoming requests, wake the agent and turn its replies into Slack’s Block Kit interface. An eve **channel** handles that round trip. Adding the Slack channel generates editable code and walks the developer through the external permissions setup.

The default Slack handler starts a session when somebody mentions the bot. That keeps it from interrupting unrelated conversations. It also means a new teammate can ask the channel how paid time off works and hear nothing from an agent perfectly capable of answering.

Because the handler lives in the project, a developer can replace the mention check with a keyword match or ask a model whether the message is something the agent can help with. Rendering is independently customizable. For example, the channel could attach buttons to each reply so people can vote on whether it helped.

Once the bot decides to answer, it needs credentials. A shared service account creates an awkward choice. Give it enough access for every job and engineers might be able to pull sensitive financial data while executives could approve Terraform plans. Restrict it to operations safe for everyone and it loses much of what made it useful to either group. Vercel’s internal approach is to use the permissions of the person making each request. [10:11](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=611s)

What happens the first time Kephart asks for something in Notion? With Vercel Connect authentication configured on the MCP client, eve intercepts the tool call and presents a card asking him to connect Notion. The framework enforces that step. Once he connects, the tool can act with his Notion permissions.

Now suppose a coworker joins the same Slack thread and asks the bot to retrieve everything Kephart can see. The conversation is shared, but the coworker must connect their own Notion account. The new request runs with that account’s access. The thread identifies the conversation. The author of the current message determines whose credentials apply.

04 [13:20 ↗](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=800s)

### Let a Slack thread outlive its compute

A laptop can have a huge backlog of agent sessions and only a handful active at once. The same pattern holds across a company if each Slack thread becomes a session. Keeping a process alive for every thread would make compute grow with the entire conversation history. An always-on VM sized for the morning rush would also sit largely idle during quiet hours.

Eve uses serverless functions and durable workflows. A workflow records an event when a step starts. When it finishes, the workflow records completion and the step’s output in durable storage. If the process dies, another machine can pick up the work from that history. The same mechanism lets a healthy process exit voluntarily when there’s nothing left to do. [15:20](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=920s)

Consider a Slack webhook that wakes a function. The agent calls the model, reads something, calls the model again and reaches an operation that requires approval. The person who can approve it might be away for days. What has to survive that wait, and what brings the session back?

The function can release all its compute. A later button click wakes the session, and a new invocation reads the saved events to work out which step comes next. The click supplies the decision. The event log supplies the context that gives the decision meaning.

### Two inputs let a paused workflow resume


**Active invocation** Before the wait — A Slack webhook starts model calls and reads. The next operation needs approval.

**Durable event log** During the wait — Step starts, completions and outputs remain in storage after compute stops.

**Pending human decision** During the wait — The person can click the approval button days later.

**Resumed invocation** After the wait — Reads the history and determines the next operation.

The approval click wakes execution. The stored step history lets the new invocation continue the original session, even if the first machine is gone.

Read the diagram as text
- **Active invocation.** Before the wait — A Slack webhook starts model calls and reads. The next operation needs approval.
- **Durable event log.** During the wait — Step starts, completions and outputs remain in storage after compute stops.
- **Pending human decision.** During the wait — The person can click the approval button days later.
- **Resumed invocation.** After the wait — Reads the history and determines the next operation.
- Active invocation → Durable event log: Records step events and outputs.
- Active invocation → Pending human decision: Requests approval and stops.
- Pending human decision → Resumed invocation: Button click wakes the session.
- Durable event log → Resumed invocation: Supplies prior events.

05 [17:12 ↗](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1032s)

### Keep credentials away from model-written code

A sandbox looks like a tempting home for the entire agent. It can retain state while powered down. Put the loop, tools, scripts and credentials together inside it, and everything the agent needs is available when it wakes up.

Everything includes the credential files. A persistent coding agent might try its normal tools, hit a failure and go looking for another way to authenticate. A perfectly ordinary command that reads a large collection of files could also pick up a secret by accident. Once that secret makes its way into model input, the operator may have to rotate it. Neither failure requires a malicious agent.

Which work actually needs to happen in the sandbox? Eve keeps the agent loop and credentials in a serverless host process. When the model wants to run Python, issue a Bash command or clone a repository, the host sends the command into the sandbox and receives the result back. A shell command there has no direct access to the host’s credential files. [19:12](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1152s)

That leaves a much smaller set of ways to expose a secret. A developer could still write a host tool that prints credentials into its output. The tool implementation therefore needs scrutiny even with isolation in place. Developers can also customize the sandbox image and use network policies to restrict outbound access to a destination such as GitHub.

06 [20:14 ↗](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1214s)

### A new skill can break an old workflow

Imagine a finance skill that reliably answers questions about company metrics. A teammate adds a skill for another workflow and writes an enthusiastic description of all the circumstances in which to use it. The model starts selecting the new skill for finance questions. Its terminology makes sense in its intended setting, yet it means something different to the finance team. The original skill hasn’t changed at all.

Even unrelated tools can affect existing behavior by taking up more of the model’s context. Kephart’s hypothetical starts with ten tools that work well and adds fifty more. The risk is that the original ten workflows get worse simply because the model has so much more material to consider. Those counts illustrate a failure mode, not a measured threshold.

An eve evaluation can start a session, send a representative request and inspect the actions the model took. For the finance question, check which skill loaded and which tool ran. An LLM judge can also assess whether the session went as intended. These checks catch regressions that a unit test of the new skill in isolation would miss.

### What the workshop environment supplies

The demonstration uses Vercel hosting and Vercel Sandboxes. Eve can also be self-hosted, and developers can supply API keys from other model providers without using Vercel’s AI Gateway. The Slack installation has a counterpart for Microsoft Teams, though Kephart considered the default Teams presentation less polished.

One distinction matters before trying the workshop. Eve’s session evaluations cover model and agent behavior. Vercel tests Slack rendering separately with a custom simulator that runs in pull request previews and supports Block Kit interactions. At the time of the workshop, that simulator was an internal tool.

[20:14](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1214s) [20:43](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1243s)

07 [26:29 ↗](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1589s)

### Initialize eve and give it a one-way converter

The hands-on portion begins with `npx eve@latest init`. Kephart names the project `aie-owen` because the Slack bot will inherit its name, a useful convention when a roomful of developers is installing bots in the same workspace. Initialization opens eve’s interactive terminal with a baseline agent and no custom tools or channels. [26:58](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1618s)

In development mode, the agent can modify its own local source. Kephart asks it to add a tool that converts Celsius to Fahrenheit. A subagent takes on the edit. While it works, he uses `/model` to change the model and selects a medium reasoning setting.

How do you tell whether the new tool actually works? The first test asks for 65°F in Celsius. That’s the reverse direction, which the generated tool doesn’t support. The next request asks for 20°C in Fahrenheit and invokes the tool. Kephart’s reaction at [28:37](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1717s) is deserved. “You always get what you ask for with these things.”

The distinction is easier to see in the tool definition. Adapting the [eve README’s `defineTool` example](https://github.com/vercel/eve) to this exercise, a file called `agent/tools/celsius_to_fahrenheit.ts` could look like this.

ts

```ts
import { defineTool } from "eve/tools"
import { z } from "zod"

export default defineTool({
  description: "Convert Celsius to Fahrenheit.",
  inputSchema: z.object({ celsius: z.number() }),
  async execute({ celsius }) {
    return { fahrenheit: celsius * 9 / 5 + 32 }
  },
})
```

The schema accepts a Celsius value. There’s no place to specify a Fahrenheit input or select a direction. For 20°C, the expected result is 68°F. A model could answer that question from its own knowledge, so seeing the tool invocation is the useful part of the test.

08 [28:37 ↗](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1717s)

### Connect Slack, then deploy the code that answers it

The terminal’s `/add` menu lists integrations. Choose Slack, or go directly to `/add channel/slack`. Eve generates the channel code and starts the Vercel Connect setup. Kephart is already signed in on his machine, so a fresh setup may involve additional login screens. [28:55](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1735s)

Which workspace is about to receive the bot, and what access will it get? Kephart selects the workshop workspace, `vercel-aie-demos`, authorizes it and accepts the scopes the setup flow has preselected. He skips the optional profile picture and creates the connector.

The connector sets up the webhooks. Deployment puts the agent code into serverless functions that those webhooks can wake. Both pieces have to be in place before a Slack message can reach the implementation on Kephart’s laptop, now deployed to Vercel.

After deploying to production, Kephart mentions `@aie-owen`, adds the bot to the channel and repeats the 20°C conversion. The bot replies in Slack. Keeping the input the same makes this a useful integration check. The new pieces under test are message delivery, the deployed runtime and the return path to Slack.

09 [31:56 ↗](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1916s)

### Build a multiplayer flag quiz and lose the next turn

The next exercise needs interaction and state. Back in the local eve chat, Kephart asks for a Slack quiz that chooses a flag emoji, uses `ask_question` to offer four country choices, remembers who responded and displays that information at the end of each question. He adds one more requirement. Make it hard. [31:56](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1916s)

The coding agent can consult documentation bundled with the package at `node_modules/eve/docs` while it edits the project. Another local coding agent could make the same changes. Either way, the edits are still on the developer’s machine. Kephart deploys again so the Slack webhooks will reach the version containing the quiz.

What does the first round look like to someone joining the thread? Kephart asks `@aie-owen` for a flag quiz, gets a question and guesses Romania. He invites others to answer, then rapidly loses confidence in his flag knowledge. The quiz is playable. Whether it consistently attributes every response to the right participant remains open.

Then he asks for another round. Nothing happens. He’s used to the company agent listening for relevant follow-ups, while the newly generated Slack channel still requires an explicit mention, even inside a thread the bot has already joined. Asking again with a tag gets the game moving. [37:09](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2229s)

The next guess is Indonesia. “I'm unreasonably invested in this,” Kephart admits at [37:47](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2267s). The difficulty requirement, at least, seems to have landed.

10 [37:47 ↗](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2267s)

### Make 20°C require human approval

For a deliberately excessive safety measure, Kephart asks the local agent to require human approval before running the temperature converter. The model can still see the tool and propose a call. Once it does, eve must obtain approval before executing the tool. That policy lives in the framework, beyond the model’s discretion. The same mechanism could protect a tool that deploys code or modifies a production service.

After another deployment, he asks for 20°C in Fahrenheit again. What changed in Slack? This time a prompt appears before execution, with the proposed tool input available for inspection. The channel supplies that rendering without any custom UI code. [40:24](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2424s)

Kephart approves the call and the agent can continue. The distinction from the earlier Notion connection is important. Connecting an account establishes whose access the tool can use. Approving a call lets a person examine and authorize a particular operation with particular arguments.

11 [41:08 ↗](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2468s)

### Test the approval before deploying it

Does every change require a production deployment to see whether it works? Kephart owns up to taking a shortcut on stage. The terminal, Slack and a possible web interface all talk to the same underlying agent. Credentials and approval policies apply across those channels. Asking for a different conversion locally brings the interaction back to the terminal, where the user gets that channel’s version of the approval prompt. [41:24](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2484s)

Vercel’s internal agent goes through three kinds of checks before production.

- **Unit tests** cover deterministic code. In this exercise, the conversion arithmetic is easy to check independently.
- **Session evaluations** exercise the agent. Start a session, ask for 15°C in Fahrenheit and assert both that the model requested the converter and that the framework requested approval.
- **Channel tests** exercise the interaction a person sees. A web preview can run the actual app. For Slack, the team uses its simulator to exercise Block Kit interactions in a pull request preview.

The second check is particularly useful. A correct numerical answer could conceal two different problems. The model might have skipped the converter, or the converter might have run without asking. Looking for both events tells you which behavior actually occurred.

### Does every turn need a sandbox?

The converter also answers a question about runtime design. It needs no repository checkout, persistent filesystem or model-written script. A lightweight serverless function can handle the turn without restoring a sandbox image. Kephart expects that to save startup time and expense compared with waking an entire sandbox for every message. The isolation is still there for turns that need to run code.

12 [46:08 ↗](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2768s)

### A search failure interrupts the ambient-listening exercise

The missed follow-up in the flag quiz gives Kephart one last change to try. For replies inside a Slack thread, replace the mandatory `@` mention with a model call that decides whether the reply is relevant. A request for another question ought to get an answer. Participants talking among themselves should be able to carry on undisturbed. [46:34](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2794s)

The local edit stalls. Kephart clears the session, restarts development with `npm run dev` and repeats the request. What failed on the retry? The trouble appears to involve Exa Search, even though the requested feature concerns Slack message handling. Kephart suspects the agent has lost access to search. The underlying cause remains unresolved.

He asks the agent to disable `web_search`, then tries another coding agent to remove it. For a moment things look promising. He submits the relevance request again, gets stuck again and considers switching search providers. The workshop ends without a working demonstration of an untagged follow-up. The last confirmed Slack behavior is still the mention check.

### What should a customer see when a tool fails?

At the time of the workshop, Vercel’s documentation agent ran on eve, and the team was partway through moving its customer-facing Vercel Agent over. For those interfaces, Kephart recommends wrapping the agent’s responses in application code. Catch failures before forwarding output, then render an explanation that makes sense in the product. Even a model-generated sentence announcing that it hit an error can be a poor substitute for handling the failure in the application. [53:32](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3212s)

13 [55:05 ↗](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3305s)

### What survives a month-old thread, and how do you delete it?

If someone returns to a Slack thread a month later, where does eve find the session? The Workflow SDK already has to persist the information needed to restart execution. Its record of inputs, step starts and completed outputs doubles as the session history. Eve can recover from that record without maintaining a separate copy of the conversation in Slack’s display format. [55:11](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3311s)

The open-source SDK can store workflow logs through a Postgres provider. Vercel’s hosted setup uses Vercel storage. Whichever backend holds the trace, any state needed to continue the session or reproduce what the agent shows the user has to survive the loss of the process.

An audience member asks how to remove those traces. Kephart says the hosted traces are encrypted at rest and identifies each session as a workflow run that can be deleted through the API. He’s unsure where that operation appears in the dashboard. For a team implementing user-requested deletion, the workflow run is the object to investigate. Encryption alone leaves the record in storage.

14 [57:45 ↗](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3465s)

### Let sandboxed code call GitHub without handing it a token

The last question exposes a wrinkle in keeping credentials on the host. What if the code running inside the sandbox needs to make an authenticated request itself? A GitHub operation is a common example. Putting a token on the sandbox machine would reintroduce the very file-reading risk the architecture was designed to avoid. [58:21](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3501s)

The proposed solution puts a proxy outside the sandbox. The script sends what it understands to be a GitHub request, with no GitHub credentials attached. The proxy adds the credentials before forwarding the request. The code can initiate an authenticated operation while the token stays outside the environment it can inspect.

The important detail is where the request and the secret first meet. Moving that point into the proxy preserves the separation between running arbitrary code and holding credentials. Kephart describes this as a direction the team was working toward. Some services don’t fit the proxy pattern, and supporting others still takes substantial custom integration work.

### Where the GitHub credential enters the request


**Sandboxed script** Inside the sandbox — Initiates a GitHub operation without a token.

**GitHub credentials** Outside the sandbox — Remain outside the environment the script can read.

**External proxy** Outside the sandbox — Adds credentials to the outgoing request.

**GitHub** External service — Receives the authenticated operation.

Only the outbound request from the proxy carries the GitHub credential. The sandbox supplies the operation and never needs a local copy of the token.

Read the diagram as text
- **Sandboxed script.** Inside the sandbox — Initiates a GitHub operation without a token.
- **GitHub credentials.** Outside the sandbox — Remain outside the environment the script can read.
- **External proxy.** Outside the sandbox — Adds credentials to the outgoing request.
- **GitHub.** External service — Receives the authenticated operation.
- Sandboxed script → External proxy: Sends request without credentials.
- GitHub credentials → External proxy: Supplies credentials for injection.
- External proxy → GitHub: Forwards authenticated request.

### Resources

#### From the talk

- [eve framework and quick start](https://github.com/vercel/eve) Repository [26:58](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1618s)
	Initialize a project, inspect the filesystem conventions and adapt the README’s typed weather tool to build the workshop’s temperature converter.
- [eve documentation](https://eve.dev/docs) Documentation [33:26](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2006s)
	Explore the project layout and implementation guides. The installed package also includes documentation at `node_modules/eve/docs` for local coding agents to consult.

#### Further reading

- [Slack rendering example in the eve repository](https://github.com/vercel/eve/tree/main/examples/json-render-slack) Reference
	Inspect a concrete Slack rendering project when moving beyond the default channel presentation to custom interactions.

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=12s) But yeah, uh, my name's Owen. Uh, I'm an engineer. I work on eve, uh, at Vercel. And, uh, this talk is just going to talk through how you can build your own agents, customize them as much as you want, uh, using eve. And just so I have sort of a baseline here, has, have any people in this room heard of eve before?

[0:32](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=32s) I've been using it since day one.

[0:33](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=33s) Amazing. Amazing.  Um, so, you know, you don't need to know about eve before this. Um, I'll, I'll start from the ground up. Um, but, uh, just as a quick little agenda, uh, I'm gonna go through sort of where eve came from, uh, how we use it at Vercel, and then I'm gonna spend the bulk of, uh, the talking portion going through, you know, sort of the challenges that you arrive at when you try to design something like this for yourself. Um, and sort of the difference between what eve does and your typical local coding agent.

[1:03](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=63s) And then, uh, hopefully, we'll have plenty of time to sort of slop around and, and make our own eve agents. Um, ideally, you know, screen and all that will cooperate with us. Um, but yeah, just as a, as a quick timeline, uh, eve's first public beta was all the way back in June. Um, but it obviously existed before that. We sort of had a Cambrian explosion of agents at Vercel, uh, as, you know, sort of everyone wants to build their own automations, et cetera. And I think this happens at a lot of companies. People, you know,

[1:34](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=94s) are ambitious. They wanna spin up their own, uh, local thing, and they just don't wanna be blocked by organizational concerns. Um, but, uh, we realized, okay, it's silly to have everyone working on the same problems. Let's centralize, let's get a framework here, and then we can, we can standardize on that. Uh, and once we had that, it's like, okay, people should start using, uh, this outside of Vercel. Like, the, the abstractions here are great. Um, so we had our public beta. We've been doing a ton of iteration recently. We've, you know, done a lot of breaking changes, uh, while we're in this beta

[2:03](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=123s) stage. Uh, but actually, uh, on Halloween Eve, we, uh, released our 1.0 RC. Uh, so we sort of stabilized the framework. We said, "Okay, we, we have a good thing here." And actually, this week, the official eve 1.0, uh, release is coming out, um, probably this Friday. So at Vercel, uh, we use it in a ton of different ways, but sort of the, the way that you interact with the most, if you're just, you know, sort of your average employee, is our company agent. Some people call this, like a, like a company brain. And we use this for

[2:34](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=154s) sort of everything. It's a Slack bot. Um, and, you know, we use it for data analysis. We use it for coding tasks. Uh, Slack recently, uh, added support for code channels, which makes it a lot more palatable to actually do some real engineering work in, uh, uh, i-in Slack. It also has access to Notion, so, you know, answering, um, policy questions. You know, what's the, uh, expense policy, et cetera. Uh, it'll do that. We use it in incident response, so it has access to Vercel logs, it has access to Datadog, and

[3:04](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=184s) it can help a ton, um, to-- in doing that. And also, even things like customer research. Th-this is really cross-functional. Um, and this is sort of the goal of any project like this within a company. You really want it to be critical inter-infrastructure. It is to the point where if it's, uh, slow in responding or it's doing something strange, we'll open up an incident for that, right? This is impacting how people work, and we need to make sure that it's really reliable. So, uh, beyond the company agent thing, I, I think that's the most

[3:33](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=213s) accessible example, and we can all sort of imagine using that. Um, but there's a lot of other things people use eve for. So there's software factories. I mean, I mean, this is such a vague term these days. I don't think anyone really knows exactly what a software factory is. But very high level, you have these signals coming in, you have GitHub issues. I'm sorry about the screen.  It'll just be like that. Um, but you have GitHub issues coming in, you have customer complaints, you have even just messages on Slack, and you want some automated way of turning that into changes and being able to review that in a structured way.

[4:03](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=243s) And eve is a great fit for that. Uh, you have in-app agents, so you're on a website, there's a talk to an agent button. Um, eve is a great fit for that. Uh, you even have agents as a service. So if you know what, like, Instinct is or Poke, uh, back in the day, uh, that sort of platform can be built on eve. It's designed for that use case. Um, and then something it's not really necessarily designed for, but people still use it for, is personal agents. So of course, there's, there's Muse and, and [unclear] of the world, and they're able to, you know, have these, you

[4:33](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=273s) know, sort of code-free experiences. But a lot of people want to have control over the code, um, and be able to, you know, build custom interfaces, et cetera, on top of these things, and eve is a really great fit for that as well. So agents actually, at their core, are really, really simple. Uh, it's really just a while loop. Um, so you have some instructions that you might read in. You know, you're an agent that does X. You have some tools, so things that it's able to do. And you maybe you have some skills that you toss in, and it can load on demand.

[5:03](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=303s) And then from there, you're just sort of in the while loop. You're, you're sending a request to the model out there in, you know, the, the cloud. It's gonna stream back a response. Maybe that response will call some tools. If it doesn't, then, you know, you just pass back the text reply. And if it does call tools, you just run those tools, right? It's, it's really that simple in terms of the core infrastructure required. Obviously, there's compaction and all these other complications and re-session resumption, but a local agent is not a technically challenging problem necessarily. It's more about user

[5:33](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=333s) experience and, um, like evals, et cetera. Um, and eve does make the simple things simple. So instead of a, a single script, you have a file system layout, uh, which is sort of a very elegant way to represent what's going on in an agent. So you have, uh, the top-level agent file, which, uh, there's a lot of config you can put in here, but, uh, one important bit is just what model you're using. You can pass in instructions. Uh, you can define tools. So you have a description,

[6:03](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=363s) so the model knows what it does, and an input schema, and then the code is whatever you want it to be. Um, and then the name of the tool is just the name of the file. It's very simple like that. Uh, and of course, you can have skills as well. And this, this is a really intuitive, uh, layout for humans, of course. Uh, so, you know, you can look at this and sort of very quickly get up to speed on what's going on. If you add a bunch of tools, you can see a bunch of new files. Uh, but maybe more importantly, it's really easy to understand for agents. Uh, and we have authoring evals on our end to make sure that it remains really easy

[6:33](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=393s) for agents to, to work in an eve code base. But this is really not a hard problem, right? Like we can all-- we could probably even write this by hand these days. Uh, you, you read the file system, and you turn it into a while loop. Like that's, that's not the core engineering thing that we're talking about. It's really important, and it's a nice, elegant spec. Um, but what is actually hard about harnesses in general? And I'm gonna frame this around sort of the, the questions that you might ask as you're taking a local agent that's working nicely and turning that into something that your entire

[7:03](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=423s) company can use. And I'm gonna be framing this around the company agent use case, but of course, these challenges apply to, to the other use cases as well. So one of the first things that you're gonna ask is: How do people reach it, right? You have your local laptop, and that's not a question at all, right? You just have a process, you're talking to that process. There's nothing hard about that in the slightest. But the agent at your company needs to be able to live where your company lives. So if you have a Slack bot, that agent needs to live in Slack, and that's going to require you to have some way of

[7:33](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=453s) listening to messages that are coming in on Slack. That's going to have to go ping your agent somewhere. That's gonna have to deal with auth. You need to understand what, um, like who's calling that endpoint. And then just even the presentation layer, you're gonna need, uh, you know, if anyone has worked with Slack before, it has a very complex Block Kit thing that allows you to do a ton of interesting stuff, um, but it's hard to get right on, on your first try. Um, and you have the same exact problems with different, uh, interfaces to your agent as well. So in

[8:03](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=483s) eve, we have first-class support for this. So we have an abstraction called channels, and channels are ways that essentially messages get to your agent, and the agent communicates back. So with just sort of a single command, you can add, uh, the Slack channel, um, and that'll take you not only through scaffolding the code that you need but also through setting up the permissions that you need, uh, externally, which is a, a huge pain if you've ever tried to do this yourself, uh, on Slack. Uh, so that scaffolds out some code for you, and, um, it has pretty

[8:33](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=513s) nice defaults. Um, so one, one thing that you might not think about is you probably don't want your agent responding to every single message in a Slack channel. Um, it gets really annoying really fast. There's a lot of things that the agent has nothing to do with. We don't want to, uh, have to, uh, like just have the agent say, "Oh, I don't know anything about that." Um, but that does mean that you have some cases like this. So I have my, my teammate, uh, he comes in, it's his first week, and he asks if anyone knows how PT-PTO works. And because we have this set up with a default, uh,

[9:03](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=543s) system, he's not gonna get a response. Uh, but we have total control over this, right? You, you own all of the code here. So with a small amount of change, uh, we can change the behavior here and say, "Okay, the default is just to look if the bot has been mentioned and only then start a session." Um, but now we can inject our own code. We can say-- We can do whatever we want here. So we could look for keywords, or we could even invoke a model. So we can say, "Hey, read this message. Does this seem like something you can help out with? If so, go ahead and do it."

[9:33](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=573s) Similarly, we want to sometimes, uh, influence the presentation layer. So how does it look in Slack? So as a simple example, maybe we want to add some buttons to this so that people can vote on if, uh, a message was helpful or not, so we can continuously improve. And again, you have complete control over this. So we have nice defaults for rendering certain things, um, but you can, uh, always hack into it and, and change anything you want here. And people get really sophisticated with this. We can't design the perfect Slack layout for every company, and

[10:03](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=603s) people love sort of messing around with the interfaces and, and really tuning it to their work, uh, workloads. So the next thing, and this is probably something that people care about a lot, but maybe one of the most important things, is what permissions it has. And this is actually really challenging to answer. So when you're on your local, uh, machine, it's really easy to answer this question, right? You can just provide whatever credentials you wanna provide it, and it's scoped to your world, right? So you have made the decision that this is safe for me, and you can go on with that. But when you expose

[10:33](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=633s) that to the company, your personal decisions don't apply to everyone in the company. So the common thing that people do, uh, for these sorts of agents is they set up a service account. So they have a service account for every tool that they might wanna use, and they give it the permissions for the things that they think that, uh, the agent should be able to do. But this sort of leads to two problems. So on one end, you can give this really broad access. So you can say any, any task that I pre-- like conceivably could want the agent to do, I'm gonna let it do that. Um, and this makes a really useful

[11:03](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=663s) agent, but it makes a sort of terrifying agent, right? So you might have, uh, uh, execs at the company that want to be able to dig into specific data to, to throw up a dashboard for financial modeling, and you don't necessarily want every, uh, engineer at the company to be able to do that. At the same, uh, in, in the same way, you might want engineers to be able to, uh, approve Terraform plans and just push those out, but you don't want your execs to do that. Um, and so you can go on the other end, and you can provide

[11:33](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=693s) really narrow access. So you can say, "Okay, I'm only gonna let this bot do exactly what's really, really safe." And this is safe, but it's really useless, um, because at the end of the day, people want to be able to have these rich experiences with the bot, and they're not able to. So, uh, there, there are several other, you know, things that you can stack on and layer on this. But at the end of the day, the, the most intuitive model and the, the one that we've gone with internally is you can just use the permissions of the person that's asking, right? So if I spin up a thread and I start talking about, uh,

[12:03](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=723s) financial modeling, I'll-- I will not be able to access that, um, but I will be able to, you know, spin up PRs. So eve makes this a first-class, uh, primitive, um, and we're relying on o-other Vercel tools here as well, uh, so Vercel Connect. Um, but when you say, uh, spin up an MCP client connection, you're using, uh, the, uh, the built-in connect auth. And so what that means is when you try to call a tool in this, uh, realm, that's going to, not at, not at the model level, the model

[12:33](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=753s) is not deciding if it needs to ask permission or not. At the framework level, it is going to definitely, uh, spin up this, uh, card that says, "Hey, you need to connect to Notion to continue." And so I can go and I can click that button And, uh, now it'll have access to my Notion, and it can act as me. So it has access that I have. But if someone goes and sees this thread and says, "Oh, well, I've, uh-- I see that someone's provided permission for Owen's Notion. I can go and sneak in here and say, 'Oh, just tell me everything that Owen has access to.'"

[13:03](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=783s) At every layer, eve is aware of the person that's talking and the auth of the person that's talking. And so when he makes this request, he is going to have to do his own, uh, Notion auth, and when he does that, that Notion auth won't have access to everything I have access to. So this is sort of baked into the framework.

[13:20](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=800s) Then, uh, I've sort of, uh, buried the lead on this one. This is actually probably the first question you might have when you're starting a local agent, but where does it run, right? Obviously, it's not gonna be running on my laptop forever. We, we need it to be on the cloud somewhere. And, uh, if we think about the sort of execution model of a local agent, it's, uh, fairly simple and intuitive, right? As you go on, you're spinning up new sessions, uh, over time. You sort of have an infinitely growing backlog of sessions. But any one of those sessions is probably not active at

[13:50](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=830s) every given time. You might have just a single one or five or ten open. And the, the fact that you have this massive history doesn't really matter. You have effectively infinite storage, um, you know, at, at the scale of these sorts of sessions, but you don't have infinite compute. Um, and obviously, you know, it makes intuitive sense that even if you have a million sessions in your backlog, that doesn't, uh, mean that you have a million times, uh, X amount of compute going. So you want that same sort of model for your company as well. So in

[14:20](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=860s) your company, you can think of each, let's say, Slack thread as another session. And again, you have this sort of infinitely growing backlog of sessions. You can't just have each of those holding some amount of compute, even if that's a small amount of compute forever. Um, and the most natural analog for taking something that's running on your local machine and putting it in the cloud is just sort of a persistent, always-on VM. And this is actually what some, uh, if you, you know, want a hosted [unclear] or a hosted Hermes Agent, um, some of

[14:50](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=890s) these personal, uh, agent use cases actually do have this model where you have an always-on VM. And that does somewhat work for, uh, personal agent use cases because you're still sort of bounded by a single person's workload. Um, so you have, you know, maybe five, ten things going on at any given time. Um, but at a company scale, you would need a sort of massively over-provisioned, uh, unit to sort of handle the workload that we'd, we'd be working with here. Um, and at the same time, there's certain, like, times of

[15:20](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=920s) day, nine AM, ten AM, where there's a lot going on, but maybe at one AM, there's nothing going on, and you sort of want to spin down and not have any compute. Um, so for eve, the execution model is all built on workflows, um, and serverless compute. And I'm not gonna get too, too into the details here because this is a whole, uh, technical,  uh, journey here. But, uh, at the end of the day, a workflow is fairly simple. You know, it, it's a log of events, uh, that are happening. So you can say, "Hey, I'm about to start this step."

[15:51](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=951s) Then you start the step. Then when the step completes, you say, "Okay, I finished the step, and here's the output." And you have that, you know, saved in a durable way. You know, you have, uh, database-style guarantees on what gets written. Um, but what that means is that you're not locked to a single process. Any individual step can, can die and then start again on a completely different machine somewhere else in the world. Uh, and this, uh, means that not only are we resistant to crashes, but we can also just sort of release all of our compute. Um, so in this flow, we,

[16:21](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=981s) uh, I, I send a message. That webhook arrives in, in workflow land. It spins up some compute. That compute says, "Okay, it's time to call the model. I'm gonna read something. I'm gonna call the model again." And then, oh, I realize that I require, uh, approval for this. And at that point in time, the system knows, "Hey, there's nothing else I can do right now. I'm just waiting on a person. I have no reason to stick around." And so it spins down, it releases all of its compute, and now what-- all we have of the session is this sort of log of events. Very, very similar

[16:51](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1011s) to that log of events that you have on your local machine, but now it's in the cloud. Then, you know, many days later, someone replies. Uh, they go ahead and click the button. That wakes the session back up, pulls all those events out of storage, runs through, and it says, "Okay, here's the next thing I need to do." And again, if something crashes, that's all fine.

[17:12](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1032s) And that's how that works. So, uh, this, this doesn't quite fit in my, uh, in my narrative style, but just to, just to really, like, hone in on that point. So how do, how does that sort of work? What is the execution model here? What does compute look like? Um, and I'm not gonna get too into the details, but one, um, potential way that you could do this that I would not recommend is using sandboxes directly for everything. So a sandbox, uh, has some of the properties that we like. You can sort of spin it up, and then when you're done, you can spin it down,

[17:42](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1062s) and it releases all of its compute, but all of its state is still there. So you could, in principle, have your agent loop in here. Uh, you add all your tools in here. Um, oh, I, I have a meeting.  Let's skip that one for today. Um, you have all the code that the model might run, so if it's doing, like, Python scripts, Bash scripts, whatever, that's all happening in the sandbox. And you also need your credentials in here in order to be able to communicate with the outside world. Um, and so again, this has some of the properties we want. It can spin down

[18:12](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1092s) when-whenever we want. Um, it, it doesn't hold any compute. Um, but the probably biggest issue here is that your credentials are now in the same place that your model is running your code. And, like, we've all seen our coding agent spit out, you know, a hundred-line Bash commands, and they're doing something there. And even outside of the, the, like, okay, my agent has gone evil, there's a lot of reasons that an agent might end up parsing that credential file. Sometimes they're just really persistent. They try to do something with the regular tools you gave it to them,

[18:42](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1122s) and they say, "Oh, this isn't working. Oh, there's some credentials over here. Let me try those." Uh, and then sometimes it's just an accident. They- they're reading a bunch of files, they accidentally see a secret, and now that's off in the cloud somewhere, and you have to rotate everything. So this is really, like, not a secure, uh, way of doing things and highly recommend not doing it. Um, so the better model, and this is where sort of the industry is converging on, is separating the, the harness from the compute layer. And, you know, sometimes you hear this as like separating the hands from the brain.

[19:12](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1152s) So the brain is the host process. It has that agent loop. This is where all of the, you know, serverless functions are running, um, and it has access to the credentials. But whenever it needs to, you know, run a Python script, run a Bash command, if it needs to clone a repo, all of that is happening inside of the sandbox. And so the communication layer is it's sending commands to the sandbox. The sandbox, uh, will send results back. And that means that whatever Bash command it's running, there's no way for that to expose the credentials. The, the functions that it's running have no

[19:42](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1182s) access to that. Of course, you could write a tool that, uh, you know, prints out your credentials, uh, and that, that would expose them. But that's a much harder mistake to make than just, uh, hoping that the, the model doesn't look at your creds. So-- Oh, and, uh, you can obviously customize all of the sandbox behavior, right? So you can have, uh, network policies to, uh, prevent it from looking at anything except GitHub, for example. Um, and you can, uh, customize essentially the image of, of what it's running on.

[20:14](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1214s) Uh, and then, so I mentioned before, but, you know, once you get to a certain level of success with your framework, you start having people relying on it, and you can't just sort of willy-nilly. Like, on, on your local machine, it's totally fine if you mess around and slop up with your harness. You add a new tool, it does something bad. Like, who cares? You, you just go and fix it. Um, but once lots of people are relying on it and lots of people are contributing to it, it becomes way harder to sort of keep things in line. And, um, even really subtle things can, can cause

[20:43](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1243s) issues. The, uh, agents are very non-local and sort of non-deterministic, and so the sorts of things that can cause problems when you're doing regular code, um, are sort of different class of problems than what can cause problems, uh, when you're adding new tools and skills. So, for example, you might have some workflow that's working great. Uh, you have a finance metric skill, and it's answering questions really well, and someone comes in and adds a new skill. Um, it says it has a description that might be overly zealous that says, "Hey, use this in, in these cases,"

[21:13](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1273s) and the model latches onto that. And while the skill itself might be correct for certain workflows, the way it's using language is different than the way the company expects. And now you've added, uh, a skill in one part of the code base, and it's, it's influenced something elsewhere. And this is something that it doesn't even need to be that direct, right? Even just the number of tools that you add into your, uh, harness can really influence the quality of the answers. If you have a, a 10-tool harness and it's working great, and you add 50 more tools, that might just ruin the

[21:43](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1303s) workflows of those first 10 tools because you're bloating the context. So the best way of, of handling this is testing, essentially. Um, so eve has first-class evals here, and you can essen-essentially, uh, spin up, uh, sessions, uh, within the, the bounds of the eval and then make really, uh, uh, precise declarations of what should be happening in that session. So you can say, "It should have loaded this skill. It should have used this tool." You can use LLMs as a judge to say, "Hey, the session should have gone this way."

[22:13](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1333s) Um, and all of that really helps keep things in line, and we use these really heavily internally to, to make sure that we are not breaking things when we make even really large changes. So just sort of, uh, summing up. Um, eve handles a ton of individual things, uh, for you, and these are all sorts of things that you run sort of headfirst into when you think, "Okay, I have this simple thing that's working. How do I get it up there?" And a lot of these things are things that you just won't have to think about.

[22:43](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1363s) Um, and on the, the other end, Vercel is handling a lot of these with built-in abstractions, and a lot of these are open source frameworks, um, or you can sub in your own. There's no, uh, you can absolutely self-host eve. Um, you just get good out-of-the-box behavior if you host on Vercel. So let's, uh, actually just get into building things. I, I am, you know, mildly worried about the internet situation. Um, but if people want to go here, or you can just type in the, the URL, uh, that'll pull up a

[23:13](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1393s) guide. And the most important thing, uh, to get started with is, uh, there, there's a link there for, uh, free credits. So get on that. That, that might take a minute or two to get approved. Um, but while people are getting set up there, uh, does anyone have any questions?

[23:33](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1413s) Oh, yes.

[23:35](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1415s) What do you use for sandboxes?

[23:37](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1417s) Uh, we-- Well,  we use Vercel sandboxes. Uh, so you know that, that's the company line.

[23:51](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1431s) Yeah.

[24:07](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1447s) Yeah, that, that's a good question. So, um, you don't need to use, uh, AI or the AI Gateway, uh, from, from Vercel. You definitely don't. You can use, uh, your, uh, API keys from other, uh, model providers for sure. The, the one thing is, uh, Anthropic in particular is fairly, uh, par- you know, particular about, uh, using subscriptions, um, directly. Uh, I, I think it's a little bit more, uh, kosher with, uh, OpenAI, but I, I don't wanna get anyone's account banned by

[24:38](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1478s) You know, using subscriptions. But i-if you're using it locally, uh, so you can set this up locally, you can definitely, uh, log in with, uh, uh, OpenAI, A-OpenAI and use your, uh, subscription there. Um, yeah. Yeah.

[24:54](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1494s) Like evals do just like test the model behavior or the agent behavior, or just they also, uh, test the environment, for example, how it behaves in Slack?

[25:02](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1502s) Yeah, that's a good question. Uh, so it's-- With the evals, are you, uh, just checking the, the model behavior or the agent behavior, or are we also, you know, testing the presentation layer? So, so what Slack looks like. Um, the answer is it's, it's just the model and the agent stuff, and we have separate, uh, testing environments for the Slack behavior. Slack-- Hmm?  Yeah.  We, we have our own Slack simulator, essentially. Um, so, you know, we have preview deployments on every PR, and that'll spin up an environment

[25:32](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1532s) that looks somewhat like Slack and has all of the sort of Block Kit interactions. Um, it is fairly custom. I, I wish there was a, a easier answer. No, not, not yet. It's, it's a little, uh, you know, everyone has their own, uh, vibe coded stuff.  So it's, it's not, like, at the quality that we would share that out right now.

[25:54](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1554s) Do you know how well it works with the Teams or other integration with that or something?

[25:59](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1559s) Yeah, yeah. So, um, we do have a, you know, integration with Teams. So I'm, I'm gonna, like, walk through the, the Slack installation, but we have a very similar thing with Teams. Um, and it works well. Uh, you know, the, the presentation layer stuff is probably, like, slightly less refined, but all of the interactions work, work great. Um, and that's fine. So-- But it's just the out-of-the-box behavior might not be as, like, flashy or, or, uh, pretty. But yeah.

[26:29](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1589s) Let me, uh, let me spin this back up. Um, so is anyone, uh, having trouble with the, the technical side? If so, Ben can come around and, and help. Um, and, uh, while he's doing that, I'm just gonna get started. You, you can all sort of follow along with what I'm doing, uh, or, or do your own thing. There's a lot of, uh, you know, potential ideas, uh, in the guide. Uh, but I'm just gonna start from the beginning and get through the, the Slack installation and all that. So

[26:58](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1618s) npx eve@latest init. And then I would recommend calling your project, uh, something with your name in it, uh, if you wanna add to the, the-- add your bot to the Slack channel, 'cause it'll share the name of the project, so you can keep track of it. So I'll do aie-owen. And depending on the internet, we'll see how long this takes to install.

[27:30](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1650s) All right. So yeah, when you do this, you'll get dropped into eve's, uh, TUI environment. Um, and eve dev has sort of self-modification enabled, so you're able to just sort of type into here like you would with, you know, your Pis, your Codexes, et cetera, of the world. Um, so just to demonstrate that, can you add tool that converts from C to F? 'Cause I don't wanna type those and spell them wrong on, on stage.

[28:02](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1682s) And it'll, uh, delegate to its, uh, you know, self-modification subagent. Um, that'll cook for a little bit. Um, I'm also gonna-- So it defaults to GPT-6 Luna. Um, I'm gonna treat myself to Opus 5.5 today. So you can type /model and change the model. We'll just do medium. We're not gonna be too greedy. Um, okay. So it's added its tool. Um, so what's, uh,

[28:31](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1711s) sixty-five F in C?

[28:37](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1717s) And, uh, oh, it  Celsius to Fahrenheit only. Okay, fine. What's, uh, twenty C in F? You always get what you ask for with these things. Okay, now I used its tool. Perfect. So let's, let's do something a little more fun. Um, so you can type /add, and this will bring up all the things that you can add. These are all sort of the, the integrations that we have. So I'm gonna add in Slack.

[29:07](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1747s) And so it's gonna go ahead and scaffold things. And then I'm gonna go ahead and set up Vercel Connect.

[29:16](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1756s) And you probably will have some more, like, login screens. I've, I've sort of already logged in on this, uh, computer, so it's a little easier. Um, and I guess I will use internal playground for this.

[29:35](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1775s) And we take some time to create our project.

[29:45](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1785s) And it will bring up this, uh, this thing. You should choose the, uh, the demo workspace as the, the one to join. Let's see. What do I have here? So vercel-aie-demos is the Slack that, uh, the guide has a link for, and we're gonna allow that.

[30:08](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1808s) And it has sort of preselected all the scopes that it needs to do its job, so you don't need to mess with that at all. We can go ahead and continue. If you want to add a fun, uh, profile picture, you can do that now. You can do it later if you want. Um, but I'm just gonna be lazy and create my connector. All right. So then if I can pull up. There we go. Um, and so now we're almost done. So if we want to talk to this bot in Slack, all we need to do is just deploy it, and we can deploy to prod. And once we

[30:38](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1838s) do that

[30:41](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1841s) We should be able to see it in our actual Slack workspace. And look at all these people joining. That's amazing. Um, uh, you do need a-- Oh, yeah, this is actually a good place to put, uh, questions. You need a credit card, not to pay money, but just for fraud prevention, uh, I believe. Maybe Ben can confirm that, uh, if you're running into issues. But yeah, if it's, if it's complaining to you, that's, that's probably what's going on. Um, so let's see. How's my

[31:12](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1872s) bot doing? Okay. It deployed. So if I go ahead, and I'll do here @aie-owen, uh, what's twenty C in F?

[31:26](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1886s) You can add them to the channel, and my guy's thinking. It's a hard problem, so that's why I used Opus 5.5 for this  but there we go. Um, so we have that there. Obviously, that's, uh, not the most exciting demo ever. Um, I'd love for people to get their, their bots in here and, and start doing whatever they want. I'm gonna go ahead and, uh, just start doing some random stuff. I had this idea for... I, I haven't tried this out yet, so hopefully it all works.

[31:56](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1916s) But a little, uh, flag, uh, quiz where, uh, it, it goes and shows me an emoji of a flag, and we can all, uh, guess what flag-- what country the flag is from. Um, but I'm just gonna start cooking in, uh, in the eve chat here. You can use your local coding agent to, to modify stuff if you want. Like, if you, if you wanna use Cloud Code, that'll work totally fine, but I already have this open, so I might as well use it. Um, so yeah. Uh, let's add a Slack flag

[32:26](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1946s) emoji quiz. I want you to show me a flag emoji, uh, of your choice, and then use the ask question tool to give me a few options. Uh, keep track of who responded in some state and render that at

[32:56](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=1976s) the end of each question. Um, each should have four choices. Make it hard. Let's see. So now we get the most fun part of, uh, any, uh, AI demo, is we just wait for it to do all my work for me. Um, and it's very likely that this will not work first try, of course. Um, you know, I, I sort of just slopped out a, a very, uh, high-level idea.

[33:26](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2006s) But it's able to sort of read all the docs that we have. Um, and it's-- So we, we ship the package with the bundled docs inside of it. It's able to just go and, and page through those and, and look at it. Um, and so it does a better job than you might expect, um, on some of these very poorly phrased things. Um, and yeah. Anyone can, anyone can talk to my bot.

[33:55](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2035s) Well.

[33:59](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2039s) Anyone running into technical difficulties?

[34:04](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2044s) All right.

[34:14](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2054s) Sorry, what was the question?

[34:22](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2062s) Yeah. Yeah. So what's going on here is high level-- You know, just from the beginning of the demo, we went and installed, uh, the eve package that brings up, uh, a local TUI that you can talk with your sort of baseline eve agent that has nothing installed, um, no special tools, no special channels, all of that. Then we can talk to that sort of baseline agent locally and say, "Hey, I want you to get more, um, you know, skills. I, I want you to have a tool to do this." And it's

[34:52](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2092s) able to modify its source code sort of on my machine in order to do that. Then we can set up a channel, so a new way for us to talk to it. So that's the /add channel/slack. And we go through the credentials. We, we get it hooked up to, like, actual Slack in the world. And, uh, now we can add that bot. Um, and then, uh, from there, the, the, the, the last step, once you, like, add the channel to being able to talk to it, is the deploy step. So we are sort of pushing up

[35:22](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2122s) to Vercel's cloud, um, and now there's sort of serverless functions up there that have all the information that they need to, to execute our bot. Um, and all the webhooks are set up through the connect flow so that when I type in Slack, it's able to wake those, those, uh, functions up. Um, and so now I've-- It's done something. I mean, I'm just gonna not read this right now.  But whenever it makes a change on my local machine, in order to see those changes carried out in the real bot, I, I need to deploy it. So I can go ahead and

[35:52](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2152s) do that.

[35:57](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2157s) And I'll, I'll read this now and see if it's on the right track. So...

[36:05](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2165s) Okay. It's promising.

[36:13](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2173s) Okay.

[36:17](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2177s) Let's, uh, let's just see what happens.  You know, you never know with these things. It could have just worked. So @aie-owen, can we do a flag quiz?

[36:37](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2197s) All right. Well, this looks promising. Um, that's not that hard I think that's Romania.  But if anyone wants to, uh, hop in here, ideally, it should be able to, uh, keep track of, uh, the individual people that are answering these things. Um, oh,  that was hard. Well, you know, that's, that's not too bad. Yeah. Give me another one.

[37:04](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2224s) Man, what's Romania then? Anyone know?

[37:07](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2227s) [unclear]

[37:09](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2229s) Oh. Oh.  Oh, classic mistake. I'm, I'm used to our ambient listening. Um, so in order to get a response in a thread, you do need to tag it again. That's something that you might want to change if you wanna ask your, uh, local agent to, to change your bot. Um, you can ask it to do ambient listening. Yes, please.

[37:40](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2260s) That's, that's Indonesia, right, guys?

[37:47](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2267s) I'm unreasonably invested in this. Oh, no. Okay. They, they made it too hard, but  we're good. Um, oh, my, uh, my font size decreased. Um, so instead of getting embarrassed by my flag knowledge, let's, uh, let's add something else. So another cool thing is, uh, approval policies. So you can make it so that, uh, in-- before running a tool, uh, it needs a human approval. So let's-- Oops. Let's take that,

[38:18](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2298s) uh, uh, temperature conversion tool and make it, uh, require human approval, 'cause you can never be too safe. Um, and just to emphasize this, when you add an approval policy, this is not something that the, the model has any control over. It says it sees a tool, and it says, "Okay, I'm gonna call this tool." But it has no, um...

[38:48](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2328s) Yeah. It's, it's working. Um, it has no ability to bypass that approval in any way. Sort of at a framework level, uh, it needs to, before it makes any progress, get that human approval. Um, and this is something that's really important to us because, you know, as, you know, all of these sorts of, uh, attacks keep happening, you really don't want, um, some, you know, again, rogue agent just being able to do whatever it wants and, and making mistakes and exposing credentials, um, et cetera. Or, or even just, uh, not even

[39:18](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2358s) credentials level. Like, a-again, if you have some ability to deploy or make changes, uh, to production services, uh, you, you really wanna make sure that people are approving those, and it's not just the, the whim of, uh, an agent one day. Um, so let's go ahead and deploy this and, and see what happens.

[39:41](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2381s) And that'll take a little bit.

[39:46](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2386s) Oh, well. I'm,  I'm clearly not the flag expert in this room. How's everyone doing here? And you should, uh, ideally be able to join someone else's thread. So, uh, let me, let me, let me go ahead and... All right. Give me one.

[40:02](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2402s) And I can go and, and fail here.

[40:06](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2406s) Also, it probably has deployed by now. What's twenty C in F?

[40:14](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2414s) Oof. Is that Senegal?

[40:21](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2421s) I'm nervous now.

[40:24](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2424s) All right.  We're, we're back in business. Um, so now I think it should have been deployed at this point. And, uh, yes. So we, uh, require approval here. And, uh, to be clear, right? Like, we didn't have to have any custom logic in terms of exactly how it's gonna render this. We could if we want some, you know, fancier rendering, we could do that. Um, but we can see what the tool input was, so we know what we're approving. And I can go ahead and say, "Yeah, you can, you can do that." And now that sort of releases the, the,

[40:54](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2454s) um, model to be able to do that. So that's where we're at. All right.

[41:03](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2463s) Does anyone have any questions before I make some other random changes?

[41:08](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2468s) By far, I like-- Do you feel, do you feel [unclear] third party support or [unclear]?

[41:24](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2484s) Yeah, no, that, that's a really good question. And yeah, I've, I've-- So the question was basically, uh, when you're actually developing these things, do you just sort of deploy and, and, uh, check in, in prod, or can you test things locally? And yeah, I, I've been sort of lazy here and just, uh, slap-slapping things out to, to prod. But yes, uh, so for example, um, all of this sort of approval flows, et cetera, um, that, that you're seeing in Slack, those, those apply to any interface, right? So beyond just my, my, uh, local TUI and Slack, you can

[41:54](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2514s) have any number of channels that are interacting with the same underlying agent. So I could whip up a, a web interface that is doing the same thing. Um, and we wanna make sure that all of those are, are working the same. Um, and so to that end, the, the whole credential system and, and understanding, uh, approvals, et cetera, that's not something that's specific to Slack. That, that also happens, uh, locally. So if I, now that I've made this change, say, "Hey, um, uh, can you tell me..." Let's do a different

[42:24](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2544s) number in F.

[42:29](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2549s) We'll have our own, like this channel's version of an approval prompt that, that we'll go through. Um, and also, I, I mean, manual testing is one thing, and if you're in this sort of loop, that's a nice and convenient way of doing things. But in reality, when you're, you know, working on a real production system, generally the, the sort of flow that we use for our, um Uh, for our internal agent is you start off with sort of unit tests for the things that are unit testable. We also have lots of evals, uh, for

[42:59](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2579s) testing these flows. So you could set up an eval that is basically just saying, you know, start up a session, send that prompt, can you tell me, uh, 15 C in F? And then checking that it, uh, A, calls the tool, and that B, that there is an approval, uh, requested. Um, and then finally, we have that sort of like third tier before production, where you have our sort of simulated Slack environment. Um, and I mean, it's a bit easier if you have a, a web interface, right? Because preview deploys are a thing, and you can like interact with the

[43:28](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2608s) actual app. Um, but with Slack, you know, you can, you can get away with, uh, simulation. Um, so yes, you, you don't just, uh, toss stuff into prod, uh, in, in our regular day-to-day work.

[43:42](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2622s) So your example [unclear] if you have a sort of a serverless function [unclear] sandbox running, um, parallel or in places maybe. But I feel that nowadays you do have a [unclear] sandbox [unclear]. Is that something that you guys are also kind of building [unclear] or, um, is this also [unclear]?

[44:14](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2654s) Yeah, yeah. So it's, it's a good question. So the question is, uh, you know, some people are moving towards-- I, I had a slide, actually, if I can go ahead and find that. Um, here we go. Um, some people are moving towards a world that's sort of shaped like this slide. So you have this sandbox. It, it's sort of everything about your agent. Um, you spin it up, you have your agent loop in there. That's, that's the thing that's listening to new replies. Uh, it's got all the tools. Um, we,

[44:44](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2684s) we personally think this is just not a secure model, um, and it, it leads to a lot of issues. Um, also, I do think that there's certain, uh... It, it's also just sort of a more expensive model. Um, there's a lot of turns that you take that don't require the-- a sandbox at all. Um, so if you just send a message to the model and say, "Hey," like, uh, you know, e-even one of those tool calls where it's like, "What's, uh, this?" Uh, like convert temperature. That doesn't require a sandbox at all. You don't need persistent storage or anything like that. So you can spin

[45:14](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2714s) up a very lightweight serverless function without waking up this big, you know, snapshotted image, um, and dealing with that. It's also, y-you know, because you're not dealing with that, it's also a lot more performant. Um, so we, we do strongly believe that this is a, a better architecture here, and I've, I've no, uh, plans on, on changing that. Um, the sandbox is really important, of course, for the agent, but it's-- like we, we think it doesn't need to be everything.

[45:41](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2741s) Um,

[45:43](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2743s) any other questions before I continue, uh, slopping it up?

[45:49](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2749s) Also, yeah, how is, uh-- Has anyone been able to, uh, get through the, the gauntlet of internet plus, uh, maybe getting credits and, and get a bot in here? Perhaps not. Um, but that's all right, you know? Um, okay. So

[46:08](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2768s) first of all, let's, uh,

[46:12](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2772s) let's go here. What else should we do? Let's, uh, let's do something that requires, uh, two approvals. Um, so something that, uh...

[46:23](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2783s) Or, here, let me, let me get, uh, inspiration from my own, uh, slop here. Um, okay. So let's, uh... Oh, let's do ambient listening, uh, 'cause I think that one's, uh, important. So right now, uh, when I type a message in a thread, the agent doesn't respond until I, uh, uh, mention it with

[46:53](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2813s) an @. Let's change this so that it runs a, a model call to determine if my response is relevant. Uh, let's do that.

[47:14](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2834s) Oh, Exa Search. All right.

[47:18](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2838s) That's what I get for being on, on Vercel. Um, let's, uh, clear. All right.

[47:28](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2848s) Do, do, do.

[47:32](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2852s) npm run dev.

[47:39](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2859s) All right. Now I try again. Um, let's make it so that, uh, when I make a response,

[47:51](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2871s) I got my open enrollment happening. There we go. In a Slack thread, uh, we run a model call to determine if we should, uh, respond or not, instead of requiring a, a bot mention.

[48:13](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2893s) Oh my goodness. All right. So live demos are like this. I have no idea.  I think we, we lost access to, uh, Exa Search, which is, is causing problems. Um, oh, I, I know exactly what to do.

[48:28](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2908s) Thanks. Remove the web search tool from this agent. Mark it disabled.

[48:45](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2925s) Oh my goodness.

[48:47](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2927s) Try using Claude.

[48:48](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2928s) Yeah, right. Oh, man. Let's, let's, let's give Pi a try. Oh, man. And let's remove the web, uh, search tool from this agent. And if this doesn't work, we perhaps will just, uh, chill for a bit.

[49:23](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2963s) Does anyone, uh, have any questions while I'm

[49:29](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2969s) just waiting?

[49:31](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2971s) And while I'm at it, take a look at this

[49:39](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2979s) classic, uh, engineering move these days.

[49:48](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2988s) All right.

[49:54](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2994s) Okay.

[49:59](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2999s) We're back in business. All right.  Now, please, uh, make it so that-- I should have just copy-pasted this. Uh, Slack thread replies get a bot reply if they are relevant. Use a model call to determine relevance, um, instead of just bot mentions.

[50:31](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3031s) Okay. We're  we're gonna be stuck for a bit, and that's fine. But yeah, uh, is, uh, anyone, uh, any closer to getting their bot in Slack? Are people, uh, hitting roadblocks or just, uh, chilling and, and sitting back?

[50:51](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3051s) All right.

[50:54](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3054s) Ben, what is the, uh, what are the set of technical issues people are running into?

[51:08](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3068s) Yeah. That-- Okay, let's

[51:14](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3074s) switch the search provider.

[51:26](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3086s) But the most important thing here, out of everything, is that you all get your fifty dollars of free credit, 'cause I'd, I'd feel very ashamed if  that part didn't go through at least. 'Cause you don't have to use that for this. Uh, you can just, uh, use those tokens for, for whatever you choose. Um, so let me, let me actually just pull that up. Um, the, the guide here does have, uh, the instructions for getting that. Have people been able to, to go through that flow? Has th-that been getting approved generally? Perhaps?

[51:58](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3118s) All right.

[52:01](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3121s) But yeah, I've got like five minutes left and, uh, you know, we can pray that that Exa survives. Um, let's see. Do, do, do.

[52:17](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3137s) Okay.

[52:19](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3139s) I see, I see.

[52:35](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3155s) And we're just copy-paste coding at this point.

[53:01](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3181s) Oh, boy. Yeah. I'm  I'm scared to check this, uh, Slack. I, I suspect that there's an incident going on there. All right.

[53:12](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3192s) But I'd really love to do another flag quiz, you know? And one more. But I think this will run into that. Yeah. Yeah, yeah.

[53:24](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3204s) Audience: Those kind of, uh, error, 'cause I also get them sometimes, uh, in Vercel production agents.
Presenter: Yeah.
Audience: I have to catch them and not let it display to users.

[53:32](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3212s) Yeah. No, that, that is a great call. And, and essentially, yes. Um, uh, so we, for example, are, you know, halfway through transitioning the, the Vercel Agent, so the one that, that people interact with, um, over to, uh, eve. You know, it sort of predated eve as well. Um, and yes, we, we basically have to be, you know, pretty careful about, you know, catching any error and, and, uh, rendering those, uh, like in a way that, that makes sense. Um, also, our docs agent

[54:02](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3242s) is, is running on eve, and, and so we, we have this. And the answer is basically yes. You, you sort of wrap the responses. If there's an error, you don't forward it. Um, even just, uh, the, the text, like you don't wanna be like, "Oh, I hit an error and couldn't do this." Um, so you wanna have sort of a layer in front of the agent. Uh, so like for toy demos, right? Or, or if it's just in Slack, you know, it's okay. I mean, it's not the ideal user experience to be reading these, these sorts of error messages. Um, but yeah, if, if you have a customer-facing

[54:32](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3272s) thing, you, you really wanna be doing better there.

[54:36](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3276s) Cool. Well, I mean, I, I, you know, I'm sure my colleagues are on the case. Uh, but  I, I don't really have any other, uh, content here. Uh, I, I'm happy to answer more questions, uh, or we can try to get to lunch a little early and beat the crowds.

[55:05](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3305s) Mm-hmm

[55:06](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3306s) How do you store those [unclear]?

[55:11](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3311s) Yeah, yeah. So that's, that's a good question. It's, it's basically how do we store the session information, right? So we might have really old, uh, Slack threads, and someone might come to that, you know, weeks, a month later, um, and we wanna be able to kick off, uh, where we started. Um, so that's not actually sort of separate at all from the durability layer. So the, the storage of the session information is part of the, the compute primitive that we're using. So that's, that's the Workflow SDK. So how that works is, you know, every step that we

[55:41](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3341s) take, it's going to, um... at the beginning it'd say, "Okay, I'm gonna start this step." And when it finishes that step, the output of that step is recorded. Um, and there's a lot of places that that exact trace can use. So the Workflow SDK is, is open source. You can, uh, you can have a Postgres provider if you wanted, and it's just storing logs in Postgres. Um, or, you know, on Vercel, it's using Vercel storage. Um, but at the end of the day, like we're not sort of storing it as a Slack

[56:10](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3370s) conversation. We're sort of storing it as, as inputs, uh, in a more opaque way.

[56:20](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3380s) Yes. Yes. That's right. So, so basically everything is stored, um, all, all the-- e-every single bit of the state, it needs to be stored in a durable way because the, the process can die at any point. So any-anything that it's using to show us, we need to have that somewhere. Um, I think you were first.

[56:38](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3398s) Yeah. Is there a way to remove those traces? Because like if you deploy to, I don't know, Europe or Central Europe, some users might want to own their sessions and pages, and I didn't see that being available in Vercel dashboard.

[56:51](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3411s) Yeah, it's a, it's a good question. So, uh, yeah. Is, is there a way to, to delete those traces? Um, so the first thing I'll say, not directly related to that, is they're all encrypted, uh, at rest, and so it's not like we're just storing plain text in a way that we can access or anything like that. Um, but in terms of deleting, um, there, there are ways to delete sessions. I mean, I-- we probably don't make it the, the most obvious. Um, it's the sort of thing that is available through the API at somewhere. Um, but a-at the end of the

[57:21](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3441s) day, each session is a workflow run, um, on the dashboard and, and there are endpoints to sort of delete workflow runs. Um, but yeah, I'm not actually sure how that, that looks in our UI right now, and I'm, I'm sure it could be made way easier.

[57:36](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3456s) Huh. Yeah. Okay. I, I will, I will need to look into that. Yeah. But that, that, that does make sense, and that's a, that's a good point. Um, and you had a question?

[57:45](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3465s) Um, in, in your, um, example, you were saying that it's a good practice to [unclear].

[57:54](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3474s) It

[57:57](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3477s) totally makes sense. But sometimes there is a, you know, [unclear] inside the sandbox that requires [unclear].

[58:05](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3485s) Mm-hmm.

[58:06](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3486s) So we, um, [unclear] in place while the sandbox will be used. Yeah.

[58:21](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3501s) Yes. Yeah. That, that's a great question. So the, the question is basically, okay, like th-this model is, is great in theory, but sometimes you do want to just be able to, you know, run code that, that can do things that, uh, require credentials. And yeah, the, the sort of state-of-the-art here, um, and we're, we're working on sort of the abstractions to make this simpler, is essentially you have a perimeter around your sandbox, sort of a proxy API that, uh, whenever you make a call to, let's say,

[58:51](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3531s) GitHub, right? So you wanna have credentials for GitHub. That's a really common use case, actually. Um, how do you do that in a safe way, right? Like the, the agent can't just do like GitHub whatever, because in order to do that, you need credentials on the machine. And so what you do is you can set up a sort of proxy layer. So whenever it makes a call to, um, what it thinks is GitHub, it's doing an unauthenticated call, and then that proxy layer, which is completely outside of the sandbox, is injecting those creds. Um, so the model has no way to like influence directly

[59:21](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3561s) those creds or, or get those creds, but it's still able to make those calls. Um, I mean, that's sort of the dream that we want, like everything to work like this, but it's obviously easier said than done. Like, not every, uh, service can be sort of operated that way, and there, there's a fair amount of, uh, custom stuff that you need to do. But I think that's sort of the, the dream that, that we wanna work towards for everything.

[59:47](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3587s) All right. I think I'm just out of time now. So unless there's any final questions, can just, uh, wrap it up.

[59:56](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=3596s) All right. Yeah. Thank you, everyone.
