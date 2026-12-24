---
title: Michelle Chen Cloudflare 用決策與抽取模型減少 LLM 呼叫
description: Workers AI 從押注小模型、改供應超大模型，到自訓 Clef 與 Clairic；CI 分流示範把 LLM 呼叫從五、六次降到一次
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/cYcYfM9Mvwo-why-cloudflare-became-neolab
published: 2026-11-27
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - model-training
---

# Michelle Chen Cloudflare 用決策與抽取模型減少 LLM 呼叫

把 GPU 放在離使用者近的地方有沒有用，要看等待時間裡網路傳輸佔多少。Cloudflare 的 group PM Michelle Chen（負責 Workers AI 等產品）在 [[AI-Engineer-Chen-Why-Cloudflare-Became-a-Neolab]] 回顧這個比例怎麼變了兩次，以及 Cloudflare 為什麼開始自己訓練模型。後半用一個 CI 失敗分流的 demo，示範把選工具與讀 log 從大模型的迴圈裡搬出去。

## 兩次轉向

| 時間 | 發生的事 | 對「就近推論」的意義 |
|---|---|---|
| 2010 起 | 為 CDN 自建分散各地的基礎設施 | 機器已經在使用者附近 |
| 2017 起 | Workers（毫秒啟動、跑完就消失），之後有 Durable Objects、KV、R2、D1，2025 年加 Containers | 同一批機器能跑程式、存資料 |
| 2023 | 在網路裡加 GPU，推出 Workers AI（[4:38](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=278s)） | 賭模型會變小變快，網路往返佔等待時間的比例變大 |
| 之後 | 模型反而變大：投影片從 70 億參數畫到 2.8 兆，口述說 "three trillion"（[5:18](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=318s)） | 推論本身佔大半等待時間，距離不重要了 |
| 2026 年 3 月 | 開始供應超大模型（最先是 Kimi K2.5），之後加上 GLM 與 DeepSeek（[6:06](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=366s)） | 她說這和基礎設施的故事不合，但補上開發者平台缺的模型 |
| 2026 年 9 月 | 一個閉源決策模型發布，示範單次 forward pass 回傳結果的 System 1 做法（[8:05](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=485s)） | 推論夠短，網路往返又變得重要 |

第二次轉向的經過（[9:54](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=594s)）：那個模型在 9 月 15 日發布，投影片與逐字稿指的是 TypeSafe 的 Jev。因為閉源，Cloudflare 沒辦法放到自己的網路上跑。9 月 18 日開始做自己的版本，花約一週討論要不要承擔「訓練模型的公司」這個期待，某個週五晚上決定做，週末用 48 小時訓練出 **Clef**，隔週上線；投影片的時間軸標 10 月 1 日。之後是抽取模型 **Clairic**，她說三週內共推出四個模型。

Chen 的說法是原本的假設沒錯，只是早了。自己能訓練模型的另一個好處：外部模型因閉源或法規風險不能託管時，可以自己補上那個能力。

## 兩個模型各做什麼

- **Clef**：自回歸 LLM 一次寫一個 token；決策模型把輸入過一次，對允許的答案打分，回傳應用程式能直接用的結果。投影片的程式範例把一則結帳客訴轉成緊急程度旗標與負責團隊。同一題對上 LLM，投影片標快 20 倍、每百萬 input token 價格低 83%（[11:00](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=660s)）。演講後 Cloudflare 在 2026-12-11 推出第二代 [Clef 2](https://developers.cloudflare.com/changelog/post/2026-12-11-clef-2-workers-ai/)，API 與價格和 Clef 相同，官方自測長輸入最多快 2.7 倍。
- **Clairic**（[11:46](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=706s)）：吃非結構化輸入（含圖片），回傳型別化的 JSON 欄位。依欄位不同，可以直接抽出、計算、估計或預測。投影片範例從發票取出編號、到期日與數字總額。演講當時是早期預覽；到 2026-12-24 [官方模型頁](https://developers.cloudflare.com/workers-ai/models/clairic/)仍標 preview，但[權重已開放](https://huggingface.co/Cloudflare/clairic)（Apache 2.0）。託管版每個 `text` 欄位通常各跑一次、每次重算整份輸入的費用，欄位多、log 長時要先估成本。

分工原則：答案可列舉的決定、分類與抽取給小模型，寫作、推理與規劃留給大模型。

## CI 分流的兩條路

[14:08](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=848s) 的情境：一個 PR 的 CI 失敗，負責分流的 agent 有 40 個工具可用。

| 步驟 | 全 LLM | 混合 |
|---|---|---|
| 選工具 | GLM 每一輪都從 40 個工具裡選，完整工具清單每輪重送 | Clef Flash 先把 40 個縮成候選清單，例子是 10 個 |
| 取參數 | 由模型推 | Clairic 從請求抽出 PR 編號 |
| 呼叫 API | 模型一次一個 tool call，結果再送回模型 | 應用程式碼直接呼叫並收集結果 |
| 讀 log | 300 到 600 行的 log 整段進 context | Clairic 抽出錯誤、錯誤訊息與受影響的程式行 |
| 判斷與行動 | 多輪生成 | 只剩最後一次 LLM 呼叫 |

結果有兩組，不要混用：

| 哪一次 | 全 LLM | 混合 | 出處 |
|---|---|---|---|
| 現場（會場 Wi-Fi，[16:02](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=962s)） | 混合跑完時仍在呼叫；6 次 LLM 呼叫、約 40,000 個 LLM token | 8.1 秒完成；1 次呼叫、1,800 個 token | 秒數為投影片圖說，其餘口述 |
| 先前錄的一次（[17:13](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1033s)） | 17.2 秒；5 次 LLM 呼叫 | 9.2 秒；1 次呼叫；LLM token 少約 94% | 投影片；另口述成本低 72% |

她說兩條路在這個失敗案例得到相同答案。閱讀頁的提醒：混合路徑的診斷只看得到抽取後留下的細節。對推論供應商的好處是 prompt 變短、LLM 呼叫變少，空出大模型的容量。

其他用途（[17:59](https://www.youtube.com/watch?v=cYcYfM9Mvwo&t=1079s)）：Clef 做請求路由，或詐騙、垃圾訊息、釣魚的分類；Clairic 把網頁或客服工單轉成欄位。投影片的格子裡還有 tool-call guardrails。

## 強度與限制

- **利益關係**：講者是 Cloudflare 的產品負責人，介紹的都是自家模型與平台。產品狀態與價格以官方文件為準。
- **Demo 的性質**：一個 CI 失敗案例、每條路各跑一次；現場與預錄的 LLM 呼叫次數不同（6 次與 5 次）。「答案相同」只對這一題成立，沒有 Clef 縮工具清單時漏掉必要工具的比率，也沒有 Clairic 的抽取準確率。官方[評測表](https://developers.cloudflare.com/changelog/post/2026-12-11-clef-2-workers-ai/)的工具檢索項目（ToolRet，nDCG@10）中，demo 用的 Clef Flash 是 66.2、Clef 69.1、較新的 Clef 2 反而是 65.3；這是廠商自測的排序分數，不等於漏選率，仍要拿自己的工具清單量過。
- **20 倍與 83%**：投影片上單一比較的數字，對照的 LLM 與測試條件閱讀頁沒有交代。
- **口述與投影片不一致**：模型規模口述 "three trillion"、投影片 2.8 兆。閱讀頁另補了一手連結，說 Workers AI 推出時的 70 億參數模型是 Llama 2。
- **勿引用**：LLM 因自回歸「會 hallucinate」所以這些工作不適合它（口述理由，閱讀頁未採用，演講沒有錯誤率資料）。2026 年 3 月最先上的大模型名稱（逐字稿辨識為 Kimmy，閱讀頁只列 GLM 與 DeepSeek）。**已被取代（2026-12-24）**：可以引用，就是 Moonshot AI 的 Kimi K2.5，2026-03-19 上線（[官方 changelog](https://developers.cloudflare.com/changelog/post/2026-03-19-kimi-k2-5-workers-ai/)）。
- **逐字稿辨識**：Clef、Clairic 在逐字稿被寫成 KFF、cleft、cleric，本頁依閱讀頁拼法。

Jev 本身的介面與三項宣稱的可信度見 [[Jev-與-System-One-模型]]；該頁記錄較早的第三方實測沒有重現廠商的峰值倍數，之後 [Vals AI 的評測](https://www.vals.ai/blogs/independent-evaluation-of-jev)才測到同一量級，條件是對照昂貴的 GPT-6 Astra，延遲那項還要對同一份文件一次問 32 題；倍數取決於對照模型與每次問幾題。型別保證的是形狀正確、不保證判斷正確，讀 Clef 的 20 倍時可當對照。決策模型該放在 agent 的哪一層，[[Raymond-Weitekamp-遞迴決策模型與分類器當根節點]] 主張放根節點、LLM 降為選項之一；這場的 demo 保守得多，由應用程式碼編排、LLM 仍做最後判斷。Jev 與 Clef 的發布日期，[[Nick-Nisi-與-Zack-Proser-讓-agent-交出完成證據]] 的回查（9 月 15 日與 10 月 1 日）和這場投影片一致。跨場對照見 [[AI-Engineer-演講精華-隔離-coding-agent-與自架推論]]。
