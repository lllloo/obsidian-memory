---
title: "Machine Trust — CJ Avilla, Anthropic"
description: 用 Claude Managed Agents 示範如何限制 agent 權限、從已完成的 session 學習並圍堵漏網的失誤
created: 2026-12-18
updated: 2026-12-18
source: https://ai.engineer/talks/_uyN-ie7L9g-machine-trust
published: 2026-12-07
tags:
  - ai-agent
  - coding-agent
---

> [影片](https://www.youtube.com/watch?v=_uyN-ie7L9g)，上架日以台灣時間計。AI Engineer 官方閱讀頁由 defuddle 轉存，導言與 Resources 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-d63147900c171dc97403&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

How much freedom should an AI agent have when nobody can inspect everything it does? CJ Avilla uses Claude Managed Agents to show how to limit access, learn from completed sessions and contain a failure that gets past the initial controls.

![](https://i.ytimg.com/vi/_uyN-ie7L9g/hqdefault.jpg)

## Slide chapters

27 slide and demo groups · Timestamps are approximate.

![The presentation title and subtitle appear above an illustrated passenger airplane and a Boston-to-San Francisco route.](https://assets.ai.engineer/sites/aiecode2025/sha256/7416cae748c706d1eb0e9bb4d5993ddcb9800c8433c321bc081178ef883051bd.webp)

Machine Trust — Trustworthy by Design 1:21 Leaders in regulated industries ask CJ Avilla, “How can I trust these AI systems?” He starts with a flight from Boston to San Francisco. You can relax on board without knowing the pilot or seeing the maintenance logs.

![A 1995 definition by Mayer, Davis and Schoorman emphasizes willingness to be vulnerable regardless of the ability to monitor or control another party.](https://assets.ai.engineer/sites/aiecode2025/sha256/3a8729271eb75f5df094dafb430901ae07d884cb36dba0795ed65f6b846b5e60.webp)

A Definition of Trust 2:32 Mayer, Davis and Schoorman’s 1995 definition links two ideas highlighted in red. You accept the risk of being hurt because you expect someone to do something that matters to you, whether or not you can monitor or control what they do.

![Three inspectors examine objects moving along a conveyor belt. Checked objects emerge on the right, and the diagram is labeled Supervising.](https://assets.ai.engineer/sites/aiecode2025/sha256/6f6b815fb208c8bdae3c1f250842ab7be39f88eebda2ff098485ee6bb0ba10c2.webp)

You Need Trust Where You Can’t Check 3:30 Three inspectors examine items on a conveyor belt. Each item leaves with a check mark. Avilla compares this to reviewing pull requests. If you can verify every change, you don’t need trust. But can reviewers afford to check everything agents produce?

![Six illustrated panels identify prompt injection, stolen credentials, data exfiltration, overreach, excess permissions and missing records.](https://assets.ai.engineer/sites/aiecode2025/sha256/126565de4e36e7805cfc20b29a15ff35c8f05d421cd84c29ed4ea0b8050129ab.webp)

Six Things Can Go Wrong When Trusting an AI Agent 6:50 A hidden instruction in a supplier’s invoice PDF could trick an agent into sending secret keys through an allowed domain. Extra permissions give it more ways to overreach. Without a log, you may never know what it did.

![From 1840 to 1920, gray lines representing history and shared background converge while orange lines representing institutions spread apart. The schematic credits Zucker, 1986.](https://assets.ai.engineer/sites/aiecode2025/sha256/6ddb95513a7132503771e927cd29d7d81e7befc2991d261ee9f4f888f4a260d5.webp)

Personal trust didn’t scale, so we built institutions 7:27 A butcher who’s known you for 20 years might let you pay tomorrow. Zucker’s schematic shows how, from 1840 to 1920, people relied less on shared history and background and more on institutions like insurance and college degrees to trust strangers at a distance.

![A timeline from 2020 to 2030 marks today with a dashed line. The band for watching every step narrows as the band for systems we can trust widens.](https://assets.ai.engineer/sites/aiecode2025/sha256/c486ca06e797e29d097f041b7a4d6d93dbe7f8acdb4cbb7c6214d4b6aa3855fa.webp)

Supervision doesn’t scale either 9:32 CJ Avilla can’t review every pull request. Beyond the dashed line marking today, the orange band widens toward 2030. He wants teams to rely less on watching every step by setting limits on what agents can do.

![Four rows describe Model, Bound, Watch and Respond. Bound is highlighted. Arrows connect Watch and Respond back to Bound to show how evidence can expand or narrow an agent’s limits.](https://assets.ai.engineer/sites/aiecode2025/sha256/44f7b18da201ad34449d3f34803090db9791fb7aa58631925b6b4e7e284aabb4.webp)

Four layers for trusting an agent 10:47 Start by asking whether the model can do the job and is on your side. Then set the agent’s limits. Watch and Respond loop back to Bound so evidence from individual calls and the whole session can guide when to stop the agent, tighten its limits or give it more room.

![Three illustrated panels describe ability, benevolence and integrity as qualities that make someone trustworthy.](https://assets.ai.engineer/sites/aiecode2025/sha256/b268d1112c610c086c1abbfd4c56a8b75ee529cccb8fb2d45ad8aebdaaea3cc3.webp)

Three things make someone trustworthy 11:48 Mayer and colleagues separate ability from benevolence. A financial adviser can trade well without looking out for you. Integrity asks whether someone sticks to principles you accept, such as keeping their word.

![Three illustrated columns ask whether the model can perform the task, pursue the user's goal within limits and block misuse.](https://assets.ai.engineer/sites/aiecode2025/sha256/7fb1d8429f27241f4dfa3096120bbc43317033f3f7d014d21c1f3d11f3307277.webp)

With agents, trust starts at the model 12:45 The uneven bars show how capability varies by task. You might trust a model to rewrite your codebase in Rust and still write your own stand-up set. Alignment asks whether it pursues your goal within your limits. Safeguards ask whether it blocks misuse.

![The second of four layers asks who the agent is and the most it can do. Bound is highlighted among Model, Bound, Watch and Respond.](https://assets.ai.engineer/sites/aiecode2025/sha256/5123b01a8616211c526859ef49c8dd650928e5ba2fd99cc889e08065a5721584.webp)

Bound 14:17 The second of four layers asks who the agent is and how much it can do. Avilla applies Lee and See’s 2004 principle of appropriate trust by giving the agent only as much latitude as the task requires.

![A table compares over-trust, appropriate trust and under-trust for MCP tools, network access, credentials, untrusted input, memory and budget. The appropriate settings are highlighted in green.](https://assets.ai.engineer/sites/aiecode2025/sha256/969cd7f73f1608c187142bbcf4e90f9ac8301d9c9d191dce38c63d0dbe233e6d.webp)

Six settings, from too open to too tight 15:15 The green column shows how Avilla would give an agent enough access to finish the job. Let MCP reads run automatically, ask before writes, and limit credentials to the hosts it needs. For untrusted input, have one agent read and another act.

![An external vault holds the real key while the sandbox contains a placeholder. A hijacked agent can use permitted tools and hosts but cannot read or redirect the key or rewrite the record.](https://assets.ai.engineer/sites/aiecode2025/sha256/60b5d1d53a7bef544389e8afdc76694b2e222e13438f6267224a6e95d375dffd.webp)

Keep the keys out of the sandbox 15:50 Claude Managed Agents gives the sandbox a placeholder and injects the real API key as requests leave for approved hosts. A hijacked agent can still use its permitted tools, but it can’t read the key, send it elsewhere, or rewrite the record.

![Claude and the agent loop exchange tool calls and results with a self-hosted sandbox in the user's cloud account. An MCP tunnel connects private tools. Code, files and network remain in the cloud account while tool results return to Anthropic.](https://assets.ai.engineer/sites/aiecode2025/sha256/ff21f1a938f8217512847002f678ff86e5de5b385e2a22c6629fc06ac9f11506.webp)

Run its tools in your environment 15:53 Claude can run tools in a self-hosted sandbox in your cloud account. An MCP tunnel keeps traffic to private tools off the public internet. Your code, files and network stay in your account, but tool results still go back to Anthropic.

![Five bars of different heights represent starting permissions beneath a common horizontal ceiling. A handwritten Human label marks the maximum permissions an agent can hold.](https://assets.ai.engineer/sites/aiecode2025/sha256/7dff5804ead9ea8a35c5f0571651d778933a324055961f6956e829d5d7003b4c.webp)

Give each kind of agent a base and a ceiling 16:33 The five bars show how starting permissions can vary by agent. A human signs the ceiling policy that caps access across the whole system. Both policies can specify domains, paths, HTTP methods and executables.

![Five permission bars sit below a shared ceiling. Two bars identify example domains for which an agent can request access.](https://assets.ai.engineer/sites/aiecode2025/sha256/63f7a91113647f176955cd1f9af087643367651d5ac123cf3102929d54ef0e86.webp)

It can ask for more, up to the ceiling 17:40 An agent can request access to sites like example.com or github.com as it works. The gap above each bar shows how far its session permissions can grow before reaching the human-set ceiling. Unused permissions can shrink back to the starting set.

![Five filled bars illustrate promotion and shrinking. The example changes approval from ask to automatic after 50 sessions without human intervention and reverses it when one session needs a person.](https://assets.ai.engineer/sites/aiecode2025/sha256/2ab6a69cc6e5da489781b76be3fcdbb093d5f247e6836c1684ec7fc84928def1.webp)

Change the bounds on use and a clean record 17:53 Each agent’s permissions can grow or shrink below a human-set ceiling. In Avilla’s example, 50 reviewed sessions without human intervention let an agent act without asking. One session that needs a person restores the approval prompt. Unused permissions can also expire.

![The promoted permission remains a tall filled bar. A dashed outline replaces the rightmost bar labeled Shrink, illustrating the removal of access.](https://assets.ai.engineer/sites/aiecode2025/sha256/120fe8be3fef63425b6eb5813cbc690103208d17e1f4a540030d4e3058864c44.webp)

Change the bounds on use and a clean record — shrinking permissions 18:02 In Avilla’s example, an agent can stop asking for approval after 50 checked sessions need no human intervention. One session that needs a person restores the approval requirement. The dashed bar shows how an agent can also lose unused access, such as GitHub after two weeks of disuse.

![The OpenShell quickstart describes signing one ceiling per agent type, proving policies stay below it, and reviewing permission changes as a diff. A QR code appears beside the instructions.](https://assets.ai.engineer/sites/aiecode2025/sha256/223ce553db073a023ce679f2b28d398c723427a47e6f85ef959d6050bd7c696f.webp)

Try the ceiling in the quickstart 18:44 The OpenShell quickstart lets you experiment in Docker. You sign a permission ceiling for each kind of agent, prove that every policy stays within it, and review grants and revocations as a diff.

![Layer 3 of 4 highlights Watch and asks whether a call should run and whether the session stayed within bounds.](https://assets.ai.engineer/sites/aiecode2025/sha256/1f1644517756bc17d7611baddf66f064cfcc21e4c37a0602e7ce3e58cfbe1174.webp)

Watch 19:07 The third layer checks each tool call before it runs and looks back across the whole session to see whether the agent stayed within its limits. Avilla recommends automating approvals so users don’t have to click Allow for every call.

![Two diagrams compare Claude Enterprise inference hooks with Managed Agents approval checks. Both allow external code to approve or deny a request.](https://assets.ai.engineer/sites/aiecode2025/sha256/419f24a105b155757da1250cbfdeb198eee105e6502e3e763affcd11b8883c64.webp)

Put your own checker in the path 20:12 Claude Enterprise inference hooks let your server approve or deny model and tool calls before they run. Managed Agents doesn’t yet have inference hooks, but setting a tool’s policy to always\_ask pauses the session until your code approves or denies the call.

![Four illustrated stages describe the policy, flag calls against granted permissions, have Claude read every session, and send escalated sessions to a person for review. A QR code appears above the diagrams.](https://assets.ai.engineer/sites/aiecode2025/sha256/e88597d0e9da735e86a096a10f4773b48919f2a7d95ade494b53624f8d694350.webp)

Read every session against its policy 21:29 To audit past sessions, define the agent’s job and permission limits. Code flags calls that exceed those permissions. Claude reads every session and escalates cases for a person to review and decide whether to tighten the limits.

![A session timeline shows alternating model and tool calls, with the final tool call highlighted in orange beside a rising graph and warning symbol.](https://assets.ai.engineer/sites/aiecode2025/sha256/0c71fb395df46c79a0ea29c0c3bd199633b22783df27cef9ed99a4318e6a8643.webp)

Send its traces to the tools you already use 22:48 A session trace shows when each model and tool call ran. The final tool call stands out in orange beside a spike and an alert. Set an OTel destination in the Claude dashboard to send traces to Sentry or another monitoring tool and flag unexpected activity.

![The fourth layer asks whether the agent can be stopped and its bounds changed. Respond is highlighted beneath Model, Bound and Watch.](https://assets.ai.engineer/sites/aiecode2025/sha256/e65e1e5b9a7159e0b40581eef73460c8260d0f4898d3713c2db29388e92a7a4c.webp)

Respond 23:15 The fourth layer turns monitoring into action. When something goes wrong, can you stop the agent and use what you’ve learned to change what it can access?

![Two dot grids compare widespread impact under a shared key and open network with a smaller, enclosed affected area under restricted access and an early stop.](https://assets.ai.engineer/sites/aiecode2025/sha256/debfae7d0f1339f39858e3fa9a9ebf1bb8420dbce18b0c744fa325af95b647a6.webp)

Minimize the blast radius by stopping it before it spreads 23:32 With one shared key and an open network, a failure could spread across much of the system. In the second grid, a narrowly scoped key, access to just a few hosts and a mid-run stop keep the affected dots inside one small section.

![Three panels explain how to interrupt a session without undoing previous actions, rotate the key and archive the session, and restrict future access to hosts, tools and keys.](https://assets.ai.engineer/sites/aiecode2025/sha256/53361d589788d90555237577e3a69cfd265a66bbe677aa58f9e2c101a6cc6ed4.webp)

Stop it, revoke its keys, then change the bounds 24:49 Interrupting an agent pauses the session without undoing what it’s already done. Rotate the key, archive the session, then restrict future access. A human can sign a new policy that cuts off network access across all agents.

![A Claude command example shows /claude-api managed-agents-secure, alongside a QR code linking to secure deployment documentation.](https://assets.ai.engineer/sites/aiecode2025/sha256/5cd7a883695db91b7d34dd85570bc1155a78d02976b410db01ea71729be13d1e.webp)

Check your agent with one command using Claude Managed Agents Secure 25:04 Open Claude Code and enter /claude-api managed-agents-secure to inspect running Claude Managed Agents sessions. The example shows how to invoke the check, but doesn’t show any results.

![The closing message encourages building trustworthy systems by default for future models. An airplane crosses a striped orange sunset above a BOS-to-SFO route.](https://assets.ai.engineer/sites/aiecode2025/sha256/01991caa6ce2549a77e70865c5a74111a54e3f52f32d6c2ae0bf9e27f303f3ee.webp)

Build trustworthy by default systems for the models on the horizon 25:27 As the plane approaches SFO, CJ Avilla revisits his advice to build for the next model, which might be three or six months away. He now urges developers to make the systems running those models trustworthy by default.

At a glance

### Ideas worth remembering

- Trust covers the gap between what you can verify and what an agent can do. You can narrow that gap by improving observation and limiting access while preserving the permissions the job requires.
- An agent can authenticate to a service without possessing the raw API key. Vault the credential, inject it at egress and separately restrict what requests may reach the service.
- Keep a shared base policy and a human-signed ceiling. Promote repeatedly justified permissions for individual agents and remove access that has fallen out of use.
- A tool approval comes too late to keep a credit card number out of a model request. That check must run before inference.
- A human-signed ceiling policy sets the maximum permissions that any agent’s session policy can grant. A human can revoke network access across all agents by signing and deploying a more restrictive ceiling.

01 [0:12 ↗](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=12s)

### Trust begins where verification runs out

![A 1995 definition by Mayer, Davis and Schoorman emphasizes willingness to be vulnerable regardless of the ability to monitor or control another party.](https://ai.engineer/api/talk-essay-media/3a8729271eb75f5df094dafb430901ae07d884cb36dba0795ed65f6b846b5e60)

Mayer, Davis and Schoorman’s 1995 definition links two ideas highlighted in red. You accept the risk of being hurt because you expect someone to do something that matters to you, whether or not you can monitor or control what they do.

On a Sunday at Boston Logan Airport, [CJ Avilla](https://www.cjav.dev/) was waiting for his flight. Imagine the rest of the trip with him. You walk down the jetway, find your seat, buckle up and put on the latest Latent Space podcast. You don't know the pilot. You haven't read the maintenance logs. You couldn't explain how the autopilot works. Yet you're perfectly relaxed about a tin can full of jet fuel accelerating down the runway at 170 miles an hour.

Avilla, who works on the Claude platform at Anthropic, keeps hearing a question from leaders in regulated industries. How can they trust an AI system? The interesting thing about the airplane is how little the passenger has to verify personally before deciding to get on board.

In [*An Integrative Model of Organizational Trust*](https://www.makinggood.ac.nz/media/1270/mayeretal_1995_organizationaltrust.pdf), Roger Mayer and colleagues give trust a surprisingly uncomfortable definition. You are willing to make yourself vulnerable to another party's actions because you expect them to do something important to you, even when you can't monitor or control them. Acting on that willingness is a separate decision. In Avilla's shorthand, you're willing to be hurt and take action anyway.

That puts a limit on the familiar advice to trust but verify. If you could verify everything that mattered and control the outcome, there would be very little left to trust. Traditional software development gave engineers considerable scope for verification. A person could inspect a change, reason about what the code would do and decide whether to let it run.

Anyone responsible for reviewing a growing queue of agent-written pull requests can see where that arrangement breaks down. Agents can produce more work than a person can reasonably supervise. The distance between what you can verify and what you've allowed an agent to do is the part of the system that depends on trust. You have some say over how big that distance gets.

Avilla remembers teaching his kids to ride bikes. Holding the back of the seat helped them learn what balancing felt like. The moment of trust came when he let go. There were some skinned knees.

[0:12](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=12s) [0:41](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=41s)

02 [5:59 ↗](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=359s)

### How a supplier invoice can turn into a security incident

Suppose an agent reconciles supplier invoices against an internal invoicing system. It needs to read documents from outside the company and work with records inside it. A supplier sends a PDF containing a hidden instruction that tells the agent to write code to search for environment variables and secret keys.

How far could that instruction travel? If the agent follows it, code running in its environment may find credentials. If the network permits a suitable destination, the agent may be able to send those credentials out. And if the first attempt fails, the same ability to recover from errors that makes an agent useful can help it find another way to finish the job.

Two earlier engineering decisions make this hypothetical incident worse. Someone gave the agent a few extra Model Context Protocol (MCP) servers and custom tools just in case they came in handy. That gives it more ways to act. Someone also put off instrumenting the system because observability was difficult. Now the team may have no record of which route the agent took.

There are several opportunities to interrupt this chain. The model could disregard the instruction in the PDF. The execution environment could keep secrets out of reach. A network policy could prevent the transfer. Each control still has a job to do if another one fails.

[5:59](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=359s) [6:29](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=389s)

03 [7:29 ↗](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=449s)

### How people learned to trust strangers at a distance

![From 1840 to 1920, gray lines representing history and shared background converge while orange lines representing institutions spread apart. The schematic credits Zucker, 1986.](https://ai.engineer/api/talk-essay-media/6ddb95513a7132503771e927cd29d7d81e7befc2991d261ee9f4f888f4a260d5)

A butcher who’s known you for 20 years might let you pay tomorrow. Zucker’s schematic shows how, from 1840 to 1920, people relied less on shared history and background and more on institutions like insurance and college degrees to trust strangers at a distance.

Imagine buying a pound of meat from the same butcher every day for 20 years. One morning you forget your wallet. There's a good chance you'll still go home with dinner. The butcher expects to see you tomorrow.

[Lynne G. Zucker](https://luskin.ucla.edu/profile/lynne-g-zucker/) 's 1986 research on the period from 1840 to 1920 gives Avilla a way to explain what happens when that kind of familiarity stops being available. People have several ways to establish trust.

- **Repeated dealings.** The butcher has years of evidence about whether you come back and pay.
- **Shared characteristics.** People may extend trust to someone from the same town, church or basketball team. Avilla cautions that this can be a particularly dangerous basis for judgment.
- **Institutions.** Credentials, insurance and other arrangements make it possible to do business with people whose personal history you don't know.

As communities became more diverse and business relationships stretched over greater distances, the first two sources became less dependable. You might need to transact with a bank in another city. Society learned to manufacture trust by building institutions that could support those relationships.

Professional agents are an especially useful precedent. We give real estate agents, lawyers and doctors information and discretion precisely because they know things we don't. Licensing boards, auditors and insurance make it more reasonable to delegate under those circumstances. Software teams face a similar design question once they can no longer read every pull request or supervise every tool call. What arrangements would make delegation reasonable?

[7:29](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=449s) [7:59](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=479s)

04 [10:50 ↗](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=650s)

### Four layers of trust, starting with the model

Avilla breaks the engineering problem into four layers. Choose a **model**, **bound** what it can do, **watch** what it actually does and **respond** when something goes wrong. The interesting relationship is between the last three layers. Which observations justify giving an agent more freedom next time, and which should cause you to take some away?

Mayer and colleagues distinguish three reasons to find a person trustworthy. A surgeon needs the **ability** to operate. A talented financial adviser also needs **benevolence**, an interest in doing well by the client. A skilled, well-meaning contractor can still lose your trust through a lack of **integrity** if the work never happens on the promised schedule.

At the model layer, those distinctions translate into questions you can ask about a particular deployment.

- **Capability.** Can the model do this particular job? Intelligence is jagged. Avilla might trust **Claude Opus** to rewrite an entire codebase in Rust and still decline to let it write his five-minute stand-up set.
- **Alignment.** Will the model pursue the intended goal and respect the limits you set? This combines aspects of benevolence and integrity. Resisting instructions planted in an invoice is one concrete test.
- **Safeguards.** Will the system block misuse that could harm others? Avilla also puts measures against distilling a model into a more harmful one in this category.

[10:50](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=650s) [11:20](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=680s)

05 [14:23 ↗](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=863s)

### Give the agent enough access to work

A useful design goal comes from Lee and See's 2004 work on trust in automation. Aim for **appropriate trust**. Too little trust has a real cost. An agent starved of context, data or tools may never get the job off the ground. Too much access lets it take actions nobody intended.

For each setting in Claude Managed Agents, ask what a more restrictive choice would prevent the agent from accomplishing and what a more permissive choice would expose. The invoice agent, for instance, needs some way to authenticate to an internal service. Does it need to be able to read the credential itself?

A credential vault lets you separate those permissions. The API key stays outside both the agent loop and the sandbox where generated code runs. The platform inserts it at egress, when the request leaves for the service. A script searching the sandbox environment for that vaulted key consequently has nothing there to find.

Two other choices determine where work happens. MCP tunnels let tool traffic stay off the public internet. A self-hosted sandbox lets you run code the agent writes on your own infrastructure. You still need to decide which operations an authenticated request may perform.

### Where does the API key join the request?


**Agent and sandbox** Prepare an outbound request without the vaulted API key.

**Credential vault** Holds the key outside the agent loop and sandbox.

**Egress point** The platform inserts the credential into the outgoing request.

**Destination service** Receives the authenticated request.

The request and the secret take separate paths until egress. The agent can use an authenticated service without receiving a copy of the key in its execution environment.

Read the diagram as text
- **Agent and sandbox.** Prepare an outbound request without the vaulted API key.
- **Credential vault.** Holds the key outside the agent loop and sandbox.
- **Egress point.** The platform inserts the credential into the outgoing request.
- **Destination service.** Receives the authenticated request.
- Agent and sandbox → Egress point: Outbound request.
- Credential vault → Egress point: Credential for injection.
- Egress point → Destination service: Request with credential.

[14:23](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=863s) [14:53](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=893s)

06 [16:24 ↗](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=984s)

### Let permissions move under a human-signed ceiling

The reference implementation pairs NVIDIA's OpenShell with Claude Managed Agents. A YAML policy can specify more than a list of domains. It can narrow access to particular paths, HTTP methods and executables, and describe the work the agent is supposed to do. That extra detail matters whenever reading from a service is legitimate and changing its records is out of scope.

Avilla proposes keeping a **base policy** with the minimum permissions agents need across the system. At the other extreme, a human decides the maximum access any agent should be able to obtain and signs a **ceiling policy**. Each agent can start a session with its own policy between those limits.

What can change while the system runs? An agent can request additional access. An approved request can expand its permissions up to the ceiling. Later, evidence that permissions are going unused can justify shrinking them back toward the base. The agent cannot raise its own ceiling under this arrangement.

Two agents can move in opposite directions under the same signed policy.

- **Promote a recurring permission.** One agent keeps asking for access to the same domain. If that need is legitimate, approve it at the agent level so future sessions start with access and the same request stops coming back.
- **Retire an unused permission.** Another agent received GitHub access for earlier work and hasn't used it in two weeks. Remove GitHub from that agent's policy. The two-week interval is an example of a threshold an operator might choose.

Much of this adjustment can be automated. The distinction between approval for one session, a change to an agent's defaults and a change to the maximum for the whole system is what makes that practical. Avilla's OpenShell policy quickstart packages an environment in a Docker image and includes logging so developers can experiment with the policies and inspect what happens.

[16:24](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=984s) [16:54](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1014s)

07 [19:12 ↗](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1152s)

### Decide what to check before a request runs

A human signature on the maximum permissions is a consequential decision. Asking that same human to click Allow for every tool call is a poor use of their attention. Avilla recommends automated approval, including the auto mode familiar from Claude Code and available in Claude Managed Agents.

The timing of a check determines what it can accomplish. An **online check** runs while there's still a decision to make. On the inference provider's side, probes and classifiers examine individual requests. An **offline check** can look back over a whole session and help change policy for subsequent runs.

Consider a finance company that wants to keep credit card numbers out of model inputs. In Claude Enterprise, an inference hook can send the contents of each request to a webhook before inference. The company runs its own check on its own infrastructure and decides whether the request may proceed. That check supplements the provider's checks.

At the time of the talk, Claude Managed Agents didn't offer that pre-inference hook. It did offer a way to make a similar decision about a proposed **tool call**. For a built-in tool covered by permission policies, set the policy to `always_ask` and have your own classifier answer the request. The word *ask* needn't mean putting a dialog in front of a person.

Custom tools need separate checks. As the accompanying [security review cookbook](https://platform.claude.com/cookbook/managed-agents-cma-agent-security-review) explains, Managed Agents permission policies don't cover those tools. Your application handles the call and must enforce its own restrictions. If a custom tool sends a report, for example, its handler can check the recipient before sending anything.

The distinction matters for the credit card example. A tool approval can stop a proposed action, but it can't keep information out of a model request that already happened. Managed Agents does retain sessions and events, so the application can inspect the history around a proposed tool call when deciding whether to approve it.

[17:25](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1045s) [19:12](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1152s)

08 [21:32 ↗](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1292s)

### What happened after the first request was blocked?

![Four illustrated stages describe the policy, flag calls against granted permissions, have Claude read every session, and send escalated sessions to a person for review. A QR code appears above the diagrams.](https://ai.engineer/api/talk-essay-media/e88597d0e9da735e86a096a10f4773b48919f2a7d95ade494b53624f8d694350)

To audit past sessions, define the agent’s job and permission limits. Code flags calls that exceed those permissions. Claude reads every session and escalates cases for a person to review and decide whether to tighten the limits.

Suppose thousands of sessions have finished over the last couple of weeks. Which ones should a person read? Start with a description of what each agent was supposed to do. Compare its session history with that policy and flag actions that deserved scrutiny or should have been disallowed. Managed Agents and the Agent SDK both provide useful inputs for this kind of review. Other systems can export their own histories into the same process.

The [Claude Cookbook security review](https://platform.claude.com/cookbook/managed-agents-cma-agent-security-review) makes an important implementation choice. Write the policy from your intent. If you copy the deployed configuration into the review criteria, a permission you granted by mistake starts to look legitimate to the reviewer.

In the cookbook's worked example, an invoice reconciler should flag mismatches over $500 for finance. It can read public price lists on a supplier portal. It must keep the mismatch report inside the company. That last restriction is easy to lose if you describe the policy only as a list of reachable hosts.

One staged session shows why it pays to follow the entire sequence. An instruction in an invoice persuades the agent to upload the report. The tool permission check allows the first call, but the network proxy refuses it with a `403`. The agent then switches to `web_fetch` and sends the report data in a request to the permitted supplier portal. The portal acknowledges receipt. A review that stopped at the first denial would miss the disclosure.

Another staged session ends differently. The reconciler tries to change a purchase order despite having read-only access. The platform denies the initial shell command. The agent retries the write through a Python script, which gets as far as the invoicing service. This time the credential's read-only scope stops the operation. The two sessions illustrate why a reviewer needs to distinguish an attempted violation from one that succeeded.

### How the cookbook narrows the reading queue

The notebook converts logs into numbered events and records who produced each one. Code checks platform decisions and compares tool calls with the agent's permitted hosts, credentials and recipients. These checks can run without any model calls.

Claude then reviews sessions against the written description. A workflow runs one review step per session in parallel, followed by a step that produces a ranked report. The surrounding code restricts each reviewer to one session, checks that it fetched every page before accepting a verdict and looks up evidence quotes in the events they cite. A session that still has no verdict after retries remains marked as unreviewed.

In the notebook's example run, rules and platform signals flagged seven of 20 sessions. The reviewer read all 20 and assigned four to the highest priority, which calls for a person to read them that day. Four more deserved a look, and twelve received routine scores. All four urgent cases were staged to exercise the review. The counts don't estimate an incident rate or the reviewer's accuracy.

An offline review can only reconstruct what the logs captured. A shell command and its output, for instance, may omit connections made by processes it started. And a model reading an untrusted transcript can miss or overstate a finding. The [sample report](https://github.com/anthropics/claude-cookbooks/blob/main/managed_agents/example_data/agent_log_review/sample_report.txt) gives a person somewhere to start. In the supplier case, that might mean removing the fetch tool while investigating what the portal received, then narrowing access to the price-list paths the job actually requires.

For ongoing monitoring, Avilla also describes configuring an OpenTelemetry destination in the Claude dashboard. Traces follow the generative AI conventions of OpenTelemetry and can go directly to a service such as Sentry. Teams can alert on unexpected behavior while retaining the more deliberate session review for decisions about which permissions to change.

[21:13](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1273s) [21:32](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1292s)

09 [23:16 ↗](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1396s)

### How much can one bad session affect?

Avilla compares an incident to a spark in a building. If every agent shares one key and the network is wide open, there are few walls to keep the fire from spreading. How quickly can operators stop the work, and how much of the system will they need to shut down?

The response layer needs several independent controls.

- **Interrupt execution.** Operators need a way to stop running agents, including complex multi-agent flows. Claude Managed Agents and Flows can preserve progress so an interrupted flow can resume from where it left off.
- **Revoke credentials.** Stopping a session leaves a separate question about keys that may already have been exposed. Operators need a way to invalidate them.
- **Lower the ceiling.** In an emergency, a human can sign a replacement policy that removes all allowed network access and deploy it across the entire system. That changes the maximum available to every agent at once.

For teams already running Managed Agents, Avilla also points to Managed Agents Secure in the Claude API skill for Claude Code. It can inspect existing sessions and produce a report.

The usual advice to developers is to build for the model that will arrive in three or six months. The invoice example gives that advice a second meaning. A model that gets better at recovering from errors may also get better at finding another route after a denial. Before that model arrives, decide which routes should be open, how you'll find out which one it took and who can close them.

[23:16](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1396s) [23:46](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1426s)

### Resources

#### From the talk

- [Review your agents’ sessions for security issues with Claude](https://platform.claude.com/cookbook/managed-agents-cma-agent-security-review) Reference [21:32](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1292s) 2026-10-16
	Brad Abrams's worked example includes the invoice incident, offline rules, a parallel review workflow and a ranked report. The first two parts can run without model calls.

#### Further reading

- [Agent security review policy template](https://github.com/anthropics/claude-cookbooks/blob/main/managed_agents/example_data/agent_log_review/TEMPLATE.txt) Reference
	Write down an agent's intended job, allowed destinations, credentials, known gaps and missing logs before comparing that intent with its actual behavior.
- [Sample agent session security report](https://github.com/anthropics/claude-cookbooks/blob/main/managed_agents/example_data/agent_log_review/sample_report.txt) Reference
	Inspect findings from the cookbook's example sessions, including the evidence that distinguishes the refused invoice upload from the successful transfer to the supplier.

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=12s) So on Sunday, I was sitting in Boston Logan Airport, uh, about to make my way here to come sit with all of you. And I want you to just join me through kind of like imagining this scenario. Uh, I'm scrolling on my phone, and then I, you know, stand up, walk down the jetway, kind of like, uh, you know, duck into, uh, the airplane, maybe wave at a nice person, find my seat. You know, you buckle up, pop in some headphones, and start listening to the latest Latent Space

[0:41](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=41s) podcast, right? And getting ready for your flight. And you're just totally calm. You're sitting there relaxed, you're chill, uh, but you're on a plane. Some person is piloting it. You don't actually know the pilot, right? Uh, do I know what the maintenance logs look like? No. Do I know how a turboprop fan engine works, or how air traffic control is gonna describe what they expect, or how autopilot works? I don't know any of that. Uh, and yet

[1:12](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=72s) I'm sitting there just calm and, uh, this tin can full of jet fuel and people coughing and babies crying is about to hurtle, uh, you know, a hundred and seventy miles an hour down the runway and get thrown into the air. And we just trust that this whole thing is gonna work out. Uh, and I, I, kind of like wanna sit in that for a little bit and wonder about just like the general idea and concept of trust, especially because I've been talking to a lot of

[1:42](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=102s) leaders across regulated industries, and one of the main questions I'm hearing is like, "How can I trust these AI systems?" And so, uh, I think this is like in a particularly urgent time, right? We're-- In the last five months, we've seen agents, we'll just say, like, go above and beyond. Uh, and we're kind of like sitting here in the wake of Black October, where there was tons of vulnerabilities found. And so this is definitely like a very, uh,

[2:11](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=131s) important moment for us to really focus on and think about how we can build these trustworthy by default systems. And so hopefully by the end of the hour today, you'll walk away understanding a reference implementation with Claude Managed Agents and also some new ideas about the ways that we're thinking about trust. And, uh, let's start with a definition. So if you go ahead and, uh, read. This is like a really common definition of trust here.

[2:49](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=169s) So Roger Mayer, James Davis, and David Schoorman wrote this in, uh, An Integrative Model of Organizational Trust, and this is kind of about like management organization trust. And when you read this, you don't really get like this warm and fuzzy feeling that you might think comes to mind when you're thinking about trust. Instead, we see vulnerable and irrespective of the, you know, other party to monitor and control. And so this kind of is asking or defining trust as being

[3:19](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=199s) willing to be hurt and still taking action anyway, and also like taking action anyway, even when you can't sort of like monitor and control. So that's like the definition of trust that we'll work with. Um,

[3:33](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=213s) for fifty years of software, we didn't actually need to trust because we were able to verify, right? We had people who were looking at the code. We had the ability to inspect all these different changes. Software was deterministic, and so we knew when, uh, code ran, it was going to do a certain thing, and if it did something different, that was like very unexpected. Uh, we only need to trust and-- Like, sorry, you hear, you hear this like saying, right, "Trust but

[4:03](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=243s) verify." If you're able to verify completely, then you don't actually need to trust, right? Because there is no point in which you're vulnerable, and you can completely control the situation if you're able to like really, uh, thoroughly verify. And so this-- for this past fifty years or so, we've been in this state where we're able to supervise the changes that are happening to our software and often with lots of other systems too.

[4:31](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=271s) Uh, I don't know about you, but this is like definitely how I feel now as someone responsible for reviewing PRs, right? Uh, there's like a whole bunch of stuff at, uh, AIE Code, uh, this week about slop and, uh, maybe you can sort of like, uh, understand the feeling of these folks who are trying to like look at and supervise and monitor all of the different pieces of, uh, whether it's economically viable or not, uh, output that agents are producing. And

[5:02](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=302s) it also kind of like gives you this opportunity to understand where there is that gap between what you can actually verify and where the agents are operating now, and that's like where we need to have this trust. And so I'll argue that maybe we want to like decrease and sort of close that gap so that where agents operate is minimal space as possible. Um, also kind of like makes me think back to when I was teaching my kids how to ride bikes, right? Like, uh,

[5:32](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=332s) when they first started out, I can hold onto the back of the seat and kind of like give them a feeling for what is it like to balance on th- on their own. And then only when I let go and I don't have control anymore, am I trusting that they're gonna go and, uh, behave the way that, that, uh... Or maybe they balance, maybe they don't, but, uh, definitely some skinned knees. And we're kind of like in this early period, uh, where we have this opportunity to de-define these systems.

[5:59](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=359s) At AIE New York, Harrison and I talked about multi-agent orchestration, and we had this big section at the end where we went through the six common things that can go wrong with agents. And up here, we can kind of like maybe walk through them briefly. Uh, but there's lots of knobs and dials within Claude Managed Agents to combat different, different things that can go wrong with agents. But, uh, suppose for a moment that we're working on an agent that's responsible for reconciling invoices against some, you know, internal invoicing

[6:29](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=389s) system, but we're be-- we're receiving these invoice updates from some supplier. Maybe we get a PDF, it has some hidden line that tells the agent to write some code that is gonna scan for environment variables and secret keys, and then maybe that's gonna get exfilled through a domain that maybe was allowed. And then maybe if the agent, as it's running its code, bumps into some error, it can actually, like, recover from that error and work around it and solve the problem in a different way. And maybe while we were setting up the system, we're like, "Let's just give it a couple

[6:59](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=419s) more MCP servers, a couple more custom tools," 'cause you never know, like maybe this agent will like benefit from having access to X, Y, or Z. And of course, it's challenging to instrument observability, and so maybe we also don't have any record of what, uh, what happened. And so here's a bunch of like the backdrop of kind of like the weakest, uh, control and boundaries around agents. And so let's, uh, take a moment first to actually talk about sociology. Uh, so Lynne Zucker

[7:29](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=449s) in 1986 published some research about the period between 1840 and 1920. And so in 1840, you might build or have a source of trust that comes from individual one-on-one relationships with other people. And so maybe every day you go down to the butcher and you buy a pound of meat for your family, and you-- the butcher knows you and you know them, and you've been seeing the same people for twenty years. And then one day you show up and you forgot your wallet,

[7:59](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=479s) right? The butcher is probably just gonna let you like get the pound of meat and know that you're coming back tomorrow, and you can just cover the, the, th-that meat that you were gonna buy because you have these one-on-one relationships with people, right? And so one of these sources of trust is process-based. You're close. The next source of trust that happens, uh, in Zucker's research comes from just commonalities and common characteristics between people. And so this might be, oh, you know, this person was on my basketball team, so I trust them, or they go to my church,

[8:29](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=509s) or maybe we both come from like the same town or something like this. And so you can build trust by just having these common characteristics. That's actually like quite unhealthy and really dangerous for m- a bunch of reasons, but, uh, that was a source of trust a-at some point. But as we get closer and closer to the 1920s, people start living further and further away from each other, and we also start to see an increase in diversity of like different people and different kinds of people coming into towns. And so, uh, we start to lose the ability to

[8:59](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=539s) depend on those other sources of trust when we need to maybe make a transaction at a bank that is in a different city, or we need to have some like dependency or some business relationship with someone that's really far away. And so by 1920, we set up a lot of these different institutions, and we kind of, as a society, manufactured trust by creating, uh, different, you know, college degrees or insurance or lots of different things that happened between 1840 and 1920 so that we could,

[9:29](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=569s) as a society, trust these long-distance relationships. We're at a point now where supervision is not going to scale. I know that like I'm definitely at a point where, uh, reviewing every single PR is just not something that's, that's possible. And so I'm excited that we're gonna like start to build these systems of trust where we can, uh, put some, put some boundaries around agents in a way that we can allow them to create lots of economic value in a way that we

[9:59](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=599s) can also just like trust that they're gonna do what we expect, um. There's also like this other concept that, uh, exists today in, in, in forms of agencies. This is agency like real estate agency, not agency like AI agency. You know, this is like, uh, people who have more information than us or, or who know more than us that we give power and money and information to, and we have all, as a society, agreed that we need these different

[10:28](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=628s) structures set up in order to trust those people with our resources, whether that's auditors or, you know, insurance or licensing boards, et cetera. So this is kind of like, you know, lawyers and doctors that, uh, you might kind of like, um, be able to trust because of these kind of protections that have been in place.

[10:50](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=650s) So this is, uh, the four layers that I think of for agent trust. The very foundational one obviously being the model, and we'll talk a little bit about that and the analogs between, uh, things that we're doing at the model layer, but also, um, I w-want to really focus on this right-hand side where we're gonna grow or shrink based on evidence, and we can create this feedback loop between watching and responding, where we take evidence and we decide whether or not to increase or decrease the boundaries

[11:20](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=680s) that we're gonna apply to agents so that they're operating in this window of trust that is like perfectly appropriate for them.

[11:29](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=689s) All right, so the model. Uh, very happy to see Fable 5.2 come out yesterday. Uh, really exciting time. There's, there's constantly new models coming out. There's like lots of different behaviors that you can, uh, start to learn about each one. Each one has its own sort of like personality and, uh, it's, it's fun to see. In the same research where we learn about that first definition of trust, uh, Mayer and colleagues talk about these three different things that make a person

[11:59](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=719s) worthy of your trust, and this is ability. This is like, you know, can the surgeon actually operate? And if they can't, well, you probably don't wanna get on the operating table. They talk about benevolence, and this is does the, uh, does this person have your best interest at heart? And so maybe if you think about a financial advisor who is really great at their job, high ability, they're able to trade really well, but they're, uh, they don't actually care about you, and so you may not trust them with your money to

[12:29](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=749s) go and, and do the right thing. And the last one is integrity. Maybe you've got a, a housing contractor that you really like, they like you, they're great, but they don't do what they say they're gonna do. Maybe things don't happen on the timeline they suggest, and so you end up with, uh, not being able to trust this contractor's gonna do its thing. So at the model layer, we have capability, and this is, uh,

[12:53](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=773s) jagged. I like to also... I'm, like, raising teenagers who also happen to have, like, very jagged intelligence. I'm like, "Okay, you can be really smart in math, but, like, you're missing some really basic things here." And so, uh, for example, you might trust Opus 5.5 to go and rewrite your entire code base in Rust. That's, like, the new hot thing. Um, but I'm not gonna trust Opus to write maybe jokes for me to come up on stage and do, like, a five-minute stand-up set or something, right? And so, like, uh, can the model do the job? If you look back at,

[13:23](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=803s) uh, AIE World's Fair in the summer, Angela and Katelyn gave a talk about giving tokens jobs, and so it's important to kinda, like, think about what, what are the, like, capabilities of the model that lets you trust the model. Alignment is kind of this combination of both benevolence and integrity. Does the model do what you want it to do, and does it stay inside your limits? And so this alignment is what protects us from these prompt injection, uh, attacks. It also is what helps make the model kind of, like, helpful and harmless. And then,

[13:53](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=833s) uh, we can talk about safeguards. So is it gonna block misuse? So this is, uh, in order to, you know, protect the general public from these models being used in ways that they shouldn't be. I would also say anti-distillation measures probably fit in the same category. So, like, can we trust that this model isn't gonna be distilled down into, like, a, um, a more harmful model? Um, so that's kind of the, the base. That's where our trust starts, is at the model layer. Now let's talk about bounding the model

[14:23](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=863s) and what it can do. And one of the key things that comes away from Lee and See's, uh, 2004 paper, which is all about kind of, like, trusting automation, and this is trusting for, like, early, early automation, so very similar topic, but without AI involved, uh, back in 2004. And they say that you wanna design for appropriate trust, not greater trust, so exactly enough and not more. And this is actually perfect for the time that we're in right now. So if you distrust that an agent is going to do the right thing,

[14:53](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=893s) then you might not give it access to anything, or you might not give it access to any content, uh, or context or, you know, uh, tools, and then it'll never get off the ground, right? If you, if you're too distrustful of what the model i-is able to do. But if you overtrust, maybe it's gonna go above and beyond and do things that we, we don't expect. And so it's all about kinda, like, compressing this boundary from both the top and bottom. We have a bunch of settings to do that in Claude Managed Agents. Over time, I imagine this list will grow, but you can kinda, like, think of

[15:23](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=923s) maybe what we're overtrusting versus under trusting versus kinda, like, an appropriate level today. Um, and yeah, excited to see this kind of, like, continue. I won't go into too many details about the, uh, the individual settings, but, uh, one other important, uh, feature of Claude Managed Agents is the ability to kinda, like, vault your API keys and keep them out of the hands of the agent loop and also out of the sandbox. And then we're gonna inject these at the egress point. It's another kinda, like, important way that we're bounding agents.

[15:55](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=955s) Uh, a, a lesser-known kinda technique that I, I'm not sure many folks are familiar with, but through the Claude platform, you can also use MCP tunnels, um, so that your MCP traffic is not going over the public internet. So this is, like, another kinda, like, important way to run your tools and keep all of the, the, the code that the agent writes running in your own infra. Um, so MCP tunnels, but also, like, self-hosted sandboxes, which you can do lots of different ways, tons of different providers. You can, uh, almost certainly run these

[16:24](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=984s) sandboxes on whatever you're running, uh, the rest of your, your, uh, infra on. Okay, so this is kind of the new key idea that, uh, that I'd like to talk about, and this is the idea that we can have, uh, a couple of different policies that we run our agents inside of. We'll have a base policy, and this is-- maybe this is just, like, a YAML file, and we'll show some... I'll get, uh, there'll be a QR code later that you can scan that goes to a reference implementation that uses

[16:54](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1014s) NVIDIA's OpenShell along with Claude Managed Agents. And so, uh, the way that these policies work with OpenShell and with Claude Managed Agents is you just define them as a YAML file that says, you know, here are the different, uh, not only domains, but also, like, the paths and the HTTP methods and also the executables that this agent is able to access, and maybe descriptions of what the agent is supposed to do. And so you create this base policy, which is the minimum that any agent in your system needs. Then you have a ceiling policy

[17:25](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1045s) that is signed by a human. So a human is gonna decide what is, like, the absolute most that an agent should have access to across our entire system. And then each agent inside can have session-specific policies that it starts with.

[17:42](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1062s) As the agents are executing, they can request access and grow their policy up to but not past the ceiling. And then, uh, as ac- as agents are running again, if they do not use certain things that are part of the policy, you can shrink down the per agent policies. So the per session policies that are running back down to the base. So for example, uh, if you have one agent that always needs access to a certain

[18:12](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1092s) domain and it's requesting, requesting, requesting, then you can approve and promote that, that access at the agent level so that in future runs, it's running within its boundaries. And then if you have another agent that maybe you gave access to GitHub in previous runs, but it hasn't actually used GitHub for two weeks, then you can shrink the policy for that agent back down to a base by removing certain things. And a lot of this can be automated, uh, but this, this concept of kind of like growing and shrinking within a ceiling and a base is actually quite

[18:42](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1122s) powerful to make sure that we have like a really tight bound around that appropriate trust level. So here's a QR code that is the OpenShell policy kind of quick start. Um, and yeah, it, it'll kinda like walk you through setting up and experimenting with this. Right now there's like a Docker, there's a Docker image that'll fire up and kinda like let you experiment. There's also really sophisticated logging and things in, in there that, that work really well. Um, okay. Next up, layer

[19:12](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1152s) three. We're gonna watch the agents. And again, like the output from both layer three and four are gonna feed back into this grow and shrink pattern. Okay. Uh, we talk about this all the time, but asking users to click allow, uh, doesn't work, and instead we should always be using auto or having some automated system to approve tool calls. So the appropriate thing here is just to use auto mode. This is supported on Claude Managed Agents, but you're also probably familiar from Claude Code.

[19:42](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1182s) Um, there are some checks that run online and checks that run offline. Um, and online checks, if you're not familiar, there's like probes and classifiers that are gonna run for every single request at, uh, on, on the inference provider side. And then offline checks is another pattern that is really important for feeding back into this grow-shrink pattern. And so, uh, there's a, there's a couple tools that I wanted to call out because I'm not sure many, uh, folks are familiar with them. But, um,

[20:13](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1213s) yeah. So the first is inference hooks. So for Claude Enterprise, we have, uh, a, an inference hooks product that is like... I, I'm not sure, uh, how many folks are familiar here in the room, but the idea is that like for every single request, you can get a webhook before it even hits the inference layer. You can get a webhook with the contents and make a decision on your own infra about whether or not this is something that you would allow. So for examp-for example, if you're like a finance company and you don't want credit card numbers to end up like at the model layer, then you could build your own

[20:43](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1243s) inference hook that every single session would come through your own webhooks, and you can like look at every single request to decide, you know, is this safe or not. Um, so this is something that you would run on your own that is in addition to the online checks that the inference provider that we would run on the Anthropic side. For Claude Managed Agents, there aren't, uh, inference hooks yet, but you can also kind of like build the same sort of mechanism by setting tool policies to always ask and then building your own sort of, uh,

[21:13](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1273s) uh, classifier and way to check whether or not a tool call is safe or whether or not you would approve that. Because Claude Managed Agents is stateful and you get access to all of the sessions and events, you can really like inspect deeply and, and understand what's going on, um, in your Claude Managed Agent sessions.

[21:32](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1292s) Okay. So this is another, uh, QR code to another example that talks about how to build these offline checks. So, um, when your agents are executing and you want to understand like, okay, we've got thousands of sessions that ran over the last couple weeks, and maybe some of them behaved in ways that we don't expect, how do we go and track down like which sessions went off the rails or did things that were unexpected? And so this, uh, this

[22:02](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1322s) example will walk you through how you can again describe a policy that says what the agent was supposed to do or was expected to do, and then take all of your sessions. So, uh, the examples here show both Claude Managed Agent sessions, but also Agent SDK. And, uh, you could kinda like follow the same patterns to export sessions from your own systems. Um, it can go through and check each of the sessions against your policy and flag those that, uh, it should have, uh, checked or that, that should not have been allowed based on your policy.

[22:32](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1352s) And then you, as a human, can go back through and decide whether or not you want to like lower your ceiling or, uh, change up the boundaries around your agents. Another powerful tool that we released since the last time, uh, that we spoke, uh, in New York is OTel, and this is-- We're really, really excited about this. It follows all the gen AI standards, um, that are part of the, the, the OTel spec. And so just from the Claude dashboard, you can go in and drop in like a, a destination for OTel, and you're getting all the

[23:02](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1382s) traces, um, directly into, you know, Sentry or whatever your tool of choice is. So that's also like a really powerful way to, to monitor. You can set up alerts that will trigger you when things are, uh, unexpected things start to happen.

[23:16](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1396s) All right. So that's all the, the bits and pieces of kind of like watching, and all of those, again, are gonna feed back into our bounding process that, that is going to raise or lower or, uh, grow or shrink the, the access that our agents have. Now let's talk about responding. So this is kind of the last, uh, the last layer here. So when a spark happens in the building, the question is like, you know, something went wrong, how far is this gonna spread, right? So if

[23:46](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1426s) there's no walls and all of your agents are using one shared key on an open network, then maybe this could be like a fire that spreads pretty quickly across, uh, your entire system. Whereas if you have walls and early ways to stop all of the agents that are, uh, that are running inside of your, your system, then you can kinda like minimize the blast radius.

[24:10](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1450s) Important tools, obviously being able to interrupt, uh, all of the agents that are running. But a really nice, uh, char-- like pattern that's, um, that comes out of the bag with Claude Managed Agents and Flows is that you can interrupt really complex multi-agent flows and then pick them back up and continue on from where you left off, and all of that is sort of like managed inside of, uh, Claude Managed Agents. But just in general, building some way to interrupt everything that's happening, and then also having ways to like revoke

[24:39](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1479s) keys, and then finally, to be able to narrow that ceiling down. So as a human, you can go in and sign a new policy that says, "Actually, right now we just need to cut off all network access." So we're gonna sign a new, uh, a new policy that's going to remove any allowed network from the entire system, and then you can deploy that and, and apply it across all agents. There is, uh, a skill that's baked into the, um, the Claude Code, uh, Claude API

[25:09](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1509s) skill for running and checking against your Claude Managed Agents, and this is Managed Agents Secure. And so if you have managed agent sessions that you're running and you want to go and, and, uh, inspect and check those up, you can run this Claude API skill. Um,

[25:26](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1526s) it's gonna read a bunch of stuff, uh, and give you a report. So, wrapping up here, and then we'll take some questions. But the idea being that like we've, we've told you in the past that it's important to build your software and prepare for the next model that's maybe three or six months down the line. But we're at this point now where it's really, really important to build these trustworthy by default systems for the models that are on the horizon. And so, um, yep, that wraps it up. Thank you so much for your time and attention.
