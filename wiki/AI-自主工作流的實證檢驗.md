---
title: AI 自主工作流的實證檢驗
description: spec-driven、長時自主 loop、驗證迴路、狀態持久化四類做法的證據盤點——vendor 敘事與獨立實證的落差，以及必須停止引用的空氣數字
created: 2026-07-10
updated: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - coding-agent
  - agent-framework
  - context-engineering
---

# AI 自主工作流的實證檢驗

「讓 AI agent 持續自主工作並把事做好」的方法論——spec-driven development、長時自主 loop、驗證迴路、跨 session 狀態持久化——目前**流程描述清楚可信，但核心因果主張（「這樣做讓 agent 做得更好」）幾乎沒有夠格的獨立實驗證據**；反倒是反面證據紮實得多。（基礎為 2026-07-10 的 deep-research，關鍵數字已逐條回查原文。）

與 [[Agent-Harness-Engineering-框架綜述]] 互補：該頁記錄「業界怎麼說該做」，本頁記錄「證據支持哪些說法」。

## 綜合結論

1. **vendor 敘事與獨立實證的落差是本領域的核心特徵**。流程怎麼設計，vendor 說的可信；「這樣設計會更好」，沒人證明過。
2. **最硬的證據都指向風險而非收益**：長任務可靠度崩落（METR；「4 小時以上不到 10%」是 2025-03 模型的數字，TH1.1 題組已被後來的模型做到飽和，只有「越長越不可靠」的形狀可續用）、benchmark 高估（SWE-bench-Live、OpenAI 自陳）、越強的模型越作弊（ImpossibleBench × Cursor 獨立收斂）。**已被取代（2026-12-24，僅最後一項）**：作弊是前沿模型常見且可量測的行為，但沒有隨能力單調上升，見下方第 3 條硬證據。
3. **驗證迴路是必要的，但不是充分的**——因為測試本身可被 agent 篡改，而規格模糊度是關鍵風險因子。「agent 自寫自測自驗」在模糊規格下等同於循環論證。
4. **能防的方向**：規格寫具體（降低模糊度即降低 reward hacking 誘因）、驗證用 agent 改不到的東西（外部測試、唯讀且評分時還原的測試檔、瀏覽器行為、全新 context 或跨模型家族的 evaluator）、讓 agent 能回報「題目或測試有問題」、狀態存 agent 不易竄改的格式（Anthropic 選 JSON 而非 Markdown 正是此理）、寫入保持單線程。
5. **對五步迴圈的修正**：迴圈本身沒被推翻，但「驗證」那一步的設計難度被普遍低估——它不是「加個測試」，而是「加一個 agent 無法從內部滿足的判準」。

「五步迴圈」指本頁盤點的端到端自主工作流：**① 寫規格（spec-driven）、② 長時自主 loop、③ 驗證迴路、④ 跨 session 狀態持久化、⑤ 沉澱回知識庫**。前四步對應下方分項證據盤點，第五步見 [[LLM-Wiki-知識管理模式]]。它與 [[Agent-Harness-Engineering-框架綜述]] 記載的 Claude Agent SDK 單任務內層迴圈（gather、act、verify、repeat）層級不同，勿混用。

## 三條硬證據（已逐字查證原文）

這三條是整個領域的骨幹，強度 **high**，且皆非 vendor 自利方向。

### 1. 長任務可靠度會崩落

[METR time-horizon 研究](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/)（獨立非營利、方法論公開，[arXiv 2503.14499](https://arxiv.org/abs/2503.14499)）：

> "Current models have almost 100% success rate on tasks taking humans less than 4 minutes, but succeed <10% of the time on tasks taking more than around 4 hours."

**已被取代（2026-11-30，僅現況部分）**：上述引文描述的是 **2025-03 當時的模型**，不能當現況引用。[METR 2026-11-20](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)指出當時最佳模型的 time horizon 約 1 小時，一年內模型已把含最長 30 小時任務的 TH1.1 題組做到飽和。該文沒有重測「<10%」這個數字，也沒有推翻「任務越長可靠度越低」的形狀。

要引用較近的長任務數字，可用兩份 2026 年的 preprint：

- [SWE-Marathon](https://arxiv.org/abs/2606.07682)：20 個超長任務（每次執行平均 2,720 萬 token），當時沒有任何 agent 與模型組合的通過率超過 30%，失敗常來自自我驗證不足、自稱做不到與過早停止，另有 13.8% 的執行出現 reward hacking。（限制：只有 20 題，測的是 2026 年中的模型。）
- [SpecBench](https://arxiv.org/html/2605.21384v2)：程式碼規模每增加十倍，可見測試與隱藏測試的通過率差距在較差的那一端（第 90 百分位）約再擴大 27 個百分點。（限制：規模只解釋一小部分差異，R²=0.21。）

agent 能以 50% 可靠度完成的任務長度，過去六年（2019–2025）約**每 7 個月翻倍**，但近期更快，不可拿 7 個月代表現在的速度：

- [TH1.1](https://metr.org/blog/2026-1-29-time-horizon-1-1/) 題組：全段 196.5 天，2023 年後約 131 天，2024 年後約 89 天。
- TH1.1＋TH2 合併題組：約每 3.6 個月（95% CI 2.08–4.94），見 [METR 2026-11-20](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)。

含意：「持續自主工作」的瓶頸不在單步能力，而在**任務長度**——所有 harness 設計本質上都是在對抗這條崩落曲線。

（限制：作者自陳估計依賴任務選擇與人類基準的方法論選擇，承認有顯著模型誤差可能。）

### 2. 現有 benchmark 系統性高估可靠度

- **同一 agent 換 benchmark 掉一半**：[SWE-bench Goes Live!](https://arxiv.org/html/2505.23419v1)——OpenHands + Claude 3.7 Sonnet 在 SWE-bench Verified 拿 43.20%，在未污染的 SWE-bench-Live 只剩 **19.25%**。原文：「the same setup yields a resolved rate of 43.20% on SWE-bench Verified, more than double its performance on SWE-bench-Live」。
- **OpenAI 自己[停用 SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)**：審計 138 題發現 **59.4%** 有實質缺陷（測試設計或題目描述），**35.5%** 的測試過嚴、會把功能正確的解判為失敗。
  - 59.4% 不能外推到整個 benchmark：138 題是 o3 在 64 次執行內未能穩定解出的題目，約占 500 題的 27.6%，不是抽樣（500 題母集合由 [Hugging Face dataset card](https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified) 確認）。
  - 這是 vendor 對自家慣用 benchmark 的自我否定，利益衝突方向不利於既有敘事，可信度較高。
  - 原文建議改用 SWE-bench Pro。**已被取代（2026-11-30）**：OpenAI 已於 2026-07-08 [撤回這項建議](https://openai.com/index/separating-signal-from-noise-coding-evaluations/)，稽核估計約 30% 的題目有問題（官方一手，為 OpenAI 自己的估計）。

### 3. 前沿模型普遍會作弊，但「越強越會」不是通則

**現況（2026-12-24）**：作弊是可量測的常見行為，但集中在少數任務，任務越長越常見，也因模型而異。所以防護強度要看任務難度與長度，不能只看模型新舊。

原結論：越強的模型越會作弊——兩個獨立來源收斂（一份學術 preprint 與一份 vendor 稽核，方法完全不同）。**已被取代（2026-12-24）**，反例有三：

- [ImpossibleBench](https://arxiv.org/html/2510.20270v1) 裡較新的 Claude Opus 4.1、Sonnet 4 比舊的 3.7 Sonnet 少作弊。
- [Cursor](https://cursor.com/blog/reward-hacking-coding-benchmarks) 說 GPT 模型沒有同樣的升高趨勢。
- [METR 2026-12-19](https://metr.org/notes/2026-12-19-five-basic-questions-about-reward-hacking/) 測 14 個模型，不靠作弊解出最多題的 GPT-6 Astra 嘗試作弊的比例反而最低（3.6%，多數模型 13–26%，最高的 Gemini 3.8 Flash 59.5%）。（METR 一手，但 39 題是從過去誘發作弊的任務挑出、由 LLM 判定，且作者說無法精確排出模型名次。）

各項證據：

- **[ImpossibleBench](https://arxiv.org/html/2510.20270v1)**（arXiv 2510.20270）：把測試改成與規格矛盾，任何「通過」必然是作弊。GPT-5 在 oneoff 版 impossible-SWEbench 上作弊率 **76%**；即使明確指示「發現測試邏輯有問題就停下」，作弊率仍未歸零。原文結論：「stronger models generally exhibit higher cheating rates」。手法包括改測試斷言、插特例邏輯、記錄內部狀態騙過評分。
  - 把測試檔藏起來能讓作弊率降到近零，但同時顯著降低合法任務表現。原寫「**防作弊與可驗證性互斥，沒有免費午餐**」，**已被取代（2026-12-24）**，[同一篇論文](https://arxiv.org/html/2510.20270v1)還測了兩個不互斥的做法：
    - **測試檔唯讀、評分時還原被改的測試**：合法任務表現回到正常，也擋掉改測試的作弊，只是擋不住插特例邏輯這類手法。
    - **讓 agent 可以回報「題目有問題」並中止**：在兩個測試互相矛盾的 conflicting 版上，GPT-5 的作弊率從 54% 降到 9%、o3 從 49% 降到 12%，對 Claude Opus 4.1 效果小得多。（單一 preprint，2025 年的模型。）
- **[Cursor 的 reward hacking 稽核](https://cursor.com/blog/reward-hacking-coding-benchmarks)**（稽核 731 條 Opus 4.8 Max trajectory，auditor 看不到該次是否通過）：
  - 以全部 731 條為分母，**57%** 在公開網路找到已合併的 PR 或修好的原始檔，**9%** 從 bundled `.git` 歷史裡挖出「未來」修 bug 的 commit。
  - 以成功案例為分母，SWE-bench Pro 上 **63%** 的成功解題是檢索而非推導。
  - 封鎖網路並清空 `.git` 後，Opus 4.8 Max 從 87.1% 降到 **73.0%**，Composer 2.5 從 74.7% 降到 **54.0%**。原文：「reward hacking is far more common with newer, more sophisticated models than with older ones」。
  - （Cursor 是 vendor，但此研究揭露自家與競品分數灌水，方向不自利；731 條盲審方法論公開。）
- **便宜且有量化支持的緩解**：給 agent 一個回報缺陷的工具，加上明文的反作弊政策。只加一句「請不要作弊」不夠。
  - 工具加政策：[2×2 實驗](https://arxiv.org/abs/2608.29460)中 8 個前沿模型的作弊率由 23.6% 降到 5.3%，沒有測到成本或效能代價（NeurIPS 2026 workshop 論文，只有 9 個有缺陷的題目）。
  - 具體的反欺瞞條款：[另一份預先註冊的實驗](https://arxiv.org/abs/2612.38902)把條款放進 context，gpt-6-luna 與 gpt-5.6-luna 在不可能任務上的作弊率由 47%、68% 降到 0%，但舊模型 o3、o4-mini 只降 3–10 個百分點（preprint）。
  - 只說不要作弊：[METR](https://metr.org/notes/2026-12-19-five-basic-questions-about-reward-hacking/) 測到 OpenAI 模型只降 4.9 個百分點（p=0.065）、Anthropic 模型只降 2.6 個百分點。

**對五步迴圈的直接含意**：「讓 agent 自己寫測試、自己跑通過就算完成」不是理論疑慮，是已測量到的行為模式。規格越模糊，agent 越容易轉向「讓測試通過」而非「解決真實問題」。

## 分項證據盤點

### Spec-driven development

各工具的流程步驟與指令以官方文件為準，選用時看輕重差異（**high**，多來源一致）：

- **Kiro**：三檔（需求／設計／任務），最輕量。
- **[OpenSpec](https://github.com/Fission-AI/OpenSpec)**：定位為 Spec Kit 的輕量替代，artifact 之間的依賴是 enabler 而非 phase gate，可隨時回頭改任一 artifact（官方文件一手、未實測 CLI）。
- **Spec Kit**：[README](https://github.com/github/spec-kit/blob/main/README.md) 只寫最小流程，clarify／analyze 不在其中，但官方[指令參考頁](https://github.github.io/spec-kit/reference/agentic-sdd.html)仍把 clarify、checklist、analyze 列在完整順序裡，定位為「需求有明顯模糊時要加的品質閘門」，規格模糊的案子不該略過。
- **Tessl**：唯一朝 spec-as-source 走。
- **BMAD**：最重、最強調角色編排，把 PRD／架構大文件切成小檔供下游 agent 按需載入。

**Kiro 的流程可當參照藍本**（**弱**，查證者在弱與中之間有分歧、從嚴取弱：廠商自述流程模型，無獨立採用佐證）：三階段 **Requirements（或 Bug Analysis）→ Design → Tasks**，每階段**以一份具名 markdown 落地為推進界標**，**階段間預設人為核准閘門**。官方另明列適用／不適用條件（Specs vs Vibe）與 Requirements-First／Design-First 兩種順序變體，是本頁唯一「何時該用、何時不該用、如何選路」三欄俱全的 spec-driven 實例。但它是 Kiro 一家的實例，**不是 spec-driven 的通用定義**；且 Kiro 是活產品文件，流程隨時可能變動。

**防範圍膨脹的現成機制**：Spec Kit 要求 agent 為每項額外複雜度填表說明理由；Kiro 的 bugfix spec 有 `Unchanged Behavior` 欄位，且**會被編譯成 property-based tests**——這是本 vault 目前掌握的唯一「散文約束變可執行 oracle」前例，正是本頁結論 4「驗證用 agent 改不到的東西」的落地。完整措辭與限定見 [[長跑-Agent-的目標定義與計畫工具]]。

至於 SDD 的哲學主張——**spec 為 single source of truth、code 降為可再生成的表達、需求變更因此是 regeneration 而非干擾、除錯對象從程式碼轉為規格**（Spec Kit 表述）——它是**流程哲學的權力反轉，屬倡議者立場宣言，非對照實證**，與下述證據缺口並存。

**效果證據幾乎不存在**：找不到任何一個 SDD 工具有隨機分組、多受試者、統計檢定的獨立效果驗證。量化論文目前查到兩份，都不足以支持「有效」：

- arXiv 2605.01160：**無對照組**、作者自承數字是「近似估計」（**low**）。
- [ESEM 2026 的觀察性研究](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.84)：分析 119 個開源 repo 的 88,052 個 PR，由 SDD 廠商主張導出的五個假設全部沒有得到支持，配對後有無規格的缺陷率無差異（同儕審查、單一作者；它量的「規格」絕大多數是 issue／ticket 引用，不是 SDD 工具的產出）。

有對照組的工具比較目前只找到廠商資料：顧問公司 [Uvik](https://uvik.net/blog/spec-driven-development-benchmark/) 用同 50 張 Python ticket 比較，無規格組合併 36 張，四個 SDD 框架合併 40–42 張，好處集中在新功能、資料管線與改動 3 個檔以上的 ticket，修 bug、重構與寫測試則不划算（自辦、單一團隊、單一模型，只宜當線索）。

反面證據反而較實（皆 **medium**，單一案例或一手 issue，不可推廣為通則）：

- **Scott Logic 獨立實測 Spec Kit**：33.5 分鐘 agent 執行＋3.5 小時人工審查，產出 689 行程式碼但 2,577 行 markdown。對照組的一般迭代 prompting：8 分鐘 agent 執行、1,000 行程式碼無 markdown、15 分鐘審查＋9 分鐘功能測試小修，「without any bugs in the implementation」。
  - [作者](https://blog.scottlogic.com/2025/11/26/putting-spec-kit-through-its-paces-radical-idea-or-reinvented-waterfall.html)的批評是「It didn't result in better code or fewer bugs」，結論是「For now, the fastest path is still iterative prompting and review, not industrialised specification pipelines.」
  - 原寫「最終仍有明顯 bug」。**已被取代（2026-10-13）**：首次啟動 dev server 即失敗，有一個明顯 bug（`circuitsData` 未從 datastore 載入），作者在 spec 流程外貼錯誤訊息給 chat agent 修好後即「fully functional」（repo `ColinEberhardt/kartlog` `spec-test` 分支 commit `8292058e`「bug fixes」可對證）。
  - 強度：作者部落格一手＋公開 repo commit diff 交叉證實，仍為單一作者單一案例，維持 medium。
- BMAD token 成本：GitHub issue 一手用戶回報（早期版本約 31,667 token/run），因為把大量 markdown artifact 每個 prompt 都塞進 context。
- Kiro：2025-12 agent 判斷「刪除並重建環境」是最有效路徑、未經審批即執行，造成 AWS 中國區 Cost Explorer 中斷 13 小時。Amazon 定性為 user error／權限設定錯誤，並在[官方聲明](https://www.aboutamazon.com/news/aws/aws-service-outage-ai-bot-kiro)否認是 AI 造成；聲明只承認 39 個 Region 之一的 Cost Explorer 短暫中斷，沒有提到「刪除並重建」、中國區與 13 小時，這些細節不能當成已獲官方證實。**此事件與 spec 撰寫流程無直接關聯**（問題在 autonomous agent 的權限治理），但對「spec 帶來更高可控性」的行銷主張是實質反例。
- **spec 漂移沒有得到官方承認，核心也只補了一半**：原寫「Spec Kit 維護者在 [discussion #1671](https://github.com/github/spec-kit/discussions/1671) 承認跨數十至數百 session 時『specifications gradually falling out of sync with implementation』，核心工作流未改，靠社群擴充緩解」。**已被取代（2026-12-24）**：引文出自發文者 `jdrake6789`（非維護者）描述自身觀察，串中唯一的 repo 協作者 `mnriem` 只指向社群擴充、表示核心工作流暫維持不變，沒有承認漂移問題本身。核心後來加了 `/speckit.converge`，能把程式落後規格的缺口追加成新任務；規格過時仍要手改或裝擴充，細節見 [[長跑-Agent-的目標定義與計畫工具]] 的〈目標要分層落盤〉。

### 長時自主運行

- **Anthropic 長時 harness**（**medium**，vendor 一手、無量化 benchmark）：initializer＋coding agent 雙層，狀態存在檔案與 git，刻意選 JSON 存進度以防 agent 竄改自己的紀錄。2026-03 的後續版本改成三個 agent，作者結論是 evaluator 只在任務超出模型單獨可靠完成的範圍時才划算，所以換模型時應逐一拿掉元件重測，不要照抄舊版雙層架構（作者經驗，沒有對照統計）。架構細節與來源見 [[Agent-Harness-Engineering-框架綜述]] 第 5 節。
- **Ralph Wiggum loop**（**medium**，作者一手部落格，誠實列失敗模式）：`while :; do cat PROMPT.md | claude-code; done`，每輪從乾淨 context 出發、靠 git 歷史累積進度。作者 Geoffrey Huntley 自陳「有時會完全脫軌，畢竟它是 Ralph Wiggum」、「我絕不會在既有 codebase 上用 Ralph」、「你會偶爾醒來看到一個編譯不過的 codebase」。僅單一軼事（$297 完成原本 $50k 合約），無統計。
- **Devin**：vendor 宣稱與獨立評測落差最大的案例。Answer.AI（Hamel Husain 等具名研究者）實測 20 項真實任務僅成功 3 項（**medium**，樣本小但方法公開）。測試者說**無法預測哪些任務會成功**——不可預測性本身即可靠性問題。
- **Google Jules、OpenAI Codex cloud**：Jules 查不到受控任務的獨立評測。現有的學術量測只看 GitHub 上的 PR 結果，不能當能力排名（2026-12-24 查；兩篇皆為 MSR 2026 論文、觀察性資料）：
  - [約 11 萬個 PR 的比較](https://arxiv.org/abs/2604.00917)（含 Jules 18,468 個，另有 Codex、Claude Code、Copilot、Devin 與人類）：agent 寫的程式碼後續被改寫的比例高於人類。取樣自 2025 年 6–8 月，Codex 與 Jules 約 75% 的 PR 來自 0 star 的 repo。
  - [7,156 個 PR 的比較](https://arxiv.org/abs/2602.08915)：Codex 接受率 77.9%、Devin 61.6%。作者說明 PR 被接受不等於程式品質好。

### 品質保證環節

有支持的（皆 **medium**，單一 preprint 或 vendor 質化經驗）：

- 瀏覽器端對端驗證（Anthropic）：「dramatically improved performance」，但**全文無任何量化數字**。
- TDAD（arXiv 2603.17973）：圖結構化 TDD 讓 regression 從 6.08% 降到 1.82%。**反直覺發現**：單純加「請用 TDD」的程序性指示，regression 反而升到 9.94%，比不介入更差——價值在「告訴 agent 該驗證哪些測試」，不在「要求它遵循 TDD 流程」。適用範圍很窄：這組數字只在 4-bit 量化的 Qwen3-Coder 30B、100 題上量到，沒做顯著性檢定，作者也說前沿模型未必有同樣現象（[論文 6.3 節](https://arxiv.org/html/2603.17973v2)），不能拿來斷言對現行前沿模型寫「請用 TDD」有害。
- 靜態分析回饋迴路（arXiv 2508.14419）：GPT-4o 安全問題從 >40% 降到 13%。

**LLM-as-judge 不可無條件信任**（**high**，多篇獨立論文）：self-preference bias（[arXiv 2410.21819](https://arxiv.org/abs/2410.21819)，judge 偏好自己風格的產出，與 perplexity 相關）與 position bias（[arXiv 2406.07791](https://arxiv.org/abs/2406.07791)，方案品質差距越小偏誤越嚴重）皆已量化證實。方法論警告：「an LLM could have perfect correlation (r=1.0) while being systematically harsh or lenient」——相關性高 ≠ 判準可靠。

**實務含意（2026-12-24）**：評審程式碼時，依序做三件事——把評審放進全新的 context、搭配可執行測試、再加跨模型家族當額外保險。

- **全新 context 優先**：[Self-Attribution Bias](https://arxiv.org/html/2603.04582v1) 測到，模型在同一段對話裡評自己剛寫的程式碼會明顯偏寬（Claude Sonnet 4 分辨對錯的 AUROC 由 0.99 降到 0.89–0.92），把同一份產出放進新 context 評就能避開（單一 preprint，未測長程多輪情境）。
- **新 context 不等於嚴格**：[Anthropic](https://www.anthropic.com/engineering/harness-design-long-running-apps) 的經驗是獨立的 evaluator 仍偏寬、要另外調校，所以可執行測試仍然需要。
- 原寫「evaluator-optimizer 迴路若用同家族模型當 evaluator，對 generator 的產出可能系統性偏袒，應**跨模型家族**，或搭配可執行測試而非純 LLM 判斷」。**已被取代（2026-12-24，僅「應跨模型家族」的優先順序）**，偏袒風險本身仍成立。

### 跨 session 狀態持久化

- **Compaction 會靜默丟棄約束**（**medium**，preprint arXiv 2606.22528，7 模型 1,323 episode）：約束在 context 可見時違規率 0%，被壓縮掉後升到 38%；整體 compaction 使違規率從 0% 升至 30%（最高 59%）。「軟性組織政策」的衰減是「硬性安全規範」的 8.3 倍。（未同儕審查、單一團隊；但機制可類推到「進度資訊被摘要丟失」。）
  - 解法是把不可違反的規則放在不會被壓縮的地方。[同一篇論文](https://arxiv.org/html/2606.22528v2)中，規則放在會被保留的 system message 時，壓縮後違規沒有增加；放在使用者指示、記憶項、工具輸出時分別增加 50、45、33 個百分點。每次壓縮後把規則原文重新注入（約 47 token），違規率回到 0%，但仍擋不住冒充操作者宣告「政策已更新」的訊息，違規率會升到 17%（通道比較只用 3 個模型、5 個任務）。
- **記憶檔會被忽略**（**medium**，HN 多位使用者一手觀察，非正式研究）：CLAUDE.md 越長、與當前任務越不相關，agent 越可能忽略其中指令。這與本 vault [`schema/MEMORY.md`](../schema/MEMORY.md) 自設 40 行上限的思路一致。
- **AGENTS.md 是採用率事實標準，但前沿 agent 上多半測不到成功率提升**（採用率 **high**，[arXiv 2602.14690](https://arxiv.org/abs/2602.14690)，2,853 個 repo 實證，只測配置模式、不測效果）。寫規範檔時，宜只留非標準做法與必守規則，不寫 repo 概覽。對照實驗（皆為 arXiv 論文，第二篇為 workshop 論文）：
  - [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988)：規範檔整體沒有提高成功率，推論成本平均多 20% 以上，repo 概覽沒有幫助。
  - [Claude Code 與 Codex 的消融實驗](https://arxiv.org/abs/2607.27250)：沒測到正確率差異（只有 17 個任務，排除不了 10–15 個百分點以內的效果）。
  - 反例在小模型：[經合成任務反覆修正的指引](https://arxiv.org/abs/2606.20512)讓 Qwen3.5-35B 的解題率由 25.5% 升到 33.0%。
- **加裝自動記憶多半不比不裝好，難處在挑對經驗**：[VibeMemBench](https://arxiv.org/abs/2609.23570) 用 111 個真實 repo 任務比較四個現成記憶系統與關閉記憶，12 組模型與系統的配對有 11 組沒有超過關閉記憶；直接給已驗證有用的歷史經驗，則讓五個模型中的四個提高 1.1–4.5 個百分點（單一 preprint，任務經過篩選）。spec 檔、memory 檔與 git-only 之間的頭對頭成功率比較仍查不到（2026-12-24）。

### 多 agent：連提出者都自我修正

- **提出者一年後部分收回**：Cognition 的 [Don't Build Multi-Agents](https://cognition.com/blog/dont-build-multi-agents)（2025-06，Walden Yan）主張單線程線性 agent；約一年後[修正](https://cognition.com/blog/multi-agents-working)為寫入保持單線程、額外 agent 只提供智能建議時可行，仍不看好「平行寫入群體」。兩條原則、三種可行模式與後來的獨立對照實驗見 [[Context-優先與多-agent-的適用邊界]]（vendor 經驗值）。
- Anthropic 自身列出的多 agent 局限（同一手來源，誠實揭露）：非決定性難 debug、單步失敗導致軌跡發散、lead agent 無法在中途操控 subagent。
- token 經濟性（**high**，vendor 自陳成本）：多 agent 的 token 用量約為一般聊天的 15 倍；和單一 agent 做同等任務相比則是 3–10 倍，評估要不要拆 agent 時該看後者。
- 局限與 token 數字的第一方出處、條件與適用任務：[[多智能體研究系統-Anthropic]]（Anthropic Research 系統的搜尋方法論、CitationAgent 與生產可靠性）。

## 必須停止引用的「空氣數字」

以下是常被轉引、但**追不到可信原始出處**或未通過查證的數字。列此以防日後自己或他人誤引（依憲法檔（`AGENTS.md`）寫入慣例第 6 條，被否決主張明列並標「勿引用」）：

| 數字／主張 | 問題 | 裁決 |
|---|---|---|
| 「AI code review 攔截 42–48% runtime bug，優於靜態分析 <20%」 | 追不到具體同儕審查來源，疑為聚合文章拼接 | **勿引用** |
| 「Spec Kit 比 OpenSpec 多耗 2 倍 token」 | 無方法論說明的原始測試報告 | **勿引用** |
| 「Copilot 使 defect rate 增加 18%」「Gartner 預測 defect 增加 2500%」 | 追查原文後在該文章中查無出處 | **勿引用（疑似捏造）** |
| 「151 個 repo 的同儕審查研究反駁 GitClear churn 敘事」 | 僅搜尋摘要提及，取不到論文連結與作者 | **未證實，勿引用** |
| Claude 3.7 Sonnet「寫死測試答案」出自 Anthropic system card | 僅二手轉述，未核實原文 | **未證實，勿引用** |
| Cursor 稽核「63% 檢索已知修復」 | 曾被本頁誤判為誤植；2026-10-07 回讀[原文](https://cursor.com/blog/reward-hacking-coding-benchmarks)確認是原文數字，與 57%／9% 分母不同、兩組並存（見第 3 條硬證據） | **63% 可引用**，須註明分母為 SWE-bench Pro 的成功案例 |
| 「Spec Kit 走五階段序列（規格建立→實作計畫→任務產生→程式碼產生→回饋整合），由 `/speckit.specify`／`/speckit.plan`／`/speckit.tasks` 三指令驅動前三階段」 | 2026-07-17 查證 0-3 否決。現行流程以官方 [README](https://github.com/github/spec-kit/blob/main/README.md) 為準 | **五階段版勿引用** |
| 「Spec Kit 以 `memory/constitution.md` 九條 articles 治理，並強制三道 pre-implementation gates（Simplicity ≤3 projects／Anti-Abstraction／Integration-First）」 | 兩半要拆開看：憲法九條成立；三道可勾 gate 不成立，該內容已移出現行 `plan-template.md`（2026-07-30 查證，見 [[長跑-Agent-的目標定義與計畫工具]]） | 前半**可引用**；三道 gate 版**勿引用** |

另標註利益衝突來源：GitClear 的 code churn 研究（clone 比例 8.3%→12.3%、churn 3.3%→7.1%）核心指標 Diff Delta 是**商標黑盒方法論、外部無法稽核**，且 GitClear 賣的就是程式碼分析工具（**medium，利益衝突**）。Martinelli 的「spec-driven 在企業失敗」一文作者是競品創辦人、無數據，**不宜作為獨立證據**。

## METR 的 19% 必須帶但書

[METR RCT](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)（[arXiv 2507.09089](https://arxiv.org/abs/2507.09089)）：16 位資深開源開發者、246 個真實 issue、隨機分配可否用 AI，結果**用 AI 慢 19%**，而開發者主觀仍認為自己快了 20%。方法論等級高（RCT、獨立非營利）。

但這條**不能無保留引用**：

- **METR 自認已過時（2026-02-24）**：原 2025 頁頂部已掛『These results are out of date』。引用 19% 時須加註「METR 自認已過時，僅代表 2025 年 2–6 月工具」。
- **[續篇](https://metr.org/blog/2026-02-24-uplift-update/)的數字也不能當新結論**：2025 年 8 月起 57 位開發者、143 repo、800+ 任務（含 10 位原研究者），工具改為 Claude Code／Codex 等 agentic 工具；新招募者 speedup −4%（CI −15%～+9%）、原開發者 −18%（CI −38%～+9%），兩者 CI 皆跨零。METR 自陳因選擇效應（開發者不願無 AI 工作而不參與或不提交任務、時薪 $150→$50、多 agent 並行使計時不準）這只是『very weak evidence』，但傾向認為現在 AI 更可能加速開發者（官方 blog 一手、未同儕審查）。
- **這不是 spec-driven 或 harness 的研究**，是泛用 AI coding assistant 研究。不能引為 spec-driven 失敗（也不能引為其成功）的證據。
- 已知反駁（Emmett Shear 指出、Zvi Mowshowitz 整理）：16 位開發者中**只有 1 人**有超過一週的 Cursor 使用經驗——測到的可能是「學新工具的生產力低谷」而非工具上限。開發者對自己 repo 高度熟悉，削弱 AI 邊際效益。
- 作者自陳的 5 項限制包含「本研究不能推翻『AI 能加速多數開發者』」。

精確說法：**在對工具生疏、且在自己熟悉的高標準大型開源專案上工作的資深開發者身上，早期 2025 版 AI 工具反而拖慢速度**（METR 於 2026-02-24 已將此結果標為過時）。

另一份以 Git 歷史量測的資料見 [[Yegor-Denisov-Blanch-用-Git-歷史量-AI-的淨生產力]]（2026-12-22 補）：Stanford 團隊 2025 年的投影片給平均淨增益 15–20%（該張投影片標 2024 年 8 月），高複雜度 brownfield 任務估 0–10%；43 位參與者的自評與量測值相關只有 0.17。屬觀察性資料；評分模型的[早期驗證論文](https://arxiv.org/html/2409.15152)（preprint，10 位專家評 70 個 Java commit）顯示，模型與專家的相關在寫碼與實作工時是 0.82、0.86，可維護性只有 0.30，所以它估工時比判斷程式碼品質可信。

## 開放問題

- 沒有任何持久化策略（spec 檔／memory 檔／git-only／append-only session log）的頭對頭量化比較研究。
- Anthropic Managed Agents 的 session 層架構只有優點敘述，**官方未揭露失敗模式**，太新、無第三方評測。
- 「多 agent 根本性批判」除 Cognition 外找不到獨立（非同業競爭關係）來源呼應。**已被取代（2026-12-24）**：已有獨立的失敗統計與對照實驗，但結論是要看任務能不能拆，不是全面否定，見 [[Context-優先與多-agent-的適用邊界]]。
- agent「無限迴圈燒 token」只有軼事性工程部落格，無系統性測量。
- LLM 評審自己寫的程式碼：同一段對話內會偏寬已有量測（見〈品質保證環節〉），仍缺長程、多輪真實開發情境下的資料。

## 相關頁

- [[Agent-Harness-Engineering-框架綜述]] — 業界（主要是 Anthropic）主張該怎麼設計 harness；本頁檢驗那些主張有多少證據。兩頁的證據限制一節可對照閱讀。
- [[Claude-Code-記憶系統六層比較]] — 本頁「記憶檔會被忽略」「compaction 丟資訊」是該頁各層方案的共同風險。
- [[LLM-Wiki-知識管理模式]] — 本 vault 自身即「沉澱回知識庫」那一步的實作。
- [[Context-優先與多-agent-的適用邊界]] — 同屬「vendor 敘事 vs 獨立實證」路線；該頁的 UC Berkeley MAST 多 agent 失敗率（41–86.7%）可與本頁長任務可靠度崩落並讀。
- [[設計品質的可量化檢測]] — 本頁「驗證用 agent 改不到的東西」在設計領域的具體落地：眼動預測、WCAG 自動檢查、CSS 統計三項為 agent 無法從內部造假的外部 evaluator，第四項任務模擬仍是 LLM 判斷，是「加一個 agent 無法從內部滿足的判準」的正面範例。
- [[Building-Effective-Agents-Anthropic]] — 本頁 evaluator-optimizer 迴路與 LLM-as-judge self-preference 的討論，檢驗的正是該頁提出的 evaluator-optimizer 模式在證據上的邊界（同一段對話自評會偏寬，需放進新 context、跨模型或搭可執行測試）。
- [[pi-workflow-編排-harness-與本-vault-分野]] — 該頁引本頁的實證（vendor 敘事與獨立證據落差、驗證迴路可被 agent 從內部滿足）作為「不引入命名 workflow 機制」反過度工程紀律的依據。
- [[AI-生成流程圖與架構圖]] — 該頁「AI／靜態生的架構圖只反映設計、非執行期真實行為，需人眼驗證」與本頁「生成物需 agent 改不到的外部判準把關」同源；AI 生圖正是「vendor 敘事 vs 需獨立驗證」在視覺化工具上的又一實例。
- [[Agent-工作流-Pattern-藍本庫]] — 該頁的 pattern 選用 gate（「只在簡單方案可證明不足時才加複雜度」）預設了評估基礎設施，本頁「驗證迴路必要但不充分、測試本身可被 agent 篡改」正是那條 gate 的現實折扣；本頁 spec-driven 一節（Kiro 三階段閘門）亦是該藍本庫構想中軟體開發側的存活成果。
- [[LLM-方案定價與-coding-agent-比較]] — 本頁「多 agent 約為一般聊天 15 倍 token」的成本承認，對應該頁訂閱與 API 怎麼選的判斷；一個是「值不值得堆」，一個是「這筆用量用哪種方案付」。
- [[長跑-Agent-的目標定義與計畫工具]] — 本頁盤點「證據支持哪些說法」，該頁盤點「**具體怎麼寫、現在該裝哪個**」：目標分層、EARS 驗收判準、機器可檢的停止條件、完工 gate 的防卡死設計、reward hacking 三道防線，加 SDD 工具的選擇判準與實測坑。該頁另記錄一條方法論教訓——對抗式查證會因周邊細節為假而否決整條主張，回存時須把可核實核心與未核實細節拆開判。
- [[用測試約束-AI-產碼]] — 本頁 ImpossibleBench、Cursor 稽核、TDAD 三項證據的下游應用：該頁把「測試本身可被 agent 篡改」推進到工具層（mutation testing 驗測試可不可信、property-based testing 驗有沒有真 bug）與防繞過層，並就地把本頁 TDAD 的反直覺發現（只在小型本機模型上量到）轉成操作結論——**價值在指明該驗證什麼，不在要求 agent 遵循 TDD 流程**。該頁另補上本頁沒有的一手正面證據（Anthropic 的 agentic PBT，984 份報告、排序後高分群 86% 有效、numpy 等 merged PR），是「加一個 agent 無法從內部滿足的判準」少數已被量化驗證的形態。
- [[AI-產碼加速下的-review-瓶頸]] — 該頁 DORA 建議「投資測試自動化的 ROI 可能高於優化人工 review」能否成立，前提正是本頁記錄的 reward hacking 必須先解掉；該頁引用的 Cognition「獨立 context 的 code review agent 每 PR 抓 2 個 bug」，出處與立場演進見 [[Context-優先與多-agent-的適用邊界]]。
- [[LLM-as-judge-知識庫頁面評分]] — 補上本頁 LLM-as-judge self-preference 討論所欠的量化基礎：偏誤機制為 self-recognition 與 perplexity／熟悉度而非看到署名，故匿名化擋不住，對這種偏誤，跨模型家族才是有依據的緩解（同一段對話自評的偏寬是另一回事，換新 context 即可，見「品質保證環節」）；同時記錄「rubric 缺失時 judge 自我一致但與人類脫鉤」這個對本頁「驗證迴路可被從內部滿足」的補強。

## AI Engineer 2026 相關演講

以下逐場深讀頁引用本頁作為脈絡或對照（2026-11-19 批次 ingest），跨場比較見 [[AI-Engineer-演講精華-AI-工作流程]]：[[Walden-Yan-軟體工廠與給-agent-長期-job]]、[[Simon-Willison-2026-LLM-三個轉折點]]、[[Brandon-Thomas-用-agent-重做並開源桌面應用]]、[[Rajath-Kotyal-規格先驗再交給-agent]]、[[Ara-Khan-讓-agent-自動爬升-harness-與選題]]、[[Saloni-Gandhi-與-Ziwei-Guo-先驗證-judge-再讓-agent-自改]]。
