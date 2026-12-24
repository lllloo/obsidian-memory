---
title: AI Engineer 演講精華：模型訓練與基礎設施
description: 綜合 2025 至 2026 年五場主題分散的演講，分述叢集網路、RL 微調與量化、模型回顧、邊緣小模型與 DeepMind 研究，再列出確實重疊之處
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://www.youtube.com/@aiDotEngineer/videos
parent: "[[wiki/01.index]]"
tags:
  - model-training
  - evaluation
---

# AI Engineer 演講精華：模型訓練與基礎設施

這五場是頻道上談模型本身與底層設施的熱門演講，跨三個場次：2025 年 6 月的 World's Fair（Willison、Han）、2026 年 4 月的 Europe（Labonne、Hadsell）、2026 年 6 月底的 World's Fair（Ousterhout）。主題並不一致：一場講叢集網路，兩場講怎麼訓練與壓縮模型，一場是年中的模型回顧，一場是研究機構的方向導覽。本頁先照實列出各場回答什麼，再整理真的有交集的地方。2025 年兩場提到的模型、價格與工具設定都是當時的狀態。跨場判讀是本頁推論，未經實測。

三個重點：

- **訓練**：RL 練不起來，要查獎勵函式抓不抓得到答案，也要回查 SFT 資料；想要的行為要寫進訓練訊號，不留到輸出之後再補救。
- **裁判**：用模型評模型時，結果越會被反覆最佳化，越需要一個不經過模型的檢查並行。
- **數字**：各場的漂亮數字都有條件，引用前先看「每個數字的適用範圍」那張表。

| 場次 | 主要問題 | 留下的可檢查材料或做法 |
|---|---|---|
| [[John-Ousterhout-用-Homa-降低短訊息的尾延遲]]（2026） | 推論叢集裡小訊息的尾延遲為什麼會讓 GPU 空等 | incast、傳送端壅塞控制、byte stream 三個成因；Homa 的三個機制；一張對 TCP 的 P99 benchmark |
| [[Daniel-Han-從獎勵函式到動態量化的微調工作坊]]（2025） | 用 RL 微調開放模型，實際要寫什麼、看什麼 | PPO 與 GRPO 對照、notebook 的獎勵函式計分表、取樣參數、依層選精度的量化 |
| [[Simon-Willison-2025-上半年的-LLM-與鵜鶘基準]]（2025） | 半年 30 個模型發布，怎麼自己判斷哪個好 | 鵜鶘 SVG 題、兩兩對戰加 LLM 裁判的排名流程、lethal trifecta |
| [[Maxime-Labonne-訓練邊緣小模型的參數預算與-doom-loop]]（2026） | 手機與車用的小模型該怎麼設計與訓練 | embedding 佔比、在目標硬體選 operator、DPO 配對的產生方式、各階段的 doom loop 比例 |
| [[Raia-Hadsell-DeepMind-語言模型以外的三個研究方向]]（2026） | 語言模型之外，DeepMind 在押哪些問題 | Gemini Embedding 2 與 MRL、GraphCast 到 FGN、Genie 3 的折返記憶測試 |

交集最多的是 Han 與 Labonne（同一套訓練階段，相隔一年），其次是 Willison 與這兩場（本機模型、LLM 當裁判）。Ousterhout 的主題自成一格：他明說訓練仍以大量傳輸為主，他談的是推論與 agentic 負載的網路。Hadsell 則是三個獨立領域的導覽。

## 同一張訓練階段圖，相隔一年

Han（2025）與 Labonne（2026）畫的階段相同：pre-training 與 mid-training、supervised fine-tuning、preference alignment、用可驗證獎勵的 RL。既有頁 [[Krishna-Prasad-Srinivasan-從零訓練印度語文件-OCR-模型]] 的四階段也是這個順序。兩場之間還有一個直接的連結：Han 的投影片引用了 Labonne 製作的開源與閉源模型 MMLU 對照圖。

| 題目 | Han（2025） | Labonne（2026） |
|---|---|---|
| RL 之前要不要 SFT | 直接從 base model 做 RL 會長時間停在零獎勵；用 instruct 模型或先做少量 SFT priming | 小模型對 cold-start 的 SFT 資料敏感；RL 練不起來時回頭補 SFT 資料再試 |
| RL 在多小的模型有效 | 示範用 4B 的 base model，在免費 Colab 跑 100 步 | 自述在很小的尺寸也非常有效，要多環境、多任務才泛化 |
| 重複或亂寫的輸出 | 只獎勵最終答案，會把亂寫的推理過程一起強化 | 沒有最終答案就沒有正獎勵，再加 n-gram 重複懲罰；另在 DPO 把迴圈答案放到 rejected 那一邊 |
| 訓練 token 量 | 投影片列 Gemma 3 27B 用 14 兆、Llama 4 Scout 用 30 兆 token；後者與 Meta [model card](https://github.com/meta-llama/llama-models/blob/main/models/llama4/MODEL_CARD.md) 的約 40 兆不符，引用以 model card 為準 | 350M 的模型用 28 兆，並引用新的 scaling law 說還不夠 |

本頁推論：Labonne 的做法可以讀成 Han 那套通則在小尺寸上的細化。Han 說零獎勵多半是獎勵函式寫壞或缺 priming，Labonne 把回查 SFT 資料變成固定動作；Han 提醒獎勵只看結果的副作用，Labonne 給了一個量得到的例子，LFM2.5-1.2B-Thinking 的 doom loop 比例在 SFT 後幾乎沒變、DPO 後降到 4.32%、RL 後 0.36%。

最後一列的對照則顯示 token 預算的走向：Han 引用的 27B 模型用 14 兆 token，一年後 Labonne 把兩倍的量用在參數少數十倍的模型上。兩場的數字各來自自家實驗，沒有共同的評測。

Hadsell 的 FGN 是同一個想法在另一個領域的例子：把氣旋的路徑與風速直接放進訓練目標，取代「先預報天氣、再外掛偵測器」。三場共同的做法是把想要的行為寫進訓練訊號，不留到輸出之後再補救。這是本頁的歸納。

## 讓模型評模型的三種用法

| 講者 | 被評的東西 | 裁判 | 講者自己提的限制 |
|---|---|---|---|
| Willison | 各模型畫的鵜鶘，560 組兩兩對戰（口述約 500） | GPT-4.1 Mini，回傳左或右加理由 | 省錢用了便宜模型，該換更好的再跑 |
| Han | RL 的獎勵（例如摘要好不好） | LLM as a judge | 他說有論文顯示做一陣子後會失效，未指明是哪篇 |
| Labonne | 同一個 prompt 的六個 rollout | LLM jury，取最高與最低分組成 DPO 配對；候選中出現迴圈時，直接拿迴圈答案當 rejected，不看分數（見表後） | 沒有談 |

三場的風險不同：Willison 的裁判只影響一張排行榜，Han 與 Labonne 的裁判會進到權重裡。本頁推論：裁判的判斷越是會被反覆最佳化，越需要一個不經過模型的檢查並行。

兩位訓練端的講者都沒有只靠裁判：

- Han 優先用能直接驗證的獎勵函式。
- Labonne 在 RL 階段改用可驗證獎勵。DPO 階段遇到迴圈答案也不看 jury 的分數，這條規則演講沒講，出自 Liquid 的模型發表文（開發者一手，沒交代怎麼偵測迴圈；出處見 [[Maxime-Labonne-訓練邊緣小模型的參數預算與-doom-loop]]）。

裁判偏誤的既有證據見 [[LLM-as-judge-知識庫頁面評分]]。

## 把大模型壓小，或從小的開始設計

- **Willison（2025）** 從使用者端看：廠商宣稱 405B、70B、24B 三級能力相同，他的筆電因此跑得動堪用的模型；代價是記憶體被佔滿、電池很快耗盡。Llama 4 則大到消費級硬體跑不動。
- **Han（2025）** 提供壓的方法：逐層看量化誤差，敏感的層留高精度，其餘壓低。他舉的例子包括把同一時期的大型開放模型壓成低位元版本。
- **Labonne（2026）** 反對把小模型當縮小版：他認為蒸餾帶來過大的 embedding，縮小版在 reasoning 模式下也容易 doom loop。他的做法是在目標硬體上選 operator、把能力收窄到資料抽取與工具使用。

這三場談的尺寸不同（Willison 的本機模型是 24B 到 70B，Labonne 的是 3B 以下），所以算不上互相否定。本頁推論：兩條路對應不同的硬體預算。筆電與工作站上，壓縮既有的大模型可行；到手機與車用，Labonne 認為要從架構與訓練配方重做。

三位講者都把工具當成補模型不足的方式。Willison 說當時最有力的技巧是推理中反覆搜尋；Labonne 用 web search 補小模型的知識容量；Hadsell 把檢索用的 embedding 稱為生成的搭檔。Willison 同時提醒了代價：工具一多，私有資料、惡意指令與外送管道容易湊齊。

## 每個數字的適用範圍

五場的官方閱讀頁都替講者的數字加了條件，這是這批材料最一致的地方：

| 場次 | 講者的說法 | 閱讀頁或講者自己補的條件 |
|---|---|---|
| Ousterhout | 短訊息 P99 快約 13 倍 | 單一 workload、只比 TCP；不等於應用端到端快 13 倍 |
| Han | 訓練後模型會推理 √101 | 一次 100 步的執行；輸出裡兩個數值不一致；投影片的 Z score 算例有錯 |
| Willison | Gemini 2.5 Pro 的鵜鶘排第一 | 一題、一個裁判、一輪；口述的 30 隻與 500 組是約數，以[註解稿](https://simonwillison.net/2025/Jun/6/six-months-in-llms/)的 34 個模型、560 場為準 |
| Labonne | LFM 的 prefill、decode 最快 | 對照模型大小不同；doom loop 的偵測方法未交代 |
| Hadsell | GenCast 97% 較準、八分鐘出預報 | 是 1,320 個評估目標中的 97.2%；八分鐘是單一 ensemble 成員 |

Ousterhout 與 Labonne 還有一個共同的動作：先在自己的環境量，再決定架構。前者要聽眾先確認短訊息延遲是否真的卡住 throughput，後者把候選 operator 放到目標裝置上量。Willison 對 leaderboard 的不信任是同一個態度用在選模型上：拿自己的題目在不同價位的模型上跑。

## 可以拿來用的做法順序

1. **先量再改**：選模型時用自己的題目跨價位比（Willison）；叢集效能先看短訊息的 P99 而非平均（Ousterhout）；邊緣部署在目標硬體上量（Labonne）。
2. **微調從會對話的模型開始**：用 instruct checkpoint，或先做一小輪 SFT 讓模型產得出獎勵函式認得的格式（Han）；RL 沒進展先回查 SFT 資料（Labonne）。
3. **先測獎勵函式本身**：確認抽取答案的 regex 抓得到；格式分與正確分分開看；沒有最終答案不給正分（Han、Labonne）。
4. **取樣保持多樣**：RL 的 rollout 不用 temperature 0（Han 示範 1.2 配 min_p 0.1）；要暴露迴圈這類失敗時，另外加一條 temperature 0 的 rollout 當反例來源，並先偵測迴圈，有迴圈就直接當 rejected，不要等 jury 給低分（Labonne 與 Liquid 的發表文）。
5. **量化先看逐層誤差**：敏感層留高精度，不要整個模型一律 4-bit（Han）。
6. **檢索分兩段**：用 MRL 向量的前段粗篩、完整向量重排，shortlist 大小自己調（Hadsell 與閱讀頁的示意程式）。
7. **接工具前檢查三要素**：私有資料、不可信內容、對外管道是否同時存在（Willison）。
8. **引用數字前回查發布文**：口述與公告有落差的例子見 Hadsell 頁的兩張表。

這是本頁依五場整理的順序，未經實測。

## 相鄰主題

Willison 一年後的版本是 [[Simon-Willison-2026-LLM-三個轉折點]]：鵜鶘題被實驗室追上、「工具加推理」擴大成給目標就能長跑，逐項對照寫在他 2025 年那頁。推論放在哪裡跑、延遲與成本怎麼算，見 [[AI-Engineer-演講精華-隔離-coding-agent-與自架推論]]，其中的自架案例處理的是 Ousterhout 沒談的服務層。

同批其他綜合頁：embedding 與檢索在 RAG 流程裡的位置見 [[AI-Engineer-演講精華-RAG-與文件處理的演進]]；Willison 說 MCP 的熱度其實來自工具變好用，MCP 之後的發展見 [[AI-Engineer-演講精華-MCP-與-agent-平台]]；agent 的評估方法見 [[AI-Engineer-演講精華-agent-的建構原則與評估]]。
