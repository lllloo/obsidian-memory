---
title: ChatGPT Dots
description: OpenAI 在 ChatGPT 推出的常駐 agent：雲端電腦、plugin 連接、背景主動研究與記憶共享機制，含方案地區限制與隱私缺口
created: 2026-10-15
updated: 2026-12-21
source: https://openai.com/index/introducing-dots/
published: 2026-09-29
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - memory
---

**一句話**：dot 是 ChatGPT 內的**常駐（always-on）agent**，2026-09-29 於 OpenAI DevDay 發表。每個 dot 有自己的雲端電腦與瀏覽器，連接你授權的 app 承接持續性工作，在對話之間（裝置關機時也行）繼續推進，有結果或需要你決策時主動回報。

本頁由 deep-research 多來源對抗查證彙整（2026-10-15）。openai.com 與 help.openai.com 會擋直連，官方頁面是透過代理讀取的，只有 learn.chatgpt.com 可以直接讀。**官方文件在推出後兩週內就改過好幾處**，下方標「推出期」的項目引用前要回官方頁再確認。

## 是什麼、怎麼用

**證據強度：高。** 官方公告、release notes、Help Center、learn.chatgpt.com 的說法逐字一致。

- **用法**：給 dot 一個目標，連接它需要的 app，再設定哪些事它可以自己做、哪些要先問你（Help Center 稱為 custom rules）。結果交回給你審，可以隨時暫停。
- **驅動模型**：官方寫的是 GPT-6 Astra。
- **運算環境**：雲端電腦會跨次保留狀態，用來做研究、處理檔案、執行軟體。可以選擇連接你自己的電腦，此功能預設關閉，一次只能連一台，而且那台電腦要在線、開著 ChatGPT app。**已被取代（2026-11-30）**：「一次只能連一台」不再成立，現在[可連接多台、指定任務用哪一台](https://learn.chatgpt.com/docs/dots)，限制改為[每個 thread 一次用一台](https://learn.chatgpt.com/docs/dots/computers-and-apps)；電腦要在線、開著 app 仍成立。
- **app 連接**：走 plugin 生態，官方宣稱可連 4,000 個以上 app（官方數字，未獨立驗證）。**plugin 權限由 dots、ChatGPT、ChatGPT Work、Codex 共用**，dot 只能在你既有的授權範圍內使用已設定的連線。
- **主動研究（proactive research）**：你沒在用它時，它會用已連接的 app 在背景找可以幫忙的事，並存成私人筆記。這時的工具限定唯讀，不能發訊息、不能改 app 內容、不能操控瀏覽器或電腦。**唯讀只限這個背景模式**，dot 正式執行任務時不受此限。
- **聯絡管道**：可在 ChatGPT 桌面版、網頁版、行動 app 傳訊息或語音通話，也能接 Slack 與 Teams（Teams 見推出公告；2026-11-19 讀到的官方開發者 Dots 頁只列 Slack、未列 Teams，見 [[Kundel-Guo-Codex-的新工作方式]]，要用前以當下產品設定為準）。訊息管道要從桌面端設定。2026-10 下旬起另有簡訊管道（Pro beta，限美國、加拿大、墨西哥），見下方方案表的簡訊列。
- 官方另預告「specialist dots」：給企業用，每個 dot 有自己的身分與憑證，負責明確的職務。目前只有企業試點，沒有公開推出。

「24/7 朝目標工作」「隨回饋持續學習」是行銷文案，沒有獨立驗證。

## 記憶與隱私：最需要注意的一節

**證據強度：高。** 來源是官方 Privacy／Safety FAQ 原文，MemoryLake 部落格也逐字引用同一段。

- dot 與 ChatGPT Memory **雙向共享**：dot 會收到 ChatGPT 的記憶與近期對話脈絡，你和 dot 的對話也會回寫到 ChatGPT Memory。dot 也會從已連接的 app 自己建立記憶。
- 關掉 ChatGPT Memory **只會停止之後的共享**，dot 已經收到的資訊不會刪除。
- **推出期**：無法逐條檢視、刪除或修改 dot 的個別記憶，要清除只能整個 dot 重置。重置後，dot 產生的檔案與對話仍會保留。
- ~~這個按鈕的名稱，第三方說已從 Reset 改為 Delete，但本次透過代理讀到的 Help Center 仍寫 Reset，未能確認。~~ **已被取代（2026-10-29）**：官方 [learn.chatgpt.com Controls 頁](https://learn.chatgpt.com/codex/dots/controls)現有「Delete your dot」一節，按鈕名稱是 **Delete**（刪除 dot、無法復原），一手確認了第三方說法；對話、記憶、排程任務怎麼處理，官方只寫「看確認視窗」。上一條「重置後檔案與對話仍保留」是推出期 Reset 的說法，是否適用於 Delete，官方頁未寫明、未查證，Help Center 現況也沒有重讀，**引用前回官方確認**（強度中）。

這和 [[Mem0]] 記錄的「LLM 寫入時自行抽取事實，錯誤會自我放大」屬於同一類設計風險。dot 的情況更麻煩：推出期無法逐條清理，記憶還會回寫到主 ChatGPT。

## 方案、地區、平台（推出期，2026-10-15 查證）

| 項目 | 狀態 | 強度 |
|---|---|---|
| 方案 | Pro（Pro 100／200／500 各層）、Business Premium。Enterprise／Edu／Healthcare 是 beta，預設關閉，須由管理員開啟「Use dots (Beta)」權限——**已被取代（2026-11-30）**：Plus 向部分用戶推出中（仍非全面開放；滿 18 歲，EEA、英國、瑞士除外）；Business Standard 符合資格的成員可用，每人一個 dot；Enterprise／Edu／Healthcare 在符合資格的 workspace 已 GA，2026-11-18 起預設開啟，除非 workspace 選擇退出（[官方 Dots 頁](https://learn.chatgpt.com/docs/dots)，2026-11-30 讀） | 高 |
| 地區 | Pro 推出時排除 EEA、瑞士、英國（原文寫「at launch」）；Business Premium 開放所有支援 ChatGPT 的地區 | 高 |
| 年齡 | 須滿 18 歲 | 高 |
| 推出節奏 | 漸進推出，符合資格的帳號也可能晚幾天才看到 | 高 |
| 費用 | 第一個 dot 含在方案內，不另收費。加購 dot、提升單一 dot 速度或每月工作量的價格未公布 | 高（含在方案內）／中（額度細節） |
| 額度 | 和 dot 對話不計入 ChatGPT 用量；dot 在 Codex 或 ChatGPT Work 啟動的任務會計入。首月的說法從「不計入額度」改成了「額度放寬」 | 中 |
| 平台 | iOS／Android app、桌面 app（含 Windows）、桌面網頁。**行動版網頁不支援**。入口是 `chatgpt.com/dots` | 中（說法有版本落差，見下） |
| 簡訊 | 2026-10 下旬起以 beta 對美國 Pro 漸進推出，走 iMessage 或 Android RCS，一對一對話，可傳文字、照片、語音訊息，需在 dot profile 驗證手機號碼（[官方 Channels 頁](https://learn.chatgpt.com/codex/dots/channels)，2026-10-29 查）。範圍已擴到美國、加拿大、墨西哥的 Pro，仍為 beta（同頁，2026-11-30 查）。推出期另有「由第三方供應商傳送」「Business／Enterprise 不能用」兩點，現行官方文件未載，引用前回查 | 高（推出現況）／低（推出期兩點） |
| 其他 | 推出時 dot 不能主動打電話給使用者，也不能有獨立的 email 地址（可以連接你自己的信箱）。**已被取代（2026-12-21）**：email 部分不再成立，dot 現在可以設定自己的地址，見下方「2026-12-14～18」；主動來電仍未推出，[官方 Channels 頁](https://learn.chatgpt.com/codex/dots/channels)寫「planned for after launch」 | 高 |

**平台的版本落差**：推出當天的公告與 release notes 都寫「首次建立要在桌面完成，之後才能在行動 app 傳訊息」。現行 Help Center 已改成行動 app 也能建立。兩份都是官方文件，差別在修訂時間；轉折點是下節 2026-10-05～09 那輪更新。

Business Premium 至少要兩個席位，這一點只有單一第三方來源（usecarly），強度低。

## 推出後更新

### 2026-10-05～09

**證據強度：高。** 來源是官方 [What's new：Create your dot in the ChatGPT mobile app](https://learn.chatgpt.com/docs/whats-new/dots-october-9-2026)（learn.chatgpt.com 可直讀，已回讀原句）。

- **手機建立 dot**：iOS／Android 的 ChatGPT app 可直接建立 dot、命名、自訂外觀、連接 plugin，並直接開啟該 dot 的對話。推翻推出當天「首次建立限桌面」的說法。
- **委派 Codex**：dot 可以在 Codex 開始工作、跟進既有 thread，並引用 ChatGPT 對話、既有 Codex thread 與 automation 的脈絡；判斷該延續舊 thread 還是開新 thread 的能力也有改進。
- **讀寫 ChatGPT Work automations**：dot 可檢視排程中的工作並修改定期任務。
- **thread 管理**：dot 管理的 thread 會隨工作內容自動改名，重複的「created task」訊息變少。

OpenAI Developer Community 在 2026-10-13 有一篇[使用者轉貼](https://community.openai.com/t/dots-received-another-round-of-updates/1405896)（發文者身分未標示為 OpenAI 員工），內容與上列一致，另列雲端瀏覽與側邊欄載入加快、行動通知減少、審批按鈕不再被裁切、Enterprise 網頁與語音存取修正等小修。這些小修在官方頁屬一般性改進、未明指 dots，強度中。

### 2026-10-12～16

**證據強度：中。** 來源是官方 learn.chatgpt.com 的 what's new（2026-10-29 時效核對時讀到，本頁未保存該期原句）。

- **iOS 入口**：新增「Your dot」Home Screen widget，以及 Apple Shortcuts 的「Open your dot」動作；需較新版 iOS app（官方寫明 1.2026.279 以上，最低版本以官方 what's new 為準）。2026-12-21 回讀補：「Open your dot」動作有 Messaging、Dictation、Call 三種模式，存成捷徑後可綁 Action Button，各入口的對照見 [[常駐-Agent-的語音與系統入口]]。

### 2026-10-26～30

**證據強度：高。** 來源是官方 [Channels 頁](https://learn.chatgpt.com/codex/dots/channels)：「Reach your dot through iMessage or RCS on Android. Texting supports one-to-one conversations. It’s rolling out in beta to ChatGPT Pro users in the U.S.」此為 2026-10-29 讀到的原句；2026-11-30 回讀，末段已改為「in the U.S., Canada, and Mexico」。

- **簡訊正式推出**：兌現推出公告的「texting coming soon」，細節見上方方案表的簡訊列。

### 2026-12-14～18

**證據強度：高。** 來源是官方 [What's new](https://learn.chatgpt.com/docs/whats-new)，2026-12-21 直讀原句。

- **Apple Watch**：「Read messages, dictate replies, or call your dot without taking out your iPhone」，錶面可加捷徑；對 Plus、Pro、Business 漸進推出。
- **dot 自己的 email 地址**：可以寄信給 dot、轉寄或 CC 它，dot 也能用自己的地址寄信給別人並讀回信；官方寫「Only you can give your dot instructions」。Pro 與 Business 可用，Plus 漸進推出。推翻推出期「不能有獨立 email 地址」的說法。
- **Mac 選單列**：不切換 app 就能傳訊息給主要的 dot。
- **操作 iPhone app**：透過 Contacts、Reminders、Apple Home、Alarms plugin 查聯絡人、控制家電、設鬧鐘；官方寫 Plus 與 Pro 可用。

### 首月額度

第三方指南（codersera）稱首月「dot 用量不計入額度」的期間在 2026-10 下旬結束；單一第三方來源、未對官方查證，**引用前回官方確認**。

## 評價：證據不足

查證後沒有留下任何關於實測品質、錯誤率或使用者口碑的主張。**已被取代（2026-12-10）**：已找到兩篇第一手使用心得，見下方「使用者負評」。媒體報導多半只是轉述官方規格，DataCamp 明說推出時沒有獨立第三方評測。官方自己也警告 dot 會犯錯，包括在遵循你設定的規則時，重要工作要自行審閱。來源清單裡有 DevDay 現場出包、實務者存疑之類的報導，但相關主張都沒有通過查證，本頁不引用。

### 使用者負評（2026-12-10 補）

2026-12-10 Query 補：做了一般網路搜尋並回讀原頁。下面兩篇是**實際用過的單一使用者心得，不是系統性評測**。兩篇的結論都是「方向對，但現在不可靠」，並不是說它完全不能用。

- [Mete Polat〈ChatGPT Dot Review: Your Chief of Staff is Still an Intern〉](https://metedata.substack.com/p/chatgpt-dot-review-your-chief-of)（2026-10-15，作者推出後每天試用）：結論是「Not quite」，說 dot 是「basically a light wrapper on top of Codex」，目前「you're babysitting」。他列的問題有：語音通話粗糙；工作入口太多（chat、Codex thread、dot 三選一）；Codex 瀏覽器開著的頁面 dot 看不到；在 chat 給過的審批不會帶到其他 thread；本機只能配對一台；任務被派進錯的 thread，定期任務無聲停掉；看不出 dot 有沒有在做事。不過他也認為這「is just the right next shape for agentic AI」。
- [OpenAI Developer Community 使用者回饋](https://community.openai.com/t/feedback-on-dots-core-reliability-workflow-design-computer-control-and-user-experience/1415064)（2026-11-11，自述用了數週）：核心抱怨是 dot「frequently fails to retrieve or incorporate information from previous conversations」，連為了彌補記憶而寫的筆記也常忘了讀。其他問題：看不出工作狀態；安全限制會中斷瀏覽器 session；部分網站在雲端電腦上回 404；UI 像「Codex with a simple animated avatar attached」。

**勿引用**：搜尋摘要歸給 dot 評測的「20 到 30 分鐘才做完頭像」「call button didn't work」「isn't worth switching to yet」「Claude, Grok Bot and Hermes already do the job better」，回讀上面兩篇與 Emergent 彙整頁時都找不到原句。Emergent 的〈ChatGPT Dots Review 2026〉轉述了 Reddit 上的「incredibly slow and lazy」「repeatedly loses permissions」，但那是 SEO 彙整頁、作者沒有實測，只能算二手來源。

## 查證翻案紀錄（2026-10-15）

- **「可語音通話、可接 Slack 與 Teams、簡訊即將推出」**：自動查證以 1 比 2 的票數否決，但回讀[官方公告](https://openai.com/index/introducing-dots/)原文後確認逐字存在（「message or call dots in ChatGPT on desktop, web, and mobile」「message your dot in Slack and Teams, with texting coming soon」），**已翻案、可引用**。
- **「只能在桌面建立、行動裝置不行」**：同樣以 1 比 2 被否決。這句是推出當天的官方說法，現行 [Help Center](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot) 已改成行動 app 也能建立。**已被取代（2026-10-15）**：現況見上方平台列。`chatgpt.com/dots` 這個入口確實出現在 Help Center 的疑難排解段落。

## 開放問題

- Pro 在 EEA、瑞士、英國何時開放？當初排除是因為法規，還是單純分批推出？
- 加購 dot 的價格與額度單位是什麼？首月放寬期結束後的實際額度有多少？
- 實測的任務完成品質、錯誤率，以及主動研究實際上有多好用？

## 關聯

- [[LLM-方案定價與-coding-agent-比較]] — dot 只有 Pro 與 Business Premium 才有（**已被取代（2026-11-30）**：Plus 部分用戶、Business Standard、Enterprise／Edu／Healthcare 也已納入，見上方方案表），而且推出時出現了 Pro 500 這一層，該頁 2026-11-09 覆核已補記 Pro 三檔。dot 在 Codex 啟動的任務會吃同一份 Codex 額度。
- [[長跑-Agent-的目標定義與計畫工具]] — dot 的「給目標＋設定自主規則＋持續推進」是該頁目標檔機制的產品化形態。但官方沒有公開停止條件或驗收判準怎麼定，該頁對 reward hacking 與走偏的警告同樣適用。
- [[ChatGPT-dot-與-Grok-Bot-的互通管道]] — 延伸：dot 沒有公開 API 或 webhook 入口，要跟 Grok Bot 這類外部 agent 傳話只能借 Slack、email 或共用 app。
- [[常駐-Agent-的語音與系統入口]] — 延伸：dot 的通話、Apple 捷徑、Action Button、Apple Watch 入口，與 Grok Bot、Muse 的對照。
- [[Mem0]] — 同屬「agent 自行累積記憶」的設計；dot 推出期無法逐條刪除記憶，與該頁的記憶污染問題屬於同類風險。
