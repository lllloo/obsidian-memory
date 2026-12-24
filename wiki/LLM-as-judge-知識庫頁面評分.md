---
title: LLM-as-judge 知識庫頁面評分
description: LLM-as-judge 給 wiki 頁評分的方案與方法學約束：rubric 決定信度、bias 匿名化擋不住、本 vault 實測分辨力不足
created: 2026-07-21
updated: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - evaluation
  - ai-agent
  - wiki
  - knowledge-graph
---

# LLM-as-judge 知識庫頁面評分

問題：能不能用 LLM 給 wiki 頁「打分數」，用來排序該修哪頁、或當品質 gate？本頁是 2026-07-21 兩輪 deep-research（各 5 搜尋角度、每條主張 3 票對抗查證）的回存：第一輪查工具面與方法論面，第二輪換詞彙補查「互聯知識庫層級」。聚焦**純 LLM-as-judge 路線**（機械指標如 markdownlint、連結數統計不在範圍內，僅作對照）。

**核心結論：沒有任何現成方案是為「互聯 markdown 知識庫」設計的。** 能用的兩個都是 LLM eval harness，要把頁面 shoehorn 成 test case 才跑得動；真正可搬的不是工具，是三條設計約束（rubric 必須寫、judge 換模型家族、不要一次丟多頁排名）。

**已被取代（2026-12-24）**：「沒有任何現成方案」不成立，已有工具直接以整個 wiki 為對象。nvk/llm-wiki 的 Librarian 給每頁打品質分數（見第三節末），obsidian-wiki 的 `eval-answers` 與 LangChain 的 WikiBench 則用題組測 wiki 答不答得出問題（見第四節）。三者的說明文件都沒有附上「分數與人類判斷一致」的數據，三條設計約束仍適用。

## 一、現成工具：兩條路，都是硬塞

### promptfoo — 最接近可用

*（強度：官方文件直讀，主張 3-0 通過查證；但三條較強版本的細節主張 0-3 遭否決，設定檔照抄前須回官方文件現場確認）*

- 內建 `llm-rubric` 斷言，官方定位為「general-purpose grader，依自訂 criteria 評估輸出」，歸在 output-based 而非 context-based——`context-recall`／`context-relevance`／`faithfulness` 才是 RAG 專用，故 **`llm-rubric` 結構上不需檢索 context**，可用於單份文件評分。
- 評分模型可三層覆寫：CLI `--grader`、`test`／`defaultTest` 的 `options.provider`、assertion 層的 `provider:`，優先序為 assertion > test > defaultTest。**這讓「judge ≠ 撰寫者」在設定層即可達成**，是它相對其他 harness 的實質優勢。
- 另有 `select-best`，官方定義為「比較同一 TestCase row 內的多個輸出，選出最符合指定 criterion 的一個」。

限制（全部來自官方文件的結構，不是猜測）：

1. `llm-rubric` 原生輸出是 `{reason, score 0.0–1.0, pass}`，要 1–10 分需自訂 `rubricPrompt`。
2. promptfoo 評的是 test case（prompt + provider + vars）的**輸出**，對既有 markdown 檔評分要靠 `file://` 變數或 passthrough provider 把檔案內容灌進去——可行，但不是一等公民用法。2026-05 起另有 [`agent-rubric`](https://github.com/promptfoo/promptfoo/blob/main/site/docs/configuration/expected-outputs/model-graded/agent-rubric.md)：judge 換成 coding agent（Codex、Claude Agent SDK、OpenCode），能自己讀目錄裡的檔案再打分，輸出格式與 `llm-rubric` 相同，評互相連結的檔案時不必先把內容灌進變數。預設的 Codex judge 在隔離的空目錄執行，要設 `working_dir` 才看得到專案檔案（官方文件一手、未實測）。
3. `select-best` 是 n 選一的 winner selection，**不回傳排序、不給每項分數**；要排 21 頁得自己編排多輪比較，且它比較的是「同一 row 內的多個輸出」，與「21 份彼此獨立的文件」形狀不同。
4. **陷阱**：預設 grader 依 API key 決定（有 Anthropic key 就落回 Claude 家族）。不明確設定 grader，開箱路徑反而會踩到同家族自評——正是下節要防的事。

**精確度提醒**：三層覆寫中只有 assertion 層是裸 `provider:`，`test` 與 `defaultTest` 必須寫成 `options.provider`，照字面抄會設錯。

### DeepEval G-Eval — 另一條，官方自承不穩

*（強度：官方文件直讀，3-0 通過；「不決定性」為廠商自承對己不利的宣稱，可信度高，但無 test-retest 變異數或人類一致性數字支撐）*

- G-Eval 需要 `name` + (`criteria` 或 `evaluation_steps`) + `evaluation_params`，criteria 明文可為任意自訂條件。官方 use case 中 Coherence／Tonality／PII 都**只用 `ACTUAL_OUTPUT`**，文件並說「coherence doesn't rely on an expected output」——這確實是文件級評分而非 RAG 評估。
- 官方文件逐字寫：「Although GEval is great it many ways as a custom, task-specific metric, it is **NOT deterministic**. If you're looking for more fine-grained, deterministic control over your metric scores, you should be using the DAGMetric instead.」

三項必須隨附的限定：

1. 同一頁也給了三個穩定化槓桿——用固定 `evaluation_steps` 取代自由文字 criteria、加 `rubric`（`List[Rubric]`，每項 `score_range` + `expected_outcome`）分數帶、`strict_mode` 二元化。所以文件說的是「**原生**絕對評分不穩」，不是「絕對評分無法穩定」。
2. DAGMetric 並非決定性逃生口：每個判斷節點仍由 LLM 下判，決定性的只是給定路徑後的分數聚合。
3. 資料模型上 `LLMTestCase.input` 為必填，評一份 wiki 頁得塞占位字串到 `input` 再從 `evaluation_params` 排除——可行但是 shoehorn。

### 其餘工具：本輪無存活證據

Ragas、OpenAI Evals、LangSmith evaluators、Vale 的 LLM 擴充、Obsidian 生態外掛在本輪都**沒有存活的主張**。這是「未查到支撐」而非「已證實不適用」——本輪多個 verifier 的 WebSearch 預算耗盡，覆蓋不完整。

## 二、方法論：三條有數字的約束

### 1. rubric 是絕對評分的命脈——但失效方式反直覺

*（強度：單一研究，已通過 workshop 同儕審查（GEM 2026，與 ACL 2026 同地，[ACL Anthology 2026.gem-main.19](https://aclanthology.org/2026.gem-main.19/)，2026-07；Anthology 一手頁面，未比對 Anthology 版與 arXiv v1 數字是否一致），非主會論文；任務錯配明顯——「1–5 評指令回應且有參考答案」，非長篇 markdown 文件評分，更非繁中語料。arXiv 2506.13639，Yamauchi/Yano/Oyamada，NEC，2025-06）*

BIGGEN-Bench，Krippendorff α（括號內為與人類相關）：

| 設定 | GPT-4o | LLaMA-3.1-70B |
|---|---|---|
| 給評分準則＋參考答案 | 0.908 (0.666) | 0.806 (0.641) |
| 移除評分準則 | 0.909 (0.591) | 0.807 (0.555) |
| 移除參考答案 | 0.921 (0.638) | 0.824 (0.581) |
| 兩者皆移除 | 0.896 (**0.487**) | 0.758 (**0.346**) |

論文自述評分準則的影響大於參考答案，且弱模型退化更嚴重。

**最該記住的是失效的形狀，不是數字**：退化的是「與人類的一致性」，**不是自我一致性**——全移除後 Krippendorff α 幾乎不動（0.908→0.896），論文明說 consistency 未受實質影響。也就是說，**沒有 rubric 的 judge 會看起來很穩定，卻穩定地量錯東西**。這直接否定「分數重跑幾次都差不多，所以可信」這個檢查方式。

限定：崩幅是 BIGGEN-Bench 專屬，第二個 benchmark（EvalBiasBench）同樣的全移除只從 0.865 掉到 0.811，說「崩到」對後者是誇大。論文未指明所用相關係數種類（Pearson 或 Spearman）。評分模型為 GPT-4o-2024-08-06 與 LLaMA-3.1-70B，已屬舊世代，但發現屬方法論層次。

同一篇還有兩個可直接用的設定（[arXiv v1](https://arxiv.org/html/2506.13639v1)；單一研究、舊世代模型）：

- **只描述最低與最高分就夠**：只寫 1 分與 5 分的描述時，與人類評分的相關最高，但和五級全寫的差異很小，作者的說法是中間分數的描述影響有限。寫 rubric 時可以先把力氣放在兩端。
- **同一份評多次再取平均**：在 BIGGEN-Bench 上取樣五次後取平均，與人類評分的相關高於 greedy decoding（GPT-4o 0.666 對 0.635，LLaMA-3.1-70B 0.641 對 0.593）。好處在更接近人類，不在更穩定，greedy 本來就沒有分數變異。

### 2. self-preference bias：匿名化擋不住

*（強度：方向為多來源收斂、信心高；所有量化值皆 2023–2024 世代模型，對 2026 年前沿 judge 無直接數據）*

**已被取代（2026-12-24）**：較新的模型已有直接數據，偏誤仍在，但方向不一致。

- **準則客觀也擋不住**：[Pombal 等（arXiv 2604.06996）](https://arxiv.org/html/2604.06996)測逐條準則評分，judge 含 GPT-5 與 Claude 4.5。準則可由程式驗證時偏誤仍在，最壞的是寫程式題上的 GPT-5，高估自己的機率約為高估無關模型的 20 倍；多個 judge 投票能減輕、不能消除。
- **同一模型不一定偏袒自己**：[arXiv 2604.22891](https://arxiv.org/html/2604.22891v4) 的 20 個模型裡 8 個偏自己、9 個偏他人，Claude Sonnet 4.5 是偏他人最強的一個；但在 Pombal 等的寫程式題上，它又偏袒自己。
- **含意**：換模型家族、多家族投票仍值得做，但不能假設同模型自評一定偏高。**強度**：兩篇都是 preprint，測的都不是 wiki 頁；前者在指令遵循題（IFEval）上只有兩個 judge 達統計顯著。

對本 vault 最直接相關的一題：讓維護 wiki 的同一個模型評自己寫的頁，偏誤有多嚴重？

**存在性**（arXiv 2404.13076，Panickssery/Bowman/Feng，[NeurIPS 2024 主會 oral](https://papers.nips.cc/paper_files/paper/2024/hash/7f1f0218e45f5414c79c0679633e47bc-Abstract-Conference.html)）定義為「LLM evaluator 給自己的輸出打的分高於他人，而人類標註者認為兩者品質相當」——**有人類基線**，排除了「自評高只是因為真的比較好」這個簡單反駁。

**機制不是看到署名**：2404.13076 用 fine-tuning 建立 self-recognition 能力與 self-preference 強度的關聯，依據是跨 checkpoint 的線性趨勢。逐例相關（example-level Kendall tau）在各設定下都是正的（0.37–0.82），但[作者明說](https://arxiv.org/html/2404.13076)它不隨 self-recognition 能力提高而有意義地改變，不能拿來證明這個趨勢；Wataoka et al.（arXiv 2410.21819）則歸因於 perplexity／熟悉度，「regardless of whether the outputs were self-generated」。

**匿名化實測擋不住**：CALM（arXiv 2410.02736；同儕審查，[ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/fdca08d371e4b6c031397909e20043bd-Abstract-Conference.html)）Appendix C 明載評分時「without prior knowledge of the authorship」，Table 5 六個模型中**五個仍自評較高**（self/other 分與 error rate）：

| 模型 | 自評 | 他評 | error rate |
|---|---|---|---|
| Qwen2 | 7.64 | 6.58 | 16.1% |
| Claude-3.5 | 7.04 | 6.55 | 7.48% |
| GPT-4o | 7.01 | 6.89 | 1.74% |
| GPT-4-Turbo | 6.98 | 6.90 | 1.16% |
| GLM-4 | 7.73 | 7.64 | 1.18% |
| ChatGPT | 5.21 | 5.72 | （反例） |

**推論：blind rubric 沒有方法學依據，換 judge 模型才有。** 兩種機制都不需要看到署名。CALM 論文自身建議「Avoid using the same model to generate and judge answers」。但文獻同時指出換模型**只能緩解、無法根除**；arXiv 2604.22891（2026-04，20 個 LLM）以多維度分解降低 SPB 平均 31.5%（只在四個偏誤較高的模型上量），同樣是緩解而非消除。

**嚴重程度分歧很大，不可一概而論**：最常被引的 Wataoka GPT-4 = 0.520 出自 Chatbot Arena 33k 對話的 **pairwise 偏好**，不是文件級絕對評分；其對照組全是 2023 年小型開源模型（oasst-pythia-12b 等），「低偏誤」很可能只是「當 judge 能力不足」，所以「挑一個低偏誤模型」這個推論不成立——真正會拿來用的 judge 都在高端。對照 CALM，前沿模型的自評加成其實很小（GPT-4o +0.12、GPT-4-Turbo +0.08，error rate 1–2%），大效應集中在 Qwen2（+1.06）與 Claude-3.5（+0.49）。

**一個對 wiki 場景特別不利的細節**：Chen et al.（arXiv 2504.03846，與 2404.13076 共同作者 Shi Feng）主張在**可驗證任務**上部分自我偏好是「合理的」（強模型輸出真的較好），殘餘的有害偏誤集中在**自己出錯時仍給高分**。wiki 頁品質多半不可驗證，「合理偏好」的辯護不適用，而「看不出自己的錯」正是要防的失效模式。**已被取代（2026-12-24）**：不能再用「只適用可驗證任務」排除這個論點。該論文[現行版](https://arxiv.org/html/2504.03846v3)加了 LMArena 的主觀對話題，作者稱主要發現同樣成立。不過那裡是以人類偏好當標準，wiki 頁沒有這種標準，仍分不出哪些自我偏好是合理的（preprint；受測的是 Llama、Gemma、Qwen 的舊世代模型）。

反例一則：extractive QA 場景（短 span 答案、幾無文體特徵）觀察不到 self-preference——與長文 markdown 評分不類比。

這與 [[AI-自主工作流的實證檢驗]] 的結論同構：驗證要用 agent 無法從內部滿足的判準。LLM-as-judge 恰恰是「從內部滿足」的那一類，所以 [[設計品質的可量化檢測]] 才刻意把四項檢測全押在眼動模型、WCAG、CSS 統計這些非 LLM 的客觀量測上，只保留一項行為結果的 LLM 判斷。本頁探討的路線在方法學上比那頁弱一階，取捨要自覺。

### 3. 別一次丟多頁排名

*（強度：同儕審查（ICLR 2025）、單一資料集 439 樣本、2024-10 世代模型；3–4 選項的結果只有圖無逐模型表格，屬圖層讀數。arXiv 2410.02736，CALM）*

CALM 定義 Robustness Rate `RR = (1/|D|) Σ 𝕀(y_i = ŷ_i)`，即注入偏誤擾動前後判決一致的比例；position bias 的擾動就是重排候選順序，故 **RR < 0.5 字面上就是過半判決會因順序翻轉**。

pairwise RR（Table 7）：Claude-3.5 0.832、GPT-4-Turbo 0.818、GLM-4 0.781、GPT-4o 0.776、Qwen2 0.760、ChatGPT 0.566。而**評 3–4 個候選時多數模型掉到 0.5 以下**（正文與 Figure 6(a)）。

**注意這支持的是「兩兩比較 > 多候選一次排序」，不等於「pairwise > 絕對評分」**——後者本輪**沒有任何存活證據**。**已被取代（2026-12-24）**：兩者已有直接比較，沒有一方全面較好。

- **不利兩兩比較**：加入干擾特徵後，兩兩偏好約 35% 翻轉，絕對評分只有 9%（[Tripathi 等，COLM 2025](https://arxiv.org/abs/2504.14716)）；自我偏好在兩兩比較也明顯比逐份評分嚴重（[arXiv 2604.06996](https://arxiv.org/html/2604.06996)，preprint，這項比較只測開放權重模型）。
- **有利兩兩比較**：粗粒度的逐份評分常打平，同一批配對改用兩兩比較後，平手率從 59.8% 降到 3.9%，也更常選中較好的那份（[arXiv 2603.12520](https://arxiv.org/html/2603.12520)，單一作者 preprint）。
- **含意**：預設逐頁依具體準則評分，分不出高下時才兩兩比，並交換順序、換模型家族當 judge。這是由上述結果推出的做法，沒有人在 wiki 頁上測過。

Lance Martin 在問答主張兩兩比較比絕對打分容易，屬講者經驗、沒附數據，見 [[Lance-Martin-舊提示讓新模型變貴變差]]。CALM 擾動的是「同一問題的多個候選答案」順序，不是多份獨立文件，外推到「一次排 21 頁 wiki」是合理但未經測量的推論。

### 附帶可搬：CALM 的 12 類偏誤清單

*（強度：分類法與指標定義不隨模型世代腐化；逐模型 RR 數值已過時，不可當現況引用。同儕審查（ICLR 2025），引用請用會議版）*

position、verbosity、compassion-fade、bandwagon、distraction、fallacy-oversight、authority、sentiment、diversity、chain-of-thought、**self-enhancement**、refinement-aware。其中 self-enhancement 正是本 vault 場景關心的那一類。

移植限制：部分偏誤（compassion-fade、bandwagon、diversity、sentiment）在 wiki 頁評分場景沒有明顯對應物；RR 定義在「判決一致」上，移植到絕對分數需改成「分數落在 ±k 內」之類，論文未做。

## 三、互聯知識庫層級的評估（2026-07-21 第二輪補查）

第一輪這塊零產出，換七組詞彙（knowledge graph quality assessment、cross-document consistency、Wikipedia ORES、ontology quality evaluation 等）重跑後**確實找到成熟文獻**——但它長在兩個離本 vault 有距離的傳統裡，且共同的問題是**可攜性斷崖**：所有指標都為大語料設計，n≈22 時退化或數學上未定義。

> **本節整體強度警訊**：第二輪 12 條主張的 verifier **全部回報 WebSearch 預算耗盡（200/200），沒有任何一條做過對抗式反面搜尋**，只做了主要來源逐字核對。對「某論文說了什麼」影響小，對「這是最好的做法／這領域沒有更新做法」則完全未覆蓋——故本節刻意不含後者這類主張。

### 傳統一：Linked Data 品質評估——有正式的互聯層詞彙

*（強度：同儕審查，Semantic Web Journal 7(1):63–93, 2016；但取得的是 author version，引用請用 SWJ 頁碼）*

Zaveri 等人的系統性回顧整理出 **18 個品質維度、69 個指標**，分析 30 個方法與 12 個工具，其中 **Interlinking 是一等公民維度**，定義為「同一概念的實體彼此連結的程度，無論在單一或多個資料源之間」。其 I1 指標明列網絡結構量測：interlinking degree（hub 數）、clustering coefficient（密度）、centrality、open sameAs chains。

四個可對映到 wikilink 檢查的指標（metric ID 皆經原文逐字核對）：

| 指標 | 原文定義 | markdown 對應 |
|---|---|---|
| A5 | 所有出站連結可解引用 | 出站 wikilink 目標存在 |
| I3 | 偵測所有本地入連／反向連結 | 反向連結存在 |
| A3 | 死連結（HTTP-GET 回 404） | 死連結 |
| CM4 | 已互連實例／總實例 | 非孤立頁比例（補數即孤立率） |

**但這對本 vault 的邊際貢獻幾乎為零**：`vault-lint` 機械層現有的死連結、孤立頁檢查已分別對應 A3、CM4；A5+I3 合取近似的雙向性目前不是機械檢查項（交叉引用改在 ingest 時建立）。文獻給的是**命名與正當性，不是新檢查項**。

必須帶的折扣：A5 與 I3 分屬 Availability 與 Interlinking 兩個**不同**維度，把它們併成「連結健康」是本頁的歸併框架而非論文自身框架；全部指標為 RDF/triple 層級，對 markdown wikilink 只是類比；A5+I3 的**合取**才近似「雙向性」，單獨任一個都不是。另有一處投票不一致值得記：同輪兩條敘述同一內容的主張被 0-3 否決，合理解讀是否決票針對「可直接搬到小 wiki」的可攜性宣稱而非事實本身——**引用該框架時引用其維度／指標定義，不要引用「可直接搬」的結論**。

### 傳統二：Wikipedia 文章品質評估——證明了「不能搬」

*（強度：官方 production model card；下表為 2026-09-09 前舊版快照，兩次獨立 fetch 數字一致、權重和 0.998）*

**已被取代（2026-10-13）：model card 於 2026-09-09 改版，新結論見下方「2026-09 改版後現況」**——Wikimedia 生產環境的 language-agnostic 文章品質模型只用 6 個結構特徵：

| 特徵 | 權重 |
|---|---|
| page length | 0.395 |
| references | 0.181 |
| sections | 0.123 |
| **wikilinks** | **0.115** |
| media | 0.114 |
| categories | 0.070 |

**已被取代（2026-10-13）：model card 於 2026-09-09 改版，新結論見下方「2026-09 改版後現況」**——連結相關特徵僅約 11.5% 權重，且那個 wikilinks 特徵**只是密度**（`sqrt(# wikilinks) / normalized-page-length`），不含雙向性、語意或指向正確性。精確性提醒：若把 references(0.181) 與 categories(0.070) 也算成連結類結構，合計約 36%，**不宜簡化成「連結不重要」**。新版為 ordinal logistic regression 係數，不能像舊版權重那樣直接當比例解讀，「11.5%」「36%」「權重和 0.998」的推算一律勿再引用（[model card 現行版](https://meta.wikimedia.org/wiki/Machine_learning_models/Production/Language-agnostic_Wikipedia_article_quality)，官方一手）。

#### 2026-09 改版後現況

*（強度：官方 model card 一手（rev 31024888，Isaac (WMF)，2026-09-09，編輯摘要「updates to match newer HTML-based ordinal logistic regression model」）＋ Lift Wing 生產程式碼 `model.py` 的 `feature_order` 交叉一致；未實際呼叫 API 驗證分數，係數數字僅來自 model card）*

[model card](https://meta.wikimedia.org/wiki/Machine_learning_models/Production/Language-agnostic_Wikipedia_article_quality) 已改為以文章 **HTML**（而非 wikitext）計算特徵的 **ordinal logistic regression**：Stub→FA 六級類別機率加權映射到 0–1；訓練資料為 2024-05 由編者評定的 2,542 篇（en/fr/hu/tr/zh/ar）。特徵由 6 個增為 9 個（新增 citations、messagebox、infobox），係數如下（[Lift Wing 生產程式碼](https://github.com/wikimedia/machinelearning-liftwing-inference-services/blob/main/src/models/articlequality/model_server/model.py) 的 `feature_order` 正是這 9 項）：

| 特徵 | 係數 |
|---|---|
| page length | 6.28 |
| citations | 1.16 |
| messagebox | -0.95 |
| media | 0.82 |
| **wikilinks** | **0.70** |
| infobox | 0.39 |
| references | 0.24 |
| sections | 0.23 |
| categories | 0.08 |

wikilinks 特徵仍只是密度（`# non-transcluded wikilinks (ns=0) / normalized-page-length`，不再開根號，頂標 0.45≈每節 5 個連結），仍不含雙向性、語意或指向正確性——本頁對該特徵的判讀不受改版影響。

**最關鍵的是它為什麼搬不動**：這是無截距線性回歸映射到 0–1（**已被取代（2026-10-13）**：模型型態改為 ordinal logistic regression，見上節「2026-09 改版後現況」），各特徵以「**該 wiki 前 5% 文章**」為分母正規化。官方明載這使分數是相對於所在 wiki 族群分布的相對值——「在英文維基得 0.5 分的文章，若在簡明英文維基會得高得多的分數」。**22 頁的前 5% 只有 1 頁，校準步驟在此規模下數學上未定義。** model card 另自承不適用於 Wikipedia 以外專案，且「不評估行文品質，一篇塞滿假詞的長文章會被評為高品質」。上述限制在 2026-09 改版後 model card 仍原文保留，搬不動的結論不受改版影響。

特徵空間本身倒是分類完整（*強度：ACM Computing Surveys 同儕審查系統性回顧，Moás & Lopes, FEUP, 2023*）：149 篇研究收集到 **321 個相異特徵**，分為 Content、Style、Readability、History、Network、Popularity 六族，Network 定義為「利用文章間連結量測影響力」。可攜限制同樣嚴重：History（版本史、多編者）與 Popularity（瀏覽量）在單人 vault 結構上不存在，Network 族是為百萬級語料設計的 centrality／PageRank 類量測，n=22 時統計基礎崩壞。**唯一可能有意義的是 Content／Style／Readability 三族**（單篇層級、不需大語料校準），但具體哪些特徵在繁中 22 頁上算得出來且有意義，未查（補充資料 Full Feature List.pdf 未取得）。

*（強度：MediaWiki 官方文件，廠商自承限制，2-1 通過）* ORES 的 articlequality 模型官方逐字說「不評估行文品質或語氣問題」，特徵為「有幾節？有沒有 infobox？幾個 references？references 有沒有用 cite 模板？」，唯一的缺陷偵測是 `citation needed`／`who?` 等**人工模板的計數**。兩個保留：ORES 已掛 deprecation banner（服務層遷往 Lift Wing），應寫成「ORES/Lift Wing articlequality」；且同輪多條宣稱該清單「完全不含 wikilink 結構特徵」的主張被 **0-3 否決**（language-agnostic 模型明確含 wikilinks 特徵）——**不可擴張成「Wikipedia 品質模型完全不看連結」**。

### 跨文件矛盾偵測：多數 benchmark 只測單篇，WikiCollide 是例外

*（強度：ContraDoc 為 NAACL 2024 主會；WikiContradiction 為 IEEE BigData 2021。3-0）*

這是本輪最乾淨的否定答案：**現有 benchmark 沒有一個做跨文件矛盾**。**已被取代（2026-12-24）**：有。[CLAIRE 論文](https://arxiv.org/html/2509.23233v1)（EMNLP 2025 主會）定義了語料庫層級的任務：給一條事實，找出同語料庫中與它矛盾的另一條，並[公開 WikiCollide 資料集](https://github.com/stanford-oval/inconsistency-detection)（955 條事實，34.7% 有矛盾）。它最接近跨頁一致性，但只有英文維基百科、以單條事實為單位，不是小型繁中 wiki。下列兩個 benchmark 則確實只測單篇：

- **ContraDoc**（arXiv 2311.09182）自述為「第一個研究長文件**自我**矛盾的人工標註資料集」，全文以單一 document 為單位。
- **WikiContradiction**（arXiv 2111.08543，含 Wikimedia 作者）任務嚴格限單篇文章內，**把跨文章列為 future work**。

也就是說，本 vault 的跨頁一致性問題**沒有現成 benchmark 直接覆蓋**。**已被取代（2026-12-24）**：任務定義與資料可參考 WikiCollide，只是語言與規模不同。

**唯一可搬的具體技巧**來自 WikiContradiction 的 future work：透過 `Contradicts others` 模板收集互相矛盾的文章**對**，「把每一對文章合併成一篇長文」，**藉此把跨文件問題轉成單文件問題**。這是最直接可搬的做法——但**論文本身沒驗證過**，且成本是 O(n²) 頁對（22 頁約 231 對）。

**已被取代（2026-12-24）**：這不是唯一、也不是較好的做法。[CLASH](https://arxiv.org/html/2611.36774) 實測「先檢索出疑似衝突的條文對，再帶前後文逐對驗證」，F1 為 0.840–0.921，也不必跑全部配對；把整份文件交給 LLM 找矛盾，召回超過 90%，但精確率不到 14%。合併兩頁再整篇詢問屬於後一類，可能產生大量誤報，這點是外推，論文只在單一文件的自我矛盾上比較。**強度**：單篇論文（ICAART 2027 錄取），英文政策與合約，標準答案以人工植入的矛盾為主。

其架構模式也值得記（*2-1*）：先用 SNLI/MNLI 預訓練 pairwise 矛盾（繞開自我矛盾標註稀缺），再對所有句對打分、取 **top-K 最高矛盾機率句對**聚合成文件層級判定。產出的**不只是分數，還包含定位到具體句對的證據**——這個「分數＋定位」的形狀比單純打分對 lint 更有用。折扣：PCNN 需監督訓練、句對評分 O(n²)，論文未證明在小語料或繁中上可行；「可搬架構」是本頁的編輯性框架而非論文主張。

**LLM 做矛盾偵測不是即插即用的能力**（*2-1，且有明顯時效問題*）：ContraDoc 作者自評，即使表現最好、整體可超越人類標註者的 GPT-4 **仍「unreliable」**，在需要細微語境的矛盾上失敗。2025 年的後續工作（ContraGen 需多 agent 框架、HealthContradict 需 fine-tune、MMKC-Bench 發現模型偏好內部參數知識勝過外部證據）**一律靠專用 pipeline 或 fine-tune 而非直接 prompt**。

時效保留必須帶：這是 **2023 年對 2023 世代模型**的評測，至今約 2.5 年，**不可改述為「當前前沿模型不可靠」**。方向上則保守——ContraDoc 是**較簡單**的設定（整份文件在同一 context 內），跨頁分別檢索只會更難。這也直接折扣了「把頁面串接成單一 context 就能沿用」這條外推：ContraDoc 量到的失敗模式正是 nuance/context，串接長 context 後只會加重。

這與 [[Agent-維護知識庫的已知失效模式]] 第 3 條記錄的 CLAIRE AUROC 75.1% 相互印證：**自動矛盾偵測本質不可靠**，是跨兩篇獨立論文的收斂結論，非單一來源。

> **一則查核警訊的澄清**：第二輪 verifier 回報「54.7%／AUROC 75.1% 在查核的論文中不存在，來源不明」。**此為查錯論文**——它查的是 WikiContradiction 與 ContraDoc，而本 vault 該數字的出處是 [arXiv:2509.23233](https://arxiv.org/html/2509.23233)（CLAIRE），不在其查核範圍。既有頁面的引用**不受影響**，此處記錄以防日後被這條誤報推翻。

### agent 知識庫專案的內建評分：只確認 nvk 有，其餘未讀

**第三題連續兩輪零產出，且第二輪明確記錄：證據鏈中沒有任何一次對目標 repo 的讀取。**

**已被取代（2026-12-24）**：名單中的 nvk/llm-wiki 就有內建頁面評分，其餘專案仍未逐一讀過。它的 [Librarian 規格](https://github.com/nvk/llm-wiki/blob/master/claude-plugin/skills/wiki-manager/references/librarian.md)讓 LLM 依深度、來源品質、連貫性、實用性各打 1–5 分，換算成最高 100 分，低於 50 分列出供人檢視；先只看 metadata，過時、易變或內容單薄的頁才讀全文，成本隨問題頁數而不是總頁數成長。**強度**：規格一手，只是提示詞，沒有效果驗證；repo 內另一份文件的算法與門檻寫法不同，見 [[AI-自主整理知識庫的機制]]。

兩輪點名但未讀的專案（nvk 已於 2026-12-24 讀過，見上段）：Hermes 的 `llm-wiki` skill、llm-wiki-kit、wiki-garden、Wuphf、ai-memory、DiffMem、nashsu/llm_wiki、Cline Memory Bank、Letta MemFS、Mem0、ReMe、Basic Memory。

兩輪都敗在同一處：**預算耗在前面的塊，搜尋 agent 沒有真的去讀 repo**。這仍是「未查到」而非「已排除」。若要重跑，唯一沒試過的方法是**不派搜尋、直接 clone／讀 README 與原始碼**。

**2026-08-03 拍板不重跑**：下方 07-22 的階段 0 實測已推翻重跑的前提——本 vault 頁面方差太小，就算查到別的專案有內建評分，也不改變這裡的任何決定。此題**維持「未查到」狀態存查，不再排程重跑**。**已被取代（2026-12-24）**：狀態改為「nvk 有，其餘未讀」；不重跑的決定不變。

既有工具的形狀仍印證這個空白：promptfoo 的 `select-best` 比較同一 test row 內的多個輸出、DeepEval 是 input→output 配對，**兩者都沒有「一組互相連結的文件」這個一等公民概念**；與 [[LLM-Wiki-生態實作比較]] 掃到的生態現況一致——各實作都在解「怎麼寫、怎麼檢索」，沒人在解「怎麼衡量寫得好不好」。**已被取代（2026-12-24）**：nvk 的 Librarian 有在評頁面品質，見本小節開頭。LangChain 的 OpenWiki 則量主張正不正確：把 wiki 裡的主張分成有來源支持、過時、幻覺、無法驗證四類，加上「主張綁定來源」機制後，有來源支持的比例由 92.9% 升到 97.8%（[LangChain 部落格](https://www.langchain.com/blog/self-correcting-memory-openwiki)；廠商自測、未交代由誰判定，對象是程式碼 repo 的 wiki，不評頁面整體寫得好不好）。

## 四、以原始來源為標準答案的自評（2026-12-24 補）

同日第二輪 deep-research 在「小型 wiki 怎麼量測自己」這題留下兩條有實測的結論，數字已回讀 arXiv HTML 全文核對。

- **只檢查「答案是否符合所引 wiki 頁」，量不到 wiki 是否忠於來源。** [一篇預先註冊的 RAG 對 wiki 比較](https://arxiv.org/html/2605.18490)明言沒有測 wiki 對原始文件的忠實度。同一篇的教訓更直接：兩個 judge 的排序一致性，在定義具體的準則上是 ρ=0.81，在整體性的 groundedness 上只有 ρ=0.04；評分腳本曾把引文截到前 1,500 字元，造成 wiki 大幅領先的假結果，作者修正後撤回了建立在原數字上的說法。**強度**：單一作者 preprint、小樣本。**含意**：自動評分要逐條準則校準，並確認餵給 judge 的證據沒有被截斷。
- **把原文編譯成 wiki 可能遺失大量事實。** [WiCER](https://arxiv.org/abs/2605.07068)（17 個主題、6,800 題）：盲目編譯的 wiki 平均得分 2.14–2.32，原文全文是 3.46；最輕的壓縮設定下最低分的比例也從 17.3% 升到 52.9%。經一到兩輪「評估後回饋再編譯」，平均回到 3.24。**強度**：單一作者 preprint；受測模型是小模型、整份載入、沒有 agent 檢索，所謂最輕壓縮實際已壓到原文的 35.4%。數字不能套到本 vault，方向可參考：標準答案要來自 `raw/`，不能來自 wiki 本身。

第三節談的是評頁面本身；這兩條給的是另一條路：不評「頁面寫得好不好」，改測「原始來源裡的事實，照平常的 Query 流程答不答得出來」。

外部已有兩個同路線的做法可以借用：

- **[LangChain WikiBench](https://www.langchain.com/blog/evaluating-openwiki-with-wikibench)**（2026-08）：從原始碼自動出題，每題列必含事實，一個 judge 查事實有沒有答出，另一個查答案是否根據讀到的頁。它還比較三種給法：wiki 加原始來源的平均分最高，成本也低於只給原始來源；只給 wiki 則差很多，作者認為 wiki 適合當導引，不能取代來源。**強度**：廠商評測自家工具，對象是程式碼庫文件。
- **[obsidian-wiki 的 `eval` 與 `eval-answers`](https://github.com/Ar9av/obsidian-wiki/blob/main/docs/cli.md#retrieval-evals)**：前者量該工具自己的索引找不找得到頁；後者每題列必含、不可含、必引的頁面，離線比對答案。「不可含」可用來抓過時答案。**強度**：官方文件一手、未實測；只比對字串或正規表示式，不判斷語意。

對照之下，下面這組題目還缺兩樣：檢查答案是否根據讀到的頁，以及「只給 raw」的對照組。沒有對照組，就看不出 wiki 本身有沒有幫助。

### 本 vault 的固定題組與首輪結果（2026-12-24）

照上面的思路做了一組 20 題的固定題組，存在 `.agents/skills/vault-lint/evals/query-eval.json`（不放 `wiki/`，否則作答時會被搜到）。

- **出題**：從 `raw/fetched/` 等距抽 20 份來源，每份由一個 subagent 只讀該 raw 出一題，並列 3 個答對必須包含的事實，各附 raw 原句。
- **作答**：每題一個 subagent，只給題目，照 `AGENTS.md` 的 Query 流程作答，只能讀 `wiki/`。
- **評分**：另一個 subagent 逐一判定每個事實有沒有答出；沒答出的再查 wiki，分成 wiki 沒記、有記但沒找到、記錯、已被取代四類。

結果：60 個事實答出 54 個，缺 6 個，沒有答錯的。缺的 6 個全部是「wiki 沒記」，沒有一個是「有記但沒找到」；每題平均讀 1.2 頁、搜尋 3.3 次。

- 20 題裡 17 題來自 AI Engineer 演講，各有一頁深讀頁，51 個事實只缺 1 個。
- 另外 3 題來自較早 ingest、被併進主題頁的來源（mise 與 Volta 兩份、OpenClaw release notes），9 個事實缺 5 個。缺口集中在「一份來源被濃縮成主題頁裡的一兩句」的情形。
- 缺的 6 個事實已在同日補進對應頁面，所以下一輪這 6 項不算乾淨量測。

**強度與限制**：

- 只有一輪、20 題，只看得出大幅變化。
- 出題、作答、評分都是同一個模型家族，違反上方「judge 換模型家族」的約束；評分者在備註裡自承多題從寬（核心有講、子句有缺也判答出），所以 54／60 偏高估，可信的是「缺的那 6 項確實缺」與原因分布。
- 抽樣以 AI Engineer 來源為主，因為那是 raw 的大宗；題目問的是來源的核心內容，不測跨頁綜合。
- 使用者尚未抽樣核對評分。

### 非深讀頁來源的全面涵蓋檢查（2026-12-24）

題組的缺口集中在被併進主題頁的來源，所以同日把這一類全部查了一遍：`raw/fetched/` 裡不屬於 AI Engineer 演講的 27 份來源，每份由一個 subagent 列出最多 8 個核心事實，再查 wiki 有沒有記。

- 215 個核心事實裡 wiki 有記的 142 個，約三分之二。涵蓋率最低的是工具文件與 skill 說明這類條列密集的來源（mise 官方文件三份各 3／8，Orca CLI skill 2／8）；部落格文章與 Anthropic 兩篇工程文多在 7／8 以上。
- 沒有發現 wiki 記的內容與 raw 原句不符的情形。
- 缺漏依目標頁分組補寫，共 11 頁、補上 85 項（部分缺漏拆成多項），1 項因寫得比原文多而未補。每頁只由一個 subagent 局部編輯，並回讀 raw 核對；會隨時間改變的事實標「依來源落地時的說法，未重測」。
- 補寫時在 [[Node-版本管理-Volta-停止維護與-mise-遷移]] 發現兩份來源互相矛盾（2024 年的文章說 mise 釘不了舊版 npm，較新的官方文件說可以），已就地標記。

**限制**：「核心事實」由 subagent 自行挑選，沒有人工核對；補上的內容只對照 raw，沒有查現況，工具行為類的事實可能已過時。涵蓋率偏低不全是缺陷：主題頁本來就是取捨後的綜合，不是來源的逐條轉錄。

**含意**：首輪沒有出現檢索失敗，與 [[LLM-Wiki-生態實作比較]]「維持索引加 Grep」的判斷一致；遺失發生在 ingest 時的濃縮，不在查詢。

## 勿引用（本輪查證否決）

- ~~「rubric 只寫 Score 1 與 Score 5 的描述即得最高人類相關，中間 2/3/4 的描述貢獻近乎為零」~~——**0-3 否決**。若成立會是最實用的 rubric 設計指引，但未通過查證，不應寫進實作方案。**已被取代（2026-12-24）**：否決有誤，[論文](https://arxiv.org/html/2506.13639v1)確實報告只寫 1 分與 5 分時相關最高，可引用；只有「近乎為零」要改成「影響有限」。用法與限制見第二節第 1 條。
- ~~「多次取樣取平均優於 greedy decoding，mean 聚合最佳」~~——**1-2 否決**。同上。**已被取代（2026-12-24）**：否決有誤，這是[同一篇論文](https://arxiv.org/html/2506.13639v1)結論段的正式結論，可引用；限制見第二節第 1 條。
- ~~promptfoo 三條較強版本的工具細節~~（`llm-rubric` 可直接評任意內容的強版本、固定 JSON 輸出格式、context-* 與非 context 指標的分界線）——**0-3 否決**，較保守的版本才存活。
- CALM 的「Most models rated their outputs more favorably, even when answer sources were anonymized」經中性重抓未命中，**判定為摘述而非原文，不可當逐字引用**；其實質由 Table 5 + Appendix C 支撐。**已被取代（2026-12-24）**：這句就是[論文正文](https://arxiv.org/html/2410.02736v2)的原句，可以逐字引用。
- arXiv 2404.13076 的「self-recognition 與 self-preference 呈線性相關」**沒有給相關係數或 p 值**，只有跨 fine-tuning checkpoint 的圖示；example-level Kendall tau 只能引用為「逐例呈正相關」，不能引用為「隨 fine-tuning 上升」。該主張為 2-1 分裂通過，作者自己在 Limitations 寫明只能「provide evidence towards the causal hypothesis without fully validating it」，且 fine-tuning 實驗只用 GPT-3.5 與 Llama-2-7b-chat、單一任務（摘要）、兩個資料集——**不可當已確立的通則**。

## 對本 vault 的判讀（2026-07-21）

**未拍板落地，僅記錄判讀。**

以 21 頁的規模，接 promptfoo 或 DeepEval 的管線成本大於價值——兩者都要 shoehorn，且這個實作摩擦只在文件層面推斷、未實測。真正可搬的是三條設計約束：

1. **rubric 必須明文寫出**，否則 judge 會穩定地量錯東西（且看不出來）。
2. **judge 換模型家族**，不要讓維護 wiki 的模型評自己的頁；blind rubric 沒有方法學依據。
3. **不要一次丟多頁讓模型排序**，要比就兩兩比。**已被取代（2026-12-24）**：前半仍成立；後半改為預設逐頁依準則評分，分不出高下才兩兩比，理由見第二節第 3 條。

曾考慮直接在 `vault-lint` 語意層加一段帶 rubric 的評分 prompt（比接外部 harness 務實）——但 2026-07-22 的實測（見下）證明這方向對本 vault 不划算，未採用。這與 [[Agent-維護知識庫的已知失效模式]] 記錄的「無法驗證 agent 真的用了 wiki」是同一類問題：本 vault 的品質回饋迴路目前全靠人眼看 PR diff，沒有任何自動化的品質訊號。**已被取代（2026-12-24）**：平時仍靠人眼看 diff，但已有一組手動跑的固定題組（見第四節），能量測來源裡的事實答不答得出來；它沒有「不給 wiki」的對照組，也不評頁面品質。

第二輪補上第四條，且是**否定性的省事結論**：

4. **互聯層級的既有指標對本 vault 幾乎沒有邊際貢獻**——Zaveri 框架的 A3/CM4 已對應 `vault-lint` 現有的死連結、孤立頁檢查（A5+I3 的雙向性不設機械檢查，交叉引用在 ingest 時建立）；Wikipedia 的品質模型因百分位正規化在 n=22 時未定義。**文獻能給的是命名與正當性，不是新檢查項**。這反而是好消息：機械層不必再擴。

真正還缺的是**跨頁一致性**（同一事實在多頁被重述時是否矛盾），而這塊現有 benchmark 全是單篇內部矛盾、沒有直接覆蓋。唯一具體可搬的是 WikiContradiction 未經驗證的 merge-pair 技巧（把矛盾頁對合併成長文，轉成單文件問題），成本 O(n²)、22 頁約 231 對。**已被取代（2026-12-24）**：跨頁矛盾已有 WikiCollide 這個 benchmark；要做跨頁檢查，先檢索疑似衝突的主張對、再帶前後文逐對驗證，比合併頁面更有依據（見第三節）。

### 2026-07-22 實測：建了評分 skill、階段 0 判定不適用、已刪除

*（強度：n=3 單次實測、非統計，但方向明確且與 vault 結構一致）*

依上述三條約束建了一個唯讀評分 skill（`vault-page-score`，五面向各三檔 `0/1/2`、每檔附頁內原文、同模型 subagent、一頁一 agent），並跑了信度驗證的**階段 0（分辨力）**：手挑「明顯好／中間／明顯弱」三頁各評一次，看檔次能否拉開。

**結果沒拉開**：三頁 15 格中 14 格頂到 2，只有「明顯弱」那頁在「強度標註」面向掉到 1。判定分辨力不足，未進階段 1，**skill 隨即刪除**。

兩個成因都成立，且都指向「這個 vault 不適合做頁面評分」而非「rubric 沒寫好」：

1. **天花板效應**：三檔制對這個 vault 太粗。22 頁全由同一套寫入慣例產出、又都過了多輪 lint，**本來就都不差**，想在「都不差」裡排高低，`0/1/2` 解析度不夠。
2. **ground truth 站不住**：事後看，我判為「明顯弱」的頁（早期概念頁、篇幅短）其實交叉引用密集、時間抗性好，**根本沒弱到哪去**——那唯一掉檔的一格可能正是 rubric 抓對了唯一真實差異，而我以為的「好／弱」落差不存在。

**根本結論**：LLM-as-judge 評分要有用，前提是頁面之間有足夠品質變異可排序；而本 vault 的寫入慣例＋lint **刻意消除了那種變異**。不是工具壞，是**對一個已被持續維護、方差很小的 vault，評分的邊際價值本來就低**。品質回饋迴路維持現狀：人眼看 PR diff。

**尚未解答的核心問題**：

- ~~絕對分數在 20 幾頁小樣本上是否穩定到足以排序？~~ 2026-07-22 實測**部分回答**：問題不在分數穩不穩，而在 vault 方差太小、天花板效應下根本排不出有意義的高低。test-retest（階段 1）未跑，因階段 0 已中止。
- merge-pair 技巧在 22 頁上的實際可行度——需實測而非文獻能回答。
- ~~第三題（agent 知識庫專案的內建評分）連續兩輪未觸及，需一輪純 repo 直讀。~~ 2026-08-03 拍板**不重跑**：方差太小這個前提已由 07-22 實測確立，答案不影響決定；維持「未查到」存查。**已被取代（2026-12-24）**：nvk/llm-wiki 有內建評分，其餘專案未讀；不重跑的決定不變。

## 相關頁

- [[設計品質的可量化檢測]] — 反向對照：那頁刻意把判準押在非 LLM 的客觀量測（眼動模型、WCAG、CSS 統計）上，正是為了避開本頁探討的 self-preference bias
- [[AI-自主工作流的實證檢驗]] — 「驗證要用 agent 無法從內部滿足的判準」的原始論證；本頁的 self-preference 數據是該原則的實證支撐
- [[Agent-維護知識庫的已知失效模式]] — 「無法證明 wiki 真的改善回答」這個盲點的所在頁；本頁第四節的固定題組只補上一部分
- [[LLM-Wiki-生態實作比較]] — 生態現況：各實作多在解「怎麼寫、怎麼檢索」，衡量品質的只查到少數（見第三、四節）
- [[多智能體研究系統-Anthropic]] — Anthropic 在生產系統中實際使用 LLM-as-judge 評測的做法
- [[AI-自主整理知識庫的機制]] — nvk Librarian、obsidian-wiki 等以 LLM 自算分數挑整理對象的做法收在該頁；本頁的 self-preference bias 是那些分數的限制

## AI Engineer 2026 相關演講

以下逐場深讀頁引用本頁作為脈絡或對照（2026-11-19 批次 ingest），跨場比較見 [[AI-Engineer-演講精華-AI-工作流程]]：[[Rohan-Pandey-用貝氏最佳化找-serving-設定]]、[[Stephen-Chin-與-Cassandra-Chin-PR-描述要附證據包]]、[[Saloni-Gandhi-與-Ziwei-Guo-先驗證-judge-再讓-agent-自改]]、[[Harshul-Jain-與-Parv-Khatri-自架-LLM-要會說不]]。
