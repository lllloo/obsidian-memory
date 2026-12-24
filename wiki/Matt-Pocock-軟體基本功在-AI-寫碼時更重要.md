---
title: Matt Pocock 軟體基本功在 AI 寫碼時更重要
description: 反對只改規格不看程式碼的 specs-to-code，把 AI 寫碼的幾種失效各對回一本老書，給出問答對齊、共同語言、TDD、深模組與介面自己設計五個做法
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/v4F1gFy-hqg-software-fundamentals-for-ai-coding
published: 2026-04-23
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - testing
  - skill
---

# Matt Pocock 軟體基本功在 AI 寫碼時更重要

規格寫好交給 AI 產碼，出問題就回頭改規格再產一次，程式碼不必看。Matt Pocock 照這個 specs-to-code 的做法試過，結果是每跑一次程式碼就更差（[1:58](https://www.youtube.com/watch?v=v4F1gFy-hqg&t=118s)）。[[AI-Engineer-Pocock-Software-Fundamentals-Matter-More-Than-Ever]] 是他在 AI Engineer Europe 2026（2026 年 4 月）的短講，影片同月 23 日上架，不到二十分鐘。

## 主張：程式碼沒有變便宜

他起初以為要修的是「編譯器」，也就是想辦法用英文跟 LLM 講清楚好程式庫長什麼樣。回去翻 John Ousterhout 的 A Philosophy of Software Design 與 The Pragmatic Programmer 後，他把看到的現象對上 software entropy：每次修改都只顧眼前那個需求，設計就一點一點散掉（[3:10](https://www.youtube.com/watch?v=v4F1gFy-hqg&t=190s)）。

他因此反對「code is cheap」這個說法（[3:55](https://www.youtube.com/watch?v=v4F1gFy-hqg&t=235s)）："bad code is the most expensive it's ever been"。理由是 AI 在好的程式庫裡表現很好，難改的程式庫拿不到這份好處。

## 失效模式與對應的老概念

投影片的失效模式編到 #6，raw 裡看得到的 tip 有五個；下表依口述順序整理，中間沒有逐一標號的部分不補編號。

| 失效 | 借用的概念 | 做法 |
|---|---|---|
| AI 做出來的東西和我想的不一樣 | Frederick P. Brooks 的 design concept；Pragmatic Programmer 的「沒有人確切知道自己要什麼」 | Grill Me skill：要 AI 逐一追問計畫的每個分支，直到雙方理解一致，再把對話轉成 PRD，小改動直接轉成 issue（[5:53](https://www.youtube.com/watch?v=v4F1gFy-hqg&t=353s)） |
| AI 講得又長又對不上 | Domain-driven design 的 ubiquitous language | 一個 skill 掃程式庫的用詞，產出 `UBIQUITOUS_LANGUAGE.md` 的術語表，規劃時人和 AI 都開著它（[8:57](https://www.youtube.com/watch?v=v4F1gFy-hqg&t=537s)）。**已被取代（2026-12-24）**：這個 skill 已移除，由 `/domain-modeling` 接手，術語在追問過程中逐條寫進 `GLOSSARY.md`（[CHANGELOG](https://github.com/mattpocock/skills/blob/main/CHANGELOG.md)；官方一手、未實測） |
| 做對了東西但跑不動 | Pragmatic Programmer 的 outrunning your headlights | 靜態型別、前端給瀏覽器存取、自動化測試，再用 TDD 逼模型一小步一小步走（[11:08](https://www.youtube.com/watch?v=v4F1gFy-hqg&t=668s)） |
| 測試難寫、AI 在程式庫裡迷路 | Ousterhout 的 deep modules | `/improve-codebase-architecture`：找出相關的程式碼，包進介面簡單的大模組（[14:21](https://www.youtube.com/watch?v=v4F1gFy-hqg&t=861s)） |
| 出貨變快，腦子跟不上（投影片標為 #6） | 把深模組當 gray box | 介面自己設計並從外面測，實作交給 AI（[15:34](https://www.youtube.com/watch?v=v4F1gFy-hqg&t=934s)） |

幾個細節：

- **Grill Me 與 plan mode**。他說這幾行指示會讓 AI 問四十、六十題，也有人被問到一百題（[6:17](https://www.youtube.com/watch?v=v4F1gFy-hqg&t=377s)）。他個人認為這比當時 Claude Code 的 plan mode 好，原話是 "Plan mode is extremely eager to create an asset"（[7:04](https://www.youtube.com/watch?v=v4F1gFy-hqg&t=424s)）：先有共同理解，再產文件。閱讀頁補充，他沒有說計畫或需求文件不必要。2026-12-24 查到的現況：[README](https://github.com/mattpocock/skills/blob/main/README.md) 把 `/grill-me` 留給非程式用途，程式專案改用 `/grill-with-docs`，追問方式相同，另會更新術語表與 ADR；之後接 `/to-spec` 與 `/to-tickets`，取代當時產 PRD 與 issue 的 skill。
- **共同語言的效果怎麼看出來的**。他讀模型的 thinking trace，觀察到規劃變好、思考沒那麼囉嗦、實作更貼近計畫（[9:23](https://www.youtube.com/watch?v=v4F1gFy-hqg&t=563s)）。他也說自己對 DDD 還在摸索。
- **回饋速度**。模型常常一口氣寫一大段才想到要跑型別檢查或測試。他引的話是 "The rate of feedback is your speed limit"（[10:50](https://www.youtube.com/watch?v=v4F1gFy-hqg&t=650s)）。
- **TDD 後來變成有保留的推薦**。他在 2026-09 的[訪談](https://newsletter.pragmaticengineer.com/p/ai-skills-with-matt-pocock)仍推薦 TDD，但說它對 agent 有點瞄錯問題，agent 真正需要的是回饋迴圈；沒用 TDD 時，他會要 agent 證明「沒有這個改動就會失敗」（個人看法，沒有量測）。現行 [`tdd`](https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/SKILL.md) skill 也只留紅、綠兩步，重構移到 review 階段。
- **測試為什麼難**。要測多大的單位、哪些要 mock、測哪些行為，三個決定互相牽動（[11:41](https://www.youtube.com/watch?v=v4F1gFy-hqg&t=701s)）。他的結論是好測的程式庫就是好程式庫，所以回到模組設計。
- **深與淺**。深模組是簡單介面後面藏很多功能；淺模組是功能少、介面複雜，程式庫裡滿是小塊，AI 得一塊一塊走，常常來不及找到對的那塊（[12:59](https://www.youtube.com/watch?v=v4F1gFy-hqg&t=779s)）。

## 介面歸人，實作可以放手

第五個 tip 的原話是 "Design the interface, delegate the implementation"（[16:26](https://www.youtube.com/watch?v=v4F1gFy-hqg&t=986s)）。他說把模組當 gray box 讓他的腦子省力很多：只要知道模組的用途、介面設計得好、外面有可測的邊界，裡面不必細看。他同時畫了界線，金融這類功能不能這樣處理（[16:00](https://www.youtube.com/watch?v=v4F1gFy-hqg&t=960s)）。

這個分工的前提是人隨時知道系統有哪些模組。他把模組與介面放進共同語言，也寫進 PRD：每份 PRD 要說明動到哪些模組、介面怎麼改（[16:42](https://www.youtube.com/watch?v=v4F1gFy-hqg&t=1002s)）。

收尾引 Kent Beck 的 "Invest in the design of the system every day"（[16:55](https://www.youtube.com/watch?v=v4F1gFy-hqg&t=1015s)），並說 specs-to-code 等於從設計撤資。他給 AI 的定位是很能幹的戰術程式設計師，像前線的士官；戰略層要有人想，那個人是工程師自己（[17:16](https://www.youtube.com/watch?v=v4F1gFy-hqg&t=1036s)）。

## 強度與限制

- 講者以教學為業，開場提到他在教一門叫 Claude Code for Real Engineers 的課，結尾介紹自己的 skill repo 與 aihero.dev 電子報。五個做法裡四個對應他自己發布的 skill。
- 全部是個人經驗。specs-to-code「越跑越差」沒有說明試了多久、用什麼專案；共同語言的效果來自他讀 thinking trace 的印象；沒有對照或量測。
- 勿引用：他說放 Grill Me 的 repo 有 "thirteen thousand stars or something"，口述自帶不確定，閱讀頁沒有採用這個數字。
- plan mode 的評語是對 2026 年 4 月的 Claude Code 說的，功能行為以官方文件為準。

## 相關頁面

- 同場工作坊 [[Matt-Pocock-從點子到-AFK-實作的完整工作流]] 把這五個做法接成一條可以照跑的流程，並示範測試全過但功能壞掉的情況。
- [[Matt-Pocock-的-PR-瓶頸解法]] 是同年稍晚的一場，把深模組用在另一個問題上：讓測試集中在小介面，減少會說謊的測試，再接上三層 review。
- [[Max-Kanat-Alexander-程式碼品質為何仍關鍵]] 從「能否理解與安全修改」定義品質，和本場「難改的程式庫拿不到 AI 的好處」方向一致，可互相補充。
- [[Uncle-Bob-的不讀碼約束閘門]] 檢驗的是更徹底的版本：完全不讀 agent 產的程式碼，只靠測試與度量包圍。Pocock 的 gray box 只用在非關鍵模組，而且介面仍由人設計，可拿該頁列的弱點來檢查自己放手的範圍。
- 跨場對照見 [[AI-Engineer-演講精華-規格-規劃與軟體基本功]]。

同講者在本批的另外兩場：[[Matt-Pocock-從點子到-AFK-實作的完整工作流]]（同一場活動的工作坊）、[[Matt-Pocock-用四項清單檢查-agent-skill]]（同年年中談 skill 設計）。
