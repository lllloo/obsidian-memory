---
title: Jerry Liu 先快速解析再挑頁做視覺檢查
description: 把 RAG 拆成 agent harness 與文件脈絡層，說明 PDF 為何難解析，主張先全量快掃、再對含表格圖表的頁面用 VLM 細讀
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/RQi7x-navxU-building-document-context-layer-ai-agents
published: 2026-09-23
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - rag
  - context-engineering
---

# Jerry Liu 先快速解析再挑頁做視覺檢查

使用者一次丟一千份 PDF 給 agent，希望一分鐘內能開始問問題。全部交給 VLM 逐頁讀，準確但來不及；只用傳統文字抽取，表格和圖表裡的數值會讀錯。LlamaIndex 共同創辦人兼執行長 Jerry Liu 在 [[AI-Engineer-Liu-Document-Context-Layer-for-AI-Agents]] 給的做法是兩段式：先用不靠模型的快速解析掃過全部文件，agent 讀完粗略內容後，只對需要的頁面呼叫較慢的視覺解析。

## RAG 拆成兩層

2023 年的 RAG 是固定管線：切塊、embedding、存向量庫、取 top-k、交給 LLM 回答。Liu 把 2026 年的 RAG 描述成 agent harness 加上 context layer（[0:40](https://www.youtube.com/watch?v=RQi7x-navxU&t=40s)）。差別在誰決定查詢字串：固定管線拿到什麼查什麼；agent 會自己想關鍵字、看結果、再查一次，檢索的複雜度移進了迴圈。

Liu 認為隨著長 context 與 compaction 進步，討論重點從「怎麼不讓 context window 溢出」移到「接上哪些 MCP server、skill 與任務」（[3:14](https://www.youtube.com/watch?v=RQi7x-navxU&t=194s)）。文件仍是瓶頸：Liu 估計有超過 10 兆頁的人類知識鎖在 PDF、PowerPoint、Word 與 Excel 裡（講者估計，未附來源）。

文件平台分三層（[6:52](https://www.youtube.com/watch?v=RQi7x-navxU&t=412s)）：

| 層 | 做什麼 |
|---|---|
| Parsing | 把檔案轉成準確又省 token 的 Markdown 與 metadata |
| Semantic storage | 讓 agent 管理與操作文件，含抽取與搜尋 |
| Repeatable workflows | 把發票處理、KYC、理賠這類重複工作做成可調成本與準確率的專用流程 |

agent 原生格式、文件版本、編輯與協作，Liu 列為尚未探索的方向，這場沒有講實作。

## PDF 存的是畫圖指令

[8:41 起](https://www.youtube.com/watch?v=RQi7x-navxU&t=521s)：PDF 為顯示與列印而設計。文字可能是一個個帶座標的字形，表格是幾條線段加上擺在格子位置的文字，多欄版面的內容串流順序也可能和閱讀順序不同。認出字元只是一部分工作，把字元排回正確的關係才讓結果可用。Word 的 OOXML 有結構標籤，但大半標記和理解內容無關，要挑出有用的格式與 metadata，還要算繪頁面才看得到版面。

三種解法（[10:55](https://www.youtube.com/watch?v=RQi7x-navxU&t=655s)）：

| 做法 | 怎麼做 | Liu 指出的問題 |
|---|---|---|
| Pipeline | 用規則與檔案資訊分群，辨識表格與段落 | 版面複雜時會漏 |
| Vision | VLM 一次把頁面讀成文字 | 純文字頁也會幻覺、推論很貴、缺語意與 grounding |
| Hybrid | 內文走抽取，表格與圖表交給 VLM，再驗證成附 bounding box 的結構化輸出 | Liu 主張這在成本與準確率的 Pareto frontier 上 |

LlamaParse 是混合路線的商業服務：針對 PDF、Word、PowerPoint 最佳化的引擎，一個在便宜專用模型與 frontier 模型間自動路由的 agentic harness，加上針對表格、圖表等元素微調的小型文件 VLM。Liu 另主張專用文件流程在成本與準確率上會一直贏過直接用 frontier 模型（[12:15](https://www.youtube.com/watch?v=RQi7x-navxU&t=735s)）；閱讀頁註明這是講者的判斷，錄影沒有證明跨文件類型都成立。

## ParseBench 與三種工作負載

ParseBench 是 LlamaIndex 自建的企業文件 benchmark（[13:45](https://www.youtube.com/watch?v=RQi7x-navxU&t=825s)）：2,000 頁人工驗證的頁面，評表格、圖表、內容忠實度與語意格式（投影片寫五個面向，另含 visual grounding），重點放在 agent 能否理解，不只看語法正確。Liu 口述評了「大概 50 個」frontier 模型、開放權重模型與專用 OCR 方案。投影片的分數對成本散布圖中，標為 LP Agentic 的點（應指 LlamaParse 的 agentic 模式）分數最高、每頁略高於一美分，圖上沒有任何方案接近 100%。Liu 的結論是文件理解還沒解決。

比較現在的解析器應改看 [ParseBench 2](https://github.com/run-llama/ParseBench)：新增表單，改錯數字或否定詞這類嚴重錯誤會壓低整頁分數。2026-12-24 的榜首是 LlamaParse Agentic Plus（92.49），官方註明兩版分數不能互比，所以不能解讀成文件理解已進步到九成（廠商自建自評，未找到獨立重跑）。

延遲是第三個目標（[15:08](https://www.youtube.com/watch?v=RQi7x-navxU&t=908s)）：

| 負載 | 例子 | 取捨 |
|---|---|---|
| 高準確 | 金融、保險的抽取，要求 99% 到接近 100% | 願意每頁多付錢換更深的推理；這是需求，不是已達成的成績 |
| 低成本 | 每天索引 SharePoint 上百萬份以上持續更新的文件 | 容許小錯，agent 之後可以回原文附引用查證 |
| 低延遲 | 即時上傳一千份文件、一分鐘內要能處理 | VLM 路線很難做到，Liu 說自家服務也一樣 |

## 兩段式與抽取

LiteParse 是低延遲那一格的工具（[17:07](https://www.youtube.com/watch?v=RQi7x-navxU&t=1027s)）：免費、開源、Rust 寫的解析器，不用 VLM，輸出 Markdown，可以裝成 skill。投影片的比較表：LiteParse v2 在 1 頁與 457 頁的 PDF 最快（後者 0.777 秒），24 頁與 60 頁是 PyMuPDF 較快；計時前先跑五次暖機、OCR 關閉；整體準確率 LiteParse 在表中最高，為 39.2%。agent 先拿它掃完全部文件，遇到要讀準表格或圖表數值的頁面，再把 VLM 解析當工具呼叫。閱讀頁提醒這是建議的運作方式，現場沒有實測一千份 PDF 的處理時間。

抽取（[18:56](https://www.youtube.com/watch?v=RQi7x-navxU&t=1136s)）把文件變成下游系統收得下的結構化輸出。demo 用 JPMorgan Chase 的 10-Q：游標指到抽出的一行，原文件對應位置亮起；表格保留季度對應。每個抽取值附回到原文的引用，另有信心分數，用來在寫入系統前標出不確定的值。閱讀頁指出錄影沒有給信心門檻或校準方法。

搜尋方面，投影片舉了只靠 grep 的反例：在 10,000 份文件裡找第 12 條終止條件，命中 847 筆，截斷會漏掉真正相關的條款，全部交給模型又耗盡 token 預算。Liu 的文件搜尋工具組是 BM25、grep、向量搜尋、讀取與捲動，讓 agent 邊讀邊決定下一次查什麼。

## 強度與限制

講者是 LlamaIndex 執行長，LlamaParse 是商業產品，ParseBench 是自家 benchmark，最高分的也是自家方案；公司簡介投影片的「每月 3,000 萬次以上下載、處理超過 10 億頁」是自報數字。LiteParse 的速度表來自自家投影片，39.2% 是該表內的最高值，絕對值不高，投影片說明沒有交代評分方式。兩段式流程是提案，沒有準確率或端到端延遲的量測。Liu 因超時跳過「What's Next」一節。工具名稱在投影片上是 LiteParse，閱讀頁與逐字稿記成 LightParse／Light Parse，本頁依投影片。

**勿引用**：

- LiteParse 授權的口述說法。Liu 說「I think it's like MIT or Apache license」，自己不確定；[repo](https://github.com/run-llama/liteparse) 標示為 Apache-2.0。選用的 OCRia-nano 模型另有[授權](https://huggingface.co/llamaindex/OCRia-nano)：年營收或總募資達 200 萬美元的組織商用，或用在與 LlamaParse 競爭的產品，都要買商業授權。
- 「最快的開源解析器」「不用 VLM 的解析器中最準」。這是講者口頭的最高級說法，閱讀頁註明錄影沒有量化比較；投影片的表也顯示 24 頁與 60 頁是 PyMuPDF 較快。「最準」在自家的 [ParseBench 第一版榜單](https://github.com/run-llama/ParseBench/blob/main/leaderboard.csv)上也有反例：同樣在本機執行的 PyMuPDF4LLM 總分 50.31，LiteParse（不開 OCR）36.9。前者用到機器學習版面分析模型（不是 VLM），且採 AGPL 或商業雙授權，選用前要一併考慮（2026-12-24 讀取，LiteParse 該列標為未驗證）。

[[Jeffrey-Pinner-用-ATLAS-找出搜尋漏掉的答案]] 把搜尋錯誤分成「漏了誰」和「哪一格填錯」；Liu 的引用與信心分數處理的是後者，grep 截斷那個例子屬於前者，兩種錯要分開追。[[George-Fraser-讓資料團隊為-AI-提供脈絡]] 處理的是倉儲裡結構化資料的脈絡，Liu 補的是文件這一側，兩人都把「agent 自己決定怎麼查」當前提。跨場對照見 [[AI-Engineer-演講精華-領域規則與文件脈絡]]，同批另一場文件模型見 [[Krishna-Prasad-Srinivasan-從零訓練印度語文件-OCR-模型]]。

Liu 在 2023、2024、2025 年的三場分別見 [[Jerry-Liu-上線-RAG-先建評估再調切塊與檢索]]、[[Jerry-Liu-知識助理從-RAG-走向-agent-服務]]、[[Jerry-Liu-文件-agent-要有工具箱與工作流]]，按年對照見 [[AI-Engineer-演講精華-RAG-與文件處理的演進]]。
