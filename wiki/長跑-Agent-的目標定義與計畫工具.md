---
title: 長跑 Agent 的目標定義與計畫工具
description: 讓自主迭代 agent 持續推進而不走偏的目標檔機制（分層、驗收判準、停止條件、防漂移措辭），以及 SDD 工具的選擇判準與實測坑
created: 2026-07-30
updated: 2026-12-24
verified: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - coding-agent
  - agent-framework
---

# 長跑 Agent 的目標定義與計畫工具

「怎麼給長跑／自主迭代型 coding agent 定目標，讓它能持續推進又不走歪」的兩個層面：**機制層**（目標檔怎麼寫，有哪些可直接抄的措辭）與**工具層**（該選哪個、有哪些坑）。

與 [[AI-自主工作流的實證檢驗]] 的分工：該頁記錄「這些做法有多少效果證據」（答案是幾乎沒有，反面證據紮實得多），本頁記錄「**具體怎麼寫**」與「**現在該裝哪個**」。該頁的核心警告在本頁全部成立，採用前請先讀。

重點：

- **這些機制都沒有效果實證**，只能當工具慣例抄用。
- **可直接抄的機制**：機器可檢的停止條件、結構化的驗收判準、不會把 session 卡死的完工 gate、把計分腳本標成不可編輯。
- **最大的單點失效是尺規隔離**：測試與計分腳本跟被改的程式碼放在同一個 repo 時，各家都只有宣告、沒有強制機制（見〈開放問題〉）。
- 知名實踐者對「要不要讓 agent 無人值守」沒有共識，見〈具名實踐者怎麼讓 agent 一直跑〉。

強度：機制層來自 2026-07-30 的 deep-research，各節的主要機制除另註外都以 3-0 通過對抗式查證（〈閉環〉一節為 2-1，〈完工判定外部化〉強度中等）；工具採用度以 GitHub API 直查。

## 最重要的前提：沒有一條是效果實證

通過查證的 14 條主張**沒有任何一條**是「這個機制有效」。全部是對一手 artifact（範本檔、prompt 檔、shell／TypeScript 原始碼、官方文件）內容的**描述性**核實——即「某工具規定了什麼」，不是「這樣規定能減少 drift」。引用時一律標「工具慣例／單一作者或單一廠商設計主張」。

樣本另有偏斜：憲法檔與 Complexity Tracking 兩個機制**只有 spec-kit 一個來源**，不足以支撐跨生態通則。

## 機制層：可直接抄的措辭

### 目標要分層落盤（廠商設計主張）

spec-kit 與 Kiro 是彼此獨立的生態，結構同構：

| 層 | 內容 | 前例 |
|---|---|---|
| 憲法／原則 | 不可協商的長期規則 | spec-kit `.specify/memory/constitution.md`（九條，Articles IV–VI 由各專案自定） |
| 需求／規格 | what ＋驗收判準（**權威定義在此層**） | `spec.md`／Kiro `requirements.md`、`bugfix.md` |
| 設計／計畫 | how，且「grounded by the constitution」 | `plan.md`／`design.md` |
| 任務 | 離散可追蹤項，獨立者標 `[P]` 可平行 | `tasks.md` |

**抄用注意**：寫成「三個固定分層」而非固定檔名——spec-kit 的指令與主流程敘述會隨版本調整，Kiro 第一層檔名隨模式變。

⚠️ **多一層文件就是多一個漂移源**：spec-kit 社群把三份 artifact 描述為**會互相分歧的 peers**（artifact drift）。截至 2026-12-24，核心指令只補了一半：

- **程式落後規格**：`/speckit.converge`（[2026-06-17 加入](https://github.com/github/spec-kit/pull/3001)）比對程式碼與 spec／plan／tasks，把缺口追加成 `tasks.md` 的新任務，不改寫規格。
- **三份文件不一致**：`/speckit.analyze` 只報告，不修。
- **程式超前、規格過時**：[官方文件](https://github.github.io/spec-kit/how-to/evolving-specs.html)明說核心沒有自動調和的指令，要手改或裝社群擴充（`/speckit.reconcile`，issue #1063 經 PR #1844 落地；constitution-aware 的最終 gate #1323 接續 PR #1925）。維護者也[拒絕把調和納入核心](https://github.com/github/spec-kit/issues/4940)（2026-10-13 以 not planned 關閉）。原寫 #1063 與 #1323 仍在「提議」、屬 spec-kit 生態「自承缺實作」，**已被取代（2026-09-17）**：兩張 issue 已於 2026-03-19 以 completed 關閉，不宜再這樣引用。

（強度：官方文件與 repo 一手，檢查準不準未實測。）

### 驗收判準用結構化記法 ＋ 機器可掃描的未決標記

Kiro 的 EARS 記法，自述目的是「Unambiguous and testable / Easy to translate into test cases」：

```
WHEN [condition] THE SYSTEM SHALL [behavior]
```

spec-kit 則用固定字串逼出未知，不讓 agent 靜默臆測補齊：

```
System MUST authenticate users via [NEEDS CLARIFICATION: auth method not specified - email/password, SSO, OAuth?]
```

並把「No [NEEDS CLARIFICATION] markers remain」當 checklist gate。

⚠️ **此機制的執行面已被觀察到失效**：有使用者回報 checklist 勾了「無殘留標記」但 `spec.md` 正文標記仍在——**假完工**。

精確措辭：驗收判準的**權威定義**放需求層、實作計畫另檔並回連，**不可**寫成「測試內容完全不出現在 design/tasks」（Kiro `design.md` 含 Testing strategy、spec-kit `tasks.md` 亦帶 per-task acceptance criteria）。

### 停止條件寫成機器可檢的式子（單一作者慣例）

goal-md 範本逐字要求「List concrete, machine-checkable conditions — **not vibes**」，五類形式：

```
Stop and report when ANY of:
- score >= 90                                    # 分數閾值
- 5 consecutive iterations with no improvement   # 無進展偵測
- [max iterations] iterations completed          # 迭代上限
- [external dependency] becomes unavailable      # 外部依賴失效
- test suite takes > 60s                         # 成本／延遲天花板
```

前提是先選運作模式，模式決定要不要寫這節：`Converge`（達標即停）／`Continuous`（跑到人類中斷）／`Supervised`（在關卡暫停等核可）。

具體上限的前例：Ralph（`snarktank/ralph`）`MAX_ITERATIONS=10`、Pi auto-continue 上限 3、goal-md 建議 N=5。**這些預設值來源皆未說明依據**，別當調校過的數字引用。

### 完工判定外部化，但必須同時防卡死

**正面**：Ralph 全 story `passes: true` 才輸出 `<promise>COMPLETE</promise>`，外層 shell `grep` 到才 break。⚠️ 此條**未通過查證**——sentinel 仍由 agent 自己吐，只是把判定搬到外層，**不等於獨立驗證**。

**更值得抄的是反面**：planning-with-files 的 Stop gate 刻意設計成「只有全部條件同時成立才 block」，避免未完成的計畫把 session 永久困住：

```
The gate is OFF unless ALL of these hold:
1. .mode exists and contains "gate"           # 顯式 opt-in
2. an in_progress phase exists                # 只有 pending 不 block（程式註解引 issue #178 lesson）
4. block counter < PWF_GATE_CAP (default 20)
5. the ledger advanced since the last block   # stall → allow stop
```

另有 **SHA-256 attestation** 防 agent 自行改目標：篡改時注入內容換成 `[PLAN TAMPERED — injection blocked]`，v3 模式無 attestation 時拒絕注入計畫本體。這是全部來源裡唯一把「目標不可被 agent 竄改」做成機制而非宣告的實作——與 [[Agent-Harness-Engineering-框架綜述]] 第 5 節記載的 Anthropic「選 JSON 而非 Markdown 存進度」同一問題意識。

### 閉環 ＋ append-only 日誌

goal-md 的 Improvement Loop：

```
0. Read iterations.jsonl if it exists — note what's been tried and what worked
1. [measure command] > /tmp/before.json
...
6. [measure command] > /tmp/after.json
7. Compare: if improved without regression, commit
8. If regressed or unchanged, revert
9. Append to iterations.jsonl: before/after scores, action taken, result, one-sentence note
```

原則「Every iteration leaves the repo better or unchanged, never worse」＋「Atomic commits — one improvement each, so reverts are clean」；commit 格式 `[S:NN→NN] component: what you did`。

**價值主要在「下一輪不重跑已失敗的實驗」**，不在「防漂移」（後者無證據）。兩點限定：Iteration Log 在範本中標 **Optional**、step 0 是條件式「if it exists」，不是無條件義務；唯一效果數據是單則軼事（「Went to bed. Woke up to 12 commits… 47 → 83」）——**單一作者經驗值**。

⚠️ **內在張力**：goal-md 同時主張「用 scalar 分數驅動 keep/revert」與「reward hacking 預設會發生」——**前者正是後者的溫床**。整條防線靠「計分腳本標不可編輯」撐著，一旦 agent 能改測試，收斂信號即失效。這正是 [[AI-自主工作流的實證檢驗]] 中 ImpossibleBench 與 Cursor 稽核所測到的行為。

### 防範圍膨脹：舉證責任反轉 ＋ 明寫不該變的東西

spec-kit `plan-template.md` 逐字：

```
## Complexity Tracking
> Fill ONLY if Constitution Check has violations that must be justified
| Violation | Why Needed | Simpler Alternative Rejected Because |
```

設計意圖是 spec-kit 自己的話：「These gates prevent over-engineering by **making the LLM explicitly justify** any complexity… creating accountability for architectural decisions」。由 agent 而非人填。

配套是 Kiro bugfix spec 的 `Unchanged Behavior (Regression Prevention)` 欄位：

```
WHEN [condition] THEN the system SHALL CONTINUE TO [existing behavior]
```

**Kiro 會把它編譯成 property-based tests**——這是全部來源裡唯一把散文約束變成可執行 oracle 的前例，其餘一律停在宣告。

三點措辭精確度：① 範本從未用「scope creep」字眼，用的是 over-engineering／unjustified complexity；② 這是「**有紀錄的例外**」型 gate，填表 justify 即可通行，非零例外；③ `unchanged behavior` 是**行為不變量**，不是 diff／路徑白名單，要後者得另立欄位。

### 人類 checkpoint 只有一個位置站得住（單一廠商）

spec-kit 憲法第三條「Article III: Test-First Imperative」逐字：

> This is NON-NEGOTIABLE: All implementation MUST follow strict Test-Driven Development. No implementation code shall be written before: 1. Unit tests are written 2. Tests are **validated and approved by the user** 3. Tests are confirmed to FAIL (Red phase)

即驗收判準先固化成失敗的測試，agent 才有可自主收斂的目標函數。⚠️ 另一種常見說法「checkpoint 擺在 tasks 拆完之後」**未通過查證**，勿引用。

### 單一任務原則要落成狀態機

Ralph `prd.json` 每個 user story 帶 JSON 布林 `passes` ＋整數 `priority` ＋ per-story `acceptanceCriteria`：

```
L10  Pick the highest priority user story where `passes: false`
L11  Implement that single user story
L15  Update the PRD to set `passes: true`
L105 Work on ONE story per iteration
```

旗標集合同時充當停止條件——一個機制兼任防漂移（壓縮每輪 diff 面積）、進度檔與終止判定。精確度：「一件事」＝一個 story，同輪仍含品質檢查、commit、append `progress.txt`、更新 `AGENTS.md`。

### reward hacking 當預設會發生（單一作者）

goal-md 最關鍵的一句：

> **Without constraints the agent will absolutely find creative ways to make the number go up that you did not intend.**

三道可抄防線：

1. **Constraints 節寫成硬規則**（範本註明「hard rules the agent must never break — **not suggestions**」）：`Never fabricate test results — they come from the test runner only`／`Never modify credentials`／`score must not decrease`／`Atomic commits`
2. **File Map 逐檔標 Editable?**（`Yes / No / Written by [tool] only`），並「Mark scoring scripts and config as "No" so the agent does not game the metric」
3. **Metric Mutability 三檔**：`Locked`（不可改計分碼）／`Split`（可改量測工具、不可改成功定義）／`Open`（含成功標準皆可改）

作者的框架是「Goodhart's Law applies to silicon as much as carbon.」

## 工具層：選擇判準

- **要「先問清楚你要幹嘛、再幫你寫 spec 與計畫、然後照計畫不偏離地做完」** → `superpowers`。自稱「not uncommon for your agent to work autonomously for a couple hours at a time without deviating from the plan」。
  ⚠️ 「連續自主數小時不偏離計畫」是**廠商／作者自述**，本頁沒有查證。注入機制、無官方開關、小需求放行的版本差異與官方 marketplace 落後成因已一手核實，見 [[Superpowers]]。它另有商業服務（`sales@primeradiant.com`），非純社群專案。
- **要最貼近 spec-kit 但更輕** → OpenSpec（用法看[官方文件](https://github.com/Fission-AI/OpenSpec)）。流程描述清楚，但沒有獨立證據顯示它讓 agent 做得更好。官方文件沒講清楚的三個坑：
  - **文件說 design 可以跳過，實際會卡住**：內建 schema 的 `tasks` 依賴 `design`，沒有 `design.md` 時 `tasks` 永遠是 blocked；真要跳過得自訂 schema（2026-07-21 本機實測 1.6.0，新版未重驗）。
  - **`openspec list --specs` 顯示 `requirements 0`，要先當成解析失敗**：主 spec 缺 `## Purpose` 時整份會被放棄，不是真的沒寫需求（同上，實測 1.6.0）。
  - **免安裝要用 `npx @fission-ai/openspec@latest`**：npm 上不帶 scope 的 `openspec` 是另一個組織的空套件。
- **要分數驅動的收斂迴圈** → 上述工具皆不涵蓋，需自行加 goal-md 那套（並承擔上述 scalar 分數的張力）。
- **已在用 BMAD** → 它就是同一類的重量級版本；嫌重的輕量替代是 GSD（明確自稱如此；本體 `gsd-build/get-shit-done` 與 [`gsd-build/gsd-2`](https://github.com/gsd-build/gsd-2) 都已封存，2026-10-07 以 GitHub API 查證只剩 [`open-gsd/gsd-pi`](https://github.com/open-gsd/gsd-pi) 在活動）或 OpenSpec。要不要升 v7 看[官方升級指南](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/upgrade-from-v6.md)：依賴的外部 module 還沒出 v7 版就留在 v6，epic 做到一半的先做完再遷移。

## 具名實踐者怎麼讓 agent 一直跑（2026-10-28 補查）

前面兩節記的是工具「規定了什麼」，本節記知名實踐者「自己怎麼做」。**他們彼此的做法有分歧**，沒有共識路線；各項的核對程度見表格最後一欄。

| 人 | 路線 | 關鍵做法 | 強度 |
|---|---|---|---|
| Anthropic 工程團隊（[2025-11-26](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)） | **長時 harness** | initializer 只跑一次建環境，之後每個 session 只做一個 feature，狀態全放在檔案與 git，agent 只能改 `passes`。檔案細節與 2026-03 改成三個 agent 的續篇見 [[Agent-Harness-Engineering-框架綜述]] 第 5 節 | 廠商一手、原文核對；無量化效果 |
| Geoffrey Huntley | **Ralph loop**（`while` 迴圈反覆餵同一個 prompt） | 每輪都是乾淨 context，進度靠 git 累積。作者自己說不會用在既有 codebase，詳見 [[AI-自主工作流的實證檢驗]] | 作者一手、軼事 |
| Boris Cherny（Claude Code 作者，[InfoQ 2026-01-10](https://www.infoq.com/news/2026/01/claude-code-creator-workflow/)） | **人主導、平行多開** | 本機 5 個、網頁 5–10 個 session，其中 10–20% 中途放棄。先在 Plan Mode 談到滿意，再切 auto-accept。最重要的一條是給 Claude 一個驗證自己成果的回饋迴路，報導稱品質可提升 2–3 倍（倍數無數據，勿引用）。CLAUDE.md 進 git，記錄錯誤。**幾乎不用 `--dangerously-skip-permissions`，只在 sandbox 裡跑長任務時才用** | 二手報導（InfoQ 轉述他的公開貼文），已核對該報導 |
| Peter Steinberger（[Just Talk To It](https://steipete.me/posts/just-talk-to-it)，2025-10） | **反長跑、反框架** | 3–8 個 Codex 放在 3×3 終端格，多數共用同一資料夾，不用 worktree。很少寫大計畫檔，靠對話討論。明說「寫大 spec 讓模型自己 build 幾小時」是「the old way of thinking」；認為編排工具在繞過當下的低效，subagent「mostly just charade」。agent 自己做 atomic commit；`/automerge` 等 CI 綠燈後 squash | 作者一手、原文核對 |
| Steve Yegge（Gas Town，2026-01） | **重型多 agent 編排** | 一次 20–30 個 agent、七種角色；用 git-backed 的 Beads（JSON issue tracker）保存工作狀態，讓 agent crash 或重啟後能接續。作者自己警告不適合多數開發者 | 僅二手報導，未核原 repo |

**共同點**：五人都要求**驗證迴路**和**進度存在 context 以外**（git、檔案）。**分歧**：要不要讓 agent 長時間無人值守。Anthropic、Huntley、Yegge 走自動化路線；Cherny、Steinberger 讓人留在迴圈裡，靠平行多開換產出。Cherny「長任務只在 sandbox 裡放權限」這點，也是無人值守的最低門檻。

## 勿引用清單

依憲法檔（`AGENTS.md`）寫入慣例第 6 條，被查證否決者明列，不無聲丟棄。

**原判否決、複核後可引用為廠商自述**：planning-with-files 的下列說法原本都被 0-3 否決，2026-10-07 回讀[研究當時的 README](https://github.com/OthmanAdi/planning-with-files/blob/b04ffd9c8f9f93919649d197e5d4ec1bfc06fa14/README.md) 確認是逐字原文，屬 verifier 誤殺。2026-12-24 核對，部分句子已移出現行 README，引用時出處要指向研究當時版本或下列 docs 頁（官方 repo 原始檔一手，未實測）。

- 「context window = RAM、filesystem = disk」類比：現行 README 仍在。
- 「三檔案 gitignored、不放其他 runtime state」：現在見 [`docs/agent-forgets-plan-after-clear.md`](https://github.com/OthmanAdi/planning-with-files/blob/master/docs/agent-forgets-plan-after-clear.md)，README 只寫「Keep private plans out of version control」。
- 「lifecycle hook 數量為 Claude Code 5／Codex 7／Pi 8」：研究當時的 README 原文。
- 「goal drift 歸因於 50+ tool calls 後目標被擠出 attention window」：現在見 [`docs/long-running-agent-tasks.md`](https://github.com/OthmanAdi/planning-with-files/blob/master/docs/long-running-agent-tasks.md)。**這個因果歸因無實證支撐**，不可當成已證實的機制引用。

**仍然勿引用**：

| 主張 | 票數 | 裁決 |
|---|---|---|
| spec-kit「單一階段只准動自己那層檔案」屬 diff 範圍限制 | 0-3 | **勿引用** |
| 「同一份規格同時生成實作與測試」 | 1-2 | **勿引用** |
| 「三道可勾 phase gate：Simplicity ≤3 projects／Anti-Abstraction／Integration-First」 | 1-2 | **勿引用**——原因是**該內容已從現行 `plan-template.md` 移出** |
| 「`tasks.md` 兼作即時進度檔、狀態即時標 in-progress／completed」 | 0-3 | **勿引用** |
| 「人類 checkpoint 擺在 tasks 拆解完成之後」 | 1-2 | **勿引用** |
| 「goal-md 的 GOAL.md 全部欄位皆必填」 | 1-2 | **勿引用**（Iteration Log 等節標 Optional） |
| 二手比較文引的 star 數（Superpowers 166k、spec-kit ~90k） | — | **勿引用**：2026-07-30 實查為 263,351／124,508，**二手比較文的數字系統性偏低** |
| 「AgentSpec 發現文字約束累積後表現退化」 | — | **勿引用**：2026-10-13 一手複核 [arXiv 2503.18666](https://arxiv.org/html/2503.18666) 全文，該發現不存在於該論文（評估無 prompt-based 多規則基線）；命題本身另見〈開放問題〉所列兩篇 preprint |

## 兩條方法論教訓

### 對抗式查證會過度否決

**3 票制的否決不等於「該事實為假」，只表示「該條主張的表述無法整體成立」**。refuted 清單一律要回查一手才能採信；回存時把可核實的核心與未經核實的細節拆開判，不要整條丟棄。

本頁的例子是 planning-with-files 的「三檔案＋hook 每 turn 重新注入」：整條被判 0-3 否決，但 README 逐字寫著 `task_plan.md`／`findings.md`／`progress.md` 與「re-injects them every turn」，連同一起被否決的 RAM 類比、gitignored、hook 數量也都是原文。唯一站不住的是 goal drift 的因果歸因。

這個失效模式已在三頁各自重現，可視為**穩定的 harness 行為而非偶發**：另兩次是 [[架構圖框架採用現況與-AI-時代轉向]] 的 Structurizr 封存（0-3 誤殺，GitHub API 複驗為真），以及 [[Jev-與-System-One-模型]] 的三條否決（一手複核後全部成立，且同一組數字「官方原文 0-3 否決、Wikipedia 轉述 3-0 通過」自相矛盾）。它與 [[Agent-維護知識庫的已知失效模式]] 的壓縮丟限定詞屬同族問題：一個丟限定詞、一個因限定詞為假而丟主體。

### 二手比較文的數字不可信

二手比較文與 GitHub API 實查相比，同一批 repo 的 star 數落差約 1.4–1.6 倍，方向一致偏低（兩組數字見勿引用清單）。**工具採用度一律直查 API 並標日期**，不引用聚合文章的數字。

## 開放問題

- **尺規隔離只有宣告、沒有機制**：測試／計分腳本與被改的程式碼同 repo 時，五個來源全部只做到「在 goal 檔標成不可編輯」，無一實作強制隔離（獨立 repo／唯讀 mount／分離 CI 身分）。這是整個機制群最大的單點失效。
- **分層 goal 檔自身的漂移如何自動對帳**：長跑 agent 最需要這一段，但 spec-kit 核心只能報告或追加任務，不能調和規格（見〈目標要分層落盤〉）。
- **「連續 N 輪無改善即停」的 N 該取多少**、多維度指標下「無進展」如何定義？goal-md 的 5、Ralph 的 10、Pi 的 3 皆為未調校預設。
- **散文約束在什麼條件下能自動編譯成可執行 oracle**？Kiro 為 unchanged behavior 生成 property-based tests 是唯一前例，其可靠性、覆蓋率與失效模式無任何來源說明。另一面是純文字路線可能有上限：[arXiv 2608.02639](https://arxiv.org/abs/2608.02639)（Instruction Stacking Collapse：follow rate 隨約束累積從 ~96% 非線性降至最低 20%）與 [arXiv 2608.12426](https://arxiv.org/abs/2608.12426)（超過 5–6 條同時約束後可靠遵循即崩落）。兩者皆為 preprint、僅讀摘要未核實方法，且測的是通用指令遵循而非 coding agent 的 goal 檔。（AgentSpec 不能拿來佐證這點，見勿引用清單。）
- GSD 的實際機制未核實（僅 README 層），與本頁機制清單的對應關係不明；superpowers 的注入機制見 [[Superpowers]]。

## 相關頁

- [[AI-自主工作流的實證檢驗]] — 本頁的效果證據基礎：spec-driven／長時 loop 的獨立實證幾乎不存在，而 reward hacking（ImpossibleBench 76%、Cursor 稽核）與長任務可靠度崩落（METR）是硬證據。本頁「reward hacking 當預設會發生」的設計前提，正是該頁「規格越模糊，agent 越容易轉向讓測試通過」的操作化；本頁補上該頁 spec-driven 節缺的**可抄措辭層**。
- [[Agent-工作流-Pattern-藍本庫]] — 該頁自陳「只涵蓋 agent 工作流編排，軟體開發概念型流程待補」；本頁的機制清單即該缺口的軟體開發側補充（目標定義與收斂控制，非 agent 編排）。
- [[Agent-維護知識庫的已知失效模式]] — 本頁「對抗式查證會過度否決」與該頁「壓縮系統性丟限定詞」是同一族失效：都讓經過處理的知識比原始來源更不準確，且方向不隨機。
- [[Agent-Harness-Engineering-框架綜述]] — 該頁記載業界主張該怎麼設計 harness；本頁的停止條件、完工 gate、進度落盤是那些主張在具體工具裡的落地形態。
- [[ChatGPT-Dots]] — 本頁機制的產品化對照：dot 同樣是「給目標、設定自主規則、持續推進」，但官方未公開停止條件與驗收判準，本頁對走偏與 reward hacking 的預設警告同樣適用。

## AI Engineer 2026 相關演講

以下逐場深讀頁引用本頁作為脈絡或對照（2026-11-19 批次 ingest），跨場比較見 [[AI-Engineer-演講精華-AI-工作流程]]：[[Walden-Yan-軟體工廠與給-agent-長期-job]]、[[Simon-Willison-2026-LLM-三個轉折點]]、[[Rajath-Kotyal-規格先驗再交給-agent]]、[[Ara-Khan-讓-agent-自動爬升-harness-與選題]]、[[Saloni-Gandhi-與-Ziwei-Guo-先驗證-judge-再讓-agent-自改]]。
