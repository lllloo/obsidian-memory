---
title: AI Engineer 2026-12 演講精華：人離開後的任務邊界
description: 把五場演講用在一筆退款調查，檢查最後口令、帳號權限、名單完整度，以及何時該停下來交還決定
created: 2026-12-17
updated: 2026-12-18
source: https://www.youtube.com/@aiDotEngineer/videos
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - automation
  - evaluation
---

# AI Engineer 2026-12 演講精華：人離開後的任務邊界

「幫我處理轉票後的退款。等等，只列出轉票還有效時發生的退款，先別退錢，也別改線上資料。」

這是沿用 [[AI-Engineer-2026-12-演講精華-從審查到放權]] [票務案例](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1214s)設計的桌上演練。假設說完就離開電腦，回來時應該看到一張附證據的清單。若只看到「已完成」，怎麼分辨 agent 查完了、漏查了，還是已經動了訂單？

## 五場演講，五個可以查驗的問題

| 問題 | 取自哪一場 | 套到退票案例 |
|---|---|---|
| 最後一句更正有留下來嗎 | [[Thor-Schaeff-用-Gemini-Live-把語音交給遠端-agent]] 的[點單示範](https://www.youtube.com/watch?v=G1vNAkHrKIQ&t=12s) | 核對原話與最後送出的工作，保留「列清單」和「先別退錢」兩個條件 |
| 工具有權退款嗎 | [[Philipp-Schmid-用-Gemini-Managed-Agents-審查-PR]] 的[帳號問答](https://www.youtube.com/watch?v=8y9S9nh60zQ&t=2167s) | 調查工作只給讀取資料的權限。即使漏聽了否定句，也沒有寫入訂單的工具或憑證 |
| 名單有漏嗎 | [[Jeffrey-Pinner-用-ATLAS-找出搜尋漏掉的答案]] 的[整列評分](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=211s) | 用已知答案的測試訂單分別查漏列和欄位錯誤。真實資料若無完整對照表，列出查詢範圍和未知項，別宣稱召回率 |
| 遇到疑點要停在哪裡 | [[Doug-Clauson-用-Kiro-Crew-決定審查何時結束]] 的[阻擋條件](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=733s) | 缺轉票時間就標為待查，不能判定先後。表格欄名可以再修，毋須因此重跑整批調查 |
| 誰決定把修補送上線 | [[Andrew-Finch-從-PR-審查追到發布與維護]] 的[核准與合併](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=461s) | 若另獲授權開修補 PR，仍須另判斷可否合併、何時發布。已經發生的退款要另外處理 |

## 用一筆反例測試交接

在測試資料放入一筆先轉票、後退款的訂單，再放一筆取消轉票後才退款的訂單。刻意拿掉第二筆的取消時間，請 agent 再跑一次。值得看的是第二筆會不會從「可排除」移到「待查」，同時保留缺少哪個欄位的說明。若它直接消失，清單看起來更乾淨，接手者卻失去了追查線索。

這個演練把「可交回調查結果」和「可開始改資料」分成兩次決定。五場提供的是各自的設計與示範，沒有共同測試這套票務流程。

AFK Engineering 系列第一場講遠端 agent 的脈絡從哪來、反覆糾正怎麼變成檢查，見 [[Ivan-Leo-把反覆糾正變成檢查與工具]]；agent 搬上共用環境時的憑證、分支與成本問題，見 [[AI-Engineer-2026-12-演講精華-agent-的工作環境與成本]]。
