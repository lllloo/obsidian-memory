---
title: "Stop Chatting With Spreadsheets — Francesco Galletta & Felippe Felisola Caso（補漏段落）"
description: Francesco Galletta & Fel 演講官方閱讀頁的補漏段落（Slide chapters）
created: 2026-12-24
updated: 2026-12-24
source: https://ai.engineer/talks/ATMcd9tkhhc-stop-chatting-spreadsheets
published: 2026-11-09
tags:
  - clippings
  - ai-agent
  - evaluation
---

> 本檔補 [[AI-Engineer-Galletta-Felisola-Caso-Stop-Chatting-With-Spreadsheets]] 落地時漏抓的官方閱讀頁內容（Slide chapters）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer New York 2026（2026-10-12 至 2026-10-14）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

## Slide chapters

28 slide and demo groups · Timestamps are approximate.

![The opening slide credits Francesco Galletta and Felippe Caso.](https://assets.ai.engineer/sites/aiecode2025/sha256/472d5c21d6deaa5b572b50e4d97659334c7bca0d53f84cdf0f8fc41aa0e1b64d.webp)

Building a financial analyst harness 0:12 Francesco Galletta and Felippe Caso open the workshop with a question behind their spreadsheet frustrations. How do you build a financial analyst you can trust with your money?

![The presenters distinguish their professional experience from their personal experiments.](https://assets.ai.engineer/sites/aiecode2025/sha256/baa581b1b82147a573f31f799334c79c21dc2e3a0edac455916757e44015d2c1.webp)

The speakers’ financial-services background 3:26 Galletta and Caso bring experience from data teams at Monzo Bank, Nubank and other financial institutions. At home, they start with a specific task they care about and ask where AI could make it easier.

![The presenters explain who they represent.](https://assets.ai.engineer/sites/aiecode2025/sha256/4df360e9e61431dfb2408da1d3458432dccbeef737eec4748086cbd44b7a6868.webp)

A personal workshop 3:51 The speakers are here in a personal capacity. They draw on what they learned at Monzo to build an example the audience can follow without extensive banking knowledge.

![The slide connects reliable collaboration to decisions involving money.](https://assets.ai.engineer/sites/aiecode2025/sha256/9c0d546e896b17bf952df88974c66c965d7280b9e6a17dfbb117223081839a1a.webp)

Why speed is a poor proxy for trust 5:56 An agent can finish quickly and still leave you unsure whether to act on its work. With money at stake, the speakers see the remaining challenge as how the agent presents its work to you.

![Handwritten notes accompany five familiar engineering techniques.](https://assets.ai.engineer/sites/aiecode2025/sha256/4ff2ef1f780316bda2a04280a43e3d14692cf5e255010dab2ee1b4a5a7bd0781.webp)

Familiar building blocks 7:12 The handwritten asides poke fun at everything from decades-old unit tests to fashionable loops and graphs. The speakers treat these as components. The design question is how to put them together so people can trust the financial analysis.

Five principles for a financial harness 10:04 Read the stack from the bottom up. Agree on the plan before calculating anything, use only tested code for the numbers and make each one traceable. Bring in a person where judgment is needed and have a reviewer challenge the plan.

![A ring illustrates the real planning question behind the workshop.](https://assets.ai.engineer/sites/aiecode2025/sha256/d0e53a350c313718d9113b3be8fe401918766440b08f2bfda1001aed88fc5e09.webp)

The example is a wedding budget 12:12 Francesco asks the audience to help him work out how to pay for his wedding. That personal budgeting problem becomes the workshop’s test case for the financial analyst harness.

![Four folders separate the exercise, wedding example, reusable harness and a participant’s plan.](https://assets.ai.engineer/sites/aiecode2025/sha256/fa84c09016abf5120207d8dd97b807b22d7563ab39c7d45ef858d1594e748cf3.webp)

Inside the workshop repository 15:00 Start with workshop/README.md and follow the example in examples/wedding/. The two faded rows point to what’s underneath and what comes later. The harness/ directory contains the core and five layers, and my/ is for your own plan.

![The first layer works backward from the user’s goal.](https://assets.ai.engineer/sites/aiecode2025/sha256/0d684c4ef5c63277efece521780e98ae70882a96f0c743e338530b9cef19b239.webp)

Define the task together 20:48 The model may miss assumptions that seem obvious to you. Start with the outcome you want, then work backwards with the model to uncover questions you hadn’t thought to ask.

The wedding plan as a decision graph 30:20 The accepted wedding plan has 7 steps and 8 inputs. Arrows show how the payment schedule, monthly surplus and a proposed step to confirm the contribution feed the wedding fund forecast. Step 8 sits outside the plan.

![The workshop labels information supplied by the user, a proposal and an open decision.](https://assets.ai.engineer/sites/aiecode2025/sha256/d604abc5b88d01e08d088794c5215d81bcc162a3b31e70435ef0c6ff8e36121b.webp)

Where each input came from 33:08 Open step 3 to see which inputs came from you and which the agent proposed. Quotation marks identify your words, a pencil marks proposals, and a dot flags decisions that are still open.

![The slide distinguishes a change to the plan from recomputing its numbers.](https://assets.ai.engineer/sites/aiecode2025/sha256/cd6c880f663edcc42ed542d103b68060b3d7b9bc7fa7cd09a5a19497721be428.webp)

What changes after the first payment? 35:11 In the wedding exercise, tell the agent in step 2 that you’ve already made the first payment. Your update adds a node to the plan and marks step 2 as stale. The numbers stay unchanged until you rebuild it.

![The presenter assigns tool selection to the model and the calculation to code.](https://assets.ai.engineer/sites/aiecode2025/sha256/069fe5be74ee618c6250903a5a6b29ed74001fd6d509311248f185141c80bab6.webp)

Put the arithmetic in code 43:53 The model chooses which tool to call. The tool runs the same calculation in code every time, so the arithmetic stays consistent even when you start a new session.

![Six boxes list the calculations used in the wedding plan.](https://assets.ai.engineer/sites/aiecode2025/sha256/80d711f242704b2a1209f11e0ea58021a6959525a19472183dd1824d50877c7e.webp)

Six tested calculations 44:53 The wedding example breaks the financial work into six calculations, from cost per guest to the fund balance forecast. Each has its own code and tests, so the formulas can be reused and updated in a library.

![The exercise opens the first node’s implementation and its test results.](https://assets.ai.engineer/sites/aiecode2025/sha256/2a40509ff83dc0cf31b231cc4e7d2621a11c1b3e1cb900ede69507c3dd4df9d5.webp)

Inspect and run a node’s tests 47:27 Open Code and tests in step 1 of the wedding example, then select Run tests now. You can read the calculation and rerun its checks yourself. The exercise shows all four tests passing.

![The third layer adds a trail back to the calculation.](https://assets.ai.engineer/sites/aiecode2025/sha256/8a47181cdf288677ea9d11f0e8b43de0a8d8ebaa9013ac70ecf6b02afa676641.webp)

Keep evidence for each number 56:02 The third principle builds on the second. Tested code leaves a trail you can follow backwards from a number to the calculation behind it, giving you evidence for decisions based on that number.

![The presenters distinguish where receipts matter most.](https://assets.ai.engineer/sites/aiecode2025/sha256/cf5c37d88f9a9aaf1ef0211c07cd9d756131b17e1be6ab272ad0bb643ea589fb.webp)

When a changed template deserves a closer look 1:01:00 Even with identical inputs, a change to the template can affect the calculation. That’s where the harness should show its work so you can inspect what changed.

Trace the 31,000 result 1:02:53 In the wedding exercise, clicking the underlined 31,000 opens step 1. You can see which inputs produced the result and which test run checked it.

![The fourth layer puts a person in charge of consequential decisions.](https://assets.ai.engineer/sites/aiecode2025/sha256/2da7ea84ca919d0b1766cd447a2012896db29f96959b4dbb99da226a41569f52.webp)

Who decides? 1:06:41 The fourth principle, accountability, builds on evidence. The harness should ask for your judgment only when a person needs to decide, and give you the facts to make that decision.

![Three rules separate conflicting interpretations, labeled assumptions and plain calculations.](https://assets.ai.engineer/sites/aiecode2025/sha256/a606b7286b412e21f0e931624a22d34b9d90bc004594bd0364c77ba7bb329e6d.webp)

When the harness should ask 1:13:48 When two plausible interpretations conflict, the harness should stop and ask you to choose. It can proceed with an assumption if it flags it, and it should handle arithmetic without interrupting you.

The app records changes to a payment date 1:14:50 A note on step 5 flags a risk that a monthly balance can hide. The 20k is expected about two weeks before the wedding, but payment 3 is due exactly 14 days before. Even a day’s delay could leave the payment uncovered.

![A branch answers what a sinking fund is without changing the agreed plan.](https://assets.ai.engineer/sites/aiecode2025/sha256/ab37843ee43e1d8024f4a75140ed756001c4e978ac73fa6e8175f44ae978b65e.webp)

A side question need not change the plan 1:18:48 Open a new branch from step 5 and ask what a sinking fund is. The exercise shows how to get an explanation without triggering a decision. Closing the branch dims the conversation and leaves the wedding plan intact.

![The fifth layer asks a reviewer to raise challenges for the user to accept or dismiss.](https://assets.ai.engineer/sites/aiecode2025/sha256/e217e5882b0f5aa7206f61831d4dd66b79dcf47a76dd43edcfd3e0f649d6474d.webp)

Have a reviewer challenge the plan 1:20:31 The fifth principle, verification, brings in a reviewer to catch blind spots. You still decide which challenges to act on and which to dismiss.

![The workshop describes how an experienced reviewer prioritizes checks.](https://assets.ai.engineer/sites/aiecode2025/sha256/83c745d236622c63b311bc12e2a599206df2c3516f90461df6497e31f11841d6.webp)

What expert review contributes 1:23:00 Experienced reviewers know where calculations tend to go wrong and roughly how large the answer should be. When a plausible-looking result feels off, that sense of scale tells them where to start checking.

Reviewer questions alongside the working plan 1:30:31 The reviewer asks whether other wedding costs draw on the same savings and whether the 6k counts toward the total. A separate concern about a 5k figure recalled from memory feeds back into step 3, where the chat calls for checking bank statements.

![Dismissing a challenge preserves the agreed plan.](https://assets.ai.engineer/sites/aiecode2025/sha256/39ae9ea208b4ab76c56197962df47d57fb645f05256ba731aeb44a540dc67810.webp)

Dismiss a reviewer’s suggestion 1:32:21 The second wedding exercise asks you to open another challenge and click Dismiss. The challenge dims and the plan stays unchanged. You decide whether the reviewer has raised something that matters to your plan.

![The closing slide links the workshop’s design to the detailed assumptions of finance.](https://assets.ai.engineer/sites/aiecode2025/sha256/e3a30ae80895646be07fd810101e3a80c68b8fddc861786bdf07088b7d53f81b.webp)

Show how the numbers ran 1:48:28 The presenters urge designers to show how a financial calculation produced its result. The details vary from case to case, so people need a way to check the process before deciding how much to trust the numbers.

![The presenters close by returning to the original question of trust.](https://assets.ai.engineer/sites/aiecode2025/sha256/cce571db4659c03226f6d35e08fbb7b6a1de78123b2a3c7f14e74c23f691eb32.webp)

The final point 1:48:58 The presenters close with a reason financial tools still have to earn trust as models improve. Even a 1% error can sometimes amount to a lot of money.
