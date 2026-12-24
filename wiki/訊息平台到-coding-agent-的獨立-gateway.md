---
title: 訊息平台到 coding agent 的獨立 gateway
description: 不綁 Hermes／OpenClaw 的訊息橋接工具盤點：cc-connect、ccgram 與各家官方 channel，依綁定緊密度分三層
created: 2026-09-23
updated: 2026-12-24
verified: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
  - automation
---

2026-09-23 回答「有沒有像 Hermes gateway 那樣、但獨立不綁在 Hermes 內的東西」的 Query 回存。星數、授權、最後 push 為 GitHub API 當日查得（OpenAB 與 Switch 兩列為 2026-12-24 查得）；功能描述經 README 或官方文件複核，WebSearch 摘要未複核的不列。**強度**：目錄層事實「高」；未實測任何一套。

**一句話**：Hermes 與 OpenClaw 的 gateway 是「gateway 內含 agent runtime」；獨立 gateway 是「gateway 外接既有 CLI agent」。多 agent 通吃的是 cc-connect（2026-12-24 補：另有 OpenAB 與 Switch，見第一層表格）；已用 tmux／herdr 跑 agent 的人零改動可接 ccgram（**「零改動」已被取代（2026-12-24）**：要先裝 hook，herdr 下還要重啟既有 agent，見「第二層」）；各家官方 channel 只綁自家。

## 三層盤點

### 第一層：獨立、多 agent 通吃

| 工具 | 星數／授權／最後 push | 平台 | 後端 agent | 備註 |
|---|---|---|---|---|
| [cc-connect](https://github.com/chenhg5/cc-connect)（Go） | 約 15.6k／**無 LICENSE 檔**／2026-09-22 | 13 個：Telegram、Slack、Discord、Matrix、LINE、Feishu、DingTalk、WeCom、QQ 等，多數 long polling 免公網 IP | Claude Code、Codex、OpenCode、Copilot、Gemini CLI、Kimi CLI、任何 ACP 相容 agent（README 支援矩陣） | README 大半是中國 API 中繼商贊助廣告；「Pi」在矩陣標為「Cursor Background Agent」，語意待確認 |
| [OpenAB（openabdev）](https://github.com/openabdev/openab)（Open Agent Broker，Rust） | 約 890／MIT／2026-12-23 | Discord、Slack；Telegram、LINE 走 gateway adapter，[Telegram 要有公開 HTTPS 網址收 webhook](https://github.com/openabdev/openab/blob/main/docs/telegram.md) | 經 ACP 接 Claude Code、Codex、Antigravity、OpenCode、Cursor、Pi 等，Claude Code 與 Codex 要靠 adapter | 在意 cc-connect 沒有 LICENSE 檔時的替代選項。會自動回覆 agent 的權限請求；Discord／Slack 的 [`allowed_users` 留空等於不限使用者](https://github.com/openabdev/openab/blob/main/docs/discord.md)，Telegram 內建模式則預設全擋。官方文件一手，未實測 |
| [Switch](https://github.com/sandbox-quantum/switch)（SandboxAQ） | 約 5.5k／Apache 2.0 加 Commons Clause（不可販售，非一般開源授權）／2026-12-24 | Slack、Teams、Discord、Telegram、Mattermost；除 Teams 外可不靠公開網址連線 | [Claude Code、Codex、OpenCode、Cursor、Antigravity](https://docs.switchagents.ai/switch-rooms/getting-started/set-up-agent-providers.md)，用自己帳號登入的 CLI，跑在本機、遠端主機或 Switch Cloud（beta） | 適合團隊在頻道共用多家 agent；[Telegram 不能私訊 agent](https://docs.switchagents.ai/switch-rooms/deploy/messaging-apps/telegram.md)，一對一要另建只有自己和 bot 的群組。要多跑 Switch server，桌面版 Console 遙測預設開啟。官方文件一手，未實測 |
| OpenClaw Gateway | 隨 OpenClaw | OpenClaw 全部通道 | `agentRuntime.id` 可設 `openclaw`（預設，pi SDK 為底）、`codex`、`claude-cli`；`pi` 為舊別名。**已被取代（2026-12-24）**：內建 `openclaw` runtime [不再依賴外部 agent framework](https://github.com/openclaw/openclaw/blob/main/contributing/agent-runtime-architecture.md)；未設定時是 `auto`，啟用 `codex` plugin 後 OpenAI 官方端點的模型會自動走 Codex，沒有 plugin 認領才用 `openclaw`。要走 Claude Code 須在 model 或 provider 層明設 `claude-cli`，[設在整個 agent 層級會被忽略](https://github.com/openclaw/openclaw/blob/main/docs/concepts/agent-runtimes.md)（官方文件一手，未實測） | 不能單獨裝，但可拿它前置 Claude Code／Codex；信任域設計見 [[OpenClaw-與-Hermes-Agent-比較]] |
| [claw-orchestrator](https://github.com/Enderfga/claw-orchestrator) | 約 589／MIT／2026-10-11（2026-10-13 更新） | 非訊息 gateway | Claude Code、Codex、Antigravity（agy）、Grok Build、OpenCode、Cursor、任意 ACP agent、A2A agent 與自訂 CLI 統一 runtime（Cursor 自 2026-08-22 退為 legacy engine，不在文件支援清單——**已被取代（2026-11-30）：**Cursor 已回到 [README](https://github.com/Enderfga/claw-orchestrator/blob/main/README.md) 的 engine 清單與相容表，ACP agent、A2A agent 與自訂 CLI 亦列於該表，未實測；Cursor 另可作 MCP host 接 clawo-mcp——依 [README](https://github.com/Enderfga/claw-orchestrator/blob/main/README.md) 與 commit／CHANGELOG 一手，未實測；2026-10-13 修正原誤列 Cursor 為 engine、漏列 Grok Build），對外 OpenAI 相容端點、MCP server、ACP agent | 是「gateway 底下那層」，不是 gateway 本身 |

**勿依賴**：OpenACP（Open-ACP/OpenACP）在搜尋結果常出現，2026-09-23 主 repo 已 404，只剩 2026-04 的 Telegram／Signal／WhatsApp／Mattermost adapter 殘件。

**用 ACP 派工給 agy 的坑**：Claude Code、Codex 只能經 adapter 當被驅動的一方，要讓 Claude Code 派工給別家 agent，可以用 Bash 呼叫 headless 前端 [acpx](https://github.com/openclaw/acpx)。它內建的 `antigravity` profile 執行的是要另外下載、另外登入的 `agy_acp_server`，只裝 agy 會找不到執行檔；要用本機的 agy，在 `~/.acpx/config.json` 寫 `{ "agents": { "antigravity": { "argv": ["agy", "acp"] } } }` 覆寫（[acpx 說明](https://github.com/openclaw/acpx/blob/main/agents/Antigravity.md)與原始碼一手，未實測）。

### 第二層：Telegram 對終端多工器的橋，agent 不限

- [ccgram](https://github.com/alexei-led/ccgram)（Python 3.14+，MIT，約 269 星，2026-09-14）：一個 Telegram topic 對應一個 tmux 視窗、**herdr** session 或 agterm session；監看終端輸出並送鍵，故 Claude Code、Codex、Gemini、pi、純 shell 皆可。herdr 模式需先 `herdr integration install`。與 [[Herdr-使用方法]] 的環境直接相容。但不是零改動：裝完 integration 後，已在跑的 agent 要重啟才有 session 身分，還要設 `CCGRAM_MULTIPLEXER=herdr` 並執行 `ccgram hook --install`（[README](https://github.com/alexei-led/ccgram/blob/main/README.md)）。另外，從 Telegram 開新 session [預設是 YOLO 模式](https://github.com/alexei-led/ccgram/blob/main/docs/providers.md)，Claude Code 會帶 `--dangerously-skip-permissions`、Codex 會關掉核准與沙箱；要保留核准，單次用 `claude:safe …`，或全域設 `CCGRAM_DEFAULT_MODE=normal`（官方文件一手，未實測）。
- [ccbot](https://github.com/six-ddc/ccbot)（MIT，約 274 星，2026-07-08）：同路線，只做 Claude Code 與 tmux。

### 第三層：綁單一 agent

- **Claude Code Channels**（官方，research preview；四家裡唯一把「第三方聊天平台推進本機 session」做成官方功能的）：Telegram、Discord、iMessage 三個 plugin，需 Bun；`claude --channels plugin:telegram@claude-plugins-official` 啟動；配對碼加 sender 白名單；可轉發 permission prompt。Team／Enterprise 需管理員開 `channelsEnabled`。另有 Remote Control 從 claude.ai 或手機 app 接本機 session。
- **pi**：[pi-messenger-bridge](https://github.com/tintinweb/pi-messenger-bridge)（MIT，約 74 星，2026-05-09 後未動；Telegram、WhatsApp、Slack、Discord、Matrix）、[pi-chat](https://github.com/earendil-works/pi-chat)（官方組織，Apache-2.0，約 401 星，2026-06-05；Discord／Telegram 各頻道一個 Gondolin micro-VM）、pi-telegram、TelePi。
- **Codex**（2026-09-23 補查）：**沒有對應 Claude Code Channels 的官方功能**。官方兩條路都不是「第三方平台推進本機 CLI session」：Codex Remote 是 ChatGPT 手機 app 掃 QR 碼配對桌機（手機端文件寫的是 ChatGPT 桌面 app、明言不能從 CLI 設定；但 CLI 另有 experimental 的 `codex remote-control`／`start`／`pair`，可在無桌面 app 的主機起 app-server daemon 並印手動配對碼——命令 2026-05 加入、`pair` 2026-06 加入，已載於[官方 CLI 命令參考](https://learn.chatgpt.com/docs/developer-commands?surface=cli)，與[手機端文件](https://learn.chatgpt.com/codex/remote-connections)彼此不一致；官方文件與 openai/codex 原始碼一手，純 CLI 主機能否被手機端實際配對未實測，2026-10-13 補查。**已被取代（2026-12-24）**：純 CLI 主機可以配對但不可靠——有使用者讓 [Ubuntu CLI 主機接上 iOS 版](https://github.com/openai/codex/issues/38115)，卻遇到斷線與手機端看不到後續對話；Android 端 2026-11 有[接 Linux CLI 主機配對失敗](https://github.com/openai/codex/issues/60348)的回報，但[同樣的失敗也出現在 Windows 與 macOS 主機](https://github.com/openai/codex/issues/56600)，部分人更新 app 後恢復。以上是 issue 內的個別使用者回報，官方文件仍只列 macOS 與 Windows 桌面 app 為主機），可開任務、核准指令、看 diff；Codex in Slack／Linear 是 `@Codex` 開雲端 chat，不碰本機。**Slack 部分已被取代（2026-12-24）**：Slack 改為提及 `@ChatGPT`，由 workspace 管理員安裝；repo 工作要另開 Codex Cloud 委派，並使用已發佈、與 workspace 共享的環境，個人環境不適用（[官方文件](https://learn.chatgpt.com/docs/third-party/slack.md)一手）。[Linear](https://learn.chatgpt.com/docs/third-party/linear.md) 仍用 `@Codex` 或指派 issue，兩者都仍在雲端執行。社群橋全為個位數星：OpenAB（openai/codex 討論 #13144，2026-02，每則訊息跑 `codex exec resume --last`）、codex-telegram-bridge（MIT，4 星，走 `codex app-server` 共用後端，2026-05 後未動）、telegram-codex-bridge（1 星）。要接 Codex 實務上仍是第一、二層的 cc-connect 或 ccgram，兩者都明列支援 Codex。**「全為個位數星」已被取代（2026-12-24）**：討論 #13144 的 OpenAB 是 [xx025/openab](https://github.com/xx025/openab)（47 星，2026-09 後未動），與第一層表格的 openabdev/openab 同名但不同專案；只接 Codex 且仍在更新的有 [InDreamer/telegram-codex-bridge](https://github.com/InDreamer/telegram-codex-bridge)（MIT，26 星）。規模都小，第一、二層工具仍是較穩的選擇（星數為 GitHub API 當日值，未實測）。

## 判讀

三層的差別是「誰持有 session」：第一層由 gateway 起 agent；第二層 session 在你的多工器裡，gateway 只是看得到、按得到；第三層 session 在 agent 自己的 process 裡，channel 是它的 plugin。要「換 agent 不換 gateway」選第一或第二層；要最少元件、且只用一家 agent，第三層官方方案最省事。

## 2026-12-01 補：能不能少一個系統

以「一個工具同時取代聊天入口與 coding agent 管理、沿用本機登入」為標準的 deep-research 回存。**結論：未查到明確勝過「Hermes＋Herdr」的候選**（綜合推論，中強度；全部未實測）。

- [Paseo](https://github.com/getpaseo/paseo)（Apache-2.0，桌面與 iOS／Android）：管 Claude Code、Codex、agy，relay 在新安裝預設關閉；最接近取代 Herdr，但多一個 daemon，文件載明預設 Full access（3-0，廠商自述）。**「預設 Full access」已被取代（2026-12-24）**：這只適用於 [agy](https://github.com/getpaseo/paseo/blob/main/public-docs/providers/antigravity.md) 等個別 provider；[Claude Code 預設 `auto`、Codex 預設 `auto-review`](https://github.com/getpaseo/paseo/blob/main/packages/protocol/src/provider-manifest.ts)（官方原始碼一手，未實測）。
  - 加上 [Paseo Hub](https://github.com/getpaseo/paseo/blob/main/public-docs/hub/index.md)（獨立服務，Apache-2.0，可自架）後，也能覆蓋部分聊天入口與排程：在 Slack 頻道或 Discord 提及 bot，就會在自己機器上開 agent 並回覆原處，[同一討論串預設接續同一個 session](https://github.com/getpaseo/paseo/blob/main/public-docs/hub/triggers/index.md)。它是目前最貼近「一個工具取代兩者」的組合，但沒有 Telegram，[Slack 私訊也不會觸發](https://github.com/getpaseo/paseo/blob/main/public-docs/hub/triggers/slack.md)，還要多跑一個 Hub。
  - 啟用 Hub 前要自己收緊權限：儀表板的觸發對象預設是所有人，官方範例又多用 `full-access`。自架的 Slack（Socket Mode）與 Discord 不需公開網址；[託管版](https://paseo.sh/hub)免費方案每月限 50 次執行（官方文件一手，未實測，2026-12-24）。
- [Codync](https://github.com/leepokai/Codync)（Apache-2.0，iPhone／Android／桌面）：Claude Code 與 Codex 走 ACP adapter，不是直接跑使用者裝的 CLI（3-0，repo 靜態檢視）。
- [Claude Code Remote Control](https://code.claude.com/docs/en/remote-control)：手機操控本機 session；Team／Enterprise 預設關閉，須 Owner 啟用，訊息與工具活動存於 Anthropic 伺服器（3-0，官方文件）。
- Omnara 現為 managed agent 平台，不再是同類候選（3-0，repo）。
- Hermes 內建 [claude-code](https://github.com/NousResearch/hermes-agent/blob/main/skills/autonomous-ai-agents/claude-code/SKILL.md) 與 [codex](https://github.com/NousResearch/hermes-agent/blob/main/skills/autonomous-ai-agents/codex/SKILL.md) skill，以 `claude -p`、`codex exec` 派工，前提是 CLI 在它能執行指令的機器上；codex skill 記載從 gateway 呼叫時沙箱可能失敗，並建議改 `danger-full-access`（官方 repo 直讀，未經投票）。
- Herdr app 有手機版，但與 TUI 不共用 session，見 [[Herdr-使用方法]]。

**勿引用**（整條 0-3 否決）：「Paseo README 無 Windows／排程說明，不足以取代 Hermes」「Paseo 清單未列 agy 或 Hermes、不儲存也不傳送供應商 API key」。Happy、OpenMausBot、Orca、Conductor、Vibe Kanban 這輪沒有通過查證的主張，不代表不合格。

## 關聯

- [[Hermes-Agent]]——本頁起點：Hermes 的 messaging gateway 是內含 runtime 的設計，本頁列的是把 gateway 拆出來的替代品。
- [[OpenClaw-與-Hermes-Agent-比較]]——OpenClaw Gateway 的信任域設計在該頁；本頁補它可前置 Claude Code／Codex 的設定事實。
- [[四套-coding-agent-能力差異對照]]——四家 client 型態與 headless 入口在該頁；本頁第二、三層的橋都建在那些入口上。
- [[Herdr-使用方法]]——ccgram 的 herdr 模式對應的本機環境。
- [[Grok-Bot-與-OpenBot-搭配既有-coding-agent]]——對照：常駐 agent 產品不直接接管本機 CLI session，本頁的橋接才是那個用途。
