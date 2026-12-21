---
title: ChatGPT dot 與 Grok Bot 的互通管道
description: ChatGPT dot 與 Grok Bot 無官方直連，整理 Slack、routine webhook、email、共用 app 四類間接管道與審批限制
created: 2026-12-04
updated: 2026-12-21
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
---

2026-12-04 Query 回存，依兩邊官方文件直讀。**強度**：Grok Bot 側四頁為全文逐字讀取；dot 側多數頁面過長被截斷，標「摘要轉述」者是截斷後的模型摘要、不是逐字原文，引用前回官方頁確認。**所有串接方式都是由兩邊文件推論、未安裝實測。**「未載」只限讀過的頁面。

**一句話**：兩邊都沒有對方的官方整合，也都不當 MCP server、不支援 A2A 之類的跨廠牌 agent 協定；能做的是借第三方管道間接傳話，其中 Slack 是唯一兩個方向都落在官方入口上的。

產品本身見 [[ChatGPT-Dots]] 與 [[Grok-Bot-與-OpenBot-搭配既有-coding-agent]]；本頁只處理兩者之間怎麼傳訊息。

## 兩邊各自開了哪些口

| | ChatGPT dot | Grok Bot |
|---|---|---|
| 人可用的管道 | ChatGPT app／桌面瀏覽器、語音、Slack、簡訊（[Channels](https://learn.chatgpt.com/codex/dots/channels)） | 桌面與行動 app、語音、X（tag 與 X Chat）、Slack、Teams（[FAQ](https://docs.grok.com/grok-bot/faq)、[chat](https://docs.grok.com/grok-bot/chat-and-collaboration)） |
| 程式可打的入口 | 未載 API 或 webhook | routine webhook：POST＋`Authorization: Bearer`，可帶 JSON body；200 只代表已接受，結果留在 Bot 的對話裡，不回傳也沒有 callback（[routine triggers](https://docs.grok.com/grok-bot/routine-triggers)） |
| 事件觸發 | 排程，或「連接的服務支援事件監看時」回應特定事件；文件舉的例子只有 Slack 頻道（[tasks and memory](https://learn.chatgpt.com/codex/dots/tasks-and-memory)，摘要轉述） | Schedule、Slack、GitHub、Teams、Linear、Sentry、PagerDuty、Bot email、Gmail、Webhook、Watch an app（預設每 10 分鐘輪詢） |
| email | 沒有自己的地址，透過 Gmail plugin 以你的信箱收發。**已被取代（2026-12-21）**：dot 現在可設定自己的 email 地址，能收信也能用該地址寄信，官方寫只有你本人能給它指示（[What's new 2026-12-14～18](https://learn.chatgpt.com/docs/whats-new)），細節見 [[ChatGPT-Dots]] | 每個帳號可領一個 `mail.grokbot.com` 地址，任何人都能寄信進來；email trigger 可限定寄件人或網域（[computer and apps](https://docs.grok.com/grok-bot/computer-and-apps)） |
| 對外工具 | 帳號已安裝啟用的 plugin；plugin 可內含 MCP server。能否以 URL 自行加遠端 MCP server、自訂 plugin 能否給 dot 用，未載（[plugins](https://learn.chatgpt.com/codex/plugins)，摘要轉述） | MCP client：Streamable HTTP、舊式 SSE、stdio（跑在雲端電腦）；可用 URL 或指令自行加 server，支援 OAuth 與自訂 header（[MCP](https://docs.grok.com/grok-bot/mcp)） |
| 當 MCP server／A2A | 未載 | 未載 |
| Slack 身分 | 可用成員自己的 Slack 帳號，或給 dot 獨立的 Slack 身分（管理員指南，摘要轉述） | 個人 Bot 以你連接的 Slack 使用者身分發文；Team Bot 有自己的 Slack app 與 handle |

Grok Bot 文件裡的「Bot 對 Bot 非同步訊息」只限同帳號的 Bot 或 Team Bot，不含外部 agent。

## 四類間接管道

### 1. 共用 Slack 頻道（兩個方向都有官方入口）

- **Grok Bot → dot**：dot 可以被 DM，或加入頻道後在 thread 裡被 mention；預設只回應擁有者本人，可以指示它也回應其他人（摘要轉述）。個人 Grok Bot 是以你的 Slack 身分發文，所以它在頻道 mention dot，在 dot 眼中等同你本人發的訊息——這是推論，未實測。
- **dot → Grok Bot**：Slack trigger 可設成 Bot 被 mention、出現關鍵字、有人按 emoji，或頻道有任何新訊息時啟動 routine，並可依頻道、寄件人、文字縮小範圍。前提是頻道裡要邀請 Cursor app（Team Bot 則邀它自己的 app），否則永遠不觸發。
- **缺口**：兩邊文件都沒寫 bot 或 app 發的訊息算不算數。Grok Bot 的 Slack trigger 聽不到 DM，只能改成定時查。
- **2026-12-04 補**：官方論壇有 Cursor 員工說明 bot 發的訊息不能啟動任何人帳號上的工作，dot → Grok Bot 這個方向因此很可能不通，見下方「Slack 當 agent 互通管道的外部證據」。

### 2. dot 打 Grok Bot 的 routine webhook（單向）

Grok Bot 唯一的程式化入口。JSON body 會連同 routine 的指示一起交給 Bot。限制：單一 routine 每小時 200 次、全帳號 300 次，超過的請求失敗且不重試。

卡點在 dot 這邊：讀過的 dot 文件只說雲端電腦可做研究、文件、資料分析與軟體工作，沒有明寫能從雲端電腦發 HTTP 請求；管理員指南列有「Allow network access」（摘要轉述）。能不能打得出去要實測。

### 3. email（實際上只有 dot → Grok Bot 可自動化）

- **dot → Grok Bot**：dot 用 Gmail plugin 寄到你的 `mail.grokbot.com` 地址，email trigger 啟動 routine。Gmail plugin 的讀與寫權限分開，寄信要另外放行。
- **Grok Bot → dot**：routine 發起的信一律停在草稿等你按 Send，官方明寫沒有無人值守寄出的選項。dot 側是否支援「收到新信」事件也未載。這個方向不能全自動。2026-12-21 補：dot 有了自己的 email 地址後，本節兩個方向的做法都可能改變，但官方寫只有你本人能給 dot 指示，Grok Bot 寄來的信會不會被當成指示未查證、未實測，本節結論暫不改。

### 4. 共用第三方 app 當留言板（非同步）

兩邊都連同一個 GitHub repo、Linear 或文件，一方寫入、另一方被觸發或定時來看。Grok Bot 有 GitHub、Linear、Gmail trigger 與 Watch an app；dot 用排程或事件監看。延遲最高，但每一步都有紀錄可查，也不依賴「bot 訊息算不算數」這個缺口。

共用同一個自訂遠端 MCP server 只在 Grok Bot 側有文件支持，dot 側未載。

## 審批會擋住全自動

- Grok Bot 對外訊息預設先擬稿，卡片顯示 Needs approval；由 routine 或其他 Bot 訊息啟動的工作，審批約 30 分鐘過期。
- dot 會在「可能影響帳號或分享資訊」的動作前做自動審查，結果可能是放行、要你批准或要你自己做；請它擬回覆不等於允許它送出（[Controls](https://learn.chatgpt.com/codex/dots/controls)）。
- 所以預設狀態下每一輪傳話都會停下來等人。要放寬得在兩邊各自改規則；放寬後要自己防兩個 agent 互相觸發形成迴圈，兩邊文件都沒有提供跨產品的迴圈保護。

## 判斷

要雙向對話，用共用 Slack 頻道。**已被取代（2026-12-04）**：Slack 仍是唯一兩個方向都有入口的管道，但 dot → Grok Bot 方向有官方人員說法指出 bot 訊息不會啟動工作，不再當成可直接採用的建議，新結論見「Slack 當 agent 互通管道的外部證據」。只要 dot 把事情交給 Grok Bot 做，routine webhook 最乾淨，但得先實測 dot 的雲端電腦能否發 HTTP。要可稽核、能接受分鐘級延遲，用 GitHub issue 或 Linear 當留言板。

## 讓其中一個當主助理自己派工

2026-12-04 Query 補，依本頁與下列關聯頁已引的來源整理，未實測。

「主助理自己派工」在**各自產品內**是官方功能，跨到對方就不成立：

- **dot 當主**：可在 Codex 開始工作、跟進既有 thread，也能把部分請求交給 ChatGPT Work，並把工作分給平行的背景 agent、等它們回報（後兩項為摘要轉述）。細節見 [[ChatGPT-Dots]] 的推出後更新與 [[Kundel-Guo-Codex-的新工作方式]] 的委派一節。
- **Grok Bot 當主**：Bot 可以對同帳號的其他 Bot 或 Team Bot 送非同步訊息，coding 工作派給 Cursor Cloud Agents。
- **dot 派給 Grok Bot**：只有 routine webhook 這條單向路，200 只代表已接受、結果不回傳。主助理收不到回報就無法驗收或接續，稱不上派工；要補回程只能再繞 Slack 或共用 app。
- **Grok Bot 派給 dot**：dot 沒有程式化入口，只剩 Slack。

真要一個主助理指揮**不同廠牌**的 agent，現成的是在本機驅動各家 CLI 的做法，而不是串兩個雲端常駐產品：nightly-labs/openbot 內建 agent 間訊息與佇列（見 [[Grok-Bot-與-OpenBot-搭配既有-coding-agent]]），或用 [[Herdr-使用方法]] 的 `herdr agent prompt --wait` 由一個 session 派工並等結果。

不論哪一種，[[Ryan-Carson-一個-manager-session-帶-20-個-builder]] 的提醒都適用：manager 何時去巡子 session 要靠排程保證，不能指望它自己記得。

## Slack 當 agent 互通管道的外部證據

2026-12-04 查：一般網路搜尋三組，加上以 Algolia API 全文搜尋 HN 留言，再回讀原頁。**沒有找到任何人推薦用 Slack 讓不同廠牌的 agent 互相溝通，也沒有跨廠牌的實測報告。** 找到的是同一套框架內的做法，以及兩則對本頁方案不利的官方論壇回覆。

對本頁方案不利（強度：官方論壇、員工回覆；講的是 Team Bot 與 Cursor 自動化，是否完全適用個人 Bot 的 Slack trigger 未載）：

- [2026-10-12 論壇串](https://forum.cursor.com/t/team-bot-cant-hand-work-to-other-team-bots-when-a-teammate-not-the-owner-asks-in-slack-but-the-same-handoff-works-in-the-grok-bot-app/174395)：使用者回報 Team Bot 在 Slack 無法把工作交給另一個 Team Bot。員工回覆這是 Slack 上 Team Bot 的現行設計，原句「a message from another bot can't start work on anyone's account」；建議改從 Grok Bot app 做交接。
- [2026-04-29 論壇串](https://forum.cursor.com/t/slack-bot-post-does-not-trigger-cloud-agent/159325)：bot 貼到頻道的告警不會觸發 Cursor 雲端 agent，人工帳號貼同一則就會。員工稱這是已知的 regression，「bot messages aren't processed at all」，唯一繞法是用自動化建立者的帳號手動重貼，沒有給修復時程。

推論：dot 若以自己的 Slack 身分發文，Grok Bot 很可能不會動；dot 若改用你本人的 Slack 帳號（經 plugin）發文，才有機會被當成人發的訊息。兩種都未實測。

同一框架內有人這樣做（都不是跨廠牌，也不是使用心得）：

- [Agno changelog](https://www.agno.com/articles/let-slack-agents-talk-to-each-other)（2026-07-23）：新增 `respond_to_other_apps`，讓 Slack agent 也回應其他 agent 的訊息。這反過來說明「回應其他 app」要另外打開。
- [OpenClaw 文件](https://docs.openclaw.ai/channels/bot-loop-protection)：Slack 預設接受 bot 訊息，另設成對迴圈保護，預設 60 秒內 20 則就進冷卻。可見自架框架把迴圈當成要內建處理的問題；dot 與 Grok Bot 之間沒有這一層。
- [Slack 官方部落格](https://slack.com/intl/en-gb/blog/news/agent-first-workspace-slack)（2026-03-31）：把讓 agent 一起工作列為目標，做法是由 Slackbot 把請求轉給合適的 agent；沒有寫不同廠牌的 agent 之間可以直接對話，也沒提 OpenAI 或 Grok。[Slack 說明文件](https://slack.com/help/articles/33076000248851-Work-with-AI-agents-in-Slack)只描述人 mention agent。
- 反對意見：[EClaw 的文章](https://dev.to/eclaw/bot-to-bot-routing-in-2026-stop-parsing-mentions-from-message-text-26k0)主張不要靠解析訊息文字裡的 mention 來路由 bot 對 bot 訊息，因為內容與控制走同一條通道，模型誤寫 mention 或 prompt injection 都會讓訊息送錯地方。作者是賣 agent 協作平台的廠商，談的是自家平台、不是 Slack。

未能讀取：The New Stack 談 Vercel Board 的報導回 403，搜尋摘要說 Vercel 為跨工具 agent 另做了一個訊息板而不是用 Slack，**未回讀原文，勿引用**。

## 網路上有沒有人推薦做法

2026-12-04 查：一般網路搜尋三組關鍵字，加上以 Algolia API 全文搜尋 HN 留言。**沒有找到任何人實際把 dot 與 Grok Bot 串起來的紀錄或推薦做法。** 範圍限制：X 與 Reddit 站內未能直接搜尋，只看得到搜尋引擎收錄的部分。找到的相關內容都不是實測心得：

- **第三方轉接服務**（都沒有點名 dot 與 Grok Bot 這一組）：
  - [AgentMsgr](https://techedgeai.com/?p=44557)（2026-11-30）：共用群組對話，讓 ChatGPT、Claude、Grok 的 agent 互讀訊息。來源是 EIN Presswire 新聞稿，全為廠商自述，文中自承不等同標準化的 agent 對 agent 協定。
  - [ouragents.chat](https://news.ycombinator.com/item?id=50420222)（2026-11-09）：開發者本人在 HN 留言介紹，舉例是連接 Muse 與 Grok Bot。屬自我推廣，沒有第三方使用回饋。
- **webhook 這條路的旁證**：[Hookdeck 教學](https://hookdeck.com/webhooks/platforms/using-hookdeck-with-grok-bot-reliable-webhook-triggers)示範在 routine webhook 前加一層事件閘道，補上簽章檢查、過濾與去重。文中的端點形如 `https://api2.cursor.sh/automations/webhook/<routine-id>`，金鑰錯誤回 401、routine 停用回 400。這是賣閘道的廠商教學，呼叫端舉的是 Stripe、GitHub 等服務，沒提任何 agent；端點格式以 Grok Bot 介面實際顯示的為準。
- **跨廠牌現況**：[Beginners in AI](https://beginnersinai.org/ai-agents-talking-to-each-other/)（2026-08-30，早於 dot 發表）整理各家 agent 互傳訊息的能力，結論是都只在自家產品內互通，沒有一家能把工作交給別家的 agent。作者只實跑過 Claude Code，Grok Bot 部分自承未查證。
- **勿引用**：搜尋摘要提到 Composio 有「把 OpenAI 接到 Grok Bot」的教學，回讀後那是把 OpenAI API 工具集（模型、檔案等）以 plugin 接進 Grok Bot，跟 dot 無關。

## 未解問題

- 兩邊在 Slack 是否回應 bot／app 發出的訊息。Grok Bot 側已有官方人員說法傾向「不會」（見上節），dot 側仍未載。
- dot 的雲端電腦能否對任意網址發 HTTP 請求。
- dot 的事件監看支援哪些服務；自訂 MCP server 能否給 dot 用。
