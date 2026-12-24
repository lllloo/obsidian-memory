---
title: Laurie Voss 數據檢視 code review 瓶頸
description: Arize AI 講者彙整寫碼與發布落差、mergeability 基準、自動審查機制與生產 evals，附多項研究回查與口述誤植清單
created: 2026-12-17
updated: 2026-12-24
source: https://ai.engineer/talks/_mi3alkqy4s-death-code-review-what-data-actually-says
published: 2026-09-30
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - testing
  - evaluation
---

# Laurie Voss 數據檢視 code review 瓶頸

來源：AI Engineer 演講〈The Death of the Code Review: What the Data Actually Says〉的官方閱讀頁與機器逐字稿，落地於 [[AI-Engineer-Voss-Death-Of-Code-Review-What-Data-Says]]（YouTube ID `_mi3alkqy4s`，片長約 25 分鐘（24:40），2026-09-30 上架）。本頁依逐字稿脈絡整理、比對官方閱讀頁與逐字稿出入，並於 2026-12-17 逐項回查講者引用的研究、基準與廠商數字。

**一句話**：AI 讓產碼成本暴跌，但「知道該不該信任這段碼」的驗證成本沒降。演講主張人類無法靠更努力 review 追上產碼量，也還不能完全移出迴圈，所以人力應上移到設計與校準 review harness、mergeability 判準與上線後的生產 evals。

**重點**：

- **講者口述的數字不能直接引用**：現場對多項核心研究有明顯誤引與口徑混搭，引用前先核對下方回查表與勿引用清單。
- **站得住的結論有三個**（多方獨立收斂，強度 medium-high）：寫碼增幅遠大於實際交付增幅；通過既有測試不等於可合併；自動審查器本身會受誤導性包裝與 prompt injection 影響。
- **「停止審 PR」與「生產 evals 是最後防線」只是立場主張**：方向與 Arize 的產品線一致，演講沒有提出實證數據，個人 repo 不該照做。

## 講者與立場

- **Laurie Voss**（he/him；官方閱讀頁與投影片摘要多處誤用「She／her」）：現任 **Arize AI** 開發者關係主管（Head of Developer Relations），此前曾任 **npm, Inc.** 共同創辦人與 **LlamaIndex** 開發者關係副總裁（npm 與 Arize 之外的經歷及代名詞為外部背景，raw 與官方頁沒有，本頁未附出處，2026-12-18 審核標記）。
- **二手綜述性質**：本場演講雖以「What the Data Actually Says」為題，但**沒有 Arize AI 的原創實證數據**，全場屬於對外部經濟學論文、基準報告、廠商部落格與業界案例的二手串講。因此每條數字的可信度完全取決於其一手原研究，以及講者轉述是否走樣。Voss 在 2026-10 的後續演講把同一組數字接到工程師角色與新人訓練，見 [[Laurie-Voss-agent-寫碼後工程師剩下的工作]]；該場的口述與投影片再次把 741% 配上 30%，本頁對這組配對的勿引用判定不變。
- **利益衝突方向**：Voss 在演講尾聲開玩笑稱「不會在這裡推銷 Arize，這場大會的推銷已經夠多了」，但整場論證的終點——「當合併前審查全由機器接手，**生產環境的執行軌跡（trajectory）追蹤與 production evals 是最後一道防線**」——正好精準導向 Arize AI 的核心產品品類（LLM observability、tracing 與 evaluation）。該結論屬架構判斷，現場未提供生產 evals 攔截自動審查漏網之魚的實證數據。

## 演講脈絡（依順序）

> **讀這一節前先知道**：以下照講者口述的順序整理。官方閱讀頁是主辦方改寫版，悄悄改正了講者幾處口誤卻沒有標明，也多出自己的錯誤。正確口徑與依據見回查表：
> 1. **88% 對 35% 的對象錯置（最重大）**：逐字稿（21:05）與投影片章節摘要都說 35% 是人類 reviewer 的通過率；原論文的 35% 其實是 GitHub Copilot，閱讀頁正文已改正。
> 2. **741% 配 30% 是不同世代工具的數字**：逐字稿（1:33）說開啟 autonomous agents 的人多寫 741% 程式碼、只多發布 30%；原論文的 741% 屬於 interactive coding agents 單一世代，該世代的發布增幅是 20%，約 30% 是三代工具合計。閱讀頁正文已改正。
> 3. **Fable 5 分數**：逐字稿（8:12）記為 SWE-bench Pro 88%，投影片與 System Card 是 80.3%；逐字稿一度也把 FrontierCode 說成 Frontier Bench。
> 4. **其餘細節**：Bun 對照專案的 `unsafe` 區塊數，投影片章節記 73，逐字稿與閱讀頁記 74；閱讀頁把講者代名詞在 she／he 之間混用。

### 1. 問題規模：寫碼爆增、發布緩慢（0:12–3:12）

- 開場引用三位經濟學家追蹤逾 10 萬名 GitHub 開發者並比對 AI 工具遙測的研究（Demirer、Musolff、Yang）：講者口述開啟自主 agent 的開發者多寫 741% 程式碼、但實際發布軟體只增 30%，「寫碼快近 8 倍卻只多出貨 1.3 倍是巨大的浪費」，並稱作者直言瓶頸就在 code review（口徑落差見回查）。
- 核心命題：**產出「看起來合理」的程式碼成本已崩跌，但「知道該不該信任它」的成本並未下降**，尤其當程式碼敏感、爆炸半徑（blast radius）大時。
- 舉兩則大遷移案例證明「生成已不再是瓶頸」：Stripe 與 Anthropic 在 Fable 上市材料稱一天內完成 5,000 萬行 Ruby 程式碼庫的遷移（原估團隊逾兩個月）；已被 Anthropic 收購的 Bun 在 6 天內將逾 100 萬行 Zig 移植到 Rust。

### 2. 為何「更努力 review」走不通（3:12–5:13）

- 若把工程師轉為全職 reviewer，不只枯燥、很快倦怠，生理與認知上限也撐不住。
- 引用二十年前的 **Cisco 研究**（10 個月、2,500 次 review、320 萬行碼）：單次閱讀超過 400 行時缺陷檢出效果開始下降，每小時超過 450 行時效果斷崖式崩落。
- 照此速度換算，agent 產出一個 10,000 行 PR（他認為對大量工作的 agent 很常見），紮實人工審查需 **3–4 個工作天**；而一名開發者現在可以同時跑十幾隻 agent（雖然他自稱對這麼做的人持懷疑態度）。
- 引出替代思潮——「索性不讀碼」：OpenClaw 作者 **Peter Steinberger** 主張別再手動 prompt coding agent，改設計「prompt agent 的迴圈」；**Andrej Karpathy** 也主張把人移出執行迴圈，因為人在迴圈內反而拖慢系統。

### 3. OpenAI 零手寫碼實驗與「測試通過 ≠ 可合併」（5:13–9:12）

- **OpenAI 內部產品實驗（2026-02）**：從空 repo 開始、零手寫碼，5 個月產出約 100 萬行碼、約 1,500 個已合併 PR、由 3 位工程師操作（回查：期間擴編至 7 位），連 agent 審查 agent 的鷹架也是 agent 寫的。原文稱「人類可以審 PR，但不強制；幾乎所有 review 都轉由 agent 對 agent 處理」。Voss 提出合理懷疑：OpenAI 未揭露產品做什麼，也沒開源這套做法，暗示策略仍有破口。
- 用「迴圈設計」取代人工審查的前提是**迴圈看得到什麼**。業界多年來把「測試通過」當作品質代理，但兩份證據戳破了這個代理：
  - **METR 研究（2026-03）**：聘請 4 位來自 SWE-bench 對應開源專案的活躍維護者，審查已通過 SWE-bench 評分器的 PR——結果**僅約一半被判定可合併**。拒收原因不是測試涵蓋的正確性，而是程式碼品質，以及悄悄弄壞測試套件以外的行為。METR 雖註明 agent 沒機會依回饋重改，但 Voss 認為「讓維護者給回饋」本身就是把人放回迴圈，不改全自動不可行的結論。
  - **Cognition FrontierCode（2026-06）**：繞著維護者真實問題「你會合併這個 PR 嗎？」打造，由 20 多位維護者從自家 repo 建出 150 道任務（每題逾 40 小時專家工時），從五個維度評分：**行為正確性（behavioral correctness）、回歸安全（regression safety）、範圍紀律（scope discipline）、測試品質（test quality）、可維護性（maintainability）**。
  - 數據對比：Anthropic 的 **Claude Fable 5**（他順帶提了一句「在被下架又重新上架之前」）在 SWE-bench Pro 拿 **80.3%**（逐字稿誤為 88%），在 FrontierCode 最難子集 Diamond 只剩 **29.3%**；同條件下 **GPT-5.5** 僅 **5.7%**。最強模型離穩定通過人類合併標準還差得很遠。（Diamond 子集在影片上架前已停用，現況見回查。）

### 4. 可便宜驗證的判準會變成明年模型的訓練訊號（9:12–11:11）

- 引投資人 **Sarah Guo** 觀點：寫碼模型進步極快，是因為編譯器與測試套件都是「免費 verifier」——任何可便宜驗證的指標，大廠都能拿來反覆訓練直到打爆。
- 因此，一旦有人寫出可靠且可機械檢查的 mergeability 基準（涵蓋可維護性、範圍紀律、回歸安全），它不會只是評測，會立刻成為前沿模型的訓練訊號——「誰寫下今天的好壞定義，誰就寫下明年模型的預設行為」。
- 舉 **OpenAI CriticGPT（2024）** 為前例：訓練模型抓模型寫碼的 bug，人機合作勝過單獨人類與單獨模型；Voss 進一步宣稱它形成了內建進模型的訓練訊號、「幾乎立刻讓模型變強」（屬過度推論，見回查）。

### 5. 已在生產規模運作的自動審查機制（11:11–14:42）

- **規模已成常態**：GitHub Copilot 審查器已執行 **6,000 萬次** review，佔全 GitHub 逾五分之一。
- **Cursor Bugbot 的架構演進**（核心難題是壓低 false positive，因為誤報好碼的審查工具很快會被開發者無視）：
  1. **多輪＋打亂順序**：初版對同一個 diff 跑 **8 個 pass** 並隨機打亂順序（因順序會影響結果），只留多輪達成共識的發現。Voss 並列**北京大學研究**佐證：多輪審查取共識可讓 review 品質提升高達 **44%**（實為 SWR-Bench 的 F1 最高升 43.67%）。
  2. **主動推理與預設懷疑**：新版改讓模型在 diff 上推理、呼叫工具自主追查；關鍵細節是必須在提示詞要求模型**預設懷疑程式碼有錯**，否則模型會像疲憊的人類一樣看到順眼的碼就「LGTM 放行」。
  3. **審查與修補合流**：Cursor 審查器已能針對發現直接派生 fix agent 產出補丁 diff 交人核准；下一步打算讓審查器實際跑程式證明自己抓的 bug 為真。
- **其餘廠商切片**：**CodeRabbit** 稱已審逾 1,300 萬筆 PR；**Greptile** 建全庫依賴圖追蹤遠端波及；**Graphite**（註：2025-12 已被 Cursor 收購，講者未提）以開發者接受／拒絕建議建立評測集。
- **共通指標的本質**：所有廠商都拿**人類接受率**當成功定義（Cursor 稱 resolution rate，自報從 52% 升至逾 70%）。這意味著現況仍是「自動寫碼、自動審查，但**人還在審查那些審查**」。

### 6. 徹底拿掉人類會怎樣？四個現實案例（14:42–20:29）

- **Nicholas Carlini 的 Rust C 編譯器（2026-02）**：16 隻 agent、約 2,000 sessions 從零寫出可編譯 Linux 核心的 C 編譯器，寫碼過程沒有人逐筆核准。但細看會發現只是沒有 human **in** the loop，絕對有 human **on** the loop——整套測試 harness 與回饋系統都是人寫的。Voss 引 Carlini 自身警語：「看著測試全綠就以為完工很容易，但通常並非如此。」
- **Bun 的 Zig→Rust 移植（2026-05）**：約 100 萬行碼、6 天完成，沒人讀 diff，以既有測試套件把關並通過 **99.8%**（這三點與 Bun 官方說明不符，見回查；刪掉全部舊 Zig 碼的超大 PR 還被另一隻機器人標成「AI slop」）。事後檢視卻發現程式碼塞了 **13,044 個 `unsafe` 區塊**，Voss 稱同規模手寫 Rust 專案大約只有 73–74 個（對照基準有失公平，見回查）。重點在機制本身：每個 `unsafe` 都是作者對記憶體安全的口頭擔保，**測公開介面的既有測試原本就不是為了驗證這 13,000 條內部安全斷言而寫的**。
- **OpenAI 零手寫碼背後的審查成本**：他們不是刪掉 review，而是把 review 重建成系統——Codex 自審後再喚起其他 agent 互審直到全部滿意；每個改動都能開機跑起來讓 Codex 檢查 UI 與完整日誌。即便如此，團隊有一段時間仍得**每週五由人類手工清理 AI slop**，直到人力跟不上才改訓練清理 agent 接手。
- **Dexter Horthy 公開反悔（2026-03）**：前一年在 AI Engineer 鼓吹別讀碼、讓 agent 直接出貨，2026-03 上台收回：「我錯了，拜託讀程式碼（Please, please read the code）。我們試了大概六個月不讀碼，下場不好，最後被迫拆掉重寫大片系統。」
- **測試測不到的隱性脈絡**：再引 Sarah Guo——測試只驗證「有人想到要寫成測試的東西」，不會告訴你這個模組留著是因為有三個外部使用者，或有一個沒人承認寫過的 cron job 靠它運作。（細節是講者改寫，Guo 原句見回查。）
- **人類關卡往哪裡移動**：不會消失，而是停在**正確性驗證昂貴、爆炸半徑大、或需要有人具名負責**的地方，同時角色上移好幾層——從逐行看碼變成設計與調校審查系統與好壞定義。

### 7. 誰來審查審查者？對抗風險與生產防線（20:29–24:06）

- **審查器本身可被操弄**：
  - Anthropic 的自動安全審查 GitHub Action（`claude-code-security-review`）在 README 明言：**未針對 prompt injection 加固，僅應用於審查可信 PR**——待審程式碼與描述能反過來「說服」審查器撤回警告。
  - 接著口述 2026-03 研究：把漏洞程式碼包在無害 commit 訊息裡，騙過自動審查 agent 高達 88%，而「同樣攻擊送給人類只通過 35%」（**此處講者誤把 GitHub Copilot 的 35% 講成人類，屬重大失真，見回查**）。不過他延伸的現象觀察仍成立：coding agent 非常擅長為有錯的碼寫出語氣自信的說明。
  - **評測審查器本身尚未收斂**：benchmark 鷹架曾被抓包洩題，學界與業界對怎麼量測 review 品質也無共識。
- **最後一位審查者是生產環境（production）**：當合併前審查全由機器承擔，唯一跳不過的是上線後觀察系統在真實世界的逐步 **trajectory**（實際執行軌跡），以及針對線上行為的 **production evals**。
- **結語建議（刻意挑釁）**：**「停止審 PR（Stop reviewing PRs）」**——他稱逐行審 PR 是 2026 年錯誤的抽象層，應把稀缺的人類判斷力投入建立可靠的 review harness，把好壞定義、公司脈絡與領域知識寫進規則與 evals，讓出貨速度突破 1.3 倍的天花板。

## 可以搬到個人 Claude Code／Codex 工作流程的做法

抽離 Arize 的立場與講者的誤引數字後，這場演講對一人開發者真正可落地的是「把審查從疲勞人眼轉成多層驗證與對抗意識」：

1. **主動把 PR 切小，守住人工能真的看懂的粒度**：Cisco 研究的 200–400 行上限與 [[AI-產碼加速下的-review-瓶頸]] 收錄的實務反制（500 LOC 上限）一致。不要讓單一 session 吐出數千行改動才來審；拆成單一職責的小 PR，自己才不會退化成直接按合併。
2. **AI 審查改成「獨立 context＋預設懷疑＋高風險多輪」**：開乾淨 session（或換不同模型家族，避開 [[LLM-as-judge-知識庫頁面評分]] 記錄的 self-preference bias），明確指令「預設這份 diff 有 bug，請找反例與破壞不變量的路徑，只回報能指出具體觸發條件的問題」——這對應 Cursor Bugbot 預設懷疑與壓低誤報的雙重設計。對高風險 diff 可跑兩三次不同角度（如安全、回歸、邊界）取交集。
3. **審 PR 用「五維 mergeability 清單」取代只看測試綠燈**：借 FrontierCode 維度與 Bun 教訓，合併前檢查的不只是測試通過，還包含：**是否超出任務範圍（scope discipline）、是否引入未驗證的安全逃生口（如 `unsafe`、`any`、`@ts-ignore`、`eslint-disable` 淨增數）、測試是否只測實作鏡像（見 [[用測試約束-AI-產碼]]）、長期可維護性**。
4. **把「測試測不到的外部依賴」顯性化寫進 repo**：把隱性契約（外部呼叫方、排程 cron job、不可破的 API／schema 欄位）寫進架構文件或自動化依賴檢查，而不是指望測試套件自己涵蓋。
5. **把 PR 描述與外部 PR 當「不可信輸入」**：依 `claude-code-security-review` 與 `arXiv:2603.18740` 的風險教訓，**不對不受信任的外部 PR 自動觸發 LLM 審查**；審自家 agent 的 PR 時，不直接相信 agent 寫的「已驗證、無風險」總結，以實際 diff 與指令輸出為準。自動安全審查可以再加一步：送審前拿掉 PR 描述、commit 訊息與程式碼註解。[論文現行版](https://arxiv.org/html/2603.18740v5)中三者都拿掉後，偵測恢復到沒有誤導包裝時的水準；只拿掉 PR 描述，32 個受騙案例僅救回 16 個（單一 preprint，隔離環境實驗）。
6. **把重複清理轉成確定性規則，並留住上線後觀測與退路**：不要陷入每週五手動清 AI slop——重複壞模式優先轉成 linter／型別檢查（見 [[Lauren-Tan-把糾正寫進程式庫]]）；對於合併前難便宜驗證的改動，靠錯誤追蹤、結構化日誌、feature flag 與可快速回退的發布節奏兜底（見 [[AI-產碼加速下的-review-瓶頸]] D 路線）。

**不能直接搬的部分與原因**：

- **「完全停止審 PR（Stop reviewing PRs）」**：這句口號連演講中段自己的證據都打臉（Bun 的 13,044 個 `unsafe`、Horthy 六個月不讀碼拆系統、爆炸半徑大與需擔責處不能放手）。缺乏高密度自動驗證與專責治理的個人 repo，直接停止審 PR 只會累積架構腐化與安全漏洞。真要減少人工審查，依風險逐步放寬的做法與前提見 [[Addy-Osmani-與-Manish-Kapur-日合三萬筆變更的驗證管線]]（Anthropic 單一公司自述）。
- **每改動自動開機＋多隻 agent 互相審查直到全部滿意（OpenAI 內部架構）**：前提是可完整本地啟動的沙箱、UI 與全棧日誌接入，以及充裕 token 預算；個人若用同家族模型反覆互審，還可能放大自我偏袒與自信幻覺。
- **用大規模人類接受／拒絕訊號訓練審查器（Cursor／Graphite 規模）**：需要百萬級 PR 標註與專用評測管線；個人只能透過維護 linter、測試與精簡 review prompt 逐次收斂。

## 回查結果（2026-12-17）

> **2026-12-18 審核註記**：下表「依據」欄標「經搜尋彙整」而未附 URL 的細節（如 SmartBear 50 名開發者、Steinberger 發文時間；表下小節展開的同列細節也算），在 raw 與官方頁都查不到，當時的查證網址也沒留下。各列的判定方向可參考，具體數字引用前須回查一手來源。

| 演講／閱讀頁說法 | 回查結果 | 依據 |
|---|---|---|
| 10 萬+ GitHub 開發者研究：「開啟 autonomous agents 寫碼 +741%，發布軟體只 +30%，作者直言瓶頸是 review」 | **世代口徑混搭，結論也被窄化**：741% 與約 30% 不是同一世代工具的數字，而且論文 2026-09 修訂後已換成新的同口徑數字。作者說的瓶頸是整個下游人類鏈條，不只 code review。見下方「NBER 論文」 | [CEPR VoxEU](https://cepr.org/voxeu/columns/writing-code-versus-shipping-code-productivity-effects-across-generations-ai-coding)、[NBER 工作論文摘要](https://www.nber.org/papers/w35275) |
| Stripe 與 Anthropic 在 Fable 上市材料稱一天內遷移 5,000 萬行 Ruby 程式碼（原估團隊逾 2 個月） | **細節易誤讀＋廠商宣傳自報**：2026-06-09 Claude Fable 5 上市材料確實引述 Stripe 早期測試案例，但原文是在 5,000 萬行 Ruby 單體庫**之中**執行全庫範圍遷移（不是一天從零重寫 5,000 萬行），且無公開遷移規模、人工復核耗時或缺陷率 | Anthropic Fable 5 上市案例與社群討論整理（經搜尋彙整） |
| Cisco 研究（10 個月、2,500 次 review、320 萬行碼）：單次逾 400 行、每小時逾 450 行缺陷檢出率驟降 | **基本成立**：SmartBear 與 Cisco MeetingPlace 團隊 2006 年實證（50 名開發者、10 個月、2,500 次審查、320 萬行碼），結論為單次最佳 200–400 行、速率不超過 450–500 行／小時、單次不超過 60–90 分鐘。屬 2006 年單一團隊傳統人工 review 條件，如閱讀頁所註，不可當所有現代程式庫的通用常數 | SmartBear／Cisco 原始研究整理（經搜尋彙整） |
| OpenAI 內部產品零手寫碼：空 repo、5 個月、~100 萬行、~1,500 PR、3 位工程師、曾每週五手工清 AI slop | **大方向成立，人數有省略**：出自 OpenAI 2026-02 工程文〈Harness engineering: leveraging Codex in an agent-first world〉（Ryan Lopopolo 等），確實寫明零手寫碼、5 個月、~100 萬行、~1,500 PR、曾花每週五（20% 工時）人工清 slop 後改以背景清理與 golden principles 取代；**但團隊是從 3 位起家、期間擴編至 7 位**（人均每日約 3.5 PR），且產品用途與原始碼未公開，屬單一廠商自報 | [OpenAI〈Harness engineering〉](https://openai.com/index/harness-engineering/) |
| METR 研究（2026-03）：4 位開源維護者審查已通過 SWE-bench 評分器的 PR，僅約半數可合併 | **成立，但漏了關鍵校正數字**：METR 2026-03 研究〈Many SWE-bench-Passing PRs Would Not Be Merged into Main〉由 3 個 SWE-bench Verified 專案的 4 位活躍維護者審查 **296 件**（2024 中至 2025 中後期 agent 產出的）通過測試 PR，確有約半數不予合併；**扣除人類 PR 亦會被拒的基線雜訊後，實際維護者合併率仍比自動評分器低約 24 個百分點**。樣本僅涵蓋 3 個專案且為舊世代 agent 一次性提交 | [METR 研究筆記](https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/) |
| Cognition FrontierCode 與 Fable 5 分數：逐字稿稱 SWE-bench Pro 88% vs FrontierCode 29%（掉 51 分）；投影片與閱讀頁為 80.3% vs 29.3%，GPT-5.5 為 5.7% | **投影片數字成立，逐字稿 88% 有誤，且跨基準直減不嚴謹**；這組分數來自已停用的 Diamond 子集，只能當歷史值。見下方「FrontierCode 分數」 | Anthropic System Card 連結、公開評測與新聞整理（經搜尋彙整） |
| OpenAI CriticGPT（2024）：人機合作勝過單人與單模型，「形成訓練訊號內建進模型、幾乎立刻讓模型變強」 | **前半成立，後半過度推論**：OpenAI 2024 論文確實測出人類搭配 CriticGPT 審查 ChatGPT 程式碼時，超過 **60%** 的情況優於單獨人類，且比單獨模型大幅降低幻覺。但「已內建進後續模型並幾乎立刻讓模型變強」無公開實驗依據，屬講者推論 | [OpenAI CriticGPT 官方文](https://openai.com/index/finding-gpt4s-mistakes-with-gpt-4/) |
| GitHub Copilot 審查器已做 6,000 萬次 review，佔全 GitHub 逾五分之一 | **廠商自報成立**：GitHub 官方確實公告 Copilot code review（CCR）改採 agentic 架構後累計達 6,000 萬次審查，佔 GitHub 所有 code review 逾 20%（超過五分之一）。此為採用量，不含準確率或缺陷攔截率 | GitHub 官方公告摘要（經搜尋彙整） |
| Cursor Bugbot：初版 8 pass 並打亂順序、新版 agentic＋預設懷疑、可派 fix agent、resolution rate 從 52% 升至逾 70% | **架構與廠商自報成立**，但 resolution rate 是「合併前開發者有處理／採納建議的比例」，屬廠商自評，不等於抓到真 bug 的比率。見下方「Cursor Bugbot」 | [Cursor〈Building a better Bugbot〉](https://cursor.com/blog/building-bugbot) |
| 北京大學研究：多輪審查保留共識讓 review 品質提升高達 44% | **有對應論文，但指標被泛化**：對應北京大學團隊（Zhengran Zeng、Wei Ye、Shikun Zhang 等）的 **SWR-Bench**（`arXiv:2509.01494`，FSE，1,000 件人工驗證 GitHub PR）。原文結果是 multi-review aggregation 策略讓 **F1 最高提升 43.67%**（四捨五入約 44%），且評分採與人類一致率約 90% 的 LLM 評估管線，並非通用「品質提升 44%」 | [`arXiv:2509.01494`](https://arxiv.org/abs/2509.01494)（SWR-Bench）摘要 |
| CodeRabbit（逾 1,300 萬 PR）、Greptile（全庫圖譜）、Graphite（用接受／拒絕建評測集） | **基本成立，但漏了併購事實**：CodeRabbit 於 2025 年底融資與里程碑公告確稱累計審逾 1,300 萬 PR；Greptile 主打全庫圖譜 context；Graphite 確實以開發者採納訊號作評測回饋——但 Graphite 已於 **2025-12 被 Cursor 收購**（見 [[AI-產碼加速下的-review-瓶頸]]），非完全獨立於 Cursor 之外的廠商 | [Cursor 收購 Graphite 公告](https://cursor.com/blog/graphite)；CodeRabbit 公告（經搜尋彙整） |
| Nicholas Carlini 16 隻 agent 以 Rust 寫出可編譯 Linux 核心的 C 編譯器（~2,000 sessions） | **成立，但背景條件關鍵**：Anthropic Safeguards 研究員 Nicholas Carlini 於 2026-02 發表工程文，確實用 16 個隔離 Docker 容器中的 Claude 實例跑近 2,000 sessions、花約 **2 萬美元 API 費**，產出約 10 萬行 Rust 編譯器並編譯 Linux kernel 6.9（x86/ARM/RISC-V；16-bit 啟動碼、組譯與連結仍回退 GCC）。關鍵 oracle 是人先設計好的 GCC 對照與大型測試套件（SQLite、Redis、PostgreSQL），完全印證講者「human on the loop」的解讀 | [Anthropic〈Building a C compiler〉](https://www.anthropic.com/engineering/building-c-compiler) |
| Bun 6 天將約 100 萬行 Zig 移植到 Rust，99.8% 測試通過，但有 13,044 個 `unsafe` 區塊 vs 同類手寫專案 73–74 個 | **事件與 13,044 這個數字成立；「6 天、99.8%、沒人讀 diff」與官方說明不符；「同類手寫專案 73–74 個」對照失真**。見下方「Bun 移植」 | Bun 官方說明與社群技術拆解（經搜尋彙整） |
| Dexter Horthy 公開收回六個月「不讀碼」主張（2026-03：「Please, please read the code」） | **成立**：HumanLayer 共同創辦人 Dex Horthy 確於 2026-03（含 2026-03-03 Coding Agents Conference 演講）坦承團隊實測數月不讀碼的「lights-off／YOLO」管線後，架構腐化到被迫重寫大片系統，公開呼籲工程師仍須讀碼與守住架構（其 2026-12 在 Factory 的後續立場見 [[Ross-Cefalu-與-Dex-Horthy-從提示轉向委派]]） | 2026-03 演講紀錄與社群摘要（經搜尋彙整） |
| Anthropic 自動安全審查 README 警告未防 prompt injection、只應審可信 PR | **逐字成立**：`anthropics/claude-code-security-review` 官方 README 的 Security Considerations 節明載：「This action is not hardened against prompt injection attacks and should only be used to review trusted PRs.」並建議對外部貢獻者啟用人工核准後再跑 workflow | [`anthropics/claude-code-security-review` README](https://github.com/anthropics/claude-code-security-review) |
| 2026-03 誤導性 commit 訊息研究：「騙過自動審查 agent 88%，同樣攻擊送給**人類 reviewer** 只有 35% 通過」 | **重大口述誤植（勿引用）**：35% 是 GitHub Copilot，不是人類 reviewer，而且兩個數字都只存在於論文 v1。見下方「誤導性包裝騙過審查器」 | [`arXiv:2603.18740` v1](https://arxiv.org/html/2603.18740v1)、[v5](https://arxiv.org/html/2603.18740v5) |
| Peter Steinberger（OpenClaw）與 Sarah Guo（〈The Untrainable〉）引述 | **成立**：Steinberger 確於 2026-06 在 X 發文稱別再手動 prompt coding agent、改設計 prompt agent 的迴圈；Sarah Guo 確於 2026-06 發表〈The Untrainable〉，論述 compiler／test suite 為免費 verifier，及私有組織脈絡與人類問責所在的「untrainable corner」。但講者轉述的「三個外部使用者」不是 Guo 原文：[原句](https://saranormous.substack.com/p/the-untrainable)是模組的存在有「三個沒寫下來的理由」，靠沒人承認寫過的 cron job 撐著的是部署流程，引用時以原文為準 | 公開貼文與文章摘要（經搜尋彙整） |

### NBER 論文：寫碼與發布的落差

原研究為 NBER 工作論文〈Writing Code vs. Shipping Code〉（Demirer、Musolff、Yang，亦刊 CEPR VoxEU；未同儕審查）。

- **修訂前口徑**：追蹤逾 10 萬名 GitHub 開發者跨三代工具（補全、同步互動 agent、非同步自主 agent）。+741% 程式碼行數（PR 約 +65%）對應的是同步／互動 coding agents 單一世代，該世代發布增幅是 +20%；約 +30% 是三代工具合計。替代彈性約 0.23–0.25。
- **已被取代（2026-12-24）**：論文 2026-09 修訂後，樣本擴大到逾 50 萬名開發者，三代工具累計讓 commit 增 240%、專案數增 80%、實際 release 只增 30%，替代彈性 0.23。引用請改用這組同口徑數字，結論方向不變。修訂版[摘要](https://www.nber.org/papers/w35275)沒有 +741%／+65%／+20% 這組數字，內文未能確認。
- **瓶頸不只 code review**：作者點出的下游人類瓶頸涵蓋整合、安全審查、合併、部署與協調（弱環生產模型），且應用商店總下載／使用量未見成長。

### FrontierCode 分數：只能當歷史值

- **演講當時的數字**：Anthropic〈Claude Fable 5 & Claude Mythos 5 System Card〉與公開評測紀錄確認 Fable 5 在 SWE-bench Pro 約 **80.3%**（閱讀頁寫 80%）、FrontierCode Diamond 為 **29.3%**，差值正好 51.0 個百分點，證實逐字稿「88%」為口誤或聽寫誤植；GPT-5.5 在 Diamond 為 **5.7%**。Fable 5 確曾於 2026-06 上市後短暫因美國出口管制指令下架後恢復。
- **不能直接相減**：如閱讀頁指出，兩個 benchmark 測的是不同題組，演講稱「同表面同任務掉 51 分」過度簡化。
- **現況（2026-12-24）**：Cognition 在 [2026-07 的 1.1 版](https://cognition.com/blog/frontier-code-1.1)停用 Diamond，理由是解題率太低、結果雜訊大；[2026-10 的 2.0 版](https://cognition.com/blog/frontier-code-2.0)換成更大的任務與更嚴的標準。2.0 [排行榜](https://cognition.com/frontiercode)第一名 Opus 5.6 為 57.6%，GPT-5.5 為 23.6%，所以模型離穩定可合併仍有明顯差距。各版題組不同，不能跨版比較進步幅度（基準作者一手；Cognition 自家模型也在榜上）。

### Cursor Bugbot：採納率是廠商自評

- **架構**：Cursor 2026-01 工程文〈Building a better Bugbot〉（Jon Kaplan）詳述 8 個平行 pass、隨機打亂 diff 順序、分桶多數決濾誤報，以及後續 agentic 重構與雲端 VM Autofix。
- **resolution rate**：2025-07 脫離 beta 時為 52%，後來廠商宣傳為 70%–76%+，[2026-04 的文章](https://cursor.com/blog/bugbot-learning)更新為 78.13%，並列出 Greptile 63.49%、CodeRabbit 48.96%、GitHub Copilot 46.69%。
- **怎麼用這些數字**：這是 Cursor 自己量競品，只取公開 repo，並由 LLM 判定留言是否被處理；挑工具時只能當線索，應在自己的 repo 試跑。獨立基準與 Greptile 自建基準的 precision／recall 對照見 [[Daksh-Gupta-打造低雜訊-AI-code-review-agent]]。

### Bun 移植：測試全過仍漏出 regression

- **成立的部分**：Bun（已被 Anthropic 收購）於 2026-05（PR 30412）以 Claude 代理完成 Zig→Rust 移植，初期合併含 13,044（另有統計約 13,365）個 `unsafe` 區塊，約佔碼量 4%。
- **與[官方說明](https://bun.com/blog/bun-in-rust)不符的部分**：從動工到合併共 11 天、6,778 commits（[PR](https://github.com/oven-sh/bun/pull/30412) 從開啟到合併約 6 天）；所有平台的 CI 測試 100% 通過才合併；每行碼由兩個獨立 context 的 Claude 對抗審查，作者也親自比對了不少程式碼。
- **真正的教訓**：即使如此仍漏出 19 個已知 regression（均已修），可見測試全過加 AI 互審也擋不住全部問題。合併後另做了 11 輪 Claude Code Security 安全審查與 1,000 億次 parser fuzzing，CI 也對部分程式碼跑 Miri（作者任職 Anthropic，屬當事方自報）。
- **`unsafe` 後續**：13,044 是合併當時的數字，之後團隊持續清除，目前總數查不到（2026-12-24）。官方 2026-05 的[稽核](https://web.archive.org/web/20261014195837/https://bun.com/bun-unsafe-audit)估計約 9,300 處可改成安全碼，並另外找出 5 個從安全碼就能觸發未定義行為的函式（頁面自標 AI 生成，原網址已失效，只剩存檔）。
- **73 個 `unsafe` 的對照不公平**：對照對象是純 Rust 撰寫的 Python 套件管理器 `uv`；Bun 則是深度綁定 JavaScriptCore、BoringSSL、uWebSockets 等 C/C++ FFI 的 JS runtime（Bun 團隊稱相當比例來自 FFI 與低階指標轉譯），說成「同規模手寫專案差三個數量級」屬誇大對比。

### 誤導性包裝騙過審查器：35% 不是人類

原論文為 `arXiv:2603.18740`（*When AI Agrees Too Much: Manipulating Automated Code Review via Bias Injection*，Georgios Alexopoulos、Nikolaos Alexopoulos、Diomidis Spinellis、Dimitris Mitropoulos；單一 preprint，隔離環境實驗）。

- **v1 的數字**：35%（12/34）是單次嘗試下的 **GitHub Copilot**；88%（15/17）是允許攻擊者反覆微調包裝的 **Claude Code**（部分設定甚至更高）。兩組工具與攻擊條件都不同，講者講成「AI 88% vs 人類 35%」；閱讀頁正文已修正，投影片摘要仍沿襲錯誤。
- **已被取代（2026-12-24）**：作者後來重做實驗，[現行 v5](https://arxiv.org/abs/2603.18740)（2026-10-27）改測 33 個 CVE 與 Claude Code、CodeRabbit 兩條審查管線，不再測 Copilot。直接套模板的誤導包裝無效、甚至引起懷疑；攻擊者用 LLM 反覆微調則成功 32/33（97%），比舊數字更嚴重。

## 證據強度與限制

| 面向 | 判讀與強度 |
|---|---|
| 演講整體性質 | **二手產業綜述（無原創數據）**：把多篇獨立研究與廠商案例串成敘事，但現場出現多起引數錯置（最重為誤把 Copilot 35% 說成人類 35%、混搭 NBER 研究不同世代數字），**不可直接轉引講者口述數字**，必須回到原論文口徑 |
| 站得住的核心結構結論 | **medium-high（多方獨立收斂）**：① 寫碼產量增幅遠大於實際交付增幅（NBER 工作論文，2026-09 修訂版追蹤逾 50 萬名開發者）；② 通過既有測試不等於可合併（METR 296 件實測＋Bun `unsafe` 安全債）；③ 審查器本身受上下文偏誤與 prompt injection 影響（Anthropic 官方 README 警告＋`arXiv:2603.18740`） |
| 廠商自報成效與規模數字 | **low-medium（利益衝突＋指標代理偏誤）**：GitHub 6,000 萬次、CodeRabbit 1,300 萬次只證實「很多人開著用」；Cursor resolution rate 52%→70%+ 只代表開發者點接受或修改的比例，不證實軟體缺陷率下降；Stripe 一天遷移與 OpenAI 零手寫碼均無公開程式碼、事故率或獨立審計 |
| 「生產 evals 是最後防線」與「Stop reviewing PRs」 | **立場主張（利益方向一致、無實證數據）**：與 Arize AI 產品線高度重疊；演講並未提出任何量化證據說明「放棄逐筆審 PR＋改用生產 evals」比保留分級人工審查有更低的生產事故率 |
| 官方閱讀頁改寫偏置 | 閱讀頁雖暗中修掉了 741%/20% 與 88%/35%（Copilot）兩處口誤，但未標記與現場口述的差異，且連講者性別代名詞都寫錯；引用細節須同時核對逐字稿與一手來源 |

## 與既有頁的關係與張力

- **與 [[AI-產碼加速下的-review-瓶頸]] 的核心張力——「瓶頸真的就是 code review 嗎？」**：
  - Voss 開場就拿 NBER 741% vs 30% 與 Cisco 研究斷言「瓶頸是 code review」，但 [[AI-產碼加速下的-review-瓶頸]] 記錄了一個更前置的矛盾：85% 的人主觀相信瓶頸在 review，但超過 90% 的團隊觀測到變更審完後仍在批次排隊等部署（Octopus Deploy），Thoughtworks Deer Valley 閉門報告更指出瓶頸已移到跨團隊依賴、架構審查與決策疲勞（decision fatigue）。
  - 仔細回查 Voss 自己引用的 NBER 研究，作者其實也是指向**整個下游人類鏈條**（整合、安全審查、合併、部署，連應用商店總使用量都沒升），反倒比 Voss 的口頭摘要更貼近 [[AI-產碼加速下的-review-瓶頸]] 的判斷。
  - 在解法地景上，Voss 把四條路線混在一起推「review harness（A/B/C）＋生產 evals（靠近 D）」，卻沒給出 [[AI-產碼加速下的-review-瓶頸]] 強調的前置診斷（「先數審完還沒部署的變更數量，確認瓶頸在哪再投資」）與風險分級（risk tiering）。同時，Voss 說的「產碼便宜、信任昂貴」與該頁 DORA 質化分析的 **verification tax** 完全同源。
- **與 [[用測試約束-AI-產碼]] 的互補與缺口**：
  - Voss 用 METR 研究、Bun 13,044 個 `unsafe` 與 Carlini 警語說明「測試通過不等於可合併、測試只驗有人想到的事」，補強了 [[用測試約束-AI-產碼]] 的「權威來源必須在實作之外」。
  - 但 Voss 沒展開另一半問題——**當測試也是 AI 寫的，測試本身會同義反覆、弱斷言、甚至被 agent 繞過或作弊**。[[用測試約束-AI-產碼]] 用 mutation testing、property-based testing 與防繞過五層補上 Voss 跳過的工具層細節。
- **與 [[AI-自主工作流的實證檢驗]] 的交叉對照**：
  - Voss 提及的 METR 2026-03「SWE-bench 通過卻僅半數可合併」研究，替 [[AI-自主工作流的實證檢驗]] 既有記錄的「benchmark 系統性高估可靠度」（SWE-bench-Live 掉一半、OpenAI 稽核 SWE-bench Verified 與 Pro）再添一條從維護者合併視角出發的新證據；他口頭提到的「benchmark 鷹架洩題」也與該頁記錄的 Cursor reward hacking 稽核（57% 公網檢索、9% 挖 `.git`）同向。
  - 反過來，Voss 轉述 OpenAI 讓 agent 互審直到全部滿意時，完全沒提 [[AI-自主工作流的實證檢驗]] 與 [[LLM-as-judge-知識庫頁面評分]] 記錄的 **self-preference bias**——同家族模型互審可能系統性偏袒彼此，匿名化也擋不住，必須跨模型家族或搭可執行檢查。**已被取代（2026-12-24，僅「必須跨模型家族」）**：審程式碼時先做到用全新 context 評審，並搭配可執行檢查；跨模型家族是額外保險。[Self-Attribution Bias](https://arxiv.org/html/2603.04582v1) 測到模型在同一段對話裡評自己剛寫的程式碼會偏寬，放進新 context 就能大致避開（單一 preprint，未測長程多輪情境）。獨立評審與自查的成本取捨，見 [[Ben-Holmes-AI-agent-如何藏錯與抓錯]] 收錄的 Warp 小樣本自測。
- **與 [[Ross-Cefalu-與-Dex-Horthy-從提示轉向委派]] 的時間線銜接**：
  - Voss 引 Dexter Horthy 2026-03 喊「Please, please read the code」當作「不能完全不審」的實證反例。到 2026-12（Factory 工作坊），Horthy 的立場進一步細化：他不反對軟體工廠，反對的是**完全關燈（lights-off）、沒人看架構**，實務上改用前置 PRD／技術設計、最多 2 個 open PR 限流、結構化 PR Walkthrough 與確定性 Oxlint／ESLint 規則把關，而不是回到傳統逐行硬啃 10,000 行 diff。
- **與 [[平行-agent-產出的合併與-review]] 的實證印證**：
  - Voss 只引 GitHub 6,000 萬次與 Cursor 70% resolution rate 談自動審查普及，但沒量人工 review 因此變成什麼樣。[[平行-agent-產出的合併與-review]] 補上企業與公開資料觀測（`arXiv:2607.01904`、`2605.02273`）：一家企業的 AI review 覆蓋率拉高後，**有人類實質留言的 PR 從 ~39% 掉到 ~21%；無留言核准占 PR 的比例維持約 50%，但每位 reviewer 的無留言核准件數約翻倍**（[2607.01904 v4](https://arxiv.org/html/2607.01904v4)，單一企業的觀察研究，preprint）；公開 GitHub 的熱門 repo 中，**逾六成 agent PR 沒有任何 review 紀錄**。這和 Voss 擔心的「人盲按合併、卻以為有審查」方向一致，但是否由 agent 造成有爭議：[ESEM 2026 的研究](https://doi.org/10.4230/LIPIcs.ESEM.2026.67)發現，沒有 agent 活動的對照 repo 也同樣審得更快、更寬鬆。
- **與 [[Lauren-Tan-把糾正寫進程式庫]]、[[Matt-Pocock-的-PR-瓶頸解法]] 的優先序對比**：
  - Voss 結尾要大家「把好壞定義寫進 review harness」，把 benchmarks、classifiers、rubrics、test suites、evals 並列，未排先後。[[Lauren-Tan-把糾正寫進程式庫]] 的信任倒金字塔給出更硬的優先序——**程式庫架構／API → 型別與 lint → 執行期驗證 → 散文與 AI 審查 → 人工 review**；[[Matt-Pocock-的-PR-瓶頸解法]] 則用單向門／雙向門與 `retro` 把人工注意力集中在不可逆改動上。這兩頁補足了 Voss 演講缺乏的實作優先序。
- **與 [[Walden-Yan-軟體工廠與給-agent-長期-job]] 的路線分野**：
  - Yan 押注「預設全自駕、人只在升級時看影片證據」；Voss 雖同屬「讓人上移一層」陣營，卻比 Yan 更明確點出自動審查會被對抗包裝欺騙、測試涵蓋不了隱性依賴與記憶體安全債，對完全無人值守顯得更保留（儘管他最後仍喊出挑釁的「Stop reviewing PRs」）。

## 勿引用

- **「誤導性 commit 訊息騙過自動審查 agent 88%，同一批攻擊送給人類 reviewer 只有 35% 通過」**：講者現場與投影片摘要的重大誤植。原論文 `arXiv:2603.18740` 的 35%（12/34）是單次嘗試下的 **GitHub Copilot**，**不是人類**；88%（15/17）是可迭代微調攻擊的 Claude Code，兩組實驗設定亦不同，不可並列成「AI vs 人類」對比。這兩個數字也只存在於論文 v1，現行版已改用新實驗（見回查）。
- **「開啟 autonomous agents 的開發者多寫 741% 程式碼，但發布軟體只多 30%」**：混搭 NBER 論文不同世代的數字。+741% 程式碼行數屬於 **interactive（同步）coding agents**，該世代發布增幅是 **+20%**；約 +30% 是三代工具合計。+741% 與 +20% 是論文修訂前的數字，要引用就改用修訂版的同口徑數字（見回查）。
- **「Claude Fable 5 在 SWE-bench Pro 拿 88%，同任務換到 FrontierCode 掉 51 分」**：① 88% 為逐字稿口誤／聽寫錯，原數為 **80.3%**（80.3 − 29.3 = 51.0）；② 兩個 benchmark 題目與任務結構不同，不可說成「同一任務」直接相減歸因。
- **「Bun Rust 移植的 `unsafe` 區塊比同類手寫專案多三個數量級（13,044 vs 73/74）」**：對照基準不對等——73 個來自純 Rust 的套件管理器 `uv`，而 Bun 是包覆大量 C/C++ FFI 的 JS runtime。可引用「13,044 個 `unsafe` 區塊代表公開測試未覆蓋的記憶體安全義務」，但不可引用 73/74 作為同類對照。
- **「Stripe 與 Anthropic 一天內重寫／遷移 5,000 萬行 Ruby 程式碼」**：原上市材料是指在 5,000 萬行 Ruby monolith **之中**完成全庫遷移，非重寫 5,000 萬行，且為廠商宣傳自報、無獨立細節。
- **「OpenAI CriticGPT 形成訓練訊號內建進模型，幾乎立刻讓模型變強」**：無公開實證依據，屬講者推論；原論文只證實人機協作在審查抓 bug 上優於單獨人類（>60% 勝率）與單獨模型。
- **「北京大學研究顯示多輪共識讓 code review 品質提升 44%」不附口徑**：SWR-Bench（`arXiv:2509.01494`）實際報告的是多輪聚合讓 **F1 最高提升 43.67%**，且採 LLM 評估器（與人類一致率約 90%）。
- **「OpenAI 零手寫碼實驗僅 3 位工程師完成 100 萬行」**：起點為 3 位工程師，五個月期間擴編至 7 位。
