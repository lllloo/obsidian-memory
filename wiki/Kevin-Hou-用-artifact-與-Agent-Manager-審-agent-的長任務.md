---
title: Kevin Hou 用 artifact 與 Agent Manager 審 agent 的長任務
description: Antigravity 上市當週的產品說明：編輯器、瀏覽器與 Agent Manager 三個介面，以計畫、walkthrough 與錄影取代逐則讀對話
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/HN-F-OQe6j0-defying-gravity
published: 2025-12-03
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - dev-environment
---

# Kevin Hou 用 artifact 與 Agent Manager 審 agent 的長任務

agent 能做的事超出改程式碼之後，開發者該在哪裡看它工作？[[AI-Engineer-Hou-Defying-Gravity]] 是 Google Antigravity 產品工程負責人 Kevin Hou 在 AI Engineer Code Summit 2025（2025-11-19 至 11-22）約 25 分鐘的演講，影片 2025-12-03 上架。演講就在 Antigravity 與 Gemini 3 Pro 上市當週，以下的產品功能、模型名稱與容量狀況都是當時的狀態。

## 三個介面

他把 Antigravity 拆成三塊（編輯器的定位見 [2:45](https://www.youtube.com/watch?v=HN-F-OQe6j0&t=165s)）：

| 介面 | 當時的定位 |
|---|---|
| Editor | VS Code fork，有 autocomplete 與 agent 側欄；agent 做不完時人在這裡接手，他說是把任務從八成做到十成的地方 |
| Browser | agent 操控的 Chrome，能點擊、捲動、執行 JavaScript、取 DOM |
| Agent Manager | 單一視窗看多個 agent；inbox 收集等人處理的請求（例如核准一條終端指令），並發系統通知 |

Editor 與 Agent Manager 用 Command + E 切換，他說不到 100 毫秒（[3:00](https://www.youtube.com/watch?v=HN-F-OQe6j0&t=180s)）；閱讀頁註明沒有給量測條件，「八成到十成」也只是對交接的描述。

多開一個視窗的理由是一對多：一個 Agent Manager 對多個工作介面。Hou 把補全、聊天、agent 幾代產品形態都歸因於模型能力的變化（[5:49](https://www.youtube.com/watch?v=HN-F-OQe6j0&t=349s)）。團隊在 DeepMind 內部提早幾個月拿到 Gemini，據此列出四項變化：

| 模型能力 | 對產品的影響 |
|---|---|
| 推理與遵循指示 | 可以下更難的指示 |
| 細緻的工具使用 | 瀏覽器可以開放點擊、導覽、執行 JavaScript |
| 更長的任務 | 任務在背景跑，人去做別的事 |
| 多模態 | 圖片與畫面成為工作迴圈的一部分 |

## 瀏覽器的兩個用途

第一是取脈絡：bug 儀表板、實驗結果、文件這類機構知識放在瀏覽器裡，agent 讀得到才知道團隊怎麼做事（[8:22](https://www.youtube.com/watch?v=HN-F-OQe6j0&t=502s)）。Hou 當時的說法是沿用一般 Chrome 的登入狀態；閱讀頁的編輯補充指出，後來的官方文件寫的是獨立的 Chrome profile，原 profile 的 cookie 與登入不共用，以官方文件為準。**已被取代（2026-12-24）**：現在依介面而定。Antigravity IDE 與 CLI 的 `/browser` 會直接接上你正在用的 Chrome，共用 cookie 與登入狀態，所以要先用允許清單限制它能去的網站；只有 Antigravity App 的內建瀏覽器使用與 Chrome 分開的 profile（免費或未受管的 Workspace 帳號除外，它們也走 Chrome）（[官方文件](https://antigravity.google/docs/ide/separate-chrome-profile)，未實測）。

第二是驗證。航班查詢的示範中，agent 輸入航班編號、看結果卡片，交回 diff 加一段螢幕錄影。同一段錄影有兩個讀者：人拿它審查，有影像能力的模型拿它決定下一步要改什麼。閱讀頁提醒，錄影只證明那幾個互動發生過，不保證應用程式其他行為正確。

## Artifact：agent 自己決定要不要產、產哪一種

任務變長、跨多個介面之後，人不可能逐則讀對話。Antigravity 把解法叫做 artifact（[12:49](https://www.youtube.com/watch?v=HN-F-OQe6j0&t=769s)）：agent 為某件任務產生的動態資訊呈現。「動態」指由模型決定要不要產、用什麼形式，改個標題這種小事就不產。Agent Manager 把大約一半的畫面加上側欄留給它。Hou 的類比是自己的投影片：有了 PowerPoint，就不必聽他從頭講到尾。

一件較大的任務會依序產生：

1. **實作計畫**：Markdown，像 PRD，列出待釐清的問題；示範中是動工前先回答三個問題（[15:17](https://www.youtube.com/watch?v=HN-F-OQe6j0&t=917s)）。
2. **要不要直接做**：沒有未決問題時模型可以自己往下做，需求不清或重構中途有新發現就回頭問。這是演講當時的設計；2026-12-24 的[官方文件](https://antigravity.google/docs/artifact-review/)寫明，用 `/plan` 要求計畫時 agent 一律停下等人批准，審查政策設成 Always Proceed 也一樣，想讓長任務寫完計畫直接往下做，要在提示裡明講。
3. **任務清單與架構圖**：人看清單追進度，不必讀對話。
4. **Walkthrough**：像 PR 描述，說明改了什麼，並附能運作的證據。

artifact 也有讀者的問題：要不要給 sub-agent、給其他對話、存進記憶。他舉 API 調查為例，agent 拿文件和 API key 用 `curl` 摸清回應格式，寫成報告存進記憶，下一件任務不必重查（[16:48](https://www.youtube.com/watch?v=HN-F-OQe6j0&t=1008s)）。

## 在 artifact 上留言，不打斷執行

回饋方式借自 Google Docs 與 GitHub：選一段文字留言，累積幾則一起送出，例如「不要用 Tailwind，用 vanilla CSS」（[18:23](https://www.youtube.com/watch?v=HN-F-OQe6j0&t=1103s)）。圖片則像 Figma，框一塊區域留言。植物網站的 mockup 示範中，他把標題 "Bring Nature Home" 改成 "Bring Plants Home"，再要求按鈕換成深綠，兩則一起送。Hou 說 agent 被設計成不中斷執行迴圈就能吸收這些留言（[18:42](https://www.youtube.com/watch?v=HN-F-OQe6j0&t=1122s)）；閱讀頁補充，送出只是請求，改動發生在之後。

## 研究與產品互相餵

第三步是當自己最大的使用者（[20:42](https://www.youtube.com/watch?v=HN-F-OQe6j0&t=1242s)）。Google 工程師與 DeepMind 研究員先拿到內部版本，各自撞到問題：基礎設施的人遇到回應慢，computer use 的研究員看到按鈕點不到、捲動很差、在頁面上找不到文字。Hou 說這種觀察是 eval 給不了的。

兩個例子說明迴圈要雙向跑。瀏覽器操作失敗時，原因可能是模型能力不足、資料分布不合，也可能是 harness 給的工具本身有錯，後者要產品團隊自己修。artifact 則是產品先發明的互動，早期模型版本處理得不好，因為訓練資料裡沒有這種「審查」形態；和研究團隊來回之後，到 Gemini 3 Pro 上市時才夠穩（[23:02](https://www.youtube.com/watch?v=HN-F-OQe6j0&t=1382s)）。

## 強度與限制

- 講者介紹的是自家剛上市的產品，整場沒有成效數據；100 毫秒是口述、無量測條件。
- 「Antigravity 會是市場上最先進的產品」是他的預測，依據只有內部自用，勿引用為事實。
- 上市當週容量就不夠，他在台上為此道歉（[5:23](https://www.youtube.com/watch?v=HN-F-OQe6j0&t=323s)）。
- 2025 年的演講，以下類別可能已過時：模型與影像模型的名稱與版本、瀏覽器登入與 profile 的行為、容量與配額、Agent Manager 的版面與 artifact 種類。
- **現況（2026-12-24）**：三個介面合在一個 IDE 的產品形態已經改變。[2026-05-19 的 Antigravity 2.0](https://antigravity.google/blog/introducing-google-antigravity-2) 把 Agent Manager 的概念做成獨立桌面 App，裡面沒有 IDE，對話改依 project 而非 repo 分組。想要 Hou 說的一對多審查介面，現在裝 Antigravity App；要編輯器才裝 Antigravity IDE。官方當時說會把 Agent Manager 從 IDE 移除，查不到是否已完成。

約一年後同一產品團隊的 Ishaan Dey 談 Agent Manager 改版，方向是只顯示最新活動的意義、簡化周邊介面，可視為 Hou「退一步看被委派的工作」這條線的延伸，見 [[Ishaan-Dey-模型變強後重新檢查產品限制]]。使用者端的經驗見 [[Ivan-Leo-把反覆糾正變成檢查與工具]]：他要求 agent 在 PR 嵌入改前改後的錄影，和這場的 walkthrough 是同一種證據，差別是由使用者在動手前指定。跨場對照見 [[AI-Engineer-演講精華-團隊實務與開發工具]]。
