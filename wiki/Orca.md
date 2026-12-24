---
title: Orca
description: Orca multi-agent IDE 的定位對照、過期 skill 快照與現行協調模型的落差、WSL 執行檔與手機語音聽寫的踩雷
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

Orca 是面向多 agent 協同開發的整合開發環境（multi-agent IDE），把 git worktree 隔離、終端管理與監督式多 agent 協調整合在一起。Run、Task、Dispatch 的狀態與指令見[官方文件](https://github.com/stablyai/orca/blob/main/docs/site/content/docs/cli/orchestration.mdx)，本頁不收。

相較於一般的終端多工工具（如 tmux 或 [[Herdr-使用方法]]）或單純的派工看板（如 [[Multica-與-agent-看板的用法與適用邊界]]），Orca 的核心特色在於建立了一套具備狀態機、持久化信箱與合約約束的監督式協作架構（supervised loop）。

用之前先知道三件事：

- `raw/` 裡的官方 skill 快照早於 Orchestration v3，等待、heartbeat、`ask` 的寫法都不能照抄。
- 重試時會不會沿用原 workspace，官方兩處說法不一致，明給 `--worktree` 最保險。
- WSL 主機在手機上只會列出 GPT Transcribe 這個雲端轉寫選項，不想接 API 就改用手機本機辨識。

## 舊快照與現行協調模型的落差

`raw/` 裡的 [[Orca-Orchestration-Skill]] 是 2026-09-24 快照，早於 2026-10-30 的 [Orchestration v3](https://github.com/stablyai/orca/commit/a1f7f976710682b5f781e1f79b65576510635ebe)（PR #36137），以下幾處不能照抄，以 live preamble 與[現行 guide](https://github.com/stablyai/orca/blob/main/src/cli/skills/guides/orchestration.md) 為準（官方 repo 一手，未在本機實測）：

- **協調者不再用 `check --wait` 阻塞等待**：派工後直接結束回合，有訊息時由 Orca 喚醒。guide 明列不要輪詢或跑監看腳本，因為腳本的一般 `check` 會取走信件，Orca 就沒有東西可用來喚醒協調者。
- **worker 已不再被要求定期送 heartbeat**，也不再要求在自然檢查點主動 `check`；Orca 說有訊息時才查。
- **`ask` 不再阻塞**：worker 送出提問後結束回合，由 Orca 帶著答案喚醒。不得使用本地提問工具（例如 `AskUserQuestion`，會無人應答而卡死）這條不變。
- **完成的 worker 預設自行關閉，不需例行 `worker-release`**：例外是 `worker-list` 對該 worker 給出 `next` 時要照做，以及開在新 worktree 的 worker，回執寫 `keepOpenByDefault` 時預設保持開啟，沒人要用時才需要自己 `worker-release`。
- **`--dispatch-capability` 是舊版寫法**：2026-09-30 起不再對每個 Dispatch 鑄造 capability token，CLI 僅為舊版 host 保留接受並轉發該 flag，worker 不要自行補上（commit [9afd1101](https://github.com/stablyai/orca/commit/9afd1101)）。
- **不要再把 prompt 打進另一個 agent 的終端**：[[Orca-CLI-Skill]] 快照寫的「等 `tui-idle` 再送 prompt」已過時，`terminal send` 只用於 shell、dev server、REPL 和自己的 pane（[orca-cli guide](https://github.com/stablyai/orca/blob/main/src/cli/skills/guides/orca-cli.md)）。

## 文件沒寫清楚或互相不一致的行為

以下都是讀官方 repo 一手得到，未實測：

- **重試時 workspace 會不會沿用，兩處官方說法不一致**：[PR #57484](https://github.com/stablyai/orca/pull/57484) 與 CLI spec 說，`worker-start --retry-of` 不帶 `--worktree` 也不帶 `--terminal` 時會沿用原 Dispatch 的 workspace，原 workspace 已不在或沒有紀錄就直接失敗；官方 [recovery reference](https://github.com/stablyai/orca/blob/main/src/cli/skills/guides/orchestration/references/recovery-and-cleanup.md) 仍寫不沿用。明給 `--worktree` 最保險。
- **`check` 一取信就把該批標為已處理**，下一次直接給較新的信；`--ack` 仍在，只用來確認舊版 Orca 送來、不會自動標記的批次。只想看而不取走信件要用 `--peek`（[CLI spec](https://github.com/stablyai/orca/blob/main/src/cli/specs/orchestration.ts)）。
- **`consumer_fenced` 有兩種意思**：worker 跑 `check` 時收到，代表該任務已被取消或轉派，必須立即停手，不得送出 `worker_done`（[錯誤訊息原始碼](https://github.com/stablyai/orca/blob/main/src/main/runtime/rpc/methods/orchestration/messaging/dispatch-mailbox-fence.ts)）；協調者從另一個 chat 對已完成的 worker 送信被拒時也是這個錯誤碼，這時要改開新 worker（[guide](https://github.com/stablyai/orca/blob/main/src/cli/skills/guides/orchestration.md)）。

## CLI 執行檔的命名衝突與本機 WSL 實況

- **不要在 Orca 管理的終端之外裸跑 `orca`**：標準 Linux 與 GNOME 桌面環境中，系統內建的 `/usr/bin/orca` 是 GNOME 螢幕朗讀器，裸打 `orca` 會喚醒語音合成程式。Linux 受控終端外要用 `orca-ide`，解析順序見官方 [cli-resolution stub](https://github.com/stablyai/orca/blob/main/src/cli/skills/stubs/_shared/cli-resolution.md)。
- **本機 WSL2 上的 `orca-ide`** 是 Orca 的 WSL managed CLI launcher（bash 腳本，經 `powershell.exe` 轉呼叫 Windows 端的 `orca.exe`）。**已被取代（2026-12-24）**：本機的 `orca-ide` 與同目錄的 `orca` 現在是 sh 腳本，直接用 WSL 內的 Node 執行 WSL 內的 Orca CLI，CLI 出錯時該查 WSL 這端（依本機腳本內容）。但從 `\\wsl.localhost` 開的舊專案在搬過去之前仍由 Windows 端執行（[WSL hosts 文件](https://github.com/stablyai/orca/blob/main/docs/site/content/docs/wsl-hosts.mdx)一手）。

## 手機 app 與語音聽寫

Orca 有 iOS 與 Android 的 companion app。強度：[官方 mobile 文件](https://orca.dev/docs/mobile)、[remote-servers 文件](https://orca.dev/docs/remote-servers) 與 main 分支原始碼一手，2026-12-21 讀，未在本機實測。

- **Orca Relay 是否端對端加密，文件沒說明**：Relay 是官方的連線方式之一，手機走行動網路也能連。原始碼顯示手機與桌面之間有一層端對端加密協定，走 Relay 的連線強制使用第 2 版（[連線設定](https://github.com/stablyai/orca/blob/main/src/main/runtime/rpc/mobile/mobile-socket-wiring.ts)、[協定定義](https://github.com/stablyai/orca/blob/main/src/shared/remote-runtime/e2ee/mobile-e2ee-v2-contract.ts)）。官方的 [telemetry 文件](https://github.com/stablyai/orca/blob/main/docs/site/content/docs/telemetry.mdx)提醒，配對、裝置、主機、路由等中繼資料不在加密保護內，推播通知的標題與內文也可能經過推播服務。強度中等：未找到官方明文保證 Relay 看不到內容，也未找到第三方審計。
- **權限範圍**：文件提醒配對後的手機可以讀檔並送終端輸入，不是唯讀或限定 repo 的沙箱。
- **語音是聽寫，不是對話**：文件沒有喚醒詞、連續聆聽、說完自動送出或朗讀回覆。
- **辨識在哪跑**：Android 與 iOS 26 以上可以在手機本機辨識，其餘退回電腦端；偏好可設成自動、只用手機或用電腦（[路由選擇原始碼](https://github.com/stablyai/orca/blob/main/mobile/src/hooks/mobile-dictation-device-engine.ts)）。中文辨識品質未實測。
  - 手機本機辨識的語系取手機的第一語言。
  - 電腦端的模型清單含支援中文的本地模型（[model-catalog](https://github.com/stablyai/orca/blob/main/src/main/speech/model-catalog.ts)、[dictation-language](https://github.com/stablyai/orca/blob/main/src/shared/speech/models/dictation-language.ts)），另有走 OpenAI API 的雲端轉寫（依檔名與 release notes 判斷，未讀實作）。
- **繁體輸出**：2026-12-23 合併進 main，當時的最新正式版還沒有。更新後在 Voice 設定選 Traditional Chinese，或介面用繁體中文並選 Auto-detect，電腦端辨識（本地與雲端模型皆可）就會把簡體轉成繁體字形，不改用詞；手機本機辨識不受影響（[PR #73666](https://github.com/stablyai/orca/pull/73666) 一手，PR 自述沒有真人麥克風測試）。
- **踩雷：WSL 主機只會列出 GPT Transcribe**：電腦端只在找得到本地語音引擎套件時才把本地模型列給手機，找不到就只剩雲端模型（[runtime-mobile-speech-catalog](https://github.com/stablyai/orca/blob/main/src/main/runtime/speech/runtime-mobile-speech-catalog.ts)、[stt-worker-paths](https://github.com/stablyai/orca/blob/main/src/main/speech/stt-worker-paths.ts)）。2026-12-21 本機檢查：Windows 安裝目錄內有引擎套件，WSL 內的 Orca 背景服務沒有，也沒有收到指向引擎的環境變數；手機實際看到的選項只有 GPT Transcribe，與此相符（原始碼讀的是 main 分支，與本機安裝版可能有出入）。不想接 API 就改用手機本機辨識。

## 與相鄰工具的定位對照

- **對比 [[Herdr-使用方法]]**：
  - Herdr 著重於**終端多工器層**（terminal multiplexer），提供 pane/tab 佈局、五態 agent 狀態自動偵測與基礎的 CLI 派工原語（`agent start/prompt/wait`），本質上是輔助人類即時監看的同步操作層。
  - Orca 則是**全功能 multi-agent IDE**：除了具備完整的 worktree 與 terminal 管理，還內建了以 Run/Task/Dispatch 為基礎的 DAG 編排引擎、強制性的 worker 雙向通訊協定，以及內建瀏覽器控制與排程自動化。
- **對比 [[平行跑多個-coding-agent-的工具選型]]**：
  - 該頁的 Claude Squad 偏向 tmux + worktree 的輕量 TUI；Emdash 與 Nimbalyst 屬於獨立的 GUI 開發環境。
  - Orca 同時有 CLI 與 GUI，外部 agent 可以當 coordinator，自主操控 IDE 內的資源，由 agent 編排 agent。
- **對比 [[平行-agent-產出的合併與-review]]**：各 worktree 的產出要合併時，會遇到該頁說的語意衝突與審查難題。Orca 的 Task 相依性與決策閘門，讓協調者能在合併前安排對抗式 reviewer agent 或自動化驗證步驟。

## 來源與強度標註

- 本頁的起點是本機 CLI 官方 skill 規格（一手工具規格，未經第三方對抗查證）：
  - [[Orca-CLI-Skill]]（落地於 `raw/fetched/Orca-CLI-Skill.md`）
  - [[Orca-Orchestration-Skill]]（落地於 `raw/fetched/Orca-Orchestration-Skill.md`）——2026-09-24 快照，早於 Orchestration v3；協調迴圈與 worker 契約以 [現行 guide](https://github.com/stablyai/orca/blob/main/src/cli/skills/guides/orchestration.md) 與 [preamble](https://github.com/stablyai/orca/blob/main/src/main/runtime/orchestration/workers/launch/worker-dispatch-preamble.ts) 為準
- GNOME 螢幕朗讀器衝突與 CLI 解析順序取自官方 [cli-resolution stub](https://github.com/stablyai/orca/blob/main/src/cli/skills/stubs/_shared/cli-resolution.md)（一手）；本機 WSL2 的 `orca-ide` 直接執行 WSL 內的 Orca CLI，本機沒有 `/usr/bin/orca`，GNOME 衝突**未在本機重現**。
