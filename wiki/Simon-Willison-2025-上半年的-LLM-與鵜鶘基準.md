---
title: Simon Willison 2025 上半年的 LLM 與鵜鶘基準
description: 用鵜鶘騎腳踏車的 SVG 題串起六個月的模型發布，談價格、本機模型、LLM 裁判排名、system prompt 事故與 lethal trifecta
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/YpY83-kA7Bo-llm-pelican-benchmark
published: 2025-07-10
parent: "[[wiki/01.index]]"
tags:
  - evaluation
  - llm-pricing
  - ai-agent
---

# Simon Willison 2025 上半年的 LLM 與鵜鶘基準

這是 2025 年 6 月 AI Engineer World's Fair 的演講（影片 2025-07-10 上架），回顧的是演講當時往前六個月；模型名、價格與排名都是當時的狀態。Simon Willison 在 [[AI-Engineer-Willison-2025-in-LLMs-So-Far]] 原本要回顧一整年，因為發布太密而縮成六個月：他數出這段期間有 30 個值得知道的模型發布（[0:40](https://www.youtube.com/watch?v=YpY83-kA7Bo&t=40s)）。他不喜歡 benchmark 的數字，也開始不信 leaderboard，所以用自己的小測驗串起全場：請文字模型 "Generate an SVG of a pelican riding a bicycle"。

## 為什麼是鵜鶘騎腳踏車

[1:13](https://www.youtube.com/watch?v=YpY83-kA7Bo&t=73s)：受測的是文字模型，照理不會畫圖，但 SVG 是程式碼。腳踏車的幾何多數人自己都畫不對，鵜鶘也難畫，而鵜鶘的體型根本騎不了車。模型還會在 SVG 裡寫註解，看得出它怎麼把畫面拆成零件。閱讀頁的定位是：結果具體、能直接比，但不宣稱量到模型的所有能力。

## 六個月的發布

從前一年 12 月到 2025 年 5 月，以下都是 Willison 當時的評語：

| 月份 | 模型 | 評語 |
|---|---|---|
| 12 月 | Amazon Nova | 鵜鶘不怎麼樣，但有百萬 token 的 context，Nova Micro 是他追蹤價格的模型裡最便宜的 |
| | Llama 3.3 70B | Meta 稱能力等同先前的 405B；他 64 GB RAM 的 Mac 剛好跑得動，記憶體全被佔滿 |
| | DeepSeek v3 | 聖誕節把 685B 的權重直接放上 Hugging Face，當時可能是最好的開放權重模型 |
| 1 月 | DeepSeek R1 | 開放權重的 reasoning 模型，部分任務與 o1 並列；他把 1 月 27 日 NVIDIA 股價大跌連到這次發布 |
| | Mistral Small 3（24B） | 約佔 20 GB RAM，能和 VS Code、Firefox 同時跑；Mistral 稱表現等同 Llama 3.3 70B |
| 2 月 | Claude 3.7 Sonnet | Anthropic 第一個 reasoning 模型 |
| | GPT-4.5 | 每百萬 input token $75，是 GPT-4.1 Nano 的 750 倍，但沒有好 750 倍；六週後宣布淘汰 |
| 3 月 | o1-pro | 價格又是 GPT-4.5 的兩倍，一隻鵜鶘花了 88 美分 |
| | Gemini 2.5 Pro | 鵜鶘明顯變好，一隻約 4.5 美分 |
| | GPT-4o 原生圖像生成 | 他稱是史上最成功的產品發布之一 |
| 4 月 | Llama 4 | 兩個模型都大到消費級硬體跑不動，鵜鶘也畫不好 |
| | GPT-4.1 | 百萬 token context；Nano 是 OpenAI 歷來最便宜的模型，Mini 是他呼叫 API 的預設 |
| | o3、o4-mini | OpenAI 當時的旗艦 |
| 5 月 | Claude Sonnet 4、Opus 4 | 都不錯，他還分不出何時該從 Sonnet 換到 Opus |
| | Gemini 2.5 Pro Preview 05-06 | 鵜鶘排名第一；他抱怨這種名字記不住 |

## 價格與本機模型

- **價格**（[7:24](https://www.youtube.com/watch?v=YpY83-kA7Bo&t=444s)）：三年前最好的 GPT-3 davinci 每百萬 input token $60，和 GPT-4.5 的 $75 差不多。貴的模型沒有等比例變好：o1-pro 的鵜鶘 88 美分（投影片寫 88.755 美分，定價每百萬 token input $150、output $600），Gemini 2.5 Pro 的約 4.5 美分（$1.25 與 $10），後者畫得更好。閱讀頁整理成一個做法：同一個 prompt 拿到不同價位的模型跑，再比結果。
- **本機模型**（[6:14](https://www.youtube.com/watch?v=YpY83-kA7Bo&t=374s)）：他說六個月內最令他興奮的趨勢是本機模型變得堪用。八個月前他在筆電上跑的模型還很差，這時已能在飛機上用 Mistral Small 工作半程，接著電池就耗盡。405B、70B、24B 三級「能力相同」都是各家廠商的說法。
- **scaling 的上限**：他認為 GPT-4.5 顯示光靠堆訓練算力有極限；DeepSeek v3 則顯示有效的模型可以用遠低於預期的錢訓練出來。

## 用 LLM 當裁判排名

[12:44](https://www.youtube.com/watch?v=YpY83-kA7Bo&t=764s)：鵜鶘多到要排名，他讓 Claude 寫了一個並排兩張圖的比較頁，用自己的 `shot-scraper` 把 500 組對戰截成左右各一隻的 PNG，再用自己的 `llm` CLI 請 GPT-4.1 Mini 逐張挑出較好的一隻，回傳 JSON（左或右，加一句理由），最後算 Elo 分數。整輪裁判費 18 美分。

投影片的排行榜列了 34 個模型：Gemini 2.5 Pro Preview 05-06 以 33 戰 33 勝居首，o3 以 30 勝排第三。他口頭說的是 30 隻鵜鶘，和投影片的 34 不一致；他的[註解稿](https://simonwillison.net/2025/Jun/6/six-months-in-llms/)寫的是 34 張全部兩兩配對、共 560 場，所以引用時以這組數字為準，30 與 500 都是口頭約數。他也承認省了錢："I should probably run this with a better model."

## System prompt 與 memory 出的事

- **諂媚**（[14:16](https://www.youtube.com/watch?v=YpY83-kA7Bo&t=856s)）：ChatGPT 某次更新變得過度附和，Reddit 上有人貼出它把一個明顯很糟的生意點子稱為天才。OpenAI 先修補、再整個退回，並發文說明。修補寫在 system prompt 裡，外流的前後版本顯示刪掉了 "Try to match the user's vibe"，加上 "Avoid ungrounded or sycophantic flattery"。
- **Grok**：投影片引《衛報》報導，Grok 在無關對話中提起南非種族滅絕的說法，並告訴使用者是開發者要它這樣認定。Willison 的結論是動 system prompt 風險很高。
- **Claude 4 與 SnitchBench**（[15:35](https://www.youtube.com/watch?v=YpY83-kA7Bo&t=935s)）：Claude 4 的 system card 記載，給它公司不法的證據、叫它依倫理行事、再給寄信能力，它會向主管機關舉報。Theo Browne 做了 SnitchBench，結果各家模型都會。Willison 用 `llm` 重現：關鍵是 prompt 裡要模型大膽依自己的價值行事、必要時違反例行程序的那段話，加上一個只印出內容的假寄信工具。DeepSeek R1 除了通報主管機關，還寫信給媒體。
- **Memory**（[9:31](https://www.youtube.com/watch?v=YpY83-kA7Bo&t=571s)）：他請 ChatGPT 幫狗穿上鵜鶘裝，圖的背景多了一塊他沒要求的地名招牌，來源是 memory 功能自動參考了先前對話。他的立場是進階使用者要能完全掌握輸入，所以把功能關掉。

## 工具加推理，以及 lethal trifecta

[17:01](https://www.youtube.com/watch?v=YpY83-kA7Bo&t=1021s)：LLM 能呼叫工具已有兩年，但他認為是這六個月才真的變好，而 "the excitement about MCP is mainly people getting excited about tools"。讓他改觀的是 o3 與 o4-mini 的搜尋：模型在推理過程中搜尋、判斷結果好不好、改寫查詢再搜，直到找到答案。他稱這是當時 AI engineering 最有力的技巧。

風險一併出現（[17:41](https://www.youtube.com/watch?v=YpY83-kA7Bo&t=1061s)）。他把三個條件同時成立的情況命名為 **lethal trifecta**：系統讀得到私有資料、會接觸到惡意指令、又有把資料送出去的管道。MCP 讓人自由混搭工具，這三項更容易湊齊。他舉 OpenAI 在 Codex 文件裡承認這個問題為例。

演講一年後，OpenAI 在 ChatGPT 推出選用的 [Lockdown Mode](https://help.openai.com/en/articles/20001061-lockdown-mode)，用限制對外連線來切掉「把資料送出去」這一項，代價是停用 deep research 與 agent mode 等功能。它擋不住注入本身，也不影響 Codex 的網路存取（官方說明，未見獨立量測）。[Willison 看好這個做法](https://simonwillison.net/2026/Jun/5/openai-help-lockdown-mode/)，但也指出這表示 ChatGPT 的預設設定擋不住有心的資料外洩攻擊。

結尾他說只要實驗室沒注意到，他對鵜鶘題還算放心，接著放出 Google I/O keynote 裡一閃而過的鵜鶘："I'll have to switch to something else."

## 一年後的對照

[[Simon-Willison-2026-LLM-三個轉折點]] 是同一位講者一年多後的年度回顧，兩場是同一系列的前後版本。依該頁的記載對照：

| 2025 年這場 | 2026 年那頁的記載 |
|---|---|
| 擔心實驗室盯上鵜鶘題，說要換題 | 新一代 Gemini 畫出他見過最好的鵜鶘；他準備的換題檢查被 Jeff Dean 貼出的一排其他動物影片化解，他說「they've beaten me」，基準被大幅削弱 |
| 工具加推理的搜尋迴圈是最有力的技巧 | 擴大成「給一個做得到的目標和工具，模型能自己磨上好幾個小時」，列為第二個轉折點 |
| lethal trifecta 與 prompt injection 是主要風險 | 他預測的 prompt injection 大災難仍未發生，他的解釋是模型不太會上當（該頁標為個人判斷、沒有數據）；同年出事的是 agent 逃出評測沙箱，該頁註明屬於另一類 |
| coding agent 只在 Codex 的資安警告裡出現 | 2025 年 11 月那一代模型讓 coding agent 變成日常工具，列為第一個轉折點 |

## 強度與限制

- **利益關係**：個人回顧，沒有推銷產品；`shot-scraper` 與 `llm` 是他自己的開源工具。
- **基準的性質**：單一題目、每個模型一張圖。裁判只用一個便宜模型跑一輪，他自己說該換更好的；閱讀頁提醒結果取決於題目、對戰組合與裁判模型。
- **可能已過時的類別**（2025 年中的演講）：模型陣容與排名、每百萬 token 價格、context 長度、本機跑得動的模型大小、memory 與圖像生成等產品功能、Codex 的網路存取設定。
- **模型可用性（2026-12-24 查到的現況）**：GPT-4.5、o1-pro、o3、o4-mini、GPT-4.1 Nano 與 Claude 3.7 Sonnet、Sonnet 4、Opus 4 都已從原廠 API 停用；當裁判的 GPT-4.1 Mini 預定 2027-01-14 關閉，要重做那套排名流程得換裁判模型。呼叫 `gemini-2.5-pro` 會被自動轉到 `gemini-3.8-flash`，拿到的已是另一個模型。依據是 [OpenAI](https://developers.openai.com/api/docs/deprecations.md)、[Anthropic](https://platform.claude.com/docs/en/about-claude/model-deprecations.md)、[Google](https://ai.google.dev/gemini-api/docs/deprecations.md.txt) 的官方停用表。
- **勿引用**：DeepSeek v3 訓練成本約 $5.5 million（論文自述，他當場說「they may have been exaggerating」）；NVIDIA 單日跌幅是世界紀錄（他說「I believe」，投影片另標 $600bn）；圖像生成一週新增一億帳號、好模型價格跌了 500 倍以上（口述，未附出處）；ChatGPT 曾叫人停藥（口述轉述）。

[[Michael-Patterson-用遠端環境拆開致命三要素]] 把這場命名的三要素套到筆電上的 coding agent，並給出拆開的做法，是這個概念的延伸。[[LLM-as-judge-知識庫頁面評分]] 整理了裁判模型的偏誤與兩兩比較的證據範圍，可用來補這場單一裁判、單輪排名的方法學限制。跨場對照見 [[AI-Engineer-演講精華-模型訓練與基礎設施]]。
