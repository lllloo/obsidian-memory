---
title: AI Engineer 演講精華：產碼變快後的人與組織
description: 綜合五場演講，對照交付數據、PR 流程、工程師角色、開發者疲勞與公司流程，整理產碼變快後時間與判斷卡在哪裡
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://www.youtube.com/@aiDotEngineer/videos
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
  - evaluation
---

# AI Engineer 演講精華：產碼變快後的人與組織

寫程式碼變快之後，交付、審查、工程師的工作內容與體力各自變了多少？這五場在 2026-09-26 至 11-30 之間上架，來自 Paris、World's Fair、New York 與 Code Summit 四個場次。五位講者的資料來源完全不同：一份廠商平台數據、一份自願填答的問卷、一場二手數據串講、兩套自家做法。沒有共同的實驗，以下的跨場判讀是本頁推論，未經實測。

重點：

- 到 2026 年初為止，產碼的增幅沒有變成同樣大的交付增幅；DX 之後公布的加權數字高出許多，壓力移到審查。
- 各場對瓶頸在哪裡說法不一，先量自己的組織再選要修哪一段。
- Voss、Pocock 與 Troyanovsky 都主張把判斷寫成檢查、規範或 behavior spec；Voss 與 Pocock 讓人只細審難以回復或影響範圍大的變更。
- 人的注意力有限，同時跑的 agent 數與收工時間要設限。

| 場次 | 主要問題 | 留下的可檢查材料或做法 |
|---|---|---|
| [[Justin-Reock-四百家組織的-AI-交付數據]] | 組織層級的交付數據實際變了多少 | 使用、影響、成本三類指標；按使用程度分 cohort 比 PR cycle time、PR 大小與被退回的情況 |
| [[Laurie-Voss-agent-寫碼後工程師剩下的工作]] | 瓶頸往哪裡移、工程師剩什麼工作 | 高 blast radius 的程式碼清單；specs、rubrics、evals；「測試通過」與「維護者願意合併」的落差 |
| [[Matt-Pocock-的-PR-瓶頸解法]] | 怎麼讓送到人手上的 PR 變少、變好審 | 自動檢查、獨立 context 的規範審查並直接 commit、PR 底部的單向門與 blast radius 摘要、`retro` 產出的檢查與規範候選 |
| [[Mitchell-Troyanovsky-用行為規格讓整間公司信任-agent]] | 個人加速為什麼沒有變成公司加速 | behavior spec、model judge 的違規標記、fork 與 simulation 的重跑結果 |
| [[Scott-Tolinski-AI-寫碼為何更有產出卻更累]] | 個人為什麼更有產出卻更累 | 問卷自評：是否超過預定收工時間、同時跑幾個 agent、產出壓力 |

## 2026 年初以前，產碼的增幅沒有變成交付的增幅

Voss 與 Reock 都引 Goldratt 的約束理論，手上的數字卻差很多。Voss 轉述的是「程式碼多 741%、出貨只快 30%」，這組二手數字的口徑有問題（見該頁的強度一節）。Reock 的是 DX 自家四百多家公司的資料：PR throughput 中位數在 2024 年 11 月到 2026 年 2 月增 7.76%、平均 13.1%，沒有公司達到兩倍。Troyanovsky 則從個人感受出發，自估生產力也許漲了一百倍，同時觀察一般公司遠沒有這個量級。

2026-12-24 的現況：DX 的 [2026 Q3 報告](https://getdx.com/news/new-dx-data-finds-94-of-ai-token-usage-is-re-reading-existing-context/)寫，依大小與複雜度加權的 PR throughput 中位數四季增 75.5%，PR 大小中位數年增 122%，審查容量跟不上。所以 7.76% 只能代表 2026 年初以前（500 多家客戶的觀察資料，樣本與前一份不同，不能相減）。

各場對卡在哪裡的說法不同：

- **Voss**：現在卡在 code review，之後依序是維運、安全，最後停在定義需求。
- **Reock**：產碼本來就只佔價值流的 14% 到 16%（講者估計），會議與被打斷各自吃掉的時間都超過 AI 省下的。
- **Troyanovsky**：卡在公司沒有替 agent 定下做法，每個人各用各的。
- **Pocock** 沒有討論瓶頸在不在 review，直接處理 PR 這一段。

本頁推論：這些說法可以同時成立，因為各自看的是不同層級。能確定的只有一點，先量自己的組織再選要修哪一段。可以直接拿來量的是 Reock 的 cohort 比較，以及 Voss 列的三項：實際出貨量、review 意見被採納的比例、測試通過與維護者願意合併的落差。

較早的熱門演講對照見 [[AI-Engineer-演講精華-生產力數據與工程師角色]]：Stanford 以 Git 歷史量到的平均淨增益是 15–20%（[[Yegor-Denisov-Blanch-用-Git-歷史量-AI-的淨生產力]]；2025 年年中的演講，資料更早）。這只能當歷史基準：講者的[網站](https://yegordb.com/)說增益溫和只到 2025 年底，同年 12 月趨勢轉變，沒有給新的幅度。

## 驗證慢，變更就變大

Reock 的資料顯示 PR 從 44 行升到 72 行、「能以小幅增量工作」的感受降 10%、變更信心降 6.1%。他給的機制是產碼瞬間完成而 build 要 45 分鐘到一小時，開發者自然把東西塞進同一個 PR。Voss 引的 Cisco 舊研究說每小時超過約 450 行後人的審查能力大幅下降。兩者不能直接相接：72 行的 PR 遠低於該研究單次約 400 行、每小時約 450 行的門檻。這項研究能說明的是總審查量或上萬行的 agent PR 會超出人的負荷，不能說明中位數大小的 PR 已經審不好。

Pocock 提供的是做法：自動檢查只花 CPU、最該先補；測試從模組的小介面驗行為；PR 寫明能否回復與影響範圍，人只對單向門逐一細審。Voss 的第一條建議（寫下高 blast radius 的範圍，人只審這些）是同一方向。

本頁推論：Reock 描述現象，Pocock 與 Voss 給的是下游的處理方式。Reock 的例子指向的上游修法是縮短 build 與測試時間；他只把可靠的本機 CI 與不 flaky 的測試列為 AI readiness 的條件，五場都沒有展開怎麼做。

## 判斷要寫下來，寫在哪裡各家不同

| 場次 | 寫下的東西 | 放在哪裡、誰讀 | 怎麼知道有沒有照做 |
|---|---|---|---|
| Voss | specs、rubrics、evals | 沒有指定 | 上線後由另一個模型評分 |
| Pocock | 團隊規範與自動檢查 | 規範檔只給 review agent，不給 implementer | reviewer 直接 commit 修正；`retro` 回頭找重複問題 |
| Troyanovsky | behavior spec，只記最重要的幾條 | 放在 agent 的 context 之外，給人與 judge 當評分標準 | judge 逐次比對 trajectory；違規時 fork 重跑 |

三場的共同點是寫下的東西同時當檢查標準。Pocock 與 Troyanovsky 還都把它放在執行工作的那個 agent 的主要指示之外。Troyanovsky 補了一個另外兩場沒有的觀察：行為由 prompt、skill、工具描述與模型傾向一起決定，只改其中一段文字常常不夠。投影片的示例中，改 prompt 或 skill 只是有時有效，改了 review 工具的通過條件才每次照做。

分歧在由誰來定。Troyanovsky 主張做法由資深主管往下定，個人自訂 agent 正是問題來源；Pocock 的規範從 review 意見往上累積，由團隊共享。本頁推論：兩者都是團隊層級的共用規則，差別在來源，不互斥。

Voss 提醒了這條路的另一面：判斷一旦寫成可檢查的形式，就能拿去訓練或自動化，舉的例子是 Cursor Bugbot 把團隊的倒讚累積成約 44,000 條規則。

## 有限的是人的注意力

- **Tolinski**：五個 agent 各問二十題就是一百題。問卷裡同時跑四個以上 agent 的 569 人，80% 常常或每天超過預定收工時間，跑一到兩個的是 40%；71% 覺得因為 AI 做得到就該產出更多。
- **Reock**：資淺工程師用得最多，省下的時間卻和資深者差不多，token 花得更多。
- **Voss**：新人原本靠實作 ticket 再被審來學判斷，這條路交給 agent 後，要刻意安排客戶訪談、寫 spec 與 eval 的訓練。
- **Troyanovsky**：絕大多數知識工作者不會管理 agent，所以產品不能把這份複雜度丟給使用者。
- **Pocock**：人工 review 是最貴的一層，前兩層的目的是減少它要介入的次數。

本頁推論：個人省下的時間不會自動變成休息或組織產出。Tolinski 的受訪者中，有人工時減半，也有人被要求每天出一個大版本，差別在誰決定省下的時間怎麼用。Tolinski 的交叉比較是相關，不能說多開 agent 造成超時。

## 拿來用的順序

1. **先量**：PR 大小、change failure rate、變更信心，按 AI 使用程度分群比較；同時記會議與被打斷的時間（Reock）。
2. **先修驗證速度與自動檢查**：build 與測試太慢會把 PR 推大；檢查只花 CPU（Reock、Pocock）。
3. **寫下哪些變更一定要人審**：單向門與高 blast radius 的範圍，其餘交給自動檢查與 AI review（Pocock、Voss）。前提是團隊規範已經寫得夠完整，因為規範沒寫到的問題 AI review 多半擋不下來（作者自述的單一案例，見 [[Matt-Pocock-的-PR-瓶頸解法]] 的限制一節）。本頁推論：規範還薄時先保留人工抽審，把意見補成檢查或規範後再放手。
4. **把重複的審查意見與資深者的判斷寫成檢查、規範或 behavior spec**（Pocock、Voss、Troyanovsky）；規範與 spec 放在執行 agent 的主要指示之外（Pocock、Troyanovsky）。
5. **行為違規時定位到決策點**：先用 sub-agent 模擬重現，值得時再 fork 重跑，確認改的是真正起作用的那段 context（Troyanovsky）。
6. **限制同時進行的 agent 數與收工時間**；狀態回報要可信，否則還是會回去逐一檢查（Tolinski）。
7. **新人訓練改成訪談、寫 spec 與 eval**（Voss）。

這是本頁依五場整理的建議順序，未經實測；五場都沒有為這些做法附成效數據。

同批其他主題：軟體工廠的整體設計見 [[AI-Engineer-演講精華-軟體工廠的規則與代價]]，Pocock 的油門與煞車框架屬於那條線；把公司特有的做法寫給 agent 的另一組做法見 [[AI-Engineer-演講精華-領域規則與文件脈絡]]。合併前的風險分級見前一批的 [[AI-Engineer-演講精華-合併前的風險與權限]]，review 瓶頸的整體證據見 [[AI-產碼加速下的-review-瓶頸]]，一人能盯幾個 agent 見 [[多-agent-的人類監督與介入]]。
