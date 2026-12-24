---
title: WSL 剪貼簿貼圖到 Claude Code
description: WSL2 按 Alt+V 貼圖「閃一下沒反應」的舊版解碼層根因與 BMP 轉 PNG daemon 解法；新版實測可直接貼，daemon 已停用
created: 2026-07-30
updated: 2026-12-24
verified: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - claude-code
  - wsl
---

**現況：升級到新版就能直接貼，不需要下面的 daemon。** 本機在 2026-11-30 用 2.1.332 實測可貼，`clip2png` 已停用。Claude Code 團隊成員的說法是 2.1.265 起應可用，低於這版就先升級（[留言](https://github.com/anthropics/claude-code/issues/89223#issuecomment-7290168452)；官方自述只在 Linux 以替代剪貼簿測過，未在 WSL 實測）。以下的根因與解法留給還在用舊版、或貼圖又失效時對照。

**舊版的症狀與根因**：在 WSL2 裡按 `Alt+V`／`Ctrl+V` 貼剪貼簿圖片，會「畫面閃一下、沒有任何文字」。直覺會怪按鍵被終端攔截，但根因在影像解碼層：WSLg 只把 Windows 剪貼簿的圖片曝露成 `image/bmp`，而當時的影像管線讀不了這種 BMP。偵測層放行、解碼層拒收，於是無聲失敗。

## 新版的行為（2026-11-30 實測）

- **取圖鏈已改寫**（唯讀檢查本機 2.1.332 binary）：先列出剪貼簿格式，依 png、jpeg、jpg、webp、gif、bmp 的順序挑一種直接讀取，不再是 `||` 短路串；取到的內容若是 BMP（`BM` 檔頭），會先以內建 Bun.Image 轉成 PNG 再處理。
- **WSLg 的 BI_BITFIELDS BMP 可直接貼**：停掉 `clip2png` 後，`wl-paste -l` 只有 `image/bmp`，取出為 32-bit、compression 3（BI_BITFIELDS）；在 TUI 按 `Alt+V` 出現 `[Image #1]`，送出後模型正確說出底色、色塊顏色與位置。
- **限制**：單張 137×91 合成圖、在 tmux 內跑、未測大圖與真實截圖工具。
- **修正分兩次**：2.1.265 是上述 WSL 貼圖修正；[CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) 2.1.328 修的則是剪貼簿只有 JPEG 等格式時偵測得到卻讀不出（[#98279](https://github.com/anthropics/claude-code/issues/98279)，官方人員留言確認；取圖鏈改寫即出自這次修正，屬推斷）。

## 舊版根因：三層鏈斷在最後一層

以下是 2.1.220 等舊版的行為。

```
① 偵測  grep -E "image/(png|jpeg|jpg|gif|webp|bmp)"   → 命中 image/bmp    ✓ 通過
② 取圖  wl-paste --type image/bmp                      → 落地 BMP 檔       ✓ 通過
③ 解碼  processImage / sharp（只吃 png/jpeg/gif/webp）  → 不認 BMP          ✗ 靜默失敗
```

三個關鍵後果：

- **不會顯示錯誤訊息。** 偵測層已把 `bmp` 列入 grep pattern，所以不觸發「No image found in clipboard」，使用者只看到畫面閃一下。
- **內建的 PowerShell fallback 永遠走不到。** 取圖鏈是 `||` 短路串，第 4 條 `wl-paste --type image/bmp` 先成功，執行流程到不了後面那條用 `System.Windows.Forms.Clipboard` 直讀 Windows 剪貼簿的 fallback。fallback 被 BMP 自己攔在門外。
  - **已被取代（2026-11-30）**：2.1.332 binary 中已無 `wl-paste --type image/bmp` 字串；PowerShell 分支仍在，條件改為兩種 Linux 剪貼簿工具都讀不到圖時才走。有 BMP 時仍先取 BMP，再轉 PNG。
- **按鍵不是元凶。** WSL 下 `Ctrl+V` 與 `Alt+V` 都預設綁定 `chat:imagePaste`（官方 keybindings 文件明文「On WSL, both shortcuts are bound by default」），「畫面閃一下」本身就證明按鍵到得了 TUI。

若按 `Ctrl+V` 完全沒反應，則是另一個問題，依序試：

1. 可能是終端攔走了按鍵，先改用 `Alt+V`（[官方文件](https://code.claude.com/docs/en/interactive-mode)一手）。
2. 若終端是 Windows Terminal，可升級到 [1.24.10921.0](https://github.com/microsoft/terminal/releases/tag/v1.24.10921.0) 以上，貼圖片時它會送出空的貼上訊號，讓 CLI 有機會自己讀圖（官方 release notes 一手，未實測）。
3. 解除它的 `Ctrl+V` 綁定是最後手段：有使用者在 1.23 靠這招恢復貼圖（[#117581](https://github.com/anthropics/claude-code/issues/117581)），但 bash 等 shell 也會失去 `Ctrl+V` 貼上（[#101869 留言](https://github.com/anthropics/claude-code/issues/101869#issuecomment-7018137398)；兩者都是單一使用者自述）。

## 證據與強度

| 主張 | 證據 | 強度 |
|---|---|---|
| 解碼層不支援 BMP | 把剪貼簿抓下的 BMP 餵給 Claude Code 的 Read tool，回「cannot read binary files」，被當二進位垃圾而非圖片 | **一手實測**（2026-07-30、Claude Code 2.1.220、WSL2 Ubuntu-24.04、Windows Terminal）。**已被取代（2026-12-24）**：範圍應縮小為 BI_BITFIELDS 這種 BMP。[CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) 2.1.47 已加入 WSL2 的 BMP 貼圖支援，舊版貼圖流程有 BMP 轉 PNG 這一步，只是遇到 BI_BITFIELDS 會失敗（[#50552](https://github.com/anthropics/claude-code/issues/50552) 與 [#61609 留言](https://github.com/anthropics/claude-code/issues/61609#issuecomment-5362760252)，皆為使用者分析） |
| 偵測層已含 bmp、取圖鏈有四條 | `strings` 直接讀 Claude Code binary，取得完整 grep pattern 與 `xclip`／`wl-paste` 四條取圖指令 | **一手實測**（同上） |
| 格式白名單為 png/jpeg/gif/webp | binary 內緊接 `processImage` 後的字串常數，與 Claude API 可接受的 media type 一致 | 一手實測；白名單用途為推斷 |
| WSL 雙鍵預設綁定 | 官方 keybindings 文件 `chat:imagePaste` 欄 | 一手官方文件 |

**勿引用**：網路搜尋摘要流傳「WSL 貼圖已在 v2.1.157 修好」。[官方 CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) 2.1.157 確有一條 WSL 貼圖修正（`alt+v` keybinding、Windows 11 截圖貼上、從檔案總管拖曳圖片），但 2.1.220 實測仍在解碼層失敗，2026-10 本機較新版 binary 的取圖鏈也仍先跑 `wl-paste --type image/bmp`、之後才輪到 PowerShell 分支（`strings` 讀 binary 所見，未逐版實測）；可用的起點是 2.1.265（團隊成員說法，見篇首）。

## 舊版解法：把 BMP 換成 PNG 的背景 daemon

本機 `clip2png.service` 已於 2026-11-30 停用、檔案保留；要還原跑 `systemctl --user enable --now clip2png`。

不需要 ImageMagick 之類的轉換器——Windows 端自己就能編碼 PNG：

```
輪詢 wl-paste -l
  → 見 image/bmp 且無 image/png
    → PowerShell 取圖存 PNG（System.Windows.Forms.Clipboard.GetImage → ImageFormat::Png）
      → wl-copy --type image/png 回填 Wayland 剪貼簿
        → Claude Code 取圖鏈第 ② 條 wl-paste --type image/png 命中 → 貼圖正常
```

實測驗證的三個性質（2026-07-30，同上環境）：

- **不會迴圈。** 回填後 Wayland 不再曝露 `image/bmp`，觸發條件自動失效，同一張圖不會被重複處理，**不需要 hash 去重**。WSLg 也不會把 Wayland 的 PNG 反向同步回去造成格式反覆（觀察 8 秒穩定）。
- **不會弄丟 Windows 端的圖。** 回填後 `Clipboard::ContainsImage()` 仍為 `True`，在 Windows 應用照樣能貼。
- **落地的是完整 PNG。** 取圖鏈產出的檔案與來源 PNG 逐位元一致。

成本（輪詢間隔 2 秒）：平均每秒約 2.8 ms CPU、記憶體 2.4 MB。間隔 1 秒時約 5.4 ms/秒，成本與間隔近似成反比。

## 舊版更簡單的替代解法：移除 wl-clipboard

#61609 在 2026-08-20 有留言（Claude Code 2.1.238 實測，單一使用者、非 maintainer）提出不需 daemon 的做法：`sudo apt remove wl-clipboard`。`wl-paste` 不存在後，取圖鏈的 BMP 分支全部失敗，`||` 串自然落到 PowerShell 分支，直接拿到有效 PNG。它的根因描述與本頁一致（BMP 分支短路擋住 PowerShell fallback），並補充 X11 端 `xclip` 在 WSLg 下完全不曝露圖片 target。

取捨：代價是失去 `wl-copy`／`wl-paste`——**本頁 daemon 依賴 `wl-copy` 回填，兩種解法互斥**；留言者稱 `xclip -selection clipboard` 仍可與 Windows 剪貼簿雙向同步，唯一損失是 Pillow 的 `ImageGrab.grabclipboard()`。新版取圖鏈下，`wl-paste` 與 `xclip` 都讀不到圖時同樣會走 PowerShell 分支（2026-11-30 讀 2.1.332 binary）。本 vault 未實測此解法（強度：單一留言自述，但機制與本頁根因鏈吻合）。

## 為什麼 daemon 只能輪詢

事件驅動在 WSL 不存在——實測 `wl-paste --watch` 回：

```
Watch mode requires a compositor that supports the wlroots data-control protocol
```

WSLg 的 Weston 不實作 `wlr-data-control`。除了上述一手實測，也有使用者在 [#89223 留言](https://github.com/anthropics/claude-code/issues/89223#issuecomment-5581618764)回報相同訊息。替代的 PowerShell 常駐監看（`AddClipboardFormatListener`）雖能事件驅動，但要養一個 .NET process，記憶體開銷遠高於輪詢，不划算。

## daemon 的已知限制

- **有轉換延遲**：等於 0～輪詢間隔（間隔 2 秒時平均約 1 秒，因輪詢相位隨機）。複製後立刻按鍵可能仍抓到 BMP，再按一次即可。
- **只處理 Windows 來源的圖**：Linux 端來源的 BMP 會讓 PowerShell 回 `no-image`，直接跳過。
- **daemon 一停，它 `wl-copy` 持有的剪貼簿內容即失效**——`wl-copy` 是以常駐 process 持有 Wayland selection。
- 掛成 `systemd --user` service 時有個坑：**該環境的 `PATH` 不含 Windows 目錄**，`powershell.exe` 會找不到（前景手動跑因繼承 shell 的 PATH 而正常）。改用絕對路徑即可；`WSL_INTEROP` 未設也能用絕對路徑執行 `.exe`。

## 這頁與 vault 其他頁的關係

- [[設計品質的可量化檢測]] 的「截圖 → AI 核對設計偏離」閉環多數走工具管線（axe-core／DeepGaze／Playwright、agent 自駕瀏覽器讀截圖檔），給檔案路徑也不受影響；只有靠人手動貼圖的那條路徑才會碰到本頁的問題。
- [[AI-生成流程圖與架構圖]] 處理反方向的問題：那頁是「怎麼把圖給人看」，本頁是「怎麼把圖給 agent 看」。
- 依 [[Node-版本管理-Volta-停止維護與-mise-遷移]] 第五節關閉 `appendWindowsPath` 時，PowerShell 目錄必須手動加回，否則 `clip2png` 會失效；新版取圖鏈讀不到圖時的 PowerShell 分支也需要 `powershell.exe`。
- [[Claude-in-Chrome-在-WSL-的實際行為]] 記錄官方文件寫不支援、但 `claude --chrome` 經雲端 bridge 實測可連到 Windows Chrome 的情況，與本頁「本機格式不相容」的根因不同。
- [[Codex-Windows-App-與-WSL-共用對話]] 是同一邊界上的資料共用問題：兩個環境各有一份 Codex 對話。

## 上游追蹤

目前的追蹤點是 [#89223](https://github.com/anthropics/claude-code/issues/89223)（標題直指 `wl-paste returns BMP into a .png path`，截至 2026-12-24 仍 open），本文即為本頁這條根因鏈。

- Claude Code 團隊成員 2026-11-30 在該 issue 說明 2.1.265 起應已可用並請使用者確認。
- 開 issue 的使用者 2026-12-10 [回覆](https://github.com/anthropics/claude-code/issues/89223#issuecomment-7587232198) 2.1.341 在 WSL2 用 `Ctrl+V` 與 `Alt+V` 都能貼截圖（使用者自述）。

更早的兩個 issue 都是因無活動被機器人關閉，不是官方的技術判斷：

- [#61609](https://github.com/anthropics/claude-code/issues/61609)（2026-10-12 關閉）：本文停在「Ctrl+V 沒反應」的症狀層，但留言區有第三方獨立複現本頁這條根因鏈（2026-07-03，Claude Code 2.1.199 + Debian WSL）：`wl-paste --list-types` 只回 `image/bmp`、BMP 壓縮欄位讀出 `03 00 00 00`（即 BI_BITFIELDS）、手動 `wl-paste --type image/bmp | convert bmp:- png` 可正常轉出，與本頁 2.1.220 的實測逐項對得上。強度：單一使用者自述、非 maintainer，但量測可重跑。
- [#50552](https://github.com/anthropics/claude-code/issues/50552)（2026-04-18 開，closed／`not_planned`）：標題直接寫明 `BI_BITFIELDS BMP decode`，根因早在四個月前就被準確報告過。關閉者是 `github-actions[bot]`、理由是「inactive for too long」，別把 `not_planned` 讀成「官方已決定不修」。

**不主動回報上游**（2026-07-30 使用者決定）：本頁的根因鏈比 #61609 精確，但不整理成 issue 或留言送出，只被動追蹤該 issue 的狀態（#61609 已關，改追蹤 #89223）。當時本機已有 `clip2png` 可用，無須等官方修。
