---
title: Ivan Leo 把反覆糾正變成檢查與工具
description: 從 1,800 個 Antigravity 對話找出反覆糾正，依問題改成 lint、瀏覽器檢查或腳本，並用每日筆記補遠端 agent 的脈絡
created: 2026-12-18
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/GURwzKssTnk-afk-engineering-part-1-from-terminal-remote
published: 2026-12-09
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
---

# Ivan Leo 把反覆糾正變成檢查與工具

同一句審查意見講到第三次，就該問這個糾正應該放在哪裡，讓下一個 agent 自己用得到。Google DeepMind 的 Ivan Leo 在 [[AI-Engineer-Leo-AFK-Engineering-Part-1-From-Terminal-to-Remote-Agents]] 回顧半年、約 1,800 個 Antigravity 對話（逐字稿原話 "one thousand eight hundred threads"），用 Gemini 4 Carbon 整理自己的使用模式。這是 AFK Engineering 系列第一場，後兩場見 [[Philipp-Schmid-用-Gemini-Managed-Agents-審查-PR]] 與 [[Thor-Schaeff-用-Gemini-Live-把語音交給遠端-agent]]。

## 依反覆出現的問題選檢查方式

[17:50](https://www.youtube.com/watch?v=GURwzKssTnk&t=1070s) 起，他建議排程每日稽核對話紀錄：用了哪些 skill、人一直在糾正什麼、哪個模型做哪類任務。找到的重複問題依性質處理：

| 反覆出現的是 | 放到哪裡 |
|---|---|
| 可確定判斷的程式碼慣例 | lint 規則（Ruff、Oxlint），他舉的一條約 50 毫秒 |
| 「去開應用程式試一下流程」 | 用 Playwright 讓 agent 實際操作；只看原始碼不知道瀏覽器裡發生什麼 |
| 熟悉的一串指令 | 先寫成可讀的小腳本，用得多再升級成 repo 內的 CLI |

hook 決定檢查何時跑，他把 lint 掛在 agent 回報完成之前。閱讀頁提醒：hook 讓檢查例行化，但發現的問題仍可能被忽略，要靠規則擋下變更就得確認它會阻擋。Antigravity 的 hook 若非零退出、逾時或輸出的 JSON 不合法，都只記錄後放行，所以直接掛 linter 擋不住。要讓 agent 繼續修，`Stop` hook 得以 exit 0 結束並輸出 `{"decision": "continue"}`，並先檢查 `continuationActive` 以免無限迴圈（[官方文件](https://antigravity.google/docs/hooks/)，2026-12-24 查，未實測）。

瀏覽器探索也一樣：讓模型先摸清陌生網站的路徑，熟了就寫成腳本。他估計找銀行頁面原本約兩分鐘，CLI 約五秒（只算導覽）。worktree 預覽切換也是講了太多次之後才寫成腳本，再長成 CLI。

## 證據要在動手前講好

[13:52](https://www.youtube.com/watch?v=GURwzKssTnk&t=832s)：前端任務他不再指定檔案與改法，而是具體要求 PR 上要交回什麼：跑指定 linter、改前改後各錄一段畫面嵌進 PR。關鍵是 agent 要在改之前就知道要錄，否則原本的行為已經不在了。這和 [[Stephen-Chin-與-Cassandra-Chin-PR-描述要附證據包]] 的證據包是同一方向。

HTML 投影片轉 PowerPoint 的例子：他不懂轉換器怎麼運作，但讓 agent 在 Chrome 裡把匯出結果和原始 HTML 對照，看到驗證過程就足以放心使用。目標是一對一相符，沒有設定數值容差。

## 遠端 agent 的脈絡從每日筆記來

每個遠端對話有自己的 VM，偏好設定（skill、hook、規則）在 app、CLI 與編輯器擴充間共用。共用偏好和共用執行環境是兩件事。

2026-12-24 的現況：只裝在本機的 skill 不會帶到遠端。遠端會載入附加 repo 裡的 `AGENTS.md`、`GEMINI.md` 與 `.agents/skills`，以及遠端 `~/.gemini` 目錄裡的規則；個人 skill 要另外上傳，文件沒說 hook 在遠端會不會跑。遠端權限也另外算，預設執行指令不先詢問（[官方文件](https://antigravity.google/docs/remote-agents/)，未實測）。

他每天收工時口述做了什麼、卡在哪，存成 Markdown。半年後要寫考績，讓 agent 讀這些紀錄，幾分鐘就產出段落，裡面有從合併 PR 清單重建不出來的細節。Grill Me skill 讓 agent 反問，挖出沒寫下來的依賴和潛規則。

寫作風格的例子有一個值得注意的選擇：他只說要「自然」，agent 自己去讀了他的工作聊天與寄出的信當範例。哪些訊息可以當範例，本該寫進任務範圍。

## 強度與限制

講者是 Google DeepMind 員工，示範自家產品；兩分鐘對五秒、24–36 小時的單次執行都是個人經驗。現場 Airbnb 搜尋示範在講完時才看出有進展，沒確認結果正確。定期拿舊限制重測、換便宜模型重跑的建議，與 [[Philipp-Schmid-刪掉九成-harness-反而更好]] 方向一致；同產品的設計端怎麼看這件事，見 [[Ishaan-Dey-模型變強後重新檢查產品限制]]。跨場對照見 [[AI-Engineer-演講精華-agent-的工作環境與成本]]。
