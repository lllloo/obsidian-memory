---
title: Claude Code Hook 能力邊界
description: 五種 hook type 各能做什麼、輸出契約如何決定能力上限，以及由此推出的「要 LLM 加工資料流就放在資料落地端」設計原則
created: 2026-08-05
updated: 2026-12-24
verified: 2026-12-24
source: https://code.claude.com/docs/en/hooks
parent: "[[wiki/01.index]]"
tags:
  - claude-code
  - ai-agent
  - automation
  - context-engineering
---

Hook 是 Claude Code 在特定事件點回呼外部邏輯的機制。討論「能不能讓 hook 幫我做 X」時，真正的限制幾乎不在事件夠不夠多，而在**該 type 的輸出契約允許回傳什麼**——這一點是本頁的核心。拿 `PreToolUse`／`PostToolUse` 當領域規則檢查點的用法，見 [[Frank-Coyle-用-ontology-檢查-agent-的工具呼叫]]。

## 五種 type

| type | 執行方式 | 輸出能力 |
|---|---|---|
| `command` | 本地 shell 命令，stdin 收 JSON、stdout 回 JSON | **最完整**：allow/block、改寫 tool 輸入輸出、注入 context、可 `async` |
| `http` | POST 到外部端點，請求／回應體同 command | 同 command（少了 `async`） |
| `mcp_tool` | 呼叫已連線 MCP server 上的工具 | 工具輸出若為合法 JSON 即視為決策 |
| `prompt` | 把你的 prompt 加 hook input 送給一個快模型（預設 Haiku），單輪 | **只有** `{ok: true}` / `{ok: false, reason}`（`Stop`、`SubagentStop` 可另帶 `impossible`，見下） |
| `agent` | 同上但有多輪工具存取（Read／Grep／Glob，最多 50 turns） | 同 `prompt`，只有 allow/block |

`prompt` 與 `agent` 是 Claude Code 代管的 LLM 呼叫——不需要 API key、不需要外部依賴，看起來很誘人。但它們的**出口只有一個 allow/block 閥門，內容過不去**。這不是缺欄位，是定位：它們的職責是「判斷要不要放行」，不是「產出內容存起來」。`/goal` 就是內建的 session-scoped prompt-based Stop hook 捷徑，正是這個定位的典型用法。

`ok: false` 之後會怎樣，依事件而不同（[官方 Response schema](https://code.claude.com/docs/en/hooks#response-schema)，官方文件一手、未實測）：

- **`PreToolUse`、`PostToolUse`**：`prompt` hook 預設直接結束整個回合。想讓 Claude 看到理由後改用別的做法，要設 `"continueOnBlock": true`；`agent` hook 沒有這個欄位，行為固定等同設成 `true`。
- **`PermissionRequest`**：`ok: false` 不會拒絕請求，`agent` hook 在這個事件更會直接被跳過。要拒絕得用 `command`、`http` 或 `mcp_tool` hook 回傳 decision 物件。
- **`Stop`、`SubagentStop`**：理由餵回給 Claude、回合繼續。`prompt` hook 的模型若判斷條件永遠不可能達成，可同時回傳選填的 `impossible: true`，回合就會結束；`agent` hook 會忽略這個欄位。

`agent` type 官方標為 experimental，並建議正式用途改用 `command`。

**設定檔之外的另一條路：Mods**。這是用 JavaScript／TypeScript 寫在 plugin 裡的事件處理函式，在 Claude Code 程序內執行（終端機版自 v2.1.287 起預設開啟，`claude -p` 也會跑），不受上表的輸出契約限制：可以[用 session 的憑證呼叫模型並自由使用回傳文字、跑背景計時工作、讀寫檔案與發網路請求](https://code.claude.com/docs/en/plugins/mods/api)，也能改寫 prompt 與工具呼叫。代價有兩個：

- **沒有沙箱**：mod [以你的權限執行](https://code.claude.com/docs/en/plugins/mods/overview)，等於在本機跑別人的程式碼，安裝前要先看過原始碼。
- **可能蓋過守門 hook**：個人方案或 API key 登入、又沒有 managed settings 或 `managed-mcp.json` 的環境，使用者安裝的 mod [可以放行 `PreToolUse` hook 已擋下的呼叫，以及部分 deny 規則拒絕的呼叫](https://code.claude.com/docs/en/permissions#precedence-among-rules-hooks-and-mods)。以 Team／Enterprise 帳號 `/login` 時，內建的 guard 預設會阻止這件事。

（以上為官方文件一手、未實測。）

## 幾條容易踩到的硬限制

- **不是所有事件都支援所有 type**。`SessionStart` 與 `Setup` 只支援 `command` 與 `mcp_tool`〔**已被取代（2026-10-29）**：`Setup` 只跑 `command`，`mcp_tool` 一律跳過；`SessionStart` 名義上接受 `command` 與 `mcp_tool`，但啟動時（含 `--continue`／`--resume`）MCP server 尚未接上，`mcp_tool` hook 會被跳過、不呼叫工具，只有之後因 `/clear` 或壓縮再觸發時才會跑；官方建議 session 開場需要的事改用 `command` hook。依 [hooks 文件](https://code.claude.com/docs/en/hooks) 2026-10-29 回查，官方文件一手、未實測〕——所以開場要做的事實際上只能靠 `command`，想在 session 開場用 LLM 判斷點什麼，這條路直接不通。
- **只有 `command` 能 `async`**。其餘 type 一律阻塞當下流程；`Stop` 上掛一個同步的 LLM hook，等於每輪回覆結束都要等它跑完。
- **`Stop` 上的 `ok: false` 不是「擋下來」而是「繼續」**——reason 會被當成 Claude 的下一個指令、回合繼續。想用它把資料回傳給自己，結果是拿那段文字去戳模型繼續講話（連續 8 次 block 後 Claude Code 會 override 強制結束回合）。〔**已被取代（2026-12-24）**：上限仍是連續 8 次，但 [Claude 每呼叫一次工具，計數就歸零](https://code.claude.com/docs/en/hooks#stop-input)，所以只擋得住「一直被擋、中間都沒動工具」的情況。永遠不會通過的檢查，只要 Claude 每輪都動工具就可能一直跑、持續耗用額度，不能把 8 次當成硬性保險。`command` hook 要自己檢查輸入的 `stop_hook_active`，為 `true` 就放行，或自行計數後放行；上限可用環境變數 `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` 調整，設 `0` 等於取消。官方文件一手、未實測〕
- **hook 自己壞掉時，動作預設照常執行**。腳本路徑錯、當掉、逾時，或退出碼不是 0 也不是 2，在多數事件上都算非阻擋錯誤，守門用的 hook 等於無聲失效。要改成失敗就擋下，在 `command`、`http` 或 `mcp_tool` hook 設 [`"onFailure": "block"`](https://code.claude.com/docs/en/hooks#block-the-action-when-a-hook-fails)（需 v2.1.295 以上，`mcp_tool` 需 v2.1.328 以上）。這個欄位對 `Stop`、`SubagentStop`、`TaskCompleted`、`TeammateIdle` 與背景執行的 hook 無效；Windows 沒裝 Git Bash 時，部分 hook 的預設行為本來就是擋下。官方文件與 changelog 一手，未實測。
- **`claude -p` 會遞迴**。在 command hook 裡 shell out 呼叫 Claude，那個 session 一樣會載入你的全域 hook，於是它結束時又觸發同一個 hook。要靠環境變數旗標自己擋。**已被取代（2026-10-13）**：官方有內建擋法，且在本頁建立前就存在（`--bare` 自 v2.1.81、`disableAllHooks` 自 v1.0.68，依官方 CHANGELOG；原句是漏查而非當時正確）。在 hook 內改呼叫 `claude --bare -p`，會跳過 hooks／skills／plugins／MCP／auto memory／CLAUDE.md 的自動載入，自然不會再觸發同一個 hook；代價是 bare 模式不讀 OAuth 登入與 keychain，需 `ANTHROPIC_API_KEY` 或 `--settings` 內的 `apiKeyHelper`。另一條路是傳 `--settings '{"disableAllHooks": true}'`，優先於 project／local 設定，但關不掉 managed settings 層設定的 hook。用訂閱登入、不想切 API key 的情境，仍可自寫環境變數旗標擋；但 `disableAllHooks` 那條路本來就不影響登入，另外也可用 [`--safe-mode`](https://code.claude.com/docs/en/debug-your-config#test-against-a-clean-configuration)，它停用 hooks、CLAUDE.md、skills、plugins、MCP 與 auto memory，登入、模型選擇、內建工具與權限照常，同樣關不掉 managed settings 的 hook（官方定位是除錯用途，拿來防遞迴是本頁推論）。要保留 CLAUDE.md 就選 `disableAllHooks`。官方已註明 `--bare` 將成為 `-p` 的預設，確切切換版本回查 [headless 文件](https://code.claude.com/docs/en/headless#start-faster-with-bare-mode) 與 [hooks 文件的 disable-or-remove-hooks 節](https://code.claude.com/docs/en/hooks#disable-or-remove-hooks)。（證據強度：官方 headless／hooks／cli-reference 文件與 GitHub CHANGELOG 一手互證，未實測遞迴是否真的中止。）

- **Code Mode 下 hook 規則會變**：實驗功能 Code Mode 讓 Claude 寫 JavaScript 串工具呼叫，`PreToolUse` hook 失敗或逾時時預設改為拒絕〔**已被取代（2026-11-30）**：v2.1.329 起 `command`／`http` hook 只有逾時預設拒絕，起不來或報錯等失敗通常照常進入權限檢查；要擋須顯式設 `"onFailure": "block"`，見[官方對照表](https://code.claude.com/docs/en/code-mode#tool-call-ran-after-a-hook-failed)，官方文件一手、未實測〕，shell 指令也可能以組合形式抵達 hook，細節見[官方文件](https://code.claude.com/docs/en/code-mode)。

## 推論出的設計原則

**要對資料流做 LLM 加工，把它放在資料落地端，不要放在 agent harness 端。**

harness 端（hook）受制於上述輸出契約：能回什麼、能不能非同步、會不會遞迴，全都不是你能決定的〔**已被取代（2026-12-24）**：這句只對設定檔裡的五種 hook 成立。用 Mods 可以在 harness 端呼叫模型、拿回文字、跑背景工作（[官方 Mods API](https://code.claude.com/docs/en/plugins/mods/api)，一手、未實測），所以「放在資料落地端」從唯一解變成取捨：只在 Claude Code 內用、加工量小，可以考慮 mod；要跨工具共用同一條加工路徑，或不想讓程式碼以自己的權限在本機跑，仍放落地端。取捨的分法是本頁判讀，非官方說法〕。而資料落地之後——Firestore trigger、資料庫 CDC、佇列消費者——沒有任何一條限制成立：非同步是預設、不會遞迴、想寫回哪個欄位都行，而且**同一份資料無論由哪個工具寫入都會經過同一條加工路徑**，跨 harness 的重複實作自然消失。

這個判準也適用於反方向：純粹的**放行判斷**（測試過了沒、這個指令危不危險）本來就該留在 hook，因為它需要的正是 hook 獨有的能力——在動作發生前介入。兩者的分工線是「你要的是決策還是內容」。

[[Claude-Code-記憶系統六層比較]] 裡的多數方案把 hook 當作記憶的注入與捕捉點，正落在 hook 擅長的那一側；而 [[Mem0]] 的 plugin hook 之所以會有可觀的原始碼實測消耗，也是因為它把加工塞進了 harness 的同步路徑（此為 0.3 之前的舊 plugin；0.3.x 已改為本地 capture、批次 flush，見 [[Mem0]]）。

[[用測試約束-AI-產碼]] 是「決策側」最乾淨的落地案例：要擋住 agent 繞過驗證的手法（`--no-verify`、skip 環境變數、改寫 hook 設定本身），需要的**恰好只有** allow/block 這一個能力，「內容過不去」在這個用途上完全不構成限制。該頁把它列為防繞過分層的第 2 層，並強調它只是其中一層——本頁的輸出契約分析解釋了為何這一層擋得住、也解釋了為何它擋不了「把規則本身改弱」那類繞過。

[[Agent-Skill-腳本路徑的規範與實況]] 是同一種「規範寫得到 ≠ 實作做得到」的另一個案例：該頁的落差不在輸出契約而在路徑解析——Agent Skills 規範要求 client 端把 skill 相對路徑改寫成絕對路徑，harness 未實作時裸相對路徑就會找不到檔。

[[Claude-Code-放手運行的安全與驗證]] 把「放行判斷」放進無人值守流程：任務完成與 session 結束前跑測試，失敗時在 stdout 印 `{"decision":"block","reason":"..."}` 並 `exit 0`，讓 Claude 回去修。只用 `exit 2` 有漏洞：這兩個事件若 stdout 空白、stderr 又含 `No such file` 或 `can't open`，會被當成腳本不存在而[放行](https://code.claude.com/docs/en/hooks#exit-code-output)，測試輸出很容易碰到（官方文件一手、未實測）。該頁也記下 Projects 的 cloud thread 不會執行 repo 內的 hook。

## 時間抗性註記

本頁依 2026-08-05 的官方 hooks 文件整理。事件清單與 type 支援矩陣會隨版本增修，`agent` type 尤其標明 experimental、行為可能變動；要精確判斷某個事件支不支援某個 type，一律回查官方文件的支援矩陣，別憑本頁的快照下結論。核心的輸出契約差異（`prompt`／`agent` 只回 allow/block）則是定位使然，比清單本身穩定。
