---
title: Jerry Liu 知識助理從 RAG 走向 agent 服務
description: 2024 年的三步路線：先把文件解析做好，再加上會規劃與用工具的單一 agent，最後把多個專精 agent 部署成以訊息佇列溝通的服務
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/zeAyuLc_f3Q-future-of-knowledge-assistants
published: 2024-07-14
parent: "[[wiki/01.index]]"
tags:
  - rag
  - ai-agent
  - agent-framework
---

# Jerry Liu 知識助理從 RAG 走向 agent 服務

花十分鐘搭好的 RAG 能回答「這份文件第三節說什麼」，遇到「比較這兩份財報」或「幫我研究這個題目寫成報告」就不行了。LlamaIndex 共同創辦人兼執行長 Jerry Liu 在 [[AI-Engineer-Liu-The-Future-of-Knowledge-Assistants]] 把目標改稱 knowledge assistant：輸入可以是簡單問題、複雜問題或模糊的研究任務，輸出可以是短答、研究報告或結構化資料。這場是 AI Engineer World's Fair 2024 的演講（2024 年 6 月 26 日，影片 2024-07-14 上架），同場發布了 Llama Agents 的 alpha 預覽，以下都是演講當時的狀態。

## 基本 RAG 的四個缺口

Liu 提到自己前一年就說過 RAG 只是個 hack（[1:41](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=101s)）。只用基本管線（基本解析、句子切分、top-K 檢索、單次 prompt）會遇到（[1:51](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=111s)）：

- 資料處理太陽春，不適合上線
- 不理解較複雜或較廣的查詢，沒有規劃
- 不能和其他服務互動
- 沒有狀態，不記得對話

他的評語是 "It's really just a glorified search system"，底下的檢索方法已經存在幾十年（[2:29](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=149s)）。

## 三步路線

| 步驟 | 補什麼 | 這場的具體內容 |
|---|---|---|
| 進階資料與檢索（[3:37](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=217s)） | 資料品質 | 解析、切塊、索引；保留表格結構的解析器 |
| 進階單一 agent 流程（[6:04](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=364s)） | 查詢理解、工具、記憶 | Agentic RAG；function calling 或 ReAct 迴圈 |
| 多 agent 任務求解（[9:42](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=582s)） | 單一 agent 管不了的範圍 | 專精 agent 組合；Llama Agents |

Liu 說就算不在乎 agent，第一步也是上線必備。

### 第一步：解析決定後面全部

資料處理層的三個元件是 parsing、chunking、indexing。Liu 把重點放在解析（[4:18](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=258s)）：財報裡的表格丟進 PyPDF，數字和文字會混成一串，模型讀了就產生幻覺。投影片的例子是 AXA 的財務表，連排名 16 這個數字都被拆到兩行。

第二個例子是 Caltrain 週末時刻表（[5:01](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=301s)）。用自家的 LlamaParse 解析後，站名的列與車次的欄仍然對齊，模型能答出指定車次的時間；PyPDF 版本則一堆幻覺。Liu 的結論是：還沒動到進階索引或檢索，光把解析做好就能減少幻覺。解析之後可以接階層式索引，投影片的畫法是摘要指向表格、句子指向較大的 chunk、圖說指向圖片。

### 第二步：檢索變成 agent 的一個工具

Liu 把 agent 的組成排成一條光譜（[6:42](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=402s)）。一端是可以單獨加在 RAG 上的元件：路由、對話記憶、一次性查詢規劃、工具呼叫，成本與延遲較低。另一端是用 ReAct 或動態規劃的完整 agent，成本與延遲較高。

Agentic RAG 的意思是 LLM 不只在最後合成答案，也參與查詢的理解與處理：決定查哪些資料服務、以什麼順序（循序或 DAG）、要不要再查。所有資料來源，包括結構化資料庫，都當成工具。Liu 當時觀察到最穩定的推理迴圈是對 function calling 或 ReAct 包一層 while 迴圈（[8:06](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=486s)）；DAG 式與樹狀規劃是他提到的較新論文方向。

做到這一步能處理跨文件比較、記住使用者先前在找什麼、同時查結構化與非結構化資料。

### 第三步：多個專精 agent

單一 agent 的極限（[8:54](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=534s)）：給一個 agent 一千個工具，以當時的模型能力它會掙扎並且通常失敗。Liu 列出多 agent 的三個潛在好處：

- **專精**：每個 agent 只負責一組聚焦的任務，比較可靠
- **平行**：同一種 agent 開多份同時跑
- **成本與延遲**：每個 agent 只管 5 到 10 個工具，就可能改用較弱、較快的模型

要上線還有兩個問題：agent 之間要放任互動還是加上明確約束；以及當時多數 agent 只是 Jupyter notebook 裡的函式，缺少服務架構（[11:00](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=660s)）。

## Llama Agents：把 agent 當微服務

[11:19 起](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=679s)發布的 Llama Agents 針對第二個問題，Liu 當場說明它是 alpha：

- 每個 agent 是一個獨立服務，可以用 LlamaIndex 或其他框架寫，封裝自己的邏輯，能被不同任務重用
- 服務之間透過 message queue 溝通
- control plane 負責編排，設計參考了 Kubernetes 這類資源分配系統（[13:00](https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=780s)）
- 編排可以是 explicit（開發者定義服務之間的流程）或 implicit（LLM orchestrator 依當下狀態決定委派給誰）

示範故意選了一條很簡單的 RAG 管線：一個查詢改寫服務，加一個做檢索的 agent。投影片上問的是 Uber 2021 年的營收成長，監看介面顯示的回答是淨營收從 2020 年的 $11.1 billion 升到 2021 年的 $17.5 billion，年增約 57%。另一張備用投影片把「人」也註冊成一個服務，和兩個 agent 並列在同一個介面等待回答。Liu 說這段邏輯本身很簡單，重點是連簡單的流程也能拆成可部署、可同時處理多個請求的服務。

## 強度與限制

- 講者是 LlamaIndex 執行長，LlamaParse、LlamaCloud、Llama Agents 都是自家產品；結尾是 LlamaCloud 的候補名單。
- PyPDF 對 LlamaParse 的比較是兩個挑選過的例子，沒有幻覺率或樣本數。
- 多 agent 的三個好處，講者自己用的是「潛在」的措辭，閱讀頁也註明不是保證的結果。示範沒有比較單一 agent 與多 agent 的成效。
- Llama Agents 在演講時是 alpha。Liu 說通訊協定該長什麼樣、怎麼和社群其他框架整合，都還在徵求回饋。
- **可能已過時**：一千個工具會失敗的判斷（講者自己加了「以目前模型能力」的條件）、最穩定的推理迴圈是哪一種、agent 多半寫在 notebook 的現況、Llama Agents 的架構與名稱、LlamaCloud 的開放狀態，都是 2024 年年中的狀態，產品以官方文件為準。2026-12-24 查到的現況（皆為官方一手、未實測）：
  - **Llama Agents 同名不同物**：演講發布的版本後來[改名 `llama_deploy`](https://pypi.org/project/llama-deploy/0.1.2/)，[已棄用並封存](https://github.com/run-llama/llama_deploy)。現在的 [LlamaAgents](https://github.com/run-llama/llama-agents) 以事件驅動的工作流函式庫為核心，用 `pip install llama-index-workflows` 安裝；PyPI 上的 `llama-agents` 仍是 2024 年的舊架構。
  - **LlamaCloud 已改名 [LlamaParse](https://developers.llamaindex.ai/python/framework/llama_cloud/index.md)**，開放註冊，不再只指解析器；`llama-parse` 與 `llama-cloud-services` 套件已棄用，改用 `llama-cloud` 2.x。
  - **工具過多仍會失準，但不必因此拆 agent**：[Anthropic 文件](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool.md)寫可用工具超過 30 到 50 個後 Claude 選對的能力會下降，改用 tool search 按需載入，數千個工具仍能維持準確度（單一供應商自述，未附數據）。

**勿引用**：

- LlamaParse「數萬名使用者、處理了數千萬頁」。這是講者口述的自報數字，閱讀頁沒有採用。
- 發布時附的教學數量。講者先說 dozens 又改口 a dozen，投影片摘要寫一打。

這場接在 [[Jerry-Liu-上線-RAG-先建評估再調切塊與檢索]] 之後：前一年 agent 還列在「需要時才用」的最後一層，這一年變成路線的後兩步。隔年的 [[Jerry-Liu-文件-agent-要有工具箱與工作流]] 不再談多 agent 微服務，改談文件工具箱與兩種介面；2026 年的 [[Jerry-Liu-先快速解析再挑頁做視覺檢查]] 把「解析先做好」這一步擴成整場的主題。工具太多的問題，[[Sarah-Simionescu-讓-agent-找得到工具並跨-app-帶資料]] 給的是另一種解法：不拆 agent，改成先搜尋再載入相關工具。跨場對照見 [[AI-Engineer-演講精華-RAG-與文件處理的演進]]。
