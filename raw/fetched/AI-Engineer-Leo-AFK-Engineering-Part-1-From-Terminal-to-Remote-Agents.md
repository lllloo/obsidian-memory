---
title: "AFK Engineering (Part 1): From Terminal to Remote Agents — Ivan Leo, Google DeepMind"
description: 以 Antigravity 示範把反覆糾正變成檢查、瀏覽器探索變成 CLI，並整理半年零散工作交給遠端 agent
created: 2026-12-18
updated: 2026-12-18
source: https://ai.engineer/talks/GURwzKssTnk-afk-engineering-part-1-from-terminal-remote
published: 2026-12-09
tags:
  - coding-agent
  - ai-agent
---

> [影片](https://www.youtube.com/watch?v=GURwzKssTnk)，上架日以台灣時間計。AI Engineer 官方閱讀頁由 defuddle 轉存，導言與 Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-795c674a72fe81a2cdab&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Ivan Leo shows how he uses Antigravity to turn repeated corrections into checks, browser exploration into command-line tools, and six months of scattered work into context a remote agent can use.

![](https://i.ytimg.com/vi/GURwzKssTnk/hqdefault.jpg)

## Slide chapters

33 slide and demo groups · Timestamps are approximate.

![Opening slide introducing three simple ideas drawn from 1,822 local agent threads, with a dotted Antigravity graphic and the presenter visible at left.](https://assets.ai.engineer/sites/aiecode2025/sha256/8ab68cba355acc291f1a7fcf8aa69eb9bbd0950815a2ecda208b1e2db8ee6a70.webp)

How I Actually Use Antigravity 1:11 Ivan Leo drew three ideas from 1,822 local agent threads after six months of using Antigravity. In his daily work, Antigravity handles implementation while Leo decides what a good result looks like.

![The slide challenges the software factory approach and advocates codifying personal preferences and engineering practices so models can verify their own work.](https://assets.ai.engineer/sites/aiecode2025/sha256/73f032e0010dd46a20253dea07b50dedb3d1dafc427f9a5f0e1c17ca673e6504.webp)

The Mindset Shift 1:57 Ivan Leo leaves implementation to Antigravity. His job is to spell out what good code looks like so the agent can check its own work. For a browser feature, that could mean recording the user flow in Chrome for review.

![The workshop roadmap recommends investing in process, looking for recurring blockers and building custom tools for repeated tasks. A closing line welcomes the audience to middle-level management.](https://assets.ai.engineer/sites/aiecode2025/sha256/2cfc1144921021fc698dcce6a73d212fdd5df8ca40cace48723bd9377a3fc352.webp)

Three Simple Ideas to Follow 4:23 Ivan Leo recommends looking for recurring blockers in an agent’s workflow. Once the agent figures out how to navigate a website, it can script those steps so it doesn’t have to rediscover them each time.

![Four rows describe the desktop app, command-line runner, IDE extensions and shared disk state. Screenshots of the app and terminal appear on the right.](https://assets.ai.engineer/sites/aiecode2025/sha256/ea963ef190f4aa181100c586e05331e336c9756664082ea805ac75658b91d9e5.webp)

How Antigravity Fits Together 5:51 Antigravity’s desktop app, CLI and editor extensions share skills, rules and hooks on disk. You can review parallel threads and plans in the app, run agy across worktrees or over SSH, and open any branch in VS Code for a targeted edit.

![Antigravity presents a marketing campaign implementation plan with a Proceed button for approval before building begins.](https://assets.ai.engineer/sites/aiecode2025/sha256/d31fa99fa1b708b5bf9f44c21c977eb970cefbcb9e33e59627d8a3803b7379a6.webp)

Plan First, Then Build 6:55 Antigravity proposes a three-step app that would generate six types of marketing assets. The plan sits beside the chat so you can ask for changes before clicking Proceed to start the build.

![Five research subagents investigate different project components concurrently while the main conversation waits for their reports.](https://assets.ai.engineer/sites/aiecode2025/sha256/cced47dd244342ff51372ad7668b3b6a6373757d56de6fa502d2534995703b82.webp)

Fan Out the Work 7:11 Five subagents explore the photo-catalog codebase in parallel. The side panel tracks each one while the main thread waits to combine their reports into one artifact. Ivan Leo says this preserves context at the cost of more tokens.

![The Antigravity desktop application shows project navigation on the left and a new conversation composer with a local checkout selected.](https://assets.ai.engineer/sites/aiecode2025/sha256/f9173da1139160d144f7f55c3244b1804ee84bf906a90aa17fd453dbbf0f2390.webp)

Antigravity Application Home Screen 8:05 Antigravity groups conversations by project in the sidebar. Cloud icons mark remote projects like Testing, while folder icons mark local ones. Ivan’s new conversation is set to use the local checkout of hikyaku-demo.

![The Create Project dialog has Remote selected and offers file uploads, Google Drive and GitHub as resource sources.](https://assets.ai.engineer/sites/aiecode2025/sha256/82b153643cf88b626d01decd5f534287efd8d7f75397726f219b545158045832.webp)

Creating a Remote Project 8:33 Ivan selects Remote in Antigravity and opens Add Resource. He can set up the model’s working environment with uploaded files, Google Drive documents, or GitHub repositories. Neither Drive nor GitHub is connected yet.

![Antigravity displays a list of Hacker News stories and shell commands for retrieving recent stories, front-page entries and raw JSON.](https://assets.ai.engineer/sites/aiecode2025/sha256/e04975cc8ac556d9f8dc1e96a5cd64795ba85c667bdfca8d53fdffcfba560d17.webp)

Retrieving Hacker News Stories with curl 9:00 Ivan Leo asked Antigravity to fetch the day’s Hacker News stories with curl. The agent ran the request in the cloud and returned titles, points and comment counts. Leo starts typing a follow-up asking which VM ran it.

![The marketplace lists Google productivity integrations, developer tools, and design applications, with controls to add them.](https://assets.ai.engineer/sites/aiecode2025/sha256/d8f418f91fe74f5e5e1c59c161f9a2b73f2a5605f9ed816095d17b001d4fd27e.webp)

Antigravity Customizations Marketplace 9:39 Ivan Leo shows where to add plugins like Google Slides and Canva to Antigravity. He suggests giving a remote agent a daily job that checks your email and flags what needs your attention.

![Antigravity displays two installed plugins, fourteen skills and rules, no custom agents, and one MCP server with three tools enabled.](https://assets.ai.engineer/sites/aiecode2025/sha256/ccfd13b4cf872f420a0d2064b285cf3eae89ba1f7180302b6c22b3a58ede03dd.webp)

Installed Customizations and MCP Servers 9:50 Antigravity’s Installed tab lists two plugins and 14 skills and rules. Google Calendar still needs a sign-in. Ivan Leo’s agent-workspace MCP server has three tools enabled, even though he says he no longer uses it.

![Antigravity reports a Debian 12 virtual machine with two virtual CPUs, approximately 8 GB of RAM, 19 GB of allocated disk space and a preinstalled development toolchain.](https://assets.ai.engineer/sites/aiecode2025/sha256/40b55bc8b7ca25d5dc45ce3998744275108199c0ebfcd13b7b8abfdef3b62174.webp)

Remote Virtual Machine Specifications 11:05 Ivan asks Antigravity what machine it’s running on. Each remote thread gets its own VM. This one reports Debian 12, 2 vCPUs, about 8 GB of RAM and 19 GB of allocated disk space, with Python and Node.js already installed.

![A diagram connects three sources of context: unwritten knowledge, information from Slack and Docs, and work logs that preserve continuity across conversations.](https://assets.ai.engineer/sites/aiecode2025/sha256/d3b6a6814ed6bb5df23205024c2524edcad39b06d0be73e9e379f4d0bb1a6e68.webp)

Managing Context with Markdown, External Tools, and Work Logs 12:55 Start with one small task. Write the rules you had to explain in TODO.md, then give the agent read-only access to Slack and Docs as needed. Log what shipped with a link to the conversation so the next thread can pick up where you left off.

![Two example panels show how to begin with task rules and a Markdown work log, then add document retrieval and an agent interview to clarify remaining questions.](https://assets.ai.engineer/sites/aiecode2025/sha256/ae4987f5b97765b41358a51770d77797de943b30132373918af399808fa57e96.webp)

Managing Context — Build the Muscle 13:20 Start with one bug and put the unwritten rules in TODO.md. For the leaderboard, only public benchmarks can go in the cache. Later, use /grill-me to have the agent read the work log, check Slack and Docs, and ask about edge cases before it writes a plan.

![Side-by-side examples compare manually copying information from chats, documents and email with an agent querying those sources through read-only tools. Outbound actions require human approval.](https://assets.ai.engineer/sites/aiecode2025/sha256/0cd86bff0db803d163ca1ec50d520f54119a00b9153af8e6d43da04b4f39b567.webp)

Query Primary Sources 14:03 In Leo’s example, you paste 2,000 lines into every new chat and still lose the thread. With read-only tools, the agent searches for “cache timeout” and links its plan to the original messages and docs. You approve any writes or sends.

![A curve marks a first shallow dip where step-by-step prompts stop. A dotted path crosses a hill to a deeper dip that the model can find with a goal and a runnable test.](https://assets.ai.engineer/sites/aiecode2025/sha256/2367ff7649666adaf4167a1db6eac63cc2cd7b3a1fe608b05a4ac5b5e1f4fa8a.webp)

Define Good, Be Ambitious 15:55 Prescribing each edit can trap the model at your first guess, the shallow dip. Give it a goal and a test it can run, like a linter, and it can follow the dotted path over the hill to a better solution.

![Three rows pair crossed-out drafts with bold revisions for a talk abstract, a voice note and a direct message, demonstrating how examples guide a writing-style skill.](https://assets.ai.engineer/sites/aiecode2025/sha256/40dbeea3fb06195dd1f862cf54bd7ebd3364399c80527c68cf77de9c87da55ce.webp)

Show It Real Edits 17:15 Ivan Leo’s writing-style skill keeps real edits alongside the rules. With his own messages as examples, the model leads the talk abstract with its argument, cuts the filler from a voice note and writes a DM in his lowercase voice: “yeah i think that would be best!”

![A clockwise loop connects Hit friction, Notice it twice, Encode it, and Delete what’s stale. The highlighted encoding step suggests a skill, lint rule, or hook.](https://assets.ai.engineer/sites/aiecode2025/sha256/d1103ae15b1eeb8c038e23d1b1dd8e37b4addd9b72a2100cdf91a8e88622742c.webp)

A System That Learns 19:05 Leo recommends reviewing saved agent threads each week. If you’ve left the same comment twice, turn it into a lint rule that flags the issue next time. Remove old rules that slow down newer models.

![A timeline shows an agent editing a file, running tests, having a push stopped by a quality hook, correcting the file, and successfully pushing again.](https://assets.ai.engineer/sites/aiecode2025/sha256/179af9ac4d15aa013fde655c1267d2c3255f16cddc722a314bcf24ac5023dfc9.webp)

Nobody Has to Remember 19:58 Ivan Leo’s hooks run lint checks before a push and before the agent says it’s done. In his example, push-gate blocks the first push and shows the agent how to fix src/request.ts:4. The agent edits the file and pushes successfully.

![Section 03 opens with the title Build tooling inside a multicolored dotted pattern and advises starting with a tiny MVP and expanding it as real blockers arise.](https://assets.ai.engineer/sites/aiecode2025/sha256/5504efa8e1c9aa39c843d2479ae63e556922d81a302765f34e5f7e89c329f985.webp)

Build tooling 20:38 Ivan Leo suggests asking a daily automation, “Hey, what do you need from me to succeed?” Use the answer to pinpoint what’s breaking the run. Build the simplest tool that fixes it, then expand it as new blockers appear.

![Three parallel agent tasks share one checkout. Dotted lines connect them to conflicting Git changes, port 8080 collisions, and stale browser previews.](https://assets.ai.engineer/sites/aiecode2025/sha256/2072e0e230f36c899b3d89b1a3136d1e3680cdbcc5ef9d81c6ef41dc6d0fe37f.webp)

Handling Worktrees — The Problem 21:14 When three agents share one checkout, one can switch branches while another is editing. If port 8080 is already in use, the second dev server fails to start, and the browser may still show an old build from the wrong branch.

![Three agents use separate Git worktrees from one repository. A shared development container and local SQL database support parallel work, with one worktree mounted for previews.](https://assets.ai.engineer/sites/aiecode2025/sha256/0dc5805cb2ea132c31bd4bb29eb47f31cf4de09639c6c8f474cd4ce297165d54.webp)

Handling Worktrees (Potential Solution) 21:47 Git worktrees give each of three agents its own branch and files so they can code and test in parallel. The shared dev container previews one worktree at a time on port 8080. Leo wrote a script to switch between them.

![A Bash function automates worktree setup. Adjacent CLI examples show how to open an agent thread, switch the preview mount and seed a local database.](https://assets.ai.engineer/sites/aiecode2025/sha256/7402db86597585178cbe67a9da4e8686659802641177f093ab5013c74294d96b.webp)

Handling Worktrees (Build the Tooling) 22:10 Ivan Leo’s Bash helper created a worktree and linked its secrets. It grew into a CLI that let Antigravity switch the preview on port 8080 with kfe serve arena, saving Leo from explaining the steps each time.

![A Python lint check walks the syntax tree to flag direct calls to getattr. The folder contains documentation, rule metadata, the check and passing and failing test examples.](https://assets.ai.engineer/sites/aiecode2025/sha256/a1660ab8ffbc67ac37f8ad77a4c479614bef01c49058111c806d0292958a7bd3.webp)

One Rule, One Folder 22:16 Ivan Leo’s no-getattr rule walks Python’s syntax tree and reports the line and column of each direct call to getattr. The same folder holds the check, a README and two examples, one passing and one failing.

![An agent-written slide component appears beside its rendered preview. A workflow across the top connects an MDX source file, headless Chrome and Google Slides.](https://assets.ai.engineer/sites/aiecode2025/sha256/89cd433440bc934cf9ed0ceb4cbf96ab546c9fc84141cc698b7f766e2eee0706.webp)

Write HTML, Not Slides 22:34 Leo’s agent writes a slide component in MDX. Headless Chrome renders it, then Leo’s tooling maps the HTML elements into a PowerPoint file and uploads it to Google Slides so colleagues can edit and comment.

![A workflow leads from MDX through headless Chrome to Google Slides. A synchronization command and slide preview illustrate updating an existing presentation while preserving editable text and sharing.](https://assets.ai.engineer/sites/aiecode2025/sha256/39e46b33efc8ed29829af6a6923d4ca7a5592cf64c5f7b52b6cd820e0bc1d17a.webp)

Land in Google Slides 23:17 Leo’s slide-lib renders MDX in headless Chrome and syncs the deck to an existing Google Slides file. The link and sharing settings stay the same, and teammates can fix a typo or leave a comment without touching the code.

![Side-by-side code examples compare an ad hoc Python API request with a typed command-line tool, a SQLite cache and a usage rule for handling authentication and pagination consistently.](https://assets.ai.engineer/sites/aiecode2025/sha256/4dba2d8cbac78a5abbb55d4877df2cca1d3837e97bed619e74b11bec022f72fc.webp)

Internal APIs to CLIs 23:58 Leo says agents can spend 8 to 12 turns guessing how to authenticate and fetch the next page. His fix is to wrap two frequently used endpoints in a typed CLI, cache results in SQLite and give the agent a rule to use the CLI.

![A new Airbnb tab group appears in Chrome above the Slides editor while the agent displays a request to search for Tokyo accommodations and reports that it is activating Chrome and creating the group.](https://assets.ai.engineer/sites/aiecode2025/sha256/12b2e902e954047622df38752fafba28b7fc308c949e18dd97664f0f3ad08916.webp)

Creating a Chrome Tab Group 25:06 Leo asks Hikyaku to search Airbnb for a place in Tokyo for December 3–6. An Airbnb Tokyo tab group appears in his existing Chrome window while Google Slides stays open, the first visible step in the search.

![The Airbnb homepage displays destination and date fields with general recommendations. Beside it, the agent activity log shows failed attempts to locate and control the browser window.](https://assets.ai.engineer/sites/aiecode2025/sha256/ad4351ac88a023fe70fcb50f6a1b96085163a64a1cb0012640091a2fa482d4c0.webp)

Airbnb Opens While Browser Automation Stalls 25:55 Hikyaku opens Airbnb, but the destination and date fields remain empty. The agent keeps looking for the current Chrome window while Airbnb still shows San Francisco experiences and South Lake Tahoe homes.

![Chrome displays the Example Domain page in a separate tab group beside the agent's troubleshooting log. A conference-branded panel and presenter inset occupy the left side.](https://assets.ai.engineer/sites/aiecode2025/sha256/796cfc6c315e411ca4194c25f37bc58994f5974a9c06eeaf6b1df2d28a707f88.webp)

Revisiting an Earlier Browser Navigation 26:13 Leo switches to the Example tab group to show a page his tool opened earlier. The Airbnb Tokyo group remains separate, and the agent is still troubleshooting the browser window for that search.

![Recap recommending investing in process, identifying blockers through recurring retrospectives, and growing tools organically, with a note on sharing a team setup.](https://assets.ai.engineer/sites/aiecode2025/sha256/75ab011cd70f32fa4008daafe0c60b19fd7568ba7a56cd336352d96b851a39a6.webp)

Three moves to try this week 26:57 Save raw context so your agent can answer questions months later. Run regular retrospectives to retire one stale rule per update as models improve, and start with a 20-line helper when you spot a recurring problem.

![Google Antigravity closing slide inviting viewers to download the application and build with Gemini, alongside a large blue dotted graphic on black.](https://assets.ai.engineer/sites/aiecode2025/sha256/6c14c04a230dd807825ef83cce9e626e93d0e1eec4c54db0fdce7354c776de85.webp)

Codify your taste 27:46 The Antigravity closing slide names Gemini 4 Argon and Gemini 3.8 Flash. Leo says he prepared it before launch and recommends trying Gemini 4 Carbon from the model dropdown.

![Airbnb displays Tokyo accommodation listings for December 3–6 beside an Antigravity conversation showing the search request and browser troubleshooting activity.](https://assets.ai.engineer/sites/aiecode2025/sha256/507d39f6c8844c61714b5f567a8110e2038e5e1af18a544ee71dcf1068ccc240.webp)

Tokyo accommodation search results 28:03 Asked to use Hikyaku to search Airbnb for December 3–6, the agent reached a results page with over 1,000 Tokyo homes. Antigravity’s activity log shows several failed attempts to find the active browser window along the way.

At a glance

### Ideas worth remembering

- Specify the evidence you want before implementation starts. A front-end reviewer who wants a before-and-after recording needs the agent to capture the original behavior while it’s still there.
- Shared preferences and shared execution are different things. Antigravity can carry skills and rules across interfaces while giving each remote thread its own VM.
- Daily Markdown notes preserve blockers, priorities and decisions that are hard to reconstruct later. Leo used six months of that history to draft his performance review in minutes.
- Match the fix to the recurring problem. Put a code convention in a lint, a user interaction in a browser check and a familiar sequence of commands in a script the team can inspect.
- Use past threads to find work worth automating and restrictions worth retesting. A task that once needed detailed instructions may now work with a simpler prompt or a cheaper model.

01 [0:12 ↗](https://www.youtube.com/watch?v=GURwzKssTnk&t=12s)

### What keeps coming back in code review?

If you like the way Go code reads and your coding agent keeps handing you deeply nested Python loops, you can spend every review explaining what bothers you. By the third time, it’s worth asking where that correction should live so the next agent can use it.

[Ivan Leo](https://ivanleo.com/) had six months and 1,800 Antigravity threads to look through for patterns like this. He asked **Gemini 4 Carbon** to go through them and identify how he was using the product. Having worked on the core agent harness at Manus, he was now working on benchmarks at Kaggle within Google DeepMind and spending much of his own engineering time figuring out what he’d accept from an agent.

A harness is the software around a model that lets it operate tools and carry a task through multiple steps. Leo says Google uses Antigravity’s harness during **Gemini** training. In day-to-day work, the interesting consequence for him is how much of the evidence for a change the agent can gather itself. It can inspect production logs and traces, write tests and mocks, record a user flow in Chrome, or pull historical data to backtest an application against a performance target.

Each of those checks answers a different question. A recording lets you see what a user experienced. A backtest lets you judge how the implementation would have performed on earlier inputs. Choosing which question matters is part of what Leo calls your “definition of good.” The same problem shows up when an agent keeps producing bullet points and you wanted a few well-developed sentences.

Leo jokes that we’re all discovering middle management. He often has five to ten models running at once, some with their own subagents, and reports individual Carbon runs lasting 24 to 36 hours. One useful division of labor emerged from watching agents navigate unfamiliar websites. Let the model explore the site and figure out how to get through it. Once the route is familiar, have it write a script so future runs can follow the same steps.

[2:15](https://www.youtube.com/watch?v=GURwzKssTnk&t=135s) [3:44](https://www.youtube.com/watch?v=GURwzKssTnk&t=224s)

02 [5:45 ↗](https://www.youtube.com/watch?v=GURwzKssTnk&t=345s)

### Five sketches per slide before committing to a design

![Five research subagents investigate different project components concurrently while the main conversation waits for their reports.](https://ai.engineer/api/talk-essay-media/cced47dd244342ff51372ad7668b3b6a6373757d56de6fa502d2534995703b82)

Five subagents explore the photo-catalog codebase in parallel. The side panel tracks each one while the main thread waits to combine their reports into one artifact. Ivan Leo says this preserves context at the cost of more tokens.

Antigravity has an app, a [command-line interface](https://antigravity.google/product/antigravity-cli/) and [editor extensions](https://antigravity.google/docs/ide/extensions/). They share state, including information about the user, skills, hooks and rules. That makes a preference you’ve taken the trouble to spell out useful beyond the conversation where it first came up.

Sometimes you don’t know the preference yet. To make this presentation, Leo talked through what he wanted to cover and asked Antigravity to turn that material into an outline. The outline was an *artifact*, a document the agent could write as plain-text HTML. Then he asked for five variations of the design and graphics for every slide.

Comparing rough HTML sketches gave him something concrete to react to. He could get specific about the wording and graphics while the slides were still cheap to change. Antigravity can distribute work across subagents or a swarm while retaining the overall context, at the cost of more tokens. When the work comes back, a walkthrough gives the reviewer a document to comment on and the agent a place to pick up revisions.

[5:45](https://www.youtube.com/watch?v=GURwzKssTnk&t=345s) [6:14](https://www.youtube.com/watch?v=GURwzKssTnk&t=374s)

03 [8:15 ↗](https://www.youtube.com/watch?v=GURwzKssTnk&t=495s)

### Where a remote thread runs

![Antigravity reports a Debian 12 virtual machine with two virtual CPUs, approximately 8 GB of RAM, 19 GB of allocated disk space and a preinstalled development toolchain.](https://ai.engineer/api/talk-essay-media/40b55bc8b7ca25d5dc45ce3998744275108199c0ebfcd13b7b8abfdef3b62174)

Ivan asks Antigravity what machine it’s running on. Each remote thread gets its own VM. This one reports Debian 12, 2 vCPUs, about 8 GB of RAM and 19 GB of allocated disk space, with Python and Node.js already installed.

The first decision in a new Antigravity project is where the work will happen. A local project takes folders from your machine. For a remote project, you can supply repositories, Google Drive documents and other files to assemble the environment the agent will work in.

Before the workshop, Leo set up a remote environment and asked the agent to use `curl` to fetch that day’s Hacker News stories. The request ran in the cloud. He then gave the same thread a second assignment, asking it to identify the virtual machine it was running on.

While that ran, he opened the customization options. Plugins included Google Slides, Docs, Gmail and Canva. Installed integrations could bring in skills and enable MCP servers, which give the agent access to additional tools. An automation lets you put a prompt on a recurring schedule.

Leo uses two views of his working day.

- **Morning priorities.** Pull calendar events and recent conversations, assess how things are going, and suggest projects and people that deserve attention. At Google, an internal search index connects people, documents and projects. Leo suggests Notion or Google Drive as possible sources elsewhere.
- **End-of-day review.** Look back at how the day went and where the time actually went.

Back in the test repository, what machine had actually fetched the stories? The environment Leo showed ran Debian with 8 GB of RAM and 20 GB of disk space.

The important unit here is the thread. Each remote thread gets a separate VM in the setup Leo demonstrated. Two conversations can share Antigravity preferences while running commands on different computers. Even some setup work can happen through chat. When Leo didn’t know how to configure an MCP server, he pointed Antigravity at the server’s documentation and asked it to do the configuration.

[8:15](https://www.youtube.com/watch?v=GURwzKssTnk&t=495s) [8:45](https://www.youtube.com/watch?v=GURwzKssTnk&t=525s)

04 [11:46 ↗](https://www.youtube.com/watch?v=GURwzKssTnk&t=706s)

### A six-month performance review starts with daily notes

Ask for the status of a project by name and the agent has a surprisingly hard lookup problem. Which Slack threads matter? Who knows about the blocker? Which past pull requests explain the current state? Leo used to paste in the background, point to particular parts of Google Docs and explain what he’d already done. Whatever he left out, the agent had to guess.

He started turning on transcription at the end of each day. He’d talk through what he’d done that morning, where he was stuck, what he was thinking about and what he wanted help figuring out. Antigravity could review the day’s threads alongside that account. The resulting record lived in ordinary Markdown files.

Six months later, he asked Antigravity to read back through the threads for his performance review. It condensed the work into a paragraph he could submit within minutes. The useful input was all the context he’d recorded when the work was fresh, including details that would have been difficult to reconstruct from a list of merged PRs.

For the parts you forget to mention even when you’re dictating, Leo uses a skill called **Grill Me**. It turns the agent into an interviewer. Asking what you’re working on and following up on your priorities can bring out dependencies and unwritten rules that otherwise stay in your head. Those answers can go into the same files for later retrieval.

[11:46](https://www.youtube.com/watch?v=GURwzKssTnk&t=706s) [12:16](https://www.youtube.com/watch?v=GURwzKssTnk&t=736s)

05 [13:52 ↗](https://www.youtube.com/watch?v=GURwzKssTnk&t=832s)

### Give the agent real requests and specify the result

Raw context can also be a handful of API requests. Leo wanted command-line access to SAP Concur for travel and expenses. Finding the right API from scratch looked difficult, so he pasted examples of calls the service was already making into Antigravity.

The requests gave the agent queries it could investigate. It worked out that it could reuse the browser’s session cookie to authenticate requests, then explored the API well enough to help Leo compare flight routes and file expenses. The resulting CLI depended on access to that signed-in session.

What does that change about how you assign a coding task? Leo’s earlier prompts named a folder, a file, the edit to make and sometimes the skill to invoke. In his front-end example, he gives the agent the relevant context and available skills, then gets very specific about what must come back on the GitHub pull request.

Run the designated linter. Record the front end before making the change and again afterward. Embed the recording in the PR so the reviewer can compare the two. The agent has room to choose an implementation, and the reviewer has a way to judge its effect. Crucially, the agent needs to know about the recording *before* it edits the front end.

[13:52](https://www.youtube.com/watch?v=GURwzKssTnk&t=832s) [14:20](https://www.youtube.com/watch?v=GURwzKssTnk&t=860s)

06 [16:20 ↗](https://www.youtube.com/watch?v=GURwzKssTnk&t=980s)

### What “sound natural” meant in Leo’s own messages

Leo wanted help replying to colleagues. His request for a writing skill was about as underspecified as it gets. He wanted the replies to sound natural. On its own initiative, Antigravity went through his outgoing work chats and sent emails to find examples of what that meant for him.

How did the drafts change once the skill had those references? Leo put the initial examples up against the ones the agent produced after studying how he actually typed.

The telling details were lowercase words, bursts of short messages as he thought something through, the occasional typo and a few smiley faces. Even the decision about where to end one message and send the next was part of his writing style. Typing to coworkers had made him, as he put it, the “manual human data annotator.”

There’s a consequential choice buried in that success. Leo asked for a tone and the agent chose the correspondence it would read. If only certain messages are appropriate examples, the scope of that reference set belongs in the assignment too.

[16:20](https://www.youtube.com/watch?v=GURwzKssTnk&t=980s) [16:50](https://www.youtube.com/watch?v=GURwzKssTnk&t=1010s)

07 [17:50 ↗](https://www.youtube.com/watch?v=GURwzKssTnk&t=1070s)

### Find the instructions you keep repeating

A coding agent’s conversation history doubles as a record of where its working environment lets it down. Leo suggests scheduling a daily audit. Which skills got used? What did the human keep correcting? Which models handled which tasks? Pick a task and try it again with a cheaper model, or revisit the setup when a new model becomes available.

One recurring cost was finding the right page on each of his banks’ websites. After exploring them in the browser, Antigravity suggested writing CLIs to retrace the routes, using 1Password for login details. Leo estimates that a route that initially took about two minutes to discover could take about five seconds to follow with the tool. One command could then invoke the bank-specific CLIs to export six months of CSVs. The five-second estimate covers navigation alone.

Repeated review comments call for different checks depending on what the reviewer keeps catching.

- **Code conventions.** Encode a rule in a linter such as Ruff or Oxlint when the violation can be recognized deterministically. The agent gets a flag whenever it produces the offending pattern.
- **Browser behavior.** If the recurring reminder is to open the application and try the flow, have the agent use Playwright to exercise it. A source-code check alone can’t tell you what happened in the browser.

A hook determines when the check runs. Leo can attach his accumulated lints to the point just before the agent reports completion. He gives one example of a deterministic rule that fires in just under 50 milliseconds. The hook makes running the check routine, though a finding can still be ignored or brought back to the human for clarification. That distinction matters if you’re counting on a rule to block a change.

[17:50](https://www.youtube.com/watch?v=GURwzKssTnk&t=1070s) [18:20](https://www.youtube.com/watch?v=GURwzKssTnk&t=1100s)

08 [20:28 ↗](https://www.youtube.com/watch?v=GURwzKssTnk&t=1228s)

### How a worktree preview became a shared CLI

![Three agents use separate Git worktrees from one repository. A shared development container and local SQL database support parallel work, with one worktree mounted for previews.](https://ai.engineer/api/talk-essay-media/0dc5805cb2ea132c31bd4bb29eb47f31cf4de09639c6c8f474cd4ce297165d54)

Git worktrees give each of three agents its own branch and files so they can code and test in parallel. The shared dev container previews one worktree at a time on port 8080. Leo wrote a script to switch between them.

During a Kaggle codebase migration, Leo developed on a remote VM with several Git worktrees. Each worktree held a separate checkout. Asking for a preview of the website meant making sure the development server was serving the checkout with the changes he wanted to see.

Every switch brought back the same instructions. Change to the right worktree, restart the server and give me the preview URL. A working URL was only useful if it pointed at the right code. After repeating the directions enough times, Leo asked the agent to put the procedure in a script.

The first batch helper was small enough to read through and check. Once it made switching worktrees easy, the repeated use justified a full CLI that could live in the repository. Future agents could invoke the same implementation, and the team could add checks around individual steps as it found problems. That’s Leo’s threshold for building a bigger tool. Start with a procedure you can inspect and let actual use tell you what else it needs.

[20:58](https://www.youtube.com/watch?v=GURwzKssTnk&t=1258s) [21:28](https://www.youtube.com/watch?v=GURwzKssTnk&t=1288s)

09 [22:15 ↗](https://www.youtube.com/watch?v=GURwzKssTnk&t=1335s)

### Checking an HTML slide against the PowerPoint export

The five HTML sketches per slide solved Leo’s design problem. They left him with a collaboration problem. His colleagues wanted to work in Google Slides. He needed to take a deck someone shared with him, work on it in his preferred formats and give them back a deck they could use.

On the way in, his tooling can strip a PowerPoint `.pptx` file down to plain Markdown. On the way out, a deterministic converter walks the elements in his HTML and maps each one to its PowerPoint equivalent. It uploads the resulting deck to Google Slides. That gets the content across, but did the design survive the trip?

The original HTML has two jobs. It supplies the elements for the export and remains the visual reference for checking it. Leo asked Antigravity to open the presentation in Chrome and compare the rendered result with the HTML, aiming for a one-to-one match. He asked for the equivalent check in the other direction, from PowerPoint to HTML.

The agent could repeat the comparison as it worked toward the target and show Leo the result. He freely admits he doesn’t really know how the converter works. Seeing the verification gave him enough confidence to use it for almost all his presentations. A one-to-one match was the goal he gave the agent, with no numerical tolerance specified for visual differences.

### Which version is the reference for each conversion?


**Original HTML** HTML to PowerPoint — Contains the slide elements and the intended design.

**Exported PowerPoint deck** HTML to PowerPoint — The converter maps HTML elements to their PPTX equivalents.

**Google Slides** HTML to PowerPoint — The uploaded deck is available for collaborators and browser inspection.

**Check the exported deck** HTML to PowerPoint — Compare the presentation in Chrome with the intended HTML design.

**Source PowerPoint deck** PowerPoint to HTML — Provides the presentation to convert and the design to preserve.

**Converted HTML** PowerPoint to HTML — The HTML produced in the reverse direction.

**Check the converted HTML** PowerPoint to HTML — Compare the HTML rendering with the source PowerPoint presentation.

Follow the HTML through the export to Google Slides, then follow its shorter path to the visual check. For the reverse conversion, PowerPoint supplies the reference against which the new HTML is judged.

Read the diagram as text
- **Original HTML.** HTML to PowerPoint — Contains the slide elements and the intended design.
- **Exported PowerPoint deck.** HTML to PowerPoint — The converter maps HTML elements to their PPTX equivalents.
- **Google Slides.** HTML to PowerPoint — The uploaded deck is available for collaborators and browser inspection.
- **Check the exported deck.** HTML to PowerPoint — Compare the presentation in Chrome with the intended HTML design.
- **Source PowerPoint deck.** PowerPoint to HTML — Provides the presentation to convert and the design to preserve.
- **Converted HTML.** PowerPoint to HTML — The HTML produced in the reverse direction.
- **Check the converted HTML.** PowerPoint to HTML — Compare the HTML rendering with the source PowerPoint presentation.
- Original HTML → Exported PowerPoint deck: Map each element.
- Exported PowerPoint deck → Google Slides: Upload the PPTX.
- Google Slides → Check the exported deck: Inspect the rendered export.
- Original HTML → Check the exported deck: Supply the original design.
- Source PowerPoint deck → Converted HTML: Convert to HTML.
- Source PowerPoint deck → Check the converted HTML: Supply the reference deck.
- Converted HTML → Check the converted HTML: Inspect the HTML result.

[6:44](https://www.youtube.com/watch?v=GURwzKssTnk&t=404s) [7:45](https://www.youtube.com/watch?v=GURwzKssTnk&t=465s)

10 [23:49 ↗](https://www.youtube.com/watch?v=GURwzKssTnk&t=1429s)

### The Airbnb search that kept running after the demo

For the live test, Leo asked a skill to use a personal browser extension he’d built, open Airbnb and search for places to stay in Tokyo. This time the destination was his own running Chrome instance. The extension connected, switched on and, after a little encouragement, opened a new tab.

The next steps were to check that the tab was responding, navigate the site and type in the search. The tab opened and the browser navigated, but the search appeared to stall. Leo gave it a little longer, then went back to the slides. He’d previously used this kind of browser control to make a DMV appointment and file expenses. Onstage, he’d got as far as a working tab.

His suggestion for the first week is to start saving material you’ll wish you had six months from now. A link or a raw account of the work in Google Drive or Google Cloud Storage gives the agent somewhere to look when you ask about an old decision. Try a small task against that material and see where you still have to intervene.

Use recurring retrospectives to revisit the restrictions you’ve accumulated, too. A step-by-step instruction may have solved a real problem several model generations ago. Try the task again and see whether the restriction still earns its place. For the problems that persist, a small script like the worktree helper is a reasonable first investment.

Just before handing over to the API session, Leo glanced back at the browser. How far had the agent got while he was talking?

It had managed to search and reach the site after all. That late result established that the browser had made progress. Whether it had found Tokyo stays matching the intended dates was still an open question.

[23:49](https://www.youtube.com/watch?v=GURwzKssTnk&t=1429s) [24:19](https://www.youtube.com/watch?v=GURwzKssTnk&t=1459s)

### Resources

#### From the talk

- [Antigravity CLI](https://antigravity.google/product/antigravity-cli/) Reference [5:45](https://www.youtube.com/watch?v=GURwzKssTnk&t=345s)
	The terminal interface Leo introduces alongside the Antigravity app and editor extensions. A starting point for running coding agents, executing shell commands and monitoring background subagents from the keyboard.

#### Further reading

- [Gemini 4 Carbon and /swarm](https://antigravity.google/blog/gemini-4-carbon-in-google-antigravity/) Article 2026-11-10
	Google’s introduction to the model Leo used to analyze his threads and the swarm feature he discusses for distributing work across agents.
- [Antigravity browser documentation](https://antigravity.google/docs/browser/) Documentation
	A starting point for trying browser-based verification in Antigravity. Leo used a separate personal extension for the live Airbnb search.
- [Three Lessons I’ve Learned at Manus](https://ivanleo.com/blog/three-lessons-manus) Article 2025-12-22
	Leo describes how testing prototypes revealed model tendencies and helped him decide when to provide a dependency, a callable function or more freedom to explore.

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=GURwzKssTnk&t=12s) So today, we'll be kicking off this session by talking about how I use Antigravity. I think Antigravity is a really exciting product because it's not-- it's a way for you to use the Gemini models in a harness that we co-train them on. So what this means is that instead of you trying to retrofit a harness and find what are all the ways I should be calling and using Gemini, Antigravity is an application that's been built for Gemini. The harness that Antigravity uses is what Gemini uses during training, and so this means that you get a really, really

[0:42](https://www.youtube.com/watch?v=GURwzKssTnk&t=42s) performant harness and application to use for day-to-day work. Nowadays, I think I've been using Antigravity for the last six months since I joined DeepMind, and after one thousand eight hundred threads, I got Gemini 4 Carbon to scrape them and come together with some insights or ideas of how to use Antigravity, what I use it for, and some ideas that, you know, I think really changed the way I work with coding agents, especially as they've gotten more capable. Out of curiosity, how many people have tried Antigravity before this workshop?

[1:14](https://www.youtube.com/watch?v=GURwzKssTnk&t=74s) Wow, that's a pretty good number. I'd like to raise my hand too.  Um, in general, I think, you know, we've been putting a lot of work. We had a whole new update recently where now the whole app is reskinned, and this morning, we recently launched the ability to toggle between a knowledge setting and a coding setting, and so just expect a lot more updates to land. So my name is Ivan. Previously, I worked at Manus where I was a ag-- where I was an engineer working on the core agent harness. I was building and deploying coding agents in production, so I know firsthand how hard is it to build a good harness.

[1:45](https://www.youtube.com/watch?v=GURwzKssTnk&t=105s) Today at Google DeepMind, I work on benchmarks at Kaggle, and at the same time, I use Antigravity as an always-on assistant that handles implementation, while I kind of figure out, is this the right kind of definition of good for myself? So I think a lot of people today have probably heard, "Hey, you should build a software factory." And you've seen all these articles from Vercel and other companies where they say, "Hey, we've set up all these skills. We've done all these different things, and now we can one-shot all these different

[2:15](https://www.youtube.com/watch?v=GURwzKssTnk&t=135s) PRs." I think that's a really exciting kind of opportunity because I think models have gotten very good. And oftentimes, when you say that a model doesn't output the kind of code you want, you don't accept it or it's slop. I think a lot of that is because it's not that the model cannot write the code, it can't do it, but it's more so that its definition of good is not aligned with yourself. So for example, if you really like code that looks like Go, but the model keeps writing really horrible nested Python loops, it's not exactly gonna be a good fit

[2:44](https://www.youtube.com/watch?v=GURwzKssTnk&t=164s) for the code you wanna ship. I think twenty twenty-six, at least where we are right now, there's a huge shift in the way models work. A year ago, we would have to babysit models at every single step. But today, I think models are so good that they can work across the stack. They can look at production logs, they can look at traces, they can look at their own harness, and they can optimize themselves. What this means is that now instead of you looking at code or any sort of script that a model writes, you can ask it to test it, show you proof that it works, and

[3:14](https://www.youtube.com/watch?v=GURwzKssTnk&t=194s) with this irrefutable kind of proof that, you know, I've tested it, I've recorded every single step in production, you have a lot more confidence in the code you ship. And so I think a lot of times it's worth sitting down and thinking about the fact that, you know, as models are getting more capable, how does the way that you work by yourself or as a team change, especially now that models can do things like they can run linters, they can open up Chrome, they can record every single step of the user interaction or the user flow, and they can even write tests for themselves, write mocks, and pull historical

[3:44](https://www.youtube.com/watch?v=GURwzKssTnk&t=224s) data so that you can backtest and make sure that whatever application you're writing can actually hit and, like, perform at the level of, of efficiency that you care about. And so I think a lot of it comes down to the fact that it's not just writing code. It's even down to sending messages to your colleagues, writing emails, doing PowerPoints. And a lot of it boils down to the fact that you need to learn to codify your taste. You need to learn how to take what you don't like about different models and make it such that every single time you work with a model,

[4:15](https://www.youtube.com/watch?v=GURwzKssTnk&t=255s) these get embedded within your overall system, your overall stack, as kind of things that the model can refer to so that it performs and does the job you want. So I think a really good way to think about it is that you wanna have tr-- like these simple ideas. The first one is you wanna invest in the process, where you wanna think about how am I setting up the overall kind of flow for models to work with me? You wanna look for a lot of recurring blockers, where when you're working with the model, are you always correcting it in specific ways? Is it outputting fa-- like always

[4:45](https://www.youtube.com/watch?v=GURwzKssTnk&t=285s) bullet points when you want longer sentences? And I think the last thing which I found very amazing is that right now, models are good enough that you can build custom tooling for different use cases. I like to joke that this is everyone on planet Earth miraculously kind of discovering middle management because right now, every day, I'm kind of managing almost five to ten different models running at any given time. They have their own kind of like subagents, and Carbon runs for me for twenty-six to thirty-- for twenty-four to thirty-six hours. Most recently, Carbon actually made an appointment

[5:15](https://www.youtube.com/watch?v=GURwzKssTnk&t=315s) at the DMV for me. I was very happy about that. It also made, uh, a few transactions for me on IBKR with all tools that it built for itself. It used browser use, it clicked, it did all through all the bank websites that I use, and these are all things that weren't possible a year before. Once it did all of that, it could then write scripts that allowed it to sh-- basically get from point A to point B, log into the website, pull from 1Password, get to the end. All of this can now be interpreted as the models can

[5:45](https://www.youtube.com/watch?v=GURwzKssTnk&t=345s) explore and figure out what the state of the world is, and then when you want determinism, they can write the scripts that make it so. So Antigravity, if you guys have never used it, it's a whole bunch of different things. But basically, we have the Antigravity app, which is what you might have seen previously when I was clicking around. We have the Antigravity CLI if you guys like to use it in a terminal. We have an IDE extension, so you can use it your IDE of choice, like VS Code, Zed, et cetera. And at the same time, we have shared this state where you can-- it will start

[6:14](https://www.youtube.com/watch?v=GURwzKssTnk&t=374s) storing things that it knows about you and skills, hooks and rules, et cetera. A lot of times what I really like is that I can actually ideate back and forth with Antigravity. So I can actually ask it to create artifacts for me. What artifacts are, are basically these HTML kind of, um, documents that it can write in plain text. And these are really useful when it comes to me trying to figure out what exactly does, you know, my ideal kind of definition of good look like. When I was creating these slides, what I often got

[6:44](https://www.youtube.com/watch?v=GURwzKssTnk&t=404s) Antigravity to do was that it would first start with an artifact that would outline what the talk was about. I would do a very long thought dump. I would think about what exactly I wanted, and then for every single slide, I would ask it to generate five different variations of designs and kind of like, uh, graphics that I liked. What I found over time was that Antigravity was able to kind of create all these different variations and that allowed me to kind of be very precise with the kind of wording and the kind of, you know, output that I wanted. Once you build, it's really easy for you to then fan out the work.

[7:15](https://www.youtube.com/watch?v=GURwzKssTnk&t=435s) We've implemented support for subagents and most recently, swarms. And so with this, what it allows you to do is leverage not just a single agent running kind of, you know, all the way down through its task, but you can leverage the power of a collective swarm, kind of preserve the overall context, and that allows you to basically get better outcomes at, you know, of course, using more of your token usage. Once you're done, Antigravity writes these really interesting kind of walkthroughs where you can actually see and comment on it like a doc, and it's gonna revise these things.

[7:45](https://www.youtube.com/watch?v=GURwzKssTnk&t=465s) A lot of times what you see with these is that you go from high-- either something that's very high level, and then you slowly work down to the actual implementations. Or in the case of my presentation, it's about something that's low fidelity, where the model can quickly sketch up different HTML slides before it actually starts writing stuff for you. And so before we move on to the rest of the presentation, let me just quickly walk you through the Antigravity application. Uh, when you open up Antigravity, this is what you'll see. It's probably quite familiar, um, if you've used any sort of other coding agent in the

[8:15](https://www.youtube.com/watch?v=GURwzKssTnk&t=495s) past, and should be relatively straightforward. If you click on this, you'll see that you have a whole bunch of these different projects, and you have basically two types of projects, one are remote and one are local. So for projects that are local, you can do all sorts of different things. For example, if you click New project, you can add folders, and these will basically be what you're very use-- very much used to in other coding applications. If you click Remote, what this allows you to do is you can upload repositories, Google documents from Go-- your Google Drive, as

[8:45](https://www.youtube.com/watch?v=GURwzKssTnk&t=525s) well as other files. And what this does is that it enables you to create versions of the environment that you expect the model to work in. So before we started this entire workshop, I created a virtual environment, and I told the model, "Hey, can you help me to curl and get the stories on Hacker News today?" You can see that all of this executed remotely in the cloud without me having to do anything. And so if I ask it, "Can you help me see what exactly, um, what VM you're operating on?"

[9:15](https://www.youtube.com/watch?v=GURwzKssTnk&t=555s) Right. Antigravity, this is dispatched to a remote computer that's not operating on my actual computer. And a lot of times this gives you more flexibility in the way that you wanna work. For example, you could set up a recurring job every single day that kind of checks your emails, figures out what exactly is top of priority for yourself, and these are really easy to set up with the customizations that we've recently rolled out. So what you see over here is that these are all the different sort of plug-ins that you can have. For example, you have Google Slides, you have Google Docs, you have Gmail, you have Canva,

[9:46](https://www.youtube.com/watch?v=GURwzKssTnk&t=586s) Mobbin, et cetera. You can also... Once you've installed some of these, you can see over here, this is an easy way for you to have a bunch of these different skills, and we have MCP servers that are enabled. Over here, I created a simple MCP server for myself previously that I'm not using anymore. But this is very much a way for you to slowly but surely customize the workflow for yourself. We also support automations, where you can create with a prompt a recurring job that happens every single day. For me, what I do every

[10:16](https://www.youtube.com/watch?v=GURwzKssTnk&t=616s) day is that at the start of my day, I tell Antigravity, "Hey, can you pull my calendar events? Can you look at what I've done or what I've chatted with you about, and can you give me a rating and things I should focus on today?" What I found Antigravity to be really good at is by pulling all these different sort of disparate connections and telling me what I should be focusing on, people I should be talking to. Internally at Google, we have our own search index for all the people in the company, the documents, the projects that are happening, but this could be, you know, if you have, let's say, a Notion, Google Drive, it's the same thing.

[10:46](https://www.youtube.com/watch?v=GURwzKssTnk&t=646s) With that, I'm able to quickly figure out who I should be talking to, what projects I should be focusing my time on. And at the end of the day, it tells me, you know, "How have you done? How have you been allocating your time?" And all of this happens just with a simple automation that I can set up. And if we go back over here to the testing repository, you can see that, "Can you help me see what VM you're operating on?" All of our individual remote projects operate for each individual thread are in separate VMs. And so we give you a Debian OS with eight gigabytes of

[11:16](https://www.youtube.com/watch?v=GURwzKssTnk&t=676s) RAM and twenty gigabytes of space. This is more than sufficient for a good amount of task. And what you'll find is that as you start working with Antigravity, initially, I actually didn't know how to configure the MCP server, so I just pointed Antigravity at its documentation and told it like, "Hey, can you just configure it for me?" Increasingly, I am-- I find myself doing this for any sort of coding agent where I think chat ends up being the interface that you work with. So going back to the presentation, uh, investing in process. A lot

[11:46](https://www.youtube.com/watch?v=GURwzKssTnk&t=706s) of times you're probably having some sort of context that you're managing. You have some sort of tribal rules that you have. You have Slack threads that you're not reading or trying not to read. You have Google Docs, and you have past PRs and chats. For me, when I first joined Google or before, you know, I started using Antigravity, these would always be kind of separated. And when I had to tell the model specific things, I would have to say, "Hey, can you help me look up this project? Here's some context that you need to know. Look at these specific parts." And a lot of times because of this, the model would try to

[12:16](https://www.youtube.com/watch?v=GURwzKssTnk&t=736s) guess at what I was trying to do because when I ask the model, "Hey, what's the status on the project name?" If it doesn't have the prior context, the people that it should refer to or what I've done over the last six months, then that arguably is a pretty difficult kind of thing to figure out. So what I ended up doing was, at the end of every single day, I would just sit down and turn on transcription, and I would just talk to the model and say, "Today in the morning, this is what I did. This is what I'm blocked on. Here are some of my thoughts. I would love for you to help me figure out these things." And

[12:46](https://www.youtube.com/watch?v=GURwzKssTnk&t=766s) based off that, over the last six months, when it came to performance review, I just told Antigravity, "Can you read through my threads? Can you look at what we've done?" And it was able to synthesize everything I had done in the last six months into a single paragraph so that I could submit it within a few minutes. Imagine having to do something like this, making sense of all of the context, manually curating this from scratch. Just a simple Markdown file and a simple process like this. At the end of the day, review my threads. I'll talk to you at the end of the day. You're able to get all of this rich context so that the model can query it in the future.

[13:16](https://www.youtube.com/watch?v=GURwzKssTnk&t=796s) And this is all done just with Markdown files in Antigravity.

[13:22](https://www.youtube.com/watch?v=GURwzKssTnk&t=802s) And so what I gradually kind of found was that a lot of these unwritten rules, as I started talking to Antigravity, were being pulled out of my head. What I've really enjoyed is we have a skill called Grill Me, which you can honestly find the equivalent in any sort of, um, coding agent. It's just a skill that tells you, "Hey, ask me questions, try to figure out what exactly I'm working on." You know, and I've often found that this helps pull a lot of the different dependencies in my head because the model doesn't know what your priorities are. The model might not know what the context you're operating with

[13:52](https://www.youtube.com/watch?v=GURwzKssTnk&t=832s) is. And just by using a bunch of these simple skills that we've written for you, it's very easy for you to get started and start taking more of what's floating in your head and dumping it out into raw context on files that the model can access. What I often found after a while was that Antigravity was incredibly useful in actually reverse engineering APIs. And so what I did is I would dump raw APIs from different services we were using. Has anyone here tried using SAP?

[14:20](https://www.youtube.com/watch?v=GURwzKssTnk&t=860s) I hear a lot of, uh, unfortunate cries. Uh, so as it turns out, Carbon was able to reverse engineer SAP's UR-- uh, CLI API for me. I pasted a bunch of call requests into Carbon, gave it to Antigravity, and before I knew it, I was looking at the most optimized flight path for me to go on my individual trips or even filing expenses. All of that was basically done by me pasting individual call requests and Antigravity found out you could just grab the browser cookie, right, and then start looking through all of these queries for me. I think if you look maybe like a year or two

[14:50](https://www.youtube.com/watch?v=GURwzKssTnk&t=890s) ago, this would not have been possible. Like if you asked me point blank today, "Can you make a CLI so that you can actually access Concur that pulls from the browser cookie?" It will be pretty difficult to find the exact API, but the models have been able to find so much of the internet, memorize so much of it that this becomes pretty trivial for them, and they're very quick at fuzzing out all these different things. A lot of times, I think the kind of way that we prompt the model has to change. Like what I said earlier, you know, you wanna make sure that you go from low

[15:20](https://www.youtube.com/watch?v=GURwzKssTnk&t=920s) fidelity to high fidelity, and this is an example. A year ago, we might have said, "Hey, I want you to edit this file. I'm gonna mention this specific folder, and I want you to make this specific edit." And this was pretty much, I think, the best practice when models were not trained on tasks that were that difficult, or they didn't have context that could span a million tokens. But today, with models getting more and more autonomous, being able to put together all these different bits of context, I think by shifting from going from, "Hey, I want you to do these specific steps,

[15:50](https://www.youtube.com/watch?v=GURwzKssTnk&t=950s) invoke this skill," to saying, "Here's some skills, here's some context that you need, and here's my definition of what good looks like. At the end of the day, I want you to run this linter. I want you to do this specific set of steps. I want you to record a video of before and after you've made your change on the front end, and I want you to show me and embed it on the GitHub PR." These are all things that we can start to invest in, where just by defining what are the missing pieces in my definition of good, the model can start to find the most optimal path instead of me constraining it at

[16:20](https://www.youtube.com/watch?v=GURwzKssTnk&t=980s) every single step. But again, these are processes that we can start to invest and start to use as we're working with different coding agents. I often have to reply to a lot of messages, um, and so I'm actually quite lazy to draft a bunch of them. Uh, my spelling is getting pretty bad. Um, I recently found out how to spell camaraderie, and so  it's a pretty long word, man. I didn't know it was C-A-M-A, a bunch of others at the end. But  you know. So what I did was I actually told Antigravity, "Can you create a writing skill for me?

[16:50](https://www.youtube.com/watch?v=GURwzKssTnk&t=1010s) I want it to sound natural." And so what Antigravity did, which I didn't actually tell it to do, was that it scraped every single one of the chat messages that I'd sent to my colleagues. It scraped all of my emails that I'd sent via Google, and it found out that I like to use a lot of lowercase words. I kind of type as I think, and so I send a lot of these in bursty messages, and every now and then, it adds a few spelling mistakes and smiley faces, as all, I guess, everyone does in big tech. And so you can start to see all of these individual ways of slowly investing

[17:20](https://www.youtube.com/watch?v=GURwzKssTnk&t=1040s) in the process, which I in-- I kind of work with. The model understands how I like to write. The model has the context which I'm working with, and this enables me to not just babysit the model at every single step, but start to say, "This is my definition of good. How can I slowly tune the model to the distribution that I want?" And so you can see over here, here are the initial examples that the model wrote. And then after it had a whole bunch of these different references from the way I actually type, I was the manual human data annotator, um, this

[17:50](https://www.youtube.com/watch?v=GURwzKssTnk&t=1070s) is what it came up with. And these are all examples of how models can find really optimal solutions to what are otherwise problems that I wouldn't have expected. The next thing is just you need to think about identifying blockers, and with automations that we have in Antigravity, these are really great ways to do so. This really comes from the fact that as you're working with your coding agent day after day, your coding agent is a record of how well your setup, your environment setup is. And so with Antigravity automation, you can ask it to audit every day.

[18:20](https://www.youtube.com/watch?v=GURwzKssTnk&t=1100s) What skills am I using? How am I correcting you at every single step? What is the distribution of models I'm using? Can we try to run that task again with a cheaper model? Or there's a new model that came up, can we try to see if we can modify some of these things? What I've often found is that models are really, really good at figuring out what's blocking them and trying to figure out how they can actually work better and get their job done faster, right? And similar to the example I said earlier, where we have, let's say, Antigravity browser use. Really, it's the model goes out, figures

[18:50](https://www.youtube.com/watch?v=GURwzKssTnk&t=1130s) out all the bank websites, how weird it is, and then it writes a CLI to get from zero-- from point A to point B. It might have taken two minutes at start, but eventually, as it knows and familiarizes itself, it can get there in five seconds straight. Now, with a single command, all of my bank websites export CSVs for the last six months just with a single bunch of CLIs that Antigravity does that's updated with my 1Password. Antigravity suggested this. I, I didn't really prompt it to do it.  And it's the same thing, right? Like, like what I mentioned earlier, like

[19:20](https://www.youtube.com/watch?v=GURwzKssTnk&t=1160s) when you leave these comments, it's you wanna make sure you try to take a bunch of these and put them into lints. So there's all these different checks. One is like, you know, obviously, you have very cheap and deterministic lints that you can run. For example, if you're using Ruff, if you're using like Oxlint, these are things that you can encode and test to make sure that when a model writes code that's not in line with what you want, you can flag it. Or, you know, if, let's say, these are checks that you want the model to do, like open up Playwright, check to see everything's working. Once you've actually been correcting the

[19:50](https://www.youtube.com/watch?v=GURwzKssTnk&t=1190s) model multiple times like, "Hey, I want you to do this. Test this. Check this." This is exactly like, you know, the kind of thing that you should be watching out for.

[19:59](https://www.youtube.com/watch?v=GURwzKssTnk&t=1199s) And so eventually, what happens is that you don't have to remember to tell the model to do this because with Antigravity, we have all these different hooks that can fire at different parts of the lifecycle. For example, what I talked earlier was I gave the example of lints where I don't like the way the model writes the code. I can add it as a deterministic rule that fires in just under fifty milliseconds. What this means is that before the model comes back to me and says, "I'm done with my work," I can fire all of these lints that I've built up over time, and the model has the flexibility to ignore

[20:28](https://www.youtube.com/watch?v=GURwzKssTnk&t=1228s) certain things, come back to me for clarification. And this is how eventually you go from, "Hey, the model kinda sucks,"  to being able to essentially understand how to work with the model better. The next one is tooling, which I think is incredibly useful. So every single tool follows a few steps. First is that you spot the exact friction breaking your runs. Like what I mentioned earlier, every day you run an automation, you say, "Hey, what do you need from me to succeed?" You pick the simplest mechanism, so instead of writing a massive CLI, you start with just a

[20:58](https://www.youtube.com/watch?v=GURwzKssTnk&t=1258s) simple batch script that you can audit and make sure this is what does-- this is what it does, this is what the good looks like. I'm okay with it. And as you're slowly working with this, as you see the same problem kinda come up, this becomes tooling that you can then share with the rest of your team, and everyone benefits from it. So I'll give an example. I work on a team called Kaggle. Uh, we currently are in the process of migrating our code base. And so what I often do is I develop in a remote virtual machine. I have multiple worktrees that are running, and I want to

[21:28](https://www.youtube.com/watch?v=GURwzKssTnk&t=1288s) preview where the current, like, website is, what the changes you've made. Initially, what I was doing was that I would have to tell the model, "Can you restart the server? Can you route it to-- Can you change your directory to the right worktree?" And then from there, you know, serve me the preview URL. What I found was that after a while, you can just tell the model, "Hey, you should just write a script to do it." And so by writing a script, I was able to switch between different worktrees pretty easily. And this enabled the model to basically serve me the right kind of scripts, the right kind of

[21:58](https://www.youtube.com/watch?v=GURwzKssTnk&t=1318s) repository, without me having to tell the model to re-implement it from scratch. And so starting with a simple kind of batch helper, eventually this ended up becoming a whole CLI that I could then take and put into our repository so that the model is able to use it consistently.

[22:15](https://www.youtube.com/watch?v=GURwzKssTnk&t=1335s) And back to the idea of lints, you can also build linting that can check each of these different steps, but these are all tools that you start with something very simple, and then you build into something that's more complex. I think a general kind of rule of thumb that I've seen is that you don't want the model to just keep implementing really complicated stuff, and you wanna opt for the simplest thing possible first. So a lot of you looking at my slides for the last, uh, I don't know how many minutes. These were all written by Carbon. And so what I've done is I basically have a workflow where

[22:45](https://www.youtube.com/watch?v=GURwzKssTnk&t=1365s) from a PPTX file, a Google Slide that someone shares with me, right? Because that's how we collaborate on slides. People wanna look at slides. They don't wanna look at HTML. I'm able to take the PPTX, rip it down to a pure Markdown file, and then what I do is I then have a deterministic process that looks at every single element inside my HTML. It takes that and maps it over to what a PPTX file is. Once it maps it over to that, it then uploads it to Google Slides, and then it looks,

[23:15](https://www.youtube.com/watch?v=GURwzKssTnk&t=1395s) is this the right kind of, you know, style?

[23:19](https://www.youtube.com/watch?v=GURwzKssTnk&t=1399s) Like what I mentioned, you get essentially a one-to-one port. But the beauty of models nowadays is that if you give them a goal, they can optimize it really well. And so what I told Antigravity was, "Hey, open Google Chrome, look at this specific PowerPoint, and open it up and make sure that it's one-to-one with the HTML to PowerPoint port." Then you do the same for PowerPoint all the way to HTML. And so what you find is that... I don't really know how the code works for this, by the way.  It just does. But what you find is that at this point,

[23:49](https://www.youtube.com/watch?v=GURwzKssTnk&t=1429s) because the model is able to show you proof that the verification works, I've used this for almost all my presentations, and literally, it's just a model running in a loop with a goal to optimize for. Same thing with internal APIs and CLIs. As you start running into more and more of these problems, you start to find that, hey, maybe I can optimize a bunch of these. So something I've been using a lot recently has actually been this browser extension that I built. So I called it like [unclear], but it's really a personal tool that I've just vibe-coded. So we can say, "Hey, can you use

[24:19](https://www.youtube.com/watch?v=GURwzKssTnk&t=1459s) this skill?" Navigate to Airbnb. Oh. And then search for residences in Tokyo, uh, from December [unclear]. Right? So use [unclear]. Use [unclear]. Cool. So what it's gonna do with that, it's basically gonna work almost exactly like how the Codex browser extension works, and then it's gonna connect to my running, uh, Chrome instance. You can see it turns on over here.

[24:50](https://www.youtube.com/watch?v=GURwzKssTnk&t=1490s) And then once it's done that, it's gonna open up a little Chrome tab if the demo gods are with me. Um, then it's gonna navigate over there. But this was essentially like tooling that I've been building for myself. Like, a lot of times, if you find that you're running into these sort of repetitive, um, things that you need to solve... Uh, please work. Uh, there you go.  So we can see over here now, it's opened up a new tab in Chrome. Right? Now it's gonna check the health of the specific, um, tab, and then it's gonna slowly navigate and

[25:20](https://www.youtube.com/watch?v=GURwzKssTnk&t=1520s) type in the specific queries that I want. But again, like all of these, this was basically done just by me prompting the model to say, "This is what good looks like, and then this is what I want you to do." And you'll find that for a lot of different niche use cases, for example, I gave the example of Concur. You can build custom tooling with models today that would not be possible before. And I think I-- my demo is unfortunately not working at all. But you can start to

[25:50](https://www.youtube.com/watch?v=GURwzKssTnk&t=1550s) see that, you know, by building this custom tooling, you can start to o-outsource and do a lot more with the models today. Uh, let's see.

[26:01](https://www.youtube.com/watch?v=GURwzKssTnk&t=1561s) So I think I'll give it like maybe a bit more, and then if it doesn't work, then I'm just gonna switch back to the slides. But, hmm. But before this, you can see that it was able to open a website. It had a little Chrome tab, and then it was able to navigate through it. And this was essentially how I made an appointment with the DMV, and I filed all my individual kind of, uh, expenses. And I think by building custom tooling and investing in it over time, this is basically a way that you can compound and build your software factory if that's the way you

[26:31](https://www.youtube.com/watch?v=GURwzKssTnk&t=1591s) wanna call it. So I think if you wanna try a few different things this week, I think the easiest way to get started is really, you should make sure that you just start dumping raw context into the model. The reason is in six months, it doesn't cost you a lot just to have a link or the raw kinda dump in some sort of memory location somewhere, whether it's Google Drive, GCS, et cetera. But by having that raw information somewhere, a model can look at it, a model can query it, and a model can answer your questions about events that have happened months ago. I want you--

[27:01](https://www.youtube.com/watch?v=GURwzKssTnk&t=1621s) And then if you're trying to try to get better working with language models, a lot of it comes down to trying it at smaller tasks and then scaling up from there. And by identifying different blockers for yourself and running recurring retros, what you'll find is that as models get better, a lot of the initial restrictions that you had will essentially can be thrown away. And I think that's kind of the mindset that we should have when it comes to working with Antigravity or any coding agent. The models are gonna get better, and so do the restrictions that are put on the model that was maybe a few, a few generations past,

[27:31](https://www.youtube.com/watch?v=GURwzKssTnk&t=1651s) is that the restriction that still needs to be there today? And then over time, growing tools organically, where you spot problems, pick simple mechanisms, I think that's the best way that you can slowly but surely, you know, make yourself a lot more AI native and be able to use these like models a lot more effectively. And so yeah, uh, download Google Gemini today. Uh, I had like this slide before we launched it, but you should try Gemini 4 Carbon that you can actually get just by clicking over here, and you can see the dropdown of all the different models. Oh, so it actually did

[28:01](https://www.youtube.com/watch?v=GURwzKssTnk&t=1681s) manage to search and get to the specific site. Um, but yeah. So I think right now I'd like to invite the rest... my colleague, Philip, to come on stage, and he'll be presenting on how to use the API.

[28:16](https://www.youtube.com/watch?v=GURwzKssTnk&t=1696s) Oh, yeah. Maybe you have a new question. Has everyone logged into the account that we sent you and then gotten an API key? Um, just wanna make sure that everyone is okay.
