---
title: "Beyond Components: Designing Generative UI for MCP Apps"
description: Postman 的 Ruben Casas 檢視從靜態元件、宣告式介面到執行期產生程式碼的演進，以及 MCP apps 為何提供必要的圍堵
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/hCMrEfPG2Yg-generative-ui-for-mcp
published: 2026-06-04
tags:
  - mcp
  - ai-agent
---

> [影片](https://www.youtube.com/watch?v=hCMrEfPG2Yg)，上架日以台灣時間計。場次：AI Engineer Europe 2026（2026-04-08 至 2026-04-10）。AI Engineer 官方閱讀頁由 defuddle 轉存，Related talks 從同頁 HTML 補回。略去內嵌 SVG，保留圖解文字與外部圖片連結。文末附[主辦方逐字稿](https://assets.ai.engineer/sites/aiecode2025/knowledge-corpus/objects/sha256/10/100ca0159d029421dbbf18c9d61a600a512f7d8bd1d958c0fed6b988a52c9137.json)，時間為各段起點。閱讀頁含編輯補充，機器逐字稿可能有辨識錯誤。

![](https://i.ytimg.com/vi/hCMrEfPG2Yg/hqdefault.jpg)

## Slide chapters

36 slide and demo groups · Timestamps are approximate.

![AI Engineer Europe logo in white on a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/062d4b170c63668fbe55744d97994b4bd839f9a032deb53435b8b88657b00e93.webp)

AI Engineer Europe 0:00 The AI Engineer Europe opening card introduces the conference recording.

![Presenting sponsor Google DeepMind on a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/b91af90ba2a99615c9ada8878638e7a3bff1d5103b8b6403ecb3f601dcd78d81.webp)

Presenting Sponsor: Google DeepMind 0:05 Google DeepMind is the presenting sponsor.

![Platinum sponsors Braintrust, WorkOS, and OpenAI on a black background.](https://assets.ai.engineer/sites/aiecode2025/sha256/ba065e6719207966ab052967b770bbbb6aff2f889f05729a74c310a66fe68e72.webp)

Platinum Sponsors 0:10 AI Engineer Europe acknowledges its three platinum sponsors before the talk begins.

![Slide describes early vibe coding as primitive but exciting and asks whether it could ever write better code than the speaker.](https://assets.ai.engineer/sites/aiecode2025/sha256/fd1f258ef3b7c44a4cf3f9601d7fec06e1f3af9287fbcd125100a92d68e3f932.webp)

Poor Man’s Vibe Coding 1:01 In November 2022, the speaker asked ChatGPT to generate UI components, then copied, pasted and fixed the code. The process was primitive but exciting, even if it only sort of worked.

![Slide says things improved fast.](https://assets.ai.engineer/sites/aiecode2025/sha256/500af489b24eb61cdb491638cf942ab58ab318f46337f1d538578e02db2cdb81.webp)

Things improved 1:06 The speaker describes the last months of 2025 as an inflection point, when progress accelerated rapidly after early experiments with model-generated UI.

![November 2025 model graphics accompany “High Fidelity UI Generation,” “Not just working UI, but good UI,” and “FAST!”](https://assets.ai.engineer/sites/aiecode2025/sha256/006b39f3c47fd72c2eb965ca835321ab2a2d39899635bcca9a7aab18df20e447.webp)

November 2025: High Fidelity UI Generation 2:02 The speaker credits GPT 5.2 and Opus 4.5 with generating good working UIs quickly. A single prompt to rewrite his blog produced a search box with blur animation and built-in accessibility.

![Four-panel comic depicts a programmer progressing from mild interest in a few lines of code to amazement at elegant, efficient output.](https://assets.ai.engineer/sites/aiecode2025/sha256/e02b918c881eab3cb1a8dd33e00117055aebd9913da9e99d096a63f7f2d6109c.webp)

In the Space of 3 Years 2:40 The comic follows a programmer from admiring a few lines of code to celebrating code that runs and looks elegant, then becoming overwhelmed. The speaker places that shift in the three years since ChatGPT’s release.

![Slide says LLMs are better at frontend coding than the speaker, who does not mind.](https://assets.ai.engineer/sites/aiecode2025/sha256/5fde9d1e971cb2165316d7afe5a2d1f26080910892e619c5aa731471d54d5c70.webp)

LLMs and Frontend Coding 2:53 The speaker says LLMs now write better frontend code than he does, and accepts that as reality without ego.

![Slide asks why interfaces remain mostly static if models are so good.](https://assets.ai.engineer/sites/aiecode2025/sha256/10b471532be643d1050e846485c65a8f657f55af7e88c0a2400ae127dcea9595.webp)

Why mostly static UI? 3:00 Ruben Casas asks why interfaces remain mostly static when models can write UI code well.

![Slide asks where the Jarvis moment is, above a scene of a person using futuristic displays.](https://assets.ai.engineer/sites/aiecode2025/sha256/2d5eedfe0dc710e170773a40b20abc14b9bc3a27190fec418e4ef011b40bcd3f.webp)

Where is the Jarvis moment? 3:08 Casas uses a scene of floating displays to ask why UI windows that appear and disappear are not here yet.

![Speaker profile introduces Ruben Casas, a staff engineer at Postman, with a portrait and areas of expertise.](https://assets.ai.engineer/sites/aiecode2025/sha256/51a3b190a7ef2117481b79f47ce1083ecf3f43d30b878cc1e9b93c749a2b27ca.webp)

Ruben Casas 3:18 Postman staff engineer Ruben Casas has spent the past year exploring UI and generative UI, and has also worked with MCP Apps.

![Slide compares text chat to a terminal and describes intelligence without a mature interface language.](https://assets.ai.engineer/sites/aiecode2025/sha256/5d26e3149963598718890940de72af8148fd9fa3a5525a9f5810075dae6f534a.webp)

We have a new computer 3:43 Ruben Casas compares text chat to a terminal: it gives direct access to the new computer, but its interface language is still immature, like computing before the GUI.

![A statement says the interface for the new computer is still being figured out.](https://assets.ai.engineer/sites/aiecode2025/sha256/ad1045bcc9901c42f0aef3730180602154fcfc09a3c5ee226bb4df096223bd82.webp)

Finding an interface for the new computer 3:56 The speaker compares today’s AI interfaces to text-based computing in the 1970s. We have powerful models, but we’re still figuring out how people should interact with them.

![Slide states that people keep putting chat into their user interfaces.](https://assets.ai.engineer/sites/aiecode2025/sha256/b255d3c3474c7a4977a65415dc57af57f5aafefd617be9abaff895aef2d8c6a4.webp)

Chat is everywhere 4:08 One answer to the AI interface question is already widespread. SaaS companies keep adding a chat box to their existing homepages.

![Slide says chat is not the final interface and asks what comes next, alongside dark interface examples.](https://assets.ai.engineer/sites/aiecode2025/sha256/3fe22c9ccb14b2c3df4fc790a8e8cb75b4c682f6cfe376aa143a84fc633d7728.webp)

Chat is everywhere: what comes next? 4:20 Three different products put a prompt box front and center, even above a list of meetings and tasks. The speaker thinks chat works for now and asks what interface might come next.

![Slide presents super apps as environments for rendering third-party interfaces, with illustrative app screenshots.](https://assets.ai.engineer/sites/aiecode2025/sha256/5c0d0353119f5dfd13931ecd81ec7ea2d2ba25220606c3b7b4307faf466deb03.webp)

Super apps and third-party interfaces 5:04 MCP Apps lets third-party interfaces run inside a single AI assistant. The ChatGPT examples show how a pizza crawl could bring together a themed playlist, a map and restaurant booking times in one place.

![Text says both approaches could be valid parts of the evolution toward an interface for a new computer.](https://assets.ai.engineer/sites/aiecode2025/sha256/73f800b7914369a3f7999a8bc19d7ae8ad4035bf6d5fded3f5f09625807879a4.webp)

Evolution toward a new computer interface 5:13 Adding chat to individual apps and bringing those apps into one AI assistant could both work. The speaker leaves open which approach people will ultimately prefer.

![Slide compares third-party and first-party interfaces and lists static, declarative, and generative model outputs.](https://assets.ai.engineer/sites/aiecode2025/sha256/35d3eb2edff18f3eadcc199f00a4b0413f96fa5ad606d65d7f85003ae39a1068.webp)

Two different questions 5:48 Where the UI runs and what the model generates are separate design decisions. A team can consider hosting the UI in its own app or in an assistant like Claude, then ask whether the UI should be static, declarative or generative.

![Agent calls a tool with parameters and data, and the client renders a static component.](https://assets.ai.engineer/sites/aiecode2025/sha256/0e0edba666f1e9d7ef5d655b0b717b1aa28367500176baf2e4822b2cc952d8a4.webp)

Static Components 6:16 The agent calls a tool and supplies parameters and data. The client renders a component developers have already built, much as it would if a server had supplied the data.

![AG-UI Protocol title on a blank slide.](https://assets.ai.engineer/sites/aiecode2025/sha256/70815411b2a14a19adf16e916ba26849ee0a97d4d9d1ce354ff705046a9f5de5.webp)

AG-UI Protocol 6:47 AG-UI illustrates the static component approach. Developers register a client tool that maps to a React component. When the agent calls the tool, its arguments supply the props the component needs to render.

![An agent generates a JSON UI descriptor that combines with predefined components in a rendering engine to produce a client UI.](https://assets.ai.engineer/sites/aiecode2025/sha256/fca261c15837a0f50d365e5cf4851e26b6e248066008687d8d54dee2e708350d.webp)

Declarative UI 8:25 The agent generates a JSON description of the interface. A layout and rendering engine takes that description and the predefined components from the developer’s design system, then assembles the UI the client displays.

![Three illustrated phone screens for Airbnb, Netflix and Lyft accompany a statement about personalized experiences.](https://assets.ai.engineer/sites/aiecode2025/sha256/fdd6d1281b72de43c7bf9f2b0e1101943c028b29ca97c15132967c209943b095.webp)

Server Driven UI 8:40 The Airbnb, Netflix and Lyft mockups share a basic phone layout with different content and branding. Netflix illustrates how a server can personalize each viewer’s homepage while still using Netflix’s existing UI components.

![A JSON Render chat example displays a three-dimensional cubic unit cell.](https://assets.ai.engineer/sites/aiecode2025/sha256/8531e58717c76c8fcd9f0441126d40fd8bfe8796a2516a864cba1ec952b97494.webp)

JSON Render: Interactive 3D 9:18 The json-render chat example displays a 3D crystal unit cell with atoms at the corners of a cube. It invites the user to rotate and zoom. The model generates the JSON that configures the prebuilt components behind the interaction.

![Slide stating that components are still static.](https://assets.ai.engineer/sites/aiecode2025/sha256/47101f6c8593e794a6e5bb323f39697304ac50cf086ef3183e3efd968de7105d.webp)

Still “static” components! 9:38 The LLM generates JSON describing how to use components developers have already built. The speaker sees this as a balance between flexible layouts and the predictability of an existing design system.

![Slide describes declarative generative UI as a balance between flexibility and consistency.](https://assets.ai.engineer/sites/aiecode2025/sha256/a168b1e86c680e6b81cf4705aa4300a3b14275946aedaa2ed6f605ec21bb3e5c.webp)

Declarative generative UI 9:42 The model generates JSON that assembles predefined components. The speaker sees this as the best balance today between giving the model flexibility and keeping the interface predictable within a design system.

![Slide proposes generating frontend code on demand and diagrams an agent producing code for a client UI.](https://assets.ai.engineer/sites/aiecode2025/sha256/391ee1a1ce8214c0b2d57c6c5f01e3c26f90c5c89ce48f33e2f4fd78580ae646.webp)

Generative components 10:15 What if the agent wrote the frontend itself at runtime? The proposed flow sends freshly generated HTML, CSS and JavaScript to the client on demand. The closing question flags the risks of running that code.

![A partial diagram shows a model agent leading to a tool call.](https://assets.ai.engineer/sites/aiecode2025/sha256/58ca19f9553dee773d5089888c3004b2c13360027088919e937f385dcdd53e33.webp)

Model and tool call 10:38 The agent starts by making a tool call. In the proposed flow, the tool can ask the same model through reverse sampling, or another model, to write the interface on demand.

![A diagram shows a model agent leading to a tool call and a second model labeled HTML, CSS, and JavaScript.](https://assets.ai.engineer/sites/aiecode2025/sha256/b15c9c00287b2087c295875edaf635254e3a5376ee983c463193fea5bb7ff101.webp)

Model, tool call, and generated code 10:48 The tool call leads back to a model, which writes the HTML, CSS and JavaScript for the client. The original agent can generate that code through reverse sampling, or a different model can do it.

![A Postman preview displays a generated Paris weather card with a temperature and a playful weather description.](https://assets.ai.engineer/sites/aiecode2025/sha256/3529e1f1f7348ba4ed52e4043637f4e60ec37ce35eba0b242dfc81d97ae0bd0e.webp)

Generated weather UI demo 11:04 Postman previews a Paris weather card showing 12.4 °C and patchy rain. In one tool call, the agent wrote the HTML, CSS and JavaScript and came up with a comparison to waiting for a train in a windy Métro tunnel.

![A slide says that if you do not trust third-party code, you should not trust code generated by LLMs.](https://assets.ai.engineer/sites/aiecode2025/sha256/19209a7dedf1d364dc974f10748bacd6ef2e9d9c9564f14289c3b6414af5b5e7.webp)

Trusting LLM-generated code 11:32 The speaker applies the same trust standard to model-generated UI as to third-party code. If you wouldn’t run an outside developer’s code directly for users, an LLM’s output deserves the same caution.

![A slide says generative UI needs a distribution model, a boundary, containment, and a sandbox.](https://assets.ai.engineer/sites/aiecode2025/sha256/08bb3f091631944aa7604b43ed67dcbfc055b01dbf69036787bc5ba9eedc31a7.webp)

Generative UI distribution model 11:48 Delivering model-generated interfaces means deciding where their code can run. The speaker calls for a sandbox that sets a boundary around the generated UI and contains its execution.

![Five points on MCP Apps, including delivery, tool calling, sandboxing, and first- and third-party interfaces.](https://assets.ai.engineer/sites/aiecode2025/sha256/c448200eef35b7556be4a73cb9c78b8e9cb273cb18dd158b902236902a4c5db8.webp)

This is Why MCP Apps Matters 12:23 The speaker favors MCP Apps for delivering generative UI because they combine default sandboxing with authentication, tool calls and messaging between the UI and the agent. The same mechanism can serve both third-party and first-party interfaces.

![A periodic-table interface appears beneath a heading about Anthropic's MCP Apps direction.](https://assets.ai.engineer/sites/aiecode2025/sha256/4cef7a0980567cbbb9bc39ea1d7357a0066aadaecaef32798c8b9fcac888796f.webp)

Anthropic's MCP Apps direction is strategically interesting 12:32 Claude’s interactive periodic table shows aluminium’s properties when the cursor points to Al. What interests the speaker is that Anthropic chose MCP Apps for its own visualizer, using the same mechanism that delivers third-party interfaces.

![Slide states that today is probably not the final form.](https://assets.ai.engineer/sites/aiecode2025/sha256/bd6068bd0926f83ffeaa516d7930b843b6e5aaeacbd992ca7944c00f2cae561a.webp)

Today is probably not the final form 13:26 The speaker leaves open whether chat or MCP Apps will be the lasting interface for AI. Even familiar visions of a personal assistant with floating windows may be too predictable.

![Slide describing shared artifacts and human–agent collaboration, with a partially clipped Excalidraw sequence diagram.](https://assets.ai.engineer/sites/aiecode2025/sha256/0e97a369b43eb782274969f57acac14dd72a5112b2d3e8bdbefd08ea9fa4c6c5.webp)

Beyond Components… Toward Collaboration 15:24 A request in chat produces an MCP Apps sequence diagram, which opens on an Excalidraw canvas. The person and the agent can work on the same diagram, alternating between asking the agent for changes and editing it directly.

![Closing slide reads, “We Are Still Early” and “Let’s create the interface for this new computer!”](https://assets.ai.engineer/sites/aiecode2025/sha256/69ccab28683f5ed8c483c0a96c80fc982914efa13b428aae2c6a7181fa355ac0.webp)

We Are Still Early 16:15 The speaker closes by inviting the audience to help design how people will work with AI. He expects more personalized, collaborative interfaces but says their eventual form is still an open question.

Read the talk

## Beyond Components: Designing Generative UI for MCP Apps

![Selected presentation frame from Beyond Components: Designing Generative UI for MCP Apps — Ruben Casas, Postman at 360 seconds](https://ai.engineer/api/talk-essay-media/28df14612ce5f631ba6e46641aca9a3114bdb38044c7c1ecbfd7face42c43d4e)

Beyond Components: Designing Generative UI for MCP Apps

Ruben Casas of Postman examines the progression from static components to declarative interfaces and runtime-generated code, explaining why MCP apps provide essential containment and how shared human-agent workspaces could reshape interaction.

From a talk by [Ruben Casas](https://ai.engineer/speakers/ruben-casas)

At a glance

### Ideas worth remembering

- Distinguish **where an interface runs** from **what the model generates**; deployment inside a super app and the degree of UI generation are separate architectural choices. [3:57](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=237s)
- **Static component** systems let agents provide data and properties to developer-built interfaces, as illustrated by the AG UI protocol and Goose auto visualizer. [6:17](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=377s)
- **Declarative UI** uses descriptors such as JSON, YAML, or Python to assemble approved components, balancing personalization with design-system consistency, predictability, and potentially lower token costs. [7:29](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=449s)
- **Generative components** can create HTML, CSS, and JavaScript at runtime, but their flexibility introduces the same fundamental trust concerns associated with executing unfamiliar code. [9:35](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=575s)
- **MCP apps** provide a delivery boundary with sandboxing, authentication, tool calling, and interface-agent messaging for both third-party and first-party generated UI. [11:41](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=701s)
- A shared drawing could let a person and an agent edit the same artifact together. The Excalidraw MCP App illustrates this possibility, though the broader interface model remains unresolved. [14:28](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=868s)

01 [0:15 ↗](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=15s)

### The interface has not caught up with the model

![Selected presentation frame from Beyond Components: Designing Generative UI for MCP Apps — Ruben Casas, Postman at 161 seconds](https://ai.engineer/api/talk-essay-media/fabf7ce02c3b3eaf2efe6865adb6b540f4bc6e470d0614806730a188e182abeb)

The interface has not caught up with the model

Ruben Casas traces a shift from early workflows in which developers prompted ChatGPT for component code, copied the result, corrected it, and repeated the process. He identifies GPT-5.2 and Opus 4.5 as models that demonstrated stronger performance on long-horizon work and high-fidelity UI generation, producing functional interfaces quickly and sometimes with meaningful design judgment. [0:15](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=15s)

His personal example is a blog rewrite generated from a single prompt. The resulting interface included a search box, a blur animation, and accessibility features he had not explicitly requested. For Casas, the significance is not simply that models can emit more code: they can sometimes make frontend decisions that exceed what their human operator initially specified. [1:30](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=90s)

That capability creates a central tension. If models can generate sophisticated frontend code, why do agent products still rely so heavily on text conversations and largely static interfaces? Casas frames contemporary interaction as direct access to a powerful new computer whose mature graphical interface language has yet to emerge. [2:49](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=169s)

02 [3:57 ↗](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=237s)

### Separate where the interface runs from what the model creates

![Selected presentation frame from Beyond Components: Designing Generative UI for MCP Apps — Ruben Casas, Postman at 299 seconds](https://ai.engineer/api/talk-essay-media/c1cfd8c5ae4e3bca8f31f2abd7266e33da24f4885e37b19def14fb6dab492f61)

Separate where the interface runs from what the model creates

Casas distinguishes two competing deployment patterns. One puts chat inside many existing applications; the other concentrates interaction in an agent-centered super app such as ChatGPT, Claude, or Gemini, with MCP apps rendering third-party interfaces inside that shared environment. He treats both as plausible transitional arrangements and explicitly declines to predict which consumers will ultimately prefer. [3:57](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=237s)

The more consequential architectural question is separate: **what is the model actually generating?** Whether an interface appears inside a standalone product or a super app does not determine whether the model supplies component properties, assembles a declarative layout, or writes executable frontend code. This distinction makes it possible to compare interface-generation strategies without confusing delivery location with generation capability. [5:05](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=305s)

In the **static component** pattern, developers build components in advance while the agent orchestrates a tool call and supplies data or properties. The client then renders the corresponding predefined component. Casas emphasizes that this resembles familiar client-rendered interfaces: the primary difference is that an agent produces or selects the inputs. [5:05](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=305s)

He offers two concrete implementations. The AG UI protocol provides an SDK that maps a registered client tool to a React component, passing tool-call properties into the component. Goose, an MCP client, includes Goose auto visualizer, which organizes incoming data and matches it to visualization components created beforehand by the Goose team. [6:17](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=377s)

03 [7:29 ↗](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=449s)

### Declarative UI expands flexibility without abandoning constraints

![Selected presentation frame from Beyond Components: Designing Generative UI for MCP Apps — Ruben Casas, Postman at 522 seconds](https://ai.engineer/api/talk-essay-media/5c9b1230b2ebbd8002dd24c592e10a124a783fb7586d348ff76ce38ada4f9149)

Declarative UI expands flexibility without abandoning constraints

**Declarative UI** retains developer-built components and the surrounding design system but changes what the agent produces. Instead of only providing properties for a predetermined component, the agent emits a descriptor, such as JSON, YAML, or a Python representation associated with FastMCP2. A translation or rendering engine interprets that descriptor and assembles the final interface from approved components. [7:29](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=449s)

The gain is more dynamic composition and personalization within established visual and functional boundaries. Casas compares this approach to Netflix-style server-driven personalization, where different people receive different homepage arrangements even though those arrangements still use the same underlying Netflix interface elements. [7:29](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=449s)

He points to JSON Render, built by Vercel, as an example of mapping components through JSON and YAML to produce dynamic interactions. The essential limitation remains deliberate: the language model generates the descriptor, not the components themselves. As a result, the interface can vary in arrangement and content without becoming unconstrained executable code. [8:35](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=515s)

Casas presents declarative generation as a strong practical balance for the current moment. It preserves design-system consistency and predictable output while offering more flexibility than direct component-property mapping. He also suggests that this approach can be faster and potentially cheaper because the system does not need to spend as many tokens generating an entire interface from scratch. [9:35](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=575s)

### Declarative interface generation

**Agent** Generates interface descriptors

**Descriptor** JSON, YAML, or Python

**Rendering engine** Translates descriptors

**Approved components** Developer-built design system

**Personalized interface** Dynamic, constrained composition

Model-generated descriptors become personalized interfaces through a rendering engine and predefined components.

Read the diagram as text
- **Agent.** Generates interface descriptors
- **Descriptor.** JSON, YAML, or Python
- **Rendering engine.** Translates descriptors
- **Approved components.** Developer-built design system
- **Personalized interface.** Dynamic, constrained composition
- Agent → Descriptor: generates.
- Descriptor → Rendering engine: interpreted by.
- Approved components → Rendering engine: mapped by descriptors.
- Rendering engine → Personalized interface: renders.

04 [9:35 ↗](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=575s)

### Runtime-generated components introduce a new trust boundary

![Selected presentation frame from Beyond Components: Designing Generative UI for MCP Apps — Ruben Casas, Postman at 671 seconds](https://ai.engineer/api/talk-essay-media/45a7be8687d61d8de789488bad7067549632213d2e5bb18eb1d42730c22b4d6f)

Runtime-generated components introduce a new trust boundary

The next step in Casas’s progression is **generative components**: allowing a model to write frontend code on demand at runtime. Rather than constraining the output to a descriptor interpreted by a fixed rendering engine, an agent can invoke the same model through reverse sampling or call another model to generate HTML, CSS, and JavaScript for delivery to the client. [9:35](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=575s)

Casas describes a Postman experiment built around a weather agent. In a single tool call, the system accesses a weather API, creates a joke, and generates the HTML, CSS, and JavaScript for an imaginative interface. In his description, the result does not depend on a predefined component catalog or an intermediate component-translation layer. [10:34](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=634s)

The additional freedom comes with a serious security limitation. If application developers do not automatically trust third-party code, they should not automatically trust model-generated code presented directly to users either. Casas therefore argues that runtime-generated interfaces require a delivery architecture with an explicit boundary, containment, and sandboxing. [10:34](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=634s)

### Runtime-generated interface delivery

**Tool call** Initiates runtime generation

**Model invocation** Reverse sampling or another model

**Generated UI code** HTML, CSS, and JavaScript

**Sandbox boundary** Contains untrusted generated code

**Client interface** Displays generated UI

A tool call invokes a model to generate executable interface code, which must cross an explicit sandbox boundary before client delivery.

Read the diagram as text
- **Tool call.** Initiates runtime generation
- **Model invocation.** Reverse sampling or another model
- **Generated UI code.** HTML, CSS, and JavaScript
- **Sandbox boundary.** Contains untrusted generated code
- **Client interface.** Displays generated UI
- Tool call → Model invocation: invokes.
- Model invocation → Generated UI code: generates.
- Generated UI code → Sandbox boundary: requires containment.
- Sandbox boundary → Client interface: enables sandboxed delivery.

05 [11:41 ↗](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=701s)

### MCP apps deliver containment and enable shared human-agent work

![Selected presentation frame from Beyond Components: Designing Generative UI for MCP Apps — Ruben Casas, Postman at 747 seconds](https://ai.engineer/api/talk-essay-media/0244c3cb950010c33ae9be0458d1beb0bb12f0c35b63e50121d0748e0ca83a21)

MCP apps deliver containment and enable shared human-agent work

Casas identifies **MCP apps** as a strong delivery mechanism for generated interfaces because the protocol supplies capabilities such as authentication, tool calling, and message passing between the interface and the agent. He also highlights default sandboxing through a double iframe, presenting containment as a prerequisite for distributing dynamically generated UI rather than an optional enhancement. [11:41](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=701s)

Although MCP apps commonly deliver third-party interfaces into an agent environment, Casas argues that the same architecture can support first-party UI. He points to Anthropic’s visualizer feature as an example of choosing MCP apps instead of inventing a separate rendering and delivery mechanism, suggesting that teams can reuse the same protocol features for interfaces generated within their own products. [11:41](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=701s)

His longer-term proposal moves beyond displaying generated widgets toward **human-agent collaboration** around shared artifacts. The Excalidraw MCP App illustrates this direction through a canvas that both a person and an agent can modify: the user can request changes conversationally while also clicking and editing the interface directly. The interface becomes a shared working space rather than a one-way visualization of agent output. [14:28](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=868s)

Casas explicitly characterizes the future as uncertain and speculative. Chat, MCP apps, floating windows, and familiar component metaphors may all represent intermediate forms rather than the finished interaction model. His strongest prediction is narrower: generative interfaces will become more personalized and collaborative as builders discover interaction patterns that make fuller use of agent capabilities. [13:06](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=786s)

### Related talks

- [The Future of MCP — David Soria Parra, Anthropic](https://ai.engineer/talks/v3Fr2JR47KA-future-of-mcp) David Soria Parra

## 主辦方機器逐字稿

[0:00](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=0s) [upbeat music] Okay.

[0:16](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=16s) Hello, everybody. So I know I am the person standing between you and your lunch. And- [laughing] But this is gonna be a very interesting talk that combines the l- the previous two talks into the future.

[0:27](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=27s) And that's what I want to talk about today. So back in, uh, November 2022, what we used to do was we used to go to ChatGPT and ask ChatGPT to, um, create a component, and we would just copy, paste.

[0:41](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=41s) You had to ask, reply in code blocks, then, you know, again, fix it, repeat. And this is what I call the poor man's vibe coding. And we have come a long way.

[0:52](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=52s) Um, it, it kind of worked. Um, it was very exciting. You could get, um, models to could actually build some UI for you. Um, and surely that was not gonna write better code than me, right?

[1:07](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=67s) And then things improved very, very rapidly, very, very fast.

[1:12](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=72s) What happened last year, and if you are aware what happened in the, the, the last months of 2025, was this acceleration, an incredible inflection point, uh, where things changed, and it will go down in the history books as, uh, things changed very fast all at once.

[1:30](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=90s) And this is in part because of the release of, uh, two very important models, which were, uh, 5.2 ChatGPT... Sorry, it was, yeah, uh, GPT 5.2 and Opus 4.5, and they were not just very good at, uh, most of the tasks, uh, long-horizon tasks.

[1:49](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=109s) They were also very good at high-fidelity UI generation, and they were producing very good working UI, sometimes thoughtful, sometimes really, really good, and also very fast.

[2:05](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=125s) Now, I experienced this when, um, I tried one of these models, uh, tried to rewrite my, my blog. I know people have used this in, uh, more creative ways, but I just tried, you know, a single prompt, rewrite my blog, and then it did this, which I didn't ask for.

[2:19](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=139s) Um, it created a nas- nice search box with a blur animation, with accessibility out of the box. And then that's when I realized that in the space of, of three years, uh, from when ChatGPT was released to today, we went from, uh, you know, a few lines of code is great, uh, it can...

[2:41](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=161s) It runs. Oh, it now can write better front-end code than me.

[2:49](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=169s) And you know what? I, I don't mind. No, no ego. Uh, it's just reality. Um, so here is a question. If these models are so good at writing UI code, why are we still stuck in this mainly old paradigm of mostly static UI?

[3:08](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=188s) And w- where is, where is that Jarvis moment that we've been talking about, um, earlier? Where are my floating UI windows that appear and disappear, and why are we not there yet?

[3:19](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=199s) So my name is Ruben Casas. I am a staff engineer at Postman, and I've been looking at, uh, UI and generative UI for the past year, and I've been working with MCP Apps as well.

[3:28](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=208s) And today, I want to show you what we're doing today and where we're going in the future.

[3:33](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=213s) So the news are we have a new computer, and as, uh, Andrej Karpathy put it, interacting with this new computer is like talking to the terminal. You have direct access to this operating system, and the GUI has not been invented yet.

[3:48](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=228s) It's like we are in the '70s, where everything was just text. And we have a super intelligence, but we don't have a mature interface language. And today, we are still trying to figure out what is this new interface for, for this computer.

[4:05](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=245s) And people ask, "Is it chat?" I'll show you what we, what we're doing today. And actually, this was a very recent, uh, tweet last week where people were complaining that most SaaS companies have been adding, um, chat to their, their homepages, and everybody's just putting chat everywhere.

[4:21](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=261s) And, and that's, that's fine. I don't have a problem with chat. Um, it's not the final UI. It's okay for now.

[4:29](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=269s) But the question is, if it's not chat, then, then what is the interface, uh, for this computer? On the other hand, as we have seen with, um, ChatGPT, uh, MCP Apps, is there is another, uh, thought which is we will have one app or a super app to rule them all.

[4:47](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=287s) And this is where, uh, MCP Apps comes in, where instead of putting all of these chat windows into your homepages and into every single app that you use, we will have a super app like ChatGPT or Claude or Gemini where you will be interfacing with most of the, the UI and the websites that we have today.

[5:05](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=305s) Um, and this is good. Uh, this is the way we're using, uh, uh, MCP Apps today to, to render third-party UI inside one agent environment. Now, these two options both could be valid, and, and I believe these are part of the evolution towards finding out what is a new interface for, uh, that computer.

[5:26](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=326s) And to be honest, I don't know which one is gonna be the, the final one. Consumers will tell us. Um, but one thing is these are two different questions.

[5:34](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=334s) Um, the question is, uh, where does the, uh, UI run? So in this case, is it third-party UI, a super app, or in this case, chat everywhere? But most interesting is what is the model generating?

[5:47](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=347s) And this is what I want to talk about today in terms of how are we generating, uh, this UI. And we have seen this. We have mostly static, declarative, and, uh, generative UI.

[5:57](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=357s) And I'm gonna describe, uh, briefly this one. So we have, um-

[6:02](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=362s) To start with the, the static components way of rendening, rendering UI, which is what most agents, uh, do today. Uh, the agent is just an orchestrator. The agent makes a tool call via MCP apps or the direct, um, agent tool call.

[6:17](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=377s) Then we will have some parameters and data passed to predefine static components that have been created by developers, and this is very similar to we- what we have been doing, uh, for the past twenty years with, with UI.

[6:32](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=392s) Um, and then the client renders a component. And if you see here, it's very similar to just getting a server to send some data and then the UI will be rendered by the client.

[6:41](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=401s) But in this case, the agent will be, uh, generating that data and the props, uh, to, to do this. And some examples that we have today are, uh, the AG-UI protocol.

[6:51](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=411s) They have an SDK where you can register a, a client tool that, uh, maps to a React component. The tool call will receive some props. Those props will be mapped to a static component that then will be rendered to, to the user.

[7:06](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=426s) Another example is, um, Goose. Um, Goose is a, an MC- an MCP client where you can, uh, try most of the MCP features, and Goose has this really interesting feature called Goose Auto Visualizer, where you can just pass any type of data to Goose, and Goose will try to match that data, organize it, and then pass it

[7:25](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=445s) to a set of predefined components that the Goose team have created. In this case, we have a few, um, interesting components that you can, uh, use to visualize your data.

[7:35](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=455s) So that's the static way. That's the most common way of, uh, generating UI today. But I have seen an evolution recently, uh, what we call now declarative UI. And declarative UI, uh, takes it to, uh, at, at the next level.

[7:51](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=471s) So we will still have some predefined static components that developers build, and it contains your design system and all these co- uh, um, components that you have. But instead of the agent just passing the props and the data, the agent uses a, a descriptor that could be either JSON or YAML, or I've seen Python as well with,

[8:10](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=490s) with Fa- FastMCP 2, and they have a, a descriptor in, in Python that maps to these predefined static components. And then you have this translation rendering engine that takes those descriptors and convert them into the final UI.

[8:26](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=506s) How is this different? Well, in this case, um, it is more dynamic. There are still static components, but it's more personalized. And you... If you look at this and you think that this might look familiar as well, it's because it is not new.

[8:41](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=521s) Um, Netflix has been doing this for a long time, uh, since the, the personalization and server-driven UI era, where when you go to the Netflix homepage, you will get a, a UI that is completely personalized to you.

[8:54](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=534s) But that's still mapped to the Netflix components and UI elements. Another very good, um, tool that I've seen recently is, uh, JSON Render. Uh, JSON Render is, uh, being built by Vercel, and it is a way to map your components using JSON and also YAML, they released the YAML support recently, and create all of these very dynamic,

[9:18](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=558s) very good UI interactions, uh, that you can use today. But now, JSON Render, uh, still, they say, is constrained to your static components. And yes, they're still static components.

[9:35](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=575s) The LLM is not genere-generating those components. The LLM is generating the JSON. However, I think in, at this point in time, uh, declarative generative UI is probably the perfect balance today in terms of flexibility and consistency, because you still want your design system, you still want to have, uh, predictability of what the UI is gonna be generated,

[9:58](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=598s) also faster and also potentially cheaper at this point, uh, so you don't create and, uh, use a lot of tokens to create the UI. But as I mentioned at the beginning, why, why are we still stuck here?

[10:09](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=609s) And what's the next level? I think the next level will be, uh, generative components. And generative components, uh, goes into like the, the premise I, I put at the beginning, where the models are good at writing front-end code.

[10:22](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=622s) They are good at writing React. They are good at React, uh, creating JavaScript, CSS. And the question is why we don't let them just write that on demand at runtime.

[10:34](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=634s) What could possibly go wrong with that, right?

[10:38](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=638s) This model, um, of generating the UI uses the agent capabilities, and in this case, you can also use a tool call, but instead of calling this, uh, layout rendering engine, you can call the same model with reverse sampling, or you can call another model that will generate the HTML, CSS, JavaScript on demand, and then it will be

[10:58](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=658s) passed to the client. I did this experiment, um, I work at Postman on this experiment where I created, uh, this weather agent that goes to the API, the weather API.

[11:08](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=668s) It creates a joke. It creates the HTML, CSS, JavaScript, all in one tool call. And you get presented with this random but very, uh, imagi- imaginative UI, where everything is created by the agent.

[11:22](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=682s) There is no component. There is no translation.

[11:25](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=685s) So there is, of course, a problem with this approach. Uh, and the problem with this approach is, uh, if we don't trust third-party code, well, we should not trust, um, code that is being generated by LLMs and then just present it to the user.

[11:41](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=701s) Uh, generative UI and, and this level of generative UI needs a distribution model. And this distribution model requires a boundary, requires containment, and requires a sandbox, which is what we were talking about earlier.

[11:55](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=715s) This is where I think MCP apps matter a lot, because MCP apps are the best, uh, delivery mechanism, uh, for, uh, generative UI. We have the features provided by MCP, including authentication and tool calling and message passing between the UI and the agent.

[12:14](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=734s) Uh, it's sandboxed by default with that double iframe. It's the default for third-party UI delivery today. That's this become the standard. And one interesting thing is it's not just for thir- third-party UI.

[12:27](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=747s) It can also be used for first-party UI. And this is why I think what Anthropic is doing with the, the visualizer feature is very interesting strategically speaking, because they could have just created their own rendering, um, and, and architecture mechanism for delivering this in, uh, interaction in, in Claude, but they decided to go with MCP

[12:52](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=772s) Apps because MCP Apps provide most of those, um, features that I mentioned earlier, uh, out of the box. So if Anthropic decided to use MCP Apps for their first-party UI, uh, you can ask yourselves why cannot we do the same?

[13:06](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=786s) It is, um, a very, very strong protocol, and especially when the UI is being generated on the fly by the agents, by the, the code, uh, coding models, then is the best, um, mechanism for delivery.

[13:21](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=801s) Now, today is probably not the final form, and people keep saying, "Is chat the final form? Is MCP Apps the final form?" We're st- we're still trying to figure this out.

[13:36](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=816s) And the obvious future is probably too obvious, and we said about, "Where is my Jarvis? Where is my floating windows?" And if you think about it, that's the obvious th- thing that people would think how we would look like if we were generating or creating a new, uh, user interaction.

[13:57](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=837s) But what I think is we don't have enough imagination yet and, and this analogy, uh, I heard recently is very interesting. When, when, uh, radio came out in the '30s, um, the, the, the first ra- um, sorry, the, the TV came out, the first, uh, TV shows were radio shows with cameras because they could not imagine what

[14:22](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=862s) you could do with this new technology. So this new technology that we have today is very similar when television came out and we are still in the radio era where we don't know all the amazing things that we will do in the future with this new media, with this, the new power that we have with the, with

[14:39](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=879s) the new computer, and we can see that we cannot even imagine what it's gonna look like. Uh, of course, this is a speculative, but what do I think is actually gonna happen is we are gonna be moving, uh, beyond components and more towards a collaboration, uh, true human agent collaboration.

[14:59](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=899s) If you haven't heard about the, uh, Excalidraw MCP App, uh, definitely check it out because the Excalidraw MCP App is not just for, um, output and visualization of diagrams.

[15:12](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=912s) The Excalidraw MCP App does something very interesting, which it creates a, a shared artifact. It creates a canvas where a human and an agent can collaborate together into a shared space where you can go back and forth with the agent and ask, you know, "Change this," but you can also click around, modify the UI the way that

[15:33](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=933s) you are used to, and that becomes the new way of interacting, the new way of experiencing the, the agent, um, powers. And, and at the moment, again, we are very constrained to our imagination and, and I believe these agents are very, very powerful for just, to just use them as a orchestrator and a delivery mechanism to show

[15:56](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=956s) me some visualizations. So I believe beyond components, it will be the future of generative UI will be more a collaborative experience where, yes, we will have some generative UI, but that UI is gonna be super personalized and it's gonna be collaborative.

[16:16](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=976s) So we, we are still early. Um, we don't have the answer. People say, you know, "What is, what is the f- future of, uh, the user interaction, the user interfaces?"

[16:27](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=987s) We don't know yet, but we can shape that future, uh, and create this, uh, new computer. And that's me. Thank you so much, uh, for listening to this. [audience applauding] You can find me, uh, and ask any questions.

[16:42](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=1002s) Thank you. [upbeat music]
