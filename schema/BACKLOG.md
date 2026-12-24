---
title: Vault Lint Backlog
created: 2026-07-13
updated: 2026-12-24
tags:
  - meta
  - lint
---

# Vault Lint Backlog

vault 健檢的**待處理清單**,由 `vault-lint` skill 每輪讀寫(手動或排程觸發皆同)。健檢發現由 agent **自主修補**(機械項與語意項皆然,2026-07-17 拍板取代原「語意項只報告」制);**只有真正需要使用者的決策**去重後留在此,解決即移除;你的決定(婉拒)留在此,約束 agent 之後的行為。

放 `schema/`:這是 **agent 每輪讀回來、用來約束自己行為的跨 session 操作狀態**——與 [`MEMORY.md`](MEMORY.md) 同層,不是給人瀏覽的自動產物。

- 修得掉的不進本清單——agent 當輪直接修(需查證就自己查),review 面在呼叫端的 commit／PR diff。已修結案不留紀錄區,歷史回查 git。
- **真正需要使用者的決策**才進 `待你決定`:需你才有的資訊、正解動到 raw write-once／憲法檔／skill、或會推翻你已表態的方向。你退回的修法進 `已婉拒`,skill 之後不再重提。
- **agent 自己判維持現狀／待觸發的**進 `Agent 已判`——去重錨點,不每輪浮上來問你,除非依據的頁／基礎實際變動才重新評估。
- **頁面引用一律用反引號**(如 `` `wiki/某頁.md` ``),**不得用 wikilink**——`schema/` 在死連結掃描範圍內,用 wikilink 會被自己的 lint 掃成死連結。
- **沒有「上次執行」欄位,無發現的一輪本檔零變更**——那是排程器的營運狀態,不是 vault 的知識;記在這裡會讓每輪都產生 diff、天天開一個「今天沒事」的 PR。排程是否還活著,去排程器的執行紀錄看。

## 設定

- `semantic_batch: 10` — 語意層平行審查每批頁數;窗口內全部頁一輪審完,本值只控制併發

## 待你決定(真正需要使用者,其餘見 `Agent 已判`)

- SKILL | `.agents/skills/vault-lint/evals/query-eval.json` 的 OpenClaw 2.0 release notes 那題(第 19 題) | 所問內容屬一查官方文件就有,2026-12-24 已依收錄門檻從 wiki 刪除,下一輪必失分;建議換成一題問實測或跨來源判斷的題目。動 skill 目錄需使用者同意

## Agent 已判(維持現狀／待觸發,不再每輪問)

**新頁候選——開不開由 agent 全權自行決定,不問使用者**(2026-07-17 使用者明示授權,先前的「先不開」意見一併撤回、不再構成約束):

判準沿用 wiki 全權與反過度工程:被再次引用、或有新料撐得起一頁時就**直接開,不報備**;仍嫌單薄就續留 inline。本節條目只是 agent 自己的錨點(防重複重議、防機械層洗版),不是待辦、更不是待批。

- NEWPAGE | OpenClaw | 記憶六層與 Hermes 頁點名「值得日後專門對照」,橫跨兩簇的樞紐;目前 inline 提及暫足夠
- NEWPAGE-NO | SDD 工具橫向對照(Spec Kit／Kiro／Tessl／BMAD／OpenSpec) | 2026-12-24 改判不建:功能對照查官方文件就有,OpenSpec 與 BMAD 專頁也已依收錄門檻(AGENTS.md 寫入慣例第 8 條)刪除;選擇判準留在 `wiki/長跑-Agent-的目標定義與計畫工具.md`
- NEWPAGE | route B 記憶(Cline Memory Bank) | route A 有 `wiki/LLM-Wiki-生態實作比較.md` 撐,route B 與相鄰 Letta MemFS 只有 inline
- NEWPAGE-NO | Claude Code Mods、Laravel Go／Rust(beta) | 2026-12-24 改判不建:官方文件查得到,不符收錄門檻
- NEWPAGE | 決策模型(System One 類)選型比較 | 重點已在 `wiki/Jev-與-System-One-模型.md`;有跨來源實測可比時再開
- NEWPAGE | 尚無深讀頁的演講:Horthy〈Everything We Got Wrong About Research-Plan-Implement〉、Lovejoy〈The Domain-Native AI Organization〉、Denisov-Blanch〈How to Quantify AI ROI〉 | 目前只在相關頁提及

**frontmatter／一致性——agent 判維持現狀**(動既有 raw 反違反 write-once;此註記為錨點,防機械層重複洗版):

- FRONTMATTER | `sha256`(白名單外,見兩個 `raw/fetched/` cookbook 檔)、fetched 檔 `tags: clippings`(語意與資料夾矛盾)——兩者同受 raw write-once 約束,正解是接受現狀;唯 `sha256` 若要正式納 `AGENTS.md` 白名單(當內容指紋)才需使用者動憲法檔,不納亦無妨

**其餘 agent 判斷不動**:

- LINT-RULE | 數值／日期跨頁一致性檢查 | 2026-07-21 提出後**當日自行撤回**,不新增 lint 規則。外部依據(WikiCollide:真實 wiki 矛盾 54.7% 為數值類、邏輯僅 17.5%)看似強,但**就地實測後判定優先度不可遷移**:日期漂移查無實例(散亂日期經比對皆為不同事件);數字確有跨頁重述(`90.2` 見 4 頁、`1,642` 見 3 頁、「25 條」見 6 頁)故機制成立,但零實際不一致。Wikipedia 的漂移機制是「同一事實被大量獨立條目各自重述」,本 vault 有交叉引用紀律、不走該模式。**重開條件**:實際出現 2 次以上跨頁數值不一致。詳見 `wiki/Agent-維護知識庫的已知失效模式.md` 第 3 條。**看到那份 54.7% 數據時勿再直接據以重提**

- VERIFIER 誤報錨點 | 2026-07-21 該輪 verifier 曾誤報「54.7%／AUROC 75.1% 來源不明」,實為查錯論文(其出處 arXiv 2509.23233 不在其查核範圍),`wiki/Agent-維護知識庫的已知失效模式.md` 的引用不受影響,**勿據該誤報改動該頁**(該輪的另一半「內建品質評分第三題重跑」已於 2026-08-03 婉拒,見下節)
- STALE-NO | `wiki/LLM-方案定價與-coding-agent-比較.md` | 2026-12-24 價格表已依收錄門檻刪除,只留選購判斷與第三方工具限制;價格一律回官網查,不再補快照
- 維持現狀:無 in-vault 全文搜尋(索引加 Grep 夠用)、evals 覆蓋不均(邊際價值低)

**整理輪裁決(2026-11-09 第 1 輪試跑)**——判定不動的項,防下輪重提;只有所依據的頁實際變動才重新評估:

- DEDUP-KEEP | `wiki/Herdr-使用方法.md` × `wiki/Herdr-按鍵設定.md` | 一頁是持久化邊界與委派踩雷、一頁是個人按鍵設定與踩雷,用途不同,合併無查詢收益。重開條件:按鍵頁內容被用法頁吸收或廢止
- DEDUP-KEEP | `wiki/OpenClaw-與-Hermes-Agent-比較.md` × `wiki/OpenClaw-與-Hermes-的實地使用心得.md` | 架構比較 vs 未實測的 HN 證詞,刻意隔離證據等級,合併會稀釋強度標註
- DEDUP-KEEP | `wiki/專案測試流程.md` 與前端／後端兩子頁、`wiki/LLM-Wiki-知識管理模式.md` × `wiki/LLM-Wiki-生態實作比較.md` | 刻意的母子分層與模式／實作分工,標題相近但非重複
- SPLIT-NO | 超過 200 行的 11 頁(最大 `wiki/Uncle-Bob-的不讀碼約束閘門.md` 384 行) | 逐頁看章節皆單一主題,長度來自深度而非混題;行數不作拆頁觸發,判準改為「一頁混了多個可獨立查詢的主題」。重開條件:頁面長出第二個獨立主題
- STALE-CORE | `wiki/第二大腦方法論比較.md`、`wiki/設計品質的可量化檢測.md` | 符合「updated ≥90 天且入鏈 ≥5」,但 `updated` 不等於最後核對日(2026-10-14、10-29 全庫時效核對時內容未變的頁不改日期),且皆低波動主題;不動

## 已婉拒

- 2026-07-21 | `raw/` write-once 由文件約定升級為 git pre-commit hook 強制 | 使用者退回。原提案依據見 `wiki/Agent-維護知識庫的已知失效模式.md` 第 4 條（agent 破壞性刪除事故彙整）；該 hook 的實際保護面本就有限——它擋的是 write-once 違規進入 git 歷史，擋不住檔案系統層的刪除（未 commit 的刪除 `git restore` 即可救）。**不再提**
- 2026-08-03 | 主動提議消化 `raw/clippings/` 未消化剪藏 | 使用者退回（當時 5 篇無 wiki 回連）。clippings 維持憲法的「落地即止」——**由使用者明指才消化，agent 不主動列清單勸進**
- 2026-08-03 | 重跑「agent 知識庫專案的內建品質評分」第三題(13 個同類 repo 淺 clone＋grep,查是否有偵測式而非排序式的品質機制) | 使用者退回。該題兩輪 deep-research 零產出且證據鏈中從未讀過任何目標 repo,狀態是「未查到」非「已排除」;但 2026-07-22 `vault-page-score` 階段 0 實測已推翻前提——本 vault 22 頁由同一套寫入慣例產出、全過多輪 lint,方差太小,查到與否不改變任何決定。缺口狀態就地留在 `wiki/LLM-as-judge-知識庫頁面評分.md`。**不再提重跑**
- 2026-08-03 | 把 `topics/`／`cards/` 的工作知識納入 wiki 覆蓋（含「挑一個主題明指進 raw 試跑」的折衷版） | 使用者退回，界線不動。wiki 就定位為元層次研究庫，不追求覆蓋全部知識面；「wiki 只覆蓋三分之一知識面」不是缺口。**不再提**。2026-10-13 私人筆記已搬至 Notion，仍不納入 wiki 覆蓋。
