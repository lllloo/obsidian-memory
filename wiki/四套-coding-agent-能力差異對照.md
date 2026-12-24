---
title: 四套 coding agent 能力差異對照
description: Claude Code、Codex、OpenCode v2、pi 會影響選擇的差異：擴充面、沙箱與自動審核、訂閱能否給第三方，以及共用 skill 的放法
created: 2026-09-22
updated: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - claude-code
  - agent-framework
---

**一句話**：Codex 在 2026 年已把 Claude Code 的擴充面（hooks、subagent、plugin marketplace、skills）幾乎一比一補齊，四家的選擇差異在別處：

- **Claude Code 對 Codex**：差在**閉源 vs Apache-2.0**，以及**訂閱借給第三方的條件**（Codex 明文開放給支援的 app，Claude Code 由 Anthropic 個別決定）。
- **OpenCode**：走 client-server 與 75+ provider，代價是 v2 剛重寫、plugin 生態歸零且暫失 LSP。
- **pi**：刻意不做 subagent、permission、plan、todo、背景 bash，一切靠 in-process TypeScript extension（MCP 原本也不做，v0.99.0 起改為可停用的 built-in extension）。

2026-09-22 的 Query 回存，只讀四家官方文件（Claude Code：code.claude.com；Codex：learn.chatgpt.com/docs；OpenCode：opencode.ai/docs；pi：earendil-works/pi 的 README 與 docs）。**強度**：文件層事實「高」；「文件未載」不等於「沒有」；本頁不含實測。

## 總表

只列會影響選擇的維度；session、worktree、SDK、client、provider 清單等功能細節查各家官方文件。

| 維度 | Claude Code | Codex CLI | OpenCode v2 | pi |
|---|---|---|---|---|
| 指示檔 | `CLAUDE.md`／`AGENTS.md` 階層、`@` 匯入、`.claude/rules/*.md` 的 `paths` glob | `AGENTS.md` 每目錄一檔、root→cwd 串接、有 32 KiB 上限（超過會警告並截斷）、無 `@`、無 glob | `AGENTS.md`，某目錄沒有就讀該目錄的 `CLAUDE.md`（[官方文件](https://opencode.ai/docs/instructions/)一手，未實測）；子目錄檔在 agent 讀到該區時**延遲載入** | `AGENTS.md`／`CLAUDE.md` cwd 往上串接；`SYSTEM.md` 可整個取代 system prompt |
| Skills | `SKILL.md`，personal／project／plugin 三層 | `SKILL.md`，只掃 `.agents/skills` 等自家位置；預設不靠 `description` 自動觸發（見下節） | `SKILL.md`，預設就讀 `.claude/skills` 與 `.agents/skills` | `SKILL.md`（agentskills.io），`settings.json` 可指到 `~/.claude/skills`、`~/.codex/skills` 借用 |
| Hooks | `settings.json`；PreToolUse 可阻擋 | 事件名與 Claude Code 幾乎同名；非受管 hook 須先 `/hooks` 信任；相容 `CLAUDE_PLUGIN_ROOT` 環境變數 | 寫成 plugin 的 `ctx.*.hook()`；**v1 plugin 在 v2 不能跑** | extension 事件，可擋 `tool_call`、改 `tool_result`、改送模型的 context、改 TUI 任何區塊 |
| MCP | 內建 | 內建 | 內建 | v0.99.0 起為 built-in extension，可在 `pi config` 以 `-builtin:mcp` 關閉（[v0.99.0 release](https://github.com/earendil-works/pi/releases/tag/v0.99.0)） |
| Subagent | 內建，可自訂 | 內建，可自訂，繼承父沙箱 | 內建，可自訂 | **無內建**，[README](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/README.md) 建議叫 pi 自己做一個，或安裝 package |
| Plugin 分發 | 官方與社群 marketplace | marketplace，與 ChatGPT 共用目錄 | **無官方 marketplace**，只有 ecosystem 清單 | 無專屬 registry，pi.dev/packages 只是 npm keyword 目錄 |
| 權限與沙箱 | permission mode 加 allow／deny 規則；有 OS 級沙箱（Linux、macOS） | approval 與 sandbox 分開設定；有 OS 級沙箱，Windows 也有原生實作（[官方文件](https://learn.chatgpt.com/docs/windows/windows-sandbox)）；**Guardian**：越界請求交另一個 Codex reviewer 依政策自動審，符合條件的 session 預設就開（見下節） | `permissions` 規則；**OS 級沙箱文件未載** | **無 permission 提示、無沙箱**（明言 intentional）；官方要你跑容器（micro-VM／Docker／OpenShell）；project trust 只是載入守門 |
| 授權 | **閉源** | **Apache-2.0**（CLI、SDK、app-server；IDE extension 與 cloud 不開源） | **MIT** | **MIT**（Earendil Inc.） |
| 訂閱／登入（依據與合規細節見 [[LLM-方案定價與-coding-agent-比較]]） | Pro／Max OAuth 或 API key；第三方 harness 能否用訂閱由 Anthropic 裁量，可能改扣 usage credits、另外花錢 | Sign in with ChatGPT 或 API key（API key 無 cloud 功能）；官方明文讓支援的第三方 app 使用方案額度 | `/connect` ChatGPT Plus／Pro 可；Claude 訂閱經本機 Claude Code 登入在技術上可用，**合規性未明** | `/login` OAuth 可接 ChatGPT、Copilot、xAI、OpenRouter 等；Claude Pro／Max 可登入，但**按 token 另外計費、不算方案額度**（見下節） |

## 值得單獨記的差異

- **Code Mode（模型寫程式串工具）：Codex 可能預設就開，Claude Code 要自己開**。Codex 的使用者旗標 `code_mode` 標著開發中、預設關，但[模型目錄的 `tool_mode` 優先於旗標](https://github.com/openai/codex/blob/d32c2ba608b18f82c92cb266ab51060d4059212c/codex-rs/core/src/tools/mod.rs)，而[內建目錄](https://github.com/openai/codex/blob/d32c2ba608b18f82c92cb266ab51060d4059212c/codex-rs/models-manager/models.json)幾乎每個模型都設 `code_mode_only`，所以實際上多半已在用。Claude Code 的 [Code Mode](https://code.claude.com/docs/en/code-mode) 則是要設環境變數才開的實驗功能。（Codex 部分為 2026-11-17 讀原始碼的推論，官方使用者文件查不到；伺服器可能下發別的目錄，未實測。）
- **共用 skill 放 `.agents/skills`**：Codex、OpenCode、pi 三家都讀得到。Codex 只掃自家位置、不掃 `.claude/skills`（[官方文件](https://learn.chatgpt.com/docs/build-skills)與 0.180.0 [原始碼](https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/ext/skills/src/host_roots.rs)一致），pi 要在 `settings.json` 自行指定才會讀 `.claude/skills`（[官方文件](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/skills.md)），只有 OpenCode 預設就讀。
- **Codex 的 skill 不能只靠 `description` 觸發**：CLI 0.176.0 起，給模型的初始 skill 清單預設只有名稱與路徑、不含 `description`。要改用能描述任務的名稱、用 `$skill` 點名，或在 `config.toml` 的 `[features]` 設 `omit_skill_descriptions = false` 後重啟（[官方文件](https://learn.chatgpt.com/docs/build-skills)一手，未實測）。
- **Claude Code 專屬、另三家都沒有的只剩兩項**：`.claude/rules/` 的 `paths` glob 與 `@` 匯入，細節見 [[Coding-agent-指示檔與規則載入機制對照]]。hooks 則相反，Codex 的事件名與 `CLAUDE_PLUGIN_ROOT` 都與 Claude Code 相容。
- **Codex 的 `rules` 是另一個東西**：`~/.codex/rules/*.rules` 是 Starlark 寫的 exec policy（哪些指令可在沙箱外跑），與 Claude Code 的規則檔同名不同物，查文件時別混。
- **自動審核的做法不同**：Codex 把越界 approval 交給另一個 Codex agent 審，Claude Code 的 auto mode 用分類器判斷放行與否（見 [[Claude-Code-放手運行的安全與驗證]]），OpenCode、pi 是人審或不審。兩家的預設都要留意：
  - **Codex**：CLI 0.180.0 起，使用 OpenAI 端點、權限為 `workspace-write`、核准政策支援且沒有指定 reviewer 的 session 預設就走自動審核；想自己審要設 `approvals_reviewer = "user"`（[release notes](https://github.com/openai/codex/releases/tag/rust-v0.180.0)、[PR #68884](https://github.com/openai/codex/pull/68884) 一手，未實測）。0.176.0 才剛改成預設由使用者審，[Auto-review 文件](https://learn.chatgpt.com/docs/sandboxing/auto-review)也仍這樣寫，預設可能再變。
  - **Claude Code**：v2.1.283 起，終端機與 VS Code 的互動 session 不分方案都預設從 auto mode 開始；`claude -p` 與 Agent SDK 仍從 `default` 模式開始，需核准的呼叫沒人核准就拒絕（[官方文件](https://code.claude.com/docs/en/permission-modes)一手，未實測）。
- **OpenCode v2 的暫時性退化**：不跑 LSP、無診斷；v1 plugin 全數失效。session 分享則不屬暫時性退化：該服務已停止，退回 v1 也沒有（[release notes](https://github.com/anomalyco/opencode/releases/tag/v1.19.1)）。挑 OpenCode 時要分清看的是 v1 還 v2 文件。
- **用 pi 登入 Claude 訂閱會另外花錢**：[v1.11.0 原始碼](https://github.com/earendil-works/pi/blob/v1.11.0/packages/ai/src/providers/anthropic.ts)仍有「Anthropic (Claude Pro/Max)」訂閱登入，[登入後的警告](https://github.com/earendil-works/pi/blob/v1.11.0/packages/coding-agent/src/modes/interactive/interactive-mode.ts)寫明走 extra usage、按 token 計費、不算方案額度。[subscriptions 文件](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/subscriptions.md)的清單已不列 Claude Pro／Max，但功能還在（2026-12-24，官方原始碼一手，未實際登入）。是否合規仍受 Anthropic 條款限制。
- **Claude Code 是唯一閉源**，也是唯一只跑單一模型家族的。

## 關聯

- [[pi-與-OpenCode-v2-比較]]——該頁是兩家的取捨摘要；本頁把兩家放進四家矩陣。
- [[Coding-agent-指示檔與規則載入機制對照]]——本頁「指示檔」列的展開版，含 Cursor 與 Copilot。
- [[LLM-方案定價與-coding-agent-比較]]——本頁「訂閱／登入」列只記結論；訂閱額度能否給第三方工具的依據與合規風險、用量窗口差異與選購推薦在該頁，價格回官網查。
- [[訊息平台到-coding-agent-的獨立-gateway]]——第三方訊息橋盤點，依與 agent 綁定的緊密度分層。
- [[Codex-Windows-App-與-WSL-共用對話]]——Windows／WSL 之間共用 Codex 對話的做法：本機曾用 `CODEX_HOME` 共用、2026-12-14 已撤回；該頁另記 App 內建的 WSL 連線（未實測）與 SQLite 衝突處理。
