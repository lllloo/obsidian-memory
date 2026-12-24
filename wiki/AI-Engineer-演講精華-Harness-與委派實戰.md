---
title: AI Engineer 演講精華：Harness 與委派實戰
description: 綜合 AI Engineer 頻道 2026 年底 6 場熱門演講，對照極簡與自建 harness、多 agent 委派、遙測驅動與回查落差
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://www.youtube.com/@aiDotEngineer/videos
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
  - agent-framework
  - context-engineering
  - evaluation
---

# AI Engineer 演講精華：Harness 與委派實戰

2026-12-17 擷取。挑選 AI Engineer YouTube 頻道在 [[AI-Engineer-演講精華-AI-工作流程]]（2026-11-19）之後新上架的 6 場高觀看演講（上傳日橫跨 2026-11-25 至 2026-12-15），全數落地 `raw/fetched/`（含官方閱讀頁與完整機器逐字稿），逐場深讀並回查外部一手來源（投影片原圖、官方技術報告、GitHub repo、官方文件與部落格）後綜合。同日另行彙整的 8 場測試與驗證專題見 [[AI-Engineer-演講精華-AI-測試與驗證實戰]]。

**證據強度與限制**：

- 本頁為跨場比較入口；單場完整脈絡、逐項回查依據與勿引用清單見文末「逐場深讀頁」，**引用任何單場主張或數字前請先回對應專頁與其 raw 原文核對**。
- 6 場講者全來自前沿實驗室或自家產品團隊（Google DeepMind、IBM、OpenAI、Factory、Anthropic、PostHog），除純觀點場外，所有基準數字與產出規模皆為**講者或廠商自報**，缺乏獨立第三方重現。
- 本輪回查發現多處「官方閱讀頁改寫失真」與「口述數據與一手資料對不上」，集中列於第 5 節。

## 1. Harness 該減還是該加：刪掉九成 vs 從空迴圈疊三支柱

本批最鮮明的技術張力，落在 Google DeepMind（Schmid）與 IBM（Kumar）對 coding agent harness 的正反切入點：

- **減法派（[[Philipp-Schmid-刪掉九成-harness-反而更好]]）**：強模型在 post-training 只看最終 verifier reward，升級後會一路吸收外圍固定流程與微工具。在 Gemini 4 Argon 的 350+ 題自測中，`Bash + view_media`（72.7%｜3.82M tokens｜89% cache hit｜$2.33/題）以相近準確率勝過 8 工具與 7 工具結構化 harness（$4.68 與 $3.01/題）；並主張評估應改看 **tokens per solved task** 與 cache hit，而非只看準確率。下一步走向單一 `exec(code)` 沙箱＋型別化 MCP 的 Code Mode（Claude Code 與 Codex 的實作差異見 [[四套-coding-agent-能力差異對照]]）。
- **加法派（[[Tejas-Kumar-從空迴圈建立-coding-agent-harness]]）**：主張「模型只生成語言，其餘一切都是 harness」，將必要基礎設施收斂為 **Tools、Context primitives、Guardrails** 三支柱——包含單次精準取代的 `edit_file`、每任務重置的步數與 token 預算、`ASK_FIRST` 寫入確認門、依階梯計價提早壓縮（如 Haiku 5.5 過 100K 的 5 倍價），以及開空白 context 的階段子代理。
- **收斂點與分界**：兩者並非完全互斥。對照 [[Agent-Harness-Engineering-框架綜述]] 與 [[Ara-Khan-讓-agent-自動爬升-harness-與選題]]，**該刪的是「替模型規定怎麼讀檔搜尋、怎麼拆 todo 的微工具與過時規則」**；**該留的是「底層執行環境、不可逆操作的護欄、預算上限、型別化或媒體介面缺口」**。另外，Schmid 投影片自己就打臉了「越極簡越好」的口號——純 `Bash only` 少了 `view_media`，反而成為四套中 cache hit 最低（72%）、最耗 token（5.30M）、每題最貴（$5.33）的方案；這只適用那次用 Gemini 4 Argon 跑的自測，不能推成「純 Bash 比較貴」。另外兩篇研究的結果看模型而定：企業任務上 Opus 4.8 與 GPT-5.5 只給 bash 時，分數比型別化工具高、總 token 少 19–72%（[arXiv 2609.11999](https://arxiv.org/abs/2609.11999)）；寫程式任務上 Nemotron-3 550B 改純 bash 後成功率略升、成本降 30–53%，較弱的 Nemotron-3 30B 則是預設工具組的成功率較高（[arXiv 2609.20804](https://arxiv.org/html/2609.20804v1)；兩篇皆 preprint）。選之前用自己的模型與任務重測。而 Kumar 現場把模型換成 7B/1B 本地 Granite 4 Tiny 時工具呼叫立刻變鈍，反證極簡 harness 高度依賴前沿強模型。

## 2. 從單次提示走向委派：三種多 agent 協調模型

三場實戰演講呈現了三條截然不同的「從人盯單一對話轉向大規模委派」路徑：

| 維度 | [[Lance-Martin-千個-agent-形式化費馬最後定理]] | [[Ross-Cefalu-與-Dex-Horthy-從提示轉向委派]] | [[Alex-Lebedev-用產品遙測驅動-agent-產出功能]] |
|---|---|---|---|
| 觸發與入口 | 明確問題陳述＋60 敘述／47 引理 | 人與不寫碼的 orchestrator 對齊 PRD | ~40 路產品遙測＋90+ 排程 Scout（HogQL pre-check） |
| 協調媒介 | Git（碼）＋Postgres（lead 自建 5 表，硬隔 `Notes` 與 `Landed`） | Git（半成品碼）＋共享資料夾（計畫與決策）＋自動化巡檢 | 資料倉儲＋15 分鐘聚合緩衝＋語意分群 |
| 驗證預言機 | Lean 4 編譯器（100% 確定性） | 前置 PRD＋確定性 lint＋講解順序 diff＋實跑影片 | ReviewHog 三層隔離審查＋合併後 24h 症狀復檢 |
| 對人與合併的態度 | 人不給解題與分工導引，由 Lean 決定落地；但約第 18 小時由人從存檔點重啟、再給 12 小時，harness 另自動提醒 lead 剩餘時間 19 次（[官方工程文](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/)，廠商自述） | 反對完全關燈；常駐限流最多 2 個 open PR，人工守架構 | 明確封鎖 agent 自動 approve（StampHog 事故）；半數客戶只要報告、merge 歸人 |

- **共同紀律**：三邊不約而同把「未驗證的探索脈絡」與「可交付的程式碼狀態」分離（Martin 的 `Notes` vs `Landed`、Horthy 的共享資料夾 vs Git、Lebedev 的報告分流 vs PR），並對防範大量 agent 互相踩踏設硬邊界（Horthy 的 2 PR 上限、Lebedev 的 15 分鐘聚合緩衝與去重），呼應 [[Girish-Konda-把-sub-agent-當分散式系統]] 與 [[Joey-Wang-agent-量放大後壞掉的周邊系統]]。
- **核心張力**：Martin 的千人湧現協作高度依賴 Lean 編譯器這類免費且無歧義的確定性預言機，一般產品開發沒有這層條件——連 Martin 同場後半的記憶實驗，在多 agent 共寫同一張合約表時都立刻發生覆蓋（57 項事實掉到 41 項）。Horthy 與 Lebedev 在真實軟體團隊裡反而走「限流＋人工守最終合併」，與前批 [[Walden-Yan-軟體工廠與給-agent-長期-job]]「預設全自駕、日合數十 PR」形成明確路線分歧。

另一種分工發生在同一個 agent 內。[[Francisco-Arceo-保留-harness-自架推論]] 追蹤 [Responses 往返](https://www.youtube.com/watch?v=8qaJcrhTraA&t=1079s)，判斷哪個工具由遠端閘道執行，哪個必須回到持有工作目錄的客戶端。

## 3. 記憶、Wiki 與防劣化：Dreaming 與 LLM Wiki 的實戰訊號

本批有兩場直接碰到與本 vault（[[LLM-Wiki-知識管理模式]]）高度重疊的「agent 維護 Markdown 知識庫」機制：

- **Anthropic 的四層記憶與 Dreaming（[[Lance-Martin-千個-agent-形式化費馬最後定理]] 後半）**：把記憶分為 `Transcripts`（不可變原始紀錄）→ `Memory notes`（工作筆記）→ 離線 `Dreaming` 整理出 `Wiki`（按需查閱）與 `Injected context`（開局預載）。在 Stainless 25 題自測中，純語意搜尋 53%、純 wiki 48%、**wiki＋搜尋合用升至 61%**。
- **PostHog Scout 的長期記憶（[[Alex-Lebedev-用產品遙測驅動-agent-產出功能]]）**：長跑的 Modal 沙箱 Scout 以單一 Markdown 或「類 Karpathy LLM Wiki」多檔 scratchpad 累積調查狀態。
- **回查補出的風險**：Martin 演講略過了 Anthropic 原文揭露的兩個副作用——另一組語料 dreaming 後出現 **1.77 倍膨脹與孤立頁**，且多 agent 共寫單表導致事實覆蓋；PostHog 則未談 Scout 長期記憶的劣化治理。兩者都印證 [[Agent-維護知識庫的已知失效模式]] 與 [[AI-自主整理知識庫的機制]] 的結論：離線整理必須錨定不可變 raw／transcript、由單一寫入者或按頁分檔執行，並設有界閘門。

另見 [[Meyer-與-DAntonio-讓-Devin-從-Slack-接手工作]] 的狀態歸屬對照。多個任務共享的自動化紀錄和個人記憶有不同的存取範圍，先確認後續任務能讀到哪一份，再決定把審查偏好存在哪裡。

## 4. 當執行趨近免費，人的責任落在哪裡

- **反對把 PR 數量與 token 消耗當企圖心（[[Jason-Liu-執行免費後的企圖心與責任]]）**：Liu 刻意與軟體工廠敘事拉開距離，指出真正的風險是人退成旁觀者的「自我抹除（self-erasure）」。他提出三項人的不可替代責任：親自使用並為產出品質負責（所有權）、補齊描述好壞的專業詞彙充當 discriminator（品味語言）、用工程判斷力跨進原本放棄的領域（好奇心）。
- **與工程防線的互補**：對照 [[AI-產碼加速下的-review-瓶頸]] 與 [[Lauren-Tan-把糾正寫進程式庫]]，單靠「維護者所有權」的文化呼籲不足以抵擋 AI 產碼帶來的結構性 review 稅；但若採分層看——底層用確定性 lint／型別／測試（Tan、Horthy、Lebedev）與可量化檢測（[[設計品質的可量化檢測]]）守住及格線，高層再由人用精準詞彙做產品與品味裁決（Liu）——兩者剛好互補。

## 5. 本輪回查最關鍵的失真與勿引用清單

跨場綜合時發現，AI Engineer 官方閱讀頁與講者現場口述均有顯著落差，**下列說法皆不可直接引用**：

| 場次 | 常見誤引說法 | 回查實況 |
|---|---|---|
| Schmid | 「純 Bash harness 比結構化工具更省 token、cache hit 更高」（閱讀頁第 04 節） | **與投影片原圖矛盾**：Slide 16 顯示純 `Bash only` 是四套中最貴（$5.33）、最耗 token（5.30M）、cache hit 最低（72%）；真正最省的是 `Bash + view_media`（$2.33）。這也只是單一模型的自測，反過來引用成「純 Bash 比較貴」同樣不成立（見第 1 節）。Slide 22 的 `+39%` 也錯位標成最重對最輕。 |
| Kumar | 「分階段讓 120 步任務成功率從 29% 實測提升到 85%」 | **非實證數據**：配套文章揭露是 122 步任務在假設單步獨立成功率 0.99（$0.99^{122} \approx 0.29$）＋**每階段允許重試一次**下的機率推算，逐字稿漏提重試前提。口述的 120 步也是同一套推算，講者 [repo 的 CHANGELOG](https://github.com/TejasQ/harness-workshop/blob/5/CHANGELOG.md) 寫明以單步 99% 計。 |
| Martin | 「1,000 個 Claude agent 從零證明／發現費馬最後定理，且獲 Kevin Buzzard 驗證零 `sorry`」 | **兩次實驗混談**：[Buzzard 編譯並用 comparator 檢查通過](https://xenaproject.wordpress.com/2026/09/04/flt-anthropic-has-beaten-me-to-it/)的是 **9 月 11 天版**（約 1,300 萬行，在 Anthropic 提供的機器上跑），證明走的是 1995 年的經典路線；零 `sorry`、只用三條標準公理的明文出自 [repo README](https://github.com/anthropics/fermats-last-theorem)；演講主角是 **11 月 28.7 小時千人版**，技術報告揭露有提供 60 個敘述、路線大綱、定義與 47 個 9 月已證引理，且查無公開獨立 repo 供外部重編譯。另 CL-Bench 題數為 30 題非口述 40 題。 |
| Horthy | 「Factory 開源 Oxlint rules repo」「整座程式庫零 `useEffect`」「20-agent 優化桌面效能成功」 | Factory 公開的是 **ESLint** 外掛（`Factory-AI/eslint-plugin`），Oxlint 約百條防 slop 規則實為社群 `dmmulroy/anti-slop`；零 `useEffect` 為口頭絕對化；現場 20-agent 實驗到散場零 PR。 |
| Lebedev | 「PostHog 靠單一系統 shipped 6,000 PRs」「前 10 份免費」「競品 Scout 修正 LogRocket 的 server support」 | 6,000（月里程碑）、66,000+（跨客戶累計）、15,000+（內部審查累計）口徑各異；現行文件為首月 $10 credits 約涵蓋最多 5 份報告；閱讀頁把投影片的 LogRocket `surveys` 誤寫成 `server support`。 |
| Liu | 「Walter Benjamin 寫藝術從手解放到眼與聲音」「Steve Ruiz 的 prompt 讓 app 快 20%」「數學家領導人類基因組計畫」 | Benjamin 1935 年論文原文無「and to the voice」；20% 為口語誇飾無依據；HGP 領導史與救狗／北海道農業機器人案例均有過度個人化或細節出入。 |

## 個人開發者最值得試的 5 招

1. **評估 harness 改看「每題成功消耗的 token 與 cache hit」，別只看有沒有過**：若加了一堆自訂工具或長系統提示，先對照單一 shell＋必要媒體／結構工具的 token 消耗與前綴快取命中率；模型升級後定期回刪過時規則。出處 Schmid。強度低至中：數據為廠商自報且未公開評測集。
2. **為平行 agent 設「同時開啟 PR 上限」與單次任務預算**：一人或小團隊先限制同時最多 2 個 open PR（其餘放 draft 遞補），並給每個任務設明確步數／token 上限與依計價階梯提早壓縮的門檻，避免被 review 洪水或階梯費率反噬。出處 Horthy、Kumar。強度中低：團隊自報與官方費率核對。
3. **把「探索筆記」與「已驗證落地狀態」分開存放**：跑多步或多子 agent 時，探索草稿、計畫與推理寫進獨立資料夾或筆記表，唯有跑過確定性驗證（編譯、型別、測試）的改動才進主分支；需要離線整理記憶時以不可變原始紀錄為底、單一寫入者分檔整理。出處 Martin、Horthy。強度中低：跨場結構一致，但非受控軟體實證。
4. **重複的 review 糾正先變確定性 lint，最後才寫進散文 skill；大 PR 按講解順序補證據**：把反覆抓到的模式（如濫用 `useEffect`）寫成靜態規則，PR 拆成「產品變更 → 資料／API → UI」順序並附實跑錄影，並對不可逆動作維持程式級封鎖（不只靠 prompt 說不要做）。出處 Horthy、Lebedev。強度中低：多位實戰團隊收斂，但自動改 skill 的回歸評測仍缺解法。
5. **用便宜的確定性 pre-check 擋掉無意義的排程 agent 空跑，並把系統錯誤跟「已攔截」分開紀錄**：任何常駐監控或定期掃描 agent，先用 SQL／腳本確認指標或錯誤真的變動再喚醒模型；設預算限流時務必顯性回報被限流，避免靜默失敗被誤當成安全通過。出處 Lebedev。強度低至中：來自 PostHog 實務與現場 demo 踩坑觀察。

## 逐場深讀頁

- [[Philipp-Schmid-刪掉九成-harness-反而更好]] — DeepMind 講者以約 350 題比較 Bash 與結構化工具 harness，主張指標該看每題 token 而非只看準確率，附投影片原圖對比與官方回查
- [[Tejas-Kumar-從空迴圈建立-coding-agent-harness]] — IBM 講者從空迴圈現場實作工具註冊、權限與預算護欄、快取壓縮與階段子代理，並對照 Granite 本機模型、瀏覽器切換與 Managed Agents 取捨
- [[Jason-Liu-執行免費後的企圖心與責任]] — OpenAI DevEx 講者談執行成本趨零後的產品所有權、品味描述語言與跨領域好奇心，附歷史引文與跨界案例回查
- [[Ross-Cefalu-與-Dex-Horthy-從提示轉向委派]] — Factory 工作坊示範不寫碼協調者、共享資料夾與雲端沙箱委派，搭配前置規格、2-PR 限流、講解順序 PR 導覽與 lint 沉澱
- [[Lance-Martin-千個-agent-形式化費馬最後定理]] — Anthropic 講者拆解千個 agent 用 Git＋SQL 自治協作形式化 FLT，以及四層記憶與離線 dreaming／wiki 實驗，附 9 月與 11 月兩次實驗真相回查
- [[Alex-Lebedev-用產品遙測驅動-agent-產出功能]] — PostHog 講者拆解串接錯誤追蹤、Session Replay 與 90+ 排程 Scout 的自駕開發管線、ReviewHog 三層隔離審查與現場 demo 暴露的坑
