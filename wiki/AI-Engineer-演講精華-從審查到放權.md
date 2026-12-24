---
title: AI Engineer 演講精華：從審查到放權
description: 綜合五場演講，從工具回傳、測試反例與操作畫面一路追到合併後監看，判斷哪些決定能交給 agent
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://www.youtube.com/@aiDotEngineer/videos
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - automation
  - testing
---

# AI Engineer 演講精華：從審查到放權

團隊想把「收到錯誤通報，修好後合併」交給 agent。先挑一張已經結案的 PR 回看。假如拿掉最後那句「已完成」，接手的人還能從紀錄判斷測了哪個情境、誰准許合併、上線後有沒有恢復嗎？

這五場在 2026-12-12 至 14 日上架。以下用同一個交付問題串起來，依次看每份證據能支持哪個決定。這是跨場整理，各團隊使用不同工具，沒有共同的成效實驗。

## 五份證據各自回答什麼

| 要做的決定 | 可以檢查的材料 | 還不知道的事 |
|---|---|---|
| 能讓 agent 接著做嗎 | [[Francisco-Arceo-保留-harness-自架推論]] 的[重試工單](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1079s)有讀檔要求，還要找到執行端回傳的策略文字 | 只有回應 ID，無法判斷壓縮後是否保留「不得改測試」 |
| 這條審查意見值得修嗎 | [[Gonzales-與-Chang-用-Omnigent-交叉審查-PR]] 的[第二位筆記持有人](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2016s)讓漏篩資料的版本確實驗不過 | 兩名 reviewer 同意第一個問題，仍可能漏掉第二個 |
| 人能直接驗收嗎 | [[Lucas-Meijer-讓-agent-把驗收畫面留給人]] 的[點餐錄影](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2695s)把按鍵、數量與金額一起留下 | 能看見症狀，還不確定是哪一行程式造成 |
| 可以自動合併嗎 | [[Luke-Alvoeiro-從-Missions-到-Workstreams-逐步放權]] 的[風險評審](https://www.youtube.com/watch?v=PEkRWqhBbl4&t=694s)用候選分支做測試，從主線讀核准政策 | 知道誰寫了 PR，仍無法推出合併後的補修機率 |
| 需要回滾嗎 | [[Karan-Vaidya-讓多個-agent-協作值班]] 把[部署後訊號](https://www.youtube.com/watch?v=UexsaUJzmjg&t=612s)送回負責人的討論串 | 有權調查與建議，仍要有人判斷回滾的後果 |

## 兩個容易混淆的決定

**審查意見可以合併收集，授權要分開看。** 在 Omnigent 工作坊，採用兩個 reviewer 的聯集能留下有用的反例。若用同樣的邏輯處理權限，只要一個 reviewer 點頭就准許合併，反而會讓最寬鬆的一方決定能不能上線。Factory 的做法提供另一個選擇，把核准規則放在候選變更無法自行修改的位置。這個對照是本頁推論。這是 Factory 的內部做法，用公開產品時不能假設已內建：2026-12-24 的現況是 Workstreams 的 agent 等人核准計畫或合併，只是照指示行事，系統不強制；要擋住未經審查的合併，得在版本控制端開 branch protection（[官方文件](https://docs.factory.com/workstreams/settings#what-factory-enforces)；一手、未實測）。

**減少模型往返和減少人的介入要分開量。** Factory 的批次搬單讓模型少讀中間結果，實際操作數量保持不變。Meijer 則讓程式停在驗收位置，省下人重新走到那一步的操作。前者可記模型請求與 token，後者可觀察人接手後還要做幾步才能判斷。兩種改善都不能單獨證明適合自動合併。

如果只委派調查，還得確認接手的工具能做哪些事。下一批 [[AI-Engineer-演講精華-人離開後的任務邊界]] 用同一個退票問題，從[語音改口](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=292s)一路追到實際送出的操作。合併前該由誰審、規則和權限上限由誰保護，見 [[AI-Engineer-演講精華-合併前的風險與權限]]。

## 用前一批的票務例子試一遍

[[AI-Engineer-演講精華-從重現到合併]] 整理過[轉票後原買家仍能取消整筆訂單](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1214s)的問題。延伸到這一批，可以按下面的順序驗收。

1. **讓舊版失敗。** 準備買家和收票人，轉票後由原買家取消，從收票人一側檢查票是否仍可使用。只驗轉票當下會錯過後面的狀態變化。
2. **把判定交給人。** 若產品允許部分退票，先決定要拒絕整筆取消，還是只退未轉出的票。兩種做法都能保護收票人，退款金額卻不同。
3. **讓人看到結果。** 用同一組測試資料展示兩人的畫面、付款紀錄和對應版本，核對核准的退款規則。
4. **留下事後檢查。** 即使能退回程式版本，已送出的退款仍須逐筆確認。可以讓 agent 找出受影響的訂單，再由負責人決定補償方式。

這是驗收設計範例，未在票務服務實跑。它也說明為什麼自動化可以先接手調查和整理，金流處置仍保留獨立決策。
