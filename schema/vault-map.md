---
title: Vault Map
created: 2026-04-15
updated: 2026-11-30
tags:
  - index
---


## schema 層治理檔

> `AGENTS.md` 因 harness 從 repo root 自動載入而留在 root；敘述文件 `SYSTEM-DESIGN.md` 與本檔已移入 `schema/`。CWD 契約的哨兵檔是 `schema/vault-map.md`（本檔）——此路徑只存在於本 vault，能同時擋「不在 root」與「跑錯 repo」。
>
> **本表是 schema 各檔職責的單一權威清單。** 新增／移除 schema 檔只改這裡；`AGENTS.md`、`SYSTEM-DESIGN.md` 概念性提及即可，不重列檔案清單（避免像過去 `BACKLOG.md` 那樣一處新增、他處漏同步的漂移）。

| 檔案 | 職責 |
|---|---|
| `AGENTS.md`（root） | schema：agent 維護規則、三層架構、Ingest/Query/Lint、寫入慣例；`@` 匯入 `MEMORY.md` |
| `schema/SYSTEM-DESIGN.md` | 設計取捨：Karpathy LLM Wiki 定位、刻意不做的事、skill 升級判準 |
| `schema/vault-map.md` | 本檔：全局導航與 tag 查詢地圖 |
| `schema/MEMORY.md` | 有界跨 session 操作記憶：skill 升級訊號追蹤、待辦開放問題（非治理規則、非 wiki 內容；checked-in 進 repo，是 vault 唯一跨工具可攜的操作記憶載體） |
| `schema/BACKLOG.md` | `vault-lint` 待處理清單，用法見該檔開頭 |

## 資料夾索引

> 路徑以 repo root 為基準（即 vault root）。agent 維護 `raw/` + `wiki/`。

```
.
├── schema/      — schema 層：SYSTEM-DESIGN.md（運作總綱）、vault-map.md（本檔，導航）、MEMORY.md（跨 session 操作記憶）、BACKLOG.md（lint 待處理清單，agent 每輪讀回來約束自身行為）；AGENTS.md 因 harness 自動載入留 root
├── raw/         — 原始來源，write-once。agent 可新增、不可修改，事實來源
│   ├── clippings/ — 使用者以 Web Clipper 或手動放入的來源（01.index.md + 清單.base 索引；agent 不主動消化，使用者明指才處理）
│   └── fetched/   — agent 依使用者提供 URL 擷取的來源（01.index.md + 清單.base 索引；落地後直接 ingest）
└── wiki/          — 活知識庫：agent 綜合 raw 維護的摘要/實體/概念/綜合頁（01.index.md 為內容目錄，每次 ingest 更新；02.index-ai-engineer.md 為 AI Engineer 單場演講的子索引）
```

## 外部私人筆記

私人筆記已於 2026-10-13 移出本 repo。以下連結僅供使用者回看，操作邊界見 `AGENTS.md`。

- [Obsidian 搬入筆記](https://app.notion.com/p/3f888d8b63ed818aac70e7035b8ed7c5) — 已遷移的私人筆記，入口附原始路徑與 Notion URL 對照。
- [技術筆記](https://app.notion.com/p/0b16cf656c334d859fa477a953078bda) — tmux、git archive 保留原頁與 URL。

## 已移除資料的歷史快照

2026-10-13 本地清理已完成；以下固定於刪除前 commit，不是現行維護入口。

- [自動產物](https://github.com/lllloo/obsidian-memory/tree/4451380c31878fd7aaeeae2efcbb4a55bdb59a08/feeds) — 原 YouTube 筆記、GitHub 追蹤看板與 digest。
- [HTML 架構圖與讀本](https://github.com/lllloo/obsidian-memory/tree/4451380c31878fd7aaeeae2efcbb4a55bdb59a08/docs/architecture) — 原呈現層快照。
- [Repo-local skill](https://github.com/lllloo/obsidian-memory/tree/4451380c31878fd7aaeeae2efcbb4a55bdb59a08/.agents/skills) — 退場三個 skill 的實作；現行只保留 `vault-lint`。

## Tag 查詢指南

| 主題 | Tags | 位置 |
|------|------|------|
| Claude Code 實作 | `claude-code` | `raw/` + `wiki/` |
| AI Agent 工作流 | `ai-agent` `agent-framework` `harness` | `wiki/` |
| 記憶系統 / Context | `memory`（僅 `wiki/`）、`context-engineering` | `wiki/` |
| RAG / 知識圖譜 | `rag` `knowledge-graph` | `wiki/` |
| Obsidian 操作 | `obsidian` | `wiki/` |
| LLM 定價 / coding agent | `llm-pricing` `coding-agent` | `wiki/` |
| 人類 PKM 方法論 | `pkm` `second-brain` | `wiki/` |

wiki 尚在成長，新主題頁隨 ingest 補入 `wiki/01.index.md`；查詢先讀該內容目錄再鑽細節。
