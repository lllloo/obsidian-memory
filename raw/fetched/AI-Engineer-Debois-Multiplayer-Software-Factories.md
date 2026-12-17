---
title: "Multiplayer Software Factories — Patrick Debois, Tessl"
description: Patrick Debois 現場演講與問答，涵蓋並行交付、意圖衝突、成本限制與共享工作流程維護
created: 2026-12-17
updated: 2026-12-17
source: https://www.youtube.com/watch?v=jff02Et8VvA
published: 2026-12-15
tags:
  - coding-agent
  - automation
---

> [影片](https://www.youtube.com/watch?v=jff02Et8VvA)，上架日以台灣時間計。以下為頻道原始說明與章節。文末以原片音訊在本機用 faster-whisper（base.en）轉錄，依時間合併相鄰句子，可能有重複、漏字或斷句，專名與問答辨識尤其不穩，引用請回聽原片。

## 影片說明

When every teammate runs coding agents, one main branch and one shared backlog become coordination problems. Patrick Debois maps the shift from solo coding to multiplayer software factories: dividing ownership, isolating context, resolving conflicting intent and testing combinations of changes. He connects those technical patterns to shared decisions, review risk and factory maintenance, then takes audience questions about budgets, product choices and the evolving delivery stack.

Speaker info:
- https://jedi.be/blog/
- https://concurrent.cd/

Timestamps:
0:00 - Why software factories become multiplayer
2:37 - Agent conflicts, CI costs and maintenance
5:29 - Splitting work and ownership
7:31 - Isolating more than code
8:37 - Negotiating scope and resolving conflicts
10:14 - Testing the combined intent of changes
11:41 - Merge trains and speculative queues
13:20 - Humans and agents on one shared board
15:45 - Fast feedback and human handoffs
17:35 - Shared decisions and smaller reviews
19:05 - Risk, canaries and recovery
21:47 - Keeping the team informed
23:14 - Becoming a factory engineer
24:54 - Q&A: deciding what to build
27:12 - Q&A: budgets and factory maintenance
28:34 - Q&A: platforms and familiar concurrency lessons

## 本機機器轉錄

[0:00](https://www.youtube.com/watch?v=jff02Et8VvA&t=0s) You see the yellow lambs know everything about you, right? You cannot escape that. Well, given that we mentioned the history of DevOps. We're talking about factories, and before the holy eye craze, this was a great thing.

[0:29](https://www.youtube.com/watch?v=jff02Et8VvA&t=29s) This was the factory. Continues delivery, CI systems. I guess, you know, role having this in our company, if you don't. That's weird. But, you know, that might be okay for your use case. And we kind of have this, you know, ticket, you owe us a human ticket, and it all progresses. Merged domain, bold, happy, deploy, right?

[0:51](https://www.youtube.com/watch?v=jff02Et8VvA&t=51s) When people talk about factories, quite often, I hear people talking about the factory as a solo factory. It's the factory working on their laptop. They have multiple agents and so on, before it actually goes to CI, right? So, that is not what I'm going to talk about, but it's also very cool, right? Like, I'm not saying you're not a factory.

[1:15](https://www.youtube.com/watch?v=jff02Et8VvA&t=75s) But what I'm saying is a factory that blends both actually together. So, I like this definition by John Cutler, who says, there's kind of the single player piece where you and your agents play solo with the factory, which is all cool. Then there's you sharing your skills, your context, you know, your MCPs and stuff with other folks in your company.

[1:42](https://www.youtube.com/watch?v=jff02Et8VvA&t=102s) That's kind of like a shared factory. You're reusing pieces that all other people are having there. The multiplayer is you have a pipeline and everybody's asking things about this. So, it could be sales, it could be marketing, it could be engineering. That's kind of what I'm talking about, right? So, kind of that multiplayer level.

[2:06](https://www.youtube.com/watch?v=jff02Et8VvA&t=126s) The talk split in two pieces. One is the technical part. All your agents are trying to hammer main, right? Which is happening? And the other piece is the ticket system, everybody's filing tickets in that one board. So, the tension that is the description, it's not your solo, it's like the whole thing in an enterprise in the org of working together on a factory.

[2:33](https://www.youtube.com/watch?v=jff02Et8VvA&t=153s) So, one main. If you turn on the factory in a not solo setting, you get pretty fast, way more PRs than you're used to. In your solo, you're already used to that a little bit, but if you turn it on, there's a multiplier effect that goes on.

[2:56](https://www.youtube.com/watch?v=jff02Et8VvA&t=176s) It's pretty cool. But now you see there's way more tripping over merge conflicts happening. Because, you know, my agent doesn't see what your agents are seeing and we're kind of all going to this together. If you have an even more fun, there's the Agent Turf Wars.

[3:19](https://www.youtube.com/watch?v=jff02Et8VvA&t=199s) You ask the feature, which was different than my feature, and the agents are trying to reconcile what that happened. Things you might not see on your local machine, because you're the decider. In this case, there are multiple people deciding what needs to be done, and that might have conflicts.

[3:39](https://www.youtube.com/watch?v=jff02Et8VvA&t=219s) The other fun aspect, remember that pipeline that we put everything through? That is the new bottleneck. My PR goes through all the others have to rebase, twiddling my tongues, waiting until that happens. The CI becomes immensely slow and expensive, what people most underestimate when they turn on the factories,

[4:04](https://www.youtube.com/watch?v=jff02Et8VvA&t=244s) that you're not only paying for the factory, you're also paying for more testing, more frequent things. Your credits go up in that piece. I'm not just talking about feature requests, which would be the fun thing. Now, all of a sudden, you have what I call agent incidents.

[4:25](https://www.youtube.com/watch?v=jff02Et8VvA&t=265s) It's a new kind of breed of tickets that's coming in, like the agent did this. Hey, what do you do? You have to solve this. I don't know. If you're running the factory for a while, the factory itself has maintenance. We had it internally, it's like, hey, we have five factory tickets being filed about the factory who owns this?

[4:51](https://www.youtube.com/watch?v=jff02Et8VvA&t=291s) It's just building and building up. The reframing that I want to do is, what if that concurrency is actually the new normal? You would see that creeping up in newer ways that people are working with. This is not a talk that will give you a canned solution, but I'm trying to give that overview of what people are trying, what people are experiencing.

[5:16](https://www.youtube.com/watch?v=jff02Et8VvA&t=316s) Maybe next conference, I can be doing more demos of kind of those things, but this is kind of where I'm at. Imagine you're on your agile team before your product owner set all the tickets in the board.

[5:36](https://www.youtube.com/watch?v=jff02Et8VvA&t=336s) You had your stand-up or planning meeting and said, I'm going to take care of this ticket. You're going to take care of that ticket. You had the reason I'm like, he knows Buck hands. That person knows that. There's like a separation that's going on. Now, when you think about that with agents, if you have directories, let's say billing, authentication, there's expertise and domains that you can carve a little bit of that split for agents.

[6:04](https://www.youtube.com/watch?v=jff02Et8VvA&t=364s) You work in this area, then it's not going to conflict in this area. If you take that even more technical, they can go lower level. This previous piece, a human can reason about a directory, a graph. But if you go what people are trying, is they're carving it up by file.

[6:24](https://www.youtube.com/watch?v=jff02Et8VvA&t=384s) You own this file, you own that file agent, we're kind of not putting in each other thing. We get even more granular, a function. You don't touch this function. You go there. And all the way up, we're saying which keystroke goes up. Multiple pieces are trying to solve this in that way.

[6:46](https://www.youtube.com/watch?v=jff02Et8VvA&t=406s) I'm not saying any one is the best strategy, but it's kind of trying to solve the splitting of the work to avoid issues of conflicts later down the street. So this is almost at planning phase that we're doing this. Now, imagine we split the work.

[7:06](https://www.youtube.com/watch?v=jff02Et8VvA&t=426s) The next thing the agent needs to say, I'm going to that work, right? Because there's a queue of agents waiting and they say, I claim this task and I'm just going to say, Hey, these are the files, the things that I'm touching. This is my ownership. And then it kicks off. All of this is kind of writing somewhere in a ticket that gives information about what is going on.

[7:31](https://www.youtube.com/watch?v=jff02Et8VvA&t=451s) But when the agent kicks off, there's another fun fact. We've all been focusing on doing splitting the work in a machine, maybe in a work tree. But there's more things to split. Should we freeze the world of the agent, right? Should we kind of say your test data is versioned and split?

[7:54](https://www.youtube.com/watch?v=jff02Et8VvA&t=474s) Your context is this few in the world right now. Because if everybody's changing things, what the agent is doing, we're losing control of our test. All of a sudden start changing. The agency is seeing things mid route. So you have started having tools that are almost like forking the whole thing.

[8:17](https://www.youtube.com/watch?v=jff02Et8VvA&t=497s) We're using a library disk, API, systems, versions, and going. That keeps it contained. So there's not too much change which is a typical thing. You're freezing the world and you can do the test, and then you kind of do the opposite. Imagine the agent split the work and so on.

[8:40](https://www.youtube.com/watch?v=jff02Et8VvA&t=520s) The agents are not always listening. a few things of strategies. If you think about this concurrency as concurrent programming, you can wait on the lock. There's one lock and then the other it's kind of like executing and so I could just retry and be stupid. Like, you know, I'm going to try and it does it again.

[9:02](https://www.youtube.com/watch?v=jff02Et8VvA&t=542s) But we can get smarter. And I think there was a talk today about what if agents start really negotiating the scope of what the initial ticket was. Because they're finding out they're learning what the codebase does, they're learning what makes sense in their session, and they're like updating the ticket. This is what you do as a developer. Well, we didn't know

[9:22](https://www.youtube.com/watch?v=jff02Et8VvA&t=562s) ahead of time this was having a conflict of these pieces as well. Now the agents are trying to do the similar thing. Now, imagine the agents is done. You would still have Git conflicts right now. So now the work is done. It's not during the work. We can have a similar conflict that we need to solve.

[9:48](https://www.youtube.com/watch?v=jff02Et8VvA&t=588s) I could just say redo. That's like a little bit like a rebase and going on. I can see more logical. I'm going to merge by function and that makes sense. And all the way up to, hey, I see this is coming. I'm already landing my PRs. I'm going to redirect you to kind of steer

[10:08](https://www.youtube.com/watch?v=jff02Et8VvA&t=608s) this away. So there's strategies to deal with those conflicts as well. There's a fun thing. A lot of people are focusing on, is this PR valid code? Did it do what actually I was meant to do on a ticket? I'm going to give you an example. I have a billing system and it has a function total

[10:33](https://www.youtube.com/watch?v=jff02Et8VvA&t=633s) to calculate the total. If that total, I'd say, don't calculate the total in dollars, but in dollars sense. It does all the work. You can do all the testing valid PR landed. At the same time, remember what we did in the context and so on, there's another agent who says, please build me an invoice

[10:59](https://www.youtube.com/watch?v=jff02Et8VvA&t=659s) page using the total function. Now, at that time, it didn't know there was going to be a change to dollar sets. So the invoice is still all of a sudden showing dollar sense, even though your tests would have passed perfectly on that one PR. So what people are doing now, is they're actually seeing

[11:22](https://www.youtube.com/watch?v=jff02Et8VvA&t=682s) whether the merges are not only verified in valid code and they pass the tests, but where the intent of the merging is still valid as well. So it's an interesting new way of kind of looking at PRs and reviews and call like merging pieces in. Now, the merge strings come in. I told you already

[11:46](https://www.youtube.com/watch?v=jff02Et8VvA&t=706s) about kind of rebasing and doing this stuff. There's a concept that I found which is called like speculative merge queue. So instead of just saying this kind of build was okay for this PR, this build was okay for that PR, the system is already trying to test combinations of the PRs.

[12:08](https://www.youtube.com/watch?v=jff02Et8VvA&t=728s) So that it knows ahead of time that those pieces, when they land, they can go true. And so only a specific thing needs to do the rebasing. And the rebasing is costly because it has to spin up the whole kind of thing again. So what I'm seeing in the industry is that there is a new

[12:30](https://www.youtube.com/watch?v=jff02Et8VvA&t=750s) infra layer, and you might not see that way, but there's a new infra layer. Git is being reimagined on concurrency. What else? The source control of course that Git, the pull requests changes how we think about that. All the planning boards are rethinking themselves for agents. So this is just

[12:54](https://www.youtube.com/watch?v=jff02Et8VvA&t=774s) new infrastructure, new way of infra layer that they're reinventing to have agents play well together in that field. So I hope that gives you a little bit of a sense of like the concurrency and the field that is emerging, which is similar to what is doing on your solo factory. But now we have to have strategies of kind of multiple users and agents that are not running by design together, but they

[13:20](https://www.youtube.com/watch?v=jff02Et8VvA&t=800s) have to collaborate in a good way. Second piece is the humans that need to collaborate. So in our factory, we switch from I'm solo developing to we're just asking on Slack.

[13:41](https://www.youtube.com/watch?v=jff02Et8VvA&t=821s) The agents we ask you to join in, the ID is not new, that's kind of dev in, but you see kind of this collaboration, multiple people, multiple agents in the room. What they're doing is almost like your planning stand up. They're understanding what kind of requirements you have. Somebody chimes in, the agents gives you some feedback, and kind of that is starting to land in the ticket. That's why

[14:05](https://www.youtube.com/watch?v=jff02Et8VvA&t=845s) those ticket system has to re-be reimagined as well. Similar to your coding agents who asked you questions before planning, those agents now in the chat will start asking questions, but not just to you to whoever was in the chat to kind of improve those pieces as well. So you see all the

[14:26](https://www.youtube.com/watch?v=jff02Et8VvA&t=866s) techniques that we have locally need to be reused when you put that on in a multiplayer factory. Product used to have the problem, better customer, Austin, hey, I want this feature. In the past, what happened was, hey, engineering, do you have time for me? Oh, I just put it on the board, put it

[14:51](https://www.youtube.com/watch?v=jff02Et8VvA&t=891s) on the backlog. That was kind of the answer. But the capacity there was a problem. What we see right now is, no, sorry, the intermediate state was, with the coding agents, the product owner said, I'm just going to find code it myself. You don't have capacity. I'll do it. The tension was, but

[15:14](https://www.youtube.com/watch?v=jff02Et8VvA&t=914s) that's not engineering grade. Like we can't merge it. Now we have to redo everything to do that. If you use the same factor, which is set up for engineering practices, the way engineering wants this, all of a sudden this becomes one flow. So you're passing, you can still do the vibe coding,

[15:34](https://www.youtube.com/watch?v=jff02Et8VvA&t=934s) like on preview branches and all that stuff. But you're immediately doing it, according to the engineering standards as well. Now, there is this tendency of some people are okay with going on chat and asking what to do, and it's sense of a ticket and goes off. Some people feel it is kind of

[15:59](https://www.youtube.com/watch?v=jff02Et8VvA&t=959s) slow. Sometimes you don't know what you want. Like faster iteration is maybe in your coding agent, instead of having the ticket, wait for the agent to come back to do something. So it's like fast feedback cycles and slow feedback cycles that we're having. But if it's running a synchronously, you don't care. But if you're iterating, you want to speed. Now the same happens actually if the

[16:23](https://www.youtube.com/watch?v=jff02Et8VvA&t=983s) agent is onshore, on the other side, not you being onshore, but the agent being onshore. So I find an example of somebody said, if the agent needs your help, it's not just going to ask on Slack, hey, I need clarification. It would just open up a fully pre-configured coding IDE for you to

[16:45](https://www.youtube.com/watch?v=jff02Et8VvA&t=1005s) jump in. It's like pair programming. And when you have explained this well, you close it off and you're back to the normal mode. So it's somewhere in between that I need my local agent to do something with an IDE or my CLI versus the factory is doing. So kind of that is an interesting dynamic that you start seeing. Similar to asking questions, we don't actually want questions. We want options.

[17:13](https://www.youtube.com/watch?v=jff02Et8VvA&t=1033s) You know, you see that in, again, in the coding agents locally, what do you want to do? A, B, or C, or other? It's just so much easier to have suggestions than like, what do you want to do? That's like an open field. Like it's really hard to comment on that open field. And the agents should do the same in that multiplayer game. Now, you might record all those lessons, maybe in whatever, you know,

[17:42](https://www.youtube.com/watch?v=jff02Et8VvA&t=1062s) store, you know, markdown files and your skills and so on. In this case, it needs to be more global. So every decision, and that's why a lot of these tools start having a ledger. Some say, oh, we're just going to start it with a ticket, but it feels like the wrong way to me. Like it's not set up. It's just for tickets. It's not for searching the tickets, but maybe some kind of new hybrid

[18:05](https://www.youtube.com/watch?v=jff02Et8VvA&t=1085s) infrastructure or solution will get there. And so it knows who did what, what decision was made. So it's a little bit like your git commit and the log there, but also on the decisions on the ticket and pieces there as well. The other thing is that when everybody's sending you these things,

[18:25](https://www.youtube.com/watch?v=jff02Et8VvA&t=1105s) and this is universally, you know, true, just makes smaller changes. It's the agile thing. Just make a smaller change. Or if you did a big change, present it to me in smaller chunks so I can do easier reviews. So what you really want is you want to have people spend their time

[18:50](https://www.youtube.com/watch?v=jff02Et8VvA&t=1130s) on review. And we know that, right? Every talk will tell you the bottleneck is review. And when people kind of tell that to me, like, I don't look at the code anymore. I say, it's great. And then I ask the question, what is the worst thing that can happen? Well, my blog is down.

[19:10](https://www.youtube.com/watch?v=jff02Et8VvA&t=1150s) Okay, you know, that's totally different than I took down the bank or it cost me a couple of million. So we're so obsessed by improving the likelihood of it going wrong by providing better context, by having a harness and improving all the things. What you should do additionally

[19:33](https://www.youtube.com/watch?v=jff02Et8VvA&t=1173s) is understand the risk. If you know the risk is low, let's say updated documentation page is a completely worse of difference than your authentication. It is very easy to know because one is in the folder docs being touched and the other one is in the folder authentication. So you kind of remember

[19:57](https://www.youtube.com/watch?v=jff02Et8VvA&t=1197s) the file structure and the code owners also is very beneficial to understand which piece of this. We're reinventing DDD, but it's all cool. Now, there's different layers. So I could say, go to production. There's others ways we learned a canary release. Let's slowly release and see

[20:19](https://www.youtube.com/watch?v=jff02Et8VvA&t=1219s) what happens, right? We can roll back. Which is good. If it's high, it still needs you. So when people talk about the dark factory, they very much have the goal fully automated by kind of agents going production. That could be suicide for your business. I think I want you to understand that it's a

[20:43](https://www.youtube.com/watch?v=jff02Et8VvA&t=1243s) layer thing. Some pieces are okay with a different risk level. Now, understanding the risk for your business is probably hard sometimes for you as a developer. You don't know what's going to happen. So you might have to have a conversation. Now, there's a piece of reducing the likelihood

[21:06](https://www.youtube.com/watch?v=jff02Et8VvA&t=1266s) with better coding and harnesses. There's the calculating the risk. And then the third piece is when it goes wrong, what is the kind of impact? Can we kind of roll back very easily or not? So this is very standard CICD practice. But we can also think about like, hey, if my architecture

[21:27](https://www.youtube.com/watch?v=jff02Et8VvA&t=1287s) can easily recover the data, or if my architecture could easily change it back to a certain state for a user, that's design. And that helps me going through. So that's the picture that I want to have you on risk and validating there. I work from remote for TESL. And I usually have the problem

[21:52](https://www.youtube.com/watch?v=jff02Et8VvA&t=1312s) like engineering sits in London. And they're all cozy in their offices and talking about the stuff. And I was like, hey, what are you doing? If I'm lucky, I get like a message on Slack or on Ocean, I can see it. When we turned on the factory, everybody felt out of the loop. Because there's so much changing. Nobody could keep up. So I started seeing more kind of

[22:19](https://www.youtube.com/watch?v=jff02Et8VvA&t=1339s) summaries. Today, the factory did this. And this is not only useful for engineering to keep up. We did the same thing. Okay, engineering, we built these features, technical blah, blah, blah. Sales, the new features are available. Support here is your new documentation that you need

[22:39](https://www.youtube.com/watch?v=jff02Et8VvA&t=1359s) to kind of understand. So you see, your factory can also help that communication piece. That was really hard to coordinate in the past. So maybe your agents will need your attention. But what we really want is we want skills and context and harnesses for the routine

[23:00](https://www.youtube.com/watch?v=jff02Et8VvA&t=1380s) and people dealing with the exception. So that's kind of where you design for. You're doing that locally, but in the multiplayer, it's very similar. Now, you as a developer have two choices. I'm going to be the person who writes all the tickets and

[23:21](https://www.youtube.com/watch?v=jff02Et8VvA&t=1401s) kind of goes on Slack and tells it all about the functionality that I want. And I know a lot of coders did not sign up for that because they said like, I want to do this technical work. And yes, we can provide technical pieces as well in the specifications. It's not only kind of features. But what I saw is the dynamic also changes that.

[23:42](https://www.youtube.com/watch?v=jff02Et8VvA&t=1422s) The maintenance of the factory itself is almost like a platform T, not for cloud, but for coding. They maintain conflicts in your context. They make sure the coding agents are updated. So the factory engineer is designing the factory and maintaining the factory as well.

[24:02](https://www.youtube.com/watch?v=jff02Et8VvA&t=1442s) So that might be a fun new job for you to grow into after you kind of build your own factory. He's like, okay, I can have this not only for myself, but for the whole company. So I hope this gives you some insights of how the dynamic is changing, the products are changing, people are trying to find solutions, concurrency on the code, concurrency on making decisions

[24:25](https://www.youtube.com/watch?v=jff02Et8VvA&t=1465s) by the humans. Now, the fun thing is, now it's not just humans on Slack and then the agent doing the factory. I'm delegating my decisions to my agent who talks to the other agents of the factory and does it for me. So my advice is, praise yourself, we're not there yet. We're at fun times ahead.

[24:52](https://www.youtube.com/watch?v=jff02Et8VvA&t=1492s) And I hope you're doing it well. That's a good question.

[25:13](https://www.youtube.com/watch?v=jff02Et8VvA&t=1513s) Yeah. Yeah. Yeah. So the role of the project manager is more and more saying no, but there is kind of another futuristic thinking about this. Right now, we put one version in production.

[25:35](https://www.youtube.com/watch?v=jff02Et8VvA&t=1535s) And we often say no to features that are not universal or one of us for customers. But what if the factory could maintain the one-offs in different versions for customers, taking this to another level and doing this on the flipside? My customer has a factory.

[26:00](https://www.youtube.com/watch?v=jff02Et8VvA&t=1560s) We have a product. They can build on top of our product their personalization. So this is like not fine-coding internally, but your customer's fine-coding on top of your product. So, yeah, the one-offs, the pieces, they don't like the local here, then they'll need these features,

[26:23](https://www.youtube.com/watch?v=jff02Et8VvA&t=1583s) you know, all the things the product do. But you're right saying no. And then on their other hand, there's probably new capabilities that open up for saying yes to other pieces as well. So I want to say thank you for listening in. I take a few more questions. You can, of course, try our factory. If you want to have the slides for reference, just send me a demo. I only send

[26:46](https://www.youtube.com/watch?v=jff02Et8VvA&t=1606s) you the slides if you give feedback. Good or bad. I don't care. But you need to send feedback and not just like giving the slides. I'm also trying to document all these kind of different ways that people are working by researching the internet. I'm putting this together on a site called concurrent.cd. So you're happy to kind of research there as well. So I'll take your questions now.

[27:08](https://www.youtube.com/watch?v=jff02Et8VvA&t=1628s) Sure. Thank you. Question is, what is your team currently graphing with in terms of like maybe one or two of the challenges or problems that you're trying to resolve and just curious like what's kind of leading edge on? This is what the end is. Yeah, so the we're needing to do a better job at their runaway

[27:33](https://www.youtube.com/watch?v=jff02Et8VvA&t=1653s) agents. Probably the next thing is not just like the feature working and so on, but is it like rotting within the cost constraints? So that is one that we're currently working on. It's more like giving a budget on the feature. Similar to your question, like should we build this? Like

[27:53](https://www.youtube.com/watch?v=jff02Et8VvA&t=1673s) how much effort and cost do we want to put in there? The other piece is probably more maintenance automation from the factory itself. You know, context goes still, skills, decoding standards go away. So while you could look at that on a maybe on a commit level

[28:19](https://www.youtube.com/watch?v=jff02Et8VvA&t=1699s) and check it there, sometimes you need to do the maintenance loop more, let's say like every week or every night, you kind of do maintenance tasks on your code that you couldn't do you know on the commit level, but you have to watch more holistically. That makes sense? Cool. Sure.

[28:41](https://www.youtube.com/watch?v=jff02Et8VvA&t=1721s) I'm very concerned about you. They recently launched the my name on ACE, I think it's related. Very much remind me. Sure. Yeah. Just talked about. So actually, my question to you is, you know, what one is like, what do you think the key differences are? And also more broadly,

[29:02](https://www.youtube.com/watch?v=jff02Et8VvA&t=1742s) do you see eventually this multiplayer factory's platform will be more absorbed into the existing players like in love, like no cursor or other existing platform or do you think it justifies us to become a new company because of the new assets? Yeah.

[29:27](https://www.youtube.com/watch?v=jff02Et8VvA&t=1767s) So when people ask me the future of DevOps, I said, like, I can only tell you what that happens when I know how Dev is evolving first. Now that meant that I had to leave a little bit my DevOps buddies by saying like, Hey, you know, hold on, hold on. What I see now is all those players are getting back into the field, like the, the GitOps, the circle, CI's, all those players are,

[29:51](https://www.youtube.com/watch?v=jff02Et8VvA&t=1791s) Hey, we can run sandboxes. We can run like orchestrators. We've done this for years on Kubernetes and all that stuff. So that field is getting back in that game. There's the AI companies that say like, well, we can get into that CI game. So, and then there's the middle ones that have the kind of niche,

[30:11](https://www.youtube.com/watch?v=jff02Et8VvA&t=1811s) like, you know, for a while, the unique thing that nobody else has that might be able to sell, but maybe get, will get bored by others. Like copying things is so easy in a way and also so hard. So that, that tension is hard to predict. Like who will win kind of that game? But I've seen in the

[30:33](https://www.youtube.com/watch?v=jff02Et8VvA&t=1833s) past, not in the iCoding, but in the product, when they had to do more of kind of the operational site, they usually started having, they couldn't sell it. They didn't always have kind of the perfect note. No, of course, you know, and Tropic and opening eyes, they know how to do things at scale. So,

[30:53](https://www.youtube.com/watch?v=jff02Et8VvA&t=1853s) I'm not talking about that. They could do anything they want in on a plan of course. So, but yeah, cool. Sure. What interesting thought I have, you used to have this version control plus subversion. I don't even remember. Oh, I go way more back than that. But yeah, yeah.

[31:18](https://www.youtube.com/watch?v=jff02Et8VvA&t=1878s) This thing, a lot of this problem is easier. It's subversion. You think about it, like you're rebasing you. Like, it's subversion. You don't have to do that. It's just a simple non-conflict resolution. Yeah. But so, what's quite often is, I'm not saying like, okay, concurrency programming, right, there's something interesting there. Kubernetes, there's like learn things we

[31:41](https://www.youtube.com/watch?v=jff02Et8VvA&t=1901s) don't learn there. There's like postings and a role kind of reinventing the wheel in a certain way. So, you're correct. Like, it's not like new new hardly ever is, but it's like, how do you apply it, and how you kind of like package this up right that way. We're probably at time or not. Okay. Cool. Thank you very much. You can find me after the talk.
