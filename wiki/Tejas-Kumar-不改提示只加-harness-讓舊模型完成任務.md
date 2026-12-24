---
title: Tejas Kumar 不改提示只加 harness 讓舊模型完成任務
description: 用 GPT-3.5 Turbo 在 Hacker News 按讚的現場示範，依序加上迴圈上限、context 修剪、確定性驗證與程式登入，全程不動提示
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/C_GG5g38vLU-ai-agent-harnesses
published: 2026-05-18
parent: "[[wiki/01.index]]"
tags:
  - agent-framework
  - ai-agent
---

# Tejas Kumar 不改提示只加 harness 讓舊模型完成任務

agent 沒照要求做事時，多數人的第一反應是改提示。IBM 的 Tejas Kumar 在 [[AI-Engineer-Kumar-Harnesses-in-AI-A-Deep-Dive]]（AI Engineer Europe 2026，場次在 4 月、影片 5 月上架，約 20 分鐘）現場做了一個反向實驗：選一個舊模型、任務提示與 system prompt 一個字都不改，只改模型外圍的 TypeScript，看結果會不會變（[7:10](https://www.youtube.com/watch?v=C_GG5g38vLU&t=430s)）。

## 定義：harness 比 agent loop 大

他把目的訂為 reliability（[1:17 起](https://www.youtube.com/watch?v=C_GG5g38vLU&t=77s)）：推論是租來的，模型是黑箱，context window 有限，能控制的只有模型周圍的系統。比喻是攀岩吊帶，把人接到穩定的錨點上，限制能漂多遠。

他區分兩種 harness：機器學習領域的 eval harness 是把輸入餵給模型、檢查輸出的測試執行器；本場講的 agent harness 是模型周圍所有把它接到穩定環境的東西。組成（[4:11](https://www.youtube.com/watch?v=C_GG5g38vLU&t=251s)）：

| 構件 | 作用 |
|---|---|
| Tool registry | 名稱、描述、參數與可執行的實作 |
| Context 管理 | 讓對話留在可用的長度內 |
| Guardrails | 例如 max steps，超過就終止這次執行 |
| Agent loop | 反覆呼叫模型、執行工具、記錄事件 |
| Verification | 用環境裡的證據確認結果，例如 coding agent 做完後跑 lint 與測試 |

agent loop 只是其中一項；外層還可以有一個 harness loop 管理整次嘗試的重跑。

## 示範：四步改動

任務是到 Hacker News 幫排名最高、還沒投過的文章按讚，模型是 GPT-3.5 Turbo，用 Playwright 開 Chromium。初始 context 只有兩則訊息：一段最基本的 system prompt 和使用者任務。

[程式碼已公開](https://github.com/TejasQ/basically-ai-harness)，一步一個分支（0 到 4），但現在不能照原樣重跑：OpenAI 已在 2026-10-23 [關閉 GPT-3.5 Turbo](https://developers.openai.com/api/docs/models/gpt-3.5-turbo)，repo 寫死的模型在它呼叫的 OpenRouter 上也已下架（2026-12-24 查）。換成新模型就不是同一個實驗了。

| 步驟 | 改了什麼 | 結果 |
|---|---|---|
| 0. 裸迴圈 | 只有工具與迴圈，模型回 stop 就結束 | 第四輪回報按讚成功，實際上點擊後被導到登入頁，沒有投成（[9:24](https://www.youtube.com/watch?v=C_GG5g38vLU&t=564s)） |
| 1. Guardrails | `maxIterations` 到上限就停，`maxMessages` 超過時，他口述是觸發 context 修剪，公開的程式碼則是直接終止（見表後）；預設值是 15 輪與 50 則訊息，[事後文章](https://tej.as/blog/what-is-an-agent-harness)說台上用的是 6 輪；trace 記下每輪的 context 大小與有沒有修剪過 | 行為沒變，多了邊界與可觀測性 |
| 2. 抽出 `runHarness` | 把開瀏覽器、建工具、建 context、跑迴圈、關瀏覽器收進一個函式，入口剩 19 行 | 只是搬動 |
| 3. 確定性驗證 | 外層迴圈最多跑三次嘗試；`verifySuccessfulUpvote` 檢查工具歷史裡有沒有一次落回首頁的按讚點擊，落在登入頁就判定失敗 | 任務仍失敗，但 agent 的「成功」被驗證器的失敗原因取代（[14:58](https://www.youtube.com/watch?v=C_GG5g38vLU&t=898s)） |
| 4. 登入處理器 | 每輪檢查瀏覽器 URL，在登入頁就由 harness 填帳密送出，再加一則訊息告訴 agent 已登入、回去 Hacker News | 一次嘗試、六輪完成；他另外在頁面上看到 unvote 連結，確認票真的投了（[17:20](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1040s)） |

第 3 步之後的狀態，閱讀頁稱為 fails truthfully：系統能分辨真的沒解決和編出來的成功。

第 4 步的重點在位置（[16:04](https://www.youtube.com/watch?v=C_GG5g38vLU&t=964s)）：登入由 harness 做，不由 agent 做。憑證可以來自環境變數，不寫進提示；模型只負責追任務，可預測又敏感的那一段交給程式。

Context 修剪的寫法他自己說是 "extremely basic and extremely naive"（[11:16](https://www.youtube.com/watch?v=C_GG5g38vLU&t=676s)）。口述是保留 system prompt、使用者提示與最近兩則訊息，中間全丟；投影片上的程式碼說明則是保留前兩則，再用最新的訊息填滿上限（迴圈設的上限是 20 則）。兩種說法都不做摘要，中間的狀態會直接消失。

修剪與 `maxMessages` 在[程式碼](https://github.com/TejasQ/basically-ai-harness/blob/1/agent/5-loop.ts)裡是兩件事：迴圈每輪先把訊息修到 20 則以內，再檢查護欄，超過 `maxMessages` 會中斷任務而不是壓縮（50 則的上限因此碰不到）。自己實作時兩者要分開寫。

## 示範以外的兩件事

- **OpenRAG**（[18:02](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1082s)）：他說這是 IBM 的開源專案，在企業環境對 Teams、通話、PDF、發票等來源做 RAG，harness 提供企業級安全。閱讀頁註明逐字稿沒有交代安全架構，也沒有獨立量測。
- **動態產生的 harness**（[19:26](https://www.youtube.com/watch?v=C_GG5g38vLU&t=1166s)）：設想 agent 在動手前（例如買機票）先為這個任務寫出限制與驗證結構，他形容是加強版的 plan mode。這是設想，演講沒有展示。

## 強度與限制

- 講者在 IBM 任職，開場說自己與這場沒有利益關係；OpenRAG 是雇主的專案。
- 證據是單一任務、單一模型、現場跑一次的示範。閱讀頁明寫它沒有證明每種任務都能這樣變可靠，也沒有比較不同的 harness 設計或給出更廣的量測。
- 第 4 步原版有重複投票的漏洞：登入前那次點擊在登入後就已生效，harness 卻叫 agent 回去再投，而驗證器只看有沒有成功點擊過一次。[修正 PR](https://github.com/TejasQ/basically-ai-harness/pull/2) 在 2026-06-16 合併；台上那次是否重複投票無法證實。寫驗證器時，還要檢查有副作用的動作是否只做一次、對象是否正確。
- 「好 harness 可以讓便宜或較小的模型夠用、省錢」是他的主張，示範只支持其中有界的一版：一個舊模型在補上登入與驗證後完成一個固定流程。
- 示範的登入處理器是針對單一網站寫死的；換網站或遇到驗證碼時怎麼辦，演講沒有談。

## 相關頁面

同一位講者之後的工作坊 [[Tejas-Kumar-從空迴圈建立-coding-agent-harness]] 是本場的加長實作版：題目從瀏覽器 agent 換成 coding agent，並把這裡的迴圈上限與 context 修剪擴成權限與預算護欄、快取與壓縮、階段子代理。

- [[Agent-Harness-Engineering-框架綜述]]：harness 範疇的整理；本場是其中「驗證」與「護欄」兩塊的最小可執行示範。
- [[Philipp-Schmid-刪掉九成-harness-反而更好]]：反方向的實驗，在較新的模型上刪掉結構化工具；兩場合起來看，該留的是驗證與憑證處理這類模型變強也不會自己長出來的部分（此為本頁推論）。
- 跨場對照見 [[AI-Engineer-演講精華-harness-engineering-與長時-agent]]。
