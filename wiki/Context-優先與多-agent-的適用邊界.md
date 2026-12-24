---
title: Context 優先與多 agent 的適用邊界
description: 以 Anthropic、Cognition 與 MAST 證據界定多 agent 的效益與代價，建立 context 優先的實務決策判準
created: 2026-07-14
updated: 2026-12-24
verified: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - agent-framework
  - context-engineering
---

# Context 優先與多 agent 的適用邊界

面對「要不要為某任務建/找一個專用 agent、或堆多個 agent」時的決策判準頁。核心命題——

> **能力來自 context 注入（prompt／`CLAUDE.md`／skill／memory），agent 的「數量與編排」是另一個維度的選擇，本身不提供知識。堆 agent 有可量測的實證代價與邊界。**

目前的判準（2026-12-24）：

- 缺知識或慣例，就寫 `CLAUDE.md`、skill 或 prompt，不建 agent。
- 考慮多 agent 時，**先看任務能不能拆成互不依賴的部分**，再看協調是否確定、有沒有彙整前的驗證、寫入的檔案與決策邊界分不分得開。讀重於寫只是輔助線索。
- coding 任務預設單一 agent；拆得乾淨、可各自驗收的寫入工作也可以平行。

逐步清單見〈實務決策清單〉。證據上，本頁把 Anthropic 第一方論述與非 Anthropic 的來源（Cognition 實務立場、UC Berkeley MAST 失敗統計、跨任務對照實驗）並置，刻意平衡 [[Agent-Harness-Engineering-框架綜述]] 自陳的「來源高度集中 Anthropic」偏倚。

## 核心判準：知識問題，還是編排問題？

動念「要不要一個 agent」時先分類（**此二分框架為本頁綜合，非任一來源原文直述**；其組成零件各有下方一手佐證）：

- **知識/慣例不足**（agent 不懂某領域規範、缺專案脈絡）→ 這是 **context 問題**，解法是寫進 `CLAUDE.md`／做成 skill／補 prompt，任何 agent 都能吃到。**不需要新 agent**。
- **純編排需求**（要 context 隔離、要平行 fan-out、要限定工具/權限）→ 這才是 **agent 編排問題**，才考慮 subagent。而且多數編排需求，內建的通用 agent 臨時派一個就夠，未必要落成專用 agent。

## 佐證①：能力來自 context

- [[Building-Effective-Agents-Anthropic]]：agentic system 的基石是被 **retrieval／tools／memory 增強的 LLM**——能力來源是這些增強，不是「哪種 agent」。同頁主張「**先直接用 LLM API，許多模式幾行程式就能實作**」，反對為了能力去堆框架/抽象。
- [[Agent-Harness-Engineering-框架綜述]] 的 context engineering 節：context engineering 是「策展與維護最佳 token 集合的策略」——**agent 表現等於你餵進去的 context 品質**。
- **跨陣營共識**：Cognition 的 Walden Yan 亦言「At the core of reliability is Context Engineering」，並稱它「effectively the #1 job of engineers building AI agents」（[Don't Build Multi-Agents](https://cognition.com/blog/dont-build-multi-agents)）。Anthropic 與 Cognition 在架構上對立，卻在「context engineering 是核心」上收斂——這條共識本身就是強訊號。

## 佐證②：subagent 提供的是「編排」，不是知識

- [[Agent-Harness-Engineering-框架綜述]]：long-horizon 三技術之一是 **sub-agent 隔離——用乾淨 context 深入工作、只回傳約 1,000–2,000 token 摘要**。價值是隔離，不是它更懂。
- [[多智能體研究系統-Anthropic]]：「**搜尋的本質是壓縮**」——subagent 各擁獨立 context 平行探索、濃縮回傳；`separation of concerns` 降低 path dependency。這是「平行 fan-out＋隔離」的一手描述。代價是 token：約為一般聊天的 15 倍；估「從單一 agent 改成多 agent」則該用同等任務下的 3 到 10 倍，兩組數字的出處與條件見該頁。（強度：都是廠商內部資料，未見第三方複現。）

## 反面與邊界：堆 agent 的可量測代價

vault 外的獨立證據，界定「多 agent 何時反而更糟」：

- **Cognition 的單執行緒原則**（實務者經驗，Devin 團隊）：反對多 agent 的核心是「**決策分散、context 無法在 agent 間充分共享**」，導致相互衝突的結果。
  - 兩條 context engineering 原則：①「**Share context, and share full agent traces, not just individual messages**」；②「**Actions carry implicit decisions, and conflicting decisions carry bad results**」。最簡遵循法就是「**single-threaded linear agent**」。
  - **立場有演進，勿當靜態教條**：同一作者約一年後在[續篇](https://cognition.com/blog/multi-agents-working)（2026-04-22）修正為「multi-agent systems work best today when writes stay single-threaded」，額外 agent 貢獻智能而非行動。可行的三種是：乾淨 context 的 review 迴圈（宣稱平均每 PR 抓 2 個 bug、58% 為嚴重問題）、卡關時找更強模型（smart friend）、manager 拆任務再收結果。他仍認為「平行寫入群體」多數場景不成立。
  - 強度：**實務者經驗值、非受控實證**。
- **MAST 失敗 taxonomy**（UC Berkeley Sky Lab，[arXiv 2503.13657](https://arxiv.org/abs/2503.13657)）：分析 7 個 SOTA 開源多 agent 框架的 **1,642 條執行 traces**，失敗率 **41%–86.7%**；歸納 14 種失敗模式、3 類，其中**系統設計問題佔 44.2%**、其餘為 agent 間錯位與任務驗證。taxonomy 由 150 traces 建構、標註者一致性 kappa=0.88。（強度：**獨立同儕審查論文**——已被 NeurIPS 2025 Datasets & Benchmarks track 接收（見 [OpenReview](https://openreview.net/forum?id=fAjbYBmonr)）；樣本限開源 MAS 框架與 2025-03 當時模型；是本主題目前最紮實的第三方失敗實證。與 [[Agent-工作流-Pattern-藍本庫]] 的強度標註一致。）
- **協調成本非線性**：業界分析普遍指出協調失敗點隨 agent 數暴增（如 4 agent→6、10 agent→45 個潛在失敗點），結構不良的多 agent 可放大錯誤逾 [17 倍](https://towardsdatascience.com/why-your-multi-agent-system-is-failing-escaping-the-17x-error-trap-of-the-bag-of-agents/)。（強度：**二手業界分析/部落格**，數字為示意量級非嚴謹測量，僅作方向佐證。）
  - **已被取代（2026-12-24）**：「17 倍」改引受控實驗 [Towards a Science of Scaling Agent Systems](https://arxiv.org/html/2512.08296v3)（260 組配置）：各自平行、沒有中央驗證的架構，執行軌跡層級的錯誤放大 17.2 倍，有中央協調者時是 4.4 倍，所以要平行就要加一道彙整前的驗證。
  - 這個倍數不是任務失敗率；作者控制其他協調指標後，錯誤放大對任務表現沒有統計顯著影響（p=0.658）。（強度：preprint，未見同儕審查標示。）

## 綜合洞察：Anthropic vs Cognition 不是矛盾，是適用域之分

表面上 [[多智能體研究系統-Anthropic]]（多 agent 內部評測**高 90.2%**）與 Cognition（別建多 agent）針鋒相對（多家報導以「architecture wars」框之，如 [CTOL](https://www.ctol.digital/news/ai-leaders-clash-agent-architecture-cognition-anthropic-strategies/)）。但兩者其實描述**不同任務類型**。本頁原本用一條判準統一：

> **多 agent 只在任務「可高度平行、讀重於寫、協調是確定性而非湧現」時才划算。**

**已被取代（2026-12-24，僅「讀重於寫」）**：首要條件是任務可拆解，「讀重於寫」只當輔助線索，依據見下方對照實驗。

- Anthropic 的成功案例正是**讀重、可平行的研究查詢**（subagent 各自搜尋、唯讀、無需彼此的寫入決策一致）——落在判準的甜蜜點。
- Cognition 警告的是**寫重、需決策一致的生成/coding**（多 agent 平行寫入 → 隱含決策衝突 → 結果不一致）——落在判準的雷區。
- MAST 的獨立實證把這條判準坐實：失敗集中於「系統設計」與「agent 間錯位」，正是寫重、需協調場景的失效模式。**已被取代（2026-12-24）**：MAST 沒有比較讀重與寫重任務，不能拿來證明這條判準。

### 對照實驗：關鍵是任務能不能拆

跨任務的對照實驗（[arXiv 2512.08296](https://arxiv.org/html/2512.08296v3)）認為關鍵是**任務能不能拆成互不依賴的部分**：

| 任務 | 多 agent 相對單一 agent |
|---|---|
| 可拆的金融分析 | 最多 +80.8% |
| 步驟環環相扣的規劃 | 最差 −70% |
| 讀重的網頁瀏覽 | 最好只有 +9.2%，各自平行的架構反而 −35% |
| 修 GitHub issue（SWE-bench Verified） | 小退 2% 到 15% |

單一 agent 成功率已超過約 45% 時，再加 agent 的報酬也會遞減。（強度：260 組受控配置，但為 preprint；SWE-bench 每組只用 20 題，單格誤差大。）

### 套到 coding：預設單一 agent

**推論**：對 coding（寫重、需全域一致）這類任務，優先單執行緒 agent＋把慣例寫進 `CLAUDE.md`；只有明確可平行、唯讀的子工作（掃描、搜尋、審查）才拆 subagent。這也解釋了為何「為 Vue 開發建一個全包的多能 agent」是反模式——日常寫碼是寫重任務，隔離/平行幫不上，慣例入 `CLAUDE.md` 才對。

**已被取代（2026-12-24，僅「唯讀才拆」）**：能拆出去的不限唯讀工作，檔案與決策邊界清楚、可各自驗收的寫入工作也可以，例如 Anthropic 舉的[大型遷移時每個 agent 負責一個服務](https://claude.com/blog/multi-agent-coordination-patterns)。會碰到同一批檔案時，用 [worktree 隔離](https://code.claude.com/docs/en/agents.md)；Claude Code 的 agent teams（實驗功能、預設關閉）不會自動隔離，要自己先分好檔案。需要共享決策的寫入仍保持單執行緒。（強度：廠商官方建議，非受控實證。）

「單一 agent 優先」有直接實測支持：[從規格建出整個 repo 的實驗](https://arxiv.org/abs/2611.33893)中，平行 subagent 只讓隱藏測試通過率多約 1 到 5 個百分點，成本最高 3.8 倍；花同樣的錢，單一 agent 打平或勝出。增益在困難任務上較大，但開 subagent 前可先試兩個較便宜的做法：有參考程式可對照時，要求單一 agent 先跑它來自我檢查；以及長時間沒進展時換一個全新 session。（強度：單一 preprint；多數比較每組只跑 1 到 3 次，同設定重跑平均就差約 7 分；只測從零建整個程式，不含修改既有程式庫。）

### 若在意的是多快拿到結果

這時答案可能不同。Anthropic 的[內部測試](https://anthropic.com/institute/scaling-agents)中，100 個 agent 達到其最終分數 95% 的速度約為 10 個 agent 的 10 倍，輸出 token 只多約 14%；小團隊給足時間最後也能追上。加速效果看任務好不好拆：以 0（加 agent 沒用）到 1（線性加速）計，14 項測試落在 0.38 到 0.91，最低的 0.38 出自軟體建構類（該類 4 項為 0.38 到 0.69）。（強度：廠商內部測試、未獨立複現；比的是 10 個對 100 個 agent，不是單一 agent 對多 agent。）

## 實務決策清單

1. 缺的是**知識/慣例** → 寫 `CLAUDE.md` 或 skill，不建 agent。
2. 缺的是**切版/既有專門流程** → 用既有的專門流程 skill（名稱依當下環境而定）。
3. 需要**隔離/平行/限權**的一次性任務（大範圍重構、掃全庫、獨立審查）→ 派內建通用 agent；反覆出現才落成專用 subagent。
4. 考慮**多 agent** 前，過一遍判準：能拆成互不依賴的部分？協調確定、有彙整前的驗證？若要寫入，檔案與決策邊界分得開？有一項不成立就優先單執行緒。讀重於寫是有利線索，不是必要條件。

## 強度標註總表

| 主張 | 來源類型 | 強度 |
|---|---|---|
| 能力來自 context | Anthropic 第一方＋Cognition 實務，跨陣營共識 | 高（共識） |
| subagent＝隔離/壓縮/平行 | Anthropic 第一方描述 | 中高（架構描述） |
| 多 agent 失敗率 41–86.7% | UC Berkeley MAST，獨立同儕審查（NeurIPS 2025 D&B） | 高（限開源框架/當時模型） |
| 單執行緒優先、寫入衝突 | Cognition 實務經驗、立場已演進 | 中（經驗值、非靜態） |
| 90.2% 多 agent 優勢 | Anthropic 內部評測 | 低（第一方、未複現） |
| 可拆解性決定多 agent 是否划算 | arXiv 2512.08296，260 組受控配置 | 中高（preprint） |
| coding 上平行 subagent 增益小、成本高 | arXiv 2611.33893 | 中（單一 preprint、重跑次數少） |
| 「知識 vs 編排」二分框架 | 本頁綜合 | 綜合判斷（零件有佐證） |

## 交叉引用

- 挑選清單引用：[[Agent-工作流-Pattern-藍本庫]]——該頁「多 agent 失效邊界」一條（誤配 peer input：過度採信不健全回饋或反過來忽略他 agent 輸出）出自 arXiv 2404.11584 轉述 AgentVerse（原始出處可追 MAST FM-2.5／2.6），本頁的 MAST 實證提供更完整的失敗分類；要完整失敗分類與適用域判準讀本頁，要設計時的快速挑選讀該頁。
- 模式原型：[[Building-Effective-Agents-Anthropic]]——「由簡入繁、只在複雜度能實證改善時才加」是本頁判準的上游原則；本頁補上「加了複雜度（多 agent）實測會怎麼壞」的獨立證據。
- 方法對照：[[多智能體研究系統-Anthropic]]——該頁是「多 agent 划算」的成功案例，本頁界定它成立的**適用域邊界**（可拆解、可平行，且以讀為主）。
- 證據平衡：[[Agent-Harness-Engineering-框架綜述]]——該頁自陳「來源集中 Anthropic」，本頁引入 Cognition、MAST 與跨任務對照實驗等非 Anthropic 來源，是對那條證據限制的直接補救。
- 實證脈絡：[[AI-自主工作流的實證檢驗]]——同屬「vendor 敘事 vs 獨立實證」的檢驗路線；本頁的 MAST 失敗率可與該頁的長任務可靠度崩落並讀。
- 判準的單一工具落地：[[pi-workflow-編排-harness-與本-vault-分野]]——該頁援引本頁（含 Cognition／MAST 反面實證）支撐「不引入一整套命名 workflow 機制」的反過度工程判斷，是本頁「編排需求未必要落成專用機制」在具體工具評估上的一次應用。
- 成本落地：[[LLM-方案定價與-coding-agent-比較]]——本頁給的是相對成本（多 agent 約為一般聊天的 15 倍、單一 agent 的 3 到 10 倍），該頁談訂閱與 API 怎麼選，合看「要不要堆 agent」與「錢怎麼花」兩個決策軸。
- 看板工具落地：[[Multica-與-agent-看板的用法與適用邊界]]——本頁判準套到 Multica 看板式多 agent 流程上（成員是互不共享 context 的 headless run；Squad Instructions 除了 leader，處理 squad issue 的成員 run 也會收到，但成員在非 squad issue 被 @mention 時仍看不到），並補上本頁沒收的跨模型商互審方向性證據（Claude 審 Codex 有益、反向有害）。
- 人的注意力側：[[多-agent-的人類監督與介入]]。本頁從 agent 失敗率看為什麼不要堆 agent，該頁用監督容量（fan-out ≈ 1+NT/IT、切換成本、保留餘裕）從人這一側補上同一個結論。
- 指示內容落地：[[Claude-5-世代的指示精簡原則]]——本頁判斷「缺知識就補 context」，該頁延伸到 context 裡該留什麼、該刪什麼，並收錄 Anthropic 把 subagent 收回單一 agent 加 skill 的條件。

## AI Engineer 2026 相關演講

以下逐場深讀頁引用本頁作為脈絡或對照（2026-11-19 批次 ingest），跨場比較見 [[AI-Engineer-演講精華-AI-工作流程]]：[[Walden-Yan-軟體工廠與給-agent-長期-job]]、[[Kundel-Guo-Codex-的新工作方式]]、[[Diogo-Almeida-助理不等於自動化]]、[[Girish-Konda-把-sub-agent-當分散式系統]]、[[Justin-Schroeder-把整個-harness-標準化]]、[[Stephen-Chin-與-Cassandra-Chin-PR-描述要附證據包]]、[[Prasanna-Sankar-雲端-agent-的瓶頸一路移到開工]]。2026-12-17 批次見 [[AI-Engineer-演講精華-Harness-與委派實戰]]：[[Lance-Martin-千個-agent-形式化費馬最後定理]]、[[Ross-Cefalu-與-Dex-Horthy-從提示轉向委派]]、[[Tejas-Kumar-從空迴圈建立-coding-agent-harness]]。
