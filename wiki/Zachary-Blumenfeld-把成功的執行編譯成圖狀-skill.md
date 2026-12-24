---
title: Zachary Blumenfeld 把成功的執行編譯成圖狀 skill
description: Neo4j 用貸款審核示範把成功的執行軌跡編譯成圖狀 skill：硬規則交給腳本、未決案才進決策模型，並比對允許路徑與實際路徑
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/g_NgCLTibiM-make-your-ai-agents-predictable-graph-engineering
published: 2026-11-03
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - knowledge-graph
  - skill
---

# Zachary Blumenfeld 把成功的執行編譯成圖狀 skill

同一個貸款審核 agent 跑兩次，兩次都答對，決策鏈卻一長一短。審核者事後看得出其中一次多查了一筆前例，但下一份申請 agent 會走哪條路，書面指示管不住。Neo4j 的 Zachary Blumenfeld 在 [[AI-Engineer-Blumenfeld-Predictable-Agents-With-Graph-Engineering]] 的做法是把成功的執行編譯成一份圖狀的 skill，路由交給程式。

目前的證據只撐得起較窄的結論：在作者事後自測的單一貸款任務上，走 AIP（Blumenfeld 的圖狀 skill 專案，已是改版後的 0.9）讓小模型追上大模型的正確率，因而省錢；演講裡的 SkillsBench 數字不能證明「路由交給程式」有效（理由見下）。

## 三種圖回答三個問題

[0:12 起](https://www.youtube.com/watch?v=g_NgCLTibiM&t=12s)，Blumenfeld 用 graph engineering 統稱：

| 圖 | 回答的問題 | 內容 |
|---|---|---|
| Execution graph | 接下來跑什麼 | LangGraph、ADK 這類框架在 runtime 裡的節點與邊 |
| Context graph | 這一次發生了什麼 | 決策軌跡，連到當次用到的紀錄 |
| Procedural graph | 這件任務允許走哪些路 | 每一步可以是呼叫腳本、問決策模型、轉人或驗證輸出 |

演講集中在後兩種。好處分三項（[3:02](https://www.youtube.com/watch?v=g_NgCLTibiM&t=182s)）：predictability（限制 agent 走的路徑）、governance（事後可稽核）、portability（圖存在資料旁，可以搬到別的 runtime）。Neo4j 把這層叫 knowledge layer，夾在 Databricks、BigQuery、Snowflake 或一堆 Markdown 檔這類來源與 agent runtime 之間。context graph 裡放三種記憶：對話歷史、從對話或資料抽出的實體、決策軌跡。

Neo4j 執行長 Emil Eifrem 在 2024 年談的是把知識圖譜放進 RAG 的檢索路徑，見 [[Emil-Eifrem-GraphRAG-在檢索路徑加上知識圖譜]]；本場把圖的用途從檢索延伸到記憶與 skill。

## 兩條產生 skill 的路

**把寫好的 skill 編譯成圖**（[6:32](https://www.youtube.com/watch?v=g_NgCLTibiM&t=392s)）。Agent Instruction Protocol（AIP）把 `SKILL.md` 連同 scripts、references、assets 轉成由決策點、路由點與可執行步驟組成的圖，部分散文指示改寫成確定性腳本。

投影片的 SkillsBench 結果：27 個任務各跑五次，Claude Sonnet 的通過率從人寫 skill 的 53.3% 升到 67.4%，平均 reward 從 0.599 升到 0.705，AIP 贏 12 題、平 13 題、輸 2 題。數字出自團隊的 [workshop 論文](https://vldb.org/2026/Workshops/VLDB-Workshops-2026/Agents%2BGraphs/AgentGraph26-4.pdf)；Blumenfeld 說這是較早的結果，新模型的實驗還在做，模型名口頭只說「I think it was Sonnet」。

這組數字不能當成「路由交給程式」有效的證據，[論文](https://arxiv.org/html/2606.04781)自己列了限制：受測版本是 agent 把整份 YAML 讀進 context 再自己照著走，沒有任何機制強制；也分不出功勞來自圖的格式，還是編譯時寫好的腳本。結果也只適用於從人寫 skill 編譯：早期試驗中，只憑任務說明直接生成的版本 15 次全沒過，人寫 skill 過了 11 次。

**從記憶圖蒸餾 skill**（[8:01](https://www.youtube.com/watch?v=g_NgCLTibiM&t=481s)）。成功的執行已經含有決策與工具呼叫的實例。Neo4j Agent Memory Service（NAMS）從執行軌跡導出步驟與相依，LLM 只負責依引用來源寫描述。每一步都連回原本的軌跡與紀錄，工具呼叫變了可以回查來源、比版本、決定要不要改 skill。

客戶例子有兩個，Blumenfeld 說明對方不一定用同一套 Labs 專案：

- **資產管理公司**：稽核報告要先解決同一實體在不同來源有不同名稱或代號的問題（投影片：同一資產有三個識別碼）。
- **Uber**：把散在各 microservice 的車輛與地區規則連成 configuration graph。規則分散的後果是司機通過 onboarding，派單端卻認定車輛不符當地產品，核准了卻接不到單（這段後果出自閱讀頁引用的 Uber 案例頁，講者口頭沒講）。

## 貸款 skill 的結構

[11:00 起](https://www.youtube.com/watch?v=g_NgCLTibiM&t=660s)的 demo：上傳烘焙坊的營運計畫 PDF，問該不該核貸。投影片上 agent 建議拒絕 400,000 美元的申請，理由是金額約為年化淨現金流的 6.27 倍，超過銀行的 3.5 倍上限。圖把 PDF 連到過去交易、放款政策與先前決策。

只有軌跡時的兩個問題（[13:30](https://www.youtube.com/watch?v=g_NgCLTibiM&t=810s)）：沒有東西強制 agent 下次走同一條路；「不確定就轉人」靠的是模型自報的信心分數，而這些分數沒有校準。

編譯後的 skill 是一份 YAML 圖，連同執行腳本、資產與放款政策原文打包，外面包一個小 CLI，agent 只要下一句 run the skill：

1. **腳本檢查硬規則**。投影片列六項：身分、詐欺、償債覆蓋、曝險、逾期、往來年資。結果有三種：自動核准、自動拒絕、未決。
2. **未決案才進決策模型**，回答風險等級、有無重大曝險、核准或拒絕。逐字稿中 Blumenfeld 說的是「a decision model like Jev」。
3. **路由器決定是否轉人**。投影片說明：低於信心門檻的問題由人回答。另有一條保護規則：往來五年以上的客戶被拒，送出前先給人看。
4. 不轉人的案子由 agent 寫報告，再跑 check-and-lint 迴圈。

這是演講當時的格式，照著寫在現行 AIP 上跑不起來：[0.9.0](https://github.com/zach-blumenfeld/aip/releases/tag/v0.9.0) 把 YAML 換成自己的小語言，舊 skill 載不進來，也沒有升級工具；台上這類 [loan-demo](https://github.com/zach-blumenfeld/graph-memory-system-one-demo) 要另裝舊版 0.5a0。

每次執行與各步驟都存回圖裡。檢視器能看一筆申請是被政策直接決定還是用到模型；跨多次執行還能問哪些分支從來沒被走過（[18:12](https://www.youtube.com/watch?v=g_NgCLTibiM&t=1092s)）。只看一疊核貸結果看不出這件事。

## 時間與成本

現場重跑卡在網路，數字來自先前幾次執行（[19:12](https://www.youtube.com/watch?v=g_NgCLTibiM&t=1152s)）：較大的模型（逐字稿記為 Fable）直接在資料圖上作答，幾乎每次都對，耗時 2.7 分鐘；加上 AIP 程序後同一模型時間接近減半；路由交給腳本後剩下的工作換成 Haiku，模型時間與成本再降。

有次數與正確率的數字，要看他之後公開的[另一份貸款 benchmark](https://github.com/zach-blumenfeld/aip#research-and-evidence-so-far)（AIP 0.9、30 份虛構申請、低 effort 各跑五次；走 AIP 的那列另用決策模型 Jev；作者自測、題目自產）：

| 設定 | 結果正確 | 每次成本 | 秒數 |
|---|---|---|---|
| Haiku 5.5，只給 SOP 與政策 | 141/150 | $0.0011 | 8.1 |
| Haiku 5.5，走 AIP | 150/150 | $0.0024 | 13.7 |
| Sonnet 5.5，只給 SOP 與政策 | 150/150 | $0.0112 | 6.3 |

省錢來自能換小模型：和 Sonnet 比，成本約少八成；和同樣低 effort 的 Haiku 比，AIP 反而更貴更慢，換到的是正確率與逐步紀錄。

## 強度與限制

- **利益關係**：講者是 Neo4j 員工，AIP、NAMS、AuraDB 都是自家產品或 Labs 專案，NAMS 的 skill 蒸餾在閱讀頁標為 preview。
- **數據**：SkillsBench 數字是自家 workshop 論文、單一模型、每題五次。貸款 demo 的時間來自「幾次」執行，沒有次數、變異或正確率數字，Blumenfeld 自己說這是 demo、不是正式研究。
- **沒交代的事**：蒸餾的原料是「成功但路徑不一致」的執行，誰判定成功、編譯出的規則是否忠於政策原文，都沒說怎麼驗證；決策模型轉人用的信心門檻怎麼定、分數有沒有校準過，也沒有說明。

**勿引用**：

- 開場口述「cut its cost by like a hundred percent」：成本不可能降 100%，閱讀頁未採用。
- 結尾口述「about half a minute or two minutes wall clock on average down from like seven and a half」：與 2.7 分鐘的口徑對不上，講者沒說明量的是什麼，閱讀頁未採用。

Blumenfeld 點名的 Jev 這類決策模型，核心宣稱的可信度落差與接入限制整理在 [[Jev-與-System-One-模型]]，採用「未決案交給決策模型」前要先看。[[Chetas-Joshi-Robinhood-資料-PR-混合審查]] 把審查拆成腳本查事實、agent 判風險、人管保護性決策，和這份貸款 skill 的分工相同，並且有生產環境的自報數字可對照。跨場對照見 [[AI-Engineer-演講精華-領域規則與文件脈絡]]。
