---
title: Addy Osmani 講不清楚就不出貨
description: Addy Osmani 主張 agent 跑內圈、工程師負責外圈的裁決與簽名，並列出認知債、認知投降、編排稅三種要避開的失效
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/n97BCfyFIvw-engineer-future-is-person-who-is-able
published: 2026-07-15
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
---

# Addy Osmani 講不清楚就不出貨

agent 能出貨的量超過人能審的量，人還負責什麼？Addy Osmani 在 AI Engineer World's Fair 2026（2026-06-29 至 2026-07-02，影片 7 月上架）的回答是兩件事：挑值得做的事，以及對出貨的決定負責。[[AI-Engineer-Osmani-Engineer-of-the-Future-Chooses-What-Is-Worth-Doing]] 是官方閱讀頁與逐字稿。這是一場觀點演講，數字全是引用別人的研究。

## 品質產生證據，裁決指定責任

[0:40](https://www.youtube.com/watch?v=n97BCfyFIvw&t=40s)：production 的決定有四種，出貨、擋下、改方向、接受已知風險。測試與檢查產生的是證據；有人得決定這些證據夠不夠，事後還要講得出理由、站在決定後面。他把「human in the loop」定義成保留這份責任，光是安排一個人看到輸出不算。

他借 Boris Cherny 的說法（[1:46](https://www.youtube.com/watch?v=n97BCfyFIvw&t=106s)），把工作分成 prototype、build、sweep、grow、maintain 五種模式。agent 五種都幫得上，稀缺的判斷是這個產品現在需要哪一種、品質標準設多高、誰負責結果。往上疊的三層是 harness engineering（模型外圍的 context、工具、檔案系統與 Git）、loop engineering（反覆下指令、檢查、記憶、決定下一步）與 software factory。

## 他引用的數字

| 論點 | 數字 | raw 標示的出處 |
|---|---|---|
| AI 產碼已是常態 | 投影片：AI 生成或大幅協助的程式碼從 2023 年的 6% 升到當時的 42%，估 2027 年 65% | 投影片；閱讀頁把這段連到 Sonar 的 2026 State of Code 問卷 |
| 乾淨程式碼對 agent 較便宜（[4:09](https://www.youtube.com/watch?v=n97BCfyFIvw&t=249s)） | 通過率相近，token 少 7–8%、回頭重讀檔案少 34% | Sonar 研究；閱讀頁補充是 Claude Code 搭當時的 Sonnet 4.6 做 repo 配對比較 |
| 不信任卻沒空驗（[4:48](https://www.youtube.com/watch?v=n97BCfyFIvw&t=288s)） | 96% 不完全信任 AI 產碼，48% 每次 commit 前都檢查；投影片另有 38% 認為審 AI 的程式碼比審人寫的久 | Sonar 問卷 |
| 產碼跑得比治理快 | 85% 認為審查與驗證是瓶頸，80% 採用 AI 的速度快過政策 | 投影片標為 GitLab 的研究 |
| 認知債 | 52 名工程師，透過 AI 產碼學習的理解度 50%，對照組 67% | 投影片標為 Anthropic 的研究 |
| 認知投降（[11:36](https://www.youtube.com/watch?v=n97BCfyFIvw&t=696s)） | 1,372 人；AI 給錯答案時 73% 照收，而且更有把握 | Wharton 研究；閱讀頁寫的是 73.2% 的試次，並註明那是推理實驗，不是程式審查 |

口述只唸了 96%、「約一半」與 73%，其餘數字只在投影片上。

## alpha 會衰減

[6:06](https://www.youtube.com/watch?v=n97BCfyFIvw&t=366s)：alpha 是人現在做得到、模型還做不到的差距，decay 是這段差距消失的速度。

| 能力 | 被什麼吃掉 |
|---|---|
| 速度 | 模型接手更多執行工作 |
| 記憶 | harness 提供記憶 |
| 驗證 | eval、靜態檢查與模型互評搬進 harness |
| 品味 | 模型從範例與偏好學習 |

品味他採用 Mitchell Hashimoto 的定義（[7:06](https://www.youtube.com/watch?v=n97BCfyFIvw&t=426s)）：在還沒有客觀指標的地方，穩定做出高品質的質性判斷。生成十個選項很便宜時，挑哪一個該存在才是貢獻；這種判斷要寫成評語與範例，團隊和系統才學得到。他預期品味衰減得比較慢，但仍是斜坡。

對應的職涯算術（[13:10](https://www.youtube.com/watch?v=n97BCfyFIvw&t=790s)）：一項優勢的半衰期可能只有一次模型發布，簽名的半衰期長得多。簽名指的是站在出貨成果後面的人、團隊或機構。

## 三種要避開的失效

- **Cognitive debt**（[9:48](https://www.youtube.com/watch?v=n97BCfyFIvw&t=588s)）：repo 裡的程式碼量與團隊真正懂的量之間的差距。build 通過、PR 可合，團隊卻講不出自己出貨的系統。任務拉長後更嚴重：30 秒的執行是一次互動，一小時或一天的任務是一條工作流，審查不能只在最後看一眼。
- **Cognitive surrender**（[11:04](https://www.youtube.com/watch?v=n97BCfyFIvw&t=664s)）：還沒形成自己的看法就接受 AI 的答案。委派是「做完後給我足夠的證據來判斷」，投降是拿 agent 的答案當自己的判斷。
- **Orchestration tax**（[11:50](https://www.youtube.com/watch?v=n97BCfyFIvw&t=710s)）：多開 agent 不會多出一個你。原話是 "Your cognitive bandwidth does not parallelize."。每多一個迴圈就多一批路由、合併、驗證、整合的決定。他的解法是把注意力當系統設計：人在哪裡進場、進場時拿到什麼、哪些能重用，不一定要少開 agent。

## 內圈交證據，外圈簽名

[15:07](https://www.youtube.com/watch?v=n97BCfyFIvw&t=907s)：

| 迴圈 | 工作 | 誰做 |
|---|---|---|
| 內圈 | 調查、實作、測試、回報 | agent |
| 外圈 | 決定、驗證、核准、負責 | 工程師 |

兩圈的交界是證據包：diff、測試結果、log、理由，視任務再加 trace 或截圖。工程師判斷這件事值不值得做、證據夠不夠、核准或改方向；核准的人要對進 production 的東西負責。

操作規則（[16:13](https://www.youtube.com/watch?v=n97BCfyFIvw&t=973s)）："Explain it or don't ship it." 人不必打每一行，也不必讀每一行，但要有人懂到能替它辯護。他拿大型程式庫的 ownership 檔類比：每個目錄有要負責的人，agent 改的程式碼也要有。

agent 可以照 runbook 做事，後果它繼承不了，原話是 "The agent can follow your runbook, but it can't inherit the consequences."（[13:54](https://www.youtube.com/watch?v=n97BCfyFIvw&t=834s)）。他的 agency ladder 從發現問題就走開，往上是執行、診斷、提案、建議、解決，最高一階是 discernment，也就是判斷這個問題值不值得投入。

結尾是預測（[17:20](https://www.youtube.com/watch?v=n97BCfyFIvw&t=1040s)）：每次寫軟體變容易，世界要的軟體都變多。工程師的新工作是 loop design、evidence design 與 brownfield stewardship，瓶頸從「做不做得出來」移到 "Should this exist, and can we answer for it?"。

## 強度與限制

- **沒有自己的數據**：全場是框架與主張，數字都是二手引用，本頁沒有回查任何一份原始研究。
- **引用的研究性質**：Sonar 的兩份是廠商的問卷與研究；96% 與 48% 是受訪者自述的態度與習慣，閱讀頁註明不是量到的缺陷率，48% 也不代表其他人從不檢查。Wharton 的實驗不是軟體情境。
- **勿引用**：
  - 42% 到 65% 的占比曲線：含預估值，投影片還列了 2026 年的估計 55%，「當時」指哪一年不明。
  - 「委派深度」投影片：超過 30 分鐘、一小時、八小時人力等值的任務各占 80.6%、70.2%、25.6%，另標每天超過 60 小時的 agent 執行。raw 沒有出處，講者也沒有唸。
  - 能力衰減的曲線圖是示意。
- **利益關係**：這份 raw 沒有交代講者的任職單位。演講沒有推銷產品，但大量引用 Sonar 的材料。
- **需求擴張**是講者的預測。

同一位講者三個月後上架的 [[Addy-Osmani-與-Manish-Kapur-日合三萬筆變更的驗證管線]] 是和 Sonar 的人同台，把這場的「證據交給人裁決」落到 agent 初審、瀏覽器證據與三層檢查；那頁記錄該場帶有廠商贊助的框架。本頁推論：兩場對 Sonar 的引用要放在一起看。

跨場對照見 [[AI-Engineer-熱門演講精華-生產力數據與工程師角色]]。同批的 [[Geoffrey-Litt-通過測驗才把-agent-的程式碼送審]] 提供了檢查自己講不講得出變更的具體工具。證據包怎麼做成可驗的收據，見 [[Nick-Nisi-與-Zack-Proser-讓-agent-交出完成證據]]。編排稅的另一面是一個人盯得住幾個 agent，[[多-agent-的人類監督與介入]] 整理了這方面的證據。
