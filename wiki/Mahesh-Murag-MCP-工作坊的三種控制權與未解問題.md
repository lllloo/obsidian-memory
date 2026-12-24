---
title: Mahesh Murag MCP 工作坊的三種控制權與未解問題
description: 2025 年初的 MCP 工作坊：tools、resources、prompts 各由誰控制、sampling 與遠端授權怎麼設計，與當時未解的信任、觀測與探索
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/kQmXtrmQ5Zg-building-agents-with-mcp
published: 2025-03-02
parent: "[[wiki/01.index]]"
tags:
  - mcp
  - ai-agent
---

# Mahesh Murag MCP 工作坊的三種控制權與未解問題

Anthropic 的 Mahesh Murag 在 AI Engineer Summit 2025（2025-02-19 至 02-22）帶了一場 MCP 工作坊，影片 2025-03-02 上架，原料見 [[AI-Engineer-Murag-Building-Agents-with-Model-Context-Protocol]]。當時協定剛發表幾個月，Murag 說首批 server 是前一年 11 月推出的。這場把協定的設計理由講得很完整，問答裡也留下一串當時還沒有答案的題目。以下的產品狀態都是 2025 年 2 月的狀態。

## 出發點：每個 app 各接各的

Murag 的動機句是 "models are only as good as the context we provide to them"（[1:15](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=75s)）。沒有共同協定時，每個 AI 應用各寫一套 prompt 邏輯、工具呼叫與資料存取。MCP 借用 Language Server Protocol 的做法：server 寫一次，相容的 client 都能接。企業內部的好處類似 microservices，負責向量資料庫的團隊維護一個 server，其他團隊直接接，不必每次去找那個團隊。當時的生態：client 有 Anthropic 自家應用、Cursor、Windsurf、Goose；社群公開的 server 他估約 1,100 個（[8:41](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=521s)，原話 "something like eleven hundred"）。

## 三個 primitive 對應三種控制權

| Primitive | 誰決定何時用 | 內容 | 工作坊舉的例子 |
|---|---|---|---|
| Tools | 模型 | server 描述可用操作，模型判斷何時呼叫；可以讀也可以寫 | GitHub 列 issue、Asana 建任務 |
| Resources | 應用程式 | 檔案、圖片、文字、JSON，可靜態可動態產生；server 可通知 client 資源變了 | Claude for Desktop 把它呈現成可選的附件 |
| Prompts | 使用者 | 常用互動的範本 | Zed 的 slash command 加 PR 編號，展開成完整指示 |

很多功能技術上都能包成 tool，分三類的理由是架構上的（[14:04](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=844s)）：協定要協調模型、應用與使用者三方，不把每個決定都丟給模型。Murag 的判準是，不確定何時該取資料才交給模型用 tool；每次都要做的資料庫查詢，應用程式自己直接呼叫 server 就好，不必經過 LLM。

## MCP 與 agent framework 的分工

Claude for Desktop 的示範（[23:00](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1380s)）：請 Claude 找出 Anthropic Python SDK repo 的高優先 issue，再把前三個加進 Asana 專案。他沒有告訴 Claude 專案名稱，Claude 先列 workspace、再搜專案，找到後才建任務。兩個 server 都是社群寫的，各自只有幾百行，由 Claude for Desktop 這個 client 把它們串在同一段工作裡。

Murag 沿用 Anthropic〈Building Effective Agents〉的定義，把 agent 說成 "an augmented LLM running in a loop"。他明說 MCP 不取代 agent framework（[16:52](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1012s)）：編排、context 管理、記憶、選模型和 loop 的行為仍是 framework 的事，MCP 只提供接上工具與資料的標準方式。

用 LastMile AI 的開源框架 mcp-agent 做的研究示範（[29:39](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=1779s)）：

| 角色 | 拿到的 server | 工作 |
|---|---|---|
| Orchestrator | — | 讀 task.md、擬計畫、分派，程式碼設了五輪上限 |
| Searcher | Brave、Fetch、FileSystem | 找來源並存檔，最多 10 份 |
| Fact-checker | Brave、Fetch、FileSystem | 交叉核對主張、日期與統計 |
| Writer | Fetch、FileSystem | 寫成附引用的報告，沒有搜尋能力 |

投影片上終端機顯示這次研究花了 149.06 秒。示範的重點是按角色分配能力。

## 工具太多時（當時的答案）

被問到接多少 server 算上限（[46:39](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=2799s)），Murag 說當時的模型大約 "good up to like fifty or a hundred tools"，Claude 依他的經驗可以到 "a couple hundred"。再多就要換做法：做一個搜尋工具的工具（對工具庫做 RAG、fuzzy 或關鍵字搜尋），或把工具分組、依任務逐步揭露，不要全部放進 system prompt。

2026-12-24 查到的現況：Anthropic 文件給的門檻比他的經驗值低，可用工具超過 30–50 個，Claude 選對工具的能力就下降；「搜尋工具的工具」已是 API 內建的 [tool search](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool)，[Claude Code](https://code.claude.com/docs/en/mcp#scale-with-mcp-tool-search) 也預設用它延後載入 MCP 工具，多數人不必自己做這一層（官方文件一手，門檻未附測試條件、只針對 Claude）。

## Sampling 與 composability

- **Sampling**（[53:01](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=3181s)）：server 反過來請 client 代跑一次 LLM 推論，自己不必接模型。server 可以建議模型偏好、system prompt、temperature、token 上限，要不要照辦由 client 決定，所以模型選擇、隱私與成本仍在應用程式手上。Murag 說這個功能 "underutilized"。
- **Composability**：client 和 server 是邏輯角色。一個元件可以對上游是 server、對下游是 client。

兩者合起來是一個分層設想：orchestrator 對應用程式是 server，對 analysis、coding、research agent 是 client，推論請求一路傳回控制模型的應用程式。閱讀頁註明講者把這個階層架構當成未來的可能，不是已有的部署模式。

問答裡承認沒解決的有三件。錯誤累積：每一層要自己驗證、整理下游結果再往上傳，協定不處理。觀測：上游 server 可能是黑箱，協定不規定 observability；Inspector 可以看連線與 log，除錯慣例還在形成。資料傳輸：server 之間直接傳大量資料、不繞回 client，不是 first-class 的能力。

## 遠端 server 與授權

[1:12:57](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4377s) 的示範用 Inspector 透過 SSE 連上一個 Slack MCP server。server 與 Slack 做 OAuth 2.0 交握，使用者在瀏覽器核准，之後 **server 持有 OAuth token，client 只拿到一個 session token**。Murag 說授權是 "about, uh, two, three weeks ago" 才加進協定（[1:13:45](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4425s)），Inspector 已支援，規格仍是 draft，SDK 的 PR 還沒合併。

| 題目 | 當時的狀態 |
|---|---|
| 權限提升（先給基本權限再要求更高） | 第一版不支援（[1:16:33](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4593s)） |
| 最小權限與資料治理 | 做法還在形成 |
| 區分唯讀與會寫入的工具 | tool annotations 是考慮中的提案 |
| retry、授權邏輯放 client 還是 server | Murag 個人傾向靠近 server，但說要看後續發展 |
| server 改版讓既有流程壞掉 | 把新版 server 丟進同一套 tool-use eval 重跑（[1:20:21](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=4821s)） |

server 握有 token 又能寫入，所以使用者得自己挑信任的 server。

其中兩題在 2026-07-28 版規格已有答案。權限提升有了 [step-up 流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)：權限不足時 server 回 `insufficient_scope`，client 再申請範圍較大的 token，所以可以先給最小權限（規格用詞是 SHOULD，各 client 是否實作要另查）。[Tool annotations](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) 已進規格，但 client 必須把不受信任 server 給的標註當成不可信，不能拿「唯讀」標註當安全邊界。

## Registry 與探索

Murag 形容當時找 server 的狀況 "kind of a mess"：官方、夥伴與社群的 server 散在各處。提案中的官方 registry API 是一個託管的 metadata 服務，架在 npm、PyPI 之上，記錄 server 在哪、用哪種 transport、誰做的、是否驗證過、各版本的能力。他說還在開發中。

- **agent 自己找工具**（[1:35:39](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5739s)）：沒設定 Grafana 的 coding agent 被要求查 log，就去 registry 找官方驗證的 server、接上、繼續做。這是前瞻例子。
- **治理**：自架 registry、核准清單、驗證官方發行者。被問到是否已經夠信任 agent（[1:38:57](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=5937s)），他說功能面他信任模型從上百個工具裡選對，還不信任的是 server 本身，因為沒有好的 registry。
- **`.well-known`**：服務在自己的網域放 mcp.json，列出 endpoint、能力與 OAuth 需求。他用 Shopify 當假想例子並說明該網址不是真的。對沒有 API 的長尾介面，他設想同一個 agent 併用 computer use。

中期清單（[1:41:25](https://www.youtube.com/watch?v=kQmXtrmQ5Zg&t=6085s)）：stateful 與 stateless 連線之爭、streaming、namespacing（裝了多個 server 會有同名工具）、elicitation（server 主動向使用者要資訊）。

2026-12-24 查到的現況：官方 [MCP Registry](https://modelcontextprotocol.io/registry/about) 已上線但仍是 preview，可能有不相容變更或資料重置，且不收私有 server，企業要自架。網域探索的後續是 Server Cards，[提案已定案](https://modelcontextprotocol.io/seps/2127-mcp-server-cards)、[擴充仍列 Beta](https://modelcontextprotocol.io/extensions/overview)。公開 server 的登錄與查詢可以用了，「agent 自己到網域找 server」還不宜當成必備機制（官方文件一手）。

## 強度與限制

- 講者是 Anthropic 員工，介紹自家主導的協定；示範用的 mcp-agent 是合作夥伴的框架。
- 工具數上限（fifty or a hundred、a couple hundred）是個人經驗，沒有測試條件，勿引用為門檻。社群 server 數是口頭估計，同場後段他又說 "like one thousand"。
- 分層 agent、agent 自行從 registry 裝 server、`.well-known` 探索，在這場都是設想或提案，沒有部署案例。
- 這是 2025 年 2 月的內容，下列類別可能已過時，以官方規格為準：遠端 transport（當時示範用 SSE）、授權規格（當時是 draft）、registry 與探索機制、sampling 在協定裡的地位、連線是否有狀態、工具數上限的經驗值、client 與 server 的生態數字。
- 對新設計影響最大的三項已有定論（2026-07-28 版規格，2026-12-24 查到）：**sampling 已棄用**，官方改建議直接接 LLM 供應商的 API，所以上面 sampling 加 composability 的分層設想不宜再當基礎；HTTP+SSE 也已棄用，遠端 server 用 Streamable HTTP（[棄用清單](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)）；協定改為無狀態，移除 session 與 `initialize` 握手（[changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)）。

Murag 後來與 Barry Zhang 合講了〈Don't Build Agents, Build Skills Instead〉，見 [[Barry-Zhang-與-Mahesh-Murag-把領域專長包成-skill]]；那是同年 11 月的場次，把 MCP 定位成對外連線、skill 提供專長，可當這場的後續。同批的 [[David-Soria-Parra-MCP-在-agent-連接層的位置與路線圖]] 是一年多後協定維護方對同一批題目的說法，逐題對照見 [[AI-Engineer-演講精華-MCP-與-agent-平台]]。既有頁：[[Building-Effective-Agents-Anthropic]] 是 augmented LLM 與 orchestrator 模式的出處；[[MCP-無狀態化-2026-07-28]] 記錄 stateful／stateless 與 sampling 這兩題後來在規範層的處置。
