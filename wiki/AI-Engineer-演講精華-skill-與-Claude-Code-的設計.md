---
title: AI Engineer 演講精華：skill 與 Claude Code 的設計
description: 綜合 2025 年中到 2026 年中六場演講，對照薄 harness 與 Bash、skill 的定義與寫法、嚴格要求放在哪一層，以及模型換代後哪些說法被修正
created: 2026-12-22
updated: 2026-12-24
source: https://www.youtube.com/@aiDotEngineer/videos
parent: "[[wiki/01.index]]"
tags:
  - skill
  - claude-code
  - coding-agent
---

# AI Engineer 演講精華：skill 與 Claude Code 的設計

Claude Code 為什麼做得這麼薄？skill 該怎麼寫、由誰觸發？這六場是 AI Engineer 頻道的長青熱門演講，發表時間從 2025 年 6 月的 World's Fair、2025 年 11 月的 Code Summit，到 2026 年 6 月底的 World's Fair，前後約一年。四場的講者來自 Anthropic，一場是 skill repo 作者，一場是第三方的拆解。六場沒有共同的實驗，多數主張也沒有量測；以下的跨場判讀是本頁推論，未經實測。年份較早的場次，產品細節以各深讀頁的「強度與限制」為準。

| 場次 | 發表 | 主要問題 | 留下的可檢查材料或做法 |
|---|---|---|---|
| [[Boris-Cherny-讓-Claude-Code-保持簡單通用的理由]] | 2025-06 | 模型進步比產品快，產品該做多少 | 終端機起步的理由、`claude -p` 接 pipe、先規劃再寫、給迭代目標的五種用法 |
| [[Barry-Zhang-與-Mahesh-Murag-把領域專長包成-skill]] | 2025-11 | 每個領域都要重做 agent 嗎 | skill 的三層載入、腳本當工具、和 MCP 的分工、評測／版本／相依三項待辦 |
| [[Thariq-Shihipar-用-Bash-檔案與驗證迴圈設計-agent]] | 2025-11 | 非寫碼 agent 為什麼也要 Bash 與檔案系統 | 工具／Bash／產碼的取捨表、找脈絡—動手—驗證迴圈、先在 Claude Code 做原型 |
| [[Jared-Zoneraich-從外部拆解-Claude-Code-的迴圈與工具]] | 2025-11 | 從外部看，Claude Code 靠什麼變好用 | 各工具存在的理由、彈性迴圈配嚴格工具、四種 eval；屬第三方推測 |
| [[Matt-Pocock-用四項清單檢查-agent-skill]] | 2026 年中 | 一個 skill 好不好怎麼判斷 | trigger、structure、steering、pruning 四項清單 |
| [[Thariq-Shihipar-用-Fable-前先鬆綁模型並找出未知]] | 2026 年中 | 模型換代後，人和 prompt 要改什麼 | system prompt 三階段、六種找出未知的做法 |

## 薄 harness：一年間同一條線越走越遠

四場 2025 年的演講講的是同一個方向，用詞一場比一場絕對：

- **Cherny（2025-06）**：產品刻意不做決定，理由是不知道正確的 UX；引 The Bitter Lesson，認為越通用的東西越容易贏。
- **Zhang 與 Murag（2025-11）**：核心 scaffolding 可以薄到只剩 bash 與檔案系統，程式碼是通往數位世界的通用介面。
- **Shihipar（2025-11）**：Bash 是第一個 code mode，也是他眼中最強的 agent 工具；SDK 就是把 Claude Code 的 harness 包出來。
- **Zoneraich（2025-11）**：從外部得出相同的讀法，「less scaffolding, more model」，工具留五到十個就好。

到 2026 年，Shihipar 說 Claude Code 團隊拿掉了 80% 的 system prompt，連範例都不放，因為範例會框住新模型（說的是 Claude Code 的 system prompt，不是所有 prompt，見文末第 7 步）。這讓 Zoneraich 在 2025 年依外流 prompt 描述的那些行為指示成為歷史快照：他當時整理的是「prompt 裡寫了什麼」，半年多後 Anthropic 的講者說的是「大部分拿掉了」。兩者不矛盾，但引用前者時要標明年份。

本頁推論：這條線有兩個容易被略過的但書。第一，薄的是 prompt 與流程控制，權限與沙箱沒有變薄；Shihipar 的多層防線與 Zoneraich「最複雜的程式碼在沙箱與權限」的觀察指向同一處。第二，「Bash 就夠了」沒有任何一場附成本或正確率數據；既有頁 [[Philipp-Schmid-刪掉九成-harness-反而更好]] 的投影片數據顯示純 Bash 在他的測試裡反而最貴，可當反例。

這個反例也不能單獨引用，划不划算要看模型與任務，得自己重測。[arXiv 2609.11999](https://arxiv.org/abs/2609.11999) 用 Opus 4.8 與 GPT-5.5 做企業任務，純 Bash 比預先定義的工具分數高，總 token 少 19–72%；[arXiv 2609.20804](https://arxiv.org/abs/2609.20804) 發現擅長 Bash 的模型只用 Bash 成本低得多，較不擅長的模型則仍受益於預先定義的工具（兩篇都是 preprint，只核對摘要）。

## Skill：從「是什麼」到「誰來叫」

2025 年 11 月的三場都提到 skill，當時它才發表幾週（Zhang 與 Murag 說五週，Shihipar 在同一場活動的工作坊說兩週左右，兩個口述數字不一致）。三場的說法互相對得上：skill 是 agent 可以讀進來的資料夾，metadata 先進 context，`SKILL.md` 與其餘檔案按需載入。Zhang 與 Murag 的願景是執行時從數百到數千個 skill 裡挑。2026-12-24 的現況是裝得多有代價：Claude Code 的 skill 清單預算預設是 context window 的 1%，超出時從最少叫用的 skill 開始拿掉描述，模型就少了比對用的關鍵字，冷門 skill 會更難自動觸發（[官方文件](https://code.claude.com/docs/en/skills#skill-descriptions-are-cut-short)，預算可調）。

觸發是這個願景最早露出的裂縫：

| 場次 | 對「模型自己挑 skill」的說法 |
|---|---|
| Zhang 與 Murag（2025-11） | 設計前提；「有沒有在對的時機載入」的評測工具列為待辦 |
| Zoneraich（2025-11） | 聽眾回報把 `CLAUDE.md` 拆成 skill 後沒被叫用；他自己也多半手動叫 |
| Shihipar（2025-11） | 怎麼切 skill 還在摸索，不假裝知道最佳做法 |
| Pocock（2026-06） | 每個 model-invoked skill 都加重 context load，模型也可能不跟指標走；他偏好 user-invoked，藉此避開觸發評測 |

Pocock 的清單補的正是 2025 年沒人講的部分：`SKILL.md` 裡面怎麼分 steps 與 reference、分支才用的資料怎麼藏到外部檔、怎麼刪。他的 context pointer 和 Zhang 與 Murag 的分段載入是同一個機制，差別在 Pocock 把它往下用到 skill 內部的每條分支。

本頁推論：兩種觸發方式適用的場合不同。開發者自己用、流程固定的 skill，手動叫用最省事；要給不知道有哪些 skill 的人用，或要無人值守執行，就躲不掉觸發評測。這點在既有頁 [[Philipp-Schmid-別在沒有-evals-前上線-skill]] 有較完整的做法。

## 嚴格的要求放在哪一層

六場對「哪些事不能只靠模型自覺」的答案可以排成一張表：

| 要求 | 放的位置 | 出處 |
|---|---|---|
| 做完的標準 | agent 自己能跑的測試、截圖、lint | Cherny、Shihipar |
| 不可違反的規則 | 工具內的確定性檢查與 hook，例如演講當時 Claude Code 沒讀檔就不准寫。2026-12-24 的現況：只有 Opus 4.6、Haiku 4.5 與更舊的模型一律強制，其他模型在讀該檔不需權限提示時可直接覆寫（[工具文件](https://code.claude.com/docs/en/tools-reference#write-tool-behavior)，未實測） | Shihipar |
| 固定順序或固定格式的產出 | 包成一個可單獨測試、可管版本的工具 | Zoneraich |
| 每次都要一樣的程序 | 存進 skill 的腳本，不讓模型每次重寫 | Zhang 與 Murag |
| 行為偏好 | prompt 或 skill 裡的 leading words | Pocock；Zoneraich 觀察到 to-do 規則也只靠 prompt |
| 人有沒有看懂 | implementation notes 與合併前的測驗 | Shihipar（2026） |

分歧在審查：Shihipar 把規則式檢查排在模型審查之前，要用第二個 agent 時開全新的 context；Zoneraich 的 email 範例用 LLM judge 打分，閱讀頁的畫面描述指出其中一筆判定可疑（三個部分都在，仍被判不過）。本頁推論：能寫成規則的先寫成規則，LLM judge 留給寫不成規則的部分，並抽查它的判定。

## 動工前要問多少：2025 與 2026 的差別

- Cherny 在 2025 年 6 月發表 Plan mode，把「先提計畫、等核准」做成功能。2026-12-24 的現況：核准前不保證檔案沒動過，plan mode 通常只擋檔案編輯工具，規劃時跑的 shell 指令仍可能改檔（[官方文件](https://code.claude.com/docs/en/permission-modes#analyze-before-you-edit-with-plan-mode)，未實測）。
- Shihipar 在 2025 年 11 月提醒，在找脈絡與動手之間插入規劃會增加延遲，不是每個任務都需要。
- Pocock 在 2026 年 6 月說他試過的每一種 plan mode 都問得太少，agent 看得到終點就急著寫計畫；他把追問拆成獨立的 skill。
- Shihipar 在 2026 年的演講說，提問工具的表現隨模型一代一代變強，新模型可以做出嵌著問題的 HTML 報告；他的六種做法裡前四種（blind spot pass、prototype、interview、reference）都用在動工前。

本頁推論：一年間的移動方向是「核准計畫」不夠，要讓 agent 先把人沒想到的決定問出來。Pocock 靠拆 skill 逼它問，Shihipar 靠新模型的能力加一句指示；兩種做法可以並用，但都沒有成效數據。

## 可以拿來用的做法順序

1. 先用現成的 coding agent 做原型：給幾支腳本與一份指示檔，直接交辦，反覆讀 transcript 看它怎麼走（Shihipar）。
2. 每類工作先定出 agent 自己能跑的檢查；能寫成規則的檢查放進工具或 hook（Cherny、Shihipar）。
3. 看到 agent 重複寫同一支腳本或重複被教同一套程序，就收成 skill：腳本存進資料夾，`SKILL.md` 分 steps 與 reference（Zhang 與 Murag、Pocock）。
4. 逐個 skill 決定由誰觸發；沒有觸發評測之前，流程型的 skill 先手動叫（Pocock、Zoneraich 的現場問答）。2025 年還是待辦的觸發評測，2026-12-24 已有官方工具：放在 plugin 裡的 skill 可用 [`claude plugin eval`](https://code.claude.com/docs/en/plugin-evals) 測該觸發與不該觸發的題目，並和沒裝 plugin 的基準比較（官方文件，未實測；每次執行都算用量）。
5. 必須固定順序或格式的產出包成工具，單獨測；其餘交給迴圈探索（Zoneraich）。
6. 動工前做一次盲點掃描或訪談；執行中要求記下偏離計畫的決定；合併前確認自己講得出改了什麼（Shihipar 2026）。
7. 每次換模型，回頭刪 prompt 與 skill 裡的範例、禁令與 no-op，再用自己的任務確認沒退步（Shihipar 2026、Pocock）。用來固定輸出格式、語氣或結構的範例先別刪，Anthropic 的[通用指南](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)仍建議放 3 到 5 個（2026-12-24 查閱，官方一手）。

這是本頁依六場整理的建議順序，未經實測。

## 相鄰主題

同一批的其他綜合頁：harness 該怎麼做、長時間執行怎麼撐，見 [[AI-Engineer-演講精華-harness-engineering-與長時-agent]]；MCP 這一側的設計見 [[AI-Engineer-演講精華-MCP-與-agent-平台]]，可接本頁「MCP 管連線、skill 管專長」的分工；動工前的規格與規劃見 [[AI-Engineer-演講精華-規格-規劃與軟體基本功]]。

既有頁：模型變強後哪些 prompt 與護欄該刪、哪些要加回，見 [[AI-Engineer-演講精華-模型變強後的-harness-與提示]]，是本頁第一節在 2026 年下半的後續；skill 與 agent 的評測做法見 [[AI-Engineer-演講精華-Agent-與-Skill-的-Evals-工程]]，補本頁「觸發評測」與「刪 no-op 後怎麼驗」兩處缺口；Anthropic 對 `CLAUDE.md` 與 system prompt 精簡的文章版查證見 [[Claude-5-世代的指示精簡原則]]。
