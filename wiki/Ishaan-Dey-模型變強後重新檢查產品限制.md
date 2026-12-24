---
title: Ishaan Dey 模型變強後重新檢查產品限制
description: 從 Antigravity 的指令佇列、swarm 外掛與 Agent Manager 改版，談何時拿掉為弱模型設的限制、何時刻意少顯示資訊
created: 2026-12-18
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/JNcLmpm7Gds-judgement-is-last-job
published: 2026-12-05
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
---

# Ishaan Dey 模型變強後重新檢查產品限制

原型幾乎免費時，第一版看起來夠完整，就容易接受一些從沒刻意做過的決定。Google DeepMind 的 Ishaan Dey 在 [[AI-Engineer-Dey-Judgement-Is-the-Last-Job]] 用 Antigravity 的三個產品決定，說明人的判斷該花在哪裡。這是約 14 分鐘的短講。

## 為弱模型設的佇列，會擋住強模型

agent 正在改檔，你想到下一個要求。回合制編輯器的答案是佇列：一次給一個，讓能力有限的模型分段處理。agent 能長時間執行、可以委派之後，佇列反而扣住了 agent 安排工作所需的資訊。

他提議把**何時送達**和**何時執行**分開：立刻把新指令給 agent，由它決定要委派給 worker，還是先做完手上的事。後者的執行順序和佇列一樣，差別是 agent 知道全部再做選擇。這是提議，好不好取決於模型做這個選擇的能力。他的原則是：繼續為過去的限制設計，產品會過時；押注太遠的能力，設計又不實用。快速原型用來找出值得重建舊假設的時間點。

想試立刻送達，現在改一個設定就行：Antigravity 的 Queued messages 可選 Queue（等這一輪結束才送）或 Send Immediately（目前的工具呼叫結束後就送）。CLI 的預設仍是 Queue，App 的預設文件沒寫明；何時送由人設定，不是由 agent 判斷（[官方文件](https://antigravity.google/docs/settings/)，2026-12-24 查，未實測）。

swarm 也一樣：多 agent 協作一開始需要產品規定很多協作細節，模型變強後放寬限制，才變成現在的 agent swarm。

## 從外掛長成核心功能

Antigravity 的 swarm 最早是用它自己的擴充系統做的外掛，Google 內部用出成果後才進核心產品。他的論點是產品團隊不必預想所有流程：讓使用者做只合自己用的工具（例如只有他自己會喜歡的回饋彙整面板），偶爾有一個好到值得改產品。使用者是用做出來的東西，告訴產品團隊他們要什麼能力。

## 要 agent「改好一點」的問題

叫 agent 改善一張投影片，可能得到更多圖表、儀表板，甚至用 Rust 重寫整份簡報。很多稱職的工程會花在沒人需要的問題上。

Agent Manager 的改版是具體例子。很自然的方向是把每一步顯示得更細、給更多控制；如果使用者要細查單次執行，這是對的。但他們先問：同時看好幾個 agent 的人，回頭瞄一眼時能不能知道這個 agent 正在做什麼？長串文字和工具呼叫裡有答案，但每次切換都要重新拼。所以改成顯示最新活動的意義、簡化周邊介面。目標是多工，於是即使把資訊放進主畫面很便宜，也有理由不放。

## 建議

原型便宜，就多試幾個真正不同的方向；每個都停下來用一用，想清楚要達成什麼，找到值得的方向再深入。省下的時間要拿一部分來做這個選擇。

## 強度與限制

講者是 Google DeepMind 產品團隊成員，內容是自家產品的設計經驗，沒有量化成效；他說產品可以出貨給 Google 內部超過十萬人（[2:50](https://www.youtube.com/watch?v=JNcLmpm7Gds&t=170s)），「每天測試」則只見於閱讀頁的投影片說明，逐字稿沒有。「模型變強就拿掉限制」與 [[Philipp-Schmid-刪掉九成-harness-反而更好]]、[[Ivan-Leo-把反覆糾正變成檢查與工具]] 的定期重測舊限制同方向；後者是同一產品的使用者端經驗。跨場對照見 [[AI-Engineer-演講精華-判斷留給人的地方]]。

Antigravity 在 2025 年 11 月 AI Engineer Code 上由 Kevin Hou 介紹編輯器、瀏覽器、Agent Manager 與 artifact 的設計，見 [[Kevin-Hou-用-artifact-與-Agent-Manager-審-agent-的長任務]]，可當本場改版前的對照。

