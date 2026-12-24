---
title: Doug Clauson 用 Kiro Crew 決定審查何時結束
description: 以六票全綠、非阻擋建議與安裝測試，區分單一 PR 通過審查和合併後整套軟體能否發布
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/dhlpFrzDyoU-ship-more-as-team-one-kiro-crew
published: 2026-12-11
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - testing
  - automation
---

# Doug Clauson 用 Kiro Crew 決定審查何時結束

一個 PR 每次改完都冒出新意見，何時才能合併？Doug Clauson 描述 Kiro Crew 團隊的做法。先要求審查者表明哪一條意見足以擋下這次改動，再決定要不要讓修補工作繼續。來源見 [[AI-Engineer-Clauson-Ship-More-as-a-Team-of-One-with-Kiro-Crew]]。

## 人離開後，工作先停在哪裡

[6:56](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=416s) 開多個 session 後，工程師得記得哪一個已做完、誰在等回答、結果要交給誰。固定流程可以接手正常的交接，卻很難處理一張小 issue 做到一半才發現要改好幾個元件的情形。

[8:26](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=506s) 團隊再交給一個協調 agent 追進度、檢查結果，遇到卡關便判斷要重試或重新規劃。這個功能演講時叫 Ultra Mode，現已改名 [conductor mode](https://kiro.dev/changelog/crew/0-13/)，標準版可直接用，LTS 版沒有。要找下一個值得自動化的步驟，可以先記錄自己每次回到電腦前替工作做了什麼決定。

## 六票全綠，仍可留有建議

1. [先分意見的輕重](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=733s)。建置失敗必須修，變數名稱可以更清楚則可留待之後。若以清空所有意見為目標，每次改名都讓審查者有機會再開一輪。團隊的 [CI 規範](https://github.com/kirodotdev/KiroCrew/blob/main/docs/ci/ci-and-reviews.md)給了判準：要擋就得寫出實際會發生的情境和看得到的錯誤結果，兩者都沒寫就算通過；缺必要證據（如 UI 改動沒附截圖）則一律擋下。
2. [先快篩，再分工](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=793s)。先挑出檔案放錯目錄這類便宜的錯誤。兩個不同模型家族各看程式碼，另外四票分別看設計、是否解到原問題、使用體驗與安全性。第二套快取即使能跑，設計審查仍可追問原有的快取能否共用。
3. [按票決定去向](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=853s)。六票全綠才進合併流程。只要一票紅，便交回 repo 的 `prepare-pr` skill 嘗試修補。開發者抽查審查紀錄，確認各角色有照流程判斷，並檢查結果是否符合預期。上述規範另寫明：有寫入權限的人可附理由放行誤判的紅燈，而真正的合併閘門是人工核准。
4. [發布前重新安裝](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=946s)。把已合併的版本下載、安裝、啟動，走過核心操作。這一步才看得到多個改動組合在一起的結果。

[[Nagaraj-與-Kiuna-用-Kiro-Crew-分流與重現-issue]] 的練習停在人工合併前。若要讓綠燈直接觸發動作，可再看 [[Andrew-Finch-從-PR-審查追到發布與維護]] 怎麼把核准與合併分開。跨場整理見 [[AI-Engineer-演講精華-人離開後的任務邊界]]。

**數字的分母。** [一週合併逾三千個 PR](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=189s) 是整個專案的數量，含團隊外貢獻，而且是單週高點，之後六週每週約 1,770 到 2,200 個（[GitHub 搜尋](https://github.com/kirodotdev/KiroCrew/pulls?q=is%3Apr+is%3Amerged+merged%3A2026-12-14..2026-12-20)，2026-12-24 計數）。單人同時操作五十多個 session 是講者報告的並行規模。兩者無法換算成個人生產力倍數，也沒有對照組能估出六票制的效果。
