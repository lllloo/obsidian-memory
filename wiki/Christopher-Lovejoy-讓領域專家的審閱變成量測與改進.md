---
title: Christopher Lovejoy 讓領域專家的審閱變成量測與改進
description: Anterior 以醫療必要性審查為例：臨床專家在同一畫面標對錯、失敗類型與缺少的知識，產出指標、失敗資料集與待驗證的改動
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/MRM7oA3JsFs-make-your-llm-app-domain-expert-build
published: 2025-07-29
parent: "[[wiki/01.index]]"
tags:
  - evaluation
  - ai-agent
---

# Christopher Lovejoy 讓領域專家的審閱變成量測與改進

病歷寫「八週前開始物理治療」，之後沒再提，算不算「保守治療至少六週無效且有紀錄」？Anterior 的 Christopher Lovejoy 在 [[AI-Engineer-Lovejoy-Make-Your-LLM-App-a-Domain-Expert]] 用這題說明垂直領域的 last mile problem：模型缺的是這個客戶、這個流程怎麼解讀規則。這是 AI Engineer World's Fair 2025（2025 年 6 月初）約 19 分鐘的演講，影片 2025-07 上架。Lovejoy 當過八年醫師，之後七年做醫療 AI；當時任職的 Anterior 替保險業者做臨床審查工具，以下數字都是當時的自報值。

核心主張（[1:16](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=76s)）："the system that you build for incorporating your domain insights is far more important than the sophistication of your models and your pipelines"。

## 一個問題裡的三個判斷

Anterior 的 AI 叫 Florence。案例是膝痛病人被建議做膝關節鏡手術，Florence 要回答其中一題：是否有至少六週保守治療無效的紀錄（[3:09](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=189s)）。

| 用語 | 藏著的判斷 |
|---|---|
| Conservative therapy | 物理治療、減重相對於手術算保守；藥物在某些情境是保守治療，在另一些情境是較積極的選項 |
| Unsuccessful | 症狀明顯改善但沒有消失，算成功還是失敗？部分改善也算的話，要有人訂門檻 |
| Documentation for at least six weeks | 病歷只寫了開始日，能不能推定持續做完？流程要規定可以從紀錄的沉默推論多少 |

閱讀頁註明這是示例中的準則，不是通用的給付規則。

## 成效數字

Lovejoy 說投入大量 pipeline 工作後，核准照護申請這個主要任務停在約 95%，改用下述系統迭代後到約 99%（[5:42](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=342s)）。閱讀頁對照他的投影片：某一個客戶在八週內 F1 從 95.73% 升到 99.24%。口頭說的是 accuracy，投影片標的是 F1，兩者都沒有樣本數或評測方式。Anterior 的保險客戶涵蓋約 5 千萬美國人；閱讀頁提醒這是客戶的承保人口，不是 AI 審過的病人數。

## 量測：先定指標，再給錯誤分類

1. **挑一兩個客戶最在意的結果。** 醫療必要性審查是 false approval（[7:21](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=441s)）：不該核准的照護被核准，病人可能接受不必要的治療，保險業者也付了錢。別的領域他舉合約分析的漏掉關鍵條款、詐欺偵測的金額損失、教育的考試成績。
2. **建 failure-mode ontology**（[8:18](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=498s)）：AI 會怎麼錯的分類。Anterior 的三大類是 medical record extraction、clinical reasoning、rules interpretation，底下再分子類並持續修訂。Lovejoy 要求由領域專家主導，只看 trace 的人缺少流程脈絡（[9:01](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=541s)）。
3. **兩件事在同一次審閱做完**（[9:15](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=555s)）：內部 dashboard 右邊是病歷與適用準則，左邊是 AI 的決定與理由；臨床人員標對或錯，錯的再選失敗類型。
4. **把 false approval 數按失敗類型排名**（[10:08](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=608s)）。投影片示例排第一的是時序推理錯誤，其次是解剖位置錯誤。PM 照這個排序決定先修哪一類。

## 改進：失敗資料集與知識按鈕

- **失敗資料集**（[11:14](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=674s)）：例如上週進 production、同屬某一失敗類型的 100 個案例，交給工程師反覆測。Lovejoy 認為 production 案例比合成資料更能代表實際輸入。
- **跨版本追分數**（[11:29](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=689s)）：每個失敗資料集隨 pipeline 版本畫一條線。資料集是挑失敗案例組成的，起始分數本來就低；各類分開畫，才看得到某一類退步。
- **領域知識按鈕**（[12:54](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=774s)）：臨床人員在審閱畫面直接提議缺少的知識。一個例子是病人明明有某疾病，模型卻判定沒有疑似，可補上醫療情境中 suspicion 怎麼解讀；另一個是推理要用到模型拿不到的評分系統。
- **上線前先驗**：提議先用該類失敗集與較廣的 eval 集驗證，再決定是否上線；可以由 eval 自動放行，也可以加人審（[14:04](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=844s)）。Lovejoy 說這一輪可以在同一天走完（[14:11](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=851s)）；閱讀頁稱之為可能的情境。

一次專家審閱同時給三樣東西（[14:26](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=866s)）：performance metrics、failure modes、suggested improvements。

## PM 站在中間

[16:49 起](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=1009s)的完整流程：

1. 專家審 production 輸出，產生指標與失敗標籤。
2. 有領域背景的 PM 依各失敗類型對客戶在意結果的影響排優先。
3. PM 給工程師一個失敗資料集與門檻，例如從 0% 或 10% 做到 50%。這是示意值，也不是整體準確率目標。
4. 工程師改 prompt、換模型或做 fine-tuning，反覆跑 eval。
5. 達標後把改動與影響交回 PM。
6. PM 連同對產品其他部分的影響一起決定是否上線。

第 4 步建議先改 prompt，不要先做 fine-tuning。Lovejoy 2026-02 [回頭檢視](https://chrislovejoy.me/sour-lesson)時說，為臨床推理做的 fine-tuning 在 12–18 個月內就被通用模型追平，垂直領域也該先從 prompt 下手；領域知識注入和專家審閱系統用了兩年多仍在 production（本人經驗談，無量化數據）。

問答補充：審閱者要實際做過這個流程，臨床推理最好找相關專科的醫師，較簡單的任務可以交給資淺的臨床人員（[14:55](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=895s)）。工具是自建的，因為審閱輸出要餵進平台好幾處（[15:35](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=935s)）。起步通常先在內部聘人審閱；客戶想自己驗證時，同一種介面可以變成給客戶用的產品（[16:08](https://www.youtube.com/watch?v=MRM7oA3JsFs&t=968s)）。

這套分工只適合品質量得出來的任務。Lovejoy 在 [2026-04 的續講](https://ai.engineer/talks/kfSDc2eVLo4-leverage-domain-expertise-chris-lovejoy-notius)把專家的角色分成三種（依主辦方閱讀頁，出自三家公司的個案）：

- **Oracle**：專家自己審、自己改。品質主要靠品味、量不出來時用這種，一個人看不完就分給多位專家。
- **Evaluator**：專家定指標與審閱方式，工程師改，也就是上面的流程。
- **Architect**：專家設計自動評估與改進的系統，等人工修不過來、而且改進能自動化時才需要。

## 強度與限制

- 講者是 Anterior 員工，成效數字全是自報：單一客戶、八週前後比、無對照組、無樣本數，accuracy 與 F1 的標示也不一致。他提到的 KLAS Points of Light 是業界表揚，閱讀頁註明詳細內容要另外取得存取權。
- 不要把「KLAS 驗證 99.24%」當成獨立評測引用。這是 Anterior [新聞稿](https://www.prnewswire.com/news-releases/anterior-partners-with-stellarus-to-allow-health-plans-to-deliver-real-time-ai-driven-prior-authorization-302832592.html)的說法；KLAS 的[公開摘要](https://klasresearch.com/report/points-of-light-2025-case-study-25-removing-inefficiencies-during-prior-authorization-using-an-ai-enabled-clinical-reasoning-engine/3785)只寫核准所需時間減少 99%、臨床準確率高，沒有準確率數字或評測方法（完整報告要登入，未讀到）。
- 「同一天修好」沒有統計，不知道多常發生；知識條目越加越多之後怎麼處理彼此衝突或退役，這場沒有談。
- 本頁判讀：這裡的 failure-mode ontology 是一張錯誤分類表，用來標記與排序，沒有可推論的形式語意，和 Coyle 談的 RDFS、OWL 是同詞不同物。
- 可能已過時（2025 年的演講）：模型做到約 95% 就飽和的基線觀察、Anterior 的客戶規模與成效數字、Florence 的產品狀態。2026-12-24 查到的現況：[官網](https://www.anterior.com/)仍以 Florence 為主力，只在條件明確符合時自動完成，其餘附上證據交給合格人員；上述 2026-07 的新聞稿仍寫客戶涵蓋逾 5 千萬人、準確率 99.24%，官網則另列客戶 MedWatch 的臨床準確率 97%，兩個數字都沒附評測方法（皆為公司自述）。

[[Doneyli-De-Jesus-與-Annabell-Schafer-高風險-agent-的-evals]] 同樣在受監管領域靠專家審閱建評測，分工卻不同：那頁記的建議是不要叫領域專家發明分類學，只收簡短評語，再由 LLM 聚類成失敗類別；Lovejoy 讓臨床專家主導分類，並在審閱當下選標籤。[[Dmitry-Buykin-每週小幅修剪取代大重寫]] 支持同一個方向，判斷什麼該留下的是真實任務與領域專家；那頁談的每週修剪，正是本場沒處理的「知識加多之後」。跨場對照見 [[AI-Engineer-演講精華-記憶與領域知識]]。
