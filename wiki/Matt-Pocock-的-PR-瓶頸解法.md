---
title: Matt Pocock 的 PR 瓶頸解法
description: 查證 Matt Pocock 演講與 AI懶人報 EP412，整理自動檢查、AI review、人工 review 三層做法，並對照其 skills 實作差異
created: 2026-11-19
updated: 2026-12-24
source: https://www.youtube.com/watch?v=T-5FW3KRpgI
published: 2026-10-02
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
  - testing
  - skill
---

2026-11-19 研究 [AI懶人報 EP412](https://www.youtube.com/watch?v=T-5FW3KRpgI) 的回存。影片整理 Matt Pocock 在 AI Engineer Paris 2026 的演講〈[Fixing the PR Bottleneck](https://www.youtube.com/watch?v=LlgiOCmFG_w)〉，本頁回查演講與 [mattpocock/skills](https://github.com/mattpocock/skills) 當日內容。**證據強度**：這是單一實踐者的方法論，演講沒有提供前後對照數據，他的依據是「對我非常有效」；GitHub 星數只代表受歡迎程度。演講只讀 YouTube 機器字幕，skill 未實跑。2026-12-22 補：已有一手 raw [[AI-Engineer-Pocock-Fixing-the-PR-Bottleneck]]（AI Engineer 官方閱讀頁與主辦方逐字稿）。逐條核對後，本頁對演講的描述沒有被推翻的項目；raw 有而本頁原本缺的內容見「一手 raw 補充」一節。

**一句話**：先用自動檢查和 AI review 提高 PR 品質，人只把注意力放在難以回復的改動上，再把重複出現的 review 意見變成檢查或規範。方向實用，但影片說「直接裝來用」不夠精確：現行 `code-review` skill 只回報問題，不會自己 commit。

## 影片主張的查證結果

| 影片主張 | 查證結果 | 依據 |
|---|---|---|
| 三層煞車：自動檢查、AI review、人工 review | **成立**：目標是用前兩層讓人工 review 變快 | 演講約 3:00–4:00 |
| 測試會說謊，例子是把實作再寫一次 | **成立但影片只講一種**：演講另有讀原始碼判斷 UI 順序的結構敏感測試，以及 mock 後不可能失敗的測試 | 演講約 5:00–8:00 |
| 深模組讓測試集中在小介面 | **成立**：概念來自 John Ousterhout；`tdd` skill 也要求透過公開介面驗證行為 | 演講約 8:30–9:30、[`tdd`](https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/SKILL.md) |
| `improve-codebase-architecture` 找可加深的模組 | **成立**：產生視覺報告，再針對選定項目追問 | [skill](https://github.com/mattpocock/skills/blob/main/skills/engineering/improve-codebase-architecture/SKILL.md) |
| 規範放 `coding-standards.md`，只交給 review agent | **主張成立，檔名要更新**：現行 skill 指名 `CODING_STANDARDS.md`，也會搜尋其他規範文件 | [`code-review`](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md) |
| review agent 預設直接 commit，skill 可直接裝來用 | **演講主張成立，現行 skill 不是這樣**：`code-review` 用兩個 subagent 回報 Standards 與 Spec 問題；`implement-spec` 再把問題交給新的 implementer subagent 修 | 同上、[`implement-spec`](https://github.com/mattpocock/skills/blob/main/skills/engineering/implement-spec/SKILL.md) |
| PR 標單向門、雙向門與 blast radius | **成立**：`pr` skill 的 `Merge Danger` 區塊有這兩項，另要求摘要圖與前後證據 | [`pr`](https://github.com/mattpocock/skills/blob/main/skills/engineering/pr/SKILL.md) |
| `retro` 把重複問題變成檢查或規範 | **成立**：機械性違規優先做確定性檢查；它提出候選項，由人決定，需手動呼叫 | [`retro`](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md) |
| skills repo 今年 2 月建立、27 萬多星 | **成立**：建立於 2026-02-03；2026-11-19 查詢時約 32.7 萬星，影片數字是當時快照 | GitHub API |

## 可直接採用的做法

1. 列出 PR 實際經過哪些層，先補空著的自動檢查。檢查不花 token，最適合先加。
2. 測試從公開介面驗行為。看到重述常數、讀原始碼字串、或 mock 到不可能失敗的測試，就改寫或刪除。
3. 第二次寫同一句 review 意見時停下來：機械性問題做成 lint、型別或 CI；需要判斷的才寫進規範。這與 [[Lauren-Tan-把糾正寫進程式庫]] 的優先序一致。
4. 每個 PR 寫明能否回復與影響範圍。寄信、資料遺失、昂貴遷移都算單向門，即使 diff 很小。

## 影片沒講清楚的限制

- **`code-review` 不是完整的 AI review 層**。[官方說明](https://github.com/mattpocock/skills/blob/main/docs/engineering/code-review.md)指出，要找 null path、race、off-by-one 等 bug，應使用 Claude Code 內建 review，不是這個 skill。它查的是規範和 Spec 是否符合。
- **`code-review` 和 Claude Code 內建的 `/code-review` 同名**。用 skills.sh 裝成檔案會蓋掉內建版；用 plugin 安裝則以 `/mattpocock-skills:code-review` 叫用作者版。作者建議設 `disableBundledSkills: true` 避開衝突，但這會[移除所有內建 skill](https://code.claude.com/docs/en/settings-reference#disablebundledskills)，包括上一條說的抓 bug 用內建 review；兩個都想留，就 fork 一份改名（2026-12-24 查閱官方說明；一手、未實測）。
- **`code-review` 的 subagent 可能又叫用 `/code-review`，一路分岔**。官方說明記載有一例超過 50 個 agent，作者[決定不在 skill 裡加防護](https://github.com/mattpocock/skills/blob/main/.out-of-scope/subagent-recursion.md)，認為該由執行環境處理。無人值守時要盯 agent 數量。
- **「review 很輕」和「review 要 commit」有張力**。演講用 reviewer 不必實作、除錯來說明 context 較空，接著又主張 reviewer 預設要改碼並 commit。現行 `/implement-spec` 把修復交給另一個全新的 implementer，較符合前一個前提；單張 ticket 用的 [`/implement`](https://github.com/mattpocock/skills/blob/main/skills/engineering/implement/SKILL.md) 則由寫碼的同一個 session 呼叫 `code-review` 再自己修。想要獨立的 review，官方說明建議另開乾淨 session 手動跑 `/code-review`。
- **規範全搬出 `AGENTS.md` 是取捨，不是定論**。Anthropic 的 [Best practices](https://code.claude.com/docs/en/best-practices) 範例仍把影響寫法的少量慣例放在 `CLAUDE.md`。本頁判讀：能機械檢查的進 lint；寫錯就會走錯方向的少量慣例留在常駐指示或 path-scoped rules；風格與品味再交給 review，避免 implementer 先照錯的方向做完才返工。
- **雙向門可能被標錯**。`pr` skill 由寫 PR 的 agent 填寫，而演講的「改一點卻寄信給 6 萬人」正是作者容易漏看的情況。涉及資料寫入、對外通知、權限與遷移的路徑，宜用規則強制列為高風險，不只靠自評。
- **自動 commit 後要重跑檢查**。reviewer 改完的版本才是人要審的版本，CI 必須針對最新 commit 再跑一次。
- **先確認瓶頸真的在 review**。[[AI-產碼加速下的-review-瓶頸]] 記錄了另一種觀點：若通過 review 的變更仍排隊等部署，加快 review 只會把壓力往下游推。

## 演講有、影片略過的重點

Matt 建議不要把自動 review 完全外包，因為通用工具不是太泛而誤報，就是太專而不適用；團隊應逐步累積自己的規範。`pr` skill 也強調用虛擬碼、呼叫樹或 Mermaid 讓人快速看懂改動，不只標風險。

規範沒寫到的問題，AI review 多半擋不下來。Matt 在 2026-11-18 公開一個[實際案例](https://www.aihero.dev/watch-me-ship-a-21-000-line-feature-with-mattpocock-skills~ez95n)：約 21,000 行的 PR，自動 review 只報出一項明確違規和幾處範圍外改動，他自己又留了 12 則意見，`retro` 發現這 12 則書面規範都沒寫到，既有文件甚至教相反的做法（作者自述的單一案例，沒有對照組或工時）。本頁判讀：規範檔還薄時，要先靠人工 review 加 `retro` 累積。

## 一手 raw 補充（2026-12-22）

以下出自 [[AI-Engineer-Pocock-Fixing-the-PR-Bottleneck]]，時間戳取自主辦方逐字稿。閱讀頁註明演講沒有提供審查品質或 context 用量的量測比較，Matt 的依據仍是 "it's been very successful for me"（[13:51](https://www.youtube.com/watch?v=LlgiOCmFG_w&t=831s)）。

**油門與煞車**。演講用軟體工廠當框架：bug 回報、客服工單、慢查詢報告由確定性程式碼觸發工作，不必每件都由人發起，這是油門（[1:50](https://www.youtube.com/watch?v=LlgiOCmFG_w&t=110s)）。只有油門會得到 "slop cannon"，一堆沒人審得完的 PR（[2:20](https://www.youtube.com/watch?v=LlgiOCmFG_w&t=140s)）。三層 review 是煞車，理由除了審查佇列，還有 "code is the environment your agent operates in"：爛程式碼會讓下一個 agent 寫出更多爛程式碼。逐字稿在油門的例子裡提到「像 Jev 這樣的分類器」把進件轉成修復或重現，閱讀頁沒有具名；是否就是 [[Jev-與-System-One-模型]] 那個產品，本頁未查證。

**自動檢查的成本**（[4:21](https://www.youtube.com/watch?v=LlgiOCmFG_w&t=261s)）。檢查只花 CPU，不花 token 也不花人力。檢查抓到 agent 的 bug 後，修它仍要花 token，Matt 認為這些 token 花得值得。他把 AI review 與人工 review 稱為 "lie detectors"，用途是找出自動檢查裡的謊（[4:53](https://www.youtube.com/watch?v=LlgiOCmFG_w&t=293s)）。

**三種壞測試的實例**。重述常數的是「貼文字數上限等於 280」；讀原始碼的是用 `fs.readFileSync` 讀頁面檔，比較 `Content Plan` 與 `Videos` 兩個字串的位置來「驗證」畫面順序；不可能失敗的是 `useAudioBoost` 的測試把瀏覽器的 `AudioContext` 換成假方法，真實 API 的錯誤情況因此測不到（[7:22](https://www.youtube.com/watch?v=LlgiOCmFG_w&t=442s)）。Matt 強調 agent 不是故意作弊，只是照指示寫出了綁在結構上的測試。

**模組設計的兩個 skill**。找可加深模組的 skill 產出一份 HTML 報告，列出前後對照（示例是把三個元件重複的顯示判斷抽成一個可測的模組），看完再去實作選定的提案（[9:52](https://www.youtube.com/watch?v=LlgiOCmFG_w&t=592s)）。另一個 codebase design skill 定義 locality、leverage、seam 三個詞，讓團隊和 agent 用同一套語言談設計（[10:22](https://www.youtube.com/watch?v=LlgiOCmFG_w&t=622s)）。

**為什麼規範不給 implementer**。implementer 的一個 context window 已經要找程式碼、改檔、跑檢查除錯。Matt 把寫好程式碼拆成兩趟：`/implement` 讓它能動，`/code-review` 讓它變好，並對應到 red-green-refactor，紅綠在第一個 context、重構在第二個。規範檔的檔名，投影片寫 `CODING_STANDARDS.md`，逐字稿與閱讀頁記為 `codingstandards.md`；上表「檔名要更新」針對的是二手影片的寫法，演講投影片本身已是大寫版。

**reviewer 的產出是 commit**（[15:53](https://www.youtube.com/watch?v=LlgiOCmFG_w&t=953s)）。一長串 PR 留言等於把「判斷哪些要修、安排修」丟回給人。預設直接改掉並 commit，有疑問的才留言。不外包自動 review 的理由是他自己試過做通用的 bug 與安全審查 skill，結果不是太泛而誤報，就是太專（只懂 TypeScript 的 reviewer 對 Rust 團隊沒用）（[14:22](https://www.youtube.com/watch?v=LlgiOCmFG_w&t=862s)）。

**好審的 PR**。三個條件：程式碼品質高、說明短、有具體證據。先分單向門與雙向門（Matt 說這是 AWS 的用語，多數 PR 是雙向門，[17:14](https://www.youtube.com/watch?v=LlgiOCmFG_w&t=1034s)），再問 blast radius，兩者寫成 PR 底部的摘要（[18:14](https://www.youtube.com/watch?v=LlgiOCmFG_w&t=1094s)）。說明「改了什麼」時用虛擬碼與圖，Matt 歸功於 humanlayer/skills 的 Show Me skill（[18:44](https://www.youtube.com/watch?v=LlgiOCmFG_w&t=1124s)）；示例是一個 CLI 的 PR 摘要，直接列出新增的 `clip restore` 指令與兩個 `--archived` 旗標。閱讀頁註明 `pr` skill 在錄影當時還在開發中；它已和 `retro`、`implement-spec` 一起在 2026-10-04 的 v1.3 正式釋出，作者建議除了 diff 也把 spec 給它，風險才判斷得準（[作者說明](https://www.aihero.dev/skills-changelog-v13-implement-spec-pr-retro-and-glossary-md)）。

**人工 review 同時審產出程式碼的流程**（[19:44](https://www.youtube.com/watch?v=LlgiOCmFG_w&t=1184s)）。團隊共用 skill 檔與指示檔，重複出現的錯誤可能有共同原因，所以 Matt 把流程看得和程式碼一樣重。目標是同一句 review 意見不寫第二次。

**`retro` 看的四件事**（[20:14](https://www.youtube.com/watch?v=LlgiOCmFG_w&t=1214s)、[21:14](https://www.youtube.com/watch?v=LlgiOCmFG_w&t=1274s)）。輸入可以是單一 agent session、一個 PR 加它的 session，或一週的 PR 與 review。

| 檢查項 | 產出 |
|---|---|
| 缺的檢查與規範 | 建議新增自動檢查，或更新規範檔 |
| 導航指標 | agent 找資訊順不順，要不要在 `AGENTS.md` 加一個指向 |
| 工具用量 | session 裡有沒有可以換成更省 token 的工具 |
| 指示膨脹 | 指示檔或 skill 是否過大而拖累結果，能不能重新整理 |

作者明講不要把 `retro` 自動化：自動跑會抓到假問題並一直修，把 repo 帶偏。他建議有空時抽幾個 session 跑，或在 agent 行為異常時跑（[作者說明](https://www.aihero.dev/skills-changelog-v13-implement-spec-pr-retro-and-glossary-md)；經驗建議，沒有量測）。

**結尾的分配原則**（[21:44](https://www.youtube.com/watch?v=LlgiOCmFG_w&t=1304s)）："You really don't need to review every single two-way door. Every single one-way door you do."

## 交叉引用

- 測試品質：[[用測試約束-AI-產碼]]——該頁用 mutation testing 等手段檢驗測試是否可信，本頁提供從模組設計減少壞測試的做法。
- 同型做法：[[Lauren-Tan-把糾正寫進程式庫]]——兩者都把重複糾正變成環境約束；Tan 更強調 API 與架構，Matt 更聚焦 PR 流程。
- 瓶頸判斷：[[AI-產碼加速下的-review-瓶頸]]——該頁檢驗「瓶頸在 review」這個前提，本頁是前提成立時的一套流程。
- 放手運行：[[Claude-Code-放手運行的安全與驗證]]——該頁說明 session 無人值守時的安全與驗證層，本頁處理 PR 產出後的 review 分流。
- 指示精簡：[[Claude-5-世代的指示精簡原則]]——兩頁都主張縮小常駐指示，但對專案慣例該留多少有不同取捨。
- 單向門的出處與測試面：[[單向門與雙向門-用可逆性決定驗證強度]]——該頁回查這組詞的原始出處，並把同一個判準用在測試強度上；本頁用在 review 強度。
- 同場延伸：[[AI-Engineer-演講精華-AI-工作流程]]——綜合 28 場 AI Engineer 演講，第 1、2 節從 merge queue、CI 容量與「附證據」角度補充本頁的 PR 瓶頸。
- 人與組織面的對照：[[AI-Engineer-演講精華-產碼變快後的人與組織]]——把本場和四場談交付數據、工程師角色、疲勞與公司流程的演講並排，本場提供其中最具體的 PR 流程做法。
- 前一場的流程：[[Matt-Pocock-從點子到-AFK-實作的完整工作流]]——同年 4 月的工作坊。他在那場被問到 code review 變多時說 "I don't think there's a way to avoid this"，本場是後來給的做法；深模組的論證另見 [[Matt-Pocock-軟體基本功在-AI-寫碼時更重要]]。
- 同講者談 skill 的一場：[[Matt-Pocock-用四項清單檢查-agent-skill]]——該頁講 skill 怎麼觸發、分段與修剪，可和本頁 `retro` 檢查指示膨脹的做法對照。
