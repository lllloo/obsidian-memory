---
title: OpenClaw 與 Hermes Agent 比較
description: 兩套自架常駐 personal agent 的對照：架構與信任邊界、skill 自動演進的把關與回退、安全預設、知識庫功能，以及互相遷移的注意事項
created: 2026-09-02
updated: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - agent-framework
  - skill
  - memory
---

# OpenClaw 與 Hermes Agent 比較

兩者同屬「**自架、常駐、會主動找你**」的 personal agent，與跑完即停的 Claude Code／Codex 不同類（分野見 [[Agent-Harness-Engineering-框架綜述]]）。它們的血緣早有紀錄——Hermes 的 `hermes claw migrate` 就是從 OpenClaw 匯入 persona／記憶／skill／config；API key 預設不匯入（任何 preset 皆同），需額外加 `--migrate-secrets` 且只帶 allowlist 內的金鑰（2026-10-13 回查[官方遷移指南](https://hermes-agent.nousresearch.com/docs/guides/migrate-from-openclaw)與官方 repo `hermes_cli/claw.py`，一手、未實際執行 CLI 驗證；此 opt-in 行為自 2026-04-28 commit cf0852f 起生效，建頁時已如此，故屬就地更正而非翻案；README 當時寫的 automatically import API keys 是文件落後，現行 README 已改為加 `--migrate-secrets` 才匯入）。例外是全新安裝跑 `hermes setup`：在它問要不要匯入 OpenClaw 設定時答是，它會自動帶上 `--migrate-secrets`，allowlist 內的金鑰會一併匯入，執行前仍有預覽與確認（[現行遷移指南](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/guides/migrate-from-openclaw.md)與原始碼 [`setup_agent_import.py`](https://github.com/NousResearch/hermes-agent/blob/main/hermes_cli/setup_agent_import.py) 一手互證，未實測）。2026-10-29 補：遷移工具自 2026-10-22 起移出 Hermes 核心、改放官方 agent-importers plugin，現行指令為 `hermes import-agent openclaw`（需先 `hermes plugins install agent-importers`），`hermes claw migrate` 保留為舊拼法、仍可用（[官方 README](https://github.com/NousResearch/hermes-agent/blob/main/README.md) 一手；現行遷移指南寫明旗標與金鑰規則和舊指令相同），而 Claude Code 生態的 memsearch plugin 是把 OpenClaw 的記憶架構移植過去（見 [[Claude-Code-記憶系統六層比較]] Level 3）。本頁把兩者拉齊對照。

> **證據強度與時效**：OpenClaw 側以官方 release notes 為準（[[OpenClaw-2.0-Release-Notes]]，一手；官方 blog 亦為一手）；架構定性與競品評語出自 Decrypt 記者綜述（二手、未獨立查證，逐處標註）。**OpenClaw 側本頁描述為 2.0（v2026.8.1）發布當時快照**；2026-10-08 主線重構（[PR #161057](https://github.com/openclaw/openclaw/pull/161057)）已改 self-learning 模型，最新穩定版 v2026.10.2 尚未含該改動、docs.openclaw.ai 反映的是主線，引用前回查官方 changelog（2026-10-13 補）——**已被取代（2026-10-29）**：該改動已隨穩定版 v2026.10.5（2026-10-18）發佈（[官方 changelog](https://raw.githubusercontent.com/openclaw/openclaw/main/CHANGELOG/2026.10.5.md) 列為 Skill Workshop 的 saved versions 與 Undo），docs.openclaw.ai 現與穩定版行為一致；之後版本變動以官方 changelog 為準。Hermes 側沿用 [[Hermes-Agent]]，其資料為 **2026-07 快照**，本頁成稿時已兩個月未更新——Hermes 期間若有版本變動不在射程內，引用前宜回查官方文件。標有 2026-12-24 的條目（兩側皆有）依當日官方文件與 release notes，不受上述快照限制。

## 定位與架構

| | OpenClaw | Hermes Agent |
|---|---|---|
| 出身 | Peter Steinberger（PSPDFKit 創辦人）個人專案，後移入 **OpenClaw Foundation** 非營利；作者 2026-02 加入 OpenAI 主持 personal-agent 方向，但**專案本身未併入 OpenAI**（OpenAI 只是夥伴之一，另有 Microsoft、GitHub、Nvidia、Atlassian、Tencent） | Nous Research 開源，MIT 授權 |
| 主軸 | 自架 personal agent：常駐本機、自有排程醒來，從 WhatsApp／Telegram／Discord／Signal 主動找你 | 自我進化 agent（coding + personal），標語 *The agent that grows with you* |
| 架構形狀 | **Gateway daemon 與 agent 分離**：Gateway 是通道橋接與安全邊界，agent 掛在其後 | **單體**：對話迴圈、工具派發、記憶收在同一個 agent class〔以上兩格出自 Decrypt 綜述，記者評語為「難擴展但好推理」〕。注意 Hermes 也有獨立的 messaging gateway process（`hermes gateway start`，橋接 Telegram／Discord 等，見 [[Hermes-Agent]]）；「單體」指 agent 內部結構，不是沒有 gateway——差別在 OpenClaw 把 Gateway 設計成信任域與憑證隔離邊界，Hermes 的只是入口（2026-09-23 補）——**已被取代（2026-12-24）**：自 v0.23.0（2026-11-05）起，Hermes 的 gateway 也不只是訊息入口，而是擁有本機所有 session，CLI、TUI、Desktop、編輯器、訊息 bot 與 cron 都以 client 接上（[release notes](https://github.com/NousResearch/hermes-agent/releases/tag/v0.23.0)，官方一手、未實測）。好處是各介面共用同一段對話；兩者都有常駐的中央 gateway，選型時改看信任與權限設計 |
| 社群規模 | 極大：2.0 單次發布併入 16,977 個 PR；2026-12-24 GitHub 約 39.7 萬星 | 小得多——**已被取代（2026-12-24）**：仍較小，但已是同一量級。GitHub 約 27.6 萬星；[v1.0.0](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.0)（2026-12-08）併入約 5,345 個 PR（約半數是 plugin 目錄條目），OpenClaw [v2026.11.5](https://github.com/openclaw/openclaw/blob/main/CHANGELOG/2026.11.5.md) 為 9,954 個。數字皆為官方自述，統計期間與口徑不同，只能看量級 |

貢獻者人數有**來源衝突**，且衝突發生在兩份官方一手文件之間：官方 [release notes](https://docs.openclaw.ai/releases/2026.8.1) 寫 **987 位**（16,977 PR、698 直接 commit），官方 blog〈[OpenClaw 2.0, Accidentally](https://openclaw.ai/blog/openclaw-2-accidentally)〉寫 **933 位**（其中 569 位首次貢獻、逾 16,000 PR）；Decrypt 與 InfoQ 轉述的是後者，非自行統計（2026-10-13 更正：原誤記為媒體數字；兩份官方原句皆已回讀確認，InfoQ 歸屬由 Decrypt 類推、未回讀）。引用時擇一並標明出自哪份官方文件，勿當定論。

Steinberger 在 2026 年 4 月對安全通報量（投影片寫 69 天 1,142 件）、一個 gateway 一位可信操作者的信任模型與成立基金會理由的自述，見 [[Peter-Steinberger-OpenClaw-的安全通報洪水與基金會治理]]。


## OpenClaw 2.0（v2026.8.1）改了什麼

原訂只做「簡化安裝 + 重寫瀏覽器 App」兩件小事，因為兩者都動到同一批程式碼而滾成全面改版，官方自嘲為「accidentally」——這是團隊公開承認 scope creep，不是行銷話術。此前 230 天出過 106 個版本（幾乎每日），這次沉寂七週。

- **記憶換核心**：built-in Memory 接管搜尋與召回路徑，**QMD 退場**（`openclaw doctor --fix` 遷移）。代價明確：QMD 專屬的 reranking、query expansion、跨 agent transcript 搜尋**一併廢除**。同一 agent 的其他私人對話**預設可召回**，含 session reset 前那段；召回不跨群組、頻道、其他 agent，明確的 DM 隔離設定優先。**已被取代（2026-12-24）**：這些界線只管自動召回，擋不住 agent 主動搜尋。自 v2026.9.2（2026-09-05）起，沒進沙箱的 agent 預設可用 `sessions_search` 搜到同一 Gateway 上所有 agent 的 session，包括其他人的對話，摘錄不遮蔽、可能含憑證，DM 分隔也不限制它；多人共用或分工作／私人 agent 時，要把 `tools.sessions.visibility` 設為 `agent`、`tree` 或 `self`，或設 `tools.agentToAgent.enabled: false`（[session-search 文件](https://github.com/openclaw/openclaw/blob/main/docs/concepts/session-search.md)、[v2026.9.2 changelog](https://github.com/openclaw/openclaw/blob/main/CHANGELOG/2026.9.2.md)，官方一手、未實測）。另新增 `openclaw memory forget`，依 provenance 清除可歸因的衍生記憶（原始 transcript 與無血緣的舊筆記不受影響）。`MEMORY.md`／`USER.md`／Memory Wiki／LanceDB 仍各有角色。
- **session 進 SQLite**：可 rewind 到某則使用者訊息並 fork 分支切換。**rewind 只改 transcript 分支，不回溯檔案、已送出訊息或其他工具副作用**。降版會看不見遷移後建立的 session，升級前需備份。搬進 SQLite 的不只 session，transcript 也是；release notes 要求降回舊的檔案式版本之前，先用現行 CLI 把封存的舊 transcript 還原出來（[[OpenClaw-2.0-Release-Notes]]）。
- **Skill Workshop**：把提案、檢查、決策、套用歷史收進同一流程。自我學習產出的是**待審提案**，不直接改 live skill；有 plugin 提供的 scanner／benchmark／grader，**critical prompt-injection findings 會直接擋下套用**。模式分 `off`／`propose`／`auto`（新裝預設 `auto`，升級沿用原設定），但 `auto` 也只能建立或更新 **Workshop 自己擁有的** skill；使用者自寫與他人擁有的 skill，自動學習只能建議、不能自行改寫或刪除。**已被取代（2026-10-13）**：現行官方文件（[skills-config](https://docs.openclaw.ai/tools/skills-config)、[skill-workshop](https://docs.openclaw.ai/tools/skill-workshop)、[self-learning](https://docs.openclaw.ai/tools/self-learning)）已移除 `propose` 模式，`skills.workshop.autonomous.mode` 只剩 `off`／`auto`（預設 `auto`）；self-learning 變更**立即套用、先存舊版、可 Undo**（Control UI／對話說 "undo"／`openclaw skills workshop restore <name>`），不再是「待審提案」，舊 `skills.proposals.*` 方法與 `skill_proposal_*` hooks 已廢。既有 `propose` 設定由 `openclaw doctor --fix` 轉為 `off`，需手動改回 `auto`。此變更來自主線 [PR #161057](https://github.com/openclaw/openclaw/pull/161057)（2026-10-08 合入），目前只在 v2026.10.5 beta 與 main、最新穩定版 v2026.10.2 尚未含，確切發版版本回查官方 changelog——**已被取代（2026-10-29）**：已隨穩定版 v2026.10.5（2026-10-18）正式發佈，[官方 changelog](https://raw.githubusercontent.com/openclaw/openclaw/main/CHANGELOG/2026.10.5.md) 記為「Skill Workshop saves learned procedures directly, with change history, saved versions and Undo」。「只能動 Workshop 自己擁有的 skill」一句仍成立。證據強度：三個官方文件頁與 PR 描述一手交叉一致、已回讀原句，未實測。**已被取代（2026-11-30）**：`propose` 已由 [PR #181747](https://github.com/openclaw/openclaw/pull/181747)（2026-10-27 合入）恢復，自穩定版 v2026.11.5（2026-11-17）起可選 `off`／`propose`／`auto`（預設仍 `auto`）；「立即套用」只適用 `auto`，`propose` 下背景學習不改 skill，只存待審草稿，由人 Apply／Discard。設定鍵自 v2026.11.10 起改為 `plugins.entries.skill-workshop.config.autonomous.mode`，舊 `skills.workshop` 由 `openclaw doctor --fix` 搬移（[skills-config](https://github.com/openclaw/openclaw/blob/main/docs/tools/skills-config.md)、[self-learning](https://github.com/openclaw/openclaw/blob/v2026.11.12/docs/tools/self-learning.md)）。Doctor 也不再把 `propose` 改成 `off`（先前已被轉成 `off` 的仍要自行改回），舊 `autonomous.enabled: true` 現映射為 `propose`。證據：官方文件與 PR 描述一手，未實測。
- **multiplayer 共享雲端 session**：同事可中途走進進行中的 session 而 context 不蒸發。Steinberger 稱自家團隊已改用共享環境，把本機 harness 叫作「relics of the past」——此為其公開表態，非中立評估。
- **Control UI 重寫**：以對話為中心（過去是獨立 Overview 頁），檔案、Git diff、PR 狀態、瀏覽器面板、終端機都圍著對話。
- **排程統一改稱 Automations**：`openclaw automations` 與 `openclaw cron` 是同一組指令，舊 Cron 指令、設定與既有 job 仍可用。Heartbeat 排程也併入 Automations，執行期不再讀 `HEARTBEAT.md`，既有安裝要跑 `openclaw doctor --fix` 遷移（依 [[OpenClaw-2.0-Release-Notes]] 落地時的說法，未重測）。
- **已登入的瀏覽器 session 與 Computer Use**：瀏覽器可走隔離的 managed profile，或只用使用者選定分享的 Chrome 分頁（官方 Chrome extension）。Computer Use 可操作已配對的 Mac 與明確啟用的 Windows 機器，Linux 控制仍屬實驗性；操作仍需配對、policy 與作業系統權限（依 [[OpenClaw-2.0-Release-Notes]] 落地時的說法，未重測）。

## 核心分歧：skill 複利的「放手程度」

兩者現在做的是同一件事——**把成功經驗萃取成可重用的 skill**——但把關形狀相反：

| | OpenClaw 2.0 | Hermes |
|---|---|---|
| 觸發 | 大量工作與持久性糾正可產生改進提案；亦可顯式 `/learn` 或掃描過往工作 | 完成 5+ 次工具呼叫的複雜任務、解錯、被使用者糾正、發現非顯而易見流程（已被取代（2026-10-13）：5+ 次數字門檻已自官方 prompt 移除，現行觸發情境見 [[Hermes-Agent]]） |
| 落地 | **提案 → 人工審查 → apply／reject／quarantine**，決策綁定當時審過的那個修訂版，後續修訂需重審——**已被取代（2026-10-13）**：OpenClaw 主線（[PR #161057](https://github.com/openclaw/openclaw/pull/161057)，2026-10-08 合入；自穩定版 v2026.10.5（2026-10-18）起生效——2026-10-29 更新，原寫「v2026.10.5 beta 起、尚未進最新穩定版 v2026.10.2」）已退場提案／審查／quarantine 模型，改為變更立即套用、保留前十版、以 Undo 事後回退（[官方 self-learning 文件](https://docs.openclaw.ai/tools/self-learning)：「Every change applies immediately and can be undone.」；一手、未實測）；另注意 2.0（v2026.8.1）當時預設模式即為 `auto` 自動套用（該版 tag 內 docs/tools/self-learning.md 原文），提案流程只是 `propose` 選項與使用者自寫 skill／顯式 /learn 的路徑，原句將其視為唯一落地路徑屬過度簡化——**已被取代（2026-11-30）**：立即套用只是 `auto` 模式；`propose` 以草稿形式恢復「提案 → 人工審查 → 套用／丟棄」（每個 agent 最多 50 份待審；[skill-workshop 文件](https://docs.openclaw.ai/tools/skill-workshop)、[PR #181747](https://github.com/openclaw/openclaw/pull/181747)，一手、未實測）。quarantine 在現行文件查無；保留十版與 Undo 仍成立 | **預設免人工核准即可寫入**。可選事前審查：設 `skills.write_approval: true` 後，所有 `skill_manage` 寫入（對話中與背景審查都算）先暫存，用 `/skills pending`／`diff`／`approve`／`reject` 處理；範圍比 OpenClaw 只管背景審查的 `propose` 廣，但不涵蓋用一般檔案工具或終端機直接改 skill 檔（[skills 文件](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/skills.md)，官方一手、未實測；2026-12-24 補） |
| 治理 | 可選背景審查；週排程 job 回顧整批 skill、記錄使用與結果、保留專門化 skill、做可還原備份（**已被取代（2026-10-13）**：週排程 curator job `skill-collection-review:<agentId>` 已退場，Gateway 升級時刪除其 cron row、無替代；改為確定性、無排程的未使用 skill 清理取代 LLM curator 週審——30 天無活動即封存、每 agent 每日至多檢查一次、可隨時 restore；舊週審備份 `collection-backups/` 不再被讀取。依據[官方 skill-workshop 文件](https://docs.openclaw.ai/tools/skill-workshop)與 docs/automation/cron-jobs/payloads.md、原始碼 src/cron/system-owned-declaration.ts 三處互證，一手、未實測；變更來自 2026-10-08 主線 [PR #161057](https://github.com/openclaw/openclaw/pull/161057)，自穩定版 v2026.10.5 起生效（2026-10-29 更新，原寫「尚未進最新穩定版 v2026.10.2」），引用前回查官方 releases）。**已被取代（2026-12-24）**：事後整理不再只有封存。自 v2026.11.5（2026-11-17）起，預設的 `auto` 模式每天會為每個 agent 用 LLM 縮短一個超過 12 KB、且一天沒變動的 learned skill，每次用掉二到四次模型呼叫，可用 `openclaw skills workshop restore <name>` 還原；不想讓模型改寫舊 skill，就改用 `propose` 或 `off`（[skill diet 說明](https://github.com/openclaw/openclaw/blob/main/docs/tools/skill-workshop.md)，官方一手、未實測） | Autonomous Curator 評分、合併重疊、封存過時、保護 pinned skill、寫每輪報告（**已被取代（2026-11-30）**：「合併重疊」不是預設行為。預設只做不經 LLM 的確定性封存：14 天未用標 stale、30 天封存；LLM 合併要設 `curator.consolidate: true` 或跑 `hermes curator run --consolidate`，見[官方 curator 文件](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/curator.md)，一手、未實測）。同一份文件也列出回退與鎖定：每次 skill 變更都有紀錄，可用 `hermes curator rollback <entry-id>` 還原單筆，`hermes curator lock <skill>` 則禁止 agent 改動某個 skill（2026-12-24 補） |

也就是說：**Hermes 自動化程度更高、把關更弱；OpenClaw 2.0 自動化較保守、把關更嚴**——**已被取代（2026-10-13）**：此結論建立在 `propose` 流程為 OpenClaw 唯一落地路徑的前提上；2.0 預設即 `auto`，[PR #161057](https://github.com/openclaw/openclaw/pull/161057)（自穩定版 v2026.10.5 起生效；2026-10-29 更新，原寫「主線、尚未進穩定版 v2026.10.2」）更進一步只剩 off／auto 兩種模式、改用事後 Undo 回退制，兩者把關形狀趨同，差別縮為 OpenClaw 有逐版備份＋一鍵 Undo＋變更通知、Hermes 靠 Curator 事後整理（官方文件與 PR 描述一手、未實測）——**已被取代（2026-11-30）**：「只剩 off／auto、兩者趨同」只對預設的 `auto` 成立；v2026.11.5 起 OpenClaw 可再選 `propose`，有事前人工審查（[PR #181747](https://github.com/openclaw/openclaw/pull/181747)）。「Hermes 靠 Curator 事後整理」也要限定為預設只封存、LLM 合併為 opt-in（見上表）——**已被取代（2026-12-24）**：事前審查與事後回退也不是 OpenClaw 獨有，Hermes 有 `skills.write_approval` 與單筆 rollback。兩邊都是預設直接寫入、可另開審查；實際差別是 Hermes 的審查涵蓋較廣，而 OpenClaw 預設每天會用 LLM 縮短一個過大的舊 skill、Hermes 的 LLM 合併預設關閉（依據見上表）。因此不必為了「要人工審查 skill」而排除 Hermes。下段「提案—審查—留痕」的同構比喻與結論節「有審查的建議系統」同受此影響。OpenClaw 的「提案—審查—留痕」模型，與本 vault `vault-lint` 的做法（agent 自主修，但需使用者決策的進 `BACKLOG.md` 並保留去重錨點）同構；Hermes 那種放手模式在本 vault 早有標記的風險——背景 skill-review agent 曾產生非預期副作用，見 [[Hermes-Agent]] 的待查風險。

另一條 Hermes 獨有的軸是 **`llm-wiki` skill**：官方內建（**已被取代（2026-11-09）**：2026-10-29 起改為官方選裝、不再預設載入，見 [[Hermes-Agent]]）、逐字複刻 Karpathy 的 LLM Wiki pattern，也就是本 vault 的同一套方法論（見 [[LLM-Wiki-知識管理模式]]、[[LLM-Wiki-生態實作比較]]）。OpenClaw 的 Memory Wiki 是同名不同源的東西，2.0 之後定位為 built-in Memory 之外「保存人類筆記」的角色，**不宣稱採用 LLM Wiki pattern**——兩者不可混為一談。**已被取代（2026-12-24）**：不宣稱採用該 pattern 仍成立，但 OpenClaw 這側現在也有 agent 維護、附來源的 markdown 知識庫，都要自己開啟。Memory Wiki 會把來源整理成 sources／entities／concepts／syntheses 頁面，人類筆記只是其中保留的區塊（[memory-wiki 文件](https://github.com/openclaw/openclaw/blob/main/docs/plugins/memory-wiki.md)）；v2026.11.5 起另有 Knowledge plugin，要求每條主張附來源、可更正並留歷史，發布時標為實驗性，選它當 memory provider 後就不能自動召回過去的私人對話（[knowledge 文件](https://github.com/openclaw/openclaw/blob/main/docs/plugins/knowledge.md)；兩者皆官方一手、未實測）。

## 安全：縮小但未關閉的差距

OpenClaw 的安全預設一直是它最被詬病之處（The Register 對 2.0 的評語直接是「在悶燒中的安全垃圾場上撒亮粉」）。2.0 補了不少：

- approval 綁定到確切的 request／command／session／人，第一個有效回答即定案，重連不能復活已結案的請求。
- 命令權限可綁定**確切參數與工作目錄**，script-backed 命令會重驗當初審過的位元組。
- 每個 session 可選 read-only／guarded／workspace／full，full 限管理員；per-turn 限制只能收緊不能放寬。
- team-scoped **Secret Store** 區分 Protected 與 agent-readable：受保護憑證可注入 Gateway 託管的 HTTPS 請求，而**不進入模型可見文字**。
- Secret Store 的限制：值在磁碟上**不加密**，只靠 OpenClaw state 目錄的檔案系統權限保護。destination-bound substitution 只適用於 Gateway 託管、且子程序遵守 proxy 設定的 HTTPS 指令；raw socket、容器、遠端 node、provider-native harness、純 HTTP 與 WebSocket 都不在這條路徑內（依 [[OpenClaw-2.0-Release-Notes]] 落地時的說法，未重測）。
- Docker／Podman 沙箱。

但兩個限制未變：**沙箱與 approvals 預設仍為關閉**（要人主動去開）；官方明講 **一個 Gateway = 一個信任域**，opt-in 的角色機制是「同一個受信任安裝內的協作限制」，不是互不信任者之間的隔離牆。真要租戶隔離得開多個 Gateway（稱為 cells）——**已被取代（2026-11-30）**：「開多個 Gateway」仍成立，但實驗性的 `openclaw fleet` 指令已於 v2026.10.5 移除（[updating 文件](https://github.com/openclaw/openclaw/blob/main/docs/install/updating.md)），現行 [trust-model 文件](https://github.com/openclaw/openclaw/blob/main/docs/gateway/security/trust-model.md)不用 cells 一詞，改說以不同 OS 使用者／主機分開跑 Gateway。Hermes 的差異化賣點之一正是「安全預設不假設只有你會碰這台機器」〔Decrypt 綜述，未獨立查證〕。就官方文件看，Hermes 較保守的是指令核准，不是沙箱（2026-12-24 補）：`approvals.mode` 預設 `smart`，危險指令先由輔助模型判斷，低風險放行、明顯危險拒絕、不確定才問人，cron 等無人值守情境預設直接拒絕；OpenClaw 在 Gateway 與 node 上的指令則預設免核准。但 Hermes 的 local backend 同樣直接在主機上執行、沒有隔離，兩邊都要自己開容器或沙箱（[Hermes security](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/security.md)、[OpenClaw trust-model](https://github.com/openclaw/openclaw/blob/main/docs/gateway/security/trust-model.md)，官方一手；未實測，`smart` 判斷得準不準未驗證）。

## 該選哪個

- **要生態、通道廣度、UI 成熟度、多人協作** → OpenClaw。ClawHub 有發布者／版本／安全稽核（Safe／Review／Blocked）契約，plugin 與 MCP 管理進了 Control UI。**已被取代（2026-12-24）**：稽核狀態現為 Pass／Review／Warn／Malicious，另有 Pending 與 Error；官方明說稽核不保證沒有風險，Review 與 Warn 都要先讀 findings 再決定裝不裝（[ClawHub security audits](https://docs.openclaw.ai/clawhub/security-audits)，官方一手）。
- **要自我進化的深度、較保守的安全預設、內建 LLM Wiki 式知識庫** → Hermes。**已被取代（2026-12-24）**：知識庫不再是選 Hermes 的理由，Hermes 的 `llm-wiki` 已改為選裝，OpenClaw 也有要自己開啟的 Memory Wiki 與 Knowledge（見「核心分歧」節末）；安全預設較保守只限指令核准（見「安全」節末）。只有想要照 Karpathy pattern 做的知識庫時，Hermes 才仍是直接的選擇。
- 一句話：**OpenClaw 贏在生態與廣度，Hermes 贏在自我進化與預設不外露**〔Decrypt 稱此為「全年流傳的普遍評價」，屬業界口耳而非測量結果〕。2.0 之後 OpenClaw 把 skill 自我改良補齊，但形狀是「有審查的建議系統」，不是 Hermes 那種放手讓 agent 自己長——**已被取代（2026-10-13）**：見「核心分歧」節，主線已改為立即套用＋Undo 回退、把關形狀與 Hermes 趨同（2026-10-29 補：此改動已隨穩定版 v2026.10.5 發佈，不再限於主線）。**已被取代（2026-11-30）**：取決於模式——預設 `auto` 才是立即套用，v2026.11.5 起選 `propose` 就恢復為有審查的建議系統（[PR #181747](https://github.com/openclaw/openclaw/pull/181747)，一手、未實測）。

遷移成本不對稱值得一提：OpenClaw 2.0 的匯入路徑**可以從 Claude Code、Codex、Hermes 帶記憶進來**（僅記憶，不掃憑證、設定、skill 或任意供應商檔案——**已被取代（2026-11-30）**：「僅記憶」只適用 onboarding 記憶頁與 Control UI 的記憶匯入頁；`openclaw migrate hermes` 還會匯入模型設定、MCP server、`SOUL.md`／`AGENTS.md` 與 skill，互動模式會**詢問是否匯入憑證、預設選是**，可用 `--no-auth-credentials` 排除（[migrating-hermes](https://github.com/openclaw/openclaw/blob/main/docs/install/migrating-hermes.md)）；Claude 匯入也含 MCP 與 skill（[migrating-claude](https://github.com/openclaw/openclaw/blob/main/docs/install/migrating-claude.md)）。官方文件一手、未實測；Hermes 那份在 v2026.8.1 已如此寫，原句建頁時即不完整），Hermes 則有 `hermes import-agent openclaw`（官方 agent-importers plugin；`hermes claw migrate` 為舊拼法、仍可用，2026-10-29 更新）反向匯入 OpenClaw。兩邊互通，鎖定風險低。但 skill 來源不互通（2026-12-24 補）：Hermes v1.1.0（2026-12-23）起不再從 ClawHub 與 skills.sh 搜尋、安裝或更新 skill，已裝的可續用但不再更新，新裝改走 GitHub 路徑 `hermes skills install owner/repo/path-to-skill`；列入撤銷清單的 skill 則拒絕安裝與載入，`--force` 也無效（[release notes](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.0)，官方一手、未實測）。背景是 2026-12 skills.sh 上的大量惡意 skill（[JFrog 報告](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/)），Hermes 自己發布的 skill 索引也曾[列出 1,180 筆約一天](https://github.com/NousResearch/hermes-agent/pull/175314)；官方說排除 ClawHub 是[目錄政策決定，不是指它涉入](https://github.com/NousResearch/hermes-agent/pull/175162)。

## 關聯

- 實跑證詞：[[OpenClaw-與-Hermes-的實地使用心得]]——本頁講官方文件宣稱的能力，該頁講使用者實際跑起來如何（HN 第一手自陳，強度較低故分頁）。最值得對讀的一點：本頁記 OpenClaw 靠 16,977 個 PR 的功能堆積、Hermes 靠 skill 自動累積，該頁顯示這兩條路各自都被使用者抱怨拖慢到維護成本吃掉價值。
- 原始資料：[[OpenClaw-2.0-Release-Notes]]（一手）；Hermes 側見 [[Hermes-Agent-NousResearch]]、[[Hermes-Agent-Kanban]]
- 實體頁：[[Hermes-Agent]]——本頁的 Hermes 側大多取自該頁（附官方連結的條目除外），機制細節不在此重述
- 記憶架構光譜：[[Claude-Code-記憶系統六層比較]]——OpenClaw 的記憶模式即該頁 Level 3 的來源；[[Agent-記憶兩大路線-知識庫與-memory-bank]] 提供「知識資產複利 vs. 工作記憶」的分軸，OpenClaw 的 built-in Memory 偏後者、Memory Wiki 偏前者
- 抽取式記憶的失效證詞：[[Mem0]] 頁記有一名 OpenClaw 使用者棄用 Mem0、回到 QMD 與 prose 摘要的經驗——與本頁 OpenClaw 記憶走 markdown-first 的取向一致（該頁原記為「OpenClaw 作者」，2026-09-02 回查 HN 原留言後更正為使用者）
- harness 框架脈絡：[[Agent-Harness-Engineering-框架綜述]]
- [[Grok-Bot-與-OpenBot-搭配既有-coding-agent]]——同屬常駐 agent 的另一支：雲端託管的 Grok Bot 與團隊平台 OpenBot。
- [[訊息平台到-coding-agent-的獨立-gateway]]——補 OpenClaw Gateway 的 `agentRuntime` 可設 `claude-cli`／`codex` 這一事實，並列出不綁兩家的獨立 gateway。
