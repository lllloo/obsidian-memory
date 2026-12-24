---
title: Krishna Prasad Srinivasan 從零訓練印度語文件 OCR 模型
description: Sarvam 以區塊級 OCR 加外圍 harness、state-space 語言骨幹與四階段訓練做出 30 億參數文件模型，並用可機器驗證的獎勵做強化學習
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/T72nqdC92PM-from-scratch-sota-training-3b-state-space
published: 2026-09-24
parent: "[[wiki/01.index]]"
tags:
  - model-training
  - evaluation
---

# Krishna Prasad Srinivasan 從零訓練印度語文件 OCR 模型

印度語文的資料大量存在，卻沒有變成機器讀得到的文字。Sarvam 的 Krishna Prasad Srinivasan 在 [[AI-Engineer-Srinivasan-Training-a-3B-State-Space-Vision-Model]] 引用一份語言分布研究：印度語文在 Common Crawl 的占比遠低於 1%（[1:41](https://www.youtube.com/watch?v=T72nqdC92PM&t=101s)）。數位化既是眼前的應用，也是替日後訓練造資料。Sarvam Vision 是一個 30 億參數的 vision-language model，支援英文與 22 種印度官方語言，可在單張 GPU 上跑。

值得帶走的有兩點：版面與閱讀順序交給外圍 harness，小模型只認單一區塊；Srinivasan 認為訓練配方是常見的，優勢在資料引擎與評測。成績都是廠商自測，部分語言輸給其他模型。

難處有三：抽出來的文字要保留文件各部分的邏輯關係；印度文字的可見字形對應複雜的 Unicode 組合，認字需要語言能力；22 種語言大多是低資源，缺標註資料。

## 兩個架構決定

**區塊級 OCR 加 harness**（[3:40](https://www.youtube.com/watch?v=T72nqdC92PM&t=220s)）。2025 年底開工時，多數 OCR 用的 VLM 是整頁輸入。Sarvam 改成外圍 harness 負責版面與閱讀順序兩件事，小模型只辨識單一區塊。Srinivasan 說 2026 年之後發布的模型多半收斂到「harness 加小模型」這個做法（講者說法，未列舉是哪些模型）。

**語言骨幹用 state-space model**（[4:31](https://www.youtube.com/watch?v=T72nqdC92PM&t=271s)）。Transformer 的 attention 讓每個 token 看所有 token，長度 L 的序列有 L × L 次互動。SSM 帶著一個固定大小的狀態逐 token 更新，運算量隨長度線性成長，狀態大小不變。一頁文件可以產生 5,000 到 10,000 個視覺 token，全配對互動在這個長度很貴。代價是 Srinivasan 說的 lossy recall：壓進狀態的資訊會有損失。切成區塊後序列變短，這個代價比較能接受。閱讀頁補充：狀態記憶體固定，不等於訓練或推論的每個環節都是固定記憶體。

## 四階段訓練

[6:08 起](https://www.youtube.com/watch?v=T72nqdC92PM&t=368s)：

| 階段 | 資料 | 目的 |
|---|---|---|
| 純文字預訓練 | 13 兆 token，含英文、印度語文、數學、程式碼 | 先建立語言先驗，影像模糊時知道哪個字合理 |
| Continual pretraining | 3 億組圖文配對 | 讓語言模型學會看像素 |
| Supervised fine-tuning | 1 億筆 OCR 樣本，含表格、公式、手寫 | 專精到英文與 22 種語言的 OCR |
| Reinforcement learning | 可機器驗證的 OCR 獎勵 | 取得監督式微調之後的額外提升 |

Srinivasan 認為這套課程是常見配方，真正的優勢在底下的資料引擎與評測（[7:58](https://www.youtube.com/watch?v=T72nqdC92PM&t=478s)）：多數語言沒有現成標註，團隊建了合成資料與從真實文件產生訓練資料的管線，再依評測表現回頭改進訓練資料。問答中補充訓練資料約 40% 是印度語文，其餘是英文、數學與程式碼。

## 用測試當獎勵，但不能改寫原文

OCR 的正確性多半能自動檢查，所以適合 RLVR（reinforcement learning with verifiable rewards）。迴圈是（[9:45](https://www.youtube.com/watch?v=T72nqdC92PM&t=585s)）：取樣一組輸出、用 unit test 評分、以組內平均當作要超過的基準做強化，然後重複。問答中舉的獎勵類型：character error rate、表格結構、數學公式、特定語言或文法的檢查。Srinivasan 建議 RL 階段用夠複雜的真實文件來設計測試，合成文件則同時用在 SFT 與 RL。

語言先驗有一條界線（[16:25](https://www.youtube.com/watch?v=T72nqdC92PM&t=985s)）：OCR 要的是高保真抽取，原圖裡有錯字，輸出就要保留那個錯字，模型不能隨意更動。翻譯與轉寫因此不是抽取的目標。閱讀頁點出一個張力：文法獎勵要放在這條保真要求之下理解，不能當成修正原文的許可。Srinivasan 也說轉寫產生的資料已經進入 OCR 訓練，品質與用處還沒有定論。

獎勵函式怎麼寫的一般做法見 [[Daniel-Han-從獎勵函式到動態量化的微調工作坊]]；小模型訓練的另一組經驗見 [[Maxime-Labonne-訓練邊緣小模型的參數預算與-doom-loop]]。兩場談的都是一般微調，不是 OCR。

## 成績與部署

- **英文**：發布時在兩個全球英文文件 benchmark 上取得當時最高分，Srinivasan 承認之後發布的模型已經把分數往前推（[9:58](https://www.youtube.com/watch?v=T72nqdC92PM&t=598s)）。**已被取代（2026-12-24）**：[Sarvam 自己的發布文圖表](https://www.sarvam.ai/blogs/sarvam-vision)只有一項第一。olmOCR-Bench 英文子集 84.3 最高；OmniDocBench V1.5 英文子集 93.28，輸給 PaddleOCR VL 1.5 的 94.37（廠商自測）。
- **印度語文**：自述在 22 種語言上持續領先 frontier 模型。**已被取代（2026-12-24）**：後來推出的 [Sarvam Vision 2.1](https://www.sarvam.ai/blogs/sarvam-vision-2-1) 自報整體準確率 87.39%（次高 Bodhan Indic-OCR 84.94%），但 Santhali、Bodo 輸給 Bodhan，Odia 輸給 Gemini 3.6 Flash，處理這些語言要另外比較。
- **印度語文 benchmark**：涵蓋 22 種語言、1800 年代到現代的文件，含散文、詩、表格與財務文件。錄影時尚未釋出，現在已以 Apache-2.0 [公開在 Hugging Face](https://huggingface.co/datasets/sarvamai/indic-ocr-bench)，6,909 筆區塊級樣本，可以自己重跑。
- **產品**：模型接在一個 human-in-the-loop 的文件工作台上，提供信心分數、區塊級 grounding 與 agentic proofreading。
- **規模**：保險、銀行、政府與歷史保存機構正用它數位化超過 3,500 萬頁（[11:23](https://www.youtube.com/watch?v=T72nqdC92PM&t=683s)）。閱讀頁註明這是進行中的工作規模，不是已完成頁數。
- **部署**：政府單位要能控制文件送到哪裡、何時被使用，on-prem 是這項要求的具體選項。各邦的部署已開始回收使用回饋，拿回饋訓練是下一步。

## 強度與限制

講者是 Sarvam 員工，全場介紹自家模型。「贏過大 100 倍的模型」「22 種語言領先 frontier 模型」都是自報、限於文件任務，演講時沒有公開的評測資料可查；印度語文 benchmark 後來已釋出（見上），但成績仍是出題廠商自測，沒查到第三方重跑結果。四階段的資料量是講者陳述。區塊級設計把版面與閱讀順序的錯誤移到 harness，harness 的準確率這場沒有數字。價格只說「極具競爭力」，沒有金額（見[官方價目](https://docs.sarvam.ai/api/getting-started/pricing)）。問答中「22 種語言的能力讓英文也變好，且適用任何低資源語言」是口頭說法，沒有附數據。

**勿引用**：「發布時在兩個英文 benchmark 都拿最高分」，實際只有 olmOCR-Bench 一項（見上）。Srinivasan 口述的 84.3 與 93.2 就是上面兩個英文子集的分數（2026-12-24 確認出處），逐字稿把 benchmark 名稱記得不清楚，閱讀頁也沒有採用。要用這兩個數字得帶三個條件：講者說已被後來的模型超過；2.1 版改了題組，分數不能和初版相減；Sarvam 在 2.1 發布文也說這兩個 benchmark 可能已飽和，選型宜改看自己的文件。

同批的 [[Jerry-Liu-先快速解析再挑頁做視覺檢查]] 從解析服務的角度講同一個問題，同樣把版面處理和辨識拆開、同樣提供信心分數與 grounding，可對照兩邊各自承認的限制。vault 內目前沒有其他談 OCR 模型訓練的頁面。跨場對照見 [[AI-Engineer-演講精華-領域規則與文件脈絡]]。
