---
title: Dex Horthy 軟體工廠的十二條做法與反 slop 宣言
description: 從 Slop Code Bench 的逐關演化成績談起，列出起工與回壓、依預期痛苦決定規劃深度、確定性檢查等十二條，並發表反 slop 宣言
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/-NFMsM2y0Vk-12-rules-software-factory-that-doesnt-ship
published: 2026-11-24
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - testing
---

# Dex Horthy 軟體工廠的十二條做法與反 slop 宣言

Coding agent 可以讓今天的測試全過，同時留下讓下一個功能更難加的抽象。這場的重點：

- 無人看管的模型不擅長長期維持程式庫品質，要活三到六個月以上的系統，人得保有對它的理解。
- 規劃深度看「之後要改的機率乘上改起來多難」，不是越多越好。
- 重複的審查意見寫成確定性檢查；怎麼算正確只有自己的團隊能定義，買不到。

Dex Horthy 在 [[AI-Engineer-Horthy-12-Rules-for-a-Software-Factory]] 先澄清立場（[1:35 起](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=95s)）：前一場〈Why Software Factories Fail〉（深讀見 [[Dex-Horthy-軟體工廠為何失敗與訓練訊號的缺口]]）讓他被當成反軟體工廠的人，他說自己其實喜歡軟體工廠，要講的是哪些做法會讓它失敗。這和 [[Ross-Cefalu-與-Dex-Horthy-從提示轉向委派]] 記下的同一段澄清一致。本場前半給十二條做法，後半發表 Anti-Slop Manifesto。

## 要對付的問題：程式庫逐關變差

他這次帶了 Slop Code Bench 的數據（[6:24 起](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=384s)）。這個 benchmark 分 checkpoint 逐次給需求，每個新需求都落在上一關留下的程式碼上，量的是模型**演化**程式庫的能力。一次拿到完整需求時，模型可以繞著全部需求設計；逐關給時，新功能會暴露先前的壞抽象。

- 成績很低：閱讀頁寫他引用的最佳成績約 16%。逐字稿是「GPT 5.5 拿 15%、Astra 16.3」，後者他自己加了 "I think"。這是 strict 通過率，當關與先前各關的測試要全過才算，不是程式碼品質分數。Astra 不計舊關測試時是 [31.63%](https://www.scbench.ai/leaderboard)，只看規格明講的功能則有 [69.39%](https://github.com/humanlayer/advanced-context-engineering-for-coding-agents/blob/main/benchmarking-new-models-on-slop-code-bench.md)（只跑一次）：主要功能多半做得出來，掉分的是邊角情況和舊行為。
- 除了總分，還看 cyclomatic complexity、高複雜度函式占比、每個 symbol 的行數。共 200 條自訂規則，其中 50 條來自既有實務，其餘多半是拿模型寫的程式和 AI 出現前的 repo 比對出來的。
- 兩個 Python 習慣走向相反：模型學會用 exception 取代回傳 `(value, error)` tuple；`%` 字串格式化卻回來了。投影片圖說寫 Opus 5.5 XHigh 在 36 題中有 20 題偏好 `%`，Opus 4.6 是 0 題、4.7 是 3 題。
- 問題正往設計層移：他在台上展示的 [benchmark 作者文章](https://gabeorlanski.github.io/posts/slop-moves-up)指出，逐行的壞習慣明顯減少，新模型較常犯的是例外抓得太寬，以及手寫函式庫已有的功能；只簡短告知函式庫可用時，12 個模型各有 73%–100% 的解答這樣做。回壓檢查因此不能只靠行級 lint，還要查重造與被吞掉的例外（作者部落格，未同儕審查；後項只有 15 題）。

他的結論是第二條做法：無人看管的模型不擅長長期維持程式庫品質，要活三到六個月以上的系統，人得保有對系統與程式碼的理解。

## 十二條做法

投影片只在第 1、2、4、7、8、9 條標了編號，其餘編號是本頁依口述順序補上的。

| # | 做法 | 內容 |
|---|---|---|
| 1 | Loops = forward pressure + backpressure（[6:02](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=362s)） | forward pressure 是什麼讓工作自動開始：feature request 與事故直接進工廠，值班者被叫醒時看到的是一個提案修補的 PR。backpressure 是在人看到之前，讓 agent 靠 CI、linter、agent 審查與 agent 測試把容易修的先修掉 |
| 2 | Know your enemy | 見上節 |
| 3 | 先規劃再動工（[9:27](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=567s)） | 產碼變快後，確認有沒有做對仍要幾小時到幾天，先對齊能省一輪實作、測試與審查 |
| 4 | Don't over-plan（[10:08](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=608s)） | 用 expected pain 決定規劃深度：之後要改的機率乘上改起來多難。按鈕顏色看到再改，資料庫 schema 要在動工前審 |
| 5 | 用畫面對齊（[11:02](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=662s)） | 他的 `show me` skill 讓 agent 產 HTML mockup、表格與圖表，取代整面文字 |
| 6 | 讓 agent 能測自己的成果 | 瀏覽器、截圖、影片、`curl`；iOS app 要有能 build、run、test 的環境 |
| 7 | Fight slop with deterministic tools（[11:37](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=697s)） | TypeScript 用 Anti-Slop repo 的約 100 條規則與 Factory 的 ESLint plugin；Python 可取用 Slop Code Bench 的品質規則。工具現況見表下 |
| 8 | Slop is a tool | 放在 feature flag 後面的粗糙原型，用來先確認有沒有人要這個功能 |
| 9 | Let models experiment | 讓模型接上 PostHog、Statsig 或 LaunchDarkly 這類 feature flag 系統，自己試、看成效再決定留什麼 |
| 10 | 隨時間累積 | 口述只有一句 "eval everything, learn from past sessions"；閱讀頁補的例子是把先前 session 的失敗變成 eval case |
| 11 | Unify your forge（[12:42](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=762s)） | 規格、計畫、設計、session 要和程式碼放得夠近，能從一個變更追回當時的決定。反例是兩個人在 Slack 來回轉貼各自 agent 的回答 |
| 12 | 不是什麼都買得到（[13:52](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=832s)） | VM、harness、control plane 可以買；什麼算正確、怎麼測，只有熟悉各 repo 的團隊能定義 |

第 4 條的投影片示例：2 分鐘的 prompt 有 50% 機率要重做，5 小時的 spec 剩 10%，20 小時手寫約 0%（只排除 agent 造成的重做）。前 5 小時就去掉約 80% 的 expected pain，之後趨平。

第 7 條點名的工具，2026-12-24 查到的現況（各 repo README，未實測）：

- [Anti-Slop](https://github.com/dmmulroy/anti-slop) 已在 11-20 請人優先改用 [cloudflare/oxlint-config](https://github.com/cloudflare/oxlint-config)。
- [Factory plugin](https://github.com/Factory-AI/eslint-plugin) 自述不打算維護，建議參考後自寫規則。
- Python 可直接跑 [scb-check](https://github.com/gabeorlanski/scb-check)。

## Anti-Slop Manifesto

[14:20 起](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=860s)，他和幾位講者、與會者共同發起[宣言](https://slopmanifesto.com/)，把同一套想法推到軟體以外：

- **定義**：產出者花的力氣，比要求讀者花在理解上的力氣少，就是 slop。用了 AI 不等於 slop；把 AI 的產出轉手而不對品質負責才是。
- **不對稱**：一千行的 PR 或十頁文件的產出成本趨近零，審閱成本大致不變。
- **會累積**：留在知識庫、聊天與程式碼裡的 slop 會被下一個 agent 讀到並照抄；團隊裡 slop 越多，越沒人想清。
- **來源**：反覆繞過問題而不修、偏好新增而不刪減的工具，以及公司要求產出更多的壓力。
- **做法**：agent 寫的東西要轉給別人前，標明來源並自己先確認品質；收到沒審過的草稿，客氣地請對方先審。

審查位置（[18:17](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1097s)）：模型變強後，人可能不再讀大部分程式碼，改審計畫、設計或結果；agent reviewer、linter、verifier 有用但不足夠，審哪一部分看風險高低。他要團隊看的是出了什麼、誰在用、幫到什麼，行數、合併 PR 數與平行 agent 數只是活動量。

他一年前談研究、計畫與人審位置的版本見 [[Dex-Horthy-用刻意壓縮-context-在既有程式庫解難題]]。

## 強度與限制

- **利益關係**：他口述約一週前還是 HumanLayer 的 CEO，公司剛併入 Factory；第 5、7 條提到的是自己的 skill 與 Factory 的 plugin。十二條是經驗整理，沒有附成效數據。
- **Slop Code Bench 成績**：閱讀頁註明總分沒有拆出各 checkpoint 與品質指標的貢獻。模型名與分數雖來自機器逐字稿，兩者都對得上[官方榜](https://www.scbench.ai/leaderboard)（14.80 與 16.33，2026-12-24 查）。
- **Faros 研究（口述的「30% 的 PR 未經審查就合併」勿引用）**：可引用的是增幅，不是占比。[Faros 原文](https://www.faros.ai/blog/ai-acceleration-whiplash-takeaways)寫同一組織從 AI 採用最低到最高的期間，人與 agent 都沒審就合併的 PR 增加 31.3%；9 月的[後續報告](https://www.faros.ai/blog/ai-speed-trap-takeaways)寫 76.3%，比較的階段不同（廠商遙測，只有相關性）。閱讀頁寫的也是增加 31.3%，並註明講者沒交代樣本與比較基準。
- **「告訴 Fable 它擁有程式庫就會保持乾淨」（勿引用為已驗證做法）**：講者說還沒測，benchmark 當時還在跑；閱讀頁圖說的依據是 Anthropic 在小型任務上的測試。[官方提示指南](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2.md)的數字是：加上擁有權那句後，合併重複程式碼的 run 從不到 10% 升到約 75%，但輸出 token 多約 70%–80%，還會做沒人要求的改動；要最小改動時不要加（廠商自測，2026-12-24 查）。這不代表能長期乾淨：[SlopCodeBench 論文](https://arxiv.org/abs/2603.24755)發現，明示品質要求能改善起點，不影響逐關惡化的速度。
- **示例值**：重做機率 50%／10%／0% 是投影片上的假設例子，不是量測。`show me` 的安裝數，投影片是 37.3K、口述約 40,000。

第 4 條的判準和 [[單向門與雙向門-用可逆性決定驗證強度]] 同方向：兩者都把力氣放在收不回來的決定上，該頁另外要求退回路徑本身被測過。第 7 條和 [[Lauren-Tan-把糾正寫進程式庫]] 互相支持，都主張把重複的糾正放進 lint 這類 agent 繞不過的檢查。跨場對照見 [[AI-Engineer-演講精華-軟體工廠的規則與代價]]。
