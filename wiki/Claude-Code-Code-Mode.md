---
title: Claude Code Code Mode
description: Claude Code 的實驗功能：模型改寫 JavaScript 一次串多個工具呼叫，說明運作、開關、權限與 hook 行為、適用限制
created: 2026-11-17
updated: 2026-12-24
verified: 2026-12-24
source: https://code.claude.com/docs/en/code-mode
parent: "[[wiki/01.index]]"
tags:
  - claude-code
  - coding-agent
  - ai-agent
---

2026-11-17 回答「什麼是 Claude Code Code Mode」的 Query 回存。**證據強度**：官方 [Code Mode 文件](https://code.claude.com/docs/en/code-mode)與官方 [CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) 一手；未實測。官方標明為**實驗功能、預設關閉、任何版本都可能改或移除**，引用前先回查文件。

## 是什麼

一般模式下 Claude 一次發一個工具呼叫（Bash、Read、Edit…），讀完結果再決定下一步。Code Mode 下 Claude 改寫一段 JavaScript，由 Claude Code 在 session 內執行，程式裡把工具當函式呼叫——一段程式就能平行跑多個指令、把前一個結果餵給下一個、只回傳模型需要讀的部分。官方範例：

```javascript
const files = await $`rg -l "function retryPolicy" src`.text();
const target = files.trim().split("\n")[0];
await edit(target, "maxAttempts: 3", "maxAttempts: 5");
({ edited: target, tests: $`npm test -- retryPolicy`.nothrow() });
```

對話裡看到的仍是工具呼叫（如 edit 的 diff），程式本身要按 `Ctrl+O` 開 transcript viewer，展開 **Code** 列才看得到。執行程式的工具名是 `REPL`。

這與 Cloudflare 2025-09 提出的 [Code Mode](https://blog.cloudflare.com/code-mode/) 同一思路：把工具轉成程式 API 讓模型寫碼呼叫，理由是模型看過的真實程式碼遠多於工具呼叫範例（Cloudflare 原文主張，非獨立實證）。同名機制另見 [[四套-coding-agent-能力差異對照]] MCP 列記的 pi codemode（QuickJS 沙箱平行呼叫 MCP 工具），以及 OpenClaw 2.0 的 Code Mode（同樣實驗、預設關，見 `raw/fetched/OpenClaw-2.0-Release-Notes.md`）。

**OpenAI Codex CLI 也有，且走得更深**（2026-11-17 讀 openai/codex 官方 repo 原始碼，commit `d32c2ba`；官方使用者文件索引查無 Code Mode 專頁，changelog 只有 PR 級條目；未實測）：

- 早期的 `js_repl` 旗標已標為 Removed，改由 `code_mode`／`code_mode_only` 取代（[features/src/lib.rs](https://github.com/openai/codex/blob/d32c2ba608b18f82c92cb266ab51060d4059212c/codex-rs/features/src/lib.rs)）。`code_mode_only` 讓模型只看得到 `exec`、`wait` 兩個入口，其餘工具都從 JS 內呼叫；JS 跑在獨立 host process 的 V8（啟用 V8 sandbox），失敗時退回 in-process V8。
- 使用者旗標 `code_mode` 仍標 UnderDevelopment、預設關，**但模型 metadata 的 `tool_mode` 優先於旗標**（[core/src/tools/mod.rs](https://github.com/openai/codex/blob/d32c2ba608b18f82c92cb266ab51060d4059212c/codex-rs/core/src/tools/mod.rs)），而內建模型目錄幾乎每個模型都設 `code_mode_only`，只有一個舊模型例外（[models-manager/models.json](https://github.com/openai/codex/blob/d32c2ba608b18f82c92cb266ab51060d4059212c/codex-rs/models-manager/models.json)）。推論：Codex 用這些模型時實際上預設就在 Code Mode Only；但內建目錄可能被伺服器下發的目錄覆蓋，實際值未實測。
- 對照之下，Claude Code 是使用者 opt-in 的實驗功能；Codex 則由模型目錄決定、使用者旗標只是後備。

## 適合的工作

官方建議用在需要很多相關工具呼叫的任務：跨多檔重複的修改、要先過濾再讀的搜尋結果、可同時跑的獨立指令。

## 開與關

- **開**：環境變數 `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1`，可設在 shell 或使用者層 `~/.claude/settings.json` 的 `env`。**專案層 settings 裡設這個變數會被忽略**——clone 下來的 repo 不能替你打開。首次會要求確認，開啟後 session 頂端顯示 `Code Mode (experimental) is on`。
- **關**：移除該變數或設為 `0`；任一處為 `0` 就優先關閉。
- **組織封鎖**：managed settings 的 `env` 設 `0`；managed settings **只能關、不能替使用者開**。使用者若可能連雲端供應商，要用 [MDM 或 managed settings 檔](https://code.claude.com/docs/en/code-mode)下發：使用者在 shell 或使用者設定加上 provider 變數後，可能收不到 server-managed settings 而仍能啟動 Code Mode。
- **resume 綁定**：Code Mode session 只能在終端、且變數仍為 `1` 時 `--continue`／`--resume`；反之一般 session 開了變數也不會變成 Code Mode。

## 前提條件（行為分水嶺，確切清單回查官方文件）

- CHANGELOG 記載於 v2.1.323 加入；更舊版本不會啟用。與 agent teams 並用另需較新版本（文件標 v2.1.326）。
- 只走 Anthropic 直連的訂閱或 Console 帳號：gateway、Bedrock、Vertex 類雲端、Foundry、自訂 `ANTHROPIC_BASE_URL`、`apiKeyHelper` 都不行；HIPAA 與 ZDR 組織不行。**已被取代（2026-11-30）**：v2.1.331 起終端 session 也支援 Amazon Bedrock、Google Cloud Agent Platform、Microsoft Foundry、Claude Platform on AWS（[CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）；gateway／proxy、Claude for Government、直連 Anthropic 時的 API key helper 仍不行，HIPAA 與 ZDR 限制不變。若以 Enterprise Admin Console 登入連雲端供應商，只限 Agent Platform 或不走 Mantle endpoint 的 Bedrock（[requirements](https://code.claude.com/docs/en/code-mode#requirements)；官方文件一手、未實測）。
- 只支援官方文件列出的較新模型；只在終端互動式 `claude` 能用，`-p`、Agent SDK、VS Code 面板、Desktop app、雲端 session 都不行；需 native build。
- 開 OpenTelemetry export 或 `DISABLE_TELEMETRY`（關掉 feature flag 抓取）時無法啟動。**已被取代（2026-11-30）**：v2.1.329 起，關 telemetry、關 feature flag 抓取，或開 OpenTelemetry events／metrics 都能啟動；只有 OpenTelemetry **tracing** 在任何版本都必須關著（[requirements](https://code.claude.com/docs/en/code-mode#requirements)、[CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)）。**已被取代（2026-12-24）**：tracing 的限制也已解除——v2.1.333 起開著 OpenTelemetry tracing 也能啟動，程式發出的每個工具呼叫各有自己的 span；更舊版本才需要關 tracing（[requirements](https://code.claude.com/docs/en/code-mode#requirements) 的 Telemetry settings 條、[CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)；官方文件與 CHANGELOG 一手核對、未實測）。啟動失敗時 session 頂端與 `/status` 會寫原因，官方文件有原因對照表。

## 權限與 hook：檢查單位改變了

- 程式內每個工具呼叫**仍以原本工具名**（如 `Bash`）經過 `deny`／`ask` 規則與 `PreToolUse` hook。
- **auto mode 的 classifier 審的是整段程式、不是每個呼叫**，看不到執行期才算出的值（例如從搜尋結果取出的路徑）。必須管住的呼叫要靠規則或 hook，不能只靠 classifier。其他模式則程式直接開跑、照該模式逐個呼叫詢問。
- 要審程式本身，`PreToolUse` hook 匹配 `REPL`、讀 `tool_input.code`。
- shell 指令到 hook 時可能被組合成 `cd 'app' && git push` 這種形式，判斷 shell 的 hook 要逐段檢查（與 [[Claude-Code-Hook-能力邊界]] 談的 hook 輸出契約相關）。
- hook 失敗行為比平常嚴：程式發出的呼叫遇 `PreToolUse` hook 起不來或逾時，即使沒設 `onFailure` 也會被拒；想放行要顯式設 `"onFailure": "continue"`。**已被取代（2026-11-30）**：v2.1.329 起，未設 `onFailure` 的 `command`／`http` hook **只有逾時才預設拒絕**；起不來、腳本不存在等其他失敗，呼叫會繼續走權限檢查（少數例外：session 中途關掉 feature flag 抓取後仍可能被拒）。要當硬閘門必須顯式設 `"onFailure": "block"`，同一 hook 出現在多個設定檔時各檔要設同值。`agent` hook 沒給決定就結束，也算未完成而被拒（[官方對照表](https://code.claude.com/docs/en/code-mode#tool-call-ran-after-a-hook-failed)、[CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)，未實測）。
- 背景執行時 `UserPromptSubmit` hook 也會跑在程式輸出上（`source` 為 `poll_event`），可能擋掉輸出。**已被取代（2026-11-30）**：v2.1.328 起 `UserPromptSubmit` hook（含 managed settings 設的）不再收到程式輸出，**靠它檢查或遮蔽輸出的舊寫法會失效**；要改用匹配 `REPL` 的 `PostToolUse` hook，回傳 `updatedToolOutput`（[官方遷移說明](https://code.claude.com/docs/en/code-mode#move-a-check-from-a-userpromptsubmit-hook)）。該 hook 若崩潰、逾時或輸出無效 JSON，Claude 仍會拿到原始輸出。

## 其他限制

- 前景執行等程式跑完，**上限十分鐘**（含停在權限詢問的時間。**已被取代（2026-11-30）**：v2.1.328 起，Manual 與 `acceptEdits` 模式下停在工具權限詢問的時間[不計入](https://code.claude.com/docs/en/code-mode#long-running-code)）；session 以 auto 或 `bypassPermissions` 啟動時程式可轉背景，最長兩小時，期間可繼續對話。
- 不能用 Remote Control、Claude in Chrome、computer use；不能移到 Desktop app 或轉背景 session。
