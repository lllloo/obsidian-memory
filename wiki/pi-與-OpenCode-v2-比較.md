---
title: pi 與 OpenCode v2 比較
description: 兩套 MIT 開源終端 coding agent 的取捨：pi 極簡單進程靠 extension 自組，OpenCode v2 常駐 server 電池全含
created: 2026-09-22
updated: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
  - agent-framework
---

2026-09-22 回答「幫我比較 pi 跟 opencode v2」的 Query 回存。來源為兩方官網／README、第三方比較文與一份實測基準；OpenCode v2 官方 release notes 頁面與 GitHub API 當日皆取不到，v2 變更細節來自二手轉述，強度標「中」。

**一句話**：pi 是「可程式化的極簡 harness」，OpenCode 是「電池全含的 Claude Code 替代品」。差別不在誰強，而在你想自己組還是拿現成的。

## 對照表

| 面向 | pi（badlogic／earendil-works） | OpenCode v2（anomalyco，前 sst） |
|---|---|---|
| 定位 | 單進程極簡 agent，官方口號「Adapt Pi to your workflows, not the other way around」 | client-server：一個常駐 server 同時餵 TUI、Desktop、Web 與自訂 client |
| 內建範圍 | 工具只有 read／write／edit／bash（grep／find／ls 可啟用）；無 subagent、無權限彈窗、無 plan mode、無 todo、無背景 bash，官方回答一律是「寫 extension 或跑容器」；MCP 是可停用的 built-in extension | Plan mode、subagents、MCP、permissions 等幾乎都內建；例外是 LSP 診斷，v2 接受 `lsp` 設定但不跑 language server，見 [[四套-coding-agent-能力差異對照]] |
| 擴充方式 | TypeScript extension **在 agent 進程內跑**，TUI 任何區塊可改 | JSON config＋plugin＋skill＋MCP；介面也能用 [TUI plugin](https://opencode.ai/docs/build/plugins/cli/) 與 [GUI plugin](https://opencode.ai/docs/build/plugins/gui/) 擴充（後者官方標實驗性、API 可能變動；官方文件一手、未實測） |
| Session | JSONL 存成樹，`/tree`／`/fork`／`/clone` 就地分支；compaction 有損但全史保留在 JSONL | 多分頁平行 session，共用背景 service 持有；要從別的裝置接續工作，是用 [`opencode pair`](https://github.com/anomalyco/opencode/blob/dev/services/site/src/docs/content/cli/web.mdx) 連回同一個 server，加 `--remote` 可從外部連入，但會把 server 開到網際網路（官方一手，未實測） |
| 資源 | 單進程；第一次請求 2,382 tokens，見「實測數據」 | 常駐服務；第一次請求 7,240 tokens、記憶體峰值 573 MiB（只測非互動指令，TUI 用量未測），見「實測數據」 |

## OpenCode v2 要留意的地方

- **v1 plugin 在 v2 不能用**：維護者 Dax 公測時明講的破壞性變更（信心中，二手轉述）。
- **執行環境仍是 Bun**：二手轉述說 v2 的 runtime 從 Bun 換成 Node，與實際不符。npm 發佈的 v2 CLI 是用 Bun 編譯的單一執行檔（[官方建置腳本](https://github.com/anomalyco/opencode/blob/dev/packages/cli/script/build.ts)；linux-x64 發佈檔內也有 Bun 版本字串）。repo 另有 Node 版建置腳本，但 npm 上的 `@opencode/cli-node` 正式標籤只是佔位，所以不能假設 v2 已擺脫 Bun 的問題（2026-12-24，原始碼與發佈檔一手）。
- **v1 實質停更**：最後一版是 2026-11-17 的 [v1.19.6](https://github.com/anomalyco/opencode/releases/tag/v1.19.6)，之後 `v1` 分支沒有新 commit。官方沒有宣布終止維護，「停更」是由此推論；想留在 v1 等 plugin 生態成熟的人，要有收不到修正的準備。

**勿引用**：某交易所新聞稿宣稱 OpenCode「160 萬星、月活 750 萬開發者」，星數與 GitHub 實際（約 20.9 萬）差一個數量級，該來源數字不可信，本頁只取其對變更項目的描述且已與 Dax 推文交叉核對。

## 實測數據

**結論**：pi 的 token 與記憶體開銷明顯較小，通過率則分不出高下。

**開銷**：兩個來源的 token 差距方向一致，數字隨版本與模型而變，不能互相直接相減。

| 量測 | 條件 | pi | OpenCode |
|---|---|---|---|
| [Upstash 2026-12](https://upstash.com/blog/claude-code-vs-opencode-vs-pi-vs-fx) 第一次請求 | pi 1.10.0、OpenCode 2.5.1，同用 Claude Opus 5.5 | 2,382 tokens | 7,240 tokens（約 3 倍） |
| 同上，跑 PR review 的記憶體峰值中位數 | 同上 | 145 MiB | 573 MiB |
| Composio 2026-08-21 所列的 token 開銷 | 本頁未記下測法 | 約 1k | 約 6.9k |

Upstash 是單一廠商部落格，只測非互動指令。本頁舊版寫的 OpenCode「RAM 1GB+」是 Composio 轉述他人回報的 TUI 用量，不是實測。

**通過率**：兩輪都是 Composio 同一廠商、約 30 題，題組是否相同未明，不宜比進退步。

- **2026-08-21**：30 題硬任務、同用 DeepSeek V4 Pro。pi 21/30 通過、總花費 $1.64；OpenCode 19/30、$2.25。pi 較慢（中位 363 秒對 281 秒）。作者最後打 6:6 平手。一次性、單一模型、單一作者的基準，不能當普遍結論。
- **2026-10-16**（[後續基準頁](https://composio.dev/bench/compare/harnesses)）：DeepSeek V4 Pro 是 pi 17/30、OpenCode 15/30，改用 GPT-6 Astra 時同為 20/29。

## 怎麼選

- **選 pi**：想自己控制 agent loop、要極省 token、常換本機模型、需要 session 樹分支來除錯。代價是 permission／subagent 都要自己接（MCP 自 v0.99.0 起已內建為可停用的 built-in extension）。
- **選 OpenCode v2**：要 Claude Code 等級的開箱功能、團隊要權限控管、想從 Desktop／Web 多端接同一個 server（LSP 診斷 v2 暫無，見上表）。代價是更重，且 v2 剛出、plugin 生態要重來。

## 關聯

- [[LLM-方案定價與-coding-agent-比較]]——本頁是能力取捨，該頁是錢從哪來。兩者都吃得到 ChatGPT 訂閱（OpenAI「Codex for Open Source」明列支援）。Claude 訂閱則不同：OpenCode 可經本機登入的 Claude Code 使用，技術可行但合規性未明，依據見該頁；pi 可以登入，但按 token 另外計費、不算方案額度，見 [[四套-coding-agent-能力差異對照]]。
- [[OpenClaw-與-Hermes-的實地使用心得]]——該頁引用的 `sshine` 試過含 pi 與 opencode 在內五套 harness，批的是 Hermes 過度工程；與本頁「pi 極簡、OpenCode 電池全含」的光譜合看，Hermes 落在比 OpenCode 更重的一端。
- [[pi-workflow-編排-harness-與本-vault-分野]]——pi-workflow 是給 pi 用的編排 CLI，正是 pi「無內建 subagent、自己用 extension 組」哲學的第三方產物。
- [[四套-coding-agent-能力差異對照]]——本頁兩家對照的四家擴展版，只列會影響選擇的維度。
- [[Coding-agent-指示檔與規則載入機制對照]]——本頁的「擴充方式」列只點到 extension 與 plugin；該頁把「指示檔與規則能否依路徑條件載入」單獨挖開，pi 靠 `tool_call`／`tool_result` 自製、OpenCode `instructions` 只能全載，兩者都沒有 Claude Code rules 的等價物。
- [[Agent-Harness-Engineering-框架綜述]]——該頁的 13 套 scaffold 原始碼比較含 OpenCode；本頁補 pi 這個「極簡到不進比較清單」的對照端點。
