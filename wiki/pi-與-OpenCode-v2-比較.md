---
title: pi 與 OpenCode v2 比較
description: 兩套 MIT 開源終端 coding agent 的取捨：pi 極簡單進程靠 extension 自組，OpenCode v2 常駐 server 電池全含
created: 2026-09-22
updated: 2026-11-30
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
| 內建工具 | 只有 read／write／edit／bash（grep／find／ls 可啟用） | 12+ 內建工具、Plan mode、subagents、MCP、permissions（v2 改為有序 `{action, resource, effect}` 陣列）。~~LSP 診斷~~——已被取代（2026-09-22）：v2 文件明載接受 `lsp` 設定但不跑 language server、無診斷，見 [[四套-coding-agent-能力差異對照]] |
| 明確不做 | ~~無內建 MCP~~——已被取代（2026-10-05）：v0.99.0 起 MCP（stdio／streamable HTTP＋OAuth）、codemode、tool search 改為**可停用的 built-in extension**，見 [[四套-coding-agent-能力差異對照]] MCP 列；無 subagent、無權限彈窗、無 plan mode、無 todo、無背景 bash；官方回答一律是「寫 extension 或跑容器」 | 幾乎都內建 |
| 擴充方式 | TypeScript extension **在 agent 進程內跑**，25+ 個 hook（含 `input`、`before_agent_start`、context 修剪、session 分支事件），TUI 任何區塊可改 | JSON config＋plugin＋skill＋MCP，約 20 個事件；~~TUI 封閉，不能塞自訂 UI~~——已被取代（2026-11-30）：v2 官方文件已有 [TUI plugin](https://opencode.ai/docs/build/plugins/cli/)（可加指令、route、slot、對話框）與 [GUI plugin](https://opencode.ai/docs/build/plugins/gui/)（Desktop 用，可加面板、設定頁、主題；官方標實驗性、API 可能變動）。官方文件一手、未實測 |
| Session | JSONL 存成樹，`/tree`／`/fork`／`/clone` 就地分支；compaction 有損但全史保留在 JSONL | 多分頁平行 session（共用背景 service 持有）。~~跨裝置同步（v2 新增）~~——已被取代（2026-09-22）：v2 文件查無同步機制，且明寫尚不支援 session sharing，見 [[四套-coding-agent-能力差異對照]] |
| 執行模式 | interactive／print-JSON／RPC／SDK 四種 | TUI／Desktop（Electron）／HTTP API＋生成的 TypeScript client |
| Provider | ~~約 15–20 家~~ **已被取代（2026-10-07）**：[官方 providers 文件](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/providers.md)列 30 餘個單一 API key provider，另有 Azure、Bedrock、Vertex 等數個需專屬設定的雲端 provider（官方文件一手，數量變動快、回文件查；與 [[四套-coding-agent-能力差異對照]] 的模型與 provider 列一致）；本機模型（MLX／GGUF）支援受好評 | 75+ 家，含 Ollama／LM Studio／llama.cpp |
| 資源 | 單進程；system prompt＋tool 定義不到 1k tokens | 常駐服務，RAM 1GB+；prompt 約 6.9k tokens |
| 授權／熱度 | MIT；約 108k★（2026-09-22），近月成長率明顯高於 OpenCode | MIT；約 209k★（2026-09-22） |

星數與 provider 數變動快，引用前回 GitHub 看當下值。

## OpenCode v2 是什麼（信心中，二手轉述）

v2.0.0 於 2026-09-11 打 tag，之前先開公測。核心改動：runtime 從 Bun 換 Node（解記憶體問題）、Desktop 從 Tauri 換 Electron、API 整套重設計並文件化、預設跑常駐背景服務、多分頁平行 session、skill 熱重載不炸 prompt cache。**v1 plugin 在 v2 不能用**，這是維護者 Dax 公測時明講的破壞性變更。v1.18.x 在 2026-09 仍持續出版本，兩線並行維護一陣子。

**勿引用**：某交易所新聞稿宣稱 OpenCode「160 萬星、月活 750 萬開發者」，星數與 GitHub 實際（約 20.9 萬）差一個數量級，該來源數字不可信，本頁只取其對變更項目的描述且已與 Dax 推文交叉核對。

## 實測數據（單一來源）

Composio 2026-08-21 基準：30 題硬任務、同用 DeepSeek V4 Pro。pi 21/30 通過、總花費 $1.64；OpenCode 19/30、$2.25。pi 較慢（中位 363 秒對 281 秒）。作者最後打 6:6 平手。**一次性、單一模型、單一作者**的基準，不能當普遍結論；token 開銷差距（1k 對 6.9k）倒是結構性的，可複現。

## 怎麼選

- **選 pi**：想自己控制 agent loop、要極省 token、常換本機模型、需要 session 樹分支來除錯。代價是 permission／subagent 都要自己接（MCP 自 v0.99.0 起已內建為可停用的 built-in extension）。
- **選 OpenCode v2**：要 Claude Code 等級的開箱功能、團隊要權限控管、想從 Desktop／Web 多端接同一個 server（LSP 診斷 v2 暫無，見上表更正）。代價是更重，且 v2 剛出、plugin 生態要重來。

## 關聯

- [[LLM-方案定價與-coding-agent-比較]]——訂閱額度能否給第三方 harness 用：OpenAI「Codex for Open Source」明列支援 OpenCode 與 pi，兩者都吃得到 ChatGPT 訂閱；~~Claude 訂閱兩者都不能用。~~ **已被取代（2026-11-30）**：OpenCode 自 [v2.2.3](https://github.com/anomalyco/opencode/releases/tag/v2.2.3) 起內建 Claude Agent provider，在本機跑使用者自己登入的 Claude Code，[官方文件](https://github.com/anomalyco/opencode/blob/dev/services/site/src/docs/content/claude-agent.mdx)稱 Claude 訂閱登入的費用由方案涵蓋（廠商自述、該頁標 `noindex`、未實測）。**合規性未明**：Anthropic [條款頁](https://code.claude.com/docs/en/legal-and-compliance)仍寫不允許第三方開發者在自家應用提供 Claude.ai 登入，或代使用者走 Free／Pro／Max／Ultra 方案憑證；這種驅動本機 Claude Code 的做法是否在內，官方未明講。pi 的 Claude 登入說法見 [[四套-coding-agent-能力差異對照]]。本頁是能力取捨，該頁是錢從哪來。
- [[OpenClaw-與-Hermes-的實地使用心得]]——該頁引用的 `sshine` 試過含 pi 與 opencode 在內五套 harness，批的是 Hermes 過度工程；與本頁「pi 極簡、OpenCode 電池全含」的光譜合看，Hermes 落在比 OpenCode 更重的一端。
- [[pi-workflow-編排-harness-與本-vault-分野]]——pi-workflow 是給 pi 用的編排 CLI，正是 pi「無內建 subagent、自己用 extension 組」哲學的第三方產物。
- [[四套-coding-agent-能力差異對照]]——本頁兩家對照的四家擴展版，十五維度；本頁兩處主張（LSP 診斷、跨裝置同步）經該輪查證標為已被取代。
- [[Coding-agent-指示檔與規則載入機制對照]]——本頁的「擴充方式」列只點到 extension 與 plugin；該頁把「指示檔與規則能否依路徑條件載入」單獨挖開，pi 靠 `tool_call`／`tool_result` 自製、OpenCode `instructions` 只能全載，兩者都沒有 Claude Code rules 的等價物。
- [[Agent-Harness-Engineering-框架綜述]]——該頁的 13 套 scaffold 原始碼比較含 OpenCode；本頁補 pi 這個「極簡到不進比較清單」的對照端點。
