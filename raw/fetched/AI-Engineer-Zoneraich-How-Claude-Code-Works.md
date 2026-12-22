---
title: "How Claude Code Works"
description: PromptLayer 的 Jared Zoneraich 拆解 Claude Code：簡單的控制迴圈之外，工具、context 管理、權限與測試的設計取捨
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/RFKCzGlAU6Q-claude-code-works
published: 2025-12-27
tags:
  - claude-code
  - agent-framework
---

> [影片](https://www.youtube.com/watch?v=RFKCzGlAU6Q)，上架日以台灣時間計。場次：AI Engineer Code 2025（2025-11-19 至 2025-11-22）。AI Engineer 官方閱讀頁由 defuddle 轉存，Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=how-claude-code-works&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/RFKCzGlAU6Q/hqdefault.jpg)

## Slide chapters

58 slide and demo groups · Timestamps are approximate.

![Title slide for a talk on lessons from frontier coding agents, presented by Jared Zoneraich of PromptLayer.](https://assets.ai.engineer/sites/aiecode2025/sha256/ea17b200e71b5be3f2594b86c4089e997d11a2af58e9c2b8f322071201a36e33.webp)

How Claude Code Works 0:40 Jared Zoneraich explores lessons from frontier coding agents through Claude Code. The introduction notes that the talk is not officially endorsed by Anthropic.

![Three goals: understand the explosion, explore the internals, and learn to build agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/acf35d792b37e1c53049e29acd8e0aa7c35fbb52d8d02f22441a2e008d99d2b3.webp)

Goal of This Talk 3:56 Jared sets out to explain why coding agents exploded, examine how they work, and apply those lessons to building your own agents.

![A sequence from asking ChatGPT through Cursor shortcuts and assistant to Claude Code.](https://assets.ai.engineer/sites/aiecode2025/sha256/9bfa64bcd09626b8076de4149df32f6837ebd5d4a86c9cb3b32aacd676510a9e.webp)

How We Got Here 4:34 The same request, “Please fix this code,” moves from pasting code into ChatGPT to Cursor’s Command+K, then Cursor Assistant and Claude Code. The speaker sees Claude Code as a shift toward working without touching the code directly.

![Section title asking why Claude Code is so good.](https://assets.ai.engineer/sites/aiecode2025/sha256/de9896cb72486041864f051c16694a63681bd9fa905e90087e8f1dd7e6d7baba.webp)

Why Is Claude Code So Good? 5:36 The speaker turns to what makes Claude Code effective, framing the explanation as his own opinion.

![A numbered list credits simple architecture and repeats better models three times.](https://assets.ai.engineer/sites/aiecode2025/sha256/5ab20bb1b04113d026ca01cf3487472f8b3f8ae626ea24c7c2a4d0306c13dfb2.webp)

Why Is Claude Code So Good? 5:40 The speaker credits Claude Code’s simple architecture, but repeats “better models” three times to stress their importance—particularly for tool calls. This is his assessment, not a definitive explanation.

![A robot relaxes at a desk beneath the tagline “Less scaffolding, more model.”](https://assets.ai.engineer/sites/aiecode2025/sha256/10827d6050b2b9f44ad16500867a9f6eba4e13ca7ace81a93d1183df2ac3f9e8.webp)

Give it tools, then get out of the way 6:13 The speaker sums up the architecture as giving the model tools and keeping scaffolding light. The slide illustrates the idea with a relaxed mascot at a desk.

![Three points describe avoiding embeddings and classifiers, using flexible tools, and training on tool-use datasets.](https://assets.ai.engineer/sites/aiecode2025/sha256/d8c2e3cf3dfa531dbdecd37319dafae524e4f0a533ed8abfebca5ac0010fa067.webp)

Claude Code’s Philosophy 8:05 The speaker describes Claude Code as relying on simple tool calls, such as Grep, instead of complex branching workflows. The slide also points to training on tool-use datasets.

![An excerpt from the Zen of Python highlights simple, complex, and flat design principles.](https://assets.ai.engineer/sites/aiecode2025/sha256/028fa19f3125f265e4020d0ba7b8c73ac64c41de38f686d1d00e44669f1f7e26.webp)

The Zen of Python 9:12 The speaker uses the Zen of Python to explain Claude Code’s design, highlighting three principles: simple over complex, complex over complicated, and flat over nested.

![A Constitution image labeled CLAUDE.md / AGENTS.md accompanies points about project instructions, prompt engineering, and simple design.](https://assets.ai.engineer/sites/aiecode2025/sha256/68badc83fda89f361e2c8c8316d686f8ffc0bceb8dc4df5c52c9a1360ba4bc05.webp)

The Constitution 10:01 CLAUDE.md and AGENTS.md put project instructions, conventions, and context in a simple Markdown file that users or agents can change.

![A robot runs inside a wheel beneath the title.](https://assets.ai.engineer/sites/aiecode2025/sha256/b781c7c5ce911b69cc0688abb82037d7cc72a6fe699db7dd353156b4d1a6ee6b.webp)

A Simple Master While Loop 11:22 A robot running in a wheel illustrates the core of Claude Code. One loop calls tools and returns control to the model for the next decision.

![Pseudocode executes a tool, feeds results to the model, and repeats while tool calls remain.](https://assets.ai.engineer/sites/aiecode2025/sha256/b6717f6dd466fa14e52221703ad835e67b68ade1434a07518294f4eab5c1fe73.webp)

Master While Loop 11:51 While the model requests another tool call, Claude Code executes it and feeds the result back to the model. Each pass gives the model a chance to spot a mistake and try a different approach.

![The title appears above an illustration of a multipurpose tool.](https://assets.ai.engineer/sites/aiecode2025/sha256/29795dd7887ab549bd8ee60c2c6667408530d773075aa65417bf50e36c192ef6.webp)

Bash is All You Need 15:48 A pocket multitool introduces the case for giving coding agents Bash. The speaker points to two advantages: one simple interface can do many jobs, and models have seen plenty of Bash in their training data.

![Bullets describe using shell tools and one-off scripts and letting the model try alternatives.](https://assets.ai.engineer/sites/aiecode2025/sha256/bb15ea800842ccebfa5bac5ff3576c8915195808ac92fd4c1b256c31a947e282.webp)

Bash is the Universal Adapter 16:20 Bash lets the agent combine tools like rg, jq, pytest and npm as needed. If those tools don't quite fit the job, the model can write a one-off Python script, run it, delete it and try another approach.

![Suggestions include reading before editing, using the Grep tool, parallelizing independent operations, and quoting paths with spaces.](https://assets.ai.engineer/sites/aiecode2025/sha256/8fe7b369e09b0474f39cb08e37795f542a793446ee53881a1e58fa6bc3a16f64.webp)

Tool Use Suggestions 16:56 Claude Code enforces reading a file before editing it. Its evolving system prompt also steers the model toward the dedicated Grep tool, parallel execution of independent operations and quoting paths that contain spaces.

![A terminal example shows a research plan with completed and pending tasks.](https://assets.ai.engineer/sites/aiecode2025/sha256/f948bcef8acaf5df87d664ab0a3f22cfe6a16632ea7bf56e31e1d50c72acd3dc.webp)

To-Do Lists 17:54 The terminal shows a research plan in progress. Claude Code has crossed off defining the scope and is spawning parallel researchers for each sub-question. Combining their findings into a technical slide deck is still pending.

![Rules for tracking one task in progress, completing tasks, handling blockers, and using to-do lists for complex work.](https://assets.ai.engineer/sites/aiecode2025/sha256/22c35a8efb970b26d9a6a01c9fc6ec632f1c4304d716211ec2453ff3b9383294.webp)

To-Do Rules & Usage 18:09 Claude Code's to-do instructions call for exactly one task in\_progress at a time. The model should mark finished work complete immediately. If it hits a blocker, it should keep the original task active and create a new one.

![Prompt-based to-do enforcement relies on tool descriptions and model reasoning, without client-side validation.](https://assets.ai.engineer/sites/aiecode2025/sha256/9a4a85a4f30c3cbeb72b19030a1d26ca6c580670a59569d10ad0f5139002b25d.webp)

To-Do List Enforcement 18:35 The to-do rules live in tool descriptions in the system prompt. Claude Code relies on the model to interpret and follow those instructions. The client never checks whether a task update obeys the rules.

![A typed plan can be patched, assigned stable IDs, and displayed as changes in the interface.](https://assets.ai.engineer/sites/aiecode2025/sha256/c27b8bf0726c05a099317c634ab20ad75f45a5b47726b92380814b7377743f3c.webp)

To-Dos as a Function Call 19:26 The first reasoning turn produces a typed plan. Each to-do gets a stable ID derived from its title, scope and paths, so the interface can show what changed as later turns add, remove or reorder tasks.

![JSON example with a plan version and three tasks marked done, running, and pending, including test evidence.](https://assets.ai.engineer/sites/aiecode2025/sha256/f5bd36135fb506955b342ee8a21e68ffafac0332ec96af1965f80b517d040f28.webp)

Example To-Do Plan 19:47 Version 3 of this example plan records three stages of a bug fix. The completed task carries evidence that user.spec.ts went from failing to passing. The fix in src/auth.ts is running, and the regression test is still pending.

![Four cards list planning, resuming after a crash, user experience, and steerability.](https://assets.ai.engineer/sites/aiecode2025/sha256/582620e0f0334bf3d97dd1376d9f09c4883e1008d7eaba7982a159910d42c28d.webp)

Benefits of To-Do Lists 20:19 A to-do list forces the agent to plan and gives it a place to resume after a crash. It also lets users see how a long run is going and steer the agent while it works.

![The async buffer separates tool input and output from reasoning; the context compressor summarizes conversations and stores important information.](https://assets.ai.engineer/sites/aiecode2025/sha256/b76b23939065010e84e6610fac18dd26341676f788b9b3043b62c596dbce6c76.webp)

Async Buffer and Automatic Context Compressor 20:53 The async buffer keeps full tool logs on disk and sends the model a trimmed version. At about 92% context window usage, a separate compressor summarizes the conversation and saves important information in Markdown for later use.

![A directed graph shows a dataset processing and vector database pipeline.](https://assets.ai.engineer/sites/aiecode2025/sha256/7483ae9b4886f4f0a0c8bcbddc6fb5042386d277d28335081a5c6f8546235f2c.webp)

Goodbye to DAGs 22:11 The graph splits dataset rows into titles, IDs and text, then combines the titles and IDs with embeddings and metadata for a vector database. The speaker argues that agent developers can leave more of this sequencing to the model.

![A robot stands beside a fortune teller in a booth.](https://assets.ai.engineer/sites/aiecode2025/sha256/fd6858ebd3a6e53236811e9a979a925448a8a25ffae34ecb8712c36fa34b0998.webp)

Rely on the Model 23:23 A robot consults a fortune teller as the speaker makes the case for letting the model explore without scripting every edge case. In one informal PromptLayer experiment, adding titles to buttons seemed to make a browser agent worse at navigating the dashboard.

![A directed graph shows a dataset processing and vector database pipeline.](https://assets.ai.engineer/sites/aiecode2025/sha256/f75a28965456d8149a2c812cb2f1327e03beb85a4b6d3d76bb3a22a30678d5de.webp)

Goodbye to DAGs 25:24 Revisiting the graph, the speaker makes room for a workflow this complex inside a single tool call. Developers can test and version tools that handle edge cases while leaving the model to explore and decide which tools to call.

![A list rejects embeddings, classifiers, pattern matching, regex, keyword matching, and ML-based intent detection.](https://assets.ai.engineer/sites/aiecode2025/sha256/4b7b78febe21d3d4c846e86399f9616de54c1be5bc72952cb219707eb21d4b9a.webp)

No embeddings or classifiers 25:58 The speaker favors letting the language model infer intent directly, skipping separate classifiers and matching rules. A non-LLM classifier can still make sense when cost is a major concern, though the speaker says their prototype never shipped.

![A table pairs four thinking phrases with token budgets from 4,000 to 31,999 tokens.](https://assets.ai.engineer/sites/aiecode2025/sha256/93b39af57361438a8b5a3b5537c8a0b1332de1e2471af27befb8bd6a3b3b4ccd.webp)

Trigger Phrases 26:46 Users can change Claude Code’s thinking budget mid-conversation. “think” sets it to 4,000 tokens and “think hard” to 10,000. Both “think harder” and “ultrathink” reach the same 31,999-token ceiling.

![A robot is shown behind bars beneath the section title.](https://assets.ai.engineer/sites/aiecode2025/sha256/c8a920157d070fd6ad9559371787b1e3b896c08ea42616ef5b65b2626a8f048e.webp)

Sandboxing & Permissions 27:22 A robot behind bars introduces the limits on what Claude Code can do. The speaker recalls why those limits matter: some teammates dropped all their local databases.

![Slide describes isolated web access and a three-step Bash permission pipeline.](https://assets.ai.engineer/sites/aiecode2025/sha256/92acd04f0c0892685863384f6b263463dd095ed28868b746f59e90ccfeaafacc.webp)

Sandboxing & Permissions 27:48 WebFetch and Access run in an isolated container that blocks external URLs unless the user mentions them or they appear in project files. For Bash, Claude Code checks the command prefix and affected paths against an allowlist and prompts the user if needed.

![Subagents section title above an illustration of four robots.](https://assets.ai.engineer/sites/aiecode2025/sha256/7f90bf75e9186af3ca07c4d632305e50b3e8d0754358ddd1f904dcd91752a29e.webp)

Subagents 28:49 Four marching robots introduce a way to keep the main agent’s context short. Each subagent works on a specific task in its own context and sends back only the results.

![Slide lists researcher, doc-reader, test-runner and code-reviewer roles and describes aggregation by the main agent.](https://assets.ai.engineer/sites/aiecode2025/sha256/ddbaa5151503b87cc46b100d3814d71dedd424fea643a243fca7ba9941548af0.webp)

Subagent Examples 29:02 The main agent can delegate codebase research, reading docs, running tests or reviewing diffs. Each worker gets a short context of its own, so the main agent can combine findings without carrying every step of the work.

![Code example shows a Task call with a description and a prompt to locate a code instantiation.](https://assets.ai.engineer/sites/aiecode2025/sha256/8aeb7e61434decbcc1cbaa137c0667d2454a67e4205eb4bb3481f684b0828a6c.webp)

Subagent Task Example 29:43 The user sees a one-line Task description. The longer prompt asks the subagent to return the lines that instantiate DefaultChatContext in ChatTabViewModel.swift, suggesting sendMessage or a similar method as a starting point.

![Slide summarizes purported system prompt guidance, labeled as based on leaks.](https://assets.ai.engineer/sites/aiecode2025/sha256/811bdeb1112e4a1817925715e64354e1d1f13170bdc5dd399a356798ecb0765b.webp)

The System Prompt 32:01 Drawing on leaks, the speaker describes how Claude Code’s system prompt steers everyday behavior. It calls for replies under four lines unless the user asks for detail, directs the agent to use tools and tells it to match the project’s code style.

![Slide describes skills as additional context and lists documentation, office processing, design guidance and research examples.](https://assets.ai.engineer/sites/aiecode2025/sha256/2f2980e5229a51d67c314a3a19528714dea6617580ad67bba076aa56597d1a6e.webp)

Claude Code Skills 33:30 Skills extend the system prompt with context Claude Code can load when a task calls for it. For documentation updates, the speaker’s skill supplies product background and writing style without keeping those details in every conversation.

![Slide titled Unified Diffing showing a code change with removed lines in red and added lines in green.](https://assets.ai.engineer/sites/aiecode2025/sha256/e9aa6878280672663a0f796f8e03aa5468e3f81a28c19ac5711fd49c157b5e0e.webp)

Unified Diffing 34:47 Claude Code shows a one-line edit to slides.md. Red marks the old image sizing class, and green marks its replacement with a fixed width of 400px. The surrounding lines give the reviewer enough context to locate the change.

![Three directions: fewer, larger calls; adaptive reasoning budgets; and first-class context paradigms such as to-dos.](https://assets.ai.engineer/sites/aiecode2025/sha256/4871cb37c2e679033269133735a3947beb900ffc487c783a1500e9f3b3f8c37e.webp)

What’s Next? 37:28 The speaker favors fewer, larger tool calls, though perhaps more than one. He also proposes matching reasoning effort to the problem and giving agents built-in ways to organize context, as they do with to-do lists.

![Section title: Other Frontier Agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/943d2375f51044177b9a7473fc818b1b3a5ae79a5308a7e41109b2cebd184ba3.webp)

Other Frontier Agents 39:18 The talk shifts from Claude Code to the design choices behind other coding agents and which ideas developers might combine in their own agents.

![Title slide reading “The AI Therapist Problem” and “Solving problems without a global maximum.”](https://assets.ai.engineer/sites/aiecode2025/sha256/db036c3fe87374623e445f6546eeb7df5a87a091c30b02d55ce4fc971b3d480b.webp)

The AI Therapist Problem 39:42 Who’s the best therapist in New York? The speaker argues that there’s no single answer. Different approaches can serve the same goal, and he sees the same challenge in designing AI agents.

![Table comparing the speaker’s perspectives on six coding agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/b55694bfacbd4311528e69d573562da77124ed2f95d02ce72279e94d6c88cd9a.webp)

Agentic Perspectives 41:29 The speaker compares six coding agents by what their designers prioritize. Claude Code emphasizes simplicity, Codex emphasizes context, and Cursor emphasizes speed and model choice. Factory splits work among specialists, while Cognition pursues end-to-end autonomy. Amp emphasizes free access and ease of use.

![Slide outlining Codex’s architecture, sandboxing, and persistent state.](https://assets.ai.engineer/sites/aiecode2025/sha256/b23a5066e603235f04fcfe59ff608ff5436d6c468ee02b92f8b54fd35fe11f36.webp)

Codex by OpenAI 42:58 Codex shares Claude Code’s main while loop. Its open-source Rust core uses separate queues for user input and outgoing events. The operating system enforces the sandbox, and saved state lets users resume or fork a workflow.

![Terminal screenshot showing parallel Explore tasks researching Codex architecture.](https://assets.ai.engineer/sites/aiecode2025/sha256/99bf32d6b1f088140715d67bb49370ed871bf1a93f4b5cfb70a529bde85801ae.webp)

Researching Codex with Claude Code 44:00 The speaker uses Claude Code to investigate Codex. Four Explore subagents work in parallel on the main loop, tool calls, sandboxing and overall architecture. The to-do list still has the comparison and final report ahead.

![Slide describing Amp’s free tier and its vision for agent-ready environments and feedback loops.](https://assets.ai.engineer/sites/aiecode2025/sha256/f8bbb9b0d7ea2426ed3aa8d686cb8cf15d181680ec2e4a2ed2b1b4c6ec585c09.webp)

Amp by Sourcegraph 44:21 Amp’s vision puts some of the work on the codebase. The speaker describes an isolated repository where an agent can run tests, use the results to revise its work and try again. He’d like to see the same feedback loop for frontend design.

![A slide contrasts Compact, illustrated by a road roller, with Hand-Off, illustrated by a game screenshot.](https://assets.ai.engineer/sites/aiecode2025/sha256/3cf0e3db169878211bdf95150c10409a7e7afbd83454f698789b928f7e867300.webp)

The Context Problem 45:47 When a chat fills up, Compact summarizes the conversation. Hand-Off starts a fresh thread with just the information it needs. The speaker favors the latter, likening it to switching weapons instead of waiting to reload.

![Two illustrated fortune-teller booths accompany the caption “Fast, Smart, Oracle.”](https://assets.ai.engineer/sites/aiecode2025/sha256/4605cecda4e72b60c016229d45d1c6ecf740543acef7831d3f609f9cd33e8d14.webp)

Model Choice 46:25 Amp presents three choices, Fast, Smart and Oracle. It reserves Oracle for especially hard problems and can change which model sits behind that label. The two fortune-teller booths illustrate the idea of choosing an oracle.

![A slide describes Composer’s speed, model distillation, coding data, and Cursor’s model-agnostic IDE.](https://assets.ai.engineer/sites/aiecode2025/sha256/de4356be0e412fdb962630933a7e777cb8f8974e69ce0880fb72cf853f469016.webp)

Cursor’s Agent 46:48 Cursor claims Composer runs 4x faster than similar models. The slide credits distillation from years of user data and access to specialized coding data. Cursor also lets developers use other models in the same IDE.

![A Cursor agent interface shows several model choices and a code review for an extended regular-expression option.](https://assets.ai.engineer/sites/aiecode2025/sha256/280b23c4a569d79765f3ba14e1a1834dd5ef2ad5bec5a9115ac3bffd077b00ed.webp)

Cursor Agent Interface 48:17 Cursor’s screenshot shows Composer, GPT-5 Codex and Sonnet 4 working on the same request to add an -E regex option. GPT-5 Codex is selected, with a file-by-file diff alongside the agent’s progress and controls to apply or undo the edits.

![A person stands at a fork in the road above the caption “Evals not benchmarks.”](https://assets.ai.engineer/sites/aiecode2025/sha256/c7326d51e44d03fafa1685a910a5e0f5d6ec27c9c8611d81dd1bd73c32611d2c.webp)

Which One Is Best? 48:40 A developer faces a fork in the road. Which coding agent architecture should they choose? The speaker favors running evaluations, arguing that providers’ benchmark wins have become marketing and offer little help with that decision.

![A results table lists model providers and generated responses about their recent models; some responses are cut off.](https://assets.ai.engineer/sites/aiecode2025/sha256/fe5375b479157dc08859fe335bc47c9e3ba69da9f5bf94879caf865e88c49a78.webp)

Model Provider Batch Results 50:35 The speaker used PromptLayer’s batch runner to ask headless Claude Code to search the web for each provider’s most recent and largest model. The table shows one generated response per provider and no accuracy score.

![A coding-agent configuration asks the agent to search for a provider's most recent and largest model and return its technical name.](https://assets.ai.engineer/sites/aiecode2025/sha256/eaf90383f86ccac32cca3ad56260c050561f5186c0fda47d298c04a1984b3ea3.webp)

Coding Agent Prompt 50:59 For this end-to-end test, headless Claude Code gets a provider name from variables.json, searches the web and returns the full technical name of the provider’s most recent and largest model. The test leaves the search steps up to the agent.

![Title slide reading “Building Rigorous Tools,” with Rigorous underlined in blue.](https://assets.ai.engineer/sites/aiecode2025/sha256/ccb8819481596292b1f562903a17cbb3ac63df2f0d7016b5d8c09462935ab3ce.webp)

Building Rigorous Tools 51:40 The talk turns from evaluating whole agents to testing individual tools like functions with defined inputs and outputs. When a tool runs a sub-agent, the speaker recommends returning to end-to-end testing.

![Workflow checks email parts and routes to revision steps.](https://assets.ai.engineer/sites/aiecode2025/sha256/fbe8880342ee1b8b9a14768abdaa7685ff188b112b82ba3baa038b72e2291a66.webp)

Email auditing workflow 52:11 An LLM checks whether an email has the required parts. One branch adds missing parts before revising the email. The other goes straight to revision. Jared can test this workflow against the format and voice he wants.

![Evaluation table compares sample emails with revised outputs and pass or fail judgments.](https://assets.ai.engineer/sites/aiecode2025/sha256/2312ba006e11396bce21317a7b6db384848f0ff39a390912bf0cc877dd4de3a7.webp)

Email tool evaluation results 53:18 An LLM judge checks revised emails for a greeting, body and signature. The run scores 80% overall. One verdict is worth a closer look: the judge fails Alex’s email even though all three parts appear in the revision.

![Line chart shows evaluation scores improving across five runs.](https://assets.ai.engineer/sites/aiecode2025/sha256/789d3033e3016845e1aec4e78765178140117f093cd90dd889ff9359db4b11cc.webp)

Evaluation history 53:55 Across five runs on the same email examples, the score climbs to 100, dips to 93.33 and returns to 100. Jared reruns the evaluation to see whether the workflow passes the three-part email check on every example.

![Slide shows a short agent SDK query asking about news and AGI.](https://assets.ai.engineer/sites/aiecode2025/sha256/307d7ffc7547a2745b2c8df0a48c09751ed1b640749d4fe71c7e6cd377dcc5a2.webp)

Keep an Eye on Headless! 54:03 The Claude Agent SDK lets a program send Claude a prompt as one step in a larger pipeline. The example calls query to ask whether the news indicates that AGI has been achieved. No answer is shown.

![A list of successful scheduled documentation update runs.](https://assets.ai.engineer/sites/aiecode2025/sha256/a8a243929e3361c4c497b96417865ebff22248f8c3ef9e4f1810f8ef159f5b86.webp)

Scheduled documentation updates 54:25 Five consecutive days show successful documentation jobs. Each day, a GitHub Action runs Claude Code to check commits across repositories and consult CLAUDE.md. If the docs need changes, it opens a pull request for review and leaves the merge to a human.

![Five takeaways: trust in the model; simple design wins; Bash is all you need; context management matters; and different perspectives for different problems.](https://assets.ai.engineer/sites/aiecode2025/sha256/1a0a35041c99b3ba61f01db587982a90dbb87efe4de55e38de2b8a4f60bec583.webp)

Five takeaways 55:10 Jared connects trust in the model with simpler agent design. He favors Bash and a small set of tools, suggests five or ten instead of forty, and stresses managing context and bringing different perspectives to different problems.

![A code window beside boxes labeled Slidev Skill, Deep Research, and Slide Design Skill.](https://assets.ai.engineer/sites/aiecode2025/sha256/79ec799e0999b64b56cc22325f9732c38ea4f97094a2e16a901495b356e06f95.webp)

Building the slide deck 56:39 Claude Code edits the deck’s CSS alongside three cards naming the skills Jared used. Deep Research investigated how coding agents work. For the design, Jared could ask for a nicer box with an accent color and leave the styling details to the agent.

![PromptLayer thank-you slide identifying Jared Zoneraich, with a building and airplane illustration.](https://assets.ai.engineer/sites/aiecode2025/sha256/b89d1d9bb6d4d63d5cbf19f97b2e61d33178f818af3ff0aee46fc18373720f18.webp)

Thank you 57:14 Jared Zoneraich closes the talk and invites questions. The slide identifies him as PromptLayer’s co-founder and CEO and gives his public handle on X.

![Black outro card with the AI Engineer Code Summit logo and website address.](https://assets.ai.engineer/sites/aiecode2025/sha256/8eb19d237973e3be1187cd9730ca649b0e7a5141651581ec7dbe2ec66117f6ae.webp)

AI Engineer Code Summit 1:05:34 The recording closes with the AI Engineer Code Summit logo and the event website, ai.engineer.

Read the talk

## How Claude Code Works

A coding agent can have a simple control loop while still needing careful tools, context management, permissions, and tests. The engineering lies in deciding where flexibility should end.

From a talk by [Jared Zoneraich](https://ai.engineer/speakers/jared-zoneraich)

Before you start: Familiarity with command-line tools, basic Python, and language-model tool calling will help you follow the architecture and examples.

At a glance

### Ideas worth remembering

- A coding agent can recover from a failed tool call by feeding the error back through the same loop instead of routing each failure to a different prompt.
- Bash lets a coding agent build a tool mid-task. Claude Code can write a temporary Python script, run it and delete it afterward.
- Claude Code’s to-do list has a structured schema, but the rule to keep only one task in progress lives in the prompt, not in code.
- Prescribing each click can distract a browser agent from exploring a dashboard. In a preliminary PromptLayer experiment, the agent navigated worse with added button titles and step-by-step instructions.
- A documentation sub-agent can read the docs in its own context and return just the findings, keeping the investigation out of the main agent’s history.
- Replaying a half-finished conversation tests whether an agent picks the right next tool without prescribing how it must solve the whole task.
- A travel agent can research each city differently while a separately tested tool produces the same itinerary format every time.

01 [0:47 ↗](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=47s)

### What made coding agents useful?

What changed between coding agents that struggled to finish a task and agents useful enough to reorganize an engineering team around? That is the practical question behind Jared Zoneraich’s workshop. His account is an independent investigation, not an Anthropic-endorsed description of Claude Code’s internals.

![Title slide with PromptLayer branding and Jared Zoneraich’s name.](https://ai.engineer/api/talk-essay-media/725285681aa671347101e4ee87c0e015f752b670fa0af769b8b5e8cc1207a1df)

How Claude Code Works: What We Can Learn from Frontier Coding Agents.

At the time of the talk, [Zoneraich](https://imjaredz.com/) was building PromptLayer with a small team in New York. He reports that the product had launched three years earlier and was processing millions of LLM requests daily. Its organizing principle was collaboration: engineers and product managers should build with domain experts, just as an AI lawyer should involve lawyers. His own work alternated between using agents and using his company’s tools to build them.

Zoneraich [says](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=218s), “So we made a rule for our engineering organization, if you can complete something in less than an hour using Claude Code, just do it. Don't prioritize it.” Small platform problems—an upload that fails, an awkward edge case—otherwise accumulate faster than a small team can schedule them. Understanding why agents became useful therefore matters beyond choosing a coding assistant: it suggests how to build agents for other work.

02 [4:36 ↗](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=276s)

### From copying code to delegating work

The workflow changed in stages. First, developers copied code into ChatGPT and pasted answers back into their editor. Cursor brought that interaction inside a VS Code fork with Command+K. Its assistant then handled a longer back-and-forth, followed by Claude Code’s terminal-oriented workflow, where a developer could delegate work without touching each edit. Each step transferred more of the execution process to the agent.

![How We Got Here slide connects four screenshots labeled Asking ChatGPT, Cursor ⌘K, Cursor Assistant, and Claude Code.](https://ai.engineer/api/talk-essay-media/463799ba5c6a80de21f530b7c51a4c64720a2300762f626fd3d0edb3f62e2e9b)

From asking ChatGPT to Cursor and Claude Code.

Zoneraich attributes the improvement to two connected changes: simpler architecture and better models. Tool calling gives the model a structured way to request actions, extending earlier efforts to obtain reliable JSON such as [Jsonformer](https://github.com/1rgs/jsonformer). As models improve at selecting tools and recovering from mistakes, the application needs fewer branching prompts designed to compensate for particular model weaknesses. **Give the model useful tools, then let it choose the next step.**

This changes the expected lifetime of scaffolding. A classifier, special-case prompt, or routing branch may solve a real problem today but become unnecessary as the model improves. In Zoneraich’s interpretation, Claude Code exemplifies this shift by relying on runtime searches such as `grep` rather than making an embedding index and a complex retrieval pipeline the center of its architecture. He contrasts that with Cursor’s mixture of retrieval approaches; this is a preference for simpler exploration, not a claim that retrieval has no place.

The engineering philosophy is familiar from Python’s `import this`: prefer simple designs, avoid unnecessary nesting, and distinguish complexity inherent in the problem from complications introduced by the implementation. Agent architecture does not escape those principles just because the component making decisions is a language model.

[4:36](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=276s) [4:53](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=293s)

03 [10:12 ↗](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=612s)

### Repository instructions and one master loop

`CLAUDE.md`, and the analogous `AGENTS.md` used by other agents, provide a simple place for repository instructions. Instead of requiring a separate system to infer every convention, a Markdown file can state how the project works. Users can edit it; agents can update it when appropriate. Zoneraich contrasts this with his description of Cursor 1.0 building a local vector database to understand a repository. Both approaches supply context, but the file makes an important part of that context explicit and editable.

The control flow is equally direct: ask the model what to do, execute its tool calls, append the results, and ask again. When the model returns without tool calls, return control to the user. Zoneraich tentatively calls the internal loop `N0`; the related [PromptLayer architecture analysis](https://blog.promptlayer.com/claude-code-behind-the-scenes-of-the-master-agent-loop/) spells it `nO`. These names come from an analysis of the implementation, rather than a stable public interface.

A Python harness can express that control flow without hard-coding a route through the tools. Here `model_turn` returns a dictionary containing `text` and `tool_calls`; each call carries an `id`, `name`, and `arguments`. The host supplies tool handlers, including their permission checks.

python

```python
def run_agent(model_turn, tools, messages):
    history = list(messages)

    while True:
        reply = model_turn(history)
        history.append({"role": "assistant", **reply})
        calls = reply.get("tool_calls", [])

        if not calls:
            return reply.get("text", ""), history

        for call in calls:
            try:
                handler = tools[call["name"]]
                result = handler(**call["arguments"])
            except Exception as error:
                result = {"error": str(error)}

            history.append({
                "role": "tool",
                "tool_call_id": call["id"],
                "content": result,
            })
```

Returning an error as a tool result gives the model information it can use to correct its next action. The loop does not need a separate branch for every possible failed search, malformed command, or mistaken assumption. That flexibility is the central mechanism, although the host still controls what actions its tools permit.

[10:12](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=612s) [10:20](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=620s)

04 [12:45 ↗](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=765s)

### Why keep dedicated tools when Bash can do so much?

The tool inventory changes frequently, but each tool in the workshop’s snapshot has a reason to exist beyond merely exposing a command.

| Tool | Purpose of the boundary |
| --- | --- |
| Read | Limit how much file content enters context |
| Grep / glob | Search contents and paths with familiar operations |
| Edit | Express targeted changes instead of replacing files |
| Bash | Compose commands and run temporary programs |
| Web search / fetch | Delegate web work to a cheaper, faster model |
| To-dos | Maintain a visible plan and support steering |
| Tasks | Isolate work in a separate context |

A dedicated read tool can reject an oversized file rather than dump it into the conversation. Search tools reproduce what a developer would do at a terminal. An edit tool can describe the few lines that change, avoiding the burden of generating every unchanged line again. Zoneraich compares that to crossing out parts of a slide deck instead of recopying the entire deck to revise it.

**Bash is a universal adapter to existing software.** An agent can create a Python file, run it, inspect its output, and delete it afterward. It can compose shell utilities, generate tests, or work out how to start a local development environment. That replaces the fragile practice of keeping a small list of startup commands in a note that gradually becomes stale. Zoneraich also attributes Bash’s usefulness to the abundance of familiar command-line patterns in training data; he uses less common languages such as Rust as a contrasting example.

Versatility does not eliminate the need for operational guidance. The system prompt can tell the agent to read before editing, prefer the dedicated Grep tool for searches, run independent operations in parallel, and quote paths containing spaces. Zoneraich suggests that security, sandboxing, and output limits help explain the dedicated-tool preference. These are small corrections informed by repeated use, rather than an attempt to precompute the agent’s entire workflow.

[12:45](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=765s) [13:01](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=781s)

05 [17:55 ↗](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1075s)

### Structured plans without a hard-coded workflow

To-do lists occupy an interesting middle ground: the data is structured, but the workflow rules need not be enforced in code. Zoneraich describes instructions to keep one task in progress, mark completed tasks, and leave a task in progress when it encounters a blocker or error. In his account, the model follows those rules because they appear in the prompt and tool descriptions, not because the client rejects every invalid transition. **A schema can organize state without enforcing the policy for changing it.**

![To-Do List Enforcement slide lists system-prompt tool descriptions, no client-side validation, model reasoning, and tool descriptions as contracts.](https://ai.engineer/api/talk-essay-media/4ccbfa6a647a74be20906326119baac5a71a7690934f84202896afd6fbb5e1c8)

To-do list enforcement through prompts and tool descriptions.

The agent emits a function call carrying task data. The example structure includes a version, an identifier, a human-readable title, and potentially evidence blobs. Zoneraich describes the identifiers as hashes that can be referenced later. Those fields make a plan addressable and legible; they do not by themselves prove that the underlying work has happened. His suggestion that this might have been a quick implementation is speculation, not an account of Anthropic’s development process.

The benefits extend beyond planning. Recorded task state helps resume interrupted work, gives the user a way to see progress, and provides something concrete to redirect. A long agent run with no visible signal may be capable but difficult to supervise. The to-do list improves the working relationship between user and agent even when it does not change the model’s coding ability.

[17:55](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1075s) [18:09](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1089s)

06 [20:52 ↗](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1252s)

### Keep accumulated output out of the reasoning path

A simple loop can still drown in its own history. Every terminal log, file read, and intermediate investigation competes for the model’s attention. Zoneraich describes an `AsyncBuffer`, tentatively called `H2A` in the talk and `h2A` in the related analysis, that decouples I/O from reasoning. He also describes a compressor that drops middle material and summarizes the head and tail of accumulated context. These are his account of the internals, rather than a public contract for how every release compacts a conversation.

Zoneraich estimates that compression begins at roughly 92% context capacity; he does not identify a tested release or measurement procedure. The broader design problem survives any particular threshold: the agent needs somewhere to keep useful material without carrying all of it in every model request. A sandbox filesystem supplies that storage. For deep research, he explicitly asks the agent to save Markdown files that it can consult later, and predicts that ordinary chat interfaces will increasingly include sandboxes for the same reason.

[20:52](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1252s) [21:12](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1272s)

07 [22:12 ↗](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1332s)

### Move rigor into tools, not every decision

The alternative to an exploratory loop is often a directed acyclic graph, or **DAG**, of prompts and routing rules. Zoneraich describes customer-support systems built over the preceding two to two-and-a-half years with hundreds of nodes: classify the request, route refund questions to one prompt, route another intent somewhere else, and keep subdividing the workflow. Narrow classifiers and discarded context can restrict what each step is able to do.

He argues that an X/Y classification step with discarded context can prevent certain unwanted refunds and injection paths. That should be read as a claim about restricting a particular workflow, not as a general guarantee that DAGs solve prompt injection. Replacing those restrictions with a flexible agent restores an attack surface along with the ability to explore. Zoneraich characterizes loops as 10× easier to develop and 10× more maintainable, without supplying measurements.

Even apparently helpful guidance can interfere with exploration. In a PromptLayer browser-agent experiment, he added button titles and prescriptive navigation instructions to help the agent operate the dashboard. It navigated worse: the instructions seemed to distract it when the prescribed sequence did not fit. He explicitly allows that the experiment could have been flawed and worth rerunning. The useful lesson is to test whether additional guidance helps the actual task, rather than assuming more instructions must improve it.

An audience member raises the obvious objection: even if scaffolding becomes obsolete in a few months, what if it solves a problem now? Zoneraich’s answer is use-case dependent. A bank chatbot warrants more care than an open-ended development assistant. His preferred compromise is **a flexible master loop with rigorous tools**. Put the edge-case workflow inside a tool that can be evaluated and versioned, while leaving discovery and navigation to the model. A tool may contain substantial deterministic logic without forcing the entire agent into a predetermined graph.

[22:12](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1332s) [22:18](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1338s)

08 [25:58 ↗](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1558s)

### Adjust reasoning instead of adding another router

This preference also explains Zoneraich’s skepticism about embedding intent classifiers and regex rules throughout an agent. PromptLayer prototyped a non-LLM classifier for prompt pipelines but never released it. He recognizes that classifiers can work and may still make sense when cost dominates; his concern is their diminishing value as smaller models become cheaper and more capable. The point is not to ban regex from software, but to avoid making brittle intent routing the agent’s organizing principle.

Reasoning effort supplies another control. The workshop shows the historical trigger phrases `think`, `think hard`, `think harder`, and `ultrathink` as ways to request more reasoning. Its slide lists 4,000 tokens for `think`, 10,000 for `think hard`, and 31,999 for both `think harder` and `ultrathink`. Treat this as the keyword ladder shown in the recording, not current configuration guidance. Architecturally, the distinction is between adjusting the reasoning budget of the ongoing agent and dispatching a separate hard-planning tool.

![Table maps think to 4,000 tokens, think hard to 10,000, think harder to 31,999 maximum, and ultrathink to 31,999.](https://ai.engineer/api/talk-essay-media/4affbe421e0916bbc7972be919d36a73d1940fb42d1f149dea817d52343c060a)

Trigger phrases and their listed token budgets.

[25:58](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1558s) [26:08](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1568s)

09 [27:23 ↗](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1643s)

### A simple loop still needs execution boundaries

Shell access makes mistakes consequential. Zoneraich jokes about using YOLO mode, then gives the counterexample: teammates had dropped their local databases. He says enterprise customer workflows do not use that approach. The more dangerous combination is an agent that can both fetch untrusted internet content and execute commands; instructions encountered on the web may influence actions on the machine.

He describes URL approval, isolated web work, containerization, and a command-gating pipeline that considers Bash prefixes. These belong to related but distinct layers: **permissions decide whether an action is allowed; sandboxing limits what execution can affect**. His later contrast with Codex should not imply that OS-enforced isolation was exclusive to Codex: Anthropic had already documented Claude Code filesystem and network sandboxing using macOS Seatbelt and Linux bubblewrap. Much of a production agent’s complexity can live in these execution boundaries while its reasoning loop remains small.

[27:23](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1643s) [27:35](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1655s)

10 [28:51 ↗](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1731s)

### Delegate the investigation, return the result

Sub-agents address the context problem by giving a bounded task its own conversation. A researcher, documentation reader, test runner, or reviewer can consume detailed material without adding every intermediate step to the parent’s history. Only the result needs to return. In the dashboard experiment, for example, Zoneraich asked the coding agent to read the documentation before changing the site; a documentation sub-agent could perform that preparation separately.

The `Task` interface shown in the talk has two important arguments: a short `description` that the user sees and a longer `prompt` that tells the sub-agent what to do. An example description is finding the default chat-context instantiation. The parent is therefore not merely selecting a predefined specialist: it is writing instructions for another agent. If a task fails, it can try again with more information. Zoneraich suggests that some applications may benefit from a structured object instead of one long prompt string.

The audience asks where those instructions come from. The clarification is that the main agent has the tool schema in its context and generates the description and prompt dynamically when it calls `Task`. The task call itself is part of the main interaction; the delegated investigation has its own context. Independent task calls can run in parallel and return their results.

[28:51](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1731s) [29:02](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1742s)

11 [32:03 ↗](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1923s)

### Tune behavior and load specialized instructions

Published system-prompt leaks form part of Zoneraich’s research. The instructions he highlights are pragmatic: keep output concise, avoid announcing the work instead of doing it, use tools rather than merely propose commands, match existing code, avoid unnecessary comments, run independent commands in parallel, and maintain to-dos. He notes that the comment instruction does not reliably work for him. Prompting is useful here because these are often preferences discovered through repeated use, not invariants that must reject an operation whenever they are violated.

**Skills extend the available instructions without loading everything at once.** A documentation-update skill can contain product knowledge and writing style; a design skill can carry a style guide. Zoneraich also describes seeing skills used to edit Word and Excel documents, though that is not his own workflow. For deep research, he supplied an article or repository explaining the process and asked Claude Code to turn it into a skill. The common mechanism is selective context: load the detailed instructions when the task needs them.

[32:03](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1923s) [32:13](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1933s)

12 [34:46 ↗](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2086s)

### Small edits and the limits of skill discovery

Unified diffing applies the same economy to output. Revising an essay with red lines requires less reproduction than rewriting the entire essay; editing code through a patch similarly concentrates generation on the intended change. Unified diff is an established format, although some agents use variations that omit details such as line numbers when their editing mechanism does not need them.

![Unified Diffing slide contains a terminal screenshot with red deletion and green addition highlights and a completion message.](https://ai.engineer/api/talk-essay-media/5f21c780b1e9bb90599394a4c39ffebd2316ca25d9cc58a2183d3455dbf12c9e)

Unified diffing shows a targeted edit with removed and added lines.

For example, a proposed correction to a Python predicate can preserve the surrounding function while identifying the exact replacement:

diff

```
--- a/eligibility.py
+++ b/eligibility.py
@@ -1,2 +1,2 @@
 def is_eligible(age):
-    return age > 18
+    return age >= 18
```

The patch says what should change; applying it and checking the resulting behavior remain separate operations. The unchanged function signature provides context while the deletion and addition identify the edit.

On-demand instructions introduce a different failure mode: a skill that never loads cannot help. An audience member reports seeing a warning when `CLAUDE.md` exceeded roughly 40K characters, splitting it into skills, and then finding those skills ignored. Zoneraich explains that short skill descriptions should help the model select the relevant instructions, but says he generally invokes skills manually. Better prompting, explicit workflow rules, and model post-training are possible remedies; the exchange does not demonstrate a fix.

[34:46](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2086s) [35:07](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2107s)

13 [37:28 ↗](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2248s)

### Fewer tools, adjustable models, new primitives

Two possible directions follow from this architecture. One is a master loop with hundreds of increasingly well-selected tools. Zoneraich favors the other: a small tool set centered on Bash, with scripts in the local directory extending what the agent can do. His preference for one broad tool is not absolute; he considers the earlier core inventory a reasonable boundary.

Model choice can also become part of the agent’s workflow. Zoneraich proposes a hypothetical default model that is 20× faster but somewhat weaker, with a stronger reasoning model available as a tool. Planning may deserve the stronger model first—he names **GPT-5.1-Codex** and **Opus** as possibilities—while cheaper or faster models execute more routine work. To-dos and skills suggest another direction: new first-class structures that help an agent organize work without prescribing every action.

[37:28](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2248s) [37:39](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2259s)

14 [39:43 ↗](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2383s)

### Different agents optimize different working relationships

Zoneraich calls this the AI therapist problem: there may be several useful approaches without one global best answer. His examples—meditation, CBT, and ayahuasca—illustrate different approaches rather than recommendations. The analogy carries into product design: taste, domain knowledge, and the desired interaction matter alongside capability. He personally uses Claude Code for local environments and Git, Codex for harder problems, and Cursor’s **Composer** for speed. He explicitly lacks evidence that his impression of Codex’s greater power establishes comparative superiority.

His comparison is a map of product emphases, not a leaderboard:

| Agent | Emphasis in the workshop |
| --- | --- |
| Claude Code | Simplicity, Git, interactive terminal work |
| Codex | Context management and difficult problems |
| Cursor | IDE interaction, speed, model choice |
| Factory Droid | Specialized sub-agents |
| Cognition Devin | End-to-end autonomy and self-reflection |
| Amp | Model flexibility and distinctive user experience |

These differences leave room to combine ideas across products rather than copy one architecture wholesale.

[39:43](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2383s) [39:58](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2398s)

15 [43:03 ↗](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2583s)

### Codex: similar loop, different execution machinery

[Codex’s public repository](https://github.com/openai/codex) makes the agent itself available for investigation. Zoneraich describes a Rust core with the same broad master-loop pattern, but more explicitly event-driven concurrency: submission queues carry work in, and event outputs carry progress and results out. In his comparison, threading, permissions, and the underlying model distinguish it more than the high-level loop does.

The workshop names macOS Seatbelt and Linux Landlock as Codex sandbox mechanisms. Its architecture slide also includes persistent state and resume/fork workflows. These details explain how an agent can manage ongoing sessions and concurrent activity around a small decision loop; they do not make OS isolation unique to Codex. Zoneraich then shows Claude Code researching Codex through `Explore` sub-agents—using one coding agent to inspect another, with delegated investigations keeping the parent’s context focused.

![Codex by OpenAI slide lists a master while loop, open source Rust core, submission and event queues, kernel-enforced sandboxing, and resume/fork workflows.](https://ai.engineer/api/talk-essay-media/8c4285c97a90f84ef4a1694678c6a885a308ea42aa3d311c228e4088f5134140)

Codex architecture: Rust, concurrent threads, sandboxing, and persistent state.

[43:03](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2583s) [43:20](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2600s)

16 [44:25 ↗](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2665s)

### Amp: improve the environment and start fresh threads

In the workshop’s snapshot, Sourcegraph’s Amp offers a free tier supported by advertising and what Zoneraich describes as excess provider tokens; PromptLayer is an advertiser. Amp also avoids making a model selector the center of the experience. That lets its developers change the underlying models without promising users the behavior of one fixed model.

The more consequential design question is whether the repository is a good environment for an agent. A self-contained project with runnable tests gives the agent a feedback loop: change something, run the checks, inspect the failure, and improve the result. Zoneraich connects this to Factory’s thinking and wants an equivalent loop for frontend design, where an agent can inspect its own output and revise it. Better autonomy depends partly on making success observable.

[Handoff](https://ampcode.com/news/handoff) addresses accumulated context by starting a fresh thread with information selected for the next task. Compaction, by comparison, summarizes an existing conversation so work can continue within it. Zoneraich likens Handoff to switching weapons instead of reloading in Call of Duty: change to a fresh working context rather than keep repairing the old one. He allows that both approaches may be useful. Amp’s fast, smart, and oracle choices extend the same product philosophy to model routing, with oracle reserved for difficult problems and its underlying model replaceable.

[44:25](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2665s) [44:37](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2677s)

17 [46:50 ↗](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2810s)

### Cursor: fast interaction and specialized training

Cursor’s distinction begins with the IDE experience. Zoneraich finds Composer fast enough to change his daily preferences and sees its specialization as evidence that product data can support defensibility through model training. He calls Composer distilled, although Cursor’s original report describes a mixture-of-experts model trained with reinforcement learning and does not establish that characterization. The practical appeal is shorter interaction cycles; the corresponding hazard appears in his anecdote about accidentally pushing to `master` on a personal project.

Cursor’s gradual improvement from a rough VS Code fork matters to this account: it accumulated a useful product while improving its models and interaction design. Zoneraich also describes Codex models as distilled and optimized for coding agents, and predicts faster OpenAI models; those are his characterization and forecast. Cursor meanwhile continues to offer alternative models alongside Composer. The blog screenshot discussed in the talk includes **GPT-5**, while he names **GPT-5.1** as a newer possible planning choice. Specialization and access to other frontier models can coexist in one product.

[46:50](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2810s) [47:06](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2826s)

18 [48:42 ↗](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2922s)

### Evaluate outcomes, decisions, and execution traces

How should a team choose an architecture or know that a change helped? Zoneraich distrusts public benchmark marketing, but the more useful problem is local: a flexible loop may solve the same task through several valid paths. Testing one exact sequence risks rejecting good behavior, while testing only the final answer can conceal expensive or fragile execution.

He separates several evaluation approaches:

| Evaluation | Question |
| --- | --- |
| End-to-end | Did the agent solve the problem? |
| Point-in-time | Given this context, does it choose the needed tool? |
| Historical backtest | How does a change affect previously observed work? |
| Trace sanity checks | Did calls, retries, or elapsed time become suspicious? |

A point-in-time test can begin halfway through a conversation where the next action is known. Backtesting replays historical inputs and can reveal changes in tool selection. Tool-call counts, retries, and elapsed time are what Zoneraich calls agent smell: useful indicators that warrant investigation, not substitutes for correctness. His recommended starting point is to capture historical data and rerun it.

The concrete example uses PromptLayer’s evaluation product as a batch runner. Each row runs headless Claude Code, with a provider supplied through file variables. The instruction is to search the web, find that provider’s most recent and largest released model, and return its name. The internal search path is left open. This makes it an end-to-end task: assess the returned result, then inspect row-level statistics such as tool calls to understand how the agent got there.

[48:42](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2922s) [48:55](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2935s)

19 [51:41 ↗](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3101s)

### Make exact output requirements testable

The flexible loop does not remove the value of function-level tests. A tool with a clear input and output can be tested rigorously. If the tool is itself a sub-agent, evaluation becomes recursive: test that sub-agent’s end-to-end behavior as a component of the larger agent. This is where Zoneraich puts work that must conform to a specific voice, email format, or blog structure.

His email workflow first checks whether the message meets the required standards. A satisfactory email proceeds to revision; an unsatisfactory one first gets missing parts, such as a header, added and then undergoes revision. The displayed workflow makes those branches visible through nodes labeled `check-email-parts`, `add-email-parts`, `revise new email`, and `revise good email`. Exploration is useful for deciding what to write, but this tool constrains how the deliverable is prepared.

![Email-auditor editor shows connected nodes labeled check-email-parts, add-email-parts, revise new email, and revise good email.](https://ai.engineer/api/talk-essay-media/790e37c538360e900e7daa89c82d4916f23949d2e0642770184baa4d0a061fe2)

An email-auditor workflow connects checking, adding parts, and revision steps.

A related SEO workflow has roughly twenty nodes, including deep research, outline generation, conclusion repair, and adding links. That degree of structure makes sense when the desired output is specific. To evaluate the email version, Zoneraich runs sample emails through the workflow and uses heuristics and an LLM judge to check for a greeting such as `Hi, Jared,`, an email body, and a signature. Code-based checks are another option. He reports an evaluation result of “a hundred” for this example; the sample size, scoring scale, and held-out status are not supplied.

[51:41](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3101s) [51:55](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3115s)

20 [54:04 ↗](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3244s)

### Use the agent as a component in a larger workflow

A headless coding agent can supply an existing harness instead of requiring every application to build its own. Zoneraich describes a daily GitHub Action for documentation maintenance:

1. Pull the relevant repositories and inspect newly pushed commits.
2. Determine what changed.
3. Read `CLAUDE.md` to decide whether those changes warrant documentation updates.
4. Make the updates and create a pull request.

An audience member asks whether he reviews the results. He confirms that the agent creates the PR but does not merge it. The automation therefore ends with a reviewable proposal, not an unattended publication.

This is a higher level of abstraction: an application can delegate repository navigation, tools, and orchestration to an existing agent. Zoneraich also imagines a team that combines Claude Code, Codex, and other agents, possibly exchanging messages through Slack. That is an aspiration, not a system demonstrated in the workshop. Its motivation is that different agent perspectives may complement one another, while context management and a restrained tool set remain important within each agent.

The slide deck itself is a smaller example of composition. Zoneraich asked Claude Code to research [Slidev](https://sli.dev/) and build a skill for it. A deep-research skill investigated the coding agents, while a design skill helped refine boxes and accent colors. He supplied visual judgment—whether something looked good—without needing to specify every design operation himself.

[54:04](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3244s) [54:19](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3259s)

21 [57:25 ↗](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3445s)

### Where fixed sequences and direct APIs still matter

The closing questions sharpen the limits of the simple-loop approach. If customer support must collect a name and then an email, how is that order enforced without a DAG? Zoneraich distinguishes general-purpose problem solving from a repeatable deliverable. Coding has no universal sequence. A travel itinerary has a more consistent output, but researching each city may require different actions. He would let the agent explore during research, then use a DAG-backed tool to create the standardized plan or output file. A prompt can request that the agent finish with that output; ordering that must be guaranteed belongs inside the constrained tool.

Another question asks whether direct model calls will give way to agent SDKs: instead of one LLM call per document, could a Claude Code loop process documents, save files, and produce a final summary? The attraction is simpler development through an existing harness. Zoneraich compares this, at a deliberately simplified level, to reasoning models such as **o1** moving more work behind the provider’s interface. He can imagine providers exposing agentic endpoints, but direct model access remains useful when a task requires tighter control. His analogy to the move beyond completions interfaces is a forecast about abstraction, not a claim that every pipeline should become a coding-agent session.

[57:25](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3445s) [57:47](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3467s)

22 [1:01:30 ↗](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3690s)

### Tests, specifications, and the limits of reverse engineering

For coding with agents, good tests provide the feedback loop emphasized by Amp and Factory. Zoneraich relies heavily on planning and specifications for substantial work, but skips that phase for very simple edits. He does not prescribe test-driven development for every task. The useful question is whether the specification and checks make the desired result clear enough for the agent to improve its own work.

The final technical exchange also corrects the workshop’s research framing. An audience member asks whether Claude Code’s system prompt can be found in the downloaded JavaScript bundle or lives behind a server endpoint. Zoneraich initially speculates that it is hidden and mentions an account of modifying open-source Codex to send a custom prompt before its model was separately available. Pressed on Claude Code’s prompt location, he admits he does not know. He then relays Nico’s statement that it is on the local machine and acknowledges that the leaked prompt he used may be old. That leaves the workshop’s internal names and prompt-derived details as a historical investigation, rather than an authoritative implementation specification.

Asked how people can help, Zoneraich closes with an invitation to the New York team, which was hiring. He identifies PromptLayer as the source of the evaluation screenshots and describes its scope: prompt management, logging, evaluations, auditability, and governance, with collaboration among engineers, product managers, and nontechnical experts. That collaboration is the practical setting for the architecture: people define the result they need, the agent explores how to produce it, and tools and evaluations make the important requirements inspectable.

[1:01:30](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3690s) [1:01:42](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3702s)

### Resources

#### From the talk

- [Amp Handoff](https://ampcode.com/news/handoff) Article [46:09](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2769s) 2025-10-23
	Introduces moving task-relevant context into a new thread instead of repeatedly compacting an existing one.
- [OpenAI Codex source repository](https://github.com/openai/codex) Repository [43:03](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2583s)
	Public implementation and setup instructions for OpenAI's terminal coding agent.
- [Jsonformer](https://github.com/1rgs/jsonformer) Repository [6:35](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=395s)
	A library for generating structured JSON by constraining language-model output.
- [Slidev](https://sli.dev/) Documentation [56:43](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3403s)
	Developer-oriented tools for creating presentations with Markdown and web technologies.

#### Further reading

- [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) Article
	Anthropic's explanation of selective retrieval, tool design and managing limited context in agents.
- [Claude Code sandboxing](https://www.anthropic.com/engineering/claude-code-sandboxing) Article 2025-10-20
	Explains filesystem and network isolation for shell execution, including OS-level enforcement.
- [Agent Skills architecture](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills) Article
	Explains how agents load specialized instructions and supporting resources as needed.
- [Composer's original training and speed report](https://cursor.com/blog/composer) Article 2025-10-29
	Cursor's original Composer announcement explains reinforcement learning and the conditions behind its reported generation speed.

#### Updates since the talk

- [Current Claude Code best practices](https://code.claude.com/docs/en/best-practices) Documentation
	Practical guidance for repository instructions, verification, skills, subagents and context management.

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=0s) [upbeat electronic music] So welcome to the last workshop.

[0:22](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=22s) Um, you made it. Congrats. [laughs] Yay. [audience clapping] Out of, like, 800, uh, people, you're the, you're the last standing, uh, so the very, very dedicated engineers. Uh, yeah, so this one's a weird one.

[0:36](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=36s) I got in trouble with Anthropic, with Anthropic on this one, uh, obviously because of the title. [laughs] I actually also gave him the title, and I was like, "Do you wanna change it?"

[0:43](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=43s) And he was like, "No, I just roll with it." [laughs] It's kind of funny. [laughs]

[0:47](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=47s) Uh, uh, so, so yeah, this is not officially endorsed by Anthropic, but we're hackers, right? And Jared is, like, super dedicated. He's, um... Uh, and the other thing I also, like, really enjoy is featuring, like, notable New York AI people, right?

[1:01](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=61s) Like, so don't take this as, like, this was the only thing that Jared does. He has a whole startup that you should definitely ask him about. Um, but, like, you know, I'm just really excited to feature more content from local people.

[1:13](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=73s) So yeah, Jared, take it away.

[1:15](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=75s) Thank you very much. Thank you very much, and what an amazing conference. Very sad we're ending it, but hopefully it'll be a good ending here. Um, and yeah, uh, my name is Jared.

[1:26](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=86s) Uh, this'll be a talk on how Claude Code works. Again, not affiliated with Anthropic. Uh, they don't pay me. I would take money, but they don't. Um, but we're gonna talk about a few other coding agents as well, and kind of the high level goal that I'll go into is, me personally, I, I'm a big user of

[1:47](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=107s) all the coding agents, as is everyone here, and they kind of exploded recently. And as a developer, I was curious what changed, what made it finally... What made coding agents finally be good.

[2:00](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=120s) So let's get started. I'll start about me. I'm Jared. You can find me, I'm [REDACTED:username] on X, on Twitter, whatever. Um, I'm building the workbench for AI engineering, so, uh, my company's called PromptLayer.

[2:13](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=133s) We're based in New York. You can kind of see our office here. It's like a little building, so it's blocked by a few of the other buildings. So we're, we're a small team.

[2:21](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=141s) We launched the product three years ago, so, uh, long for AI, but small for everything else. And, uh, yeah, what, kind of our core thesis is that we believe in rigorous prompt engineering, rigorous agent developing, development, and we believe that the product team should be involved, the engineering team should be v- involved.

[2:40](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=160s) We believe if you're building AI lawyers, you should have lawyers involved, as well as engineers. Um, so that's kinda what we do, uh, processing millions of LLM requests a day, and a lot of the insights in this talk come from just conversations we have with our customers on how to build coding agents and stuff like that.

[2:56](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=176s) And al- also feel free throughout the talk, we can make this casual, so if there's anything I say, if you have a question, feel free to just throw it in.

[3:04](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=184s) Uh, and I spend a lot of my time kind of dogfooding the product. It's kinda weird, the job of, of a founder these days, because it's half, like, kicking off agents and then half just using my own product to build agents.

[3:15](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=195s) And it feels weird, but it's kinda fun. And, uh, yeah, the last thing I'll add here is I'm a big enthusiast. We literally rebuilt our engineering org around Claude Code.

[3:26](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=206s) I think the hard part about building a platform is that you have to deal with all these edge cases and, oh, uh, we're uploading data sets here, it doesn't work, and you could die a death by a thousand cuts.

[3:38](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=218s) So we made a rule for our engineering organization, if you can complete something in less than an hour using Claude Code, just do it. Don't prioritize it. And we're a small team on purpose, but, uh, it's helped us a lot, and I think it's really taken us to the next level.

[3:54](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=234s) So I'm a big fan, and let's dive into how these things work. So this is what I, as I was saying, the goal of this talk. First, why have these things exploded?

[4:03](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=243s) What is the... What was the innovation? What was the invention that made coding agents finally work? If you've been around this field for a little bit, you know that, uh, a lot of these autonomous coding agents sucked at the beginning.

[4:17](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=257s) And, uh, we all tried to use them, uh, but it's, it's night and day. Uh, we'll dive into the internals. And, and lastly, we'll, like, everything in this talk is oriented around how do you build your own agents and how do you use this to do AI engineering for yourself.

[4:36](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=276s) So let's just go, uh, talk about history for a second here. How did we get here? Uh, everybody knows, started with, uh, you remember the workflow of you just copy and paste your code back from ChatGPT back and forth, and that was great, and that was kind of revolutionary when it happened.

[4:53](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=293s) Uh, step two, when Cursor came out, if we all remember, it was not, not great software at the beginning. It [laughs] was just the VS Code fork with the Command+K, and we all loved it.

[5:06](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=306s) But, uh, now, now we'll no- we're not gonna be doing Command+K anymore. Then we got the Cursor assistant, so that little agent back and forth, and then Claude Code.

[5:15](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=315s) And honestly, in the last few days since I made this slide, maybe there's a new version we could talk about here. And, uh, at the end I'll talk about, like, kind of what's next.

[5:23](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=323s) But this is how we got here, and this is really, I think the Claude Code is kind of this headless, uh, not even, this, this new workflow of not even touching code.

[5:33](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=333s) And it has to be really good. So why is it so good? What, what was, uh, what was the big breakthrough here? Let's try to figure that out. And again, throw this in one more time, these are all my opinions, uh, and what I think is the breakthrough.

[5:47](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=347s) Maybe there's other things, but simple architecture, I think a lot of things were simplified with how the agent was designed. And then better models, better models, and better models.

[5:58](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=358s) Uh, I think the- A lot of the breakthrough is kind of boring in that it's just Anthropic releasing a better model that works better for th- these type of tooling calls and these type of things.

[6:10](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=370s) But the simple architecture relates to that. So we could di- dive into that. The architecture, and, and this is our little... You'll see, uh, prompt wrangler is our little mascot for our company, so we made a lot of graphics for these slides.

[6:24](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=384s) But, uh, basically, give it tools and then get out of the way is what a one-liner of the architecture is today. I think

[6:35](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=395s) if you've been building on top of LLMs for a little bit, this has not always been true. Obviously, tool calls haven't always existed, and tool calls is kind of this new abstraction for JSON formatting, and if you remember the GitHub libraries like Jsonformer and stuff like that in the olden days.

[6:51](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=411s) But give it tools, get out of the way. Uh, the models are built for these things and being trained to get better at tool calling and better at this.

[7:01](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=421s) So the more you wanna over-optimize, and every engineer, uh, including my- especially myself, loves to over-optimize. And when you first have an idea of how to build the agent, you're gonna sit down and say, "Oh, and then I'm gonna prevent this hallucination by doing this prompt, and then this prompt, and then this prompt."

[7:17](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=437s) Don't do that. Just a simple loop and get out of the way, and just delete scaffolding, and less, less scaffolding, more model is kind of the tagline here. And, you know, this is, uh, the leaderboard from this week.

[7:34](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=454s) Obviously, these models are getting better and better. Uh, we could have a whole conversation, and I'm sure there's been many conversations about, is it slowing down, is it plateauing?

[7:43](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=463s) It doesn't really matter for th- [laughs] this talk. It-- we know it's getting better, and they're getting better at tool calling, and they're getting better optimized for running autonomously. And don't...

[7:54](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=474s) This is... I, I think Anthropic calls this, like, the AGI pill to-- way to think about it, is don't try to over-engineer around model flaws today, because a lot of the things will just get better, and you'll be wasting your time.

[8:09](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=489s) So here's the philosophy the way I see it of Claude Code. Ignoring embeddings, ignoring classifiers, ignoring pattern matching. The-- we had this whole RAG thing. Actually, Cursor's bringing back a little bit of RAG in how they're doing it, and they're mixing and matching, but I think the genius with Claude Code is th- they, they scratched all this

[8:29](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=509s) and they said, "We don't need all these fancy, uh, paradigms to get a- around how the model's bad. Let's just make a better model and then let it, let it cook." [laughs]

[8:39](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=519s) And, uh, just leaning, uh, uh, on these tool calls and

[8:46](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=526s) simplifying the tool calls, which is a very important part, part. Instead of having a workflow where the master prompt can break into three different branches and then go into four different branches, there, there's really just a few simple tool calls, uh, including Grep instead of RAG, and, uh...

[9:06](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=546s) Yeah, and that's kinda what it's trained on. So, uh, these are very optimized tool-calling models. So this is,

[9:15](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=555s) uh, [laughs] the zen of Python if, if you guys are familiar, if you do import this in Python. This is... I love this philosophy when it comes to building systems, and I think it's really

[9:26](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=566s) apt for how Claude Code was built. So really just simple is better than complex. Complex is better than complicated. Flat is better than nested. This is, this is all you need to...

[9:36](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=576s) This is the whole talk. [laughs] This is all you need to know about how Claude Code works and why it works specifically. That just, in eng-- We're going back to engineering principles such that simple design is better design.

[9:49](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=589s) Uh, I think this is true whether you're building a,

[9:55](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=595s) uh, database schema, uh, but this is also true when you're building these auten- au- autonomous coding agents. So let's... I'm gonna now kinda break down all the specific parts of this coding agent and, uh, why I think they're interesting.

[10:12](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=612s) So the first is the constitution. Now, a lot of this stuff we kinda take for granted, even though they started doing it a month or two ago, or maybe three or four months ago.

[10:20](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=620s) So this is the CLAUDE.md, Codex or others use AGENTS.md. The interesting thing, uh, I think, I assume most of you know what it is. Uh, it's, again, it's where you put the instructions for your library, but the interesting thing about this is

[10:36](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=636s) it's basically the team saying, we don't need to over-engineer a system where the model f- first researches the repo and Cursor, uh, like Cursor 1.0, a- as you know, makes a vector DB locally to understand the repo and kind of does all this research.

[10:55](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=655s) They're just saying, "Eh, just put a markdown file. Let the user change stuff when they need. Let the agent change stuff when they need." Very simple and kind of goes back to prompt engineering, which I'm a little biased towards because PromptLayer is a prompt engineering platform, but, uh, everything's prompt engineering at the end of the day,

[11:13](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=673s) or context engineering. Everything is how do you, uh, how do you adapt these general purpose models for your usage? And the simplest answer is the best one here, I think.

[11:24](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=684s) So this, this is the core of the system. It's just a simple master loop. Uh, and, and this is actually kind of revolutionary considering how we used to build agents.

[11:38](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=698s) Everything in Claude Code and, and all the coding agents today, Codex and, and, and, uh, the new Cursor and Amp and all that, it's just one while loop with tool calls just running the master while loop, calling the tools, and going back to the master while loop.

[11:52](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=712s) This is [laughs] basically four lines of what it's called. I think they call it N0 internally, uh, at least based on my research. But while there are tool calls, run the tool, give the tool results to the model, and do it again until there's no tool calls, and then Ask the user what to do.

[12:11](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=731s) The first time I did this, uh, the first time I used tool calls, it was very shocking to me that the models are so good at just knowing when to keep calling the tool and knowing when to fix their mistake.

[12:22](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=742s) And I think that's one of the most interesting thing about LLMs, just they're really good at fixing mistakes and being flexible. And the more, just going back, the more you lean on the model to explore and, uh, figure it out, the better and more robust your system is gonna be when it comes to better models.

[12:45](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=765s) So, so these are the core tools, uh, we have in Claude Code today, and to be honest, these change every day. You know, they're doing new releases every few days, but these are the core ones that I found most interesting to talk about.

[13:01](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=781s) Uh, there could be 15 tomorrow. There could be down to five tomorrow, but this is what I find interesting. So first of all, read. Uh, yeah, they could just do a cat, uh, but what's interesting is read is we have token limits.

[13:16](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=796s) So y- if you've used Claude Code a lot, you've seen that sometimes it'll say, "This file's too big," or something like that. That's why it's worth building this read tool.

[13:25](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=805s) Grep glob. Uh, this one's very interesting too because it goes against a lot of the wisdom at the time of using RAG and using vectors. And I'm not saying RAG has no place by the way either, but in these general purpose agents, Grep is good and, and, and Grep is, uh, how users would do it.

[13:44](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=824s) And I think that's actually a high level point here. As y- as you're, a- as I'm talking about these tools, remember, these are all human tasks. They're not... We're not making up a brand-new tool for the model to use.

[13:56](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=836s) We're kind of just mimicking the human actions and what you and I would do if we were at a terminal trying to fix a problem. Edit. Edit makes sense.

[14:04](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=844s) I think the interesting thing to note in edit is it's using diffs, and it's not rewriting files most of the time. Uh, way faster, way m- way, uh, less context used, but also way less,

[14:17](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=857s) uh, issues. Uh, if, if I asked you to... If I, if I gave you these slides and asked you to review the slides, and you read it and had to write down all the slides for me in your new revisions versus if you could just cross out things in the paper, the crossing out is way easier.

[14:33](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=873s) Diff is kind of a natural thing to prevent mistakes. Bash. Bash is, uh, Bash is the core thing here, I think. You could probably get rid of all these tools and only have Bash, and the first time I saw this, when, when you run something in Claude Code and Claude Code creates a Python file and then runs

[14:53](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=893s) the Python file, then deletes the Python file, that's, that's the beauty of why this thing works. So Bash is the most important, I'd say. Web search, web fetch. Uh, the interesting thing about these is they mo- move it to a cheaper and faster model.

[15:08](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=908s) So for example, if you're building a, some sort of agent maybe on your platform, and you're building an agent, and it needs to connect to some endpoints, some list of endpoints, might be worth to bring that into a kind of sub tier as opposed to that master while loop.

[15:24](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=924s) That's why this is its own tool. To-dos. Uh, we've all seen, seen to-dos. I'll talk about it a little bit more later, but keeping the model on track, steerability, and then tasks.

[15:34](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=934s) Tasks is very interesting. It's context management. It's how do we, how do we run this long process, read this whole file without cluttering the context? Because the biggest enemy here is when your context is full, the model gets stupid [laughs] for lack of better word.

[15:50](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=950s) So basically, Bash is all you need. Uh, I think this is the one thing I wanna drill down. The amazing thing about... There's two amazing things about Bash for coding agents.

[15:59](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=959s) The first is that it's simple, uh, and it does everything. It's, it's very robust, but the second thing that's equally important is there's so much training data on it because that's what we use.

[16:11](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=971s) It's not... It's the reason that models are not as good at Rust or less common programming languages, just because there's less people doing it.

[16:22](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=982s) So it's really the universal adapter. Um, you've thousands of tools. You could do anything. Uh, this is that Python example I gave. I, I, I always find it so cool when it does the Python script thing or creates tests, and I always have to tell it not to.

[16:35](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=995s) But it... All these shell tools are in it, and this is... I mean, I find myself using Claude Code to spin up local environments where normally I'd have like five commands written down on some file somewhere, and then they get out of date.

[16:49](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1009s) It's really good at figuring this stuff out and running the stuff you'd wanna do. Uh, and it specifically lets the model try things.

[16:58](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1018s) So, uh, yeah, the other suggestions here and the tool usage, uh, I think

[17:06](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1026s) there's a little bit of a system prompt, uh, that tells it which to use and when to use which tool over which, and this changes a lot, but the, these are kind of like the edge cases and the corners you find the model getting stuck in.

[17:17](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1037s) So reading before editing, uh, they actually mas- make you do that using Grep, the tool, instead of the Bash. So if you look at the tool list here, there's a special Grep tool.

[17:30](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1050s) Uh, there could be a lot of reasons for that. I think security is a big one, uh, and sandboxing, but then also just that token limit thing. Running independent operations in parallel, uh, so kind of pushing the model to do that more, and then also, like, these trivial things like quoting paths with spaces.

[17:47](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1067s) It's just the common, common things I'm sure they're just dogfooding a lot at Anthropic, and they find it, and they're like, "All right, we'll throw it in the system prompt."

[17:55](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1075s) Okay, so let's talk about to-do lists. Uh, now again, a very common thing, but was not a common thing before. The, the [laughs]... So this is actually, uh, I think a to-do list for, from some of my research for this slide deck.

[18:09](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1089s) Um, but- The really interesting thing about to-do lists is that they're structured, but not structurally enforced. So here are the rules, one task at a time, uh, mark them completed.

[18:24](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1104s) This is kind of stuff you would expect, uh, keep working on the in progress if there's block, uh, blocks or errors, and kind of break up the tasks into different instructions.

[18:36](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1116s) But the most interesting thing to me is it's not enforced deterministically. It's purely prompt-based. It's purely in the system prompt. It's purely because our models are just good at instruction following now, and this would not have worked a year ago.

[18:51](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1131s) This would not have worked two years ago. Um, there's tool descriptions at the top of the system prompt. We're kind of, uh, injecting the to-dos into the system prompt.

[19:02](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1142s) Uh, there's... They're not, uh, but it, but it's not enforced in actual code. And again, uh, maybe there's other agents that take an opposite path. Uh, I just found this pretty interesting that this, at least as a user, makes a big difference, and it doesn't even see...

[19:18](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1158s) It seems, it was, it seems like it was very simple to implement, almost a, [chuckles] a weekend project someone did and seemed to work. Could be wrong about that, about that as well.

[19:27](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1167s) But, uh, um, so yeah, it, it's literally a function call. Uh, it, it's the first time you ask something, the reasoning exports this to-do block, and I'll show you what the structure is on the next slide.

[19:40](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1180s) Uh, there's IDs. There, there's some kind of structured schema and determinism, but

[19:47](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1187s) it, it's just injected there. So here's a example of what it could look like. You get a version, you get your ID, uh, a title of the to-do, and then it could actually inject evidence.

[19:59](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1199s) So this is, uh, seemingly arbitrary blobs of data it could use, and the IDs are hashes that it could then refer to, title something human readable. But this is, uh, just another way to structure the data.

[20:14](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1214s) And in the same way that you're gonna organize your desk when you work, this is how we're trying to organize the model.

[20:21](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1221s) So I think there's, uh, these are kind of the four benefits we're getting. We're forcing it to plan. Uh, we get to resume after crashes, uh, Claude Code fails.

[20:33](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1233s) I think UX is a big part of this. As a user, you know how it's going. It's not just running off in a loop for forty minutes without any, uh, signal to you.

[20:42](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1242s) So UX is non-negligible, even though UX might not make it a better coding agent, it might make it better for us all to use, and, uh, the steerability one.

[20:52](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1252s) So here's two other parts that were under the hood. AsyncBuffer, so they called it H2A. Uh, it's kind of, uh, the IO process and how to decouple it from reasoning, and, and how to manage context in a way that you're not just stuffing everything you're seeing in the terminal and everything back into the model, which again, context

[21:12](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1272s) is our biggest enemy here. It's gonna make the model stupider. So we need to, uh, be a little bit smart about that and, and how we do compact and how we do summarization.

[21:22](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1282s) So here you see when it reaches capacity, it kind of drops the middle, summarizes the head and tail. Um, then we have the, uh, uh, that's the context compressor there.

[21:32](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1292s) So what is the limit? Ninety-two percent it seems like something like that. Uh, and, and how does it, how does it save long-term storage? That's actually another kind of advantage of Bash, in my opinion, and having a sandbox.

[21:47](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1307s) I would even make a prediction here that all your, all ChatGPT windows, all Claude windows are gonna come with a sandbox in the near future. It's just so much better because you can store that long-term memory, and I do this all the time.

[22:00](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1320s) I have, I have Claude Code skills for deep research and stuff like that, and I'm always instructing it, "Save markdown files," because the shorter the context, the quicker it is and the smarter it is.

[22:12](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1332s) So this is what I'm most excited about. We don't need DAGs like this. We...

[22:18](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1338s) I'll give you, I'll give you a real example. Uh, so some users at PromptLayer, uh, different agents like customer support agent, basically everybody was building DAGs like this for the last two, two and a half years.

[22:32](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1352s) Uh, and it was crazy. Hundreds of nodes of, okay, this, if this user wants a refund, route them to this prompt, if they want this, and a lot of, uh, classifying prompts.

[22:45](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1365s) The advantage of this is you can kind of guarantee there's not gonna be hallucinations or guarantee there's not gonna be

[22:52](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1372s) refunds to people who shouldn't be having refunds or kind of the, that pro... It, it solves the prompt injection problem because if you're in a prompt that purely classifies it as X or Y, injecting doesn't really matter, especially if you throw out the context.

[23:05](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1385s) Now, we kind of brought back, bring back that attack vector, but the, but the major benefit is we don't have to deal with this web of engineering, uh, madness. [chuckles]

[23:15](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1395s) And, uh, it just, it's 10X easier to develop these things, 10X more maintainable, and it actually works way better because our models are just good now.

[23:24](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1404s) So this is, this is kind of a takeaway is rely on the model. Uh, when in doubt, don't, don't try to think through every edge case and think through every if statement.

[23:36](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1416s) Just rely on the model to explore and figure it out. And I was actually, two days ago, I think, or yesterday, sometime this week, I was doing a, uh, a experiment on our dashboard to add like trying these browser agents, and I wanted to see if I could add little titles to all our buttons, and it would

[23:55](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1435s) help the agent navigate our website automatically. And it actually made it worse, surprisingly. Uh, and maybe I could run it again, and maybe I did something wrong with this test, but it made the agent navigate PromptLayer worse because it was getting distracted because I was telling it, "You have to click this button, then you have to

[24:11](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1451s) click this button," and then- It's, it, it didn't know what to do. So it's better to rely on exploration. You have a question?

[24:19](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1459s) Yeah. I'll, I'll push back a little bit.

[24:22](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1462s) Please.

[24:23](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1463s) I'll admit any scaffolding we create today to resolve the idiosyncrasies of limitations will be, like, that'll be obsolete three to six months. Even if that's the case, they help a little bit today, I don't...

[24:40](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1480s) How do you balance that, like, wasted engineering to solve a problem we only have for three months?

[24:46](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1486s) It's a great question. So just to repeat, uh, the question is basically,

[24:51](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1491s) uh, what is the trade-off between solving the actual problems we have today, and if you're relying on the model that can't do it yet, but it'll be able to do it in three months, right?

[25:00](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1500s) Um, it's case by case. It depends what you're building. If you're building a chatbot for a bank, you probably [laughs] do wanna be a little bit more comp- be careful.

[25:09](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1509s) To me, the happy middle ground is to use this agent paradigm of a master while loop and tool calls, but make your tool calls very rigorous. So I think it's okay to have a tool call that looks like this or looks like half of this, uh, in the same way that Claude Code uses read as a tool

[25:29](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1529s) call or grep as a tool call. So for the edge cases,

[25:34](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1534s) throw it in a structured tool that you can then eval and version and stuff like that, and I could talk, I'm gonna talk a little bit more about that later.

[25:41](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1541s) But throw it in that structured tool, but for everything else, uh, for the exploration phase, leave it to the model or throw some system prompt. Uh, so it's a trade-off, and it's very use case dependent, but I think it's a good question.

[25:58](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1558s) Thank you. So yeah, uh, just back to Claude Code, uh, we're, we're getting rid of all this stuff. We're saying we don't want ML-based intent detection. We don't want regex.

[26:08](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1568s) We don't want the... I mean, it uses regex a little bit, but we don't want regex baked into it. We don't want classifiers. And, and there was a long time, we actually built a product for PromptLayer.

[26:17](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1577s) We never released it because it was only a prototype of using a ML-based, like a non-LLM-based classifier in your prompt pipeline instead of LLMs. And a lot of people have a lot of su- success with it, but it, it feels more and more like it's not gonna be that helpful unless cost is a huge concern for you.

[26:36](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1596s) And even then, cost is, the smaller models, is going less and less as, uh, kind of financial engineering between all these companies pays for our tokens. [laughs] Um, so Claude does also s- this smart thing, I think, with the trigger phrases.

[26:52](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1612s) You know, you have think, think hard, think harder, and ultrathink is my favorite. Uh, and this lets us use the reasoning budget, the reasoning token budget, as another parameter that the model can adjust.

[27:05](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1625s) And this is actually ... The model can adjust this, but this is how we force it to adjust. And as opposed to you could make a tool call for hard planning, and actually there's some coding agents that do this, or you can, uh, let the user specify it and then just on the fly change it.

[27:23](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1643s) So this is, this is one of the biggest topics here, sandboxing and permissions. I'm gonna be completely honest, it's the most boring part of this [laughs] to me because I just run it on YOLO mode half the time. [laughs]

[27:35](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1655s) Um, it's, uh, [laughs] some people on our team actually dropped all their local databases, so you do have to be careful. Uh, so, uh, you know, w- we don't YOLO mode with our enterprise customers, obviously.

[27:49](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1669s) But, uh, I, but, but I think this stuff is ... It feels like it's gonna be solved, but, but we do need to know how it works a little bit.

[27:57](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1677s) So there's a big issue of inj- prompt injection from the internet. If you're connecting this agent that has shell access and you're doing a web fetch, that's a pretty big attack vector.

[28:11](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1691s) Uh, so there's some containerization of that. There's s- blocking URLs. You could see Claude Code's pretty annoying about can I fetch from this URL? Can I do this? And it kind of puts it into a sub-agent.

[28:23](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1703s) And, uh, yeah, uh, most of the, most of the complex code here is in this sandboxing and permission set. I think there's this whole pipeline to gate Bash commands, so

[28:36](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1716s) it, depending on the prefix, is how it goes through the sandboxing environment. And a lot of the other models work differently here, uh, but this is how Claude Code does it.

[28:46](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1726s) I'll explain the other ones later at the end.

[28:51](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1731s) The next topic, uh, of relevance here is sub-agents. Uh, so this is going back to context management and this, this problem we keep going back to of the longer context the, the stupider our agent is.

[29:02](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1742s) This is a, this is an answer to it. So using sub-agents for specific tasks, and the key with the sub-agent is it has its own context, and it feeds back only the results.

[29:12](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1752s) And this is how you don't clutter it. So we got the researcher. These are just four examples, researcher, docs reader, test runner, code reviewer. In that example I was talking about earlier when I added all the tags to our website to let the agent do it better, I, obviously, I used a coding agent to do that, and

[29:29](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1769s) I said, "Read our docs first and then do it." And it's gonna do this in a sub-agent. It's gonna feed back the information. And the, the key thing here is the forks of the agent and how we aggregate it back into our main context.

[29:44](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1784s) So here's an example. I think this is actually very interesting. I wanna call out a thing or two here. So task is what a sub-agent is. We're giving task two things, description and a prompt.

[29:56](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1796s) The description is what the user's gonna see, so you're gonna say, "Task, uh, find default chat context instantiation," or something. And then the prompt, you're gonna give a long string, which is really interesting because now we have the coding agent prompting its own agents.

[30:13](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1813s) And I've actually used this paradigm in agents I've built for our product. Uh, if you can- You can just have the agent stuff as much information as it wants in this string, and if we're going back to relying on the model, if this task returns an error, now it could stuff even more information, and let it solve

[30:33](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1833s) the problems. It's better to be flexible rather than rigid.

[30:37](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1837s) If I was building this, I would consider switching a string to maybe an object here, uh, depending on what you're building, and maybe let it give actually more structured data.

[30:46](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1846s) Yes.

[30:47](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1847s) So I can see this prompt has quite a couple sentences. Is that in the main agent? Is that taking the context of the main agent, or is there, like, you know, some sort of intermediate step where, um, the sub-agent double reads over, you know, like, what the main agent is doing, and then, you know, kind of generates

[31:04](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1864s) its own slightly longer prompt or something?

[31:06](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1866s) Right. So the question is: Does the task just get the prompt here, or does it also get your chat history? Is that the question?

[31:15](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1875s) Yeah.

[31:15](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1875s) No, the, the question is, is, are all of the... I have my main agent. Are, is all of this in the system prompt of the main agent to inform how that prompts the sub-agent?

[31:24](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1884s) No, no.

[31:25](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1885s) Okay.

[31:25](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1885s) Like, it's not in the system prompt. It's in the whole context. Is the, all of this the context of the main agent?

[31:33](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1893s) The task it calls, or, or the, you're saying the structure for the task.

[31:37](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1897s) This whole JSON array, like, or, or-

[31:39](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1899s) Yes

[31:40](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1900s) ...

[31:40](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1900s) So this is a tool call. So the tool call structure of what a task is, is in the main agent. Uh, and then these are generated on the fly.

[31:49](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1909s) Uh, so as you wanna write a task, it's generating the description and the prompt. Task is a tool call that could be run in parallel, and then they're returning the results of it.

[32:00](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1920s) Hopefully, that helps.

[32:02](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1922s) Thank you.

[32:03](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1923s) Um, so we could go back to the system prompt. So there's some leaks of the Claude Code system prompt, so that's what I'm basing this on. Uh, you can find it online.

[32:13](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1933s) Um, here are some things I, I noted from it. Uh, concise outputs, uh, obviously, don't give anything too long. No, "Here is" or "I will," just do the, do the task the user wants.

[32:28](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1948s) Uh, kind of pushing it to m- use tools more, more instead of text explanations, obviously. I think when we, we've all built coding agents, and when we do it, it usually says, "Hey, I wanna run this SQL."

[32:40](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1960s) No, push it to use the tool. Um, matching the existing code, not adding comments. This one does not work for me, but, uh- [laughs] ... running commands in parallel extensively, and then the to-dos and stuff like that.

[32:54](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1974s) There's a lot that you can nudge it to do with the system prompts, but as you see, I think there's a really interesting point to the earlier question you had about where, what's the trade-off between DAGs and loops.

[33:08](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1988s) A lot of these things, you could see are, feel like they came from someone using it, Claude Code, and saying, "Oh, if only it did this a little less," or, "If it did this a little bit more."

[33:19](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1999s) That's where prompting comes in, because it's so easy to iterate, and it's not, you're not, it's not a hard requirement, but if only it said, "Here is a little bit more."

[33:28](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2008s) It's okay to say it sometimes, but... All right, skills. Skills is great. It's, uh, slightly newer. I've, I honestly got convinced of it only recently. So good. I built these slides with skills.

[33:41](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2021s) Uh, it's basically, I think in the context of this talk about architecture, let's think of it as a extendable system prompt. So in the same way that we don't wanna clutter the context, there's a lot of different type of tasks you're gonna need to do where you want a lot more context.

[33:58](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2038s) So this is how we give Claude Code a few options of how it could tap into more information. Here are some examples. Uh, I use this for, I have a skill for docs updates to tell it my writing style and h- and my product.

[34:14](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2054s) So if I wanna do a docs update, I say use that skill, load in that skill. Uh, editing Microsoft Office, uh, uh, Microsoft Do- Microsoft Word and Excel, um, I, I don't use this, but I've seen a lot of people using it.

[34:27](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2067s) It kind of, like, decompiles the p- fi- it's really cool. Uh, but it lets Claude Co- Code do this. Design style guide, this is a common one, deep research.

[34:36](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2076s) I, the other day, I threw in a, like, article or GitHub, uh, repo on how deep research works, and I said, "Rebuild this as a Claude Code skill." Works so well.

[34:46](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2086s) It's amazing. So unified diffing, I think this is worth its own slide. Uh, it's very obvious, probably not too much we need to talk about here, but it makes this so much better, and it makes the token limit s- shorter, it makes it faster, it makes it less prone to mistakes, like I gave with that example, when

[35:07](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2107s) you rewrite an essay versus marking it with a red line. It's just better. I highly recommend using diffing in any agents you're doing. Unified diff is a standard. When I looked into a lot of these coding agents, some actually built their own kind of standard, uh, and, like, with slight variations on unified diff, because you don't always

[35:27](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2127s) need the line numbers, and... But unified diff works. You had a question?

[35:32](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2132s) To go back to skills, I are, uh... I don't know if anyone's seen the Claude, the Claude Code warns you in, in yellow text if your CLAUDE.md gets, like, greater than 40K characters.

[35:44](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2144s) And so I was like, "Okay, I'm fucking up. Let me break this down into skills." So I be- spent some time, and then Claude ignored all of my skills, and, uh, so I put them somewhere else.

[35:54](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2154s) So what am I... I don't know. Skills feel globally, uh, misunderstood or, uh, like, not... I don't know. I'm missing something. Um, help me understand. [laughs]

[36:05](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2165s) Same.

[36:06](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2166s) Yeah, so the, the question was on... Okay, so Claude Code system, CLAUDE.md, it tells you when it's too long, so, uh, you move it into skills, and then it's not recognizing the skills and not picking it up when it's needed.

[36:20](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2180s) It ignores.

[36:21](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2181s) Yeah. Take that up with the Anthropic team, I'd say. [laughs] Uh, but that's also a good example of maybe the system prompt-

[36:31](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2191s) You need to invoke them and, like, the agent itself shouldn't, like, just call them all the time or-

[36:39](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2199s) Right

[36:39](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2199s) ... do the other thing.

[36:39](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2199s) It does give a desc- description of each skill to the model, or it should, uh, tell it, "Okay, here's, like, a one-liner about each skill." So theoretically, in a perfect world, it would pick up all the skills all the time, but you're right, I generally have to call the skill myself manually.

[36:56](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2216s) I- but I think this is a good tie-back into when is prompting the right solution or when is the DAG the right solution, or maybe this is a model training problem.

[37:07](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2227s) Maybe they need to do a little bit more in post-training of getting the model to call the skills is almost like calling a tool call. Uh, you have to know when to call it.

[37:18](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2238s) So maybe this is just a, a functionality that's not that good yet, but I think the paradigm is very interesting. But it's not perfect [laughs] as we're learning.

[37:28](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2248s) So diffing, we just talked about. What's next? So this is more opinion based, but where I see these things going and where the next kind of innovations might likely be.

[37:39](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2259s) So I, I th- there's two schools of thoughts here. A lot of people think we're gonna have one master loop with hundreds of tool calls and just tool calling is gonna get much better.

[37:50](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2270s) That's highly likely. Uh, I take the alternate view, which I think we need to reduce r- the tool calls as much as possible and just go back to just bash and maybe even put scripts in the local directory.

[38:04](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2284s) I think I am on the proponent of one mega tool call instead of a lot of tool calls. Maybe not actually one. I actually think that slide I showed you before is probably a good list, but a lot of people think we need hundreds of tool calls.

[38:17](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2297s) I just don't think it's going there. Adaptive budgets, uh, adjusting reasoning. We do this a little bit, uh, the thinking and ultrathink and stuff like that, but I, I think reasoning models as a tool makes a lot of sense as a paradigm.

[38:32](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2312s) Can you use ... I think a lot of us would make a trade-off of a twenty times quicker model with slightly stupider results and being able to call a tool call for a very good model.

[38:44](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2324s) I think that's a trade-off we'd, we'd make in a lot of cases. Maybe not our planner. Maybe we go to the planner first with GPT-5.1-Codex or Opus or whatever if the, when the new Opus comes out.

[38:54](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2334s) Uh, but I think, I think there's a lot of, uh, mix and matching we can do, and that's, I think, the next frontier. And I think the last frontier, I think there's a lot we can learn from to-do lists and, and new first class paradigms we can build.

[39:08](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2348s) Skills is another example of a first class paradigm we can kind of try to build into it. Maybe it doesn't work perfectly, uh, but I think there's a, I think there's a lot of new discoveries to be made there, in my opinion.

[39:19](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2359s) Do I have them? I don't know. Uh, so now I, I wanna h- for the, for the l- latter part of this talk, I wanna talk about the other frontier agents and the other philosophies they've designed, phils- philosophies they've chosen.

[39:33](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2373s) And we all have the benefit, we can mix and match. When we're building our agent, we can do whatever we want and learn from the best. And the frontier labs are very good at this.

[39:43](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2383s) So, uh, something I like to go back to a lot, I call it the AI therapist problem. May- maybe there's a better name to give it. Uh, but I believe there's a lot of problems, the most interesting AI problems around, there isn't a global maximum.

[39:58](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2398s) Meaning, all right, we're in New York City. If I need to see a therapist, there's six on every block here. There's no global answer for what the best therapist is.

[40:09](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2409s) There's different strategies. There's a therapist that does meditation or CBT or maybe one that gives you ayahuasca. A- and these are just kind of, like, different strategies for the same goal, in the same way that if you're building an AI therapist, there isn't a global maxima.

[40:25](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2425s) This is kind of my anti-AGI take, but this is also the take to say that when you're building these applications, taste comes into it a lot and design architecture matters a lot.

[40:36](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2436s) You can have five different coding agents that are all amazing. Nobody knows which one ... Today, nobody knows which one's best, to be honest. I don't think Anthropic knows.

[40:44](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2444s) I don't think OpenAI knows. I don't think Sourcegraph knows. Nobody knows whose has the best, but some are better at some things. I personally like Claude Code for, I said, like, running my local dev environment or using Git or using these kind of, like, human actions that require back and forth.

[40:59](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2459s) But I go to Codex for the hard problems, or I go to Composer from Cursor because it's faster. And there's a lot ... Basically, all this to say there's value in having different philosophies here, and I don't think there's gonna be one winner to this.

[41:14](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2474s) I think there's gonna be different winners for different use cases. And, and this is not just coding agents, by the way. This is all AI products. This is, this is kind of why our whole company focuses on domain experts and bringing in the PM and the, the, the subject matter expert into it, because that's how you build

[41:30](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2490s) defensibility. So here are the perspectives the way I see it. This is not a complete list of coding agents, but these are the ones that I think are the most interesting.

[41:39](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2499s) Claude Code, I think, I think to me, it wins in user-friendliness and simplicity. Uh, like I said, if I'm doing something that requires a lot of applications that ...

[41:49](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2509s) Git. Git's just the best example. If I wanna make a PR, I'm going to Claude Code. Codex, uh, context. It's really good at context management. Uh, it feels powerful.

[41:59](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2519s) Do I have the evidence to show you that it's more powerful? Probably not. But, uh, it feels that way to me. And the market feel ... There's a whole another conversation here to say the market knows best and what people talk about knows best, but I don't know if they know either.

[42:14](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2534s) Cursor IDE is kind of that perspective, model agnostic. It's faster. Factory, uh, makes Droid. Uh, great team. They were here too. Uh, they have multiple ... They, they really specialize these Droid sub-agents they have.

[42:28](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2548s) So that's kind of their edge, and that's maybe a DAG conversation too, or maybe a model training. Uh, Cognition, uh, so Devin, uh, kind of this end-to-end autonomy, self-reflection, Amp, which I'll talk about more in a second.

[42:42](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2562s) They have a lot of interesting perspectives, and actually I find them very exciting these days. Free, it's model agnostic, uh, and there's a lot of UX sugar for users.

[42:52](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2572s) And I- actually, I love their design. Their, their talks at this, this conference, they, they, they have very, very unique perspectives. So let's start with Codex because it's a popular one.

[43:03](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2583s) So it's pretty similar to Claude Code. Uh, same master while loop. Most of these do, because that's just the winning architecture. Uh, interestingly, Rust core, uh, the cool thing is it's open source, so you can actually use Codex to understand how Codex works, which is kind of what I did.

[43:20](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2600s) Um, it's a little more event-driven, a little more, uh, work went into concurrent threading here, uh, kind of submission queues, event outputs, kind of the, the thing I was talking about with the IO buffer in Claude Code, I think they do it a little bit differently.

[43:39](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2619s) Uh, sandboxing is very different, so theirs is more, y- I mean, you could see here macOS seatbelt and Linux Landlock. Theirs is more kernel-based. Uh, and then

[43:50](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2630s) sta- kind of this, it's all under threading and, and permissions is how I'd say it's mostly different. And then the real difference is the model [laughs] to be honest. Uh, so this is a, this is actually me using Claude Code to understand how Codex works.

[44:08](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2648s) Uh, so you see we have a few Explore. I didn't talk about Explore, but, uh, it's, uh, it's a, it's another sub-agent type. As y- as I, as I mentioned, these go in and out.

[44:18](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2658s) Uh, but yeah, this is researching Codex with Claude Code. It's always a fun thing to do. So let's talk about Amp.

[44:25](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2665s) So this is Sourcegraph's coding agent. I, it has a free tier. That's just a cool perspective in my opinion. Uh, they leverage kind of these excess tokens, uh, from providers and they give ads.

[44:37](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2677s) So we actually have an ad on them. I think it's a cool... I'm pro-ad. A lot of people are anti-ad. I think it's one of my hot takes, but I like it.

[44:45](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2685s) They don't have a model selector. This is very interesting too. This is its own perspective. Uh, it actually helps them move faster because you're, you have less of an exact expectation of what the output is because you know they might be switching models here and there.

[45:00](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2700s) So that changes how they develop. And then, uh, I think their vision is pretty interesting. Uh, their vision is, how do we build not just the best agent, but how do we build the agent that works with the most agent-friendly environments?

[45:18](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2718s) And actually, Factory gave a talk similar to this as well. But how do, how do you build a hermetically sealed, uh, a, like, coding repo that the agent can run tests on?

[45:28](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2728s) How do you build the feedback loop? Because that's kind of the Holy Grail. That's how we build an autonomous agent. And how do we, uh, I'd love to see the front end version of this.

[45:35](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2735s) How do we let it look at its own design and make it better and go back and forth? And this is kind of their guiding philosophy, and you could boil it down to the agent perspective, as I've been calling it.

[45:48](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2748s) I think they do interesting stuff with context. So we're all familiar with Compact. It's the worst. You have to wait ten min- I don't know why it takes so long.

[45:56](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2756s) Uh, and if you're not familiar, it's summarizing your chat window when the context gets too high and giving the summary. So they have something called Handoff, which makes me think of, if you, if any was a, anyone was a Call of Duty player back in the day, switch weapons.

[46:09](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2769s) It's faster than reloading. And, uh, that's what Handoff is. It, you're, you're just starting a new thread and you're giving it the information it needs for a new thread.

[46:18](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2778s) That feels like the winning strategy to me. Could be wrong, but maybe you need both. That's where they're pushing it. And I, I kind of like that. I, they give, they give a very fresh perspective.

[46:28](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2788s) So the second thing is model choice. This is the reasoning knobs, uh, and their view on it. They have fast, smart, and oracle. So they lean even more heavily into, we have different models.

[46:41](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2801s) We're not telling you what oracle is. They tell you, but we're willing to switch what oracle is, but we're gonna use oracle when we have a very hard problem.

[46:50](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2810s) So yeah, so that's Amp. Let's go to Cursor's Agent. I think Cursor's Agent has a very interesting perspective here. First, obviously, it's UI. Uh, UI first, not CLI. I think they might have a CLI, not entirely sure, but the UI is the interesting part.

[47:06](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2826s) It's just so fast, their new model Composer. It's distilled. They have, they have the data. They actually made, in my opinion, people interested in fine-tuning again. Fine-tuning, it was almost, uh, we'd never recommend it to our customers, but Composer shows you that you can actually build defensibility based on your data again, which [laughs], which is, uh, surprising.

[47:28](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2848s) But, uh, yeah, Cursor's Agent Composer, I've been almost switching completely to it since because it's just so fast. It's almost too fast. Accidentally pushed to master on one of my personal projects, uh, so you don't, you don't want that always.

[47:40](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2860s) Uh, but Cursor was just the crowd favorite. And, and I want to give a lot of, uh, props to their team. They built iteratively. The first version of Cursor was so bad and it was...

[47:52](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2872s) And we all used, I used it because it's a VS code for, for it, I have nothing to lose, and it's gotten so good. It's such a good piece of software and it's a great team.

[48:00](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2880s) And, uh, but I, I'll say the same thing can be said about OpenAI's Codex models. They're not quite as fast, but they are optimized for these coding agents and they are distilled.

[48:11](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2891s) And I could see OpenAI coming out with a really fast model here because they also have the data.

[48:18](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2898s) So h- here's a picture. Um, I think you could... This is a picture they put on their blog, and you could see what their perspective is on coding agents here, just based on the fact that they show you the three models they're running.

[48:30](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2910s) So they're offering Composer, but they're letting you use the state of the art because they know that maybe GPT-5.1 is better at planning, or here it's 5, but now we have 5.1

[48:42](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2922s) So here begs the big question, which one should we all use? Which architecture is best? What should we do? And, uh, my opinion here is that benchmarks are pretty useless.

[48:55](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2935s) Benchmarks have become marketing [chuckles] for a lot of these model providers. Every model beats the benchmarks. I don't know how that happens, but [chuckles]

[49:04](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2944s) I think there's a, there's world where evals matter here, and

[49:09](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2949s) the question is what you can eval. The question is how this whole simplis- so simple while loop architecture that I've been kind of trying to push based on my understanding of it actually makes it harder to eval because if we're relying more on model flexibility, how do you test it?

[49:26](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2966s) You could run an integration test, kind of this end-to-end test, and just say, "Does it fix the problem?" That's one way to do it. You could break it up.

[49:33](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2973s) You could kind of do point in time snapshots and say, "Hey, I'm gonna give a context to my chatbot from like a half-finished conversation where I know it should be running a specific tool call."

[49:43](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2983s) I could run those, uh, I c- or I could maybe just run a back test and say, how, how often does it change the tools? I think there's also another concept here that's starting to be developed called agent smell, or at least I'm calling it agent smell.

[49:57](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2997s) So run an agent and see how many times does it call a tool call, how many times does it retry, how long does it take? And these are all surface level metrics, but it's really good for sanity checking.

[50:06](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3006s) And these things are hard to eval. There's a lot that goes into it. I'll show you an example of what I did, uh, just to kind of dive into it.

[50:15](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3015s) But, but on that subject, maybe I'll just say one more thing. I would break it down ment- me- my mental model is you could do an end-to-end test, you can do a point in time test, or what I most often recommend is just do a back test.

[50:31](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3031s) Start with back test, start capturing historical data, and then just rerun it. So yeah, let me give you, uh, this example. So basically, what I have here... So this is a screenshot of PromptLayer.

[50:42](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3042s) This is our... Our evals product is also just a batch runner, so you could kind of just run a bunch of columns through a prompt. But in this case, I'm running it through not a prompt, but Claude Code.

[50:52](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3052s) So I just have like a headless Claude Code, and I'm taking all these providers, and I just, my headless Claude Code says, I think I have it on the next slide, "Search the web for the model provider."

[51:02](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3062s) It's given to you in a file variables. Find the most recent and largest model released and then return the name. So I don't know what it's doing. It's doing web search.

[51:10](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3070s) I'm not even caring about that. This is an end-to-end test. This is how we kind of try doing Claude Code, and I actually think there's a lot about putting Claude Code into your workflows and those type of headless SDKs.

[51:23](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3083s) I'll talk about that, I think, next slide. But

[51:27](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3087s) kind of main takeaway here is you can kind of start to do end-to-end tests. You can look at it from a high level, do a model smell, and then kind of look into the statistics on each row and see how many times it called a tool.

[51:41](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3101s) And going back, and we, we've talked about this a lot in this talk, rigorous tools. The tools can be rigorously tested. You can... This is how you offload the deter- this is how you offload the determinism to different parts of your model.

[51:55](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3115s) It's you test the tools. You, you test the shit out of your tools. Look at them like functions. It's an input and an output. If your tool is a sub-agent that runs, then we're in a kind of recursion here because then you have to go back and test the end-to-end thing.

[52:08](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3128s) But for your tools, I'll give you this example. If I... So the, in my coding agents, or my agents in general, my autonomous agents, if there's something very specific that I want to output, so in this case, if I have a very specific type of email format or type of blog post that I want to write, and

[52:30](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3150s) I really want it to get my voice right, I don't want to rely on the model exploration. I want to actually build a tool that I can rigorously test.

[52:38](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3158s) So in this case, this is also just a PromptLayer screenshot, but this is a, like a workflow I've built. It has an LLM assertion where it says, "Check if the email is good to my standards."

[52:48](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3168s) If it's good, it revises it. If it's not good, it adds the parts, so like the header that it missed, and it revises it with the same step. This is obviously a s- a very simple example, but

[53:00](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3180s) in, I, we have another version for some of our SEO blog posts that has like twenty different nodes and writes an outline from a deep research and then fixes a conclusion and adds links.

[53:12](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3192s) And for the stuff that you have a very specific vision, that's when testing it just gets so much easier. Because as you can see, obviously, testing this sort of workflow has less steps and less flexibility.

[53:26](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3206s) So this is an eval I made. I start with just a bunch of sample emails. I run the prompt, or actually, I run the, the agentic workflow here, and I'm just adding a bunch of heuristics.

[53:37](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3217s) So this is a very simple LLM-as-judge. Does it include three parts in it? So this is what I was testing for, like the, "Hi, Jared," email body and the signature.

[53:46](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3226s) You can get a lot more complicated. You could do a code execution. You can do... I don't know. LLM-as-judge is usually the easiest, but now obviously you could see, I could keep running this until it's correct on all of them and kind of, uh, see my eval over time.

[54:00](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3240s) This is just from this example. I got it to a hundred, so that was fun.

[54:04](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3244s) Uh, and then I wanna, I wanna add another future-looking thing. Keep an eye on headless, uh, Claude Code SDK. I know there was a talk about it this morning, um, so I don't wanna, I won't spend too much time on it, but

[54:19](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3259s) it's amazing. You just give a simple prompt, and it's just another part of your pipeline. I use it for... I think I have it on the next slide. I have a GitHub action that updates my docs every day and just reads all the commits we've pushed to our other repos.

[54:34](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3274s) And we have a lot of commits going, and it just runs Claude Code. Claude Code pulls down all the repos, checks what's updated, reads our CLAUDE.md to see if it should even update the docs.

[54:46](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3286s) And then creates a PR. So I think this unlocks a lot of things, and there's a possibility that we're gonna start building agents at a higher order of abstraction and just rely on Claude Code and these other agents to do a lot of the harnesses and orchestration.

[55:02](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3302s) Are you reviewing those?

[55:03](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3303s) Yeah. [laughs] I- it creates a PR. It doesn't, uh, it doesn't merge the PR.

[55:12](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3312s) So here are my takeaways. Number one, trust in the model. Uh, when in doubt, rely on the model when you're building agents. Number two, simple design wins. Number one and number two kind of go together here.

[55:26](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3326s) Number three, Bash is all you need. Go simple with your tools. Don't have forty tools, have ten or five tools. Four, context management matters. This is the boogeyman we're running from all the time in agents at this point.

[55:43](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3343s) Maybe there'll be new models in the future that are just so much better at context, but there's always gonna be a limit because, ah, you're talking to a human.

[55:52](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3352s) I forget people's names if I meet too many in one day. That's context management [laughs], or my stupidity, I don't know. And number five, different perspectives matter in agents.

[56:02](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3362s) I think this is... The engineering brain doesn't always comprehend this as much as it should, especially in, and I'm an engineer, so I'm also talking about myself. But the- different perspectives matter such that there's different, uh, ways to solve a problem where there's not one is better than the other, and you kind of, m- you probably want

[56:23](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3383s) a mixture of experts agent. I, I would love to have mine run Claude Code and Codex and this and give me the output and consider it a team and maybe have them talk to each other in a Slack-based message channel.

[56:34](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3394s) I'm waiting for someone to build that. That would be great. But these are my takeaways. Uh, my bonus thing that I'll show you is how I built this slide deck using Claude Code.

[56:43](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3403s) So, uh, I built a Slidev skill. So I, I basically told Claude Code to research how Slidev works and how it can, uh, and that's kind of just a library that I made this in.

[56:54](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3414s) I built a deep research skill to research all these agents and how they work. I built a design skill because I, I know if a thing looks terrible or looks good, but I'm not a good designer to figure it out.

[57:05](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3425s) So these boxes even, I was just like, "Oh, ma- make the box a little nicer. Give it an accent color." Uh, so yeah, this is how I built it.

[57:13](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3433s) But again, thank you for listening. Uh, happy to answer any questions. I'm Jared, founder of PromptLayer. [clapping] Find me there.

[57:24](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3444s) Yes.

[57:25](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3445s) Thank you. Great talk. Um, so you mentioned, um, regarding DAGs, basically like let's get rid of them, right? But, um, DAG's gonna enforce this like sequential, uh, execution, right, of paths, I don't know, customer service, like agent asks the name, email, right, like in some sort of, um, uh, sequence.

[57:47](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3467s) Um, so are you saying just write this out, um, like th- this is now, th- this should be, uh, just written out as a plan for an agent to execute and just trust that the model is gonna be calling those tools in that sequence?

[58:04](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3484s) Like how do we enforce, uh, the order?

[58:07](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3487s) Right. So the question was, why do I keep talking about getting rid of DAGs? How else am, are you supposed to enforce a specific order for solving a problem?

[58:19](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3499s) So I think there are different types of problems. So the problem of building a general purpose coding agent that we can all use to do our work and even non-technical people can use, there's no specific step to solving that problem, which is why it's better to rely on the model.

[58:37](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3517s) If your problem was to build, let's say, a travel itinerary,

[58:46](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3526s) it's more of a specific step because you have a deliverable that's always the same. So there's a little bit more of a DAG that could matter, but in the research step of traveling, you probably don't want a DAG because every city is gonna be different.

[58:58](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3538s) So it really depends on the problem you're solving. I would, if I wanted to make an agent for a travel itinerary, I'd probably have my tool call,

[59:07](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3547s) w- one of my tool calls be a DAG of creating the output file because I want the output to look the same, or creating the plan. And then in the system prompt, I could say, "Always end with the output," for example.

[59:17](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3557s) But you need to mix and match. There's a, every use case is different, but if you wanna make something general purpose, my take is to rely more on the model, on simple loops, and less on a DAG.

[59:31](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3571s) Cool. Any other questions? Yes.

[59:34](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3574s) Yeah, building on that point, like do you think we're heading towards a world where most of, you're not actually gonna call the API through code and that most LLM calls are by triggering Claude Code and is write, just writing the files instead?

[59:50](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3590s) So the question is, are we gonna move away from calling models directly and just calls call, call like headless Claude Code? Right?

[59:58](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3598s) Yeah. Like if I had a, like I have a pipeline that does one LLM call per document, summarizes it at the end. You could make a while loop Claude Code that saves a file every time.

[1:00:10](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3610s) You never call the API besides using Claude Code in a, in a while loop.

[1:00:16](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3616s) Potentially. Uh, I'll give you the pro and the con there.

[1:00:20](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3620s) Yeah.

[1:00:21](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3621s) The pro is it's easier to develop, and we can kind of rely on the frontier mo-- I mean, if you think about it, a reasoning model is just that.

[1:00:30](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3630s) The reasoning models didn't always exist. We just had normal LLM model and then, oh, now we have o1 and reasoning models. All that is is a, I mean, it's a little more complicated than this, but it's basically just a while loop on OpenAI's server that keeps running the context and then eventually gives you the output.

[1:00:44](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3644s) In the same way that Claude Code SDK Is a while loop with a bunch of more things. So I could totally see m- a lot of builders only touching these agentic endpoints, maybe even seeing a model provider release a model as a agentic endpoint.

[1:01:01](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3661s) But for a lot of tasks, you're gonna want a little bit more control, and they're probab- and probably you'd still wanna go as close to metal as possible. Having said that, there's, there's a lotta people who still wanted completions models, and that never happened, and nobody really talks about that anymore.

[1:01:20](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3680s) So it's very likely that everything just g- becomes this SDK. But I don't have a crystal ball, but those are, that is how I, I would think about it.

[1:01:29](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3689s) Yes.

[1:01:30](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3690s) Thanks for your talk. Um, I know you said the simpler the better, but, um, what's your thoughts about test-driven development, uh, spec-driven development in AI? Have you tried it?

[1:01:40](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3700s) What do you think about it?

[1:01:42](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3702s) For building agents, or for getting work done?

[1:01:45](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3705s) For coding.

[1:01:46](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3706s) Okay. So the question on spec-driven development, test-driven development for coding with agents.

[1:01:55](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3715s) When in doubt, go back to good engineering practices is what I would say. So i- if you

[1:02:04](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3724s) ... [laughs] A- and there's, there's whole engineering debates on if test-driven development is the right way, and some people swear by it, and some people don't. So I don't think there's an answer.

[1:02:13](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3733s) I think coding agents, clearly test-driven development makes it easier. I think, as I was showing you, that's Amp's, Sourcegraph's, whole philosophy that if you can build good tests, and Factory I think thinks this as well, if you could build good tests, your coding agent can work much better.

[1:02:29](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3749s) So it makes sense to me. When I'm working personally, I rely pretty heavily on the planning phase and the spec-driven development phase, and I think the simpler tasks are pretty easy for the model, but if I'm doing a very simple edit, I'll skip that step.

[1:02:43](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3763s) So no one size fits all, but return to the engineering principles that you believe when in doubt, I'd say.

[1:02:52](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3772s) Yes.

[1:02:53](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3773s) So early, ear- early you talked about sy- about, uh, system prompt leaks. Um, is it not possible to just look at the, uh,

[1:03:02](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3782s) at the downloaded JavaScript bundle, or do they have a special endpoint that has some prompts behind the endpoint?

[1:03:08](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3788s) Yeah. Uh, I think, I think they hide it. I think they hide it. There was a, there was actually a interesting article of someone ... Because Codex is open source, they w- before OpenAI released the Codex model that it was using, they were able to hack together the open source Codex to give a custom prompt to the

[1:03:28](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3808s) model and be able to use the model without it. So yeah, you can dive into it, but, uh, generally it's tried to be hidden, and also laziness of someone posted it, so there you go.

[1:03:39](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3819s) That's the work. [laughs]

[1:03:40](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3820s) Yeah.

[1:03:40](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3820s) But someone had to have found it, right?

[1:03:41](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3821s) Yeah, but like, is the system prompt somewhere on your machine?

[1:03:46](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3826s) I actually don't know that answer. [laughs]

[1:03:49](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3829s) Just have it.

[1:03:49](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3829s) Do you know that answer? Yeah. Yes? Yeah, it's on your machine. It's on your machine. Nico says it's on your machine. So there we go. So maybe the prompt I was looking at is a little bit old, and I have to update it.

[1:03:59](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3839s) But the sy- but, uh, the question was does a,

[1:04:04](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3844s) is the prompt hidden on their servers, or can you find it if you are so determined, and the answer seems to be yes.

[1:04:13](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3853s) Any other questions? Yes.

[1:04:16](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3856s) Is this the last one? Is this the last question?

[1:04:19](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3859s) Can be.

[1:04:21](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3861s) Um, you talk about PromptLayer. How can people help you?

[1:04:24](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3864s) Yes. [laughs] That's a good one. I forgot about that, thank you. [laughs] [laughs]

[1:04:29](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3869s) Um, so yeah. My ... One, we're hiring. Uh, so if you're looking for coding jobs at a very fun and fast-moving team in New York, you can reach out to me on X or email [REDACTED:email_address]

[1:04:45](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3885s) We're based in New York. We are, uh, yeah, we're, we're a platform for building and testing AI products for prompt management, auditability, governance, all that fun stuff, but also logging and evals, and those screenshots I showed you came from PromptLayer.

[1:05:00](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3900s) So if you're building an AI application and you're building it with a team, you should probably try PromptLayer. It'll make your life easier, uh, especially the bigger your team is, the more you wanna collaborate, the more you wanna collaborate with PMs and non-technical users, and, or if you're just technical users.

[1:05:14](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3914s) It's a great tool. It'll make your life better. Highly recommend it, promptlayer.com, and it's easy to do. And that was my shill. [laughs] [laughs]

[1:05:22](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3922s) Thank you for listening. [upbeat music]
