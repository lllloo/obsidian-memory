---
title: Hermes Agent
description: Nous Research 開源的自我進化 AI agent：學習迴路自動生成並改良 skill，跨 session 累積記憶與使用者模型
created: 2026-07-08
updated: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - agent-framework
  - skill
  - mcp
  - automation
---

# Hermes Agent

Nous Research 開源、MIT 授權的**自我進化 AI agent**，標語 *The agent that grows with you*。定位為 coding／personal agent，與 Claude Code、OpenClaw 同類，但差異化主打**內建學習迴路**：記憶與 skill 是會複利成長的資產，而非每次從零開始。原始資料見 [[Hermes-Agent-NousResearch]]。

> 這套哲學與本 vault 背後的 [[LLM-Wiki-知識管理模式]] 不只是「同源」，而是**同一套官方 skill**：Hermes 內建的 `llm-wiki` skill（2026-10-29 起改為官方選裝、不再預設載入，見下表）直接聲明採用 Karpathy 的 LLM Wiki pattern，與本 vault 的三層架構一一對應——證明這套方法論已被獨立產品化，不是本 vault 的孤例。差別在 Hermes 另外疊了一條獨立複利軸：`llm-wiki`（陳述性知識，是什麼）之外，還有自主 **skill 庫**複利程序性知識（怎麼做），兩軸互補、各自演進。

## 核心差異：學習迴路（Learning Loop）

一般 agent 每個 session 從零開始；Hermes 讓經驗沉澱下來：

| 機制 | 作用 |
|---|---|
| 有界核心記憶（Bounded core memory） | `MEMORY.md`／`USER.md`，各 2,200／1,375 字元上限（官方文件快照值，隨版本可變；出處 [[Hermes-Agent-NousResearch]]），session 開始一次性注入、中途絕不改變（保留 prefix cache）；寫爆時**不自動摘要精簡，直接報錯**，逼 agent 自己合併/刪除過時條目 |
| Autonomous skill creation | 完成複雜任務（5+ 次工具呼叫）成功、解決錯誤、使用者糾正、或發現非顯而易見流程時觸發，自動把流程萃取成可重用 skill；預設免人工核准即可寫入（可改成逐筆審核，見下方「Skill 治理」）。**已被取代（2026-10-13）**：「5+ 次工具呼叫」為 2026-07 快照時官方 system prompt 的措辭，現已移除——官方 [`agent/prompt_builder.py`](https://github.com/NousResearch/hermes-agent/blob/main/agent/prompt_builder.py) 註解載明該句在訂閱制 OAuth 憑證下會觸發 Anthropic 伺服端內容過濾、以計費樣貌的 HTTP 400 浮現，現行 prompt 只寫「When you work out a non-trivial workflow, record it with skill_manage for future reuse」；官方 [skills.md](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/skills.md) 列的觸發情境為「值得重複的多步驟流程／遇錯後找到可行路徑／使用者糾正」，無數字門檻（一手來源已回讀，未實測；措辭切換的確切 commit／日期未能定位） |
| Skill self-improvement | skill 在使用過程中自我修正 |
| Autonomous Curator | 自主策展人：評分、合併重疊、封存過時、寫每輪報告、保護 pinned skill（2026-11-30 補：**預設只依未使用天數標記過時並封存**，LLM 合併重疊是選用，要設 `curator.consolidate: true` 或單次加 `--consolidate`；pinned 只擋刪除與自動狀態轉換，agent 仍可編輯，要完全擋改寫須用 `hermes curator lock`——官方 [curator.md](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/curator.md) 一手，未實測） |
| `llm-wiki` skill（官方內建；**已被取代（2026-11-09）**：2026-10-29 起移到 `optional-skills/`，仍由官方維護但不再預設載入，需 `hermes skills install` 另行安裝，既有安裝保留——見[移動後位置](https://github.com/NousResearch/hermes-agent/blob/main/optional-skills/research/llm-wiki/SKILL.md)） | **逐字複刻 Karpathy 的 LLM Wiki 模式**（raw/wiki/schema 三層），文件明言「Based on Andrej Karpathy's LLM Wiki pattern」——見 [[LLM-Wiki-知識管理模式]]；另維護 append-only `log.md`（超 500 條按年輪替，與 index 並列導航骨幹），在生態中的治理定位見 [[LLM-Wiki-生態實作比較]] |
| Session search（FTS5） | 所有 session 存進 SQLite `~/.hermes/state.db`，agent 用 `session_search` 工具以 FTS5 全文檢索過往對話做跨 session 回憶（官方 [memory.md](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/memory.md) 一手）；是否經 LLM 摘要兩份官方文件說法相左，見下方更正框 |
| 外接長期知識庫 | 多個 memory provider 外掛（來源快照時 8 個：Honcho、Mem0、Supermemory、ByteRover 等）可選接，提供知識圖譜、語意檢索、自動事實抽取等，對應核心記憶（大腦）之外的圖書館。現行外部 provider 都要先用 `hermes plugins install <名稱>` 從 plugin catalog 安裝，且同時只能啟用一個；ByteRover 與 RetainDB 自 v1.0.0 起改列不受官方支援的 Hermes Labs plugin（[memory-providers.md](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/memory-providers.md)、[v1.0.0 release notes](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.0)，官方一手、未實測） |
| Honcho 使用者建模 | AI-native 的跨 session 使用者模型：採 dialectic 三段推理（Initial Assessment → Self-Audit → Reconciliation），depth 1–3 可調，本質是以鏈式自我批判提升建模品質（依來源落地時的說法，出處 [[Hermes-Agent-NousResearch]]，未重測） |

> ⚠️ **更正**（2026-07-09 deep-research 對抗式驗證）：先前版本描述的「agent 靠週期性 nudge 記憶」與「FTS5 全文檢索過往對話＋LLM 摘要做跨 session 回憶」查無官方文件依據，已被驗證駁回（0–3 票），改以上表「有界核心記憶」的官方逐字描述取代。
>
> **已被取代（2026-10-07）**：上述否決是 verifier 過度否決，兩項主張都有官方一手依據，且寫這條更正時就已存在。官方 README 在 2026-07-09 前的版本（[commit c6c1fd8](https://github.com/NousResearch/hermes-agent/blob/c6c1fd8b6b6828361bc117b532848537904ac562/README.md)）與[現行版](https://github.com/NousResearch/hermes-agent/blob/main/README.md)皆逐字寫「Agent-curated memory with periodic nudges... FTS5 session search with LLM summarization for cross-session recall」；設定另有 `memory.nudge_interval`／`skills.creation_nudge_interval` 控制 nudge 週期；官方 [memory.md](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/memory.md) 有整節講 `session_search`（SQLite `state.db` + FTS5），已補進上表。唯一出入是「LLM 摘要」：README 說有，memory.md 現行寫「Search queries return actual messages from the DB — no LLM summarization」，兩份官方文件互相矛盾，引用時以 memory.md 的「回傳原始訊息」為較具體描述、但仍屬未實測（一手來源已回讀原文）。

其中 **skill 相容 agentskills.io 開放標準**——與本 repo `AGENTS.md` 遵循的同一標準，理論上 skill 可跨 Hermes / Claude Code / Cursor 等工具移植；但「skill 目錄結構與本 vault `.agents/skills` 慣例高度同構」一說同樣查無依據，已被驗證駁回，勿引用。

格式可移植不等於來源可信：v1.1.0（2026-12-23）起 Hermes 不再從 skills.sh 與 ClawHub 搜尋、安裝或更新 skill，已裝的仍可用但不再更新，改用 GitHub 路徑 `hermes skills install owner/repo/path-to-skill`。[官方 PR](https://github.com/NousResearch/hermes-agent/pull/175162) 引用 JFrog 對 skills.sh 上惡意 skill 的報告，並說明排除 ClawHub 是目錄政策決定、不代表它與該事件有關。同版新增撤銷清單，列入的 skill 即使已安裝也拒絕載入；官方提醒若曾執行過，應視該電腦已遭入侵，從乾淨的裝置改密碼、換 API key（[skills.md](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/skills.md)，官方一手、未實測）。

> ⚠️ **待查風險**：背景 skill-review agent 曾有產生非預期副作用的案例，Autonomous skill creation／Autonomous Curator 的品質把關機制尚待確認失敗模式再借鑑（未解問題見 [[第二大腦方法論比較]]）。**已被取代（2026-12-24）**：把關機制已確認，預設沒有人工把關；可設 `skills.write_approval: true` 改成逐筆人工核准，但它不評估品質，涵蓋範圍見下方「Skill 治理」（[skills.md](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/skills.md#gating-agent-skill-writes-skillswrite_approval)，官方一手、未實測）。仍待確認的是背景檢討流程的失敗模式。

## 架構組件

- **Agent Core** — 主推理迴路
- **Gateway** — 單一 process 橋接多通訊平台（Telegram、Discord、Slack、WhatsApp、Signal、Matrix、Feishu、Teams… 官方稱 18–20+ 平台）。v1.0.0（2026-12-08）起 Feishu、Weixin、QQ Bot、DingTalk、WeCom、Yuanbao 移出核心改為 plugin，新使用者要自行安裝（如 `hermes plugins install feishu`），其中 DingTalk、WeCom、Yuanbao 不受官方支援；原本就在用的會自動補裝，但只在 `.env` 設定過這三者之一的要手動裝（[release notes](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.0)，官方一手、未實測）
- **Skills System** — 可攜、可分享的程序性記憶
- **Tools（60+）** + **MCP Integration** — 內建工具集，並可接外部 MCP server 且過濾工具。**已被取代（2026-10-13）**：「60+」查無官方出處（來自 raw 彙整誤植）；官方 README 在快照時（[commit c6c1fd8](https://github.com/NousResearch/hermes-agent/blob/c6c1fd8b6b6828361bc117b532848537904ac562/README.md)）與[現行版](https://github.com/NousResearch/hermes-agent/blob/main/README.md)皆寫「40+ tools」，程式碼產生的 [tools-reference](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/reference/tools-reference.md) 快照時列約 73、現列約 100 個（含 kanban／desktop 等條件啟用工具）；數字隨版本可變，引用時以 tools-reference 的 registry 計數為準（官方 README 與 tools-reference 原文已回讀，未實測）。**已被取代（2026-12-24）**：tools-reference 不再給總數，說明實際數量依平台、設定與已裝 plugin 而定，改按 toolset 分組列出；需要數字時只能引用 README 的「40+」，不要再用「約 100 個」（[tools-reference](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/reference/tools-reference.md)，官方一手）
- **Subagents** — 隔離、可平行的子代理
- **SOUL.md**（全域人格）／**Context Files**（專案級脈絡）— 塑形對話行為

記憶層可插拔：內建之外另有多個 memory provider 外掛可選接（見上表「外接長期知識庫」）。

## 任務／待辦管理：Kanban board

待辦事項、roadmap、task 不是放在有界核心記憶（`MEMORY.md`／`USER.md`）裡，而是另立一套獨立子系統：**SQLite 存儲的多 profile 持久任務佇列**（`~/.hermes/kanban.db`，WAL 模式；多板時 `~/.hermes/kanban/boards/<slug>/kanban.db`）。核心設計是「每次交接是一列任何 profile（或人）都能讀寫」，用以區分更輕量的 `delegate_task`（RPC 式、父層阻擋等子層返回、失敗即失敗、無審計軌跡）。原始細節見 [[Hermes-Agent-Kanban]]。

- **Task 狀態機**：`triage → todo → ready → running → blocked → review → done → archived`（`review` 為 2026-08-10 新增的非終端狀態，[[Hermes-Agent-Kanban]] 的 2026-07-11 快照早於此、仍列七態；實作另有 `scheduled` 排程欄，官方 docs 狀態列表未列），欄位含 `assignee`、`priority`、`workspace`（scratch/dir:\<path\>/worktree）、`max_retries`、`goal_mode` 等；`task_links`／`task_comments`／`task_runs`／`task_events` 等附屬表提供依賴、協作留言、重試歷史、審計日誌。
- **工作區隔離三型**：`scratch`（預設，短暫 tmp，任務完成即刪）、`dir:<path>`（既有共用目錄，必須是絕對路徑，完成後保留）、`worktree`（`.worktrees/<id>/` 下的 git worktree，完成後保留）——依來源落地時的說法（[[Hermes-Agent-Kanban]]），未重測。
- **`review` 交接**：worker 以 `kanban_request_review(summary=...)` 將同卡交付審查（移到 `review`、不是 block），reviewer 以 `kanban_complete` 結案或 `kanban_request_changes` 退回原實作者；CLI `hermes kanban reopen-review` 可把 changes-requested 的卡從 `review` 送回 ready/todo（2026-10-13 回查官方 [kanban.md](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/kanban.md) 與 `hermes_cli/kanban_workflow.py`，官方文件與原始碼一手、未實機驗證狀態轉移）。
- **Agent 工具**：`kanban_show`／`kanban_list`／`kanban_complete`／`kanban_block`／`kanban_heartbeat`／`kanban_comment`／`kanban_create`／`kanban_link`／`kanban_unblock`，後續再加 same-card review 交接（`kanban_request_review`／`kanban_request_changes`）、附件（`kanban_attach`／`kanban_attach_url`／`kanban_attachments`）與 `kanban_schedule`（2026-10-13 回查：官方 [kanban.md](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/kanban.md)／[tools-reference](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/reference/tools-reference.md) 列 14 個，main 原始碼 `tools/kanban_tools.py` 已註冊 15 個含 `kanban_schedule`；工具數隨版本可變，以官方 tools-reference 為準）；`kanban_unblock` 為 orchestrator 專用，依官方 kanban.md 會把阻擋任務送回原階段（`review` 或 `ready`，父層未完則 `todo`；tools-reference 對此描述略有出入）。worker 與 orchestrator 走不同典型流程。`kanban_block()` 依 `kind` 路由：`dependency` 會自動恢復，`needs_input`／`capability`／`transient` 則呈現給人處理，同一 kind 重複阻擋會升級到 `triage`；長操作需呼叫 `kanban_heartbeat()`，否則 1 小時無心跳會被回收（依來源落地時的說法，見 [[Hermes-Agent-Kanban]]，未重測）。實際條件較細：官方文件寫的是任務已跑超過 `kanban.dispatch_stale_timeout_seconds`（預設 4 小時，設 0 停用）且最近 1 小時沒有心跳，回收後回到 `ready`、不計失敗，但該輪進度會丟失；原始碼另有一條路徑，認領逾期（預設 15 分鐘）且上次心跳超過 1 小時也會回收，這條會計入失敗次數。dispatcher 啟動的 worker 平時活動會自動更新心跳，官方仍建議超過 1 小時的工作每小時至少手動送一次（[kanban.md](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/kanban.md)、[`kanban_db.py`](https://github.com/NousResearch/hermes-agent/blob/main/hermes_cli/kanban_db.py)，官方文件與原始碼一手、未實測）。
- **Dispatcher** 每 60 秒巡一輪（實作間隔快照值，隨版本可變，細節見 [[Hermes-Agent-Kanban]]）：回收逾時聲明與崩潰 worker、依 `task_links` 自動把父層 `done` 的子任務從 `todo` 升到 `ready`、控管全板／per-profile 並行上限。
- **失敗處理**：`kanban.failure_limit`（預設 2）連續失敗後自動把任務轉為阻擋，單一任務可用 `--max-retries` 覆蓋；遇異常狀態（auth 失敗、429、近期成功、活躍 PR）會觸發 `respawn_guarded` 延遲重生——依來源落地時的說法（[[Hermes-Agent-Kanban]]），預設值隨版本可變，未重測。
- **租戶隔離只是軟邊界**：`--tenant <name>` 標記任務，worker 從 `$HERMES_TENANT` 讀取並以前置詞隔離記憶寫入，但板與 dispatcher 仍共用；真正的硬隔離邊界是板本身（不同主機／不同 DB），且不允許跨板連結——依來源落地時的說法（[[Hermes-Agent-Kanban]]），未重測。
- 定位：Kanban 給「跨 agent 邊界、需存活重啟、可能要人工介入、需事後可探知」的工作；純同步子推理仍用 `delegate_task`。

這與本 vault [[MEMORY]] 的角色形成對照：本 vault 目前把「操作狀態」與「待追蹤開放問題」混記在同一份有界快照檔；Hermes 則是**有界核心記憶（穩定事實/偏好）與任務佇列（進行中工作、需要跨 session 存活的 to-do）分屬兩個獨立子系統**，前者小而穩定，後者專門承載狀態機與協作審計。

## 部署與 Model

- **Terminal backends**：Local、Docker、SSH、Singularity、**Modal**（serverless、閒置近零成本）、**Daytona**（serverless、閒置休眠）——serverless 後端讓 agent 長駐又省錢。（2026-09-17 回查官方 README：已增為七種，新增 Vercel Sandbox。）**已被取代（2026-10-29）**：2026-10-22 起 Singularity／Apptainer 移出核心、改為官方 `hermes-official-plugins` 裡的 `singularity` plugin（backend 名稱與設定鍵不變）；現行內建為六種——Local、Docker、SSH、Modal、Daytona、Vercel Sandbox——另可接 plugin backend（[官方 README](https://github.com/NousResearch/hermes-agent/blob/main/README.md)：「Six built-in terminal backends ... plus plugin backends such as Singularity/Apptainer」，一手、未實測）。後續增減以官方 README／releases 為準。
- **Model-agnostic**：Nous Portal（自帶 web search／生圖／TTS／browser）、OpenRouter、OpenAI、任意 custom endpoint，`/model` 切換宣稱 300+ models。

## 成本控制

Hermes 24/7 長駐（有別於跑完即停的 Claude Code），背景任務、self-evolving memory 與 90+ 預裝 skill 的 header 都持續吃 token，成本靠設定治理（以下為 2026-07 官方文件快照，設定名與預設值隨版本可變；token 成本拆解與各項設定細節見官方文件）。**已被取代（2026-12-24）**：「90+ 預裝 skill」不再是現況，v0.23.0（2026-11-05）起新安裝只預裝 44 個；header 常駐吃 token 的道理不變，但估算成本時不要再用 90+（[release notes](https://github.com/NousResearch/hermes-agent/releases/tag/v0.23.0)，官方一手、未實測）。治理手段：

- **模型路由是帳單最大槓桿**：auxiliary tasks 與 subagents 預設 fallback 到主模型，改指便宜模型；effort level 依任務調，簡單任務關 thinking。
- **Context 瘦身**：調低壓縮門檻與 target ratio、精簡 memory/agent files、一次性指令用 ephemeral system prompt 不寫進 context files。
- **削減常駐 context**：每則訊息都附帶全部已啟用的 tools/skills/MCP，不用的直接關；MCP 用 tool search 按需載入單一工具。
- **Hard limits 防空轉**：max tokens、max turns（來源快照時預設 150，屬版本可變預設值，可下修；**已被取代（2026-09-17）**：官方 `hermes_cli/config_defaults.py` 現行 `agent.max_turns` 預設為 `None` 即無上限，註解說明回合上限曾造成任務中途無聲截斷，要防空轉須自行設正整數）、hard stop、cron job 回合上限，避免卡住時燒光額度。只設 `agent.max_turns` 不夠：v1.0.0 起 subagent 預設也沒有步數上限（要限制須設 `delegation.max_iterations`）；v1.1.0 起 `/goal` 的續跑上限從 20 提高到 250 回合（`goals.max_turns` 調低），並預設開啟「建議下一句 prompt」，每次多送一個模型請求（`display.prompt_suggestions: false` 關閉）（[v1.0.0](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.0)、[v1.1.0](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.0) release notes 與 `config_defaults.py`，官方一手、未實測花費）。
- **Prompt cache 自動保溫**：v1.0.0 起 `prompt_caching.cache_ttl` 預設為 `auto`，只在保溫比重送便宜時才維持快取，否則在快取到期前先壓縮閒置對話（[release notes](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.0)，官方一手、未實測省下多少）。
- 用量追蹤：token 使用記錄存 root database，`insights` 指令看近 30 天成本分解。

## 2026-11 結構變動（v0.23 系列）

依官方 [v0.23.0 release notes](https://github.com/NousResearch/hermes-agent/releases/tag/v0.23.0)（2026-11-05，一手、未實測；之後的 patch 版完整說明延到下一個 minor 版才補）：

- **單一 gateway 擁有所有 session**：CLI、TUI、Desktop、編輯器（ACP）、訊息 bot、cron 改為 client 接同一個 gateway，不再各跑一份 agent——官方說這是先前訊息重複寫入或在不同介面間遺失的原因。
- **Webapp**：由自家 gateway 把整個 Desktop workspace 開在瀏覽器，預設關閉（`webapp.enabled`）。
- **Skill 治理**：內建 skill 從 58 降為 44（Word／PowerPoint／Excel 合併為 `microsoft-office`）；新增 `hermes curator lock`，鎖住手工策展的 skill，agent 任何工具（含 YOLO 模式）都不能改寫——是上方「Skill self-improvement／Curator」放手式進化的第一個人工護欄。**已被取代（2026-12-24）**：它不是第一個，`skills.write_approval` 至少在 2026-06-29 的[官方文件](https://github.com/NousResearch/hermes-agent/blob/c6c1fd8b6b6828361bc117b532848537904ac562/website/docs/user-guide/features/skills.md)就已存在。該設定預設 `false`；改為 `true` 後，所有 `skill_manage` 寫入（含背景自我改良）都先進待審區，用 `/skills pending`、`/skills diff`、`/skills approve` 審過才生效，但不涵蓋用一般檔案工具或終端直接改 skill 檔。`curator lock` 補的是把單一 skill 完全凍結（[現行 skills.md](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/skills.md)，官方一手、未實測）。
- **Delegation 可插拔**：官方 `advanced-delegation` plugin 可把子任務派到指定 model 或另一個 profile，`/delegation` 切換。
- **付費 MCP 工具標價與花費上限**：approval prompt 顯示單次價格與該 chat 累計，超過上限前即使 YOLO 模式也會詢問。
- **瀏覽器工具收斂**：舊的 `browser_*` 系列工具移除，統一走 `browser_exec`；`hermes mcp serve` 改名 `hermes mcp-serve`（移入 plugin）。

## 2026-12 預設行為變動（v1.0／v1.1）

依官方 [v1.0.0](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.0)（2026-12-08）與 [v1.1.0](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.0)（2026-12-23）release notes（一手、未實測）；平台與記憶 provider 移出核心、skill 來源與成本相關的變動寫在上方各節：

- **登入即在背景啟動**：v1.0.0 起新安裝預設如此，可在 setup 或 Settings → System → Startup 關閉；既有安裝以及 CI、Docker、Nix、非互動安裝不變。
- **無人值守時不能自行出貨**：v1.0.0 起，Hermes 自行發起的回合（cron、webhook、Kanban 喚醒、背景工作）預設拒絕合併 PR、發 release、用 `gh api` 寫入，以及推送到 `main`／`master`，推其他分支仍可。要放行就把拒絕訊息裡的 rule key 加進 `command_allowlist`，或把對應的 `cron_mode`／`unattended_mode`（Kanban worker 看 `single_query_mode`）設為 `approve`。使用 Docker、Modal 等容器 backend 時這道檢查會略過，不能當成唯一防線（[security.md](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/security.md)、[PR #163453](https://github.com/NousResearch/hermes-agent/pull/163453)）。
- **逐工具權限**：v1.1.0 起可用 `approvals.tools` 對任一工具設 allow／ask／deny，細到單一收件人或動作；預設沒有任何規則。
- **Plugin 每日自動更新**：v1.1.0 起預設開啟，需要新權限的更新會等使用者同意（已在用的官方 plugin 除外），可用 `hermes plugins auto-update off` 關閉。

## 周邊

- **hermes-agent-self-evolution**：DSPy + GEPA 演化 skill/prompt/code，純 API、無需 GPU 訓練，每次優化約 $2–10——把「skill 自我改良」再往離線最佳化推一層。

## 關聯

- 原始資料：[[Hermes-Agent-NousResearch]]、[[Hermes-Agent-Kanban]]（任務佇列技術細節）；token 成本拆解與設定細節目前尚未落地 raw／wiki，暫以官方文件為準
- 同源哲學：[[LLM-Wiki-知識管理模式]]（知識複利 vs. Hermes 的技能複利）
- `llm-wiki` skill 治理細節與其他實作對照：[[LLM-Wiki-生態實作比較]]——sha256 漂移偵測、封閉 tag taxonomy、矛盾交使用者複核等機制在生態中的定位。
- 直接競品對照：[[OpenClaw-與-Hermes-Agent-比較]]——與 OpenClaw 2.0 的逐軸比較。關鍵分歧是 skill 自我改良的把關形狀：Hermes 預設免人工核准即寫入，OpenClaw 的 Skill Workshop 走提案—審查—套用——**已被取代（2026-10-29）**：OpenClaw 自穩定版 v2026.10.5 起改為變更立即套用、保留歷史版本、以 Undo 事後回退，與 Hermes 的把關形狀趨同，細節見比較頁「核心分歧」節（**已被取代（2026-11-30）**：趨同只對預設的 `auto` 成立，v2026.11.5 起可另選 `propose` 事前審查，見比較頁；2026-12-24 補：Hermes 也能設 `skills.write_approval: true` 做事前審查，兩邊都是預設直接寫入、可另開審查，不必為了要人工審查而排除 Hermes）；兩者互有遷移路徑（`hermes import-agent openclaw` 與 OpenClaw 的 Hermes 記憶匯入；2026-11-30 補：`openclaw migrate hermes` 還會匯入設定與 skill，互動模式並詢問是否匯入憑證，見比較頁）。Hermes 側的遷移工具自 2026-10-22 起移出核心、改放官方 agent-importers plugin（需先 `hermes plugins install agent-importers`；`import-agent` 另支援 claude-code／codex／cursor），`hermes claw migrate` 保留為舊拼法、仍可用；`hermes setup` 首次執行時會偵測 `~/.openclaw`、`~/.claude` 等目錄並提議安裝 plugin 匯入（[官方 README](https://github.com/NousResearch/hermes-agent/blob/main/README.md) 一手，2026-10-29 更新）。
- 記憶架構對照：[[Claude-Code-記憶系統六層比較]]——Hermes 屬「agent 自策展記憶 + skill」路線，且與其中 Level 3 的 OpenClaw 血緣相關（`hermes import-agent openclaw` 自 OpenClaw 匯入；舊拼法 `hermes claw migrate` 仍可用）。
- 路線定位：[[Agent-記憶兩大路線-知識庫與-memory-bank]]——Hermes 的記憶子系統橫跨該頁兩條路線：`llm-wiki` skill 是路線 A（知識資產複利）的產品化代表，有界核心記憶則偏路線 B 的工作記憶性質。
- 人類 PKM 對照：[[第二大腦方法論比較]]——Hermes 的「有界核心記憶 vs. 外接 llm-wiki／provider」雙軸結構，與 BASB（資源/專案管理）vs. Zettelkasten（深度連結）的互補分工邏輯同構（中等信心，2026-07-09 對抗式驗證）。
- harness 工程脈絡：[[Agent-Harness-Engineering-框架綜述]]——Hermes 的 loop、skill 生成與有界記憶等構件可對照該頁的 harness 定義範疇（tools／memory／guardrails）。
- [[訊息平台到-coding-agent-的獨立-gateway]]——本頁 Gateway 組件的「拆出來」替代品盤點：不綁 Hermes、可前置 Claude Code／Codex／pi 的訊息橋（2026-09-23）。
