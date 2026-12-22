---
title: "AI Writes the Code. So What's Left for Engineers? - Laurie Voss, Arize AI"
description: Laurie Voss 追蹤瓶頸如何從產碼移到審查、維運與定義需求，並討論 agent 負責打字後工程師該怎麼工作與學習
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/kspZP5BgkEU-ai-writes-code-so-whats-left-engineers
published: 2026-10-25
tags:
  - coding-agent
  - ai-agent
---

> [影片](https://www.youtube.com/watch?v=kspZP5BgkEU)，上架日以台灣時間計。場次：AI Engineer New York 2026（2026-10-12 至 2026-10-14）。AI Engineer 官方閱讀頁由 defuddle 轉存，導言與 Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-746a3a526016d1ede77e&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Laurie Voss follows the bottleneck from code generation to review, operations, and the harder task of defining what people actually need—then asks how engineers should work and learn when agents do the typing.

![](https://i.ytimg.com/vi/kspZP5BgkEU/hqdefault.jpg)

## Slide chapters

14 slide and demo groups · Timestamps are approximate.

![The title slide asks what remains of the engineering job when generating code becomes inexpensive.](https://assets.ai.engineer/sites/aiecode2025/sha256/77b0f7e49d38ec0c318170134688bd4fc8d9961aaf358f3d187f3de4d99cc023.webp)

The rise of the product engineer 0:12 Laurie Voss extends swyx’s argument about the rise of the AI engineer to everyone who builds software. If agents can write code at almost no cost, what work is left for engineers?

![The slide compares code output and release throughput across several studies of AI-assisted development.](https://assets.ai.engineer/sites/aiecode2025/sha256/ea20d660346f573ec77ca315c98e273c9c1bf33950afbd907becbbf11d3cf794.webp)

Faster coding and slower gains in shipping 3:03 Across 100,000+ GitHub developers, the NBER study reports 741% more code with agents but only 30% more releases. Voss points to code review as the bottleneck. LinearB found that agent pull requests waited 4.6x longer for a reviewer.

![Two statements contrast the falling cost of plausible code with the cost of deciding whether it works.](https://assets.ai.engineer/sites/aiecode2025/sha256/18998e37ca112c39514a221c0284c3125003352ba84cc25e6519b26253f390f4.webp)

The cost of trusting generated code 4:22 Agents make it cheap to produce code that looks plausible. Voss argues that checking whether to trust it still costs as much as before, which explains why teams are turning to agents for code review too.

![The speaker contrasts passing a coding benchmark’s tests with acceptance of the same pull requests by a maintainer.](https://assets.ai.engineer/sites/aiecode2025/sha256/996a0320eeb26043d23fd1b4460b37a9c255f8407d8eaf4f51d93c0e0f9fae8f.webp)

Tests and maintainers judge differently 6:45 The slide puts agents at 80% on a coding benchmark’s tests. When maintainers judge whether they’d merge the same pull requests, only 54% pass. Voss says maintainers also weigh code style and side effects.

![A progression starts at writing code and extends through reviewing, shipping and deciding what to build.](https://assets.ai.engineer/sites/aiecode2025/sha256/abc052d19f8340257b63ccd893df268c2f3a688abaae2698e2e1440c3bb721ed.webp)

Which tasks agents take on first 11:21 Voss expects agents to move from writing code to reviewing and maintaining it, then to deployment and scaling, where evidence is still thin. Engineers may keep deciding what to build, what counts as good and what delights users.

![A reference to Fred Brooks distinguishes essential from accidental complexity.](https://assets.ai.engineer/sites/aiecode2025/sha256/1dbd79dd9301572d870c52b57e041ca207c890cbdf56ed0f6457d48a6c56a9ab.webp)

The hard part in No Silver Bullet 13:52 Fred Brooks called the difficulty of tools and syntax accidental complexity. Essential complexity comes from the problem itself. Voss uses that distinction to explain why writing code eight times faster yielded much smaller gains in shipping.

![Two examples connect a company’s definition of acceptable work to the training signals used by a later model.](https://assets.ai.engineer/sites/aiecode2025/sha256/15f706f842a2897c180df50ed1fb070f610611301421a48f65d0b0ab28ba7aff.webp)

Who gets to define good? 15:00 Cognition defined what makes a pull request mergeable and trained SWE-2 to meet that standard. Cursor’s Bugbot turns teams’ thumbs-down feedback into review rules, with 44,000 rules learned across 110,000 repositories.

![A short timeline traces systems analysis, the separation of product and engineering, and a possible reunion.](https://assets.ai.engineer/sites/aiecode2025/sha256/c4203a8779e8b7c50bb4bb5102f9c56d78ecf408fc106532a3e3298ec1f39bb0.webp)

Two jobs that may converge 16:32 In the 1960s, systems analysts talked to businesses to find out what problem to solve. Product management and engineering became separate careers from the 1980s onward. Voss thinks one person may again decide what to build and build it.

![A three-part definition gives the role responsibility for discovery, judgment and delivery.](https://assets.ai.engineer/sites/aiecode2025/sha256/67019c73e4ddaaf92d2c3a434b1d40b3f0afa2f0c5adb2afed86b11c45af2650.webp)

What a product engineer does 16:55 Voss sees product management and engineering converging again. With agents writing the code, one engineer takes responsibility for finding out what people need, deciding what counts as good, and shipping it.

![A line chart shows how US software developer employment changed for different age groups.](https://assets.ai.engineer/sites/aiecode2025/sha256/a2d3bf768dd3d6250d551b834d6c49f17ebfcc6544b59bf88879494a85f4155d.webp)

Software developer employment by age 20:17 The age groups diverge around the ChatGPT launch marker. By 2025, US software developer employment for ages 22–25 was down 19% from its peak. Ages 41–49 saw the biggest gain relative to October 2022.

![A single sentence identifies code review as an apprenticeship that automation changes.](https://assets.ai.engineer/sites/aiecode2025/sha256/78545c3cfb9a64bc4638810e69d71c0ddd6d6135683fa880c4c9490e0fdfdd5c.webp)

Losing a place where junior engineers learned 21:20 Code review gave junior engineers a chance to learn how experienced colleagues judge a change. Voss argues that once teams automate review, they have to deliberately recreate that opportunity to learn.

![The slide recommends putting juniors in contact with customers and moving them earlier in the development process.](https://assets.ai.engineer/sites/aiecode2025/sha256/b01d3a90825478a3cf7a36852600349eddbb3e73092a71af10619ca9898e07bc.webp)

Training product engineers on purpose 22:20 Put junior engineers in front of customers on day one. Have them turn what they learn into a spec and an eval, then let the agent write the code. Mentors can review the spec and the agent transcript alongside the diff.

![Three paragraphs separate work to read closely, tasks to delegate and judgments to define personally.](https://assets.ai.engineer/sites/aiecode2025/sha256/0e776b1fca83638cb9127c7617aacada53bef0a3fe8f73e1347e04a18465d161.webp)

What to do on Monday 25:06 Read changes to public APIs, auth, and schemas yourself. Delegate work that’s cheap to verify and ask two reviewers to assume the code is wrong. Turn your best engineers’ judgment into specs, rubrics, and evals agents can use.

![The closing measurement slide contrasts code-volume statistics with shipped work, reversals and customer time.](https://assets.ai.engineer/sites/aiecode2025/sha256/4910c4f7e8dfa91b4d3635130dcaba14b7c189896758704c5a3990de21f8f872.webp)

Measure outcomes after the merge 26:07 A change can pass every test and still leave a maintainer unwilling to merge it. Voss would track that gap, what reviewers accept, and what ships. Once the software is live, another model can grade its behavior as an eval.

At a glance

### Ideas worth remembering

- Cheap code generation moves the delivery constraint into verification. More code produced is useful only insofar as it becomes software worth shipping.
- A maintainer’s merge decision includes context beyond passing tests. Specs, rules, rubrics, and evals can make more of that judgment available to agents.
- Order tracking means different things to a bakery, an auto parts store and a large manufacturer. Ask the customer how the business handles orders to find out what the software needs to do.
- Replacing junior implementation tasks also weakens an apprenticeship. Teams need deliberate training in customer conversations, specification, and judgment.
- How often developers act on review comments gives teams a practical measure of an automated reviewer’s usefulness.

01 [0:12 ↗](https://www.youtube.com/watch?v=kspZP5BgkEU&t=12s)

### Eight times the code does not mean eight times the shipping

Writing plausible code has become dramatically cheaper. Establishing whether to trust it still takes work. That mismatch drives Laurie Voss’s forecast for engineering: accelerate implementation, and the work piles up at review; accelerate review, and another constraint takes over. Voss, head of developer relations at Arize AI and co-founder of npm Inc., extends the rise of the AI engineer into a question about every software engineer’s job: what remains when agents can handle more of the delivery process?

Voss cites two figures for developers using autonomous coding agents: **741% more code** and **30% faster shipping**. He does not give the team sizes, observation windows or definitions used to measure either outcome. The figures motivate a practical question for a team adopting agents: when a change is ready sooner, how long does it still wait for review and release?

![The slide compares code output and release throughput across several studies of AI-assisted development.](https://ai.engineer/api/talk-essay-media/ea20d660346f573ec77ca315c98e273c9c1bf33950afbd907becbbf11d3cf794)

Voss cites a study of more than 100,000 GitHub developers that reported 741% more code and 30% more releases with coding agents.

Human review cannot simply expand to match that output. Voss cites an older Cisco study in which review accuracy fell sharply beyond about **450 lines per hour**. His concrete warning is a 10,000-line agent-generated diff: inspecting it carefully becomes a substantial block of work, which he describes as about a week. Generating the diff quickly has transferred the effort to the person who must understand it. Larger output alone has not removed that effort.

[0:12](https://www.youtube.com/watch?v=kspZP5BgkEU&t=12s) [0:42](https://www.youtube.com/watch?v=kspZP5BgkEU&t=42s)

02 [4:32 ↗](https://www.youtube.com/watch?v=kspZP5BgkEU&t=272s)

### Passing tests leaves out the maintainer’s decision

Automated review is the obvious response, and Voss describes it already taking a significant share of the work. He cites [GitHub’s March 2026 report](https://github.blog/ai-and-ml/github-copilot/60-million-copilot-code-reviews-and-counting/) that Copilot performed more than one in five code reviews on GitHub and describes an internal OpenAI project where human review of pull requests was optional. These examples establish the direction of adoption. They do not establish that machine review catches everything that matters.

A comparison of four AI reviewers exposes a useful distinction between finding bugs and providing dependable coverage. In Voss’s account, all four found real issues, but they found different issues and agreed on no individual bug. Each reviewer contributed something useful; any single reviewer left findings uncovered that another could detect. That is his reason for recommending multiple reviewers to teams taking automation seriously.

Skipping review altogether has produced painful reversals in the cases Voss recounts. Dexter Horthy abandoned advice to stop reading generated code after systems needed to be ripped out and replaced. Voss also describes Amazon responding to agent-related outages by requiring senior engineering sign-off, and an Anthropic postmortem about bugs that escaped both human and machine reviewers. The failures differ, but they all challenge the assumption that an agent has completed a change correctly on its first attempt.

Cognition’s [FrontierCode benchmark](https://cognition.com/blog/frontier-code) uses tests and criteria developed with maintainers to judge whether a proposed patch is ready to merge. Voss reports **54%** under that criterion and contrasts it with **87%** for passing tests. He gives no common task count for the two percentages. His separate **80%** figure describes a model on a standard coding benchmark. A maintainer also considers style, side effects, external systems and project history. A patch can pass the available tests and still violate one of those expectations.

That missing information is Voss’s first version of “what good means.” A change can satisfy an executable test suite and still be wrong for the system it must join. Improving review therefore requires more than a stronger bug detector: it requires making the reasons for accepting or rejecting a change available to the reviewer.

[4:32](https://www.youtube.com/watch?v=kspZP5BgkEU&t=272s) [5:02](https://www.youtube.com/watch?v=kspZP5BgkEU&t=302s)

03 [8:01 ↗](https://www.youtube.com/watch?v=kspZP5BgkEU&t=481s)

### After review, the constraint moves again

Eliyahu Goldratt’s theory of constraints supplies the model for what happens next. In Voss’s account of *The Goal*, improving a part of a system that is not its bottleneck does little to improve total throughput. Once the bottleneck is relieved, another part becomes limiting. Faster code generation has brought review into focus; successful automated review would move that pressure elsewhere.

The proposed next constraints concern running the software: deploying it, scaling it, and making it secure and private at scale. Voss explicitly makes a leap here. He assumes progressively better agents will eventually handle these tasks because humans have accumulated substantial knowledge about them. This is a forecast with thin evidence for some stages, not an account of a completed autonomous delivery system. He expects progress on review over the following year, while placing operations, scaling, and security on a **five-to-ten-year** horizon.

A second assumption determines whether cheaper software supports more work for humans: demand must remain effectively unlimited. The everyday examples are bad websites at a hairdresser, a bank, or a government department. Better versions are possible, but the people who need them cannot always afford the engineering effort, and capable developers are occupied elsewhere. If production gets cheap enough, previously uneconomic improvements become possible. Voss’s prediction of a larger profession depends on that unmet demand turning into more software.

His resulting ordering separates implementation work from decisions about the product. Writing code has already become cheap in his framing; review and maintenance are improving; deployment and scaling come later. The work he expects to remain with people is deciding what to build, defining success, and making the result delightful. The rest of the talk explains why those decisions might resist the same economies of scale.

[8:01](https://www.youtube.com/watch?v=kspZP5BgkEU&t=481s) [8:31](https://www.youtube.com/watch?v=kspZP5BgkEU&t=511s)

04 [11:50 ↗](https://www.youtube.com/watch?v=kspZP5BgkEU&t=710s)

### “Keep track of my orders” is not a specification

A customer says, “I need to keep track of my orders.” Thousands of products fit that sentence. Choosing or building the right one requires discovering what the sentence leaves out. A bakery, an auto parts store, and a large manufacturing business all track orders, but they need different software. The initial request names a category of activity; it does not describe how that activity works in this particular business.

The next step is conversation: what does an order mean here, what must the system do, and how does the business operate? The necessary knowledge belongs to the person running that business. A model’s general knowledge of order management cannot supply facts that this customer has never expressed. Voss’s deliberately bodily description—“flapping your meat parts”—lands on a practical task: talk to the customer until the request becomes specific enough to build.

That discovery work transfers poorly between products. A calendar app and a scheduling app address closely related needs, yet their requirements and definitions of success differ. Adding configuration options does not guarantee a fit either: Voss points at Jira as the familiar experience of software that can be configured endlessly and still fails to do what someone needs. Cheap implementation makes this specificity more consequential. Producing another system is easy only after someone has described the right system.

Fred Brooks’s distinction helps name the remaining difficulty:

- **Accidental complexity:** Difficulty introduced by tools, languages, syntax, and the mechanics of implementation.
- **Essential complexity:** Difficulty in the problem itself—understanding what must happen and what a satisfactory solution means.

Voss uses the modest shipping gain beside the large code-output gain to illustrate why reducing implementation effort does not remove the whole problem.

Sean Grove’s description of code as a “lossy projection of the specification” pushes the value upstream. The specification contains intent that may not survive fully in the implementation. Whoever can express that intent precisely—a product manager, engineer, lawmaker, or marketer—can direct what gets built. In Voss’s forecast, writing down what good means becomes a central engineering skill.

[11:50](https://www.youtube.com/watch?v=kspZP5BgkEU&t=710s) [12:20](https://www.youtube.com/watch?v=kspZP5BgkEU&t=740s)

05 [15:08 ↗](https://www.youtube.com/watch?v=kspZP5BgkEU&t=908s)

### Written judgment becomes something agents can use

There is a tension in treating judgment as the remaining human advantage: once people express it clearly enough, automation can use it. Cognition’s mergeability benchmark attempts to capture more of the maintainer’s acceptance criteria so models can train against them. Voss also describes Cursor’s Bugbot turning team thumbs-down feedback into rules, reporting roughly **44,000 rules**. In both examples, knowledge moves from an individual’s judgment into a reusable representation.

This is why Voss expects operations and security to become more automatable: their requirements can increasingly be written down, checked, and used to improve agents. His proposed human role keeps producing those definitions. The baker’s unstated needs must first be discovered; after they become a specification, agents have something concrete to implement. The scarce work lies in getting from a person’s situation to a useful definition of success.

That shift also changes the division between product management and engineering. Voss cites Andrew Ng describing a team’s proposal for twice as many product managers as engineers, then favoring a closer combination of the jobs: an engineer who understands users can decide what to build and build it directly. The historical comparison is the systems analyst, whose job was to talk to the business and turn its problem into requirements. Product engineering recombines that discovery work with delivery.

Voss calls the combined role the **product engineer**: someone who finds out what people need, defines what good looks like, and ships it with agents doing the typing. Gergely Orosz’s earlier description of the product-minded engineer supplies a recognizable predecessor. Voss’s stronger claim is that product judgment moves from a desirable trait, often associated with senior engineers, to an essential skill for engineers generally.

Forward deployed engineers provide his market example of a related role. He reports postings rising **800% over nine months of 2025** and average compensation of **$240,000**, interpreting that pay as recognition of senior engineering judgment. The labels remain unsettled: product engineer is his chosen name for a cluster of responsibilities, rather than a standardized title shared across employers.

This forecast makes software development a broader activity than programming. It also carries an objection Voss raises himself: people discussing AI often conclude that everything can be automated except the part they personally enjoy. Discovering the problem is his favorite part of software work. His bet that it will remain central deserves that qualification; it is a reasoned forecast about missing customer knowledge, not proof that agents can never participate in discovery.

[15:08](https://www.youtube.com/watch?v=kspZP5BgkEU&t=908s) [15:38](https://www.youtube.com/watch?v=kspZP5BgkEU&t=938s)

06 [19:56 ↗](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1196s)

### The old training task is becoming the agent’s task

The traditional junior assignment was a well-specified ticket: implement this behavior, then have a senior engineer explain what needs correcting. Repeated implementation and review helped beginners acquire judgment. Agents now receive that same kind of assignment. If employers stop hiring people for those tickets, they also remove a route by which people learned to become the senior engineers they still need.

Voss says employment fell for software developers aged **22–25** and rose for those aged **41–49**. His [companion analysis](https://seldo.com/posts/ai-has-torched-the-market-for-junior-programmers/) charts US software developer employment in ADP payroll data, indexed to October 2022 = 1.0 for each age group. The younger group falls below its baseline while the older group rises above it. Employment counts alone cannot tell us how hiring changed or how much AI contributed. Voss’s concern is how new engineers will acquire the judgment employers value in experienced ones.

![A line chart shows how US software developer employment changed for different age groups.](https://ai.engineer/api/talk-essay-media/a2d3bf768dd3d6250d551b834d6c49f17ebfcc6544b59bf88879494a85f4155d)

In the payroll data Voss cites, US software developer employment for ages 22–25 fell 19% from its peak. The line for ages 41–49 rose over the same period.

Existing product training programs suggest a possible shape for the replacement, but Voss argues that their scale is inadequate. He describes Google’s Associate Product Manager program as producing about **50 people a year**, estimates about **1,000 annually** across comparable programs, and calls for at least **10,000**. The demand figure is his estimate of what the transition requires. The mismatch he wants leaders to address is deliberate training in customer understanding versus the much larger pipeline that previously learned judgment through programming work.

His proposed exercise returns to the bakery: sit with a baker for a week and come back with a specification. Data structures and React teach useful implementation skills, but that assignment trains someone to discover and express a business problem. Voss points to IBM redesigning entry-level roles around customer conversations and specifications as an example of the direction. Engineering leaders should build such learning into real jobs, rather than wait for product judgment to appear as an accidental byproduct of the old apprenticeship.

[19:56](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1196s) [20:11](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1211s)

07 [22:57 ↗](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1377s)

### Loving the craft does not mean loving the replacement job

Some programmers chose the profession for a clean abstraction, a stubborn bug finally yielding, or the pleasure of making a machine obey. Interviewing a baker is a different attraction. A forecast of more software and more developers does not compensate someone whose preferred work becomes a smaller part of the paid job. Voss treats that as a real loss and offers no easy consolation.

For some people, though, the satisfying moment may have come just before the typing: when a vague problem resolved into a repeatable system in their head. That activity remains central to his product engineer. Programming as a craft can also survive independently of its market position, as woodworking survived furniture factories. His analogy separates the desire to keep making things from the question of which tasks employers will pay large salaries to perform.

The transition could still be ugly. Tools are arriving after the load they must handle, and replacement training is arriving after the junior ladder has weakened. Voss looks to compilers, frameworks, and open source as earlier changes that removed large amounts of typing while expanding what software developers could accomplish. His ten-year prediction is a larger profession with comparable pay, organized mostly around product engineering. It remains conditional on the automation and demand assumptions that opened the argument.

[22:57](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1377s) [23:27](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1407s)

08 [24:58 ↗](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1498s)

### Make quality explicit, then measure what ships

The immediate recommendations concern where to spend human attention and how to make automated work verifiable:

- **Identify code with a high blast radius.** Write down which changes can cause widespread harm and concentrate human review there as automated review improves. This is the direction Voss recommends preparing for; his earlier failure examples explain why it cannot rest on assuming current agents always get changes right.
- **Delegate work that is cheap to verify.** Ask how to determine automatically whether an output is good, then give that check to the agent. A clear success test can support repeated automated attempts without requiring a person to inspect each one from scratch.
- **Express expert judgment in specs, rubrics, and evals.** Turn criteria that live in experienced people’s heads into artifacts that agents can use to build and assess the result.

The measurements should follow the outcome rather than celebrate generation. Track how much software actually ships, how often review comments lead to action, and the gap between passing tests and earning a maintainer’s approval. Each answers a different question: is work getting delivered, are review findings useful enough to change the code, and are automated checks capturing the acceptance criteria that matter? A 741% increase in code output cannot answer those questions.

“The last reviewer is production.” Deployed behavior encounters conditions that earlier checks missed. Voss describes another model grading that behavior as an eval, extending quality assessment beyond the pull request. This makes the definition of good operational: it must be useful for judging what the system actually does, as well as what its tests say it can do.

The product engineer’s work is to turn a sense of the problem into a specification precise enough for agents to build from, while keeping the result connected to the people who need it. Finding those needs, writing down what good means, and making something people like are the responsibilities Voss expects to spread across engineering. His closing line gives the forecast its bluntest form: “We are all product engineers now.”

### Resources

#### Further reading

- [AI has torched the market for junior programmers](https://seldo.com/posts/ai-has-torched-the-market-for-junior-programmers/) Article 2026-07-04
	Voss’s companion analysis develops the age-based employment comparison, discusses alternative explanations, and links its labor-market sources and data.
- [LLM Evaluation Basics](https://courses.arize.com/l/pdp/llm-evaluation-basics) Reference
	An introductory course on evaluating language-model applications.
- [Ship Real Agents: Hands-on evals for agentic applications](https://slides.com/seldo/ship-real-agents) Reference
	Voss’s workshop slides on evaluations for agentic applications.

#### Related talks

- [The Death of the Code Review: What the Data Actually Says — Laurie Voss, Arize AI](https://ai.engineer/talks/_mi3alkqy4s-death-code-review-what-data-actually-says)
	Voss refers listeners to his earlier talk for a closer look at the code-review bottleneck.
- [Building Self-Learning Loops for Your Agent — Fuad Ali, Arize AI](https://ai.engineer/talks/fnuNVFgLjHA-building-self-learning-loops-your-agent-fuad)

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=kspZP5BgkEU&t=12s) My name is Laurie. I'm Head of Developer Relations at Arize AI. Uh, in a former life, I co-founded npm Inc., so some of may, some of you may remember me from JavaScript days. Uh, but these days, I think about AI agents and, uh, in this case, what they are doing to our jobs. Uh, so a little bit over three years ago, um, uh, swyx wrote an essay called The Rise of the AI Engineer. Uh, and his argument was that when it comes to shipping AI products, you want, uh, engineers, not researchers. I think that

[0:42](https://www.youtube.com/watch?v=kspZP5BgkEU&t=42s) is a message that resonated with everybody, especially the people who come to this conference. Uh, and so he created the job title of the AI engineer, and companies since then have been hiring for it. Um, and part of what I'm here to do, today to do is to convince you, uh, that he did not in fact go far enough. Uh, there's not just an AI engineer revolution happening. There is a revolution happening to every kind of engineer. Um, all engineering jobs are being replaced

[1:12](https://www.youtube.com/watch?v=kspZP5BgkEU&t=72s) by a new type of job, and not everybody is going to be happy to get that news. Um, the underlying change that kicked all of this off is that agents have made writing code basically free. Like you pay for the tokens, but relative to the cost of the time it used to take you, uh, it is basically free. Um, everything that comes after writing the code did not become free at the same time. So the, the bottleneck moved from writing code is really slow and all of this other stuff happens at roughly the same speed

[1:42](https://www.youtube.com/watch?v=kspZP5BgkEU&t=102s) to writing code is super fast, uh, and now we get stuck behind new things. So the first... The thing it's stuck behind right this second, like this month, is code review. Um, uh, but my thesis is that it's not going to stop there. We are going to figure out how to automate code review. We are going to make, uh, code review move at the speed of agents, and then we are going to run into another bottleneck and another bottleneck and another bottleneck, and at some point, we're going to stop. We're going to hit one that we can't get

[2:12](https://www.youtube.com/watch?v=kspZP5BgkEU&t=132s) past. Uh, and that is what is going to be left for the humans to do. Whatever the bottleneck is that we can't get agents past. So I'm making a bet that I can think of a thing that agents reliably are not going to be able to do. Uh, and then once we've come to that bottleneck, we're going to have to figure out how do we train the next generation of engineers to be able to do that job, because we're not training them to do that job right now. So a quick warning/apology. I have 18

[2:41](https://www.youtube.com/watch?v=kspZP5BgkEU&t=161s) minutes because that is how long swyx gives for talks. Uh, and I have a really big pile of data. I did a ton of research for this, uh, and I don't have time to give it all to you. I don't have time to, like, quote my sources and do all of that stuff. So I'm just gonna throw numbers at you with a bunch of citations on the slides, and I'm just going to have to sort of ask you to trust me, bro.

[3:03](https://www.youtube.com/watch?v=kspZP5BgkEU&t=183s) Uh, uh, so developers who switch on autonomous coding agents write seven hundred and forty-one percent more code, eight times as much, uh, and but they ship only thirty percent faster. Like thirty percent faster is not nothing. Thirty percent faster is amazing. We are shipping a lot more code than we used to. But given that we're writing eight times more code, only a third more actual shipping is kind of bad, right? It means that we're stuck somewhere. Uh, and where we're stuck is code review. Um, and the reason that we're stuck is because

[3:33](https://www.youtube.com/watch?v=kspZP5BgkEU&t=213s) humans can't just review faster. Uh, there is an enormous study done by Cisco twenty years ago about how fast you can do code review and how accurately you can do code review. Um, and it turns out that humans' ability to, like, parse what's going on in code falls off radically after about four hundred and fifty lines of code per hour. So if you've produced a ten thousand line diff with your agent, it would take you like a week to

[4:03](https://www.youtube.com/watch?v=kspZP5BgkEU&t=243s) reasonably review that code. And the answer is that nobody's actually doing that, right? 'Cause we're all throwing ten thousand diffs around willy-nilly these days. Um, so I did a whole talk about this phenomenon at a previous AIE, and that talk is called The Death of the Code Review. And if you want all of the information about the death of the code review, you can watch that talk. Um, but the problem facing us right now, uh, which is not the same as the problem I'm trying to t-solve with this, overall with this talk, is that the cost of producing plausible

[4:32](https://www.youtube.com/watch?v=kspZP5BgkEU&t=272s) code has collapsed while the cost of knowing whether to trust that code has stayed exactly the same. Um, so the obvious review... move right now is to make the machines do the review, like I said, and that is already happening. Um, GitHub's Copilot, uh, does more than one in five of the code reviews on GitHub as of last month. Uh, you can, if you want to, opt in to let, uh, Copilot be the final reviewer before something goes to, uh, production. You can make it have the approval

[5:02](https://www.youtube.com/watch?v=kspZP5BgkEU&t=302s) power if you want to, which is crazy. I don't know who's turning on that option, but you can do it if you want to. Um, OpenAI says that at, at OpenAI, humans may review their pull requests but aren't required to. Um, but the problem is that the machine reviewers aren't very good yet. Uh, the data says that there's, uh, the data that I found put four AI reviewers through their paces, and they all found a bunch of bugs, but none of the same bugs. They did not agree on any

[5:31](https://www.youtube.com/watch?v=kspZP5BgkEU&t=331s) individual bug. Uh, they all found actual issues in the code. They all found different issues in the code. Um, so they're worth running, but if you are serious about this, you're never gonna run just one of them, uh, because they are not reliable enough yet. Um, and there are some people who, uh, went all the way. They were like, "I'm just not gonna review the code anymore. I'm just gonna assume my agent has one-shotted this perfectly." Um, Dexter Horthy, who is here, I don't know if he's in the audience, probably not,

[6:01](https://www.youtube.com/watch?v=kspZP5BgkEU&t=361s) um, uh, he spent six months telling people not to read the code, and then after that six months, he got on stage and said, "Nope, I was wrong. You can't actually, uh, skip code review entirely. We tried that. It was a disaster. We had to rip and replace whole systems." Uh, that's not an option. The agents are not good enough. They're not one-shotting the code. Um, Amazon had a run of outages, uh, that they did post-mortems on and decided that it was because their coding agent had produced a bunch of slop and they'd just released it

[6:31](https://www.youtube.com/watch?v=kspZP5BgkEU&t=391s) into the wild without thinking. Uh, and so now they don't let them do that anymore. Uh, senior engineers must sign off on code reviews at Amazon. Um, and Anthropic published a post-mortem, uh, on bugs that had got past every reviewer that they had, both human and machine. So the problem is that the automations that we've built so far to check whether our code is good enough are not themselves good enough. Um, Claude Fable 5 passes the tests, uh, on 80% of a standard coding benchmark. Um, and cog-

[7:01](https://www.youtube.com/watch?v=kspZP5BgkEU&t=421s) so Cognition, the makers of Devin, um, they built a benchmark that asks a different question, which is not, does it pass the tests? The question is, would you, as the reviewer, as the maintainer of this repo, merge this PR? And if you ask that question instead, the pass rate falls from 87%, uh, to 54%, um, because there's a lot of extra information that goes into deciding whether you would merge it. There's code style, there's side effects, there's

[7:31](https://www.youtube.com/watch?v=kspZP5BgkEU&t=451s) external systems, there's history that is not encoded into the code base. It is encoded into the brain of the maintainer. Um, so what the maintainer is adding, what the maintainer is demonstrably adding, is something that we haven't given the agents yet. There is information they don't have. There is a skill they don't have. Um, and it is the sense of what good means. That is what we are... That is what the agents don't have yet. Uh, and that is a critical insight that I'm gonna come back to.

[8:01](https://www.youtube.com/watch?v=kspZP5BgkEU&t=481s) Um, Eliyahu Goldratt, if I'm pronouncing that correctly, was a physicist who became a management guru, and in 1984, he wrote a, a novel about running a factory.  Does that sound like an interesting novel to you? Um, it is called The Goal. Um, and his big idea was the theory of constraints. Uh, every system has one bottleneck, and speeding things up does not work unless the thing that you are speeding up is the bottleneck. Uh, that is our problem with code review. Uh, we've sped up the code, and we have

[8:31](https://www.youtube.com/watch?v=kspZP5BgkEU&t=511s) not sped up the review. Um, his second idea is the one that matters today, which is that when you fix the bottleneck, it doesn't go away. It just moves and finds another bottleneck to pile up against. Um, so let's assume, despite everything that I've said about how bad the code reviewers are right now, that we figure that out, that we get automated code review to a higher standard, and we move that bottleneck. What is the next bottleneck, uh, that it is going to run into? Um, if we figure out review,

[9:01](https://www.youtube.com/watch?v=kspZP5BgkEU&t=541s) the next bottleneck is probably gonna be operations. How do I deploy this thing? How do I scale it up? Uh, and then you're probably gonna run into security. How do I make this thing safe at scale? Uh, how do I make sure that this thing is private? How do I make sure that it's not radically going off the rails? Uh, but I'm gonna make... And this is the big leap that I'm making in this talk. I'm going to assume we figure those things out as well, because those things are very heavily solved

[9:31](https://www.youtube.com/watch?v=kspZP5BgkEU&t=571s) by humans. There's an enormous amount of data out there about them. If we can figure out how to do operations, how to do scaling, how to do security using progressively more advanced agents, what is it that we are left to do? Like, what is the role of a human in that situation? Um, it's also... It's a big question, and it's also a long-term question. I'm not telling you what is gonna happen in the next 12 months. In the next 12 months, I think we'll probably make some real progress on code reviews. I do not think 12

[10:01](https://www.youtube.com/watch?v=kspZP5BgkEU&t=601s) months from now we will have sorted out operations and scaling and security. I think that is going to take somewhere between five and 10 years to get done, uh, despite people who are like, "AGI 2027." No, we're gonna slowly iterate on this stuff. Um,

[10:19](https://www.youtube.com/watch?v=kspZP5BgkEU&t=619s) but the other assumption that you need to make for my... for my thesis to be correct is that the amount of software that we need is effectively infinite, and I feel that one is a much easier case to make. Think of every website you've ever run into, uh, in the world in production, and it's probably pretty bad. Uh, and the reason it's bad is not because we don't know how to make really great websites. The problem is that there's not enough people to make all of the websites good. Every time you run into a terrible website at your hairdresser or the government or, like, you know, your

[10:49](https://www.youtube.com/watch?v=kspZP5BgkEU&t=649s) bank, like, it's not because there's not somebody who knows how to make that website good. It's because, A, it's very expensive to make it good, and B, the people who are doing that are busy doing other things, uh, you know, probably shipping AI agents. Um, so assume that we can make as much software as we want basically for free and that the appetite for making software is essentially infinite. That is a wonderful situation in which to be in.  We've got infinite demand and also suddenly infinite supply. Uh,

[11:20](https://www.youtube.com/watch?v=kspZP5BgkEU&t=680s) where does the bottleneck end up? What do we think the agents are not going to eat? Um, to try and figure that out, I split up the job of software development into as many pieces as I could think of, and I sorted them by how soon the agents, uh, get to them. Uh, writing code is already collapsed. Reviewing and maintaining code is going soon. Um, shipping to production and scaling are next on the chopping block, although there isn't a lot of data there yet. Uh, and then there's the stuff that I think is probably safe, which is deciding what to build, uh, defining

[11:50](https://www.youtube.com/watch?v=kspZP5BgkEU&t=710s) what good means and finally making it delightful. What's left is finding out what people actually want. Every piece of software is a formalization of something that a human wanted to get done. Uh, so if a customer tells you, "I need to con- to keep track of my orders," there are 10,000 pieces of software that- Keep track of your orders. That's what they do. Uh, but only one of those, if you're lucky, is good if the thing that you're doing

[12:20](https://www.youtube.com/watch?v=kspZP5BgkEU&t=740s) is you're running a bakery. If you're running, like, an auto parts store, that's going to be different. If you are running, uh, you know, a, a giant manufacturing concern, it's going to be completely different. The... That requirement is not sufficient. The whole job is figuring out what exactly do you mean when you say that you want to keep track of your orders. What does that mean for your business? What does it have to do? How does that work? Uh, and that knowledge isn't in the training data. It isn't in the weights. It is in the mind of the person who runs that

[12:49](https://www.youtube.com/watch?v=kspZP5BgkEU&t=769s) business, and the only way to get it out is by flapping your meat parts at them and having them flap their meat parts back. Like, you have to talk to them. That is the only way to get the information out. Um, and that work has a very important property, which is that it doesn't transfer. Uh, if you think about what good means for, like, a calendar app and what good means for a scheduling app, those are solving almost the same problem, right? Like, a calendar app and a scheduling app, but they're completely different pieces of software. They have totally different requirements and a totally

[13:19](https://www.youtube.com/watch?v=kspZP5BgkEU&t=799s) different definition of good even though those two use cases are so close together, and we have a zillion use cases. Um, any time that you've used software that has a zillion configuration options and it still doesn't do what you need... I'm looking at you, Jira. Uh, like, that is the problem you're running into of software that is trying to do everything and still failing at it. Um, so the bottleneck moves to describing the problem and defining what it means to

[13:49](https://www.youtube.com/watch?v=kspZP5BgkEU&t=829s) have solved the problem, and my big bet for this talk and for the next 10 years is that is where it stays. Uh, Fred Brooks, who ran IBM System/360 project and wrote, uh, The Mythical Man-Month, uh, he wrote about this in 1986. He split the difficulty of software into two kinds. Accidental complexity is the difficulty of the tools or the languages, the typing, the syntax, and then there's the essential complexity, which is the pro- difficulty of the problem itself. Uh, and he predicted that no single tool would make

[14:19](https://www.youtube.com/watch?v=kspZP5BgkEU&t=859s) us 10 times more productive because the essential part is the hard part. Uh, and Brooks' prediction is looking pretty solid because we made code eight times faster, and we still didn't get very much faster at shipping because the hard part is the essential part. Um, Sean Grove from OpenAI made the same point, uh, two years ago. Uh... No, sorry, a year ago. Uh, what year is it? Um, he said that code is a lossy projection of the specification, and whoever writes the spec, if it's a PM or a lawmaker or an engineer or a

[14:49](https://www.youtube.com/watch?v=kspZP5BgkEU&t=889s) marketer, they become the programmer. Uh, and so writing down what good means is where the value is now. Uh, I'm beginning to run out  of time because I, uh, haven't timed this well. Um,

[15:08](https://www.youtube.com/watch?v=kspZP5BgkEU&t=908s) anything that you can verify cheaply, you can train against until you beat it if you're a model maker. Uh, so, uh, Cognition tried to write down, because of their benchmark, about what, what it counts to merge something. Does it... You know, is, is this code mergeable? They were like, "Let's see if we can figure out a benchmark that defines what mergeable really means. Let's see if we can get all of that other information into the benchmark, and then we can train a model on it." Um, uh, Cursor's reviewer Bugbot

[15:38](https://www.youtube.com/watch?v=kspZP5BgkEU&t=938s) turns every thumbs down that you, that your team gives it into a rule, and they have, like, 44,000 rules now. Uh, so the moment the maintainer takes knowledge out of their brain and puts it somewhere written down that a model can train on it, uh, the bottleneck moves again. That is why I think security can go. That is why I think operations can go. I think we can write those things down eventually even though we haven't done it yet. Uh, Andrew Ng, the co-founder of Google Brain and Corsora-

[16:08](https://www.youtube.com/watch?v=kspZP5BgkEU&t=968s) Coursera, says that one of his teams proposed having twice as many product managers as engineers. Uh, and he said that that was a first in his life, uh, but his answer since then hasn't been hire more PMs. It's to blur the jobs together. H- in his words, "When an engineer understands users and can make decisions on what to build and build it directly, uh, they can execute incredibly quickly," and that is where I think we are beginning to hit on the answer. Uh, in the 1960s, there's w- there was a job called the systems analyst.

[16:38](https://www.youtube.com/watch?v=kspZP5BgkEU&t=998s) Their job was not to write code. Their job was to talk to the business and find out what the problem was. Uh, then that analyst turned into something that we call a product manager today, and we've had two professions, uh, where there used to be one and a half. I think what is happening is they are collapsing back into one. We are going back to the '60s. So, that is not an AI engineer. They're not just building AI. They're not just building with AI. They are building everything. They are building all software.

[17:08](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1028s) Uh, and I've decided to call this job the product engineer. This is somebody who finds out what people need, defines what good looks like, and ships it, uh, with agents doing the typing. Um, Gergely Orosz, whose name I have probably butchered, he writes The Pragmatic Engineer newsletter. He described the product-minded engineer back in 2019 as a nice trait for an engineer to have, and what I'm saying now is it has gone from nice to essential. It has gone from the, uh... from

[17:38](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1058s) a, a skill that senior engineers used to have to a skill that every engineer has to have if they are going to be an engineer. Um, and you can see the market already paying for this. Forward deployed engineers, who look very much like product engineers, uh, job postings for them rose 800% in nine months of 2025. They are everywhere. Everybody is trying to hire them. Who in this room is trying to hire a forward deployed engineer? Show of hands.

[18:08](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1088s) Okay. Well, more... I was expecting more hands. Oh, well.

[18:13](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1093s) So, uh, the average comp for a forward deployed, forward deployed engineer, by the way, is $240,000, uh, which is to say that it pays like a senior engineer because it is a senior engineer. It's a very useful kind of engineer. Um, but nobody agrees on what to call it yet. There are like a thousand different job titles for this thing that I am describing and have decided arbitrarily to call the product engineer. Um, and probably at this point, some of you are thinking, "That isn't programming," and you are correct.

[18:43](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1123s) It is not programming. The programming is being done by an agent. It is, however, recognizably still software development, and we are going to have to wrap our minds around the idea that being a software developer and being a programmer have become divorced, uh, in 2026. Um, and when I say stuff like, "Well, I think the hard part is deciding what good is," I realize that I'm falling into a trap that lots of people in AI land fall into, which is all of the

[19:13](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1153s) parts, everything about everything can be automated by AI except the thing that I'm good at, because that's too hard. I heard a VC say that the other day and  I was like, "Buddy."  Uh-

[19:25](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1165s) Like what?

[19:26](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1166s) Like, no, no. Someone is gonna automate your job any day now. Um, uh, so you have to take this with a grain of salt. Am I, am I just thinking that the thing that I enjoy about software development, which is figuring out what the problem is, is the hard part of software? You can tell me if I'm wrong. Um, but say you believe me so far. Programming goes to zero, product engineering goes to infinity. That brings us to a new and important problem, which is junior developers,

[19:56](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1196s) because the way we used to train a junior developer is we used to give them very well-specified tickets that said, "Write this software this way in particular and then give it to me so that I can tell you all the ways that you were wrong."

[20:11](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1211s) Uh, and that is gone because that's what we do with the, that's what we do with the coding agents now. We say, "Write this thing and then I'll tell you how you're wrong," and then we have a conversation with them. Uh, and there's... That is not a job that we need a human to do anymore. But we still need an enormous number of  forward deployed engineers or, uh, product engineers, and we have to get them from somewhere. We can't just abandon the current generation of new developers who've showed up and said, "How do I do this stuff?" And we're like, "I don't know,

[20:41](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1241s) because I don't know what your job is anymore." Uh, this is not a theoretical future. This is an actual graph of labor statistics since January 2023. It is sorted by age. The red line is engineers aged 22 to 25. Their employment is collapsing. We are not hiring junior engineers. This is not a thing that I think is gonna happen. This is a thing that's been happening for two years. Job market sucks for them. Meanwhile, the job for en- older engineers, 41 to 49, has gone way up because

[21:11](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1271s) senior engineers are still super valuable, more valuable than before. But junior engineers are being screwed, and we need to fix that as a profession. Uh, so if we're going to reap the benefits of a world where we 10Xed code output and figured out the rest of the software supply chain and figured out what humans need to do, uh, then we are gonna need a lot of people to do that. I said that the demand for this software is going to infinity. We need infinity people. Where are we gonna get them? Uh, we've been creating them accidentally so far, and we need to figure

[21:41](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1301s) out a way to do them on purpose. Google has a product... Uh, has a program called the Associate Product Manager program, which churns out people that look very much like product engineers. They churn out 50 of them per year. We need 10,000 of them per year. Even if you look at all of the other pro- all of the other companies that have something, a program like Google's APM, it's been extensively copied, they're only churning out about 1,000 people a year, and we need 10 times that number at minimum, uh, to keep up with demand.

[22:11](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1331s) Uh, universities teach data structures. Boot camps teach React. Nobody teaches go sit with a baker for a week and come back with a spec, and that is the person that we need. Um, so if you lead an engineering team, you're going to have to grow them on purpose. Uh, IBM is already redesigning its entry-level role around talking to customers and writing specs instead of programming. Um, you're gonna have to figure out how to do that for yourself. You're going to have to figure out how do you train product people. Uh, and you're going to have to do it very quickly

[22:41](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1361s) because the time we should have started was two years ago and there's a whole cohort of very sad, unemployed juniors right now who have this problem, and we are not hiring them, and we need to do something about that or we are going to be screwed, and not just them. Uh,

[22:57](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1377s) so if all of that happens, there's one big thing that I don't want to just gloss over or hand wave away, which is a lot of people got into programming because they love the craft. They love a clean abstraction, the feeling of a hard bug finally giving up, uh, making a machine do exactly what you told it to do. They did not sign up to interview bakers about what they want in their lives. Like, that is not the job that they signed up for. Um, and they are gonna hate this. They already hate this. They are

[23:27](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1407s) complaining about it very loudly. I have no consolation prize for them. Um, but, uh, I do have an observation, which is that for a lot of people who think they love the typing, maybe what you loved was the moment just before you started typing when you figured out the problem. That, that part doesn't go away. That part is still there. That creative spark when you're like, "I know how to make this into a repeatable system that glows in my brain," that's not going away. Uh,

[23:57](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1437s) and the craft of programming will survive, uh, in the same way that, like, woodworking survived the furniture factory. Like, programmers program the way that singers sing, right? They s- do it in an empty room with nobody watching just because they love it, and that won't go away. You can still do that. Um, it just won't be the thing that people pay you hundreds of thousands of dollars every year to do. Um, so here's my prediction. The next 10 years are gonna be ugly. The last two years have been ugly. Um, the load of this

[24:27](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1467s) stuff is arriving before the tools are ready. The junior le- ladder is gone before we have figured out how to train more juniors. Uh, and a lot of people who love the craft are going to have to decide if they love the job that is replacing it. Um, but this has happened before. Compilers, and then frameworks, and then open source each made a generation's worth of typing before them, uh, unnecessary. And each time, we came out of it with more software developers. We just changed what software development meant. Uh, and I think that's going to happen again.

[24:58](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1498s) Uh, in 10 years' time, we will get a profession that is bigger than today's, pays about as well, and is mostly shaped like product engineering. That is the case that I'm making for you today. But that is a whole lot of high-level predictions, and I hate those. What does this mean for real? What should you actually do with this today? Uh, first, be prepared for a world in which humans are barely involved in the production of code. So write down your high blast radius code and make that be the only thing that you are reviewing anymore, because the rest of it, your automatic

[25:28](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1528s) reviewers are going to get done. Uh, then delegate that's... everything that's cheap to verify. Spend a lot of time thinking about, "How would I build an automatic way of telling whether this thing, whatever that thing is, is good or not?" And then feed that to your agent instead of trying to figure out the review process. Uh, and finally, put your best people's judgment into specs and rubrics and evals. You knew I, the Arize guy, was gonna say evals at some point. Uh, get stuff that exists only in people's heads into

[25:58](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1558s) code. That is your job as a produ- product engineer. It is turning the sense of the problem into a spec of the problem so that the agents can build it for us. Uh, and measure the right thing. 741% more code was never the point. Measure how much stuff you are actually shipping. Uh, measure how often your reviewers' comments get acted on. Measure the gap between the tests passed and a maintainer would merge this. Uh, and remember that the last reviewer is production. Watching what it does there with another model

[26:28](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1588s) grading it, that is an eval. I'm not going to pitch Arize. That's just what we do, and that's why we're so popular right now. Uh, and I'll leave it at that. Um, three years ago, swyx wrote about the rise of the AI engineer, which is engineers learning to build with models, and the rise of the product engineer is about what's left when the models do the building. Uh, finding out what people need, writing down what good means, and making it something people like, that is the job now. It is going to be the job for everyone in this room, whether we like it or not.

[26:58](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1618s) We are all product engineers now. Thank you so much for your time and attention.
