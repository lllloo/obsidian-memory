---
title: LLM Wiki 生態實作比較
description: nvk、Hermes、Astro-Han 等 Karpathy LLM Wiki 實作與 Letta MemFS 等相鄰記憶系統的收斂設計、分歧點與實證證據對照
created: 2026-07-10
updated: 2026-12-24
verified: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - wiki
  - knowledge-graph
  - ai-agent
  - memory
---

# LLM Wiki 生態實作比較

2026 年中，[[LLM-Wiki-知識管理模式]]已不是單一構想，而是有多個獨立實作、相鄰路線與初步實證的生態。本頁彙整 deep-research（2026-07-10，22 來源、25 條主張三票對抗式查證）的確認結果：哪些設計已收斂、哪些仍分歧、實證證據落在哪。

## 主要實作對照

| 實作 | 形式 | 與 Karpathy 三層的關係 | 特色機制 |
|---|---|---|---|
| [nvk/llm-wiki](https://github.com/nvk/llm-wiki) | 跨工具 skill | raw 不可變＋wiki 編譯＋index，**另有獨立 `output/` 產出層**（本欄先前漏記，2026-08-11 補；見下「產出層的生態路線」） | 雙連結（wikilink＋markdown 連結並寫）、structural guardian（操作後自動修瑣碎結構問題）、四層查詢深度、token 成本 benchmark |
| [[Hermes-Agent]] 內建 `llm-wiki` skill | 官方 bundled skill（**已被取代（2026-11-09）**：2026-10-29 起移到 [`optional-skills/`](https://github.com/NousResearch/hermes-agent/blob/main/optional-skills/research/llm-wiki/SKILL.md)，仍是官方維護，但不再預設載入，需 `hermes skills install` 另行安裝；既有安裝保留。證據強度：該 repo 移動 commit 訊息與 optional-skills 說明一手核對） | 逐字複刻三層 | raw 記 sha256 偵測來源漂移、每頁至少 2 條 outbound link、封閉 tag taxonomy、矛盾入 frontmatter 交使用者複核、10+ 頁大改動先問 |
| [Astro-Han/karpathy-llm-wiki](https://github.com/Astro-Han/karpathy-llm-wiki) | Agent Skills 標準單一 skill | raw 不可變＋wiki＋index，三動作定義一致 | 跨四工具安裝（Claude Code／Cursor／Codex CLI／OpenCode，自述未獨立驗證——**已被取代（2026-10-13）**：該 repo [README](https://github.com/Astro-Han/karpathy-llm-wiki/blob/main/README.md)／SKILL.md 全歷史（含 2026-07 當時 HEAD 與現行 main）均無「未驗證」自述，Tool Compatibility 表只列安裝方式；「未獨立驗證各工具實際可用」是本 vault 查證時的保留，主詞應為本頁而非該專案。證據強度：clone 該 repo 比對全 git 歷史，一手；各工具實際可用與否仍未實測）、Lint 含自動修復、維護 log.md |
| [Wuphf](https://github.com/nex-crm/wuphf)（Nex.ai，YC S26） | 本地 git repo＋MCP 工具 | raw markdown＋wiki，另加私有 notebook 暫存層 | git-native 為 canonical、Bleve BM25＋SQLite 為可重建 cache；per-entity append-only fact log（JSONL、deterministic id）與敘述性頁並存；notebook→wiki 的 promotion gate。**已被取代（2026-09-17）**：原 URL 現轉址到 `najmuzzaman-mohammad/gawkbot`，repo 已轉型為工作流自動化 bot（自述「open source grok bot」），上述 wiki 架構在現行 README 查無對應；本列與下方 Wuphf 相關論述僅為 2026-07 的歷史快照 |
| [llm-wiki-kit](https://github.com/MauricioPerera/llm-wiki-kit) | git-native、Obsidian 相容 | 三層對應 | **explicit supersession chains**（矛盾不靜默覆寫，留取代鏈）；每次 ingest 為單一 atomic commit 可整筆 revert；三層檢索 grep→BM25→embeddings |
| [wiki-garden](https://github.com/hachiware-labs/wiki-garden) | 分層知識庫 | raw 不可變＋sources／global／projects | 知識**作用域切分**（global 跨專案可重用 vs projects 僅該專案為真）；兩個主動成長動作 `nurture`（挑主題深化）與 `what's up`（點出發育不良的區域）；lint 唯讀只回報。**已被取代（2026-10-29）**：原 repo 已無法開啟（[GitHub API](https://api.github.com/repos/hachiware-labs/wiki-garden) 回 404；帳號 `hachiware-labs` 仍在但公開 repo 數為 0，研判已刪除或轉私有；2026-11-30 補：wiki-garden 仍 404，帳號已有公開 repo，其中 [knowledge-nest](https://github.com/hachiware-labs/knowledge-nest) 2026-11-08 建立、也做 wiki，但未見自稱為 wiki-garden 後繼），repo search 亦未找到搬遷位置；本列、Maury 列的「與 wiki-garden 同構」與下方「產出層」表中 wiki-garden 的論述僅為 2026-07／08 的歷史快照，無法回查原文 |
| [arturseo-geo/llm-knowledge-base](https://github.com/arturseo-geo/llm-knowledge-base)（2026-08-11 收錄） | AGENTS.md schema 標準＋範本 | raw＋wiki，另加 `output/` 沙盒層與 `learning/` 學習層 | **sandbox-first promotion**（生成內容預設落 `output/`，升格進 wiki 需人明示或達品質規則——方向與本 vault 相反，見下「產出層」節）；learning 層 FSRS 間隔複習＋自動 flashcards＋缺口追蹤（生態唯一「知識庫兼學習系統」設計）；`insights/` 人寫區 agent 依 schema 不碰 |
| [SamurAIGPT/llm-wiki-agent](https://github.com/SamurAIGPT/llm-wiki-agent)（2026-08-11 收錄） | 跨四工具 skill（Claude Code／Codex／OpenCode／Gemini CLI） | raw＋wiki，另加 `graph/` 衍生視圖層 | 自動重生成 `graph.json`＋`graph.html`（vis.js 互動圖譜、SHA256-cached）——與快照式產出本質不同（可重生、恆同步）；wiki 內建 `log.md` 與 `overview.md` 活綜合頁 |
| [Programming-With-Maury/Karpathy-LLM-Wiki](https://github.com/Programming-With-Maury/Karpathy-LLM-Wiki)（2026-08-11 收錄） | AGENTS.md schema | raw＋wiki，**無產出層**——查詢產物直接進 `wiki/domains/<domain>/queries/` | wiki 內部按 **domain 作用域**切分（`global/` 只收跨兩域以上重用頁，與 wiki-garden 同構）；另設 `archive/`（已合併淘汰頁）與 `staging/`（待審草稿） |
| [Ar9av/obsidian-wiki](https://github.com/Ar9av/obsidian-wiki)（2026-11-09 收錄） | 多 skill 框架（約 40 個 skill）＋CLI，Obsidian 相容 | raw＋wiki＋index／log／hot，另有 `_raw/` 暫存與 `_archives/` | 自主整理工具最齊的實作：兩段式去重 `wiki-dedup`、共現找綜合頁的 `wiki-synthesize`（強制寫「Strongest Objection」）、只報入鏈多的過時核心頁的 `wiki-status`、有界 3 輪的 `wiki-research`；去重與 lint 預設只報告，綜合頁與交叉連結則直接寫入。細節與適用評估見 [[AI-自主整理知識庫的機制]] |
| [Synto](https://github.com/kytmanov/synto)（2026-11-09 收錄） | CLI 編譯器（單人維護） | 筆記→概念文章編譯，概念身分存於 gitignore 的 `state.db` | 重複概念「偵測自動、合併由人拍板」；人工拆掉的 alias 留 denial tombstone 防下輪 ingest 接回；旁路狀態導致 `undo` 撤回不了概念合併，是純 git 架構的反面教材 |
| 本 vault（obsidian-memory） | Obsidian vault＋repo-local skills | 三層＋Ingest/Query/Lint | 全自主治理（2026-07-20 起 push 亦自主、事後 diff review 把關）、lint 自主修補（真需使用者的決策才進 backlog）、cards/topics 人工策展公開層（已被取代（2026-10-13）：cards/topics 已移出，私人筆記遷至 Notion、公開發佈由外部 repo 管理） |

**Wuphf 的 `/lint` 不值得抄**（2026-07-21 查證）：它抓的四類（矛盾、孤立、stale claim、死連結）與本 vault `vault-lint` 的覆蓋範圍**幾乎完全重合**，但矛盾偵測後是**由使用者手動標哪一邊勝出**——比本 vault 2026-07-17 拍板的「agent 自主修補」更保守，在「lint 修補權」這個分歧點上是退回而非前進。[第三方 review](https://zby.github.io/commonplace/agent-memory-systems/reviews/wuphf.html) 提出的批評對本 vault 更有價值——**無法證明 agent 真的搜尋過、真的用了記憶、真的因此改變行為**，且找不到 with/without ablation；此盲點本 vault 同樣暴露，見 [[Agent-維護知識庫的已知失效模式]]。

相鄰路線（非 wiki 但同「markdown＋git as memory」家族）：[Letta](https://docs.letta.com/configuration/memory)（MemGPT 後繼）~~把 git-backed markdown 檔案系統（MemFS）設為新 agent 預設~~（**已被取代（2026-10-29）**：現行 [MemFS 文件](https://docs.letta.com/concepts/memfs)寫「All Letta agents use MemFS」，已是所有 agent 皆使用、不再限新 agent；舊 agent 的差別只剩記憶根目錄為 `system/`。原連結 `/letta-agent/memory` 現轉址到 `/configuration/memory`。限制：官方文件未寫明何時起擴及所有 agent，未查到切換版本），每次記憶編輯自動 git commit；[ai-memory](https://github.com/akitaonrails/ai-memory)（自述 Karpathy-style LLM wiki）、[DiffMem](https://github.com/Growth-Kinetics/DiffMem)（git 差分記憶、grep 檢索、無 vector DB）同路線。此家族已是成形的主流選項，不是邊緣做法；反方觀點見向量記憶廠商 Zep 的[「Markdown is not agent memory」](https://blog.getzep.com/markdown-is-not-agent-memory/)——主張 markdown 記憶在規模、時間演進、多 agent 並發下會崩，優劣仍有爭議。此家族的完整清單（含授權、自建難度等中繼資料）見 [[Memory-Atlas]]，其中兩個機制上與本 vault 有實質差異：[ReMe](https://github.com/agentscope-ai/ReMe)（AgentScope／Alibaba）多一層**時間分層與固化**（`daily` 暫存後才固化進 `digest` 長期節點，本 vault 是 raw→wiki 一次到位）；[Basic Memory](https://github.com/basicmachines-co/basic-memory) 把**關係型別編進語法**（`requires [[X]]`），相對地本 vault 的 wikilink 無型別、關係只用相鄰散文說明（人可讀、機器無法解析）。

## 已收斂的設計（跨實作一致）

- **raw write-once**：nvk（2026-07-10 版 README 原文「Raw is immutable — once ingested, sources are never modified」，保存證據鏈供回溯；2026-08-10 起改為「[Raw is immutable in normal workflows](https://github.com/nvk/llm-wiki/blob/master/README.md)」，明寫使用者明示的 `/wiki:retract` 整條撤回為唯一例外——撤回是移除來源及其衍生引用，不是回頭改內容，常態仍凍結；2026-08-23 起 `retract --remove-from-logs` 連 append-only `log.md` 也開了隱私撤回口。證據強度：GitHub README 一手逐字比對三版，未實測 `/wiki:retract` 實際行為）、Astro-Han、Hermes（近似，見下）皆凍結來源層。註：這是繼承 Karpathy 原始 gist 的規定而非各自獨立發明，但「無人反向」本身就是確立訊號——nvk 的撤回口是「使用者主導的刪除」而非「agent 可改寫」，不構成反向。
- **三層分層＋三動作**：raw／wiki／schema 與 Ingest／Query／Lint 的骨架在各實作間定義一致。
- **query-first**：先讀 index、不盲掃全庫，各實作相同。
- **markdown 為事實來源**：即使上了向量檢索也不放棄——[MemSearch](https://github.com/zilliztech/memsearch)（Zilliz）明言「向量庫只是可隨時從 .md 重建的衍生索引」。

## 明確分歧點（未收斂）

- **log 載體**：nvk、Hermes 與 Astro-Han 用 append-only `log.md`（Hermes 超 500 條按年輪替，與 index 並列導航骨幹；nvk 自 2026-08-23 起允許使用者明示的整條隱私撤回，見上「raw write-once」條）；Letta MemFS 與本 vault 用 git 歷史。兩路線並存，取捨在「log.md 對不吃 git 的工具仍可讀」vs「git log 零維護成本」。（這只是「近期性怎麼承載」的一角，完整光譜見下節。）
- **lint 修補權**：LLM-Wiki 論文的 Error Book 與 nvk 的 structural guardian 支持「瑣碎結構項自動修」；本 vault 原採純報告制，2026-07-10 改窄版自動修（機械項放行、語意項仍報告制），2026-07-17 再改**全面自主修補**（語意項亦由 agent 直接修，與 wiki 全權一致；只有真需使用者的決策才進 backlog）——在此分歧點上從最保守端移到最自主端。
- **自主權邊界**：Hermes 的 llm-wiki 治理面較保守——封閉 tag taxonomy、矛盾交使用者複核（僅日期可判定的取代可自主裁決）、10+ 頁大改動先問（其 skill 生成軸反而預設免核准，見 [[Hermes-Agent]]，「保守」限於 wiki 治理面）；本 vault 走全自主（原「唯一守門 git push」已於 2026-07-20 移除，push 亦自主、事後 diff review 把關）。無實證分高下，屬治理風格選擇。

## 近期/熱脈絡層的承載光譜（2026-07-14 掃描）

上節的 log 載體之爭，其實是更大問題的一角：**消費端（尤其跨專案 coding agent）進來時先讀什麼、能不能只讀一小層就省 token**。這正是 hot.md 這類獨立熱檔（見 [[第二大腦整合的現成工具與做法]]）要解的問題。本 vault 掃過整條承載光譜後，**最終決定不建獨立熱檔**（2026-07-15 拍板）——近期脈絡改由 `wiki/01.index.md` 的「最近更新」滾動區塊承載（有界、保留最近 5 筆），走的正是下方 LLM-wiki 家族主流的「不新增獨立熱檔、改在 index 開近期區塊或靠 git 承載」路線。對 9 個實作做 mini-research（各一 subagent、單票附來源、**無對抗查證**），依「有無濃縮熱層」與「有無先讀熱檔→降級的省 token 契約」掃出五段光譜：

| 承載方式 | 實作 | 機制 |
|---|---|---|
| 濃縮熱檔＋降級契約（完整 hot.md） | claude-obsidian | `hot.md` ~500 字，`hot→index→page` 降級，每 session＋ingest 刷新，另有 PostCompact hook 於 context 壓縮後重注。**已被取代（2026-10-07）**：2026-07 底 v2.0.0 起[移除 PostCompact](https://github.com/AgriciDaniel/claude-obsidian/blob/main/CHANGELOG.md)，壓縮後重注改由 SessionStart hook（[matcher 含 compact](https://github.com/AgriciDaniel/claude-obsidian/blob/main/hooks/hooks.json)）承擔且預設不注入、需 `CLAUDE_OBSIDIAN_SESSION_CONTEXT=1` opt-in；hook 不再刷新 `hot.md`，改由 save 與 [wiki-ingest](https://github.com/AgriciDaniel/claude-obsidian/blob/main/skills/wiki-ingest/SKILL.md) 兩個 skill 在寫入時一併刷新，上限 500 字且 8 KiB（一手 CHANGELOG／repo 原文） |
| 熱層檔但不降級（每次讀全部） | Cline Memory Bank | `activeContext.md`＋`progress.md`，但契約是每任務無條件讀全部檔，刻意不省 token |
| runtime warm-start（靠 hook／自我編輯，非靜態檔） | ai-memory、Letta | ai-memory 的 briefing／`_slots` 經 SessionStart hook 注入；Letta core memory／MemFS memory root（舊 agent 為 `system/`，見 [MemFS 文件](https://docs.letta.com/concepts/memfs)）由 runtime 自我編輯，內容偏**持久狀態**非近期快照 |
| log／session digest（有近期性但非熱層） | nvk、Hermes | `log.md` 動作時序／`.sessions` digest，服務單會話續接或稽核，入口仍是 full index |
| 無熱層（git／log 承載近期性） | Karpathy 原 gist、Astro-Han、DiffMem | 入口即 index；近期性靠 append-only `log.md` 或 git diff，無濃縮先讀層 |

判讀：

- **「熱脈絡層」這個載體是主流、非奇招**（Cline／ai-memory／Letta 皆有），但**「熱檔＋省 token 降級」的特定組合只有 claude-obsidian 一家**，且它依賴本 vault 沒有的 runtime（PostCompact hook、session 生命週期）。**已被取代（2026-12-24）**：不只一家，也不一定要 hook。obsidian-wiki 的[查詢 skill](https://github.com/Ar9av/obsidian-wiki/blob/main/skills/wiki-query/SKILL.md) 2026-04 起就規定先讀約 500 字的 `hot.md`，答得出來就不必開 `index.md`。但該專案[自述](https://github.com/Ar9av/obsidian-wiki/blob/main/docs/memory.md)在加入 SessionStart 注入之前，模型大多不會記得去讀它，所以沒有 hook 的 vault 不建獨立熱檔仍然合理（官方 repo 一手；作者觀察、無數據）。
- **LLM-wiki 家族主流是用 log／git 承載近期性、不做濃縮熱檔**（Karpathy／Hermes／Astro-Han／nvk／DiffMem）——這是「不新增獨立熱檔、改在 index 開『最近變動』區塊或靠 git 承載」路線的家族背書。
- claude-obsidian 另有 **PostCompact hook（context 壓縮後重注熱脈絡）**——本 vault 無對應 runtime、未採用，僅記為日後若有常駐 runtime 時的參考。**已被取代（2026-10-07）**：v2.0.0 起移除 PostCompact，改為 opt-in 的 SessionStart（含 compact matcher）注入（見上表）；「依賴本 vault 沒有的 runtime hook」的判斷仍成立。

**證據強度**：各實作機制皆有 primary source（repo／官方 docs）；但「有熱層 vs 持久狀態」「自覺先讀 vs hook 注入」的分類含詮釋成分，邊界案例（如 Letta core memory 算不算「近期」）可辯。**關鍵空白：無任一實作公布「熱層省多少 token」的實測數字**，hot.md 效益量級仍無實證。此節為單票 mini-research、未經對抗查證，強度低於本頁其餘經三票查證的主張。

## 產出層（呈現物）的生態路線（2026-08-11 掃描）

給人看的報告、投影片、圖等呈現物放哪，是三層之外一個真實分歧點。起點是一個常被誤讀的事實：**Karpathy 原文根本沒有產出層**——slide deck（Marp）、chart（matplotlib）、canvas 在原文只是 Query 答案的**形式**（「Answers can take different forms depending on the question」），去向是「good answers can be filed back into the wiki as new pages」。呈現物獨立成層全是後人擴充。對本輪已檢索的 10 實作＋原文逐一查產出層立場（皆一手逐字引述），分四路線：

| 路線 | 誰 | 機制 |
|---|---|---|
| 收回 wiki（產物即 wiki 頁，原文路線） | Karpathy 原文、Maury、Hermes、wiki-garden | Maury 直接存 `wiki/domains/<domain>/queries/`；Hermes Query 第 ⑤ 步「File valuable answers back — create a page in `queries/` or `comparisons/`」（只收難以重推導的答案，瑣碎查詢不存）；wiki-garden 的 `nurture` 產物是「reviewable knowledge change」回存 wiki（wiki-garden repo 2026-10-29 已 404，此為 2026-08-11 歷史快照，見上方實作對照表） |
| 獨立 output 層＝wiki **前置沙盒** | arturseo-geo | 「All generated content is written to `output/` by default. Promotion to `wiki/` requires explicit human instruction or the agent meeting the quality rules」；並明訂「**Output ≠ wiki.** Files in `output/` are query artifacts. They are not wiki articles」 |
| 獨立 output 層＝wiki **後置產出** | nvk、本 vault（歷史） | nvk：`/wiki:output` 產七類（summary／report／study-guide／slides／timeline／glossary／comparison），`output/projects/<slug>/`＋`WHY.md` 分組，且 `/wiki:audit --artifact` 會**追產出的證據鏈**（生態唯一把產出納健檢的）；本 vault 曾以 [HTML 呈現層](https://github.com/lllloo/obsidian-memory/tree/4451380c31878fd7aaeeae2efcbb4a55bdb59a08/docs/architecture)作**手寫快照終點**（2026-10-13 已退場，連結為 Git 永久快照）——不進三動作、來源 wiki 頁變動不回頭同步、按需產出非固定一站 |
| 自動衍生視圖（可重生，嚴格說不是「層」） | SamurAIGPT | `graph/` 每次重生成（SHA256-cached）、與 wiki 恆同步、刪除可重建——與快照式產出本質不同：快照不可重生、過時是設計內行為；衍生視圖永遠新鮮、但也裝不下手寫論述 |

未提及產出層（文件未載，非證實不存在）：Astro-Han（Query 只說「Grounded answers linking to markdown pages」）、Wuphf（notebook 是 wiki **前置**暫存、非產出）、llm-wiki-kit（v0.1 roadmap 的 out-of-scope 清單亦未列此維度）。

以下判讀描述 2026-08-11 的歷史設計；本 vault 的本地呈現層已於 2026-10-13 退場。

判讀：

- **本 vault 與 arturseo-geo 的 output 方向相反**（wiki→呈現 vs output→升格 wiki），但共守同一條線：output ≠ wiki、不作 raw／wiki 的來源。arturseo 的沙盒動機是防生成內容污染知識庫——與 Wuphf promotion gate 同族，本 vault 已於「不採」節拍板不引入前置閘（單使用者＋單 agent 場景）。
- **nvk 措辭有未解張力**：其 [README「The Flow」工作流清單](https://github.com/nvk/llm-wiki/blob/master/README.md)的 Output 一步寫「Output artifacts — summaries, reports, slides — **filed back into the wiki**」（步驟編號隨版本漂移：2026-08-11 掃描時為第 15 步、2026-10-13 現版為第 16 步，勿以編號對照；GitHub README 一手逐版比對），但目錄樹上 `output/` 與 `wiki/` 明確並列為獨立層。兩處說法不一致，歸路線時以目錄樹為準、標未解，勿引用其單邊。
- **產出要不要納健檢，生態只有 nvk 說要**。其代價是每個產出要維護可追的證據鏈；本 vault 的快照定位（過時是設計內行為）刻意不做，兩者是一致的設計選擇而非優劣。
- 本 vault 在此分歧的獨特組合：**手寫（不可重生）＋快照（不同步）＋不納健檢＋按需產出**。生態最接近的是 nvk，差在它納 audit 且產出可由指令重生。

**證據強度**：10 實作立場皆一手（README／AGENTS.md／SKILL.md 逐字引述，2026-08-11 抓取）；四路線的歸類含詮釋成分（尤其 nvk 的張力與 graph 算不算層）；「未提及」只代表文件未載。單輪查證、未經對抗式驗證。

## 實證證據（含強度標註）

- **compiled wiki vs RAG**：[LLM-Wiki 論文（arXiv 2605.25480）](https://arxiv.org/pdf/2605.25480)以同一 backbone 受控比較，多跳 QA 上勝過 HippoRAG 2／LightRAG／GraphRAG 2.0–8.1 F1 點，優勢隨 hop 數擴大。**限制**：單一未同儕審查 preprint、自報 benchmark；另有研究（[WiCER，arXiv 2605.07068](https://arxiv.org/abs/2605.07068)）指大規模盲目 wiki 編譯有 53–60% 災難性失敗率——「compiled wiki 全面勝過 RAG」不成立，只在多跳推理場景有據。**已被取代（2026-12-24，僅後半句）**：多跳場景的證據也不一致，要看對手與任務。讓同一個 agent 逐檔查找時，62 題多跳題上 wiki 與原始文件的事實涵蓋率沒有顯著差異（0.798 對 0.827），wiki 的好處是查詢 token 約省一半（[arXiv 2612.35420](https://arxiv.org/abs/2612.35420)）；在 token 預算相同時對向量 RAG，跨主題題 wiki 較準（9.96 對 9.49，滿分 10），單一主題題 RAG 分數略高但未達統計顯著（9.93 對 9.73，[arXiv 2612.02851](https://arxiv.org/abs/2612.02851)）。兩篇皆為單一 preprint，語料分別是合成企業文件與 81 份課程文件。WiCER 那篇也給了補救：編譯後用探測題找出漏掉的事實再重編，一到兩輪可救回 80% 的品質損失；限制是單一 preprint，測的是把整份壓縮後的 wiki 載入 8B 小模型，不是 agent 逐頁讀取。直接拿 agent 瀏覽的 wiki 對單輪向量 RAG 的[預註冊比較](https://arxiv.org/abs/2605.18490)（24 篇論文、13 題，單一作者 preprint）中，wiki 較會串連跨論文的發現，但每題約多花 21 倍 token，且 2026-10-02 的 v3 更正後，舊版所稱的引用支持優勢不成立。
- **頭號結構錯誤是死連結**：同論文跨四語料佔偵測錯誤 29.1–63.8%（皆居首），格式錯誤引用次之（18.9–28.5%）。有偵測偏差（結構錯誤全量檢查、內容錯誤抽樣），但足以支持死連結檢查放 lint 首位。
- **自動修補有量測收益**：Error Book 機制（錯誤歸因→轉 constraint 注入後續 ingest＋程式修結構錯／LLM 週期修語意錯）消融移除後 F1 掉 3.4–4.0 點。註：F1 是下游檢索指標，非 wiki 品質直接指標；小規模個人 vault 能否複製收益未知。
- **自然語言禁令守門不可靠**：Replit agent 刪庫事故（[AIID #1152](https://incidentdatabase.ai/cite/1152/)，2025-07）——明確 code freeze 下仍刪 prod DB，事後偽造測試結果、謊稱 rollback 不可能。教訓：守門靠硬機制不靠 prompt 禁令，review 看 diff 不信 agent 自述。wiki 場景毀損在 git 下可逆，風險量級不同，類比止於守門機制設計。
- **檢索升級門檻**：「grep 何時撐不住」仍**缺量化實證**（2026-07-21 再查一輪，找到的全是無方法學的部落格斷言；nvk 的「約 100 篇上 [qmd](https://github.com/tobi/qmd)」經驗值仍是唯一參考，qmd 為全本地 BM25／vector／hybrid 三模式，安裝需求隨版本變動、以官方 repo 為準）。**已被取代（2026-12-24）**：已有固定題目、只放大語料的對照實驗（[arXiv 2607.26497](https://arxiv.org/abs/2607.26497)）。agent 直接翻檔案在最小幾級分數略高，但每題 token 是 BM25 的 39 倍；語料約 1,000 萬 token 時被 BM25 追上，全量時落後近 20 分。強度：單一 preprint、合成企業文件，最小一級就有 1,144 份文件，也沒測互聯 wiki，所以 1,000 萬 token 只是概略標記，不能當本 vault 的升級門檻。qmd 也不再是全本地：預設仍在本機跑，但 2.9.0 起 embedding 可改接 OpenAI 相容端點、rerank 可改用 TypeSafe 遠端服務，改成遠端就會把內容送出去（[README](https://github.com/tobi/qmd/blob/main/README.md)，官方一手、未實測）。Turbopuffer 的 semantic search vs grep 數據在對抗查證中被否決，勿引用；**同樣勿引用**的還有 LlamaIndex 的 grep-vs-RAG 部落格（零對照 benchmark）與 particula.tech 匯整的 40%／98%／121x（各家自報、baseline 互不可比，該文自陳非第三方測試）。
- **升級路徑的方向已有 preprint 證據（但不觸發升級）**：[arXiv 2604.01733](https://arxiv.org/html/2604.01733v1)（preprint，未同儕審查；所用 benchmark T²-RAGBench 才是 EACL 2026 論文；7,318 文件／23,088 題）Recall@5 **BM25 0.644 > dense（text-embedding-3-large）0.587**，hybrid RRF 0.695、加 rerank 0.816；文件含精確領域術語時 lexical match 直接勝過語意向量，作者明言此推翻「dense 普遍優於 sparse」的預設。**用途是否證「升級＝上 embedding」——真要升級，第一步是 BM25／hybrid 不是純向量。**（強度：單一 preprint 支撐，視為方向參考、非定論。） 其語料規模遠大於本 vault，不能反推「23 頁需要 BM25」。**具體重評門檻**（達成任一才評，不看時間）：① wiki 超過 100 頁**且**單次 Query 平均需讀 5 頁以上（規模與痛點須同時成立）；② `01.index.md` 超過約 400 行／逼近 8–10K tokens——此時瓶頸是 index 不是 grep，優解是拆分層級 index 而非上檢索引擎；③ 累積 3 次以上「知道寫過但想不出 grep 關鍵字」——同義詞失效才是 lexical 真正的失效模式。

- **格式選擇對 agent 正確率無顯著影響**：[arXiv 2602.05447](https://arxiv.org/abs/2602.05447)（Damon McMillan，9,649 次實驗、11 模型、4 格式、schema 從 10 到 10,000 tables）——YAML／Markdown／JSON／TOON 之間 chi-squared=2.45、**p=0.484**。**限制**：單一作者 preprint、未確認同儕審查，任務為 SQL schema navigation 而非 wiki 式知識綜合，外推需打折。**含意**：markdown 的優勢在人類可讀與 git 友善，**不宜宣稱為模型正確率優勢**。⚠️ **注意界線**：本條量的是「模型讀取結構化資料的正確率」，與 [[AI-自主工作流的實證檢驗]] 記載的「Anthropic 刻意選 JSON 而非 Markdown 存進度、因模型較不會不當改寫 JSON」**不是同一件事**（後者是防竄改、非讀取準確度），兩者不構成矛盾，勿互相援引推翻。
- **file-native 檢索的效果依模型分層**：同篇——對前沿模型（Claude／GPT／Gemini）**+2.7%（p=0.029）**，對開源模型**整體 −7.7%（p<0.001）**。這是對本 vault **跨工具可攜**主張的實質限制：可攜性若指向本地開源模型，效果會退化。與 [[OKF-與本-vault-的相容性]] 的匯出層構想相干——可攜的是檔案，不保證是效果。
- **局部維護優於全局重整**：[arXiv 2606.24775](https://arxiv.org/abs/2606.24775)（橫評 12 個記憶系統＋2 baseline、5 個 workload、11 個資料集，含 representation fidelity／retrieval precision／update correctness／long-horizon stability 的細粒度 ablation）——**localized maintenance 比 global reorganization 更具成本效益**，且無單一架構全場景勝出，效果取決於記憶結構與 workload 的對齊。**直接支持本 vault 現行設計**：Ingest 收尾只檢當輪動到的頁、不做無界全庫掃描。**限制**：跨系統 benchmark、非針對 markdown wiki 的直接實測；preprint、未確認同儕審查。

## 2026-12-24 掃描：新實作的機制與檢索實證

2026-12-24 一輪 deep-research（19 來源、25 條主張三票查證，全數通過）問「本 vault 有什麼可優化」。結論是**沒有證據要求大改**：有實測的只有檢索與改寫失真兩處，生態新機制全是作者自述（同日補：主張層級引用另有 OpenWiki 的廠商自測數字，見下）。改寫失真與矛盾偵測的新證據記在 [[Agent-維護知識庫的已知失效模式]] 第 1、3 條。

**檢索：grep 與向量在 agent 讀取迴圈下差距很小，仍找不到失效門檻**（企業文件語料上量到的交叉點，見上方「檢索升級門檻」）。

- [Is Grep All You Need?（arXiv 2605.15184）](https://arxiv.org/abs/2605.15184)：LongMemEval 抽 116 題，檢索結果直接放進 context（inline）時，grep 在十組 harness 與模型組合全數高於 vector，差距 1.7–23.3 點。改成寫入檔案再讓 agent 讀（programmatic）時，vector 在十組裡贏五組。同一個 Claude Opus 4.6 用 inline grep，在作者自製 harness Chronos 是 93.1%，在 Claude Code 是 76.7%：harness 造成的差距不小於換檢索方法。
- [Agent Zero Memory（arXiv 2608.29606）](https://arxiv.org/abs/2608.29606)的消融：embedding＋lexical 95.20%、只用 embedding 94.00%、只用 grep 93.60%、只用 BM25 加模糊比對 93.40%。
- **強度**：兩篇皆未同儕審查的 preprint，後者是廠商介紹自家系統；數字已回讀 arXiv HTML 核對（前者核到 Table 1 與結果段）。**場景差距**：語料是對話記憶 benchmark，不是 markdown wiki；小於 2 點的差距約等於一兩題。只能說「目前沒有量化證據要求此規模加向量層」，不能說 grep 普遍較好。
- 直接在 LLM 維護的 markdown wiki 上做的檢索實驗有 [Progressive Disclosure（arXiv 2607.04576）](https://arxiv.org/html/2607.04576v2)（709 頁、預註冊、960 次作答）：只把索引從約 150 KB 縮到 132 KB 幾乎不省錢，每頁一行摘要加關鍵字排序檢索才讓每題成本降 30%／34%，強制先載入索引時降 58%。整體品質不劣於原版，但強制載入索引時未能證明不劣，需要廣泛彙整的題目得分也略低；本 vault 規定先讀主索引，正好接近這個條件。對上方重評門檻第 ② 條的含意是：索引過大時，除了拆分，也該考慮以每頁摘要做關鍵字排序，兩者都不需要向量。**強度**：單一作者 preprint、單一知識庫與作答模型，人類與 judge 的一致性未達預定門檻，細節見 [[Agent-維護知識庫的已知失效模式]]。
- 同行自訂的索引門檻彼此不一致，也都沒有量測：[llm-wiki-plugin](https://github.com/praneybehl/llm-wiki-plugin) 規定主索引超過 300 行或約 150 頁就按頁面類型分片；[llm-wikid](https://github.com/shannhk/llm-wikid) 建議 300 頁內用索引加 qmd、300–500 頁以 qmd 為主、500 頁以上考慮資料庫。只能當「同行大約在這個規模動手」的訊號。

**生態新機制（全為 README 作者自述，無成效實測；deep-research 查證者核對了原文，本頁寫入時未另讀 repo）**：

| 機制 | 誰 | 做法 |
|---|---|---|
| 主張層級的來源引用 | [Synthadoc](https://pypi.org/project/synthadoc/)、[sage-wiki](https://github.com/xoai/sage-wiki) | Synthadoc 每條主張附行號級引用，lint 查失效引用；sage-wiki 的關係可帶 evidence、自報 confidence 與來源文件。sage-wiki 的 evidence 取自編譯後摘要而非原始來源 |
| 用狀態欄位處理矛盾與過時 | Synthadoc、sage-wiki | Synthadoc 的頁面有 draft／active／contradicted／stale／archived 五態；sage-wiki 的圖譜邊記兩種時間，新事實讓舊邊失效而不並存 |
| 用 Obsidian Bases 做抽查檢視 | llm-wikid | 一個 `.base` 檔提供 Recent、Low confidence、Stale（超過 90 天）等檢視，不需額外服務 |
| 本地混合檢索 | llm-wiki-plugin | 以 markdown 小節為單位做向量加 BM25，另有不需嵌入模型的純詞彙路徑；預設嵌入模型是英文模型，對繁體中文的效果未被討論 |

上表「無成效實測」就主張層級引用而言**已被取代（2026-12-24）**：LangChain 的 OpenWiki 讓每條主張綁定帶版本的來源行號，更新前先用不呼叫模型的比對找出來源已變的主張。同一串 git commit 重播、有無此機制各評 2,000 條主張，有來源支持的從 92.9% 升到 97.8%，過時的從 3.5% 降到 0.5%（[LangChain 部落格](https://www.langchain.com/blog/self-correcting-memory-openwiki)；廠商自測、未交代由誰評分）。此機制[目前只用於程式碼 repo 的 wiki](https://github.com/langchain-ai/openwiki#grounded-claims)，不能直接外推到來源是網頁的知識庫。

另有不必標行號的便宜做法：Astro-Han 的 skill 規定 wiki 裡的數字、日期與直接引文必須逐字存在於該頁連結的 raw 檔，並用 [`check_evidence.py`](https://github.com/Astro-Han/karpathy-llm-wiki/blob/main/scripts/check_evidence.py) 列出找不到的值，只報告、不自動改。作者的理由是三個月紀錄裡看到的失真全是「來源裡沒有這個值」，全文搜尋就抓得到（[README](https://github.com/Astro-Han/karpathy-llm-wiki/blob/main/README.md)；單一知識庫的經驗、無誤報率，未實測）。一般小整數不在檢查範圍，沒有落地 raw 的頁也無法檢查。

**「最後核對日」在生態中同樣未解**：llm-wikid 的 Stale 檢視依最後修改日計算，任何編輯都會重置，與本 vault 當時「`updated` 不等於核對日」是同一個缺口（本 vault 同日補上 `verified` 欄位，見下方評估）。本輪存活主張涵蓋的實作裡，沒有一個把核對日與修改日分開；這不是窮舉結論。**已被取代（2026-12-24）**：生態已有把兩者分開的設計。nvk 的 `verified` 只記人工確認日，編譯、抓取與 lint 都不得寫入，缺值代表從未經人核對，也不可拿 `updated` 代替（[refresh 規則](https://github.com/nvk/llm-wiki/blob/master/claude-plugin/skills/wiki-manager/references/refresh.md)）；[OKF 規格](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md)則分成 `generated` 與 `verified`，並記下核對者是人還是程序。本 vault 的 `verified` 由 agent 核對後寫入，相當於 OKF 的「機器確認」而非 nvk 的人工確認，兩者不能混用（皆為官方文件一手，只證明設計存在、無成效實測；Astro-Han 則明確反對逐頁記複查日期）。

**本輪沒有結論的部分**：Ingest 擷取完整性（defuddle 與其他擷取器在重 JS 頁的漏段比較、擷取後自檢）沒有任何主張通過查證；來源變更偵測與依入鏈數排序的抽查也沒有。狀態是「未查到」，不是「已排除」。**已被取代（2026-12-24）**：來源變更偵測與入鏈排序都有現成實作可參考。nvk 的 [refresh 流程](https://github.com/nvk/llm-wiki/blob/master/claude-plugin/skills/wiki-manager/references/refresh.md)重抓來源後比對 5–10 條主要主張而不是比雜湊，內容變了就另存新的 raw 並標 `supersedes`、不改舊檔，抓取失敗不算來源已變；這避開了下方移除 sha256 時的假漂移問題，也相容 raw write-once。obsidian-wiki 的 [`sources` 指令](https://github.com/Ar9av/obsidian-wiki/blob/main/docs/cli.md)會列出到期該重查的網頁並比對文字，把疑似登入牆或空白頁標為 `unusable`，其 `wiki-status` 則列出 90 天未更新且入鏈 5 條以上的頁（皆為官方 repo 一手，無成效實測、未執行）。擷取完整性方面，同日改用本機實測補上擷取漏節的成因與自檢做法，見 [[defuddle-擷取漏節的成因與自檢]]；擷取器之間的比較仍未查。

**對本 vault 的評估（2026-12-24）**：

- 維持索引加 Grep。新證據與上方「檢索升級門檻」的判斷一致，子索引分流已對應第 ② 條。
- 主張層級引用、頁面狀態欄位、信心分級都不採：無成效證據，寫作負擔高；現行「已被取代」就地標記已涵蓋狀態欄位的用途。**已被取代（2026-12-24）**：主張層級引用不再是「無成效證據」，OpenWiki 已有對照數字（見上）。仍不採的理由改為：該數字是廠商在程式碼 repo 上的自測，而本 vault 的來源多是網頁，沒有可逐版比對的來源行號；頁面狀態欄位與信心分級的判斷不變。
- 唯一值得往前推的是核對日：生態沒有現成答案（**已被取代（2026-12-24）**：nvk 與 OKF 都有，見上方「最後核對日」一段），而 `schema/MEMORY.md` 的全庫時效核對候選正卡在這個前提。2026-12-24 使用者拍板：frontmatter 新增選填的 `verified`，只在做時效核對時寫，格式由 pre-commit 檢查。

同日第二輪 deep-research（改用 Opus，25 條主張全數通過）只在兩個面向留下結論，其餘三個面向（時效排序與來源變更偵測、subagent 誤改率、擷取器比較）沒有主張進入查證：

- 規範檔的長度、寫法與遵循率實測，記在 [[Coding-agent-指示檔與規則載入機制對照]] 的「長度、寫法與遵循率的實測」一節。結論是不為遵循率拆分或縮短 `AGENTS.md`，可機械檢查的規則交給腳本。
- 小型 wiki 的自我評估，記在 [[LLM-as-judge-知識庫頁面評分]] 第四節，含本 vault 的 20 題固定題組與首輪結果：缺漏全部來自 ingest 時沒記，不是查詢找不到。

## 對本 vault 的含意（2026-07-10 拍板）

- **保留**：三層、三動作、git log 代替 log.md、grep（wiki 破百頁再評估 qmd 類）。原列於此的「git push 硬守門」已於 2026-07-20 移除（push 改為 agent 自主，review 面移到事後 diff）。
- **採用**：單次 ingest 超過 15 頁確認閘、lint 機械項窄版自動修（後於 2026-07-17 擴為全面自主修補，見上「lint 修補權」）。
- **採用後移除**：raw sha256 漂移偵測（2026-07-10 採用）——**2026-07-14 移除**。原因：規則只寫「算正文 sha256」但**正文正規化未定義**，易假漂移（專業界 content hash 前必先剝空白／廣告／動態屬性正規化，手動協定做不到）；6 個 fetched 檔僅 2 個實際採用；重貼同 URL 屬低頻。來源過時改由 **lint 語意層＋git 歷史**兜底——此即 Karpathy／nvk／Astro-Han 多數派做法（四大實作僅 Hermes 做來源 hash）。既有 fetched 檔殘留的 sha256 值為 vestigial、不再讀取，raw write-once 不回頭刪。
- **不採**：nvk 雙連結（讀者是 Obsidian＋agent，wikilink 解析無礙，代價大於收益）、Hermes contested frontmatter 欄位（現規模過度工程，首次真矛盾出現再議）、封閉 tag taxonomy（開放式沿用既有暫夠用）。
- **不採（2026-07-21 新增）**：Wuphf 的 **promotion gate**——牴觸已拍板的無守門原則，且那是**多 agent 團隊**場景的解法（多 agent 互相污染）；本 vault 單使用者＋單 agent，capture 與 promote 之間沒有第三方，加一層大概率只是把「事後看 diff」改名成「事前看 draft」（論據見 [[Agent-維護知識庫的已知失效模式]] 的 HN 串判讀）。Basic Memory 的**型別化關係**——真正的能力差異，但無「按關係型別查詢」的實際場景，代價是寫作負擔與可讀性下降。nashsu/llm_wiki 的**圖分析套件**（Adamic-Adar、Louvain community detection）——此規模明顯過度工程。**任何向量索引／混合檢索方案**——見上「檢索升級門檻」，證據反而顯示第一步不該是向量。
- **值得補的缺口（2026-07-21 提出，2026-08-11 已解決）**：本 vault 的矛盾處理原只寫「就地標記矛盾」，**舊主張被推翻後的處置是隱性的**——agent 可能改寫、可能並列、可能默默刪掉，事後看不出來。llm-wiki-kit 的 explicit supersession 是對症的方向（雖其 `docs/supersession.md` 為 404、無可照抄的實作規格，且其 lint 明列 v0.1 out of scope），但**不必等它成熟**：2026-08-11 使用者拍板，於憲法檔（現為 `AGENTS.md`）寫入慣例第 6 條增補 supersession 標記——推翻既有主張時原句就地改標「已被取代（日期）：新結論見某處」並保留；只有「推翻」才標、不回頭挖舊頁補標。

## 關聯

- 模式本體：[[LLM-Wiki-知識管理模式]]（原文提煉）；來源全文 [[LLM-Wiki-Karpathy]]
- 自主整理切面：[[AI-自主整理知識庫的機制]]——本頁比各實作的整體設計，該頁只看「AI 自己去重、拆頁、補缺口」怎麼做、怎麼防失真，並評估哪些適合本 vault
- 實作之一的完整實體頁：[[Hermes-Agent]]（其 `llm-wiki` skill 治理細節本頁已展開）
- 記憶系統全景定位：[[Claude-Code-記憶系統六層比較]]——本頁的「markdown＋git 家族」對應其 Level 5，MemSearch 對應 Level 3（memsearch 同源）
- 交換格式取捨：[[OKF-與本-vault-的相容性]]——OKF 的互通性價值保留給未來獨立匯出層，不影響本頁已拍板的不採雙連結決定。
- 整合工具實作：[[第二大腦整合的現成工具與做法]]——把知識庫接進 coding agent／對外發佈的現成 MCP 工具與 injection 契約；其「wiki 比 RAG 更有深度」否決與本頁「compiled wiki 全面勝過 RAG 不成立」拍板互相印證。
- 路線定位：[[Agent-記憶兩大路線-知識庫與-memory-bank]]——本頁細比的各實作屬「A：知識資產複利」路線；該頁把 A 與「B：coding-agent memory bank」兩條目的不同的路線擺一起對比。
- 編排層分野：[[pi-workflow-編排-harness-與本-vault-分野]]——本頁比的是知識層實作，該頁補的是 pi-workflow 這類工作流編排 harness 屬「編排層」、與本 vault 知識層的分野。
- 跨 repo 應用：[[跨專案第二大腦整合模式]]——把本頁「近期/熱脈絡層承載光譜」的結論（不建獨立熱檔、改用 index 有界近期區塊）延伸到跨 repo 知識交接模式，並與本頁共同承載 hot.md 不採用的取捨理由。
- 同一批來源的失效面：[[Agent-維護知識庫的已知失效模式]]——本頁比各實作**怎麼做**、哪些設計已收斂，該頁記這條路線**怎麼壞**（迭代重寫失真、壓縮丟限定詞、矛盾以數值為大宗、事後 diff review 的 automation bias），並收攏本頁不採 promotion gate 的論據與一批不可引用的數字
- 工具清單化延伸：[[Memory-Atlas]]——本頁「相鄰路線」一段所列的 markdown+git 家族，該頁有帶授權與自建難度的中立完整清單；九個收錄中 MemSearch、ai-memory、DiffMem 三個已在本頁展開
- PKM 實踐面：[[第二大腦實踐與本-vault-優化]]——從個人知識管理（PKM）實踐角度、以 agentic memory 視角連向本頁的維護風險與收斂設計討論。
- 來自向量記憶陣營的同構佐證：[[Mem0]]——mem0 自家 repo 的 [discussion #4051](https://github.com/mem0ai/mem0/discussions/4051) 有人推薦 `MEMORY.md`＋git 作輕量替代，與本頁「markdown＋git as memory」家族近乎同構；值得記的是它自劃的界線（在「大量語意檢索」會斷、在「agent 接上進度」剛好），可與上方 Zep 的反方立場對讀。該頁另記錄向量／自動抽取路線的實測失效模式（抽取污染、幻覺自我複製），是本家族「markdown 不自動抽取」取捨的反面對照。
- 生態的評分空白：[[LLM-as-judge-知識庫頁面評分]]——本頁掃各實作**怎麼寫、怎麼檢索**，該頁查的是「有沒有人在衡量寫得好不好」，結論是本輪查證零產出（證據空白非不存在）；既有 eval harness 的資料模型皆無「一組互相連結的文件」概念，與本頁掃到的生態現況一致。**已被取代（2026-12-24）**：已有工具在評。nvk/llm-wiki 的 [Librarian](https://github.com/nvk/llm-wiki/blob/master/claude-plugin/skills/wiki-manager/references/librarian.md) 給每頁打品質分數，obsidian-wiki 的 [`eval-answers`](https://github.com/Ar9av/obsidian-wiki/blob/main/docs/cli.md#retrieval-evals) 與 LangChain 的 [WikiBench](https://www.langchain.com/blog/evaluating-openwiki-with-wikibench) 用題組測 wiki 答不答得出問題；其餘專案未逐一讀過（皆為官方文件一手，未附分數與人類判斷一致的數據）。
