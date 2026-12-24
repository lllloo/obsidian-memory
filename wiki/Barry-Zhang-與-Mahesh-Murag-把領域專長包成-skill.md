---
title: Barry Zhang 與 Mahesh Murag 把領域專長包成 skill
description: Anthropic 兩位 Agent Skills 作者說明 skill 為何只是資料夾、腳本怎麼當工具、分段載入，以及和 MCP 的分工與待補的評測與版本管理
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/CEvIs9y1uog-agent-skills
published: 2025-12-09
parent: "[[wiki/01.index]]"
tags:
  - skill
  - ai-agent
---

# Barry Zhang 與 Mahesh Murag 把領域專長包成 skill

每個領域都要重做一個 agent 嗎？Anthropic 的 Barry Zhang 與 Mahesh Murag 在 [[AI-Engineer-Zhang-Murag-Dont-Build-Agents-Build-Skills]] 的答案是不用：底下的 agent 可以共用，要補的是各領域的做事方法。這場出自 AI Engineer Code 2025（2025-11-19 至 22），影片 2025-12-09 上架。兩人開場自述是 Agent Skills 的作者，演講時距 Skills 發表五週；文中的產品狀態都是當時的情況。

## 缺的是專長

Zhang 先講他們想法的轉變（[1:20 起](https://www.youtube.com/watch?v=CEvIs9y1uog&t=80s)）。過去認為不同領域的 agent 長得很不一樣，各要一套工具與 scaffolding。做出 Claude Code 之後才發現它其實是通用 agent，原話是 "code is not just a use case, but a universal interface to the digital world"。產一份財報的步驟是呼叫 API 取資料、把資料整理進檔案系統、用 Python 分析、再輸出成文件，全程都是寫程式；核心 scaffolding 可以薄到只剩 bash 與檔案系統（[2:04](https://www.youtube.com/watch?v=CEvIs9y1uog&t=124s)）。

接著的問題是領域專長（[2:14](https://www.youtube.com/watch?v=CEvIs9y1uog&t=134s)）。他的比喻：報稅要找有經驗的稅務專業人員，不找一位從第一原理重新推導稅法的數學天才，因為要的是穩定執行。當時的 agent 像後者，有三個缺口：一開始拿不到足夠的脈絡、吸收不了組織的專長、不會隨時間變好。

## Skill 是資料夾

定義只有一句（[2:56](https://www.youtube.com/watch?v=CEvIs9y1uog&t=176s)）：skill 是一組整理好的檔案，把可組合的程序性知識包給 agent。講者強調刻意做得簡單，人和 agent 都能建立；可以進 Git、丟雲端硬碟、壓縮後傳給同事。

**腳本當工具**（[3:33](https://www.youtube.com/watch?v=CEvIs9y1uog&t=213s)）。Zhang 列出傳統工具的三個問題：說明寫得含糊、模型卡住時改不了工具、定義永遠佔著 context。放在檔案裡的程式碼自帶說明、可以修改、用到才載入。例子是他們一再看到 Claude 重寫同一支替投影片套樣式的 Python 腳本，於是請 Claude 把它存進 skill，之後直接執行（[4:03](https://www.youtube.com/watch?v=CEvIs9y1uog&t=243s)）。

**分段載入**（[4:30](https://www.youtube.com/watch?v=CEvIs9y1uog&t=270s)）。目的是讓 context 放得下數百個 skill：

| 層 | 什麼時候進 context | 內容 |
|---|---|---|
| metadata | 一開始就在 | 只表示這個 skill 存在 |
| `SKILL.md` | agent 判斷需要時才讀 | 核心指示，加上資料夾其餘內容的目錄 |
| 其餘檔案 | 依目錄按需取用 | 腳本、文件、素材 |

metadata 也有上限（2026-12-24 查）：Claude Code 的 skill 清單[預算是 context window 的 1%](https://code.claude.com/docs/en/skills#skill-descriptions-are-cut-short)，超出時從最少叫用的 skill 開始拿掉描述，這些 skill 就較難自動觸發。裝很多時可用 `/skill-doctor` 找出該關掉的（官方文件）。

## 生態與架構

Murag 說發表五週後已有數千個 skill（[4:59](https://www.youtube.com/watch?v=CEvIs9y1uog&t=299s)），分三類：

| 類型 | 用途 | 當時的例子 |
|---|---|---|
| 基礎 skill | 補通用或領域能力 | Anthropic 的 Office 文件 skill；K-Dense 的科學研究 skill |
| 夥伴 skill | 教 agent 用好某個產品 | Browserbase 的 Stagehand；Notion 的工作區研究 |
| 企業與團隊 skill | 組織自己的做法與內部軟體用法 | Fortune 100 企業；服務數千到數萬名開發者的生產力團隊 |

他另外提三個趨勢：skill 越做越複雜，有的可能要數週到數月才做得出來並持續維護（[7:58](https://www.youtube.com/watch?v=CEvIs9y1uog&t=478s)）；開發者用 skill 串多個 MCP 工具，"MCP is providing the connection to the outside world, while skills are providing the expertise"（[8:27](https://www.youtube.com/watch?v=CEvIs9y1uog&t=507s)）；財務、招募、會計、法務這些非技術職能的人也在寫 skill。

整體架構是四塊（[9:17](https://www.youtube.com/watch?v=CEvIs9y1uog&t=557s)）：管 context 與 token 進出的 agent loop、提供檔案系統與讀寫程式能力的 runtime、對外連線的 MCP server、執行時才挑進 context 的 skill 庫。Murag 說 Anthropic 在 Skills 發表後隨即推出金融服務與生命科學兩套方案，各由一組 MCP server 加一組 skill 組成（[10:10](https://www.youtube.com/watch?v=CEvIs9y1uog&t=610s)）。

## 還沒做完的部分

講者把以下三項列為要投入的方向，演講時都還不是成品（[10:54 起](https://www.youtube.com/watch?v=CEvIs9y1uog&t=654s)）：

- **測試與評測**：agent 有沒有在對的時機載入對的 skill；裝上 skill 後的輸出品質有沒有達標。
  - 現況（2026-12-24）：兩套官方工具都能比較有無 skill 的差別。[skill-creator plugin](https://code.claude.com/docs/en/skills#run-evals-with-skill-creator) 適合在對話中修改單一 skill；[`claude plugin eval`](https://code.claude.com/docs/en/plugin-evals) 適合以 plugin 發佈的 skill，可擋 CI（官方文件，未實測）。
- **版本管理**：skill 一改，agent 的行為跟著改，需要可追溯的沿革。
- **明示相依**：讓 skill 能宣告它依賴哪些 skill、MCP server 與環境裡的套件，換環境時行為才可預期。

版本與相依的現況（2026-12-24）：要鎖版本，Claude API 的 [Skills API](https://platform.claude.com/docs/en/build-with-claude/skills-guide) 可釘住特定版本，不指定就跟著最新版走；要宣告相依，Claude Code 的 plugin 可[列出依賴的其他 plugin 與版本範圍](https://code.claude.com/docs/en/plugins/dependencies)。[Agent Skills 規格](https://agentskills.io/specification)本身仍沒有正式的版本欄位，`metadata` 裡可以自己寫版本，但規格沒有定義工具要怎麼處理；相依只有選填的 `compatibility`，用一段文字寫需要的系統套件或網路，不能宣告依賴哪些 skill。

## 當成持續學習的一步

Zhang 的說法是（[13:20 起](https://www.youtube.com/watch?v=CEvIs9y1uog&t=800s)）：格式固定後，Claude 寫下的東西未來的自己能直接用，學到的東西因此可以轉移。目標是和你共事到 day 30 的 Claude 比第一天好很多，而且當時 Claude 已能用 skill-creator 這個 skill 自己建 skill（[14:18](https://www.youtube.com/watch?v=CEvIs9y1uog&t=858s)）。他同時畫了界線：skill 只存用得上的程序性知識，不涵蓋所有記憶（[13:44](https://www.youtube.com/watch?v=CEvIs9y1uog&t=824s)）。

結尾的類比（[14:38](https://www.youtube.com/watch?v=CEvIs9y1uog&t=878s)）：模型像處理器，agent runtime 像作業系統，skill 是應用程式層；少數公司做前兩者，多數開發者的價值在應用層。

## 強度與限制

- **利益關係**：兩位講者是 Anthropic 員工，介紹的是自己設計的格式，生態案例也由他們挑選。
- **沒有成效數據**：官方閱讀頁明寫這場的主張是架構層面的，逐字稿沒有效能提升、對照評測或金融與生命科學方案的實作細節。「數千個 skill」「數千到數萬名開發者」是講者口述的約略說法，沒有來源。
- **願景多於現況**：評測、版本、相依三項在演講時是待辦；跨組織共享的知識庫與 day 30 曲線是目標，不是量測結果。
- **Claude 能自己寫 skill，不代表寫了就有用**：[SkillsBench](https://arxiv.org/html/2602.12670v4) 讓 agent 解題前先用 skill-creator 自寫 skill、不經人審，三組配置的通過率都比不用 skill 低 8.1 到 11.5 個百分點，人工整理的 skill 則高 18.2 到 24.8（單一 preprint 的診斷性實驗，和講者說的長期累積不同）。自動產生的 skill 值得先人審再留用。
- **可能過時的類別**：2025 年 11 月的演講，skill 的載入細節、生態規模、夥伴名單、評測與版本工具的進度都可能已變，以官方文件為準。

## 相關頁面

- 跨場對照見 [[AI-Engineer-演講精華-skill-與-Claude-Code-的設計]]，同批的 Matt Pocock 一場把這裡沒談的「skill 怎麼寫才好」補成四項清單。
- [[Philipp-Schmid-別在沒有-evals-前上線-skill]]：延伸。這場把 skill 評測列為待辦，Schmid 在 2026 年給出負向測試、刪 no-op 等具體做法。
- [[Agent-Skill-腳本路徑的規範與實況]]：補充。「腳本當工具」落到實作時，`SKILL.md` 裡的腳本路徑相對於誰，規範與 harness 的行為並不一致。
- [[Building-Effective-Agents-Anthropic]]：脈絡。raw 的 Related talks 列出 Zhang 先前在同一頻道講的〈Building Effective AI Agents〉；該頁整理的是名稱相近的 Anthropic 文章，主張由簡入繁，本場把「簡單」推到只剩 bash 與檔案系統。

Zhang 同年 2 月的單人演講見 [[Barry-Zhang-先問該不該做-agent-再求簡單]]，談何時值得做 agent 與怎麼保持簡單。
