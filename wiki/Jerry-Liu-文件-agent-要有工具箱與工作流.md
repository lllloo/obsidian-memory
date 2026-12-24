---
title: Jerry Liu 文件 agent 要有工具箱與工作流
description: 2025 年的文件自動化架構：檢索只是文件工具箱的一項，另需檔案查找、結構化查詢與試算表正規化，再分助理與自動化兩種介面編排
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/jVGCulhBRZI-building-ai-agents-that-actually-automate
published: 2025-06-24
parent: "[[wiki/01.index]]"
tags:
  - rag
  - ai-agent
  - automation
---

# Jerry Liu 文件 agent 要有工具箱與工作流

要從幾萬份零件規格書裡算出符合某個條件的零件有幾個（自擬例子），語意搜尋找得到相關文件，算不出總數。LlamaIndex 共同創辦人兼執行長 Jerry Liu 在 [[AI-Engineer-Liu-AI-Agents-That-Automate-Knowledge-Work]] 開場就問：知識工作自動化只是做 RAG chatbot 嗎？他的回答是還需要兩樣東西：一組能操作文件的工具，以及把分析、人工審核與後續動作串起來的流程。這場是 AI Engineer World's Fair 2025 的演講（2025 年 6 月場次，影片 2025-06-24 上架），同時發表了試算表 agent 的早期預覽；模型名稱與產品狀態都是演講當時的。

## 兩種 agent，兩個元件

Liu 把做知識工作的 agent 分成兩類（[1:50](https://www.youtube.com/watch?v=jVGCulhBRZI&t=110s)）：assistive agent 透過聊天介面幫人更快拿到資訊；automation agent 在背景處理例行工作，人介入較少。兩類都需要好的工具與合適的 agent 架構（[2:20](https://www.youtube.com/watch?v=jVGCulhBRZI&t=140s)）。工具負責接上外部脈絡與動作，Liu 把這歸在當時大家談的 MCP 與 A2A 之下；架構負責把業務邏輯寫進流程。

## 文件工具箱

Liu 對 RAG 的定位是 "RAG is just like retrieval and then one-shot synthesis"（[3:57](https://www.youtube.com/watch?v=jVGCulhBRZI&t=237s)）。agent 對文件能做的事還包括按檔案找、操作檔案等。要提供這些工具，前面得先有一層前處理：

1. **連接與同步**：從 SharePoint、Google Drive、S3、Confluence 把資料同步過來，權限與 metadata 也要一起同步。
2. **解析與抽取**：讀懂文件的結構，含表格與圖表。
3. **依用途建索引**：可以是向量索引、SQL 表、圖資料庫，看 agent 要做什麼操作。

這組對外介面他稱為 Document MCP server（[5:14](https://www.youtube.com/watch?v=jVGCulhBRZI&t=314s)）：

| 操作 | 提供什麼 |
|---|---|
| Semantic search | 用模糊比對找相關內容 |
| File lookup | 找到特定檔案與它的 metadata |
| File manipulation | 對檔案本身做操作 |
| Structured querying | 對抽取後的資料做彙總查詢 |

### 複雜文件的解析

PDF 這類文件是給人看的：內嵌表格、圖表、圖片、不規則版面、頁首頁尾。Liu 說文件沒處理對，後面的 LLM 再好也會失敗（[5:56](https://www.youtube.com/watch?v=jVGCulhBRZI&t=356s)）。

把 PDF 截圖丟給 ChatGPT 或 Claude 是當時的基準做法，Liu 的評語是準確度不算好，但可以當起點（[6:56](https://www.youtube.com/watch?v=jVGCulhBRZI&t=416s)）。LlamaIndex 的做法是把 LLM、視覺模型與傳統解析技術交錯使用，再多花一些推論時的 token 做 agentic 的驗證與推理。雲端解析服務當時搭配的模型有 Claude Sonnet 3.5、Claude Sonnet 4、Gemini 2.5 Pro 與 GPT-4.1（[7:23](https://www.youtube.com/watch?v=jVGCulhBRZI&t=443s)）。投影片的長條圖裡，14 個標示出來的 LlamaParse 設定排在 Mistral OCR 與其他解析器之上，另有一些 LlamaParse 設定排名較後，所以結果取決於選哪個模式；閱讀頁指出這段沒有給 benchmark 的做法與數值。

### 試算表不一定是表格

[8:15 起](https://www.youtube.com/watch?v=jVGCulhBRZI&t=495s)發表的 Excel agent 處理的是損益表這類工作表：靠視覺分組與空行空欄排版，列與欄都有缺口，不是規則的二維表。Liu 說 RAG 與 text-to-CSV 在這種資料上都行不通。

Excel agent 做兩件事：把未正規化的工作表轉成正規的二維格式；對原始與正規化後的版本都能問答。Liu 報告的準確率（[9:47](https://www.youtube.com/watch?v=jVGCulhBRZI&t=587s)）：

| 做法 | 準確率 |
|---|---|
| LLM 加 code interpreter（Liu 認為這才是合理的基準） | 約 70–75% |
| LlamaIndex Excel agent | 95% |
| 人手動轉換 | 90% |

評測用的是一份未公開的合成 Excel 資料集。閱讀頁指出沒有樣本數、評分定義，也沒有把正規化與問答的準確率分開。

運作方式（[10:17](https://www.youtube.com/watch?v=jVGCulhBRZI&t=617s)）：先理解工作表的結構，Liu 的說法是用了一點強化學習、動態適應文件的格式，學出一份 semantic map；再把這份 map 轉成一組專用工具交給 agent。閱讀頁註明他沒有給訓練方法。Liu 自己補了一句：讓 agent 從零寫程式是另一條路，模型變強後那條基準線會上升，專用工具是在這之前先幫它一把。

## 兩種介面與核准邊界

agent 的編排從明確定義控制流程，到給一組工具就放手跑（ReAct、function calling、CodeAct、deep research）都有（[11:20 起](https://www.youtube.com/watch?v=jVGCulhBRZI&t=680s)）。Liu 觀察到兩類介面各自落在不同位置：

| | Assistant | Automation |
|---|---|---|
| 輸入 | 自然語言或檔案，聊天介面 | 一批文件；背景執行或由人觸發 |
| 架構 | 較不受約束，通常是對工具跑 ReAct 迴圈 | 較受約束，流程明確 |
| 人的參與 | 高，人一路引導與修正 | 每一步較少，最後批次審核 |
| 輸出 | 資訊或一份知識產出 | 結構化結果、決策；核准後才送往下游系統 |
| 例子 | 財務盡職調查、客服、企業搜尋 | 財務資料正規化、規格書抽取、發票對帳、合約審閱 |

自動化要約束得多的理由，Liu 說得很直接：要它從頭跑到尾，就不能讓它脫軌（[13:05](https://www.youtube.com/watch?v=jVGCulhBRZI&t=785s)）。每一步少了人，結尾的批次審核與核准就成了「準備好的結果」和「真的寫進下游系統」之間的界線。

兩種介面可以疊成前後台（[14:01](https://www.youtube.com/watch?v=jVGCulhBRZI&t=841s)）：automation agent 在背景把文件抽取、轉換成結構化資料，並提供工具；assistant agent 在前台用這些工具回答人。Liu 提醒不是每個工具背後都需要 agent。

## 三個客戶案例

- **Carlyle 的槓桿收購 agent**（[15:13](https://www.youtube.com/watch?v=jVGCulhBRZI&t=913s)）：背景流程吃進公開與非公開的財務資料（Excel、PDF、PowerPoint），經客製抽取與人工審核變成結構化資料；分析師再用 copilot 查詢與產生報告。
- **CEMEX 的企業搜尋**：對不同資料來源各建 collection，上面放任務專屬的 agentic RAG chatbot，把問題拆成多次查詢再回答。投影片寫 CEMEX 回報新資料管線的建置時間從數週縮到數分鐘。逐字稿把公司名記成 Semux，本頁依投影片。
- **電子公司的規格書匯入**（[16:42](https://www.youtube.com/watch?v=jVGCulhBRZI&t=1002s)）：未具名的全球電子公司，投影片列出 100K+ 個零件、30K+ 份規格書、300+ 家供應商。流程把解析、屬性抽取、比對公司規則寫成固定步驟，審核後的資料進 SQL，供設計 copilot 使用。

## 強度與限制

- 講者是 LlamaIndex 執行長，這場同時是產品發表；結尾投影片的「處理 200M+ 頁、Fortune 500 中 300+ 家使用」是自報數字。
- Excel 的三個準確率來自未公開的合成資料集。解析排名來自自家圖表。兩者都沒有可重現的方法說明。
- 三個案例由供應商轉述，沒有客戶端的成效量測。
- 強化學習那段只有一兩句，無法判斷實際機制。
- **可能已過時**：點名的模型版本、截圖丟給通用模型的準確度評語、Excel agent 的預覽狀態、MCP 與 A2A 的定位，都是 2025 年年中的狀態。閱讀頁的「Updates since the talk」列了 Liu 同年 7 月談混合式文件解析的後續文章，產品功能以官方文件為準。
  - 試算表：LlamaIndex 後來推出的試算表 API LlamaSheets [已退場](https://developers.llamaindex.ai/llamaparse/deprecated/sheets/index.md)，2026-08-28 起的 SDK 都不含它，只剩 REST 端點供既有整合使用、不再支援；官方沒有說明它與演講中 Excel agent 的關係。現行做法是用 [LlamaParse 的 Parse](https://developers.llamaindex.ai/llamaparse/parse/features/spreadsheets/) 把工作表轉成 markdown 表格，演講的 95% 不能套用到這個功能（2026-12-24 查，官方文件一手）。
  - 通用模型：在 LlamaIndex 自家的 [ParseBench 2](https://github.com/run-llama/ParseBench) 上，Claude Opus 5.5 總分 87.81、每頁 6.49 美分，LlamaParse Agentic 是 90.29、每頁 1.00 美分。兩者總分接近，主要差在成本與圖表（74.24 對 83.60）（2026-12-24 讀取，廠商自評）。

**勿引用**：

- 自家解析模式「勝過所有既有的解析 benchmark 與工具」。這是口頭的最高級說法，閱讀頁註明沒有 benchmark 做法與數值。
- 「企業資料有 90% 在文件裡」。講者估計，未附來源。
- 規格書流程「把技術寫作人員數週的工作自動化」。Liu 的原話帶著「如果真能端到端跑完」的條件，閱讀頁註明沒有量測到的加速。

這場接在 [[Jerry-Liu-知識助理從-RAG-走向-agent-服務]] 之後：前一年的第三步是多 agent 微服務，這一年換成「背景自動化供應前台助理」的兩層。2026 年的 [[Jerry-Liu-先快速解析再挑頁做視覺檢查]] 是同一主題的下一版，改用解析、語意儲存、可重複工作流三層來講文件平台，並把延遲列為準確與成本之外的第三個目標。結構化查詢那一格和 [[George-Fraser-讓資料團隊為-AI-提供脈絡]] 方向一致：要算彙總，就得先把資料整理成能查詢的形式；Fraser 談的是倉儲裡的紀錄，Liu 談的是從文件抽出來的欄位。跨場對照見 [[AI-Engineer-演講精華-RAG-與文件處理的演進]]。
