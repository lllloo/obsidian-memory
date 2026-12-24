---
title: Matt Pocock 從點子到 AFK 實作的完整工作流
description: 工作坊實作一條流程：grill-me 問答對齊、PRD 記下目的地、拆成垂直切片的 issue、agent 無人值守做 TDD，最後由人做 QA
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/-QFHIoCo-Ko-ai-coding-workflow
published: 2026-04-24
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - context-engineering
  - skill
---

# Matt Pocock 從點子到 AFK 實作的完整工作流

一份只寫了「加點數、等級、連續天數」的客戶需求，怎麼變成 agent 可以半夜自己做完的工作？[[AI-Engineer-Pocock-Full-Walkthrough-Workflow-for-AI-Coding]] 是 Matt Pocock 在 AI Engineer Europe 2026（2026 年 4 月）的工作坊，影片同月 24 日上架，長度一個半小時多。他在教學用的課程平台 Cadence 上現場把這條流程走一遍，工具是當時的 Claude Code 加他自己寫的幾個 skill。

## 流程建立在兩個限制上

- **Smart zone 與 dumb zone**（[3:21](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=201s)）：對話剛開始時模型判斷最好，token 越積越多就越差。他當時的個人估計是 "about 100K at the moment"（[38:14](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2294s)）。聽眾問 1M context 值不值得用滿，他的回答是 "They shipped a lot more dumb zone to you"：長 context 適合檢索，寫碼仍要留在前段（[37:53](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2273s)）。
- **模型像《Memento》的主角**：每個新 session 都從常駐指示重來。所以常駐指示要小（他說看過有人放 250k tokens），而且他寧可清掉 session 重來，不用 `/compact`，因為清掉後的起點每次都一樣（[10:40](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=640s)）。**已被取代（2026-12-24）**：他[現在的建議](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/SKILL.md)是從訪談到拆 ticket 留在同一個 context，之後每張 ticket 之間才 `/clear`。[換階段時](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/PHASE-BOUNDARIES.md)依序考慮繼續、`/clear`、`/handoff`、subagent，都不適用就用 `/compact`；階段進行中不壓縮（作者本人 repo，個人做法、無對照數據）。

示範中 Explore sub-agent 花 93.7k tokens 讀完程式庫，只把摘要交回主對話；主對話的狀態列當時顯示 24.4k。

## 白天：人在場的三步

他把工作分成人必須在場的與 AFK 的兩類，並明說規劃這段 "has to be human in the loop"（[26:33](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=1593s)）。他反對的是 specs-to-code：寫規格、產碼、有問題只改規格不看程式碼（[12:37](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=757s)）。

| 步驟 | skill | 做什麼 | 產物 |
|---|---|---|---|
| 對齊 | `/grill-me` | 一次問一題、每題附建議答案、能從程式庫查到的自己查（[16:28](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=988s)） | 一段問答紀錄 |
| 記下目的地 | `/write-a-prd` | 問題、解法、user stories、實作與測試決定、不做的範圍 | `issues/prd.md` |
| 拆工 | `/prd-to-issues` | 拆成可獨立驗證的 issue，標出誰擋誰、哪些可 AFK | 依相依順序編號的 issue 檔 |

**表中的 skill 名稱與問法已被取代（2026-12-24）**，照原名輸入後兩個會找不到：

- `/write-a-prd` 現在是 `/to-spec`，只整理已談好的內容並發佈到 issue tracker，不再訪談；`/prd-to-issues` 的工作由 `/to-tickets` 接手（[CHANGELOG](https://github.com/mattpocock/skills/blob/main/CHANGELOG.md)）。
- 有程式庫時，作者建議用 `/grill-with-docs` 取代 `/grill-me`，訪談相同，但會留下詞彙表與 ADR。拆完後每張 ticket 跑 `/implement`，或用 `/implement-spec` 平行做完整份 spec（[現行流程](https://github.com/mattpocock/skills/blob/main/skills/engineering/ask-matt/SKILL.md)）。每個 repo 第一次使用前先跑 `/setup-matt-pocock-skills`。
- 訪談改成一輪一輪問：前提已定的問題編號後一次問完，每題仍附建議答案。想維持一次一題，要在全域 `CLAUDE.md` [加一行](https://github.com/mattpocock/skills/blob/main/docs/productivity/grilling.md)。

**對齊**。示範裡 Claude 先問哪些行為給分，並提案完成一課 10 分、通過測驗 25 分、分數達 90% 再加 10 分；看影片不給分，因為放著播就能刷。後面接著問舊紀錄要不要補發、連續天數用哪個時區算。為了趕進度，他請 Claude 一次回答剩下的設計題，圖說記為 22 題。問題超出開發者能答的範圍時，要把領域專家找進同一場對話。

**PRD**。他稱它 destination document，範本要求寫明不做的範圍，並且不放檔案路徑與程式碼片段，因為很快會過時。示範產出 18 個 user story 與 12 個測試案例。他說這份 PRD "which I'm not gonna read"（[38:49](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2329s)），理由是對齊已在問答完成；但他會看 PRD 提的模組劃分。閱讀頁註明這是他個人的取捨，沒有主張每個團隊都該跳過文件審查。

**拆工**。模型習慣水平拆：先做完資料庫層，再 API，再前端，整條路要到最後一階段才第一次接起來。他要的是 Pragmatic Programmer 的 tracer bullets，也就是垂直切片（[41:57](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2517s)）。Claude 第一版把「schema 加 service」排第一，他只回一句 "The first slice is too horizontal"（[46:02](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2762s)），改完的四片裡，第一片從完成一課一路做到 dashboard 顯示點數。issue 之間標了相依，就成了一張有向無環圖，沒有相依的可以同時交給不同 agent（[50:22](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3022s)）。

## 夜班：AFK 迴圈

他把前三步叫 day shift，之後交給 night shift（[53:25](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3205s)）。

- `once.sh` 把整份 issue、最近五個 commit 與 prompt 塞進一個 Claude session。他建議先反覆跑單次版、邊看邊調 prompt，再換成迴圈。迴圈版在 Docker sandbox 裡跑，看到 NO MORE TASKS 標記就停。
- prompt 的挑工順序：嚴重 bug、開發基礎設施、tracer bullet、收尾與小改進、重構（[57:09](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3429s)）。
- 實作規定 TDD。他的觀察是模型先寫完實作再補測試時容易在測試上取巧，先寫失敗測試 "generally is a lot harder to cheat"（[1:08:08](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4088s)）。
- 自動 review 要在新的 context 做，否則 reviewer 一開工就在 dumb zone（[1:05:48](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3948s)）。他當時用 Sonnet 實作、Opus 審（[1:32:27](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5547s)）。
- 規範的給法分 push 與 pull（[1:28:17](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5297s)）：implementer 有疑問時自己去拉；reviewer 則直接把規範推給它，讓它拿程式碼對照。

平行版是他自己寫的 TypeScript 函式庫 Sandcastle（[1:29:50](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5390s)）：planner 挑出可同時做的 issue，每個 issue 在自己的 worktree 與容器裡實作，有 commit 才啟動 reviewer，最後由一個 merger agent 合併分支並修型別與測試錯誤。

## 測試全過，功能壞掉

第一片做完時 284 個測試全過，型別檢查另外抓到一個宣告錯誤並修掉。他接著以學生身分按下完成課程，頁面直接報錯：資料表 `point_events` 不存在（[1:12:12](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4332s)）。六個新測試只測 service，前端留給人工 QA。

他對 QA 的定位是 "how I impose my taste"（[1:12:46](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=4366s)）；把發想、研究、原型、QA 全部自動化的團隊，做出來的 app 在他看來缺乏品味。PRD 也不值得反覆打磨，力氣該放在 QA（[1:27:05](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5225s)）。前端這類要靠眼睛判斷的工作，他讓 agent 在用完即丟的路由做三個原型給人挑（[1:03:16](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3796s)）。

## 程式庫品質與文件壽命

"bad code bases make bad agents"（[36:48](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=2208s)）。一堆互相依賴的小檔案讓 agent 難找路，也讓人不知道測試邊界該畫在哪。他的對策是深模組：介面小、裡面功能多，測試畫在介面上。示範的 PRD 把五個操作收在一個 Gamification Service 後面，既有的 Progress Service 只呼叫它。`/improve-codebase-architecture` 在 Cadence 找到的候選包括：測驗計分 service 完全沒有測試、課程與模組重複同一段排序 SQL（約 200 行近似重複的測試可併成一套）、三處各自檢查使用者國家且規則略有不同。

做完的 PRD 他不留在 repo，直接關掉 issue。理由是 doc rot（[1:24:36](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=5076s)）：一個月後程式碼、命名甚至需求都變了，舊 PRD 會誤導之後的 agent。現場舉手調查顯示聽眾對要不要留意見不一，他也說這題沒有明確答案。

## 強度與限制

- 講者以教學為業，逐字稿提到他錄了自己的 Claude Code 課程；示範的 skill 與 Sandcastle 都是他自己的作品，Cadence 是教學用程式庫。沒有對照實驗或前後數據。
- 100K 的 smart zone 是他當時的個人工作門檻。閱讀頁寫明他承認能力會進步，數字不宜當成模型的固定性質。他後來也調高了：[skills repo](https://github.com/mattpocock/skills/blob/main/CHANGELOG.md) 在 2026 年 8 月從約 120k 改為約 150k（指當時最先進的模型），他的[術語頁](https://www.aihero.dev/ai-coding-dictionary/smart-zone)則寫 dumb zone 常從 125K–150K 開始，並註明有爭議；兩者仍是經驗值，沒有測試條件。模型名稱、context 上限、Claude Code 的指令與權限行為都是 2026 年 4 月的狀態，以官方文件為準。
- 審查產能沒有解。被問到 agent 產出多到審不完時，他說 "I don't think there's a way to avoid this"（[59:16](https://www.youtube.com/watch?v=-QFHIoCo-Ko&t=3556s)），一次做四個 issue 的迴圈也和「PR 要小而獨立」衝突。閱讀頁同樣記他沒有提出完整解法。
- grill-me 的題數（他說自己被問過四十、八十題，也有人到一百題）是口述印象，沒有紀錄可查。

## 相關頁面

- 同場演講 [[Matt-Pocock-軟體基本功在-AI-寫碼時更重要]] 是這套做法的短版論證，把每個 skill 對回一本老書。
- [[Matt-Pocock-的-PR-瓶頸解法]] 是同年稍晚的一場，接著處理本場留下的審查產能問題：把自動檢查、AI review、人工 review 排成三層，並沿用「規範只推給 reviewer」與深模組兩個做法。
- [[用測試約束-AI-產碼]] 整理 AI 寫的測試為何驗證不到東西，可對照本場「先寫失敗測試較難取巧」的經驗說法；該說法在本場沒有數據。
- 聽眾問到 Spec Kit、OpenSpec、Taskmaster 是否比 grill-me 更有結構，他的回答是工具變太快，規劃流程要自己掌握；這類工具的取捨與實測坑見 [[長跑-Agent-的目標定義與計畫工具]]。
- 跨場對照見 [[AI-Engineer-演講精華-規格-規劃與軟體基本功]]。

同講者在本批的另外兩場：[[Matt-Pocock-軟體基本功在-AI-寫碼時更重要]]（主舞台演講）、[[Matt-Pocock-用四項清單檢查-agent-skill]]（同年年中談 skill 設計）。
