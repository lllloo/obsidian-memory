---
title: Agent Client Protocol
description: ACP 是編輯器與 coding agent 之間的標準協定，類似 LSP；整理支援清單、agy 的 ACP 模式與跟常用工具的連動方式
created: 2026-12-02
updated: 2026-12-24
verified: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
  - dev-environment
---

# Agent Client Protocol

**ACP（Agent Client Protocol）** 是一套標準協定，定義「前端」（編輯器、IDE、桌面 app、聊天 bot）怎麼和 coding agent 溝通。官方的比喻是 LSP：LSP 讓語言伺服器只寫一次就能接所有編輯器，ACP 則讓 agent 只實作一次就能被所有 ACP 前端使用，不必為每個「編輯器 × agent」組合各寫一套整合。來源：[官方 introduction](https://agentclientprotocol.com/)。

**撞名提醒**：IBM 也提過一個 Agent Communication Protocol，同樣簡稱 ACP，但那是 agent 與 agent 之間的協定，和本頁無關。該專案（IBM BeeAI）已併入 Linux Foundation 的 A2A，repo 在 2025-08 封存；看到把「ACP」和 agent 互傳訊息、BeeAI 或 IBM 寫在一起的文章，指的多半是它，現況要改看 A2A。（[ACP 官方的協定比較頁](https://github.com/agentclientprotocol/agent-client-protocol/blob/main/docs/get-started/related-protocols.mdx)）

## 運作方式

- **本機**：前端把 agent 當成子行程啟動，雙方透過 stdio 收發 JSON-RPC。
- **遠端**：走 HTTP 或 WebSocket，官方標示仍在開發中。
- **與 MCP 的關係**：能沿用 MCP JSON 格式的地方都沿用，另外加了 coding UX 專用的型別（例如 diff 顯示）。兩者分工不同：MCP 是「agent 去接工具」，ACP 是「前端來接 agent」，可以同時使用。
- 規格 repo 在 [agentclientprotocol/agent-client-protocol](https://github.com/agentclientprotocol/agent-client-protocol)（Apache-2.0）。ACP [由 Zed 創立](https://zed.dev/acp)，現任兩位 Lead Maintainer 分別來自 Zed 與 JetBrains（[維護者名單](https://github.com/agentclientprotocol/agent-client-protocol/blob/main/MAINTAINERS.md)）。
- **v2 還在 Preview**：2026-11-20 從 Draft 進入 Preview，主要改變是 prompt 不再綁住整個回合，並加入背景工作、subagent 子 session、重播與重試規則。官方說設計已穩定到可以開始實作，但尚未凍結，也不該因此拿掉 v1；要自己寫前端或 agent 的人應預留兩版並存的版本協商。遠端傳輸與 prompt 的 steering／queueing 都不在這次 Preview 內。（[官方公告](https://github.com/agentclientprotocol/agent-client-protocol/blob/main/docs/announcements/acp-v2-preview.mdx)）

## 誰支援（官方清單，2026-12-02 讀取）

清單由各專案自行登錄，官方沒有驗證；以下只摘錄和本 vault 常用工具相關的項目，完整清單請看原頁。

**Agent 端**（[agents 頁](https://agentclientprotocol.com/overview/agents)）：

- **未標註 adapter**（清單只標出需要 adapter 的項目，其餘未註明）：Gemini CLI、OpenCode、GitHub Copilot（public preview）、Goose、Cline、Kimi CLI、Qwen Code、Junie by JetBrains、Factory Droid、OpenHands、Mistral Vibe，以及 [[Hermes-Agent]]、Claw Orchestrator、OpenClaw。Grok Build 也在清單上，啟動指令是 `grok agent stdio`。
  - 其中兩項選用前要留意：舊的 Kimi CLI [已封存](https://github.com/MoonshotAI/kimi-cli)，改用 Kimi Code CLI；Gemini CLI 只剩 Gemini Code Assist Standard／Enterprise、Code Assist for GitHub，以及舊的付費 API／Vertex 金鑰能用，免費個人帳號與 Google AI Pro／Ultra 已改走 Antigravity CLI（[Gemini CLI README](https://github.com/google-gemini/gemini-cli)）。
- **需要 adapter**：Claude 透過 [claude-agent-acp](https://github.com/agentclientprotocol/claude-agent-acp)（清單寫「Claude Agent SDK」）；Codex CLI 透過官方的 [codex-acp](https://github.com/agentclientprotocol/codex-acp)；Pi 透過 pi-acp。Claude 的 adapter 已從 Zed 移到 ACP 組織，npm 套件要裝 `@agentclientprotocol/claude-agent-acp`；舊的 `@zed-industries/claude-agent-acp` 已標為 deprecated，停在 2026-03 的版本（[npm registry](https://registry.npmjs.org/@zed-industries/claude-agent-acp)）。
- **agy 不在 agents 清單上**，但它本身有 ACP 模式（見下節），clients 頁也有好幾個專案直接驅動 `agy acp`。它另外登錄在官方的 [ACP Registry](https://agentclientprotocol.com/get-started/registry)，名稱是 Google Antigravity；支援 Registry 的前端會下載 Antigravity CLI，並以 `acp --process-per-session` 啟動（[登錄檔](https://github.com/agentclientprotocol/registry/blob/main/antigravity-acp/agent.json)）。

**前端**（[clients 頁](https://agentclientprotocol.com/overview/clients)）：

- **編輯器**：Zed、JetBrains、VS Code（透過多個擴充）、neovim（CodeCompanion、avante.nvim 等）、Emacs（agent-shell.el）、Sublime Text、Qt Creator。
- **Obsidian**：透過 Agent Client、Agent Console、Copilot for Obsidian、Obsidian Harness 等外掛。
- **CLI／TUI**：acpx、Toad、Orca CLI 等。
- **手機**：Happy、Orca Mobile 等。
- **聊天**：cc-connect、Telegram／Discord／Lark／WeChat 系列 bot；明確支援 agy 的有 Nia Teams Agent Bridge 與 agy-remote-wecom。
- **框架**：LangChain／LangGraph、LlamaIndex、Mastra、Koog。
- clients 清單裡的「Orca」「Orca CLI」「Orca Mobile」就是 [[Orca]] 這套 multi-agent IDE，三項都連到 [stablyai/orca](https://github.com/stablyai/orca)。清單沒有寫它支援 ACP 的哪些功能。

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

- **能互通的條件**：一邊是 ACP 前端、另一邊是 ACP agent。agent 和 agent 之間不是直接透過 ACP 對接。**已被取代（2026-12-24）**：前端不一定是編輯器，agent 也可以自己實作前端這一側，用 ACP 把其他 coding agent 當 subagent 來跑；不能直接對接的是兩個都只實作 agent 側的程式。官方的分法是：全程參與每一回合用 ACP，把任務交出去讓對方自行完成用 A2A。（[官方協定比較頁](https://github.com/agentclientprotocol/agent-client-protocol/blob/main/docs/get-started/related-protocols.mdx)）
- **Claude Code、Codex 本身不是 ACP 前端**，只是被 adapter 包成 ACP agent 讓別人驅動。（此條是依據兩份清單的推論，未查證 Claude Code 文件。）不過 Claude Code 可以透過 Bash 呼叫 headless 前端 acpx，間接用 ACP 派工給 agy 或 Codex（推論，未實測）。
- **一個前端同時呼叫 agy 與 Codex**：
  - [acpx](https://github.com/openclaw/acpx)（headless CLI，pre-1.0，需要 Node.js 22.13 以上）：內建約 30 個 launch profile，包含 `acpx codex …` 和 `acpx antigravity …`；不在清單上的 ACP server 可以用 `acpx --agent '<command>'` 指定。內建的 antigravity profile 執行的不是 `agy acp`，而是要另外下載、另外登入的 `agy_acp_server`，只裝 agy 會找不到執行檔。要用本機的 agy，在 `~/.acpx/config.json` 寫 `{ "agents": { "antigravity": { "argv": ["agy", "acp"] } } }` 覆寫（[acpx 的 Antigravity 說明](https://github.com/openclaw/acpx/blob/main/agents/Antigravity.md)）。該說明叫人到 ACP Registry 下載 `agy_acp_server`，但 Registry 自 2026-12-11 起登錄的已改成 Antigravity CLI，所以覆寫是較可行的做法。（官方文件與原始碼一手，未實測）
  - [Zed](https://zed.dev/docs/ai/external-agents)（GUI 編輯器）：可以從 ACP Registry 安裝 Codex；agy 要自己在 `agent_servers` 加一筆 `"type": "custom"`，`command` 填 `agy`、`args` 填 `["acp"]`。文件沒有提到 agy，這筆設定是依照文件格式推得的，未實測。**已被取代（2026-12-24）**：不必手寫設定，Google Antigravity 自 2026-08-20 起就在 ACP Registry 裡，可以在 Zed 執行 `zed: acp registry` 找它安裝；只有想沿用本機已裝好的 agy 執行檔時，才需要上面那筆自訂設定。（[登錄檔](https://github.com/agentclientprotocol/registry/blob/main/antigravity-acp/agent.json)；Zed 文件沒有點名 Antigravity，只說以 Registry 內的清單為準，安裝未實測）
  - [nightly-labs/openbot](https://github.com/openbot-hub/openbot)（桌面 app，repo 已移到 openbot-hub 組織）：Codex 與 Claude Code 走原生整合，Grok、Gemini（經 Antigravity CLI）、Cursor、OpenCode 等走 ACP（Grok 這一項依[原始碼](https://github.com/openbot-hub/openbot/blob/main/src/backend/grok-client.ts)確認），也能加自訂 ACP agent；與 CopilotKit 同名專案的差異見 [[Grok-Bot-與-OpenBot-搭配既有-coding-agent]]。
- **一個前端同時管多家 agent**：Zed、JetBrains、Obsidian 外掛、acpx、cc-connect 這類前端，可以用同一套介面切換 agy（`agy acp`）、Claude（adapter）、Codex（adapter）、Gemini CLI（限「誰支援」一節所列的帳號類型）、OpenCode、Hermes。[[訊息平台到-coding-agent-的獨立-gateway]] 裡的 cc-connect 與 claw-orchestrator 就是靠這條路接「任意 ACP agent」。
