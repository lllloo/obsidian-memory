---
title: Geoffrey Litt 通過測驗才把 agent 的程式碼送審
description: Notion 的 Geoffrey Litt 主張理解是為了參與下一輪設計，示範 Explain Diff 的解說文件、五題測驗與用完即丟的微世界
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/WkBPX-oDMnA-understanding-is-new-bottleneck
published: 2026-07-11
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - skill
---

# Geoffrey Litt 通過測驗才把 agent 的程式碼送審

agent 寫程式的速度超過人讀的速度之後，人還要懂程式碼嗎？Notion 的 design engineer Geoffrey Litt 在 [[AI-Engineer-Litt-Understanding-Is-the-New-Bottleneck]] 說要，理由卻不是抓錯。影片 2026 年 7 月上架，是 AI Engineer World's Fair 的 Design Engineering 場次。主辦方單場頁與 raw 檔頭把場次標成 World's Fair 2025，這是標錯：講者自己的[文字版](https://www.geoffreylitt.com/2026/07/02/understanding-is-the-new-bottleneck)寫明是 2026 年 7 月的演講，[2026 年活動頁](https://ai.engineer/worldsfair/2026)也把他列在 Design Engineering 軌。

## 理解是為了參與下一輪

[2:28](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=148s)：常見的說法是「理解才能驗收」，人檢查 agent 的產出合不合規格、會不會弄壞 production、合不合架構。Litt 認為 agent 靠驗證迴路自我檢查的能力在進步，人在這一段的角色會變少，他也樂見如此。

他要留住的是另一件事（[3:52](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=232s)）：每看懂一次變更，人帶走的知識會決定下一個想法、下一個問題與下一個方向。隔了好幾層的人仍然能貢獻，但想得到的設計和懂內部機制的人不同。

他用 Margaret Storey 推廣的 **cognitive debt** 稱呼這個缺口（[5:23](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=323s)）：vibe coding 一路順利，直到發現自己已經不知道系統在做什麼，無法再參與。

開場的壓力來源是 agent 一次合進 50,000 行的 PR（[1:13](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=73s)）；投影片上那個 PR 是 372 個檔、新增 55,219 行、刪除 3,027 行。閱讀頁註明這是示意，不是量測基準。

## Explain Diff：把 diff 寫成一課

[7:20](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=440s)：Litt 問自己，如果有一組人花一年替這一個變更編教材，會長什麼樣？他的 [Explain Diff skill](https://gist.github.com/geoffreylitt/a29df1b5f9865506e8952488eac3d524) 產出一份解說文件，可以是 HTML、Markdown 或 Notion 頁面；他說自己每天用，不少同事也在用。示範的變更是把一個禪意花園遊戲從俯視改成等角視角。

| 段落 | 做法 | 示範內容 |
|---|---|---|
| 背景 | 先補讀者缺的前置知識，熟的可以跳過 | 遊戲引擎 Phaser 的平面畫布、Y 軸向下 |
| 直覺 | 先講這次變更要達到的效果，再進細節 | 用 2D 繪圖手法讓花園看起來有深度 |
| 互動圖 | 只在能揭露關係時才放，否則是干擾 | 拖動石頭，看座標與繪製順序一起變 |
| Literate diff | 依教學順序排、每段程式碼前有說明 | 五個常數定義花園的形狀與前緣 |
| 測驗 | 五題、中等難度 | 為什麼壓扁成橢圓會顯得傾斜 |

他會把文件印出來帶去咖啡廳讀，像讀一本關於這個 PR 的小課本（[9:56](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=596s)）。

## 測驗當速度調節器

[10:05](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=605s)：他曾把自認讀懂的 PR 送給同事，對方問了一個很基本的問題，他答不出來。他引 Andy Matuschak 的〈Why books don't work〉：讀完的感覺不等於學到；Matuschak 與 Michael Nielsen 的 Quantum Country 在文章裡嵌入間隔重複的回想題。

Litt 的規則（[11:03](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=663s)）：答不過測驗，就不把 agent 寫的程式碼送給隊友審。他在[文字版](https://www.geoffreylitt.com/2026/07/02/understanding-is-the-new-bottleneck)補充，審別人的程式碼時也用同一條規則；解說文件不取代 diff，他仍會讀 diff，只是先讀解說。他把測驗叫做 speed regulator，原話是 "How do we make sure we're not just moving at the speed of correctness but also of understanding?"（[11:27](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=687s)）。閱讀頁補了一句限制：記得答案不保證真的理解，也不保證長期記得。

套用公開版 skill 前，最好先改測驗格式。[原 gist 的留言](https://gist.github.com/geoffreylitt/a29df1b5f9865506e8952488eac3d524)有多名使用者回報，正解常是最長的選項、位置也常固定，不看題就能猜中（個人回報，非量測；skill 內文自 2026-07-01 起沒改）。他們的改法包括隨機排列選項、擋掉明顯較長的正解，或改由 agent 在對話裡一次問一題開放式問題。

## 微世界：請 agent 寫程式來幫人懂程式

[11:57](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=717s)：解說是從外面教，微世界讓人待在系統裡面摸。概念來自 Seymour Papert 的 Mathland。兩個例子：

- **Prolog 直譯器的除錯器**：Litt 為了學習自己寫直譯器，請 Claude 做了一個只給這個直譯器用的除錯介面，有程式、堆疊、可拖動的時間軸與掛在步驟上的筆記。修窄範圍的 bug 時，他順便得到對整台機器的感覺；把修 bug 整個交給 agent 就拿不到這種周邊視野（[13:36](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=816s)）。
- **網站遷移的操作台**（[13:50](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=830s)）：Claude 寫的遷移腳本看起來能跑，他讀完卻不知道檔案去了哪。他改請 Claude 做成像遊戲的介面：舊站在左、新站在右，每按一次 Next 推進一步，顯示執行的指令與檔案樹的變化。

這些工具不打算出貨，產出是使用者的理解。

## 共用空間

[14:58](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=898s)：團隊要一起發明東西，得先有共用的名詞。兩種做法：多人多 agent 的同一條討論串，工程師問 PM 使用者要什麼，PM 把 agent 拉進來查，所有人看得到過程；以及在 agent 產出的計畫文件上就地留言，示範中隊友建議把「存整份快照」改成「存指標」。他說團隊因此把不少程式碼直接在 Notion 裡寫（[16:44](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1004s)）。

## 強度與限制

- **利益關係**：講者任職 Notion，互動圖、討論串與計畫留言都用 Notion 示範。HTML block 他說是「當天早上」上線，把 Claude 與 Cursor 帶進 Notion 是「上週」；這些是演講當時的說法，功能現況以 Notion 官方文件為準。2026-12-24 查到的現況：兩個入口都還是 beta，限 Business 與 Enterprise 方案；[Claude agents](https://www.notion.com/help/use-claude-agents-in-notion) 每次執行扣 Notion credits，不能接自己的 Anthropic 帳號；[Cursor 那一個](https://www.notion.com/help/connect-cursor-to-notion)現在叫 Grok Build，費用走自己的 Cursor 帳號（官方說明頁，未實測）。skill 本身有 HTML 與 Notion 兩個版本，做法不綁 Notion。
- **數據性質**：全場是個人做法，沒有成效量測。「測驗一再抓到漏洞」是講者自述；現場舉手多數同意「人要懂程式碼」，他自己說有 selection bias。
- **勿引用**：討論串示範畫面裡的 71% 與 18%（客服對話中兩類意見的比例）是示範內容，不是研究數據。
- **場次標示**：raw 檔頭的 2025 是錯的，引用時用 2026 年，依據見開頭。

跨場對照見 [[AI-Engineer-演講精華-生產力數據與工程師角色]]。同批的 [[Addy-Osmani-講不清楚就不出貨]] 從責任的角度要求出貨前講得出變更，這場提供了檢查自己講不講得出的工具。[[Uncle-Bob-的不讀碼約束閘門]] 是相反的路線，主張不讀 agent 產碼、改用測試與度量包圍它；Litt 同意驗收可以交出去，但認為理解另有用途。[[不讀碼時該看哪些圖]] 處理同一個問題的另一種材料：不逐行讀時改看哪些圖。
