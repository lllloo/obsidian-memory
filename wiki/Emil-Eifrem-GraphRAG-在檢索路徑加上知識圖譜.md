---
title: Emil Eifrem GraphRAG 在檢索路徑加上知識圖譜
description: Neo4j 執行長定義 GraphRAG 為向量搜尋找起點、沿圖擴充脈絡再排序，列出三項好處，並承認從非結構化資料建圖是最難的一步
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/knDDGYHnnSI-graphrag
published: 2024-08-29
parent: "[[wiki/01.index]]"
tags:
  - rag
  - knowledge-graph
---

# Emil Eifrem GraphRAG 在檢索路徑加上知識圖譜

客服 bot 用向量搜尋找到一篇講 Wi-Fi 黃燈閃爍的支援文章，卻不知道這篇屬於哪個產品、同系列產品有沒有相關文章、作者的文章平常可不可靠。Neo4j 創辦人兼執行長 Emil Eifrem 在 [[AI-Engineer-Eifrem-GraphRAG]] 主張把這些關係存成知識圖譜，放進檢索路徑。他也承認從 PDF 這類非結構化資料建圖很難；後續的 GraphRAG-Bench 論文則顯示，簡單事實查詢用一般 RAG 就夠，圖的優勢在複雜推理與跨段摘要。

這場是 AI Engineer World's Fair 2024 的演講（2024 年 6 月場次，影片 2024-08-29 上架），Neo4j 是該屆贊助商；工具與研究數字都是演講當時的狀態。

## 用搜尋引擎的歷史鋪陳

Eifrem 先講網頁搜尋的三個階段（投影片年份）：

| 階段 | 技術 | 他指出的問題或轉折 |
|---|---|---|
| 1994–2000 全文檢索 | 關鍵字、inverted index、類 BM25 | 一次回傳上千筆，使用者自己翻頁找，他稱為 AltaVista effect（[1:22](https://www.youtube.com/watch?v=knDDGYHnnSI&t=82s)） |
| 2000–2012 PageRank | 用網頁之間的連結結構排序 | 一種圖演算法，Google 把它用到整個 web 的規模 |
| 2012–2024 Knowledge Graph | 除了文字與連結，也存文件裡的概念 | Google 當年的說法是 "Things, not strings"（[2:35](https://www.youtube.com/watch?v=knDDGYHnnSI&t=155s)） |

接著他把 Google I/O 的旅遊規劃示範說成 LLM 加知識圖譜，並稱之為 GraphRAG 時代的開始（[4:37](https://www.youtube.com/watch?v=knDDGYHnnSI&t=277s)）。這是講者的歸類，演講沒有附 Google 的技術說明。

## 定義與基本檢索模式

定義只有一句（[5:06](https://www.youtube.com/watch?v=knDDGYHnnSI&t=306s)）："GraphRAG is RAG where on the retrieval path you use a knowledge graph." 沒有要求只用圖，可以和向量搜尋併用。

以 Wi-Fi 路由器公司的客服為例：每篇支援文章是一個節點，文字存在節點屬性上；文章連到對應產品，產品在產品階層裡，文章也連到撰寫的工程師。使用者問「燈閃黃色、連線會斷」時（[7:26 起](https://www.youtube.com/watch?v=knDDGYHnnSI&t=446s)）：

1. **向量搜尋**找到起始節點。Eifrem 把這一步比作對圖做主鍵查詢。
2. **沿圖走**，取回同系列產品的文章等額外脈絡。
3. **排序（選用）**：擴充後可能有上千到上萬個節點，用圖結構取 top K，可以用 PageRank。
4. 把結果連同問題交給 LLM。

更複雜的圖檢索模式這場沒有講。

## 三項好處與附帶條件

| 好處 | 內容 | 條件或證據 |
|---|---|---|
| 準確度（[8:27](https://www.youtube.com/watch?v=knDDGYHnnSI&t=507s)） | 關係能帶回相似度搜尋找不到的脈絡 | 引用三份外部研究，見下 |
| 開發較容易（[10:15](https://www.youtube.com/watch?v=knDDGYHnnSI&t=615s)） | 沿關係就能取相關資料，資料可以畫出來看 | 前提是知識圖譜已經建好；Eifrem 自己說使用者同時回報「其實很難」 |
| 可解釋與治理（[13:24](https://www.youtube.com/watch?v=knDDGYHnnSI&t=804s)） | 明確的資料結構讓 IT 能追查某個結果為何產生 | 投影片舉病患資料：客服看得到電話、看不到診斷 |

三份研究的數字，講者口述與投影片、閱讀頁並不一致，分開列：

- **data.world**：口述是平均準確度三倍，條件是 "across, I think, forty-three different questions"，並說成知識圖譜結合向量搜尋。投影片寫日常分析類問題從 25.5% 升到 71%。閱讀頁的編輯補充說這份 benchmark 比的是兩種回答問題的方式：對知識圖譜下 SPARQL 查詢的平均執行準確率 54.2%，直接寫 SQL 是 16.7%。依閱讀頁，這份研究比的不是向量搜尋。
- **LinkedIn**：口述是 "seventy-five percent or seventy-seven percent increase"，說的是 accuracy。投影片與閱讀頁寫的是客服工單的檢索排序指標 MRR 相對基準提升 77.6%，另有 BLEU 提升 0.32。
- **Microsoft Research**：除了回答品質，還主張 GraphRAG 能回答 baseline RAG 回答不了的一類問題。Eifrem 沒有說是哪一類。

閱讀頁明寫這些增益不能推論為普遍成立。後續的 [GraphRAG-Bench](https://arxiv.org/html/2506.05690v3) 量到同樣的界線：簡單事實查詢用一般 RAG 就相當或更好，圖的優勢在複雜推理與跨段摘要；代價是 prompt 變長，小說資料集上一般 RAG 平均 879 token，Microsoft GraphRAG 的 local 模式要 38,707（作者稱已獲 ICLR 2026 接受；主要用 GPT-4o-mini，沒有測 Neo4j 產品）。

開發體驗的例子來自一家未具名的金融科技公司，把原本放在向量資料庫的應用搬到 Neo4j。對方回饋的原話是把快取畫出來之後 "I actually already fixed a couple of bugs just thanks to this"（[11:40](https://www.youtube.com/watch?v=knDDGYHnnSI&t=700s)）。Eifrem 用「蘋果和橘子都是水果」解釋原因：圖裡是兩條 IS A 關係，人看得懂；向量是一串數字，他形容對人完全不透明（[12:51](https://www.youtube.com/watch?v=knDDGYHnnSI&t=771s)）。他同時強調兩種表示法是互補的。

## 建圖才是難處

[14:24 起](https://www.youtube.com/watch?v=knDDGYHnnSI&t=864s)，Eifrem 把建圖的來源資料分三種：

| 資料 | 例子 | 他的評估 |
|---|---|---|
| 結構化 | Snowflake、Postgres、MySQL、Oracle | 轉成 property graph 很容易 |
| 非結構化 | PDF、網頁原文 | 理論上就難，工具長期不成熟 |
| 混合 | 結構化紀錄裡有幾個長文字欄位 | 企業正式環境的多數使用情境在這一類 |

示範用的是當時剛推出幾週的 Knowledge Graph Builder（[15:42](https://www.youtube.com/watch?v=knDDGYHnnSI&t=942s)）：丟進 Andrew Ng 電子報 The Batch 的 PDF、OpenAI 的 Wikipedia 頁面、Latent Space 的 Four Wars 那集 YouTube 連結。現場網路不穩，畫面重試幾次才出現。閱讀頁記錄的結果是 78 個節點：三個文件節點各帶一群 chunk，chunk 以 PART\_OF 連回文件、以 NEXT\_CHUNK 連到相鄰 chunk、以 HAS\_ENTITY 連到抽出的概念（例如 Machine Learning），embedding 存在 chunk 節點上。工具內建的聊天機器人因時間不夠沒有示範。這個工具的線上版現已停用，自架的舊版有憑證外洩風險，見「強度與限制」。

lexical graph 與 domain graph 的區別，Eifrem 只提了名字就跳過。

## 強度與限制

- 講者是 Neo4j 執行長，圖資料庫與 Knowledge Graph Builder 都是自家產品，Neo4j 也是場次贊助商。三份研究是他自己說隨手挑的、他喜歡的三篇，不是系統性回顧。
- 準確度數字全部來自他人研究，場景各不相同（SQL 問答、客服工單檢索、敘事型私有資料），適用界線見「三項好處與附帶條件」。
- 金融科技公司的回饋是未具名的單一證詞。示範只顯示抽出了什麼，沒有顯示問答品質；建圖與維護圖的成本沒有討論。
- **可能已過時**：Knowledge Graph Builder 的功能與支援來源、非結構化資料建圖工具的成熟度、被引用研究的後續版本、Google 搜尋的技術描述，都是 2024 年年中的狀態，產品功能以官方文件為準。
- **Knowledge Graph Builder 現況（2026-12-24）**：[線上版](https://llm-graph-builder.neo4jlabs.com/)回 503、顯示 Service is disabled，查不到停用原因或期限，照演講開線上工具會失敗。自架[開源 repo](https://github.com/neo4j-labs/llm-graph-builder)（實驗性專案）要用 2026-12-21 之後的 `main`，不要用更早的 release：舊版收到只帶 `uri`、沒帶密碼的請求時，會拿伺服器自己的 Neo4j 帳密去登入對方指定的主機，憑證可能被套走（[修補 PR](https://github.com/neo4j-labs/llm-graph-builder/pull/1666)，官方一手、未實測）。

**勿引用**：

- data.world 的題數。講者口述時加了 "I think"，閱讀頁沒有採用。**已被取代（2026-12-24）**：[原論文](https://arxiv.org/pdf/2311.07509)寫明就是 43 題，可以引用，出處註論文即可（廠商自測）。
- 「知識圖譜結合向量搜尋，準確度三倍」這個說法。閱讀頁對同一份 benchmark 的描述是 SPARQL 對 SQL，引用請用閱讀頁的兩個百分比並回查原報告。
- LinkedIn 研究的口述數字。講者自己不確定是哪一個，而且把 MRR 說成 accuracy；引用請用 77.6% 並註明是 MRR。
- Google I/O 示範背後是知識圖譜的說法，演講未附來源。

同公司 2026 年的演講 [[Zachary-Blumenfeld-把成功的執行編譯成圖狀-skill]] 把圖用在另一處：存 agent 的決策軌跡與允許路徑，是「圖放在 agent 旁邊」的延伸用法。[[Frank-Coyle-用-ontology-檢查-agent-的工具呼叫]] 把詞彙表與 ontology 排在知識圖譜之前，處理的是圖裡的類別與關係該由誰、怎麼定義；這場只示範了從文件自動抽概念，沒有談這一步。跨場對照見 [[AI-Engineer-演講精華-RAG-與文件處理的演進]]。
