---
title: "AFK Engineering (Part 3): Gemini Audio & Live API — Thor Schaeff, Google DeepMind（補漏段落）"
description: Thor Schaeff 演講官方閱讀頁落地時漏抓的段落（Resources），取自 2026-12-24 現行網頁
created: 2026-12-24
updated: 2026-12-24
source: https://ai.engineer/talks/G1vNAkHrKIQ-afk-engineering-part-3-gemini-audio-live
published: 2026-12-10
tags:
  - coding-agent
  - ai-agent
---

> 本檔補 [[AI-Engineer-Schaeff-AFK-Engineering-Part-3-Gemini-Audio-and-Live-API]] 落地時漏抓的官方閱讀頁內容（Resources）。2026-12-24 取現行官方網頁 HTML，以 defuddle 關掉三個移除步驟（`removePartialSelectors`、`removeLowScoring`、`removeContentPatterns`）轉成 markdown，逐段比對原檔後只留原檔沒有的段落，文字未改；SVG 圖與逐字稿載入元件未收。官方內嵌資料標示的場次：AI Engineer Code Summit 2026（2026-11-10 至 2026-11-12）。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。成因見 wiki 的「defuddle 擷取漏節的成因與自檢」。

#### Further reading

- [Gemini speech generation](https://ai.google.dev/gemini-api/docs/speech-generation) Documentation [Try it ↗](https://ai.google.dev/gemini-api/docs/speech-generation)
	Explore how to direct speech with voice choices, accent, scene and delivery instructions, including multi-speaker scripts.
- [Tool use with the Live API](https://ai.google.dev/gemini-api/docs/live-tools) Documentation [Try it ↗](https://ai.google.dev/gemini-api/docs/live-tools)
	Use the function-calling guidance to decide when a conversation should wait for a tool and when the work can proceed asynchronously.
- [Music generation with Lyria](https://ai.google.dev/gemini-api/docs/music-generation) Documentation [Try it ↗](https://ai.google.dev/gemini-api/docs/music-generation)
	Explore the music-generation request behind a jukebox-style tool, including prompts for short clips and longer songs with lyrics.
- [Meet KUBI the Conversational Robot Barista](https://elevenlabs.io/blog/meet-kubi-the-conversational-robot-barista) Article 2025-04-04
	Schaeff’s case study follows a real coffee order through conversational tools, payment and dispensing services. It also explains why the robot uses different speech paths for scripted lines and live interactions.
