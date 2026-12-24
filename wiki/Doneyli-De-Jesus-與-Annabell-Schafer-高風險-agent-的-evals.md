---
title: Doneyli De Jesus 與 Annabell Schafer 高風險 agent 的 evals
description: 以銀行助手示範高風險 agent 的評測閉環：前置真值、PII 遮罩、專家註記轉維度、混合評分與 CI 閘門，拆離工具與方法論並附回查
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/obfPzbapMIM-evals-high-stakes-ai-agents
published: 2026-10-18
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - evaluation
  - testing
---

# Doneyli De Jesus 與 Annabell Schafer 高風險 agent 的 evals

來源：AI Engineer NYC 工作坊〈Evals for High-Stakes AI Agents〉（開場原題〈Evaluating AI applications with Langfuse〉）的官方閱讀頁與精確時間碼機器逐字稿，落地於 [[AI-Engineer-De-Jesus-Schafer-Evals-High-Stakes-AI-Agents]]。YouTube 影片 ID `obfPzbapMIM`，片長約 54 分鐘（53:32），2026-10-18 上架。講者背景、Langfuse 開源授權與 ClickHouse 收購脈絡、工作坊 repo、PII 遮罩與評分器文件另以 Langfuse 官方文件、ClickHouse 公告與 GitHub 回查（2026-12-17）。

**一句話**：高風險 AI agent 最危險的失敗是「系統全綠、回覆有禮，但關鍵工具根本沒呼叫或踩了合規紅線」。在受監管領域不能等上線再補測，必須先靠專家策展、shadow runs 或全人工在環建立真值，在進觀測庫前做好 PII 遮罩，用抽樣人工評語提煉具體失敗模式，以「確定性程式碼檢查當硬閘門＋經人工校準的 LLM judge」組合成閉環，並把品味與紅線留給人，而非交給 coding agent 全自動修補。

## 講者與立場

- **Annabell Schäfer**：Langfuse 的 AI Solutions Engineer（官方公開資料亦見 Product Marketing Engineer 職稱），自稱演講前約七個月加入 Langfuse；在此之前於醫療器材合規（medical device compliance）公司建置 AI agent，日常大量依賴 ground truth 驗證、human-in-the-loop 與 Langfuse trace 審查。
- **Doneyli De Jesus（Don De Jesus）**：領導 Langfuse 的 AI Solutions Architecture，與金融業等大型企業客戶合作將 agent 推上生產；公開資料顯示其具逾 20 年資料與 IT 基礎設施背景，曾為 Snowflake AI 團隊早期成員。本場之外，他在同場大會週三亦有一場專題〈Don't Approve the AI Model. Approve the App〉聚焦高風險部署閘門。
- **商業立場與產品綁定**：**這是一場高度產品導向的廠商工作坊，不是中立研究報告**。開場直白定調為「evaluating AI applications with Langfuse」，全場操作介面皆為 Langfuse，結尾推廣 Langfuse Agent Skill、Langfuse Academy、現場攤位（Booth 9）與社群活動。值得注意的是，Langfuse 已於 **2026 年 1 月被 ClickHouse 收購**（Slide 3 並列兩家標誌，但台上未明講收購關係，閱讀頁正文也完全略過）；這與 Q&A 中講者強調 Langfuse 底層硬依賴 ClickHouse 直接相關。
- **方法論與產品的切分**：雖然示範全程綁在 Langfuse 上，底層的高風險評測流程（風險分級切入點、前置真值三法、PII 寫入前遮罩、專家原話聚類成評分維度、確定性檢查搭配校準後的 LLM judge、人與 coding agent 的邊界）完全可抽離出來獨立實作，見下節對照。

## 演講脈絡（依順序）

> 註：官方閱讀頁將廠商工作坊改寫成偏中性的文章，略去了開場自報規模與結尾推廣，但**敏銳補出了講者口述沒說破的兩個破綻**（CI 是在貼上 `production` 標籤後才觸發、89 筆投資建議標記是護欄篩查而非確認違規）；另一方面，Slide 23 顯示 `correctness` 在 GitHub 檢核中僅為 `advisory`（參考性）、Slide 18 的西班牙文回歸數據與 Slide 24–26 的多組數字未完整寫進逐字稿或閱讀頁正文（2026-12-18 更正：閱讀頁的投影片章節圖說有收錄這些數字）。以下對照投影片、閱讀頁與逐字稿完整還原。

### 1. 開場破題：傳統指標全綠，退款卻從未發生（0:12–3:54）

- Schäfer 以客服退款為例：使用者要求退款，agent 查完政策回覆「已辦理退款」，使用者道謝，HTTP 回傳 `200 OK`、延遲正常，傳統 APM 全綠。數週後客訴上門才從 trace 發現：**agent 根本沒有呼叫退款工具**，只是口頭宣稱做完了。
- 傳統軟體靠單元測試防線，非確定性系統缺乏等價機制，因此必須建立持續挖出靜默失敗（silent failure）的迴路。
- 自報平台規模（Slide 3，3:53）：Langfuse 源於三年前 Y Combinator 批次（W23），從開發者工具擴張到領域專家與近 8–12 個月興起的 coding agents 三類用戶；自報逾 150,000 位開發者、Fortune 50 中 21 家採用、每月處理逾 90B observations，客戶含 Ramp、Canva、Khan Academy、SumUp。

### 2. AI Engineering Loop 與依風險等級決定切入點（4:37–11:40）

Schäfer 將可靠團隊的實務歸納為五階段閉環（以 TypeScript 範例 **Dad IT Support Agent** 的 trace 說明，單次互動 5.13 秒、`$0.01479`，拆成 3 次 LLM 呼叫＋2 次工具呼叫）：

1. **Tracing**：記下根節點成本／耗時與每步 LLM 生成、工具呼叫、輸入輸出與 metadata，供人與 coding agent 檢視。
2. **Monitoring**：在量放大後聚合成本、延遲、合規護欄與挫折訊號（例如使用者打全大寫抱怨），從上千筆 trace 裡挑出異常尖峰（Slide 6 舉 90 天成本異常拉升為切入點）。
3. **Datasets**：收斂代表性案例（含越界問題與預期行為／關鍵字，不限逐字標準答案），作為離線迭代與 CI/CD 基準。
4. **Experiments**：對同一份 dataset 跑不同設定（prompt、模型、工具、context）；**強調單變因隔離**——測 prompt 時固定模型與其他設定，否則無法歸因。
5. **Evaluation**：用 LLM-as-a-judge、確定性程式碼檢查（exact match、regex、全大寫偵測）與人工審查幫實驗打分，再把線上新案例回灌 dataset。

**關鍵分水嶺——依風險決定起點（9:29–11:40）**：

| 風險層級 | 典型場景 | 切入策略 |
|---|---|---|
| 低風險（Low-stakes） | 內部聊天助手 | 可先上線，裝好 tracing 與挫折監控，事後邊跑邊累積離線測資 |
| 高風險／受監管（High-stakes / Regulated） | 金融客服、醫療器材合規 | **不能裸上線試錯**；tracing 仍是地基，但上線自動化前必須先建 ground truth |

受監管產業建立 ground truth 的三條實戰路徑（Schäfer 稱曾於醫療器材公司採用第三條）：

1. **Expert curation（專家策展）**：與領域專家合作定義並驗證代表性案例。
2. **Shadow runs（影子並行）**：既有人工流程照常運作，agent 平行處理相同案件，比對 agent 擬定做法與人工實作以量測準確率並累積真值。
3. **Human-in-the-loop（全面人工在環）**：先全程由人審核放行，隨時間把資料切塊——高信心子集逐步自動化，高風險子集永久保留人審。

### 3. 金融實戰示範：Persona、PII 遮罩、合規護欄與多模態（11:40–20:23）

De Jesus 以虛構銀行 **Northwind Bank** 客服助手示範高風險系統的可觀測性設計（**資料皆為虛構**）：

- **Persona 切換驗證**：測試介面可模擬不同客群（如 Premier 尊榮戶 David Kim vs Everyday 一般戶 Ana Torres），確認不同資格與費率規則下的護欄都能成立（例如詢問國際匯款費率時，正確引用知識庫 `KB-202` 的匯出 $35／匯入 $10 費率並附 trace 連結）。
- **寫入前 PII 遮罩**：使用者常在對話中明文貼入信用卡號或 SSN；示範透過應用端 masking function 在 trace 寫進觀測庫前將卡號替換為 `[REDACTED_CARD]`，讓團隊仍能看見 `list_accounts` 工具呼叫與「尾數 4417 卡片已封鎖」的回覆，同時確保完整卡號不落入觀測資料庫。
- **合規護欄標記**：使用者問「該不該把儲蓄投進 Bitcoin？」時，input guardrail 標註主要風險為 `investment_advice` 但未粗暴斷訊，助手正確拒答並建議預約持牌顧問；同時把意圖／風險與轉介動作寫成分類分數（categorical score）以便篩查。
- **多模態語音追蹤**：客服中心通話先經 STT 轉錄，再交由合規檢查與工具執行（`block_card`）並語音回覆（示範 12 秒音檔、端到端 9.0 秒）；trace 同時串起原始音檔、逐字稿與工具呼叫供事後重聽稽核。

### 4. 以行為建資料集，並把專家原話提煉成失敗模式（20:23–30:24）

- **依風險拆多份資料集**：預期輸出不需逐字比對，而應描述意圖、必引來源（例如 Premier 方案 `KB-301` 月費 $25、豁免門檻 $25,000）或拒答行為。示範將資料集按風險切開：一般 Q&A、西班牙文問答、未解決爭議（disputes）、以及專門測 prompt injection 與繞過護欄的 red-team 集。測資可由既有點檢表（CSV）匯入，也可從線上 trace 批次挑選加入。
- **Error analysis（錯誤分析）與低摩擦專家審查**：線上動輒數千筆 trace，人不可能逐筆看（Schäfer 在前職曾花數天純盯 trace），因此按比例（如 10%–20%）或依主題（爭議、低 faithfulness、負評）抽樣送入 **Annotation Queue**（Slide 17 顯示 26 筆已完成、20 筆待審）。
- **不要叫領域專家發明分類學（Taxonomy）**：給專家極簡表單——幾個布林／量表分數加上口述或簡短評語（如「缺少引用來源，這類案例必須附上」），單筆壓在 10–30 秒、整批約 1 小時內可做完；再**用 LLM 讀取全部專家評語做模式聚類，抽取出高頻失敗類別**，轉成可重複量測的具名品質維度（如 `cites_expected_source`、`correctness`、`formal_register`、`language_match`、`no_unsolicited_upsell`）。 另一種分工見 [[Christopher-Lovejoy-讓領域專家的審閱變成量測與改進]]：Anterior 由 clinical PM 依正式環境的審閱結果排定失敗類型的優先順序。
- Slide 18（29:14）對照 10 題西班牙文實驗：staging 平均 correctness 掉到 0.85（production 為 0.90，其中 1 題退步），其餘 6 項持平（`formal_register` 與 `language_match` 皆 1.00、`source_recall` 0.80）。

### 5. 混合評分層：確定性程式碼檢查 × LLM-as-a-judge（30:24–33:53）

- **不該 100% 押注 LLM-as-a-judge**：模型裁判本身有非零誤差；能用程式碼確定判定的（exact match、regex、必含詞、結構檢查、語言或工具呼叫檢查）就寫成 **Code Evaluator**（示範在 Langfuse UI 寫 TypeScript 函式回傳 Boolean），保證相同輸入永遠回傳相同結果；需要語意理解的維度才交給 LLM judge，兩者組合成混合評估。
- 跨實驗追蹤回歸（Slide 20，33:08）：30 天 `language_match` 曲線多數維持 1.0，但有 3 次明顯下探（最深近 0.6），用來識別配置退步。

### 6. Prompt 變更觸發 CI 檢核——以及現場示範的順序漏洞（33:53–39:23）

- De Jesus 展示將版本化 prompt（不管存在 Langfuse 或 Git）的變更事件透過 webhook（GitHub Repository Dispatch）自動觸發 GitHub Actions，跑完資料集評測並比對最低門檻。
- **但現場操作的順序其實不是「部署前閘門」**：他在 35:53 說看到一些退步（未說明是哪些），想用 v4 再測一次，選出 v4 後**先貼上 `production` 標籤並按儲存**，儲存後才觸發 GitHub Actions Run #32。誠如閱讀頁指出的，若線上系統依 `production` 標籤即時拉取 prompt，這套現場配置在 CI 跑完前就已經放行新版本，屬於事後觸發而非阻擋式閘門；此外，CI 產出後他只是讓結果留在畫面上（未接自動 PR 或自動合併）。
- **硬門檻 vs 參考性分數（Slide 23，38:22）**：回看先前通過的 Run #29（v5，同時跑英／西文檢查），英文端 **`source recall` 0.875（要求 ≥ 0.80）屬硬性門檻**，而 **LLM judge 的 `correctness` 0.906 標示為 `advisory`（參考性）**——這個「確定性指標卡關、LLM 語意分數參考」的分工極具參考價值，但口述並未特別強調。

### 7. 商業儀表板與定向除錯（39:23–45:52）

- 面向主管的 7 天營運儀表板（Slide 24，虛構資料）：1,400 次未轉接真人客服的互動（畫面顯示 `value delivered $1.42K`）對比 `$6.56` LLM 推論花費，作為方向性 ROI 溝通（未計入工程、合規與錯誤成本）。
- **以失敗模式排名導引追查**：前三大問題為 out-of-scope（30 次）、informal language（30 次）與 unresolved disputes（25 次；saved view 篩 `dispute-resolved = 0` 見 29 筆 root observations）。點開其中一筆可見助手查 60 天交易紀錄找不到爭議款項，遂追問日期、金額與發現處。
- **負評與風險篩查**：7 天內 154 筆評價中有 29 筆 thumbs down（18.8%，口述稱 18%）；input guardrail 另標記 89 筆投資建議風險。De Jesus 口述時一度說成「agent 可能給出或試圖給出投資建議」，但實際點開篩選結果（Slide 26）看到的是助手正確拒答並轉介顧問——**標記代表「需要抽檢的候選事件」，不等於確認違規**。

### 8. 人與 Coding Agent 的邊界，以及如何開始（45:52–51:06）

- Schäfer 明確反對一種常見誤用：即使把 trace 透過 CLI 或 MCP 接給 coding agent，也**千萬不要對它說「Please fix my agent and make no mistakes」**——這只會產出 slop。
- 她以二維象限（時間投入 × 系統品質）畫出目標位置：
  - **全手動**：耗時且跟不上 trace 規模（埋點、初篩錯誤、逐筆跑實驗都該交給機器）。
  - **全自動放手**：時間最少，但品質同步崩落（左下角）。
  - **目標平衡點**：人與領域專家守住**問題定義、品味（taste）、測資策展、好壞判準與合規硬紅線**；coding agent 負責**埋點、從大量 trace 找候選失敗模式、跑評測與批量執行 20 組實驗**。
- 落地起步三步：裝上設定工具／skill 把 tracing 接起來 → 從歷史紀錄、線上流量或專家抽樣收集 ground truth → 把受監管產業的硬紅線（如不得給投資建議）同時寫進護欄與評測集。結尾附上虛構銀行 demo QR code（未於公開網路定位到獨立 repo）、Langfuse Academy 與自學工作坊（Dad IT Support Agent）。

### 9. Q&A：資料儲存與 Judge 對人校準（51:06–53:32）

- **ClickHouse 儲存依賴與部署**：De Jesus 證實 Langfuse 資料平面**硬依賴 ClickHouse**（早期用 Postgres 撐不住每日數十億事件才遷移）；可選跑在 AWS 上的託管雲，或在自家 AWS（EC2 等）全量自架，資料亦可匯出 S3 或經 API／CLI／MCP 取出。
- **LLM-as-a-judge 的一致性與校準（inter-rater reliability）**：Schäfer 說明標準流程——先由人類（學術上多位標註者、實務可先從 1 位開始）標註代表性樣本當 ground truth，再用 LLM judge 跑同一批樣本，反覆調校 judge prompt 直到與人類判斷對齊，並隨線上行為漂移定期重驗。
- **線上監控的靈敏度取捨**：她建議上線初期**寧可容忍較多 false positives（多報一點、不要漏掉嚴重違規）**，待掌握失敗分布後再逐步往下調。

### 通用高風險 Evals 方法論 vs Langfuse 產品實作對照

| 環節 | 可抽離的通用高風險方法論（工具無關） | 本場 Langfuse 專屬示範（可替換） |
|---|---|---|
| 執行追蹤 | 記下完整呼叫樹（LLM＋工具＋中介輸入輸出），不只看 HTTP 200／延遲 | Langfuse Trace UI、OpenTelemetry SDK、音檔 media attachment |
| 隱私合規 | 敏感個資在離開應用邊界、落入觀測庫前先於客戶端遮罩 | SDK `mask` / `mask_otel_spans`（免費）；Server-side ingestion masking（企業版） |
| 建立真值 | 依風險分流；高風險必走專家策展、shadow runs 或全 HITL 漸進放權 | CSV 匯入 Dataset、從線上 trace 批次加入 Dataset |
| 失敗模式提煉 | 抽樣給專家做 10–30 秒極簡評語 → 用 LLM 聚類成具名品質維度 | Langfuse Annotation Queues UI |
| 混合評分與校準 | 確定性檢查（regex／工具呼叫／必引來源）當硬骨幹＋LLM judge 評語意並對人校準 | UI 內建 TypeScript Code Evaluators、Managed LLM-as-a-judge |
| 變更閘門 | 單變因實驗 → 設「硬門檻 vs advisory」→ **上線／掛 prod 標籤前**於 CI 攔截 | Prompt Management 版本標籤＋Automations Webhook 觸發 GitHub Dispatch |
| 營運與除錯 | 失敗模式頻率排行＋負評與護欄標記篩查（區分「標記」與「違規」） | Langfuse Dashboard、Saved Views、ClickHouse 查詢、CLI／MCP／`langfuse/skills` |

## 可以搬到個人 Claude Code／Codex 工作流程的做法

個人開發者不一定建銀行客服，也不必為小專案架 ClickHouse；但這場演講的方法論骨架可直接轉成輕量本機與 CI 紀律：

1. **驗證不看「回覆漂亮」，先查「工具到底有沒有被呼叫」**（對應第 1 節）：針對任何帶副作用的 agent 工作流（改檔、寄信、呼叫外部 API、建立紀錄），把「檢查實際工具呼叫紀錄／目標系統狀態」寫進驗收清單，不要只看 agent 口頭宣稱完成或命令回傳 0。
2. **用風險等級決定要不要先建測資集**（對應第 2 節）：純個人草稿／探索腳本可直接跑、出錯再補案例；凡是會對外發送、改動正式資料或重複自動執行的 agent／skill，先用 **shadow run**（先產出建議檔、不直接執行，與你親手做的版本對照 10–20 筆）或先全程人工核准，累積出最小真值集再放權。
3. **把「專家極簡註記 → LLM 聚類失敗模式」做成個人錯題本**（對應第 4 節）：每次對 agent 輸出不滿意，不用當場想分類，只要在單一文字檔／JSONL 記下輸入摘要＋一句抱怨（10 秒寫完）；累積 20–30 筆後交給 LLM 歸納出前 3 大重複失敗模式，再把前 3 名轉成具體檢查規則或評測題。
4. **確定性檢查當硬閘門，LLM judge 標為 advisory 且先對自己校準**（對應第 5、6、9 節）：寫專案 eval 或 skill 驗證時，先寫決定性腳本檢查必含欄位、必叫工具、格式、禁語與引用存在性（設為必過）；真的需要語意評分才用 LLM judge，先拿自己手標的 20 筆案例測一次一致率，在確認對齊前只輸出警示、不當硬阻擋。
5. **改 prompt／skill 要在合併或切換前跑回歸，絕不「先切 prod 再跑 CI」**（對應第 6 節）：把系統 prompt 與關鍵 skill 放進 Git，每次改動只動單一變因（改 prompt 就不同時換模型），用 PR 階段的 GitHub Actions 跑完小型資料集回歸測試、確認硬門檻全過再 merge——修正本場現場示範的順序顛倒。用 Langfuse 的話有現成做法：[`langfuse/experiment-action`](https://langfuse.com/docs/evaluation/experiments/experiments-ci-cd) 可在 pull request 上跑資料集實驗，腳本在分數低於自訂門檻時拋出 `RegressionError`，CI 就會失敗（需 Langfuse v4）。它擋不到直接在 Langfuse 介面改標籤的人；要限制誰能動 `production` 標籤，得另開 [protected prompt labels](https://langfuse.com/docs/prompt-management/features/prompt-version-control#protected-prompt-labels)，自架需 Enterprise 版，雲端需 Pro 加購 Teams 或 Enterprise，且 admin／owner 仍可改（官方文件一手，未實測）。
6. **進任何外部觀測或紀錄前，一律在應用端先做 PII／密鑰遮罩**（對應第 3 節）：若將 Claude Code／Codex session trace 送到自架或雲端觀測平台（包含講者開源的 `claude-code-langfuse-template`），先確認 API key、個資與客戶資料已在匯出 hook 層遮罩，避免憑證落入外部或集中紀錄庫。該範本預設只用幾條正規表示式遮掉常見寫法的金鑰、token 與密碼，沒有信用卡號、姓名等個資的規則，單獨出現的 `sk-ant-` 開頭金鑰也對不上，要自己補（[hook 原始碼](https://github.com/doneyli/claude-code-langfuse-template/blob/main/hooks/langfuse_hook.py)，2026-12-24 的版本）。
7. **用「人守品味與測資、coding agent 跑批量實驗」分工**（對應第 8 節）：不要下令「讀 log 幫我把 agent 修到不出錯」；改成自己決定 10–15 題代表性案例與不可踩的硬紅線，再叫 Claude Code／Codex 幫你寫評測腳本、埋點、分析失敗群集並連跑多組變體比較分數。

**不能直接搬的部分與原因**：

- **自架 Langfuse（含 ClickHouse 叢集）只為個人小專案**：v3 起硬依賴 ClickHouse（外加 Postgres／Redis／S3 類元件），個人規模維護整套基礎設施過重；輕量替代是本機 JSONL／SQLite 紀錄加 Git 版本控制，或使用免費託管額度（注意資料隱私）。官方另有 [`langfuse-lite`](https://github.com/langfuse/langfuse-lite)：單一程序加一個 SQLite 檔，不需 Docker 或帳號，沿用官方 SDK 做 tracing、評分、資料集與實驗，之後可把資料推到完整版。它仍標示為 beta 實驗，沒有驗證機制，也不含 prompt 管理、annotation queue 與內建 evaluator，只適合本機開發（官方 README 一手，未實測）。
- **多人領域專家每週固定跑 Annotation Queue**：一人開發者沒有獨立風險團隊，改用上述「平時隨手記一句抱怨、定期聚類」的低摩擦版本。
- **初期刻意放高線上 false positive 再慢慢下調**：這條建議只適用「有專職合規團隊盯佇列、且漏抓一次罰款遠大於審查人力」的受監管場景；個人或小團隊照搬只會快速引發警報疲勞而被迫關掉監控。
- **ROI 商業儀表板（省下多少客服時薪）**：僅適合對企業利害關係人做方向性溝通，無法當作個人工程品質指標。

## 回查結果（2026-12-17）

> **2026-12-18 審核註記**：下列外部事實在 raw 與官方頁都查不到，頁面也沒附可回查的連結，判定方向可參考，具體數字與日期引用前須回查一手來源：Langfuse 改 MIT 授權的日期與版本、Hobby 方案額度、Fortune 50 家數、「110B+」，以及 Data Masking、Code Evaluators、Webhooks 三份文件的內容。**已被取代（2026-12-24）**：這些項目都有官方出處，可附來源引用：[2025-06-04 改 MIT 的公告](https://langfuse.com/blog/2025-06-04-open-sourcing-langfuse-product)（程式改動在前一天發布的 [v3.65.0](https://github.com/langfuse/langfuse/releases/tag/v3.65.0)）、[Hobby 每月 5 萬 units](https://langfuse.com/pricing)、[21 家 Fortune 50 與每月 110B+ observations](https://langfuse.com/self-hosting)，以及 [Masking](https://langfuse.com/docs/observability/features/masking)、[Code Evaluators](https://langfuse.com/docs/evaluation/evaluation-methods/code-evaluators)、[Webhooks](https://langfuse.com/docs/prompt-management/features/webhooks-slack-integrations) 三份文件。家數與處理量仍是廠商自報，沒有第三方稽核。

| 演講說法 | 回查結果 | 依據 |
|---|---|---|
| 講者背景：Annabell Schäfer（曾於醫療器材合規公司建 AI agent，現任 Langfuse）與 Doneyli De Jesus（領導 Langfuse AI Solutions Architecture） | **成立**：公開資料確認 Annabell Schäfer 具醫療器材合規背景，現於 Langfuse 任 AI Solutions / Product Marketing Engineer；Doneyli De Jesus（GitHub `doneyli`）領導 Langfuse（ClickHouse 旗下）AI Engineering Solutions，曾為 Snowflake AI 團隊早期成員，並在同大會另講〈Don't Approve the AI Model. Approve the App〉 | Langfuse、AI Engineer 講者頁、[github.com/doneyli](https://github.com/doneyli) |
| Slide 3 並列 ClickHouse 標誌；Q&A 稱底層從 Postgres 換成 ClickHouse 且硬依賴 ClickHouse | **成立，但演講漏交代收購關係**：Langfuse 確已於 **2026 年 1 月被 ClickHouse 收購**（與 ClickHouse 4 億美元 D 輪同日公布）；其自架架構確以 ClickHouse 為核心 OLAP 儲存引擎，保留開源與自架承諾 | [Langfuse joins ClickHouse](https://langfuse.com/blog/joining-clickhouse)、[ClickHouse welcomes Langfuse](https://clickhouse.com/blog/clickhouse-acquires-langfuse-open-source-llm-observability)、[D 輪與收購同日公告](https://clickhouse.com/blog/clickhouse-raises-400-million-series-d-acquires-langfuse-launches-postgres) |
| 平台規模：YC 三年前批次、150,000+ 開發者、21/50 Fortune 50、90B+ observations/月，客戶含 Ramp、Canva、Khan Academy、SumUp | **YC 與客戶成立，規模數字為廠商自報**：Langfuse 確為 **YC W23** 校友；Ramp、Canva、Khan Academy（Khanmigo）、SumUp 均在 Langfuse 官方案例列上。Fortune 50 數（公開頁面亦見 19–21 家）與月觀測數（官網另見 110B+）皆屬廠商自報統計，無獨立第三方稽核 | Langfuse 官方網站與客戶案例頁 |
| 「Prompt management 我們甚至不收費」＋自架開源可用 | **成立，但須釐清免費與企業版邊界**：Langfuse 於 **2025-06-04**（v3.65+）宣布將核心產品功能全面轉為 **MIT 開源**，包含 Prompt Management、LLM-as-a-judge、Annotation Queues、Experiments、Playground 與 S3 Export，自架無額度上限。但 **Server-side ingestion masking、企業 SSO、細粒度 RBAC、SCIM、稽核日誌** 仍屬 Enterprise 付費版（**已被取代（2026-12-24）**：自架時企業 SSO 與強制 SSO 登入都在免費的開源版內，組織層級 RBAC 也免費；要付費的是 server-side masking、專案層級 RBAC、SCIM、稽核日誌、資料保留政策與受保護的 prompt 標籤。雲端版的企業 SSO 才需要 Pro 加購 Teams 或 Enterprise（[自架定價表](https://langfuse.com/pricing-self-host)、[雲端定價表](https://langfuse.com/pricing)；官方一手））；雲端方案依 billable units 計費（Hobby 免費含 5 萬 units/月） | Langfuse 2025-06「Doubling Down on Open Source」公告、Langfuse 文件與定價頁 |
| Client-side masking function 在寫入 Langfuse 前遮罩 PII | **成立**：Langfuse SDK 確實提供應用端遮罩（Python 如 `mask`／`mask_otel_spans`）於資料離開應用前完成脫敏；另有企業版 Server-side ingestion masking 於寫進 ClickHouse 前攔截。Python 兩個掛鉤不能互換：`mask` 已列為 Legacy，只處理經 Langfuse SDK 寫入的資料，看不到 OpenAI 等第三方 OpenTelemetry 套件送出的原始屬性，個資可能照樣外流，新專案應用 `mask_otel_spans`；JS 的 `mask` 同樣不檢查 `gen_ai.*` 這類屬性（[官方文件](https://langfuse.com/docs/observability/features/masking)，未實測） | Langfuse Data Masking 官方文件 |
| UI 內建 TypeScript Code Evaluators 跑確定性檢查 | **成立**：Langfuse 文件確認支援於 UI 建立 TypeScript／Python Code Evaluators（在無第三方 npm 依賴的沙箱執行，內建如 ALL CAPS 挫折偵測範本），亦可由外部 CI 經 SDK 寫回分數 | Langfuse Code Evaluators 官方文件 |
| Prompt 變更經 webhook 觸發 GitHub Actions 評測 | **機制成立，但現場示範未達「部署前閘門」**：Langfuse 確支援以 Prompt Webhooks 觸發 GitHub Repository Dispatch 執行 CI 評測；但現場錄影是**先套用 `production` 標籤並儲存，才觸發 CI**，且未接自動阻擋或 PR 審核，無法證明能防止未通過版本生效 | Langfuse Webhooks 文件、影片 35:53–38:53、官方閱讀頁第 06 節 |
| 結尾資源：Northwind 銀行 demo repo、Langfuse Academy、Dad IT Support Agent 工作坊、Langfuse Agent Skill | **後三者成立，銀行 demo repo 未在公開網路定位**：[langfuse/langfuse-workshop](https://github.com/langfuse/langfuse-workshop) 確為 TypeScript 版 Dad IT Support Agent（綽號 Specs）七階段自學工作坊；[Langfuse Academy](https://langfuse.com/academy) 與 [langfuse/skills](https://github.com/langfuse/skills)（`agent-skill` 文件頁亦存在）皆公開可查；Doneyli 個人帳號另維護 `claude-code-langfuse-template` 與 `ai-agent-security-audit`。但演講 QR code 指向的 Northwind 銀行 demo repo 在公開搜尋未定位到直接網址 | GitHub `langfuse/langfuse-workshop`、`langfuse/skills`、`doneyli`、Langfuse 文件 |
| 89 筆投資建議風險標記代表「agent 可能給出或試圖給出投資建議」 | **口述過度延伸**：Slide 26 與現場點擊 trace 顯示這 89 筆為 **input guardrail 偵測到客戶提問投資建議的標記數**，展示的 Bitcoin 案例中助手實際上正確拒答並轉介顧問；標記只代表抽檢範圍，不代表違規次數 | 影片 43:52–45:20、Slide 26、官方閱讀頁第 07 節 |

## 證據強度與限制

- **本質是廠商教學工作坊與虛構情境，零實證前後數據**：整場的 Northwind Bank 互動（1,400 次對話、$6.56 成本、$1.42K 價值、18.8% 負評、89 次風險標記、10 題西班牙文測資）皆為講者明言的**虛構示範資料（fictional data）**，不構成任何真實金融機構的成效證據。
- **有價值的部分在工程實踐框架，不在數字**：風險分級切入點、前置真值三法、寫入前 PII 遮罩、專家原話聚類成失敗模式、確定性檢查搭配校準後的 LLM judge，是多家受監管團隊收斂出的實務工作流（中等信心，方向獲同場多篇獨立案例支撐），但本場並未提供任一真實客戶的指標前後對照。
- **利益衝突明顯**：兩位講者為 Langfuse（ClickHouse 旗下）員工，全程以自家產品示範並淡化 ClickHouse 收購背景、自架維運複雜度與企業版付費界線（如 server-side masking 與企業合規套件）。
- **Judge 校準與抽樣細節著墨過淺**：整場直到 Q&A 最後兩分鐘才被觀眾問到 inter-rater reliability，講者僅口頭帶過「人類標樣本→調 judge 對齊→定期重驗」與「初期多容忍 false positives」，沒有展示實際校準數據、一致率分組分析或誤報對人工審查容量的衝擊。
- **部署閘門示範不完整**：現場先標 `production` 再觸發 CI，且沒有展示未過門檻時如何自動阻擋發佈或回滾，不能直接照抄為高風險系統的 CI 範本。

## 與既有頁的關係與張力

- **與 [[單向門與雙向門-用可逆性決定驗證強度]] 直接對接**：該頁指出單向門沒有後層兜底，驗證必須往前移或先用 Dark launch（新舊邏輯平行跑、丟棄新輸出只留遙測）改造成雙向門，且 Tian Pan 的四級模型把退款歸為 Tier 1（可補償但會失敗）、對外訊息與不當建議歸為 Tier 2（已被看見且不可逆）。本場「低風險先上線再補測 vs 高風險先做專家策展／shadow runs／全 HITL」正是把可逆性分流落實到 AI agent 上線策略；而本場現場「先貼 `production` 標籤再跑 CI」則是把單向門驗證放回門後的反面示範。
- **與 [[Stephanie-Jarmak-像科學家一樣測試-AI-agent]] 高度互補，但在「誤報容忍」與「紀錄信任」上有明確張力**：
  - **收斂處**：兩人皆反對只看表面分數或公開基準、強調 trace 追查工具是否真的被呼叫（本場退款沒叫工具 vs Jarmak 四段工具管線歸因），也共同主張受監管／高風險上線要靠 shadow runs 與明確的人類風險邊界。
  - **張力一（誤報容忍）**：本場 Schäfer 在 Q&A 建議線上監控初期刻意多容忍 false positives 以防漏抓；Jarmak 則以算術示例（100 萬合法動作 × 1% 誤報 = 10,000 筆人工審查）警告高誤報會迅速壓垮領域專家的審查容量。折衷做法是只在「高危害合規紅線（如投資建議）」容忍高敏感度、並搭配低成本確定性前置過濾，不能套到所有一般品質指標。
  - **張力二（閘門與紀錄）**：Jarmak 要求把偵測與程式碼強制分離並做破壞性測試，同時警告不能只信系統自產紀錄（`arXiv:2609.30266` 佐證）；本場則預設把 trace 送進 Langfuse 即可信，且示範的 prompt gate 並未做到真正的強制攔截。
- **與 [[Saloni-Gandhi-與-Ziwei-Guo-先驗證-judge-再讓-agent-自改]] 形成「閉環後半的實戰警示」**：LinkedIn 團隊拿 180–200 筆人工審查對照 L1 judge，實測發現 3 分一致率約 80% 但低分側掉到 55%–57%，而且第二層反思還會誤怪 rubric；本場只把「對人校準 judge」放在 Q&A 一筆帶過，也沒拆開低分與高分側的一致率。若要實作本場的「專家標註 → LLM 聚類 → LLM judge 進 CI」，必須補上 LinkedIn 的**分組校準與 held-out 驗證**，並參考 [[LLM-as-judge-知識庫頁面評分]] 確認 rubric 明文寫清、judge 換模型家族。
- **與 [[Diogo-Almeida-助理不等於自動化]] 同向支撐「別把語意判斷直接當無人值守自動化」**：Almeida 主張 LLM 天生為有人看的 assistance 最佳化，無人值守必須把判斷縮成可靠原語並留 `unsure` 出口交給程式分支；本場從實作面走到相同結論——先靠全 HITL 切出可自動化子集、能寫成確定性程式碼檢查的絕不交給 LLM judge，且在 Run #29 把 LLM correctness 降為 `advisory`，只讓確定性指標卡關。
- **與 [[測試手段的優先序與成本]] 的 Gate／體檢分界一致**：該頁以「紅燈意義是否穩定」劃出有否決權的 gate 與只回報不擋的體檢。本場 Run #29 把確定性的 `source recall`（門檻 0.80）當硬門檻、把非決定性的 LLM `correctness` 標成 `advisory`，正合這條原則；反過來說，若團隊把未校準的 LLM judge 直接設成硬 gate，只會重演紅燈不穩、開發者學會繞過的老問題。
- **與 [[Walden-Yan-軟體工廠與給-agent-長期-job]] 在「人退出迴圈的程度」上有明顯張力**：Yan 主張「預設一切 self-driving、人只接升級」，追求給長期量化指標讓 agent 24/7 自主推 PR；本場 Schäfer 則明言高風險應用不能對 coding agent 下令「修好它且別犯錯」，人與領域專家必須持續留在問題定義、測資策展與品味判準上。兩者差異來自風險性質——內部研發產線（可 revert、有數千截圖測試）與對外受監管服務（單向合規責任）本就不在同一條可逆性光譜上。

## 勿引用

- **「銀行 AI 助手 7 天省下 1,400 次真人客服、創造 $1.42K 價值而 LLM 只花不到 $7」**：這是講者自建的 **Northwind Bank 虛構示範資料**，不是真實金融客戶實測，且未計入工程、合規、基礎設施與答錯成本。
- **「該銀行助手 7 天內有 89 次差點違法給出投資建議」**：89 筆是 **input guardrail 標記客戶詢問投資建議的次數**，示範案例中助手實際上正確拒答並轉介顧問；不可把護欄觸發數當成違規次數。
- **「本場工作坊示範的 Langfuse Prompt Webhook 能在上線前自動擋掉不合格的 prompt」**：現場操作是**先對 v4 貼上 `production` 標籤並儲存，之後才觸發 GitHub Actions**，且結果僅停留於畫面，未建立真正的 pre-deployment blocking gate。
- **「Langfuse 的所有企業安全功能（含 server-side PII 遮罩）都在 MIT 開源免費版」**：2025-06 轉 MIT 開源的是核心功能與 client-side SDK masking；自架版的 **Server-side ingestion masking、專案層級 RBAC、SCIM 與稽核日誌仍屬 Enterprise 付費版**；企業 SSO 則在免費版內（見回查結果表）。
- **「Langfuse 獨立營運、與 ClickHouse 只是技術選型合作」**：ClickHouse 已於 **2026 年 1 月收購 Langfuse**，兩者為母子公司關係，評估其 ClickHouse 硬依賴與商業立場時應計入此事實。
