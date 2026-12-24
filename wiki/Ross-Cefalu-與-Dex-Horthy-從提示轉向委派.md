---
title: Ross Cefalu 與 Dex Horthy 從提示轉向委派
description: Factory 工作坊示範協調者、共享資料夾與沙箱委派多 agent，搭配前置規格、PR 導覽與 lint 規則，附回查結果與個人可搬做法
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/OU0iA4Xo3Xw-stop-prompting-start-delegating
published: 2026-12-04
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
  - context-engineering
---

# Ross Cefalu 與 Dex Horthy 從提示轉向委派

來源：AI Engineer 工作坊〈Stop Prompting, Start Delegating〉的官方閱讀頁與機器逐字稿，落地於 [[AI-Engineer-Cefalu-Horthy-Stop-Prompting-Start-Delegating]]（YouTube ID `OU0iA4Xo3Xw`，片長約 61 分鐘，2026-12-04 上架）。本頁依逐字稿實際順序與現場脈絡整理，並標出官方閱讀頁的改寫與出入處。講者背景、Factory 文件、開源 repo 與外部工具另於 2026-12-17 回查。原檔落地時漏抓的段落另存於 [[AI-Engineer-Cefalu-Horthy-Stop-Prompting-Start-Delegating-Supplement]]，內容是 Horthy 接手示範的一段引言（Cefalu 的現場環境出狀況後，Horthy 改拿一個進行中的真實功能示範，歷史夠長，看得出 agent 做完了什麼、在等什麼、他已經改過哪些規則）與 Resources；Resources 列的延伸閱讀是 Horthy 的另一場演講 [No Vibes Allowed: Solving Hard Problems in Complex Codebases](https://ai.engineer/talks/rmvDxxNubIg-context-engineering-for-complex-codebases)，官方說明為更深入解釋 research、plan、implement，以及怎麼把探索工作壓成新 agent session 能用的文件。

**一句話**：多 agent 委派的核心不是一直對單一對話下 prompt，而是把工作拆成四個基礎構件——**不親自寫碼的 orchestrator、同步脈絡的 shared folder、排程／事件驅動的 automations、以及互不搶 port 與記憶體的隔離沙箱**；再用前置規格對齊架構、用結構化 PR Walkthrough 與影片壓低 review 成本、把重複糾正沉澱成 skill 與確定性 lint 規則。

## 講者與立場

- **Ross Cefalu**：Factory 的 Member of Technical Staff，負責 Factory 桌面與網頁應用開發（apps development）。回查背景：先前是 YC W24 新創 Lumetric 共同創辦人兼 CEO，Lumetric 於 2026-05 被 Factory 收購後加入團隊。
- **Dex Horthy**：Factory 團隊成員，先前是 HumanLayer 共同創辦人兼 CEO，以 context engineering、Research-Plan-Implement（RPI）工作流與演講〈Why Software Factories Fail〉聞名。回查確認：Factory 於 2026-11-04 宣布收購 HumanLayer，Horthy 與共同創辦人 **Kyle Mistele**（現場亦參與補充與問答，閱讀頁僅泛稱「Kyle, a Factory contributor」）一同加入 Factory。HumanLayer 核心在收購公告之前（2026-10-23）就已以 Apache 2.0 [開源](https://www.humanlayer.dev/blog/open-sourcing-humanlayer)；[託管版已於 2026-12-04 關閉](https://www.humanlayer.dev/shutdown)，年底前刪除客戶資料，現在要用只能自架，兩位創辦人也說不再全職開發。
- **產品展示 vs 通用方法論的邊界**：這是一場**廠商產品工作坊**，主軸是展示 Factory 取代早期 Missions 的新產品 **Workstreams**（底層綁定 Factory 自家 coding agent **Droid**，Cefalu 現場明言 Workstreams 無法直接插進其他 harness）。2026-12-24 查到的現況：Workstreams 已在所有 Factory 方案正式可用，沒有獨立費用但比單一 session 耗用更多 token（[用量說明](https://docs.factory.com/workstreams/settings)）；Missions 正在棄用，官方要新的大型專案直接開 workstream（[官方文件](https://docs.factory.com/workstreams/overview)）。現場原訂含免費試用序號與互動實作，因聽眾無人開好環境、且 Cefalu 筆電當機，才轉為兩位講者的現場示範與 Q&A。
  - **綁產品的展示**：Workstreams UI、Droid session 調度、雲端 Droid Computer／BYOM 混合路由、內建 Walkthrough 審核介面、預先烘烤（pre-baked）沙箱映像。
  - **可抽離的通用方法論**：orchestrator 與 worker 分職、共享資料夾作跨 session 決策記憶、限制同時開啟的 PR slot 保護 review bot、以 skill 封裝 SDLC 階段（如開源 `humanlayer/skills` 的 `rpi`）、把重複 review 意見固化成確定性 lint 規則、以獨立沙箱解決 worktree 搶 port 與 OOM 問題。

## 演講脈絡（依順序）

> **閱讀頁與逐字稿的結構差異**：官方閱讀頁把全場重組成流暢的 13 節文章，淡化了兩件現場事實——前半段 Cefalu 簡報結束後筆電故障，由 Horthy 臨場接手展示自己已跑兩週的專案與大段 Q&A；後段 Cefalu 臨時開 20 個 agent 優化桌面效能，到散場都沒產出 PR 或效能數據。另逐字稿的 Transcript API 輸出把所有段落時間戳都記成 `[0:00]`，本頁時間標記取自閱讀頁章節軸。

### 1. 從單次任務到持續工作流：Workstreams 的定位與六類情境（0:00–9:11）

- Cefalu 先交代演進：Factory 2026-01 推出的 **Missions**（這是他的口述；[公開發布](https://factory.com/news/missions)是 2026-02-26，1 月中起先給內部與早期客戶用）是第一代長跑 agent，主打讓 agent 自主跑數天甚至數週；**Workstreams** 是下一代演化，把焦點從單次任務擴展到「拆工作、決定要不要開子 agent、排先後順序、決定 PR 邊界」這類外圍決策。
- 核心角色是 **orchestrator**，他比喻為工程經理：開發者主要和它對話、給方向與護欄，orchestrator 負責派工給底下的 Droid worker、處理子問題、只把關鍵決策升級給人；想介入細節時也能直接點進個別 worker（他戲稱「founder mode」）。
- 列出五種內建 starter 工作流加自訂模式：
  1. **Ongoing development**：長期保留同一個 bug 修復 Workstream，累積開發者對優先順序與模糊 UI 行為的偏好；瓶頸很快會轉成 PR review 量。
  2. **Discovery and remediation**：每日自動掃描漏洞或梳理新 bug 回報，排序、修補，簡單改動可走自動合併。
  3. **Migrations**：早期 Missions 最受歡迎的場景（跨語言移植、舊服務現代化），最能放手，前提是**前期重度規劃＋自動化驗證迴圈**；Cefalu 自稱見過遷移連續跑數週、極少人工介入。
  4. **Research and optimization**：對應 auto-research 概念，給定可量化目標函數（如 UI 效能）讓 agent 長時間 hill climb；但長跑容易偏題，需要靠共享空間守住約束。
  5. **AI development automation（Specialized review）**：把資深工程師的個人關注點做成專屬審查工作流。Cefalu 自述建了前端效能退化 Workstream，攔截所有碰 UI 檔案的 PR；他稱看過單一 Workstream **一天產出 100 個 PR**，必須靠另一個 Workstream 防守。
  6. **Custom**：基於開放標準自訂 orchestrator 行為，企業可先配好給團隊直接用。

### 2. 四個基礎構件：計算層、協調者、共享資料夾、自動化（9:11–21:52）

- **計算層混搭（Local／BYOM／Cloud）**：本地 orchestrator 可同時委派給自家 Mac mini（BYOM）與雲端臨時沙箱；含機敏資料的工作留在公司可控機器，獨立任務攤到雲端。機器描述（machine descriptions）讓 orchestrator 知道把 iOS 工作送到有 Xcode 的機器。Cefalu 認為擴到 10–40 個 worker 時，可擴展雲端算力才是關鍵。
- **目標別寫死做法**：Cefalu 建議一開始只給方向與護欄、少規定實作細節，避免開發者先入為主的偏見限縮 agent 的解法空間。
- **Orchestrator 原則上不寫碼**：刻意讓它避開耗時實作，保持隨時在線回答開發者提問、必要時打斷或轉向 worker（工具含建立 worker、詢問狀態、收訊、中斷、建自動化）。
- **Shared folder（共享資料夾）**：Missions 暴露的痛點是「把數字變小」很好對齊，但「把產品做好」很主觀——agent 可能擅自刪掉開發者重視的功能，而人不想在每個新 session 重複同一句糾正。共享資料夾讓 orchestrator、worker 與人共用 plans、specs、findings、圖片與 handoffs。Cefalu 會要求 agent 另開一區放給人讀的結構化筆記，其餘空間讓 agent 自行組織；他的 code review Workstream 甚至替**每位同事各建一個資料夾**，記錄其偏好與常犯錯處。針對並發寫入的 race condition，他口述已處理且觀察到 agent 發現文件過時會請另一隻 agent 更新，但未展開技術機制。
- **把 PR 審核直接內建進應用**：第一版 Workstreams 沒有內建 PR 介面，結果留下一堆沒人合併的 draft PR。Factory 因此把 PR 列表、Walkthrough、語意 diff 與驗證證據直接搬進 app。
- **Automations（排程與事件喚醒）**：內建週期任務（如平日早上九點彙整待辦、定時查 Linear 新 bug），且 orchestrator 偵測到重複工作時可主動提議建立自動化。
- **模型分層（Q&A）**：目前支援設定 orchestrator 模型與 worker 模型兩層，worker 另可派不同模型的 sub-agent；「由 orchestrator 按任務動態選模型」仍是下一步構想。建議最強模型放頂層 orchestrator，越底層越輕量。

### 3. Dex Horthy 救場示範：跑了兩週的真實 Workstream 與兩格 PR 限流（24:29–32:54）

- Cefalu 筆電故障後，Horthy 接手展示自己正在用 Workstreams 開發一個 Workstreams 新功能的專案：已跑約兩週，預估總規模約 **20,000 行程式**（近幾天已完成數千行），當時累計 **22 個已合併 PR、5 個 draft PR、2 個 open PR**。
- **兩格 PR 限流規則**：Horthy 之前一次開過 10 或 30 個 open PR（逐字稿兩數並列），被公司 CI 團隊要求別再把 review bot 操爆。他遂給 orchestrator 一條常駐規則：**同時最多維持 2 個 open PR**，顧到檢查全綠並合併後，再把下一個 draft PR 推上來補空位。現場操作時 orchestrator 回報其中一筆已核准且符合自動合併條件，Horthy 指示合併並遞補下一個 draft（示範在完成前切往下題，未現場確認結果）。
- **SDLC 階段活在 skill 裡，而非 UI 裡**：聽眾追問「只看到 PRD，怎麼知道下一步是技術設計還是切分實作？」Horthy 坦承 UI 尚未視覺化整個階段流，他靠的是開源 [`humanlayer/skills`](https://github.com/humanlayer/skills) 裡的 **`rpi` skill**，把 research、PRD、技術設計（含資料表與實作順序）、切分實作（slices）寫成可移植指引。他強調 Workstreams 的哲學是給構件、不硬塞單一 SDLC 教條。
- **「知道可合併」不等於「會去合併」**：Horthy 放隔夜後早上只收到「PR 可合併」通知，卻沒被合併；他當場叫 orchestrator 補建自動化規則。
- **保留 PRD 寫作 agent，其餘完工即封存**：orchestrator 會封存完工的 worker，但刻意保留最初寫 PRD 的那隻 agent。開發中途遇到意外改變設計時，orchestrator 會回頭找 PRD agent 更新共享資料夾裡的規格，讓其他 worker 讀到最新共識。
- **Automations 的兩種路徑**：
  - 排程（cron）：例如每小時檢查 open PR 並修 merge conflict；示範中也看到一隻 agent 建了定時巡檢後，主動通知負責 slice 5 的 worker「你可以停掉自己的輪詢了，之後時間到會收到 ping」。
  - 事件（webhook）：Horthy 提議把 PR review 的 request changes 透過 webhook 直接轉給該 PR 的負責 worker。現場他問 Cefalu 有沒有 webhook，Cefalu 回「有」，Horthy 補了一句「我知道有規劃，不確定上線沒」（閱讀頁保留了這個不確定性）。2026-12-24 查到的現況：這件事已內建為預設開啟的 [auto-fix](https://docs.factory.com/workstreams/pull-requests)，失敗的必要檢查、新 review 與留言、merge conflict 會送回負責該 PR 的 agent；PR 選單另有 auto-merge 開關，先開好，條件一過就自動合併，可解上面「可合併卻沒人合併」的問題。前提是 PR 在 GitHub 或 GitLab，且 agent 跑在 Droid Computer 或開了 Remote Control 的自有電腦（官方文件，未實測）。

### 4. 雲端預烤映像、設計文件協作與「Why Software Factories Fail」的後續（32:54–38:54）

- **雲端沙箱與交接**：Horthy 整套都在雲端跑，orchestrator 住一台伺服器，每個新 worker 從預先烘烤的環境範本（由一段 Bash setup script 安裝工具與 skill，改腳本才重烤一次）起乾淨沙箱。**Git 分支傳遞半成品程式碼，共享資料夾傳遞推理與計畫**。
- **人機對話比例**：Horthy 估計約 **80%** 時間只跟 orchestrator 說話；但在做深度需求訪談（他稱「Matt Pocock style, like grill me thing」）時，會直接進 worker 對話，省去每問一句都要經 orchestrator 轉兩手的延遲。現場也順手對 orchestrator 下護欄：「現在在工作坊螢幕上，安靜點，沒經過我別發任何 Slack。」
- **團隊變大後，前置規格反而更值錢**：聽眾問他先前演講〈Why Software Factories Fail〉（逐字稿誤辨為 Scale）的立場轉到約 50 人團隊後如何演變。Horthy 澄清原標題取不好——他其實喜歡軟體工廠，反對的是**完全關燈（lights-off）、沒人看架構**導致系統失控。在 50 人、人人各自開多條線的小 pod 組織裡，先寫 PRD 與技術設計讓產品和工程同事提早挑毛病，比等架構分歧散進一整疊 PR 才翻盤划算得多。他在 Code Summit 的單人演講把這個立場整理成十二條做法與反 slop 宣言，見 [[Dex-Horthy-軟體工廠的十二條做法與反-slop-宣言]]。
- **靜態 HTML 的無後端留言技巧**：Horthy 在靜態設計網頁裡嵌了一小段留言工具，把同事寫在各段落的意見（示範輸入「This sucks」「This is great」）存進瀏覽器 `localStorage`，一鍵複製成「段落＋評語」清單貼給 agent 修訂規格，不需架後端。

### 5. PR Walkthrough、影片驗證與把糾正沉澱成 Skill／Lint（38:54–46:55）

- **用「講解順序」取代字母序 diff**：Cefalu 筆電恢復後示範 PR 32408（長對話的 prompt 導覽列，改動 25 個檔案）。Walkthrough 先講**使用者看得到的產品變更**，再連到程式碼架構圖與按任務分群的**語意 diff**，同時把一般 GitHub inline comment（如畫面中一則指出系統通知誤帶 Assistant 角色的 P2 意見）嵌在對應程式旁。Horthy 補充：在 HumanLayer 時他審 PR 總要從字母序 diff 一路往下捲到 `packages/db` 先看資料表與 schema，再捲回中間看 API，最後才看 web app——**把既有 diff 重排成人類好吸收的順序，正是 AI 很擅長的事**。
- **UI 改動附雲端實跑影片**：前端 PR 會派 agent 在雲端把 app 跑起來、走過本次產品變更並錄影交給 reviewer，減少逐行讀碼的負擔。
- **雙軌防重複糾正**：
  - **規則／skill 軌（Cefalu）**：他在前端 review Workstream 的共享資料夾裡維護一份 `detection-pattern` 檔案，累積自己審了 30 個 PR 後反覆看到的問題，再用另一個自動化嘗試把這些發現寫回 repo 的 skills。
  - **確定性 lint 軌（Kyle & Cefalu）**：Kyle 主張定期掃描 PR 討論裡人類反覆提的異議，只要工具能可靠辨識，就寫成 formatter 或 linter 規則。兩人大力推薦 TypeScript 用 Rust 寫的 **Oxlint**，並提及 Factory 的開源規則與 Cloudflare Principal Engineer Dillon Mulroy 整理的約百條防 AI 模式規則（見回查：Factory 實際開源的是 ESLint plugin，Oxlint 規則集來自 Mulroy 的 `dmmulroy/anti-slop`）。Kyle 另提及一個閱讀頁未收的細節：**Oxlint 的 Jev plugin**，讓開發者用自然語言寫語意規則（見回查）。
  - **以禁用 `useEffect` 為例**：Cefalu 說 Factory 內部用 lint 規則禁止新增 `useEffect`（該事件曾在 Twitter 爆紅），HumanLayer 也抄去用。以前這類強意見規則會因「人改寫很煩、維護 lint 規則也很煩」而推不動；現在兩邊都能委派給 agent，反而讓團隊敢設高標準的程式碼衛生護欄。

### 6. 問答與未解難題：信任邊界、worktree 撞牆與無法驗證的擴容（46:55–61:25）

- **PR Walkthrough 哪些能信、哪些不能**：聽眾質疑生成的審核產物是否具確定性。Cefalu 坦白區分三層：
  - **Code diff**：真實的程式碼差異，不由 AI 重寫；
  - **Code analysis**：部分結構由確定性靜態分析產生；
  - **Product explanations**：大多是模型的詮釋，語氣自信仍可能說錯（閱讀頁補上：因此需要實跑影片交叉驗證）。
  - Horthy 的底線：linter 必要但不充分；AI review 擅長抓明顯錯誤與冷門 edge case，但**不足以判斷架構六個月後還能不能維護**。Walkthrough 的價值是把人快速帶到最關鍵的檔案與程式區塊。
- **規格與程式碼漂移、agent 擅作主張**：面對「agent 做了計畫外的決定、兩天後才發現錯了，責任歸誰」的尖銳提問，Cefalu 只說依容錯成本調監督鬆緊（規格越短、agent 裁量權越大），且 worker 仍可讀最新 Git commit 與 Notion。Horthy 則提議用**每日對帳（reconciliation）排程**：比對已寫程式與 spec，過時就叫 agent 更新，凡是 agent 自己做的新決定一律浮報給人確認，把一份超大 prompt 拆成多個小迴圈。閱讀頁直言：這能暴露漂移，但「已釀成錯誤決定的責任歸屬」現場並未正面回答。
- **Git worktree 為什麼撐不到高平行**：
  - 本地少量平行用 Git worktree 有效，但 Cefalu 在 30–50 個 agent 時明顯轉向雲端沙箱。
  - 真正的痛點在遠低於這數字前就會爆發：**worktree 只隔離檔案，不隔離 port、服務與記憶體**。Kyle 說在本機同時跑多服務 monorepo 時，agent 會**互相殺掉對方的服務來搶 port**；Horthy 說哪怕不開 server，同時跑三四個 TypeScript 編譯器（`tsgo`）就能把 Mac 記憶體吃爆。
  - 反例是 Kyle 正在跑的 Workstream：連續跑了約一週，把約 **100,000 行 Go 重寫成 TypeScript**，涉及多個 Kubernetes 服務。每個 worker 在獨立沙箱內各自起小型本地 K8s 叢集跑全棧測試，互不干擾（遷移仍在進行中）。
  - 效能基準測試更需要隔離，否則同一台機器上其他 agent 的負載會污染量測結果。
- **非工程部門與組織瓶頸**：Product、Design、Sales（每個客戶帳號一個 Workstream 存脈絡）、Finance（管帳與試算表，逐字稿將同事姓名消去）都開始試用。工程側最明顯的瓶頸是 **PR review**（Cefalu 遇過同事一早丟 37 個 PR 給他審）與**可同時跑測試／效能 harness 的算力**（支援接自家 AWS EC2 當 BYOM）。
- **三個現場沒答完的硬問題**：
  1. **怎麼評測「自動修改後的 skill」有沒有變好或造成回歸？** Cefalu 只答出「效能類有基準線看趨勢」，一般通用 skill 改動如何驗證不退步，工作坊**留白**。
  2. **多人協作（multiplayer）與多 agent 基準數字**：多人共編文件與共談同一個 orchestrator 是產品方向（尚未上線）。**部分已被取代（2026-12-24）**：建立 workstream 時已可選 [Multiplayer](https://docs.factory.com/workstreams/quickstart)，隊友能一起跟進並指揮同一個 orchestrator，Teams 方案可用，Enterprise 要管理者先開啟；多人同時編輯同一份文件則未見官方文件說明（官方文件，未實測）。被問有沒有 benchmark 證明 agent swarms 比較好，Cefalu 只提到先前 Missions V1 升級時寫過一篇部落格、記不得具體數字，現場**零對照數據**。
  3. **開 20 個 agent 真的都在做事嗎？** 聽眾指出開幾十個 sub-agent 時常有一堆在排隊乾等。Cefalu 現場在背景加開 20 個 agent 優化桌面效能，點開其中一隻看到正在查 V8，並推論 orchestrator 把 repo 不同區塊分給各 worker 避免撞車——但沒有檢查其餘 worker 的排隊耗時，且直到工作坊結束**沒有產出任何 PR 或實測加速**。

## 可以搬到個人 Claude Code／Codex 工作流程的做法

以下把 Factory 產品外殼剝掉，留下個人在 Claude Code／Codex 上能直接照搬的機制：

1. **用開源 `rpi` 與 `visual-pr` skill 固化「先研究規劃、再分片實作、最後結構化交付」**：直接安裝 [`humanlayer/skills`](https://github.com/humanlayer/skills)（`npx skills add humanlayer/skills --skill rpi`／`visual-pr`），把研究、PRD、技術設計、切分實作各自放在乾淨 session 裡跑，避免把全部過程塞進單一長對話。
2. **為跨 session 長任務建一個專案內 shared folder（例如 `docs/workstream/<主題>/`）**：固定放 `research.md`、`prd.md`、`tech-design.md`、`decisions.md` 與 `review-patterns.md`——程式碼交接靠 Git 分支，設計理由、偏好與未決問題靠這個資料夾交接。寫完規格後若開發中途有變更，開專門步驟回頭更新 `prd.md`，或在收尾跑一次「程式 vs 規格對帳」。
3. **把同時開啟的 PR 數設成硬上限（例如 2 個）**：即使開多個 worktree 或背景任務，新產出先停在 draft PR；等既有的 open PR 跑過 CI、審完合併，再把下一個 draft 轉成 ready，避免把 CI、AI review bot 與自己的注意力一次灌爆。
4. **把重複 review 意見分流到「確定性 lint → repo skill」兩層**：
   - 能靠靜態分析攔住的（如禁用特定 hook、危險型別斷言、跨層 import），直接加進 Oxlint／ESLint 規則，讓 agent 跑 lint 失敗就自我修正。用 Oxlint 的話先看 [`cloudflare/oxlint-config`](https://github.com/cloudflare/oxlint-config)：[`dmmulroy/anti-slop`](https://github.com/dmmulroy/anti-slop) 的作者自 2026-11-20 起在 README 請人優先用它，anti-slop 只拿來補它沒有的規則。[`Factory-AI/eslint-plugin`](https://github.com/Factory-AI/eslint-plugin) 自述不打算維護、不建議直接安裝，適合參考規則寫法。
   - 需要語意判斷的專案慣例，收進 `review-patterns.md` 再整理成 review skill，不要等下次人工 review 再講第二次。
5. **要求 PR 說明按「講解順序」組織並附驗證證據**：PR 摘要不要逐檔照字母序重述 diff，改按「使用者看到的行為變化 → 資料模型／schema → API → UI 元件」排序，UI 改動附 Playwright 錄影或截圖；且記住模型寫的產品說明只用來帶路，關鍵檔案仍要自己讀真實 diff。
6. **在靜態設計文件上用無後端留言法加速對齊**：讓 agent 把長 PRD／技術設計輸出成單頁 HTML（加上把段內批註存 `localStorage` 並一鍵複製成「原文片段＋批註」的腳本），審完直接整包貼回 agent 修訂，比在終端機逐條口頭指位置精準得多。
7. **把「不寫碼的協調者」與「定期巡檢」縮小成單人版**：用單一 lead session 負責拆工與回答問題、只在需要深度設計訪談時直接進子 session；巡檢與 PR 跟進交給排程工具（如 Claude Code `/loop` 或 GitHub Actions），不要靠單一對話記住每小時回去看 PR。

**不能直接搬的部分與原因**：

- **30–50 個 agent 同時開雲端沙箱、各自起本地 K8s 叢集**：需要 Factory Droid Computer／雲端沙箱平台與對應算力預算；個人本機走 Git worktree 很快會撞到 port 衝突與編譯器 OOM（本機緩解上限的做法見 [[平行-agent-同時跑測試的-CPU-超額分配]]）。
- **Workstreams 內建的 orchestrator 工具鏈、預烤沙箱映像與 PR Walkthrough UI**：講者明言綁定 Droid 與 Factory 平台，無法直接移植到 Claude Code 或 Codex。
- **「一天產 100 個 PR、再用另一個 Workstream 審 PR」的節奏**：前提是團隊已具備高密度自動驗證與專責 review 流程；個人若缺乏確定性檢查就照抄這個吞吐量，只會累積無法消化的審核債。
- **自動改寫 repo skill 的閉環**：講者自己也答不出「怎麼評測自動修改後的 skill 沒有造成其他任務退步」，個人直接讓 agent 自動改寫共用 skill 風險高，應維持人工審核候選改動。

## 回查結果（2026-12-17）

> **2026-12-18 審核註記**：下列外部事實在 raw 與官方頁都查不到，頁面也沒附可回查的連結，判定方向可參考，具體數字與日期引用前須回查一手來源：Cefalu 的 Lumetric 背景與被 Factory 收購、Factory 收購 HumanLayer 的日期、Kyle Mistele 全名、HumanLayer 授權、`oxlint-plugin-jev` 作者。**已被取代（2026-12-24）**：這幾項都已對到一手來源，連結附在下表各列。

| 演講／閱讀頁說法 | 回查結果 | 依據 |
|---|---|---|
| Dex Horthy 原為 HumanLayer CEO，與 Kyle 一同加入 Factory | **成立**：2026-11-04 Factory 宣布收購 HumanLayer，共同創辦人 Dex Horthy（CEO）與 Kyle Mistele 加入 Factory；HumanLayer 核心早在 2026-10-23 就以 Apache 2.0 開源 | [Factory 公告](https://factory.com/news/humanlayer)、[HumanLayer 開源公告](https://www.humanlayer.dev/blog/open-sourcing-humanlayer) |
| Ross Cefalu 負責 Factory apps 開發 | **成立**：原為 YC W24 新創 Lumetric 共同創辦人兼 CEO，2026-05 被 Factory 收購後加入，負責桌面與網頁平台 | [Factory 公告](https://factory.com/news/lumetric)（2026-05-15）、[YC 公司頁](https://www.ycombinator.com/companies/lumetric) |
| Workstreams 是 Missions 的後繼演進，支援 BYOM、shared folder、排程與 webhooks | **機制成立，演講當下細節有落差**：Factory 官方文件與公告確實以 Workstreams 承接 Missions，涵蓋 orchestrator、agent fleet、shared folder、Droid Computer／BYOM 與排程／GitHub／Slack／inbound webhook 觸發。但演講現場 Horthy 對「PR review webhook 轉交特定 worker」是否已上線並不確定，且未示範；2026-12-24 的官方文件已把它列為預設開啟的 auto-fix | [Workstreams 文件](https://docs.factory.com/workstreams/overview)、[PR 文件](https://docs.factory.com/workstreams/pull-requests)、[Missions 文件](https://docs.factory.com/missions/overview) |
| `humanlayer/skills` 含 `rpi` 與 `visual-pr` skill | **成立**：GitHub repo 存在，提供 `rpi`（分階段 Research／PRD／Implement，支援 Claude Code `/rpi` 與 Codex `$rpi`）與 `visual-pr`（精簡結構化 PR 摘要） | [humanlayer/skills](https://github.com/humanlayer/skills) |
| 「Factory 有很好的開源 Oxlint rules repo」 | **與實際 repo 不符（工具名混淆）**：Factory 公開的是 ESLint 外掛 [`Factory-AI/eslint-plugin`](https://github.com/Factory-AI/eslint-plugin)（含 `@factory/no-use-effect-in-hooks` 等規則）與 `Factory-AI/factory-plugins`；演講同段提到、真正以 Oxlint 撰寫防 AI slop 規則集的是 Dillon Mulroy 的 [`dmmulroy/anti-slop`](https://github.com/dmmulroy/anti-slop) | GitHub：`Factory-AI/eslint-plugin`、`dmmulroy/anti-slop` |
| 「整個程式庫零 `useEffect`，lint 規則讓你加不進去」 | **方向成立，細節屬口頭簡化**：Factory 確實推廣並開源禁止直接呼叫 `useEffect` 的規則與 `no-use-effect` skill，引導改用衍生狀態、事件處理器、data-fetching 套件或受限封裝（如 `useMountEffect`）；但是否整庫絕對零個無法從外部查證。要照做得選對設定：全面禁止直接呼叫的是該 plugin 的 frontend 設定（用 ESLint 內建的 `no-restricted-syntax`），單獨開 `@factory/no-use-effect-in-hooks` 只管自訂 hook，一般元件照樣能用 effect | [frontend 設定](https://github.com/Factory-AI/eslint-plugin/blob/HEAD/configs/frontend.js)、[規則說明](https://github.com/Factory-AI/eslint-plugin/blob/HEAD/rules/no-use-effect-in-hooks/README.md)、[`no-use-effect` skill](https://github.com/Factory-AI/factory-plugins/blob/HEAD/plugins/typescript/skills/no-use-effect/SKILL.md) |
| Oxlint 的 Jev plugin 可用自然語言寫規則（逐字稿有、閱讀頁漏收） | **成立**：社群專案 `oxlint-plugin-jev`（作者 Robert Soriano，自述為實驗性質）將 TypeSafe AI 的 Jev 決策模型接進 Oxlint，以英文是非題與 `cutoff` 機率門檻回報 lint 錯誤。名稱相近的 `jev-oxlint` 是另一位作者的工具組，把 agent skill 轉成專案專用的 Oxlint 外掛，套件尚未發佈；Kyle 沒說是哪一個，依他的描述較像前者 | [oxlint-plugin-jev](https://github.com/wobsoriano/oxlint-plugin-jev)、[jev-oxlint](https://github.com/cephalization/jev-oxlint) |
| 演講稱 Missions 升級部落格有「多 agent 拆長任務的基準測試」 | **未見演講所述具體數字**：Factory 確有 Missions 介紹文，以及 Terminal-Bench、Legacy-Bench、FEII 等評測，但演講現場未給任何數字，回查亦未見證明「Workstreams 多 agent 優於單 agent」的獨立對照基準。**前半已被取代（2026-12-24）**：Factory 在 2026-08-27 發表過多角色系統對單一 agent 的自測，24 個 ProgramBench 難題上，三個模型的中位分數都上升（56.7→89.3、45.1→75.4、48.6→66.2），很可能就是講者說的那篇（推測）。這是廠商自測、每格只跑一次、兩邊用量不對等（gdal 一題多用 14 倍額度），文中也沒提 Workstreams，所以獨立基準仍然沒有 | [Factory 對照實驗](https://factory.com/news/what-it-takes-for-coding-agents-to-complete-large-software-tasks)、[Missions 發布文](https://factory.com/news/missions)、[Missions 架構文](https://factory.com/news/missions-architecture) |
| Horthy 先前演講〈Why Software Factories Fail〉（逐字稿誤為 Scale） | **成立**：原標題確為 *Why Software Factories Fail*，核心論點是模型被 RL 訓練成「讓測試通過」而不獎勵長期可維護性，完全關燈運作會累積架構腐化，須前移規格與保留人工架構審查 | [Why Software Factories Fail](https://ai.engineer/talks/Ib5GBkD555M-why-software-factories-fail) |

## 證據強度與限制

| 主張 | 強度 |
|---|---|
| Workstreams 四構件（orchestrator、shared folder、automations、隔離沙箱）與 BYOM 運作方式 | **產品架構事實**（有現場示範與官方文件對應），但綁定 Factory／Droid |
| 單一 Workstream 一天產出 100 個 PR；同事一早丟 37 個 PR；遷移跑數週極少人工介入 | **廠商口述自報**，無公開數據、revert 率或品質基準 |
| Horthy 個人專案：兩週 22 個合併 PR、5 draft、2 open、估計 20,000 LOC；80% 時間只跟 orchestrator 對話 | **單一內部開發者自報**（有現場畫面旁證 PR 狀態，但無缺陷率或維護成本量測） |
| Kyle 的 100,000 行 Go→TypeScript 遷移 Workstream（跑約一週） | **進行中的單一內部案例口述**，尚未完工、未驗收 |
| 開 20 個 agent 優化 Factory desktop app 效能 | **未完成示範**：散場前零 PR、無效能數字，未證實多數 worker 未卡在排隊 |
| 自動把 review 發現寫回 repo skill 構成自我改進閉環 | **構想＋早期實作，無評測證據**：講者當場無法回答如何防止 skill 改動引發回歸 |
| 「shared folder 並發 race condition 已解、agent 很會自己協商更新」 | **廠商口頭經驗**，未公開機制、無失效率數據 |
| 閱讀頁改寫偏置 | 閱讀頁將中斷與未收斂的現場工作坊整理成俐落敘事，且漏掉 Jev plugin 等具體線索；引用細節須對照逐字稿與回查表 |

整體限制：這是一場**高度以自家產品為中心的工作坊**，所有案例皆為 Factory 內部工程師在自家產品上的自報經驗，沒有對照組、沒有公開成本（token 與雲端沙箱費用）與品質回歸指標。最值得帶走的是**架構拆解與工程紀律**（orchestrator／shared context／隔離沙箱／PR 限流／把重複糾正沉澱為 lint），而不是未經量測的「開 20–50 個 agent」規模宣稱。

## 與既有頁的關係與張力

- **與 [[Walden-Yan-軟體工廠與給-agent-長期-job]] 的立場分野**：兩家都是賣軟體工廠平台的廠商，皆主張隔離雲端沙箱、證據式交付（影片）、把重複檢視自動化。但 Yan 推「預設全自駕（self-driving）、不開 IDE、每天 40–50 個 PR」，Horthy 在本場與其前作〈Why Software Factories Fail〉明確踩煞車——反對完全關燈（lights-off），堅持把架構爭議前移到 PRD／技術設計，且直言 AI review 與 linter **不足以守住六個月後的架構可維護性**。
- **與 [[Ryan-Carson-一個-manager-session-帶-20-個-builder]] 高度同構但細節相反**：兩邊都有「不寫碼的協調者＋排程喚醒＋影片驗收」。差別在於 Carson 堅持「永遠不進 builder session」且沒談前置規格與程式庫 lint；Horthy 則只把約 80% 對話留在 orchestrator，深度設計訪談時直接進 worker 省去兩跳，並靠 shared folder 與前置 PRD 維持一致性。
- **與 [[Lauren-Tan-把糾正寫進程式庫]] 在「禁用 `useEffect` 與確定性檢查」高度匯流，但在「先規格還是先程式庫」有張力**：Tan 在 SpaceXSI／Cursor 透過自研框架與 lint 禁用 `useEffect`，且其 pstack 刻意不做 planning skill（「the best spec is code」）；Factory 與 HumanLayer 同樣用 lint 禁用 `useEffect` 並把重複 review 推往 Oxlint／ESLint，但 Horthy 認為在 50 人以上多團隊環境中，**前置 PRD 與技術設計**才是防架構失控的必要投資。另外，Cefalu 把 review 模式自動寫回 skill 落在 Tan 倒金字塔較低信任度的「散文層」，且缺乏評測防回歸。
- **與 [[Brian-Douglas-把糾正存成團隊-review-資料]] 互補**：Douglas 抓的是寫碼過程中藏在終端機 session 裡的口頭 `pushback`，再收斂成 skill 或微調資料；Cefalu 與 Kyle 抓的是 PR 討論裡重複出現的 review 意見，分別寫進 `detection-pattern`（往 skill 推）與 Oxlint／ESLint（往確定性檢查推）。
- **與 [[Stephen-Chin-與-Cassandra-Chin-PR-描述要附證據包]] 互相印證審核信任邊界**：Chin 主張 PR 的驗證段必須由執行紀錄確定性產生、不讓模型自己打「測試全過」；Cefalu 在 Q&A 中對 Factory Walkthrough 做了同樣誠實的切分——diff 與部分分析具確定性，但「產品變更說明」是模型詮釋、仍可能自信地說錯，必須靠實跑影片與關鍵碼的人工抽檢補洞。
- **與 [[Joey-Wang-agent-量放大後壞掉的周邊系統]] 與 [[AI-產碼加速下的-review-瓶頸]] 的瓶頸呼應**：Harvey 的 Spectre 碰到 PR 量暴增 60% 撐爆 merge queue，Horthy 則在 Factory 內部因一次開太多 open PR 被 CI 團隊叫停、改用「最多 2 個 open PR」手動節流，Cefalu 也遇過一早被丟 37 個 PR。這與 [[AI-產碼加速下的-review-瓶頸]] 的 verification tax 與 decision fatigue 觀察一致：產碼與派工拉高後，瓶頸立刻砸在 CI／review bot 容量與人類決策容量上。
- **與 [[平行-agent-同時跑測試的-CPU-超額分配]] 直接印證**：本場 Kyle 描述的「worktree 只隔離檔案，agent 互殺服務搶 port」與 Horthy 的「同時跑三四個 `tsgo` 把 Mac 記憶體吃爆」，正好是該頁記錄的「nested parallelism／共用機器資源」第一手現場案例，也是該頁「大量平行時外移遠端沙箱」一級的具體動機。
- **與 [[Jev-與-System-One-模型]] 的生態延伸**：Kyle 提及的 Oxlint Jev plugin（較可能是 `oxlint-plugin-jev`，見回查表）是 Jev 決策模型落到靜態檢查層的實際第三方應用——把自然語言規則包裝成 Oxlint 插件。不過套用 [[Jev-與-System-One-模型]] 的限制，Jev 保證的是輸出形狀合法而非判斷正確，且對長 state 與 prompt injection 敏感，拿它當 lint gate 時仍不同於純 AST 確定性規則。
- **與 [[Context-優先與多-agent-的適用邊界]] 的張力**：該頁指出，拆不成互不依賴的部分、又需要共享決策的 coding 任務，堆多 agent 容易因隱含決策衝突而失敗。Workstreams 試圖用「單一 orchestrator＋shared folder＋PR 限流＋依目錄切分」緩和寫入衝突，但現場沒有任何失敗率或衝突率數據，且 20 個 agent 實驗未完成，尚不足以推翻該頁的適用域判準。Factory 自己也有反面經驗：同公司的 Luke Alvoeiro 講 Missions 時說平行實作遇過改動衝突與架構決定不一致，所以那套設計讓功能逐一執行、只平行唯讀的研究與審查（[官方整理](https://factory.com/articles/multi-agent-architecture-missions)，說的是 Missions、不是 Workstreams；細節見 [[Luke-Alvoeiro-Missions-的三種角色與串行執行]]）。
- **與 [[Matt-Pocock-的-PR-瓶頸解法]] 的方法借用**：Horthy 現場點名自己用「Matt Pocock style, like grill me thing」與 worker 做設計訪談，並和 Pocock 的 `retro` 一樣把重複 review 問題回流成檢查或規範。

## 勿引用

- **「Factory 開源了一套 Oxlint rules repo」**：講者現場把工具名混在一起說。Factory 公開的是 ESLint 外掛 [`Factory-AI/eslint-plugin`](https://github.com/Factory-AI/eslint-plugin) 與 `Factory-AI/factory-plugins`；實際的開源 Oxlint 防 AI slop 規則集是 Dillon Mulroy 的 [`dmmulroy/anti-slop`](https://github.com/dmmulroy/anti-slop)。
- **「Factory 整座程式庫完全沒有任何 `useEffect`」當作已查證事實**：屬講者口頭絕對化說法；公開可核對的是禁止直接呼叫 `useEffect` 的 lint 規則與以受限封裝（如 `useMountEffect`）替代的做法，引用時須標明講者自述。
- **「Workstreams／多 agent 已被 benchmark 證明優於單 agent」**：現場沒有給任何基準數字，回查亦無公開的 Workstreams vs 單 agent 對照基準。Factory 只有一份[多角色系統的自測](https://factory.com/news/what-it-takes-for-coding-agents-to-complete-large-software-tasks)，測的不是 Workstreams，引用時要標明廠商自測、兩邊用量不對等。
- **「開 20 個 agent 能快速產出桌面效能優化 PR」**：現場實驗直到散場都未產出 PR，也沒驗證其餘 worker 的實際排隊比例。
- **「Horthy 先前的演講叫 Why Software Factories Scale」**：這是機器逐字稿的聽寫錯誤，正確講題為 *Why Software Factories Fail*。
- **「自動更新 skill 的閉環能穩定提升團隊表現」**：講者當場無法提出通用 skill 的回歸評測方法，目前僅屬構想與未驗證流程。
