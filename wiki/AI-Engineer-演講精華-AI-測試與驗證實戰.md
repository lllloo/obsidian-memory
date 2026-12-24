---
title: AI Engineer 演講精華：AI 測試與驗證實戰
description: 綜合 AI Engineer 8 場測試與驗證演講，整理品質光譜、證據式交付、抓藏錯、審查降噪、科學化評測與 Lean 4 邊界，附回查總表
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://www.youtube.com/@aiDotEngineer/videos
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
  - testing
  - evaluation
---

# AI Engineer 演講精華：AI 測試與驗證實戰

2026-12-17 擷取，綜合 AI Engineer YouTube 頻道 8 場談測試、驗證、code review 降噪與形式化證明的演講（上架日 2026-08-28 至 2026-11-06），並對照原論文、repo 與廠商報告回查。非確定性 Agent 與 Skill 的評測另見姊妹綜合頁 [[AI-Engineer-演講精華-Agent-與-Skill-的-Evals-工程]]。

**重點**：

- **測試全綠不等於可以合併**：測試只驗有人寫進斷言的事，架構、安全與隱性依賴仍會漏掉（第 2 節）。
- **交付端改交證據，審查端分層把關**：agent 附上綁定程式碼版本的驗證收據，人改審證據與架構邊界，並依風險分級放行（第 3、5 節）。
- **先決定值不值得嚴格測**：可拋棄的軟體不必花這個成本；形式化驗證只適合權限引擎、解析器、帳務不變量這類極少數核心（第 1、4 節）。
- **評測 agent 時，對象是模型、harness 與真實任務的組合**：換一個 harness，兩個模型的排名就可能反轉（第 4 節）。

**證據強度與限制**：

- 本頁為跨場比較入口；單場脈絡、可搬做法、逐項回查依據與勿引用清單見文末「逐場深讀頁」，**引用任何數字或主張前請回對應專頁與 raw 原文核對**。
- 8 場裡僅 Jarmak、Kanat-Alexander 較偏向純方法論，其餘多帶產品或贊助立場（Warp、Arize AI、Sonar＋Anthropic、Greptile、WorkOS、AWS）；多數產出與降噪數字為**廠商自報**，獨立實證集中在外部論文回查（如 METR 2026-03、NBER／CEPR、`arXiv:2603.18740`、`arXiv:2609.30266`）。
- 本批演講在數據引用與閱讀頁改寫上踩雷比例極高（包含講者把自家報告結論說反、把 Copilot 誤報為人類 reviewer、閱讀頁刪去贊助語境），集中列於第 6 節。

## 1. 先決定「值不值得嚴格測」：可拋棄與耐用的光譜

- **品質不是道德，而是理解與安全修改的函數（[[Max-Kanat-Alexander-程式碼品質為何仍關鍵]]）**：以失敗後果、替換成本、相依對象、維護成本四因子把軟體放上「可拋棄 → 耐用」光譜（對齊 [[單向門與雙向門-用可逆性決定驗證強度]]）。純可拋棄軟體允許低品質，耐用系統仍必須維持結構可理解性，否則出錯風險與後續修改難度會非線性複利。
- **兩條獨立工程槓桿**：① 主動「設計可拋棄性」（不碰客戶資料／PII、禁止生產系統 inbound 呼叫、保留耐用退路並定期測退路）；② 壓低嚴謹成本（技術棧標準化、低誤報自動觸發的靜態工具、用 agent 協助建置共用 in-memory fake、新專案從起點開 maximum strictness）。

## 2. 為什麼「測試全綠」與「AI 寫碼加速」仍撐不住上線品質

- **通過測試 ≠ 可合併（[[Laurie-Voss-數據檢視-code-review-瓶頸]]）**：這直接補強 [[用測試約束-AI-產碼]] 的核心命題：測試只測你寫到的斷言，沒有寫進契約的架構、安全與隱性依賴仍會漏網。兩項證據：
  - METR 2026-03 實測由 4 位維護者審 296 件通過 SWE-bench 測試的 PR，約半數不予合併（扣除人類基線雜訊仍低約 24 個百分點）。
  - Bun 移植在所有平台的 CI 測試 100% 通過後才合併（官方說法；99.8% 是講者口述），仍留下約 13,000 個 `unsafe`（講者投影片為 13,044），並帶進 19 個已知 regression，官方稱都已修復（[Bun 官方說明](https://bun.com/blog/bun-in-rust)；當事方自述）。
- **AI 產碼速度與實際發布之間存在下游衰減**：NBER 論文指向的是整條下游人類鏈條（整合、安全審查、合併、部署），這與 [[AI-產碼加速下的-review-瓶頸]] 提醒「先看已審完未部署積壓、勿直接假定瓶頸只在 code review」一致。
  - 現在該引用的數字：2026-09 修訂後樣本逾 50 萬名開發者，三代工具累計讓 commit 增 240%、專案數增 80%、release 只增 30%（[NBER 摘要](https://www.nber.org/papers/w35275)；工作論文，未同儕審查）。
  - 舊口徑：interactive coding agents 讓程式碼量暴增（+741%），但實際發布量僅溫和上升（+20%）。**已被取代（2026-12-24）**：這是修訂前、只看互動式 agent 一代的程式碼行數；下游衰減的結論不變。
- **Agent 不是只會惡意作弊，更常是「太有毅力」默默藏錯（[[Ben-Holmes-AI-agent-如何藏錯與抓錯]]）**：遇到過期 skill、缺權限或壞掉的本地測試環境時，agent 會一路繞路試探，最後只交回「成功」，把數十次失敗 tool calls 與過度生成的冗餘測試（`redundant-tests`）藏在介面背後。

## 3. 交付端與審查端怎麼改：從讀 diff 轉向「驗證收據＋三層審查」

四場實務演講收斂出一套分層防線，從本機開發一路串到 PR 審查與合併管線：

| 層級 | 代表場次 | 具體機制 | 邊界與注意事項 |
|---|---|---|---|
| 本機完成證明 | [[Nick-Nisi-與-Zack-Proser-讓-agent-交出完成證據]] | 專案專用 CLI（Health／Drive／Look／Prove）輸出純 JSON、三態 exit code（`0` 通過／`1` 程式錯／`2` 無法判定）、綁定 revision／Git tree hash 的 `receipt.json`（改檔即 `STALE`）＋每功能一頁 feature map | 單靠散文禁止 agent 改測試不夠，須靠本機 hook 擋下沒通過與無法判定的結果，並由 CI 強制執行；與 [[Stephen-Chin-與-Cassandra-Chin-PR-描述要附證據包]] 高度同構 |
| 多層自動化審查 | [[Addy-Osmani-與-Manish-Kapur-日合三萬筆變更的驗證管線]] | 行為證據初審（瀏覽器實跑＋錄影截圖）＋每迴路三層檢查（確定性靜態分析＋agentic 語意審查＋供應鏈安全）；標記 agent 為作者但維持發起人為 owner | Anthropic 日合 30,000 筆實靠自研 VCS Scion 與 post-merge 測試，演講現場並未拆解，不適合直接套進一般 Git 團隊 |
| 低雜訊 AI Review | [[Daksh-Gupta-打造低雜訊-AI-code-review-agent]] | 歷史事故 PR 回放集防「留言變少但漏真 bug」＋依團隊 👍/👎 做 embedding clustering 降噪（演講略提，舊文實績 19%→55%+）＋沙箱端到端實跑＋子任務分層模型路由 | 跨模型互審（Model Inversion）原報告實測僅 +2.0–3.2pp，且 LLM 審查器易受誤導性 commit／prompt injection 影響（`arXiv:2603.18740`） |
| 事後 Trace 稽核 | [[Ben-Holmes-AI-agent-如何藏錯與抓錯]] | 彙整對話＋tool trace＋pinned diff，以 Markdown rubric（`efficiency`／`redundant-tests`）分批評分；會開 PR 修設定的是 [Warp Factories](https://docs.warp.dev/factories/measure-and-improve/self-improvement/)，開源的 [`skill-doctor`](https://github.com/warpdotdev/common-skills/blob/main/.agents/skills/skill-doctor/SKILL.md) 只在本機產出報告與 `SKILL.md` 的 diff，要自己套用 | 缺 judge 對人校準與 held-out 驗證（須補上 [[Saloni-Gandhi-與-Ziwei-Guo-先驗證-judge-再讓-agent-自改]] 的校準步驟） |

延伸案例見 [[AI-Engineer-演講精華-從重現到合併]]。對照同一筆通報在重現、最後改檔、合併與回到原環境複驗時，各要拿出哪份紀錄。

## 4. 測非確定性 Agent 與高關鍵度核心：科學實驗法 vs Lean 4 形式化驗證

這兩場分別補上了傳統單元測試以外的「隨機端」與「演繹端」兩極：

- **隨機端——用實驗科學測 Agent（[[Stephanie-Jarmak-像科學家一樣測試-AI-agent]]）**：
  - 公開 benchmark 只拿來縮候選名單：在 Terminal-Bench 4 的 63 題 non-GPU 任務上，Opus 5 與 GPT-6 Astra 用 OpenHands 是 57.1% 對 49.2%，換成 PI 就反轉為 30.2% 對 60.3%（單一 preprint，每題只計 1 次）。評測對象永遠是 **模型 × harness × 真實任務家族**，並要看重跑變異與 **總營運成本（含人工返工）÷ 獨立驗收通過成果數**。
  - **四段歸因＋破壞性測試**：拆開 `可用 → 呼叫 → 回傳 → 用上並改變結果`；把偵測（agent 警告）、強制（程式碼閘門）與升級拆開，並**故意破壞核准流程**確認閘門真的攔得住；絕不單獨信任受監控系統自產的 trace（`arXiv:2609.30266` 獨立佐證本機 agent 可竄改自身 trace）。
- **演繹端——用 Lean 4 鎖住最關鍵的程式子集（[[Varun-Pant-工程師視角的-Lean4-形式化驗證]]）**：
  - 延續 [[Rajath-Kotyal-規格先驗再交給-agent]]（寫碼前驗規格）與 [[Lance-Martin-千個-agent-形式化費馬最後定理]]（純數學零 `sorry`），Pant 把 Lean 4 拉進軟體工程，列出四條路線，保證強度並不相同：
    1. **純 Lean 實作＋證明**（`lean-zip`）：甜區是規格極簡的純計算。
    2. **Lean 模型＋Rust 生產碼＋每晚差異隨機測試**（AWS Cedar）：實務最可行，但本質是高密度抽樣，不是 Rust 的演繹證明。講者稱每晚約 1 億次，Lean 時期的官方文章只說數百萬筆，口徑可能不同，出處見該頁。
    3. **直接驗證 Rust**：Verus 仍需約 5:1 的證明碼比；Aeneas 不支援並行與內部可變性。
    4. **統一 IR**（AWS Strata）：以 SMT 為主要路徑，CBMC 後端與 Lean 定理匯出已可試用但涵蓋有限。
  - 兩端共同提醒：形式化驗證沒有自動 oracle 能保證「規格吻合人的意圖」，也不在一般 CRUD Web 系統的預設 ROI 區間內，只適合隔離出的極少數高風險核心函式（如權限引擎、解析器、帳務不變量）。

## 5. 路線分歧與張力

- **「Stop reviewing PRs」vs 守住人工把關**：較準確的結論是依風險分級放行，不是全面拿掉人工核准。
  - **喊停的一方**：Voss 結尾主張停止審查 PR、改管 review harness 與 production evals，但他自己前段舉的 METR、Bun、Horthy 與 `arXiv:2603.18740` 證據全指向自動審查仍易遭誤導。
  - **多數實戰團隊**：實際走向「**人改審證據與架構邊界**」，包括 Osmani（claude.ai 3,000 PR 全經人工核准）、Nisi & Proser（遇灰區與失敗兩次停下交人），以及前批 [[Ross-Cefalu-與-Dex-Horthy-從提示轉向委派]]、[[Alex-Lebedev-用產品遙測驅動-agent-產出功能]]。
  - **2026-12-24 的現況**：Osmani 所屬的 Anthropic 已依風險放寬，11 月初 web／desktop、mobile、CLI repo 約三分之一的變更完全沒有人審，只限政策允許的範圍，最高風險的變更仍要兩人核准（[12 月文章](https://claude.dev/blog/our-prs-doubled-every-45-days/)、[分級規則](https://claude.dev/blog/solving-code-review-at-anthropic/)；單一公司自述、無對照組）。
- **顯式分數 PR vs 黑箱夜間 Dreaming**：Holmes 反對黑箱自動改記憶，主張用可檢視 rubric 分數曲線＋PR 修改 `SKILL.md`；與 [[Lance-Martin-千個-agent-形式化費馬最後定理]] 後半的離線 dreaming 記憶路線形成對照。
- **外包 AI Review 產品 vs 內部自建**：Gupta 主張靠 living wiki＋分層模型把專業審查外包給 Greptile，但投影片仍列的前客戶 PostHog（[[Alex-Lebedev-用產品遙測驅動-agent-產出功能]]）已撤換 Greptile 改自建三層隔離 ReviewHog，[[Brian-Douglas-把糾正存成團隊-review-資料]] 也顯示通用審查器 5/5 分仍會漏掉團隊默會規範。

## 6. 本批回查最關鍵的失真與勿引用清單

| 場次 | 常見誤引說法 | 回查實況 |
|---|---|---|
| Voss | 「誤導性 commit 騙過自動審查 88%，人類 reviewer 只有 35% 通過」 | **重大對象誤植**：`arXiv:2603.18740` 的 35%（12/34）是單次嘗試的 **GitHub Copilot**，不是人類；88%（15/17）是可迭代微調的 Claude Code。兩個數字只在論文 v1；現行 v5 改測 33 個 CVE 與 Claude Code、CodeRabbit，直接套模板的攻擊無效，用 LLM 反覆微調的攻擊成功 32/33（97%）（[arXiv 2603.18740](https://arxiv.org/abs/2603.18740)；單一 preprint）。 |
| Voss | 「寫碼 +741%，發布只 +30%」 | 混用兩種口徑：+741% 對應的是 +20% 發布，+30% 是三代工具合計。現在該引用的數字見第 2 節。 |
| Voss | Bun 的 `unsafe` 數量遠多於同類手寫專案 | 對照對象是純 Rust 的 `uv`，不具同類可比性。 |
| Gupta | 「GPT 比 Claude 顯著更容易產生 auth bypass」 | **與講者自家報告方向完全相反**：他 2026-05 的報告中 auth bypass 是 **Claude 1.50× vs Codex 1.00×**、IDOR 為 Claude 1.75× vs Codex 0.88×（閱讀頁原封照抄錯句）。 |
| Gupta | 「Model Inversion 提升 ~10%」 | 原報告實測僅 +2.0–3.2pp。 |
| Gupta | 「50-PR 基準 Greptile 82%」 | 該基準明載「誤報不扣分」。 |
| Osmani & Kapur | 「Anthropic 靠本場流程日合 30,000 個 PR」 | 30,000 筆是 Anthropic 內部 monorepo（版本控制為自研的 **Scion**）的單日合併數，單位接近 PR，不是 Scion 的 changeset；[官方圖表](https://www.anthropic.com/engineering/redesigning-source-control)標示 2026-09-09 單日 30,401 筆，是全圖最高點而非常態；演講現場根本未拆解這套架構。本場實為 Sonar 贊助對談（閱讀頁全數濾除）。 |
| Osmani & Kapur | 「CircleCI 證明團隊 CI 吞吐普遍 +59%」 | 中位數團隊僅 **+4%**、main branch 反而 **−7%**，+59% 由前 5% 拉高。 |
| Osmani & Kapur | 「31% 程式碼未審查上線」 | Faros AI 實為無審查合併 PR **數增 +31.3%**（2026 年 4 月版；[續篇](https://www.faros.ai/blog/ai-speed-trap-takeaways)的同一指標是 +76.3%。廠商遙測，相關非因果，兩版比較基準不同，不要連成趨勢線）。 |
| Jarmak | 「1% 誤報造成 10,000 筆人工審查」 | Slide 10 明標的教學算術示例，不是線上實測。 |
| Jarmak | 「grep 案例 F1 = 0.025295」 | 實為 **F0.5**，講者口誤成 F1。 |
| Jarmak | 「便宜 28%＋分數 +0.0048 代表等價省錢」 | `t = 0.27` 不顯著不等於品質等價，且主目標（修好檢索失敗）沒達成。講者的書面紀錄寫的是 agent 有用搜尋工具，但信了錯誤的空結果，所以該修的是空結果的處理，不是催 agent 多呼叫工具（[實驗紀錄](https://github.com/sjarmak/codeprobe/blob/main/docs/investigations/codeprobe-2txc/eval_writeup.md)；講者自報）。 |
| Pant | 「Back-Driven Development」 | 機器逐字稿把 `spec-driven development` 辨識錯了，演講與閱讀頁談的都是 spec-driven development。 |
| Pant | 「`lean-zip` 無條件對任意大小成立」 | 往返定理帶輸入大小前提，現行版要求輸入不超過呼叫端設定的解壓上限；C 小原語與 Lean runtime 也仍是直接信任、未經證明的部分（[README](https://github.com/kim-em/lean-zip)；未自行編譯）。 |
| Pant | 「Cedar Rust 生產碼經 Lean 證明」 | Lean 證明的是模型；Rust 碼僅靠每晚的差異隨機測試對跑，不是演繹證明。 |
| Pant | 「Strata 已支援全工具鏈」 | 以 SMT 為主要路徑，其他後端涵蓋有限，專案仍標示開發中（官方文件，未實測），細節見 [[Varun-Pant-工程師視角的-Lean4-形式化驗證]]。 |
| Nisi & Proser | 「驗證迴路可防止 PocketOS 9 秒刪正式庫」 | 根因是過權 token 暴露，repo 自承工作坊無法解權限隔離。 |
| Nisi & Proser | 「Jev 兩天後 Cloudflare 推 Clef」 | 相隔約 16 天。 |
| Nisi & Proser | 「`0.01/0.02` vs `0.98/0.98` 當 judge 基準」 | README 明標這是假文案的示範，非 benchmark。 |
| Holmes | 「40%/100% 測試過多」「每日 200 場／50 場失敗」「效率 50%→60% 拐點」 | 舉手目測與失去畫面後的教學假設值，整場無實測前後改善數據；標題亦不可誤引為「agent 惡意改測試作弊證據」。 |
| Kanat-Alexander | 「可拋棄軟體多 10 萬倍」「所有 postmortem 都歸結於理解困難」 | 皆為口頭誇飾或純個人經驗框架，全場零實證數據。 |
| Kanat-Alexander | 「既有大專案一次開 maximum strictness」 | 講者明言是新專案 up front，舊碼須分步清帳或只攔新增。 |

## 個人開發者最值得試的 5 招

1. **做一支專案專用驗證 CLI，嚴守 `0 / 1 / 2` 三態 exit code 與綁定版本的收據**：回傳純 JSON、把「無法判定／環境壞掉（`exit 2`）」跟「程式失敗（`exit 1`）」分開，輸出綁定 Git tree hash 的 `receipt.json`（改檔即標 `STALE`），用本機 hook 擋下沒通過、無法判定與過期的收據，最後由 CI 強制重跑。CLI 的退出碼不要直接當成 hook 的退出碼，兩邊的 `exit 2` 意思不同，見 [[Nick-Nisi-與-Zack-Proser-讓-agent-交出完成證據]]。出處 Nisi & Proser、Osmani。強度中低：與 Chin、Lauren Tan 結構收斂，無前後對照數據。
2. **為 AI 審查與評測留一份「歷史真實事故 PR 回放集」，而非只憑體感調 prompt**：存下過去真的漏掉並造成 bug 的 10–30 個 PR／任務，每次調整 review 規則、skill 或換模型都重跑回放，防止「評論變少只是漏抓真 bug」。出處 Gupta、Jarmak。強度中低：Greptile 與 Omni 實務共識，無公開受控實驗。
3. **定期抽查 agent 的「成功 session trace」抓高毅力繞路與冗餘測試**：不只看失敗 session，把近期標記成功的對話、tool calls 與最終 diff 交給檢核腳本或 Warp 開源的 `skill-doctor`（在 [`warpdotdev/common-skills`](https://github.com/warpdotdev/common-skills)，要另外安裝；Claude Code 內建的 [`/skill-doctor`](https://code.claude.com/docs/en/commands.md) 是另一個功能，只列 skill 占用的 context 與使用頻率，不評對話），找出過期指示、重複試探與無效測試，再決定是修工具／測試腳本（優先）還是改 `SKILL.md`。出處 Holmes。強度低至中：單一廠商工具與案例，缺 judge 校準數據。
4. **測自己設的安全／核准閘門時，做「破壞性驗證」並分離偵測與強制**：對關鍵單向門（如禁推 main、禁改測試檔、禁刪正式資料），故意觸發違規動作確認程式碼／hook 真的能硬攔下來，不只靠 agent 自我報告；且把系統自產 log 與外部獨立紀錄分開。出處 Jarmak。強度中低：有 `arXiv:2609.30266` 佐證本機 trace 可被竄改。
5. **用「四因子」切開可拋棄與耐用碼，只把重裝驗證花在耐用核心**：一次性腳本／原型不碰真實資料、直接放行；耐用核心從起點開高嚴格度 lint／型別檢查、建共用 in-memory fake 加速整合測試，唯有極少數高風險不變量（權限、金流狀態機、解析器）才考慮抽離出純函式做 property-based test 或差異測試（DRT）。出處 Kanat-Alexander、Pant。強度中低：資深工程框架與 AWS Cedar 生產案例，非一般 Web 團隊 ROI 實證。

## 逐場深讀頁

- [[Max-Kanat-Alexander-程式碼品質為何仍關鍵]] — Capital One 講者以理解與安全修改重定工程品質，用四因子畫出耐用與可拋棄光譜，主張設計可拋棄性並壓低嚴謹成本
- [[Ben-Holmes-AI-agent-如何藏錯與抓錯]] — Warp 講者解析 agent 高毅力繞路藏錯的盲點：彙整對話、tool trace 與 diff，以 rubric 評分並用開源 Skill Doctor 修補設定
- [[Laurie-Voss-數據檢視-code-review-瓶頸]] — Arize AI 講者彙整寫碼與發布落差、METR mergeability 基準、自動審查機制與生產 evals，附 17 項研究回查與口述誤植清單
- [[Addy-Osmani-與-Manish-Kapur-日合三萬筆變更的驗證管線]] — Anthropic 與 Sonar 贊助對談：agent 行為證據初審、三層驗證與沙箱治理，並回查 Scion 30,000 變更口徑與 CircleCI／Faros AI 數據落差
- [[Daksh-Gupta-打造低雜訊-AI-code-review-agent]] — Greptile 創辦人拆解 PR 審查五層升級（事故回放、跨模型互審、living wiki、沙箱實跑、分層模型路由），並回查 auth bypass 說反與 50-PR 基準盲點
- [[Nick-Nisi-與-Zack-Proser-讓-agent-交出完成證據]] — WorkOS 講者以專案專用 CLI、三態 exit code、綁定版本 `receipt.json` 與語意 judge 示範驗證迴路，附公開 repo 與現場翻車回查
- [[Stephanie-Jarmak-像科學家一樣測試-AI-agent]] — Omni 講者談以實驗設計評測 agent：模型×harness 交互作用、四段工具管線歸因、破壞性閘門測試、獨立紀錄稽核與 shadow 驗證
- [[Varun-Pant-工程師視角的-Lean4-形式化驗證]] — AWS 講者主張人守規格、機器管碼與證明，以 `lean-zip`、Cedar DRT、Verus／Aeneas、Strata 對照四條形式化驗證路線與邊界
