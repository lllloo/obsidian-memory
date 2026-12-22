---
title: "Everything we knew about software has changed — Theo Browne"
description: Theo Browne 主張可靠的工具使用、更長的任務與 agent 編排改變了哪些專案值得做，以及產品該如何讓使用者擴充
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/xUnRQ9vLXxo-everything-we-knew-about-software-has-changed
published: 2026-07-09
tags:
  - coding-agent
  - ai-agent
---

> [影片](https://www.youtube.com/watch?v=xUnRQ9vLXxo)，上架日以台灣時間計。場次：AI Engineer World's Fair 2026（2026-06-29 至 2026-07-02）。AI Engineer 官方閱讀頁由 defuddle 轉存，Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=everything-we-knew-about-software-has-changed-theo-browne&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/xUnRQ9vLXxo/hqdefault.jpg)

## Slide chapters

7 slide and demo groups · Timestamps are approximate.

![White slide with the centered text “Mythos 5.”](https://assets.ai.engineer/sites/aiecode2025/sha256/e235d558eb22bf8595f83974f85aee6231c3c5bfe27c2d9288d84b78e963a775.webp)

Mythos 5 0:57 Theo Browne traces his experience with Sonnet 3.5 and Opus 4.5 before asking what makes Mythos different.

![Sonnet 3.5 is paired with tool calls, Opus 4.5 with long running work, and Mythos 5 with orchestration.](https://assets.ai.engineer/sites/aiecode2025/sha256/37433ac8ef3068b28db60eff3b945593628a99a86792d8ec6b9b4aea0cd2ecac.webp)

Model eras 2:04 Browne frames three model eras: reliable tool calls, longer-running work, and orchestration. He says Mythos can split work among models and verify the results.

![An older iPhone displays a compass interface styled like a physical compass.](https://assets.ai.engineer/sites/aiecode2025/sha256/c7d78c8172f341d2c8214a88921687e6d42ace97a3b1826f02a91b6f9ee8fb27.webp)

Earlier iPhone compass 4:09 The old iPhone compass mimics a physical instrument, with a rendered dial and needle inside the app.

![An iPhone displays a dark compass interface with a large heading and red direction indicator.](https://assets.ai.engineer/sites/aiecode2025/sha256/702e3ce59fc912da8c010a8604db3ed179ccba665acc387986b7ec94efde0354.webp)

Redesigned iPhone compass 4:38 Theo argues that iOS 7 moved beyond mimicking physical tools. The redesigned compass shows the current heading prominently, while the red block marks the difference from the locked direction.

![Slide asks why people qualify themselves by the languages they know.](https://assets.ai.engineer/sites/aiecode2025/sha256/7718a73fa356df84f5e26aded442f6c729c590651f03d5a34ce5a2240dfbe1b9.webp)

Languages we know 7:50 Browne challenges engineers who tie their identity to programming languages, citing senior developers who dismiss JavaScript writers as not real developers.

![A tier diagram places full-stack cloud at “This is mine,” Zoom for streamers at “Side project,” and Reddit scraper at “Markdown file.” An empty dashed box above is labeled “Too big” and indicated by an arrow.](https://assets.ai.engineer/sites/aiecode2025/sha256/2c0f42871fadec229dcd2c6b9e0f54003f666a40998bbfc1ad3e79351826455b.webp)

Shifting project tiers 10:59 Browne argues that bigger models have shifted his projects down a tier: his former startup is now a side project, and the Reddit scraper a Markdown file. He no longer knows what counts as “too big.”

![Text reads: “If your idea doesn’t feel stupid, it’s not a big enough idea.”](https://assets.ai.engineer/sites/aiecode2025/sha256/fd6f6b790dc286d9a47b1fbf0c9c919a3040f8360cb480dc76cf81a2c2a51884.webp)

Think bigger 15:34 Theo urges builders to consider ideas as ambitious as competing with Slack, building their own AWS, or challenging Salesforce—even if those ideas sound stupid.

Read the talk

## Everything we knew about software has changed

Reliable tool use, longer tasks, and agent orchestration change more than coding speed: they change which projects are worth attempting and how products should let users extend them.

From a talk by [Theo Browne](https://ai.engineer/speakers/theo-browne)

Before you start: Familiarity with Git, pull requests, and coding agents will help with the examples; no model-training background is required.

At a glance

### Ideas worth remembering

- Jira tickets that Opus 4.5 could already solve easily would reveal little about whether Mythos can delegate work to other models and verify their results.
- For daily PR triage, a cron job can pass Markdown instructions to a coding agent in place of a dedicated service. The agent prioritized open PRs across four GitHub repositories and published a static HTML report to S3.
- Larger models changed one founder’s estimate of what was feasible to build. Ping, a Y Combinator startup for streamers, now looked like a side project, and a cloud platform with built-in authentication and databases went from too ambitious to a startup underway.
- Slack’s bot APIs let users turn a chat product into a place to run agents. Extensibility lets a small team cover more ground without having to anticipate every workflow.

01 [0:31 ↗](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=31s)

### From completing steps to orchestrating work

What changes when a coding model can finish a multistep task, then handle implementation and testing, then delegate work to other models? Theo Browne opens with the disorientation of experiencing those changes in quick succession, jokingly calling it “AI psychosis.” His starting point is **[Sonnet 3.5](https://www.anthropic.com/news/claude-3-5-sonnet)**: a model that made end-to-end coding tasks feel practical because it could carry out several steps of real work.

**[Opus 4.5](https://www.anthropic.com/news/claude-opus-4-5)** extended that experience beyond writing code and calling tools. Browne describes it testing its work, bringing an implementation into a usable state, and completing tasks that took hours rather than minutes. He then introduces **[Mythos](https://www.anthropic.com/research/claude-fable-5-mythos-5)** and asks who has tried it and **Fable**. But a stronger model given the same small prompt may not feel substantially different. The capability change becomes visible only when the assignment demands more.

Browne organizes that progression into three eras. These are his assessments of working with the models, rather than comparative benchmark results.

| Model | Capability shift | What changes in the workflow |
| --- | --- | --- |
| Sonnet 3.5 | Reliable tool calls | Multistep coding becomes useful day to day. |
| Opus 4.5 | Sustained work | State the goal instead of directing each successive step. |
| Mythos | Orchestration | Decompose work, spawn additional models, and verify results. |

Sonnet was not the first model with tool calls; the distinction was sufficient reliability inside a codebase. Opus could retain the task well enough to work toward an outcome without repeated instructions for each next step. With Mythos, Browne sees a further ability to organize additional model workers and check their contributions.

![White slide with three aligned rows pairing Sonnet 3.5 with Tool calls, Opus 4.5 with Long running work, and Mythos 5 with Orchestration. The speaker appears at lower left.](https://ai.engineer/api/talk-essay-media/4c7834c46f264819bcf6939f8c24a4df9044d4a253d1170039197d66d41bb0e4)

Sonnet 3.5: tool calls; Opus 4.5: long running work; Mythos 5: orchestration.

In his experience, prompting for that delegation and verification can be enough; a bespoke software factory is not a prerequisite. **Larger assignments reveal capabilities that familiar tickets may never exercise.** Most of the Jira tickets from his previous job, he says, were already within Opus 4.5’s reach, leaving little extra benefit for Mythos to demonstrate. Having previously predicted a capability wall, he now retracts that position: if models keep improving faster than developers adapt, the response is to expand the scope of what they attempt.

[0:31](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=31s) [0:52](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=52s)

02 [3:35 ↗](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=215s)

### The compass does not have to look like a compass

Expanding scope also means questioning habits acquired over years of development. Browne’s own attachments run deep: GNU Screen, then tmux, along with SSH and Git, entered his workflow before he began writing code. To explain why familiarity can outlast its usefulness, he turns to the iPhone compass from iOS 6 and earlier. Its interface resembles a photograph of a physical instrument placed inside a phone.

![Slide showing an iPhone with a wood-textured compass interface and a circular dial displaying 315° NW.](https://ai.engineer/api/talk-essay-media/3267e5feef3ee353c1c7364e88862420398d5b5e6e9bf50df4f7b5ec74ae940d)

An iPhone compass interface styled like a physical compass.

The move to iOS 7 can look like a loss of craft if the comparison stops at visual resemblance. Browne offers another interpretation: the earlier compass needed to convince people that a phone could replace a real compass. A bookshelf interface and animated page turns similarly made digital books feel like credible substitutes for paper. Once users accepted those substitutions, the interface could concentrate on usefulness instead of reassurance.

His concrete example is the newer compass’s separation of the direction a user has locked onto from the direction the phone currently faces. He points to a red block indicating deviation and a large 228 heading that makes the current direction easier to read. The gain is more legible information about the task, even if the presentation initially feels less familiar.

[3:35](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=215s) [3:49](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=229s)

03 [6:08 ↗](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=368s)

### Familiar tools can become inherited constraints

Browne sees software development in a similar **skeuomorphic phase**: new capabilities are being fitted into interfaces developers already identify with. He loves his terminal, yet argues that natural-language interaction belongs elsewhere. The attraction of the terminal—and the recurring aspiration to become a Vim user—can reflect a preferred image of being a programmer as much as suitability for the current task.

That attachment extends to frameworks, languages, and the boundaries imposed by existing tools. Consider his question about environment files: why does a team need a separate sharing system for this particular file when the rest of the project travels through Git? The useful challenge concerns the fragmented workflow, not permission to commit plaintext credentials. A better way to share configuration still needs to protect secrets. Browne’s broader test is whether a convention serves the work or survives because developers have stopped questioning how their tools divide it up.

Language identity produces the same problem at different experience levels. A junior engineer introduces themselves through JavaScript; a senior engineer dismisses someone for writing it. Both make a tool choice stand in for engineering ability. Browne connects the persistence of those preferences to historical hiring scarcity: a company might accept an engineer’s choices rather than face a lengthy search for a replacement. His illustrative six-month hiring scenario describes bargaining power, not a measured hiring average.

[6:08](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=368s) [6:21](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=381s)

04 [8:31 ↗](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=511s)

### Rejecting work without guilt

Attachment to an implementation can be just as costly as attachment to a tool. Sometimes the appropriate solution is to delete code and restart. Yet when a teammate has spent a week or two on a pull request, rejecting an unsuitable solution means having an uncomfortable conversation. Browne calls the alternative “guilt-merged”: accepting the work because of the effort invested rather than because it solves the problem well.

![White slide with the centered question “Why are we so scared of deleting code?” and a speaker inset at lower left.](https://ai.engineer/api/talk-essay-media/c06fded648bda92fc098e62c947a84605982ad8f89d9d35a633695492bb524b2)

“Why are we so scared of deleting code?”

Agent work removes that particular interpersonal pressure. Stopping an agent or discarding its implementation does not hurt its feelings. The opportunity is to judge the result with less sunk-cost attachment—and then apply the same willingness to reconsider assumptions when choosing what to build next.

[8:31](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=511s) [8:44](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=524s)

05 [9:42 ↗](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=582s)

### Yesterday’s startup becomes a side project

Three projects make the change in ambition concrete. Browne’s Reddit scraper collected top programming-humor posts and formatted them for copying to Twitter. He reports building it in two to three days. [Ping](https://www.ycombinator.com/companies/t3-chat), the startup he took through Y Combinator, tackled a larger problem: high-quality collaboration for live creators inside OBS, the software they already used. His third project, a fullstack cloud, extends the Vercel concept in both directions, with authentication and databases built in. He built the scraper and Ping in 2021; the cloud project was underway at the time of the talk.

Before the latest model improvements, he would have classified those projects as follows:

| Project | Former category | Revised category |
| --- | --- | --- |
| Reddit scraper | Side project | A smaller category, introduced next |
| Ping | Startup | Side project |
| Fullstack cloud | Too big | Startup |

The downward shift is a heuristic for changing development economics, not a claim that every product’s operating demands shrink equally. Its immediate consequence is uncomfortable: some ideas that still look like startups may now fit within the scope of a side project.

[9:42](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=582s) [9:55](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=595s)

06 [11:17 ↗](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=677s)

### A scheduled service becomes a Markdown file

The new category below a side project is what Browne jokingly calls the “GBrain tier”: a Markdown file. The mechanism is that Codex or Claude can receive written instructions and act on them. Markdown supplies the task description; the agent runtime supplies interpretation, tools, and execution. The file is not itself an execution engine.

His example is a service that previously triaged pull requests, arranged AI reviews, and helped him prioritize work. He replaced it with instructions describing the desired result:

1. Visit four GitHub repositories and inspect their open pull requests.
2. Determine the current status of the work and help prioritize it.
3. Update a static HTML file with the resulting overview.
4. Upload that file to S3 and return its URL.

Browne reports that a daily 9 AM cron run produces his work overview around 9:15–9:20. That schedule describes his own workflow, not a general completion-time guarantee.

The distinctive change is how little dedicated application logic he needs to express the workflow. Repository inspection, prioritization, report generation, and publication are described as a goal for an agent rather than maintained as an entire bespoke service. A recurring task can therefore be small enough to live as an instruction file invoked by cron.

[11:17](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=677s) [11:27](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=687s)

07 [12:22 ↗](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=742s)

### What still counts as too big?

Browne names his forthcoming fullstack cloud [Lakebed](https://lakebed.dev/), announced here as coming soon, and jokes that the audience should leave that particular opportunity to him. But moving a cloud platform into the startup tier leaves an empty category above it. He no longer knows what belongs under too big.

Training a model from scratch, building an operating system, or competing directly with npm and Node are possible boundary tests, not accomplishments he claims or projects whose feasibility he establishes. Finding the new limit requires attempting work beyond what previously seemed sensible. That leads him to refine the direction of ambition: **think wider**, not merely bigger.

[12:22](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=742s) [12:32](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=752s)

08 [13:20 ↗](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=800s)

### Breadth becomes a product strategy

Every product has **breadth**, the range of areas it covers, and **depth**, the features it provides within an area. Browne compares AWS’s broad range with Vercel’s deeper attention to frontend-oriented fullstack hosting. Vercel does not need every AWS feature to offer a better experience for that particular kind of development. He considers that experience strong enough to attract both developers and agents.

Specialization was also a practical constraint. A startup could not reproduce the range of services supported by an incumbent’s thousands of engineers, so it competed through depth in a narrower area. Browne now sees more of that horizontal range becoming viable for smaller teams. His qualification is explicit: broader implementation capacity does not mean matching the reliability of RDS.

![Dashed horizontal arrow labeled “Range of things you cover” and downward arrow labeled “# of features in a given area,” with a red “Viable now” annotation pointing toward the horizontal label.](https://ai.engineer/api/talk-essay-media/1615b57e55396750020b4ca4d425e5bce5f034009d42aba126fb8c76112e8b32)

The breadth-and-depth diagram adds “Viable now” beside the range of things covered.

Browne claims that, with enough prompting and effort, a database platform can be added to a product in a day or two. The strategic target is enough functionality across relevant areas for users to start trying the product. It does not require every vertical to begin with a mature platform’s full feature set. What happens when users reach those missing features depends on how the product is architected.

[13:20](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=800s) [13:30](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=810s)

09 [14:58 ↗](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=898s)

### Let users build the missing depth

**Breadth becomes more useful when users can supply depth themselves.** An extensible product lets them implement missing features and workflows the original developers would never have anticipated. Slack is Browne’s example: despite his criticism of the product, its bot APIs give people a place to build and run agent workflows. The enabling property is the platform’s shape—its capacity to accept new behavior—not the vendor anticipating every use case.

That combination changes which competitors a small team might consider challenging. Browne ends by naming Slack, AWS, and Salesforce: established platforms whose scope once made direct competition seem absurd. The invitation is to test that assumption with broader products that users can extend. An idea that still feels entirely reasonable, he suggests, may be constrained by an outdated sense of what is possible.

[14:58](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=898s) [15:08](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=908s)

### Resources

#### From the talk

- [Claude 3.5 Sonnet announcement](https://www.anthropic.com/news/claude-3-5-sonnet) Article [0:52](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=52s) 2024-06-21
	Anthropic’s original account of Sonnet 3.5’s coding capabilities and internal evaluation.
- [Introducing Claude Opus 4.5](https://www.anthropic.com/news/claude-opus-4-5) Article [1:18](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=78s) 2025-11-24
	The Opus 4.5 release announcement, covering coding, agents and computer use.

#### Further reading

- [Claude Fable 5 and Claude Mythos 5](https://www.anthropic.com/research/claude-fable-5-mythos-5) Article 2026-06-09
	Anthropic explains the relationship between Fable 5 and Mythos 5, their safeguards and release history.
- [Run Claude Code programmatically](https://code.claude.com/docs/en/headless) Documentation
	Run prompts noninteractively and integrate Claude Code into scripts with explicit tool permissions.
- [Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) Documentation
	GitHub’s guidance on credential rotation and the limits of removing secrets from Git history.

#### Updates since the talk

- [Lakebed documentation](https://docs.lakebed.dev/) Documentation
	Build and deploy TypeScript capsules with Lakebed’s database, authentication and runtime tools.

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=0s) [upbeat music] Hello, hello.

[0:18](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=18s) Fantastic to see you guys here. I still can't believe they're letting me take a stage at something like this, a YouTuber apparently, but can't wait to share a bit about how I've been thinking because if I'm being real,

[0:31](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=31s) kind of going through some AI psychosis. Who here would classify how they feel right now as some form of AI psychosis? I want to see some hands.

[0:39](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=39s) The re-- those who don't have their hands up yet, don't worry. We'll get you there by the end of this talk if I do everything right. In order to talk about this, I want to start with a bit of a personal journey of my own, and I'm going to go through this the way anybody does in modern

[0:52](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=52s) timelines, with the models. Who here used Sonnet 3.5 when it was the crème de la crème, the cream of the crop model available to us? It was unbelievably better than what we had used before, right?

[1:05](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=65s) Like, having used all of these different models and trying them in tools, Sonnet 3.5 was a big moment for me because it felt like these models could suddenly complete much more end-to-end tasks, like actually get real work done that takes multiple steps.

[1:18](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=78s) And then we got Opus 4.5. Who felt-- Or I'll go different way, differently here. Who didn't feel a big jump when they switched over to Opus 4.5?

[1:28](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=88s) That's a relief. There are not too many hands because Opus 4.5 is probably when my psychosis started in November and December of last year. Having a model that couldn't just write the code and call tools, but could go way further.

[1:39](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=99s) A model that could test the work and actually get it into a good state and complete tasks that take hours instead of minutes. It was unbelievable. And then we got Mythos.

[1:50](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=110s) Who here has had a chance to play with Mythos and Fable so far?

[1:54](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=114s) We agree it's a pretty damn good model, right?

[1:57](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=117s) But why? It's not just better at coding. If you hand it a prompt that you would have handed to these other models before, it's not going to feel that different.

[2:05](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=125s) I think of these almost as eras now, where Sonnet 3.5 is the tool call era. Not that it was the first model that could do tool calls. Rather, it was the first one that did them consistently and reliably enough in context of a code base where you could use this for day-to-day coding work.

[2:21](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=141s) Then we got Opus 4.5, which was able to do much longer running tasks without losing track of what it's working on. It's no longer, okay, build step one, and then it does it.

[2:28](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=148s) Then you say, "Okay, can you build this next part, and then the next part?" You can just tell it what you want, and it could figure it out a lot of the time.

[2:35](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=155s) Mythos is another jump to orchestration. It feels to me like it's the first model that doesn't just understand your code base, but it understands itself, and it knows how to spawn additional models and break up work in a way where it could be completed more reliably and then verified afterwards.

[2:51](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=171s) And if you tell the model to do that, it will just do it. You don't need some custom tooling, some custom system, some fancy software factory. You just need to prompt it to go a little further.

[3:00](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=180s) I think you'll be surprised how far it can go. What I'm trying to say here is we need to go bigger.

[3:06](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=186s) You're not going to see the benefits going forward if you're not pushing the model further, you're not pushing yourself further with what you're building. Most of the Jira tickets I closed at my previous job could be trivially solved with a model like Opus 4.5.

[3:18](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=198s) My previous work would not benefit from a model like Mythos. If the models are going to keep getting better, and at this point, I'm confident saying we-- they are.

[3:26](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=206s) I was wrong when I claimed that we were hitting a wall before. The models are getting better faster than we are. So we can't necessarily get better, so instead, we have to go bigger.

[3:35](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=215s) But in order to do that, we have to get over ourselves. This was really hard for me as someone who spent a long time writing software. Who here has written code for more than ten years?

[3:45](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=225s) I want to see hands. That's the majority of the people here.

[3:49](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=229s) I don't even want to think about how long I've been writing code for, but I have been building up all of these strong opinions since I started. I was using GNU Screen and eventually tmux back in the day.

[3:59](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=239s) I learned how to use those tools and SSH and Git before I even wrote code. And those have all been really ingrained in my workflow. I think back to the old days in a weird way.

[4:09](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=249s) Hear me out. Let me talk about iOS for a second. Who owned an iPhone back when they looked like this? iOS 6 or earlier.

[4:17](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=257s) How have you guys written code for ten years when a fourth of you are that old? I'm confused. Hopefully, you're all Android people or something. This is how iPhone apps used to look.

[4:28](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=268s) You might notice it's different from how they look now. It looks less like an app and more like somebody took a picture of a compass and put it in the phone.

[4:35](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=275s) This is how apps used to look. But now they look like this. And most people look at that and they're like, "Oh, that's an obvious downgrade. That's so much worse.

[4:45](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=285s) Why would Apple ever do that? This is the downfall of Apple and the beauty of their design." I'm going to fight you guys on that. iOS 7 was Apple moving away from trying to convince you that these devices can replace the old tools we used to rely on.

[5:00](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=300s) The compass had to look like a compass because the compass had to replace the physical compass that you relied on. The Books app had to look like a bookshelf with real pages that turned because it had to convince you it was a reasonable alternative to buying a book and reading the paper version.

[5:17](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=317s) Apps had to be designed to convince you to use them, not to be useful. And iOS 7 represents the shift to not focusing on convincing you anymore. Apple won.

[5:29](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=329s) By that point, everyone knew their iPhone could do all of these different things. The point of iOS 7 was to stop convincing and start embracing, start making a better interface.

[5:38](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=338s) And this interface, as much as we might not like how it looks, it's so much more useful. You have clear indications of the difference between what direction you're locked on and where you're currently pointing.

[5:46](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=346s) That red block is a super nice way to know that you're not in the direction you intend. The current direction you're facing is way clearer too, with the giant two twenty-eight at the bottom.

[5:56](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=356s) You just get way more info here than you did before. It's so much clearer. Even if we don't like it because it's not the thing we're used to, we got over it.

[6:08](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=368s) We're currently in our skeuomorphic phase as software developers. Skeuomorphism is this design aesthetic trying to represent the way things used to look, the physical goods that we relied on, and try to make them digital.

[6:21](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=381s) We're doing this right now with software. We're pretending our terminals are the ultimate interface when they're not even good interfaces, and I'm saying this as someone who loves their terminal deeply.

[6:31](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=391s) Natural language has no place in a terminal, but we pretend it does because the terminal's familiar. It's what we u- It's what we're used to. It's what we love.

[6:37](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=397s) It's where we like to think of ourselves when we're thinking about coding. Who here is an aspiring Vim user that, like, wishes you could use Vim or even does?

[6:47](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=407s) I know we've all had that Vim phase where we all tried.

[6:51](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=411s) This is just how we are as devs. We care so deeply about these things. We care so deeply about our tools, the systems we pick, the frameworks, the languages.

[6:58](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=418s) We like to think it all matters, and we've blinded ourselves in this. We think things that just don't make sense when you take one step back, like why can't we commit our environment files?

[7:10](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=430s) It sounds stupid when I put it on a slide like this, but I want you to really think about this for a second. When I have a team of engineers that are working on a project, why do I have to build another system to share this specific file, but all the other files can go in Git just

[7:23](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=443s) fine? It's dumb. It's just how Git was built, because it was built for a very specific thing, and then it took over our industry, and it took over our brains, and we aren't letting go of that.

[7:33](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=453s) There's a lot of these things in our heads that we have to start fighting. We have to take the step back and think, is this how we do things because it's right, or is this how we do things because it's just how we've always done it?

[7:46](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=466s) And as you start to think more about this, you'll realize there are so many things that we do this with. Like, why do we qualify ourselves by the languages we know?

[7:55](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=475s) I used to think this was a junior thing. Like, I could-- can't tell you how many times I had a junior engineer I was talking to who was like, "Oh, you're a coder?

[8:00](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=480s) What languages do you write? I write JavaScript." I thought this was a junior problem, but then you talk to senior engineers who are like, "Oh, he writes JavaScript. He's not a real developer."

[8:08](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=488s) We care too much. We pride ourselves in these things. They're our identity. These weird facts, these weird choices, these things that feel essential

[8:18](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=498s) just don't matter that much anymore. And they didn't then, and they matter less now. We got away with it because it was so hard to find engineers that we could just tell the company what we were doing, and they couldn't really say no because the alternative is spend six months trying to hire someone else.

[8:31](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=511s) They're not going to do that. And along that note, why are we so scared of deleting code? I cannot tell you how many times I've been in a conversation with someone where the solution is to just delete it and reset.

[8:44](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=524s) But we have such a bad sunk cost mindset in this industry. We care so much about the code we wrote, and we care so much about it still being there that I feel bad working with my team sometimes when somebody files a PR that isn't quite the right solution, but they spent a week or two on it.

[9:00](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=540s) Like, who here has guilt-merged a PR before, where you just felt bad because somebody put a lot of work in, it's not quite the right thing, but you merge it anyways because the alternative was a conversation you didn't want to have? [audience laughing]

[9:12](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=552s) Why do we do this to ourselves? One of the nice things about agents, you don't have to feel bad when you shut down their work. But we, we just care too much is the point I'm trying to make, and the things we care about are not necessarily the things that matter anymore.

[9:25](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=565s) And I hope we can finally start to challenge some of these. I'm gonna get a little more personal here by showing some of the ideas I've built, because the goal here is that when you guys go out of this talk, you have a better mindset for coming up with ideas that make sense now by rejecting the things

[9:42](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=582s) that made sense before. These are three of the things that I have built or are currently working on. We're gonna go from the bottom up. I built a Reddit scraper because making good memes is hard, and I would rather just steal them from Reddit, and went pretty well.

[9:55](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=595s) It was a side project, took me two to three days. Would just scrape Reddit, top posts on programming humor, put them in a nice format for me so I could go copy/paste them onto Twitter.

[10:04](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=604s) Zoom for Streamers was the startup I went through Y Combinator with. It was called Ping. I wanted to make it easier for live content creators to do high-quality collaborations in the software they already used, OBS.

[10:16](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=616s) The Fullstack Cloud is, let's just imagine Vercel, but it goes further each direction. They have auth built in, but they also have databases built in. These are all things I've wanted that I benefit from existing, enough so that I tried to build all of them.

[10:29](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=629s) The bottom two I built in twenty twenty-one, the top one I'm working on right now.

[10:33](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=633s) These are also kind of tiers, different levels that we can build at. If I was to try and categorize them, I would call the bottom one side project, call the middle one startup, and call the top one too big.

[10:46](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=646s) It just doesn't make sense. Well, this is how I would have categorized this even just a year ago. But things have changed. Now that the models are bigger, the tiers have shifted.

[10:58](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=658s) Everything is now one tier lower. And this is a crazy thing for me to process. The fact that what used to be a startup is now a side project.

[11:08](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=668s) In fact, some of the startups I've talked to, even at an event like this, their whole startup could have arguably been a side project or this bottom tier, which there's a weird gap there.

[11:17](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=677s) What's that? It's the GBrain tier. It's a Markdown file. [audience laughing] Do you know how many companies are at this event where their whole product could just be a Markdown file? [audience applauding]

[11:27](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=687s) It's insane. [audience cheering] And, like... Okay, seriously, though, the fact that you can now execute Markdown by just piping it to Codex or Claude is unbelievable, and I think most of us haven't fully appreciated how insane that is.

[11:41](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=701s) I had a service that would triage all of my PRs, have them all get reviewed with AI, and then help me prioritize. That service is a Markdown file now.

[11:49](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=709s) I just literally wrote, like, go to these four GitHub repos, look at all the open PRs, figure out what the current status of the work is, and then help me prioritize it.

[11:57](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=717s) And then when you're done, go update the static HTML file and send it to S3 and give me the URL. And every morning at nine AM, this runs on a cron, and around nine fifteen to nine twenty, my Markdown file generates me my work for the day.

[12:09](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=729s) What the hell? [laughs] How are we actually here now? I-- Try that if you haven't, by the way. You'd be amazed how many of these types of things can exist that are literally just a Markdown file running on a cron.

[12:22](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=742s) But what about... Okay, two more things I wanna change about this, though. First is the full stack cloud. This is mine. Don't do it. Lakebed coming soon. Very excited.

[12:32](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=752s) I wouldn't wanna compete with me on this one. Trust me, it's gonna be really cool. [laughs] But there's still something else. There's a gap here,

[12:40](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=760s) and I'm gonna be real with you guys. I don't know what goes in this gap. I don't know what too big means anymore. Is it training your own model from scratch?

[12:48](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=768s) Is it building your own operating system? Is it trying to compete with NPM and Node directly? I don't know. I don't know what too big is right now, and that's scary, but it's also exciting.

[12:59](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=779s) It means I need to keep pushing myself to go bigger than makes sense in order to find these limits. But what does that even mean? What does it mean to think bigger in this scenario?

[13:13](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=793s) I would argue that bigger is probably the wrong word for most of how I'm thinking here. It's time to think wider.

[13:20](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=800s) What I mean by this is a spectrum, and I'm sorry, I have to do a diagram. If you watch my videos, you understand. There's breadth and depth to any piece of software.

[13:30](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=810s) The breadth is the range of things that your software covers, and the depth is the number of features in a given area. Let's look at a company like Vercel.

[13:39](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=819s) Vercel does not offer all of the features that AWS does. They never will. It doesn't make sense. But Vercel offers deeper, but Vercel offers deeper features in the space they're in, which is full stack front-end leaning servers.

[13:52](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=832s) If you're a front-end developer and you're not using Vercel, you're feeling some amount of pain because they're just further ahead with this, so much so that even the agents prefer it.

[14:00](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=840s) And this was kind of how you had to build your startups, because if you were competing with a company like AWS, you're never gonna have all of the features they have.

[14:08](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=848s) You're never gonna cover the range that they cover, and it made no sense to try because you don't have the thousands of engineers they do doing that.

[14:18](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=858s) At least you didn't. But now things have changed. All of a sudden, that range is viable in a way that it never was before. I'm not saying you can build something as reliable as RDS.

[14:31](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=871s) I'm saying that you can build a database platform into your product in a day or two of work with enough prompting and enough effort. And if you build your stuff right, and if you play your cards correctly, and you think about things the right way, you'll realize that you can build enough across a spectrum of things you

[14:46](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=886s) care about to enable most users to at least start trying the thing. And when they have features they need in a given vertical that you don't support, it's not your problem, as long as you build it right.

[14:58](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=898s) Because they can build the features that are missing themselves. If you architect your systems and you architect your products in such a way that users can do things that they-- you never would have guessed.

[15:08](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=908s) Like, Slack accidentally did this because Slack is now the platform people run their agents in half the time, which is crazy. Slack sucks. It's not a good product, but it's the right shape for people to build the features they want into it through the somewhat functional Slack bot APIs.

[15:24](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=924s) This is all crazy because I'm basically sitting here telling you, like, it's time to compete with Slack. It's time to build your own AWS. It's time to challenge Salesforce directly.

[15:32](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=932s) It sounds stupid, but I'm gonna be real. If your idea doesn't feel stupid, it's because your idea is not big enough.

[15:40](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=940s) I think that's all I have to say. Thank you so much, AIE. [audience applauding] [upbeat music]
