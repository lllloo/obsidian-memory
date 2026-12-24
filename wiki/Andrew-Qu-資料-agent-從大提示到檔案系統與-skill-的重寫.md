---
title: Andrew Qu 資料 agent 從大提示到檔案系統與 skill 的重寫
description: Vercel 資料 agent D0 的五個版本：貼 schema、串接專職 agent、單一 agent、沙箱檔案系統、蒸餾 skill，再整理成框架 Eve
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/9dYcwOkpCE8-we-solved-agent-building
published: 2026-09-15
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - agent-framework
  - skill
---

# Andrew Qu 資料 agent 從大提示到檔案系統與 skill 的重寫

Vercel 的資料團隊人少，行銷與業務每丟來一個問題，資料科學家就得放下手上的事去寫查詢、整理結果、回報。Vercel 的 Andrew Qu（閱讀頁稱他 Chief of Software）在 AI Engineer World's Fair 2026（2026-06-29 至 07-02）講了他和資料 VP 怎麼把這整段工作交給一個叫 D0 的 agent，影片 2026-09-15 上架，約 17 分鐘，原料見 [[AI-Engineer-Qu-How-We-Solved-Agent-Building]]。D0 前後重寫好幾次，最後一次是用演講兩週前發表的自家框架 Eve。模型與產品都是演講當時的狀態。

## 五個版本

| 版本 | 做法 | 結果或卡住的地方 |
|---|---|---|
| 大提示（[3:46](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=226s)） | 把 Snowflake schema 整份貼進 system prompt，加上問題，一次呼叫產生 SQL | Qu 自己複製 SQL 去跑，只驗證了模型寫得出能用的 SQL |
| 串接的專職 agent（[4:48](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=288s)） | query、planning、SQL、reporting 各一個 agent，各有專屬 prompt 與限定工具 | 從問題到答案能自動跑完；但下一棒只拿到摘要和一小段前文 |
| 單一 agent 多模式（[5:47](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=347s)） | 一次呼叫，步數上限他說大概 100，依階段切換 prompt 與可用工具，共用同一份 context | 執行或 join 出錯時能回頭重新探索；給少數可信同事試用後評價很差 |
| 檔案系統 agent（[7:48](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=468s)） | 在 sandbox 裡放整份 semantic layer，給 bash、grep、讀寫檔，再加少數 Vercel 專用工具 | Qu 說 eval 分數大約翻倍，之後開放給更多同事 |
| 加上 skill（[10:17](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=617s)） | 排程工作把近期查詢蒸餾成 skill | 當時約有 100 個 skill |

第三版的試用回饋（[7:17](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=437s)）是「awful」。團隊原本以為通過 30% 的 eval 已經不錯，閱讀頁引的原話是 "we thought we were cooking"；同事問的卻是團隊沒預料到的問題，一題一題手動補情境看起來補不完。

## 為什麼換成檔案系統

轉折是 Claude Code 搭配當時的 Opus 4.5。Qu 說它能答出自家手工 agent 答不出的多數問題，回頭檢討後認為差別在環境：一組很少的工具（列檔、讀檔、跑 bash），都是模型訓練時就熟的操作，harness 不替模型規定每一步怎麼查，讓它自己探索、把中間結果寫下來。投影片上的一句話是 "You can just use a File System"。

以 join 選錯為例：串接版的下一棒看不到前面為何這樣選；單一 agent 版能回頭，但只能透過窄的 schema 工具查；檔案系統版可以直接 grep 整份定義，找出自己誤解了哪個關係。

實作他形容得很小（[9:35](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=575s)）：把一個 bash 工具接上 sandbox，再把檔案掛進去讓 agent 讀、寫、執行。投影片上是 Vercel 部落格文章的標題〈We removed 80% of our agent's tools〉。Qu 說寫那篇文章的那一週，它佔了 vercel.com 流量的 70%。

閱讀頁的編輯補充：分數翻倍發生在「單一 agent → Claude Code SDK → 自製檔案系統 agent」這段，模型和 harness 都換了，演講沒有能拆開兩者貢獻的評估方法。

Qu 在[那篇文章](https://vercel.com/blog/we-removed-80-percent-of-our-agents-tools)裡給了另一組對照：5 題代表性查詢，舊架構成功 4 題、檔案系統版 5 題，平均時間從 274.8 秒降到 77.4 秒，token 少 37%。文中新舊兩版的範例程式都用 Opus 4.5，看起來是只換架構；但這是廠商自測，成功率只差 1 題，不能當定論。

文章也寫明成立前提：他們的 semantic layer 本來就命名一致、定義清楚。資料層若滿是舊命名和沒寫下來的 join，直接給檔案存取「只會更快得到錯的查詢」（講者經驗，無對照數據）。

## 重複的查詢變成 skill

開放全公司後每天有數千筆查詢，問的是客戶指標、業務指標、npm 下載數這類問題。Qu 發現很多查詢形狀相同：彙總就那幾種做法，查產品、查帳單也是。排程工作拿最近的查詢試著蒸餾成 skill。原本每次 agent run 只有 semantic layer 和 system prompt 可以起步，有了 skill 就帶著先前做過的脈絡開始。

閱讀頁指出兩個缺口：跨 run 留下來的是檔案，不是重新訓練模型；skill 怎麼驗證、怎麼挑選，演講沒有說。挑選這部分，Qu 在 [Anthropic 的訪談](https://claude.com/customers/vercel-qa)裡補了答案：靠寫得很具體的名稱與描述讓模型對應，例如直接取名 "aggregating product metrics month over month"；約 100 個 skill 時還沒遇到互相衝突，但他說仍在摸索（單一團隊經驗，無量測）。

## Eve：把這條路寫成檔案慣例

做 Eve 的理由（[11:38](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=698s)）：D0 每個階段都有同事拿去 fork，繼承的是當時那一版架構。Qu 想讓後來的人從最後一個心得起步。他拿 Next.js 類比（[12:09](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=729s)）：開發者只要照慣例建 skills、tools、channels 三個資料夾，框架負責組成 agent。

| runtime 的責任 | Vercel 託管時用什麼 |
|---|---|
| Durability | Vercel Workflows：記下進度，訊息之間可以暫停，收到新訊息再接續 |
| 隔離執行 | Vercel Sandbox |
| 模型存取 | 可換模型介面，含 OpenAI Responses API 的 adapter |
| Connections | Vercel Connect 產生短效 token（閱讀頁寫 OAuth token，機器逐字稿作 "ODC tokens"） |

Qu 說 Eve 以開源為前提設計，可以換上 Postgres、OpenAI Responses API、Docker 等 adapter，也能自架。Channels 由 Chat SDK 接到 Slack、GitHub。D0 用 Eve 重寫後只剩 system instructions、幾個 skill 和幾個工具。部署到 Vercel 會附觀測介面（[14:44](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=884s)），可看每次 run、工具呼叫、每一步與估計成本。

一家 beta 夥伴用 Eve 重做了測試網站服務的 agent。這段有幾個版本，數字**勿引用**：

- Qu 口頭只說比現成的 Claude Code 步數少、成功率好、洞察較多。
- 投影片上是該公司（閱讀頁作 Ora）的社群貼文：用 Fable 與 Haiku 測，Eve 做的 agent 步數少 7%，native success 約為 Claude Code 的兩倍。
- 閱讀頁正文說這是沒有數字與測試條件的質性比較，只能說明講者想主張什麼。
- Vercel 後來的[客戶案例](https://vercel.com/customers/how-ora-benchmarks-every-major-ai-agent-on-vercel)（2026-08-21）補了部分條件：數百次真實網站任務，兩邊用相同模型。「兩倍」指在客戶自己網站上完成、沒有退回網頁搜尋的任務數，不是整體成功率；Ora 是 Vercel 的設計夥伴，自家 agent 也跑在 Eve 上，不算中立評測。

## 差別在公司自己的知識

[15:30](https://www.youtube.com/watch?v=9dYcwOkpCE8&t=930s) Qu 說做 D0 之前，Vercel 試過幾家能連 Snowflake 跑查詢的垂直 agent 產品。自家 agent 好用的原因是它知道公司的事：客戶有網站和 web properties，哪些東西連到哪些東西、什麼時候該查什麼。他的建議是現成產品可以試，要更深的價值就自己做，把公司知識盡量放進去。

他說 Vercel 當時約有 20 個找到用途的內部 agent，例子有行銷回顧、找出該聯絡誰、法務收到新談判時的第一版合約 redline。資料團隊省下的時間拿去改善 Snowflake 效能、補缺的資料來源；演講沒有量測省了多少小時。

## 強度與限制

- 講者是 Vercel 員工，整場在介紹剛發表的自家框架與一串自家產品（AI SDK、Sandbox、Workflows、Connect、Chat SDK）。
- 演講的 eval 數字只有「30%」與「大約翻倍」，沒有題數、評分方式與前後條件；翻倍期間模型也換了。
- 70% 流量、每天數千筆查詢、約 100 個 skill、約 20 個 agent 都是講者自述，沒有儀表板或資料。
- skill 由排程自動蒸餾，演講與訪談都沒有說明錯的 skill 怎麼被發現。
- 「建議自己做」來自 Vercel 一家的經驗，閱讀頁也註明這不是跨組織的比較。

跨場對照見 [[AI-Engineer-演講精華-MCP-與-agent-平台]]。既有頁：[[Owen-Kephart-用-eve-打造公司共用的-Slack-agent]] 是同年 12 月上架的另一場 Vercel 演講，補上這場沒展開的部分：共用 agent 用誰的憑證、等核准時怎麼釋放算力、憑證為何不放進沙箱。[[Context-優先與多-agent-的適用邊界]] 主張能力來自 context、編排是另一回事，D0 從串接 agent 改回單一 agent 的經過可當一個支持的案例。[[Philipp-Schmid-刪掉九成-harness-反而更好]] 是提醒：那場的數據裡純 Bash 的 harness 反而最貴，刪工具之後要連成本一起量。
