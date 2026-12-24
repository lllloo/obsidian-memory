---
title: AI Engineer 演講精華：從重現到合併
description: 從五場演講追蹤一張通報如何變成可驗收的修補，辨認重現、版本、合併權限與實際恢復之間的缺口
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://www.youtube.com/@aiDotEngineer/videos
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - testing
  - evaluation
  - automation
---

# AI Engineer 演講精華：從重現到合併

一張卡片顯示綠燈，可能只代表有人執行過檢查。要決定能不能交付，先把它換成一句能查證的話。例句是「刪除中間一筆後再新增，現在每筆筆記都有不同 ID」。這句話可以在修補前後各跑一次，也能指出還缺哪個版本的執行結果。

**重點**：綠燈要對應到最後一版改動，也要用能讓錯誤現形的測試資料，才算修補的證據。同樣是綠燈，能不能接著自動合併取決於各流程的權限設定；合併後還要在實際環境複驗。

以下選自 2026-12-14 至 17 日上架的五支影片，按工作交接順序排列。Chin 父女與 Debois 的現場版補在原主題頁，兩次錄影共用一頁。

## 從一張通報追到交付

| 交接點 | 這一步留下什麼 | 容易太早宣告的結果 |
|---|---|---|
| [[Meyer-與-DAntonio-讓-Devin-從-Slack-接手工作]] | 原回報者、受影響環境、要恢復的操作。[付款案例](https://www.youtube.com/watch?v=G5HSZdJKzCQ&t=914s)可以直接請當事人重試 | 已在討論串回覆就結案 |
| [[Nagaraj-與-Kiuna-用-Kiro-Crew-分流與重現-issue]] | [同一個重現步驟](https://github.com/kirodotdev-labs/sample-kiro-crew-app-workshop/blob/main/answer-key.md)串起四件通報，指定一張主卡修復 | 把四個症狀派成四份互相衝突的工作 |
| [[Taylor-Luttrell-Williams-用-Gitar-驗證票務變更]] | [轉票後仍可取消](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1214s)揭露了原買家的殘留權限。把新發現寫成回歸測試 | 轉票成功就假定收票人權利受保障 |
| [[Stephen-Chin-與-Cassandra-Chin-PR-描述要附證據包]] | [檢查執行與最後改動的順序](https://www.youtube.com/watch?v=8DEN90VhnRo&t=484s)，讓 reviewer 知道測的是哪一版 | 把早於最終修改的綠燈抄進 PR |
| [[Patrick-Debois-多人多-agent-同時合進同一-main]] | [驗證排隊中的改動組合](https://www.youtube.com/watch?v=jff02Et8VvA&t=701s)，再看上線後能否恢復 | 每個分支單獨過關，就假設合在一起也能用 |

從「證據是否對應最後一版」再往前問，測試資料能不能讓錯誤現形？[Omnigent 工作坊](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2016s)的 CSV 案例說明單一持有人的資料為何驗不出越界，跨場對照見 [[AI-Engineer-演講精華-從審查到放權]]。

## 綠燈之後，誰能合併

[Kiro 練習](https://github.com/kirodotdev-labs/sample-kiro-crew-app-workshop#what-the-app-may-and-may-not-do)把綠燈當作交給人看的時機，agent 留下本機差異，維護者自己合併。[Gitar 第三階段](https://github.com/sonar-samples/workshop-gitar-nov#stage-3-ci-failure-then-auto-apply-and-auto-merge)允許替指定 PR 寫修補並啟用自動合併，前提是把必要測試設在目標分支。兩邊即使拿到相同的測試結果，下一步能做的動作也不同。

一個可沿用的交接寫法如下，方括號表示還缺證據。以 [[Nagaraj-與-Kiuna-用-Kiro-Crew-分流與重現-issue]] 本機實跑的筆記程式 jot 為例，只填到已經證明的位置。

> **重現**　新增 a、b、c，刪掉 2，再新增 d。舊版輸出 1、3、3，既有九項測試通過。<br>
> **修補後**　[提交或工作樹識別] [同一組操作的輸出] [新增回歸測試結果]<br>
> **交付**　[誰能合併] [整合後由誰在哪個環境複驗]

這是跨場推論。講者各自展示不同系統，沒有共同對照實驗。若需要檢查驗證紀錄本身是否可信，接著看 [[AI-Engineer-演講精華-AI-測試與驗證實戰]] 第 3 節的本機完成證明與事後稽核。
