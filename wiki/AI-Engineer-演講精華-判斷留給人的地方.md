---
title: AI Engineer 演講精華：判斷留給人的地方
description: 綜合三場演講，對照模型變強時該拿掉哪些限制、哪些流程與定義仍要人寫下，以及修正怎麼留到下一次執行
created: 2026-12-18
updated: 2026-12-24
verified: 2026-12-24
source: https://www.youtube.com/@aiDotEngineer/videos
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - agent-framework
---

# AI Engineer 演講精華：判斷留給人的地方

模型越來越能自己安排工作，人還要決定什麼？這三場在 2026-12-05 至 06 日上架，講者分別來自 Google DeepMind、Fivetran 與替製造商導入 AI 的 Datadom（Mahdid 自己的小公司），談的多是自家產品或業務，都沒有對照實驗；以下的跨場判讀是本頁推論。

| 場次 | 人保留的判斷 |
|---|---|
| [[Ishaan-Dey-模型變強後重新檢查產品限制]] | 要做哪個方向、介面該為哪種使用情境省略資訊 |
| [[George-Fraser-讓資料團隊為-AI-提供脈絡]] | 業務名詞的定義（例如「進步」怎麼算） |
| [[Yacine-Mahdid-讓-agent-的經驗留到下一次執行]] | 結果好不好、該在流程哪裡插入檢查 |

## 放手和規定流程看似矛盾

三場對「要不要規定 agent 的做法」給了不同答案：

- **Dey**：為弱模型設的佇列，會扣住強模型安排工作所需的資訊；swarm 也是放寬協作規定後才可行。佇列這項只是提議；2026-12-24 的現況是 Antigravity 讓使用者自選排隊或立即送出，CLI 預設仍是排隊（[官方文件](https://antigravity.google/docs/settings/?tab=cli)，未實測）。
- **Fraser**：每一步都規定好檢索流程的中介層，會限制好模型的收益；只給一個 `AGENTS.ROOT` 入口，其餘讓 agent 自己查。這場不能當成「直連自己查一定較好」的依據：2026-12-24 的現況是 Fivetran 文件[推薦改接自家的 Agent Context MCP](https://fivetran.com/docs/context-layer)，並說 agent 直連倉儲[可能多耗 token、降低準確率](https://fivetran.com/docs/context-layer/setup-faq)；從 `AGENTS.ROOT` 直連仍支援（廠商說法，沒附評估數據）。
- **Mahdid**：報價與剪輯都靠固定的多階段 harness，因為固定階段讓 agent 知道下一步可以做什麼、出錯時回哪一步。他還得自己插入一道專家審查，agent 不知道何時需要檢查。

把三者放在一起看，差別在被規定的是什麼。Dey 主張放寬、Fraser 拿掉的是「怎麼做」的限制（何時讀指令、怎麼查資料）；Mahdid 保留的是「業務流程本身」（公司怎麼報價、剪輯分哪幾步），那是模型推不出來的領域知識。Fraser 的 F1 示範也一樣：查詢怎麼寫交給 agent，「進步」的定義要人給。

## 定義寫在 agent 找得到的地方

- Fraser 把業務定義寫進 dbt 模型，中繼資料也放進資料庫，從 `AGENTS.ROOT` 找起。
- Mahdid 把專家的判斷做成特徵抽取、正規化與工具，模型看到的已經是整理過的描述。
- 前一批 [[AI-Engineer-演講精華-agent-的工作環境與成本]] 中，Leo 把反覆糾正寫成 lint 和腳本。

共同點是：判斷不靠每次在 prompt 裡重講，而是放進 agent 每次都會經過的地方。這也是本 vault 用 `AGENTS.md` 與 [[LLM-Wiki-知識管理模式]] 的做法。

## 修正怎麼留到下一次

Mahdid 的順序最完整：自動收 trace → 把結果記在 trace 旁邊（即使晚到）→ 先修 harness、工具與 context → 剩下的失敗才考慮訓練。工廠案例中，agent 馬上產生 trace，但要一週加兩小時專家討論，才知道該從中學到什麼；人的時間是外圈迴路的瓶頸。

三場也都提醒評分本身會出錯：Mahdid 的沙箱捷徑與 agent 互相背書，Fraser 承認十選一的回歸測試管不到開放式建議的品質，Dey 提醒快速做出來的第一版會讓人接受沒意識到的決定。

## 拿來用

1. 盤點現有的 agent 限制，標出哪些是為舊模型設的，定期重測（Dey、Leo）。
2. 業務定義與流程寫成 agent 會經過的檔案、表或工具，不放在 prompt 裡口頭交代（Fraser、Mahdid）。
3. 名詞定義不清時，讓 agent 停下來問；Fraser 的示範就是 agent 主動問。
4. trace 旁邊記結果，包括晚到的人工評語（Mahdid）。

這份清單是本頁依三場整理，未經實測。關於驗證與審查的另一面，見 [[AI-Engineer-演講精華-合併前的風險與權限]]。
