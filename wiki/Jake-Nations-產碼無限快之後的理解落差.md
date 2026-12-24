---
title: Jake Nations 產碼無限快之後的理解落差
description: Netflix 工程師用 easy 與 simple 的區分解釋 AI 為何加速累積意外複雜度，並以授權遷移說明三階段流程要先手做一次才跑得動
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/eIoohUmYpGI-infinite-software-crisis
published: 2025-12-21
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - context-engineering
---

# Jake Nations 產碼無限快之後的理解落差

"I shipped code I didn't quite understand"（[0:12](https://www.youtube.com/watch?v=eIoohUmYpGI&t=12s)）。Netflix 的 Jake Nations 用這句自白開場：他產生、測試、部署了自己解釋不清楚的程式碼，並賭台下的人也做過。[[AI-Engineer-Nations-The-Infinite-Software-Crisis]] 是 AI Engineer Code Summit 2025（2025 年 11 月）的演講，影片 12 月 21 日上架。閱讀頁說他在 Netflix 協助推動 AI 工具的採用，所以這場的立場是使用者的自我檢討。

他的重點是產碼沒有上限之後，瓶頸變成理解：AI 分不出哪些複雜是必要的，會把舊包袱一起保留。做法是先把系統壓成人審得完的研究與計畫再交給 AI；遇到連研究都無從開始的舊系統，要自己先手做一次。證據是單一公司一個還在進行的遷移。

## 每一代都撞過牆

他把現況接到 60 年代末、70 年代初的 software crisis：需求大、專案拖、做不好。之後這個循環一再出現（[2:44](https://www.youtube.com/watch?v=eIoohUmYpGI&t=164s)、[2:53](https://www.youtube.com/watch?v=eIoohUmYpGI&t=173s)）：

| 年代 | 出現了什麼 | 他的一句話 |
|---|---|---|
| 70 年代 | C 語言 | 可以寫更大的系統 |
| 80 年代 | 個人電腦 | 人人都能寫軟體 |
| 90 年代 | 物件導向 | 繼承階層失控 |
| 2000s | Agile | sprint 與 scrum master 告訴你該做什麼 |
| 2010s | 雲端、行動、DevOps | 軟體吃掉了世界 |

投影片的標題是 Each Solution Enabled Bigger Problems：每一波都讓人做出更多軟體，也帶來新一輪的問題。

Fred Brooks 在 1986 年的 No Silver Bullet 主張，難的從來是理解問題與設計解法，語法、打字、樣板這些機械工作再怎麼加速也消不掉這層困難（[3:22](https://www.youtube.com/watch?v=eIoohUmYpGI&t=202s)）。Nations 的延伸：這一代的差別是產碼量沒有上限，理解跟不上。

## Easy 與 simple

他借 Rich Hickey 2011 年的演講 Simple Made Easy（[4:14](https://www.youtube.com/watch?v=eIoohUmYpGI&t=254s)）："Simple is about structure. Easy is about proximity."

- **Simple**：每個部分只做一件事，彼此不糾纏。要靠思考、設計與拆解才得到。
- **Easy**：伸手就拿得到，像從 Stack Overflow 複製、裝一個全包的框架。

每次選 easy 都是現在快、以後複雜。過去程式碼累積得慢，還有時間回頭重構；AI 讓 easy 的路毫無摩擦，人連 simple 的選項都不再考慮（[5:37](https://www.youtube.com/watch?v=eIoohUmYpGI&t=337s)）。他用一個自稱刻意編造的例子說明：請 AI 加登入，接著加 OAuth、修壞掉的 session、處理兩套做法的衝突，每一句請求都解掉眼前的症狀，也推翻前面的架構決定；投影片寫到第 20 則訊息時，context 已經難以收拾。

## AI 分不出哪些複雜是必要的

Brooks 的另一組區分（[7:41](https://www.youtube.com/watch?v=eIoohUmYpGI&t=461s)）：essential complexity 是問題本身的難度，例如使用者要付款、訂單要出貨；accidental complexity 是一路加上去的 workaround、防禦性程式碼、舊框架與當年合理的抽象。兩者在真實程式庫裡纏在一起，要靠脈絡、歷史與經驗才分得開。產生出來的程式碼不做這個區分，每個既有寫法都被當成該保留的 pattern（[8:21](https://www.youtube.com/watch?v=eIoohUmYpGI&t=501s)）。

Netflix 的實例（[8:29](https://www.youtube.com/watch?v=eIoohUmYpGI&t=509s)）：五年左右前寫的舊授權程式碼和新的集中式授權系統之間墊了一層 shim，他們想讓 AI 把它重構成直接用新系統。舊程式碼的權限檢查織在商業邏輯裡，角色假設寫進資料模型，授權呼叫散在數百個檔案。agent 改了幾個檔就撞上拆不開的相依，失控或放棄；更糟的情況是用新系統把舊邏輯重做一遍（[9:04](https://www.youtube.com/watch?v=eIoohUmYpGI&t=544s)）。他的說法是 "it couldn't see the seams"（[9:21](https://www.youtube.com/watch?v=eIoohUmYpGI&t=561s)）：就算資訊齊全，AI 也找不出商業邏輯和授權邏輯的分界。

## 三階段的 context 壓縮

他負責的程式庫約有一百萬行 Java，主要 service 約五百萬 token，當時沒有 context window 裝得下（[9:59](https://www.youtube.com/watch?v=eIoohUmYpGI&t=599s)）。整塊貼進去，輸出一樣迷失在複雜裡。他改成自己挑設計文件、架構圖、關鍵介面，寫下元件該怎麼互動，結果是 "five million tokens became two thousand words of specification"（[10:42](https://www.youtube.com/watch?v=eIoohUmYpGI&t=642s)）。他說這套要叫 context compression、context engineering 或 spec-driven development 都可以，名字不重要，重點是思考與規劃成為大部分的工作。

| 階段 | 做什麼 | 人的檢查 |
|---|---|---|
| Research | 餵架構圖、文件、Slack 討論串、runbook；追問快取、失敗處理；分析錯了就糾正（[11:42](https://www.youtube.com/watch?v=eIoohUmYpGI&t=702s)） | 拿研究文件對照真實系統，他稱為 human checkpoint |
| Planning | 寫出程式結構、函式簽名、型別定義、資料流（[12:15](https://www.youtube.com/watch?v=eIoohUmYpGI&t=735s)） | 細到像 paint by numbers，最資淺的工程師也能照做；架構決定在這裡做 |
| Implementation | 交給 background agent，人去做別的事（[13:56](https://www.youtube.com/watch?v=eIoohUmYpGI&t=836s)） | 審查只確認實作符合計畫，不必從長對話裡重建當初的決定 |

## 先手做一次

授權遷移後來有進展，原因不是更好的 prompt。他們發現連研究階段都無從開始，只好不用 AI，自己動手遷一個：讀程式碼、追相依、改了看哪裡壞（[14:49](https://www.youtube.com/watch?v=eIoohUmYpGI&t=889s)）。這次手動遷移找出隱藏的限制、哪些 invariant 必須成立、授權一改哪些 service 會壞，他說這些是任何程式碼分析都挖不出來的。

接著把那個手做的 PR 餵進研究流程當種子（[15:09](https://www.youtube.com/watch?v=eIoohUmYpGI&t=909s)）。每個實體仍有差異，例如有的資料加密、有的沒有，要逐一補脈絡。投影片寫研究另外提出十個需要人判斷的問題。到這一步才產得出「也許能一次成功」的計畫，他強調 might 這個字，團隊還在驗證、調整、發現 edge case（[15:37](https://www.youtube.com/watch?v=eIoohUmYpGI&t=937s)）。

他的結論："We had to earn the understanding before we can encode into our process"（[15:51](https://www.youtube.com/watch?v=eIoohUmYpGI&t=951s)）。更好的 prompt、更好的模型、更好的規格都不是銀彈。

## 跳過思考的代價

AI 幾秒鐘產出的程式碼，人要花幾小時甚至幾天才懂（[16:35](https://www.youtube.com/watch?v=eIoohUmYpGI&t=995s)）。行數的說法有兩個版本：投影片圖說是 1,000 行，逐字稿是 thousands of lines。

他另外提一個他認為少有人談的後果：每次為了跟上產碼速度而跳過思考，失去的還有辨認問題的能力。看得出危險架構，是因為凌晨三點被叫起來處理過；堅持較簡單的解法，是因為維護過別人留下的另一種（[17:09](https://www.youtube.com/watch?v=eIoohUmYpGI&t=1029s)）。三階段流程的作用，是把理解壓成人審得完的文件。收尾的問題是：AI 寫掉大部分程式碼之後，我們還懂自己的系統嗎（[18:23](https://www.youtube.com/watch?v=eIoohUmYpGI&t=1103s)）。

## 強度與限制

- 演講當時講者不賣產品，講的是自己團隊的工作；主辦方的[講者頁](https://ai.engineer/speakers/jake-nations)現在寫他任職 Reflection AI、曾在 Netflix（2026-12-24 查，轉職時間不明），引用他之後的言論時別再當成純使用者立場。證據是單一公司的單一遷移，而且演講時還在進行，沒有完成率、事故數或工時比較。
- 登入功能的例子是他自稱編造的示意。「幾天變幾小時」這類效益描述沒有量測。
- 「能力會退化」是他的經驗判斷，沒有引用研究。相近的證據有一項[隨機實驗](https://arxiv.org/abs/2601.20245)：52 名開發者學一個新的 Python 函式庫，用 AI 的一組隨後測驗平均低 4.15 分（滿分 27，相當於 15.4 個百分點），完成時間沒有顯著變快；有動腦參與的用法則保住學習成果。它量的是學新東西，不是既有能力退化，而且是小樣本 preprint，作者之一任職 Anthropic（數字取自 2026-11 修正數值後的 v3）。
- 這是 2025 年底的演講，可能已過時的類別：agent 處理大型重構的能力、開場提到的時事。
- 他說沒有 context window 裝得下五百萬 token，到 2026-12-24 對兩家主要廠商仍成立：[多數 Claude 模型](https://platform.claude.com/docs/en/build-with-claude/context-windows)為 1M，[Gemini 4 Carbon](https://ai.google.dev/gemini-api/docs/models/gemini-4-carbon) 約 1.05M（官方文件，未查其他廠商）。Anthropic 文件也說 token 越多，準確度與回憶越差，所以先挑選再壓成規格仍有必要。

## 相關頁面

- [[Dex-Horthy-用刻意壓縮-context-在既有程式庫解難題]] 是同一場會議較早的演講，三階段的結構相同；Horthy 給了 context 用量門檻與計畫該寫多細，本場補的是「流程跑不動時先手做一次」與哪些複雜該留的判斷。
- [[Matt-Pocock-軟體基本功在-AI-寫碼時更重要]] 隔年用 software entropy 與深模組談同一件事，可當成「怎麼讓程式庫維持 simple」的具體做法。
- [[Justin-Poehnelt-用-ast-grep-忽略清單完成-agent-遷移]] 是另一個 agent 遷移案例，同樣遇到 agent 把舊行為原樣搬進新寫法；那邊的對策是每個舊寫法一條規則加忽略清單，可和本場的手做種子 PR 並用。
- [[Max-Kanat-Alexander-程式碼品質為何仍關鍵]] 以能否理解與安全修改來定義品質，支持本場「理解是瓶頸」的前提。
- 跨場對照見 [[AI-Engineer-演講精華-規格-規劃與軟體基本功]]。
