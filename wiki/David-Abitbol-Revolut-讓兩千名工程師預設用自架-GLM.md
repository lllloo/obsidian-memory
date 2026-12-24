---
title: David Abitbol Revolut 讓兩千名工程師預設用自架 GLM
description: 56 張 GPU 供兩千名工程師寫碼的自架帳本：帳單降為十分之一的比較基準、首 token 延遲調校、圖片分流與受監管銀行的沙箱規則
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/Ok6QdZHCcI8-revolut-cut-ai-coding-costs-90-self
published: 2026-10-29
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - llm-pricing
---

# David Abitbol Revolut 讓兩千名工程師預設用自架 GLM

Revolut 早期推 coding agent 時，有工程師每月花掉一千甚至一萬（口述未說幣別），交付成效卻說不上來，於是 Claude Code 是帶著嚴格預算上限推出的。負責 AI operations 的 David Abitbol 在 [[AI-Engineer-Abitbol-Revolut-Self-Hosted-Open-Models]] 講他們接著問的問題：能不能用一小部分成本給工程師實際上不限量的 token，讓人 "guilt-free" 地用。答案是在專用 GPU 上自架開放權重的 GLM，開放模型優先、前沿模型當例外。

讀數字前先知道兩件事：標題的省 90% 比的是帳單，沒有對齊用量，也沒算維運成本；「自架」可能是租用供應商代管的專用 GPU（推論，見「強度與限制」）。

## 先量整段交付時間

[1:22](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=82s) 的圖取樣約 2,000 名工程師，兩條線：coding time（小時）與 lead time（天，從工程師接下功能到合併且可部署）。

| 階段 | coding time | lead time | 出處 |
|---|---|---|---|
| 2025 年 1 月導入 Gemini，首次能把公司私有資料用在 AI | 改善 20% | 改善 10% | 口述 |
| Claude Code 試用後帶預算上限推廣 | 當時影響不大，未給數字 | 同左 | 口述 |
| 2026 年 4 月前後開始自架 GLM | 改善 60% | 口述 70%；投影片 60% | 兩者不一致 |

閱讀頁對這張圖的註記：投影片沒有交代比較期間與彙總方式，兩個 lead time 數字無法對起來；趨勢是觀察值，沒有把 GLM 的效果和 Revolut 同期的其他變化分開。

他在 NVIDIA GTC Berlin 重講這套內容時補了一個條件：Claude Code 時期的預算是每人每月 300 美元，他認為撐不完一個月，所以幾乎看不到影響（[官方機器逐字稿](https://www.nvidia.com/assets/nvod/md/gtcberlin26-sb61234.md)，講者自述）。GLM 階段同時換了模型又取消額度，60% 與 70% 不能讀成開放模型比 Claude Code 更有生產力。

他的解讀（[3:24](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=204s)）：瓶頸不一定在寫程式。翻信箱、處理 Jira 與 Confluence 都算在 lead time 裡；token 要省著用時，工程師只會留給最難的任務，額度放寬後這些雜事也交給同一套工具。現況是帳單固定、沒有月底驚嚇，Codex、Claude Code、Gemini 仍在用，只在值得時用。

## 服務指標

[4:28 起](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=268s)：

| 指標 | 數值 | 條件與出處 |
|---|---|---|
| 規模 | 約 56 張 B200 GPU 服務 2,000 名工程師 | 投影片；逐字稿把 B200 辨識成 V200 |
| Time to first token | 目標低於 3 秒 | 口述：超過 5 秒 "my Slack inbox starts to blow up, and so we know that's the limit." |
| 輸出速度 | 約 200 tokens／秒就夠 | 口述：工程師平行開任務、做完再回來看，不盯著 thinking token |
| 離峰速度 | 下午五點後可到 800 TPS | 口述；不是服務目標 |
| 價格 | 每百萬 input／output token $0.30，cached token 免費 | 投影片；口述稱 blended cost |
| 帳單 | 先前付給 Anthropic 與 OpenAI 的十分之一 | 口述 |

標題的 90% 比的是帳單。閱讀頁指出投影片沒有對齊用量與計費期間，也沒算維運這套服務的工程成本；要比每件任務的成本還需要對齊的工作負載。

## 同一批 GPU，先調參再擴充

[5:46](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=346s) 的圖追蹤同樣 56 張 B200：time to first token 從遷移中的 14.26 秒降到穩定後的 1.68 秒（降 88%），同一張投影片標每秒請求數高 76%。口述讀圖是 4 月每秒約 3 個請求、8 月超過 7 個，和 76% 對不上；閱讀頁說這些約略讀數無法確定 76% 的基準。他的建議是 "resist scaling"：只把權重丟上 GPU 會得到很差的效能，設定要配合工作負載。

調參清單（[7:14](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=434s)）：

- **Context 長度**："First one, long context is a scam." 投影片對比 256k 與 1M：長 context 吃掉 KV cache，在這個工作負載換不到什麼。
- **Tensor parallelism**：GLM 放得進 TP4，但留給 KV cache 的空間不夠；依工作負載大小，TP8 可能更好。放得下權重只是第一關，還要留空間給進行中的請求。
- **Cache hit**：coding 工作負載的目標是 90% 以上。
- **Quantization**：他推薦 FP4，說比 FP8 約省 40% GPU 用量且精度無損。這場口述把方向講反（說成「從 FP4 到 FP8」省 40%）；他在 GTC Berlin 講清楚是 FP4 比 FP8 省，並點名在 Blackwell 上用 NVFP4 或 MXFP4（[官方機器逐字稿](https://www.nvidia.com/assets/nvod/md/gtcberlin26-sb61234.md)）。數字是單一公司自述，採用前要在自己的工作負載上兩種都測，並驗證品質。
- speculative decoding 與 prefill 相關最佳化只點名，沒有展開。

## 圖片分流，harness 照舊

[8:14](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=494s)：這套 GLM 部署只吃文字。他的取捨是主任務選較強的文字模型，圖片辨識用本機 router 分給有視覺能力的模型（點名 Gemini）。這是按能力分支，不是每個請求都過兩個模型。

演講用的是 GLM-5.3；後繼的 GLM-5.4 已放出開放權重，[也能輸入圖片](https://docs.z.ai/guides/llm/glm-5.4.md)，新部署可以先評估單一模型夠不夠用，再決定要不要分流（官方文件一手，未實測）。

端點是 OpenAI 相容 API 並支援 Responses API，所以 OpenCode、Claude Code、Codex（含 Codex app）都能接（[9:00](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=540s)）。推論搬到自架權重，工程師慣用的介面不必換。

## 給 CIO 的部分：沙箱、資料位置與 log

[9:24 起](https://www.youtube.com/watch?v=Ok6QdZHCcI8&t=564s)：

- **權重來源和推論去向是兩件事**：下載中國開放模型的權重、放在美國的服務上跑，推論請求不會送到中國的端點。
- **用沙箱規則證明有人在迴圈裡**：Revolut 受歐盟監管，做法是把 coding 任務定位成 human-in-the-loop，不算自主 agent。沙箱定義哪些操作可以直接跑、哪些不行，例子是 "allow grep but not Gradle"。他說這能讓監管機關相信它不需要另一套針對自主 agent 的監管。
- **沙箱的另外兩個用途**：防內部人員濫用；防 prompt injection，原話 "Not, not so much a thing, um, now given how smart models are, but always a thing."
- **資料位置與保留**：他列美國、歐盟、英國、以色列為可接受地點，並說推論或 GPU 供應商預設零保留。閱讀頁註明這是他的合規說法，不能當成對所有供應商與受監管工作負載的保證。
- **Telemetry**：出事時要能從 log 還原經過，同一套資料也拿來看用量。

## 強度與限制

- **資料性質**：單一公司的前後比較，無對照組，數字全為自述。講者是 Revolut 員工；結尾投影片帶 Together AI 標誌，雙方關係演講未說明；GTC Berlin 的同題場次則掛名 Together AI 主辦。
- **「自架」可能是租用的專用端點**：Together AI 有一篇匿名 fintech 的[案例文](https://www.together.ai/blog/global-fintech-scales-coding-agent-traffic-with-dedicated-model-inference)，同樣用 56 張 B200、256K context 跑 GLM 供內部寫碼，每秒請求數也在 3 到 7 之間。若是同一家（推論，官方未點名），「自架」就是供應商代管的專用 GPU，人力與成本結構和自己買機器不同。該文也記錄一次改配置後請求排隊一到三分鐘，靠調整路由與併發上限解決（供應商行銷文）。
- **兩個都要寫的數字**：自架後 lead time 改善，口述 70%、投影片 60%。
- **勿引用**：
  - 這場口述的「從 FP4 到 FP8 省 40%」，方向講反，正確方向見上方調參清單。
  - GLM 有 "eight hundred billion parameters"（口述，未附來源；[官方權重](https://huggingface.co/zai-org/GLM-5.3)合計約 753B）。
  - 每秒請求數「從 3 到 7」當作 76% 的依據。
  - Claude Code "came out around February 2025"（口述）。
- **逐字稿辨識不清**：圖片分流處口述還提到 Luna、一個辨識成「OpenCodex」的 router 與「GLM5G Flash」視覺模型，閱讀頁只採用 Gemini；UI 設計師用視覺模型後週轉變快的說法沒有量測。
- **授權會隨版本變**：GLM-5.2 是 MIT，5.3 起改自訂授權，對外賣模型推論服務且營收超過門檻的公司，商用前要先過 Z.AI 安全審查（5.3 門檻是一年 100 億美元，[GLM-5.4](https://huggingface.co/zai-org/GLM-5.4/raw/main/LICENSE) 降到 10 億；授權全文一手）。只在內部使用的公司照條文不受此限，但選代管供應商時要問對方的授權狀態。

共用 GPU 被灌爆時怎麼辦，這場沒談；[[Harshul-Jain-與-Parv-Khatri-自架-LLM-要會說不]] 主張在 ingress 先決定收、緩或拒，可接在「首 token 超過 5 秒就被抱怨」之後讀。帳單降九成不等於每件任務便宜九成，[[Philip-Kiely-coding-agent-的推論成本]] 提醒每 token 便宜的模型若用掉更多 token 優勢就沒了，是這場數字的反面提醒。保留 harness、換掉推論端的接法細節見 [[Francisco-Arceo-保留-harness-自架推論]]，該頁記錄相同入口接不同客戶端時續接行為不一定相同。跨場對照見 [[AI-Engineer-演講精華-隔離-coding-agent-與自架推論]]。
