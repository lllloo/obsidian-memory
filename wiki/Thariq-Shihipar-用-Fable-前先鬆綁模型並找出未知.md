---
title: Thariq Shihipar 用 Fable 前先鬆綁模型並找出未知
description: Claude Code 團隊成員在 Fable 重新開放當天的四段指南：拿掉舊 harness 的限制、用六種做法找出規格沒寫到的決定，再談失落感與取捨
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/9fubhllmsBU-field-guide-to-fable
published: 2026-07-07
parent: "[[wiki/01.index]]"
tags:
  - claude-code
  - coding-agent
  - context-engineering
---

# Thariq Shihipar 用 Fable 前先鬆綁模型並找出未知

模型能做的事變多之後，卡住它的常常是舊的 prompt 與使用者沒想清楚的規格。Anthropic Claude Code 團隊的 Thariq Shihipar 在 [[AI-Engineer-Shihipar-Field-Guide-to-Fable]] 把這個想法整理成四段：unhobbling Claude、finding your unknowns、dealing with the grief、being unreasonable。這場在 AI Engineer World's Fair 2026（2026-06-29 至 07-02）發表，影片 2026-07-07 上架；他開場說 "Fable is back"，當天稍晚重新開放（[0:50](https://www.youtube.com/watch?v=9fubhllmsBU&t=50s)），內容原本是一系列文章，趁這個時機濃縮成一場。Fable 5 首次發表是 2026-06-09，6 月 12 日因美國政府出口管制暫停，7 月 1 日起恢復提供（[官方公告](https://www.anthropic.com/news/redeploying-fable-5)）。文中的模型名稱與能力描述都是演講當時的狀態。

選模型時要看現況：截至 2026-12-24，現行版本是 Fable 5.2，單價是 Opus 5.6 的兩倍。官方建議多數工作先用 Opus 5.6，要求高的推理與長程 agent 工作，或 Opus 調高 effort 仍不夠時，才用 Fable（[模型總覽](https://platform.claude.com/docs/en/models/overview.md)，官方文件一手）。

## 鬆綁：限制模型的是我們

他的出發點是模型是「長」出來的，人靠使用才慢慢了解它；harness 與 prompt 反映的是我們對模型的理解，理解不足就會綁住它（[3:11](https://www.youtube.com/watch?v=9fubhllmsBU&t=191s)）。

**Capability overhang**（[4:26](https://www.youtube.com/watch?v=9fubhllmsBU&t=266s)）。例子是「哪些寶可夢的英文名以 aw 結尾」：聊天模型答錯，說沒有；Claude Code 抓下整份名單、寫腳本過濾，示範中的 1,350 筆裡找出 Croconaw 與 Drednaw 兩個。模型沒有把名單背起來逐一推理，但給它程式執行工具就做得到。他說模型是以不均勻的方式變聰明，用 Fable 的功課就是找出哪些事現在做得到了。

**system prompt 砍掉 80%**（[6:00](https://www.youtube.com/watch?v=9fubhllmsBU&t=360s)）。他說 Claude Code 團隊最近拿掉了 80% 的 system prompt，並把 prompt 設計分成三個階段：

| 階段 | system prompt | 工具 | 範例 |
|---|---|---|---|
| 早期（他舉 Sonnet 3.5 new） | 小 | 少 | 很多 |
| 模型變強後 | 大，含大量指示 | 很多 | 很多 |
| 這一類新模型 | 變小 | 改用 tool search | 不放 |

不放範例的理由是模型比我們給的範例更有想像力，範例反而把解法框住。指示的寫法也變了：給脈絡，少給限制，盡量不寫「不要做這個」，而這種禁令對前幾代模型是必要的（[6:45](https://www.youtube.com/watch?v=9fubhllmsBU&t=405s)）。

「不放範例」別套用到所有 prompt。講者談的是 Claude Code 的 system prompt，他的[文章版](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/)說的是工具用法範例；Anthropic 的通用指南仍把範例列為控制輸出格式、語氣與結構最可靠的方法之一，建議放 3 到 5 個（[prompt 指南](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices.md)，2026-12-24 查閱）。要模型探索解法時少給，要固定輸出格式時照樣給；這個分法是本頁推論。

**同一個工具，能力一代一代不同**（[7:17 起](https://www.youtube.com/watch?v=9fubhllmsBU&t=437s)）。AskUserQuestion 在 Opus 4 幾乎叫不動，他得反覆調工具；到 Opus 4.5 可以要求它針對一份 spec 問 40 個問題；到 Opus 4.8 與 Fable，可以做出一份把問題嵌在裡面的 HTML 報告。輸出也從給模型自己看的 Markdown，變成給人看的計畫，再變成支援決策的 HTML 報告。他形容這門學問比較像生物學而不像物理學：還很經驗性，規則沒有全知道（[8:28](https://www.youtube.com/watch?v=9fubhllmsBU&t=508s)）。

## 找出未知：地圖與領土

[9:19 起](https://www.youtube.com/watch?v=9fubhllmsBU&t=559s)。腦中的計畫、prompt 與 spec 是地圖，實際的程式庫與現實限制是領土。Claude 在領土上碰到地圖沒寫的決定點，他稱為 unknown。模型能走的範圍越大，碰到的 unknown 越多，所以他說 Fable 的瓶頸是自己對齊地圖與領土的能力。

| 象限 | 內容 |
|---|---|
| Known knowns | 已經寫進 prompt 的要求 |
| Known unknowns | 知道還沒想清楚的問題 |
| Unknown knowns | 覺得太理所當然而沒寫下的假設與偏好 |
| Unknown unknowns | 根本沒想過的事 |

他用模型本身來找這些缺口：

| 做法 | 怎麼下 | 用途 |
|---|---|---|
| Blind spot pass（[10:57](https://www.youtube.com/watch?v=9fubhllmsBU&t=657s)） | 「我要加一個完全不熟的 auth provider，先幫我掃一遍盲點，讓我能下更好的 prompt」 | 找 unknown unknowns；他也拿來學影片調色這類新領域 |
| Brainstorm 與 prototype（[12:02](https://www.youtube.com/watch?v=9fubhllmsBU&t=722s)） | 要一頁 HTML，放四種差異很大的儀表板設計 | 找說不出口、看到才知道的偏好 |
| Interview（[12:28](https://www.youtube.com/watch?v=9fubhllmsBU&t=748s)） | 一次問一題，先問會改變架構的 | 補 spec 沒寫到的決定 |
| Reference（[12:58](https://www.youtube.com/watch?v=9fubhllmsBU&t=778s)） | 給一段代表想要結果的程式碼，可以是別的系統或語言；做 React 元件時給 HTML mockup | 用另一張地圖取代長篇 spec |
| Implementation notes（[13:35](https://www.youtube.com/watch?v=9fubhllmsBU&t=815s)） | 碰到 unknown 時記下來；投影片的寫法是選保守方案、寫進 `implementation-notes.md`、繼續做 | 事後看哪裡偏離計畫、為什麼 |
| Quiz（[13:58](https://www.youtube.com/watch?v=9fubhllmsBU&t=838s)） | 要一份說明改了什麼的 HTML 報告，結尾附測驗 | 開 PR 或合併前確認自己講得出這份工作 |

他 2026-07-06 發表的[文章版](https://claude.com/blog/a-field-guide-to-claude-fable-finding-your-unknowns)在動手前多一步：請 Claude 寫一份 HTML 實作計畫，把最可能要改的決定（資料模型、型別介面、使用者看得到的部分）放最前面，機械性重構放最後。計畫滿意後另開新 session，把 spec 與原型交給它實作。

六種做法指向同一件事：留在迴圈裡，確認自己理解，也確認結果是自己要的（[14:08](https://www.youtube.com/watch?v=9fubhllmsBU&t=848s)）。

## 失落感與不講理

[14:44 起](https://www.youtube.com/watch?v=9fubhllmsBU&t=884s)。他回想自己帶過的 YC 新創，約 30 人（投影片註記約 12 位工程師），常被迫在「把 app 弄快」和「做新功能」之間二選一。演講前幾週他回去看那個程式庫，從前要幾週的事現在幾小時做得完。他說這讓人又想笑又想哭：他喜歡把整個程式庫裝在腦子裡的感覺，也記得熬夜除錯和做了幾週仍跑不起來的日子。

最後一段他稱為 being unreasonable（[16:28](https://www.youtube.com/watch?v=9fubhllmsBU&t=988s)）。Anthropic 內部的說法是 "trade-offs are not real"：先試著全部都要，讓現實告訴你哪個取捨真的躲不掉；good、fast、cheap 他改成 "pick three"。他舉的例子是這份投影片前一晚用 Fable 花約四小時做完（[17:41](https://www.youtube.com/watch?v=9fubhllmsBU&t=1061s)）。他同時提醒做東西變容易不等於產生價值，找到有價值的東西仍要試很多次（[18:22](https://www.youtube.com/watch?v=9fubhllmsBU&t=1102s)）。

## 強度與限制

- **利益關係**：講者是 Anthropic 員工，在自家模型重新開放當天介紹它，整場沒有和其他模型或前一代的量測比較。
- **80% 沒有附評測條件**：這場只說拿掉了 80% 的 system prompt，沒說明用什麼 eval 確認沒退步，也沒說內容是刪掉還是搬到別處。
- **個人經驗**：AskUserQuestion 在各代模型的表現、「幾週變幾小時」、四小時做完投影片，都是講者自述，沒有可重現的紀錄。寶可夢示範的 1,350 筆是閱讀頁對畫面的描述。
- **六種找未知的做法沒有成效數據**，是他個人的工作習慣；投影片上的 prompt 是示例。
- **「取捨不是真的」是態度宣示**，他自己接著補了「產生價值仍然很難」。

## 相關頁面

- 同一位講者較早的工作坊見 [[Thariq-Shihipar-用-Bash-檔案與驗證迴圈設計-agent]]；那場談怎麼用 Claude Agent SDK 蓋 agent，這場談模型換代後人與 prompt 要跟著改什麼。
- 跨場對照見 [[AI-Engineer-演講精華-skill-與-Claude-Code-的設計]]。
- [[Claude-5-世代的指示精簡原則]]：支持並補條件。該頁回查了 Shihipar 的文章版，記下這個刪減的適用範圍限於特定模型與內部 coding eval，而且部分內容是搬進 skill 與延遲載入的工具；可補這場沒交代的部分。
- [[AI-Engineer-演講精華-模型變強後的-harness-與提示]]：延伸。同年稍晚兩場從 harness 工程與 prompt 稽核的角度談同一件事，並補上哪些護欄要為新任務加回來。
