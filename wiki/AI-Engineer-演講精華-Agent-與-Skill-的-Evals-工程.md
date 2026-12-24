---
title: AI Engineer 演講精華：Agent 與 Skill 的 Evals 工程
description: 綜合 AI Engineer 4 場 Evals 演講，對照單元測試分界、Skill 評測、高風險前置真值與大規模閉環調參，附回查踩雷總表
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://www.youtube.com/@aiDotEngineer/videos
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - evaluation
  - testing
  - skill
---

# AI Engineer 演講精華：Agent 與 Skill 的 Evals 工程

**重點**：

- 能用程式碼判定的先寫成確定性檢查；LLM judge 沒對人校準前，只當參考分數，不當硬阻擋。
- 測例要從真實使用紀錄長出來，並放進「不該觸發」的負向案例；評分結果要能表達「無法判定」，不混當通過。
- 高風險流程要在上線前就有真值，而且評測必須跑在變更生效之前。
- 四場都沒有公開嚴格對照實驗的商業成效數據，可以借用的是評測結構與踩雷邊界，不是數字。

本頁綜合 AI Engineer 頻道的 4 場演講（上架日 2025-08-06 至 2026-10-18，2026-12-17 擷取並回查外部一手來源），是 [[AI-Engineer-演講精華-AI-測試與驗證實戰]] 的姊妹頁：那頁談如何驗證 agent 寫出的程式碼，本頁談如何評測非確定性的 agent 與 `SKILL.md`。

**證據強度與限制**：

- 4 場講者都有廠商或平台背景（Uber Eats、Google DeepMind、ClickHouse 旗下 Langfuse、Vercel v0），演講與外部公開資料都缺少嚴格對照實驗的商業成效數據。
- 單場脈絡、可搬做法、回查依據與勿引用清單見文末「逐場深讀頁」。**引用任何數字或主張前，請回對應專頁與 raw 原文核對。**

## 1. Evals 與傳統單元測試的分界，以及四場各自守的層級

傳統單元測試與 E2E 守的是確定性程式碼（[[測試手段的優先序與成本]]、[[測試的執行階段分層]]），無法覆蓋機率性模型行為、多樣輸入分佈與過期指示。這 4 場剛好從小到大排出一條完整光譜：

| 層級與場次 | 評測對象 | 測例來源 | 評分器與門檻 | 角色與邊界 |
|---|---|---|---|---|
| 應用層起步（[[Ido-Pesok-Evals-不是單元測試]]） | 單輪應用層 LLM 行為（2025-06 脈絡） | 真實互動（👍/👎＋每週抽 100 筆 log），防「場外」與過度集中 | 簡單確定性 pass/fail 優先；CI 報表看「改善 vs 退步數」，不設硬阻擋 | 落在 PR 審查輔助／體檢層；未涵蓋重複取樣統計與模型×harness 交互作用 |
| Skill 評測（[[Philipp-Schmid-別在沒有-evals-前上線-skill]]） | `SKILL.md`（分 capability 與 preference） | 10–20 題真實 prompt（含負向近義不觸發）＋失敗 trace，乾淨環境跑 3–6 次 | regex／腳本斷言優先，質性才用 LLM judge；**評結果不評路徑**＋有無 skill 消融 | 守發佈前離線閘門，並讓過時 capability skill 靠 eval 退場、eval 本身畢業轉回歸測試 |
| 高風險前置（[[Doneyli-De-Jesus-與-Annabell-Schafer-高風險-agent-的-evals]]） | 金融／合規等多步驟 agent | 上線前先走專家策展、Shadow runs 或全 HITL 漸進放權；專家 10–30 秒極簡註記＋LLM 聚類 | **混合評分**：確定性程式碼評分器設硬門檻（如 recall ≥0.80），LLM judge 標 `advisory` | 嚴格對齊 [[單向門與雙向門-用可逆性決定驗證強度]]；但現場 demo 竟犯「先標 production 再跑 CI」的順序漏洞 |
| 大規模閉環（[[Soumya-Gupta-與-Jai-Chopra-大規模閉環-evals]]） | 多模態修圖多 agent 管線 | 定期抽樣線上流量送人類標註＋內測讚／倒讚＋A/B 漏斗切片 | Router 看 precision/recall；生成走 pairwise QA（`yes/no/unsure`，`unsure` 拒發）；上架前 Swiss Cheese 終檢 | 三條回饋匯流 Diagnoser＋Reflect/Synthesize 自動改設定，但自動發版未揭露 judge 一致率與過擬合防線 |

## 2. 跨場收斂的 4 條 Evals 紀律

1. **確定性評分器先上，LLM-as-a-judge 退居第二線或標 `advisory`**：Pesok 的字串比對、Schmid 的 `CHECK_REGISTRY` regex 斷言、Langfuse Run #29 的程式碼 `source recall` 硬門檻（LLM `correctness` 只標 advisory），三場方向一致。Uber 是例外：Router 用 confusion matrix 對照人工標註，修圖品質卻是靠多模態 LLM 做 pairwise QA 當關卡，而且沒有公開它與人的一致率。
2. **「無法判定」必須顯性處理，絕不混當通過**：做得最明確的是 Uber，pairwise QA 設 `unsure`，寧可少上架（coverage hit）也不放出無法驗證的食物照；Langfuse 則靠人工介入與拒答紅線。同一原則的另一種實作是 [[Nick-Nisi-與-Zack-Proser-讓-agent-交出完成證據]] 的 `exit 2` 契約。
3. **測例必須從真實流量長出來，且不能只測正向案例**：Pesok 強調從線上 👍/👎 與隨機 log 回收測例並剔除「場外」干擾；Schmid 強制加入「近義但不該觸發 skill」的負向案例；Langfuse 按風險切出多語、爭議與 red-team 資料集，並讓專家只寫 10–30 秒短評交由 LLM 聚類、避免叫專家憑空發明分類學。
4. **模型升級與設定迭代要靠「同一份回歸題庫」決定去留**：Schmid 提出 capability skill 退場後仍保留 evals（graduate evals），Uber 用原始黃金資料集卡關新設定，Pesok 維持常數 `data`＋共用正式環境 middleware 跑變數 `task`。

## 3. 核心張力與補洞對照

- **自動發版閉環 vs 先校準 judge 與人審 PR**：照搬 Uber 的閉環之前，先補上 judge 校準與獨立 held-out。
  - 講者說 Uber 的 Model Loop 讓 Prompt Optimizer 改完設定、通過原始黃金基準就自動註冊發版，但未揭露 judge 一致率，也未交代重複對同一份 golden set 擇優時如何防過擬合。
  - [[Saloni-Gandhi-與-Ziwei-Guo-先驗證-judge-再讓-agent-自改]] 的實測顯示 L1 judge 在低分側與人的一致率僅約 55%，L2 還會誤怪 rubric，所以 LinkedIn 堅持人審 PR 與獨立 held-out。
  - Langfuse 也反對把 trace 交給 coding agent 全自動修補。
- **刪掉 no-op skill 句 vs 誤刪保護條款**：用 Petrov 的方法找衝突與候選句，再用 Schmid 的乾淨環境 3–6 次任務 eval 做最終裁決。
  - Schmid 主張用 deletion test 與任務 eval 刪冗長句。
  - [[Nikolay-Petrov-量出-skill-裡模型已知的內容]] 補上關鍵風險：刪掉看似已知的內容，最容易誤傷否定句、版本與順序等保護條款（一個縮短版的知識保留分數還有 0.916，保護分數只剩 0.158）。
- **高敏感度防漏報 vs 誤報雪崩**：折衷做法是只對不可逆的合規紅線調高敏感度，其餘靠抽樣標註（Uber）或分段歸因控量。
  - Langfuse 在 Q&A 建議上線初期刻意容忍較多 false positives。
  - [[Stephanie-Jarmak-像科學家一樣測試-AI-agent]] 用算術示例（100 萬次合法動作 × 1% 誤報 ＝ 1 萬筆人工審查，非實測流量）警告誤報會壓垮專家佇列。
- **同一作者的前後不一**：Schmid 在 2026-07 本場強調非確定性任務每題至少跑 **3–6 次**，四個月後的 [[Philipp-Schmid-刪掉九成-harness-反而更好]] 做 350+ 題對照時每題卻只跑 1 次，所以那場的小幅分數差不能當結論。

## 4. 本輪回查最關鍵的失真與勿引用清單

每一條的依據都在對應專頁，多數列在「回查結果」與「勿引用」兩節。

**Schmid（Skill Evals）**

- 「200–500 行最佳、超過 1,000 行無效」：把 SkillsBench 的字數百分位分桶（Comprehensive 僅 N=5）與 `agentskills.io` 的經驗值混在一起。
- 「50% 失敗來自觸發錯誤」：沒有樣本數與分母，且與 SkillsBench 1.1 Finding 4 有張力；但同一論文各配置的 skill 呼叫率從 46% 到 99% 不等，也不能反過來說 skill 都會被讀到。
- 「117 題評測集開源」：未開源；「只改 description 就修掉 5／7 失敗」出自較早的約 20 題原型，不是這 117 題的結果，兩組不可混談。
- 「自生 skill 證明人寫不如不寫」：負增益測的是零人審、即席生成的 skill。
- 閱讀頁有一段程式範例是編者自行補寫，不是講者的程式。

**Uber**

- 「Uber Eats 年營收近 $90B」：FY 2025 的 $90.9B 是 **Gross Bookings**，Delivery 營收是 $17.25B。
- 「閉環自動調參完全不需人類」：真值持續依賴人類抽樣標註與內測。
- 「實證提升轉換率」：演講與外部公開資料都沒有前後量化數據。

**Langfuse**

- 「7 天省 1,400 次真人客服、成本不到 $7」：全是虛構 Northwind Bank 的示範資料。
- 「89 次投資建議違規」：89 筆是 input guardrail 篩出的客戶提問數，不是助手違規次數。
- 「Langfuse 全開源、無付費限制」：自架版的部分安全與治理功能（如 server-side masking）只在 Enterprise 付費版（[官方價目](https://langfuse.com/pricing-self-host)）。
- 台上與閱讀頁都沒提 ClickHouse 已於 2026-01 收購 Langfuse。

**Pesok（Vercel v0）**

- 「Fruit Letter Counter 是 GPT-4.1 實測」：這是虛構的教學故事。
- 「閱讀頁的 `scoreAnswer` 是 v0 原碼」：是閱讀頁編者自行編寫的。
- 「Pesok 推薦 Evalite」：全場示範的是 Braintrust 與 Vercel AI SDK middleware，沒有提到 Evalite。
- Q&A 問到單題該重跑幾次時影片截斷，沒有答案可引。

## 個人開發者最值得試的 5 招

1. **為自己的核心 `SKILL.md` 建 10–20 題 JSON 評測（含 3–5 題「近義不該觸發」負向題）**：用腳本在乾淨環境跑 3–5 次，優先用 regex／檔案與命令結果斷言驗「最終產出對不對」而非硬規定第一輪必讀哪檔；做「有無 skill」消融對照，模型升級後若無增益就刪 skill、但把 eval 留下當長期回歸測試。出處 Schmid。強度中低：方法清晰，但演講數字未公開評測集。
2. **把 Evals 接進 CI 當「改善 vs 退步」對比報表，而非一開始就設硬阻擋**：確定性規則（格式、編譯、必要工具呼叫、source recall）設硬 gate；語意型 LLM judge 先標 `advisory`，只顯示本輪哪幾題變好、哪幾題退步，等對人校準通過再談升格。出處 Pesok、Langfuse。強度中低：與 [[測試手段的優先序與成本]] 的 gate／體檢分界一致。
3. **從真實使用痕跡養測資，並用「短評＋聚類」提煉評分維度**：不要閉門造車寫 100 題假題目也不要先設計龐大評分表；把上線後踩雷、手動糾正或 [[Ben-Holmes-AI-agent-如何藏錯與抓錯]] 撈出的繞路 trace 收進資料集，自己花 10–30 秒寫一句具體失敗原因，累積 20–30 筆再讓模型聚類歸納成可測維度。出處 Pesok、Langfuse。強度中低：跨場高度收斂的實務流程。
4. **單向門／高風險流程強制「前置真值＋`unsure` 拒執行＋順序把關」**：動到外部發信、金流、權限或資料遷移前，先用 Shadow run 或人工核准建立基準資料集；評分器保留 `unsure` 分支直接退回人工，並確保 CI 評測跑在變更生效**之前**（避開 Langfuse 現場先貼 `production` 標籤才跑 CI 的坑）。出處 Langfuse、Uber。強度中低：對齊 [[單向門與雙向門-用可逆性決定驗證強度]]。
5. **用單一 flat JSON／統一結構記完一整條多步執行，再做分段歸因**：把每次 agent 執行的輸入、工具呼叫、中間判斷、重試次數、未走階段（記 `null`）與最終結果落成一份可查詢紀錄，方便跨模型／改 prompt 前後對照與重播失敗案例。出處 Uber、Langfuse。強度中低：實務工程習慣，無獨立效果量化。

## 逐場深讀頁

- [[Soumya-Gupta-與-Jai-Chopra-大規模閉環-evals]] — Uber 拆解 Uber Eats 食物照多模態 agent 的三段評測（Router confusion matrix、pairwise QA `yes/no/unsure`、Swiss Cheese 終檢）、flat JSON 紀錄與三條閉環回饋
- [[Philipp-Schmid-別在沒有-evals-前上線-skill]] — DeepMind 講者談 capability vs preference skill 分層、10–20 題含負向案例的 3–6 次乾淨重跑、regex 斷言優先、有無 skill 消融與 graduate evals
- [[Doneyli-De-Jesus-與-Annabell-Schafer-高風險-agent-的-evals]] — Langfuse 工作坊示範高風險 agent 的前置真值三法、應用端 PII 遮罩、專家短評聚類、混合評分（硬門檻＋advisory）與先標 production 的順序陷阱
- [[Ido-Pesok-Evals-不是單元測試]] — Vercel v0 講者（2025-06 脈絡）以籃球場比喻拆解應用層 evals 與單元測試的分界：真實流量回收、共用前處理 middleware、確定性計分與 CI 改善／退步報表
