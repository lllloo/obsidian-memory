---
title: "Don't Ship Skills Without Evals — Philipp Schmid（補漏段落）"
description: Philipp Schmid 演講官方閱讀頁落地時漏抓的段落（正文章節 1 節、Resources），取自 2026-12-24 現行網頁
created: 2026-12-24
updated: 2026-12-24
source: https://ai.engineer/talks/0vphxNt4wyk-dont-ship-skills-without-evals
published: 2026-07-14
tags:
  - coding-agent
  - ai-agent
  - skill
  - evaluation
---

> 本檔補 [[AI-Engineer-Schmid-Dont-Ship-Skills-Without-Evals]] 落地時漏抓的官方閱讀頁內容（正文章節 1 節、Resources）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer World's Fair 2026（2026-06-29 至 2026-07-02）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

### A small harness for a newly released API

The practical example is a skill for the [Gemini Interactions API](https://ai.google.dev/gemini-api/docs/interactions-overview), an interface for working with models and agents. Schmid describes a training-knowledge gap: the API arrived after the relevant training, leaving **Gemini 3**, **Gemini 3.1** and **Gemini 3.5** without the context needed to use it reliably. The skill’s job was to supply that missing API knowledge and steer generated code toward the latest models. This is the talk’s historical motivation, rather than a claim about what every current model knows.

The team assembled 117 test cases from real-user code-generation requests, synthetic cases and feedback about outdated model choices—for example, code still selecting **Gemini 2.0** when **Gemini 3.0** was available. Schmid reports almost 90% performance on generating valid Interactions API code with the latest Gemini models in this 117-case evaluation. The spoken account does not supply the baseline or a complete scoring definition, so the result is best read as the outcome of this particular skill-development exercise.

![“Gemini Interactions API Skill” slide showing the target and evaluation suite alongside three rows of before-and-after model results.](https://ai.engineer/api/talk-essay-media/a899b69a4ad5a8d25159d50f3e8b017a29edbd56f89ccb2c6126ff5c3b3a1049)

The Gemini Interactions API skill case study pairs 117 test cases with model performance results.

The harness needed two assets: a JSON file of cases and a basic Python script. Each case recorded the user prompt, the target language—TypeScript or Python—a `should_trigger` flag and expected checks. The runner invoked Gemini CLI, parsed its output and made the result available for validation. Keeping the trigger expectation separate from output checks lets the evaluator distinguish a discovery problem from incorrect code after discovery.

[12:35](https://www.youtube.com/watch?v=0vphxNt4wyk&t=755s) [12:52](https://www.youtube.com/watch?v=0vphxNt4wyk&t=772s)

#### Further reading

- [8 Tips for Writing Agent Skills](https://www.philschmid.de/agent-skills-tips) Article 2026-04-13
	Philipp Schmid's practical guidance on descriptions, reference layers, negative cases, repeated evaluation and skill retirement.

#### Updates since the talk

- [Writing for Agents](https://www.aihero.dev/skills-writing-for-agents) Documentation [Try it ↗](https://www.aihero.dev/skills-writing-for-agents)
	Matt Pocock's guide to removing ineffective instructions and structuring agent-facing documents, including installation instructions for the skill formerly called writing-great-skills.
- [Gemini Interactions API documentation](https://ai.google.dev/gemini-api/docs/interactions-overview) Documentation [Try it ↗](https://ai.google.dev/gemini-api/docs/interactions-overview)
	Current official documentation for calling Gemini models and agents, managing conversation state and finding supported SDKs.
