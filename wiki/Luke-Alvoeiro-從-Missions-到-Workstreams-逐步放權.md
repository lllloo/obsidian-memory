---
title: Luke Alvoeiro 從 Missions 到 Workstreams 逐步放權
description: 把選題、開 PR 和合併分開授權，對照 Factory 的主線核准規則與合併後要追的回退和補修
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/PEkRWqhBbl4-earning-autonomy-from-missions-workstreams
published: 2026-12-12
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - automation
  - evaluation
---

# Luke Alvoeiro 從 Missions 到 Workstreams 逐步放權

Factory 的 Droid 可以寫完一個 PR，工作仍可能全程由人決定。要知道交出了多少自主權，得分開問誰發現問題、誰定義要做什麼、誰能讓改動進主線。

來源為 Luke Alvoeiro 的 [[AI-Engineer-Alvoeiro-Earning-Autonomy-From-Missions-to-Workstreams]]。以下區分 Factory 內部實例、演講中的分級設計與[公開的 Workstreams 說明](https://docs.factory.com/workstreams/overview)。

## 一次批准整份計畫的代價

[2:06 起](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=126s)，Missions 在開工前談妥目標和計畫，適合有清楚完成條件的搬遷。當每個里程碑都做對抗審查，且發現的每件事都轉成新工作，講者舉例一份約 60 項功能的計畫增加到 200 多項。Missions 的 orchestrator、worker、validator 分工與寫碼前的 validation contract，見 [[Tereza-Tizkova-軟體工廠的三個原則與獨立驗證]]；他自己較早一場談三種角色、改碼串行與結構化交接，見 [[Luke-Alvoeiro-Missions-的三種角色與串行執行]]。需要重新決定的是「這件事值不值得現在做」，加強執行能力解決不了範圍膨脹。2026-12-24 查到的現況：Missions 已標為棄用中，新的搬遷改開 workstream 並選 Migration 範本（[官方文件](https://docs.factory.com/workstreams/overview)，沒有寫停用日期）。

[7:15 起](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=435s)，Workstream 維護一個持續目標。範例每半小時從兩個 Slack 頻道收通報，對照 Linear 和 Sentry，先把同一件事合併並提出規格。獨立沙箱隔開各自的工作副本，[共享資料夾](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=618s)則有兩種用途。一種留給下一次任務看先前的審查經驗，另一種讓平行調查者各寫一份結果，供協調者比對。

## 三次停下來，分別在判斷什麼

| [9:29 的停點](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=569s) | 人要做的決定 | 可觀察的反例（本頁推導） |
|---|---|---|
| 規格 | 這是值得做的工作嗎 | 同一個事故被重複開單，或把一次例外當成普遍需求 |
| PR | 這個實作符合規格嗎 | 修了主流程，卻改壞舊客戶依賴的行為 |
| 合併 | 可以承擔現在發布的風險嗎 | 測試過關，但缺乏可行的資料復原方式 |

講者描述 L1 在三處都等人，L3 仍要人核准合併，L4 預設自動合併符合條件的改動。**規格連續寫對，頂多支持先減少規格審查。** [公開文件](https://docs.factory.com/workstreams/overview)確認協調者、工作 agent 與組織政策上限等機制，演講的分級和內部流程不能直接當成每個帳戶的預設設定。

產品裡的停點有硬性與軟性之分。[設定文件](https://docs.factory.com/workstreams/settings#what-factory-enforces)寫明，自主權等級、組織上限與 permission rule 由系統強制；agent 等人核准計畫或合併，只是因為指示叫它等，模型可能做錯。真要擋住未經審查的合併，得在版本控制端開 branch protection。以 agent profile 執行的 workstream 從 High 自主權起跑（仍受組織上限限制），放權前要先確認這一項（官方文件一手、未實測）。

[11:34](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=694s)描述的風險評審會拿到候選分支與精確 diff，能建置和測試它，核准政策則從主線讀取。這樣即使同一份 PR 想改核准規則，也無法靠那次修改批准自己。講者說 code review、安全審查、預覽環境 QA 與討論串處理完才交由評審判斷。這是團隊自述，沒有獨立稽核。

## 四組很容易混用的數字

- **模型與工具呼叫。** [5:09 投影片](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=309s)搬移並驗證 150 張 Linear 工單，兩邊都是 300 次工具呼叫。改由小程式批次執行並只回傳必要結果，模型請求從 30 次降到 2 次，讀取量從約一百萬降到 61,000 tokens。口述約六萬是同一例的取整，不能推廣成所有工作都能省同樣比例。
- **寫出 PR。** [13:31](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=811s)講者說十月某週約 800 個 PR 進開發分支，Droid 寫了 99%，審查全部。這裡計的是作者和審查者。
- **發起工作。** [14:02](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=842s)口述當時交付的 PR 有 52% 來自 Workstreams，其中只有部分完全自主。投影片（13:29）把 52% 與「十月某一週約 800 個 PR」放在同一張，但口述說的是「right now」，兩者口徑不一致，仍勿拿兩者相乘估算無人合併量。
- **交付後果。** [12:33](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=753s)以合併後不用回退或補修的比例（regret-free merge rate）比較不同作者。圖是示意，沒給實際比率、追蹤多久或工作難度分布，勿引用成 agent 已優於人。

每週回看哪些審查意見被採納，每天追溯回退、緊急修補和新錯誤。前者改進審查準則，後者才有機會找出放行的漏網案例。[[Karan-Vaidya-讓多個-agent-協作值班]] 提供部署後通知負責人的具體例子，[[AI-Engineer-演講精華-從審查到放權]] 整理這些紀錄各自能支持哪一步放權。
