---
title: Tereza Tizkova 軟體工廠的三個原則與獨立驗證
description: Factory 把軟體工廠拆成不綁模型、可自主、持續改進三個原則，對應模型路由、寫碼前先訂的驗證契約與工具說明延後載入
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/vGCJ7diEtrw-what-it-actually-takes-build-software-factory
published: 2026-09-27
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - agent-framework
  - context-engineering
---

# Tereza Tizkova 軟體工廠的三個原則與獨立驗證

幾千個 coding agent 加在一起還不算軟體工廠。Factory 的 Tereza Tížková 在 [[AI-Engineer-Tizkova-What-It-Takes-to-Build-a-Software-Factory]] 的定義是自主跑完整個開發週期：收使用者回饋與 log、排優先序、編排實作、驗證、在正式環境測試，再把學到的帶進下一輪（[0:36 起](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=36s)）。寫程式是其中相對容易的一段，難的是排序、協調與驗證。這場在 2026 年年中的 World's Fair 發表，影片 9 月底才上架，提到的產品功能以 Factory 官方文件為準。

她把蓋工廠比作帶一個團隊，用三個原則組織全場：

| 原則 | 意思 | 對應的 Factory 做法 |
|---|---|---|
| Agnostic | 不綁特定模型，也不要求組織改掉現有工具 | 接 Slack、GitHub，沿用既有訂閱；自動模型路由 |
| Autonomous | 給 agent 權限與治理，讓它長時間自己跑 | Missions（淘汰中）：orchestrator、worker、validator |
| Always improving | 像帶新人一樣給它文件、結構與可累積的知識 | 延後載入工具說明、agent readiness 檢查、plugins |

## 路由：挑預測做得完的最便宜模型

[5:07 起](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=307s)，她先引 Coinbase 執行長分享的圖：token 用量繼續成長，花費卻下降。她歸納的做法是不再把最貴的模型當每個人的預設、快取重複的 context、大額用量要看成果而不是直接設上限、在模型之間路由。

Factory 的路由流程（[7:46 起](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=466s)）：分類器看 prompt 結構、程式庫、任務難度與用到的工具，估出難度；定一個能力門檻；選門檻以上最便宜的模型。投影片的例子是一個 JWT 重構，三個模型都過了 0.70 的門檻，路由器選了 0.81 分的 Kimi K2.6，因為它最便宜。模型做不下去或供應商故障時可以中途換。

| 數字 | 出處 |
|---|---|
| session 成本降 20%（Terminal-Bench 2）與 25%（Legacy-Bench），通過率分別維持 Claude Opus 4.7 的 99% 與 96% | 投影片圖說 |
| 「可以省例如 25%，可能更多」，她說這個 benchmark 偏保守 | 口述 |

難處在分錯：便宜的首選若常常要換模型或重做，反而更貴。她說就算中途升級到更強的模型，整體「大概」還是比較快；閱讀頁註明這是可能性，不是量測結果。快取折扣是否回饋給使用者，她定位成定價決定，不是技術問題。

## 迴圈要有驗得了的完成條件

[10:07 起](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=607s)。迴圈本身不新，難的是定義「做完」。完成條件寫錯，agent 會去滿足測試而沒完成真正要的事，她直接叫它 cheating。

Factory Missions 的分工（[12:03 起](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=723s)）：

- **Orchestrator** 決定要做什麼，並在任何程式碼寫出來之前寫好 validation contract。
- **Worker 依序接力**，不是平行的一群。每個 worker 做完一段交給下一個，下一個帶著乾淨的 context 接手；每個 worker 底下可以有平行的 subagent 做查資料、建檔這類小事。
- **Validator 審的是別人寫的程式**，分兩種：scrutiny validator 跑 lint、型別與測試；user-testing validator 在自己的虛擬電腦裡實際點過應用，不管程式是怎麼寫出來的。

以上是演講當時的產品；Missions 正在淘汰，由 [Workstreams](https://docs.factory.com/workstreams/overview) 接手，改由多個 agent 平行做，不再依序接力（官方文件，2026-12-24 查）。

她舉的例子是一位工程師做程式庫遷移：別的產品交出看起來完成、實際上不能互動的假成品，要靠 agent 真的去點才看得出來。

Factory 後來做了[對照實驗](https://factory.com/news/what-it-takes-for-coding-agents-to-complete-large-software-tasks)：24 個挑選過的 ProgramBench 難題，先訂驗收標準、由別人驗收，三個模型的隱藏測試中位分數都高於單一 agent 自評完工（56.7→89.3、45.1→75.4、48.6→66.2）。代價是 gdal 一題用了 14 倍額度、13 倍時間（廠商自測，每格只跑一次）。

投影片上一個 16.5 小時的 Mission（她口述是客戶的，但三段時數與 Factory [架構文](https://factory.com/news/missions-architecture)的 Slack clone 案例完全相同，應是同一個）：orchestrator 花 0.38 小時定驗證契約，worker 花 9.98 小時實作，validator 花 6.14 小時找缺口並送回重做。口述是「16 小時、驗證占到 40%」；用投影片的數字算是約 37%（本頁換算）。

## 工具說明等用到再載入

[15:39 起](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=939s)。企業常接 Figma、Notion、Gmail、Drive、Slack 等大量工具，全部的 schema 與說明一起進 context 會擠爆視窗、逼出壓縮，名字相近的工具也容易選錯。投影片的數字是典型企業環境約有 47,000 token 的 MCP 工具 schema，卻只有 5.4% 的 session 真的呼叫過 MCP 工具。

Factory 的 deferred context engine 一開始只給短清單與短說明，要用時才載入完整規格；沒有東西被刪掉，只是先不放進 context。成效三個來源都要看：

- 投影片：五天內有觸發 MCP 的 session，藏起 100 個以上工具時，工具 context 平均減少 50.8%；只藏 1 到 5 個時反而增加 2.1%。
- 口述：工具越多省越多，「50% 或更多」。
- [官方文章](https://factory.com/news/deferred-context-engine)：有觸發 MCP 的 session 整體平均只省 15.1% 輸入 token，藏 20 到 50 個工具時約 21%。

## 程式庫沒準備好，導入只會更糟

[17:22 起](https://www.youtube.com/watch?v=vGCJ7diEtrw&t=1042s)。她說導入 AI 的結果接近 power law：不是大成功就是大失敗。Factory 的 agent readiness 是一套程式庫衛生檢查，看開發環境能否重現、測試與 linter 是否到位、結構與慣例有沒有寫下來；投影片列了八個類別，大客戶做完檢查會拿到建議的修正動作。沒寫進文件的團隊習慣則用 plugins 打包成可重用的 skill 與 context。

結尾她主張人往上移一層：決定做什麼，怎麼做交給 agent；開會對齊、同步狀態這類協調工作也可以交出去。閱讀頁註明這是她提議的方向，不是已經發生的就業結果。

## 強度與限制

- **利益關係**：講者是 Factory 員工，三個原則各自對應一個自家功能；她說 Factory 已替 EY、Adobe 這類企業運作，是自述。
- **自家 benchmark**：路由與延後載入的數字都來自 Factory，演講沒有交代工作負載與比較條件。[官方文章](https://factory.com/news/factory-router)說路由是兩套 benchmark 整套跑多次，而且省過頭會掉分：Terminal-Bench 2 成本壓到 Opus 4.7 的 56% 時，通過率只剩它的 81%。閱讀頁把 25% 定位成例子，不是節省保證。Mission 的時數是單一案例，不能證明每個 Mission 都可靠完成。
- **引用的外部數字（勿引用）**：以下都只出現在投影片圖說，講者口頭只提到其中一張來自 Stanford；閱讀頁明說這場沒有建立 power law 的量測分布。
  - 46 個團隊中採用度前四分之一的淨生產力增益 108.5%、後四分之一 3.2%（未回查原始來源）。
  - 無結構的 repo 在三項品質指標上的惡化是有結構 repo 的 3.3、3.4、16.1 倍（未回查原始來源）。
  - a16z 對 515 家新創的研究稱圍繞 AI 重組的公司營收是 2 倍。**已被取代（2026-12-24）**：這項可改引[原始論文](https://doi.org/10.2139/ssrn.6513481)，作者來自 INSEAD 與哈佛，不是 a16z（依樣本數與結果比對；隨機實驗、工作論文，只讀到摘要）。看過別家重組案例的新創，營收是對照組的 1.9 倍，不能說成重組就會翻倍。
- **預測**：agent 會無人介入連跑一年以上、Missions 已能跑數週，前者是她引述的預測，後者是自述。

Missions 的後續見 [[Luke-Alvoeiro-從-Missions-到-Workstreams-逐步放權]]：那場同樣講 Factory Missions，指出每個里程碑都做對抗審查、且每個發現都轉成新工作時，計畫範圍會膨脹；本場投影片寫的正是 validator 把缺口變成新任務，兩場可以對著看。

路由的量測方法可對照 [[Philip-Kiely-coding-agent-的推論成本]]：Kiely 要求每題重複跑多次並拿擲硬幣路由當基準線，本場沒說明這些條件，官方文章只說跑了多次，沒有隨機路由基準線。跨場對照見 [[AI-Engineer-演講精華-軟體工廠的規則與代價]]。
