---
title: Lance Martin 舊提示讓新模型變貴變差
description: 以約 50 張合成工單示範 prompt audit、快取排序與 hill climbing，另談 eval 設計、effort 起點與長時 agent 復原
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/ys6YQ2yfBpM-your-old-prompts-are-making-claude-worse
published: 2026-11-07
parent: "[[wiki/01.index]]"
tags:
  - context-engineering
  - evaluation
  - ai-agent
---

# Lance Martin 舊提示讓新模型變貴變差

換了新模型，prompt 裡還留著「一步一步想」「再檢查一遍」，會發生什麼事？Anthropic 的 Lance Martin 在 [[AI-Engineer-Martin-Your-Old-Prompts-Are-Making-Claude-Worse]] 用約 50 張合成客服工單示範：這些句子讓新模型多花 token，互相矛盾的規則還會拉低正確率。這是約 64 分鐘的工作坊，前 19 分鐘講四個做法，接著談長時 agent 的 harness，後 40 分鐘是問答。他的起點是一張圖（[0:00](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=0s)）：成本在橫軸、品質在縱軸，每個任務有一條 Pareto frontier。多數應用落在曲線內側，修掉小的設定問題就能在同品質下往便宜的方向移動。

## 一、稽核上一代模型留下的提示

[1:31 起](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=91s)，他說 prompt 和程式碼一樣會累積債：

| 舊做法 | 例句 | 在新模型上的後果 |
|---|---|---|
| 叫模型思考 | think step by step、給 scratchpad | 模型自己會決定何時思考 |
| 驗證儀式 | double check your work | 投影片：要求驗證兩次，每張工單成本多 48%，正確率沒升 |
| 加強語 | be maximally thorough | 第一個答案已經夠好時仍多做工作 |
| 互相矛盾的規則 | — | 舊模型會忽略其中一條；新模型 "often get confused"。投影片：植入一組矛盾規則掉 9 個百分點 |

表中「叫模型思考」那一列，現在的後果不只是多花錢：要求模型把推理寫進輸出（`<thinking>` 或 scratchpad 區段、JSON 的 `reasoning` 欄位）可能讓請求以 `reasoning_extraction` 被拒，Opus 5 以後的 Opus、Sonnet 5.5 以後的 Sonnet、Haiku 5.5 與 Fable 5 系列都可能發生。官方的處理方式是改提示，不是換模型重試（[官方文件](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/categories)，未公布觸發率，2026-12-24 查）。

Claude Code 有兩個入口跑同一份 prompt audit（[2:50](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=170s)）：`/checkup prompt-audit` 用在 Claude Code 自己的設定，`/claude-api prompt-audit` 用在呼叫 API 的應用程式碼，會檢查 skill、工具與 prompt。`prompt-audit` 不能省略：`/checkup` 是 `/doctor` 的別名，單打是一般健檢（安裝、設定、擴充與 `CLAUDE.md` 的問題），不會跑這份稽核。稽核先列出建議，使用者同意才改檔；`/doctor prompt-audit` 後面可加路徑縮小範圍（[官方文件](https://code.claude.com/docs/en/memory#audit-your-instruction-files)，未實測）。

工單實驗模擬從 Opus 4.8 遷移到 Opus 5.5，逐一注入反模式再取平均當中間點（[3:49](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=229s)）。下表數字出自投影片圖說，講者口述只講方向：

| 設定 | 每張工單成本 | 正確率 |
|---|---|---|
| Opus 4.8＋舊 prompt | 2.45¢ | 88.1% |
| Opus 5.5＋未稽核的舊 prompt | 2.02¢ | 90.0% |
| Opus 5.5＋稽核後 | 1.83¢ | 92.0% |

閱讀頁的編輯補充：中間那個點值得量，因為一次同時換模型又清 prompt，只會得到一個結果，分不出兩個決定各貢獻多少。

適用到哪一代模型，他在問答講得保守（[49:32](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=2972s)）：5.5 系列確定不需要這些句子；往回推到哪一代 "a little bit squishy"。skill 內有依目標模型調整的但書，遷到 Haiku 是否需要多一點明確指示，他說 "I don't know if that's true"。演講後 Anthropic 的〈[Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/)〉（2026-12-08）寫明：從 Opus 5 開始，模型不經提醒就會檢查自己的工作。

該文也把稽核擴到 harness 程式碼，用 `/claude-api harness-audit` 檢查迴圈上限、subagent 等為舊模型寫的結構。這類結構也會多花錢：在 44 張工單的示範上，每次工具呼叫都加審查模型使成本增約 89%，強制委派給專責 subagent 增約 55%。數字是廠商自己植入反模式量出來的，原文說只供示意。

## 二、把不變的內容排在前面，讓快取命中

agent 每一輪只多一點新內容，其餘都是重複。cache read 的價格約為基礎 token 的十分之一，他提醒各模型不同、要查定價頁（[5:54](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=354s)）。2026-12-24 查到的現況是新模型更低：Opus 與 Sonnet 的 5.5、5.6 版是基礎輸入價的 5%，Fable 5.1、5.2 是 2.5%，其餘仍是 10%（[官方模型總覽](https://platform.claude.com/docs/en/models/overview)）。命中與沒命中的單價因此差到 20 或 40 倍。快取是嚴格的前綴比對：投影片的例子是第 4 個位置的時間從 9:41am 變成 9:42am，可重用的前綴就從 8 個位置縮到 3 個，後面文字完全相同也沒用。

排序由不變到常變（[6:58](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=418s)）：system 指示與工具定義（跨 session 共用）→ `CLAUDE.md` 與 memory（每個專案）→ session state → 逐輪增加的 messages。Claude Console 看得到應用的 cache hit rate；`/claude-api cost-optimize` 會找出哪裡打斷了前綴，也順便檢查 effort 與 prompt。

他和 applied AI 團隊拿這個指令跑幾個內部 benchmark 的預設 harness（[7:41](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=461s)），口述是成本最多降 72%、"no meaningful change in performance"。投影片圖說的範圍是 SWE-bench Verified 降 24.3% 到 tau2-bench retail 降 72.9%；同一張圖說也寫，四個 benchmark 中 LegalBench 的分數變化 95% 信賴區間整段落在零以下。這個範圍不能全算成快取的效果：Anthropic 的[成本文](https://claude.com/blog/reducing-cost-and-improving-performance-with-claude-platform)寫明只有 tau2-bench retail 的約 73% 單靠快取；SWE-bench Verified 早已套用快取，約 24% 是把 effort 調到 medium、限制輸出長度省下的（廠商自測）。快取已經命中的專案，要省錢得靠 effort、輸出長度，或該文另外兩個 benchmark 用到的 Batch API 與裁短文件。

## 三、先確認 eval 還有分數可拿

讓 Claude 自己看失敗、改設定、再跑一次，他稱為 hill climbing。開跑前先檢查 eval 的四個性質（[9:02](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=542s)）：換更強的模型分數通常上升；同一個模型多想一點分數通常上升；最強的模型仍有解得掉的失敗，也就是有 headroom；同設定重跑分數相近。

headroom 要讀實際題目才知道。80 分的 eval 看起來還有 20 分，但剩下的題若本身含糊，沒有模型拿得到，optimizer 只會白燒預算。`build-eval` 流程從問題、想量什麼與原始 trace 出發，由 skill 分析資料、建 eval，再和人一起看案例與評分標準。

## 四、hill climbing：測試題不進 Claude 的編輯迴圈

過擬合的例子（[11:47](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=707s)）：某題需要 OCR，optimizer 就加一個 OCR 工具，但正式使用者從不送這種題。做法是把 eval 切成 train 與 test：Claude 只看 train 的失敗來決定改什麼，runner 每輪兩邊都量。train 升而 test 持平就是過擬合的訊號。投影片的規則是每輪只提一個改動，兩邊分數都升才留。

兩個示範：

- **改 Claude API skill 本身**（[14:57](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=897s)）：題目出自 Anthropic 官方文件，原 skill 只有 66%。他讓 Claude Code 同時讀 skill 文字與文件，逐輪修。口述沒講終點分數；投影片圖說是 24 輪後從 66.1% 升到 87.9%，第 9、13 輪小跌，期間也修了 grader。
- **降成本**（[16:29](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=989s)）：目標改成「品質不低於原本、成本盡量低」，可動的是模型、effort 與 prompt。起點是 Opus 4.8 high 配 baseline prompt；hill climber 先換到 Opus 5 low（"a big bump in performance, a minor reduction in cost"），再試 Sonnet 5 low（表現退一些、成本大降），最後改 prompt 把表現救回。

他的總結（[17:39](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=1059s)）是 "a 90% reduction in cost with notable improvement in performance"。投影片圖說寫的是 train split 正確率從 74.4% 到接近 100%、每張約 1¢，並把第一步寫成換模型與稽核 prompt 同時做。eval 已經飽和時，這個用法仍然成立：把分數當地板，只搜更便宜的設定。

從哪裡開始爬（[26:37](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=1597s)）：先選 prompt 或 skill 這類文字，改動小、和模型行為直接相關。harness 也有人爬成功，但每輪 diff 大，分數變了較難判斷是哪一處造成。文字好改也有代價：Claude 很會把 prompt 調到剛好適合手上的範例，train／test split 擋不住整組題目共有的偏差，人仍要讀 diff。

卡住時（[36:39](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=2199s)）：skill 在多輪沒進步後會把剩下的失敗分群，找共同原因，包含 eval 本身的問題。他自己那次跑到第二階段卡住，skill 找出幾題含糊的題目並改寫。他明說這個過程 "absolutely not guaranteed to converge"。設定時 skill 會要一個預算並追蹤花費（[41:53](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=2513s)）。

## effort 從哪裡起步

他承認 effort 連自己都覺得難懂（[38:45](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=2325s)）：

- **有 eval**：讓 hill climber 從各模型的 low effort 搜起，直到分數低於 baseline。他試過 Haiku 4.5 low，明顯退步，所以圖上沒放。
- **沒有 eval**：從強模型配 low effort 開始，他舉 Opus 5.5 low；不夠再調高。理由是許多人一開始就用 max，token 花得最兇。這是他的個人起點；[官方 effort 文件](https://platform.claude.com/docs/en/build-with-claude/effort)（2026-12-24 查）對 Opus 5.5、Opus 5.6 與 Sonnet 5.6 都建議從預設的 `medium` 起步，Sonnet 5.6 在 `low` 會較少檢查自己的工作。沒有 eval 時照官方起點較穩。
- **原則的措辭**：18 分處他說強模型配低 effort "often cheaper and more performant"；[39:24](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=2364s) 講到 "more effective" 時當場改口成 "more token efficient and therefore cheaper"。答案是否更好要另外量。
- **effort 不是 token 硬上限**（[51:13](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=3073s)）：簡單題在高 effort 下不會亂花；難的 coding 題在 extra high 或 max 會比 medium、low 多花很多 token 做驗證，結果卻差不多。他說手上沒有 eval 能佐證這段。

## 評分器與選題（問答）

- **評分**（[30:04](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=1804s)）：能用確定性檢查就用。開放式答案先寫一份自己照著評得出來的 rubric；0 到 5 或 1 到 10 的量表若中間值沒定義，分數只是雜訊。一個判準用一個二元判斷，要看多個品質就設多個。rubric 本身也要驗：讓 Sonnet、Opus、Fable 用同一份標準評同一批答案，分歧大表示 rubric 留太多解釋空間；再重跑看同一個 grader 的變異。
- **多級量表可以用**（[33:44](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=2024s)），條件是人能依規則分辨相鄰等級、重複評分變異低、跨模型可重現。judge 每輪都跑，他通常希望便宜的小模型就能做。
- **兩兩比較**（[31:55](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=1915s)）：兩個網頁選比較喜歡的一個，比給單一網頁打 0 到 5 分容易，對人和模型都是。
- **別只收某個模型答錯的題**（[32:49](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=1969s)）：他稱為 adversarial sampling。只收 Sonnet 5 答錯的題，換 Opus 5 可能全對，因為模型能力 "jagged"。留題的理由要換模型後仍成立：從第一原理、自己的直覺或正式資料判斷它難或重要。
- **人先定義什麼算失敗**（[24:25](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=1465s)、[41:53](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=2513s)）：Hamel 給 `build-eval` 的回饋是先帶人看原始資料。Martin 同意，演講當時 skill 仍直接分析並建 eval，他說有一個 PR 要加中間的檢視步驟。2026-12-24 的[公開版](https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/build-eval.md)有兩個必停的確認點：全部輸入要給人看過並同意，評分方式要讓人讀過幾個案例的完整對話才核准。流程裡沒看到「選題前先讀原始 trace」這一步，要自己做。
- **飽和後補題**（[1:01:00](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=3660s)）：線上 evaluator 給正式 trace 打分，低分的成為離線 eval 候選，修好後轉成回歸測試。

## 長時 agent：session log 要活得比 sandbox 久

[18:53 起](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=1133s)，他引 METR 的圖：Claude Opus 3 約能做人類 4 分鐘的工作，2025 年到一兩小時，現在往一兩天走，他說這可能已超出 METR 量得到的範圍。任務拉長後 harness 的要求跟著變：

- **brain 與 hands 分開**：Claude Managed Agents 把 harness（brain）與 sandbox（hands）拆開，session log 是獨立於兩者的 append-only 物件。sandbox 半夜死掉可以再開一個，harness 死掉由 orchestrator 重啟，歷史都還在。
- **secret 放 vault**：Claude 能引用 API key，但看不到值。
- **compaction 後仍查得到原始紀錄**（[57:23](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=3443s)）：摘要時還不知道之後會需要哪個細節；log 獨立存在，harness 就能用工具回頭查。他把這個想法連到 recursive language models。
- **長任務的 hill climbing**（[55:41](https://www.youtube.com/watch?v=ys6YQ2yfBpM&t=3341s)）：每一輪都要等任務跑完才有訊號，回饋時間與基礎設施失敗都要算進實驗設計。

## 強度與限制

- **利益關係**：講者是 Anthropic 員工，介紹的 prompt audit、`build-eval`、hill climb 與 Managed Agents 都是自家產品或 Claude Code 內建 skill。
- **工單實驗**：講者自建的合成資料，約 50 張；反模式是刻意注入後取平均，沒有真實流量。成本與正確率的精確數字只在投影片圖說。
- **90% 與其他出處不一致**：口述與閱讀頁都寫成本降 90%。[[Claude-5-世代的指示精簡原則]] 先前回查他的部落格時記的是約五分之一成本；同日重讀[部落格](https://claude.dev/blog/automating-eval-design-and-hillclimbing)：全文沒有把 90% 用在成本上，成本只寫每張工單 4.6¢（Opus 4.8、預設 effort、原 prompt）降到約 1¢（Sonnet 5 low、改良 prompt），以及 held-out 工單上「about one fifth of the cost」；文中接近 90% 的數字都是正確率，例如 held-out 的 90.5%。部落格寫的第一步是換到 Opus 5.5 low，與演講說的 Opus 5 low 不同。4.6¢ 到 1¢ 換算約降 78%（本頁自行計算），所以演講的 90% 查無文字依據，成本數字以部落格的每張金額為準。**勿引用 90%。**
- **72% 是上限**：口述說來自幾個原本沒用好快取的內部 harness，但四個 benchmark 省錢的原因不同，不全是快取（見第二節）。口述說表現沒有實質變化，圖說則記 LegalBench 的信賴區間整段在零以下，兩者有出入。
- **66.1% 到 87.9%**：期間同時改了 skill、題目與 grader，分數上升不全來自 skill 變好。
- **勿引用**：「舊提示從 Opus 4.5 開始失效」（他說是粗略測試、分界不精確）；「生成式 UI 的兩兩比較用 Elo 彙整」（他說 "something like an ELO score"，不確定）；「Haiku 需要較多加強語」（他說不知道是否為真）；「hill climb skill 可搬到 DSPy」（他沒用過 DSPy）。
- **沒有給的東西**：最小資料集大小、train／test 比例、成本、品質、速度三個目標如何加權。前兩項在公開的 skill 有部分答案（官方經驗法則，2026-12-24 查）：[第一個 eval](https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/build-eval.md) 用 15 到 100 個輸入，要 hill climb 就用 50 個以上或增加重複次數，25 題各跑 2 次的誤差約 ±14 個百分點；[切分](https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/evals/eval-hillclimb.md)要隨機並依標籤分層，不可按基線分數挑題，題數太少就不切、結果只當方向參考。

先前只靠機器字幕與部落格查證這場的紀錄在 [[Claude-5-世代的指示精簡原則]]，本頁補上官方閱讀頁與投影片數字。兩兩比較的說法要對照 [[LLM-as-judge-知識庫頁面評分]]：該頁整理的直接比較沒有一方全面較好：兩兩比較較少打平、較能選中好的那份（[arXiv 2603.12520](https://arxiv.org/abs/2603.12520)，單一作者 preprint），但較容易被干擾特徵帶偏（偏好翻轉約 35%，絕對評分 9%，[arXiv 2504.14716](https://arxiv.org/abs/2504.14716)）。Martin 這裡給的是經驗、沒附數據。Managed Agents 的 session、harness、sandbox 三層在 [[Agent-Harness-Engineering-框架綜述]] 有依官方工程文整理的版本。跨場對照見 [[AI-Engineer-演講精華-模型變強後的-harness-與提示]]。
