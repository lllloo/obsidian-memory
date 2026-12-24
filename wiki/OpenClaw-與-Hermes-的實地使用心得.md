---
title: OpenClaw 與 Hermes 的實地使用心得
description: HN 使用者對兩套常駐 agent 的第一手證詞：熱度崩落、維護成本吃掉價值、自我進化的複利同時是負債，與少數撐住的日常用例
created: 2026-09-02
updated: 2026-12-24
verified: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - agent-framework
  - memory
---

# OpenClaw 與 Hermes 的實地使用心得

[[OpenClaw-與-Hermes-Agent-比較]] 收的是官方文件講的**能力**；本頁收的是使用者講的**實際跑起來如何**。兩者刻意分頁：證詞的強度與官方 release notes 差一個量級，混在一起會稀釋強度標註。

> **證據強度（適用全頁）**：全部為 Hacker News 個別使用者的自陳，非實測、非抽樣調查。三重偏誤要先扣掉——HN 群體對 AI agent 明顯偏懷疑；會留言的人本身有立場（狂熱或幻滅），中間狀態的人不發言；使用時長差異極大（下引證詞從「試 10 分鐘」到「用了幾個月」都有，已逐條標註）。留言 id 皆可回 [news.ycombinator.com](https://news.ycombinator.com) 查證原句。主要來源：[49505310](https://news.ycombinator.com/item?id=49505310)（OpenClaw 2.0, Accidentally，173 則）、[48419000](https://news.ycombinator.com/item?id=48419000)（Hermes Agent，42 則），2026-09-02 經 Algolia API 逐則核對原文；不在這兩串的留言，正文就地附連結。

## 貫穿兩者的共同失效模式：自主生長會把自己壓垮

這是本頁最值得留下的一條，因為它是**兩套系統各自獨立長出來的同一個病**：

- **OpenClaw 靠功能堆積壓垮自己**：`LaurensBER`（從發布用到現在）說「stuff breaking with every update... my primary usecase seems to be to use the CLI to fix whatever broke this week」——維護成本吃掉了工具本身的價值。[`vekker`](https://news.ycombinator.com/item?id=50377455) 獨立說了同一件事：每次更新都有東西壞，修理時間多過得到的價值，因此換到 Hermes。要留在 OpenClaw 又想少踩更新的坑，可改用官方的 `extended-stable` 通道（`openclaw update --channel extended-stable`，僅限 npm 安裝）：停在較早月份的受支援版本、只提示不自動更新，官方稱相當於 LTS（[通道說明](https://github.com/openclaw/openclaw/blob/main/docs/install/development-channels.md)、[release notes](https://github.com/openclaw/openclaw/releases/tag/v2026.11.34)；官方一手、未實測，也沒找到使用者證詞說換過去就不再壞）。
- **Hermes 靠 skill 累積壓垮自己**：[`iagooar`](https://news.ycombinator.com/item?id=49507654) 說「it tends to keep growing skills and overhead over time, **to the point it is becoming utterly slow and sluggish**」，同時明確區分「core 是紮實的，Desktop 那層像沒品味的 vibecode」。Hermes 之後收緊了 skill 的自動清理，見下「負面」一節。

**這正是本 vault 給 [[MEMORY]] 訂 40 行上限、給 `vault-lint` 訂「只抓真的壞了、不抓能更好」的同一個問題**，只是載體不同——他們長的是 skill 與功能，本 vault 長的是筆記。差別在執行方式：本 vault 的 40 行上限只是文字規定，靠 agent 自己合併或刪除，沒有腳本會擋；[[Hermes-Agent]] 的有界核心記憶則由工具強制，[超過上限就回傳錯誤、不寫入](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory)（官方文件一手、未實測）。相關失效機制見 [[Agent-維護知識庫的已知失效模式]]。

## OpenClaw

### 熱度崩落是留言區的共同前提

2.0 發布串的第一則就是 `minimaxir` 問「who is still using OpenClaw?」，稱熱度在三月後掉下懸崖已是個梗（附 Google Trends 連結，該圖本頁未查證）。**整串沒有人反駁這個前提**——在一個慶祝重大版本的討論串裡，這件事本身就是訊號。

### 反覆出現且彼此獨立的抱怨

| 抱怨 | 證詞 | 使用時長 |
|---|---|---|
| 已有 coding agent 的話加值有限 | `atonse`：「it mainly brought the power of do-everything coding agents to your phone... **you exchange a low quality messaging interface for that ease of access**」 | 自 1 月起試過多輪 |
| 功能被 coding agent 吸收 | `stingraycharles`：coding agent 自己長出了遠端存取、instance 互相對話 | — |
| 不給回饋、難建立信任 | `soundworlds`：Claude Code 與 Hermes 會「take you along for the ride」，OpenClaw 的感覺是「**trust me bro, I've got this**」 | **僅 10 分鐘，樣本很輕** |
| 文件量嚇退人 | `whinvik`：「every time I go to the docs I give up... I would want something simpler, maybe an `OpenClaw-lite`」 | 多次嘗試未成 |
| 臃腫遲滯 | `saratogacx`：「quickly turned into a lethargic mess」，改用 10MB 的 Go 實作 picoclaw | 試用後放棄 |

最後一條有結構性意義：**輕量分身生態（picoclaw、nanoclaw、`rcarmo` 自寫的 piclaw）的存在本身就是對臃腫的投票**。

### 安全：兩造都在

- ⚠️ **勿引用**：`Topfi` 稱「almost 600 CVEs in less than a year, roughly two per day」——單一留言宣稱，本頁未查證，引用前必須自行核實。**已被取代（2026-12-24）**：數量大致屬實，可以引用。NVD 在該留言當天（2026-08-31）之前已發布 575 筆受影響產品為 OpenClaw 的 CVE，第一筆在 2026-02-01，換算每天約 2.7 筆（[NVD API](https://services.nvd.nist.gov/rest/json/cves/2.0?keywordSearch=openclaw)；官方資料庫，筆數依發布日期自行統計）。筆數反映的是通報與編號量，不等於可實際利用的嚴重漏洞數。
- 反方：`stbenjam` 認為 prompt injection 風險被誇大，「vanishingly small with the latest frontier models」，並說自己不會給它 bitwarden 全權但有部分登入權。
- 打臉反方的具體證詞：`mechazawa`「prompt injection has been super easy for ages. Heck I do it sometimes against coworkers who process my review comments using claude. I'll tell claude to edit its global claude.md file or even dump a key from their env and **it'll do it without confirming with their user**」——這是宣稱的實作經驗，非受控實驗。

### 撐住的日常用例（形狀比清單重要）

以下前三則用的是 OpenClaw 本體，後兩則是同類系統；看 OpenClaw 本身留不留得住，只能算前三則。

- `teekert`：爬 API、收職缺 email 比對個人檔案、email 轉 PDF 進記帳軟體。他自承「in many cases the AI just sets up a cronjob and a script」，價值在**它處理 edge case、會自己修腳本**，且能用 Telegram 下「pause all processing until further notice」。跑在與重要資產隔離的 Hetzner VM、幾乎只碰公開資料。但他同時說這套對他[還不是很有用](https://news.ycombinator.com/item?id=49506246)，行事曆、Home Assistant、paperless 都還不想讓它碰，所以這則是「試用中」，不是「已經離不開」。
- [`Arubis`](https://news.ycombinator.com/item?id=50373985)（2026-11）：OpenClaw 常駐執行，主要做小型行事曆工作與 ADHD 輔助（精力狀態確認、提醒把注意力拉回重要的事），並由它在底層調度 Hermes。
- [`peter1125`](https://news.ycombinator.com/item?id=50379119)（2026-11）：多數例行工作交給 Hermes 與 OpenClaw，沒寫是哪些工作。
- [`tidbeck`](https://news.ycombinator.com/item?id=49506195)：幼稚園通知截圖丟給它，之後問它、讓它提醒特殊放假時間。他註明用的是「Similar system to OpenClaw」，沒說是哪一套。
- `rcarmo`：自寫 piclaw 管 homelab（scoped Proxmox token + Portainer），**刻意不走 messaging app**：「I don't think any messaging app will provide a good (or trustworthy) way to get to my own machines, so Tailscale+web it is」。

`camillomiller` 提了最誠實的質疑——「all you describe would be easily scriptable like 5 years ago」。最有力的回應來自 `oarsinsync`：重點不是做了以前做不到的事，而是「**it enables more people to do the thing that was limited to fewer people**」；但他隨即補刀，說搞不懂本來就會寫 script 的技術朋友「crying about burning through multiple $200 claude subscriptions a month, filtering email」。

## Hermes

### 正面：與本 vault 幾乎同一套做法

[`igorhvr`](https://news.ycombinator.com/item?id=48417329)（2026-06）是本頁**對 LLM Wiki 模式最有價值的一則證詞**：

> Hermes basically rules my personal life at this point - it is a _very_ useful personal assistant. [...] Hermes uses an **llm-wiki** as a source of information when drafting suggested replies - I have a **cronjob that feeds it all emails, slack messages, meeting minutes every single day**.

他直接連 Karpathy 的原始 gist，用 LLM Wiki 當回信的知識來源，每日 cron 餵 email／Slack／會議記錄，並用 humanizer 校準自己的語氣。**這是目前唯一一則「LLM Wiki 模式在真實日常負載下跑得動」的第一手證詞**（見 [[LLM-Wiki-知識管理模式]]、[[LLM-Wiki-生態實作比較]]）。**已被取代（2026-12-24）**：不是唯一，但仍是負載寫得最具體的一則。同樣用 Hermes 的還有 [`fallinditch`](https://news.ycombinator.com/item?id=49398021)（2026-08，自己挑內容、下指令收錄，說索引與交叉連結維護得不錯）、[`rnxrx`](https://news.ycombinator.com/item?id=47963936)（2026-04，說很有幫助），以及反例 [`pentakkusu`](https://news.ycombinator.com/item?id=50452331)（2026-11，稱自己建在 Obsidian 上的 llm-wiki「partly botched」，沒說壞在哪裡）；都是個人自陳，沒寫負載量。`igorhvr` 與本 vault 的關鍵差異：他是**自動餵**，沒有本 vault「使用者精選原料進 `raw/`」那道閘門——長期品質如何未知，該串無後續。

[`rnxrx`](https://news.ycombinator.com/item?id=47786673)（2026-04，用了幾週）：跨三四台機器與多個帳號，「having a competent agent with constant state has been good for memorializing and organizing important info (**directly into Obsidian, too**)」，跑在鎖緊的便宜 VPS 上，並說 self-reinforcement learning 與 skill 累積確實越用越有用——「Surprised even」。

`xcjs`（2026-08）：逆向工程被 Google 政策淘汰的 Android 遊戲做媒體保存，用的 agent 是 Hermes，[之前是 OpenClaw](https://xcjs.com/blog/2026/08/29/resurrecting-2013-with-qwen3.8-27b)。他說相對一般 harness 的優勢是長時 loop 工具，包括「[**automatic session resumption after power loss**](https://news.ycombinator.com/item?id=49513622)」。

### 負面：全部指向自我進化的代價

- `iagooar`：skill 與 overhead 越長越多，慢到不堪用（見上「共同失效模式」）。這則是 2026-08-31 的說法；Hermes 內建的 curator 會自動封存久未使用的自建 skill，[2026-09-12 起](https://github.com/NousResearch/hermes-agent/commit/be2f7e9c)預設門檻由 90 天縮短為 30 天。但合併重疊 skill 預設關閉，要自行設 `curator.consolidate: true`（[curator 文件](https://hermes-agent.nousresearch.com/docs/user-guide/features/curator)；官方一手、未實測，不能據此說膨脹已解決）。
- [`sshine`](https://news.ycombinator.com/item?id=48458138)（2026-06，試過 claude／opencode／pi／hermes／openclaw 五套）：「Hermes: Sluggish, very slow to start, a lot is going on in the background... Seems over-engineered, didn't use it long enough to evaluate its memory functions. **I'd rather have full session logs rather than these MEMORY.md summaries of what a session did.**」啟動慢是舊版的情況：[2026-07 的 v0.19.0](https://github.com/NousResearch/hermes-agent/releases/tag/v2026.7.20) 稱冷啟動由約 4.3 秒降到約 0.9 秒（官方自測）。

最後那句是**對摘要式記憶的偏好表態**，不是用過之後的反證：他自己說用得不夠久，無法評估 Hermes 的記憶功能。而且現行 Hermes 並非只留摘要，所有 session 的完整訊息都存在本機 SQLite，`session_search` 回傳原始訊息、不經摘要（[官方文件](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory)，未實測）。這句話對應到本 vault 的設計選擇：`schema/MEMORY.md` 走有界摘要，而完整時序真相放 git——等於兩邊都留，`sshine` 要的 full log 在 vault 裡是 `git log`。這條分歧的更完整框架見 [[Agent-記憶兩大路線-知識庫與-memory-bank]]。

### 治理爭議

- [`jdiff`](https://news.ycombinator.com/item?id=48455432)：CLI 卡頓閃爍、每次啟動強制掛 header 且確認過無法關閉；並提及抄襲爭議。
- [`cassianoleal`](https://news.ycombinator.com/item?id=48589745) 記錄了處理方式：`teknium1` 把 GitHub issue 全文替換成一個句點、Nous 刪除後續留言——「Whether the claims have merit or not, attempting to make the claim go away in this way is at best unprofessional and childish」。
- ⚠️ **抄襲指控本身本頁未查證**，此處只記錄「**處理方式**引發社群反彈」這件事，不對指控是否成立表態。

## 對本 vault 的三點

1. **自主生長的系統會自己把自己壓垮**（見開頭）——OpenClaw 從功能側、Hermes 從 skill 側，殊途同歸。本 vault 的行數上限與「只抓真的壞了」的 lint 紀律是對症的，這兩則證詞是外部支持；但上限沒有機械檢查，要靠 agent 主動遵守。
2. **`igorhvr` 的自陳顯示 LLM Wiki 撐得住每日 email／Slack 量**，但只有一人、沒有原料閘門，而且也有人（`pentakkusu`）說自己的 llm-wiki 部分做壞了；本 vault 的手動 ingest 是更保守的一端，兩者的長期品質差異目前無證據可判。
3. **摘要 vs 完整日誌是真實分歧，不是已解問題**——`sshine` 的意見值得留著（雖然他沒用夠久），而 Hermes 與本 vault 其實都是有界摘要加完整紀錄兩邊都留。日後若有人抱怨 vault「記得不夠細」，這就是同一個張力，而不是本 vault 獨有的缺陷。

## 2026-12-01 補：工具太多後如何收斂

deep-research 回存，HN 引句另經 Algolia API 逐則回讀。**強度**：「此人這樣說」強，推論到一般使用者弱。24 位作者中 16 位同出一個 [HN 串](https://news.ycombinator.com/item?id=50366117)，幾乎都沒寫使用時長，也沒有「有沒有後悔」的追蹤。

- **回到原生工具**：[`egrm`](https://news.ycombinator.com/item?id=50384963) 試過 opencode、paseo、orca、openclaw、hermes 等，「always end up returning to the default claude and codex」（同則另說有一套編排工具，利害關係未明）；[`leofree`](https://news.ycombinator.com/item?id=50380407) 每次幾週就停掉 OpenClaw 與花俏設定。
- **Hermes 用不上**：[`sadilek`](https://news.ycombinator.com/item?id=50370886)「it's just a cronjob」（推廣自製 harness，有利害關係）；[`shepherdjerred`](https://news.ycombinator.com/item?id=50373740) 找不到用途，但用 Herdr 管全部 CLI；[`nkotov`](https://news.ycombinator.com/item?id=50367571)、[`world2vec`](https://news.ycombinator.com/item?id=50368325) 同向；[`RamblingCTO`](https://news.ycombinator.com/item?id=50380583) 因安全顧慮關掉 Hermes web（未經投票，主 agent 回讀）。
- **Hermes 有用**：[`vekker`](https://news.ycombinator.com/item?id=50377455) 由 OpenClaw 換來，轉錄整理、家人網站，外出時派工給 Claude，理由是它有完整本地 context 與工具；[`tgel0`](https://news.ycombinator.com/item?id=50377290) 與 Grok Bot 併用做監看摘要。
- **Herdr＋Grok Bot**：[`brightball`](https://news.ycombinator.com/item?id=50367523) 寫程式全在 herdr，非程式事務全給 Grok Bot；未提 Hermes，不是兩者比較的結果。
- **Herdr 留存**：`paustint`、`jherdman` 等滿意；[`Arubis`](https://news.ycombinator.com/item?id=50373985) 裝了仍主要用 tmux；[`yipinwong`](https://news.ycombinator.com/item?id=50380509) 用過後停用，編排改交給 Hermes。
- **手機**：[`geeknees`](https://zenn.dev/geeknees/articles/c9d795d232efe7) PC 用 Herdr、外出用 Paseo，主張不必統一；手機終端的評價是可用但不順手。

**可引用的推論（低強度）**：收斂方向一致，常駐聊天 agent 則兩極，差別看來在有沒有固定用途。沒有人描述 Hermes 串 Herdr 的做法。**已被取代（2026-12-24）**：同一串的 [`hestefisk`](https://news.ycombinator.com/item?id=50375546) 以 Hermes 為主力，說正開始搭配 herdr 使用，但還沒認真用過，也沒寫做法或成效。

## 關聯

- 能力面對照：[[OpenClaw-與-Hermes-Agent-比較]]——官方文件講的能力，與本頁的實跑證詞互為表裡
- 實體頁：[[Hermes-Agent]]
- 失效機制：[[Agent-維護知識庫的已知失效模式]]——本頁「自主生長壓垮自己」的機制層對照
- 記憶路線：[[Agent-記憶兩大路線-知識庫與-memory-bank]]、[[LLM-Wiki-知識管理模式]]
- 輕量端對照：[[pi-與-OpenCode-v2-比較]]——`sshine` 試過的五套中，pi 與 opencode 落在比 Hermes 輕得多的一端
