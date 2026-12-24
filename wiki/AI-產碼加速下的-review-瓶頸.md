---
title: AI 產碼加速下的 review 瓶頸
description: 「瓶頸從寫碼移到 review」這個共識的認知與觀測互相矛盾，四條主流約束路線的定位、適用條件與各自的證據強度
created: 2026-08-06
updated: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
  - evaluation
---

產碼速度上去之後，業界處方分四條路線。但在選路線之前有個更前面的問題：**「瓶頸已經從寫碼移到 review」這個大家共用的前提，認知與觀測互相矛盾**——選錯瓶頸，所有投資都會落在錯的地方。

> 人讀版為已退場的「AI 產碼的約束」三頁組，以下連結保留 Git 永久快照，本頁對應第 1 頁 [`ai-constraints-1-bottleneck.html`](https://github.com/lllloo/obsidian-memory/blob/4451380c31878fd7aaeeae2efcbb4a55bdb59a08/docs/architecture/ai-constraints-1-bottleneck.html)（另兩頁由 [[用測試約束-AI-產碼]] 與 [[Uncle-Bob-的不讀碼約束閘門]] 承接）。該組是 2026-08-09 的快照，本頁維持完整密度與後續更新。

## 現況數字

| 數據 | 來源 | 強度 |
|---|---|---|
| 90% 技術人員用 AI；>80% 自認生產力提升；**30% 對 AI 產的碼幾乎不信任** | [DORA 2025 State of AI-assisted Software Development](https://dora.dev/research/2025/dora-report/) | **high**：大樣本一手問卷 |
| AI 採用同時關聯到 delivery throughput ↑ **與** delivery instability ↑（更多 change failure、rework、更長修復時間） | 同上 | **high**：相關性，非因果 |
| 高 AI 採用團隊 merge PR **+98%**，review 時間 **+91%**，PR 平均大小 **+154%**。**已被取代（2026-12-24）**：這是 2025 年版；同廠商 2026 年 4 月報告的 review 時間為平均 +199.6%、中位數 +441.5%（[摘要](https://www.faros.ai/blog/ai-acceleration-whiplash-takeaways)），9 月報告的 PR 平均大小為 +71.8%（[摘要](https://www.faros.ai/blog/ai-speed-trap-takeaways)）。三份的比較基準不同，不能連成趨勢線 | [Faros AI](https://www.faros.ai/blog/ai-software-engineering)，10,000 名開發者；2026 年兩份為 22,000 名開發者、4,000 個團隊 | **medium**：廠商研究、樣本大、方法未同儕審查；相關非因果，9 月那份只讀到官方摘要 |
| 導入 coding agent 後 merged PR **+39%** | Cursor 與 U Chicago 經濟學家合作 | **low-medium**：廠商自家研究，利益方向有利於自己 |
| **85%** 同意「瓶頸已從寫碼移到 review」 | GitLab 2026 AI Accountability Report | **low**：主觀認知調查，非行為觀測 |
| **>90%** 團隊仍批次部署：半數批次含 2–10 個變更、1/4 含 11–50 個 | Octopus Deploy 進行中的原始研究 | **low-medium**：單一廠商、研究未完成 |
| OSS 專案導入 Copilot 後，生產力提升主要來自**經驗較淺**的貢獻者；負擔落在核心開發者身上——**多 review 6.5% 的碼，自己的原創產出掉 19%** | [arXiv 2510.10165](https://arxiv.org/abs/2510.10165) | **medium-high**：OSS 行為數據的計量分析，非自陳；preprint 未同儕審查 |

`updated` 時的數字快照；後續回查請以各來源最新版為準。

## 核心矛盾：認知與觀測對不上

85% 的人**相信**瓶頸在 review，但 >90% 的團隊**觀測到**變更 review 完還在排隊等部署。兩者不可能同時成立：如果 review 之後還有堆積，review 就不是約束點，而**加快 review 只會把壓力更快推給真正的瓶頸**。

Octopus 那方的論點是：code review 看起來像瓶頸，只因為它的佇列是可見的；下游佇列因為「行業一直都這樣」而隱形。原文的說法是「coding wasn't the bottleneck in the first place, and it's not code review now」。

**這個爭議有一個很便宜的自我檢驗**（不需要買工具、不需要問卷）：

> 數一下你的專案裡，**已經通過 review 但還沒部署給使用者**的變更有幾個。答案是 0 或 1，那你的瓶頸真的在 review；超過 1，瓶頸在下游。

**獨立印證**：2026-02 Thoughtworks 在 Deer Valley 主辦的 Future of Software Engineering 閉門工作坊（Agile Manifesto 25 週年，Martin Fowler 主辦，約 40 位資深實踐者到場（與會者 Annie Vella [一手記述](https://annievella.com/posts/finding-comfort-in-the-uncertainty/)：「About 40 of us … gathered in Deer Valley, Utah」；Martin Fowler 原版 bliki 稱約 50 位**受邀**、martinfowler.com 現行版已刪該句；Thoughtworks 報告本身未給人數；2026-10-13 核對，與會者部落格一手、報告全文確認），Chatham House Rule，[一手報告 PDF](https://www.thoughtworks.com/content/dam/thoughtworks/documents/report/tw_future%20_of_software_development_retreat_%20key_takeaways.pdf) 公開）得出同方向但更廣的結論：

> 「It is the same speed with more frustration, because the bottleneck has shifted from engineering capacity to everything else.」

該報告點名的「everything else」包含跨團隊依賴、架構審查與專案決策，並提出兩個延伸判斷：**code review 正在被拆解**（unbundled）成依風險分級的不同處理路徑（risk tiering），以及 **decision fatigue 才是新瓶頸**——當 agent 產出快過決策者能審核批准的速度，約束就從產能移到決策容量，原本作為協調節點的中階管理者變成核准瓶頸。

⚠️ 強度限制：批次那份仍是單一廠商進行中的研究；Thoughtworks 這份則是**閉門群體共識、非量測**（且 Chatham House Rule 下無具名歸屬）。兩者利益方向不同、獨立得出同結論，合起來足以支持「別預設瓶頸在 review」，但**仍不足以推翻 DORA 的 instability 觀測**（後者是獨立的、更大的樣本）。三者其實可以並存——AI 確實對 review 造成壓力（Faros 2025 年版的 +91% 是實測，2026 年版見上表），但壓力大不等於它是**約束點**。務實的讀法是：**先跑上面那個檢驗，再決定投哪條路線**。

**壓力不只表現為 review 變慢，也表現為跳過 review。** Faros 2026 年 4 月報告中，沒有任何審查就合併的 PR 增加 31.3%（[摘要](https://www.faros.ai/blog/ai-acceleration-whiplash-takeaways)）；9 月報告裡這個增幅是 76.3%，QA 時間則增加 300.6%，是該資料集主要流程指標中惡化最多的（[摘要](https://www.faros.ai/blog/ai-speed-trap-takeaways)）。因此除了加快 review，還要先訂出哪些風險等級的變更必審，並把 QA 的佇列一起納入觀察（medium：單一廠商遙測、相關非因果）。

**反方調查：直接問團隊「最大瓶頸在哪」時，review 排第一，部署排在很後面。** [LeadDev 2026 調查](https://leaddev.com/wp-content/uploads/2026/11/FINALL-AI-Code-Review-Report-2026.pdf)（377 人，2026-09-29 至 10-17）是 code review 45%、需求不清 19%、QA 與測試 17%、CI 7%、部署 4%；[CircleCI 2026 Q4 報告](https://circleci.com/blog/five-takeaways-2026-q4-pulse/)的調查是等 review 或核准 25%、CI／測試緩慢或失敗 21%、部署 7%。兩者都是自陳認知，前者附有 CodeRabbit 的署名前言，後者是 CI 廠商、摘要未標調查人數（low-medium），也沒有像 Octopus 那樣計算批次大小，所以不足以推翻部署積壓的觀測。LeadDev 另外發現，review 變快的團隊較常把 QA 與測試列為最大瓶頸（26%，整體為 17%），所以上面的檢驗最好分段數：等 review、等 QA／CI、等部署各積了多少。

**積壓也可能是還沒合併的半成品。** 依 CircleCI 平台遙測（Q4 分析超過 2,900 萬個 workflow），2026 年 Q1 到 Q4，main 分支的成功率從 70.8% 升到 79.8%，但中位數團隊的 main 吞吐自 Q2 起持平，每位貢獻者同時進行的 feature branch 中位數則從 7 個增到 11 個（[Q4 報告](https://circleci.com/blog/five-takeaways-2026-q4-pulse/)；medium：大樣本行為遙測，但 workflow 次數不等於上線功能數，也不能直接歸因於 AI）。這種情況該先限制同時進行的工作量，並把自動檢查移到送 PR 之前。

**review 變化不一定是 AI 工具造成的。** [ESEM 2026 一篇有對照組的研究](https://doi.org/10.4230/LIPIcs.ESEM.2026.67)比較 103 個導入 agent 的 repo 與 148 個沒有 agent 活動的 repo：導入後 review 變得更快、更不詳細、更寬鬆，但對照組也有同方向的變化，兩者差異未達統計顯著（medium：只看導入前後各 7 個月，不能外推到企業內部）。前述 Faros 與 CircleCI 的數字沒有這種對照，只能讀成「同時發生」。

## 四條路線

### A. AI code review 工具

CodeRabbit（跨 GitHub/GitLab/Bitbucket/Azure DevOps）、Greptile（全庫 context）、Cursor Bugbot（在 PR 上自動審查，支援 GitHub／GitLab／Bitbucket／Azure DevOps，不必使用 Cursor 編輯器；[官方文件](https://cursor.com/docs/bugbot)）、Qodo、Graphite（stacked diff 起家，2025-12 被 Cursor 收購）、SonarQube／Semgrep（確定性 SAST，非 LLM）。

查 Bugbot 與 Graphite 的資料時要留意名稱與計價：Cursor 已於 [2026-08 併入 SpaceX](https://cursor.com/blog/joining-spacex)，產品現名 Grok Build（[官網](https://cursor.com/)）。Bugbot 從每席每月 40 美元[改為用量計費](https://cursor.com/blog/may-2026-bugbot-changes)，2026-05 公告稱平均每次 review 約 1 到 1.5 美元，估成本要看 PR 數量而非人數（官方一手、未實測）。

**選型的真正判準是 signal-to-noise，不是抓 bug 率。** 二手 benchmark 給的 false positive 率：成熟工具 5–10%、較弱的 15–30%（**low**：部落格彙整，方法未公開）。廠商自家 benchmark 互相矛盾且無法交叉驗證（例如 Greptile 宣稱在 50 個 open-source PR 上比 CodeRabbit 多抓 50%+ bug）——**勿引用任何一家的自評數字**做選型依據。

雜訊問題已有公開資料的實證：[arXiv 2604.03196](https://arxiv.org/abs/2604.03196)（MSR 2026）分析 GitHub 上 agent 產出的 PR，只有 AI 審的合併率 45.20%，只有人審的 68.37%；98 個只經 AI 審、最後未合併就關閉的 PR 中，60.2% 的 PR 有用留言占比只有 0–30%。作者的結論是 AI review 應輔助而非取代人審（medium：觀察研究、相關非因果；有用與否靠關鍵字加人工分類，且只看被關閉的 PR，因此不能換算成上面的 false positive 率）。Faros 的遙測則顯示，大量使用 agent review 的團隊首次 review 較快、change failure rate 較低，但無審查合併仍在增加（[摘要](https://www.faros.ai/blog/ai-speed-trap-takeaways)；同為相關性）。

選型時可以用公開基準的流程自行評測，直接比較候選工具的 precision 與 recall：GitHub 的 [ReviewBench](https://github.blog/ai-and-ml/github-copilot/reviewbench-an-open-benchmark-for-ai-code-review/)（219 個 PR、19 種語言，資料、評分方法與執行工具皆公開，仍是 research preview）與 Martian 的 [Code Review Bench](https://github.com/withmartian/code-review-benchmark)（MIT 授權，固定的 50 個 PR，加上持續抽樣新 PR 的線上版）。排名本身不宜照單全收：ReviewBench 的主辦方 GitHub 有自家的 Copilot code review 在榜上，Martian 也自承固定資料集可能已進入模型訓練資料。

同一方向有一條利益衝突較小的證據：Cognition 在[部分收回自己的反多 agent 立場](https://cognition.com/blog/multi-agents-working)時，把「獨立 context 的 code review agent」列為可行模式，宣稱平均每 PR 抓 2 個 bug、58% 為嚴重問題（**medium**：vendor 自陳，但方向不利於其原本論述）。詳見 [[AI-自主工作流的實證檢驗]] 的多 agent 一節。

### B. 用測試約束

把驗證責任交給機械判準，而非人的注意力。這條路線的失效模式與工具定位另立專頁：[[用測試約束-AI-產碼]]——**它是四條裡唯一有一手效果實證的**，但也是最容易做成「覆蓋率表演」的一條。

### C. 把約束前移

spec-driven development（[OpenSpec](https://github.com/Fission-AI/OpenSpec)、Spec Kit、Kiro、BMAD 等，採用度實據見 [[長跑-Agent-的目標定義與計畫工具]]）＋ 小批次 ＋ 把 AI 回饋給 author 而非 reviewer。

### D. 部署層安全網

feature flag 把 deploy 與 release 解耦、canary 縮小爆炸半徑、error budget 觸發自動 rollback。**如果上面那個「數一下積壓」的檢驗指向下游，這條才是你的路線**，買再多 review bot 都不會有幫助。

## DORA 對 review 流程的四條建議

一手來源、訊號最強的一組（出自 [Balancing AI tensions](https://dora.dev/insights/balancing-ai-tensions/)，基於 1,110 份 Google 工程師開放式回答的主題分析）：

1. **把 AI 回饋移到 author 端**——在寫作階段就攔，比事後丟給 reviewer 有效率得多。
2. **用 context-aware 的 review agent 自動執行組織標準**，人力介入前先過一輪。
3. **小批次**——強迫把大塊 AI 生成拆成可審、可測的單位。
4. **重新質疑非同步 review 本身**：「投資 robust test automation 的 ROI，可能高於優化人工 review。」

第 4 條是這批建議裡最反直覺的，也是 A 與 B 兩條路線的分水嶺：DORA 更傾向 B。原文還補了一句更根本的——傳統 code review 是一道 quality gate，在 AI 時代值得重新想「**這道 gate 的目的本身**，是否有其他技術能承擔它的一部分」。

## 這個問題的機制根源：verification tax

DORA 的質化分析給了一個比「速度變快」更有解釋力的框架：**寫作省下的時間被重新分配到稽核與驗證**。因為模型無法表達自己的不確定性、又會用高信心輸出幻覺，工程師被迫把每次互動都當成可能有詐。受訪工程師的原話：

> 「Reviewing \[another's\] code is so much harder than writing it. AI tools are increasing the rate at which people can churn out code that needs to be reviewed…」

這解釋了為何 throughput 與 instability 會同時上升，也解釋了為何**單純加快 review 不會解決問題**——review 的成本結構是認知性的，不是流程性的。DORA 對此的總結是：AI 是**放大器**，會放大高效組織的優勢，也會放大失能組織的問題；測試實踐薄弱的團隊，AI 只會幫他們更快產生技術債。

## 這場討論在哪裡發生

三類入口，用途不同——**工程解法的密度差很多**：

**業界資深群體的閉門共識**：上述 Thoughtworks Deer Valley 報告。四條「ready for broader industry conversation」的想法是 supervisory engineering middle loop、risk tiering 作為新的核心工程紀律、**TDD 作為最強形式的 prompt engineering**、以及把 developer experience 投資重新框成 agent experience。工程解法密度最高的一份。

**大型公開討論的學術彙整**：[arXiv 2603.27249](https://arxiv.org/abs/2603.27249)（Baltes、Cheong、Treude）對 Reddit 與 Hacker News 上 **15 份文件（12 個 Reddit 討論串與 3 個 HN 搜尋結果頁）、1,154 篇貼文**做質化編碼，建立 15 codes、3 個主題群（Review Friction／Quality Degradation／Forces and Consequences），把現象框成 **tragedy of the commons**——個人的生產力收益把成本外部化給 reviewer、maintainer 與整個社群。最高頻三碼是 structural-drivers（26.2%）、ai-limitations、slop-mitigations。從討論中萃取出的實際反制手段值得直接參考：**PR 行數上限**（有團隊訂 500 LOC，超過不審）、**要求作者自審後才能送 peer review**、**同步 walkthrough**（「can you walk me through it and explain some of your choices?」）、跨團隊雙重 review；問責規範「It's not AI's code, it's my code」被廣泛認同，有組織寫進年度考核。該研究對工具開發者的建議與 [[用測試約束-AI-產碼]] 同向：現有工具重生成、輕驗證，應改為提供不確定性指標、**主動標示對測試檔的改動**與 provenance。codebook、corpus 與標註資料皆公開。

**公開討論本身**：HN 的大型串（數百則留言等級）主軸幾乎全在抱怨、專業身分認同與社會後果，**工程解法密度低**——用途是確認議題規模，不是找做法。較對口的少數：[Ask HN: Do you have any evidence that agentic coding works?](https://news.ycombinator.com/item?id=46691243)（2026-01，461 分／455 則）、[There is an AI code review bubble](https://news.ycombinator.com/item?id=46766961)（2026-01，351 分／249 則）、[How we exploited CodeRabbit: RCE and write access on 1M repos](https://news.ycombinator.com/item?id=44953032)（2025-08，687 分／227 則，review 工具的供應鏈風險面）。

**具名立場**：Simon Willison 的 [agentic engineering anti-patterns](https://simonwillison.net/guides/agentic-engineering-patterns/anti-patterns/) 第一條是「Inflicting unreviewed code on collaborators —— Don't file pull requests with code you haven't reviewed yourself」；他另造 [vibe engineering](https://simonwillison.net/2025/Oct/7/vibe-engineering/) 一詞與 vibe coding 對立，界線正是**對產出是否保持完全問責**。他在 2026-02-23 於該文補記，勝出的名稱看來是 Agentic Engineering，並為它另開標籤與系列文；概念界線不變，查後續資料時用這個詞。

⚠️ **引用這些討論時的方法約束**：HN／Reddit 的留言樹用一般網頁擷取工具讀取時，容易錯置歸屬、甚至產生原串不存在的回覆。要引用原句，一律走 HN Algolia API（`hn.algolia.com/api/v1/`）取結構化資料，或直接開原串核對，不憑摘要轉述。

## 證據強度總表

| 主張 | 強度 |
|---|---|
| AI 採用關聯 throughput↑ 與 instability↑ | **high**（DORA 大樣本） |
| verification tax 的機制（省下的時間轉去稽核） | **medium-high**（1,110 份質化回答，單一組織） |
| review 壓力確實增加（時間 +91%、PR 大小 +154%） | **medium**（單一廠商、樣本大）。**已被取代（2026-12-24）**：數字改看 Faros 2026 年兩份報告（[4 月](https://www.faros.ai/blog/ai-acceleration-whiplash-takeaways)、[9 月](https://www.faros.ai/blog/ai-speed-trap-takeaways)），方向相同，另多出無審查合併增加與 QA 時間拉長；仍為 medium，沒有對照組，不能歸因於 AI |
| 瓶頸不在 review，而在下游（部署批次／跨團隊依賴／決策容量） | **medium**：兩個利益方向不同的獨立來源同向——Octopus 的批次觀測（廠商、進行中）與 Thoughtworks 的資深群體共識（閉門、非量測）；**且其自我檢驗方法成本近乎零，值得先跑**。[LeadDev](https://leaddev.com/wp-content/uploads/2026/11/FINALL-AI-Code-Review-Report-2026.pdf) 與 [CircleCI](https://circleci.com/blog/five-takeaways-2026-q4-pulse/) 2026 年的調查方向相反（review 居首，部署僅 4% 與 7%），但屬自陳認知 |
| 負擔從產出端轉移到核心開發者（多 review 6.5%、原創產出降 19%） | **medium-high**：OSS 行為數據計量分析、非自陳；preprint |
| AI slop 是 tragedy of the commons（個人收益、社群承擔成本） | **medium**：1,154 篇貼文的質化編碼，資料公開；為詮釋框架而非因果量測 |
| 各家 review 工具的相對抓 bug 率 | **勿引用**：全為廠商自評，互相矛盾且方法不公開。**已被取代（2026-12-24）**：已有資料與方法公開的基準可用來自測（[ReviewBench](https://github.blog/ai-and-ml/github-copilot/reviewbench-an-open-benchmark-for-ai-code-review/)、[Code Review Bench](https://github.com/withmartian/code-review-benchmark)）；廠商自評數字仍勿引用，基準排名也受主辦方利益與 LLM 評分影響 |
| false positive 率 5–10% / 15–30% | **low**：部落格彙整，未見一手方法，不宜當選型預期；AI review 雜訊的實證見 [arXiv 2604.03196](https://arxiv.org/abs/2604.03196)（指標定義不同，不能互換） |

## 關聯

- [[用測試約束-AI-產碼]] — 本頁 B 路線的完整展開：AI 產測試的四種失效模式、mutation testing 與 property-based testing 的定位差異、以及防止 agent 繞過護欄的分層。本頁列出四條路線的地景，該頁是其中唯一有一手效果實證的那條。
- [[視覺回歸測試的落地與陷阱]] — B 路線在**畫面層**的分支：上一條展開的是行為層，而 review 一個 UI 改動時人真正在看的是版面有沒有壞，那正是本頁「verification tax」最貴的一段。該頁記下業界的現況——連專做視覺回歸的廠商都只主張把 flake 隔離、不主張消除，可視為 A 路線工具化承諾的一個對照樣本。
- [[AI-自主工作流的實證檢驗]] — 本頁講「review 該怎麼安排」，該頁講「agent 自己驗自己為何不可信」：ImpossibleBench 測到越強的模型作弊率越高（**已被取代（2026-12-24）**：前沿模型常作弊仍成立，GPT-5 在其 [SWE-bench 改編題](https://arxiv.org/html/2510.20270v1)達 76%，但不是越強越會，[METR](https://metr.org/notes/2026-12-19-five-basic-questions-about-reward-hacking/) 測 14 個模型，解題最多的那個嘗試作弊的比例最低）、Cursor 稽核發現約三分之二的成功不是推導出來的。本頁 DORA 建議第 4 條「投資測試自動化優於優化人工 review」若要成立，必須先解掉該頁記錄的「測試本身可被 agent 篡改」問題。
- [[長跑-Agent-的目標定義與計畫工具]] — 本頁 C 路線（約束前移）的可抄措辭層：EARS 驗收判準、機器可檢的停止條件、reward hacking 三道防線。
- [[不讀碼時該看哪些圖]] — 當人索性不讀 agent 產的碼時，圖能承擔的那部分：把架構邊界從「reviewer 要記得看」外移成 CI 上會 fail 的依賴規則。它與本頁 DORA 建議第 1 條（把 AI 回饋移到 author 端）同構，且明確劃出界線——**圖不替代 review**，它只接手「東西有沒有放對地方」這一段，行為對不對仍歸 B 路線。該頁另以第三方實證（ICSE 2020／ISSTA 2024）否定「掃程式碼自動生架構圖」這條看似省事的捷徑。
- [[平行-agent-產出的合併與-review]] — 多 agent 平行產出時的版本：衝突率、合併順序、best-of-N 挑選上限，以及一份企業研究觀測到的具體機制——PR 量增 3.1 倍、reviewer 只增 1.5 倍，缺口由 AI review 吸收、人工 review 退化成無留言放行。
- [[設計品質的可量化檢測]] — 同構的方法論在設計領域的版本：把「好不好」拆成可機械檢測的訊號，並承認工具只能推到及格線、及格線之後是品味。本頁的 A 路線（LLM review）面對的是同一條界線。
- [[Matt-Pocock-的-PR-瓶頸解法]] — 若本頁的自我檢驗確認瓶頸真在 review，該頁提供一套單一實踐者的流程：自動檢查、AI review、人工只守難以回復的改動；該頁沒有效果量測。

## AI Engineer 2026 相關演講

以下逐場深讀頁引用本頁作為脈絡或對照（2026-11-19 批次 ingest），跨場比較見 [[AI-Engineer-演講精華-AI-工作流程]]：[[Walden-Yan-軟體工廠與給-agent-長期-job]]、[[Simon-Willison-2026-LLM-三個轉折點]]、[[Brandon-Thomas-用-agent-重做並開源桌面應用]]、[[Diogo-Almeida-助理不等於自動化]]、[[Kush-Agrawal-用-agent-佇列補測試]]、[[Dmitry-Buykin-每週小幅修剪取代大重寫]]、[[Stephen-Chin-與-Cassandra-Chin-PR-描述要附證據包]]、[[Brian-Douglas-把糾正存成團隊-review-資料]]、[[Meta-值班團隊-給每個輪替一個-AI-隊友]]、[[Prasanna-Sankar-雲端-agent-的瓶頸一路移到開工]]、[[Chetas-Joshi-Robinhood-資料-PR-混合審查]]。2026-12-17 批次見 [[AI-Engineer-演講精華-AI-測試與驗證實戰]] 與 [[AI-Engineer-演講精華-Harness-與委派實戰]]：[[Laurie-Voss-數據檢視-code-review-瓶頸]]、[[Daksh-Gupta-打造低雜訊-AI-code-review-agent]]、[[Addy-Osmani-與-Manish-Kapur-日合三萬筆變更的驗證管線]]、[[Max-Kanat-Alexander-程式碼品質為何仍關鍵]]、[[Varun-Pant-工程師視角的-Lean4-形式化驗證]]、[[Ross-Cefalu-與-Dex-Horthy-從提示轉向委派]]、[[Alex-Lebedev-用產品遙測驅動-agent-產出功能]]、[[Jason-Liu-執行免費後的企圖心與責任]]。2026-12-18 批次見 [[AI-Engineer-演講精華-合併前的風險與權限]]：[[Itamar-Friedman-用合併風險決定誰來審]] 依風險分流自動核准與人審，[[Ankit-Jain-把審查從讀-diff-移到決策紀錄]] 把人審的對象從 diff 換成意圖、證據與決策紀錄。2026-12-22 批次見 [[AI-Engineer-演講精華-產碼變快後的人與組織]]：[[Justin-Reock-四百家組織的-AI-交付數據]] 以廠商平台資料估計產碼只佔價值流 14% 到 16%（講者估計、未說明算法），[[Laurie-Voss-agent-寫碼後工程師剩下的工作]] 則仍說現在卡在 code review。
