---
title: Philipp Schmid 刪掉九成 harness 反而更好
description: DeepMind 講者以約 350 題比較 Bash 與結構化工具 harness，主張指標該看每題 token 而非只看準確率，附投影片與官方回查
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/AnUH-wLTizU-i-deleted-90-my-harness-it-got
published: 2026-12-07
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
  - agent-framework
  - evaluation
---

# Philipp Schmid 刪掉九成 harness 反而更好

來源：AI Engineer Code Summit 2026 演講〈I deleted 90% of my harness (And It Got Better)〉的官方閱讀頁與完整機器逐字稿，落地於 [[AI-Engineer-Schmid-I-Deleted-90-Percent-Of-My-Harness]]。YouTube 影片 ID `AnUH-wLTizU`，片長約 16 分鐘（15:59），演講當日為 2026-11-11、影片於 2026-12-07 上架。另檢視官方閱讀頁內嵌的關鍵投影片原圖，並以 Google 官方部落格、Philipp Schmid 伴隨文章、GitHub 與 MCP 規格回查（2026-12-17）。

**一句話**：模型越強，越不需要為讀寫搜檔單獨做十幾個工具與上萬 token 規則——但這不代表「只留純 Bash」就一定最省錢。他自己的投影片數據顯示，**純 Bash 反而是四套 harness 裡最貴、cache hit 最低的**，真正把成本壓低一半的是「Bash 加上 `view_media`」；關鍵不在盲刪工具，而在於每次模型升級時重測 harness，而且不能只看準確率，要同時看每題 token、cache hit rate 與每題美元成本。Cursor 出身的 Jediah Katz 引兩項外部研究得出相近結論，並列出 runtime、權限、成本三項模型吸收不了的責任，見 [[Jediah-Katz-模型吃掉寫碼技巧後-harness-還剩什麼]]。

## 講者與立場

Philipp Schmid 為 Google DeepMind 的 Member of the Technical Staff（投影片與 [GitHub](https://github.com/philschmid) 公開身分）。他長期撰寫 agent harness 與 context engineering 文章，演講前後在個人站發表了前導文 [How Foundational Models Became Superhuman in Bash](https://www.philschmid.de/superhuman-bash)（2026-09-01）與伴隨文 [Why Agents Are Soon Only Going to Have 1 Tool](https://www.philschmid.de/code-mode)（2026-11-01）。

**立場與商業脈絡**：本場由 Google DeepMind 冠名贊助（投影片左側標「PRESENTED BY Google DeepMind」）。開場前兩分鐘直接宣傳前一天（2026-11-10）全面開放的 Gemini 4 Carbon 與演講一小時前發表的 Gemini Decisions API，結尾也放上 QR code 送試用額度。所有對照實驗皆以自家 Gemini 模型（3.5 Flash、4 Argon、4 Carbon）跑在作者自建或未公開基準上，**全部屬廠商人員自報數據**；不過「刪減過時鷹架、評估 token 效率」這個工程論點並不綁死 Gemini，且他在伴隨文自承幾個月前還主張過「應該用原子化檔案工具、避開 `cat`／`sed`」，可視為隨模型能力變化而修正立場。

## 演講脈絡（依順序）

> 註：官方閱讀頁的正文（01–06 節）幾乎略過開場產品發表與結尾促銷，並在四套 harness 評測的表述上與投影片原圖有重要落差，下文依逐字稿與投影片原圖還原，差異處就地標明。

### 1. 開場產品發表：Gemini 4 Carbon 與 Decisions API（0:00–2:10）

- 回顧 2026 年 5 月 Google I/O 到 11 月 11 日，DeepMind 幾乎每隔幾週就發新模型。
- 宣布前一日開放 **Gemini 4 Carbon**（Google AI Ultra 訂閱者可在 Antigravity、Gemini app、AI Studio 使用），稱它在 CursorBench 與「Perplexity Benchmark」皆排第一（核對官方部落格，確切名稱為 CursorBench 4.0 與 Perplexity 的 WANDR，見回查）。
- 宣布一小時前上線 **Gemini Decisions API**（模型 `gemini-decision-1`），明言是「和 Jev 類似的決策模型」：支援多模態輸入（文字、音訊、圖片、影片、PDF），單次請求可問最多 1,000 個封閉選項問題（yes/no、選擇、量表評分），端到端延遲 150–250 ms，輸入定價每百萬 token $0.10、輸出不計費。
- 投影片對照表比較四個模型在 7 項共用基準上的表現：Gemini Decision 1 在校準誤差（Top-1 ECE 0.0250）優於 TypeSafe Jev 1.14（0.0494），但 7 項總花費 Jev 較低（$0.68 對 $0.88）；多模態音訊（MMAU）與影片（Video-MME）列只有 Gemini 有分數。

### 2. Post-training 機制與「同結果、十倍 token 差」（2:10–3:02）

- 他用簡化模型說明 post-training：給模型任務、一組工具、運算環境與 verifier，依最終得分回饋更新模型；**沒有人規定模型非用哪條工具序列不可**，不同路徑只要過關就拿同樣 reward。
- 示意例（同一筆 4 檔參數重命名）：
  - **路徑 A（專用檔案工具）**：讀檔與改檔逐輪往返，約 10 輪、重送 context 累計約 60k input tokens。
  - **路徑 B（單一 inline Bash 腳本）**：一次寫腳本改完再回答案，約 2 輪、約 7k input tokens。
- 兩條路徑都通過全部檢查；如果評測只看「最後有沒有過」，十倍 token 差距會完全被藏起來。

### 3. 四次從零重寫：模型一路吃掉外圍層（3:02–6:10）

他每約半年從零重寫一次 coding agent，檢視「哪些東西是過去為了補模型不足而寫的、現在已經變成阻力」。投影片列出四個時間點（逐字稿口述「roughly now two years ago, in February」，投影片明確標 **Feb 2025**，距演講約 21 個月）：

| 時間 | 型態 | 工具與規模 | 模型吃掉了哪一層 |
|---|---|---|---|
| 2025-02 | Workflow | 4 個寫死步驟（Query → Search → Reflect → Answer） | — |
| 2025-10 | ReAct agents | 10+ 工具（含規劃、todo list）＋6 個 MCP server，工具定義達 47k tokens | 固定步驟順序 |
| 2025-12 | Coding agent | 約 10–16 個專用工具（讀、改、搜、跑指令），系統提示附大量禁用規則（如禁 `find`／`grep`、限制回覆少於四行） | 規劃、todo list、檢索 |
| 2026-08 | 1-tool agent | `bash`＋影像檢視器，Turn 0 低於 600 tokens（實測 574） | 檔案與搜尋工具 |

- **極簡 Bash 工具的設計**：每次呼叫跑在乾淨的獨立 subshell，參數只有指令、給 UI 顯示的 `description`，以及非同步等待門檻（預設 120 秒）。
- **三個原本獨立的工具如何被作業系統吸收**：
  - **長跑程序（如 dev server）**：前景跑超過門檻就自動轉背景，工具立刻回傳本地檔案 handle；程序持續把 log 寫進磁碟，模型後續再用 Bash 查狀態與讀 log。
  - **Subagent**：如果 agent 本身是 CLI，直接用 Bash 呼叫自己並把結果（如 code review）寫檔，不必另做 subagent 工具。
  - **規劃與記憶**：改用檔案系統（如 Markdown checklist），檔案跨獨立 subshell 持久化，不必設專用 planning／todo 工具。
- **Turn 0 開銷對比**（投影片以 5 套匿名 coding agent 比較「系統提示＋工具定義」，以 `o200k` tokenizer 計算）：2025 年中 16 工具 agent 為 12.4k tokens → 2026 開源 8 工具 8.5k → 2026 廠商 CLI（5 工具、針對自家模型調校）3.0k → 2026 極簡 4 工具 1.0k → 他自建的 `bash + image viewer` 為 574 tokens。

### 4. DeepSWE 單題解剖：47 次模型呼叫 vs 18 次（6:10–7:13）

- 在 DeepSWE 1.1 的 `aiomonitor-task-snapshots-diff` 題目上，固定用 Gemini 4 Carbon（medium thinking）對照兩套設定，兩邊都通過驗證：
  - **8 個結構化工具**（read、edit、grep、todo 等）：**47 次模型呼叫、4.2M tokens**。起初能平行讀檔，但一進入修改階段就退化成每輪只做單一 edit，中間還穿插多次更新 todo list。
  - **純 Bash（1 工具）**：**18 次模型呼叫、1.7M tokens**。改檔後直接把測試、lint、型別檢查串在同一個 shell 呼叫裡跑完。

### 5. 約 350 題跨四套 harness 評測：準確率相近，但帳單與閱讀頁說法有重要落差（7:13–9:13）

他在自建的 **350+ 題**評測集（涵蓋 coding、terminal、office work，取三個 benchmark 平均，**每題每套 harness 只跑一次**）上，固定用 **Gemini 4 Argon** 測了四套**匿名** harness。投影片原圖（Slide 16/24）完整數字如下：

| Harness（匿名） | 工具 | 分數 | Tokens／題 | 相對基準 | Cache hit | 美元／題 |
|---|---|---|---|---|---|---|
| Bash + media（基準） | `bash`, `view_media` | 72.7% | 3.82M | 1.0x | 89% | $2.33 |
| Bash only | `bash` | 74.9% | 5.30M | 1.39x | 72% | $5.33 |
| Structured tools A | 8 個檔案工具 | 69.4% | 5.19M | 1.36x | 76% | $4.68 |
| Structured tools B | 7 個檔案工具 | 72.7% | 5.01M | 1.31x | 84% | $3.01 |

- **為何要加回 `view_media`**：`cat screenshot.png` 只會把二進位資料灌進文字 context，模型看不到畫面；這是文字介面的結構性缺口，所以必須把多模態檢視工具加回來。
- **關鍵讀表落差（必須注意）**：
  - 演講口述「只看分數四套差不多，但換成 Bash 後 token 變低、cache hit 變高，以 `Bash + media` 當基準幾乎便宜兩倍」；**官方閱讀頁第 04 節更進一步寫成「The Bash-based runs used fewer tokens per task」**，完全沒指出表格中 **`Bash only` 其實是四套裡 token 最多（5.30M）、cache hit 最低（72%）、最貴（$5.33）的一組**，比兩套結構化工具都貴。
  - 演講沒有解釋為何 `Bash only` 的 cache hit 掉到 72%（可能來自讀圖片失敗重試、binary 污染或快取前綴實作差異）。同時，`$2.33` 便宜約兩倍只對 `Structured tools A`（$4.68）成立，對 `Structured tools B`（$3.01）差距僅約 1.29 倍。
- **這張表現在無法照原條件重跑（2026-12-24 查）**：Gemini 4 Argon 已棄用，12 月 15 日起既有專案呼叫 `gemini-4-argon` 會自動改由 `gemini-4-carbon` 執行，新專案則不能呼叫；想重測哪套 harness 較省，要換模型重建基準。Argon 與 Carbon 的優惠價也在 11 月底結束，現為每百萬 token 輸入 $4、輸出 $20（Carbon 原本是 $2、$10），投影片又沒註明用哪個價格計算，所以表中美元數只適合看相對差距（[Gemini API 更新紀錄](https://aistudio.google.com/docs/changelog)，官方一手）。

### 6. Pi 實機錄影對照：省不省 token 取決於模型會不會串指令（9:13–13:14）

用可自由開關工具的 Pi harness，對 **Gemini 3.5 Flash** 與 **Gemini 4 Carbon** 各跑「預設工具」與「純 Bash」兩組。

- **單題錄影示範（把 `amount` 改名為 `amount_cents` 並更新呼叫端與測試）**：
  - 3.5 Flash：預設工具 22 次模型呼叫、21 次工具呼叫、113.7k tokens；純 Bash 仍是 22 次模型呼叫、21 次工具呼叫、112.7k tokens。它只是把原本的讀／改動作一比一翻譯成 `cat` 和單檔 Python 指令，幾乎沒省到。
  - 4 Carbon：預設工具已能平行批次讀寫（10 次模型呼叫、19 次工具呼叫、65.3k tokens）；換成純 Bash 後改用 `ripgrep` 精準定位，再寫單支 inline Python 一次改完多檔並順手跑 Ruff、Pyright、pytest 與 `git diff`，錄影儀表板降到 **7 次模型呼叫、6 次工具呼叫、28.9k tokens**。
- **六任務彙總表（Slide 19/24）**：涵蓋參數重命名、42 份文件改名、flaky test bisect、log 找 top 5xx、彙整 59 份 CSV、寫 incident report。
  - 4 Carbon 改用純 Bash 後，每題 token 少 **1.4–3.0 倍**，平均每次 Bash 呼叫串 **2.2–3.7 個指令**。
  - 3.5 Flash 只有 **0.95–1.7 倍**（改名／bisect 幾乎打平，資料處理類才有省），每次 Bash 呼叫僅串 **1.3–1.8 個指令**。
  - **數字細節**：彙總表裡 `Rename a parameter` 一列標 4 Carbon 為 `10 → 6` calls、`65.3k → 21.5k`（3.0x），與錄影重播（7 calls、28.9k）不同；且多列出現 `.5`（如 `7.5 → 11.5`），代表彙總表為多次平均。此外，在 `Incident report` 題上，4 Carbon 用純 Bash 時**模型呼叫次數反而增加**（7.5 → 11.5），只是 token 總量減半（333k → 164k）。

### 7. 結論與下一步：2027 看每題 token、Bash 之後是 Code Mode（13:14–15:59）

- 主張「模型會持續吃掉 harness」，預言 2027 年的重點指標會從準確率轉向 **tokens per solved task**——強模型會繞過笨重的 harness 把題做對，所以只看準確率看不到浪費。
- 總結投影片（Slide 22/24）並列兩個大數字：**換更強模型（Argon → Carbon，同純 Bash）每題少 34% tokens**；**同模型下「最重對最簡 harness」差 +39% tokens**。但核對 Slide 16 表格，+39%（1.39x）其實是 `Bash only` 對 `Bash + media` 的差，而非最重結構化工具對最簡工具（見回查與勿引用）。
- **Bash 之後的下一步：Code Mode（單一 `exec(code)` 工具）**：
  - 理由一：Bash 指令難以靜態理解與做權限審計；改成 TypeScript／Python 沙箱後，由 host 端代管憑證與安全政策，只暴露強型別介面。
  - 理由二：MCP 伺服器現已支援回傳結構化輸出（`outputSchema`／`structuredContent`），讓模型能在單支腳本裡直接串接多個 MCP 呼叫（例：查所有 Linear 專案與 issue、過濾未指派者並批次封存），中間龐大資料留在沙箱記憶體，**只有最後一行摘要進入模型 context**。
- **官方閱讀頁末節「The next experiment may replace Bash itself」的補充**（原檔落地時漏抓，另存於 [[AI-Engineer-Schmid-I-Deleted-90-Percent-Of-My-Harness-Supplement]]）：
  - Code Mode 是他下一次半年重寫的候選之一。起點是 Python-in-Bash 的示範：模型既然一直用 shell 去啟動程式，不如讓它直接交 TypeScript 或 Python。
  - 強模型可以多花幾輪繞過彆扭的 harness，讓它在準確率上看起來堪用；所以分數不再動的時候，執行 trace 特別有價值。
  - 模型事先知道函式回傳值的形狀，就能用前一個結果的欄位寫下一個呼叫，等待、取值、發下一個呼叫都在同一個 model turn 內完成。
  - Linear 範例的數字（取自伴隨文）：12 個專案、42 個符合的 issue，底層共 55 次 API 呼叫，模型只收到一行摘要，中間清單留在程式記憶體。
  - 安全理由附了但書：在程式與服務之間放一層 TypeScript，host 可以檢查每個函式呼叫與參數、執行權限或暫停等確認；但這些檢查仍要 host 自己實作，光選一種語言不會讓執行環境變安全。
  - 建議的實驗：新模型出來時，拿一個 agent 已經會解的任務，只給新模型一個執行工具，和現有 harness 對照；先看正確性，再數輪數、token 與美元。
- 結語：「在模型刪掉你的程式碼之前自己先刪；給模型一台電腦，而不是一個工具箱」，並邀請掃 QR code 領 Carbon 與 Decisions API 試用額度。

## 可以搬到個人 Claude Code／Codex 工作流程的做法

對使用現成 CLI（Claude Code、Codex、Pi、OpenCode）的個人開發者，不能改寫廠商內建的 agent loop，但核心原則可直接落到指示檔、工具設定與評估習慣上：

1. **換主力模型時，把常駐指示與 skill 當成有保存期限的代碼來刪減**：每逢換代，審視 `CLAUDE.md`／`AGENTS.md` 裡「不要用 grep」「回覆限幾行」「一定要按這五步思考」這類針對舊模型補洞的規則。Claude Code 可先跑 `/doctor prompt-audit` 抓冗餘與衝突規則（細節與驗收法見 [[Claude-5-世代的指示精簡原則]]），流程型與知識型規則的篩法見 [[Nikolay-Petrov-量出-skill-裡模型已知的內容]]。Schmid 在 2026-11-25 的[後續文](https://www.philschmid.de/gemini-4-neon-context-engineering)示範了取捨：刪掉僵硬的程式風格禁令與重複的工具說明，專案指示檔只留簡短摘要和模型無法從程式碼推知的坑，核准、來源查證、長工作監控這類規則則保留在使用者層級。這是他使用 Gemini 4 Neon 的個人經驗，沒有公布量測數字。
2. **評估改動時，同時記下通過率、模型呼叫數、總 token 與 cache hit**：改 skill、加 MCP 或換工具設定前後，挑 5–10 個自己的真實重複任務，**每題至少跑多次**（避免 Schmid 350 題只跑一次的單輪雜訊），不要只看「有沒有修好」。若加了某組 MCP server 讓 Turn 0 工具定義暴增或害快取失效，分數沒掉但帳單可能翻倍。
3. **減少多餘 MCP 與重複微工具，保留真正補結構缺口的工具**：能用現有 CLI＋Bash 解決的工作，不必再裝一層包薄 API 的 MCP；反之像看截圖／圖片、瀏覽器互動這類純文字 stdout 表達不了的能力，不要為了極簡硬刪，以免模型用錯誤繞路把 token 燒爆（正如本場 `Bash only` 反而最貴的教訓）。
4. **善用檔案系統取代額外狀態工具，把長跑指令的背景 log 寫成可讀檔**：在專案裡用簡單 Markdown checklist 追蹤跨輪狀態；跑長時間 build／測試時讓輸出落地檔案，讓 agent 只讀需要的片段，避免把整段 log 灌進 context。
5. **需要大量跨檔批量修改或先過濾再處理時，可試用各家既有的 Code Mode／批次腳本能力**：例如 Claude Code 的實驗性 Code Mode（開關、權限與 hook 行為見[官方文件](https://code.claude.com/docs/en/code-mode)），或在指示裡允許強模型用單次短 Python 腳本做多檔原子替換＋緊接跑 lint／測試，而不是強制它逐檔互動。

**不能直接搬的部分與原因**：

- **把現成 CLI 硬改成「只留 Bash」**：個人無法（也沒必要）重寫 Claude Code／Codex 的工具層；就算在 Pi 裡真的只開 Bash，若用的不是夠強的推理模型（如同本場 3.5 Flash），不但省不到 token，少了影像檢視與良好的輸出截斷／沙箱保護還會變貴或把二進位灌進 context。
- **沒有沙箱與權限邊界就放開任意 inline 腳本**：Schmid 在[前導文](https://www.philschmid.de/superhuman-bash)自己也寫明，純 Bash 能成立的前提是 harness 已經把**輸出截斷、退出碼與耗時診斷、路徑與網路隔離、非同步背景行程管理**做好；個人本機放手跑腳本前必須先補齊沙箱與 deny 規則（見 [[Claude-Code-放手運行的安全與驗證]]）。
- **套用「換模型自然少用 34% token」當預期**：這取決於模型思考深度設定與任務類型；Google 官方對 Carbon 的定位甚至是「用更多 token 做深度探索與驗證」。

## 回查結果（2026-12-17）

| 演講說法 | 回查結果 | 依據 |
|---|---|---|
| 2026-11-10 開放 Gemini 4 Carbon，在 CursorBench 與 Perplexity Benchmark 皆第一 | **成立，補齊確切名與日期**：Carbon 先於 2026-10-28 透過 Fairwind Program 對資安人員釋出，2026-11-10 全面開放；官方文列「CursorBench 4.0」與「Perplexity’s WANDR」皆為第一（均屬廠商發布文引用，未逐一核對排行榜原始頁面） | [Google 官方部落格](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/) |
| Gemini Decisions API（`gemini-decision-1`）150–250 ms、最多 1,000 題、輸入 $0.10/M、輸出免費、ECE 0.0250 優於 Jev 1.14（0.0494）但 Jev 較便宜（$0.68 vs $0.88） | **成立（官方一手規格與自報基準）**：官方發布文與文件均逐字符合（多模態上限 256K tokens；3 種題型 `noul`、`choice`、`score`；模型計算中位 50–100 ms、端到端 150–250 ms）。基準數據為 Google 自測，與 Jev 第三方實測限制同類。Google 已在 2026-12-15 推出 `gemini-decision-2`，與第一版並存；兩版給出的機率不同，`score` 信心值的算法也改了，[官方文件](https://aistudio.google.com/docs/decisions-api#calibration-migration)要求換版時用自己的標註資料重調門檻，左列的 ECE 與花費也只屬於第一版 | [Gemini Decisions API 部落格](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/)、[Decisions API 文件](https://aistudio.google.com/docs/decisions-api) |
| DeepSWE 1.1 `aiomonitor-task-snapshots-diff` 題目存在 | **成立**：DeepSWE 為 Datacurve 推出的原創長時軟體工程基準，確有 `aiomonitor-task-snapshots-diff` 任務（為 Python `aiomonitor` 補 snapshot 擷取、diff、CLI 與 web endpoint）；47 vs 18 次呼叫與 4.2M vs 1.7M tokens 為講者自報，未公開 trace | [DeepSWE 官方網站](https://deepswe.datacurve.ai/)、[題目原始檔](https://github.com/datacurve-ai/deep-swe/tree/main/tasks/aiomonitor-task-snapshots-diff) |
| 350+ 題四套 harness 評測、四套 harness 名稱、自建 1-tool agent 與實驗 repo | **未公開、無法重現**：投影片四套 harness 均匿名（`Bash + media`、`Bash only`、`Structured tools A`、`Structured tools B`），未列出哪三個 benchmark；查 [github.com/philschmid](https://github.com/philschmid) 公開 repo（僅有 `mcp-cli`、`ai-agent-benchmark-compendium` 等）無對應 eval set 或 1-tool agent 原始碼 | 投影片 Slide 16/24、[GitHub](https://github.com/philschmid) |
| 閱讀頁稱「Bash-based runs 用較少 token、cache hit 較高」，且總結投影片稱「heaviest vs leanest harness 差 +39% tokens」 | **與投影片表格數據衝突**：Slide 16 明確顯示 `Bash only` 耗 5.30M tokens（1.39x）、72% cache hit、$5.33/題，是四套最耗 token 且最貴的一組；+39% 其實是 `Bash only` 對 `Bash + media`（3.82M）的差，不是最重結構化工具（5.19M／1.36x）對最簡工具 | 投影片 Slide 16/24 與 Slide 22/24 比對 |
| 同為純 Bash，Argon 換 Carbon 少 34% tokens／題 | **無法核對，且與官方定位有張力**：演講未交代題集、樣本數與 thinking level；Google 官方發佈文描述 Carbon 的定位為「using more tokens than Argon to explore thoroughly, reason deeply, and run extended verification loops」 | 投影片 Slide 22/24、[Carbon 官方部落格](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/) |
| Pi 錄影 demo（4 Carbon 純 Bash 28.9k tokens、7 model calls）與 6 題表（21.5k、6 calls） | **兩處數字不一致**：錄影重播為單次，6 題表多列出現 `.5`（如 7.5、19.5），應為多次平均，但演講未說明跑了幾次、未公開 benchmark 腳本 | 投影片 Slide 19/24 與 Demo 畫面比對 |
| 伴隨文章〈Why Agents Are Soon Only Going to Have 1 Tool〉與前導文〈How Foundational Models Became Superhuman in Bash〉 | **存在**：`code-mode`（2026-11-01）詳述 `exec(code)`、TypeScript 宣告與 Linear／PR 範例，並點名 Pi、Factory Droid、OpenAI Codex 採用 Code Mode；`superhuman-bash`（2026-09-01）包含本場三個 Bash 範例，並自承幾個月前仍主張原子工具、點出瀏覽器控制與多模態例外 | [philschmid.de/code-mode](https://www.philschmid.de/code-mode)、[philschmid.de/superhuman-bash](https://www.philschmid.de/superhuman-bash) |
| MCP 支援 structured output 讓 Code Mode 更好串接 | **成立**：MCP 規格自 2025-06-18 版起正式加入 `outputSchema` 與 `structuredContent`（server 端工具回傳型別化 JSON 資料），與 LLM 文字生成層的 structured outputs 不同 | [MCP Tools 規格](https://modelcontextprotocol.io/specification/draft/server/tools#output-schema) |

## 證據強度與限制

- **全部效能與成本數字皆為講者／廠商自報，無開源重現路徑**：350+ 題評測集、四套匿名 harness 的實作細節、DeepSWE 單題 trace、6 題 Pi 基準與 `-34%` 模型對比均未公開程式碼或完整日誌，無法獨立驗證。
- **350+ 題每題只跑一次**：講者本人明承「I only ran each task one time, so might be just some noise」，因此 69.4%–74.9% 之間的準確率差距不能當作統計顯著排名；且這也意味著 token 與費用數字同樣缺乏多次重跑的變異範圍。
- **單一模型家族（Gemini）**：跨模型對比只在 Gemini 3.5 Flash、4 Argon、4 Carbon 之間進行，未測 Claude、GPT 等其他家族在相同 harness 下的行為差異。
- **其他模型的對照研究顯示，純 Bash 划不划算要看模型與任務**：[arXiv 2609.20804](https://arxiv.org/html/2609.20804v1) 固定 harness 只換工具集，Nemotron-3 550B 改用純 bash 後，SWE-Bench Verified 與 Terminal-Bench 2.1 的每題成本分別降 53% 與 30%，成功率沒有下降；較弱的 30B 成功率大跌，Mistral-Medium-3.5 在 SWE-Bench 也少 23.2 個百分點。[arXiv 2609.11999](https://arxiv.org/abs/2609.11999) 用 Opus 4.8 與 GPT-5.5 測企業任務，純 bash 分數較高，總 token 還少 19–72%。所以上表「`Bash only` 最貴」不能當成通則，選工具前要用自己的模型與任務重測（兩篇都是未見同儕審查標示的 preprint，後一篇只核對摘要；模型、任務與 harness 都和本場不同，不算重現）。
- **DeepSWE 的過關與否不是可靠裁判**：Epoch AI 在 2026-09-07 [審查 DeepSWE 1.1](https://epoch.ai/benchmarks/deepswe/review)後評為「Flawed」，113 題中至少 23 題會把正確解判為失敗，其中 18 題是因為模型改動既有測試而弄壞評分器。審查頁沒有點名本場這一題，兩組又都通過，所以這種誤判不影響 47 對 18 次的對照（該審查只查了誤判為失敗的情況）；自己拿它測 harness 時，要先檢查失敗題是不是誤判。
- **利益衝突明顯**：整場由 Google DeepMind 冠名，夾帶 Gemini 4 Carbon 與 Decisions API 兩項產品發表；對自家新模型「更會串指令、吃掉 harness」的敘事自然對最新旗艦有利。
- **「刪掉 90%」欠缺程式碼層量測**：投影片未比較重寫前後的實作行數，能對上的量測只有 Turn 0 的 prompt＋工具定義從 12.4k 降到 574 tokens（約少 95%），而實際上把保護搬進 harness（輸出截斷、超時轉背景、沙箱政策）仍需要相當的工程量，只是不在模型看得到的工具表面上。

## 與既有頁的關係與張力

- **與 [[Agent-Harness-Engineering-框架綜述]] 高度共振**：該頁整理 Anthropic「harness 假設會過期、模型升級後變 dead weight」的論點（如 Sonnet 4.5 的 context reset 在 Opus 4.5 變成包袱）；Schmid 用每半年從零重寫與 Turn 0 token 縮減補上非 Anthropic 陣營的一手實證，同時該頁也引述 arXiv 2604.03515 指出工具表面差異雖大、能力仍收斂於讀／搜／改／執行四類。
- **與兩家的 Code Mode 直接銜接**：Schmid 在結尾與 `philschmid.de/code-mode` 提出的「Bash 之後是單一 `exec(code)` 沙箱」正是同一趨勢：OpenAI Codex 原始碼已對多數模型預設 `code_mode_only`（見 [[四套-coding-agent-能力差異對照]]），Claude Code 則以實驗性 `REPL` 工具提供 opt-in。[官方文件](https://code.claude.com/docs/en/code-mode)另有 Schmid 沒談的落地細節：**auto mode 分類器審的是整段程式而非執行期動態路徑**，且 hook 的 `onFailure` 與 `PostToolUse` 契約都得跟著改。
- **與 [[Claude-5-世代的指示精簡原則]]、[[Nikolay-Petrov-量出-skill-裡模型已知的內容]] 互補但有尺度張力**：三者都反對把過時規則留在常駐 context 裡，但 Schmid 偏向「整包砍掉再重測」的粗粒度實驗；Petrov 提醒「模型已知 ≠ 可以刪」，尤其否定句與保護條款常在縮短時最先被誤刪，強模型反而最容易被寫反的規則帶偏；Anthropic 精簡指南也指出「刪驗證句＋降 effort 會疊加退化」，該刪的是猜得到的陳腔濫調、該留的是猜不到的領域規則。
- **與 [[Justin-Schroeder-把整個-harness-標準化]] 形成鮮明張力**：Schmid 主張「給強模型一台電腦、刪掉九成 harness，讓模型吃掉鷹架」；Schroeder 主張「可靠性就在 harness 裡（step 上限、序列化工具、持久化、工具白名單），企業不該把流程交給什麼都能做的通用大模型，而該做綁定小模型的窄領域標準 agent」。兩條路線其實服務不同場景：Schmid 面向開放式軟體工程與強推理模型，Schroeder 面向高重複、低容錯、需嚴格權限與成本可預測的企業業務流程。
- **與 [[Ara-Khan-讓-agent-自動爬升-harness-與選題]] 對照**：兩場對「harness 該往哪走」給出相反但未必互斥的實作——Schmid 靠「大刪工具」減摩擦，Cline 靠監督 agent 讀失敗 trace 補進 retry、progress-aware loop detection、liveness 與 `pkill` 指引這類底層韌性修正（這是跑 benchmark 的實驗版；2026-12-24 的現況是 `main` 分支只有 retry 以[另一種設計](https://github.com/cline/cline/pull/14125)加入，裝到的 Cline 沒有其他三項）。這恰好印證 Schmid 前導文的說法：該刪的是**模型面向的微工具**，不該刪的是**執行環境的底層保護與診斷**。
- **與 [[Ayush-Bhardwaj-把-agent-繞路當成-CLI-的-bug-report]] 形成細部張力**：Schmid 讚賞強模型在 Bash 裡自己寫 `rg`、inline Python 與 pipeline 串接；Bhardwaj 用 20,000 次對話紀錄提醒，當 agent 反覆手寫相同的 `| head`、`grep`、`python` 繞路時，其實暴露了 CLI 缺少選擇型旗標與輸出上限，而且無 `pipefail` 的 pipeline 還會把測試失敗靜默吞成成功。把兩邊合看：Bash 介面要留，但常用 CLI 仍要做好 fail-loudly 與精準切片，否則會付「pipe tax」。
- **與 [[pi-與-OpenCode-v2-比較]] 互相印證**：Schmid 現場選用 Pi 做工具開關對照，正好利用了該頁記錄的 Pi 定位——極簡、低於 1k tokens 開銷、可程式化切換工具。**「低於 1k tokens」已被取代（2026-12-24）**：較新實測中，pi 第一次請求的系統提示加 5 個工具定義是 2,382 tokens，仍明顯低於 OpenCode 的 7,240（[Upstash 實測](https://upstash.com/blog/claude-code-vs-opencode-vs-pi-vs-fx)；單一廠商部落格，token 數依模型與版本而異）。
- **與 [[Jev-與-System-One-模型]] 連動**：Schmid 開場發表的 Gemini Decisions API 連題型命名（`noul`、`choice`、`score`）都與 Jev 幾乎一致，可視為 Google 直接切入 System One 決策模型市場；該頁已指出 Jev 的「不 hallucinate」只是形狀保證、仍受 prompt injection 影響，且缺對 fine-tuned encoder 的對照——這些評估框架同樣適用於檢視 Gemini Decision 1。**「缺對照」已被取代（2026-12-24）**：Jev 已有文字分類上的對照，有 500 筆訓練標註時，fine-tuned RoBERTa／DeBERTa 補上與原方法差距的中位 59%，Jev 加校準與提示優化補 72%，微調開源 LLM（Qwen3.8-27B，LoRA）補 97%，所以微調仍最準；原方法本來就用論文標註資料訓練的 38 個測試集，零樣本 Jev 只能取代 4 個（[arXiv 2611.20191](https://arxiv.org/abs/2611.20191)；單一 preprint、未同儕審查）。該論文沒有測 Gemini 的決策模型，結論不能直接套過去。

## 勿引用

- **「純 Bash harness 耗用較少 token、快取命中較高，成本比結構化工具便宜近兩倍」**：與投影片 Slide 16 原圖直接矛盾。實測表裡最省的是 **`Bash + view_media`**（3.82M tokens、89% cache hit、$2.33/題）；**純 `Bash only`** 反而是四套中最貴、耗 token 最多、cache hit 最低（5.30M、72%、$5.33/題）。引用時必須區分「Bash + media」與「純 Bash」，且「便宜近兩倍」只對 `Structured tools A`（$4.68）成立，對 `Structured tools B`（$3.01）僅約 1.29 倍。
- **「最重 harness 比最簡 harness 多用 39% tokens」**：Slide 22 總結頁這樣寫，但對照 Slide 16 表格，+39%（1.39x）其實是 `Bash only`（5.30M）相對於 `Bash + media`（3.82M）的差距；兩套結構化工具分別是 1.36x（5.19M）與 1.31x（5.01M）。
- **「刪掉 90% 的 harness 程式碼」**：演講未提供程式碼行數比較，可查證的只有 Turn 0 的系統提示與工具定義從 12.4k 降到 574 tokens（且實為 2 工具：`bash`＋影像檢視器）。
- **「改用純 Bash 能幫任何模型省下 2–3 倍 token」**：僅在強推理模型（4 Carbon）上觀察到 1.4–3.0x；3.5 Flash 在重命名／bisect 等程式修改題上幾乎無感（0.95–1.1x）。
- **「350 題評測證明純 Bash 準確率（74.9%）高於結構化工具（69.4%–72.7%）」**：講者本人明言每題只跑一次，小幅差距可能是隨機雜訊，不可當作顯著勝出引用。
- **「Gemini 4 Carbon 比 Argon 省 34% token」**：無題集與設定細節，且與 Google 官方部落格「Carbon 設計上比 Argon 用更多 token 做深度探索」的描述存在口徑落差，只能標註為講者口述、未揭露條件。
