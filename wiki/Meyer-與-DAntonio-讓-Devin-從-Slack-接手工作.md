---
title: Meyer 與 DAntonio 讓 Devin 從 Slack 接手工作
description: 拆解 Slack 自動分流如何跨任務保留審查偏好，從仍失效的付款按鈕看出評分器漏驗的最後一步
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/G5HSZdJKzCQ-do-it-all-devin
published: 2026-12-14
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - automation
  - memory
  - evaluation
---

# Meyer 與 D’Antonio 讓 Devin 從 Slack 接手工作

Santiago 在預覽環境按不了 **Request Payment**，把問題貼進 Slack。Devin 接手調查、回了第一輪，Charlie Meyer 用手機補充指令。追問之後才知道，按鈕仍然不能用。若評分只檢查「收到回報、啟動調查、有回覆」，這次就會拿滿分。

這是 [[AI-Engineer-Meyer-DAntonio-Do-It-All-With-Devin]] 的[現場案例](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=914s)。講者來自 Cognition，前半段是 Meyer 的個人流程，後半段由 Giovanni D’Antonio 談模型與評測。把付款案例當成驗收題，是綜合兩段的讀法。

## 一條訊息怎麼帶起兩份 review

1. **留下工作脈絡。** Meyer 把通報、待辦和前一天未解的阻礙放到團隊可見的頻道。早上十點的摘要還能回答「哪個阻礙我花半分鐘就能解除」。合併後要找回最初的回報者，請對方在原環境確認。[4:43 起](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=283s)
2. **先定義審查標準。** 公開 API 的審查包含沿用既有實作、保持簡單，新增端點時考慮異常輸入測試。Meyer 把它命名為 *scrutinous review*，之後只需附 PR 連結。兩個採不同模型的 agent 各自審查，主 agent 合併並去重，留給人判斷。[11:14 起](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=674s)
3. **分開記錄動作和結果。** 一個例子是他說應用程式未受通報問題影響，Devin 仍預防性合併升級。另一個就是付款按鈕。前者不能從合併紀錄倒推出曾受影響，後者不能從調查紀錄推出已恢復。[13:44 起](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=824s)

## 換了 session，誰還記得先前的事

[20:10 的問答](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1210s)拆開了三件容易混在一起的事。以下於 2026-12-24 對照產品文件。

| 狀態 | 誰能用 | 對設計的影響 |
|---|---|---|
| 自動化的 scratchpad | [Auto-triage](https://docs.devin.ai/product-guides/auto-triage) 的長跑監控者與子任務共用 | 記原始回報、重複案件、負責人與指派修正。Meyer 描述自己的設定每則訊息都開工作，文件的通用流程則先過濾與去重 |
| 個人記憶 | [Memory 文件](https://docs.devin.ai/product-guides/memory)明載自動化開出的 session 不讀寫個人記憶 | 講者提到 dreaming，不能據此推定個人筆記會自動傳給頻道內所有任務 |
| Slack 原對話 | 取決於授權身分能讀哪些討論串 | Meyer 說有些私訊只有他能看到。把內容帶回多人頻道前還要判斷回覆對象，能取得內容不代表適合轉述 |

Auto-triage 文件已把它列為舊功能，新通報流程導向 [Devin Oncall](https://docs.devin.ai/product-guides/devin-oncall)，但 Oncall 只供 Teams 與 Enterprise 方案，Free、Pro、Max 不含。

要重做 Meyer 那種常駐隊友，現在可先看 [Devin Bots](https://docs.devin.ai/work-with-devin/bots)（2026-11-19 [推出](https://docs.devin.ai/release-notes/overview)）：Bot 有自己的身分、權限與 Slack app，可由排程或事件觸發。它的記憶與個人記憶分開，但所有能用這個 Bot 的人都讀得到，別讓共用的 Bot 記住私人內容（官方文件，未實測）。

這場可用來理解狀態歸屬，安裝入口應另查現行文件。與 [[AI-Engineer-演講精華-Harness-與委派實戰]] 的長期記憶比較時，先問「這份記憶屬於哪一個人或哪一組工作」。

## 評分器漏掉的最後一步

[24:53 的速度比較](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=1493s)用模擬重播比較 800 個 token。每秒 200 與 60 個 token 分別約需 4 秒和 13.3 秒，前者是 SWE-2 Flash，後者是較大的 SWE-2。這段沒有把取資料、等工具和跑測試的時間算進去。**勿引用成完整 PR 審查快了三倍。** 換成快的模型也不一定保住能力：[廠商自報](https://cognition.com/blog/swe-2-flash)兩者在 FrontierCode 2.0 幾乎同分（24.0 對 24.1；演講投影片寫 24.0 對 23.8），DeepSWE 1.1 則是 60.1 對 73.0。

[42:27 的問答](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=2547s)轉向誰能判定任務完成。若模型產生題目又替題目寫驗證器，得分捷徑就可能被強化。D’Antonio 提到團隊仍做人工評分。他的[評測文章](https://www.giovannidantonio.com/blog/science-of-benchmarking-part-1)把每題輸出、判定、延遲、token 與成本分開存，讓人能回看分歧。

套回付款案例，驗收紀錄至少要能回答「哪個環境、哪個角色、按了哪個控制項、實際進入哪一步」。沒有回到預覽環境重試，就保留為待驗證。這是由案例推導的做法，未在 Devin 實測。如何把這個判準接到合併前的檢查，見 [[AI-Engineer-演講精華-從重現到合併]]。
