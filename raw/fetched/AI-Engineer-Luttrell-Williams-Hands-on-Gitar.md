---
title: "Hands-on Gitar: An AI Code Verification Agent for Your CI — Taylor Luttrell-Williams, Sonar"
description: 票務 API 三個 PR 的實作工作坊，示範轉票後退款、強制費用與重複掃碼三種審查情境
created: 2026-12-17
updated: 2026-12-17
source: https://ai.engineer/talks/d9EXwn1Eshs-hands-on-gitar-ai-code-verification-agent
published: 2026-12-17
tags:
  - coding-agent
  - testing
---

> [影片](https://www.youtube.com/watch?v=d9EXwn1Eshs)，上架日以台灣時間計。AI Engineer 官方閱讀頁由 defuddle 轉存，略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-efb2eb6da476122f7884&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/d9EXwn1Eshs/hqdefault.jpg)

## Slide chapters

33 slide and demo groups · Timestamps are approximate.

![The agenda progresses from repository setup through pull request review and fixes, context ingestion, and CI failure remediation. A QR code beside the agenda invites participants to fork the workshop repository.](https://assets.ai.engineer/sites/aiecode2025/sha256/7903eb14e59866bbc05a5a589ddbec6cd9a26f463d15e205caddb17e06a35b7e.webp)

Gitar workshop agenda and GitHub repository setup 1:49 Fork the workshop repo on GitHub to follow along entirely in your browser. Across three pull requests, you’ll try Gitar’s default review and fixes, teach it your project’s conventions, then diagnose a CI failure and try automated fixes.

![Four arrows lead from review to fix, CI diagnosis and merge. A return arrow connects CI diagnosis back to fix until the build passes. The user controls whether to merge.](https://assets.ai.engineer/sites/aiecode2025/sha256/6b0168c5922bb5002d3822c15296c090f938619028453ee05364a43c58bfbc6f.webp)

Gitar’s automated fix and CI diagnosis loop before merge 8:05 Opening a pull request triggers Gitar’s review. With automatic fixes enabled, Gitar can commit changes, check whether a CI failure comes from broken code or a flaky test, and repeat the loop until CI passes. You decide whether to enable automatic merging.

![GitHub shows the public workshop repository on its main branch with four branches and a Fork button. The file list sits above a README introducing the Boxoffice ticketing API and three pull request exercises.](https://assets.ai.engineer/sites/aiecode2025/sha256/1c46c44ec496f02675e65d10417fe89f983eefc2cd6f3606cc582dc0f5212184.webp)

Forking the Gitar Boxoffice workshop repository on GitHub 10:19 The first step is to fork sonar-samples/workshop-gitar-nov using GitHub’s Fork button. Participants will open three pull requests in their own copy of the Boxoffice ticketing API for Gitar to review.

![The GitHub README maps three branches to an initial code review and fix, a review customized with instructions and a rule, and diagnosis, repair and merging of a failing CI run.](https://assets.ai.engineer/sites/aiecode2025/sha256/594e503f782c3e1e5035601fd8249441a24be95accfa6e5773bcbc0393b3b401.webp)

Gitar’s three-stage Boxoffice code review workshop 12:34 Each branch gives Gitar a different task on the sample Python ticketing API. Stage 1 starts with a default review and a fix requested in one comment. Stage 2 adds a review instruction and rule. Stage 3 asks Gitar to diagnose a CI failure, fix it and merge the pull request.

![The expanded Boxoffice directory shows an API folder alongside Python modules for authentication, catalog, check-in, errors, models, orders, payments and pricing. The pointer rests over the check-in module.](https://assets.ai.engineer/sites/aiecode2025/sha256/7d3cc3fed1925e51607e5cdb011aa60a3e232509f92e8c7a103041d22bb01694.webp)

Boxoffice ticketing API source modules in GitHub 13:03 The presenter opens the boxoffice directory to show how the Python API divides up ticket sales. orders.py handles purchases, cancellations and refunds, while payments.py and pricing.py handle payments and prices. The pointer rests on checkin.py.

![GitHub shows the public workshop fork on its main branch with four branches available. The root contains workflows, application code, tests and configuration files above the Boxoffice README.](https://assets.ai.engineer/sites/aiecode2025/sha256/71bd180166a760d048f4f4d3a589cf66e75c9b87269a4680298849b766b9ad06.webp)

GitHub fork and branch layout for the Boxoffice workshop 13:29 The Boxoffice fork has four branches: main and one for each of the three workshop stages. Taylor opens the three pull requests together so Gitar can review them concurrently while the workshop continues.

![GitHub compares stage-1 with main and reports that the branches can merge automatically. The proposed change lets a ticket holder transfer a ticket to a friend, issuing a new QR code and invalidating the old one.](https://assets.ai.engineer/sites/aiecode2025/sha256/701bda9c8b613b72ba60b5d9365c2bd6a24bc70ea33f061abe428e12b6eb1d5b.webp)

Opening the stage-1 pull request for ticket transfers 14:33 GitHub shows that stage-1 can merge into main automatically. The proposed transfer lets the current holder send a ticket to a friend by email address. The recipient gets a new QR code, the old one stops working, and the original buyer keeps the order and receipt.

![Open pull request 2 proposes merging stage-2 into main. Its description specifies a 350-cent fee for each ticket at checkout, disclosure alongside the ticket price and a full refund including the fee on cancellation.](https://assets.ai.engineer/sites/aiecode2025/sha256/9edfa97eb9f3f6916512dfcf37967f9051ba6d925f4d977c908da346558b0796.webp)

Stage-2 pull request for a $3.50 per-ticket service fee 15:36 Pull request #2 proposes charging $3.50 per ticket at checkout. Event listings would show the fee alongside the ticket price, and cancellations would refund it in full. The stage-2 branch also carries the team’s Gitar review instruction and rule.

![The repository’s Pull requests tab displays a count of three. Above the main-branch file list, GitHub warns that the branch is unprotected and offers a button to protect it.](https://assets.ai.engineer/sites/aiecode2025/sha256/eb163937823f2c938d52050eaa6e7ff79f9504096b8903d3053ea8fab86a26e6.webp)

Boxoffice workshop fork with three open pull requests 16:20 All three pull requests are open in the Boxoffice fork. Gitar has started reviewing each one. The first branch uses Gitar’s default review, without any added context about the team’s coding conventions.

![A GitHub diff shows the transfer function checking ticket ownership, recipient validity, ticket status and event timing before changing the holder and generating a new QR token. Transfer tests appear below.](https://assets.ai.engineer/sites/aiecode2025/sha256/25248d1437c63cadd35737f8e2a4291bd1cada0d48683296152014043d09ad0a.webp)

Ticket transfer validation and QR token replacement 17:31 The transfer function checks ownership and the recipient’s email, then rejects void or used tickets and transfers at or after the event start. Only after those checks does it change the holder and generate a new QR token. Transfer tests appear below.

![The pull request explains that the recipient receives a new QR code while the original buyer retains the order and receipt. Below, GitHub shows one check in progress and one successful check.](https://assets.ai.engineer/sites/aiecode2025/sha256/095ee833fab5257cee7b0931f093174e5386ea5155631e2473c321ced44eba98.webp)

Self-service ticket transfer requirements and pending Gitar review 17:56 The pull request lets the current holder transfer a ticket without emailing support. The recipient gets a new QR code that invalidates the old one, while the original buyer keeps the order and receipt. The test check has passed, and Gitar is still reviewing.

![The GitHub organization page displays six popular repositories in a two-column grid, including several workshop forks. A searchable repository list begins below the grid.](https://assets.ai.engineer/sites/aiecode2025/sha256/3ba0414196e4a2f3b4ccce7653cc755a90fde05847c8343dfbace64150726614.webp)

Sonar-Gitar-Demos workshop repositories on GitHub 19:19 While the live Gitar review takes longer than expected, Taylor opens the Sonar-Gitar-Demos organization to find a completed run of the same workshop project and walk through its first pull request.

![The ticket transfer description is visible again above the checks panel. Gitar is still working, the automated test has passed and GitHub reports no conflicts with the base branch.](https://assets.ai.engineer/sites/aiecode2025/sha256/87ce53f322dd23ed1048c1750a165bdb4c6894a7b05ac24a52b2ffd4f8fd1855.webp)

Returning to the ticket transfer pull request while Gitar runs 19:49 Taylor returns to the live ticket-transfer pull request to check whether Gitar has finished. The automated test passed in 10 seconds and GitHub reports no merge conflicts, but Gitar is still working.

![The upper diff adds a check that rejects cancellation when a ticket holder differs from the order buyer. The lower diff tests a transfer followed by a cancellation attempt, expecting HTTP 409 and no refund.](https://assets.ai.engineer/sites/aiecode2025/sha256/05c606e689b333b62a0f7ce58103e3594a361cb6ec74fd7aadb02eec1372679c.webp)

Preventing order cancellation after a ticket transfer 20:13 The original buyer could cancel an order and invalidate a friend’s transferred ticket. The fix blocks cancellation if any ticket has a different holder. A regression test transfers a ticket, then checks for HTTP 409 and no refund.

![GitHub shows Gitar requesting changes because buyers can cancel and refund transferred tickets. Both automated checks have passed, but the review still blocks merging.](https://assets.ai.engineer/sites/aiecode2025/sha256/2a1fdb3d219fb6b623451d1b954d70190ec48e6014bf396e0b910703e7244e79.webp)

Gitar blocks ticket transfers over a refund loophole 21:44 Both automated checks pass, but Gitar blocks the pull request. The original buyer can still cancel the order after transferring a ticket, getting a full refund while the recipient’s ticket becomes invalid at the gate.

![The review thread explains how a buyer can refund a transferred ticket, proposes rejecting cancellation when ticket ownership has changed, and shows a reply asking Gitar to apply a fix.](https://assets.ai.engineer/sites/aiecode2025/sha256/646dc3110401cf9a03c1a7f56a6a4d4121f4d2971c0fb4319f60c03ce048443e.webp)

Requesting a Gitar fix for refunds after ticket transfers 22:34 Gitar proposes rejecting cancellation if any ticket’s holder differs from the original buyer. Luttrell-Williams replies “gitar fix” in the review thread to request the change. The resulting commit isn’t shown yet.

![In the event API diff, a separate service-fee field appears below the listed price. Gitar flags that the listed price excludes the mandatory $3.50 per ticket charged at checkout.](https://assets.ai.engineer/sites/aiecode2025/sha256/e969f0787919c85639e08161ad2de236e55c21ec8c43532943038165f0035125.webp)

Gitar flags a $3.50 service fee missing from the listed ticket price 24:37 The event API returns the $3.50 fee separately. Gitar flags that price\_cents excludes it. The review rule asks for a table showing which fields match the full checkout price per ticket, including every mandatory fee.

![A GitHub diff defines an all-in ticket price as face value plus mandatory fees and instructs Gitar to post a table comparing customer-facing prices with checkout charges.](https://assets.ai.engineer/sites/aiecode2025/sha256/b7334a84faf99151a01efa5a534f653738fed9054e394a906f01adb55820152e.webp)

Gitar review instructions and automated checks for all-in ticket pricing 26:39 The demo adds a $3.50 service fee per ticket. One Markdown file tells Gitar to flag any listed price that excludes mandatory fees, even if tests pass. A second asks it to post a table comparing each price field with checkout.

![The price display table shows event listings at 5,000 cents and checkout at 5,350 cents per ticket. The order total includes the fee, and the review below requests changes to the listed price.](https://assets.ai.engineer/sites/aiecode2025/sha256/8b3b1c808fc014ea0effec7e3522287f0e362dc07e4c8689f00ca8ac87bbc816.webp)

Gitar flags a $3.50 gap between listed ticket prices and checkout 28:29 Both event endpoints list a $50 ticket, but checkout charges $53.50. Gitar’s table shows that the order total includes the fee. The review requests changes because listing the fee separately still leaves the advertised price $3.50 short.

![An expanded prompt proposes calculating the displayed price from the order total for one ticket while retaining separate face-value and service-fee fields. The review shows that auto-approval was withheld.](https://assets.ai.engineer/sites/aiecode2025/sha256/3a7135783c16932280f8a51b7b82c3ac957e059f7bcc28c05ebefccf5eb6d98d.webp)

Gitar agent prompt for correcting the all-in ticket price 29:02 Gitar’s review includes a prompt the reviewer can copy to another agent. It proposes using the order total for one ticket as the displayed price while keeping face value and the fee in separate fields. Gitar withheld auto-approval.

![An inline review warns that the listed ticket price excludes the mandatory checkout fee. Below it, GitHub reports two successful checks and no conflicts with the base branch.](https://assets.ai.engineer/sites/aiecode2025/sha256/547a554f4b7e74173da6a32099a22cf6f1f1d8e48df4f476caaec41c599c1717.webp)

Gitar flags an omitted service fee despite passing GitHub checks 29:26 GitHub shows two passing checks and no merge conflicts. Gitar’s inline review catches a pricing discrepancy in the same pull request. The listed ticket price excludes the mandatory $3.50 fee that checkout now charges.

![GitHub pull request 3 describes accepting ticket-page URLs at the gate. Gitar’s summary highlights that removing the previous check-in guard allows a ticket to be admitted again.](https://assets.ai.engineer/sites/aiecode2025/sha256/7586bde48d90e30482453f2676f556ce28afb76c291f829a6ce1b0b21b50faeb.webp)

Gitar flags repeat admission in the ticket QR code change 29:46 Pull request #3 lets gate scanners accept a ticket-page URL alongside the older bare token. Gitar flags a second change in scan(). Removing the check for prior admission lets the same ticket through the gate again.

![The repository Rulesets page reports that no rulesets exist. The expanded New ruleset menu offers branch and tag rulesets and an import option.](https://assets.ai.engineer/sites/aiecode2025/sha256/4b4c447db578f39009d369958b56b2844f87569384f1719a649523a49ffefb2e.webp)

Creating a GitHub branch ruleset 31:00 The repository has no rulesets yet. Luttrell-Williams opens New ruleset and points to New branch ruleset. He asks participants to activate the rule and target the default branch as part of setting up automatic merges when CI passes.

![The workshop ruleset has Active enforcement and an empty bypass list. Default is listed under branch targeting criteria, with Restrict deletions checked below.](https://assets.ai.engineer/sites/aiecode2025/sha256/1788c734f56d2575d5c48723e2a7c0df384249e1c9ea2dc0b91d118060c93302.webp)

Configuring active GitHub rules for the default branch 31:21 Taylor sets the workshop ruleset to Active and targets the repository’s default branch. The bypass list is empty, and GitHub already has Restrict deletions checked.

![The branch rules list shows Restrict deletions and Block force pushes checked. Require status checks to pass is visible between the pull request and force-push options and remains unchecked.](https://assets.ai.engineer/sites/aiecode2025/sha256/7a81aac4ed1326b19649737325746f764e207172bf9e8e9689873873065ded75.webp)

Locating GitHub’s required status checks in branch rules 31:43 Require status checks to pass is still unchecked, just above Block force pushes. Taylor asks participants to enable it and select the test workflow so it must pass before the default branch can be updated.

![A GitHub diff shows a Python function removing the ticket-page URL prefix to recover the QR token. Below, a new test checks that scanning a ticket URL returns HTTP 200 and the expected ticket ID.](https://assets.ai.engineer/sites/aiecode2025/sha256/b4d7a1673edebfeed2da384f8e420c487ecc9338c5a007c7344c0fb95473813a.webp)

Parsing ticket-page QR codes and testing URL-based check-in 34:02 The proposed check-in code strips the ticket-page URL prefix to recover the QR token, leaving older bare tokens unchanged. A new test scans a ticket URL and checks for HTTP 200 and the matching ticket ID.

![The check-in diff shows ticket resolution moving into a separate function and the removal of the previous duplicate check-in guard. The merge-status panel reports one requested change, one failing check and one successful check.](https://assets.ai.engineer/sites/aiecode2025/sha256/064d4f4f319a9f3f1d6d484e3d0fcb2042f2bfbcb8f7e92a703986bd8e830351.webp)

GitHub blocks the QR check-in refactor after a required test fails 34:19 The refactor moves ticket lookup into resolve\_ticket() and removes the check for a previous admission. GitHub blocks the merge because a required test fails. The presenter identifies it as the test that prevents scanning a ticket twice.

![An inline GitHub review explains that repeated ticket scans overwrite the original check-in time. Gitar proposes checking for an existing timestamp and returning HTTP 409 before recording a new admission.](https://assets.ai.engineer/sites/aiecode2025/sha256/def817a17774176d8f14daa7b42313983921e700d550a7bc36dca518a7541bde.webp)

Gitar identifies the missing duplicate check-in guard and proposes a fix 35:53 Gitar flags a bug in scan(): a second scan admits the same ticket again and overwrites the original check-in time. Its suggested fix checks for an existing timestamp and raises a 409 error before recording another admission.

![The pull request shows one requested change, a failed required test and a successful Gitar check. An Enable auto-merge control and an empty comment editor appear beneath the results.](https://assets.ai.engineer/sites/aiecode2025/sha256/5464aac912076e42e47f8bf13171a60c398c9e1ab0006798bd23f6b1f636e919.webp)

GitHub check results and comment editor for the QR check-in pull request 36:21 Gitar’s check passed, but the required test still fails and one change remains requested. The comment editor is empty as the presenter prepares to tell Gitar to apply the fix automatically and merge once all tests pass.

![Daily line charts track 645 pull requests processed, 1,305 code review findings, 258 CI failures analyzed and 136 user requests handled over 30 days. A donut chart groups 639 pull requests by type, with features accounting for 58%.](https://assets.ai.engineer/sites/aiecode2025/sha256/0c2c2b3d7c7cf94287d6539a5bc92304783c07c39f11ce88211127f6dd98551e.webp)

Gitar pull request activity and code review findings over 30 days 38:09 Across all repositories, Gitar processed 645 pull requests and reported 1,305 review findings in 30 days. Daily findings peaked around October 27, then fell sharply. Features accounted for 58% of the 639 pull requests in the type breakdown.

![A repository search returns seven rows with enabled checkboxes selected. Below the list, the shared configuration section shows zero of three repository slots in use and an Add repository control.](https://assets.ai.engineer/sites/aiecode2025/sha256/f8226f36b1fdaaf424817ee11d7867cca9c34d6263fd72577a9ef0c3eaa41d8e.webp)

Finding and enabling repositories in Gitar settings 42:01 Luttrell-Williams opens Gitar’s settings and searches for nov- to find previous workshop runs. All seven results are already enabled. The separate shared configuration section shows that none of its three repository slots are in use.

![Lines connect repository nodes in a graph labeled 77 repositories and 13 connections. The 30-day summary reports 742 cross-repository checks, 65 findings, 51 open findings and 21 repositories involved.](https://assets.ai.engineer/sites/aiecode2025/sha256/bb7a386e9fad57b51db58c986439b408a622b6fc226f6401c5f5ecfa9097766a.webp)

Gitar Cross Repo analysis of connected repositories and breaking changes 42:45 Gitar’s Cross Repo graph maps connections between repositories to show where a change in one could break another. Over 30 days, 742 checks, including repeat runs on the same pull request, produced 65 findings across 21 repositories. Of those findings, 51 remained open.

![The dashboard shows 135 critical and 108 important open findings, 47 fixed findings and 29 repositories with open findings. The filtered list contains 243 findings and begins with a critical Log4Shell vulnerability.](https://assets.ai.engineer/sites/aiecode2025/sha256/a9c12ed207cfcdf74569cbc37adab4164e2cf40c224102b805d786a5513939e0.webp)

Gitar Agentic Security findings by severity and remediation status 43:19 Across all repositories and PRs for the last 30 days, Gitar lists 243 open findings across 29 repositories. Of those, 135 are critical and 108 are important. The first flags a PR that adds a Log4j version vulnerable to Log4Shell.

At a glance

### Ideas worth remembering

- When a feature changes who holds an object, test what the original owner can still do. Boxoffice validated the transfer itself while leaving the buyer able to cancel and refund tickets already held by someone else.
- A review instruction defines correct behavior. A repository rule specifies when to act and what to produce. Boxoffice used the first to require all-in pricing and the second to compare customer-facing prices across endpoints whenever pricing changed.
- A successful lookup doesn’t establish that an operation is still allowed. After the QR refactor dropped the `checked_in_at` guard, an already-used ticket resolved successfully and the second scan returned HTTP 200 instead of 409.
- Separate permission to write a fix from permission to merge it. Gitar’s `auto-apply` and `auto-merge` commands control those actions independently, and GitHub’s required `test` check can still block the merge after a fix is committed.
- A passing PR can still break a downstream repository or conflict with another pending change. Those failure modes require checking consumers and combinations of changes that an isolated run against the default branch leaves out.

01 [0:13 ↗](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=13s)

### Two checks passed. How could a reseller still void your ticket?

You buy a concert ticket from a reseller. They transfer it to you, pocket your money, then get a refund from the venue. You arrive at the door with a worthless ticket. Both automated checks on the transfer feature passed. What did they miss?

[Taylor Luttrell-Williams](https://ai.engineer/speakers/taylor-luttrell-williams) of Sonar uses a small Python ticketing API called Boxoffice to explore that question. The workshop runs entirely in the browser. Across three independent pull requests, you’ll try Gitar’s default review, give it a business convention it would otherwise have to infer, and let it attempt a repair against a failing continuous integration (CI) check.

Opening a pull request triggers Gitar’s review engine. It can read the diff, description and discussion, consult logs from the CI stages, and apply instructions configured for the project. It posts findings and suggested fixes directly on the PR. When CI fails, it also tries to distinguish a regression introduced by the change from a flaky test or an infrastructure problem. [8:00](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=480s)

That distinction gets more consequential as you give the reviewer permission to edit code. A false positive costs time and tokens. With automatic fixes enabled, it can also cause an unnecessary change. The exercises progressively hand Gitar more responsibility while keeping the test results and proposed changes available for inspection.

02 [10:30 ↗](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=630s)

### Open three pull requests in your own fork

Sign in to [Gitar](https://app.gitar.ai/) and connect GitHub from inside the app. The workshop uses a 14-day Pro trial available to eligible new organizations. The [Boxoffice README](https://github.com/sonar-samples/workshop-gitar-nov/blob/main/README.md) recommends a personal GitHub account because company organizations can require approval for the app or disable Actions on forks.

Fork [sonar-samples/workshop-gitar-nov](https://github.com/sonar-samples/workshop-gitar-nov). Two choices determine whether the exercises will work. Set the owner to the account where you installed Gitar, and uncheck **Copy the main branch only**. The fork should contain four branches, including the three changes you’ll review. [11:04](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=664s)

Open **Actions** in the fork and enable workflows. You should see a workflow named **Test**. Leave it alone for now. In Gitar, open **Settings → Configuration → Repositories**, refresh the list and search for your fork. Check that it’s enabled. If you granted the GitHub App access to selected repositories, you may need to add the new fork to that selection and refresh again.

Boxoffice already knows how to sell tickets. The [`boxoffice` package](https://github.com/sonar-samples/workshop-gitar-nov/tree/main/boxoffice) separates pricing and payment handling from `orders.py`, which handles purchases, cancellations and refunds. There’s a [test suite](https://github.com/sonar-samples/workshop-gitar-nov/tree/main/tests) covering the main operations. Keep the cancellation path in mind when you open the first diff.

Under **Pull requests → New pull request**, choose your own fork as the base repository. GitHub may default to the upstream `sonar-samples` repository. Set the base branch to `main` and the compare branch to `stage-1`. Keep the prefilled title and description, create the PR, then repeat for `stage-2` and `stage-3`. Check the branch names under each title, since PR numbers can differ from stage numbers. [13:30](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=810s)

Open all three before reading the first review. Gitar can start examining each change while its tests run, and the reviews can take several minutes. The expected starting state is green checks on the first two branches and a red check on the third. That gives you two chances to see what a passing suite leaves unanswered.

03 [16:19 ↗](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=979s)

### Stage 1 finds a refund that survives a ticket transfer

![GitHub shows two passing checks below Gitar’s request for changes over the original buyer’s ability to refund a transferred ticket.](https://ai.engineer/api/talk-essay-media/2a1fdb3d219fb6b623451d1b954d70190ec48e6014bf396e0b910703e7244e79)

Both checks passed. The buyer could still transfer the ticket, collect payment and then void the recipient’s ticket by asking for a refund.

Suppose you buy three concert tickets and transfer two to friends. The first PR adds that feature. Open **Files changed** and look at the new transfer logic. It checks for a valid recipient email, rejects void or previously used tickets, and makes sure the event hasn’t started. The PR also adds tests for transfers. [16:19](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=979s)

All those checks ask whether the transfer can go ahead. Now [cancel the original order](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1214s). The venue refunds you and voids all three tickets, including the two your friends now hold.

The transfer changed who holds each ticket. The cancellation code still treats the original buyer as the owner of all three. A regression test can capture the difference. Transfer two tickets, attempt cancellation as the original buyer, then check whether the recipients’ tickets remain valid.

Gitar finds the problem without any supplemental project instructions. Where should you look for the reasoning? On **Conversation**, the inline finding points to the relevant code and explains the buyer’s remaining ability to cancel and claim a refund. A separate dashboard comment summarizes the review. Gitar updates that comment as it works, so scroll through the conversation to find the individual thread. [21:14](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1274s)

The live review takes long enough that Luttrell-Williams opens a previous run of the same project while he waits. The new finding arrives as he’s explaining the bug. Results can vary between runs, and he recommends keeping deterministic, rules-based analysis alongside this probabilistic review. A repeatable test for cancellation after transfer would preserve the discovery for future changes.

Reply `gitar fix` directly under the inline finding. Gitar acknowledges the request and starts working on a fix. It delivers the change as a new commit on the PR branch, so you can open **Commits**, inspect the diff and check the test result. Luttrell-Williams later reports that the issue was fixed, though the walkthrough moves on before inspecting the patch. Leave this PR open and unmerged for the exercise. [22:06](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1326s)

04 [23:30 ↗](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1410s)

### Stage 2 teaches the reviewer what a ticket price means

![The price check compares a ticket listed at 5,000 cents with the 5,350 cents charged at checkout.](https://ai.engineer/api/talk-essay-media/8b3b1c808fc014ea0effec7e3522287f0e362dc07e4c8689f00ca8ac87bbc816)

Adding the mandatory fee in its own field leaves the listed price $3.50 short. The reviewer checks the number a customer sees against the amount they must pay.

The second PR adds a mandatory $3.50 service fee per ticket. The venue advertises all-in pricing. A customer buying three tickets should see the additional $10.50 included in the quoted total before checkout. A developer could calculate the fee perfectly and still break that promise by showing a lower price until the customer pays. [23:30](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1410s)

The venue’s promise might ordinarily live on a Confluence page or in a senior engineer’s head. This branch puts it in a Markdown file under `.gitar/review/`. Luttrell-Williams reads out the requirement that captures his own frustration with buying concert tickets. “Checkout must never charge more than the price we listed.” [26:30](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1590s)

Open the two files under `.gitar/` in **Files changed**. They give Gitar different jobs.

- **The review instruction in `.gitar/review/`** defines a correct customer-facing response. The price in cents must include face value and every mandatory per-ticket fee. The API can itemize the fees as long as they’re already included in the headline price.
- **The rule in `.gitar/rules/`** defines when to act and what to produce. Whenever a change affects how prices are calculated or returned, post one PR comment headed **Price Display Check**.

Back on **Conversation**, which responses would leave a customer expecting to pay less? The rule asks for a table with the endpoint, field, amount the customer pays per ticket and an all-in verdict of yes, no or not applicable. Several entries in the demonstration get a **No**, accompanied by an explanation of the discrepancy. [28:01](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1681s)

That table gives a human reviewer a way to compare the API’s different representations of the same purchase. The inline finding cites the instruction that establishes the policy. The separate table is the action the rule took. If you expand **Verification** in the dashboard comment, the Rules count tells you how many actions ran, which is a different question from how many prices violated the policy.

The review also packages the issue and relevant context into a prompt you can hand to another coding agent. You could instead ask Gitar to repair it as in Stage 1. This exercise stops at review, so leave the pricing PR open without requesting a fix or merging it.

05 [30:01 ↗](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1801s)

### Stage 3 makes the test result a condition of merging

The third exercise gives Gitar permission to apply a fix and arrange a merge into `main`. Before issuing either command, configure GitHub to wait for the test suite. Otherwise, enabling automatic merging alone leaves out the condition this exercise depends on. [30:01](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1801s)

1. In your fork, open **Settings → General → Pull Requests** and enable **Allow auto-merge**.
2. Under **Settings → Rules → Rulesets**, create a new branch ruleset. Give it a name, set enforcement to **Active** and select **Include default branch** as the target.
3. Enable **Require status checks to pass**, add the `test` check from GitHub Actions and click **Create**. Leave the other settings at their defaults for this exercise.

Which result will actually block the merge? Look for `test` in the required checks list. The workflow is named **Test**, and the ruleset requires its `test` status check. If GitHub doesn’t offer it in the picker, the [workshop README](https://github.com/sonar-samples/workshop-gitar-nov/blob/main/README.md) suggests running **Actions → Test → Run workflow** on `main`, then searching again. [31:49](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1909s)

The README adds a Gitar prerequisite for reproducing the automatic merge. In **Settings → Configuration**, find the fork and open its repository **Overrides**. Turn on **Auto-approve PRs based on code review**. Leave the additional toggles, including **Auto-merge PRs**, off. That lets you enable merging for Stage 3 by comment while the first two PRs stay open. The main Behavior setting would apply much more broadly.

06 [33:24 ↗](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2004s)

### Why the same QR ticket worked twice

![Gitar highlights the check-in timestamp assignment and suggests rejecting an already scanned ticket before writing a new time.](https://ai.engineer/api/talk-essay-media/def817a17774176d8f14daa7b42313983921e700d550a7bc36dca518a7541bde)

A second scan can overwrite the first admission time. The proposed guard returns HTTP 409 when a timestamp already exists, preserving the record of the first entry.

The `stage-3` branch lets gate staff scan the QR code on a customer’s ticket page. The diff changes check-in logic, adds a QR module and expands the check-in tests. This time GitHub shows the merge as blocked. Follow the failed check into the workflow’s `pytest` stage and you’ll find the test that says a ticket cannot be scanned twice. [33:24](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2004s)

The test name tells you which promise broke. Why did a second scan succeed? Gitar’s CI analysis traces the failure to a refactor that moved ticket lookup into `resolve_ticket` and dropped the `checked_in_at` guard. A QR code can still identify a perfectly real ticket after someone has used it. The missing check was what prevented that ticket from admitting anyone else. [34:54](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2094s)

On a second scan, the API returned **HTTP 200** instead of the expected **HTTP 409 Conflict**. At the venue, that would let someone keep presenting the same code to admit people behind them. Read the CI diagnosis in Gitar’s dashboard comment before applying the fix, since the updated review replaces that explanation.

The repair needs to preserve QR lookup while rejecting a ticket that already has a check-in recorded. There’s a further distinction for anyone implementing this in production. The repeat-scan test exercises an already checked-in ticket. Establishing that two simultaneous scans can’t both succeed would also require checking how the system reads and updates that state atomically.

07 [36:24 ↗](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2184s)

### Let Gitar apply the fix and GitHub enforce the merge condition

How do you authorize the repair and the merge for this PR alone? Post one new comment on **Conversation** with these two lines. Keep `on` immediately after each colon so Gitar recognizes the commands. [36:24](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2184s)

```
gitar auto-apply:on
gitar auto-merge:on
```

`auto-apply` lets Gitar commit a proposed repair without asking you to approve each edit. `auto-merge` lets it enable automatic merging for this PR. GitHub still requires a passing `test` result on the new commit. If that check fails, the merge stays blocked and Gitar can use the new failure to attempt another repair.

Luttrell-Williams submits the commands and moves on before the live run finishes. The [README](https://github.com/sonar-samples/workshop-gitar-nov/blob/main/README.md) describes what to look for in your fork. Gitar pushes a fix commit, its dashboard changes from **Blocked** to **Approved**, and the timeline records that it enabled auto-merge. GitHub marks the PR **Merged** once the required check passes. Open the commit and make sure it changed the application code that handles check-in.

If you see **Approved** but the PR hasn’t merged, you now have two places to investigate. Check whether Gitar can auto-approve the fork and enable merging for this PR. Then check whether GitHub allows auto-merge and whether the active ruleset’s required test passed. Approval and a passing build answer separate questions.

The dashboard can apply these behaviors to selected repositories or an entire organization. For teams moving beyond the exercise, the README also separates approval criteria in `.gitar/config/approve.md` from merge criteria in `.gitar/config/merge.md`. Gitar reads the latter from the default branch only, so a proposed change can’t grant itself permission to merge by editing its own criteria.

### What has to happen before the QR fix reaches main?

**Auto-apply enabled** Gitar — Gitar can apply the QR repair without another manual review.

**Fix commit** Gitar — The PR branch receives the proposed change to check-in behavior.

**Required test check** GitHub — GitHub Actions tests the updated branch, including the repeat-scan case.

**Merge blocked** GitHub — The failing check prevents the change from reaching main.

**Auto-merge enabled for this PR** Gitar — The second command requests a merge when the repository’s conditions are met.

**GitHub merges into main** GitHub — The automatic merge requires both the merge request and a passing check.

The two commands authorize different actions. Enabling auto-merge can leave a PR waiting while GitHub checks the repair. A failed test keeps the branch protected and supplies a new failure for Gitar to investigate.

Read the diagram as text
- **Auto-apply enabled.** Gitar — Gitar can apply the QR repair without another manual review.
- **Fix commit.** Gitar — The PR branch receives the proposed change to check-in behavior.
- **Required test check.** GitHub — GitHub Actions tests the updated branch, including the repeat-scan case.
- **Merge blocked.** GitHub — The failing check prevents the change from reaching main.
- **Auto-merge enabled for this PR.** Gitar — The second command requests a merge when the repository’s conditions are met.
- **GitHub merges into main.** GitHub — The automatic merge requires both the merge request and a passing check.
- Auto-apply enabled → Fix commit: Authorizes the edit.
- Fix commit → Required test check: Triggers tests on the fix.
- Required test check → Merge blocked: Fails.
- Required test check → GitHub merges into main: Passes the required check.
- Auto-merge enabled for this PR → GitHub merges into main: Requests automatic merge.

08 [39:14 ↗](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2354s)

### What a single pull request can’t show

A pricing convention can fit in a short Markdown file. Other requirements live in the work item that prompted the change or in a discussion about an exception. Gitar’s functional validation can compare a PR with a linked issue to check whether the implementation covers the requested behavior. The dashboard offers connections to Jira, Linear and Slack under **Settings → Integrations**, and a reviewer can reference a Jira ticket or Slack thread for context. [39:14](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2354s)

The closing dashboard tour covers capabilities beyond the hands-on Pro exercise. **Knowledge** uses reviewer feedback about conventions and false positives, with feedback weighted by reviewer seniority. It also exposes the sources behind the guidance. The analytics dashboard groups findings by project and severity, while Knowledge helps explain where a review’s expectations came from.

Two other checks widen what counts as the change under review.

- **Cross-Repo Analysis** looks for a change that merges cleanly in one repository but breaks code in another repository that depends on it.
- **Cross-PR Analysis** compares changes still in flight. Two PRs can each work against the same starting point and fail when combined. Reviewing each one against `main` alone misses that interaction.

Which other code should you investigate when a repository’s own checks pass? The Cross-Repo dashboard draws a graph of relationships between repositories and lets you inspect open findings. The graph gives you a place to look for affected consumers. The tour also introduces **Agentic Security**, with prompt injection as an example of a vulnerability it looks for. These are dashboard examples, beyond the three Boxoffice experiments. [42:45](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2565s)

A practical next experiment is to keep the venue’s pricing promise while discarding the buggy fee change. Open a separate PR that copies just `.gitar/` from `stage-2` into your fork’s `main`. The instruction and rule will then apply to future PRs. Change how the API returns a price and see whether the review catches the discrepancy and posts the comparison a human reviewer needs. The [workshop README](https://github.com/sonar-samples/workshop-gitar-nov/blob/main/README.md) also explains how to try a convention from your own project.

### Resources

#### From the talk

- Fork the Python ticketing API with all three exercise branches. The README includes the merge prerequisites, copyable commands, expected results and troubleshooting steps.
- [Gitar dashboard](https://app.gitar.ai/) Reference [0:58](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=58s)
	Connect GitHub, check whether the workshop fork is enabled and configure automation for that repository.

## 主辦方機器逐字稿

[0:13](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=13s) Okay. Well, hello, good afternoon, and welcome all to my hands-on session covering Gitar. Not the instrument. It's an AI code change verification agent for your CI. Appreciate you bearing with. We do have the screen shared now. Um, my name is Taylor Luttrell. I create developer content at Sonar, the makers of SonarQube. I'm not gonna talk about SaaS today. Instead, I'm excited to get

[0:43](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=43s) y'all up and running and rocking and rolling with Gitar so that you can both find and crucially fix issues in your agent-generated code. So if you would, before we dive into the hands-on component of this workshop, go ahead and direct your attention to the screen that we now have shared right over here. I've prepared for y'all a QR code and also a link there below, which when followed, will guide you to set up a free, I should note, free 14-day trial for Gitar Pro edition. Now, it's gonna be really important

[1:28](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=88s) if you wanna follow along step by step and play by play with this workshop in real time, or even if you just wanna take it home and do it later and run it on your own repositories, go ahead and scan that on the screen, and it'll help you get all set up. You'll want to install it as a GitHub App. So with that out of the way, I have for you also another QR code, and I promise that this presentation is not exclusively QR codes, but

[1:57](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=117s) this one is also very important in that it is the dedicated workshop repository that you're gonna follow along with to get up and running with Gitar. We have a number of branches that are open. We're gonna create PRs, and you'll be able to exercise some of Gitar's super neat capabilities. So I'll give y'all a second to sign up for the Gitar trial if you'd like to follow along and also get signed into GitHub and navigate to that

[2:27](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=147s) repository. I do wanna note that in this workshop, everything we do is going to occur in the browser, so not gonna need to install any local tools or set up any local environments. It's all going to be very easy and, um, and beginner friendly. So give y'all a minute. While you're getting signed in and set up, if I could get a quick show of hands from the audience, who amongst you is currently using an AI code reviewer as part of your

[2:57](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=177s) CI? All right. Let the record show that's about half of y'all, which is what we like to see. But whether you do or you don't, I do hope that you'll be able to derive some utility from this workshop today. Um, give y'all another minute. Just a couple of housekeeping notes as you're getting set up. So in this workshop, I'm gonna guide you through a few things in particular, namely installing Gitar as a GitHub App, simple enough, and then actually utilizing Gitar across three different pull request

[3:29](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=209s) scenarios that demonstrate how verification with Gitar goes beyond basic code review. And I'm gonna start really slow with Gitar's out of the box verification, and then I'm gonna move and ramp up into some more advanced configurations. We're gonna make a project specific configuration that teaches Gitar your conventions. And lastly, we're gonna finish with a CI failure diagnosis and some automated fixes

[4:00](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=240s) in hand. So if you will-- if you are following along actively, then by the end of this workshop, you'll walk away with Gitar installed on the 14-day trial, three verified pull requests, and then also a practical understanding of verification instructions or repository rules and CI failure analysis. Before I get hands-on, I do want

[4:29](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=269s) to walk through a scenario that I'm sure many, if not most of us, are intimately and frustratingly familiar with. That being, uh, while we know that AI coding agents are wildly effective at writing code at speed and also at volume, and while these agents are in fact supercharging our teams to write more code and to write more code more quickly, we ought to stop and ask ourselves who

[5:00](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=300s) or what is actually verifying the code that our agents ship, and then consequently, whether the code that our agents ship is not only secure and maintainable and reliable, but also practically and not just technically correct. So as agents generate changes faster than anyone can realistically inspect, a couple of very serious issues arise. First and

[5:30](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=330s) foremost, there is created an obvious review bottleneck wherein teams operate with the same number of people but are now inundated with an increasing number of code changes that they then need to review, right? And as a result, queues are growing. We're finding that merges are waiting, sitting unattended to, and reviewing is effectively becoming a job that... or a chore rather, that nobody wants to handle. We're also noticing an increase in the

[6:00](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=360s) number of production level incidents because incidents scale with the rate of change, given that coding agents do not always respect things like your project's conventions, your coding guidelines, or the architectures that you spent a lot of time devising and then maintaining. And with these issues threatening to undo the progress that coding agents promise in the first place, we find that the answer has to be better than human review, but also

[6:30](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=390s) fast enough to keep up with the rate that changes are being introduced. And so at Sonar, our answer is Gitar. As I mentioned, it's an AI code change verification agent. And in my opinion, it stands out in a number of ways, including but not limited to the fact that it functions with a high signal-to-noise ratio, basically minimizing false positives in order to improve the fix rate and reduce token expenses.

[7:00](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=420s) It also, and this is neat, it diagnoses CI failures. So in doing so, it's separating real breakages from flaky noise or infrastructure noise, and then going beyond that to actually create fixes and validated fixes. It also fixes issues autonomously, so letting you basically move forward quickly and freely. I want to note too that although it does fix issues autonomously, you still have the reins, so you can choose your level of involvement and also your level of

[7:30](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=450s) automation should you like to be more involved in the review process. And lastly, it iterates until all of your changes pass your CI to be absolutely certain that you can ship the code that your agents are generating with confidence. Uh, one more thing that I want to note as we're going through this, uh, it does provide transparency as well into the review and CI process. We have a number of dedicated analytics dashboards so that you can

[7:59](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=479s) continuously improve the speed and delivery of your agent-generated code. So Gitar leverages a variety of contextual sources to accomplish all of this, suggesting educated fixes, uh, informed by a number of things, including but not limited to, uh, PR diffs and, and details, um, all of the comments that are attached to a given PR, its description and whatnot. Uh, the CI logs

[8:29](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=509s) themselves from all of your various stages, um, project-specific instructions that your org sets. These are highly configurable. You define them yourself, and they can apply to all of your repositories or select repositories. It's super easy to turn them on and off. Um, repository rules or triggers that act, um, on certain conditions, and then a whole lot more, and I'll touch on some of the more advanced features after we do the hands-on component. And

[8:59](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=539s) for anybody that's worried about a potential noise problem, uh, as I mentioned, uh, Gitar is tuned for signal, uh, because we do understand that every false positive is a token spent and risks, um, an unintended change as well. So rather than adding more noise and burdensome decisions to a, an already sometimes complicated review process, uh, Gitar does the work of getting the change through and in the process both fixing and

[9:29](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=569s) also verifying. So how does it work at a high level? Gitar's review engine is triggered when you open a pull request, and it calls upon that wide body of context that I was talking about just a minute ago to produce findings and fix suggestions in addition to the findings posted directly to the pull request as actionable, uh, guidance that you can interact with, or, uh, if you so choose to enable it, uh, to automatically fix and then to merge

[10:00](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=600s) as well. So I'm gonna walk you all through that. If by now you have set up the free trial, then that's great, and signed into GitHub. If you haven't or you joined a little late, then you can find the trial at gitar.ai.com. [The workshop README lists app.gitar.ai for sign-in.] Just to reiterate, that's gonna get you a 14-day free trial for our Pro tier. And then for the workshop repository that we're gonna be working through today, that's

[10:30](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=630s) located at github.com/sonar-samples, and it's gonna be the first repository under the list in the Repos tab. So if by now you've navigated to the workshop-gitar-nov repository, then the very first thing that we're gonna do, and I'm, I'm trying to keep this very beginner-friendly, so apologies if I'm going very slow, y'all, but, uh, we wanna make it very inclusive. First thing that you wanna do is fork the repository, so go ahead and

[11:00](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=660s) click on Fork. You can name it anything you want. I'm gonna go ahead and call this one Run. And also, I wanna note, make sure that the owner is the account or the org within which you have installed Gitar as a GitHub App. This is critical, otherwise you're not gonna be able to use it.

[11:24](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=684s) One more thing of note, this right here, Copy the main branch only, leave this unchecked. This project has a number of branches. We're gonna use those to raise PRs for Gitar to then analyze, so please keep this unchecked. And go ahead and create that fork.

[11:48](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=708s) And we'll give it a minute, and voila. As a next step, you're gonna wanna navigate to the Actions tab up here. By default, GitHub does not enable Actions workflows on forked repositories. We wanna make sure that we can run our workflows, so go ahead and click I understand my workflows. Go ahead and enable them. Go ahead and click that as well.

[12:15](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=735s) You can see here that this ships with a basic test workflow. Don't run that workflow yet. We'll do it in a minute. And that's all the setup required for now. So a little bit about the project that we are working within in this hands-on workshop. I've created for y'all Boxoffice. It's, it's illustrative. It's a very simple Python application. Effectively, it is a ticketing API for a hypothetical concert venue. If we click into the source in this boxoffice directory, you can see that we have a number of Python files which handle all

[12:56](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=776s) manner of things related to the, uh, ticketing and the pricing and the fulfillment of tickets so that people can attend events. We have, for example, uh, orders.py, which handles ordering of a ticket, but then also the cancellation and refunding of a ticket. We have payments, which handles payments, and pricing, pricing, as I'm sure you can imagine. Although this is very simple and illustrative, we do also have a number of tests as well, covering all of these, uh, major,

[13:26](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=806s) uh, methods and whatnot. And so with that out of the way, we're gonna go ahead and open the pull requests off of the branches that come with this project. So we have s- we have three branches, one for each stage of the workshop. Go ahead and navigate to Pull Requests. You're going to create a new pull request. We're gonna do this for each branch right now, and the reason being is Gitar can take a couple of minutes to analyze and conduct its review, and then

[14:00](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=840s) post all of its findings to your pull requests. And so if we do it all concurrently, go ahead and get that out of the way rather than having to wait for them all to run sequentially and kill time, basically. So in, um, opening each pull request, remember to select the fork that you are working within. Otherwise, by default, it's going to be the, the upstream repo. So go ahead and click into the fork that you made. We're gonna start

[14:30](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=870s) with stage-1, simple enough. And create the PR, and confirm. Simple as that. And just to reiterate, we're gonna do that for the other two now as well so we have the, uh, analysis complete. You can actually see already that, um, our test suite is beginning to run, and Gitar is already taking action. It's going to wait for the test to complete, but it's already digging in. Okay, so let's raise the second and the third pull requests as well.

[15:07](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=907s) Remember to select the forked repo. Do stage-2. And I do wanna note that if at any point you get left behind, you have any blockers, you have any questions, unfortunately don't have an SE in here to help resolve those questions live, but we do have all the instructions in the README contained within this repository. So you can go ahead and click into there should you like. And if you just wanna take it home and better familiarize your, yourself with the tool after this event, you can also do that, and the, uh, the instructions will persist. Okay, so that's number two. And then lastly,

[15:47](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=947s) last little bit of setup is we're going to raise the third and the final pull request. Quick reminder to select the fork within which you're working. Now we'll do stage-3.

[16:07](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=967s) And voila. Okay, we have raised all three of our pull requests. Gitar is getting to work on each one of them. So by now, it should have completed for the first one that we raised, and we can go in, and we can look at some of the things that it surfaced and some of the suggestions that it has. For this first branch, we're just using Gitar's out-of-the-box review. So we haven't thrown any context at it. It's not working with any of our specific conventions. It doesn't have all that much insight into

[16:49](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1009s) our code base except for what it has access to, and not that which we have provided as a supplement. So you can see in this code change, we want to enable customers to transfer tickets to another person. So basically, at a high level, were I to buy three tickets and I wanted to transfer two of them to friends of mine, I would now be able to do so. If you click to inspect the diff, you can see how it's gone about making that change.

[17:19](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1039s) Here we've updated our tickets.python file, also our transfers file as well. [The stage-1 branch lists this file as boxoffice/api/tickets.py.] We actually created this one for the express purpose of transferring over tickets, and there's a number of, of checks, as you can see. For example, making sure that there's actually a valid email address, that the ticket isn't void, that the ticket hasn't been used, and that the event has not by now already started. And then also, um, uh, test coverage as well for the, the transfer, uh, file

[17:49](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1069s) itself. Now, if I navigate over to the conversation, it does appear that Gitar is still working. I'm gonna give it a minute to complete. While it is completing, I do wanna point out one thing. So I do work with Sonar. We're the makers of SonarQube. Right now I'm showcasing our AI code reviewer. But I do wanna highlight that as important as it is to have a probabilistic means of sussing out some of these

[18:23](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1103s) issues, especially on your PRs, it's also very important to use this complementarily with rules-based deterministic analysis and the sort that many, um, SaaS tools, uh, provide. So this is not by any means meant to replace that. It is complementary.

[18:44](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1124s) I'll give it a little while to do its thing. Is Gitar not a deterministic code analysis? No, it's our AI code reviewer. It's, it's not rules-based whatsoever. You know, this is taking a while. What I will probably do is open a run that I had already completed to work through, as I'm not entirely sure why it is taking its sweet time, but in any case, the show must go on. So if you bear with me for just one second, I'll go ahead and open another one. This won't affect your ability to click through and walk through step by step.

[19:19](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1159s) Shouldn't be an issue. Okay, I'm gonna go ahead and open the first pull request. This is in fact the same project, so it's going to be a very similar result.

[19:39](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1179s) We can see that Gitar, in analyzing our pull request, creates a recommendation. Go ahead and go back to this one and just see if it's wrapped up.

[20:14](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1214s) Okay, so if we go into the issue that it had caught, at a high level, this code change introduces a, an unintended change, and not one that is necessarily, um, an engineering defect, but rather an issue of intent, in that when the original ticket holder cancels their ticket, it also cancels a ticket for anybody that they have transferred tickets to. Basically, the

[20:44](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1244s) original email address holder, in canceling their ticket, cancels the tickets for anybody that they have transferred to, and this is, is easily exploitable. Somebody could, for example, uh, purchase a ticket, then sell it to you and transfer it to you in the process, then cancel the ticket and receive a refund while you no longer have a valid ticket. So that is the issue that it is addressing. Um, and it's

[21:14](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1274s) no doubt a, a very serious issue, but if you... By now, if you've received a response from Gitar, I myself have not. Oh, voila, there we go.  Perfect timing. So as you can see, Gitar has pointed you to the location of the issue, and it's created a summary of the issue at hand. So here it says, "A buyer can still cancel and refund after transferring tickets," as I just explained, and this is really useful, right? In addition to this,

[21:44](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1304s) Gitar has also posted a high-level summary of its overall code review. Now, were there any issues in its CI analysis, it would post those as well. But for now, we're sticking with the code review, as that's relevant for the, the issue posted. So again, a summary of the issue in question.

[22:06](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1326s) And fixing the issue is, is super simple. It's as simple as, in fact, commenting gitar fix. Go ahead and post that comment. If Gitar has spat out a recommendation for you by now, go ahead and leave as a comment, gitar fix. It will take note of that, and then it will go about iteratively fixing this issue, making sure not to fail your test cases and ensuring that it

[22:36](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1356s) doesn't regress anything else. So I'm gonna refresh my page. You should see Gitar having taken note of the directive to fix this issue. Okay, you can see Gitar has responded. That's awesome. Now it's going to go about creating the fix, and I'm not gonna stand here and wait for that to complete. We have other and, and bigger and more important things to talk about. But effectively, it's going about creating the fix. It's going to push that as a commit, and when that's complete, you can navigate to the Commits tab, inspect the commit, peep the diff, and then should you like,

[23:20](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1400s) you can either merge it manually, or as we'll discuss in a couple of steps, you can merge it automatically as well. So that's stage one in a nutshell. We'll now click into the second of the three pull requests that we had opened. This one, number two right here. Go ahead and navigate to that, if you would. And this pull request takes advantage of a couple of contextual features that Gitar enables. So one thing that I wanna discuss is all of the conventions and all of the

[24:00](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1440s) context and all of our standards that exist outside of the agent's purview. Agents don't have insight into these things because perhaps they live in the head of a senior engineer, or they live in your external documentation on a Confluence page, for example. Um, and they're not readily available to your agents, and so as a result, your agent cannot steer its review and its fix accordingly. And so as a result, we provide a couple

[24:30](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1470s) of mechanisms to better inform your reviews, and I wanna walk through those real quick. So in addition to all of the logical changes that we have pushed with this code change, we've also added a couple of directories and files therein. So the first one is .gitar/review. Review contains all the context that you wanna throw at

[24:59](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1499s) Gitar to steer its review. And I encourage you, outside of this workshop, if you wanna take it home and you wanna use it on one of your own projects, throw as much context as you can. We've gotten really creative with some of the context that we've thrown at it, and it's very effective at parsing that and then guiding its reviews accordingly. So in this case, we've added a single Markdown file to our review directory. It's called all-in pricing. To recap, this PR, this code change,

[25:30](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1530s) introduces a $3.50 per-ticket service fee for our hypothetical concert venue. So basically every ticket, in addition to its base price and whatever fees are appended, uh, is, is now being made $3.50 more expensive. But at this hypothetical company, we also promote having included all of the price as a final and, and all-in value so that you're not left blindsided.

[26:00](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1560s) Maybe you can relate to this. I personally hate buying a ticket for a concert, for example, being quoted one price, and then by the time I have to check out, there's been a whole host of, you know, hidden fees that have been added, um, therein. It's, it's not transparent, and for this hypothetical company and in this hypothetical situation, they care about the user experience and so want to prevent that. And so in this Markdown, we've provided a simple instruction, right? Every price we show a customer

[26:30](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1590s) is the all-in price. It's the face value plus every mandatory fee. Checkout must never charge more than the price we listed. And in any customer-facing response, price cents, the price variable, must include all mandatory per-ticket fees. [The stage-2 pricing rule in .gitar/review/all-in-pricing.md uses price_cents.] Fees may be itemized in addition but never added on top of a lower headline price. Yada, yada, yada, yada. We want the all-in price, and our code changes need to respect that.

[27:02](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1622s) In addition to the instructions, we also have this rules repository, and rules are really neat, and they're something that I use often with Gitar. You can think of a rule kind of like a trigger. It acts on a certain criteria or given a certain condition to do... Given X, it does Y, essentially. So in this case, any time the pricing is adjusted, we want to display a price check on the pull request itself. And this is

[27:31](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1651s) useful for other reviewers if you have a human reviewer in the process. When this pull request changes, as it says, how prices are calculated or returned, post one pull request comment headed Price Display Check. Include a table with the column endpoints, the field, what a customer pays per ticket, and whether or not it is all in, yes, no, or non-applicable. Here's a quick sneak peek of what Gitar has found in our case. I'm gonna go ahead and go

[28:01](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1681s) back to the conversation at hand, and we can see it firsthand. So as was triggered by the rule that we established, we have here a Price Display Check. So for any human that's reviewing this, you can see automatically, okay, for these changes that have been made to the pricing, does it respect our business conventions? Does it respect our business logic in representing the all-in price or no? And for some of these, it's no, which is a good call-out, right? And then, of course, a

[28:31](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1711s) description as well in how it violates this rule. As we saw with the last review, Gitar also posts a code review as well, which sums up at a high level what we just covered in effect. Uh, the bug, I do also wanna note that in posting its comments, it creates a prompt for agents that you can, should you like to remediate these issues manually and assign it directly to another agent, you can just copy that and hand it off, and it has some relevant context to

[29:01](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1741s) be able to get the job done. There's also a verification dropdown and some options, basically how you can respond in kind to the raised comment if you want to, uh, instruct Gitar to handle it automatically, uh, if you wanna reduce or increase the verbosity of the review, et cetera, et cetera, et cetera. Now, because I wanna walk you through the third and final example, and that's gonna take a little bit more setup, I'm going to refrain from commenting back on this and instructing Gitar

[29:31](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1771s) to fix the problem at hand. I think you get the idea at this point. And so if you would, if you're following along, go ahead and click into pull request number three. So before I continue, um, this is gonna require just a little bit more configuration, um, so if you're following along and you've, you know, you miss a step, feel free to go back to the README in the repository,

[30:01](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1801s) and that's gonna help you get unblocked, um, or just take it home and, and do it later. As you wish. So for this setup, we're going to want to navigate to our project settings and then down to pull requests. Go ahead and navigate down here. What we wanna do is we want to select Allow auto-merge. For this exercise, we're going to allow Gitar to automatically

[30:31](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1831s) apply any changes to fix these issues and then also to automatically merge into main when the CI is green. But from the GitHub side, you have to have allowed auto-merge. So that's step one. Go ahead and do that if you would. As a next step, we're gonna navigate to Rulesets here on the left sidebar under Coding, Planning, and Automation, and click into Rulesets, if you would please.

[31:00](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1860s) We're going to create a new ruleset and a new branch ruleset in particular. And we'll give it a name, and it can be anything. I'm calling this one Workshop 'cause that's what we're doing. And an enforcement status disabled by default. We want it to be active when this goes into effect, so go ahead and select Active please. And then we're going to establish the branch targeting criteria as well. Which target is going to be all default

[31:30](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1890s) branches, so go ahead and select that as well. And the rule that we want to enforce is we want to... Let me see if I can find it here. Require status checks to pass. That's gonna be the only one that you check on if you're following along. We're going to add a check, and we're going to check specifically that the tests, the, the test workflow that we had created passes. This is a prerequisite now. So go ahead and select test, and we're good to go. And to quickly recap in case you are, um, following attentively, uh, we are creating a new ruleset. We gave it a

[32:19](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1939s) name. We ensured that the enforcement status was active. We are targeting, uh, default, uh, branches. We are ensuring that, uh, we are requiring status checks to pass, and then we added a check respective to our tests. And that's it. All you have to do now is click Create.

[32:42](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1962s) Because my company, uh, requires this, it looks like I'm going to need to provide a code.  If you'll bear with me. And there we go.

[33:07](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1987s) And voila. Okay. Our ruleset has been created, so we can now dive into the third step of three steps. Gonna navigate to that third open pull request. And so at a high level, this code change is introducing the ability to accept ticket page QR codes at the gate. So at this hypothetical company, what we are trying to introduce is the ability then when you purchase a ticket to take the corresponding QR code and then present it when you enter the venue as a means to check in. Super simple, right? If we inspect the diff, look into what was changed, we can see that we made some

[33:54](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2034s) basic changes to the logic in our check-in file. Oh, sneak peek of what Gitar has found. We'll dive into that in a second. Uh, we have created an entirely new file called qr.python, and we have, uh, enhanced our test coverage of the original check-in, uh, file as well. [The stage-3 branch lists this file as boxoffice/qr.py.] And so that is what we are working with. But you may have noticed after we created the ruleset and we raised this PR that the merge status has been

[34:24](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2064s) blocked. If you look at the top right of the screen, the merge status is blocked, and the reason being is our tests, or at least one test, has failed. To click into that for more visibility, this will take us to our workflow and to the, uh, pytest stage, and we can see the reason right here. It says, "Test ticket cannot be scanned twice." You may be asking, what does that mean, right? What is even that?

[34:54](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2094s) And so if I navigate back to our pull request and the conversation, the open conversation for PR number three, you can see what has actually occurred. So at a CI level, obviously one of our tests failed, and Gitar is good at reporting that. It says, "One test failure in the ticket check-in flow. Scanning an already checked-in QR ticket returns two hundred instead of four oh nine because the PR's refactor into resolve_ticket dropped the checked_in_at guard."

[35:24](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2124s) So in effect, while a ticket scan should be atomic, because of this unintended change, one would hypothetically be able to scan their ticket, their QR code I should say, as many times as they would like and effectively let in the people behind them, right? Which is not what was intended with this code change. So here again, Gitar has pointed us to the location of the issue at hand, reported

[35:54](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2154s) this as a bug level finding, and then it has also created as part of its summary, uh, a means to remediate it manually should you like. But that's not what we wanna do. The reason we created the ruleset in the first place and enabled auto-merge is so that we could instruct Gitar to automatically fix this iteratively and then to automatically merge it once our CI is green. All of our tests have passed as a, as a part thereof, right? So what I will do

[36:24](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2184s) to enable this, and I would encourage you to do, is we're gonna type in gitar first, auto... Let's say U-T-O, auto-apply, and we're turning that on. And then the second is going to be, uh, gitar auto-merge:on. And as the names imply, the first one is going to allow Gitar to automatically go about applying the fix without coming back to you for review, right, for your,

[36:54](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2214s) your own verification. And the second is going to allow Gitar to automatically merge in these changes once our CI is green. So with both of these set, it's as simple as commenting, and we'll let it get to work.

[37:14](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2234s) And again, I, I don't wanna hold you hostage up here 'cause it could take, you know, a couple of minutes to perform the fix and then go about the merge. But in effect, that is our workshop in a nutshell. So we did a basic out of the box review with Gitar, found an issue, we instructed it to fix the issue, it then fixed the issue. The second is providing context to our agent to better steer its reviews because there are things that it otherwise would not have insight into

[37:44](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2264s) and know to fix. For example, violations of one's business logic where the intent of the code change does not in fact align with the reality of the changes that it has made. And then lastly, how to go about automating this. And I wanna note that for illustrative purposes, I've spelled it all out, and I've instructed Gitar manually to go about, um, performing the, the auto-application and the auto-merge. But if you would like, you can also navigate to your Gitar dashboard. If you

[38:14](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2294s) signed up for the Pro trial, then you should have access to this, and you can instruct Gitar to perform these automatic, um, actions at an org level. So you can select the particular repositories should you like or all of the repositories, and it can perform this automatically without you ever having to be involved. Though that said, if you want to configure your level of involvement, that too is, is possible, um, if you're not, uh, especially trusting of the process or don't wanna defer entirely to an AI agent

[38:44](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2324s) to fix and merge everything. So with that in mind and with the hands-on and the practical component of this workshop complete, there are a couple additional and sort of more advanced features that I would like to touch on, um, and which I did during this, this talk, but would basically go beyond the scope of the tier that you have access to and then also the scope of this presentation.

[39:14](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2354s) Um, so I, I first want to touch on its, uh, functional validation capability. Basically, it checks each PR should you like, for example, uh, the ticket that it implements, so in the case of Jira, um, so that the change is correct and also complete and not just clean. Uh, it also works, it integrates with, uh, Jira, it integrates with Linear, it integrates with Slack as well, which you can connect under, uh, Settings and Integrations if you have

[39:44](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2384s) logged into the Gitar dashboard. So for example, um, given that you can integrate with Slack, uh, you can reference a Slack message or a Slack thread or a Jira ticket for context and comparison to better inform and structure your reviews. Um, Gitar also provides a feature that we call Knowledge, in that it learns your conventions and false positives from your own feedback over time. This gets better with time, and it's also weighted by

[40:19](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2419s) reviewer seniority. It takes that into account as well. At a high level, it shows the rules behind every review and where they came from and how they come into play. There's also Cross-Repo and Cross-PR Analysis. These are pretty neat. I'll start with, uh, with Cross-Repo, where Gitar finds PRs that merge cleanly but would break code in a different repository. There's no limit on how many repositories, uh, it analyzes, um, at a time, so that's just food for thought should you like to take this home

[40:49](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2449s) and, uh, and play around with it a little bit more. And then lastly, there's Cross-PR Analysis as well, where it can check two in-flight PRs that would, um, resolve, uh, in isolation but would, uh, would break one another, um, in, in prod when, uh, merged together, um, which is a risk that grows as the surface areas of our applications expand courtesy the coding agents that we employ. One more thing, and this is a very new feature, I just wanna touch on

[41:19](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2479s) it briefly, is Gitar's Agentic Security capability, which finds complex and oftentimes easy to miss security vulnerabilities in your agent-generated code. So I wanna note that Agentic Security is powered by our partnership with OpenAI Daybreak, um, giving us, uh, exclusive and powerful cybersecurity capabilities for things like, for example, prompt injection. And I'll just walk you through a couple of those in the dashboard. I hope by now that you've

[41:49](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2509s) signed into Gitar and have been looking around the dashboard. Um, if you want to access your repository directly from Gitar, uh, you need only click on the, uh, settings cog here, and then you should be able to find it. I think it's like November something or another. Yeah, here you can see some of the different runs that I've completed. But getting back to the topic at hand and with respect to those advanced, uh, capabilities, here we have Knowledge. Okay. Actually, I'll

[42:19](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2539s) start with all of the reviews that we've already conducted presented in this analytics dashboard. Okay, all of the critical findings that we have, any important findings, minor, et cetera, et cetera, by project. Now, of course, if you're starting with us today, you'll only have one. Here's the Knowledge feature that I just touched on. You can see all of the sources that it pulls in to better steer and inform its reviews.

[42:45](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2565s) Here's the Cross-Repo Analysis feature. I thought this was pretty neat. Here we have a graph, a visual representation of how repositories work together, fit together, and how potentially a change to one could break the other. Here's our usage, some of the open findings, et cetera, et cetera, et cetera, which you can click into. And then lastly, there's Cross-PR and Agentic Security. In a nutshell, I would encourage y'all to take this with you, run it on your own

[43:15](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2595s) projects, familiarize yourself more with the tool should you like, and, and better explore some of its really, really cool capabilities on your own projects. Um, that is our workshop on Gitar. I hope that you have derived some utility from this session, taken something away. Again, if you weren't able to keep up with any, any portion of this, if you joined late, do just refer to the README in the base repository, and you'll be able to complete any of the steps that you

[43:45](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2625s) maybe didn't today. And, uh, and that's it. Thank you all very much for your time. I have to jet. If you have any questions about Gitar, if you have any questions about Sonar and SonarQube, find us at our, uh, at our booth, uh, downstairs. And, uh, I, I believe the booths are gonna open in just about an hour. So thank you for your time. I appreciate you all.
