---
title: Addy Osmani 與 Manish Kapur 日合三萬筆變更的驗證管線
description: Anthropic 與 Sonar 談軟體工廠驗證：agent 初審與瀏覽器證據、三層檢查與沙箱治理，並回查 Scion 口徑與調查落差
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/AnsXWH2_EBU-anthropic-merges-30-000-code-changes-day
published: 2026-10-28
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
  - testing
  - automation
---

# Addy Osmani 與 Manish Kapur 日合三萬筆變更的驗證管線

來源：AI Engineer New York 2026 演講〈How Anthropic Merges 30,000 Code Changes a Day〉的官方閱讀頁與完整機器逐字稿，落地於 [[AI-Engineer-Osmani-Kapur-Anthropic-Merges-30000-Changes-Day]]。YouTube ID `AnsXWH2_EBU`，片長約 19 分鐘（實長 18:52，2026-10-28 上架）。數字與背景另以 Anthropic 工程文、CircleCI 2026 報告、Faros AI 2026 報告、Sonar 2027 調查與公開產品公告回查（2026-12-17）。

**一句話**：AI 讓產碼快過人工逐行 review，所以要把驗證塞進每個迴路——讓 agent 先用瀏覽器與測試產出可檢驗的行為證據，疊上確定性靜態分析、語意審查與供應鏈檢查三層，並維持「標記 agent 為作者、保留人類為責任人」與權限沙箱；但標題的「日合 30,000 筆變更」其實是 Anthropic 內部 monorepo（跑在自研版本控制 Scion 上）的單日峰值，演講現場並未拆解這套基礎設施，且整場帶有明確的 Sonar 贊助與雙邊產品推廣立場。

## 講者與立場

- **Addy Osmani**：Anthropic Member of Technical Staff，負責 **Claude Code** 開發者體驗（DX）。此前在 Google 任職逾 14 年（先帶 Chrome DevTools、Lighthouse 與 Gemini 的開發者體驗，離開前是 Google Cloud AI 的 Director），2026-09-08 宣布加入 Anthropic；著有〈Software Factories, Light and Dark〉與〈Own the Outer Loop〉等文章。場中順帶推廣 Claude Code 與 2026-10-15 剛 GA 的 Anthropic **Code Review** 產品。 他在同年 World's Fair 的單人演講是原則版，投影片寫 "Explain it or don't ship it."，見 [[Addy-Osmani-講不清楚就不出貨]]。
- **Manish Kapur**：Sonar 產品行銷／解決方案與 DevRel 負責人。Sonar 於 2026 年 5 月收購 AI 原生 PR 審查與 CI 自動修復平台 **Gitar**，正將品牌定位從傳統靜態分析（SonarQube）轉向「agent 時代的驗證層」。
- **明確的贊助與商業對談框架**：逐字稿露出多處贊助線索——Kapur 提及自家廣告「code confidence is scarce」（5:23）、引用同日稍早 Sonar CEO Tariq Shaukat 的主題演講（10:59）、預告自家《2027 State of Code》調查、推廣 Sonar 術語「guide rails」與零信任三層驗證，結尾邀觀眾造訪會場「紅色 Sonar 展位」（18:37）。**官方閱讀頁濾除了這些贊助與展位線索**，使文章讀來比原場更像中立分享。
- **可拆出獨立採用的工程實務 vs 推廣敘事**：瀏覽器實跑附影片／截圖證據、確定性＋語意＋供應鏈分層、作者與責任人分離、權限與沙箱控管屬於可獨立檢驗的工程實務；但「日合 30,000 筆」的標題光環、Sonar 調查的問卷切片與「guide rails」產品包裝應與之脫鉤。

## 演講脈絡（依順序）

時間碼對應 `AnsXWH2_EBU` 逐字稿；官方閱讀頁為 AI Engineer 主辦方改寫版，兩者出入就地標明。

### 1. 產碼快過逐行 review：開場舉手與 CircleCI 數據（0:12–2:28）

- Kapur 請全場舉手：過去一週有 coding agent 開過 PR 的幾乎全場舉手；合併前逐行讀完每一行的只剩少數。整場對談由此切入「產出與驗證的落差」。
- Kapur 引 CircleCI 分析 2,800 萬筆 CI workflow：吞吐量年增 59%，但近三成合併進生產的嘗試失敗。
- **逐字稿與閱讀頁出入**：Kapur 口述稱 CircleCI 分析的是「今年（this year）」且「3 in 10 attempts to merge into production are failing」；閱讀頁補上實際資料期為 **2025 年 9 月**，並將失敗對象改寫為「nearly three in ten **main-branch workflows** failed」。一手回查詳見下表（最重要的是演講略過了中位數團隊 main branch 吞吐反而下降 7%）。

### 2. 軟體工廠光譜：Lights-on vs Dark（2:28–3:50）

- Kapur 引 Osmani 文章名句「A software factory is harnessing loops at scale」，請他展開。
- Osmani 畫出一條光譜：
  - **Lights-on factory（亮燈工廠）**：agent 反覆幫忙規劃、實作、檢查與出貨，人類仍留在流程內運用判斷與品味（judgment and taste）。
  - **Dark factory（關燈工廠）**：像全自動汽車機器人工廠，agent 持續界定範圍、實作與檢查，人類退到定義意圖，只在最極端的例外被拉進來。
- 多數團隊目前落在光譜中段，核心問題是如何安全地把自動化往右推。

### 3. 驗證缺口與「給 agent 驗證手段」（3:50–5:23）

- Kapur 宣稱「AI 寫碼基本上已解決」，引 Sonar 調查：85% 組織已用 coding agent，76% 開發者表示 AI 產碼速度已快到無法驗證，因此花越來越多時間 review。
- **逐字稿與閱讀頁出入**：投影片節摘要另列「53% 花在 review 的時間多於寫碼」，Kapur 口述未唸出此數；且逐字稿說「85% 組織用 coding agents」，閱讀頁改為「85% 受訪者用公司核准（company-approved）的 coding agents」。
- Osmani 的回應：工程主管最在意的是「有信心地加快出貨」。agent 現在能更便宜地幫忙產生測試、benchmark、spec 等檢查手段（人類仍需精修）；只要給 agent 驗證工作正確且完整的途徑，他口頭估計可把結果品質拉高 **2 到 3 倍**（經驗估計，無量測依據）。Kapur 趁勢插入自家廣告詞「code confidence is scarce」（閱讀頁略去）。

### 4. 「日合 30,000 筆變更」與 Anthropic 的初審證據流（5:23–8:21）

- Kapur 稱「昨晚讀到 Anthropic 的文章，這對你可能是突襲問題」，拋出數字：Anthropic 從幾個月前每天約 2,500 筆變更，暴增到每天合併約 **30,000 筆**，問 Claude Code 團隊怎麼做 code review。
- **關鍵落差**：Osmani 並未說明支撐日合三萬筆的底層版本控制與合併架構（Anthropic 原文的主角是自研 VCS **Scion** 與 **Antique**，見回查），而是簡短確認 5 月約 2,500 筆後，立刻轉向 **claude.ai 改版案例**（工程師、產品設計師等跨職能短時間合併約 3,000 個 PR，效能「約 3 倍」，未提指標與時間）與開發者級 Claude Code 流程：
  1. **Claude 先做第一輪審查**：重點不是光讀 diff，而是讓 Claude 用工具像真實使用者一樣操作——開瀏覽器實測、跑 E2E、跑 lint 與其他檢查。
  2. **編輯觸發 hooks 快速修正**：發現 bug 或功能缺口時，每次編輯觸發 hooks 檢視 diff，形成快速修正 PR 的迴路；同時內部也使用自家 Code Review 產品盡量自動化審查。
  3. **把品味編進共享指示檔**：把團隊最佳實務與品味寫進 `CLAUDE.md`、`AGENTS.md`，讓審查 agent 有依據可查。
  4. **人類審「驗證證據」**：UI 改動要求瀏覽器實測，甚至錄成點擊操作影片，在意行動與桌機體驗就產出對應截圖或影片，讓 reviewer 檢查證據是否涵蓋預期體驗。

### 5. 「驗證」的具體測試類型與工廠滲透率（8:21–11:30）

- Kapur 預告 Sonar《2027 State of Code》調查（1,000+ 人，閱讀頁精確為 1,026 人）：84% 認為 AI 讓功能與修復更快上線；投影片並列 Faros AI 數據——PR 變大 51%、多 31% 未審程式碼上線（Kapur 僅口述 31%，未唸 51%）。
- Osmani 認為下一波增益來自模型品質與驗證實務雙管齊下，並點名 **Opus 5.5** 顯示模型品質已相當好（**閱讀頁刪去 Opus 5.5**）。他說只叫團隊「去驗證」太抽象，必須具體落到測試類型——Anthropic 倚重 **E2E 測試、property test、視覺驗證測試**，目標是建立足以自動合併的信心。
- Sonar 調查稱目前僅 5% 組織在跑自主軟體工廠，一年內預期升至 34%（金融保險業高達 39%）。現場觀眾提問「怎麼定義軟體工廠」，Osmani 回到「規模化迴路＋人類介入程度」，Kapur 則比喻為從意圖與規格出發、全 SDLC 24/7 自動化的生產線。

### 6. Sonar 的三層驗證與 agent 治理（11:30–14:40）

- Kapur 引用同日 Sonar CEO 主題演講，主張在**每一個迴路**（agent 開發迴路、CI 驗證迴路、持續維護迴路）都導入零信任多層驗證：
  1. **確定性層（Deterministic）**：抓 bug 與安全漏洞（SQL injection、buffer overflow 等）。
  2. **Agentic 審查層**：抓確定性規則不擅長的邏輯與意圖錯誤。
  3. **軟體供應鏈安全層**：抓已知 CVE、惡意程式與惡意套件。
- 投影片轉入治理數據：28% 企業已核准 agent 但幾乎沒有共享控制（Kapur 逐字稿口誤講成「approved agents and shared controls, and very few shared controls」）。
- Osmani 分享他與多間企業對談的共通焦慮：放手讓團隊試用幾個月後，公司內冒出數百上千個 agent，卻不知道它們碰了什麼系統、讀了什麼資料、有沒有部署上線。他歸納出兩大需求：**agent 身份識別（identity）與遙測（telemetry）**，以及三個核心問題——**控制（control）、權限（permissions）、沙箱（sandbox）**（避免 agent 跳出沙箱越權）。
- Kapur 順勢推出 Sonar 術語 **guide rails**（而非 guardrails）：引導 agent 沿允許路徑前進、不越出沙箱邊界。

### 7. 快問快答：2027 預測、PR 標記、責任歸屬與技能（14:40–17:41）

- **2027 年底多數團隊是亮燈還是關燈工廠？** Osmani 答「**light factories with some dark corners**」（亮燈為主、局部關燈），但緊接著補了一句「**I would guess, Anthropic would do it this year or next year**」（**閱讀頁刪去這句預測**）。
- **PR 該標記 agent 寫的程式碼嗎？** 兩人皆贊成。Osmani 說團隊已從「寫碼的個人榮譽感」轉向重視使用者結果，標明 Claude 為作者反而有助辨識該套用哪些額外約束與檢查；Kapur 建議至少未來 6–9 個月保留標記，也符合金融業稽核需求。
- **作者與責任人分離**：Osmani 強調「問責（accountability）最重要」——Anthropic 仍標記每筆變更的 **owner**，「就算是我啟動 Claude 跑完的，出事還是我得去修」。
- **今年最該練的技能**：主管要找出「現有測試」與「放心讓 agent 自己簽核合併」之間的落差；資淺工程師則要練熟 E2E、property test 等不同測試手段。
- **agent 開的 PR 何時安全可合？** Osmani 答：「你有充分信心不會出事，或已盡可能緩解風險」——這是對風險的判斷，不是固定測試數門檻。

### 8. 收尾與展位宣傳（17:41–18:52）

- Kapur 總結三點：「Fast to write is not fast to ship」；看真正合進並穩定留在生產的成果，防 agent 逃出沙箱；「Autonomy is earned」，在工廠每個迴路放入獨立自動驗證。最後邀觀眾至會場紅色 Sonar 展位交流（閱讀頁略去）。

## 可以搬到個人 Claude Code／Codex 工作流程的做法

以下不依賴 Sonar 商業產品或 Anthropic 內部工具，可直接套用於單人本機 repo，依落地順序排列：

1. **先把確定性與供應鏈兩層鎖進本機與 CI**：不花 token 的檢查永遠最先做——型別檢查、linter、SAST（如 Semgrep）與依賴漏洞掃描（`npm audit`／OSV／Dependabot）先當硬閘門，再讓**獨立 context** 的 agent 做語意與意圖初審。
2. **UI 改動要求附「使用者視角」證據**：讓 agent 用 Playwright 或瀏覽器除錯工具實跑關鍵流程，並在 PR 附上操作錄影或桌機／行動截圖；純後端改動則附針對**最終 commit** 執行的測試指令與退出碼。把人工 review 從逐行掃 diff 縮成核對行為證據（視覺檢查的盲點見 [[視覺回歸測試的落地與陷阱]]）。
3. **區分「品味檔」與「硬護欄」**：把設計取捨、審查重點寫進 `CLAUDE.md`／`AGENTS.md` 供初審 agent 參照；但一定要執行的格式與測試改用 hook（例如 Claude Code 的 `PostToolUse`／`TaskCompleted`／`Stop` 失敗時 `exit 2` 打回，Codex 併入 `Stop` hook），不要把散文當保證（詳細設定與缺口見 [[Claude-Code-放手運行的安全與驗證]]）。審查規則與閘門設定要放在 PR 改不到的受保護分支，新閘門先只記錄會擋下什麼、看過誤擋再真的擋（Osmani 演講後的[驗證文章](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)，單一團隊經驗，沒有成效數據）。
4. **把測試往 E2E 與 property-based 補齊**：除了單元測試，在純函式、parser、金額計算、序列化與狀態機補上 property-based test（Hypothesis／fast-check），並在關鍵使用者流程補 E2E。Osmani 在[同一篇文章](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)排了優先順序：只能選一種就先做 E2E；遷移或重寫則用 differential test，把同樣的輸入餵給新舊系統比對結果。切記測試標的先由人或規格定下，避免 agent 依現有實作反推同義反覆測試（見 [[用測試約束-AI-產碼]]）。
5. **保留 agent 作者標記，但自己當責任人**：保留 commit 的 `Co-Authored-By` 或 PR 的 `agent-authored` 標籤，方便對 agent 產出觸發較嚴格的 CI 檢查或事後追蹤事故來源；但合併前發起人必須對行為與回滾負責。
6. **擴大自主前先設權限與沙箱**：先列「出錯收不回來」的清單寫進 deny／rules，本機啟用 OS 沙箱並關閉沙箱外重試（`allowUnsandboxedCommands: false`），再決定哪些低風險路徑能自動合併（見 [[Claude-Code-放手運行的安全與驗證]]）。團隊要在 GitHub 上依風險分流，可看 [Claude Approvals](https://code.claude.com/docs/en/approvals.md)（2026-12-24 仍是 public beta，限 Team／Enterprise）：用 repo 內的政策檔規定各路徑要幾個人核准、Claude 能否核准。要注意 Claude 的核准可能就滿足「需一人核准」的分支規則，[搭配 auto-merge 時 PR 可能在沒有人動作下合併](https://code.claude.com/docs/en/claude-ship.md)；只觀察不擋的 observe 模式也會計費（官方文件，未實測）。

**不能直接搬的部分與原因**：

- **日合 30,000 筆變更與取消全域 merge queue**：Anthropic 靠 7 人團隊五個月建出伺服器中心的自研 VCS **Scion** 與審查工具 **Antique**，配合大量 post-merge／pre-deploy 測試與「superfan」常駐監控，並自承內部 token 預算遠超一般公司、Scion 不適合替代 Git。個人與中小團隊照抄「允許衝突、事後自動修」只會把主幹打壞。
- **全關燈工廠（Dark Factory）**：在缺少高密度規格測試與自動回滾機制前，拿掉人工核准只會重演 Faros AI 測到的事故率暴增。**已被取代（2026-12-24）**：Faros 的[續篇報告](https://www.faros.ai/blog/ai-speed-trap-takeaways)改看高採用之後繼續加深使用的影響，事故對 PR 比只再增 14.5%，但每月事故總數仍增 125.4%（單一廠商遙測，相關非因果）。實際可行的是依風險逐步放寬：Anthropic 的 web／desktop、mobile、CLI repo 在 11 月初約三分之一的變更沒有人審，每千筆變更的 revert 從 6 月 4.9 降到 10 月 1.6；前提是 AI 審查先用自家事故紀錄驗證過，計費、使用者資料、安全與憑證等路徑也仍要人核准（[2026-12-08 文章](https://claude.dev/blog/our-prs-doubled-every-45-days/)；單一公司自述、無對照組，事後補修不計入 revert）。
- **企業級數百上千 agent 的身份與遙測平台**：單人同時跑的 session 數量小，用本機沙箱、git 紀錄與 CI log 即可覆蓋，不需引入重型治理產品。

## 回查結果（2026-12-17）

> **2026-12-18 審核註記**：下列外部事實在 raw 與官方頁都查不到，頁面也沒附可回查的連結，判定方向可參考，具體數字與日期引用前須回查一手來源：Osmani 在 Google 的年資與加入 Anthropic 的時間、Sonar 收購 Gitar 與 CEO 姓名、claude.ai 改版的 3.1 倍等細節、Opus 5.5 與 Code Review 的發布日期。**已被取代（2026-12-24）**：以上各項都已找到官方來源，連結補在下表。

| 演講說法 | 回查結果 | 依據 |
|---|---|---|
| Anthropic 從 5 月約 2,500 增至 9 月每日合併 >30,000 筆變更 | **數字成立，但口徑與演講框架落差大**：原文算的是內部 monorepo（版本控制為自研的 **Scion**）每日合併的變更，圖例把遷移前的 pull request 與遷移後的 Antique change request 疊在同一序列，所以單位接近 PR，不是 Scion 內部的 changeset。**30,401** 是 2026-09-09 的單日值，也是圖表的最後一天，圖上同日的 7 日平均只有約 18,000（目測，官方未標數字）；原文沒有公布這些變更的組成。系統甚至**放棄傳統全域鎖 merge queue**，改重 post-merge／pre-deploy 測試並由 Claude 解衝突，另在 **Antique** 做語意核准分流。原文明言 Anthropic 內部 token 預算非一般企業能比、Scion 不適合作為 Git 替代品 | [Redesigning source control at Anthropic](https://www.anthropic.com/research/redesigning-source-control)（2026-10-13） |
| claude.ai 改版合併約 3,000 個 PR、效能約 3 倍 | **成立且補齊條件**：2026 年 8 月兩週衝刺，四條使用旅程（占 95% 使用活動）共 13 項測量，幾何平均加速 **3.1 倍**（例：p75 網頁首次載入至可輸入 3.1s → 550ms），逾 3,000 個合併 PR 且零面向使用者回滾。但原文載明**每個 PR 仍經人類核准**並搭配 feature flag 漸進發布，非無人自動合併 | [How we made claude.ai 3x faster in two weeks](https://claude.dev/blog/how-we-made-claude-ai-faster/)（2026-09-23，Anthropic 自述） |
| CircleCI 分析 2,800 萬 CI workflow，吞吐 +59%，近三成合併進生產的嘗試失敗 | **數字對得上，但隱藏嚴重偏態與資料期**：資料為 **2025 年 9 月** 28,738,317 個 workflow。+59% 是平均值，**前 5% 團隊 +97%，中位數團隊總吞吐只 +4%、main branch 吞吐反而 −7%**。main branch 成功率跌至 **70.8%**（逾五年新低），CircleCI 原文確實將其口語換算為「nearly 3 out of every 10 attempts to merge into production are failing」 | [CircleCI 2026 State of Software Delivery Takeaways](https://circleci.com/blog/five-takeaways-2026-software-delivery-report/) |
| Faros AI：PR 變大 51%、多 31% 未審程式碼上線 | **數字接近但口徑微偏**：Faros AI 2026《The Acceleration Whiplash》（22,000 開發者、4,000+ 團隊兩年遙測）精確值為「無任何審查（人類或 agent）即合併的 **PR 成長 +31.3%**」（非「31% 程式碼未審」），完整報告寫的是**平均** PR 大小 **+51.3%**（平均會被少數巨大 PR 拉高）；同期事故對 PR 比 +242.7%、bugs/人 +54%、review 中位時間 +441.5%、code churn +861%。以上是 4 月版；2026-09-18 的續篇改看高採用之後繼續加深使用的影響，無審查合併的 PR +76.3%、平均 PR 大小 +71.8%、QA 時間 +300.6%，事故對 PR 比只剩 +14.5%。兩版比較基準不同，不能連成趨勢線 | [Faros AI Ten Takeaways](https://www.faros.ai/blog/ai-acceleration-whiplash-takeaways)、[完整報告](https://pages.faros.ai/hubfs/AI_Engineering_Report_2026_The_Acceleration_Whiplash_Faros.pdf)、[續篇摘要](https://www.faros.ai/blog/ai-speed-trap-takeaways) |
| Sonar 2027 調查（1,026 人：85%、76%、53%、84%、5%→34%／金融 39%、28%） | **主幹數字吻合，85% 口徑有混用且全為廠商問卷**：2026-09 施測、2026-11 發布。76% 產碼快過驗證、53% 審查多於寫碼（18% 是受訪者回想採用 AI 之前的狀況，不是去年的調查值）、84% 加快上線（去年 72%）、5%→34%／金融 39% 皆見於報告與新聞稿；85% 在報告中分別對應「使用公司核准 AI 寫碼工具」與「每日使用」，逐字稿說「85% 組織用 coding agents」較鬆散；28%（少共享控制）是五階段自評中的第三階段，同一題有 52% 自評已有 token、權限與工具控管；5% 是自評「正在建置或使用」軟體工廠，不等於已在全自動運轉的比例 | [Sonar 2027 State of Code Developer Survey](https://www.sonarsource.com/developer-survey-report-2027.pdf) 與新聞稿 |
| Sonar 推動三層驗證、guide rails 與 CEO keynote 關聯 | **成立，確認商業整合背景**：Sonar 於 2026-05 收購 AI PR 審查與 CI 自動修復平台 **Gitar**，CEO Tariq Shaukat 亦在 AI Engineer 發表「In the Land of AI Agents, the Verifiers Are King」主題演講 | [Sonar 收購公告](https://www.sonarsource.com/company/press-releases/sonar-acquires-gitar/)（2026-05-21）與活動公告 |
| Addy Osmani 背景與「loops at scale」文章 | **成立**：在 Google 逾 14 年，離開前是 Google Cloud AI 的 Director，2026-09-08 宣布加入 Anthropic 任 MTS 負責 Claude Code DX；「harnessing loops at scale」與亮／關燈工廠出自其個人部落格文章 | [個人網站](https://addyosmani.com/)、[加入公告](https://www.linkedin.com/posts/addyosmani_ai-programming-softwareengineering-activity-7502976877385527296-ahLZ)、[Software Factories, Light and Dark](https://addyosmani.com/blog/software-factories/) |
| Opus 5.5 與 Anthropic Code Review 產品 | **皆成立**：Claude Opus 5.5 於 2026-09-22 發布；Claude Code Review 於 2026-10-15 對 Team／Enterprise GA，採多 agent 平行分析 PR 與誤報過濾 | [Opus 5.5 公告](https://www.anthropic.com/news/claude-opus-5-5)、[Code Review GA 公告](https://claude.com/changelog/code-review-generally-available) |
| 閱讀頁與逐字稿內容差異 | **確認有實質編修**：閱讀頁濾除 Sonar 廣告、CEO keynote 與展位宣傳，並刪去 Opus 5.5 及 Osmani 猜測「Anthropic 今明年走進 dark factory」的原話 | 比對 [[AI-Engineer-Osmani-Kapur-Anthropic-Merges-30000-Changes-Day]] 閱讀頁與逐字稿 |

## 證據強度與限制

- **雙邊廠商贊助對談，無獨立實證**：Sonar 推銷多層驗證／guide rails／Gitar 生態，Anthropic 推銷 Claude Code 與 Code Review。現場談到的工程流程皆為單家自述，沒有前後對照組，也未公開誤報率或事故率。演講後 Claude Code 團隊[公布了分級做法](https://claude.dev/blog/solving-code-review-at-anthropic/)（2026-10-15）：低風險變更（文件、文案、內部功能、flag 後的新增）在自動審查與安全檢查全綠後不需人工核准，中風險一人（可以是下指令的人自己）、高風險兩人，agent 的核准不能頂替人的名額；這些較寬的路徑只給信任名單內的作者，其他人都要第二個人核准。文中稱 6 到 9 月合併 PR 增為兩倍多、被 revert 的比例降逾四成，但仍是沒有對照組的自述，誤報率也沒公布。
- **標題數字不可外推**：30,000 筆／天是單一前沿 AI 實驗室在自研單倉（Scion）上的單日峰值，靠超高內部 token 消耗與放棄傳統 merge queue 換取，無法作為一般軟體團隊的吞吐參考。
- **調查與遙測切片的廠商立場**：Sonar 2027 為廠商主觀問卷（n=1,026），題目直接支撐其「code confidence」主張；CircleCI 與 Faros AI 雖為大樣本行為遙測（證據強度顯著高於問卷），但各自也有商業敘事（autonomous validation、工程遙測平台），且本場只擷取了最符合「驗證瓶頸」的片段，略去了 CircleCI 的偏態分佈。
- **口頭估計無依據**：Osmani 稱給 agent 驗證手段可讓結果品質「2–3 倍」屬臨場經驗口述，未給定義與數據。
- **轉錄與改寫誤差**：逐字稿為機器辨識（例如 16:04 將 Claude 辨識為 Cloud），閱讀頁則經主辦方潤飾並刪去部分商業與預測原話。

## 與既有頁的關係與張力

- **補齊 [[Claude-Code-放手運行的安全與驗證]] 的「三萬筆變更」脈絡**：該頁已查證 30,000 筆變更出自 Anthropic monorepo 而非 Claude Code session 數；本頁進一步回查 Scion 原文，補出它靠放棄全域鎖 merge queue、改採 post-merge／pre-deploy 測試與語意核准分流，並非單靠開發者端 hook 達成。安全面上，Osmani 點出的控制、權限與沙箱三問，實作細節與已知缺口（沙箱外重試逃生口、Projects cloud thread 不吃 repo hook、hook 失敗預設放行）見該頁。
- **更新 [[AI-產碼加速下的-review-瓶頸]] 的遙測證據與反論提醒**：本場回查到的 Faros AI 2026 年 4 月版兩年遙測（PR 大 +51.3%、無審查合併 PR +31.3%、事故對 PR 比 +242.7%、中位 review 時間 +441.5%；9 月續篇換了比較基準，事故對 PR 比為 +14.5%，不能和 4 月版連成下降趨勢）延續並強化了該頁收錄的 Faros 2025 數據（PR 大 +154%、review 時間 +91%），且 Faros 2026 直接以遙測數據反駁 DORA 2025 問卷「強工程基礎可抵禦負面效應」的結論。但仍應並讀該頁記錄的 Octopus／Thoughtworks 檢驗：導入昂貴 review 工具前，先數已審完卻還在排隊部署的變更數，確認約束點真在 review 而非下游。
- **與 [[Lauren-Tan-把糾正寫進程式庫]] 的層級張力**：Osmani 強調把團隊最佳實務與品味寫進 `CLAUDE.md`／`AGENTS.md` 給審查 agent 參照；Tan 的信任倒金字塔則把散文指示壓到倒數第二，主張能改 API／架構與靜態檢查就絕不靠散文。兩者在「把 review 縮成看瀏覽器與影片證據」及「引入 property-based testing」上一致。
- **與 [[用測試約束-AI-產碼]] 的核心盲區**：Osmani 說「agent 能更便宜地幫我們生測試、benchmark 與 spec」，但該頁以 ImpossibleBench、TDAD 與學術綜述提醒，讓 agent 依實作反推測試常產出同義反覆或弱斷言，測試判準的權威必須來自實作之外（人定規格、獨立 context 或 mutation testing 體檢）；本場對談未處理此循環驗證風險。另一方面，該頁記錄的 Anthropic Hypothesis PBT 論文（arXiv 2510.09907）為 Osmani 提倡的 property test 提供了具體一手佐證；視覺驗證「只偵測變動、不斷言對錯」的邊界則見 [[視覺回歸測試的落地與陷阱]]。
- **與 [[Walden-Yan-軟體工廠與給-agent-長期-job]] 的光譜對照**：兩場同樣圍繞「軟體工廠」與「影片證據交人」，但激進度不同——Yan 主張預設自駕、工程師走向不開 IDE 與 24/7 長期 job；Osmani 較保守，預期 2027 年底多數團隊仍是「亮燈為主、局部關燈」，並在個人文章警示完全停止讀碼會累積 comprehension debt。
- **與 [[Patrick-Debois-多人多-agent-同時合進同一-main]] 的合併路線分歧**：Debois 在 Git 生態內主張靠 speculative merge train 排隊相容性檢查；Anthropic 的 Scion 原文則指出在日合三萬筆規模下，全域鎖 merge queue 本身無法運作，轉而接受併發衝突由 agent 修復並重押 post-merge／pre-deploy 測試。兩者分屬「一般 Git 團隊」與「超大型自研單倉」的不同解空間。
- **與 [[Matt-Pocock-的-PR-瓶頸解法]]、[[Stephen-Chin-與-Cassandra-Chin-PR-描述要附證據包]] 互補**：三者皆採「自動檢查 → AI 初審 → 證據交人」路線；Chin 進一步補上本場未提的防呆——PR 內的「測試通過」不能由模型手寫，應由確定性工具從最終提交的執行紀錄產出。

## 勿引用

- **「Anthropic 靠 Claude Code 每天合併 30,000 個 PR」**：口徑錯置。這是 Anthropic 內部 monorepo 在 2026-09-09 的單日合併數（30,401），同日的 7 日平均只有約 18,000（目測圖表），Claude Code 自己的 repo 也[不在這個 monorepo 裡](https://claude.dev/blog/solving-code-review-at-anthropic/)；而且它放棄全域鎖 merge queue、仰賴遠超一般企業的內部 token 預算，不可當一般團隊的業績基準。
- **「Anthropic 靠這場演講講的流程做到日合 30,000 筆」**：演講現場並未拆解 Scion／Antique／post-merge 測試等支撐三萬筆的架構，該數字只是主持人臨場引自前晚文章；Osmani 談的是開發者級 Claude Code 審查流與 claude.ai 兩週 3,000 PR（且每筆仍經人類核准）的經驗。
- **「CircleCI 證明 AI 讓團隊 CI 吞吐普遍成長 59%」**：掩蓋嚴重偏態。2025-09 資料中，中位數團隊總吞吐只升 **4%**、main branch 吞吐反而**跌 7%**，+59% 是由前 5% 團隊（+97%）拉高的平均值。
- **「31% 的程式碼未經審查直接進生產」**：口徑誤讀。Faros AI 原文是「無任何審查（人類或 agent）即合併的 PR **數量增加 31.3%**」，不是總產碼量的 31%。
- **「85% 組織已用 coding agents」「28% 缺乏共享控制」當成中立行業統計**：源自 Sonar 廠商自辦問卷（n=1,026），其中 85% 在報告中對應「使用公司核准工具／每日使用」，28% 是對自己團隊的自評、同一題另有 52% 自評已有控管，引用時須標明廠商問卷與口徑。
- **「給 agent 驗證手段就能讓結果品質提高 2–3 倍」**：僅為講者臨場口頭估計，無量測方法或實證支撐。
