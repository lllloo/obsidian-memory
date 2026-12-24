---
title: Garry Tan 用 skill 檔與公司記憶庫組織 agent 工作
description: YC 執行長主張把職能寫成 skill、狀態留在程式碼、公司知識交給有人管理的記憶庫，並要求每件做滿意的事都存成 skill
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/eBUyTS7SzV4-every-company-should-have-brain
published: 2026-07-17
parent: "[[wiki/01.index]]"
tags:
  - memory
  - skill
  - ai-agent
---

# Garry Tan 用 skill 檔與公司記憶庫組織 agent 工作

同一個 Claude、同樣的權重與 context window，為什麼有人只快兩倍、有人快一百倍？Y Combinator 總裁兼執行長 Garry Tan 在 [[AI-Engineer-Tan-Every-Company-Should-Have-a-Brain]] 的回答是 "the leverage is not in the weights. It's in how you wire the work"（[3:17](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=197s)）。這是 AI Engineer World's Fair 2026（2026 年 6 月底至 7 月初）約 20 分鐘的演講，影片 2026-07 上架。Tan 的做法有四塊：skill 檔、判斷與狀態的分工、有人管理的公司記憶庫、做完就存成 skill。

## 把組織寫成檔案

[4:31 起](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=271s)，Tan 把 agent 系統的零件對到公司的管理功能：

| agent 機制 | 對應的組織功能 |
|---|---|
| Skill 檔 | 一個職責寫清楚的員工 |
| Resolver table | 組織圖：`CLAUDE.md` 太大時，依進來的任務決定載入哪份指示 |
| Filing rules | 內部流程與合規 |
| Trigger evals | 績效考核：要改測試的請求，是否真的載入了測試指示 |

Tan 說 YC 裡的 AI 原生公司把銷售、客服、營運、財務寫成 agent 執行的 skill，工程師負責維護 skill 並處理 skill 還做不了的事（[6:52](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=412s)）。YC 自己的媒體、活動、財務同仁也在寫 skill 檔與 cron job；一位財務同仁用內部的 OpenClaw 與 company brain，把約 100 份 Excel 活頁簿併成一個 app（[7:54](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=474s)）。

閱讀頁編輯補充：Tan 在路由例子說 `tests.md`、在 eval 例子說 `test.md`，實作時兩邊要用同一個檔名；完整的 trigger eval 還要測 agent 認不認得自然語言的請求。

## 判斷留在模型，狀態留在程式碼

[8:43](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=523s) 起，Tan 把運算分成兩處：

- **Latent space**：品味、判斷、理解含糊的請求，用 markdown 引導。
- **Deterministic space**：明確的運算與狀態，交給 agent 寫出來的一般程式。

他說自己遇到的 AI 工程 bug，多半是事情放錯了邊。例子是 Startup School 排座位（[9:34](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=574s)）：6,000 人、一次排 800 人，讓左右鄰座都是值得認識的人。誰適合認識誰交給模型判斷，800 個座位的陣列不能放在 context window 裡。這是打算做的實驗，他估計花幾百美元的 token、十分鐘左右，沒有實際結果。

## 記憶庫要有館員

Tan 的比喻（[11:35](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=695s)）：一百萬 token 的 context 約等於 1,000 頁、三本 Harry Potter 同時攤開。公司卻是一整座圖書館：email、會議、決策與理由、客戶對話、postmortem。決定哪三本書攤在桌上就是 context engineering（[12:23](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=743s)）。

company brain 是圖書館加館員（[12:55](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=775s)）。有人會說這只是 RAG；Tan 同意檢索是基本元件，"the same way Postgres is just B-trees"。難的是周邊（[13:06](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=786s)）：什麼會被寫進 knowledge wiki、怎麼補充與互連、哪些升到 hot memory、哪些歸檔成 cold reference、兩個事實衝突時誰裁決。他的說法是 "Being worth retrieving from is the product"。

他的實作是開源的 [GBrain](https://github.com/garrytan/gbrain)（MIT 授權），自稱 Postgres for agents。個人的 GBrain 約 220,000 頁，多數由 agent 從 email、會議與二十年的筆記寫成（[13:44](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=824s)）。

Tan 自己列了失效模式（[14:27](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=867s)）：沒人整理的記憶庫是 "a garbage dump with great search"，檢索會很有把握地端出過期的事實，壞的 skill 檔會把壞流程一直複製下去。對策是三項衛生（[14:46](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=886s)）：

| 項目 | 做什麼 |
|---|---|
| Provenance | 每個事實留來源，出錯時追得回去 |
| Contradiction checks | 新資訊和舊資訊衝突時偵測並裁決 |
| Pruning | 由人加 agent 組成的館員負責刪修 |

## 做完就存成 skill

[15:13](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=913s) 起的流程：交辦任務、看結果並糾正、滿意後把整段流程轉成 skill、之後重用。Tan 把轉存這一步叫 skillify，標準是 "if you have to ask for something twice, you failed"（[16:05](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=965s)）。時機在結果滿意之後，存下來的 skill 才帶著那些糾正。他的理由（[16:35](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=995s)）："Model quality is rented"，自己建的記憶庫才歸自己。

公司藍圖（[16:52](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1012s)）：精簡的團隊、每件事都有 skill 檔、創辦人仍在寫碼、公司圖書館、個人 AI，知識從第一週開始累積。

## 強度與限制

- 利益關係：Tan 是 YC 執行長與 GBrain 作者，演講最後邀創辦人做這一層的公司，並表示 YC 可以投資。他說不打算靠 GBrain 賺錢，希望這一層像 Linux 一樣開放。2026-12-24 的現況是核心仍為 MIT、可免費自架，但另有付費託管版 [gbrain.io](https://gbrain.io/pricing)（個人每月 $49、十人以內團隊每月 $199）；[官網](https://gbrain.io/about)把 Tan 列為共同創辦人，YC 與他共同創辦的 Initialized 都是投資方，所以他對 company brain 有直接的商業利益。
- 產出倍數是自述：2013 年每天約 14 行可用的 logical lines，現在約 400 倍，自己打折後說下限 8 倍、中間值 80 倍（[2:28](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=148s)）。閱讀頁註明沒有量測方法，也沒有折算過程。Tan 另有一份[公開算法](https://github.com/garrytan/gstack/blob/main/docs/ON_THE_LOC_CONTROVERSY.md)：比較他自己在 2013 全年與 2026 前 108 天、每天新增的非空白非註解行數，原始差距 810 倍；假設 AI 程式碼冗長 2、10、100 倍，得到 408、81、8 倍，與演講的三個數字吻合。所以 8 倍下限是假設的折扣，不是量測；他自己也承認品質調整後的生產力尚未證明（作者自報，多數 repo 私有，外人無法完整重算）。
- 現成的通用 skill 包不等於變強：Tan 團隊[自測](https://github.com/garrytan/gstack-evals/blob/main/wiki/board/2026-11-19-geva-540-skill-pack-h2h-results/README.md)他的 skill 包 gstack，100 個一般 GitHub bug 與功能，Claude Opus 5.5 裝了修好 58 個，不裝時 99 個有效題修好 61 個，看不出提升。這只測單一模型修碼，沒測公司專屬流程寫成 skill 的效果。
- YC 的數字是講者口述：Winter '25 梯次四分之一的公司 codebase 有 95% 由 AI 產生，有 94 家 YC 公司營收超過 $100 million。Tan 自己說無法證明 AI 產碼造成成長（[3:45](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=225s)）。
- 公司案例與公司自己的說法有出入，兩者並列：Tan 說 Retell 是 $60 million、約 40 人；閱讀頁查到 Retell 的公告寫 $60 million ARR、35 名員工。Emergent 是 Tan 說的公開上線八個月達九位數 ARR、ARR $15 million 時只有 15 人；閱讀頁提醒 ARR 是年化數字，不是已實現的年營收。
- 記憶衛生三項只有原則：矛盾怎麼偵測、館員多久修一次、220,000 頁裡錯了多少，都沒有資料。GBrain 後來公開的[自家評測](https://github.com/garrytan/gbrain/blob/master/README.md#where-gbrain-still-loses)顯示過期與矛盾仍是弱項：事實被改動過的題目答對 29.7%，一般 hybrid 檢索是 53.6%；來源互相矛盾的題目答對 66/80，直接用 grep 查檔案是 79/80。知識常變動的公司，採用前應先拿這兩類題目測（專案方自測、合成資料、較早的版本與模型；專案說改送相關段落後，矛盾題在 2 萬字元以上的長頁面可補回一部分差距，但短頁面沒有這項改善，目前的預設設定也還沒量測）。
- 勿引用：Codex 能做到這套的 90%（[17:56](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1076s)），閱讀頁註明沒有評估依據。一百萬 token 約三本書是示意，沒有附檢索評測。Miller 的論文談的是依任務而定的限制與 chunking，閱讀頁指出它不支持「人只能記七位數」或電話號碼長度由來的說法。
- 結尾的例子是一位父親為兒子的罕見癲癇建了 80,000 個 markdown 檔的資料庫（[18:52](https://www.youtube.com/watch?v=eBUyTS7SzV4&t=1132s)）；閱讀頁註明這只說明研究能觸及的範圍，不代表有治療結果。

Tan 的 knowledge wiki 加館員，和 [[LLM-Wiki-知識管理模式]] 整理的 Karpathy 模式是同一類做法：新來源進來時整合進既有頁並標記矛盾，再定期健檢；Tan 多了 hot 與 cold 的分層，以及 skill 這條線。[[Agent-維護知識庫的已知失效模式]] 是反面材料：那頁第 3 條記自動矛盾偵測並不可靠，第 6 條記 agent 會不成比例地引用自己寫的文件；Tan 的 contradiction checks 與多數由 agent 寫成的 220,000 頁正落在這兩條上，演講沒有交代怎麼驗。GBrain 已列入 [Memory Atlas](https://www.memoryatlas.dev/families/filesystem-markdown) 這個記憶框架目錄，可從那裡回查它和其他記憶工具的定位。跨場對照見 [[AI-Engineer-演講精華-記憶與領域知識]]。
