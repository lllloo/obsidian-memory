---
title: Dex Horthy 軟體工廠為何失敗與訓練訊號的缺口
description: 主張不讀碼的軟體工廠會敗在可維護性，因為模型的訓練獎勵只看測試通過；對策是恢復人審，並把產品、架構與程式設計的決定移到寫碼前
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/Ib5GBkD555M-why-software-factories-fail
published: 2026-07-24
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - evaluation
---

# Dex Horthy 軟體工廠為何失敗與訓練訊號的缺口

團隊不再讀 agent 寫的程式碼，改靠測試、監控與更多 review bot，能不能長期撐住？HumanLayer 的 Dex Horthy 在 [[AI-Engineer-Horthy-Harness-Engineering-Is-Not-Enough]]（AI Engineer World's Fair 2026，2026 年 7 月上架，講題〈Why Software Factories Fail〉）的回答是撐不住，而且原因不在使用者的技巧。他的原話是這件事再多 harness engineering 或 loop 也解不了，因為它是模型訓練的問題（[2:42](https://www.youtube.com/watch?v=Ib5GBkD555M&t=162s)）。

## 他要反駁的說法

演講當時流行的敘事是：模型夠好了、程式碼免費、人是瓶頸，多花 token 就好。投影片引 StrongDM 的軟體工廠，規則是人不寫也不審程式碼，經驗值是每位工程師每天至少 $1,000 的 token。Horthy 把這個承諾整理成三件事同時成立：產出快 10 到 100 倍、品質高、不做 code review。

他舉的反面訊號（[1:37 起](https://www.youtube.com/watch?v=Ib5GBkD555M&t=97s)）：

- Mario Zechner 在 AI Engineer Europe 呼籲放慢，理由是不該因 coding agent 出事的公司正在出事。
- Faros AI 的報告（投影片寫 22,000 名開發者、4,000 個團隊的遙測）：比較每個組織自己 AI 採用度最低與最高的兩段時期，未經任何審查就合併的 PR 增加 31.3%，事故對 PR 的比值增加 242.7%，每位開發者的 bug 增加 54%（[Faros 原文](https://www.faros.ai/blog/ai-acceleration-whiplash-takeaways)）。三個數字都是同一組織的前後增幅，不是占比，也不能讀成採用多的公司比採用少的公司差。

閱讀頁的編輯補充提醒，這些是警訊，不能證明每一項惡化都由 coding agent 造成。

## 關燈工廠壞在哪裡

[6:01 起](https://www.youtube.com/watch?v=Ib5GBkD555M&t=361s) 他用同一張流程圖走三步：2022 年的團隊（規劃、實作、PR、部署、使用者回饋與監控各有回饋迴圈）；把「人實作」換成「agent 實作」後，實作變成幾分鐘到幾小時，人的測試與審查仍要幾小時到幾天；再把人審拿掉，就是 Dan Shapiro 所說的 lights-off 工廠，剩下的問題只有佇列能塞多少工作。

HumanLayer 在 2025 年 7 月自己試過完全關燈（[8:10](https://www.youtube.com/watch?v=Ib5GBkD555M&t=490s)）。他描述的結局是：跑了幾個月後遇到 agent 怎麼提示都解不了的問題，工程師得回頭讀一份已經三個月沒看的程式庫，同時站是掛的。他的判斷是，照當時的出貨速度，agent 在一個程式庫裡撐三到六個月就開始吃力；閱讀頁註明這是他的經驗觀察，不是通用門檻。他的[書面版](https://github.com/humanlayer/advanced-context-engineering-for-coding-agents/blob/main/wsff.md)補了結局：同樣的狀況到 11 月大約第三次發生時，他們決定重寫，共同創辦人花了整整兩週手工重鋪架構。

他對可維護性的定義是能改一處而不意外弄壞別處，對應 Martin Fowler 的 shotgun surgery。他認為模型在一次性任務上比前兩年強很多，在維持程式庫品質上幾乎沒進步，並且自己承認無法證明，因為沒有好的 benchmark（[9:49](https://www.youtube.com/watch?v=Ib5GBkD555M&t=589s)）。

## 訓練訊號：測試過了就拿滿分

[11:21 起](https://www.youtube.com/watch?v=Ib5GBkD555M&t=681s) 他用一分鐘講 coding agent 的強化學習：同一題跑多次、對每次嘗試評分、更新權重讓得分高的行為更常出現。他以 SWE-bench Multilingual 為例，說它是約 15 分鐘的任務、獎勵只有 0 或 1，流程是：

1. checkout 人類修復之前的 commit，參考解法與測試 patch 都不給模型看。
2. agent 嘗試修復，存下 patch。
3. 還原 agent 對測試檔的修改，防止它靠弱化測試過關。
4. 套上保留的測試 patch，原有測試與新測試都過才給 1。

兩個都通過測試的修法拿到一樣的獎勵，即使其中一個多包了不必要的 try-catch，或把物件經 `unknown` 轉成 `any` 繞過型別檢查。架構的代價要幾個月到幾年後才出現，回饋接不回當初那個訓練回合（[13:11](https://www.youtube.com/watch?v=Ib5GBkD555M&t=791s)）。

他列了當時往這個方向補的三個評測：

| 評測 | 他說它多了什麼 |
|---|---|
| SWE-Marathon | 很長的任務（投影片寫 4 到 400 小時）與 18 個獎勵通道 |
| DeepSWE | 上限 90 分鐘、在既有開源 repo 做全新撰寫的功能任務 |
| FrontierCode（Cognition） | 跨多個 PR；agent 自己寫的測試若在修補前就會過要扣分；judge model 對照明文的品質規則 |

他對 judge model 的保留（[14:34](https://www.youtube.com/watch?v=Ib5GBkD555M&t=874s)）："if the model knew what good code looks like, it would probably write it in the first place"。review agent 與更多 token 能拉高下限，上限仍受訓練能教什麼限制。

## 把燈開回來，再把決定往前移

結論是 "for now we're stuck reading the code"（[14:48](https://www.youtube.com/watch?v=Ib5GBkD555M&t=888s)）。恢復人審之後，要讓審查便宜，做法是在寫碼前依序對齊四層：

| 層 | 對齊什麼 |
|---|---|
| 產品 | 問題、成功怎麼量、期望行為，必要時附 mockup |
| 系統架構 | 元件契約、資料模型、限制 |
| 程式設計 | 型別、method signature、call stack、依賴注入、測試放哪 |
| 垂直切片 | 實作順序與每階段的檢查，取代模型常給的一層一層水平計畫 |

小改動可以直接交給 agent，不必每次走完四層；書面版猜約 40% 的任務屬於這類，只有大型工作才走完全部。他的估計是前面 30 分鐘的規劃與對齊可以省下幾小時的審查（[16:49](https://www.youtube.com/watch?v=Ib5GBkD555M&t=1009s)），PR 符合事先談好的設計時，逐行讀完是做得到的。他對審查過載的診斷是「壞 PR 太多」：一個 PR 就算只要重做 20%，對審的人和寫的人都是負擔。

## 強度與限制

- Horthy 當時是 HumanLayer 創辦人，結尾介紹自家產品並招募設計夥伴；「更好的品質 verifier」在演講時是預告，沒有展示。HumanLayer 後來併入 Factory，代管服務在 2026-12-04 [關閉](https://www.humanlayer.com/shutdown)，只剩開源版可自架；公告列出要帶進 Factory 的功能沒有提到這個 verifier。
- 模型不會維護程式庫品質這個核心主張，他自己說無法證明；三到六個月、30 分鐘換幾小時、20% 重做都是經驗值或示例，沒有對照實驗。他後來用逐關追加需求的 SlopCodeBench 補了證據：[2026 年 10 月的完整測試](https://github.com/humanlayer/advanced-context-engineering-for-coding-agents/blob/main/benchmarking-new-models-on-slop-code-bench.md)裡，十組模型設定的核心測試通過率有 65.8–74.0%，要求新舊測試全過時只剩 12.2–16.3%。這支持「需求一路演進時，主要功能做得出來，邊角情況與既有行為卻常出錯」，沒有直接證明原因出在訓練訊號；每組只跑一次，是講者自測。
- Faros 的數字是投影片轉述的第三方報告，呈現的是相關性。
- 勿引用：他口述 Claude Code 一年內營收到 four billion、「I think」已到 nine billion，閱讀頁註明沒有說明會計口徑；投影片另列的是年化營收曲線，數字不同。
- 勿引用：他說自己的演講在 YouTube 合計約一百萬次觀看，是自述。

## 相關頁面

同一位講者四個月後的 [[Dex-Horthy-軟體工廠的十二條做法與反-slop-宣言]] 是本場的續篇：他先澄清本場標題讓他被當成反軟體工廠的人，再帶 Slop Code Bench 的數據補上本場缺的 benchmark，並把「往前移」展開成十二條。[[Ross-Cefalu-與-Dex-Horthy-從提示轉向委派]] 的問答也回到同一題，那時他已加入 Factory。

- [[AI-自主工作流的實證檢驗]]：盤點 vendor 敘事與獨立實證的落差，可用來檢查本場引用的第三方數字。
- [[AI-產碼加速下的-review-瓶頸]]：四條約束路線的對照，本場屬於「把決定移到寫碼前」那一條。
- 跨場對照見 [[AI-Engineer-演講精華-harness-engineering-與長時-agent]]。

同講者在本批的另外兩場：[[Dex-Horthy-12-Factor-Agents-把-agent-當一般軟體來寫]]（2025 年 6 月）、[[Dex-Horthy-用刻意壓縮-context-在既有程式庫解難題]]（2025 年 11 月）。三場依序是 agent 的程式結構、在既有程式庫的工作流程、對軟體工廠的警告。
