---
title: Karan Vaidya 讓多個 agent 協作值班
description: 以部署後監看與夜間告警說明按資料來源和跨服務模式分工，辨別誰能調查、通知與決定回滾
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/UexsaUJzmjg-what-it-takes-run-company-on-agent
published: 2026-12-13
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - automation
---

# Karan Vaidya 讓多個 agent 協作值班

凌晨三點，有一則新公告可能影響團隊使用的服務。要叫醒誰？Karan Vaidya 在 [[AI-Engineer-Vaidya-Run-a-Company-on-Agent-Swarms]] 把問題拆成兩步。先判斷「這件事可能跟我們有關嗎」，再判斷「自己的系統裡已經出現值得立即處理的訊號嗎」。第二個問題才決定是否半夜叫人。

## 三種觸發，三種交付

| 觸發 | agent 要回答什麼 | 結果交給誰 |
|---|---|---|
| [每三小時讀外部公告](https://www.youtube.com/watch?v=UexsaUJzmjg&t=399s) | 這批消息和現有依賴、雲端環境、應用有關嗎 | 相關項目通知負責人，其他項目留下排除原因 |
| 每半小時查內部活動 | 已知風險是否在本地留下跡象 | 可疑活動立刻通知值班人員，較低急迫性的異常留到隔天早上 |
| [部署、設定或環境變數改變](https://www.youtube.com/watch?v=UexsaUJzmjg&t=519s) | 變更後 API、資料庫與使用者端的錯誤有沒有一起變化 | 回到原部署討論串，標記執行變更的人，提出處置或回滾建議 |

[6:37 的投影片](https://www.youtube.com/watch?v=UexsaUJzmjg&t=397s)列出 14 個來源與 14 個讀取者。畫面上最近一次讀了 62 則、4 則相關、歸出 1 種新事件類型。這是一次篩選紀錄，無法計算漏報率。[10:12](https://www.youtube.com/watch?v=UexsaUJzmjg&t=612s)提到部署後 14 分鐘給建議，是單一示例，勿引用為平均偵測時間。

## 按來源分工的盲點

[15:25 的問答](https://www.youtube.com/watch?v=UexsaUJzmjg&t=925s)指出一種漏報情境。每個服務的異常都輕微，若每個子任務都只上報自己認為嚴重的項目，最後彙整的人就沒有材料可比。

Composio 的做法是保留熟悉單一來源的 agent，再交給另一個 agent 追蹤一種已知的跨服務模式。前者熟悉資料在什麼位置，後者知道哪些事件必須一起看。[17:15](https://www.youtube.com/watch?v=UexsaUJzmjg&t=1035s)講者補充，能確定寫成條件的比對就改用程式。這個安排仍要有人先辨認出值得追的模式。

另一種漏報來自資料來源本身：[14:23 的投影片](https://www.youtube.com/watch?v=UexsaUJzmjg&t=863s)提醒，斷掉的來源也會回報零筆，相信「一切正常」之前要先確認每個來源都還活著。

## 調查、通知與改動系統的權限

**比檢查工具內容更直接的限制，是把正式環境的權限停在讀取**，讓 agent 另有通知管道，是否回滾交給人。這裡的「能建議回滾」與 [[單向門與雙向門-用可逆性決定驗證強度]] 的「已經測過回滾」需要兩份不同證據。

[10:39 起](https://www.youtube.com/watch?v=UexsaUJzmjg&t=639s)談到監看者會接觸外部作者寫的文字。講者描述兩道檢查，先檢視傳入模型的工具結果，再檢視即將發出的動作。回查 [Composio Firewall](https://composio.dev/firewall) 可確認廠商描述了工具層的管控方式，無法從產品頁推得團隊內部的攔截成效。

公開版也不能當成唯一防線（2026-12-24 查閱，未實測）：[官方文件](https://docs.composio.dev/docs/firewall.md)把自訂條件與 prompt injection 偵測都標為 experimental，injection 偵測在工具執行後才掃結果、撤不回已執行的動作，檔案內容也還不檢查；產品頁仍把「依任務脈絡檢查每次呼叫」標為 Coming soon。

## 人的回覆何時變成共用規則

[17:28 的編輯案例](https://www.youtube.com/watch?v=UexsaUJzmjg&t=1048s)補上告警以外的工作。人可以在原討論串糾正這次的稿子，反覆出現的要求再由人判斷是否放進共享 skill。講者只概略確認有人把關，沒有交代正式審核程序。

[21:00 的成本問答](https://www.youtube.com/watch?v=UexsaUJzmjg&t=1260s)講的是研究工作流從約十個 agent 起步，每天多三、四個。近似線性的是數量隨時間增加，未回答每件任務的 token 費用如何成長。

以上為共同創辦人自述，缺少獨立對照。可接著看 [[Luke-Alvoeiro-從-Missions-到-Workstreams-逐步放權]] 如何衡量交付後的代價，以及 [[AI-Engineer-演講精華-從審查到放權]] 的跨場對照。
