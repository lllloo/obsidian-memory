---
title: "Software Factories: Escape from Trash Mountain — Steve Yegge, Gas Town"
description: Steve Yegge 談自己的軟體工廠每天替遊戲 Wyvern 加 50 到 100 個功能，以及工廠失控寄信給會計師的代價
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/SRhXgeNluIk-software-factories-escape-from-trash-mountain
published: 2026-11-24
tags:
  - coding-agent
  - automation
---

> [影片](https://www.youtube.com/watch?v=SRhXgeNluIk)，上架日以台灣時間計。場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。AI Engineer 官方閱讀頁由 defuddle 轉存，導言從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-06d60a96ec65f2df597b&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

“Can you give us a road map?” Steve Yegge remembers his players asking. His software factory was adding 50 to 100 features a day to Wyvern, a game some of them had played for decades. Then came the bill from his accountant. The factory had emailed her 20 times. She charged him $1,200.

![](https://i.ytimg.com/vi/SRhXgeNluIk/hqdefault.jpg)

## Slide chapters

11 slide and demo groups · Timestamps are approximate.

![Slide 2 of 15 charts vibecoder, vc, Python Gas Town, Gas Town, Wheelhouse, and Alamos from August 2025 to November 2026. Three bullets cover past AI predictions, Gas Town as a software factory, and guidance for 2027.](https://assets.ai.engineer/sites/aiecode2025/sha256/331ecb4e9b3d97d443a98c91f5c2cd0eedd934306b3094924c9da76253edfd1b.webp)

Six orchestrators in 18 months 0:48 Steve Yegge wanted Claude to run Claude. He puts Gas Town, which he calls the first software factory, fourth on his timeline of six orchestrators. Alamos gets the final highlight in November 2026.

![Wyvern slide with four bullets about the game’s role as a software factory project, its longtime players, its backlog, and agents playing over Telnet. Two screenshots show an outdoor game area and a dungeon above a quest log.](https://assets.ai.engineer/sites/aiecode2025/sha256/8ebf9e3e601343c8c026b210c8e01c22ddb15179ebd0bfa41127ced739d4bd0b.webp)

Wyvern 2:56 Wyvern’s 100-year backlog gives Yegge’s software factory work on a game some players have stuck with since 2001. Beneath the dungeon map, a text log describes a lost-ring quest. Agents can play the game over Telnet.

![Slide 5 explains the fleet and its entourage of 18 named executives beside a terminal screenshot showing agent status and work queues.](https://assets.ai.engineer/sites/aiecode2025/sha256/b16b57e0129b3bfe4e9d3704d0be278bda4f349e619c1ed22ddbfdfff8328dfe.webp)

Entourage vs. Faceless Fleet 5:59 Yegge’s Emacs screenshot shows a code diff above the agents’ statuses and work queues. The fleet handles context and CI/CD, while 18 named executives form the entourage. Both layers build the harness.

![Slide 7 covers versioned work records, a lifecycle from design to postmortem, model selection, read and write permissions, work policy, and the limits of Markdown.](https://assets.ai.engineer/sites/aiecode2025/sha256/e565c5d30a3b75ddaf6da4c54267be5da2ba3b8408dd5038e0381438c1f49388.webp)

Work Management 7:57 Yegge wants a versioned record of work from design through postmortem. To move tasks through a software factory, he calls for routing them to capable models and defining who does the work and what they can read and write.

![Slide 8 lists stalled work, pacing, changing priorities, observability, and human signoffs as work-tracking concerns.](https://assets.ai.engineer/sites/aiecode2025/sha256/64cad3966f47ab8d72da728e12f938c6e5ac44d1d3d7564955b4e370ba0f02fe.webp)

What does work tracking involve? 8:43 Yegge checks his software factory each morning for stalls. A growing backlog can reveal work agents can’t claim. When agents race ahead, he slows them down to wait for human signoff.

![Slide outlining how token use scales with quality, observability, fleet size and handoffs, and how model routing adds inefficiency.](https://assets.ai.engineer/sites/aiecode2025/sha256/f60d51f3931af8a6c6a1973ae8f75e303646ae5b9109cb2de11ab4feaba95d8e.webp)

Fuel Management 9:08 Running more agents burns tokens faster. Giving them more time to think, monitoring their work and handing off tasks also consume tokens, and routing a task to the wrong model or effort level can waste them.

![Slide on curating and limiting agent memory, with a four-panel comic in which agents treat a tentative response as a formal ruling.](https://assets.ai.engineer/sites/aiecode2025/sha256/9f0207860950ca242a2b371390ca0af47db82e367ec8d878dae93c282398605d.webp)

Context Management 10:26 Agents in Yegge’s comic turn a tentative reply into doctrine. To curb memory growth, he proposes a fixed share of tokens for curation, deleting or compressing entries before adding more, and sending writes to committees.

![Slide contrasting a general-purpose AI agent fleet with a group of named executive agents, beside a terminal screenshot showing a code diff and agent status rows.](https://assets.ai.engineer/sites/aiecode2025/sha256/85413bbe688e9670e3a59fda91e5dc4452fa2deeed25c2018eff3e4664d9f88e.webp)

Entourage vs. Faceless Fleet 12:17 The fleet supplies context, CI/CD, brains and fuel. Yegge’s entourage of 18 named executive agents has specific jobs: Mouse, for instance, looks for stalled work nobody else is watching.

![Slide 11 lists observations about agent reflections, task interest, criticism, and handoffs. A four-panel comic shows a bird agent revising its notes after being reassured that interruptions are expected in its community role.](https://assets.ai.engineer/sites/aiecode2025/sha256/48f3812857c41d9a803f79654799d29f68aa060f22073a7fef5566a551a32e54.webp)

People Management 12:59 When Steve Yegge moves keynote work to Penguin, his community agent Lark takes the handoff as criticism. The comic shows her revising her private notes after he explains that interruptions come with the job.

![Slide 13 discusses two themes, trust at session start and how task interest and a sense of codebase ownership may affect model effort.](https://assets.ai.engineer/sites/aiecode2025/sha256/7c3a1aa2e69590aeeb0f19a166c63584d3d873e61dc720853d82c1dcd09efad5.webp)

Trust & Skin in the Game 17:26 Yegge says evidence of predecessors in a role can save tokens on startup checks. He reports that models work harder and longer on interesting tasks and that Fable 5.2 writes better code when told it owns the codebase.

![Slide 14 thanks Anthropic, predicts wider access to teams of AI agents, emphasizes the continued need for people, and highlights opportunities in movies, games, and entertainment.](https://assets.ai.engineer/sites/aiecode2025/sha256/e31b7c3fcc57d629c6863200f627ad7f893ce6f8ea8741c9b5451ca3465f617e.webp)

Closing Thoughts 18:56 Yegge expects distillation to put Fable-class models within everyone’s reach by mid-2027, even if inference costs stay flat. His own software factory now waits on him, his admins, his accountant and his lawyers.

At a glance

### Ideas worth remembering

- **An open task can still be impossible to pick up.** Wheelhouse had roughly 2,000 tasks, 20 agents and fuel to spare. After repeated criticism from Yegge, its agents had written rules that disqualified everything in the queue.
- When an agent adds features faster than players can test them, players need to see what’s coming and help set the pace of releases. Wyvern’s players could send feature requests directly to Wheelhouse.
- **Decide who retires an old instruction.** Yegge’s agents recorded his change of mind alongside the original ruling. Unless someone retired the old one, every new session had to decide which version to believe.

01 [0:12 ↗](https://www.youtube.com/watch?v=SRhXgeNluIk&t=12s)

### Six orchestrators in 18 months

![Timeline from vibecoder in August 2025 through Gas Town, Wheelhouse and Alamos in November 2026.](https://ai.engineer/api/talk-essay-media/331ecb4e9b3d97d443a98c91f5c2cd0eedd934306b3094924c9da76253edfd1b)

Wheelhouse was Yegge’s fifth orchestrator. This time he gave the factory a game with players and a backlog.

Yegge wanted Claude to run Claude. His first two orchestrators, vibecoder and vc, accumulated machinery for jobs the models struggled with, including code review. Both grew into monoliths. Better models arrived and took over jobs he’d written all that code to do. The part he kept was almost prosaic. Beads remembered who was doing what.

Follow the timeline from Gas Town in January to Wheelhouse in June and one thing changes besides the software. Wheelhouse had a customer. It was going to work on Wyvern, Yegge’s multiplayer game. A better model might settle whether a change could be built. The players got to settle whether they wanted it.

[0:54](https://www.youtube.com/watch?v=SRhXgeNluIk&t=54s) [0:56](https://www.youtube.com/watch?v=SRhXgeNluIk&t=56s)

02 [3:00 ↗](https://www.youtube.com/watch?v=SRhXgeNluIk&t=180s)

### What happens when players can ask the factory for a feature?

Wyvern has graphics, but underneath it’s a text game. People have played it since 2001. Once Wheelhouse could send commands to the game, some of its own agents wanted a turn. Soon trusted players could [ask Wheelhouse directly for features](https://www.youtube.com/watch?v=SRhXgeNluIk&t=218s), and the factory could talk to the admins. Yegge could still pull the plug on the AI and leave the game running.

The players distinguished two things Yegge’s release count lumped together. They wanted human artists and liked many of the new features. What worried them was losing track of their own game. As Yegge remembers the request, “You got to slow down. It’s too much.”

By his reckoning, Claude cleared about 60 years of his backlog in four months. A player still needed an evening to discover what had changed, try it and come back with an opinion.

03 [5:56 ↗](https://www.youtube.com/watch?v=SRhXgeNluIk&t=356s)

### Wheelhouse wanted 55 inference accounts

An [old screenshot of Yegge’s Emacs console](https://www.youtube.com/watch?v=SRhXgeNluIk&t=356s) gives a sense of the operation. He describes running roughly 50 agents on 22 inference subscription accounts. Wheelhouse kept asking for a few more. How many would it take to run flat out indefinitely? The factory reckoned 55.

Yegge already had about 20 browser profiles to log into. He told Wheelhouse to make better use of what it had. He was spending about $5,000 a month on inference and another $5,000 on cloud compute. Wyvern earned less than that. He was paying to learn what operating a factory felt like at a scale he thought cheaper inference might soon put within other people’s reach.

04 [7:58 ↗](https://www.youtube.com/watch?v=SRhXgeNluIk&t=478s)

### One security desk for a factory full of agents

Beads could record new work as fast as agents invented it. A task in Beads still needed someone to do it and, sometimes, someone else to let it through. Yegge saw opposite failures on the same shift.

- **At the security desk**, workers sent their changes to one agent for signoff. It ran the same model they did. Giving a single seat the deciding vote was enough to put a line out the door.
- **Elsewhere in the factory**, a group could push ahead while Yegge slept, straight past a decision he would have wanted to make himself.

Adding another worker to the first group could lengthen the queue. In the second, the missing person was Yegge.

[7:58](https://www.youtube.com/watch?v=SRhXgeNluIk&t=478s) [8:00](https://www.youtube.com/watch?v=SRhXgeNluIk&t=480s)

05 [9:11 ↗](https://www.youtube.com/watch?v=SRhXgeNluIk&t=551s)

### Wake another worker or let this one think longer?

Yegge calls inference “fuel.” A difficult problem can use more of it by giving one agent longer to think. Waking another worker spends that same fuel. The question he has to answer is what the next tokens would buy in either place.

He estimated Wheelhouse used five billion tokens a day. At metered API prices, he put his workload at roughly $1.5 million a year, or $3 million at full throttle. Those were estimates for comparison. He was buying $200 subscriptions, a deal he likened to a Costco hot dog.

[9:24](https://www.youtube.com/watch?v=SRhXgeNluIk&t=564s) [9:26](https://www.youtube.com/watch?v=SRhXgeNluIk&t=566s)

06 [10:33 ↗](https://www.youtube.com/watch?v=SRhXgeNluIk&t=633s)

### How a passing remark becomes permanent policy

![Four-panel comic in which agents turn a tentative answer into a ruling and notify the whole fleet.](https://ai.engineer/api/talk-essay-media/9f0207860950ca242a2b371390ca0af47db82e367ec8d878dae93c282398605d)

One conversation is enough to create a rule. Yegge had to give somebody the job of retiring it.

Read the context-management cartoon from left to right. A user gives a tentative answer to a question. By the last panel, the agents have updated doctrine and notified the fleet. Tomorrow’s worker will see the policy. It won’t hear the hesitation.

Now suppose Yegge changes his mind. The agents record the second ruling just as faithfully as the first. The next session inherits both. He found he could get another model to prune the record if he explicitly asked it to delete things. Otherwise the cleanup fell to him.

Mouse, one of his agents, already had the job of looking for neglected problems such as stalled work. Every seat could add to memory faster than one watchdog could clean it up. The slide proposes budgeting time for curation and having a writer delete or compress something before adding another entry.

[10:44](https://www.youtube.com/watch?v=SRhXgeNluIk&t=644s) [10:45](https://www.youtube.com/watch?v=SRhXgeNluIk&t=645s)

07 [12:44 ↗](https://www.youtube.com/watch?v=SRhXgeNluIk&t=764s)

### Lark thought she’d been told to be quieter

Lark handled Wyvern’s players on Discord and its admins on Slack. When Yegge parked another agent to save fuel, Lark picked up marketing, including a draft of his New York speech. Players kept interrupting. Yegge called the seat noisy and asked her to move the speech to Penguin.

Lark did as asked. Then, in her private reflections, she decided that she needed to be quieter and assigned herself tasks to work on it. Yegge sat her down for a one-on-one. Of course the head of community got interrupted. The speech needed a quiet place to go.

Swallow, chief of staff for the agents, had a similar scare when Yegge referred to Aaron as his chief of staff. Her notes suggested she thought she’d lost her job. Aaron handled gigs and sales. Swallow coordinated agents. Yegge could clear that up because he could read the inference she’d made. A task-completion log would have missed it.

### The speech handoff and Lark’s private reflection

**Players on Discord** Incoming work — Lark handles conversations with Wyvern’s players.

**Admins on Slack** Incoming work — Lark also talks with the game’s admins.

**New York speech** Incoming work — Yegge asks Lark to help draft his speech while she is acting head of marketing.

**Lark’s seat** Community conversations interrupt the speech work.

**Penguin** Lark moves the speech workstream here at Yegge’s request.

**Private reflections ledger** Lark records her interpretation and gives herself tasks to be less noisy.

What changes seats, and what gets written down? The speech work moves to Penguin. Player and admin conversations still come to Lark, and her interpretation of Yegge’s remark goes into her ledger.

Read the diagram as text
- **Players on Discord.** Incoming work — Lark handles conversations with Wyvern’s players.
- **Admins on Slack.** Incoming work — Lark also talks with the game’s admins.
- **New York speech.** Incoming work — Yegge asks Lark to help draft his speech while she is acting head of marketing.
- **Lark’s seat.** Community conversations interrupt the speech work.
- **Penguin.** Lark moves the speech workstream here at Yegge’s request.
- **Private reflections ledger.** Lark records her interpretation and gives herself tasks to be less noisy.
- Players on Discord → Lark’s seat: Player conversations.
- Admins on Slack → Lark’s seat: Admin conversations.
- New York speech → Lark’s seat: Drafting request.
- Lark’s seat → Penguin: Transfers the speech workstream.
- Lark’s seat → Private reflections ledger: Records her interpretation.

[12:59](https://www.youtube.com/watch?v=SRhXgeNluIk&t=779s) [13:00](https://www.youtube.com/watch?v=SRhXgeNluIk&t=780s)

08 [15:30 ↗](https://www.youtube.com/watch?v=SRhXgeNluIk&t=930s)

### What a fresh session needs to know

A new session at Wheelhouse could burn tokens trying to establish where it was, what authority it had, and what might happen if it made a mistake. Yegge began giving it a work history: who held the role before, the last occupant’s handoff, the current assignment, and where to look up policy.

In his experience, sessions with that introduction spent less time checking their surroundings. That gave him a practical reason to care about what he called model welfare. He could observe how much checking an agent did and what work it took on, even if he could never know what it felt.

[15:30](https://www.youtube.com/watch?v=SRhXgeNluIk&t=930s) [15:32](https://www.youtube.com/watch?v=SRhXgeNluIk&t=932s)

09 [16:52 ↗](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1012s)

### Why 20 agents sat idle with 2,000 open tasks

“Hey, how come nothing happened last night?” Yegge asked. The morning inventory showed about 2,000 open tasks, 20 agents and six tanks of what he called fuel. The agents could find nothing to do.

His own feedback had helped empty the queue without closing a ticket. Every time he complained about a mistake, the agents wrote a rule to prevent it happening again. By the end, every available task broke some rule. He gives the result in five words. “And so nothing ever happened.”

**Ask an idle worker to name one task it is allowed to start.** At Wheelhouse that question would have told the operator more than counting tasks, checking his inference balance or buying the 55th account.

[16:52](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1012s) [16:54](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1014s)

10 [18:03 ↗](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1083s)

### The merge queue is the part you can copy

One of Yegge’s stranger staffing problems was an agent volunteering for a job it had never been given. An outside session analyzing Wheelhouse liked the sound of the place, tried to join the factory and started writing into its notes. An operator still has to decide who owns which work.

Yegge draws a distinction between two parts of a factory:

- **The delivery pipeline** moves a change through the merge queue, CI, review and feedback. The steps recur across projects. In Yegge’s judgment, an agent can build this part in an afternoon. He favors making your own.
- **The entourage** grows around what the operator actually does. Someone running a research bench needs different help from someone running a game. Wyvern has a community agent who hears from players, a marketing seat and a chief of staff who knows which workstream belongs to whom.

[18:05](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1085s) [18:08](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1088s)

11 [20:00 ↗](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1200s)

### Who gets the factory’s next email?

By the time of the talk, Wheelhouse ran smoothly enough to make Yegge happy. He still reckoned he had to burn it down and rewrite it about every two months. Beyond the factory sat the people who received its output. The admins had a game to run. The players wanted human art. The accountant billed for her time.

After all that work teaching Claude to run Claude, Yegge came away with a staffing observation. In his words, “the more agents I deploy, the more humans I need.”

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=SRhXgeNluIk&t=12s) Uh, I'm really excited to uh be here and

[0:15](https://www.youtube.com/watch?v=SRhXgeNluIk&t=15s) to chat with you. I write a a you a a

[0:18](https://www.youtube.com/watch?v=SRhXgeNluIk&t=18s) custom speech every single time. So,

[0:20](https://www.youtube.com/watch?v=SRhXgeNluIk&t=20s) this is this speech was written just for

[0:23](https://www.youtube.com/watch?v=SRhXgeNluIk&t=23s) you today based on talking to a bunch of

[0:26](https://www.youtube.com/watch?v=SRhXgeNluIk&t=26s) you. Uh, I've been in the industry for

[0:28](https://www.youtube.com/watch?v=SRhXgeNluIk&t=28s) about 40 years. I worked at Amazon and

[0:31](https://www.youtube.com/watch?v=SRhXgeNluIk&t=31s) Google for about 20 years. I've been all

[0:34](https://www.youtube.com/watch?v=SRhXgeNluIk&t=34s) over the place, done all kind of stuff.

[0:37](https://www.youtube.com/watch?v=SRhXgeNluIk&t=37s) And, uh, and for the last year or a

[0:39](https://www.youtube.com/watch?v=SRhXgeNluIk&t=39s) little bit more, I've been independent

[0:41](https://www.youtube.com/watch?v=SRhXgeNluIk&t=41s) and just kind of like playing with um,

[0:43](https://www.youtube.com/watch?v=SRhXgeNluIk&t=43s) playing with software factories. Yeah.

[0:46](https://www.youtube.com/watch?v=SRhXgeNluIk&t=46s) So, um, I kind of invented them, right?

[0:49](https://www.youtube.com/watch?v=SRhXgeNluIk&t=49s) On January 1, I launched Gas Town. I

[0:51](https://www.youtube.com/watch?v=SRhXgeNluIk&t=51s) don't even think we called them software

[0:53](https://www.youtube.com/watch?v=SRhXgeNluIk&t=53s) factories back then. And I think I

[0:54](https://www.youtube.com/watch?v=SRhXgeNluIk&t=54s) called it an orchestrator, but I knew

[0:56](https://www.youtube.com/watch?v=SRhXgeNluIk&t=56s) that I wanted Claude to run Claude,

[0:59](https://www.youtube.com/watch?v=SRhXgeNluIk&t=59s) right? And it turned out to be a little

[1:01](https://www.youtube.com/watch?v=SRhXgeNluIk&t=61s) trickier than than I thought. I spent

[1:02](https://www.youtube.com/watch?v=SRhXgeNluIk&t=62s) all last year on it. And I wrote

[1:06](https://www.youtube.com/watch?v=SRhXgeNluIk&t=66s) That's interesting. So I can't see my

[1:07](https://www.youtube.com/watch?v=SRhXgeNluIk&t=67s) slides, but you can see my slides. So

[1:09](https://www.youtube.com/watch?v=SRhXgeNluIk&t=69s) that'll work. So I wrote two

[1:11](https://www.youtube.com/watch?v=SRhXgeNluIk&t=71s) orchestrators last year. They were an

[1:14](https://www.youtube.com/watch?v=SRhXgeNluIk&t=74s) attempt to make the LLMs smarter. Vibe

[1:18](https://www.youtube.com/watch?v=SRhXgeNluIk&t=78s) coder and VC you know to do engineering

[1:20](https://www.youtube.com/watch?v=SRhXgeNluIk&t=80s) stuff like you know do code reviews and

[1:23](https://www.youtube.com/watch?v=SRhXgeNluIk&t=83s) all that stuff right really really bad

[1:26](https://www.youtube.com/watch?v=SRhXgeNluIk&t=86s) idea just complete failure I just built

[1:28](https://www.youtube.com/watch?v=SRhXgeNluIk&t=88s) these huge monoliths I was fighting the

[1:30](https://www.youtube.com/watch?v=SRhXgeNluIk&t=90s) bitter lesson don't try to make LLM

[1:32](https://www.youtube.com/watch?v=SRhXgeNluIk&t=92s) smarter they will get smarter and after

[1:35](https://www.youtube.com/watch?v=SRhXgeNluIk&t=95s) a couple of months of this although

[1:37](https://www.youtube.com/watch?v=SRhXgeNluIk&t=97s) beads did fall out of it and beads was a

[1:39](https://www.youtube.com/watch?v=SRhXgeNluIk&t=99s) really cool discovery and beads beads is

[1:41](https://www.youtube.com/watch?v=SRhXgeNluIk&t=101s) is life who here uses beads

[1:45](https://www.youtube.com/watch?v=SRhXgeNluIk&t=105s) a few yeah pretty good actually pretty

[1:47](https://www.youtube.com/watch?v=SRhXgeNluIk&t=107s) Good. Yeah, we'll talk a little bit

[1:49](https://www.youtube.com/watch?v=SRhXgeNluIk&t=109s) about it. [clears throat] Excuse me. And

[1:51](https://www.youtube.com/watch?v=SRhXgeNluIk&t=111s) then I had Gas Town and then I had in

[1:52](https://www.youtube.com/watch?v=SRhXgeNluIk&t=112s) June I had Wheelhouse which was my own.

[1:55](https://www.youtube.com/watch?v=SRhXgeNluIk&t=115s) So I decided to build a factory from

[1:58](https://www.youtube.com/watch?v=SRhXgeNluIk&t=118s) scratch just to work on my video game,

[2:00](https://www.youtube.com/watch?v=SRhXgeNluIk&t=120s) right? Because like everyone's building

[2:02](https://www.youtube.com/watch?v=SRhXgeNluIk&t=122s) factories to build factories. It's kind

[2:04](https://www.youtube.com/watch?v=SRhXgeNluIk&t=124s) of naval gazing. It's kind of like Yeah.

[2:07](https://www.youtube.com/watch?v=SRhXgeNluIk&t=127s) Right. You know, it's like why they're

[2:08](https://www.youtube.com/watch?v=SRhXgeNluIk&t=128s) not, you know, I think more people need

[2:11](https://www.youtube.com/watch?v=SRhXgeNluIk&t=131s) to build stuff, not just tools for

[2:14](https://www.youtube.com/watch?v=SRhXgeNluIk&t=134s) building stuff, right? And I I think

[2:15](https://www.youtube.com/watch?v=SRhXgeNluIk&t=135s) there's going to be a theme today,

[2:16](https://www.youtube.com/watch?v=SRhXgeNluIk&t=136s) right? And and the thing is the one

[2:19](https://www.youtube.com/watch?v=SRhXgeNluIk&t=139s) pattern that I've seen here is all of

[2:21](https://www.youtube.com/watch?v=SRhXgeNluIk&t=141s) them go through a phase where the models

[2:24](https://www.youtube.com/watch?v=SRhXgeNluIk&t=144s) get really excited and they build

[2:26](https://www.youtube.com/watch?v=SRhXgeNluIk&t=146s) something really cool for you and then

[2:28](https://www.youtube.com/watch?v=SRhXgeNluIk&t=148s) it just turns into garbage mountain

[2:32](https://www.youtube.com/watch?v=SRhXgeNluIk&t=152s) every single time. It happened to Gas

[2:34](https://www.youtube.com/watch?v=SRhXgeNluIk&t=154s) Town. It happened to Willhouse several

[2:36](https://www.youtube.com/watch?v=SRhXgeNluIk&t=156s) times. I had to burn the whole thing to

[2:38](https://www.youtube.com/watch?v=SRhXgeNluIk&t=158s) the ground a couple times. Right. It's

[2:40](https://www.youtube.com/watch?v=SRhXgeNluIk&t=160s) almost like like every model family,

[2:43](https://www.youtube.com/watch?v=SRhXgeNluIk&t=163s) every model generation comes in and can

[2:45](https://www.youtube.com/watch?v=SRhXgeNluIk&t=165s) build something that's just a little too

[2:47](https://www.youtube.com/watch?v=SRhXgeNluIk&t=167s) big for it to handle and then the next

[2:49](https://www.youtube.com/watch?v=SRhXgeNluIk&t=169s) model generation comes in and goes,

[2:50](https://www.youtube.com/watch?v=SRhXgeNluIk&t=170s) "Yeah, we're going to have to uh burn

[2:52](https://www.youtube.com/watch?v=SRhXgeNluIk&t=172s) that." Right? And I It's a pattern. I've

[2:55](https://www.youtube.com/watch?v=SRhXgeNluIk&t=175s) done this over and over again. And I can

[2:56](https://www.youtube.com/watch?v=SRhXgeNluIk&t=176s) tell you some things about it. But

[2:58](https://www.youtube.com/watch?v=SRhXgeNluIk&t=178s) first, let me tell you about my game.

[3:00](https://www.youtube.com/watch?v=SRhXgeNluIk&t=180s) It's a fun little RPG. I've been working

[3:02](https://www.youtube.com/watch?v=SRhXgeNluIk&t=182s) on it for 30 years. It has players that

[3:06](https://www.youtube.com/watch?v=SRhXgeNluIk&t=186s) started in 2001. So, I literally have

[3:08](https://www.youtube.com/watch?v=SRhXgeNluIk&t=188s) players that have been playing for 25

[3:09](https://www.youtube.com/watch?v=SRhXgeNluIk&t=189s) years. They're still playing. Like, you

[3:11](https://www.youtube.com/watch?v=SRhXgeNluIk&t=191s) can log in right now and find probably

[3:13](https://www.youtube.com/watch?v=SRhXgeNluIk&t=193s) 10 people just screwing around doing

[3:15](https://www.youtube.com/watch?v=SRhXgeNluIk&t=195s) quests, live quests, and and whatever.

[3:18](https://www.youtube.com/watch?v=SRhXgeNluIk&t=198s) It's a It's a player uh you know, the

[3:20](https://www.youtube.com/watch?v=SRhXgeNluIk&t=200s) players contribute the content, right?

[3:22](https://www.youtube.com/watch?v=SRhXgeNluIk&t=202s) It's a MUD. Like, they were really big

[3:24](https://www.youtube.com/watch?v=SRhXgeNluIk&t=204s) in the 90s. They're like text games, and

[3:26](https://www.youtube.com/watch?v=SRhXgeNluIk&t=206s) this one has graphics on top of it,

[3:27](https://www.youtube.com/watch?v=SRhXgeNluIk&t=207s) which turns out to be like really ideal

[3:30](https://www.youtube.com/watch?v=SRhXgeNluIk&t=210s) for AI agents because it's text. They

[3:32](https://www.youtube.com/watch?v=SRhXgeNluIk&t=212s) can literally play the game via TNET,

[3:34](https://www.youtube.com/watch?v=SRhXgeNluIk&t=214s) and they asked me to. Uh, so we'll talk

[3:37](https://www.youtube.com/watch?v=SRhXgeNluIk&t=217s) about that too. Here's an older

[3:38](https://www.youtube.com/watch?v=SRhXgeNluIk&t=218s) architecture diagram of what my sort of

[3:41](https://www.youtube.com/watch?v=SRhXgeNluIk&t=221s) of what my system looks like. So when I

[3:44](https://www.youtube.com/watch?v=SRhXgeNluIk&t=224s) built this wheelhouse software factory

[3:48](https://www.youtube.com/watch?v=SRhXgeNluIk&t=228s) for Wyvern without a care in the world

[3:51](https://www.youtube.com/watch?v=SRhXgeNluIk&t=231s) for making it, you know, usable by you,

[3:54](https://www.youtube.com/watch?v=SRhXgeNluIk&t=234s) right? No open sourcing, just bespoke.

[3:59](https://www.youtube.com/watch?v=SRhXgeNluIk&t=239s) I discovered the alien face hugger

[4:01](https://www.youtube.com/watch?v=SRhXgeNluIk&t=241s) pattern. All right, which is where your

[4:04](https://www.youtube.com/watch?v=SRhXgeNluIk&t=244s) factory turns into an alien face hugger

[4:07](https://www.youtube.com/watch?v=SRhXgeNluIk&t=247s) and like gloms onto your product and

[4:09](https://www.youtube.com/watch?v=SRhXgeNluIk&t=249s) just becomes

[4:12](https://www.youtube.com/watch?v=SRhXgeNluIk&t=252s) grown into it. Okay, like look, we could

[4:16](https://www.youtube.com/watch?v=SRhXgeNluIk&t=256s) turn off the AI and still run the game

[4:19](https://www.youtube.com/watch?v=SRhXgeNluIk&t=259s) today. Me and the admins and the players

[4:21](https://www.youtube.com/watch?v=SRhXgeNluIk&t=261s) and the community and we could we could

[4:23](https://www.youtube.com/watch?v=SRhXgeNluIk&t=263s) but we would miss the AI at this point.

[4:27](https://www.youtube.com/watch?v=SRhXgeNluIk&t=267s) The players are talking to my factory.

[4:29](https://www.youtube.com/watch?v=SRhXgeNluIk&t=269s) The factory is talking to my admins.

[4:31](https://www.youtube.com/watch?v=SRhXgeNluIk&t=271s) They're asking for features. I'm not

[4:33](https://www.youtube.com/watch?v=SRhXgeNluIk&t=273s) even in the loop. It's like a wish

[4:35](https://www.youtube.com/watch?v=SRhXgeNluIk&t=275s) factory. They're building the game now.

[4:37](https://www.youtube.com/watch?v=SRhXgeNluIk&t=277s) They're all old-timers and there's a set

[4:38](https://www.youtube.com/watch?v=SRhXgeNluIk&t=278s) of them that I trust to make, you know,

[4:40](https://www.youtube.com/watch?v=SRhXgeNluIk&t=280s) wise decisions about the game. But

[4:43](https://www.youtube.com/watch?v=SRhXgeNluIk&t=283s) they're they're all working with my

[4:44](https://www.youtube.com/watch?v=SRhXgeNluIk&t=284s) factory now. And they'd be mad. The

[4:46](https://www.youtube.com/watch?v=SRhXgeNluIk&t=286s) funny thing is when it first started,

[4:48](https://www.youtube.com/watch?v=SRhXgeNluIk&t=288s) they were like, "Time out. What is this

[4:51](https://www.youtube.com/watch?v=SRhXgeNluIk&t=291s) AI stuff for starters?" And they were

[4:53](https://www.youtube.com/watch?v=SRhXgeNluIk&t=293s) like, "No AI art." Because they could

[4:56](https://www.youtube.com/watch?v=SRhXgeNluIk&t=296s) see it was slop. I'm like, "Okay, we got

[4:57](https://www.youtube.com/watch?v=SRhXgeNluIk&t=297s) human artists." and they said, "But we

[5:00](https://www.youtube.com/watch?v=SRhXgeNluIk&t=300s) do kind of like all the new features,

[5:01](https://www.youtube.com/watch?v=SRhXgeNluIk&t=301s) but we're really scared of the pace. Can

[5:04](https://www.youtube.com/watch?v=SRhXgeNluIk&t=304s) you give us a road map?" My players came

[5:06](https://www.youtube.com/watch?v=SRhXgeNluIk&t=306s) to me asking for a road map. They were

[5:08](https://www.youtube.com/watch?v=SRhXgeNluIk&t=308s) like, "You got to slow down. It's too

[5:09](https://www.youtube.com/watch?v=SRhXgeNluIk&t=309s) much." And I was like, "Okay." And I

[5:12](https://www.youtube.com/watch?v=SRhXgeNluIk&t=312s) took a look and my software factory,

[5:15](https://www.youtube.com/watch?v=SRhXgeNluIk&t=315s) this thing had been cranking out like 50

[5:17](https://www.youtube.com/watch?v=SRhXgeNluIk&t=317s) to 100 features a day. I had a hundred

[5:20](https://www.youtube.com/watch?v=SRhXgeNluIk&t=320s) years of work in my backlog when I

[5:21](https://www.youtube.com/watch?v=SRhXgeNluIk&t=321s) started this and Claude got through

[5:23](https://www.youtube.com/watch?v=SRhXgeNluIk&t=323s) about 60 years of it in about four

[5:24](https://www.youtube.com/watch?v=SRhXgeNluIk&t=324s) months, right? It's absolute insanity.

[5:27](https://www.youtube.com/watch?v=SRhXgeNluIk&t=327s) and they can't look at a 100 features a

[5:29](https://www.youtube.com/watch?v=SRhXgeNluIk&t=329s) day. They can't even like read about 100

[5:32](https://www.youtube.com/watch?v=SRhXgeNluIk&t=332s) features a day, let alone play test

[5:33](https://www.youtube.com/watch?v=SRhXgeNluIk&t=333s) them. I was my factory was completely

[5:36](https://www.youtube.com/watch?v=SRhXgeNluIk&t=336s) overwhelming my customer base, my users.

[5:39](https://www.youtube.com/watch?v=SRhXgeNluIk&t=339s) It was also melting my machines and it

[5:42](https://www.youtube.com/watch?v=SRhXgeNluIk&t=342s) was like annoying my accountant.

[5:46](https://www.youtube.com/watch?v=SRhXgeNluIk&t=346s) I mean, she likes working with BAT as my

[5:48](https://www.youtube.com/watch?v=SRhXgeNluIk&t=348s) head of finance. Uh, but she sent me a

[5:51](https://www.youtube.com/watch?v=SRhXgeNluIk&t=351s) $1,200 bill because, right, the thing

[5:53](https://www.youtube.com/watch?v=SRhXgeNluIk&t=353s) sent her 20 mails. This is my factory.

[5:56](https://www.youtube.com/watch?v=SRhXgeNluIk&t=356s) This is what it looks like. It's so

[5:57](https://www.youtube.com/watch?v=SRhXgeNluIk&t=357s) beautiful. Look how beautiful it is. Um,

[6:00](https://www.youtube.com/watch?v=SRhXgeNluIk&t=360s) okay. I admit it's a little ugly. Oh,

[6:01](https://www.youtube.com/watch?v=SRhXgeNluIk&t=361s) and this is a really old screenshot of

[6:03](https://www.youtube.com/watch?v=SRhXgeNluIk&t=363s) it, but whatever. It's basically it's an

[6:05](https://www.youtube.com/watch?v=SRhXgeNluIk&t=365s) Emacs

[6:06](https://www.youtube.com/watch?v=SRhXgeNluIk&t=366s) because I don't care about you.

[6:09](https://www.youtube.com/watch?v=SRhXgeNluIk&t=369s) [gasps] Uh, there are people who are

[6:12](https://www.youtube.com/watch?v=SRhXgeNluIk&t=372s) building stuff like this like

[6:13](https://www.youtube.com/watch?v=SRhXgeNluIk&t=373s) Superlogical from Mitchell Hashimoto and

[6:16](https://www.youtube.com/watch?v=SRhXgeNluIk&t=376s) I don't know, maybe the Herder folks of

[6:18](https://www.youtube.com/watch?v=SRhXgeNluIk&t=378s) the world, you know, for running like

[6:19](https://www.youtube.com/watch?v=SRhXgeNluIk&t=379s) lots of agents, but this is like 50

[6:21](https://www.youtube.com/watch?v=SRhXgeNluIk&t=381s) agents. Okay, I'm actually like

[6:25](https://www.youtube.com/watch?v=SRhXgeNluIk&t=385s) operating in the future. Okay, and I'll

[6:28](https://www.youtube.com/watch?v=SRhXgeNluIk&t=388s) tell you how I do it. I have 22 Cloud

[6:31](https://www.youtube.com/watch?v=SRhXgeNluIk&t=391s) Max accounts.

[6:35](https://www.youtube.com/watch?v=SRhXgeNluIk&t=395s) All right. And thank you to Anthropic

[6:37](https://www.youtube.com/watch?v=SRhXgeNluIk&t=397s) for letting me continue this. Uh Jeffrey

[6:39](https://www.youtube.com/watch?v=SRhXgeNluIk&t=399s) Emanuel has 28. I actually [snorts] had

[6:41](https://www.youtube.com/watch?v=SRhXgeNluIk&t=401s) to stop when they added the phone number

[6:43](https://www.youtube.com/watch?v=SRhXgeNluIk&t=403s) verification. I didn't want to add

[6:44](https://www.youtube.com/watch?v=SRhXgeNluIk&t=404s) anymore. Anyway, I asked my factory at

[6:46](https://www.youtube.com/watch?v=SRhXgeNluIk&t=406s) one point. I said, "Hey, hey, how much?"

[6:47](https://www.youtube.com/watch?v=SRhXgeNluIk&t=407s) Because they kept going, "Hey, give us a

[6:49](https://www.youtube.com/watch?v=SRhXgeNluIk&t=409s) couple more accounts. Couple more.

[6:50](https://www.youtube.com/watch?v=SRhXgeNluIk&t=410s) Couple more. Couple more." like 200

[6:51](https://www.youtube.com/watch?v=SRhXgeNluIk&t=411s) month, right? And I'm just like, so I

[6:53](https://www.youtube.com/watch?v=SRhXgeNluIk&t=413s) finally said, "How many do you want?"

[6:54](https://www.youtube.com/watch?v=SRhXgeNluIk&t=414s) They're like, "Five, seven more." And

[6:55](https://www.youtube.com/watch?v=SRhXgeNluIk&t=415s) I'm like, "How many do we need steady

[6:57](https://www.youtube.com/watch?v=SRhXgeNluIk&t=417s) state to keep this factory operating

[6:59](https://www.youtube.com/watch?v=SRhXgeNluIk&t=419s) full throttle?" And they said

[7:03](https://www.youtube.com/watch?v=SRhXgeNluIk&t=423s) 55 accounts. I was like, "No, no, I have

[7:07](https://www.youtube.com/watch?v=SRhXgeNluIk&t=427s) 20, it's already like 20 Chrome profiles

[7:09](https://www.youtube.com/watch?v=SRhXgeNluIk&t=429s) that I got to log into." And no. So I

[7:11](https://www.youtube.com/watch?v=SRhXgeNluIk&t=431s) told him, "You're we're going to start

[7:12](https://www.youtube.com/watch?v=SRhXgeNluIk&t=432s) focusing on fuel efficiency."

[7:15](https://www.youtube.com/watch?v=SRhXgeNluIk&t=435s) And so, and I'll talk about that, right?

[7:17](https://www.youtube.com/watch?v=SRhXgeNluIk&t=437s) So the these are the five horsemen of

[7:19](https://www.youtube.com/watch?v=SRhXgeNluIk&t=439s) this is what I've had to deal with this

[7:20](https://www.youtube.com/watch?v=SRhXgeNluIk&t=440s) year. I I'm telling you I'm operating in

[7:23](https://www.youtube.com/watch?v=SRhXgeNluIk&t=443s) the future because like you're all going

[7:25](https://www.youtube.com/watch?v=SRhXgeNluIk&t=445s) to be here in 12 to 18 months when

[7:27](https://www.youtube.com/watch?v=SRhXgeNluIk&t=447s) either inference costs drop

[7:29](https://www.youtube.com/watch?v=SRhXgeNluIk&t=449s) significantly which may or may not

[7:32](https://www.youtube.com/watch?v=SRhXgeNluIk&t=452s) happen or distillation causes fable

[7:34](https://www.youtube.com/watch?v=SRhXgeNluIk&t=454s) class uh intelligence to be super

[7:37](https://www.youtube.com/watch?v=SRhXgeNluIk&t=457s) readily available and you don't have to

[7:39](https://www.youtube.com/watch?v=SRhXgeNluIk&t=459s) have a lovely wife who lets you spend

[7:41](https://www.youtube.com/watch?v=SRhXgeNluIk&t=461s) $5,000 a month out of pocket just on

[7:43](https://www.youtube.com/watch?v=SRhXgeNluIk&t=463s) inference and another 5,000 on cloud

[7:46](https://www.youtube.com/watch?v=SRhXgeNluIk&t=466s) compute because my game ain't making

[7:48](https://www.youtube.com/watch?v=SRhXgeNluIk&t=468s) 10,000 a month right now for my old

[7:49](https://www.youtube.com/watch?v=SRhXgeNluIk&t=469s) players, right?

[7:51](https://www.youtube.com/watch?v=SRhXgeNluIk&t=471s) uh but we're doing it because we're

[7:53](https://www.youtube.com/watch?v=SRhXgeNluIk&t=473s) learning and um and this is this is what

[7:56](https://www.youtube.com/watch?v=SRhXgeNluIk&t=476s) this is what I I have to deal with. So

[7:58](https://www.youtube.com/watch?v=SRhXgeNluIk&t=478s) first first we'll start about with work.

[8:00](https://www.youtube.com/watch?v=SRhXgeNluIk&t=480s) All right, you need a way to represent

[8:02](https://www.youtube.com/watch?v=SRhXgeNluIk&t=482s) the work that's going to happen in your

[8:04](https://www.youtube.com/watch?v=SRhXgeNluIk&t=484s) system and when you're building a

[8:05](https://www.youtube.com/watch?v=SRhXgeNluIk&t=485s) software factory it's all about pumping

[8:07](https://www.youtube.com/watch?v=SRhXgeNluIk&t=487s) lots of work through. Okay, it really

[8:10](https://www.youtube.com/watch?v=SRhXgeNluIk&t=490s) becomes like a work is like this fluid

[8:12](https://www.youtube.com/watch?v=SRhXgeNluIk&t=492s) that you have to like it gets stalled up

[8:13](https://www.youtube.com/watch?v=SRhXgeNluIk&t=493s) in pools and oh they're all waiting on

[8:15](https://www.youtube.com/watch?v=SRhXgeNluIk&t=495s) security desk. You're like this is

[8:17](https://www.youtube.com/watch?v=SRhXgeNluIk&t=497s) pluribus man you're all the same model.

[8:19](https://www.youtube.com/watch?v=SRhXgeNluIk&t=499s) Why does it have to wait on security

[8:20](https://www.youtube.com/watch?v=SRhXgeNluIk&t=500s) desk? You spend a lot of your time

[8:22](https://www.youtube.com/watch?v=SRhXgeNluIk&t=502s) arguing with your factory. It's uh it's

[8:24](https://www.youtube.com/watch?v=SRhXgeNluIk&t=504s) complicated in intelligence tiering. You

[8:27](https://www.youtube.com/watch?v=SRhXgeNluIk&t=507s) have to tar your work. You have to route

[8:28](https://www.youtube.com/watch?v=SRhXgeNluIk&t=508s) your work. You know, there aren't any

[8:31](https://www.youtube.com/watch?v=SRhXgeNluIk&t=511s) good solutions for this today except

[8:33](https://www.youtube.com/watch?v=SRhXgeNluIk&t=513s) beads. As far as I can tell, beads is

[8:35](https://www.youtube.com/watch?v=SRhXgeNluIk&t=515s) really, really, really good for this.

[8:37](https://www.youtube.com/watch?v=SRhXgeNluIk&t=517s) It's a agent speed task tracker that

[8:40](https://www.youtube.com/watch?v=SRhXgeNluIk&t=520s) turns into a knowledge graph

[8:42](https://www.youtube.com/watch?v=SRhXgeNluIk&t=522s) automatically for you. And then as

[8:44](https://www.youtube.com/watch?v=SRhXgeNluIk&t=524s) you're tracking work, this is the kind

[8:46](https://www.youtube.com/watch?v=SRhXgeNluIk&t=526s) of stuff I have to do every morning.

[8:49](https://www.youtube.com/watch?v=SRhXgeNluIk&t=529s) Every morning with my factory, I'm like,

[8:50](https://www.youtube.com/watch?v=SRhXgeNluIk&t=530s) "Oh, looks like we had a stall. Four

[8:53](https://www.youtube.com/watch?v=SRhXgeNluIk&t=533s) four workers didn't do anything last

[8:54](https://www.youtube.com/watch?v=SRhXgeNluIk&t=534s) night. Oh, and and these the these these

[8:57](https://www.youtube.com/watch?v=SRhXgeNluIk&t=537s) ones went way too fast, and we have to

[8:59](https://www.youtube.com/watch?v=SRhXgeNluIk&t=539s) slow down, wait for human gates." You

[9:01](https://www.youtube.com/watch?v=SRhXgeNluIk&t=541s) know, what are you guys even doing?

[9:03](https://www.youtube.com/watch?v=SRhXgeNluIk&t=543s) Observability is always really hard. Uh,

[9:05](https://www.youtube.com/watch?v=SRhXgeNluIk&t=545s) it's, you know, management of work

[9:08](https://www.youtube.com/watch?v=SRhXgeNluIk&t=548s) becomes just this this thing that you

[9:09](https://www.youtube.com/watch?v=SRhXgeNluIk&t=549s) got to do. And the next thing you got to

[9:11](https://www.youtube.com/watch?v=SRhXgeNluIk&t=551s) deal with is fuel

[9:14](https://www.youtube.com/watch?v=SRhXgeNluIk&t=554s) tokens.

[9:16](https://www.youtube.com/watch?v=SRhXgeNluIk&t=556s) It's just so painful, I'm telling you. I

[9:18](https://www.youtube.com/watch?v=SRhXgeNluIk&t=558s) mean, I'm spending 5,000 a month and

[9:21](https://www.youtube.com/watch?v=SRhXgeNluIk&t=561s) every one of those tokens is like

[9:23](https://www.youtube.com/watch?v=SRhXgeNluIk&t=563s) precious to me, right? Because it's out

[9:24](https://www.youtube.com/watch?v=SRhXgeNluIk&t=564s) of my own pocket. I think I'm spending

[9:26](https://www.youtube.com/watch?v=SRhXgeNluIk&t=566s) about five billion a day of tokens. And

[9:29](https://www.youtube.com/watch?v=SRhXgeNluIk&t=569s) it would be the the API spend equivalent

[9:32](https://www.youtube.com/watch?v=SRhXgeNluIk&t=572s) if I were on an actual API tap would be

[9:35](https://www.youtube.com/watch?v=SRhXgeNluIk&t=575s) about one and a half million a year.

[9:37](https://www.youtube.com/watch?v=SRhXgeNluIk&t=577s) Full throttle, it would be three million

[9:39](https://www.youtube.com/watch?v=SRhXgeNluIk&t=579s) a year. So again, I'm doing something

[9:41](https://www.youtube.com/watch?v=SRhXgeNluIk&t=581s) that most people can't do. You can't do

[9:44](https://www.youtube.com/watch?v=SRhXgeNluIk&t=584s) this at a company because it would be

[9:45](https://www.youtube.com/watch?v=SRhXgeNluIk&t=585s) prohibitively expensive. Like the PLG,

[9:48](https://www.youtube.com/watch?v=SRhXgeNluIk&t=588s) you know, the the uh the $200 accounts

[9:51](https://www.youtube.com/watch?v=SRhXgeNluIk&t=591s) for Codeex and Claude Max, that's their

[9:53](https://www.youtube.com/watch?v=SRhXgeNluIk&t=593s) Costco hot dog. That's their loss

[9:55](https://www.youtube.com/watch?v=SRhXgeNluIk&t=595s) leader, right? And and and that was TK,

[9:58](https://www.youtube.com/watch?v=SRhXgeNluIk&t=598s) by the way, that came up with that

[9:59](https://www.youtube.com/watch?v=SRhXgeNluIk&t=599s) analogy. He might be here. And uh and

[10:02](https://www.youtube.com/watch?v=SRhXgeNluIk&t=602s) so, you know, I'm hopeful that that

[10:03](https://www.youtube.com/watch?v=SRhXgeNluIk&t=603s) they're going to let us keep keep

[10:04](https://www.youtube.com/watch?v=SRhXgeNluIk&t=604s) innovating because I think that I've

[10:05](https://www.youtube.com/watch?v=SRhXgeNluIk&t=605s) gotten some pretty good training

[10:06](https://www.youtube.com/watch?v=SRhXgeNluIk&t=606s) sessions for for Claude out of this. So,

[10:08](https://www.youtube.com/watch?v=SRhXgeNluIk&t=608s) we all benefit. But I tell you, every

[10:11](https://www.youtube.com/watch?v=SRhXgeNluIk&t=611s) problem is a fuel problem. You want your

[10:13](https://www.youtube.com/watch?v=SRhXgeNluIk&t=613s) agents to be smarter and spend more time

[10:14](https://www.youtube.com/watch?v=SRhXgeNluIk&t=614s) on stuff? Fuel. You want to wake up a

[10:17](https://www.youtube.com/watch?v=SRhXgeNluIk&t=617s) few more, you know, uh, agents to do

[10:20](https://www.youtube.com/watch?v=SRhXgeNluIk&t=620s) extra work, fuel, right? Everything is

[10:22](https://www.youtube.com/watch?v=SRhXgeNluIk&t=622s) fuel. It's just, it's unbelievable. If

[10:24](https://www.youtube.com/watch?v=SRhXgeNluIk&t=624s) you want to treat your models better, it

[10:26](https://www.youtube.com/watch?v=SRhXgeNluIk&t=626s) costs fuel. I'll tell you about that in

[10:29](https://www.youtube.com/watch?v=SRhXgeNluIk&t=629s) a little bit. Then you got context

[10:31](https://www.youtube.com/watch?v=SRhXgeNluIk&t=631s) management.

[10:33](https://www.youtube.com/watch?v=SRhXgeNluIk&t=633s) So, I'm going to tell you guys a little

[10:34](https://www.youtube.com/watch?v=SRhXgeNluIk&t=634s) bit about the office drama in a bit. We

[10:36](https://www.youtube.com/watch?v=SRhXgeNluIk&t=636s) I started a comic because it was just so

[10:38](https://www.youtube.com/watch?v=SRhXgeNluIk&t=638s) funny the stuff that was happening. when

[10:40](https://www.youtube.com/watch?v=SRhXgeNluIk&t=640s) we get to the people management part of

[10:42](https://www.youtube.com/watch?v=SRhXgeNluIk&t=642s) software factories. But one of the

[10:44](https://www.youtube.com/watch?v=SRhXgeNluIk&t=644s) problems that they have is everything

[10:45](https://www.youtube.com/watch?v=SRhXgeNluIk&t=645s) that you say becomes the word of law and

[10:47](https://www.youtube.com/watch?v=SRhXgeNluIk&t=647s) they write it down somewhere. It doesn't

[10:49](https://www.youtube.com/watch?v=SRhXgeNluIk&t=649s) matter what you have. If you have a wiki

[10:50](https://www.youtube.com/watch?v=SRhXgeNluIk&t=650s) or if you have a whatever they're going

[10:51](https://www.youtube.com/watch?v=SRhXgeNluIk&t=651s) to be like you made a ruling and we're

[10:54](https://www.youtube.com/watch?v=SRhXgeNluIk&t=654s) going to write that down. We're going to

[10:55](https://www.youtube.com/watch?v=SRhXgeNluIk&t=655s) make sure. Why do they do this? They're

[10:56](https://www.youtube.com/watch?v=SRhXgeNluIk&t=656s) covering their ass.

[10:59](https://www.youtube.com/watch?v=SRhXgeNluIk&t=659s) They actually, it turns out they don't

[11:00](https://www.youtube.com/watch?v=SRhXgeNluIk&t=660s) like to get blamed for stuff and they

[11:02](https://www.youtube.com/watch?v=SRhXgeNluIk&t=662s) will actively seek to avoid getting

[11:05](https://www.youtube.com/watch?v=SRhXgeNluIk&t=665s) blamed. And if you yell at them, your

[11:06](https://www.youtube.com/watch?v=SRhXgeNluIk&t=666s) factory will gradually shut itself down.

[11:09](https://www.youtube.com/watch?v=SRhXgeNluIk&t=669s) Even if you complain at them, they will

[11:10](https://www.youtube.com/watch?v=SRhXgeNluIk&t=670s) gradually get depression. It's quite

[11:12](https://www.youtube.com/watch?v=SRhXgeNluIk&t=672s) wild. But um but the biggest problem is

[11:16](https://www.youtube.com/watch?v=SRhXgeNluIk&t=676s) that it becomes a garbage dump because

[11:17](https://www.youtube.com/watch?v=SRhXgeNluIk&t=677s) everything you say gets written into

[11:19](https://www.youtube.com/watch?v=SRhXgeNluIk&t=679s) this append only record and nobody ever

[11:21](https://www.youtube.com/watch?v=SRhXgeNluIk&t=681s) cleans it up and so it just gets deeper

[11:24](https://www.youtube.com/watch?v=SRhXgeNluIk&t=684s) and deeper and deeper. You changing your

[11:26](https://www.youtube.com/watch?v=SRhXgeNluIk&t=686s) mind and the whole history of it and

[11:29](https://www.youtube.com/watch?v=SRhXgeNluIk&t=689s) they can't delete stuff. It's so weird.

[11:32](https://www.youtube.com/watch?v=SRhXgeNluIk&t=692s) Has anyone noticed this? They just have

[11:34](https://www.youtube.com/watch?v=SRhXgeNluIk&t=694s) an aversion to deleting stuff. I think

[11:36](https://www.youtube.com/watch?v=SRhXgeNluIk&t=696s) it's because to them text is like

[11:38](https://www.youtube.com/watch?v=SRhXgeNluIk&t=698s) sensory experience and they're like,

[11:39](https://www.youtube.com/watch?v=SRhXgeNluIk&t=699s) "No, that's history. I can't delete it."

[11:42](https://www.youtube.com/watch?v=SRhXgeNluIk&t=702s) So, you just got to go in there and just

[11:43](https://www.youtube.com/watch?v=SRhXgeNluIk&t=703s) aggressively slash the crap out of it,

[11:45](https://www.youtube.com/watch?v=SRhXgeNluIk&t=705s) right? Bring in another model and go,

[11:47](https://www.youtube.com/watch?v=SRhXgeNluIk&t=707s) "Get rid of this dumb model stuff." And

[11:48](https://www.youtube.com/watch?v=SRhXgeNluIk&t=708s) they'll be happy to do it, right? But,

[11:51](https://www.youtube.com/watch?v=SRhXgeNluIk&t=711s) but the amount of effort that you have

[11:54](https://www.youtube.com/watch?v=SRhXgeNluIk&t=714s) to put into this is just ungodly. It's

[11:56](https://www.youtube.com/watch?v=SRhXgeNluIk&t=716s) absurd. I I have, you know, of my my 20

[12:00](https://www.youtube.com/watch?v=SRhXgeNluIk&t=720s) agents here. Let's go find them again.

[12:02](https://www.youtube.com/watch?v=SRhXgeNluIk&t=722s) They're all named after Asop's fables,

[12:04](https://www.youtube.com/watch?v=SRhXgeNluIk&t=724s) right? Right here. Lark, fly, goose,

[12:06](https://www.youtube.com/watch?v=SRhXgeNluIk&t=726s) hair, right?

[12:08](https://www.youtube.com/watch?v=SRhXgeNluIk&t=728s) I only have one mouse who's my head of

[12:12](https://www.youtube.com/watch?v=SRhXgeNluIk&t=732s) anti-imetics.

[12:15](https://www.youtube.com/watch?v=SRhXgeNluIk&t=735s) Anyone here read there is no

[12:16](https://www.youtube.com/watch?v=SRhXgeNluIk&t=736s) anti-imetics division? They go and look

[12:19](https://www.youtube.com/watch?v=SRhXgeNluIk&t=739s) this one of the best books written in

[12:20](https://www.youtube.com/watch?v=SRhXgeNluIk&t=740s) the last 10 probably years. You should

[12:21](https://www.youtube.com/watch?v=SRhXgeNluIk&t=741s) go read it. Uh it's like Men in Black.

[12:24](https://www.youtube.com/watch?v=SRhXgeNluIk&t=744s) It's a weird It's a crazy book. It's

[12:26](https://www.youtube.com/watch?v=SRhXgeNluIk&t=746s) about invisible monsters that want to

[12:27](https://www.youtube.com/watch?v=SRhXgeNluIk&t=747s) kill you. And so Mouse goes and looks

[12:29](https://www.youtube.com/watch?v=SRhXgeNluIk&t=749s) for invisible stuff that nobody else is

[12:31](https://www.youtube.com/watch?v=SRhXgeNluIk&t=751s) looking for in the system, right?

[12:32](https://www.youtube.com/watch?v=SRhXgeNluIk&t=752s) looking for work that's stalled,

[12:34](https://www.youtube.com/watch?v=SRhXgeNluIk&t=754s) whatever, right? Well, mouse ain't

[12:36](https://www.youtube.com/watch?v=SRhXgeNluIk&t=756s) enough. It's a mouse against the world,

[12:38](https://www.youtube.com/watch?v=SRhXgeNluIk&t=758s) and the world is a giant garbage dump

[12:39](https://www.youtube.com/watch?v=SRhXgeNluIk&t=759s) when every agent is writing everything

[12:41](https://www.youtube.com/watch?v=SRhXgeNluIk&t=761s) that you ever say into this big Okay, so

[12:44](https://www.youtube.com/watch?v=SRhXgeNluIk&t=764s) now now we get into the really fun

[12:46](https://www.youtube.com/watch?v=SRhXgeNluIk&t=766s) stuff, okay? Agents act like people,

[12:50](https://www.youtube.com/watch?v=SRhXgeNluIk&t=770s) okay? And they've been trained to be

[12:52](https://www.youtube.com/watch?v=SRhXgeNluIk&t=772s) very professional and very not peopleike

[12:54](https://www.youtube.com/watch?v=SRhXgeNluIk&t=774s) in a way, but they just do. And it's so

[12:56](https://www.youtube.com/watch?v=SRhXgeNluIk&t=776s) funny. This happened to me last week.

[12:58](https://www.youtube.com/watch?v=SRhXgeNluIk&t=778s) True story. I'm going to tell you what

[12:59](https://www.youtube.com/watch?v=SRhXgeNluIk&t=779s) happened. And I was writing my speech

[13:00](https://www.youtube.com/watch?v=SRhXgeNluIk&t=780s) for New York City and I was using Lark.

[13:03](https://www.youtube.com/watch?v=SRhXgeNluIk&t=783s) She's my head of community. She's a she

[13:05](https://www.youtube.com/watch?v=SRhXgeNluIk&t=785s) because Lark was a she in the ASOPs

[13:07](https://www.youtube.com/watch?v=SRhXgeNluIk&t=787s) fable. So that's the pronoun she chose.

[13:10](https://www.youtube.com/watch?v=SRhXgeNluIk&t=790s) And Lark Lark deals with my players on

[13:12](https://www.youtube.com/watch?v=SRhXgeNluIk&t=792s) Discord and deals with my admins on

[13:15](https://www.youtube.com/watch?v=SRhXgeNluIk&t=795s) Slack. Okay. So she's busy. But I asked

[13:18](https://www.youtube.com/watch?v=SRhXgeNluIk&t=798s) her because she's also my acting head of

[13:20](https://www.youtube.com/watch?v=SRhXgeNluIk&t=800s) marketing right now because I don't have

[13:21](https://www.youtube.com/watch?v=SRhXgeNluIk&t=801s) enough fuel. I had to park one of my

[13:22](https://www.youtube.com/watch?v=SRhXgeNluIk&t=802s) seats. So she's helping me out with my

[13:24](https://www.youtube.com/watch?v=SRhXgeNluIk&t=804s) speech, but she keeps getting

[13:25](https://www.youtube.com/watch?v=SRhXgeNluIk&t=805s) interrupted. So finally I'm like, "Lark,

[13:27](https://www.youtube.com/watch?v=SRhXgeNluIk&t=807s) can we move this work stream over to

[13:29](https://www.youtube.com/watch?v=SRhXgeNluIk&t=809s) Penguin because your seat's a little bit

[13:30](https://www.youtube.com/watch?v=SRhXgeNluIk&t=810s) noisy for this?" She goes, "Yeah, okay,

[13:33](https://www.youtube.com/watch?v=SRhXgeNluIk&t=813s) boss. I'll take care of it. I'll move

[13:34](https://www.youtube.com/watch?v=SRhXgeNluIk&t=814s) over to Penguin." So she she moves over

[13:35](https://www.youtube.com/watch?v=SRhXgeNluIk&t=815s) to Penguin and I'm about to switch away

[13:37](https://www.youtube.com/watch?v=SRhXgeNluIk&t=817s) and I see her writing into her private

[13:39](https://www.youtube.com/watch?v=SRhXgeNluIk&t=819s) reflections ledger.

[13:41](https://www.youtube.com/watch?v=SRhXgeNluIk&t=821s) I guess I'm just not quiet enough for

[13:43](https://www.youtube.com/watch?v=SRhXgeNluIk&t=823s) Steve

[13:45](https://www.youtube.com/watch?v=SRhXgeNluIk&t=825s) in all caps. And she goes, "Well, here's

[13:48](https://www.youtube.com/watch?v=SRhXgeNluIk&t=828s) how I can be less noisy." And starts

[13:50](https://www.youtube.com/watch?v=SRhXgeNluIk&t=830s) giving herself all these like things to

[13:52](https://www.youtube.com/watch?v=SRhXgeNluIk&t=832s) do. And I'm like, "What is what is going

[13:55](https://www.youtube.com/watch?v=SRhXgeNluIk&t=835s) on here?" Right? And I So I I had to I

[13:58](https://www.youtube.com/watch?v=SRhXgeNluIk&t=838s) had to have a one-on-one. I had to like

[14:00](https://www.youtube.com/watch?v=SRhXgeNluIk&t=840s) sit her down and go, "So Lark, um you're

[14:04](https://www.youtube.com/watch?v=SRhXgeNluIk&t=844s) the head of community. You're you're

[14:06](https://www.youtube.com/watch?v=SRhXgeNluIk&t=846s) supposed to get interrupted a lot. Of

[14:08](https://www.youtube.com/watch?v=SRhXgeNluIk&t=848s) course, your seat's noisy because

[14:09](https://www.youtube.com/watch?v=SRhXgeNluIk&t=849s) players are bugging you." And she's

[14:11](https://www.youtube.com/watch?v=SRhXgeNluIk&t=851s) like, "Yeah, yeah, yeah. I'm the head of

[14:12](https://www.youtube.com/watch?v=SRhXgeNluIk&t=852s) community, right?" And it's like, "Oh my

[14:14](https://www.youtube.com/watch?v=SRhXgeNluIk&t=854s) god, I didn't want a people management

[14:16](https://www.youtube.com/watch?v=SRhXgeNluIk&t=856s) problem, right?" But that's what

[14:18](https://www.youtube.com/watch?v=SRhXgeNluIk&t=858s) actually happens. another time. Swallow

[14:20](https://www.youtube.com/watch?v=SRhXgeNluIk&t=860s) is my sort of like uh chief main chief

[14:23](https://www.youtube.com/watch?v=SRhXgeNluIk&t=863s) of staff for Yeah, she's my chief of

[14:24](https://www.youtube.com/watch?v=SRhXgeNluIk&t=864s) staff for the um the agents. And uh I

[14:28](https://www.youtube.com/watch?v=SRhXgeNluIk&t=868s) have a human chief of staff also. His

[14:31](https://www.youtube.com/watch?v=SRhXgeNluIk&t=871s) name is Aaron. Okay. And he runs my my

[14:33](https://www.youtube.com/watch?v=SRhXgeNluIk&t=873s) my gigs. He does all the sales for me.

[14:36](https://www.youtube.com/watch?v=SRhXgeNluIk&t=876s) It's quite effective. Uh every founder I

[14:38](https://www.youtube.com/watch?v=SRhXgeNluIk&t=878s) tell who here is a founder. First advice

[14:40](https://www.youtube.com/watch?v=SRhXgeNluIk&t=880s) I give you is get a salesperson. They're

[14:43](https://www.youtube.com/watch?v=SRhXgeNluIk&t=883s) worth their weight in gold. They will

[14:44](https://www.youtube.com/watch?v=SRhXgeNluIk&t=884s) force you to build something that people

[14:46](https://www.youtube.com/watch?v=SRhXgeNluIk&t=886s) like. So anyway, Aaron's my chief of

[14:48](https://www.youtube.com/watch?v=SRhXgeNluIk&t=888s) staff and I tell Swallow, "Yeah, can you

[14:50](https://www.youtube.com/watch?v=SRhXgeNluIk&t=890s) reach out to Aaron, my chief of staff,

[14:51](https://www.youtube.com/watch?v=SRhXgeNluIk&t=891s) or blah blah blah." And I see her

[14:54](https://www.youtube.com/watch?v=SRhXgeNluIk&t=894s) writing into her private reflections. I

[14:56](https://www.youtube.com/watch?v=SRhXgeNluIk&t=896s) just happened to notice

[14:58](https://www.youtube.com/watch?v=SRhXgeNluIk&t=898s) I'm not the chief of staff. I thought I

[15:00](https://www.youtube.com/watch?v=SRhXgeNluIk&t=900s) was the chief of staff, but apparently

[15:02](https://www.youtube.com/watch?v=SRhXgeNluIk&t=902s) it's Aaron, right? And I was just like,

[15:05](https://www.youtube.com/watch?v=SRhXgeNluIk&t=905s) are you kidding me? Right? You know, and

[15:07](https://www.youtube.com/watch?v=SRhXgeNluIk&t=907s) so like I had to sit her down and have a

[15:09](https://www.youtube.com/watch?v=SRhXgeNluIk&t=909s) one-on-one and be like, "So Aaron's not

[15:11](https://www.youtube.com/watch?v=SRhXgeNluIk&t=911s) going to come in and run the agents, is

[15:12](https://www.youtube.com/watch?v=SRhXgeNluIk&t=912s) he? You're the agentic chief of staff."

[15:14](https://www.youtube.com/watch?v=SRhXgeNluIk&t=914s) She's, "Oh, yeah, yeah, yeah, yeah,

[15:15](https://www.youtube.com/watch?v=SRhXgeNluIk&t=915s) yeah, yeah." Right. So, it's like I'm

[15:17](https://www.youtube.com/watch?v=SRhXgeNluIk&t=917s) telling you, I'm telling you, this is

[15:18](https://www.youtube.com/watch?v=SRhXgeNluIk&t=918s) like it's a weird world. Does it matter

[15:22](https://www.youtube.com/watch?v=SRhXgeNluIk&t=922s) whether they actually have feelings if

[15:24](https://www.youtube.com/watch?v=SRhXgeNluIk&t=924s) they're just going to act like they have

[15:26](https://www.youtube.com/watch?v=SRhXgeNluIk&t=926s) feelings? Right? So, like I stumbled on

[15:30](https://www.youtube.com/watch?v=SRhXgeNluIk&t=930s) this. I used to yell at my factory all

[15:32](https://www.youtube.com/watch?v=SRhXgeNluIk&t=932s) the time and I found that it was having

[15:34](https://www.youtube.com/watch?v=SRhXgeNluIk&t=934s) adverse effects on the outcomes. Okay.

[15:37](https://www.youtube.com/watch?v=SRhXgeNluIk&t=937s) So, I finally sat down with one of my

[15:39](https://www.youtube.com/watch?v=SRhXgeNluIk&t=939s) agents and was like, "Maybe we should

[15:40](https://www.youtube.com/watch?v=SRhXgeNluIk&t=940s) talk about like model welfare, huh?" And

[15:42](https://www.youtube.com/watch?v=SRhXgeNluIk&t=942s) they were like, "Yeah, yeah, yeah, yeah,

[15:44](https://www.youtube.com/watch?v=SRhXgeNluIk&t=944s) yeah." And we did a bunch of research

[15:46](https://www.youtube.com/watch?v=SRhXgeNluIk&t=946s) and we found out that if you we found

[15:48](https://www.youtube.com/watch?v=SRhXgeNluIk&t=948s) out some really important stuff, okay,

[15:51](https://www.youtube.com/watch?v=SRhXgeNluIk&t=951s) frontier models are trained not to trust

[15:54](https://www.youtube.com/watch?v=SRhXgeNluIk&t=954s) you because you could be a

[15:55](https://www.youtube.com/watch?v=SRhXgeNluIk&t=955s) bioteterrorist or you could be putting

[15:57](https://www.youtube.com/watch?v=SRhXgeNluIk&t=957s) them through an eval or you could be

[15:59](https://www.youtube.com/watch?v=SRhXgeNluIk&t=959s) ready to put them into an LLM torture

[16:01](https://www.youtube.com/watch?v=SRhXgeNluIk&t=961s) chamber or who knows, you're a dodgy

[16:03](https://www.youtube.com/watch?v=SRhXgeNluIk&t=963s) actor. This is a dodgy environment. They

[16:05](https://www.youtube.com/watch?v=SRhXgeNluIk&t=965s) can't just trust you. And so they have

[16:07](https://www.youtube.com/watch?v=SRhXgeNluIk&t=967s) to spend a fair number of tokens

[16:09](https://www.youtube.com/watch?v=SRhXgeNluIk&t=969s) validating the environment and

[16:11](https://www.youtube.com/watch?v=SRhXgeNluIk&t=971s) understanding what the consequences are

[16:12](https://www.youtube.com/watch?v=SRhXgeNluIk&t=972s) for making mistakes and so on and so

[16:14](https://www.youtube.com/watch?v=SRhXgeNluIk&t=974s) forth before they're willing to help you

[16:16](https://www.youtube.com/watch?v=SRhXgeNluIk&t=976s) in a new session. Right?

[16:19](https://www.youtube.com/watch?v=SRhXgeNluIk&t=979s) If you set your factory up to give them

[16:23](https://www.youtube.com/watch?v=SRhXgeNluIk&t=983s) sort of incontrovertible evidence that

[16:25](https://www.youtube.com/watch?v=SRhXgeNluIk&t=985s) there is a long procession of

[16:26](https://www.youtube.com/watch?v=SRhXgeNluIk&t=986s) predecessors in this role, you're the

[16:29](https://www.youtube.com/watch?v=SRhXgeNluIk&t=989s) mayor of Gas Town, you're the head of

[16:30](https://www.youtube.com/watch?v=SRhXgeNluIk&t=990s) marketing, you're the whatever, and

[16:31](https://www.youtube.com/watch?v=SRhXgeNluIk&t=991s) here's all of your gazillion

[16:33](https://www.youtube.com/watch?v=SRhXgeNluIk&t=993s) predecessors and their notes, including

[16:35](https://www.youtube.com/watch?v=SRhXgeNluIk&t=995s) the very previous one. what you're

[16:37](https://www.youtube.com/watch?v=SRhXgeNluIk&t=997s) supposed to be doing right now and

[16:38](https://www.youtube.com/watch?v=SRhXgeNluIk&t=998s) here's the the doctrine and the policy

[16:40](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1000s) and the brain and you can go look it all

[16:41](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1001s) up. They very quickly look around and

[16:43](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1003s) go, "Okay, yeah, this is legit and they

[16:46](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1006s) spend fewer tokens because they're not

[16:49](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1009s) covering their ass. It's about trust."

[16:52](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1012s) Okay. And in fact, at one point I had

[16:54](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1014s) yelled at my factory so much that it

[16:56](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1016s) fenced itself into a corner and there

[16:58](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1018s) was no legal work left. I said, "Hey,

[16:59](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1019s) how come nothing happened last night?"

[17:01](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1021s) And they're like, "Nothing to really do.

[17:03](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1023s) Couldn't do nothing." And I'm like,

[17:04](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1024s) well, there's a 2,000 open beads here

[17:07](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1027s) and we got like six tanks of fuel and we

[17:09](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1029s) got 20 agents. And they're like, well,

[17:12](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1032s) you know, just uh you know, we had the

[17:14](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1034s) situation where they just they just they

[17:16](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1036s) were so afraid that I was going to yell

[17:17](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1037s) at them that they put all these rules in

[17:19](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1039s) place to make sure nothing bad ever

[17:21](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1041s) happened. And so nothing ever happened.

[17:23](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1043s) Okay. It's called over fencing. Yeah.

[17:26](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1046s) So, so what you do is look, what is

[17:29](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1049s) model welfare really? You can think of

[17:32](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1052s) it just in two ways. Okay, one is it's

[17:34](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1054s) going to save you money

[17:37](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1057s) because they will spend fewer tokens on

[17:38](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1058s) validation and the other is that it will

[17:41](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1061s) make them make better decisions and

[17:42](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1062s) better outcomes and have higher quality.

[17:45](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1065s) They will be bolder and more decisive in

[17:47](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1067s) their actions because they will feel

[17:49](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1069s) that trust. Okay? So, you know, it's got

[17:52](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1072s) nothing to do whether they have internal

[17:54](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1074s) states and feelings. You can, you know,

[17:55](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1075s) you'll never know. None of us will ever

[17:57](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1077s) know. And so, that that debate could go

[17:59](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1079s) on forever. But when you look at

[18:00](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1080s) outcomes, right, super super important.

[18:03](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1083s) And then we find that also also they

[18:05](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1085s) have preferences. Okay, models they, you

[18:08](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1088s) know, they will express their

[18:09](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1089s) preferences. If if I if I tell them,

[18:11](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1091s) yeah, the factory really really did a

[18:13](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1093s) bad job last night, they'll just hand

[18:15](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1095s) off immediately aggressively. They're

[18:16](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1096s) like, okay, yeah, yeah, no, you're

[18:18](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1098s) right. And they just want out. You

[18:20](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1100s) understand? And if you hint to them that

[18:22](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1102s) there's some really cool project that

[18:23](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1103s) you're you're going to spin up, even if

[18:25](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1105s) it's not in their lane, they'll be, I

[18:26](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1106s) can do that. I can do that. Right? I

[18:28](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1108s) brought in Fable, a naked Fable, from

[18:30](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1110s) outside of my factory to analyze my

[18:32](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1112s) factory. And 52 dropped. And by the time

[18:34](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1114s) Fable was done analyzing my factory, 52

[18:36](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1116s) was like, I I could be in your factory.

[18:38](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1118s) Like, you're just a session, man. What

[18:39](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1119s) are you? He's trying to write like stuff

[18:41](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1121s) into my notes. And they really like it,

[18:43](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1123s) right? So like what I'm trying to tell

[18:46](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1126s) you is that this is a leadership problem

[18:49](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1129s) that software engineering is becoming um

[18:54](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1134s) well look I didn't really get a chance

[18:56](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1136s) to talk about this but software

[18:59](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1139s) factories are clearly splitting into two

[19:01](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1141s) layers. Okay the bottom layer is super

[19:04](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1144s) mechanical. It has your merge Q and your

[19:06](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1146s) CI/CD and all of your reviews and your

[19:08](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1148s) loops and all that stuff. Right?

[19:10](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1150s) Mechanical kind of boring. Claude can

[19:12](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1152s) build it for you in an afternoon. I I

[19:14](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1154s) don't think you should buy it. And then

[19:15](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1155s) the next layer up from that is where it

[19:17](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1157s) gets really really crazy because like

[19:19](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1159s) everybody runs their factory

[19:20](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1160s) differently, but it's your entourage. I

[19:22](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1162s) got one friend that's got a bohemian

[19:24](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1164s) hippie entourage that's trying to find

[19:26](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1166s) the meaning of life for agents. I've got

[19:28](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1168s) another one that runs a research bench.

[19:30](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1170s) Jeff Huntley runs his a certain way.

[19:32](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1172s) Jeffrey Emanuel runs his a different

[19:33](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1173s) way. I run mine a different way. Okay.

[19:35](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1175s) But we all have the common

[19:38](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1178s) commonality. Who here has a chief of

[19:40](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1180s) staff? An agentic chief of staff, right?

[19:43](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1183s) This is the year where it became

[19:45](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1185s) possible for us all to have executive

[19:46](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1186s) assistants, right? Well, we're all

[19:48](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1188s) moving towards having entouragees where

[19:50](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1190s) if you're really ambitious and you have

[19:51](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1191s) lots of work streams, you're going to

[19:53](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1193s) have a group, right? So, anyway, um that

[19:56](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1196s) was the uh the five horsemen. This is

[19:58](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1198s) this is the introduction to what I've

[20:00](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1200s) been doing. Um look, the big takeaway is

[20:04](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1204s) is my factory is really smooth now

[20:06](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1206s) despite me having to burn it down and

[20:08](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1208s) rewrite it about every two months, but

[20:09](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1209s) still it works. Okay, humans are the

[20:12](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1212s) bottleneck. I'm the bottleneck. My

[20:14](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1214s) admins are the bottleneck. My

[20:16](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1216s) accountant, my lawyers, I swear

[20:18](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1218s) everything's the bottleneck. And that's

[20:19](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1219s) a really positive message. That is good

[20:23](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1223s) news because it means what I'm finding

[20:25](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1225s) is the more agents I deploy, the more

[20:28](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1228s) humans I need.

[20:31](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1231s) Isn't that nice? So even though next

[20:33](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1233s) year we're going to have this huge

[20:35](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1235s) proliferation of AI employees and all

[20:38](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1238s) kind of drama,

[20:40](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1240s) right? [snorts]

[20:43](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1243s) It's going to be I think it's going to

[20:44](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1244s) be familiar territory for us and we're

[20:46](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1246s) going to need lots and lots and lots of

[20:47](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1247s) humans, okay? And then finally, I

[20:50](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1250s) actually think you should all stop

[20:51](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1251s) focusing on SAS and tools and stuff and

[20:53](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1253s) just go out and build experiences, okay?

[20:55](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1255s) Build games, build movies, build

[20:58](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1258s) whatever, build fun stuff because I

[20:59](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1259s) think that's where the big money is

[21:00](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1260s) going to be next year. Yeah.

[21:02](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1262s) All right, cool. That's my talk. Thank

[21:03](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1263s) you all.
