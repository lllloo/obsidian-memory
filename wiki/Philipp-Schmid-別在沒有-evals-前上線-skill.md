---
title: Philipp Schmid 別在沒有 evals 前上線 skill
description: DeepMind 講者談 skill 分層、寫法與輕量評測，涵蓋負向測試、刪 no-op、regex 斷言與退場消融，附數據與工具回查
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/0vphxNt4wyk-dont-ship-skills-without-evals
published: 2026-07-14
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
  - skill
  - evaluation
---

# Philipp Schmid 別在沒有 evals 前上線 skill

來源：AI Engineer World's Fair 2026 演講〈Don't Ship Skills Without Evals〉的官方閱讀頁與完整機器逐字稿，落地於 [[AI-Engineer-Schmid-Dont-Ship-Skills-Without-Evals]]。對應 YouTube 影片 ID `0vphxNt4wyk`，片長約 22 分鐘（21:45，2026-07-14 上架）。文中提到的數據、基準與工具另以 `philschmid.de` 伴隨文章、Google Developers Blog、`google-gemini/gemini-skills`、SkillsBench 1.1（`arXiv:2602.12670`）、`mattpocock/skills` 與 `agentskills.io` 規格回查（2026-12-17）。

**一句話**：`SKILL.md` 只要寫得順眼就能過人工目測，但沒跑評測就上線，失敗時根本分不出是 skill 寫壞、沒被觸發還是模型能力不足。做法不必大費周章：從 10–20 題含正向與負向案例的真實 prompt 起步，先靠低成本 regex 檢查具體約束、必要時再補 LLM-as-judge，每次改 skill 跑乾淨環境多次重試，最後用「有載入 vs 沒載入」的消融對照決定 skill 該留還是該退場——並永遠保留那份 eval 當回歸防線。 Nick Nisi 的案例是同一種對照：同一任務載入某份 skill 得 77%、不載入得 97%，見 [[Nick-Nisi-刪掉九成五-skill-並用狀態機強制驗證]]（單一任務、講者自述；演講說是答對率，但他的[文章](https://workos.com/blog/writing-my-first-evals)裡同樣數字的例子是單一輸出的加權總分，兩者是同一例屬推論）。

**閱讀頁與逐字稿的出入**：

- **官方閱讀頁漏掉整整一節（04 直接跳 06）**：正文編號從 `04`（9:03）直接跳至 `06`（14:32），完全略過 `12:21–14:31` 的 **Gemini Interactions API skill 案例研究**（117 題評測集、JSON 測試結構與 Gemini CLI 腳本），只剩頂部 Slide 15 圖說與文末逐字稿保留該段。（**已被取代（2026-12-18）**：現行官方閱讀頁有第 05 節（12:35），是本 vault 的 raw 落地時漏抓，不是官方漏節）（2026-12-24 補：該節全文已補存於 [[AI-Engineer-Schmid-Dont-Ship-Skills-Without-Evals-Supplement]]，標題為「A small harness for a newly released API」）
- **投影片圖說多出逐字稿沒口述的關鍵數字**：① Slide 1 的 `+35.2% skill lift`（標題示意指令）；② Slide 2 的 `47k+ unique skills across 6,300 repos`（逐字稿口述成 `over 50,000 skills from GitHub`，閱讀頁正文跟著寫 50,000 卻連到實際採 201 萬筆快照的 SkillsBench 1.1）；③ Slide 5 的 `200–500-line` 與 `above 1,000 lines` 表格；④ Slide 7 的「只改 description 就修掉 7 個失敗裡的 5 個」（實出自講者 3 月部落格的 ~20 題原型，而非 117 題）；⑤ Slide 14 的對照卡（`94% vs 32%` 與 `96% vs 95%`）；⑥ Slide 15 的 `6.8–28.2% → 89.7–96.6%`（逐字稿只口述 `almost 90%`）。
- **閱讀頁自行補寫範例碼**：閱讀頁第 `06` 節給出 `evaluate_case(case, output, skill_read)` 的 `required`/`forbidden` 字典範例，將觸發檢查與輸出檢查寫在同一個函式裡；實際上講者在 Slide 16 與 `philschmid.de/testing-skills` 使用的是 `CHECK_REGISTRY` 對應具名函式的架構，未在該函式檢查 `skill_read`（觸發追蹤出現在 DeepMind 內部腳本驗證器段落）。
- **機器逐字稿辨識誤差**：`[18:20]` 的 `create outcomes, not paths` 實為 **grade outcomes, not paths**；`[19:41]` 的 `create your eval` 實為 **graduate your evals**（對應 Slide 17 與部落格第 9 條）；`[20:36]` 的 `writing create skills, from Matt` 實為 Matt Pocock 的 **`writing-great-skills`**（現已收編更名為 `writing-for-agents`）。此外，逐字稿建議每題跑 **3–6 次**（`[18:59]`），而講者兩篇部落格寫的是 **3–5 次**。

## 講者與立場

Philipp Schmid 為 Google DeepMind 成員（在 `developers.googleblog.com` 署名為 Developer Relations Engineer，稍後於 2026 年 11 月場次 [[Philipp-Schmid-刪掉九成-harness-反而更好]] 署名為 Member of the Technical Staff），常駐德國，主要負責 Gemini API 與 agent 生態。他在演講前數月已在個人站發表兩篇對應全文：[Practical Guide to Evaluating and Testing Agent Skills](https://www.philschmid.de/testing-skills)（2026-03-04）與 [8 Tips for Writing Agent Skills](https://www.philschmid.de/agent-skills-tips)（2026-04-13），並與 Mark McDonald 在 Google Developers Blog 發表 [Closing the knowledge gap with agent skills](https://developers.googleblog.com/closing-the-knowledge-gap-with-agent-skills/)（2026-03-25）——本場演講實質上是這三篇文章加上 SkillsBench 1.1（2026-06-16）與 Matt Pocock 的 no-op 刪減法的整合總結。

**立場與商業脈絡**：雖未在現場強力推銷付費方案，但案例研究全程圍繞 Google 自家的 **Gemini Interactions API**、**Gemini CLI** 與 **Gemini 3／3.1** 模型，且結尾提及的 DeepMind 內部評測系統未開源，117 題評測集與驗證腳本亦未隨 `google-gemini/gemini-skills` 釋出。此外，演講大量引用的 **SkillsBench 1.1** 在官方發布文致謝名單中明確列有 **Google DeepMind** 的支援。整體方法論通用、不綁定 Gemini，但具體成效數字全為第一方自報或具間接關聯。

## 演講脈絡（依順序）

### 1. 所有人都在用 skill，幾乎沒人在測（0:00–2:27）

- 現場舉手調查：幾乎人人都用 coding agent 與 skill，但替 skill 寫 eval 的手寥寥無幾。
- **問題核心**：agent 本質非決定性（non-deterministic），靠幾次人工「vibe check」上線後，一旦失敗根本無從歸因——是 skill 寫壞、agent 沒觸發到 skill，還是任務本身超出模型能力。
- **兩類 agent 的可靠性門檻不同**：
  - **我們自己用的 agent**（Antigravity、Cursor、Claude Code）：工程師知道有哪些 skill，看到沒觸發就立刻打斷、重下 prompt 或改用 slash command 手動叫出來。
  - **我們做給客戶用的 agent**：終端使用者根本不知道後端有個「退款 skill」，只會用簡短自然語言求助；沒觸發就可能直接流失。因此客戶端 agent 的路由與自動評測門檻高得多，也是本場評測討論的重心。

### 2. Skill 的三層漸進揭露與兩種壽命（2:27–5:38）

- **漸進揭露（progressive disclosure）三層結構**：

| 層級 | 內容 | 何時進 context |
|---|---|---|
| 探索層（Discovery） | YAML frontmatter 的 `name` 與 `description` | **每輪模型呼叫都常駐**（講者舉例約 100–200 tokens） |
| 指示層（Instructions） | `SKILL.md` 正文 | 模型決定讀取該 skill 時載入 |
| 支援層（References） | `references/`、`scripts/`、`assets/` | 依任務需要按需讀取 |

- **按壽命分兩種 skill**：
  - **Capability skills（能力型）**：補模型還做不穩的事（例如追 log、寫 React app、用新發布的 API）。屬**暫時性**資產，隨基礎模型進步可以退場，靠 evals 判斷何時該刪。
  - **Preference skills（偏好型）**：編碼團隊專屬流程、風格慣例或公司內部規則。模型不會從公開訓練資料學會這些私有偏好，屬**長期性**資產，靠 evals 防止改動或換模型時退化。
- **引述 SkillsBench 1.1 佐證兩件事**：
  1. 精選 skill 確實有效：口述平均提升約 15%（SkillsBench 1.1 原文精確值為 87 題、18 組配置下由 33.9% 升至 50.5%，+16.6 個百分點）。
  2. AI 自生與過長 skill 反效果：讓模型自己生 skill、人略看就收下，在 SkillsBench 的三組實驗裡全數低於「不載入 skill」基準；講者據此建議 `SKILL.md` 壓在 **500 行以內**，細節拆進 `references/`（回查見下節對長度定義與實驗條件的釐清）。

### 3. 寫好 skill 的八個要點（5:38–12:21）

講者先區分 **model-invoked（模型依描述自動觸發）** 與 **user-invoked（使用者顯式呼叫）**，提醒大家低估了 user-invoked 的價值：像開 PR、staging 文件這類開發者熟悉的工作流，改用顯式呼叫可避免平白把規則塞進常駐 context；但面向客戶的 agent 沒有顯式呼叫，必須靠以下八點做好 model-invoked skill：

1. **把 `description` 當路由邏輯寫（Nail the Description）**：通常就一兩句話，要講清「做什麼（what／why）、何時用（when）、怎麼用（how）」。太模糊會漏觸發，太寬泛會亂觸發。投影片註記「單改 description 就修掉 7 個失敗裡的 5 個」。
2. **寫直接指令，不寫散文科普（Directives over Essays）**：不要寫被動說明（「建議在多輪對話使用 Interactions API，因為它會管理 session 狀態」），改寫成明確條件指令（「開發對話應用時，務必使用 Interactions API」），並在必要時附上理由幫助模型泛化邊界案例。
3. **保持精簡與分層（Keep It Lean）**：frontmatter 每一輪都要付費；多雲部署（AWS／GCP／Azure）這類分支指引不要全塞進 `SKILL.md`，而是各放一份獨立 reference 檔，讓模型依上下文只讀需要的那一份。
4. **給對自由度（Set the Right Level of Freedom）**：別在 skill 裡寫死「第一步讀檔、第二步改 port、第三步重部署」。如果步驟永遠完全一致，**該寫成腳本而不是寫成 skill**，叫模型呼叫腳本即可；需要判斷的場景則描述目標與約束（例如改完設定要能解析、開 PR 前先跑測試），把路徑留給模型。
5. **別漏掉負向邊界（Don't Skip Negative Cases）**：寫清「什麼情況**不要**觸發」（例如只用於 React 元件或 Tailwind CSS，不要寬寫「web 開發」害 Angular 任務也載入），並在評測集納入對應負向案例追蹤誤觸發率。
6. **邊寫邊測，從 10–20 題真實 prompt 起步（Test Early）**：典型配比是 5 題應觸發的 happy path、5 題不應觸發的相近負向案例，加上 5 題歷史踩雷或線上真實 trace；之後每個使用者回報的新錯誤都直接轉成回歸測試。
7. **刪掉沒有改變行為的 no-ops（Kill No-Ops）**：點名致謝 AI 教育者 Matt（Matt Pocock 的 `skills` repo）。AI 生成的 skill 充滿像「務必詳盡」「寫出好讀高品質的程式碼」這種模型本來就會做的廢話；刪掉後重跑評測，行為沒變就果斷砍掉以省 token。
8. **靠消融實驗決定何時退場（Retire Skills）**：同一組 eval 分別測「有載入 skill」與「不載入 skill」。投影片對比兩個假想決策卡：`94% vs 32%` 留下，`96% vs 95%` 退場省 token 與維護成本。

### 4. 案例研究：Gemini Interactions API skill 與輕量 Python harness（12:21–15:45）

> 本段上半（12:21–14:31）被官方閱讀頁正文跳過，以下依逐字稿與投影片還原。（已被取代（2026-12-24）：現行官方閱讀頁有這一段，是 raw 落地時漏抓，已補存於 [[AI-Engineer-Schmid-Dont-Ship-Skills-Without-Evals-Supplement]]）

- **背景**：Gemini Interactions API 在模型訓練截止日後才推出，因此基礎模型（講者口述提及 Gemini 3、3.1 甚至 3.5）完全不知道這個新介面，常繼續寫舊版 SDK 或已棄用的 `gemini-2.0` 模型。
- **117 題評測集**：結合真實使用者提問、合成案例與社群回饋（涵蓋 Python 與 TypeScript），每筆案例以簡單 JSON 記錄 `prompt`、`language`、`should_trigger` 與 `expected_checks`。
- **成果**：Slide 15 顯示通過率由 **6.8–28.2%** 拉升至 **89.7–96.6%**（逐字稿口述「幾乎到 90%」；Google Developers Blog 與 repo README 對應細節見回查）。
- **低成本執行與檢查器**：
  - 用一支極簡 Python 腳本呼叫 Gemini CLI 執行每題並擷取輸出程式碼區塊。
  - **多數檢查靠 regex 即可**：用檢查登錄表（`CHECK_REGISTRY`）對照 SDK import、是否避開棄用模型 ID、是否使用新 API 方法。成本極低，新模型上市時只要更新比對字串即可反覆重跑，甚至可讓 coding agent 幫寫 regex。
  - **LLM-as-a-judge 只留給質性或全軌跡檢查**：像版面品味、多步驟流程等 regex 抓不到的要求，才寫明文 rubric 配結構化 pass/fail 輸出給 LLM judge，失敗時回看原始資料再改 skill。
- **官方閱讀頁該節的補充與保留**（依 [[AI-Engineer-Schmid-Dont-Ship-Skills-Without-Evals-Supplement]]）：
  - 閱讀頁把「模型不知道這個 API」定位成這場演講當時的動機，不代表每個現行模型都不知道。
  - 117 題的三個來源寫得更細：真實使用者的程式碼生成請求、合成案例，以及關於模型選擇過時的回饋（例如已有 Gemini 3.0 可用，生成的程式碼仍選 Gemini 2.0）。
  - 閱讀頁對「幾乎 90%」加了保留：口述沒有給基準線，也沒有完整的計分定義，只能讀成這一次 skill 開發練習的結果。
  - harness 只需要兩個資產：一份案例 JSON 與一支基本 Python 腳本。把觸發預期（`should_trigger`）和輸出檢查分開記，評測者才能分辨是探索層沒找到 skill，還是找到之後程式碼寫錯。
  - Resources 列了 [Gemini Interactions API 官方文件](https://ai.google.dev/gemini-api/docs/interactions-overview)，以及 Matt Pocock 的 [Writing for Agents](https://www.aihero.dev/skills-writing-for-agents) 指南（含原名 `writing-great-skills` 的 skill 的安裝說明）。

### 5. DeepMind 內部的 skill 評測流程（15:45–17:10）

- 每個內部 skill 旁邊都緊鄰對應的評測檔（投影片用 YAML 示意，講者明說內部實際不用 YAML）。
- 每份評測含多題 prompt、**乾淨的獨立 workspace**（可指定預載應用檔案）、**startup commands**（預裝相依套件），搭配兩類驗證器：
  - **腳本驗證器（regex／規則）**：掃描完整 trace，確認是否觸發 skill、是否執行特定 CLI 或指令。
  - **LLM-as-a-judge**：檢查需語意判斷的預期行為。
- **合併契約（merge rule）**：對 skill 檔的任何 diff 都會自動觸發評測；**修改必須讓測試變好，或新增測試案例，否則不准合併**，把評測變成 skill 的回歸合約。

### 6. 十條 Skill Evals 最佳實踐與週一作業（17:10–21:45）

投影片整理十條實踐（與 `philschmid.de/testing-skills` 一致），演講重點補充五個易踩坑處：

1. **從 description 下手**：他稱團隊觀察到的失敗裡有 **50% 來自觸發錯誤**，主因是真實使用者 prompt 遠比作者設想的簡短模糊（未說明樣本數與統計口徑）。
2. **寫明確指令、納入負向測試、從小做起（10–20 題）**。
3. **評結果，不評路徑（Grade outcomes, not paths）**：觸發與否是**診斷訊號**，不是最終目標——不要硬規定第一輪一定要讀 skill；第五輪才讀或沒讀但把題做對，都不應判錯，以免懲罰聰明的解法。
4. **每次跑在隔離乾淨環境＋多次重試**：coding agent 很會「作弊」，在既有工作區可能翻到舊對話或快取產物，沒讀 skill 卻矇過。每題應在乾淨目錄跑 **3–6 次**（部落格寫 3–5 次）看穩定度。
5. **跨 harness 與跨模型測＋升級評測＋保留退場後的 eval**：在 Claude Code 或 Antigravity 表現好的 skill，搬到 Cursor 或換成 Codex 可能整個失靈；能力型 eval 過關率逼近 100% 後要轉成回歸測試（graduate evals）；就算將來模型變強、把 skill 刪了，**eval 仍要留著**，哪天模型或工具退化才能第一時間察覺。

**週一立刻可做的三件事（20:17）**：挑自己最常用的一個 skill（不確定就叫 coding agent 掃自己的歷史軌跡統計）→ 寫 5 題 prompt 存成 JSON/YAML 配簡易 Python 腳本跑 → 砍掉 no-op 並跑「有載入 vs 無載入」消融對照。

## 可以搬到個人 Claude Code／Codex 工作流程的做法

這場演講的方法門檻極低，一人一機即可執行，順序照投入回報比排：

1. **先盤點並分流既有 skill（model-invoked vs user-invoked、capability vs preference）**：把只供自己手動叫的固定流程（如開 PR、發版、定期健檢）改成顯式呼叫，減少常駐 frontmatter 的 context 開銷與誤觸發；把剩餘自動觸發的 skill 標出「補模型短板（會過期）」與「個人／團隊偏好（長期保護）」。
2. **先做一次 no-op 與長度體檢**：翻開最常用的 `SKILL.md`，檢查是否超過 500 行、是否把可抽成 `references/` 的分支塞在主檔、以及有沒有「務必細心、寫乾淨程式碼」這類模型預設就會做的語句。刪除前先留舊版對照，**不要只憑直覺砍否定句或硬約束**（理由見 [[Nikolay-Petrov-量出-skill-裡模型已知的內容]] 的安全條款教訓）。
3. **建一份最小 `evals.json`（先寫 5–10 題）**：每個 skill 至少放 3–5 題應觸發的真實口語請求（用自己平常會打的簡短說法，不要照抄 skill 標題）、3–5 題相近但不應觸發的負向案例，以及 1–2 題過去翻車的案例。`agentskills.io` 規範也建議直接放在 skill 目錄下的 `evals/evals.json`。
4. **用「乾淨暫存目錄＋CLI headless 模式＋確定性斷言」跑迴圈**：寫一支不到百行的 Python 腳本，每題開一個新的 `mktemp -d` 空目錄（或乾淨 git worktree），用 `claude -p`／`codex exec`／`gemini -p` 跑完後解析 JSON 輸出與產出檔，先用 regex、AST、lint 或測試退出碼驗收具體要求；每題跑 **3 次**，同時把「有沒有讀 skill」記成獨立診斷欄，不拿它當唯一的 pass/fail 條件。
   - `gemini -p` 這個選項**已被取代（2026-12-24）**：免費帳號與 Google AI Pro／Ultra 已不能用 Gemini CLI，要改用 Antigravity CLI 的 `agy -p`（支援 `--output-format json`，專案內的 skill 只讀 `.agents/skills/`）。Gemini CLI 留給 Code Assist Standard／Enterprise 與既有付費金鑰，官方也明說不要拿它評測 Gemini 模型，分數不具代表性。（[Gemini CLI README](https://github.com/google-gemini/gemini-cli/blob/main/README.md)、[遷移說明](https://antigravity.google/docs/cli/gcli-migration)；官方一手、未實測）
   - 只換空目錄還不算乾淨：`claude -p` 預設仍會[載入 `~/.claude` 底下的設定](https://code.claude.com/docs/en/headless.md)，包括個人 skill、hooks、MCP、自動記憶與 `CLAUDE.md`；Codex 也會讀 [`$HOME/.agents/skills`](https://developers.openai.com/codex/skills)。受測 skill 若裝在個人目錄，「沒有 skill」那組其實還掛著它，差距會被低估（官方文件一手、未實測）。
   - Claude Code 有內建工具可代替自寫腳本：放在 plugin 裡的 skill 用 [`claude plugin eval`](https://code.claude.com/docs/en/plugin-evals.md)，它在隔離環境裡對每題預設有、無 plugin 各跑 3 次並列出差距；單一 skill 用 [`skill-creator` plugin](https://code.claude.com/docs/en/skills.md#run-evals-with-skill-creator)，它讀 `evals/evals.json`。兩者題目格式不相容，`claude plugin eval` 每次執行都計入方案用量或 API 帳單（官方文件一手、未實測）。
5. **每次主力模型升級，對能力型 skill 跑一次消融對照**：同一批題目分別在「掛 skill」與「拿掉 skill」的乾淨環境各跑 3 次。若沒載入 skill 也能穩定達標，就讓該 skill 退場省 context 與維護，但把 `evals.json` 留著定期回歸。
   - 在 Claude Code 拿掉個人或專案 skill，官方建議是在 [`skillOverrides`](https://code.claude.com/docs/en/skills.md#override-skill-visibility-from-settings) 把它設為 `"off"`（對從 marketplace 安裝的 plugin skill 無效）。另一種做法是兩組都加 [`--bare`](https://code.claude.com/docs/en/headless.md) 跳過自動載入，只在「掛 skill」那組用 `--add-dir` 指向含 `.claude/skills/` 的目錄；`--bare` 不吃訂閱登入，直連 Anthropic 時要設 `ANTHROPIC_API_KEY`，等於改走 API 計費（官方文件一手、未實測）。
6. **真的需要 LLM-as-judge 時，強制結構化 rubric 並先人工校對**：只對 regex 無法判定的質性要求加 judge，務必換不同模型或獨立 session 評分，並先拿 10–20 筆自己看過的樣本核對 judge 在「低分／失敗」側會不會誤判（參見 [[Saloni-Gandhi-與-Ziwei-Guo-先驗證-judge-再讓-agent-自改]]）。

**不能直接搬的部分與原因**：

- **把每筆 skill 改動都綁上完整 CI 阻擋與數百題矩陣**：個人沒有公司級多模型×多 harness 執行叢集與 API 預算，硬在每次小改動跑 100+ 題×3–6 次會迅速燒爆額度；個人規模以 5–15 題、針對改動到的單一 skill 手動觸發較務實。
- **跨 harness 全面自動化測試（Antigravity／Cursor／Claude Code／Codex）**：如果你個人只用一兩套工具，只需覆蓋實際使用的 CLI；且跨工具 skill 若含 bundled 腳本，還要額外面對裸相對路徑解析不一的實況（見 [[Agent-Skill-腳本路徑的規範與實況]]）。
- **對本 vault 既有 skill（如 `vault-lint`）直接套用刪改**：依本 repo 規範，修改 skill 須先與使用者確認；且 `vault-lint` 屬流程型／偏好型 skill，不能單靠「模型懂不懂規則」刪減。

## 回查結果（2026-12-17）

| 演講說法 | 回查結果 | 依據 |
|---|---|---|
| 演講結尾稱「十條實踐已寫在部落格」 | **成立**：個人站有兩篇完整伴隨文——[Practical Guide to Evaluating and Testing Agent Skills](https://www.philschmid.de/testing-skills)（2026-03-04，含十條實踐、JSON 與 `CHECK_REGISTRY` 程式碼、structured output LLM judge 範例）與 [8 Tips for Writing Agent Skills](https://www.philschmid.de/agent-skills-tips)（2026-04-13，對應本場前半八點，僅第 7 點在演講換入 Matt 的 no-op） | `philschmid.de/sitemap.xml` 及兩篇原文 |
| SkillsBench 索引「47k+ unique skills across 6,300 repos」（Slide 2）／「超過 50,000 個 GitHub skill」（逐字稿） | **混合了兩個版本口徑**：SkillsBench v1（`arXiv:2602.12670v1`，2026-02）精確計數為 **47,150 個去重後 unique skills、來自 6,323 個 repo**（涵蓋 GitHub、Claude Code 生態與企業夥伴，非全為 GitHub）；到了演講引用的 **SkillsBench 1.1**（`2602.12670v4`，2026-06-16），生態快照已擴至 **2,014,000 個 source-partitioned skills** | [arXiv:2602.12670v1](https://arxiv.org/html/2602.12670v1)、[SkillsBench 1.1 部落格](https://www.skillsbench.ai/blogs/skillsbench-1-1) |
| SkillsBench 1.1 涵蓋約 100 題、平均提升約 15% | **略為四捨五入，方向成立**：原文為 **87 題、8 個領域、18 組模型–harness 配置**（每題 3 次共 9,396 條軌跡），平均解題率從 **33.9% → 50.5%（+16.6 個百分點、25.5% 標準化增益）**；但同時有 **13／87 題呈現負向 Skill Lift**，最高掉 −7.4 pp。另註：發布文致謝名單含 Google DeepMind | [SkillsBench 1.1 部落格](https://www.skillsbench.ai/blogs/skillsbench-1-1)、[arXiv:2602.12670](https://arxiv.org/html/2602.12670) |
| SkillsBench 顯示自生（self-generated）skill 在三組配置都輸給無 skill | **成立，但實驗條件很特定**：三組配置分數變化分別為 Claude Code＋Opus 4.7 **−8.1 pp**、Codex＋GPT-5.5 **−11.3 pp**、Gemini CLI＋Gemini 3.1 Pro **−11.5 pp**（同期精選 skill 為 +18.2 至 +24.8 pp）。但該條件測的是**推論當下讓 agent 用 Anthropic 的 `skill-creator` 即席生成 skill 並直接解題**（零人工審核與評測迭代），不等於「人機協作撰寫＋人工把關」 | [arXiv:2602.12670](https://arxiv.org/html/2602.12670) §5.1.1 與 [SkillsBench 1.1 部落格](https://www.skillsbench.ai/blogs/skillsbench-1-1) |
| 投影片稱「200–500 行 skill 增益最高，超過 1,000 行幾乎無增益」與「SKILL.md 應低於 500 行」 | **混接了兩處來源，且分桶不是固定行數**：SkillsBench 1.1 Table 9 確實顯示 Compact（+19.0 pp，N=22）與 Standard（+21.5 pp，N=22）勝過 Detailed（+14.5 pp，N=38）與 Comprehensive（+0.7 pp，**僅 N=5**），但該表是依 `SKILL.md` 總文字量的 **25／50／95 百分位**分桶，並非 200–500／1,000 行硬切點；「500 行（與 5,000 tokens）以內」是 [Agent Skills 官方最佳實踐](https://agentskills.io/skill-creation/best-practices.md) 的經驗建議 | [arXiv:2602.12670](https://arxiv.org/html/2602.12670) Appendix F.2、[agentskills.io best-practices](https://agentskills.io/skill-creation/best-practices.md) |
| 只改 description 就修掉 7 個失敗裡的 5 個（Slide 7） | **來自較早期的 ~20 題原型，非 117 題**：`philschmid.de/testing-skills`（2026-03-04）記載在 ~20 題原型（文中列表寫 17 題，分類加總為 7+4+3+2=16）上，通過率從 **66.7% 升至 100%**，單改 description 修掉 5／7 失敗 | [philschmid.de/testing-skills](https://www.philschmid.de/testing-skills) |
| Gemini Interactions API skill 117 題評測從 6.8–28.2% 升至 89.7–96.6%（Slide 15） | **對應 Google 官方 `gemini-api-dev` 文章，但評測集未公開且獨立 skill 已整併**：2026-03-25 Google Developers Blog 以 **117 題**（Python／TypeScript，掛 Gemini CLI 系統提示＋`activate_skill` 與 `fetch_url` 工具）測的是 **`gemini-api-dev`**——基準為 Gemini 3.0 Pro／Flash **6.8%**、Gemini 3.1 Pro **28%**；repo README 報加上 skill 後 Gemini 3 Flash **87%**、Gemini 3.1 Pro **96%**（與 Slide 15 的 89.7–96.6% 略有小數與版本差異）。截至 2026-12-17，[`google-gemini/gemini-skills`](https://github.com/google-gemini/gemini-skills) 已無獨立 `gemini-interactions-api` 目錄（Interactions API 併入 `skills/gemini-api-dev/SKILL.md`），且 **117 題 eval 與腳本並未公開在該 repo 內**。官方文另坦承參考了 Vercel「`AGENTS.md` 勝過 skills」的評測，並指出目前缺乏 skill 自動更新機制、舊 skill 留在使用者工作區可能反害模型。**計分標準很窄**：官方文寫明一題只有在用了舊版 SDK 時才算失敗，所以 96% 是「沒用舊 SDK」的比例，不是程式碼正確率 | [Google Developers Blog](https://developers.googleblog.com/closing-the-knowledge-gap-with-agent-skills/)、[google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills) |
| Matt Pocock 的 skill repo 與「kill no-ops」技巧 | **成立，skill 已更名**：[`mattpocock/skills`](https://github.com/mattpocock/skills) 確有該原則，原名 `write-a-skill`／`writing-great-skills`，現已收編為 [`skills/productivity/writing-for-agents/SKILL.md`](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md)，明載「Hunt no-ops sentence by sentence」與 deletion test（並提醒 no-op 與否取決於模型預設行為，須靠實跑決定而非口頭爭論） | `mattpocock/skills` 一手原文 |
| 「50% 失敗來自觸發錯誤」與「94% vs 32%、96% vs 95%」退場卡 | **未提供樣本與實測來源**：50% 僅為講者口述（`agent-skills-tips` 則寫成「見過單改 description 就提升 50%」），無樣本數與任務分母；94%／32% 與 96%／95% 為投影片教學示意卡。且對照 SkillsBench 1.1 的 **Finding 4**：在基準環境下「Skill discovery 通常不是瓶頸」（失敗常發生在載入 skill 之後），兩者適用情境不同。但各配置的呼叫率落差很大，從 46% 到 99%：18 組裡只有 4 組約 89% 以上（Codex＋GPT-5.5 為 99.2%），其餘 14 組都低於 85%，Claude Code＋Opus 4.7 只有 68.2%，約三成試跑沒讀任務附帶的 skill（論文 Table 14），所以觸發仍要自己量 | 演講逐字稿、`philschmid.de/agent-skills-tips`、[arXiv:2602.12670](https://arxiv.org/html/2602.12670) Finding 4 |
| Agent Skills 規格對 evals 的支援 | **成立**：[`agentskills.io`](https://agentskills.io/skill-creation/evaluating-skills.md) 現已將 `evals/evals.json`、輸出評測與 description 最佳化納入官方建立指南（另有 Anthropic `skill-creator` 與 OpenAI `eval-skills` 等生態工具） | [agentskills.io evaluating-skills](https://agentskills.io/skill-creation/evaluating-skills.md) |

## 證據強度與限制

- **強項在工程流程框架，不在個別百分比**：把 skill 當軟體測、分清 capability 與 preference 壽命、先用便宜確定性斷言再補 LLM judge、隔離乾淨環境並跑多次、做有無 skill 的消融並保留退場 eval——這套操作流程邏輯自洽，也與 `agentskills.io` 及各家廠商實務收斂。
- **第一方案例皆未開源重現路徑**：117 題評測集、~20 題原型與 DeepMind 內部評測框架均未在公開 repo 釋出，無法獨立檢驗其題目難度、抽樣偏差或 regex 寬鬆度。
- **「regex 驗出程式碼字串」不等於「程式真的能跑對」**：講者自己承認 117 題主要是檢驗 SDK import、棄用模型與 API 方法名，而非實際編譯執行或對真實 API 做端到端驗證（官方閱讀頁亦點出 regex 測不到執行期正確性）。這在「新舊 API 遷移」類 skill 特別好使，但對複雜行為型 skill 覆蓋度有限。117 題公開的計分標準又比演講說的更窄，只看有沒有用舊 SDK；棄用模型與 `interactions.create()` 等檢查，有公開紀錄的是 Interactions API skill 自己那套 17 題評測（[講者的 PR](https://github.com/google-gemini/gemini-skills/pull/20)，66.7% → 100%）。演講可能把兩套混在一起講，這是比對兩份來源的推論，講者沒有說明。
- **把「觸發當診斷、不硬性綁死」和「50% 失敗來自未觸發」的實務張力未展開**：講者既強調 `description` 決定半數成敗，又主張只要結果對就不必罰未觸發——但若在評測裡沒把「不靠 skill 矇對」與「靠 skill 做對」分開追蹤，就會與他的第 8 條（消融判斷 skill 到底有沒有貢獻）打架；實務上必須把 `trigger_pass` 與 `output_pass` 分開列報。
- **沒有處理 LLM-as-judge 本身的失準問題**：演講把 LLM judge 簡化成「寫個 rubric 判 pass/fail、失敗就看資料改 skill」，完全沒提 judge 誤差、同家族自評偏誤，以及在低分樣本上誤判率偏高的實務風險。
- **忽略「skill 更新與過時殘留」的維運難題**：講者自己在 3 月 Google Developers Blog 曾明言「目前沒有好的 skill 更新機制，舊 skill 留在使用者工作區長期可能弊大於利」，但這場演講只談內部 CI 管線，沒觸及分發給外部開發者後的版本過時問題。

## 與既有頁的關係與張力

- **與 [[Nikolay-Petrov-量出-skill-裡模型已知的內容]] 高度互補，且在「刪 no-op」上構成關鍵防線**：Schmid 主張靠外部任務 eval 測整體有無 skill 的差距，並用 Matt Pocock 的 deletion test 砍 no-op；Petrov 則往 `SKILL.md` 內部拆出原子問答，補上 Schmid 沒處理的精細診斷——而且 Dokimi 的實測直接警告：**貪婪縮短或刪「看起來已知」的句子時，最容易誤刪否定句、版本與順序保護條款**（知識保留 0.916 但保護分數只剩 0.158），而且「模型懂概念」不等於「真實執行會照做」（流程型 skill 如 TDD 已知率 96% 仍不能刪）。實務上應結合兩者：用 Petrov 找衝突句與刪除候選、用 Schmid 的乾淨環境多次任務 eval 做最終裁決。
- **與 [[Philipp-Schmid-刪掉九成-harness-反而更好]] 是同一作者的上下篇，而且自己戳破了自己的單輪盲點**：本場（2026-07 上架）講的是**模型升級後淘汰過時的 capability skill**，並嚴格要求「乾淨隔離＋每題 3–6 次重試」；四個月後的另一場（2026-11 演講）把同一套「模型吃掉鷹架」邏輯放大到**整個 agent harness**，卻在 350+ 題對照裡每題只跑一次（犯了自己這場警告的單輪雜訊忌諱），同時補回本場口述著墨較少但 `philschmid.de/testing-skills` 有寫的關鍵指標——**tokens per solved task 與 cache hit**（不只看通過率，還要看效率成本）。
  - 講者 2026-11-25 的[後續文章](https://www.philschmid.de/gemini-4-neon-context-engineering)替「skill 會退場」補了自己的例子：換到 Gemini 4 Neon 後，許多為舊模型寫的 guardrail、skill 與規則反而拖慢模型，或讓它在邊界案例失敗。他現在把 skill 主要用在團隊慣例、必要檢查，以及變動快的 CLI、SDK 與內部 API，並說這個模型找 skill 很可靠、幾乎不誤觸發。這是單一作者談自家模型的經驗，沒附題數或分數，不能外推到 Claude 或 GPT。
- **與 [[Ben-Holmes-AI-agent-如何藏錯與抓錯]] 分站「發佈前門禁」與「上線後回看」兩端**：Schmid 的 skill evals 是**事前離線閘門**（寫 10–20 題在乾淨環境測、不改進不准合併）；Holmes 的 Skill Doctor 與 Warp Factories 是**事後線上診斷**（從既有對話、失敗 tool calls 與 diff 撈出過期 skill 導致的繞路，再自動提 PR 修補）。兩者正好接成完整閉環——Holmes 的失敗 trace 正是 Schmid 說的「最該轉成回歸測試的真實生產資料」，而 Schmid 的離線 evals 正是 Holmes 單看合併前後平均分折線圖所缺的嚴格驗收。
- **與 [[Roey-Ben-Chaim-讀-skill-看不出它會做什麼]] 互補「有效性 vs 安全性」兩面**：兩人都反對「光靠人眼讀 `SKILL.md` 就放行」。Schmid 測的是「skill 有沒有用、會不會誤觸發與退化」，Ben Chaim 測的是「第三方 skill 實跑時會不會透過子行程、間接依賴或遠端 payload 竊密」。導入自家寫的 skill 跑 Schmid 的功能 evals，導入外部 skill 則必先過 Ben Chaim 的原始檔檢查與無憑證沙箱。
- **與 [[Stephanie-Jarmak-像科學家一樣測試-AI-agent]] 高度收斂且被補強統計嚴謹度**：兩場都強調多次重試、跨 harness 測試（模型與 harness 強耦合）、以及「計分尺要驗真目標」。Jarmak 進一步補上 Schmid 沒展開的兩條底線：一是 regex 或高 recall 檢查容易放過「靠雜訊矇過」的假陽性，二是離線 eval 終究只是 proxy，上線後仍要看含人工返工時間在內的真實成本。
- **與 [[Saloni-Gandhi-與-Ziwei-Guo-先驗證-judge-再讓-agent-自改]] 補齊 LLM-as-judge 盲點**：Schmid 建議用 rubric＋LLM judge 補質性檢查，但沒談 judge 校準；LinkedIn 的實測提醒 judge 在低分（失敗）側與人一致率僅約 55%，沒先對人校準就拿 judge 驅動改 skill 容易誤傷。
- **與 [[Claude-5-世代的指示精簡原則]]、[[Matt-Pocock-的-PR-瓶頸解法]] 同源呼應**：Schmid 直接引述 Matt Pocock 的 no-op 刪除法，並與 Anthropic 精簡指南一致主張把常駐指示留給「模型猜不到的規則」、長流程改按需載入、改完用 10 題以上真實任務多次驗證；同時也須注意 Anthropic 指南的反向提醒——刪驗證句若碰上調低 effort 會疊加退化，不能為了省 token 盲刪。
- **與 [[Agent-Skill-腳本路徑的規範與實況]] 形成實務檢核點**：Schmid 第 4 點建議「固定步驟改寫成腳本叫 skill 呼叫」，並主張跨 harness 測試；該頁記錄的實測正好印證為何必須跨 harness 測——`SKILL.md` 呼叫 bundled 腳本的裸相對路徑在不同 CLI 的解析行為並不一致，單在一套工具跑過不代表跨工具能跑。

## 勿引用

- **「SkillsBench 1.1 統計了 50,000 個 GitHub skill 且幾乎都沒評測」**：混合了版本與來源。47,150 個去重 skill 來自 6,323 個 repo（含 GitHub、Claude Code 生態與企業夥伴）是 **SkillsBench v1（2026-02）**的數字；**SkillsBench 1.1（2026-06）**的生態快照是 2,014,000 個 source-partitioned skills。
- **「SkillsBench 證明所有 AI 輔助寫的 skill 都會讓表現變差」**：SkillsBench 1.1 的負向結果（−8.1 至 −11.5 pp）測的是**推論當下由 agent 透過 `skill-creator` 自動生成、零人工審核與評測迭代**的 self-generated 條件，不能直接外推為「人機協作撰寫＋人工把關」同樣有害。
- **「SkillsBench 實驗切出 200–500 行最佳、超過 1,000 行無效」**：SkillsBench Table 9 的 Compact／Standard／Detailed／Comprehensive 是依 `SKILL.md` 總文字量的 **25／50／95 百分位**分桶（且 Comprehensive 僅 N = 5 題），並非 200–500／1,000 行硬門檻；500 行以內是 `agentskills.io` 的經驗法則。
- **「只改 description 就修掉 117 題 Gemini skill 裡 5/7 的失敗」**：5／7 失敗（66.7% → 100%）出自 2026-03-04 部落格的 ~20 題原型；117 題是 2026-03-25 Google Developers Blog 對 `gemini-api-dev` 的較大評測，兩組實驗不可混談。
- **「AI agent 的 skill 失敗有一半（50%）是觸發錯誤」**：僅為講者未附樣本數與分母的經驗口述（其個人站另寫「見過改 description 提升 50%」）；在 SkillsBench 1.1 的單任務掛載環境下，論文 Finding 4 反而結論「skill 探索通常不是瓶頸」，但同一份論文的呼叫率依配置從 46% 到 99% 不等，也不能反過來引用成「skill 幾乎都會被讀到」。引用時須限縮為「多 skill／短口語使用者 prompt 場景的講者經驗」。
- **「消融對照實測有 skill 94% vs 32%、冗餘 skill 96% vs 95%」與「+35.2% skill lift」**：全為投影片教學示意卡，非真實實驗數據。
