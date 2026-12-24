---
title: Grok Bot 與 OpenBot 搭配既有 coding agent
description: 常駐 agent 產品 Grok Bot 與 OpenBot（OpenDots 已併入）的用法、接 Claude Code／Codex 的介面與訂閱條款邊界
created: 2026-12-01
updated: 2026-12-24
verified: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - coding-agent
  - llm-pricing
---

2026-12-01 deep-research 回存，另以官方文件與 clone 下來的 repo 補查。**強度**：未另註者為官方文件或 repo 一手直讀；全部未安裝、未登入實測，安全與隔離均為廠商自述。「未見」只限讀過的頁面。

**一句話**：OpenDots 已停止維護、併入 OpenBot 成為外觀 skin，所以實際只剩兩個產品；兩者都不會直接接管本機的 Claude Code／Codex session，要靠 API、AG-UI 或 webhook 銜接。Grok Bot harness 工程師對 coordinator 與 worker 架構、subscriptions 與 shim 的說明見 [[Jediah-Katz-模型吃掉寫碼技巧後-harness-還剩什麼]]。

同名專案很多：本頁 OpenBot 指 [CopilotKit/OpenBot](https://github.com/CopilotKit/OpenBot)，不是 openbot-hub/openbot（原名 nightly-labs/openbot，兩者差異見下節「同名的 openbot-hub/openbot」）；OpenDots 指 [CopilotKit/OpenDots](https://github.com/CopilotKit/OpenDots)。

## 用法

| | Grok Bot | OpenBot（含 OpenDots skin） |
|---|---|---|
| 性質 | 託管服務，Bot 在 SpaceXSI 的[雲端電腦](https://docs.grok.com/grok-bot/security/bot-computers)執行；帳號與舊方案沿用 Grok Build，也就是原本的 Cursor（Slack app 仍標示 [Build (fka Cursor)](https://docs.grok.com/build/agents-window/integrations/slack)） | 可自架模板，Bot 電腦是容器 |
| 資格／授權 | The X Subscription Premium／Super／Ultra，或符合資格的舊制 Grok Build（原 Cursor）、SuperGrok 等（[FAQ](https://docs.grok.com/grok-bot/faq)）。新客最低要 Premium 每月 $30，Super $100、Ultra $200，$8 的 Plus 不含（[官方價目](https://docs.grok.com/x-subscription/pricing)，未含稅）；Bot 用量與 Grok、Grok Build 共用每週額度，會吃掉寫程式的份 | 模板 MIT；必要的 CopilotKit Intelligence 另行授權，個人筆電免費 |
| 安裝 | macOS／Windows／Linux 桌面 app、iOS、Android；讀過的頁面未提 WSL | Mac／Windows x64 安裝檔；原始碼可在 WSL2 Ubuntu 跑（Docker＋Bun）。官方的 WSL2 步驟只用 CopilotKit 託管的 Intelligence 專案[驗證過](https://github.com/CopilotKit/OpenBot#on-windows)，對話會存在託管服務；本機版 Intelligence 只正式支援 macOS，安裝程式雖接受 Linux，但[官方未驗證](https://docs.copilotkit.ai/intelligence/self-hosting-local) |
| 模型 | 系統自選，使用者不能指定 | 自選供應商或 OpenAI-compatible endpoint |
| OpenDots | 無關 | [README](https://github.com/CopilotKit/OpenDots) 標 no longer maintained；改在 Settings → Skin 選 OpenDots，Spaces 等無對應後端的功能不包含 |

## 接 Claude Code／Codex

- **Grok Bot → 外部**：遠端 MCP（HTTP／SSE）、stdio MCP（跑在雲端電腦，不是本機）；文件載明的 coding 派工對象是 [Grok Build cloud agents](https://docs.grok.com/grok-bot/how-grok-bot-works)（原 Cursor Cloud Agents）。讀過的頁面未提 Claude Code 或 Codex。本機執行預設逐次詢問，官方建議無特定需求就選 Never allow（[approvals](https://docs.grok.com/grok-bot/approvals-security-and-privacy)）。
- **外部 → Grok Bot**：routine 可由 webhook 觸發（POST＋Bearer key）；200 只代表已接受（[routine triggers](https://docs.grok.com/grok-bot/routine-triggers)）。未查到直接送 prompt 給 Bot 的 API，也未查到它當 MCP server。
- **OpenBot → 外部**：任何 AG-UI endpoint 可註冊成 Bot，私有位址要列入 `AGENT_ENDPOINT_ALLOWED_HOSTS`。
- **本機 Claude Code／Codex 資料 → OpenBot**：OpenBot Desktop 可在 Settings → Computer → Coding agents 開啟同步，把 Claude Code、Codex、Cursor 近 30 天的對話、指示、memory、skills 與 app 設定送到 OpenBot server，之後每小時補新內容。這是單向複製資料，不能操作本機 session；對話裡出現過的金鑰與密碼會一起送出，關掉同步後已送出的仍留在 server，只適合信任的 server（[官方文件](https://github.com/CopilotKit/OpenBot/blob/main/docs/using-openbot.md)一手，未實測）。
- **外部 → OpenBot**：REST API `/api/v2`，以 API key 當 Bearer，key 代表建立者本人。Claude Code／Codex 用腳本呼叫它是推論，未實測。
- **誤區**：OpenBot 的 Claude Agent SDK harness 內含 Claude Code CLI，但 Bash、Read、Agent 等內建工具已被關掉（repo CHANGELOG），不等於在 OpenBot 裡用 Claude Code。**已被取代（2026-12-24）**：「不等於」的結論不變，但 `Read` 沒有全關，只能開 Claude Code 自己存檔的工具結果，另保留 `ToolSearch`；shell、改檔、web search、subagent 仍全關。這個 harness 也有官方映像可自己跑再接入，此時只收 `ANTHROPIC_API_KEY`，用 Claude 訂閱的 token 會拒絕啟動（[官方文件](https://github.com/CopilotKit/OpenBot/blob/main/docs/agent-frameworks.md#reference-connected-harness)一手，未實測）。

## 訂閱能不能用

| 訂閱 | OpenBot 技術上 | 條款 |
|---|---|---|
| ChatGPT | Desktop 走官方 Sign in with ChatGPT plan usage；自架 server 登入則走 LangGraph harness 的 `chatgpt.com/backend-api/codex`。**已被取代（2026-12-24）**：1.2.25 起自架也由 OpenBot server 直接呼叫 ChatGPT 方案（仍以 `CHATGPT_AUTH_FILE` 指定登入檔），server 讀不到該檔時才退回 LangGraph harness（[設定文件](https://github.com/CopilotKit/OpenBot/blob/main/docs/configuration.md)，未實測） | [OpenAI 文件](https://developers.openai.com/siwc/token-sharing-open-source)明列開源、本機架設 app 可請求使用方案額度；付費或遠端託管 app 要另填表。文件未寫合格方案；自架 server 的路徑是否在涵蓋內未確認 |
| Claude | `CLAUDE_CODE_OAUTH_TOKEN`（`claude setup-token`） | [法務頁](https://code.claude.com/docs/en/legal-and-compliance)不允許第三方開發者以 Free／Pro／Max／Ultra 憑證轉送請求，OAuth 供 Claude Code 與原生應用的一般使用；個人自架未明文處理。視為不放行，用 API key |
| Google AI Pro | 不行，只收 AI Studio API key，Google 登入已退場 | 不適用 |
| SuperGrok | xAI 登入可用，文件只說 account entitlements 仍適用 | 未查到明文 |

多人共用時，訂閱不能當團隊的 AI：1.2.25 起，超過一個人的 OpenBot 上，Claude、ChatGPT 或 Grok 登入只供登入者本人的對話使用，其他人要等管理員接上 API key 才能跑 Bot；Desktop 與個人版不受影響（[CHANGELOG](https://github.com/CopilotKit/OpenBot/blob/main/CHANGELOG.md)，官方一手、未實測）。

## 互相使用

Grok Bot 與 OpenBot **沒有查到官方的即時整合**，但可以單向搬家：CopilotKit 版在 Settings → Import 提供一段提示，貼給每個 Grok Bot，由它自己寫出 JSON 檔再上傳，內容含指示、記憶、skills 與 routines（[CHANGELOG](https://github.com/CopilotKit/OpenBot/blob/main/CHANGELOG.md) 與[匯入畫面原始碼](https://github.com/CopilotKit/OpenBot/blob/main/app/src/components/imports/sources/grok-bot.tsx)，未實測）。檔案由 Bot 自己寫，可能漏項，匯入後要核對。openbot-hub 版也有[類似的匯入](https://github.com/openbot-hub/openbot#import-agents-from-grok-bot)，不含聊天紀錄。

以下互相呼叫的做法皆為推論、未實測：OpenBot 寫腳本打 Grok Bot 的 routine webhook；Grok Bot 打 OpenBot REST API（需公開可達位址）；兩邊接同一個遠端 MCP server 共享資料。共通協定是 MCP（兩邊都當 client），AG-UI 只有 OpenBot 側。

## 同名的 openbot-hub/openbot

2026-12-02 補，依兩 repo 的 README 與 GitHub 中繼資料直讀，未安裝實測。兩者同在 2026-08 建立、同名，但定位相反。openbot-hub/openbot 原名 nightly-labs/openbot，2026-12-14 [搬到 openbot-hub](https://github.com/openbot-hub/openbot/commit/51913ac6)，舊網址會自動轉址，Docker 映像改為 `ghcr.io/openbot-hub/openbot`。

| | [openbot-hub/openbot](https://github.com/openbot-hub/openbot) | CopilotKit/OpenBot |
|---|---|---|
| 定位 | local-first 桌面 app，把本機現成的 coding agent CLI 變成常駐「隊友」 | 可自架的團隊 AI 工作區平台，主打企業治理 |
| agent 來源 | 直接驅動本機 Codex App Server 與 Claude Code，其餘（[Grok CLI](https://github.com/openbot-hub/openbot/blob/main/src/backend/grok-client.ts)、OpenCode、Gemini 經 Antigravity CLI、Cursor、Cline、Kimi、Devin、Copilot CLI、Mistral Vibe、Hermes）走 [[Agent-Client-Protocol]] | 內建 Bot 跑在 OpenBot server；外部 agent 以 AG-UI endpoint 接入 |
| 認證 | 沿用各 CLI 自己的登入與方案 | 自備模型供應商金鑰或 OpenAI-compatible endpoint |
| 權限 | agent 以 `danger-full-access`＋`approvalPolicy: never` 執行，首次同意後不逐次確認。**已被取代（2026-12-24）**：不逐次確認只是預設的 Full access；每個 agent 可在 Permissions 改成 Workspace only 或 Ask first，可選項依供應商與作業系統而定（[README](https://github.com/openbot-hub/openbot)）。Workspace only 只限制寫入，[仍可讀檔、跑指令與連網](https://github.com/openbot-hub/openbot/blob/main/docs/openbot-mcp.md)。官方文件一手，未實測 | 工具權限、action policy、approval、audit 在 API 層強制 |
| 協作 | agent 間訊息、檔案傳遞、共享頻道、FIFO 佇列；可選帳號與團隊共享 | 公司登入、角色、多前端（web、行動、Slack、Teams 部分為 early access） |
| 部署 | macOS／Windows x64／Linux AppImage；另有 headless server、Docker、Nix | 桌面 app（內含 Docker 後端）；團隊用 Kubernetes Helm |
| 授權 | PolyForm Noncommercial 1.0.0，README 自稱非自由軟體 | 模板 MIT；必要的 CopilotKit Intelligence 另行授權 |

選擇判準：要在本機同時管多個 Claude Code／Codex session、沿用訂閱登入，openbot-hub 版較接近；要團隊治理、審批與自架基礎設施，才是 CopilotKit 版。openbot-hub 版直接呼叫官方 CLI，所以訂閱條款問題比 CopilotKit 版走 OAuth token 的路徑小；這是推論，未逐家核對條款。風險較小不等於已放行：Claude [法務頁](https://code.claude.com/docs/en/legal-and-compliance)不禁止使用者以自己的訂閱登入未修改的 Claude Code，但該專案[自評](https://github.com/openbot-hub/openbot/blob/main/docs/provider-terms.md) Claude 訂閱在自己電腦上自用是「不明確」，讓團隊成員用你主機上的 Claude agent 是「高」，並說 Anthropic 沒有向它確認過允許（專案自述，非法律意見），所以團隊共用時改用 API key。

要讓 Claude Code／Codex 反過來派工給常駐 agent，openbot-hub 版內建預設關閉的 [MCP server](https://github.com/openbot-hub/openbot/blob/main/docs/openbot-mcp.md)：在 Server Settings → MCP access 建立限定範圍的 key 後，外部 client 可用 Streamable HTTP 或 stdio 指派工作、讀結果、管理 routine。範圍內的呼叫會立即執行、不逐次確認，官方建議給 client 專用且設為 Workspace only 的 agent。文件沒有點名支援哪些 client，用 Claude Code／Codex 接是推論，未實測。

## 第三方使用心得

2026-12-02 查 HN（以 Algolia API 讀原文）、評測部落格、Product Hunt 與兩個 repo 的 GitHub issues。**強度**：長期實際使用只找到一篇，其餘都是讀 README 的分析。

- **openbot-hub 版（當時名為 nightly-labs）**：[bitdoze 評測](https://www.bitdoze.com/openbot-review/)（2026-11-27）作者在 M4 Pro Mac 用了一個多月，30 天 220 個 session，結論是推薦。優點是換模型仍保留 agent 資料夾與歷史、可接多家供應商、手機與 web 都能存取、有用量頁。作者最不滿意資源用量：每個 agent 都另開 CLI 程序與瀏覽器分頁，但作者沒有自測 RAM／CPU，數字引自 changelog。作者建議訂閱登入只用在自己使用的 agent，團隊共用的改用 API key。**單一作者經驗，頁面含推薦連結。**
- openbot-hub 版的 issue／PR 編號已超過 21000；近兩天的回報多是行動 app、排程重複送出、訊息卡住等 bug，可見仍在快速變動。
- **CopilotKit 版**：讀過的三篇評測都沒有實際安裝紀錄，其中 andrew.ooo 自述由 AI agent 營運，hysenlabs 自述由 AI 輔助撰寫。共同結論是它仍屬 alpha／beta 模板，適合在閒置機器上試，不適合多人正式部署；沒有 CopilotKit Intelligence 就無法啟動。Product Hunt 發佈頁與 HN Show HN 都沒有使用者心得；GitHub 留言最多的 issue 是 CI 自動回報，不是使用者回饋。
- **勿引用**：搜尋摘要說 Product Hunt 有使用者因 Grok Bot 故障改用 OpenBot，回讀發佈頁沒有這則留言。摘要也說有 issue 指出 `OPENBOT_DEV_NO_AUTH` 及授權檢查沒被呼叫，讀過的評測頁都沒有這項內容。

## 被查證否決的主張

- 「個人取得 Grok Bot 的途徑為任一付費 Cursor 方案、連結個人 SuperGrok 或 Grok Business 席位」：0-3 否決，**勿引用**；漏了 The X Subscription 且沒分新舊制（原因為推測）。

## 關聯

- [[ChatGPT-dot-與-Grok-Bot-的互通管道]]——延伸：Grok Bot 與 OpenAI dot 之間怎麼傳話；該頁另列出 webhook 以外的 routine trigger（Slack、Bot email、GitHub 等）與 MCP transport 細節。
- [[常駐-Agent-的語音與系統入口]]——延伸：Grok Bot 在 iPhone 上的 Siri 捷徑、Action Button 通話與操作手機 app 的限制，與 dot、Muse 對照。
- [[訊息平台到-coding-agent-的獨立-gateway]]——若目的只是從手機叫本機 Claude Code／Codex，該頁的橋接工具比本頁兩者更直接。
- [[LLM-方案定價與-coding-agent-比較]]——訂閱額度給第三方工具用的全貌；本頁只處理 OpenBot 一例。
- [[OpenClaw-與-Hermes-Agent-比較]]——同屬常駐 agent；該頁是自架 personal agent，本頁是雲端託管與團隊平台。
