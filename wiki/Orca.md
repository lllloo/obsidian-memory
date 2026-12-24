---
title: Orca
description: Orca multi-agent IDE 的架構與運作機制：worktree 隔離、terminal 管理、supervised loop 與協調合約
created: 2026-09-24
updated: 2026-12-24
verified: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - agent-framework
  - dev-environment
---

# Orca

Orca 是一套面向多 agent 協同開發的整合開發環境（multi-agent IDE / ADE）。它將 git worktree 檔案隔離、虛擬終端（terminal）生命週期管理以及監督式多 agent 協調運行時（orchestration runtime）整合為系統一級公民，使人類開發者或協調者 agent（coordinator）能夠有組織地編排、監控並指派多個 coding agent 平行執行任務。

相較於一般的終端多工工具（如 tmux 或 [[Herdr-使用方法]]）或單純的派工看板（如 [[Multica-與-agent-看板的用法與適用邊界]]），Orca 的核心特色在於建立了一套具備狀態機、持久化信箱與合約約束的監督式協作架構（supervised loop）。

## 核心概念與實體架構

Orca 將協調與執行切分為五個核心實體：

```
Run（協調作業容器）
 └── Task DAG（工作單元與相依性）
      └── Dispatch（單次執行嘗試，綁定 Terminal 或沒有終端的 chat session；Capability 憑證已於 2026-09-30 移除，見下）
           └── Terminal（虛擬終端，運行特定 Agent）
                └── Worktree（獨立 git 分支檢出，檔案系統隔離）
```

- **Worktree**：獨立的 git worktree 檢出目錄。為平行運行的 agent 提供檔案系統層級的實體隔離，防止多 agent 在同一個 working tree 內同時修改產生混亂。Worktree 可綁定 GitHub Issue、Linear Issue 等工作項目上下文。
  - `worker-start` 的落點預設是現有 workspace 加一個新的 agent terminal，不是新開 git worktree：只有使用者要求，或有具體的 checkout／檔案系統衝突使共用不安全時才建 worktree。Folder workspace（非 Git 目錄）也是合法落點，不得假設一定有 worktree（依 [[Orca-Orchestration-Skill]] 落地時的說法，未重測）。
- **Terminal**：Orca 運行時管理的虛擬終端執行個體（具備唯一句柄，如 `term_<uuid>`）。Terminal 支援串流讀取、PTY 輸入注入（send）、命令派發與終端狀態等待（wait exit / tui-idle）。
- **Run**：一次多 agent 協調作業的頂層容器（如 `run_<id>`）。界定本次編排的根目錄、Task 集合與非同步訊息信箱。
- **Task**：Run 內部 DAG（有向無環圖）中的工作單元。狀態有 `pending`、`ready`、`dispatched`、`completed`、`failed`、`blocked` 六種，並可設前置相依性（[官方文件](https://github.com/stablyai/orca/blob/main/docs/site/content/docs/cli/orchestration.mdx)一手）。`succeeded`／`failed` 是 worker 回報 `worker_done` 時的 `--outcome` 值，不要拿 `succeeded` 去篩 Task 狀態。
- **Dispatch**：Task 的一次具體執行嘗試（attempt / context，如 `ctx_<id>`）。每個 Dispatch 綁定特定的終端與專屬能力憑證（Dispatch Capability，如 `dcap_<id>`）。——**已被取代（2026-10-13）**：Orca 自 2026-09-30 起（commit [9afd1101](https://github.com/stablyai/orca/commit/9afd1101)，PR #23994）不再對每個 Dispatch 鑄造 per-Dispatch capability token，preamble、bundled skill guide 與 ask resume 提示也不再印出 `--dispatch-capability`；worker 報告與提問的授權改為由 host 核對實際 worker 行程，CLI 僅為舊版 host 保留接受並轉發該 flag。現況為「每個 Dispatch 綁定特定的終端」（**已被取代（2026-12-24）**：worker 也可能是沒有終端的 chat，由使用者的 Chat／CLI 偏好決定，以 `orca_session_id:<id>` 定址；協調者傳話一律用 `send --to dispatch:<id>`、讀輸出用 `worker-read --dispatch <id>`，不要透過終端操作 worker。依 [guide](https://github.com/stablyai/orca/blob/main/src/cli/skills/guides/orchestration.md) 與 [CLI spec](https://github.com/stablyai/orca/blob/main/src/cli/specs/orchestration-worker-specs.ts) 一手，未實測）；worker 一律照 live preamble 中的實際執行檔、handle、Task ID、Dispatch ID 與其他 flag 執行，不自行補 `--dispatch-capability`（證據強度：官方 GitHub commit 訊息一手＋main 分支現行 skill-guide 一手交叉確認，未在本機實測 preamble 輸出）。當某次執行因異常中止或失敗而需要重試時，原 Task 會建立全新的 Dispatch，使前次嘗試可能殘留的晚到訊息或無效心跳無法干擾新的執行。重試只限已正面確認 `failed` 或 `stopped` 的 attempt，用 `worker-start --task <task_id> --retry-of <dispatch_id>` 並明確重給 placement（不會自動沿用。**已被取代（2026-12-24）**：不帶 `--worktree` 也不帶 `--terminal` 時，會沿用原 Dispatch 的 workspace，原 workspace 已不在或沒有紀錄就直接失敗；原本跑在配對伺服器上的，要在同一台重試得再帶一次相同的 `--on`。依 [PR #57484](https://github.com/stablyai/orca/pull/57484) 與 CLI spec 一手、未實測；官方 [recovery reference](https://github.com/stablyai/orca/blob/main/src/cli/skills/guides/orchestration/references/recovery-and-cleanup.md) 仍寫不沿用，兩處不一致，明給 `--worktree` 最保險）；同一個 Task 連續失敗三次後，dispatch context 會 circuit-break、Task 直接判定 failed，不得用新開 Run 或無關的 Dispatch 繞過（依 [[Orca-Orchestration-Skill]] 落地時的說法，未重測）。計數的是同一條 `--retry-of` 鏈上三次失敗的啟動，worker 自己回報的 `failed` 不算。只有使用者明確要求重試時，才由該 Run 目前的協調者檢查完既有 attempt，用 `task-update --id <task_id> --status ready --run <run_id>` 重開同一個 Task，再以不帶 `--retry-of` 的 `worker-start` 啟動，計數從零開始（同一份 recovery reference 一手，未實測）。`raw/` 的 2026-09-24 skill 快照中的 `--dispatch-capability` 範例為舊版寫法，引用前以現行 preamble 為準。

## Skill 分工判準：orca-cli 與 orchestration

在 Orca 體系中，agent 的操作能力分為兩大層次，分別由兩個 repo-local / 官方 skill 承載：

| 比較維度 | `orca-cli` | `orchestration` |
|---|---|---|
| **核心定位** | 完整交棒（full handoff）與底層環境操作 | 監督式協調（supervised coordination）與流程編排 |
| **協作模式** | 觸發後即交出主導權，原 agent 退場結束回合 | 協調者持續在場監控、等待結果、處理問答與決策（**已被取代（2026-11-30）**：派工後結束回合，有訊息時由 Orca 喚醒，見「Supervised Loop」） |
| **典型場景** | 「交給另一個 agent」、「換到另一個 worktree 繼續」 | 複雜任務分解、多 agent DAG、需要結果審查與錯誤重試 |
| **管理範圍** | Worktree 增刪查改、Terminal 控制、內建 Browser、排程（Automations）、成果（Artifacts）發布 | Run 建立、Task 定義、Worker 派發（worker-start）、事件監聽（check --wait）、問答仲裁（reply）、終端釋放（release）（**已被取代（2026-11-30）**：「check --wait 監聽」與例行 release 已不在現行主流程，見下） |
| **完成標準** | 目標 worktree/terminal 與 prompt 送出成功即可結束 | 所有子任務達到確定 outcome、信箱清空、終端資源結清後始得回報人類（**已被取代（2026-11-30）**：現行 guide 只要求每個 worker 都 settled 後逐 Task 回報，完成的 worker 預設自行關閉，見下） |

`orca-cli` 這一側的幾個操作細節（依 [[Orca-CLI-Skill]] 落地時的說法，未重測）：

- **送 prompt 前先等 TUI 就緒**：交棒時先跑 `terminal wait --for tui-idle`，只在結果回報 `satisfied: true` 時才送。等待逾時仍會印出正常結果，所以要讀 `wait.satisfied`，不是看有沒有輸出；`satisfied: false` 時加大 `--timeout-ms` 重等一次，仍不滿足就回報交棒未啟動、不送。打進還在啟動中的 TUI 的 prompt 會遺失。**已被取代（2026-12-24）**：不要再把 prompt 打進另一個 agent 的終端，`terminal send` 只用於 shell、dev server、REPL 和自己的 pane。交棒改成三選一：新 worktree 用 `worktree create --agent <id> --prompt`，既有 worktree 用 `agent launch --agent <id> --worktree <selector> --prompt`，已在跑的 agent 用 `orchestration send --to <handle 或 orca_session_id:<id>> --type handoff`；`prompt.outcome` 為 `journaled` 或 `handed-to-terminal`，或 `send` 回傳 message ID，就算送達，不必等對方（[orca-cli guide](https://github.com/stablyai/orca/blob/main/src/cli/skills/guides/orca-cli.md) 與 [terminal send spec](https://github.com/stablyai/orca/blob/main/src/cli/specs/terminal-send.ts) 一手，未實測）。
- **`accepted: true` 不等於回合已開始**：`terminal send` 回執的 `accepted: true` 只證明輸入被接受。要送出證明得看回執的 `turn_started` 階段，並加 `--wait-submit <秒數>`；預設觀察 0 秒，回執停在 `input_accepted` 屬正常，代表未證實而非失敗。沒有回應時不得重送。
- **新 worktree 起 agent 優先一步到位**：用 `worktree create --agent <id> --prompt "..."`，agent 直接佔第一個 terminal，不會多出 fallback shell。但 `--agent` 走 Orca 設定的 launcher，沒有逐次指定 model／effort 的 flag；要自訂時才改兩步：先建 worktree，再用 `terminal create --command` 帶參數啟動，等 TUI 就緒後送 prompt。**已被取代（2026-12-24）**：`worktree create` 與 `agent launch` 都能直接加 `--model <id>` 與 `--effort <level>`（`--effort` 必須搭配 `--model`），一步完成；`terminal create` 是開 shell 用的，不拿來啟動 agent（[orca-cli guide](https://github.com/stablyai/orca/blob/main/src/cli/skills/guides/orca-cli.md) 一手，本機 CLI 的說明也列出這兩個 flag）。
- **Artifacts 發布預設關閉**：只有人能在桌面 app 的 Settings → Artifacts 開啟，沒有 CLI 或 RPC 可授權。**已被取代（2026-12-24）**：「預設關閉」只剩既有 profile 沿用原設定的情況；新建的 profile 預設開啟，登入後就能發布公開連結，不想要得自己關（[PR #40948](https://github.com/stablyai/orca/pull/40948)，2026-11-11 合併，官方一手、未實測）。只有人能切換這點不變，官方也要求 agent 只在使用者明說要透過 Orca 發布時才用（[artifacts reference](https://github.com/stablyai/orca/blob/main/src/cli/skills/guides/orca-cli/references/artifacts.md)）。`share` 與 `update` 受此限制，`list`、`unshare`、`delete` 不受限。被拒時回 `artifact_sharing_disabled`，不要重試，請使用者開啟設定或改為本地交付檔案。

## CLI 執行檔解析規則與環境陷阱

在 Orca 的命令規格與文件中，統一以 `ORCA` 作為執行檔佔位符。在實際操作與腳本撰寫時，必須注意以下解析規則與命名衝突：

1. **實際執行檔名稱**（依官方 [cli-resolution stub](https://github.com/stablyai/orca/blob/main/src/cli/skills/stubs/_shared/cli-resolution.md) 的解析順序，一手）：
   - 先看環境變數 `ORCA_CLI_COMMAND`，有設就用它。
   - 開發環境（dev build）下用 `orca-dev`（或 `./config/scripts/orca-dev.mjs`）。
   - Linux 上、在 Orca 管理的終端**之外**，用 `orca-ide`。
   - 其餘情況（含 Orca 管理的終端內）用 `orca`。
   - 本機 WSL2 上的 `orca-ide` 是 Orca 的 WSL managed CLI launcher（bash 腳本，經 `powershell.exe` 轉呼叫 Windows 端的 `orca.exe`）。**已被取代（2026-12-24）**：本機的 `orca-ide` 與同目錄的 `orca` 現在是 sh 腳本，直接用 WSL 內的 Node 執行 WSL 內的 Orca CLI，CLI 出錯時該查 WSL 這端（依本機腳本內容）。背景是 Orca 可以在 WSL 2 distro 裡跑一個小型 server，讓 git、檔案與終端都在 Linux 原生執行；這項功能預設開啟，但從 `\\wsl.localhost` 開的舊專案在搬過去之前仍由 Windows 端執行（[WSL hosts 文件](https://github.com/stablyai/orca/blob/main/docs/site/content/docs/wsl-hosts.mdx)一手）。
2. **重大陷阱：GNOME 螢幕朗讀器衝突**：
   - 在標準 Linux 與 GNOME 桌面環境中，系統內建的 `/usr/bin/orca` 是 **GNOME 螢幕朗讀器（GNOME Screen Reader）**。
   - 若在 Orca 環境外或一般 bash shell 中直接裸打 `orca`，系統**不會**啟動 Orca IDE，而是會喚醒螢幕朗讀器語音合成程式。
   - **慣例要求**：在腳本、自動化或 agent 提示詞中，應呼叫依上列解析順序取得的具體執行檔（Linux 受控終端外為 `orca-ide`，或檢查環境提供的 stub 指令），切勿在非受控的 Linux shell 裸跑 `orca`。

## Supervised Loop 協調骨幹

`orchestration` 的協調者（coordinator）以狀態驅動的監督迴圈（supervised loop）管理整個流程：

> **已被取代（2026-11-30）**：下方流程圖與第 3、5 步是 v3 之前的模型。[Orchestration v3](https://github.com/stablyai/orca/commit/a1f7f976710682b5f781e1f79b65576510635ebe)（PR #36137，2026-10-30）起，協調者派工後**直接結束回合**，有訊息時由 Orca 喚醒。現行流程為 `worker-start` → 結束回合 → Orca 喚醒 → 處理 question／escalation／`worker_done` → 再結束回合，全部 settled 後回報使用者（強度：[現行 orchestration guide](https://github.com/stablyai/orca/blob/main/src/cli/skills/guides/orchestration.md) main 分支一手，2026-11-30 讀，未在本機實測）。

```
run-create ──> task-create ──> worker-start ──> check --wait
                                                   │
     ┌───────────────────┬─────────────────────────┴────────────────────────┐
     ▼                   ▼                                                  ▼
收到 ask:          收到 escalation:                                   收到 worker_done:
發送 reply 繼續    介入排解或轉派                                    結算 outcome，
                                                                      worker-release / retain
```

1. **`run-create`**：初始化協調 Run 容器，錨定工作目錄與通訊管道。
2. **`task-create` & `worker-start`**：定義 Task 相依 DAG；透過 `worker-start` 分派指定 agent（如 Claude Code, Codex, Antigravity）在指定 worktree/terminal 啟動執行，並注入合約開頭引言（preamble）。
   - 每個 Task spec 必須自包含，並寫明五項：Target（範圍內的檔案、元件或環境）、Change（要產出的具體結果）、Constraints（不變量、相容規則與不可碰的邊界）、Ownership（這個 worker 可以改什麼、協調邊界在哪）、Observable acceptance（證明完成的測試、輸出或證據）。依 [[Orca-Orchestration-Skill]] 落地時的說法，未重測。
3. **`check --wait`**：協調者進入阻塞等待，監聽旗下所有 worker 的訊息與狀態變更。 **已被取代（2026-11-30）**：不再阻塞等待；[guide](https://github.com/stablyai/orca/blob/main/src/cli/skills/guides/orchestration.md) 明列不要輪詢或跑監看腳本，因為腳本的一般 `check` 會取走信件，Orca 就沒有東西可用來喚醒協調者。聊天型協調者的信件整則送達；終端型（或單則過大時）只在喚醒訊息點名 `check` 指令時才跑。
4. **`reply` 與仲裁**：收到 worker 發出的提問（`ask`）時，由 coordinator 或轉交人類裁決後回覆，解鎖 worker 的阻塞。**已被取代（2026-11-30）**：「解鎖阻塞」已不適用，worker 提問後會結束回合，由 Orca 帶著答案喚醒（見 Ask）。
5. **`worker-release` / `worker-retain`**：worker 完成並送出 `worker_done` 後，coordinator 審核產出並確認 Task 達成，隨後執行 `worker-release` 歸檔並關閉終端；若使用者希望保留現場除錯，則顯式標記 `worker-retain`。 **已被取代（2026-11-30）**：完成的 worker 預設自行關閉，不需例行 `worker-release`；例外是 `worker-list` 對該 worker 給出 `next` 時要照做。要保留就在 `worker-start` 加 `--keep-open`，已啟動的用 `worker-keep-open --dispatch <dispatch_id>`；已關閉的 worker 需要時用 `send` 重新開啟（[guide](https://github.com/stablyai/orca/blob/main/src/cli/skills/guides/orchestration.md) 一手，未實測）。開在新 worktree 的 worker 則不同：回執寫 `keepOpenByDefault` 時預設保持開啟，沒人要用時才需要自己 `worker-release`。`worker-retain` 仍可執行，但只是 `worker-keep-open` 的舊名，已從說明中隱藏，新指令用後者（[CLI spec](https://github.com/stablyai/orca/blob/main/src/cli/specs/orchestration-worker-specs.ts) 一手，未實測）。

**安全底線**（依 [[Orca-Orchestration-Skill]] 落地時的說法，未重測；其中「等待」指的是上面已被取代的 `check --wait` 迴圈，例行 release 也已不在現行主流程）：只有「正面證明 agent 已結束」才能 stop、abandon 或 retry，也就是 liveness 為 `exited`、worker 自己觀察到 process 結束，或 transcript 最後一輪沒有送 `worker_done`；只有被接受的 settlement 才能 release。等待逾時、空結果、連線中斷與 `unverifiable` 都只算檢查點，不授權任何清理動作。liveness 只有 `live`／`unverifiable`／`exited` 三種判定，失聯不等於 process 已死。**已被取代（2026-12-24）**：「先證明 agent 已結束」現在只限制協調者自行復原，沉默、逾時或 `unverifiable` 仍不能當理由。使用者明確要取消時，可以直接 `worker-stop` 一個還在跑的 worker，但回執確認停止才算取消，回 `stop_unknown` 就查 `worker-show` 並回報，不要重複 stop 或另起 worker；使用者明確要放棄指派時用 `worker-abandon`，它只切斷指派，不會停掉行程（[recovery reference](https://github.com/stablyai/orca/blob/main/src/cli/skills/guides/orchestration/references/recovery-and-cleanup.md) 一手，未實測）。

## Worker 契約與生命週期義務（Worker Contract）

被分派的 worker agent 在執行期間必須嚴格遵守合約規範，確保協調狀態的確定性：

- **Heartbeat（心跳）**：**已被取代（2026-11-30）**，下列三點整段不再適用。worker 已不再被要求定期送 heartbeat（[v3 commit](https://github.com/stablyai/orca/commit/a1f7f976710682b5f781e1f79b65576510635ebe)）；[現行 preamble](https://github.com/stablyai/orca/blob/main/src/main/runtime/orchestration/workers/launch/worker-dispatch-preamble.ts) 寫明除非任務要求，否則不必寄進度信，長任務可選用 `task-update --note` 記進度，它不會喚醒協調者。
  - 任務執行中須依約定頻率（通常為每 5 分鐘）發送一次 heartbeat，回報當前階段（如 `investigating`、`implementing`、`reviewing`）。
  - 心跳僅作為存活證明（liveness），不可代替完成宣告。
  - **豁免條件**：當 worker 正處於 `ask` 或 `check --wait` 阻塞等待回覆時，該連線本身即為存活訊號，免發心跳。
- **Check（檢查協調指示）**：
  - 協調者的指示（如中止任務、調整需求）為非中斷式的持久化佇列，worker 不主動查詢就不會得知。**已被取代（2026-11-30）**：[現行 preamble](https://github.com/stablyai/orca/blob/main/src/main/runtime/orchestration/workers/launch/worker-dispatch-preamble.ts) 改為 Orca 說有訊息時才 `check`；chat 型 worker 的信件直接送達，不需 check。
  - worker 必須在每個自然檢查點（例如開始修改新檔案前、跑完測試後、送出完成前）執行 `check --terminal <handle>`。**已被取代（2026-11-30）**：現行 preamble 不再要求在自然檢查點主動 check。
  - **每批信件都要 ack**：處理完 `check` 回傳的整批訊息後，用回傳的 `deliveryId` 確認（`check --terminal <handle> --ack <deliveryId>`），這一步同時會讀下一批；重複到 `count` 為 0。沒 ack 的批次會一直重播，蓋住較新的 coordinator 指示。這條由 2026-10-26 的 commit [dad5c7dd](https://github.com/stablyai/orca/commit/dad5c7dd)（PR #26768）加進 [worker contract](https://github.com/stablyai/orca/blob/main/skill-guides/orchestration/references/worker-contract.md)（強度：main 分支現行 skill-guide 一手，未在本機實測）。`raw/` 的 2026-09-24 skill 快照沒有這條，引用前以現行 preamble 與 worker contract 為準。**已被取代（2026-11-30）**：`worker-contract.md` 已隨 [2026-10-30 的 v3 commit](https://github.com/stablyai/orca/commit/a1f7f976710682b5f781e1f79b65576510635ebe) 從 main 刪除（上面的連結失效），[現行 preamble](https://github.com/stablyai/orca/blob/main/src/main/runtime/orchestration/workers/launch/worker-dispatch-preamble.ts) 不再要求 ack 迴圈。現行 `check` 一取信就把該批標為已處理，下一次直接給較新的信；`--ack` 仍在，只用來確認舊版 Orca 送來、不會自動標記的批次。只想看而不取走信件要用 `--peek`（[CLI spec](https://github.com/stablyai/orca/blob/main/src/cli/specs/orchestration.ts) 一手，未實測）。
  - 若收到 `consumer_fenced`，代表該任務已被 coordinator 取消或轉派，worker 必須立即停手退出，不得送出 `worker_done`。這是 worker 跑 `check` 時的意思（[錯誤訊息原始碼](https://github.com/stablyai/orca/blob/main/src/main/runtime/rpc/methods/orchestration/messaging/dispatch-mailbox-fence.ts)一手）；同一個錯誤碼也用在別處，例如協調者從另一個 chat 對已完成的 worker 送信會被拒，這時要改開新 worker（[guide](https://github.com/stablyai/orca/blob/main/src/cli/skills/guides/orchestration.md)）。
- **Ask（阻塞式提問；「阻塞式」已被取代（2026-11-30），見下）**：
  - 遇到需要協調者決策的事項時，**嚴禁**使用本地互動工具（例如 `AskUserQuestion` 或本機 TUI 彈窗，這會導致無人應答而永久卡死）。
  - 必須呼叫 `orchestration ask` 將問題寫入持久化紀錄並阻塞等待回應；若連線超時，應使用既有的 message ID 進行 resume，不重複建立問題。**已被取代（2026-11-30）**：「阻塞等待」與隨之的超時 resume 不再是 preamble 的要求；現行做法是送出 `ask` 後結束回合，Orca 帶著答案喚醒 worker（[preamble](https://github.com/stablyai/orca/blob/main/src/main/runtime/orchestration/workers/launch/worker-dispatch-preamble.ts)）。不得使用本地提問工具這條不變。
- **Worker Done（單次完成回報）**：
  - 任務完成或確定無法繼續時，必須且只能發送一次 `worker_done`。
  - 內容規則：`--body` 必須是精確的 3 句話摘要（做了什麼、發現什麼、剩下什麼），並依真實狀況標註 `--outcome succeeded` 或 `--outcome failed`，嚴禁無聲退出或僅在文字中說失敗。其中 `failed` 只表示 worker **無法完成**（例如沒有 repo 權限）；工作做完但結果不好（例如測試抓到 bug）要報 `succeeded`，問題寫在 `--body`（[commit 2aa68a43](https://github.com/stablyai/orca/commit/2aa68a43)，2026-11-25，與[現行 preamble](https://github.com/stablyai/orca/blob/main/src/main/runtime/orchestration/workers/launch/worker-dispatch-preamble.ts) 一致）。因為 succeeded 會解鎖相依 Task，若後續 Task 要結果良好才開始，[guide](https://github.com/stablyai/orca/blob/main/src/cli/skills/guides/orchestration.md) 要協調者讀完報告再自己啟動，不設相依。
  - 送出 `worker_done` 後立即結束回合進入閒置（idle），不得繼續輪詢或自行關閉終端。

2026-12 的補強（PR 說明一手，其中 #56256、#62573 只看標題；未讀實作、未實測）：協調者對任何 worker 都可用 `send --interrupt`，Orca 先存信，再嘗試停掉當前回合，停不了就當一般信件送達，結果要看回執（[#55211](https://github.com/stablyai/orca/pull/55211)；Antigravity 終端由 [#58787](https://github.com/stablyai/orca/pull/58787) 補上）；chat worker 的工具執行中安靜滿 15 分鐘時會通知協調者，工具照常執行（[#56815](https://github.com/stablyai/orca/pull/56815)，取代當天就撤回的 #55191）；chat worker 的回合在先前的 10 分鐘無進展通知後累計沉默滿兩小時，會再通知協調者一次，Orca 不會替你催促或停止 worker（[#65117](https://github.com/stablyai/orca/pull/65117)）；worker 指定的 model 找不到時，會提示更新該 agent 的 CLI（[#66332](https://github.com/stablyai/orca/pull/66332)）。另修了多個信件靜默遺失、重啟後協調者沒被喚醒的問題（如 [#56256](https://github.com/stablyai/orca/pull/56256)、[#62573](https://github.com/stablyai/orca/pull/62573)）。

2026-12 中旬的續補（2026-12-21 讀 PR 說明一手，未讀實作、未實測）：chat worker 撞到用量上限時會通報協調者，Task 維持開啟，由協調者決定等或轉派，同一上限的自動重試不重複通報（[#71043](https://github.com/stablyai/orca/pull/71043)）；任務內容明寫要 worker 等 CI 或 review 時，這條指示優先於 preamble 預設的「在等 CI 或 review 就先送 `worker_done`」（[#73743](https://github.com/stablyai/orca/pull/73743)）；worker 的權限請求轉給協調者時，worker 端支援的話，卡片多一個「本次 session 都允許」，不必每次呼叫都按一次（[#70756](https://github.com/stablyai/orca/pull/70756)）；bot 的委派指示改為對自己派出的 worker（含已完成、已關閉的）用 `orchestration send --to dispatch:<id>` 接續原對話，無關的工作、盲審與明確要求重開的才另派新 worker（[#72576](https://github.com/stablyai/orca/pull/72576)）。

## 手機 app 與語音聽寫

Orca 有 iOS 與 Android 的 companion app（官方標為 beta），在桌面版 Settings › Mobile 掃 QR 配對。強度：[官方 mobile 文件](https://orca.dev/docs/mobile)、[remote-servers 文件](https://orca.dev/docs/remote-servers) 與 main 分支原始碼一手，2026-12-21 讀，未在本機實測。

- **連線**：同一 LAN、Tailscale，或官方的 Orca Relay 三條路。Relay 走行動網路也能連，但電腦端要先登入 Orca 帳號；文件建議有 Relay 就優先用它配對。該文件只提到 HTTPS 與 WSS，沒有說明是否端對端加密；原始碼則顯示手機與桌面之間另有一層端對端加密協定，走 Relay 的連線強制使用第 2 版（[連線設定](https://github.com/stablyai/orca/blob/main/src/main/runtime/rpc/mobile/mobile-socket-wiring.ts)、[協定定義](https://github.com/stablyai/orca/blob/main/src/shared/remote-runtime/e2ee/mobile-e2ee-v2-contract.ts)）。官方的 [telemetry 文件](https://github.com/stablyai/orca/blob/main/docs/site/content/docs/telemetry.mdx)提醒，配對、裝置、主機、路由等中繼資料不在加密保護內，推播通知的標題與內文也可能經過推播服務。強度中等：未找到官方明文保證 Relay 看不到內容，也未找到第三方審計。
- **能做的事**：開 workspace 與啟動 agent、送 prompt 或直接打進終端、看終端輸出、處理工具授權請求、看 diff、stage 與 commit、收 agent 完成的推播。文件提醒配對後的手機可以讀檔並送終端輸入，不是唯讀或限定 repo 的沙箱。
- **語音是聽寫，不是對話**：點麥克風說話，轉成文字填進 chat 或終端，Live 模式下文字直接進終端但不會替你按 Return。文件沒有喚醒詞、連續聆聽、說完自動送出或朗讀回覆。
- **辨識在哪跑**：Android 與 iOS 26 以上可以在手機本機辨識，其餘退回電腦端；偏好可設成自動、只用手機或用電腦（[路由選擇原始碼](https://github.com/stablyai/orca/blob/main/mobile/src/hooks/mobile-dictation-device-engine.ts)）。手機本機辨識的語系取手機的第一語言；電腦端的模型清單含支援中文的本地模型（[model-catalog](https://github.com/stablyai/orca/blob/main/src/main/speech/model-catalog.ts)、[dictation-language](https://github.com/stablyai/orca/blob/main/src/shared/speech/models/dictation-language.ts)），另有走 OpenAI API 的雲端轉寫（依檔名與 release notes 判斷，未讀實作）。中文辨識品質未實測。繁體輸出已於 2026-12-23 合併進 main，當時的最新正式版還沒有：更新後在 Voice 設定選 Traditional Chinese，或介面用繁體中文並選 Auto-detect，電腦端辨識（本地與雲端模型皆可）就會把簡體轉成繁體字形，不改用詞；手機本機辨識不受影響（[PR #73666](https://github.com/stablyai/orca/pull/73666) 一手，PR 自述沒有真人麥克風測試）。
- **踩雷：WSL 主機只會列出 GPT Transcribe**：電腦端只在找得到本地語音引擎套件時才把本地模型列給手機，找不到就只剩雲端模型（[runtime-mobile-speech-catalog](https://github.com/stablyai/orca/blob/main/src/main/runtime/speech/runtime-mobile-speech-catalog.ts)、[stt-worker-paths](https://github.com/stablyai/orca/blob/main/src/main/speech/stt-worker-paths.ts)）。2026-12-21 本機檢查：Windows 安裝目錄內有引擎套件，WSL 內的 Orca 背景服務沒有，也沒有收到指向引擎的環境變數；手機實際看到的選項只有 GPT Transcribe，與此相符（原始碼讀的是 main 分支，與本機安裝版可能有出入）。不想接 API 就改用手機本機辨識。

## 與相鄰工具的定位對照

在多 agent 開發與平行執行的工具光譜中，Orca 的定位如下：

- **對比 [[Herdr-使用方法]]**：
  - Herdr 著重於**終端多工器層**（terminal multiplexer），提供 pane/tab 佈局、五態 agent 狀態自動偵測與基礎的 CLI 派工原語（`agent start/prompt/wait`），本質上是輔助人類即時監看的同步操作層。
  - Orca 則是**全功能 multi-agent IDE**：除了具備完整的 worktree 與 terminal 管理，還內建了以 Run/Task/Dispatch 為基礎的 DAG 編排引擎、強制性的 worker 雙向通訊協定，以及內建瀏覽器控制與排程自動化。
- **對比 [[平行跑多個-coding-agent-的工具選型]]**：
  - 在該頁探討的本機平行方案中，Claude Squad 偏向 tmux + worktree 的輕量 TUI；Emdash 與 Nimbalyst 則屬於獨立的 GUI 開發環境。
  - Orca 提供了深度整合 CLI 與 GUI 運行時的架構，使外部 agent 可以作為 coordinator 自主操控 IDE 內部所有資源，實現「agent 編排 agent」的完整閉環。
- **對比 [[平行-agent-產出的合併與-review]]**：
  - 平行 agent 各自在 worktree 產出後，面臨語意衝突與審查難題。Orca 的 Task DAG 相依性與決策閘門機制，使協調者能在合併前安排對抗式 reviewer agent 或自動化驗證步驟，將平行任務的風險收斂在分派生命週期內。

## 來源與強度標註

- 本頁架構、原語與合約規範取自本機 CLI 官方 skill 規格（一手工具規格，未經第三方對抗查證）：
  - [[Orca-CLI-Skill]]（落地於 `raw/fetched/Orca-CLI-Skill.md`）
  - [[Orca-Orchestration-Skill]]（落地於 `raw/fetched/Orca-Orchestration-Skill.md`）——2026-09-24 快照，早於 Orchestration v3；協調迴圈與 worker 契約以 [現行 guide](https://github.com/stablyai/orca/blob/main/src/cli/skills/guides/orchestration.md) 與 [preamble](https://github.com/stablyai/orca/blob/main/src/main/runtime/orchestration/workers/launch/worker-dispatch-preamble.ts) 為準
- GNOME 螢幕朗讀器衝突與 CLI 解析順序取自官方 [cli-resolution stub](https://github.com/stablyai/orca/blob/main/src/cli/skills/stubs/_shared/cli-resolution.md)（一手）；本機 WSL2 的 `orca-ide` 直接執行 WSL 內的 Orca CLI，本機沒有 `/usr/bin/orca`，GNOME 衝突**未在本機重現**。
