---
title: Superpowers
description: obra 的 agentic skills 框架：SessionStart 注入機制、無官方開關的維護者立場、小需求放行與 marketplace 版本落後成因
created: 2026-10-15
updated: 2026-12-24
verified: 2026-12-24
source: https://github.com/obra/superpowers
published: ""
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - agent-framework
  - claude-code
  - skill
---

`obra/superpowers` 是一套 agentic skills 框架：brainstorming → spec → 實作計畫 → subagent-driven development，內建 TDD、systematic debugging 等紀律 skill。選型定位與 README 層描述見 [[長跑-Agent-的目標定義與計畫工具]]；本頁補的是該頁標為「未核實」的**機制實作**與**使用面的可調性**。

> 證據強度：本頁主張除另標者外，皆為 2026-10-15 以 `gh` 直讀 GitHub 一手來源（repo 檔案、issue／PR 本文與維護者留言、release tag sha）＋本機外掛快取實查；未做跨 harness 實測。

## 注入機制：SessionStart hook

- `hooks/hooks.json` 只註冊一個 `SessionStart` hook，matcher 為 `startup|clear|compact`——每次開 session、`/clear`、壓縮後都會重新注入。
- `hooks/session-start` 把 `skills/using-superpowers/SKILL.md` **全文**包進 `<EXTREMELY_IMPORTANT>` 當 `additionalContext` 注入。全文核心是「有 1% 可能適用就 ABSOLUTELY MUST invoke」與 Red Flags 表。
- 腳本內**沒有任何跳過條件**（無 env var、不讀 settings），只依宿主（Claude Code／Cursor／Copilot CLI／Muse）切輸出格式；`claude plugin configure` 亦回報此外掛無可設定選項。
- 這條 1% 規則管的是**所有外掛的所有 skill**，不只 Superpowers 自己的（[#2299](https://github.com/obra/superpowers/issues/2299) 的實例：無關的 `deploy` 字眼被當成 Airflow skill 的強制觸發）。

社群對此的批評集中在「現行 Claude 模型照字面執行，導致一行小事也叫流程 skill」：[#2377](https://github.com/obra/superpowers/issues/2377)（開著，有對照實驗留言）、[#2487](https://github.com/obra/superpowers/issues/2487)（以 completed 關閉，但 v7.0.0 tag 的 `using-superpowers/SKILL.md` 第 11 行 1% 措辭仍在）、[#2514](https://github.com/obra/superpowers/issues/2514)。Matt Pocock 在 [[Matt-Pocock-用四項清單檢查-agent-skill]] 拿 Superpowers 當 model-invoked 路線的例子，和自己偏好的手動叫用對照：他的做法減少 agent 的 context 負擔，代價是自己要記得叫用。

但 #2377 的[對照實驗](https://github.com/obra/superpowers/issues/2377#issuecomment-5835169932)沒有測到過度觸發：315 個 session、3 個模型，一般問句都沒有叫出任何 skill。拿掉注入的代價反而明顯，該觸發的情境下 Opus 5.5 仍是 15/15，Sonnet 5 掉到 11/15，Fable 5.1 掉到 6/15；只把 1% 措辭換成溫和版則三個模型都維持 15/15。強度：單一第三方使用者以 6.4.1 做的唯讀單輪測試，每格 5 次，未涵蓋多輪對話；同一串也有反例，[v7.0.2](https://github.com/obra/superpowers/issues/2377#issuecomment-7609392476) 改一句話、[v7.1.0](https://github.com/obra/superpowers/issues/2377#issuecomment-7712860647) 問一般問題都叫出了流程 skill，皆為個案。

## 能不能關：沒有官方開關

**維護者立場（拍板）**：on/off 開關已多次被拒——[#938](https://github.com/obra/superpowers/issues/938) obra 答「不是外掛自己能控制的，Claude Code 本身能開關外掛」；[#951](https://github.com/obra/superpowers/issues/951)、[#1501](https://github.com/obra/superpowers/issues/1501) 以重複關閉，維護者 arittr 指出**官方支援路徑是直接叫 agent 別用，或寫進 CLAUDE.md**。加 `SUPERPOWERS_SKIP_SESSION_CONTEXT` env var 的 [PR #1006](https://github.com/obra/superpowers/pull/1006) 已關閉未合併。obra 另開的可設定性總追蹤單 [#2398](https://github.com/obra/superpowers/issues/2398) 收的是寫入路徑、流程參數、擴充 hook 點，**不含**關閉注入。2026-11 到 12 月維護者又重申同一立場：加跳過開關的 [PR #2668](https://github.com/obra/superpowers/pull/2668) 被 obra 關閉（「superpowers is supposed to auto trigger」），要求壓縮後不重新注入的 [#2715](https://github.com/obra/superpowers/issues/2715) 也被拒，[#2776](https://github.com/obra/superpowers/issues/2776) 則寫明停用外掛才是官方支援的關閉方式，想改 bootstrap 措辭要附改前改後的 eval（維護者留言一手；#2776 由 AI 代筆、經 arittr 核可）。所以叫 agent 別用或寫進 CLAUDE.md 只能壓制行為，要停掉注入，官方答案是停用整個外掛。

**實際可用的手段**（由硬到軟）：

| 手段 | 效果 | 代價 |
|---|---|---|
| `claude plugin disable superpowers@claude-plugins-official`（`--scope user／project／local`） | 整個外掛停用，含 skill | 要用時得再 enable；且見下方 hook 殘留疑慮 |
| 全域 `disableAllHooks: true` | 注入停止 | 連使用者自己與其他外掛的 hook 一起關，通常不可接受 |
| 清空快取中的 `hooks/hooks.json` | 只關注入、保留 skill | 外掛更新會裝成新版本目錄，hook 自動回來 |
| 本地 fork 成自有 marketplace、刪 `hooks/` | 只關注入、`superpowers:` 命名空間不變 | 失去自動更新，需自行同步上游 |
| 把 skills 搬進個人 skills 目錄 | 只關注入 | 失去 `superpowers:` 前綴，skill 間互相引用對不上，不建議 |
| CLAUDE.md 寫啟動條件（官方支援路徑） | 注入照舊，靠指示優先序壓制行為 | 每 session 仍付注入 token |

**hook 殘留疑慮（狀態不明）**：Claude Code 端曾有「`enabledPlugins` 設 `false` 後外掛的 SessionStart hook 仍觸發」的回報（[anthropics/claude-code#41919](https://github.com/anthropics/claude-code/issues/41919) 以 NOT_PLANNED 關閉、[#59496](https://github.com/anthropics/claude-code/issues/59496) 標重複）。#41919 與 #59496 所指的正本 [#58520](https://github.com/anthropics/claude-code/issues/58520) 都是機器人因久無活動自動關閉，不是官方判定不修，**是否已修查不到**——停用後開新 session 看開頭是否仍有 "You have superpowers." 即可確認。停用無效時先查設定優先序：使用者層設 `false`，但專案的 `.claude/settings.json` 等更高優先的來源設 `true` 時，外掛照樣載入，`claude plugin list` 會標出是誰覆蓋；只想對自己關掉專案啟用的外掛，用 `--scope local`（[官方文件](https://code.claude.com/docs/en/plugins/loading.md)一手，未實測）。

## 小需求能不能直接改：版本分水嶺

這是行為關鍵的版本差異，故保留版本號（來源：各版 tag 的 `skills/brainstorming/SKILL.md`）。

- **v6.3.0–v6.4.x：三路分流仍要核准。** 來自 [#2063](https://github.com/obra/superpowers/issues/2063) 的 Spike／Bounded／Architectural 路由。小改動歸 Bounded：不寫 spec、不寫 plan 文件，但必須先在對話中給簡短設計並**停下等使用者說 yes**，檔案明寫「approval is as hard a gate as an architectural one」；加上「拿不準就走較重路徑」與「This is too simple to need a design」紅旗，小需求易被拖慢。三路路由前的極端案例見 [#2079](https://github.com/obra/superpowers/issues/2079)（一段規則修改產出 3,061 行、約 10 小時）。
- **v7.0.0 起：需求完整就直接做。** brainstorming 第一步改為自問「我對對方要什麼知道多少」——需求本身已含所有要素（例：「把 icon 改成 cornflower blue」）即為 quick, clear task，「Do it, and say what you did」；缺要素才開始對話，且第一則訊息須告知「想跳過提問直接開工就說一聲」，對方說了 brainstorming 即結束。
- **v7.0.1 起：有缺要素就要走到設計文件核准。** 需求完整即直接做的分支仍在；但只要缺非瑣碎要素，且對方沒有選擇跳過，實作前必須依序：提出做法讓使用者選、寫設計文件（小改動也要短版）、取得核准、進 writing-plans。v7.0.2 再改為：若寫第一則訊息時已無未決事項且只有一種合理做法，前三步合併在同一則訊息，核准後仍要寫短版設計文件並進 writing-plans。跳過提議改為只在 brainstorming 自行啟動時才附，使用者點名要 brainstorming 就不附。（[release notes](https://github.com/obra/superpowers/blob/main/RELEASE-NOTES.md) 與 v7.0.2 的 [SKILL.md](https://github.com/obra/superpowers/blob/v7.0.2/skills/brainstorming/SKILL.md) 一手，2026-11-30 讀，未實測）**已被取代（2026-12-24）**：這套要求只適用到 v7.0.2，v7.1.0 對小改動又放寬，見下條。
- **v7.1.0 起：小改動核准一次就能做。** 整個改動放得進一則訊息時，agent 直接貼出要改的內容，使用者說 yes 就動手，不寫設計文件也不寫 plan；全新、單檔、缺的細節都有明顯預設值的獨立工具則直接做完，再說明選了哪些預設。放不進一則訊息的小改動仍要短版設計文件、核准、進 writing-plans。
  - brainstorming 自行啟動時，第一則訊息不再提示可以跳過提問，改在問題後附上一份建議設計；回覆同意等於核准做法與設計，仍會寫短版設計文件並進 plan。想整個跳過，要自己說「跳過提問」或「直接做」。（[v7.1.0 SKILL.md](https://github.com/obra/superpowers/blob/v7.1.0/skills/brainstorming/SKILL.md) 與 [release notes](https://github.com/obra/superpowers/releases/tag/v7.1.0) 一手，未實測；官方 marketplace 供應的版本可能較舊，見下節）
- 注意：bootstrap 的 1% 規則到 v7.1.0 仍在（`using-superpowers/SKILL.md` 在 v7.0.0、v7.0.2、v7.1.0 內容完全相同），所以 brainstorming 仍會被叫起來，差別是叫起後對小需求放行。僅核對了 brainstorming 與 using-superpowers 兩檔，v7 其他 skill 的變動未查。

## 官方 marketplace 為何落後上游

- `anthropics/claude-plugins-official` 的 `marketplace.json` 以 **commit sha 釘選**每個外掛；作者發新版不會自動傳到使用者端。
- 更新靠 `github-actions[bot]` 驗證（`claude plugin validate`）後開 bump PR，PR 說明明寫「not auto-merged by default」，需 Anthropic 人工審核合併。Superpowers 歷次 bump（如 [#5253](https://github.com/anthropics/claude-plugins-official/pull/5253)）都走此流程。
- 該 repo 曾停用每夜 bump workflow，改由員工分批手動追版本（[#6284](https://github.com/anthropics/claude-plugins-official/pull/6284) 說明）；落後幅度因此可能拉長。**已被取代（2026-12-24）**：bump workflow 自 2026-12-07 起又被手動停用（GitHub API 狀態 `disabled_manually`），之後沒有新的 bump PR，上一條的更新流程目前停擺。該 repo 的 [README](https://github.com/anthropics/claude-plugins-official/blob/main/README.md) 也改寫為 `marketplace.json` 對第三方外掛逐步退場、最後只留 Anthropic 自家外掛，第三方外掛改在 claude.ai 提交並由那裡供應（官方一手）。README 沒給時程也沒點名 Superpowers，但據此推論，這個來源的 Superpowers 日後可能停更或被移除。
- OpenAI 端同理：Codex 版落後時 obra 回「There's a manual review process on the OpenAI side」（[#1790](https://github.com/obra/superpowers/issues/1790)）——作者自己也只能等。
- **狀態快照（2026-10-15）**：官方 marketplace 釘在 v6.4.1（sha `5bf4e78`），v6.4.2 未曾上架（推斷為手動追版空窗期被略過，無明確紀錄）；bump 到 v7.0.0 的 [#6565](https://github.com/anthropics/claude-plugins-official/pull/6565) 10/13 開出、`REVIEW_REQUIRED` 待審。Superpowers 作者在 [#6365](https://github.com/anthropics/claude-plugins-official/issues/6365)（2026-10-06）公開催更 v6.4.2，並說收到大量使用者抱怨。**已被取代（2026-10-29）**：#6565 已於 2026-10-16 合併，官方 marketplace 現釘在 v7.0.0（sha `bb92a77`，與 v7.0.0 tag 相符）；上游 2026-10-21 已發 v7.0.1，對應 bump PR [#6847](https://github.com/anthropics/claude-plugins-official/pull/6847)（`bb92a777` → `b739a8af`）仍待審——人工審核造成的落後模式依舊（`gh pr view`、`gh api` 直讀一手）。**已被取代（2026-11-30）**：#6847 於 2026-11-12 未合併關閉，同日改由 [#7097](https://github.com/anthropics/claude-plugins-official/pull/7097) 從 `bb92a777` 直接合併到 `22f0b463`（與 v7.0.2 tag 相符），跳過 v7.0.1；查核當日與上游最新 release 無落差（`gh pr view`、`gh api` 直讀一手）。**已被取代（2026-12-24）**：落差再現，上游 2026-12-12 發布 v7.1.0，官方 marketplace 仍釘 `22f0b463`（v7.0.2），也沒有對應的 bump PR（`gh api` 直讀一手）。[claude.com 外掛頁](https://claude.com/plugins/superpowers)標示 v7.1.0，但同頁的安裝指令裝的是這個 marketplace，別拿頁面版本判斷會裝到哪版。此快照會過期，自行確認方式：

```bash
# 官方 marketplace 目前釘的 sha
gh api repos/anthropics/claude-plugins-official/contents/.claude-plugin/marketplace.json --jq .content \
  | base64 -d | jq '.plugins[] | select(.name=="superpowers") | .source.sha'
# 某 release tag 對應的 sha
gh api repos/obra/superpowers/commits/<tag> --jq .sha
```

合併後才跑 `claude plugin marketplace update claude-plugins-official` → `claude plugin update superpowers@claude-plugins-official`；未合併前跑了不會有變化。

不想等官方 marketplace，可改用作者自己的：`/plugin marketplace add obra/superpowers-marketplace`，再 `/plugin install superpowers@superpowers-marketplace`（[上游 README](https://github.com/obra/superpowers/blob/main/README.md)）。它的[條目](https://github.com/obra/superpowers-marketplace/blob/main/.claude-plugin/marketplace.json)沒有釘 sha，v7.1.0 發布當天就跟上。代價是 Anthropic 不審核、自動更新預設關閉；也要先停用 `@claude-plugins-official` 那份，因為兩份同名外掛同時啟用時只有一份的 hook 會註冊（[官方文件](https://code.claude.com/docs/en/plugins/loading.md)）。以上皆一手文件，未實際安裝驗證。

## 其他

- 非官方精簡分支 [Superpowers Lite](https://github.com/nanyumeng/superpowers-lite)（以 v6.1.1 為基底的 skills overlay），未評估品質。
- 外掛在 `hooks/hooks.json` 用 `${CLAUDE_PLUGIN_ROOT}`、`SKILL.md` 正文則用裸相對路徑，屬 [[Agent-Skill-腳本路徑的規範與實況]] 統計中的 plugin 型樣本。
