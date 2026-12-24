---
title: Luke Alvoeiro Missions 的三種角色與串行執行
description: Factory 的長時多 agent 架構：寫碼前先定驗證契約、worker 逐一實作、兩種 validator 獨立檢查，改碼串行、只平行唯讀工作
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/ow1we5PzK-o-production-multi-agent-architecture
published: 2026-05-06
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - agent-framework
---

# Luke Alvoeiro Missions 的三種角色與串行執行

多開幾個 agent 同時寫，交付會不會比較快？負責 Factory 核心 agent harness 的 Luke Alvoeiro 在 [[AI-Engineer-Alvoeiro-Multi-Agent-Architecture-That-Actually-Ships]]（AI Engineer Europe 2026，場次在 4 月、影片 5 月上架，約 18 分鐘）的答案是多半不會。Factory 的 Missions 讓功能一個一個做，同一時間只有一個 worker 或 validator 在跑，靠這個結構把單次任務拉長到以天計。

## 出發點：人的注意力

他的問題設定（[1:17](https://www.youtube.com/watch?v=ow1we5PzK-o&t=77s)）：工程師手上可能有五十個待辦功能，一天只能推進幾個，因為每個任務都要人盯、每個 commit 都要人審。模型夠聰明，缺的是監督的頻寬。所以要讓人決定做什麼，系統決定怎麼做。

他把多 agent 的互動方式分成五種：

| 模式 | 內容 | 他提的代價 |
|---|---|---|
| Delegation | 一個 agent 把工作派給另一個 | |
| Creator-verifier | 實作與檢查分開 | |
| Direct communication | agent 之間直接對話，沒有協調者 | 沒有單一事實來源，狀態會碎掉 |
| Negotiation | 協調共用資源 | |
| Broadcast | 一對多發送共用的資訊或限制 | |

閱讀頁列出 Missions 組合了 delegation、creator-verifier、negotiation、broadcast 四種，direct communication 不在其中。

## 三種角色

[4:27 起](https://www.youtube.com/watch?v=ow1we5PzK-o&t=267s)，一個 mission 是由共用狀態與結構化交接串起來的一組 agent：

- **Orchestrator**：和使用者釐清需求、問策略性問題，產出計畫，內含功能、里程碑與 validation contract。
- **Worker**：每個功能一個，用乾淨的 context 讀規格、改程式、經 git commit。下一個 worker 從可運作的程式庫開始，不繼承前一個的對話。
- **Validator**：和寫實作的 agent 分開，事前沒看過那份程式碼。

使用者的操作是在 Droid 裡下 `/missions`、描述目標、和 orchestrator 談範圍、核准計畫，然後去做別的事。**已被取代（2026-12-24）**：Factory 已把 Missions 標為棄用中，由 Workstreams 取代，新的大型專案要直接開 workstream；進行中的 mission 可用 [Continue as workstream](https://docs.factory.com/workstreams/quickstart#continue-a-mission-as-a-workstream) 轉過去。`/missions` 仍列在文件裡，沒有寫停用日期（[官方文件](https://docs.factory.com/missions/overview)；一手、未實測）。本場的角色分工與驗證契約宜當架構參考讀。

## 驗證契約先於程式碼

他對事後補測試的評語（[6:23](https://www.youtube.com/watch?v=ow1we5PzK-o&t=383s)）："Tests written after implementation don't catch bugs. They confirm decisions." 所以 validation contract 在規劃階段、任何程式碼之前寫好，獨立於實作定義什麼算正確。複雜專案可能有幾百條 assertion，每個功能至少對應一條，全部功能合起來要覆蓋整份契約。

每個里程碑結束時跑兩種 validator：

| Validator | 做什麼 |
|---|---|
| Scrutiny | 跑測試、型別檢查、lint，並對完成的功能派專門的 code review agent |
| User testing | 把應用程式跑起來，實際填表單、點按鈕、看頁面 |

第二種慢很多。他說 mission 的 wall-clock 時間大部分花在這裡等真實執行，而不是花在產生 token（[7:38](https://www.youtube.com/watch?v=ow1we5PzK-o&t=458s)）。

驗證沒過時靠的是**結構化交接**。每個 worker 做完要寫下：完成了什麼、沒完成什麼、跑過的指令與 exit code、發現的問題、有沒有照 orchestrator 定的程序走。里程碑邊界用這些報告界定補修功能，再回到原計畫。底下有一層很薄的確定性程式負責記帳、跑驗證，並在交接報告裡的問題沒解決時擋住進度。

## 為什麼串行

[8:43 起](https://www.youtube.com/watch?v=ow1we5PzK-o&t=523s) 他列出 Factory 在軟體開發上平行跑 agent 遇到的事：互相覆蓋修改、重複做同一件事、做出不一致的架構決定；協調成本吃掉速度，衝突還多燒 token。Missions 的做法是改程式碼的工作串行，只在單一功能或驗證步驟內部平行唯讀的工作，例如搜尋程式庫、查 API、獨立的 code review。他的說法是紙面上比較慢，錯誤率大幅下降，任務跑很多天時正確性會累積（[10:15](https://www.youtube.com/watch?v=ow1we5PzK-o&t=615s)）。

長時間執行用聊天介面看不出狀況，所以另做了 Mission Control：專案完成多少、預算燒掉多少、目前哪個 worker 在跑，以及每份交接摘要裡的發現與轉向。

## 每個角色配不同模型

規劃要仔細推理，實作要寫碼流暢，驗證要精確遵守指示；他說沒有單一模型或供應商三項都最好（[11:42](https://www.youtube.com/watch?v=ow1we5PzK-o&t=702s)）。驗證換另一家供應商的模型，可以降低共用訓練資料帶來的同向偏差。反過來，契約與里程碑檢查可以補模型能力的不足，他說用 open-weight 模型也跑得起來。

為了不被模型進步淘汰，編排邏輯幾乎都放在 prompt 與 skill，不寫成 hard-coded 狀態機。功能怎麼拆、失敗怎麼處理寫在大約 700 行文字裡，他說改其中四句就能明顯改變執行策略（[15:04](https://www.youtube.com/watch?v=ow1we5PzK-o&t=904s)）。

## 一個 mission 的帳

示例是一個 Slack clone（[12:45 起](https://www.youtube.com/watch?v=ow1we5PzK-o&t=765s)）：

| 項目 | 投影片 | 口述 |
|---|---|---|
| 總時長 | 16.5 小時 | |
| 實作占比 | 時間的 60.5% | 時間與 token 都約 60% |
| 測試占程式碼行數 | 52.5% | 約 50% |
| 測試覆蓋率 | 89.25%（statement coverage） | 約 90% |

他特別指出驗證從來沒有一次就過，每個里程碑後都長出補修功能。長任務的成本靠大量使用 prompt caching 抵銷。[[Tereza-Tizkova-軟體工廠的三個原則與獨立驗證]] 那場投影片上的 16.5 小時 Mission 應是同一個，雖然那場口述說是客戶的 Mission：Factory 的[架構文](https://factory.com/news/missions-architecture)列出這個 Slack clone 的規劃、實作、驗證時數為 0.38／9.98／6.14 小時，與那張投影片完全相同。兩場的數字不能當成兩個獨立案例。

## 強度與限制

- 講者是 Factory 員工，介紹的是自家產品，結尾直接教聽眾怎麼開始用。
- Slack clone 的數字是單一示例的儀表板，閱讀頁註明不代表每個 mission 的結果；沒有和單一 agent 或平行架構的對照實驗。
- 「平行比較差」是 Factory 自述的內部經驗，沒有公開數據；他也把更高的平行度與跨 mission 編排列為未解問題。2026-12-24 查到的現況：後繼的 Workstreams 把目標分區，[每區一個 agent 平行工作](https://docs.factory.com/workstreams/overview)；協調者跑在雲端環境時，預設每個 agent [各有一台電腦](https://docs.factory.com/workstreams/machines)。所以串行是 Missions 的設計，不是 Factory 現在的通則；官方沒有公布兩種做法的對照數據，也不能說串行已被推翻。
- 標題的「解決難 15 倍的問題」只出現在投影片標題，演講沒有說明怎麼量，勿引用。
- 最長的 mission 跑了 16 天是自述；「相信可以跑 30 天」是預期，勿當成已觀察到的結果。
- 五人團隊從 10 條工作線提高到 30 條，他的用詞是 maybe，屬示意數字，勿引用。

## 相關頁面

同一位講者後來的 [[Luke-Alvoeiro-從-Missions-到-Workstreams-逐步放權]] 是本場的後續：那場指出每個里程碑都做對抗審查、每個發現都轉成新工作時，計畫的功能數會膨脹，並把選題、開 PR、合併分開授權。本場「驗證從不一次過、補修功能不斷長出來」正是那個膨脹的起點。

- [[Context-優先與多-agent-的適用邊界]]：整理多 agent 的效益與寫入衝突的代價；本場「改碼串行、唯讀平行」是同一條界線的一個產品實作。
- [[Girish-Konda-把-sub-agent-當分散式系統]]：從失效模型看 agent 之間的交接，可對照本場交接報告要記的欄位。
- 跨場對照見 [[AI-Engineer-演講精華-harness-engineering-與長時-agent]]。
