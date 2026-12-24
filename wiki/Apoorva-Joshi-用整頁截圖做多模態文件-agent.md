---
title: Apoorva Joshi 用整頁截圖做多模態文件 agent
description: MongoDB 工作坊：PDF 每頁截圖做多模態 embedding，向量庫只存向量與圖檔參照，再用工具迴圈與 session 歷史組成文件問答 agent
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/640KMYtxCeI-building-multimodal-ai-agents-from-scratch
published: 2025-06-27
parent: "[[wiki/01.index]]"
tags:
  - rag
  - memory
  - ai-agent
---

# Apoorva Joshi 用整頁截圖做多模態文件 agent

圖表、表格和文字混排的 PDF，切塊之後，圖和說明它的段落常被拆散。MongoDB 的 Apoorva Joshi 在 [[AI-Engineer-Joshi-Building-Multimodal-AI-Agents-From-Scratch]] 的做法是不拆：整頁截圖直接做 embedding。這是 AI Engineer World's Fair 2025（2025 年 6 月初）的工作坊，影片 2025-06 上架；錄影只有前段約 36 分鐘的講解，實作留給現場的 notebook。提到的模型與產品都是當時的版本。

## 先問需不需要 agent

| 做法 | 資訊來源 | 流程 |
|---|---|---|
| Simple prompting | 模型的預訓練知識 | 直接回答 |
| RAG | 外部資料當 context | 先檢索再回答 |
| Agent | 工具、工具結果、過往互動 | 自己選動作，依結果改下一步 |

agent 的代價是成本與延遲較高。Joshi 的提醒是 "only use agents if you need to"（[6:09](https://www.youtube.com/watch?v=640KMYtxCeI&t=369s)）。適合的情況（[6:24](https://www.youtube.com/watch?v=640KMYtxCeI&t=384s)）：步驟難以事先預測、能容忍延遲、能接受每次輸出不同、需要長期個人化。

## 四個元件

- **Perception**：文字、圖片、語音、感測器；一封 email 或 Slack 訊息也能觸發 agent。
- **Planning and reasoning**：無回饋的規劃是模型照最初的理解定計畫、不因工具結果修改，chain-of-thought 屬這一類；有回饋的規劃以 ReAct 為例，推理、行動、觀察交替進行。
- **Tools**：模型選函式、給參數，執行的是應用程式。工具 schema 寫明名稱、用途說明、參數型別。
- **Memory**：short-term 在單一對話內，long-term 跨對話。lab 只做 short-term。

閱讀頁的一句提醒：模型產生的 tool call 是對動作的請求，不能當成動作已經發生的證據。

## 混排文件的三種準備方式

[19:39 起](https://www.youtube.com/watch?v=640KMYtxCeI&t=1179s)：

| 做法 | 文字 | 圖與表 | 留下的問題 |
|---|---|---|---|
| 全部轉成文字 | 切塊後做 embedding | 先寫成摘要，再對摘要做文字 embedding | 切塊邊界掉 context；摘要可能多一次 LLM 呼叫 |
| 抽出元素各自 embedding | 切塊後做 embedding | 直接交給多模態 embedding 模型 | 仍要先偵測並抽取元素，管線複雜 |
| 整頁截圖 | 不拆 | 不拆 | 頁與頁之間仍會斷 |

前兩種要先用 LlamaParse、Unstructured 這類工具抽出元素（[19:54](https://www.youtube.com/watch?v=640KMYtxCeI&t=1194s)）。CLIP 類模型另有 modality gap（[22:24](https://www.youtube.com/watch?v=640KMYtxCeI&t=1344s)）：文字與圖片各走一個網路，同模態但不相關的項目，反而比跨模態而相關的項目靠得更近。Joshi 選的 voyage-multimodal-3 屬 VLM 式 embedding，文字與視覺內容走同一個 encoder。閱讀頁編輯補充：這是該模型的架構，不代表每個 VLM 都消除了模態分離。

## 入庫與查詢

入庫（[24:38](https://www.youtube.com/watch?v=640KMYtxCeI&t=1478s)）：

1. 每一頁轉成一張截圖。
2. 截圖存在本機；正式環境放 S3、Google Cloud Storage 這類 blob storage。
3. 對截圖產生多模態 embedding。
4. embedding 與圖檔參照存進 MongoDB。向量庫不存原圖。

查詢（[32:55](https://www.youtube.com/watch?v=640KMYtxCeI&t=1975s)）：agent 只有一個工具，vector search。多模態 LLM 要求搜尋，應用程式執行後拿回的是截圖參照；應用程式再從 storage 讀出圖，連同原問題與對話歷史送回 LLM。少了讀圖這一步，模型只看得到檔案路徑。使用者自己附圖要求摘要時，模型可以不檢索直接回答。

當時用的 LLM 是 Gemini 2.0 Flash Experimental（[32:01](https://www.youtube.com/watch?v=640KMYtxCeI&t=1921s)）。閱讀頁註明該 endpoint 已關閉，重現時要換成支援圖片輸入與 tool calling 的模型。

Short-term memory（[34:14](https://www.youtube.com/watch?v=640KMYtxCeI&t=2054s)）：每個問題帶 session ID；問模型之前先讀出該 session 的歷史，回答後把問題與回覆寫回同一個 session。歷史會影響要不要呼叫工具，答案可能在前幾輪已經出現過。最少要記問題與回覆，也可以記 tool call、結果與 reasoning trace（[35:08](https://www.youtube.com/watch?v=640KMYtxCeI&t=2108s)）。

## 現場問答留下的邊界

- **為什麼不把整份 PDF 丟給模型**：Joshi 引 lost in the middle，context window 大不代表該灌滿（[27:18](https://www.youtube.com/watch?v=640KMYtxCeI&t=1638s)）。
- **頁也會斷**：存頁碼與文件 metadata，命中後往前後各擴兩頁；截圖也可以重疊（[27:51](https://www.youtube.com/watch?v=640KMYtxCeI&t=1671s)）。她認為一整頁仍比兩段文字的 chunk 好（[26:55](https://www.youtube.com/watch?v=640KMYtxCeI&t=1615s)）。
- **模型不限 Voyage**：VLM 式的 embedding 模型都可以，重點是避開 CLIP 的 modality gap（[28:07](https://www.youtube.com/watch?v=640KMYtxCeI&t=1687s)）。
- **VLM embedding 會不會比 Ada 002 不準**：沒有比較數字，Joshi 只說可以提供 benchmark。
- **和其他模態對不齊的時間序列**：建議當成特徵，另用檢索策略，沒有實作（[31:02](https://www.youtube.com/watch?v=640KMYtxCeI&t=1862s)）。

## 強度與限制

- 講者是 MongoDB 的 developer advocate，lab 用 MongoDB 存向量、用 Voyage 的模型做 embedding。
- 「整頁截圖簡化前處理、檢索更好」沒有工作坊自己的檢索量測。閱讀頁也指出 lost in the middle 支持的是要挑選內容，不證明頁面截圖一定勝過整份輸入。
- 後來的量測沒有一面倒支持截圖。[IRPAPERS](https://arxiv.org/abs/2602.17687)（3,230 頁論文、180 題）用開源模型比較，第一筆就命中的比例是文字 46%、圖像 43%、兩者合用 49%；閉源的 Cohere Embed v4 頁面圖像向量最高（58%），但回答階段文字 RAG 較準（0.82 對 0.71）。這是單篇 preprint、只涵蓋科學論文，不能外推到投影片或掃描件；選做法前先用自己的文件測，並考慮混合檢索。
- 天氣示例是假資料：函式固定回 44F，流程圖用 72°F。
- 錄影不含實作段；程式在 [lab repo](https://github.com/mongodb-developer/multimodal-agents-lab) 的 notebook。repo 已封存，照原樣跑不起來（2026-12-24 依原始碼判斷，未實測），至少要改兩處：寫死的 `gemini-2.0-flash` [已於 2026-06-01 關閉](https://ai.google.dev/gemini-api/docs/deprecations)，官方建議換 `gemini-3.6-flash`；查詢函式用的 `SERVERLESS_URL` 在 notebook 裡已沒有定義，可改用自己的 Voyage key 和註解掉的 `get_embedding`。
- 可能已過時（2025 年的工作坊）：選用的 LLM 與 embedding 模型、lost in the middle 的嚴重程度、點名的解析工具。
- embedding 模型的現況（2026-12-24）：voyage-multimodal-3 仍可呼叫，但[官方已列為舊模型](https://docs.voyageai.com/docs/multimodal-embeddings)，建議改用 voyage-multimodal-3.5。新版仍是文字與視覺共用一個 encoder，官方也仍以 modality gap 說明和 CLIP 的差別。文件沒說兩代向量能否混用，換模型時應整庫重算。

[[Jerry-Liu-先快速解析再挑頁做視覺檢查]] 是 2026 年的另一條路：先用不靠模型的快速解析掃過全部文件，只對需要的頁面呼叫視覺解析。Joshi 這場是每頁都做截圖 embedding，檢索命中才讓多模態 LLM 讀圖；兩者都把昂貴的視覺理解留給被挑中的頁。[[Building-Effective-Agents-Anthropic]] 同樣建議先找最簡單的解、只在需要時加複雜度，並指出 agentic system 常以延遲與成本換表現，和 Joshi「需要才用 agent」一致。

同場次、同公司的另一場把記憶分成多種型態，並談到 MongoDB 收購 Voyage AI，見 [[Richmond-Alake-把-agent-記憶拆成多種型態存進資料庫]]。跨場對照見 [[AI-Engineer-演講精華-記憶與領域知識]]。
