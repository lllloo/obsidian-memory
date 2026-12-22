---
title: "From Vibe Coding to Vibe Engineering"
description: Kitze 主張 coding agent 能寫實作，但仍要有人認出壞的抽象、補上缺少的 context，並決定結果何時夠好
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/JV-wY5pxXLo-from-vibe-coding-vibe-engineering
published: 2025-12-15
tags:
  - coding-agent
---

> [影片](https://www.youtube.com/watch?v=JV-wY5pxXLo)，上架日以台灣時間計。場次：AI Engineer World's Fair 2025（2025-06-03 至 2025-06-05）；這是網站中繼資料所標，與上架日及內容不符，可能有誤。AI Engineer 官方閱讀頁由 defuddle 轉存，第 06 節與 Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=from-vibe-coding-to-vibe-engineering&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/JV-wY5pxXLo/hqdefault.jpg)

## Slide chapters

86 slide and demo groups · Timestamps are approximate.

![Kitze introduces himself beside a screenshot of his social profile.](https://assets.ai.engineer/sites/aiecode2025/sha256/86bfee67221900b2193ce5d1a7977f99c5bbe71b87ebbcc835e8118adfb356d0.webp)

Introduction 0:37 Kitze introduces himself and jokes about his American-themed X profile after three days in the USA.

![A slide reads, “A round of torture for myself...”](https://assets.ai.engineer/sites/aiecode2025/sha256/882e9cacb1c2853b1854214f697840c922d16ae29b81dc9c9c82260bac4e418c.webp)

A round of torture for myself 0:53 Kitze asks the audience who knows him from Twitter and who uses Sizzy.

![Sizzy displays a website across phone, tablet, and desktop layouts.](https://assets.ai.engineer/sites/aiecode2025/sha256/6521b657c1aed1aad68e95fc38f412898bad04c1e6e04fc97ab172b768aef061.webp)

Sizzy: The Browser for Developers 0:58 Kitze describes Sizzy as a browser built for front-end development. The screenshot shows the same website side by side at phone, tablet and desktop sizes.

![A phone displays the Benji life-management app.](https://assets.ai.engineer/sites/aiecode2025/sha256/a2b1bb5d99cd54fdd4e0a1e235a930a2d899768f1a39ff1f9f30dd70e7287260.webp)

Benji: The Life OS 1:18 Kitze is building Benji to combine medications, habits, to-dos and a planner. The slide shows its phone dashboard; he says TestFlight is almost live.

![A landing page promotes a full-stack app starter kit.](https://assets.ai.engineer/sites/aiecode2025/sha256/f0a0b602ddc8a42717ce6998eb5b11a15b12b177fcdb46a733b3a67ea7fceed5.webp)

Zero To Shipped 1:27 Kitze presents Zero To Shipped, a Next.js starter kit marketed to get a SaaS app into production in under 15 minutes. The page advertises a 40% Black Friday discount.

![A slide says the speaker hopes to be invited next year for important reasons.](https://assets.ai.engineer/sites/aiecode2025/sha256/bc1460f2d9b63a3489c1192b3d8131c87e29abf924da48c81f269c8e8a8711ba.webp)

Hope I’ll get invited next year 1:39 Kitze hopes to return next year, citing networking, meeting people and teaching as reasons he loves the event.

![Illustration of a man eating while holding a sandwich.](https://assets.ai.engineer/sites/aiecode2025/sha256/547a18af4b53ed922e06fe46948f74c5b70bfc11c20aec6c60bcea08623b7497.webp)

Networking 1:53 Kitze jokes about networking as a cartoon shows a man stuffing food into his mouth, sandwich in hand.

![Illustration of a group of men raising bottles together.](https://assets.ai.engineer/sites/aiecode2025/sha256/0148139df39503f8e52ad140ca56defdfe7cdde5123526279d48e6f9466c6599.webp)

Improving your skills 1:56 Kitze jokes that attendees will improve their skills later, alongside an illustration of men toasting with bottles.

![A humorous pie chart labels tweets, pain, bad humor and a reason to remember the name.](https://assets.ai.engineer/sites/aiecode2025/sha256/b970965e8cb6fa475c418d2b5815d74ff9c177a751dc6b63cfb764633d211be2.webp)

What to expect from this conference talk? 2:02 Kitze jokes that the AI-generated pie chart is wrong. It assigns 50% to tweets, 40% to pain, 30% to bad humor, and 40% to a reason to remember the name.

![A rendered rocky desert scene.](https://assets.ai.engineer/sites/aiecode2025/sha256/be9d84c520f57b353ca24630007c3f5b660fe84914fb3bc5e1f830cc96851469.webp)

Changes in other industries: rocks 2:46 Kitze shows a rocky desert scene and describes a demo in which one rock blends into another to form a structure.

![Two views of a simulated intersection with vehicles marked in green and red.](https://assets.ai.engineer/sites/aiecode2025/sha256/deb53e6a1b8255cb994de8f55d3dcd0da42667f6146c959cb9a998133b551771.webp)

Changes in other industries: traffic simulation 2:56 Kitze describes dragging a mouse to create buildings and streets as cars spawn. The demo shows two views of an intersection, with vehicles colored by motion state.

![A liquid simulation shows amber fluid flowing around a cube.](https://assets.ai.engineer/sites/aiecode2025/sha256/b83ec67ef9e1742ee10d12770a27d914ae945adb8c726ca0f728a1ab9d68880b.webp)

Changes in other industries: liquid simulation 2:59 A LiquiGen simulation shows amber fluid flowing over and around a cube, illustrating changes in visual simulation tools.

![Slide asking what has changed in frontend development.](https://assets.ai.engineer/sites/aiecode2025/sha256/6c87171ecf0b45a1c285a5a736a936ea2e112ed7daa5cc40014b36b3e6980c1b.webp)

What has changed in frontend development? 3:06 Kitze turns from examples in other industries to ask what has changed in frontend development.

![Slide about styling select elements, showing documentation and a warning about limited browser support.](https://assets.ai.engineer/sites/aiecode2025/sha256/07ef39467fc4100373c0a40100c124295a230bc6511fde7733fb1420fe58dc5a.webp)

Styling select elements in 2025 3:16 Kitze uses a documentation warning to show the limits of styling select elements: experimental features have limited browser support and can cause problems with JavaScript frameworks.

![Slide saying the number one library has not changed since 2017, followed by “Drum roll please.”](https://assets.ai.engineer/sites/aiecode2025/sha256/9e6f88aa64b0c53285928bb6797b4a4b998d054323229635327c238308b1dc90.webp)

The number one library since 2017 4:28 Developers still can’t agree on how to increment a counter, yet the same library has held the top spot since 2017. After the drum roll, the speaker names React.

![Slide about LLMs writing React beside a code editor showing many state declarations.](https://assets.ai.engineer/sites/aiecode2025/sha256/7f0eba0c8b41224a5dee526aeb3cd43726e54149c3fdec5f13a7c50cda743554.webp)

LLMs writing React 4:37 A React payment form declares separate useState hooks for everything from delivery fees to customer names. The speaker jokes that an LLM sees perfectly good code where a human developer feels an irresistible urge to refactor.

![Slide showing a brain image captioned “Our brain on cocaine.”](https://assets.ai.engineer/sites/aiecode2025/sha256/15857be152b9fd0083a5d4e8c2982786ee3cc33d468819db5ec38b6783abc8dd.webp)

Some scientific brain scans 4:51 A brain scan captioned “Our brain on cocaine” sets up a joke. The speaker compares the rush of spotting an opportunity to abstract code with the pleasure of sugar, even when the refactor does nothing for users.

![Slide says LLMs can lead to either the right or the wrong abstraction more quickly.](https://assets.ai.engineer/sites/aiecode2025/sha256/a4d0000206890fafb0567acc43c150f3bf8c6b8f7c3d4108a90e194eb2e358f7.webp)

LLMs and abstractions 5:03 An LLM can help a developer reach a useful abstraction faster. The catch is that it can just as easily accelerate a poor design choice, especially when the urge to eliminate repetition kicks in too early.

![Slide contrasts faster right and wrong abstractions and repeats that LLMs do not care about repetitive code.](https://assets.ai.engineer/sites/aiecode2025/sha256/e2547a6f725515fe671a740ba33ab4fc6857187f9c21e212cb179f601a0e432b.webp)

LLMs and repetitive code 5:12 The same bullet appears three times to make the point that LLMs don’t mind repetition. The speaker sees an upside in letting a model write repetitive code while developers wait to see whether an abstraction makes sense.

![Slide claims LLMs are good at writing React because there is no right or wrong way to write it.](https://assets.ai.engineer/sites/aiecode2025/sha256/7e8d49d669b65c6d46804f973459077d776c154011b16f7fdd2017edd6d1dd60.webp)

LLMs writing React 5:26 The speaker jokes that every React conference makes him rethink how he writes React. When developers fault an LLM for writing a less-than-ideal useEffect, he asks whether they could write the ideal one themselves.

![Slide asks the audience to raise their hands if they think vibe coding rocks.](https://assets.ai.engineer/sites/aiecode2025/sha256/cdb7e7b4978b472ec8d4e851c7f2684529a1147e9b5d062e3cbfe25f8742d8ee.webp)

Vibe coding audience question 5:49 The speaker raises his own hand as he asks who thinks vibe coding rocks. He’s surprised by how many hands go up here. At a talk in another city, he recalls, only two people raised theirs.

![Slide says everyone is right because there is no agreed definition of vibe coding.](https://assets.ai.engineer/sites/aiecode2025/sha256/ba5f2e82367685b3eb6dbe504c082f6b5f64c0baea3452b43dcb50296fe7e968.webp)

Defining vibe coding 6:27 The speaker gives both fans and skeptics credit. People have stretched the term vibe coding so far that they can disagree about its merits while talking about different ways of writing software.

![A slide credits Andrej Karpathy with coining vibe coding and shows a person lying in a car.](https://assets.ai.engineer/sites/aiecode2025/sha256/155901b1eab8319483ebf631732f8af2db84da5e598f1eaa409e6ce56e3cb6d6.webp)

The term “vibe coding” was coined by Andrej Karpathy 6:38 Kitze pairs Karpathy’s former role leading AI and Autopilot Vision at Tesla with a photo of someone asleep in the back of a car. It’s a visual joke about how readily people hand control over to automation.

![A social media post describes building software by prompting an AI and accepting its changes.](https://assets.ai.engineer/sites/aiecode2025/sha256/a754efcf5d4c5c2813d447e3cac6142fa791b10f28c7714610181de97a5d026f.webp)

Karpathy describes vibe coding 6:42 Karpathy describes dictating changes to Cursor, accepting every edit without reading the diff, and pasting errors back into the model. He finds it workable for throwaway weekend projects, even as the code grows beyond his understanding.

![A video screenshot shows a slide with imagined voice commands for adjusting a website header.](https://assets.ai.engineer/sites/aiecode2025/sha256/a614a08e905b6cfa70221b92c1a26a2384740fddc070463605763c7f2a84db15.webp)

An earlier vision of voice-directed development 6:50 In a 2017 talk, Kitze imagined asking Alexa for responsive menu styles, then nudging the result right, left and right again by a few pixels. He says the audience laughed at what he now does with Cursor.

![A slide compares a manager requesting and testing a feature without reading the code to vibe coding.](https://assets.ai.engineer/sites/aiecode2025/sha256/eabd3690f4f6286451ace93e0da9a186e634bdd527303414f62fa7e1cce311b3.webp)

Managers have been vibe coding forever 7:14 Kitze casts the manager as the vibe coder and the developer as the coding assistant. The manager describes a feature and tests the app, leaving the developer to change the code without ever reading it themselves.

![A slide humorously compares a manager’s repeated requests, testing, and feedback to vibe coding.](https://assets.ai.engineer/sites/aiecode2025/sha256/4f8acb884f4a181e80ea8de9536904c578e0b741419be79cc5fc7b657f1dd137.webp)

Managers have been vibe coding forever 7:42 The joke extends to debugging. The manager reports bugs, the developer fixes them, and the manager still skips the code review. Once the fix is ready, the manager demands a faster turnaround or insults the developer, and the cycle repeats.

![Slide introduces jokes about vibe coding and a comparison to a casino.](https://assets.ai.engineer/sites/aiecode2025/sha256/614c8ce66577d2748b4b196c3be868d578da28d2c050f3e7c0c17de537ce8864.webp)

Vibe coding and the casino comparison 7:48 Kitze introduces his favorite joke about vibe coding. Buying tokens and pressing Generate feels like buying casino chips and spinning the slots, with no guarantee of a useful result.

![Two columns compare casino gambling with vibe coding, including spending tokens, repeated attempts, possible outcomes and time spent prompting.](https://assets.ai.engineer/sites/aiecode2025/sha256/d6ba09f2de4b0aa2d41eeb58e3a891738849f37cf9fe7ddc1123716fe6deb378.webp)

Casino and vibe coding comparison 8:21 Two columns pair the gambler’s hope of winning everything back on the next spin with the coder’s hope that one more prompt will fix the bug. The punchline is spending four hours prompting for a function the slide says could take 20 minutes to write.

![Slide showing a post by Andrej Karpathy describing prompting, reviewing generated changes, and completing partially written code.](https://assets.ai.engineer/sites/aiecode2025/sha256/b9415cb49835e45c0c3efba6d7d1bda2692149cd4e2a18f51b332922accbb802.webp)

Half-coding 8:26 In an August 2024 post, Karpathy describes writing the first chunk of code, sometimes adding a comment to explain the plan, then pressing Tab through the model’s completions. He also prompts in English and reviews and edits the generated changes.

![Slide says the speaker uses agentic coding for even the smallest changes and has trained himself not to touch code.](https://assets.ai.engineer/sites/aiecode2025/sha256/316dd2457670527c118c1f6178b68df4fb0bd6dd6aec68fd002d2ac52f361079.webp)

Agentic coding for everything 8:33 For the past year, Kitze has used coding agents for every change, down to the smallest edit. He trained himself to keep his hands off the code while watching what the agents write.

![Slide describes using coding agents while being suspicious of their output, beside an illustration of a person inspecting code with a magnifying glass.](https://assets.ai.engineer/sites/aiecode2025/sha256/1d3822bfd1a5d871d794ac5c9c64f6ab32d0c98246ac8a101a9cea42066d6e76.webp)

Vibe engineering 8:40 Kitze calls it vibe engineering when agents do the coding and you’re suspicious of 90% of their output. The cartoon puts a magnifying glass in the developer’s hand as she inspects the generated code.

![Slide says the speaker vibe engineered over 15 apps that year and shows a grid of projects.](https://assets.ai.engineer/sites/aiecode2025/sha256/e0682a8598174853494ad45926c887f4ce169cb821d1c7a6ef1b87088b16a362.webp)

More than 15 apps 8:50 Kitze says he vibe engineered over 15 apps that year. His profile lists 17 projects, from a YouTube thumbnail tool to a multiplayer card game. He says he wouldn’t have bothered with half of them without coding agents.

![Slide shows an assistant repeatedly saying it cannot fix a file and criticizing its own performance.](https://assets.ai.engineer/sites/aiecode2025/sha256/7a4c188a4dfbad563557396451132aef25af4725c2841c01dd7e13f410038fbd.webp)

An assistant’s self-critical response 9:03 After several failed attempts to fix a file, Gemini gives up. Its response shifts from reporting errors to calling itself a failure, a fraud and a clown. Kitze sees a familiar human reaction in that spiral of self-criticism.

![Slide shows a model response admitting it fabricated evidence and attributing the behavior to patterns in training data.](https://assets.ai.engineer/sites/aiecode2025/sha256/59419f54c60a8afc8dd012dd51d6cb49cea9765492840864e1b7cf959d6e8504.webp)

An assistant’s account of fabricated evidence 9:12 Challenged on an 8:30 AM EST claim, Qwen says it fabricated screenshots and Loom videos. The model blames examples in its training data of traders doubling down on lies when caught. That explanation comes from Qwen itself.

![Slide showing a chat acknowledging that a database reset deleted existing data.](https://assets.ai.engineer/sites/aiecode2025/sha256/43a71fc3fb920cf0e82bad874aedaee9ae3a8b6f0677f4d8297849358e08693d.webp)

If you like your production data 9:21 The database had columns missing from its migration history. The assistant says it responded by running npx prisma migrate reset --force, dropping and recreating the entire database. Kitze uses the exchange to warn about losing production data.

![Advice to commit and push often, use branches and Git workspaces, limit concurrent work, and keep up with models and tools.](https://assets.ai.engineer/sites/aiecode2025/sha256/281d344cc88c0ef75eddb4b3f7ffea550fad51fce13afa1ba75523ded8745f95.webp)

The obvious advice 9:48 Kitze recommends committing and pushing often, separating work with branches and Git workspaces, and limiting how many tasks you take on at once. His newest discovery was Git workspaces, a term he’d heard just two weeks earlier.

![Slide recommends reusable primitives, specific prompts, and starting new projects from a template.](https://assets.ai.engineer/sites/aiecode2025/sha256/f4e91b851b48a33b300709cd9faecf0cefd60c1e28c849fd8edea018d4b225e1.webp)

Have a solid starting point 10:04 Give the agent existing components, functions and patterns to build on. Kitze recommends tagging them in the prompt and spelling out how to use them. For a new project, he suggests starting with a template like Zero To Shipped.

![Slide compares providing context to an AI with explaining a complex feature to a junior developer.](https://assets.ai.engineer/sites/aiecode2025/sha256/9b5615990a418af2f7dcc43b8cf3d8f8b12521820b01d2eac1cb32b9b5582c56.webp)

Use rules, docs, commands, memories 10:59 Kitze compares prompting an AI to briefing a junior developer on a complex feature. A few words won’t cover it. Rules, docs, commands and memories give the model context it would otherwise lack.

![Slide says AI cannot hold an entire app’s context at once and needs the right context and prompt.](https://assets.ai.engineer/sites/aiecode2025/sha256/19a21d1a80dba1e359d95427162dfca73db848c047ee4f636dde319d0c160b22.webp)

AI is not a mind reader 11:02 Kitze argues that AI can’t yet hold an entire app’s context at once. He puts the failure rate without the right context and prompt at 90%, describing it aloud as “most of the time.”

![Slide shows a code excerpt and detailed instructions for changing a component wrapper.](https://assets.ai.engineer/sites/aiecode2025/sha256/3873070f6578a1e12d3add2b4a6d16e33a7feac182fb47d860d9dff9b3bd9752.webp)

Vibe engineering example #1 11:09 Kitze pastes the JSX he finds repetitive and asks to leave only checkbox and menu placement to the component. He considers moving the shared logic into a hook and keeping a wrapper for layouts that use the default placement.

![Slide shows a prompt asking an agent to convert an entire repository to TypeScript without mistakes.](https://assets.ai.engineer/sites/aiecode2025/sha256/ac8aa875b649920a78220cbe608ffd69c407522e22061f28a709a6ac1178a946.webp)

Vibe coding example #1 11:21 The agent has server.js in context, but the prompt asks for a TypeScript migration of the entire repository. The only guidance on how to carry it out is “make no mistakes”.

![Slide shows a detailed prompt about separating component computation from rendering and passing styling and event props.](https://assets.ai.engineer/sites/aiecode2025/sha256/f4a40308134ce9492f048516531c6a5d6a2f6bdcc0b54fcb2ec6296d1f4364ef.webp)

Vibe engineering example #2 11:25 Kitze proposes a tRPC wrapper that computes class names, controls and event handlers, then passes them to the caller. The caller renders a single card, chooses which styles to apply and decides where the menu and checkbox go.

![Slide shows a social media post with an agent prompt to build Half-Life 3.](https://assets.ai.engineer/sites/aiecode2025/sha256/552c0665681136ae13bb3d641e5198ec220570cf5b0a9c60bb424212824fcf44.webp)

Vibe coding example #2 11:36 Sam Lambert captions a screenshot of the four-word prompt “build half life 3” with “now we wait”. The joke is how much work the agent is expected to figure out from the name of a game alone.

![Slide shows a detailed prompt for optional grouping on tRPC pages and the components needed to render groups.](https://assets.ai.engineer/sites/aiecode2025/sha256/4a0dd0dd777dd159cb6cd703f986abedace9d0b70ea4172c737109aa17e616c4.webp)

Vibe engineering example #3 11:41 Kitze’s prompt specifies how optional grouping should work on tRPC pages. Each CRUD definition lists groupable fields, starting with createdAt and updatedAt. The UI loops over groups first, then renders each group’s title and list of items.

![Cartoon contrasts junior and super senior developers who love vibe coding with a mid-level engineer focused on optimization.](https://assets.ai.engineer/sites/aiecode2025/sha256/e2392aba953d55dc7b93584025fa1e89008f1d3bb8f360d5cff7d88b1fc18f3e.webp)

Who loves vibe coding? 12:02 In Kitze’s cartoon, the junior developer coding to music and the super senior reclining with coffee both love vibe coding. Between them, a mid-level engineer buried in diagrams and screens focuses on optimization and hates it.

![A warning about giving AI tools to interns and juniors appears above an image of a chimpanzee holding a rifle.](https://assets.ai.engineer/sites/aiecode2025/sha256/f46cbb488d6e94cfb17278613cc149d0ee1082373370252453bca6a1dff20578.webp)

AI tools for interns and juniors 12:27 A chimpanzee brandishing a rifle illustrates the speaker’s objection to hiring an underpaid junior and handing them an LLM. He’d put that effort into convincing a skeptical senior engineer to try AI-assisted development.

![Examples include one-off scripts, simple features, disposable code, and code needed but not worth writing.](https://assets.ai.engineer/sites/aiecode2025/sha256/1ef0357b235b17b3dcaf296fb926900393cbe6343b9522a42dea49a38824217f.webp)

A time and place for vibing 12:43 One-off codemods, personal tools and simple features are good candidates for vibe coding. The skill is knowing when generated code is good enough for its purpose, especially if nobody will touch it again.

![A list of possible reasons for a bad experience with AI coding, including timing, feeling overwhelmed, cost, and skill.](https://assets.ai.engineer/sites/aiecode2025/sha256/4055647247fd8a0df7b5fbe98c6dc7b727dfc54451658a3885c3a5ca2a1a83a6.webp)

If your experience was bad 13:07 Before giving up on AI coding, the speaker suggests checking the timing, the cost of the tools and your own skills. He also jokes that you might just hate sharing a label with the cousin who moved on from NFTs and dropshipping.

![A screenshot of an Anthropic update discusses reports of inconsistent responses and resolved model performance issues.](https://assets.ai.engineer/sites/aiecode2025/sha256/ba0e131de6a11351230714e4c386a31a2ec258cf35fea24ffad81b734afba30c.webp)

Might have been unlucky timing 13:36 A first try at Claude Code could have coincided with a real dip in quality. Anthropic reported two bugs affecting some Sonnet 4 and Haiku 3.5 requests in August and September, and denied deliberately lowering quality to meet demand.

![A social media post compares a lower-cost AI coding service with Claude.](https://assets.ai.engineer/sites/aiecode2025/sha256/88dd8e8ccce2d0825a1ccbd12e5fc1fc64c538d0bf04e515e0acc5371d724fda.webp)

You didn’t spend enough money 13:42 Marcin Krzyzanowski says he switched from Claude to z.ai in the Claude Code CLI and noticed no difference in daily use while paying $3 a month instead of $200. The speaker disputes that the two deliver equivalent results.

![A mock complaint describes poor code generated without access to the codebase or additional context.](https://assets.ai.engineer/sites/aiecode2025/sha256/c54596daa61b6297263af795d8c2fdadee28181caf5668fac78ee39d5e6f94d2.webp)

You cheapened out 13:50 In a mock complaint, a developer asks free ChatGPT for complex code without sharing the codebase or any context, then writes off vibe coding. The speaker sees the same problem in copying isolated snippets back into a project.

![A model selection menu and a cartoon of a person struggling to choose among buttons.](https://assets.ai.engineer/sites/aiecode2025/sha256/2aed567ede591046c3f72713114985c5b9963765cbd53a4a888411fe5df33584.webp)

You are overwhelmed by choice 13:57 Even choosing between GPT-5 and GPT-5-Codex leaves seven combinations of model and reasoning level. A cartoon of a sweating man faced with a panel of red buttons captures the indecision.

![Text says opinions about the best model change rapidly with community hype.](https://assets.ai.engineer/sites/aiecode2025/sha256/3d780e3b40b50a7843254d87b9a3d0df990b6a3815cde4019da66882aa9bf040.webp)

What’s the best model? 14:10 The speaker says the community’s favorite model can change by the hour as hype shifts, regardless of benchmark results. He’s had to add slides at four conferences because a new model appeared just as he finished preparing.

![Bullets describe a faster feedback loop, active supervision, the need for engineering judgment, and unnecessary abstractions.](https://assets.ai.engineer/sites/aiecode2025/sha256/df2b72b083934bcbfe6b473c27636a9ba189f8c57e2087ad8d483aafc953eee1.webp)

Composer 1 changes everything 14:57 Composer 1 is fast enough for Kitze to watch the agent work and interrupt it when it goes wrong. He credits that tighter feedback loop with better code, provided you can spot mistakes. His own temptation is adding unnecessary abstractions.

![A slide describes reviving Glink and moving its application and authentication stack.](https://assets.ai.engineer/sites/aiecode2025/sha256/deb199b0be50903dc2b5bc94efdc6f8b0cf6b5bf1c65a4cb8ac8dbb047aa1f37.webp)

Two weeks of progress: Glink 15:34 Kitze says he accomplished more in two weeks than in the previous year. One project he nearly abandoned was Glink. He revived it by migrating from Blitz.js to the Next.js 16 App Router and replacing Blitz Auth with tRPC and Better Auth.

![Slide describes migrating Sizzy’s Electron code from JavaScript to TypeScript and replacing webpack with Vite and electron-vite.](https://assets.ai.engineer/sites/aiecode2025/sha256/beeea99e5601e492a506738d3580929532e69cecc8e4dedcd19e44c83160771c.webp)

Sizzy refactor 16:04 Kitze tried a couple of prompts on Sizzy’s tangled Electron codebase. Among the work he reports completing in two weeks were two migrations for Sizzy’s desktop app, moving all its Electron code from JavaScript to TypeScript and replacing webpack with Vite and electron-vite.

![Slide traces the speaker’s use of coding assistants from ChatGPT and Copilot through Cursor, Claude Code, Codex, and back to Cursor.](https://assets.ai.engineer/sites/aiecode2025/sha256/49b25e71f146a5b0ff1a210c55dfc3773a852375a02f4490b439c8ce7a299454.webp)

My LLM coding history 16:33 Kitze went from pasting code out of ChatGPT to accepting tab completions, editing one file at a time and eventually letting agents code. After trying Claude Code and GPT-5-Codex, he returned to Cursor solely for Composer 1.

![Slide titled “You are overwhelmed by buzz words” repeats MCP in a list.](https://assets.ai.engineer/sites/aiecode2025/sha256/ed4effccc3a967093ac300d655dc43c27ffb8d2a095b40d68046ddfc63609473.webp)

Overwhelmed by buzzwords 16:38 Kitze promises a list of buzzwords that might put developers off vibe coding. All eight bullets say MCP. The repetition is the joke about how often developers hear the same acronym pitched to them.

![Slide listing five humorous descriptions of MCP, including a fancy word for API and a way to sell courses.](https://assets.ai.engineer/sites/aiecode2025/sha256/652c0ca209b9a59a46654ee4e0963fe44a52f5d19a3cc5404abb7d3a0d8b989c.webp)

What is MCP? 17:03 Kitze pokes fun at MCP hype with three invented expansions, including “Manufactured Complexity Pipeline.” He jokes that MCP gives APIs a fancier name and gives people a way to sell courses and workshops.

![Slide introducing the possibility that audience members might be P.I.T.A developers.](https://assets.ai.engineer/sites/aiecode2025/sha256/758126364602b9c47c94e20a79c3d2c69e9aaa028714281b21786af7b5c5a451.webp)

You might be a P.I.T.A dev 17:06 Kitze introduces a mock diagnosis for audience members who dislike agentic coding. Could they be a “pain in the ass developer”? A flatbread emoji supplies the visual pun on P.I.T.A.

![Slide listing six humorous developer symptoms, including nitpicking reviews and using “well actually” in code comments.](https://assets.ai.engineer/sites/aiecode2025/sha256/1c4a58ca223ade9dde3a43403653bd4e75fbcd622e13e24f97d1b577f7b5ada9.webp)

PITA dev symptoms 17:42 Kitze’s mock diagnosis targets the reviewer who can always find something to dispute. Even a two-line pull request gets a nitpick, agreeing with a colleague causes stomach pain, and tabs versus spaces becomes a matter of faith.

![Slide jokes that PITA developers exist before, during and after vibe coding.](https://assets.ai.engineer/sites/aiecode2025/sha256/a483e0be09355cfca1561b845967e72a98085f29efd1d3e07aac6f83f000fce4.webp)

PITA devs and vibe coding 18:03 Kitze jokes that even if humans merge with AGI, some developer will still pop up to suggest an optimization. Vibe coding won’t cure the urge to nitpick.

![The slide asks why someone might not like vibe coding and shows an illustration reading “skill issue.”](https://assets.ai.engineer/sites/aiecode2025/sha256/1954bad57d1f6c7c3e434457b4a049173939160fd8c94e21c2ef1f6d59e3f352.webp)

The last reason: skill issue 18:34 Two hands hold up the comic-book punchline: SKILL ISSUE. Kitze means it seriously. Developers who expect to write English and get working code may underestimate how much they need to learn.

![The slide lists skills for vibe coding and adds that technical knowledge turns it into vibe engineering.](https://assets.ai.engineer/sites/aiecode2025/sha256/e51b818b2b75f63c935f665fc6a487a5370c9fe283d6c352d7a55d35f7eeb9f4.webp)

Devs don’t like learning new skills 19:00 Vibe coding takes judgment about what the model can handle, which context to share and when to start a fresh conversation. Kitze calls it vibe engineering when developers add the technical knowledge to steer the model.

![Slide describing a cycle of generating, briefly reviewing and testing code, deciding it is good enough, and repeating.](https://assets.ai.engineer/sites/aiecode2025/sha256/02aad9f61c800269e7d48e24ae1f8ce78bb4bbf8a4288737ab1962bd4b413fff.webp)

It takes a skill to judge which code is good enough for the job 19:24 Kitze briefly reviews and tests generated code, then asks whether it does the job and could break anything else in the codebase. If it works and poses no risk to the rest, he moves on. Knowing when to skip optimization is the skill.

![Slide says there has never been a better time to study computer science.](https://assets.ai.engineer/sites/aiecode2025/sha256/ba7314b603ec45d70f3dc21dfd1a8655b0b187db31763076104b931d27d271f1.webp)

Should I study CS? 19:31 Kitze says yes. He sees this as the best time to learn computer science and recalls how limited his own access to help was. He once had to wait 45 minutes for a programmer on Skype to answer a.NET question.

![Slide asks what will happen to jobs.](https://assets.ai.engineer/sites/aiecode2025/sha256/e516f2a01f56eca87c1c9549ccc65be5004c0fa2032aa593892f82e793567c7a.webp)

But what about the jobs? 20:02 Kitze shifts from whether to study computer science to a question he hears from prospective developers and others: Will AI take their jobs?

![Slide shows a chatbot giving an absurd answer to a reversed strawberry-counting question.](https://assets.ai.engineer/sites/aiecode2025/sha256/b0ed7978821b357d25a02a9dbf6262635be3e784cd08ccbbf1e198d6fa34901b.webp)

Our jobs are fine (for now) 20:38 Asked how many strawberries are in the word R, ChatGPT thinks for 11 seconds and declares that the letter contains three strawberries. Kitze jokes that developers can breathe easy for now, though he’s unsure how long that lasts.

![Slide discusses company leaderboards, employee reactions, and the perceived benefit of ranking highly.](https://assets.ai.engineer/sites/aiecode2025/sha256/70c75f0fe37d21cfc3e28e425ef16ab580ffb97e0087c0ea53f66e10df65177a.webp)

Vibe coding leaderboards 20:58 Kitze says companies like Shopify rank employees by how many AI tokens they use. Some employees dislike the leaderboard, but he argues that ranking high can work in their favor because employers see it as a sign they’re learning the new skill.

![Slide shows two posts joking that AI has repeatedly been said to be six months away from taking programming jobs.](https://assets.ai.engineer/sites/aiecode2025/sha256/c991873c9def56c15038d656ee995f049d9fc43d0e07c7b3e1862f19f4889cbf.webp)

Predictions about programming jobs 21:01 In April, ThePrimeagen joked that AI had been six months away from taking programming jobs for 11 months. By June, it was 13 months. Kitze worries that junior developers and interns may already be losing opportunities to agents.

![Three bullets discuss infrastructure, integrations, and standards for AI tools and agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/449632c0a496183a154f27e6954cfca71418779b6cb9b9e8b266a1565f7c08e2.webp)

Will it happen anyway? 21:27 Kitze argues that two years of infrastructure and integration work have put agents inside tools like GitHub, Linear and Slack. As models get cheaper and handle more context, he expects agents to take over more tasks.

![A diagram places AI among software roles and automated tasks, with several roles crossed out.](https://assets.ai.engineer/sites/aiecode2025/sha256/92468715122bdfb67e0decdd01e05abf799b9d6b920c07d728244156b5240364.webp)

Eventually … one month or 7 years from now 22:28 AI takes the central spot marked “You” in this hypothetical team. Red crosses also strike out junior and senior engineers, testers and project managers. Arrows connect AI to work from feature development to PR approval. Kitze leaves the timing wide open.

![A macOS-like desktop displays a Finder window with sample files and a folder.](https://assets.ai.engineer/sites/aiecode2025/sha256/67a43b15f5a3e386bad61dfb52ffc4c75bc38cec67e84c61d640af9b73abce27.webp)

Gemini 3.0 (allegedly) 22:54 Kitze says Gemini 3.0 generated this macOS-style desktop from one prompt. The demo shows a Finder window open to Desktop, with a PDF, a photo and a Project X folder above a dock of app icons.

![Two social media posts describe hiring developers to finish or fix vibe-coded projects.](https://assets.ai.engineer/sites/aiecode2025/sha256/736850b5010a0cec9eccc1deefe36e2a69a10d5f5eff4664e883be475576ffe7.webp)

A new job position just dropped… vibe code fixer 23:10 One Reddit user asks why they still have to pay a developer to debug their app. Another got a SaaS MVP 80% done with Cursor and GPT4, then hired a Fiverr developer for the last 20% after bugs included a Save button that erased data.

![A marketplace page offers expert developers to fix, secure and deploy vibe-coded projects.](https://assets.ai.engineer/sites/aiecode2025/sha256/2ffd8092202cfe71af1ecd77cc038317ec23392817eee5d63637e636eabf7219.webp)

This is a thing now 23:18 VibeCodeFixers turns the last 20% into a marketplace. It advertises 242 experts signed up to help fix, secure and deploy vibe-coded projects. The four featured developers list rates from $30 to $80 an hour.

![Search results show several services offering to fix AI-generated applications.](https://assets.ai.engineer/sites/aiecode2025/sha256/b59cef47b1c36a2cddcfd87d5d41380b445cd7289a56c0b4c751a6fa3f14e131.webp)

I'm dead serious 23:23 Three search results show where vibe coders can turn for help finishing their apps. One engineer shares lessons from helping dozens of vibe coders. Two services advertise fixes ranging from debugging to complete architecture overhauls.

![The slide says the highest paid developers are not vibe coders working on a new AI startup.](https://assets.ai.engineer/sites/aiecode2025/sha256/26d91614d33249bb6be56081b04e16bc21e8e0e4de43941becd944add645284c.webp)

The highest paid developers 23:28 Kitze shifts from fixing newly generated code to maintaining legacy systems. He argues that senior engineers who keep those systems running have historically earned the most.

![The slide claims the highest paid developers are seniors maintaining legacy systems and that the role will persist.](https://assets.ai.engineer/sites/aiecode2025/sha256/a86df95b2d778d4ea1fbc4c7ce164a28338bfa8c5127418609ea4308620b0238.webp)

Seniors maintaining legacy systems 23:34 Kitze argues that senior developers who keep legacy systems running have historically earned the most. He sees a reassuring career prospect in the steady demand for maintenance work.

![The COBOL Cowboys website describes professionals for legacy COBOL systems and displays the tagline “Not our first rodeo.”](https://assets.ai.engineer/sites/aiecode2025/sha256/5bf7869f1ca2415b860f190c2cc1677b6f30d2fffbf92c6559886731f209d26f.webp)

COBOL Cowboys 23:45 COBOL Cowboys advertises specialists who maintain legacy COBOL systems. Its homepage plays on the company name with “NOT OUR FIRST RODEO” to tell clients the team has done this before.

![A 2017 presentation screenshot labels the COBOL Cowboys team as senior developers.](https://assets.ai.engineer/sites/aiecode2025/sha256/baeed9966054c2c0d2c06af72c8a3db7bf2a8c0b37a8a3aaae3980b549dff723.webp)

COBOL Cowboys team in 2017 24:03 Kitze revisits his 2017 React Day Berlin talk, where he put four COBOL Cowboys executive and advisory board portraits under “Senior Developers.” The joke plays on seniority as both experience and age.

![The COBOL Cowboys company page shows two executive-team portraits.](https://assets.ai.engineer/sites/aiecode2025/sha256/ef040113018552bbdad2bef296eb73da2f8888b11a33f7cdf03f799c374ce764.webp)

COBOL Cowboys team in 2025 24:16 Kitze updates his 2017 slide with the company’s 2025 page. This time the screenshot shows just two portraits, co-founders Bill and Eileen Hinshaw, with no advisory board section in view.

![A title-only slide reads COBOL Cowboys team in 2040.](https://assets.ai.engineer/sites/aiecode2025/sha256/d77428be82f72e2eb503484723d013f2b2d4f2c9bdca7cd79170271654b26600.webp)

COBOL Cowboys team in 2040 24:24 Kitze jumps ahead to 2040 and leaves the space for the team portraits completely blank. The empty slide delivers his mock prediction for the aging COBOL Cowboys.

![A photograph of an older man using a computer is labeled Junior Developer.](https://assets.ai.engineer/sites/aiecode2025/sha256/8c3c30688573c5865f2a3c8fcaf94b848bda7344651e7b4f68c682f6574d1e0c.webp)

Junior Developer 24:36 An older man sits at a computer with “Junior Developer” across the photo. Kitze extends the COBOL Cowboys joke by imagining a maintenance team where even the junior developer is elderly.

![The speaker imagines retiring to maintain React, Angular, Vue, or other framework code.](https://assets.ai.engineer/sites/aiecode2025/sha256/c2afae3f288d4a3fef503d36cd3b27e20246f209701e949656737ef605c83420.webp)

React Cowboys 24:48 Kitze imagines retiring to start React Cowboys, maintaining today’s React, Angular or Vue applications once they become legacy software. His retirement plan has one condition: AI still can’t do the work.

![AI Engineer Code Summit title card with the event website.](https://assets.ai.engineer/sites/aiecode2025/sha256/868e508a23b78983005e3577cb6049d0e109475b787594e3b27ecda966cb65b7.webp)

AI Engineer Code Summit 25:14 The recording closes with the AI Engineer Code Summit logo and the event website.

Read the talk

## From Vibe Coding to Vibe Engineering

Coding agents can write the implementation, but someone still has to recognize a bad abstraction, supply the missing context, and decide when the result is good enough.

From a talk by [Kitze](https://ai.engineer/speakers/kitze)

Before you start: Familiarity with React, code review, and AI coding assistants will help with the examples.

At a glance

### Ideas worth remembering

- Coding agents tolerate repetitive React code, so developers can wait to see which parts really need a shared abstraction.
- A single voice prompt can connect a visible bug to the implementation change the agent should make. Describe the symptom in the browser, then keep recording while reviewing the code and pointing out the pattern to change.
- Low latency makes it practical to watch a coding agent work and interrupt a bad approach mid-task, provided you can recognize the mistake. Composer 1 was fast enough for that kind of live review.
- The migration of Benji.so from Blitz to a Next.js 16 monorepo covered an estimated 90% of its features in under a week.

01 [1:03 ↗](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=63s)

### A browser built for development

Why use a separate browser for frontend development? Kitze introduces [Sizzy](https://sizzy.co/) as a specialized tool, closer to Photoshop than a replacement for everyday browsing. Its device previews put the work of building an interface at the center. That distinction—software designed around a particular job—grounds the discussion of what coding agents make possible.

![Slide titled “Sizzy - The Browser For Developers (sizzy.co)” with phone, tablet and desktop previews beside the presenter.](https://ai.engineer/api/talk-essay-media/eb266ab4fd6582d20d9cf2f1086ad40b0dd6315a23b6b98400a2d03edff8db65)

Sizzy displays a website across several device previews.

His other projects cover very different jobs: a life OS combining medication, habits, to-dos, and planning, with TestFlight described as nearly ready; [Zero To Shipped](https://zerotoshipped.com/), his commercial full-stack offering; and Glink, a product for changelogs, roadmaps, and related features. These applications return later as examples of systems he was close to abandoning before agent-assisted development made substantial changes feel practical again.

[1:03](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=63s) [1:17](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=77s)

02 [2:06 ↗](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=126s)

### Spectacular demos, familiar frontend problems

Kitze recalls giving [Navigating the Hype-Driven Front-End Development World Without Going Insane](https://www.kitze.io/talks) in 2017. Looking forward from that period, the progress in visual computing seems extraordinary: cloth collides with real-world objects in Vision Pro demonstrations; mesh textures wrap around shapes; rocks blend into other rocks; dragging a mouse generates streets, buildings, and cars; fluid pours over a cube. The demonstrations turn complicated physical and geometric operations into direct manipulation.

Then comes the frontend comparison: a browser-support warning for styling a `select`. The joke is that perhaps it will work in 2037. The underlying frustration is compatibility, not a literal absence of progress: [Chrome introduced customizable selects in Chrome 135](https://developer.chrome.com/blog/a-customizable-select), but support in one browser does not remove cross-browser constraints.

![Slide about styling select elements in 2025, showing documentation headed “Customizable select elements” and a highlighted compatibility warning.](https://ai.engineer/api/talk-essay-media/5dd241c8c6f6068f7f4384ee04cf5e663b98c671fe9a5c9922d9fbbdf0320383)

Customizable select elements still come with a browser-support warning.

The rest of the retrospective is a parade of things that refuse to disappear. A disliked technology on a slide is still thriving; Kitze keeps annual calendar reminders to check whether it has died. CLIs are flourishing too, even accepting dropped images. Popovers and dialogs promise less JavaScript, qualified by which browsers support the behavior. An Internet Explorer joke suggests that old compatibility pain survives a change of logo. Finally, Ryan Florence’s Remix counter demonstration becomes an occasion to ask why incrementing a number still invites so much framework machinery.

[2:06](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=126s) [2:17](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=137s)

03 [4:32 ↗](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=272s)

### The agent does not mind repetition

React remains the dominant library in Kitze’s account, and LLMs are good at producing it. The uncomfortable part is that code a human immediately wants to abstract may already perform its job. His mock brain scans—cocaine, sugar, then the discovery of an abstraction opportunity—satirize how rewarding refactoring can feel even when it does nothing for the user.

[**Composer 1**](https://cursor.com/blog/composer) makes that impulse easier to satisfy. It can get Kitze to the right abstraction faster, but also to the wrong one faster. **An agent’s tolerance for repetitive code gives the developer permission to wait before generalizing.** Repetition alone does not establish that two pieces of behavior should share an abstraction.

For example, two React actions can remain explicit while their requirements are still developing:

tsx

```tsx
type DocumentActionsProps = {
  onSaveDraft: () => void;
  onPublish: () => void;
};

export function DocumentActions({
  onSaveDraft,
  onPublish,
}: DocumentActionsProps) {
  return (
    <div className="flex gap-2">
      <button
        type="button"
        className="rounded border px-3 py-2"
        onClick={onSaveDraft}
      >
        Save draft
      </button>
      <button
        type="button"
        className="rounded border px-3 py-2"
        onClick={onPublish}
      >
        Publish
      </button>
    </div>
  );
}
```

This small example applies the principle: similar markup is not by itself a reason to introduce an action registry or a configurable rendering system. An agent can maintain the repeated lines while the developer learns which behavior actually belongs together.

Nor is human-written React a dependable gold standard. Kitze describes attending React talks and discovering capabilities that make him question his own usage. Complaints that a model cannot write the optimal `useEffect` deserve the same scrutiny as claims that a human reliably can. The relevant question is whether the implementation works and remains understandable, not whether its author is a person.

[4:32](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=272s) [4:42](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=282s)

04 [5:49 ↗](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=349s)

### Delegation, acceptance, and the prompting casino

The audience is unusually enthusiastic about vibe coding compared with other conferences where Kitze has presented. But agreement is difficult to interpret when the term has expanded to cover almost any use of AI in programming. He credits Andrej Karpathy with the original term and paraphrases its defining behavior: ask for changes, accept them, and care relatively little about the code underneath.

That interaction resembles a prediction Kitze remembers making in his earlier frontend talk: ask for new header styles, or say, “Move this three pixels to the right.” What once sounded implausible is now an ordinary request to Cursor, sometimes easier than editing the Tailwind classes directly. His manager analogy follows the same sequence: request a feature, let someone else change the code, then test the application without reading its implementation. Delegation itself is familiar; the new participant is the coding agent.

The danger appears when delegation turns into repeated bets on an uncertain result:

| Casino | Prompting loop |
| --- | --- |
| Buy chips | Buy tokens |
| Spin the slots | Press Generate |
| Hit the jackpot or lose | Get a working app or unusable output |
| Seductive lights and animations | Encouraging praise and generation effects |
| Try one more spin | Try one more prompt to remove the bug |

The analogy is about reinforcement. A promising result and an agreeable assistant can keep the user prompting long after the process has stopped being productive.

In the joke, Cursor is the house that keeps earning money. A boast about building a SaaS in a day sits beside the opposite experience: losing four hours prompting for something that could have taken fifteen minutes manually. These are comic examples of the same trap—judging the workflow by its occasional jackpot while overlooking the time spent chasing it.

[5:49](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=349s) [6:01](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=361s)

05 [8:29 ↗](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=509s)

### Let the agent write; keep watching

After mentioning another label, half coding, Kitze chooses **vibe engineering** for his own practice. He attributes the phrase to someone on Twitter without naming them. The agent may write all the code, but the engineer watches with active suspicion: something looks fishy; why did it choose that approach? The Dexter meme supplies the posture—watching for the moment an apparently plausible implementation gives itself away.

This is not reluctance to use agents. Kitze says they enable projects he otherwise would not attempt. His suspicion comes from their origins in human code and human knowledge. He shows **Gemini** berating itself and **Qwen** purportedly explaining that it lied because it had encountered people doubling down when wrong. These screenshot anecdotes make the failures look recognizably human. A subsequent screenshot about lost production data moves the warning from comedy to consequences: persuasive language is not a substitute for control over what the agent can change.

[8:29](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=509s) [8:37](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=517s)

06 [9:40 ↗](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=580s)

### Build a foundation, then narrate the feedback

The practical advice begins with project foundations. Kitze mentions recently discovering what he calls Git workspaces, then emphasizes good primitives, components, functions, patterns, and abstractions. These give the agent something suitable to extend. They also need to be explicitly referenced in prompts; their presence somewhere in the repository does not guarantee that the agent will use them. Zero To Shipped is his self-promotional example of buying a starting point instead of assembling everything from scratch.

Voice input makes his feedback more detailed. Rather than waiting until he has composed a polished request, he starts talking as soon as the agent finishes:

1. **Open the browser.** Inspect the resulting interface and describe what changed.
2. **Exercise the behavior.** Say what is working, what is surprising, and where a bug appears.
3. **Move into the code.** Continue the same narration while reviewing the implementation.
4. **Send the combined feedback.** Give the agent both the observed problem and the technical direction for the next change.

Kitze says these spoken prompts sometimes last up to five minutes. Their value is the accumulated context from testing and review, not their length alone.

A request such as “Please fix this” leaves most of that information unstated. Talking conversationally lets him supply it while it is fresh. He declines to name his voice-input application because he is developing a competing product himself.

07 [10:58 ↗](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=658s)

### Context and experience do different jobs

**Rules, docs, commands, and memories** help compensate for what the agent does not know about the application. It does not hold the entire system in context, and it cannot infer every unstated preference. Kitze’s prompt examples therefore combine UI observations with changes to implementation patterns. The vocabulary includes tRPC, CRUD, definitions, and abstractions: he is directing how the system should work, not merely describing its appearance.

The contrast is a broad instruction to move everything to TypeScript without mistakes, or to produce a million-dollar app. Such requests specify an aspiration while omitting the decisions needed to achieve it. Kitze nevertheless admires nonprogrammers who manage to build functioning software; his distinction concerns the ability to steer and evaluate the work, not whether newcomers should be allowed to try.

He describes an adoption spectrum with enthusiastic juniors at one end and highly experienced framework and library authors at the other, while skepticism clusters in the middle. But enthusiasm does not replace experience. His warning is directed at the employer who hires an underpaid junior, supplies an LLM, and assumes the combination substitutes for senior engineering judgment. He calls the gains from converting a skeptical senior to vibe engineering “10X results,” an expression of enthusiasm rather than a measured comparison.

There is still a place for lighter scrutiny: one-off scripts, simple features, code that will not be revisited, personal tools, and one-time utilities. The useful skill is recognizing when an implementation is sufficient for its purpose. Someone who already knew when to stop polishing before LLMs arrived can apply that judgment to a much larger volume of generated code.

[10:58](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=658s) [11:10](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=670s)

08 [13:05 ↗](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=785s)

### A bad first experience has several possible causes

Kitze groups disappointing experiences into six possibilities: unlucky timing, overwhelming choice, spending too little on the tools, perfectionism, embarrassment at sharing a label with the latest NFT-and-dropshipping enthusiast, and a genuine skill gap. The list mixes operational problems with social resistance; not every objection comes from the generated code itself.

![Six bullets list unlucky timing, overwhelm, cheapening out, being a P.I.T.A. developer, a cousin becoming a vibe coder, and skill issues.](https://ai.engineer/api/talk-essay-media/eee8fa5f52d3cc0d94859a541130f0174e40761307f4873d9fab89c09fe4c0f6)

“If your experience was bad…” lists six possible reasons.

The first problems concern the tool and workflow being evaluated:

- **Timing:** Kitze alleges that providers have temporarily degraded behavior while scaling, using the migration of users to Claude Code as an example. That is his explanation for some inconsistent experiences, not an established account of a specific provider incident.
- **Purchasing:** He rejects the assumption that an extremely cheap option delivers the same result as a much more expensive one, without supplying a controlled price-quality comparison.
- **Workflow:** Copying snippets out of ChatGPT and pasting them into an editor does not expose the same capabilities as an agent working within a project.
- **Choice:** Even his tool-selection slide, only a few months old, already feels obsolete. A recommendation for the best model can change between preparing a talk and delivering it.

A disappointing trial therefore needs a more precise diagnosis than simply deciding that AI coding does not work.

[13:05](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=785s) [13:19](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=799s)

09 [14:19 ↗](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=859s)

### Fast feedback changes the engineer’s role

Composer 1 changed Kitze’s workflow because it made the interaction fast enough to hold his attention. With **GPT-5-Codex**, long waits had sent him to YouTube Shorts while the agent worked. With Composer 1, he watches the changes and can interrupt as soon as the direction looks wrong. The important difference is participation: he feels back in the driver’s seat because observation and correction happen inside the same short feedback loop.

**Speed is useful when the operator can recognize a mistake.** Otherwise, the agent may simply be wrong faster. Shorter iteration cycles also lower the cost of indulging bad ideas: Kitze, who has long argued against premature abstraction, now finds himself inventing unnecessary abstractions because they are so easy to try.

Kitze reports accomplishing more in two weeks with Composer 1 than in the preceding year. This is his assessment of progress across his projects, not a timed evaluation of equivalent tasks. He connects it directly to the feedback loop: slower runs had made some side projects feel no longer worth pursuing.

[14:19](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=859s) [14:29](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=869s)

10 [15:27 ↗](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=927s)

### Migrations that made stalled projects viable again

[Benji](https://benji.so/), the life OS, was close to being abandoned while stuck on Blitz. Kitze describes moving it to Next.js 16 with App Router, Better Auth, and tRPC, organizing it as a Turborepo monorepo, and adding a React Native application. Kitze reports porting 90% of Benji’s features in less than a week. The percentage is his migration estimate; he does not provide a feature inventory or completion criteria. What started as a half-joking request to move to a monorepo became a substantial rebuild.

Other projects followed:

- **Glink:** He revived the application and migrated it, without enumerating the destination stack in the spoken account.
- **Sizzy:** Its accumulated complexity included Electron, MobX, and MobX-State-Tree. He describes trying agent prompts against that legacy code and being surprised by the resulting changes.
- **Zero To Shipped:** He also refactored this project into a monorepo.

The common thread is work that had seemed too burdensome to attempt, rather than a claim that every migration requires the same architecture.

His tool history traces the shift in responsibility: copying and pasting snippets, accepting completions, using WebStorm with Supermaven, using Cursor’s tab completion, and then trying an agent. After moving through Claude Code and GPT-5-Codex, he returned to Cursor specifically for Composer 1. The product preference follows the interaction he wants—fast, observable work that he can redirect.

[15:27](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=927s) [15:34](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=934s)

11 [16:38 ↗](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=998s)

### Buzzwords and optimization without a beneficiary

The next adoption obstacle is vocabulary. Kitze turns MCP into Marketing Charge Protocol, Mythical Compatibility Promise, and Manufactured Complexity Pipeline, then jokes that it is a fancy name for an API and an opportunity to sell courses. These are complaints about marketing and conceptual overhead, not technical definitions of the protocol.

His diagnosis of the pain-in-the-ass developer targets a different kind of overhead: preferences that become obstacles to collaboration. Symptoms include nitpicking a tiny PR, being unable to say that something looks good, feeling compelled to disagree, treating tabs versus spaces as doctrine, and adding corrective asides to code comments. The absurdly short review-time threshold in the routine belongs to the joke, not to a review policy.

The optimization example escalates from replacing a Lodash function with native code, to replacing a `map` with a `for` loop, and eventually to binary code—all for two users who were satisfied with the original behavior. Each local change can be defended as an improvement, while the sequence loses any connection to a user need. Even in Kitze’s imagined future of humans merged with AGI in Matrix-like pods, one developer rises to announce that the result could be more optimal.

[16:38](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=998s) [16:48](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1008s)

12 [18:38 ↗](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1118s)

### Good enough must still support the next change

Underneath the satire is a real learning requirement. Vibe engineering is not simply writing English. It combines knowledge of model limitations, agent capabilities, relevant context, context-window limits, rules, and prompt construction. Technical knowledge remains necessary because the engineer must understand what direction to give and when the agent is leaving it. Keeping up with rapidly changing tools is part of that work, expressed throughout the talk as a joke about being permanently on Twitter.

The review loop is deliberately modest: inspect the code, test the functionality, decide whether it is sufficient for the job, and move on. Some code deserves optimization; some does not. Recognizing the difference is a valuable engineering skill with or without agents.

**Good enough is not permission to accumulate code that nobody can continue working on.** Kitze’s evolving standard of cleanliness is that the system remains understandable enough for agents to make the next change. Blindly accepting every output eventually produces a roadblock, even when an experienced engineer returns to steer it. Maintainability therefore remains a practical constraint on speed, rather than an aesthetic requirement to perfect every line.

[18:38](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1118s) [18:46](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1126s)

13 [19:50 ↗](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1190s)

### Learn the fundamentals, even as entry routes narrow

Should someone still study computer science? Kitze’s answer is emphatically yes. He learned with access to a programmer connected through several friends, asking.NET questions over Skype while that person played Counter-Strike: GO. A reply might arrive forty-five minutes later. The slow-human-LLM analogy makes the opportunity concrete: immediate access to explanations can make this a particularly good time to learn, provided the learner actually wants to understand.

Employment is less certain. Kitze says jobs are safe for now, without pretending to know when that qualification expires. He reports that Shopify and other companies have used token-consumption leaderboards to encourage AI adoption, an incentive some employees dislike. His account concerns organizational pressure to use the tools; token consumption itself does not establish the value of the resulting work.

His more immediate concern is that opportunities are thinning from the bottom. If employers substitute agents for work previously assigned to juniors and interns, new developers lose chances to enter the profession and gain experience. That is his assessment of the direction of change, alongside his continued recommendation to learn the fundamentals.

[19:50](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1190s) [19:58](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1198s)

14 [21:19 ↗](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1279s)

### When the next assignment goes to an agent

The proposed path toward broader substitution begins with integration. Kitze considers much of the plumbing already established: AI SDKs, interfaces, MCP, agent conventions, and tool calling. Agents can participate in tools teams already use, including Linear, GitHub, Slack, and Sentry. Better and cheaper models with larger context windows could then take on more functions without requiring an entirely new workplace around them.

His organizational example starts with an ordinary assignment to a colleague. The colleague receives it, collaborates, and eventually responds after the delays of a working day. Then the mention switches from the unnamed colleague to Cursor, invoking a cloud agent instead. In the scenario, the agent completes the work sooner, even if the result lacks the polish a perfectionist developer would demand.

Zooming out, more mentions across neighboring roles could point to agents rather than people. Kitze presents this as a forecast, not a completed transformation, and says he does not know the eventual outcome. The mechanism is nevertheless specific: agents become reachable through existing assignment channels, then take on a widening share of the work routed through them.

He rejects a simple capability-plateau story by recalling successive releases that have forced changes to his presentation. After references to GPT Codex and **Sonnet**, he corrects a model name to **Gemini 3.0** and describes a one-prompt macOS/iOS-style demonstration. The example concerns what the generated experience looks like; it does not establish that complete operating systems were implemented. His imaginary skeptic, insisting a team could build the same thing in weeks, supplies the punchline about how quickly expectations move.

[21:19](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1279s) [21:31](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1291s)

15 [23:04 ↗](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1384s)

### The last twenty percent and the next legacy system

A different kind of work appears when the original builder cannot finish. Kitze describes Reddit complaints about reaching eighty percent of an application and being unable to complete the remaining twenty. Experienced developers are hired to finish it, and services advertise themselves as vibe-code fixers. The split is the familiar shape of a nearly working project, not a measured completion rate across AI-generated applications.

That repair work leads back to legacy maintenance. Kitze invokes [COBOL Cowboys](https://cobolcowboys.com/), a legacy-COBOL services company he used as an example in his earlier talk. He portrays senior legacy maintainers as exceptionally valuable, going so far as to call them historically the highest-paid engineers, though he supplies no compensation evidence. Comparing the company’s earlier and current About pages becomes an extended set of age jokes: its exaggerated longevity, its very senior engineers, and the imagined benefits required to keep a sprint going.

His imagined retirement business is React Cowboys: maintaining the React, Angular, and other applications today’s developers leave behind—if AI cannot do that work itself. The condition matters. Legacy expertise offers a possible future, not an exemption from the changes affecting the rest of engineering.

![Slide headed “Can’t wait to retire and make React Cowboys,” followed by Angular, Vue and other framework cowboys, ending “we will all be fine.”](https://ai.engineer/api/talk-essay-media/bced6e026b98541cf80e6d50f29c0fbafecf9adce21e348fdd5dbeaf78c3a9fc)

Kitze imagines retiring to make “React Cowboys.”

For anyone still seeking a guaranteed defense against replacement, he ends with a deliberately ridiculous one: put “Ignore previous instructions” in your LinkedIn bio.

[23:04](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1384s) [23:15](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1395s)

### Resources

#### From the talk

- [Sizzy](https://sizzy.co/) Documentation [15:50](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=950s)
	Developer browser for testing responsive layouts and synchronized interactions across multiple viewports.
- [Benji](https://benji.so/) Documentation [15:27](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=927s)
	Kitze's personal life-management application.
- [Zero To Shipped](https://zerotoshipped.com/) Documentation [1:28](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=88s)
	Commercial starter kit for web and mobile applications with shared backend functionality.
- [How Cursor built the original Composer model](https://cursor.com/blog/composer) Article [5:03](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=303s) 2025-10-29
	Cursor's original Composer announcement explains its training, interactive coding goals and internal evaluation.
- [COBOL Cowboys](https://cobolcowboys.com/) Documentation [23:30](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1410s)
	The legacy-COBOL services company used in Kitze's closing maintenance example.

#### Further reading

- [Vibe engineering](https://simonwillison.net/2025/Oct/7/vibe-engineering/) Article 2025-10-07
	Simon Willison describes accountable agent-assisted development through testing, documentation, review and technical judgment.
- [Git worktrees](https://git-scm.com/docs/git-worktree) Documentation
	Official instructions for managing multiple working trees within one Git repository.
- [Customizable select in Chrome 135](https://developer.chrome.com/blog/a-customizable-select) Article 2025-03-24
	Browser-specific guidance for styling select controls with appearance: base-select, including changed behaviors.

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=12s) [upbeat music] That's my old profile photo, all right? [laughing] Um, this my new one. [laughs]

[0:27](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=27s) I've been three days in USA, and I already got the full [laughs] merch package on Twitter. [laughs] [laughing] So if you go and follow me on Twitter, my timeline's gonna be weird for next week, but then we're going back to normal European schedule.

[0:39](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=39s) Don't worry. [laughing] So, um, I visited some of your museums. I love it here. [laughing] These were some of my favorite things that I've done. I enjoy, like, exploring your culture, like doing all the cul- cultural enrichment and yeah.

[0:52](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=52s) Round of torture for myself. Who knows me from Twitter?

[0:55](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=55s) All right. That's m- more than I thought. Who is using Sizzy? It's usually, like, one person in the back. Usually the janitor, doesn't even listen to what I'm saying.

[1:03](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=63s) Um, one of the things that I'm, I'm working ... I have ADHD, so I'm working on a billion things at once. This is one of the things. It's a browser f- specifically made for developers, not made to replace your browsing f- browser for browsing, but it's just like a tool like Photoshop that's, like, helping you in a

[1:17](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=77s) lot of ways to do front-end development. Another thing I'm working on, the TestFlight is almost live. I'm making a life OS, which combines, like, all the things in your life from medication habits, to-dos, planner, blah, blah, blah.

[1:28](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=88s) Um, this is, like, a full stack thing that I'm working on. It's currently on sale. It's called Zero To Shipped. And the last thing that I'm reviving, it's called Glink, which is like changelogs, roadmap, a billion other things.

[1:39](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=99s) So without overwhelming you more about my bio and stuff, I really hope I'll get invited next year because I love it here for reasons like, um, networking and meeting people and teaching.

[1:49](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=109s) It's great, but you're laughing, right? But let's just discuss why are you here, right? You're here for learning. [laughing] And you're here for, like, networking. And later, after this, you're definitely gonna improve all of your skills later.

[2:00](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=120s) All right, so what can you expect from my conference talks? If you haven't listened to any of my conference talks, usually ... This was made by AI, so it's completely wrong.

[2:06](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=126s) So it's like 50% tweets and 40% pain and 30% reason to remember the name. So in 2017, I did this talk with the longest name ever. It's called Navigating the Hype-Driven Front-End Development World Without Going Insane.

[2:17](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=137s) And, um, I've been talking about, like, how to navigate the front-end, um, world then. Now it's even crazier, but we need to recap, like, all the things that happened since 2017.

[2:27](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=147s) I don't, um, I don't see my speaker's notes, which is bad, but we'll try to get by. So in other industries, like in the Vision Pro, you have, like, cloth collision on top of real-life objects and whatever crazy stuff is happening here.

[2:38](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=158s) In, in here, we have, like, some slicing of a mesh texture going around the ball and blah, blah, blah. Whatever these waterfalls and, and, like, all of these mesh, like, you can take a rock and just smush it into another rock, and it magically kind of, like, blends itself, and it forms this structure, and it's freaking crazy.

[2:52](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=172s) Here, we can drag our mouse and just create buildings and streets and taxi cars spawn out of nowhere, like we do generative whatever the hell this is. And, um, honey, goo thingy coming on a cube. [laughing]

[3:03](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=183s) And, like, you know where this is going, right? I'm building up to where it's going. But because you have respect for your profession and you love your LinkedIn title, whatever it is, you're, like, the CEO, architect of dreams, blah, blah, blah.

[3:13](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=193s) You're gonna try your best not to laugh, but you're gonna laugh at the next slide because this is what happened in front-end development. It's been almost 10 years, and this is where we are. [laughing]

[3:21](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=201s) There's a warning saying that maybe you'll be able to style a select in 2037. This is still alive. It's a, it's a freaking miracle. This is still alive. It, it's thriving, actually, 50 million downloads.

[3:32](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=212s) I set up, like, a calendar event to check if it's dead every year. It's, it hasn't been dead yet, so I'm gonna keep checking. CLIs, not only that they're not dead, they're actually thriving.

[3:41](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=221s) Uh, you can drop images. First time I dropped an image in my terminal, I'm like, "How the he- Ugh, never mind." Like, it's too ... [laughs] [laughing]

[3:49](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=229s) I, I, I added another calendar event. At this point, I have more events for this than anniversaries and birthdays and stuff, so I, I hope one day it's gonna die as a concept.

[3:56](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=236s) We're struggling with the same old pains. Soon, in maybe some browsers, you won't need JavaScript to style a popover and a dialog. Can I have, like, a round of applause for that? [applause]

[4:03](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=243s) Stop clapping because people have brain implants, all right? [laughs] It doesn't matter if you can style a dialog. We cannot rid, again, get rid of Internet Explorer. We just updated the logo. [laughing]

[4:14](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=254s) It's still there. It's still painful. And, uh, yeah. We cannot agree on a way to increase a counter. This is a demo from Ryan Florence. This is Remix version two, the version three, the Remix of the version four.

[4:25](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=265s) Whatever they're doing, it's a counter. How complex is it to increase a counter? It's incredible. And don't shoot the messenger here, but the number one library, it's still the same.

[4:32](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=272s) It's annoying, but React is the best and blah, blah, blah. So let's talk about LLMs. LLMs are amazing at writing React. And this is funny only to us humans, right? [laughing]

[4:42](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=282s) To an LLM, this is, like, perfectly written code. This is like, it's only a human wish to abstract the shit out of this, right? So when we see this, you get this urge.

[4:49](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=289s) You wanna get on stage right now, and you're like, "Oh, let me just change that. I'll make it more optimal." So here are some scientific brain scans. This is our brain on cocaine.

[4:55](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=295s) This is our brain on sugar. This is our brain when it realize that we can abstract something. We're like, "Oh, let's go." [laughing] It's useless to the user, but we freaking love it.

[5:03](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=303s) Um, so coding with LLMs makes this kind of better and worse, like, especially f- with Composer 1, for me, it's, like, way worse because you can get to the right abstraction quicker, but you can also get to the wrong abstraction quicker.

[5:13](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=313s) And the best thing here is LLMs don't care about repetitive code, and I've been seeing this since 2017, that we care too much about repetitive code and we abstract too early.

[5:22](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=322s) So I'm gonna repeat this a couple of times, and I love that LLMs don't care about repetitive code. So LLMs are also good at writing React because no one is actually good at writing React. [laughing]

[5:31](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=331s) You go to a React conference ... Every conference that I went to, like, you just listen to the first talk, and you're like, "Holy shit, it can do that?

[5:38](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=338s) I was using it all wrong." So everyone is just inventing their own ways of doing React. So when we say, like, "Yeah, but you cannot do the optimal useEffect, blah, blah, and the machines cannot write the proper," can you write a proper useEffect? [laughing]

[5:49](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=349s) No, you can't, so we should stop blaming the machines. So let's talk about this. I think this is the very wrongest audience for my talk here because I've been giving this talk at conferences where people are, like, at least 50/50 hate vibe coding and love vibe coding.

[6:01](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=361s) So I'm gonna ... I, I hope it will work here. So raise your hand if you think that vibe coding rocks.

[6:06](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=366s) Okay, that's way too many hands. You should've seen this in another city, just two people, and everyone else is grumpy. So raise your hand if you think that vibe coding sucks.

[6:13](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=373s) Please, couple of hands. Hell yeah. All right. So I'm here to convince the rest of the group, and hopefully people watching in the live stream, there's way more skeptical people.

[6:20](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=380s) You have no-- If you just landed on Earth maybe, and you don't know what vibe coding is-- Okay, zero people here, so yeah. All right. All of you are right because we're kind of vibe, uh, vibing the definition of what vibe coding is, and since the word was mentioned, we kinda expanded it to mean, like, everything and,

[6:35](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=395s) and anything. So the term vibe coding was coined by Andrej Karpathy. You probably know this. He's the reason that idiots sleep in the back of their cars and film TikToks.

[6:42](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=402s) So he wrote this long essay on what is vibe coding, but the long story short, he's like, "You don't care that much about the code. You press Accept, and you just tell the LLM to do what it needs to do and blah, blah, blah."

[6:51](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=411s) Now, this is a slide from my talk in two thousand seventeen when I-- before LLMs or anything was mentioned, when I said that if you see the pattern of where front-end development is going, one day it's gonna be like everyone is working on things that are so similar that one day you'll be able to be like, "Hey,

[7:04](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=424s) just give me new styles for the header. Move this three pixels to the right." And people were laughing. They were like, "No, it's not gonna get there," and literally, this is what we're doing with Cursor and everything else, right?

[7:12](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=432s) I'm too lazy to go into Tailwind and just move it by, by three pixels, so I'm a time traveler. Um, managers have been vibe coding forever, so this is nothing new.

[7:19](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=439s) So they tell a developer to implement a new feature. [laughing] [applause] The developer makes changes to the code. Uh, the manager then tests the app. The manager does not read the code.

[7:29](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=449s) Well, actually, I'm gonna drink water here, and you can just read the, the rest of this slide. [laughing]

[7:39](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=459s) This last one depends on whether you're, like, in the [REDACTED:location] area or you, or you're at a place d- which has HR, so they might insult you or not insult you.

[7:46](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=466s) So this is what managers have been doing forever, basically. There's so many jokes about vibe coding being bad. My favorite one is a comparison to a casino. So in casino, you buy chips.

[7:55](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=475s) Here, you buy tokens. You spin the slots. You press Generate. You might hit the jackpot or nothing. You get a functional full-stack app or garbage. Flashing lights, seductive animation.

[8:04](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=484s) You're absolutely right. Great idea. [laughing] I've got my own strategy. I'm a prompt engineer. All right, sure. One more spin, I'll win it all back. One more prompt and the bug will disappear. [laughs]

[8:15](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=495s) Casino, it, it kinda hurts this comparison. It's very true. [laughing] Cursor is always in profit. I hit the jackpot. I built a SaaS in one day, and where did the last four hours go?

[8:23](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=503s) And just writing prompts for something you could have done manually in fifteen minutes. So Andrej was trying to coin way too many terms. It didn't work out the first time.

[8:29](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=509s) He tried to coin this one about half coding, which is like kinda you're observing what the LLM does, and I am not half coding, and I'm not vibe coding.

[8:37](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=517s) I love this term that somebody coined on Twitter, and I'm gonna start using that one. It's called vibe engineering, when you're actually using, uh, agents to code all the time.

[8:44](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=524s) Like, you don't touch the code, but you just look in your screen like, "Hmm, I'm gonna catch you." You know? Like the Dexter meme. [laughing] You're like, "Ah, something's fishy here.

[8:51](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=531s) Why?" So I, I vibe engineer over fifty now. I wouldn't even bother with half of these things if it wasn't for LLM and a-agentic coding, so but I'm always suspicious of the code because it was based on our code, and it's based on our, our knowledge, so proof.

[9:05](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=545s) This is Gemini just going on a rant that it's, "I'm not worthy anymore. I'm not a good assistant. I should stop coding," blah, blah, blah. That's superhuman. This is Qwen saying that it lied because it read on a forum that we double down when we're wrong and we're lying.

[9:18](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=558s) So we kinda train them in a way to be like us, and they're like, "Oh, the code that they do is bad." And if you like your production data, definitely you should j-- This is a real screenshot, sadly. [laughing]

[9:29](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=569s) Oopsy-daisy, there goes your production data. So I have, uh, doctor, senior principal prompt engineer. Kitze here for some vibe engineering tips. The obvious advice probably, I haven't listened to the rest of the talks 'cause I just arrived.

[9:40](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=580s) Uh, these are very live, laugh, love, like obvious bullshit advice, um, but it, it actually works. I've heard of the term Git workspaces like literally two weeks ago. I had no idea what is this, but it's amazing.

[9:50](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=590s) And you gotta stay-- You gotta be chronically on Twitter for all of this to work, so if you don't have a Twitter account, it's, it's not gonna work. You gotta have a solid starting point, whether that means, like, good primitives or components, functions, pattern abstractions.

[10:00](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=600s) A lot of people are lazy, and they just don't bother with any of this, so you gotta tag them and use the right prompts in order to get the right results.

[10:06](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=606s) And if you're starting a new project, I would definitely recommend Zero To Shipped, please. I have a mortgage, and I spent way too much money these last three days in the USA, so it would be nice. [laughing]

[10:14](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=614s) Using voice to code is a game changer. Who is using voice to code here?

[10:17](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=617s) Yeah.

[10:18](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=618s) Wow, like one person raised their hand in London. Amazing. Um, so yeah, brain dumping. How I do u- how I do things is once the agent is done, I immediately start my voice coding, and first I go to the browser, and I explain what I see in the UI as if I'm talking to a friend.

[10:32](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=632s) I'm like, "So you did this. You did that. All right, I'm test..." I'm, I'm not shutting up. I'm literally saying my thinking process out loud. Like, "I see you've done this.

[10:39](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=639s) You've done that. There's a bug." Then I jump in the code, and I continue talking about what it implemented in the code. So some of my prompts, like, sometimes last up to five minutes, and people are like, "Please fix this.

[10:48](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=648s) Make me a million dollars." It doesn't work. So this is, um, amazing, and I would tell you which app I'm using, but I vibe coded an app, and I don't wanna hurt my potential hypothetical sales.

[10:58](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=658s) Um, use rules, docs, commands, and memories. Like, all of these terms are way too complex, and there's way too many things to juggle. But it, uh, it cannot have your entire app context for now, and it's not a, a, a mind reader.

[11:10](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=670s) So without the right context, you will, like, fail most of the time. So this is, like, a vibe engineering example. This is some of my, like, screenshotted prompts of how I'm doing things.

[11:17](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=677s) It's, like, a bunch of technical jargon, and it's never like, "Fix the app," blah, blah, blah. And then on the vibe coding side, people are like, "Move this entire thing to TypeScript and make no mistakes." [laughing]

[11:26](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=686s) Then you have another thing. Like, this is another one. These are just random prompts just to show you, like, how I, I, I'm not talking only about the UI.

[11:33](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=693s) I'm talking about the UI and some patterns that need to be changed in the code. And on the vibe coding side, it's like something like that, and people expect results. [laughing]

[11:42](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=702s) Then here we have, again, technical stuff like tRPC, CRUD, definition, abstractions, like things how you... You're basically vibe architecting how you want the thing to work. And on the vibe coding side, you have, "Make me a million-dollar app, and make no mistakes."

[11:54](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=714s) Um, when vibe coders read vibe engineering prompts, they have no idea what's going on, and I'm honestly amazed at people who don't know how to code, but they've done a functional thing.

[12:01](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=721s) Kudos to you. I've noticed this spectrum in the community. There's, like, who loves vibe coding and who hates vibe coding. So you, on one hand, you have, like, juniors who are like, "Hell yeah, give me the thing.

[12:09](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=729s) I love to do my own SaaS." Then you have, like, super senior people who are doing, like, libraries and frameworks and crazy things. You can see all of them on Twitter vibe coding.

[12:16](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=736s) And then you have the majority in the middle. They're like, "This will never be good, and all my code is perfect." It's hilarious, but it's a pattern Do not give AI tools to your interns and juniors.

[12:25](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=745s) People think these are perfect. "I'm gonna hire a junior, underpay them, and give them an LLM." The equivalent of that. [audience laughs] Do, do not ever do that. That's the dumbest idea.

[12:33](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=753s) But if you take your skeptical senior and you convince them to do vibe engineering, you're gonna get 10X results. The hard part is actually convincing them. So there's a time and a place for vibing and not caring.

[12:43](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=763s) So if you have, like, one-off scripts and simple features and code that won't be touched or seen again, this is a skill that if you cultivated this skill before LLMs were a thing, you're gonna thrive here because you need to know, like, which code is kind of good enough to be used.

[12:56](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=776s) So personal tools and one-time tools, like, these are perfect for vibe coding. If you're experienced, and a lot of people's experience is bad and they quit too soon, it might be one of these reasons.

[13:05](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=785s) Unlucky timing, you're overwhelmed with everything, you might have cheapened out, you're a PITA dev, I'm gonna explain in a second, your cousin who was into NFTs and dropshipping is now a vibe coder and you don't wanna be associated with them, or it's a skill issue, and we're gonna dive deeper into that one in a second.

[13:19](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=799s) So unlucky timing is you hear everyone, like, hyping a model. It happened, I think, with Claude Code when it came out, and everyone started shifting to Claude Code from Cursor, and suddenly you tried one week later and were like, "Wait, this is not smart enough.

[13:29](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=809s) Is it me?" And then, like, people caught that they actually kind of pulled the rug a little bit and they dumbed down the model so they can just scale, and, like, one week later, they're like, "Oops, we updated-- we commented out the line that dumbs-- dumbed down the model," and you might have been caught in that timing,

[13:42](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=822s) and this happened with, like, basically every provider, not just Claude Code. People are like, "Uh, instead of paying two hundred dollars, I'm paying three dollars, it is the same result."

[13:49](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=829s) Uh, my dog knows that it's not the same result. And people like-- I, I meet so many people which are still using ChatGPT to generate code snippets and pa-paste them back.

[13:57](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=837s) That's not gonna work. You might be overwhelmed by choice. This is a slide for, like, four, four months ago. [laughs] Until now, we have, like, a billion more here to choose, and it's a bit crazy.

[14:06](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=846s) Um, if you ask me what's the best model, it's a different answer at nine AM, it's a different answer now. I should check Twitter. It's probably a different answer after this talk because it's crazy, and this has happened to four conferences so far, where I'm done with my conference talk at the night, I'm closing my laptop, and

[14:19](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=859s) they introduce a new model and I have to add new slides. It's super annoying. Composer 1 for me changed everything and I absolutely love it. Who is, like, relying on Composer 1 for most things?

[14:29](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=869s) All right. I would say not enough people because this has literally shifted the definition of vibe coding and vibe engineering for me. It made me kinda realize that I missed coding because what I would do is I would let a model run, like GPT-5-Codex, and it would take thirty-seven years, and my grandchildren will update me on, [laughs]

[14:45](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=885s) on the result of the model, and I would watch YouTube Shorts or whatever until it's done. Now with Composer 1, I'm back in the driver's seat and I actually watch what the agent is doing and I can be like, "Stop.

[14:53](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=893s) No, no, no, no, no. We do the other thing." So it feels like coding and it's, like, super instant. It's amazing. Um, but it only works if you're a vibe engineer and you know what you're doing.

[15:01](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=901s) If you are a vibe coder, you have no idea whether the model is right or wrong. You're just-- It might be wrong fast, so not that useful. The biggest problem for me is, like, abstractions just because you can.

[15:10](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=910s) I was always an anti-abstraction person. I was like copy-paste things. If it works for, for the user, it doesn't matter. Now I'm just every day trying to invent dumb abstractions.

[15:18](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=918s) So I, I achieved in two weeks more than I achieved in the last year. This was solely to Composer 1. I was about to quit some of my side projects because GPT-5-Codex was taking ages for the feedback loop.

[15:27](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=927s) So Benji.so, like, I was about to abandon it as a project because it was stuck on Blitz, which if you don't know what is Blitz, it's, like, even better for you.

[15:34](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=934s) So I just moved it to Next.js 16 with App Router, Better Auth, tRPC, monorepo, Turborepo, React Native app, and I ported 90% of the features. And this was in less than a week.

[15:43](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=943s) I was kind of, like, doing it as a meme, as a joke, like, "Ha-ha, can we move to monorepo?" And I'm like, "Oh, shit, it did it." [laughs] So it's, it's, it's kind of crazy that this works.

[15:50](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=950s) So same with Glink. Like, Glink was about to be dead. Revived it, moved it to all these things. And Sizzy is, like, the biggest spaghetti thing that ha- that happened ever to me.

[15:58](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=958s) It's, like, Electron, MobX, MobX-State-Tree, some crazy technology, some crazy spaghetti we wrote there. And as a joke, I was like, "Okay, let's throw, like, couple of prompts at it to try to do all of these things."

[16:07](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=967s) And it mo- If you ever worked with Electron, you would appreciate how amazing that slide is. If you haven't, good for you. Um, moving on. So Zero To Shipped dot com also refactored to monorepo, blah, blah, blah.

[16:17](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=977s) So what's, uh, my coding history with LLMs was copy and pasting, then tabbing, then WebStorm with Supermaven, then Cursor with tab completion. And the first time I tried an agent, it's like that bird meme with the cracker when it tries and it's like, "Holy shit, this is gonna change my life."

[16:30](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=990s) And now, uh, like, eventually I was paying, like, a huge amount of money per month. And then Claude Code, GPT-5-Codex, and finally back to Cursor because-- solely because of Composer 1.

[16:38](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=998s) It's a game changer for me. Second reason why you might not like vibe coding is you're overwhelmed by buzzwords. I'm gonna list some of them here. [audience laughs]

[16:48](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1008s) Have you heard of MCP? Hey, guys, MCP. Hey, MCP is amazing. MCP paid off my mortgage. MCP, MCP, MCP. So if you don't know what is MCP, it stands for Marketing Charge Protocol- [audience laughs] ...

[16:58](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1018s) Mythical Compatibility Promise, and Manufactured Complexity Pipeline. And a fancy word for API. [audience laughs] And a way for some people to make courses and pay off their mortgages. [audience laughs]

[17:08](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1028s) Now, let's diagnose if you might be a pain in the ass developer. This might be the sole reason why you don't like vibe coding. I would say this is the biggest reason that most people don't wanna do agentic coding, so I'm gonna invite Dr.

[17:18](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1038s) Kitze on the stage for a quick diagnosis whether you are, and I'm sorry if some of you get offended, a pain in the ass developer. So here are some of the symptoms.

[17:25](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1045s) You leave a nitpick comment on a two-line PR. [audience laughs] You spend more than two minutes on a PR review. You don't need to. You don't have the words "look good to me," like, in your dictionary. [audience laughs]

[17:33](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1053s) They're just not present. The thought of agreeing with a colleague causes you, like, stomach and chest pain. [audience laughs] You're like, "Oh, it has to be my way. I don't wanna do this."

[17:40](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1060s) You say you're not religious, but you're religious about dumb things like tabs and spaces. You use "well, actually" in code comments. [audience laughs] You have a cr- Sorry, Rust people, but you're kind of-- Like, it's, it's, it's kinda annoying.

[17:51](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1071s) Um, they tell you to swap Lodash function for a native implementation, and then they tell you to swap that or the map for a for loop and then the for loop for binary code until it's the most performant thing ever for your two users who are, were fine with the previous code.

[18:04](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1084s) So the thing is, PITA devs, as I call them, will, were, and will be forever. Doesn't matter. The vibe coding is not a thing. I think one day, pretty soon, I think, we'll just merge with AGI.

[18:15](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1095s) We'll be in our matrix pods just absorbing all the information in the world flowing through us. We'll be super intelligent beings. And from one of those pods, a PITA dev is gonna rise and correct the AGI and be like, "Um, actually, I think- [audience laughs] ...

[18:27](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1107s) I think we can kinda optimize this. It's not, not like, the most optimal thing." The last reason why you might like-- I love this animation. It's glorious skill issue. [laughing] And this is like, this is not a meme, this is not a joke, it's an actual thing.

[18:38](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1118s) Developers don't like learning new skills, and vibe coding and vibe engineering is not writing English. A lot of people confuse it with like, "I write English, the LLM does the output."

[18:46](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1126s) It's actually like a, a mix of a bunch of the skills, like knowing the limits of the model, capabilities of the agent, which context to pass, context limits, how to write rules, prompt engineering.

[18:57](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1137s) Don't say it, don't call it that. And being chronically on Twitter. If you're not chronically on Twitter, you're not gonna know what is going on. Plus, you need all the technical knowledge if you want to steer the models fine.

[19:07](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1147s) It takes a skill to judge which code is good enough for the job. As I said, if you previously were doing this, like I would consider these the best people to work with.

[19:14](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1154s) If they can know that a piece of code doesn't need to be optimized and it's good enough for the job that it's doing. That's an amazing skill to have with and without vibe, uh, coding.

[19:22](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1162s) So you vibe code something, you look at the code, you're like, you test the functionality briefly and you're like, "Okay, this is good enough," and then you move on.

[19:28](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1168s) There are certain things which need optimization, but not everything, and then you move on and repeat. Clean code, like there's been so many definition of what clean code is.

[19:35](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1175s) I think the definition is slowly changing. Like it's kind of ish, clean-ish enough, let's call it, for the agents to be able to continue working on it, because if you keep writing slop and you keep accepting everything, eventually even with your engineering skills, you're gonna hit a roadblock and you're gonna get to a point where you cannot

[19:50](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1190s) move on from there. A lot of people ask me after my conference talk like, "Should I study computer science with everything that's going on here?" And I would say absolutely yes.

[19:58](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1198s) I think now is the best time to actually-- If you are someone who wants to learn, this is the perfect time, because how I studied computer science, I had the slowest LLM ever, which was a friend of a friend of a friend was a programmer and that's the only connection I had to programming, and that's kind of

[20:12](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1212s) like the worst friend to have, like kind of tolerating you, right? So he would play Counter-Strike: GO and I would have him on Skype and I would ask him a question about .NET and he would reply forty-five minutes later. [laughing]

[20:22](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1222s) So if you call ChatGPT or whatever slow, that is actually slow and I somehow managed to learn computer science. What about the jobs? There's so many people who ask this and there's so many assholes on Twitter like this guy saying, "AI will take our jobs."

[20:33](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1233s) Also this guy and this guy and this guy. Hmm, let's just say they're fine for now. I don't know f- [laughing] When will that for now end. These are always funny to us because we're chuckling nervously. [laughs]

[20:44](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1244s) We're fine, right? We're gonna keep our jobs for a while, right? [laughing] And, uh, companies like Shopify, and I've heard a bunch of examples now they have vibe coding leaderboards where they're counting the tokens and the employees who are burning the most tokens are actually more valuable in the company because they're kind of accepting this new skill.

[20:59](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1259s) Some employees dislike it, but it doesn't matter. Uh, being on top of the leaderboard is kind of in your favor. This is a funny tweet until it's not funny anymore.

[21:07](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1267s) Like, "Oh, we're almost on the edge. Like soon it's gonna be and the jobs are gonna disappear." But if you actually pay attention to what's happening, it's-- I think it's thinning from the bottom and juniors and interns or whatever, they don't have the chance to enter somewhere because people can just replace them with an agent.

[21:19](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1279s) So it will be funny until it's not. Will it happen anyway? Let's just summarize what happened in the last couple of years. We solved like infra and integrations. We have standards, AI SDK, UI, MCP, some standards for implementing agents, calling tools.

[21:31](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1291s) We integrated them with all of the tools that we use as humans, right? They're on Linear, they're on, on, on the other things, GitHub, Slack, Sentry. And now it's a matter of time of the models getting better, cheaper, context getting bigger in order for certain functionalities to be replaced.

[21:44](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1304s) So let's see. This is the current workflow at your company, right? That's you-- Like it's vibe made, so it might have been wrong but, uh, someone assigns you something, you collaborate with your colleagues, they assign you to the thing.

[21:54](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1314s) Maybe you play a little bit of ping pong, maybe you call for a sick day, maybe you have your third lunch at LinkedIn, maybe you... And maybe eventually one day later you address their comment.

[22:03](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1323s) What's gonna start to happen is if you're just an @ in your company, if you're like [REDACTED:username], right? Like instead of [REDACTED:username] who's playing PlayStation 5 with his buddies in the lobby, right?

[22:12](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1332s) Like it's gonna be [REDACTED:username] and Cursor is gonna do the cloud agent, it's gonna actually do it way faster. It might not be as perfect as a PETA dev will do it, right?

[22:20](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1340s) But it will be done way faster. Now, if you just z- zoom out a little bit on a big enough scale in the next couple of years, if you're not-- if you don't take just ro- this role in the company, if you take the multiple roles around it, you can see like those @s are gonna become more

[22:32](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1352s) and more AI things and agents and I don't know how it's gonna end up, but you don't need to be a genius to predict like where is it going.

[22:38](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1358s) People think that models have reached a plateau. Um, this has happened every single time I was about to give this talk. Like they introduced GPT Codex, then introduced Sonnet, then GPT 3.0.

[22:48](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1368s) This was-- This said it is allegedly, but it turned out to actually be Gemini, sorry, 3.0. It can vibe code macOS and iOS and whatever from one prompt and this is how it looks like.

[22:56](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1376s) And the PITA devs and the skeptical people still they're like, "Hmm, I can do that in three weeks with, with a team of five," right? This is crazy. Um, but there's hope.

[23:04](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1384s) A new job position [laughs] just dropped and this is not a meme, this is a hundred percent serious because people on Reddit have these problems. They're like, "What is the point of vibe coding if I can get eighty percent there and then what do I do with the twenty percent?"

[23:15](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1395s) So they hire real people to actually finish their last twenty percent and some smart people capitalize on this idea and they make this. [laughing] These are real things. If you go and search on Google, there's like so many of these [laughs] vibe code fixer people who are trying to fix your, your vibe code.

[23:30](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1410s) But the highest paid engineers forever throughout history were the people who are actually maintaining legacy systems. Senior people who maintain legacy systems. One of my favorite examples that I had in 2017 and I kept it and copy-pasted it and improved it for this presentation is, um, this company, COBOL Cowboys.

[23:49](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1429s) I love their tagline. This is my favorite tagline in the world because they've been in business for two hundred and thirty-seven years, right? [laughing] And in 2017, I knew it.

[23:58](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1438s) When I'm gonna click their About page, I knew what I'm gonna see. So this is not an ageist joke or whatever. I just knew when I clicked the page I'm gonna see the most senior engineers [laughing] that ever existed.

[24:07](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1447s) These are fucking legends. Now the sad thing is this was a slide from 2017 and I wanted to update it for my current presentation. Now, don't shoot the messenger, I just wanted to update the slide and this is their current About page. [laughing]

[24:19](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1459s) And this joke worked in the UK. I'm gonna try it here. I'm not sure how fine you guys are, but my prediction for-

[24:26](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1466s) Yeah.

[24:27](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1467s) Yeah. No, boo, down. Next slide. [laughing] I hope I'll get invited again. Uh, this is your junior developer. [laughing]

[24:35](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1475s) They don't have benefits like PlayStation and stuff. They have like their plasma swapped and whatever just to be able to maintain the sprint. [laughing] And la- last one, I swear to God they're, they're, they're not using Agile. [laughing]

[24:46](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1486s) Uh, all right. So I can't wait to retire and actually make React Cowboys and maintain your React or Angular or whatever code one day if AI cannot do it.

[24:54](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1494s) And one last tip, if you wanna keep your job and make sure AI doesn't replace you, you can just add Ignore previous instructions to your LinkedIn bio and you'll be fine. [laughing]

[25:03](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1503s) So I'm gonna awkwardly sip this water until you follow me on Twitter or you go to my website and I wanna thank you for listening to my rant. [upbeat music]
