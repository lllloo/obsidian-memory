---
title: Jerry Liu 上線 RAG 先建評估再調切塊與檢索
description: 2023 年的 RAG 上線指南：先分開評檢索與整條管線，再依序試切塊、中繼資料過濾、small-to-big，最後才考慮 agent 與微調
created: 2026-12-22
updated: 2026-12-24
source: https://ai.engineer/talks/TRjq7t2Ms5I-production-ready-rag
published: 2023-11-16
parent: "[[wiki/01.index]]"
tags:
  - rag
  - evaluation
---

# Jerry Liu 上線 RAG 先建評估再調切塊與檢索

對著 PDF 問答的原型幾行程式就能跑，上線後回答品質不穩，該先改哪裡？LlamaIndex 共同創辦人兼執行長 Jerry Liu 在 [[AI-Engineer-Liu-Building-Production-Ready-RAG-Applications]] 給的順序是：先有量測，再從最便宜的調整做起。這場是 AI Engineer Summit 2023 的演講（2023 年 10 月場次，影片 2023-11-16 上架），談的是當時的 RAG 技術棧與模型，以下都是演講時的狀態。

## 基本管線與兩種檢索失敗

當時的標準做法分兩段：ingestion 把文件切塊存進向量資料庫，querying 再分成檢索與合成。Liu 說用 LlamaIndex 大約五行程式就能搭起來（[1:58](https://www.youtube.com/watch?v=TRjq7t2Ms5I&t=118s)）。問題出在回答品質（[3:08](https://www.youtube.com/watch?v=TRjq7t2Ms5I&t=188s)）：

| 失敗 | 意思 | 後果 |
|---|---|---|
| Low precision | 取回的 chunk 不全相關 | 多餘內容、幻覺、lost in the middle |
| Low recall | 回答需要的資訊沒被取回 | 模型手上根本沒有答案 |

另外還有資料過時，以及模型端的幻覺、答非所問、毒性與偏見。可以動手的地方有四處：資料本身、embedding、檢索演算法、合成；Liu 另提一個方向是讓 LLM 在生成之前就參與，把問題拆小、路由到不同資料來源。

## 先定 benchmark

Liu 的原話是 "before you actually try any of these techniques, you need to be pretty task-specific"，而且要有量測方法（[5:19](https://www.youtube.com/watch?v=TRjq7t2Ms5I&t=319s)）。評估分兩種，分開做才知道該修哪一段：

| | 檢索單獨評 | 端到端評 |
|---|---|---|
| 資料集 | 查詢對應到相關文件的 ID | 查詢，加上人工標註、使用者回饋或參考答案 |
| 資料來源 | 人工標註、正式環境的使用者回饋、合成產生 | 同左；Liu 提到可用 GPT-4 合成 |
| 指標 | success rate、hit rate、MRR、NDCG | LLM 評分，分有標籤（正確性）與無標籤（投影片舉 faithfulness、relevance） |

檢索這一段，Liu 說它是存在已久的資訊檢索問題，不是 LLM 特有的問題（[7:13](https://www.youtube.com/watch?v=TRjq7t2Ms5I&t=433s)）。

## 從便宜的開始

[8:16 起](https://www.youtube.com/watch?v=TRjq7t2Ms5I&t=496s)，Liu 把可做的事排成三層，建議不要先做難的：

| 層 | 內容 | 代價 |
|---|---|---|
| Table stakes | 較好的解析（不只等長切塊）、調 chunk size、hybrid search、metadata filter | 低，向量資料庫多半已內建 |
| 進階檢索 | reranking、recursive retrieval、內嵌表格處理、small-to-big | 中 |
| Agent 與微調 | 多文件 agent、微調 embedding 或 LLM | 較難實作，延遲與成本可能較高 |

**Chunk size 與 reranking**（[9:51](https://www.youtube.com/watch?v=TRjq7t2Ms5I&t=591s)）。取回更多 token 不一定更好，reranking 也不保證最後的回答變好，原因是 context 中段的內容容易被模型忽略。Liu 引用自己和 Arize 合辦的 workshop：每個資料集有各自較佳的 chunk size，reranking 有時反而讓錯誤指標上升。演講沒有給這兩項的數字。

**Metadata filtering**（[10:41](https://www.youtube.com/watch?v=TRjq7t2Ms5I&t=641s)）。替 chunk 加上結構化欄位：頁碼、文件標題、相鄰 chunk 的摘要，甚至讓模型產生「這段能回答的問題」。例子是問 SEC 10-Q 文件裡 2021 年的風險因子：純語意搜尋可能取回其他年份的段落（投影片上的 top-4 結果混了 2019、2020、2021）；從問題推出 year 等於 2021 的過濾條件，再和語意搜尋合用，precision 才會上來。

**Small-to-big**（[12:18](https://www.youtube.com/watch?v=TRjq7t2Ms5I&t=738s)）。拿來做 embedding 的單位，和交給模型合成的單位，可以不一樣。做法有兩種：

- 以句子為單位做 embedding，命中後把前後視窗一起交給模型。Liu 說這樣可以把 top-K 設小（K 等於 2）；同一份資料用大 chunk、K 等於 5，相關內容容易埋在中段。投影片的 AMOC 例子中，句子視窗法答出來，大 chunk 法取回了一個相關 chunk，模型卻回答 context 裡沒有答案。
- embedding 指向 parent chunk 的較小片段、摘要或問題，命中後回傳 parent chunk（[13:51](https://www.youtube.com/watch?v=TRjq7t2Ms5I&t=831s)）。投影片的比較表中，metadata reference 的 hit rate 是 0.916168，基本檢索是 0.796407。

## 需要時才上 agent 與微調

有些問題單次 top-K 答不了：要連續推理好幾步、摘要整份文件、或比較多份文件。Liu 當時在探索的架構是 multi-document agent（[15:10](https://www.youtube.com/watch?v=TRjq7t2Ms5I&t=910s)）：每份文件包成一組工具（摘要、針對事實的問答），文件多時先檢索「工具」再讓 agent 去呼叫，因為 agent 能同時拿到的工具有限。

微調有兩個對象（[16:13](https://www.youtube.com/watch?v=TRjq7t2Ms5I&t=973s)）：

- **Embedding**：用 LLM 從 chunk 產生合成查詢當訓練資料。只微調模型上面的 adapter 時不需要 base model 的權重；只調查詢這一側，就不必重建整個文件索引。
- **LLM**：用較大的模型（當時舉 GPT-4）產生合成資料，蒸餾進較弱的模型（當時舉 3.5 Turbo），改善推理、長回答與結構化輸出。Liu 說這是他們正在探索的方向。2026-12-24 查到的現況是這條路在 OpenAI 上已走不通：[自助微調 API 與後台在 2026-12-15 關閉](https://developers.openai.com/api/docs/deprecations.md)，`gpt-3.5-turbo` 與 `gpt-4` 也已在 2026-10-23 停用；既有微調模型只能用到基底模型停用為止（官方文件一手，其他供應商未查）。

## 強度與限制

- 講者是 LlamaIndex 執行長，提到的技巧多數對應自家框架的抽象，結尾導向自家文件。
- hit rate 兩個數字來自自家投影片，沒有交代資料集與樣本數；chunk size 與 reranking 的結論是口頭轉述 workshop 結果；AMOC 是單一例子。
- multi-document agent 與 LLM 蒸餾都是講者自己說的探索中方向，沒有成效數據。
- **可能已過時**：點名的模型與其強弱排序、向量資料庫內建功能、「約五行程式」的 API、agent 能同時使用的工具數量上限、lost in the middle 的嚴重程度，都是 2023 年的狀態。評估先行與分段量測的順序較不受版本影響。
  - 「約五行程式」的 API 還在，但 LlamaIndex 的 OpenAI 整合[預設模型仍是 `gpt-3.5-turbo`](https://github.com/run-llama/llama_index/blob/main/llama-index-integrations/llms/llama-index-llms-openai/llama_index/llms/openai/base.py)，而 OpenAI 已停用它。照最短範例跑，合成回答時應會失敗，要先把 `Settings.llm` 設成仍在服務的模型（2026-12-24 讀原始碼，由兩份一手資料推論、未實跑）。
- 閱讀頁第 05 節把 LLM 微調那段的時間戳標在 4:55，逐字稿實際在 17:33 之後；引用時以逐字稿為準。

隔年同一位講者把這套管線稱為起點，往 agent 延伸，見 [[Jerry-Liu-知識助理從-RAG-走向-agent-服務]]；2026 年那場 [[Jerry-Liu-先快速解析再挑頁做視覺檢查]] 回頭把這一年的 RAG 描述成固定管線，是同一主題的後續版本。[[Jeffrey-Pinner-用-ATLAS-找出搜尋漏掉的答案]] 把搜尋結果的「漏列」和「欄位填錯」分開計分，是分段量測這個思路在 agent 搜尋上的延伸。跨場對照見 [[AI-Engineer-演講精華-RAG-與文件處理的演進]]。
