---
title: OKF 與本 vault 的相容性
description: Open Knowledge Format 對本 vault 的適用邊界：內部維持 Obsidian LLM Wiki，未來需要交換時再建立 OKF 匯出層
created: 2026-07-11
updated: 2026-12-24
verified: 2026-12-24
source: https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md
parent: "[[wiki/01.index]]"
tags:
  - wiki
  - knowledge-graph
  - obsidian
---

# OKF 與本 vault 的相容性

[Open Knowledge Format（OKF）草案](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md)（2026-07 查證時為 0.1、仍處 draft，確切版本回查上游 spec；**已被取代（2026-09-17）**：上游已為 v0.2 並自述取代 v0.1，標題不再帶 Draft 字樣，但未見明確宣告脫離 draft；**已被取代（2026-11-30）**：規格已搬到獨立組織的 [open-knowledge-format](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md)，現行為 v0.3，舊的 knowledge-catalog `okf/` 是凍結副本、官方要求停用，中間的 GoogleCloudPlatform/open-knowledge-format 也已標 deprecated）定義可供人與 agent 讀寫、交換的 Markdown 知識 bundle。它與本 vault 的 [[LLM-Wiki-知識管理模式]] 在 Markdown、YAML frontmatter、Git、索引與交叉連結上方向一致；但它面向跨組織的知識目錄交換，不是持續綜合原始來源的私有 LLM Wiki。

## 對照

| OKF 慣例 | 本 vault 現況 | 判斷 |
|---|---|---|
| `title`、`description`、`tags` | 已採用 | 保留 |
| directory index 供漸進揭露 | `wiki/01.index.md` | 保留；不改為保留檔名 `index.md` |
| 標準 Markdown links | 內部以 Obsidian wikilink 為主 | 只在未來匯出時轉換 |
| 每個 concept 必填 `type` | 以摘要、實體、概念、比較、綜合頁作慣例分類，未寫入 frontmatter | 現階段不補，避免沒有消費者的維護成本 |
| `timestamp`（ISO 8601 datetime） | `updated`（日期） | 匯出時映射，不改內部 schema。**已被取代（2026-10-07）**：v0.2 以 `generated: { by, at }` 取代 `timestamp`（SPEC §13.1 列為 breaking change），且[上游 PR #323](https://github.com/GoogleCloudPlatform/knowledge-catalog/pull/323) 規定 timestamp 值須為帶 offset 的 ISO 8601 datetime、純日期會被 consumer 忽略（一手 SPEC／PR 原文）。**已被取代（2026-12-24）**：純日期無效只適用於 2026-08 修訂後的 v0.2；v0.3 又接受純日期，固定解讀為該日 UTC 00:00，仍無效的是「有時間但沒有 offset」的值（[SPEC §5、§13.2](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md)，一手）。`generated` 取代 `timestamp` 這點不變 |
| `verified`（驗證事件清單，每筆必填 `by` 與 `at`） | `verified`（選填，單一日期） | 同名但形狀不同，不能直接照搬：缺 `by` 或 `at` 的事件會被 consumer 忽略，照搬日期的頁面仍會算成 unverified。匯出時轉成 `{ by, at }`；agent 核對的不可填 `human:`，否則會被當成人工審過，且 `at` 早於 `generated.at` 的事件不計入信任層級（[SPEC §5.2、§5.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md)，一手；照搬的後果由規則推得，未實測） |
| `# Citations` | 主來源放 frontmatter `source`，多來源可就地連結 | 重要外部主張可採用，非全庫遷移條件。**已被取代（2026-10-07）**：v0.2 改由 frontmatter `sources`（含 author、usage_count、last_modified 等 credibility signals）取代 body 的 `# Citations`（SPEC §13.1，一手）；v0.2 另新增 `status`、`stale_after`、`verified` 等欄位，`type` 仍是唯一必填 |

## 決定（2026-07-11）

**不將 `wiki/` 遷移為 OKF bundle，也不全面加入 `type` 或雙寫連結。** 現有結構服務 Obsidian 圖譜、raw write-once 證據鏈與 agent 綜合流程，直接套用 OKF 的互通性成本目前沒有明確受益者。

**保留 OKF 作為未來的匯出 profile。** 若需要讓外部 agent、工具或組織消費選定知識時，另建獨立 bundle（對應 [[跨專案第二大腦整合模式]] 的「模式 5：可攜知識 bundle」對外交換邊界層）：映射既有 `title`、`description`、`tags`、`updated`，補 `type`，將 wikilink 轉成 bundle-relative Markdown links，並保留來源 citation。（2026-10-07 補，對齊 v0.2：`updated` 是純日期，匯出時要轉成帶 offset 的 datetime 填進 `generated.at`；來源寫進 frontmatter `sources` 而非 body `# Citations`。不遷移的決定本身不變。**已被取代（2026-12-24）**：在 v0.3 下，`generated.at` 填純日期也有效，轉成完整 datetime 只是建議（SHOULD），因為 consumer 要拿它和 `verified` 的時間比先後；真正必填的是 `generated.by`，不能只映射日期（[SPEC §5、§5.2](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md)，一手）。來源寫進 `sources` 的部分不變。）這不改動內部 wiki，也不影響 [[LLM-Wiki-生態實作比較]] 已拍板的不採 nvk 雙連結決定。

## 重新評估條件

- 要公開或交付一組 wiki 知識給非 Obsidian 消費者。
- 外部 agent 或工具要求可驗證的標準 bundle。
- OKF 結束 draft，且出現實際的消費工具或交換案例。（2026-09-17：前半疑似接近觸發——v0.2 標題已無 Draft；後半「實際消費工具或交換案例」未查，條件尚不算滿足，本頁決定不變。**已被取代（2026-11-30）**：後半已有實例——OpenClaw 的 [`wiki okf import`](https://github.com/openclaw/openclaw/blob/main/docs/cli/wiki.md) 可把未打包的 OKF bundle 匯入成 wiki concept 頁（一手文件，未實測）；前半見下節重判。）

## 重新評估（2026-11-30）

**維持不遷移、也不先做匯出層。** 依據為現行 [SPEC v0.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md) 原文：

- 「結束 draft」這個條件問錯了：規格沒有 draft／stable 之分，真正的穩定度界線是 1.0。**已被取代（2026-12-24）**：前半句不對，規格各版定稿前會標 draft，v0.3 的標記已在 [2026-11-18 移除](https://github.com/open-knowledge-format/open-knowledge-format/commit/f097ae8ef309be3fafbe5cd2db21f135ac2d6bd1)，所以「結束 draft」其實已滿足（官方 repo commit，一手）；後半句仍成立，定稿不代表跨版相容，相容性要到 1.0 才有保證。§12 明訂 1.0 之前 minor 版可含 breaking change，v0.1→v0.2、v0.2→v0.3 都各有兩項（後者是 path 欄位改從所在檔的目錄解析、只有現行的 verification event 才計入 trust tier）。現在建匯出層，每次改版都要跟著改。
- 工具面已有實例（OpenClaw 匯入），但前兩個條件都沒發生：沒有要交付給非 Obsidian 消費者，也沒有外部工具要求 bundle。有工具能讀，不等於本 vault 有人要讀。
- 日後真要匯出，不必從零寫匯出層：官方 repo 附有 [`okf-generate`](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/skills/okf-generate/SKILL.md)（產生、更新、遷移 bundle，並附驗證腳本）與 [`okf-consume`](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/skills/okf-consume/SKILL.md)（從 bundle 回答問題並回報信任層級與新鮮度）兩個 Agent Skills，可裝進 Claude Code、Codex、Antigravity。兩者仍屬早期版本，驗證腳本還有[未修的崩潰問題](https://github.com/open-knowledge-format/open-knowledge-format/issues/32)（官方 README 與 repo 一手，未實測）；這只降低匯出成本，不改變不遷移的決定。

**第三個條件改寫為**：OKF 到 1.0，**且**有具體消費者要讀本 vault 的內容。只滿足其一不再觸發重評。

## Citations

[1] [Open Knowledge Format Specification](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md)（2026-12-24 讀取時為 v0.3；上文對照表中的 v0.2 敘述讀自舊 repo，`timestamp` 與 `# Citations` 被新欄位取代這兩項在 v0.3 附錄 B 仍成立，時間格式則以 v0.3 §5 為準；本頁 2026-07 初稿依 v0.1 Draft 查證，後續對齊 v0.2 之處已就地標日期）
