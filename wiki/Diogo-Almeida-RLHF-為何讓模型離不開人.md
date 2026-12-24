---
title: Diogo Almeida RLHF 為何讓模型離不開人
description: Jev 發布前的 World's Fair 場次：把模型需要人看著歸因於 RLHF 以人的偏好為目標，並提出第三種訓練目標「校準的決策」
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/cJ0EOzey--o-jev-ceo-made-chatgpt-building-whats-next
published: 2026-08-01
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - model-training
  - automation
---

# Diogo Almeida RLHF 為何讓模型離不開人

模型解得了沒人解過的數學題，客服卻還要人來做決定，這兩件事怎麼同時成立？TypeSafe 的 Diogo Almeida 在 [[AI-Engineer-Almeida-Whats-Next-After-RLHF]] 給的解釋是訓練目標。這場錄於 2026 年年中的 AI Engineer World's Fair，8 月上架，原題〈What's next after RLHF?〉，影片後來改名為〈Jev CEO: I made ChatGPT, now I'm building what's next〉。演講當時 TypeSafe 還沒發布產品，全場沒有出現 Jev 這個名字。

他的論點是：RLHF 朝人的偏好最佳化，所以模型擅長讓迴圈裡的人滿意，卻不擅長沒人看著時把事做完；要自動化就得換訓練目標，他提的是「校準的決策」。全場是論證，沒有實驗數據，結論也導向自家要賣的產品。

他自述是 GPT-4、ChatGPT、RLHF／InstructGPT 的共同作者（[1:04](https://www.youtube.com/watch?v=cJ0EOzey--o&t=64s)），並把題目改寫成「ChatGPT 時代之後是什麼」，提示是「不是 Claude Code 時代」。

## 協助與自動化是兩個目標

他先列兩派看法（[2:06 起](https://www.youtube.com/watch?v=cJ0EOzey--o&t=126s)）：一派看 benchmark 節節被超越，一派看產品仍停在聊天 app 與寫碼助理。他要一個同時容得下兩邊證據的解釋，答案在 [4:29](https://www.youtube.com/watch?v=cJ0EOzey--o&t=269s)：表現好到不像真的那一側，任務的目標本身就是讓迴圈裡的人滿意。

| | 協助（assistance） | 自動化（automation） |
|---|---|---|
| 目標 | 讓參與的使用者滿意 | 可靠地把任務做完 |
| 人的角色 | 參與、引導 | 理想上不必持續看管 |
| 跑起來的樣子 | 有用的互動 | 沒人盯著的背景程序 |

他說 Claude Code 的工作不只是讓程式能跑，它怎麼對話也是工作的一部分；自動化的終點則是一支跑在伺服器上、沒人會去看的程式。

第一課（[5:15](https://www.youtube.com/watch?v=cJ0EOzey--o&t=315s)）：企業普遍學到的是別讓 AI 做對自己有代價的決定。常見做法是把成本留給使用者，讓使用者去翻文件、跟客服機器人周旋，昂貴的決定仍由人做。他稱這是糟糕的模式。閱讀頁註明這是他對現行誘因的批評，不是每個部署都如此。

## RLHF 把人放進了迴圈

[5:57 起](https://www.youtube.com/watch?v=cJ0EOzey--o&t=357s)，他把 RLHF 縮成兩步：收集人的偏好，再朝這個偏好最佳化。原話："The goal of the loop is to optimize for human preference. It is not to run software autonomously."

由此推出兩個後果：

- **過度承諾是設計結果**（[6:56](https://www.youtube.com/watch?v=cJ0EOzey--o&t=416s)）。投影片放的是一份研究圖表：專家與開發者預期 AI 會加速，有經驗的開源貢獻者用 AI 工具後反而多花 19% 時間（這個數字已有後續，見文末「勿引用」）。他的例子是有人把放屁音效檔傳給 ChatGPT 問「我做的音樂如何」，得到的回覆把它當成一首詭異的氛圍曲。
- **錯的答案也會看起來對**（[8:22](https://www.youtube.com/watch?v=cJ0EOzey--o&t=502s)）。他歸因於 reward model 的不對稱：猶豫很容易被看出來並受罰，錯誤比較難看出來，模型於是學會有把握地回答。問答時他把這比作 GAN 的 mode dropping，並說問題不在 pre-training，在於怎麼把預訓練得到的能力引出來（[14:47](https://www.youtube.com/watch?v=cJ0EOzey--o&t=887s)）。

Claude Code 因此被他歸在同一個時代（[9:18](https://www.youtube.com/watch?v=cJ0EOzey--o&t=558s)）：它仍經過 RLHF，若純用 RLVR（以可驗證獎勵做強化學習）訓練會是很不一樣的東西。模型有時 agentic 能力變強、卻更不照使用者的意思做，他看成是在兩個最佳化目標之間擺盪，兩邊都沒有往自動化靠近。

## 軟體要變聰明，不只是寫得便宜

[10:09 起](https://www.youtube.com/watch?v=cJ0EOzey--o&t=609s)，他說 SaaS 從 2019 年以來除了旁邊掛上 chatbot 幾乎沒變，並對照三種軟體：

| 型態 | 智慧用在哪裡 |
|---|---|
| 傳統軟體 | 人把流程的每個分支寫死 |
| Just-in-time 軟體 | AI 幫忙產生程式碼，跑起來仍是傳統分支 |
| Smart 軟體 | AI 在流程裡需要判斷的位置直接做事 |

他要自動化的單位很小：簡單到可以清楚交代給別人、能重複執行的例行工作，而不是把某個人的整份職務拼起來自動化（[11:41](https://www.youtube.com/watch?v=cJ0EOzey--o&t=701s)）。

## 第三種訓練目標

他說 TypeSafe 在問的是：AI stack 若從頭為可靠與自動化設計會長怎樣（[12:52](https://www.youtube.com/watch?v=cJ0EOzey--o&t=772s)）。聽眾問這是不是另一種 RLVR，他答不是（[15:43](https://www.youtube.com/watch?v=cJ0EOzey--o&t=943s)）：

| 做法 | 他說的最佳化目標 |
|---|---|
| RLHF | 人的偏好 |
| RLVR | 純正確性 |
| TypeSafe 的做法 | 校準的決策（calibrated decision-making） |

理由是他對 Sutton〈The Bitter Lesson〉的延伸（[16:03](https://www.youtube.com/watch?v=cJ0EOzey--o&t=963s)）："data matters more than compute, and doing the right task matters way more than data"。被問到獎勵是否分散在整個過程時，他沒有回答獎勵怎麼給，只說換了 post-training 目標之後連 API 的形狀都會不同（[16:53](https://www.youtube.com/watch?v=cJ0EOzey--o&t=1013s)）。

## 「原本的 scaling laws 是錯的」指什麼

這句話在演講裡只是預告。他後來在[部落格文章](https://www.completeskeptic.com/p/scaling-laws-honestly)（2026-07-04）說明，指的是 OpenAI 最早那版（Kaplan 等人），並不是說 scaling 無效：

- 那一版讓所有模型都用固定的訓練 token 量，學習率又降到零，看起來像是再加資料也沒用，結果大家把模型做得太大、資料給得太少。
- 他主張改以 Chinchilla 的版本為準。固定 token 量這個差異，[Chinchilla 論文](https://arxiv.org/abs/2203.15556)也指出過。
- 把它稱為 bug、並否定「兩邊計算參數量的方式不同」這個主流解釋，是 Almeida 個人的說法。

## 和既有頁的關係

這場是 [[Diogo-Almeida-助理不等於自動化]]（同年 11 月 CODE keynote）的前身：協助與自動化的二分、RLHF 把人寫進迴圈、選對任務比資料與算力重要，三個論點在這裡都已出現，篇幅較短，也沒有產品可指。11 月那場多了藍光 LED 與第四種邏輯閘的類比、KV cache 等方向，並把論證落回 Jev。閱讀頁的編輯補充寫明 Jev 於 9 月 15 日發布、訓練法稱為 Reinforcement Learning for Calibrated Decisions（RLCD），這些名稱屬於演講之後；產品的契約與實測見 [[Jev-與-System-One-模型]]，該頁記錄型別保證只管輸出形狀、不保證判斷正確。

## 強度與限制

- **利益關係**：講者是 TypeSafe 執行長，演講結尾在招募並預告發布；診斷部分導向的正是自家要賣的東西。
- **沒有實驗**：全場是論證，沒有訓練演算法、部署程序或可靠度數據。閱讀頁明寫這場只呈現研究方向，不能用來支持 Jev 發布後的效能宣稱。
- **因果解讀未被證明**：「reward model 不對稱讓錯答看起來對」是他的解讀。閱讀頁的編輯補充指出，偏好最佳化不是幻覺的唯一來源，InstructGPT 原始報告的幻覺還比預訓練的 GPT-3 基準少。
- **對 Bitter Lesson 的轉述**：他說該文在遊戲成立、在現實不成立。閱讀頁補充 Sutton 原文也涵蓋語音辨識與電腦視覺，論點是隨算力擴展的通用方法。
- **勿引用**：
  - 「依用量算約 100% 的 LLM 都用 RLHF 訓練」：他自己加了 "As far as I can tell"，是估計，不是市場統計。
  - 19% 這個數字：來自投影片引用的研究，他口頭只說是舊研究、數字可能已變，不宜當成他的主張引用。這個數字與 METR 的 2025 年初實驗相符，已經過時：[METR 2026-02-24 的後續](https://metr.org/blog/2026-02-24-uplift-update/)估計的方向轉為變快，但兩組的信賴區間都跨零，METR 也因選樣偏誤自稱證據很弱。所以既不能再說「現在的 AI 讓資深開發者慢 19%」，也不能把後續的 -18% 當定論；兩組數字見 [[AI-自主工作流的實證檢驗]]。
  - 已自動化的工作量是 "a rounding error"：沒有量化。
  - 「原本的 scaling laws 是錯的」：只是預告，這場沒有展開，他後來的說明見「『原本的 scaling laws 是錯的』指什麼」一節。

跨場對照見 [[AI-Engineer-演講精華-agent-的建構原則與評估]]。同樣主張把判斷移進程式、但改用確定性檢查取代判斷的做法見 [[Lauren-Tan-把糾正寫進程式庫]]。
