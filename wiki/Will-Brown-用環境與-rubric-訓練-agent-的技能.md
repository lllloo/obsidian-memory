---
title: Will Brown 用環境與 rubric 訓練 agent 的技能
description: prompt 給得了知識給不了技能；以單檔 GRPO 實驗說明 rubric 設計與 reward hacking，並提出把環境接上訓練器的 verifiers
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/JIsgyk0Paic-what-rl-means-agents
published: 2025-03-08
parent: "[[wiki/01.index]]"
tags:
  - model-training
  - ai-agent
  - evaluation
---

# Will Brown 用環境與 rubric 訓練 agent 的技能

agent 調了很久的 prompt，成功率停在七成，想到九成卻找不到下一步，這時還能做什麼？Will Brown 在 [[AI-Engineer-Brown-What-RL-Means-for-Agents]] 的回答是強化學習（[4:35](https://www.youtube.com/watch?v=JIsgyk0Paic&t=275s)）。這場是 2025 年 2 月的 AI Engineer Summit，同年 3 月上架，當時他是 Morgan Stanley 的機器學習研究員，之前在 Columbia 做多 agent 強化學習的理論。七成與九成是他用來描述問題的假設值，不是量測。

他開場就聲明這場講的不是已上線的東西，也不是明天就該照做的最佳實務，而是研究社群的趨勢、他的推測與自己的開源實驗（[0:57](https://www.youtube.com/watch?v=JIsgyk0Paic&t=57s)）。

## 多數 agent 其實是 pipeline

他沿用同場 Barry Zhang 的分法，把預先排好決策樹與流程的系統叫 pipeline（即 Zhang 說的 workflow），自主程度低，但要花不少工程決定每一步怎麼接（[2:59](https://www.youtube.com/watch?v=JIsgyk0Paic&t=179s)）。當時成功的產品多半回饋迴圈很緊，做一點就回到使用者手上；會自己跑超過十分鐘的他只想到 Devin、Operator 與 OpenAI 的 Deep Research（[3:42](https://www.youtube.com/watch?v=JIsgyk0Paic&t=222s)）。

「等更強的模型」是一個答案，但改進的過程就不在應用開發者手上。他改從強化學習對 agent 的定義看：一個和環境互動、帶著目標、並透過反覆互動越做越好的東西。

## 四種做法各自補什麼

[4:46 起](https://www.youtube.com/watch?v=JIsgyk0Paic&t=286s)，以下是他當時的評估：

| 做法 | 貢獻 | 他認為的限制 |
|---|---|---|
| Pre-training | 廣泛的底層能力 | 對資本的報酬遞減 |
| RLHF | 友善好用的 chatbot | 不會持續把推理能力往前推 |
| 合成資料 | 把大模型蒸餾成小模型 | 光生成不夠，要有驗證或 rejection sampling 篩選 |
| 用可驗證回饋做 RL | 從成功的嘗試學習，不必靠人工整理資料 | 取決於有沒有對結果有用的回饋 |

DeepSeek-R1 的論文讓這條路變具體（[5:44](https://www.youtube.com/watch?v=JIsgyk0Paic&t=344s)）：給模型題目、檢查答案、往做對的方向更新。長的 chain of thought 是副產品，模型學會這樣做是因為這是好策略（[6:23](https://www.youtube.com/watch?v=JIsgyk0Paic&t=383s)）。閱讀頁的編輯補充提醒，這個說法最適用於省略監督式微調的 R1-Zero；正式發布的 R1 還用了冷啟動推理範例與後續的監督式及 RL 階段。

GRPO 的概念版（[7:51](https://www.youtube.com/watch?v=JIsgyk0Paic&t=471s)）：對一個 prompt 取樣 N 個回答，全部評分，讓模型更像分數高的那些。他說這在演算法上算不上突破，好處是概念簡單。

Deep Research 是把這套延伸到多步行動的例子：OpenAI 說它用端到端的強化學習訓練瀏覽與推理。但他也轉述使用者的觀察，遇到分布外的任務（例如要在表格填一百筆手算結果）它會吃力（[8:47](https://www.youtube.com/watch?v=JIsgyk0Paic&t=527s)）。RL 能教會特定技能，不等於什麼都會。

## 單檔實驗與 rubric engineering

R1 發布後的那個週末，他用 Hugging Face 的 GRPO trainer 訓練 Llama 1B 解數學題，整個實驗是[一個 Python 檔](https://gist.github.com/willccbb/4676755236bb08cab5f4e54a0475d6fb)（[11:10](https://www.youtube.com/watch?v=JIsgyk0Paic&t=670s)）。他觀察到正確率上升，回答長度先降（學會格式）後升（學會用較長的推理）。他自己說這稱不上真正的 R1 復現（[12:04](https://www.youtube.com/watch?v=JIsgyk0Paic&t=724s)）。之後兩週，這個檔被大量 fork、改寫成 notebook；他認為吸引人的原因是只有一個檔，容易改。

大家改得最多的是評分規則，他稱為 **rubric engineering**（[12:44](https://www.youtube.com/watch?v=JIsgyk0Paic&t=764s)）。最簡單的獎勵是答案對不對，但還可以給部分分數：

| 檢查 | 投影片上的分數 |
|---|---|
| 答案完全相符 | 2.0 |
| 答案只含數字（即使答錯） | 0.5 |
| 每個通過格式檢查的 XML 標籤 | 0.125 |

口述的例子是「標籤對了加一分」，和投影片的數值不同；閱讀頁另附一段每項檢查各一分的 Python rubric，並註明那是說明機制用的範例，不是他腳本裡的常數。

他的重點是這些規則原本是開發者用來看系統行不行的下游 eval，現在也能讓模型自己知道做得好不好，當成訓練的回饋。接著的方向（[13:53](https://www.youtube.com/watch?v=JIsgyk0Paic&t=833s)）：用 LLM 設計 rubric、自動調 rubric、用 DSPy 調 prompt、把 LLM judge 納入評分。同一段他提醒 **reward hacking**：要確認獎勵真的對應目標，沒有讓模型拿高分卻沒學會任務的後門。閱讀頁的範例正好說明這點：格式正確加上隨便一個整數就能拿到部分分數。

## verifiers：環境接訓練器

他接著做的 [verifiers](https://github.com/PrimeIntellect-ai/verifiers) 是多步環境裡做 RL 的框架（[14:37 起](https://www.youtube.com/watch?v=JIsgyk0Paic&t=877s)）。分工是：環境的作者只寫互動協定（模型怎麼行動、環境怎麼回應）與 rubric，不必碰權重與 token；環境再接到 trainer。他明說這是很新的研究用程式碼，不是叫大家明天拿去解所有問題。

到 2026-12-24，多步訓練已經不必自建框架，但演講當時的 verifiers 寫法不能照抄。Hugging Face 的 [GRPO trainer](https://huggingface.co/docs/trl/grpo_trainer) 可用 `tools` 接無狀態工具，或用 `environment_factory` 替每次執行建一個有狀態、能自己給 reward 的環境。verifiers 改成由 Taskset（題目）與 Harness（模型怎麼跑）[組成環境](https://github.com/PrimeIntellect-ai/verifiers/releases/tag/v0.2.0)，[舊版 API 已移除](https://github.com/PrimeIntellect-ai/verifiers/releases/tag/v0.4.0)（皆為官方文件，未實測）。

## 為什麼不只靠 prompt

[15:52](https://www.youtube.com/watch?v=JIsgyk0Paic&t=952s) 的原話："it is really hard to include a skill in a prompt. You can include knowledge in a prompt." 人第一次做一件事通常不會一次到位，模型看來也是靠反覆嘗試把技能練穩。

他因此認為 fine-tuning 可能重新變重要：以前開源模型落後太多，prompt 一個前沿 API 就贏過微調的小模型；當時他看到差距縮小。而既有的工程經驗可以直接搬過去，建環境與 rubric 和建 eval 與 prompt 沒有太大不同（[17:03](https://www.youtube.com/watch?v=JIsgyk0Paic&t=1023s)）。

## 強度與限制

- **利益關係**：verifiers 是他自己的開源專案，演講有推廣成分；他同時明說這不是 production 建議。他後來轉到 Prime Intellect 帶領 Applied Research（[本人網站](https://willcb.com/)，2026-12-24 查閱），verifiers 也與該公司的 [Hosted Training 平台緊密整合](https://github.com/PrimeIntellect-ai/verifiers)，現在評估這個工具要當成有商業平台在後面。
- **數據性質**：單檔實驗沒有報正確率數字，也沒有 held-out 評估方法；「看起來在自我修正」是單一輸出範例，閱讀頁註明這不能證明特定的推理過程。
- **勿引用**：
  - Deep Research「最多一百次工具呼叫」：口述加了 potentially，閱讀頁標明是他的說法，不是查證過的上限。
  - 成功率七成到九成：假設值。
  - Pre-training 報酬遞減：他的評估，沒有附數據。
- **可能已過時的類別**（2025 年初的演講）：哪些產品算得上長時間自主、各家 reinforcement fine-tuning 服務是否支援多步工具呼叫（他當時說還不支援）、開源與閉源模型的差距、verifiers 與 GRPO trainer 的介面。閱讀頁註明 gist 的預設模型後來已改；verifiers 的 repo 連結現在掛在 PrimeIntellect-ai 之下。微調服務方面，OpenAI 這條路已經關閉：自助式 fine-tuning API 於 2026-12-15 停用，不能再開訓練工作，既有的微調模型可推論到其 base model 下線（[官方棄用頁](https://developers.openai.com/api/docs/deprecations.md)；其他廠商未逐家查）。

跨場對照見 [[AI-Engineer-演講精華-agent-的建構原則與評估]]。用可機器驗證的獎勵做 RL 的一個實作例子見 [[Krishna-Prasad-Srinivasan-從零訓練印度語文件-OCR-模型]]；把 RL 看成訓練目標之爭、主張第三種目標的說法見 [[Diogo-Almeida-RLHF-為何讓模型離不開人]]。
