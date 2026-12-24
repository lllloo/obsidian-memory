---
title: Claude in Chrome 在 WSL 的實際行為
description: 官方文件寫 WSL 不支援，但只有 /chrome 畫面擋 WSL；--chrome 旗標經雲端 bridge 配對，實測可連 Windows 的 Chrome
created: 2026-12-22
updated: 2026-12-24
source: https://code.claude.com/docs/en/chrome
parent: "[[wiki/01.index]]"
tags:
  - claude-code
  - wsl
---

在 WSL2 裡跑 Claude Code 想用 Claude in Chrome，官方文件的答案是「不支援」，實際行為卻分成兩條路：`/chrome` 設定畫面擋 WSL，啟動旗標 `claude --chrome` 不擋，而且能直接操作 Windows 主機上的 Chrome。這是文件沒寫的行為，隨時可能改，引用前先看下方的證據強度。

## 兩條路的差別

| 入口 | 在 WSL 的行為 | 依據 |
|---|---|---|
| session 內的 `/chrome` 設定畫面 | 顯示不支援，無法從這裡檢查或管理連線 | 社群回報；本機 binary 內含「Claude in Chrome is not supported in WSL」字串 |
| 啟動旗標 `claude --chrome` | 啟動 `claude-in-chrome` MCP server，第一次呼叫瀏覽器工具時連上 bridge 並配對 | 本機實測（見下節） |

## 為什麼旗標這條路不受 WSL 邊界影響

連線不走 Chrome 的 native messaging。Claude Code 與擴充功能各自對外連到 `wss://bridge.claudeusercontent.com`，由 bridge 依 claude.ai 帳號把兩邊配對。兩端都是往外連，所以 WSL 與 Windows 之間不需要任何本機通道，也不需要 WSLg、`.bat` 橋接或改登錄檔——那些是早期走 native messaging 時的繞法。

Claude Code 在 WSL 仍會把 native messaging 設定檔寫進 Linux 側的 `~/.config/google-chrome/NativeMessagingHosts/`，Windows 的 Chrome 不會讀它；這個檔案與 bridge 這條路無關。

由此推論（未實測）：可連線的對象是「擴充功能已登入同一個 claude.ai 帳號與組織、且目前在線」的瀏覽器，與它在哪台機器、哪個作業系統、是否同網段無關。

## 證據與強度

- **官方文件**：[Use Claude Code with Chrome](https://code.claude.com/docs/en/chrome) 把 WSL 列在不支援的環境清單（2026-12-22 讀取）。同清單還有 API key／`claude setup-token` 登入與第三方 provider。
- **本機實測（單次、單機，2026-12-22）**：WSL2 Ubuntu 24.04、Claude Code 2.1.354、Windows 主機的 Chrome 裝有擴充功能 1.0.121。以 `claude --chrome --debug-file <檔案> -p` 讓 session 呼叫一次 `tabs_context_mcp`，debug log 依序出現連線 bridge、不到一秒完成配對、bridge 回傳擴充功能清單（只有一筆，`osPlatform` 為 Windows）、自動選用唯一的那一個、工具呼叫送達並取得回應。**只驗證了這一個唯讀工具**；導覽、截圖、點擊等沒有在本機測。
- **社群回報（非 Anthropic 員工，未獲官方確認）**：[#93124](https://github.com/anthropics/claude-code/issues/93124) 與 [#79655](https://github.com/anthropics/claude-code/issues/79655) 的留言指出 WSL 檢查只在 `/chrome` 畫面，並回報從 WSL 對 Windows Chrome 做導覽、截圖、讀 console、從 WSL 路徑上傳檔案都可行；最新一筆在 2026-12-21。多個擴充功能同時在線時可用環境變數 `CLAUDE_CHROME_PAIRED_DEVICE_ID` 指定——本機 binary 有這個字串，但沒有實測。
- **官方處理狀態**：要求正式支援的 #79655 於 2026-12-04 因久無動靜被自動關閉（not planned）；#93124 仍開著。指出文件與 changelog 說法不一致的 [#18061](https://github.com/anthropics/claude-code/issues/18061) 也是 not planned 關閉。

## 使用條件

- Claude Code 以 `/login` 登入；API key 不行。
- 擴充功能登入的 claude.ai 帳號要與 Claude Code 相同。Chrome 設定檔登入的 Google 帳號是另一回事，不能拿來判斷。
- 帳號若屬於多個 claude.ai 組織，兩邊選的組織也要相同，否則瀏覽器工具會回「Browser extension is not connected」。先用 `/status` 的 `Organization` 列確認 Claude Code 端，不同才到擴充功能登出、改選同一組織；登出會清掉擴充功能裡存的 shortcuts 與排程任務（[官方文件](https://code.claude.com/docs/en/chrome#extension-signed-in-to-a-different-organization)；該節未提 WSL，套用到 WSL 屬推論）。
- 組織有設 IP allowlist 時，連往 `bridge.claudeusercontent.com` 的出口位址不在清單內，也會出現同一個錯誤，要由網管調整出口或清單（[官方網路設定文件](https://code.claude.com/docs/en/network-config#organization-ip-allowlists-and-proxy-egress)）。
- 驗證方式：`claude --chrome --debug`，log 出現 `Connecting to bridge` 與 `Paired with` 即連上。只有一個擴充功能在線時會自動選用。

## 已知限制

- Desktop app 的 Code 分頁開 WSL 路徑專案時，這條路不適用（#93124 的主訴，社群回報）。
- `/chrome` 畫面在 WSL 用不了，連線狀態只能從 debug log 看。
- 行為未列入文件，Anthropic 沒有承諾維持。

## 這頁與 vault 其他頁的關係

[[WSL-剪貼簿貼圖到-Claude-Code]] 是另一個 WSL 與 Windows 邊界上的 Claude Code 問題，那邊的根因在本機的剪貼簿格式；本頁的情況相反，因為連線繞到雲端 bridge，本機邊界反而不構成阻礙。另外，開著 [Code Mode](https://code.claude.com/docs/en/code-mode) 時不能用 Claude in Chrome，那是功能互斥，與 WSL 無關。
