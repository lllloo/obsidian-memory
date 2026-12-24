---
title: Itamar Friedman 用合併風險決定誰來審
description: 把合併風險拆成損害、影響範圍與行為複雜度，另問能否退回，再和審查意見一起決定自動核准、人審或重開規格
created: 2026-12-18
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/u97zh6Rx8to-should-this-merge
published: 2026-12-04
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - testing
---

# Itamar Friedman 用合併風險決定誰來審

審查意見全部處理完，這個 PR 就能合併嗎？Qodo 的 Itamar Friedman 在 [[AI-Engineer-Friedman-Should-This-Merge]] 的回答是：還不行。意見清單說的是 reviewer 認為哪裡錯，沒有回答上線後出事會壞多大、能不能收回。他把後者叫做 **merge risk**，要和審查意見分開評估。

## 三個維度，加一個退回的問題

[2:45 起](https://www.youtube.com/watch?v=u97zh6Rx8to&t=165s)，他要求 reviewer 分開估三件事：

| 維度 | 問的是什麼 | 原文舉例 |
|---|---|---|
| Potential damage | 失敗時後果多嚴重，含業務重要性 | 處理交易的共用函式庫遠比文件站嚴重 |
| Blast radius | 變更會波及哪些元件與使用流程，含間接呼叫者 | 共用 VPC 的一行 Terraform 也標 Large |
| Behavioral complexity | 推理新行為有多難 | 一行 regex 可能比 86 個檔的機械改名更難 |

退回另外單獨問。逐字稿原句是 "is it a one-way door or a two-way door?"，例子是資料庫遷移：commit 可以輕易 revert，正式資料庫卻很難回到原狀。這和 [[單向門與雙向門-用可逆性決定驗證強度]] 的落地格式、資料遷移是同一類。

分開估的理由：影響很廣但失敗代價低的變更，和影響很窄但失敗很貴的變更，若把業務重要性混進 blast radius，就分不出來。

## 風險標籤要能拿來降風險

每個維度附一句理由，並連到相關程式碼或報告（[5:00](https://www.youtube.com/watch?v=u97zh6Rx8to&t=300s)）。這段說明可以直接變成給 coding agent 的提示：同一份規格有沒有影響範圍更小的寫法？改完要**獨立重新評估**，確認風險真的降了。投影片示例中，PR 修掉四個 bug、各補一個測試，blast radius 從 Medium 降到 Small，但新增的順序依賴把複雜度推到 High，總風險仍是 Medium。關掉意見和降低風險是兩件事。

## 核准政策：三條道

[6:39 起](https://www.youtube.com/watch?v=u97zh6Rx8to&t=399s)：

- **低風險且其他條件滿足** → 自動核准。他說就算只有 30% 的 PR 符合也值得做；30% 是假設的起點，不是量測值。
- **中風險** → 人審 PR 或整個 work package。
- **高風險或未知** → 擴大審查，必要時回頭看規格與實作計畫。逐字稿原話："Do not allow unknown. That's high risk."

風險評估與審查意見兩條輸入彙整到團隊政策。示例中兩個同為 Medium 的 PR，只有一個能核准；他說差別不在風險維度，但沒點名是哪一項檢查造成的，只舉例團隊可以另外要求所有審查意見都處理過（處理可以是說明 reviewer 為何錯）。

Qodo 已能把這套政策寫成條件式，例如沒有高嚴重度意見且 merge risk 為 low 才核准（[官方文件](https://docs.qodo.ai/governance/manage-workflows-in-git)，Beta，2026-12-24 查）。另有演講沒提的 [approval guards](https://docs.qodo.ai/governance/set-up-approval-workflows)，自建流程時值得照抄：指定的 repo、路徑或作者永不自動核准，優先於任何條件式。

## Work package 與自評偏差

agent 把一個功能拆成跨四個 repo 的九個 PR。小 PR 方便出事時定位與 revert，work package 才能判斷這組變更能不能一起上。只核准其中幾個，可能留下用不到的程式碼。

[9:20](https://www.youtube.com/watch?v=u97zh6Rx8to&t=560s) 反對讓寫碼的 agent 在同一 session 內自評風險：對話已帶著導致這個實作的假設，模型傾向附和，harness 也有自己的偏差。這和 [[Matt-Pocock-的-PR-瓶頸解法]] 提醒單向門靠寫 PR 的 agent 自評容易標錯是同一方向。

## 強度與限制

講者是 Qodo 共同創辦人，示範的是自家產品；沒有提供自動核准後的事故率或漏放率。這類數據可參考 Meta 的 [RADAR 論文](https://arxiv.org/abs/2605.30208)：自動審查 53.5 萬個以上 diff，revert 率是其他 diff 的 1/3，正式環境事故率是 1/50。但這是公司自評的 preprint，diff 先經低風險篩選、非隨機分派，不能解讀成比人審安全。三個維度如何合成總分沒有給公式，閱讀頁也註明這點。跨場對照見 [[AI-Engineer-演講精華-合併前的風險與權限]]。
