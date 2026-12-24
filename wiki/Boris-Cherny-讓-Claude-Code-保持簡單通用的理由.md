---
title: Boris Cherny 讓 Claude Code 保持簡單通用的理由
description: Claude Code 作者在 2025 年中回顧程式介面的演變，說明為何從終端機起步、少加 scaffolding，並示範問答、教工具、先規劃與給迭代目標
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/Lue8K2jqfKk-claude-code-evolution-agentic-coding
published: 2025-07-05
parent: "[[wiki/01.index]]"
tags:
  - claude-code
  - coding-agent
---

# Boris Cherny 讓 Claude Code 保持簡單通用的理由

模型進步得比包著它的產品快，產品該長什麼樣子？Claude Code 的作者 Boris Cherny 在 [[AI-Engineer-Cherny-Claude-Code-and-the-Evolution-of-Agentic-Coding]] 的回答是：先不要決定。這場出自 AI Engineer World's Fair 2025（2025-06-03 至 05），影片 2025-07-05 上架，全長約 18 分鐘。他當時的原話是 "we're trying to stay unopinionated about what the product should look like because we don't know"（[1:22](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=82s)）。文中的功能、快捷鍵與方案支援都是演講當時的狀態。

## 介面一直跟著機器變

他先回顧寫程式的介面史（[3:23 起](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=203s)）。年份取自投影片：

| 工具 | 年份 | 他強調的一步 |
|---|---|---|
| IBM 029 打孔機 | 1964 | 文字編輯器出現前的頂級設備 |
| ed | 1969 | 為只會印在紙上的 Teletype 而做，沒有游標與回捲 |
| Smalltalk-80 | 1980 | 圖形介面，當時就有能用的 live reload |
| Visual Basic | 1991 | 把圖形化開發帶進主流 |
| Eclipse | 2001 | 靠靜態分析的 type-ahead，加上外掛生態 |
| Copilot | 2021 | 從單行到多行補全 |
| Devin | 2024 | 用自然語言交辦，不必先寫程式碼 |

他的觀察是程式語言的抽象已經趨同，模型與介面卻在加速；驗證方式也從人工除錯走到 fuzzing、chaos testing 這類機率式做法。官方閱讀頁補了一條更正：ed 不是第一個文字編輯器，之前還有 QED。

## 刻意少做

[7:35 起](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=455s)。Claude Code 從終端機起步，盡量讓人直接碰到模型，不加花俏 UI，也不擋一堆 scaffolding。理由有兩個：Anthropic 是做模型的公司，希望大家直接體驗模型；團隊也真的不知道正確的 UX 是什麼。

第二個論點是 Rich Sutton 的 The Bitter Lesson，他說這篇裱起來貼在牆邊：「the more general model always wins」，而且模型周邊的東西也是越通用的越容易贏（[8:31](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=511s)）。閱讀頁註明，把這個論點延伸到產品設計是 Cherny 自己的框架，原文談的是搜尋與學習這類通用方法。

同一個產品當時有四種用法：

| 入口 | 做了什麼 |
|---|---|
| 任何終端機 | 執行 `claude`，iTerm2、WSL、SSH、tmux、VS Code 或 Cursor 的終端機都行 |
| IDE 內 | 多一點整合：diff 顯示在編輯器裡，診斷訊息進 context；他承認沒有 Cursor、Windsurf 精緻 |
| GitHub | 在 Claude Code 裡跑 `/install-github-app`、選 repo |
| SDK | `claude -p` 以程式方式呼叫，可以接在 Unix pipe 中間 |

SDK 的例子是事故分流：把 GCP log 用 pipe 餵給 `claude -p`，結果再交給 `jq`（[11:18](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=678s)）。閱讀頁對 GitHub 那段加了限縮：他說資料留在你的運算環境，但 action 雖然跑在 GitHub runner 上，推論仍會呼叫模型供應商，不等於資料不離開 runner。

## 他自己的用法

[11:55 起](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=715s)，他說這些是他個人的習慣：

1. **先問程式庫**。Anthropic 新進工程師第一天就學 Claude Code；他估計 onboarding 從兩到三週縮到大約兩天。他自己每週一站會前問 Claude「我上週出了什麼」，讓它翻 git commit。
2. **教它用你的工具**（[12:51](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=771s)）。傳統編輯器要寫外掛；這裡只要讓它能跑那支 CLI，叫它執行 `--help`，再把學到的寫進 `CLAUDE.md`。成組的工具或需要串流時才用 MCP。
3. **先探索、提計畫、等確認，再寫**（[13:53](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=833s)）。extended thinking 要放在它已經把相關內容拉進 context 之後；一開始就想多半只是浪費 token。2026-12-24 的現況：近期模型[自己決定每一步要不要想](https://code.claude.com/docs/en/model-config.md#adaptive-reasoning-and-fixed-thinking-budgets)，使用者主要調 effort；`think hard` 只是普通提示文字，只有 `ultrathink` 還會要求該回合深入推理（官方文件，未實測）。
4. **TDD 交給模型做**（[14:25](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=865s)）。講清楚實作還不存在、測試現在不會過、先不要跑；寫測試、commit，再寫實作、commit。
5. **給它可以迭代的目標**（[14:54](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=894s)）。單元測試、整合測試、iOS 模擬器或 Puppeteer 的截圖都算。他舉的例子是讓 Claude 操作 3D 印表機並用攝影機看成品："The first shot will be all right, but the second or third shot will be pretty good."

## Plan mode 與 context

Plan mode 在演講當天發表（[15:30](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=930s)）：按 `Shift+Tab` 切換，Claude 只提計畫、等核准，等於把第 3 點做成產品功能。

現在的規劃功能不保證「核准前一定不動檔案」（[官方文件](https://code.claude.com/docs/en/permission-modes.md#analyze-before-you-edit-with-plan-mode)，2026-12-24，未實測）。plan mode 通常只擋檔案編輯工具，規劃時跑的 shell 指令仍可能改檔。在全螢幕模式、至少 110 欄寬的終端機，`/plan` 可能改開側欄，權限模式不變，Claude 規劃途中可以改檔，`Shift+Tab` 也會跳過 plan；要進真正的 plan mode，就用 `claude --permission-mode plan` 啟動，或到 `/plugin` 的 Built-in 分頁停用側欄外掛 `cc-plugin-plan`。

Cherny 在 2026 年 2 月上架的[訪談](https://www.youtube.com/watch?v=PQU9o_5rHC4&t=1508s)說 plan mode「probably has a limited lifespan」，因為 Claude 開始會自己判斷何時該規劃；他同時說自己約 80% 的 session 仍從 plan mode 開始（口頭自述，依自動字幕）。

給 context 的三條路（[15:55](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=955s)）：repo 根目錄的 `CLAUDE.md`（子資料夾的版本按需載入，家目錄的也會載入）；放在 `.claude/commands` 的 Markdown 檔會變成 slash command，用來重複叫用同一套流程；輸入 `#` 請 Claude 記住一件事，它會問要存進哪一份記憶。他說這個記憶介面還很粗糙，是第一個能用的版本，想聽回饋。

問答只有一題：同時開十個 session、每個跑十分鐘，該怎麼用？他說重度使用者確實這樣做，開多個終端機分頁，各用一份 checkout 或 git worktree；多數情況不需要協調，要協調就讓它們寫同一份 Markdown 檔（[17:26](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=1046s)）。

## 強度與限制

- **利益關係**：講者是產品作者，全場介紹自家產品。
- **onboarding 數字是內部估計**：原話是 "from like two or three weeks to like two days maybe"，閱讀頁註明不是受控的生產力量測。
- **勿引用**：他說把模型當 Unix 工具用「maybe 10% explored」，是口頭比喻，閱讀頁只寫「大致尚未被探索」，沒有採用這個數字。
- **3D 印表機的「第二、三次就不錯」** 是單一口述案例；閱讀頁提醒重點是回饋迴路，不是保證幾次會成功。
- **歷史段落有簡化**：ed 是否為第一個文字編輯器已被閱讀頁更正；「Devin 是第一個把自然語言寫程式帶進主流的產品」是他的個人看法。
- **可能過時的類別**：2025 年 6 月的演講，安裝方式與訂閱方案支援、Plan mode 的快捷鍵行為、`#` 記憶介面、slash command 的檔案位置、SDK 的形式與名稱、IDE 整合程度都可能已變。閱讀頁在 Plan mode 與 SDK 兩處已註明現行介面不同，實際用法以官方文件為準。2026-12-24 查到的現況（官方文件與 changelog，未實測）：
  - `#` 快捷鍵[已移除](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)，改成直接叫 Claude 編輯 `CLAUDE.md`。
  - 自訂 slash command [併入 skills](https://code.claude.com/docs/en/skills.md)。`.claude/commands/` 的舊檔仍可用，但 Claude 可能自行觸發；部署這類指令要加 `disable-model-invocation: true`。
  - Claude Code SDK [改名 Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/migration-guide.md)，套件名也換了；`claude -p` 仍可用。

## 相關頁面

- 跨場對照見 [[AI-Engineer-演講精華-skill-與-Claude-Code-的設計]]；同批的 Zoneraich 一場從外部拆解同一個產品，Shihipar 的工作坊介紹的 Claude Agent SDK 則同樣建在 Claude Code 的 harness 上。
- [[長跑-Agent-的目標定義與計畫工具]]：後續。該頁依二手報導記錄 Cherny 半年後的工作方式，仍是平行多開、先在 Plan Mode 談妥、給 Claude 驗證成果的回饋迴路，和這場的第 3、5 點與問答一致。
- [[Claude-Code-放手運行的安全與驗證]]：後續。Lydia Hallie 在 2026 年底的演講說明模型換代後 `CLAUDE.md` 該怎麼重寫、核准怎麼交給 auto mode，可對照這場「逐步核准、把規則寫進 CLAUDE.md」的早期做法。
- [[Coding-agent-指示檔與規則載入機制對照]]：補充。`CLAUDE.md` 的階層與按需載入在各家 coding agent 的對應機制見該頁。
