---
title: Codex Windows App 與 WSL 共用對話
description: 讓 Windows App 與 WSL CLI 看到同一份 Codex 對話：已撤回的 CODEX_HOME 設定、SQLite 衝突修正與內建 WSL 連線
created: 2026-10-13
updated: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - dev-environment
  - wsl
---

**現況（2026-12-24）**：

- 本機已不再共用。曾用 `CODEX_HOME` 指向 Windows 的 `.codex`，當時實測可列出對話，2026-12-14 撤回，因為 Orca 的 hook 寫在 WSL 的 `~/.codex`。
- 現在想共用，先試 Windows App 內建的 `WSL: <發行版>` 連線，它讀寫的就是 WSL CLI 的預設位置（由社群回報推論，未實測）。
- 遇到 SQLite migration 錯誤，先把 App 與 WSL CLI 都升到 0.174.0 以上，仍失敗再改用獨立資料庫。

## 問題與原理

Windows App 預設使用 `%USERPROFILE%\.codex`，WSL CLI 預設使用 Linux 的 `~/.codex`，所以登入同一帳號也不會自動共用本地對話。`codex resume --all` 解除工作目錄篩選，不能自行跨到另一份 Codex home。官方提供以 `CODEX_HOME` 指向 Windows 資料夾的共用方法，見 [Windows 官方說明](https://learn.chatgpt.com/docs/windows/windows-app#share-config-auth-and-sessions-with-wsl)。**證據：官方文件；行為仍須依目前安裝版本驗證。**

## App 內建的 WSL 連線（2026 年 11 月起）

Windows App 原本可把 agent 切到 WSL 執行，對話仍存在 Windows 的 `.codex`。2026 年 11 月的更新起，多名使用者回報這個模式被標為已棄用（[#61598](https://github.com/openai/codex/issues/61598)、[#60054](https://github.com/openai/codex/issues/60054)），專案被自動遷移到獨立的 `WSL: <發行版>` 連線（[#62735](https://github.com/openai/codex/issues/62735)）。新連線讀寫發行版內的 `~/.codex`，也就是 WSL CLI 的預設位置，因此要共用對話，可以先試這條連線，不必改 `CODEX_HOME`；若 WSL CLI 另設了 `CODEX_SQLITE_HOME`，兩邊的索引仍可能不同（以上兩點是由回報推論，未實測）。

遷移可能不會帶走舊對話：專案顯示「No chats」，但 Windows 端的原始檔還在；12 月版 App 加入的自動復原步驟也有人回報失敗（[#62735](https://github.com/openai/codex/issues/62735)）。遷移前先備份兩邊的 `.codex`，看到空清單時不要刪資料。**證據：多份獨立的社群 issue，沒有 OpenAI 說明；[官方 Windows 文件](https://learn.chatgpt.com/docs/windows/windows-app#windows-subsystem-for-linux-wsl)在 2026-12-24 仍只寫舊的切換方式。**

## 本機設定（2026-10-13 啟用，2026-12-14 撤回一半）

WSL 的 `~/.zshrc`、`~/.bashrc`、`~/.profile` 當時加入下方兩行。**已被取代（2026-12-24）**：`CODEX_HOME` 那行已在 2026-12-14 移除，只留 `CODEX_SQLITE_HOME`（依本機 shell 設定檔與其註解、WSL 索引內容）。

- 撤回理由：Orca（本機用來管理 worktree 與 agent 終端機的工具）的 hook 寫在 WSL 預設的 `~/.codex`，所以 WSL CLI 改回那裡。
- 後果：WSL CLI 不再與 Windows App 共用設定、登入資料與新對話。舊索引仍留有 Windows 端的對話，清單上看得到不代表還在共用。

以下是當時的設定：

```bash
export CODEX_HOME="/mnt/c/Users/Joe/.codex"
export CODEX_SQLITE_HOME="/home/barney/.local/state/codex-wsl-shared"
```

第一行讓 Windows App 與 WSL CLI 共用 Windows 的設定、登入資料與對話檔；第二行讓 WSL 使用獨立資料庫。專案與 CLI 程式執行仍可留在 WSL。上述帳號與路徑是本機值，換機須替換。

### 為什麼要獨立的 SQLite 資料庫

直接共用 Windows 資料庫時，WSL app-server 回報 `failed to initialize sqlite state runtime`。唯讀比較確認 Windows 與 Linux 資料庫的 migration checksum 不同，與 [社群 issue #23251](https://github.com/openai/codex/issues/23251) 的問題吻合；**本次未追查底層完整錯誤，因此不能把 checksum 差異當成已證明的唯一根因**。改用獨立 `CODEX_SQLITE_HOME` 後 app-server 正常啟動並可列出對話。**證據：單一本機實測；不是所有版本通用保證。**

這類 checksum 不符的一個成因已在 Codex 0.174.0 修正：migration SQL 是逐位元組計算雜湊，CRLF 與 LF 換行的建置會得到不同結果，新版兩種都接受（[PR #65029](https://github.com/openai/codex/pull/65029)）。所以遇到 migration 錯誤時，先把 App 與 WSL CLI 都升到 0.174.0 以上，仍失敗再考慮獨立資料庫。**證據：官方 PR 與 [release notes](https://github.com/openai/codex/releases/tag/rust-v0.174.0)；PR 沒有提到 WSL 共用情境，#23251 也尚未關閉，未在本機實測。**

已備份三個 shell 設定檔，檔名為原名加 `.codex-share-backup-<時間戳>`。原本 `/home/barney/.codex` 保留，未刪除、未合併；Windows 的既有資料庫未作修復或搬移。

## 使用與驗證結果

以下是 2026-10-13 兩個變數都啟用時的結果。

開新 WSL 終端後執行：

```bash
codex resume --all
```

- 新的 zsh 已驗證讀到上述兩個環境變數；既有 shell／已啟動的對話不會自動切換。
- app-server 的 `thread/list` 實測成功列出 Windows `sessions/` 下的 3 筆對話，回傳來源為 `vscode`。
- 使用者於 2026-10-13 回覆「看起來可以」，確認此設定能解決當下看不到紀錄的需求。
- **未驗證全部 App 對話都會列出，也未逐筆測試續接成功；不能宣稱兩邊完整同步。** 獨立資料庫是本機 workaround，未確認所有索引與其他狀態的跨端一致性。

若看得到對話卻無法續接，應保留錯誤訊息再排查；另有 [Windows／WSL 路徑轉換 issue #42292](https://github.com/openai/codex/issues/42292)，不應先刪除資料庫。回復原本 WSL home 時，移除上述兩行並開新終端；若父程序仍傳入 `CODEX_HOME`，也須清除該環境變數。

## 延伸

- [[四套-coding-agent-能力差異對照]] 提供 Codex CLI 與其他三套 agent 的差異背景；本頁補充 Windows／WSL 本地 session 儲存的實測。
- [[WSL-剪貼簿貼圖到-Claude-Code]] 是另一個 Windows／WSL 邊界案例：同一部電腦的兩個環境仍須處理不同的資料與介面。
