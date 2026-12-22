---
title: "The State of AI in Software Development: Data from 400+ Orgs — Justin Reock, DX"
description: DX 的 Justin Reock 整理四百多個組織的交付速度、品質與 AI 使用數據，說明產碼變快後量測與其餘流程要跟上
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/Se8jHLliLXE-state-ai-in-software-development-data
published: 2026-09-30
tags:
  - coding-agent
  - evaluation
---

> [影片](https://www.youtube.com/watch?v=Se8jHLliLXE)，上架日以台灣時間計。場次：AI Engineer World's Fair 2026（2026-06-29 至 2026-07-02）。AI Engineer 官方閱讀頁由 defuddle 轉存，導言與 Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-e5dd269db5d6f4828f96&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Justin Reock walks through DX’s findings on delivery speed, quality and AI use, then shows why faster code generation needs better measurement—and improvements across the rest of the development workflow.

![](https://i.ytimg.com/vi/Se8jHLliLXE/hqdefault.jpg)

## Slide chapters

31 slide and demo groups · Timestamps are approximate.

![Timeline from DORA in 2018 through AI measurement in 2025.](https://assets.ai.engineer/sites/aiecode2025/sha256/ace4113a74b695c8bb7023a19715583d200e9dbd16181d3a73adb3d225159609.webp)

DX platform research timeline 0:41 DX traces a timeline from DORA in 2018 through SPACE, DevEx and DX Core 4 to AI measurement in 2025. Its platform gathers data on developer experience and AI outcomes across organizations.

![Section slide titled Trend #1: Velocity impact.](https://assets.ai.engineer/sites/aiecode2025/sha256/5cd7d5af625e000489c3a4cdbb35ff1d44f74164a320c0a5a45659dc561ad1bb.webp)

Trend #1: Velocity impact 1:24 Reock introduces velocity metrics with a caveat: PR throughput and deployment frequency are proxies for how work flows, not complete measures of value.

![Line chart rises from 78 in Q3 2025 to 114 in Q2 2026.](https://assets.ai.engineer/sites/aiecode2025/sha256/07eb07087956dbe6d5a7fd42325d9d5a3ec1ea968e6963452cbdeb3e5ea5cd49.webp)

Deployment frequency steadily increasing 1:55 Deployment frequency rises from 78 in Q3 2025 to 114 in Q2 2026, with the sharpest increase between Q4 2025 and Q1 2026. This proxy for shipping speed does not capture defects or change failures.

![Grouped bars compare regional trends across four quarters from Q3 2025 to Q2 2026.](https://assets.ai.engineer/sites/aiecode2025/sha256/aca533840e6a161facdf9f503f6ab4841f2fa0bd628ee45d3aa22d88d939a6f7.webp)

Trends vary across NA, EU, and APAC 2:52 Deployment frequency generally rises across regions, but Europe falls in Q2 2026 while North America - SV jumps to the chart’s highest level.

![Box plots show perceived delivery rates across four quarters, with a slightly higher median in Q2 2026.](https://assets.ai.engineer/sites/aiecode2025/sha256/4c41f3cc846fa3f7bb6b11f490b3de157d1465bd9e56a004719a58d81d71fec3.webp)

Perceived rate of delivery flat / slightly up 3:30 Engineers’ perceived delivery rate rose about 4.5% over a year, while the quarterly distributions stayed broadly similar.

![Section slide titled Trend #2: Quality and delivery impact.](https://assets.ai.engineer/sites/aiecode2025/sha256/2c5ef29176e70e2e5fc617451cb39211708478d2e141bd0d7768ba740aa97533.webp)

Trend #2: Quality and delivery impact 4:35 The talk shifts from velocity metrics to software quality and delivery, starting with the DORA change failure rate.

![Chart shows positive and negative change failure rate impacts across 61 companies.](https://assets.ai.engineer/sites/aiecode2025/sha256/ad202966c095d0f26ba91b4f6d9ff6a0af732883e2bb40fb6cd444c1843ff71e.webp)

Volatility in change failure rate 4:53 Across 61 companies, change failure rate differences between AI users and non-AI users fell on both sides of zero. Reock cautions that release pipelines and testing also affect the pattern.

![Code maintainability rises 3.8%, while change confidence falls 6.1%.](https://assets.ai.engineer/sites/aiecode2025/sha256/ca3c396c8de63480b0b8e96dd85801c42dbae5681b037d675b0f8d7a8217a05d.webp)

Code maintainability and change confidence 5:57 In a study of about 200,000 engineers, perceived code maintainability rose 3.8% while change confidence fell 6.1%. The speaker says these metrics usually move together.

![Median PR size increases from 44 lines in Q3 2025 to 72 lines in Q2 2026.](https://assets.ai.engineer/sites/aiecode2025/sha256/fe2499b351d7d6db60e088d497df631670f64beb8d6dd6bba2290dfc3d220998.webp)

PR size is increasing 6:55 Across a sample of 400+ companies, median PR size rose from 44 to 72 lines between Q3 2025 and Q2 2026. Reock suggests slow builds may encourage developers to bundle AI-generated changes into fewer PRs.

![A bar chart shows incremental delivery decreasing by approximately 10%.](https://assets.ai.engineer/sites/aiecode2025/sha256/e92f90ddcdcc6afce88691e7745277bfb915bc8389dd989f7e97ecaf52b664b1.webp)

Diminished incremental delivery 8:10 Developer sentiment about working on small incremental changes fell 10% over the past year, alongside growing PR sizes. Reock says small changes are easier to review and roll back.

![Section title: Trend 3, demographic differences.](https://assets.ai.engineer/sites/aiecode2025/sha256/d518cea139f8f7b557e16a77d32108987eaefa9d459c06736a7c0a1cfbe6b8ec.webp)

Trend 3: Demographic differences 8:41 Reock turns to how AI’s impact varies across developer demographics, including junior developers.

![Stacked bars compare AI usage levels across junior, mid-level, senior, and staff-plus engineers.](https://assets.ai.engineer/sites/aiecode2025/sha256/26173059eb2090dee008d512978fbfdb3f23895d30004b90b20b3868591f9002.webp)

Junior engineers use AI the most 8:48 In a sample from 400+ companies, heavy AI use declines with seniority. Junior engineers have the largest heavy-use share; staff+ engineers have the smallest and a larger light-use share.

![Grouped bars compare weekly AI time savings by usage level across four engineering seniority levels.](https://assets.ai.engineer/sites/aiecode2025/sha256/cfb0d9f6b7ffe864208377a76b2e7e1a0fab511b1d440a7fb09c38f1e66955d4.webp)

Staff+ and junior engineers save the most time 9:51 Across 400+ companies, heavy AI users report more weekly time savings than moderate or light users at every seniority level. Junior and Staff+ engineers show similar savings within each usage level.

![Grouped bars compare median weekly AI time savings by usage frequency and engineering organization size.](https://assets.ai.engineer/sites/aiecode2025/sha256/50d1b6c28b9ad83d634c9895a5b9ab8fcf3210917677f1d85a4703f98ea655f3.webp)

Smaller companies lead in AI time savings 10:18 Across 400+ companies, median weekly AI time savings decline as engineering organizations grow. Daily users report the most savings at every organization size, followed by weekly and monthly users.

![A rhetorical executive leadership quote asks where the tenfold productivity gain is after spending $10 million on tokens.](https://assets.ai.engineer/sites/aiecode2025/sha256/d902a050a6423702b396df45b0bd0dccc035a7f8ed5aa2bad2b3c095ca0147d1.webp)

The executive question about AI productivity 11:02 Reock frames the executive question: after $10M in token spending, where is the 10x productivity? Measuring developer productivity was already difficult; AI adds complications.

![A two-tier diagram says AI metrics measure what is happening and core metrics measure whether it is working.](https://assets.ai.engineer/sites/aiecode2025/sha256/5858d5962fb536e6fe930f4cbe986d0c7f5a92fed906b4baff31cd25c74f16c6.webp)

Foundational DevEx and DevProd metrics still matter the most 11:13 AI metrics show who is using what. Compare those cohorts against core developer experience and productivity metrics to see what AI is doing to quality, speed, and organizational value.

![A table lists utilization, impact and cost measures for AI, including measures for autonomous agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/97a8802cd3ae8b9881a35b84e5b3e589050327755a3b4efea278470bb4235568.webp)

AI Measurement Framework 11:54 The framework connects AI utilization to its impact on developer productivity and its cost. It also identifies measures for autonomous agents, including assigned tasks and human-equivalent hours.

![Four before-and-after charts compare PR cycle time, PR size, review comment density and review pushback for contributors moving from light to heavy AI adoption.](https://assets.ai.engineer/sites/aiecode2025/sha256/7b5be4ac4f01e3effecd594c022bafa54963871cda28b96ece225e11bb1e70a8.webp)

Correlating DevEx data 13:02 As contributors moved from light to heavy adoption, PR cycle time, PR size, and review comment density increased, while review pushback fell slightly. The charts illustrate how to compare adoption with productivity metrics.

![AI readiness checks and five platform characteristics, followed by the observation that these are also good developer experience.](https://assets.ai.engineer/sites/aiecode2025/sha256/c0234d0aab54d2ebe740b5520b72931ed973a9e76a2263182f2bfccefe366477.webp)

Gauging AI Readiness 14:05 Reock argues that familiar DevEx investments—from clear documentation to stable tests—also make a platform ready for AI agents.

![AI effectiveness dashboard with overall, adoption, velocity and quality scores and three agent friction areas.](https://assets.ai.engineer/sites/aiecode2025/sha256/f9415c98226a09849f23063238777b09cc830f8ae1bcbe1378cef723f212a6b0.webp)

AI Effectiveness 14:17 The dashboard combines effectiveness scores with agent-reported friction. Over the last 3 months, output drifting from the original goal is the largest listed friction area, at 41.1K sessions.

![A donut chart summarizes 87.6K analyzed sessions beside a list of agent work types and session counts.](https://assets.ai.engineer/sites/aiecode2025/sha256/ca64fe93729ad2b39f3b1ce3b9164fde3f9e49efeb40840787278959efde9b3a.webp)

Agent Work Types 14:40 Across 87.6K analyzed sessions, test updates lead at 29.8K sessions; refactors and dependency or config updates each have 27.1K. Reock wants to compare use cases for efficient token spend.

![Section title: Trend #5: Integration across the SDLC/PDLC.](https://assets.ai.engineer/sites/aiecode2025/sha256/3d1328aaebc4205244e2a5085525ae784d35029c15e708137bb0970836b29d37.webp)

Trend #5: Integration across the SDLC/PDLC 14:55 Reock argues for integration across the SDLC and PDLC: even hypothetical instant, 100% accurate code generation would address only an estimated 14–16% of the overall value stream.

![Study of more than 400 companies reports weighted PR throughput increases of 7.76% median and 13.1% average.](https://assets.ai.engineer/sites/aiecode2025/sha256/4e1ebae3594d7a4cc150e0f91a4354eeba4a203d92b70a7462af31230d0e4397.webp)

Productivity Gains More Modest Than Expected 15:15 In a longitudinal study of 400+ companies from November 2024 to February 2026, weighted PR throughput rose 7.76% at the median and 13.1% on average. Reock says even top performers were in the 70% range.

![Bar chart comparing AI time savings with meeting-heavy days, interruptions, and other developer workflow costs.](https://assets.ai.engineer/sites/aiecode2025/sha256/9c3217515b2ab6425de1b83da9dca5eeeadb41073119c0ce2eba2710054d619f.webp)

Non-AI factors still outweigh AI benefits 15:43 In a sample of 400+ companies, meeting-heavy days and interruption frequency each exceed AI time savings on the chart. Reock argues that these sources of friction can leave the real bottleneck untouched.

![Section slide quoting Eli Goldratt on saving time away from the bottleneck.](https://assets.ai.engineer/sites/aiecode2025/sha256/1e80c7586094b087f1329f18ee5221066c4acac93634373af14328160ca39e5c.webp)

SDLC Agent use cases 16:07 Reock frames agent use cases around finding and fixing bottlenecks: AI time savings can be eclipsed by meetings, interruptions and development friction.

![Case study describing an AI agent that generates specifications from legacy code and a claimed annual saving of over 280,000 developer hours.](https://assets.ai.engineer/sites/aiecode2025/sha256/04b2ccb4a31ddbec522080a882e8437da677ffbb4448d4b5c8f5a814c6ca01f8.webp)

Morgan Stanley - Legacy Code Refactoring 16:22 DevGen.AI reads legacy code and generates developer specifications, removing a reverse-engineering step. The slide claims this saves Morgan Stanley over 280,000 developer hours annually.

![Case study describing agents for stand-ups, onboarding, and team communications, with claimed reductions in meetings and onboarding time.](https://assets.ai.engineer/sites/aiecode2025/sha256/3e47066517a498d090379931c4871ec9175f36f80ab1e21ec8b2cc0ce20da7d0.webp)

Zapier - Administrative Automation 16:45 Zapier’s agents handle stand-ups and onboarding tasks. The speaker says agent summaries helped cut stand-ups from five times a week to two, while new engineers become productive in about two weeks.

![Case study describing an AI agent that comments on pull requests and reportedly completes roughly 3,000 code reviews per week.](https://assets.ai.engineer/sites/aiecode2025/sha256/d7ef9fb4dfaab2e43dba85f5bba7eb2110395ccc61fab86f91208f33fa155fcf.webp)

Faire - Automated Code Review 17:40 Faire’s AI agent, Fairey, performs roughly 3,000 code reviews a week. It leaves its initial checks in GitHub pull request comments so human reviewers can see what it already covered and spend more time on architectural issues.

![Slide describing Spotify’s incident-management agent, its remediation suggestions and reported impact.](https://assets.ai.engineer/sites/aiecode2025/sha256/d5175fa9964fc1d7ba24ed78cc31eca3f4af5869239a2d845151c1f6f440c0c3.webp)

Spotify - Incident Management 18:03 Spotify’s agent monitors logs, correlates alerts and posts suggested fixes from runbooks directly into SRE communication channels. Reock reports that the platform handles 90% of Spotify’s incidents, reducing the time it takes to resolve them.

![DX Q1 impact report cover beside a QR code.](https://assets.ai.engineer/sites/aiecode2025/sha256/6b8ffe7579187218c6ef53cedeb794c4f83f5bb012691ae62b52284b15144e64.webp)

AI-assisted engineering: Q1 impact report 18:36 Reock points readers to DX’s Q1 report for more of the data behind the talk. A QR code appears beside the report cover. He says DX expects to publish the Q2 report in mid-to-late July.

![AI Engineer World's Fair logo in white on a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/6e9138e5be8577fddf28c7e01b0e8bcf375bf4bf8fdf7e8575acaab344c0a55b.webp)

AI Engineer World's Fair 19:01 The AI Engineer World’s Fair closing card displays the event website after Reock thanks the audience.

At a glance

### Ideas worth remembering

- Deployment frequency and PR throughput describe work moving through the system. Read them alongside failure rates, review burden and business value.
- Fast generation beside slow builds can encourage larger PRs. Improving validation helps preserve small, understandable changes.
- AI utilization is not the same as efficiency: senior engineers report similar time savings to juniors while spending fewer tokens.
- To investigate why some tasks consume more tokens, compare token use by task with agent reports of problems with human guidance, context or feedback.
- Using agent summaries for routine status updates helped Zapier reduce stand-ups from five a week to two.

01 [0:12 ↗](https://www.youtube.com/watch?v=Se8jHLliLXE&t=12s)

### More deployments do not yet tell us how much value improved

Deployment frequency is rising in DX’s data, but that is only the opening question. Justin Reock, DX’s deputy CTO, presents research on AI’s relationship to developer experience and productivity, drawing on a study covering about 200,000 engineers. The useful tension is already visible: organizations are shipping more often, while engineers’ perceived rate of delivery has increased by only about 4.5% over a year.

DX gathers organizational data through a platform whose research lineage includes DORA metrics, the SPACE framework and the DevEx framework. Here, deployment frequency and pull-request throughput serve as proxies for how work moves. They help answer whether more changes reach production; they do not directly measure the value those changes create.

The deployment trend is steadily upward, with some tapering. North America continues to rise, while Europe pulls back in the most recent quarter discussed. Reock offers differences in working practices, spending and regulation as possible explanations for regional variation. Even where frequency improves, it leaves separate questions unanswered: how many changes fail, how many defects appear and how often teams revert a release.

![Selected presentation frame from The State of AI in Software Development: Data from 400+ Orgs — Justin Reock, DX at 131 seconds](https://ai.engineer/api/talk-essay-media/ab8682209ce206780bfa6f129a0b7c8b731ccd5c16429f34ae13694c4d3ffbce)

Chart titled “Deployment frequency steadily increasing.”

Perceived speed deserves its own measurement. Reock contrasts DX’s modest increase with a small METR study that, in his account, involved 16 engineers: productivity fell by about 19% while perceived productivity rose by about 20%. He disputes that study’s methodology and describes a subsequent reconsideration of its signals. The comparison illustrates the question to ask rather than settling it: do engineers feel faster, and does observed work actually move faster? Those are different measurements.

[0:12](https://www.youtube.com/watch?v=Se8jHLliLXE&t=12s) [2:12](https://www.youtube.com/watch?v=Se8jHLliLXE&t=132s)

02 [4:42 ↗](https://www.youtube.com/watch?v=Se8jHLliLXE&t=282s)

### Quality becomes more volatile as maintainability and confidence diverge

Change failure rate adds the missing quality dimension. In the company-level comparison Reock describes, some organizations improve and others worsen substantially. An increase of two percentage points is large against the approximately 4% industry benchmark he cites: moving from 4% to 6% would mean a 50% relative increase in the failure rate. That arithmetic concerns failed changes; it should not be read as a direct count of additional defects.

Release pipelines and automated tests already produce differences between organizations without AI. Reock’s interpretation is that AI increases the amplitude of those differences. The observations do not isolate AI as the sole cause, so the practical response is to measure the organization’s own failure trend alongside its release and testing conditions, rather than assume a universal quality effect.

Two developer-reported measures expose another split. Perceived code maintainability rises by almost 4%, while change confidence falls by 6%. These usually move together: modular, understandable code tends to make developers more comfortable changing it. Here, assistants can make code easier to understand and modify while leaving developers less certain that the resulting change is safe to ship.

![Selected presentation frame from The State of AI in Software Development: Data from 400+ Orgs — Justin Reock, DX at 393 seconds](https://ai.engineer/api/talk-essay-media/f14d2be8b180f230e76b7c1097275285353caa4f6ba2e18187b43cb1c9e2e48f)

Chart titled “Code maintainability and change confidence in tension.”

[4:42](https://www.youtube.com/watch?v=Se8jHLliLXE&t=282s) [5:12](https://www.youtube.com/watch?v=Se8jHLliLXE&t=312s)

03 [6:42 ↗](https://www.youtube.com/watch?v=Se8jHLliLXE&t=402s)

### Instant functions meet a 45-minute build pipeline

Average pull-request size grows from around 44 lines to 72 over roughly a year. Reock connects that growth to falling change confidence and makes PR size a metric to watch closely. His complaint carries the perspective of someone who has written code professionally since the late 1990s: implementing a use case with fewer lines used to be a mark of skill. Generating more code cheaply changes the incentive, but the review burden remains.

![Selected presentation frame from The State of AI in Software Development: Data from 400+ Orgs — Justin Reock, DX at 459 seconds](https://ai.engineer/api/talk-essay-media/471db4fb52d2924827eac844f820bd4a8f51bbcc1fbd6d811942d1bd2ff1f18d)

Chart titled “PR size is increasing...” with four bars rising from left to right.

The clearest mechanism is his hypothetical build pipeline. An assistant generates four functions almost instantly, but a build takes 45 minutes or an hour. The developer could submit four separate PRs and face the build delay for each, or bundle the functions into one PR. Fast generation beside slow validation encourages the second choice. The observable change is a larger unit of work arriving for review, even though the original speedup happened during coding.

What changes when generation becomes fast but validation stays slow? The diagram follows the same four-function example. It shows how the unchanged build delay can encourage batching; it does not imply that every pipeline runs builds serially or that every developer makes this choice.

The cost travels downstream. More lines mean more material to review and more opportunities for bugs or vulnerabilities. Larger changes also make it harder to understand what changed and to roll it back. DX’s reported sentiment about being able to work in small, incremental changes falls by 10%. The pipeline example explains why improving generation alone can work against the small-batch delivery practice that makes releases manageable.

### Fast generation can encourage larger delivery batches

**Four functions generated quickly** AI removes much of the wait involved in producing the code.

**Build still takes 45–60 minutes** Validation remains slow relative to generation.

**Four separate PRs** Delivery choices — The developer anticipates a build wait for each small change.

**One bundled PR** Delivery choices — All four functions enter a larger change.

**More code to review and roll back** The larger batch carries additional review work and makes incremental delivery harder.

In Reock’s example, four quickly generated functions meet a 45–60-minute build. Bundling avoids repeated waits in the developer’s decision, while increasing the amount of code in one review.

Read the diagram as text
- **Four functions generated quickly.** AI removes much of the wait involved in producing the code.
- **Build still takes 45–60 minutes.** Validation remains slow relative to generation.
- **Four separate PRs.** Delivery choices — The developer anticipates a build wait for each small change.
- **One bundled PR.** Delivery choices — All four functions enter a larger change.
- **More code to review and roll back.** The larger batch carries additional review work and makes incremental delivery harder.
- Four functions generated quickly → Four separate PRs: Keep each function separate.
- Four functions generated quickly → One bundled PR: Bundle the generated work.
- Build still takes 45–60 minutes → Four separate PRs: Repeated waits discourage this choice.
- Build still takes 45–60 minutes → One bundled PR: Encourages batching.
- One bundled PR → More code to review and roll back: Larger unit of change.

[6:42](https://www.youtube.com/watch?v=Se8jHLliLXE&t=402s) [7:11](https://www.youtube.com/watch?v=Se8jHLliLXE&t=431s)

04 [8:42 ↗](https://www.youtube.com/watch?v=Se8jHLliLXE&t=522s)

### The heaviest AI users do not necessarily save the most time

Junior engineers use AI the most in DX’s findings. Reock’s explanation is that newer entrants have less to unlearn and may already have used these tools during school. Usage, however, does not map directly onto the amount of time saved. Staff-plus and other senior engineers save about the same amount of time while using fewer tokens.

The comparison becomes useful at the level of a shared use case. Junior developers spend more tokens on the same kind of task, while senior engineers can more readily identify hallucinations and understand the architecture around a proposed change. Experience can therefore improve how efficiently someone directs and checks the tool. Counting interactions alone would miss that difference.

Smaller companies also lead in reported time savings. Reock attributes this to simpler release pipelines and less organizational complexity. That explanation connects back to the build example: the same coding capability has more room to affect delivery when fewer delays surround it.

[8:42](https://www.youtube.com/watch?v=Se8jHLliLXE&t=522s) [9:12](https://www.youtube.com/watch?v=Se8jHLliLXE&t=552s)

05 [10:41 ↗](https://www.youtube.com/watch?v=Se8jHLliLXE&t=641s)

### Measure utilization, impact and cost together

Measuring developer productivity was difficult before AI. Adding token spending and tool telemetry does not resolve that problem by itself. DX’s AI Measurement Framework keeps existing developer-experience and productivity measures, then asks how AI use relates to them. Tool data identifies who uses what and where; delivery and quality measures help determine whether that use improves work.

The framework separates three questions:

- **Utilization:** Who uses the tools, how often and for which use cases? Daily and weekly active users describe adoption.
- **Impact:** Which outcomes should improve as use increases? Compare speed, quality and business value rather than treating adoption as the outcome.
- **Cost:** What does that use cost? Token spending belongs beside the benefits it is supposed to produce.

![Selected presentation frame from The State of AI in Software Development: Data from 400+ Orgs — Justin Reock, DX at 754 seconds](https://ai.engineer/api/talk-essay-media/763ca5262886ae527f84c8957b3a828b90d2de02bf07a9cb5ea47e2956130ce1)

Table slide titled “AI Measurement Framework,” organized under Utilization, Impact and Cost.

Organizations often begin with utilization because it is the first thing they can observe. The next step is to connect it to impact. Reock proposes separating users into cohorts and comparing PR cycle time, PR size and pushback during review. A cohort might move work faster while producing larger PRs or attracting more review corrections. Keeping those measures together makes the tradeoff visible; cohort comparisons establish associations rather than automatically proving that AI caused the difference.

[10:41](https://www.youtube.com/watch?v=Se8jHLliLXE&t=641s) [11:11](https://www.youtube.com/watch?v=Se8jHLliLXE&t=671s)

06 [13:11 ↗](https://www.youtube.com/watch?v=Se8jHLliLXE&t=791s)

### Good developer experience becomes good agent experience

AI readiness shifts attention from the model to the environment it must work in. Reock compresses the progression into assistants first, agents next, and then the realization that infrastructure was not ready. If an agent struggles to find accurate context or obtain dependable test feedback, token spending becomes a poor substitute for fixing the platform.

The readiness criteria are familiar developer-experience investments:

- **Understandable context:** Clear, accurate, well-structured documentation and data structures with straightforward relationships.
- **Manageable code:** Modular code that is practical to understand and change.
- **Dependable feedback:** Reliable local CI and non-flaky test suites.

![Selected presentation frame from The State of AI in Software Development: Data from 400+ Orgs — Justin Reock, DX at 820 seconds](https://ai.engineer/api/talk-essay-media/363cd3384d11f467020255d9d5eaedc353e16509e3dfdc766b33521fe10b22a5)

Slide titled “Gauging AI Readiness...” with a checklist beside the listed readiness criteria.

These conditions help both people and agents. Reock’s wry observation is that AI may finally motivate investments teams should have made over the preceding decades. The earlier pipeline problem fits here: faster generation does not remove the need for a development environment that can validate small changes efficiently.

Agent experience adds another source of feedback. DX asks agents about problems with human steering, the context supplied and the feedback cycles they went through. Breaking those reports down by use case helps identify where collaboration consumes tokens and where it produces useful results. These are qualitative reports from the agents, so their role is to help diagnose friction alongside measured cost and outcomes.

[13:11](https://www.youtube.com/watch?v=Se8jHLliLXE&t=791s) [13:41](https://www.youtube.com/watch?v=Se8jHLliLXE&t=821s)

07 [14:40 ↗](https://www.youtube.com/watch?v=Se8jHLliLXE&t=880s)

### Code generation addresses only part of the value stream

The fifth trend widens the scope to the software and product development lifecycles. Reock estimates that even perfectly accurate, instant code generation would address only about 14–16% of the overall value stream. That is his framing of the opportunity, not a claim that current models produce perfect code. Requirements, coordination, review, release and operational work still surround generation.

The reported throughput results are much smaller than the familiar productivity multiples. In the study interval Reock describes as beginning in November 2024 and ending in February, median PR-throughput growth is 7.7%, with a 13% average. Even the top performers are in the 70% range. None reaches 2×. These are changes in a velocity proxy, not equivalent increases in business value.

![Selected presentation frame from The State of AI in Software Development: Data from 400+ Orgs — Justin Reock, DX at 918 seconds](https://ai.engineer/api/talk-essay-media/a91dfda4df0430e84bd40b9227e74ae4c6e4260edef3571975e8ef31536e682a)

Slide titled “Productivity gains more modest than expected,” with Median 7.76% and Average 13.1% callouts.

Meetings, context switching, interruptions and development-environment friction can consume the time that AI saves. The four-function example makes the constraint concrete: code arrives immediately, yet validation still determines how the developer packages and delivers it. Reock invokes Eli Goldratt’s theory of constraints to make the operational point: improving a step that does not limit the flow may leave overall throughput unchanged. Find the limiting step before assuming that faster coding will fix delivery.

[14:40](https://www.youtube.com/watch?v=Se8jHLliLXE&t=880s) [15:10](https://www.youtube.com/watch?v=Se8jHLliLXE&t=910s)

08 [16:10 ↗](https://www.youtube.com/watch?v=Se8jHLliLXE&t=970s)

### Agents remove discovery and coordination work across the lifecycle

Morgan Stanley’s example targets the work before implementation. An agent interprets legacy code, including COBOL and Perl, and creates product requirements documents for engineers. That handoff removes a reverse-engineering step: engineers receive a description of the existing behavior instead of having to reconstruct it all themselves. Reock reports approximately 300,000 hours saved per year at Morgan Stanley.

Zapier applies an ecosystem of agents to administrative work and coordination. Agent summaries help reduce stand-ups from five times a week to two. Engineers onboard in about two weeks, compared with DX’s cited industry benchmark of usually more than a month. These interventions attack time around coding—the same time that can otherwise swallow generation savings.

Reock reports about 15% more value creation per engineer at Zapier and says the company is hiring more than at any previous point in its history. His preferred interpretation is increased capacity: if each engineer produces more value, adding engineers can improve the company’s competitive position. He calls it a “throughput story.” The examples’ savings and value figures are reported organizational outcomes; the recording does not define a shared evaluation method that would make them directly comparable.

A further review example handles about 3,000 code reviews a week, triggered by pull requests. The agent checks superficial issues and leaves its findings in PR comments. Human reviewers still perform the substantive review, but they can see what the agent already examined. Keeping the output in the existing record makes the handoff inspectable and can reduce repeated work.

Spotify’s SRE agent targets discovery during an incident. It gathers remediation steps from runbooks, combines them with incident information and context, and posts the assembled material into SRE communication channels. The immediate change is that the responder starts with relevant context instead of spending several minutes finding it. The mechanism described is preparation for human incident response, with no claim here of autonomous remediation.

These closing examples give the bottleneck argument practical shape: interpret legacy behavior before implementation, reduce coordination overhead, make review findings reusable and assemble incident context before a responder needs it. Reock closes by pointing listeners to DX’s quarterly research reports. The work to carry forward is the same measurement loop: identify where time goes, apply AI to that use case, and check whether quality, cost and delivered value improve together.

### Resources

#### Related talks

- [Beating RL With Reflection: GEPA and Optimize Anything](https://ai.engineer/talks/OA-Mc60Rboo-beating-rl-reflection-gepa-optimize-anything)
	Explains how execution traces, tool errors and repository knowledge can guide agent improvement—a technical companion to Reock’s discussion of agent feedback and effective token spending.

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=Se8jHLliLXE&t=12s) Uh, I'm Justin Reock. I'm the deputy CTO at DX. I get to do a lot of our research around, uh, developer experience and its relation to developer productivity. And certainly, over the last year, a lot of that research has focused on AI's impact on the developer experience and basic aspects of productivity, uh, within an organization. Uh, so we produce these quarterly reports, uh, our, our State of AI and AI Impact reports, which looks at really a lot of raw data that we're able to get from our platform. Our

[0:42](https://www.youtube.com/watch?v=Se8jHLliLXE&t=42s) platform is a research-backed platform, uh, built from the same folks who worked on DORA metrics and the SPACE framework and the DevEx framework. Uh, and really, at the end of the day, it's a data gathering platform that can look at a lot of different trends across an organization with, you know, how are we focusing on developer experience? Are we seeing outcomes and improvements with developer experience? And certainly, are we seeing outcomes with the way that we're using AI in our workflows? This session is gonna be a little bit different than the three forty-five

[1:12](https://www.youtube.com/watch?v=Se8jHLliLXE&t=72s) session, I think, that's up in the leadership room later today, which just looks at the raw data from our newest report. It's a little bit of a preview. This is looking at more, like, organizational trends and how our workflow's changing and, and things like that based on the data that we're seeing. Uh, so first things first, let's kinda look at what we're seeing in terms of the velocity impact. Now, if anybody's familiar with looking at various velocity metrics like PR throughput and deployment frequency, like, hopefully you understand the caveat that these metrics are not perfect. They are proxy metrics for understanding the way

[1:42](https://www.youtube.com/watch?v=Se8jHLliLXE&t=102s) that work flows through an organization. They're not fully representative of the value generation. We're gonna look at some metrics that are closer to that as well. But let's just try to understand what this technology is doing in terms of just the raw velocity metrics in the organization. So here's our DORA metric for deployment frequency. Who's familiar with DORA metrics? All right, most of you. Great. Um, so this is one of the, you know, four key metrics that tries to understand directionally, you know, the speed of shipping work within an environment,

[2:12](https://www.youtube.com/watch?v=Se8jHLliLXE&t=132s) and we're seeing it steadily increase. Um, it's tapering off a little bit. I think there's reasons for that. Uh, some of the surge that we saw early on was due to people shipping, you know, PRs more frequently and, and things like that. Um, so we're seeing increases in this. This is one small part of the SDLC PDLC, right? This is, like, the creation, uh, of the PR to actually trying to deploy this into production. It doesn't tell us about revert rates. It doesn't tell us about defect ratios.

[2:42](https://www.youtube.com/watch?v=Se8jHLliLXE&t=162s) It doesn't tell us about change failure rate. It just tells us about how much stuff are we now kind of pushing out into production. But, you know, the data is showing us that this number is steadily increasing, okay? Um, the trends vary a little bit across regions. Um, we are seeing North America just sort of like trending up. We've seen Europe actually pull back a little bit just in the last quarter. Um, I think, you know, there's, there's a number of reasons for that. I mean, obviously the way work is done in these regions are differently. The way that we can

[3:12](https://www.youtube.com/watch?v=Se8jHLliLXE&t=192s) spend money on this technology and think about token spend is different. The regulation is different. Um, but if we just look at the through line in general, you know, we still see improvements, uh, in, in this one metric of deploy frequency even across various regions. We do just see some variance in those regions. Here's one that's kind of interesting though. Uh, the perceived rate of delivery. How much faster do engineers feel in terms of what they're delivering?

[3:42](https://www.youtube.com/watch?v=Se8jHLliLXE&t=222s) It's gone up a little bit. This number shows an increase of about four and a half-ish percent. Um, but given that that's a full year and given all the investment and cost of new spend on AI, it's interesting that this perceived rate has not stayed-- ha-has not kind of crept up a little bit more, especially when you look at some studies like obviously infamous flawed METR study, if you're familiar with that study. Uh, back in February, they actually released a follow-up to that study saying that some of the signals they gathered were sort of

[4:12](https://www.youtube.com/watch?v=Se8jHLliLXE&t=252s) imperfect and they needed to rethink some of that. But what was interesting was that in these sixteen engineers that were part of that study, small study, flawed study, uh, the productivity went down by about nineteen percent, but the perception went up by about twenty percent. So there was like a forty percent spread in perception of productivity versus actual productivity. But here, when we look at this on more of an aggregate, things interestingly stay, uh, sort of flat. All right, what about impact on quality and, and delivery, right? So those are just kind of our speed, our

[4:42](https://www.youtube.com/watch?v=Se8jHLliLXE&t=282s) velocity metrics, but what is this actually doing to our software quality? Um, the first metric we'll look at here is the DORA change failure rate metric, and, uh, let me prepare you, most of you are sitting down. It's very volatile, the impact that we've seen on quality over this period of time. Each line on this graph represents a single company that was part of this particular part of the study, and that line shows whether you've moved up in terms of your change failure rate or moved down in terms of your change failure rate. Y-you wanna go

[5:12](https://www.youtube.com/watch?v=Se8jHLliLXE&t=312s) down. Y-you wanna be on the bottom side of this graph. Uh, but what's interesting is if you look at some of these top lines, you see people increasing as much as two percent, which doesn't sound like much until you realize that the industry benchmark is about four percent. So that means shipping potentially fifty percent more defects than we were shipping before. So you really just wanna understand what side of this graph you're on. You wanna start measuring this stuff, right? Um, this pattern exists without AI, by the way. This has a lot to do... It's not purely causal with AI. A lot of this has to do with, like, your

[5:42](https://www.youtube.com/watch?v=Se8jHLliLXE&t=342s) release pipeline, your automated testing, everything that's surrounding the way that you're releasing the code. The pattern remains the same. The amplitude has changed as a result of AI. We always see this type of shift in volatility, but not usually to these extremes, and that's the AI effect that we're seeing right there. Here's a really interesting one. These are two qualitative quan-- uh, uh, quality metrics, uh, that normally are sort of in sync with one another. Code maintainability, how, uh, how maintainable do developers perceive the code to be in terms

[6:12](https://www.youtube.com/watch?v=Se8jHLliLXE&t=372s) of making changes to it. That number has gone up. Almost 4%, according to our data. By the way, we're looking at about 200,000 engineers in this study to gather this data. The, uh, co- the change confidence though, which traditionally we've seen closely associated with code maintainability. Hey, this code's maintainable, it's modular, it's easy to modify. I feel good about the changes that I'm pushing into production. Nope. Our change confidence number has gone down 6%. This is really an interesting tension because it

[6:42](https://www.youtube.com/watch?v=Se8jHLliLXE&t=402s) means like, okay, agents and assistants are making it easier for me to understand and modify the code that's in front of me, but I trust the outputs less. I'm more afraid now of breaking things than I was a year ago. So it's an interesting psychological effect that we see here. And a lot of this is because PR size is measurably increasing. This is gonna be one of the most important metrics that we look at this year. Hasn't quite doubled, but look at that trajectory, right? This is over the same period of study about a year, and we've seen PRs go from, uh,

[7:11](https://www.youtube.com/watch?v=Se8jHLliLXE&t=431s) around 44 lines on average per PR up to 72. Now, there's num- there's a number of reasons for this. It's not just, you know, the likelihood that the way that these models work is that they're be tr- being trained to output relatively mediocre code. I've been writing code professionally since the late '90s. I remember when it was a great mark of a developer to be able to implement the same use case with as little code as possible. Now it's like, well, no, let's get the thing out and, you know, the code that's being generated is gonna be essentially mediocre because it's law of averages. But on top of that

[7:41](https://www.youtube.com/watch?v=Se8jHLliLXE&t=461s) too, think about if you've got a build pipeline that takes 45 minutes or an hour to complete, and now I've got AI generating functions for me instantly. Am I gonna push four different PRs with four different functions and wait 45 minutes or an hour or whatever that is per build, or I'm just gonna cram all that code into a single PR, right? So there's multiple reasons for this, but it really bears mentioning that, like, every extra line of code is a potential bug, a potential vulnerability. It's more to review. It makes the code less portable. So we need to pay attention to this metric as

[8:11](https://www.youtube.com/watch?v=Se8jHLliLXE&t=491s) well. 'Cause we are also seeing this associated with perception of incremental delivery. I get to work on small incremental changes, and this is actually one of the lowest qualitative developer experience drivers that we've seen impacted over the last year. This number and this sentiment has gone down 10%. And incremental delivery is awful. Uh, is, is as we've learned, also very important for, uh, for the way that we try to deliver in a way that's easy to roll back, uh, and where we can understand and review the changes that are being pushed through.

[8:42](https://www.youtube.com/watch?v=Se8jHLliLXE&t=522s) Okay. Uh, what about demographic differences? Uh, what is different about AI impacts across like, you know, junior devs and stuff like that? Junior engineers are using AI the most. This really should surprise nobody. Anytime we have sort of a new leap, again, writing code professionally since the late '90s, I'm a bit of an OG, I'm on this journey too. But there's less to unlearn when you're coming into the industry, right? In many, many cases, you've already been working with this kind of stuff, like right outta school, and

[9:12](https://www.youtube.com/watch?v=Se8jHLliLXE&t=552s) so you're more likely to implement it, uh, when you actually start working. Now, we've seen some other trends there too. Uh, we have interesting ways of looking per use case at efficiency, uh, which I'll get into in the second talk later today. Um, one of those is looking at agent experience. Like literally we're, we're asking agents about their experience working with humans. We're trying to figure out what use cases, uh, are they working on and how many tokens did they spend. And definitely we also see a trend where the more junior

[9:41](https://www.youtube.com/watch?v=Se8jHLliLXE&t=581s) developers for the same use case will spend more tokens than a more senior developer on the same use case, and that's just a learning curve, right? Again, that should surprise nobody. But in terms of who's using it the most, we do see gen- uh, juniors using it the most. However, despite that additional use, we see staff plus some more senior engineers saving about the same amount of time, right? And, and, and burning less tokens. I, I wanna make sure that that's kinda clear too. So in terms of like raw time savings and the aggregate output of this, it's pretty flat between junior engineers who are using the tech more and

[10:11](https://www.youtube.com/watch?v=Se8jHLliLXE&t=611s) staff engineers who have an easier time spotting hallucinations, understanding the architecture around the changes they're making and things like that. Smaller companies lead in time savings. Sure. You know, the release pipelines are gonna be less complicated. You know, there's less overall complexity in the organization, uh, that's going to, uh, lead to more time savings for a company that already has less friction and has a little bit more agility to it than a, a larger company. What about measurement? How should we

[10:41](https://www.youtube.com/watch?v=Se8jHLliLXE&t=641s) even, even be thinking about measuring this stuff? I mean, it bears mentioning that, that measuring developer productivity and measuring developer experience was a challenge before AI, and we, we never completed that conversation before kind of throwing accelerant on this, right? So this is still a difficult thing, and I'd argue even more difficult to do now because it's confounded by several different aspects of, of AI. But we're all gonna have to answer this question this year, right? Spent 10 million or way more, if you come to my talk later today  on

[11:11](https://www.youtube.com/watch?v=Se8jHLliLXE&t=671s) tokens, uh, where's our 10X productivity? When we're thinking about this stuff, it, it's important to bear in mind that we don't throw away what we're measuring, right? Our, our foundational developer experience and developer productivity metrics are still what matter the most, right? We wanna understand how AI is impacting these trusted metrics that we've already been looking at. Like, we wanna maybe look at cohorts of users. We maybe wanna take data from the API telemetry and things that come out of the tools and use that to

[11:41](https://www.youtube.com/watch?v=Se8jHLliLXE&t=701s) understand who's using what and where. But we would only wanna use those cohorts and look at them comparatively across our foundational metrics. What is this actually doing to quality? What is this actually doing to speed? What is this doing to impact to the organization and value generation? And so this is where our AI measurement framework comes from. I won't spend too much time on this. We have a big white paper available. Uh, my colleague Anton, who's standing in the back of the room in the, the white shirt, will be able to hand out some hard copies of reports that we have after the talk that go into the way that

[12:11](https://www.youtube.com/watch?v=Se8jHLliLXE&t=731s) we derive this methodology and how to use it and think about it. Um, it focuses on three key dimensions of measurements, so looking at utilization, our daily active users, weekly active users, that sort of thing. Uh, it looks at impact, so which metric should we be, you know, looking for moving the needle based on utilization? Uh, as our utilization goes up, what do we hope to see in terms of impact to the business? And then cost. It's a fair joke that we're 15 years after the last major hype cycle, and we're still trying to figure out cloud costs, but this stuff is getting

[12:41](https://www.youtube.com/watch?v=Se8jHLliLXE&t=761s) pretty expensive. We're gonna have to measure it. Um, so you can think about this as a bit of a maturity curve as well. Most people start with utilization on the left, just figuring out what's happening in the organization with the tech, who's using it, what are they using, how often, and for what use cases. And then how do we then cross-reference those to the impact metrics, the value generation, what we really wanna understand to know whether these investments are actually working, which is what we really wanna figure out. This is just an example of how we might correlate such a thing. So you could look at two separate cohorts of users, and you could compare

[13:11](https://www.youtube.com/watch?v=Se8jHLliLXE&t=791s) them across metrics like PR cycle time or PR size or pushback in review, right? So lots of... uh, the way to think about this, again, is just right now separate cohorts and then look at how that plays out across these foundational productivity metrics that we've learned to trust. We also need to be able, be able to understand our platform's readiness. I like to say that in 2024 we gave everybody a coding assistant, in 2025 we started building agents. Now we're realizing that our infrastructure wasn't ready for any of this. A lot of the vendors that are

[13:41](https://www.youtube.com/watch?v=Se8jHLliLXE&t=821s) here are, are, are selling solutions that help you with this problem. Um, I think if you can measure your platform's AI readiness, you're gonna have a much better handle on how efficient you're gonna be spending tokens and providing context to these agents. So these are things like clear and accurate well-structured documentation, data structures with straightforward relations, manageable modular code, reliable local CI, and non-flaky test suites. If, by the way, any of this sounds familiar to you, it's because we used to just call this good developer experience, right? But it turns out that what's good for

[14:10](https://www.youtube.com/watch?v=Se8jHLliLXE&t=850s) humans is also good for agents, so we may finally paradoxically be making those investments that we should've been making over the last couple of decades. We also wanna understand the effectiveness of the way that we work with AI, and this is one way of doing that. What you're actually seeing here is feedback, qualitative feedback coming back from agents telling us where they ran into issues with steering with the human, the c- the context that was provided for them, the f- the feedback cycles that they had to go through. So we're actually getting that data from the agents to try to figure out how effective our

[14:40](https://www.youtube.com/watch?v=Se8jHLliLXE&t=880s) teams are at working with AI, and we can break this down into use cases, which is very important too. We wanna understand which use cases are giving us the most efficient token spend, and again, moving the needle for value creation and productivity within the business. Finally, the fifth trend, integrating across the SDLC and PDLC. Why would we wanna do this? Because code generation was never the bottleneck in the first place, right? Even if engineers are getting, like, 100% accurate instant code coming from the models, which they are not, you would

[15:10](https://www.youtube.com/watch?v=Se8jHLliLXE&t=910s) still only be attacking anywhere from maybe 14 to 16% of the overall value stream. So we need to think beyond that, uh, especially because right now the productivity gains that we a- are actually seeing are more modest than expected. Despite additional PR throughput, uh, increases, our median increase in the study that we did from November to, to 2024 to February this year only found about a median 7.7% increase in this velocity metric, a 13% average. But even our top performers were in the 70%

[15:40](https://www.youtube.com/watch?v=Se8jHLliLXE&t=940s) range. Nobody hit 2X. Nobody hit 5X. Nobody hit 10X. And that's because our time savings that come out of AI are still being outweighed by other non-AI factors within our organization, right? We might be saving a lot of time with AI, and that's great, but if we're still eclipsing those time savings because of meeting heavy days and context switching and other sources of interruption, the cumulative effects of the dev environment and friction in the way that we create software around the code, then w- we're not attacking the bottleneck. And as Eli Goldratt from

[16:10](https://www.youtube.com/watch?v=Se8jHLliLXE&t=970s) the theory of constraints and the goal and, uh, inspi- inspiration for the Phoenix Project would tell us that an hour saved on something that isn't the bottleneck is worthless. And so we need to find the bottleneck and fix the bottleneck, and that's what a lot of organizations are doing. Morgan Stanley has been really public about their creation of the DevGen AI agent which is an agent for interpreting legacy code like, uh, mainframe natural and COBOL, and I hate to admit Perl. I've written a lot of Perl in my career, but it's legacy now. The agent actually creates PRDs to hand to

[16:40](https://www.youtube.com/watch?v=Se8jHLliLXE&t=1000s) engineers to get rid of that reverse engineering step, and it's saving Morgan Stanley about 300,000 hours a year right now. Zapier's one of my favorite stories in AI right now. They have a whole agent ecosystem that they're using to deal with a lot of administrative tasks and overhead, like daily stand-ups and things like that. They've reduced their stand-ups by using a- agent summaries and things like that in this ecosystem that they've built to two times a week as opposed to five times a week. They're successfully onboarding engineers within about a two-week period, which is really

[17:10](https://www.youtube.com/watch?v=Se8jHLliLXE&t=1030s) fast. Our industry benchmark for that is over a month usually. But my favorite part about this story is that they're seeing about a 15% additional value creation per engineer, so they are hiring more than they have in the history of their entire company 'cause they realize the truth here, that they're getting more capacity per single engineer. They're getting a better return on investment per single engineer. And hiring more engineers will improve their competitive edge. This is the right attitude. This is a throughput story. This is an increased innovative capacity story. This is not

[17:40](https://www.youtube.com/watch?v=Se8jHLliLXE&t=1060s) a headcount replacement story. Fair, uh, they're automating about 3,000 of their code reviews a week triggered off of a pull request. And, um, they look at superficial stuff. They still need humans in the loop, but the initial superficial, uh, uh, review that comes from the agent is all part of the system of record. It stays in the PR comments. And so the next engineer to actually perform the review will have an idea of what the agent's already looked at, so it can save some time. Finally, Spotify, if anybody remembers the Spotify model from DevOps, they were sort of the North Star

[18:10](https://www.youtube.com/watch?v=Se8jHLliLXE&t=1090s) for DevOps. Uh, they built an agent for SREs that will gather remediation steps from runbooks and information and context about the incident and put all that together into SRE communication channels so that when an incident occurs, the SRE has, uh, immediate context and doesn't have to go through multiple minutes of discovery, uh, to figure out how to solve the issue. So if you wanna dive deeper into this data, our Q2 report is coming out in just a few weeks. Uh, but the Q1 report still has a lot of tidbits from this session in it.

[18:40](https://www.youtube.com/watch?v=Se8jHLliLXE&t=1120s) And if you subscribe to our newsletter or you come back to the website, by mid-ish end of July we'll have our Q2 report. And if you wanna see a preview of r- that report, that's the talk that I'm giving later this afternoon. Thanks, everybody, for your time. I appreciate it.
