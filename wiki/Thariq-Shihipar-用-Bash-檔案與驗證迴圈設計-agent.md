---
title: Thariq Shihipar 用 Bash 檔案與驗證迴圈設計 agent
description: Claude Agent SDK 工作坊：拿 Claude Code 的 harness 做非寫碼 agent，取捨工具、Bash 與產碼，先做原型並用規則驗證
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/TqC1qOfiVcQ-claude-agent-sdk-workshop
published: 2026-01-06
parent: "[[wiki/01.index]]"
tags:
  - claude-code
  - agent-framework
---

# Thariq Shihipar 用 Bash 檔案與驗證迴圈設計 agent

做一個處理試算表或信件的 agent，為什麼要給它 Bash 和檔案系統？Anthropic 的 Thariq Shihipar 在 [[AI-Engineer-Shihipar-Claude-Agent-SDK-Workshop]] 用近兩小時回答這題。這是 AI Engineer Code 2025（2025-11-19 至 22）的工作坊，影片 2026-01-06 上架；前半講設計原則、中段帶聽眾設計試算表 agent、後段現場用 PokéAPI 做原型。SDK 的功能與示範用的模型都是當時的狀態。

## SDK 是包好的 Claude Code harness

Anthropic 內部做 agent 時一再重蓋同一批元件：工具迴圈、prompt、檔案系統、skill、sub-agent、web search、compaction、hook、memory。Claude Agent SDK 把 Claude Code 的這套 harness 打包出來（[3:56](https://www.youtube.com/watch?v=TqC1qOfiVcQ&t=236s)）。他說做成這樣的原因是 Claude Code 一推出，財務、資料科學、行銷的人也拿去用，團隊自己做非寫碼 agent 時也總是回到它（[6:55](https://www.youtube.com/watch?v=TqC1qOfiVcQ&t=415s)）。

代價他講得很直接：這種 agent 需要 Bash 與檔案系統，得跑在本機或容器裡，沙箱、託管與效能的負擔都比一次無狀態的模型請求重（[8:36](https://www.youtube.com/watch?v=TqC1qOfiVcQ&t=516s)）。他也說這是 Anthropic 有主見的做法，不是用 API 做 agent 的唯一方式。截至 2026-12-24，不想自己營運的人可改用由 Anthropic 託管迴圈的 Managed Agents（[官方文件](https://code.claude.com/docs/en/agent-sdk/hosting.md)）。

## Bash 是第一個 code mode

[15:53 起](https://www.youtube.com/watch?v=TqC1qOfiVcQ&t=953s)。他把 Bash 看成最早的 code mode：把工具結果存成檔案、把記憶寫進檔案、臨時產生腳本再執行、把既有軟體（他舉 FFmpeg、LibreOffice）串起來。信件 agent 的例子：問「這週叫車花了多少」，只有搜尋工具時模型搜出一大批信後只能自己讀、自己算，投影片把這種情況畫成算出一個幻覺總額；有 Bash 就能把結果存檔、grep 出金額、加總，還能帶著行號回頭核對每筆金額對應什麼（[17:31](https://www.youtube.com/watch?v=TqC1qOfiVcQ&t=1051s)）。

三種執行介面的取捨（[25:12](https://www.youtube.com/watch?v=TqC1qOfiVcQ&t=1512s)）：

| 介面 | 優點 | 代價 | 適用 |
|---|---|---|---|
| 結構化工具 | 可靠、可控，錯誤與重試少 | 工具一多就吃 context，彼此難組合 | 原子動作，尤其難以復原的，例如寄信、經核准的寫檔 |
| Bash | 可組合，起始 context 少 | 要先探索指令怎麼用，多幾步延遲 | 搜尋、lint、操作既有 CLI、用檔案當記憶 |
| 產生程式碼 | 邏輯彈性最大，可串多個 API | 可能要 lint 或編譯，較慢，API 要設計好 | 資料分析、deep research、結構化擷取 |

他把 skill 也歸在同一條線上：skill 就是 agent 可以 cd 進去讀的資料夾，是分段揭露 context 的一種形式；怎麼切 skill 當時還在摸索，他說 skill 才發表兩週左右，不會假裝知道所有最佳做法（[33:05](https://www.youtube.com/watch?v=TqC1qOfiVcQ&t=1985s)）。

## 迴圈：找脈絡、動手、驗證

[22:25](https://www.youtube.com/watch?v=TqC1qOfiVcQ&t=1345s)。三步是 gather context、take action、verify work。他最常重複的建議是反覆讀 transcript，看 agent 為什麼走那條路（[21:50](https://www.youtube.com/watch?v=TqC1qOfiVcQ&t=1310s)）。

- **能不能驗證，決定適不適合做成 agent**。程式碼可以 lint、編譯、執行；deep research 難驗證得多。
- **先用規則，再用模型**（[1:07:51](https://www.youtube.com/watch?v=TqC1qOfiVcQ&t=4071s)）。Claude Code 的例子是沒讀過檔案就要寫入時直接擋下，回一句「先讀這個檔」（[1:08:31](https://www.youtube.com/watch?v=TqC1qOfiVcQ&t=4111s)）。**已被取代（2026-12-24）**：這道規則不再對所有模型強制。Opus 4.6、Haiku 4.5 與更舊的模型仍必須先讀；其他模型在讀該檔不需權限提示時可直接覆寫，notebook 與只讀到部分內容的檔案除外（[工具文件](https://code.claude.com/docs/en/tools-reference.md#write-tool-behavior)；官方文件一手、未實測）。想保證先讀再寫，要自己用 hook 擋。需要第二個 agent 審查時，開新的 context 做對抗式檢查，不要 fork 原本的對話（[1:09:15](https://www.youtube.com/watch?v=TqC1qOfiVcQ&t=4155s)）。
- **驗證放在每一步**（[1:21:21](https://www.youtube.com/watch?v=TqC1qOfiVcQ&t=4881s)）。工具收到過大的請求就丟錯誤並告訴模型拆小，模型會讀錯誤訊息再試。這是便宜的規則檢查，不宜做成每次工具呼叫都請另一個模型審查：Anthropic 2026-12-08 的測試裡，那樣做讓每張客服工單成本多約 89%，正確率沒有提升，建議改在完成時檢查（[文章](https://claude.dev/blog/unhobbling-agent-harnesses/)；廠商自測，數字不可外推）。
- **Hook 補確定性**（[1:47:05](https://www.youtube.com/watch?v=TqC1qOfiVcQ&t=6425s)）。每次操作後驗證試算表；把使用者在 agent 工作期間做的修改插回 context；agent 沒寫腳本、沒讀資料就想憑記憶回答時，用 hook 退回去（[1:49:57](https://www.youtube.com/watch?v=TqC1qOfiVcQ&t=6597s)）。

## 試算表 agent 練習

[53:43 起](https://www.youtube.com/watch?v=TqC1qOfiVcQ&t=3223s)。「2026 年營收多少」要同時對上年份欄與營收欄，只給通用搜尋工具不夠。可行的介面有儲存格範圍（如 `B3:B5`）、SQL、XML；把類似 CSV 的資料轉成 SQLite，就是把陌生問題換成模型本來就會的介面。讀與寫盡量用同一套抽象。

context 的處理：不要整張表塞進去，先給一小塊，讓 agent 搜尋、換分頁、邊做邊記筆記；長輸出寫進檔案，工具只回路徑；大範圍搜尋或各分頁摘要交給 sub-agent，只收結果。可逆性也是設計項目：程式碼有版本紀錄可退，試算表產品要自己做 checkpoint 與還原。

## 安全：多層防線

[13:14](https://www.youtube.com/watch?v=TqC1qOfiVcQ&t=794s)。他稱為 Swiss cheese defense：模型本身的對齊、harness 的權限與 prompt（Bash 指令先過 AST parser）、沙箱對網路與檔案系統的限制，再加上別讓 agent 跑在放有正式環境密鑰的機器上。資料庫存取用有範圍、臨時的 API key，後端再檢查一次；擔心外洩時可在中間放 proxy 代入憑證（[47:05](https://www.youtube.com/watch?v=TqC1qOfiVcQ&t=2825s)）。

## 先在 Claude Code 做原型

[1:23:33 起](https://www.youtube.com/watch?v=TqC1qOfiVcQ&t=5013s)。做法是給 Claude Code 幾支腳本或函式庫、一份 `CLAUDE.md`，直接叫它做事，觀察它怎麼搜尋、怎麼失敗，把力氣留給領域問題。他的原話是 agent 最後應該很簡單，但 "simple is not the same as easy"。

現場示範用他請 agent 產生的 PokéAPI TypeScript 函式庫：

- **一個工具查一筆的版本**：用 Messages API 加個別定義的工具，問「第二世代的水系寶可夢」時模型一隻一隻查。
- **Claude Code 版本先翻車**：第一次直接憑記憶回答，說有 20 隻；他當場說 "I think it just knows"（[1:34:49](https://www.youtube.com/watch?v=TqC1qOfiVcQ&t=5689s)）。閱讀頁的畫面描述指出清單上只看得到 18 個名字。之後它寫腳本逐一抓編號 152 到 251，篩出 18 隻。
- **Venusaur 組隊**：在 Smogon 的文字資料裡搜尋 Venusaur 得到 203 行結果，寫了一支 191 行的 TypeScript 腳本算隊友推薦。

他把第一次翻車歸因於專案指示寫得不夠，並說明搬到正式環境時保留有用的指示與腳本，再加一個很小的 SDK 進入點。示範的 `agent.ts` 用 Sonnet 4.5，並掛一個 hook 檢查腳本只能寫進指定資料夾。

搬家時有一個落差：SDK 預設只帶涵蓋工具呼叫的最小 system prompt，不含 Claude Code 的安全指示。要和原型一致，得把 `systemPrompt` 設成 `claude_code` preset；非寫碼 agent 官方建議自己寫，並補回需要的工具與安全指示（[官方文件](https://code.claude.com/docs/en/agent-sdk/modifying-system-prompts.md)，2026-12-24 查閱）。

## 強度與限制

- **利益關係**：講者是 Anthropic 員工，教的是自家 SDK；「Bash 是最強的 agent 工具」是他明說的個人主張。
- **沒有評測**：全場是設計原則與現場示範，沒有任務成功率或成本數據。他自己多次說設計 agent 迴圈比較像一門手藝，要靠讀 transcript 累積直覺。
- **示範不完整**：寶可夢示範中 agent 沒照預期使用他準備的函式庫；20 與 18 的落差來自閱讀頁對畫面的描述，講者當場只說「大致正確」。
- **他留下的未解問題**：跨 agent 重用、每位使用者一個容器的架構、skill 的長期組織方式；另提醒 agent 可能很貴，計價與用量要一開始就納入產品設計。
- **可能過時的類別**：2025 年 11 月的工作坊，SDK 的元件與 hook 事件清單、示範用的模型、skill 的最佳做法、對大型程式庫語意搜尋的看法（他當時說比 grep 脆弱，模型也沒有針對它訓練）都可能已變，以官方文件為準。2026-12-24 查到的現況（皆為官方文件）：
  - 示範用的 Sonnet 4.5 已於 2026-11-30 在 Anthropic 自家平台退役，照抄示範會失敗，要先換模型；Amazon Bedrock 仍可用（[退役表](https://platform.claude.com/docs/en/about-claude/model-deprecations.md)）。
  - hook 事件比演講投影片列的十種多，但多出來的大多只有 TypeScript SDK 支援；Python 的 `SessionStart` 與 `SessionEnd` 只能寫在 settings 檔（[hook 表](https://code.claude.com/docs/en/agent-sdk/hooks.md#available-hooks)）。
  - 大型程式庫可裝 code intelligence plugin，用 language server 找定義與引用；既有的程式碼搜尋或 RAG 索引，官方建議包成 MCP 工具（[文件](https://code.claude.com/docs/en/large-codebases.md)，沒有附效果數據）。

## 相關頁面

- 同一位講者後來的 [[Thariq-Shihipar-用-Fable-前先鬆綁模型並找出未知]] 是模型換代後的續篇，談舊 prompt 與範例反而綁住模型。
- 跨場對照見 [[AI-Engineer-演講精華-skill-與-Claude-Code-的設計]]。
- [[Philipp-Schmid-刪掉九成-harness-反而更好]]：反例與修正。Schmid 一年後的投影片數據顯示純 Bash 是四套 harness 裡最貴、cache hit 最低的一套，「Bash is all you need」要連成本一起量。
- [Claude Code Code Mode](https://code.claude.com/docs/en/code-mode)：延伸。Shihipar 把 Bash 稱為第一個 code mode；這是 Claude Code 後來的實驗功能，讓模型寫 JavaScript 一次串多個工具呼叫。
- [[Claude-Code-Hook-能力邊界]]：補充。這場把 hook 當成確定性驗證與插入 context 的位置，該頁說明各種 hook type 實際能回傳什麼。
