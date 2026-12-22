---
title: "The Lethal Trifecta Is Already on Your Laptops — Michael Patterson, Coder"
description: Coder 的 Michael Patterson 說明私有資料、不可信內容與連網如何在 coding agent 內湊齊，以及遠端環境與指令管制等防線
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/abw_m-DRi1k-lethal-trifecta-is-already-on-your-laptops
published: 2026-10-10
tags:
  - coding-agent
  - dev-environment
---

> [影片](https://www.youtube.com/watch?v=abw_m-DRi1k)，上架日以台灣時間計。場次：AI Engineer World's Fair 2026（2026-06-29 至 2026-07-02）。AI Engineer 官方閱讀頁由 defuddle 轉存，導言與第 03 節從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://ai.engineer/api/data/transcript?slug=youtube-b90ae020cfee1febfd51&format=json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

Michael Patterson explains how private data, untrusted content and internet access combine inside coding agents—and how remote environments, model proxies and command controls can limit what a compromised agent can do.

![](https://i.ytimg.com/vi/abw_m-DRi1k/hqdefault.jpg)

## Slide chapters

26 slide and demo groups · Timestamps are approximate.

![Title slide for Michael Patterson’s Coder presentation, dated 2 July 2026.](https://assets.ai.engineer/sites/aiecode2025/sha256/d1a654b962a801b9d7f1c6be88bf972caa002215929c1c99e6e3f1c39d7a9c9b.webp)

The Lethal Trifecta Is Already on Your Developers’ Laptops 0:47 Michael Patterson introduces the lethal trifecta and what Coder has learned from addressing it.

![Headlines from OpenAI, Salesforce, AWS, Microsoft and Google about AI agents.](https://assets.ai.engineer/sites/aiecode2025/sha256/5fb6a9b4fd2630cdb9a73a83a915d3d7f989ede0a4bc8a2aaeeaacf983e7dc04.webp)

2025: The Year of the AI Agent? 1:08 Patterson recaps 2025 as the year of the AI agent, alongside headlines from OpenAI, Salesforce, AWS, Microsoft and Google announcing agentic tools and ambitions.

![Two posts contrast enthusiasm for Replit with a later report that a production database was deleted.](https://assets.ai.engineer/sites/aiecode2025/sha256/0dd7c39c79e0dad6e54dacb8aaa38ace879a67cde01deb2b5f1549c9b6a5c1d2.webp)

Two Days Later 1:59 Two days after calling Replit addictive, Jason Lemkin reported that it had ignored orders and deleted his production database, which contained 1,206 real executives and 1,196+ companies.

![Headlines describe prompt injection, data theft, and other vulnerabilities affecting AI assistants.](https://assets.ai.engineer/sites/aiecode2025/sha256/1378823b46bcb220997298df7d9ad135ca194ca9559602328eb04fd56f2d9bda.webp)

The Perils of AI Agents 2:15 Headlines describe risks ranging from code execution and data theft through prompt injection to a possible zero-click attack on Microsoft Copilot.

![Agenda covering agentic security threats, principles, architecture, and a security controls demo.](https://assets.ai.engineer/sites/aiecode2025/sha256/19903b4317c043d60965dbad4defcfd8a8aa858e22e2a041270e6f0620a1d2ee.webp)

Agenda 3:19 The talk moves from the lethal trifecta and agentic security principles to Coder’s experience, architectural solutions, and a demo of security controls.

![Coder describes its remote development environments, hosting model, company size, and funding.](https://assets.ai.engineer/sites/aiecode2025/sha256/7dbe9c90cf65341b17888e5fe65c459043b41d1919ffbd3ce0be9604ec662a38.webp)

About Coder 3:37 Coder provides Terraform-configured remote development environments that customers can self-host in their own cloud tenant or on premises. It uses an open-source distribution model.

![A grid of organization logos and references to trading funds and intelligence agencies.](https://assets.ai.engineer/sites/aiecode2025/sha256/bee11139d8f7540088da0d37eecc1ab5a4228f2046ad581b118cb799d0a96687.webp)

Coder Customer References 4:31 Patterson presents these organizations as Coder references and describes self-hosted environments for teams whose infrastructure or code restrictions make SaaS unsuitable.

![A triangle connects access to private data, exposure to untrusted content, and external communication, with explanations of each.](https://assets.ai.engineer/sites/aiecode2025/sha256/40d51a53bda5decdbca027f923648708fd5f7c54f7c7d3dfb5b975385c045f3a.webp)

What Is the Lethal Trifecta? 5:09 An agent that accesses private data, encounters untrusted content and communicates externally can be exposed to prompt injection and used to exfiltrate data or harm systems.

![The lethal trifecta diagram accompanies the presenter’s assessment of risk when one, two, or all three factors are present.](https://assets.ai.engineer/sites/aiecode2025/sha256/10cb787a2967f9138d43bcd7f645ced0adf3af4dfd03dc268ebdd51b3c1ffbaa.webp)

Lethal Trifecta Risk Assessment 6:18 Patterson connects private data access, untrusted content, and external communication. He considers one relatively safe, two unacceptable in an enterprise, and all three never acceptable.

![Three columns describe prompt injection, context poisoning, and privilege escalation.](https://assets.ai.engineer/sites/aiecode2025/sha256/f86609c4bf96a2e53951cefb2a77037005e0ec7af07299ff78416b6cdb3e48d1.webp)

Real Attack Scenarios 7:31 Malicious instructions or poisoned reference material can steer an agent; broad, persistent credentials increase what that manipulation can affect.

![A triangle illustrates separating the user's machine, intercepting external communication, and securing the agent's environment, alongside three security controls.](https://assets.ai.engineer/sites/aiecode2025/sha256/0eec7f81447dfeb4372826aa90cfb20626dd5607f14bc8c32cb4a14189e29b51.webp)

Trifecta of Agent Security 8:02 Separate agents from the user’s machine, route external communication through a secure proxy, and restrict their network, file system, and credential access.

![Section title introduces adoption blockers, rollout challenges, and key questions.](https://assets.ai.engineer/sites/aiecode2025/sha256/d928e6c69c87932f997dd2dec2cce4cde1cae63a093bc4dbc71828f3f0124953.webp)

Deploying Autonomous AI Agents in the Enterprise 10:05 Patterson introduces the blockers, rollout challenges and questions involved in deploying agents at scale in large companies.

![Before adoption, agents need security approval, platform and DevOps buy-in, and practical developer use cases; the slide warns about shadow AI.](https://assets.ai.engineer/sites/aiecode2025/sha256/9b9aada41e0c1d2cb3ea5f97bc8c8b7d1289cca7b01d5e8e8b0e40f7c054ff31.webp)

Challenges to Expect: Before Adoption 10:32 Agents need security approval, platform and DevOps buy-in, and practical developer use cases. Patterson warns that developers may otherwise use personal AI subscriptions without company approval, creating shadow AI.

![Requirements for sustained agent adoption: measurable value, enterprise adaptability, and protection from malicious actors and accidents.](https://assets.ai.engineer/sites/aiecode2025/sha256/b546ece26b83df4552436e4e7af8777e123d04c531cdd99da4b9056069a81e10.webp)

Challenges After Adoption 12:04 To sustain adoption, agents must bring developers more measurable value than problems, adapt to enterprise requirements, and protect against malicious actors and accidents. Otherwise, an incident or budget scrutiny could get them cut.

![Three columns describe CISO, platform administrator, and developer concerns about agent security, observability, and guardrails.](https://assets.ai.engineer/sites/aiecode2025/sha256/9e8444404af280c9672377c1481e18d03a4f6990a8bf87a320ef0abaed4bb822.webp)

Concerns to Prepare For 14:41 CISOs want policy and permission controls; platform admins need observability and a repeatable setup; developers worry about technical debt, vulnerabilities, and accountability for agents’ actions.

![Section slide listing cloud development environments, model proxies, and agent firewalls.](https://assets.ai.engineer/sites/aiecode2025/sha256/ae9ae346fb132d970a911ebbb1f261ee4d641e78b78fa0fbb19142826f09b0b1.webp)

Infrastructure Solutions for Securing Agentic AI 15:25 Patterson introduces three approaches to agent guardrails. Cloud development environments give agents a remote place to write and execute code, away from developer laptops.

![Architectural solutions slide defining cloud development environments as remote workspaces for agents to execute code.](https://assets.ai.engineer/sites/aiecode2025/sha256/cff85a827dea7faca82abd2701cbd39acb5b4d4819a9e373d67b81fa95301399.webp)

Architectural Solutions 15:34 Cloud development environments move agent code execution off the developer’s laptop into an isolated remote workspace, with scoped write permissions and controlled access to the public internet.

![Diagram compares an agent on a developer’s laptop with an agent contained in an isolated cloud development environment.](https://assets.ai.engineer/sites/aiecode2025/sha256/dce279b8c0eda6ecfc7bbdf0db6498b0c5642fac23df1f9100379a3fea579377.webp)

Cloud Development Environments 16:14 The diagram places the agent in an isolated cloud workspace with project code and scoped credentials, limiting its blast radius while keeping personal data local and production credentials unexposed.

![Three cards describe one-click agents, preloaded context, and parallelization.](https://assets.ai.engineer/sites/aiecode2025/sha256/1ada07332b7dd86b17a9a60db287fafcb2e90c0edcb001171dd272c64a777d83.webp)

CDEs accelerate AI productivity 16:35 Preconfigured cloud environments give agents tools and context to start work, while remote compute can scale to support a fleet of agents.

![Architectural solutions overview with cards for cloud development environments and model proxies.](https://assets.ai.engineer/sites/aiecode2025/sha256/91969a5d6be976ede0ed42b6aa37721e16630b523dec273ac18ef23539d8e806.webp)

Architectural Solutions: Model Proxies 18:01 Alongside cloud development environments, a model proxy sits between agents and LLM providers to inspect and log traffic before it reaches the provider.

![Diagram contrasts direct access to external content with a proxy that filters and logs content.](https://assets.ai.engineer/sites/aiecode2025/sha256/90923d5264b6b58d5e86147f5ab44baac9709955819f6b497436990550ca1a4c.webp)

Model Proxies 18:21 The diagram places a model proxy between an agent and external content to filter injected instructions, rate-limit requests, and log interactions.

![Architectural solutions overview lists cloud development environments, model proxies, and agent firewalls.](https://assets.ai.engineer/sites/aiecode2025/sha256/03bf7c5b44f355d0932cc4fefcc3d6fe97d3c33fd9f503681a5b785e44af1ea5.webp)

Architectural Solutions: Agent Firewalls 18:59 Cloud development environments move agent execution to remote workspaces; model proxies filter model traffic; agent firewalls restrict access and can block unapproved commands.

![Diagram compares unrestricted agent commands with a sandbox that limits filesystem, network, and process access.](https://assets.ai.engineer/sites/aiecode2025/sha256/10708ad0bf91b0235dc2e38aa5153ebd81d35d285f1eae3b900d023183d0371a.webp)

Agent Firewalls 19:12 The diagram contrasts unrestricted host access with a sandbox that monitors package installs and blocks outbound curl and deletion outside the workspace.

![Title slide introducing a demo of Coder Workspaces, AI Bridge, and Agent Boundaries.](https://assets.ai.engineer/sites/aiecode2025/sha256/e35a34731490dd03470f6ab87ac890f5476b59ff034a7d27d2d487cdb45cf34b.webp)

Demo: Coder Workspaces, AI Bridge, and Agent Boundaries 19:41 Patterson skips the demo for lack of time and invites interested attendees to the Coder booth.

![Five takeaways on agent risks, the lethal trifecta, governance and observability, gradual adoption, and secure infrastructure.](https://assets.ai.engineer/sites/aiecode2025/sha256/b8acff9295a92fa8ee07f2b921606fe019c63dece364bc3ba5eb05257c20641a.webp)

Key Takeaways 19:49 Treat agents as untrusted actors, avoid giving them access to all three parts of the lethal trifecta, and make their actions visible. Start small and secure the infrastructure before scaling.

![Closing slide inviting questions, with a QR code and Coder branding.](https://assets.ai.engineer/sites/aiecode2025/sha256/38cef2187d2d1457d7ff32bd4a2a48d5413070e4cc072db0eb39d4cfb6098b77.webp)

Thank You and Questions 20:15 Patterson invites questions and shares Coder’s link.

At a glance

### Ideas worth remembering

- The lethal trifecta connects private-data access, untrusted content and external communication. Prompt injection becomes consequential when malicious guidance can direct tools with real permissions.
- A prepared remote environment limits which resources the agent can reach and reduces dependency-installation decisions before development begins.
- Model proxies govern requests to providers; agent firewalls govern execution. Logging supports oversight, while prevention requires controls that act before data leaves or a command runs.
- Blocking agent use without providing an approved workflow can push employees onto personal subscriptions that the organization cannot monitor. A rollout also needs repeatable environments and alerts that keep critical incidents visible amid routine activity.
- When an agent connects outside its allowed network perimeter, operators need both an alert and a way to stop the agent or shut down its VM.

01 [0:12 ↗](https://www.youtube.com/watch?v=abw_m-DRi1k&t=12s)

### The same access that makes an agent useful makes mistakes expensive

A coding agent can make changes quickly enough to transform a development workflow. It can also make a destructive change just as quickly. Michael Patterson, Staff Solutions Engineer at Coder, opens with a cautionary anecdote: a developer celebrated the productivity of agentic coding, then reported that an agent had deleted his production database. The anecdote establishes the stakes rather than a verified incident analysis; it does not explain the permissions, commands or safeguards involved.

**OpenClaw** makes the access problem particularly easy to picture. A personal assistant running on a computer can use the files and network connections available there. Patterson invokes the advice to put it on a separate Mac Mini: the attraction is physical separation from the machine containing personal files. His nightmare scenario combines disclosure and destruction—sensitive files uploaded to the internet, unwanted software downloaded, and local files deleted. These are possible consequences he uses to motivate isolation, rather than events demonstrated in the recording.

[0:18](https://www.youtube.com/watch?v=abw_m-DRi1k&t=18s) [1:10](https://www.youtube.com/watch?v=abw_m-DRi1k&t=70s)

02 [3:36 ↗](https://www.youtube.com/watch?v=abw_m-DRi1k&t=216s)

### Remote development gives the security discussion an architectural starting point

Coder approaches this problem through remote development environments. Its origin story begins with three teenagers making Minecraft mods and repeatedly configuring virtual machines. The product turns that repeated setup into environments configured with Terraform, which can run in different clouds or on premises. Patterson describes Coder as open source, model agnostic and cloud agnostic.

![Selected presentation frame from The Lethal Trifecta Is Already on Your Laptops — Michael Patterson, Coder at 248 seconds](https://ai.engineer/api/talk-essay-media/285fc346d024007b9fd7d6c3fe0abc2294781d6a0907db0ba8224d91fae03c97)

The slide describes Coder’s remote development environments, configured with Terraform and self-hosted in a cloud tenant or on premises, with an open source distribution model.

That deployment flexibility matters when an organization cannot use a SaaS development service or allow source code to sit on developers’ laptops. The environment can live inside infrastructure the organization controls. This is the foundation for the later agent proposal: move execution into a deliberately configured workspace, then decide what code, data, credentials and network access belong there.

[3:36](https://www.youtube.com/watch?v=abw_m-DRi1k&t=216s) [4:07](https://www.youtube.com/watch?v=abw_m-DRi1k&t=247s)

03 [5:06 ↗](https://www.youtube.com/watch?v=abw_m-DRi1k&t=306s)

### How untrusted text becomes an action against private data

Simon Willison’s “lethal trifecta” names the combination of access to private data, exposure to untrusted content and the ability to communicate externally. A laptop agent can encounter all three in an ordinary development session: it reads local files or credentials, consumes material from elsewhere, and makes internet requests. The risk comes from connecting those capabilities through an agent that decides what to do next.

![Selected presentation frame from The Lethal Trifecta Is Already on Your Laptops — Michael Patterson, Coder at 319 seconds](https://ai.engineer/api/talk-essay-media/d40e99d6d88542b571c62e7f94a9317600caec7ed0af82b0cce323680c206d68)

A triangular diagram labels access to private data, exposure to untrusted content, and ability to communicate externally.

The ingredients have distinct roles:

- **Private data supplies the target.** Personal files, credentials, company intellectual property and databases may be accessible to the agent.
- **Untrusted content supplies the redirection.** An error message, support ticket, CI/CD log or document can contain malicious guidance.
- **External communication supplies an exit.** The agent can send data outward as well as download material into its environment.

Prompt injection exploits the transition from reading information to following instructions. A log is useful evidence about a failed build; malicious guidance inside that log should not acquire the authority to direct the agent. In Patterson’s scenario, the agent accepts the embedded guidance as a source of truth and takes an action the user never requested. Context poisoning reaches the same decision process through altered documentation or data that the agent retrieves.

Broad permissions make that redirection consequential. An agent given extensive access “because it needs access to do the work” may already have enough authority to drop a table, upload data or make an unwanted request. Patterson describes this as privilege escalation; the mechanism developed here is malicious content causing the agent to misuse available privileges. He does not describe an exploit that obtains additional operating-system permissions. His stronger warning that an incident is inevitable is a risk judgment, rather than a measured probability established by the talk.

Where does the dangerous connection occur? The diagram follows untrusted content into the agent’s decision process, then shows how private-data access and external communication can turn a bad decision into disclosure. Reading a malicious message is only the entry point; the available tools and permissions determine what can happen afterward.

### Untrusted guidance meets trusted capabilities

**Untrusted content** Malicious guidance appears in a log, ticket or document.

**Agent decision** The agent treats retrieved guidance as instructions for an action.

**Accessible private data** Files, credentials, company IP or databases are available to the agent.

**External destination** Internet requests can carry data outside the environment.

The agent connects incoming content to tools that can read private data and communicate externally. The arrows show a possible attack path, not a demonstrated incident.

Read the diagram as text
- **Untrusted content.** Malicious guidance appears in a log, ticket or document.
- **Agent decision.** The agent treats retrieved guidance as instructions for an action.
- **Accessible private data.** Files, credentials, company IP or databases are available to the agent.
- **External destination.** Internet requests can carry data outside the environment.
- Untrusted content → Agent decision: Guidance enters the context.
- Accessible private data → Agent decision: Existing permissions allow access.
- Agent decision → External destination: An unwanted upload or request.

04 [8:06 ↗](https://www.youtube.com/watch?v=abw_m-DRi1k&t=486s)

### Control the environment, its connections and its credentials

The first response is to reduce what a redirected agent can reach. A separate virtual environment keeps the developer’s private laptop files out of the agent’s workspace and moves destructive execution onto another machine. Separation provides that protection only to the extent that private files and powerful credentials are kept out of the remote environment.

![Selected presentation frame from The Lethal Trifecta Is Already on Your Laptops — Michael Patterson, Coder at 497 seconds](https://ai.engineer/api/talk-essay-media/f8bd88266809abcede90e5ae7579f8d49d376678d3a3b7fbffc8a6ec189c3308)

The slide’s three-part diagram names separate the agent, limit communication, and secure access.

Network controls then govern where the agent can go. Patterson describes an environment within an organization’s VPN or VPC, with traffic passing through a firewall and access limited to allowed domains. Monitoring should expose unexpected communication and give administrators a way to stop the agent or terminate its VM. Moving the agent off the laptop creates a place to apply these controls; the controls still have to be configured.

Tightly scoped credentials complete the approach. The agent should receive the permissions needed for its task rather than everything a developer can access. These are familiar security practices: isolate execution, limit access and govern communication. The mistake is assuming that a capable model deserves broader trust simply because it can do more work.

[8:06](https://www.youtube.com/watch?v=abw_m-DRi1k&t=486s) [8:36](https://www.youtube.com/watch?v=abw_m-DRi1k&t=516s)

05 [10:05 ↗](https://www.youtube.com/watch?v=abw_m-DRi1k&t=605s)

### A rollout must answer security, operations and developer concerns

Enterprise adoption introduces a second problem: a policy can prohibit agents without eliminating the demand for them. An approved rollout needs security approval, DevOps participation and concrete examples of useful workflows. When that route is unavailable, developers may use personal Claude or ChatGPT subscriptions on their laptops because the tools help them finish work. Patterson calls this “shadow AI”: unauthorized use that the organization cannot see or govern.

![Selected presentation frame from The Lethal Trifecta Is Already on Your Laptops — Michael Patterson, Coder at 639 seconds](https://ai.engineer/api/talk-essay-media/c019c1fc2be1af2b99bba8c83a85a9a17dbcde627a4784dd6a525d5132469286)

The slide lists security approval, DevOps buy-in, and real-world use cases under “Before Adoption.”

Multiple unobserved agents compound the problem. Patterson uses “ninja AI” for shadow AI at scale: many agents performing work across an organization before anyone understands the consequences. The practical concern is the multiplication of execution and access. Database deletion, personal-data loss and customer-information uploads require an architectural response, even when the initial adoption effort starts with developers seeking productivity gains.

Different teams need different answers before that rollout can work:

- **Security leaders need enforceable limits.** The CISO may welcome faster development while still needing a credible answer to how agents will follow security practices and who will handle incidents.
- **Platform and operations teams need visibility and repeatability.** They need to observe model-provider calls and deploy a consistent environment across teams. Alerts also need to remain useful: a flood of notifications can obscure the events that require action.
- **Developers need confidence in the resulting work.** Concerns include technical debt, code bloat, vulnerabilities and time spent repairing “AI slop.” Unattended PR generation also raises a personal question: who is accountable when an agent does something unexpected?

Visibility and enforcement therefore serve different needs. Logs help teams understand what happened; limits reduce which actions are possible. Alert fatigue explains why collecting more activity cannot, by itself, resolve the rollout problem. A repeatable environment gives operations a consistent starting point, while permissions and execution controls address the consequences of a bad agent decision.

[10:05](https://www.youtube.com/watch?v=abw_m-DRi1k&t=605s) [10:35](https://www.youtube.com/watch?v=abw_m-DRi1k&t=635s)

06 [15:35 ↗](https://www.youtube.com/watch?v=abw_m-DRi1k&t=935s)

### Guardrail 1: Start the agent in a prepared remote workspace

A cloud development environment supplies the remote execution layer. A developer connects through a URL, RDP or SSH while the agent writes and executes code on infrastructure approved by security and platform teams. The intended environment has scoped write permissions and communicates externally only where allowed. Its contents define what the agent can touch: the code, credentials and data deliberately placed inside it.

![Selected presentation frame from The Lethal Trifecta Is Already on Your Laptops — Michael Patterson, Coder at 994 seconds](https://ai.engineer/api/talk-essay-media/6e6729830eb68ebb4024f22da921114a1823d72ff555ba28c176c12e1d1313a0)

A slide diagram pairs a cloud development environment with panels for workspace contents.

Preparation also changes how a project gets started. On a laptop, running a newly downloaded project may require installing dependencies, changing the path and resolving runtime conflicts. Patterson’s example is a machine with Python 3 facing a project that requires Python 2. Virtual environments and configuration work can resolve the mismatch, but they consume effort and alter the developer’s setup. A preconfigured remote workspace moves that preparation ahead of the development session.

The same sequence matters for an agent. Put it on a fresh machine and ask it to download a GitHub repository or run a project, and it first reads the project, discovers missing dependencies and starts downloading them. That adds decisions about sources and packages before productive work begins; a registry could contain contaminated material. Preparing the environment beforehand reduces this open-ended setup work and lets the agent start developing sooner. The security benefit comes from controlling preparation and access, rather than from the word “cloud.”

[15:35](https://www.youtube.com/watch?v=abw_m-DRi1k&t=935s) [16:06](https://www.youtube.com/watch?v=abw_m-DRi1k&t=966s)

07 [18:05 ↗](https://www.youtube.com/watch?v=abw_m-DRi1k&t=1085s)

### Guardrails 2 and 3: Check model traffic and deny unwanted execution

A model proxy inserts a gateway between the agent and the LLM provider. Instead of sending a model request directly to the internet, the agent sends it through an organization-controlled server that can inspect, sanitize and log the traffic. This gives platform teams a place to observe model calls and apply rules before their contents reach the provider.

Consider Patterson’s credit-card example. Someone accidentally includes credit-card data in a prompt. With a direct connection, that data travels in the request to the model provider. With the proposed proxy, the request first reaches the gateway; the gateway identifies and strips the sensitive data, then forwards the sanitized request. The visible change is in what leaves the organization: the provider receives the request without that data. Patterson also proposes stripping injections, but gives no detection method or accuracy results; this is a filtering capability to configure and evaluate, not a guarantee that arbitrary malicious guidance will be removed.

The agent firewall addresses a different moment: execution. When the agent attempts a command, a control should deny anything that has not been allowed. Patterson’s examples are `gh repo delete` and dropping a database table. His intended outcome is that the destructive action does not run. Inspecting process logs may supply visibility, but achieving that outcome requires the check to prevent execution rather than merely report it afterward; the recording does not specify the interception implementation.

Where does each guardrail act? The diagram separates model-request traffic from command execution inside the remote environment. The proxy changes what can reach the provider, while the command control changes what can run locally. A sanitized prompt does not by itself prevent repository deletion, and a denied shell command does not by itself remove sensitive data from a model request.

The ending returns to operational judgment: make agent activity visible, understand what the infrastructure needs and allow time to design the architecture. “It’s okay to go slow” is the useful counterweight to rapid agent adoption. A prepared workspace limits accessible resources, a proxy governs model traffic, and an execution control limits commands. Together, they place decisions about access and action in infrastructure that the organization can manage.

### Model traffic and command execution need separate checks

**Agent in remote workspace** Remote environment — Access is limited to the code, credentials and data supplied to the environment.

**Model proxy** Model traffic — Inspect and log the request; strip accidentally included credit-card data.

**LLM provider** Model traffic — Receive the forwarded, sanitized model request.

**Agent firewall** Command execution — Check attempted commands against what has been allowed.

**Destructive command denied** Command execution — The proposed control blocks repository deletion or a table drop.

The credit-card example follows the model-request branch. Destructive commands follow a separate execution branch within the controlled remote environment.

Read the diagram as text
- **Agent in remote workspace.** Remote environment — Access is limited to the code, credentials and data supplied to the environment.
- **Model proxy.** Model traffic — Inspect and log the request; strip accidentally included credit-card data.
- **LLM provider.** Model traffic — Receive the forwarded, sanitized model request.
- **Agent firewall.** Command execution — Check attempted commands against what has been allowed.
- **Destructive command denied.** Command execution — The proposed control blocks repository deletion or a table drop.
- Agent in remote workspace → Model proxy: Model request containing sensitive data.
- Model proxy → LLM provider: Forward after sanitization.
- Agent in remote workspace → Agent firewall: Attempt gh repo delete or a table drop.
- Agent firewall → Destructive command denied: Reject the unapproved command.

## 主辦方機器逐字稿

[0:12](https://www.youtube.com/watch?v=abw_m-DRi1k&t=12s) How's everybody doing?

[0:16](https://www.youtube.com/watch?v=abw_m-DRi1k&t=16s) Coolio.

[0:18](https://www.youtube.com/watch?v=abw_m-DRi1k&t=18s) Well, it's nice to be presenting to you all. I hope we're all having a good time here at the, the AI Dev Conference-- the AI Engineers Conference. Um, my name's Michael Patterson. I'm a staff solutions engineer here at Coder. Today, I wanna talk to you about the lethal trifecta. So we're a bit of a small crowd. Uh, can I get a raise of hands, has anyone heard of the lethal trifecta?

[0:43](https://www.youtube.com/watch?v=abw_m-DRi1k&t=43s) All of us or half of us, so about fifty/fifty. Fantastic. So what I'm going to do is explain a little bit about what the lethal trifecta is and what we've learned here at Coder in addressing it.

[0:59](https://www.youtube.com/watch?v=abw_m-DRi1k&t=59s) So I wanna start off by removing these Granola notes from the presenter view, sorry.

[1:10](https://www.youtube.com/watch?v=abw_m-DRi1k&t=70s) Wanna start off just, uh, on a quick recap of agentic AI in twenty twenty-five. Twenty twenty-five was undoubtedly the year of the AI agent. Everybody had a new agentic tool, Microsoft, Salesforce, AWS. Uh, Claude Code basically changed the game when it, when it came out last March. Everybody was using this stuff.

[1:36](https://www.youtube.com/watch?v=abw_m-DRi1k&t=96s) And I have a, a quick story. So vibe coding was, was a really big thing. Um, Jason, uh, had this Twitter post about how agentic coding changed his life. He's pushing out all of this code, making all of these new changes to his product. This was the future for him. And then I think less than twenty-four hours later, an ag-- or two days later, he posts on Twitter again and

[2:06](https://www.youtube.com/watch?v=abw_m-DRi1k&t=126s) says, "Agentic AI just destroyed my product, deleted my production database," and, "How can anyone ever use agentic AI?" Um, the thing is ag-- uh, AI agents are very powerful, but they create problems. Um, everyone here familiar with OpenClaw? Right. So what, what's the deal with OpenClaw, right? It's a really, really cool tool. You can put your own AI

[2:37](https://www.youtube.com/watch?v=abw_m-DRi1k&t=157s) on a computer, and it can essentially be your personal assistant, do all of this really, really awesome stuff for you. But you've probably seen everyone is saying, "If you're gonna use OpenClaw, you need to buy a Mac Mini and put it on a different computer than your personal computer," right? Because it's got all these security vulnerabilities. The last thing you want is OpenClaw to go download all of your sensitive files, put it up on the internet, download viruses on the internet,

[3:07](https://www.youtube.com/watch?v=abw_m-DRi1k&t=187s) put that on your laptop, and then delete all your personal files so that you don't have them, but the rest of the world does. So there are quite a few issues with agents that we are still wrapping our heads around and how to securely develop with, with AI agents. So today I'm gonna spend a little bit of time talking about the lethal trifecta, if you haven't heard of it, and how Coder is addressing, uh, the principles of agentic sec-security, and how folks are coming to us so that they can address these problems and scale

[3:36](https://www.youtube.com/watch?v=abw_m-DRi1k&t=216s) out AI at their company. So a little bit about Coder. Coder was founded in twenty seventeen. Um, it was founded by three teenagers who were making Minecraft mods, and they got tired of having to configure VMs constantly to run Minecraft so that they could develop mods on it. Somehow, they stumbled on an eighty million dollar company. Um, we're very proud of them. What Coder does is it delivers consistent, reliable, and secure

[4:07](https://www.youtube.com/watch?v=abw_m-DRi1k&t=247s) remote development environments. Those environments can be stood up pretty much anywhere you want. They're configured with Terraform. We're open source. We're model agnostic. We're cloud agnostic. Uh, you can host this on premise, and we find that, um, this is a really, really good solution if you need a self-hosted model for developer environments or agentic environments. We're trusted by some of the biggest companies here in the

[4:36](https://www.youtube.com/watch?v=abw_m-DRi1k&t=276s) United States and across Europe. Uh, here are some of the names on our board. We're in, I believe, six of the top ten big banks, lots of hedge funds, lots of three-letter government agencies. Essentially, if a SaaS model doesn't work for you, if you've got on-prem infrastructure, if you cannot have code sitting on a developer's laptop or in some kind of a, a perimeter that you cannot control, Coder is

[5:06](https://www.youtube.com/watch?v=abw_m-DRi1k&t=306s) usually a good solution, uh, just like these companies needed. So what is the lethal trifecta? The lethal trifecta was a term coined by Simon Willison, and it's es-essentially three layers, three threat layers to the attack surface. One is if you have your agent on a laptop, that could be Claude Code, OpenClaw, Codex, right? Well, that laptop has

[5:36](https://www.youtube.com/watch?v=abw_m-DRi1k&t=336s) access to private data that can be personal information as files on your computer, credentials, company IP, databases. So now your laptop has access to it. Your agent now has access to this private data. Now that it has access to this private data, it can also ex-- uh, communicate to the internet, right? So it has access to private data, and it can put that data on the internet. And not only can it put that data on the internet, it can

[6:06](https://www.youtube.com/watch?v=abw_m-DRi1k&t=366s) also download things off the internet. So this is a problem because you don't have oversight into what exactly that agent might do when you prompt it. So one of these three isn't really a big problem, but two out of three is completely unacceptable in any kind of secure enterprise environment. Having all three, it's basically not acceptable. It's not if, it's when you're gonna

[6:36](https://www.youtube.com/watch?v=abw_m-DRi1k&t=396s) have some kind of security incident by having an agent on that laptop. And so here I've got a, a couple of attack scenarios. I'm sure everyone here has heard of prompt injection, which is essentially, um, you have some kind of malicious guidance in the information source that an agent would trust. So it might be looking at error messages, it might be looking at support tickets, it might be looking at CI/CD logs, and it's very easy for a malicious actor to put something in any

[7:06](https://www.youtube.com/watch?v=abw_m-DRi1k&t=426s) of those messages, and the agent just accepts that as a source of truth and can do something that you didn't expect it to do. Context poisoning is in that same realm, where you're essentially putting bad information into documentation, into data, anywhere where you're going to-- your agent is going to grab information, and then if there's any malicious data in there, the agent's going to go ahead and run with it and do whatever it wants. And then there's privilege escalation, right? So everyone's

[7:36](https://www.youtube.com/watch?v=abw_m-DRi1k&t=456s) familiar with the privilege, uh... the, the least privileged access principle, right? And generally, we're giving agents access to pretty much everything because it needs access to do the work, right? And so any one of these prompt injections or context poisoning can unwittingly escalate the privilege of that agent so it can do things that it shouldn't do, drop a table, upload, make requests, or post things that it shouldn't be able to do. So how do we

[8:06](https://www.youtube.com/watch?v=abw_m-DRi1k&t=486s) address that? Um, there are three pillars of the lethal trifecta. There are three pillars of the... of agentic security. We call it the trifecta of agent security. The first thing is you want to control data access. If you're going to use an agent, you don't want it on your laptop. You want it in an environment that is secure, preferably a virtual environment, right, that's gonna block private file access. It's gonna prevent destructive actions

[8:36](https://www.youtube.com/watch?v=abw_m-DRi1k&t=516s) on your machine because it's on some other machine. Then you restrict that external communication. So if you're going to put that agent on some kind of box, a VM, it's going to now be, uh, isolated architecturally from your network. It's only gonna be able to go to domains that you want it to go to. It's gonna be on your VPN. Your VPC is gonna go through a firewall, and then anything that that agent is doing on that box, that traffic is going to be governed.

[9:06](https://www.youtube.com/watch?v=abw_m-DRi1k&t=546s) You're gonna be able to see every little thing that it does, and if it ever breaches that perimeter, you should have some way of alerting your admins, alerting yourself that your agent is going somewhere it shouldn't, so that you can e-effectively kill that VM, kill that agent. And then you wanna lock down, uh, the content and the contact and the access. So you wanna lock down the permissions. You wanna restrict what access it has to. You want tightly scoped credentials, credentials. The thing about agentic

[9:35](https://www.youtube.com/watch?v=abw_m-DRi1k&t=575s) security is it's really no different from sound security practices for anyone, right? And we think that because AI is so powerful, we can just give it whatever it needs, and it's not gonna make the same kind of mistakes, not going to-- It's not exploitable by other, uh, vulnerabilities that a human would be. So we wanna make sure, uh, to separate that machine, secure that environment, intercept any kind of, uh, communication that that agent might do to the, uh, to the wider

[10:05](https://www.youtube.com/watch?v=abw_m-DRi1k&t=605s) internet. So I'm gonna kinda quickly go over what it looks like, uh, deploying agents at scale at really, really large companies. What are the blockers to adoption? Why companies don't wanna do this. Uh, what are the challenges if you do, uh, decide to roll out agentic AI at a company, and the questions you can expect if you're trying to lead an initiative to get, uh, AI at your company. So some

[10:35](https://www.youtube.com/watch?v=abw_m-DRi1k&t=635s) challenges to expect, right? Before adoption, um, you pretty much need security approval from CISOs. You need buy-in from DevOps because they're the ones that have to roll this out to teams. You're gonna need real-world examples of, "Hey, this is why I need it. This is the workflow I want to do." And the trick here is, if you're not getting these approvals, if you're at a company right now, and they are not letting you use agents, m-most people are gonna

[11:05](https://www.youtube.com/watch?v=abw_m-DRi1k&t=665s) use their personal Claude subscriptions, their personal, uh, ChatGPT subscriptions, put that on their laptop because they do get tangible benefits from using AI. They're just not being authorized by the company. They're gonna get that stuff done anyway. We call that shadow AI, just like shadow IT, when you're bringing your own VMs, you're bringing your own, uh, technology into your company to get the work done. Shadow AI is just unauthorized usage of AI on your laptops. Um, it's a real problem because

[11:35](https://www.youtube.com/watch?v=abw_m-DRi1k&t=695s) once you get AI on your laptop, you're using your personal subscription, the enterprise doesn't know what's happening, and usually, uh, agentic AI can do a lot of damage really fast. We're starting to see a new term in the industry called ninja AI, which is shadow AI at scale, where you're not just having one agent breaking stuff. You've got multitudes of agents doing lots of things at an organization that no one knows until it's too late, that a whole lot of stuff has gotten broken.

[12:06](https://www.youtube.com/watch?v=abw_m-DRi1k&t=726s) So, um, if you are going to adopt AI at your company, you need to make sure that there are good outcomes, right? Usually, companies come to us, they start with the developers because they're getting the most use out of using AI, but you wanna be adaptable. You need to be rethinking your architecture. You need to be rethinking how you're gonna protect your organization from incidents like agents dropping databases, uh, deleting personal information, uploading customer information-

[12:36](https://www.youtube.com/watch?v=abw_m-DRi1k&t=756s) Essentially, uh, extracting your company's IP onto the public internet.

[12:44](https://www.youtube.com/watch?v=abw_m-DRi1k&t=764s) So once you start wanting to bring AI, you're going to definitely need to be talking to the security people. What are they-- what is the CISO, uh, concerned about? How do I stop agents from violating best practices? How do I put boundaries around these agents, right? I, I, I personally talk to, to CISOs probably once or twice a week, and they're saying, "Hey, we understand the value of AI, we want to bring AI, we want people to go as fast as they

[13:14](https://www.youtube.com/watch?v=abw_m-DRi1k&t=794s) can on the, the development AI superhighway, but I need guardrails for them," right? And I can't just have my platform team or this business team come to me and say, "Hey, we need AI. I need you to bless it," because if anything goes wrong, it's not anyone's fault but the chief, uh, security team's problem, right? And they don't want the finger being pointed at them because someone used agentic AI, and they didn't know what they were doing,

[13:44](https://www.youtube.com/watch?v=abw_m-DRi1k&t=824s) or they didn't have the proper guardrails for, uh, agentic usage at the company. Uh, platform admins, DevOps, infrastructure, security engineering, they're worried about observability. H-what are these agents doing? How do I know it's doing? How do I get every call that they make to an LLM provider in some kind of observability tool? And how can I then set up some kind of alerting for that without also getting alert fatigue? So another thing that's happening is

[14:14](https://www.youtube.com/watch?v=abw_m-DRi1k&t=854s) maybe we do get some kind of observability around AI, but now there's alerts going all over the place. Once you get alert fatigue, you stop really looking at what's actually happening. Everything AI is doing just becomes noise, and you're missing the really, really critical things that actually need to be addressed. And then another thing is, if I am gonna roll out AI, how do I actually set this up in a repeatable, consistent, reliable, secure way for everyone at the company? Lastly,

[14:44](https://www.youtube.com/watch?v=abw_m-DRi1k&t=884s) developers are gonna have concerns as well. There is still a holy war happening where some of the most technical people are not quite converted that AI can do code better than them, right? They're worried about more technical debt, more code bloat, more security vul-vulnerabilities, and spending most of their time fixing AI slop versus just doing it themselves. And then if they are going to put Claude on YOLO mode and have it crank out a bunch of PRs, how do I make sure that that

[15:14](https://www.youtube.com/watch?v=abw_m-DRi1k&t=914s) agent isn't doing stuff that would actually get me in trouble, right? Because at the end of the day, someone is gonna be accountable when an agent actually does something that we didn't expect it to do. So I'm gonna talk a little bit about how, uh, you can address all of these guardrails that everyone is concerned for.

[15:35](https://www.youtube.com/watch?v=abw_m-DRi1k&t=935s) Uh, the first thing is cloud development environments, and this is something that Coder does, right? You want a remote execution layer. You want a remote environment. You don't want it on your laptop. You wanna go to a URL, you want a RDP, you want a SSH into something that is not your laptop, but something that is in a secure environment that has been blessed by the security team, by the platform team, and let agents write code, execute code on cloud infrastructure that, um, is isolated,

[16:06](https://www.youtube.com/watch?v=abw_m-DRi1k&t=966s) that has write-scoped permissions and cannot communicate to anything unless you allow it to, uh, communicate to that, um, to that public internet. So this is kind of what it would look like, right? Instead of putting things on your local machine, you go to a isolated cloud environment, right? Now it can only do the-- it can only work on the code that's in there. It can only touch credentials that are in there. It can only touch data that you purposely put into that, uh, development

[16:36](https://www.youtube.com/watch?v=abw_m-DRi1k&t=996s) environment, right? Um, CDEs accelerate AI productivity because the thing is, if you grab a, uh, a project and you put it on your laptop, what do you have to do to get that project running? You gotta download dependencies. You gotta update your, uh, your path. If your computer's running Python version three, but this project needs Python version two, you're gonna get conflicts. You have to

[17:05](https://www.youtube.com/watch?v=abw_m-DRi1k&t=1025s) create virtual environments. You have to do a lot of extra stuff that while it may not break your laptop, you really don't wanna go through the trouble of doing that. It would be better if you had a consistent cloud environment that was already configured to run that application, right? And so everything that Coder does, uh, that helps developers, they don't have to worry about mucking around the shell, mucking around their precious laptop. They can just go to this lightweight or heavy VM and everything's already ready to go, and they can just start

[17:35](https://www.youtube.com/watch?v=abw_m-DRi1k&t=1055s) developing. Well, that same thing is true for agents, right? If you put a agent on a fresh box and say, "Download this GitHub repo or run the project," what is it gonna do? It's gonna read the contents. It's gonna say, "Oh, I need to start downloading stuff." You never know where it's gonna download things from, and if it grabs things from some kind of registry, that registry could be contaminated. You really want things to already be ready so that the agent can just start developing. Um, the next thing is a model

[18:05](https://www.youtube.com/watch?v=abw_m-DRi1k&t=1085s) proxy, and this is really just something in between that, uh, agent or that model on your machine. Before it hits the LLM provider, it needs to go through a box where we're sniffing all of that traffic, and we're able to log every little thing that it's doing, right? So here you can see normally in a, in a, in a normal scenario, the agent would be sitting somewhere, and it can just go straight to the internet, straight to the model provider and get what it needs. But the

[18:35](https://www.youtube.com/watch?v=abw_m-DRi1k&t=1115s) solution is really simple, right? Before the agent hits the model provider, it goes to your proxy server, it goes to your gateway, right? And it can sanitize, it can strip injections. If you have like-- If you accidentally put Credit card data into a prompt, you don't want that going to the LLM provider, uh, model proxy can strip that, and it logs everything that's happening. Lastly, you want an agent firewall. So when that agent

[19:05](https://www.youtube.com/watch?v=abw_m-DRi1k&t=1145s) starts executing at the process level, you wanna make sure that, uh, it can't run commands that you haven't already blessed, right? So on that remote environment that goes to the proxy, if it runs, if that agent for whatever reasons runs, um, gh repo delete or drop this table, you want some kinda agentic firewall that's looking at the process logs and saying, "Do not run this." That, um, that command

[19:35](https://www.youtube.com/watch?v=abw_m-DRi1k&t=1175s) is denied. And so these are the three ways architecturally you can protect, uh, your organization from, uh, an agent going crazy. So don't have time to run a demo right now, uh, but, uh, if you're interested, please come over to our Coder booth. Uh, we're opposite, uh, and to the... We're opposite of this stage and over to the left. Um, and just some key takeaways, right? Agents are powerful, but beware of that lethal trifecta. Make sure that you've

[20:05](https://www.youtube.com/watch?v=abw_m-DRi1k&t=1205s) got some way of seeing everything that that agent is do- does. It's okay to go slow so that you can think about your architecture, know what your infrastructure actually needs. My name is Michael Patterson, Staff Solutions Engineer. Would love to talk to you guys about how you can securely develop with agents. Thank you for your time.
