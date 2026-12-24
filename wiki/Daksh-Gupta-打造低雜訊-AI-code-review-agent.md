---
title: Daksh Gupta 打造低雜訊 AI code review agent
description: Greptile 創辦人拆解 PR 審查五層升級：事故回放評測、跨模型互審、living wiki、沙箱端到端實跑與分層模型路由，附一手回查
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/4UtrRVtUN_g-build-ai-code-review-agent
published: 2026-10-26
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
  - testing
  - evaluation
---

# Daksh Gupta 打造低雜訊 AI code review agent

來源：AI Engineer NYC（2026 年 10 月）演講〈How to Build an AI Code Review Agent〉的官方閱讀頁與完整機器逐字稿，落地於 [[AI-Engineer-Gupta-How-To-Build-AI-Code-Review-Agent]]（YouTube ID `4UtrRVtUN_g`，片長約 18 分鐘／18:27，2026-10-26 上架）。另於 2026-12-17 回查 Greptile 官方部落格（[How to Build a Code Review Agent](https://www.greptile.com/blog/how-to-build-a-code-review-agent)、[Model Inversion](https://www.greptile.com/blog/model-inversion)、[Rise of the Overnight Agents](https://www.greptile.com/blog/rise-of-the-overnight-agents)、[How we made LLMs shut up](https://www.greptile.com/blog/make-llms-shut-up)、[Series B](https://www.greptile.com/blog/series-b)、[Introducing TREX](https://www.greptile.com/blog/trex)、[Greptile v5](https://www.greptile.com/blog/greptile-v5)、[Plus & Apex](https://www.greptile.com/blog/introducing-plus-and-apex)）、[Greptile Benchmarks](https://www.greptile.com/benchmarks)、[Pricing](https://www.greptile.com/pricing) 與 [Martian Code Review Bench](https://github.com/withmartian/code-review-benchmark)。閱讀頁為主辦方改寫版，與投影片、逐字稿及 Greptile 一手文章的出入處皆已標明。

**一句話**：一天就能把 coding agent 塞進沙箱接上 PR webhook 跑起來，但這種原型會同時撞上「漏致命 bug、缺跨 repo 脈絡、單次花費 3–25 美元、吹毛求疵把程式碼越改越防禦、重跑每次又冒出新問題」五道牆；要做成低雜訊且可量測的審查器，關鍵不在一直改 prompt，而在歷史事故回放集、跨模型互審、以活維基（living wiki）縮窄檢索範圍、沙箱實跑端到端流程，以及把便宜模型擺在讀檔篩選與前期探索上。

## 講者與立場

Daksh Gupta 是 Greptile 共同創辦人兼執行長（與 Soohoon Choi、Vaishant Kameswaran 於 2023 年創立，Y Combinator W24 梯次）。Greptile 最初做的是大型程式碼庫的索引與 context 檢索，2024 年後轉向全庫感知的 AI code review，並於 2026 年 6 月推出沙箱執行層 [TREX](https://www.greptile.com/blog/trex)；演講同月（2026-10-19）剛宣布由 Menlo Ventures 領投的 **5,000 萬美元 B 輪融資、估值 7.5 億美元**（[Series B 公告](https://www.greptile.com/blog/series-b)）。

立場上，這場是典型的**「教你自己做，順便論證為什麼多數公司買我們比較划算」的 build-vs-buy 廠商演講**。他開場說少數需求過於特殊的公司適合自建，Greptile 甚至免費幫忙以從中學習；但每講到瓶頸（單公司事故樣本不夠大、VM 測試環境難搭需要 forward-deployed engineers、20 個子任務的模型路由需要研究團隊持續調參）都會拉回 Greptile 的規模優勢，結尾也直接推自家產品「相較之下簡直免費」（實際上 Greptile Pro 採 $1/credit 用量計費，見回查）。演講與 Greptile 官網 [build-vs-buy](https://www.greptile.com/build-vs-buy) 與同名改寫文高度對應，所有成效數字皆為**廠商自報**。

## 演講脈絡（依順序）

### 1. 開場定位與三項核心能力（0:12–2:33）

- Greptile 定位為具備全庫 context 的 PR 審查與測試 agent，主要鎖定 AI 產碼引入的 bug、邏輯錯誤與品質問題。
- 規模宣稱：投影片寫「**超過 1%** 的 GitHub PR 每日經過 Greptile」，口述為「**約 1%**」；客戶標誌列出 NVIDIA（舉 CUDA 程式碼庫為例）、Coinbase（錢包程式碼庫）、Scale、Vanta、Decagon 與 **PostHog**（回查顯示 PostHog 後來已撤換 Greptile，見下）。
- 拆出三項他認為客戶最看重、也是自建時該複製的能力：(1) **全庫 context**（索引大型 repo）；(2) **實跑程式碼**（在裝滿依賴的沙箱裡用 computer use 點介面或壓測 API）；(3) **高效率分配推論預算**（依子任務挑對的模型與算力）。

### 2. 一天能建出的原型，與隨之暴露的五個問題（2:33–6:00）

- 基礎架構極簡：租一個沙箱（或自架 **Firecracker**）→ 放進 coding agent（可用 Claude Code／Codex，但他建議採**模型無關**的開源 harness，逐字稿點名 **OpenCode** 或 **Pi**，為後面的 model inversion 鋪路；官方閱讀頁略去 Firecracker、OpenCode 與 Pi）→ 接 GitHub／GitLab PR webhook → 跑 review prompt → 透過 review API 回貼留言，約 5 分鐘回報。
- 原型跑起來後立刻遇到五個問題：
  1. **漏抓致命 bug**：他引一則推文稱「bug 在分形上無窮無盡（fractally infinite）」，有留言不代表防住了會造成事故的缺陷。
  2. **缺跨庫脈絡**：不理解函式庫行為、架構演進方向，或在「2010 年代微服務災難」留下的數千個 repo 之間如何互動。
  3. **推論昂貴**：口述看過內部自建方案單一 PR 花費 **$3–$25**，反覆讀檔默默燒錢（後段投影片改寫 **$2–$20 / run** 且每次 push 都跑，口述又說 **$3–$15–$20**）。
  4. **吹毛求疵（nitpicks）的雙重傷害**：技術上沒錯但過度瑣碎的意見，不只像「放羊的孩子」耗盡人的注意力；更糟的是**下游 coding agent 缺乏分辨力，會把每條 review 留言當成指令照單全收**，把程式庫改得滿是過度防禦、臃腫的程式碼。
  5. **每次重跑都冒出新問題**：對同一個 PR 重跑審查又會抓出一批新意見，讓審查永遠收不了尾。

### 3. 升級一：縮窄 Prompt 與建立歷史事故回放集（6:00–9:00）

- **第一步（lowest hanging fruit）**：別再只寫「請審查這個 PR 並輸出 GitHub API 格式」。改為兩條並行指示：(a) 從公司過去的事故與故障建出高發 bug 類型清單，明確要求鎖定這些類別；(b) 明確定義什麼算 nitpick（例如要求三層防禦檢查、對無關痛癢的錯誤處理挑剔），指示直接跳過。
- **反事實困境（counterfactual problem）**：prompt 微調常讓留言數劇烈波動，但留言變少無法分辨是「雜訊變少」還是「開始漏抓真 bug」。審查器只能證明 bug 存在，無法證明 bug 不存在。
- **致命 bug 極稀少**：投影片以「1,000 個點裡只有 1 個紅點」示意。逐字稿中他先說「約每 1,000 個 PR 才有 1 個致命 bug」，緊接著當場改口成「我的意思是每 1,000 行程式碼有 1 個致命 bug」（兩者差了約兩個數量級，回查其自家資料更接近前者，閱讀頁則把兩個數字都刪掉只留定性描述）。
- **歷史事故 PR 資料集**：整理過往引發線上事故的 PR 清單，每次改 prompt 或模型就重跑回放，確認新版本能不能抓到已知事故；他估計約 **80–90%** 的 bug 會重複過去的錯誤，但 coding agent 也會不斷冒出新失效模式，因此資料集必須持續更新——這也成為他主張單公司樣本量受限、跨公司語料更有優勢的論點。

### 4. 升級二：Model Inversion（跨模型互審）（9:00–11:05）

- 他引自己同年稍早在舊金山 AI Engineer 場的研究，稱 Claude 與 Codex／GPT 因 post-training 差異而有不同錯誤分布。逐字稿口述兩個例子：(a) Claude 產生「one-off errors」（機器辨識誤差，依其部落格原文應為 **off-by-one errors**）的機率約是 GPT 的 **3 倍**；(b) 宣稱「GPT 模型產生 **auth bypass** 的機率顯著高於 Claude」——**此項經回查與他自家 2026-05 部落格數據完全相反**，見回查表與「勿引用」。
- 機制假設：同一模型寫碼與審碼共享相同盲點，因此應採 **model inversion**：Claude Code 寫的 PR 交 GPT 審，Codex／GPT 寫的交 Claude 審。
- **作者模型辨識**：靠 PR／commit 指紋（如 `codex/` 分支前綴、Claude 的 `Co-authored-by` 標註）約可覆蓋 **80%**；剩下手動命名的 **20%** 需要靠開發機遙測、內部工具登記表或啟發式規則補齊。
- 成效宣稱：投影片寫「自家研究中抓 bug 率高約 **~10%**」，口述還進一步推成「不用 model inversion 就有高 10% 的機率出事」（將相對召回率混淆為事故機率）。回查 Greptile 原研究文，實際 P0/P1 recall 差距為 **+2.0 與 +3.2 個百分點**（相對增幅 **+3.3% 與 +6.3%**），兩方向皆未達 10%。

### 5. 升級三：全庫 Context、業務意圖與 Living Wiki（11:05–14:24）

- **反對「`grep` 已解決 context」**：他批純 `grep` 既不精準又極燒錢——coding agent 軌跡裡絕大多數 token 都花在 `grep → file read → cache write`。他甚至口述「去年 GDP 成長有個位數百分點來自推論，等於可觀比例的 GDP 成長都花在 grep、讀檔與寫 cache」（官方閱讀頁略去此宏觀說法；回查顯示 2025 年前三季 AI 相關投資平均貢獻美國實質 GDP 成長約 0.97 個百分點，而且涵蓋設備、軟體、R&D 與資料中心，不只推論）。
- **跨庫流程脈絡**：以「Repo A 的修改經由某服務接到 Repo B 的驗證檢查」為例，光看 diff 無法判斷該執行路徑是否已處於已驗證環境，極易同時出現誤報與漏抓 auth bypass。
- **正確的程式碼仍可能做錯事**：當大家把 Slack 當成 IDE、只丟一兩句話叫 agent 修東西，大量團隊默會知識（tribal knowledge）沒寫進指令。解方分兩路接入：**MCP gateway**（接 Jira／Linear ticket 與 Confluence／Notion 文件，補「意圖與路線圖」）＋ **codebase indexer**（補「系統實作與依賴」）。
- **Living Wiki 作為中介層**：Greptile 用週期性程式碼爬蟲、線上 telemetry／log 與 revert／事故紀錄持續維護一座「公司世界模型」維基，再注入審查沙箱——同時達成「理解業務脈絡」與「導引精準讀檔」兩個目的。他口頭強調目標是「絕不讀任何不必要的檔案」（官方閱讀頁也提醒這是設計目標，非實測保證）。

### 6. 升級四：沙箱端到端自主測試（14:24–16:06）

- 靜態讀 React diff 看不出按鈕在 iPhone 上被遮住或掉出首屏（逐字稿出現 `iPhone Duo` 屬口誤或語音辨識誤差，閱讀頁略去）。
- Greptile 的做法是把客戶整套服務與依賴跑進可設定的虛擬機（對應產品 **TREX**），由 computer-use 瀏覽器 agent 實際點擊並用視覺模型檢查畫面。他稱隨著新一代 GPT 與 Opus 的 computer use 進步，「端到端 QA 幾乎快被解決了」（主觀判斷，未給覆蓋率實據）。
- 兩個硬門檻：(1) **可重現的開發環境／建置腳本**（dev box，他坦言這是導入最棘手的一步，Greptile 得派 forward-deployed engineers 幫客戶配 VM，除非對方像 Stripe 早有成熟 dev box）；(2) **Flow map**（把程式碼區塊對應到登入、結帳等可測試使用者旅程）。

### 7. 升級五：按子任務分層路由與上下文過濾（16:06–18:27）

- 全套加上去後，每次 push 跑一次審查仍需 **$2–$20**（口述 $3–$15–$20）。Gupta 說前沿模型雖仍優於開源模型（差距在縮小），但 Greptile 的推論配比中**前沿模型只佔約 20%**，長尾的探索與讀檔交給便宜小模型。
- 示意拆法：先由 PR diff 規劃審查 → 分三路（小模型找 context、輕量 computer-use 模型測流程、前沿模型做核心 bug 分析與送出審查）→ 彙整提交；實際上 Greptile 拆成 **20 個子任務**並由小型研究團隊持續重評各子任務配對，他估計自建者先把簡單步驟換成小模型就能拿到 **70–80%** 的效益。
- **無評測別亂降級模型**：小模型讓帳單立刻變好看，但捕獲率退步會默默潛伏直到線上出事，因此這步高度依賴前述歷史事故資料集。
- **保護前沿模型 cache**：用便宜模型先篩候選檔案，只把高訊號片段送進前沿模型。逐字稿（17:34）特別點名「理論上可用決策模型，例如 **Jev 或 Decisions API** 來做上下文 rerank，節省最貴也最稀缺的前沿模型 cache」（官方閱讀頁刪去具體產品名）。

## 可以搬到個人 Claude Code／Codex 工作流程的做法

以下拆出個人或小團隊不買 Greptile 也能立刻落地的部分，按投入成本由低到高排列：

1. **把 review prompt 改成「正表＋負表」**：不要只下「幫我 review 這個 PR」。從專案過去踩過的真實坑列一份 5–10 條的高風險清單（例如權限邊界、交易一致性、migration 可逆性），同時把「不需報告的 nitpick」寫死（純命名偏好、過度防禦式 null check、不影響行為的風格建議），避免自己或下游 coding agent 照單全改出過度防禦碼。
2. **固定用異廠模型跑最終 review（手動版 Model Inversion）**：例如日常用 Claude Code 寫碼，開 PR 前改用 Codex（或 OpenCode／Pi 切不同模型商，見 [[pi-與-OpenCode-v2-比較]]）在**全新乾淨 context** 讀 diff 與相關檔案。注意異廠互審有方向性，不是無條件提升，應依自家語種與模型版本實測（見下節張力）。
3. **在 repo 裡維護一份精簡的「架構與流程地圖」（輕量版 Living Wiki＋Flow Map）**：不必架爬蟲系統；在專案內維護一份短文件，記錄「核心子系統入口（如 auth middleware 在哪、誰負責驗權）」「程式碼目錄對應哪些關鍵使用者流程」「過往重大 revert／事故教訓」，並在 review 指示裡要求先讀這張地圖再查檔案，減少盲目 `grep` 讀全庫。
4. **先用小模型或子代理篩檔案，再讓強模型做核心審查**：大型 PR 審查時，先讓輕量 subagent 只讀 diff 與地圖、列出「最多 5–8 個最可能受影響的關聯檔案與行號」，再把精簡後的檔案清單交給主力前沿模型做深度邏輯檢查，避免把整庫無關檔案塞爆主 context。
5. **用 5–10 個過去修過的真實 bug 建本地回放集**：從 git 歷史挑出幾個曾漏網的真實 bug commit（checkout 到修復前版本），每次修改 review skill、更換模型或壓縮 prompt 時，重跑這批案例確認「降雜訊的同時沒有漏抓舊坑」。
6. **把 UI 改動交給本地瀏覽器驗證（輕量版 TREX）**：前提是專案能一條指令起本地 dev server；對前端 PR 要求 agent 開無頭瀏覽器（如 Playwright）在手機與桌面 viewport 實走核心流程並附截圖／錄影，而不是只靠讀 JSX／Vue diff 猜版面正常。

**不能直接搬的部分與原因**：

- **跨數萬公司的數百萬 PR 語料與 20 子任務研究團隊**：屬於 Greptile 的平台規模條件，個人沒有這種資料量，也不需要拆到 20 個子任務。
- **每隊專屬的 embedding clustering 降噪過濾器**（Greptile 舊文真正讓 address rate 跳升的機制）：需要持續累積大量對 review 留言的 👍/👎 或採納標籤，單人或小團隊樣本太少，直接維護明確負表與確定性 lint 更划算。
- **替每個 PR 動態起大型可配置 VM 跑整套微服務**：連 Greptile 自己都承認要靠 FDE 幫客戶配；個人規模應回頭把本地 `docker compose` 與 mock 做好，而非追逐全自動雲端 VM 池。

## 回查結果（2026-12-17）

| 演講說法／數字 | 回查結果 | 依據 |
|---|---|---|
| 每日超過 1%（口述約 1%）GitHub PR 經過 Greptile；客戶含 NVIDIA、Coinbase、PostHog 等 | **規模屬廠商自報；PostHog 標誌已過時**：2026-10-19 Series B 公告同樣自報「>1% GitHub PR」，但列出的代表客戶為 Nvidia、Coinbase、Decagon、Vanta，**已不含 PostHog**；且 PostHog 的 Alex Lebedev 於 2026-12 演講明言已撤換 Greptile 與 CodeRabbit，改用自建 ReviewHog | [Series B 公告](https://www.greptile.com/blog/series-b)、[[Alex-Lebedev-用產品遙測驅動-agent-產出功能]] |
| 「GPT 模型比 Claude 顯著更容易產生 auth bypass」；「Claude 產生 one-off（off-by-one）錯誤是 GPT 的約 3 倍」 | **off-by-one 對得上，auth bypass 完全說反**：Gupta 本人於 2026-05 撰寫的《Rise of the Overnight Agents》（2026-04 資料）表格顯示，對人類基線 per LOC 倍率：**off-by-one** 為 Claude **1.64×** vs Codex **0.55×**（比值 2.98×，吻合）；但 **auth bypass** 是 Claude **1.50×** vs Codex **1.00×**、**IDOR／缺租戶檢查**是 Claude **1.75×** vs Codex **0.88×**，原文結論正是「Claude on tenancy and auth. Codex on config」。同名改寫文也悄悄把例子換成「Claude 引入 n+1 錯誤為 GPT 的兩倍」（1.27× vs 0.64×），刪掉 GPT auth bypass 說法 | [Rise of the Overnight Agents](https://www.greptile.com/blog/rise-of-the-overnight-agents)、[How to Build a Code Review Agent](https://www.greptile.com/blog/how-to-build-a-code-review-agent) |
| Model Inversion 讓抓 bug 率提高約 **~10%**（口述推稱「不用就高 10% 機率出事」） | **口述與投影片皆高於自家原報告**：Greptile 研究員 Rodrigo Caridad 的原實驗（Claude Code 與 Codex 各 500 PR、共約 1,500 筆 ground-truth 高嚴重度評論，LLM-as-a-judge 評 P0/P1 recall）結果為：Claude PR 上 Opus 4.7（同廠）**60.0%** vs GPT 5.5（跨廠）**62.0%**（**+2.0pp／+3.3% 相對**）；Codex PR 上 GPT 5.5（同廠）**50.5%** vs Opus 4.7（跨廠）**53.7%**（**+3.2pp／+6.3% 相對**）。兩邊皆未達 10%；原文明標該功能屬 **experimental**，且實測須額外提示 GPT「每 PR 目標產出 7–10 則評論」才救回其過度保守的 recall | [Models are worse at reviewing their own code](https://www.greptile.com/blog/model-inversion) |
| 「每 1,000 個 PR 有 1 個致命 bug，我的意思是每 1,000 行程式碼有 1 個」 | **當場改口反而不符自家數據**：Greptile《Rise of the Overnight Agents》統計 2026-04 每 **10,000 行合併程式碼**的 P0 標記僅 **0.038–0.145 次**（約每 7 萬至 26 萬行才 1 次，與 1/1,000 LOC 差約百倍）；反之每 **1,000 個合併 PR** 的 revert 數為 **1.19–3.50 次**，反而接近他改口前的「約 1/1,000 PR」 | [Rise of the Overnight Agents](https://www.greptile.com/blog/rise-of-the-overnight-agents) |
| Prompt 優化（指定 bug 類型＋排除 nitpick）是「lowest hanging fruit」 | **與 Greptile 自己先前經驗有落差**：Gupta 於 2024-12 演講改寫文《How we made LLMs shut up》明言，早期 Greptile 留言 79% 為 nitpick、僅 19% 有效；當時實測 **prompting、few-shot 與 LLM-as-a-judge 評分全部失敗**，真正把留言採納率從 19% 拉到 55%+ 的是「依團隊過往 👍/👎 留言做 vector embedding clustering 過濾」。後來 [Greptile v5](https://www.greptile.com/blog/greptile-v5) 改採窄範圍多 agent 假設驗證，自報採納率從 52% 升至 66% | [How we made LLMs shut up](https://www.greptile.com/blog/make-llms-shut-up)、[Greptile v5](https://www.greptile.com/blog/greptile-v5) |
| 「去年 GDP 成長有個位數百分點來自推論，等於可觀比例的 GDP 成長在跑 grep＋讀檔＋寫 cache」 | **過度誇張且混淆口徑**：聖路易聯準會、J.P. Morgan、Goldman Sachs 對 2025–2026 美國實質 GDP 成長的估算顯示，**整體 AI 資本支出與設備軟體投資**（扣減進口晶片後）淨貢獻約 **0.2–0.97 個百分點**（不到 1 個百分點，且是整體 AI capex 而非單純推論）。**已被取代（2026-12-24）**：上面的範圍把兩種口徑混在一起。聖路易聯準會算的是四類相關投資的貢獻，文中未提扣除進口，且含非 AI 的 R&D：2025 年前三季平均 0.97 個百分點，單季為 1.3、1.16、0.48。扣掉進口硬體後，J.P. Morgan 資產管理估過去一年（2026-09 發表）為 0.47 個百分點。講者的說法仍不成立，因為這些是投資金額，不是推論用量；0.2 與 Goldman Sachs 的估算找不到原文，勿引用 | [St. Louis Fed](https://www.stlouisfed.org/on-the-economy/2026/jan/tracking-ai-contribution-gdp-growth)、[J.P. Morgan](https://am.jpmorgan.com/us/en/asset-management/institutional/insights/market-insights/market-updates/on-the-minds-of-investors/how-much-of-the-ai-boom-is-adding-to-us-growth) |
| 自建 PR 審查要 $2–$25，改用 Greptile「相較之下免費（free in comparison）」 | **修辭誇張**：Greptile Starter 僅限 1 位開發者、每月 50 credits 免費；團隊 Pro 方案免席位費但收 **$1／credit**，單次 Base 審查 1 credit（$1）、Plus 3 credits（$3）、Apex 10 credits（$10）、TREX 執行 3 credits（$3）。Base 確實比自建便宜，但 Plus＋TREX（$6）或 Apex（$10）已落入他所說的 $2–$20 區間。**已被取代（2026-12-24）**：(1) 定價頁已沒有每月 50 credits 的 Starter，新用戶只有 100 個 credits、2 週內有效，之後 Pro 每 credit $1，或 Core 每月 $100（限 1 位開發者，最輕量的 Lite 審查不限次數）；各級審查的 credits 不變。(2)「Base 比自建便宜」不再必然成立：Greptile 自己的 [Validation Bench](https://validationbench.com/) 上，直接跑 Codex 的 `codex exec review`（Sol 6.2 high）平均每次 $0.57、recall 67.1%，Greptile v6 Base 是 $1、69.8%，precision 都約 84%。這個成本只算 API token，不含沙箱與維運，但小團隊值得先拿它當基準，再決定要不要付費 | [Greptile Pricing](https://www.greptile.com/pricing)、[Plus & Apex 公告](https://www.greptile.com/blog/introducing-plus-and-apex) |
| 沙箱實跑（TREX）與 Living Wiki（Knowledge Base） | **產品均存在，成效為廠商自報**：[TREX](https://www.greptile.com/blog/trex) 於 2026-06 上線，自報搭配執行層可多抓 **20%** bug（無公開評測細節）；[Knowledge Base](https://www.greptile.com/knowledge-base) 記錄模組、依賴、歷史 revert 與事故並提供 MCP 接入 | [Introducing TREX](https://www.greptile.com/blog/trex)、[Knowledge Base](https://www.greptile.com/knowledge-base) |
| 與競品（CodeRabbit、Cursor Bugbot 等）對比及自家 benchmark 爭議 | **自家 50-PR 評測刻意不計誤報**：[Greptile 2025-07 評測](https://www.greptile.com/benchmarks)（Sentry／Cal.com／Grafana／Keycloak／Discourse 各 10 個 bug PR）宣稱抓 bug 率 Greptile **82%**、Cursor Bugbot **58%**、GitHub Copilot **52%**、CodeRabbit **44%**、Graphite **6%**；但該頁方法論明載「**只計是否抓到原 bug，誤報、風格建議與無關留言不扣分**」。獨立開源基準 [Martian Code Review Bench](https://github.com/withmartian/code-review-benchmark)（沿用同 5 個 repo、50 PR／173 條人工黃金留言＋持續更新的線上 PR 基準）就是針對廠商「自己改考卷」而設，強調必須同時看 precision、recall 與 F-beta；社群與多篇獨立比較普遍指出 Greptile 以全庫檢索換取較高召回率，但在預設設定下較容易偏多留言，與 CodeRabbit、Cursor Bugbot 落在不同的 precision／recall 權衡點。**已被取代（2026-12-24）**：「社群普遍指出」一句沒有來源，Martian 的資料方向相反：和 CodeRabbit 比，Greptile 留言較準、漏得較多；和 Cursor 比則沒有一致的高下。線上版 2026-11-24 至 12-23，Greptile precision 86%／recall 55%，CodeRabbit 73%／66%，Cursor 82%／55%；固定 50 PR 版（測的是較舊的 Greptile v4）依序為 51%／51%、33%／60%、57%／47%。線上版以開發者事後有沒有改來判定，recall 差距會隨月份變動（10 月 Greptile 與 CodeRabbit 只差 1 個百分點） | [Greptile Benchmarks](https://www.greptile.com/benchmarks)、[Martian Code Review Bench](https://github.com/withmartian/code-review-benchmark)、[線上版排行資料](https://app.codereviewbenchmark.com/api/leaderboard?start_date=2026-11-24&end_date=2026-12-23&beta=1) |
| Greptile 的新版本與新基準（演講後，2026-12-23 發布） | **舊的 82% 對 44% 不必再引用**：Greptile 自己也認為 50 個 PR 樣本太小，改推 Validation Bench（168 個 PR、36 個 repo，資料與評分程式公開，同時計 recall 與 precision）。同一榜上，合併多個前沿模型的 v6 recall 為 Base 69.8%、Plus 76.2%、Apex 83.3%，v5 只有 30.5%、43.3%、44.8%；v6 目前只對部分客戶上線，**評估前要先確認帳號跑的是哪一版**。限制：廠商自建自評，尚未查到第三方重現；只選有嚴重 bug 的 PR，量不出一般 PR 的誤報；官方承認 CodeRabbit、Qodo、Copilot、Devin 的結果可能受污染 | [Greptile v6](https://www.greptile.com/blog/greptile-v6)、[Validation Bench](https://github.com/greptileai/validation-bench)、[受測設定](https://github.com/greptileai/validation-bench/blob/main/REVIEWERS.md) |
| 可用 Jev 或 Decisions API 當上下文 reranker（逐字稿 17:34） | **概念提出，未見實測**：Gupta 用字為「In theory」，演講與改寫文皆未表示 Greptile 已上線採用；且本 vault 一手查證顯示 Jev 預設受 32k／64k context 限制、對 prompt injection 敏感，且欠缺與 fine-tuned encoder 的對照。**已被取代（2026-12-24）**：文字分類已有對照，有標註資料時微調仍最準，沒有標註而標籤直白時 Jev 往往夠用；46 個測試集只有 12 個能直接取代，原方法用標註資料訓練的 38 個只取代 4 個。文件重排只測了一組（COVID 文獻，nDCG@10 82.1 對原方法 78.8），沒有測程式碼 context，Gupta 的提議仍無直接證據（單一 preprint，未同儕審查） | [[Jev-與-System-One-模型]]、[arXiv 2611.20191](https://arxiv.org/abs/2611.20191) |

## 證據強度與限制

- **全場量化數據皆為廠商自報，且多處與自家一手報告對不上**：本場既是商業產品的 build-vs-buy 簡報，口頭演講又出現多起重大失真（auth bypass 方向說反、model inversion 的 ~10% 高於原報告的 +3.3%／+6.3% 相對增幅、1/1,000 行程式碼比自家 P0 數據高百倍、GDP 成長歸因過度放大）。演講裡的**工程問題拆解與架構方向**有參考價值，**口頭數字一律不可直接引用**。
- **缺 precision／false-positive 實測對照**：演講花大量篇幅談「吹毛求疵的留言會毀掉程式碼庫」，卻沒交代五層升級各自把誤報率或開發者採納率改了多少；連 Greptile 2025 年公開的 50-PR benchmark 都把誤報排除在計分之外（2026-12-23 的 Validation Bench 才加計 precision，見回查表）。
- **跨模型互審的研究樣本與設計限制**：[Model Inversion 報告](https://www.greptile.com/blog/model-inversion) 的 ground truth 是從既有留言情緒、投票與 git 紀錄拼出、再靠 LLM-as-a-judge 核對，並非雙盲人工標註；且為了讓 GPT 5.5 恢復召回率而人工加上「每 PR 挑 7–10 則」提示，可能同時抬高雜訊，結果也綁定於當時測的 Opus 4.7 與 GPT 5.5。
- **「Living Wiki 不讀任何無關檔案」與「端到端 QA 幾乎解決」屬願景口徑**：演講未提供 living wiki 的更新頻率、過期清理與檢索精準度數據，也未公布 TREX 在真實客戶環境的覆蓋率與 flaky rate。

## 與既有頁的關係與張力

- **與 [[Alex-Lebedev-用產品遙測驅動-agent-產出功能]] 正面交鋒（同一批客戶與不同降噪路線）**：Greptile 投影片仍把 PostHog 列為代表客戶，但 PostHog 實際已撤換 Greptile 與 CodeRabbit、改用內部 ReviewHog。兩邊都認同「拿歷史真實事故 PR 回放評測」（PostHog 用 33 起事故；Greptile 強調跨公司語料），也都維護類似 Karpathy LLM Wiki 的 Markdown 知識庫；分歧在於降噪主力——ReviewHog 靠「審查→獨立驗證→實作」三層沙箱隔離直接丟掉 **>90%** 的 LLM 疑似 bug，Greptile 則靠早期 embedding clustering 過濾、v5 窄範圍假設驗證與 model inversion，兩者皆屬廠商自報。
- **與 [[Brian-Douglas-把糾正存成團隊-review-資料]] 互補並點出通用審查盲點**：Douglas 的親身案例正好是本頁的反面注腳——他不懂 Rust 而 vibe code 出的 PR 在 **Greptile 拿到 5/5 分**，送進人工 review 卻被資深工程師大量 pushback，因為違反了團隊架構決定或重造已有函式庫。Gupta 主張靠接 Jira／Notion 與 living wiki 補齊團隊默會知識；Douglas 則主張默會知識散落在工程師本機終端 session 的口頭 `pushback` 裡，根本不會出現在文件或 GitHub 評論中，必須從 session trace 擷取成 skill 與 eval。
- **與 [[Matt-Pocock-的-PR-瓶頸解法]] 的路線分歧**：Pocock 明言不應把自動 review 完全外包給通用工具（不是太泛而誤報，就是太專而不適用），應先用不花 token 的確定性檢查（lint、型別、深模組測試）攔住問題，AI review 退居第二層、再靠 `retro` 把重複意見固化回確定性規則；Gupta 則主打以跨公司語料與多層 LLM 管線（含沙箱實跑）把 review 外包給專職商業服務。
- **與 [[AI-產碼加速下的-review-瓶頸]] 高度呼應**：該頁指出選型真正判準是 signal-to-noise、廠商自評抓 bug 率互相矛盾不可採信（即點名 Greptile 的 50-PR 評測），本頁一手回查進一步證實該評測方法論確實不扣誤報分。此外，Gupta 預設「AI 寫碼加速 → review 成為瓶頸」，若套用該頁的自我檢驗（已審完卻積壓未部署的變更數），瓶頸在下游部署或決策容量的團隊買再強的 review agent 也解不了約束點。
- **與 [[Multica-與-agent-看板的用法與適用邊界]] 在跨模型互審上有直接張力**：Greptile 的 [Model Inversion](https://www.greptile.com/blog/model-inversion) 主張雙向互審皆能提升高嚴重度 recall（Opus 4.7 與 GPT 5.5 互相優於自審）；但 [[Multica-與-agent-看板的用法與適用邊界]] 記錄的學術實證（arXiv 2607.21656，LiveCodeBench 116 題）測得**方向性不對稱**——Claude 審 Codex 上升（71.6%→89.7%），但 Codex 審 Claude 反而退步（91.4%→82.8%）；同一頁也記 Cognition 主張 Devin Review 的收益來自「乾淨 context」而非換模型商。兩邊任務尺度不同（repo 級 PR vs 競賽題）、模型世代不同，目前證據只支持「把跨模型互審當作值得在自家回放集上 A/B 測試的候選策略」，不應當成無條件成立的通則。
- **與 [[Stephen-Chin-與-Cassandra-Chin-PR-描述要附證據包]] 的模型配置形成對照**：Chin 採「強模型寫描述、便宜模型當 reviewer」，理由是確定性證據圖已把審查縮成機械比對；Gupta 則主張「便宜模型找 context 與篩檔案、前沿模型做核心 bug 分析」，因為開放式抓跨檔邏輯 bug 仍需最強推理力。兩者並不矛盾，共同原則是**把探索與機械核對往便宜層推，前沿模型只花在無法機械化的核心判斷上**。
- **與 [[Walden-Yan-軟體工廠與給-agent-長期-job]] 在測試環境瓶頸上一致**：Yan 指出最難的不是買 agent，而是把整套服務與第三方 mock 塞進每小時從零重建的乾淨 VM 讓 agent 自己測；Gupta 的自主測試章節印證了同一件事——就算有 computer use，可重現的 dev box 仍是最大工程門檻，Greptile 得靠 FDE 幫客戶建環境。
- **與 [[LLM-Wiki-知識管理模式]]、[[Agent-維護知識庫的已知失效模式]] 的關聯與盲點**：Greptile 用週期性爬蟲與事件遙測維護「living wiki」當代理的共享世界模型，是 LLM Wiki 在企業程式碼審查上的商用版本；但演講完全未觸及 [[Agent-維護知識庫的已知失效模式]] 記錄的風險——反覆改寫累積失真（第 1 條）、壓縮丟掉限定條件（第 2 條）、持續固化讓有用記憶退化（第 5 條）與 agent 過度偏愛引用自己寫的檔案（第 6 條）。
- **與 [[Jev-與-System-One-模型]] 接軌**：Gupta 在逐字稿點名理論上可用 Jev／Decisions API 做上下文 rerank；但 [[Jev-與-System-One-模型]] 已查證 Jev 直連預設受 32k／64k context 上限約束（OpenRouter 超約 32KB 自動降級較慢較不準的 long-context 模式）、對抗式內容可拉動判決機率，而現有對照實驗以文字分類為主，文件重排只有一組 COVID 文獻、沒有程式碼（見回查表），導入前須先過複雜度與 state 體積的門檻。

## 勿引用

- **「GPT 模型比 Claude 顯著更容易產生 auth bypass」**：Gupta 現場口誤把自家研究說反，且官方閱讀頁照抄了這句錯誤轉述；依他本人 2026-05 部落格原文，auth bypass 為 Claude 1.50× vs Codex 1.00×、IDOR 為 Claude 1.75× vs Codex 0.88×。
- **「Model Inversion 讓抓 bug 率提高約 10%」或「不用就高 10% 機率出事」**：前者高於 Greptile 自家研究報告的實際差距（P0/P1 recall +2.0pp／+3.2pp，相對增幅 +3.3%／+6.3%），後者把相對召回率增幅誤推為事故機率。
- **「每 1,000 行程式碼就有 1 個致命 bug」**：講者現場從「每 1,000 個 PR」改口而來，與 Greptile 自家統計（每 10,000 行合併程式碼僅 0.038–0.145 次 P0 標記）相差約百倍。
- **「去年 GDP 成長有個位數百分點來自 AI 推論（且大多花在 grep 與讀檔）」**：將整體 AI 資本支出混為推論用量，且誇大貢獻幅度（整體 AI 相關投資在 2025 年前三季平均貢獻約 0.97 個百分點，單季最高 1.3，推論只是其中一部分）。
- **「Greptile 50-PR 評測 82% 對 CodeRabbit 44% 證明 Greptile 全面勝出」**：廠商自評且方法論明載不計誤報與雜訊，不可作為工具選型的決定性依據。
- **「PostHog 目前是 Greptile 的代表客戶」**：投影片標誌已過時；PostHog 於 2026-12 公開說明已撤換 Greptile 改用內部審查系統。
- **「Claude 更容易產生 one-off errors」與「iPhone Duo」**：皆為逐字稿辨識或口述誤差，前者原意為 **off-by-one errors**，後者並非實際 iPhone 機型。
