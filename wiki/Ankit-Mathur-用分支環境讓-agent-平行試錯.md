---
title: Ankit Mathur 用分支環境讓 agent 平行試錯
description: Databricks 把資料表、運算、權限與 agent 的對話、記憶、檔案一起分支，讓多個 agent 平行驗證修法與事故假設
created: 2026-12-18
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/1KedACPCONk-rise-agent-workforce-rethinking-agent
published: 2026-12-08
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - agent-framework
---

# Ankit Mathur 用分支環境讓 agent 平行試錯

西洋棋程式能走一步、評估局面、再從同一盤面試另一步。Databricks 的 Ankit Mathur 在 [[AI-Engineer-Mathur-Rise-of-the-Agent-Workforce]] 問：軟體 agent 要有什麼，才能同樣安全地試很多個方向？他的答案是可分支的環境。

## 合併太快時，分支上的測試說明得越來越少

[3:43](https://www.youtube.com/watch?v=1KedACPCONk&t=223s)：軟體工廠每分鐘合併幾十個 PR 時，agent 開工時的分支可能已經過時，分支上的測試通過，對它和剛合進來的東西怎麼互動說明得越來越少。他會把更多驗證移到合併之後，也懷疑再寫成百上千個單元測試能走多遠，主張給 agent 一份忠實重現的正式環境。這是講者觀點，沒有附數據。

## 壞掉的 pipeline：十個假設平行驗

Databricks 上有數萬條資料 pipeline。修半壞的 pipeline 很危險：重跑非冪等的寫入會套用兩次，連讀取都可能吃掉正常工作需要的運算。他們把**資料表、運算與治理權限**一起分支，agent 可以在分支上改上游程式重跑，看下游問題有沒有消失，正式環境照常運作（[5:13](https://www.youtube.com/watch?v=1KedACPCONk&t=313s)）。十個想法可以平行試，各自回報結果。以前模型給的是一段聽起來合理的理論，要人去套用；現在給的是重跑的證據。全自動修復仍是目標，還沒做到。

## agent 自己的狀態也要分支

- **對話**：用 [Neon 的 copy-on-write 分支](https://neon.com/docs/introduction/branching)，分叉前的歷史共用，之後各自的回覆只寫進自己的分支。
- **檔案**：agent 在沙箱裡寫的筆記、計畫和腳本，分出去的 agent 沒有就做得比較差。他們同步本地快取與遠端快取，讓新沙箱接得到檔案、原 agent 讀檔仍快。對外的 [Databricks Sandbox](https://developers.databricks.com/docs/agents/sandbox.md)（Beta）文件沒提到分支，而且 2026-12-08 起新建的沙箱預設不保留檔案（既有工作區有過渡期），閒置停止後就遺失；要留住得在建立時設 `persistence_enabled`。
- **記憶**：多個 agent 共用記憶時品質會下降。夜間有另一個 agent 用離線運算讀對話、標出衝突、整併筆記（他比喻成做夢）。只對某個假設有用的發現，可以在記憶分支裡先「提議」，證明有普遍價值再合併回去；判斷什麼能推廣仍是另一個問題。資料庫不會代為合併：官方說明 [Lakebase 分支不會合回主分支](https://www.databricks.com/blog/lakebase-and-agentic-sdlc-branching-databases-coding-agents)，寫回與去重要自己設計。在背景整併記憶則已有對外產品 [Agent Memory](https://www.databricks.com/blog/introducing-agent-memory-databricks)（Beta）。

## 事故調查從同一條時間線分叉

[14:15](https://www.youtube.com/watch?v=1KedACPCONk&t=855s)：監控 agent 發現控制平面突然大量對外連線，先建事故時間線，然後分叉：一個查最近部署是否引入新整合，一個查是否有身分被盜用。兩者都繼承時間線的成果。能多自由地實驗，取決於被調查的服務本身能不能也被隔離。他想保留的是 agent 的韌性：試一個理論、看結果、錯了再試，每次實驗都要人核准會打斷這件事。分支讓錯誤實驗的後果變小，才能少一些人工核准。

## 強度與限制

講者在 Databricks 做 AI 基礎設施，示範自家平台，沒有給修復時間或成功率等數據。「分支讓試錯安全」成立的前提是被試的東西真的被隔離；他自己也說服務層不一定能分支。這和 [[單向門與雙向門-用可逆性決定驗證強度]] 的「先把單向門改成雙向門」是同一個想法用在 agent 實驗上；按來源分工的值班案例可對照 [[Karan-Vaidya-讓多個-agent-協作值班]]。跨場對照見 [[AI-Engineer-演講精華-agent-的工作環境與成本]]。
