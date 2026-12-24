---
title: Francisco Arceo 保留 harness 自架推論
description: 追蹤一次工具呼叫由誰執行、歷史怎麼還原，區分自架模型、外部搜尋與推論快取各自的責任
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/8qaJcrhTraA-keep-harness-own-your-inference
published: 2026-12-13
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - agent-framework
  - context-engineering
---

# Francisco Arceo 保留 harness 自架推論

Baseten 的 Francisco Javier Arceo 在 [[AI-Engineer-Arceo-Keep-the-Harness-Own-Your-Inference]] 拆開客戶端、Agentic API 和推論引擎。以下依示範與 [vLLM Agentic API 專案](https://github.com/vllm-project/agentic-api)整理，未在自己的 GPU 部署。

**重點**：

- 模型要求讀檔、執行端真的讀到、下一次推論收到結果，是三件事，要查三份不同的紀錄。
- 模型在自己機器上，不代表查詢內容全留在本機；示範裡的網頁搜尋就交給外部供應商。
- 多人或多團隊先不要共用一套部署：到 2026-12-24，已存的對話仍未依使用者或租戶隔離。
- 壓縮後的續接要自己驗收，講者公布的一次自測不能推論壓縮普遍可靠。

## 用一張重試策略工單追兩次請求

Codex 顯示模型想讀一份規則檔，紀錄裡也有一條完整的命令。**哪一行能證明它真的讀到內容？** 要找到執行端回傳的文字和結束狀態，再看下一次推論是否拿到那份結果。

| 位置 | 手上有什麼 | 應該去哪裡查 |
|---|---|---|
| [17:59 第一次推論](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1079s) | 工單、不得新增依賴、不得改測試，模型要求先讀策略 | 回應的工具呼叫和參數，只能證明提出了要求 |
| 客戶端執行 | 工作副本中的規則檔 | 命令的結束狀態與實際輸出，確認讀到的是指定內容 |
| [19:30 第二次請求](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1170s) | 前一個回應 ID 加上本次工具結果 | 伺服器要從儲存層還原歷史，模型才能把結果接回原本的工單 |

[工具分工表](https://github.com/vllm-project/agentic-api#-tool-ownership)另外列出兩條路徑。網頁搜尋、檔案搜尋等可由閘道執行並接著推論，供應端原生工具則交給上游。一次客戶端請求可能經過多輪模型生成。排查延遲時，只數 HTTP 請求會把閘道內的工作漏掉。

## 自架了什麼，還有哪些服務在外面

- [6:11 的示範](https://www.youtube.com/watch?v=8qaJcrhTraA&t=371s)在 DGX Spark 上用 vLLM 跑開放模型，Claude Code 是操作入口，網頁搜尋交給 You.com。模型在自己機器上，不代表查詢內容全留在本機。重現要有支援工具呼叫的推論服務、前方的 Agentic API、指向該服務的客戶端。網搜可省略，啟用時依[所選供應商](https://github.com/vllm-project/agentic-api/blob/main/docs/guides/web-search.md)設定憑證。
- [22:14 的檔案搜尋](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1334s)以 Milvus 建索引。講者起初把結果看成同一份文件，[24:43](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1483s)才辨出 glmnet 與 elastic net 兩份。要驗證引文，就留段落及檔案 ID。
- 口頭說檢索結果和 OpenAI 相近，缺少指標與題數，**勿引用為等效測試**。講者公開的[方法檔](https://franciscojavierarceo.dev/presentations/keep-the-harness-own-your-inference/captures/retrieval-benchmark/methodology.json)補了 nDCG@10 與 2,029 題，但對照的是同一批 embedding 的精確搜尋，並寫明沒有和 OpenAI 端點比較。
- 2026-12-24 回查 [API 清單](https://github.com/vllm-project/agentic-api#-api-surface)，Responses 有歷史續接，Messages 支援閘道工具迴圈，後者的有狀態續接仍列為規劃。相同入口能接兩種客戶端，不代表兩邊的續接行為相同。

## 少送歷史、少算歷史與捨棄歷史

[llm-d 整合設計](https://github.com/vllm-project/agentic-api/blob/main/docs/design/agentic-llm-d.md)把 `hydrate` 和 `persist` 分開。前者查出先前回合，把歷史放回上游請求，後者保存這一輪結果。客戶端只送 `previous_response_id` 能少傳資料，能否少算前綴仍看快取是否可重用。這份拆分設計有適用範圍，內建工具、檔案引用與壓縮等工作還要靠完整執行器處理。

多人或多團隊先不要共用一套部署。講者說支援 multi-tenancy（[20:30](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1230s)），但到 2026-12-24，已存的對話仍未依使用者或租戶隔離，[追蹤 issue](https://github.com/vllm-project/agentic-api/issues/107) 還開著（官方 repo，未實測越權）。

[28:07 的壓縮問題](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1687s)可以用同一張工單驗收：壓縮後另起一輪，確認模型仍知道兩條限制、策略來源、已完成的讀檔結果與尚未跑的測試。

- 講者的投影片（[29:32](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1772s)）公布過一次自測：壓縮後 agent 仍說得出工單編號與兩條限制，但續接時沒有改檔或跑測試，不能推論壓縮普遍可靠。
- 自動壓縮預設不會啟動，要自己設門檻（[官方文件](https://github.com/vllm-project/agentic-api/blob/main/docs/guides/responses-compaction.md)）。

另一次錄製示範在 [27:36](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1656s)指出 L1 和 L2 項對調，能從 diff 討論修法，口述未提供測試結果，投影片則顯示修補前測試失敗、修補後三項全過（修補前失敗幾項，圖說一處寫兩項、一處寫三項）。

與 [[AI-Engineer-演講精華-Harness-與委派實戰]] 的多 agent 協調相比，這裡只追一個工具呼叫就已經跨了多個執行端。把這些紀錄拿來判斷能否交付，見 [[AI-Engineer-演講精華-從審查到放權]]。同公司的 [[Philip-Kiely-coding-agent-的推論成本]] 接著談路由、快取與 GPU 最佳化怎麼算成本。
