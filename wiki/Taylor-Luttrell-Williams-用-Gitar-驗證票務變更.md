---
title: Taylor Luttrell-Williams 用 Gitar 驗證票務變更
description: 用轉票後退款、強制加價與重複掃碼三個 PR，區分審查要找的問題、能重跑的測試和合併權限
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/d9EXwn1Eshs-hands-on-gitar-ai-code-verification-agent
published: 2026-12-17
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - testing
  - automation
---

# Taylor Luttrell-Williams 用 Gitar 驗證票務變更

買三張票，轉兩張給朋友，再用原買家的帳號取消整筆訂單。假如朋友手上的票也跟著失效，**轉票功能可以每個測試都過，收票人仍然進不了場**。Sonar 的 Taylor Luttrell-Williams 用同一套 Python 票務範例，示範三種需要不同證據的問題。

來源為 [[AI-Engineer-Luttrell-Williams-Hands-on-Gitar]]（[工作坊影片](https://www.youtube.com/watch?v=d9EXwn1Eshs)）。以下對照公開練習分支，未在 GitHub 安裝或授權 Gitar。

## 三個 PR，三個驗收問題

| 影片位置 | 回查工作坊程式 | 下次怎麼攔 |
|---|---|---|
| [16:19 轉票](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=979s) | [取消訂單](https://github.com/sonar-samples/workshop-gitar-nov/blob/stage-1/boxoffice/orders.py#L51-L72)查原買家、訂單狀態、開演時間與票是否已使用。通過後全額退款並作廢全部票，沒查持票人是否已變 | 轉出兩張後，原買家再取消。依工作坊方案應拒絕整單取消，同時驗證收票人仍可用票、付款端沒有退款 |
| [23:30 顯示票價](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=1410s) | [活動 API](https://github.com/sonar-samples/workshop-gitar-nov/blob/stage-2/boxoffice/api/events.py)把票面價與費用分欄，[結帳](https://github.com/sonar-samples/workshop-gitar-nov/blob/stage-2/boxoffice/pricing.py)每張另加 350 美分。違反「顯示價須含強制費用」的專案規則 | 定價 5,000 美分的票，顧客應先看到 5,350，三張合計 16,050。從顧客看到的值驗算，避免直接複製結帳函式當預期值 |
| [35:53 重複掃碼](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2153s) | [scan](https://github.com/sonar-samples/workshop-gitar-nov/blob/stage-3/boxoffice/checkin.py)查得到有效票就寫入時間。第二次仍能查到同一張票，會蓋掉第一次紀錄 | 連掃兩次，第二次應回 409，且保留第一次時間。這個順序案例仍不足以證明兩台閘機同時掃碼也安全 |

前兩例在示範中已有綠色檢查。第一例需要跨功能追蹤權利變化，第二例必須先知道票價對顧客的承諾。第三例已經有失敗測試，審查者可以直接檢查修法有沒有保住原來的斷言。表中驗收設計是依程式推導，未實跑這三個分支。

## 把審查發現和合併條件分開

[工作坊 README](https://github.com/sonar-samples/workshop-gitar-nov/blob/main/README.md) 把容易混淆的動作分得很清楚。

1. **找問題。** 在 `.gitar/review/` 寫入票價要求，讓 reviewer 有標準可比。在 `.gitar/rules/` 另設事件觸發的留言動作。儀表板顯示執行一次規則，只能證明有動作。
2. **改分支。** 在單一發現下回覆 `gitar fix`，或在第三個練習授權該 PR 自動套用修補。回來檢查修補 commit 改了什麼，尤其注意是否只把失敗測試改綠。
3. **合併。** [36:24](https://www.youtube.com/watch?v=d9EXwn1Eshs&t=2184s) 分開開啟自動套用與自動合併。練習還仰賴 Gitar 的自動核准權限、GitHub 允許自動合併，以及目標分支將 `test` 列為必要檢查。畫面中 Gitar 自己的檢查通過時，必要測試仍可失敗。必要檢查不能省：Gitar 的合併條件[不能引用 CI 狀態](https://docs.gitar.ai/features/code-review/auto-merge)，寫「測試要綠」會直接當成已滿足，自動核准也不看 CI 結果，測試沒過只能靠 GitHub 的規則擋下（官方文件一手、未實測）。

**方案門檻。** 依 2026-12-24 的[定價頁](https://www.sonarsource.com/plans-and-pricing/gitar/)，審查與手動 `gitar fix` 用 Core 即可；自動核准、自動修到 CI 通過、自訂檢查要 Pro，所以試用期過後，第三個練習在 Core 上不能照跑。採 OSI 授權的非商業公開專案可免費使用 Pro 功能。

**證據限制。** 講者在等待時展示過去的結果，也在第三次送出指令後先往下講。勿把範例流程當成現場三個 PR 都自動修好並合併的紀錄，更不能據此推估工具檢出率。值得留下的是「收票人還能不能進場」這種可重跑的問題。

若票務 API 的呼叫端散布在其他 repo，還要查誰依賴舊行為，以及哪些未合併的 PR 也會受影響。[[Andrew-Finch-從-PR-審查追到發布與維護]] 從[跨專案檢查](https://www.youtube.com/watch?v=c3Zw3I_aowU&t=284s)延伸到發布後的觀察。

[[Nagaraj-與-Kiuna-用-Kiro-Crew-分流與重現-issue]] 讓人保留最後合併權，正好對照第三個練習。如何把驗證結果交給下一個人，看 [[AI-Engineer-演講精華-從重現到合併]]。
