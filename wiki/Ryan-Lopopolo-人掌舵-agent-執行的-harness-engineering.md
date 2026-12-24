---
title: Ryan Lopopolo 人掌舵 agent 執行的 harness engineering
description: OpenAI 講者主張產碼已不是瓶頸，工程師要把隱性標準寫成文件、lint、結構測試與審查 agent，並在需要的時刻才把要求送進 context
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/am_oeAoUhew-harness-engineering
published: 2026-04-17
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - context-engineering
---

# Ryan Lopopolo 人掌舵 agent 執行的 harness engineering

OpenAI 的 Ryan Lopopolo 寫過一篇以 harness engineering 為題的文章，主持人在場上就是用那篇文章介紹他。他在 [[AI-Engineer-Lopopolo-Harness-Engineering-Humans-Steer-Agents-Execute]]（AI Engineer Europe 2026，2026 年 4 月；前 18 分鐘是演講，之後是主持人訪談與聽眾提問）把立場講得很直接：模型夠好、程式碼免費、工程師的工作是替自己那一隊 agent 排除阻礙。同年 7 月 Dex Horthy 的演講把這三句列為要反駁的敘事。

## 三個公理與稀缺資源

他的出發點（[2:15 起](https://www.youtube.com/watch?v=am_oeAoUhew&t=135s)）：

- **程式碼免費**：產出、重構、刪除都免費。他承認程式碼有維護負擔，但認為不必再為寫它而卡住。
- **模型夠好**：他說讓他改觀的是當時的 GPT-5.2，能做完軟體工程師的整份工作（[3:19](https://www.youtube.com/watch?v=am_oeAoUhew&t=199s)）。
- **你的角色是排除阻礙**：每個人都是 staff engineer，能帶多少 agent 取決於自己能同時驅動幾個、有多少 token；要往前看一天、一週、六個月，決定該先搭什麼結構。

稀缺的變成三樣：人的時間、人與模型的注意力、模型的 context window。閱讀頁補上限制條件：這個論點仰賴可用的運算與 token 預算，講者沒有說 agent 產能真的無限。

具體影響是以前排不上的工作可以直接做。他的例子是 P3 等級的改進可以同時起四個版本、挑一個能解決問題的合進去（[5:53](https://www.youtube.com/watch?v=am_oeAoUhew&t=353s)），以及內部工具從第一天就有在地化。

## 把「做得好」寫成 agent 讀得到的東西

他說做好一個 patch 大概要做 500 個小決定，都落在沒寫明的非功能需求上；模型在訓練中看過每一種選擇，所以要告訴它這個 repo 選哪一種（[8:52](https://www.youtube.com/watch?v=am_oeAoUhew&t=532s)）。做法是把反覆出現的期待變成長期護欄：

| 手段 | 他的例子 |
|---|---|
| 文件 | ADR、以角色描述的「好工作長什麼樣」、QA plan 該怎麼寫 |
| Repo 專屬 lint | 每個 `fetch` 呼叫都要包 retry 與 timeout（[12:56](https://www.youtube.com/watch?v=am_oeAoUhew&t=776s)） |
| 對原始碼寫的測試 | 檢查架構性質，或限制檔案長度讓它比較放得進 context |
| 審查 agent | 安全與可靠性 reviewer 在每次 push 的 CI 裡對照文件檢查 patch |
| 錯誤訊息 | 寫明期望的寫法與修正步驟，讓人與 agent 都知道下一步 |

他把這些全部歸為同一類（[15:37](https://www.youtube.com/watch?v=am_oeAoUhew&t=937s)）：rules 檔、skill、lint 錯誤訊息、審查 agent 貼在 PR 上的留言，都是 prompt。

QA plan 是他反覆用的例子：寫下所有功能、關鍵使用者旅程，規定所有面向使用者的工作都要有 QA plan，審查 agent 就能檢查 PR 有沒有附上該附的媒體證據。結果是他更信任產出、不必在旁邊盯（[17:33](https://www.youtube.com/watch?v=am_oeAoUhew&t=1053s)）。

他也承認搭這些護欄短期會拖慢交付；主張仍是調查重複的錯、把缺的要求編碼進去，然後退後。

## 在對的時刻才給 context

[11:21 起](https://www.youtube.com/watch?v=am_oeAoUhew&t=681s)：把所有規則塞進起始提示會壓垮 agent；session 很長時又有自動 compaction，早先的指示會離開 context。所以要求應該經由 lint 失敗、測試結果、審查留言與 skill，在相關的那一刻再出現。

React 的例子（[25:15](https://www.youtube.com/watch?v=am_oeAoUhew&t=1515s)）：先讓 agent 自由探索、做出介面原型；之後 lint 或測試才要求把元件拆成較小、較無狀態的片段；agent 再針對這些新浮現的限制修改既有 patch。

他的團隊的工作方式（[20:16 起](https://www.youtube.com/watch?v=am_oeAoUhew&t=1216s)）：

- 從 ticket 開始，交給 Codex 加上少數 skill：啟動 app、起本機 observability stack、接上 Chrome DevTools。入口是 Codex 本身，不另做一層殼把它包起來。
- skill 集中在 5 到 10 個，寧可把既有的改好也不擴張，因為 repo 內的開發工具常變，複雜度藏在 skill 底下（[22:48](https://www.youtube.com/watch?v=am_oeAoUhew&t=1368s)）。
- 偏好直接用第一方 harness。理由是實驗室在 post-training 時把自家 harness 的工具與呼叫慣例放在迴圈裡，直接依賴它們可以吃到這份訓練（[26:40](https://www.youtube.com/watch?v=am_oeAoUhew&t=1600s)）。他加了一句 "At least this is what I believe"。

## Repo 結構與審查流程

- **結構**：從一個簡單的 app repo 改成有 750 個套件的 pnpm workspace，依業務領域與技術層切開，用套件隱私與依賴邊界、自訂 ESLint 規則強制共用工具與去重的 Zod schema（[34:31](https://www.youtube.com/watch?v=am_oeAoUhew&t=2071s)）。目的是讓多數改動在一個小子樹內就能理解。
- **一致性**：併發上限 helper、ORM、語言、CI script 都只留一種寫法，agent 在每個角落需要重新取得的 context 就少。
- **Garbage Collection Day**（[37:43](https://www.youtube.com/watch?v=am_oeAoUhew&t=2263s)）：每人每週五把這週看到的 slop 分類，寫成文件、失敗測試或 reviewer agent，讓同類問題不再出現。起因是三人團隊每人每天三到五個 PR，PR 大又重疊，merge conflict 很痛，PR 開著是因為在等人審。
- **按角色分的 reviewer agent**（[38:44](https://www.youtube.com/watch?v=am_oeAoUhew&t=2324s)）：審查意見按角色（前端架構、可靠性、擴展性）分桶，每個角色一個 reviewer agent，每次 push 觸發，只回報 P2 以上的問題。
- **只靠每週人工清理撐不住規模**：他 2026 年 2 月的[原文](https://openai.com/index/harness-engineering/)寫，團隊曾每週五花 20% 工時手動清 slop，後來改由背景 Codex 任務定期掃描偏離、開小型重構 PR，多數一分鐘內審完並自動合併（單一團隊自述）。照搬時別只留每週一天的人工整理。
- **回饋不必全收**：實作 agent 可以 acknowledge、defer 或 reject 任何回饋（[29:21](https://www.youtube.com/watch?v=am_oeAoUhew&t=1761s)）。要求每則留言都處理會壓垮它。

## 問答裡的幾個判斷

- **怎麼開始**（[30:28](https://www.youtube.com/watch?v=am_oeAoUhew&t=1828s)）：先讓 agent 替既有行為補測試；再看自己的時間花在哪（寫碼、等測試、等人審、CI 慢、flaky test），逐項自動化。
- **計畫**（[40:32](https://www.youtube.com/watch?v=am_oeAoUhew&t=2432s)）：他不用 plan mode，期望丟 ticket 就能做完。沒讀就核准的計畫等於把一堆不一定想要的指示寫死。真的要用計畫，就把計畫單獨開成一個 PR，人逐行審、核准後才開工。
- **token 去向**：他估規劃與 ticket／文件、實作、CI 中執行的工作大約各占三分之一。
- **LLM as fuzzy compiler**（[42:11](https://www.youtube.com/watch?v=am_oeAoUhew&t=2531s)）：規格、文件、測試、審查標準是限制與最佳化 pass，決定哪些產出可接受；不同模型像不同的 compiler backend。
- **寫碼以外**：artifact 層級的 QA 與 smoke test 起初很弱，因為 agent 沒有下載、啟動、檢查建置產物的文件與工具。每碰到生命週期的新一段（使用者回饋分流、值班、production log 的 PII、客服 runbook），都要先補工具、流程文件與驗收條件。

## 強度與限制

- 講者演講當時是 OpenAI 員工，工作流程建在 Codex 上；「模型已和人同等」「程式碼免費」是立場宣示，沒有數據。他現職是 Google Cloud 的 Principal Engineer（[本人網站](https://hyperbo.la/contact/)，2026-12-24 查），後來的文章不宜當成 OpenAI 立場。
- 「模型夠好」要連同他後來的限定一起讀：2026-09-12 的[文章](https://hyperbo.la/w/aligned-to-whom/)說，他從來不滿意模型寫軟體的預設行為，靠 agent 產出維持長期一致性是 "a very unsolved problem"（本人意見，非量測）。
- 全部做法來自單一小團隊的自述，沒有前後比數字；slop「一直減少」是口述印象。
- 演講外有自報的產量數字：他 2026-03-13 的[文章](https://hyperbo.la/w/agents-agents-agents/)寫，每人每天 3–5 個 PR 是沒用 Symphony（從 ticket 自動派工給 agent 的 orchestrator）時的產量，用了之後約每人每週 75 個；[OpenAI](https://openai.com/index/open-source-codex-orchestration-symphony/) 也說部分團隊前三週合入的 PR 增加 500%。兩者都只算 PR 數，沒有品質或 revert 率。
- 750 個套件、5 到 10 個 skill、每人每天三到五個 PR 都是自報。
- 勿引用：主持人介紹他每天花超過 a billion output tokens、「over $1,000」，是主持人的口頭估算。
- 勿引用：token 三等分是他當場的粗估，用詞是 probably。
- 「第一方 harness 受益於 post-training」他自己標為個人信念。
- 提到的模型版本、Codex 的 compaction 能力都是 2026 年 4 月的狀態。

## 相關頁面

- [[Agent-Harness-Engineering-框架綜述]]：收錄同一位講者同年 2 月發表的原文，本場是那篇文章的口頭版加問答。
- [[Dex-Horthy-軟體工廠為何失敗與訓練訊號的缺口]]：反例。Horthy 的投影片把本場的三句公理列為要反駁的敘事；兩人都引用「實驗室在自家 harness 裡訓練模型」，Horthy 由此推出 harness 補不了訓練沒教的東西。
- [[Lauren-Tan-把糾正寫進程式庫]]：支持。同樣主張把每次糾正變成程式庫裡的確定性檢查，可和 Garbage Collection Day 對照。
- 跨場對照見 [[AI-Engineer-演講精華-harness-engineering-與長時-agent]]。
