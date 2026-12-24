---
title: Clare Liguori Amazon frontier 團隊的五個習慣
description: AWS 的 Clare Liguori 以 Bedrock Mantle、Prime Video 衝刺與 50 個團隊試點說明差距來自工作方式，瓶頸移到決策
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/pqlWNihgdjI-from-ai-assisted-ai-native-building-frontier
published: 2026-08-29
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - automation
---

# Clare Liguori Amazon frontier 團隊的五個習慣

同樣拿到 coding agent，為什麼有的團隊快好幾倍、有的差不多？AWS 的 Senior Principal Engineer Clare Liguori（主要做 Kiro）在 AI Engineer World's Fair 2026（2026-06-29 至 2026-07-02，影片 8 月上架）用 Amazon 內部三個案例回答：差別在有沒有刻意改掉工作方式。[[AI-Engineer-Liguori-From-AI-Assisted-to-AI-Native]] 是官方閱讀頁與逐字稿。

她自己的體感是起點（[1:11](https://www.youtube.com/watch?v=pqlWNihgdjI&t=71s)）：行內補全、問答、vibe coding 這三個階段，她只覺得快了 10–20%。Amazon 內部把下一階段叫 **frontier development**，用三個行為定義：手寫的程式碼只占 1–2%、agent 一次跑到數小時不用人介入、多個 agent 平行消化 backlog。

## 三個案例，條件一個比一個普通

| 案例 | 條件 | 結果 | 量的是什麼 |
|---|---|---|---|
| Bedrock Mantle（[2:22](https://www.youtube.com/watch?v=pqlWNihgdjI&t=142s)） | 6 人，含兩位 distinguished engineer；從零蓋新的推論資料面 | 原估 30 人做 18 個月，實際 76 天；講者說最高 20 倍 | commit（投影片：每週 2 個升到 40 個；AWS 文章註明是每位開發者） |
| Prime Video 衝刺（[4:05](https://www.youtube.com/watch?v=pqlWNihgdjI&t=245s)） | 6 位工程師、10 天；沒有 on-call、會議很少；資深工程師事先花三週拆好任務與需求 | 專案交付預估從 90 週改成 24 週；投影片寫 556 個 commit，基準 96 個 | 修訂後的預估與 commit |
| Amazon Stores 試點（[5:48](https://www.youtube.com/watch?v=pqlWNihgdjI&t=348s)） | 50 個一般團隊，資歷分佈正常，做既有系統，觀察大半年 | 一半團隊不到 3 倍；另一半中位數 4.5 倍，部分超過 10 倍 | 部署到 production 的速度 |

Mantle 的故事在公司內傳得很快，但團隊太強，別人學不來；Prime Video 的衝刺換了一組人，條件卻是保護出來的。Stores 的試點才是日常狀態。90% 的試點團隊用 Kiro 加其他內部工具，講者的結論是差別不在工具：拿到大幅增益的團隊刻意改了工作方式，其他團隊只是把工具撒在原本的流程上（[7:19](https://www.youtube.com/watch?v=pqlWNihgdjI&t=439s)）。

## 五個習慣

訪談試點團隊、Mantle 與 Prime Video 後歸納出來的（[7:49](https://www.youtube.com/watch?v=pqlWNihgdjI&t=469s)）：

| 習慣 | 做法 |
|---|---|
| 投資 agent context（[8:26](https://www.youtube.com/watch?v=pqlWNihgdjI&t=506s)） | agent 每次做錯或做法不合意，就問 skills 或 steering 檔缺了什麼。新模型出來後反過來問：這條還需要嗎，還是只在佔 context？她舉的例子是前一年年中的 Sonnet 3.7 需要很多 do not，到 Opus 4.5 已不太需要 |
| 先慢再快（[9:39](https://www.youtube.com/watch?v=pqlWNihgdjI&t=579s)） | 幾乎每個受訪團隊都回報生產力先掉。要做的工：補 context、改善工具的錯誤訊息、加新工具與 MCP server、重整程式庫讓 agent 好找。有團隊從 Python、JavaScript 換到 TypeScript 或 Rust 以取得編譯器回饋，她說這不是必要 |
| 餵工作，不當保母（[11:09](https://www.youtube.com/watch?v=pqlWNihgdjI&t=669s)） | 任務和自我驗證的條件一次給齊：能跑、能編譯、測試通過、覆蓋率高（投影片示例是新程式碼 90% 覆蓋率），再把這些寫進 steering 檔。來回對話時人每 30 秒到一分鐘就要回來看一次，沒辦法平行 |
| 把意圖講明（[12:33](https://www.youtube.com/watch?v=pqlWNihgdjI&t=753s)） | 模糊又複雜的功能先和 agent 來回改規格文件；在文件上改意圖，比改散在整個程式庫的程式碼容易。Kiro 可以先生成規格初稿 |
| 測試左移（[13:53](https://www.youtube.com/watch?v=pqlWNihgdjI&t=833s)） | linter 加單元、整合、效能、安全測試，讓 agent 有訊號可以自己修。原本連線上服務的整合測試，改成完全跑在本機、回應固定的 mock 服務，回饋快，同一段時間能多跑幾輪 |

閱讀頁對最後一條補了限制：mock 只加快本機迴圈，不能證明線上整合的所有性質。

「不當保母」也不等於不審就上線。Amazon Stores 的主管 Steve Tarcza 2026-04 [受訪](https://www.theregister.com/2026/04/29/aws_keynote_hypes_ai_magic/)時說，沒有人看過並驗證的東西不出貨，AI 每個會改變狀態的步驟都要人核准（媒體專訪引述，代表他的團隊，不一定是所有試點團隊的做法）。

## 還沒解決的事

- **過勞**（[15:48](https://www.youtube.com/watch?v=pqlWNihgdjI&t=948s)）：工程師熬夜調 prompt，想讓 agent 跑一整夜；平行跑多個 agent 要不停切換終端機分頁；審 AI 的產出對資淺工程師特別吃力，因為還沒有審別人程式碼的經驗。
- **組織要允許變慢**（[16:44](https://www.youtube.com/watch?v=pqlWNihgdjI&t=1004s)）：她承認自己和其他主管都問過「工具這麼強為什麼沒變快」。團隊需要大約兩個月整理程式庫、找出自己的做法。
- **不要一次推太廣**：先有 pathfinder、衝刺與試點才有可學的東西。講者說 2026 年對 Amazon 的課題是從 50 個團隊擴到下一批 2,000 個，這是目標，演講時還不是結果。2026-12-24 查不到達成與否的公開結果；[二手報導](https://www.businessinsider.jp/article/2612-amazon-ai-development-habits-4x-speed/)轉述 2026-11-30 的 re:Invent keynote，說改變習慣的 Stores 團隊幾乎都先變慢，花 1–2 個月或更久調整，之後 release 頻率中位數約 4 倍，比 2025 年快 10 倍以上的有數十個。這和 4.5 倍是不是同一批團隊沒有說明，不能當成退步。
- **決策變成瓶頸**（[18:47](https://www.youtube.com/watch?v=pqlWNihgdjI&t=1127s)）：原本要 9 到 12 個月的產品，現在程式碼 1 到 2 個月寫完；決定要不要做花兩個月、核准上線再花兩個月，這兩段就成了最長的部分。她的建議是加快決策，尤其是容易收回的那種。

## 強度與限制

- **利益關係**：講者在 AWS 做 Kiro，三個案例都用 Kiro。「差別不在工具」這個結論仍出自工具的製作方。
- **數據性質**：全是 Amazon 內部自述，演講沒有公開方法。[AWS 部落格文章](https://aws.amazon.com/blogs/machine-learning/how-frontier-teams-are-reinventing-ai-native-development/)（2026-06）補了定義：Mantle 量的是每位開發者每週的 commit 數，Stores 量的是每個 sprint 部署的功能數、對照歷史基準；Mantle 的原估工期寫 12–18 個月，演講只講上限。文章仍沒有給缺陷率、重工或各團隊的數字分佈。三個案例量的東西不同（commit、修訂後的預估、部署速度），不能互相換算。Prime Video 的 24 週是預估，不是已完成的交付。
- **試點是觀察，不是實驗**：50 個團隊事後分成兩半比較，無法分離個別習慣的效果，也不能當成其他團隊的預期值。上述 AWS 文章則稱它為實驗，說團隊對半分成沿用舊流程與改造流程兩組，但沒交代是事先指派還是事後歸類。
- **勿引用為一般預期**：「中位數 4.5 倍」只屬於表現較好的那一半團隊；「最高 20 倍」是 Mantle 以 commit 計的單一案例。
- **當時狀態**：提到的模型與 Kiro 的功能是 2026 年年中的說法，以官方文件為準。

跨場對照見 [[AI-Engineer-演講精華-生產力數據與工程師角色]]。[[Scott-Tolinski-AI-寫碼為何更有產出卻更累]] 的問卷是過勞這一段在開發者自述端的材料。[[Justin-Reock-四百家組織的-AI-交付數據]] 的跨公司資料量的是 PR throughput，2024 年 11 月到 2026 年 2 月的中位數增幅不到一成，和這裡的倍數差很遠；DX 之後公布的 [2026 Q3 數字](https://getdx.com/news/new-dx-data-finds-94-of-ai-token-usage-is-re-reading-existing-context/)高出許多，四季內中位數增 75.5%（廠商自家客戶資料）。這幾份資料的指標與樣本都不同，不能直接比。「容易收回的決策要快」可接 [[單向門與雙向門-用可逆性決定驗證強度]]，那頁整理了這個判準的出處。
