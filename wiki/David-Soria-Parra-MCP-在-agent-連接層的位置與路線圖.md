---
title: David Soria Parra MCP 在 agent 連接層的位置與路線圖
description: Anthropic 講者把 skills、CLI、MCP 視為並用的連接方式，要求 client 做工具延後載入與程式化呼叫，並列出無狀態傳輸等協定待辦
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/v3Fr2JR47KA-future-of-mcp
published: 2026-04-19
parent: "[[wiki/01.index]]"
tags:
  - mcp
  - ai-agent
  - context-engineering
---

# David Soria Parra MCP 在 agent 連接層的位置與路線圖

接了一堆 MCP server 之後 context 被工具定義塞滿，該怪協定嗎？Anthropic 的 David Soria Parra 在 AI Engineer Europe 2026（2026-04-08 至 04-10）的回答是該怪 client。這場約 18 分鐘的演講在 2026-04-19 上架，原料見 [[AI-Engineer-Soria-Parra-The-Future-of-MCP]]。Soria Parra 自述寫了官方 Python SDK。內容分三塊：MCP 在各種連接方式裡的位置、client 與 server 作者各該做什麼、協定本身還欠什麼。產品與時程都是演講當時的狀態。

## 一年多前後

開場是一個 **MCP application**：server 除了工具，也把介面一起送給 client。Soria Parra 說同一個 server 放進 Claude、ChatGPT、VS Code、Cursor 都能用，條件是兩端共用同一套語意，知道有 UI 要來、怎麼呈現。人可以直接操作介面，模型則透過工具操作同一個應用。

他回顧約 18 個月前的 MCP（[1:34](https://www.youtube.com/watch?v=v3Fr2JR47KA&t=94s)）：一份規格文件、幾個 SDK、只能本機、除了 tools 沒多少東西。之後陸續加上遠端連線、集中授權、elicitation、tasks，以及實驗性的 MCP applications。

採用量他報的是每月約 110 million 次下載，並說明這個數字包含 OpenAI Agents SDK、Google ADK、LangChain 等框架把 MCP 當依賴拉進來的量。官方在 2026-07-28 改報四個 Tier 1 SDK 合計每月接近 5 億次（[官方部落格](https://blog.modelcontextprotocol.io/posts/2026-07-28/)自述），兩個數字的口徑未必相同，不能直接相除算成長。他也說多數 MCP server 在公司內部，"behind closed doors"。

## 連接方式有三類，看情境選

Soria Parra 的前提（[3:59](https://www.youtube.com/watch?v=v3Fr2JR47KA&t=239s)）：coding agent 是條件最好的情境，在本機跑、可以叫 compiler 驗證、出錯時旁邊有開發者。財務分析師或行銷人員要的 agent 得連上好幾個 SaaS 和一個共用硬碟，連接能力才是重點。

他的原話（[5:06](https://www.youtube.com/watch?v=v3Fr2JR47KA&t=306s)）是，如果有人說 "there's one solution to all your connectivity problem, be it computer use, be it CLIs, be it MCP, they are probably pretty wrong"。這句等於先否定了「只用 MCP」的讀法。

| 方式 | 適合 | 前提或限制 |
|---|---|---|
| Skills | 把領域知識寫進簡單檔案，大致可跨平台重用 | 平台間有小差異；投影片註明需要 sandbox |
| CLI 或 computer use | 本機 coding agent：可在 bash 組合、模型能自己查出用法，gh、git 這類工具已在預訓練資料裡 | 要能假設有 sandbox 與程式執行環境 |
| MCP | 需要較豐富的語意、長時任務的 UI、resources、平台獨立，或沒有 sandbox；也包含授權、治理、政策這些他稱為 "boring but important" 的企業需求 | 各 client 支援程度不一 |

他預期 2026 年的 agent 會三種一起用。

## client 要做的兩件事

**Progressive discovery**（[8:04](https://www.youtube.com/watch?v=v3Fr2JR47KA&t=484s)）。他的說法是 "a protocol just puts information across a wire, but the client is responsible for dealing with that information"。早期大家把所有工具定義一次放進 context window，再驚訝 context 變大。改法是給模型一個 tool search，需要時才載入工具。他說 Anthropic 的產品與 API 已經有，其他家的 API 也能用，自己實作也行。

- 投影片是 Claude Code 加入這個做法前後的對照：tool schema 從每回合 56,000+ tokens 降到約 9,000 tokens。
- 口頭只說 "a massive reduction"；閱讀頁正文也註明逐字稿沒有數字。這組數字只出現在投影片說明。

**Programmatic tool calling**，也有人叫 code mode（[9:36](https://www.youtube.com/watch?v=v3Fr2JR47KA&t=576s)）。模型呼叫一個工具、讀結果、再呼叫下一個，每一步都花推論與延遲。改法是給模型一個 REPL 工具和執行環境（他舉 V8 isolate、Monty、Lua interpreter），讓模型寫一段 script 把工具串起來、過濾中間的 JSON。MCP 的 structured output 提供回傳值的型別資訊，方便組合；沒有的話，叫一個便宜模型把輸出抽成預期的型別。投影片的例子是一次 REPL 呼叫同時用 MCP 取 Linear 使用者、用 CLI 取 GWS 使用者。

## server 作者要做的事

- 不要把 REST API 一對一轉成 MCP 工具（[11:59](https://www.youtube.com/watch?v=v3Fr2JR47KA&t=719s)），他說每次看到這類轉換工具都覺得 "a bit cringe"。從人會怎麼完成這件事開始設計。
- 編排也可以放 server 端。他舉 Cloudflare 的 MCP server 為例：給模型一個執行環境，不給一個個工具。他說這樣省 token、省延遲，演講沒有給數字。
- 用上只有 MCP 才有的語意：MCP applications、skills over MCP、tasks、elicitations。

## 協定路線圖（演講當時）

| 項目 | 他的說法 |
|---|---|
| 無狀態傳輸 | 當時的 Streamable HTTP 對大型雲端業者很難擴展。Google 提了 stateless transport 提案，讓 MCP server 可以像一般無狀態 REST 服務那樣部署到 Cloud Run 或 Kubernetes，預定 6 月 |
| 非同步 tasks | 他說這其實就是 agent 對 agent 的通訊；當時是實驗版，支援的 client 很少 |
| SDK | TypeScript 與 Python SDK 都要出第 2 版。他說社群的 FastMCP 比官方 Python SDK 好得多，並說那是他的責任。**已被取代（2026-12-24）**：兩者的第 2 版都在 2026 年 7 月底轉為穩定版。Python 直接 `pip install mcp` 會裝到 2.x，內建的 `FastMCP` 類別改名 `MCPServer`，舊的 import 會失效，還沒遷移就要鎖 `<2`（[官方 release](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0)，未實測）；TypeScript 第 2 版拆成 `@modelcontextprotocol/server`、`client` 等[新套件](https://github.com/modelcontextprotocol/typescript-sdk/releases)，舊的 `sdk` 套件仍停在 1.x |
| Cross-app access | 企業用：在公司的 identity provider（Google、Okta）登入一次，就能用各個 MCP server |
| Server discovery | 規定怎麼從 well-known URL 找到網站的 MCP server，給 crawler、瀏覽器與 agent 用；隨 6 月的下一版規格推出。**已被取代（2026-12-24）**：沒有進 2026-07-28 版核心規格，改成獨立擴充 [MCP Server Cards](https://modelcontextprotocol.io/seps/2127-mcp-server-cards.md)，10 月才定案，階段為 Beta；網站要自己發布 Server Card，並用 `/.well-known/ai-catalog.json` 指過去。核心規格裡的 `server/discover` 是另一回事，要先知道端點才能呼叫（官方文件一手） |
| Extensions | 有些功能只有部分 client 支援，例如 MCP applications 只有 web 介面能做，CLI 很難呈現 HTML |
| Skills over MCP | server 作者把「這些工具該怎麼用」的領域知識跟著 server 一起出貨、持續更新，不必靠 plugin 機制或 registry。當時可以先給模型一個 load skills 的工具做出陽春版 |

2026-12-24 查到的現況：無狀態傳輸已寫進 2026-07-28 版規格；其餘多半走[官方擴充](https://modelcontextprotocol.io/extensions/overview.md)，要 client 與 server 都宣告支援才生效。MCP Apps 與處理企業單一登入的 Enterprise-Managed Authorization 已是 Stable；tasks 移出核心、改成輪詢，與 skills over MCP 同為 Beta，仍可能有破壞性變更，動手前先查 [client 支援表](https://modelcontextprotocol.io/extensions/client-matrix)。[官方路線圖](https://modelcontextprotocol.io/development/roadmap)把下一版規格訂在 2027 年 3 月 30 日，並開始研究由 server 端協助的 progressive discovery，也就是他在這場歸給 client 的工作；路線圖自稱不是承諾。

## 強度與限制

- 講者是 Anthropic 員工，談自家主導的協定與自家產品功能。
- 110 million 是自述的下載量，含框架的依賴拉取，不等於使用者或 server 數。他說 React 達到同樣下載量花了約兩倍時間，沒有附資料來源，勿引用。
- 56,000+ 降到約 9,000 是單張投影片上的 Claude Code 前後對照，沒有交代接了哪些 server、怎麼量。
- code mode 省 token 與延遲的說法沒有數字。
- 6 月的時程是演講當時的計畫，各項功能是否如期、哪些 client 支援，以官方規格與文件為準。

跨場對照見 [[AI-Engineer-演講精華-MCP-與-agent-平台]]，其中 [[Mahesh-Murag-MCP-工作坊的三種控制權與未解問題]] 是一年多前同公司講者留下的未解清單，[[Ruben-Casas-生成式-UI-的三個層級與-MCP-Apps]] 是同一場會議裡使用方對 MCP applications 的看法。既有頁：[[MCP-無狀態化-2026-07-28]] 記錄無狀態化後來寫進規範的版本，可接這場的 stateless transport 提案；[Claude Code Code Mode](https://code.claude.com/docs/en/code-mode) 是 programmatic tool calling 在 Claude Code 的實驗功能；[[Sarah-Simionescu-讓-agent-找得到工具並跨-app-帶資料]] 是工具平台商對同一問題的做法，同樣用搜尋回傳工具並把中間結果留在 context 外面。
