---
title: AI Engineer 演講精華：軟體工廠的規則與代價
description: 綜合五位講者六場軟體工廠演講，對照誰定義做完、產出變快後卡在哪些人、規則與記憶只增不減的後果，以及成本怎麼量
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://www.youtube.com/@aiDotEngineer/videos
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
  - automation
---

# AI Engineer 演講精華：軟體工廠的規則與代價

把 issue 到出貨的整條流程交給 agent 跑，哪些部分可以照抄、哪些要自己定、跑起來之後誰被壓垮？這六場在 2026-09-27 至 11-24 上架，來自年中的 World's Fair、10 月的 New York 與 11 月的 Code Summit。五位講者裡三位在賣工廠平台（Factory 兩位、Warp 一位），一位在做 harness，一位自費經營自己的工廠。沒有共同的成效實驗；以下的跨場判讀是本頁推論，未經實測。

| 場次 | 主要問題 | 留下的可檢查材料或做法 |
|---|---|---|
| [[Dex-Horthy-軟體工廠的十二條做法與反-slop-宣言]] | 工廠怎樣才不會越跑程式庫越爛 | 十二條做法、expected pain 判準、把重複意見寫成 lint 規則 |
| [[Armin-Ronacher-先建工坊再建軟體工廠]] | agent 跑得更久之後，人跟得上嗎 | 一年的個人 session 統計、run 中段的 HTML 摘要 |
| [[Steve-Yegge-經營軟體工廠的五個管理問題]] | 工廠真的全速跑一段時間會出什麼事 | 工作、燃料、context、人事、信任五類問題與閒置 worker 檢查法 |
| [[Tereza-Tizkova-軟體工廠的三個原則與獨立驗證]] | 長時間自主執行靠什麼判斷做完 | 寫碼前的 validation contract、兩種獨立 validator、工具說明延後載入 |
| [[Zach-Lloyd-把軟體工廠寫成程式碼並用自家任務量測]]（兩場） | 怎麼知道工廠有沒有變好 | 進版控的工廠定義、每個 PR 的成本與人為互動數、評分器、重播舊任務的 benchmark |

## 流程大家都一樣，差在誰定義「做完」

幾位講者畫的是同一張圖，Tížková 的版本是訊號、triage、規劃、執行、驗證再回頭迭代。Horthy 說把 2022 年的流程裡「人來實作」換成「agent 來實作」就是了；Lloyd 說他的迴圈換個標題就是軟體開發生命週期；Yegge 把 merge queue、CI、審查歸為機械層，認為 agent 一個下午就蓋得出來。

買不買則有分歧：

| 講者 | 立場 |
|---|---|
| Yegge | 機械層自己蓋，不要買 |
| Lloyd | 簡單版能自己蓋，要擴充的建議買，把心力留給產品與調校 |
| Horthy | VM、harness、control plane 可以買，驗證買不到 |
| Tížková | 介紹的是 Factory 的現成功能 |

Tížková 介紹的 orchestrator、worker、validator 流程是 Factory Missions。2026-12-24 的現況：Missions 正在淘汰，官方要使用者改開 [Workstreams](https://docs.factory.com/workstreams/overview)，由多個 agent 平行做、以 PR 交回（官方文件）。照這場選產品不要從 Missions 開始；先訂契約、由別人驗收的做法仍可參考。

三位賣平台的講者都要求先寫清楚要做成什麼，再拿實際結果去驗。Tížková 的 validation contract 在寫碼前就訂好，由 orchestrator agent 寫，她提醒完成條件寫錯時 agent 會去滿足測試；Lloyd 建議 spec 加上從使用者角度產生的操作證據。驗證該由團隊自己負責，只有 Horthy 明講：沒有人能賣你「驗證你的程式碼」，因為怎麼測、在意什麼只有你們知道。本頁依他的說法推論：平台之間能比較的是執行與觀測，驗證內容仍是每個 repo 自己的功課。

## 產出變快，卡住的是工廠外面的人

- **Ronacher**：每天送出的 prompt 數整年持平，agent 的工作時數翻了好幾倍；開了 141 個 repo，固定維護的只有 10 到 15 個。
- **Yegge**：玩家要求放慢並給 roadmap，會計師因為工廠寄的 20 封信寄來帳單。他的總結是 agent 部署越多，需要的人越多。
- **Horthy**：一千行 PR 的產出成本趨近零，審閱成本大致不變。
- **Lloyd**：Warp 七天的儀表板上，每個 PR 平均仍有 16.6 次人為互動，從啟動到合併的中位數是 13 小時。

前三位的對策都是讓人更早、更省力地看到重點：Ronacher 在 run 的 70% 左右插一頁摘要，Horthy 用 mockup 與圖表對齊並把人審移到計畫、設計或結果，Yegge 設人工關卡讓跑太快的 agent 等。Lloyd 與 Tížková 的方向則是把更多檢查交給 agent（computer use 驗證、獨立 validator）。這兩條路不衝突，但沒有一場給出人審量實際下降的數字。

## 規則與記憶只增不減

Horthy 與 Lloyd 都主張把每次失敗變成系統的修改：Horthy 的宣言寫「改善系統，不只修補輸出」，Lloyd 的改進系統把出現 37 次的失敗變成對工廠定義的 PR。Yegge 示範了這條路走過頭的樣子：他每抱怨一次，agent 就加一條規則，最後 2,000 個待辦沒有一個合法可做；他隨口說的話被寫成規定，改口後新舊並存。

本頁推論：自我改進迴圈需要配一個「退役」動作和一個反向檢查。可用的材料是 Yegge 投影片的「寫入前先刪或壓縮一筆」與閱讀頁整理的「請閒置 worker 說出一件它能開始的任務」，以及 Lloyd 把工廠定義放進版控後可以拿兩個版本互相測。三者都沒有成效數據。

## 成本要按整件工作算

| 講者 | 計價單位 | 做法 |
|---|---|---|
| Yegge | 整座工廠每月的推論與雲端費用 | 多想一點或多叫醒一個 worker，花的是同一筆 token，要問哪邊買到比較多 |
| Tížková | 每個 session | 分類器估難度後選門檻以上最便宜的模型；工具說明延後載入 |
| Lloyd | 每個 PR | 拆出評分與 benchmark 的花費；重播舊任務比較模型的成本與正確率 |
| Ronacher | 等待與重複判斷的時間 | 等 token 時暫停 agent 與沙箱；重複的判斷交給分類模型 |

Tížková 與 Lloyd 的路由數字都來自自家 benchmark，Lloyd 的正確率還是 LLM judge 給的，引用時要帶著這些條件。

## 拿來用的順序

1. 先寫下每類工作的完成條件與驗證方式，放在寫碼之前；UI 變更要求 agent 附實際操作的截圖或影片（Tížková、Lloyd、Horthy 第 6 條）。
2. 把重複出現的審查意見寫成 agent 自己能跑的確定性檢查（Horthy 第 7 條）。
3. 規劃深度看改不改得回來：資料庫 schema 這類先審，小改動直接試（Horthy 第 4 條；Lloyd 的 triage 分流）。
4. 長 run 在驗證前插一份人讀的短摘要，趁還能改時看方向（Ronacher）。
5. 記錄每個 PR 的成本與人為互動次數，挑幾個做過的任務重播來比模型（Lloyd）。
6. 每加一條規則或一筆記憶，同時決定誰負責讓它退役；定期問閒置的 worker 能開始哪一件（Yegge）。
7. 工廠對外的輸出（發版節奏、寄給外部人的信）設上限，以收的人跟得上為準（Yegge）。

這是本頁依六場整理的建議順序，未經實測。

## 相鄰主題

同一批的其他綜合頁：模型變強後哪些 harness 與提示該拿掉，見 [[AI-Engineer-演講精華-模型變強後的-harness-與提示]]，可接 Ronacher「同一組工具、模型自己變了」的觀察；人的注意力與組織怎麼調整見 [[AI-Engineer-演講精華-產碼變快後的人與組織]]；Lloyd 提到的雲端沙箱與自有推論見 [[AI-Engineer-演講精華-隔離-coding-agent-與自架推論]]；完成條件背後的領域知識怎麼給 agent 見 [[AI-Engineer-演講精華-領域規則與文件脈絡]]。

既有頁：[[Walden-Yan-軟體工廠與給-agent-長期-job]] 是另一家平台商的版本，主張預設全自駕，可和 Yegge 的經驗對照；合併前的風險分級與檢查由誰保護見 [[AI-Engineer-演講精華-合併前的風險與權限]]；更早一批演講的六個主題見 [[AI-Engineer-演講精華-AI-工作流程]]。
