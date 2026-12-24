---
title: Daniel Han 從獎勵函式到動態量化的微調工作坊
description: Unsloth 共同創辦人近三小時的工作坊：訓練階段、PPO 與 GRPO 的差別、獎勵函式寫法、免費 Colab 的 GRPO 實跑與依層選精度的量化
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/OkEGJ5G3foU-rl-quantization-agents
published: 2025-07-20
parent: "[[wiki/01.index]]"
tags:
  - model-training
---

# Daniel Han 從獎勵函式到動態量化的微調工作坊

這是 2025 年 6 月 AI Engineer World's Fair 的工作坊（影片 2025-07-20 上架），近三小時，中間穿插大量現場提問。Unsloth 共同創辦人 Daniel Han 在 [[AI-Engineer-Han-Reinforcement-Learning-Kernels-Reasoning-Quantization]] 把強化學習微調從公式講到 Colab notebook，最後半小時談量化。提到的模型、notebook 設定與硬體都是演講當時的狀態。貫穿全場的判斷是：演算法不難，難的是獎勵函式，而且每一步都要省記憶體與算力。

## 訓練階段與「跳過 SFT」

[13:02](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=782s) 的階段圖：pretraining 學預測下一個 token；mid-training 加重高品質資料、延長 context；supervised fine-tuning（SFT）把 base model 變成會對話的模型；之後是 preference fine-tuning（DPO、RLHF），以及用可驗證獎勵的 RLVR。各家命名不同（PT／IT、Base／Instruct／Chat），指的是同一個分界。

Han 把 2024 年 9 月 o1-preview 到 2025 年 1 月 DeepSeek R1 之間的四個月叫做 open source drought（[6:31](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=391s)）：閉源模型靠 RL 跳了一級，開源界一時沒跟上。

能不能從 base model 直接做 RL？他說 DeepSeek-R1-Zero 顯示可行（[16:23](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=983s)），但不划算：base model 產不出獎勵函式認得的格式，訓練會長時間停在零獎勵。他自己直接跳的實驗失敗了，所以建議從 instruction-tuned 的 checkpoint 開始，或先用少量範例做一輪 SFT「priming」（[2:08:03](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7683s)）。

## 從 PPO 到 GRPO：拿掉兩個模型

對單回合的語言模型任務，prompt 是 state，模型的整段輸出（含推理過程）是 action，驗證器給 reward。

| | PPO | GRPO 加 RLVR |
|---|---|---|
| 基準線（baseline） | 另外訓練一個 value model 估平均獎勵，本身有誤差 | 同一題取樣多個答案，用這組獎勵的平均與標準差算 Z score |
| 獎勵來源 | 另一個 reward model | 直接寫成程式的獎勵函式 |
| 防止跑偏 | likelihood ratio 加 clipping；KL 項懲罰偏離起點 | 同樣保留 clipping 與 KL 項 |

投影片的例子：clipping 的 ε 取 0.2 時，比值被限制在 0.8 到 1.2；KL 項的 β 是 0.05。Han 說拿掉 value model 是 GRPO 和 PPO 最大的差別，省參數也省算力（[23:45](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=1425s)）。「group relative」指每一題的答案自成一組、組內比較。

閱讀頁指出投影片的算例有錯：四個答案的獎勵平均是 0.25，投影片卻用 0.375 計算。

演講隔月，Qwen 團隊提出 GSPO：likelihood ratio 改用整段序列而非逐 token 計算，自報訓練比 GRPO 穩，對 mixture-of-experts 模型尤其明顯（[論文](https://arxiv.org/abs/2507.18071)）。用 Unsloth 時只要把 `importance_sampling_level` 設為 `"sequence"` 就能試（[官方文件](https://unsloth.ai/docs/get-started/reinforcement-learning-rl-guide/advanced-rl-documentation/gspo-reinforcement-learning)）。

## 獎勵函式是主要工作

[1:30:35 起](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5435s)。數學答案可以直接比對，程式可以執行；但他舉「做一個 Flappy Bird」為例，能執行、程式裡出現該有的字與圖片，都不代表做出來的是好遊戲。notebook 裡的數學題獎勵拆成幾個函式：

| 檢查 | 計分 |
|---|---|
| 整段格式符合 regex | 符合 +3，不符合 −3（後者是他現場加的） |
| 各個格式標記恰好出現一次 | 每個 +0.5，缺漏或重複 −1 |
| 答案完全相符 | 5 分；去掉前後空白才相符 3.5 分 |
| 答案與正解的比值 | 0.9–1.1 得 2 分，0.8–1.2 的其餘範圍 1.5 分，範圍外 −2.5，算不出來 −4.5 |
| 抽出數字後比較 | 相等 3.5，不等 −1.5 |

他的提醒：

- 只獎勵最後答案，中間亂寫的推理也會一起被強化。投影片的例子是先重複四次 Hello 才答對 2+2（[1:10:45](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=4245s)）。
- 不同獎勵的量級決定訓練偏向哪一項，權重要自己取捨。
- 獎勵一直是零，多半是獎勵函式寫壞了（常見是 regex 抽不到答案），或模型需要先 priming（[1:29:37](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=5377s)）。
- 摘要好壞這類主觀輸出可以用 LLM 當裁判給分，但他說有論文顯示這樣做一陣子之後會失效（[1:40:17](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=6017s)）。

## 免費 Colab 上的一次 GRPO

示範用 Unsloth 的 Qwen3（4B）GRPO notebook，跑在免費的 Tesla T4 上（[1:59:50 起](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=7190s)）：

- **載入**：Qwen3-4B-Base，最大序列長度 2,048，LoRA rank 32，alpha 設為 rank 的兩倍；推論用 vLLM，並與微調共用權重。
- **Priming**：先給 base model 一個 chat template，再用少量附推理過程的數學題做 SFT，讓它學會輸出格式。
- **取樣**：temperature 1.2（他平常建議 1.0 到 1.2），搭配 min_p 0.1 擋掉離譜的輸出；不要用 temperature 0，否則同一題的幾個答案沒有差異可比。每題產生 4 個答案，記憶體不夠就調低。
- **結果**：100 步花了 2 小時 54 分。獎勵在第 4 步是 −7.5、第 5 步跳到 +13，之後多數時候又是負的。Han 說取移動平均會看到上升；閱讀頁的投影片圖說則記載最後十步仍是正負各半。
- **看哪一欄**：格式分上升只代表模型學會格式，要看判斷答案對不對的那幾欄（[2:19:00](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=8340s)）。

前後對照用的題目是 √101：base model 模仿問答網頁後離題；GRPO 之後會把答案夾在 10 與 11 之間再逐步逼近，但算術仍有錯。

## 量化要挑層

[2:31:38 起](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9098s)。Han 稱 Unsloth 的做法為 dynamic quantization：各層用不同精度。

- **哪些層能壓**：mixture-of-experts 的層可以壓得很低，attention、shared experts 這類要留較高精度。
- **全部壓到 4-bit 的後果**：Qwen2-VL 的例子，全 4-bit 的 1.36 GB 版本把火車照片描述成海岸風景；保留部分層的高精度後，1.81 GB 的版本給出和 4.11 GB 的 16-bit 模型一樣的描述。
- **怎麼找敏感層**：畫出每層的 activation 與 weight 量化誤差，突出的就是不該壓的層，不必窮舉組合。各模型的圖形不同；Pixtral 的整個視覺模組都不該量化。
- **Super weights**：他引用的論文指出，MLP down projection 裡有極少數權重，歸零後準確率大幅下降。投影片列 Llama 7B 的那一個在第 2 層 \[3968, 7003\]，拿掉後往後層延續的 activation 強度減少 75%。數值不大的權重也可能是關鍵。
- **硬體格式**：Blackwell 支援 FP4／MXFP4；投影片的 GB200 對照是 FP16 時 10 PFLOPS、FP8 時 20、FP4 時 40。Unsloth 現在另提供 [NVFP4](https://unsloth.ai/docs/basics/nvfp4) 版模型，並說它比 MXFP4 準，因為每 16 個值就有一個縮放係數，MXFP4 是每 32 個（廠商文件）。

最後他建議對個別函式試 `torch.compile`：通常省記憶體，訓練只是有時變快，而且可調選項很多。

## 標題裡沒講到的部分

工作坊標題有 kernels 與 agents。Han 在結尾說原本要講 kernel 但時間不夠（[2:40:51](https://www.youtube.com/watch?v=OkEGJ5G3foU&t=9651s)），只在問答提到 Unsloth 的速度來自 Triton kernel 與 kernel 最佳化。「agent」在這場指的是 RL 裡與環境互動的那個角色，沒有談 LLM agent 的建構。

## 強度與限制

- **利益關係**：講者是 Unsloth 共同創辦人，示範全用自家 notebook 與自家量化模型。開場的每月下載破千萬、GitHub 40,000 星，以及 repo 首頁的微調快兩倍、少用 70% 記憶體，都是自述。
- **示範的性質**：一次 100 步的單次執行，沒有保留測試集的前後準確率；√101 的輸出裡，敘述寫 10.0499875、最終答案寫 10.049875，Han 當場說不確定哪個對（√101 ≈ 10.0498756，最終答案才對）。
- **量化的證據**：火車照片與 Flappy Bird 三次嘗試都是 Unsloth 自己挑的個案，沒有成組 benchmark。後來的[官方文件](https://unsloth.ai/docs/basics/dynamic-3.0-ggufs)補了自測數據：Qwen3.8-27B 壓到比 UD-Q2_K_XL（2-bit）更小時，連續 32 個 token 的一致率從約 25% 掉到 8–10% 以下，官方因此說 1-bit 版不要用於工具呼叫。同頁又自報其他模型的 1-bit 版能跑 agent 評測，所以要逐模型看。
- **未解的問題**：RL 之後獎勵變高，是學到新能力還是把原有能力引出來，Han 說他不知道；他引 DeepSeek R1 論文的看法是模型原本就有推理能力。後續研究仍分歧：[一篇 NeurIPS 2025 論文](https://arxiv.org/abs/2504.13837)發現取樣次數夠多時 base model 反而答對更多題，推理能力受它限制；[ProRL](https://arxiv.org/abs/2505.24864) 則稱拉長訓練能學到 base model 取樣不到的解法（兩篇都只核對摘要）。
- **可能已過時的類別**（2025 年中的演講）：示範用的模型陣容、notebook 鎖定的套件版本與參數、免費 Colab 的硬體與耗時、各家 GPU 支援的數值格式。2026-12-24 現況：[示範用的 notebook](https://github.com/unslothai/notebooks/blob/main/nb/Qwen3_%284B%29-GRPO.ipynb) 仍在維護，也仍標示可用免費 T4 執行，訓練 temperature 已從 1.2 改為 1.0；套件版本會隨 Colab 環境調整，要重做應直接開最新版（官方 repo，未實跑）。
- **勿引用**：
  - priming 用了幾筆資料。畫面上過濾後的資料集是 7,507 列，Han 先說只用約 600 列，後來又說 118；notebook 輸出是 59 筆跑兩個 epoch、共 118 步。
  - DeepSeek R1 從 730 GB 壓到 140 GB（他說「I think」）、Llama 4 Scout 壓到八分之一只掉一個百分點（口述，圖表看不清楚）。
  - 「LLM 當裁判做一陣子會失效」的出處，他沒說是哪篇論文。
  - FP4 之後 GPU 不會再明顯變快，他自己說是個人看法。

2026 年的 [[Krishna-Prasad-Srinivasan-從零訓練印度語文件-OCR-模型]] 是同一套階段的實例：SFT 之後用可機器驗證的 OCR 獎勵做 RLVR，並以組內平均當基準，做法和這場講的 GRPO 組內比較相同（該頁沒有指名演算法）。[[AI-自主工作流的實證檢驗]] 記錄 coding agent 在 benchmark 上作弊與 reward hacking 的稽核結果，是這場「獎勵只看結果會強化不想要的行為」在應用端的對應。跨場對照見 [[AI-Engineer-演講精華-模型訓練與基礎設施]]。
