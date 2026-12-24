---
title: BMAD v6 與 v7 流程差異
description: 對照 BMAD Method 早期 v6、後期 v6 與 v7 的規劃、實作、狀態追蹤和遷移方式，並列出升級前須確認的相容性斷點
created: 2026-11-30
updated: 2026-12-24
verified: 2026-12-24
source: https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md
published: 2026-11-29
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - agent-framework
  - ai-agent
---

# BMAD v6 與 v7 流程差異

**強度**：行為描述直讀官方 repo（v6.8.0、v6.12.4、v7.0.1、v7.3.0 的文件與 skill 檔），high；未實際安裝跑過。效果宣稱沒有獨立證據，見 [[AI-自主工作流的實證檢驗]]（同類 spec-driven 工具的證據檢驗）。

## v6 不是單一流程

實作段的大改發生在 v6.11，不是 v7：

| | v6.10 以前 | v6.11–6.12 | v7 |
|---|---|---|---|
| 實作 | create-story → dev-story → code-review | build → code-review | build（內建自審），另有獨立 code-review；v7.3 起 build 改用 `bmad-agent-dev` |
| 小改 | `bmad-quick-dev` | `bmad-build` | `bmad-build`；v7.3 起改用 `bmad-agent-dev` |
| create-story／dev-story | 正式流程 | deprecated，點名仍可跑 | 移除 |
| 就緒檢查 | `bmad-check-implementation-readiness` | 併入 sprint-planning | 兩者都移除，規劃由 Sofia 接手 |

## v7 的流程

Clarify → Plan → Build and verify → Learn and adjust。從手上有的輸入進場，不必走完。

- **Clarify**：Mary 寫 brief、PRFAQ、business case。
- **Plan**：John 寫 PRD、Sally 做 UX、Winston 定架構，三者與 Mary 都跑在 `bmad-facilitate` 上；Sofia（PO，`bmad-agent-po`）寫 ticket、切 epic／story。
- **Epic inception**：epic 開工前才展開它的 story 並預設寫成完整 story 檔，後面的 epic 保持粗略。
- **Build**：Amelia 帶 `bmad-build`（互動）或 `bmad-build-auto`（無人值守，一次一個 story）。**已被取代（2026-12-24）**：v7.3 起兩者都 deprecated，點名仍會跑舊流程，官方計畫之後改成轉發再移除；新的入口是直接叫 Amelia，`bmad-agent-dev`（互動）或 `bmad-agent-dev auto`（無人值守），加 `orchestrate` 可在同一個 session 協調整個 epic（[CHANGELOG](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md)、[無人值守](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/build/autonomous-development-loops.md)；官方文件一手、未實測）。
- **Learn**：全部 story 完成後跑 retrospective 得到 verdict，再由 Sofia 關 epic。

## 主要差異

- **追蹤**：`epics.md`＋`sprint-status.yaml` 換成 ticket tree（program／initiative／epic／story），每層資料夾用 `tickets/tickets.toml` 排序，story 狀態放在 `story-*-plan.md`。**已被取代（2026-12-24）**：v7.3 起 `bmad-agent-dev` 把狀態與驗收證據寫進 `story-*-result.md`，舊的 plan 檔仍可讀、可續用；自製腳本或看板若只掃 `*-plan.md`，會漏掉新的 story（[Ticket Tree](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/ticket-tree.md)；官方文件一手）。也可接 GitHub Issues、Jira、Linear、Notion 等。
- **進度總覽**：沒有 `sprint-status.yaml` 那種單一進度檔；`tickets.toml` 不含狀態。要看全貌跑 `_bmad/method/scripts/tickets.py status [dir]`（輸出 JSON，含各層彙總 counts 與 drift 警告），或 `tickets.py next` 列出可細化、可開工、進行中、卡住的項目；也可直接問 Sofia「what's next?」。有人在 [#3290](https://github.com/bmad-code-org/BMAD-METHOD/issues/3290) 要求做視覺化介面，維護者回應：v7 可接 GitHub Issues、Jira、Linear、Trello 看進度，未來也許會做 UI，但目前沒排；社群有 Orca 外掛 [BMAD Tickets Viewer](https://github.com/bmad-code-org/BMAD-METHOD/discussions/3285) 把 ticket store 畫成看板。狀態值：`draft`、`ready-for-dev`、`in-progress`、`blocked`、`in-review`、`built`、`done`、`dropped`；v7.3 起 `in-review` 只由已 deprecated 的 build skill 或遷移寫入，`draft` 也屬舊值，但遷移時沒通過驗收條件比對的 story 仍會停在 `draft`（[升級指南](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/upgrade-from-v6.md)）。
- **完成權**：v6 的 code-review 在問題都處理後可把 story 改成 `done`。v7 的 build 停在 `built`，code-review 不改狀態，只有人或 orchestrator 能標 `done`。
- **build 路徑**：v7 依預估大小選 `oneshot`（100 行以下，不停下來等核准；動到超過 5 個檔且不單純時會考慮升為 `full`）或 `full`（核准計畫後才動手）。**已被取代（2026-12-24）**：這套選路只剩 deprecated 的 `bmad-build`／`bmad-build-auto` 使用。v7.3 的 `bmad-agent-dev` 拿到 ticket、story 或 spec 就直接動手，不先寫程式計畫；只有互動模式下的純文字需求，才會先寫短 spec 等你同意。人工把關因此要提前到核准 story，或在指令裡寫明 `Halt after planning.`（[Build a Change](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/build/build-a-change.md)、[契約文件](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/autonomous-loop-contract.md)；官方文件一手、未實測）。
- **審查深度**：改為 `none`／`quick`／`thorough`／`auto`；build 預設 `quick`，code-review 預設 `thorough`。**已被取代（2026-12-24）**：v7.3 起深度改為 `low`／`medium`／`high`，Amelia 內建審查與獨立 code-review 都預設 `medium`，`none` 預設只有 Amelia 能用。沒設定過深度的專案，獨立 code-review 會從 `thorough` 降為 `medium`，想維持原深度要明設 `high`（[Review a Change](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/build/review-a-change.md)；官方文件一手）。v6 的 Acceptance Auditor 在 v7 已移除。
- **入口**：`bmad-help` 換成 `bmad`（問下一步、setup、更新、遷移）。
- **變更需求**：`bmad-correct-course` 併入 Sofia。

## 升級前須確認

- 舊 skill 名的 shim 全數移除，設定也不再讀 `_bmad/bmm/config.yaml`；自製 skill 若依賴 create-story／dev-story、sprint-status 或這份設定會失效。
- 自訂檔出現未宣告的 key，或仍設 `review_layers`，渲染會直接停止。v7.3 起，為 code-review 自訂過的 `quick_lenses`／`thorough_lenses` 也會擋住啟動，要用 `bmad-customize` 改成 `medium_lenses`／`high_lenses` 並核對 reviewer ID（[Review a Change](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/build/review-a-change.md)；官方文件一手）。
- 升到 v7.3 後，`bmad-agent-dev` 不讀舊的 `_bmad/custom/bmad-build*.toml`，相容的設定要用 `bmad-customize` 搬到 `bmad-agent-dev.toml`；它預設會自動做本地 commit，不想要就設 `commit = "none"`。`bmad-qa-generate-e2e-tests` 也已退場，改用 Amelia 的 `TEST`（[CHANGELOG](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md)、[設定檔](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmad-agent-dev/customize.toml)；官方一手）。
- 外部 v6 module 還沒出 v7 版的專案，官方建議留在 v6。v6.12 仍在 `V6.12` 分支修 bug，用 `npx bmad-method@6 install`。
- 遷移跑 `bmad setup` 再 `bmad migrate method`：先備份、提出計畫等核准。進行中的 story，官方預設是先在 v6 做完。`done` 保留 `done`，`review` 轉 `in-review`，不會改標 `built`。
- 該不該遷移要看現況：官方只建議 v6.5–6.12 且想保留規劃檔的專案遷移，v6.0–6.4 建議等 epic 交界直接用 v7 重開，epic 做到一半的先做完整個 epic 再遷移（[升級指南](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/upgrade-from-v6.md)；官方文件一手）。遷移前先升到 v7.3 以上較穩妥：v7.2.1 修掉折疊 spec 資料夾時的資料遺失，v7.3 起才逐條比對 story 驗收條件（修正內容見 [CHANGELOG](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md)；版本建議是據此推論，非官方原話）。
- `bmad-build-auto` 搭 tracker 有限制：無人值守要求 ticket 放在 repo store。**已被取代（2026-12-24）**：v7.3 的 `bmad-agent-dev auto` 沒有這條前提，用 Jira、Linear 等 tracker 時會把狀態寫進本地 result 檔；但不會在背景同步，tracker 上的狀態仍要透過 Sofia 更新（[契約文件](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/autonomous-loop-contract.md)、[tracker 對應](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/map-your-tracker.md)；官方文件一手、未實測）。

來源：[CHANGELOG](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md)、[How BMad Works](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/start/how-bmad-works.md)、[Ticket Tree](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/ticket-tree.md)、[Build a Change](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/build/build-a-change.md)、[無人值守](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/build/autonomous-development-loops.md)、[遷移規則](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmod-method/migration-1.toml)。選工具的判準見 [[長跑-Agent-的目標定義與計畫工具]]。
