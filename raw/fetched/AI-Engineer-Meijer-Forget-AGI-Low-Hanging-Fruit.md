---
title: "Forget AGI. You're Surrounded by Low-Hanging Fruit — Lucas Meijer"
description: Lucas Meijer 展示如何用有順序的決策、可重現的審查意見與直接可操作的畫面減少驗收負擔
created: 2026-12-17
updated: 2026-12-17
source: https://ai.engineer/talks/-ZQHi-OiED0-forget-agi-youre-surrounded-by-low-hanging
published: 2026-12-12
tags:
  - coding-agent
  - testing
---

> [影片](https://www.youtube.com/watch?v=-ZQHi-OiED0)，上架日以台灣時間計。AI Engineer 官方閱讀頁由 defuddle 轉存，導言從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-7e26aace03d0ed1938f6&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

A coding agent can produce more work than its operator has the energy to review. Lucas Meijer shows how to spend less of that energy reading rejected plans, investigating imaginary bugs and navigating to the screen where something changed.

![](https://i.ytimg.com/vi/-ZQHi-OiED0/hqdefault.jpg)

## Slide chapters

41 slide and demo groups · Timestamps are approximate.

![The word “Slopocalypse” appears alone in large cream lettering on a dark background.](https://assets.ai.engineer/sites/aiecode2025/sha256/37bd9bc47ae9230dbfcddc77b3fcab0a353bcc358c10f6c1737b75fcb1d41038.webp)

Slopocalypse — the buildup of agent-generated code 1:07 Meijer calls it the Slopocalypse. Each agent-written change seems worth merging, but once the whole team starts using agents, the codebase gets messy and the pull requests pile up.

![Six instructions ask the agent to review its entire work, apply missed simplifications, reuse shared code, remove dead code, find remnants of previous attempts and correct shortcuts.](https://assets.ai.engineer/sites/aiecode2025/sha256/45716e25c90f845262e5a1c673ab7330d5964e556b65a73baa59c9304de9cb94.webp)

The /simplify follow-up prompt for reviewing agent-written code 3:02 After every implementation task, Meijer gives the agent the same /simplify prompt. It asks the agent to revisit the entire change, share reusable code, remove dead ends from earlier attempts and fix shortcuts it took along the way.

![A green +28 on the left and a red −3 on the right indicate 28 lines added and 3 lines removed.](https://assets.ai.engineer/sites/aiecode2025/sha256/9862c2332440e7f17943cbb213be7fa9cbd410f9fc15a17599a801d4c7fc5ed2.webp)

Checking code change size with diff statistics 3:33 The diff shows 28 lines added in green and 3 removed in red. Meijer looks closer when the counts exceed what he expected. He checks tests separately because 800 new test lines might be reasonable even when 800 implementation lines would be excessive for a simple task.

![A post asks whether another agent should prove or refute each review finding and whether reviews should repeat until no comments remain.](https://assets.ai.engineer/sites/aiecode2025/sha256/e40c43bd20d44fb4fd95eed6d3485c8287105c28ab55557ce5c9ea26253f6a9b.webp)

How should coding agents verify review findings? 4:15 Meijer asked whether a second agent should verify each finding and whether reviews should repeat until no comments remain. Replies ranged from manual reviews to teams of subagents, with no clear favorite.

![Three bullets question adversarial review, recommend starting with an empty context and require proof that a user can encounter the reported problem.](https://assets.ai.engineer/sites/aiecode2025/sha256/acb78a81e072da01dbeecda724ad9e330d16b643d10e8b790be5cb57892b20bc.webp)

Code review with fresh context and proof of user impact 6:03 Meijer starts each review with fresh context so the agent can question earlier decisions. To weed out far-fetched bugs, he asks for proof that a user can trigger each reported problem. An integration test can supply that proof.

![Large centered text reads “Steal good ideas but make them your own.”](https://assets.ai.engineer/sites/aiecode2025/sha256/d9a7a9c3f611c7597a4683870cc85d03010f86aff4b5f6e13e2a4c563a8d1fec.webp)

Adapting other developers’ ideas to your own workflow 7:22 Meijer suggests adapting other developers’ advice to what you ship. For a library author, the code itself is the product. An app developer can rewrite the code without changing what the application does.

![The create-workspace dialog has MathTutor selected and an empty field for agent instructions. The model selector shows Opus 5.5 with medium effort.](https://assets.ai.engineer/sites/aiecode2025/sha256/5651e4715a4d7a677903922942463e19c79e31073a95608f98cd48f4178e0b8f.webp)

Creating a MathTutor workspace in AgentsInTheCloud 8:56 Meijer opens the workspace dialog with MathTutor selected and the instruction field still empty. He explains the task he’s about to give the agent: turn a lesson’s red parabola into a rainbow.

![The workspace dialog has pi-mono selected. A partially typed prompt asks the agent to change the settings in the Pi coding agent source code.](https://assets.ai.engineer/sites/aiecode2025/sha256/6957b78d69dd401c63b0c93ddb519659f12e41b8a16243fa3a8cd0cb3bb42731.webp)

Prompting a coding agent to change Pi’s settings 9:19 With pi-mono selected, Meijer starts typing a request to change the Pi coding agent’s settings screen. He says he wants an animated rainbow effect and will come back later to check the result.

![Under the heading “Aligning,” a developer with a lightbulb thought bubble points toward a coding machine. An emphasized arrow leads into the machine, and a second arrow carries a code document toward a person evaluating it.](https://assets.ai.engineer/sites/aiecode2025/sha256/89276fd0ca49be001c11e525560165d2f7b80ae95fddee955e402e6e5f98ae2a.webp)

Aligning a coding agent with a developer’s idea 9:46 The highlighted arrow runs from a developer with an idea to the coding agent. Meijer calls the work of explaining what you want aligning. The arrow on the right shows the other half of the process, evaluating the code the agent produces.

![A person with a lightbulb thought bubble points toward a coding machine. A second arrow carries a code document toward a person examining the output.](https://assets.ai.engineer/sites/aiecode2025/sha256/b110ada759ec817be4d390930da13854086b42776ee0aadfac472024a1f32283.webp)

Coding agent workflow from idea to evaluation 10:18 Meijer splits working with a coding agent into two jobs. On the left, alignment means explaining the idea to the agent. On the right, evaluation means checking the code it produces. He starts with alignment.

![The agent responds to a request to merge Files and Changes by comparing file navigation, diff review, overlapping editing features and mobile placement. A heading introduces the first round of questions.](https://assets.ai.engineer/sites/aiecode2025/sha256/3b10ce1880020f92c819e4680c3ea61c62c64d3b46f1b5fe18e45ff57a95569d.webp)

Grill-me analysis before merging Files and Changes 11:22 Before asking how to merge Files and Changes, the agent checks both packages. Changes already displays unchanged text and media, but editing is limited to text files in the working tree. Meijer says he almost always took the recommended answer.

![The large lowercase name lplan appears above an underlined link to the lucas-skills GitHub repository.](https://assets.ai.engineer/sites/aiecode2025/sha256/7e28511c26713257620af62290d1e0f2527a1d7f76ba100b95d5d244ee48d19e.webp)

LPlan skill for decision-first planning 12:04 Meijer introduces LPlan, his adaptation of Matt Pocock’s grill-me skill. The L stands for Lucas. He chose a distinctive name so he could tell when the agent was using his own planning skill.

![Three numbered recommendations propose adding a Changes section above the file tree, naming the combined view Files and retaining multiple Files views. The first recommendation is highlighted, with collapsed questions beneath the first two decisions.](https://assets.ai.engineer/sites/aiecode2025/sha256/a354a99726ac5335086ad01f0f88995007d8bd0f88cb5e199d885b68bc501fa3.webp)

LPlan proposal to combine Files and Changes in one view 12:58 LPlan leads with its biggest decision. Put Changes above the file tree in a combined Files view, then decide what to call it and whether to keep multiple views. Each recommendation has a fold-out for readers who want to see the reasoning and alternatives.

![The highlighted third proposal gives each Files view its own selection and history while sharing comparisons and review comments. The pointer rests on the question about using a single view. The fourth proposal explains how the Changes list opens a review and the file tree opens the editor.](https://assets.ai.engineer/sites/aiecode2025/sha256/12c08d0a3ebef8faf0cb49c7dbe040a80767d57adbf40e73d29a27d30693c6a8.webp)

LPlan decisions on multiple Files views and changed-file navigation 13:31 Meijer pauses at decision 3 and points to the fold-out asking why a single view won’t do. The proposal gives each Files view its own selection and history while sharing the comparison and review comments across the workspace.

![Numbered proposals explain how selecting a changed file opens its review, while selecting it in the file tree opens an autosaving editor. The review retains explicit editing and saving.](https://assets.ai.engineer/sites/aiecode2025/sha256/adb9eeb977738934681df3a8ea1d6e0ac16f8483bcdbf80df876d4743c7b5ec0.webp)

AgentsInTheCloud plan for integrating file editing and change review 14:59 The plan would open the same file in review from Changes or in an autosaving editor from the tree. Meijer explains that replying 3B selects per-view comparisons, accepts decisions 1 and 2, and leaves these later editing decisions open for the next round.

![Large text reminds the presenter to look at the questions, with a prominent QR code centered beneath the reminder.](https://assets.ai.engineer/sites/aiecode2025/sha256/a6f4c211d805d408480831d944c787dc88e303517607cb720c0d4f0045f82f6d.webp)

Audience questions and QR code 15:38 A reminder to Lucas Meijer to check the audience questions doubles as an invitation to submit one via the QR code. With few questions coming in, he also invites people to call them out.

![An embedded math lesson screenshot shows a multicolored curve alongside a blue curve on coordinate axes, with a parameter slider below. The agent reports a gradient stroke 6 pixels wide.](https://assets.ai.engineer/sites/aiecode2025/sha256/3a571155f9394222eafe2308576e6b68b9c9a56c1109678d11e4357155d3d384.webp)

AgentsInTheCloud preview of a rainbow gradient on a math graph 16:46 The agent’s screenshot shows the formerly red curve in a 6px rainbow gradient alongside the blue curve. It reports opening the inline browser at step 7 of the relevant lesson so Meijer can evaluate the change without replaying the lesson.

![The agent describes a looping 42-step color sequence beside a terminal preview where settings labels, values, help text and borders change color across the screen.](https://assets.ai.engineer/sites/aiecode2025/sha256/82699dd43697f5f82031c4595a0b9fb11bfb99520a5f2c9617dbdfd7e68f0919.webp)

Pi coding agent’s animated rainbow settings preview 17:59 The agent launches the rebuilt Pi in a terminal and opens /settings for Meijer to inspect. It reports shifting a looping 42-step rainbow across the rows, creating moving diagonal stripes while preserving the text and layout.

![A player stands in the aisle between two long rows of chessboards, leaning toward one board while opponents sit along the outer edges of the tables.](https://assets.ai.engineer/sites/aiecode2025/sha256/42a3f6cfc4671d31c5c00960badb2f9a22695980a547fe2dfcb07345d28fd304.webp)

Simultaneous chess exhibition across two rows of boards 21:20 One player moves between two rows of chessboards. In Meijer’s version, each opponent waits for him to arrive before moving. He wants agents to do their own evaluation so the person overseeing several tasks can work at their own pace.

![A cartoon labeled 1 shows an angry person throwing a machine marked with a code symbol off a rooftop, with sheets of paper falling away.](https://assets.ai.engineer/sites/aiecode2025/sha256/16f4bab7dde773368fb0b269267e31898488bba0962a10e1cec822b40a82f873.webp)

Option 1 after evaluating agent work — discard the result 22:24 An angry figure throws a code-printing machine off a roof. Meijer’s first option after reviewing an agent’s work is to scrap the result when you realize you asked for the wrong thing or the idea itself won’t work.

![The agent runs a command to open settings in a terminal session. The adjacent terminal displays multicolored settings and their current values, with Auto-compact selected.](https://assets.ai.engineer/sites/aiecode2025/sha256/e419779bfabde93549db6bb9b1bb66d3558b7a1f38f6c54dad61ca7ac1144dcd.webp)

The agent sends /settings to a live Pi session. The adjacent terminal shows the rainbow menu with Auto-compact selected. Meijer recalls how inconsistent padding, tooltips and animations led him to build a shared catalog of UI components.

![A component navigation list sits beside examples of an expandable list, a horizontally scrolling row and a tab strip with Busy and Attention controls. The toolbar selects the Nord theme, fluid width and left-to-right direction.](https://assets.ai.engineer/sites/aiecode2025/sha256/49f62973703eb9c54b3452d014716085be7327e190795b28a473b8ee47dd7916.webp)

AgentsInTheCloud Design Catalogue for Scrollbars and Tab Strips 24:35 The catalogue lets Meijer expand a list, scroll a wide row sideways and mark a tab as busy or needing attention. He checks the components in one place to make sure they work well on mobile and desktop.

![Indented subagent and activity rows use vertical guides to show their hierarchy. Below them, a plus badge distinguishes the New workspace row from the cloud icon beside Existing workspace.](https://assets.ai.engineer/sites/aiecode2025/sha256/118b64e8cbe8a1beaca55534c434d9dce7d9bd4241a9819503014e41aa824fe0.webp)

Nested Disclosures and Workspace Creation Badges in the Design Catalogue 25:08 Vertical guides show which subagents and actions belong to each expanded row. A plus badge distinguishes creating a workspace from opening an existing one. Meijer requires his agent to use components from this catalogue.

![Dotted arrows from ten Linux machines converge on a single Mac mini connected to a monitor displaying an iPhone Simulator window.](https://assets.ai.engineer/sites/aiecode2025/sha256/eedc0906ac1524ab85a650110cb6f26ddad3c68a72be7ce9f766410306d615cd.webp)

Meijer’s cloud agents run on Linux, where he can’t test iOS directly. The diagram shows ten Linux machines sharing one Mac mini running the iPhone Simulator so the agents can check how web apps work on an iPhone.

![The browser preview compares smaller Regular buttons with larger Popular buttons. Circular indicators illustrate initial, indeterminate, 0%, 50% and 100% progress states beside the agent’s catalogue notes.](https://assets.ai.engineer/sites/aiecode2025/sha256/a5f580fe5f0bd03665743563532fbfca462b18091c100e6baf0f22fa4e8faff3.webp)

The catalogue shows the same five progress states on smaller Regular and larger Popular buttons. The agent explains that Popular sizing kicks in on narrow windows or touch devices. Narrowing the example alone won’t trigger it.

![A desktop agent reports that the simulator has restarted and connected. The adjacent browser pane shows the application inside a simulated iPhone, with a live status indicator and simulator controls beneath the device.](https://assets.ai.engineer/sites/aiecode2025/sha256/52bc84b989f5aeb5257c5a0e8783214fe7125feeac651544ec187c236bb27e9f.webp)

Streaming a Remote iPhone Simulator into AgentsInTheCloud with serve-sim 27:38 The browser shows a live iPhone simulator running on a Mac mini in Amsterdam. Meijer gives the agent access so it can test how the app’s layout responds when the iOS keyboard slides up from the bottom.

![A person relaxing under a beach umbrella gives a thumbs-up beside a machine producing code and a document marked with a check.](https://assets.ai.engineer/sites/aiecode2025/sha256/1bf532ddfbe36fef446e94c40dc868151da44db1cf72c158df19c0bbd7004b62.webp)

Option 4: Accept the agent’s changes 31:11 A beachgoer gives a thumbs-up beside a machine printing code and a checked document. After evaluating the agent’s work, Meijer usually pushes accepted changes straight to main. Other projects may require a pull request and further review.

![The browser previews a rainbow-colored solution curve alongside blue functions. Beneath the agent’s report, a highlighted prompt requests a commit, landing, rebasing if needed and workspace deletion.](https://assets.ai.engineer/sites/aiecode2025/sha256/7afd551a387a7545f030b27ea1d6b8da5d57a4502a1680442d554a1239721e8b.webp)

AgentsInTheCloud’s /land prompt for committing changes and removing the workspace 31:35 With the rainbow curve visible in the browser, Meijer loads a saved prompt to commit and land the change, rebase if needed and delete the workspace. He says he can move on once he hits Enter. The change should reach main or the workspace should come back with a problem.

![A large reminder to check audience questions appears above a centered QR code on a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/0427e2df51b0faa798965a3349a4bca3bde873673c0297e695a34eed70dc4c78.webp)

Audience questions via Slido 33:07 A reminder to check audience questions appears above a QR code. Asked when to invest in browser or iOS testing, Meijer points to a recurring bug as his cue, like the iOS keyboard repeatedly covering the Send button.

![A matrix lists orchestrators in rows and core and bonus features in columns. Conductor has green marks across all ten core features. Lower rows contain more yellow partial-support and red unsupported marks.](https://assets.ai.engineer/sites/aiecode2025/sha256/bf9eb20ec6f0d172b25c4715b515973ba7b3b35cda61f529c5ea39901c9da51a.webp)

Conductor and alternative AI coding agent orchestrators compared by feature support 35:38 A matrix lists orchestrators in rows and core and bonus features in columns. Conductor has green marks across all ten core features. Lower rows contain more yellow partial-support and red unsupported marks.

![A single large bullet on a black slide reads “Free & MIT license.”](https://assets.ai.engineer/sites/aiecode2025/sha256/612873a91f8c53ebca51c10fe0492a1248355e287a41a71cd62473e85039d9d8.webp)

AgentsInTheCloud is free and MIT-licensed 36:50 Lucas Meijer built AgentsInTheCloud for himself and released it for free under the MIT license. Despite the name, the agents run on your own machine, which Meijer says saves him another dependency.

![The WebGL workspace has an agent pane on the left and a terminal on the right. After npm run dev, the terminal reports that the development server is listening on local port 3000.](https://assets.ai.engineer/sites/aiecode2025/sha256/7afb056a4acaddaae4bc0b4febfd03b0712d4e7aaa67ef242023ddb9dd4e8466.webp)

Starting a WebGL development server in an AgentsInTheCloud workspace 39:42 Meijer runs npm run dev in the webgl-demo terminal. The server starts on port 3000 inside the workspace. He explains that opening the same port in the workspace’s own browser lets him preview the app.

![VS Code displays the Violet Quiet scene configuration beside the agent panel, with settings for sky and water colors, aurora brightness, ripples and camera movement.](https://assets.ai.engineer/sites/aiecode2025/sha256/5af2c139ba60978884d34e0dd1c411ec87605b3ff0278ad5203b2b68909c8478.webp)

Editing WebGL scene settings in AgentsInTheCloud 40:07 Meijer opens scene.js in VS Code beside the agent pane. The Violet Quiet scene defines the sky and lake colors, aurora brightness, ripples and camera drift. He explains that the agent works on the same files in the same workspace.

![The agent panel shows a request to make the mountains more rugged and a working indicator. The adjacent browser displays a dark mountain silhouette beneath a violet sky reflected in water.](https://assets.ai.engineer/sites/aiecode2025/sha256/f35aae3e45ef001ffa08e08739ad06a2a5e3f7a2e1e7523123ff3759331aea8a.webp)

Requesting more rugged mountains in a live WebGL workspace 40:35 Meijer asks the agent to make the mountains more rugged while the live WebGL preview shows a low ridge above violet water. The agent is still working. Switching workspaces brings up the corresponding agent, terminal and browser together.

![A workspace creation dialog identifies pi-mono as the source repository and contains a draft request to adjust the model catalogue interface, with agent and model controls below.](https://assets.ai.engineer/sites/aiecode2025/sha256/25fd506273b78bb9e109341f1f3be3412183d28214c47c4f4b09c2603e0b31d6.webp)

Creating a parallel workspace for a model catalogue UI change 41:14 Meijer drafts a model catalogue UI change for pi-mono. He explains that sending the prompt creates a workspace and starts an agent in the background, leaving him in the workspace where he was already focused.

![The prompt asks an agent to install the app using website instructions and use it as a normal user without inspecting source code. The highlighted final instruction requests a narrated video explaining each problem.](https://assets.ai.engineer/sites/aiecode2025/sha256/5bb3fd4cc1749c84da998f93193aaa36dfd6154f50d959729a8e9ee21e21500b.webp)

End-user testing without source access and narrated bug reports 43:17 Meijer asks an agent to install the app using the website’s instructions and test it without reading the source code. The enlarged final instruction calls for a narrated video of anything confusing, even if it isn’t a bug.

![Arrows connect a testing machine to a person who directs a second machine. A document marked with a code symbol then travels from the second machine to a person reviewing the output.](https://assets.ai.engineer/sites/aiecode2025/sha256/266c9f3deb18bbe667f752c10e0308ce3161106e3e9ebb708fbe967a6026c4c0.webp)

Human review between testing and coding agents 44:03 A testing agent finds problems, Meijer decides which ones to pass to a coding agent, then he reviews the resulting code. He keeps that first review because the findings are manageable in volume and vary in quality.

![The order contains one latte totaling €3.50. A caption explains that the customer wants two and will press the plus button.](https://assets.ai.engineer/sites/aiecode2025/sha256/92bdc8f3deee17100f46ec9e49d59bfea5d7183e84a31925c9057f3a2abe982f.webp)

Bean There ordering demo begins with one latte 44:54 The tester adds one €3.50 latte to the order. To get a second latte, the tester presses plus beside the quantity. The caption highlights the words as the narration walks through the action.

![The latte quantity has risen from 1 to 111 and the total from €3.50 to €388.50. The caption explains that each press of plus appends a 1 instead of increasing the quantity by one.](https://assets.ai.engineer/sites/aiecode2025/sha256/651b6e71c8bb4b02d4f884efc67ab165f01335bc1fdbea880c91add3633693a7.webp)

Bean There quantity bug appends a digit on each increment 45:28 Each press of plus appends the digit 1 to the latte quantity. The order now shows 111 lattes for €388.50. Meijer says seeing the caption highlight words in sync with the mouse makes the bug easier to follow.

![The before video places a code editor beside a list of document lines with rendered heights of 20 pixels. A caption instructs the viewer to press Enter three times at the start of line 170. The after-video heading appears below.](https://assets.ai.engineer/sites/aiecode2025/sha256/6e568b574d7cd6cd99fdd2f3e6766577eb4a20e32ded987f362a687370e460d4.webp)

Pierre diff renderer demo tests blank rows after pressing Enter 46:28 Meijer uses before-and-after videos to document a bug in Pierre’s diff renderer. The first video pairs the editor with each row’s rendered height, initially 20px, and asks the viewer to press Enter three times at the start of line 170.

![Large cream text on a black slide reads “random stuff we probably will not get to.” The presenter appears in a smaller panel at lower left.](https://assets.ai.engineer/sites/aiecode2025/sha256/820346a37367ef964de89dce34d5d046f539aa7751a63246bdb0fa7dd224ba9a.webp)

Random stuff we probably will not get to 47:09 This divider flags extra material Meijer may skip. He turns to audience questions about verifying an agent’s work and how junior engineers can keep learning while shipping with AI.

At a glance

### Ideas worth remembering

- Separate production and test diff statistics so a surprising amount of implementation work is easy to spot. Adding 800 lines of tests and adding 800 lines of production code for a simple request warrant different levels of scrutiny.
- Require an automated reviewer to demonstrate how a user can reach each reported failure. An integration test or Playwright script can filter out speculative fixes, at the cost of more review time and tokens.
- Order planning decisions by dependency and distinguish unread proposals from accepted ones. In LPlan, `3B` approves decisions 1 and 2, substitutes alternative B for decision 3 and leaves everything after it open.
- Ask the implementing agent to leave the running application at the state a reviewer needs to judge. That can mean advancing to a particular step in a lesson or sending keystrokes with `tmux send-keys` to open a terminal app's settings.
- Repeated screenshots of the same regression can reveal a missing test environment. Giving Linux agents SSH access to an iOS simulator on a shared Mac let them check whether the keyboard covered the Send button themselves.
- Make workspace cleanup conditional on a successful push and bring failures back to the operator. That lets the operator move on without keeping a mental list of commits that might still need a rebase.
- Keep source code out of an end-user test when the question is whether customers can follow the public instructions. A short video with captions synchronized to the actions gives a reviewer enough context to decide which findings deserve a fix.

01 [0:12 ↗](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=12s)

### Give the implementation a second pass, then check the size of the diff

The first change your coding agent makes is pretty cool. You land it and ask for another. Then the rest of the team gets agents, too. Soon everyone is wondering how to handle all the pull requests and what to do about the mess accumulating in the codebase. [Lucas Meijer](https://github.com/lucasmeijer) starts with a fix he finds almost embarrassingly simple for an AI conference.

After almost every implementation task, he sends the same follow-up prompt. At [2:12](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=132s), he gives an example of the wording. “Review your complete body of work, identify missed opportunities for simplicity and apply them, reuse code that makes sense to be shared, remove code that now is dead, find leftovers from previous attempts, and find shortcuts you took.” The agent has the whole change in front of it now. It can see which earlier attempts have become redundant and do the cleanup itself.

The next check takes a glance. How much code did you expect this task to take, and where did the lines go? Meijer splits the diff statistics into separate counts of additions and deletions for production code and tests.

An extra 800 lines of tests might be reasonable. An extra 800 lines of implementation for a simple request deserves a closer look. A project with a substantial evaluation suite might give evals their own count, too. The split makes a surprising change easier to spot. A diff of the expected size can still be wrong.

02 [4:08 ↗](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=248s)

### Make the reviewer show how a user can hit the bug

Meijer runs `/review` almost every time and still hasn't found a review workflow he likes. Asking other developers turned up everything from manual review to fleets of subagents. Even *adversarial review* left him guessing. Did people mean switching model providers for the review? Or just writing a particularly mean prompt? [4:08](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=248s)

His choice is to start a new agent with an empty conversation. The implementer tends to keep following the line of reasoning that produced the change. A fresh reviewer gets to examine the work without that history. It also has a failure mode of its own. Ask it to find problems and it will oblige, even if it has to imagine simultaneous explosions in two Amazon availability zones to get a file's modification date wrong.

Every finding has to come with proof that a user can reach the failure. An integration test might exercise the relevant behavior directly. For a browser interaction, a Playwright script can reproduce the sequence of actions. That requirement gives the reviewer work to do before the implementer starts adding defensive code for a hypothetical edge case.

The price of that filter still bothers him. [“It is very slow. It takes a lot of tokens. It takes a lot of time, and I hate it.”](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=398s) He keeps it because reviews also turn up problems serious enough to scare him.

That tradeoff is a reason to read someone else's skills before adopting a whole library of them. An application team may be comfortable replacing the implementation later so long as the application behaves the same. For a library author, the code itself is the product. The two teams can reasonably spend different amounts of attention on the same diff.

03 [8:38 ↗](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=518s)

### LPlan puts the decisions first and lets you stop reading at the first disagreement

![The third proposal in LPlan is highlighted, with the option to ask why the editor needs more than one Files view.](https://ai.engineer/api/talk-essay-media/12c08d0a3ebef8faf0cb49c7dbe040a80767d57adbf40e73d29a27d30693c6a8)

A reviewer can stop at decision three and ask for the alternative. Later decisions can wait until the agent knows which version of the editor to build.

At [8:51](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=531s), Meijer starts two jobs to run while he talks. One agent should turn a red parabola in a math tutor lesson into a rainbow. Another should change the Pi coding agent's settings screen to an animated rainbow. We'll come back to what each one leaves behind.

There are two places in that exchange where a human has work to do. **Alignment** means explaining what you want before the agent starts. **Evaluation** means deciding whether you like what comes back. Meijer calls the work of making both less exhausting *cognitive ergonomics*. He'd learned the term the week before and was delighted to have a use for it.

For alignment he'd long used Matt Pocock's `grill-me` skill, which has the agent interview you about a proposed change. In the example, each question comes with four answers and a recommendation. You get a list of questions, sometimes for several rounds. After reading all those alternatives, Meijer almost always picked the recommendation anyway. [11:11](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=671s)

His adaptation is called **LPlan**, with the L for Lucas. An unusual name makes it easier to tell when you're invoking your own skill. LPlan turns each recommended answer into a numbered statement of what the agent intends to do. The big decisions come first, followed by choices that depend on them. How much of a six-decision plan do you need to open if you like the first two proposals and have doubts about the third?

Only the third fold-out. It contains the background, the rationale for the recommendation and labeled alternatives. The other two can stay closed. And the entire reply can be `3B`. LPlan gives those two characters three distinct meanings. [14:35](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=875s)

- **Decisions 1 and 2** are accepted as proposed.
- **Decision 3** changes to alternative B.
- **Decisions 4 through 6** are presumed unread. The agent has no approval for them.

The agent summarizes how it interpreted that reply and offers the next round. This is where the ordering pays off. If decision 4 depended on the original decision 3, you haven't spent time studying a proposal whose premise you just changed. When you've settled enough of the plan, say `implement`.

04 [15:56 ↗](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=956s)

### Leave the running program at the change

Back to the two rainbows. Both agents got the same extra instruction in Meijer's development environment. Given the tools available, work out how to make it convenient for the human to evaluate the result. That leaves the agent free to choose a different way to present a web page and a terminal application. [16:37](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=997s)

**The math tutor.** The red parabola now has rainbow colors. But where did the agent leave the inline browser? It opened the right lesson and advanced past the beginning to the point where the curve appears.

The lesson position matters as much as the URL. Meijer can decide how he feels about the rainbow as soon as he arrives, without replaying the steps a student would take to get there.

**The Pi settings screen.** The other agent opened a terminal, started the newly built Pi and navigated into Settings. Looking back through its actions reveals how it got there. It used `tmux send-keys` to send keystrokes to the running program. The animation was already playing when Meijer opened the workspace. [18:37](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1117s)

How often should you have to explain a preference like this before it's worth saving? Meijer usually feels he's waited too long by the fourth time. A code comment or a line in `AGENTS.md` may be enough to spare you another explanation. A reusable skill makes sense when there's a procedure worth repeating.

His analogy is a simultaneous chess exhibition. In the version he plays, each opponent waits for the person playing all the boards to arrive before making a move. The rules accommodate the one player whose attention everyone has to share. Whether you have two agents or twenty, you can arrange for each workspace to be ready when you get to it. [21:30](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1290s)

05 [22:11 ↗](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1331s)

### When every new button is a little off, restrict the choices

Sometimes seeing the result is enough to realize the original idea was terrible. Throw it away. If the agent got close, a follow-up prompt may settle it. A mistake that keeps coming back deserves a different question. What made it so easy for the agent to get this wrong again?

The answer might be a missing instruction in `AGENTS.md` or unhelpful output from a CLI's `--help`. In Meijer's development tool, the agents had too much freedom to design controls. One button had a tooltip, another didn't. Padding drifted. Some elements animated and others didn't. He admits it took considerably more than three occurrences to do something about it. [23:42](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1422s)

Which design decisions could he settle once for the whole app? He and the agent collected the buttons, pop-ups, sliders and other interface elements in one **design catalog**. That's where he did the fiddly work of getting the controls right on both mobile and desktop.

Then he required the agent to use components exclusively from the catalog. A request to add a control now asks the agent to choose from designs that have already had that attention. It no longer gets a fresh opportunity to invent the padding on every button.

06 [25:34 ↗](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1534s)

### Give Linux agents a way to see the iPhone keyboard

A different class of recurring mistake comes from something the agent can't check. Meijer's remote agents run on Linux. Most of his projects are web applications, but they still need to work on an iPhone, and his Linux machines can't run the iOS simulator. That left him doing the device-specific verification. [26:24](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1584s)

How can several Linux machines share one iOS test environment, and how does the person reviewing the work see it? All the Linux hosts have SSH access to one Mac mini in Amsterdam. The agents can run the simulator on the Mac. A streaming tool relays the simulator's display back through the remote environment to the operator's browser.

The live connection takes a while to catch up. Once it does, the useful thing to look for is the space left for the app's controls when the iOS keyboard rises from the bottom. A button can sit perfectly well at the bottom of a page until the user starts typing. [27:24](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1644s)

In this app, the keyboard kept pushing buttons out of position and could cover **Send**. With access to the simulator, the agent could check that state during its own work. Meijer says the recurring layout problem went away in his project.

An audience question brings the discussion back to a harder thing to verify. What if you don't understand a planning question? Meijer's first move is to tell the agent he doesn't understand. He also suspects that on easier tasks, simply generating an interview and accepting the defaults might help because the big decisions and their consequences are now in the implementation context. He hasn't tested that hypothesis. [29:31](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1771s)

### Where the iOS commands go and how the display gets back

**Linux development hosts** Each agent can reach the shared Mac over SSH. The remote environment also relays the simulator display.

**One Mac mini in Amsterdam** Runs the iOS simulator where the agent can exercise the web app with the onscreen keyboard open.

**Operator’s browser** Displays the remote simulator and its controls.

The Linux hosts share a Mac that can run the simulator. SSH carries instructions to the Mac, while the image travels back through the remote development environment for inspection in a browser.

Read the diagram as text
- **Linux development hosts.** Each agent can reach the shared Mac over SSH. The remote environment also relays the simulator display.
- **One Mac mini in Amsterdam.** Runs the iOS simulator where the agent can exercise the web app with the onscreen keyboard open.
- **Operator’s browser.** Displays the remote simulator and its controls.
- Linux development hosts → One Mac mini in Amsterdam: Run the simulator over SSH.
- One Mac mini in Amsterdam → Linux development hosts: Stream the simulator image back.
- Linux development hosts → Operator’s browser: Relay the image for viewing.

07 [31:00 ↗](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1860s)

### Let a successful change take itself off the to-do list

There's one more possible outcome of evaluation. You like the change. Meijer has mostly worked solo in recent years, so he can push straight to `main`. A team that requires a pull request, human approval and automated checks will have a different definition of done.

He goes back to the rainbow parabola and hits **Land**. The button invokes a saved prompt, using a template mechanism he borrowed from Pi. At that point he can forget about the task. If the change lands, the workspace deletes itself. If there's a problem, such as a rebase conflict, the workspace comes back to him. By the time he finishes explaining this, the parabola workspace has disappeared. [31:31](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1891s)

Is it always worth investing in end-to-end verification before getting to that point? The iOS setup gives a sense of his threshold. He starts without it. By the fifth time he's sending an agent screenshots of a keyboard covering the Send button, he's found a test worth making available to the agent. Otherwise he's volunteering to be the agent's eyes on every attempt.

Asked to bring the `/land` prompt back up, Meijer reads it out at [34:15](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2055s). The operative part comes at the end. “Rebase when necessary. When successful, delete this workspace.” Making deletion conditional on a successful commit and push is what lets an empty slot mean the work is done.

08 [35:15 ↗](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2115s)

### Agents in the Cloud turns a passing thought into a separate workspace

Bigger tasks take longer. Meijer briefly entertains the possibility of using the downtime to rest. What he actually does is start another task. Opening a new editor, terminal and browser for every agent soon left him trying to remember which Ghostty window belonged to which VS Code window and which browser was connected to the right server.

He built [Agents in the Cloud](https://agentsinthecloud.com/) for himself and eventually made it available to others. He regrets the name a little. The computer hosting the agents can be your own machine in a closet. Keeping the environment under his control also lets him change models or subscriptions without giving up the workflow he's built around them. [36:38](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2198s)

Each entry in the workspace list is a little isolated computer. In the demo, `npm run dev` starts a server listening on port `3000`. Opening port `3000` in the workspace's own browser reaches that server. VS Code and the agent work on the same machine. Switching workspaces brings along the corresponding terminal, browser and agent, so the operator doesn't have to reconstruct the pairing. [39:22](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2362s)

Now suppose you're engrossed in one task and spot a typo or too much padding on a Quit button. Where can you put that thought without losing your place? In the demo, the active agent is making some mountains more rugged. Meijer opens the launch composer and sends a separate request to adjust the model catalog UI. Watch what happens to the active workspace when he hits Send. [41:15](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2475s)

Nothing. The tool creates a separate workspace and starts an agent there in the background. The mountains stay in front of him, and by the time he looks back at them they're more rugged. He can inspect the model catalog work tonight or tomorrow. His old notebook has effectively become a list of computers, each with an agent already taking a first stab at an item.

09 [42:47 ↗](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2567s)

### Two clicks turn one latte into 111

![The Bean There cart shows 111 lattes at €3.50 each and a total of €388.50 after two clicks on the plus button.](https://ai.engineer/api/talk-essay-media/651b6e71c8bb4b02d4f884efc67ab165f01335bc1fdbea880c91add3633693a7)

Start with one latte and press + twice. The quantity goes from 1 to 11 to 111. Each click appends a digit where the customer expects arithmetic.

For end-user testing, Meijer takes away one of a coding agent's most useful privileges. The tester may not look at the source. It has to follow the website's instructions and use the app as a customer would. That lets it discover that the site never made installation clear or that the installer failed on its machine. Reading the repository could have given it a way around the very problem it was supposed to find. [42:47](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2567s)

For each bug or confusing interaction, the tester prepares two things. A narrated video shows the human what went wrong. A ready-to-use prompt gives a coding agent a place to start if the human decides to pursue it. Meijer still makes that decision because the volume is manageable and the findings vary in quality.

The [latte-order recording at 44:55](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2695s) makes the case in two clicks. One latte costs 3.50. What happens when the customer presses **+** to order a second? The quantity jumps to 11 and the total to 38.50. Press **+** again and the order becomes 111 lattes for 388.50.

The totals agree with the quantities. It's the quantity itself that changes as if each click appended another digit `1`. That's a useful lead for the engineer investigating the bug, even before anyone opens the code.

Meijer is undecided about keeping the audio track. What he loves is seeing the words light up karaoke-style in sync with the mouse actions. That makes it easy to connect a click to a surprising result, even with the sound off.

He uses the same format for pull requests to upstream dependencies, where maintainers already have plenty of issues to read. One video showed how entering a few newlines put a diff renderer into the wrong internal state. Making that report taught him a small but consequential detail about the format itself. Put the subtitles at the top. Video player controls can cover them at the bottom. [46:14](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2774s)

10 [47:16 ↗](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2836s)

### Shipping more and learning more are separate choices

An audience question about junior and mid-level engineers raises an uncomfortable possibility. What if shipping with AI teaches you less than shipping used to? Meijer thinks it's entirely possible to use these tools all day and learn nothing. He also thinks an ambitious engineer can now pursue a project or learn a subject with unusually little need for someone else's permission. [47:16](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2836s)

Before visiting a company working on robotics and machine learning, he wanted to understand a paper its researchers had written. He asked **Opus** to help him learn the techniques in the paper that he didn't know. It produced a book's worth of instruction with interactive examples. He spent a day and a half working through material he estimates would previously have taken him weeks. [48:40](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2920s)

The narrated-video skill had a different learning curve. Writing the skill was relatively little work. Figuring out what he wanted took longer. Seeing the synchronized subtitles made the format click, and asking for it several times gave him something concrete to save. An upcoming AI conference also happened to be an excellent deadline for turning it into a skill he could put on a slide.

The last question asks how to balance keeping a company at the frontier of AI with solving its own problems. Meijer's verdict is that [“being AI pilled gets no points”](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=3049s). Stay curious about what's becoming possible. When a new capability helps the company reach a goal, use it. In his own work, a perfectly good reason to get a Mac mini involved was that people needed to reach the Send button.

### Resources

#### From the talk

- [Agents in the Cloud](https://agentsinthecloud.com/) Reference [36:38](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2198s)
	Try the workspace setup demonstrated in the workshop. The project page covers running it on a Mac or server, evaluating agent work and using the environment from a phone.
- [Lucas Meijer’s skills collection](https://github.com/lucasmeijer/lucas-skills) Repository [44:36](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2676s)
	A starting point for reading Meijer’s reusable agent instructions and adapting the parts that fit your own planning or evaluation workflow.

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=12s) All right. Um, so with that false start out of the way, let's get started. Um, the title of this talk is Forget AGI, You're Surrounded by, uh, Low-Hanging Fruit. And, uh, the reason for that is that I found with a lot of engineers when they got access to these, uh, agents, um, everyone sort of starts behaving like this, sort of like becoming like architect

[0:42](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=42s) astronauts, making like these super complicated setups. If, uh, like, if that is the stuff you like, uh, that's totally fine. You do you, but you're probably in the wrong room. Um, I like to actually only solve the problems that I actually have today. And, um, I'm gonna go through some examples of that. Um, I don't know about you. Actually, I do know because it happens to

[1:12](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=72s) everyone. Uh, when you start working with an agent and they make something cool, you land it, uh, you do another one, maybe you work on a team, everyone starts using these agents, feels really cool, and before you know it, your code base looks like this. And, uh, everyone's sort of, you know, wondering like how, you know, how we deal with this mess? How do we deal with all the PRs? How do we-- like, how do we control this? And, um, what

[1:42](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=102s) I find works for me is actually feels so simple that I'm almost embarrassed to talk about it at such a fancy AI conferences here. But it's basically just stop trying to one-shot your way to a solution. So when you ask the agent to do something, almost always when it's done, I will... I, I basically just have this static prompt that's the same every time that I just fire as a follow-up prompt. It

[2:12](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=132s) reads something like, "Review your complete body of work, identify missed opportunities for simplicity and apply them, reuse code that makes sense to be shared, remove code that now is dead, find leftovers from previous attempts, and find shortcuts you took." Sometimes, you know, when a new model comes out, I tweak it a little bit, but it's bas-- you know, like, it's basically the same. I'll put the slides online after the talk, so, like, feel free to take pictures, but, uh, you'll be able to find them afterwards.

[2:43](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=163s) Um, and I find that by just doing this one static follow-up prompt after every implementation task has a drastic effect on basically slowing down your path to, uh, basic-- uh, to that living room that you just saw. Um, the next thing that I like to do is looking at the diff stats. So it's plus twenty-three, uh, twenty-eight minus three. And I

[3:13](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=193s) like that because it gives-- like, I always have an intuition on how much code, you know, the task should have been. And if the stats are out of line with that, that's like a red flag for me to sort of like get a little bit closer. And if it's not, then, like, if it's in line with my intuition, then, um, uh, that's not a red flag. And actually, I love to split it up like this, where you have a separate plus/minus for your production code and a separate plus/minus

[3:43](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=223s) for your tests. Because, you know, a plus eight hundred on a test is maybe okay, but plus eight hundred on the implementation code when you only asked it to, uh, you know, do something simple, that is not okay. Uh, in your use cases, you might have different buckets, right? You might wanna split it up between evals and, uh, or like however, you know, your project works.

[4:08](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=248s) And the next thing is /review. I do this almost always, and to be honest, I haven't found a workflow that really works well. And I asked my little Twitter bubble on who actually does have a review workflow that they're happy with, and, um, I must say the findings are, uh, all, uh, over the map. No one seems to be very happy. Um, there's people that do it all by hand, there's people that use tons of subagents, there's people

[4:38](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=278s) that use different models. Um, I was hoping to sort of like find like a golden ticket, but I haven't found it myself yet. I noticed that a lot of people when they talk about, uh, code, uh, agent review, they use this word adversarial, and I'm not sure what they actually mean. I think some people mean that you use a model from a different company. Uh, like if you made it with Opus, you would have it reviewed

[5:08](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=308s) by, uh, GPT. Um, I think some people maybe they mean that they sort of like write, write a really sort of mean prompt, uh, you know, like to try to, you know, make this guy slow down as much as you can. Um, what I, um... When I say it, or actually I rarely use the word because it's so vague, uh, but I like to u-- do my review with the empty context. So instead of having the same agent do the review, since these agents have sort of

[5:38](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=338s) like this trajectory of that they like to say on-- stay on the same path, um, I like to start a new one with new context. And the, the, the common failure mode that I have in my reviews is that the revie-- like, if you ask an agent to find problems, it's gonna find problems, uh, you know, whether they exist or not. And I find that very often you get these review findings that are, you know, that

[6:08](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=368s) feel like, you know, if, if a bomb blows up in two Amazon Regional Availability Zones in... At the same time, the modification date on your file might be wrong. Um, and sort of like super niche, uh, stuff like that. So what I like to do is ha-- ask the review agent to not only come with a finding, but have every finding come with, uh, a proof that a user can actually hit it. So that proof can be an integration test, or it can be

[6:38](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=398s) like a Playwright script. It depends on the kind of product, uh, you are making. And I do find that that really helps in sort of like the agent not endlessly adding tons of code to fix all sort of like fictional s-- uh, edge cases. Um, but it does... It is very slow. It takes a lot of tokens. It takes a lot of time, and I hate it. Um, there's also people, by the way, uh, that say like, "I stopped using review completely."

[7:08](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=428s) Um, I'm not... Like, I'm not quite there yet because the review does actually find, uh, a lot of things also that look quite scary. But, um, I thought that was an interesting, uh, data point. All right. Um, my main trick is basically looking at what other people do and stealing their good ideas. But I would recommend everyone to do that maybe from this talk or any of the other talks here at the

[7:38](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=458s) conference. But always, uh, always try... Like, don't copy in like an entire skill library into your project, but read it and make it your own, right? Because we all think we're sort of programmers, but actually everyone works on a completely different kind of challenge, right? I often find that, um, you know, if you work on an application, then maybe the code is not that important, right? It's a, it's a

[8:08](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=488s) means to an end. And if you can still change the code later without changing the application, that's okay. But if you're writing a library, then your code is the actual product. But then people that work on libraries and applications are all here at this conference talking, uh, about the same thing and being surprised that, you know, like the other one, uh, cares about code much more or less than themselves. Okay, so all of the adaptations of other people's idea

[8:38](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=518s) that I like to do are all sort of around the area of what I like to call, uh, cognitive ergonomics. I just learned that word last week. I love using it. Um, all right. I put in a reminder to myself, um, to kick off some work. Uh, let's go here. This will become clear later, but I'm gonna ask, um, take the red parabola from the curve through tips lesson and make it a rainbow.

[9:14](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=554s) Let's kick that off. And then I'm gonna go here and say, "Take the Pi coding agent's source code and change the settings screen to be all animated rainbow." All right. I will come back to that later, but I wanted to make sure that you saw me actually type that in.

[9:41](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=581s) Um, this is me. Sometimes I have an idea, and I need to feed that idea to the, uh, coding agent, to the machine somehow. Um, the machine goes to work, and out comes something that I need to evaluate. Um, I like to call this problem on the left of explaining what it is that you want the agent to do, uh, to call that aligning, and then I call this part on the right, uh, evaluation. And I

[10:11](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=611s) wanna start by talking about this process on the left, on the left of aligning. There's a few, uh, techniques that people like to do. One of them is this interview style technique, where you ask the agent to interview you about what you want. Um, there's this friendly chap, Matt Pocock, who has an amazing library of skills. You should check them out. And he has this grill-me skill that a lot of people, including myself, have been using for a long time. Um, but at some point, I

[10:41](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=641s) stopped liking it. And this... Because this is sort of like a live shot of me the moment I have to read like another paragraph of Markdown. I, I just can't do it. It's too much Markdown. I've never read this much stuff in my life. It is walls of text everywhere from, you know, from breakfast to dinner. I get exhausted. And, um, so I wanted to try to find a way to have

[11:11](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=671s) a less exhausting way to do this alignment process. And I wanna show you what the grill-me, uh, thing looks like. So when you ask it for some random task up here, you get these rounds of questions, right? You get a question and then with four answers and with a recommendation. And then you get a, you get a whole list of those, and then you can do a few rounds of that. But I found that almost always, I

[11:41](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=701s) would take the recommendation, right? So I'd spend all this time and energy reading all these alternatives that I actually turned out to not want to do, and then, um, uh, take the recommendation anyway. Um, so I, um, I took Matt's good idea, and I made it my own. And, um, let's see, I called it LPlan for lack of a better word. Uh, L is just for Lucas.

[12:11](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=731s) Um, it sounds maybe, uh, pompous, but I don't like to call it actually... Like, I like to having, like, a little bit of a weird identifier for a skill so that when you use it, you know that the agent's actually gonna use, like, use the skill. Whereas if you just call it plan, you have no idea, you know, if it might use yours or not. Um, and what it does is, um, instead of

[12:41](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=761s) phrasing all these options as a question with a bunch of answers and a recommendation, it takes that recommended answer, and it phrases it in the, in the shape of a statement of like, "This is what I'm going to do." So it's gonna be like this. It's a decision, and then here under two, there's a decision, and under three, there's a decision. And the way it's prompted is that it puts the big decisions first, and it

[13:11](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=791s) puts the decisions that sort of like build up on that below it. So I would, in my, you know, tired, uh,  in my tired Markdown shape, I would w-- like read through one, and I'd be, "Okay, I like that." I'd go through two, be, "Okay, I like that." And then maybe on three, maybe I'm not so sure. And then I have all the details in this fold-out here. So the fold-out has the rationale, the

[13:40](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=820s) background, like why does the agent actually recommend this, and it also has a bunch of labeled alternatives. What I like mostly is that these two fold-outs, I'm sure they have tons of stuff, but I never had to fold them out because I don't care, because I was happy with what it was here at the top.

[14:05](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=845s) Not only is reading walls of text exhausting, but also responding to walls of text can also be exhausting. And I try to deal with that with this, let's call it like a protocol between the, the skill and myself. It's-- It allows me to, for instance, respond to this entire wall of text by just saying 3B, and the skill is sort of like prompted to

[14:35](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=875s) understand what I mean when I say 3B. And what that means is I implicitly accept one and two. I reject three because I want th-the alternative, 3B, and it makes the skill or the agent assume that I have not read four, five, and six. Right? So I can just read up until the point that I no longer agree. I decide on going in a different direction there, and I don't need

[15:05](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=905s) to read the rest, and I hit 3B, and when the agent responds, it will always give you this summary on, uh, confirming with you how it interpreted your very terse, uh, response, and then it will come back with, um, with basically the next round until you get tired of it, and then you sh- just say implement, and you're good to go.

[15:32](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=932s) Um, let me see how we are doing. Um, I should not forget to look at the questions, but, uh, so far, we, uh... This is also the QR for the questions, by the way, but if questions remain so, uh, few and far between, you're also welcome to just yell it out.

[15:56](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=956s) All right. Um, so the other part, so we talked about this aligning here. The other part that is, uh, that you have to do is evaluate the agent work, and, um, I guess it's a sort of like a theme of this talk, but this can also be exhausting. Um, and I wanna show you, um, how I like to evaluate agent work. Like, the tool you've been seeing me work around here is a tool

[16:26](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=986s) I made for myself. I'll talk a little bit more about that later. Um, and we'll go to these two work items that we started. Um, would be cool if the Wi-Fi works. Um, so you'll see here that the agent provided, um... The agent made the red parabola of this math tutor project that I happen to be working on into a rainbow, and ooh, nice. Um, but I'm... The way I prompt the agent is

[17:07](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1027s) to... I make it do the legwork of my evaluation. So I force it to think what would be convenient way for me to evaluate it, and the agent knows the tools it has in this environment, and it knows it has an inline browser. So it opens the browser, but it makes sure to not open the browser at the beginning of this math project, but it opens it in the correct lesson. And you'll see at the bottom here actually that this is not

[17:37](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1057s) the start of the lesson. Like, the lesson actually is over here, but it, it basically sets it up precisely so that when I show up, I can... I don't have to do all this legwork myself. I can make up my mind about this rainbow, and I can move on with my day. Um, a similar thing happens here with the Pi coding agent. This is maybe a little bit of a meta example, but imagine

[18:07](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1087s) you were actually working on the Pi coding agent, and you want to change how the settings look. This is the same, uh, prompt mechanism where I invite the agents to think about what would be a convenient way for me to evaluate its work. And what it did is it opened a terminal, it started the newly built Pi coding agent. But instead of leaving it there, you can actually see that it went into the settings screen, right? Like,

[18:37](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1117s) we can immediately see this animated rainbow here. And I think if we go, uh, like if I open up the stuff it did over here, you'll probably find... Uh, here, look at that. It actually did like a tmux send-keys. So, uh, that means like it's sending literally like key presses into that running program to get it into a state, so that when I show up, I don't have to do all this

[19:06](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1146s) bullshit. I can look at the animated rainbow and see that that's a awesome rainbow. Um, let me take a question. What is the balance between sci-- time saved by skills versus the time spent developing, refining the skills? That is a good question. Um,

[19:29](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1169s) I feel like I usually start making the skill too late. Um, I think, you know, if you've done, like if you've done something three times, two or three times, that I would say for me, if I... The fourth time, I don't feel great about myself anymore, right? Like, you also don't wanna make like this perfect generalizable skill for every little fart that you do. But if you find yourself, especially if you find yourself like re-explaining the same thing, uh, you know, more than once or twice,

[20:06](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1206s) that would be a good point to not necessarily make a skill, but to make sure that you don't have to type that again. Whether that is, you know, some... a c-comment in the code, an AGENTS.md change, a skill, uh, whatever it is that, uh, allows you to not have to, uh, do that again.

[20:30](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1230s) Um, there's a question asking that, uh, saying that like that a lot of these techniques look reactive, sort of like responding to the code that the agent produces after, um, it does, uh, it does it. That I would say that is true for this evaluation phase. Uh, but for the all the stuff that I was showing with the LPlan, uh, stuff, with the, with the aligning phase, that actually happens before the agent, uh,

[21:00](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1260s) goes to work. So I'm not sure I understand that part of the, uh, question. Um, I showed this, I showed this. Um, right. Um, I like this picture because this is what I feel like, uh, when I work with agents. I'm not sure if anyone here plays chess, but there's this, uh, there's this, uh, how do you call it? Variant of playing chess where you play against many

[21:30](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1290s) different people at the same time. And, uh, when we do that variant, we have a rule that when the guy that's playing everyone, you have to wait for the guy to arrive at your chessboard before you are allowed to make the move. And that to me sort of like feels very close to having the agent do the evaluation work. Like you optimize the whole system for the convenience of the operator who is working with

[22:00](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1320s) twenty of these, or ten or two. Doesn't really matter how much they are. Um, all right. So we, uh, spent a good time aligning with the agent. We, uh, evaluated its output. And now what? Uh, the way I look at it, there's, uh, there's only a few options that you can do. You can, uh, table flip and realize that, uh, it's never gonna work because some reason you asked for the wrong thing or, uh, your idea was horrible, but you only realized later.

[22:42](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1362s) You can clarify, you can like do a follow-up prompt because it was almost great, but, you know, you need like, uh, you need a little bit of a change. Um, but the more important way to, um, uh, to respond is to actually, uh, open up the machine and figure out why it didn't give you the result you wanted in the first place. That kind of loops back to the question we had before, like how many

[23:12](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1392s) times, you know, how many times do you go before you actually, uh, do something about it? Option three here is doing something about the agent, uh, not producing the thing you want. And it can have many shapes. It can be as simple as, uh, adding a line to your AGENTS.md or, uh, improving your CLI --help, uh, output. Um, it can also be

[23:42](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1422s) restricting freedom. When I was working on this development environment tool here, um, the agents were constantly adding UI elements that were off. Like some of them had a tooltip, other ones didn't have a tooltip. The padding was a bit off on that one. The, you know... Some had an animation, others didn't have an animation. And at some point, I must admit it was way more than three,  um, I was like, "Okay, I can't stand it anymore. We need to, uh, go into the system and

[24:12](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1452s) find a way for the agent to not make this mistake anymore." Because this system that I talk about here, like this thing, is not only the coding agent, right? It's the coding agent with everything around it. Um, and an example of that restricting freedom, what I, uh, what I like to do for that is this guy here. Um, I did like... I'm not sure how designers call that. Uh, I called it like a design catalog. It's basically I designed or had the agent design all sorts of like buttons, pop-ups, sliders, all the different UX elements that I had in my app, um, and put it all into sort of like

[24:54](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1494s) one system then, and then one-- like only with that, I made sure that it looks great on mobile and it looks great on desktop. And like basically all this sort of like annoying work, I did it on this and then, um, uh... What else do we have? Pop-ups. I mean, this is just your regular web stuff. Uh, and then I, uh, I forced the agent to exclusively use UI elements from the

[25:24](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1524s) design catalog, uh, or the design system and stop being able to do, uh, things sort of like, uh, off the cuff. And a third one that you will have in this, uh, conference a lot is improving verification, right? Um, um, uh, like I expect actually many talks at this conference to be about this. It's super important if you are unable to let the agent check itself is-- if the work is good, then like if, if the agent cannot do it, you have to do it. And we are all tired, so let's, uh, let's have the agent do it.

[26:05](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1565s) And one example of having the agent do it that I would like to call out that I found recently that I really like is this iOS serve-sim, uh, tool by a guy called Evan, even, I'm not sure. Um, what it does is, uh... Actually, maybe I should first explain my problem. Um, so when I work in my tool and when, uh, I'm not sure if everyone here works locally, but I like to work with cloud agents a lot. Um, all my cloud agents are on Linux, but on Linux, you cannot test iOS. Uh, so what do you do? And you could say, well, you know, the-- most of the things I make are not iOS apps, but they are actually web applications, and the web application needs to be great on iPhone. Um,

[26:54](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1614s) so what I do is like I have like one Mac mini, and all my Linux boxes have SSH access to it. And then on the Mac mini, they can run their emulator. And then Evan has this amazing tool that lets you stream the image from that remote Mac emulator through all these boxes into your browser. Um, I'm not sure if our Wi-Fi is up to par with that. Um, it looks like it's not. Let

[27:24](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1644s) me ask that again. Maybe we'll come back to this, but... Oh, here we are. Look at this. So he has this emulator here, controls for the emulator where you can have all these rare iOS settings and then, um... Oh, look at this. So this is my remote development environment that is running on a Mac mini in Amsterdam. And actually, the thing I use it most for is ha- allowing the agent to test out this,

[27:54](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1674s) um, this soft keyboard. I'm not sure if you're aware with the soft keyboard on iOS, but like it pops up from the bottom. You have no idea how far it gets, but your, your own UI needs to accommodate it, uh, anyway. Looks like the connection is a bit slow. But by giving the agent access to a iOS emulator, even if it's on a different machine, it meant that basically this thing that kept on breaking, which was the i-- the, the soft keyboard

[28:24](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1704s) pushing away all my buttons into wrong, uh, locations, uh, that problem completely, uh, went away. Um, there's a question coming in. grill-me asks some questions that I don't even understand what the agent is talking about, which makes me use the /bro skill. How do you deal with this? Um,

[28:53](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1733s) I don't have that problem a lot, to be honest. Um, I think if the agent would ask me a question I don't know yet, I would just say that I don't understand. Um, I heard good things about like the /bro thing, that like people, uh, like it a lot. I haven't tried it myself. Um, but obviously, it is... Like if you are in this interview situation with the agent, it is important that you understand the question. Um, um, although I must say on a bit of a tangent, I have found

[29:31](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1771s) sometimes I'm too lazy to do an interview, right? Like if I think the agent will probably do an okay job, I have this sort of hundred percent vibe-based feeling that if you do this sort of like grill-me or LPlan style thing anyway, and you don't even read it, you just assume that the recommendations will be okay. I have a suspicion that the agent will actually do a better job than when you don't do it because it will have sort of like all the high

[30:00](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1800s) level and lower level, sort of like the bigger decisions in the context, uh, as it does the work. I haven't done evals and checks on that. Life's too short to sort of like test every hypothesis like that. I actually find that incredibly, uh, annoying part of this new way of working that you, as a programmer and a developer, you're used to things being exact and precise. And now, you know, I'm here on

[30:30](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1830s) stage saying that, like, I have a vibe that if you do it, it might get better, and then everyone's like, "Yeah, may-may, you know, okay, try it. Maybe. Uh, we also don't know." Yeah, I also don't know. This is engineering in twenty, uh, twenty-six. Um,  all right. Um, that was a long detour. We were at option number four of the things you can do when you are done evaluating. And the easiest thing you can do

[31:00](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1860s) is just be happy and accept the changes. That looks different for everyone's project. Your project could be pushing straight to main. For someone else, they might have this horrible process where you have to make a PR and then wait on humans and wait on computers and wait on agents. Um, I've been lucky the last few years to work mostly alone, so I just get to push straight to main. And, um,  the way... I can highly recommend it.

[31:31](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1891s) Um, the way I like to do that, for instance, let's take these, uh, this parabola, right? Um, I have this land button here. Like I... The static prompts that I use a lot, these prompt templates, you can find them in the Pi coding agent that I like, um, so I copied them into my thing. Um, I have one that's called commit and land your changes, rebase if necessary, and then delete the workspace. And I know it

[32:00](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1920s) sounds silly because it's such a small thing, but I l-- I absolutely love this because it means that the moment I s-- uh, I hit Enter on this prompt, uh, let me just do that now, I can forget about it. It's out of my brain. I don't have to remember that this thing exists, and I can trust that either those changes are going to land in main or the workspace is gonna come back with a problem, you know, like a rebase issue or

[32:30](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1950s) whatever, um, but then it will find me. But my mental bandwidth is sort of like conserved. I-- It's not like another thing I have to keep in my mind. You can see that, uh, by now, like, um, it actually, uh, deleted itself.

[32:52](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1972s) Um, I... So happy with my past self. Um, there's a question: How much importance do you give to the top of the pyramid verification testing, like emulating iOS or web browser testing? Is it always worth investing time in? I am in team only solve the problems you actually have. Um, so, uh, in the beginning, I don't do anything, and then if I am, for the fifth time, sending my agent screenshots about the soft keyboard on iOS,

[33:26](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2006s) uh, being rendered over my-- over the Send button, then it is, you know, then it becomes a problem I actually have, and then I try to fix it. Um, uh, I must say I have found, um, like giving the agent access to something... I mean, it always has a-- can always use Playwright, but giving it access to check its own work to do verification, I have found that always to be useful, uh, because, you know, who's really helping who here, right? Like, uh, is the agent helping me do work, or am I helping the agent, uh, do its work? I like to pretend that we're still in a phase where

[34:10](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2050s) it should be helping me. Oh, there's a question what the rest of the prompt was. Let me bring it back to you. Um, commit and push your work. Rebase when necessary. When successful, delete this workspace. Uh, it's not that this specific prompt is magic, the, the... It's just the, the concept, uh, I want to bring across that you can make your own tools, you can mold your own tools in your own workflow, and that what I like to do is optimizing for my own mental bandwidth, for my cognitive ergonomics,

[34:45](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2085s) making things that's easy for me because I'm tired. I'm reading a lot of Markdown. I'm also productive, but it's this weird new feeling of tired and productive and overwhelmed, uh, but I also enjoy it. It's weird. Uh, but I don't enjoy sort of, um, you know, having to keep the-- all this small stuff in my head. Um, I have another example, uh, for that coming up. Um, because when you get better at

[35:15](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2115s) working with the agent, you can give them bigger tasks, and bigger tasks take a longer amount of time. And then you're in a situation where you just sit there. Maybe I should try that actually, um, and would it help with, uh, being so tired? But, um, for some reason I don't because I feel I need to be more productive, and I add like another one and another one, and I really like when my tools have

[35:46](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2146s) a zero friction way of adding a new parallel work stream, right? Like if the way you work has friction to create a parallel work stream because you need to, you know, add a new work stream manually and then open up a new VS Code for that and a new browser, like the... For me, that like, that is already too much. Um, fortunately, um, there's like one or two tools on the

[36:16](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2176s) market that lets you work with multiple agents, um, at the same time. And, um, when I, um, when I saw this, I thought, "Yeah, baby, uh, this ne-- obviously this list, uh, this list is gonna need one more."

[36:38](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2198s) Um, so this is the, the thing that I built. It's called agentsinthecloud.com. Um, I made it for myself, but at some point I had, you know, spent so much time in it that I figured I'd make it available for everyone. Um, it's free. It runs on a computer. Actually, the name is horrible, Agents in the Cloud. Uh, there was this Paul Graham tweet that made me do it because he said something like, "Yeah, there's always a dot com, you know, that you're looking for, but you don't have

[37:08](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2228s) it because you're too attached to, you know, to whatever bullshit name you have now." Uh, and that was like a gut punch. I was like, "Oh, shit. That was me." And then I hit the trigger, bought this domain name too quickly. Because the agents actually do not live in the cloud. Um, yes, they are cloud agents, how people like to think on it, but the agents actually live on your own machine, in your own closet, uh, which I like, because then you don't have another dependency. Um, and you can

[37:38](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2258s) use whatever model and whatever subscription you want. I like that because, like, this whole last year, I was a OpenAI, uh, fan, and I was always on the OpenAI models because they were best. But now Opus 5.5 is out, and it would really suck if when Opus 5.5 ships, you know, none of my tools and workflows, uh, work anymore. I wanna be able to hop on the fastest horse, uh, whenever I can. Oh yeah, I like it. Maybe you like it. Um, feel free to use it, feel free to not.

[38:09](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2289s) Um, and I wanna show a few more things in it about that sort of, like, parallel work stream stuff. So I showed the /land, which is a way to preserve your mental bandwidth. Um, another way to preserve your mental bandwidth... Do you know how when you are working on something and you're deep in the zone and you're very focused, b-- and then you see something that's wrong, you know? There's a typo somewhere, or maybe your quit button has

[38:39](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2319s) too much padding on the right side or, you know, whate-- whatever big or small thing you have, and you really don't want to forget about it, but you also really don't want to deal with it right now because you were focusing on something. And, uh, previously what I would do is I'd just write it, like, in a notebook or in Apple Notes. Uh, but what I do now is I use this launch composer feature. So let's say I'm working here and I see something that's off in, um, you know, let's say

[39:09](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2349s) I was doing this, uh, this guy. No. Uh, actually, let me... How much time do I have? I think it might still be okay. Um, so each of these things on the left here is like a little, uh, s-- computer, like a little Docker thing. You have a full, uh, you have a full terminal window here. You can do all your, uh, terminal things. I can do npm run dev. You have a full VS Code. Oh, I should actually show, um, a feature that I like. Wow, this internet is hard. Um, you can add, like, the, the,

[39:52](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2392s) the server is, is listening on three thousand in this workspace. Um, and you can do, like, an inner browser here where you also say three thousand, and that's inside the workspace, and you hit your own, uh, thing like that. Um, you have a full VS Code. I'm not sure how many people here still write code. Um,

[40:15](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2415s) uh, I don't actually write that much, but I do read a lot. Um, so you-- I try, like, this tool sort of gives you, like... It is remote development, but it tries to make it really feel local. Uh, and then when you have an agent working here, you could say, like, uh, you know, complete, like, make the mountains more rugged. The agent works in the same, uh, workspace on the same computer as here. But if you go to a different workspace, uh, you get the terminal and the browser and the agent from there.

[40:45](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2445s) Uh, because at some point, a problem I actually had was when I work with multiple agents just on my Mac, uh, the-- I, I lose track of Ghostty windows. I lose track of which VS Code would belong to which thing, which browser was connected to which thing, and it was a very high friction way to add a parallel work stream. Um, if I wanna add a parallel work stream here, um, I would do this launch composer, and I would say,

[41:15](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2475s) um, may-- you know, let's do, um, adjust the model catalog, uh, UI. I don't know what. And what I want you to look at is, like, what happens if I send it, um, which is nothing, right? Most tools when you do a prompt like that, they... Like, either you need to first make your own little sandbox workspace and then start the agent in there and then type the prompt in there.

[41:45](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2505s) Uh, but what I like is that that stuff happens automatically, and it keeps me at wherever I was that, uh, that was requiring my focus, right? So it's just basically a very convenient way to take notes. It's a note-taking, uh, workflow, and instead of just writing it down in your notebook, you store your to-do list as a list of computers that have an agent that already took

[42:15](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2535s) a first stab at the work, and, uh, you can see that it is, uh, working there. At some point it will be done. Might be tonight, might be tomorrow. I don't care. I know that I am no longer on the hook of having to remember this thing that I saw that was broken. And that is sort of like the, yeah, that is the, the, the per-perseverance of my own mental bandwidth that I care about. Let's see, I guess we have some

[42:47](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2567s) rugged mountains here. All right. Um, a few more random stuff that I want to show that, uh, really works for me. Um, really sort of like living in the future kind of moment, but, uh, asking an agent to do end-user testing on your product, telling it that you may not look at the source code, but just use it as, uh, the website, uh, instructs you to, and use

[43:17](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2597s) the app as a normal user. And then when you find something that's unclear or a bug, that you should create a finding using a narrated video. Um, and, uh, another thing I like to do is have it, when it has a finding, already produce a prompt for the coding agent if I decide I want to do that. I don't know, like, I've never felt more sort of like in the future than seeing a computer try your product, totally sort of like

[43:46](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2626s) roasting it. You know, like the, it wasn't clear from the website how to install it. It wasn't like the, um, uh, the installer didn't work on my, you know, on my computer. Um, it ha-- it really helps me finding, finding and fixing tons of stuff. So the flow basically becomes like this. Instead of me having an idea, there's like another, uh, machine here that is testing the product for me. Um, I am not as far, uh, like you could

[44:16](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2656s) argue, well, you know, does it really make sense for me to still be here? Um, uh, in my current workflow, yes. Like the findings are not sort of like that high of a volume that I care about automating it, and not all of it that it reports is super amazing, but I still really like it.

[44:36](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2676s) Um, the narrated video I mentioned is a form factor that I have a skill for on the, my skill thing here. I love it. I don't like it... Like I love it for... Like let me show you one actually here. I'm not sure if the audio works. Let's add a latte to the order. One latte, three fifty. So far, so good. I'd like two, so I press plus. The quantity jumps to eleven and the total to thirty-eight fifty. Press plus again, and it's a hundred and eleven lattes for three hundred eighty-eight fifty. E-

[45:15](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2715s) Um, honestly, I'm not sure about the actual audio track. I will have to see how often I use that. But making like the form factor of a video where the tester actually shows in video format what is the problem, including like carry-- like including like the subtitles at the top and karaoke style, I find makes it much easier for me to understand what is going on. Uh, the audio

[45:44](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2744s) track is maybe go, you know, taking, um, uh, taking it a bit too far. But seeing the words karaoke in as the mouse does stuff, I find incredibly useful. Um, I do this when my-- for like this flow where the agent is doing like end-user testing for me. But I also do it when, um, like when I fix, like when I file PRs to upstream dependencies. Of course, those upstream guys, they are also really

[46:14](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2774s) tired, right? Like, they have endless pull requests, endless issues, and I'm trying to find a shape where, you know, I don't make their life worse, uh, but make it better. And you can ma-- you can use these narrated videos not only for like a feature but also like a bug. Like this is a bug in Pierre computer diff rendering, where if you enter a few new lines, the internal state gets wrong. You can, uh, you know, you... It's like actually this video that made me realize that you always have to put the

[46:44](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2804s) subtitles at the top because otherwise they, uh, they get hidden underneath all this, uh, player UX. And so narrated videos is a form factor that I can only very much recommend. Um, I think, um, I think, I think I have to stop. Um, let's see if I can take a few questions because I think we are at the... Huh. How, uh,  that was true.

[47:16](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2836s) Um, so there's another question here: What is your current workflow for verifying an agent's work? I guess we kind of went over that. What's your advice for junior mid-level engineers wanting to level up? Shipping with AI doesn't seem to generate the same amount of learning as it used to. Um, yeah, if you're a junior engineer, I guess life is great and challenging at the same time. If you are someone that's ambitious and eager to learn, you can learn more than you

[47:46](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2866s) could ever learn before, and you can ship more than you could ever do before, and you need way less permission from others than you ever needed before. So that part is great. Um, you can also use these tools and not learn a thing. Um, if that, like if, you know, if you, if you have a job where you just, you know, sit at your desk and wait for new Jira tickets to come in, and then you try to fix

[48:16](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2896s) them, like that job is probably not going to be a thing anymore. Um, I'm always an optimist, so I li-- you know, I like to, uh, see the bright side of things, and that is that if you are eager to learn, you can learn at a unprecedented rate. You can make the agent, um, like

[48:40](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2920s) The other week, like I was visiting a company that, uh, um, that's doing some robotic stuff and ML stuff, and I didn't know so much about that. And there was a paper that I know that they wrote, and I didn't know anything sort of like about that, but I didn't wanna sort of, uh, look like I didn't know anything about it. So I asked the agent to help me learn. And the Opus basically wrote an entire book with interactive examples that taught me

[49:10](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2950s) about all the techniques that were-- that I didn't know yet that were referenced in the paper. And I learned in a day and a half, uh, an amount of stuff that would have taken me, I don't know, would have taken me weeks before. Um, so yeah, for like the, the ambitious forward-leaning, uh, person that wants to learn, the, the world is better than ever before.

[49:36](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2976s) Um, how long it took to develop the narrated video school, uh, skill? Was it more or less than expected? It's not actually that much work to make a skill. Um, uh, it's more sort of-- I think there's-- more time goes into the process of figuring out what it is that you want. Um, right? Like the-- It took me a while to like-- It took me a while to sort of, uh, I don't even know if it's my idea or if I

[50:06](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=3006s) saw it from someone else, but when I saw it with like the, the subtitles, then it sort of clicked for me like, "Oh, this is really nice." And then, you know, like when you ask it three times, uh, then it makes sense. And then when you're about to give a talk at an AI conference, then this would be a good time to, you know, turn it into a skill so you can put it on a slide.

[50:28](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=3028s) Um, it's weird with this QR thing. It feels like a very one-sided, um, uh, thing like this. Where is the line between AI pilled and encouraging your organization to be at the frontier of AI versus focusing on your company's specific problem? Um,

[50:49](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=3049s) I don't know why you would-- Like focusing on your company's specific problems, that sounds like a really good idea. I don't know, like, um, yeah, I would do that. Like being AI pilled gets no points and sort of like being at, like being at the frontier of AI developments also sort of that like-- I would say that is a poor goal. Like that i-- like it could be that there is something at the frontier of AI

[51:19](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=3079s) development that would help you a lot in achieving your company's goals. And then that's a means to an end, and then that's great. And of course, it's, you know, amazing to be, uh, curious and continuously learning about what's going on in the world. But, uh, as you might have noticed in this talk, I am on team solve the problems, uh, you actually have.

[51:43](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=3103s) Um, all right, one minute fifty seconds. Um, uh, I think I'll wrap it up here. Um, thanks for coming to this workshop. I have you-- I hope you have a great conference. Um, I don't think I'll do this QA thing again because it feels very one-sided, but we'll, um, uh, maybe I should try again. Um, I'll be around if you wanna have a chat. Uh, come find me. I am in, uh, uh-- You can recognize me by my sweater. And, uh, have a

[52:13](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=3133s) nice day.
