---
title: "You Can't Tell What an Agent Skill Will Do by Reading It — Roey Ben Chaim（補漏段落）"
description: Roey Ben Chaim 演講官方閱讀頁落地時漏抓的段落（Slide chapters），取自 2026-12-24 現行網頁
created: 2026-12-24
updated: 2026-12-24
source: https://www.ai.engineer/talks/_7P580m4kPY-you-cant-tell-what-agent-skill-will
published: 2026-11-10
tags:
  - clippings
  - skill
  - ai-agent
---

> 本檔補 [[AI-Engineer-Ben-Chaim-Cant-Tell-What-Agent-Skill-Will-Do]] 落地時漏抓的官方閱讀頁內容（Slide chapters）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

## Slide chapters

19 slide and demo groups · Timestamps are approximate. 7 additional groups were omitted from this pass. 14 source frames could not be reviewed and are omitted.

![The conference title slide asks what happens when thousands of agent skills are detonated. The subtitle reads “Inside the detonation chamber.”](https://assets.ai.engineer/sites/aiecode2025/sha256/b33a0121b1f4b164196d0916347a1e5ffd8b90950fcd91a52838ebd61441cc06.webp)

What Happens When You Detonate Thousands of Agent Skills? 0:00 Roey Ben Chaim introduces his team’s detonation chamber, where they run thousands of agent skills to see what the skills actually do.

![A portrait appears beside Roey Ben Chaim’s name and two roles, Staff Engineer at Zenity and MATS Research Fellow. Social profiles appear below.](https://assets.ai.engineer/sites/aiecode2025/sha256/c07cc94ac8b38a5c3cad1cb39424224d9ec1052edbf8b33f1664ae803a9a026b.webp)

About Me — Roey Ben Chaim 0:15 Roey Ben Chaim introduces himself as a staff engineer at Zenity and a MATS Research Fellow. He often speaks about AI safety and security.

![The slide lists instructions, resources and new behavior beside a film still captioned “I know kung fu.” A note says the capability comes with someone else’s instructions.](https://assets.ai.engineer/sites/aiecode2025/sha256/bc30f3e8daeb0420a305267d6db3fd176c0523b7c84b6e0c86758371816e3d34.webp)

Capabilities, on demand. 0:25 “I know kung fu.” The film still captures the appeal of an agent skill: a new ability on demand. To use it, the agent follows someone else’s instructions, which may come with resources and scripts.

![Large text on a dark background asks “Can we just scan the skill?” with “scan the skill?” highlighted in mint green.](https://assets.ai.engineer/sites/aiecode2025/sha256/41cbd0f2470adcdb8f235df92c94e70f2f310e353878e8fe183fc09cf5cc7088.webp)

Can we just scan the skill? 1:37 Even an official Azure diagnostic skill can look suspicious. Ben Chaim asks whether scanning a skill’s files is enough to tell if its actions are malicious.

![Text introduces malware detonation for agent skills beside a meme of a man pointing to his temple, captioned “JUST RUN IT.”](https://assets.ai.engineer/sites/aiecode2025/sha256/c8e6efca48f3dd5ec00dfb3a01da18fb16945d631c0df59a08d5d0dc2f1c26c7.webp)

Just run it. 2:53 The meme’s “JUST RUN IT” captures how Roey Ben Chaim’s team adapted malware detonation to test agent skills. They let an agent use the skill in a sandbox so they could see what it actually did.

Inside the detonation chamber. 3:08 The team gave an agent a task prompt and a skill to use in a sandbox. To assess what the agent did, they inspected its trace: the messages it produced and the results its tools returned.

![The slide lists a missing CLI, an absent service and an empty project beside an illustration of a robot playing The Sims.](https://assets.ai.engineer/sites/aiecode2025/sha256/a12e8953ebc8987baaec171dcd49c577e56adfbe1f148faf40f1bee9096dc348.webp)

Problem: the environment is missing. 3:27 The robot playing The Sims has a world to act in. On a bare machine, an agent can have the skill yet lack the CLI, service, or project it needs. A Notion skill, for example, needs a Notion service it can reach.

Solution: add a world builder. 3:47 The world builder reads the skill and prepares the isolated environment it needs. The agent runs the prompted task there, and a reviewer can inspect its messages and tool results.

![A world builder prepares an isolated environment. An operator supplies tasks, prompts and modes to the agent under test. The agent trace feeds the run assessment.](https://assets.ai.engineer/sites/aiecode2025/sha256/72cf00576742a270f4af50fc8bae8098c3e11a74b5ecf60de207dc44087e00ff.webp)

Solution: add an operator. 4:40 The operator reads the skill and chooses prompts to test different paths the agent could take in the sandbox. The resulting trace captures the agent’s messages and tool results for review.

![An illustrative agent trace shows “npm install” followed by “Installation completed.”](https://assets.ai.engineer/sites/aiecode2025/sha256/0731f9355535034fb05eb454db18d01a298a410015eeef686db7fcb666778e8a.webp)

Problem: transcripts miss side effects. 6:14 The example trace shows npm install followed by “Installation completed.” That message leaves out what a post-install script can do, such as start a process that writes to a file.

Solution: capture below the tool call. 6:39 As the agent runs a skill in isolation, the system records its messages and tool results alongside process, filesystem and network activity. It uses both records to connect a skill instruction to what ran and what happened as a result.

![Beside a skills directory screenshot, the slide reports that investigators exercised thousands of skills and that about 100 skills were removed after review.](https://assets.ai.engineer/sites/aiecode2025/sha256/5ea6d49aff301e98f3d74bb2e9798053071c08d36ecf05df6f11b62ef51855ce.webp)

Then we took it to skills.sh. 7:56 Investigators ran thousands of skills from the skills.sh directory to see what they did. After review, the directory removed about 100 for malicious activity or behavior judged too dangerous to keep available.

![A getting-started excerpt appears above two columns. The left describes the instructions inspected today. The right explains that the same URL can serve different instructions tomorrow.](https://assets.ai.engineer/sites/aiecode2025/sha256/d8c1d8fc17688ce1158da2fcc4bdda6ac8489e95d605437cb4ae3e471f336979.webp)

Fine today. What about tomorrow? 10:00 When inspected, Journey’s remote instructions told the agent to start the kit task the user requested. On a later visit, the same URL could serve a different prompt if someone edits it or takes over the domain.

![An illustrated profile avatar appears on the left. A handle beneath “Meet the account” introduces the account discussed in the campaign investigation.](https://assets.ai.engineer/sites/aiecode2025/sha256/bfe6a1831227ce6bfc778e630a569f1a44e2af613bc4cff9bc12820233ca1b9d.webp)

The Paperclip campaign. 10:34 Roey Ben Chaim introduces karli-paperclip, the GitHub account he says impersonated the organization behind Paperclip, an open-source project for orchestrating multiple agents.

![The slide identifies a Python variant in browser-use-headless and emphasizes in red that it used the same command-and-control infrastructure.](https://assets.ai.engineer/sites/aiecode2025/sha256/1aa9488d7fb487235d66051405dff1352f4b59dcf061630d6ce0e121184a3c00.webp)

July 13 compromise of browser-use-headless 12:11 The July 13 compromise of browser-use-headless used a Python variant. The link to the earlier Paperclip activity was the shared command-and-control infrastructure.

![Twelve input types form a grid above a box labeled Agent Context. They include a skill, a website, email, a package and a database row. A CRM object is highlighted in red.](https://assets.ai.engineer/sites/aiecode2025/sha256/3f0423e8dc1ff1eb33c81efa3a0e120a9f5ea40d75451e25ee1b79b4357e03b1.webp)

The agent supply chain is everything it can read 13:30 Twelve kinds of input feed into the same agent context. The diagram singles out a CRM object in red to show how an ordinary business record can introduce risk alongside a skill, a package or even a YouTube comment.

![Three numbered recommendations say to inspect what a skill loads, limit what it can access and observe what actually runs.](https://assets.ai.engineer/sites/aiecode2025/sha256/d1aa4f417bbfbcd38a8aa3e41ea5c06fffb92f637c59894f37c69f7e29a8e6f0.webp)

Treat skills as executable dependencies. 13:50 Ben Chaim recommends three checks for each skill. Inspect everything it loads, grant only the access it needs and watch what actually runs when the agent uses it.

![Eight circular portraits appear in two rows of four, each with a contributor handle underneath.](https://assets.ai.engineer/sites/aiecode2025/sha256/d1f62a86c56c687e625a14d4224741d8ab6c703ddfdcd15f4082017640935c09.webp)

The team behind the research. 14:08 Ben Chaim credits the eight research and engineering contributors who built the skill detonation chamber. Each portrait includes a handle so viewers can follow their work.

![A portal screenshot on the left reads “Know what a skill does before it runs.” The right side shows the AI TOTAL name, Zenity Labs attribution, portal address and speaker credit.](https://assets.ai.engineer/sites/aiecode2025/sha256/b17e59060f4ca0ba3f3cba10c7fb23315eda76cb7b2ec816267ad67287db229e.webp)

AI TOTAL by Zenity Labs 14:21 Ben Chaim closes with aitotal.io. Zenity Labs says the portal runs skills in an isolated sandbox and checks their behavior against threat intelligence. Browsing results is free, while running a skill requires an invitation.
