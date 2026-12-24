---
title: Thor Schaeff 用 Gemini Live 把語音交給遠端 agent
description: 從點咖啡改口到即時點歌，區分語音理解、背景工作與執行確認，說明哪些回覆需要在播放前檢查
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/G1vNAkHrKIQ-afk-engineering-part-3-gemini-audio-live
published: 2026-12-10
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - automation
---

# Thor Schaeff 用 Gemini Live 把語音交給遠端 agent

[咖啡點單示範](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=292s)裡，Thor Schaeff 先改點拿鐵，豆奶改成杏仁奶，要求多冰後又改喝熱的。最後該送出熱杏仁奶拿鐵。逐字稿能回查每次改口，Smart Transcription 則嘗試直接給出最後的訂單。兩份輸出很適合放在一起驗收，看看它刪掉了哪句已撤回的要求，又保留了哪些仍有效的細節。

這是 AFK Engineering 第三場，來源見 [[AI-Engineer-Schaeff-AFK-Engineering-Part-3-Gemini-Audio-and-Live-API]]。延伸到遠端寫程式時，還要決定口頭討論在哪一刻成為可執行的要求。

## 對話沒停，工作進行到哪裡

- [16:24](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=984s) Live 可以一邊維持對話，一邊把需要較長推理的問題交出去。要驗收這種體驗，可以在等答案時插入一句更正，聽回覆有沒有採用。演講時這是 Gemini 3.8 Live Extended Thinking 的能力；2026-12-24 官方建議用 `gemini-live-1`，`thinking_level` 設到 `LOW` 以上才會背景推理，工具也須宣告成非同步（[官方文件](https://aistudio.google.com/docs/live-api/thinking)）。
- [24:36](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1476s) 要啟動遠端 coding agent，應用程式需提供工具並處理呼叫，讓 agent 在 sandbox 做事，再把進度送回對話。第二場 [[Philipp-Schmid-用-Gemini-Managed-Agents-審查-PR]] 說明如何指定工作環境與帳號。
- [26:51](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1611s) 台上跑通的非同步例子是 DJ 點歌。Lyria 產歌時 DJ 還能接話。若拿來做工程介面，應把「已收到要求」「已啟動工作」「已取得結果」分開回報，避免把流暢的應答誤當成完工通知。Google 對 Gemini Live Duplex 1 也警告：工具超過 15 到 20 秒才回應，模型可能提前宣稱有結果，狀態要以 `function_call` 事件為準（[官方文件](https://aistudio.google.com/docs/live-api/duplex)）。coding agent 工具宜先回「已啟動」，完成後另送結果（推論）。

[Google 的工具支援表](https://ai.google.dev/gemini-api/docs/live-api/tools)按模型、模式與介面區分同步和非同步呼叫。選型時要查實際組合，範例連線可參考 [Gemini Live API examples](https://github.com/google-gemini/gemini-live-api-examples)。

## 什麼時候還來得及改口

[31:20 的問答](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=1880s)提出兩種會議用法。會中每個提議即時改畫面，適合試作。等會議結束才產生計畫，則能納入後來推翻前案的意見。多人討論自動變成功能仍是構想。若會改共享資料，建議先顯示最後理解的要求和預計動作，請負責人確認後才送出。

[38:47](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=2327s) 講者也說明播放前的控制點。把辨識、文字回覆、語音合成串起來，可以先檢查文字再開口。若逐字稿與音訊同時到達，看到文字時聽眾可能已經聽見。能否在執行前改口，也正是 [[AI-Engineer-演講精華-人離開後的任務邊界]] 用來檢視委派流程的問題。
