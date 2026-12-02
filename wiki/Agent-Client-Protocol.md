---
title: Agent Client Protocol
description: ACP 是編輯器與 coding agent 之間的標準協定，類似 LSP；整理支援清單、agy 的 ACP 模式與跟常用工具的連動方式
created: 2026-12-02
updated: 2026-12-02
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
  - dev-environment
---

# Agent Client Protocol

**ACP（Agent Client Protocol）** 是一套標準協定，定義「前端」（編輯器、IDE、桌面 app、聊天 bot）怎麼和 coding agent 溝通。官方的比喻是 LSP：LSP 讓語言伺服器只寫一次就能接所有編輯器，ACP 則讓 agent 只實作一次就能被所有 ACP 前端使用，不必為每個「編輯器 × agent」組合各寫一套整合。來源：[官方 introduction](https://agentclientprotocol.com/)。

**撞名提醒**：IBM 也提過一個 Agent Communication Protocol，同樣簡稱 ACP，但那是 agent 與 agent 之間的協定，和本頁無關。（此條為 agent 既有知識，未回查一手來源。）

## 運作方式

- **本機**：前端把 agent 當成子行程啟動，雙方透過 stdio 收發 JSON-RPC。
- **遠端**：走 HTTP 或 WebSocket，官方標示仍在開發中。
- **與 MCP 的關係**：能沿用 MCP JSON 格式的地方都沿用，另外加了 coding UX 專用的型別（例如 diff 顯示）。兩者分工不同：MCP 是「agent 去接工具」，ACP 是「前端來接 agent」，可以同時使用。
- 規格 repo 在 [agentclientprotocol/agent-client-protocol](https://github.com/agentclientprotocol/agent-client-protocol)（Apache-2.0）。常聽說 ACP 由 Zed 發起，但這次讀的官方頁面沒有寫明發起者，屬未證實。

## 誰支援（官方清單，2026-12-02 讀取）

清單由各專案自行登錄，官方沒有驗證；以下只摘錄和本 vault 常用工具相關的項目，完整清單請看原頁。

**Agent 端**（[agents 頁](https://agentclientprotocol.com/overview/agents)）：

- **未標註 adapter**（清單只標出需要 adapter 的項目，其餘未註明）：Gemini CLI、OpenCode、GitHub Copilot（public preview）、Goose、Cline、Kimi CLI、Qwen Code、Junie by JetBrains、Factory Droid、OpenHands、Mistral Vibe，以及 [[Hermes-Agent]]、Claw Orchestrator、OpenClaw。
- **需要 adapter**：Claude 那一項登錄為「Claude Agent」，透過 Zed 的 [claude-agent-acp](https://github.com/zed-industries/claude-agent-acp)；Codex CLI 透過官方的 [codex-acp](https://github.com/agentclientprotocol/codex-acp)；Pi 透過 pi-acp。
- **agy 不在 agents 清單上**，但它本身有 ACP 模式（見下節），clients 頁也有好幾個專案直接驅動 `agy acp`。

**前端**（[clients 頁](https://agentclientprotocol.com/overview/clients)）：

- **編輯器**：Zed、JetBrains、VS Code（透過多個擴充）、neovim（CodeCompanion、avante.nvim 等）、Emacs（agent-shell.el）、Sublime Text、Qt Creator。
- **Obsidian**：透過 Agent Client、Agent Console、Copilot for Obsidian、Obsidian Harness 等外掛。
- **CLI／TUI**：acpx、Toad、Orca CLI 等。
- **手機**：Happy、Orca Mobile 等。
- **聊天**：cc-connect、Telegram／Discord／Lark／WeChat 系列 bot；明確支援 agy 的有 Nia Teams Agent Bridge 與 agy-remote-wecom。
- **框架**：LangChain／LangGraph、LlamaIndex、Mastra、Koog。
- clients 清單裡有「Orca」「Orca CLI」「Orca Mobile」，但沒辦法從清單確認是不是 [[Orca]] 這套 multi-agent IDE，未查證。

## agy 的 ACP 模式

本機 agy 1.5.21 有子指令 `agy acp`，說明是 “Start the Agent Client Protocol (ACP) stdio server”，預設走 stdio JSON-RPC（2026-12-02 以 `agy acp --help` 確認）。常用 flag：

| flag | 作用 |
|---|---|
| `--login` | 先互動登入 Google 再結束，給 ACP 環境做認證 |
| `--dangerously-skip-permissions` | 自動核准所有工具權限請求 |
| `--sandbox` | 在限制終端的沙盒中執行 |
| `--process-per-session` | 每個 session 用獨立的 worker 行程 |
| `--add-dir` | 把額外目錄加進 workspace（可重複） |

agy 的定位與「被派工」用法見 [[LLM-方案定價與-coding-agent-比較]]。

## 連動判讀

- **能互通的條件**：一邊是 ACP 前端、另一邊是 ACP agent。agent 和 agent 之間不是直接透過 ACP 對接。
- **Claude Code、Codex 本身不是 ACP 前端**，只是被 adapter 包成 ACP agent 讓別人驅動。（此條是依據兩份清單的推論，未查證 Claude Code 文件。）不過 Claude Code 可以透過 Bash 呼叫 headless 前端 acpx，間接用 ACP 派工給 agy 或 Codex（推論，未實測）。
- **一個前端同時呼叫 agy 與 Codex**：
  - [acpx](https://github.com/openclaw/acpx)（headless CLI，pre-1.0，需要 Node.js 22.13 以上）：README 說它內建 30 個 launch profile，包含 `acpx codex …` 和 `acpx antigravity …`；不在清單上的 ACP server 可以用 `acpx --agent '<command>'` 指定。README 沒寫 antigravity profile 實際是不是執行 `agy acp`，custom-agents 文件也讀取失敗（503），兩者都未查證。
  - [Zed](https://zed.dev/docs/ai/external-agents)（GUI 編輯器）：可以從 ACP Registry 安裝 Codex；agy 要自己在 `agent_servers` 加一筆 `"type": "custom"`，`command` 填 `agy`、`args` 填 `["acp"]`。文件沒有提到 agy，這筆設定是依照文件格式推得的，未實測。
  - [nightly-labs/openbot](https://github.com/nightly-labs/openbot)（桌面 app）：README 說 Codex、Claude Code、Grok 走原生整合，Gemini（經 Antigravity CLI）、Cursor、OpenCode 等走 ACP，也能加自訂 ACP agent；與 CopilotKit 同名專案的差異見 [[Grok-Bot-與-OpenBot-搭配既有-coding-agent]]。
- **一個前端同時管多家 agent**：Zed、JetBrains、Obsidian 外掛、acpx、cc-connect 這類前端，可以用同一套介面切換 agy（`agy acp`）、Claude（adapter）、Codex（adapter）、Gemini CLI、OpenCode、Hermes。[[訊息平台到-coding-agent-的獨立-gateway]] 裡的 cc-connect 與 claw-orchestrator 就是靠這條路接「任意 ACP agent」。
