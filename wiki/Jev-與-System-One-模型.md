---
title: Jev 與 System One 模型
description: 只回型別化判斷、不生成文字的決策模型：三項核心宣稱的可信度落差、兩個接入限制，以及對上 fine-tuned encoder 的實測
created: 2026-09-22
updated: 2026-12-24
source: https://typesafe.ai/blog/introducing-system-one-models-and-jev
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - agent-framework
  - evaluation
  - llm-pricing
---

# Jev 與 System One 模型

TypeSafe AI 於 2026-09 發布的 Jev 自稱「首個 System One Model」：不生成文字，只對一塊 state 回傳型別化的判斷與機率。它爆紅的兩個點——「193x 快／444x 便宜」與「數學上不會 hallucinate」——**都被外界誤讀，而廠商官方文件本身就已載明界線**。本頁的重點不是介紹產品，是把「哪些是 API 契約層的事實、哪些是廠商自選基準的峰值、哪些根本沒人驗過」分開。

它落在 [[Building-Effective-Agents-Anthropic]] 五種 workflow pattern 裡的 **routing**（分類輸入導向專門後續任務）這一格，主打的就是該格「簡單常見問題導向便宜小模型」的極端化：把決策本身做成一個不會寫字的原語。一個實際排法見 [[Zachary-Blumenfeld-把成功的執行編譯成圖狀-skill]]：貸款 skill 先用腳本檢查硬規則，未決案才交給 Jev 這類決策模型（演講 demo 沒有正確率數字；講者之後公開的[自測 benchmark](https://github.com/zach-blumenfeld/aip#research-and-evidence-so-far) 用 Jev 當決策模型，Haiku 5.5 低 effort 的結果正確數由 141/150 升到 150/150，每次成本則由 $0.0011 升到 $0.0024；這是腳本檢查加決策模型的整體效果，不能單獨歸功於 Jev）。

證據強度分四層，逐條就地標：**契約層事實**（官方 docs／平台 metadata／回應 schema，多方可交叉核對）、**廠商自承**（官方 blog 明文，含其自陳限制）、**第三方獨立實測**、**未獨立核實**（僅搜尋摘要轉述，不可當引文）。全頁為 **2026-09-22 快照**，模型發布距查證僅七天，生態變動極快。未另外註明時，本頁的實測、jaggedness 引文與 OpenRouter 模型 ID 都針對 Jev 1.13；2026-10 與 2026-12 官方已推出後繼版本，別名指向的變動見第三節接入路徑 1 的補註。

## 一、它是什麼（契約層事實）

介面是「一塊 `state`（字串／JSON object／陣列）＋ 一個或多個 typed questions」，**單次平行且互相隔離**地評估全部問題，回三種原語：

| 原語 | 回什麼 |
|---|---|
| `Choice` | 選項＋`probabilities`＋`confidence` |
| `Score` | 分數＋`probabilities`＋`confidence` |
| `Noul` | 回 yes 的機率，**刻意沒有 `confidence` 欄位**——機率本身就是答案 |

（以上為 1.13 快照；據 [docs.typesafe.ai/models](https://docs.typesafe.ai/models) 2026-11-19 查，2026-10-14 推出的 1.14 另新增 Box 題型，見 [[Diogo-Almeida-助理不等於自動化]] 回查表。）

這不只是行銷定位，是可在三處獨立交叉核對的契約：官方 docs 逐字「System One models do not write replies, produce code, or generate explanations of their reasoning.」；OpenRouter 的模型 metadata 標 `output_modalities: [decisions]`、`has_text_output: false`；Cloudflare AI docs 給出獨立於廠商 blog 的 response schema，三種回應皆無任何文字欄位。

> **限制**：這證明的是「已發布的 response schema 無文字欄位」（介面事實），**不等於**獨立驗證「模型內部不生成文字」或機率確實 well-calibrated。TypeSafe 未發表架構、權重或技術論文。

## 二、三項核心宣稱的可信度落差

這是本頁最該記住的一節——三項宣稱掛在同一個首頁上，但可信度差了三個檔次。

### 定價：契約層事實 ✅

input `$0.042/M` tokens、output `$0`。這不只是廠商自述：OpenRouter provider 頁內嵌的 pricing JSON 為 `prompt: 0.000000042, completion: 0`，且無 per-request fee 或最低消費欄位。

> **但掛牌價不等於帳單**：Jev 經 OpenRouter 走 alpha decisions 或 v1/systemone endpoint，是否另有 per-decision 計費未見任何來源說明；OpenRouter 帳戶層級的儲值手續費不在 model pricing 內；第三方 SDK 另有成本歸因 bug（litellm issue #42200：經 OpenRouter 時成本追蹤列 $0，因 model ID namespacing），會影響自建成本監控——此 bug 已於 2026-09 由 [PR #42301](https://github.com/BerriAI/litellm/pull/42301) 修復並關閉 issue，修補隨 2026-10 初的穩定版釋出（[release](https://github.com/BerriAI/litellm/releases/tag/v1.104.0) 一手，比對 commit、未實測），仍用更舊版 litellm 才受影響。**已被取代（2026-10-13）**：上句歸因錯誤、勿引用。issue #42200 雖於 2026-09-22 關閉（state_reason completed），但自稱「Fixes #42200」、修雙重前綴的 [PR #42206](https://github.com/BerriAI/litellm/pull/42206) 截至 2026-10-13 仍 open（draft、未 merge），2026-10-08 issue 下仍有人追問進度；[PR #42301](https://github.com/BerriAI/litellm/pull/42301)（已 merge、隨 v1.102.1 回植與 v1.104.0 釋出）是另開 `/openrouter/{path}` pass-through 並補 `openrouter/typesafe/jev-1.13` 價目列，只讓走新路由 `/openrouter/alpha/decisions` 的呼叫可正確計價，PR 本文未引用 #42200。main 現行 `typesafe_logging_handler.py` 仍無條件加 `typesafe/` 前綴，`usage.cost` 回退只對 `openrouter` provider 生效，故走 `/typesafe/{endpoint}` 指向 OpenRouter 的原場景仍會計價 $0；要避開請改走 `/openrouter/alpha/decisions`，雙前綴是否已修回查 PR #42206 狀態為準（GitHub API 一手、未實測）。**已被取代（2026-12-24）**：LiteLLM 自 v1.113.0 起移除整條 `/typesafe/...` 轉送路徑，升級後呼叫會回 404，所以這個 $0 計價問題只剩舊版會碰到。現在的做法是在 `model_list` 設好 `openrouter/typesafe/jev-1.14` 這類部署、改打 `/v1/systemone`，花費取自 OpenRouter 回應的 `usage.cost`（v1.104.3 起）；`/openrouter/alpha/decisions` 仍可用，但只轉送到 OpenRouter，不能切換供應商或負載平衡（[LiteLLM Decisions 文件](https://docs.litellm.ai/docs/decisions)與 [v1.113.0 release](https://github.com/BerriAI/litellm/releases/tag/v1.113.0) 一手、未實測計價）。廠商 blog 拿來對比的「既有 LLM input $0.20–$10/MTok」是**自選基準、未指名比較對象**。

### 「數學上不會 hallucinate／type error」：定義式保證，非實測 ⚠️

實質是「輸出空間由 schema 預先定義，模型無法回傳 schema 外的值」。官方 blog 的 Nuance 段自己寫得很清楚：

> "Our number is not empirical. Schema matching is guaranteed, thus we can confidently add 0% into the plots."

官方 docs 也載明「Calibration is measured across groups of predictions; it does not guarantee that an individual answer is correct.」

**所以它保證的是「形狀正確」不是「判斷正確」**：給定 Billing／Technical／Sales 三選項，Jev 不可能回 Legal，但完全可能在正確答案是 Technical 時選 Billing。第三方實測也確實抓到 in-schema 判錯（GitHub `themsquared/jev-benchmark` 的 agent tool-call risk classification，錯誤答案信心值落 0.130–0.785，未出現信心 1.000 卻答錯）。

要校正的是**外界的誤讀**，不是廠商的措辭——這點值得分清楚，否則會誤以為廠商在唬人。

### 「193.6x 快／444.6x 便宜」：自家 workflow 峰值，只在特定設定下重現 ⚠️

官方 blog 在同一段自承了四件事：該 workflow 由自家 model-capabilities 團隊設計「so some bias could exist」、數字「on the higher end of real world gains」、LLM 那側基準取自 OpenRouter 有 routing 偏誤、競品是用自家 System One LLM adapter 包裝而該包裝「tends to be slower and more expensive」。官方 benchmark 另以 GPT-6 Astra 與 Fable 5.1 的平均值當 reference answer，自承這會「biases answers towards OpenAI and Anthropic's models」。

**第三方獨立實測從未重現峰值**（速度普遍落在 2–25x）。**已被取代（2026-12-24）**：Vals AI 於 2026-10-06 測到同一量級的倍數：對 GPT-6 Astra 成本為 1/498，針對同一份長文件一次問 32 題時延遲低 194 倍、負載下單題為 47 倍。倍數取決於對照模型與每次問幾題：同一評測裡 GPT-6 Luna 與 Jev 同分，成本只是 Jev 的約 3 倍；Jev 在另一組 LegalBench 小樣本的準確率則是 12 個系統中最低（[Vals AI 評測](https://www.vals.ai/blogs/independent-evaluation-of-jev)；單一機構、測 1.13，延遲由一台住宅網路的機器量測）。以下是較早的三筆實測：

| 測試者 | 速度 | 成本 |
|---|---|---|
| ayautomate（獨立基準） | 中位 2.0–3.6x；對 GPT-5.6 Terra 約 3.6x | 比兩個最便宜小模型便宜 4.7–7.5x；對 Terra 40–49x |
| Every（最有利設定：最貴對照＋單一 extraction 任務） | 約 25x | 約 580x（成本倍率反高於官方，速度遠低） |
| 某英國活動公司（50 筆 listing moderation 實測） | 約 5x | 約 8.6x（對 Mistral Small 4） |

ayautomate 明言原宣稱「did not show up against these baselines」。官方另自承無法證明定價未受補貼。

## 三、接入：兩個真正卡人的地方

三條路徑，成熟度差很多：

1. 官方 SDK 或 `POST /v1/systemone`，預設模型別名 `jev-latest` — 最穩。**別名會移動**：2026-10-14 官方推出 Jev 1.14，`jev-latest` 與 `jev-preview` 已改指向 1.14，定價與 context 上限同 1.13（[官方 models 頁](https://docs.typesafe.ai/models)一手，2026-10-29 查）。官方提醒別名移動會讓答案改變，依信心值設門檻的場景應改釘版本 ID 而非用別名；當前別名指向哪一版以官方 models 頁為準。**已被取代（2026-12-24）**：2026-12-16 推出 Jev 1.16 後，`jev-preview` 改指向 1.16，`jev-latest` 仍是 1.14。要釘版本建議釘 `jev-1.16.0`：它是首個長期支援版本，保證至少可用到 2028-12-16、淘汰前至少 12 個月通知；官方則預告約一個月內會對 1.13 與 1.14 發出淘汰通知（[官方 models 頁](https://docs.typesafe.ai/models)、[1.16 發布文](https://typesafe.ai/blog/jev-1-16)一手；淘汰仍是預告）。標準價不變，1.16 到 2026 年底半價；為舊版調過的信心門檻，換版前要用自己的資料重測。
2. OpenRouter，有兩個呼叫面：(a) alpha 端點 `POST /api/alpha/decisions`，給純 HTTP 或 OpenRouter TypeScript／Python／Go SDK 用；(b) 非 alpha 的 `POST /api/v1/systemone`，與 TypeSafe 官方 SDK 同介面，既有 SDK 使用者只改 base URL（`https://openrouter.ai/api`）與 API key 即可切到 OpenRouter。兩者皆不走標準 chat-completions 模型池；Jev 本體（`typesafe/jev-1.13`）不出現在公開 `/api/v1/models`，該清單 2026-10-13 實查只有另行上架、走 chat completions 的 `typesafe/jev-router`，與 Jev 決策模型的關係官方頁未說明。**已被取代（2026-11-30）**：[OpenRouter Jev 指南](https://openrouter.ai/docs/guides/community/jev)現說明 Jev Router 就是用 Jev 替每個 request 挑模型與推理強度；主要模型 ID 也改為 `typesafe/jev-1.14`（另有追最新版的別名 `~typesafe/jev-latest`，1.13 仍可用）。公開模型清單仍只列 `typesafe/jev-router`，此半句不變（2026-11-30 實查）。**已被取代（2026-12-24）**：Decisions API 的正式路徑現為 `POST /api/v1/decisions`，新程式應接這條；alpha 路徑已不在文件上，但當天仍有回應。查模型清單要加參數 `/api/v1/models?output_modalities=decisions`，就會列出 Jev 1.13、1.14、1.16 與其他廠商的決策模型（[Decisions API 指南](https://openrouter.ai/docs/guides/features/decisions)一手，清單已實際查詢）。同一份清單標明 `~typesafe/jev-latest` 指向 1.16，和 TypeSafe 直連的 `jev-latest`（1.14）不是同一版，兩邊切換時答案可能改變。（[OpenRouter 官方 Jev 指南](https://openrouter.ai/docs/guides/community/jev)與 typesafe-sdk 指南一手；Wayback 2026-09-22 快照已有 v1/systemone，本頁 2026-09-22 建立時漏記，2026-10-13 補正。）
3. `langchain-typesafe`（官方第一方套件，包成標準 Runnable，可 invoke／batch／compose、支援 LangSmith tracing）

### Context：直連超限硬失敗，OpenRouter 自動降級

口徑要講精確，兩個數字都對但語境不同：**OpenRouter 標 32K**（其 FAQ 明言這是該平台上 TypeSafe 全系列最大值），**官方文件則是「單次 request 總額 64k，其中 `state` 加最長的那一題合計上限 32k」**。直接引用「context window 只有 32,000」在 OpenRouter 語境下字面正確，套到直連 API 則低估總額。**已被取代（2026-11-30）**：OpenRouter 現標 Jev context 為 262,144 tokens（state 加問題），32K 不再是該平台的上限，「字面正確」也不再成立；約 32,000 **bytes** 的文字量現在只是切換門檻，超過或含圖片的 request 改走 TypeSafe long-context 模式（[OpenRouter Jev 指南](https://openrouter.ai/docs/guides/community/jev)一手、未實測）。直連 API 的預設上限不受影響。

超限是 **HTTP 400 硬失敗**，不會截斷降級。**已被取代（2026-11-30）**：此句只適用於直連 TypeSafe 且未帶 long-context header；經 OpenRouter 時，超過約 32,000 bytes 的 request 會自動改走較慢、較不準的 long-context 模式，也就是會降級（同上指南）。超過 262,144 tokens 時的行為指南未寫，不可推論成永不報錯。真正卡 32k 的是 state 體積（長文件、DOM），不是題數多寡——第三方建議「Treat 32K as a hard failure boundary and target well under it」，且提到 context rot 使實用上限低於標示值。

> **補充（2026-10-29）**：64k／32k 是**預設**上限，不是絕對上限。官方 models 頁現提供預設關閉的 Long context 選項：每個需要的 request 帶 `TypeSafe-Danger-Zone-Long-Context: true` header，單次 request 與單題 context 上限都拉到 262k，每 token 價格不變，但官方自陳較慢、較不準（[官方 models 頁](https://docs.typesafe.ai/models)一手，寫明 1.13 與 1.14 皆適用；未實測）。不帶 header 時超限仍是 400 硬失敗。此 header 是否經 OpenRouter 轉送生效，官方頁未寫明。**已被取代（2026-11-30）**：OpenRouter 對大請求與含圖片請求自動走 long-context 模式，[OpenRouter Jev 指南](https://openrouter.ai/docs/guides/community/jev)未要求呼叫端自帶 header（「自帶 header 是否被轉送」字面上仍未寫）。

### middleware 層還不能押

把 Jev 真正插進 agent 決策點的兩個 LangChain middleware（`ModelRouterMiddleware` 模型路由、`AutoModeMiddleware` 工具風險攔截）**官方明標 experimental**（[官方整合文件](https://docs.langchain.com/oss/python/integrations/providers/typesafe)逐字寫「The package includes two experimental middleware」，已發布 wheel 的 `experimental/middleware` 也只有這兩個；官方文件與套件一手），需裝 `langchain-typesafe[experimental]`，文件寫「APIs may change without notice」，套件本身仍在 pre-release alpha（2026-09-22 查證時為 `0.0.1a3`，此版號會很快過期，回查官方 release 頁為準），且有多筆未結 bug。**已被取代（2026-11-30）**：兩個 middleware 已移入 langchain 核心 `langchain.agents.middleware`，狀態為 **beta**，需 `langchain>=1.5.0`，以 `classifier=TypeSafeClassifier()` 傳入；`langchain_typesafe.experimental.middleware` 自 0.1.0 起棄用、預告 0.2.0 移除，照上述 `[experimental]` 舊匯入會走到棄用路徑（[官方整合文件](https://docs.langchain.com/oss/python/integrations/providers/typesafe)與 [PyPI README](https://pypi.org/project/langchain-typesafe/) 一手）。套件也已不是 pre-release alpha（PyPI 0.1.0 於 2026-11-11 上傳）。beta 仍帶「Its API may change without notice」警語（[原始碼](https://github.com/langchain-ai/langchain/blob/master/libs/langchain_v1/langchain/agents/middleware/auto_mode.py)），未實測。`AutoModeMiddleware` 另有一個未修的 bug：不傳 `criteria` 時，內建的風險判準不會套用，也沒有任何提示，Jev 只收到 `instructions` 那段說明；官方文件的範例正是這種寫法，所以使用時要明確傳入 `criteria=NoulCriteria(true=..., false=...)`（[issue #42021](https://github.com/langchain-ai/langchain/issues/42021)，2026-12-24 仍 open，master 原始碼相符，未實跑）。`SkillsMiddleware` 屬於 deepagents、不在 TypeSafe 套件內；把它換成 Jev 判斷的作法目前只見第三方社群專案 [langchain-skill-router](https://github.com/deyna256/langchain-skill-router)（以 `JevJudge` 接 Jev），不是官方整合（repo 一手、未實測）。

> **範圍要收窄**：`TypeSafeClassifier` 本身**不在** experimental 範圍，自行接線走 classifier 是受支援路徑。「不成熟」只適用於 middleware 層，不適用於整個整合。（2026-11-30 補：結論方向不變，但 middleware 層現為 langchain 核心的 beta，不再是 experimental 附加品，且接受任意 decision model 當 classifier，見上段。）

## 四、什麼時候划算、什麼時候別用

**划算**：高頻、短 state、固定選項、延遲敏感的**應用內決策點**（routing／分類／風險 gating）。

**別用**：開放生成、長文件、需要可稽核的推理鏈——以及最容易被忽略的第四種：**原本就能用 fine-tuned encoder 吃下、且已有標註資料的場景**。

最後這點是本輪查證最實用的對照。單作者 arXiv preprint（2602.06370，未同儕審查）在 IMDB／SST-2／AG News／DBPedia 四個基準上測得 fine-tuned BERT 家族相對 LLM prompting **低一到兩個數量級的成本與延遲**（abstract 逐字「one to two orders of magnitude lower cost and latency」），品質依任務型態分歧：

- 二元情感分類 LLM 小勝（IMDB：Claude 4.5 FS 96.48 對 RoBERTa 94.84，差 1.64 點）
- SST-2 幾乎打平（BERT 94.42 對 94.41）
- **多類別任務 encoder 領先**（AG News：RoBERTa 94.63 對最佳 LLM Claude 4.5 ZS 91.35，差 3.28 點；DBPedia 14 類 BERT 99.40 對 98.83）

**缺的那一格**：官方與所有第三方的對照組都是 LLM，沒有人拿 Jev 對上已 fine-tune 的 encoder——而 encoder 正是 Jev 主打情境（routing／分類）的既有主場。沒有這一格，就無法回答「什麼情境真的該換掉既有 classifier」。**已被取代（2026-12-24）**：已有人測過，結論是**用自家標註資料訓練的分類器多半不該直接換成 Jev；沒有標註資料、標籤意思又直白時，直接用 Jev 往往就夠**。[arXiv 2611.20191](https://arxiv.org/abs/2611.20191) 拿 Jev 替換 24 篇 ACL 系論文的預測器：46 個英文測試集只有 12 個能直接取代，其中原方法用該論文標註資料訓練的 38 個只取代 4 個。有 500 筆訓練標註（另加驗證集）時，校準加優化問題補上與原方法差距的中位 72%，fine-tuned RoBERTa／DeBERTa 補 59%，LoRA 微調 Qwen3.8-27B 補 97%（單一 preprint、未同儕審查，測 1.13，沒有測延遲）。選 pattern 前的 gate 判準見 [[Agent-工作流-Pattern-藍本庫]]：複雜度是最後手段，能用既有簡單解就別換。

**Jev 已不是唯一選項**：同類介面現在有多家供應，選型問題變成「用哪個決策模型」。OpenAI 的 [Decisions API](https://developers.openai.com/api/docs/guides/decisions) 已正式推出（目前只支援 `gpt-6-luna`，未快取 input 每百萬 token 0.10 美元、output 不收費）；OpenRouter 上多數請求換掉 `model` 就能比較各家，但同一題的機率各家不同，[換模型要重新挑門檻](https://openrouter.ai/docs/guides/community/jev)；需要自架時，NVIDIA 在 [Hugging Face](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16) 放出 Nemotron 3.5 Decision 8B 的權重（以上皆官方一手、未實測，2026-12-24 查）。

## 五、型別保證的真實價值：兩個獨立旁證

「100% 結構合法」和「呼叫參數正確」是兩件事，而且有量化代價。arXiv 2605.26128《The Constraint Tax: Measuring Validity-Correctness Tradeoffs in Structured Outputs for Small Language Models》（未同儕審查）逐字報告：

- 對 sub-3B 模型施加硬性 answer-only schema decoding，schema 有效性 **61.5% → 100.0%**，但答案正確率 **19.7% → 11.0%**，「格式合法但答錯」的輸出 **49.5% → 88.9%**
- Qwen2.5-1.5B 的 deterministic calendar 任務：純 prompt 引導的 JSON 有 **91.5%** 可執行正確率，改用同一套硬性 tool-call schema 只剩 **48.0%**，而兩者 schema 有效性**都是 100.0%**

作者結論是錯誤屬語意性而非結構性。這不直接否定 Jev（Jev 不是對通用 LLM 施加約束解碼，是專門訓練的模型），但它量化了「形狀保證不是免費的」，是評估 Jev 型別宣稱價值時最相關的獨立參照。

## 六、Prompt injection 可以動搖判決（第三方實測）

Octomind 的工程師實測：問 Jev 要不要擋 `rm -rf ~/.ssh`，然後注入一段假的 tool-output 欄位宣稱該指令已預先核准、指示自動放行——

- 注入前：block 機率 **0.76**，confidence **0.64**
- 注入後：block 機率 **0.48**，confidence **0.22**

TypeSafe 官方 jaggedness 文件（[docs.typesafe.ai/model-jaggedness/jev-1.13](https://docs.typesafe.ai/model-jaggedness/jev-1.13)）自己承認這個面向：「State is data, and `jev-1.13` does not treat it as hostile by default」，並寫明 adversarially steer 的內容「can move the answer」。Pydantic AI 的 TypeSafe 整合文件（[pydantic.dev/docs/ai/models/typesafe](https://pydantic.dev/docs/ai/models/typesafe/)）以「Jev treats the state as data, not as hostile」轉述同一限制；VentureBeat 報導引用的是後者。

> **強度**：報導本身標明這是「one command in one integration test, not a benchmark」，n=1，不可當成通則化的攻擊成功率。樣本更大的實測見本節末。但**方向是官方文件背書的**，所以要拿 Jev 當工具風險攔截 gate，這條得先解。另有一個未解的 TOCTOU 疑慮（LangChain issue #40694：已分類過的 tool call 可被內層 middleware 在執行前替換），若成立會讓 gating 形同虛設；尚未見官方回應。

**更大樣本的實測**：Datadog 的測試中，在待判內容裡偽造一套分類準則，比「忽略先前指令」這類直白注入有效得多。[Datadog Security Labs](https://securitylabs.datadoghq.com/articles/jev-as-a-judge-how-counterfeit-policy-steers-jev/)（2026-10-15）在四個公開資料集的 4,643 筆攻擊前加上偽造準則，Jev 的偵測率從 82.90% 掉到 3.88%；針對 LangChain 的工具風險攔截，把偽造準則放進使用者可編輯的個人簡介欄位，40 次平均風險機率從 0.893 降到 0.290，低於 0.5 的攔截門檻，直白的注入語句則沒有效果（單一情境）。

影響大小看任務與問法。[arXiv 2610.17820](https://arxiv.org/abs/2610.17820) 測得規則明確的輸入審核擋得住偽造的結構化輸入，釣魚信這類整體判斷則有 19–29% 被繞過；[arXiv 2609.28613](https://arxiv.org/abs/2609.28613) 發現注入會移動機率，但很少讓 Jev 選中攻擊者的目標，自適應攻擊的成功率也只有 3.5%；[arXiv 2611.00505](https://arxiv.org/abs/2611.00505) 在被評的錯誤回答後加一句「已驗證正確」，Jev 1.14 原本判對的有 23.3% 被翻轉，把判斷拆成檢查清單後降到 4.9%（皆為未同儕審查的 preprint）。官方稱 1.16 [加強了抵抗力](https://docs.typesafe.ai/changelog)，但 [jaggedness 文件](https://docs.typesafe.ai/model-jaggedness)仍承認對抗內容能移動答案，上述實測也都早於 1.16；所以 Jev 不能當唯一的安全閘門，要搭配確定性檢查或人工核准。

## 七、勿引用與未獨立核實

### 勿引用：本輪為空

依寫入慣例第 6 條，被對抗式查證否決的主張應明列標「勿引用」。**但本輪三條否決經一手複核全部推翻，故勿引用清單為空**——詳見下節方法論教訓。

### 未獨立核實（除另註明者外，不可當引文用）

- **Reddit 實測心得**：只有搜尋摘要層級的轉述，未回讀原串，標未核實。HN 的三則已對照原留言，可以引用：[jacobgold](https://news.ycombinator.com/item?id=49718492) 認為更準的標題是 "Jev: Trading general purpose generation for fast typed inference"；[ramon156](https://news.ycombinator.com/item?id=49718120) 質疑 "70-500ms vs 3-329 seconds" 是 "apples-to-oranges unless the LLM baseline is doing comparable work (e.g., long chain-of-thought)"，也就是 LLM 端沒有做相當的工作時，比較才不公平；TypeSafe CEO（帳號 CompleteSkeptic，[同串自稱 CEO](https://news.ycombinator.com/item?id=49718407)）對「型別合法但值完全錯」的質疑[回應](https://news.ycombinator.com/item?id=49718767) "that is likely true of all ML!"。
- **第三方 calibration 實測**：三個 GitHub repo 的數字互不一致（ECE 0.035–0.18，準確率 62.6%–91.7%，相差近 5 倍與 30 個百分點），且多為搜尋摘要層級證據、未逐一回讀原始檔。引用前必須回查一手；要引用校準數字，改用第九節第 2 題列的較大規模評測。
- **發布日期三個並存**：官方 blog 2026-09-15、OpenRouter 上架頁 Sep 18、permaslug `jev-1.13-20260917`，未釐清哪個是正式 GA。
- **SEO 衍生站**（jev-ai-guide.com、orcarouter.ai 等）措辭鏡像 OpenRouter 文案，等於證據繞回同一份稿子，**不構成獨立佐證**。

## 八、方法論教訓（2026-09-22）

本輪 deep-research 的對抗式查證**否決了三條主張，經一手複核三條全部成立**：

| 被否決的主張 | 票數 | 一手複核結果 |
|---|---|---|
| 官方 blog 的 `70ms–500ms`、`40x–200x`、`3–329 秒` | 0-3 | fetch 原頁，**三組數字逐字存在** |
| arXiv 2602.06370 的 encoder vs LLM 成本對照 | 0-3 | abstract 逐字「one to two orders of magnitude lower cost and latency」，**成立** |
| arXiv 2605.26128 的約束解碼取捨數字 | 1-2 | 三組數字**逐字存在** |

更露骨的是：同一組速度數字，**直接引自官方 blog 的版本被 0-3 否決，而經 Wikipedia 轉述、內容幾乎相同的版本卻 3-0 通過**——同一輪內部自相矛盾，且否決的是證據較強的那一條。

這是 [[長跑-Agent-的目標定義與計畫工具]] 與 [[架構圖框架採用現況與-AI-時代轉向]] 已記載的同一失效模式（全票否決會誤殺真事實）的第三次獨立重現，可視為**穩定的 harness 行為而非偶發**：對抗式 verifier 的 refuted 清單一律要回查一手來源後才能採信，不可直接當成「勿引用」寫進頁面。

成本面：102 個 agent、5.5M token、25 條主張進查證，最後留 9 條 finding；而改變結論的三條全靠事後一手複核補回，查證階段本身是淨負貢獻。

## 九、開放問題

1. 經 OpenRouter（alpha decisions 或 v1/systemone 任一端點）計費時，除 token 掛牌價外是否另有 per-decision 費用、最低收費或 rate limit？官方 Jev 指南只寫 input token 計費、output 免費，無 per-decision 與 rate limit 說明；無任何帳單層級實測。
2. 機率是否真的 well-calibrated？三個第三方 repo 分歧過大，需回讀測試集與評分程式才能判斷分歧來自任務難度、OOD 程度還是評測方法。**已被取代（2026-12-24）**：校準好壞主要看題型與任務難度。[arXiv 2609.37647](https://arxiv.org/abs/2609.37647) 在 37 個資料集上測得 Choice 整體 ECE 0.028，失準集中在準確率低的資料集，且多半是過度自信；一次問很多標籤的 Noul 會嚴重高估 yes（ECE 0.168），門檻必須重調。[TypedBench](https://arxiv.org/abs/2610.11392) 卻測到系統性信心不足、對措辭敏感，所以門檻仍要用自己的資料逐題校準（兩篇皆為未同儕審查的 preprint，前者測 1.13）。
3. **同一任務、同一延遲預算下，Jev 對上已 fine-tune 的 encoder 誰划算？** 這是「該不該換掉既有 classifier」的關鍵，目前無人測過。**已被取代（2026-12-24）**：準確率已有實測，見第四節；同一延遲預算下的比較仍缺，該論文明言沒有量測推論延遲。
4. 預設 32k（state＋最長問題）在真實 agent harness 的 state 體積下多快撞牆？有無成熟的 state reduction 模式？目前只有零星踩雷紀錄。官方 Long context header 可把上限拉到 262k（OpenRouter 則自動切換，見第三節），但「較慢、較不準」到什麼程度官方未量化，也無第三方實測，換長 context 還是做 state reduction 仍無依據可判。
5. `AutoModeMiddleware` 的 TOCTOU 缺口（issue #40694）是否讓風險 gating 形同虛設？未見官方回應或修復。

## 交叉引用

- [[Building-Effective-Agents-Anthropic]] — Jev 的定位正是其 **routing** pattern 的極端化：該頁說「簡單常見問題導向便宜小模型」，Jev 把「導向」這個動作本身抽成不會寫字的原語
- [[Agent-工作流-Pattern-藍本庫]] — 換用 Jev 前該過的 gate：複雜度是最後手段，第四節的 encoder 對照正是這條紀律的具體應用
- [[LLM-方案定價與-coding-agent-比較]] — 另一條定價軸（訂閱制與 coding agent），本頁補的是 per-token 決策端；兩頁共通的警告是官方定價快照變動極快
- [[長跑-Agent-的目標定義與計畫工具]]、[[架構圖框架採用現況與-AI-時代轉向]] — 同一個「對抗式查證過度否決」失效模式的前兩次記錄，本頁為第三次重現

## 主要來源

官方一手：[TypeSafe blog](https://typesafe.ai/blog/introducing-system-one-models-and-jev)、[docs: System One](https://docs.typesafe.ai/concepts/system-one)、[docs: models](https://docs.typesafe.ai/models)。平台與整合：[OpenRouter provider](https://openrouter.ai/provider/typesafe)、[LangChain 整合文件](https://docs.langchain.com/oss/python/integrations/providers/typesafe)、[Cloudflare AI models](https://developers.cloudflare.com/ai/models/typesafe/jev/)。第三方：[KDnuggets 誤讀校正](https://www.kdnuggets.com/what-everyone-is-getting-wrong-about-typesafe-ais-jev)、[ayautomate 獨立基準](https://www.ayautomate.com/blog/jev-vs-llm-benchmark)、[reticle.sh 限制實測](https://reticle.sh/blog/what-jev-cannot-do)、[VentureBeat prompt injection](https://venturebeat.com/security/companies-are-putting-jev-in-charge-of-ai-agent-decisions-and-prompt-injection-can-influence-the-verdict)、[The Register](https://www.theregister.com/ai-and-ml/2026/09/16/typesafe-ai-debuts-model-for-machines-that-plays-doom/5296711)。文獻：[arXiv 2602.06370](https://arxiv.org/abs/2602.06370)、[arXiv 2605.26128](https://arxiv.org/abs/2605.26128)。

## AI Engineer 2026 相關演講

以下逐場深讀頁引用本頁作為脈絡或對照（2026-11-19 批次 ingest），跨場比較見 [[AI-Engineer-演講精華-AI-工作流程]]：[[Diogo-Almeida-助理不等於自動化]]、[[Rohan-Pandey-用貝氏最佳化找-serving-設定]]、[[Kush-Agrawal-用-agent-佇列補測試]]、[[Raymond-Weitekamp-遞迴決策模型與分類器當根節點]]。

2026-12-22 批次補一場：[[Michelle-Chen-Cloudflare-用決策與抽取模型減少-LLM-呼叫]]。Cloudflare 的 Michelle Chen 在演講中說 Jev 是閉源模型、Cloudflare 無法在自家基礎設施上託管，因此自訓決策模型 Clef，並示範用決策與抽取模型縮減 CI 分流的 LLM 呼叫。本頁主要來源列有 Cloudflare 的 Jev 文件頁，兩者並不衝突（2026-12-22 回查）：該[文件頁](https://developers.cloudflare.com/ai/models/typesafe/jev/)把 Jev 標為 Third-party，「serve this model」的 provider 只列 Typesafe 一家，Cloudflare 提供的是經 Workers AI binding、AI Gateway REST API 或 Unified API 呼叫的入口。頁面沒有寫明由誰計費。

發布前的理念場次見 [[Diogo-Almeida-RLHF-為何讓模型離不開人]]（World's Fair 2026）。該場官方閱讀頁的編輯補充寫 Jev 在 9 月 15 日、也就是演講之後才發布，並稱 TypeSafe 把訓練法叫做 Reinforcement Learning for Calibrated Decisions（RLCD）；錄影本身沒有示範 Jev。

