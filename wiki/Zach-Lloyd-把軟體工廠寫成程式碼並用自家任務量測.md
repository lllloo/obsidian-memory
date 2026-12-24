---
title: Zach Lloyd 把軟體工廠寫成程式碼並用自家任務量測
description: Warp 創辦人相隔數月的兩場：先講工廠流程與人審位置，再示範工廠定義進版控、每個 PR 的成本、評分器與重播舊任務比模型
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/nKjPBAw_N_0-build-software-factory-that-improves-itself
published: 2026-11-09
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - evaluation
  - automation
---

# Zach Lloyd 把軟體工廠寫成程式碼並用自家任務量測

Warp 創辦人 Zach Lloyd 在 2026 年講了兩場軟體工廠：年中的 [[AI-Engineer-Lloyd-Software-Engineering-Is-Becoming-Factory-Engineering]] 談流程長什麼樣、人在哪裡介入；秋天的 [[AI-Engineer-Lloyd-Software-Factory-That-Improves-Itself]] 打開 Warp 自家的工程儀表板，示範怎麼量、怎麼改。兩場的主張一致：工程師除了做產品，還要經營「做產品的那個系統」。第二場多了實際畫面與數字，也多了幾個講者自己承認還沒做到的地方。

## 第一場：流程與人審位置

AI Engineer World's Fair 2026（2026-06-29 至 07-02），影片 2026-09-28 上架。他開場說自己仍常出貨，但已經六個月沒寫過一行程式。

**迴圈**（[3:24 起](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=204s)）：點子進來，agent 做 triage，複雜的寫 spec，人審 spec；agent 實作，人與 agent 審程式碼；agent 驗證，人審產品；出貨後監控，結果再回到入口。他自己說這張圖換個標題就是軟體開發生命週期。

**各站的做法**（[9:27 起](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=567s)）：

| 站 | 做法 |
|---|---|
| 入口 | 任務追蹤器、Slack 或 Teams、終端機或 IDE、監控系統 |
| Triage | 簡單且不模糊的 issue 直接實作；難的先產 spec。他說這是開始做工廠最容易的切入點 |
| Spec | 分兩份：product spec 寫產品要維持的行為與不變量，tech spec 寫架構與程式碼的形狀 |
| 審查 | agent 先審；何時叫人來審變成風險管理問題，但流程裡要留人審的位置 |
| 驗證 | 有 UI 的用 computer use 實際操作，產出影片與截圖；CI/CD 照用 |
| 監控 | 看出貨後有沒有 crash、有沒有人用，回饋成新工作 |

**為什麼開源**（[4:24 起](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=264s)）：做軟體變便宜，抄軟體也變容易，只靠好產品守不住價值。新創缺通路、品牌、資料與資本，公開開發是累積生態與社群的辦法。Warp 閉源做了五年才開源，原因是維護負擔（雜訊 issue、草率 PR、審查、驗證）現在能用一組自動化接住。公開的 build.warp.dev 顯示每個 issue 的狀態，他自己形容是能運作但不完美的 proto-factory。

**自己蓋還是買**（[11:57 起](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=717s)）：簡單版多數組織蓋得出來，能擴充的版本會讓工程師離開自己的產品。聽眾質疑這和「人人都是 factory engineer」矛盾，他的回答是把部署基礎設施和調校分開：工廠可以買，skill 合不合自己的領域、有沒有用對的方式做產品，仍要自己調。

**Skill loop**（[13:58 起](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=838s)）：資深工程師改了 code review agent 的留言，observer agent 讀這些修正去改 review skill，下一次執行就用新版。閱讀頁註明這是提議的機制，演講沒有給量測到的改善，也沒說 skill 的修改怎麼評估。

他提出的效率指標是出貨的軟體除以 token 成本加人力成本。

## 第二場：量測與自我改進

AI Engineer New York 2026（2026-10-12 至 10-14），影片 2026-11-09 上架。

**互動式 prompt 的三個限制**（[1:07 起](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=67s)）：要有人盯著才會動；每台筆電各自設定 MCP、skill 與工具，成本難控；本機 agent 一旦被攻破，就拿到登入者的全部權限，也無從稽核。他的解法是把 agent 移到雲端沙箱。

**工廠定義進版控**（[4:01 起](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=241s)）：一個 repo 記下 agent 定義（prompt、模型、secret、MCP）、自動化、benchmark、執行位置、skill 與 webhook。好處是能拿兩個版本的工廠互相測，coding agent 也能改工廠本身。他另外主張資料、運算與推論閘道自己掌握，模型與 harness 保持可換。

想照做的人現在有公開格式可參考：Warp 在 2026-12-10 以 MIT 授權發布 [Open Factory Spec](https://www.warp.dev/blog/introducing-the-open-factory-spec-an-open-specification-for-software-factories)，用 `factory.yaml` 加一組檔案描述 agent、流程、自動化、權限與評分。開放的只有規格，不含執行平台；要離開 Warp Factories 跑，得有人另寫 runtime（官方公告，未實測）。

**儀表板上的數字**（[8:23 起](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=503s)，Warp 內部七天）：

| 指標 | 數值 |
|---|---|
| 執行次數／PR 數 | 1,857／310 |
| 每個 PR 的人為互動次數 | 16.6 |
| 從啟動到開出 PR（中位數） | 40 分鐘 |
| 從啟動到合併（中位數） | 13 小時 |
| 每個 PR 成本 | $17.63，推論占最大宗 |

**評分器**（[12:01 起](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=721s)）：一組 agent 用 LLM-as-judge 逐一看執行紀錄。例子是「多餘測試」評分器：程式會過、測試也過，卻多寫了不需要的測試，只看測試結果抓不到。畫面上的 17 次執行有 2 次被標記；15 次通過裡有 3 次是證據不足。

**把重複失敗變成 PR**：改進系統彙整失敗、找共同型態。他當場點開的一筆是「實作前沒先讀 repo 裡相關的 skill」，出現 37 次，提案是對工廠定義開一個 PR。閱讀頁提醒：這個修改有沒有降低失敗率，要看之後的執行，演講沒有答案。

**重播舊任務比模型**（[14:48 起](https://www.youtube.com/watch?v=nKjPBAw_N_0&t=888s)）：他不信公開 benchmark 能代表自家 repo，主張把做過的任務收成 benchmark，換不同模型設定重跑，畫出成本對品質的圖。

| 設定 | 正確率 | 每次成本 | 出處 |
|---|---|---|---|
| GLM 5.3 Flash | 約 93% | $1.99 | 投影片圖說；口述「93%、2 美元」 |
| gpt-5.6-sol (high) | 94.8% | $6.23 | 投影片圖說；口述「95%、貴三倍」 |

自己做這種重播時，[Warp 的 benchmark 文件](https://docs.warp.dev/factories/benchmarks/)補了演講沒講的條件：舊任務要把 repo 釘在解法出現之前的 commit，否則 agent 可能直接看到答案；每題可設重複次數；比較前先看評分涵蓋率警告，因為圖上的分數可能來自不完整的結果。文件不能證明台上那張圖有照這些條件跑。

問答補了三件事：圖上的「正確」全由 LLM judge 判定，他建議加人工評分但 Warp 還沒做；第一套 benchmark 建議手挑幾個簡單、中等、困難的任務，之後再讓工廠從舊 session 找遺漏的案例；驗證他推薦 spec 加上從使用者角度產生的 computer use 證據，預算用每個 PR 的成本去估。

## 兩場之間變了什麼

- 第一場的自我改進只有 skill loop 的構想；第二場有評分器、失敗彙整與改工廠定義的提案畫面，但仍沒有「改了之後變好」的數字。
- 第一場把工廠當流程圖講；第二場改稱基礎設施堆疊，強調定義進版控與資料自有。
- 自報規模：第一場說 GitHub 超過 6 萬星、超過 80 萬活躍開發者；第二場說約 65,000 星、接近一百萬。

## 強度與限制

- **利益關係**：講者是 Warp 創辦人兼執行長。第二場示範的 Warp Factories 是自家產品，他在問答說明它不開源（開源的是 Warp 終端機，以及演講後發布的工廠定義規格）。
- **數據性質**：儀表板數字是單一團隊七天的自報，沒有導入前的基準，也沒有品質指標。WarpBench 的分數由 LLM judge 給，畫面上還有「部分分數依據不完整的評分結果」的警告；兩個設定不到兩個百分點的差距在這種條件下不宜下結論（本頁判斷）。
- **現場狀況**：他想示範把一筆舊執行加進 benchmark，選的例子做不到，改用既有的 suite。
- **自述未驗證**：六個月沒寫程式、Warp 招的人比以往都多，都是講者自述；閱讀頁註明後者不能推論到整個勞動市場。
- **適用對象**：他說這套對個人是 overkill，大約十人以上的團隊才有價值。

同公司的 [[Ben-Holmes-AI-agent-如何藏錯與抓錯]] 把評分 rubric 與自改 agent 開 PR 的細節講得更完整，是這兩場的延伸。[[Philip-Kiely-coding-agent-的推論成本]] 提醒路由實驗要每題重複多次、並以隨機路由當基準線，Lloyd 的重播圖沒有交代重複次數，兩頁互補。跨場對照見 [[AI-Engineer-演講精華-軟體工廠的規則與代價]]。
