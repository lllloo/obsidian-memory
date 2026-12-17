---
title: Evals Are Not Unit Tests — Ido Pesok
description: AI Engineer 官方閱讀版，Vercel v0 講者拆解 AI evals 與傳統單元測試的本質差異與實務做法，附逐字稿
created: 2026-12-17
updated: 2026-12-17
source: https://ai.engineer/talks/L8OoYeDI_ls-evals-are-not-unit-tests
published: 2025-08-06
tags:
  - ai-agent
  - evaluation
  - testing
---

> 本檔以 defuddle 取自 AI Engineer 官方閱讀頁，正文後附官方機器逐字稿（閱讀頁上的逐字稿為動態載入，故改由閱讀頁提供的 Transcript API `https://ai.engineer/api/data/transcript?slug=evals-are-not-unit-tests&format=json` 取得 JSON，按約 22 秒或每 12 段合併成段落並加上 YouTube 時間連結，文字未改寫；機器逐字稿可能含專有名詞辨識誤差）。對應 YouTube 影片 ID `L8OoYeDI_ls`（`https://www.youtube.com/watch?v=L8OoYeDI_ls`，長約 15:21，2025-08-06 上傳）。`published` 取該影片在 YouTube 的上架日（美西時間）。閱讀頁為主辦方改寫版，細節以逐字稿原文與一手回查為準。

![](https://i.ytimg.com/vi/L8OoYeDI_ls/hqdefault.jpg)

## Slide chapters

41 slide and demo groups · Timestamps are approximate.

![The v0 logo above a description of Vercel's full-stack vibe coding platform.](https://assets.ai.engineer/sites/aiecode2025/sha256/9e3929eb995253afaaa9dfeebffb52ad9310535818f7a9d12a4395effc70d990.webp)

Introducing v0 0:18 Vercel’s v0 is a full-stack vibe coding platform for prototyping, building on the web, and expressing new ideas.

![A collage of social posts showcasing apps and websites built with v0.](https://assets.ai.engineer/sites/aiecode2025/sha256/6e6c3671aebaa69e41f05e43d3b2189554cbe487b9f341e1d5311b12d97e0e94.webp)

Examples built with v0 0:25 Eight Twitter posts show what people built with v0, from a paper typesetting editor to an esports hub. Kithbook displays contacts as cards for busy founders, while Deepfi connects steps in an AI workflow.

![Four interface screenshots show creating a repository, selecting a branch, syncing changes, and confirming GitHub sync.](https://assets.ai.engineer/sites/aiecode2025/sha256/b0e162032ddb886f1f48e86fb818cd2de1c01400820bdcc24bffb3bcdb1e04cb.webp)

GitHub Sync 0:34 GitHub Sync pushes generated code to a repository and pulls changes into chat. The screenshots show repository creation, branch selection, and sync status; the speaker also mentions opening PRs.

![A chart shows total v0 messages rising from near zero in July 2024 to over 100 million by May 2025.](https://assets.ai.engineer/sites/aiecode2025/sha256/79afbf1847b0ce1d72764d6eb24fdb468837a1246f1b2f3ada08c51e11eeec23.webp)

100M Messages Sent 0:50 v0’s total messages rose from near zero in July 2024 to over 100 million by May 2025, with the curve steepening over time.

![Title slide introducing evaluations at the application layer.](https://assets.ai.engineer/sites/aiecode2025/sha256/0a1d53cce5642700278e585b8ffc9ad77e692fcdad74bd47933fe3fcc32ae7ab.webp)

An introduction to evals, at the application layer 0:59 The talk introduces evals for an application's users, apps, and data, focusing on whether a model works for a specific use case.

![A slide describes an app that counts letters in fruit, accompanied by fruit images.](https://assets.ai.engineer/sites/aiecode2025/sha256/ff14157f66b7a9ce756e0f96d96d9d5e6705a51934e69514a7efe182e90cc5d8.webp)

An app that counts the letters in fruit 1:29 The talk introduces Fruit Letter Counter, an example app that counts the letters in fruit.

![Vision for a fruit letter-counting app: create a logo with ChatGPT, generate the UI and backend with v0, and ship.](https://assets.ai.engineer/sites/aiecode2025/sha256/f75d948714c051520fb5ca5d4b975ab51128bd046c76a487fa29de2aede0419c.webp)

Vision 1:44 A tongue-in-cheek plan for Fruit Letter Counter: use ChatGPT for the logo, v0 for the UI and backend, and ship. The premise riffs on counting the r's in strawberry.

![Code example asks GPT-4.1 how many times the letter r appears in strawberry; a comment shows three.](https://assets.ai.engineer/sites/aiecode2025/sha256/5ef3f10d852e86edb7c6f5d9a97bfd778cb5cc712c46ef87ef12958177e735ed.webp)

Worked first try 1:53 The v0-generated example uses the AI SDK to ask GPT-4.1 how many r’s are in strawberry. The speaker says it answered three in both of his tests.

![A mock social post announces a fruit letter-counting app.](https://assets.ai.engineer/sites/aiecode2025/sha256/a5913f464aaeaf53767206c62a7f678a5313d037f4142c13423ed80af50d6091.webp)

Fruit Letter Counter launch 2:21 GPT-4.1 counted three Rs in strawberry twice in a row. Pesok jokingly takes those two successes as enough evidence to ship and announces Fruit Letter Counter in a mock tweet showing a million likes.

![White text on black reads, “Everything was going great until…”](https://assets.ai.engineer/sites/aiecode2025/sha256/95545ecdf927b930f135896618d0def8a4b660a0761d1bde09713a4317f41f23.webp)

Everything was going great until… 2:24 Pesok pauses the launch story just after deploying Fruit Letter Counter on Vercel. A user’s tweet is about to challenge his confidence in those two successful tests.

![White text on black reads, “Everything was going great until…”](https://assets.ai.engineer/sites/aiecode2025/sha256/98dd5cb2a027e062185c4326364dd3cb93882583690767b74a11ac4d08002c92.webp)

Everything was going great until… 2:28 The unfinished sentence hangs on screen as Pesok introduces the first sign of trouble. A user tried the same letter-counting question and got a different answer.

![A mock social post says the app answered two when asked how many Rs are in strawberry.](https://assets.ai.engineer/sites/aiecode2025/sha256/b92278c734f6c581e4c12e557792b97007363c067e4f53d58ce93203a05d1604.webp)

A user reports an incorrect answer 2:30 In a mock reply, John Smith reports that the app counted only two of the three Rs in strawberry. Pesok had tried the question twice before launch, and neither test caught the error.

![A mock social post says the app answered two when asked how many Rs are in strawberry.](https://assets.ai.engineer/sites/aiecode2025/sha256/addd340adef2fb675dcd969c5a9d1e75aca34bbd042c4373a2f1fb61457cf695.webp)

A user reports an incorrect answer 2:42 In a mock tweet, John Smith reports that the app counted two Rs in strawberry. Pesok uses the counting error to illustrate how unreliable LLMs can be, even in much larger AI applications.

![A slide states that no one is going to use something that doesn’t work.](https://assets.ai.engineer/sites/aiecode2025/sha256/308896da6810171e553ce917b47b58bcb73611c98e9de4690aff4bdf33610017.webp)

No one is going to use something that doesn’t work 2:58 A letter counter has one job. If users can’t trust the count, the app loses its purpose. Pesok argues that the same reliability problem matters even for the largest AI products.

![A two-panel meme contrasts a successful AI app demo with hallucinations interfering in production.](https://assets.ai.engineer/sites/aiecode2025/sha256/d12019566b8639d9db95a8b210c7d33996dea8c35ac10ad6bdc740aec732adbe.webp)

Hallucinations in production 3:05 In the demo, a smiling developer reaches for a balloon labeled “UNICORN AI APP”. In production, a pink figure labeled “HALLUCINATIONS” grabs the developer from behind, holding the same prize out of reach.

![A slide asks how to make reliable software that utilizes LLMs.](https://assets.ai.engineer/sites/aiecode2025/sha256/c2848b735de1add97d87959a6459fe3e623b701666dbaf9a909b43bcfb9e6726.webp)

How do we make reliable software that utilizes LLMs? 3:36 Pesok returns to Fruit Letter Counter with a practical question. Can changing the prompt make the app count letters reliably for users? His first idea is to ask the model to reason through the task.

![A prompt instructs an AI to normalize fruit names and count their letters with a running tally.](https://assets.ai.engineer/sites/aiecode2025/sha256/91113c8250ab1a7cad0390df1cea0877e31bf34a9221bfb4f47a1a434e4d26c9.webp)

Fruit letter-counting prompt 3:45 The revised prompt tells the AI to strip out nonletters, lowercase the fruit name and spell it out while keeping a running count. The speaker says it worked ten times in a row on ChatGPT.

![A social media post says an AI answered five when asked to count the letter r across a list of fruit names.](https://assets.ai.engineer/sites/aiecode2025/sha256/b8ab20be49a71c539c621ba0d0375167e38dca7040e503e7fe941d8db0aebae4.webp)

Reported fruit-counting error 4:05 After ten successful ChatGPT trials, the team shipped the revised prompt. John then asked for the number of r’s across eight fruit names. The app answered five, but the list contains eight.

![A basketball court diagram with a glowing yellow basket.](https://assets.ai.engineer/sites/aiecode2025/sha256/aa7a9c2ea35eb716ace4c8c039a364c25cac1f7e8e932fd75873721553d2abf0.webp)

Basketball court 5:08 The speaker introduces a basketball court as a way to visualize evals. The glowing yellow circle near the top marks the basket that every shot aims for.

![A court diagram shows a blue check for a score and a red cross for a miss.](https://assets.ai.engineer/sites/aiecode2025/sha256/3523db75638eb4a3c6ac0306f429e529e5472fe5a4d503156768734740a34035.webp)

Blue = Score, Red = Miss 5:25 Two shots sit about the same distance from the yellow basket. The blue check on the left marks a shot that went in, and the red cross on the right marks a miss.

![A court diagram shows a red missed shot far from the yellow basket.](https://assets.ai.engineer/sites/aiecode2025/sha256/16c941da368dea4ddeb4faf4077d2790acd0019cd4dac687238c19e249e09843.webp)

Distance = Difficulty 5:29 The farther a shot is from the basket, the harder it is. The red miss near the lower-left corner illustrates how the court represents a difficult eval case.

![Basketball court diagram with a blue point outside the boundary and a red point inside.](https://assets.ai.engineer/sites/aiecode2025/sha256/122acc1a647c7c936b06b57cb5fb5f75f38621f01695b29b9c8d81c6c677df9a.webp)

Boundaries 5:36 The blue shot went in, but it came from beyond the court boundary, so it doesn’t count. The red miss is in bounds. The court separates whether a shot succeeded from whether it belongs in the game.

![Two R-counting prompts point to blue and red positions on a basketball court.](https://assets.ai.engineer/sites/aiecode2025/sha256/c123b21e4be01537a44bcb54adc802107e9efe360a94955ae53e952f3114d530.webp)

Our Data: Counting Rs 5:47 The speaker expects the revised prompt to count the r’s in strawberry correctly, so that question gets a blue check near the basket. Counting across four fruit names gets a red miss farther away, marking a harder case.

![A vowel-replacement R-counting prompt points to a red court position, while a carrot syllable prompt points outside the boundary.](https://assets.ai.engineer/sites/aiecode2025/sha256/5ee4bfd120c8fbf438ecb1faff7782fe14188f517e22e9cf4b677fd8bab187b8.webp)

Our Data: Additional Prompts 6:21 Replacing every vowel with an r before counting makes the fruit question harder, but it still belongs in the eval. Counting syllables in carrot gets a blue check outside the court because it falls outside the app’s scope.

![Two example prompts are mapped to points on a basketball court.](https://assets.ai.engineer/sites/aiecode2025/sha256/f2e003c9c520d18ff2dfbcee02828beaf2e3c06636a091ce2fab2c4d39dc50fa.webp)

Our Data 6:32 Replacing every vowel with an r makes for a tough letter-counting prompt, but it’s still on the court. Counting syllables in carrot gets a blue check outside the boundary. Even a correct answer is irrelevant if users never ask that question.

![Evaluation code for fruit letter-counting prompts beside a basketball court diagram.](https://assets.ai.engineer/sites/aiecode2025/sha256/e9e24a448dfca4f9b586b0537f2e873d6a9aa71e301fa0b44103229d70810475.webp)

Fruit Letter Counter Evaluation 6:53 Each eval input is a spot on the court. The Braintrust task takes the shot by sending the prompt to GPT-4.1. The scorer decides whether it went in by checking whether the response contains the expected count.

![A basketball court diagram with checked points inside and outside its boundaries.](https://assets.ai.engineer/sites/aiecode2025/sha256/04441157cf8f3baddcbd20be777fc1534f3af5e59d326efad3ff377c0f2dd41b.webp)

Points Across the Court 7:19 Seven of the nine blue checks sit outside the court. An eval suite can pass every case and still tell you little about the app if most of those cases cover questions users don’t care about.

![A basketball court diagram with a tight cluster of blue checkmarked points on the left.](https://assets.ai.engineer/sites/aiecode2025/sha256/ca70ca655eafbf1c4b205ceabe89e76aa23a7d2d94c383597dbf4b29b3436b04.webp)

Concentrated test points 7:45 Every test passes, but all nine checks cluster on the left wing. That leaves most of the court untested. Spread cases across the range of questions users actually ask.

![A slide lists thumbs up/down, random log samples, community forums, and X/Twitter as data sources.](https://assets.ai.engineer/sites/aiecode2025/sha256/7f161b3d6f1751ebb0d4c25629e0be3aedda1e2786dfacc077f2f19b5a435aea.webp)

Collect as much data as possible 7:52 Thumbs-down feedback can flag trouble, but ratings are noisy. The speaker suggests reviewing 100 random log samples once a week to see how people use the app even when they leave no feedback. Forums and X/Twitter offer more examples.

![A basketball court diagram shows blue checkmarked points and red crossed points distributed across the court, with many red points at the lower right.](https://assets.ai.engineer/sites/aiecode2025/sha256/5181cfdc941f26b0a589784271bf00440f2a991d3903cf4c672e0623e5f3970c.webp)

Testing across the court 8:43 Testing across the whole court reveals a cluster of failures in the lower right. In this example, the team could prioritize those cases next week and use the evals to see which red crosses turn into blue checks.

![Code separates example inputs and expected answers from a model task.](https://assets.ai.engineer/sites/aiecode2025/sha256/dee45b364ea5c00026bc411b0cf3f0515eb53c949a0f655b3c05237ab81b4f84.webp)

Put constants in data, variables in the task 9:18 Keep the fruit questions and their expected counts, 3 and 8, in the dataset. The task sends each question to GPT-4.1. To compare system prompts, change the task and run the same examples again.

![Text says factoring constants improves clarity, reuse, and generalizations.](https://assets.ai.engineer/sites/aiecode2025/sha256/8d8bb10441f24f360601103144db44ee447c278da9d4794ec3793fdbca00615e.webp)

Factoring constants 9:27 Factoring out fixed inputs lets you reuse the same questions across experiments. Keep the strawberry question in the dataset and vary the system prompt, preprocessing or retrieval in the task. That makes it clear what changed between runs.

![Code shows test examples and a task with a highlighted system message.](https://assets.ai.engineer/sites/aiecode2025/sha256/48c9692a470a1aaf2b0155e518131a42ef505f7bcf95c8e9f3ec1e31e610c4c2.webp)

Experiment on the system prompt 9:30 Keep the fruit questions and expected counts fixed in the dataset. Change the highlighted system message in the task, and you can compare prompts against the same examples without rewriting your data.

![TypeScript middleware retrieves sources based on the last user message and adds them to the prompt.](https://assets.ai.engineer/sites/aiecode2025/sha256/408cf11c6893b9cb940f20080f347bffa2b316c04eab3f7f514c7a5a81845b24.webp)

RAG middleware example 9:59 The middleware uses the last user message to find sources and adds them to that message. If there’s no user text, it passes the request through unchanged. The API route and evals can share this retrieval logic.

![Scoring guidance favors deterministic pass-or-fail checks, illustrated by an output string check.](https://assets.ai.engineer/sites/aiecode2025/sha256/46bfbc2c17a9cce8bc5a53a7d8184dbf56dbb0573662ff7f5528d4888448660c.webp)

Scorers 10:44 What would you look for to spot a failure? Turn that into a deterministic pass/fail check when you can. Here, the scorer passes if the expected count appears anywhere in the output. Writing quality is harder to check that way.

![An evaluation-only prompt requests answer tags to make string matching easier.](https://assets.ai.engineer/sites/aiecode2025/sha256/d887986a05c7a920511372c9b6ae73e26c843b6de90693e3227cbcb4dcbffeef.webp)

Make scoring easier 12:07 For evals only, ask the model to wrap its final answer in tags. The scorer can then isolate the answer for string matching while the production prompt stays unchanged.

![A GitHub Actions comment displays a Braintrust evaluation report with average scores, improvements and regressions for Levenshtein similarity and duration.](https://assets.ai.engineer/sites/aiecode2025/sha256/4cec3ae2c49855a99a580bac5fde0cfebbb1fdf07cbaebafad0093e25e0516fe.webp)

Add Evals to Your CI 12:34 The average Levenshtein score rose one percentage point to 85%, but six cases improved and six regressed. Posting that breakdown on a pull request helps reviewers see where a prompt change might fix one problem and introduce another.

![Code on the left tests how many times the letter r appears in fruit names and scores responses against expected counts. A basketball court on the right contains blue check marks and red crosses.](https://assets.ai.engineer/sites/aiecode2025/sha256/93cf3823a22056e8554e7cfa0a373e859964acc13a2d752f41456b4bec85b960.webp)

Fruit Letter Counter Evaluation 13:08 The fruit counter checks whether each response contains the expected number of r’s. The basketball court illustrates the broader idea: blue checks mark makes and red crosses mark misses. Run the same drills after swapping models or changing the prompt to see where performance shifts.

![Centered white text on black reads “Evals give you the clarity you need to systematically improve your app.”](https://assets.ai.engineer/sites/aiecode2025/sha256/3858996ddee9926b629b78dcad83c4b0210abba8873af5ba499072676e7d501e.webp)

Systematic App Improvement with Evals 13:43 The speaker closes the practice analogy with a question evals can answer: did changing retrieval or the system prompt actually improve the app? Measuring performance gives the team a way to check.

![Three bullets under the heading “Evals” describe improved app reliability and quality, higher conversion and retention, and less time spent on support and opts.](https://assets.ai.engineer/sites/aiecode2025/sha256/142f11e75dfa64d8be0d98776522abfc2117a58cab914ad288ecda1b7c058fd8.webp)

Benefits of Evals 13:51 The speaker expects more reliable, higher-quality apps to convert and retain more users while requiring less support and operations work. These are proposed benefits of evals, with no measured gains shown.

![A v0 preview shows controls for adding made shots, missed shots and a basket. The statistics report one make, zero misses and 100% shooting. A blue shot marker and a yellow basket marker appear on the court.](https://assets.ai.engineer/sites/aiecode2025/sha256/a118fa3be41cdef52a3bb00fb2ac91e37f45e7b835b24af09e97200479e65514.webp)

Basketball Shot Tracker Demo 14:04 The speaker used v0 to build the court diagrams for the talk. He could drag blue circles for makes, red circles for misses and a larger gold circle for the basket. The preview shows one blue marker to the left of the basket and one make in one attempt.

Read the talk

## Evals Are Not Unit Tests

A fruit-counting app shows why successful demos are not enough—and how representative data, shared production logic, simple scoring, and regular evaluation make improvements measurable.

From a talk by [Ido Pesok](https://ai.engineer/speakers/ido-pesok)

Before you start: Familiarity with prompts, API calls, and basic software testing is helpful; the code example uses TypeScript.

At a glance

### Ideas worth remembering

- Repeating a question tests consistency on that input but leaves variations untested. A ChatGPT prompt counted the Rs in strawberry correctly ten times in a row and still failed on a list of fruits.
- Keep user questions fixed in the dataset and share prompt preparation and retrieval code with production. A prompt change can then be tested against the same cases using the logic users encounter.
- A prompt change can fix one group of requests while breaking another. A CI report that shows which cases changed from pass to fail makes those regressions visible during review.

01 [0:16 ↗](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=16s)

### What would make a fruit-counting app reliable?

How do you know an AI application will work for its users, rather than just during your demo? At the time of this talk, Ido Pesok was an engineer at Vercel working on v0, a platform for generating full-stack web applications. Its recently launched GitHub Sync could push generated code, pull repository changes into a chat, switch branches, and open pull requests. Pesok reported that v0 had crossed 100 million messages. That product context motivates **application-level evaluation**: model-release benchmarks describe capabilities, but your application still needs evidence about its own users, inputs, and behavior.

Consider Pesok’s illustrative app, Fruit Letter Counter. The premise plays on the familiar question about how many Rs appear in strawberry. ChatGPT supplies a logo, v0 builds the UI and backend, and the generated backend uses the AI SDK’s `streamText` call. In the story, **GPT-4.1** gets the count right. Pesok [continues](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=125s), “And not only did it say three once, I even tested it twice, and it worked both times in a row. So from there, we're good to ship, right?”

![Slide titled “Worked first try” showing code that asks GPT-4.1 how many r’s are in strawberry, with an output comment of “3 letters.”](https://ai.engineer/api/talk-essay-media/26d8a821c22879a69cde84d73a1aeb478c6dc07a35916f9c0daead8dff013342)

“Worked first try”: the strawberry prompt returns three letters.

The app launches on Vercel with Fluid Compute enabled. Then John reports that the same strawberry question returned two. The earlier successes did not establish dependable behavior. A polished demo can conceal failures that become visible only after deployment, and the problem applies well beyond letter counting: users need the application’s central function to work.

02 [3:25 ↗](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=205s)

### A better prompt still needs representative tests

The next move is prompt engineering: perhaps additional instructions or chain of thought will make counting more reliable. Pesok’s story escalates to an elaborate fruit-loving persona prompt. The revised prompt succeeds in ten consecutive ChatGPT trials. After another deployment, however, John asks for the Rs across strawberry, banana, pineapple, mango, kiwi, dragon fruit, apple, and raspberry. The app answers five and fails again. These trial counts are illustrative outcomes, not a controlled benchmark of the model.

The second failure exposes a different weakness in the testing approach. Repeating one familiar question does not cover the range of questions users will invent. A production user can expand the input in an entirely reasonable way and reach behavior the developer never tested.

![Tweet-style slide from John Smith listing strawberry, banana, pineapple, mango, kiwi, dragonfruit, apple and raspberry, and reporting that the app counted five r’s.](https://ai.engineer/api/talk-essay-media/2c7d47fbfa300f0c9be082c66c015e110b391340d2f5f05c4261f018497fd252)

A multi-fruit query exposes another counting failure.

Conventional tests remain useful. Individual functions can have unit tests; authentication, login, and sign-out can have end-to-end tests. Pesok illustrates the gap as 95% of the application working all the time while the crucial remaining 5% can fail. Those percentages are a rhetorical split, not measured reliability. **Correct surrounding software does not establish the quality of the model behavior at its center.**

[3:25](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=205s) [3:38](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=218s)

03 [4:59 ↗](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=299s)

### Map the application onto a basketball court

A basketball court gives this uncertainty a useful shape. The basket is a glowing golden circle. Blue dots represent made shots; red dots represent misses. Distance from the basket stands for difficulty. The court also has boundaries: even a successful shot from outside the court does not count toward the game you are playing. For an application, those boundaries define the work it is supposed to do.

Place the strawberry question near the basket and color it blue after the prompt improvement. Place the longer fruit list farther away and color it red. These points become the **evaluation dataset**: collect the questions users ask, retain them over time, and build a picture of where the application succeeds and fails.

Now consider counting Rs in strawberry, pineapple, dragon fruit, and mango *after replacing every vowel with R*. That is difficult, but still within this app’s domain. Counting syllables in carrot is outside the boundary Pesok chooses for Fruit Letter Counter. Difficulty and relevance are separate dimensions: a hard case can deserve attention, while an easy success can be irrelevant.

The metaphor maps directly onto the components of an eval. [Braintrust](https://www.braintrust.dev/docs/evaluate/run-evaluations) calls the system execution a `task`.

| Eval component | Basketball equivalent | Application meaning |
| --- | --- | --- |
| Data | Shot location | The input being tested |
| Task | Taking the shot | Running the system on that input |
| Score | Make or miss | Checking the resulting output |

Before optimizing the shot, understand the court: what belongs in the application’s domain, which cases are difficult, and what success means.

[4:59](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=299s) [5:14](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=314s)

04 [7:20 ↗](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=440s)

### Build coverage from actual usage

Two mistakes can make a growing eval suite misleading. One is collecting out-of-bounds cases that users do not care about. The other is concentrating points in a small part of the court. A large collection of similar, easy questions may reveal little about the application’s broader behavior. Cover the relevant domain, including its difficult regions.

Production evidence helps locate those regions:

- **Thumbs-up and thumbs-down feedback:** Noisy, but useful for finding where users struggle.
- **Random log review:** Observability lets you inspect interactions even when users leave no explicit feedback. Pesok suggests reviewing about 100 random samples once a week as a practical routine, not an established optimal sample size.
- **Community reports:** Forums and X can surface failures users care enough to describe, though social feedback also contains noise.

These sources complement one another: explicit complaints identify pain, while random review helps reveal usage that never becomes a complaint.

There is no shortcut around understanding the data. A useful court has recognizable boundaries, coverage within them, and visible clusters of success and failure. If many users struggle in the bottom-right corner, that region can become next week’s engineering priority. The objective is to turn relevant failures from red to blue, rather than merely increase the number of eval cases.

[7:20](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=440s) [7:29](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=449s)

05 [9:15 ↗](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=555s)

### Keep inputs stable and share the production logic

**Put constants in the data and variables in the task.** The user’s strawberry question stays fixed while the implementation changes. A system-prompt experiment should change the task, not require rewriting every dataset entry. The same separation applies when testing preprocessing or retrieval-augmented generation, or RAG.

| Keep in the data | Vary in the task |
| --- | --- |
| User’s question | System prompt |
| Stable test case | Preprocessing |
| Same input across experiments | Retrieval behavior |

This makes the cases reusable and keeps the experiment’s moving parts visible.

![Text slide stating, “Just like in math or programming, factoring constants improves clarity, reuse, and generalizations.”](https://ai.engineer/api/talk-essay-media/60ae5b23a529068c2f28e4c7ae52a2ae4df1751e8eb6a17ef6add3d3aa02138d)

Factoring constants improves clarity, reuse and generalization.

[AI SDK middleware](https://v4.ai-sdk.dev/docs/ai-sdk-core/middleware) provides a place to share prompting and preprocessing logic, including retrieval, between the production completion route and the evaluation task. The linked documentation is for AI SDK 4; it supports this middleware pattern without establishing the exact SDK version used in the talk.

Reuse that logic in both paths so an eval exercises substantially the same behavior that users receive. Basketball practice is useful because it resembles the game. Likewise, a model comparison becomes less informative if the evaluation task omits the retrieval or prompt preparation that production uses. Shared code reduces that mismatch.

[9:15](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=555s) [9:32](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=572s)

06 [10:40 ↗](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=640s)

### Score the failure you can recognize

Scoring depends on the domain. A fruit counter has a concrete correct count; judging writing can be much harder. Where possible, prefer **deterministic pass/fail scoring**. Evaluation produces many outputs and logs, so an understandable score makes debugging easier. An elaborate scoring system can also make it harder for colleagues and other teams to understand or reuse the evals.

Start with the evidence you would inspect manually to recognize failure, then write a check for that evidence. For v0, one concern is whether the generated code works. For writing, the relevant signal might be a linguistic property. If code cannot capture the judgment reliably, human review is acceptable: the purpose is to collect trustworthy signal about the court, even when obtaining it takes work.

Pesok also suggests requesting the final answer inside answer tags to make extraction and string matching easier. This is a deliberate exception to keeping evaluation and production identical: the extra formatting may be unwanted in the user-facing response. For the same strawberry case, the following TypeScript example makes that extraction rule concrete. It uses a constructed tagged response, not a recorded model output.

typescript

```typescript
const testCase = {
  input: "How many Rs are in strawberry?",
  expected: 3,
};

const formattingInstruction =
  "Output your final answer inside <answer>...</answer> tags.";

function scoreAnswer(output: string, expected: number): 0 | 1 {
  const match = /^\s*([0-9]+)\s*$/.exec(
    output.match(/<answer>(.*?)<\/answer>/s)?.[1] ?? "",
  );
  return match !== null && Number(match[1]) === expected ? 1 : 0;
}

const evaluationPrompt = `${testCase.input}\n${formattingInstruction}`;
const exampleOutput = "<answer>3</answer>";

console.log({
  evaluationPrompt,
  score: scoreAnswer(exampleOutput, testCase.expected),
});
```

The check isolates the answer field instead of searching all response text for a digit that might appear in an explanation. It scores the formatted answer; it does not establish how reliably the model will produce it.

[10:40](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=640s) [10:52](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=652s)

07 [12:36 ↗](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=756s)

### Review changes across the whole court

Adding evals to CI makes them part of reviewing a change. Braintrust can run the task across the dataset and produce a report of improvements and regressions. For a pull request that changes the prompt, the review becomes concrete:

1. Run the proposed task against the evaluation data.
2. Inspect cases that changed from failure to success.
3. Inspect cases that previously passed but now fail.

A prompt may fix one region while breaking another. The report exposes both movements; Pesok does not prescribe a universal score threshold that must block deployment.

The same court supports other comparisons. Switching models resembles trying a different player in the same practice environment. Changing retrieval or the system prompt becomes an experiment whose effects can be shown to a colleague. Measurement gives a claim of improvement something firmer than a handful of convincing outputs.

Pesok connects this discipline to better reliability and quality, higher conversion and retention, and less support and operations work. These are anticipated product benefits, not measured business results presented in the talk. The court itself was built with a v0-generated app that let him place made and missed shots—a small tool for making the evaluation landscape visible.

[12:36](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=756s) [12:51](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=771s)

08 [14:36 ↗](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=876s)

### Scheduled runs and repeated trials answer different questions

The closing Q&A asks whether to run the same eval repeatedly. Pesok initially answers in terms of practice over time: even a generally accurate basketball player misses some shots. Pesok says his team runs evals at least daily to locate failures and detect regressions. A regular schedule helps reveal where the system is going wrong.

The questioner then clarifies a different idea: run the same question five times and distinguish four successes from five. That concerns variability for one input, rather than the schedule for checking the system. Pesok begins relating harder questions to shots farther from the basket, but the recording ends during his answer. The exchange leaves the repetition count and success-rate estimation method unresolved.

[14:36](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=876s) [14:42](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=882s)

### Resources

#### From the talk

- [AI SDK 4 language model middleware](https://v4.ai-sdk.dev/docs/ai-sdk-core/middleware) Documentation [Try it ↗](https://v4.ai-sdk.dev/docs/ai-sdk-core/middleware) [10:01](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=601s)
	Versioned examples for wrapping models with reusable preprocessing and using them with streamText.

---

## 官方機器逐字稿

[0:00](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=0s) [upbeat music] My name is Ido. I'm an engineer at Vercel working on v0. If you don't know, v0 is a full-stack vibe coding platform. It's the easiest and fastest way to prototype, build on the web, and express new ideas. Uh, here are some examples of cool things people have built and shared on Twitter. And to catch you up, we recently just launched GitHub Sync, so you can now push generated code to GitHub directly from v0. You can also, uh, automatically pull changes from GitHub into your chat and furthermore switch branches and open PRs to collaborate with your team.

[0:52](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=52s) I'm very excited to announce we recently crossed one hundred million messages sent, and we're really excited to keep growing from here. So my goal of this talk is for it to be an introduction to evals, and specifically at the application layer. You may be used to evals at the model layer, which is what the research labs will cite in model releases. But this will be a focus on what do evals mean for your users, your apps, and your data. The model's now in the wild, out of the lab, and it needs to work for your use case. And to do this, I have a story. Uh, it's a story about this app called Fruit Letter Counter. And if the name didn't already give it away, all it is is an app that counts the letters in fruit.

[1:36](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=96s) So the vision is we'll make a logo with ChatGPT. Uh, there might be product market fit already because everyone on X is dying to know the number of letters in fruit. If you didn't get it, it's a joke on the how many Rs are in strawberry prompt. Uh, we'll have v0 make all the UI and back end, and then we can ship. So we had v0 write the code. It, it used, uh, AI SDK to do the streamText call. And what do you know? It worked first try. GPT-4.1 said three. And not only did it say three once, I even tested it twice, and it worked both times in a row. So from there, we're good to ship, right? Let's launch on Twitter.

[2:15](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=135s) Wanna know how many letters are in a fruit? Just launched fruitlettercounter.io. The dot com and dot AI were taken. Um, and yeah, everything was going great. We launched and deployed on Vercel. We had Fluid Compute on until we suddenly get this tweet. John said, "I asked how many Rs in strawberry, and it said two." So of course, I just tested it twice. How is this even possible? Um, but I think you get where I'm going with this, which is that by nature, LLMs can be very unreliable. And this principle scales from a small letter-counting app all the way to the biggest AI apps in the world.

[2:56](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=176s) The reason why it's so important to recognize this is because no one is going to use something that doesn't work. It's literally unusable. Um, and this is a significant challenge when you're building AI apps. So I have a funny meme here, but basically AI apps have this unique property. They're very, like, demo savvy. You'll demo it. It looks super good. You'll show it to your coworkers, and then you ship to prod, and then suddenly hallucinations come and get you. Um, so we always have this in our, in the back of our head when we're building.

[3:25](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=205s) Back to where we were, let's actually not give up, right? We actually wanna solve this for our users, and we wanna make a really good fruit letter-counting app. So you might say, how do we make reliable software that uses LLMs? Our initial, uh, prompt was a simple question, right? But maybe we can try prompt engineering. Maybe we can add some chain of thought, something else to make it more reliable. So we spend all night working on this new prompt. Uh, you're an exuberant fruit-loving AI on an epic quest, dot, dot, dot. Uh, and this time we actually tested it ten times in a row on ChatGPT, and it worked every single time, ten times in a row. It's amazing. So we ship, and everything was going great until John tweeted at me again. And he said, "I asked how many Rs are in strawberry, banana, pineapple, mango, kiwi, dragon fruit, apple, raspberry," and it said five.

[4:19](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=259s) So we failed John again. Um, although this example is pretty simple, but this is actually what will happen when you start deploying to production. You'll get users that come up with queries you could have never imagined, and you actually have to start thinking about how do we solve it. And the interesting thing, if you think about it, is ninety-five percent of our app works one hundred percent of the time. We can have unit tests for every single function, end-to-end tests for the auth, the login, the sign-out. It will all work. But it's that most crucial five percent that can fail on us. So let's improve it.

[4:52](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=292s) Now, to visualize this, I have a diagram for you. Hopefully, you can see the code. Uh, maybe I need to make my screen brighter. Can you see the code? I don't know. Okay. Um, okay. Well, we'll come back to this. But basically, we're gonna start building evals. And to visualize this, I have a basketball court. So today's day one of the NBA Finals. I don't know if you care. Um, you don't need to know much about basketball, but just know that someone is trying to throw a ball in the basket, and here the basket is the glowing golden circ-- uh, glowing golden circle.

[5:26](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=326s) So blue will represent a shot make, and red will represent a shot miss. And one property to consider is that the farther away your shot is from the basket, the harder it is. Uh, another property is that the court has boundaries. So this blue dot, although the shot goes in, it's out of your, uh, out of the court, so it doesn't really count in the game. Let's start plotting our data. So here we have a question, how many Rs in strawberry? This, after our new prompt, will probably work, so we'll label it blue. Um, and we'll put it close to the basket because it's pretty easy. However, how many Rs are in that big array? We'll label it red, and we'll put it farther away from the basket

[6:06](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=366s) Hopefully you can see that. Maybe we can make it a little bit brighter. But this is the data part of our eval. Basically, you're trying to collect, uh, what, what prompts your users are asking, and you wanna just store this over time and keep building it and store it where these points are on your court. Two more prompts I wanna bring up is, like, what if someone says, "How many Rs are in strawberry, pineapple, dragon fruit, mango?" after we replace all the vowels with Rs, right? Insane prompt, but still technically in our domain. Uh, so we'll, we'll label it as red all the way down there. Um, but a funny one is like, "How many syllables are in carrot?"

[6:44](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=404s) So this, we'll call it out of bounds, right? This, no- none of our users are actually gonna ask. Um, it's not part of our app, so no one is going to care. Um, I hope you can see the code. But basically, when you're making eval, here's how you can think about it. Your data is the point on the court. Your shot, or in this case, in Braintrust they call it a task, is the way you shoot the ball towards the basket, and your score is basically a check of did it go in the basket or did it not go in the basket?

[7:13](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=433s) To make good evals, you must understand your court. This is the most important step. And you have to be careful of falling into some traps. First is the out of bounds traps. Don't spend time making evals for your data your users don't care about. You have enough problems, I promise you, of problem, uh, queries that your users do care about. So be careful not t- try and be productive and, you know, you, you're making a lot of evals, but they're not really applicable to your app. And another visualization is don't have a concentrated set of points. When you really understand your court, you're gonna understand, you know, where the boundaries are, and you wanna make sure you t- you test across the entire court.

[7:53](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=473s) Uh, a lot of people have been talking about this today, but to collect as much data as possible, here are some, uh, things you can do. First is collect thumbs up, thumbs down data. This can be noisy, but it also can be a really, really good signal as to where your app is struggling. Another thing is if you have observability, which is highly recommended, you can just read through random samples in your log, in your logs. Um, although users might not be, you know, giving you signal, but if you take like 100 random samples and go through it like once a week, you'll get a really unders- good understanding of what your users are and how your users are using the product. Uh, c- if you have community forums, these are also great. People will often report issues they're having with the LLM, and also X and Twitter are also great, but can be noisy.

[8:36](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=516s) And there really is no shortcut here. You really have to do the work and understand what your court looks like. So here is actually what if you are doing a good job of understanding your court and a good job of building your data set, this is what it should look like. You should know the boundaries, you should be testing in your boundaries, and you should understand where your system is, has blue and versus where it has red. So here it's really easy to tell, okay, maybe next week we need to prioritize, uh, the team to work on that bottom right corner. This is something where a lot of users are struggling, and we can really do a good job on flipping the tiles from red to blue.

[9:15](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=555s) Another thing you can do, and I hope, I really hope you can see, but you wanna put constants in data, variables in the task. So just like in math or programming, you wanna factor constants so it improves clarity, reuse, and generalizations. If you have a... Let's say you wanna test your system prompt, right? Keep the constant data that all, that your users are gonna ask. So for example, how many Rs in strawberry, that goes in the data. That's a constant. It's never gonna change throughout your app. But what you're gonna test is in that task, you're gonna try different system prompts. You might try different preprocessing, different RAG, and that's what you wanna put in your task section.

[9:52](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=592s) This way, your app actually scales and you never have to, let's say, when you change your system prompt, redo all your data. And this is a really nice feature of Braintrust. Um, and if you don't know, AI SDK actually offers a thing called middleware, and it's a really good abstraction to put basically all your logic of preprocessing, so RAG, system prompt you can put in here, et cetera. And you can now share this between your actual API route that's doing the completion and your evals. So if you think about the court, the basketball court as if we're doing, we're going like basketball practice and we're trying to practice our system acro- across different models, um, you want your practice to be as similar as possible to

[10:31](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=631s) the real game. That's what makes a good practice. So you want to share the, pretty much the exact same code between the evals and what you're actually running. Now, I wanna talk a little bit about scores, which is the last step of the eval. The unfortunate thing is it does vary greatly depending on your domain. So in this case, it's like super simple. Uh, you're just checking if, you know, the output contains the correct number of letters. But maybe if you're doing writing or tasks like writing, that's very, very difficult. Um, from principles, you wanna actually lean towards deterministic scoring and pass-fail. This is because when you're doing debugging, uh, you're going to get a ton of input and logs, and you wanna make it as easy as possible for you to actually figure out what's going wrong.

[11:16](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=676s) So if you're sh- if you're building, if you're over-engineering your score, it might be very difficult to share with your team and distribute across different teams, uh, your evals because no one will understand how these things are getting scored. Keep your scores as simple as possible. Um, and a good question to ask yourself is when you're looking at the data, what am I looking for to see if this failed, right? So with v0, we're looking for if the code didn't work. Um, but maybe for writing you're looking for s- a certain linguistics. Ask yourself that question and write the code that looks for you. Um, there are some cases where it's so hard to write the code that you may need to do human review, and that's okay. At the end of the day, you wanna build your court and you wanna collect signal.

[11:57](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=717s) Even if you need, you must do human, human review to get the correct signal, don't worry. At the... If you do the correct practice, it will pay off in the long run and you'll get better results for your users. One trick you can do for scoring is don't be scared to, like, add a little bit of extra, um, prompt to your-- to the original prompt. So for example, here we can say, "Output your final answer, uh, in these answer tags." What this will do is basically make it very easy for you to do string matching, um, and et cetera, whereas in production you don't really want this. But yeah, you can do some little tw- tweaks to your prompt so that scoring is easier.

[12:36](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=756s) Another thing we really highly recommend is add evals to your CI. So Braintrust is really nice because you can get these eval reports. Um, so it'll run your ev- your task across all your data, and then it'll give you this, uh, report at the end for the improvements and regressions. Assume my colleague made a PR that changes a bit of the prompt. We wanna know, like, how did it do across the court, right? Visualize, like, did it change more tiles from red to blue? Maybe now our prompt fixed one part, but it broke the other part of our app. Um, so this is a really useful report to have when you're doing PRs.

[13:10](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=790s) So yeah, going back, this, this is the summary of the talk. You wanna make your evals a, a court of your data, and this, you can treat it like practice. Your model is basically going to practice. Maybe you wanna switch players, right? When you switch models, you can see how a different player is gonna perform in your practice. But this gives you such a good understanding of how your system is doing when you change things like maybe your RAG or your system prompt, and you can now go to your colleague and say, "Hey, this actually did help our app," right? Because improvement without measurement is limited and imprecise, and evals give you the clarity you need to systematically improve your app.

[13:50](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=830s) When you do that, you're gonna get better reliability and quality, higher conversion and retention, and you also get to do-- just spend less time on support and ops, right? Because your evals, your practice environment will take care of that for you. Uh, and if you're wondering about how I built all these court diagrams, I actually just used v0, and it made me some app that I just added these shots, uh, made and missed in, uh, the basket. So yeah, thank you very much. I hope you learned a little bit about evals. [audience applauding]

[14:17](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=857s) Thank you. So we do have some time for some questions. There are two mics, one over here, one over there. Um, we can take two or three of those, please, if anybody's interested in asking. We have one over there. Yeah, real quick. Um, mic five, please. Or you can repeat the question as well, if you don't mind. Do you run the same eval over and over again, like basically measuring the same thing? Yeah. Yeah, you can think of it... It's really like practice. Like maybe you're a basketball player with like, you know, in general will score like ninety percent, but they might miss more shots here or there.

[14:53](https://www.youtube.com/watch?v=L8OoYeDI_ls&t=893s) If you run it like-- We do it, like, we run every day at least. Um, and then we get a good sense of like where are we actually, like, failing? Did we have some regression? Um, so yeah, running it like pre- daily or at least in some, some schedule will give you a good idea. I was thinking, what if you ran like, you know, the same question through it five times, right? As like- Yeah ... like what's the percentage? It's maybe a four out of five or, you know, five out of five. Oh, I see. Right. So it's definitely like as you go further away, like the harder questions get like-
