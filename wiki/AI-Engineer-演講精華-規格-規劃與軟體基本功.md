---
title: AI Engineer 演講精華：規格、規劃與軟體基本功
description: 綜合 2025 年中到 2026 年春的六場演講，對照「規格」一詞的三種用法、context 門檻與三階段流程的幾個版本，以及人該審哪一份文件
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://www.youtube.com/@aiDotEngineer/videos
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - context-engineering
---

# AI Engineer 演講精華：規格、規劃與軟體基本功

讓 agent 動手之前，人要先寫下什麼、審什麼？這六場是 AI Engineer 頻道的長青熱門演講，橫跨三個場次：2025 年 6 月的 World's Fair（Grove）、2025 年 11 月的 Code Summit（Horthy、Nations）、2026 年 4 月的 Europe（Pocock 兩場、O'Leary）。講者提到的模型、context 大小與工具功能都是演講當時的狀態。五位講者裡，Grove 用自家公司的文件當範例，Horthy 與 O'Leary 各自介紹自家工具，Pocock 以教學為業並示範自己的 skill，Nations 講的是自己團隊的遷移。六場都沒有對照實驗；以下的跨場判讀是本頁推論，未經實測。

| 場次 | 主要問題 | 留下的可檢查材料或做法 |
|---|---|---|
| [[Sean-Grove-規格才是該留下的原始碼]]（2025-06） | prompt 用完就丟，意圖留在哪裡 | 條款配挑戰題的 Model Spec、grader 評分再訓練的流程、把 type checker 與 linter 指向規格的構想 |
| [[Dex-Horthy-用刻意壓縮-context-在既有程式庫解難題]]（2025-11） | agent 在既有大程式庫只產出重工 | context 約 40% 的警戒線、research／plan／implement、含程式片段的計畫、一個失敗案例 |
| [[Jake-Nations-產碼無限快之後的理解落差]]（2025-11） | 出貨的程式碼自己都解釋不了 | easy 與 simple、essential 與 accidental 的區分；先手做一次再讓 AI 接手的授權遷移 |
| [[Matt-Pocock-軟體基本功在-AI-寫碼時更重要]]（2026-04） | 只改規格重新產碼，程式碼越來越差 | 五個做法各對一本老書：問答對齊、共同語言、TDD、深模組、介面歸人 |
| [[Matt-Pocock-從點子到-AFK-實作的完整工作流]]（2026-04） | 模糊需求怎麼變成可無人值守的工作 | grill-me、PRD、垂直切片 issue、AFK 迴圈、新 context 的 review、人工 QA |
| [[Brendan-OLeary-先審研究與計畫再讓-agent-寫碼]]（2026-04） | 說不出自己交出去什麼、留下什麼 | context 的四種處理、三階段加 rollback、模式與指示檔與 skill 的分層 |

## 「規格」在十個月內被用成三個意思

依時間排：

1. **Grove（2025-06）**：規格是原始碼，程式碼是它的有損投影。該保留、該版控的是寫明意圖與價值的那份文件。
2. **Horthy（2025-11）**：他說 spec-driven development 這個詞壞了，壞的是詞，想法還在。它同時被拿來指寫更好的 prompt、寫 PRD、甚至函式庫的文件。他拿掉了原本放在開頭的 Grove 投影片，理由是聽眾把重點放到「忘掉程式碼、只管 Markdown」。同場的 Nations 則說叫 context compression、context engineering 或 spec-driven development 都行。
3. **Pocock（2026-04）**：把「寫規格、產碼、出問題只改規格、不看程式碼」叫 specs-to-code 並明確反對，理由是他照做的結果一次比一次差。

本頁推論：Grove 與 Pocock 的直接衝突比表面小。Grove 全場的實例是模型行為規格，每個條款配了挑戰題，還有 grader 評分；他沒有示範從功能規格產出應用程式。Pocock 批評的做法缺的正是回饋：沒有人看程式碼，也沒有測試擋住設計變差。兩人都要求「意圖要寫下來並且可檢驗」，差在 Pocock 另外主張程式碼本身的結構會決定下一次 agent 做得好不好，這一點 Grove 沒有處理。

真正的分歧在文件的壽命：

| 講者 | 文件該留多久 |
|---|---|
| Grove | 規格是耐久的、有版本的共同來源 |
| Horthy | 常駐文件是程式庫裡「謊話」最多的地方；研究要隨用隨產，只根據當下的程式碼 |
| Pocock | 做完的 PRD 關掉，不留在 repo，否則 doc rot 會誤導之後的 agent |
| O'Leary | 耐久資訊放 `AGENTS.md` 與記憶檔，但 `AGENTS.md` 只放最少的專案知識 |

本頁推論：四人談的文件不是同一類。「系統應該表現成什麼樣」的行為準則變動慢，又能配例子當測試，適合耐久保存；「這次要怎麼改這個 repo」的研究與計畫綁著某個時間點的程式碼，做完就失效。把兩類混在同一個資料夾長期保存，才會出現 Horthy 與 Pocock 描述的問題。

## 同一套流程的四個版本

context 用量的警戒線，三位講者給了三個數字：

| 講者 | 門檻 | 性質 |
|---|---|---|
| Horthy | 約 40%（以當時的 Claude Code 為例） | 自稱因模型與任務而異 |
| O'Leary | 約 50% | 閱讀頁註明未經證實 |
| Pocock | 約 100K tokens | 2026 年 4 月當時的個人工作門檻；他認為 1M 的 context 只是多給了一段 dumb zone。他的 skills repo 在同年 8 月已調為[約 150k](https://github.com/mattpocock/skills/blob/main/CHANGELOG.md)，仍沒有測試條件 |

三個數字都是經驗值，單位也不同（比例與絕對 token 數），不能互相換算。共同的操作是盯著用量、任務切小、走偏就開新 session。重開的方式有分歧：Horthy 與 O'Leary 先把有用的結論壓成文件再帶進新 session，O'Leary 還要求人先審那份摘要；Pocock 寧可整個清掉，讓每次的起點一樣。Pocock 這一點**已被取代（2026-12-24）**：他現在建議從訪談到拆 ticket 都留在同一個 context，每張 ticket 之間才 `/clear`；換階段時先考慮繼續、`/clear`、`/handoff`、subagent，都不適用就 `/compact`，因為清掉仍有關的 context 會失去決策理由（[PHASE-BOUNDARIES](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/PHASE-BOUNDARIES.md)；個人做法，無對照數據）。本頁推論：三人的分歧因此變小。

2026-12-24 的現況：Horthy 的 40% 是以約 20 萬 token 以下的視窗講的，現在 Claude Code 多數現行模型是 1M 視窗、預設接近 [400K](https://code.claude.com/docs/en/model-config#compaction-near-400k-on-a-1m-model) 才自動壓縮。查不到 40% 或 50% 在這種視窗上的量測，不要直接換算；官方已把「積極管理 context」列為可以放下的習慣，但換任務時 `/clear` [仍值得做](https://code.claude.com/docs/en/best-practices#what-you-can-stop-doing)（廠商建議，未附量測）。

流程本身：

| | Horthy | Nations | O'Leary | Pocock |
|---|---|---|---|---|
| 動工前的文件 | research.md、plan.md | 研究文件、實作計畫 | 研究文件、plan file | 問答紀錄、PRD、issue |
| 計畫的細度 | 檔名、行號、程式片段 | 函式簽名、型別、資料流，細到新人能照做 | 檔案、步驟、測試指令、rollback；程式片段可有可無 | PRD 刻意不放檔案路徑與程式片段 |
| 人審什麼 | 研究與計畫；程式碼仍全審 | 研究（對照真實系統）與計畫；實作只查是否符合計畫 | 研究、計畫，再用本機 Git 當第一輪 review | 問答當下逐題決定、切片的拆法、最後的人工 QA；PRD 不讀 |
| 特有的一步 | subagent 只用來隔離 context | 流程跑不動時先手做一次 | 研究用不能寫檔的模式；實作可換便宜模型 | TDD、新 context 的自動 review、平行化 |

O'Leary 的版本是 Horthy 的直接延伸：他明說借用，再加上唯讀模式、rollback 與模型分級。Nations 與 Horthy 在同一場會議先後上台，結構相同，Nations 補了一個 Horthy 沒講的前提：三階段是在團隊手動遷移過一次之後才跑得動的。

Pocock 的版本差異最大。Horthy 的計畫越寫越細，細到放程式片段，為的是讀完就能預測會改什麼；Pocock 的 PRD 連檔案路徑都不放，也不讀。本頁推論：這來自兩份文件的角色不同。Horthy 的 plan 是 agent 直接照著執行的稿子，審它等於預審程式碼；Pocock 的 PRD 只記目的地，怎麼走交給切片後的 issue 與 TDD，品質靠測試與事後 QA 把關。Pocock 示範中 284 個測試全過、功能卻因缺資料表而壞掉，說明他的版本把風險移到了最後一關；Horthy 的版本則把風險壓在前面，代價是人每次要讀幾百行計畫（他後來改審較短的設計文件，見下節「後來的修正」）。哪一種划算，六場都沒有數據。

## 人要保住的是對系統的理解

六場在這一點上方向一致，用的詞不同：

- **Grove**：程式碼只占工程師價值的一到兩成，其餘是把問題和意圖講清楚。
- **Horthy**：code review 最重要的用途是 mental alignment；AI 只會放大你做過或沒做的思考。
- **Nations**：AI 幾秒產出的程式碼要花幾小時到幾天才懂；一直跳過思考，連辨認危險架構的直覺都會退化。
- **Pocock**：AI 是戰術層的程式設計師，戰略層要人來；介面自己設計，實作才放手。
- **O'Leary**：agent 是博學但常自信犯錯的新人，沒交代清楚是主管的責任。

分歧在「可以不看到什麼程度」。Pocock 允許把非關鍵的深模組當 gray box，只看介面與測試，並排除金融這類功能。Nations 警告的正是不理解實作會讓判斷力退化。兩者可以並存的條件，本頁推論是 Pocock 加的那兩個限制：介面由人設計、關鍵模組不適用。Nations 的授權遷移剛好是反例類型，商業邏輯與授權邏輯沒有乾淨的介面，gray box 無從畫起。

後來的修正，Horthy 改了兩次：

- **2026 年 3 月，不再逐行審計畫**：一千行計畫約等於一千行程式碼，實作還會偏離。他改審約 200 行的設計討論與只列簽名、型別的大綱，計畫抽查，深入審查留給程式碼（[演講](https://www.youtube.com/watch?v=YwZR6tc7qYg&t=529s)；講者自述，無對照數據）。
- **2026 年 11 月，程式碼也不一定全讀**：本場說程式碼仍然全部有人審；一年後的 [[Dex-Horthy-軟體工廠的十二條做法與反-slop-宣言]] 記錄他改口，模型變強後人可能不再讀大部分程式碼，改審計畫、設計或結果，並用 expected pain 決定規劃深度。他同時說目前仍會依風險審一部分產出。

「全部有人審」本身也有出入：他 2026 年 7 月的[文章](https://github.com/humanlayer/advanced-context-engineering-for-coding-agents/blob/main/wsff.md)寫團隊從 2025 年 7 月起只看規格與 ticket，到 11 月決定重寫，沒有解釋兩種說法怎麼並存。

Pocock 在工作坊承認審查產能沒有解法，同年稍晚的 [[Matt-Pocock-的-PR-瓶頸解法]] 才給出三層 review 的做法。

## 可以拿來用的順序

1. 動工前先做一輪問答，一次一題、每題附建議答案，能從程式庫查到的讓 agent 自己查（Pocock）。答不出來的題目找懂的人進來。「一次一題」**已被取代（2026-12-24）**：Pocock 的 grilling skill 自 2026 年 8 月起改成一輪一輪問，把前提已定的題目編號後一次問完，每題仍附建議答案；想維持一次一題，在全域 `CLAUDE.md` [加一行](https://github.com/mattpocock/skills/blob/main/docs/productivity/grilling.md)即可（[CHANGELOG](https://github.com/mattpocock/skills/blob/main/CHANGELOG.md)；作者 repo 一手，未實測）。
2. 把交付內容分成兩類寫：行為與成功條件配上具體例子當測試（Grove）；這次的改法另寫成短命的計畫，做完就關（Pocock、Horthy）。
3. 進到不熟的既有程式庫時，先讓 agent 在唯讀模式或 subagent 裡做研究，產出只描述現況的文件，人對照真實系統審過再往下（Horthy、Nations、O'Leary）。
4. 研究階段就卡住時，先手做一個，把那個 PR 當後續研究的範本（Nations）。
5. 計畫或 issue 要切成垂直切片，第一片就要穿過所有層並看得到結果（Pocock）；每步寫明怎麼測，改按鈕顏色這類小改動不必走完整流程（Horthy）。
6. 實作用新的 session，只帶審過的計畫，計畫很長時改為細審設計與大綱、計畫抽查（Horthy 2026 年 3 月的修正）；盯著 context 用量，review 另開新 context（Horthy、O'Leary、Pocock）。
7. 測試通過後仍由人實際操作一次（Pocock）。把重複出現的迷路或難測之處回饋到模組邊界：介面自己設計，測試畫在介面上（Pocock）。

這是本頁依六場整理的建議順序，未經實測。

## 相鄰主題

同一批的其他綜合頁：Horthy 說想要時髦的詞可以把這套叫 harness engineering，並把它歸在 context engineering 底下，該主題見 [[AI-Engineer-演講精華-harness-engineering-與長時-agent]]；Pocock 的流程全靠 skill 承載，skill 怎麼設計見 [[AI-Engineer-演講精華-skill-與-Claude-Code-的設計]]；Horthy 開場引用的開發者生產力研究屬於 [[AI-Engineer-演講精華-生產力數據與工程師角色]]。

既有頁：[[AI-自主工作流的實證檢驗]] 盤點 spec-driven 等做法的獨立證據與 vendor 敘事的落差，可用來校正本頁六場都缺數據這件事；[[AI-Engineer-演講精華-軟體工廠的規則與代價]] 收了 Horthy 一年後的版本與其他工廠經驗；規格交給 agent 前怎麼機械地驗，見 [[Rajath-Kotyal-規格先驗再交給-agent]]。
