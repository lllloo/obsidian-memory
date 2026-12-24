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
| 有界核心記憶（Bounded core memory） | `MEMORY.md`／`USER.md` 各有字元上限（出處 [[Hermes-Agent-NousResearch]]），session 開始一次性注入、中途絕不改變（保留 prefix cache）；寫爆時**不自動摘要精簡，直接報錯**，逼 agent 自己合併/刪除過時條目 |
| Autonomous skill creation | 完成複雜任務（5+ 次工具呼叫）成功、解決錯誤、使用者糾正、或發現非顯而易見流程時觸發，自動把流程萃取成可重用 skill；預設免人工核准即可寫入（可改成逐筆審核，見下方「待查風險」）。**已被取代（2026-10-13）**：「5+ 次工具呼叫」為 2026-07 快照時官方 system prompt 的措辭，現已移除——官方 [`agent/prompt_builder.py`](https://github.com/NousResearch/hermes-agent/blob/main/agent/prompt_builder.py) 註解載明該句在訂閱制 OAuth 憑證下會觸發 Anthropic 伺服端內容過濾、以計費樣貌的 HTTP 400 浮現，現行 prompt 只寫「When you work out a non-trivial workflow, record it with skill_manage for future reuse」；官方 [skills.md](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/skills.md) 列的觸發情境為「值得重複的多步驟流程／遇錯後找到可行路徑／使用者糾正」，無數字門檻（一手來源已回讀，未實測；措辭切換的確切 commit／日期未能定位） |
| Skill self-improvement | skill 在使用過程中自我修正 |
| Autonomous Curator | 自主策展人：**預設只依未使用天數標記過時並封存**，LLM 合併重疊是選用；pinned 只擋刪除與自動狀態轉換，agent 仍可編輯，要完全擋改寫須用 `hermes curator lock`（官方 [curator.md](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/curator.md) 一手，未實測） |
| `llm-wiki` skill（官方維護，2026-10-29 起改為[選裝](https://github.com/NousResearch/hermes-agent/blob/main/optional-skills/research/llm-wiki/SKILL.md)） | **逐字複刻 Karpathy 的 LLM Wiki 模式**（raw/wiki/schema 三層），文件明言「Based on Andrej Karpathy's LLM Wiki pattern」——見 [[LLM-Wiki-知識管理模式]]；另維護 append-only `log.md`（超 500 條按年輪替，與 index 並列導航骨幹），在生態中的治理定位見 [[LLM-Wiki-生態實作比較]] |
| Session search（FTS5） | 所有 session 存進 SQLite `~/.hermes/state.db`，agent 用 `session_search` 工具以 FTS5 全文檢索過往對話做跨 session 回憶（官方 [memory.md](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/memory.md) 一手）；是否經 LLM 摘要兩份官方文件說法相左，見下方更正框 |
| 外接長期知識庫 | 可選接 memory provider 外掛（同時只能啟用一個，清單見 [memory-providers.md](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/memory-providers.md)），對應核心記憶（大腦）之外的圖書館 |

> ⚠️ **更正**（2026-07-09 deep-research 對抗式驗證）：先前版本描述的「agent 靠週期性 nudge 記憶」與「FTS5 全文檢索過往對話＋LLM 摘要做跨 session 回憶」查無官方文件依據，已被驗證駁回（0–3 票），改以上表「有界核心記憶」的官方逐字描述取代。
>
> **已被取代（2026-10-07）**：上述否決是 verifier 過度否決，兩項主張都有官方一手依據，且寫這條更正時就已存在。官方 README 在 2026-07-09 前的版本（[commit c6c1fd8](https://github.com/NousResearch/hermes-agent/blob/c6c1fd8b6b6828361bc117b532848537904ac562/README.md)）與[現行版](https://github.com/NousResearch/hermes-agent/blob/main/README.md)皆逐字寫「Agent-curated memory with periodic nudges... FTS5 session search with LLM summarization for cross-session recall」；設定另有 `memory.nudge_interval`／`skills.creation_nudge_interval` 控制 nudge 週期；官方 [memory.md](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/memory.md) 有整節講 `session_search`（SQLite `state.db` + FTS5），已補進上表。唯一出入是「LLM 摘要」：README 說有，memory.md 現行寫「Search queries return actual messages from the DB — no LLM summarization」，兩份官方文件互相矛盾，引用時以 memory.md 的「回傳原始訊息」為較具體描述、但仍屬未實測（一手來源已回讀原文）。

其中 **skill 相容 agentskills.io 開放標準**——與本 repo `AGENTS.md` 遵循的同一標準，理論上 skill 可跨 Hermes / Claude Code / Cursor 等工具移植；但「skill 目錄結構與本 vault `.agents/skills` 慣例高度同構」一說同樣查無依據，已被驗證駁回，勿引用。

格式可移植不等於來源可信：Hermes 自 v1.1.0 起不再從 skills.sh 與 ClawHub 搜尋、安裝或更新 skill。[官方 PR](https://github.com/NousResearch/hermes-agent/pull/175162) 引用 JFrog 對 skills.sh 上惡意 skill 的報告，並說明排除 ClawHub 是目錄政策決定、不代表它與該事件有關（官方一手、未實測）。

> ⚠️ **待查風險**：背景 skill-review agent 曾有產生非預期副作用的案例，Autonomous skill creation／Autonomous Curator 的品質把關機制尚待確認失敗模式再借鑑（未解問題見 [[第二大腦方法論比較]]）。**已被取代（2026-12-24）**：把關機制已確認，預設沒有人工把關；可設 `skills.write_approval: true` 改成逐筆人工核准，但它不評估品質；所有 `skill_manage` 寫入（含背景自我改良）都會先進待審區，用一般檔案工具或終端直接改 skill 檔則不涵蓋（[skills.md](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/skills.md#gating-agent-skill-writes-skillswrite_approval)，官方一手、未實測）。仍待確認的是背景檢討流程的失敗模式。

## Gateway：所有 session 的擁有者

單一 gateway process 橋接多個通訊平台。自 v0.23.0（2026-11-05）起它也擁有所有 session，CLI、TUI、Desktop、編輯器、訊息 bot、cron 都是接上同一個 gateway 的 client，不再各跑一份 agent；官方說各跑一份是先前訊息重複寫入或在不同介面間遺失的原因（[release notes](https://github.com/NousResearch/hermes-agent/releases/tag/v0.23.0)，一手、未實測）。

## 任務／待辦管理：Kanban board

待辦事項、roadmap、task 不是放在有界核心記憶（`MEMORY.md`／`USER.md`）裡，而是另立一套獨立子系統：**SQLite 存儲的多 profile 持久任務佇列**。核心設計是「每次交接是一列任何 profile（或人）都能讀寫」，用以區分更輕量的 `delegate_task`（RPC 式、父層阻擋等子層返回、失敗即失敗、無審計軌跡）。狀態機、欄位、工具與預設值等原始細節見 [[Hermes-Agent-Kanban]]（2026-07-11 快照，早於 2026-08-10 新增的 `review` 狀態，仍列七態）與官方 [kanban.md](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/kanban.md)。

- **文件與實作的出入**：狀態列表在實作裡多一個 `scheduled` 排程欄，官方 docs 狀態列表未列；`tools/kanban_tools.py` 已註冊 `kanban_schedule` 工具，官方文件列的 14 個工具裡沒有它；`kanban_unblock` 依 kanban.md 會把阻擋任務送回原階段（`review` 或 `ready`，父層未完則 `todo`），[tools-reference](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/reference/tools-reference.md) 的描述略有出入（2026-10-13 回查官方文件與原始碼，未實機驗證）。
- **沒有心跳會被回收，條件有兩條**：官方文件寫的是任務已跑超過 `kanban.dispatch_stale_timeout_seconds`（預設 4 小時，設 0 停用）且最近 1 小時沒有心跳，回收後回到 `ready`、不計失敗，但該輪進度會丟失；原始碼另有一條路徑，認領逾期（預設 15 分鐘）且上次心跳超過 1 小時也會回收，這條會計入失敗次數。dispatcher 啟動的 worker 平時活動會自動更新心跳，官方仍建議超過 1 小時的工作每小時至少手動送一次（[kanban.md](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/kanban.md)、[`kanban_db.py`](https://github.com/NousResearch/hermes-agent/blob/main/hermes_cli/kanban_db.py)，官方文件與原始碼一手、未實測）。
- **租戶隔離只是軟邊界**：`--tenant` 只以前置詞隔離記憶寫入，板與 dispatcher 仍共用；真正的硬隔離邊界是板本身（不同主機／不同 DB），且不允許跨板連結——依來源落地時的說法（[[Hermes-Agent-Kanban]]），未重測。
- 定位：Kanban 給「跨 agent 邊界、需存活重啟、可能要人工介入、需事後可探知」的工作；純同步子推理仍用 `delegate_task`。

這與本 vault [[MEMORY]] 的角色形成對照：本 vault 目前把「操作狀態」與「待追蹤開放問題」混記在同一份有界快照檔；Hermes 則是**有界核心記憶（穩定事實/偏好）與任務佇列（進行中工作、需要跨 session 存活的 to-do）分屬兩個獨立子系統**，前者小而穩定，後者專門承載狀態機與協作審計。

## 成本控制

Hermes 24/7 長駐（有別於跑完即停的 Claude Code），背景任務、self-evolving memory 與預裝 skill 的 header 都持續吃 token，成本靠設定治理（設定細節見官方文件）：

- **模型路由是帳單最大槓桿**：auxiliary tasks 與 subagents 預設 fallback 到主模型，改指便宜模型；effort level 依任務調，簡單任務關 thinking。
- **預設幾乎沒有上限，要自己設**：`agent.max_turns` 預設為 `None` 即無上限（`config_defaults.py` 註解說明回合上限曾造成任務中途無聲截斷），要防空轉須自行設正整數；只設它還不夠，subagent 預設也沒有步數上限（要限制須設 `delegation.max_iterations`），`/goal` 的續跑上限是 250 回合（`goals.max_turns` 調低）；另外預設開啟「建議下一句 prompt」，每次多送一個模型請求（`display.prompt_suggestions: false` 關閉）（[v1.0.0](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.0)、[v1.1.0](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.0) release notes 與 `config_defaults.py`，官方一手、未實測花費）。

## 無人值守的防線有缺口

v1.0.0 起，Hermes 自行發起的回合（cron、webhook、Kanban 喚醒、背景工作）預設拒絕合併 PR、發 release、用 `gh api` 寫入，以及推送到 `main`／`master`，推其他分支仍可。但使用 Docker、Modal 等容器 backend 時這道檢查會略過，不能當成唯一防線（[security.md](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/security.md)、[PR #163453](https://github.com/NousResearch/hermes-agent/pull/163453)，官方一手、未實測）。

## 關聯

- 原始資料：[[Hermes-Agent-NousResearch]]、[[Hermes-Agent-Kanban]]（任務佇列技術細節）；raw 彙整寫的「Tools（60+）」查無官方出處，勿引用，官方 [README](https://github.com/NousResearch/hermes-agent/blob/main/README.md) 寫「40+ tools」；token 成本拆解與設定細節目前尚未落地 raw／wiki，暫以官方文件為準
- 同源哲學：[[LLM-Wiki-知識管理模式]]（知識複利 vs. Hermes 的技能複利）
- `llm-wiki` skill 治理細節與其他實作對照：[[LLM-Wiki-生態實作比較]]——sha256 漂移偵測、封閉 tag taxonomy、矛盾交使用者複核等機制在生態中的定位。
- 直接競品對照：[[OpenClaw-與-Hermes-Agent-比較]]——與 OpenClaw 2.0 的逐軸比較。關鍵分歧原本是 skill 自我改良的把關形狀，現在兩邊都是預設直接寫入、可另開事前審查（Hermes 設 `skills.write_approval: true`，OpenClaw 選 `propose`），不必為了要人工審查而排除 Hermes；演變與兩者互相遷移的路徑見比較頁。
- 記憶架構對照：[[Claude-Code-記憶系統六層比較]]——Hermes 屬「agent 自策展記憶 + skill」路線，且與其中 Level 3 的 OpenClaw 血緣相關（`hermes import-agent openclaw` 自 OpenClaw 匯入；舊拼法 `hermes claw migrate` 仍可用）。
- 路線定位：[[Agent-記憶兩大路線-知識庫與-memory-bank]]——Hermes 的記憶子系統橫跨該頁兩條路線：`llm-wiki` skill 是路線 A（知識資產複利）的產品化代表，有界核心記憶則偏路線 B 的工作記憶性質。
- 人類 PKM 對照：[[第二大腦方法論比較]]——Hermes 的「有界核心記憶 vs. 外接 llm-wiki／provider」雙軸結構，與 BASB（資源/專案管理）vs. Zettelkasten（深度連結）的互補分工邏輯同構（中等信心，2026-07-09 對抗式驗證）。
- harness 工程脈絡：[[Agent-Harness-Engineering-框架綜述]]——Hermes 的 loop、skill 生成與有界記憶等構件可對照該頁的 harness 定義範疇（tools／memory／guardrails）。
- [[訊息平台到-coding-agent-的獨立-gateway]]——本頁 Gateway 的「拆出來」替代品盤點：不綁 Hermes、可前置 Claude Code／Codex／pi 的訊息橋（2026-09-23）。
