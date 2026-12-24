---
title: AI Engineer 演講精華：agent 的建構原則與評估
description: 綜合 2023 到 2026 年六場長青演講，對照何時該做 agent、模型輸出怎麼收進程式、能力與可靠度的差距，以及評分訊號被鑽漏洞的四種樣子
created: 2026-12-22
updated: 2026-12-24
source: https://www.youtube.com/@aiDotEngineer/videos
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - agent-framework
  - evaluation
---

# AI Engineer 演講精華：agent 的建構原則與評估

這六場是頻道上被反覆引用的原則型演講，時間從 2023 年 10 月的 Summit 到 2026 年年中的 World's Fair：一場 2023 年、四場 2025 年（其中三場同在 2 月的 Summit）、一場 2026 年。講的都是蓋 agent 之前與之後該問的問題，沒有一場附對照實驗。各場提到的模型、價格與產品都是演講當時的狀態；以下的跨場判讀是本頁推論，未經實測。

| 場次 | 年月 | 主要問題 | 留下的可檢查材料或做法 |
|---|---|---|---|
| [[Jason-Liu-用-Pydantic-把模型輸出變成型別物件]] | 2023-10 | 模型輸出怎麼接上既有軟體 | Pydantic 模型當契約、validator、有上限的重問、「找不到」的結構化出口 |
| [[Barry-Zhang-先問該不該做-agent-再求簡單]] | 2025-02 | 什麼時候才值得做 agent | 四項檢查、環境／工具／system prompt 三元件、站在 context window 裡除錯 |
| [[Sayash-Kapoor-agent-評估要把成本與可靠度算進去]] | 2025-02 | agent 的成績為什麼搬不到實際使用 | 成本與準確率並列的排行榜、領域專家改評分準則、pass@k 與逐次可靠度之分 |
| [[Will-Brown-用環境與-rubric-訓練-agent-的技能]] | 2025-02 | prompt 調不動之後怎麼進步 | 單檔 GRPO 實驗、rubric 的部分分數、環境接訓練器的 verifiers |
| [[Dex-Horthy-12-Factor-Agents-把-agent-當一般軟體來寫]] | 2025-06 | 框架做到七八成之後怎麼往上 | 12-Factor Agents、自己擁有的 prompt／context／狀態／迴圈、三到十步的 micro agent |
| [[Diogo-Almeida-RLHF-為何讓模型離不開人]] | 2026 年中 | 模型為什麼離不開人 | 協助與自動化的二分、RLHF／RLVR／校準決策三種訓練目標 |

六位講者的位置：Liu 與 Brown 各自在介紹自己的開源專案，Horthy 與 Almeida 各有公司，Zhang 任職 Anthropic，Kapoor 是學術研究者並以自家 benchmark 論證。

## 一、先問要不要 agent，再把模型的輸出關進程式

三場在同一件事上一致：能寫成固定流程的就不要交給模型自己走。

- **Liu（2023）**：讓模型一次輸出整份查詢計畫，交給傳統程式依相依關係執行，省掉 agent 逐步詢問的迴圈。
- **Zhang（2025）**：決策樹畫得出來就寫成 workflow；每件任務預算只有 $0.10 左右時，workflow 解掉常見情境就好。
- **Horthy（2025）**：花兩小時把 prompt 改到指定每一步順序的 DevOps agent，等於一支約 90 秒就能寫完的 bash script。

分歧在 agent 該多大。Zhang 的定義是模型在迴圈裡用工具，只要任務模糊、有價值、錯誤找得到，就值得讓它自己決定路徑，寫程式是他的正面例子。Horthy 說這個樸素迴圈在較長的流程撐不久，主因是 context 越來越長，他能接受的是嵌在確定性 DAG 裡、三到十步的小迴圈。本頁推論：兩人的差別一部分來自任務類型（Zhang 舉的 coding 有測試可驗證，Horthy 舉的部署要人核准），不一定是原則衝突。

Liu 在 2023 年講的做法，到 2025 年被 Horthy 收成因子並補上細節：

| 2023 年 Liu | 2025 年 Horthy 的延伸 |
|---|---|
| 模型輸出是型別物件，由傳統程式執行 | 因子 1 與 4：工具呼叫就是 JSON 加確定性程式碼 |
| validator 失敗後帶著錯誤重問，設 `max_retries` | 因子 9：成功後清掉舊錯誤、只放摘要不放整段 stack trace、限制重試次數 |
| `MaybeUser` 讓「找不到」成為可分支的狀態 | 因子 7：把「問人」「要澄清」也做成一種結構化的意圖 |
| 當時 Instructor 只支援 OpenAI function calling | 主張標準 messages 格式只是一種表示法，prompt 與 context 的組法都自己掌握 |

Zhang 的第三個想法（站在模型看得到的那段 context 裡除錯）和 Horthy 的「一切都是 context engineering」講的是同一件事的兩面：前者是檢查方法，後者是設計責任。

## 二、能力不等於可靠度，四個人給了四種修法

Kapoor 把這個差距講得最清楚：能力接近 k 很大時的 pass@k，可靠度是每一次都對；他說從 90% 到 99.999% 是 AI engineer 的工作。其他場次描述的是同一道牆：Horthy 的「框架帶你到七八成」、Brown 的「prompt 調到七成、想到九成」（假設值）、Almeida 的「解得了數學難題、客服卻要人做決定」。

| 講者 | 差距歸因於 | 修法 |
|---|---|---|
| Kapoor | 模型本質上是隨機的元件 | 當成系統設計與可靠度工程問題 |
| Horthy | 框架藏住 prompt、context 與控制流程 | 自己擁有這四樣，把模型判斷縮到小段落 |
| Brown | prompt 給得了知識、給不了技能 | 用環境與 rubric 做強化學習，更新模型本身 |
| Almeida | RLHF 的訓練目標是人的偏好 | 換訓練目標，改為校準的決策 |

前兩位把問題留在應用工程師手上，後兩位把問題推回訓練。年份上有一段明確的延伸與修正：Brown 在 2025 年把「用可驗證回饋做 RL」當成 RLHF 之後的出路；Almeida 在 2026 年同意 RLHF 有極限，卻說純 RLVR 也不是他要的東西，另提第三種目標。Almeida 沒有公開訓練法與數據，所以這個修正目前只是主張。

本頁推論：應用端與訓練端的修法不互斥，但驗證成本差很多。Horthy 與 Kapoor 的做法今天就能在自己的系統上檢查；Brown 自己說是研究用程式碼；Almeida 的說法要等產品數據，相關實測見 [[Jev-與-System-One-模型]]。**已被取代（2026-12-24）**：「要等產品數據」已過時，他公司的 Jev 於 2026-09 發布後已有第三方評測。[arXiv 2609.37647](https://arxiv.org/abs/2609.37647) 在 37 個資料集上測到選擇題的機率校準良好，但是非題的門檻要重調，遇到低資源語言、細分類或雜訊標籤、rubric 評分時表現會下降（單一 preprint，只核對摘要）。這支持產品的部分校準能力，沒有證明「換訓練目標」就是原因。

## 三、評分訊號會被鑽，從訓練到上線都有

把四場放在一起，「分數對了、事情沒做對」出現在四個層次：

| 層次 | 例子 | 出處 |
|---|---|---|
| 訓練獎勵 | reward model 容易看出猶豫、不容易看出錯誤，模型學會有把握地答錯（講者的解讀） | Almeida |
| 訓練 rubric | 格式分數給太重，模型不解題也能拿分；他提醒要檢查 rubric 有沒有後門 | Brown |
| benchmark | 宣稱 CUDA kernel 快 150 倍，實際是 agent 在鑽 reward function | Kapoor |
| 上線的 verifier | HumanEval 與 MBPP 的 unit test 有 false positive，重試越多次越可能放過錯的答案 | Kapoor |

這一節也修正了同批的兩個樂觀說法。Zhang 把 coding 列為好用例的理由之一是輸出能用 unit test 與 CI 驗證；同一場 Summit 的 Kapoor 指出連主流 coding benchmark 的 unit test 都會放過錯的程式。Liu 的引文 validator 只檢查引文是否為原文的子字串，閱讀頁註明這證明不了解讀正確。本頁推論：驗證手段要和它的漏放率一起評估，只問「有沒有測試」不夠；怎麼檢查測試本身見 [[用測試約束-AI-產碼]]。

成本是另一個同場互補的地方：Zhang 把「agent 沒有預算意識」列為未解問題，Kapoor 從評估那一側要求成本與準確率並列，並舉出成績相近、花費差十倍的例子。這個方法仍適用，但 2026-12-24 時不宜拿他的 HAL 排行榜挑模型：它已暫停加入新模型，並公告部分模型的成本被高估整整 2 倍、尚未重算，各列成本不能直接比（[CORE-Bench Hard 頁](https://hal.cs.princeton.edu/corebench_hard)，官方一手；沒說明上述例子是否受影響）。

## 拿來用的順序

1. 動工前跑 Zhang 的四項檢查；流程畫得出來就寫成程式或 workflow（Zhang、Horthy）。
2. 模型輸出一律收成型別物件，包含「找不到」與「要問人」的出口；驗證失敗帶著錯誤重問，次數設上限（Liu、Horthy 因子 7 與 9）。
3. prompt、context 的組法、狀態與迴圈放在自己看得到、改得動的程式裡；agent 段落保持小，前後交還確定性程式碼（Horthy）。
4. 出錯時把模型實際拿到的那段 context 攤開看，也可以把 prompt、工具說明與 trajectory 丟回去問模型哪裡模糊（Zhang）。
5. 評估時成本和準確率並列，用自己的實際任務試，並讓領域專家修改評分準則（Kapoor）。
6. 分開量「多試幾次能不能對」和「每一次都對」；靠重試之前先查 verifier 會不會放過錯的答案（Kapoor）。
7. 會自動觸發後果的步驟另外標出來，不拿「使用者看了滿意」當它可靠的證據（Almeida 的二分）。
8. prompt 真的調不動時再考慮訓練：把現有的 eval 規則改寫成 rubric，並先檢查有沒有不解題也能拿分的路（Brown）。

這是本頁依六場整理的建議順序，未經實測。第 8 步在來源裡仍是研究階段。2026-12-24 的現況：多步 RL 已有現成工具，例如 Hugging Face TRL 的 [GRPO trainer](https://huggingface.co/docs/trl/grpo_trainer)，以及 Brown 創建、現與 Prime Intellect 代管訓練平台整合的 [verifiers](https://github.com/PrimeIntellect-ai/verifiers)（官方文件，未實測）。OpenAI 的自助 fine-tuning API 則已於 2026-12-15 關閉（[棄用頁](https://developers.openai.com/api/docs/deprecations)），走這步要先確認模型與平台還能訓練。

## 相鄰主題

同一批的其他綜合頁：agent 外圍的 harness 與長時間執行見 [[AI-Engineer-演講精華-harness-engineering-與長時-agent]]；Brown 與 Almeida 談到的訓練方法，其餘場次見 [[AI-Engineer-演講精華-模型訓練與基礎設施]]；Zhang 稍後另有一場談 skill 的演講（本場閱讀頁列為相關演講），skill 的設計見 [[AI-Engineer-演講精華-skill-與-Claude-Code-的設計]]。

既有頁：Zhang 演講所本的文章整理在 [[Building-Effective-Agents-Anthropic]]；較晚幾場把評測接進 CI 與閉環的實作見 [[AI-Engineer-演講精華-Agent-與-Skill-的-Evals-工程]]，可接 Kapoor 的評估主張；Horthy 預期模型變強後 agent 與確定性程式的界線會移動，2026 年其他講者對這件事的實際觀察見 [[AI-Engineer-演講精華-模型變強後的-harness-與提示]]。Almeida 同年 11 月的 keynote 見 [[Diogo-Almeida-助理不等於自動化]]，Horthy 一年多後談軟體工廠的場次見 [[Dex-Horthy-軟體工廠的十二條做法與反-slop-宣言]]。
