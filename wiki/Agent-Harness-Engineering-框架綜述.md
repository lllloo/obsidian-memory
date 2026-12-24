---
title: Agent Harness Engineering 框架綜述
description: 整合 Anthropic 工程論述與原始碼 taxonomy，梳理 agent 外圍基礎設施的範疇、方法、實作比較與演進方向
created: 2026-07-10
updated: 2026-12-24
verified: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - agent-framework
  - context-engineering
  - coding-agent
---

# Agent Harness Engineering 框架綜述

Harness engineering 指圍繞 LLM 建構 scaffolding 系統的工程學科：agentic loop、tool use、context 管理、記憶與驗證迴路。四個跨來源的重點先列在〈方法論主軸〉，後面依序是 Anthropic 系列文章的時間線、13 個開源 agent 的原始碼比較，以及非 Anthropic 團隊的做法。

強度：本頁基礎是 2026-07-10 的 deep-research，25 條主張都通過對抗式查證，但其中 21 條出自 Anthropic 自家文章，這是本頁最大的證據偏倚（見文末〈證據限制〉）。

## 定義與範疇

Harness 是包裹在 LLM 外圍、負責「模型推理以外一切」的軟體基礎設施：呼叫模型、路由 tool calls、決定何時停止、錯誤恢復、狀態持久化。常見公式化表述為「Agent = Model + Harness」，harness 涵蓋 tools、memory、workspace、guardrails。（強度：定義類主張跨 [Hugging Face](https://huggingface.co/blog/agent-glossary)、[Databricks](https://www.databricks.com/blog/ai-harness)、[Firecrawl](https://www.firecrawl.dev/blog/what-is-an-agent-harness) 等多方來源一致，屬術語共識。Hugging Face 另記一種較窄的用法：harness 只指呼叫模型、處理 tool call、決定何時停止的執行層，指令與工具描述則叫 scaffolding。）

## 方法論主軸（跨來源綜合）

1. **由簡入繁、可組合模式優於重框架**（Anthropic 經驗值；12-Factor Agents 等實務者觀點同向）。
2. **context 是有邊際報酬遞減的有限資源**，compaction／note-taking／subagent 隔離是三大應對。
3. **驗證迴路是品質關鍵**——generator-evaluator、瀏覽器端對端測試；沒有 verify 環節模型會「自認完成」（但必要不充分——測試可被 agent 從內部滿足，證據見 [[AI-自主工作流的實證檢驗]]）。獨立的 evaluator agent 不必一律加上，任務超出當下模型單獨可靠的範圍時才划算（見第 5 節的續篇）。
4. **harness 假設有生命週期**——為當下模型缺陷加的機制，模型升級後要重估、移除，否則變 dead weight。

## 概念框架：Anthropic 系列論述時間線

以下皆為 Anthropic 第一方工程文章，架構描述已逐字查證原文；**效能宣稱均為 vendor 內部數據、無獨立複現**，引用時應保留此標註。

### 1. Building Effective Agents（2024-12）——基礎分類

- **workflows vs agents 二分**：workflows 是 LLM 與工具經預先定義程式碼路徑編排；agents 是 LLM 動態指揮自身流程與工具使用並保有控制權。此二分被 Spring AI 官方文件、Simon Willison 等廣泛採納，2026 年仍是標準分類。
- **五種具名 workflow 編排模式**：prompt chaining、routing、parallelization（sectioning／voting）、orchestrator-workers、**evaluator-optimizer**（即 generator-evaluator 迴路的原型論述）。
- **方法論立場**：據與數十個團隊合作經驗，最成功的實作不是用複雜框架，而是簡單、可組合的模式；由簡入繁。（強度：vendor 觀察性經驗宣稱，非受控實證。）

來源：[Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)——augmented LLM 基石、各模式適用時機、ACI／工具 prompt engineering 與兩個應用域等完整內容見 [[Building-Effective-Agents-Anthropic]]。

### 2. Multi-agent research system（2025-06）——orchestration 與經濟性

- **orchestrator-worker 模式**：lead agent 協調、委派給可平行運作的專門 subagents。
- 內部評測中 Opus 4（lead）＋Sonnet 4（subagents）比單一 Opus 4 agent **高 90.2%**，優勢集中於可平行探索的廣度型查詢。（強度：第一方內部評測、未經獨立複現，勿當通用結論引用。）
- **token 經濟性**：agent 約耗 chat 的 4 倍 token，多 agent 系統約 15 倍。（強度：Anthropic 內部生產遙測、非產業平均；屬自陳成本承認，被多方轉引無爭議。）
- **同一家公司較新的建議偏向先用單一迴圈**：Anthropic 2026-10 的[文章](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)建議企業把 router、planner 與領域 subagent 逐一併回主迴圈，改用 skill 與 tool search 按需載入，併回後 eval 分數變差的才保留；平行且 context 用完可丟的工作仍適合 subagent。保留 subagent 的三種條件見 [[Building-Effective-Agents-Anthropic]]。（強度：第一方的企業部署經驗，未公開完整對照數據。）

來源：[Multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)——完整搜尋方法論、CitationAgent 與 prompt 工程細節見 [[多智能體研究系統-Anthropic]]。

### 3. Context engineering（2025-09）——context 是有限資源

- 定義：「在 LLM 推論過程中策展與維護最佳 token 集合的策略集」，範疇超越 prompt engineering。
- 理論基礎：**context rot**——token 數增加時回憶準確度下降，成因與 transformer n² attention 及訓練分佈有關。（強度：context rot 現象另有 Chroma 2025-07 獨立研究佐證，「context rot」一詞即源自 Chroma 而非 Anthropic。）
- long-horizon 三類技術：**compaction**（近上限時摘要重啟）、**structured note-taking／agentic memory**（筆記持久化到 context window 外再拉回——本 vault 的 [[LLM-Wiki-知識管理模式]] 即屬此類）、**sub-agent 隔離**（乾淨 context 深入工作、只回傳約 1,000–2,000 token 摘要）。
- Claude Code 實作 hybrid 策略：CLAUDE.md 前期直接載入＋glob/grep 做 just-in-time 檢索。

來源：[Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)

### 4. Claude Agent SDK（2025-09）——核心迴圈

- 核心回饋迴圈：**gather context → take action → verify work → repeat**，與 Claude Code 共用 tools、agent loop、context 管理。
- context 管理主張檔案系統即可檢索 context（**agentic search**：grep／tail 選擇性載入）；建議先 agentic search、需要更快才加 semantic search。（強度：機制描述經官方文件與第三方教學佐證；社群有「grep-only 耗 token」的效率批評，但不否定機制本身。）

來源：[Building agents with the Claude Agent SDK](https://claude.com/blog/building-agents-with-the-claude-agent-sdk)

### 5. 長時運行 harness（2025-11）——狀態管理與驗證迴路

- **雙 agent 架構**：initializer agent 首輪建置環境；coding agent 每 session 增量推進並留下 artifacts，跨多個 context window 工作。狀態放在 `init.sh`、`claude-progress.txt`、JSON feature list 與 git；每個 session 開始先讀 git log 和進度檔，再跑一次端到端測試。
- **feature 狀態檔**：initializer 把初始 prompt 展開成 200+ features 的需求檔，初始全為 failing；coding agent 被 prompt 限制一次一個 feature、只能改 `passes` 欄位，原文寫明「It is unacceptable to remove or edit tests」。選 JSON 而非 Markdown 是刻意的，原文說模型較不會不當改寫 JSON。（強度：此限制是 prompt 級而非機械強制；效能改善為第一方單案例自述。）
- **驗證迴路實證**：明確提示用瀏覽器自動化（Puppeteer MCP）做端對端測試可大幅提升表現；未明確提示時模型傾向未測試就標記 feature 完成。（強度：單一任務內部實驗、無量化 benchmark；文章自承部分 bug 類別瀏覽器工具仍看不見。）
- 核心宣稱：即使 frontier 模型（Opus 4.5）無 harness scaffolding 仍建不出 production 品質 web app。
- **2026-03 續篇改成 planner／generator／evaluator 三個 agent**：模型評自己的作品會偏高，把獨立的 evaluator 調嚴，比要求 generator 自我批判容易。同一個需求，單一 agent 花 20 分鐘、9 美元，但核心功能壞掉；完整 harness 花 6 小時、200 美元，做出能玩的成品。（強度：單一作者的案例自述，數字各為一次執行。）
- **續篇也示範怎麼精簡 harness**：一次只拿掉一個元件，看成品有沒有變差。換到 Opus 4.6 後，拆 sprint 的步驟可以移除；evaluator 改為最後只跑一次，且只在任務超出模型單獨可靠完成的範圍時才值得花錢。

來源：[Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)；續篇 [Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps)，同一套 generator／evaluator 做法的 Anthropic 演講見 [[Ash-Prabaker-與-Andrew-Wilson-讓-agent-連跑數小時的-harness]]

### 6. Managed Agents（2026-04）——meta-harness 與「腦手解耦」

- **harness 假設會過期**：harness 把「模型當下做不到的事」寫死進架構，模型升級後變 dead weight。實例：Sonnet 4.5 有 context anxiety（近 token 上限提前收尾），harness 加了 context reset；Opus 4.5 該行為消失，機制成了包袱。Grok Bot 團隊把這類補丁叫 shim，集中登記並記錄觸發，不再觸發就由 bot 開 PR 提議刪除，見 [[Jediah-Katz-模型吃掉寫碼技巧後-harness-還剩什麼]]。
- 因應：把 agent 系統虛擬化為三個獨立演進層——**session**（append-only 事件日誌，「存活於 context window 之外的 context object」，經 getEvents() 切片／回捲／轉換）、**harness**（呼叫模型並路由 tool call 的 loop）、**sandbox**（執行環境）。
- 設計哲學：「對 Claude 周邊介面有主見、對具體 harness 無主見」；Claude Code 定位為其中一種通用 harness，任務專用 harness 在窄域仍勝出。（強度：發佈距查證僅約 3 個月，是否被業界採納尚無證據。）
- **2026-12-24 的採納現況**：仍沒有證據顯示別家採納這套三層介面，但另一家大廠做了同方向的拆分。OpenAI 2026-04-15 更新的 [Agents SDK](https://openai.com/index/the-next-evolution-of-the-agents-sdk/) 把 harness 與執行環境分開，讓憑證較容易留在執行模型產出程式碼的環境之外，agent 狀態也存在 sandbox 之外，容器掛掉能從 checkpoint 續跑。（強度：OpenAI 第一方說明；文中沒有提到 Anthropic 或共通介面，兩家方向相近是對照兩篇文章得出的判讀。）

來源：[Scaling Managed Agents](https://www.anthropic.com/engineering/managed-agents)

## 實作橫向比較：arXiv 原始碼級 taxonomy（2026-04）

首個 source-code 層級的 coding agent scaffold 比較——13 個開源 agent（OpenCode、Gemini CLI、Codex CLI、OpenHands、Cline、Aider、SWE-agent、mini-swe-agent、AutoCodeRover、Agentless、Prometheus、Moatless Tools、DARS-Agent）按 12 維度、三層（control architecture／tool-environment interface／resource management）分析：

- **控制迴圈是組合不是類型**：五種 loop primitives（ReAct、generate-test-repair、plan-execute、multi-attempt retry、tree search）的組合；13 個中 11 個組合多個 primitives，7 個以 sequential ReAct loop 為主。
- **工具表面差異巨大但能力收斂**：從 0 個 LLM 可呼叫工具（Aider，使用者驅動）到 37 個 action classes（Moatless Tools，full MCTS）；但 read／search／edit／execute 四類出現在所有給 LLM 自主權的 agent。
- **context compaction 有七種策略**（論文 Table 11）：無機制、溢出即 crash（mini-swe-agent）；規則式截斷（SWE-agent／DARS-Agent，SWE-agent 另有 polling 參數保 prompt cache）；結構隔離（Prometheus／AutoCodeRover）；token 預算內選擇性納入（Moatless Tools）；scaffold 觸發的 LLM 摘要（Aider／OpenHands／Gemini CLI／Codex CLI／OpenCode）；LLM 摘要＋「Probe」驗證回合（Gemini CLI）；LLM 自主觸發 compaction（Cline 的 condense tool）。

（強度：**medium**——單一作者 arXiv preprint（[2604.03515](https://arxiv.org/abs/2604.03515)）、未同儕審查、樣本限 coding agents；但主張多為可機械驗證的原始碼事實，附檔案路徑與行號。）

## 非 Anthropic 的一手實作分享（2026-10-28 補查）

用來平衡本頁「來源集中 Anthropic」的限制。都是公司或作者談自家經驗，沒有對照實驗。

| 來源 | 文章 | 重點 | 核對 |
|---|---|---|---|
| Cursor（Wilson Lin） | [Scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents)，2026-01-14 | 數百個 agent 平行跑好幾週，架構改過幾次，最後由 planner 遞迴拆任務、worker 各自獨立做完交回，細節見表後說明。原文：「The right amount of structure is somewhere in the middle」「the prompts matter more」 | 原文核對；續篇同為自述經驗 |
| Cognition（Walden Yan） | [Multi-Agents: What's Actually Working](https://cognition.com/blog/multi-agents-working)，2026-04-22 | 2025-06〈Don't Build Multi-Agents〉的續篇：「multi-agent systems work best today when writes stay single-threaded」。寫入維持單執行緒、額外 agent 只提供判斷；三種可行做法見 [[Context-優先與多-agent-的適用邊界]] | 原文核對 |
| OpenAI（Ryan Lopopolo） | [Harness engineering](https://openai.com/index/harness-engineering/)，2026-02-11 | 五個月內部產品，所有程式碼都由 Codex 寫，「Humans steer. Agents execute.」演講版與問答見 [[Ryan-Lopopolo-人掌舵-agent-執行的-harness-engineering]] | 原文核對（2026-11-30） |
| Mitchell Hashimoto | [My AI Adoption Journey](https://mitchellh.com/writing/my-ai-adoption-journey)，2026-02-05 | 六步，第 5 步「Engineer the Harness」：agent 犯一次錯，就工程化一個解法，讓它不再犯同樣的錯；第 6 步「Always Have an Agent Running」 | 原文核對 |
| Lauren Tan（Grok Bot／SpaceXSI） | [All Code Is Slop (Except Mine)](https://ai.engineer/code/2026/talks/lauren-tan)，AI Engineer CODE 2026 演講 | 與 Hashimoto 第 5 步同形，但多給優先序：每次糾正 agent 先試改 API／架構，再做 lint／型別／測試，最後才寫進 rules 或 `AGENTS.md`；內圈不穩前不自動化外圈。團隊自報月 11,000 個 PR、revert 約 0.5%。詳見 [[Lauren-Tan-把糾正寫進程式庫]] | 官方逐字稿核對；數字為自報 |

**Cursor 的架構怎麼演變**（兩篇皆為自述經驗）：

1. 扁平架構，agent 用鎖互相協調：20 個的產出只等於 2～3 個。
2. 換成樂觀並行：agent 變成只挑安全的小改動、避開難題。
3. planner 拆任務、worker 各自做不互相協調、judge 每輪決定要不要繼續，每輪從頭開始。**已被取代（2026-12-24）**：這不是最終設計，團隊在 [2026-02-05 的續篇](https://cursor.com/blog/self-driving-codebases)說這套流程太僵、會被最慢的 worker 卡住。
4. 定案：root planner 負責全局、不寫碼，可遞迴產生 subplanner；worker 在各自的 repo 複本上做完，交一份 handoff 給派工的 planner。judge 與負責把關合併的 integrator 都拿掉，改為容許小而穩定的錯誤率；文中認為發佈前仍需要一條定期修整的 green 分支。

Cursor 文另記一條模型分工的觀察：該團隊認為 GPT-5.2 較適合長時自主與規劃，Opus 4.5 傾向提早停止、走捷徑。這是單一團隊在特定版本上的經驗，模型迭代後未必成立。

## 證據限制（2026-07-10 查證拍板）

1. **來源高度集中 Anthropic 第一方**：25 條存活主張中 21 條出自 Anthropic 自家文章。架構描述以第一方為適格來源，但所有效能宣稱（90.2%、「dramatically improved」）皆 vendor 內部數據。
2. **通用框架比較缺口**：OpenAI Agents SDK、LangGraph、AutoGen、CrewAI、smolagents 的逐框架設計哲學比較**沒有存活主張直接覆蓋**——本頁不含這部分內容，勿從本頁推論框架優劣；需另行以各框架官方文件補查。
3. **Karpathy 觀點無存活主張支撐**——研究問題明列但查證後無可引用內容，本頁不引述。
4. **時效風險**：領域演進極快；本頁記錄的具體機制（context reset、passes 欄位限制等）依 Anthropic 自己的「harness 假設會過期」論點，本身就有同樣的過期風險。

## 開放問題

- 通用框架（LangGraph 等）的抽象層級與設計哲學逐一比較（本輪證據缺口，見上）。
- 90.2% 多 agent 優勢有無第三方複現？15 倍 token 成本何時划算的量化邊界？目前只知道先看任務能不能拆：跨任務對照實驗中，相對單一 agent 的表現從 +80.8% 到 −70.0% 都有（preprint），但這不是 90.2% 的複現，也沒有回答 15 倍 token 何時划算，見 [[Context-優先與多-agent-的適用邊界]]。
- Managed Agents 的 session/harness/sandbox 三層是否會成為跨 vendor 標準介面？截至 2026-12-24 沒有證據，只有 OpenAI 做了同方向的拆分（第 6 節）。
- harness 假設「dead weight 化」的生命週期管理有無系統性方法？目前只有各團隊的自述做法：Anthropic 一次拿掉一個元件再比較成品（第 5 節的續篇），Grok Bot 團隊登記補丁並追蹤觸發（第 6 節），還沒有獨立驗證。

## 相關頁

- [[AI-自主工作流的實證檢驗]] — **本頁記錄業界主張該怎麼做，該頁檢驗這些主張有多少獨立證據**。特別是本頁「驗證迴路是品質關鍵」一節：該頁證實測試本身可被 agent 篡改（ImpossibleBench、Cursor 稽核），驗證迴路必要但不充分。
- [[Claude-Code-記憶系統六層比較]] — 本頁 context engineering 一節的三類技術（note-taking／agentic memory）正是該頁六層記憶方案的理論依據。
- [[Hermes-Agent]] — 自我進化 agent 實作，其 skill 生成與有界記憶設計可對照本頁的 harness 構件範疇。
- [[LLM-Wiki-知識管理模式]] — 本 vault 的設計原型，屬 structured note-taking／agentic memory 路線的知識庫形態。
- [[Context-優先與多-agent-的適用邊界]] — **直接補救本頁「來源集中 Anthropic」的證據限制**：引入 Cognition（別建多 agent）與 UC Berkeley MAST 失敗實證兩個非 Anthropic 來源，界定多 agent 的適用邊界。
- [[pi-workflow-編排-harness-與本-vault-分野]] — 該頁把 pi-workflow 定位為編排層 prior art，其「編排職能已被 harness 覆蓋」的論點即座落於本頁的 workflows/agents 二分主軸。
- [[Agent-工作流-Pattern-藍本庫]] — **同樣直接補救本頁「來源集中 Anthropic」的證據限制**，但走的是另一條路：引入 CSIRO Data61 經同儕審查的 18-pattern catalogue 作為與 Anthropic 詞彙體系**獨立**的論文級 pattern 來源。該頁另揭一個本頁未標的來源陷阱——LangGraph 的 pattern 頁自承照 Anthropic 那篇重建，不構成獨立印證。
- [[pi-與-OpenCode-v2-比較]]——OpenCode 之外補 pi 這個極簡端點，兩套 harness 的能力與 token 開銷對照。
- [[Lauren-Tan-把糾正寫進程式庫]] — 本頁「非 Anthropic 一手實作分享」表中 Lauren Tan 一列的展開：信任倒金字塔、禁 API／目錄邊界／禁註解等具體做法，以及把這套做成 skill 的 pstack。

## AI Engineer 2026 相關演講

以下逐場深讀頁引用本頁作為脈絡或對照（2026-11-19 批次 ingest），跨場比較見 [[AI-Engineer-演講精華-AI-工作流程]]：[[Ara-Khan-讓-agent-自動爬升-harness-與選題]]、[[Justin-Schroeder-把整個-harness-標準化]]、[[Ayush-Bhardwaj-把-agent-繞路當成-CLI-的-bug-report]]、[[Joey-Wang-agent-量放大後壞掉的周邊系統]]、[[Galletta-與-Felisola-Caso-可信任財務分析-harness-五原則]]。2026-12-17 批次見 [[AI-Engineer-演講精華-Harness-與委派實戰]]：[[Philipp-Schmid-刪掉九成-harness-反而更好]]、[[Tejas-Kumar-從空迴圈建立-coding-agent-harness]]。
