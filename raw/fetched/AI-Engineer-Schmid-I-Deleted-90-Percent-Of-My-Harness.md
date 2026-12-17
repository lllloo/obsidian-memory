---
title: I deleted 90% of my harness (And It Got Better) — Philipp Schmid
description: AI Engineer 官方閱讀版，Philipp Schmid 比較四套 harness 在約 350 任務的表現與刪減架構，附逐字稿
created: 2026-12-17
updated: 2026-12-17
source: https://ai.engineer/talks/AnUH-wLTizU-i-deleted-90-my-harness-it-got
published: 2026-12-07
tags:
  - coding-agent
  - ai-agent
  - agent-framework
  - evaluation
---

> 本檔以 defuddle 取自 AI Engineer 官方閱讀頁，正文後附官方機器逐字稿（閱讀頁上的逐字稿為動態載入，故改由閱讀頁提供的 Transcript API `https://ai.engineer/api/data/transcript?slug=youtube-90ed974a6ce2e5789cdc&format=json` 取得 JSON，按約 22 秒或每 12 段合併成段落並加上 YouTube 時間連結，文字未改寫；機器逐字稿可能含專有名詞辨識誤差）。對應 YouTube 影片 ID `AnUH-wLTizU`（`https://www.youtube.com/watch?v=AnUH-wLTizU`，長約 15:59，2026-12-07 上傳）。`published` 取該影片在 YouTube 的上架日（美西時間）。閱讀頁為主辦方改寫版，細節以逐字稿原文與一手回查為準。

![](https://i.ytimg.com/vi/AnUH-wLTizU/hqdefault.jpg)

## Slide chapters

22 slide and demo groups · Timestamps are approximate.

![A May–November 2026 timeline groups releases by models, APIs, generative media and audio. Gemini 4 Carbon is highlighted on November 10, alongside the November Decisions API release.](https://assets.ai.engineer/sites/aiecode2025/sha256/d5ab045bd8bfa9f0421bccff348625bfc704f4ba49a4d171f70731643f8bd12f.webp)

Six months of shipping, May to November 0:20 Google DeepMind shipped models every few weeks from May to November 2026, Schmid says. It released Gemini 4 Carbon on November 10 and announced Gemini Decision 1, its first decision model, the next day.

![Gemini Decision 1 supports bounded choices and up to 1,000 questions at once, with 150–250 ms latency and a listed price of $0.10 per million input tokens. A benchmark table highlights its results in blue.](https://assets.ai.engineer/sites/aiecode2025/sha256/a3380120a1f151bc5d3456cd1c0dead9e17bd5decde3dc9b7ead5e44861b9da5.webp)

Launched today: the Gemini Decisions API 1:20 Gemini Decision 1 can answer up to 1,000 bounded questions in one request, each with a confidence score. It had the lowest calibration error across seven shared evaluations, though TypeSafe Jev cost less to run ($0.68 vs. $0.88).

![An illustrative code rename takes ten file-tool turns and about 60,000 input tokens versus two Bash turns and about 7,000 input tokens. Both paths pass all checks.](https://assets.ai.engineer/sites/aiecode2025/sha256/c10fc4be896178620512f6cf908691bf2457fbc50815b359f9362f86632efe8d.webp)

Two paths to the same reward 2:46 Both approaches rename the parameter across four files and pass all checks. Each turn resends the context, so the 10-turn file-tool approach costs about 60k input tokens. A single Bash script plus the final answer takes 2 turns and about 7k input tokens.

![The slide asks how much harness the model still needs and describes the latest rebuild as one tool, a short prompt and a computer.](https://assets.ai.engineer/sites/aiecode2025/sha256/18fff5dbcb56a1cdeeb085869a5643b09c8f571213b89e2d9f8a6eff635bb6c4.webp)

My experiment: how much harness does the model still need? 3:02 Roughly every six months, Philipp Schmid rebuilds his coding agent from scratch to see how much he can remove and still get the same task done. His latest rebuild uses one tool, a short prompt, and a computer.

![A two-column grid lists 16 coding-agent tools beside four example rules governing searches, file reading, task tracking and response length.](https://assets.ai.engineer/sites/aiecode2025/sha256/1df59960b8dcd019219467bbc8c711eea68546b36d9afaa2b7aae7027d80c1dc.webp)

A coding agent in 2025: ~16 tools and the rules to use them 3:25 Bash was one of the agent’s 16 tools, yet its system prompt told it to avoid find and grep. For searches, it had to use Grep, Glob, or Task. The prompt even limited replies to fewer than four lines.

![Four columns trace the progression from four fixed workflow steps in February 2025 through ReAct and coding agents to a one-tool agent in August 2026. The captions identify responsibilities taken over by the model.](https://assets.ai.engineer/sites/aiecode2025/sha256/dc95041bb4769605cef7ad8978aee0c4a635e848a9fc260c6d4bc4e4f5356eed.webp)

Four rebuilds: each time the model ate another layer 4:00 Schmid’s first workflow hard-coded four steps. The model took over choosing the next step, then planning and retrieval. His October 2025 ReAct agent had 47k tokens of tool definitions. By August 2026, the agent had Bash, an image viewer and under 600 tokens at Turn 0.

![The model receives a prompt, sends commands through Bash to a sandboxed computer and uses returned output to decide its next step or give an answer. A panel describes the Bash tool and its parameters.](https://assets.ai.engineer/sites/aiecode2025/sha256/2264217b980e516dd50e2f2a08b0ed6f44511ae6c17b514ee11865622a2ea609.webp)

A 1-tool agent: a computer instead of a toolbox 4:33 Bash gives the model access to a sandbox where it can search files with rg or run tests with pytest. The model reads the output and decides whether to run another command or answer. By default, commands still running after 120 seconds move to the background.

![Three terminal examples show a background build with a readable log, a subagent writing a review to a file, and a Markdown checklist for plans and memory.](https://assets.ai.engineer/sites/aiecode2025/sha256/ed09b66cfa82ba70dbd29819bdc8cdc1a3f1993a84a79a5a4908c25713766d5d.webp)

Using Bash and files for background work, subagents, and memory 5:20 Schmid’s agent uses Bash to call its own CLI as a subagent and save the code review to a file. It can also read the log of a build that moves to the background after 120 seconds and track unfinished work in a Markdown checklist.

![A dot chart compares the tokens five coding agents read before the user prompt. The totals are 12.4k, 8.5k, 3.0k, 1.0k and 574, with the smallest two highlighted in blue and green.](https://assets.ai.engineer/sites/aiecode2025/sha256/ced1f50f01ccf4c32560f4adcdd64afd6d1c90d422534f1678eebdd1f0f24458.webp)

Every dot is 100 tokens the model reads before your prompt 6:10 A 16-tool coding agent in mid-2025 sent 12.4k tokens of system instructions and tool definitions with every request. Schmid’s 2026 one-tool agent sends 574. How much of that guidance does the model already know?

![Colored squares show tool activity for two successful runs of the same coding task. Eight structured tools used 47 model calls and 4.2 million tokens. Bash alone used 18 calls and 1.7 million tokens.](https://assets.ai.engineer/sites/aiecode2025/sha256/0960e063274102b1c221aa94227c819268a2d345ac5f55e8bad9d9697560f01e.webp)

Same model, same task: 47 model calls or 18 7:05 With eight structured tools, Gemini 4 Carbon read files in parallel, then often made just one edit per turn. Both runs passed the aiomonitor snapshot task. The structured tools took 47 calls and 4.2M tokens, versus 18 calls and 1.7M tokens with Bash alone.

![A table compares four agent harnesses. Scores range from 69.4% to 74.9%. Bash plus media uses the fewest tokens at 3.82 million per task and costs $2.33 per task.](https://assets.ai.engineer/sites/aiecode2025/sha256/d48bdea8dfda599b36a26ee6adfcfbf7e3f94542c137ece9bc5af1f6fd954b99.webp)

Harness scores land within 6 points while token usage differs by 39% 8:40 With Gemini 4 Argon, Bash alone scored 2.2 percentage points higher than Bash plus view\_media but used 39% more tokens and cost $5.33 versus $2.33 per task.

![A terminal displays a request to rename a billing parameter and update callers and tests. A dashboard lists 3.5 Flash and 4 Carbon with default tools and Bash only. All four result rows are empty.](https://assets.ai.engineer/sites/aiecode2025/sha256/b5454c4dae1a15f44e6b7776a7092d245b2054cb6cab631b403ab844954c5dcc.webp)

Comparing default tools and Bash on a billing code change 9:14 Schmid asks 3.5 Flash and 4 Carbon to rename amount to amount\_cents and update all callers and tests. Each model gets the same prompt twice, once with Pi’s default tools and once with Bash alone. The dashboard tracks model calls, tool calls and tokens.

![The terminal shows billing tests and source excerpts. The dashboard lists six Bash commands, including searches, checks and file reads, with six model calls and 9.9 thousand tokens used so far.](https://assets.ai.engineer/sites/aiecode2025/sha256/2683aa580c92dbc2aa3d6f1f446618df0cc29189119b69c543637f61a8028c75.webp)

3.5 Flash explores the billing code with Bash 9:44 To rename amount to amount\_cents, 3.5 Flash uses Bash to find callers, run checks and read the billing service and payment client. The replay shows six model calls and 9.9k tokens before any edits appear.

![The billing-service demo shows 3.5 Flash using shell commands to inspect files and separate Python commands to edit them. The run passes with 22 model calls and 112.7k tokens.](https://assets.ai.engineer/sites/aiecode2025/sha256/76c368dbc1ddcb622f4585acf66b138bb5271a6c583cdbc249e7bb5c84218c29.webp)

Billing demo results and the 3.5 Flash Bash-only execution trace 10:12 All four runs passed. With Bash alone, 3.5 Flash read files with cat and edited them with inline Python. It still made 22 model calls and 21 tool calls. Switching to Bash barely changed Flash’s token use but cut 4 Carbon’s from 65.3k to 28.9k.

![The completed Flash trace shows separate read and edit operations followed by shell checks and a final answer. The dashboard reports 22 model calls, 21 tool calls and 113.7k tokens.](https://assets.ai.engineer/sites/aiecode2025/sha256/6071cf23f1256f5baedd00f544755cf64b3327e026b826e9e9b6945511bc98df.webp)

3.5 Flash with default tools 10:28 With default tools, 3.5 Flash made four separate edits to rename the billing parameter and update callers and tests. Both Flash runs passed with 22 model calls and 21 tool calls each. Token use barely changed, from 113.7k with default tools to 112.7k with Bash alone.

![The 4 Carbon default-tools trace groups multiple reads and edits into individual steps. The passing run uses 10 model calls, 19 tool calls and 65.3k tokens.](https://assets.ai.engineer/sites/aiecode2025/sha256/eaf23aff710587a9bde2a8bbdb8a59be2771cb72e28a67ff3019408a63e6526b.webp)

4 Carbon with default tools 10:34 With default tools, 4 Carbon and 3.5 Flash both passed the billing-service checks. Carbon made almost as many tool calls (19 vs. 21) in fewer than half the model calls (10 vs. 22), batching four reads into one turn and four edits into the next.

![The dashboard shows all seven steps of the 4 Carbon Bash-only run, including a Python script and validation commands. The run passes with seven model calls, six tool calls and 28.9k tokens.](https://assets.ai.engineer/sites/aiecode2025/sha256/751f43b7915b700f11a8b1cc516fd5ae501850a1e0b38e128ff5c2192af148d9.webp)

4 Carbon with Bash only 10:53 With only Bash, 4 Carbon wrote one Python script to rename amount to amount\_cents and update callers and tests. It passed the same checks as the default run with 6 tool calls instead of 19 and 28.9k tokens instead of 65.3k.

![An expanded Bash step reveals a Python script changing the checkout and retry-payment callers and updating a billing test, followed by commands to check the changes.](https://assets.ai.engineer/sites/aiecode2025/sha256/ee989dc3404effe06e0321bc8d9ca3100434a4bc2723cbc5fdf0725fee8f8552.webp)

4 Carbon updates multiple files in one Bash call 11:02 In one Bash call, 4 Carbon ran a Python script to update both callers of charge\_customer and the billing test, then checked the diff and ran Ruff, Pyright and pytest. The full rename passed with 6 tool calls, down from 19 with default tools.

![Two tables compare model calls and token usage across six tasks. Bash-only token gains range from 1.4–3.0× for 4 Carbon and 0.95–1.7× for 3.5 Flash. Carbon averages 2.2–3.7 commands per Bash call versus 1.3–1.8 for Flash.](https://assets.ai.engineer/sites/aiecode2025/sha256/d14703bb5e6f82b5d6309d3134c117d0549e397217fc79a2841120dc65b31edc.webp)

How bash pays off with 4 Carbon 11:11 4 Carbon chained 2.2–3.7 commands per Bash call versus 1.3–1.8 for 3.5 Flash. Switching from default tools to Bash alone cut Carbon’s token use on all six tasks. On the parameter rename, Carbon used a third as many tokens while Flash used about the same.

![Side-by-side command traces show 3.5 Flash using 21 Bash calls for 31 commands and 4 Carbon using 6 Bash calls for 13 commands. The respective token totals are 112.7k and 28.9k.](https://assets.ai.engineer/sites/aiecode2025/sha256/bab5f22dbd145f8c9b04dd5bb67517e481f9932e15b63f43a18b82cde2a47eb0.webp)

Same tool, same task: 4 Carbon chains, 3.5 Flash steps 12:18 3.5 Flash used a separate Bash call for each file it edited. 4 Carbon renamed amount to amount\_cents across four files and ran the checks in one call. The full task took Carbon 6 Bash calls and 28.9k tokens versus Flash’s 21 Bash calls and 112.7k tokens.

![The slide again shows 34% fewer tokens per task when moving from Argon to Carbon with the same Bash-only harness and 39% more tokens with the heaviest versus leanest harness on the same model.](https://assets.ai.engineer/sites/aiecode2025/sha256/f07c33cf08f09eefa398b70f9b56c217c0b47dbc6b00cae00039635d290040b1.webp)

Models will keep eating the harness. 2027 is about tokens per solved task. 13:14 Accuracy can hide the extra turns a model takes to work around a complex harness. With the same bash-only harness, Carbon used 34% fewer tokens per task than Argon. With the same model, the heaviest harness used 39% more tokens per task than the leanest.

![Three illustrated points describe a single code execution tool, typed MCP inputs and outputs, and host-side security policies. A code example chains project and issue queries, archives unassigned issues and returns a summary.](https://assets.ai.engineer/sites/aiecode2025/sha256/58e4db5d12319b59b01174ccf67c63183e557607f8b6c8ee6187c5eba4d9f273.webp)

What comes after bash? One tool that runs code. 13:56 In Schmid’s example, one exec(code) call runs a sandboxed script that chains typed MCP calls to find and archive unassigned issues across Linear projects. Only the final count enters the model’s context. Keys and policy stay on the host.

At a glance

### Ideas worth remembering

- Across roughly 350 tasks, four harnesses scored similarly, while Bash plus media viewing cost about half as much per task as the more elaborate alternatives. One run per task per harness limits conclusions about small accuracy differences.
- Bash helped most when the model could combine work. Flash largely preserved its step-by-step procedure, while Carbon used targeted searches and a single Python script to make multiple edits.
- A minimal harness still needs to handle the work its execution interface cannot express well. Background process handles and logs support long-running commands, while a media viewer lets the model inspect images.
- Retest tools and persistent instructions when the model changes. Track task success alongside turns, token use, cache hits and cost per task so that a capable model’s workarounds remain visible.

01 [0:14 ↗](https://www.youtube.com/watch?v=AnUH-wLTizU&t=14s)

### Two ways to make the same repository change

A coding agent makes the requested changes to a repository. The verifier gives it a good score. Would you still be happy with the result if the agent had spent ten times as many tokens as it needed?

[Philipp Schmid](https://github.com/philschmid) of Google DeepMind starts with a simplified account of how models learn to do this work. During post-training, a model gets a task, a set of tools and a computing environment. It tries to solve the task, a verifier scores the result, and that reward feeds into an update to the model. In this setup, nobody tells the model which sequence of tools to use. Several quite different sequences can earn the same reward.

Consider two successful paths through the [same repository change](https://www.youtube.com/watch?v=AnUH-wLTizU&t=133s). Where does the agent need to come back to the model for another decision? With dedicated tools for reading and editing files, the example takes roughly ten turns. With Bash, the model can put all the changes into one inline script and finish in two turns. The first path consumes about ten times as many tokens in this example.

Both paths leave the repository in the desired state. The difference is how much of the work happens inside a program once the model knows what to do. Every time the agent returns to the model for the next edit, it has another result to process and another call to generate. A score that only checks the finished work can miss all of that expense.

02 [2:44 ↗](https://www.youtube.com/watch?v=AnUH-wLTizU&t=164s)

### What survives when the harness shrinks to Bash?

![Four rebuilds from February 2025 to August 2026 progress from a four-step workflow through ReAct and coding agents to a one-tool agent using Bash plus an image viewer.](https://ai.engineer/api/talk-essay-media/349981b4792f94a7d47bc62aec94ec04b99f7669d53a9ef773b881ad406d60ba)

Four rebuilds: each time the model ate another layer

Roughly every six months, Schmid builds a coding agent from scratch. The harness is the software around the model that supplies instructions, exposes tools and runs the actions the model requests. Rebuilding it gives him a chance to ask which parts the model still needs. At the pace DeepMind was releasing models, several new ones could arrive between rebuilds.

His early retrieval applications prescribed the workflow. A planner decided what to look for, search retrieved material, a reflection step assessed the findings, and the application generated an answer. Early agents gained discretion over many fine-grained actions. By 2025, a typical coding harness in his experiments had roughly 10–20 tools, including file editors, a planner and a to-do list, plus a system prompt full of rules for using them.

The latest rebuild exposed one tool. Each Bash call runs a command in a fresh subshell. The model can supply a description for the user interface and specify how long, in milliseconds, the tool should wait before returning control. That last parameter makes a surprisingly large difference to what the agent can do.

What happens when the agent starts a web development process that may keep running for the rest of the session? The command starts in the foreground. If it exceeds the wait threshold, the harness moves it into the background and returns a local file handle. The process can keep streaming logs to disk while the model gets on with other work. A later Bash call can check whether the process is still running and read the logs.

Two more capabilities fall out of the environment the agent already has.

- **Subagents.** If the agent is itself a command-line program, it can invoke another instance of itself through Bash. The harness can dispense with a separate subagent tool for that job.
- **Planning and memory.** With some guidance about where to keep its work, the agent can write a plan or progress notes to files and read them back on subsequent calls. The files survive the fresh subshells.

### When the Bash call returns before the command finishes

<svg width="690" height="698" aria-hidden="true"><defs><marker id="_R_rql9lb6_" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M 0 0 L 8 4 L 0 8 z" fill="currentColor"></path></marker></defs><g><path d="M 450 106.6413043478261 L 575 158 L 575 197" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_rql9lb6_)"></path><text x="575" y="154" text-anchor="middle"><tspan x="575" dy="0">Finishes within the</tspan> <tspan x="575" dy="16">threshold</tspan></text></g> <g><path d="M 345 119 L 345 158 L 345 197" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_rql9lb6_)"></path><text x="345" y="154" text-anchor="middle"><tspan x="345" dy="0">Still running at the</tspan> <tspan x="345" dy="16">threshold</tspan></text></g> <g><path d="M 240 106.6413043478261 L 115 158 L 115 252.5 L 115 339 L 115 370" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_rql9lb6_)"></path><text x="115" y="248.5" text-anchor="middle"><tspan x="115" dy="0">Wait expires and the</tspan> <tspan x="115" dy="16">tool returns</tspan></text></g> <g><path d="M 345 308 L 345 339 L 345 389.5" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_rql9lb6_)"></path><text x="345" y="343" text-anchor="middle"><tspan x="345" dy="0">Streams output</tspan></text></g> <g><path d="M 115 501 L 115 540 L 162.46031746031747 579" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_rql9lb6_)"></path><text x="115" y="536" text-anchor="middle"><tspan x="115" dy="0">Identifies the work to</tspan> <tspan x="115" dy="16">check</tspan></text></g> <g><path d="M 345 481.5 L 345 540 L 297.53968253968253 579" fill="none" stroke="currentColor" stroke-width="1.5" marker-end="url(#_R_rql9lb6_)"></path><text x="345" y="536" text-anchor="middle"><tspan x="345" dy="0">Supplies output when</tspan> <tspan x="345" dy="16">read</tspan></text></g></svg>

**Foreground command** Run the command in a clean subshell with a configured wait threshold.

**Completed command** The foreground work finishes within the wait period.

**Background process** The command keeps running after the tool stops waiting.

**Handle returned to the model** The agent can resume work and check the process later.

**Logs on disk** The running process streams output to the filesystem.

**Later Bash call** The agent checks process status or reads the accumulated output.

The wait threshold separates the lifetime of the tool call from the lifetime of the process. The handle returns to the model while the process continues producing logs. A later call brings those two paths back together.

Read the diagram as text
- **Foreground command.** Run the command in a clean subshell with a configured wait threshold.
- **Completed command.** The foreground work finishes within the wait period.
- **Background process.** The command keeps running after the tool stops waiting.
- **Handle returned to the model.** The agent can resume work and check the process later.
- **Logs on disk.** The running process streams output to the filesystem.
- **Later Bash call.** The agent checks process status or reads the accumulated output.
- Foreground command → Completed command: Finishes within the threshold.
- Foreground command → Background process: Still running at the threshold.
- Foreground command → Handle returned to the model: Wait expires and the tool returns.
- Background process → Logs on disk: Streams output.
- Handle returned to the model → Later Bash call: Identifies the work to check.
- Logs on disk → Later Bash call: Supplies output when read.

[0:14](https://www.youtube.com/watch?v=AnUH-wLTizU&t=14s) [2:44](https://www.youtube.com/watch?v=AnUH-wLTizU&t=164s)

03 [5:44 ↗](https://www.youtube.com/watch?v=AnUH-wLTizU&t=344s)

### Shorter prompts and the point where edits slow down

![A dot chart compares the tokens five coding agents read before the user prompt. The totals are 12.4k, 8.5k, 3.0k, 1.0k and 574, with the smallest two highlighted in blue and green.](https://ai.engineer/api/talk-essay-media/ced1f50f01ccf4c32560f4adcdd64afd6d1c90d422534f1678eebdd1f0f24458)

A 16-tool coding agent in mid-2025 sent 12.4k tokens of system instructions and tool definitions with every request. Schmid’s 2026 one-tool agent sends 574. How much of that guidance does the model already know?

The system prompt deserves the same scrutiny as the tool list. In Schmid’s comparison of coding agents over time, each dot represents roughly 100 tokens of instructions. By mid-2025, agents were sending a substantial amount of that context with every request. A rule that once taught the model how to work may now describe something it already does reliably. Removing the rule and rerunning the task is one way to find out.

A coding evaluation with **Gemini 4 Carbon** gives a more direct way to see where the time goes. One run has familiar tools for reading, writing, searching and running `grep`. The other has Bash alone. Look at the transition from exploring the repository to changing it. Which operations can the agent group together?

The structured-tool run gets off to a good start. It reads files in parallel. Once editing begins, the model settles into making one change per turn. The remaining edits stretch out across more model calls, and the run takes longer and consumes more tokens. Parallel reads solve only the first part of the problem. The model still has to coordinate the changes it discovered it needed to make.

[5:44](https://www.youtube.com/watch?v=AnUH-wLTizU&t=344s) [6:13](https://www.youtube.com/watch?v=AnUH-wLTizU&t=373s)

04 [7:13 ↗](https://www.youtube.com/watch?v=AnUH-wLTizU&t=433s)

### Four harnesses, similar scores, nearly twice the cost

Schmid widened the comparison to his own evaluation set of roughly 350 tasks spanning coding, knowledge work and terminal commands. He held the model fixed at **Gemini 4 Argon** and ran the tasks across four harnesses.

- **Bash only** gave the model the single execution tool.
- **Bash plus media viewing** added a way to return an image to the model in a form it could see.
- **Two structured-tool harnesses** exposed dedicated filesystem operations, giving the experiment two alternatives to the Bash-based designs.

The second configuration exists because `cat screenshot.png` is a terrible image viewer. The shell sends back binary data that can fill the model’s context without ever showing it the screenshot. A media viewer delivers the image as an image. Here was a concrete reason to put a tool back.

Which harness would you choose if you could see only the score column? All four looked roughly alike. Schmid ran each task just once per harness, so the small differences could be noise. Repeated trials would be needed to establish a reliable accuracy ranking. Now compare the same rows on tokens per task, cache hit rate and dollars per task.

The Bash-based runs used fewer tokens per task, and the cache hit rate went up as well. Using Bash plus media viewing as the baseline, Schmid found that the more elaborate harnesses cost nearly twice as much per task. The agent could work around the extra machinery well enough to preserve its score. The bill recorded the effort.

[7:13](https://www.youtube.com/watch?v=AnUH-wLTizU&t=433s) [7:43](https://www.youtube.com/watch?v=AnUH-wLTizU&t=463s)

05 [9:13 ↗](https://www.youtube.com/watch?v=AnUH-wLTizU&t=553s)

### The same prompt in Pi, with and without file tools

The [recorded demonstrations](https://www.youtube.com/watch?v=AnUH-wLTizU&t=553s) change a second variable. Pi makes it easy to choose which tools an agent sees, so Schmid ran the same prompt four ways. **Gemini 3.5 Flash** and Carbon each got one run with Pi’s default tools and another with only Bash. The recordings are sped up, so the useful comparison is in the call counts and execution traces.

For Flash, removing the extra tools accomplished very little. Both configurations made the same number of model calls and tool calls, and they consumed roughly the same number of tokens. The Bash trace contains `cat` commands to read files, inline scripts to change them and Git commands. The default trace contains file reads, calls to the editor and Git commands. Flash had translated its existing procedure into shell commands almost action for action.

Carbon already needed fewer model and tool calls with the default tools. It did more work in parallel, although the individual reads and edits were still recognizable. What happened to those edits when the only tool left was Bash?

Carbon wrote one Python script that applied all the changes in a single invocation. Both the tool-call count and the model-call count dropped again. Bash was useful partly because it let the model choose a different language to do the actual work.

06 [11:13 ↗](https://www.youtube.com/watch?v=AnUH-wLTizU&t=673s)

### How much work fits in one model turn?

One revealing metric is **commands per Bash call**. In Schmid’s comparisons, Flash averaged roughly 1.3–1.8 commands per call, while Carbon managed roughly 2.2–3.7. In the examples where Carbon could take advantage of Bash, it used as little as a third of the tokens it needed with the default tools for the same task. That’s a token comparison from the demonstrations, separate from the cost comparison across 350 tasks.

One trace shows Carbon using the default tools to do parallel work in turns two, three and four. Its Bash counterpart puts the edits into one inline Python script. A second comparison holds Bash constant and changes the model. How much of the repository does each model bring into context before it writes anything?

Flash spends a turn reading and another writing. Carbon uses `ripgrep` to locate the places that need to change, avoiding a full read of every relevant file. Once it has the locations, it generates one inline Python command to apply the edits together. It saves tokens twice, first by narrowing what it reads and then by cutting out the conversation between edits.

That explains why counting the tools in a harness is such a poor predictor of the savings. A model can have one tool and still make a separate trip through the agent loop for every action. The advantage appears when the model can work out enough of the procedure in advance to hand it to the computer.

[8:43](https://www.youtube.com/watch?v=AnUH-wLTizU&t=523s) [11:13](https://www.youtube.com/watch?v=AnUH-wLTizU&t=673s)

### Resources

#### From the talk

- [Why Agents Are Soon Only Going to Have 1 Tool](https://www.philschmid.de/code-mode) Article [14:15](https://www.youtube.com/watch?v=AnUH-wLTizU&t=855s) 2026-11-01
	Schmid’s companion article develops the proposed Code Mode harness with typed tool declarations, a Linear workflow and a pull-request example that keeps intermediate results out of model context.

---

## 官方機器逐字稿

[0:00](https://www.youtube.com/watch?v=AnUH-wLTizU&t=0s) If we look at, um, what we have been doing at Google DeepMind for the last six months. So at May, we had Google I/O, and today it's, uh, November 11, and we have been shipping relentlessly, basically. Just, uh, earlier today, we announced, uh, our first decision model with Gemini Decision 1. Yesterday, we made Gemini 4 Carbon available. And then if we just look at the last six months, we basically ship now models every few weeks. Um, as already said, Gemini Carbon is now available for you. So if you are a Google AI Ultra subscriber, you can use it in Antigravity, you can use it in the Gemini app, you can use it in AI Studio. Uh, Carbon is number one on the CursorBench, uh, eval, and also number one on the Perplexity Benchmark. And internally at Google, we have been using it already a lot. And much more exciting is that I'm happy to share that we launched the Gemini Decisions API roughly one hour ago with our new Gemini Decision 1 model. So it's a similar model to Jev. You can provide all of the existing Gemini inputs, meaning it's multimodal. So you can provide text, audio, images, video, and also PDFs natively, and then provide up to one thousand questions in a single request. The average end-to-end latency, including all of the network overhead, is between a hundred fifty to two hundred fifty milliseconds, and it costs ten cents per one million tokens. So how do models get good at agentic work? And that's a rough overview on how post-training works. So we have a task. We have our model. The model has a certain set of tools, and then we have some kind of compute environment. And at the end, we have some verifier. And the model tries to basically solve that task to use different tools. And then based on the score from the verifier, we update the model. But no one is telling the model which tools to use, and basically it only receives that reward feedback. So if we look at two examples on how a model can do a certain tasks with tools, we have the path A, where we have dedicated tools for file system control. So you all have probably used, uh, coding agents, and you have seen a read, uh, file call or an edit file call. So that's one way of doing it. And the other way of doing it would be just using a single inline Bash script for all of the changes. So on the left side, we roughly need around ten turns to make the same changes to a coding, um, repository compared to the two chain, uh, turns on the right side just using Bash. And it also reflects in the amount of tokens we need. So the left path takes around ten X more tokens than the left-- uh, the right path, and it's doing the exact same thing, uh, at the end for the model to achieve that task. So in my experiment, every roughly six months, I try to build a new coding agent harness from scratch. And I always ask myself, "Okay, how much of the harness do I really need to achieve the same task? And what is, uh, overhead to the model and we no longer need?" So if we look at the coding agent harness, which, um, from two thousand twenty-five, we had roughly around ten to fifteen to twenty tools. We had dedicated tools for, um, file editing. We had dedicated tools for planning, for to-do lists. And also we had a lot of dedicated rules in our system prompt, which told the model what to do and what not to do. And that worked, of course, but since then we made a lot of changes. So in my experiments, uh, first one was done roughly now two years ago, uh, in February, where we did not really had agents, right? We had workflows. We basically had predefined steps. RAG applications back then were very popular. We had the planner, we had search, we reflected on whatever was found, and then we generated an answer. Then we started to see our first agents. We had many, many different tools for all sorts of fine-grained actions. Um, and then came the coding agents, where we had those roughly ten to twenty tools. And now in my last experiment, I tried to see, okay, what's going to happen if I provide only one tool to my agent? And the outcome is-- was pretty exciting to me. So this one-tool agent, uh, works the same way as every other agent, except that it only has one tool, which is Bash. And the model can use that tool for any sorts of tasks. And the Bash tool is very simple. So it runs in a sep-separate clean subshell, and it supports the command, uh, argument. I also added a description so that it's nice and easier to display to the user what the model is actually doing. And then like some async parameters. So basically when the model runs a Bash command, uh, the parameter tells the model, okay, if it is, uh, the command longer running than this, um, milliseconds, it's being, um, that the tool call resolves and the model receives, uh, a local file handle where it can look up later, okay, if the process is still running. That's very interesting if you do like all sorts of like, uh, web development, for example. And the single Bash tool actually works for all of the things we are using agents. So we can have long-running work where we can start on the foreground and then automatically move it to the background. The model receives some file handle, and since it has Bash available, if we store it to a file system, it can read the logs which are being streamed. If the agent itself is a CLI, it can call itself using Bash. So there's practically no need to create subagent tools for it because it can invoke itself. And then of course, we don't need dedicated planning or memory tools because we have our file system available. We can provide some context to the model, so the model can keep track of its own work with the file system and using the Bash tools. In addition, of course, to our tools, we have system prompts. And similar to tools, uh, system prompts evolved over time. Um, every dot here is roughly around one hundred tokens, and you can see that coding agents mid-twenty twenty-five had a lot of context we needed to send in every request. Of course, this also improved. And similar story here is like, okay, what do I really need to provide to my agent to make it successful and work? And what of all of the system

[0:00](https://www.youtube.com/watch?v=AnUH-wLTizU&t=0s) information and details we had in the past are now basically part of the model? So how much of the harness helps and how much is in the way? And to find that out, I was running a lot of different evaluations of a lot of different agent harnesses with a lot of different tools. And one example I like to show here, which was done with Gemini 4 Carbon from an eval task from DeepSWE is like, okay, what happens if I provide my existing coding agent tools with read, write, search, grep and my Bash-only tool? And I think you can pretty clearly see that the top line is taking a lot of more tokens, a lot of more turns, and a lot of more times to achieve the same task. And what stood out really well is that, okay, reading is done in parallel in the beginning, but as soon as we start going into making code changes, we see that same behavior that the model is making turn by turn a single edit, which of course, consumes a lot of time and a lot of tokens. So how that does this look at a broader scope? So I have my own eval set of around three hundred and fifty tasks for coding, knowledge work, uh, and terminal commands all run with Gemini 4 Argon here and four different agent harnesses. One is the Bash-only harness. And then okay, with Bash, we still have that issue on how can I read images, right? If I'm-- I cannot cat screenshot.png. It would return a binary, and it will fill my context, and the model cannot see the image. So I added a view media tool which basically returns the image in a way the model can see. Then we have, uh, two different agent harnesses with structured tools, uh, for file system operations. And if we just look at the score column, all of them look roughly identical, right? So if we would just evaluate our model in an agent harness looking at the score, it would basically not really matter which one of those we would pick. Of course, there's a slight variance in the scores, but I only ran, uh, each task one time, so might be just some noise or maybe something else. So you would probably need to run a, a few more samples per, per harness, but the score looks roughly the same. So how would we now know which harness should I choose? If we just look all of... at all of the evals being shown, it's always mostly about score. But if we look at the token column or even more at the dollar per task, there's a picture which is changing. So the token per task is getting lower. Interestingly, if we just use Bash and then also the cache hit rate increases. So if we just compare like the Bash media as the, the baseline, the tasks are almost two x cheaper compared to more complex, more tools agent harnesses. And we would not see it if we just look at the score. And to show you a few examples, I've prepared some demos. So here I'm, I'm using the Pi harness, which makes it super simple to basically define what tools you want to use. I have the, the same prompt for 3.5 Flash, which we released roughly six months ago, uh, for all tools. So like whatever Pi ships out of the box. Then we have it for, uh, Bash only, and then we have it for Carbon and, uh, sorry, for Carbon with the default tools and then with, with, um, Bash only. This runs now since we only have roughly around twenty minutes. I recorded all of that and clicked that very nice accelerate button here. And what we can see on the right side is that the same paradigm basically applies. When models get better, they roughly need less tools. So with 3.5 Flash we see with the default tools, uh, compared to Bash only, we had the same amount of model calls, we had the same amount of tool calls, and we had roughly the same amount of tokens. And if we look at the audit traces, we can see for Bash only we have some cat commands to read different files. We have some inline scripts to make, uh, changes and then like some Git changes. If we look at the default tools, we can see roughly the same. We had, uh, read file commands. We used the edit tool and then had some Git commands to make those changes. If we now look at Carbon with the default tools, it already used way less, uh, tool calls and model calls. So it, it's basically doing work in parallel, but also trying to reduce it. So we had, for example, [unclear], uh, read calls and also the edit calls. But what starts to get interesting if we are going to look into Bash. And in Bash we had even less tool calls and model calls. And the interesting part here is that the model writes a single Python script to make all of that changes in one go and no longer needs to call multiple tools. So if we go further, what does it means in terms for, for Carbon here and how Bash pays off is that, uh, the better the model gets or the more reasoning and like capability it gets, Bash helps the model to be able to chain more commands in the single call. For Carbon it was roughly two point two to three point seven, uh, commands per Bash call. And for Flash it was only one point three to one point eight. So we are seeing up to three x less tokens, uh, by Carbon to achieve the same task compared to having the same tools we need to, to use. So, um- Two more examples to look at it as well is like we have on the left side Carbon with the default tools. So we see our coding agent tools with write, with edit, and we see, okay, it does some parallel work in to- turn two, some parallel work in turn three and four, and then we have all of the changes. And on the right side, where it just has the Bash tool, it uses Python to write an inline script

[0:00](https://www.youtube.com/watch?v=AnUH-wLTizU&t=0s) to make all of the changes at the same time with much less token. And the same counts for if we compare Gemini 3.5 Flash to Gemini 4 Carbon. Flash with Bash only is not chaining those commands. So here it is not really-- It doesn't matter if I'm having a, a read tool, a write tool, an edit tool, and a Bash tool, or if I have just a Bash tool because 3.5 Flash used to use Bash for single turn commands. So it had a single turn for reading, it had a single turn for writing. But if we look at Carbon, which in here, in this example is the exact same task, it needs less [unclear] turns. So the reading is not needed to read all of the different files and, uh, completely. It just uses ripgrep and like some intelligent searching to find where we need to make changes, and then it writes a single Python inline Bash command to make all of those edits in one go, saving us a lot of tokens. So what does it bring us? Models will keep eating the harness, and I'm pretty sure that twenty twenty-seven will also be a lot more about how many tokens do we need to solve a task. Even for the few, uh, improvements we made between Argon and Carbon is the, the better model needs less tokens per task, which of course is very exciting for all of us because then we can use it more. And also it matters a lot what the harness provides. And we will-- might not see it if we just look at the accuracy. It's also very important that we start measuring the token efficiency because harnesses can look the same on accuracy because our models are now very good. So if your harness, um, is more complex to use, the model will work around it. We'll find solutions around it, but needs more turns and more tokens to achieve the same results. And then also what comes afterwards. So I will try to do the same experiment six months from now. And currently, the trend we see slowly, um, rising a-at least on like social media and like the industry is that we might go back to some Code Mode tool that we instead of writing a Bash commands, that we write TypeScript or Python directly, that MCP will come back. I'm a big fan of MCP and like they are making great changes to make it more, uh, easy, easily usable. Especially, uh, interesting for all of that Code Mode work is, uh, MCP servers now retur-- allow you to return structured output so the model can write better scripts to take more actions in the single turn. And it also allows us to do some better proxy around the security because Bash calls are very hard to understand. But if I have some abstractive layer in TypeScript, I can, uh, watch all of the commands being, um, executed and make sure those are secure. And for you, build. Totally delete your code before the model does. Give your model, uh, a [unclear] computer, not a toolbox. And when a new model ships, I definitely recommend you, um, trying to think a little bit outside of the box, be more ambitious, try to really see, okay, what if I remove my complete harness and just give it one tool? And then also please scan the QR code. You will get free credits. Uh, we will send them out after the AI engineering event to try out Carbon and also to try out the new Gemini Decisions API. So if you have some time today, I really can recommend checking out the new decisions model, Carbon, and thank you for your time.
