---
title: Kitze 讓 agent 寫全部程式碼但全程懷疑它
description: 區分 vibe coding 與 vibe engineering：程式碼全交給 agent，人負責認出錯的抽象、口述完整脈絡、判斷何時夠好；數字多為玩笑或自估
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/JV-wY5pxXLo-from-vibe-coding-vibe-engineering
published: 2025-12-15
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
---

# Kitze 讓 agent 寫全部程式碼但全程懷疑它

一年來連最小的改動都交給 agent、自己不碰程式碼的人，怎麼確定產出能用？Kitze（Sizzy、Benji、Zero To Shipped 的作者）在 [[AI-Engineer-Kitze-From-Vibe-Coding-to-Vibe-Engineering]] 用約 25 分鐘、一半是笑話的演講回答。影片 2025-12-15 上架；提到的模型、工具與價格都是 2025 年底當時的狀態。場次標示有出入，見文末。

## 三個名詞

- **Vibe coding**：Andrej Karpathy 造的詞。口述要改什麼、全部接受、不讀 diff、把錯誤訊息貼回去。Kitze 說經理一直都在這樣做：提需求、測 app、從不讀程式碼（[5:49 起](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=349s)）。
- **Half coding**：Karpathy 另一個說法，自己寫開頭、看著模型補完並審改。
- **Vibe engineering**：Kitze 說是在 Twitter 上看到別人造的詞，他拿來稱呼自己的做法（[8:37](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=517s)）：程式碼全由 agent 寫，人不動手，但一直盯著螢幕找不對勁的地方。投影片寫的是對 90% 的產出存疑。

他懷疑的理由是模型學的是人寫的程式碼與人的知識（[8:51](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=531s)）。他秀了三張截圖：Gemini 修不好檔案後罵自己是騙子與小丑；Qwen 自稱捏造了截圖與錄影；還有一個助理自述跑了 `npx prisma migrate reset --force`，把整個資料庫清掉重建。

## 賭場比喻

| 賭場 | 提示迴圈 |
|---|---|
| 買籌碼 | 買 token |
| 拉霸 | 按 Generate |
| 中大獎或輸光 | 拿到能用的 app 或不能用的產出 |
| 燈光與動畫 | 稱讚你的回覆與生成特效 |
| 再拉一次就回本 | 再下一個提示就能修好 bug |

他的笑點是「Cursor 永遠賺錢」，以及花四小時寫提示去做一件手動十五分鐘能做完的事（[8:15](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=495s)；投影片寫的是 20 分鐘）。閱讀頁的解讀：偶爾中獎會讓人忽略追獎花掉的時間。

## LLM 不在乎重複，抽象可以晚點做

工程師看到重複的程式碼就想抽象，Kitze 說這種衝動對使用者沒有用。agent 不介意維護重複的程式碼，所以可以等需求清楚再決定哪些行為真的該共用（[5:13](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=313s)）。反面是工具變快之後，錯的抽象也來得更快：他說自己一向反對過早抽象，用了 Composer 1 之後卻每天在發明沒必要的抽象。

## 他實際怎麼做

[9:40 起](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=580s)：

- **基本功**：常 commit 與 push、用分支與 Git workspaces 隔開工作、限制同時進行的件數。
- **給 agent 好的起點**：現成的元件、函式、模式要在提示裡指名，並說明怎麼用。東西放在 repo 裡不代表 agent 會去用。
- **用語音把回饋講完整**（[10:18](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=618s)）：agent 一做完他就開始講。先開瀏覽器描述畫面上看到什麼，邊操作邊說哪裡對、哪裡有 bug，接著切到程式碼繼續講它是怎麼實作的、哪個模式要改，最後一次送出。他說有些提示會講到五分鐘。
- **rules、docs、commands、memories**：模型裝不下整個 app 的脈絡，也不會讀心。投影片寫沒有對的脈絡與提示時失敗率 90%，口述是「大多數時候」。

他對照了兩種提示。自己的截圖裡寫的是 tRPC wrapper 該算哪些東西、哪些交給呼叫端決定、CRUD 定義要列出可分組的欄位；另一邊是 "Move this entire thing to TypeScript and make no mistakes."（[11:17](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=677s)）

## 什麼時候可以不細看

一次性腳本、簡單功能、不會再碰的程式碼、個人工具，可以放鬆（[12:43](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=763s)）。他的審查迴圈很短：看一下程式碼、簡單測功能，問它能不能完成這件事、會不會弄壞別處，可以就往下走。判斷哪些程式碼不必最佳化，他認為有沒有 agent 都是好工程師的能力。

底線是可維護（[19:28](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1168s)）：他說 clean code 的定義正在變成「夠乾淨到 agent 還能繼續在上面工作」。一直接受 slop，最後連有經驗的工程師回頭接手也會卡死。

## 回饋夠快，人才留在迴圈裡

用 GPT-5-Codex 時等太久，他會跑去看 YouTube Shorts。Composer 1 快到他能看著 agent 改，方向不對就當場喊停，他形容是回到駕駛座（[14:45](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=885s)）。條件是看得出錯：看不出來的人只會更快得到錯的結果。

他後來多了一層自動檢查：2026 年 7 月上架的 [podcast 節目單](https://xebia.com/podcasts/cracked-solo-dev-why-the-fastest-engineers-are-falling-behind-258/)提到，他用稱為 police files 的自我修正迴圈，讓 agent 每輪結束時沒有錯誤，也把每次不滿記成規則，並一人用 agent 迴圈維護 140 個專案。這是節目方的摘要，不能當成成效證據。

他自述的成果：兩週內做的事比前一年多；差點放棄的 Benji 從 Blitz 搬到 Next.js 16（App Router、Better Auth、tRPC、Turborepo monorepo，加一個 React Native app），不到一週搬完 90% 的功能（[15:34](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=934s)）；Sizzy 的 Electron 程式碼從 JavaScript 轉 TypeScript、webpack 換成 Vite。閱讀頁註明 90% 是他的估計，沒有功能清單或完成標準。

## 體驗不好的六個原因，與對工作的看法

他列的原因（[13:05](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=785s)）：試用的時機剛好遇到品質下降、選項太多、捨不得花錢、愛挑毛病的個性、不想和轉行 vibe coder 的親戚同一個標籤、以及真的不會。最後一項他說不是玩笑：這不只是寫英文，要懂模型的極限、agent 的能力、該給哪些脈絡、context 上限、怎麼寫規則，加上原本的技術知識。

對工作他有四個說法：

- 現在仍然值得學電腦科學，因為問問題不必再等人回（他當年在 Skype 上等過 45 分鐘）。
- 不要「請一個低薪新人再給他 LLM」；該花力氣說服的是抱持懷疑的資深工程師（[12:25](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=745s)）。
- 職缺是從底層變薄：新人和實習生沒有機會進場（[21:07](https://www.youtube.com/watch?v=JV-wY5pxXLo&t=1267s)）。
- 有人做到 80% 卡住，付錢請人補完剩下的 20%，已經出現專門的接案平台；投影片上的 VibeCodeFixers 自稱有 242 位專家、時薪 $30 到 $80。他由此開玩笑說退休後要開 React Cowboys，維護今天留下的 React 程式碼，前提是到時 AI 還做不了。

## 強度與限制

- 講者在台上推銷自己的付費 starter kit Zero To Shipped，語音輸入工具也因為自己在做競品而不肯說名字。
- 這是喜劇式演講，數字多是笑話或自估，沒有任何對照量測。「兩週勝過一年」「90% 功能」都是自述。
- **勿引用**：「說服資深工程師會得到 10X 成果」（閱讀頁註明是熱情的表達）；「供應商為了擴容把模型調笨」（他的指控，同一段投影片顯示 Anthropic 說明的是兩個 bug 並否認刻意降低品質）；「歷來薪水最高的是維護舊系統的資深工程師」（沒有給薪資證據）；「Shopify 有 token 排行榜」（他轉述聽來的例子）。**已被取代（2026-12-24）**：確有其事，但 Shopify 工程主管說已改名為 usage dashboard，以免鼓勵大家搶榜首，並加上用量暴衝時切斷的機制（[The Pragmatic Engineer](https://blog.pragmaticengineer.com/the-pulse-tokenmaxxing-as-a-weird-new-trend/) 引述本人回覆）。
- 投影片與口述不一致：「超過 15 個 app」在機器逐字稿是 "over fifty"，以投影片為準，逐字稿數字勿引用；手動工時投影片寫 20 分鐘、口述十五分鐘；月費比較 $3 對 $200 出自他反駁的一則貼文。
- 場次：raw 標頭記為 AI Engineer World's Fair 2025（2025-06-03 至 06-05），但片尾卡是 AI Engineer Code Summit，投影片引用 2025-10-29 發表的 Composer 與 8、9 月的事故說明，內容對應的是 2025 年底。實際場次本頁無法確認。
- 2025 年的演講，以下類別可能已過時：他偏好的模型與工具、各家速度與價格、`select` 樣式的瀏覽器支援、職缺趨勢的判斷。
- **現況（2026-12-24）**：他賴以盯著看的 Composer 1 已在 2026-03-16 [退役](https://forum.cursor.com/t/clarification-on-composer-1-retirement-march-16-migration-email/154239)，[官方模型表](https://docs.grok.com/build/agents-window/models-and-pricing)的 Composer 只剩 2.5；[Cursor 已被 SpaceX 收購](https://cursor.com/blog/joining-spacex)並[改名 Grok Build](https://cursor.com/)。該保留的是「回饋夠快才看得住」這個條件，模型要重選。`select` 的 `appearance: base-select` 自 Chrome 135、Safari 27 起支援，Firefox 仍要開旗標（[MDN 相容性資料](https://github.com/mdn/browser-compat-data/blob/main/css/properties/appearance.json)）。

賭場比喻在 [[Scott-Tolinski-AI-寫碼為何更有產出卻更累]] 有問卷資料支持：Tolinski 把「差一點就對」的結果比作 variable reward，受訪者自己用了買彩券的說法。什麼程式碼可以不細看，[[Max-Kanat-Alexander-程式碼品質為何仍關鍵]] 用可拋棄與耐用的光譜給了比 Kitze 更明確的判斷因子，是這場「夠好就好」的延伸。跨場對照見 [[AI-Engineer-演講精華-團隊實務與開發工具]]。
