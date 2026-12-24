---
title: George Fraser 讓資料團隊為 AI 提供脈絡
description: 主張分析型 agent 接既有資料倉儲而非逐一接各應用，用 AGENTS.ROOT 放可查詢的中繼資料，並示範 F1 分析師
created: 2026-12-18
updated: 2026-12-24
source: https://ai.engineer/talks/jluFLznjXSo-new-job-data-team-is-providing-context
published: 2026-12-05
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - context-engineering
---

# George Fraser 讓資料團隊為 AI 提供脈絡

業務主管問 AI「提升 pipeline 轉換率的三個點子」，這句話幾乎把所有分析工作都丟給 agent：這家公司的轉換率怎麼定義？交易卡在哪？Fivetran 共同創辦人 George Fraser 在 [[AI-Engineer-Fraser-Data-Team-Provides-Context-to-AI]] 主張資料團隊的新工作是讓任何 agent 都找得到公司對自己資料的理解。講者公司的產品就是資料管線與這套 schema，有利益關係；Fivetran 已在 2026 年 6 月與 dbt Labs [完成合併](https://www.fivetran.com/press/fivetran-dbt-labs-complete-merger-to-create-the-data-infrastructure-for-trusted-ai-agents)，Fraser 續任 CEO，所以下文用到的 dbt 也是自家產品。

## 不要每個應用各接一個 MCP

他把「每個系統各接一個 MCP server」叫做 MCP web，像讓分析師輪流登入 Salesforce、Jira、Slack 拼答案。agent 會遇到資料倉儲早已解決的三個問題：

- **業務規則**：營運系統裡的紀錄很亂，整理後的解讀在倉儲裡。
- **查詢語言**：SOQL、JQL、Slack 搜尋列，各自有限。
- **Join**：沒有任何一個工具能跨三個系統做一次 join。

同樣的查詢語言與跨 app 問題，[[Sarah-Simionescu-讓-agent-找得到工具並跨-app-帶資料]] 的解法相反：留在各 app 的 API 上，加一層工具搜尋與使用計畫。

直接連來源仍適合執行動作、拿剛更新的單筆紀錄。問跨業務的模式時，倉儲佔優。他舉 Ramp、Stripe、DoorDash、OpenAI、Anthropic 都讓內部 agent 接既有資料平台（講者陳述，未附連結）。他在台上也說 DoorDash、OpenAI、Anthropic 都是 Fivetran 客戶（[3:42 前後](https://www.youtube.com/watch?v=jluFLznjXSo&t=222s)），這些例子不是中立樣本。Fivetran 自己的 Slack bot、Claude 與客服 agent 都透過 MCP 接 BigQuery，背後是演化約十年的同一套 dbt 模型。

## 中繼資料也放進資料庫

直接給 agent 資料庫存取讓它自己逛，結果令人失望。原話："Metadata is a kind of data. … Also in your database." Fivetran 提議的 [Agents Schema](https://fivetran.com/docs/context-layer/agents-schema) 類似 repo 裡的 `AGENTS.md`：建一個 `AGENTS` schema，`AGENTS.ROOT` 用 Markdown 描述其他中繼資料表在哪。agent 的系統指令只要一句「從 `AGENTS.ROOT` 開始」，倉儲演變時更新目錄就好，不必改 prompt。要自己填這套 schema，可用開源的 [agents_schema](https://github.com/dbt-labs/agents_schema) 匯入 dbt、Looker 等工具的中繼資料。Fivetran 文件現在[推薦改接自家的 Agent Context MCP](https://fivetran.com/docs/context-layer)，並說 agent 直連倉儲[可能多耗 token、降低準確率](https://fivetran.com/docs/context-layer/setup-faq)（廠商說法，沒附評估方法）。

agent 像《記憶拼圖》的主角一直寫筆記給自己，不適合存公司的長期記憶。但他舉例的 OpenAI 並非只靠倉儲：其[內部資料 agent](https://openai.com/index/inside-our-in-house-data-agent/) 還讀 Slack、Google Docs、Notion，並把使用者的修正存成記憶，留住難以從別處推出的過濾條件（官方自述，無對照數據）。

## F1 示範

- **資料**：OpenF1 API 的結構化賽車資料與遙測，加上 F1 網站的規則、術語表與賽後記者會逐字稿。Codex 用 Fivetran Connector SDK 寫兩個 connector，dbt 整理成 30 張正規化表，並增量產生文字的 embedding 與向量索引。
- **地圖**：三張中繼資料表分別描述表、欄位與 join 方式。他還在試要寫多少描述，目前光這三種就走得很遠。
- **查詢**：「2025 年賽後記者會裡關於輪胎衰退的說法」用 `VECTOR_SEARCH` 找主題，再用一般 SQL 限定場次類型與年份。語意相符但年份錯，仍是錯的證據；向量與中繼資料放同一個資料庫，一個查詢就能同時表達兩者。
- **回歸測試**：CI 跑一小組 Python 評估，每題十選一，容易抓到以前答得出來、改壞後答不出的題目。他也承認這種格式窄，評「三個改善轉換率的建議」好不好難得多。Fraser 公開的 [f1-demo](https://github.com/fivetran/f1-demo) 有完整實作，題庫是自編的 100 題，2026-10-20 那次執行全數答對；這只能當回歸測試，不是獨立基準。

現場問「今年進步最多的車手是誰」，Gemini 先查中繼資料、跑小探查，然後停下來問「進步」要怎麼算。Fraser 選「名次提升數」，Gemini 寫出很長的多表 join，答 Lance Stroll。資料庫能告訴 agent 有什麼資料、怎麼 join；什麼算進步，要提問的人說。

demo 共花約五小時：前兩小時不看程式碼先做出來，講過一次後回頭看，覺得需要一點架構，又花三小時整理。

## 資料團隊該擁有什麼

把業務定義寫在程式碼裡、放在倉儲連線的 agent 找得到的地方，用標準元件讓助理可以換。他發現模型越強，這種做法越好；每一步都規定好檢索流程的中介層，反而限制了好模型的收益。

## 強度與限制

講者陳述與單一 demo，沒有生產環境的準確率數據；Stroll 的排名沒說明聚合方式與比較期間。「先把 context 給對，再考慮加 agent」的判準可對照 [[Context-優先與多-agent-的適用邊界]]；跨場對照見 [[AI-Engineer-演講精華-判斷留給人的地方]]。
