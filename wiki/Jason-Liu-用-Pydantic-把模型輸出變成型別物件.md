---
title: Jason Liu 用 Pydantic 把模型輸出變成型別物件
description: 2023 年的 Instructor 作者演講：以 Pydantic 模型同時當 prompt、資料與行為的定義，加上驗證、有上限的重問與「找不到」的結構化出口
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/yj-wSRJwrrc-structured-llm-outputs-with-pydantic
published: 2023-11-02
parent: "[[wiki/01.index]]"
tags:
  - agent-framework
  - ai-agent
  - rag
---

# Jason Liu 用 Pydantic 把模型輸出變成型別物件

Jason Liu 在 [[AI-Engineer-Liu-Pydantic-Is-All-You-Need]] 一開場就說，實際上線的應用多半是請模型輸出 JSON，再用正規表達式去解析，這個體驗很糟（[0:39](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=39s)）。這場是 2023 年 10 月的 AI Engineer Summit，同年 11 月上架，是本批最早的一場；文中的 OpenAI function calling、Instructor 與 Marvin 都是演講當時的樣子，現行 API 以官方文件為準。

他的出發點是模型要向後相容既有軟體：應用要接的是別人定好的 API 與 schema，不是聊天視窗。

## 問題：prompt、schema、輸出全是字串

- 請模型「回 JSON」，它可能在前後加上客套話；同一個欄位這次叫 `user`、下次叫 `username`，沒有好的 log 根本不會發現（[2:15](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=135s)）。
- 三樣東西都是字串，他形容像在 TextEdit 寫程式，沒有 lint、型別檢查與語法標示（[2:36](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=156s)）。
- OpenAI function calling 讓你能給 JSON Schema，「幾乎」解決問題：拿回來仍要 `json.loads` 成 dict，照樣可能缺 key、缺值、拼錯或出現幻覺內容（[3:24](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=204s)）。

## 做法：Pydantic 模型就是契約

Pydantic 用 type hint 定義資料模型、做欄位與模型層級的驗證，並能輸出 JSON Schema 交給 function calling（[3:54](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=234s)）。他把這叫 structured prompting：prompt 不再是三引號字串，是可以 review 的程式碼。

他寫的 Instructor 做的事很少（[5:21](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=321s)）：`instructor.patch()` 替 completion API 加上 `response_model` 參數，傳入 Pydantic 類別，拿回來的就是該類別的實例，IDE 有自動完成與型別檢查。他自己說 patch 這個做法好不好有待商榷，而且當時只支援 OpenAI function calling；要接更多模型，他推薦 Marvin。

這段的用法與選型**已被取代（2026-12-24）**，依據是各專案官方文件，未實測。Instructor 現在建議用 `from_provider("供應商/模型")` 取代手動 patch（[官方文件](https://python.useinstructor.com/concepts/patching/)），同一套介面支援 OpenAI、Anthropic、Google、Ollama 等 [15 家以上供應商](https://python.useinstructor.com/)，不必再為了換模型改用 Marvin；`response_model` 與 `max_retries` 仍是核心用法。官方 [README](https://github.com/567-labs/instructor) 另建議：快速抽取資料用 Instructor，需要 agent 時改用 Pydantic 團隊的 PydanticAI。[Marvin](https://github.com/PrefectHQ/marvin) 仍由 Prefect 維護，但現在建立在 Pydantic AI 之上，除了抽取與分類，也提供帶工具的任務與 agent。

他強調重點不在 JSON 比較漂亮（[6:04](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=364s)）：

| 物件能帶的東西 | 用途 |
|---|---|
| 巢狀參照與清單 | `UserDetails` 可以再包含地址、best friend、朋友清單 |
| 方法 | 行為跟著資料走，物件在系統間傳遞時較好維護 |
| docstring 與欄位說明 | 會進到送給 OpenAI 的 JSON Schema，等於 prompt 的一部分 |

所以一個模型同時代表 prompt、資料與行為，程式品質、prompt 品質、資料品質變成同一件要 review 的東西（[7:03](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=423s)）。

## 驗證、重問與出口

- **Validator**：一般的檢查（長度上限、名字是否存在於資料庫）與用 LLM 判斷的檢查（示例是「不要說刻薄的話」）都掛在模型上，不通過就丟出可以攔截的 `ValidationError`（[7:43](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=463s)）。
- **有上限的重問**：設 `max_retries`，Instructor 把上一次的回覆與驗證錯誤一起送回模型再試（[8:08](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=488s)）。他說這裡只有驗證、錯誤處理、重問三個各自可管理的部分，是傳統程式碼。
- **Escape hatch**（[9:02](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=542s)）：當時常見做法是叫模型回全大寫的 I DON'T KNOW 再比對字串。他改用 `MaybeUser`：結果欄位可為空，另帶 error 旗標與訊息，下游程式直接分支。
- **可重用元件**：工作時段與休閒時段共用 `TimeRange`；解析不準時在這個元件加 `chain_of_thought` 欄位，測試時開、production 時關，用來比較延遲與效果（[9:59](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=599s)）。

## 輸出是可以執行的資料結構

模型能輸出圖、流程與計畫之後，可以交給傳統系統去跑。他的說法是產出要送進 Airflow 的資料，而不是寫一個 for 迴圈然後希望它會停（[11:49](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=709s)）。

| 應用 | 資料模型 | 傳統程式做的事 |
|---|---|---|
| RAG 查詢拆解 | `Search` 帶類型（email 或 video）、標題、查詢、日期條件 | `execute` 方法分派到不同後端，`asyncio` 平行跑（[12:37](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=757s)） |
| 查詢計畫 | 每個節點有 ID、問題、相依節點 | 沒有相依的先平行查，再依相依關係合併；只要一次模型呼叫，省掉 agent 逐步詢問的迴圈（[14:05](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=845s)） |
| 知識圖譜 | 節點與邊的結構盡量貼近 Graphviz 的 API | 物件上的方法直接畫圖（[14:15](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=855s)） |
| 帶引文的問答 | 答案是一串 fact，每條附原文的子字串引文 | validator 丟掉原文找不到的引文，再丟掉沒有任何引文的 fact（[15:09](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=909s)） |

引文那個例子他講得最明白：不是請模型不要幻覺，而是把「不幻覺」的業務邏輯寫成檢查。閱讀頁補了一句限定：子字串比對只能證明引文存在於原文，不能證明解讀或轉述正確。

他的收尾是模型越強，工作越往 domain modeling 移動，而不是 prompt engineering（[16:13](https://www.youtube.com/watch?v=yj-wSRJwrrc&t=973s)）。結構化評估與多模態（從圖片抽 bounding box 再生成介面）在這場只是他說想做的方向。

## 強度與限制

- **利益關係**：講者是 Instructor 的作者，這場同時是套件介紹；他也提到例子來自自己的顧問客戶。
- **數據性質**：沒有任何成效量測。全場都是程式範例，沒有比較結構化輸出前後的正確率或失敗率。
- **勿引用**：
  - 「90% 的應用都在請模型輸出 JSON」：投影片與口述都有，但這是他的印象估計。
  - Pydantic 的每月下載量（口述 seventy million）：2023 年當時的自述數字，閱讀頁正文沒有採用。
  - 知識圖譜範例「約 40 行程式」：口述，閱讀頁只寫 compact。
- **型別正確不等於內容正確**：`response_model` 保證的是拿回來的物件型別；他自己也說 function calling 的內容仍要檢查，所以才需要 validator。
- **可能已過時的類別**（2023 年的演講，距今最久）：OpenAI function calling 的介面與保證程度、Instructor 的用法與支援的模型供應商、Marvin 的定位、哪些模型原生支援結構化輸出，以及把 chain of thought 做成輸出欄位的必要性。Instructor 與 Marvin 的現況見「做法」一節；chain of thought 欄位對現在的推理模型是否還有必要，查不到官方的明確結論。
- **原生結構化輸出的現況（2026-12-24 查閱官方文件，未實測）**：[OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs)、[Claude](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) 與 [Gemini](https://aistudio.google.com/docs/structured-output) 都能依 JSON Schema 約束輸出，Python SDK 也接受 Pydantic 模型。只想拿到型別物件時，可以直接用供應商的 SDK，不一定要多裝套件。以 OpenAI 為例，輸出完整且沒有拒答時就會符合 schema，演講裡缺 key、拼錯欄位的問題改由 API 擋下；文件同時明列仍要自己處理拒答、輸出不完整、API 錯誤，以及 schema 表達不了的業務規則；最後一項正是他講的 validator 在做的事。

同一位講者三年後的 [[Jason-Liu-執行免費後的企圖心與責任]] 是他加入 OpenAI 之後的場次，談所有權與品味，不再是套件教學；該頁記有 Instructor 與 OpenAI Structured Outputs 的淵源。跨場對照見 [[AI-Engineer-演講精華-agent-的建構原則與評估]]。「形狀保證不等於判斷正確」的量化旁證見 [[Jev-與-System-One-模型]] 第五節；一年多後 [[Dex-Horthy-12-Factor-Agents-把-agent-當一般軟體來寫]] 的因子 1 與因子 9 延續了同一組做法（結構化輸出、把錯誤送回去重試並設上限）。
