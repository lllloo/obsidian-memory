---
title: Ankit Jain 把審查從讀 diff 移到決策紀錄
description: Aviator 九人團隊 PR 量翻四倍後的審查改法：agent 先互辯、記下意圖與決策、把重複意見變成有主人的不變量
created: 2026-12-18
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/Hs6nyeN5-bw-fighting-slop
published: 2026-12-04
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - testing
---

# Ankit Jain 把審查從讀 diff 移到決策紀錄

Aviator 的九名工程師一年前每週合併約 100 個 PR，後來變成 400 個，審查的人沒變。Ankit Jain 在 [[AI-Engineer-Jain-Fighting-Slop]] 講他們試過三次、最後留下的六個做法。講者開場就說明公司據此做了產品（Aviator Verify），這是利益揭露。

## 先失敗的三次

1. **加 AI reviewer**：bot 很快佔了大多數留言，多半是可有可無的改進。人還在寫的留言，大多是關於決策。
2. **改審規格**：實作途中假設會改，但沒人回頭改文件；人不讀程式碼後，落差就沒人發現。退回審 diff。
3. **把審查移到 PR 之前**：自寫 skill 加 hook，送出前先審。效果最好，但 agent 的發現隨 coding session 消失，人還是得讀整份 diff。

## 人在審查裡到底做什麼

他引用 [2013 年 Microsoft 研究](https://www.sback.it/publications/icse2013.pdf)：44% 的開發與測試人員把找 bug 列為審查首要原因，但被分析的留言只有 14% 指出 bug（兩個百分比計算的對象不同）。他回看自己審過的一個 PR：14 個討論串中 8 個來自 bot，實質內容只有 1 個真 bug、3 條以前講過的規則、2 個決策。重複的規則該自動化，決策的討論該保留。

## 六個做法

| 做法 | 內容 |
|---|---|
| Argue | 送出前讓獨立 reviewer agent 和寫碼 agent 互辯；分歧結果記成「接受風險」或「後續修」 |
| Capture | 每個變更記意圖（為什麼）與驗收條件（行為應如何），驗收條件隨對話更新，不凍結在第一個 prompt |
| Codify | 從一年的審查留言萃出 200 個候選、合成 64 條不變量，每條寫明規則、範圍、驗證方式、出處、負責人 |
| Prove | 依驗收條件產驗證計畫，起 server 讓 agent 操作，留下截圖與請求／回應給人檢查 |
| Debate | 決策集中到一份紀錄，人略讀已定案的、裁決未定的、推翻不同意的 |
| Own | 規則與驗證機制要有人負責；他稱理解流失為 context debt |

**Codify** 的細節：64 條中 19 條轉成確定性檢查，例如用 `ast-grep` 找沒設 timeout 的請求呼叫。腳本先以 shadow mode 和模型審查並跑、比對結果，滿意才升格。這個做法和 [[Justin-Poehnelt-用-ast-grep-忽略清單完成-agent-遷移]] 把 ast-grep 規則接進 CI 是同一類。

**Debate** 有一個容易漏的決策來源：驗證失敗時，agent 可以改程式碼，也可以改需求。之後的「通過」會把是哪一種藏起來，所以兩條路都要記。這對應 [[AI-自主工作流的實證檢驗]] 記錄的 agent 改測試讓自己過關的風險。

## 結果與導入

[19:50](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1190s)：中位合併時間從 2.1 天降到 3.4 小時（逐字稿原話 "three point four hours, where it used to be two point one days"），每個 PR 的人類討論串從 6.2 降到 1.3，每 100 個 PR 的 revert 少了 40%（投影片與[公司 blog](https://www.aviator.co/blog/how-we-review-4x-more-ai-code-without-reading-every-line/) 數字相同）。這是單一團隊的前後比較，無法分離審查改法的效果，也不知道漏了多少缺陷；討論串變少部分只是討論搬到決策紀錄。

不讀 diff 有例外，也有漏網：每個 PR 仍由人核准，安全、認證與計費仍逐行審；曾有變更通過所有關卡，卻因沒有索引的查詢停機 18 分鐘。後兩點出自 [InfoQ 對他 2026 年 11 月 QCon 演講的報導](https://infoq.com/news/2026/11/qcon-sf-26-kill-code-review)（二手，內容為講者自述）。

[21:13](https://www.youtube.com/watch?v=Hs6nyeN5-bw&t=1273s) 的導入建議：第一個月同時審程式碼和規則，預留雙倍工作；起手式是讓 agent 讀最近 1,000 條審查留言、挑前 20 個重複主題寫成 CI 檢查。結尾一句："You can't outsource your understanding."

跨場對照見 [[AI-Engineer-演講精華-合併前的風險與權限]]；review 瓶頸的整體地景見 [[AI-產碼加速下的-review-瓶頸]]。
