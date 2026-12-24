---
title: 常駐 Agent 的語音與系統入口
description: dot、Grok Bot、Muse 三個常駐 agent 能否像 Siri 那樣用：語音通話、Siri 捷徑、Action Button、手錶與眼鏡喚醒詞現況
created: 2026-12-21
updated: 2026-12-24
verified: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
---

2026-12-21 Query 回存。**強度**：dot 與 Grok Bot 兩節是官方文件直讀原句；Muse 的通話、眼鏡與 Muse Charm 有 Meta 官方頁，手錶、捷徑與 CarPlay 操作來自媒體，強度中。**全部未安裝實測。**「未載」只限讀過的頁面。入口變動很快，要用前回官方頁確認。

**一句話**：三家在手機上都沒有「Hey XXX」背景喚醒詞。最接近 Siri 的是 Grok Bot（官方 Siri 捷徑、Action Button 一鍵通話），dot 次之（Apple 捷徑的通話模式、Action Button、Apple Watch），Muse 有真正的喚醒詞，但只在 Meta 眼鏡上。三家都已有 Apple Watch app，也都能在 CarPlay 通話，這兩項不再是選擇的差別；Android 上 Grok Bot 還能設為預設助理。

## 對照

| | ChatGPT dot | Grok Bot | Meta Muse |
|---|---|---|---|
| 即時語音通話 | 行動 app、桌面 app、桌面瀏覽器 | 桌面、iPhone、Android | Muse app（手機、web、Mac），限美國 |
| 手機背景喚醒詞 | 未載 | 無 | 未見 |
| Siri／Apple 捷徑 | 「Open your dot」動作，有通話模式；文件未提 Siri | 官方寫明可從 Siri、Spotlight、Shortcuts 執行 | 第三方捷徑庫列有通話與聽寫捷徑，是否官方動作不明 |
| Action Button | 可綁存好的捷徑 | 可直接綁「Start Voice Chat」 | 僅見第三方捷徑 |
| Apple Watch | 有：讀訊息、聽寫、通話、錶面捷徑 | 有：通話、錶面捷徑 | 有：通話、文字、聽寫（另有 Wear OS） |
| CarPlay | 可通話（官方文件未載，依據是 OpenAI 員工貼文） | 可通話 | 可通話、開新對話 |
| Android 預設助理 | 未載 | 可設定（官方文件未載） | 未見 |
| 眼鏡／穿戴喚醒 | 無 | 無 | Meta 眼鏡，喚醒詞是自訂名字、「Hey Muse」或「Hey Meta」（依型號），美國 beta |
| 操作手機內建 app | 聯絡人、提醒事項、Apple Home、鬧鐘 | 行事曆、聯絡人、位置、鬧鐘；iPhone 另有提醒事項、Home | 未查 |
| agent 主動打給你 | 官方寫「planned for after launch」 | 會打給你接手它代打的電話；其他主動來電未載 | 未見 |

## ChatGPT dot

來源是官方 [Channels 頁](https://learn.chatgpt.com/codex/dots/channels)與 [What's new](https://learn.chatgpt.com/docs/whats-new)，2026-12-21 直讀原句。

- **通話**：在對話內按電話鍵，行動 app、桌面 app、桌面瀏覽器都可以；通話中可以同時打字。結束通話不會中斷已交辦的工作。dot 主動來電仍是「Calls initiated by your dot are planned for after launch」。
- **Apple 捷徑**：ChatGPT 提供一個「Open your dot」動作，有三種 Mode：Messaging（開對話，預設）、Dictation（開始語音轉文字）、Call（開始通話或回到進行中的通話）。存成捷徑後可以綁到 Action Button，或從 Shortcuts 的 widget 執行。官方寫明「The action opens ChatGPT and requires authentication」，所以它是開 app 進入該模式，不是在背景回答。
- **Siri**：官方頁沒有出現 Siri。iOS 的捷徑一般可以用 Siri 喊名稱執行，這是 Apple 平台的通則、不是 OpenAI 文件所載；鎖定畫面下能否全程免手**未實測**。
- **Home Screen widget**：「Your dot」widget 點了開對話；另可打開訊息鍵與電話鍵，預設關閉。
- **Apple Watch**（2026-12 中旬起對 Plus、Pro、Business 漸進推出）：讀訊息、聽寫回覆、通話；錶面可放 Open Chat、Start Dictation、Call Dot 三種捷徑。系統版本需求以官方頁為準。
- **Mac 選單列**：可以不切換 app 直接傳訊息給主要的 dot，看得到電話鍵時也能通話。
- **操作 iPhone app**：安裝 Contacts、Reminders、Apple Home、Alarms 這幾個 plugin 後，可以叫 dot 查聯絡人、關燈、設鬧鐘、加提醒事項。官方寫 Plus 與 Pro 可用。
- **未載**：喚醒詞、CarPlay、Android 預設助理。Android 在讀過的頁面只出現在簡訊（RCS）管道。CarPlay 一項**已被取代（2026-12-24）**：dot 自 2026-11-20 起可以從 CarPlay 通話（[OpenAI 開發者體驗負責人貼文](https://x.com/romainhuet/status/2123924316110966824)；官方文件仍未載，方案與地區限制不明，未實測）。ChatGPT app 的 CarPlay 功能需要 iOS 26.4 以上（[官方說明](https://help.openai.com/en/articles/20001153-using-chatgpt-in-carplay)）。

## Grok Bot

來源是官方 [mobile 頁](https://docs.grok.com/grok-bot/mobile)、[chat and collaboration](https://docs.grok.com/grok-bot/chat-and-collaboration)、[FAQ](https://docs.grok.com/grok-bot/faq)、[deep links](https://docs.grok.com/grok-bot/deep-links)，2026-12-21 直讀原句。

- **通話（voice chat）**：桌面、iPhone、Android 都有。輸入框清空時才會出現「Start voice chat」。一次只能跟一個 Bot 通話，群組不支援；手機上有來電或其他 app 佔用音訊時通話會結束；較新的[更新紀錄](https://x.ai/bot/changelog)（Android 2026-12-10、iPhone 2026-12-15）則寫其他 app 發出聲音時通話會保持連線，與說明頁不一致，未實測。
- **Siri 與捷徑（iPhone）**：官方提供四個捷徑，可從 Siri、Spotlight 或 Shortcuts 執行：List Bots、Send Message、Start Dictation、Start Voice Chat。官方舉的例子是對 Siri 說「Send a message in Grok Bot」。Start Dictation 可以不開 app 就聽寫訊息給 Bot，條件是 iPhone 已解鎖；進行中會在鎖定畫面與動態島顯示 Live Activity。
- **Action Button**：在 iPhone 設定把 Action Button 指到 Grok Bot 的 Start Voice Chat，按一下開始通話，通話中再按一下掛斷。
- **操作手機 app**：iPhone 與 Android 都能讀寫行事曆、查聯絡人、讀位置、設鬧鐘與計時器；iPhone 另有提醒事項與 Apple Home。**限制**：Grok Bot app 必須開著，關掉或退到背景時 Bot 碰不到手機 app。這一點跟 Siri 差很多。
- **deep link**：`grokbot://app/v1/prompt?id=<bot-id>&text=<message>` 會開啟對話並把文字填進輸入框，不會自動送出。
- **喚醒詞**：沒有。Cursor 論壇 [2026-10-02 的回覆](https://forum.cursor.com/t/hey-grok-equivalent-for-hey-google-or-hey-siri-is-this-even-possible/173550)說「iOS and Android only let the built-in assistant listen for a wake word in the background, not regular apps」。回覆者是官方的支援工程師（論壇帳號標為 staff），但這是員工說法，不是 Apple 或 Google 的文件。這個限制是平台層的，三家的手機 app 都受它約束。
- **Android 預設助理**：同一串有使用者在 2026-10-23 說 Grok Bot 已於 10-20 成為 Android 預設助理選項。只有這一則使用者貼文，官方 mobile 頁未載，**未確認，引用前回查**。**已被取代（2026-12-24）**：可以確認有這個選項，在 Android 的「Default digital assistant app」設定裡選 Grok Bot，之後用系統的助理快捷操作就能叫出它，但這不是喚醒詞（[Tesla North 對官方員工影片的描述](https://teslanorth.com/2026/10/20/grok-bot-x-dms-android-assistant/)，二手；[員工原貼文](https://x.com/mattyp/status/2112550158885917122)的章節列有「Invites and Android Assistant」；官方說明頁仍未載，未實測）。
- **Apple Watch**：未推出，論壇 2026-12-07 的回覆只說在評估。CarPlay 有功能請求串，未讀內容。**已被取代（2026-12-24）**：兩者都已推出。
  - 手錶 app 於 [2026-12-10 發布](https://x.com/bot/status/2131129663707898296)，可以通話，錶面有 Call your Bot、Active Call 等捷徑（[官方更新紀錄](https://x.ai/bot/changelog)），[App Store](https://apps.apple.com/us/app/grok-bot/id6794501026) 標示需 watchOS 26 以上；能否在手錶上聽寫未查到。
  - CarPlay 於 [2026-12-18 發布](https://x.com/bot/status/2133975379274551591)，iPhone app 需 1.32.0 以上，可在車機上通話、靜音與掛斷（操作細節來自 [9to5Mac](https://9to5mac.com/2026/12/18/grok-bot-apple-carplay/)）。官方 mobile 說明頁兩項都還沒寫，未實測。
- Bot 可以代你打電話給商家，也能在對話裡傳語音訊息。官方只寫[部分國家可用](https://docs.grok.com/grok-bot/chat-and-collaboration)，要直接問 Bot 能打到哪裡，文件沒有列國家名單。Bot 也能撥到你自己驗證過的號碼，同意通話條款後不必逐次核准（[官方更新紀錄](https://x.ai/bot/changelog)，2026-12-11）；它代打電話、需要你接手時會打給你（同一更新紀錄，2026-12-14）；除此之外會不會主動打來，讀過的頁面未載。

## Meta Muse

Muse 是 Meta 在 2026-09 推出的個人 agent，有獨立 app，也能在 WhatsApp 裡用。通話、眼鏡與 Muse Charm 依據 Meta 官方頁；手錶、捷徑與 CarPlay 操作依據媒體，**強度中**。

- **通話**：2026-11 初加入即時語音，從 app 右上角的電話圖示開始，手機、web、Mac 都有，先在美國推出（[Meta 官方公告](https://about.fb.com/news/2026/11/introducing-muse-ai-voice-expressive-avatars/)）；未查到擴大到其他地區的公告。
- **手錶**：[TechCrunch 2026-11-10](https://techcrunch.com/2026/11/10/metas-ai-agent-muse-lands-on-apple-watch/) 報導 Apple Watch 與 Wear OS 可以通話、傳文字、聽寫。
- **CarPlay 與 widget**：[App Store](https://apps.apple.com/app/6760173601) 的版本說明有「Muse is now on Apple CarPlay」（2026-12 上旬）與 Home Screen 的 Feed widget。在 CarPlay 要先開啟 Muse app，再選 Call Muse（通話）或 New Chat（開新對話），它不能控制車輛或 iPhone 功能（[MacRumors](https://www.macrumors.com/2026/12/07/meta-muse-carplay/)、[9to5Mac](https://9to5mac.com/2026/12/18/ai-chatbot-apps-for-carp)，二手）。CarPlay 不支援第三方喚醒詞，所以 dot 與 Grok Bot 在車上同樣不能靠喊名字叫醒。
- **捷徑**：[Matthew Cassinelli 的捷徑庫](https://matthewcassinelli.com/new-shortcuts-library-muse-meta/)（2026-11-06）列了八個 Muse 捷徑，包含 Start a call with Muse、Dictate and send to Muse。文章沒說這些是 app 官方提供的動作還是變通做法，也沒提 Siri；App Store 版本說明同樣沒提 Siri 或 Shortcuts。
- **眼鏡喚醒詞**：[TechCrunch 2026-12-16](https://techcrunch.com/2026/12/16/muse-arrives-on-meta-ai-glasses-in-the-us/) 寫「The agent will be activated by a wake word, which is whatever name users choose to call their Muse」，美國 beta。存取敏感資訊時仍要先解鎖手機。這是三家裡唯一真正「喊名字就醒」的入口，但要有 Meta 眼鏡。
- **未確認，引用前回查**：搜尋摘要另稱喚醒詞是「Hey Meta」或「Hey Muse」、眼鏡一次只能啟用一個助理、誤喚醒錄音 90 天內刪除。回讀 TechCrunch 該篇找不到這三句，Meta 官方頁沒有讀，不能確認也不能否定。**已被取代（2026-12-24）**：三點都屬實，[Meta 官方說明頁](https://meta.com/en-gb/help/ai-glasses/1391796469223757)有寫（官方一手、未實測）。
- **眼鏡 beta 的限制**（同一說明頁）：限美國且排除伊利諾州與德州、18 歲以上、使用英語。有些型號不支援自訂名字與「Hey Muse」，只能說「Hey Meta」。要先在 Meta AI app 把眼鏡的助理切換成 Muse，切換後 WhatsApp、Strava、Apple Music 與經 Instagram 或 Messenger 的通話等功能暫時不能用。
- Muse Charm 這個穿戴裝置在 11 月初的報導裡還是「upcoming」，現況未查。**已被取代（2026-12-24）**：已在美國開賣，299 美元、首批限量、限 18 歲以上，可走 Verizon 5G 或 Wi-Fi，不必靠手機；要按下帶指紋感測的按鍵再說話，不是喚醒詞（[Meta 官方公告](https://about.fb.com/news/2026/12/meet-muse-charm-the-on-the-go-device-made-just-for-your-muse/)，2026-12-03）。
- 手機喚醒詞與 Android 預設助理都未見。

## iOS 27.3：變強的是 Siri 自己，沒有開放第三方入口

2026-12-21 補。來源是 Apple 官方 [About iOS 27 Updates](https://support.apple.com/en-us/149076) 與開發者 [iOS 27.3 Release Notes](https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-27_3-release-notes)，兩頁直讀原句；發佈日與 App Store 開放時程來自媒體，強度中。

- **有的**：這版的重點是 Siri AI。官方列的是單次請求可處理最多 1,000 封信、訊息、照片與檔案；個人脈絡延伸到 Health 與 Fitness；Messages、Mail、Safari 有更多可執行的動作；一句話控制多個智慧家電與場景。語言新增繁體中文、越南文、土耳其文、挪威文。這讓 Siri 自己更接近上面三家「幫你做事」的定位。
- **限制**：官方寫「Siri AI is not available in the EU or mainland China」，機型要 iPhone 15 Pro 或 iPhone 16 以後。部分功能有每日用量上限，特定 iCloud+ 方案可提高。台灣是否在開放地區，讀過的頁面沒有點名，以 Apple 的 feature availability 頁為準。
- **台灣現況（2026-12-21 續查）**：Apple 台灣官網的 [Apple Intelligence 頁](https://www.apple.com/tw/apple-intelligence/)標示「Siri AI 適用於繁體中文」，註腳寫 Siri AI Beta 版隨 27.3 推出，裝置須設為支援的語言。繁體中文在 27.3 才加入，所以台灣使用者要到這版才有 Siri AI。[台灣版功能適用範圍頁](https://www.apple.com/tw/ios/feature-availability/)列出繁體中文可用的有 Siri AI、使用 Siri 撰寫、視覺智慧、相機的 Siri 模式；Siri 的「生動聲音」只列英文。[台灣版更新說明](https://support.apple.com/zh-tw/149076)的 27.3 一節沒有列出英文版的「單次 1,000 筆」與 Health 脈絡兩項，繁體中文是否適用**未確認**。iCloud+ 提高用量的[官方頁](https://support.apple.com/en-us/127901)列的排除地區是中國、巴西、歐盟、英國、南韓，沒有台灣。
- **沒有的**：讀過的官方頁與四篇媒體報導都沒有提到讓第三方 app 當預設語音助理、接管側鍵或喚醒詞。上面「手機背景喚醒詞」那一列不因這版而改變。側鍵有一個地區例外：在日本，使用者可以讓長按 iPhone 側鍵啟動有支援的第三方語音對話 app，條件是 Apple 帳號地區設為日本且人在日本（[Apple 開發者文件](https://developer.apple.com/documentation/appintents/launching-your-voice-based-conversational-app-from-the-side-button-of-iphone)）。台灣不適用；三家是否支援未查到。
- **家用螢幕 HomeView**：HomeView 27.3 起，有支援的第三方語音對話 app 會自動出現在 HomeView，配對的 iPhone 需 iOS 27.3 以上（[Apple 官方更新說明](https://support.apple.com/en-gw/127196)）。Apple 沒有列出 app 名單；[9to5Mac](https://9to5mac.com/2026/12/18/ai-chatbot-apps-for-carp) 稱支援 CarPlay 的 AI app 都會出現，包含 Grok Bot、Muse 與 ChatGPT（二手）；在上面能否直接跟 dot 通話未查到。
- **第三方 app 接 Siri AI 還在開發者預覽**：release notes 寫明 Siri AI Developer Preview 只對開發簽署與 TestFlight 內部測試的 app 生效；上架 App Store 的 app，Siri AI「understands only actions and content that fit system-defined app schema domains」。所以現在叫 Siri 去操作 dot、Grok Bot 或 Muse，仍然只能靠各家既有的捷徑動作。[Beebom](https://gadgets.beebom.com/news/ios-27-3-developer-beta-siri-ai-third-party-app-support)（2026-11-04）報導 App Store 送審預計春季開放，單一媒體來源、未見 Apple 官方時程，**引用前回查**。
- 媒體報導正式版在 2026-12-14 推出（MacRumors、9to5Mac，由 subagent 讀取）。
- **Siri 與 ChatGPT 的合作仍在，形式是「延伸功能」**（2026-12-21 續查，[台灣版 iPhone 使用手冊](https://support.apple.com/zh-tw/guide/iphone/iph00fd3c8c2/ios) iOS 27 版直讀）：在「設定 → Siri → 延伸功能」開啟 ChatGPT，可選擇是否登入 ChatGPT 帳號。使用 Siri AI 時不能設成自動轉送，手冊寫「你必須先詢問 ChatGPT，才能將提示、照片或檔案傳送給 ChatGPT」，舊版 Siri 那種「答不出來就建議改問 ChatGPT」的提示在 Siri AI 下也不適用。這個延伸功能是把單次問題交給 ChatGPT 回答，手冊沒有提到 dot，不等於用 Siri 叫你的 dot。手冊該頁只列 ChatGPT 一個延伸功能；媒體在 2026 年 3 到 6 月報導 Apple 計畫讓 Gemini、Claude 也成為延伸功能、以及 Siri AI 底層採用 Gemini 系模型，這兩點在讀過的 Apple 官方頁都沒有出現，**未確認，引用前回查**。底層模型這一點**已被取代（2026-12-24）**：[Apple 與 Google 的聯合聲明](https://blog.google/company-news/inside-google/company-announcements/joint-statement-google-apple/)（2026-01-12）寫明下一代 Apple Foundation Models 以 Gemini 模型為基礎，並用於當年推出的更個人化 Siri；聲明是事前計畫，沒有點名 iOS 27.3。Gemini、Claude 成為延伸功能仍未確認。

## 關聯

- [[ChatGPT-Dots]]：dot 的整體介紹；本頁補的是它在手機、手錶上的語音入口。
- [[Grok-Bot-與-OpenBot-搭配既有-coding-agent]]：Grok Bot 的方案資格與接 coding agent 的介面；本頁只談人怎麼用語音叫它。
- [[ChatGPT-dot-與-Grok-Bot-的互通管道]]：兩家 agent 之間怎麼傳話，是本頁的反面（agent 對 agent，而不是人對 agent）。
- [[訊息平台到-coding-agent-的獨立-gateway]]：若目的是從手機語音叫本機的 coding agent，該頁的橋接工具才對題，本頁三者都不直接做這件事。
