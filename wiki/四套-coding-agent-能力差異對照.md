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

2026-09-22 回答「Claude Code、Codex、pi、OpenCode 有哪些差異」的 Query 回存。四家各由一個 subagent 只讀官方文件蒐集（Claude Code：code.claude.com；Codex：developers.openai.com/codex（2026-10 起 308 永久轉址至 learn.chatgpt.com/docs/，舊連結仍可達）；OpenCode：opencode.ai/docs 與 /v2/docs；pi：earendil-works/pi 的 README 與 docs），主 agent 彙整並就已知錯誤修正。**強度**：文件層事實「高」；「文件未載」不等於「沒有」；本頁不含實測。Claude Code 那份 subagent 回報有兩處與官方文件相反（PreToolUse 可否阻擋、模型清單過時），已按主 agent 知識修正並標註。

**一句話**：Codex 在 2026 年已把 Claude Code 的擴充面（hooks、subagent、plugin marketplace、skills）幾乎一比一補齊，兩者差在**閉源 vs Apache-2.0**與**訂閱借給第三方的條件**（Codex 明文開放給支援的 app，Claude Code 由 Anthropic 個別決定，見下表訂閱／登入列）；OpenCode 走 client-server 與 75+ provider，代價是 v2 剛重寫、plugin 生態歸零且暫失 LSP；pi 刻意不做 subagent、permission、plan、todo、背景 bash，一切靠 in-process TypeScript extension（MCP 原本也不做，v0.99.0 起改為可停用的 built-in extension）。

## 總表

只列會影響選擇的維度；session、worktree、SDK、client、provider 清單等功能細節查各家官方文件。

| 維度 | Claude Code | Codex CLI | OpenCode v2 | pi |
|---|---|---|---|---|
| 指示檔 | `CLAUDE.md`／`AGENTS.md` 階層、`@` 匯入、`.claude/rules/*.md` 的 `paths` glob | `AGENTS.md` 每目錄一檔、root→cwd 串接、有 32 KiB 上限（超過會警告並截斷）、無 `@`、無 glob | `AGENTS.md`，某目錄沒有就讀該目錄的 `CLAUDE.md`（[官方文件](https://opencode.ai/docs/instructions/)一手，未實測）；子目錄檔在 agent 讀到該區時**延遲載入** | `AGENTS.md`／`CLAUDE.md` cwd 往上串接；`SYSTEM.md` 可整個取代 system prompt |
| Skills | `SKILL.md`，personal／project／plugin 三層 | `SKILL.md`，只掃 `.agents/skills` 等自家位置；CLI 0.176.0 起，給模型的初始 skill 清單預設只有名稱與路徑、不含 `description`，只寫在 `description` 裡的觸發條件不再能讓它自動觸發，要改用能描述任務的名稱、用 `$skill` 點名，或在 `config.toml` 的 `[features]` 設 `omit_skill_descriptions = false` 後重啟（[官方文件](https://learn.chatgpt.com/docs/build-skills)一手，未實測） | `SKILL.md`，預設就讀 `.claude/skills` 與 `.agents/skills` | `SKILL.md`（agentskills.io），`settings.json` 可指到 `~/.claude/skills`、`~/.codex/skills` 借用 |
| Hooks | `settings.json`；PreToolUse 可阻擋 | 事件名與 Claude Code 幾乎同名；非受管 hook 須先 `/hooks` 信任；相容 `CLAUDE_PLUGIN_ROOT` 環境變數 | 寫成 plugin 的 `ctx.*.hook()`；**v1 plugin 在 v2 不能跑** | extension 事件，可擋 `tool_call`、改 `tool_result`、改送模型的 context、改 TUI 任何區塊 |
| MCP | 內建 | 內建 | 內建 | v0.99.0 起為 built-in extension，可在 `pi config` 以 `-builtin:mcp` 關閉（[v0.99.0 release](https://github.com/earendil-works/pi/releases/tag/v0.99.0)） |
| Subagent | 內建，可自訂 | 內建，可自訂，繼承父沙箱 | 內建，可自訂 | **無內建**，[README](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/README.md) 建議叫 pi 自己做一個，或安裝 package |
| Plugin 分發 | 官方與社群 marketplace | marketplace，與 ChatGPT 共用目錄 | **無官方 marketplace**，只有 ecosystem 清單 | 無專屬 registry，pi.dev/packages 只是 npm keyword 目錄 |
| 權限與沙箱 | permission mode 加 allow／deny 規則；有 OS 級沙箱（Linux、macOS） | approval 與 sandbox 分開設定；有 OS 級沙箱，Windows 也有原生實作（[官方文件](https://learn.chatgpt.com/docs/windows/windows-sandbox)）；**Guardian**：越界請求交另一個 Codex reviewer 依政策自動審。CLI 0.180.0 起，使用 OpenAI 端點、權限為 `workspace-write`、核准政策支援且沒有指定 reviewer 的 session 預設就走這種自動審核；想自己審要設 `approvals_reviewer = "user"`（[release notes](https://github.com/openai/codex/releases/tag/rust-v0.180.0)、[PR #68884](https://github.com/openai/codex/pull/68884) 一手，未實測；0.176.0 才剛改成預設由使用者審，[Auto-review 文件](https://learn.chatgpt.com/docs/sandboxing/auto-review)也仍這樣寫，預設可能再變） | `permissions` 規則；**OS 級沙箱文件未載** | **無 permission 提示、無沙箱**（明言 intentional）；官方要你跑容器（micro-VM／Docker／OpenShell）；project trust 只是載入守門 |
| 授權 | **閉源** | **Apache-2.0**（CLI、SDK、app-server；IDE extension 與 cloud 不開源） | **MIT** | **MIT**（Earendil Inc.） |
| 訂閱／登入 | Pro／Max OAuth 或 API key；**訂閱不可給第三方 harness**——**已被取代（2026-12-24）**：不是一律禁止。官方首選 API key 或 linked billing；Anthropic 可自行決定讓已開啟 usage credits 的付費訂戶使用某些第三方工具，但可能改扣 usage credits、另外花錢。偽裝身分，或想把第三方流量算進訂閱額度的工具仍被禁止（[官方說明](https://support.claude.com/en/articles/13189465)一手，沒有列出哪些工具獲准） | Sign in with ChatGPT 或 API key（API key 無 cloud 功能）；官方 [Sign in with ChatGPT 文件](https://learn.chatgpt.com/docs/sign-in-with-chatgpt)明載可讓支援的第三方 app 使用方案額度，限 Go／Plus／Pro／Business 合資格訂閱者，計入 Codex／ChatGPT Work 用量；開源整合列 OpenClaw、OpenCode、Pi、T3 | `/connect` ChatGPT Plus／Pro 可；**Claude 訂閱：官方明寫 Anthropic 禁止**，1.3.0 起不再內建該 plugin——**已被取代（2026-11-30）**：OpenCode v2.2.3（2026-10-30）起內建 Claude Agent provider，經本機 Claude Code（須 2.1.248 以上，先 `claude auth login`）使用其登入，官方成本表寫 Claude 訂閱由方案涵蓋（[claude-agent 文件](https://github.com/anomalyco/opencode/blob/dev/services/site/src/docs/content/claude-agent.mdx)、[PR #58782](https://github.com/anomalyco/opencode/pull/58782)；OpenCode 單方文件，未實測）。這是 OpenCode 現況改變，不代表 Anthropic 允許：[Anthropic 條款](https://code.claude.com/docs/en/legal-and-compliance)仍禁止第三方開發者提供 Claude.ai 登入或代用戶經方案憑證送請求，此路徑的**合規性未明** | `/login` OAuth：ChatGPT、Claude Pro／Max（**走 extra usage 按 token 計費、不算 plan 額度**）、Copilot、xAI、OpenRouter 等。**已被取代（2026-12-21）**：[pi subscriptions 文件](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/subscriptions.md)的**清單已不列 Claude Pro／Max**，但只是文件不列，登入功能還在：[v1.11.0 原始碼](https://github.com/earendil-works/pi/blob/v1.11.0/packages/ai/src/providers/anthropic.ts)仍有「Anthropic (Claude Pro/Max)」訂閱登入，[登入後的警告](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/src/modes/interactive/interactive-mode.ts)也仍寫明走 extra usage、按 token 計費、不算方案額度，所以用了會另外花錢（2026-12-24，官方原始碼一手，未實際登入；是否合規仍受 Anthropic 條款限制）。其餘可登入的方案查同一份文件 |

## 值得單獨記的差異

- **Code Mode（模型寫程式串工具）：Codex 可能預設就開，Claude Code 要自己開**。Codex 的使用者旗標 `code_mode` 標著開發中、預設關，但[模型目錄的 `tool_mode` 優先於旗標](https://github.com/openai/codex/blob/d32c2ba608b18f82c92cb266ab51060d4059212c/codex-rs/core/src/tools/mod.rs)，而[內建目錄](https://github.com/openai/codex/blob/d32c2ba608b18f82c92cb266ab51060d4059212c/codex-rs/models-manager/models.json)幾乎每個模型都設 `code_mode_only`，所以實際上多半已在用。Claude Code 的 [Code Mode](https://code.claude.com/docs/en/code-mode) 則是要設環境變數才開的實驗功能。（Codex 部分為 2026-11-17 讀原始碼的推論，官方使用者文件查不到；伺服器可能下發別的目錄，未實測。）
- **Codex 補齊擴充面的速度**：hooks 事件名與 `CLAUDE_PLUGIN_ROOT` 都與 Claude Code 相容。skill 目錄則不相容：Codex 只掃 `.agents/skills` 等自家位置、不掃 `.claude/skills`（[官方文件](https://learn.chatgpt.com/docs/build-skills)與 0.180.0 [原始碼](https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/ext/skills/src/host_roots.rs)一致），pi 要在 `settings.json` 自行指定才會讀（[官方文件](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/skills.md)），只有 OpenCode 預設就讀。要讓這三家共用同一份 skill，放 `.agents/skills`。Claude Code 專屬且三家都沒有的只剩 `.claude/rules/` 的 `paths` glob 與 `@` 匯入，細節見 [[Coding-agent-指示檔與規則載入機制對照]]。
- **Codex 的 `rules` 是另一個東西**：`~/.codex/rules/*.rules` 是 Starlark 寫的 exec policy（哪些指令可在沙箱外跑），與 Claude Code 的規則檔同名不同物，查文件時別混。
- **自動審核的做法不同**：Codex 的 Guardian／auto_review 把越界 approval 交給另一個 Codex agent 依政策審；Claude Code 的 auto mode 改用分類器自動判斷放行與否（見 [[Claude-Code-放手運行的安全與驗證]]），且 v2.1.283 起，終端機與 VS Code 的互動 session 不分方案都預設從 auto mode 開始，`claude -p` 與 Agent SDK 仍從 `default` 模式開始（需核准的呼叫沒人核准就拒絕；[官方文件](https://code.claude.com/docs/en/permission-modes)一手，未實測）；OpenCode、pi 是人審或不審。
- **OpenCode v2 的暫時性退化**：不跑 LSP、無診斷；v1 plugin 全數失效。session 分享則不屬暫時性退化：該服務已停止，退回 v1 也沒有（[release notes](https://github.com/anomalyco/opencode/releases/tag/v1.19.1)）。挑 OpenCode 時要分清看的是 v1 還 v2 文件。
- **pi 的 Claude 訂閱登入是灰色地帶**：文件說可登入但走 extra usage 計費；OpenCode 文件則直接引 Anthropic 禁止條款而下架。兩家對同一件事的處理相反，引用前看清楚各自措辭。**已被取代（2026-11-30）**：OpenCode 現已內建經本機 Claude Code 的 Claude Agent provider（見上表訂閱列），「下架、兩家處理相反」只描述其舊有的 OAuth plugin；Anthropic 禁止條款仍在，合規性未明。pi 的訂閱文件則已不再列 Claude Pro／Max，但登入功能與 extra usage 計費仍在。
- **Claude Code 是唯一閉源**，也是唯一只跑單一模型家族的。

## 關聯

- [[pi-與-OpenCode-v2-比較]]——該頁是兩家的取捨摘要；本頁把兩家放進四家矩陣。
- [[Coding-agent-指示檔與規則載入機制對照]]——本頁「指示檔」列的展開版，含 Cursor 與 Copilot。
- [[LLM-方案定價與-coding-agent-比較]]——本頁「訂閱／登入」列只記能否登入；訂閱額度能否給第三方工具、用量窗口差異與選購推薦在該頁，價格回官網查。
- [[訊息平台到-coding-agent-的獨立-gateway]]——第三方訊息橋盤點，依與 agent 綁定的緊密度分層。

- [[Codex-Windows-App-與-WSL-共用對話]]——Windows／WSL 之間共用 Codex 對話的設定與本機驗證，補充環境邊界的另一個案例。
