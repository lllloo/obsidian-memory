---
title: AI Engineer 演講精華：領域規則與文件脈絡
description: 綜合五場演講，分三條線整理用 ontology 與圖約束 agent、文件解析與 OCR 模型、工具探索與跨 app 資料流，並標出確實有交集之處
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://www.youtube.com/@aiDotEngineer/videos
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - knowledge-graph
  - context-engineering
---

# AI Engineer 演講精華：領域規則與文件脈絡

agent 要做對一件事，得知道三樣東西：這個領域允許什麼、資料實際寫了什麼、手上有哪些工具可用。這五場在 2026-09-23 至 11-29 之間上架，來自三個不同場次（World's Fair、New York、Code Summit），各講其中一塊，主題並不一致。本頁分三條線整理，只在確實有交集的地方做對照。五場中有四場在介紹自家產品，沒有共同的實驗；跨場判讀是本頁推論，未經實測。

| 場次 | 主要問題 | 留下的可檢查材料或做法 |
|---|---|---|
| [[Frank-Coyle-用-ontology-檢查-agent-的工具呼叫]] | 格式正確的 tool call 違反領域規則時，在哪裡擋、規則從哪來 | 工具執行前後兩個檢查點；Pydantic、SHACL、SPARQL、SWRL 各自能回答的問題；PROV-O 稽核軌跡 |
| [[Zachary-Blumenfeld-把成功的執行編譯成圖狀-skill]] | agent 每次走的路徑不同，下一次怎麼限制 | YAML 圖狀 skill：硬規則腳本、未決案才進決策模型；允許路徑對實際路徑的比對 |
| [[Jerry-Liu-先快速解析再挑頁做視覺檢查]] | 大量文件怎麼兼顧準確、成本與延遲 | 快速解析全掃加選頁 VLM；抽取值附引用與信心分數；ParseBench |
| [[Krishna-Prasad-Srinivasan-從零訓練印度語文件-OCR-模型]] | 低資源語言的文件怎麼變成可用文字 | 區塊級 OCR 加 harness；四階段訓練；用 unit test 當獎勵的 RLVR |
| [[Sarah-Simionescu-讓-agent-找得到工具並跨-app-帶資料]] | 接上很多 MCP server 後，agent 怎麼選工具、怎麼跨 app | 搜尋回傳工具與使用計畫；中間結果存在 context 外 |

## 線一：規則放在模型外面（Coyle、Blumenfeld）

兩場都把「該不該做」從模型的判斷移到模型外的程式，切入的層級不同：

| | Coyle | Blumenfeld |
|---|---|---|
| 約束的對象 | 單一次 tool call 的參數與結果 | 整件任務可以走的路徑 |
| 規則的來源 | 專家由上而下定義，加上客戶用語由下而上補詞彙，再借用既有標準詞彙表 | 從成功的執行軌跡蒸餾，並附政策原文供對照 |
| 表示法 | RDFS、OWL、SHACL 等標準 | 包在 skill 裡的 YAML 圖與腳本 |
| 稽核材料 | PROV-O 記誰做、依據什麼 | 每次執行存回圖，步驟連回原始軌跡 |
| 證據 | 教學示例，無量測 | 自家 workshop 論文與幾次 demo 執行 |

照這張表動手前，要加三個條件（2026-12-24 的現況）：

- **只有執行前的檢查擋得住動作。** 以 Coyle 舉的 Claude Code 為例，`PostToolUse` 回傳 `block` 只會在結果旁附上理由，Claude 仍看得到原始輸出，工具造成的變更也已經發生（[官方文件](https://code.claude.com/docs/en/hooks.md)）。會造成損失的規則要放在執行前。
- **Blumenfeld 的 workshop 論文不能證明「規則移到模型外」有效。** 受測版本是 agent 把整份 YAML 讀進 context 自己照著走，[沒有機制強制](https://arxiv.org/html/2606.04781)。較直接的證據是之後公開的[貸款 benchmark](https://github.com/zach-blumenfeld/aip#research-and-evidence-so-far)：Haiku 5.5 走 AIP（Agent Instruction Protocol，Blumenfeld 的圖狀 skill 專案）對 150/150，只給 SOP 與政策對 141/150，每次成本則是 $0.0024 對 $0.0011；Sonnet 5.5 不用 AIP 也對 150/150，成本 $0.0112（作者自測，單一任務、30 份申請、低 effort 各跑五次）。
- **YAML 圖狀 skill 是演講當時的格式。** AIP [0.9.0](https://github.com/zach-blumenfeld/aip/releases/tag/v0.9.0) 改用自己的小語言，由編譯器檢查後打包執行；舊的 YAML skill 載不進來，也沒有升級工具。

兩者可以疊用（本頁推論）：Coyle 的 ontology 回答「什麼算合法的訂單與退款」，Blumenfeld 的 procedural graph 回答「審核要按什麼順序、哪一步交給誰」。分歧在規則的來源。從成功軌跡蒸餾比較省事，但 Blumenfeld 自己說那些成功的執行路徑並不一致，蒸餾出的規則是否忠於政策，演講沒有交代怎麼驗；Coyle 從定義開始，代價是先吵完熱狗算不算三明治這類問題。

Blumenfeld 把硬規則沒決定的案子交給 Jev 這類決策模型。[[Raymond-Weitekamp-遞迴決策模型與分類器當根節點]] 把這種用法稱為 decision as a tool，並在可搬做法一節提醒權限 gate 應該用確定性規則，不該交給決策模型。貸款 skill 的排法方向相同：確定性腳本在前，決策模型只處理腳本留下的案子（本頁推論）。

## 線二：文件解析走向 harness 加小模型（Liu、Srinivasan）

兩場各自得出相近的結構：把版面與閱讀順序的處理和文字辨識拆開，不讓一個大 VLM 整頁讀到底。Liu 的理由是成本、延遲，以及 VLM 在純文字頁也會幻覺；Srinivasan 的理由是一頁 5,000 到 10,000 個視覺 token 讓全配對 attention 太貴。Srinivasan 還說 2026 年發布的 OCR 模型多半收斂到這個做法，這是講者說法，沒有列舉是哪些模型；兩場的 raw 都沒有提到對方。

不同之處：

- **輸入**。Liu 的混合路線會利用檔案本身的結構（PDF 內帶座標的文字、OOXML 標籤），談的是企業文件；Srinivasan 面對的是尚未數位化的印度語文文件，標註資料稀缺，所以重心在訓練配方與資料引擎。
- **語言先驗的角色**。Srinivasan 靠語言能力讀出模糊的字，同時要求原文有錯就照抄；Liu 把「純文字頁也會幻覺」列為 VLM 路線的缺點。兩邊說的是同一個風險的兩面：語言能力越強，越可能把原文「修好」（本頁推論）。
- **評測**。兩家都用自己的 benchmark。ParseBench 已公開，最高分是 LlamaIndex 自己的方案；Sarvam 的印度語文 benchmark 錄影時尚未釋出，2026-09-24 已[宣布公開](https://www.sarvam.ai/blogs/sarvam-vision-2-1)在 [Hugging Face](https://huggingface.co/datasets/sarvamai/indic-ocr-bench)（6,909 筆），可以自己重跑。公布的成績仍是出題廠商自測：Sarvam Vision 2.1 整體 87.39% 居首，但 Santhali、Bodo 輸給 Bodhan Indic-OCR，Odia 輸給 Gemini 3.6 Flash。兩邊的領先宣稱目前都只能當自報。

Liu 較早幾場的說法怎麼一路變到這裡，見 [[AI-Engineer-演講精華-RAG-與文件處理的演進]]；其中 2025 年那場見 [[Jerry-Liu-文件-agent-要有工具箱與工作流]]。


## 線三：不把所有東西塞進 context（Simionescu、Liu）

Simionescu 處理的是工具這一側：不預載上千個工具定義，改成搜尋後只回傳相關工具與使用順序；跨 app 的使用者名單存在工具端，模型只看 schema 與樣本。Liu 處理的是文件這一側：先用便宜的解析讓全部文件可搜尋，只對需要的頁面做昂貴的視覺解析；grep 命中 847 筆的例子說明全部倒給模型行不通。兩場的共同做法是把「決定怎麼查」和「搬運大量資料」分開，模型只做前者。

這條線和 [[George-Fraser-讓資料團隊為-AI-提供脈絡]] 有明確分歧。Fraser 主張分析型問題不要逐一接各 app 的 MCP，改接已經整理好業務規則的資料倉儲；Simionescu 的分析示範則是跨 PostHog 與 Metabase 兩個系統，用存下的 ID 名單在執行時拼起來。這個做法不必先把資料整理進同一處，但該用哪張表、欄位怎麼解讀，在示範中由模型看 schema 與樣本自行判斷；Fraser 認為這類業務定義該由資料團隊事先寫好（對照是本頁推論）。

## 跨線的交集：信心分數與「不知道」

四場都碰到同一個問題，處理的完整度不同：

- **Coyle**：SPARQL `ASK` 查不到紀錄時回 false，代表不知道，不代表主張為假。
- **Blumenfeld**：「不確定就轉人」靠模型自報的信心分數，而這些分數沒有校準。編譯後的 skill 先用硬規則分掉能確定的案子，剩下的才進決策模型；投影片說明低於信心門檻的問題交給人，門檻怎麼定沒有說。
- **Liu**：抽取值附信心分數，用來在寫入下游前標記；閱讀頁指出沒有給門檻或校準方法。
- **Srinivasan**：工作台提供信心分數與區塊級 grounding，同樣沒有校準資料。

四場都提供了回溯材料（PROV-O、決策軌跡、引用與 bounding box、區塊 grounding），但只有 Blumenfeld 明講這些分數沒有校準。要拿信心分數決定「自動通過或轉人」，得自己用有標準答案的樣本量過校準（本頁推論）。搜尋結果的「漏列」與「填錯」要分開追，見 [[Jeffrey-Pinner-用-ATLAS-找出搜尋漏掉的答案]]。

## 可以拿來用的做法順序

1. 先把領域詞彙與同義詞寫下來，再談檢查。定義含糊時，後面每一層檢查都會放行錯的東西（Coyle）。
2. 能用確定性檢查回答的先用：格式用 schema 驗證，硬性政策寫成腳本，放在工具執行前（Coyle、Blumenfeld）。
3. 腳本決定不了的才交給模型；「何時轉人」寫進流程，用明確規則或量過校準的門檻，不留給 agent 臨場自評（Blumenfeld，校準一項是本頁推論）。
4. 文件先全量快速解析，建立可搜尋的粗略內容；只對要讀準數值的頁面用視覺模型（Liu）。
5. 抽取值保留回到原文位置的引用；OCR 以忠於原文為準，不修正原文的錯（Liu、Srinivasan）。
6. 工具多時改成先搜尋再載入；大量中間結果留在模型外，模型只看 schema 與樣本（Simionescu）。先看用的 client 是否已內建：Claude Code 現在[預設延後載入 MCP 工具](https://code.claude.com/docs/en/mcp.md#scale-with-mcp-tool-search)，不必只為省 context 再接一層工具搜尋（官方文件，2026-12-24 查；較舊的模型與少數部署方式例外，其他 client 未查）。
7. 存下每次執行走過的路徑，定期看哪些允許的分支從沒被走過（Blumenfeld）。

這是本頁依五場整理的建議順序，未經實測。同一批其他主題的整理：harness 該留多少見 [[AI-Engineer-演講精華-模型變強後的-harness-與提示]]，把規則做成整條產線見 [[AI-Engineer-演講精華-軟體工廠的規則與代價]]，另有 [[AI-Engineer-演講精華-隔離-coding-agent-與自架推論]] 與 [[AI-Engineer-演講精華-產碼變快後的人與組織]]。
