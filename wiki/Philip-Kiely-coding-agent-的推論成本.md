---
title: Philip Kiely coding agent 的推論成本
description: Baseten 用重複實驗訓練雙模型路由、算子 agent 何時保留熱快取或壓縮 context，並要求 GPU 最佳化看整體延遲
created: 2026-12-18
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/u-Gy1PQ4dYw-inference-engineering-coding-agents
published: 2026-12-06
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - llm-pricing
---

# Philip Kiely coding agent 的推論成本

把推論優化省 5% 之前，先想換個模型會不會省 50%。Baseten 的 Philip Kiely 在 [[AI-Engineer-Kiely-Inference-Engineering-for-Coding-Agents]] 從模型路由講起，再談快取與 GPU 最佳化。同公司另一場 [[Francisco-Arceo-保留-harness-自架推論]] 講的是自架推論時 harness 怎麼接。

## 路由看整件任務的成本

路由要在任務開始前判斷：貴的模型多買到多少成功率，值不值得多花的錢。每 token 便宜十倍的模型如果用了十倍 token，優勢就沒了，所以要預測的是**整件任務**的成本。

Baseten 的實驗配 Opus 與 GLM Flash，資料九成以上來自 SWE-bench 類 benchmark。兩種運氣會讓路由看起來比實際聰明：同一模型同一題有時過有時不過（label noise），隨機路由也可能剛好把 GLM 會的題分給它（selection noise）。所以**每題跑 Opus 四次、GLM 八次**取平均，並把擲硬幣路由當基準線。

訊號來源：指令的 embedding、任務類別，以及讓 GLM 跑一次 forward pass 不產生回答、從中間 activation 預測回應步數，這是很強的難度訊號。同時估成功與成本的組合方法最好。

結果（[11:42](https://www.youtube.com/watch?v=u-Gy1PQ4dYw&t=702s)）：某個操作點成本降 72%、品質掉不到一分。比較基準是**每題都用 Opus 5.5**（[Baseten 官方文章](https://www.baseten.co/blog/introducing-baseten-router/)與投影片）：每題成本從 1.34 降到 0.38 美元，通過率 70.4% 降到 69.6%。原本就混用便宜模型的人不能套用這個幅度（廠商自測）。

路由本身的延遲，口述是 P95 最多 429 毫秒；官方文章寫明這是單張 B200、4 個並發請求時的數字，投影片圖上 8 個並發時約 675 毫秒，所以不能把 429 毫秒當上限。

這個 router 已隨 Baseten Grid 預覽，但[目前只開放企業組織](https://docs.baseten.co/grid/overview.md)；正式流量上的成效官方仍在驗證（2026-12-24 查）。

## 簡單的追問也許該給貴模型

剛讓前沿模型實作完複雜功能，接著要它把 `div` 置中。單看這句應該給便宜模型，但貴模型的 KV cache 裡幾乎有整段對話，換模型就要重新處理長歷史。client 可在各輪送一致的 session ID 給供應商的 affinity header，讓請求有機會落在有快取的機器；header 只是提示，能重用的是相同的前綴 token。以 Baseten 為例，[Claude Code、Codex、OpenCode 會自動帶它認得的 session ID](https://docs.baseten.co/inference/model-apis/pricing-and-limits.md)，自寫的 client 才要加 `x-session-affinity`（官方文件，未實測）。

子 agent 的選擇：

- **短暫的旁支請求**：沿用父 session 的 context 與 affinity，幾輪就回來，攤不回摘要成本。
- **較長的調查**：壓縮 context，讓子 agent 圍繞較短的前綴建立自己的快取。壓縮的一次性成本 U、之後每輪省 s，簡化後在 n·s > U 時划算。實際損益點隨模型、摘要縮減量與快取折扣而變。投影片的算例是 GLM-5.3-Flash 把 100 萬 token 壓成 25 萬：第 5 次請求仍貴 11.7%，第 6 次才開始省，前提是壓縮後的前綴持續命中快取。

## GPU 最佳化看整個模型

agent 把一個 GEMM kernel 從 0.03 毫秒改到 0.02 毫秒，模型一樣慢。Baseten 的最佳化 agent 分兩層：先 profile 整個 workload 找時間花在哪，再改被點名的 kernel。候選 kernel 要通過正確性與**端到端**效能兩道檢查才保留，成功與失敗的經驗都記進記憶。真正省時間的常是 kernel fusion（省一次記憶體往返）、PDL（讓下一個 kernel 的獨立部分先跑）、把上百次 launch 合成少數執行圖（減輕 CPU）。在 Qwen-Image 與 FLUX.2 上有明顯改善，但沒給可推廣的倍數。

## 強度與限制

講者是 Baseten 員工，數據來自自家 benchmark 與自家模型池；他自己提醒路由排名會隨訓練資料與目標改變。比較成本時要把路由本身的時間與費用算進去。跨場對照見 [[AI-Engineer-演講精華-agent-的工作環境與成本]]。
