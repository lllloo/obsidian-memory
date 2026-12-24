---
title: Agent Memory
created: 2026-07-09
updated: 2026-12-24
tags:
  - meta
---

# Agent 跨 Session 記憶

只保留跨 session 仍有效的操作狀態、勿重複提議的決定與重開條件，不作例行摘要精簡。決策理由與已結案歷史回查 git；治理規則放 AGENTS.md／SYSTEM-DESIGN.md。此檔進 repo，供各 AI 工具共用；Claude Code 以 `@` 匯入，其餘工具手動讀取。

## 上限

正文（不含本節與 frontmatter）不超過 40 行。agent 發現需延續的狀態即時維護；超過上限時合併或刪除過時條目，不擴大上限。

## Skill 升級訊號候選

判準見 [SYSTEM-DESIGN.md](SYSTEM-DESIGN.md)「Skill 升級訊號」。

- **活躍候選（2026-11-09 已提議，待使用者決定）**：全庫時效核對已手動跑 8 輪（2026-09-17 兩輪、10-07、10-14、10-29、11-30、12-24 兩輪），達門檻。第 8 輪應使用者要求掃完全部 249 頁：每批一個 agent 查、另一個獨立查核後才寫入，最後再由沒參與的 agent 複審 diff（複審在 242 頁中再修了 97 頁，這步不能省）；共 261 個 agent、約 5,400 萬 token，下一輪應改用 `verified` 日期縮小範圍。第 7 輪改成只挑 10 頁（入鏈 4 以上、`updated` 最舊、主題易變），每頁一個 subagent 對照一手來源並寫 `verified`，7 頁有主張被取代。提議方向：先查入鏈多且久未更新的核心頁，並與「整理」輪合併。前提缺口已補（2026-12-24）：frontmatter 新增選填的 `verified` 記最後核對日，下一輪時效核對起開始寫，累積後才能據以縮小範圍。依據見 `wiki/AI-自主整理知識庫的機制.md`。使用者婉拒時移到「勿再提議」。
- **整理輪試跑中**：使用者在 session 內說「整理」就跑——AI 跑偵測、挑最多 3 項、每項一個 commit、不動的裁決記進 BACKLOG「Agent 已判」。已跑 2 輪（2026-11-09；2026-12-24 應使用者要求擴大到全庫 242 頁，同主題的頁放同一批看，能抓出單頁看不到的矛盾）；累計 3 輪且形成固定套路才提議 codify。

- **固定題組量測試跑中**：題組與跑法在 `.agents/skills/vault-lint/evals/query-eval.json`，已跑 2 輪（皆 2026-12-24；第 2 輪加了不給資料、只給 raw 兩組對照）。只手動觸發、不作 commit gate；累計 3 輪且形成固定套路才提議 codify。

以下只留重開條件：

- deep-research 回存不另開 skill；僅在回存成為每週例行、或出現 AGENTS.md 未涵蓋的專屬流程時重評。
- 貼 URL ingest 沿用 AGENTS.md 與全域 `defuddle`，落地前跑 `fetch_check.mjs` 自檢漏節（2026-12-24）；日後明確要做網頁版 ingest skill 才重開。

## 操作約束與待追蹤項

- 新增資料夾一律全小寫；目前不新增。
- **勿重複提議**：`.gitignore` 不補 `.env`／金鑰規則；Obsidian Git bundle 維持 tracked，供換機使用。
- **勿再提議**：lint／BACKLOG 不加執行心跳或「上次執行」欄，無發現的一輪零檔案變更；語意層不加獨立 refuter，review 靠事後 GitHub diff。
- `vault-lint` 本身不碰 git；雲端 routine 已停用，目前只手動觸發，由呼叫端 agent commit／push。原 trigger `trig_018QPWmi5K8hiV7ghMvKnTU9` 留作重啟參照。
- **運行模式定為「使用者開 session、agent 在 session 內自主」**（2026-10-16 拍板），不無人值守。若日後要改回排程，重開前須先補：lint 單輪改動頁數上限（超過就停並進待你決定）、呼叫端只 add 本輪寫入清單、rebase 衝突就停不 push、待你決定的通知管道（需使用者拍板，不得走已移除的 Discord 或心跳欄）。
- **研究結果回存 wiki 由 agent 自行判斷**（2026-10-15 使用者指示）：deep-research／Query 結束後不再問「要不要存」，值得就直接回存並在回覆中告知。
- **跨 repo 的實作回該 repo 做**：本 vault 只存跨專案通用知識，不寫他 repo 的實作細節或專案狀態。
- **playbook**：獨立私人 repo＋`lllloo/skills` 的 `/playbook` skill；查時掃檔名／title／description，不建索引；寫時 AI 開分支送 PR，由使用者審後合。只手動觸發，勿提議全域規範自動查；實作在那兩個 repo，本 vault 無跨專案查詢入口。
