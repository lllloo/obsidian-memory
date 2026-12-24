---
title: Andrew Finch 從 PR 審查追到發布與維護
description: 把工單、跨專案依賴與其他 PR 納入審查，區分擋下、核准和合併，再把上線後的發現交給下一位作者
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/c3Zw3I_aowU-building-safe-software-factory
published: 2026-12-10
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - testing
  - automation
---

# Andrew Finch 從 PR 審查追到發布與維護

一個 PR 改了 API，所有測試都過了。假如另一個 repo 的客戶端仍讀舊欄位，或同事手上另一個 PR 正準備使用那個欄位，兩種衝突要到哪裡找？這是套用 Andrew Finch 演講的例子。他提出的做法是不只在 PR 當下查，而是把檢查分到審查、發布、定期重掃與下次動筆前四個時機，並把擋下、核准、合併當成三項分開開放的權限。原始材料見 [[AI-Engineer-Finch-Building-a-Safe-Software-Factory]]。

## 同一個改動，四個檢查時機

| 時機 | 可以拿什麼比對 | 會改變的決定 |
|---|---|---|
| [審查 PR](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=284s) | 工單要求、既有呼叫端、其他開放中的 PR。已上線的依賴和準備合併的改動要分開找 | 補相容測試、調整合併順序，或交給人處理 |
| [逐步發布](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=556s) | 用 logs、traces 和 metrics 對照預期行為，觀察開啟功能之後的變化 | 擴大流量、關閉功能旗標或回退版本 |
| [定期重掃主線](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=618s) | 新揭露的漏洞會改變舊程式的風險。重複和複雜度也可能分散在許多小改動中 | 即使原 PR 已結案，仍可另開修補 PR |
| [下一次動筆前](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=687s) | 從事故、規格與審查紀錄挑出同類任務需要的規則 | 讓 coding agent 第一次實作就能顧到曾經漏掉的情境 |

沿用上例，若事故是舊版客戶端讀不到欄位，可以把「移除欄位前先跑舊客戶端的相容測試」交給下一位作者。要知道呼叫端名單有多完整，可借用 [[Jeffrey-Pinner-用-ATLAS-找出搜尋漏掉的答案]] 區分漏找對象和查錯資料的做法。

## 擋下、核准、合併要各有條件

[7:41](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=461s) Finch 把自動化拆成三項權限。團隊能先讓檢查擋住缺證據的變更，再讓指定的低風險變更自動獲得核准，最後才挑其中幾類允許自動合併。若 PR 已核准卻要等另一個 repo 先發布，保留人工合併就有實際用途。

講者參與開發的 Gitar 開啟自動核准卻沒寫條件時，只要審查沒有阻擋級問題就會核准，不看風險高低。「只放行低風險」要自己寫進[核准條件](https://docs.gitar.ai/features/code-review/auto-approve)，CI 要綠則靠分支保護（官方文件，未實測）。

[[Taylor-Luttrell-Williams-用-Gitar-驗證票務變更]] 展示一組具體的分支條件，[[Doug-Clauson-用-Kiro-Crew-決定審查何時結束]] 則說明如何決定審查何時可以結束。兩者如何銜接見 [[AI-Engineer-演講精華-人離開後的任務邊界]]。

**適用範圍。** 這是 Sonar 講者提出的工作方式。由 agent 自行調整發布範圍仍屬實驗構想；2026-12-24 時 Gitar 的[發布後驗證](https://docs.gitar.ai/features/post-deploy-verifications)也只是試點組織可用的預覽版，文件只寫查記錄與回報判定，沒提到自動調整流量或回退。[12:41](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=761s) 講者保留產品意圖、架構取捨、高風險審核與事故例外給人處理。演講沒有提供自動回滾成功率。
