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

在 WSL2 裡跑 Claude Code，按 `Alt+V`／`Ctrl+V` 貼剪貼簿圖片會「畫面閃一下、沒有任何文字」。直覺會怪按鍵被終端攔截，但**根因在影像解碼層**：WSLg 只把 Windows 剪貼簿的圖片曝露成 `image/bmp`，而 Claude Code 的影像管線不接受 BMP。偵測層放行、解碼層拒收，於是無聲失敗。

> **已被取代（2026-11-30）**：以上與下節三層鏈是舊版（2.1.220 等）的行為。唯讀檢查本機 2.1.332 binary，取圖已改寫：先列出剪貼簿格式，依 png、jpeg、jpg、webp、gif、bmp 的順序挑一種直接讀取，不再是 `||` 短路串；取到的內容若是 BMP（`BM` 檔頭）會先以內建 Bun.Image 轉成 PNG 再處理。**WSLg 的 BI_BITFIELDS BMP 已可直接貼**：停掉 `clip2png` 後，`wl-paste -l` 只有 `image/bmp`，取出為 32-bit、compression 3（BI_BITFIELDS）；在 TUI 按 `Alt+V` 出現 `[Image #1]`，送出後模型正確說出底色、色塊顏色與位置。一手實測（2026-11-30，Claude Code 2.1.332、WSL2）；限制：單張 137×91 合成圖、在 tmux 內跑、未測大圖與真實截圖工具；[#89223](https://github.com/anthropics/claude-code/issues/89223) 仍 open。[CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) 2.1.328 有一條 Linux 剪貼簿圖片修正，是否即此改寫未確認。**已被取代（2026-12-24）**：這是先後兩次修正。Claude Code 團隊成員表示，WSL 用 `Alt+V` 貼截圖自 2.1.265 起應可附上，低於這版就先升級（[留言](https://github.com/anthropics/claude-code/issues/89223#issuecomment-7290168452)；官方自述只在 Linux 以替代剪貼簿測過，未在 WSL 實測）。2.1.328 修的則是剪貼簿只有 JPEG 等格式時偵測得到卻讀不出（[#98279](https://github.com/anthropics/claude-code/issues/98279)，官方人員留言確認；取圖鏈改寫即出自這次修正，屬推斷）。

## 根因：三層鏈斷在最後一層

```
① 偵測  grep -E "image/(png|jpeg|jpg|gif|webp|bmp)"   → 命中 image/bmp    ✓ 通過
② 取圖  wl-paste --type image/bmp                      → 落地 BMP 檔       ✓ 通過
③ 解碼  processImage / sharp（只吃 png/jpeg/gif/webp）  → 不認 BMP          ✗ 靜默失敗
```

三個關鍵後果：

- **不會顯示錯誤訊息。** 偵測層已把 `bmp` 列入 grep pattern，所以不觸發「No image found in clipboard」，使用者只看到畫面閃一下。
- **內建的 PowerShell fallback 永遠走不到。** 取圖鏈是 `||` 短路串，第 4 條 `wl-paste --type image/bmp` 先成功，執行流程到不了後面那條用 `System.Windows.Forms.Clipboard` 直讀 Windows 剪貼簿的 fallback。fallback 被 BMP 自己攔在門外。**已被取代（2026-11-30）**：2.1.332 binary 中已無 `wl-paste --type image/bmp` 字串；PowerShell 分支仍在，條件改為兩種 Linux 剪貼簿工具都讀不到圖時才走。有 BMP 時仍先取 BMP，再轉 PNG。
- **按鍵不是元凶。** WSL 下 `Ctrl+V` 與 `Alt+V` 都預設綁定 `chat:imagePaste`（官方 keybindings 文件明文「On WSL, both shortcuts are bound by default」），「畫面閃一下」本身就證明按鍵到得了 TUI。反過來，若按 `Ctrl+V` 完全沒反應，可能是終端攔走了按鍵，先改用 `Alt+V`（[官方文件](https://code.claude.com/docs/en/interactive-mode)一手）。若終端是 Windows Terminal，可升級到 [1.24.10921.0](https://github.com/microsoft/terminal/releases/tag/v1.24.10921.0) 以上，貼圖片時它會送出空的貼上訊號，讓 CLI 有機會自己讀圖（官方 release notes 一手，未實測）。解除它的 `Ctrl+V` 綁定是最後手段：有使用者在 1.23 靠這招恢復貼圖（[#117581](https://github.com/anthropics/claude-code/issues/117581)），但 bash 等 shell 也會失去 `Ctrl+V` 貼上（[#101869 留言](https://github.com/anthropics/claude-code/issues/101869#issuecomment-7018137398)；兩者都是單一使用者自述）。

## 證據與強度

| 主張 | 證據 | 強度 |
|---|---|---|
| 解碼層不支援 BMP | 把剪貼簿抓下的 BMP 餵給 Claude Code 的 Read tool，回「cannot read binary files」，被當二進位垃圾而非圖片 | **一手實測**（2026-07-30、Claude Code 2.1.220、WSL2 Ubuntu-24.04、Windows Terminal）。**已被取代（2026-12-24）**：範圍應縮小為 BI_BITFIELDS 這種 BMP。[CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) 2.1.47 已加入 WSL2 的 BMP 貼圖支援，舊版貼圖流程有 BMP 轉 PNG 這一步，只是遇到 BI_BITFIELDS 會失敗（[#50552](https://github.com/anthropics/claude-code/issues/50552) 與 [#61609 留言](https://github.com/anthropics/claude-code/issues/61609#issuecomment-5362760252)，皆為使用者分析） |
| 偵測層已含 bmp、取圖鏈有四條 | `strings` 直接讀 Claude Code binary，取得完整 grep pattern 與 `xclip`／`wl-paste` 四條取圖指令 | **一手實測**（同上） |
| 格式白名單為 png/jpeg/gif/webp | binary 內緊接 `processImage` 後的字串常數，與 Claude API 可接受的 media type 一致 | 一手實測；白名單用途為推斷 |
| WSL 雙鍵預設綁定 | 官方 keybindings 文件 `chat:imagePaste` 欄 | 一手官方文件 |
| PowerShell fallback 的引入版本 | [#57440](https://github.com/anthropics/claude-code/issues/57440) 作者稱 v2.1.136；[官方 CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) 2.1.136 有對應條目（WSL2 剪貼簿圖片在 xclip/wl-paste 讀不到時改走 PowerShell fallback） | **官方 CHANGELOG 一手佐證**（2026-10-07 回讀，撰寫當時的 CHANGELOG 版本已含此條）。功能存在於 2.1.220 則已實測確認 |

**勿引用**：網路搜尋摘要流傳「WSL 貼圖已在 v2.1.157 修好」。[官方 CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) 2.1.157 確有一條 WSL 貼圖修正（`alt+v` keybinding、Windows 11 截圖貼上、從檔案總管拖曳圖片），版本號本身有依據；被否決的是「已修好」——2.1.220 實測仍在解碼層失敗，且 2026-10 本機較新版 binary 的取圖鏈仍先跑 `wl-paste --type image/bmp`、之後才輪到 PowerShell 分支（`strings` 讀 binary 所見，未逐版實測）。**已被取代（2026-11-30）**：2.1.332 binary 的取圖鏈已改寫（見篇首）；同日實測 2.1.332 已可直接貼（見篇首），從哪一版開始可用未查。**已被取代（2026-12-24）**：依 Claude Code 團隊成員的說法是 2.1.265 起（見篇首）。

官方文件的「Work with images」章節至今只列拖曳、`Ctrl+V`、給路徑三種通用方法，**完全沒有 WSL 相關說明**——這正是 [#57440](https://github.com/anthropics/claude-code/issues/57440) 在告的事（該 issue 已 closed，但文件缺口經查證仍在）。**已被取代（2026-09-17）**：[common-workflows](https://code.claude.com/docs/en/common-workflows) 的 Work with images 步驟已寫「paste it into the CLI with `Ctrl+V`, or with `Alt+V` on Windows and WSL」，文件有 WSL 提及了，但只到按鍵，仍未談 BMP 解碼問題。

## 解法：把 BMP 換成 PNG 的背景 daemon

（2026-11-30 註：以下針對舊版取圖鏈；2.1.332 實測不需 daemon 就能貼，本機 `clip2png.service` 已停用、檔案保留；要還原跑 `systemctl --user enable --now clip2png`。）

不必等官方，也不需要 ImageMagick 之類的轉換器——Windows 端自己就能編碼 PNG：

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

## 更簡單的替代解法：移除 wl-clipboard

#61609 在 2026-08-20 有留言（Claude Code 2.1.238 實測，單一使用者、非 maintainer）提出不需 daemon 的做法：`sudo apt remove wl-clipboard`。`wl-paste` 不存在後，取圖鏈的 BMP 分支全部失敗，`||` 串自然落到 PowerShell 分支，直接拿到有效 PNG。它的根因描述與本頁一致（BMP 分支短路擋住 PowerShell fallback），並補充 X11 端 `xclip` 在 WSLg 下完全不曝露圖片 target。

取捨：代價是失去 `wl-copy`／`wl-paste`——**本頁 daemon 依賴 `wl-copy` 回填，兩種解法互斥**；留言者稱 `xclip -selection clipboard` 仍可與 Windows 剪貼簿雙向同步，唯一損失是 Pillow 的 `ImageGrab.grabclipboard()`。新版取圖鏈下，`wl-paste` 與 `xclip` 都讀不到圖時同樣會走 PowerShell 分支（2026-11-30 讀 2.1.332 binary）。本 vault 未實測此解法（強度：單一留言自述，但機制與本頁根因鏈吻合）。

## 為什麼只能輪詢

事件驅動在 WSL 不存在——實測 `wl-paste --watch` 回：

```
Watch mode requires a compositor that supports the wlroots data-control protocol
```

WSLg 的 Weston 不實作 `wlr-data-control`。除了上述一手實測，也有使用者在 [#89223 留言](https://github.com/anthropics/claude-code/issues/89223#issuecomment-5581618764)回報相同訊息。替代的 PowerShell 常駐監看（`AddClipboardFormatListener`）雖能事件驅動，但要養一個 .NET process，記憶體開銷遠高於輪詢，不划算。

## 已知限制

- **有轉換延遲**：等於 0～輪詢間隔（間隔 2 秒時平均約 1 秒，因輪詢相位隨機）。複製後立刻按鍵可能仍抓到 BMP，再按一次即可。
- **只處理 Windows 來源的圖**：Linux 端來源的 BMP 會讓 PowerShell 回 `no-image`，直接跳過。
- **daemon 一停，它 `wl-copy` 持有的剪貼簿內容即失效**——`wl-copy` 是以常駐 process 持有 Wayland selection。
- 掛成 `systemd --user` service 時有個坑：**該環境的 `PATH` 不含 Windows 目錄**，`powershell.exe` 會找不到（前景手動跑因繼承 shell 的 PATH 而正常）。改用絕對路徑即可；`WSL_INTEROP` 未設也能用絕對路徑執行 `.exe`。

## 這頁與 vault 其他頁的關係

把截圖手動貼進 Claude Code 對話（`Ctrl+V`／`Alt+V`）是「把畫面交給 agent 看」最直覺的一條路徑，在 WSL2 上這條路徑會無聲斷掉（舊版實測；2.1.332 實測已可直接貼）；但 [[設計品質的可量化檢測]] 那套「截圖 → AI 核對設計偏離」閉環多數走工具管線（axe-core／DeepGaze／Playwright、agent 自駕瀏覽器讀截圖檔），未必依賴人手動貼圖，官方「給檔案路徑」的替代管道也不受此限——只有真的靠貼圖這條路徑時才受影響，不宜說該頁檢測流程「跑不起來」。反方向的載體問題見 [[AI-生成流程圖與架構圖]]：那頁處理「怎麼把圖給人看」（原 mermaid.live 連結做法已於 2026-08-06 撤銷，現行為本地 HTML），本頁處理「怎麼把圖給 agent 看」。

本頁的 PowerShell 橋接依賴 WSL 能找到 Windows 端的 `powershell.exe`：若依 [[Node-版本管理-Volta-停止維護與-mise-遷移]] 第五節關閉 `appendWindowsPath` 以切斷 Windows PATH 墊底接手，PowerShell 目錄必須手動加回，否則 `clip2png` 會失效。

同樣卡在 WSL 與 Windows 邊界的還有瀏覽器整合：[[Claude-in-Chrome-在-WSL-的實際行為]] 記錄官方文件寫不支援、但 `claude --chrome` 經雲端 bridge 實測可連到 Windows Chrome 的情況，與本頁「本機格式不相容」的根因不同。

## 上游追蹤

[anthropics/claude-code#61609](https://github.com/anthropics/claude-code/issues/61609)（open）是目前仍開著的 WSL 貼圖 issue。**已被取代（2026-10-13）**：#61609 已於 2026-10-12 由 `github-actions[bot]` 以「inactive for too long」自動關閉（`not_planned`，目前未鎖定），與 #50552 同一套 stale 自動規則，非官方技術判斷；四則留言 `author_association` 皆為 `NONE`，仍無 maintainer 回應。目前仍開著的替代追蹤點是 [#89223](https://github.com/anthropics/claude-code/issues/89223)（2026-08-24 開，標題直指 `wl-paste returns BMP into a .png path`），本文即為本頁這條根因鏈，留言亦全為非 maintainer（截至 2026-10-13，最近留言 2026-10-03）。證據強度：gh API 與 GitHub issue 頁面雙一手來源、2026-10-13 實查；狀態為快照，#89223 日後仍可能被同一 stale 規則關閉。**已被取代（2026-12-24）**：#61609 已於 2026-12-04 自動鎖定，不能再留言；#89223 仍 open，且已有官方回應（見下段）。**#61609 的本文**停在「Ctrl+V 沒反應」的症狀層，沒觸及解碼層；但**留言區已有第三方在別的版本上獨立複現本頁這條根因鏈**（2026-07-03，Claude Code 2.1.199 + Debian WSL）：`wl-paste --list-types` 只回 `image/bmp`、BMP 壓縮欄位讀出 `03 00 00 00`（即 BI_BITFIELDS）、手動 `wl-paste --type image/bmp | convert bmp:- png` 可正常轉出。量測項與本頁一手實測（2.1.220）逐項對得上，兩個版本都未修，可視為跨版本的獨立複現。**強度**：該留言為單一使用者自述、`author_association` 為 `NONE`（非 maintainer），非官方確認；但因其量測可重跑、且與本頁實測獨立取得，強度高於一般「me too」回報。

該留言並指向更早的 [#50552](https://github.com/anthropics/claude-code/issues/50552)（2026-04-18 開），標題直接寫明 `BI_BITFIELDS BMP decode`——**根因早在四個月前就被準確報告過**。該 issue 現為 closed／`not_planned`，但**關閉者是 `github-actions[bot]`、理由是「inactive for too long」，不是官方的技術判斷**，之後並依自動規則鎖定。兩張 issue 全程**零 maintainer 回應**（#89223 亦同），所以現況是「無人處理」而非「官方已決定不修」，別把 `not_planned` 讀成後者。**已被取代（2026-12-24）**：#61609 與 #50552 仍無 maintainer 回應，但 #89223 已不是無人處理。Claude Code 團隊成員 2026-11-30 在該 issue 說明 2.1.265 起應已可用並請使用者確認，開 issue 的使用者 2026-12-10 [回覆](https://github.com/anthropics/claude-code/issues/89223#issuecomment-7587232198) 2.1.341 在 WSL2 用 `Ctrl+V` 與 `Alt+V` 都能貼截圖（使用者自述）。官方若補上 BMP 解碼（或讓取圖鏈在 BMP 命中後轉 PNG），本頁的 daemon 即可退場。（2026-11-30：「BMP 命中後轉 PNG」在 2.1.332 binary 中形式上已出現，實測 BI_BITFIELDS BMP 也轉成功，`clip2png` 已於 2026-11-30 停用。）原追蹤看板已於 2026-10-13 退場，可回查 [Git 永久快照](https://github.com/lllloo/obsidian-memory/blob/4451380c31878fd7aaeeae2efcbb4a55bdb59a08/feeds/watch/01.index.md)；目前狀態請回各 issue 查閱。

**不主動回報上游**（2026-07-30 使用者決定）：本頁的根因鏈比 #61609 精確，但不整理成 issue 或留言送出，只被動追蹤該 issue 的狀態（#61609 已關，改追蹤 #89223）。本機已有 `clip2png` 可用，無須等官方修（2026-11-30 起新版可直接貼，daemon 停用）。

- [[Codex-Windows-App-與-WSL-共用對話]]——Windows／WSL 之間共用 Codex 對話的設定與本機驗證，補充環境邊界的另一個案例。
