---
title: ChatGPT Dots
description: OpenAI 在 ChatGPT 推出的常駐 agent：記憶共享與隱私缺口、容易誤解的權限邊界、少數實測與使用者負評，以及查證翻案紀錄
created: 2026-10-15
updated: 2026-12-24
verified: 2026-12-24
source: https://openai.com/index/introducing-dots/
published: 2026-09-29
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - memory
---

**一句話**：dot 是 ChatGPT 內的**常駐（always-on）agent**，2026-09-29 於 OpenAI DevDay 發表。每個 dot 有自己的雲端電腦與瀏覽器，連接你授權的 app 承接持續性工作，在對話之間（裝置關機時也行）繼續推進，有結果或需要你決策時主動回報。

本頁由 deep-research 多來源對抗查證彙整（2026-10-15）。當時 openai.com 與 help.openai.com 會擋直連，官方頁面是透過代理讀取的；到 2026-12-24，兩站的 dots 相關頁面已可直接讀到全文。**官方文件在推出後兩週內就改過好幾處**，方案、地區、額度、平台與新功能都還在變，這些一律回查[官方 Dots 頁](https://learn.chatgpt.com/docs/dots)與 [release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)，本頁不記。

## 容易誤解的地方

**證據強度：高**（官方文件一手），另有標註的除外。

- **驅動模型不是單一模型**：dot 會[依工作內容用不同模型](https://openai.com/index/introducing-dots/)；Plus 的 dot 初期[主要由 GPT-6.2 Sol 驅動](https://deploymentsafety.openai.com/expanding-dots-to-chatgpt-plus)，所以 Pro 帳號的評測不能直接套到 Plus。Enterprise 的[模型管控不適用於主 dot](https://learn.chatgpt.com/docs/enterprise/dots-admin-guide)，只管得到它委派到 ChatGPT 或 Codex 的任務。
- **plugin 權限由 dots、ChatGPT、ChatGPT Work、Codex 共用**，dot 只能在你既有的授權範圍內使用已設定的連線。
- **主動研究（proactive research）**：你沒在用它時，它會用已連接的 app 在背景找可以幫忙的事，並存成私人筆記。這時的工具限定唯讀，不能發訊息、不能改 app 內容、不能操控瀏覽器或電腦。**唯讀只限這個背景模式**，dot 正式執行任務時不受此限。
- **Teams 管道的官方記載不一致**：推出公告寫可接 Slack 與 Teams，2026-11-19 讀到的官方開發者 Dots 頁只列 Slack、未列 Teams，見 [[Kundel-Guo-Codex-的新工作方式]]，要用前以當下產品設定為準。
- **手機上沒有喚醒詞**：dot、Grok Bot、Muse 都沒有，因為 iOS 與 Android 只讓內建助理在背景聽（[Cursor 論壇的官方支援工程師說法](https://forum.cursor.com/t/hey-grok-equivalent-for-hey-google-or-hey-siri-is-this-even-possible/173550)，非 Apple 或 Google 文件）；Muse 只有在 Meta 眼鏡上能喊名字叫醒。
- **付款核准不一定每筆當場確認**：dot 用你存在商家網站上的卡付款時，[核准可以事先給](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)，只要該核准明確涵蓋這筆購買。這和 [ChatGPT Wallet](https://help.openai.com/en/articles/20001654-making-purchases-with-chatgpt-wallet) 每筆都要生物辨識核准的規則不同。

「24/7 朝目標工作」「隨回饋持續學習」是行銷文案，沒有獨立驗證。

## 記憶與隱私：最需要注意的一節

**證據強度：高。** 來源是官方 Privacy／Safety FAQ 原文，MemoryLake 部落格也逐字引用同一段。

- dot 與 ChatGPT Memory **雙向共享**：dot 會收到 ChatGPT 的記憶與近期對話脈絡，你和 dot 的對話也會回寫到 ChatGPT Memory。dot 也會從已連接的 app 自己建立記憶。
- 關掉 ChatGPT Memory **只會停止之後的共享**，dot 已經收到的資訊不會刪除。
- **推出期**：無法逐條檢視、刪除或修改 dot 的個別記憶，要清除只能整個 dot 重置。重置後，dot 產生的檔案與對話仍會保留。這不只是推出期的限制：[官方 FAQ](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)到 2026-12-24 仍寫明使用者不能檢視、刪除或直接修改個別記憶。Enterprise 的管理端則可以透過 Compliance API [取得個人 dot 的記憶摘要](https://learn.chatgpt.com/docs/enterprise/dots-security)，在公司帳號使用時要知道這一點（官方文件一手）。
- **刪掉 dot 不等於清乾淨**：[Help Center](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot) 寫明 Delete 的後果。dot 自己的記憶會開始刪除，主對話封存、不能再接續；它建立的檔案、Codex thread 與 ChatGPT 對話都會保留，已寫進 ChatGPT Memory 的內容要另外到 ChatGPT 的記憶設定處理，獨立的排程任務要自己逐一停掉（官方文件一手，與隱私 FAQ 一致）。
- **簡訊管道不是端對端加密**：簡訊由第三方 Linq 收發，[即使用 iMessage 或 RCS 也一樣](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)，敏感內容不宜走這條；Linq 送達後不留內容，但可能保留送達時間等紀錄。
- **會議記錄功能不會通知與會者**（限 Business 與 Enterprise workspace 的 macOS 桌面 app；Business 預設開啟，Enterprise 預覽期預設關閉）：dot 不會出現在與會者名單，每次都要自己先取得全員同意；離開通話不一定會停止錄音，要手動按 Stop。音訊預設處理後刪除，**逐字稿預設無限期保留**，只有管理員能改保留期（[Meetings 頁](https://learn.chatgpt.com/docs/dots/meetings)、[管理員指南](https://learn.chatgpt.com/docs/enterprise/dots-admin-guide)，未實測）。

這和 [[Mem0]] 記錄的「LLM 寫入時自行抽取事實，錯誤會自我放大」屬於同一類設計風險。dot 的情況更麻煩：個別記憶無法逐條清理（到 2026-12-24 仍是），記憶還會回寫到主 ChatGPT。

## 評價：證據不足

查證後沒有留下任何關於實測品質、錯誤率或使用者口碑的主張。**已被取代（2026-12-10）**：已找到兩篇第一手使用心得，見下方「使用者負評」。**已被取代（2026-12-24）**：另有正面實測與廠商安全測試數據，見下方「實測評分與廠商自測」；仍缺長期、多人、獨立的評測。媒體報導多半只是轉述官方規格，DataCamp 明說推出時沒有獨立第三方評測。官方自己也警告 dot 會犯錯，包括在遵循你設定的規則時，重要工作要自行審閱。來源清單裡有 DevDay 現場出包、實務者存疑之類的報導，但相關主張都沒有通過查證，本頁不引用。

### 使用者負評（2026-12-10 補）

2026-12-10 Query 補：做了一般網路搜尋並回讀原頁。下面兩篇是**實際用過的單一使用者心得，不是系統性評測**。兩篇的結論都是「方向對，但現在不可靠」，並不是說它完全不能用。

- [Mete Polat〈ChatGPT Dot Review: Your Chief of Staff is Still an Intern〉](https://metedata.substack.com/p/chatgpt-dot-review-your-chief-of)（2026-10-15，作者推出後每天試用）：結論是「Not quite」，說 dot 是「basically a light wrapper on top of Codex」，目前「you're babysitting」。他列的問題有：語音通話粗糙；工作入口太多（chat、Codex thread、dot 三選一）；Codex 瀏覽器開著的頁面 dot 看不到；在 chat 給過的審批不會帶到其他 thread；本機只能配對一台；任務被派進錯的 thread，定期任務無聲停掉；看不出 dot 有沒有在做事。不過他也認為這「is just the right next shape for agentic AI」。
- [OpenAI Developer Community 使用者回饋](https://community.openai.com/t/feedback-on-dots-core-reliability-workflow-design-computer-control-and-user-experience/1415064)（2026-11-11，自述用了數週）：核心抱怨是 dot「frequently fails to retrieve or incorporate information from previous conversations」，連為了彌補記憶而寫的筆記也常忘了讀。其他問題：看不出工作狀態；安全限制會中斷瀏覽器 session；部分網站在雲端電腦上回 404；UI 像「Codex with a simple animated avatar attached」。

兩篇列的問題有三項官方已改版處理：[看不出在做什麼](https://learn.chatgpt.com/docs/dots/controls)、[不能自訂工作方式](https://learn.chatgpt.com/docs/dots/controls)、[本機只能配對一台](https://learn.chatgpt.com/docs/dots/computers-and-apps)（官方文件一手；改善幅度沒有獨立實測）。

可靠性的抱怨沒有消失：上述討論串 2026-12-21 仍有[另一位使用者](https://community.openai.com/t/feedback-on-dots-core-reliability-workflow-design-computer-control-and-user-experience/1415064)說，dot 回報交接完成後還是得自己去目的地查證（單一使用者說法）。

**勿引用**：搜尋摘要歸給 dot 評測的「20 到 30 分鐘才做完頭像」「call button didn't work」「isn't worth switching to yet」「Claude, Grok Bot and Hermes already do the job better」，回讀上面兩篇與 Emergent 彙整頁時都找不到原句。Emergent 的〈ChatGPT Dots Review 2026〉轉述了 Reddit 上的「incredibly slow and lazy」「repeatedly loses permissions」，但那是 SEO 彙整頁、作者沒有實測，只能算二手來源。

### 實測評分與廠商自測

- [AI Agents Library 的實測](https://www.aiagentslibrary.com/blog/openai-dots-review/)（2026-09-30～10-01，Pro 帳號）：作者用自己的業務跑 10 項任務，平均 8.8/10，在她測過的 agent 中低於 Claude Cowork 9.3 與 ChatGPT Work 9.15，略高於 Gemini Spark 8.7；各產品跑的任務不同，作者說只能看方向、不是同場比較。較穩的是平台比較、網頁建置、內容規劃與定期任務（各 9.8）；要盯的是會後跟進（7）、收件匣分流與試算表（各 7.5，試算表匯入 Google Sheets 後部分公式失效）。強度低到中：單一作者自評分、只測兩天，定期任務只跑過一次，作者自承測不出持久性與記憶。
- [MacStories 首週試用](https://www.macstories.net/stories/openais-dots-a-first-look/)（2026-10-02）：結論是「good but with caveats」，希望 dot 能自行跨多台 Mac 工作，並能分出多個專職 dot。單一作者、只用了幾天。
- [OpenAI 的 dots system card](https://deploymentsafety.openai.com/expanding-dots-to-chatgpt-plus)：在刻意設計成對抗式的職場任務中，GPT-6.2 Sol 驅動的 dot 有 0.41% 的執行出現高嚴重度不當行為。這是廠商自測，量的是越權行為，不是任務完成率。

## 查證翻案紀錄（2026-10-15）

- **「可語音通話、可接 Slack 與 Teams、簡訊即將推出」**：自動查證以 1 比 2 的票數否決，但回讀[官方公告](https://openai.com/index/introducing-dots/)原文後確認逐字存在（「message or call dots in ChatGPT on desktop, web, and mobile」「message your dot in Slack and Teams, with texting coming soon」），**已翻案、可引用**。
- **「只能在桌面建立、行動裝置不行」**：同樣以 1 比 2 被否決。這句是推出當天的官方說法，現行 [Help Center](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot) 已改成行動 app 也能建立，兩份都是官方文件，差別在修訂時間。`chatgpt.com/dots` 這個入口確實出現在 Help Center 的疑難排解段落。

## 開放問題

- 實測的任務完成品質、錯誤率，以及主動研究實際上有多好用？（2026-12-24：完成品質有單一作者的兩天實測可參考，見「實測評分與廠商自測」；長期表現與主動研究仍無資料。）

## 關聯

- [[LLM-方案定價與-coding-agent-比較]] — dot 推出時只有 Pro 與 Business Premium 才有，後來擴大，[官方](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/)稱 Plus、Pro、Business 全球可用，選方案時不必為了 dot 升級到 Pro；但[官方 Dots 頁](https://learn.chatgpt.com/docs/dots)仍寫 Plus 漸進推出，合格帳號可能還沒看到（2026-12-24）。dot 在 Codex 啟動的任務會吃同一份 Codex 額度。
- [[長跑-Agent-的目標定義與計畫工具]] — dot 的「給目標＋設定自主規則＋持續推進」是該頁目標檔機制的產品化形態。但官方沒有公開停止條件或驗收判準怎麼定，該頁對 reward hacking 與走偏的警告同樣適用。
- [[ChatGPT-dot-與-Grok-Bot-的互通管道]] — 延伸：dot 沒有公開 API 或 webhook 入口，要跟 Grok Bot 這類外部 agent 傳話只能借 Slack、email 或共用 app。**已被取代（2026-12-24）**：直接呼叫 dot 的公開 API 仍查無，但有事件入口。官方 [MCP Events](https://developers.openai.com/plugins/build/mcp-events) 支援 dots：自建一個支援事件的 MCP server 並做成 plugin，請 dot 訂閱後，server 就能用 webhook 送事件給它，dot 依你事先給的指示處理。要自己維護 server 與訂閱狀態，ChatGPT 依的又是 MCP Events 的早期草案（[Events 擴充規格](https://modelcontextprotocol.io/extensions/events/overview)本身已定案、仍標 Beta），日後可能要跟著改；另外受 workspace 的 plugin 管控（官方文件一手，未實測，也沒查到有人用來串 Grok Bot）。
- [[Mem0]] — 同屬「agent 自行累積記憶」的設計；dot 至今（2026-12-24）仍無法逐條刪除記憶，與該頁的記憶污染問題屬於同類風險。
