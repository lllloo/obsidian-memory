---
title: Coding agent 指示檔與規則載入機制對照
description: Claude Code、Codex、OpenCode、pi、agy、Cursor、Copilot 的指示檔階層、多規則檔與 glob 條件載入支援度及替代做法
created: 2026-09-22
updated: 2026-12-24
verified: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - claude-code
  - agent-framework
---

2026-09-22 三輪 Query 的回存：起點是「plugin 大多只支援 Claude Code 與 Codex，pi 與 OpenCode 呢」，追到「Codex 不支援 rules」，再追到「rules 是不是 Claude Code 獨有」。來源全為各家官方文件與 GitHub 原始 repo 當日查得，強度「高」；「為什麼分兩群」一節是本頁判讀，非文件說法。

**一句話**：「多個規則檔＋glob 條件載入」不是 Claude Code 獨有，是 IDE 型 agent（Cursor、Copilot）的既有設計，Claude Code 是跟進者；**缺這功能的是終端 CLI 那一群**——Codex、OpenCode、pi 都只有目錄層級的 AGENTS.md 串接。2026-12-04 補查的 Antigravity CLI（agy）是第二個有 glob 條件規則的 CLI，見下。**已被取代（2026-12-24）**：GitHub Copilot 的終端版 Copilot CLI 也支援 `applyTo` glob 條件（[官方文件](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)一手，未實測），所以有這功能的 CLI 至少有 Claude Code、Copilot CLI、agy 三個；沒有的是 Codex、OpenCode、pi 這三家，不是終端 CLI 整群。

## 對照表

| 工具 | 指示檔階層 | 多個規則檔 | 依路徑條件載入 | 載入時機 |
|---|---|---|---|---|
| Claude Code | `~/.claude/CLAUDE.md`＋專案 `CLAUDE.md`／`AGENTS.md`，`@` 匯入 | `.claude/rules/*.md` | 原生 frontmatter `paths` | 啟動載全域與專案檔；子目錄 CLAUDE.md／AGENTS.md 與 path-scoped rules 在 session 中途依接觸檔案延遲載入 |
| Codex | `~/.codex/AGENTS.md`＋git root 到 cwd 每層一檔 | 無（每目錄只取一檔） | 無 | 專案檔啟動時建鏈並快取；全域檔每次模型請求前重讀（見下） |
| OpenCode | `~/.config/opencode/AGENTS.md`＋每層 `AGENTS.md`；某目錄沒有 `AGENTS.md` 就讀該目錄的 `CLAUDE.md`，全域沒有就讀 `~/.claude/CLAUDE.md` | `instructions` 陣列（檔案／glob／`~/` 路徑／HTTP(S) URL），v1、v2 都會載入，排在 AGENTS.md 之後 | 無 glob 條件；子目錄 `AGENTS.md` 按需載入（目錄層級）：v1 在讀檔時，v2 在讀檔或列目錄時 | v1 每次模型請求前重讀全域檔、往上找到的檔與 `instructions`，子目錄檔在讀檔時附上（見下）；v2 全域與往上找到的 AGENTS.md 在 session 中編輯會於下一請求前注入，子目錄檔延遲載入、載入後再改不會自動重注入（需開新 session） |
| Antigravity CLI（agy） | `~/.gemini/AGENTS.md`／`GEMINI.md`＋從啟動資料夾往上到 repo root 每層 `AGENTS.md` 與 `GEMINI.md`，全部累加 | `.agents/rules/*.md`（必有 frontmatter `trigger`） | `trigger: glob`＋`globs` | prompt 展開時評估，`always_on` 每輪注入；工作區以下的子資料夾不載 |
| pi | `~/.pi/agent/AGENTS.md`＋從 cwd 往上每層串接 | 無原生 | 無原生；extension 可自製 | 啟動時載入；extension 可在工具呼叫時介入 |
| Cursor | `AGENTS.md`（純 markdown） | `.cursor/rules/*.mdc` | frontmatter `globs`＋`alwaysApply`＋`description` 三模式 | 桌面版在符合的檔案進入 context 時附加；終端版不套用 `globs`（見下） |
| GitHub Copilot（含 Copilot CLI） | `.github/copilot-instructions.md`＋就近 `AGENTS.md` | `.github/instructions/*.instructions.md` | frontmatter `applyTo` glob | 依接觸檔案觸發 |

## 各家細節

### Claude Code（2026-12-04 補）

來源為[官方 memory 文件](https://code.claude.com/docs/en/memory)與[官方 CHANGELOG](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md) 當日一手，未實測。

- **`AGENTS.md` 預設是「沒有 `CLAUDE.md` 才讀」**：cwd 或任一上層有 `CLAUDE.md`、`.claude/CLAUDE.md` 或 `CLAUDE.local.md`，就只讀 CLAUDE.md 系列。`~/.claude/CLAUDE.md`、managed `CLAUDE.md` 與 `.claude/rules/` 不算在內。`CLAUDE.local.md` 也算，加一個就會讓 `AGENTS.md` 停讀。
- **session 中編輯，文件與 CHANGELOG 不完全一致**：[官方 prompt caching 文件](https://code.claude.com/docs/en/prompt-caching)（2026-12-24 查閱，未實測）寫專案根目錄與使用者層的 `CLAUDE.md` 改了要 `/clear`、`/compact` 或重啟才會重載。該段沒提 `AGENTS.md`；CHANGELOG 2.1.336 修過「在 `/btw` 之後，下一則訊息漏掉 CLAUDE.md 的編輯」，暗示有些情境不必重載就會帶入，要確定生效仍以重載為準。

### Antigravity CLI（agy）（2026-12-04 補）

來源為[官方 Rules 文件](https://antigravity.google/docs/rules)與 `agy changelog` 當日一手，未實測。從 Claude Code 搬規則過去時要注意兩點：

- **`@` 語法與 Claude Code 不同**：`@[label](path)` 才會把目標檔內容內嵌；單純的 `@filename` 不內嵌，只改寫成絕對路徑參照。所以 Claude Code 式的 `@path` 匯入行，在 agy 不會帶入內容。
- **`rules/` 內每個檔必須有 frontmatter `trigger`**：缺 frontmatter 或 `trigger` 值不合法會被靜默丟棄。

### Codex

專案層從 git root 走到 cwd，每個目錄只取一檔，由上往下串接，不支援 `@` 匯入（讀檔順序見[官方指南](https://learn.chatgpt.com/docs/agent-configuration/agents-md)）。下面兩點以官方 PR 與發行版原始碼一手核對，未實測：

- **超過大小上限會警告並截斷**：專案檔合併上限 `project_doc_max_bytes` 預設 32 KiB。[PR #59445](https://github.com/openai/codex/pull/59445)（2026-11-04 併入）起，超過時會指出哪個檔只載入了多少 bytes、從哪個檔開始跳過；第一個超出預算的檔是截斷後載入前段，不是整檔不載。
- **全域檔的重讀時機，官方指南與原始碼不一致**：專案檔改了內容要重開 session；全域 `~/.codex/AGENTS.md` 自 [PR #44675](https://github.com/openai/codex/pull/44675)（2026-09-10 併入）起每次模型請求前重讀，session 中編輯或刪除會在下一次請求生效。官方指南仍寫啟動時建一次鏈。

替代做法與缺口：子目錄放 `AGENTS.md` 只在該目錄啟動時載入（從 root 啟動不會載子目錄的檔，因為只走 root→cwd 路徑，不看實際改了哪個檔）；寫成 skill 可按需載入但觸發靠語意比對；全塞根檔最穩但吃 32 KiB 上限。

### OpenCode

**v2 的目錄層級按需載入**：子目錄的 `AGENTS.md` 改成 agent 讀到該區域時才延遲載入（[現行文件](https://opencode.ai/docs/instructions)）——這是四家 CLI 裡唯一「目錄層級、session 中途按需」的機制，仍不是 glob 條件，但比 Codex 的啟動時一次建鏈更接近 rules。**已被取代（2026-10-13）**：Claude Code 的子目錄 CLAUDE.md 與子目錄 AGENTS.md 同樣在 Claude 讀／寫／編輯該子目錄檔案時才載入、不在啟動時載（[官方 memory 文件](https://code.claude.com/docs/en/memory)一手，未實測），故此機制並非四家唯一，正確說法是「Codex／pi 都沒有的目錄層級按需機制」。

**`CLAUDE.md` fallback 的 v1／v2 差別**：v2 逐目錄判斷，與 v1 不同，根目錄有 `AGENTS.md` 不會遮住其他目錄的 `CLAUDE.md`（[PR #64474](https://github.com/anomalyco/opencode/pull/64474)，2026-11-17 併入 dev；官方文件與 PR 一手，未實測）。

**v1 的文件與原始碼不一致**：v1 官方 rules 文件（原網址現已轉址到 v2 文件，看不到原內容）寫 `instructions` 與 AGENTS.md 全部在啟動時載入。v1.19.6（2026-11-17）的原始碼則在[每次模型請求前](https://github.com/anomalyco/opencode/blob/v1.19.6/packages/opencode/src/session/prompt.ts)重讀全域檔、往上找到的檔與 `instructions` 陣列；read 工具讀檔時，也會把該檔往上到工作目錄之間的 `AGENTS.md`／`CLAUDE.md` [附進結果](https://github.com/anomalyco/opencode/blob/v1.19.6/packages/opencode/src/session/instruction.ts)（[PR #10678](https://github.com/anomalyco/opencode/pull/10678)，2026-01-26 併入）。所以子目錄按需載入不是 v2 才有，留在 v1 的人不必為此把規則全塞進根檔或升級（發行版原始碼一手，未實測）。

**與 `.claude/rules/` 的缺口**：v1 文件列的 Claude Code 相容項目**未提 `.claude/rules/`**。`instructions` 陣列雖然接受 glob，但不解析 frontmatter、不依接觸檔案決定。官方對「按需載入」的建議是在 AGENTS.md 寫散文叫模型「看到 `@rules/x.md` 引用時再用 Read 讀」，靠模型自律而非機制。

### pi

沒有 `instructions` 陣列、沒有 `@` 匯入。但 extension 的 `tool_call` 事件拿得到 `read`／`edit`／`write` 的 `path`，`tool_result` 可改寫回傳內容（中介軟體式鏈接）。寫一支短 extension，在讀到符合 glob 的檔案時把對應規則附進 tool result，即可自製 `paths:` 條件載入——這是「能做」不是「內建」，得自己維護。與 [[pi-與-OpenCode-v2-比較]] 的定性一致：pi 對所有「沒有 X」的回答都是「寫 extension」。

### Cursor 與 Copilot（原型出處）

Claude Code 的 `paths` 與 Copilot 的 `applyTo` 是同一模式換欄位名。

Cursor 的官方文件已轉址到 docs.grok.com，產品在文件中稱 Grok Build，桌面的 Agents Window 與終端的 Terminal UI（`grok` 指令）規則行為不同（[兩介面對照表](https://docs.grok.com/build/agents-window/rules)、[Terminal UI 文件](https://docs.grok.com/build/features/project-rules)，官方一手，未實測）：Agents Window 在符合的檔案進入 context 時附加 `globs` 規則，Terminal UI 不套用 `globs`。`.cursor/rules/` 與 `.claude/rules/` 直屬的 `.md` 在 Terminal UI 每個 session 整份載入，frontmatter 被剝掉，所以 Claude Code 帶 `paths` 的規則在 `grok` 終端裡條件會失效，變成每次全載。

## 為什麼分兩群（本頁判讀）

IDE 隨時知道使用者開著哪個檔，路徑條件是自然的觸發點；終端 CLI 只在啟動時知道 cwd，所以三家都停在「目錄層級」的 AGENTS.md 串接（OpenCode v2 子目錄檔已改延遲載入，見上）。Claude Code 是 CLI 卻做了 rules，靠的是在 session 中途看工具讀寫到哪個檔再注入——這是它與 Codex、OpenCode、pi 在機制上的實質差異，也是把 `~/.claude/rules/` 那套搬到其他 harness 時會直接撞到的牆。agy 也是 CLI 而有 `trigger: glob`，它的規則系統與 Antigravity IDE、App 共用同一份文件；這條支持「路徑條件源自 IDE 型產品」的判讀，但 agy 不會像 Claude Code 那樣載入子目錄的指示檔。**已被取代（2026-12-24）**：「終端 CLI 只在啟動時知道 cwd，所以停在目錄層級」這個解釋太寬。Copilot CLI 同樣在 session 中途依處理到的檔案套用 glob 規則，Grok Build 則是桌面版套用、終端版不套用（來源見開頭與上節），所以有沒有這功能是各家的實作選擇，不是終端形態的限制。

## Plugin 分發層的對應現象

大多數 plugin 只做 `.claude-plugin/`＋`.codex-plugin/` 兩份 manifest 就收手，因為 pi 與 OpenCode 各用自己的機制。要覆蓋較多工具，可先做一份 agent-plugins.org 的可攜 `plugin.json`，再加 Claude Code 專屬 manifest：[官方相容清單](https://agent-plugins.org/compatible-clients)（2026-12-24 查閱）列了 Cursor、GitHub Copilot、Google Antigravity 等，沒有列 Claude Code、OpenCode、pi；各家支援的元件不同（標準網站自己的清單，未實測；未列不等於不支援）。本機實查（2026-09-22）：superpowers 6.3.0 做了 `.claude-plugin`、`.codex-plugin`、`.cursor-plugin`、`.devin-plugin`、`.hermes-plugin`、`.kimi-plugin`、`.opencode`、`.pi` 全套；diagram-design 只有 claude＋codex；`openai-codex` 的 codex plugin 只有 `.claude-plugin`。純 skill 型 plugin 把 `skills/` 目錄丟進 pi／OpenCode 的 skills 路徑即可用，前提是 skill 內不用 `${CLAUDE_PLUGIN_ROOT}` 這類 Claude 專屬替換字串（見 [[Agent-Skill-腳本路徑的規範與實況]]）；有 hook 的 plugin 則要各自改寫，沒有自動轉換。

## 長度、寫法與遵循率的實測（2026-12-24）

上面各節比的是「檔案怎麼載入」。載入之後 agent 照不照做，2026 年有幾篇實測，來源是同日第二輪 deep-research（25 條主張三票查證全數通過；下列數字除另註者外，已回讀 arXiv HTML 全文核對）。這些研究測的幾乎都是 Python 或 TypeScript 編碼任務，其中操弄長度與寫法的兩篇遵循率實驗都只測一條「加標記註解」的規則，沒有一篇測過中文規範檔或 wiki 維護。

- **長度與架構沒有測到影響。** [McMillan 的因子實驗](https://arxiv.org/abs/2605.10039)（1,650 個 Claude Code session）操弄檔案大小、指示位置、檔案架構與相鄰檔的矛盾，四個變數在多重檢定校正後都沒有可偵測的差異；大小與矛盾兩項有貝氏證據支持「無影響」，位置與架構只是未能拒絕虛無假設。**強度**：單一作者 preprint，只測一條規則；摘要已核對，各長度的遵循率數字（25 到 500 行約 60% 到 68%）只經 deep-research 查證者核對，未親讀。**含意**：沒有實測依據支持為了遵循率去縮短或拆分規範檔（[Claude Code 官方文件](https://code.claude.com/docs/en/memory)的建議相反：每個 CLAUDE.md 以 200 行內為目標，稱較長的檔會降低遵循，但沒有附數據；兩邊都不足以定論）；但該實驗改變的是填充內容而不是規則條數，不能反推「規則再多也沒差」。
- **同一 session 內產出越多，遵循越差。** 同一篇量到的最大效應：每多產生一個函式，遵循的勝算約降 5.6%（OR=0.944），且關係不是單調的。這一項是分析時才發現、非預先設定。把「函式」類推成「wiki 頁」沒有實測。
- **寫法有差：直接指令句優於條件句。** [Do Coding Agents Follow AGENTS.md?](https://arxiv.org/abs/2611.04367) 把同一條規則寫成四種句式放進 86 個任務。Claude Code 配 claude-opus-5 的遵循率：直接指令 78.0%、附理由 77.2%、條件句 64.2%、禁止句 70.7%；配 claude-sonnet-5 依序為 71.6%、49.4%、35.6%、17.3%。**強度**：4 頁 preprint；每種句式只有一句文本，句式與措辭、長度混在一起；測試裡的條件幾乎每次都成立，所以結論只適用於「其實每次都該做，卻寫成條件句」的規則，不適用於真正少數情境才觸發的規則。
- **寫在檔裡不等於會執行。** 同一篇裡最簡單、可機械檢查的單一規則，最佳組合也只有 78.0% 的 session 完全遵循。沒有研究直接比較「寫在文件」與「腳本或 hook 強制」的遵循率；官方文件只說規範檔是 context、不是強制設定。
- **真實專案裡，遵循與否兩極分化。** [Do They Do as They Are Told?](https://arxiv.org/abs/2611.13709) 用 agent 產生的 commit 檢查 2,053 條可機械檢查的指示：平均遵循率 59.8%，其中 54.4% 在每個適用 commit 都被遵守，37.3% 一次都沒有，只有 8.3% 介於中間。**強度**：preprint、觀察性資料；每條指示的適用 commit 中位數只有 3，抽查的檢查腳本只有 71.3% 正確實作規則；只看適用 commit 較多的指示時，兩極分布仍在。**含意**：與其整份重寫，不如找出從不被遵守的那幾條，改寫或移進 hook、pre-commit。
- **過期的規範檔會帶歪 agent。** [Stale Instruction Files Override the Code](https://arxiv.org/abs/2610.30571) 讓規範檔與現有程式碼的慣例衝突：Claude Code 與 Codex 有 90.1% 的選擇照過期的檔走，Claude Code 在 80 次裡有 79 次指出衝突，仍照檔執行。在使用者層指示檔加一句「文件與程式碼不一致時，以現有程式碼為準」後，照程式碼走的比例從 4.2% 升到 91.4%。**強度**：preprint，40 個人工建構的 Python 專案，兩個 agent 各只配一個模型，且只測「過期的是規範檔」的情況。
- **有沒有規範檔，對成功率沒有顯著影響。** [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988)：LLM 生成的規範檔沒有提高成功率，推論成本平均增加兩成以上；人寫的優於生成的（p=0.038）。[另一篇](https://arxiv.org/abs/2601.20404)只比較有無、沒有評估正確率，不能用來支持成功率或拆檔的主張。[Claude Code 與 Codex 的消融實驗](https://arxiv.org/abs/2607.27250)同樣沒測到正確率差異（workshop 論文，只有 17 個任務，排除不了 10–15 個百分點以內的效果）。**反例在小模型**：[用合成任務反覆修正過的指引](https://arxiv.org/abs/2606.20512)讓 Qwen3.5-35B-A3B 在 SWE-bench Verified 的解題率由 25.5% 升到 33.0%，未經修正的初版是 28.3%（preprint；這兩篇只核對摘要）。所以「沒有影響」不能套到小模型，那裡指引怎麼產生會影響結果。
- **漸進揭露的增益未確立。** [SkillJuror](https://arxiv.org/abs/2606.11543)：知識內容固定時，精簡主檔加按需載入支援檔的通過率 46.1%，扁平單檔 42.0%，無 skill 29.0%；agent 確實會多開支援檔（每條軌跡觸及的資源從 1.18 升到 3.85），但通過率差距在誤差範圍內（差 4.1 個百分點，配對的 95% 信賴區間為 ±6.0）。對象是 skill，不是常駐規範檔。
- **用 `@` 匯入拆檔不省 context。** 見上方 Claude Code 一節引用的官方 memory 文件：被匯入的檔會一起載入。

**對本 vault 的處理（2026-12-24）**：`AGENTS.md` 不拆、不縮；把兩句其實每次都該做卻寫得含糊的規則改成直接句；可機械檢查的規則繼續移進 pre-commit（同日加了 wiki 檔名不含空格）。這與 [[Claude-5-世代的指示精簡原則]] 談的「少寫模型已會做的事」是不同問題：那頁管寫什麼，這裡的實測管怎麼寫與靠什麼執行。

## 關聯

- [[四套-coding-agent-能力差異對照]]——本頁是該頁「指示檔」一列的展開；其他影響選擇的維度在該頁。
- [[pi-與-OpenCode-v2-比較]]——該頁比兩套 harness 的整體能力取捨；本頁只切「指示檔與規則」這一個面向往下挖，pi「寫 extension 補一切」的哲學在此有具體實例。
- [[LLM-方案定價與-coding-agent-比較]]——該頁算錢與訂閱額度能否給第三方 harness；本頁是換 harness 時規則檔能不能帶走的機制面。
- [[Agent-Skill-腳本路徑的規範與實況]]——skill 跨 harness 可攜的前提（裸相對路徑），是本頁「純 skill 型 plugin 可直接搬」的依據。
- [[Claude-5-世代的指示精簡原則]]——本頁講指示檔怎麼載入，該頁講 Claude 5 世代的指示檔裡該寫什麼、該刪什麼。
