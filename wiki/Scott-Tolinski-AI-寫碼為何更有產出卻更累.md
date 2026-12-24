---
title: Scott Tolinski AI 寫碼為何更有產出卻更累
description: Syntax 主持人以三千多份開發者問卷說明停不下來的 prompt、產出壓力與多 agent 決策疲勞，並整理受訪者拿回時間的做法
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/6zJIyE-Wy_8-im-more-productive-but-ive-never-felt
published: 2026-11-30
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
---

# Scott Tolinski AI 寫碼為何更有產出卻更累

Syntax 共同主持人 Scott Tolinski 從腦震盪復原時，模型剛好好到可以信任它寫的程式碼。他開始大量 prompt，接著失眠和肌肉抽動這兩個舊症狀又回來了（[1:13](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=73s)）。他想知道有多少人和他一樣，於是做了一份問卷。[[AI-Engineer-Tolinski-More-Productive-But-Never-Felt-So-Tired]] 報告問卷結果、受訪者留言，以及他自己還沒解決的部分。

結果是超過一半的人常常或每天超過預定收工時間還在 prompt，同時跑四個以上 agent 的人比例更高。他把停不下來歸給三件事：差一點就對的結果、省下的時間變成新的期限、多個 agent 同時來問。問卷是自願填答的自評，只能看出相關。

## 問卷結果

投影片的分母是 3,593 人；Tolinski 說演講當下回覆已遠超過 4,000（[3:42](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=222s)），閱讀頁補充有一千多人填了留言欄。

| 題目 | 結果 | 時間 |
|---|---|---|
| 超過預定收工時間還在 prompt | 1,867 人（52%）選最高的兩級；「每天」927 人，「從不」408 人 | [4:12](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=252s) |
| 因為 AI 做得到，覺得自己該產出更多 | 71% 有這種壓力；只有 195 人答「從不」 | [7:40](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=460s) |
| 通常同時跑幾個 coding agent | 1 個 1,109 人、2 個 1,144 人、3 個 771 人、4 個 255 人、5 個以上 314 人；63% 跑一或兩個 | [9:04](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=544s)，講者說這題約六個月前問的 |
| 寫碼的樂趣與心流，和 AI 之前比 | 2,060 人（57%）變少；選「少很多」的 924 人，多於所有回答變多的 874 人 | [11:51](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=711s) |
| 寫碼技能 | 63%（2,279 人）自評退步或有些退步，445 人（約 12%）自評進步或有些進步，869 人持平；口述的「只有 120 人」只算最高一級「進步」（[官方結果頁](https://syntax.fm/ai-health)） | [13:30](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=810s) |

兩個交叉比較（投影片）：

- 常常或每天超時的 1,867 人中，63% 的睡眠變化落在量表中點以上；很少或從不超時的 1,034 人是 23%。
- 同時跑四個以上 agent 的 569 人中，80% 常常或每天超過預定收工時間；跑一到兩個的 2,253 人是 40%。

[官方結果頁](https://syntax.fm/ai-health)還有演講沒提的另一面：跑四個以上 agent 的人，樂趣比以前多的占 35%，跑一到兩個的是 21%；睡眠變化達量表中點以上的則是 64% 對 39%。多開 agent 時樂趣和代價一起上升，不是只有更累。壓力來源也有關：沒有外在壓力、自己想做而超時的 173 人有 46% 樂趣變多，受外在壓力但很少超時的 564 人只有 12%。這些都是自願填答的相關，不能推因果。

## 三個讓人停不下來的機制

**差一點就對的結果**（[6:41](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=401s)）。agent 把版面做得幾乎正確，只有 padding 不對，看起來再一個 prompt 就能修好；下一次卻可能弄壞別的地方，或冒出沒人要的版面。Tolinski 把它比作 variable reward，像遊戲裡開 loot box。一位受訪者寫："It feels like I'm buying lottery tickets with my time and attention, but it's so fun to build." 另一位讓 AI 提醒自己吃午餐和晚餐，幾個月後照樣忽略提醒。

**省下的時間變成新的期限**（[7:40](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=460s)）。一位受訪者說公司以前一週完成一兩件大任務就可以，現在 "they expect a major ship every day and are actively punishing people whose productivity did not rise"。另一位寫："Writing code by hand feels like taking a break, as in stealing company time, and actual breaks feel borderline illegal." Tolinski 補充壓力也來自同事與網路上別人展示的成果，不一定要有人下指標。

**多個 agent 同時來問**（[10:00](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=600s)）。`grill-me` skill 讓 agent 先訪談使用者，一個 agent 時很有用。五個 agent 各問二十題，就是同一個人要答一百題，還要在五個脈絡之間切換。演講標題來自受訪者："I feel like I'm more productive, but I've never felt so tired." Tolinski 引 Redux 維護者 Mark Erikson 的說法：能跑一個就能跑兩個，能跑兩個就能跑四個，然後八個、無限個。

## 失去的與得到的

留言呈現三種很不一樣的變化（[11:51](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=711s) 起）：有人失去熱情，只為薪水留下；有人說 AI 是 "the spark"，開始做幾年前不會考慮的專案（Tolinski 自己的例子是用 Three.js 做這場的投影片）；有人因為資深而難以每天寫碼，現在又能動手。

技能退步那題，Tolinski 用自己的例子換了一個問法（[15:59](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=959s)）。他以前能列出五種 CSS clearfix 寫法，會 jQuery 技巧、會讓網站在 Internet Explorer 上運作，現在大多忘了，原因是那些東西不再用得到，和 AI 無關。判斷一項技能該不該維持，看的是你還想做的專案會不會用到它。

## 受訪者與講者的做法

- **少開平行**（[19:30](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1170s)）：受訪者說 "Less parallelization makes for a calmer mind"，agent 在跑時就看著它，不另開任務。Tolinski 同意，但承認自己前一天在飛機上一有點子就又多開了幾個。
- **把省下的時間拿去做電腦以外的事**：一位受訪者說每天工時減半、產出四倍、心理狀態變好、有時間培養嗜好。Tolinski 提醒這取決於雇主，老闆可能直接要求做更多（[18:12](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1092s)）。
- **出門時不要把 agent 帶在手機上**：否則問題和壓力跟著出門。
- **下班時間不看進度**（[21:30](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1290s)）：Tolinski 的界線是看冰球比賽時不拿手機查 agent。他想過刪掉 app 或用家長監護鎖住，也知道自己會繞過去；這題他說還沒解決，只叫人「自制」沒有幫助。
- **狀態回報要可信才有用**（[23:54](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1434s)，觀眾提問）：工具能回報每個 agent 在做什麼時，他不必回去逐一查看。但 T3 Code 的狀態有時和實際不同步，他覺得 herdr 回報得好一些；一旦不信任狀態，又會回去檢查。

觀眾另問：有沒有人比較過「一個 agent 把一題做完」和「同時顧五到十個 agent」的成果品質（[25:02](https://www.youtube.com/watch?v=6zJIyE-Wy_8&t=1502s)）？Tolinski 沒有答案，只說自己專注一件事時做得比較好。

## 強度與限制

- **利益關係**：Tolinski 是 Sentry 的 executive producer，開場提了 Sentry 的 agent tracing；演講主體沒有推銷產品。他聲明自己不是心理健康專業人員。
- **問卷性質**：問卷掛在 Syntax 的網域、搭配節目影片發布，raw 沒有交代招募方式；是自願填答、自我回報的單次調查，沒有對照。閱讀頁明說這些答案不能建立醫學上的因果，也不能推估整個行業的比例。
- **分母不一**：投影片的人數與百分比以 3,593 人計，口述說已超過 4,000 人。71%（2,535 人）與 63%（技能，2,279 人）的分母同樣是 3,593，各題逐級人數見[官方結果頁](https://syntax.fm/ai-health)；個別回覆與留言沒有公開。
- **交叉比較是相關**：跑四個以上 agent 的只有 569 人，Tolinski 自己說 "It's not a crazy amount of people"。
- **勿引用**：
  - 「57 人說樂趣少很多」。這是口述（閱讀頁內文沿用），投影片是 2,060 人（57%）變少、其中 924 人選少很多。
  - 「每天約 3,000 次肌肉抽動」是講者對自己症狀的口頭估計，閱讀頁只寫 thousands。
  - 回答觀眾時提到「好像是 Stanford 的報告，說用多個 agent 的開發者比自述的慢」。Tolinski 自己說那份報告受到很多批評，"I don't wanna like state that as fact"。最接近的研究是 METR 的隨機實驗（用 AI 慢 19%，開發者卻以為變快），問卷結果頁引用它時標的出處正是 Stanford HAI 發行的 [2026 AI Index Report](https://hai.stanford.edu/ai-index/2026-ai-index-report)；這個對應是推測，講者沒有確認。該實驗測的不是多 agent，METR 的[續篇](https://metr.org/blog/2026-02-24-uplift-update/)還說，對同時用多個 agent 的開發者，每件任務的計時並不可靠。
  - 「工時減半、產出四倍」是單一受訪者的自述。

人同時能盯幾個 agent，[[多-agent-的人類監督與介入]] 從切換成本推出不要把容量排滿；Tolinski 的問卷是開發者自述這一側的對應材料。[[AI-產碼加速下的-review-瓶頸]] 記錄了把 decision fatigue 視為新瓶頸的業界閉門報告，Tolinski 的「五個 agent 各問二十題」是同一件事在個人身上的樣子。講者提到的 herdr 見 [[Herdr-使用方法]]，該頁註明狀態偵測的準度沒有第三方實測。跨場對照見 [[AI-Engineer-演講精華-產碼變快後的人與組織]]。
