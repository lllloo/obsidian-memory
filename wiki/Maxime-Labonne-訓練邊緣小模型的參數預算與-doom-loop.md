---
title: Maxime Labonne 訓練邊緣小模型的參數預算與 doom loop
description: 手機與車用小模型的設計：embedding 佔比、在裝置上選 operator、350M 模型吃 28 兆 token、以 DPO 與 RL 壓低重複迴圈
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/fLUtUkqYHnQ-everything-i-learned-training-frontier-small
published: 2026-04-29
parent: "[[wiki/01.index]]"
tags:
  - model-training
---

# Maxime Labonne 訓練邊緣小模型的參數預算與 doom loop

要在手機或車上跑的模型，該留住什麼能力？Liquid AI 的預訓練負責人 Maxime Labonne 在 AI Engineer Europe 2026（2026 年 4 月）的 [[AI-Engineer-Labonne-Training-Frontier-Small-Models]] 整理他訓練小模型的經驗。演講當時 Liquid 的模型從 350M 到 24B 參數，涵蓋文字、視覺與音訊。他要聽眾記住的一句是：小模型有自己的問題要解，把大模型等比例縮小並不夠（[2:00](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=120s)）。

## 三個互相牽動的限制

[1:01 起](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=61s)：

- **記憶體**：硬體決定模型大小，模型大小決定能存多少知識。投影片把邊緣模型畫在 3B 參數以下。
- **任務專一**：容量小，就集中做好一件事，例如摘要或工具呼叫，不當通用聊天機器人。
- **延遲**：互動式負載要快，投影片寫的目標是 100 ms 以內回應，prefill 要快。

## 參數花在哪裡

[2:28](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=148s)：Labonne 先看 embedding 層佔整個模型多少。

| 模型 | 架構 | embedding 佔參數比例 | 投影片標的有效大小 |
|---|---|---|---|
| Gemma 3 270M | sliding-window attention 加 GQA | 63% | 100M |
| Qwen3.5-0.8B | gated DeltaNet 加 gated attention | 29% | 600M |
| LFM2.5-350M | short convolution 與 GQA 以 3:1 混合，共 16 層 | 19% | 287M |

他把 embedding 以外的部分叫做有效參數，推理與知識靠的是這部分。前兩者的 embedding 這麼大，他歸因於蒸餾：teacher 模型的詞彙表很大，student 跟著帶了一張大的 embedding 矩陣。同樣的記憶體可以分更多給其餘的網路。

## 在目標硬體上選 operator

[4:25](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=265s)：Liquid 把候選 operator 實作到兩台目標裝置上量實際表現，再決定架構。量出來的結果是 gated short convolution 區塊：在投影片的成本比較（M4 Max CPU 的 decode）裡，它比 sliding-window attention、gated DeltaNet、gated linear attention 與 GQA 都便宜。

兩組推論比較的條件：

| 比較 | 條件 | 結果 |
|---|---|---|
| CPU（AMD Ryzen AI Max+ 395、Samsung Galaxy S25 Ultra） | `llama.cpp`、4-bit 量化、2K input token | LFM2.5-350M 的 prefill 與 decode 最快，記憶體用量偏低 |
| GPU serving | SGLang，1,024 個 input token、最多 256 個 output token | 並發 4096 時每秒略高於 40K output token，是圖上最高 |

Labonne 自己說各模型大小不同，只能看個大概（[5:42](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=342s)）。閱讀頁也註明這是部署比較，沒有在相同參數量下隔離架構的效果；GPU 那組量的是總吞吐，和單一請求的延遲是兩回事。

下一代改了配方：2026-10-27 發表的 [LFM3](https://www.liquid.ai/blog/lfm3.md) 把 24 層中的 5 層換成 sliding-window attention（另有 13 層卷積、6 層 global attention），理由是它在長 context 下的品質與速度取捨最好；所以 operator 不能只比單價。詞彙表也從 65,536 加大到 128,000；模型有 1.73B 參數，依[設定檔](https://huggingface.co/LiquidAI/LFM3-1.7B/raw/main/config.json)換算 embedding 只佔約 15%（官方一手，效能為廠商自測）。

## 350M 的模型吃 28 兆 token

[6:12](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=372s)：LFM2.5 的訓練階段和別家相同，依序是 pre-training 與 mid-training、supervised fine-tuning、preference alignment、reinforcement learning。特別的是預算：350M 參數的模型用了 28 兆 token 做 pre-training 與 mid-training。

用 Chinchilla 的 scaling law 看，這遠超過 compute-optimal。Labonne 的觀察是 token 數往上加，表現仍然往上；他引用演講前一週發表的 Roberts 等人論文（把訓練與推論取樣一起算的 scaling law），依那套算法 28 兆甚至還不夠。小模型訓練便宜，尺寸又被部署條件釘死，多訓練是負擔得起的改進方式。

和前一版 LFM2-350M 的對照涵蓋知識（GPQA Diamond）、指令遵循（IFBench）、資料抽取（CaseReportBench）與工具使用（BFCL、tau2-bench）。閱讀頁提醒這是兩個後訓練完成的版本相比，不能單獨歸因於多出來的 pre-training。他明講這個尺寸的優先項目是資料抽取與工具使用，寫程式與數學不領先沒關係（[8:09](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=489s)）。

## 後訓練：階段相同，做法不同

[8:31 起](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=511s)：

- **SFT**：目標越窄越好。拿現成小模型微調成只呼叫某一個函式，是很合適的用法。
- **Preference alignment**：Liquid 用自家的 on-policy、length-normalized DPO。他看重的是整體回答品質變好，這不一定反映在 benchmark 上。
- **RL**：他說在很小的尺寸也非常有效，但訊號窄，要用盡量多的環境與任務才能泛化。
- **Cold start**：小模型對 SFT 資料很敏感。RL 某個任務練不起來，先查 SFT 的資料裡有沒有相似的任務與範例，或任務是否太難；補上資料、重做 SFT，再回來試 RL。

## 把重複迴圈變成被拒絕的答案

Doom loop 是模型不斷重複同一段字、停不下來。小模型、reasoning 模式、任務太難三個條件疊在一起最容易發生（[10:41](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=641s)）。Liquid 用兩個階段處理：

1. **DPO 的資料生成**（[11:45](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=705s)）。約一百萬個 prompt，每個讓受訓模型自己用 temperature sampling 產生五個 rollout（多樣，預期至少一個不會迴圈），再用 temperature 0 多產一個（預期較容易迴圈）。六個答案交給 LLM jury 評分，最高分當 chosen、最低分當 rejected。閱讀頁補充：這個選法本身不偵測重複，要靠 jury 給迴圈答案低分；流程圖上還有一步 heuristic filtering，演講沒說內容。**已被取代（2026-12-24）**：實際流程不只靠 jury。LFM2.5-1.2B-Thinking（下表的模型）的發表文寫明，只要候選中出現迴圈，就拿迴圈答案當 rejected，不管 jury 給幾分；沒有迴圈時才取最低分。照做時要先偵測迴圈（[來源](https://www.liquid.ai/blog/lfm2-5-1-2b-thinking-on-device-reasoning-under-1gb)；開發者一手，該文沒交代怎麼偵測）。
2. **RL 加重複懲罰**（[12:46](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=766s)）。可驗證獎勵要先抽出最終答案，沒有最終答案就拿不到正獎勵，這已經在壓迴圈；再加一點 n-gram repetition penalty。

LFM2.5-1.2B-Thinking 在多個 benchmark 的困難題上，各階段後的 doom loop 比例（投影片）：

| 階段後 | mid-training | SFT | DPO | RL |
|---|---|---|---|---|
| 比例 | 15.74% | 14.98% | 4.32% | 0.36% |

SFT 幾乎沒有改善，即使 SFT 資料裡沒有迴圈的例子。問答中有人問能否讓大模型先學會不迴圈、再蒸餾給小模型；Labonne 說要做實驗，但他猜不行，因為蒸餾太像 SFT（[19:19](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=1159s)）。

Liquid 在 2026-07-07 發表了更窄的後續做法 [Antidoom](https://www.liquid.ai/blog/antidoom)：找出迴圈第一次重複的第一個 token，只在那個位置訓練模型改選其他合理的 token。官方自測裡，Qwen3.5-4B 在 greedy sampling 下的迴圈比例從 22.9% 降到 1%；練太久會讓模型退化，還會長出新的迴圈。[程式碼](https://github.com/Liquid4All/antidoom)以 Apache-2.0 開源，微調小模型遇到迴圈時可以試（未見獨立重現）。

## 把知識與長 context 交給工具

[15:28](https://www.youtube.com/watch?v=fLUtUkqYHnQ&t=928s)：記憶體受限代表知識容量低，他的說法是因此更容易幻覺。給模型 web search，任務就從背答案變成查答案。他的經驗是小模型做 agentic 任務表現不錯，需要的是夠好的推理來可靠地用工具。長 context 能力弱則可以用 recursive language model 環境繞過，讓模型用 Python 處理 context 之外的輸入；閱讀頁註明這是他提出的方向，這場沒有 Liquid 的實測。演講當時團隊在做 LFM3；2026-12-24 查到的現況是 LFM3-1.7B 已支援 256K context，[模型卡](https://huggingface.co/LiquidAI/LFM3-1.7B)仍建議知識密集的任務搭配檢索，並不建議用於 agentic coding。

何時用本機小模型，他在問答給了三個理由：沒有穩定網路（例如車內）、延遲敏感、隱私與受監管的環境。被追問自己的工作流程時，他說他是替別人做模型的人，自己不一定用。

## 強度與限制

- **利益關係**：講者是 Liquid AI 員工，架構、推論比較與 benchmark 都以自家 LFM 為主角，對照組由他們挑選。
- **比較條件**：推論比較的模型大小不一；benchmark 對照是兩個完整版本相比。doom loop 比例沒有交代完整的 prompt 集、解碼設定、輸出上限與偵測方法（閱讀頁指出），只能在他們自己的評測內解讀。
- **經驗性說法**：「RL 在小尺寸也有效」「小模型適合 agentic 任務」是他的經驗，這場沒有附數據。
- **勿引用**：Qwen3.5-0.8B 在 reasoning 模式下 doom loop 超過 50%。這是口述加上「網路上有人抱怨」，閱讀頁註明沒有對等條件的比較。現象本身則有 Qwen 官方承認：[模型卡](https://huggingface.co/Qwen/Qwen3.5-0.8B)說這個尺寸在 thinking 模式用建議取樣參數時，比其他 Qwen3.5 更容易陷入思考迴圈，可能無法正常結束（沒有給比例）。

[[Krishna-Prasad-Srinivasan-從零訓練印度語文件-OCR-模型]] 是同年另一個自訓小模型的例子，階段順序相同、同樣在 RL 用可機器驗證的獎勵，可對照兩邊各自把模型收窄到什麼任務。[[Michelle-Chen-Cloudflare-用決策與抽取模型減少-LLM-呼叫]] 從供應商的角度支持同一個分工：答案可列舉的分類與抽取交給小模型，寫作與規劃留給大模型。同批的 [[Daniel-Han-從獎勵函式到動態量化的微調工作坊]] 早一年講過同一張階段圖與「RL 前先 priming」。跨場對照見 [[AI-Engineer-演講精華-模型訓練與基礎設施]]。
