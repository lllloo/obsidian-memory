---
title: "Dashboards Are Dead — Sarah Simionescu, Composio"
description: Composio 的 Sarah Simionescu 說明把工作搬進 agent 不只要接 MCP：工具要找得到、相依要清楚、資料不塞滿 context
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/YiFqcu9YA38-dashboards-are-dead
published: 2026-10-04
tags:
  - ai-agent
  - mcp
---

> [影片](https://www.youtube.com/watch?v=YiFqcu9YA38)，上架日以台灣時間計。場次：AI Engineer World's Fair 2026（2026-06-29 至 2026-07-02）。AI Engineer 官方閱讀頁由 defuddle 轉存，導言與 Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-622c2b911314d6ff21dd&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Sarah Simionescu explains why moving work into an agent requires more than an MCP connection: tools must be discoverable, their dependencies must be clear, and data must move across apps without filling the model’s context.

![](https://i.ytimg.com/vi/YiFqcu9YA38/hqdefault.jpg)

## Slide chapters

18 slide and demo groups · Timestamps are approximate.

![Datadog login page in a browser.](https://assets.ai.engineer/sites/aiecode2025/sha256/fdcb6e5b374fbbd81e11d0e393a42f616fd6d56a8ff40e0c8b084a21f269093c.webp)

Logging in to Datadog 0:23 After six months of using Datadog every day, Sarah finds herself logged out when a coworker asks her to look at an alert.

![A pipeline dashboard with execution, failure, and duration charts.](https://assets.ai.engineer/sites/aiecode2025/sha256/7d37fdf0c50d498047fcabf61dc3e8d5c4db0009f855ed406cba4d34ab693351.webp)

Datadog dashboard 0:33 After a coworker asked about an alert, Sarah opened the dashboard and froze: she didn't know where anything was. She had used Datadog every day for six months without opening it.

![A dashboard behind a breaking-news banner declaring the dashboard dead.](https://assets.ai.engineer/sites/aiecode2025/sha256/5ecb7750f059652f75573765b6b8dc4e49198d3df0cdb5a0bb325ee5717b49ad.webp)

The dashboard is dead 0:58 A breaking-news banner declares the dashboard dead over a Datadog pipeline view. Sarah says she had used it every day without ever opening the dashboard, and argues that its demise is good news.

![A film still of a man asking what happened.](https://assets.ai.engineer/sites/aiecode2025/sha256/4409ae80a3684359ceaea77aef070ea575e717a4b0cdbcb012a44d5012928d16.webp)

What happened? 1:17 Simionescu begins a postmortem on how dashboards got to this point.

![A Slack notification reports an error while searching.](https://assets.ai.engineer/sites/aiecode2025/sha256/2acb26a4216b67263134c7955de8b4ebff773ef1cf93d96ae48c7edc9d15536a.webp)

A search error report 1:23 In Simionescu’s 2022 example, a search error reported on Slack would send her through five tools: Slack, Datadog, PostHog, VS Code and GitHub.

![A GitHub pull request showing a proposed timeout adjustment and retry settings.](https://assets.ai.engineer/sites/aiecode2025/sha256/e8cc63954921b0467e1f9de12aa79f1bcc1b9571ac79f5829c69432807cfd3a6.webp)

A playground timeout fix 1:38 Simionescu traces a bug report through five tools, ending with a GitHub PR. The pictured change raises the playground timeout from 30,000 to 120,000 and adds retries, exponential backoff, and jitter.

![A list of services with examples of their different query syntaxes.](https://assets.ai.engineer/sites/aiecode2025/sha256/9d108a945de42d92c708c7e2f3fdc12e449fe1dba6548a5fdc2b9c3c28c31705.webp)

A different query language for every tool 1:53 Jira uses JQL, Slack uses search modifiers, and Datadog has its own search syntax. Simionescu says even tools claiming to speak SQL do not agree on it.

![A customer revenue question points through a dashboard to a table of results.](https://assets.ai.engineer/sites/aiecode2025/sha256/b9f5aa33053668be3a1b92dc9fa0d89ba0d34ccc303d43988d922b50789a92b8.webp)

From question to answer 2:25 A Q4 customer-revenue question passes through a dashboard to a results table, illustrating Simionescu’s view of dashboards as translation devices between people and their data.

![A revenue question above a generated SQL query with several fields and joins marked as errors.](https://assets.ai.engineer/sites/aiecode2025/sha256/62b73ceb8e7f3e58b99a411c6c49969bfa2786c27580a2bac76314cc62c41bf3.webp)

Generated SQL with errors 2:46 A click on Generate turns a question about Q4 revenue by customer into SQL with four joins. Red underlines flag the price and quantity fields, a product ID and a join that matches payment order IDs to user IDs.

![A collage of application interfaces with AI assistant buttons.](https://assets.ai.engineer/sites/aiecode2025/sha256/11adc7711e135c239b391784b33a0991be6b9a3046783deb98470e809bfff323.webp)

AI buttons across applications 2:54 Simionescu points to sparkle buttons spreading across applications, then questions whether making dashboards AI native solved the problem.

![A browser view of Anthropic’s Model Context Protocol announcement.](https://assets.ai.engineer/sites/aiecode2025/sha256/5dfbeb311217e3bbdbc1ddbe2183aff2e02def397bf0d76cab477ac5b7406a6e.webp)

Introducing the Model Context Protocol 3:04 Anthropic introduced MCP as an open standard connecting AI systems to data sources. Simionescu describes it as a communication channel: each service still chooses how to communicate with an agent.

![A photograph of numerous adapters and cables connected to a wall outlet.](https://assets.ai.engineer/sites/aiecode2025/sha256/08da41b76c9802c7291c1a376db13e6c0b2b2a4b4f6f8e46166a82552d92d597.webp)

A tangle of connections 3:43 A wall outlet buried under adapters illustrates the mess of wiring up a dozen MCP servers. Simionescu says MCP provides a communication channel, while each service chooses how to communicate with an agent.

![Two terminal panels show the same Slack formatting error under Yesterday and Today.](https://assets.ai.engineer/sites/aiecode2025/sha256/4fee0f0d6593fc79a3b0d98cb66f592f4246eec94ed8b2ae6b313cde6bd790d4.webp)

The same error yesterday and today 3:50 A Slack-posting agent hits the same link-formatting error yesterday and today, illustrating the speaker’s point that each conversation starts without memory of past mistakes.

![A context-window breakdown surrounded by connected app icons shows MCP tools consuming most of the window.](https://assets.ai.engineer/sites/aiecode2025/sha256/577f825e7bb70e2bb53b044f5c63b7cc5ed98483a19422ae5a28c7262c3c0c64.webp)

Tools fill the context window 4:10 In this example, MCP tools occupy 690.6k of a 1.0M context window. Simionescu warns that loading many tool definitions can leave agents struggling to choose the right tool or call order.

![A green radar sweep sits beside status panels indicating no target and an isolated link.](https://assets.ai.engineer/sites/aiecode2025/sha256/162d86dc5c117bbc2e985a1a46516b3bbb3bdf017689e918329703a0ebc1e13b.webp)

Isolated radar 4:29 Simionescu says each MCP server knows only its own app, leaving users to piece together tasks across apps. The radar shows a local sweep with no target and an isolated link.

![A GitHub pull-request endpoint list appears beside panels describing Composio search, connection, execution, and remote tools.](https://assets.ai.engineer/sites/aiecode2025/sha256/6c75eb2018650d5c74454cd411702520d9f5198e21edbdbb7cefd069bc588f00.webp)

From API endpoints to agent tools 6:51 A GitHub endpoint list sits beside an agent toolset: the example search plan checks refs and commits before opening a pull request, while other tools cover connections, parallel calls, and remote scripts.

![A terminal displays a ranked table of toolkit usage among ecommerce users.](https://assets.ai.engineer/sites/aiecode2025/sha256/4aa8acdc6b12451eee3206f111ad162fb92b54b6a52d03b4f4b81cba7c501d0d.webp)

Toolkit usage results 8:50 The agent combined two data sources to rank toolkits across 8,682 matched executions by 459 ecommerce users over seven days. Outlook led with 28.4% of calls, followed by Composio at 14.7%. Shopify accounted for just 0.5%.

![Title slide reading “AX is the new UX,” with the presenters’ names and roles.](https://assets.ai.engineer/sites/aiecode2025/sha256/e77bd9b88d6d6056a40a561190f7febe5853f87bf6797761a386673ec52dfb8d.webp)

AX is the new UX 8:56 The talk argues that applications should be easy for agents to use: agents arrive with a goal and tools and need to get the job done.

At a glance

### Ideas worth remembering

- Loading every tool definition into context can make it harder for an agent to choose the right tool. Composio’s GitHub toolkit alone had over 200 tools.
- Returning a plan alongside relevant tools helps an agent resolve dependencies, such as finding a Slack channel ID before querying its messages.
- Saving intermediate results outside the model’s context lets a tool build a query from the full result set. Composio Remote Workbench used saved PostHog user IDs to generate a Metabase query without loading the full list into Claude’s context.
- Making a startup’s website easy for AI to find does little for customers who want their agents to use the service itself.

01 [0:12 ↗](https://www.youtube.com/watch?v=YiFqcu9YA38&t=12s)

### Six months of Datadog, without learning the dashboard

Sarah Simionescu, whose team is responsible for the Composio dashboard, opens with an awkward discovery. She had used Datadog every day for six months. Yet when a coworker asked to see an alert and she opened its dashboard, she froze: she did not know where anything was. Daily use of the service had stopped requiring familiarity with its visual interface.

![Selected presentation frame from Dashboards Are Dead — Sarah Simionescu, Composio at 61 seconds](https://ai.engineer/api/talk-essay-media/000c5b42e8c24089eb9d94a920fd15577cfd9acd5f3b7f7a0c47f0c3006115f8)

A Datadog dashboard is displayed as the speaker describes not knowing where to find an alert.

That experience gives “Dashboards Are Dead” its specific meaning. An agent can become the place where a person asks questions and gets work done, while the applications supplying the data recede from view. The provocation comes with a joke at her own expense: this is great news for the audience, perhaps less comfortable news for someone building a dashboard.

[0:12](https://www.youtube.com/watch?v=YiFqcu9YA38&t=12s) [0:43](https://www.youtube.com/watch?v=YiFqcu9YA38&t=43s)

02 [1:18 ↗](https://www.youtube.com/watch?v=YiFqcu9YA38&t=78s)

### Five interfaces stand between a bug report and a fix

The postmortem begins in 2022, the jokingly named Dark Ages. A Slack message reports an error when searching for prod. Resolving it means reading the complaint in Slack, querying Datadog, checking the session in PostHog, changing code in VS Code, and opening a pull request in GitHub. The task is one investigation; its execution spreads across five tools and five interfaces.

![Selected presentation frame from Dashboards Are Dead — Sarah Simionescu, Composio at 91 seconds](https://ai.engineer/api/talk-essay-media/1cde16f35cea202233bc3a8db67fec600b19975666dc2a20884aa1d8617ecb12)

A Slack message reports an error searching for prod.

Each interface also asks the user to translate intent into its own language. Datadog has query syntax, Jira has JQL, and Slack has search modifiers. Even tools that offer SQL can disagree about the dialect. Redesigns add another learning cost, but the deeper burden is expressing the same investigation through several different systems. In this framing, dashboards and query languages are translation devices between a person’s question and the data that could answer it.

In the talk’s 2023 chapter, the “sparkle button” moves some of that translation into an LLM. A user asks a question, and the model writes a query inside the application. Simionescu’s joke about questions requiring more than two database joins captures her skepticism about the reliability of these early features; it is not a demonstrated technical ceiling. The user still visits the dashboard, and the generated query is only sometimes correct.

The next change is where the interaction happens. With Anthropic’s November 2024 announcement of MCP, an agent such as **Claude** could connect to a service, generate a query, execute it, and return the answer directly. The question no longer had to begin inside that service’s dashboard. But a communication protocol leaves the service responsible for deciding what tools and guidance the agent receives.

[1:18](https://www.youtube.com/watch?v=YiFqcu9YA38&t=78s) [1:48](https://www.youtube.com/watch?v=YiFqcu9YA38&t=108s)

03 [3:26 ↗](https://www.youtube.com/watch?v=YiFqcu9YA38&t=206s)

### MCP opens the doors; the agent still needs a map

Connecting a dozen MCP servers exposes a second interface problem. The agent can reach the applications, but reaching them does not tell it how to complete a task. Simionescu identifies three recurring failures in that setup:

- **Repeated discovery.** In the fresh-conversation setup she describes, yesterday’s mistake formatting a Slack link does not teach today’s agent how to do it. Skills can carry instructions forward, but those instructions consume context.
- **Too many tool definitions.** Connecting enough servers can load thousands of definitions into the context window. Composio’s GitHub toolkit alone has over 200 tools. The model may select the wrong operation or struggle to determine which prerequisite call must happen first.
- **Disconnected applications.** Each server describes its own app. A task spanning multiple apps still needs someone to connect the steps and move the relevant information between them.

The tradeoff is between supplying useful guidance and overwhelming the agent with everything it might need. More tools and more instructions can increase the search burden before any work begins. The talk’s memorable image is an agent standing in thousands of separate rooms: MCP provides entry, while the missing map contains tool selection, prerequisites, and relationships across applications.

[3:26](https://www.youtube.com/watch?v=YiFqcu9YA38&t=206s) [3:56](https://www.youtube.com/watch?v=YiFqcu9YA38&t=236s)

04 [4:54 ↗](https://www.youtube.com/watch?v=YiFqcu9YA38&t=294s)

### Search returns tools and the order in which to use them

The bug-report example returns in a 2026 mock-up. The user pastes a Slack message link into Claude and asks it to use Sentry and Datadog, find the root cause, and create a draft pull request. The mock-up depicts a fix in less than five minutes; that timing illustrates the proposed experience rather than establishing an independently measured debugging result.

Claude first calls Composio Search with three goals: fetch Slack messages, search Sentry issues, and search Datadog logs. Search returns the relevant tools together with a plan for using them. The Slack prerequisite makes the difference concrete: the agent must find the channel ID before querying messages. A tool name alone would leave that dependency for the model to discover.

Once the agent retrieves the complaint, it can investigate Datadog and Sentry in parallel while scanning the codebase. Those steps supply the evidence needed to identify a root cause and propose a code change. The observable change in the workflow is from a human carrying context through several windows to an agent carrying out a coordinated investigation and producing a draft PR. Simionescu says she did not build a custom workflow or write a skill for this task.

The talk then presents early, unreleased comparisons against apps’ native MCP servers listed in the Claude marketplace, using the same tasks and model. Simionescu reports a clear difference, but the supplied explanation gives neither numerical results nor an evaluation protocol, so it supports no quantified advantage. The proposed reason is the interface: Composio translates changing, sparsely documented APIs into operations that agents can discover and use together, building on MCP, CLI, and native tools.

[4:54](https://www.youtube.com/watch?v=YiFqcu9YA38&t=294s) [5:46](https://www.youtube.com/watch?v=YiFqcu9YA38&t=346s)

05 [7:14 ↗](https://www.youtube.com/watch?v=YiFqcu9YA38&t=434s)

### Carry a cohort across apps without carrying every row into context

The analytics example starts with a straightforward question: which verticals do users select during onboarding? Claude uses Composio Search, writes a PostHog query, executes it, and returns the distribution. The follow-up is more interesting: among users who selected e-commerce, which toolkits do they use? Here, “toolkits” means the apps used through Composio. PostHog identifies the cohort, while Metabase supplies the data needed to examine its toolkit usage.

Claude queries PostHog for the e-commerce users’ IDs and saves the results without loading the full list into its context. It then queries Metabase for the database schema and samples data to understand the structure. This separates two needs: the model needs enough information to decide how to query, while the operation needs the actual IDs that define the cohort.

Composio Remote Workbench then dynamically generates SQL containing a regex string that searches for those user IDs, again without placing the entire list in the model’s context. What moves between the systems, and what does the model need to see? The diagram traces the saved cohort separately from the schema and samples used to plan the query.

The result is a view of the most popular toolkits for the e-commerce persona, assembled from both sources in less than a few minutes as described in the demonstration. The important mechanism is the separation of planning from bulk data handling: a saved cohort can participate in a later query without every ID becoming model input. The recording does not explain the regex construction or matching semantics, so it does not establish that this method works for arbitrary identifier formats.

### A saved cohort connects PostHog to Metabase

**PostHog cohort query** cohort-data — Select IDs of users who chose e-commerce during onboarding.

**Saved user IDs** cohort-data — Preserve the query results without loading the full list into model context.

**Metabase schema and samples** query-planning — Inspect how the database is structured before generating the query.

**Remote Workbench** query-planning — Generate SQL with a regex string to search for the saved user IDs.

**Toolkit popularity for the cohort** Combine the PostHog-selected persona with toolkit data queried through Metabase.

The user IDs remain outside the model’s full context. Schema and sample queries inform the SQL that uses those IDs.

Read the diagram as text
- **PostHog cohort query.** cohort-data — Select IDs of users who chose e-commerce during onboarding.
- **Saved user IDs.** cohort-data — Preserve the query results without loading the full list into model context.
- **Metabase schema and samples.** query-planning — Inspect how the database is structured before generating the query.
- **Remote Workbench.** query-planning — Generate SQL with a regex string to search for the saved user IDs.
- **Toolkit popularity for the cohort.** Combine the PostHog-selected persona with toolkit data queried through Metabase.
- PostHog cohort query → Saved user IDs: Save cohort results.
- Saved user IDs → Remote Workbench: Use IDs without loading the full list into context.
- Metabase schema and samples → Remote Workbench: Inform query construction.
- Remote Workbench → Toolkit popularity for the cohort: Query toolkit usage for the selected users.

[7:14](https://www.youtube.com/watch?v=YiFqcu9YA38&t=434s) [7:44](https://www.youtube.com/watch?v=YiFqcu9YA38&t=464s)

06 [9:00 ↗](https://www.youtube.com/watch?v=YiFqcu9YA38&t=540s)

### The application has a new kind of user

The ending turns from individual workflows to product design. Making a landing page friendly to AI discovery does not prepare the application itself for agent use. Composio began by turning popular applications into tools for developers’ agents; Simionescu now describes requests from startups whose clients want to use their services through their own agents.

That user arrives with a goal and a set of tools. In the talk’s phrasing, it has no eyes and will not click the sparkle button. Its useful interface consists of operations it can find, understand, and combine to finish the job. The two demonstrations give that product requirement substance: expose prerequisites for a debugging investigation, and support cross-app data handling without forcing the model to read every intermediate result.

Simionescu’s forecast is that the next era favors products that are easy for agents to use. Her opening moment changes meaning under that forecast. Being lost in Datadog initially felt like falling behind; after months of accomplishing the work elsewhere, it looked more like a preview of how application use could change.

### Resources

#### Related talks

- [Beating RL With Reflection: GEPA and Optimize Anything](https://ai.engineer/talks/OA-Mc60Rboo-beating-rl-reflection-gepa-optimize-anything)
	Develops the learning question raised here: how execution traces can improve prompts and repository skills so later agent attempts repeat less discovery.

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=YiFqcu9YA38&t=12s) Hello everyone. My name is Sarah, and I have a confession to make. So I've been using Datadog every day for the last six months, and the other day, my coworker comes up to me and he's like, "Hey, Sarah, can I look at this alert?" I'm like, "Okay." So I open up Datadog, and I'm logged out. It's kinda awkward, so I have to log in, and he's, like, looking over my shoulder, and I'm, like, overly conscious about everything that I'm doing on my computer. And I open up the Data- the Datadog dashboard,

[0:43](https://www.youtube.com/watch?v=YiFqcu9YA38&t=43s) and I just froze. I had no idea where anything was, and this is actually not a knock on Datadog. The problem was I had genuinely never opened the dashboard. I'd been using it every day without ever looking at it. And so today, I wanna make an argument that sounds kind of insane, and then show you that it's obvious. The dashboard is dead, and I think that's great news for everyone in this room, except probably for me, because I am--

[1:13](https://www.youtube.com/watch?v=YiFqcu9YA38&t=73s) My team is responsible for the Composio dashboard.

[1:18](https://www.youtube.com/watch?v=YiFqcu9YA38&t=78s) Alas, how did we get here? I believe a postmortem is in order. Shall we? The year is 2022. It is the Dark Ages. Someone pings me on Slack. They say, "Hey, I get this error when I try and search for prod." I would've instantly spawned five different windows, read the context in Slack, write a query in Datadog, check PostHog for this session, uh, fix the bug in VS Code, open the PR in GitHub. That is five tools and five UIs I have to learn and

[1:48](https://www.youtube.com/watch?v=YiFqcu9YA38&t=108s) relearn every time they ship a new redesign. But frankly, redesigns are the least of my problems because every single tool has its own query language. So Datadog has its own query syntax, Jira has JQL, Search- Slack has its search modifiers. And it gets worse because even when these tools claim to speak the same language, let's say SQL, they don't even agree on SQL.

[2:15](https://www.youtube.com/watch?v=YiFqcu9YA38&t=135s) Every dashboard you've ever used, every weird, obscure query language ever written, was a translation device between you and your data because the machines on the other end cannot understand what you actually wanted. You never wanted a dashboard or its cursed query language. You wanted the answer. And in 2023, everything changed.

[2:37](https://www.youtube.com/watch?v=YiFqcu9YA38&t=157s) The sparkle button.

[2:40](https://www.youtube.com/watch?v=YiFqcu9YA38&t=160s) The sparkle button was born, and with a click of this magical button, an LLM would write a sometimes correct query to get you the answer you need. That is, if your question does not require more than two database joins.

[2:55](https://www.youtube.com/watch?v=YiFqcu9YA38&t=175s) And soon enough, these sparkling buttons were everywhere, so dashboards became AI native. Problem solved, right? Well, not quite. In November of 2024, Anthropic announced the MCP protocol with a promise to create an open standard for connecting AI systems with its data sources, and that it did. Instead of using a sparkle button, your own agent, Claude, whom you've already been using every day, could generate the query for you, execute it on your behalf, and give you the answer directly. And you might be thinking,

[3:26](https://www.youtube.com/watch?v=YiFqcu9YA38&t=206s) problem solved, right? This is the end of the story. Well, far from it because MCP is a protocol. It's a channel for communication between agents and your service, and it's up to you, the service, to choose how to communicate with the agent, and it turns out that makes all the difference. If you've ever actually wired up a dozen MCP servers, you will know the reality is a mess for three reasons. Agents don't learn. Every conversation starts from zero. It has no memory of how it

[3:56](https://www.youtube.com/watch?v=YiFqcu9YA38&t=236s) fumbled formatting links properly in Slack yesterday, and so it's just gonna fumble again today. And we patch this with skills, but skills is just a Band-Aid because agents become dumber with the more context you provide, and loading more tools, more skills, takes more context. And if you connect enough servers, you're dumping thousands of tool definitions straight into the context window. I mean, our GitHub, like, toolkit alone has over 200 tools. The model just drowns. It grabs the wrong tool or struggles to resolve dependencies, and it can't figure out

[4:26](https://www.youtube.com/watch?v=YiFqcu9YA38&t=266s) which one it needs to call first. And third, every app is isolated. Each MCP server knows about itself and nothing else. So the moment a task spans two apps, and like they always do, it is your job to piece that together. And so MCP gave agents a door into every app, but it left them standing in thousands of separate rooms with no map and no memory of ever being there.

[4:54](https://www.youtube.com/watch?v=YiFqcu9YA38&t=294s) I'm gonna show you a mock-up demo here of how I would solve this bug report, uh, from the very beginning, how I would solve it in 2026. So imagine in this mock-up I have my Claude connected to the Composio MCP. What I would do is I would literally just copy and paste the link to the message from Slack and say, "Please use Sentry, Datadog, find the root cause, create a draft PR, make no mistakes." And the first thing it does is it calls Composio's search to state the task it wants to accomplish. So

[5:24](https://www.youtube.com/watch?v=YiFqcu9YA38&t=324s) in this case, it stated three. It wants to fetch Slack messages, it wants to search Sentry issues, it wants to search Datadog logs. And for each of these three, Composio returns not only the correct tools it needs, but actually a plan of how to use them. So for example, for Slack, you actually have to find the Slack channel ID before you can start querying for messages.

[5:46](https://www.youtube.com/watch?v=YiFqcu9YA38&t=346s) Now that it's armed with all the context it needs, it has a plan. It starts pulling the message from Slack to see what the user complaint was. Then it begins pulling from data sources in parallel, Datadog, Sentry, and it begins scanning the code base. Once it identifies the root cause, PR is up with a fix in less than five minutes. I didn't have to build a workflow or write a skill to teach it how to do this. This is literally just Claude using Composio's MCP. And it has become so much easier to do things this way

[6:16](https://www.youtube.com/watch?v=YiFqcu9YA38&t=376s) that opening up Claude has just become like muscle memory for me to do literally anything. And the dashboards I used to open every day are becoming increasingly unfamiliar to me.

[6:27](https://www.youtube.com/watch?v=YiFqcu9YA38&t=387s) And the impact of designing for agents is measurable. So these are some early unreleased, uh, results comparing Composio against each app's own native MCP that's listed in the Claude, uh, marketplace. So it's the same tasks, it's the same model, and we see a clear difference.

[6:44](https://www.youtube.com/watch?v=YiFqcu9YA38&t=404s) But why? Why is this experience so much better than native MCPs? It's because at Composio, we are developing a brand-new interface specifically designed for agents. We translate messy, sparsely documented, ever-changing APIs from all the apps that you live in every day into something that agents really love to use. So we build on top of MCP, CLI, and native tools to deliver a cohesive, unified, and excellent experience for your agents that allows them

[7:14](https://www.youtube.com/watch?v=YiFqcu9YA38&t=434s) to perform complex operations across these apps seamlessly. I'm gonna show you a more classic example of, like, what I usually use it for every day. So let's say I want to dig into some user data. I want to see the distribution of what vertical my users select during onboarding. I can simply just ask Claude. Claude will again run Composio Search. It will write a query in PostHog, execute it, nice and simple. There's my results. But what if I wanted to take this up a notch? So I want to

[7:44](https://www.youtube.com/watch?v=YiFqcu9YA38&t=464s) look at that e-commerce section right there, and I want to see what toolkits they like to use. Toolkits is another word for apps we like to use at Composio.  So let's see if Claude can figure out how it can pull this data from Metabase, uh, given the user IDs in, in PostHog. So once again, it uses Composio Search. It queries the user IDs of those who selected e-commerce from PostHog, and it actually saves it without loading the full results into its context.

[8:16](https://www.youtube.com/watch?v=YiFqcu9YA38&t=496s) Then it makes some queries, uh, in Metabase to get the database schema, sample some data, get a feel for how things are structured. And once it's confident, it actually uses a very cool tool called Composio Remote Workbench to dynamically generate an SQL query with a regex string to search for all those user IDs, again, without ever loading the entire thing into its context window. And there we go.

[8:42](https://www.youtube.com/watch?v=YiFqcu9YA38&t=522s) So we can see the most popular toolkits amongst this user persona in less than a few minutes, uh, and that's data pulled from both sources. If you want to play with the live version, come visit us at the Composio booth. Uh, I'd love to have you play with this live.

[9:00](https://www.youtube.com/watch?v=YiFqcu9YA38&t=540s) And so the dashboard has died, and I'm thinking more and more about what this means for the future. Many startups have begun making their landing pages and their websites AI-friendly for GEO purposes, but so few have really prepared their applications to be used by agents. Composio began as a tool to help developers. We were taking these popular apps that users like and turned them into these tools that agents could use. But the humans are tired of dashboards, and their

[9:29](https://www.youtube.com/watch?v=YiFqcu9YA38&t=569s) agents a-are tired of poorly designed MCP servers. And now we're getting requests from startups saying their clients are begging for a way to use their services through their agents.

[9:41](https://www.youtube.com/watch?v=YiFqcu9YA38&t=581s) So this is a lesson for everyone building anything right now. You are now serving a new species of user. They don't have eyes. They are not going to click your sparkle button. It shows up with a goal and a set of tools, and it judges you on exactly one thing, whether it can get the job done. For a decade, we've built pro-- uh, we've built products to be easy for humans to use, and the next era belongs to those that are easy for agents to use. So

[10:11](https://www.youtube.com/watch?v=YiFqcu9YA38&t=611s) picture me again. I'm frozen in front of that Datadog dashboard, and I was thinking to myself in that moment that I'm falling behind. Uh, but now I think of that moment as a preview of what's to come. Thank you.
