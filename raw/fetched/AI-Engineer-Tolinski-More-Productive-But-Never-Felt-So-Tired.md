---
title: "'I'm more productive, but I've never felt so tired.' — Scott Tolinski, @syntaxfm"
description: Scott Tolinski 以四千多名開發者問卷說明 AI 寫碼為何更累、多 agent 並行的負擔與如何拿回省下的時間
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/6zJIyE-Wy_8-im-more-productive-but-ive-never-felt
published: 2026-11-30
tags:
  - coding-agent
  - ai-agent
---

> [影片](https://www.youtube.com/watch?v=6zJIyE-Wy_8)，上架日以台灣時間計。場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。AI Engineer 官方閱讀頁由 defuddle 轉存，導言、第 02 節與 Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-db47b252dd2ef69cfe68&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Scott Tolinski surveyed more than 4,000 developers about AI coding. Their answers help explain why a nearly correct layout can keep you up at night, how five agents can exhaust one engineer, and what it takes to get some of the time savings back.

![](https://i.ytimg.com/vi/6zJIyE-Wy_8/hqdefault.jpg)

## Slide chapters

25 slide and demo groups · Timestamps are approximate.

![A yellow Sentry logo appears in a dark, terminal-style asset viewer.](https://assets.ai.engineer/sites/aiecode2025/sha256/f9f8a642c979921b038fdab3024c85e0b2d58b738cd8005dcc24bc6cffd535e9.webp)

Sentry 0:54 A terminal-style viewer displays Sentry’s yellow logo from a local SVG. Scott Tolinski, an executive producer at Sentry, points to agent tracing and error tracing as ways to see what coding agents do and where they fail.

![A yellow warning triangle appears above the word Disclaimer on a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/0b21bb1a1552b59cdedf75282d22317fe33a59425c946181528946e3f055d5cf.webp)

Disclaimer 1:10 Scott Tolinski says he isn’t a mental health professional. His perspective on how developers are feeling comes in part from the thousands of comments his team receives on YouTube each week.

![The agent reports 38 hours and 12 minutes across 61 sessions, including 14 hours after midnight. The user asks whether that is a lot.](https://assets.ai.engineer/sites/aiecode2025/sha256/4e5e54701ca6fd393f399d0660666fdd4e4609f4d5e4dcf9f2e269bae57015af.webp)

Weekly Agent Usage and Late-Night Sessions 2:16 In the demo, the agent reports 38 hours and 12 minutes across 61 sessions in seven days, including 14 hours after midnight. The user asks, “is that a lot?” Tolinski recalls that as he started prompting more, his insomnia and muscle twitches returned.

![A large QR code appears beside the survey website ai-health.syntax.fm and the displayed count of 3,593 developers surveyed.](https://assets.ai.engineer/sites/aiecode2025/sha256/707a74cf2912cf517030cb35448353b56e11f833ed11c575a4ddc59a52c5d01c.webp)

AI Health Survey of 3,593 Developers 4:13 Scott Tolinski asked developers five questions about their mental health while coding with AI. The QR code links to the survey. The slide counts 3,593 developers, though Tolinski says well over 4,000 had responded by the time of the talk.

![Five bars range from never to daily, with counts of 408, 626, 692, 940 and 927. The two highest frequency categories account for 1,867 of 3,593 respondents, or 52%.](https://assets.ai.engineer/sites/aiecode2025/sha256/8305a2097278c4586698e74f63fd90f3b1ec8930c12257ec63998ed1fe27b4ae.webp)

Prompting Past When You Meant to Stop 4:36 Of 3,593 developers surveyed, 1,867 (52%) chose 4 or 5 when asked how often they kept prompting AI past their planned stopping time. More than twice as many said daily (927) as never (408).

![Beside a clock, an anonymous respondent describes setting AI reminders for lunch and dinner, continuing to ignore them and finding the activity addictive.](https://assets.ai.engineer/sites/aiecode2025/sha256/c8fd70241e0b4da3a426cda0f48f408a58dae7d4b6d41d7f11af073e38eb9b19.webp)

Ignoring AI Reminders to Take Meal Breaks 5:07 One survey respondent turned the prompts around and asked the AI to remind them to stop for lunch and dinner. Months later, they still ignore the popups and keep prompting. In their words, “it's addictive.”

![Horizontal bars show midpoint-or-greater sleep changes among 63% of respondents who overran often or daily and 23% who rarely or never overran.](https://assets.ai.engineer/sites/aiecode2025/sha256/54d5bf68cb619cd237cac1dc66c6b5a7d7b4325693851b7376b09ba8c5438e30.webp)

Stopping Difficulty and Sleep 5:55 Among 1,867 respondents who often or daily kept prompting longer than planned, 63% reported a sleep change at or above the survey scale’s midpoint. That fell to 23% among the 1,034 who rarely or never ran over, a 40-percentage-point gap.

![Three slot-machine reels display a dollar sign, an at sign and a number sign above a faint instruction to pull.](https://assets.ai.engineer/sites/aiecode2025/sha256/c627fed8dd780702df9c96128d3aff0c0f54b6a1f2a4ebef0611e6fd221b0e8d.webp)

The Variable Reward of Prompting 6:26 The slot machine maps Enter to a pull. Scott Tolinski says prompting can feel like a variable reward system. When the AI gets the padding wrong, it’s tempting to try again because the next prompt might get it right.

![A computer on a dimly lit desk displays three matching sevens above the words “one more prompt.”](https://assets.ai.engineer/sites/aiecode2025/sha256/54f59bfadc98e013c578832d88b2a909bb354d7066b37469942d51ffcf97ff96.webp)

One More Prompt 7:14 A slot machine on a late-night computer screen shows three sevens and still invites “one more prompt.” Tolinski compares unpredictable AI results to gambling. Maybe the next prompt will finally fix the code, even if it costs you sleep.

![A respondent says writing code by hand feels like taking a break and stealing company time, while actual breaks feel borderline illegal. A bright prohibition symbol crosses out a steaming coffee cup.](https://assets.ai.engineer/sites/aiecode2025/sha256/b55b9fd6cc0fbc581a61d24581448dbd0d70e3aca455f87763a09b8817490845.webp)

Pressure to Avoid Taking Breaks 8:55 For one respondent, even writing code by hand feels like stealing company time. The crossed-out coffee cup captures the guilt of taking an actual break. Scott Tolinski doesn’t find coding by hand restful, but he knows the temptation to “prompt through lunch.”

![An empty office cubicle contains a desk, chair and computer displaying the previous quotation about taking breaks alongside a crossed-out coffee cup.](https://assets.ai.engineer/sites/aiecode2025/sha256/456e77555007b6e7dcf2b3d28abbb7099ac1d74b7b3e6c266b5658088f2f628f.webp)

Workplace Pressure and Taking Breaks 9:10 A coffee mug sits beside a monitor showing a crossed-out cup in an empty cubicle. Scott Tolinski says coding by hand hardly feels like a break to him, but he recognizes the pressure to keep up with teammates and the temptation to “prompt through lunch.”

![Bar chart showing 1,109 respondents running one agent, 1,144 running two, 771 running three, 255 running four, and 314 running five or more. Together, 63% run one or two agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/504b0d66a8a1177fea107dd477f6913b8216a539224eb90840f7e8d406383b10.webp)

How many coding agents run at once? 9:27 In a survey Tolinski ran about six months before the talk, 2,253 of 3,593 respondents (63%) typically ran one or two coding agents at once. Only 314 ran five or more. Tolinski says juggling that many keeps pulling his attention from one task to another.

![A drawing of a brain on a flaming grill appears beneath the words “grill me.” A prompt asks, “do you know why it works?”](https://assets.ai.engineer/sites/aiecode2025/sha256/f8296e933022a3a62f1cd4580f0877292739d8c85e32dabac0950944739e42f9.webp)

Grill me 9:57 The grill-me skill asks questions to get you and your coding agent on the same page. Now imagine five agents asking 20 questions each. The brain on the grill illustrates what Tolinski calls decision fatigue.

![The slide reads, “I feel(!) like I'm more productive but have never felt so tired.” A checklist and a partially charged battery appear alongside the quotation.](https://assets.ai.engineer/sites/aiecode2025/sha256/a12c1d2cccaab3e14dfab6ba2fb0d72a36205fcd6129081ccfc9a07a6530594a.webp)

Feeling more productive and more tired 10:41 A stack of checked-off tasks sits beside a half-full battery. Tolinski puts the emphasis on “feel(!)” and describes the decision fatigue of answering questions from several coding agents all day.

![A horizontal bar chart shows that 80% of respondents running four or more agents (569 people) often or daily exceeded their intended stopping point, compared with 40% of those running one or two agents (2,253 people).](https://assets.ai.engineer/sites/aiecode2025/sha256/00d02269d87021bc833c4f151af35f48882427640610dc8bc7ca2f5fe19b0106.webp)

Coding agent use and difficulty stopping 10:51 Of the 569 respondents who ran four or more coding agents at once, 80% said they worked past their intended stopping point often or daily. That’s twice the share among the 2,253 who ran one or two agents (40%).

![Rows of amber computer monitors display code-like lines. The central monitor shows a miniature version of the preceding chart comparing how often people exceed their intended stopping point.](https://assets.ai.engineer/sites/aiecode2025/sha256/27acbde98834ad34de33ddd70e507a0b22a86b4f91d17c777cfd9f8db6b9f70c.webp)

A wall of coding monitors 11:32 The wall of amber screens captures the temptation to run two agents, then four, then eight. The center chart shows that 80% of 569 people running four or more agents worked past their intended stopping point often or daily, compared with 40% of 2,253 running one or two.

![Five bars show 924, 1,136, 659, 562 and 312 responses from much less to much more enjoyment. The two lower ratings account for 2,060 of 3,593 responses, or 57%.](https://assets.ai.engineer/sites/aiecode2025/sha256/0b21a961f22fd791e4b05614b7b43c7d5f3643fc4d089f616ddef9abdd506cb9.webp)

Coding enjoyment and flow before and after AI 12:10 Of 3,593 respondents, 2,060 (57%) reported less enjoyment or flow from coding than before AI. The 924 who chose “much less” alone outnumbered everyone who reported an increase (874).

![A respondent describes losing their passion and continuing to work for the money. A smoking wick and a stack of coins illustrate the quotation.](https://assets.ai.engineer/sites/aiecode2025/sha256/240dce01aed3d2bfa57302a1032b61d96914d0bd22439fcd5373a20881fbc6a1.webp)

Losing the spark for coding 12:30 A smoking wick beside a stack of coins illustrates what one survey respondent has lost. Money is the only reason they still code, and they don't know how long they can keep going. To Scott Tolinski, that sounds like burnout.

![A respondent describes AI as the spark that enables projects they previously would never have considered. A small radiating spark appears beside the quotation.](https://assets.ai.engineer/sites/aiecode2025/sha256/e11224422b83c9f07eb0429b524ec01bc2149e1f288a43558d81bbed55510fe5.webp)

AI as the spark for new projects 13:01 For one respondent, coding speed misses the point. AI is “the spark” for projects they wouldn’t have considered a few years ago. Scott Tolinski gives an example from his own work, building slides with Three.js.

![A monitor in a dimly lit office cubicle displays the words “what do we do” above a keyboard and mouse.](https://assets.ai.engineer/sites/aiecode2025/sha256/2ba3c143fc37bc2190c245f438c7a43d8e9e3efc17e8f01f2551112f85f7d2cd.webp)

What do we do? 16:59 A question on a cubicle monitor marks the turn from survey results to practical advice. Respondents felt worn out and had few places to talk about it. Scott Tolinski suggests starting with better habits and sticking to them.

![A respondent says the slot machine no longer gives them a thrill and is now just a tool. An outlined lever appears on the right.](https://assets.ai.engineer/sites/aiecode2025/sha256/ddac5f3d4dae53121f4f577e9644ae8ff09c5b3824528ce3eba325e6a4f436ce.webp)

From the thrill of a slot machine to AI as an everyday tool 18:04 The three sevens give way to a lever as one survey respondent describes how AI lost its thrill and became an everyday tool. Tolinski describes his own shift from building software from the ground up to chiseling away at what AI gives him.

![A respondent reports halving daily working hours, improving their mental health, producing four times as much and having more time for hobbies. A book sits above a short stack labeled hours beside a tall yellow output bar.](https://assets.ai.engineer/sites/aiecode2025/sha256/b874e502ca1ccf9ceda975ef9b6f3fd365933e6096a13aebe0f5ccd6b0a63dc3.webp)

Fewer working hours and more time for hobbies 18:31 One respondent reports working half as many hours per day, producing four times as much and feeling much better mentally. The open book above the shorter hours bar represents time for hobbies. Tolinski cautions that some employers may expect more work instead.

![A quotation describes feeling calmer when watching an agent without multitasking. Five horizontal lines with yellow dots illustrate parallel activity.](https://assets.ai.engineer/sites/aiecode2025/sha256/463b6391862641566f835987bdd926f2b2eb33f35b79ecbc9412e99f2e144276.webp)

Less Parallelization Makes for a Calmer Mind 19:50 Like the person he quotes, Tolinski finds it easier to watch one agent work without starting another task. Five dots on separate tracks illustrate how his attention gets divided when one new idea leads him to spin up five more agents.

![A quotation encourages going outside when feeling overwhelmed or stuck, alongside a gold drawing of a tree-lined road and sun.](https://assets.ai.engineer/sites/aiecode2025/sha256/b352ecb858ee21667c0797aab0fd88a7153ca5f8d23c548845d7c7ecd41796a8.webp)

Go Outside and Touch Grass When Feeling Overwhelmed or Stuck 21:03 A sunny, tree-lined path illustrates the advice to “go touch grass.” Scott Tolinski adds a catch. If he keeps prompting agents on his phone, the questions and the stress follow him outside.

![A quotation describes choosing to relax instead of checking Claude progress. A person rests in a hammock above a vibrating phone.](https://assets.ai.engineer/sites/aiecode2025/sha256/43efbff7211d67364bee0a5fd6bd6554eeb13b4efce38864f0d84c0bd6338ea6.webp)

Relaxing Instead of Checking Claude 22:06 A phone buzzes beneath a hammock. A month ago, the person relaxing there would have checked Claude’s progress. Tolinski draws the line at checking on a coding agent while watching hockey. That’s his downtime.

At a glance

### Ideas worth remembering

- A nearly correct AI coding result can make it tempting to keep prompting past a planned stopping time. In a developer survey, 52% of respondents kept prompting past that point, and those who struggled to stop often also reported trouble sleeping.
- When employers raise output expectations, time saved with AI can turn into pressure to ship more. One survey respondent reported halving their daily hours, while 71% of respondents felt pressure to produce more because AI made it possible.
- Count the decisions coming back to the developer when choosing how many agents to run. Five agents asking 20 questions each can leave one person with 100 questions across five contexts.
- Whether a fading coding skill is worth practicing depends on whether you still use it. Old CSS clearfix tricks can fade simply because the layouts you build no longer need them.
- Agent status reports reduce context switching only while users trust them. When T3 Code’s reports fell out of sync, checking progress meant switching back into individual conversations.

01 [0:13 ↗](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=13s)

### The trouble started when the code got good

Just as [Scott Tolinski](https://tolin.ski/) was recovering from a serious concussion, coding models got good enough that he began to trust more of the code they wrote. For a lifelong engineer, the possibilities were exhilarating. He started prompting a lot. Then two symptoms he thought he’d put behind him began to return.

At the worst of his recovery, Tolinski had slept about two hours a night and experienced what he estimated were thousands of muscle twitches a day. Now the insomnia and twitching were creeping back. He came to recognize them as a personal warning that he was under too much stress.

[Syntax](https://syntax.fm/) receives thousands of YouTube comments every week. For Tolinski, the show’s co-host, comments about the strain of working with AI had started to sound familiar. He wanted to know how many other people were having trouble with a tool they were also excited to use.

He put together a five-question survey about AI coding and well-being. More than 4,000 developers responded, and over 1,000 filled in the optional comments field. Tolinski approached this as a developer trying to understand his peers. The answers describe what respondents experienced and which difficulties tended to occur together. They can’t establish a medical cause or tell us how common those experiences are across the profession.

[1:13](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=73s) [1:43](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=103s)

02 [4:12 ↗](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=252s)

### Why a nearly correct answer makes it hard to stop

The first question was simple. Did you keep prompting past the time you intended to stop? **52% of respondents said they did.** You decide to finish at five. At 5:15, then 5:30, you’re still sending instructions. For Tolinski, it could be nine or ten at night. He’d leave the laptop cracked open or pick up his phone to give a disappointing result one more try. [4:12](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=252s)

One respondent had already tried automating the decision to stop. They set up reminders for lunch and dinner, then routinely ignored the pop-ups. The reminder solved the problem of noticing the time. It did little for the problem of wanting to continue.

Did that difficulty ending a session carry over into the night? Respondents who struggled to stop also commonly reported trouble sleeping. Tolinski recognized both versions of that experience. After an intense late session, he might struggle to fall asleep or sleep badly once he did.

One of the more cheerful survey comments captures the appeal. “It feels like I’m buying lottery tickets with my time and attention, but it’s so fun to build.”

Consider a front-end task. The agent gets the layout almost right, except for the padding. That looks cheap to fix with another prompt. But the next attempt might break something that worked or introduce a layout nobody asked for. Now there’s another obvious correction to make. At each step, it’s quite plausible that the next response will be the one that lets you close the laptop.

Tolinski likens this to a **variable reward** system, much like opening a loot box in a game. You know how to get another result and can’t quite predict how good it will be. Better models and more skill at directing them may make the outcome more predictable. In the meantime, even a bad result can supply a compelling reason to try again.

03 [7:11 ↗](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=431s)

### When a faster turnaround becomes the new deadline

![A respondent says writing code by hand feels like taking a break and stealing company time, while actual breaks feel borderline illegal. A bright prohibition symbol crosses out a steaming coffee cup.](https://ai.engineer/api/talk-essay-media/b55b9fd6cc0fbc581a61d24581448dbd0d70e3aca455f87763a09b8817490845)

For one respondent, even writing code by hand feels like stealing company time. The crossed-out coffee cup captures the guilt of taking an actual break. Scott Tolinski doesn’t find coding by hand restful, but he knows the temptation to “prompt through lunch.”

How often do developers feel they ought to ship more simply because AI makes it possible? **71% of respondents reported feeling that pressure.** Only 195 people answered that they never felt it. [7:40](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=460s)

At one respondent’s company, completing one or two major tasks in a week used to be acceptable. Now management expected a major release every day. The respondent said the company was actively penalizing people whose productivity hadn’t risen. Under those conditions, finishing early just brings forward the next assignment.

Another respondent described what that expectation did to their sense of a legitimate workday. “Writing code by hand feels like taking a break, as in stealing company time, and actual breaks feel borderline illegal.”

Tolinski couldn’t quite identify with the first part. The second was familiar. He’d always had trouble leaving his desk for lunch, and now he could easily prompt his way through the meal. Nobody has to issue a daily shipping target for that habit to take hold. Watching teammates and people online show off what they’ve built can make an ordinary day’s work feel inadequate all by itself.

04 [9:04 ↗](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=544s)

### Five agents can all ask the same person for a decision

![The slide reads, “I feel(!) like I'm more productive but have never felt so tired.” A checklist and a partially charged battery appear alongside the quotation.](https://ai.engineer/api/talk-essay-media/a12c1d2cccaab3e14dfab6ba2fb0d72a36205fcd6129081ccfc9a07a6530594a)

A stack of checked-off tasks sits beside a half-full battery. Tolinski puts the emphasis on “feel(!)” and describes the decision fatigue of answering questions from several coding agents all day.

How many conversations does one engineer have to keep track of? Tolinski was surprised by how few survey respondents routinely ran large numbers of agents, though the survey was already about six months old. When he switched over to his own workspace, he counted about five agents. He wasn’t sure they were all running at that moment. He did know how often his attention moved between them. [9:34](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=574s)

Take `grill-me`, a skill that gets an agent to interview you about what you want. With one agent, that’s useful. It gives you a chance to settle questions the agent would otherwise have to guess at. Now take Tolinski’s example of five agents asking 20 questions apiece. That’s **100 questions for the same developer**.

Two kinds of effort accumulate as the conversations multiply.

- **Decision fatigue.** Each interview asks you to exercise judgment. Even if every question is reasonable, you may be making far more decisions in a day than you’re accustomed to.
- **Context switching.** Before you can give the next agent a useful answer, you have to remember what you were trying to accomplish in that particular thread. You pay that cost again when you switch back.

A survey respondent supplied the line that gives the talk its title. “I feel like I’m more productive, but I’ve never felt so tired.” Tolinski had stayed up late chasing bugs long before AI, but he now found it much harder to pull away. He also saw difficulty stopping among respondents who frequently ran four or more agents, citing a group of 569 people in that comparison.

Redux maintainer Mark Erikson captured the temptation in a little exercise in doubling. If you can run one agent, why not two? If two work, try four, then eight, then infinity. It’s a very engineer-like response to discovering that you can parallelize something. The interview example explains where the doubling gets expensive.

05 [11:51 ↗](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=711s)

### What developers miss, and what they can finally build

Asked how much they enjoyed coding compared with before AI, 57 people said they enjoyed it much less. Tolinski suspects some developers are still working out what they liked about the job in the first place. Writing code by hand, understanding how it fits together, and working a problem out for yourself can all be part of the pleasure. [11:51](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=711s)

The comments describe strikingly different changes to the work.

- **Losing the craft.** One respondent had lost their enthusiasm. They were staying for the paycheck and were unsure how long they could continue.
- **Trying a bigger idea.** Another was taking on projects they wouldn’t have considered a few years earlier. Tolinski had an example running behind him throughout the talk. He’d made his slides in Three.js, with scenes modeled in 3D.
- **Getting back to coding.** A developer whose seniority had made daily coding difficult was delighted to be building again. Tolinski hears the same thing from people in management. They still have the engineering judgment they developed years ago, and now they can put it to use even when their other responsibilities leave little uninterrupted time.

The slides also made a pretty good demonstration of the earlier problem with near misses. One scene, illustrating the effects of `grill-me`, was supposed to be a brain on a grill. Tolinski wasn’t happy with how the model rendered it. He told it so. That didn’t seem to help.

06 [13:30 ↗](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=810s)

### Which coding skills are worth keeping in practice?

Being able to build more things raises a separate question. How much of the work could you still do yourself? **63% of respondents felt their coding skills were diminishing.** Only 120 people said their skills were sharpening. These were self-assessments. The survey didn’t test whether people could still perform particular programming tasks. [13:30](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=810s)

Tolinski uses a simplified account of neuroplasticity to explain why that feeling makes sense to him. You get more practice at whatever route you repeatedly take to an answer. If you routinely ask an agent to build a component, you practice directing it. You get fewer occasions to recall every detail of how you’d structure that component from scratch.

That used to bother him. He’d spent a lot of time figuring out how he liked to organize Svelte and React components. Then he remembered how much front-end expertise he’d already forgotten before coding agents came along.

He used to be able to offer you a choice of five CSS clearfix techniques, including one involving `overflow: hidden`. He knew tricks with transparent GIFs and jQuery, could make sites work in Internet Explorer 5, and was good at Angular 1. Today he doubts he could write an Angular 1 component. That particular loss bothers him very little. He stopped building the kinds of things that required it.

The clearfix example gives you a more useful question to ask about a fading skill. Would you miss it on the projects you still want to do? If so, handing it off every time costs you practice. If the work itself has changed, forgetting some of the old techniques may be a perfectly reasonable part of learning the new ones.

07 [16:42 ↗](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1002s)

### What to do with the time an agent saves

![A respondent reports halving daily working hours, improving their mental health, producing four times as much and having more time for hobbies. A book sits above a short stack labeled hours beside a tall yellow output bar.](https://ai.engineer/api/talk-essay-media/b874e502ca1ccf9ceda975ef9b6f3fd365933e6096a13aebe0f5ccd6b0a63dc3)

One respondent reports working half as many hours per day, producing four times as much and feeling much better mentally. The open book above the shorter hours bar represents time for hobbies. Tolinski cautions that some employers may expect more work instead.

For at least one respondent, the slot-machine excitement had already worn off. AI had become an ordinary tool. Tolinski was still adjusting to the way it changed the order of his work. He liked laying a foundation and building up in an organized way. Starting with a large chunk of generated code felt more like chiseling a block into shape. Sometimes a piece he wanted fell off and he had to stick it back on.

One especially happy respondent estimated that they’d halved their daily hours, quadrupled their output, improved their mental health, and found time for hobbies. The catch is who gets to decide what happens to the hours saved. A manager who expects another release can take the shorter workday off the table.

The hobbies stuck with Tolinski. When he interviewed Microsoft’s Dr. Sarah Bird, the thing she particularly wanted to invest time in was Japanese pottery. Other people he spoke to mentioned pottery classes and hiking. Activities that once seemed like optional extras had become valuable occasions to give something outside the computer their full attention.

There’s a smaller version of that choice during the workday. When an agent is busy, you can just watch it work. One respondent found that considerably calmer than starting another task in the gap. Tolinski agreed, despite the collection of agents he’d shown earlier. He’d had a good idea on the plane the day before, wanted to get going on it immediately, and recognized how easily that impulse could turn into five more sessions. [19:30](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1170s)

The appeal of going outside is much the same. For a while, there’s no project context to recover, no agent to check on, and no question waiting for an answer. Take the whole conversation outside on your phone and much of the benefit disappears. By the time Tolinski’s physical warning signs return, he feels he’s already gone past his limit.

08 [21:00 ↗](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1260s)

### The hockey game is time off

One respondent noticed a small victory. A month earlier, they would have been checking on **Claude** from their phone. This time they were relaxing.

Tolinski has no particular objection to running an agent from a phone during work hours. His test is what happens when he’s watching a hockey game. The moment he pulls out his phone to see how a task is coming along, he’s given part of his evening back to work. [21:30](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1290s)

He’s considered uninstalling the apps or putting them behind parental controls. He also knows exactly who would find a way around the parental controls. This is still an open problem for him. Telling someone to exercise self-control gives them very little help at the moment they most want to check. As he jokes, let him just fire up the “use self-control machine.”

Want to compare your own experience with the survey responses? Tolinski shares a QR code for the survey and the more in-depth Syntax video, [Is AI Addictive?](https://syntax.fm/videos/is-ai-addictive). The video brings in psychologists, people working at AI companies, and developers making the transition to working with agents.

09 [23:33 ↗](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1413s)

### Do status updates help, and do parallel agents finish better work?

The first audience question gets at a practical way to stop checking. If a tool can tell you what each agent is working on, can you put that work out of your mind? Sometimes, yes. A reliable status update saves Tolinski from reopening the conversation just to find out how it’s going. [23:54](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1434s)

The failure mode is stale information. Tolinski sometimes found that T3 Code’s status had fallen out of sync with what an agent was doing. In his experience, herdr seemed to do a better job of reporting progress. Once he doubts the status, he goes back to checking the agent directly, and the context switching starts up again.

A second audience member asks the harder productivity question. Has anyone compared taking one problem to completion with one agent against supervising five or ten agents on different problems? How much of the resulting work is any good? Counting how many things are in progress can’t answer either question. [24:36](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1476s)

Tolinski recalled a disputed report about developers overestimating their speed, but wasn’t confident enough in the finding to offer it as an answer. The survey leaves the benchmark question open. His own experience favors working directly on one thing until it’s done.

He’s always been prone to chasing an interesting idea halfway through solving an unrelated problem. What changed is the cost of acting on it. Now he can ask an agent to investigate the instant the idea occurs to him. By the time he turns back to the original task, he’s got two more threads open.

### Resources

#### From the talk

- [Is AI Addictive?](https://syntax.fm/videos/is-ai-addictive) Video [22:50](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1370s)
	The more in-depth Syntax companion video explores the developer survey alongside interviews with psychologists, industry leaders, and engineers working with AI.

#### Further reading

- [My Coding Skills Are Atrophying](https://syntax.fm/show/1031/my-coding-skills-are-atrophying) Reference
	Scott Tolinski and Wes Bos discuss losing practice through autocomplete at 0:57 and finding a state of flow while working with coding agents at 13:19.
- [Can we still be proud of what we build?](https://syntax.fm/show/1058/can-we-still-be-proud-of-what-we-build) Reference
	The discussion at 45:59 explores how AI assistance changes developers’ sense of authorship and pride in their work.

## 主辦方機器逐字稿

[0:13](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=13s) Hey, what's up? Uh, my name is Scott Tolinski, co-host of Syntax. Uh, it was a great introduction, so I'll just get right into it. I have a lot of slides, so, uh, I'll be moving relatively quick here. So yes, AI coding, co-host of Syntax. Syntax, by the way, isn't just a podcast. We're a YouTube channel, uh, and, uh, we do all kinds of stuff. We stream every single week covering either the latest stuff going on in the, uh, web ecosystem, but just

[0:43](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=43s) programming in general, and we've been doing this for a long time. I'm also an executive producer over at Sentry, which is a great place to, uh, really understand what your agents are doing all the time. They have agent tracing, they have error handling, error tracing, all that stuff. Awesome service, sentry.io. Check it out. Okay, so quick disclaimer here. This is, like, a mental health topic, but I am not a mental health professional, um, and I'm not trying to claim that I have any kind of deep

[1:13](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=73s) understanding of this stuff. But I am deeply connected into the developer ecosystem. We get thousands and thousands of comments on our YouTube channels every single week, and I would like to think that I have a good handle on how people are feeling, and a lot of this stuff is stuff that a lot of people aren't talking about right now. So yeah, about, like, uh, almost two years ago, I got a really bad concussion. Um, it really messed me up. In fact, I was getting, uh, complete insomnia. I was getting, like, two hours of sleep a

[1:43](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=103s) night. I was getting full body muscle twitches for, wow, uh, like maybe, like, 3,000 muscle twitches a, a, a day, just kind of like all the time. Like crazy symptoms, right? Physical symptoms, and it was driving me nuts. And it took a long time to recover, right? I, I, I just got better habits and, and worked through it. But just about the same time that I was, like, totally recovering from this, uh, something crazy happened in the industry, and this... the models got

[2:12](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=132s) really good. Like, I think we all know that, like, Opus 4.5 hit and everybody was kind of like, "Oh, you know, this isn't maybe just, uh, this isn't just slop anymore. These are things that maybe I can start to trust the code a little bit more." And as a lifelong engineer here, like, uh, for me, it was like a major point of like, wow, the possibilities are so open right now. Uh, I started prompting a whole lot, and what I noticed is, is that some of these post-concussive symptoms I was

[2:42](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=162s) having started to creep back in, right? I started to really, uh, feel some, these physical symptoms I was having, the muscle twitches, the insomnia, all that stuff was starting to come back, and I was, like, really, really confused by it. Um, and I was seeing a lot of comments on YouTube, right? People talking about how it's affecting them. [REDACTED]. [REDACTED].

[3:12](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=192s) [REDACTED]

[3:42](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=222s) [REDACTED] But then I, I started to, like, really put it in my own experience and the physical symptoms of anxiety or stress I was experiencing, and I totally understood and felt really bad that this happened. So I surveyed developers, and this is well above 4,000 respondents so far. I'll have this link available. We did a whole video on Syntax, uh, as well

[4:12](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=252s) about this, if you wanna take the survey. We surveyed developers with five quick questions about their mental health in regards to AI coding, and we got a ton of response, like a massive response. Uh, because people, they've been feeling this stuff, but nobody's talking about it. So the first question we asked was, uh, if you prompted past your intended time of stopping, and 52% of the respondents said that they prompted past when they intended to stop. So they had said, "Okay, I'm done working at

[4:42](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=282s) 5:00," and it's like 5:15, it's 5:30, whatever, uh, they're continuing to prompt. And, and this happened to me too a whole bunch, where it would be getting late, it would be, like, nine o'clock, ten o'clock. "Okay, no, did a bad job. Let me just one more. Let me just one more," right? Go on my phone or something or even, like, leave my computer cracked open. Uh, bad stuff.

[5:08](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=308s) And, uh, we also asked people to leave their thoughts here, and I don't know about you, but every time I've ever taken a survey, I've never, ever submitted anything in the other thoughts part of things. But we got over 1,000 other thoughts, so I'm gonna have some of these sprinkled into this talk. So anytime you see a quote, this is somebody's actual other thought that they thought of while they were taking the survey. So this person says, "Months ago, I made the AI prompt me to stop for lunch and dinner, and I still ignore these pop-ups as well. It's addictive." So this person

[5:38](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=338s) even put in reminders, whether that's the AI reminding them or notifications or whatever, and they still push through it. We also looked at sleep change and self-reported sleep change, and people who had a difficulty stopping also, uh, largely reported having difficulty sleeping. And I know this personally because when I would prompt and I would get really into a session really deep late at night, my sleep was either bad or I had a hard time falling asleep, which with my post-concussive recovery was,

[6:08](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=368s) like, a nightmare.

[6:11](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=371s) All right, uh, we also did have some more positive comments though. So, uh, "It feels like I'm buying lottery tickets with my time and attention, but it's so fun to build." And this is kind of half positive because lottery tickets and gambling, it-- th-there's a lot of sentiment around gambling in here, which is not a whole big surprise to me because i- this is maybe getting less relevant as the models get better. But over time, especially as you dial in your process, sometimes it

[6:41](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=401s) can all feel like a variable reward system, like a loot box on a video game, right? Where you're just like, "Ooh, it's not quite right. Ooh, they goofed up the padding on this one. Ooh, the, the-- this thing that's now totally broken," or, "They implemented some new weird layout that I didn't approve of." And it can really just... that, like, pull of one more, right? Maybe this, this prompt is going to get us there. And, and some of this is absolutely a skill issue, but in the same regard, a lot of people are experiencing this variable reward

[7:11](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=431s) system. And so what happens again late at night, staring at your computer, you should be sleeping. Uh, by the way, this whole talk is, um, 3D modeled, so, um, every single one of these. And you can, uh, any point recover. All right. So yes, AI, wild stuff. All right. So feeling like you should produce more because AI makes it possible, it should be no surprise that a lot of people are feeling major pressure in their organization. So

[7:40](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=460s) seventy-one percent of respondents said that they feel like they need to be producing more just because AI makes it possible. And only a hundred and ninety-five people said never, uh, which is pretty wild to me. But, like, uh, it's, it's, it's shareholders, it's, it's your boss, it's everybody. Uh, the-- you don't wanna become part of the permanent underclass, right? You need to just keep driving and keep spending tokens. Uh, this person says, "There's immense pressure to ship at my company. Previously, it was

[8:10](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=490s) okay. You could go an entire week with one or two major tasks completed. Now they expect a major ship every day and are actively punishing people whose productivity did not rise." Punishing people. Yeah. Um, and this respondent said the opposite. Or, well, not this one. This one is actually kind of bleak. All right. "Writing code by hand feels like taking a break, as in stealing company time, and actual breaks feel borderline illegal." This is somebody's actual thoughts here.

[8:40](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=520s) Now, I don't know about the whole writing code by hand feels like a break.  That doesn't feel like a break to me. But, uh, I do understand the sentiment about st- like actually taking breaks. Like, I'm sitting at my, my desk, and I always had a hard time, you know, taking a break for lunch. Um, but now I'm like, "Ooh, I can just, like, prompt through lunch," right? And it just, like, these habits, they just kinda happen over time.

[9:04](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=544s) And so you also get this pressure from your organization, your teammates, everybody else producing crazy stuff, people on Twitter producing crazy stuff, and it just can feel really heavy. We asked people how many coding agents they typically run. Now, I did this survey maybe about six months ago. I wonder what the differences would be today. I was actually kinda surprised that only three hundred and fourteen people said that they only-- they run more than five plus coding agents. Um, it's a small room here, but how, uh, how many people are running more

[9:34](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=574s) than five agents at a time? Yeah. Yeah. Alana. Yeah. Uh, can you see it? Yep. I got-- I think I got five here running. I don't know if they're all running right now, but, uh, it's a problem. Well, maybe it's a problem. It's, it's a problem in the fact that you are diverting your attention here and there and here and there and wherever, right? Um,

[10:00](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=600s) folks are using the grill-me skill. People know grill-me? Yeah. Yeah. So grill-me is great. It gets you on the same page with your agents. It asks you a billion questions, and then when you have five agents running at one time, and they're all asking you twenty questions, there's something really crazy that happens when you start to get really exhausted. Obviously, it's decision fatigue. You're not used to making these many decisions over and over and over again all day, but it can really hurt your brain. And, well, it can hurt the way it, it is, uh, like managing your stress.

[10:30](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=630s) Uh, this brain is supposed to be a brain on a grill. I think Opus didn't do a great job with this. I did tell it. It did not do a great job. It didn't seem to care. Um, so people also have, uh, referenced this by saying, "I feel like I'm more productive, but I've never felt so tired." And I get that too, man. I get so much more stressed out than I used to with coding. Now, there were times in the past where I would, like, stay up really na-late working on a bug or, like, be really invested in fixing this thing,

[11:00](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=660s) but it, it, it gets really tough to pull yourself away. So it's no surprise that people who often, uh, also ran four or more agents also had a hard time stopping in our data. It's only five hundred and sixty-nine people. It's not a crazy amount of people, but people also did report that. So, uh, Mark Erikson, who, who works on Redux, he's been a core member of, like, the React ecosystem for a long time. He said it really well. He said, uh, "If I can run one agent, then I can run two. If I can

[11:30](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=690s) run two, I can run four. If I can run four, I can run eight, and I can run infinity." And especially if you're coming from a, a point of being an engineer, right? You're so used to like, "Oh, I can do so much now." You just get this flow where all of these things are working all at once.

[11:51](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=711s) We asked people, um, about their enjoyment in coding, their enjoyment from coding now versus before AI, and fifty-seven people reported that they enjoy coding much less. I think this is one of these things that maybe we'll see a change here because right now a lot of developers and engineers are in a transition in their understanding of what their work is. And so a lot of people are having to mourn the loss of writing this code by hand or understanding their code or

[12:21](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=741s) using the same problem-solving methods that they used in the past, and they're having to learn and experience new things. Um-

[12:31](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=751s) Because you do get different sentiment here. So this person says, "I lost my spark, my passion. Now it's just money for however long I'll be able to do it." Like, that sounds like burnout to me if I'm reading that. Um, this person says, "For me, AI has not been the spark-- uh, has not been an accelerant, it is the spark. I'm not just coding fast, I'm doing things now that a few years ago I would have never considered even doing," like making slides out of, uh, Three.js. I would not have

[13:01](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=781s) considered doing that before AI. Okay, this person says, "I reached a level of seniority in my job where it was hard to code daily, but dude, I'm so back now. It's really fun." And I've been seeing this a ton. So again, on Syntax we get a lot of people commenting all the time, and we see this with people who have moved up into higher, uh, management where they could not code at the, uh, capacity they could, where they did not have the ability to focus 'cause now they're doing all these other things, are now able to

[13:30](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=810s) continue to build things using their coding skills from before just because they have AI to do it with. We ask people to self-report how their coding skills are sharpening or diminishing. Uh, 63% of people said their coding skills are diminishing, and I think a lot of us feel this. I feel this. Uh, there's a ton of things that, man, I couldn't tell you, uh, like that I used to care a whole lot about, especially, uh, in front-end

[14:00](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=840s) code that maybe I care less about these days. And, uh, other people are feeling that too. Only 120 people said that their skills are sharpening since using AI. I think that's pretty wild. And, uh, who here has heard of the term neuroplasticity? Yeah, it's often used as like a marketing thing on like mobile games and stuff. Oh, build your brain with neuroplasticity. Uh, my wife is a doctor of psychology and, uh, I was surprised when she told me that it was like legit. Oh,

[14:29](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=869s) neuroplasticity is actually legit. Um, not that those games are legit, but the concept. And so it's no surprise that we're losing and diminishing our skills by using AI, at least in the coding skills of things, specifically because your brain is going to find the optimal path to the answer, right? And if you use that path over and over again, that path becomes stronger, right? Um, and with those stronger paths, your brain is finding the, the best ways to get to that

[14:59](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=899s) information, and when you stop using that information, those pathways can become diminished. Um, this is also 3D too. This is pretty sick. Um,  yeah, I, I-- it's like there's so many points in these slides I wanna be like, "Oh, check this out." Um, and, and my wife did wanna say, she told me to tell everybody here that this is not an accurate representation of your brain, and it's not supposed to be, folks, okay? So these, these pathways become diminished, and suddenly these skills

[15:29](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=929s) that we used to access, uh, you're not accessing them as much, and therefore they are going to diminish. That's, that's it. But I've kind of come around on this in a different way, where I used to get really upset about that internally like, "Ah, but I spent so much time learning about how to structure my, uh, Svelte or React components a certain way that I like them," right? And then I began to think about like all of the, the shit that I, I used to do in my programming that I don't do anymore, not because of AI, because it's irrelevant.

[15:59](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=959s) Like I used to be able to tell you like five different clearfixes. Oh, you need a clearfix? I got you. Which one you want? You want overflow: hidden? You want this or that? You want a transparent GIF? I used to be able to do all that stuff. Uh, sliding doors or all kinds of jQuery tricks. I used to write sites that worked in Internet Explorer 5. Uh, folks, who cares anymore, right? And, and most of that stuff I've totally forgotten, right? I've completely forgotten it, and that's not so bad 'cause I, I don't, uh... It's not relevant to me anymore. I was just thinking about this actually this morning.

[16:29](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=989s) Angular 1. I could not write an Angular 1 component. I used to be good at that.  I used... And it's not AI that did it, it's, uh, it's my... the, uh, the things I like to code.

[16:42](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1002s) So again, we start to form new pathways and learn new skills with these new ways that we've been doing things. Okay. So a lot of doom and gloom. Yeah. A lot of, uh, positive here. Uh, I think the survey results were pretty down, right? People were feeling really worn out. They're feeling tired. They didn't feel like they have been talking about these things. They, they wanna... They held a lot in. And in fact, it was no surprise to me, even though we have a very wide range of audience, whether that's pro-AI or

[17:12](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1032s) anti-AI or any of that, uh, we have a wide range of audience, and I, I, I think that people really use the survey as an opportunity to express just how hard everything is feeling for them, and they have no place to talk about it. So what do we do about it? Um, I'm gonna tell you right now that the end of the day, like the things that make an impact are building better habits and sticking to them. It should be-- It, it's obvious to a point where like, oh, I just need to not do these

[17:42](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1062s) things, right? But it's easier said than done. Uh, this person says, "I'm not getting a kick off of the slot machine anymore. It's just a tool." And I've had to adjust this too, where y- you're so used to building things in a certain way, where we used to start from the ground up, foundation build up, and now we start with a block, and we're chiseling away, and then, oh, this part fell off. We'll stick it back on or something like that. It feels different, and it can be frustrating. Um, and it can be really frustrating for me 'cause I'm used to really building things in a nice,

[18:12](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1092s) uh, really structured, organized way, less than a here, make it work, make it work, you know? So this other person says, "My hours worked per day have halved and my mental health has gotten better. I do half the work, four X the output and a lot of time for hobbies." Now, I don't think this is practical for everybody, uh, as long as y- as we saw that You know, y- your, uh, work organization might be expecting more of you, and that pressure might be coming from outside. You're not just

[18:42](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1122s) like, "Ooh, I'm done for the day." Okay? Your, your boss might be like, "Do more." But the time for hobbies thing is something I think that people often leave out. When we talk to a lot of people who work in the AI industry, I interviewed Dr. Sarah Bird at Microsoft, and she told me that the number one thing that she's really investing time in right now is, uh, Japanese pottery.  When we talk to somebody else, they also express taking pottery classes or going

[19:12](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1152s) and hiking, right? Like, the types of things that we used to, to, to have as being, uh, eh, like experiences that were just nice to have, these real kind of grounded experiences are becoming more necessary to bring you back.

[19:30](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1170s) This person says, "Less parallelization makes for a calmer mind. Just watching the agent rather doing another task in parallel is eas- is easier on me." And this one is, is true for me. You saw my, um, my coding agent a little bit ago. I swiped to it, and there was too many agents. That is a problem. Uh, it shouldn't look like that. And it, it doesn't typically look like that, but, uh, just yesterday on the plane, I had a really good idea, and I wanted to start working on it.  And that, that's like the kind of thing that happens, right? You, you like get into this mode of you're like, "Ooh, but what if

[20:00](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1200s) I just did this?" And the next thing you know, you got five more agents spun up. You're doing this or that. I, I do think that, like, uh, as the models get better or faster or whatever, some of this changes and the amount that we're being pulled in different directions is a problem to a degree, and therefore, like, being able to less paralyze things-- parallelize. Parallelize? I think that's a word. Who knows? It's a good thing. All right. "Go outside. Seriously. Feeling, uh, off? Go outside. Feeling

[20:30](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1230s) cray?" Okay. What year is this? Uh, "Go outside. Feeling stuck? Go outside. Nature heals AI psychosis. Go touch grass." My gosh, yes. Uh, and it's not just like going outside, it's getting away from computers and screens and whatever. I... It, it's weird that, like, since my accident, I have this weird barometer because my post-concussive symptoms are definitely tied to stress. And I have, like, an alarm internally that goes off when I'm too stressed out. If I'm staring at my phone prompting

[21:00](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1260s) or whatever, I've gone past the limit. I have this built-in alarm now, which is probably not a great thing to have, but, uh, where y- y- it's telling your body, "This is too much." I know some people don't hit this until it's too late, but it's not just about being outside. In my mind, it's about being away from the stress and the overwhelm and the agents and the context and the questions and the answers, all that stuff. Um, this is a big one. "I could be checking Claude progress on my

[21:30](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1290s) phone now and have a m-- and h- and would have a month ago. Instead, I'm relaxing." Um, a- anybody using coding agents on their phone? Yeah? Like, away from your computer, away from work? Like, I think this is fine when it's during work hours and you're working, but, like, when I start to feel like it's a problem is when I am like, "Oh, I'm watching a hockey game. Let me pull out my agent and, and check in on this thing." No, like, I--

[22:00](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1320s) that's my downtime. That's not my, like, that's not my productivity time. That's not my agent time. That's not my work time. Uh, and that can be, like, a slippery slope because, uh, it, it's one of those things where, like, I, I almost feel like I need to uninstall this stuff on my phone or put it behind the, uh, the parental control so that way it blocks me. Although I'll just get around those like any,  any good kid who can get around their, uh, parental controls, right? Like, uh, those, those kind of guardrails do not stop me. So I need to, to figure this one out personally because, uh, a lot of

[22:30](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1350s) these things are just, like, self-control. And in fact, when I did my video on YouTube, which has, like, two hundred thousand views, so go check it out, uh, a lot of the re- comments on there were like, "Just use self-control." But it's not that easy. You need to build in systems, right? Uh, let me just, let me fire up the use self-control machine. So

[22:50](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1370s) the survey's up here. If anybody wants to take it, I'll leave this QR code. Uh, it also links up to the YouTube video that we, we have on this topic, and the YouTube video goes into a bit more depth where we have interviews with experts, uh, psychologists. We interview industry leaders and about their experiences with AIs, people who work at AI companies, people who are coders who have a transition into building agentic engineers and all that stuff. Um, and give Syntax a, a subscribe on YouTube. We do all kinds of stuff,

[23:20](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1400s) teaching all kinds of stuff all the time. Um, and so thank you so much.

[23:33](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1413s) We got a couple minutes if we wanna do some questions. Is that cool? Does anybody have any questions?

[23:39](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1419s) Uh, on your agent in the video, you know, because there's a... The thing I was asking about that, does it help you the idea of like something is running out of your mind or disappeared from your mind?

[23:51](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1431s) Mm.

[23:51](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1431s) Is it something that you've thought about that has helped you so far?

[23:54](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1434s) Um, y- yes and no. There, there's times when it helps me. Uh, so the, the question being around T3 Code or any of these things like herdr or any of these things that, like, report, like, what's this working on. I think it has helped in the sense that I'm not checking, not going back to check. "How are you doing? How are you doing? How are you doing?" Sometimes T3 Code gets o- out of sync with that. I, I found that herdr maybe did a better job of, like, reporting what the status was, so I do find myself getting back into checking a lot. Um, but having those systems to report

[24:24](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1464s) whatever definitely helps, uh, because, uh, yeah, you-- otherwise you're just context switching constantly, which can really get in trouble. Yeah, for sure.

[24:36](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1476s) I want to dovetail into that context switching. So you talked about, uh, you know, some of people running multiple agents at a time and, uh, doing, you know, multiple streams of work. This is like context switching on steroids.

[24:49](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1489s) Yeah.

[24:50](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1490s) So has anybody actually measured the effectiveness of that? Like, "Yeah, I'm doing five things at a time," but am I doing them great or am I just creating a mega slop five X?

[25:02](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1502s) Yeah.

[25:02](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1502s) Or like has anybody actually benchmarked the effectiveness of work of like, "Hey, I'm just working with one agent on this one problem to completion," versus, "I'm working with five agents or 10 agents doing 10 things at a time, and none of them ever end up being any good."

[25:18](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1518s) Yeah. There was actually, I think it was Stanford, somebody did a report on that, and it was, uh, that developers were actually slower than they reported when using multiple agent. But I, I-- that report was pretty heavily criticized for a number of reasons. I also don't know, so I don't wanna like state that as fact. But I mean, I think you're not wrong about that because, um, I have found personally when I'm working on one thing and I'm focused on it and I'm more direct about it, it's better. I get it done, and I'm not like getting sidetracked on eight things. I think

[25:48](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1548s) my problem with coding even before AI was getting sidetracked down, uh, different pathways that are not relevant to what I'm working on. And the problem is, is that AI coding has made that worse because now if I have any idea that just pops up at any given point, I can go prompt and investigate that now I got two more threads open. So I, I would, I would suspect that honestly, that, that you're, you're onto something there. Yeah, absolutely.

[26:14](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1574s) Thank you.

[26:15](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1575s) Cool. Um-

[26:17](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1577s) Mention we're gonna be live later.

[26:19](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1579s) Oh, yes. The-- CJ and I are gonna be live later in the hallway at 12:40. We're gonna be talking all kinds of stuff. If you wanna come and ask more questions, we can do it live too. Um, I think that's all it for my time. Um, and you can check us out there, 12:40, we'll be there. Cool. Thank you.
