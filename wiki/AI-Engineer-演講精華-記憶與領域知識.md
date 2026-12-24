---
title: AI Engineer 演講精華：記憶與領域知識
description: 綜合 2025 至 2026 年六場演講，對照領域規則由誰寫下、記憶存成什麼型態、誰負責清理，以及專家審閱怎麼變成可量測的改進
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://www.youtube.com/@aiDotEngineer/videos
parent: "[[wiki/01.index]]"
tags:
  - memory
  - knowledge-graph
  - ai-agent
---

# AI Engineer 演講精華：記憶與領域知識

模型權重裡沒有的東西，例如公司的規則、客戶對條文的解讀、上次哪一步失敗，要放在哪裡、誰來寫、誰來清？這六場分屬兩年：Alake、Joshi、Lovejoy 三場來自 World's Fair 2025（2025-06 至 07 上架），Coyle 兩場與 Tan 來自 World's Fair 2026（2026-07 至 08 上架）。六場裡四場在介紹自家產品或專案（MongoDB 兩場、Anterior、GBrain），Coyle 兩場是教學型。沒有共同的實驗；以下的跨場判讀是本頁推論，未經實測。

| 場次 | 年份 | 主要問題 | 留下的可檢查材料或做法 |
|---|---|---|---|
| [[Richmond-Alake-把-agent-記憶拆成多種型態存進資料庫]] | 2025 | 存了對話紀錄，為什麼還不算記憶 | persona、toolbox、對話、workflow 等記憶型態的文件結構；記憶提供者與記憶管理的分層 |
| [[Apoorva-Joshi-用整頁截圖做多模態文件-agent]] | 2025 | 圖文混排的文件怎麼檢索才不拆散脈絡 | 整頁截圖 embedding 的入庫與查詢流程；用 session ID 存取對話歷史 |
| [[Christopher-Lovejoy-讓領域專家的審閱變成量測與改進]] | 2025 | 模型推理夠好之後，剩下的錯從哪裡修 | 失敗分類表、按失敗類型排名的指標、失敗資料集、知識提議按鈕 |
| [[Frank-Coyle-用-RDFS-與-OWL-替-agent-迴圈設護欄]] | 2026 | 模型提出的動作合不合領域規則，由誰判斷 | 工具執行後的 ontology 檢查；RDFS 推論與 OWL 約束的小例子 |
| [[Frank-Coyle-從-CCA-考題情境學-agent-工程的反模式]] | 2026 | 做 agent 最常見的錯是哪些 | 六個情境各自的反模式；`stop_reason` 迴圈、fork 與 compaction |
| [[Garry-Tan-用-skill-檔與公司記憶庫組織-agent-工作]] | 2026 | 公司的知識與流程怎麼讓 agent 重複使用 | skill 檔與 resolver table；記憶庫的三項衛生；做完就存成 skill |

## 領域知識寫成什麼形式

三場談到「模型不知道的領域規則」，形式化程度差很多：

| 講者 | 知識的形式 | 誰寫 | 怎麼驗 |
|---|---|---|---|
| Coyle | RDFS 與 OWL 的定義和約束 | 專家由上而下定義，再從文件與客戶互動由下而上補 | reasoner 對照，演講沒有量測 |
| Lovejoy | 自然語言的領域知識條目，加一張失敗分類表 | 臨床審閱者看 production 案例時提議 | 該類失敗資料集加較廣的 eval，由 PM 決定上線 |
| Tan | skill 檔記流程，knowledge wiki 記事實 | 做完事的人轉存成 skill；事實多數由 agent 從 email 與會議寫成 | 路由靠 trigger eval；事實靠來源與矛盾檢查，沒有量測 |

三位的起點一致：模型的推理已經夠當基線，差距在模型外面。Lovejoy 說模型推理得很好，自家任務做到約 95% 就停住，之後靠補領域脈絡；Tan 說快兩倍與快一百倍的人用的是同一個 Claude；Coyle 把幻覺當成模型的特性，所以規則要放在外面。

分歧在要不要形式化。Lovejoy 那題「至少六週保守治療無效」的三個歧義，正是 Coyle 說散文規則釘不住的那種情況；但 Lovejoy 的解法是補一段自然語言的解讀，再用失敗資料集驗證有沒有改善，全程沒有 ontology。本頁推論：兩者可以接起來用。Lovejoy 的審閱迴圈回答「規則的缺口從哪裡發現」，Coyle 的約束回答「哪些缺口值得寫成機器能硬擋的宣告」，例如列舉值、互斥角色、唯一性。只宣告不會自動擋下動作：RDFS 只補推論，OWL 的 functional property 遇到兩個值也會先推論成同一個體；要硬擋得另用 SHACL 驗證，並放在執行前（[講者的工作坊 notebook](https://github.com/frankc/compass_ai/blob/main/guardrails_SOLUTION.ipynb)；教材，無攔截率量測）。另外要留意用詞：Lovejoy 的 failure-mode ontology 是錯誤分類表，和 Coyle 的 ontology 不是同一種東西。

## 記憶分型，用到才取

2025 年的兩場 MongoDB 演講和 2026 年的兩位講者，對 context window 的說法沒有變：

- **Alake（2025）**：context window 再大也不是拿來塞資料的；工具定義存在資料庫，呼叫 LLM 前才搜尋相關的幾個。
- **Joshi（2025）**：整份 PDF 丟進去會遇到 lost in the middle；向量庫只回截圖參照，命中才讀圖。
- **Tan（2026）**：一百萬 token 約三本書，公司是一整座圖書館；`CLAUDE.md` 太大時用 resolver table 決定載入哪份指示。
- **Coyle 的 CCA 場（2026）**：每個 agent 只給一兩個工具；吵雜的子任務 fork 出去，只回摘要。

兩年的講者引用的 context 大小不同：Alake 的投影片寫 8K–128K，Tan 說一百萬 token。這不是上限在一年間的變化，2025 年同一屆的 [[Yegor-Denisov-Blanch-用-Git-歷史量-AI-的淨生產力]] 就提到標示兩百萬 token 的模型。大小不同，四位給的做法都是先挑再放。

存什麼則有延伸。Alake 的 workflow memory 存的是執行軌跡：第三步失敗了，下次取回來讓模型換路。Tan 的 skillify 存的是改對之後的程序，而且要在結果滿意後才存。本頁推論：這是同一個需求的兩個階段，軌跡適合拿來避開已知的失敗，改好的程序才適合交給下一個人或下一個 agent 重用；Tan 另外補了 Alake 沒談的一步，用 trigger eval 測存下來的東西會不會在對的時候被載入。

工具數量是被後來修正的一點：Alake 轉述 OpenAI 建議放 10 到 21 個工具，閱讀頁已加註不要當成 API 上限；2026 年 Coyle 把數量壓得更低，建議每個專職 agent 只配一兩個工具；Tan 不談數量，改談路由。Joshi 用的 Gemini 2.0 Flash Experimental 也已關閉，流程可以沿用，模型要換。

對照既有頁的分類（本頁推論）：Tan 的 knowledge wiki 屬於 [[Agent-記憶兩大路線-知識庫與-memory-bank]] 的路線 A，跨來源累積的知識庫；Alake 與 Joshi 的對話歷史、執行軌跡服務單一 agent 的連續性，目的接近那頁的路線 B，只是載體換成資料庫。

## 記憶誰來清

- **Alake（2025）**把 deletion 從生命週期劃掉，主張做遺忘機制；演講當時只有方向和兩個實驗欄位。他的 Memorizz 後來做出[遺忘機制](https://github.com/RichmondAlake/memorizz/blob/main/docs/guides/forgetting-mechanism.md)：久未使用的記憶排名下沉，也能可復原地隱藏，都不刪資料（2026-12-24 查，官方文件，沒有效果量測）。
- **Tan（2026）**直接講後果：沒人整理的記憶庫是有好搜尋的垃圾場，檢索會很有把握地端出過期事實。他的對策是來源、矛盾檢查、指定由人加 agent 的館員負責刪修。
- **Lovejoy（2025）**的知識條目當天就能上線，退役與互相衝突怎麼辦沒有談。
- **Coyle 的 CCA 場**只處理單一 session 內的 compaction，而且講者說不清楚實作。

本頁推論：Tan 把 Alake 留下的「怎麼遺忘」從機制問題改成職責問題，先指定誰負責刪。但六場沒有一場給出清理的成效：矛盾檢查的準確率、刪錯的比例、館員的工作量都沒有數字。2026-12-24 的現況：Tan 的 GBrain 後來公開[自家評測](https://github.com/garrytan/gbrain/blob/master/README.md#where-gbrain-still-loses)，事實被改動過的題目答對 29.7%，一般 hybrid 檢索是 53.6%；來源互相矛盾的題目答對 66/80，直接用 grep 是 79/80。這量的是答題，不是清理成效，但說明過期與矛盾仍是要自己先測的弱項（專案方自測，較早的版本與模型）。[[Agent-維護知識庫的已知失效模式]] 收的外部研究顯示自動矛盾偵測並不可靠、反覆改寫會讓記憶變差，可以當這一節的反面材料。軟體工廠那批演講碰到同一件事的規則版，見 [[AI-Engineer-演講精華-軟體工廠的規則與代價]]「規則與記憶只增不減」一節。

## 模型提案，程式執行與檢查

Joshi 的工作坊、Coyle 的兩場和 Tan 都畫了同一條線：

- Joshi（2025）：模型選工具、給參數，執行的是應用程式。
- Coyle（2026）：同一個迴圈加上 `stop_reason` 分支，執行前用 Pydantic 檢查參數，工具跑完後再過一道領域檢查，agent 在通過前不產生 side effect。
- Tan（2026）：判斷放 latent space，狀態與計數放 deterministic space，放錯邊是 bug 的主要來源。

後來的補充：Coyle 同年 11 月的後續場沿用執行前後兩道檢查，新增的是用 SHACL 區分推論與驗證、用 Claude Code 的 hook 接上檢查，並講明要阻止動作的檢查只能放在執行前，見 [[Frank-Coyle-用-ontology-檢查-agent-的工具呼叫]] 與相鄰的綜合頁 [[AI-Engineer-演講精華-領域規則與文件脈絡]]。CCA 場有幾處口述（指示檔的優先序、batch 的時限）被閱讀頁加註，引用時用加註後的版本。

## 可以拿來用的做法順序

1. 挑一兩個使用者最在意的結果指標，讓領域專家在 production 案例上同時標對錯與失敗類型（Lovejoy）。
2. 專家發現的規則缺口，先寫成自然語言的知識條目並用該類失敗資料集驗證；需要硬性保證的項目（列舉值、互斥角色、唯一性）再寫成 schema 或 SHACL 這類會驗證的約束。會造成損失的規則放在工具執行前；執行後的檢查最多只能攔住結果往下傳，[撤不回已發生的變更](https://code.claude.com/docs/en/hooks)（Lovejoy、Coyle；兩者的銜接是本頁推論）。
3. 判斷交給模型，狀態與計數放進程式；動作通過檢查前不改外部資料（Tan、Coyle）。
4. 記憶分型存放：對話歷史、執行軌跡、工具定義、事實各有結構與檢索方式，用到才取進 context（Alake、Joshi）。
5. 文件含圖表時保留版面脈絡，存頁碼，命中後擴前後頁（Joshi）。
6. 結果滿意後才把流程存成 skill，並測它會不會被正確載入（Tan）。
7. 每個事實留來源，指定誰負責刪修與裁決矛盾；矛盾偵測準不準要自己量（Tan；量測一項是本頁推論）。
8. 吵雜的子任務隔離、只回摘要；審查用的 agent 只拿主張與證據（Coyle）。

這是本頁依六場整理的建議順序，未經實測。

## 相鄰主題

同一批的其他綜合頁：RAG 的說法怎麼按年改變、GraphRAG 怎麼把知識圖譜放進檢索路徑，見 [[AI-Engineer-演講精華-RAG-與文件處理的演進]]，可接 Joshi 的截圖檢索與 Coyle 的圖；skill 的定義、寫法與誰來觸發，見 [[AI-Engineer-演講精華-skill-與-Claude-Code-的設計]]，可接 Tan 的 skillify 與 Coyle 的 CCA 場；何時該做 agent、用 Pydantic 把模型輸出收進程式、領域專家參與評分準則，見 [[AI-Engineer-演講精華-agent-的建構原則與評估]]，可接 Joshi、Coyle 與 Lovejoy。

既有頁：[[LLM-Wiki-知識管理模式]] 是 Tan「圖書館加館員」的個人知識庫版本，整合新來源時標記矛盾、定期健檢的做法相同。
