---
title: defuddle 擷取漏節的成因與自檢
description: defuddle 把標題 slug 當雜訊刪掉整節的成因與實測，以及落地 raw 前用標題比對自檢、放寬過濾重抓的做法
created: 2026-12-24
updated: 2026-12-24
verified: 2026-12-24
source: https://github.com/kepano/defuddle
parent: "[[wiki/01.index]]"
tags:
  - wiki
  - obsidian
  - automation
---

# defuddle 擷取漏節的成因與自檢

本 vault 貼 URL ingest 時用 [defuddle](https://github.com/kepano/defuddle) 把網頁轉成 markdown 落地 `raw/fetched/`。raw 是 write-once，漏抓的內容落地後不能回頭補，所以要在落地前抓出來。

**重點**：

- **成因**：章節標題的 slug id 剛好包含 defuddle 的雜訊字串（例如 `-search`），整節就被當成網頁元件刪掉。輸出的 markdown 仍通順完整，看不出缺漏。
- **自檢**：把原始 HTML 的標題與長段落逐一比對輸出，不要看字數。腳本是 `.agents/skills/vault-lint/scripts/fetch_check.mjs`。
- **補救**：關掉三個移除步驟重抓，實測補回漏節且沒有帶進雜訊（只測過 ai.engineer 一個站）。

背景：2026-12 發現 AI Engineer 官方閱讀頁有多場整節沒抓到，2026-12-24 在本機重現並找到成因。

## 成因：章節 id 被當成雜訊元件

defuddle 抽出主文後會跑幾個移除步驟。其中「部分比對選擇器」拿一份兩百多個字串的清單（廣告、留言、分享、搜尋等元件的常見命名），去比對每個元素的 `class`、`id` 與幾個 `data-*` 屬性；屬性值只要包含清單裡的字串，整個元素就被刪掉。

許多網站把標題轉成 slug 當章節 id。標題裡剛好有清單上的字，整節就被刪。實測兩例：

- Jarmak 場次的第 05 節 id 是 `measure-the-search-you-want`，包含清單裡的 `-search`。debug 紀錄顯示該節被 `removeBySelector` 以 `partial match: -search` 移除。
- 同一頁的 Resources 與 Related talks 是另一個步驟刪的：低分區塊移除（`scoreAndRemove`，分數 −7 與 −8）。連結清單在這個評分裡容易被判成導覽。

上游已有同類回報且尚未修正：[issue 468](https://github.com/kepano/defuddle/issues/468) 回報一個 Quarto 頁面 61 題 FAQ 少了 16 題，原因同樣是 slug id 含清單字串（例如 `error-`）；類似的還有 [issue 608](https://github.com/kepano/defuddle/issues/608)、[issue 607](https://github.com/kepano/defuddle/issues/607)。

**強度**：本機實測，兩場各重現一次（Jarmak、Gupta 與 Chopra），本機安裝版與 2026-12-24 當時的最新發行版結果相同；成因由 debug 的移除紀錄與套件內的字串清單直接對上。只測了 ai.engineer 一個站，其他站的漏節不一定是同一個步驟造成。修正狀況請看上游 issue。

## 落地前自檢：比對標題與長段落

漏節從輸出看不出來，因為 markdown 本身通順完整。字數比例也沒用：實測頁面的輸出字元數比 HTML 可見文字還多（約 1.15 倍，逐字稿連結撐大），整節不見仍看不出異常。

有效的是直接比對原始 HTML 與輸出：

1. 取 HTML 裡所有 `h1` 到 `h4` 的文字（先去掉 `script`、`style`、`svg`）。
2. 去掉空白與標點後，逐一檢查是否出現在 markdown 裡。
3. 對長度超過約 120 字元的 `<p>` 取開頭一段做同樣比對。

Jarmak 那頁的結果是 19 個標題缺 7 個、50 個長段落缺 5 個。缺的標題裡有 4 個是頁面元件（頁首標題、留言區等），其餘 3 個（漏掉的那一節、Resources、From the talk）正是實際漏抓的內容。所以這個比對會有誤報，需要人或 agent 看一眼清單判斷，但不會漏報整節。

**限制**：只對伺服器端就送出完整 HTML 的頁面有效。內容靠 JavaScript 才載入的頁面，原始 HTML 本身就沒有那些標題，這個比對查不出來。

## 補救：放寬過濾重抓

CLI 沒有開關可關掉個別移除步驟，要用 Node API 的選項（見官方 README 的 Options 與 Pipeline toggles）：

- `removePartialSelectors: false`：補回被 slug 誤刪的章節。Jarmak 那頁只多出漏掉的那一節共 11 行，沒有帶進其他雜訊。
- 再加 `removeLowScoring: false`：補回 Resources 與 From the talk，同樣沒有多出導覽或頁尾。
- 再加 `removeContentPatterns: false`：補回 Further reading 與 Related talks。這個選項在套件的型別定義裡（說明是依內容樣式移除閱讀時間、樣板文字、文章卡片），README 的選項表沒有列。
- `debug: true` 會回傳 `debug.removals`，每筆有步驟、原因與被刪文字的開頭，可以直接查出哪一節被哪個規則刪掉。

Gupta 與 Chopra 那場用同樣的選項補回兩節，那一頁被刪的原因是 id 含 `enhancement-` 與 `feedback`。**強度**：兩頁實測；「不帶進雜訊」只在這個站成立，換一個廣告或側欄多的站要重新看差異。

官方另有 `contentSelector` 可以直接指定主文元素，但實測指定 `main article` 沒有幫助，因為問題出在主文選定之後的移除步驟。

## 對本 vault 的做法

- 落地 `raw/fetched/` 前先跑 `fetch_check.mjs`（`AGENTS.md` 的 Ingest 一節有要求），它做標題與長段落比對，加 `--relaxed` 可寫出放寬過濾的版本。腳本只回報，要不要用放寬版本仍由 agent 看報告決定；原因不明時用 debug 查。這比事後另開補充 raw 檔乾淨。
- 已落地的舊 raw 不回頭改，漏抓內容另存補充檔，可用放寬選項一次產出，不必逐節截 HTML。AI Engineer 的部分已照此補完，見下節。

## 2026-12-24 補完 AI Engineer 舊 raw 的漏抓內容

做法是把 132 場官方閱讀頁的現行 HTML 全部重抓，用關掉三個移除步驟的 defuddle 轉成 markdown，逐段與原檔比對，只把原檔沒有的段落另存成補充檔；原檔一個字都沒動。

- **比對要用覆蓋率，不能只比開頭。** 第一版只比每段開頭 60 個字元，得出 60 場有缺；其中不少是同一段文字在放寬版本多了投影片標題與時間前綴，原檔其實有。改成用滑動視窗算每段在原檔出現的比例後，結果分成兩群（幾乎全無、幾乎全有），以一半為界，實際有缺的是 34 場。
- **34 份補充檔**：12 份補的是整個 Slide chapters 區塊（逐張投影片的說明），7 份含原檔缺的正文章節段落，其餘是 Resources 清單裡缺的項目。清單見下表。
- **導言、場次與重點摘要**另收成一份彙整檔 [[AI-Engineer-Reading-Pages-Lede-Event-Supplement]]：39 場，取自頁面內嵌的 `__NEXT_DATA__`。這三類放寬後的 defuddle 也抓不到或抓不全。
- **複核**：補完後拿內嵌資料裡每場的章節段落再比一次，132 場沒有任何一段超過 120 字元的正文還缺。
- **沒處理的**：另有 18 份 AI Engineer 原檔的來源是大會議程頁或 YouTube，不是這種閱讀頁，不在這次範圍。SVG 圖與逐字稿載入元件屬頁面元件，沒有收。官方頁沒有修改日期，仍無法逐份證明是「當時漏抓」還是「官方事後補寫」。

| 補充檔 | 補的內容 |
|---|---|
| [[AI-Engineer-Alvoeiro-Earning-Autonomy-From-Missions-to-Workstreams-Supplement]] | Resources |
| [[AI-Engineer-Arceo-Keep-the-Harness-Own-Your-Inference-Supplement]] | Resources |
| [[AI-Engineer-Ben-Chaim-Cant-Tell-What-Agent-Skill-Will-Do-Supplement]] | Slide chapters |
| [[AI-Engineer-Carson-One-Founder-Manages-20-Agents-Supplement]] | Slide chapters |
| [[AI-Engineer-Cefalu-Horthy-Stop-Prompting-Start-Delegating-Supplement]] | 正文章節 1 節、Resources |
| [[AI-Engineer-Chin-Warning-This-Pull-Request-Contains-Graphic-Content-Supplement]] | Resources |
| [[AI-Engineer-De-Jesus-Schafer-Evals-High-Stakes-AI-Agents-Supplement]] | Resources |
| [[AI-Engineer-Debois-Agents-Shipping-to-Same-Code-Supplement]] | Slide chapters |
| [[AI-Engineer-Galletta-Felisola-Caso-Stop-Chatting-With-Spreadsheets-Supplement]] | Slide chapters |
| [[AI-Engineer-Gandhi-Guo-Agent-That-Fixes-Its-Own-Mistakes-Supplement]] | Slide chapters |
| [[AI-Engineer-Gupta-Chopra-Closed-Loop-Evals-Multimodal-Agent-Supplement-2]] | Resources |
| [[AI-Engineer-Jain-Self-Hosted-LLM-Needs-to-Say-No-Supplement]] | Slide chapters |
| [[AI-Engineer-Jarmak-Test-AI-Agents-Like-A-Scientist-Supplement-2]] | Resources |
| [[AI-Engineer-Joshi-Data-PRs-Merge-No-Human-Review-Supplement]] | Slide chapters、正文章節 2 節 |
| [[AI-Engineer-Konda-Sub-Agents-Are-a-Distributed-System-Supplement]] | Slide chapters |
| [[AI-Engineer-Kumar-Build-Coding-Agent-Harness-From-Empty-Loop-Supplement]] | Resources |
| [[AI-Engineer-Luttrell-Williams-Hands-on-Gitar-Supplement]] | Resources |
| [[AI-Engineer-Mahdid-Agent-Shapes-Supplement]] | 正文章節 1 節 |
| [[AI-Engineer-Meyer-DAntonio-Do-It-All-With-Devin-Supplement]] | Resources |
| [[AI-Engineer-Nagaraj-Kiuna-Build-Your-First-Kiro-Crew-App-Supplement]] | Resources |
| [[AI-Engineer-Nisi-Proser-Teach-Your-Agent-To-Prove-Its-Done-Supplement-2]] | Resources |
| [[AI-Engineer-Osmani-Kapur-Anthropic-Merges-30000-Changes-Day-Supplement]] | Resources |
| [[AI-Engineer-Pant-Lean4-Formal-Verification-For-Engineers-Supplement]] | Resources |
| [[AI-Engineer-Pesok-Evals-Are-Not-Unit-Tests-Supplement]] | Resources |
| [[AI-Engineer-Pinner-What-Your-AI-Doesnt-Know-Supplement]] | 正文章節 1 節、Resources |
| [[AI-Engineer-Sankar-Merge-Is-the-Bottleneck-Supplement]] | Slide chapters、正文章節 1 節 |
| [[AI-Engineer-Schaeff-AFK-Engineering-Part-3-Gemini-Audio-and-Live-API-Supplement]] | Resources |
| [[AI-Engineer-Schmid-AFK-Engineering-Part-2-Gemini-Managed-Agents-Supplement]] | Resources |
| [[AI-Engineer-Schmid-Dont-Ship-Skills-Without-Evals-Supplement]] | 正文章節 1 節、Resources |
| [[AI-Engineer-Schmid-I-Deleted-90-Percent-Of-My-Harness-Supplement]] | 正文章節 1 節、Resources |
| [[AI-Engineer-Schroeder-Standard-Agent-Specification-Supplement]] | Slide chapters、導言、Ideas worth remembering |
| [[AI-Engineer-Vaidya-Run-a-Company-on-Agent-Swarms-Supplement]] | Resources |
| [[AI-Engineer-Wang-Agents-Were-Fine-Everything-Around-Them-Broke-Supplement]] | Slide chapters、Ideas worth remembering |
| [[AI-Engineer-Weitekamp-Recursive-Decision-Models-Supplement]] | Slide chapters |

## 沒有查的部分

- 沒有比較其他擷取器（Readability、Jina Reader、Firecrawl 等）在同一批頁面的表現。
- 沒有測靠 JavaScript 載入內容的頁面。
- 沒有統計放寬選項在一般網站會多帶進多少雜訊。

## 關聯

- [[LLM-Wiki-生態實作比較]]：該頁記各實作的 ingest 設計與本輪掃描的整體結論，這一頁補上其中沒查到的擷取完整性。
- [[Agent-維護知識庫的已知失效模式]]：該頁談寫進 wiki 之後怎麼失真；擷取漏節發生在更上游，raw 一旦缺段，後面的「回讀 raw 校驗」也救不回來。
