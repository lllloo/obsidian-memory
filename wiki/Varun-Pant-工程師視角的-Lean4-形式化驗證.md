---
title: Varun Pant 工程師視角的 Lean4 形式化驗證
description: AWS 講者主張人守規格、機器管碼與證明，以 lean-zip、Cedar、Verus／Aeneas、Strata 對照四條驗證路線與邊界，附回查
created: 2026-12-17
updated: 2026-12-24
source: https://ai.engineer/talks/lRa9sPaMyy4-youtube-a4fdf8b98776965fc286
published: 2026-08-28
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
  - testing
---

# Varun Pant 工程師視角的 Lean4 形式化驗證

來源：AI Engineer World's Fair 演講〈Your Code Has Bugs. Lean4 Has Proofs: Formal Verification for Engineers〉的官方閱讀頁與完整機器逐字稿，落地於 [[AI-Engineer-Pant-Lean4-Formal-Verification-For-Engineers]]。YouTube 影片 ID `lRa9sPaMyy4`，片長約 10 分鐘（10:06，2026-08-28 上傳）。演講案例、講者背景與工具現況另以 GitHub 專案、OOPSLA／SOSP 論文、Amazon Science 與 Kiro 官方部落格回查（2026-12-17）。

**一句話**：coding agent 把產碼量推高後，LLM judge 屬機率判斷、測試只覆蓋抽樣輸入、人工 review 跟不上速度；Pant 主張把高風險核心改走**「人守規格、機器管實作與證明」**，並依工程侵入度給出四條落地路線——純 Lean 實作（`lean-zip`）、Lean 模型配 Rust 差異隨機測試（Cedar）、對 Rust 直接做演繹驗證（Verus／Aeneas），以及跨語言統一核心（AWS Strata）。整場最關鍵的但書是：**證明只保證程式符合規格，規格本身是否寫對仍是人的責任**。

**閱讀頁與逐字稿的出入**：

- **機器逐字稿有多處關鍵詞辨識誤差**（閱讀頁正文均已校正）：`spec-driven development` 誤辨為 `back driven development`（[0:51]–[1:15]，部分外部二手摘要站誤將此當成講者造詞）；`LLM as a judge` 誤辨為 `LM as a judge`（[0:01]）；`arena.lean-lang.org` 誤辨為 `Arena Lang`（[4:14]）；開源 repo `lean-zip` 口述處誤辨為 `open source Andreo`（[4:41]）；`forbid trumps permit` 誤辨為 `forbid Trump's permit`（[6:22]）；`Aeneas` 誤辨為 `Eneus`（[8:02]）；結尾金句 `not probably correct, but provably correct` 誤辨為 `not probably correct, but probably correct`（[9:19]–[9:45]）。
- **閱讀頁主動補入逐字稿未講的細節與重要煞車**：
  1. `lean-zip` 的定理數（`1,100 theorems`）見於投影片圖說，逐字稿只口述 `32,000 lines of proof`；閱讀頁另加註 Leo de Moura 2026-05-06 NFM 簡報中的實際定理帶有輸入大小前提 `data.size < 1024 * 1024 * 1024`（嚴格小於 1 GiB），並非無條件涵蓋所有輸入（這個固定前提後來已移除，見「勿引用」）。
  2. Cedar 段落：閱讀頁特別指出 differential random testing 只能確立「在測過的輸入上 Rust 與 Lean 一致」，**不構成** Rust 實作對所有輸入皆符合模型的演繹證明。
  3. Strata 段落：逐字稿口頭將 Strata Core 派送至 Lean proof、SMT solvers、model checkers 並陳；閱讀頁主動對照 `strata-org/Strata` 的 `README.md` 與 `docs/Architecture.md`，明辨目前僅實作驗證條件生成＋SMT 介面，完整 Lean 證明與 model checker 整合、任意語言支援皆屬尚未完成的架構目標（Strata 之後的進展見回查表）。

## 講者與立場

Varun Pant 是 AWS 的工程與產品主管，在 Automated Reasoning Group 帶領形式化驗證相關團隊，並擔任華盛頓大學 2026 Lean Hackathon 評審（[官方講者頁](https://ai.engineer/speakers/varun-pant)）。他也是 NeurIPS 2026 workshop **VeriCodeGen** 競賽的共同主席（[workshop 官網](https://vericodegen.github.io/)）。（Carnegie Mellon University 背景、現居西雅圖與「軟體開發經理」職稱查不到公開出處，勿引用。）

**立場**：屬 AWS 自動推理陣營的布道型短講（10 分鐘導覽），順帶帶出自家生態的 **Kiro**、**Cedar**（Amazon Verified Permissions／AWS Verified Access）與開源專案 **Strata**。相較一般商業簡報，他沒有捏造自家效果百分比，也明確標註 Strata 是 work in progress；但因篇幅極短，對形式化驗證最現實的**證明維護成本、規格錯誤風險、工具不支援的語言特性**幾乎沒有展開，容易讓工程師低估導入門檻。

## 演講脈絡（依順序）

### 1. 問題定義：高產碼量下三種既有防線都給不出全輸入保證（0:01–0:51）

- coding agent 讓團隊每週產生數百到數千個 PR，驗證成為瓶頸：
  - **LLM-as-a-judge**：本質是機率判斷；
  - **測試**：只檢驗挑選出的部分輸入；
  - **人工 code review**：跟不上 agent 產出速度。
- 三者都無法證明程式碼「對所有可能輸入皆正確」；形式化驗證提供數學證明，只要通過檢查，性質就對所有符合前提的輸入成立。

### 2. 分工與流程：人管規格，機器管碼與證明（0:51–2:11）

- 以 **spec-driven development**（舉 AWS **Kiro** 為例）串接四步：
  1. 人直接用 Lean 寫形式規格，或寫自然語言需求交給 AI 自動形式化（autoformalize）；
  2. **驗證規格本身**——由人審查，或在具體輸入上測試規格是否真的表達原意。Pant 強調規格位處最上游，是「living, breathing artifact」；規格錯，後面證明出來的只是「正確實作了錯誤需求」；
  3. AI coding agent 依規格寫實作；
  4. 形式化驗證工具證明實作滿足規格。
- 核心分工：**「humans own the specification, and machines own the code and proof.」**

### 3. 認識 Lean 4：同語寫碼與證明、下棋式搜尋、小核心把關（2:11–4:28）

- **程式語言兼證明助理**：定義函式與寫定理用同一套語言，免去翻譯層；Lean 自身以 Lean 實作（高可擴展性），並配有一個**極小的受信任核心（small trusted kernel）**，證明可匯出交給獨立檢查器複驗。
- **範例（list reversal）**：在同一個 Lean 檔定義 `reverse`，並用定理證明對任意兩個串列 `A`、`B`，`reverse (A ++ B) = reverse B ++ reverse A`。
- **棋盤類比（tactics vs. kernel）**：把定理當成將死（checkmate）、把 tactics 當成走法。LLM／證明者像下棋一樣在搜尋樹上嘗試不同 tactic（投影片示例嘗試三個 tactic，最終由 `omega` 解開）、遇死路就回溯；**走法多複雜都不必信任生成器，最後全由小核心驗證**。
- **獨立檢查器**：示範對錯誤宣稱（反轉 `[1, 2, 3]` 不變）立即回報未解目標（unsolved goal）。核心開源且有 C++、Rust、Lean 等多語言獨立實作，並提及 Lean Kernel Arena（`arena.lean-lang.org`）。

### 4. 路線一：規格與實作全在 Lean——`lean-zip`（4:28–5:56）

- 舉開源專案 `lean-zip`：AI 花約一週將 C 壓縮函式庫 **zlib** 轉寫成 Lean（細節核對見下方回查表）。
- 流程示範：先從自然語言需求「解壓縮被壓縮的資料應還原原資料」生成帶 `sorry` 占位符的形式規格（強調此時務必人工核對規格），再由 AI 寫出 Lean 實作、拆出大量輔助引理（helper lemmas）子目標、用 tactics 逐一攻克並組裝成總定理，最後經獨立核心編譯通過。
- 投影片規模：**1,100 個定理、約 32,000 行證明**。

### 5. 路線二：生產碼留 Rust、功能規格寫 Lean——Cedar（5:56–6:59）

- 不必為了驗證重寫既有系統語言。AWS 開源授權政策語言 **Cedar**（用於 Amazon Verified Permissions 與 AWS Verified Access）把**可執行功能規格／模型寫在 Lean**，**生產碼維持 Rust**。
- 在 Lean 模型上證明關鍵安全性質，例如 **forbid trumps permit**（只要任一條 forbid 政策被滿足，請求必遭拒絕）。
- 兩者之間靠 **differential random testing（差異隨機測試）** 銜接：把同一批隨機產生的輸入同時餵給 Rust 生產碼與 Lean 模型比對輸出。Pant 稱**每晚跑約 1 億次差異隨機測試**，未達標不發版。

### 6. 路線三：直接對 Rust 做演繹驗證——Verus 與 Aeneas（6:59–8:26）

- 先區分兩種驗證引擎：
  - **互動式定理證明器（如 Lean）**：像棋盤，靠 tactics 搜尋與回溯；
  - **SMT Solver（如 Z3）**：像超強計算機，吃進邏輯公式直接回答可滿足（sat）或不可滿足（unsat）。
- **Verus（Rust＋Z3）**：在 Rust 程式碼旁以標註形式寫 `requires`（前置條件）與 `ensures`（後置條件），例如索引不越界、更新後元素等於 `t`。由驗證器靜態檢查並在執行期完全抹除（ghost code，零執行期開銷）。
- **Aeneas（Rust → Charon → Aeneas → Lean）**：從 Rust 的 MIR（mid-level intermediate representation）出發，透過 Charon 與 Aeneas 翻譯成純函式型的 Lean 程式，再套用前述 Lean 定理證明流程。

### 7. 路線四與起步建議：跨語言核心 Strata 與從關鍵碼切入（8:26–9:54）

- **Strata**（AWS 開源、work in progress）：走編譯器 IR 思路——各語言先建高階 dialect，再降階（lower）成用 Lean 寫的共用低階表示 **Strata Core**，再派送給不同驗證引擎（Lean 證明、SMT solver、model checker），讓分析能力可跨語言重用。
- **起步三步**：先在瀏覽器開 Lean（`live.lean-lang.org`），挑專案**最關鍵的一小段程式碼**寫清楚「什麼叫正確」（如往返不變量或拒絕規則），再讓 coding agent 實作、形式化工具證明——朝「不是 *probably* correct，而是 *provably* correct」前進。

## 可以搬到個人 Claude Code／Codex 工作流程的做法

演講四條路線成本差距極大。對個人或小團隊的日常開發，不能也不必全套照搬，但以下幾步可以低成本借用：

1. **先把「關鍵不變量」獨立寫成純規格，再讓 agent 動手**：只挑全專案出錯代價最高、邏輯封閉的小核心（權限判斷、計費／金額結算、狀態機轉移、序列化／編解碼），用白話＋反例先定死不變量（例如「任何 deny 規則命中時必回拒絕」「解碼(編碼(x)) == x」），先人工確認規格本身沒有漏洞或隱藏前提，再進實作。
2. **用「參考模型＋差異隨機測試」借用 Cedar 模式（不一定要會 Lean）**：把高複雜度、為效能優化的正式實作（例如帶快取、批次、索引的版本），配一個極簡、容易一眼看懂的**純函式參考實作**（同一語言即可），再用 Hypothesis／fast-check 隨機生幾萬組輸入對跑比對輸出。這拿到了 Cedar 路線最划算的「外部 oracle」，且零新語言學習成本。
3. **真的要試 Lean 4 時，把範圍鎖在單一演算法／狀態機模型，不直接驗證整個應用**：比照 Kiro 2026-11 自驗 harness 的做法（見回查表），讓 Claude Code／Codex 只把 1–3 個最容易出邊界條件的函式抽成精簡 Lean 4 模型，請它嘗試證明關鍵性質或產出反例（counterexample），再用單元測試把反例回打正式碼；不要一上來就試圖把整個 TypeScript／Python 服務搬進 Lean。
4. **若主語言是 Rust 且有核心資料結構，優先評估 Verus／Kani 而非 Aeneas**：Verus 的 `requires`／`ensures` 貼近既有 Rust 碼、靠 Z3 自動放電，比經 Charon→Aeneas 翻譯後手寫 Lean 歸納證明門檻低得多；但仍要有約數倍於實作行數的標註心理準備（見回查表）。
5. **把 Lean 的 `sorry` 檢查接進 CI 閘門**：只要 repo 裡有 Lean 證明檔，就把編譯檢查＋禁 `sorry`（或加獨立 checker）設成 CI 必過項，防止 agent 偷偷塞 `sorry` 或改弱定理敘述來「讓編譯變綠」。

**不能直接搬的部分與原因**：

- **全專案用 Lean 4 重寫（`lean-zip` 模式）**：壓縮演算法是少數規格極度乾淨（單一 RFC＋單一往返等式）、無外部 I/O 的純計算題，仍需 32,000 行證明；一般商業應用充滿 DB、網路、第三方 API 與變動需求，規格本身就會頻繁改寫，維護數萬行證明會拖垮開發節奏。
- **把 Strata 當成現成的跨語言驗證器**：Strata 仍在早期研發階段，多語言 dialect 與完整 Lean 證明／model checker 後端尚未完備，目前只適合追蹤或研究，不適合導入生產。
- **期望 Aeneas 驗證含並行或 `unsafe` 的 Rust 系統碼**：Aeneas 目前不直接支援執行期別名檢查與共享狀態並行（如 `RefCell`、`Mutex`、`Arc`）及複雜迭代器組合子，且緊耦合 Rust 內部 MIR，超出純安全、結構化所有權子集就會撞牆。
- **每晚跑 1 億次差異隨機測試**：Cedar 能做到，靠的是每晚 6 小時的算力，加上 AWS 團隊自建了能產出合法複雜政策的客製 generator，不是非 Lean 不可（這個數字發表時參考模型還是用 Dafny 寫的，見回查表）；個人專案照抄「純隨機輸入」只會大量撞在語法解析錯誤，根本進不到核心邏輯。

## 回查結果（2026-12-17）

| 演講說法 | 回查結果 | 依據 |
|---|---|---|
| Varun Pant 在 AWS 帶領形式化驗證與 AI 產品團隊 | **對得上**：為 AWS 工程與產品主管，主攻 Automated Reasoning、神經符號 AI 與形式化驗證，並任 NeurIPS 2026 workshop VeriCodeGen 的競賽共同主席 | [AI Engineer 講者頁](https://ai.engineer/speakers/varun-pant)、[VeriCodeGen 官網](https://vericodegen.github.io/) |
| Lean 4 有 C++、Rust、Lean 等獨立核心，可上 Arena 比對 | **對得上**：參考核心為 C++，另有 Rust 的 `nanoda`（`nanoda_lib`）、Lean 寫的 `lean4lean`（以及後續形式驗證版 `con-leche`／`con-ron`），由 Lean Kernel Arena（`arena.lean-lang.org`）並列驗證（**已被取代（2026-12-24）**：Lean 4.38（目前為候選版）起核心的歸納型別旗標與匯出格式改版，Arena 進行中的回合[只留支援新格式的 checker](https://github.com/leanprover/lean-kernel-arena/commit/38d34391)，`nanoda` 與 `lean4lean` 目前不在列，只見於 [2026-12](https://arena.lean-lang.org/round/2026-12/) 與更早的回合；要在 4.38 以後的專案用這兩者，先確認是否已支援）；新版 `lake check --paranoid` 亦支援多核心交叉檢查，[內建](https://github.com/leanprover/lean4/blob/master/src/lake/Lake/CLI/Help.lean) `con-leche` 與 `con-ron` | Lean Kernel Arena（`arena.lean-lang.org`）、`lean4lean` 與 `nanoda` 公開專案 |
| `lean-zip` 由 AI 花約一週將 C `zlib` 轉成 Lean，含 1,100 定理、約 32,000 行證明 | **數字與零 `sorry` 成立，但有兩項關鍵脈絡被簡化**：專案為 Lean FRO 的 Kim Morrison（`@kim-em`）維護的 [`kim-em/lean-zip`](https://github.com/kim-em/lean-zip)，確為鬆散監督下的 AI coding agent（含 Claude）在 git worktree 自主寫成，實作純 Lean DEFLATE／zlib（符 RFC 1951），`Zip/Spec/` 逾 1,100 定理、約 32k 行證明且 **CI 驗證零 `sorry`**、Silesia 基準效能亦具競爭力。但兩處需校準：① 它是依 RFC 實作並對標 zlib，非把 C 源碼機械直譯；② Leo de Moura NFM 2026 簡報顯示往返定理帶有 **`data.size < 1024 * 1024 * 1024`（嚴格小於 1 GiB）** 前提（**已被取代（2026-12-24）**：現行定理改以可調的解壓上限為前提，見「勿引用」）；③ 「約一週」為口述估計，README 只稱短開發窗口，未見精確工時與 token 帳單 | [`kim-em/lean-zip`](https://github.com/kim-em/lean-zip) README；[Leo de Moura NFM 2026 簡報](https://leodemoura.github.io/static/nfm2026/) |
| Cedar 規格寫在 Lean、生產碼在 Rust，每晚跑約 1 億次差異隨機測試（DRT）才發版 | **高度吻合，並補上前提與成本**：[`cedar-policy/cedar-spec`](https://github.com/cedar-policy/cedar-spec) 的 `cedar-lean`（約為 Rust 碼 1/10 規模）承載形式模型與安全證明，經 `cedar-drt` 與 Rust 生產碼對跑。Amazon Science 一手文章記載團隊每晚跑 **6 小時 DRT、量級約 1 億次測試**（演講未提但關鍵：為避開純隨機測不到核心邏輯，團隊專門打造了合法政策／資料／請求生成器）；此外早期 Cedar 模型曾先用 Dafny，後改以 Lean 4 為主力。**1 億次這個數字出自 2023-05，當時的模型是 Dafny**；改用 Lean 後的一手說法是「每晚數百萬筆」（[AWS 2024-04](https://aws.amazon.com/blogs/opensource/lean-into-verified-software-development/)）與「每個 fuzz target 跑 6 小時、多數產生數百萬筆」（下述論文），Lean 時期的 1 億次只有講者口述。各數字的計算口徑可能不同，不能據此說次數變少。〈How We Built Cedar〉論文（[arXiv:2407.01688](https://arxiv.org/abs/2407.01688)）稱此法為 Verification-Guided Development（VGD） | [Amazon Science: How we built Cedar](https://www.amazon.science/blog/how-we-built-cedar-with-automated-reasoning-and-differential-testing)、[`cedar-policy/cedar-spec`](https://github.com/cedar-policy/cedar-spec)、[arXiv:2407.01688](https://arxiv.org/abs/2407.01688) |
| Verus 用 Z3 靜態檢查 Rust 的 `requires`／`ensures` 並於執行期抹除 | **對得上，但演講略去證明負擔**：Verus 由 Microsoft Research、CMU、VMware Research 等共同開發。其 SOSP '24 主論文評估五類系統案例（分散式系統、OS page table、NUMA 並行資料結構複製、crash-safe 儲存、並行記憶體配置器，合計 6.1K 行實作配 31K 行證明），**proof-to-code 比例約 5:1**（雖低於傳統 Coq／Isabelle 的 10:1–20:1，但仍為實作碼的五倍工作量） | Verus SOSP '24 論文摘要（[*Verus: A Practical Foundation for Systems Verification*](https://www.microsoft.com/en-us/research/publication/verus-a-practical-foundation-for-systems-verification/)） |
| Aeneas 經 Rust MIR 翻成 Lean 再用定理證明器證明 | **機制對得上，但適用子集窄**：Charon 從 Rust MIR 抽取 LLBC，Aeneas 再以狀態傳遞翻成純函式 Lean／Coq／F*。一手研究與專案文件指出其限制：不支援執行期別名／共享並行（`RefCell`、`Mutex`、`Arc`）、複雜迭代器組合子難翻譯、且高度耦合 Rust 編譯器 MIR 變動 | Charon／Aeneas 論文（ICFP 等）與公開專案文件 |
| AWS Strata 可把任意語言降階到 Lean 寫的 Strata Core，再派送至 Lean／SMT／model checker | **目前僅 SMT 路徑落地，其餘為願景**：[`strata-org/Strata`](https://github.com/strata-org/Strata) 確以 Lean 4 實作，含 DDM、Laurel、Strata Core 等 IR 設計；但如閱讀頁所引 `docs/Architecture.md` 與 README 所載，**已實作的分析是驗證條件生成＋cvc5／Z3 SMT 介面**，完整 Lean 定理證明整合、model checker 與任意語言前端仍是進行中的架構目標。**已被取代（2026-12-24）**：SMT 仍是主要路徑，但另外兩條已有可試用的實作。model checker 有 CBMC 後端，[測試會核對 CBMC 的實際判定](https://github.com/strata-org/Strata/blob/main/StrataTest/Backends/CBMC/README.md)，但合約路線仍會被 CBMC 6.11 中止；Lean 方面，`strata verify --lean-directory` 可把求解器未決的條件[匯出成帶 `sorry` 的 Lean 定理檔](https://github.com/strata-org/Strata/blob/main/docs/LeanExport.md)，由人或其他工具補證，字串、實數與遞迴函式不支援。另有 Java、Rust、Python、Solidity 的獨立前端 repo，其中 [Java](https://github.com/strata-org/jverify) 版明說還不能用於生產、[Rust](https://github.com/strata-org/Strata-Rust) 版自稱實驗性（官方文件一手、未實測） | [`strata-org/Strata`](https://github.com/strata-org/Strata) README 與 `docs/Architecture.md`（後者尚未反映上述進展） |
| Kiro 與 AWS Automated Reasoning 在 agent 實務的實際落地 | **後續有自家實證案（非本場內容，作邊界補充）**：演講後不久，Kiro 團隊於 2026-11-02 發表〈Kiro proves properties of its own harness in Lean〉，用 Kiro CLI（Claude Opus）為自家 TS／Rust／Python harness 的 **26 個關鍵函式**建 Lean 模型並檢驗 **96 項候選性質**：證成 70 項、有界檢查 2 項、部分觀察 6 項、**推翻 18 項並在正式碼重現真實邊界 bug**（如中文字串位元組截斷超限、排程取消競態）。仍屬廠商自報，但清楚展示現實做法是「挑 26 個關鍵函式建模抓 bug」，不是全庫證明。AWS 作者 2026-12-21 的預印本 [KiroLean](https://arxiv.org/abs/2612.33911) 再把流程用在開源的 KiroCrew，回報 6 項發現，其中兩個案例的修正已合併；但證明只涵蓋模型、不涵蓋整個 patch，排程取消案例的 6 個模型反例也只重現 3 個，所以反例一定要回打正式碼（未經同儕審查、評估自家產品、沒有對等的測試基準） | [Kiro 官方部落格](https://kiro.dev/blog/harness-properties-in-lean/)（2026-11-02）、[arXiv:2612.33911](https://arxiv.org/abs/2612.33911) |

## 證據強度與限制

- **導覽型廠商演講，無對照實驗與 ROI 量測**：10 分鐘內串起四條路線，沒有任何「導入形式化驗證 vs. 傳統測試＋PBT」的抓 bug 率、人力小時或 token 成本對照數據。
- **案例挑選高度偏重「規格天生極簡」的領域**：`lean-zip`（單一 RFC 壓縮往返）與 Cedar（小型純函式授權 DSL）是形式化驗證最佔優勢的經典甜區，不可直接外推到 UI、CRUD、分散式業務流程或需求每週變動的產品碼。
- **規格錯誤與隱藏前提無法由 kernel 捕獲**：即便演講反覆提醒「先驗證規格」，實務上如 `lean-zip` 早期定理的 `< 1 GiB` 前提（現已改成可調上限）所示，形式定理常暗藏工程前提；一旦模型與真實執行環境（例如 FFI、系統呼叫、外部資料庫語意）脫節，kernel 通過也不代表生產系統不出錯。
- **四條路線的保證強度其實不在同一層級**：`lean-zip` 是實作與證明同體（但前提內）；Verus／Aeneas 是針對 Rust 碼的演繹驗證（受限語言子集與高 proof-to-code 負擔）；**Cedar 的 DRT 本質仍是抽樣測試**，只證明了 Lean 模型、並用每晚大量隨機比對提高對 Rust 實作的信心，並非全輸入演繹證明；Strata 的多引擎路線則尚未完工。把四者同歸「provably correct」容易模糊保證邊界。
- **隱藏成本未揭露**：`lean-zip` 沒有公布 AI 算力與人工審查成本；Verus 在 SOSP '24 仍有 ~5:1 的證明行數比；Cedar 的每晚 DRT 仰賴專人打造複雜輸入生成器與每晚 6 小時算力。AI 確實拉低了寫 proof script 的門檻，但規格維護、生成器開發與模型同步仍是長期負債。

## 與既有頁的關係與張力

- **與 [[Rajath-Kotyal-規格先驗再交給-agent]] 構成 AWS 自動推理的上下游拼圖**：兩場同出 AWS Automated Reasoning／Kiro 體系。Kotyal 管**寫碼前**——在把自然語言需求交給 agent 之前，用多次翻譯分群＋SMT solver 抓規格矛盾、缺口與歧義；Pant 管**寫碼後**——假設規格已確認，由 agent 產碼並以 Lean／Verus／Aeneas／Cedar DRT 驗證實作符合規格。兩人不約而同卡在同一個終極瓶頸：**沒有自動 oracle 能告訴你規格是否真的符合人的意圖**（Kotyal 更直言形式化用在 agent 上目前證據仍很薄）。
- **與 [[Lance-Martin-千個-agent-形式化費馬最後定理]] 共享 Lean 核心優勢，卻映照出工程應用的落差**：兩場都看中 Lean 4 小核心提供 100% 確定性驗收，讓 AI 怎麼探索搜尋樹都不會誤判通過。但 Martin 面對的是定理敘述固定、且事先給了 60 個敘述與 47 個既有引理的純數學題（仍耗掉約 60 億與推估 20 億 output tokens，且 9 月版 1,300 萬行不可讀）；Pant 想把同一套工具帶進日常工程，立刻撞上「業務程式多半不是 Lean、需求沒有固定定理、規格得人先驗證」三道牆，最後不得不折衷出 Cedar（差異測試）與「只挑最關鍵碼」的務實邊界。
- **把 [[用測試約束-AI-產碼]] 的「判準權威在外」軸推到極端**：該頁指出 AI 自寫自測會落入同義反覆、弱斷言與 reward hacking（ImpossibleBench 76%），核心判準在於 oracle 權威是否位於實作之外（[arXiv:2607.05031](https://arxiv.org/abs/2607.05031)）。Pant 的 Lean 證明把 L1（人擁有的規格）升級成不可被 agent 鑽漏洞的數學核心；而 Cedar 的 DRT 則為該頁的 **differential testing** 再補上一個具名的生產級大型案例（只是對標對象是形式模型而非舊版實作，且仍止於抽樣而非演繹等價）。該頁亦記 Thoughtworks Radar Vol.35（2026-11）在 *Human-in-the-loop theater* 條目將「形式模型」與 mutation、PBT 並列為引導 AI 系統的手段，惟屬顧問共識而非效果量測。
- **與 [[測試手段的優先序與成本]] 的投報率排序形成清晰分工**：該頁以「抓真 bug 能力 ÷ 建置維護成本」排序一般 Web 專案（型別／lint → 單元 → 整合 → E2E → mutation → PBT），形式化驗證根本不在預設清單內。Pant 的四條路線反而印證了該頁的成本曲線——連 AWS 自己也不是全系統證明，而是把極少數高風險核心（授權引擎、壓縮解碼、26 個 harness 函式）抽出來做形式建模，其餘仍交回傳統測試與差異測試。
- **與 [[AI-產碼加速下的-review-瓶頸]] 及 [[Lauren-Tan-把糾正寫進程式庫]] 的定位對照**：Pant 開場敘事（agent 產大量 PR、人工 review 跟不上）呼應 DORA 的 verification tax 機制，解法橫跨路線 B（機械驗證）與路線 C（約束前移）；但前者提醒若下游部署批次已有積壓，加快驗證未必解到真正瓶頸。Tan 則在信任倒金字塔把形式化驗證（TLA+、Lean）放在**第 3 層（實驗中、非銀彈）**，明確排在「程式庫 API 設計」與「lint／型別／測試」之後——提醒工程師別跳過內圈基本功，直接指望 Lean 救場。

## 勿引用

- **「Varun Pant 提出一種叫 Back-Driven Development 的方法論」**：這是機器逐字稿把 `spec-driven development` 誤辨為 `back driven development` 的 ASR 錯誤，演講與閱讀頁談的都是 spec-driven development，勿沿用外部二手摘要的錯詞。
- **「`lean-zip` 證明了壓縮解壓縮對所有任意大小的資料無條件成立」**：實際 Lean 定理帶有輸入大小前提 `data.size < 1024 * 1024 * 1024`（嚴格小於 1 GiB）；且它是 AI 依 RFC 1951 實作純 Lean DEFLATE／zlib 並對標測試，非無條件將整份 C `zlib` 源碼逐行機械轉譯。**已被取代（2026-12-24）**：固定的 1 GiB 前提已於 2026-06 [移除](https://github.com/kim-em/lean-zip/commit/751c9d60)，[現行定理](https://github.com/kim-em/lean-zip/blob/master/Zip/Spec/ZlibCorrect.lean)只要求 `data.size ≤ maxOutputSize`；這個解壓上限由呼叫端設定（預設 1 GiB），設得夠大就能涵蓋任意大小的輸入。引用時仍要帶上兩個條件：輸入不得超過所設上限；[README](https://github.com/kim-em/lean-zip) 列明四個 C 小原語與 Lean runtime 是未經證明、直接信任的部分（依定理原始碼與 README，未自行編譯）。
- **「Cedar 的 Rust 生產程式碼已由 Lean 4 數學證明完全正確」**：Lean 4 證明的是 Cedar 的**形式模型**的性質；Rust 生產碼與 Lean 模型之間靠的是每晚的**差異隨機測試（DRT）**（講者口述約 1 億次，數字出處見回查表），屬於高密度抽樣比對，不是 Rust 碼的演繹證明。
- **「AWS Strata 已經能把任意程式語言轉進 Lean 做定理證明與 model checking」**：依 `strata-org/Strata` 官方架構文件，目前已實作的是驗證條件生成與 SMT solver（cvc5／Z3）介面；多語言全面支援、Lean 定理證明與 model checker 後端皆屬開發中的架構目標，不可講成已上線能力。**已被取代（2026-12-24）**：CBMC 後端與 Lean 定理匯出已可試用（見回查表），但各有不支援的範圍，專案也仍標示開發中，「任意語言」與「完整支援」依然不可引用。
- **「導入 Lean 4 形式化驗證已被證實比測試更具成本效益」**：本場演講與相關官方部落格均無對照實驗或總成本比較；Verus SOSP '24 仍有約 5:1 的證明對程式碼行數比，`lean-zip` 亦需 32,000 行證明，僅在極高關鍵度、規格封閉的核心上具合理性。
