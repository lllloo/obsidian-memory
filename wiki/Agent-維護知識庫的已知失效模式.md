---
title: Agent 維護知識庫的已知失效模式
description: agent 自主維護的 markdown 知識庫會怎麼壞：反覆改寫失真、固化退化、自我引用等機制與盲點，逐條標證據強度
created: 2026-07-21
updated: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - wiki
  - ai-agent
  - memory
  - knowledge-graph
---

# Agent 維護知識庫的已知失效模式

本 vault 走的是「agent 全權維護、除 pre-commit 機械檢查（只查格式與連結）外無硬守門、內容靠事後 diff review」路線（見 [`AGENTS.md`](../AGENTS.md) 與 [`SYSTEM-DESIGN.md`](../schema/SYSTEM-DESIGN.md)）。這個選擇有對立論述與已知失效模式，依寫入慣例第 6 條**應明列而非丟棄**。本頁收攏 2026-07-21 一輪四路平行搜尋的結果，逐條標**證據強度與場景差距**——多數來源的實驗場景與「23 頁個人 vault」差距很大，方向可借鏡、速率不可直接套用。

與 [[LLM-Wiki-生態實作比較]] 的分工：那頁比各實作**怎麼做**，本頁記這條路線**怎麼壞**。

## 機制上成立的失效模式

### 1. 迭代重寫必然累積失真（Broken Telephone）

模型反覆處理自己的輸出時，每輪都是一次有損重編碼，失真隨鏈長累積。作者結論是**退化不可避免，但可用 prompt 策略減緩**。

**強度：同儕審查**（[LLM as a Broken Telephone, ACL 2025 長文](https://aclanthology.org/2025.acl-long.371.pdf) / [arXiv:2502.20258](https://arxiv.org/abs/2502.20258)，三資料集各 150 篇，指標含 BLEU/ROUGE/BERTScore 與 FActScore）。本輪經同儕審查的直接證據之一（另一篇為第 3 條的 CLAIRE，EMNLP 2025 主會）。

**場景差距（重要）**：其迭代載體是**翻譯往返鏈、每輪強制全文重生成**；本 vault 的 wiki 頁多為**局部編輯**且每輪有 `raw/` 原文可回錨，重寫壓力小得多。**方向成立，速率不可套用**（每輪衰減曲線未取得，PDF 文字層抽取失敗）。

**對本 vault 的推論**：真正危險的不是「改很多次」，是**不回讀 `raw/` 就直接改 wiki 頁**——那才是無錨點的迭代鏈。

**補充佐證（2026-11-09）：整篇重寫會一步塌縮。** ACE（[arXiv 2510.04618](https://arxiv.org/abs/2510.04618)，ICLR 2026 poster）把這個現象稱為 context collapse：讓 LLM 每一步都整篇重寫累積的 context，在 AppWorld 上第 60 步還有 18,282 tokens、準確率 66.7，下一步就塌成 122 tokens、準確率 57.1，低於完全不做 adaptation 的 63.7。ACE 的解法是 LLM 只產出增量 delta，由非 LLM 的邏輯合併進既有內容。**強度**：同儕審查論文，但只是單一案例，沒有測量發生頻率；場景是 agent playbook，不是 wiki。**含意**：與上方推論同方向，改既有頁時用局部編輯，不要整頁重寫。

**補充佐證（2026-12-24）：失真偏向調高確定性，prompt 指示擋不乾淨。** 兩篇 EMNLP 2026 主會論文把本條與第 2 條接在一起。

- [From 'May' to 'Is': Certainty Distortion in Language Model Rewriting](https://arxiv.org/abs/2606.07951)：改寫會改掉原文的確定性措辭，科學類文本失真率 37.5%–75%（單句 paraphrase 為 37.5%–64%，新聞改寫最高到約 75%），醫療類較低，為 12.5%–38.3%。失真有方向：多數模型調高確定性的機率是調低的 1.5–2 倍。摘要另稱 prompt 介入能降低但無法消除失真。**引用注意**：75% 是新聞改寫的上限，不可寫成「paraphrase 達 75%」。
- [FactRot](https://aclanthology.org/2026.emnlp-main.2472/)：反覆改寫時，每多一跳事實存活的勝算下降（OR=0.743/hop，p<.001；1,113 條事實、25 段 Wikipedia 段落、4 個模型）。加忠實度指示比中性 prompt 的存活率高約 0.13–0.16（絕對值）；依事實類型客製的指示在第 5 跳沒有量到比通用指示更好（Δ=0.026）。

**強度**：兩篇皆同儕審查。Certainty Distortion 的數字已回讀 arXiv HTML 全文逐一核對；FactRot 只核對到 ACL Anthology 摘要頁，信賴區間下界在該頁顯示為 0.022、deep-research 查證者讀 PDF 記為 −0.022（「未量到差異」與含零的區間相符，研判網頁掉了負號），引用區間前請回查 PDF。**場景差距**：素材是科學／醫療句子與 Wikipedia 短段落，不是 agent 維護的技術 wiki；兩篇都沒有比較局部編輯與整頁重寫。**含意**：`AGENTS.md` 第 7 條「局部編輯、非大改不可時回讀 raw」方向不變；只在規範裡寫「保留限定語」有用但不夠，也不必為數字、否定、條件句分別寫規則。

### 2. 壓縮改寫系統性丟掉限定語境

LLM 壓縮**不是均勻丟資訊，而是偏食脈絡類事實**（caveat、適用條件、限定詞）。壓縮後 context facts 佔比 25% → 9%，產物是「事實正確但決策含意相反」的摘要。

實測：naive 壓縮決策翻轉率 **33.0%**，對照「重讀原文」的雜訊底線 11.0%，超出兩倍以上。把被刪的脈絡事實補回可救回 37% 的翻轉案例（隨機補其他事實僅 16–19%）。**緩解實測**：只改 prompt（要求保留 decision-relevant 限定詞）即 33.0% → **21.3%**——純 prompt 級介入就吃掉最大一塊改善。**已被取代（2026-10-13）**：上列 33.0%／11.0%／21.3% 為 v1（2026-06-28）數字，當時 decision model 僅 Gemini-3.1-Flash-Lite；[v3](https://arxiv.org/html/2606.29251v3)（2026-09-17）改為 Gemini＋Claude-Haiku-4.5 兩模型平均，正文主結果修訂為 naive 壓縮翻轉率 **31.5%**、重讀原文底線 **7.0%**、contextualization 後 **21.2%**（皆 10-Q MD&A、壓縮器 GPT-5.4-Mini，v3 §4.2／§4.4／Table 2）。33.0／21.3 在 v3 只留在附錄 D／E 的 Gemini 單模型欄，11.0 全文已無。「超出兩倍以上」與「純 prompt 級介入吃掉最大一塊改善」的推論在 v3 數字下仍成立（31.5 vs 7.0 約 4.5 倍）。證據強度：一手 arXiv [v1](https://arxiv.org/html/2606.29251v1)／v3 HTML 逐字核對；論文仍為 industry track preprint，數字差異源於評估模型組成改變、非原結果被推翻。

**強度：preprint、非同儕審查**（[When Summaries Distort Decisions, arXiv:2606.29251](https://arxiv.org/html/2606.29251)，S&P 100 財報 MD&A n=300／法說 n=297），但對照設計紮實且有商用系統部署驗證。**已被取代（2026-10-07）**：2026-09 上傳的 [v3](https://arxiv.org/abs/2606.29251) comment 標為「EMNLP 2026 Industry Track」錄取（作者自述、屬 industry track，非主會）；本節引用的數字在 v3 仍存在（一手 arXiv 原文已回讀）——**此句已被取代（2026-10-13）**：v3 已修訂正文數字為 31.5／7.0／21.2，v1 的 33.0／21.3 僅存於附錄 Gemini 單模型欄、11.0 已移除，見上段標註；25%→9%、37%、16–19%、N=300／297 在 v3 逐字確認不變。

**場景差距**：量測的是金融下游決策翻轉，wiki 無等價指標。但**機制**（壓縮偏食脈絡）與「摘要頁／綜合頁改寫」高度同構，類比成立。

**對本 vault 的推論**：寫入慣例第 6 條的強度標註方向正確，但目前只綁 deep-research 產出。可擴大為通則——**改寫時限定詞（適用條件、反例、版本前提）優先於結論保留**。零基礎設施成本。

### 3. 真實 wiki 的矛盾以數值為大宗，且自動偵測不可靠

Wikipedia Vital Articles 955 條標註事實的實測：**約 3.3% 的事實與語料內他處矛盾**。類型分布：

| 類型 | 佔比 |
|---|---|
| 數值不一致（含 off-by-one 23.0%） | **54.7%** |
| 邏輯矛盾 | 17.5% |
| 定義差異 | 10.6% |
| 時間衝突 | 7.9% |
| 具名實體不一致 | 6.0% |
| 分類錯配 | 2.1% |
| 空間錯誤 | 1.2% |

同篇的 agentic 偵測系統 CLAIRE **AUROC 僅 75.1%**（小勝 NLI pipeline 72.2%、retrieve-and-verify 73.0%），作者自承仍有大量改進空間。

**強度：同儕審查（EMNLP 2025 主會），屬人類維護的真實 wiki 實測、非模擬**（[arXiv:2509.23233](https://arxiv.org/html/2509.23233)）。

**場景差距（2026-07-21 就地實測後修訂）**：Wikipedia 的數值矛盾之所以佔大宗，機制是**同一事實被大量獨立條目各自重述**——多人編輯、無交叉引用紀律。本 vault 不是這個模式：數字通常一頁展開、他頁連過去。當日對本 vault 的抽查結果：

- **日期漂移查無實例**——表面上散亂的多個拍板日期（07-10／07-17／07-20／07-21）經比對皆為**不同事件**，非同一件事被寫成不同日期。
- **數字跨頁重述確實存在**（`90.2` 見於 4 頁、`1,642` 見於 3 頁、「25 條」見於 6 頁），故漂移機制結構上成立；**但未查到任何實際不一致**。

**因此：機制可遷移，優先度不可遷移。** 對此規模且有交叉引用紀律的 vault，數值一致性是**潛在風險而非現存問題**——原先「投報比最高的補強方向」判斷過強，已撤回，未為此新增 lint 規則。

**仍成立的推論**：**自動矛盾偵測本質不可靠**（AUROC 75.1%，即隨機抽一對正／負樣本只有約四分之三能被正確排序；AUROC 不是分類正確率、不能換算成錯誤率，但離可用的偵測器仍遠）。本 vault「語意項一律自主修補」等於在該鑑別力的偵測器上直接執行寫入；不必改回只報告，但修補動作應在 diff 中可辨識。

**補充佐證（2026-12-24）：單一文件內的不一致，最佳模型也只找回約三分之二。** FIND benchmark（[arXiv 2512.18601](https://arxiv.org/abs/2512.18601)，375 題測試＋125 題開發，每題是一份由領域專家手動植入一處不一致的長文件）上，最佳模型 gpt-5 找回 64% 的植入項。模型額外回報、未對上植入項的發現，經人工評定為真不一致的比例平均 52.5%（各來源 42.4%–65.7%），放寬為「有幫助」是 66.6%。**強度**：單一 preprint（2025-12，未見同儕審查），數字已回讀 arXiv HTML 全文核對；人工評分者一致性低（Cohen's kappa 0.31／0.38）。**引用注意**：摘要寫「漏掉近半」與 64% 不符，應引「漏約 36%」；摘要另有「50 篇 arXiv 論文 196 條建議中 136 條屬實」是另一組資料，不要與 52.5% 混用。**場景差距**：測的是單一長文件（以金融報告為主）內部，不是跨頁矛盾。**含意**：與 CLAIRE 同方向，語意層 lint 的發現是待查證的線索，「無發現」不代表無矛盾。

**對本 vault 真正該管的不是數字準不準，是數字帶不帶限定詞。** 這是第 2 條而非本條的範疇——一個掉了限定詞的正確數字，比一個有限定詞的粗略數字危險得多，因為它讀起來完全可信。這兩件事機制不同、緩解手段也不同（前者靠一致性掃描，後者靠改寫時的寫作紀律），常被混為一談。

### 4. 「事後看 diff」這條防線本身會鬆動

automation bias：人把自動化輸出當認知捷徑，產生 commission error（接受錯誤輸出）與 omission error（沒發現 AI 漏掉的）。文獻另指出**提供解釋會提高接受度但通常不改善判斷準確度**，有效的是提高實際驗證投入。

**強度：綜述級文獻**（涵蓋同儕審查研究；[automation bias review](https://www.researchgate.net/publication/392771285_Exploring_automation_bias_in_human-AI_collaboration_a_review_and_implications_for_explainable_AI)、[MIT SMR](https://sloanreview.mit.edu/article/ai-explainability-how-to-avoid-rubber-stamping-recommendations/)、[Bias in the Loop, HDSR 8.2](https://hdsr.mitpress.mit.edu/pub/nrcn4h7d/release/2)）。**註**：常被引用的「跟隨錯誤建議比率高出 26%」一數取自搜尋摘要、未讀原始系統性回顧全文，**當方向性而非精確值**。

**場景差距**：研究場景為醫療／招募等即時決策，不是事後讀 diff；共通的是「人審查機器輸出」的結構，不共通的是時間壓力與責任歸屬，遷移性評為中等。

**對本 vault 的推論**：內容失真的唯一防線是使用者事後看 GitHub diff（pre-commit 只擋格式與連結），而其失效模式**不是「不看」，是「看了但看不出」**——當 diff 是流暢繁中散文、風格與既有頁一致時，被無聲刪掉的限定詞最難察覺，而那正是第 2 條實測的主要失真形態。**緩解方向是改變 diff 的可審性而非增加審查量**（例如 commit message 列出本輪改寫／刪除了哪些既有主張，把 omission 轉成 commission），文獻亦顯示增加 review 次數不等於增加 review 品質。

### 5. 反覆固化會讓原本有用的記憶變壞

讓 LLM 把經驗持續改寫成抽象記憶（consolidation），記憶的效用會先升後降，最後可能跌破不用記憶的基線。即使拿正確解答來固化，GPT-5.4 仍在 54% 原本不靠記憶就解得出的 ARC-AGI 題目上失敗。作者把退化追到固化這一步，而不是經驗本身：同一批軌跡換一種更新排程，就會產出性質不同的記憶；一次固化勝過串流固化，代表**傷害來自反覆改寫**。只保留原始軌跡、不做抽象化的對照組，表現與受測的固化器相當。在提供保留／刪除／固化三種動作的環境裡，讓 agent 自選時它預設保留原始紀錄，準確率是強制固化組的兩倍。作者的建議是把原始紀錄當一等證據保留，固化要明確設閘門觸發，不要每次互動後都跑。

**強度：preprint、未同儕審查**（[Useful Memories Become Faulty When Continuously Updated by LLMs, arXiv 2605.12978](https://arxiv.org/abs/2605.12978)；七種記憶框架、兩種 backbone，附重複執行的變異數；2026-11-09 回讀 HTML 原文核對）。

**場景差距**：受測的是 agent 經驗記憶（ARC-AGI、WebShop、ALFWorld、AppWorld），不是研究型 wiki；它有任務成敗可量，wiki 沒有。

**對本 vault 的推論**：這是第 1 條在「固化」場景的直接實證，也支持現行設計的兩個選擇：`raw/` write-once 保留原始證據、ingest 只動當輪頁與描述到改動主張的連入句而不做全庫反覆重整。若要讓 AI 多做結構整理，應該增加的是**有閘門的觸發點**，不是提高改寫頻率。具名系統的做法對照見 [[AI-自主整理知識庫的機制]]。

### 6. 自己寫的文件會被自己優先引用（RAG collapse）

LLM 透過檢索讀到自己先前寫的參考資料時，會不成比例地引用它：自寫文件的引用率是 38.9%，別的 AI 寫的原文 9.4%，人寫的原文 7.4%，控制文件品質後差距仍在。1,528 次模擬中，79.6% 最後以同質化收場：實體類問題的「答案相同率」從第一輪不到 30% 升到 90% 以上。**混入一份自寫文件就可能觸發**；而且驅動因素是「自己寫的」，不是「AI 寫的」，所以只過濾 AI 生成內容的做法攔不住。

**強度：preprint、未同儕審查**（[RAG Collapse, arXiv 2608.22118](https://arxiv.org/abs/2608.22118)；三個模型家族、1,019 個問題、超過一百萬次 API 呼叫；2026-11-09 回讀 HTML 原文核對引用率與崩潰比例）。崩潰的表現是同質化，不是量測到的事實錯誤。

**場景差距**：模擬的是搜尋工具取回自寫網頁、反覆重生成答案，不是 wiki 維護；但「agent 讀自己寫的頁、再據以寫新內容」的結構同構。

**對本 vault 的推論**：本 vault 的 wiki 全由 agent 撰寫，Query 與補缺口都會讀回這些頁。風險最高的情境是**拿 wiki 頁當新主張的唯一證據**，等於讓自寫文件為自己背書。緩解方向是新主張必須引用外部一手來源；這也和 [arXiv 2608.24306](https://arxiv.org/abs/2608.24306) 的發現一致：多 agent 研究管線裡，把綜合筆記換成來源原文片段，citation recall 約升 5 點、precision 升 3–7 點。

## 判定為不適用的類比

- **model collapse ——【勿引用】**。它講的是**用合成資料遞迴訓練導致模型權重層的分布崩塌**（尾部消失、方差塌陷，如 [arXiv:2509.04796](https://arxiv.org/html/2509.04796v1)）。本 vault 沒有任何訓練環節，模型權重不因 wiki 內容改變；唯一共同點只是「遞迴吃自己輸出」這個表層描述。**用它論證 wiki 退化會讓論點站在不成立的基礎上**；機制上真正類比得上的是上面第 1、2 條。註（2026-11-09）：檢索層另有一個不需訓練、會發生在本 vault 的同構機制 RAG collapse，見第 6 條；model collapse 本身仍判定不適用。

## 無法驗證的盲點

**沒有機制能證明 agent 真的在行動前搜尋過知識庫、真的用了取回的內容、真的因此改變了行為。** 這是 [Wuphf 第三方 review](https://zby.github.io/commonplace/agent-memory-systems/reviews/wuphf.html) 對該專案的批評，明指找不到 with/without-memory 的 ablation——**本 vault 同樣暴露**，我們沒有任何機制驗證這批 wiki 頁真的改善了回答品質。

目前無解法，記為已知盲點而非假裝不存在。相關但方法論最嚴謹的一篇是 [Progressive Disclosure for LLM-Maintained Wiki KBs, arXiv:2607.04576](https://arxiv.org/pdf/2607.04576)（HTML 版可直接讀取：[arxiv.org/html/2607.04576v2](https://arxiv.org/html/2607.04576v2)；**預註冊 ablation**，題目與本 vault 幾乎完全對口），但其 PDF 文字層抽取失敗、**未取得任何數字**（已於 2026-10-13 取得，見下），只取到方向性描述（progressive disclosure＋prompt caching 降成本、觀察到 drift/contradiction/orphan/bloat、建議週期性 garbage collection）——**已被取代（2026-10-13）**：上述括號內的方向性描述（prompt caching 降成本、drift/contradiction/orphan/bloat、週期性 garbage collection）**不屬於該論文、勿引用**——v1／v2 全文皆無這些詞，prompt caching 只作實驗干擾控制與參考文獻出現。論文實際主張（[v2](https://arxiv.org/html/2607.04576v2)，2026-10-07）：在 709 頁 LLM 維護的 markdown KB 上做預註冊 ablation，四個 arm 頁面內容 byte-identical、只差存取結構（catalog＋每頁一行摘要＋keyword 檢索）；主結果：retrieval 組（A3）答案品質對基線（A0）非劣效（composite +0.01，95% CI −0.27～+0.26，預註冊邊界 δ=0.5，非劣效但非優越）；成本在 enforced／free／forced catalog-preload 三條件分別降 30%／34%／58%，CI 皆不含零，且省錢**不是**來自避免載入 monolithic index——能力強的 self-routing agent 本來就不載，而是來自更精準的存取（引用頁數與 tool turns 較少）。[v2 摘要](https://arxiv.org/abs/2607.04576)自承兩項限制：(1) 人類評分者與 gpt-5 judge 一致性遠低於預註冊門檻（κ<0.60 須重評；實測 correctness κ=0.30、completeness 0.56、citation 0.10），作者列為 disclosed deviation，品質結論倚賴 judge＋敏感度分析；(2) forced catalog-preload 條件下非劣效未建立（A3−A0 = −0.39，CI −1.01～+0.19），且僅取兩個最可靠維度時 A3 有小幅顯著劣勢（−0.18）。定位改為「唯一預註冊（OSF 2026-07-03）、但評分效度自承不足」，不再稱「方法論最嚴謹」。證據強度：單一作者 arXiv preprint、未同儕審查、單一 KB、單一人類評分者；以上數字皆自 v1／v2 HTML 全文與 abs 頁回讀確認。正文細節見 §5.1／§5.2／§5.5。

## 對立論述（Wuphf Show HN 串）

[Show HN 討論串](https://news.ycombinator.com/item?id=47899844)（260 分）是對「全 LLM 維護 markdown wiki」最集中的公開批評。以下歸屬**經 HN Algolia API 抓原始留言逐則核實**——初次以 WebFetch 讀取時，摘要模型錯置引言歸屬**並虛構了一段作者回覆**，該虛構內容已剔除。這本身是可操作的教訓：**二手摘要讀討論串不可靠，具名歸屬必須回原文核對**。

| 批評 | 提出者 | 性質 |
|---|---|---|
| 「agent 未經人眼寫的內容衰減最快；六個月後有自信但錯誤的條目，lint 分不出來」 | Abby_101 | **半 firsthand**（"my own LLM features"），無數據、無可驗證產物 |
| 「壞條目被其他 agent 引用，最後整個知識庫都是自信的胡說」 | ryanshrott | 個人經驗值；其提出的「投票制」緩解措辭為 "Some teams use…"，**屬轉述非自身實測** |
| 「Everyone is writing. Nobody is reading.」 | simsla | **純推測**，一句格言、無經驗陳述 |
| 「怎麼阻止 LLM 寫太多？我建過幾套類似系統，都太容易讓 LLM 一直記錄到整個系統變成一團亂、越大越沒用」 | johntash | **本串最紮實的 firsthand**（實際建過多套、實際失敗），但他補充那是幾年前的實驗、新模型或許不同，屬**過期經驗**；他自己也未提出解法 |
| 「Karpathy 的設定依賴一個 LLM 必須手動保持同步的 index.md，而 LLM 不擅長這件事，staleness 會跨 session 累積」 | jermolene（TiddlyWiki 原作者） | **具名資深實作者的設計判斷**，非實證量測 |
| 自 2026-02 起實跑 LLM-writes-a-wiki，正面經驗（環境設定知識的回存與重用） | 0123456789ABCDE | firsthand **成功案例**，列出以免單邊呈現 |

**判讀**：批評有力度但**證據薄**——全串無人提出可驗證的量化證據，也無人做過對照。串中唯一收斂的建議是「draft freely, promote on approval」，但那是 Wuphf 這類**多 agent 團隊**場景的解法（多 agent 互相污染）；本 vault 是單使用者＋單 agent，capture 與 promote 之間沒有第三方，加 promotion gate 大概率只是把「事後看 diff」改名成「事前看 draft」，同時違反零守門設計。**故不因此串採用 promotion gate。**

真正該吸收的是兩條不需守門即可處理、也不與設計衝突的：**寫太多**（johntash）與**物化索引漂移**（jermolene）。後者值得特別記——本 vault 的 `wiki/01.index.md` 正是手動維護的物化索引，而 Obsidian Bases（`.base`）就是 jermolene 所說的計算式視圖，vault 曾在 [YouTube 自動產物](https://github.com/lllloo/obsidian-memory/tree/4451380c31878fd7aaeeae2efcbb4a55bdb59a08/feeds/youtube)使用（2026-10-13 已退場，連結為 Git 快照）。23 頁尚不急，是為 100+ 頁預備的方向。

## 不可引用的數字（附理由）

被查證否決但仍記錄，防日後誤引：

- **「向量搜尋讓 recall 從 58.2% 提升到 71.4%」**（nashsu/llm_wiki）——單一 repo 自報、無公開方法論、無獨立驗證，baseline 是自家關鍵字搜尋。**勿外推。**
- **「LLM wiki 超過 5–10 萬 token 就失效」**——多篇 2026 部落格互相轉述，**未找到原始實測來源**。不可當事實引用；但它指向的問題（index 頁隨頁數線性膨脹）是真的，值得自行觀察。
- **Agent Drift 的「漂移中位數第 73 次互動出現」**（[arXiv:2601.04170](https://arxiv.org/html/2601.04170)）——**全來自模擬**、preprint、未同儕審查，且各項數據整齊得可疑（所有緩解 p<0.001、效果單調遞增）。**尤其別把「73 次互動」寫進任何頁面。**
- **Knowledge Compounding 的「−84.6%」**（[arXiv:2604.11243](https://arxiv.org/abs/2604.11243)）——**僅 n=4 查詢**、單一系統、30 天數字為**推估非實測**。其理論框架另有價值（見 [`SYSTEM-DESIGN.md`](../schema/SYSTEM-DESIGN.md)「為何有效」），**但數字勿引**。
- **[Silent Failure in LLM Agent Systems, arXiv:2606.08162](https://arxiv.org/pdf/2606.08162)**——~~單作者、無實驗的立場論文，「熵原理」是隱喻不是量測。概念貼切但**無證據價值**。~~ **已被取代（2026-10-13）**：回讀[原文 HTML](https://arxiv.org/html/2606.08162)，論文 §6「Experimental Verification」有四個自建平台實驗套件、約 4 萬次受控試驗與 Table 1–4，熵公式標為「Empirical Law」並從實驗資料估 α（§6.4，α_ref ≈ 0.0046），「無實驗」「隱喻」為誤判。但仍**單作者、僅 v1 preprint、未同儕審查**，且：摘要宣稱的 100,000+ 生產觀察正文無資料、§7.4 自承留待未來；α 估計只有「best-fit exponential（R²>0.95）」一句、權重與原始序列未公布、Figure 6 的 α=0.040 與 §6.4 的 0.0046 相差近 9 倍未解釋；Figure 7 的 3,336 runs 與 Real 套件 10,008 trials 不一致。概念貼切但實證透明度不足，**數字勿引**（結論不變，理由修正）。證據強度：arXiv HTML 全文一手回讀；PDF 未逐字核對，α 估計細節依摘要層級。

## 關聯

- 實作面對照：[[LLM-Wiki-生態實作比較]]——那頁比各實作怎麼做、哪些設計已收斂，本頁是同一批來源的失效面；兩頁共用 Wuphf 與 HN 串的證據基礎
- 自主整理的做法：[[AI-自主整理知識庫的機制]]——第 1、5、6 條是該頁「讓 AI 多整理」時要防的失效；該頁整理具名系統怎麼用偵測分級、原始層校驗與增量上限來避開
- 記憶系統定位：[[Claude-Code-記憶系統六層比較]]——本頁的失效模式限於 Level 5（自組織知識庫）路線，向量／自動抽取路線的失效模式另見 [[Mem0]]
- 同構的抽取污染：[[Mem0]]——其「LLM 每次寫入抽取原子事實」在長時 agent 上自我放大污染，與本頁第 1、2 條同屬「反覆重編碼」家族，是本 vault 不採自動抽取的反面對照
- 工具清單：[[Memory-Atlas]]——本頁記這條路線怎麼壞，該頁是同一家族的中立工具目錄（含授權與自建難度），兩頁同為 2026-07-21 同一輪搜尋的產物
- 空氣數字的既有清單：[[AI-自主工作流的實證檢驗]]——該頁已列必須停止引用的數字，本頁末節是同一紀律在 agent 記憶領域的延伸
- 品質訊號的缺口：[[LLM-as-judge-知識庫頁面評分]]——本頁「無法驗證盲點」一節指出品質回饋全靠人眼看 diff，該頁調查自動化品質評分的可行性，結論是現成方案沒有為互聯知識庫設計者，且 LLM 自評受 self-preference bias 限制

## AI Engineer 2026 相關演講

以下逐場深讀頁引用本頁作為脈絡或對照（2026-11-19 批次 ingest），跨場比較見 [[AI-Engineer-演講精華-AI-工作流程]]：[[Dmitry-Buykin-每週小幅修剪取代大重寫]]、[[Girish-Konda-把-sub-agent-當分散式系統]]、[[Meta-值班團隊-給每個輪替一個-AI-隊友]]。2026-12-22 批次補一場：[[Steve-Yegge-經營軟體工廠的五個管理問題]]，agent 把使用者每句批評都寫成規定、不願刪除，規則疊到約 2,000 個待辦卻沒有一個能被領走（單人自述、無量測）。
