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

問題：能不能用 LLM 給 wiki 頁「打分數」，用來排序該修哪頁、或當品質 gate？只談**純 LLM-as-judge 路線**（機械指標如 markdownlint、連結數統計不在範圍內，僅作對照）。證據來自 2026-07-21 兩輪 deep-research，2026-12-24 補查並更新。

**重點**：

- **LLM 給頁面打分對本 vault 不划算**。2026-07-22 實測，三頁 15 格有 14 格頂到滿分；頁面都照同一套慣例寫、又過了多輪健檢，差異小到排不出高低（見文末判讀）。
- **真要用 LLM 當 judge，有三條約束**（第二節）：
  1. rubric 必須明文寫出，否則 judge 會穩定地量錯東西，而且看不出來。
  2. judge 換模型家族，不要讓維護 wiki 的模型評自己的頁；只把署名遮掉沒有方法學依據。
  3. 不要一次丟多頁讓模型排名。預設逐頁依準則評分，分不出高下才兩兩比。
- **改測「來源裡的事實答不答得出來」比較有用**（第四節）。本 vault 的 20 題固定題組首輪 60 個事實答出 54 個，缺的全是 ingest 時沒記，不是查不到；但出題、作答、評分都是同一個模型家族，54 偏高估。同日補做對照：完全答出的事實，不給資料約 23 個、只給 wiki 約 53 個、只給 raw 約 60 個；wiki 較省 token，但單一來源的細節不如直接讀原文。
- ~~沒有任何現成方案是為「互聯 markdown 知識庫」設計的~~ **已被取代（2026-12-24）**：nvk/llm-wiki 的 Librarian 給每頁打品質分數（第三節末），obsidian-wiki 的 `eval-answers` 與 LangChain 的 WikiBench 用題組測 wiki 答不答得出問題（第四節）。三者的說明文件都沒有附上「分數與人類判斷一致」的數據。

## 一、通用 eval harness：兩條路，都是硬塞

### promptfoo — 最接近可用

*（強度：官方文件直讀；設定檔照抄前須回官方文件現場確認，未通過查證的細節見文末「勿引用」）*

- 內建的 `llm-rubric` 斷言**結構上不需檢索 context**（RAG 專用的是 context 類指標），可用於單份文件評分。
- 評分模型可在設定層覆寫，**讓「judge ≠ 撰寫者」在設定層即可達成**，是它相對其他 harness 的實質優勢。

限制（全部來自官方文件的結構，不是猜測）：

1. promptfoo 評的是 test case（prompt + provider + vars）的**輸出**，對既有 markdown 檔評分要靠 `file://` 變數或 passthrough provider 把檔案內容灌進去——可行，但不是一等公民用法。另一條路是 [`agent-rubric`](https://github.com/promptfoo/promptfoo/blob/main/site/docs/configuration/expected-outputs/model-graded/agent-rubric.md)：judge 換成 coding agent，能自己讀目錄裡的檔案再打分，評互相連結的檔案時不必先把內容灌進變數；但預設的 Codex judge 在隔離的空目錄執行，要設 `working_dir` 才看得到專案檔案（官方文件一手、未實測）。
2. `select-best` 是 n 選一的 winner selection，**不回傳排序、不給每項分數**；要排 21 頁得自己編排多輪比較，且它比較的是「同一 row 內的多個輸出」，與「21 份彼此獨立的文件」形狀不同。
3. **陷阱**：預設 grader 依 API key 決定（有 Anthropic key 就落回 Claude 家族）。不明確設定 grader，開箱路徑反而會踩到同家族自評——正是下節要防的事。

### DeepEval G-Eval — 另一條，官方自承不穩

*（強度：官方文件直讀；「不決定性」為廠商自承對己不利的宣稱，可信度高，但無 test-retest 變異數或人類一致性數字支撐）*

- 可以只用 `ACTUAL_OUTPUT` 搭配任意自訂條件，官方文件並說「coherence doesn't rely on an expected output」——這確實是文件級評分而非 RAG 評估。
- 官方文件逐字寫：「Although GEval is great it many ways as a custom, task-specific metric, it is **NOT deterministic**. If you're looking for more fine-grained, deterministic control over your metric scores, you should be using the DAGMetric instead.」

三項必須隨附的限定：

1. 同一頁也給了三個穩定化槓桿——用固定 `evaluation_steps` 取代自由文字 criteria、加 `rubric` 分數帶、`strict_mode` 二元化。所以文件說的是「**原生**絕對評分不穩」，不是「絕對評分無法穩定」。
2. DAGMetric 並非決定性逃生口：每個判斷節點仍由 LLM 下判，決定性的只是給定路徑後的分數聚合。
3. 資料模型上 `LLMTestCase.input` 為必填，評一份 wiki 頁得塞占位字串到 `input` 再從 `evaluation_params` 排除——可行但是 shoehorn。

### 其餘工具：未查到支撐

Ragas、OpenAI Evals、LangSmith evaluators、Vale 的 LLM 擴充、Obsidian 生態外掛沒有查到可用的證據。這是「未查到支撐」而非「已證實不適用」，當時的查證覆蓋不完整。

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

同一篇還有兩個可直接用的設定（[arXiv v1](https://arxiv.org/html/2506.13639v1)；單一研究、舊世代模型。2026-07-21 的查證曾否決這兩條，2026-12-24 回讀論文確認是否決有誤，可以引用）：

- **只描述最低與最高分就夠**：只寫 1 分與 5 分的描述時，與人類評分的相關最高，但和五級全寫的差異很小，作者的說法是中間分數的描述影響有限。寫 rubric 時可以先把力氣放在兩端。
- **同一份評多次再取平均**：在 BIGGEN-Bench 上取樣五次後取平均，與人類評分的相關高於 greedy decoding（GPT-4o 0.666 對 0.635，LLaMA-3.1-70B 0.641 對 0.593）。好處在更接近人類，不在更穩定，greedy 本來就沒有分數變異。

### 2. self-preference bias：匿名化擋不住

*（強度：方向為多來源收斂、信心高；下方 CALM、Wataoka 等量化值來自 2023–2024 世代模型，較新模型的數據見「較新的模型」一段）*

**結論：匿名評分（blind rubric）沒有方法學依據，換 judge 模型才有。** 但換模型家族、多家族投票都只能減輕，不能消除；也不能假設同模型自評一定偏高。

**較新的模型：偏誤仍在，但方向不一致**（2026-12-24 補；兩篇都是 preprint，測的都不是 wiki 頁）：

- **準則客觀也擋不住**：[Pombal 等（arXiv 2604.06996）](https://arxiv.org/html/2604.06996)測逐條準則評分，judge 含 GPT-5 與 Claude 4.5。準則可由程式驗證時偏誤仍在，最壞的是寫程式題上的 GPT-5，高估自己的機率約為高估無關模型的 20 倍；多個 judge 投票能減輕、不能消除。在指令遵循題（IFEval）上只有兩個 judge 達統計顯著。
- **同一模型不一定偏袒自己**：[arXiv 2604.22891](https://arxiv.org/html/2604.22891v4) 的 20 個模型裡 8 個偏自己、9 個偏他人，Claude Sonnet 4.5 是偏他人最強的一個；但在 Pombal 等的寫程式題上，它又偏袒自己。同篇以多維度分解降低偏誤平均 31.5%（只在四個偏誤較高的模型上量），同樣是緩解而非消除。

**存在性**（arXiv 2404.13076，Panickssery/Bowman/Feng，[NeurIPS 2024 主會 oral](https://papers.nips.cc/paper_files/paper/2024/hash/7f1f0218e45f5414c79c0679633e47bc-Abstract-Conference.html)）定義為「LLM evaluator 給自己的輸出打的分高於他人，而人類標註者認為兩者品質相當」——**有人類基線**，排除了「自評高只是因為真的比較好」這個簡單反駁。

**機制不是看到署名**：2404.13076 用 fine-tuning 建立 self-recognition 能力與 self-preference 強度的關聯，依據是跨 checkpoint 的線性趨勢。逐例相關（example-level Kendall tau）在各設定下都是正的（0.37–0.82），但[作者明說](https://arxiv.org/html/2404.13076)它不隨 self-recognition 能力提高而有意義地改變，不能拿來證明這個趨勢；Wataoka et al.（arXiv 2410.21819）則歸因於 perplexity／熟悉度，「regardless of whether the outputs were self-generated」。

**匿名化實測擋不住**：CALM（arXiv 2410.02736；同儕審查，[ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/fdca08d371e4b6c031397909e20043bd-Abstract-Conference.html)）Appendix C 明載評分時「without prior knowledge of the authorship」，[正文](https://arxiv.org/html/2410.02736v2)原句是「Most models rated their outputs more favorably, even when answer sources were anonymized」。Table 5 六個模型中**五個仍自評較高**（self/other 分與 error rate）：

| 模型 | 自評 | 他評 | error rate |
|---|---|---|---|
| Qwen2 | 7.64 | 6.58 | 16.1% |
| Claude-3.5 | 7.04 | 6.55 | 7.48% |
| GPT-4o | 7.01 | 6.89 | 1.74% |
| GPT-4-Turbo | 6.98 | 6.90 | 1.16% |
| GLM-4 | 7.73 | 7.64 | 1.18% |
| ChatGPT | 5.21 | 5.72 | （反例） |

這和上述兩種機制一致：它們都不需要看到署名。CALM 論文自身建議「Avoid using the same model to generate and judge answers」。

**嚴重程度分歧很大，不可一概而論**：

- 前沿模型的自評加成其實很小（CALM：GPT-4o +0.12、GPT-4-Turbo +0.08，error rate 1–2%），大效應集中在 Qwen2（+1.06）與 Claude-3.5（+0.49）。
- 最常被引的 Wataoka GPT-4 = 0.520 出自 Chatbot Arena 33k 對話的 **pairwise 偏好**，不是文件級絕對評分。
- 「挑一個低偏誤模型」這個推論不成立：Wataoka 的對照組全是 2023 年小型開源模型（oasst-pythia-12b 等），「低偏誤」很可能只是「當 judge 能力不足」，真正會拿來用的 judge 都在高端。

**一個對 wiki 場景特別不利的細節**：Chen et al.（arXiv 2504.03846，與 2404.13076 共同作者 Shi Feng）主張在**可驗證任務**上部分自我偏好是「合理的」（強模型輸出真的較好），殘餘的有害偏誤集中在**自己出錯時仍給高分**。wiki 頁品質多半不可驗證，「合理偏好」的辯護不適用，而「看不出自己的錯」正是要防的失效模式。**已被取代（2026-12-24）**：不能再用「只適用可驗證任務」排除這個論點。該論文[現行版](https://arxiv.org/html/2504.03846v3)加了 LMArena 的主觀對話題，作者稱主要發現同樣成立。不過那裡是以人類偏好當標準，wiki 頁沒有這種標準，仍分不出哪些自我偏好是合理的（preprint；受測的是 Llama、Gemma、Qwen 的舊世代模型）。

反例一則：extractive QA 場景（短 span 答案、幾無文體特徵）觀察不到 self-preference——與長文 markdown 評分不類比。

這與 [[AI-自主工作流的實證檢驗]] 的結論同構：驗證要用 agent 無法從內部滿足的判準。LLM-as-judge 恰恰是「從內部滿足」的那一類，所以 [[設計品質的可量化檢測]] 才刻意把四項檢測全押在眼動模型、WCAG、CSS 統計這些非 LLM 的客觀量測上，只保留一項行為結果的 LLM 判斷。本頁探討的路線在方法學上比那頁弱一階，取捨要自覺。

### 3. 別一次丟多頁排名

*（強度：同儕審查（ICLR 2025）、單一資料集 439 樣本、2024-10 世代模型；3–4 選項的結果只有圖無逐模型表格，屬圖層讀數。arXiv 2410.02736，CALM）*

CALM 定義 Robustness Rate `RR = (1/|D|) Σ 𝕀(y_i = ŷ_i)`，即注入偏誤擾動前後判決一致的比例；position bias 的擾動就是重排候選順序，故 **RR < 0.5 字面上就是過半判決會因順序翻轉**。

pairwise RR（Table 7）：Claude-3.5 0.832、GPT-4-Turbo 0.818、GLM-4 0.781、GPT-4o 0.776、Qwen2 0.760、ChatGPT 0.566。而**評 3–4 個候選時多數模型掉到 0.5 以下**（正文與 Figure 6(a)）。

**注意這支持的是「兩兩比較 > 多候選一次排序」，不等於「pairwise > 絕對評分」。** 後者已有直接比較（2026-12-24 補），沒有一方全面較好：

- **不利兩兩比較**：加入干擾特徵後，兩兩偏好約 35% 翻轉，絕對評分只有 9%（[Tripathi 等，COLM 2025](https://arxiv.org/abs/2504.14716)）；自我偏好在兩兩比較也明顯比逐份評分嚴重（[arXiv 2604.06996](https://arxiv.org/html/2604.06996)，preprint，這項比較只測開放權重模型）。
- **有利兩兩比較**：粗粒度的逐份評分常打平，同一批配對改用兩兩比較後，平手率從 59.8% 降到 3.9%，也更常選中較好的那份（[arXiv 2603.12520](https://arxiv.org/html/2603.12520)，單一作者 preprint）。
- **含意**：預設逐頁依具體準則評分，分不出高下時才兩兩比，並交換順序、換模型家族當 judge。這是由上述結果推出的做法，沒有人在 wiki 頁上測過。本頁原本建議「要比就兩兩比」，已被取代（2026-12-24）。

Lance Martin 在問答主張兩兩比較比絕對打分容易，屬講者經驗、沒附數據，見 [[Lance-Martin-舊提示讓新模型變貴變差]]。CALM 擾動的是「同一問題的多個候選答案」順序，不是多份獨立文件，外推到「一次排 21 頁 wiki」是合理但未經測量的推論。

### 附帶可搬：CALM 的 12 類偏誤清單

*（強度：分類法與指標定義不隨模型世代腐化；逐模型 RR 數值已過時，不可當現況引用。同儕審查（ICLR 2025），引用請用會議版）*

position、verbosity、compassion-fade、bandwagon、distraction、fallacy-oversight、authority、sentiment、diversity、chain-of-thought、**self-enhancement**、refinement-aware。其中 self-enhancement 正是本 vault 場景關心的那一類。

移植限制：部分偏誤（compassion-fade、bandwagon、diversity、sentiment）在 wiki 頁評分場景沒有明顯對應物；RR 定義在「判決一致」上，移植到絕對分數需改成「分數落在 ±k 內」之類，論文未做。

## 三、互聯知識庫層級的評估

既有文獻成熟，但長在兩個離本 vault 有距離的傳統裡，且共同的問題是**可攜性斷崖**：所有指標都為大語料設計，n≈22 時（2026-07-21 查證當時的頁數）退化或數學上未定義。

> **本節強度**：2026-07-21 的主張只對主要來源逐字核對，沒有做過反面搜尋。「某論文說了什麼」可信，「這是最好的做法／這領域沒有更新做法」則未覆蓋。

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

**但這對本 vault 的邊際貢獻幾乎為零，機械層不必再擴**：`vault-lint` 機械層現有的死連結、孤立頁檢查已分別對應 A3、CM4；A5+I3 合取近似的雙向性目前不是機械檢查項（交叉引用改在 ingest 時建立）。文獻給的是**命名與正當性，不是新檢查項**。

引用時的折扣：

- A5 與 I3 分屬 Availability 與 Interlinking 兩個**不同**維度，把它們併成「連結健康」是本頁的歸併框架而非論文自身框架；兩者的**合取**才近似「雙向性」，單獨任一個都不是。
- 全部指標為 RDF/triple 層級，對 markdown wikilink 只是類比。**只引用該框架的維度與指標定義，不要引用「可直接搬到小 wiki」的結論**，後者未通過查證。

### 傳統二：Wikipedia 文章品質評估——證明了「不能搬」

*（強度：官方 [model card](https://meta.wikimedia.org/wiki/Machine_learning_models/Production/Language-agnostic_Wikipedia_article_quality) 一手（2026-09-09 改版後的版本）＋ [Lift Wing 生產程式碼](https://github.com/wikimedia/machinelearning-liftwing-inference-services/blob/main/src/models/articlequality/model_server/model.py) 交叉一致；未實際呼叫 API 驗證分數）*

Wikimedia 生產環境的 language-agnostic 文章品質模型只用頁長、引註、章節數、wikilink 這類結構特徵。其中 wikilinks 特徵**只是密度**（`# non-transcluded wikilinks (ns=0) / normalized-page-length`），不含雙向性、語意或指向正確性。

**最關鍵的是它為什麼搬不動**：各特徵以「**該 wiki 前 5% 文章**」為分母正規化。官方明載這使分數是相對於所在 wiki 族群分布的相對值——「在英文維基得 0.5 分的文章，若在簡明英文維基會得高得多的分數」。**22 頁的前 5% 只有 1 頁，校準步驟在此規模下數學上未定義。** model card 另自承不適用於 Wikipedia 以外專案，且「不評估行文品質，一篇塞滿假詞的長文章會被評為高品質」。上述限制在 2026-09 改版後 model card 仍原文保留，搬不動的結論不受改版影響。

特徵空間本身倒是分類完整（*強度：ACM Computing Surveys 同儕審查系統性回顧，Moás & Lopes, FEUP, 2023*）：149 篇研究收集到 **321 個相異特徵**，分為 Content、Style、Readability、History、Network、Popularity 六族。在單人小 vault 上：

- **History**（版本史、多編者）與 **Popularity**（瀏覽量）結構上不存在。
- **Network**（利用文章間連結量測影響力）是為百萬級語料設計的 centrality／PageRank 類量測，n=22 時統計基礎崩壞。
- **唯一可能有意義的是 Content／Style／Readability**（單篇層級、不需大語料校準），但具體哪些特徵在繁中小 vault 上算得出來且有意義，未查（論文的完整特徵清單未取得）。

ORES 的 articlequality 模型同樣只看結構（*強度：MediaWiki 官方文件，廠商自承限制*）：官方逐字說「不評估行文品質或語氣問題」，唯一的缺陷偵測是 `citation needed`／`who?` 等**人工模板的計數**。服務層已遷往 Lift Wing，引用時寫成「ORES/Lift Wing articlequality」。**不可擴張成「Wikipedia 品質模型完全不看連結」**，language-agnostic 模型明確含 wikilinks 特徵。

### 跨文件矛盾偵測：多數 benchmark 只測單篇，WikiCollide 是例外

**做法：先檢索出疑似衝突的主張對，再帶前後文逐對驗證。** [CLASH](https://arxiv.org/html/2611.36774) 實測這個做法的 F1 為 0.840–0.921，也不必跑全部配對；把整份文件交給 LLM 找矛盾，召回超過 90%，但精確率不到 14%。**強度**：單篇論文（ICAART 2027 錄取），英文政策與合約，標準答案以人工植入的矛盾為主。

~~唯一可搬的是 WikiContradiction 在 future work 提的「把互相矛盾的文章對合併成一篇長文」，把跨文件問題轉成單文件問題~~ **已被取代（2026-12-24）**：不是唯一，也不是較好的做法。論文本身沒驗證過，成本是 O(n²) 頁對；合併兩頁再整篇詢問屬於 CLASH 測到精確率很低的那一類，可能產生大量誤報（這點是外推，CLASH 只在單一文件的自我矛盾上比較）。

**可用的 benchmark**：

- **WikiCollide**：最接近跨頁一致性的資料。[CLAIRE 論文](https://arxiv.org/html/2509.23233v1)（EMNLP 2025 主會）定義了語料庫層級的任務：給一條事實，找出同語料庫中與它矛盾的另一條，並[公開資料集](https://github.com/stanford-oval/inconsistency-detection)（955 條事實，34.7% 有矛盾）。只有英文維基百科、以單條事實為單位，不是小型繁中 wiki。本頁原記「現有 benchmark 沒有一個做跨文件矛盾」，已被它取代（2026-12-24）。
- **ContraDoc**（arXiv 2311.09182，NAACL 2024 主會）：自述為「第一個研究長文件**自我**矛盾的人工標註資料集」，全文以單一 document 為單位。
- **WikiContradiction**（arXiv 2111.08543，IEEE BigData 2021，含 Wikimedia 作者）：任務嚴格限單篇文章內，**把跨文章列為 future work**。

WikiContradiction 的架構模式也值得記：先用 SNLI/MNLI 預訓練 pairwise 矛盾（繞開自我矛盾標註稀缺），再對所有句對打分、取 **top-K 最高矛盾機率句對**聚合成文件層級判定。產出的**不只是分數，還包含定位到具體句對的證據**——這個「分數＋定位」的形狀比單純打分對 lint 更有用。折扣：PCNN 需監督訓練、句對評分 O(n²)，論文未證明在小語料或繁中上可行；「可搬架構」是本頁的編輯性框架而非論文主張。

**LLM 做矛盾偵測不是即插即用的能力**：

- ContraDoc 作者自評，即使表現最好、整體可超越人類標註者的 GPT-4 **仍「unreliable」**，在需要細微語境的矛盾上失敗。這是 **2023 年對 2023 世代模型**的評測，**不可改述為「當前前沿模型不可靠」**。
- 2025 年的後續工作（ContraGen 需多 agent 框架、HealthContradict 需 fine-tune、MMKC-Bench 發現模型偏好內部參數知識勝過外部證據）**一律靠專用 pipeline 或 fine-tune 而非直接 prompt**。
- ContraDoc 是**較簡單**的設定（整份文件在同一 context 內），跨頁分別檢索只會更難；它量到的失敗模式正是 nuance/context，把頁面串接成單一長 context 也只會加重。

這與 [[Agent-維護知識庫的已知失效模式]] 第 3 條記錄的 CLAIRE AUROC 75.1% 相互印證：**自動矛盾偵測本質不可靠**，是跨兩篇獨立論文的收斂結論，非單一來源。該頁的「54.7%／AUROC 75.1%」出自 [arXiv:2509.23233](https://arxiv.org/html/2509.23233)；2026-07-21 的查證曾因查錯論文而誤報「來源不明」，勿據此改動。

### agent 知識庫專案的內建評分：只確認 nvk 有，其餘未讀

- **nvk/llm-wiki 有**（2026-12-24 讀過）。它的 [Librarian 規格](https://github.com/nvk/llm-wiki/blob/master/claude-plugin/skills/wiki-manager/references/librarian.md)讓 LLM 依深度、來源品質、連貫性、實用性各打 1–5 分，換算成最高 100 分，低於 50 分列出供人檢視；先只看 metadata，過時、易變或內容單薄的頁才讀全文，成本隨問題頁數而不是總頁數成長。**強度**：規格一手，只是提示詞，沒有效果驗證；repo 內另一份文件的算法與門檻寫法不同，見 [[AI-自主整理知識庫的機制]]。
- **LangChain 的 OpenWiki 量的是別的東西**：把 wiki 裡的主張分成有來源支持、過時、幻覺、無法驗證四類，不評頁面整體寫得好不好。廠商自測的數字見 [[LLM-Wiki-生態實作比較]]。
- **其餘未讀，是「未查到」而非「已排除」**：Hermes 的 `llm-wiki` skill、llm-wiki-kit、wiki-garden、Wuphf、ai-memory、DiffMem、nashsu/llm_wiki、Cline Memory Bank、Letta MemFS、Mem0、ReMe、Basic Memory。兩輪 deep-research 都沒有真的去讀這些 repo；若日後要查，直接 clone 讀 README 與原始碼，不要再派搜尋。

**2026-08-03 拍板不重跑**：2026-07-22 的實測已推翻重跑的前提。本 vault 頁面方差太小，就算查到別的專案有內建評分，也不改變這裡的任何決定。

## 四、以原始來源為標準答案的自評（2026-12-24 補）

第三節談的是評頁面本身；這一節是另一條路：不評「頁面寫得好不好」，改測「原始來源裡的事實，照平常的 Query 流程答不答得出來」。兩條有實測的結論支持這個方向（數字已回讀 arXiv HTML 全文核對）：

- **只檢查「答案是否符合所引 wiki 頁」，量不到 wiki 是否忠於來源。** [一篇預先註冊的 RAG 對 wiki 比較](https://arxiv.org/html/2605.18490)明言沒有測 wiki 對原始文件的忠實度。同一篇的教訓更直接：兩個 judge 的排序一致性，在定義具體的準則上是 ρ=0.81，在整體性的 groundedness 上只有 ρ=0.04；評分腳本曾把引文截到前 1,500 字元，造成 wiki 大幅領先的假結果，作者修正後撤回了建立在原數字上的說法。**強度**：單一作者 preprint、小樣本。**含意**：自動評分要逐條準則校準，並確認餵給 judge 的證據沒有被截斷。
- **把原文編譯成 wiki 可能遺失大量事實。** [WiCER](https://arxiv.org/abs/2605.07068)（17 個主題、6,800 題）：盲目編譯的 wiki 平均得分 2.14–2.32，原文全文是 3.46；最輕的壓縮設定下最低分的比例也從 17.3% 升到 52.9%。經一到兩輪「評估後回饋再編譯」，平均回到 3.24。**強度**：單一作者 preprint；受測模型是小模型、整份載入、沒有 agent 檢索，所謂最輕壓縮實際已壓到原文的 35.4%。數字不能套到本 vault，方向可參考：標準答案要來自 `raw/`，不能來自 wiki 本身。

外部已有兩個同路線的做法可以借用：

- **[LangChain WikiBench](https://www.langchain.com/blog/evaluating-openwiki-with-wikibench)**（2026-08）：從原始碼自動出題，每題列必含事實，一個 judge 查事實有沒有答出，另一個查答案是否根據讀到的頁。它還比較三種給法：wiki 加原始來源的平均分最高，成本也低於只給原始來源；只給 wiki 則差很多，作者認為 wiki 適合當導引，不能取代來源。**強度**：廠商評測自家工具，對象是程式碼庫文件。
- **[obsidian-wiki 的 `eval` 與 `eval-answers`](https://github.com/Ar9av/obsidian-wiki/blob/main/docs/cli.md#retrieval-evals)**：前者量該工具自己的索引找不找得到頁；後者每題列必含、不可含、必引的頁面，離線比對答案。「不可含」可用來抓過時答案。**強度**：官方文件一手、未實測；只比對字串或正規表示式，不判斷語意。

對照之下，下面這組題目還缺一樣：檢查答案是否根據讀到的頁。原本也缺「只給 raw」的對照組，**已被取代（2026-12-24）**：同日補做，見下方「三組對照」。

### 本 vault 的固定題組與首輪結果（2026-12-24）

照上面的思路做了一組 20 題的固定題組，存在 `.agents/skills/vault-lint/evals/query-eval.json`（不放 `wiki/`，否則作答時會被搜到）。

- **出題**：從 `raw/fetched/` 等距抽 20 份來源，每份由一個 subagent 只讀該 raw 出一題，並列 3 個答對必須包含的事實，各附 raw 原句。
- **作答**：每題一個 subagent，只給題目，照 `AGENTS.md` 的 Query 流程作答，只能讀 `wiki/`。
- **評分**：另一個 subagent 逐一判定每個事實有沒有答出；沒答出的再查 wiki，分成 wiki 沒記、有記但沒找到、記錯、已被取代四類。

結果：60 個事實答出 54 個，缺 6 個，沒有答錯的。缺的 6 個全部是「wiki 沒記」，沒有一個是「有記但沒找到」；每題平均讀 1.2 頁、搜尋 3.3 次。

- 20 題裡 17 題來自 AI Engineer 演講，各有一頁深讀頁，51 個事實只缺 1 個。
- 另外 3 題來自較早 ingest、被併進主題頁的來源（mise 與 Volta 兩份、OpenClaw release notes），9 個事實缺 5 個。缺口集中在「一份來源被濃縮成主題頁裡的一兩句」的情形。
- 缺的 6 個事實已在同日補進對應頁面，所以下一輪這 6 項不算乾淨量測。其中 OpenClaw release notes 的部分其後依收錄門檻刪除，考它的第 19 題也已換題，跨輪比較時要排除這一題。

**強度與限制**：

- 只有一輪、20 題，只看得出大幅變化。
- 出題、作答、評分都是同一個模型家族，違反上方「judge 換模型家族」的約束；評分者在備註裡自承多題從寬（核心有講、子句有缺也判答出），所以 54／60 偏高估，可信的是「缺的那 6 項確實缺」與原因分布。
- 抽樣以 AI Engineer 來源為主，因為那是 raw 的大宗；題目問的是來源的核心內容，不測跨頁綜合。
- 使用者尚未抽樣核對評分。

### 三組對照：不給資料、只給 wiki、只給 raw（2026-12-24）

用同一組 20 題（第 19 題已換成新題）比三種給法，每題 3 個事實、共 60 個。作答者只能讀隔離出來的 `wiki/` 或 `raw/` 複本，事後用工具呼叫紀錄確認沒有越界讀檔。三份答案打亂、隱去組別後，由兩個不同的 Claude 模型各自評分。

| 給法 | 完全答出（評分者一／二） | 只答對一部分 | 沒答出 | 答錯 | 作答總 token |
|---|---|---|---|---|---|
| 不給資料 | 22／24 | 31／29 | 5／4 | 2／3 | 7.0 萬（單一 agent） |
| 只給 wiki | 52／55 | 7／4 | 1／1 | 0／0 | 44.4 萬 |
| 只給 raw | 59／60 | 1／0 | 0／0 | 0／0 | 57.2 萬 |

- **給 wiki 明顯好過不給**，而且沒有答錯。
- **問單一來源的細節，直接搜 raw 比讀 wiki 完整**，wiki 換到的是少用約 22% token。差距只有 5–8 個事實，樣本小，方向可信、幅度不可信。
- **wiki 組的缺漏不全是 ingest 沒記**：回查後，至少兩項頁面有記、只是答案沒寫進去，至少兩項頁面確實沒記，其餘未逐項歸因。
- 做法上的含意：wiki 適合拿來找頁與掌握全貌，要引用某份來源的細節時應再回讀它連到的 raw（同日使用者拍板，已寫進 `AGENTS.md` 的 Query 一節）。這與上方 WikiBench「wiki 適合當導引」同方向；「wiki 加 raw」這個組合本 vault 還沒測。

**強度與限制**：只跑一次。題目全部從單份 raw 出題，天生對 raw 有利，沒有測 wiki 該擅長的跨來源綜合。raw 組答案平均 391 字、wiki 組 296 字，兩組字數上限都訂 300，raw 組寫得多也占便宜。兩位評分者 180 項判定有 173 項相同（Cohen's kappa 0.90），但同屬 Claude 家族，仍違反上方「judge 換模型家族」的約束。每個 agent 一次答 5 題，與首輪一題一個 agent 不同，不可直接和 54／60 比較。

### 非深讀頁來源的全面涵蓋檢查（2026-12-24）

題組的缺口集中在被併進主題頁的來源，所以同日把這一類全部查了一遍：`raw/fetched/` 裡不屬於 AI Engineer 演講的 27 份來源，每份由一個 subagent 列出最多 8 個核心事實，再查 wiki 有沒有記。

- 215 個核心事實裡 wiki 有記的 142 個，約三分之二。涵蓋率最低的是工具文件與 skill 說明這類條列密集的來源（mise 官方文件三份各 3／8，Orca CLI skill 2／8）；部落格文章與 Anthropic 兩篇工程文多在 7／8 以上。
- 沒有發現 wiki 記的內容與 raw 原句不符的情形。
- 缺漏依目標頁分組補寫，共 11 頁、補上 85 項（部分缺漏拆成多項），1 項因寫得比原文多而未補。補寫內容中屬於一查官方文件就有的部分，其後依收錄門檻刪除。每頁只由一個 subagent 局部編輯，並回讀 raw 核對；會隨時間改變的事實標「依來源落地時的說法，未重測」。
- 補寫時在 [[Node-版本管理-Volta-停止維護與-mise-遷移]] 發現兩份來源互相矛盾（2024 年的文章說 mise 釘不了舊版 npm，較新的官方文件說可以），已就地標記。

**限制**：「核心事實」由 subagent 自行挑選，沒有人工核對；補上的內容只對照 raw，沒有查現況，工具行為類的事實可能已過時。涵蓋率偏低不全是缺陷：主題頁本來就是取捨後的綜合，不是來源的逐條轉錄。

**含意**：首輪沒有出現檢索失敗，與 [[LLM-Wiki-生態實作比較]]「維持索引加 Grep」的判斷一致；首輪的遺失發生在 ingest 時的濃縮，不在查詢（同日的三組對照另外看到「頁面有記、答案沒寫」的情形）。

## 勿引用（查證否決）

- ~~promptfoo 三條較強版本的工具細節~~（`llm-rubric` 可直接評任意內容的強版本、固定 JSON 輸出格式、context-* 與非 context 指標的分界線）——未通過查證，較保守的版本才成立。
- arXiv 2404.13076 的「self-recognition 與 self-preference 呈線性相關」**沒有給相關係數或 p 值**，只有跨 fine-tuning checkpoint 的圖示；example-level Kendall tau 只能引用為「逐例呈正相關」，不能引用為「隨 fine-tuning 上升」。作者自己在 Limitations 寫明只能「provide evidence towards the causal hypothesis without fully validating it」，且 fine-tuning 實驗只用 GPT-3.5 與 Llama-2-7b-chat、單一任務（摘要）、兩個資料集——**不可當已確立的通則**。

## 對本 vault 的判讀

以下是判讀紀錄，不是使用者拍板。

- **不接 promptfoo 或 DeepEval**（2026-07-21 判讀，當時 21 頁）：兩者都要硬塞，管線成本大於價值；這個實作摩擦只在文件層面推斷、未實測。可搬的是頁首三條約束。
- **不在 `vault-lint` 語意層加評分 prompt**：曾考慮過（比接外部 harness 務實），2026-07-22 的實測證明對本 vault 不划算。
- **品質回饋平時仍靠人眼看 diff**，另有第四節的固定題組可量測來源裡的事實答不答得出來。題組不評頁面品質；「wiki 有沒有改善回答」在單一來源的問題上已有第四節的三組對照，跨來源綜合仍未測，見 [[Agent-維護知識庫的已知失效模式]]。
- **真正還缺的是跨頁一致性**（同一事實在多頁被重述時是否矛盾）。要做的話，先檢索疑似衝突的主張對、再帶前後文逐對驗證（第三節）。

### 2026-07-22 實測：建了評分 skill、判定不適用、已刪除

*（強度：n=3 單次實測、非統計，但方向明確且與 vault 結構一致）*

依上述三條約束建了一個唯讀評分 skill（`vault-page-score`，五面向各三檔 `0/1/2`、每檔附頁內原文、同模型 subagent、一頁一 agent），並跑了信度驗證的**階段 0（分辨力）**：手挑「明顯好／中間／明顯弱」三頁各評一次，看檔次能否拉開。

**結果沒拉開**：三頁 15 格中 14 格頂到 2，只有「明顯弱」那頁在「強度標註」面向掉到 1。判定分辨力不足，未進階段 1，**skill 隨即刪除**。

兩個成因都成立，且都指向「這個 vault 不適合做頁面評分」而非「rubric 沒寫好」：

1. **天花板效應**：三檔制對這個 vault 太粗。22 頁全由同一套寫入慣例產出、又都過了多輪 lint，**本來就都不差**，想在「都不差」裡排高低，`0/1/2` 解析度不夠。
2. **ground truth 站不住**：事後看，我判為「明顯弱」的頁（早期概念頁、篇幅短）其實交叉引用密集、時間抗性好，**根本沒弱到哪去**——那唯一掉檔的一格可能正是 rubric 抓對了唯一真實差異，而我以為的「好／弱」落差不存在。

**根本結論**：LLM-as-judge 評分要有用，前提是頁面之間有足夠品質變異可排序；而本 vault 的寫入慣例＋lint **刻意消除了那種變異**。不是工具壞，是**對一個已被持續維護、方差很小的 vault，評分的邊際價值本來就低**。

**未回答**：絕對分數重跑是否穩定（test-retest，階段 1）沒有測，因為階段 0 已中止。

## 相關頁

- [[設計品質的可量化檢測]] — 反向對照：那頁刻意把判準押在非 LLM 的客觀量測（眼動模型、WCAG、CSS 統計）上，正是為了避開本頁探討的 self-preference bias
- [[AI-自主工作流的實證檢驗]] — 「驗證要用 agent 無法從內部滿足的判準」的原始論證；本頁的 self-preference 數據是該原則的實證支撐
- [[Agent-維護知識庫的已知失效模式]] — 「無法證明 wiki 真的改善回答」這個盲點的所在頁；本頁第四節的固定題組只補上一部分
- [[LLM-Wiki-生態實作比較]] — 生態現況：各實作多在解「怎麼寫、怎麼檢索」，衡量品質的只查到少數（見第三、四節）
- [[多智能體研究系統-Anthropic]] — Anthropic 在生產系統中實際使用 LLM-as-judge 評測的做法
- [[AI-自主整理知識庫的機制]] — nvk Librarian、obsidian-wiki 等以 LLM 自算分數挑整理對象的做法收在該頁；本頁的 self-preference bias 是那些分數的限制

## AI Engineer 2026 相關演講

以下逐場深讀頁引用本頁作為脈絡或對照（2026-11-19 批次 ingest），跨場比較見 [[AI-Engineer-演講精華-AI-工作流程]]：[[Rohan-Pandey-用貝氏最佳化找-serving-設定]]、[[Stephen-Chin-與-Cassandra-Chin-PR-描述要附證據包]]、[[Saloni-Gandhi-與-Ziwei-Guo-先驗證-judge-再讓-agent-自改]]、[[Harshul-Jain-與-Parv-Khatri-自架-LLM-要會說不]]。
