---
title: Sarah Simionescu 讓 agent 找得到工具並跨 app 帶資料
description: Composio 指出接上一打 MCP server 後的三個問題，並示範搜尋回傳工具與使用計畫、把中間結果留在模型 context 之外
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/YiFqcu9YA38-dashboards-are-dead
published: 2026-10-04
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - mcp
  - context-engineering
---

# Sarah Simionescu 讓 agent 找得到工具並跨 app 帶資料

同事請 Sarah Simionescu 看一個 Datadog 告警。Simionescu 每天用 Datadog、連續用了六個月，打開 dashboard 卻不知道東西在哪，原話是「I'd been using it every day without ever looking at it」：服務天天在用，畫面從沒開過。Simionescu 在 Composio 的團隊正好負責 Composio 的 dashboard。[[AI-Engineer-Simionescu-Dashboards-Are-Dead]] 這場約十分鐘的演講從這件事出發，談工作搬進 agent 之後，光接上 MCP 還缺什麼。Simionescu 的答案是兩件事：搜尋工具時連使用順序一起回傳，跨 app 的中間結果留在模型 context 之外。

## 從五個視窗到 MCP

[1:18 起](https://www.youtube.com/watch?v=YiFqcu9YA38&t=78s)的回顧：

| 年份 | 做法 | 留下的問題 |
|---|---|---|
| 2022 | 一則 Slack 錯誤回報要開五個工具：Slack、Datadog、PostHog、VS Code、GitHub | 每個工具有自己的查詢語言（Datadog 語法、Jira 的 JQL、Slack 搜尋修飾詞），連都說支援 SQL 的工具方言也不同 |
| 2023 | 各 app 加上「sparkle button」，LLM 在 app 內代寫查詢 | 使用者還是得進 dashboard，產生的查詢只是有時正確 |
| 2024-11 | Anthropic 發表 MCP，自己的 agent 可以連上服務、產生並執行查詢、直接回答 | 協定只是通道，服務要給 agent 什麼工具與指引由服務自己決定 |

Simionescu 的說法是 dashboard 和查詢語言都是人與資料之間的翻譯裝置，使用者要的一直是答案。

## 接上一打 MCP server 之後

[3:26](https://www.youtube.com/watch?v=YiFqcu9YA38&t=206s) 列出三個問題：

- **agent 不會記得**。每段對話從零開始，昨天在 Slack 把連結格式弄錯，今天照樣弄錯。skill 能補，但 skill 也占 context。
- **工具定義太多**。接夠多 server 會把上千個工具定義倒進 context window，Composio 的 GitHub toolkit 一個就超過 200 個工具。投影片示例中 MCP 工具占了 1.0M context window 裡的 690.6k。模型會拿錯工具，或搞不清哪個呼叫要先做。這點取決於 client：Claude Code 現在[預設延後載入 MCP 工具](https://code.claude.com/docs/en/mcp.md)，用到才抓定義，有少數例外（官方文件，2026-12-24 查閱；其他 client 未查）。
- **app 彼此隔離**。每個 MCP server 只認得自己，任務一跨兩個 app，串接的工作就回到人身上。

Simionescu 的比喻：MCP 給了 agent 進每個 app 的門，卻讓它站在幾千個互不相通的房間裡，沒有地圖，也不記得來過。

## 搜尋回傳工具，也回傳使用順序

[4:54](https://www.youtube.com/watch?v=YiFqcu9YA38&t=294s) 是一段 mock-up：把 Slack 訊息連結貼給接了 Composio MCP 的 Claude，要它用 Sentry 和 Datadog 找根因並開 draft PR。Claude 先呼叫 Composio Search，陳述三個目標：取 Slack 訊息、搜 Sentry issue、搜 Datadog log。Search 對每個目標回傳相關工具與一份使用計畫，例如查 Slack 訊息之前要先找到 channel ID。只給工具名稱的話，這個相依要模型自己摸索。之後 agent 取回原始抱怨，平行查 Datadog、Sentry 並掃 codebase，再開 PR。Simionescu 強調沒有為這個任務寫 workflow 或 skill。

## 名單留在 context 外面

[7:14 起](https://www.youtube.com/watch?v=YiFqcu9YA38&t=434s)的分析例子跨兩個資料來源。問題是：onboarding 時選了 e-commerce 的使用者，最常用哪些 toolkit（Composio 對 app 的稱呼）。

1. Claude 從 PostHog 查出這群使用者的 ID，把結果存起來，完整名單不載入 context。
2. 到 Metabase 查資料庫 schema、抽樣幾筆資料，弄清楚結構。
3. 用 Composio Remote Workbench 動態產生 SQL，裡面帶一段比對這些 ID 的 regex 字串，名單同樣沒有進 context window。

模型只需要足夠決定怎麼查的資訊（schema 與樣本），查詢本身需要的整批 ID 由工具端帶過去。投影片上的結果：七天內 459 位 e-commerce 使用者的 8,682 筆比對到的執行，Outlook 占 28.4% 最高，Composio 自己 14.7%，Shopify 只有 0.5%。

## 產品多了一種使用者

結尾（[9:00](https://www.youtube.com/watch?v=YiFqcu9YA38&t=540s)）轉到產品設計，投影片標題是「AX is the new UX」。許多新創把 landing page 做成方便 AI 搜尋引用，卻很少讓應用本身能被 agent 使用。Simionescu 說 Composio 開始收到新創的需求：他們的客戶想透過自己的 agent 使用服務。這種使用者沒有眼睛、不會點 sparkle button，帶著目標和一組工具來，只看事情辦不辦得成。

## 強度與限制

講者在 Composio 任職，全場示範自家的 Search 與 Remote Workbench；功能細節以官方文件為準。除錯流程是 mock-up，分析流程是現場敘述的示範，兩者都沒有成功率、重複次數或失敗案例。regex 怎麼組、比對語意為何，錄影沒有說明，閱讀頁因此指出無法推論它適用任意 ID 格式；ID 很多時 SQL 長度與效能會怎樣也沒有提。690.6k 的 context 占用是投影片示例，不是量測。

**要不要接 Composio，先看各 app 原生 server 的工具夠不夠用。** Composio 在 2026-09 [公布的比較](https://composio.dev/bench/research/agent-harness-benchmark)中，自家在 11 組的平均成功率是 99%，各 app 自家的 server、CLI 或 connector 是 86%。差距多半來自工具涵蓋：Slack 原生 server 只做得了 50 題中的 18 題，但那 18 題全對；排除 Slack 與 Datadog 後是 99% 對 95%，GitHub 走原生還更快、更省 token（廠商自測自報，未見第三方重現）。

**演講沒提到授權集中的風險。** Composio [自己公布](https://composio.dev/blog/composio-may-2026-security-incident)，2026 年 5 月有攻擊者進入內部系統並取得客戶憑證，外洩連線約占有效連線的 0.3%，含 5,001 個 GitHub 連線。之後 API 不再回傳連線 token，但預設雲端部署仍由 Composio 保管並使用憑證，預設的專案 key 也仍是完整權限；要接的話，先建限縮權限的 key，並限制 session 可用的工具。

**勿引用**：

- 「Composio 比各 app 原生 MCP 明顯更好」。Simionescu 展示的是「early unreleased」的比較，只說同任務、同模型、差異明顯，沒有數字也沒有評測方法（[6:27](https://www.youtube.com/watch?v=YiFqcu9YA38&t=387s)）。後來公布的數字與條件見上。
- 「不到五分鐘開出修復 PR」「幾分鐘內得到跨來源結果」。前者出自 mock-up，後者是口頭描述，都不是量測值。
- 「問題需要超過兩個 join，sparkle button 就寫不對」。這是玩笑話，閱讀頁註明不是實證的技術上限。

[[George-Fraser-讓資料團隊為-AI-提供脈絡]] 看到同樣的查詢語言與跨 app 問題，結論卻相反：Fraser 把「每個系統各接一個 MCP server」叫做 MCP web，主張分析型問題改接資料倉儲；Simionescu 留在各 app 的 API 上，加一層搜尋與計畫。[[Ayush-Bhardwaj-把-agent-繞路當成-CLI-的-bug-report]] 從 CLI 的角度講同一件事：agent 是介面的使用者，介面難用時它不會抱怨。把中間結果留在模型外、只回傳模型需要讀的部分，[Claude Code Code Mode](https://code.claude.com/docs/en/code-mode) 是 harness 端的同類機制。跨場對照見 [[AI-Engineer-演講精華-領域規則與文件脈絡]]。
