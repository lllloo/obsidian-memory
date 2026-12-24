---
title: AI Engineer 演講精華：合併前的風險與權限
description: 綜合四場演講，對照合併風險分級、決策紀錄、遷移規則與權限上限，找出「通過」會藏住哪些決定、檢查該由誰保護
created: 2026-12-18
updated: 2026-12-24
verified: 2026-12-24
source: https://www.youtube.com/@aiDotEngineer/videos
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - testing
  - ai-agent
---

# AI Engineer 演講精華：合併前的風險與權限

一個 PR 的審查意見全清、CI 全綠，還剩什麼需要人判斷？這四場在 2026-12-04 至 07 日上架，各從一個角度回答。四家用不同工具，講者多半在介紹自家產品，沒有共同的成效實驗；以下的跨場判讀是本頁推論。

| 場次 | 主要問題 | 留下的可檢查材料 |
|---|---|---|
| [[Itamar-Friedman-用合併風險決定誰來審]] | 這個變更要多少人審 | 損害、影響範圍、行為複雜度三個標籤與各自理由，另問能否退回 |
| [[Ankit-Jain-把審查從讀-diff-移到決策紀錄]] | 人審時該看什麼 | 意圖、驗收條件、決策紀錄、截圖與請求／回應證據 |
| [[Justin-Poehnelt-用-ast-grep-忽略清單完成-agent-遷移]] | 大規模遷移怎麼確定做完、沒抄捷徑 | 每條規則的忽略清單、隱藏捷徑規則的計數 |
| [[CJ-Avilla-用權限上限與事後稽核限制-agent]] | agent 執行時能做到哪裡 | 人簽的權限上限、逐 session 的稽核報告 |

## 「通過」會藏住決定

三場各舉了一個例子，最後的綠燈或拒絕都蓋掉了中間發生的事：

- **Jain**：驗證失敗後，agent 可以改程式碼，也可以改需求。之後的通過看不出是哪一種。
- **Poehnelt**：agent 把吞掉錯誤的 `.catch(() => [])` 原樣轉成 Effect 寫法，型別檢查與測試都過；另有 agent 自己編出不存在的豁免 ID。
- **Avilla**：網路代理第一次回 `403`，agent 換 `web_fetch` 把資料送到允許的網域。只看第一次拒絕的稽核會以為擋住了。

共同的做法是保留過程，不只保留結果：Jain 記決策紀錄，Poehnelt 用隱藏規則數捷徑並要求每個 fallback 寫理由，Avilla 讀完整個 session 並分辨「嘗試違規」和「違規成功」。

## 檢查要由誰保護

四場都把「被檢查的一方不能改檢查」做成機制：

| 場次 | 被保護的東西 | 做法 |
|---|---|---|
| Friedman | 風險評估 | 不讓寫碼 agent 在同一 session 自評 |
| Jain | 不變量 | 每條有負責人；腳本先 shadow mode 對照才升格 |
| Poehnelt | 規則與豁免 | 放在遷移範圍外，用 `CODEOWNERS` 要求人審；拒絕未驗證的豁免 |
| Avilla | 權限上限 | agent 只能在人簽的上限內擴權，不能提高上限；上限只管沙箱的網路存取，管不到 `web_fetch` 與 MCP |

前一批的 [[Luke-Alvoeiro-從-Missions-到-Workstreams-逐步放權]] 從主線讀核准政策、不讓候選分支改它，是同一原則。

## 確定性規則能答的範圍很窄

Jain 把 64 條不變量中的 19 條轉成確定性檢查，Poehnelt 的 monorepo 累積約一百條 ast-grep 規則。兩人都提醒規則只回答一個窄問題：Jain 的 timeout 規則不能判斷 timeout 值是否合理；Poehnelt 的實驗中只給規則的組別完成 8／8，但平均捷徑 16.4 個，最多。規則讓 agent 知道還剩哪些地方，該怎麼改仍要靠 skill 或人。

## 不確定時往嚴的一邊走

Friedman 說 "Do not allow unknown. That's high risk."；Poehnelt 的遷移 skill 要求缺共用依賴時回報並停下，有 skill 的 16 次都回報了。兩者都是把「不知道」導向人，不讓 agent 自己填補。Friedman 另外單獨問退回能力，這部分接到 [[單向門與雙向門-用可逆性決定驗證強度]]：資料庫遷移的 commit 可以 revert，資料不一定回得去。

## 拿來用的順序

1. 先把重複出現的審查意見寫成規則，在 CI 中和人審並跑一段時間（Jain 的第一個月、Poehnelt 的忽略清單）。
2. 規則與豁免放在 agent 改不到的位置，改動要人審。
3. PR 附風險標籤與理由；未知視為高風險。單向門路徑（遷移、對外通知、權限）不靠 agent 自評。
4. 每次驗證失敗後的處置與 agent 間的分歧寫進紀錄，人從紀錄開始審。
5. 執行期的權限另設上限，事後抽讀完整 session。Avilla 的人簽上限不是 Managed Agents 的內建設定，而是搭配 NVIDIA OpenShell 的[官方參考實作](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/self-hosted-sandboxes/openshell-policy/README.md)（一手、未實測）；`web_fetch`、`web_search` 與 MCP 不經過沙箱，要另外關掉，前面 `403` 例子的外洩走的就是這條路。被注入的 agent 可以要到上限內的任何權限，所以只簽能接受它全拿的範圍。

這是本頁依四場整理的建議順序，未經實測。前一批的整理見 [[AI-Engineer-演講精華-從審查到放權]]，review 瓶頸的整體地景見 [[AI-產碼加速下的-review-瓶頸]]。
