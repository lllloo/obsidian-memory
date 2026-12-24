---
title: Yegor Denisov-Blanch 用 Git 歷史量 AI 的淨生產力
description: Stanford 團隊以六百多家公司的 Git 歷史估 AI 寫碼的淨增益：產出多三到四成，扣掉重工剩一成半到兩成，且隨任務與程式庫條件變動
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/tbDDYKRFjhk-ai-developer-productivity
published: 2025-07-24
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - evaluation
---

# Yegor Denisov-Blanch 用 Git 歷史量 AI 的淨生產力

AI 寫碼工具讓工程團隊快了多少？Stanford 的 Yegor Denisov-Blanch 在 AI Engineer World's Fair 2025（2025-06-03 至 2025-06-05，影片同年 7 月上架）的回答是：平均有增益，但要先扣掉重工，而且隨任務與程式庫條件差很多，部分情況是負的。[[AI-Engineer-Denisov-Blanch-Does-AI-Boost-Developer-Productivity]] 是官方閱讀頁與逐字稿。以下數字都來自 2025 年年中以前的資料與工具，平均淨增益那張投影片標的是 2024 年 8 月。

這些數字只能當歷史基準，不能拿來估現在的 coding agent：講者[網站](https://yegordb.com/)（2026-12-24 查閱）說平均增益溫和只到 2025 年底，同年 12 月趨勢轉變，比他預期的早很多，但沒有列出新的幅度。

## 資料與三種既有量法的問題

[1:35](https://www.youtube.com/watch?v=tbDDYKRFjhk&t=95s)：研究做了三年，參與公司超過 600 家，涵蓋大企業、中型公司與新創；資料集有超過 100,000 名工程師、數千萬個 commit、數十億行程式碼，投影片寫 80% 是私有 repo。公司加入時交出 Git 歷史，所以能回看加入之前的趨勢。

他先指出廠商主導的研究有利益衝突，再列三種量法的問題（[4:37](https://www.youtube.com/watch?v=tbDDYKRFjhk&t=277s)）：

| 量法 | 問題 |
|---|---|
| 數 commit、PR、完成的 task | task 大小不一；AI 寫出的 bug 又變成新的修補 task，數字變大，團隊其實在原地打轉 |
| 兩組人做 greenfield 任務比快慢 | 從零開始、沒有既有 context 的樣板碼正是 AI 最擅長的；多數工程有既有程式庫與依賴 |
| 問卷自評 | 43 位開發者自估的生產力與量測值平均差約 30 個百分位，只有三分之一落在正確的四分位；投影片寫相關係數 0.17、R² 0.03 |

問卷仍適合看士氣與滿意度，他反對的是拿它當生產力指標（[6:49](https://www.youtube.com/watch?v=tbDDYKRFjhk&t=409s)）。

## 量法：用模型代替專家小組評每個 commit

[7:21](https://www.youtube.com/watch?v=tbDDYKRFjhk&t=441s)：理想做法是請 10 到 15 位專家各自獨立評一段程式碼的品質、可維護性、產出與所需工時。他說這種小組彼此一致，也能預測實際結果，但太慢太貴。團隊因此訓練一個模型接上 Git，逐個 commit 讀原始碼變更並沿同樣的維度評分，再用作者、SHA 與時間戳彙總。生產力的定義是一段時間內交付的功能，不看行數或 commit 數。

產出分四類：新增功能、移除、refactoring、rework。rework 指改動很近期才寫的程式碼，他視為浪費；refactoring 改的是較舊的程式碼，不一定是浪費。

模型與專家的一致程度，raw 內兩處說法不同：投影片圖說寫與 15 人專家小組的相關超過 0.85；閱讀頁正文說演講沒有提供相關係數與完整驗證流程。講者口頭只說 "correlates pretty well"。

## 結果

- **重工跟著上升**（[9:10](https://www.youtube.com/watch?v=tbDDYKRFjhk&t=550s)）：一個約 120 人的團隊從 9 月開始試用 AI（投影片標 2024 年），之後每月的 rework 區塊明顯變大。
- **總帳**（[10:31](https://www.youtube.com/watch?v=tbDDYKRFjhk&t=631s)）：產出多約 30–40%，回頭修 bug 之後，跨產業的平均淨增益約 15–20%。投影片另寫 rework 占 15–25%、n=2,562。講者自己說這是一張 "with many discrepancies" 的摘要圖。
- **分佈從 −20% 起跳**（[11:15](https://www.youtube.com/watch?v=tbDDYKRFjhk&t=675s)）：高複雜度任務更可能讓工程師變慢，原因他說還不清楚。

依 136 個團隊、27 家公司整理的矩陣（[13:22](https://www.youtube.com/watch?v=tbDDYKRFjhk&t=802s)），講者稱為 "orientative guidelines"：

| | 低複雜度 | 高複雜度 |
|---|---|---|
| Greenfield | 30–40% | 10–15% |
| Brownfield | 15–20% | 0–10% |

投影片的數字和口述有出入：長條圖的平均值是 31%、12%、16%、7%；矩陣格內的 greenfield 低複雜度寫 35–40%，標題卻寫 30–35%；brownfield 高複雜度那一格是空的，標題寫 5–10%。這些是企業環境的數字，他說個人從零寫的專案增益會大得多。

語言也有影響（[14:21](https://www.youtube.com/watch?v=tbDDYKRFjhk&t=861s)）：Python、Java、JavaScript、TypeScript 這類熱門語言，低複雜度約 20%（投影片寫 20–25%）、高複雜度 10–15%。COBOL、Haskell、Elixir 這類冷門語言連簡單任務都幫不上多少，複雜任務可能變慢（投影片寫 −5% 到 +5%）。工具五次只有兩次有用時，人就不用了。

## 程式庫越大增益越小：示意，不是量測

[15:35](https://www.youtube.com/watch?v=tbDDYKRFjhk&t=935s) 起他明說這段 "more theoretical, less empirically proven"。示意曲線畫的是程式庫從 1,000 行長到一千萬行時增益急降，理由有三個：有效 context 有限、訊噪比變差、依賴與領域邏輯變多。

他引 NoLiMa 論文佐證：context 從 1,000 增到 32,000 token 時各模型分數都下降，當時號稱兩百萬 token 視窗的 Gemini 1.5 Pro 在 32,000 token 就從約 90 掉到約 50。講者說這個 benchmark 量的是 coding 任務，這點不對：[NoLiMa](https://arxiv.org/abs/2502.05167) 是長文檢索題，刻意讓問題與答案幾乎沒有相同字詞。它能說明 context 變長時檢索變差，不能當成寫程式能力下降的量測。

## 強度與限制

- **利益關係**：講者 2025 年共同創辦 P10Y，產品就是以這套研究量測 AI 對工程師的影響（[本人網站](https://yegordb.com/)）。逐字稿沒有提到這層關係。
- **資料性質**：觀察性的 Git 資料，沒有隨機分組。評分模型是研究團隊自建，驗證流程這場沒有公開。早期版本的[驗證論文](https://arxiv.org/html/2409.15152v1)（preprint，10 位專家評 70 個 Java commit）顯示，模型與專家的相關在寫碼工時是 0.82、實作工時 0.86，可維護性只有 0.30：估工時比判斷程式碼品質可信。
- **矩陣是粗略指引**：各格是區間，投影片與口述還有出入，負值的原因不明。
- **勿引用**：
  - 程式庫大小曲線是示意圖。
  - 「64,000 或 128,000 token 會更差」是講者的外推，閱讀頁註明不是量測結果。要引用請改用 [NoLiMa 官方 repo](https://github.com/adobe-research/NoLiMa) 的量測：從 32K 到 128K，GPT-4.1 由 79.8 降到 64.7，GPT-4o 由 69.7 降到 56.0（檢索題，舊模型）。
  - 冷門語言「也許占全球開發工作的 5–10%」，講者自己加了 "if that"。
- **只帶過、沒附方法**：同團隊先前的 ghost engineers 研究（約一成工程師幾乎不做事，當時樣本約五萬人），引用前要回查原研究。
- **可能已過時的類別**（2025 年年中的演講）：舉例的模型與 context window、當時 AI 工具的型態、各格的增益幅度。raw 的 Resources 列了講者後續一場〈How to Quantify AI ROI in Software Engineering〉，本 vault 沒有收。
- **後續量測**：
  - [那一場](https://ai.engineer/talks/JvosMkuNxF8-quantify-ai-roi-in-software-engineering-stanford)用 46 個用 AI 的團隊配對 46 個相似的未用團隊，淨增益中位數約 10%，比本場低。該場另舉一個約 355 人的部門：PR 多 13.6%，重工變 2.6 倍，有效產出只多 1%（觀察性資料）。
  - 他共同掛名的[單一企業研究](https://arxiv.org/html/2607.01904v4)涵蓋到 2026 年 4 月：個人 PR 數在開始用 AI 時增約 12%，累積使用後約 1.5 倍；PR 數不能和本場的淨增益直接相比。

跨場對照見 [[AI-Engineer-演講精華-生產力數據與工程師角色]]。[[AI-自主工作流的實證檢驗]] 記錄的 METR 隨機實驗也發現開發者的主觀感受與量測方向相反，支持「不要用自評量生產力」；該頁同時記錄 METR 已把那份結果標為過時。[[Justin-Reock-四百家組織的-AI-交付數據]] 是一年多後另一份跨公司資料，量的是這場不信任的 PR 數，2024 年 11 月到 2026 年 2 月的中位數增幅不到一成；DX 之後的 [2026 Q3 報告](https://getdx.com/news/new-dx-data-finds-94-of-ai-token-usage-is-re-reading-existing-context/)以加權指標計，四季內中位數增 75.5%，所以不到一成不能當成現況；兩份報告的樣本不同，指標也未必一致，不能相減（皆為廠商觀察資料）。[[AI-產碼加速下的-review-瓶頸]] 引的 DORA 報告把 AI 採用同時關聯到 throughput 上升與 rework 增加，和這裡的重工觀察同方向。
