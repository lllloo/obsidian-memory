---
title: Lance Martin 千個 agent 形式化費馬最後定理
description: Anthropic 談多 agent 以 Git 與 SQL 自治協作，及記憶分層、dreaming 與 wiki 整理實驗，附一手回查
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/wrfbI5eyLAI-1-000-claude-agents-formalized-fermats-last
published: 2026-11-25
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - coding-agent
  - claude-code
  - memory
---

# Lance Martin 千個 agent 形式化費馬最後定理

來源：AI Engineer 演講〈1,000 Claude Agents Formalized Fermat's Last Theorem〉（開場投影片題為 *Exploring Claude's Frontiers*）的官方閱讀頁與完整機器逐字稿，落地於 [[AI-Engineer-Martin-1000-Claude-Agents-Formalized-Fermats-Last-Theorem]]。YouTube 影片 ID `wrfbI5eyLAI`，片長約 19 分鐘（18:43，2026-11-25 上傳）。內容另以 Anthropic 官方技術報告、GitHub 公開 repo 與外部數學家審查回查（2026-12-17）。

**一句話**：整場其實是兩則展示 Claude 前沿能力的獨立案例——前半講 1,000 個 Claude Fable 5.2 agent 在拔除領域專用平台後，靠極簡的 **Git＋SQL** 原語在約 30 小時內自主分工完成費馬最後定理（FLT）的 Lean 形式化；後半講 **agent 記憶與 dreaming（離線睡眠整合）**，讓模型在工作後回頭對照逐字稿糾錯、補斷鏈、編譯成 wiki。兩案都成立於特定邊界內：前半仰賴 Lean 編譯器的 100% 確定性驗收與預先給定的 60 個敘述、47 個既有引理；後半在演講中略去了原文自陳的 wiki 膨脹與共寫覆蓋副作用。

**閱讀頁與逐字稿的出入**：

- **標題與比例落差**：題目只提「千個 agent 形式化費馬最後定理」，但該主題僅佔前半不到 8 分鐘（0:19–7:34），後半逾 11 分鐘（7:35–18:43）都在講 agent memory 與 dreaming。
- **CL-Bench 題數自相矛盾**：講者逐字稿口述「40 questions about a database」，閱讀頁正文照寫「Forty questions」，但同一頁上方的投影片圖說寫「30 questions」；回查 Anthropic 原文確認該任務是 **30 題**，演講口誤。
- **9 月實驗的 agent 數量**：逐字稿說「about a dozen agents（約 12 個）」，閱讀頁正文寫「About a dozen」，投影片圖說卻寫「Dozens of Claude agents（數十個）」。Anthropic 的 [9 月公告](https://www.anthropic.com/research/formalizing-fermats-last-theorem)與 [11 月工程文](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/)都寫 dozens，應以「數十個」為準，確切數量官方沒有公布。
- **細節來源差異**：投影片上的精確數字（如 18 小時讀寫次數、Langlands–Tunnell 2,418 個子任務、Pokémon 檔案字元數、wiki 連結數與 `escrow-agreement` 實例）多由閱讀頁從簡報截圖轉寫，逐字稿只口述方向。機器逐字稿時間碼全停在 `[0:00]` 且含多處專有名詞辨識誤差（如 `for mats`、`Wilds`、`fable 52`、`prove to me`、`9999 helper`、`lran's tunnel`、`Kirkard`、`open 55`、`email set`），分段時間依閱讀頁 Slide chapters 對照。

## 講者與立場

Lance Martin 是 Anthropic 的 Member of Technical Staff（研究與應用團隊，常撰寫 Claude agent 與 context engineering 技術文；[[Claude-5-世代的指示精簡原則]] 亦引用其早期演講與部落格）。

本場是**標準第一方 vendor 展示**，直接對應 Anthropic 2026 年 11 月的兩篇官方發布：〈Safely scaling multi-agent teams with Claude Fable 5.2〉（2026-11-09，五位作者之一為 Lance Martin）與 [〈The components of agent memory〉](https://www.anthropic.com/research/components-of-agent-memory)（2026-11-06，Lance Martin 著）。目的在於呈現新一代前沿模型（Fable 5.2、Opus 5 世代）在「少鷹架多 agent 自治」與「自主記憶整理」上的代際躍升；實驗皆由 Anthropic 內部設計與評量，挑出的也都是正面成效案例，原文揭露的負面副作用與部分前置條件未在演講展開。

## 演講脈絡（依順序）

### 1. 前情提要：9 月的費馬最後定理形式化與 Prove2Me（0:19–2:44）

- 費馬最後定理（$n > 2$ 時 $a^n + b^n = c^n$ 無正整數解）懸置逾 350 年，Andrew Wiles 於 1995 年耗時七年給出證明。要讓電腦驗證每一步（包括數學家通常跳過的步驟），需以 **Lean** 寫成形式化證明；僅第一階段 blueprint 就達 86 頁（投影片）。
- Anthropic 於 2026 年 9 月公布用 Claude 完成 FLT 形式化：最初僅讓一小隊 agent 共用專案狀態很快失靈（但早期嘗試仍貢獻最終非樣板程式碼約 7%，投影片）；改導入領域專用協調平台 **Prove2Me**（提供可查詢的定理依賴圖與伺服器端 Lean 檢查器）加上研究員大量引導後，約一打 agent（講者口述；官方書面為數十個）在 **11 天**內完成，驗證 30,300 個定理、最終用到 29,500 個，總計 **1,300 萬行 Lean 碼**（逾 Mathlib 五倍，投影片）。

### 2. 1,000 個 Fable 5.2 agent：拔掉領域鷹架，只留 Git 與 SQL（2:45–4:03）

- 11 月的後續實驗問的是：**能不能把 Prove2Me 和人類即時導引全部拿掉**，把規模拉到 **1,000 個 Claude Fable 5.2 agent**（1 個 lead＋999 個 helpers），看團隊能否自行建立協調機制完成形式化。
- **極簡原語＋嚴格安全外殼**：
  - 每個 agent 跑在獨立、網路受限的 VM 沙箱內，只能連到兩項服務：**Git repo** 與 **SQL 資料庫（Postgres）**。
  - Prompt 只交代角色（1 lead、999 helpers）、告知有 Git 與資料庫可用，以及問題敘述。
  - 安全與監控是唯一重架構的部分：所有外連經 gateway 即時檢查每次 tool call（防沙箱逃逸等）、記錄每次 Git push 與 SQL 查詢，並另設**每 10 分鐘一次的離線監控**審視全部 agent 的執行紀錄。

### 3. 自建協調表、動態重分配與約 30 小時收官（4:04–7:34）

- **開跑 5 分鐘自建五張表**：沒被指示要建 schema，lead 自己開了五張表協調 999 個 helper：
  - `Announce`：lead 發布極少數的全域公告；
  - `Assign`：把 helper 指派到證明中的各個敘述（statement）；
  - `Notes`：所有 agent 分享進度與發現；
  - `Subtasks`：將困難敘述拆成子任務；
  - `Landed`：獨立記錄**已實際合進 Lean 程式碼**的成果，刻意把「進度筆記」與「通過驗證的落地碼」分表存放。
- **資料庫活動與任務樹**（投影片）：至第 18.0 小時累積 231,053 次讀取與 18,138 次寫入，其中 helper 讀 `Notes` 就佔 136,500 次。面對最難的 **Langlands–Tunnell** 定理，agent 自行建出依賴任務樹（共寫出 2,418 個任務，第 28.4／28.9 小時標記完成 2,364 個），先證出的葉節點反饋給後續分支。
- **跨 60 個敘述的動態調度**（投影片）：全案拆為 60 個敘述；第 1.1 小時完成 8 個（559 名 helper 分派中）、第 2.4 小時完成 20 個、第 7.8 小時完成 44 個（大量人力湧向 level lowering 與 modularity lifting，同時有 330 名 helper 閒置）。隨敘述逐一解開，lead 改派或 helper 自行移轉。
- **收尾**：全輪跑了**約 30 小時**，有 agent 貼出公告宣布立即凍結 `origin/main` 並稱讚 999 名 helper。閱讀頁註明：因模型、人數、鷹架三個變數同時改變，無法拆解人數放大本身省了多少時間。
- **演講沒提的介入**：這輪不是放手一次跑完。約第 18 小時活動停止，研究者從最後存檔點重啟並再給 12 小時；harness 全程自動提醒 lead 剩餘時間 19 次，並鼓勵它繼續。最後完成的是 60 個敘述中的 54 個，另外五個是不再需要的替代路線、一個被放棄。agent 早期曾把 47 個敘述判為預算內做不到，結果多數仍證完，所以仿照這種長跑時要準備存檔續跑、時間提醒和防止提早放棄的機制（[官方工程文](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/)，廠商自述）。

### 4. 轉場至 Agent Memory：前瞻寫入的盲點（7:35–9:04）

- 多 agent 寫筆記給同輪隊友看時，清楚知道讀者需要什麼；但跨 session 記憶不同。他引 Kierkegaard 名言「生活只能向後理解，卻必須向前過」點出悖論：agent 在解題當下貪婪且短視地寫筆記，當下不知道未來哪個細節真正重要，容易漏記關鍵、或記一堆冗餘。
- 類比人類睡眠研究：白天由海馬迴記錄短期經歷，夜間睡眠時重播並固化進新皮質成為長期知識。agent 記憶同樣應拆成兩階段——**工作當下寫入**，以及**事後離線整理（dreaming）**。

### 5. 工作當下寫記憶：模型代際差距（9:05–12:25）

- **CL-Bench 資料庫基準**：連續回答多題資料庫查詢（講者口述 40 題、投影片與原文為 30 題），每題都是全新 session，只給一個共享目錄並附極簡指示「想用記憶就用」，不教它記什麼或何時讀。
  - 投影片顯示 6 款模型在第 30 題的平均得分皆因記憶上升：**Opus 4.7 增幅最大（0.383 → 0.700）**，**Sonnet 4.6 最小（0.330 → 0.364）**。
  - 追蹤差異來自兩個決策：(1) 學到有用事即時**會不會寫**（強模型會記經資料庫驗證的規則與可測預測）；(2) 下個 session 需要時**會不會主動讀**（Sonnet 4.6 兩頭都做得不穩定）。閱讀頁指出這是一套實用的除錯順序：若上個 session 已寫對、下個根本沒開檔，改寫筆記內容無用。
- **Pokémon 遊戲記憶膨脹對比**（投影片，第 9,989 步）：同樣自由寫目錄，**Sonnet 3.7** 寫了 **413 檔、977,930 字元**的流水帳（「走過哪裡」全記）且進度落後；**Fable 5** 只留 **10 檔、43,406 字元**的戰術筆記（從遊戲畫面推不出的資訊）卻走得更遠。強模型天生對顯著性（salience）有更好的直覺。

### 6. Dreaming：以逐字稿為底層，離線糾錯、建 wiki、補斷鏈（12:26–18:43）

- **記憶四層架構**：
  1. **Searchable transcripts（可搜尋逐字稿）**：底層原始紀錄，完整但龐大雜訊多；
  2. **Memory notes（當下筆記）**：工作時即時寫下，精簡但帶入當下的錯誤解讀；
  3. **Memory representations（結構化表徵，如 wiki）**：由 dreaming 重讀逐字稿與筆記後整理出的互聯知識，按需查閱；
  4. **Injected context（預載脈絡）**：由 dreaming 挑出、每次開新 session 自動注入的精簡重點（省一次查找，但若寫錯會搶先誤導新 session）。
- **案例一：Pokémon 糾正有毒記憶**（13:55–15:26）：Claude 當下記錯一個地標方位，導致每次回到該點都誤判位置、掉進陷阱門跌回上一層、死循環卡住。執行一次 dreaming 離線核對修正該條筆記後，從同一地點出發便繞過陷阱、在第 1,935 步抵達 Cerulean；未用 dreaming 的原始記憶持續跌落回退到 Pewter，無記憶組 3,000 步內未抵達（投影片）。
- **案例二：Stainless 語料預建 wiki**（15:27–17:18）：Anthropic 2026 年 5 月收購 Stainless 後，匿名化其內部文件與 Slack 訊息並設計 **25 題**評測。純語意搜尋基線約 **53%**；讓 Claude 事前花 dreaming 算力整理成 wiki（2 → 128 session，連結從 766 增至 12,893 條），**純 wiki 從 13% 升至 48%（仍低於純搜尋）**，但 **wiki＋搜尋從 54% 升至 61%**，顯著超越純搜尋——wiki 負責跨文件綜合，搜尋負責回原檔補 wiki 沒預料到的細節。
- **案例三：第二輪 dreaming 補全斷鏈與缺頁**（17:19–18:43）：在另一組基準建出的初版 wiki（38 條目、225 條連結）裡，有 6 頁共 9 條連結指向不存在的 `escrow-agreement` 占位頁；跑一輪 dreaming 後，自動把 9 條連結全數改指到既有的 `buyer-form-escrow-agreement` 並補建 3 頁，成長為 41 條目、278 條連結（投影片）。

## 可以搬到個人 Claude Code／Codex 工作流程的做法

1. **多 agent 共享狀態時，硬切「草稿筆記」與「已驗證落地」**：個人跑 2–5 個平行 agent（用 task list、SQLite 或共享資料夾）時，不要只共用一份 `notes.md`。把「觀察／嘗試中（Notes）」和「已過測試與 lint、合併進分支（Landed）」分開記錄，防止別的 agent 把未驗證猜測當已完成的前置。
2. **記憶失效先查「沒寫」還是「沒讀」**：別急著重寫 `MEMORY.md` 或加厚 prompt。抽查兩個連續 session 的紀錄——第一個 session 有沒有寫下經實測驗證的發現？第二個 session 遇到同問題時有沒有去開那個檔？若是「有寫沒讀」，問題在召回入口或索引，不在筆記文筆。
3. **記錄「從程式碼推不出的戰術規則」，刪流水帳**：比照 Pokémon 中 Fable 5 與 Sonnet 3.7 的對比，記憶檔只存「坑在哪、為什麼這樣做、下次如何繞過」，不記「今天改了哪些檔」這類 `git log` 就查得到的過程紀錄。
4. **把記憶整理移到任務結束後的離線 pass，且一定回錨原始紀錄**：不要每次工具呼叫後都覆寫記憶；定期（或連續踩同一個坑後）開獨立 session，拿原始 transcript、git diff 或 raw 來源去核對既有筆記／wiki，專修「記錯的前提」「重複條目」與「斷鏈占位頁」。
5. **用「回到原失敗點重跑」驗證記憶有沒有修對**：修完一條錯誤記憶或規則後，不要只看文字順不順眼——拿當初讓 agent 掉進迴圈的同一個輸入重跑，確認它這次走得過去。
6. **Wiki／索引配搜尋工具，不要二選一**：Stainless 實驗顯示純 wiki（48%）仍輸純搜尋（53%），**wiki＋搜尋（61%）** 才勝出。個人專案保留精簡結構化索引／wiki 做跨檔導航，同時保留 `rg`／搜尋工具讓 agent 隨時鑽回原始碼與原檔。值不值得建 wiki，先看答案要不要跨文件綜合：同一篇[原文](https://www.anthropic.com/research/components-of-agent-memory)的 24 題併購問答中，需要跨文件、判斷或計算的題目查 wiki 得 87%、只用搜尋得 73%；另一個多數答案在單一文件就搜得到的任務，wiki 沒有明顯增益（廠商自報、題數少）。

**不能直接搬的部分與原因**：

- **1,000 agent 平行跑 30 小時與自建 Postgres 協調**：算力成本遠非個人可負擔（見回查：推估光 output token 即等效數萬美元），且其成立前提是 **Lean 核心提供 100% 確定性的單步對錯裁決**；一般軟體開發充滿規格歧義與整合副作用，沒有這種免費預言機，直接照搬極易引發大規模衝突與垃圾碼。
- **不給領域規範、全靠強模型自己長出協調結構**：Anthropic 實驗用的是 1,000-VM 沙箱＋即時分類器 gateway＋每 10 分鐘離線監控（VM 隔離、kernel 限制、權限與 gateway 的設計見[官方工程文](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/)），而且實測中事先給了 60 個敘述與 47 個既有引理；個人若沒安全隔離與預先切分就「只給問題敘述放手跑」，成本與破壞面都不可控。
- **每輪全自動無閘門 dreaming**：演講沒提的原文副作用（wiki 膨脹 1.77 倍、共寫覆蓋）與外部研究（反覆固化導致記憶退化，見下方張力）都說明，離線整理必須有明確觸發點與單一寫入邊界，不宜盲目排程狂跑。

## 回查結果（2026-12-17）

> **2026-12-18 審核註記**：下列外部事實在 raw 與官方頁都查不到，頁面也沒附可回查的連結，判定方向可參考，具體數字與日期引用前須回查一手來源：Anthropic 工程文的 28.7 小時、約 1/7 產出、約 1/3 output tokens、約 20 億 tokens、定價、47 個既有引理、逾百萬次工具呼叫，以及 Buzzard 部落格的編譯通過、零 `sorry`、三條公理。**已被取代（2026-12-24）**：這些項目都有一手頁面可引用。28.7 小時、1/7 長度、1/3 output tokens、47 個引理與逾百萬次工具呼叫在 [claude.dev 工程文](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/)，定價在[官方定價頁](https://platform.claude.com/docs/en/about-claude/pricing)，編譯通過在 [Buzzard 部落格](https://xenaproject.wordpress.com/2026/09/04/flt-anthropic-has-beaten-me-to-it/)，零 `sorry` 與三條公理在 [repo README](https://github.com/anthropics/fermats-last-theorem)。只有「約 20 億 tokens」是由 60 億乘 1/3 推算，官方沒有給絕對數字。

| 演講說法 | 回查結果 | 依據 |
|---|---|---|
| 9 月用約一打 agent＋Prove2Me，11 天完成 FLT 形式化（1,300 萬行、約 29,500 定理） | **成立，但 agent 數量官方書面是數十個，不是一打**；外部數學家也編譯通過：由哥大／Anthropic 研究員 Tianyi Peng 團隊主導（歷時 11 天，美東時間 2026-08-17 完成、09-04 公布），開源於 [`anthropics/fermats-last-theorem`](https://github.com/anthropics/fermats-last-theorem)，29,511 定理、約 1,300 萬行 Lean 4 碼，耗約 60 億 output tokens（社群按 $50/M 粗估等效約 30 萬美元，查不到出處，勿引用）。repo README 載明**無 `sorry`**、僅用三條標準公理（`propext`、`Classical.choice`、`Quot.sound`），並自述程式碼是寫來給機器檢查、不是給人讀。Imperial College London 教授 **Kevin Buzzard** 在 Xena Project 部落格〈FLT: Anthropic has beaten me to it〉寫他編譯了程式碼並跑過 comparator，結果通過；證明走 Darmon–Diamond–Taylor 的經典路線，數學上幾乎沒有新資訊。他用的是 Anthropic 提供的 96 核、500 GB 機器，[自己的機器記憶體不夠](https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/)。他參與具名的 [10 月客座文](https://xenaproject.wordpress.com/2026/10/16/how-to-formalize-all-of-mathematics/)另評這份程式碼「probably has little ongoing value」 | [GitHub repo](https://github.com/anthropics/fermats-last-theorem)；[Anthropic 2026-09 公告](https://www.anthropic.com/research/formalizing-fermats-last-theorem)；[Buzzard 部落格](https://xenaproject.wordpress.com/2026/09/04/flt-anthropic-has-beaten-me-to-it/)（2026-09-04） |
| 11 月用 1,000 個 Fable 5.2 agent、無領域鷹架、無人類導引，約 30 小時完成 FLT | **核心數據有官方報告，但演講略去關鍵起點且查無外部獨立編譯審查**：Anthropic 技術文〈Safely scaling multi-agent teams with Claude Fable 5.2〉（2026-11-09，作者含 Lance Martin）記載實跑 **28.7 小時**、使用早期版 Fable 5.2、產出約為 9 月版的 **1/7 長度**、耗約 **1/3 output tokens**（推估約 20 億 output tokens；Fable 5.2 公開定價為 $8/M input、$40/M output，僅計 output 即等效約 8 萬美元）。關鍵省略：**團隊並非只給題目，而是提供了 60 個敘述清單（含簡介）、一句經典路線大綱、所需定義，以及 47 個 9 月已證完的引理**。本輪搜尋未查到這份 28.7 小時版 Lean 碼的獨立公開 repo 或外部數學家重編譯報告 | [Anthropic〈Safely scaling multi-agent teams with Claude Fable 5.2〉](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/)（2026-11-09）與 [Fable 5.2 發布公告](https://www.anthropic.com/claude-fable-and-mythos-5-2) |
| 1,000 agent 的安全監控（沙箱、即時檢查、每 10 分鐘離線監控） | **對得上**：官方技術文記載每個 agent 處於無外網隔離沙箱，即時分類器於執行前審查每次 shell 指令與檔案編輯（全輪逾百萬次工具呼叫），並配離線監控 | 同上 |
| CL-Bench 資料庫任務「40 題」，強模型不給提示即善用記憶 | **題數口誤且省略回饋條件**：Anthropic 原文載明為 CL-Bench 1.0 的 **30 題**資料庫任務（與演講投影片一致，演講口述 40 題有誤），且**每題作答後系統會告知正確答案**供其更新筆記。數字對得上：Opus 4.7（0.383→0.700）、Sonnet 4.6（0.330→0.364），另有 Opus 5.5（0.655→0.838）。原文另揭露：**若明確提示 Sonnet 4.6 讀記憶並驗證假設，分數跳到 0.641**；強制「只記失敗」反而讓 Opus 4.7 掉 0.150 分 | [Anthropic〈The components of agent memory〉](https://www.anthropic.com/research/components-of-agent-memory)（2026-11-06） |
| 2026 年 5 月收購 Stainless，25 題評測純搜尋 53%、純 wiki 13%→48%、wiki＋搜尋 61% | **成立，但演講未提原文兩個副作用**：Anthropic 於 2026-05-18 公告收購 Stainless；語料約 35 萬檔／4.2 億 tokens，128 個 Opus 5 session 建 wiki，wiki＋搜尋 61% 且每題省約 2 萬 tokens。**未提的副作用**（本 vault [[AI-自主整理知識庫的機制]] 先前回讀原文核對）：① 另一個 10 檔 115 KB 語料長成 68 頁、203 KB（1.77 倍膨脹）且有孤立頁；② 多 agent 共寫同一張合約表時互相覆蓋，57 項事實僅保住 41 項，改為一合約一頁＋單 agent 逐字引用才保住 57/57 | 同上；Anthropic 2026-05-18 收購公告；[[AI-自主整理知識庫的機制]] |
| 第二個 wiki 基準：dreaming 把 6 頁共 9 條斷鏈改指並補 3 頁（38/225 → 41/278） | **對得上原文案例**：原文確實記錄 `escrow-agreement` 9 條斷鏈改指至 `buyer-form-escrow-agreement` 並新增索引等 3 頁，屬單次示範案例，無跨資料集成功率統計 | [Anthropic〈The components of agent memory〉](https://www.anthropic.com/research/components-of-agent-memory) |

## 證據強度與限制

- **全部屬 Anthropic 第一方展示，外部驗證只覆蓋 9 月版**：9 月 11 天版（Prove2Me）有公開 GitHub 程式碼，Kevin Buzzard 也編譯並檢查通過（在 Anthropic 提供的機器上），證據強度高；但演講主角「11 月 1,000-agent、28.7 小時版」與後半段所有記憶／dreaming 數字均為廠商自報，未見獨立複現或同儕審查。
- **數學形式化有「完美預言機」，外推到一般工程會失真**：Lean 編譯器能對每一行程式碼給出確定性對／錯裁決，讓 999 個 helper 就算走錯路也不會污染主分支。這與商業軟體開發（需求模糊、無形式化規格、語意 bug 過得了編譯與單測）結構不同，不可把「不給領域鷹架就能 1,000 agent 自治」直接推論為一般 coding 的常態。
- **「無鷹架」不等於「從零開始」**：11 月實驗先給了 60 個敘述、路線大綱、定義與 47 個既有引理；此外「無領域鷹架」的另一面是極重度的**安全與監控基礎設施**（1,000 台無外網 VM＋即時工具分類器＋10 分鐘離線審計），並非零基礎設施。
- **三個變數混在一起**：從 9 月到 11 月同時換了模型（Fable 5.2）、人數（數十個 → 1,000）與協調方式（Prove2Me → Git＋SQL），無法歸因 28.7 小時加速有多少來自模型變強、多少來自千人並行、多少來自 47 個既有引理。官方只補了一組換模型的對照：同樣的 1,000-agent 設定改用 Opus 5.5，18 小時只完成 26%，到 30 小時幾乎沒再前進（[Fable 5.2 發布公告](https://www.anthropic.com/claude-fable-and-mythos-5-2)；廠商自報，每個模型只跑一次）。「少鷹架、多 agent」換成次一級的模型未必做得完。
- **記憶實驗樣本偏小且缺負面平衡**：Stainless 評測僅 **25 題**、Pokémon 糾錯與斷鏈修補屬**單次軼事級案例**；CL-Bench 雖有 6 模型對照，但每題答後會拿到正確答案的設定，比真實開發「沒人立刻告訴你對錯」容易得多。

## 與既有頁的關係與張力

- **對 [[Context-優先與多-agent-的適用邊界]] 看似有張力，其實符合該頁的現行判準**：該頁綜合 Cognition 經驗與 UC Berkeley MAST 實證（1,642 條 traces 失敗率 41%–86.7%，[arXiv:2503.13657](https://arxiv.org/abs/2503.13657)），得出「多 agent 只在可高度平行、讀重於寫、協調確定時划算」。**已被取代（2026-12-24）**：該頁現在以任務能否拆成互不依賴的部分為首要條件，讀重於寫只是輔助線索，MAST 也不再當這條判準的證據（依據是 [arXiv 2512.08296](https://arxiv.org/html/2512.08296v3) 的 260 組受控配置，preprint）。照這個判準，本場與它一致，不是反例。千人寫 Lean 碼＋湧現建 SQL 表能成立，靠的是**高度可拆解（60 敘述＋47 引理）＋Lean 確定性驗收**；連 Lance Martin 自己的記憶文在沒有編譯器兜底的合約摘要任務裡，多 agent 共寫一張表就立刻發生互相覆蓋（57 項掉到 41 項），反而從側面印證該頁「要寫入就得先分開檔案與決策邊界」的判準。
- **與 [[多智能體研究系統-Anthropic]] 的演進對照**：2025-06 的 Research 系統靠人工寫死的 orchestrator-worker prompt、複雜度分級與 3–10+ subagent（token 約 15 倍）；2026-11 的 Fable 5.2 實驗轉向「極簡原語（Git＋SQL）讓模型自建狀態表」。兩者共通點是都靠極大 token 消耗換取上限突破（FLT 兩輪分別耗約 60 億與推估 20 億 output tokens），經濟邊界仍在高價值任務。
- **與 [[Girish-Konda-把-sub-agent-當分散式系統]] 與 [[Patrick-Debois-多人多-agent-同時合進同一-main]] 呼應**：Lead 自建五張表時把 `Notes`（未驗證探索）與 `Landed`（已過 Lean 落地）硬拆開，正好對應 Konda 防 **dirty read** 與「由程式而非文字確認狀態」的原則；`Assign`、`Announce` 與最終凍結 `origin/main` 則對應 Debois 的 claim、公告與併發合併控制，差別在 Lean 自動擋住語意衝突，而一般程式碼仍須面對 Debois 舉的單位／意圖衝突。
- **與 [[Ryan-Carson-一個-manager-session-帶-20-個-builder]] 的協調瓶頸對比**：Carson 指出 1 個 manager 帶約 20 個 builder 就碰觸人機對話與調度上限，且需靠 15 分鐘外部排程強制巡視；Martin 的 1 lead＋999 helpers 之所以沒靠人工盯，是把調度降成資料庫任務佇列讓 helper 自領與轉移——但代價仍是高閒置率（第 7.8 小時有 330 名 helper 閒置）。
- **與 [[Claude-Code-放手運行的安全與驗證]] 互補**：千人實驗的「獨立無外網 VM＋即時工具分類器＋離線監控」正是 Lydia Hallie 所述沙箱、auto mode 分類器與雲端隔離的千倍版本；該頁指出的分類器漏判風險（不能完全取代硬隔離）在這種規模下只會更關鍵。
- **與 [[Claude-5-世代的指示精簡原則]] 同源**：該頁已收錄 Lance Martin 論述；本場的「拔掉 Prove2Me 鷹架」與原文「強模型不加記憶提示就能自閉迴路、反而是硬規定『只記失敗』會扣分」，進一步支持「對新一代模型給目標與工具、少給死板操作指令」的取向。
- **與本 vault 知識庫路線的正面呼應與反面張力**：後半段的四層記憶模型與 [[LLM-Wiki-知識管理模式]]（raw → wiki）及 [[Claude-Code-記憶系統六層比較]]（Level 1 預載＋Level 5 wiki）高度對齊，Stainless 實驗是少數顯示「wiki＋搜尋 > 純搜尋」的實測（雖僅 25 題）。但 [[Agent-維護知識庫的已知失效模式]] 第 1、5 條記錄的反面研究（尤其是 [arXiv:2605.12978](https://arxiv.org/abs/2605.12978) 實測持續固化記憶會先升後降甚至跌破無記憶基線），加上 Anthropic 原文自承的 1.77 倍膨脹與共寫覆蓋（見 [[AI-自主整理知識庫的機制]]），提醒 dreaming 不是開越多越好——必須像本 vault 一樣鎖死 raw／transcript 當 ground truth、設閘門節制改寫。

## 勿引用

- **「1,000 個 Claude agent 在 30 小時內從零證明（或獨立發現）了費馬最後定理」**：兩個錯——(1) 是把 Wiles 既有證明翻成 Lean 4 程式碼的**形式化**，不是新數學證明；(2) 11 月那輪並非從零開始，而是給了 **60 個敘述清單、路線大綱、定義與 47 個 9 月已證完的引理**。
- **「Kevin Buzzard 已獨立驗證 1,000-agent 30 小時版的程式碼」**：Buzzard 編譯並用 comparator 檢查通過的是 **9 月 11 天版**（`anthropics/fermats-last-theorem`，1,300 萬行、Prove2Me）；11 月 28.7 小時版未見外部獨立編譯報告，兩者勿混為一談。
- **「CL-Bench 資料庫任務有 40 題」**：演講口誤，投影片與 Anthropic 原文皆為 **30 題**，且該實驗每題答後會提供正確答案回饋。
- **「只要開 dreaming 整理 wiki 就會越整理越好、沒有副作用」**：演講省略了原文揭露的兩個副作用（wiki 膨脹為原語料 1.77 倍且產生孤立頁；多 agent 共寫同一張表遺失 16/57 條事實），且與 [[Agent-維護知識庫的已知失效模式]] 的反覆固化退化實證存在張力。
- **「純 wiki 的檢索效果已經贏過語意搜尋」**：Stainless 實驗中純 wiki 經 128 輪也只達 **48%**，仍低於純搜尋的 **53%**；贏過搜尋的是 **wiki＋搜尋（61%）**，不可錯引成純 wiki 勝出。
