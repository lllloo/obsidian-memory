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

兩者同屬「**自架、常駐、會主動找你**」的 personal agent，與跑完即停的 Claude Code／Codex 不同類（分野見 [[Agent-Harness-Engineering-框架綜述]]）。它們的血緣早有紀錄——Hermes 的 `hermes claw migrate` 就是從 OpenClaw 匯入 persona／記憶／skill／config，而 Claude Code 生態的 memsearch plugin 是把 OpenClaw 的記憶架構移植過去（見 [[Claude-Code-記憶系統六層比較]] Level 3）。本頁把兩者拉齊對照。

> **證據強度與時效**：OpenClaw 側以官方 release notes 為準（[[OpenClaw-2.0-Release-Notes]]，一手；官方 blog 亦為一手）；架構定性與競品評語出自 Decrypt 記者綜述（二手、未獨立查證，逐處標註）。**OpenClaw 側本頁描述為 2.0（v2026.8.1）發布當時快照**，之後版本變動以官方 changelog 為準。Hermes 側沿用 [[Hermes-Agent]]，其資料為 **2026-07 快照**，本頁成稿時已兩個月未更新——Hermes 期間若有版本變動不在射程內，引用前宜回查官方文件。標有 2026-12-24 的條目（兩側皆有）、「出身與中立性」列、「核心分歧」節的表格，以及安全、選型、遷移各段附官方連結的句子，依後來回查的官方文件與 release notes，不受上述快照限制。

## 定位與架構

| | OpenClaw | Hermes Agent |
|---|---|---|
| 出身與中立性 | 已移入 **OpenClaw Foundation** 非營利、獨立營運；作者 2026-02 加入 OpenAI，但**專案本身未併入 OpenAI**。不過 OpenAI 是主要捐助者之一，並在公司內設有由作者 Steinberger 帶領的 Claw Labs 團隊，專案的技術決定仍主要由他做，評估中立性時要把這層關係算進去（[基金會公告](https://openclaw.ai/blog/introducing-openclaw-foundation)；官方自述） | Nous Research 開源，MIT 授權 |
| 架構形狀 | **Gateway daemon 與 agent 分離**：Gateway 是通道橋接與安全邊界，agent 掛在其後 | **單體**：對話迴圈、工具派發、記憶收在同一個 agent class〔以上兩格出自 Decrypt 綜述，記者評語為「難擴展但好推理」〕。注意 Hermes 也有獨立的 messaging gateway process（`hermes gateway start`，橋接 Telegram／Discord 等，見 [[Hermes-Agent]]）；「單體」指 agent 內部結構，不是沒有 gateway——差別在 OpenClaw 把 Gateway 設計成信任域與憑證隔離邊界，Hermes 的只是入口（2026-09-23 補）——**已被取代（2026-12-24）**：自 v0.23.0（2026-11-05）起，Hermes 的 gateway 也不只是訊息入口，而是擁有本機所有 session，CLI、TUI、Desktop、編輯器、訊息 bot 與 cron 都以 client 接上（[release notes](https://github.com/NousResearch/hermes-agent/releases/tag/v0.23.0)，官方一手、未實測）。好處是各介面共用同一段對話；兩者都有常駐的中央 gateway，選型時改看信任與權限設計 |

貢獻者人數有**來源衝突**，且衝突發生在兩份官方一手文件之間：官方 [release notes](https://docs.openclaw.ai/releases/2026.8.1) 寫 **987 位**，官方 blog〈[OpenClaw 2.0, Accidentally](https://openclaw.ai/blog/openclaw-2-accidentally)〉寫 **933 位**；Decrypt 與 InfoQ 轉述的是後者，非自行統計（2026-10-13 更正：原誤記為媒體數字；兩份官方原句皆已回讀確認，InfoQ 歸屬由 Decrypt 類推、未回讀）。引用時擇一並標明出自哪份官方文件，勿當定論。

Steinberger 在 2026 年 4 月對安全通報量（投影片寫 69 天 1,142 件）、一個 gateway 一位可信操作者的信任模型與成立基金會理由的自述，見 [[Peter-Steinberger-OpenClaw-的安全通報洪水與基金會治理]]。

## 核心分歧：skill 複利的「放手程度」

兩者現在做的是同一件事——**把成功經驗萃取成可重用的 skill**——但把關形狀相反（**已被取代（2026-12-24）**：兩邊都是預設直接寫入、可另開人工審查，差別見表後說明）：

| | OpenClaw | Hermes |
|---|---|---|
| 落地 | 預設 `auto` 模式**直接套用**，保留舊版、以 Undo 事後回退；可改選 `propose`，背景學習只存待審草稿，由人套用或丟棄（[self-learning 文件](https://docs.openclaw.ai/tools/self-learning)、[skill-workshop 文件](https://docs.openclaw.ai/tools/skill-workshop)，一手、未實測） | **預設免人工核准即可寫入**；可設 `skills.write_approval: true` 做事前審查，對話中與背景審查的 skill 寫入都先暫存，範圍比 OpenClaw 只管背景審查的 `propose` 廣，但不涵蓋用一般檔案工具或終端機直接改 skill 檔（[skills 文件](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/skills.md)，官方一手、未實測；2026-12-24 補） |
| 事後整理 | 除了封存未使用的 skill，`auto` 模式每天還會用 LLM 為每個 agent 縮短一個過大的 learned skill，可還原；不想讓模型改寫舊 skill，就改用 `propose` 或 `off`（[skill diet 說明](https://github.com/openclaw/openclaw/blob/main/docs/tools/skill-workshop.md)，官方一手、未實測） | 預設只做不經 LLM 的確定性封存，LLM 合併重疊要自己開啟；skill 變更可單筆還原，也可鎖定某個 skill 不讓 agent 改動（[官方 curator 文件](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/curator.md)，一手、未實測） |

也就是說：**Hermes 自動化程度更高、把關更弱；OpenClaw 2.0 自動化較保守、把關更嚴**——**已被取代（2026-10-13）**：此結論建立在 `propose` 流程為 OpenClaw 唯一落地路徑的前提上；2.0 預設即 `auto`，後續版本（[PR #161057](https://github.com/openclaw/openclaw/pull/161057)）更進一步改用事後 Undo 回退制，兩者把關形狀趨同，差別縮為 OpenClaw 有逐版備份＋一鍵 Undo＋變更通知、Hermes 靠 Curator 事後整理（官方文件與 PR 描述一手、未實測）——**已被取代（2026-11-30）**：「兩者趨同」只對預設的 `auto` 成立，OpenClaw 可再選 `propose`，有事前人工審查（[PR #181747](https://github.com/openclaw/openclaw/pull/181747)）。「Hermes 靠 Curator 事後整理」也要限定為預設只封存、LLM 合併為 opt-in（見上表）——**已被取代（2026-12-24）**：事前審查與事後回退也不是 OpenClaw 獨有，Hermes 有 `skills.write_approval` 與單筆 rollback。兩邊都是預設直接寫入、可另開審查；實際差別是 Hermes 的審查涵蓋較廣，而 OpenClaw 預設每天會用 LLM 縮短一個過大的舊 skill、Hermes 的 LLM 合併預設關閉（依據見上表）。因此不必為了「要人工審查 skill」而排除 Hermes。下段「提案—審查—留痕」的同構比喻與結論節「有審查的建議系統」同受此影響。OpenClaw 的「提案—審查—留痕」模型，與本 vault `vault-lint` 的做法（agent 自主修，但需使用者決策的進 `BACKLOG.md` 並保留去重錨點）同構；Hermes 那種放手模式在本 vault 早有標記的風險——背景 skill-review agent 曾產生非預期副作用，見 [[Hermes-Agent]] 的待查風險。

另一條 Hermes 獨有的軸是 **`llm-wiki` skill**：官方內建（**已被取代（2026-11-09）**：2026-10-29 起改為官方選裝、不再預設載入，見 [[Hermes-Agent]]）、逐字複刻 Karpathy 的 LLM Wiki pattern，也就是本 vault 的同一套方法論（見 [[LLM-Wiki-知識管理模式]]、[[LLM-Wiki-生態實作比較]]）。OpenClaw 的 Memory Wiki 是同名不同源的東西，2.0 之後定位為 built-in Memory 之外「保存人類筆記」的角色，**不宣稱採用 LLM Wiki pattern**——兩者不可混為一談。**已被取代（2026-12-24）**：不宣稱採用該 pattern 仍成立，但 OpenClaw 這側現在也有 agent 維護、附來源的 markdown 知識庫，都要自己開啟。Memory Wiki 會把來源整理成 sources／entities／concepts／syntheses 頁面，人類筆記只是其中保留的區塊（[memory-wiki 文件](https://github.com/openclaw/openclaw/blob/main/docs/plugins/memory-wiki.md)）；另有實驗性的 Knowledge plugin，要求每條主張附來源，選它當 memory provider 後就不能自動召回過去的私人對話（[knowledge 文件](https://github.com/openclaw/openclaw/blob/main/docs/plugins/knowledge.md)；兩者皆官方一手、未實測）。

## 安全：縮小但未關閉的差距

OpenClaw 的安全預設一直是它最被詬病之處（The Register 對 2.0 的評語直接是「在悶燒中的安全垃圾場上撒亮粉」）。2.0 補了不少，包括 approval 綁定、命令權限綁定參數與目錄、每 session 權限級別、Secret Store 與容器沙箱（見 [[OpenClaw-2.0-Release-Notes]]）；其中 Secret Store 的值在磁碟上**不加密**，只靠 OpenClaw state 目錄的檔案系統權限保護（依來源落地時的說法，未重測）。

但兩個限制未變：**沙箱與 approvals 預設仍為關閉**（要人主動去開）；官方明講 **一個 Gateway = 一個信任域**，opt-in 的角色機制是「同一個受信任安裝內的協作限制」，不是互不信任者之間的隔離牆。真要租戶隔離得開多個 Gateway，以不同 OS 使用者／主機分開跑（[trust-model 文件](https://github.com/openclaw/openclaw/blob/main/docs/gateway/security/trust-model.md)）。共用同一個 Gateway 時還要注意：沒進沙箱的 agent 預設可用 `sessions_search` 搜到同一 Gateway 上所有 agent 的 session，包括其他人的對話，摘錄不遮蔽、可能含憑證，DM 分隔也不限制它；多人共用或分工作／私人 agent 時要自行收緊（[session-search 文件](https://github.com/openclaw/openclaw/blob/main/docs/concepts/session-search.md)，官方一手、未實測；2026-12-24 補）。Hermes 的差異化賣點之一正是「安全預設不假設只有你會碰這台機器」〔Decrypt 綜述，未獨立查證〕。就官方文件看，Hermes 較保守的是指令核准，不是沙箱（2026-12-24 補）：`approvals.mode` 預設 `smart`，危險指令先由輔助模型判斷，低風險放行、明顯危險拒絕、不確定才問人，cron 等無人值守情境預設直接拒絕；OpenClaw 在 Gateway 與 node 上的指令則預設免核准。但 Hermes 的 local backend 同樣直接在主機上執行、沒有隔離，兩邊都要自己開容器或沙箱（[Hermes security](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/security.md)、[OpenClaw trust-model](https://github.com/openclaw/openclaw/blob/main/docs/gateway/security/trust-model.md)，官方一手；未實測，`smart` 判斷得準不準未驗證）。

## 該選哪個

- **要生態、通道廣度、UI 成熟度、多人協作** → OpenClaw。ClawHub 有安全稽核，但官方明說稽核不保證沒有風險，標為 Review 或 Warn 的都要先讀 findings 再決定裝不裝（[ClawHub security audits](https://docs.openclaw.ai/clawhub/security-audits)，官方一手）。
- **要自我進化的深度、較保守的安全預設、內建 LLM Wiki 式知識庫** → Hermes。**已被取代（2026-12-24）**：知識庫不再是選 Hermes 的理由，Hermes 的 `llm-wiki` 已改為選裝，OpenClaw 也有要自己開啟的 Memory Wiki 與 Knowledge（見「核心分歧」節末）；安全預設較保守只限指令核准（見「安全」節末）。只有想要照 Karpathy pattern 做的知識庫時，Hermes 才仍是直接的選擇。
- 一句話：**OpenClaw 贏在生態與廣度，Hermes 贏在自我進化與預設不外露**〔Decrypt 稱此為「全年流傳的普遍評價」，屬業界口耳而非測量結果〕。2.0 之後 OpenClaw 把 skill 自我改良補齊，但形狀是「有審查的建議系統」，不是 Hermes 那種放手讓 agent 自己長——**已被取代（2026-10-13）**：見「核心分歧」節，已改為立即套用＋Undo 回退、把關形狀與 Hermes 趨同。**已被取代（2026-11-30）**：取決於模式——預設 `auto` 才是立即套用，選 `propose` 就恢復為有審查的建議系統（[PR #181747](https://github.com/openclaw/openclaw/pull/181747)，一手、未實測）。

兩邊可以互相匯入，鎖定風險低：OpenClaw 有 [`openclaw migrate hermes`](https://github.com/openclaw/openclaw/blob/main/docs/install/migrating-hermes.md)，Hermes 有 `hermes import-agent openclaw`（舊拼法 `hermes claw migrate`，[官方遷移指南](https://hermes-agent.nousresearch.com/docs/guides/migrate-from-openclaw)）。要留意金鑰會不會被一起帶過去：`openclaw migrate hermes` 的互動模式會**詢問是否匯入憑證、預設選是**；Hermes 反向匯入時預設不帶 API key，例外是全新安裝跑 `hermes setup` 時答應匯入，allowlist 內的金鑰會一併帶入，執行前仍有預覽與確認（官方文件與原始碼 [`setup_agent_import.py`](https://github.com/NousResearch/hermes-agent/blob/main/hermes_cli/setup_agent_import.py) 一手、未實測）。但 skill 來源不互通（2026-12-24 補）：Hermes 自 v1.1.0（2026-12-23）起不再從 ClawHub 與 skills.sh 搜尋、安裝或更新 skill（[release notes](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.0)，官方一手、未實測）。背景是 2026-12 skills.sh 上的大量惡意 skill（[JFrog 報告](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/)），Hermes 自己發布的 skill 索引也曾[列出 1,180 筆約一天](https://github.com/NousResearch/hermes-agent/pull/175314)；官方說排除 ClawHub 是[目錄政策決定，不是指它涉入](https://github.com/NousResearch/hermes-agent/pull/175162)。

## 關聯

- 實跑證詞：[[OpenClaw-與-Hermes-的實地使用心得]]——本頁講官方文件宣稱的能力，該頁講使用者實際跑起來如何（HN 第一手自陳，強度較低故分頁）。最值得對讀的一點：OpenClaw 靠功能堆積（2.0 單次發布併入 16,977 個 PR）、Hermes 靠 skill 自動累積，該頁顯示這兩條路各自都被使用者抱怨拖慢到維護成本吃掉價值。
- 原始資料：[[OpenClaw-2.0-Release-Notes]]（一手）；Hermes 側見 [[Hermes-Agent-NousResearch]]、[[Hermes-Agent-Kanban]]
- 實體頁：[[Hermes-Agent]]——本頁的 Hermes 側大多取自該頁（附官方連結的條目除外），機制細節不在此重述
- 記憶架構光譜：[[Claude-Code-記憶系統六層比較]]——OpenClaw 的記憶模式即該頁 Level 3 的來源；[[Agent-記憶兩大路線-知識庫與-memory-bank]] 提供「知識資產複利 vs. 工作記憶」的分軸，OpenClaw 的 built-in Memory 偏後者、Memory Wiki 偏前者
- 抽取式記憶的失效證詞：[[Mem0]] 頁記有一名 OpenClaw 使用者棄用 Mem0、回到 QMD 與 prose 摘要的經驗——與 OpenClaw 記憶走 markdown-first 的取向一致（該頁原記為「OpenClaw 作者」，2026-09-02 回查 HN 原留言後更正為使用者）
- harness 框架脈絡：[[Agent-Harness-Engineering-框架綜述]]
- [[Grok-Bot-與-OpenBot-搭配既有-coding-agent]]——同屬常駐 agent 的另一支：雲端託管的 Grok Bot 與團隊平台 OpenBot。
- [[訊息平台到-coding-agent-的獨立-gateway]]——補 OpenClaw Gateway 的 `agentRuntime` 可設 `claude-cli`／`codex` 這一事實，並列出不綁兩家的獨立 gateway。
