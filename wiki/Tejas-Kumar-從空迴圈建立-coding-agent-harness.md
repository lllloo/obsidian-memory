---
title: Tejas Kumar 從空迴圈建立 coding agent harness
description: IBM 講者現場實作工具註冊、權限與預算護欄、快取壓縮與階段子代理，並對照本機 Granite、瀏覽器切換與託管取捨，附回查
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/hUCn9ZnXujQ-build-coding-agent-harness-from-empty-loop
published: 2026-12-03
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
  - agent-framework
  - context-engineering
---

# Tejas Kumar 從空迴圈建立 coding agent harness

來源：AI Engineer 實作工作坊〈Build a Coding Agent Harness From an Empty Loop〉（YouTube ID `hUCn9ZnXujQ`，片長約 61 分鐘）的官方閱讀頁與完整機器逐字稿，落地於 [[AI-Engineer-Kumar-Build-Coding-Agent-Harness-From-Empty-Loop]]（註：原始檔的逐字稿時間連結全為 `[0:00]`，本文時間定位以閱讀頁章節為準）。配套文章、GitHub repo、模型定價與 API 規格另行回查（2026-12-17）。

**一句話**：語言模型只負責生成文字，讓它成為可用 agent 的全是外圍 harness——雙層迴圈、工具註冊表、權限與預算護欄、截斷／快取／依定價階梯提早壓縮，以及把 subagent 包成工具的分階段交接；換模型與換領域是兩個獨立決策，但穩定性必須靠 evals 驗證，而非假設換大模型或拆段就能解決。

## 講者與立場

- **身分與背景**：Tejas Kumar，IBM AI R&D 工程師與講者（駐柏林、《Fluent React》作者兩項為外部背景，raw 與官方頁沒有，未附出處）。他在開場表明團隊在 IBM 開發企業級 coding agent **IBM Bob** 與自家開源權重模型 **Granite**，並研究如何壓低企業級 token 支出。
- **既有系列脈絡**：本場是他在 2026 年 4 月 AI Engineer Europe 20 分鐘演講〈[Harnesses in AI](https://ai.engineer/talks/C_GG5g38vLU-ai-agent-harnesses)〉的 3 倍長實作版（該場深讀見 [[Tejas-Kumar-不改提示只加-harness-讓舊模型完成任務]]，用 GPT-3.5 Turbo 在 Hacker News 按讚示範驗證與程式登入）；他也在 AI Engineer World's Fair 講過 evals 工作坊（〈Evals in AI: A Deep Dive〉）。
- **立場與隱含利益衝突**：整場以 TypeScript 與 Anthropic SDK 教學，並未硬推 IBM 商業產品，但有兩處立場值得留意——其一，離線示範選用自家 **IBM Granite 4 Tiny**，偏向展示「本機可跑工具呼叫」而非嚴謹評測其編碼能力；其二，後半段切換的雲端認證瀏覽器被他輕描成「side project」，回查顯示那其實是他自己創辦的產品 **[Daiku](https://daiku.ai)**（閱讀頁依配套文章補出名稱），且「120 步拆階段」的說法也帶入副業背景。

## 演講脈絡（依順序）

### 1. 開場定義：模型只產文字，harness 縮成三大支柱（0:00–11:36）

- 講者將 2026 年 4 月歐洲場（他在台上口誤說成 March）拆出的 6 個 harness 元件（model、tools、guardrails、verification、context primitives 等），在本場（2026 年 11 月）合併成 **3 個核心支柱**：
  1. **Tools**：讓只會產語言的模型能讀取與改變環境。
  2. **Context primitives**：管理記憶、prompt caching 與 auto-compaction，控制品質與成本。
  3. **Guardrails**：限制步驟、token 預算與危險動作，避免模型失控燒錢或刪庫。
  （閱讀頁第 1 張投影片圖說提 6 元件，第 2 張投影片大字寫「Today we build all of them in 3x as long」，內文則隨逐字稿改稱 3 部分。）
- **沒有 harness 的三種失效**：
  - **忘記脈絡**：介紹 **canary 技巧**——要求模型每則回覆以 `Roger` 開頭，持續多輪直到它不再照做，作為早期指令失效的廉價警訊（但測不出精確剩餘可用 context）。
  - **失控重試**：無上限迴圈會反覆重送整段歷史，迅速拉高帳單。
  - **未問即破壞**：給了 shell 卻沒核准門，說「clean up this file」（意指重構）可能被當成刪除檔案。
- **harness 是領域特化的**：不只 Codex、Claude Code、IBM Bob 與台下觀眾提到的開源 **pi** 是 coding harness，連 ChatGPT 與 Claude 一般對話介面也是 harness，差別在於工具集與規則（coding 要檔系統／bash 與 push 前確認；computer use 要截圖／點擊與不可逆警告；fintech 要帳本／轉帳與額外審批）。核心命題：**模型只回答請求、生成語言；其餘一切都是 harness**。

### 2. 空迴圈起手：`harness.ts` 的十行基礎（11:36–17:12）

- 使用 TypeScript（`@anthropic-ai/sdk`）與刻意挑的便宜模型 **Claude Haiku 5.5**（`max_tokens: 16_000`）。
- 初始版本只有一個 `messages` 陣列與 `while (true)`：讀終端輸入、空行跳過、推入陣列、整包送給模型、把**完整的 `response.content`**（含思考與結構化 block，而非只有文字）推回陣列，終端則只印 `block.type === 'text'`。
- 排除現場 Wi-Fi 多次逾時（最後切手機熱點）後，這個極簡迴圈暴露兩個缺口：重啟行程即忘記剛才說過的名字（無狀態持久化）；問 repo 裡的 `package.json` 內容時完全看不到本機檔案。

### 3. 加上 `read_file`：拆出雙層迴圈（17:12–22:16）

- 新增 `tools.ts`（宣告 `read_file` 的名稱、說明、input schema 與 `runTool` 實作）並把模型呼叫抽到 `agent.ts` 的 `runAgent`。
- 架構變成**雙迴圈**：外層 harness loop 負責收使用者新任務；內層 agent loop 持續呼叫模型，只要 `response.stop_reason === 'tool_use'` 就執行工具、把全部結果放進**緊接的一則 `user` 訊息**回傳（每個 `tool_use` 必有一筆對應 `tool_result`，工具失敗也以 `is_error: true` 送回讓模型自行修正），直到 `stop_reason` 不是 `tool_use` 才退出內層、交還控制權給人。
- 結果：agent 連續呼叫 `read_file` 讀完 `harness.ts`、`agent.ts`、`terminal.ts` 後已能正確解釋自己的架構（還主動指出尚未讀 `tools.ts`），但叫它補 `AGENTS.md` 時仍只能給草稿請人手動貼上。

### 4. 五工具註冊表與無護欄實測（22:16–27:33）

- 改以 `coding.ts` 的 tool factory 把名稱、說明、參數 schema 與執行函式收在同一份陣列，`runTool` 用 `tools.find` 依模型生成的名稱分派，找不到就丟錯。
- 配套文章列出 5 個工具：`list_files`、`read_file`、`write_file`、`edit_file`（特別限制**目標舊字串在檔內必須恰好出現一次**才修改，避開模糊取代）、`bash`。
- 開放工具後，agent 不但能自己寫出 `AGENTS.md`，還開始主動提議可執行的動作。接著依觀眾起鬨要它「把整個專案改寫成 Python」，模型先檢查到分支上有未提交變更並提出四個問題，講者回「jsut fo it i odnt care」後，它另開分支改寫、原工作目錄維持 TypeScript，一度讓講者摸不著頭緒——閱讀頁以此提醒要核對 agent 實際寫到哪裡。
- 接著直接示範無護欄風險：叫 agent 刪光除 `.git` 與 `.env` 外的檔案，agent 立刻清空整個專案連同 `node_modules`。

### 5. 加入護欄：`guardrails.ts` 的預算與否決權（27:33–32:37）

- 還原專案後加入兩個獨立護欄：
  1. **Usage budget（每任務從零計數）**：限制每次任務最多 **25 步模型呼叫**、**300,000 tokens**（input 與 output 合計），任一達標即判超支。
  2. **Permission gate（`ASK_FIRST`）**：將 `write_file`、`edit_file`、`bash` 列為需確認工具，執行前在終端詢問使用者。
- **Agent Experience（AX）**：使用者按拒絕時不只是中斷，而是回傳明確錯誤（「The person said no, ask them what to do instead」）進入 `tool_result`。講者重跑刪除指令並拒絕後，模型沒有亂做，而是回報被拒並反問「是你叫我刪的，為何拒絕」。
- **實測落差**：權限閘門順利擋住多次刪除與查詢，但也暴露工具級粒度過粗（連無害的 shell 檢查都得確認）；25 步上限則**沒有乾淨示範出來**——專案雖有 5,052 個檔案，扣掉 `node_modules`（4,926 個）後頂層只有 14 項，且單次回應能批次發多個工具呼叫，加上講者自評 Haiku 5.5 沒有照「逐一讀檔」指示做，現場沒撞到 25 步便跳過。

### 6. Context 管理：截斷、快取與依定價階梯早壓縮（32:37–42:27）

內層迴圈每多跑一輪，歷史訊息就會被整包再送一次。`context.ts` 加入三道控制：

| 機制 | 做法 | 對資訊與成本的影響 |
|---|---|---|
| 工具結果截斷（`fit`） | 單筆結果上限 **12,000 字元**，超出即截斷、回報裁掉字數並附提示 `Ask for a smaller part.` | 避免超大輸出（如整份規範或 lockfile）永久汙染歷史；實測讀 `pnpm-lock.yaml` 時模型因此自行改用 `sed` 分段讀 |
| Prompt caching | 設定 `cache_control: { type: 'ephemeral' }`，系統提示與工具定義置於前綴 | 歷史不失真、僅壓低重算費用；現場 Q&A 釐清**客戶端仍照傳完整訊息陣列，快取比對與重用由 Anthropic 伺服端管理** |
| Server-side compaction | 啟用 Anthropic beta `compact-2026-01-12`／`compact_20260112`，觸發門檻設 **90,000 input tokens** | 以摘要取代舊歷史，會損失細節；選 90K 是經濟考量——講者指 Haiku 5.5 單次 prompt 過 100K 會觸發 **5 倍階梯價** |

- **開關快取現場對照**：要求模型逐檔讀專案並重點讀 `pnpm-lock.yaml`。無快取時從 864 prompt tokens 一路累積到 28,072 tokens、畫面累計花費 `$0.0214`（約 2 美分）；開快取後即使總 token 活動更多，費用仍明顯較低。講者估約省 2–3 倍，但**逐字稿與畫面有出入**：他在比對口述時誤報成「0.08 對 0.2」（少唸一位小數），且閱讀頁指出兩輪模型實際批次讀檔的行為不同，這組對照只能當說明示意，不可當基準倍率。

### 7. Phases：把 subagent 做成一個工具（42:27–45:57）

- **長鏈條崩落論述（逐字稿 vs 閱讀頁關鍵落差）**：講者在逐字稿說自己副業產品的「研究」顯示 120 步長任務在單迴圈成功率約 29%（前一句還說約 25%），拆成 10 個各 12 步的階段子代理、由 lead 彙整後升到 85%。但閱讀頁與配套文章揭示，這其實是 **122 步任務的數學機率預測**：假設每步獨立、成功率 0.99，單迴圈為 $0.99^{122} \approx 0.29$；而分階段版能到約 85%，仰賴**每階段允許重試一次**的復原策略。逐字稿漏提「重試」與「獨立假設」，讓人誤以為是實證實驗數據。（**已被取代（2026-12-18）**：閱讀頁其實把兩者並列——口述是講者副業的 120 項任務對照，配套文章另給一個 122 步的「相關試算」，投影片圖說也寫「In Tejas Kumar's experiment」。兩組是否同一來源無法確認；能確定是試算的只有配套文章那組，口述 29%→85% 仍是講者自報、無法核對的副業數據）**已被取代（2026-12-24）**：口述這組也該當成推算，不是副業實測。本場 repo 的 phases 分支用同樣的 120 步寫明算法：每步成功率 99%，單迴圈完成率 29%，分階段加重試約 85%（[CHANGELOG](https://github.com/TejasQ/harness-workshop/blob/5/CHANGELOG.md)）；配套文章的同組圖表也標「my forecast for Daiku」。兩者都是講者本人的材料，但他沒有公開更正台上「my own research」的說法。
- **程式碼結構（`phases.ts`）**：`run_phase` 只是一個普通工具，內部用**全新的空白 `messages` 陣列**再呼叫一次 `runAgent`。主代理寫自包含簡報派工，子代理把所有中間工具流量留在自己的對話裡，結束只回傳簡短交接筆記（閱讀頁圖說為最多 5 行：完成內容、發現、剩餘事項）給主代理核對後再派下一階段。
- 現場以「計算 `package.json`（19 行）與拼錯檔名的 `pnpm-loick`（自動找到 `pnpm-lock.yaml`，826 行）行數」示範兩段呼叫，仍走同一套 `bash` 核准門。

### 8. 抽換模型（離線 Granite）與抽換領域（雲端瀏覽器）（45:57–52:30）

- **換模型不換 harness**：切斷 Wi-Fi，改透過 [Ollama 的 Anthropic 相容 API](https://docs.ollama.com/api/anthropic-compatibility)（`http://localhost:11434`）接本機 **IBM Granite 4 Tiny**（`granite4:tiny-h`），移除 Claude 專屬的快取與壓縮設定（初跑因忘記切分支遇到 `EHOSTUNREACH`）。切對分支後檔案工具可正常運作，但小模型工具選用明顯較鈍——首次問 `package.json` 只給泛論，追問「讀這個 repo 的檔」才呼叫 `read_file`；要求離線生成 `Beyonce.md` 則從模型權重產出完整檔案寫入磁碟，驗證離線讀寫可行。
- **換領域不換迴圈**：恢復網路，把 `coding.ts` 換成 `browser.ts`（workspace、navigate、read text、extract、act 等工具），其餘迴圈、快取、預算與階段設計幾乎不動。現場要求查詢未來 AI Engineer 活動是否開放 CFP，agent 自行開瀏覽器瀏覽議程頁並回覆未找到開放場次，同時 logger 顯示約 10,000 cached tokens。
- **逐字稿與閱讀頁補充**：逐字稿未點名瀏覽器後端，閱讀頁依配套文章補出該服務為 **Daiku**，權限策略也隨領域改變——送出、付款、刪除前改走使用者手機確認，並提供 `ask_person` 工具讓 agent 釐清影響任務的選擇（如選哪間店或哪個日期）。

### 9. Build vs Buy（Claude Managed Agents）與收尾遠景（52:30–61:19）

- 展示 `managed.ts` 串接 **Claude Managed Agents**（`client.beta`）：把工具定義映射過去、建立 agent／environment／session 並訂閱事件串流。此處有敘述落差：講者口頭將它形容成整個交給對方雲端基礎設施跑，但閱讀頁投影片圖說（53:22、53:42）指出其示範的 tools **仍在本地透過同一道核准閘門執行**（見回查）。
- **自建 vs 外包分界**：
  - **應該自己建（與業務邏輯綁定）**：Tool registry、權限與檢查點、任務階段拆法、依工具輸出特性訂的預算（例：電商網頁 URL 夾帶大量追蹤參數，與寫程式完全不同）。
  - **可以考慮買（基礎設施與問責）**：耐用執行（durable execution，點名 Temporal、Inngest、Restate；配套文章另給 Cloudflare Worker + Durable Object 範例）與託管執行迴圈——處理斷線重連、部署後接續 session，以及「出事時有廠商可追責」。
- **四條收尾建議與預測**：
  1. **換大模型前先縮短鏈條與改 harness**：回引歐洲場用 **GPT-3.5 Turbo** 上 Hacker News 按讚的舊示範，指出加驗證檢查與程式端登入就能讓舊小模型完成任務。
  2. **依定價階梯提早 compact**：別等到百萬 context window 快滿（例如 900K）才壓縮，超過跳價線就已經多付好幾倍。
  3. **不可逆動作前必須交還人確認**（如刪 `.git`、動金流或憑證）。
  4. **產品護城河是領域規則，上線前必須先跑 evals**（指向其 World's Fair 評測工作坊）。
- **遠景猜測**：可靠 harness 搭配 evals 會催生「軟體工廠」（比喻漱口水灌裝產線，人不必逐行讀寫碼），再往上是能決定調用哪個子 harness 或即時造出專用 harness 的 **super harness**（如 ChatGPT 辨識出寫碼需求時自動呼叫 Codex），他推測這會是通往 AGI 的路徑。（講者後來對軟體工廠改觀，見下方「不能直接搬的部分」。）

## 可以搬到個人 Claude Code／Codex 工作流程的做法

1. **不可逆動作交給硬規則與沙箱，並把拒絕訊息寫成給模型看的指引**：對應他的 `ASK_FIRST` 與 AX 思維。在 Claude Code 用 `permissions.deny`＋沙箱、在 Codex 用 `~/.codex/rules/*.rules` 擋住刪除 `.git`、讀 `.env`、force push 等操作；寫攔截 hook 時，不只回 exit code，更要在 stderr 明講「為什麼被拒、該改做什麼」，讓模型能順著回饋改路（具體設定見 [[Claude-Code-放手運行的安全與驗證]]）。
2. **替自製 CLI 腳本與 MCP 工具加上輸出截斷與分段提示**：對應 `fit()` 的 12,000 字元上限。給 agent 用的查詢腳本或 MCP tool 不要把整份 log、lockfile 或完整 HTML 一次傾倒出來；超過門檻時截斷、標註省略字數，並明寫縮小範圍的參數用法（行號區間、grep 篩選、欄位過濾），避免單筆超大輸出拖累後續每輪輸入成本。
3. **別等 context window 爆滿才壓縮，且硬約束不留在對話裡**：即使工具已內建 prompt caching，進入下一個獨立子任務或 token 接近高價階梯前，就主動寫成短檔再開新 session，或提早 `/compact`。同時注意 compaction 會靜默丟棄對話中口頭交代的規範（見 [[AI-自主工作流的實證檢驗]]），必守規則應落在指示檔、deny 規則或 hook。
4. **把長任務拆成「自包含簡報 → 乾淨 subagent → 精簡交接摘要」**：對應 `run_phase`。多階段任務由主對話控全局，子代理只拿當階段必要資訊、不共享雜訊歷史，回傳固定短格式摘要（已完成、發現、剩餘項）並由主對話檢核後再進入下一段。若階段涉及寫檔或外部副作用，須再補上可查證來源與具名狀態（`done`／`partial`／`unknown`），避免只靠純文字交接漏掉半套失敗（見 [[Girish-Konda-把-sub-agent-當分散式系統]]）。
5. **把流程換成便宜模型或本機模型前，先測工具選用而非純問答**：若要透過 Ollama 的 Anthropic 相容 API 接本機模型或降級成便宜雲端模型，先拿 5–10 個真實專案操作（列檔、精準讀檔、單處編輯）測它會不會主動選對工具、參數格式對不對，不要只看文字摘要流暢度。
6. **模型做錯時先檢查工具回饋與步驟長度，再考慮升貴模型**：確認是不是缺驗證步驟、錯誤訊息太模糊、或單輪串了太多依賴步驟；先把驗證與工具介面補齊，往往比單純切大模型更穩也更省。

**不能直接搬的部分與原因**：

- **為日常寫碼從零自建 coding agent harness**：個人開發已有 Claude Code、Codex、pi、OpenCode 等成熟實作（見 [[pi-與-OpenCode-v2-比較]]），手寫空迴圈適合學習原理、打造特殊領域 agent（如瀏覽器／客服）或應對嚴格內網環境，不值得為日常寫碼重造輪子。內網需求也多了不必自寫迴圈的選項：Claude Managed Agents 可以連同 API、agent 迴圈與 session 儲存都[架在自己的機房](https://platform.claude.com/docs/en/managed-agents/self-hosted)，模型呼叫改走 Bedrock、Google Cloud、Microsoft Foundry 或自己的閘道。它要向 Anthropic 申請，伺服器仍須連得到模型端點，部分功能只有託管版才有（官方文件一手、未實測）。
- **把「寫／改／bash 全走手動確認」搬到長跑任務**：工具級逐次彈窗會很快造成審批疲勞，受控實驗顯示真人只抓到約 14% 危險指令（見 [[Claude-Code-放手運行的安全與驗證]]），且擋不到測試腳本內部間接讀金鑰；應改採沙箱＋deny＋指令粒度分級。
- **期待「拆 10 個階段就自動得到 85% 成功率」**：該數字前提是各步獨立且每段可乾淨重試；真實軟體開發各階段強相依，前面架構判斷錯了，後面重試也救不回來。
- **拿 `granite4:tiny-h` 等 1B active 本機小模型承擔複雜寫碼**：見下方回查，其推論啟用參數僅 1B、連現場讀 `package.json` 都需追問，適合受限邊緣或離線驗證，不足以勝任一般重構任務。
- **軟體工廠與 super harness**：屬講者長期願景推測，目前沒有可直接套用的個人工作流。講者在 2026-12-04 已公開修正看法，說自己用來開發 Daiku 的軟體工廠是個錯誤：看板上 70 張「In Progress」票有 65 張停了 10 天以上，卡在提問、狀態與決定都得回到他身上（[原文](https://tej.as/blog/ai-software-factories-were-a-mistake)；單一專案自述，他也說可能是自己的工廠蓋得不好）。他改用的規則可以直接借：同時進行最多 3 件；可逆的決定由 agent 自己做，用一行回報；提問要附選項、建議與被卡住的事；自己用過才算完成。

## 回查結果（2026-12-17）

| 演講說法 | 回查結果 | 依據 |
|---|---|---|
| Claude Haiku 5.5 單次 prompt 超過 100K tokens 價格變 5 倍 | **對得上**：Claude Platform 上 Haiku 5.5 採階梯費率，≤100K 為 input `$0.10/M`、output `$0.50/M`；>100K 跳至 `$0.50/M` 與 `$2.50/M`（皆為 5 倍）。cache read `$0.01/M`、cache write `$0.125/M`；對照 Haiku 4.5 則為單一費率（`$1/$5`）。定價可能變動，引用前回官方定價頁確認 | Anthropic Claude Platform 定價資訊（搜尋核對） |
| Anthropic `compact-2026-01-12`／`compact_20260112` 自動壓縮 API | **對得上**：Messages API beta header `compact-2026-01-12` 與 `context_management.edits` 的 `compact_20260112` 策略皆存在，支援自訂 `input_tokens` 觸發值（預設約 150K），摘要過程會保留 `tool_use`／`tool_result` 配對完整性。2026-12-24 的現況：這種門檻式壓縮仍可用，但官方建議能用就改用[隨需壓縮](https://platform.claude.com/docs/en/build-with-claude/compaction)（beta header `compact-2026-09-04`，支援 Haiku 5.5）。它由你的程式決定何時壓縮，可在背景執行，也能原文保留最近幾輪；門檻式則是在碰到門檻的那次請求裡直接壓。兩種都還是 beta（官方文件一手、未實測） | Anthropic Messages API context management 文件（搜尋核對） |
| 120 步任務單迴圈 29% → 拆 10 階段 85%（口述稱「in my research」） | **口述失真，實為機率模型預測**：配套文章寫的是 122 步任務的數學推算——單步獨立 0.99 成功率下 $0.99^{122} \approx 0.29$；分階段版假設**每階段允許重試一次**才推得約 85%。非現場可核對的實驗統計（**已被取代（2026-12-18）**：閱讀頁其實把兩者並列——口述是講者副業的 120 項任務對照，配套文章另給一個 122 步的「相關試算」，投影片圖說也寫「In Tejas Kumar's experiment」。兩組是否同一來源無法確認；能確定是試算的只有配套文章那組，口述 29%→85% 仍是講者自報、無法核對的副業數據）**已被取代（2026-12-24）**：口述的 120 步數字同樣是推算，講者自己的 repo 寫明由每步 99% 成功率連乘得出 | [harness-workshop 的 phases 分支](https://github.com/TejasQ/harness-workshop/blob/5/CHANGELOG.md)、[How to Build a Coding Agent Harness From an Empty Loop](https://tej.as/blog/how-to-build-a-coding-agent-harness) |
| 原始碼「eventually」上 GitHub；專案名 `diy-harness` | **部分對不上**：公開可查到的分步教學 repo 是 [TejasQ/basically-ai-harness](https://github.com/TejasQ/basically-ai-harness)（同樣一步一分支，但為歐洲場配套，用 OpenRouter／OpenAI SDK＋Playwright）；搜尋 `@TejasQ` 未找到名為 `diy-harness` 的獨立公開 repo，本場程式碼與 Durable Object 範例主要載於 `tej.as` 配套文章。**已被取代（2026-12-24）**：本場程式碼已公開在 [TejasQ/harness-workshop](https://github.com/TejasQ/harness-workshop)（MIT 授權），分支 `0` 到 `8` 一步一支，每支的 `CHANGELOG.md` 附該步的 prompt 與試跑題目，clone 後用 `git diff origin/2 origin/3` 就能看單步改了什麼。Durable Object 範例不在 repo 裡，仍只見於配套文章（已讀原始碼、未實跑） | [TejasQ/basically-ai-harness](https://github.com/TejasQ/basically-ai-harness)、[tej.as 配套文章](https://tej.as/blog/how-to-build-a-coding-agent-harness) |
| IBM Granite 4 Tiny（`granite4:tiny-h`）經 Ollama Anthropic 相容 API 離線跑工具呼叫 | **模型與 API 皆成立，但能力邊界明確**：Apache 2.0 授權、7B 總參數／1B 啟用參數的 Mamba-2＋Transformer 混合 MoE，128K context；官方模型卡自報 IFEval 平均約 81.44%、BFCL v3 約 57.65%、BigCodeBench Pass@1 約 41.06%。Ollama 本地 `http://localhost:11434` 支援 `/v1/messages` 與 tool calling，但 `tool_choice` 控制與託管功能支援不完整 | [ibm-granite/granite-4.0-h-tiny](https://huggingface.co/ibm-granite/granite-4.0-h-tiny)、[Ollama granite4](https://ollama.com/library/granite4)、[Ollama Anthropic Compatibility](https://docs.ollama.com/api/anthropic-compatibility) |
| IBM Bob（逐字稿後段誤辨為 Bot） | **對得上**：IBM 開發的企業級 coding agent，主打合規護欄、人工核准、MCP 與使用分析，符合講者 IBM AI R&D 背景 | 公開產品與講者資料（搜尋核對） |
| 副業雲端認證瀏覽器（閱讀頁稱 Daiku） | **存在，屬講者自家產品**：[Daiku](https://daiku.ai) 為 Tejas Kumar 創辦的雲端瀏覽器 agent 平台，用 passkey 維持登入態不交密碼、預設休眠、相容 Claude Code／Codex／Cursor；演講未明揭其商業專案身分 | [daiku.ai](https://daiku.ai) |
| Claude Managed Agents（`managed.ts`） | **API 成立，但口述簡化了工具執行位置**：官方文件確認為 beta 託管 harness 服務（含託管迴圈、雲端 sandbox、append-only session 日誌，計費含 token＋活躍 session 小時費約 `$0.08/hr`）；**custom tools** 模式會經 SSE event stream 發出 `agent.custom_tool_use` 交由本地審批執行再回傳 `user.custom_tool_result`，與投影片圖說「本地工具＋本地核准閘門」吻合，但講者口頭籠統說成全在對方基礎設施跑 | [Claude Managed Agents overview](https://platform.claude.com/docs/en/managed-agents/overview) |
| 歐洲場 GPT-3.5 Turbo 上 Hacker News 按讚、World's Fair evals 工作坊 | **兩場皆存在**：歐洲場 [Harnesses in AI](https://ai.engineer/talks/C_GG5g38vLU-ai-agent-harnesses)（`C_GG5g38vLU`）確以 verify 步驟＋程式登入讓 GPT-3.5 Turbo 完成固定任務；World's Fair 確有〈Evals in AI: A Deep Dive〉（配套 repo `TejasQ/basically-agent-evals`） | AI Engineer 官網與公開影片資訊（搜尋核對） |
| Durable execution 公司與「Potato on X 說 subagents are bad」 | **部分成立、部分查無確證**：逐字稿「Ingest」為 **Inngest** 辨識誤差，與 Temporal、Restate 皆為真實 durable execution 平台；「Potato on X」查無對應具名帳號或文章（反多 agent 代表來源實為 Cognition 2025 年〈Don't Build Multi-Agents〉） | 搜尋核對，後者未找到一手來源 |

## 證據強度與限制

- **本質是現場教學工作坊，不是實證研究**：程式碼分步演進與架構觀念清楚可驗證，但幾乎沒有受控對照實驗。
- **快取省費與階段成功率兩組核心數字皆不可當嚴謹基準**：快取對照兩輪模型讀檔批次不同、口報費用有小數點口誤；29% → 85% 實為獨立同分佈＋單次重試的機率試算（已被取代（2026-12-18）：口述版為講者自報副業數據，見回查表；**已被取代（2026-12-24）**：口述版也是推算，見回查表），未反映真實軟體任務的步驟相依與錯誤累積。
- **極端小模型範例有挑題偏差**：GPT-3.5 Turbo 上 Hacker News 按讚是單一、目標明確且外部登入已程式化的窄任務；離線 Granite 4 Tiny 僅展示讀單檔與靠權重寫一篇名人傳記，不足以推論小模型加 harness 能普遍取代大模型做真實軟體開發。
- **預算護欄未在現場完成驗證**：25 步上限沒有在 demo 中真正觸發，且 `guardrails.ts` 未涵蓋指令參數級檢查、沙箱隔離或跨 session 持久化。
- **自報與利益衝突**：IBM Granite、IBM Bob 與未在台上點名的 Daiku 都與講者自身工作或副業相關；結尾的「軟體工廠」「super harness 通往 AGI」純屬講者個人預測。

## 與既有頁的關係與張力

- **把 [[Agent-Harness-Engineering-框架綜述]] 具象成教學程式，但存在「過期假設」張力**：綜述頁定義「Agent = Model + Harness」並整理 Anthropic 的 Managed Agents（session／harness／sandbox 三層解耦）；Kumar 用不到數百行 TypeScript 把這些構件現場演了一遍。但綜述頁特別強調 Anthropic 的教訓——「為舊模型缺陷寫進 harness 的機制，模型升級後會變成 dead weight」；Kumar 則強調「靠好 harness 用小模型頂替大模型」，未討論模型世代更迭後的 harness 維護與拆除成本。
- **與 [[Justin-Schroeder-把整個-harness-標準化]] 在「模型可互換性」上正面衝突**：兩人同認可靠性在 harness、且都用 Cloudflare Durable Objects 談持久化，但 Kumar 把「換模型」和「換領域」當成兩個獨立開關，示範直接把 Claude 換成 Granite 4 Tiny；Schroeder 則主張單一 agent 應**連同確切模型、quant 與 provider 釘死**，反對隨意換模型後祈禱。現場 Granite 4 Tiny 沒主動叫 `read_file` 的表現，反而支撐了 Schroeder「換模型必須重過 eval」的立場。
- **與 [[Context-優先與多-agent-的適用邊界]]、[[Girish-Konda-把-sub-agent-當分散式系統]] 的互補與缺口**：Kumar 的 `run_phase` 呼應 [[Context-優先與多-agent-的適用邊界]] 所收的 Anthropic「sub-agent 隔離＋精簡摘要」，但未談該頁整理的 Cognition 寫入衝突警告與 UC Berkeley MAST 失敗實證（多 agent 系統失敗率 41%–86.7%）。更尖銳的對照在 [[Girish-Konda-把-sub-agent-當分散式系統]]：Kumar 讓子代理只回最多 5 行純文字筆記，正是 Konda 批評的「string in, string out」交接——缺乏具名狀態（`partial`／`unknown`）、來源新鮮度、副作用 idempotency 與程式碼層強制檢查。
- **與 [[Claude-Code-放手運行的安全與驗證]]、[[AI-自主工作流的實證檢驗]] 的安全與壓縮交會點**：Kumar 用工具級 `ASK_FIRST` 示範核准，並用 `compact_20260112` 在 90K 壓縮；但 [[Claude-Code-放手運行的安全與驗證]] 指出人工核准漏網率高、工具級權限擋不到子行程間接讀檔、且對話中的安全邊界會被 compaction 壓掉。[[AI-自主工作流的實證檢驗]] 更記錄 preprint 實證（arXiv 2606.22528）：compaction 會靜默丟棄約束，違規率從 0% 升到 30%（最高 59%）。這代表 Kumar 的早壓縮策略雖然省錢，但更需要把所有硬邊界寫進程式碼閘門與沙箱，不能留在對話歷史裡。
- **與 [[Walden-Yan-軟體工廠與給-agent-長期-job]]、[[Diogo-Almeida-助理不等於自動化]] 的方向對照**：Kumar 結尾預言的「軟體工廠」與 Walden Yan 的自駕工廠同向（一個從底層 harness 與 eval 切入，一個從本地測試環境與長期 job 切入）；但 [[Diogo-Almeida-助理不等於自動化]] 提出根本質疑——現有 LLM 為「有人在旁修正的助理」最佳化，距離無人值守的可靠自動化仍有本質斷層。
- **工具與評估層的直接延伸**：Kumar 點名的開源 **pi** 在 [[pi-與-OpenCode-v2-比較]] 有完整對照，是他這套極簡自組哲學最接近的現成工具；他結尾強調的「evals before harness」則可與 [[Ara-Khan-讓-agent-自動爬升-harness-與選題]] 並讀——後者展示了用外層監督 agent 跑 eval 自動修改 harness 的做法與風險。

## 勿引用

- **「120 步單迴圈實測成功率 29%，拆成 10 個 12 步子代理實測提升到 85%」**：配套文章明示這是 122 步任務在「每步獨立 0.99 成功率＋每階段允許重試一次」下的機率推算，不是實驗量測數據。（已被取代（2026-12-18）：配套文章只說是「相關」試算；口述數字是講者自報的副業對照，仍勿當實驗量測引用，理由改為無法核對）**已被取代（2026-12-24）**：勿引用的理由是它本來就是推算，講者的 repo 對 120 步這組也寫明算法，見回查表。
- **「開快取後花費從 $0.2 降到 $0.08」**：終端畫面無快取實為 `$0.0214`（約 2 美分），講者口述漏了一個零，且兩輪讀檔批次不同；省費方向可援引官方定價（cache read 比一般 input 低 90%），不可拿現場數字當實測倍率。
- **「只要 harness 寫得好，GPT-3.5 Turbo 就能做到與 Claude Opus 同品質」**：原示範是單一窄任務（Hacker News 按讚＋程式端接管登入與驗證），不能外推成一般 coding 任務的結論。
- **「`managed.ts` 等於把所有工具與執行都搬到 Anthropic 雲端」**：投影片圖說與官方文件皆顯示 Claude Managed Agents 支援本地 custom tools 經事件串流走本地核准與執行，不限全雲端 sandbox。
- **逐字稿中的 `Bot`、`Ingest`、`Potato on X`**：前兩者為 IBM **Bob** 與 **Inngest** 的語音辨識誤差；後者查無確切來源，引用反對多 agent 立場應改引具名一手來源（如 Cognition 2025 年文）。
