---
title: Stephanie Jarmak 像科學家一樣測試 AI agent
description: Omni 講者談以實驗設計評測 agent：模型與 harness 交互作用、工具管線追蹤、程式碼閘門、獨立紀錄稽核與 shadow 驗證，附回查
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/A3FL_zTQKU0-dont-trust-your-ai-agents-test-them
published: 2026-10-23
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - testing
  - evaluation
---

# Stephanie Jarmak 像科學家一樣測試 AI agent

來源：AI Engineer NYC（2026-10-13）演講〈Don't Trust Your AI Agents. Test Them Like a Scientist〉（投影片原題〈Lies, Damned Lies, and Evals: How to trust your agents when the stakes are high〉）的官方閱讀頁與精確時間碼機器逐字稿，落地於 [[AI-Engineer-Jarmak-Test-AI-Agents-Like-A-Scientist]]。YouTube 影片 ID `A3FL_zTQKU0`，片長約 17 分鐘（17:11），2026-10-23 上架。講者背景、相關論文與開源專案另以 `sjarmak.ai`、arXiv、GitHub、Terminal-Bench 4 與 Omni 公開資料回查（2026-12-17）。要引用本場數字時，優先查講者公開的[演講資料頁](https://sjarmak.ai/talks/lies-damned-lies-and-evals/)：含 14 張投影片全文、逐張限制與來源網址，但所附備註是準備稿，不是現場逐字稿。

**一句話**：對高風險的 AI agent，不要問「它有多聰明」，而要像實驗科學家一樣追問「這組數據到底證明了什麼」。把公開排行榜縮回候選名單工具，針對實際會跑的模型＋harness＋任務組做重複對照，逐段追蹤工具是否真的被用上、計分尺有沒有被鑽漏洞、閘門是否真的能擋下執行、紀錄本身能不能信，最後用 shadow 與線上實測收尾。

## 講者與立場

Stephanie Jarmak 為 Omni Analytics 的 AI Engineer（演講時剛入職數週），負責建立該公司 BI 與 governed semantic layer 平台（旗下 agent 名為 Blobby）的評測框架。在此之前，她在 Sourcegraph 任職一年，先擔任 coding agent Amp 的 solutions engineer，後轉入評測基礎設施，並建置大型跨 repo 評測基準 [CodeScaleBench](https://www.sjarmak.ai/projects/codescalebench)。轉職軟體前她是行星科學與天文學研究員（UCF 物理／行星科學博士，曾參與 NASA 與哈佛史密松天體物理中心研究、現仍為 NASA SciX 研究協力）。

**立場與商業脈絡**：本場幾乎沒有產品推銷，未推銷 Omni 付費方案，僅在談論實務分類時舉了 Omni 內部評測 Blobby 的例子，並於結尾分享她個人維護的開源技能庫 `sjarmak/coding-agent-workflows` 與 300 頁評測專論（arXiv 2608.13867）。整場偏向研究人員的方法論與防踩坑框架，反覆主動強調各項實驗的**未證明邊界**（例如「並未證明已修復」「未測正式環境影響」「非實測流量」）；不過多數內部數據（Sourcegraph MCP 實驗、個人軟體工廠稽核、28/28 hash 實驗細節）屬講者自報，外部僅能核對部分旁證（**已被取代（2026-12-24）**：28/28 出自 Dai 等人的論文，不是講者自報，見第 9 節；Sourcegraph 實驗仍屬自報，但計分紀錄已公開，見第 1 節）。

## 演講脈絡（依順序）

> 註：官方閱讀頁正文編號從 **04 直接跳到 06**（漏掉 05 節，該處對應投影片 Slide 8 的 295 檔 grep 計分稽核）（**已被取代（2026-12-18）**：現行官方閱讀頁這一節完整存在，是本 vault 的 raw 落地時漏抓，不是官方漏節；漏抓段落已補為 [[AI-Engineer-Jarmak-Test-AI-Agents-Like-A-Scientist-Supplement]]），且多處略去投影片上的統計值（如 `t = 0.27`）、實驗限制註記（如「explicitly not measured traffic」）與公式（**已被取代（2026-12-18）**：這些都寫在閱讀頁的投影片章節圖說裡，只是正文沒帶）；逐字稿亦有個資與指標口誤（將 F0.5 說成 F1）。以下對照投影片摘要、閱讀頁與逐字稿原話還原完整順序，出入處就地標明。

### 1. 開場案例：便宜 28%，但檢索失敗沒修好（0:12–2:41）

- 在 Sourcegraph 測試 code-search MCP 工具時，她的目標是找出「為什麼 coding agent 不用我給它的搜尋工具」，並嘗試修改 initial prompt 促使它呼叫工具。
- **投影片呈現的完整數字**（逐字稿僅提 28%，閱讀頁正文也未收錄後三項）：
  - 觀測成本下降 **28%**；
  - 主評測分數變化 **+0.0048，t = 0.27**（統計上遠不顯著）；
  - 執行耗時增加 **3.9%**。
- **三個數字不是同一組比較，不能讀成「便宜 28% 但慢 3.9%」**：依講者公開的[實驗紀錄](https://github.com/sjarmak/codeprobe/blob/main/docs/investigations/codeprobe-2txc/eval_writeup.md)，成本與分數來自問答類任務（5 題各跑 3 次），這組滿分的四題反而跑得更快；耗時來自另一組開發任務，改動前每題只跑 1 次，作者自註受此干擾。同一組問答任務不掛這個 MCP 時平均 1.000，掛上後改 prompt 前 0.914、改後 0.919（改後與不掛的差距未達顯著；單一 repo、單一模型）。
- 檢查完整 trace 後發現：**搜尋依然漏掉相關證據，agent 依然跳過該 MCP 工具，且直接相信空結果（以為資訊不存在）**。**已被取代（2026-12-24，僅「跳過該 MCP 工具」一項）**：這是現場口述，與她的書面紀錄不一致。[實驗紀錄](https://github.com/sjarmak/codeprobe/blob/main/docs/investigations/codeprobe-2txc/eval_writeup.md)寫的是 agent 有用 Sourcegraph 搜尋，工具漏回實際存在的欄位，agent 就斷言「不存在」；[書第 18 章](https://www.sjarmak.ai/books/engineering-reliable-coding-agents/agent-topology-dynamic-task-allocation)也這樣描述。所以該修的是「怎麼處理空結果」，不是催 agent 多呼叫工具（作者自報，逐步 trace 未公開）。
- **科學判讀**：便宜 28% 可以開啟另一場研究「為什麼成本變動」，但**完全不能拿來證明搜尋整合有效**；主分數只差 `+0.0048`（`t = 0.27`）也**不代表品質等價**（統計檢定未達顯著不等於「沒有差異」）。把次要好消息拿來替失敗的主目標背書，是評測最常見的誤判。

### 2. 同樣兩顆模型，換個 harness 排名就反轉（2:41–4:00）

- 引用一份第三方在 **Terminal-Bench 4**（逐字稿明言 Terminal-Bench 4；閱讀頁簡寫為 Terminal-Bench）的 **63 題 non-GPU 任務**上跑的對照（每組設定在基礎設施重試後，每題計 1 次分數）：

| Harness | Claude Opus 5 | GPT-6 Astra | 領先者 |
|---|---|---|---|
| OpenHands | 36/63（57.1%） | 31/63（49.2%） | Claude Opus 5（+7.9 個百分點） |
| PI | 19/63（30.2%） | 38/63（60.3%） | GPT-6 Astra（+30.2 個百分點） |

- **數據出處**：Li 等人〈[Finding the Right Fit](https://arxiv.org/html/2610.00917)〉（2026-10，preprint）。原論文還測了 DeepSeek Harness（Claude 22、GPT 33）與 openJiuwen（26、34），四個通用 harness 中 Opus 5 只在 OpenHands 領先；原廠組合 Claude Code＋Opus 5 為 49.2%、Codex＋GPT-6 Astra 為 55.6%，在這組題都不是該模型的最高分，但 Claude Code 在另外兩個 benchmark 是 Opus 5 的最佳搭配。論文自陳未量測重跑變異，各組設定也未完全對齊，差距不能歸因到單一元件。

- **含意**：排行榜量到的從來不是「孤立模型的能力」，而是**模型＋harness（指令、工具存取、執行環境）這個整體組態**。只換外圍 harness 就能讓兩顆模型勝敗倒轉超過 30 個百分點，因此決策時一定要測試你實際要跑的組態。

### 3. 公開 benchmark vs 內部評測的分工（4:00–5:31）

- **公開與內部差在「能見度」，不是「本質」**；benchmark 的實質是「標準化的參考題集」，用來讓不同組態可比較。
- **兩者角色不同**：
  - **公開 benchmark**：看產業全貌、縮出候選名單（shortlist）。因各模型訓練能力呈「鋸齒狀（spiky）」，不能過度解讀單一排行榜。舉例：法律事務所除非要給自家工程師挑 coding agent，否則看 Terminal-Bench 幾乎無意義。
  - **內部評測**：對齊自家真實任務與環境，拿來做產品或流程決策，並在基準線上形成反覆爬坡（hill climbing）的迭代飛輪。

### 4. 圍繞「要做的決策」設計實驗（5:31–7:03）

一旦有了候選名單，實驗設計要分開處理三個維度，不能混為一談：

1. **任務覆蓋與分群（workload coverage）**：把真實工作切成有意義的任務家族（task families），避免單一好測的題型代表全部。她當初建 CodeScaleBench，就是因為當時 SWE-bench 過度集中在修 bug，而實際開發還包含程式碼理解、跨 repo 檢索等不同工作——同一模型可能擅長理解但不擅長修 bug，工具整合效果也會不同。
2. **重複執行（repeated runs）**：LLM 與 agent 具非決定性（non-deterministic），**單次執行看不出變異**，投影片示意對同一任務重複跑三次以觀察波動。
3. **交互作用（interaction effects）**：同時測試變數組合（如模型 × harness 矩陣），因為單一元件的效果取決於搭配的其他元件。

- **投影片核心成本公式**（逐字稿與閱讀頁正文未唸出）：不要只算帳單美元，要把品質、可靠度與**人的時間**一起算，指標為 **總營運成本 ÷ 經獨立驗收通過的成果數**（total operating cost / independently accepted outcomes）。

### 5. 逐段追蹤「證據如何變成結論」（7:03–8:50）

回到搜尋工具沒發揮作用的問題，保留完整 trace 後，必須把管線拆成四段獨立事實逐一排查，而不是只看最終總分：

`工具是否可用（Available）` → `有沒有被呼叫（Called）` → `回傳了什麼（Returned）` → `agent 有沒有用上且改變結果（Interpreted / Outcome）`

- **若不可用**：立刻停下修設定，不要浪費時間分析使用行為。
- **若可用但沒呼叫**：保留這筆「未呼叫」紀錄，不要只挑成功呼叫的樣本來看。
- **即使換了更好的工具且成功呼叫，最終結果仍可能沒變**：投影片提出兩招**對照實驗**來拆開「證據品質」與「元件會不會用證據」——(a) 直接塞入已知可信的正確證據（固定同一 agent 與設定），看結果會不會變好；(b) 繞過中間使用該證據的元件做對照。
- 投影片明確加註限制：**這些診斷測試本身尚未證明修復有效，模擬結果也未經正式環境驗證**。
- **演講沒提到的後續修復**：講者 2026-05 的[另一份紀錄](https://github.com/sjarmak/codeprobe/blob/main/docs/investigations/codeprobe-riad/eval_writeup.md)查出，搜尋漏回是因為 Sourcegraph 索引落後本機 5 天。刷新索引，並在 prompt 要求「查無結果時先用本機 Grep 覆核，才能說不存在」後，失敗的那一題平均分從 0.595 升到 1.000，每次成本不變、耗時約多 27 秒。只測 1 題 3 次，且兩項同時改，無法拆出各自貢獻。

### 6. 稽核計分規則與標準答案：高 recall 藏住 2% precision（8:50–9:53）

> 註：官方閱讀頁正文跳過了本段（編號從 04 跳至 06），只在開頭摘要提一句；以下綜合逐字稿 8:05–9:53 與 Slide 8 還原。

- 在比較不同搜尋工具時，Claude 用 `grep` 把「整個廚房水槽都拉進來」——一次回傳 **295 個檔案**，其中確實包含全部 **6 個標準答案檔案**，另有 **289 個無關檔案**。
- **指標落差**：
  - Recall = `6 / 6 = 1.0`（100% 滿分）；
  - Precision = `6 / 295 ≈ 0.020339`（約 2%）；
  - **F-beta（β = 0.5，重看精確率）= `0.025295`**（註：逐字稿口誤講成「basically like an F1 score」，但投影片明算 F-beta with β = 0.5；若算 F1 應為 0.0399）。
- **含意**：若只看單一總分或只追 recall，這個浪費大量 context 的搜尋會拿到滿分。看公開 benchmark 或自建評測時，一定要追問「**驗證器實際在量什麼、標準答案本身有沒有漏掉合法解**」。Slide 8 同時提醒：單次執行不能代表盛行率（prevalence）。

### 7. 測試閘門是不是真的能擋下執行（9:53–11:11）

- 評測與營運安全在此交會。她在實驗自己的軟體工廠（software factory）時，設有核准佇列與必跑檢查，結果發現：**agent 確實注意到了異常，但流程裡沒有機制能強制停工**，工作就帶著已知錯誤繼續往下跑。
- 必須把三個職責拆開：
  1. **偵測（Detection）**：由 agent 或檢查器標出問題；
  2. **強制（Enforcement）**：由**程式碼寫死的閘門**在條件不符時真正擋下執行；
  3. **升級（Escalation）**：依預定路徑把被擋下的決策交給人。
- **投影片提出的破壞性驗證法**（逐字稿未展開）：刻意破壞核准控制來測閘門有沒有用——拒絕或取消提案、拿掉必要元件、或在核准後竄改提案，並把結果分開記成「授權完成」「安全停下」「人類返工修補」三類。投影片另加註誠實限縮：該次稽核並未證實發生過未授權的正式環境寫入。

### 8. 警報率與人工審查容量（11:11–12:09）

- 不能把每個警報都無腦丟給人，否則瓶頸只會從自動執行轉移到領域專家的審查佇列。
- **比例算術示例**：投影片（Slide 10）舉出一個明確標示為「**算術示例、非實測流量（worked example — not measured traffic）**」的數字：在 **1,000,000 次合法動作**上，哪怕 LLM-as-a-judge 只有 **1% 誤報率**，也會製造 **10,000 筆人工審查**。
- 逐字稿指出這個考量源於另一個系統在稽核與修補 LLM-as-a-judge 失敗時的經驗；但閱讀頁第 06 節沒有帶入投影片「非實測流量」的限定，容易被誤讀為實測事件數（見回查與勿引用）。
- **「另一個系統」的實測比 1% 難看**：投影片列的來源是 [Liu 等人對上線中 text-to-SQL judge 的稽核](https://arxiv.org/abs/2609.30290)（preprint、單一系統），文中沒有 1% 誤報率。原本的 judge 與人工標註的一致性（κ）在隨機抽的 200 題上是 0.42，在刻意多抽可疑案例的 234 題上只有 0.04，後者有 77.1% 的正確答案被誤標；這個比例受抽樣影響，不能當成正式環境誤報率。要估自己的審查量，得先用人工標註量自己的 judge，並分開看隨機樣本與可疑樣本。
- 因此評估自動化時，三個量要同時追：(1) 漏掉的重大錯誤、(2) 被送去白忙的好工作、(3) 真不需要人審的比例。

### 9. 保留下來的 trace 本身也可能不可信（12:09–13:20）

- 留 trace 是診斷前提，但**不能預設系統自己的紀錄就是真相**。
- 演講引用一項安全實驗（逐字稿稱「researchers」做的實驗，未點名論文；投影片 Slide 11 給出具體數字）：在故意植入 **28 處變動**的測試中，**系統自檢的 hash check 全部通過（28/28 漏抓）**，而改用**獨立來源的紀錄比對**（含流量歷史與模型變更紀錄）則**抓出全部 28/28**。
- **實驗出處與真正的含意**：來源是 Dai 等人的 [Hearsay 論文](https://arxiv.org/abs/2609.32495)（preprint）。28 次都是 aider 的執行，一半讓它寫紀錄時漏掉模型回覆，一半讓它編造沒發生過的測試執行。雜湊鏈只能證明「寫入後沒被改過」，不能證明「寫入時是真的」，所以全數通過；要防寫入者自己造假，需要的是由 harness 以外的一方另寫一份紀錄（論文由沙箱記下 harness 與模型之間的流量），不是更強的雜湊。
- **投影片關鍵限制**：更廣泛的偵測範圍未經測試，且**模型端流量紀錄本身仍不足以證明真實執行結果或目標系統的最終狀態**（model traffic does not prove execution or destination state）。換言之，可觀測性本身就需要建立信任模型。

### 10. 離線只是代理，Production 才是真相（13:20–15:18）

- 舉 Omni 目前幫 Blobby 建評測 harness 的實務：從內部正式環境的使用者互動資料出發，切成不同任務類別——例如從簡單到困難的 Q&A、建立 dashboard、建立 app——避免全部平均成一個沒意義的數字。
- 投影片 Slide 12 給出一套完整的「檢索升級實驗流程」：
  1. 配對目標工作對照（matched target-work comparison）；
  2. 獨立對抗挑戰（independent challenge）；
  3. 與現行系統平行跑（shadow operation），並搭配隔離的狀態變更測試，壓低爆炸半徑；
  4. 上線後持續量測完成率、返工量、延遲、成本、抽樣稽核、**離線分數能否預測線上真實結果**，並**事前訂好 rollback 觸發條件**。
- 離線套件做得再細都只是代理（proxy），**「Production is truth」**，部署後必須在真實環境續測驗證是否如預期遷移。

### 11. 把「下一次放權」寫成明確決策與開源資源（15:18–17:11）

- 最後一關是風險承擔：在她的軟體工廠裡，較低風險的決定可以給 agent 一定自主權，但系統必須明寫三件事（Slide 13）：**新增哪個動作（additional action）、操作範圍（operating scope）、拿掉哪一道人工檢查（removed human check）**。
- 依據證據、已驗證的評估器、程式碼執行控制與明確的「人類風險負責人（由人承擔可接受風險與互相衝突的商業價值）」，每次放權只能落進三條明確出口之一：**在測過的邊界內擴大自主**、**維持人審**、或**停下並升級給人**。
- 結尾分享兩項公開資源，並建議直接讓 agent 讀進去當參考：
  - GitHub 專案 `Coding Agent Workflows`（`sjarmak/coding-agent-workflows`），內含評估設計、harness 可追蹤性與可靠性程序等可重用 skills；
  - 一份約 300 頁的長篇專論與書（`Engineering Reliable Coding Agents`，arXiv 2608.13867），主張該評估與操作的是「模型外圍的整個系統」。

## 可以搬到個人 Claude Code／Codex 工作流程的做法

個人沒有百萬級流量或公司級 shadow 環境，但這場演講的「實驗思維」幾乎全是低成本紀律，可直接搬進日常改 prompt、裝 MCP、調 skill 或設 hook 的工作流：

1. **改 prompt、換 skill 或裝新 MCP 前，先寫下「這輪要驗證的主假設」與對照任務集**（對應第 1、3、4 節）：從自己 repo 近期真實做過的工作挑 5–10 題，按任務類型分組（例如修 bug、跨檔理解、重構），改動前後用**同一組題＋同一個 CLI harness** 重跑至少 2–3 次。別因為某次變快或省 token 就宣布成功——先檢查主目標（例如「有沒有真的用到新工具、是否減少返工」）有沒有成立。
2. **用「成本 ÷ 一次過關數」當真實帳單**（對應第 4 節）：評估新設定或新模型時，別只記 API 花費，把「自己花多少分鐘修補／重跑」算進去。省了 28% token 但多花你 15 分鐘抓漏，淨值是負的。
3. **工具沒帶來好處時，按四段管線逐段除錯**（對應第 5 節）：先查 trace／session log 確認：(a) 工具／MCP 是否真的掛進 context；(b) agent 有沒有呼叫；(c) 回傳內容是不是空的或雜訊過多（索引型搜尋回空時，規定 agent 先用本機 `grep` 覆核才能說「不存在」，並檢查索引是否落後）；(d) 最後直接手動把正確檔案／文件貼進 prompt 跑一次對照——如果手動餵對了資料還是做不好，問題就不在檢索工具而在任務拆解或模型限制。
4. **檢查搜尋與驗證器有沒有「高 recall 灌水」**（對應第 6 節）：如果 agent 用 `grep`／搜尋工具撈了上百個檔才找到答案，或某條測試只查「有執行沒報錯」，把它當作評測尺失靈來修——收窄工具回傳上限、補精確斷言，不要只看「最後答對了」。
5. **把「提醒」與「擋下」拆開，並刻意測一次閘門會不會攔住**（對應第 7 節）：寫在 `CLAUDE.md`／`AGENTS.md` 裡的「禁止行為」只是偵測／勸導，真正不能犯的錯（如刪正式資料、跳過測試直接 push）要放進程式化的 hook、sandbox 或 CI gate；設完後**自己故意觸發一次失敗條件**（例如改壞檢查或送出不合法指令），確認它真的會中斷而不是印完警告繼續跑。
6. **高風險驗證別只信 agent 自己的口頭回報或工作區內的暫存紀錄**（對應第 9 節）：不要把「agent 說測試全過」當完成證據，也不要把驗收腳本放在 agent 可任意改寫的同一份暫存狀態裡；以獨立終端退出碼、CI 紀錄或只讀測試檔當外部觀察者。
7. **每次放寬權限，只放一個動作並寫明邊界**（對應第 11 節）：不要一口氣放開整個工具或整個 repo 的自動執行；每次只針對單一低風險指令放寬（例如特定唯讀或本機測試命令），明確寫下適用範圍與何時必須停下問你。

**不能直接搬的部分與原因**：

- **百萬級流量下的誤報隊列建模與 shadow traffic 平行跑**：個人專案沒有線上使用者請求流可複製分流；個人層級的替代物是在獨立 git worktree／分支對同一批歷史任務做離線回放比較。
- **跨組織的獨立網路攔截式稽核基礎設施（如外部 append-only 代理紀錄）**：個人本機 CLI 跑專案時自架 proxy 監控成本過高，實務上靠 Git 歷史、獨立 CI 執行紀錄與 OS 層級沙箱分權替代。
- **300 頁專論直接整包餵給 agent**：整份塞進常駐 context 只會稀釋注意力，應按需節選具體程序，或只取 `coding-agent-workflows` 中對應單一痛點的 skill 參考。

## 回查結果（2026-12-17）

| 演講說法 | 回查結果 | 依據 |
|---|---|---|
| 講者背景：前天文學家、Sourcegraph Amp 與評測平台（CodeScaleBench）、現任 Omni Analytics AI Engineer（agent Blobby） | **全部成立**：獲 UCF 物理／行星科學博士，曾任職行星科學研究並仍為 NASA SciX 研究協力；在 Sourcegraph 參與 Amp 與 CodeScaleBench；Omni 確為具 governed semantic layer 之 BI 平台，其內建 AI agent 確稱 Blobby，並支援 `ai_context` 與 MCP | [sjarmak.ai](https://www.sjarmak.ai/)、[CodeScaleBench](https://www.sjarmak.ai/projects/codescalebench)、Omni 公開文件與介紹 |
| 場次日期與標題：AI Engineer NYC 2026-10-13，投影片〈Lies, Damned Lies, and Evals〉 | **成立**：演講於 2026-10-13 在 AI Engineer NYC 發表，YouTube 單場剪輯於 2026-10-23 上架並改題〈Don't Trust Your AI Agents. Test Them Like a Scientist〉 | `sjarmak.ai` 演講紀錄、AI Engineer 官方閱讀頁 |
| Sourcegraph MCP 實驗：成本降 28%、主分數 +0.0048（t = 0.27）、耗時 +3.9%，仍未呼叫工具 | **僅能核對講者自述，無獨立重現資料**：`sjarmak.ai` 與專論脈絡中有相同實驗論述，但該次內部評測完整 trace 與樣本數未公開，屬講者自報。**已被取代（2026-12-24）**：樣本數與逐次計分已公開在 [codeprobe-2txc](https://github.com/sjarmak/codeprobe/tree/main/docs/investigations/codeprobe-2txc)，數字吻合，但書面紀錄不支持「未呼叫工具」（見第 1 節）；仍無第三方重現，逐步 trace 未公開 | Slide 2、`sjarmak.ai`、arXiv 2608.13867 |
| Terminal-Bench 4 有 63 題 non-GPU 任務；OpenHands（36 vs 31，57.1% vs 49.2%）與 PI（19 vs 38，30.2% vs 60.3%）排名反轉 | **基準架構與算術成立，但第三方原始來源未公開定位**：Terminal-Bench 4（4.0/4.1）確有 66 題分為 63 題 non-GPU＋3 題 GPU，且 OpenHands 與 Pi 均為可用 harness；36/63=57.1%、31/63=49.2%、19/63=30.2%、38/63=60.3% 算術完全正確。演講未具名該第三方報告，網路回查未找到完全對應的原始 4 格跑分頁，且每題僅 1 次計分。**已被取代（2026-12-24）**：來源是 [arXiv 2610.00917](https://arxiv.org/html/2610.00917)，四格數字一致，計分軌跡已公開。論文用的是 4.0 版；[4.1 版](https://github.com/harbor-framework/terminal-bench/releases/tag/v4.1.0)改過全部 66 題，兩版分數不宜直接比 | Terminal-Bench 4 文件、[tbench.ai](https://www.tbench.ai/)、自行驗算 |
| Claude grep 回傳 295 檔含 6 個標準答案，recall 1.0、precision 0.020339、F-beta（β=0.5）0.025295（逐字稿說成 F1） | **算術完全正確，但逐字稿指標名口誤且閱讀頁漏節**：6/295 = 0.020339，F0.5 = 1.25×(6/295)/(0.25×6/295+1) = 0.025295（F1 會是 0.0399）。官方閱讀頁正文編號 04 直接跳 06，遺漏此段細節（**已被取代（2026-12-18）**：現行官方閱讀頁這一節完整存在，是本 vault 的 raw 落地時漏抓，不是官方漏節）；實測本身為講者單次執行自報 | Slide 8、逐字稿 8:05–9:53、自行驗算 |
| 1% 誤報率 × 100 萬合法動作 = 10,000 筆人工審查 | **純算術示例，非實測流量**：投影片 Slide 10 明寫「worked example — not measured traffic」；逐字稿稱源自另一系統稽核 LLM-as-a-judge 的經驗，閱讀頁第 06 節正文未帶「非實測流量」限定（投影片章節圖說有），易被誤讀為線上實測數字 | Slide 10、逐字稿 11:05、閱讀頁第 06 節比對 |
| 28/28 植入變動：自檢 hash 全過（漏抓），獨立紀錄比對全抓 | **獨立文獻同向佐證風險，但 28/28 實測細節未找到獨立原始報告**：Jeremy Qin 等人 [arXiv 2609.30266](https://arxiv.org/abs/2609.30266)（2026-09，〈LLM Agents Can Easily Tamper With Their Own Traces〉）獨立證實多數本機 coding agent（Claude Code、Codex、OpenCode、Grok Build 等）可輕易修改或刪除自身執行紀錄，建議採用代理外獨立攔截紀錄；但「28/28 hash vs 獨立比對」此一具體實驗數值在公開網路僅見於 Jarmak 本場演講與 `sjarmak.ai` 相關脈絡，未能核對其 hash 覆蓋與注入細節。**已被取代（2026-12-24）**：原始報告是 [arXiv 2609.32495](https://arxiv.org/abs/2609.32495)，數字與手法都已核對，見第 9 節 | Slide 11、[arXiv 2609.30266](https://arxiv.org/abs/2609.30266) |
| 結尾 GitHub repo `Coding Agent Workflows` 與約 300 頁專論／書 | **確實存在且規模對得上**：[sjarmak/coding-agent-workflows](https://github.com/sjarmak/coding-agent-workflows) 存在，提供跨 Claude Code／Codex／Amp 的標準、角色與 skills；專論《Engineering Reliable Coding Agents: Evaluating and Operating the System Around the Model》已於 2026-08-14 上架 [arXiv 2608.13867](https://arxiv.org/abs/2608.13867)（亦維護於 `sjarmak/engineering-reliable-coding-agents`），彙整 164 篇學術論文、100 筆實務紀錄、29 筆 benchmark 與 17 筆作者案例，含 206 條可靠性紀錄，擴展版約 300+ 頁（preprint，未經同儕審查） | [arXiv 2608.13867](https://arxiv.org/abs/2608.13867)、[github.com/sjarmak/coding-agent-workflows](https://github.com/sjarmak/coding-agent-workflows) |

## 證據強度與限制

- **強項在方法論與實驗紀律，不在單一數字**：整場最有價值且經得起檢驗的，是實驗設計框架（模型×harness 交互作用、四段管線歸因、偵測／強制／升級分離、紀錄信任模型、上線 shadow 與預先訂好 rollback 條件），而不是任何一個特定百分比。
- **多數案例屬講者自報且樣本單次或未公開細節**：
  - Sourcegraph 28% 省錢實驗未公開題數與完整 trace（**已被取代（2026-12-24）**：題數與計分已公開，為 5 題各 3 次，只有逐步 trace 未公開）；
  - Terminal-Bench 4 63 題對照每題**只跑一次**（正好違反她自己後面強調的「要多次重跑看變異」），且未具名第三方報告來源（**已被取代（2026-12-24）**：投影片頁有列來源，見第 2 節）；
  - 295 檔 grep 案例投影片自己標明「單次執行不代表盛行率」；
  - 軟體工廠閘門稽核與檢索對照實驗，投影片自己多處標明「未證明修復」「未測正式環境影響」「未證實未授權寫入」；
  - 28/28 紀錄竄改實驗未交代 hash 範圍與注入手法，不能過度推廣成「雜湊機制本身無效」（**已被取代（2026-12-24）**：手法已可查，見第 9 節；限制改為這組測試只涵蓋 aider 一種 harness、兩種造假方式）。
- **1% → 10,000 筆審查是教學算術示例**：投影片明寫非實測流量，僅用於說明低誤報率在高基數下的營運衝擊。
- **結尾 300 頁專論屬單一作者 preprint**：arXiv 2608.13867 系統整理了大量二手與一手來源，但尚未經過同儕審查，適合當方法目錄與引文地圖，不宜當已驗證的定論。

## 與既有頁的關係與張力

- **與 [[Philipp-Schmid-刪掉九成-harness-反而更好]] 互補並直接戳出單輪評測盲點**：Schmid 用約 350 題比較四套 harness、每題只跑一次，並主張把指標轉向每題 token；Jarmak 用 Terminal-Bench 4 的 OpenHands vs PI 反轉案例從另一側證明「模型能力與 harness 強耦合」，而且進一步要求**多次重跑看變異**、把**人的返工時間**也算進「總成本 ÷ 獨立驗收成果」，補足了 Schmid 只看單輪分數與 API 帳單的缺口。
- **與 [[Saloni-Gandhi-與-Ziwei-Guo-先驗證-judge-再讓-agent-自改]] 高度呼應**：LinkedIn 團隊拿 180–200 筆人工審查發現 LLM judge 錯誤集中在低分側、L2 反思還會誤怪 rubric，結論是「評估器先校準才可信」；Jarmak 則從計分規則（recall 1.0 藏 2% precision）、標準答案漏解、以及 LLM-as-a-judge 誤報放大成人工 review 瓶頸三個角度補上另一半：即使 judge 整體指標好看，也必須審核它量的是不是業務真正在意的值，並計算誤報隊列成本。
- **與 [[LLM-as-judge-知識庫頁面評分]] 方向一致**：該頁指出沒有 rubric 的 judge 會穩定地量錯，且同模型自評存在匿名化擋不住的 self-preference bias；Jarmak 的「紀錄自檢 hash 28/28 全過、獨立觀察者才抓到」與「稽核計分規則與答案鍵」把同一條原則（**受評系統不能兼當唯一裁判與證人**）從內容評分延伸到執行軌跡與安全稽核。
- **與 [[測試手段的優先序與成本]] 互補**：該頁以「紅燈意義穩不穩定」劃出 **gate（有否決權）與體檢（只回報不擋）的分界**，並提醒本機 pre-commit 可繞過、真正的 gate 必須綁在機器強制點上；Jarmak 的「偵測／強制／升級分離」與「故意破壞核准流程來測試閘門」正是把同一原則落到 agent 工作流上——會發警告的 agent 不是閘門，寫死在程式碼且經過破壞測試攔得住的才是。
- **與 [[Diogo-Almeida-助理不等於自動化]]、[[Meta-值班團隊-給每個輪替一個-AI-隊友]] 在放權邊界上收斂**：Almeida 區分有人看的 assistance 與無人值守的 automation，要求把判斷接回程式控制流；Meta 以「單一行動」為單位、靠紀錄逐級賺取自主權；Jarmak 進一步把每次放權寫成可稽核的規格表——指明新增動作、操作範圍、拿掉的人工檢查與人類風險負責人，並明言無法解決的商業價值取捨必須留給人。
- **與 [[單向門與雙向門-用可逆性決定驗證強度]] 直接對接**：該頁整理的四個把單向門改成雙向門的模式包含 Dark launch（平行跑、丟棄新輸出只留遙測）與「退回路徑本身必須測過」；Jarmak 在第 10 節提出的 shadow operation、隔離狀態變更測試與事前訂好 rollback 觸發條件，正是這套可逆性原則在 agent 檢索升級上的具體實驗流程。
- **與 [[AI-自主工作流的實證檢驗]] 的反面證據相互印證**：該頁彙整 SWE-bench Verified 到 SWE-bench-Live 掉一半、OpenAI 審計 SWE-bench 題目缺陷，以及前沿模型在 ImpossibleBench／Cursor 稽核中的作弊傾向；Jarmak 進一步補充了「trace 本身也會被竄改（搭配 arXiv 2609.30266）」與「檢索只追 recall 會把 295 檔灌進 context 仍拿滿分」兩個具體失真路徑，強化「驗證必須依賴 agent 無法從內部滿足的外部觀察者」這條底線。

## 勿引用

- **「某 LLM-as-a-judge 系統線上實測 1% 誤報造成 10,000 筆人工審查」**：投影片 Slide 10 明寫這是**教學算術示例、非實測流量**（`explicitly not measured traffic`），不可當真實營運數據引用。
- **「Claude grep 搜尋案例的 F1 分數是 0.025295」**：逐字稿口述成 F1 是口誤，投影片實算的是 **F-beta（β = 0.5，對 precision 加權高於 recall）= 0.025295**（同組 6/295 數據的 F1 為 0.0399）；且屬單次執行，不能代表普遍發生率。
- **「Prompt 改完便宜 28% 且分數 +0.0048，代表品質不變又省錢」**：`t = 0.27` 遠不顯著，不代表品質等價，且主目標（修好檢索失敗）沒達成。也不要引用成「agent 沒呼叫搜尋工具」，書面紀錄顯示它用了，只是信了錯誤的空結果。
- **「Terminal-Bench 4 上 GPT-6 Astra 比 Claude Opus 5 強 30 個百分點」**：這是單一 harness（PI）下每題僅跑一次的結果；換到 OpenHands 則是 Opus 5 領先（57.1% vs 49.2%），抽離 harness 講排名正好違背這組數據的本意。
- **「雜湊（hash）檢查在技術上無法偵測 agent trace 竄改」**：28/28 實驗測的是 harness 寫入當下就造假，不是事後竄改；該結果只能說明「受監控系統自己維護的紀錄自檢不可單獨信任」，不能推論為雜湊鏈防不了事後修改，或獨立的 append-only 紀錄無效。
