---
title: "Full Walkthrough: Workflow for AI Coding — Matt Pocock"
description: Matt Pocock 示範把模糊的產品點子拆成範圍明確、可平行的寫碼工作，同時把架構方向與品質判斷留給人
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/-QFHIoCo-Ko-ai-coding-workflow
published: 2026-04-24
tags:
  - coding-agent
  - context-engineering
---

> [影片](https://www.youtube.com/watch?v=-QFHIoCo-Ko)，上架日以台灣時間計。場次：AI Engineer Europe 2026（2026-04-08 至 2026-04-10）。AI Engineer 官方閱讀頁由 defuddle 轉存，重點條列、第 01 節、第 02 節、第 03 節、第 04 節、第 05 節與 Related talks 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://assets.ai.engineer/sites/aiecode2025/knowledge-corpus/objects/sha256/b4/b4009cdf044036b6390b4ba9b2bcbcf4f8b32d9fc45fa6a9f3fcd30fac39ad33.json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/-QFHIoCo-Ko/hqdefault.jpg)

## Slide chapters

130 slide and demo groups · Timestamps are approximate.

![AI Engineer Europe logo on a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/8ff101b24c02f7e85087bb029657bc6eb7970e19474b26755f1442a0c085f7c6.webp)

AI Engineer Europe 0:00 The recording opens with the AI Engineer Europe logo.

![Google DeepMind is named as presenting sponsor.](https://assets.ai.engineer/sites/aiecode2025/sha256/64dbbd38edf0b5a4413ca31c774c8fb0166787f0a3874001d145da8aa6240660.webp)

Presenting Sponsor 0:05 Google DeepMind is the presenting sponsor.

![Braintrust, WorkOS and OpenAI are named as platinum sponsors.](https://assets.ai.engineer/sites/aiecode2025/sha256/8b22ec5d947ce6f960d136a7491025317b4872108a309959ae827dcebef0940b.webp)

Platinum Sponsors 0:10 Braintrust, WorkOS and OpenAI are platinum sponsors.

![A diagram divides a bar into smart and dumb zones near a proposed 40% boundary, above four bars of different lengths.](https://assets.ai.engineer/sites/aiecode2025/sha256/abb37777df19305934c6f9cce3ce55d3755a68efb997c9e6feee45bbd565902e.webp)

Smart Zone / Dumb Zone 3:19 Pocock argues that LLM decisions worsen as context grows. He suggests sizing tasks to stay in the smart zone, with a rough boundary around 100K tokens.

![Four planned phases each receive the requirements and plan, then run separately in the smart zone.](https://assets.ai.engineer/sites/aiecode2025/sha256/e9f37b8018ff8315291cc052797350274b798cacf1ec9965e480745735b06f60.webp)

HITL Multi-Phase Plans 5:53 Pocock breaks a large task into four phases, supplying the requirements and plan each time and clearing the context so each phase can work in the smart zone.

![A requirements document and plan feed a phase-N executor; an arrow continues beyond the visible diagram.](https://assets.ai.engineer/sites/aiecode2025/sha256/a63e4e36f5f1b2b535cdbe9b59694e8b86172ddcd80d91b9d7de874f3436be65.webp)

AFK Multi-Phase Plans 6:28 The executor receives the requirements and plan, then loops through each phase until the plan is complete.

![A requirements document and a request to make a small change feed an agent in an autonomous loop.](https://assets.ai.engineer/sites/aiecode2025/sha256/3a2a6c47d3b642b317e4a70b217b6e2bae3fef8b631b1378cd549382802ddc21.webp)

Ralph 7:01 Ralph gives an agent a PRD describing the destination and repeatedly asks it to make a small change toward it. Pocock prefers more structure.

![A context bar with several colored blocks becomes a bar containing only the first block; a second comparison is partially offscreen.](https://assets.ai.engineer/sites/aiecode2025/sha256/fe71c891394878e25b6f45dee8f2603b11eb96c593e607e7d2b5b7318d492383.webp)

Clearing Context 7:51 Clearing context removes the exploration, implementation and testing history, returning the session to its system prompt. A partially visible comparison shows the colored blocks compressed.

![A coding assistant asks how to turn an XML course plan into Markdown.](https://assets.ai.engineer/sites/aiecode2025/sha256/8340618521e04dd2cf84ae9d72a36081ee59c7c8ebcd55628f11794582b7b078.webp)

Converting a course plan to Markdown 9:15 In Claude Code, Pocock asks the grill-me skill to turn an XML course plan into Markdown. It asks about the outline, numbering and descriptions; he chooses simple numbering and types B for dropping descriptions.

![The assistant asks whether to retain lesson descriptions, with a token counter below.](https://assets.ai.engineer/sites/aiecode2025/sha256/79844a21d99876e70f2eaca2d4f3e612ad644e441d4443016e69a5e892aa98af.webp)

Planning choices and token count 9:34 As Claude asks about the Markdown plan, Pocock points to the 24.4k token status line to track how close the session is to what he calls the “dumb zone.”

![The terminal shows the compaction command and a conversation-compacting status.](https://assets.ai.engineer/sites/aiecode2025/sha256/da85743df6e908df9df59f3186e6ab47e4b00009e915a802dd1b62dcb6e96698.webp)

Compacting the conversation 10:15 Pocock runs /compact to squeeze the conversation into a smaller space; the terminal shows compaction in progress.

![A diagram shows colored conversation elements compressed into a smaller space.](https://assets.ai.engineer/sites/aiecode2025/sha256/9e50f721d436728ff8e4624cf48526b847ab3e1f78d0a07042f5a3d5540c8e57.webp)

Compacting 10:24 Compacting turns session information into a shorter written history. The diagram shows conversation elements shrinking; Pocock prefers clearing the session to return to the same starting state.

![Cadence homepage with a course browsing button and platform statistics.](https://assets.ai.engineer/sites/aiecode2025/sha256/61c77578b7bb473fff06ab8526d4d807b0a49e65b2367521f965a944e036d92a.webp)

Cadence homepage 11:50 Matt introduces Cadence, a course management platform where he plans to take a feature from idea to PRD and implementation. The homepage shows two available courses and five categories.

![Exercise page instructing users to invoke the Grill Me skill in an agent conversation.](https://assets.ai.engineer/sites/aiecode2025/sha256/496370b1d0a70d6b2dd80957d4acb706023d3e84273347646a4bbdee649903a9.webp)

Invoke the Grill Me skill 12:23 Type /grill-me in an agent conversation to load the skill and start clarifying questions. Pocock introduces it as a way to reduce misalignment when working with AI.

![Editor displaying workshop sections and lessons alongside the repository file list.](https://assets.ai.engineer/sites/aiecode2025/sha256/466374cc63c457f0aac1df5fde1b42fea6f093485bb164964a0d2aae46060df8.webp)

Workshop course plan 13:59 The course plan places Grill Me in the planning section, where it turns a basic idea into something real. Pocock points to a client brief proposing gamification to address student drop-off.

![Client brief requesting points, levels, streaks and quiz incentives while keeping progress private.](https://assets.ai.engineer/sites/aiecode2025/sha256/31174b7bfbca67115e92ce9afbb244607de5b2fa1109688555fd90108a1ee6cd.webp)

Cadence gamification brief 14:08 A student finished 40 lessons and had nothing to show for it. Cadence’s VP of Product asks for points, levels, streaks and quiz incentives to make progress visible. Each student’s progress should stay private, with no leaderboards.

![The Grill Me skill asks for one question at a time, recommended answers, and codebase exploration where applicable.](https://assets.ai.engineer/sites/aiecode2025/sha256/35aabff082cba2eafd3ec56032f27f56d6493a14d06d6116f5e16416aca39a3c.webp)

Grill Me skill instructions 16:16 Grill Me turns planning into an interview. The agent works through dependent decisions one question at a time, recommends an answer for each and checks the codebase for anything it can resolve on its own.

![Claude Code reports exploring the learning platform and asks what actions should earn points.](https://assets.ai.engineer/sites/aiecode2025/sha256/49956e980c5eb3c94a371c00d8a2e71ae690edbcd2fb777326bea3a114bdead6.webp)

Exploring the client brief 17:40 Pocock runs /grill-me on the brief. An Explore sub-agent spends 93.7k tokens inspecting the codebase and reports back that Cadence already tracks lessons and quiz scores. Claude opens with the missing decision: which actions earn points, and how many?

![A terminal summarizes the learning platform and lists lesson completion, quiz passing, and video watching as tracked actions.](https://assets.ai.engineer/sites/aiecode2025/sha256/5cd1cd777d0fd14e292b8993ddc4645f56574c96fd0c61027d0c6e05cc6136ff.webp)

Grill Me points-economy discussion 18:34 The Explore sub-agent returns a summary of three activities Cadence already tracks. Claude proposes rewarding two of them, lesson completion and passing quizzes. A student could earn credit for video playback simply by letting it run.

![A terminal recommends 10 points for completing a lesson and 25 for passing a quiz, with a 10-point bonus for scores of at least 90%.](https://assets.ai.engineer/sites/aiecode2025/sha256/897649b82b8ec05717cf97c8843603b0f4066c518d67b7125ee0889800ef57d2.webp)

Points recommendation 18:44 Grill Me pairs its first question with a concrete proposal. Give 10 points for completing a lesson, 25 for passing a quiz and 10 extra for scoring at least 90%. Pocock agrees with leaving video playback out because it’s easy to game.

![A terminal recommends backfilling points for completed lessons and passed quizzes; the user answers yes.](https://assets.ai.engineer/sites/aiecode2025/sha256/8f438709957cb7f9c002ab87d885d43966c375fbeab87611b66b08119f3c6770.webp)

Grill-me gamification discussion 20:25 Pocock accepts the points proposal. Claude then asks whether past work should count. Using existing lesson and quiz records would give a student who finished 40 lessons at least 400 points on day one. Pocock says yes to retroactive credit.

![A terminal proposes lesson completion as streak activity, UTC calendar days, and streak storage; the user answers yes.](https://assets.ai.engineer/sites/aiecode2025/sha256/c4ed76f3070003fa4bc3eb4ea28c7f95362388703f0f2c4243ed7af7dff04bc5.webp)

Streak rules 22:04 Pocock accepts a simple streak rule. Students must complete at least one lesson per UTC calendar day. Viewing alone won’t count. Claude proposes storing each student’s current streak, longest streak and last activity date, leaving local time zones for later.

![Audience questions about the grill-me skill, TypeScript, and metaprompting.](https://assets.ai.engineer/sites/aiecode2025/sha256/4632550a337041d49f2105b724689e971f91557091be8a45b3af369a596a8bc1.webp)

Audience Q&A 22:39 Pocock invites anyone sitting out the exercise to vote on Slido. One upvote moves the question about whether developers or product owners should use grill-me ahead of a question about TypeScript expertise.

![An AI recommends keeping streaks separate from points; the presenter chooses standalone streaks.](https://assets.ai.engineer/sites/aiecode2025/sha256/78fd3545cd792e5fb5ef1d1284707dd23c563171488744e088ea0774ff80c727.webp)

Streaks and points 23:00 Claude recommends keeping streaks separate from points so a working parent who completes three lessons on Saturday doesn’t lose out to someone who studies daily. Pocock chooses standalone streaks.

![An AI recommends showing gamification progress on the dashboard and feedback in the lesson viewer.](https://assets.ai.engineer/sites/aiecode2025/sha256/a823bb9d44e028f984524e763aec7d218204ea4908be3a6c3bccb482960fc4d5.webp)

Where gamification appears 23:12 Claude proposes a dashboard card for points, level progress and streaks. In the lesson viewer, a brief notification would show +10 points for completing a lesson or +25 for passing a quiz, leaving the rest of the screen clear.

![The presenter responds to the gamification placement question with Dashboard.](https://assets.ai.engineer/sites/aiecode2025/sha256/ab9d8b64f536f3bac3cba08a302943bc89473e1e9c85dbec7c6c07e501b5c1a5.webp)

Dashboard choice 23:17 Claude suggests showing accumulated progress on the dashboard and individual point awards in the lesson viewer. Pocock replies “Dashboard”, leaving the lesson notifications unconfirmed.

![A Q&A screen highlights a question comparing planning frameworks with the grill-me skill.](https://assets.ai.engineer/sites/aiecode2025/sha256/5061be87354f3b87328b4f356faa1b2ad586ed252edcfd8b26dc68a948ce95f9.webp)

Audience Q&A: planning tools 23:26 The top Slido question asks whether Spec Kit, OpenSpec or Taskmaster offer useful structure or just more words than grill-me. Pocock says the tools are changing fast and advises teams to keep control of their planning process.

![A Q&A screen highlights a question about whether developers or product owners should use the grill-me skill.](https://assets.ai.engineer/sites/aiecode2025/sha256/ea88f39d4a852d9ae1b20a48a1f6d1783f9f1a0d5e17d1abb2b7564be748c515.webp)

Q&A: Who should use grill-me? 25:03 An attendee asks who should use grill-me when its questions call for a product owner’s judgment. Pocock brings up pair programming with AI, where the model acts as a third participant who keeps asking both people questions.

![A terminal compares an aggregate table with an event log and recommends the event log.](https://assets.ai.engineer/sites/aiecode2025/sha256/ada7766d3cd1c48d1b3b98f785f244ab043b00500dfb383039ed7a904a01aefd.webp)

Choosing how to store points 27:11 Claude recommends logging each point award over storing a running total per student. The team could backfill the log from existing lesson and quiz records. The dashboard would sum each student’s points from the log.

![A coding assistant recommends an event log for points and is processing a request for more recommendations.](https://assets.ai.engineer/sites/aiecode2025/sha256/82a3df1b6106568a0c6d0633e4c6e514d4d6b586798f8ea47e60ca43952cd0e6.webp)

Requesting further recommendations 27:30 Claude recommends logging each points award so the team can trace a student’s total. With the workshop underway, Pocock asks Claude to propose answers to the remaining design questions in one batch. Claude starts thinking.

![A Q&A screen shows questions about non-developers coding, the question interface, and preserving a grilling conversation.](https://assets.ai.engineer/sites/aiecode2025/sha256/869fecc14b73f261287c1b646af59454cfa76a278be162990af14c43635c83f3.webp)

Audience questions 27:38 Pocock leaves the highlighted question about PMs vibe coding for later and turns to why he skips Claude Code’s question UI during /grill-me. Attendees also ask when to stop the interview and how to reuse the conversation.

![The assistant lists recommendations covering notifications, migration, testing, and the admin interface.](https://assets.ai.engineer/sites/aiecode2025/sha256/84069e020a25931b3aba49b74db622d794b979a8b735e014267a4ddf77fd28dc.webp)

Completed grilling recommendations 30:04 Claude answers 22 of its own design questions, then asks Pocock which recommendations to change. The last four keep streaks and levels on the dashboard, add two tables in one migration, specify edge-case tests and leave out an admin UI.

![A workshop page describes five steps in the write-a-PRD skill.](https://assets.ai.engineer/sites/aiecode2025/sha256/ec41e90704f4ba2f4f8ea3ca6aa410d02b0d1833534ab4e2da59ec4ac365221e.webp)

Write-a-PRD skill 31:10 The workshop introduces /write-a-prd as a way to capture the design discussion. The skill asks about the problem, checks the repo, interviews the user and sketches the modules before saving a product requirements document to issues/prd.md.

![The write-a-PRD command is entered below the completed grilling recommendations.](https://assets.ai.engineer/sites/aiecode2025/sha256/3278fdedd17a22788b888d96e026213dbfcbd2124678aabef429c11516f3a9af.webp)

Entering the PRD command 31:18 Pocock types /write-a-prd directly below Claude’s recommendations, keeping the design discussion in the same conversation. He prefers to run /grill-me first, though the PRD skill can start on its own.

![Editor showing the PRD skill description and steps for gathering requirements, exploring the repository, and interviewing the user.](https://assets.ai.engineer/sites/aiecode2025/sha256/7f9fcb12f644f4daabb97c3e51f6c9f7b0491edd168b3b8a33c7800480259ed4.webp)

Writing a PRD: Skill Overview 31:26 Pocock opens the instructions behind /write-a-prd. The skill can gather the problem description, check the user’s assumptions against the repo and interview them about unresolved decisions. It can skip steps the earlier discussion already covered.

![Editor highlighting the interview step, followed by guidance to sketch modules with simple, testable interfaces.](https://assets.ai.engineer/sites/aiecode2025/sha256/d70112d861f03458395f3c3710de7c3511e186f5a18859633e820d1d29b78ed9.webp)

Interviewing and Designing Modules 31:47 Pocock highlights the interview step. Claude should work through dependent decisions one at a time until both sides understand the plan. Then it should look for modules that pack substantial functionality behind a simple interface and can be tested in isolation.

![Editor showing a PRD template with problem statement, solution, and user story sections.](https://assets.ai.engineer/sites/aiecode2025/sha256/d5cd68f74175a2ea5be094d01701eb27b0cc88a9e0004ed4dc46030c1ccbf482.webp)

PRD Template: Problem and Solution 31:54 The PRD template describes both the problem and the solution from the user’s perspective. Each numbered story then connects an actor, a feature and its benefit. The skill writes the document locally to issues/prd.md and explicitly rules out filing a GitHub issue.

![A PRD skill template lists testing decisions, out-of-scope items, and further notes.](https://assets.ai.engineer/sites/aiecode2025/sha256/48f24d57711b979362ad3ce45a151cbd5e8c1acec5eaebd173efca1e432da32b.webp)

PRD Template 32:24 The PRD template asks for a numbered list of user stories covering the whole feature. Each story names the user, what they want and why. Separate sections capture implementation decisions, what to test and what falls outside the scope.

![A terminal proposes lesson and dashboard changes and recommends testing the gamification service.](https://assets.ai.engineer/sites/aiecode2025/sha256/1e4730c8e03748348151c6ffb36377d0cef2a80f2948f37f1ab0e5e97b540700.webp)

Proposed Changes and Testing 32:35 Claude proposes awarding points after a lesson completion or recorded quiz attempt and showing progress on the dashboard. It asks Matt to confirm whether tests should cover only the gamification service, where the scoring and streak rules live.

![A terminal lists a gamification service, database additions, and changes to progress, lesson, and dashboard modules.](https://assets.ai.engineer/sites/aiecode2025/sha256/b367bd2645eb3ca6df1865035478e2850c02d373d188ceb3b0002f77b8429254.webp)

Proposed Gamification Modules 32:42 Claude maps the feature onto five parts of the codebase. A new service would handle points, levels and streaks, backed by two new tables. Existing lesson and quiz flows would call the service, and the dashboard would display the results.

![The terminal shows proposed module changes and asks whether to test only the gamification service.](https://assets.ai.engineer/sites/aiecode2025/sha256/cedc275b86a72381a68aa1ca591462a0d51c6962102222d60671262272375262.webp)

Reviewing the Testing Recommendation 33:25 Claude recommends testing only the gamification service. That’s where points are calculated, streak edge cases arise and repeated backfills could double-count points. The other changes mostly connect existing code to the service.

![An assistant recommends testing the gamification service; the user agrees and the assistant begins writing the PRD.](https://assets.ai.engineer/sites/aiecode2025/sha256/d68492978a025f86a7a5b6ee42f190e17697c2b0a5a6bdf6f1f1cf3a98ba0542.webp)

Confirming the Gamification Proposal 33:46 Matt approves the proposed modules and the plan to test only the gamification service. Claude checks the project’s issues and plans directories before writing the PRD. For this workshop, Matt keeps the PRD in the local issues directory.

![A public GitHub repository page showing its files and repository navigation.](https://assets.ai.engineer/sites/aiecode2025/sha256/e8d5d0510c414e7d82d20d257cbc1a19ec0a3f1d1f37eeedc96db754b1211e7c.webp)

Course video manager repository 34:12 Matt opens the public GitHub repository for the app he uses to record course videos. It’s his example of how he usually organizes work, keeping PRDs and implementation tasks together in GitHub Issues.

![A GitHub list of closed issues, including publishing and performance work.](https://assets.ai.engineer/sites/aiecode2025/sha256/efa188c80307ca0bb160d0a273401b8265d29ae4921605a42336307228c32180.webp)

Repository issue history 34:33 Matt says the repository has 744 closed issues spanning PRDs and implementation work. The list shows how the work breaks down. A proposal to replace AI Hero with blog publishing sits alongside separate tasks for committing MDX and uploading video to SproutVideo.

![A PRD template specifies testing decisions, out-of-scope items, and further notes.](https://assets.ai.engineer/sites/aiecode2025/sha256/be18bffe787b0b40696bfcf300bcf3903f00f2ab665aa9a4b8b66bcb8cb07398.webp)

PRD template testing and scope 34:47 The template asks which modules to test, which existing tests to follow and what behavior users can observe. It also asks authors to spell out exclusions and leave out file paths and code snippets that could quickly go stale.

![A gamification specification showing the streaks data model and service methods.](https://assets.ai.engineer/sites/aiecode2025/sha256/50a33cfb4fd69fe7b9f48163e8f4c0fc5e50970c5c196e0f366153ca3098d21d.webp)

Gamification PRD 35:04 Pocock turns the grilling session into a PRD for Cadence. One student story asks for an incentive to try quizzes. The proposed service awards 10 points per lesson, 25 per quiz pass and 10 extra for a score of 90% or higher.

![A Q&A screen highlights a question about the speaker's preferred coding tool.](https://assets.ai.engineer/sites/aiecode2025/sha256/1f9a7c150c96942fcdbe2df3afcb53aa675f7814038e609dbebe66e313a1b8ac.webp)

Q&A: Coding tool preferences 36:17 Asked which coding tool he actually likes, Pocock borrows a joke about democracy. Claude Code is the worst option until he considers all the alternatives.

![A Q&A screen highlights a question about how deeply developers need to understand TypeScript.](https://assets.ai.engineer/sites/aiecode2025/sha256/47e69a804a9851396110d0c12f9371cf4101826790791ca82c6dd8130c0800bb.webp)

Q&A: Understanding TypeScript 36:39 If an agent can fix TypeScript errors, why learn the language deeply? Pocock argues that a poor codebase leads to poor agent output. Developers who understand their code and tools can get more out of AI.

![A Q&A screen highlights a question about using a million-token context window.](https://assets.ai.engineer/sites/aiecode2025/sha256/3de72b1e793c319ac19c009a0b77b5abc8fd06846cc95cf48c6269d0804aa958.webp)

Q&A: Large context windows 37:24 Oleg asks whether it’s worth using all 1M tokens now that he’s seeing less degradation late in a session. Pocock recorded his Claude Code course with a 200K window. The 1M window was announced the day he launched it.

![A diagram divides an expanded context window into smart and dumb zones, marking the division at 100K.](https://assets.ai.engineer/sites/aiecode2025/sha256/fd9cf3adc7bc39ab4d8403fafa291e949d1df85a58c24690753ba590771992bc.webp)

Smart zone and dumb zone 37:56 Pocock estimates that the first 100K tokens are the smart zone for coding. Examples #1 and #2 fit inside it. #3 and #4 extend past the dotted line, where he finds long context more useful for retrieval than for coding.

![A terminal summarizes the PRD’s user stories, implementation decisions, tests, and exclusions.](https://assets.ai.engineer/sites/aiecode2025/sha256/e50b0b1bd515f2df1d4998eeb1323ccfc0152e4c9155a7fac273feab799bc7f1.webp)

Gamification PRD summary 39:35 Claude reports writing a PRD with 18 user stories and 12 test cases. Pocock now has a destination for the project. His next question is how to split the work so each coding session stays within the smart zone.

![A terminal shows the PRD summary and a command to turn the PRD into issues.](https://assets.ai.engineer/sites/aiecode2025/sha256/357bc648becead9b70c975712371b6a71d758cbe5294197897b977dca132d828.webp)

Turn the PRD into issues 40:09 Pocock runs /prd-to-issues to turn the PRD into tickets for a Kanban board. The idea is to make dependencies explicit so it’s clear which tasks can start and which have to wait.

![A terminal lists gamification tasks, with the dependencies for wiring points and streaks highlighted.](https://assets.ai.engineer/sites/aiecode2025/sha256/e79a88862e2de01cc788cb678d7a42f3c49a5b3b6f5792ae172c6b3126a504f2.webp)

Proposed gamification task slices 41:04 Claude proposes five tasks. An agent can start the points service immediately. Streak tracking and retroactive backfill each depend on that service. Wiring rewards into lessons and quizzes has to wait for both the points service and streak tracking.

![A terminal lists retroactive points backfill and a dashboard gamification stats card.](https://assets.ai.engineer/sites/aiecode2025/sha256/802174264d1a887b2f9a9b60bf164afa24baeb669457cf678755fe138e93df9c.webp)

Backfill and dashboard tasks 41:13 The proposed backfill can start after issue #1, but the dashboard card has to wait for all four earlier issues. Pocock reviews the AI’s proposed dependencies before handing off the work.

![A diagram stacks database, API, and frontend layers; the next section is partly visible below.](https://assets.ai.engineer/sites/aiecode2025/sha256/b5ac7ac6807a542d45b0c759da871be1d8c3abccd8e95f86ee16a7b9821e8fcf.webp)

Systems have layers 41:59 The diagram stacks a database, an API and a frontend. Pocock explains that these layers can run in different places or represent separate modules within the same system.

![An editor search lists service files over a gamification data model.](https://assets.ai.engineer/sites/aiecode2025/sha256/7b1f25c8ab5c3aae60536a24d8253271534177cc0875886f94e8e1ee74d53ddc.webp)

Services in the codebase 42:37 Pocock searches for service in the workshop codebase. The quiz, team, user and other services depend on one another, illustrating how a single application can have internal layers of its own.

![Three colored phases run horizontally across separate system layers.](https://assets.ai.engineer/sites/aiecode2025/sha256/5bab0f0265942e5b02ee5ada314b0833ea40b0a86432e8a250365d152a721d50.webp)

LLMs code horizontally 42:58 Pocock sees LLMs plan one whole layer per phase, starting with the database, then the API, then the frontend. That leaves the first test of whether all three work together until phase three.

![Four colored vertical phases cross three horizontal layers, illustrating early integration and feedback.](https://assets.ai.engineer/sites/aiecode2025/sha256/01a8dddc60446780f20903882f893b3b286709704f3f0b8e03a5afbcb6cc09d7.webp)

Use Tracer Bullets 43:48 Each of the four colored phases cuts through all three system layers. By building one narrow feature end to end, the AI can get feedback on the entire flow during the first phase.

![Editor displays PRD-to-issues instructions for creating complete, independently verifiable vertical slices.](https://assets.ai.engineer/sites/aiecode2025/sha256/83d6fa53410ab894ec45312bcef878bea0df2569ecd5ad0ee72ddd4be463ca8f.webp)

Draft Vertical Slices 44:27 Pocock’s PRD-to-issues skill asks the AI to make each issue small enough to demonstrate or verify on its own, with a complete path through the schema, API, UI and tests. It also distinguishes work that needs human input from work the AI can merge independently.

![Terminal shows a dashboard gamification issue dependent on four earlier issues and asks for feedback on the breakdown.](https://assets.ai.engineer/sites/aiecode2025/sha256/a99078dd5c55cfcb5a0716673383f93b6bccdf976fbdc920ada4ce7f17320799.webp)

Original Issue Breakdown 45:56 The AI puts the dashboard card fifth, behind four other issues. Pocock starts typing an objection to the first slice because he wants even the earliest service work to show something on the frontend.

![Terminal shows the submitted feedback that the first slice is too horizontal, while the assistant processes it.](https://assets.ai.engineer/sites/aiecode2025/sha256/bb8b7e41e38e07eac5191773535b4062d6669ba94a1e4db7686d0516751d6ee1.webp)

Feedback on the First Slice 46:09 Pocock submits one sentence, “The first slice is too horizontal”, to see whether the AI can infer the change he wants. The terminal shows the AI processing his feedback, with no revised breakdown yet.

![Terminal shows a retroactive points-backfill slice with dependencies and tests for correctness and idempotency.](https://assets.ai.engineer/sites/aiecode2025/sha256/2b604c25a37f77f6715967c62092904dfb89c313d2838dd60b2adffdc1b41a74.webp)

Revised Slice: Retroactive Backfill 46:18 The fourth proposed slice gives users credit for past lessons and quizzes when they load the dashboard. It depends on both points-awarding slices and includes tests to make sure rerunning the backfill doesn’t award points twice.

![Terminal shows a retroactive points backfill slice and the user's approval.](https://assets.ai.engineer/sites/aiecode2025/sha256/c582f65857cdd0b60d0822be4cec5cf454834fbf862c8660d9aed1ecfd926c05.webp)

Revised End-to-End Slices 46:59 Pocock approves four slices. The first takes a completed lesson all the way from a database entry to a dashboard showing points, level and progress. Quiz points and streaks build on it, and the backfill also depends on quiz points.

![Audience questions include one about Windows and another about when AI should stop asking questions.](https://assets.ai.engineer/sites/aiecode2025/sha256/f4e7fdf5cb5223115a26fe01d66369b2b2c112c6d89a7106d158eb592a68b817.webp)

Audience Q&A 47:18 Pocock opens Slido while the local issues are being created. The most popular question asks when he’ll stop using Windows. His answer is “Never.” He then turns to how an AI should decide when it’s asked enough questions.

![Audience Q&A highlights a question about setting a stopping point for AI questioning.](https://assets.ai.engineer/sites/aiecode2025/sha256/0179a51fa9b8fef91e952808d1a29f57bd4f8ecffc9b3c03d8755e5e6fe0de84.webp)

When should AI stop asking questions? 47:26 An attendee asks how to keep an AI interview from going on forever. Pocock suggests editing the skill itself. If the questioning gets too intense, tell the AI to ease up or give it explicit stopping points.

![Audience Q&A highlights a question about using an extremely concise writing instruction.](https://assets.ai.engineer/sites/aiecode2025/sha256/b597ee91acba77924bfd850843957bb94e928ba5e3c65f29c5e6adf6df26c1c3.webp)

Conciseness in AI plans 47:57 An attendee asks whether Pocock still tells AI to sacrifice grammar for brevity. He explains why he originally suggested putting that instruction in CLAUDE.md. It made the output of plan mode easier to read.

![VS Code shows instructions for reviewing issue slices and creating numbered issue files in dependency order.](https://assets.ai.engineer/sites/aiecode2025/sha256/b7a73451512239b10f9b4b96de0e5c6ae262700331eb0fdeced2d8110c3ee701.webp)

Reviewing the PRD-to-issues skill 48:15 The skill asks the user to check slice size, dependencies and which tasks need human involvement. Once the user approves, it writes numbered Markdown files locally, creating blockers first so later issues can reference their filenames.

![VS Code displays a short instruction asking for concise responses.](https://assets.ai.engineer/sites/aiecode2025/sha256/516f33d229358fdd96f9e7fc4d9bb2575622ec1ed822f1dcb82292abcf454e33.webp)

A concision instruction in CLAUDE.md 48:27 Pocock types the one-line instruction he used to make AI plans easier to skim. He’s since dropped it. He now prefers to have the model question him until they agree on the plan, so the final document can be as detailed as it needs to be.

![An audience Q&A page shows questions about changing roles, recording decisions, and technical debt.](https://assets.ai.engineer/sites/aiecode2025/sha256/55bd46511abde1af894fd094866eb4f17136a1f41601849b1e0f0dbc41d4bdbd.webp)

Audience questions 49:18 Asked how product management and other roles will converge, Pocock says he doesn’t know. Other attendees ask how to preserve rejected options and their rationale after a grilling session, and when to tackle debt across layers while building vertical slices.

![A coding assistant loads the PRD-to-issues skill and says it will write four slices as local Markdown files.](https://assets.ai.engineer/sites/aiecode2025/sha256/b022a43136d3580fe6a013f2c3bdafa141d08ee8cacf4530c812e565e2a7c41a.webp)

Creating local issue files 52:22 Pocock redirects the assistant to local Markdown files. It loads the PRD-to-issues skill and says it will write four agreed slices for a later implementation loop.

![Workflow from idea through optional research and prototyping, PRD, Kanban, implementation, and QA.](https://assets.ai.engineer/sites/aiecode2025/sha256/32cde72eb59d45aaa77691ae3b5a2bffa650ccab793e9d966a9db1039671e571.webp)

Idea-to-implementation workflow 52:46 Human-reviewed planning turns an idea into a PRD and a Kanban backlog. An agent then works through the tickets, followed by human QA; research and prototyping are optional.

![Shell script collects issue files, recent commits, and a prompt before invoking a coding agent.](https://assets.ai.engineer/sites/aiecode2025/sha256/cd9821a70079dc4b31393958224f8f15f93a7efeb78b4761927748fcdd9b737e.webp)

Single-run agent script 54:26 Pocock’s once.sh script loads the entire Markdown issue backlog, the five most recent Git commits and a prompt into one Claude session. He can watch a single run and adjust the prompt before automating the loop.

![Shell loop runs a coding agent in a Docker sandbox and checks its result for completion.](https://assets.ai.engineer/sites/aiecode2025/sha256/2aa2b1ad262ac9db3cca6822b9e8d2f2b63bb37f37ad922777cd2abfe250f34c.webp)

AFK agent loop 55:16 Each iteration reloads the issues, recent commits and prompt, then runs Claude in a Docker sandbox. The script streams the output and checks the final result for a NO MORE TASKS marker so it can stop before reaching the iteration limit.

![Editor showing task priorities and an explanation of tracer bullets.](https://assets.ai.engineer/sites/aiecode2025/sha256/09d77f8c8312bcf3757b6df797ad8602251dafff5323c5678525e79d7d35ee43.webp)

AFK task selection prompt 56:19 The prompt directs the agent to review issues and recent commits, work only on AFK tasks, and prioritize critical fixes and development infrastructure before tracer bullets for new features.

![Editor showing five task priorities and a summary of the tracer-bullet approach.](https://assets.ai.engineer/sites/aiecode2025/sha256/f1233fd026f0350398a32bf2fc1185cf902c3730c68c236e7a3a2c5b0709857d.webp)

Complete task priority list 56:54 The Ralph prompt prioritizes critical bug fixes and infrastructure before new features. It asks for a small end-to-end tracer bullet to test a feature before expanding it. One coding agent runs at a time.

![Editor showing instructions to explore the repository, use TDD, run checks, and document a commit.](https://assets.ai.engineer/sites/aiecode2025/sha256/8cd545a232091fc00d9c2b74fa737db5205837a3fa692aed611807eb07125c57.webp)

Implementation and feedback workflow 57:17 The prompt tells the agent to explore the repo, use TDD, and run tests and type checking before committing. The commit message must include decisions, changed files, and blockers or notes for the next iteration.

![Editor showing test and type-check commands, commit guidance, and an instruction to move completed issues.](https://assets.ai.engineer/sites/aiecode2025/sha256/1c67af16693557214ba606f8f24238d0edc027737a1af36e84e0d9c681f22880.webp)

Feedback, commits, and issue status 57:26 The prompt calls for tests and type-checking before a commit documenting decisions, changed files, and blockers or notes for the next iteration. Completed issue files move to issues/done/.

![A terminal shows a single-task instruction and an agent beginning to explore the repository.](https://assets.ai.engineer/sites/aiecode2025/sha256/823cd236d1ccee15d7c090b5f8455c5cdeba22e1668d432ff6188735555c8fdb.webp)

Running the single-task agent 57:55 Matt runs./ralph/once.sh, launching Claude with the prompt and issues. The agent is instructed to work on a single task and begins exploring the repository.

![The terminal shows the agent running repository searches and reading a package file.](https://assets.ai.engineer/sites/aiecode2025/sha256/3e32c705e66c4becfd177f7089b09643aef03879139071db0bc1c1bd2dd5ba82.webp)

Agent explores the repository 58:05 Claude searches the repository and reads package.json while Pocock opens a Q&A about his AI coding setup.

![An audience question asks how rejected decisions and their rationales are retained after a discussion.](https://assets.ai.engineer/sites/aiecode2025/sha256/523ba2edaa943ac98f35f446d6a67267eb257d0dd25188e5319fb090ae4f1849.webp)

Recording rejected decisions 58:24 Pocock points to the PRD’s out-of-scope section to record what the work will not tackle, helping define done.

![Editor showing testing decisions, out-of-scope, and further-notes sections of a PRD template.](https://assets.ai.engineer/sites/aiecode2025/sha256/a6f30e45b3c74137513a58ef53d3971fbc887a756f63803237abe6e01fe2e410.webp)

Finding and reviewing the PRD skill 58:37 Pocock opens the write-a-prd skill and points to its Out of Scope section for recording what a PRD will not tackle, helping define when the work is done.

![Audience Q&A list with questions about frontend workflow, agent review, and project knowledge.](https://assets.ai.engineer/sites/aiecode2025/sha256/0e628df4459d14c8c62d9f64c49dd002a4da9c49fb0e619708f00204c1169f4e.webp)

Audience questions 58:49 Matt defers the frontend workflow question while the Q&A list raises code review, parallel agents, project knowledge, and issue tracking.

![Audience Q&A list highlighting a question about code review and parallel agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/ac89ad55bd9743739d9d70d6c1f1dcc47e33991cea003e9199312b99799e4917.webp)

Reviewing agent-generated code 58:58 Pocock separates the audience question into review capacity and parallel agents. He says he does not think the extra code review can be avoided.

![Editor terminal listing gamification tasks and identifying an unblocked first task.](https://assets.ai.engineer/sites/aiecode2025/sha256/7078bf363e9f1ea0af51e542b797ae7c0d0c590ef26d9859186719a3b6b4a87b.webp)

Agent assesses implementation tasks 1:05:23 The agent picks issue 002, lesson points and a dashboard, as the unblocked first slice, then inspects tests and routes. Pocock recommends an automated code review before human QA.

![A note about a markdown specification above a long outlined bar containing two smaller outlines.](https://assets.ai.engineer/sites/aiecode2025/sha256/332446ee1e546357209da00a830ef9106a622240580218348bea27bd127c5ef0.webp)

Initial implementation and review diagram 1:05:51 The long block represents implementation and the short one that follows represents review in the same context window. Pocock recommends clearing the context before review so the reviewer starts in the “smart zone.”

![Two outlined rows contain colored blocks on a diagram canvas.](https://assets.ai.engineer/sites/aiecode2025/sha256/f750d31a8731f737662e1c510ae3b578ef2b8f9f19d63c2821fa31fd27b0d62e.webp)

Implementation and review diagram 1:06:20 The long yellow implementation block pushes the purple review block late into the same context window. Pocock draws the review again at the start of a fresh window, where he expects the model to reason more effectively.

![A terminal announces a test that awards points for completing a lesson.](https://assets.ai.engineer/sites/aiecode2025/sha256/7867f041a29a8b255b9c492f8256224947d29f7cd722157cbfdf09a113daf325.webp)

Starting the TDD cycle 1:06:36 After checking the database migration, Claude starts test-driven development with one concrete rule. Completing a lesson should award 10 points. That becomes the first test in the red-green-refactor cycle.

![A terminal shows a missing-module test failure and announces a minimal implementation.](https://assets.ai.engineer/sites/aiecode2025/sha256/1fad9bf480416d81af798078c65cac678b60db5ba542ecca12623f549a79234e.webp)

From red to green 1:06:52 Vitest fails because the gamification service doesn’t exist yet. Claude treats that missing import as the red step and moves on to writing the smallest implementation that could make the test pass. A passing run hasn’t appeared yet.

![A coding assistant writes a test for awarding 10 points when a lesson is completed.](https://assets.ai.engineer/sites/aiecode2025/sha256/c31e199599b07bcc83faf7529fc7acd981c23f8f7dba626327479472aa2ffcd2.webp)

Writing the first TDD test 1:07:27 Claude starts with one behavior to test before implementing the service. A completed lesson earns 10 points. It writes a 47-line Vitest file, sets up a test database in place of the app’s database and runs that file on its own.

![A completion summary appears beside a source-control panel listing changed files.](https://assets.ai.engineer/sites/aiecode2025/sha256/61401f228c2478175647e53f925edcd6335adf7a2a7d343c1c9de9cae48d679d.webp)

Completion and source-control changes 1:08:56 Pocock says issue 002 now has a commit he can test. Claude reports all 284 tests passing and a clean typecheck. Beside the summary, Source Control still lists six untracked files, including the three newly unblocked issues.

![A coding assistant summarizes lesson points, dashboard statistics, tests, and a clean typecheck.](https://assets.ai.engineer/sites/aiecode2025/sha256/9853cdb2c32cbb9db7f50b5b070a8d19aba77e5e4d75cb0759cb00de3ff63899.webp)

Lesson points implementation summary 1:09:11 Claude reports that issue 002 now awards points after lesson completion and prevents duplicate awards. The dashboard shows total points, the current level and progress toward the next one. All 284 tests passed, leaving Pocock ready to try the feature himself.

![The terminal shows test and typecheck commands and reports a type-narrowing error.](https://assets.ai.engineer/sites/aiecode2025/sha256/b66ec5150dd6614528a2fc6edbb9b5608b03d0759aa4a1325f47f66c1d3a75ec.webp)

Tests and typecheck feedback 1:09:44 All 284 tests pass, but TypeScript catches a problem with how the agent declared currentLevel. Pocock uses the two checks to show how automated feedback gives a coding agent a specific mistake to fix.

![Terminal summarizes the points service, level thresholds, dashboard integration, and passing tests.](https://assets.ai.engineer/sites/aiecode2025/sha256/eb3d45227e454d13da0cb6cac2e44aa0eb5653010906980329af1efba5053d6d.webp)

Gamification implementation and verification 1:11:03 The agent widens currentLevel to accept any entry in LEVEL\_THRESHOLDS. The typecheck and all 284 tests pass. Pocock points out that the six gamification tests mainly exercise the points service, leaving the front end for manual QA.

![The course application displays an unexpected error while loading a lesson.](https://assets.ai.engineer/sites/aiecode2025/sha256/d9669018832439f0f7f0be8d05fc0fb8756309ef3ff2f27af0e5f0fb9892691e.webp)

Lesson loading error 1:11:55 Testing as Emma Wilson, Pocock marks a TypeScript lesson complete. Cadence displays a generic lesson-loading error and offers two ways out, back to the course catalog or to her dashboard.

![The development terminal reports that the points-event table does not exist.](https://assets.ai.engineer/sites/aiecode2025/sha256/ad6ed4cfc7b72f4f18b215ab9a2a1c2a7098aca69d7b06a20da76ed361272f33.webp)

Missing points table 1:12:04 The development server reveals why completing the lesson failed. SQLite can’t find the point\_events table when awardPointsForLesson tries to insert a record. The stack trace leads back to line 33 of gamificationService.ts.

![A suspended coding session and a database push command appear beneath the implementation summary.](https://assets.ai.engineer/sites/aiecode2025/sha256/204de16b37a40d37df28e2c4fb1627b106cc296e9bc6ce4bb274e7df9a8523d4.webp)

Attempting a database update 1:12:08 Pocock suspends Claude Code and types npm db:push to address the missing points table. He’s unsure whether the project uses migrate or push. The terminal shows repeated interrupts and no confirmation that the database changed.

![An error page reports that it cannot read useContext from null, with a stack trace.](https://assets.ai.engineer/sites/aiecode2025/sha256/49c5a2fc23960883ee14f8a51ff8200579975f8aec9fe9f33fe4116fbde34ea6.webp)

Null-context application error 1:12:42 When Pocock reopens the project for manual QA, the app fails while trying to read useContext from null. The error page offers a Go Home button and shows a stack trace through useParams and the error boundary.

![A course catalog displays Node.js and TypeScript courses with progress indicators.](https://assets.ai.engineer/sites/aiecode2025/sha256/dd0781c2dc4991cbcef9cf4fa80da1fbdc441772064377decb858256e302459d.webp)

Course browsing demo 1:12:45 Back in Cadence, Emma Wilson’s catalog shows 10 of 20 Node.js lessons complete and 18 of 19 TypeScript lessons complete. Pocock explains why he keeps QA hands-on so he can judge the experience himself.

![A diagram lists idea, optional research and prototyping, PRD, Kanban, implementation, and QA or code review.](https://assets.ai.engineer/sites/aiecode2025/sha256/38299fced7a0ce30c15793046cf7684902d14dc31abbca152bd2994aa8d99c31.webp)

AI-assisted development workflow 1:13:12 Pocock turns an idea into a PRD, using research and prototypes when useful. He breaks the PRD into tickets with explicit dependencies, runs a coding agent through the board, then has a human check whether the result works as intended.

![A grid of empty outlined squares represents individual files.](https://assets.ai.engineer/sites/aiecode2025/sha256/e610a6ae37046b204b3ad3544f6b5f1a967cae38241f84a2fc5c05aaa331a5a4.webp)

A codebase as individual files 1:14:32 Each square represents a file. A file exports things that other files use, so even this orderly grid can hide a web of dependencies.

![Yellow arrows connect several squares in a grid representing files.](https://assets.ai.engineer/sites/aiecode2025/sha256/964c2ca81297868d0b4e4d510db4f10ddc8505c9affd1092cc34464c7a4d6d50.webp)

Dependencies between files 1:15:18 The yellow arrows trace dependencies across the grid. Pocock says an AI has to follow those links one by one. They also leave developers with a testing question. Should each file get its own test, or should related files be tested together?

![A file grid contains yellow dependency arrows and red outlines and arrows around selected squares.](https://assets.ai.engineer/sites/aiecode2025/sha256/609cb81657be8cd8701e769fc2512da1894f9ba59152fde425e36c301a1867bd.webp)

Testing boundaries in a network of files 1:15:31 One red-outlined file depends on two others, each inside its own test boundary. Testing the first file in isolation raises a practical question for Pocock. Do you mock both dependencies?

![Five large outlined modules with narrow interfaces; a dashed arrow points from one module toward another.](https://assets.ai.engineer/sites/aiecode2025/sha256/5edfdeb1a631d971193bd231498a687fb0e949872b934cdfbda3a0690e837380.webp)

Deep Modules and Dependencies 1:17:22 The narrow strip atop each large box represents a simple interface. The dashed arrow shows one module depending on another. A test around the upper-left module can exercise a lot of behavior through that small interface.

![A grid of small outlined modules with yellow and red dependency arrows and three red-highlighted modules.](https://assets.ai.engineer/sites/aiecode2025/sha256/4cfa98e8a08348f9d5b20d90cd9d879349628a8dae3a2167a376ba444494c743.webp)

Shallow Modules and Dependencies 1:17:55 Pocock returns to the grid of shallow modules, where one small file depends on two others. In his experience, AI tends to produce this kind of codebase unless you explicitly guide how it divides up the work.

![A PRD lists gamification service functions for awarding points, retrieving statistics, updating streaks, and backfilling points.](https://assets.ai.engineer/sites/aiecode2025/sha256/60a2e5c46c704b10ed8acf6f66999f710e48da7f2320289415726d01b1c88239.webp)

Gamification Service Interface 1:18:29 Pocock’s PRD puts five operations behind one testable Gamification Service. It owns the rules for lesson and quiz points, user stats, streaks and retroactive awards. The existing Progress Service just calls it after a lesson is complete.

![A PRD describes changes to the progress service, lesson route, and dashboard route and UI.](https://assets.ai.engineer/sites/aiecode2025/sha256/d59cbdaf030d312097cc347decca56871682727045b46be85fc226bb8b70c07c.webp)

Gamification Integration Points 1:18:45 Pocock walks through where the PRD calls for changes. Lesson completion triggers points and a streak update. Recording a quiz attempt triggers the quiz award call. The dashboard loads stats and backfills points for users with completed lessons but no point events.

![A dashed red boundary surrounds one large module, with a dependency arrow pointing toward it.](https://assets.ai.engineer/sites/aiecode2025/sha256/52488448df37917d85f30b798a6c1e85253756b8ee84a48c7b16e695c457446a.webp)

Testing a Deep Module 1:20:22 The dashed red test boundary encloses the entire upper-left module. Pocock checks how it behaves under specific conditions. That lets him delegate the implementation while keeping track of how the modules fit together.

![A grid of small boxes with arrows connecting several boxes.](https://assets.ai.engineer/sites/aiecode2025/sha256/6a8c794f8377d73255861e4375eaf58502b4fc58ca17353fe174d7f582311349.webp)

Small connected modules 1:21:15 One small module points to two others in the top row. The red arrows pick out those dependencies in a grid of 132 modules. Pocock asks how to reorganize a codebase like this into deeper modules.

![Several large outlined modules, with one highlighted and an arrow pointing toward it.](https://assets.ai.engineer/sites/aiecode2025/sha256/2904635949f7a3a5c5d3703678d7ae6a1ae2cf72cc8a5b58336b4db4a13feefc.webp)

Larger modules 1:21:20 Six large modules each have a narrow strip at the top representing the interface. A dashed arrow points into the largest module. Pocock’s goal is to put more implementation behind each interface while keeping the overall architecture easy to follow.

![An editor displays gamification implementation notes alongside a directory of skills.](https://assets.ai.engineer/sites/aiecode2025/sha256/7c6b8002aa749959c176a9f1f9921fd81b915f76c547326b664658f8cb63c844.webp)

Gamification implementation notes 1:21:26 Cadence’s plan keeps the progress service and lesson route thin. They call dedicated functions to award points and update streaks. Alongside the plan, Pocock locates the skill that will look for opportunities to deepen modules.

![A terminal shows an architecture skill starting to explore the codebase.](https://assets.ai.engineer/sites/aiecode2025/sha256/ae42d3de13228b138aedc6f4e3ca5ed8a80aa1591ec51c6650ade2ff8f07bfdd.webp)

Starting the architecture skill 1:21:41 Pocock clears the Claude Code session and runs /improve-codebase-architecture. Claude starts exploring the repository to understand its structure and look for places where a deeper module could help.

![Claude Code explores the application architecture in a terminal beneath a gamification specification.](https://assets.ai.engineer/sites/aiecode2025/sha256/f0300ee8a891cc70ffe5e02a2d4bfeca2d31c2eb66f40bc72ac5364aac5ee591.webp)

Exploring the codebase 1:22:00 Claude Code reads the database schema and entry point, then checks the route definitions and lists the services directory. The architecture skill is still gathering information about how the application fits together.

![Claude Code asks for approval to count lines in service test files.](https://assets.ai.engineer/sites/aiecode2025/sha256/84243d0dee50f45602d4525899e840746765e09f4af1ae7e87d1018147791d9e.webp)

Command approval prompt 1:22:26 Claude Code pauses to ask permission to count lines in the service test files. Pocock can approve this command once, allow future wc commands without another prompt, or decline.

![A coding agent requests approval to run a shell command while a gamification issue is open.](https://assets.ai.engineer/sites/aiecode2025/sha256/4356bbff26e22aa544147e4536a114ba9328d8d33610bb15e83ee476b56ec766.webp)

Exploring the codebase with Claude Code 1:22:39 Claude Code moves from service tests to route files, reads the instructor’s student-list route and asks permission to count lines across the TSX routes. Meanwhile, Pocock describes testing his video editor from a UI action through to the backend.

![An audience Q&A screen shows a question about Claude's auto mode and permission checks.](https://assets.ai.engineer/sites/aiecode2025/sha256/1a73d7f21a2834c6ee28a3dda7fea4d739a4d879b22bcc27bdef313b234524f3.webp)

Question about automatic permission handling 1:23:16 An audience member asks whether Claude’s Auto Mode could cut down on routine permission prompts. Pocock defers that question and turns to whether he keeps Markdown plans and issues for later reference.

![An audience Q&A screen highlights a question about keeping markdown plans and issues for later reference.](https://assets.ai.engineer/sites/aiecode2025/sha256/f5b87d746517d13d4d4d429e080e0f1543955e34357b5d0b276d46d2c958c2df.webp)

Question about retaining plans and issues 1:23:26 Once a feature ships, should its Markdown plans and issues stay in the repo? Pocock asks the audience who would keep the original PRD after implementing it.

![An audience Q&A screen shows a question about the Beads framework.](https://assets.ai.engineer/sites/aiecode2025/sha256/263cb8b1f4cac3e1188ab7c7ef67d7f0bc51c6ae0ca7d1c348707bb67c193638.webp)

Question about Beads 1:25:06 Asked about Steve Yegge’s Beads framework, Pocock says it looks like another way to manage Kanban boards and issues. His first impression is favorable, though he hasn’t tried it.

![Workflow phases from idea, research and prototype through PRD, Kanban, implementation and QA.](https://assets.ai.engineer/sites/aiecode2025/sha256/4ea3df2601081cc837732e5501e93ec443d9da2b3613ea990d155cc703899ff7.webp)

AI-assisted development phases 1:26:53 The PRD describes the destination. Kanban tickets break it into work a coding agent can tackle in a loop. Once the direction is clear, Pocock recommends spending more time on human QA than on polishing the PRD.

![A diagram editor shows two rows labeled Implementer, paired with Push and Pull.](https://assets.ai.engineer/sites/aiecode2025/sha256/60917d2419793e9c4d8f97ce7f69cf3097a1d8005f375e93d4a1b18acc4c276f.webp)

Implementer: push and pull 1:29:13 Pocock sketches two ways to supply coding standards. An implementer can pull them in when a question comes up. An automated reviewer should receive them up front so it can compare the code against them.

![A README describes a TypeScript library that runs coding agents in isolated containers and manages worktrees and merges.](https://assets.ai.engineer/sites/aiecode2025/sha256/016add2a0464db701709b052b480daaad9164108534ab2864a1e986406f4707d.webp)

Sandcastle overview 1:29:59 Pocock built Sandcastle to run coding agents unattended. A single TypeScript call creates a Git worktree and runs the agent in an isolated Docker container. Its commits stay on a branch that can be merged later.

![A README shows a command and TypeScript example for running an agent, followed by an API introduction.](https://assets.ai.engineer/sites/aiecode2025/sha256/9d97b374d34cca02edf988754e2d4606e5ba2b0a265d8ac7f3fa5065ff991506.webp)

Running a Sandcastle agent 1:30:11 The README shows how to launch a Sandcastle script with npx tsx. The script calls run() with Claude Code, selects Opus 4.6 and points the agent at a Markdown prompt. The same API can be used in scripts or CI pipelines.

![Code parses the planner output into issues and exits if there are none.](https://assets.ai.engineer/sites/aiecode2025/sha256/f421daeb3ba7b362a6a1939ac17bc9f4b74d6436b5b08496a875011d570c5444.webp)

Sandcastle planner orchestration 1:31:22 On each of up to 10 iterations, the planner checks the backlog for GitHub issues that can run in parallel. The script extracts a JSON plan containing each issue’s number, title and branch. An empty list ends the loop.

![Code creates a sandbox for each issue and runs an implementer with the issue details.](https://assets.ai.engineer/sites/aiecode2025/sha256/4591b12677e69973472e2d4840845b4235cde3643630abbfe0907411bff314df.webp)

Running the implementer 1:31:37 Sandcastle runs the selected issues in parallel, each in its own sandbox on its assigned branch. Each Sonnet 4.6 implementer gets the issue number, title and branch. Pocock says review follows only if the agent makes commits.

![Code runs a reviewer when the implementer produces commits.](https://assets.ai.engineer/sites/aiecode2025/sha256/392212e321dc7e6312dd1a4fab4dea42e00179512f3c4e705d0154a5d64279c1.webp)

Reviewing commits 1:31:45 The implementer’s commit count determines whether review runs. If it produces at least one commit, the same sandbox starts a reviewer with the issue number, title and branch.

![Code runs a merger agent with completed branches and issues.](https://assets.ai.engineer/sites/aiecode2025/sha256/29fdf20352df987a92360b3de2a814933bdd8ab2114518597c555a2faf741d94.webp)

Merging completed branches 1:31:57 If no branches produced commits, the loop skips the merge. Otherwise, one Sonnet agent gets the completed branches and their issues. Pocock asks it to merge them and fix any type errors or test failures that surface.

![Code runs a reviewer when the implementer produces commits.](https://assets.ai.engineer/sites/aiecode2025/sha256/e523c40c3310ee77d90e258b961d8e1f89fa25e31d5db7a86bb73540ce27c628.webp)

Reviewer configuration 1:32:27 Pocock would give the reviewer the coding standards up front and let the implementer look them up as needed. The Opus reviewer gets its own prompt file alongside the issue number, title and branch.

![Code configures an implementer and conditionally starts a reviewer.](https://assets.ai.engineer/sites/aiecode2025/sha256/533eb1dcf88cb58d1eeed3919edfe150c31fbf6133650888730508b9888dfe92.webp)

Implementer and reviewer 1:32:30 Pocock uses Sonnet to implement each issue and Opus to review the resulting commits. He reserves Opus for review because that’s where he wants the extra reasoning ability.

![Terminal output describes quiz scoring and gamification consolidation and duplicated lesson and module reordering logic.](https://assets.ai.engineer/sites/aiecode2025/sha256/fc2391cf9d5a56d3c62e6331a546607b4ea32c50adbfdf8bd487aa3b5ce75d9b.webp)

Architectural improvement candidates 1:33:19 Quiz and lesson completion both need to award points atomically. The architecture review proposes testing that behavior together against in-memory SQLite and flags the biggest coverage gap: the quiz scoring service has zero tests.

![Terminal output describes duplicated reordering logic and country validation spread across access-control layers.](https://assets.ai.engineer/sites/aiecode2025/sha256/4a1ca4ab626dd267f7cbcea67922456f66aa36321245e36e3659c645b5d4acdb.webp)

Reordering and access-control candidates 1:33:30 Lessons and modules duplicate the same position-shifting SQL. One shared test suite could replace about 200 lines of near-duplicate tests. The review also finds three places that check a user’s country for PPP access with slightly different rules.

![Diagram lists idea, optional research and prototype, PRD, Kanban, implementation, and QA or code review.](https://assets.ai.engineer/sites/aiecode2025/sha256/ddb89373c68c24b3ffbf3991a953ade76dc2ce76a4da861e7136eb2d0904f4e0.webp)

AI engineering workflow 1:34:09 Pocock starts with an idea, optionally researches or prototypes it, then writes a PRD. He breaks it into tickets with explicit dependencies so agents can tackle independent work in parallel. A human gets a QA plan to check the result.

Read the talk

## A Practical AI Coding Workflow: Human Alignment, Autonomous Implementation, and Relentless Feedback

![Selected presentation frame from Full Walkthrough: Workflow for AI Coding — Matt Pocock at 3169 seconds](https://ai.engineer/api/talk-essay-media/a39bc0a0b6c6b056ca691e66102922c42a91d6e7d6d8f18ac4d5700d3e893ced)

A Practical AI Coding Workflow: Human Alignment, Autonomous Implementation, and Relentless Feedback

Matt Pocock explains how to turn an ambiguous product idea into well-scoped, parallelizable coding work while keeping humans responsible for architectural direction, product judgment, and quality.

From a talk by [Matt Pocock](https://ai.engineer/speakers/matt-pocock)

At a glance

### Ideas worth remembering

- Keep coding tasks inside a practical **smart zone** by limiting context growth, resetting sessions predictably, and delegating expensive exploration to isolated subagents. [3:00](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=180s) [7:21](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=441s) [10:36](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=636s) [17:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1043s) [37:44](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2264s)
- Use **Grill Me** or an equivalent human-in-the-loop interview to resolve product ambiguity before summarizing the agreed destination in a PRD. [15:00](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=900s) [16:17](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=977s) [19:41](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1181s) [26:53](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1613s) [30:36](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1836s)
- Organize execution as dependency-aware **vertical slices** that deliver integrated feedback early and expose opportunities for safe parallel work. [40:42](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2442s) [43:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2603s) [45:54](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2754s) [49:20](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2960s) [50:30](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3030s)
- Automate implementation with **test-driven development**, fresh-context automated review, and explicit feedback loops, while keeping humans responsible for QA and code review. [59:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3563s) [1:04:58](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3898s) [1:06:05](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3965s) [1:07:27](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4047s) [1:09:47](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4187s) [1:12:19](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4339s)
- Prefer **deep modules** with small interfaces and meaningful behavioral tests so agents can work effectively without developers surrendering their architectural understanding. [1:15:46](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4546s) [1:16:52](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4612s) [1:18:17](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4697s) [1:19:43](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4783s) [1:22:14](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4934s)
- Treat plans as useful working artifacts rather than permanent truth: stale PRDs can create **doc rot**, and QA should continually feed new issues back into the implementation backlog. [1:23:16](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4996s) [1:24:28](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5068s) [1:34:10](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5650s)

01 [0:48 ↗](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=48s)

### Design the workflow around context limits and predictable resets

![Selected presentation frame from Full Walkthrough: Workflow for AI Coding — Matt Pocock at 602 seconds](https://ai.engineer/api/talk-essay-media/aab8d882d3dc476bc720d50e8b2844f1523f493020166779f8eff212c6f85a88)

Design the workflow around context limits and predictable resets

Matt Pocock’s central argument is that effective AI-assisted development depends less on abandoning established engineering practices than on applying them deliberately to a new collaborator. Task decomposition, shared understanding, architectural boundaries, testing, and review remain essential because coding agents have operational constraints that make undisciplined work especially fragile. [0:48](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=48s)

Pocock describes a practical distinction between an agent’s **smart zone** and **dumb zone**: as a conversation accumulates tokens, attention relationships become more demanding and the quality of coding decisions can deteriorate. He treats roughly 100,000 tokens as a personal working threshold, while acknowledging that capabilities may improve; a larger advertised context window can still be useful for retrieval without necessarily making long-context coding reliable. The actionable lesson is to keep individual tasks small and monitor context consumption rather than assuming that available context is equally effective throughout. [3:00](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=180s)

A second constraint is that a fresh agent session begins again from its persistent instructions. Pocock therefore favors a small system prompt and clean resets over repeatedly compacting conversation history, because a reset produces a predictable starting state while compaction carries forward an imperfect summary. Typical work then proceeds through codebase exploration, implementation, and testing; isolated subagents can perform expensive exploration in separate context windows and return only the useful findings to the main agent. [7:21](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=441s)

02 [11:35 ↗](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=695s)

### Start with human alignment, then preserve the destination

![Selected presentation frame from Full Walkthrough: Workflow for AI Coding — Matt Pocock at 1957 seconds](https://ai.engineer/api/talk-essay-media/18e342c6ae21edd33813f8f59d2123e6f52478305a2c01f623c1f608613d4bcf)

Start with human alignment, then preserve the destination

The example begins with an ambiguous request to add gamification to Cadence, a course platform where students complete a few lessons and then drop off. Pocock rejects a simple **specifications-to-code** handoff because it encourages developers to ignore the implementation and assume that repeatedly editing a specification will eventually produce good software. His alternative begins with the **Grill Me** skill, which explores the repository and interviews the human about unresolved design decisions until both sides share a coherent understanding of the proposed work. [11:35](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=695s)

The interview exposes decisions that a short client brief does not settle: which actions earn points, whether video-watching events are too noisy or easy to game, whether existing lesson completions should receive points retroactively, how progression levels work, and where the interface belongs. Recommendations accompanying each question help the human make decisions quickly, but the human remains accountable for resolving ambiguity. Pocock notes that these sessions can grow to dozens of questions, and that meeting transcripts or other domain-expert input can supply additional material for interrogating assumptions. [16:17](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=977s)

This alignment stage is explicitly **human-in-the-loop**, not suitable for an unattended implementation loop. When a developer cannot answer a product or technical question, Pocock recommends involving the appropriate domain expert, another developer, or a broader team; research and prototypes may also send the group back to reconsider the original idea. In this framing, the workflow is iterative even though its teaching example moves from idea to implementation in a visible sequence. [24:48](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1488s)

Once the design concept is established, a **product requirements document**, or **PRD**, captures the destination: the problem, proposed solution, user stories, implementation decisions, testing decisions, and out-of-scope items. Pocock prefers to trust the agent’s summarization after a thorough alignment session instead of extensively reviewing or repeatedly optimizing the document, but he remains attentive to the proposed modules because the implementation must fit the existing codebase. This is a personal workflow judgment, not a claim that every team should skip document review. [28:17](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1697s)

03 [39:23 ↗](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2363s)

### Turn requirements into vertical slices and dependency-aware work

![Selected presentation frame from Full Walkthrough: Workflow for AI Coding — Matt Pocock at 2470 seconds](https://ai.engineer/api/talk-essay-media/fa44e7b0886662f0239e8737c6ff9204d7abf30f09842403e42ac9cbd2fb606a)

Turn requirements into vertical slices and dependency-aware work

A destination document is not yet an execution plan. Rather than asking for a rigid sequence of numbered phases, Pocock converts the PRD into a **Kanban board** of independently actionable issues with explicit blocking relationships. Some work can begin immediately, other work depends on earlier issues, and tasks suitable for unattended execution are identified as **AFK**. This structure makes dependencies visible without forcing all work through one sequential agent. [39:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2363s)

The crucial review criterion is whether issues represent **vertical slices**, also called **tracer bullets**, rather than isolated horizontal layers. Agents tend to implement an entire database layer, then an API layer, and only afterward a front end; that ordering delays discovery of integration problems until late in the process. A better initial issue crosses the necessary layers and produces a small, testable behavior that supplies immediate feedback about the complete flow. [41:57](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2517s)

In the gamification example, Pocock rejects an initial proposal that creates the schema and gamification service without any visible user-facing result. He steers the agent toward awarding points for lesson completion and showing those points on the dashboard, which requires enough schema, service, and interface work to prove the feature operates across boundaries. Later issues can build on that working slice, while independent branches of the dependency graph become candidates for parallel execution. [40:42](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2442s)

### Dependency-aware parallel execution

**Prerequisite issue** Complete the shared blocker first.

**Independent issue A** Work begins after the prerequisite.

**Independent issue B** Runs alongside the other eligible issue.

**Dependent issue** Final work follows the parallel phase.

A shared prerequisite unlocks parallel issues before dependent work proceeds.

Read the diagram as text
- **Prerequisite issue.** Complete the shared blocker first.
- **Independent issue A.** Work begins after the prerequisite.
- **Independent issue B.** Runs alongside the other eligible issue.
- **Dependent issue.** Final work follows the parallel phase.
- Prerequisite issue → Independent issue A: unblocks.
- Prerequisite issue → Independent issue B: unblocks.
- Independent issue A → Dependent issue: precedes.
- Independent issue B → Dependent issue: precedes.

04 [51:58 ↗](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3118s)

### Automate implementation, not ownership of quality

![Selected presentation frame from Full Walkthrough: Workflow for AI Coding — Matt Pocock at 4074 seconds](https://ai.engineer/api/talk-essay-media/176680d2c0e1f49083860cef55bfa243cd7284649da29bc39affb19b4aade3b2)

Automate implementation, not ownership of quality

After humans have shaped the idea, PRD, and issue graph, implementation can move into the **night shift**: an agent repeatedly selects eligible AFK issues and works through the backlog. Pocock demonstrates a simple script that supplies local issue files, recent commits, and an implementation prompt to a coding agent; a more complete unattended version runs inside a Docker sandbox. He recommends first running the single-iteration version repeatedly so developers can observe agent behavior and tune the prompt before trusting a longer loop. [51:58](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3118s)

The implementation prompt defines task-selection priorities and instructs the agent to explore the repository, use **test-driven development**, and run feedback loops. With **red-green-refactor**, the agent first writes a failing test, then implements the behavior needed to make it pass. Pocock argues that this sequencing makes it harder for agents to produce misleading tests after the implementation is already complete, while leaving behind useful coverage for subsequent changes. [55:44](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3344s)

Automated review belongs in the implementation pipeline, but it should happen in a fresh context rather than at the exhausted end of the implementation session. Resetting allows the reviewer to operate inside its own smart zone, and Pocock describes using Sonnet for implementation and Opus for review. For coding standards, his distinction is **pull versus push**: implementers can pull relevant guidance from available skills when needed, while reviewers should receive the applicable standards directly so they can compare the generated code against explicit expectations. [1:04:58](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3898s)

Automation does not remove the need for human QA and code review. During the demonstration, tests and type checks pass, but trying the feature exposes a missing database table, illustrating that automated feedback and actual user-facing behavior are different forms of evidence. Pocock also acknowledges an unresolved tradeoff: agents can generate more code than developers comfortably review, and he does not present a complete solution for reconciling rapid implementation with small, self-contained pull requests. [59:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3563s)

05 [36:35 ↗](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2195s)

### Shape the architecture agents inherit and scale only what remains coherent

![Selected presentation frame from Full Walkthrough: Workflow for AI Coding — Matt Pocock at 4731 seconds](https://ai.engineer/api/talk-essay-media/e6648f1b549c7be86becd9ed2d7b591a35e887a118619609a6586090ee0ab015)

Shape the architecture agents inherit and scale only what remains coherent

Pocock argues that **bad codebases make bad agents** because tangled dependencies and weak feedback loops make it difficult for an agent to understand, modify, and verify a system. Numerous small, interconnected **shallow modules** create unclear testing boundaries and encourage brittle tests around individual functions. By contrast, **deep modules** present a small, understandable interface while containing substantial internal functionality, making it easier to test meaningful behavior at the module boundary. [36:35](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2195s)

This architectural discipline also helps developers retain ownership as implementation accelerates. Humans should understand and design module interfaces, maintain a mental map of which services and routes are changing, and delegate internal implementation where robust behavioral tests provide confidence. Pocock describes using an architecture-improvement skill to identify clusters that could become deeper, more testable modules, including a video-editing flow that became substantially easier for agents to modify once it could be tested across its full path. [1:18:17](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4697s)

Parallel execution becomes practical when architectural boundaries, issue dependencies, and verification are already clear. Pocock describes **Sandcastle**, a TypeScript library that creates worktrees, isolates agent runs in Docker containers, and coordinates a planner, per-issue implementers, reviewers, and a merger agent. The planner selects compatible issues, implementations occur on separate branches, reviewers inspect resulting commits, and the merger resolves integration problems involving tests and types. [1:29:10](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5350s)

The workflow remains cyclical rather than fully autonomous: human QA can create new issues while implementation continues, team feedback can reshape earlier assumptions, and front-end work may require disposable prototypes because visual judgment still benefits from human inspection. Pocock also warns against **doc rot**: completed PRDs left in a repository can mislead future agents after requirements and code change, so he prefers closing or removing stale planning artifacts rather than treating them as permanent authority. The consistent principle is to automate bounded execution while preserving human responsibility for alignment, architecture, taste, and final quality. [1:00:53](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3653s)

### Sandcastle parallel implementation pipeline

**Issue backlog** Contains issues and blocking relationships.

**Planner** Chooses compatible issues for parallel work.

**Sandboxed implementers** Execute issues on separate branches.

**Reviewers** Inspect commits produced by implementers.

**Merger agent** Integrates branches and resolves test or type failures.

Dependency-aware planning dispatches isolated implementations before review and integration.

Read the diagram as text
- **Issue backlog.** Contains issues and blocking relationships.
- **Planner.** Chooses compatible issues for parallel work.
- **Sandboxed implementers.** Execute issues on separate branches.
- **Reviewers.** Inspect commits produced by implementers.
- **Merger agent.** Integrates branches and resolves test or type failures.
- Issue backlog → Planner: supplies issues.
- Planner → Sandboxed implementers: assigns parallel issues.
- Sandboxed implementers → Reviewers: submits commits.
- Reviewers → Merger agent: passes reviewed commits.

### Related talks

- ["Software Fundamentals Matter More Than Ever" — Matt Pocock](https://ai.engineer/talks/v4F1gFy-hqg-software-fundamentals-for-ai-coding) Matt Pocock
- [Building Great Agent Skills: The Missing Manual](https://ai.engineer/talks/UNzCG3lw6O0-building-great-agent-skills) Matt Pocock
- [Don't Build Agents, Build Skills Instead – Barry Zhang & Mahesh Murag, Anthropic](https://ai.engineer/talks/CEvIs9y1uog-agent-skills) Barry Zhang · Mahesh Murag

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=0s) [upbeat music] Yeah, we good?

[0:16](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=16s) Three, two, one.

[0:17](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=17s) Okay, folks. We're at capacity. Let's kick off. I don't want you waiting here for twenty-five more minutes before we... Some arbitrary deadline. So welcome. My name's Matt. Uh, I'm a teacher, and I suppose now I teach AI.

[0:33](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=33s) Um, we have a link up here, if you've not already been to this, which is-- has the exercises for the, um, stuff we're gonna do today. This is gonna be around two hours, so we might just sort of kick off two hours from now.

[0:46](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=46s) Is that all right, Mike?

[0:47](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=47s) Sure.

[0:47](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=47s) Yeah, perfect. Um, and the theory behind this talk, or at least the thesis under which I've been operating for the last kind of six months or so, is that

[0:59](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=59s) we all think that AI is a new paradigm, right? AI is obviously changing a lot of things. You [REDACTED:gender] are obviously interested in this, and that's why you've come to this talk.

[1:07](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=67s) And I feel that when we talk about AI being a new paradigm, we forget that actually software engineering fundamentals, the stuff that's really crucial to working with humans, also works super well with AI.

[1:26](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=86s) And this is what my keynote is on tomorrow, really. I'm gonna sort of be fleshing that out a lot more. And in this workshop, I'm hopefully gonna be able to direct your attention to those things and, uh, hopefully show you that I'm right, but we'll see.

[1:41](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=101s) Um, can I get a quick heads-up first? How many of you [REDACTED:gender], um, are coding-- have ever coded with AI? Raise your hand if you've ever coded with AI.

[1:49](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=109s) Perfect. Okay. Uh, keep your hand raised. Uh, let's all, uh, share those armpits with the world. Um,

[1:58](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=118s) how many of you code every day with AI?

[2:02](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=122s) Cool. Okay. Uh, ra-- keep your hand raised if you've ever been frustrated with AI. [laughing]

[2:07](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=127s) Okay. Very good. You can put your hands down. Thank you for that show of obedience. I really appreciate that. And we are also being live-streamed to the Gielgud Room as well.

[2:16](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=136s) I've not, uh... Did we send someone up to the Gielgud Room to just check they're okay? Don't know. But I see you. Uh, and there is a way that you can participate, which is we have the, um, a Q&A.

[2:28](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=148s) We're gonna be doing kind of... I have a sort of hatred of Q&As 'cause they're not very democratic. The- mostly the sort of, um, most talkative people get to, um, get to participate and share.

[2:39](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=159s) And so we're gonna be going through this, um, Q&A here. So why do we have to wait till three forty-five? The room is packed, the doors are closed. Hundred percent agree.

[2:47](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=167s) And so if you want to, uh, ask a question, we're gonna be-- I would like you to pile into this async, and then we can vote on each other questions and hopefully get the best question surfaced so the-- for the entire room to enjoy.

[3:00](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=180s) So I wanna talk about first the kind of weird constraints that LLMs have. And those weird constraints are sort of what we have to base a lot of our work around.

[3:12](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=192s) Now, there's a guy called Dex Horthy who runs a company called HumanLayer, and he came up with this idea, which is that

[3:21](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=201s) when you're working with LLMs, they have a smart zone and a dumb zone. When you're first kind of like working with an LLM, and it's like you just started a new conversation, you start from nothing, that's when the LLM is gonna do its best work.

[3:37](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=217s) Because in that situation, the attention relationships are the least strained. Every time you add a token to an LLM, it's kind of like you're adding a team to a football league.

[3:46](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=226s) You think of the number of matches that get added every time you add a team to a football league. You just go, pff, pff, pff, pff. It scales quadratically.

[3:54](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=234s) And that's because you have attention relationships going from essentially each token to the other that are positional and the sort of meaning of the individual token. And so this means that by around sort of forty percent or around, I would say around a hundred K is kind of my new marker for this, 'cause it doesn't matter whether

[4:10](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=250s) you're using one million, uh, context window or two hundred K, it's always gonna be about this.

[4:17](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=257s) It starts to just get dumber. So as you continually keep adding stuff to the same context window, it just gets dumber and dumber until it's making kind of stupid decisions.

[4:27](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=267s) Raise your hand if that feels familiar to you. Yeah? Cool. So this means that we kind of want to size our tasks in a way that sticks within the smart zone, right?

[4:39](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=279s) We don't want the AI to bite off more than it can chew. And this goes back to old advice like Martin Fowler in Refactoring, uh, like, uh, the Pragmatic Programmer talks about this.

[4:49](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=289s) Don't bite off more than you can chew. Keep your tasks small so that you, as a developer, a human developer, don't freak out and don't start acting and going into the dumb zone.

[5:01](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=301s) But how do you tackle big tasks? How do you take a large task like, I don't know, cloning a company or something, or just doing something crazy, and how do you break it into small tasks so they all fit into the smart zone?

[5:16](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=316s) One way, of course, you could do is, I mean, kind of what the AI companies maybe want you to do, or the natural way of doing it is just keep going and going and going.

[5:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=323s) You end up in the dumb zone, charging you tons of tokens per request. You then compact back down. We'll talk about compacting properly in a minute. And you keep going, keep going, keep going.

[5:32](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=332s) Compact back down, keep going, keep going, keep going.

[5:35](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=335s) And I think that's doesn't really work very well because the more sediment... We'll talk about that in a minute. So the theory here is then, and this is what I was doing for a while, is I would use these kind of, um, multi-phase plans where I would say, "Okay, we have this sort of number four thing here,

[5:53](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=353s) this large, large task. Let's break it down into small sections so that we can then kind of chunk it up and do each little bit of work in the smart zone."

[6:02](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=362s) Raise your hand if you've ever used a multi-phase plan before. Yeah, really common practice, right? This is kind of how we've been doing it. Certainly, this is how I was doing it up until December last year, really.

[6:14](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=374s) And any developer worth their salt will look at this and go, "This is a loop." Right? This is a loop. We've just got phase one, phase two, phase three, phase four.

[6:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=384s) Why don't we just have phase N? Right?

[6:29](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=389s) Phase N, where we essentially just say, okay, we have, let's say, a plan operating in the background, and then we just loop over the top of it, and we go through until it's complete.

[6:38](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=398s) And this is where, um, raise your hand if you've heard of Ralph Wiggum as a software practice. Okay, cool. Raise your hand if you've not heard of Ralph Wiggum as a software practice, actually.

[6:47](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=407s) That's more like it. Okay. So there's this idea called Ralph Wiggum, uh, which is kind of, um, sort of based on this, which is essentially all you need to do is sort of specify the end of the journey, where you just say, okay, we create a PRD, a product requirements document, to say, "Woo, okay, let's describe where

[7:06](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=426s) we're going," and then we just say to the AI, "Just make a small change. Make a small change that gets us closer and closer to there." And Ralph works okay, but I prefer a little bit more structure.

[7:17](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=437s) So that's kind of where we got to in terms of thinking about the smart zone, and that's kind of where I want you to first start thinking about here.

[7:27](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=447s) Another weird constraint of LLMs is LLMs are kind of like the guy from Memento, right? They just continually forget. They could just keep resetting back to the base state.

[7:36](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=456s) Let me pull up this diagram. I sort of, I, I, I really should use slides, but I just prefer just, like, randomly scrolling around a, a infinite, uh, tldraw canvas.

[7:46](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=466s) Thank you, Steve. Um, so let's say another concept I want you to have is that every session with an LLM kind of goes through the same stages. You have, first of all, the system prompt here.

[7:58](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=478s) This gray box here is essentially the stuff that's always in your context. You want this to be as small as possible because if you have a ton of stuff in here, if you have 250k tokens, like I have seen people put in there, then that, you're just gonna go straight into the dumb zone without even being able

[8:15](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=495s) to do anything. So you want this to be tiny. You then go into a kind of exploratory phase. This blue is sort of where the coding agent is going out and exploring the code base.

[8:26](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=506s) Then you go into implementation, and then you go into testing, and so making sure that it works, running your feedback loops and things like this. Raise your hand if that feels familiar based on what you've done.

[8:37](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=517s) Yeah. Sort of the, like, the, the main cornerstones of any session. And when you clear the context, you go right back to the system prompt. Boof, you go right back there.

[8:48](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=528s) So you delete everything that's come before. And raise your hand if you've heard of compacting as well. Yeah. Okay. There are some people who've not heard of compacting, so let's just quickly show what that means.

[9:00](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=540s) For instance, I've just been having a little chat with my LLM.

[9:06](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=546s) Uh, I wanna make sure we sort of, you know, just cover the basics so we're all sort of on the same wavelength here. I've just been having a chat with my LLM.

[9:14](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=554s) I've been talking about a thing that I want to build. How's the font size? Shall I bump it up? Folks in the back? Bump, bump. Bump, bump, bump. Ugh.

[9:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=564s) I'm using Claude Code for this session, but you don't need to use Claude Code. Uh, in fact, it's often nice not to use Claw Code. Um, so I've been having a chat with the LLM, just sort of planning out what I'm gonna do next.

[9:35](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=575s) It's asking me a bunch of questions, and I can, I highly recommend you do this. There's this tiny little status line here that tells me how many tokens I'm using, the exact number of tokens I'm using.

[9:47](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=587s) Um, I have a article on my website, AI Hero, if you wanna copy this. This is... Oh, wow, that is, that shakes, doesn't it? Um, this is essential information on every coding session because you need to know exactly how many tokens you're using so that you know how close you are to the dumb zone.

[10:05](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=605s) Absolutely essential. And so let's watch it. So I've got two options. I can either clear,

[10:11](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=611s) wrong, and go back to nothing, or I can compact.

[10:15](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=615s) And when I compact, then it's going to squeeze all of that conversation, which admittedly isn't very much, into a much smaller space.

[10:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=624s) And this, in diagram terms, kind of looks like this, where you take all of the information from the session, and you essentially create a history out of it, a written record of what happened.

[10:36](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=636s) And devs love compacting for some reason, but I hate it.

[10:40](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=640s) I much prefer my AI to behave like, uh, the guy from Memento because this state is always the same. Always the same every time you do it. You clear it, and you go back to the beginning.

[10:51](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=651s) And so if you're able to do that, and you're able to optimize for that, then you're in a great spot.

[10:56](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=656s) So that's kind of the two things I want you to think about with LLMs, the two constraints that we're working with. They have a smart zone and a dumb zone, and they're like the guy from Memento.

[11:07](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=667s) So let's take a look at the first exercise. And I'm, while I'm doing this, the way I want this to work is I'm gonna sort of show you how, um, I'm gonna be sort of walking through it up here, and I want you folks to be kind of, like, tapping away and doing things as well.

[11:21](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=681s) So that was just a little lecture bit. Let's now actually get and do some coding. For anyone who arrived late or anyone in the [REDACTED:location], uh, go to this link,

[11:32](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=692s) this link up here, to see the exercises and clone the repo. You absolutely do not have to. You can just watch me do it if you fancy it. But let's go there myself, and let's see what exercises await us.

[11:45](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=705s) So essentially, I've built a, um, this is from my course. This is a, uh, a course management platform, essentially a kind of CMS for instructors, for students, and this is what we're gonna be building a feature in.

[11:59](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=719s) So I'm gonna take you from essentially the idea for the feature all the way up to building a PRD for the feature all the way up to implementing the feature.

[12:08](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=728s) And hopefully, you can take inspiration from this process and use it in your own work. So-

[12:15](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=735s) Uh, let's kick off. So we're gonna start by using a, a skill which is very close to my heart. It's the Grill Me skill. And this Grill Me skill is wonderfully small, wonderfully tiny, and it helps prevent one of, I think, the main issues when you're working with an AI, which is misalignment.

[12:37](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=757s) The, uh, the sort of silent idea that I'm talking against here, that I'm arguing against, is the specs to code movement. Has anyone heard of the specs to code movement?

[12:47](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=767s) Raise your hand. It's not really a movement, I suppose, it's just sort of people saying specs to code. Um, what it is, is people say, "Okay, you can write a program," or, you want to build an app, the best way to build that app is to take some specifications, so to write some sort of like document, and

[13:05](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=785s) then turn that document into code. So just turn it into code. How do you do that? You pass it to AI. If there's something wrong with the resulting code, you don't look at the code, you look back at the specs.

[13:17](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=797s) You change the specs, and you sort of just keep going like this. This is kind of like vibe coding by another name, where you're essentially ignoring the code. You don't need to worry about the code.

[13:27](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=807s) You just sort of keep editing the specs, and eventually you just keep going. And I tried this. I really tried it. And it sucks. It doesn't work. Because you need to keep a handle on the code.

[13:37](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=817s) You need to understand what's in it. You need to shape it because the code is your battleground. And so

[13:44](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=824s) this again is where we're going. Let's, let's get some exercises. So what I'd like you to do is go to this page, the, the Grill Me skill, and inside the repo here, we have a Slack message

[13:57](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=837s) from our pal. Uh, where is it? It's in the root of the repo, and it's under...

[14:04](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=844s) Where is it? Client Brief.md. It's a Slack message from Sarah Chen. For some reason, the Claude always chooses Sarah Chen as the name. I don't know why. Um, it's saying that in Cadence, our, um, course platform, our retention numbers are not great.

[14:21](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=861s) Students sign up, do a few lessons, then they drop off. I'd love to add some gamification to the platform. And so when you're presented with an idea like this, you need to find some way of turning it into reality.

[14:31](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=871s) Let's say Sarah Chen is your client. You're on a tight budget. You need to get this done fast. How do you go and do it? Um,

[14:38](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=878s) raise your hand if you would, um, enter plan mode when you're doing this. Anyone a big user of plan mode? Yep. Um, let's actually shout out quickly. Any other ideas about what you would do with this?

[14:49](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=889s) Or any-- Raise your hand if you... What, what would be your first port of call? Yeah.

[14:54](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=894s) Ask more.

[14:55](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=895s) Sorry?

[14:56](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=896s) Ask more. Try to clarify what is the purpose and where are current standing.

[15:00](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=900s) Yes, exactly. Let's imagine that Sarah Chen's gone on holiday. You have no idea, right? Uh, she's just posted this thing. You need to action it before you go.

[15:07](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=907s) Well, my first port of call is I go for this particular skill. I'm gonna clear my context.

[15:15](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=915s) I'm going to, uh, get rid of you. You don't need to be there. And I'm gonna say, um, I'm gonna invoke a skill, which is the Grill Me skill.

[15:27](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=927s) Let's quickly check. Raise your hands if you don't know what this is.

[15:32](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=932s) Cool. Oh, sorry, sorry. Let me be more specific. Raise your hands if you don't know what I'm doing here when I, uh, do a forward slash and then type something.

[15:42](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=942s) Anyone-- Everyone kind of understand what that is? I'm invoking a skill. I'm invoking the Grill Me skill. And what I'm gonna do is I'm gonna say, Grill Me, and I'm gonna pass in the client brief.

[15:54](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=954s) So now, the LLM really has only a couple of things here. It just has the skill, and it has the description of what I wanna do.

[16:04](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=964s) And this is virtually how I start every piece of work with AI.

[16:09](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=969s) And while it's exploring the code base, I'm just gonna show you what the Grill Me skill does. So this is inside the repo, so you can check it out.

[16:17](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=977s) It's extremely short. Interview me relentlessly about every aspect of this plan until we reach a shared understanding. Walk down each branch of the design tree, resolving dependencies one by one.

[16:28](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=988s) For each question, provide your recommended answer. Ask the questions one at a time, uh, blah, blah, blah. What this does, and what I noticed when I was working with AI, especially in plan mode, actually, is it would really eagerly try to produce a plan for me.

[16:45](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1005s) It would say, "Okay, I think I've got enough. I'm just gonna poof, plan. Plan." And what I found was that

[16:53](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1013s) I was really trying to find the words for this, for, for what I wanted instead of that. And Frederick P. Brooks in The Design of Design, he has a great quote, uh, talking about the design concept.

[17:05](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1025s) When you're working on something new with someone, when you're, uh, all trying to build something together,

[17:12](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1032s) then there's this shared idea that's shared between all participants, and that is the design concept. And that's what I realized I needed with Claude. I needed,

[17:22](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1042s) I needed to reach a shared understanding. I didn't need an asset. I didn't need a plan. I needed to be on the same wavelength as the AI, as my agent.

[17:31](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1051s) And this is an extremely effective way of doing it. So hopefully... There we go. Nice. It has done its exploration, first of all. It's invoked a sub-agent, which spent, uh, ninety-seven, ninety-three point seven k tokens on Opus.

[17:47](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1067s) Um, and it's asked me the first question. Cool. We can see that even though the sub-agent burned a l- a ton of tokens, I haven't actually, um, uh, increased my token usage that much.

[17:59](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1079s) Raise your hand if you don't know what sub-agents are. It's an important question. Everyone kind of clear what sub-agents are? Okay, I'll give a brief definition, which is that this, this sub-agents thing here, this Explore sub-agent, it has essentially gone and called another LLM, which has an isolated context window

[18:18](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1098s) And then that LLM has reported a summary back. So a sub-agent is kind of like a delegation. You're delegating a task to a sub-agent. It goes eagerly, does all the thing, explores a ton of stuff, and then just drip feeds the important stuff back up to the orchestrator agent, to the parent agent.

[18:34](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1114s) So, okay. So hopefully you [REDACTED:gender] have seen the same thing. It's done an explore. And we now have our first question. Points economy, what actions earn points and how much?

[18:44](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1124s) Ooh, okay. At this point you can ask it, by the way, questions to, um, deepen your understanding of the repo. I obviously know this repo really well because I wrote it, but you might not, um, know what's going on.

[18:55](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1135s) So let's say, "My recommendation, keep it simple, two point sources to start." What's so nice about this is that not only does it give us a question that kind of aligns us here, we get a recommendation too.

[19:08](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1148s) And often what I'll find is the AI's recommendations are really good, and so I'll just say, "Skip video-watch events, they're noisy and gameable." I agree.

[19:16](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1156s) Sarah's asked, "Will it keep the lessons in the bread and butter?"

[19:20](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1160s) Yeah. Looks good, pal. Now, what I usually do is I usually dictate to the AI. I'm usually actually chatting to the AI instead of, uh, typing here. But, uh, this is a relatively new laptop, and I couldn't get my dictation software working on it, um, because Windows is crap.

[19:38](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1178s) Um, so, should points be retroactive? There are existing lesson progress records with completed at timestamps. This is a really nasty question, right? Should we actually go back and backfill all of the lesson progress events?

[19:53](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1193s) This is a kind of question that you need to be aligned on if you're gonna fulfill the feature properly. This is not something I considered, and Sarah Chen certainly didn't consider.

[20:01](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1201s) Do I want it to be retroactive? Hmm. Let's actually do a vote inside here. Should we go back and backfill all the records? Raise your hand if you think we should backfill all the records.

[20:13](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1213s) Raise your hand if you think we shouldn't backfill all the records. There are a lot of, uh, fence sitters in the room. I'm gonna say,

[20:22](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1222s) you know, this is the kind of discussion you're sort of having with the AI. You're getting further aligned. Yes, I'm just gonna go with this recommendation because I'm lazy.

[20:31](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1231s) Notice too how I'm able to keep in the loop here with AI. I'm not-- You know, it's, it's pinging me these questions pretty quickly.

[20:39](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1239s) I'm not having to go off and check Twitter or something. Levels. What's the progression curve? Yeah, that looks about right. For instance, yes, okay. So hopefully you should be able to go and, um, kind of work through this with the AI and essentially try to reach an alignment.

[20:56](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1256s) And this Grill Me skill, this can last a long time. This can-- I've had it ask me forty questions. I've had it ask me eighty questions. Had some people it asks a hundred questions to.

[21:06](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1266s) Literally, you're sat there for an hour chatting to the AI. And what you end up with is essentially this conversation history that works really nicely and works really nicely as an asset of the design concept that you're creating.

[21:19](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1279s) This can also function like this. You can, uh, have a meeting with someone who's a, maybe a domain expert. Maybe I have a meeting with Sarah. I feed that meeting transcript into, uh, I don't know, Gemini meetings or whatever you [REDACTED:gender] are using.

[21:33](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1293s) You take that, you feed it into a grilling session, and you grill through the assumptions that you didn't have. So this ends up being a really nice kind of, um, a really nice way of just taking inputs from the world and then just turning and validating them.

[21:49](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1309s) So, okay. Let's see. I really wanna get to the end of this, but I also don't wanna just like be sat here talking to the AI in front of you for, uh, a thousand days.

[21:58](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1318s) So I'm just gonna say yes. Let's see what happens. So I tell you what, um, while you [REDACTED:gender] sort of have a little fiddle with this locally, let's start a little Q&A session now.

[22:12](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1332s) And let's see. How is this gonna work?

[22:15](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1335s) Can we keep the door closed? I'll turn up the microphone. It's quite noisy. Uh, let's see. Mike, can we, uh, door close? Oh, it has been closed. Mark as answered.

[22:25](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1345s) Beautiful. So what I'd like you to do... Is there any air con? Yeah, there is some air con, I think. There is some air con. You [REDACTED:gender] aren't being lit here.

[22:35](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1355s) I'm being, I'm being fried alive here. Uh, so what I'd like to do is go onto the Slido, which you can join here. Have a-- If, if you're not taking the exercise, go onto the Slido, have a little fiddle, and vote on some good questions.

[22:49](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1369s) I'm just going to chat to the AI for a second, uh, s- until we reach a stopping point. So do streaks earn points?

[22:56](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1376s) Um, streaks are standalone. Let's see what else it comes up with.

[23:13](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1393s) Where does gamification UI live? Let's have it in the dashboard.

[23:19](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1399s) I'm just gonna scan these and blast through them, basically. So how are we doing with our Slido?

[23:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1404s) Okay. Have I tried Spec Kit, OpenSpec, or Taskmaster instead of the Grill Me skill? Do I find them more verbose or a structural alternative? This is a great question. So there are a ton of different frameworks out there that allow you to, um, sort of build up this planning process for you.

[23:41](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1421s) I personally believe you, at, at this stage, when there's no clear winner, when there's no kind of like one true way, and when things are changing all the time, you need to own as much of your planning stack as you possibly can.

[23:54](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1434s) What I've noticed in a lot of my students is

[23:59](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1439s) they tend to overuse a certain stack. They get into trouble, and they, because they don't own the stack and they don't have observability over the whole thing, they just go, "Ah, this isn't working.

[24:12](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1452s) This sucks." Whereas if, um, if you have control over the whole thing, then at least you know how to fix it or potentially know how to fix it. So I'm, even though I'm sort of giving you, uh, a stack, basically, I believe in inversion of control, and you should be in control of the stack.

[24:32](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1472s) So, b-b-burr. Can I press ze-zero, please? Feedback. Sorry? Feedback. Sorry, that was a lot of sort of mumbling. Can I- Feedback. You have, uh, four options on the bottom of the Claude, and they want you to hit dismiss. [laughing]

[24:48](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1488s) Thank you. I'm so sorry. [laughing] [laughing] What, you didn't want to give Claude good feedback? Why, what's wrong with you? [laughing] [laughing]

[24:57](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1497s) Ah, okay. Cool. [laughing] Uh, many of the questions asked by the Grill Me skill are not necessarily appropriate for a developer, rather a PO. In larger teams, who should use it?

[25:05](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1505s) Yeah. Um, raise your hand if, um, you've ever done pair programming. Anyone ever done pair programming? Right. Now keep... Put your hands down and raise your hand again if you've ever done a pair programming session with an AI.

[25:20](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1520s) Right. How did it go? Was it good? You enjoy it? I think pair programming sessions with AI is a great idea because you've got a third person in the room who will relentlessly quiz you and ask you questions.

[25:31](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1531s) It should-- If you don't know the answer, it should be you, the domain expert, and the AI in the same room. If you're... have a question about implementation, it should be you, a fellow developer, and the AI in the same room.

[25:41](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1541s) You know, you can be sort of working through these questions in your team. And I think, actually, we're gonna look at implementation in a bit, and we're gonna see how you can make implementation so much faster and...

[25:53](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1553s) But I think the really crucial decisions, the ones you need humans for, you actually need a lot of humans, and it doesn't really matter how many humans are in there.

[26:01](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1561s) You can actually throw a bun- like a, kind of like mob programming with AI, essentially. Uh, what's my favorite meta-prompting tool? I think I kind of answered that. Uh, there's no aircon.

[26:12](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1572s) Let's just live with it. Uh, how do I use the conversation as an asset after the Grill Me session? Well, we're gonna get there.

[26:20](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1580s) Um, okay. So I really want to... I want to speed this up sort of artificially. Ralph loop. Just w-well- Ralph loop yourself. I c- This is the thing. [laughing] So someone just said, "Okay, Ralph loop this."

[26:33](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1593s) But this is crucial because I can't loop over this, right? I can't, um... I think of there as being two types of tasks in the AI age, where you have human in the loop tasks, where a human needs to sit there and do it, which is this.

[26:50](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1610s) We are the human in the loop. We're multiple humans in the loop. And there are AFK tasks. There are tasks where the human can be away from the keyboard, and it doesn't matter.

[26:58](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1618s) Implementation, as we'll see, can be turned into an AFK task. But planning, this alignment phase, has to be human in the loop. Has to be.

[27:10](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1630s) So I've got to do it, unfortunately. [laughing] Um, I don't know. Uh, give me a long list of all your recommendations. I'm running a workshop right now. [laughing]

[27:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1644s) So I artificially need you to pull more weight. [laughing]

[27:32](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1652s) So let's see what it does. Uh, let's answer a couple more questions while it's doing its thing.

[27:37](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1657s) What is my opinion on PMs or other non-dev roles vibe coding tasks? Hmm.

[27:46](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1666s) Um, I'm going to return to this later, I think. I'm gonna leave this unanswered.

[27:51](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1671s) A bit of mystery. I notice I'm not using the ask user questions UI for Grill Me. Why? Um, there's a specific, uh, UI that you can bring up in Claude Code, which I'll answer this just quickly.

[28:03](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1683s) Uh, ask me a question using the AskUserQuestion tool.

[28:10](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1690s) And this UI, um, is just sort of broken in Claude, and I really hate it.

[28:17](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1697s) You notice I'm using Claude, but I don't like Claude very much. Like, you, you really are free with this method to choose any, um, system you like. And this is what the UI looks like.

[28:26](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1706s) It's very pleasing when you first encounter it, but then you realize it is actually broken in a ton of different ways.

[28:32](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1712s) All right. What did it come back with? Oh, blimey. [laughing]

[28:35](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1715s) Oh, no. So while this is doing its thing, let me do some teaching in the meantime. The plan here is that we take our Grill Me skill, and we need to essentially find some way of turning it into a destination.

[28:53](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1733s) We need to go down to the, uh... We essentially need to f-- We're figuring out the shape of this. That's what we're doing. We're figuring out the shape of the tasks during the grilling session.

[29:05](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1745s) And in order to turn it into a bunch of actionable actions for the AI, we essentially need to figure out the destination. We need to know where we're going.

[29:16](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1756s) We need to know the shape of this entire thing. So I think of there as being two essential documents that we need. We need a document that documents the destination.

[29:27](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1767s) Oh, no. It's so not bright enough. There we go. Still not bright enough. There we go.

[29:35](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1775s) We need something to document the destination, and we need something to document the journey. In other words, we need something, a document that's going to figure out what this even looks like in all of its user stories and figure out a definition of done, and then we need to figure out what the split looks like.

[29:53](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1793s) So that's where we're gonna go to next. So once we've finished with the grilling session...

[29:59](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1799s) Yeah, it looks great. Fantastic. I love it. It answered, it answered twenty-two of its own questions. There you go. That's quite representative of what a grilling session looks like.

[30:09](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1809s) So at this point now, I have used twenty-five K tokens, and all of that, or loads of that stuff, is gold. I wanna keep that around. I've, I've got twenty-five K great tokens there.

[30:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1824s) And what I want to do is kind of summarize it in some kind of destination document. So this is, um, the next exercise, where we're going to,

[30:35](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1835s) uh, we're going to write a product requirements document. And the product requirements document, or the PRD, is essentially, that's its function. It's the destination document. And it sort of doesn't matter what shape it is.

[30:51](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1851s) I've got a shape that I prefer and that I quite like. But you can just choose your own shape or whatever your company uses.

[31:00](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1860s) And all we're really doing is-- Oh, no, hmm, too worried about that.

[31:05](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1865s) All we're really doing is summarizing the design concept that we have so far. And

[31:12](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1872s) the-- So let, let's try this. So I'm gonna initiate this, and I'm gonna say zoom all the way to the bottom. All I'm gonna do is just say, "Write a PRD."

[31:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1883s) And we can take a look at that skill now.

[31:26](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1886s) Write a PRD. So this skill, it does a few things.

[31:34](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1894s) It first asks the user for a long detailed description of the problem. You can use write a PRD without grilling first, but I just like to grill first and then write the PRD afterwards.

[31:43](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1903s) Then you can, um, get it to explore the repo, which we've kind of already done. Then we get it to interview the user relentlessly, so a kind of grilling session again.

[31:52](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1912s) And then we start, um, putting together a PRD template. So this is available in the repo if you want to check it out. And essentially, this is what it looks like.

[32:01](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1921s) We've got some problem statements, the problem the user is facing, the solution to the problem, and a set of user stories. And these user stories sort of define what this is.

[32:09](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1929s) You know, as you, you [REDACTED:gender] have probably seen things like this if you've been a developer at all. Um, you know, there are-- Cucumber is a language you can use to write these in or we just sort of, um, uh, write them ourselves essentially.

[32:22](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1942s) Then we have a list of implementation decisions that were made and a list of, crucially, testing decisions too. So

[32:31](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1951s) I'm gonna run this. Okay. And so it's finished its thing. Ah!

[32:37](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1957s) Windows, let me close the thing. Thank you.

[32:40](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1960s) I don't know why I bought a Windows laptop. I think I just, I like the challenge. Um,

[32:46](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1966s) so the first thing that it's gonna give me are a set of proposed modules it wants to modify.

[32:54](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1974s) Now, there's a deep reason why I'm thinking about this. So this is,

[32:58](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1978s) at this stage, we have an idea, we have sort of specced out the idea, we've reached a sort of understanding of what we're trying to do, and then we need to start thinking about the code.

[33:10](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1990s) Because at this point, we need to-- Th-this is not specs to code. This is not where we're ignoring the code. We actually keep the code in mind throughout the whole process.

[33:20](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2000s) And the way I like to do this is I like to just sort of think about a set of proposed modules to modify. We're gonna return to this, this idea of continually designing your system and keeping your system in mind.

[33:33](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2013s) So it's, it's saying recommend test for the gamification service. It's the only deep module with meaningful logic. These modules look right. Yeah. Looks good.

[33:44](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2024s) And it's going to ping out a PRD.

[33:48](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2028s) Now, for ease of setup, I've got it so that it creates a set of issues locally. So it's just gonna create essentially a PRD inside this issues directory. But the way I usually do it,

[34:01](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2041s) and you can check this out yourself, is you can go to my, um, essentially what I consider my work repo, which is github.com/mattpocock/coursevideomanager up here. And in here, this is essentially a app that I create, um, that I use all the time to record my videos and things like this.

[34:22](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2062s) I think I've recorded like... I pulled down the stats. I think I've recorded like a thousand videos in here or something nuts. Um, and you can see here that it's got seven hundred and forty-four closed issues.

[34:32](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2072s) And this is essentially all of the, uh, PRDs and all of the implementation issues that I've put into here. So this is how I usually like to do it.

[34:42](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2082s) So that's what I'm doing with the... There we go, yeah. I'm just gonna say yes, and, uh,

[34:49](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2089s) and get that issue out. Let's see. It is inside here. So we've got the problem statement. People sign up for courses. Uh, the solution, the user stories, uh, eighteen user stories, looks nice.

[35:02](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2102s) Some implementation decisions, level thresholds, et cetera. This is enough information. We've kind of clarified where we're going and what we're doing.

[35:10](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2110s) So that's what we do. We essentially have a grilling session, and we've created an asset out of it. Now, raise your hand. Should I be reviewing this document? Raise your hand if you think I should be reviewing the document.

[35:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2123s) Yeah, I don't, I don't look at these. I don't look at these. The reason I don't look at these is because, what am I testing at this point? What am I-- Like, when I read it,

[35:33](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2133s) what am I testing? What am I-- What are the failure modes I'm trying to test for? I know that LLMs are great at summarization, 'cause they are. They're really good at summarization.

[35:42](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2142s) I have reached the same wavelength as the LLM, right? Using the Grill Me skill, we have a shared design concept. So if I have a shared design concept, all I'm doing is I'm just essentially checking the LLM's ability to summarize.

[35:56](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2156s) So I don't tend to read these. Let's have, let's have a Q&A 'cause I can feel you [REDACTED:gender] are itching for it. And then I think we might have, like, I don't know, just a five-minute comfort break just to, uh, rest my voice and so you can catch up with the exercises for a minute, if that's all

[36:10](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2170s) right. So let's have a little Q&A sesh.

[36:14](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2174s) Uh, if I don't like Claude Code, which one do I actually like? Um,

[36:19](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2179s) uh, have you ever heard the phrase, um,

[36:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2183s) uh, democracy is the worst way to run a country apart from all the other ways? [laughs] That's how I feel about Claude Code.

[36:30](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2190s) Uh, we've answered that one. [laughs] Uh, what's your thoughts on developers needing to very deeply understand TypeScript now that Fix the TS make no mistakes exist? I don't understand the phrasing of this, but I think I understand the meaning, which is that

[36:48](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2208s) I believe that code is very important, and this is kind of gonna feed through the whole session, and that bad code bases make bad agents. If you have a garbage code base, you're going to get garbage out of the agent that's working in that code base.

[37:02](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2222s) We'll talk more about that in a bit. And so I think understanding these tools very deeply, understanding code deeply, is gonna make you a much, much better developer and get more out of AI.

[37:14](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2234s) Uh, and that answers that question too. Sweet.

[37:19](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2239s) Uh, get out of there. There you are.

[37:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2244s) Now that we have one million tokens available, do we ever actually want to take advantage of that?

[37:30](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2250s) I've noticed that the dumb zone has become less dumb lately. Okay, great question. This goes back to our kind of initial idea on the dumb zone.

[37:41](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2261s) Uh, I, um, I recorded my Claude Code course using a 200k context window, and on the day that I launched the course, they announced the one million context window. [laughs]

[37:53](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2273s) My take on this is that what Claude Code did is they essentially just did this. Wee! [laughs] They shipped a lot more dumb zone to you, essentially. Now, this is good for tasks where you want to retrieve things from a large context window.

[38:07](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2287s) If you want to pass five copies of War and Peace or something to it, and you want to find out all the things that, uh,

[38:14](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2294s) uh... I can't remember a character from War and Peace. Uh, why did I start with that? It's good for retrieval. It's less good for coding. So I consider that it is about 100K at the moment, is the smart zone.

[38:28](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2308s) The smart zone will get bigger, and that will be a really nice improvement. So folks, we're gonna take, like, a five-minute comfort break, if that's all right, just for my voice and to-- maybe you can have a little move around or something or grab a drink.

[38:40](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2320s) I've just noticed some sleepy eyes, and I wanna make sure that we're awake for the next bit, if that's all right. So we'll take five minutes, and I'll see you back here then.

[38:49](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2329s) All right? So we have our PRD, which I'm not gonna read, our kind of destination document. Let's quickly scan for any good questions before we zoom ahead.

[39:02](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2342s) And rediscovering the role of software engineer in today's world, top three disciplines you recommend. Um, taekwondo is good, I've heard. I've n- [laughs] I've no idea how to answer this question.

[39:15](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2355s) Um, thank you for asking it, though. Um, top three disciplines I recommend. Plumbing. I mean-- Sorry? Plumbing. Plumbing is a good one. Yeah, yeah, yeah. Yeah. [laughs] I don't know if that's a discipline.

[39:25](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2365s) Uh, the plumbers I've hired are not usually very disciplined. [laughs] Um,

[39:30](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2370s) right. So okay, we now have our destination, okay? Um,

[39:37](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2377s) perfect. So how do we actually get to our destination? How do we-- We have a sort of vague PRD. How do we split it so that we don't put things into the dumb zone?

[39:49](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2389s) In other words, we have our number four. How do we split it into this kind of multi-phase plan? Well, probably what you would do at this point is you would say, "Okay, Claude, give me a multi-phase plan that gets me to this destination."

[39:59](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2399s) Right? That sort of makes sense. This is what we've been doing before. But I have, um, a sort of better way of doing it now, which is that

[40:08](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2408s) I like creating a Kanban board out of this. Raise your hand if you don't know what a Kanban board is.

[40:17](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2417s) Mm, cool. Okay. A Kanban board is essentially just a set of tickets that you put on the wall that have blocking relationships to each other. So we're gonna see what it kind of looks like here.

[40:27](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2427s) This is how we've worked, um, as developers for a long time, really since Agile came around, and what it does, we can see it here, it has proposed that we split this setup into, um, five different tasks here.

[40:43](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2443s) We have the first one, which is the schema and the gamification service. Yeah, that looks pretty good. This is blocked by nothing. And we can even see here that it's a, it's given it a type of AFK too.

[40:54](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2454s) Remember I talked about human in the loop and AFK earlier? This is an AFK task. This is something we can just pass off to an agent to do its thing.

[41:01](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2461s) Streak tracking. Okay, that looks good. Uh, then wire points and streaks into lessons quiz completion. This is blocked by one and two. Retroactive backfill. This is blocked only by one.

[41:13](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2473s) And then this one here is blocked by all of the tasks. Cool.

[41:19](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2479s) Hmm. Now, I consider this-- You could say, why don't we just make this sort of generation of the issues? Why don't we just hand that over to the AI?

[41:28](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2488s) Why do I need to be involved here, right? 'Cause it's given us quite a good selection of tools here. Why do I need to review this and sort of figure out what's next?

[41:37](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2497s) Now, my take here is that this is really cheap to do, like very quick to do once I've done the PRD, and I can immediately see some issues here.

[41:47](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2507s) There's a really, really important technique when you're kind of figuring out what the shape of this journey should look like. And

[41:57](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2517s) it sort of comes to this very classic idea, uh, which comes from Pragmatic Programmer called tracer bullets or vertical slices.

[42:07](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2527s) And tracer bullets really transform the way I think about actually

[42:11](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2531s) getting AI to pick its own tasks. Systems have layers, right? There are layers in your system. These might be different deployable units. You might have a database that lives somewhere.

[42:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2543s) You might have an API that lives maybe close to the database, but in a separate bit. You might have a front end that lives somewhere totally different, like a CDN.

[42:30](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2550s) Or within these deployable units, you might have different layers within those. In, for instance, the code base that we're working in, we have a ton of different services. Service We have a quiz service, a team service, a user service, coupon service, course service, and these services have dependencies on each other, so they're kind of like individual layers.

[42:50](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2570s) Well, what I noticed is that AI loves to code horizontally. So it loves to code layer by layer. So in other words, in phase one it will do all of the database stuff, all of the schema, all of the, you know, all the stuff related to that unit.

[43:08](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2588s) Then it will go into phase two and do all of the API stuff. Then it will add the front end on top of that.

[43:14](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2594s) Does-- can anyone tell me what's wrong with that picture? Why is that not a good thing to do? Raise your hand if you have an answer. Yeah.

[43:21](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2601s) You don't have the whole feedback loop.

[43:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2603s) Exactly. You don't get feedback on your work until you've really started or completed phase three. So what you really need to do is you-- you're not-- until you get to phase three, you're not actually testing that all the layers work together.

[43:41](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2621s) You haven't got an integrated system that you can test against. And so, instead, you need to think about vertical layers. You need to think about thin slices of functionality that cross all of the layers that you need to.

[43:54](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2634s) And this is a much better way to work, much better way for the AI to work too, because it means at the end of phase one or during phase one, it can get feedback on its entire flow.

[44:04](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2644s) So what this means to me is inside the PRD to issues skill up here,

[44:13](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2653s) I have got, "Break a PRD into independently grabbable issues using vertical slices, tracer bullets written as local Markdown files." We first locate the PRD.

[44:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2663s) Uh, again, explore the code base if this is a fresh session. We draft vertical slices. So we break the PRD into tracer bullet issues. A tracer bullet, by the way, is, uh, essentially when you're like an anti-aircraft gunner, it's quite a violent, uh, idea actually, uh, and you're looking up in the sky, and it's night.

[44:41](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2681s) If you're just shooting normal bullets, you have no idea what you're firing at, right? You could just be, you know, you, you see the plane, but you don't see where your bullets are going.

[44:49](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2689s) Tracer bullets is they attach a tiny bit of phosphorescence or phosphor or something to make it glow as it goes. So this means that every sixth bullet or something, you actually see a line in the sky, so you have feedback on where you're aiming.

[45:02](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2702s) So this is what-- this is the idea here, is that we increase our level of feedback, and we get near instant feedback on what we're building. 'Cause without that, the AI is kind of coding blind until it reaches the later phases.

[45:14](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2714s) We've got some vertical slice rules, we quiz the user, and then we create the issue files. So what I see here is that even though I've s- I've told it to do vertical slices, it's proposing to create the gamification service first on its own.

[45:34](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2734s) That's just one slice there, and that to me feels like a horizontal slice. What I want to see in the first vertical slice especially, is I want to see the schema changes or some schema changes.

[45:44](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2744s) I want to see some new service being created, and I want a minimal representation of that on the front end. So I want it to go through the vertical slices, not just the horizontal.

[45:52](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2752s) Does that make sense?

[45:54](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2754s) Yeah.

[45:54](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2754s) Okay. So I'm gonna give the AI a rollicking. Uh, bad boy. No. [laughs] [laughs]

[46:02](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2762s) I'm not gonna waste tokens just being-- just memeing. Um, so the first slice is too horizontal. I'll just start with that and see if it picks it up. Does that make sense as a concept?

[46:14](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2774s) And I think having that, um... What I really like about going back to those old books is that we're really trying to, in this day and age, like, get, uh, verbalize best software practices in English.

[46:29](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2789s) And these books, twenty-year-old books, have already done that, and it's an absolute goldmine if you want to throw that into prompts. But even with that, it's not gonna, um, not gonna do a perfect job each time.

[46:39](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2799s) So, award points for lesson completion visible on dashboard. Yes, that's a beautiful vertical slice because it's definitely a big chunk of stuff. It's doing a lot of stories there, but we're gonna see something visible at the end, and the AI will then just be able to add to that.

[46:55](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2815s) You see why that's preferable to the first one? Cool. Uh, looks great.

[47:01](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2821s) So we're getting closer now. And anyone following at home as well, you're not at home, but you get the idea, um, will hopefully see the same thing too and start developing the same instincts.

[47:11](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2831s) Let's open up for questions just while I'm sort of creating these GitHub issues.

[47:16](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2836s) Ba, ba, ba, ba. Or not GitHub issues, uh, local issues.

[47:20](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2840s) When will I stop using Windows? Never. What is your, uh-- Okay, we'll get to that later. [laughs]

[47:26](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2846s) How does AI, um, decide when to stop grilling? 'Cause AI can ask incessantly. Can we have a smarter way to decide the stop point? Yeah, it does tend to really, um, those grilling sessions can be super intense.

[47:36](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2856s) And the thing about these skills is you can tune them if you want to. If you feel like the AI is just absolutely hammering you, hammering you, hammering you, then you can just tell it to just pull back a little bit or get it to do, you know, stop points and that kind of thing.

[47:49](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2869s) So if that's a failure mode that you run into a lot, then you just, you know, change the skill.

[47:55](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2875s) Uh, do I still use, uh, be extremely concise, sacrifice grammar for the sake of concision? Um, there was a tip that I gave folks, um, hmm, five months ago, which is that to basically increase the readability of your plans.

[48:08](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2888s) So when you're using plan mode, then you can put it in your CLAUDE.md, and you can say, okay, yeah, approve that.

[48:17](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2897s) Let's open up CLAUDE.md. Do I have a CLAUDE.md? Maybe I don't. I do-- I really don't use CLAUDE.md very much. I'm just gonna put a dummy inside here. Um, when-- No.

[48:31](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2911s) When talking to me, uh, sacrifice grammar for the sake of concision. [keyboard clicking]

[48:40](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2920s) And this, um, prompt was, uh, really useful to me when I was reading the plans because it meant that the plans would come out, and they would be very concise, really nice, easy to read, often very, uh, concise.

[48:51](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2931s) But I've- I've since dropped this idea in preference to a grilling session because what I noticed w- it just-- I didn't want to read the plans. I wanted to get on the same wavelength as the LLM.

[49:02](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2942s) I wanted it to ask aggressive questions to me. And when I stopped reading the plans, I stopped needing them to be concise. So I think of the plans really in the destination document as, uh, the end state, and I don't need that end state to be concise.

[49:15](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2955s) Hopefully, that answers your question. Uh, what do I think will be the outcome of the [REDACTED:origin] standoff for future roles of PMs and other roles converging? Uh, I have no idea.

[49:26](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2966s) I'm not a pundit. I have no idea.

[49:30](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2970s) Uh, okay. So we should, uh, after a couple of approvals,

[49:37](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2977s) uh, end up with a set of issues. Now,

[49:41](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2981s) these issues that we're creating, they're designed to be independently grabbable, which means that this Kanban board ends up looking kind of like this, where you have

[49:53](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2993s) essentially a set of tickets with a whole load of independent relationships. So this one needs to be done before this one. This one needs to be done before this one, and this one, let's say we've got another one over here.

[50:05](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3005s) This one needs to be done before this one. This means that you can start to parallelize. You can start to get agents working at the same time on these tasks.

[50:15](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3015s) Because, yeah, this one needs to be done first, and then these two

[50:22](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3022s) can be grabbed at the same time by independent agents. Raise your hand if you've done any kind of parallelization work with agents. Okay, cool. So this allows you, um, to turn those plans into optimally kind of like into, uh, directed acyclic graphs, essentially, where you just are able to, um, essentially have three phases here, where you have

[50:47](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3047s) phase one. Ugh, let me grab and move that.

[50:51](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3051s) Uh, above this line here, you do this one. Then phase two, you do the two below it, and then phase three, you do this third one and add it onto there.

[51:03](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3063s) And when you think about there could be-- this could-- this is a relatively simple plan, but you could have many different plans operating all at once. It means that you can do really nice parallelization, and we'll talk more about that in a bit.

[51:13](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3073s) But that's why I prefer a Kanban board set up like this to a sequential plan because a sequential plan can really only be picked up by one agent. So this-- Where did it go?

[51:27](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3087s) Over here. Yeah, this plan here, this is really only one loop, right? Only one agent can work on these because we have numbered phases, and they're not parallelizable. Does that make sense?

[51:40](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3100s) Cool. So we've got our issues. Ah, come on. Stop asking me for-- Oh, no, it's creating them on GitHub. I really don't want that. Oh, no. You fool. [laughing]

[51:53](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3113s) Create them in issues instead. Nope. That's not precise enough. Uh, you fool. [laughing] Create them in local Markdown files instead, referencing the local version.

[52:11](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3131s) Sorry about this. So once we get to this point, we have a bunch of issues locally that we can start, um, looping over and implementing, and it's at this point that the human leaves the loop.

[52:29](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3149s) So, so far-- Let me pull up a, a proper overview of this kind of flow that we're exploring here.

[52:37](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3157s) So far, we have taken an idea. Zoom this in a bit for the folks at the back.

[52:47](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3167s) And we've grilled ourselves about the idea. We can skip over research and prototype, but we turn that into a PRD, into a destination document. We've then turned that PRD into a Kanban board, and all of those steps are human-reviewed.

[53:04](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3184s) And now, the implementation stage, we step back, and we let an agent, um, work through that Kanban board or multiple agents work through the Kanban board.

[53:15](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3195s) Now, what this means is that, yeah, we've spent a lot of time planning here, but it means that we've queued up a lot of work for the agent. We can think of this as kind of like the day shift and the night shift.

[53:25](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3205s) This is the day shift for the human, right? Planning everything, getting all the, uh, all the stuff ready. And then once we kick it over to the night shift, the AI can just work AFK.

[53:34](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3214s) But what does that look like? Well, so I'm just gonna-- Oh, yeah, just allow it. That's perfect.

[53:43](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3223s) So this looks like if we head to the next exercise,

[53:47](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3227s) which is, boo, boo, boo, boo, boo. Uh, in fact, the last exercise here, running your AFK agent.

[53:55](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3235s) Now, I've called this, uh, Ralph, really, 'cause it is a, it is essentially a Ralph loop. And this prompt here, I wanna walk through this really closely.

[54:06](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3246s) The first thing it's doing here is we're essentially going to run Claude, and we're gonna basically try to encourage it to work, um, completely AFK. I'll show you what the sort of script for this looks like in a minute.

[54:19](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3259s) But you say, okay, local issue files from issues are provided at the start of context.

[54:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3264s) The way we do that is if you look inside once.sh here inside the repo,

[54:29](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3269s) we have, uh, it's essentially just a bash script where we grab all of the issues, um, which are inside Markdown files, and we cat them into a local variable.

[54:41](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3281s) So that issues variable contains all of the issues that are in our entire backlog.

[54:47](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3287s) Then we grab the last five commits. I'll explain why in a minute. And then we grab the prompt, and we just run Claude Code with permission mode accept edits, and then just essentially just pass it all of the information.

[55:02](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3302s) This is what the implementer looks like. So that's what a very, very simple version of this sort of loop looks like. And of course, this is not a loop.

[55:09](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3309s) This is just running it once. The loop is in the AFK version up here, which is, uh, a fair bit more complicated, and the crucial part here is we're running it in Docker sandbox as well.

[55:22](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3322s) So I, I don't want you to install Docker on your laptops because we're just gonna be like, "You need to download a special image," and we're gonna tank the conference Wi-Fi if we do that.

[55:31](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3331s) So I'm, I am gonna demo this to you, but you, um, won't need to run this yourself. But I'll talk through this in a minute. But essentially, this once loop here,

[55:41](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3341s) ba-ba-ba-bom, we're just essentially running one version of the thing that we're going to loop again and again and again. So this is kind of like the human-in-the-loop version. And this is essential.

[55:54](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3354s) Running this again and again is essential because you're gonna see what the agent does and see how it ends up working. And any tuning that you need to add to the prompt, then you can do that.

[56:03](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3363s) Let's go into the prompt. Um, so local issue files are being passed in. You're gonna work on the AFK issues only. That makes sense. If all AFK tasks are complete, output this no more tasks thing.

[56:20](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3380s) And then the next thing, pick the next task. So

[56:26](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3386s) what we're doing here is we're essentially running a backlog or curating a backlog that our AFK agent is gonna pick up. That's the purpose of all of these, um, setups in the beginning.

[56:38](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3398s) In this, uh, all the way to this Kanban board here, we're just essentially creating a backlog of tasks for the night shift to pick up. And the night shift, this sort of Ralph prompt here, it's got its own idea about what a good task looks like, so next pick up.

[56:56](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3416s) I'm, uh-- I did talk about parallelization. I, I will show you this later, but this is essentially a sequential loop here. We're just gonna run one coding agent at a time.

[57:03](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3423s) This is a good way to just sort of, um, get your feet wet, essentially.

[57:09](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3429s) So it's prioritizing critical bug fixes, development infrastructure, then tracer bullets, then polish and quick wins and refactors. And then we just have a very simple kind of instruction on how to complete the task.

[57:21](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3441s) So we explore the repo, use TDD to complete the task. I'll get to that later.

[57:27](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3447s) And we then run some feedback loops. So let's, let's just try this, and let's just see what happens. So good. It's created the issue files. We should be good to go.

[57:36](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3456s) I'm gonna cancel out of this. Gonna clear, and I'm gonna run,

[57:40](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3460s) uh, where is it? Ralph once.sh. And you can feel free if you're following along to do the same thing.

[57:48](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3468s) So we can see it's just running Claude inside here with the prompt and with all of the issues that have been passed in. And while it's doing its thing,

[57:59](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3479s) you probably have some questions about this setup and about the decisions that I've made to essentially delegate all of my coding to AI, right? So let's, let's do a quick Q&A while it's, uh, getting its feet under.

[58:14](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3494s) Uh, okay. Ba-ba-ba-ba-ba. I'm gonna just remove those.

[58:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3503s) How do you retain negative decisions, things that you decided against, and rationales when persisting the results from the Grill Me session? Uh, great question. That's a very simple answer, which is the, in the PRD, uh, write a PRD section, there is a stuff at the bottom, a section of the things that are out of scope.

[58:41](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3521s) So the things we're not gonna tackle in this PRD, which is very important for giving a definition of done.

[58:47](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3527s) Feel free to ping on the Slido if you've got any more questions.

[58:51](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3531s) Uh, what's my front-end workflow? Okay, that's a great question. I'm gonna, I'm gonna answer that in a minute, I think.

[58:58](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3538s) How to deal with agents producing more code than we can review? How to properly parallelize and use multiple agents in a separate way? Okay, that's, um... There's two questions there.

[59:08](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3548s) Um, raise your hand if you feel like you're doing more code review now than you used to.

[59:16](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3556s) Yeah, definitely. Um, I don't think there's a way to avoid this.

[59:22](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3562s) If we delegate all of our coding to agents,

[59:27](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3567s) you notice that the implementation here is really the only AFK bit. We then also need to QA the work and code review the work, right? And if we are running these loops where it's essentially gonna implement four issues in one, it's hard to pair that with the dictum that you should keep pull requests small and self-contained, right?

[59:49](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3589s) Like, small self-contained pull requests means you're needing to do fewer loops or shorter loops or something. Or maybe you do like a big stack of PRs, but that seems horrible as well.

[1:00:00](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3600s) That's still just more separated code to review. I don't honestly know what the answer to this yet. I think we just need to be ready to be doing more code review, essentially.

[1:00:10](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3610s) Which is not fun. That's not a fun thing to say. That's not like, I don't know, I don't feel good saying that, but I do think it's probably the, the way things are going.

[1:00:18](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3618s) It's a great question. Uh, can we grab a couple of questions from the room as well? Let's not, we won't do the mic, but, uh, raise your hand if you've got a question for me immediately.

[1:00:31](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3631s) Yeah.

[1:00:32](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3632s) So the approach looks very linear from an idea to a QA code review. Of course, the real world is a lot more messy. So you have all these ideas that are parallel and, uh, nobody has the full picture.

[1:00:45](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3645s) And, uh, while you're working on something, something else comes in as like a bug.

[1:00:49](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3649s) Yeah.

[1:00:50](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3650s) How do you deal with the messiness? How do you tighten the feedback loop?

[1:00:53](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3653s) Great question. So the question was, if this all looks great if you're a solo developer, but actually how do you implement this in a team? How do you gather team feedback on this?

[1:01:02](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3662s) And my answer to that is that if you have an idea up there and- Essentially, the sort of journey from the idea to the destination is something you need to figure out with the team, right?

[1:01:15](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3675s) So all of this stuff up here, this is kind of like team stuff. You know what I mean? This ... So if you have an idea, and you do a grilling session on it, and you have a question that you don't know how to answer, then you need to loop in your team, as we described before.

[1:01:28](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3688s) Then you might need to go, okay, look, we just need to build a prototype of this. We need to actually hash this out. We need something that the domain experts can fiddle with.

[1:01:36](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3696s) Ooh, okay, we might need to integrate a, a third-party library into this. We might need to do some research. We might need to actually kind of like, um, ping this back and forth and find a third-party service that we can get the most out of.

[1:01:48](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3708s) We might need to go back with the information that we gathered there to the idea phase. So all the way up to the sort of PRD in the journey, that's something you need to involve your team with.

[1:01:57](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3717s) That's something where these assets are gonna be shared and argued over, and you're gonna have requests for comment on them, and that, that loop is gonna just keep grinding and grinding until you figure out where you're going.

[1:02:09](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3729s) Once you figure out where you're going, then you can start doing the Kanban board implementation. But this is essentially super arguable, and the ... you'll be bouncing back and forth between the phases.

[1:02:18](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3738s) Does that make sense? Yeah.

[1:02:20](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3740s) Would you not need a PRD for your prototype?

[1:02:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3743s) Say again, sorry.

[1:02:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3743s) Would you not want to have a PRD for your prototype?

[1:02:26](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3746s) The question was, do you want to go through this whole session just to sort of create a prototype? Do you not need a PRD for your prototype as well?

[1:02:33](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3753s) Let's just quickly talk about prototypes for a second. Um, there was a question about how do you make this work for front-end?

[1:02:39](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3759s) Like, how do you ... Because front end is, like, really sensitive to human eyes. You need human eyes looking at the front end all the time to make sure that it looks good.

[1:02:48](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3768s) AI doesn't really have any eyes. It can look at code, but it ... Front end is multimodal. And so my experiences with trying to plug AI into, um, let's say agent-browser or Playwright MCP to give it ...

[1:03:04](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3784s) You can give it tools to allow it to look through a front end and sort of look at images, but in my experience, the, um, it's not very good at that yet, and it can't create a nice front end in a mature code base.

[1:03:16](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3796s) It can sort of spit one out. But what it can do is you say, "Okay, uh, I want some ideas on how, uh, this front end might look. Give me three prototypes, um, that I can click between in a throwaway, uh, throwaway route that I can decide which one looks best."

[1:03:32](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3812s) And you take the asset of that prototype, and you then feed it back into the grilling session, or you get feedback on it, blah, blah, blah, blah, blah. That answer your question kind of thing?

[1:03:41](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3821s) The prototype is just, you know, it's messy. It's supposed to give you feedback early on in the process. So that's a great way of working with front-end code, great way of looking at software architecture in general.

[1:03:50](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3830s) Let's go one more question. Yeah.

[1:03:51](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3831s) Yes. In your system, how do you integrate respecting an architecture, a design with API contracts and fitting with your larger system, uh, security constraints, all kinds of constraints like that?

[1:04:05](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3845s) Yeah. There's a lot in that question. The question was, how do you conform with existing architecture? How do you do, um,

[1:04:12](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3852s) how do you make it conform to the code standards, like, of your code base or-

[1:04:16](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3856s) Yeah, the architecture design APIs-

[1:04:19](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3859s) Yeah

[1:04:19](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3859s) ... security rules that constrains your design.

[1:04:22](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3862s) Yeah. I'm gonna answer that in a bit, if that's okay. So hopefully, we have started to get some stuff co- cooking. It's just pinging on the explore phase here.

[1:04:36](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3876s) Hmm, tempted to just start running it AFK.

[1:04:41](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3881s) Maybe I will, maybe I won't. Um, what it's essentially doing is it's exploring the repo. It's going to then start implementing based on what we wanted. Let's actually a- have one more question just while it's running.

[1:04:51](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3891s) Yeah.

[1:04:52](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3892s) Why not have an AI QA step after or before the human reviews?

[1:04:58](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3898s) Yeah. So question was, why do you not get AI to QA?

[1:05:05](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3905s) AI to QA. That's ... [laughs] I just got, uh, jargon overload for a second. Um, why do you not get AI to, uh, test its own code? Now, of course, you absolutely can.

[1:05:14](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3914s) And I think while it's doing ... While it's cooking here, okay, it's got a clear picture of the code base. It's assessing the issues. It's doing issue [REDACTED:generic_id]'s next task.

[1:05:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3924s) I'm again gonna show you that in a bit, I think. The sort of, uh ... Because you definitely should do an automated review step as part of implementation. So you have your implementation.

[1:05:35](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3935s) You should then, because tokens are pretty cheap, and AI is actually really good at reviewing stuff, you should get it to review its own code before you then QA it.

[1:05:43](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3943s) I've found that that catches a ton of different bugs, and

[1:05:48](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3948s) the way that works is, I will just do a little diagram, is if you have, let's say, an implementation that sort of like used up a bunch of tokens in the smart zone, if you get it to sort of try to do its reviewing, it's gonna be doing the reviewing in the dumb zone.

[1:06:05](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3965s) And so the reviewer will be dumber than the thing that, that actually implemented it. If we imagine this is the, uh, let's be consistent. That's the review. That's the implementation.

[1:06:15](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3975s) Whereas if you clear the context, then you're essentially gonna be able to just review in the smart zone, which is where you wanna be.

[1:06:27](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3987s) Let's see how our implementation's doing. Okay, good. It's generating a migration. That looks pretty nice. We're getting some code spitting out.

[1:06:37](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3997s) And while I'm sort of like, aha, here we go. TDD.

[1:06:43](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4003s) Let's talk about TDD, and then I think we'll have a little, another little break. TDD, I've found, is absolutely essential for getting the most out of agents. Uh, raise your hand if, uh, you know what TDD is.

[1:06:56](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4016s) Cool. Okay. TDD is test-driven development. What it's essentially doing is it's doing a, something called red-green refactor And if you look in the code base, you'll be able to find a, um, a skill which really describes how to do red, green, refactor, and teaches the AI how to do it.

[1:07:13](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4033s) So what it's doing is it's writing a failing test first. So it's saying, "Okay, I've broken down the idea of what I'm doing, and I'm just gonna write a single test that fails, and then I need to make the implementation pass."

[1:07:28](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4048s) I have found that, first of all, this adds tests to the code base, and this, this tends to add good tests to the code base. And so we've got this kind of gamification service.

[1:07:38](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4058s) It looks like it's using some existing stuff to create a test database. Test fails because the module doesn't exist yet. Okay, we've confirmed red, and then it goes and hopefully runs it, and it passes.

[1:07:52](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4072s) I found that, uh, raise your hand if you've ever had AI write bad tests.

[1:07:58](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4078s) Yeah. It tends to try to cheat at the tests because it's sort of doing it in layers. It will do the entire implementation, and then it will do the entire test layer just below it.

[1:08:08](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4088s) Uh, I'm just gonna say, yes, you're allowed to use npx vitest. And using this technique, it generally is a lot harder to cheat because it's sort of instrumenting the code before it's then writing the code.

[1:08:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4104s) So I find that TDD is so, so good for places where you can pull it off, and in fact, it's so good that I sort of warp my whole, uh, technique around getting TDD to work better.

[1:08:35](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4115s) I can see some drooping eyes. It is so hot in here. You cannot imagine how hot it is up here. Let's take another five-minute comfort break. Let's come back at quarter to, I think.

[1:08:46](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4126s) Have a nice, generous one. And we'll be back in about six, seven minutes, and I'll talk about how, uh, I think about modules, think about constructing a code base to make this possible.

[1:08:57](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4137s) I've just been sort of fiddling with the AI here, and we have ended up with some, with a commit. So we have something to test. Issue number two is complete.

[1:09:05](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4145s) Here's what was done. This is kind of what it looks like when a Ralph loop completes, is you end up with a little summary. Um, and we have now something we can QA.

[1:09:15](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4155s) Because we did the feedback loops, be- or because we did the tracer bullets, because we were, uh, said, "Okay, give us something reviewable at the end of this," we can immediately go and QA it.

[1:09:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4164s) Now, there's nothing, uh, less exciting than watching someone else QA something, but hopefully, we can have a little play. Let's just check that it, uh, works at all. In fact, before I go there, I just want to sort of work through what just happened, which is we see that it's created some stuff on the dashboard,

[1:09:45](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4185s) and it then ran the feedback loops. So it then ran the tests and the types.

[1:09:51](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4191s) Now, TDD obv- is obviously really important, and it's really important because these feedback loops are essential to AI, essential to get AI to produce anything reasonable. Because without this, AI is totally coding blind, right?

[1:10:06](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4206s) You have to, have to, um... If, if your code base doesn't have feedback loops, you're never ever, ever gonna get decent AI, decent output out of AI. And often, what you'll find is that the quality of your feedback loops influences how good your AI can code, essentially.

[1:10:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4224s) That is the ceiling. So if you're getting bad outputs from your AI, you often need to increase the quality of your feedback loops. We'll talk about how to do that in a minute.

[1:10:35](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4235s) Now, so it ran, uh, npm run test, npm run type check. It got one type error, and it needed to fix it with a nice bit of TypeScript magic.

[1:10:44](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4244s) Very good. Yeah, type or level threshold's number. Okay.

[1:10:49](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4249s) Ugh, you see why I stopped teaching TypeScript? 'Cause just AI knows everything now. Um,

[1:10:54](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4254s) so and it ran the test, and it passed, and it's looking good. So we now end up with two hundred and eighty-four tests in this repo. Pretty good.

[1:11:03](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4263s) I, I do find, uh, front-end really hard to test here. We're essentially just testing the service. So we've created a gamification service, if we look up here,

[1:11:13](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4273s) and then we have a test for that service. You can see the, the service and the test itself. Now, if I was doing code review here, I would then go to rev- I would first go to review the tests, make sure the tests were testing reasonable things, and then go and kind of review the code itself just

[1:11:28](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4288s) to make sure that it's, it's not doing anything too crazy, right? The essential thing is I need to actually, um, look at the dashboard. I'm going to log in as a student.

[1:11:40](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4300s) Oh, if it'll let me. Maybe it won't let me. Come on, son. There we go. Let's log in as Emma Wilson, head into Courses. Uh, let's say I've got an introduction to TypeScript.

[1:11:52](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4312s) Continue learning. Uh, yes, I completed this lesson. Something went wrong. I imagine it's because I don't have,

[1:12:03](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4323s) uh, SQLite error. I don't have the right table. So I need a table point events. Point events is a strange table name. I'm not sure quite what it was thinking there.

[1:12:12](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4332s) Uh, let's suspend. Let's run, uh, NPMDB migrate or push, I think.

[1:12:19](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4339s) I can't remember which one it was. But you kinda get the idea, right? I, I'm not gonna subject you to, uh, watching me do QA because it's so dull.

[1:12:28](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4348s) Um, but at this point, I would essentially go back in. I would, um... Let me open the project back up.

[1:12:35](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4355s) Uh, and I would-- This, this is a crucial moment, um, and it's so important to, um, QA it manually here because QA-- Oh, dear, oh, dear, what's gone wrong?

[1:12:46](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4366s) There we go. QA is how I then, um, impose my, uh, opinions back onto the code base, how I impose my taste. What you'll often find is that, um, there are teams out there who are trying to automate everything, like every part of this process, and they will tend to-

[1:13:06](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4386s) Uh, if you try to, like, automate the sort of creation of the idea, automate, uh, the QA, automate the research, automate the prototype, you end up with, uh, apps that I feel just lack taste and are bad.

[1:13:22](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4402s) Maybe they just don't work, or they, they don't even work as intended, or there's just no eye. You need a human touch when you're building this stuff because without that, you just end up with slop.

[1:13:32](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4412s) And we are not producing slop here. We're trying to produce high-quality stuff, and so that's what the QA is for.

[1:13:39](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4419s) So I'm gonna do two things in this final section, which is I'm gonna first tell you how to-- There's probably a question in your mind here, which is, let's say I have a code base that I'm working on, and it's a bad code base.

[1:13:54](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4434s) It's a code base that's, like, really complicated, uh, the AI just never does good work in, and maybe actually most humans that go into that code base don't do good work.

[1:14:03](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4443s) How-- What-- How do I improve that code base? And the second thing is I'll show you my setup for parallelization. So let's go with, um, bad code first.

[1:14:14](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4454s) Now, where is it? Where's the diagram? Here it is.

[1:14:20](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4460s) In his book, um, The Philosophy of Software Design, John Ousterhout talks about

[1:14:26](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4466s) the ideal type of module. And let's imagine that you have a code base that looks like this. Each of these, uh, blocks here are individual files, and these files export things from them.

[1:14:38](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4478s) You know, they have, um, things that you pull from the files that you then use in other things. And so you might have these weird dependencies where this file over here might rely on this file or might rely on that file, for instance.

[1:14:49](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4489s) Now, if these files are small and they don't kind of ex-- like export many things, then John Ousterhout would call these shallow modules, essentially, where they're not very, um...

[1:15:02](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4502s) They kind of look like, uh, this. If I-- Mm, actually, no, I can't, can't make a good diagram of it. They're essentially lots and lots of small chunks. Now, this is hard for the AI to navigate because it doesn't really understand the dependencies between everything.

[1:15:15](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4515s) It can't work out where everything is. You know, it has to sort of manually track through the entire graph and go, okay, this relies on this. This one relies on this one.

[1:15:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4523s) This one relies on this one. And it's then also hard to test this as well because where do you draw your test boundaries here? Do you test each module individually?

[1:15:35](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4535s) Like just literally draw a test boundary-- No, don't do that. Around this one?

[1:15:40](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4540s) And then maybe another test boundary around the next one, and then the next one?

[1:15:46](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4546s) Or should you sort of do big groups of it? Should you say, okay, we're gonna test all of these related modules together and just sort of, you know, hope and pray that they work?

[1:15:57](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4557s) Now, this means that if-- I think that bad tests mostly look like that, where the AI essentially tries to sort of wrap every tiny function in its own test boundary and then just sort of test that tho-those individually work.

[1:16:12](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4572s) But what that does is it means that when, let's say, this module over here calls those two,

[1:16:19](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4579s) so it depends on both of these, then this module might misorder the functions, or there might be sort of stuff inside that poor module that's worth testing on its own.

[1:16:29](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4589s) And if you then wrap this in a test boundary, what do you do? Do you mock the other two modules? How does that work?

[1:16:37](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4597s) So actually figuring out how to, um, build a code base that is easy to test is essential here because if our code base is easy to test, then our code-- our feedback loops are gonna be better, and the AI is gonna do better work in our code base.

[1:16:52](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4612s) Does that make sense? So what does a good code base looks like-- look like?

[1:16:57](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4617s) Well, not like that. It looks like this,

[1:17:03](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4623s) where you have what John Ousterhout calls deep modules, modules that have a little interface on there that expose a small, simple interface that have a lot of functionality inside them.

[1:17:16](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4636s) Now, what this means is that these are easy to test because you just-- Let's say that there's a dependency between this one and this one.

[1:17:25](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4645s) My arrow working? Yeah, there we go. Then

[1:17:30](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4650s) what you do is you just wrap a big test boundary around that one module, around this one up here, and you're gonna catch a lot of good stuff

[1:17:40](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4660s) because there's lots of functionality that you're testing, and really the caller, the person calling the module, is gonna have a simple interface to work from. So it's not, not too tricky.

[1:17:50](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4670s) That makes sense. Deep modules versus shallow modules. This is good. This shallow version is bad. And what I find is that unaided, um, or if you don't,

[1:18:02](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4682s) uh, if you don't watch AI carefully, it's gonna produce a code base that looks like this. So you need to be really, really careful when you're directing it. And that's why, too, is that if we look inside the PRD--

[1:18:16](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4696s) Uh, where is the PRD gone? It's inside the issues. It's inside the gamification system. Uh, not found. Of course it's not. Here it is.

[1:18:25](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4705s) Then I have, uh, inside here, data model, the modules. So it's specifically saying, okay, this gamification service is a new deep module which we're going to test around. It's gonna have this particular interface, and it's going to have, um-- Okay, we're modifying the progress service too.

[1:18:46](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4726s) We're modifying the lesson route. We're modifying the dashboard route, et cetera. So it-- I'm being really specific about the modules that I'm editing, and I'm making sure that I keep that module map in my mind at all times throughout the planning and then throughout the implementation.

[1:19:00](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4740s) That make sense? Very, very useful. It's useful for one other reason too. Not only does it make your app more testable, but you get to do a little mental trick.

[1:19:11](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4751s) And I'm gonna refill my water while you wait for what that is.

[1:19:18](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4758s) Uh, let me, let me get a question from you [REDACTED:gender]. So raise your hands if you feel like,

[1:19:27](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4767s) uh, if you feel like you're working harder than ever before with AI.

[1:19:32](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4772s) Yeah. Uh, raise your hands if you feel like you know your code base less well than you used to.

[1:19:40](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4780s) Yeah. This is a real thing. Um, because we're moving fast, because we're delegating more things, we end up losing a sense of our code base, and if we lose the sense of our code base, we're not going to be able to improve it, and we're essentially delegating the shape of it to AI.

[1:19:59](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4799s) I don't think that's good. But then how do we,

[1:20:03](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4803s) how do we make it so that we can move fast while still keeping enough space in our brains? I think that this is a way to do it. Because what you're doing here is not only are you thinking about creating big shapes in your code base, big services.

[1:20:19](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4819s) What I think you should do is design the interface for these modules, but then delegate the implementation. In other words, these modules can become like gray boxes, where you just need to know the shape of them, you need to know what they do and sort of how they behave, but you can delegate the implementation of those modules.

[1:20:38](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4838s) I found this is really nice. I don't necessarily need to code review everything inside that module. I don't necessarily need to know everything of what it's doing. I just need to know that it behaves a certain way under certain conditions, and that it does its thing.

[1:20:50](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4850s) So it's kind of like, okay, I've got a big overview of my code base, and I understand kind of the shapes inside it, understand what the interfaces all do, but I can delegate what's inside.

[1:21:01](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4861s) I found that has been a really nice way to retain my sense of the code base while preserving my sanity. Make sense?

[1:21:12](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4872s) And so you might ask, how do I take a code base that looks like this, and then turn it into a code base that looks like this? How do I deepen the modules?

[1:21:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4883s) Well, we have, hopefully it's in here, pretty sure it is. We have a skill, and that skill is called Improve Code Base Architecture. [laughs]

[1:21:33](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4893s) Nice and direct. Uh, let's run it. What this skill is gonna do is it's essentially just gonna do a, a scan of our code base and looking for what's available here.

[1:21:43](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4903s) And feel free to run this yourself if you're, um,

[1:21:46](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4906s) uh, running the exercises. And it's exploring the architecture, exploring, um, essentially how to work within this code base, and it's going to attempt to, uh, find places to deepen the modules.

[1:22:00](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4920s) Pretty simple. One really cool, um, thing that it found here is part of my, uh, part of my course video manager app is a video editor, a video editor built in the browser, which is really hardcore.

[1:22:13](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4933s) Uh, it's a decent bit of engineering. And I wanted a way that I could wrap the entire front end all the way to the back end in, like, a single big module, so that I could test the fact that I press something on the front end, and it goes all the way to the back end.

[1:22:27](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4947s) And so I found a way, essentially by using a kind of discriminated union between the two types here, by sort of-- I, I was able to use this, uh, skill to essentially have a huge, great big module that just tested from the outside or was testable from the outside this video editor infrastructure.

[1:22:45](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4965s) And it meant that AI could see the entire flow, could act on the entire flow, and test on the entire flow. And honestly, it was just night and day in terms of the, uh, ability of AI to actually make changes.

[1:22:57](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4977s) 'Cause AI working on a video editor is pretty brutal if you don't give it good tests. So that is-- Honestly, I-- If you take one thing away from today, just try running this skill on your repo and see what happens.

[1:23:10](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4990s) Let's go to Slido. Let's ask a, uh, check a couple of questions just while this is running.

[1:23:15](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4995s) So let's see. Have you tried Claude's Auto Mode with Claude enable Auto Mode? Uh, that way you can avoid many of the obvious permission checks. We'll talk about permission checks in a second.

[1:23:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5004s) Do I keep the markdown plans and issues for later reference?

[1:23:29](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5009s) Okay. This is a great question. So let's say that you, uh, have a great idea, you turn it into a PRD,

[1:23:40](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5020s) raise-- and you then implement that PRD, and the PRD is essentially done. Raise your hand if you keep that information in the repo. So you turn it into a markdown file.

[1:23:50](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5030s) Raise your hand if you want to keep that around.

[1:23:53](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5033s) Cool. Okay. And raise your hand if you, if you don't want to keep it around, if you want to get rid of it as soon as possible. Yeah. This is, I think, an,

[1:24:02](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5042s) a question that doesn't have a clear answer. What I'm really scared of

[1:24:08](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5048s) with any documentation decision is that, let's say that we have a PRD for this gamification system, we keep it in the repo. We go on, go on, go on.

[1:24:17](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5057s) Let's say a month later, we want some edits to the gamification system. And we go in with Claude, and it finds this old PRD and says, "Yes, I found the original documentation for the PRD system."

[1:24:28](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5068s) Well, it turns out that the actual code has changed so much from the original PRD that it's almost unrecognizable. The names of things have changed. The, um, file structure has changed.

[1:24:36](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5076s) Even the requirements may have changed. We might have actually tested it with users. This is doc rot, where the documentation for something is rotting away in your repo and influencing Claude badly, or Claude agents badly.

[1:24:50](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5090s) So I tend to not keep it around. I tend to get rid of it. And for me, because my setup uses GitHub issues, I just mark it as closed.

[1:24:59](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5099s) It can fetch it if it wants to, but it's got a visual indicator that it's done. So I tend to prefer ditching these.

[1:25:07](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5107s) Thoughts on the beads framework from Steve. Uh, I've not tested it, but it seems like sort of, um, another way to manage Kanban boards and issues. Seems, uh, very good, but I've not tried it.

[1:25:18](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5118s) Um- And let me just quickly check the, uh, setup here.

[1:25:26](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5126s) Let's take a couple of questions from the room. Anybody got any questions at this point about anything that we've covered so far, especially this last bit? Yes.

[1:25:34](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5134s) Yeah. So it was, uh, interesting your answer about, like, the Markdown files with the reason we can say we'll create like code rot. How about migrations, like with migration files?

[1:25:44](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5144s) We can also squash them after that in that case?

[1:25:47](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5147s) Like database migrations?

[1:25:49](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5149s) Yeah.

[1:25:51](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5151s) I don't know. [laughs] I hope that answers your question. I'm so sorry. [laughs] No, no. I think database migrations are a different thing because you have a sort of running record of exactly what changed, and it's more deterministic.

[1:26:02](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5162s) And I think... Yeah, it's an interesting analogy. I'm not sure. Let's talk about it afterwards.

[1:26:09](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5169s) That's a good way of saying I have no idea. [laughs] Yeah, yeah.

[1:26:12](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5172s) So you mentioned that you don't review the PRD. You mentioned you don't review the PRD once it's done.

[1:26:16](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5176s) Sorry, [REDACTED:gender]. Um, I'm just trying to listen to this guy's question.

[1:26:18](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5178s) You mentioned you don't read the PRD once it's done. Have you considered, uh, using a deep think like ChatGPT version where it tells, "Look at this PRD and tell me if you can improve it."

[1:26:29](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5189s) The f-

[1:26:29](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5189s) It takes about an hour.

[1:26:31](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5191s) Yeah. The question- [laughs] [laughs] The question here is, um,

[1:26:35](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5195s) should I, um, in the sort of early planning stage, be trying to optimize the plan? This is something I actually see a lot of people doing, and it's a really good, um, idea.

[1:26:45](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5205s) So when you... Br-br-br-br-br-br-br. Let's go back to the phases. So let's say that you have all of these phases here,

[1:26:55](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5215s) and you, uh, you get to the point where you've sort of figured out everything with the LLM. You understand where you're going. You've created this sort of, um, journey destination document here.

[1:27:05](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5225s) How do you then, uh, like should you then try to optimize and optimize and optimize that PRD until it's the perfect PRD you can possibly imagine? I don't think there's a lot of value in that because I think the journey is really just sort of a hint of where you wanna go, and the place that you need

[1:27:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5243s) to be putting the work is in QA. And that you can sort of do that AFK, I suppose, but in my experience, you're not gonna get a lot of juice out of it.

[1:27:31](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5251s) Like, it's the, the thing that really matters is getting alignment with the AI, which is you do in the grilling f- session initially.

[1:27:40](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5260s) Let's have one more question. Have I got any more? Yeah.

[1:27:42](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5262s) How do you get, in, in your workflow, to get it to code the way you want it to code, and so by the time you get to code review, it's at least familiar, uses the libraries you want it to use and-

[1:27:52](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5272s) Yeah. Um, we had this question before actually, which was like, uh, how do you, uh, enforce your coding standards on the agents, essentially? How do you get it to code how you want it to code?

[1:28:02](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5282s) Now, there's essentially two different ways of doing it. Um, you've got... Brr, brr. Come on. Push,

[1:28:11](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5291s) and you've got pull. What do I me-mean by push and pull?

[1:28:17](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5297s) Um, push is where you push instructions to the LLM. So you say, okay, if you put something in CLAUDE.md, uh, talk like a pirate, that instruction is always going to be sent to the agent, right?

[1:28:31](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5311s) So that is a push, actually. You're pushing tokens to it. Pull is where you give the agent an opportunity to pull more information. And

[1:28:42](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5322s) that's, for instance, like skills. So a skill is something that can sit in the repo, and it has a little description header that says, "Okay, agent, you may pull this when you want to."

[1:28:53](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5333s) My thinking, my current thinking about code review and about coding standards looks like this. When you have an implementer...

[1:29:03](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5343s) What's going on? There we go. Implementer. I'm gonna make this less red in a second.

[1:29:09](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5349s) Um, then you want the coding standards to be available via pull. If it has a question, you want it to be able to sort of answer it. But if you then have an automated reviewer afterwards, then you want it to push.

[1:29:24](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5364s) You wanna push that information to the reviewer. You wanna say, "These are our coding standards. Um, make sure that this code, um, follows them." So if you have skills, for instance, then you want to push that stuff to the reviewer, so the reviewer has both the code that's written and the coding standards to compare to.

[1:29:42](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5382s) Hopefully, that answers your question. I can show you an automated version of this as well, actually. Um, yeah, let's do that now, just while it's fresh in my mind.

[1:29:50](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5390s) I recently, um, spent, uh, maybe a week or so, uh, building this thing called Sandcastle. And Sandcastle is a-- I was sort of unhappy with the options out there for, um, running agents AFK.

[1:30:07](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5407s) And what this does is it's essentially a TypeScript library for running these loops. So you have, uh, a run function that creates a worktree, um, sandboxes it in a Docker container, and then allows you to run a prompt inside there.

[1:30:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5423s) And in that worktree then, it's just a Git branch, and you have that code, and you can then merge it later.

[1:30:29](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5429s) If I open up, um, there are some really, really nice ways of viewing this, and it essentially allows you to run these kind of automated loops and allows you to parallelize across multiple different agents really simply.

[1:30:45](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5445s) So I'll go into my Sandcastle file, go into main.ts here, and let's just walk through this.

[1:30:51](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5451s) So this is kind of like... I showed you, um, a sort of version of the Ralph loop earlier. This is where we take it from sequential into parallel.

[1:31:01](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5461s) We have here, first of all, a planner that takes in, it's has a plan prompt here, that looks at the backlog and chooses a certain number of issues to work on in parallel.

[1:31:13](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5473s) Remember I showed you that Kanban board where it had all the blocking relationships? It works out all of the phases. So this one will say, okay, uh, let's say we have, uh, you can ignore all this blue code here.

[1:31:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5483s) This is essentially Just a set of issues, GitHub issues, with a title and with a, a branch for you to work on. And then for each issue, we create a sandbox,

[1:31:38](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5498s) and then we run an implementer in that sandbox, passing in the issue number, issue title, and the branch. This is like the loop that we ran just before.

[1:31:46](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5506s) Then, if it created some commits, we then review those commits. This is essentially the loop.

[1:31:53](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5513s) What do we do with those commits? We pass those into a merger agent,

[1:32:01](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5521s) which takes in a merge prompt, takes in the branches that were created, takes in the issues, and it just merges them in. If there are any issues with the merge, you know, with the types and tests and that kind of thing, it solves them.

[1:32:11](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5531s) And this has been my, uh, flow for quite a while now for working on most projects. It works super, super well. And, uh, yeah, I recommend you check out Sandcastle if you want to sort of learn more.

[1:32:23](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5543s) And to answer your question properly is that in the reviewer,

[1:32:27](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5547s) uh, I would push the coding standards. In the implementer, I would allow it to pull. And I'm actually using, uh, Sonnet for implementation and Opus for, um, reviewing, 'cause I consider reviewing sort of...

[1:32:40](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5560s) I need, I need the smarts then. Any quest- actually, let, let me, uh, before we do more questions, let's go back here. Okay, where are we at? Okay.

[1:32:53](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5573s) We're sort of zooming everywhere in this, uh, talk because I'm kind of having to run things in parallel, so let's go back to the improve code base architecture. It has finally finished running, and it's found a bunch of architectural improvement candidates.

[1:33:06](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5586s) So it's got essentially a cluster of different modules that are all kind of related that could probably be tested as a unit. Got number one, the quiz scoring service.

[1:33:15](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5595s) There's some reordering logic extraction as well. It has arguments for why they're coupled, and it has a dependency category as well. So local substitutable in SQLite with in-memory test DB.

[1:33:28](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5608s) Quiz scoring service currently has zero tests. This is the biggest gap. So this is what it looks like when we come back of, uh, improve code base architecture.

[1:33:37](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5617s) Okay. So we have nominally kind of 17 minutes left. I don't know about you, but I'm knackered. [laughs]

[1:33:47](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5627s) Um, I want to... Let, let me kind of sum up for you, 'cause I think we're sort of reaching the end of our stamina. I'm gonna be available for the full time if you wanna, um, come and ask me questions.

[1:33:59](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5639s) Um, I might do one more check of the Slido, but let's kind of sum up where we've got to.

[1:34:04](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5644s) So this is essentially the flow, where throughout this whole process, we're bearing in mind the shape of our code base. This is not a spec-to-code compiler. This is not an AI that's sort of just, like, churning out code.

[1:34:21](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5661s) We are being very intentional with the kind of modules and the shape of the code base that we want. We are making sure that we are a- as aligned as possible by using the grilling session, by really hammering out our idea.

[1:34:32](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5672s) We're not over-indexing into the PRD. We're not trying to read every part of it. We're not thinking too much about it even. We're then just turning that into a set of parallelizable issues which can be worked on by agents in parallel.

[1:34:44](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5684s) We implement it, and we QA and code review the hell out of it and then keep going back to that implementation. One thing I didn't really mention is that in the QA phase, what the QA phase is for is creating more issues for that Kanban board.

[1:34:57](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5697s) So while it's implementing even, you can be QA-ing the stuff and going back, adding more issues, and the Kanban board just allows you to add blocking issues kind of, um, sort of infinitely really.

[1:35:07](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5707s) And then once that's all done, once you've got code that you're happy with, once you've got work that you're happy with, then you can share it with your team, and you can get a full review.

[1:35:15](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5715s) So this is kind of like, once you get here, this is kind of one developer or maybe a couple of developers sort of, um, managing this, and then it's kind of up to you to figure out how to merge it back in.

[1:35:27](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5727s) Of course, all of this can be customized by you. This is just something that I have found works. I'm not trying to, like, sell you on a kind of approach here.

[1:35:37](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5737s) What I recommend, if you take one thing away from this session, is that you should head back, you should head to Amazon and just buy a ton of those old books because, I mean, I just found it so enlightening reading them.

[1:35:48](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5748s) Uh, you know, pre-AI writing is always, like, a, a really fun to read anyway. [laughs] And

[1:35:56](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5756s) I just, on every single page, I found that there was something useful and something interesting to, to read. So thank you so much. Thank you for putting up with the heat.

[1:36:04](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5764s) Um, hopefully, your body temperatures will reset soon. Uh, thank you very much. [audience applauds] [upbeat music]
