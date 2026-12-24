---
title: AI Engineer 演講精華：harness engineering 與長時 agent
description: 綜合六場 2026 年演講，對照 harness 一詞的四種用法、驗收條件由誰在寫碼前定、產碼量與人讀得完的落差，以及哪些 harness 會隨模型過期
created: 2026-12-22
updated: 2026-12-24
source: https://www.youtube.com/@aiDotEngineer/videos
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - agent-framework
  - ai-agent
---

# AI Engineer 演講精華：harness engineering 與長時 agent

「harness engineering」在 2026 年上半年成為熱詞，這六場是頻道上圍繞它觀看數較高的演講。對照後的重點：

- **交集最大的做法**：完成條件在寫程式碼之前定好，檢查的和寫的分開。
- **還沒有解的部分**：程式庫半年後好不好改，六場在演講當時都沒有可自動化的檢查，只能靠人把關架構與程式設計。
- **哪些 harness 會過期**：補模型當下弱點的部分要隨模型重測；提供 repo 標準、憑證與環境證據的部分，六場沒有人主張會因模型變強而消失。
- **改碼該平行還是串行**：各家解法不同，都沒有數據可以判定。

六場沒有共同的成效實驗，以上重點與以下的跨場判讀都是本頁推論，未經實測。

全部是 2026 年的演講：五場出自 4 月的 AI Engineer Europe（影片在 4 月至 5 月上架），一場出自 6 月底的 World's Fair（7 月上架）。月份的先後仍然重要：4 月的 Lopopolo 提出「模型夠好、程式碼免費」，同一場會議的 Zechner 呼籲放慢，7 月的 Horthy 把前者列為要反駁的敘事、把後者當證人。六場裡五場的講者在介紹自家產品或雇主的工具（OpenAI 的 Codex、Factory、Anthropic、pi、HumanLayer），Kumar 也提到雇主 IBM 的專案。

| 場次 | 主要問題 | 留下的可檢查材料或做法 |
|---|---|---|
| [[Ryan-Lopopolo-人掌舵-agent-執行的-harness-engineering]] | 產碼不再是瓶頸後，工程師該搭什麼 | repo 專屬 lint、對原始碼寫的測試、分角色的 reviewer agent、每週一天的 Garbage Collection Day |
| [[Mario-Zechner-極簡可改的-pi-與放慢產碼]] | harness 該多大，產碼量該多大 | 四個工具加短提示的核心、hot reload 的 extension、PR 的人工閘門、適合交給 agent 的任務條件 |
| [[Tejas-Kumar-不改提示只加-harness-讓舊模型完成任務]] | 不改提示，只改周圍程式能改變結果嗎 | 迴圈上限、context 修剪、檢查工具歷史的驗證器、由 harness 執行的登入 |
| [[Luke-Alvoeiro-Missions-的三種角色與串行執行]] | 多 agent 怎麼跑到以天計而不走偏 | 寫碼前的 validation contract、兩種 validator、結構化交接欄位、改碼串行 |
| [[Ash-Prabaker-與-Andrew-Wilson-讓-agent-連跑數小時的-harness]] | 長時執行的 harness 怎麼搭，模型變強後怎麼拆 | sprint contract 的協商步驟、evaluator rubric、兩個 run 的時間與花費、Opus 4.5 到 4.6 的構件增刪表 |
| [[Dex-Horthy-軟體工廠為何失敗與訓練訊號的缺口]] | 不讀碼的工廠為什麼撐不住 | SWE-bench 式獎勵的流程、三個新評測的差異、寫碼前對齊的四層 |

## 同一個詞，四種範圍

六場對 harness 的指涉並不相同：

| 講者 | harness 指什麼 | 主要放在哪裡 |
|---|---|---|
| Kumar | 模型周圍把它接到穩定環境的一切：工具、護欄、context 管理、驗證 | 應用程式的 runtime 程式碼 |
| Zechner | coding agent 本體：system prompt、工具定義、迴圈、TUI | agent 產品，使用者用 extension 改 |
| Lopopolo | 讓 agent 知道「做得好」是什麼的所有東西：文件、lint、測試、審查 agent、skill | repo 與 CI；他明說不另外包一層殼，直接用第一方 agent |
| Alvoeiro、Prabaker 與 Wilson | 多個角色之間的編排：誰規劃、誰實作、誰驗證，狀態怎麼交接 | 產品（Missions）或實驗腳本 |

Horthy 的標題說 harness engineering 不夠，批評的對象是上面全部加起來仍補不了的那一塊：模型沒有被訓練去維持可維護性。本頁推論：讀到「harness 該加」或「harness 該刪」的主張時，先看對方講的是哪一層。Zechner 主張刪的是 agent 產品內建的提示與自動插入的內容，Lopopolo 主張加的是 repo 裡的標準，兩者講的是不同層，並不衝突。

## 完成條件寫在程式碼之前，檢查的與寫的分開

這是六場交集最大的地方，差別在誰來寫、誰來查：

| 講者 | 完成條件由誰定 | 誰檢查 |
|---|---|---|
| Alvoeiro | orchestrator 在規劃階段寫 validation contract，使用者核准計畫 | 沒看過程式碼的 scrutiny 與 user testing validator，可換另一家供應商的模型 |
| Prabaker | planner 只給高層規格，generator 與 evaluator 逐個 sprint 協商契約 | 用 Playwright 實際操作的 evaluator |
| Kumar | 開發者寫確定性的驗證函式 | 程式檢查工具歷史與瀏覽器 URL，不問模型 |
| Lopopolo | 團隊把 QA plan 的寫法與各角色標準寫成文件 | reviewer agent 對照文件，每次 push 觸發；實作 agent 可以拒絕回饋 |
| Horthy | 人在寫碼前對齊產品、架構、程式設計、垂直切片 | 人逐行讀 PR |
| Zechner | 人；重要的架構與 API 自己手寫 | 人，產碼量以讀得完為限 |

前四位把檢查交給另一個 agent 或程式，後兩位留給人。兩邊各有對方沒回答的問題：

- Horthy 與 Zechner 質疑 agent 審 agent。Zechner 說兩個 agent 可能有同樣的盲點；Horthy 說模型如果知道好程式碼長什麼樣，一開始就會寫出來，review agent 只能拉高下限。Alvoeiro 的回應是換供應商降低同向偏差；Prabaker 的回應是把 critic 調嚴格比讓 builder 自我批評容易。兩個回應都針對「功能有沒有做對」，沒有碰 Horthy 講的長期可維護性。Prabaker 自己也示範了 evaluator 的邊界：它能操作音樂 app 的每個控制項，但聽不到聲音。
- 反過來，Horthy 與 Zechner 沒有說明人逐行讀在產量放大後怎麼維持。Horthy 的估計（30 分鐘對齊省下幾小時審查）是經驗值。

本頁推論：可以把檢查拆成兩類。行為是否符合事先寫下的條件，這類可以交給獨立的 agent 或確定性程式，四場都給了做法；程式庫半年後好不好改，這類在演講當時沒有任何一場提出可自動化的檢查，只能靠人在架構與程式設計層把關。Horthy 四個月後在 [[Dex-Horthy-軟體工廠的十二條做法與反-slop-宣言]] 帶了量這件事的 benchmark 回來。

## 產碼量與讀得完的量

| 講者 | 對產量的態度 | 依據 |
|---|---|---|
| Lopopolo | 程式碼免費；P3 等級的工作可以同時起四個版本挑一個 | 三人團隊每人每天三到五個 PR 的自述 |
| Alvoeiro | 人只談範圍、核准計畫；五人團隊的工作線可望增加 | 自家產品，最長 mission 跑 16 天的自述 |
| Prabaker、Wilson | 探索能自動到什麼程度，明說不是預設做法 | 兩個示範 run |
| Zechner | 產碼量不超過審得完的量，關鍵程式碼逐行讀 | 示意圖與開源維護經驗 |
| Horthy | 目前仍得讀程式碼，但可以靠前移決定讀得快 | 自家公司 2025 年 7 月關燈失敗的經驗 |

立場的差距有一部分來自程式庫的類型（本頁推論）。Horthy 明說他談的是複雜的既有程式庫，並引 Addy Osmani 的區分：小型 side project 與要再撐一季的十年企業系統，限制幾乎不重疊。Wilson 在問答也說完整的三角色模式主要適合 greenfield。Alvoeiro 與 Prabaker 的示例都是從零做一個 clone 或新應用。Lopopolo 描述的 repo 是從簡單的 app 長成 750 個套件，演講沒有談接手既有大型系統的情況。

平行度也有對照，三場都沒有數據可以判定哪個解法較好：

- **Alvoeiro**：平行改碼會互相覆蓋、重複、架構不一致，所以改成串行，只平行唯讀工作。這是 Missions 當時的做法，後繼的 Workstreams 已改成分區平行；官方沒有附對照數據，不能當成串行已被推翻（見 [[Luke-Alvoeiro-Missions-的三種角色與串行執行]]）。
- **Lopopolo**：三人團隊確實撞上 merge conflict，他的解法是把程式碼切得更開、讓 PR 更快合併，而不是降低平行度。
- **Zechner**：用示意圖呈現十個 agent 的錯誤累積速度，主張限制產碼量。

## 哪些 harness 會過期

Prabaker 與 Wilson 給了最具體的例子：Opus 4.6 出來後，session 重置與 sprint 切分被拿掉，評估從每個 sprint 改成最後才做，planner、evaluator 與磁碟上的共用狀態留下。其中 session 重置，配套文章說更早在 Opus 4.5 版就已拿掉（差異見 [[Ash-Prabaker-與-Andrew-Wilson-讓-agent-連跑數小時的-harness]]）。

Alvoeiro 為了同一個理由把編排邏輯放在 prompt 與 skill 裡（他說拆功能與處理失敗的部分約 700 行文字），不寫成狀態機。Zechner 的短提示也建立在同一個觀察上：模型在訓練中已經學會 coding agent 怎麼運作。

Lopopolo 與 Horthy 引用同一個事實，推出相反的結論。Lopopolo 說實驗室在自家 harness 裡做 post-training，所以直接依賴第一方 harness 最划算。Horthy 說正因為行為是訓練出來的，獎勵沒有涵蓋的東西（可維護性）再怎麼調 harness 也補不上。Kumar 走的是另一個方向：用 harness 讓一個 2023 年的模型完成任務，等於示範了「補缺口」這一類 harness 的作用。

本頁推論，可以把 harness 的內容分成兩類來決定留不留：

- **補模型當下做不到的事**：context 重置、把任務切成小 sprint、冗長的工具使用說明。模型變強後要重新檢查，Prabaker 的做法是讀 trace 看這個構件還有沒有在起作用。
- **提供模型無從得知或不該拿到的東西**：這個 repo 選哪種寫法、什麼算完成、憑證、來自環境的驗證證據。Kumar 的登入處理器與驗證器、Lopopolo 的 repo 標準、Alvoeiro 與 Prabaker 的契約都屬於這類，六場裡沒有人主張它們會因模型變強而消失。

契約留得住，不代表另設的 evaluator 也留得住，換模型時它要一起重測。Prabaker 那場的[配套文章](https://www.anthropic.com/engineering/harness-design-long-running-apps)說，模型單獨就能可靠完成的任務，evaluator 是多餘成本；Opus 5 的官方指南也建議拿掉舊 harness 另加的驗證步驟，Haiku 5.5 與 Sonnet 5.5 的指南則說低 effort 時模型可能沒檢查就回報完成，遇到時要加上驗證指示（來源見該場深讀頁）。Anthropic [2026-12-08 的文章](https://claude.dev/blog/unhobbling-agent-harnesses/)仍要求完工時對照完成條件檢查，省掉的是中途逐步審查（以上皆為廠商自述）。

較晚的 [[AI-Engineer-演講精華-模型變強後的-harness-與提示]] 把同一個問題再推進一步，對照了該刪的護欄與留下的 runtime、權限、快取與 eval。

## 拿來用的順序

1. 先讓 agent 替既有行為補測試，並記下自己的時間花在哪（Lopopolo）。
2. 每個任務開工前，把完成條件寫成可逐條檢查的條目；寫條件與檢查的角色要和實作分開（Alvoeiro、Prabaker）。
3. 驗證看環境裡的證據：工具歷史、頁面狀態、實際操作應用程式。不採用模型自己的完成宣告（Kumar、Prabaker）。有副作用的動作，重試前還要查是否已經生效；Kumar 的示範程式就漏了這點，可能重複投票，事後才修正（細節見 [[Tejas-Kumar-不改提示只加-harness-讓舊模型完成任務]]）。
4. 憑證與登入由 harness 的程式處理，不放進提示（Kumar）。
5. 改程式碼的工作一次一個，唯讀的搜尋、查資料、審查才平行（Alvoeiro）。這適用於多個 agent 會改到同一片程式碼的情況；能先切成互不重疊的區塊時，可以試分區平行（本頁推論，Factory 後繼產品的做法見「產碼量與讀得完的量」）。
6. 每週把重複出現的審查意見寫成 lint、測試或 reviewer agent，錯誤訊息裡寫明修法（Lopopolo）。只靠每週人工清理，在他的團隊撐不住規模，後來改由背景任務定期掃描。
7. 架構、API、資料模型這類決定由人在寫碼前對齊或親手寫；關鍵程式碼逐行讀（Horthy、Zechner）。
8. evaluator 放行太鬆時，讀完整 trace 找出它和人判斷不同的那一步再改提示；換模型時逐項檢查哪些構件可以刪（Prabaker）。

這是本頁依六場整理的建議順序，未經實測。第 2 步與第 7 步之間的界線（哪些條件可以讓 agent 自己定）六場沒有共識。

## 相鄰主題

同一批的其他綜合頁：Horthy 把決定前移到規格與程式設計的做法，可接 [[AI-Engineer-演講精華-規格-規劃與軟體基本功]]；單一 agent 的建構原則與 eval 設計見 [[AI-Engineer-演講精華-agent-的建構原則與評估]]；skill 的漸進載入與 Claude Code 的設計取捨見 [[AI-Engineer-演講精華-skill-與-Claude-Code-的設計]]。

既有頁：

- [[AI-Engineer-演講精華-軟體工廠的規則與代價]]：下半年的六場軟體工廠演講，Horthy 與 Factory 的後續都在那裡；本頁「誰定義做完」的對照在那頁延續。
- [[AI-Engineer-演講精華-Harness-與委派實戰]]：年底一批，含 Kumar 的加長工作坊與極簡對自建 harness 的對照。
- [[Agent-Harness-Engineering-框架綜述]]：Anthropic 與 OpenAI 原文的整理，可當本頁各場的文字底稿。
- [[Context-優先與多-agent-的適用邊界]]：多 agent 的效益與代價證據，可用來檢查 Alvoeiro「串行較好」的自述。
