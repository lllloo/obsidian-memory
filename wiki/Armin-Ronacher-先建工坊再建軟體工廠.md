---
title: Armin Ronacher 先建工坊再建軟體工廠
description: 用自己一年的 Pi session 統計說明同一組工具下模型越跑越久、人的注意力沒變，並提出中途摘要、可暫停的 agent 與 code mode
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/JNexz3Tbiu8-build-workshop-before-software-factory
published: 2026-11-23
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - agent-framework
---

# Armin Ronacher 先建工坊再建軟體工廠

一年內開了 141 個 Git repo，固定回去維護的始終只有 10 到 15 個。Armin Ronacher 在 [[AI-Engineer-Ronacher-Build-the-Workshop-Before-the-Software-Factory]] 用自己的 Pi session 紀錄說明：模型變強讓 agent 做得更多，人能照顧的範圍沒有跟著變大。他把 coding agent 比作工坊裡的 CNC 與 3D 印表機，好工具該拿來做更有野心、品質更高的軟體，在學會用之前先別急著擴產。

## 同一組工具，模型自己變了

Pi 的核心工具從前一年 12 月到演講時沒有改（[1:28 起](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=88s)）。他原本靠 Pi Auto Research 這個 plugin 讓 agent 朝「改善效能」之類的目標持續推進，換上當代模型後不需要了；一年半來流行過的 prompt 與 harness 技巧，他說大多已非必要。

他把自己的 session 篩到只用預設工具組的部分來比（[2:38 起](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=158s)）。投影片圖說標的期間是 2026 年 3 月到 11 月：

| 指標 | 較早的模型 | 較新的模型 |
|---|---|---|
| 每 100 個 prompt 的糾正次數（關鍵字標記） | 8.5 | 3.9 |
| 每 100 個 prompt 按 Esc 中止的次數 | 13.1 | 7.2 |
| 單一 prompt 的工作時間（第 90 百分位） | 2.4 分鐘（Opus 4.6） | 14 分鐘（Opus 5.5） |

同一百分位的工具呼叫數以 GPT-5.6 的每 prompt 54 次最多。工具組合也不同：三個 GPT 模型有 30–38% 的呼叫用 read 工具，Opus 5.5 只有 6%，反而有 43% 是 `sed`、`grep` 這類 Bash 文字工具。harness 設定完全一樣，差異來自模型。兩分鐘的 run 可以坐著看，十幾分鐘的 run 會改變該在什麼時候回來看。

## 人沒有變

[4:37 起](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=277s)。他每天送出的 prompt 數整年大致持平，投影片是 103 到 190、口述約 120 到 190。agent 替他工作的時間則從 3 月每個活躍日 6 小時，升到 11 月 1–9 日的 43.7 小時（平行 session 加總）。

累計開的 repo 從 3 月的 24 個到 10 月的 141 個。他固定回去 commit 超過五天的專案，投影片是每月 6 到 13 個，口述是 10 到 15 個，整年持平。他問過幾個朋友，情況類似。其中一位把開源專案全自動化（issue 進來、agent 審查、commit、回覆），後來自己關掉了：他已經沒那麼在乎那個專案，想把 token 用在別處。

Ronacher 另外提醒，大家一起加量時，GitHub 與一些老網站承受的 agent 流量也跟著上升，那些站並沒有準備好。

## 工坊需要的三件事

[7:58 起](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=478s)：

- **知道何時說「不是這樣做」**。agent 完成眼前目標就算成功，一個個成功的功能疊起來，可能變成《辛普森家庭》裡那輛什麼都有的車。要有人看得出下一個功能會讓之後更難改。
- **分清楚 true skill 與 agent skill**。他兒子現在用同一套 prompt 方式送 PR 給他，品質差別很明顯，差在工程經驗。
- **把速度壓在自己理解得了的範圍內**。commit 量衝高後，他要 agent 在進入驗證前（通常在 run 的 70% 左右）先產一頁排版好的 HTML 短摘要。agent 繼續驗證，他同時讀摘要，來得及在 run 結束前質疑實作決定。他說多數時候已用這份摘要取代讀程式碼。

## 別什麼都自己重寫

他喜歡少用依賴、多自己寫。問題出在各自寫的工具要互相讀檔時（[11:11 起](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=671s)）：他舉一個特製的 tar 檔，不同的 tar 實作讀出不同結果。他用德文 Wildwuchs（失控生長）形容這種狀況。agent 讓「再寫一個實作」變便宜，檔案格式該放什麼、怎麼解讀，仍要人坐下來談。開源也一樣，fork 後讓 agent 改比送回 upstream 容易，他看到專案的 fork 越來越多、人與人的協作越來越少。

多出來的產能，他希望花在三處：經過驗證的軟體（他認為工具鏈還不成熟）、省記憶體的原生應用、Rust 這類記憶體安全的語言。

## harness 接下來要補的能力

- **可暫停與恢復的 agent**（[15:01](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=901s)）：整夜跑上千個 issue 時不可能手動重啟，agent 與它編排的 workflow 都要能停、能回來。這也讓便宜的 flex 推論變得可用：等 token 的幾分鐘內把 agent 與沙箱一起暫停，不讓其他資源空轉。現在可以試的是 Earendil 開源的 [Pi Durable](https://github.com/earendil-works/pi/tree/main/packages/durable)：每一步先寫進儲存，程序中斷後重開就能接著跑，任務也能睡眠到指定時間再醒來。它是做 agent 應用的框架，不是終端機版 Pi 的功能，官方標為實驗性（未實測）。
- **Code mode**（[16:49](https://www.youtube.com/watch?v=JNexz3Tbiu8&t=1009s)）：除了 Bash 再給 agent JavaScript，讓工具呼叫在程式裡跑迴圈與分支，不必每次都過模型的 context。他把這個想法歸功於 Cloudflare，並說 Pi 與 Codex 已能這樣協調大批工具呼叫。Pi 的 codemode 預設關閉，MCP server 需要時才自動打開；要自己開，在 `~/.pi/agent/settings.json` 加 `"defaultTools": ["+codemode"]`，或單次執行 `pi --tools +codemode`（[官方文件](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/cli.md#enable-codemode)，未實測）。
- **分類模型**：在 code mode 的程式裡，每個判斷點交給便宜又快的分類模型。他舉的例子是 3,000 筆客服請求：coding agent 只寫一次分流程式，每筆請求由分類模型決定交給 agent 處理或回頭問客戶；全交給 coding agent 判斷，他估要幾個小時。

## 強度與限制

- **利益關係**：Earendil 在做 Pi，他開場自己說「在這場比賽裡有馬」。
- **數據性質**：全部是他一個人的 session，各模型做的任務不同，沒有對照組；糾正次數靠關鍵字標記。有些模型因樣本太少沒放進工具比較。閱讀頁也註明這些數字描述的是他日常用法的變化。
- **口述與投影片不一致**：口述說 Opus 4.6 的兩分半鐘是「去年 12 月」，投影片圖說的統計期間從 3 月起；每日 prompt 數與固定維護的專案數也有上述出入。引用時兩個來源都要標。
- **3,000 筆客服分流**是提議的流程，沒有實跑；「幾個小時」是估計，勿引用成量測結果。
- **分類模型的名字**：[投影片原圖](https://assets.ai.engineer/sites/aiecode2025/sha256/4f348c5072e92ef4ee28848e078a0d5ce7e7e5565d9d848b722618f6329dc5fb.webp)寫的是 Jev 與 Clef；閱讀頁圖說的 "Fev" 是把花體 J 看錯，逐字稿的 "Jeff" 即 Jev，2:51 的 "Chef" 應該也是，但沒有投影片佐證。兩者都能在 Pi 的 codemode 用 `models.classify()` 呼叫（[Pi CHANGELOG](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/CHANGELOG.md)），介紹見 [[Jev-與-System-One-模型]]。

Code mode 在 Claude Code 與 Codex 的實作狀況見 [[Claude-Code-Code-Mode]]，該頁同樣把源頭追到 Cloudflare。「模型變強後工具可以更少」可對照 [[Philipp-Schmid-刪掉九成-harness-反而更好]]：Ronacher 只報了 Bash 的呼叫占比，Schmid 的數據則顯示純 Bash 的 harness 成本最高，占比高不等於划算。跨場對照見 [[AI-Engineer-演講精華-軟體工廠的規則與代價]]。
