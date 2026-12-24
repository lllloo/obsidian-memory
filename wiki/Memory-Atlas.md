---
title: Memory Atlas
description: 廠商中立的 agent memory 框架目錄，每條事實附來源與日期；本 vault 用它取代重複搜尋同一批 markdown 記憶工具
created: 2026-07-21
updated: 2026-12-24
verified: 2026-12-24
source: https://www.memoryatlas.dev/families/filesystem-markdown
parent: "[[wiki/01.index]]"
tags:
  - wiki
  - ai-agent
  - memory
---

# Memory Atlas

agent memory 框架的**廠商中立目錄站**，自述規範是「每個事實與數字都附帶來源和日期」，並明言「git history 即 audit log」（網站自述；網站上找不到目錄本身的公開 repo 連結，這份 git 歷史無法從外部核對）。收錄本頁的用途很實際：**取代日後重複搜尋同一批工具**——本 vault 已在 2026-07 多輪研究中反覆搜到相同的 markdown 記憶工具群，有一份帶欄位的中立清單可省掉重跑。

**強度**：目錄站、非實測 benchmark；提供的是 star 數、授權、自建難度這類可查證的中繼資料，不是效果比較。**已被取代（2026-12-24）**：該站仍不自己跑 benchmark，但有彙整別人的效果數據，[benchmarks 頁](https://www.memoryatlas.dev/benchmarks)並列 LoCoMo、LongMemEval、BEAM 的已發表分數，每列附 backbone、embedder、來源與可信度標記，可用來分辨廠商自報與他人重跑。設定不同的分數不能直接比（該站自己也這樣提醒），標為 Independent 的列目前都是競爭專案重跑，不等於中立第三方；markdown 家族目前只有 ByteRover 有分數，且都是自報（官方頁面一手）。

家族頁標示 `Last verified 2026-06-28`、`vendor-neutral catalog`（2026-07-21 實查確認），但這個日期一直沒有更新，不能拿來判斷資料新舊。要看各工具卡片自己的核對日：2026-12-24 查看時，markdown 家族 11 張卡片都是 2026-12-01，來源區列有每月重新核對的紀錄（例：[ReMe 卡片](https://www.memoryatlas.dev/frameworks/reme)）。

## filesystem / markdown 家族收錄

九個系統（2026-07-21 快照；2026-09-17 回查已增為 11 個，新增 GBrain 與 Acontext，原九個仍在列，下表未擴充；2026-12-24 仍是 11 個，但其中 ByteRover 與 Acontext 已停止維護，實際可考慮的是 9 個），每條附 GitHub star 數、授權（AGPL-3.0／Apache-2.0／MIT／ELv2 等）、自建部署難度（trivial／moderate／heavy）、付費選項與適用情景。Acontext 的 [README](https://github.com/memodb-io/Acontext) 明言不再維護、repo 已封存；挑工具前先看卡片上有沒有 Dormant／Deprecated 標記。GBrain 已見於 [[Garry-Tan-用-skill-檔與公司記憶庫組織-agent-工作]]。

| 系統 | 出處 | 本 vault 既有涵蓋 |
|---|---|---|
| OpenViking | Volcengine | 未涵蓋 |
| ByteRover | — | 未涵蓋；開源 CLI 的 [repo](https://github.com/campfirein/byterover-cli) 已封存唯讀，[該站標為 Deprecated](https://www.memoryatlas.dev/frameworks/byterover)，勿當自建候選（2026-12-24 查） |
| memU | NevaMind AI | 未涵蓋 |
| EverOS | EverMind AI | 未涵蓋 |
| ReMe | AgentScope／Alibaba | 固化機制已見於 [[AI-自主整理知識庫的機制]]（形態與本 vault 最接近，見下） |
| Basic Memory | Basic Machines | 未涵蓋 |
| MemSearch | Zilliz／Milvus | 已見於 [[LLM-Wiki-生態實作比較]] |
| ai-memory | AkitaOnRails | 已見於 [[LLM-Wiki-生態實作比較]] |
| DiffMem | Growth Kinetics | 已見於 [[LLM-Wiki-生態實作比較]] |

建頁時，九個裡有三個本 vault 早已收錄，可反推這份清單與既有研究的重疊度——它補的是另外六個（其中 ReMe 後來已補上），而非推翻既有認知。

## 兩個值得日後回看的條目

以下機制描述來自各專案官方 README、**無實測**，記錄用途是「日後若真要深挖從哪裡開始」。

要看程式實際怎麼做，可先查另一個名稱相近、但不同的專案 [Agent Memory Atlas](https://github.com/neoneye/agent-memory-atlas)：它讀原始碼寫報告，每份釘住分析時的 commit 並附檔案行號，上表九個系統與 GBrain、Acontext 都有報告。它是第三方分析、數量上千份且品質未逐份驗證，引用具體結論前要回到現行程式碼核對。

- **ReMe**（AgentScope，Alibaba）——這批裡與本 vault 形態最接近的：同樣 wikilink 圖譜、同樣檔案為真相。差異在**時間分層與固化**：`session`／`resource` → `daily`（輕量處理）→ `digest`（長期記憶節點），多了「daily 暫存、之後才固化進長期」的緩衝層，本 vault 則是 raw → wiki 兩層一次到位。是否值得引入，取決於是否真的發生「ingest 當下寫進 wiki 的內容後來發現不該進」——目前無此痛點。固化步驟的細節（增量窗口、每輪上限、四動作）見 [[AI-自主整理知識庫的機制]]。要注意四動作主要是 agent 改完檔後回報的標籤：[整合程式](https://github.com/agentscope-ai/ReMe/blob/main/reme/steps/evolve/dream/integrate.py)只檢查目標檔的位置、是否存在，以及是新建還是既有檔，不檢查改動內容是否真的符合「補來源」「細化」「修正」（2026-12-24 讀 main 分支原始碼，未實跑）。
- **Basic Memory**——markdown 檔即 Entity，檔內用**結構化語法**編碼知識圖譜：Observations 帶類別（`[method]`、`[tip]`、`[fact]`）、Relations 帶關係型別（`requires [[Burr Grinder]]`）。相對地本 vault 的 wikilink 是**無型別**的——`AGENTS.md` 要求用相鄰文字說明關係，但那是給人讀的散文、機器無法解析。型別化關係是真正的能力差異，代價是寫作負擔與可讀性下降；**不建議現在引入**（無「按關係型別查詢」的實際場景），記錄供日後參考。

## 關聯

- 生態實作對照：[[LLM-Wiki-生態實作比較]]——本頁是該頁「相鄰路線」一節的清單化延伸，九個收錄中有三個已在該頁展開
- 失效面：[[Agent-維護知識庫的已知失效模式]]——目錄列的是各系統宣稱做到什麼，該頁記這條路線共同會壞在哪
- 記憶方案全景：[[Claude-Code-記憶系統六層比較]]——本頁九個系統多屬其 Level 5（自組織知識庫）與 Level 3（語意搜尋）之間
