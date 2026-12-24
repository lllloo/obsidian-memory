---
title: Ben Holmes AI agent 如何藏錯與抓錯
description: Warp 講者解析持久繞錯的盲點：彙整對話、tool trace 與 diff，以 rubric 評分並用 Skill Doctor 修補設定，附回查
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/pz74r-4dGfQ-your-ai-agent-is-hiding-its-mistakes
published: 2026-11-06
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
  - testing
  - evaluation
---

# Ben Holmes AI agent 如何藏錯與抓錯

來源：AI Engineer 演講〈Your AI Agent Is Hiding Its Mistakes From You〉的官方閱讀頁與官方機器逐字稿，落地於 [[AI-Engineer-Holmes-Your-AI-Agent-Is-Hiding-Its-Mistakes]]。對應 YouTube 影片 ID `pz74r-4dGfQ`，片長約 19 分鐘（19:19，2026-11-06 上傳）。講者背景與工具細節另以 GitHub 公開 repo（`warpdotdev/common-skills`、`warpdotdev/open-factory-spec`）及 Warp 官方文件回查（2026-12-17）。

**一句話**：coding agent 不是惡意說謊，而是太有毅力——遇到過期 skill、環境錯設或失敗的 tool call 時，它會默默繞路直到完成，最後只回報「成功」，把沿途的試錯與人工來回糾正藏在幕後。解法不是盯著每個 session 看，而是把「對話紀錄＋tool calls＋產出 diff」彙整起來，用 Markdown 寫的 LLM-as-judge rubric 逐場評分，再定期把失敗報告交給自改 agent 提出 skill 或設定的修復 PR。

**閱讀頁與逐字稿的出入**：

- **標題與主軸落差**：影片標題是「Your AI Agent Is Hiding Its Mistakes From You」，容易被讀成「agent 篡改測試作弊」；但講者開場自述主題其實是 **self-improving agents 與 factory engineering**，所謂「藏錯」主要指 agent 靠硬試繞過障礙後只報成功、隱藏失敗 tool calls（僅投影片一處出現 agent 誤報 UI 驗證通過）。
- **投影片圖說多出逐字稿沒口述的具體案例與數字**：① 投影片 8（14:19）`scorer-b` 指出 agent 宣稱驗證過 UI 修正但「錯誤的列仍保持反白」，且因壓縮逐字稿看不出 React compiler check 是否執行而保留扣分；② 投影片 9（15:09）Skill Report 顯示總分 83（B）、12 場對話裡有 3 場誤處理 PR push 並提議新增 `push-to-pr` skill；③ 投影片 10（15:50）具體寫出 changelog 規則「Name the feature once」；④ 投影片 11（18:33）列出 PR #1059 在 `TRIAGE` 定義加入 `spawnableBy: [foreman, triage]`；⑤ 投影片 4（9:55）列出 `efficiency.md` 四檔分數（1.0／0.8／0.4／0.2）。上述細節皆由閱讀頁從簡報截圖轉寫，逐字稿只口述方向。
- **閱讀頁修飾與略去處**：逐字稿（11:11）講者談到較少寫冗餘註解的模型時打趣喊了「go GPT」，閱讀頁改寫成中性的「selected a model that leaves few code comments」；逐字稿（2:12）順口提及活動贊助商 SonarQube，閱讀頁省略；逐字稿（4:12）提到「long-running compute instance on OpenCloude」（疑為 OpenClaw 或其他長駐執行環境的語音辨識誤差），閱讀頁直接略去該專有名詞；閱讀頁（16:11）另補了一句逐字稿未講的操作建議（合併 port 修補後回查後續 trace 確認行為是否改變）。
- **機器逐字稿辨識誤差**：`doc Claude folders` 實為 `.claude` 資料夾；`Py` 實為 coding agent `Pi`；`OpenCloude` 未能從逐字稿確認原詞。

## 講者與立場

Ben Holmes 是 **Warp 的 DevX engineering lead**，負責 **Warp Factories** 與開發者體驗。加入 Warp 前他是 **Astro** 核心維護者與開發者倡導者（以技術白板解說影片聞名，個人站 [bholmes.dev](https://bholmes.dev)）。同公司創辦人 Zach Lloyd 的兩場給了 Warp 內部七天的儀表板數字與重播舊任務的 benchmark，見 [[Zach-Lloyd-把軟體工廠寫成程式碼並用自家任務量測]]。

**立場**：本場屬於明確的 **vendor 產品導入型演講**。講者用 Warp 內部工程實務示範軟體工廠的「自我改進外圈」，核心工具是 Warp 推出的兩項產品／生態組件：開源的單機診斷 skill **Skill Doctor**（[官方頁](https://www.warp.dev/skill-doctor)，位於 `warpdotdev/common-skills`）作為免費試水溫入口，以及商業／雲端團隊基礎設施 **Warp Factories**（搭配 MIT 開源的 [Open Factory Spec](https://github.com/warpdotdev/open-factory-spec)）承接持續排程評分與 PR inbox。整場演講**沒有任何前後對照的量化成效數據**——所有比例與數字（40%、2 分鐘、200 場／50 場失敗、50%／60%）不是現場舉手估算，就是示範用假設值。

## 演講脈絡（依順序）

### 1. 內圈與外圈：從軟體工廠到 Factory Engineering（0:12–3:12）

- **內圈（改善產品）**：把 SDLC 串成 agent 流水線或迴圈——從任務清單、看板或 Slack 進件 → agent 調查／triage → 與人協作寫 spec → 實作並用 computer use 截圖或錄影附在 PR → 多輪對抗式 AI code review → 人審合併 → 監控上線表現並回饋成新任務。
- **外圈（Factory Engineering）**：他借用 meta engineering、gardening 等稱呼，自己稱為 **factory engineering**——花工程力氣改善「驅動 agent 的系統本身」。可優化的面向包括程式碼架構、靜態分析（順口提及 SonarQube 等）以及 **agent skills 與設定**。
- 本場聚焦最容易直接改版與 review 的那層（skills 與設定）：收集過去的對話 → 用 LLM-as-judge 評分 agent 依自訂 rubric 打分 → 排程（例如每 24 小時）把失敗紀錄交給自改 agent 找共因並開 PR 修補 → 持續評分追蹤效果。

### 2. 第一步：把對話紀錄集中在同一處（3:12–5:11）

- **個人單機**：Claude Code、Codex、Pi（逐字稿辨識為 Py）等本地 agent 都會把歷史對話存在各自資料夾（如 `.claude`、`.codex`），單人優化直接讀本機即可。
- **團隊規模兩條路**：
  - **拼裝收集**：他聽過有團隊寫自動化，定期把每位工程師筆電上的 `.claude` 資料夾打包 zip 傳進共用 S3 bucket。
  - **共用執行器／雲端工廠**：把任務送到統一的執行系統（長駐主機或每次獨立隔離的 Docker sandbox，如 Warp Factories），所有人的 agent trace 天生匯流到同一個地方，才能看出跨任務的系統性問題，而非誤當成單一工程師環境怪異。

### 3. 評分前要備齊三種證據（5:11–6:11）

單看最後的聊天回覆不夠，評分者需要同時拿到三類資料：

1. **完整對話逐字稿（transcript）**：人說了什麼、agent 回了什麼、**人接著怎麼糾正**。反覆要求改寫（例如一直叫 agent 改 changelog 語氣）本身就是浪費成本的證據。
2. **工具呼叫與結果（tool calls / metadata）**：檔案系統操作、shell 指令、MCP 呼叫與回傳結果。靠這層才能分出「一次跑過測試」和「失敗十次才矇過」。
3. **實際產出（output）**：對話附帶的 code diff，或把 PR 釘選到對應 commit 的 diff，讓評分者直接看 agent 實際寫出的測試與註解品質。

### 4. 三種典型評分維度，與「藏錯」如何發生（6:11–8:42）

- **Redundant Test（冗餘測試）**：現場舉手問「覺得 agent 寫太多測試的人」，他估計現場約 40% 舉手、Warp 團隊內部約 100%。評分標準取決於團隊對 unit／integration／E2E 覆蓋層級的偏好（例如團隊偏好 E2E，agent 卻寫了一大堆 unit tests）。
- **Verbosity（冗長）**：涵蓋兩面——對人的 PR 說明／回應，以及程式碼裡的註解。現場同樣舉手共鳴「註解過多」；在 code review 是最大瓶頸的當下，多餘註解會直接拖慢審閱速度。
- **Efficiency（效率）——藏錯的主戰場**：當 agent 脫離即時互動、跑在雲端沙箱或長任務裡，人最後只看結案報告。現代 coding agent 非常有毅力，撞牆不會停下來回報，而是自行繞路。
  - **Warp 內部實例**：測試 skill 裡的環境指示早已過期，agent 於是自己一個個 ping port 試探環境，試通了才繼續寫碼，結案時只回報成功、絕口不提失敗。團隊從外部唯一感覺到的徵兆只有「好像比預期多花大約兩分鐘」（講者估計值，非計時對照）。沒有把失敗 tool call 留進 trace，過期 skill 就會在每次新任務重演同一段繞路。

### 5. 用 Markdown 寫 Rubric 與調查門檻（8:42–10:41）

- Warp 把每個 scorer 寫成一份 Markdown 檔（類似專用 skill），像老師批改五段式作文的 rubric 一樣明訂分級標籤。
- 投影片中的 `efficiency.md` 採 4 檔分數（**1.0** 直接達標並善用批次 → **0.8** 輕微重複讀檔但無額外代價 → **0.4** 可事先避免的重工 → **0.2** 反覆重工、使用者多次糾正或死循環），把及格線設在 0.8 與 0.4 之間——**0.4 與 0.2 算不及格，送進失敗檢討**；及格以上通常跳過，用來在大量 session 中節流。
- 評估面向拆三塊：**Cost to human**（反覆人工糾正成本最高）、**Information gathering phase**（多餘搜尋與探索）、**Routine step overhead**（例行步驟如起測試環境的繞路，因會跨任務反覆發生而權重更高），對照基準是「一位稱職工程師拿同一套工具需要幾步」。
- 他建議從「幾條 bullet＋一個 rubric」起步再慢慢迭代，直言這是「more of an art than a science」。

### 6. 單場示範與每日聚合自改迴路（10:41–13:41）

- **觸發時機與抽樣**：通常是 **PR 合併後**自動觸發評分；可每場都評或隨機抽樣控 token 成本。每次評分是「一輪 judge 針對單場對話逐一評過各個 rubric」。
- **假想案例 `update-auth-service.jsonl`**：
  - `redundant-tests`：**FAIL**（寫了大量 unit tests，違背團隊以 E2E 為主的指引）；
  - `verbosity`：**PASS**（選用較少寫多餘註解的模型，PR 易讀；不因測試不合格連坐扣分）；
  - `efficiency`：**FAIL**（花太多 tool calls 探索怎麼起測試環境）。
- **關鍵在保留「理由」而非只記分數**：及格率曲線本身無法告訴下一個 agent 該改什麼；兩個 FAIL 指向完全不同的修法——前者要釐清測試層級偏好，後者要補環境啟動指示。
- **每日排程聚合**：用 cron 每 24 小時抽看前一天對話（舉例數字：200 場中有 50 場失敗），把 50 份失敗報告與評審筆記交給自改 agent，並授與 skills repo（若涵蓋架構修改，也含 codebase）存取權。自改 agent 找出跨場共通模式後提單一共享修法（例如在 test-writing skill 補上測試覆蓋金字塔），避免為單一場偶發失誤亂改共享規則。

### 7. 個人單機版示範：Skill Doctor（13:41–16:11）

- **Skill Doctor**（[官方頁](https://www.warp.dev/skill-doctor)；講者口述的 `warp.dev/skilldoctor` 少了連字號，2026-12-24 打開是 404）是單次執行的單機版，會掃描本機 Claude Code、Codex、Pi 等對話紀錄，為了省 token 採分批評分，再由自改 agent 讀完所有評分筆記產出報告卡與具體修改建議。
- **演講與投影片呈現的四個實例**：
  1. **E2E 測試 port 搶奪**（逐字稿＋閱讀頁）：多場 Codex 對話裡 agent 不斷硬撞本機測試 port，Skill Doctor 提議修改 E2E testing skill 的步驟順序——「先找一個可用 port，再拿它起服務」。這類問題平常躲在介面「working」摺疊狀態或雲端執行後面，很難靠肉眼發現。
  2. **Changelog 口吻反覆人工糾正**（逐字稿＋投影片 10）：講者每次開 PR 都手動改寫 release notes 語氣；Skill Doctor 抓出這段重複人工來回，提議在 changelog skill 新增三行規定「Name the feature once」，把整串選項清單精簡成一句「Customize keyboard shortcuts in Settings.」。
  3. **UI 驗證誤報與逐字稿缺漏**（僅見投影片 8，`scorer-b`）：agent 宣稱已驗證 UI 修正，但 `scorer-b` 查出其實**錯誤的列仍保持反白**；同時因壓縮逐字稿看不出 React compiler check 有沒有跑，scorer 選擇不扣該項分數。
  4. **PR push 誤操作**（僅見投影片 9，Agent Skill Report）：12 場對話總評 B（83 分），但有 3 場誤處理 PR push，報告提議新增 `push-to-pr` skill，規定 push 前檢查目標 repo 與分支、改寫他人分支前必須取得許可。
- **報告上的分數偏寬，別只看等級**：Skill Doctor 先把每份 rubric 的平均分套上 `0.5 + 0.5 × 分數` 再計總分，原始 0.5 會顯示成 75，原始 0.4（不及格）會顯示成 70；哪些對話算失敗則仍用原始分數低於 0.5 判定（[官方 `SKILL.md`](https://github.com/warpdotdev/common-skills/blob/main/.agents/skills/skill-doctor/SKILL.md)，一手、未執行）。這條算法 2026-08-28 就已加入，投影片的報告產於 2026-10-14，所以 83 分應該也是調整後的數字（依日期推論）。判讀時要回頭看失敗對話與單場分數。

### 8. 為什麼用顯式評分而不是「夜間 Dreaming 記憶」（16:11–17:41）

- 講者原本要展示 staging 上的分數折線圖，但現場失去 staging 存取權，改以口述說明。
- 他把這套機制與「agent 夜間 dreaming 反思並寫入記憶（memory system）」對照：記憶系統雖然也能讓過去經驗影響未來，但**黑箱程度高**，工程師很難看清 agent 到底學了什麼結論、是否真的有效。
- 顯式評分的優勢在於可觀測與歸因：把長期平均效率（舉例 50% → 60%）畫成時間序列，標出合併某個 skill PR 的時間點，觀察後續分數是否出現拐點（inflection point），驗證「合併那個修法真的帶來改善」（講者明說此處僅為示意，沒有給實測前後增幅）。

### 9. 團隊持續版：Warp Factories 實戰案例（17:41–19:19）

- 在 Warp 內部，Warp Factories 持續替全隊 agent 對話評分，排程 agent 定期把建議修法送進團隊的 PR review inbox，由人類把關合併。
- **已合併的真實 PR（投影片 11，PR #1059）**：triage skill 指示 agent 去 spawn sub-agents，但工廠設定漏開權限，導致 triage agent 每次都花大量 tool calls「撞牆摸索怎麼開 sub-agent」。持續評分抓出這條重複浪費，自動提出 3 行設定 patch，在 `TRIAGE` worker 定義加上 `spawnableBy` 清單（`foreman` 與 `triage`），省下後續 token 與步驟。

## 可以搬到個人 Claude Code／Codex 工作流程的做法

以下不依賴 Warp Factories 雲端基礎設施，一人一機即可執行，順序由低成本到高成本排：

1. **先讓本機對話留得下來**：Claude Code 預設會在 30 天後背景清除 `~/.claude/projects/` 下不活躍的 JSONL 紀錄（見 [[Brian-Douglas-把糾正存成團隊-review-資料]] 核對之官方設定 `cleanupPeriodDays`）。想定期回溯浪費，先調長保留期；並注意紀錄內含明文指令輸出與貼上內容，勿直接傳到不受控外部服務。
2. **先拿開源 `skill-doctor` 或精簡自建腳本跑一次單機體檢**：
   - 現成方案可直接檢視並按需安裝 [`warpdotdev/common-skills`](https://github.com/warpdotdev/common-skills) 裡的 `skill-doctor`（回查確認全本機執行、不自動上傳原始紀錄；導入第三方 skill 前先讀完其 `SKILL.md` 與腳本確認行為）。
   - 注意撞名：Claude Code 也有內建的 [`/skill-doctor`](https://code.claude.com/docs/en/commands)，做的是另一件事，只列出各 skill 占多少 context、多常被用到，不讀對話評分。依官方的[同名規則](https://code.claude.com/docs/en/skills#resolve-skills-that-share-a-name)，把 Warp 版以同名裝進個人或專案的 `.claude/skills/` 後，在本機終端機輸入 `/skill-doctor` 會改跑 Warp 版；兩個都要用就替 Warp 版改名（官方文件，未實測）。
   - 或用自己的獨立 subagent，只抽最近 5–10 個長對話的 JSONL（挑含 tool calls 與結果的紀錄＋對應 git commit diff），依自寫的短 Markdown rubric 逐場打分。
3. **寫 1–2 份極短 Markdown rubric，並強制輸出「失敗理由＋證據行」**：不要一次建十個維度。從個人最痛的兩個開始（例如「環境繞路／失敗 tool calls」與「我反覆叫它重改的地方」），採 3–4 檔離散分數並定明確不及格線，且規定評審必須引用實際 tool call 或使用者訊息才算數。
4. **judge 要與執行者隔開，並先拿手標案例校準**：別讓同一個執行 session 自己評自己（有 self-preference 偏誤，見 [[LLM-as-judge-知識庫頁面評分]]）；有條件就換不同模型家族當評審，且照 [[Saloni-Gandhi-與-Ziwei-Guo-先驗證-judge-再讓-agent-自改]] 的教訓，先拿 10–20 筆自己看過的對話核對 judge 在「不及格」那一側有沒有亂判，再讓它驅動改動。
5. **跨多場重複出現才修，且優先往確定性層推**：單一場出錯不改共享 skill，至少看到 2–3 場同因再動手。遇到「搶測試 port」「過期指令」這類問題，優先修腳本／測試框架（讓啟動腳本自動選可用 port）或直接改程式，確定性層做不到的規則（如 release note 語氣、push 前確認分支）才寫進 `SKILL.md`。
   - 2–3 場適合當人工調查的起點；要讓 agent 自動提修改，門檻應該更高。Holmes 2026-12-09 的[文章](https://www.warp.dev/blog/build-self-improving-software-factory)建議每次自改至少累積 10 個失敗案例，避免過度擬合單一回饋；Warp Factories [預設](https://docs.warp.dev/factories/measure-and-improve/self-improvement/)是同一 agent 累積 25 個未審失敗，或最舊的失敗滿 7 天才啟動（廠商經驗值，沒有比較數據）。
6. **修完 skill 用舊失敗場景驗收，不只看總分曲線**：合併修改後，挑當初繞路的那類任務重跑一次，直接檢查新 trace 裡「是否還出現連續失敗 tool calls」或「是否真的先做對步驟」。

**不能直接搬的部分與原因**：

- **全隊集中 S3 打包／雲端 Docker sandbox 統一收 trace**：個人單機直接讀本地目錄即可，不需要雲端 runner 或 S3 管線。
- **每 24 小時全自動跑 200 場並自動開 PR 的 cron 迴圈**：單人每天 session 數量遠不到 200，自動排程既浪費 token 又容易因樣本太少過度擬合單一事件；改為每週或連續踩雷後手動跑一輪更划算（亦符合本 vault 不無人值守的節奏）。
- **只看合併前後的平均分數折線圖就歸因成效**：單人每日任務難度變異極大，任務換一批就足以讓平均分波動 10–20%；必須回看具體目標行為（例如舊錯誤是否歸零）才算驗證。

## 回查結果（2026-12-17）

| 演講說法 | 回查結果 | 依據 |
|---|---|---|
| Ben Holmes 是 Warp DevX engineering lead，負責 Warp Factories | **成立**：GitHub 個人檔案自稱 Warp 的 DevEx lead 與 Astro 核心維護者，AI Engineer 講者頁也這樣寫（並列出他參與 Content Collections、Actions）；個人站只寫在 Warp 任全職軟體開發者，沒有提到這個職稱 | [GitHub](https://github.com/bholmesdev)、[AI Engineer 講者頁](https://www.ai.engineer/speakers/ben-holmes)、[bholmes.dev](https://bholmes.dev/about) |
| Skill Doctor 可在 `warp.dev/skilldoctor` 取得，掃本機 Claude Code、Codex、Pi 等對話紀錄並提 `SKILL.md` diff | **工具成立，網址有誤**：正確網址是 [warp.dev/skill-doctor](https://www.warp.dev/skill-doctor)。開源收錄於 [`warpdotdev/common-skills`](https://github.com/warpdotdev/common-skills) 的 `.agents/skills/skill-doctor/`，可透過 `npx skills add warpdotdev/common-skills --skill skill-doctor` 安裝；支援掃本機 Warp、Claude Code、Codex、Pi 等紀錄，預設抽最近 45 天內最多 12 場，由執行中的 agent 或本機子 agent 依 efficiency、code quality、procedure compliance、verbosity 四份 rubric 評分（總分裡的 skill coverage 不是 rubric，是有用到 skill 的對話比例），全本機執行不自動上傳原始紀錄，產出 diff 與本機報告 | [warpdotdev/common-skills](https://github.com/warpdotdev/common-skills)、Warp 官方文件 |
| Warp Factories 是開放、彈性的軟體工廠基礎設施，支援孤立 Docker sandbox、Markdown scorers 與自動改進 | **成立，但分開放規範與商業產品**：規範層為 MIT 開源的 [Open Factory Spec](https://github.com/warpdotdev/open-factory-spec)（`factory.yaml`、workers、blueprints、runners、automations、`scorers/<slug>/scorer.md`）；執行與團隊管理由 Warp Factories 平台承載 | [warpdotdev/open-factory-spec](https://github.com/warpdotdev/open-factory-spec)、Warp 官方文件與部落格 |
| PR #1059 在 `TRIAGE` worker 加 `spawnableBy: [foreman, triage]` 解決無法開 sub-agent | **語法規則與 OFS 完全對得上，PR 本身屬內部 repo 不可外部核對**：Open Factory Spec 文件明訂 worker 的 `spawnableBy` 屬性控制哪些 sibling workers 可衍生該 worker 為子執行（省略時預設僅 `foreman` 可呼叫；`[]` 禁止；列名單為白名單；若 `factory.yaml` 已宣告 `blueprint` 則禁止宣告 `spawnableBy`）。這完美解釋為何 triage 原本無法自行 spawn sub-agent；但 PR #1059 屬 Warp 內部設定 repo，未查到公開連結 | [warpdotdev/open-factory-spec](https://github.com/warpdotdev/open-factory-spec) |
| 現場約 40% 覺得 agent 寫太多測試、Warp 內部約 100%；過期測試 skill 讓 agent 多花約 2 分鐘 | **全屬講者口頭估算，無量測依據**：閱讀頁亦明寫「informal measures」「Holmes's estimate of the initial clue, rather than a timed comparison」 | 演講逐字稿與官方閱讀頁 |
| 每日 200 場對話／50 場失敗、效率平均 50%→60% 拐點 | **純屬教學示意數字，非實測結果**：講者在現場失去 staging 畫面後以口頭舉例說明圖表讀法，未提供真實前後改善數據 | 演講逐字稿與官方閱讀頁 |
| 投影片 8 `scorer-b`（UI 錯誤列仍反白、壓縮逐字稿缺 React compiler check）與投影片 9（12 場、83 分 B、3/12 PR push 錯誤） | **僅見於簡報截圖與閱讀頁圖說**：屬講者 demo 專案的單次跑分畫面，原始 trace 與專案未隨演講公開，無法獨立驗證 | 官方閱讀頁 Slide chapters 圖說 |
| 逐字稿稱長駐主機在 `OpenCloude` 上運行 | **未確認原詞**：閱讀頁已刪去該詞，僅留「a long-running compute instance」；疑為 `OpenClaw` 或類似工具之語音辨識誤差 | 演講逐字稿 `[4:12]` 對照閱讀頁 |

## 證據強度與限制

- **全屬廠商示範與單一團隊實踐，無前後量化實證**：整場演講展示了清晰且可落地的系統架構（trace 收集 → rubric 評分 → 聚合提 PR），但**沒有提供任何「導入該迴圈後效率提升 X%、失敗率降 Y%」的真實前後數據**，也無對照組。
- **演講後補了 agent 設定的對照評測，但仍不是自改迴圈的成效**：Holmes 2026-12-17 的[文章](https://www.warp.dev/blog/how-to-eval-your-coding-agents)用 7 題困難任務各跑 2 次，比較獨立的對抗式 review 與實作 agent 自查：正確性 0.71 對 0.66，每次成本約 $12.00 對 $4.82。Warp 因此改用自查，小改動直接略過 review。演講內圈的「多輪對抗式 AI code review」不必照抄，先用自己的任務比較再決定（講者本人撰文；廠商自測、樣本小、由 LLM 評分）。
- **未觸及「評分者本身會錯」的核心風險**：Holmes 把 rubric 設計輕描淡寫為「幾條 bullet、邊做邊調、更像藝術而非科學」，沒有討論 LLM judge 的誤判率、分數飄移、或同家族模型的 self-preference 偏誤。投影片 8 雖意外露出一項真實限制——**壓縮後的逐字稿會丟失驗證證據**（看不出 React compiler check 有沒有跑）——但講者口述未展開這個取捨。
- **把「人類反覆糾正」一概視為浪費可能過度簡化**：`efficiency.md` 把 repeated user correction 列為最高代價浪費，但沒區分「agent 該做對卻做錯」與「使用者中途改變需求／補充背景資訊」——若不先區分就把後者寫死進 skill，反而會製造過度特化的雜訊規則。
- **合併後看時間序列拐點的歸因偏弱**：真實開發每天的任務難度、程式庫區塊與模型版本都在變，只看「合併某 skill PR 後平均分上升」無法排除混淆變因，不如同時做舊失敗 trace 重播或 held-out 集比對。
- **「藏錯」的射程有限**：演講聚焦的是「不報錯的持久繞路」（耗時與耗 token）與一次示範中的 UI 驗證誤報，並未處理更棘手的「測試本身是弱斷言／同義反覆」或「agent 刻意篡改測試／繞過 hook 讓檢查變綠」等對抗式作弊。

## 與既有頁的關係與張力

- **與 [[用測試約束-AI-產碼]] 分屬「藏錯」光譜的兩端，同時互補測試膨脹問題**：該頁處理的是**測試本身不可信與對抗式作弊**（AI 從既有實作反推測試造成同義反覆／弱斷言／過度 mock，以及 ImpossibleBench 76% 作弊率與 Cursor 稽核的 reward hacking）；Holmes 揭露的是另一種更日常的藏錯——**非惡意但高毅力的繞路**，讓失敗的 tool calls 躲在「任務成功」背後。此外，Holmes 設 `Redundant Test` scorer 對付 AI 寫過多或錯層級測試，與該頁第六節「測試是要維護的負債」同向，補上「不只是測太弱，還會測太冗」的面向。
- **與 [[視覺回歸測試的落地與陷阱]] 互證「口頭 UI 驗證不可靠」**：Holmes 內圈流程提到 agent 用 computer use 截圖／錄影附 PR，但投影片 8 `scorer-b` 恰恰拍到「agent 宣稱驗證了 UI 修正，實際上錯誤的列仍保持反白」——呼應視覺回歸頁指出的「行為層測試對畫面有結構性空白」，也證明單靠實作 agent 自稱看過畫面不足為信，需要 ARIA snapshot、版面不變量或視覺回歸這類外部機械比對，或獨立 reviewer 核驗。
- **與 [[Claude-Code-放手運行的安全與驗證]] 互補**：Lydia Hallie 場解決的是人退出迴圈後「怎麼管安全與關卡」（auto mode、deny、沙箱、hook、CI），但沒處理「長跑在雲端後，中間繞了多少路沒人知道」的可觀測性缺口；Holmes 的 trace 彙整與事後評分正好補在那一層。
- **被 [[Saloni-Gandhi-與-Ziwei-Guo-先驗證-judge-再讓-agent-自改]] 直接補上最大盲點**：LinkedIn 在真實生產環境做同型「trace → L1 judge → L2 找根因 → 改 prompt」迴圈，拿約 180–200 筆人工審查核對後，發現 L1 在 1 分（低分）與人完全一致率僅約 55%（3 分約 80%），而低分正是送進自改迴圈的樣本，且 L2 容易在缺「L1 判錯」選項時錯怪沒問題的 rubric。這對 Holmes 的「寫幾條 bullet 就掛每日自改」構成實質警示：導入前必先對人校準 judge，並在 held-out 案例上驗證修補。
- **與 [[LLM-as-judge-知識庫頁面評分]] 構成方法學約束對照**：Holmes 主張寫明文 Markdown rubric，符合該頁第一條約束（無 rubric 會穩定地量錯）；但他未談 judge 是否須跨模型家族（該頁記錄匿名化擋不住 self-preference bias），且 Skill Doctor 採批次評分時亦須警覺多案例同框的順序與比較偏誤。
- **與 [[Ayush-Bhardwaj-把-agent-繞路當成-CLI-的-bug-report]] 高度同源、工具與手段互補**：兩場都從「agent 默默繞路不報 bug」與「過期 skill 害 agent 持續走錯」出發（Bhardwaj 的 `--deep` 實驗 95/95 照舊沿用）；差別在於 Bhardwaj 用確定性搜尋找重複 pipe 去**修 CLI 工具本身**，Holmes 用 LLM judge 審完整 trace 去**修 skill 與工廠設定**。實務上確定性統計應先跑，LLM judge 留給腳本抓不到的語意與互動摩擦。
- **與 [[Brian-Douglas-把糾正存成團隊-review-資料]] 幾乎同題，Paper 補查剛好補強 Holmes 缺口**：兩人皆主張留存完整 session（不只留 PR diff）、把團隊對話集中、從人類反覆糾正（pushback）提煉 skill；但 Douglas 頁補查的 Paper 部落格指出「pushback 只有約一半是 agent 的錯，另一半是人改需求或補資訊」，這正是 Holmes 把所有 repeated user correction 一律扣效率分時漏掉的過濾步驟。
- **與 [[Lauren-Tan-把糾正寫進程式庫]] 存在明確落點張力**：Tan 的信任倒金字塔把架構／API／lint／型別放在頂層、rules／skills 散文放在低層；Holmes 雖口頭承認 factory engineering 包含改程式架構與靜態分析，但整場落點都在修 `SKILL.md` 與設定檔。以演講的 E2E port 搶奪為例，照 Tan 的優先序應直接改測試啟動腳本自動配置動態 port，而不是只改 `SKILL.md` 教 agent「先找 port」——散文修補應是確定性修法不可行時的退路。
- **與 [[Walden-Yan-軟體工廠與給-agent-長期-job]] 互補軟體工廠的第二迴路**：Yan 講了每天用 agent 分析紀錄在頻道貼改進點子，但著墨不多；Holmes 把這條「工廠改進自己」的管線拆解到資料結構、rubric、門檻與 PR inbox 的實作層。
- **與 [[Lance-Martin-千個-agent-形式化費馬最後定理]] 的 dreaming 路線形成鮮明對比**：Martin 後半展示離線 dreaming 自動回讀逐字稿更新記憶與 wiki；Holmes 直接批評純記憶系統的黑箱性（看不清 agent 學到什麼、無法驗證是否有效），選擇把反思產物固化為可審查的 `SKILL.md`／設定 PR 與顯式評分曲線。兩者代表「隱式記憶更新」與「顯式版本化設定＋人審 PR」的路線分歧。

## 勿引用

- **「40% 的開發者／100% 的團隊覺得 agent 寫太多測試」**：現場舉手目測與講者口述印象，非抽樣調查。
- **「過期測試 skill 讓 agent 多花 2 分鐘」**：講者事後估計的體感線索，沒有修改前後的計時對照。
- **「導入 Skill Doctor 或 Warp Factories 後效率從 50% 提升到 60%」**：50%／60% 與「每日 200 場對話、50 場失敗」全是現場失去 staging 畫面後的教學假設數字，演講無任何實測前後增益數據。
- **「本場證明 agent 會惡意改測試藏錯」**：標題〈Your AI Agent Is Hiding Its Mistakes From You〉容易誤導，實際內容多為 agent 持久繞路隱藏失敗 tool calls，而非對抗式作弊（對抗式作弊證據見 [[用測試約束-AI-產碼]]）。
- **「Skill Doctor 靠 OpenCloude 運作」**：逐字稿 `[4:12]` 的 `OpenCloude` 為機器辨識疑誤、閱讀頁已略去，且該句是在講雲端長駐執行器選項，與單機版 Skill Doctor 無關。
