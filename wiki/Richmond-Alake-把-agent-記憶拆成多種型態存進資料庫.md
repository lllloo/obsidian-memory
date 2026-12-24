---
title: Richmond Alake 把 agent 記憶拆成多種型態存進資料庫
description: MongoDB 講者把 agent 記憶分成 persona、toolbox、對話、workflow 等型態，強調檢索與遺忘，並區分記憶提供者與記憶管理
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/W2HVdB4Jbjs-architecting-agent-memory-principles-patterns-best
published: 2025-06-27
parent: "[[wiki/01.index]]"
tags:
  - memory
  - ai-agent
---

# Richmond Alake 把 agent 記憶拆成多種型態存進資料庫

把對話紀錄存起來，agent 就算有記憶了嗎？MongoDB 的 developer advocate Richmond Alake 在 [[AI-Engineer-Alake-Architecting-Agent-Memory]] 說不夠：存下來的資訊要在下一步執行前被取回、放進 context，才算記憶。這是 AI Engineer World's Fair 2025（2025 年 6 月初）約 17 分鐘的演講，影片 2025-06 上架。以下的產品、模型與數字，除另標 2026-12-24 者外，都是演講當時的狀態。

## 記憶的定義與生命週期

- agent 累積資訊、把資料變成記憶、用它影響下一個執行步驟（[6:08](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=368s)）。目標是讓 agent "believable, capable, and reliable"。
- 記憶管理是有系統地整理要放進 context window 的資訊。context window 再大，"that's not for you to stuff all your data in"（[6:37](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=397s)）。
- 投影片列六個環節：generation、storage、retrieval、integration、update、deletion。Alake 把 deletion 劃掉（[6:58](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=418s)），主張改做 forgetting 機制，讓記憶淡出而不刪除。閱讀頁編輯補充：這是設計方向，沒有給演算法；人類記憶的類比也不免除應用程式在必要時刪除資料的需求。
- 六個環節裡他最看重 retrieval（[7:28](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=448s)）。RAG 不只有向量搜尋；把檢索做成工具交給 agent 決定何時查，就是 agentic RAG（[8:04](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=484s)）。

Alake 拿人類記憶當動機：除了短期與長期，還有 semantic、episodic、procedural。他問現場誰會後空翻，說明記得一項技能和記得一件事實是兩回事（[5:19](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=319s)）。閱讀頁稱這是有用的類比，不是智慧的完整定義。

## 記憶的型態

每一種型態在 MongoDB 裡是一類文件，示例來自 Alake 的開源專案 [Memorizz](https://github.com/RichmondAlake/memorizz)：

| 型態 | 存什麼 | 怎麼用 |
|---|---|---|
| Persona | 名字、角色、目標、背景，加 embedding | 跨 session 維持一致的身分（[9:34](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=574s)） |
| Toolbox | 工具的 JSON schema、embedding、示例查詢 | 呼叫 LLM 前先搜尋，只載入相關工具的定義（[10:29](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=629s)） |
| Conversation | 每則訊息的 role、時間戳、conversation ID | 跨輪次接續；另加 recall recency 等欄位當遺忘訊號，仍在實驗（[11:33](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=693s)） |
| Workflow | 每一步的工具呼叫、結果與成敗 | 第三步失敗的紀錄在下次執行時取回，讓 LLM 改走別條路（[12:12](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=732s)） |
| Entity | 互動對象（人、其他 agent、軟體、API）的事實 | 只點名，沒有實作示範 |
| Agent registry | agent 的 persona、工具、指示與設定 | 示例文件記了 Monday persona、天氣與股價工具、步數上限 20 |
| Working memory | LLM 的 context window | 投影片標 8K–128K token，每次補全都要挑內容 |

Toolbox 的理由：Alake 轉述 OpenAI 的建議是 context 裡只放 10 到 21 個工具的 schema。閱讀頁編輯補充：把這當成講者的歷史說法，不是 API 上限；閱讀頁撰寫時 OpenAI 的 function-calling 指南建議一開始提供少於 20 個函式，並自行評估工具數量。「先搜尋、只載入相關工具」現在是 OpenAI API 的內建功能 `tool_search`，不一定要自建 toolbox，但只有 gpt-5.4 及之後的模型支援（2026-12-24，[官方指南](https://developers.openai.com/api/docs/guides/function-calling)，未實測）。

Workflow memory 的邊界，閱讀頁寫得比講者清楚：適應靠的是取回的 context，沒有更新模型權重；保留失敗紀錄能影響下一次嘗試，不保證下一次成功。

## 記憶提供者與記憶管理

[13:18](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=798s) 起 Alake 把兩層分開：

| 層 | 負責 | Alake 舉的例子 |
|---|---|---|
| Memory provider | 存紀錄、提供檢索能力 | MongoDB |
| Memory management | 決定保留、取回、整合什麼 | MemGPT、Mem0、Zep |

理由是 "there is not one way to solve memory"（[13:33](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=813s)）：每個應用的記憶政策不同，需要能自訂的底層。Memorizz 收了上表各型態的設計模式，他自述 "very experimental and educational"。

想自架時別照舊名找 repo（2026-12-24，依各 repo 的 README）：MemGPT 已改名 [Letta](https://github.com/letta-ai/letta)，現行原始碼移到 `letta-ai/letta-code`；[`getzep/zep`](https://github.com/getzep/zep) 只剩範例與整合，開源的是底層框架 Graphiti。

當時的產品預告：MongoDB 在 2025 年初收購 Voyage AI，Alake 說幾個月內會把 embedding 模型與 reranker 併進 Atlas，開發者不必再自己寫 chunking 策略（[14:41](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=881s)）。閱讀頁註明這是錄影時的預告，不是部署示範。

2026-12-24 的現況：Atlas 已能在寫入與查詢時自動用 Voyage 模型產生向量，也有原生重排序，但長文件仍要自己切塊。欄位超過模型的 context window（32,000 token）會被[自動截斷](https://www.mongodb.com/docs/vector-search/crud-embeddings/automated-embedding/models/)，後段不會進向量，文件也沒有提到自動切塊（官方文件，未實測）。

結尾（[15:37](https://www.youtube.com/watch?v=W2HVdB4Jbjs&t=937s)）用 Hubel 與 Wiesel 的視覺皮質研究啟發卷積神經網路為例，主張研究記憶的人和做 agent 的人該合作；他提到自己與 Tengyu Ma、幾位神經科學家及 MemGPT 作者 Charles Packer 的一次聚會。

## 強度與限制

- 講者是 MongoDB 員工，全場例子用 MongoDB 與自己的 Memorizz；「memory provider」這個分層把 MongoDB 放在底座的位置。閱讀頁提醒 MongoDB 是他提議的供應者，不是做 RAG 的前提。他在 2026 年[加入 Oracle](https://ai.engineer/speakers/richmond-alake)，改以 Oracle Database 談 agent 記憶，前後都是資料庫廠商的立場。
- 沒有任何量測。他稱 Voyage AI 的 embedding 是市場上最好的、能減少幻覺；閱讀頁註明沒有 benchmark 任務、模型版本或幻覺下降的數字，屬廠商說法。
- 遺忘只有方向與兩個實驗欄位，沒有完成的政策。這是演講當時；Memorizz 後來做出了[遺忘機制](https://github.com/RichmondAlake/memorizz/blob/main/docs/guides/forgetting-mechanism.md)：久未使用的記憶在檢索排名中下沉，保留分數過低的經人核准後隱藏、可復原，都不刪資料（2026-12-24，官方文件，沒有效果量測）。現行授權是 PolyForm Noncommercial，不能直接商用。
- 勿引用為限制值：「OpenAI 建議 10 到 21 個工具」是講者轉述，演講沒有附出處。
- 可能已過時（2025 年的演講）：context window 大小、對 ChatGPT 個性調整的評語。工具數量的建議、Atlas 與 Voyage 的整合、點名的記憶工具，現況已寫在上面各節。

[[Mem0]] 記錄了 Mem0 在「決定抽取與保留什麼」這一層的失效案例，那正是 Alake 劃給 memory management 的責任，可當管理層沒做好的反面材料。[[Agent-維護知識庫的已知失效模式]] 第 5 條引的 preprint 指出反覆把經驗改寫成抽象記憶會讓記憶變差，建議保留原始紀錄；Alake 的「不刪、但要能淡出」同樣保留原始紀錄，不過他的遺忘機制沒有對應的實驗。[[Sarah-Simionescu-讓-agent-找得到工具並跨-app-帶資料]] 是 2026 年的同類做法：搜尋後回傳相關工具與使用順序，可視為 toolbox memory 的延伸。

同場次、同公司的工作坊只實作 short-term memory，見 [[Apoorva-Joshi-用整頁截圖做多模態文件-agent]]。跨場對照見 [[AI-Engineer-演講精華-記憶與領域知識]]。
