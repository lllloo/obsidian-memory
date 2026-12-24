---
title: AI Engineer 演講精華：MCP 與 agent 平台
description: 綜合 2025 至 2026 年五場演講，對照 MCP 早期列為未解的題目後來怎麼被談、檔案系統與工具的取捨、各場把信任邊界畫在哪，以及平台賣的起點
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://www.youtube.com/@aiDotEngineer/videos
parent: "[[wiki/01.index]]"
tags:
  - mcp
  - ai-agent
  - agent-framework
---

# AI Engineer 演講精華：MCP 與 agent 平台

要讓 agent 接上外部系統、產生介面、放進公司或個人生活裡長期運作，協定和平台各自解決了哪一段，哪一段還得自己顧？這五場的演講時間從 2025 年 2 月到 2026 年中：一場是 MCP 發表後幾個月的工作坊，三場同在 2026 年 4 月的 AI Engineer Europe，一場在 2026 年中的 World's Fair。五位講者裡四位在談自家主導的協定、產品或專案（Anthropic 兩位、Vercel、OpenClaw），一位是協定的使用方（Postman）。沒有共同的實驗；以下的跨場判讀是本頁推論，未經實測。

| 場次 | 演講時間 | 主要問題 | 留下的可檢查材料或做法 |
|---|---|---|---|
| [[Mahesh-Murag-MCP-工作坊的三種控制權與未解問題]] | 2025-02 | 協定為什麼這樣設計，哪些還沒解 | 三個 primitive 各歸誰控制的表、server 持有 token 的授權流程、一串當時的未解題目 |
| [[David-Soria-Parra-MCP-在-agent-連接層的位置與路線圖]] | 2026-04 | MCP 在 skills、CLI 之間的位置，client 該做什麼 | 工具延後載入、程式化工具呼叫、不照 REST 一對一轉工具、協定待辦清單 |
| [[Ruben-Casas-生成式-UI-的三個層級與-MCP-Apps]] | 2026-04 | 模型產生的介面該怎麼交付 | 靜態元件、宣告式描述、執行期產碼三層；第三層要有 sandbox 邊界 |
| [[Peter-Steinberger-OpenClaw-的安全通報洪水與基金會治理]] | 2026-04 | 開放的個人 agent 平台暴紅後怎麼維持 | 通報分流規則、信任模型四條、改成 plugin 架構、獨立基金會 |
| [[Andrew-Qu-資料-agent-從大提示到檔案系統與-skill-的重寫]] | 2026 年中 | 內部 agent 怎麼從原型走到全公司用 | 五個版本的失敗點、sandbox 加檔案系統、排程蒸餾 skill、框架的檔案慣例 |

## 2025 年初的未解題目，一年多後怎麼被談

Murag 的工作坊和 Soria Parra 的演講來自同一家公司，相隔一年多，可以逐題對。右欄是 2026 年 4 月演講當時的說法，當時多數仍是計畫；後來的結果列在表後。

| 題目 | Murag（2025-02） | 2026 年的場次 |
|---|---|---|
| 工具定義塞滿 context | 模型大約應付得了 fifty or a hundred 個工具，Claude 依他的經驗到 a couple hundred；之後建議做搜尋工具的工具，或分組逐步揭露 | Soria Parra 把責任定在 client：協定只傳資訊，怎麼放進 context 是 harness 的事。tool search 已進 Anthropic 的產品與 API；投影片的 Claude Code 對照是 56,000+ 降到約 9,000 tokens |
| 連線有沒有狀態 | 當時 server 偏 stateful，團隊在討論把基本請求改成短連線 | Soria Parra 說 Streamable HTTP 對大型雲端業者難擴展，Google 提了 stateless transport，預定 6 月 |
| 怎麼找到 server | 官方 registry API 開發中；`.well-known` 是假想例子 | Soria Parra 當時說 well-known URL 的 server discovery 會隨 6 月的下一版規格推出（後來沒進核心規格，見表後）。registry 的現況這場沒提 |
| 授權 | OAuth 剛進 draft；不支援權限提升；最小權限做法未定 | 已有集中授權；企業的 cross-app access 是計畫。權限提升與最小權限沒有再談 |
| agent 之間互叫 | sampling 加 composability 的分層設想 | 改由非同步 tasks 承擔，仍是實驗版、少數 client 支援。sampling 沒出現在路線圖；Casas 把 reverse sampling 當成工具內產生 UI 的一種方式 |
| server 主動問使用者 | elicitation 在中期清單 | Soria Parra 把它列為已加入的 primitive |
| 沒有 API 的系統 | 設想 MCP 與 computer use 在同一個 agent 並存 | 變成 Soria Parra 的主軸：skills、MCP、CLI 或 computer use 三類並用 |
| 信任陌生 server | 使用者自己挑；寄望 registry 的驗證 | 協定方沒有新說法。Steinberger 的例子顯示相鄰的問題：冒名套件、沒 pin 的依賴、被找到出口的沙箱 |

2026-12-24 的現況（官方文件，未實測）：

- **連線**：無狀態已寫進 2026-07-28 版規格，不再有 `initialize` 握手與協定層的 session（[changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)）。
- **找 server**：server discovery 改成獨立擴充 [MCP Server Cards](https://modelcontextprotocol.io/seps/2127-mcp-server-cards)，目前是 Beta；網域可在 `/.well-known/ai-catalog.json` 列出自己的 Server Card。官方 registry 已上線但[仍是 preview](https://modelcontextprotocol.io/registry/about)，可能有不相容變更，也不收私有 server。
- **企業授權、介面與 tasks**：企業統一授權（Enterprise-Managed Authorization，即 cross-app access 那條線）與 MCP Apps 已是 Stable 擴充；tasks 移出核心規格，改成輪詢式的擴充，仍是 Beta（[擴充總覽](https://modelcontextprotocol.io/extensions/overview)）。擴充要 client 與 server 都支援才有用，採用前先查 [client 支援表](https://modelcontextprotocol.io/extensions/client-matrix)。

本頁推論：

- 2025 年被當成「協定之後會解」的工具過量問題，2026 年 4 月這場的答案落在 client 與 harness。這和 Murag 當時口頭建議的方向一致，差別是有了現成功能。之後協定方也要分擔：[官方路線圖](https://modelcontextprotocol.io/development/roadmap)已把 progressive discovery 列為工作項目，要定義由 server 端協助的實驗性探索機制（路線圖自稱不是承諾）。
- Murag 的工具數是 2025 年的個人經驗，不能當門檻。Anthropic [現行文件](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool)寫可用工具超過 30–50 個後，Claude 選對工具的能力就會下降，改用 tool search 按需載入則到數千個仍能維持（官方自述，未附測試條件，只針對 Claude）。
- Murag 把 sampling 當成被低估的能力；一年多後協定方的路線圖沒有提它，談 agent 互通時改講 tasks。正式處置後來也定了：2026-07-28 版規格把 [Sampling 標為棄用](https://modelcontextprotocol.io/specification/2026-07-28/client/sampling)，新實作不應採用，官方建議直接接 LLM 供應商的 API。所以 Murag 的分層設想，以及 Casas 的 reverse sampling（若指 MCP Sampling，依上下文推定），都不宜再當新設計的基礎。規範層的其他結果見既有頁 [[MCP-無狀態化-2026-07-28]]，那頁也記錄了無狀態化寫進規範的版本。
- 授權裡的權限提升與最小權限，在這批 2026 年的場次沒有人接著談，本頁無法判斷是否已解。**已被取代（2026-12-24）**：2026-07-28 版[授權規格](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)已有做法，權限不足時 server 回 `insufficient_scope`，client 再申請範圍較大的 token（step-up），並應依最小權限申請 scope（官方規格；用詞是 SHOULD，各 client 是否實作要另查）。

## 檔案加 bash 還是專用工具，看有沒有 sandbox

Qu 的 D0 把一組為各階段量身做的工具換成 sandbox 裡的檔案系統與 bash，他說 eval 分數大約翻倍（閱讀頁提醒模型同時也換了）。Soria Parra 說 CLI 適合能假設有 sandbox 和程式執行環境的本機 agent；沒有 sandbox、需要平台獨立、授權與治理時，MCP 比較合適。

兩場不衝突。D0 正是有 sandbox 的情境，而且 Qu 仍保留少數公司專用工具，對外連線另外走 connections。Soria Parra 的 programmatic tool calling 則是把同一個想法帶回 MCP：讓模型寫程式組合工具，不要一步一步呼叫。

skills 在兩場都被當成領域知識的載體，來源不同：Qu 用排程把重複的查詢蒸餾成 skill，Soria Parra 想讓 server 作者把「工具怎麼用」跟著 server 一起出貨。Murag 在 2025 年用 resources 與 prompts 承接「不經模型決定」的部分，2026 年的兩場談得更多的是 skills 和程式碼。本頁推論：協定的三個 primitive 仍在，但實務上的重心移到「給模型一個能跑程式的環境，再給它領域知識」。這個推論只根據這幾場的篇幅分配，沒有使用量資料。

## 每一場把信任邊界畫在不同地方

| 講者 | 要守的邊界 | 做法 |
|---|---|---|
| Murag | server 的身分，因為 server 握有 token 又能寫入 | 使用者挑 server；自架 registry、核准清單、驗證發行者 |
| Casas | 模型在執行期產生的程式碼 | 視同第三方程式碼，放進 MCP Apps 的 iframe sandbox |
| Steinberger | 誰能對 agent 下指令、agent 讀得到什麼 | 一個 gateway 一位操作者；進群組就開 sandbox；團隊 agent 只知道團隊可知的事（要自己設定，見表後） |
| Qu | agent 執行指令的環境與對外連線 | Vercel Sandbox 與短效 token；演講沒有談威脅模型 |

「團隊 agent 只知道團隊可知的事」不會自動成立。2026-12-24 的 OpenClaw 文件寫，沒開 sandbox 的 agent [預設能讀同一個 gateway 上的所有 session](https://docs.openclaw.ai/gateway/config-tools/sessions-and-subagents)，包括其他 agent 與其他使用者的；要縮小範圍就開 sandbox 或調低 `tools.sessions.visibility`。官方現在容許成員彼此信任的團隊共用一個 gateway，彼此不信任的人則[要分開 gateway](https://docs.openclaw.ai/gateway/security/trust-model)（官方文件，未實測）。

本頁推論：這四條邊界互不替代。驗證過的 server 仍可能回傳被污染的內容；關在 iframe 裡的介面仍能透過訊息通道影響 agent；只聽主人指令的 agent 仍會讀到不可信的網頁。Steinberger 提的 lethal trifecta 是唯一同時看資料、不可信內容與對外通訊三件事的框架，他也承認還沒有完整解法。他半小時內在別人的沙箱找到約五個出口的例子，提醒 sandbox 本身也要被測，不能只當成勾選項。

還有一個跨場的落差：Steinberger 抱怨外部研究者沒照文件的信任模型設定就宣稱不安全；同場投影片列的 135,000+ 個暴露 instance，說明不照文件設定的使用者為數不少。信任模型寫在文件裡，和預設值讓人很難設錯，是兩件事。這是本頁推論。

## 平台賣的是起點，差異來自自己的知識

Qu 做 Eve 的理由是讓後來的人從最後一個心得起步，不必重走五個版本。Steinberger 把 OpenClaw 改成全 plugin，理由之一是讓公司能做自己的版本而不必 fork。他當時規劃的基金會後來已成立，是美國 501(c)(3) 非營利組織並自稱獨立；但[公告](https://openclaw.ai/blog/introducing-openclaw-foundation)也寫明技術決定仍由他做，他在 OpenAI 帶 Claw Labs，OpenAI 又是主要捐助者之一，評估中立性時要一併考慮。Soria Parra 要 server 作者用上協定才有的語意。三者都在提供共用的底層。

講到效果來源，Qu 與 Steinberger 都指向平台以外的東西：Qu 說 D0 好用是因為它知道 Vercel 客戶與 web properties 的關係；Steinberger 說瓶頸仍是思考、品味與說不，並反對一開始就把規格定死的 dark factory。分歧在自動化的程度：Qu 用排程自動產生 skill，沒有談驗證；Steinberger 連 PR 都不願意全自動合併。

## 可以拿來用的順序

1. 先分清楚哪些呼叫每次都要做（應用程式自己呼叫）、哪些交給模型判斷（做成 tool）（Murag）。
2. agent 有 sandbox 時，先試檔案加 bash 加少數專用工具，再決定要不要加更多專用工具（Qu；Soria Parra 對 CLI 的適用條件）。前提是資料層本身命名一致、定義清楚：[Vercel 的文章](https://vercel.com/blog/we-removed-80-percent-of-our-agents-tools)說 D0 能這樣做，只因 semantic layer 原本就是好文件；滿是舊命名與沒記錄的 join 時，直接給檔案存取只會更快得到錯的查詢（廠商經驗，這個前提沒有對照數據）。
3. 接多個 MCP server 時，在 client 做工具搜尋與延後載入，不要把定義全放進 context（Soria Parra；Murag 當年的建議）。
4. 多步驟的工具組合交給程式執行環境，回傳型別靠 structured output（Soria Parra）。
5. 自己寫 server 時照任務設計工具，不照 REST endpoint 一對一轉；server 改版時重跑 tool-use eval（Soria Parra、Murag）。
6. 把重複成功的查詢定期整理成 skill，並自己補上驗證與淘汰，Qu 的演講沒有這一段。
7. 要顯示模型產生的介面，先用宣告式描述配既有元件；要在執行期產生程式碼，就放進有 sandbox 的交付機制（Casas）。
8. 上線前寫下信任模型：誰能下指令、agent 讀得到什麼、能對外送什麼。收到安全通報時要求對方指出跨越了哪條邊界（Steinberger）。

這是本頁依五場整理的建議順序，未經實測。

## 相鄰主題

同一批的其他綜合頁：skill 怎麼寫、怎麼載入見 [[AI-Engineer-演講精華-skill-與-Claude-Code-的設計]]，可接 Soria Parra 的 skills over MCP 與 Qu 的 skill 蒸餾；agent 的基本構造與評估見 [[AI-Engineer-演講精華-agent-的建構原則與評估]]，Murag 引用的 augmented LLM 屬於那一條線；長時間執行與 harness 的取捨見 [[AI-Engineer-演講精華-harness-engineering-與長時-agent]]。

既有頁：[[Owen-Kephart-用-eve-打造公司共用的-Slack-agent]] 補上 Qu 沒展開的憑證與核准細節；[[OpenClaw-與-Hermes-Agent-比較]] 與 [[OpenClaw-與-Hermes-的實地使用心得]] 分別是 OpenClaw 的官方能力與使用者證詞，可和 Steinberger 的自述對照；sandbox 與憑證放哪裡的另一組四場對照見 [[AI-Engineer-演講精華-隔離-coding-agent-與自架推論]]。
