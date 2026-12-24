---
title: 平行 agent 產出的合併與 review
description: 多個 coding agent 平行產出後的整合面：衝突率實證、切分與合併順序、LLM 解衝突與 best-of-N 的上限、人工 review 變薄
created: 2026-09-16
updated: 2026-12-24
verified: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
  - evaluation
---

本頁承接 [[平行跑多個-coding-agent-的工具選型]] 的結論「平行的瓶頸在 review 與合併」，回答下一個問題：**多個 agent 各自在 git worktree 分支上做完之後，產出怎麼合回主線、人怎麼 review**。

證據來源與強度：

- **deep-research 3 票對抗驗證**（2026-09-15～16），本輪通過的主張全數 3-0、無否決。
- **主 agent 回查**：各論文的標題、發表狀態與摘要數字，已從 arXiv 摘要頁逐篇核對。同儕審查的只有 AgenticFlict（AIware 2026）、2605.02273（EASE 2026）、2605.22534（MSR 2026），其餘為 preprint。**已被取代（2026-10-13）**：R2E-Gym 已刊於 COLM 2025（[COLM 2025 官方接受名單](https://colmweb.org/2025/AcceptedPapers.html)＋[GitHub repo](https://github.com/R2E-Gym/R2E-Gym) About 標記「[COLM 2025]」；發表版標題為〈R2E-Gym: Procedural Environment Generation and Hybrid Verifiers for Scaling Open-Weights SWE Agents〉，arXiv 摘要頁未標 venue 故先前回查漏掉）。同儕審查者應為四篇：AgenticFlict（AIware 2026）、2605.02273（EASE 2026）、2605.22534（MSR 2026）、R2E-Gym（COLM 2025）；其餘仍為 preprint。證據強度：官方接受名單與官方 repo 兩個一手來源互證；未核對 COLM 發表版數字是否與本頁引用的 arXiv v1 一致。**已被取代（2026-12-24）**：上述四篇之外，Merge-Bench 已刊於 ICPR 2026 論文集（[作者出版頁](https://homes.cs.washington.edu/~mernst/pubs/merge-bench-icpr2026-abstract.html)）、Co-Coder 已列 [NeurIPS 2026 poster](https://neurips.cc/virtual/2026/poster/148594)，兩篇的 arXiv 頁都沒標發表場地。2607.04697、2607.27674、2607.01904、CodeMonkeys 仍查不到發表場地，視為 preprint。
- **適用落差**：衝突率與 review 研究的對象都是 **GitHub 公開 PR**，不是本機平行 worktree。套到本機流程屬推論，下文不再逐句重複。
- **時效**：LLM 解衝突與 best-of-N 的絕對數字多來自 2025 世代模型（SWE-Git-Bench 用的是 2026-04 的模型），會隨模型進步過期。可以沿用的是結構性結論：挑選與驗證是瓶頸、文字合併不保證語意正確。

## 一、衝突有多常見

- **agent PR 約四分之一以上會有文字衝突**：[AgenticFlict](https://arxiv.org/abs/2604.03551)（AIware 2026 接受，ACM DOI `10.1145/3805760.3814923`）收集 142K+ 個 agent PR，其中 107K+ 個跑完確定性合併模擬，29K+ 個有衝突，衝突率 **27.67%**，各 agent 之間差異明顯。強度：同儕審查的資料集論文，但只算文字衝突，而且是重新模擬合併，不是開發者實際遇到的衝突。
- **跨 agent 撞車的機率約是同 agent 的兩倍**：[2607.04697](https://arxiv.org/abs/2607.04697)（preprint）使用 AIDev-pop 資料集（33,596 個 PR）。只算時間真正重疊時，40.2% 的 repo 有同時活躍的 agent PR 對。這些 PR 對當中，同一 agent 產出的衝突率約 **19.8%**，不同 agent 之間約 **41.7%**，兩者的 95% 信賴區間不重疊。強度：跨 agent 的 PR 對只有 115 對，樣本小。
- **worktree 只隔離檔案系統，擋不住語意衝突**：例如 A 分支改了函式名，B 分支新增呼叫舊名的地方。兩支各自都綠，合併時也沒有文字衝突，合併後卻會壞。這是 git 逐行合併的基本行為，也就是傳統的 semantic merge conflict，不依賴來源（[Grass 部落格](https://codeongrass.com/blog/parallel-worktrees-conflict-prediction/)，廠商文）的可信度。**推論**：合併後要重跑涵蓋整合邊界的測試，衝突率數字只是下限。
  - 實測：[2609.25396](https://arxiv.org/abs/2609.25396) 刻意讓 agent 呼叫的 Django helper 同時被另一份 patch 改名、加必填參數或改回傳型別，108 次中有 105 次（97%）是文字合併乾淨、測試卻壞掉；事先給 agent 一則「對方改了什麼」的說明，可救回 82%。所以某支分支改了共用介面，就該把變更摘要告訴其他還在跑的 agent。
  - 97% 不是實務發生率：同一篇拿 417 組已合併的 Django PR 對跑 834 次，只有 1 次出現這種干擾。強度：6 頁 workshop 論文（EXPRESS 2026），只測 Django；構造任務中改介面的那一方是腳本，說明訊息也由基準程式產生，不是 agent 自己寫的。

對本機流程的意涵（推論）：Claude Code、Codex、agy 混用正好落在「跨 agent」那一格。兩個 agent 要碰同一片程式碼時，比讓同一個 agent 開兩支更容易撞。

## 二、事前：切分降低衝突

- **依依賴結構切分**：[Co-Coder](https://arxiv.org/abs/2606.00953)（NeurIPS 2026 poster，數字為作者自評）把多 agent 編排當成圖分割問題。做法是用靜態分析建依賴圖、把 hub 檔案單獨處理、以 community detection 分群，再依依賴關係排程。在 28 個任務上，通過率最多提升 14.0%、wall-clock 最多加速 2.10 倍、API 成本最多降 35%，比較對象包含 Claude Code agent teams。強度：數字都是「最多」，提升最大的是依賴最密的專案；提升來自整套系統，不單是切分。**已被取代（2026-12-24）**：以上做法與數字出自 arXiv v1，[NeurIPS 2026 發表版摘要](https://neurips.cc/virtual/2026/poster/148594)改用兩個 base model，同樣 28 個任務，相對循序版最多加速 3.13 倍、成本最多降 42%；相對 Claude Code agent teams，通過率高 9.8%～17.8%、最多快 1.41 倍、成本最多低 22%。依賴圖的來源也從靜態分析改成程式架構設計。引用時要註明版本（強度：會議官方頁摘要，未讀發表版全文）。
- **經驗法則**（[Zylos](https://zylos.ai/research/2026-05-21-stacked-prs-ai-agent-collaboration/) 廠商研究部落格，無數據，屬從業者慣例而非實證）：
  - 先定好檔案歸屬；
  - 會碰同一批檔案的任務**依序做、不平行做**；
  - 每個 stack 層保持小而自成一體（約 200 行、只做一件事）。

這與舊頁 HN 串的「任務原子化、盡快合併，掛著的 worktree 太多會變惡夢」、kevinsync「很少讓 Claude 與 Codex 做真正不同的任務」方向一致（見 [[平行跑多個-coding-agent-的工具選型]]），也呼應 [[Context-優先與多-agent-的適用邊界]]：互相依賴的改動不適合平行。

## 三、合併：順序、預測與工具

**衝突預測**（單一廠商部落格 Grass，無數據，**做法可抄但效果未證**）：

- 比對各分支相對共同 base 的變更檔案（`git diff --name-only base...branch`）。檔案重疊只當黃燈，hunk 或 symbol 重疊才是強訊號；原文也沒證明後者較準。
- 時機是開 draft PR、每次 push、merge queue 失敗時。
- 有重疊時**指定先合一支，另一支 rebase 後重跑相關測試**。
- 警告分 low、medium、high 標籤，不一律擋下。長壽的 agent 分支要常 rebase。

**stacked PR 工具**（功能描述，verifier 已回查 [Graphite merge queue](https://graphite.com/docs/graphite-merge-queue) 與 GitHub stacked PR 官方文件；**不是成效證據**）：

- Graphite 的 stack-aware merge queue 可以把整個 stack 平行批次驗證。
- stack 部分合併後，Graphite 會自動 rebase 上層分支。
- `gh stack sync` 會串接 rebase 剩下的分支，並以 `--force-with-lease` 推送。
- GitHub 原生 stacked PR 已於 [2026-10-06 正式推出](https://github.blog/changelog/2026-10-06-stacked-pull-requests-generally-available)，github.com 各方案都能用：整個 stack 以單一 merge group 進出 merge queue，內容沒變時按網頁的 **Rebase stack** 會保留既有核准。所以要讓 stack 一起進 merge queue，不一定要另買 Graphite；Graphite 文件自稱「唯一 stack-aware 的 merge queue」，與 [GitHub 官方文件](https://docs.github.com/en/pull-requests/reference/stacked-pull-requests)不符（官方文件一手，未實測）。
- `gh stack` 自 [v0.2.0](https://github.com/github/gh-stack/releases/tag/v0.2.0) 起支援 git worktree：分支散在不同 worktree 的 stack 可以直接 rebase、sync，不必先集中到一個目錄，需 Git 2.36 以上（官方 release 說明，未實測）。
- 已知問題（查核日 2026-10-13）：[#354](https://github.com/github/gh-stack/issues/354)（`gh stack sync` 每次 rebase 會破壞 PR review 歷史，仍開啟）、[#380](https://github.com/github/gh-stack/issues/380)（`gh stack push` fetch-then-lease 會讓 `--force-with-lease` 失效、無聲丟棄只存在遠端的 commit，仍開啟）。原列的 #118（推送失敗）已於 2026-06-15 由 [PR #124](https://github.com/github/gh-stack/pull/124) 修復並關閉，勿再引為現存問題。證據強度：GitHub issue／PR 原頁一手，未實測修復後行為。
  - 2026-12-24 時 #354、#380 仍開啟，而且 #380 不只影響 `push`。有人 rebase 並 force-push 過同一個 stack 時，你的本機分支是分岔而非落後，此時 `gh stack sync`（遇到 trunk 也已前進、需要 rebase 時）、或先 `gh stack rebase` 再 `push`，都會無聲蓋掉對方的 commit；[使用者回報](https://github.com/github/gh-stack/issues/380)在 v0.3.0 仍可重現，該版改成 atomic push 沒有解決。
  - 因此（推論）同一個 stack 只讓一個人或一個 agent 推送；非得共用時，推送前先自行比對遠端有沒有本機缺少的 commit。強度：留言者不是專案成員，但附了重現腳本，`main` 分支原始碼也仍以剛 fetch 的 tracking ref 當 lease；未在本機重現。

**讓 LLM 自動解衝突：約五到六成與開發者一致，不能免驗**：

- [Merge-Bench](https://arxiv.org/abs/2605.25890)（ICPR 2026；數字取自 arXiv 版）Java 結果：
  - Gemini 2.5 Pro 正規化後一致 62.5%（逐字 54.7%）；
  - Claude Opus 4 為 51.2%（逐字 44.4%，另有 21.2% 未解）。
  - 限制：zero-shot、一次一個 hunk、不給工具與測試；排除超過 20 行或 512 token 的 hunk；作者自承整體表現可能被高估。
- [2607.27674](https://arxiv.org/abs/2607.27674)（preprint，單一作者，只測 Java）：generate-validate-retry agent 跑 ConflictBench，約 55% 與開發者一致，比 AutoMerge 的 36.7% 高。但領先主要來自覆蓋率（傳統工具常直接放棄），不是單題準確率。另外，它的 LLM judge 會放行未通過結構檢查的結果。
- [SWE-Git-Bench](https://neurips.cc/virtual/2026/poster/139812)（NeurIPS 2026）用真實 merge 測 2026-04 的 36 個 LLM 端點，整檔與維護者版本完全一致的比例最高只有 26.5%。人工檢查 80 份「相似度 0.99 以上但不完全一致」的輸出，40 份判為可能不安全，所以**看起來幾乎一樣的解法也不能靠肉眼放行**。強度：只讀到會議官方頁摘要；整檔一致比 Merge-Bench 的逐 hunk 指標嚴格，兩者數字不能直接比。
- **讀法**：「與開發者一致」是正確性的**下限**，不一致不等於錯，開發者自己也可能解錯，所以**不可**讀成「四到六成是錯的」。這幾篇都不是 agent 在 worktree 內能跑測試、讀 repo 時自己解衝突的情境，那種情境的成效目前沒有實證。
- **實務上多半還是人在解**：[SBES 2026 的一篇研究](https://sol.sbc.org.br/index.php/sbes/article/view/47182)看 12,299 個 AI PR 裡 14,960 個有衝突的 merge commit，96.1% 的作者是人類，各家 agent 的自解率相差近 60 倍。強度：只讀到摘要；它量的是誰來解，不是解得對不對，而且五家 agent 中有兩家的樣本八成以上來自單一 repo。

## 四、review：人工變薄是觀測到的事實

- **產量與 reviewer 的剪刀差**：[2607.01904〈AI Writes Faster Than Humans Can Review〉](https://arxiv.org/abs/2607.01904)（preprint，單一企業觀察研究，因果推論有限）追蹤一家中型企業的「2x」要求，涵蓋 802 名開發者、196,212 件 PR：
  - 人均吞吐量到 2026-04 達基準的 2.09 倍（摘要已不載此數字，見 [v4 內文 IV-A](https://arxiv.org/html/2607.01904v4)，是估計樣本 564 人的平均每位活躍開發者 PR 數，21.2 到 44.3；作者註明它高於個人內估計，因為含全組織的時間趨勢）。摘要改述：第十個月才達標，個人開始使用 AI 時約 +12%，之後隨累積使用繼續上升；確切效果大小因無隨機分派而不確定。
  - **2.09 倍不能全算 AI 的功勞**：扣掉全公司同月一起上升的部分，個人內增益約 1.5 倍；作者說 AI 的效果介於約 1.5 到 2.09 倍，資料無法再縮小範圍。這家公司積極導入 AI、工具預算無上限，作者自認估計值較適合當上限，不是業界平均。
  - 以下數字見 [v4 內文 IV-C](https://arxiv.org/html/2607.01904v4)：PR 量增 3.1 倍，reviewer 只增 1.5 倍，每位 reviewer 的負荷約翻倍。
  - 缺口主要由 AI review 吸收：有人工 review 的 PR 從 89% 降到 68%，有 AI review 的從約 19% 升到約 84%。
  - 人工 review 也變薄：有人類實質留言的 PR 從約 39% 降到約 21%；無留言核准占 PR 的比例維持約 50%，但中位 reviewer 每月的無留言核准件數約翻倍，寫留言的 review 則持平在每月約 3 件。也就是多出來的負荷大多變成不留言放行。
  - 論文另指出 merge 率與 revert 率大致穩定，所以 review 變薄**沒有**反映在這些粗略品質指標上。
- **公開 GitHub 的 agent PR 常沒有實質人工 review**（同儕審查兩篇）：
  - [2605.02273](https://arxiv.org/abs/2605.02273)（EASE 2026）：約 61.38% 的 agent PR 沒有任何 review 紀錄；在同時有人類 PR 的 repo 降到 28.92%。agent PR 的 review 留言 71.58% 由 agent 寫。人類 review agent PR 時，25.92% 的留言是在對 agent 下指令，不是獨立評估（人類 PR 只有 1.63%）。
  - [2605.22534](https://arxiv.org/abs/2605.22534)（MSR 2026）：已合併的 agent PR 抽樣 364 件，只有 15.4% 需要 reviewer 明確介入。
  - 限制：「沒有紀錄」不等於沒人看過；下指令由 regex 分類（`@coderabbit review` 也算）；抽樣以 Codex 為主（167 件），Claude Code 只有 8 件。

這組觀測把 [[AI-產碼加速下的-review-瓶頸]] 的「認知說瓶頸在 review」補上一個具體機制：**瓶頸沒有被解掉，而是被 AI review 接手、人工 review 退化成放行**。它也是 [[Agent-維護知識庫的已知失效模式]] 所記 automation bias 在程式碼 review 上的實地樣本（推論，兩篇研究都沒有量測品質後果）。

**但「人工 review 變薄是 agent 造成的」有爭議**：[ESEM 2026 的一篇研究](https://doi.org/10.4230/LIPIcs.ESEM.2026.67)追蹤 103 個 repo 的 669 名開發者，出現 agent PR 後 review 確實變快、留言變少、核准率從 0.333 升到 0.441；但沒有 agent 活動的對照 repo（228 名開發者）也有同樣走向，扣掉後四個 review 指標都不顯著，作者認為這是整體生態的趨勢。所以對策應放在改善 review 流程與產能，不能指望限制 agent 就讓 review 變嚴。強度：同儕審查（Emerging Results 類論文），數字取自論文內文；對象是開源 repo、觀察窗只有 7 個月，與上面的企業情境不同，不能直接推翻企業數字。

## 五、best-of-N：產生容易，挑選才難

同一任務讓多個 agent 平行做再挑最好的，瓶頸在挑選：

- [CodeMonkeys](https://arxiv.org/abs/2501.14723)（preprint）在 SWE-bench Verified 上：
  - 候選中至少一個正確的比例是 69.8%，隨機挑約 45.8%。
  - 用「模型自產測試投票＋專做挑選的多輪 trajectory」得到 57.4%，整個 benchmark 總成本約 2,300 美元。
  - 約補回隨機與理想挑選之間**一半**的差距。
- [R2E-Gym](https://arxiv.org/abs/2504.07164)（COLM 2025；頁面引用數字取自 arXiv v1）26 次 rollout：
  - 任一候選正確的上限有 64.4%。
  - 只用跑測試、或只用 LLM 評分的 verifier 都停在約 43%（43.7%、42.8%）。
  - **兩者混合**（先用 LLM 分數取前幾名，再加測試分數）可達 51%。
  - 限制：測試由 agent 自產；LLM 評分用的是微調過的 verifier，不是通用 judge；只測單一 32B 模型。

**推論到人工挑選本機多份產出**：不要只看「測試綠了」，也不要只憑讀 diff 的印象，兩種訊號要疊用。先用測試過濾，再比 diff，順序合理但**沒有實證**。這與 [[AI-自主工作流的實證檢驗]]「agent 自驗不可信」一致：單一訊號的 verifier 天花板很低。

## 對本機流程的可行做法（綜合，非實證）

以下由上面各節組合而成，屬推論，每條的強度回看對應節：

1. **派工前**先劃檔案歸屬，碰同一批檔案的任務排成依序，不要平行。跨 agent（Claude 對 Codex）的任務更要分開（第一、二節）。執行中若有一支改了共用介面，把變更摘要貼給其他還在跑的 agent（第一節）。
2. **合併前**用 `git diff --name-only` 比對各分支重疊，有重疊就指定先合哪支（第三節）。
3. **合併後**另一支 rebase 並重跑整合邊界測試，因為沒有文字衝突不代表沒壞（第一節）。
4. LLM 或 agent 解出的衝突**一律跑測試再收**，不當成已解決（第三節）。
5. AI review 可以當第一關，但要留意人工 review 可能只剩放行（第四節；是否由 agent 造成有爭議）。跨模型互審的方向性見 [[Multica-與-agent-看板的用法與適用邊界]]（單篇小樣本），審一次與審兩次怎麼配見「未解問題」第二條。
6. best-of-N 挑選疊用測試與閱讀兩種訊號（第五節）。

## 勿引用與強度警示

- **本輪沒有否決主張**，但研究問題第 (4) 項（Simon Willison、HN、Claude Squad、Conductor 作者的第一手經驗）與「agent 自我 review、跨模型互審、CI gate 先擋的成效」**零條通過驗證**。這些面向的空白是「未查到」，不是「已排除」（其中跨模型互審後來有了初步實證，見「未解問題」第二條）。第一手經驗改看 [[平行跑多個-coding-agent-的工具選型]] 由主 agent 核對過的那一節。
- Emdash「把 diff review、PR、CI checks、merge 集中在同一介面」只是 [README](https://github.com/generalaction/emdash) 自述，沒有成效證據。（2026-11-30 補：README 現把這個桌面 app 稱為 Emdash Classic，功能自述仍在。）
- 「stack 每層約 200 行」「hunk 或 symbol 重疊比檔案重疊準」都是廠商部落格的經驗值，不可當數據引用。

## 未解問題

- agent 在 worktree 內能跑測試、讀 repo 時自己解衝突，成效比 zero-shot 逐 hunk 的 benchmark 高多少？
- agent 自我 review、跨模型互審，能不能實際降低缺陷或人工負擔？企業研究只量到 AI review 的覆蓋率，沒量品質。
  - 目前只有抓錯能力的初步實證：[2610.01471](https://arxiv.org/abs/2610.01471) 在 30 份產物植入 150 個錯誤，最強的跨模型 reviewer 與「同模型但新開 session」的 F1 沒有顯著差異。同樣審兩次，兩種各審一次抓到 56.7%，同模型審兩次只有 42.7%；但前者沒有顯著勝過兩次都用最強的跨模型 reviewer，所以分不清是模型不同還是模型較強的功勞。
  - 可據此決定（推論）：只審一次時，不必為了抓錯特地換模型；能審兩次再搭一個同等級的不同模型。同一篇裡，新開 session 只比在原 session 自審高 1.5 個百分點（F1 28.6 對 27.1，校正後不顯著），不能拿來證明乾淨 session 有效。強度：單一作者 preprint，錯誤是人工植入，產物不全是程式碼且都由同一個模型產生。
  - 只有 AI 審、沒有人審的 agent PR，合併率也明顯低於只有人審的，數字與限制見 [[AI-產碼加速下的-review-瓶頸]]。
- 本機平行 worktree 的衝突率與切分效果，和 GitHub 公開 PR 資料有沒有差異？
- 人工比較 best-of-N 多份產出時，實務上怎麼分批排序最有效？缺從業者一手紀錄。

## 交叉引用

- 上游：[[平行跑多個-coding-agent-的工具選型]]。該頁選工具並給出「瓶頸在 review 與合併」的判斷，本頁接手這個瓶頸本身。
- review 地景：[[AI-產碼加速下的-review-瓶頸]]。該頁是單 agent 下的四條約束路線，本頁第四節的企業研究是它「認知與觀測互斥」的新觀測。
- 驗證路線：[[用測試約束-AI-產碼]]。第一節「合併後重跑整合測試」與第五節「測試是挑選訊號之一」都依賴測試本身可信，這正是該頁處理的問題。
- 適用邊界：[[Context-優先與多-agent-的適用邊界]]。第二節「互相依賴的任務依序做」是它在合併層的落地。
- 互審方向性：[[Multica-與-agent-看板的用法與適用邊界]]。
- 監督段：[[多-agent-的人類監督與介入]]。產出進到本頁之前、執行中途人怎麼盯與介入；該頁「批次事後審」的做法把壓力推向本頁處理的 review 瓶頸。

## AI Engineer 2026 相關演講

以下逐場深讀頁引用本頁作為脈絡或對照（2026-11-19 批次 ingest），跨場比較見 [[AI-Engineer-演講精華-AI-工作流程]]：[[Patrick-Debois-多人多-agent-同時合進同一-main]]、[[Prasanna-Sankar-雲端-agent-的瓶頸一路移到開工]]、[[Joey-Wang-agent-量放大後壞掉的周邊系統]]、[[Ryan-Carson-一個-manager-session-帶-20-個-builder]]。
