---
title: 平行 agent 同時跑測試的 CPU 超額分配
description: 多個 coding agent 各自跑平行測試造成 CPU 超額分配的成因與解法：減量、限 worker、計數號誌排隊、環境隔離與外移
created: 2026-12-09
updated: 2026-12-09
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - coding-agent
  - testing
---

本頁回答：在本機同時開 A、B、C、D 多個 coding agent，每個都跑測試，CPU 被吃滿怎麼辦。技術棧以 Node／前端（Vitest、Jest、Playwright）與 Laravel／PHP（Pest、ParaTest）為主。2026-12-09 輕量查證：主 agent 直接讀官方文件，沒有跑對抗式驗證；強度逐條標註。

## 一句話

問題出在兩層平行相乘：外層有 N 個 agent，每個測試在內層又開 M 個 worker。解法照效益排序：先減少要跑的量，再固定每份測試的 worker 數，接著用**計數號誌**限制同時跑幾份，最後才考慮外移到 CI 或雲端。

## 成因：巢狀平行造成超額分配

- 術語：**nested parallelism**（巢狀平行）導致 **oversubscription**（超額分配）。git worktree 只隔離檔案，不隔離機器，CPU、記憶體、port、本機資料庫仍然共用。Northflank 文章的原話是 "Git worktrees keep the agents' working files separate, but they don't isolate the underlying machine."（[Northflank, 2026-10-01](https://northflank.com/blog/how-to-run-multiple-coding-agents-in-parallel)。**廠商文章，該公司賣雲端隔離方案，偏向明顯。**）
- 各測試工具的預設 worker 數都跟著核心數走，所以實際情況比「4 個 agent × 4 個 worker = 16」更糟：
  - Vitest：非 watch 模式為「all available parallelism minus one core」（[Vitest maxWorkers](https://vitest.dev/config/maxworkers)，一手）
  - Jest：single run 為「number of the cores available on your machine minus one」（[Jest CLI](https://jestjs.io/docs/cli)，一手）
  - Laravel `--parallel`：「as many processes as there are available CPU cores」（[Laravel Testing](https://laravel.com/docs/testing)，一手）；Pest `--parallel` 同樣每個核心開一個 process（[Pest Optimizing Tests](https://pestphp.com/docs/optimizing-tests)，一手）
  - Playwright：官方平行頁沒寫預設值，只示範 `--workers`（[Playwright Parallelism](https://playwright.dev/docs/test-parallel)，一手）
  - 以 14 核機器為例，4 個 agent 同時跑 Vitest 或 Jest，最多可能開到 4 × 13 = 52 個 worker（依上列預設值推算）
- 記憶體常常比 CPU 先撐不住：每個 worker 都會把整套測試環境載入記憶體，一旦開始 swap，卡頓會比 CPU 滿載嚴重。（**推論，未實測。**）

## 解法一：減少要跑的量（效益最大）

| 工具 | 只跑受影響的測試 | 依據（一手） |
|---|---|---|
| Vitest | `vitest related <檔案> --run`；依 git 變更用 `vitest run --changed [since]`。只追靜態 import，動態 import 抓不到 | [Vitest CLI](https://vitest.dev/guide/cli) |
| Jest | `--findRelatedTests <檔案>`、`-o`（未 commit 的變更）、`--changedSince <分支或 commit>`；需要靜態相依圖 | [Jest CLI](https://jestjs.io/docs/cli) |
| Pest | `--tia`（Test Impact Analysis）：第一次記錄相依圖，之後只重跑受影響的測試，其餘重播快取結果 | [Pest Tia Engine](https://pestphp.com/docs/tia) |

Pest `--tia` 的限制（同一頁）：
- 必須裝 PCOV 或 Xdebug 才會運作
- 官方定位為本機開發用，不要加在 CI 指令
- 改到 config、route 這類相依圖外的檔案會重跑全部測試
- 比較基準是上次記錄的 baseline，不是某個 commit
- `tests/Pest.php` 寫 `pest()->tia()->locally();` 就會在本機自動啟用

搭配的流程規則：agent 改到一半只跑相關測試，全套只在任務收尾跑一次。這條寫進 `AGENTS.md`／`CLAUDE.md`。

## 解法二：固定每份測試的 worker 數

| 工具 | 參數 |
|---|---|
| Vitest | `--maxWorkers=4`，也接受 `50%` |
| Jest | `--maxWorkers=4`（`-w`），也接受 `50%` |
| Laravel | `php artisan test --parallel --processes=4` |
| Pest | `./vendor/bin/pest --parallel --processes=4` |
| Playwright | `--workers 4`，或 config 寫 `workers: 4` |

依據同上表的官方頁。注意百分比是對整台機器的核心數算，不知道還有幾個 agent 同時在跑，所以多 agent 的情況下用固定數字比較好。

## 解法三：計數號誌限制同時跑幾份

agent 的數量和開跑時間都是動態的，「總核心 ÷ agent 數」這種固定除法算不準。比較穩的做法是：**固定每份大小，只限制同時跑幾份**。測試工具一啟動就定好 worker 數、中途不能改，這個做法正好配合它的運作方式。總量用「每份 worker 數 × 份數 ≤ 核心數」來定，例如 14 核就設 4 × 3 = 12。

以下用 `flock`（util-linux 內建）寫的多名額號誌。名額放在 `git rev-parse --git-common-dir` 底下，這個路徑在所有 worktree 都指向同一個 `.git`，所以各 worktree 會共用名額：

```bash
#!/usr/bin/env bash
# scripts/heavy：同時最多 HEAVY_SLOTS 個重任務（預設 3），其餘排隊
slots="${HEAVY_SLOTS:-3}"
dir="$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null || echo "${TMPDIR:-/tmp}")/heavy-slots"
mkdir -p "$dir"
while :; do
  for i in $(seq 1 "$slots"); do
    exec {fd}>"$dir/slot$i"
    if flock -n "$fd"; then
      exec nice -n 10 "$@"   # 鎖跟著程序走，結束才釋放；exit code 原樣回傳
    fi
    exec {fd}>&-
  done
  sleep 1
done
```

- **實測（2026-12-09，WSL2）**：名額設 2、同時丟 5 個各睡 2 秒的任務，同一時間最多 2 個在跑，總共約 6 秒；被包住的指令 `exit 7`，外層也拿到 7。
- 接到指令裡，agent 照常打 `npm test`／`composer test` 就會自動排隊，不必靠指示檔：
  - `package.json`：`"test": "scripts/heavy vitest run --maxWorkers=4"`
  - `composer.json`：`"test": "scripts/heavy php artisan test --parallel --processes=4"`
- 限制：
  - 不要用它包 dev server 這類常駐程序，會一直佔著名額
  - 包住的指令如果自己 fork 出背景常駐子程序，子程序會繼承鎖、一直不釋放
  - 排隊時間算在指令的執行時間內。Composer script 有預設逾時，排隊久了可能被中斷，要另外調高（**依記憶，未查 Composer 文件**）
- 另一個選擇是 GNU parallel 的 `sem`（`sem --fg --id <名稱> -j 3 <指令>`）。**參數未核對**：官方頁抓取時回 429，本機也沒安裝。
- 正統名稱：這類全域名額池在 build 系統裡叫 **jobserver**（GNU make）。主流測試工具不支援，所以實務上用外層號誌代替。依當下負載決定要不要開跑的 **load-based scheduling** 有先搶先贏和 thundering herd 的問題，不建議用。（**通用知識，未另查。**）

## 解法四：隔離共用資源

- Laravel 平行測試會替每個 process 建一個加 token 後綴的資料庫，例如 `your_db_test_1`、`your_db_test_2`（[Laravel Testing](https://laravel.com/docs/testing)，一手）。
- **推論，未實測**：這個後綴只在單次執行內區分 process。兩個 worktree 如果共用同一份 DB 設定，可能撞到同名的 `_test_1`。要讓每個 worktree 的 `.env.testing` 各用自己的 `DB_DATABASE`。
- dev server 與 E2E 測試的 port 也要每個 worktree 各自分配，否則可能測到別的 worktree 的 server。
- 新建的 worktree 不會帶出 `.env`、`node_modules` 這類 untracked 檔案，每個都要重新複製和安裝，而重新安裝本身也吃 CPU。

## 解法五：在 agent 層設上限

- Claude Code 有環境變數 `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`，限制單一 session 同時跑的 subagent 數（預設至少 20），workflow 另有 `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS`（[env-vars 文件](https://code.claude.com/docs/en/env-vars)）。**強度：抓取時頁面被截斷，這兩條來自摘要、不是逐字原文。**
- 它只管 subagent 數，不管每個 subagent 跑的測試開幾個 worker，所以仍要搭配解法二和三。

## 解法六：外移

- 把 build 和測試交給 CI，或在遠端 VM、雲端環境跑 agent 本身。這是成本與設定最高的一步，前面幾條仍不夠時才考慮。
- The New Stack 有一篇報導，講開發者同時跑 50 個 agent 後 Mac 成為瓶頸，以及 Vercel 把 build／測試移到遠端 sandbox 的做法（[The New Stack](https://thenewstack.io/ai-agents-remote-sandboxes/)）。**本輪抓不到內文，細節來自搜尋摘要，引用前先回讀。**

## 勿引用

- 「Pest 有 `--dirty` 可以只跑未 commit 的變更」：主 agent 先前依記憶寫的，在 Pest CLI 參考頁、Optimizing Tests 頁和 TIA 頁都找不到（2026-12-09 查）。Pest 對應的功能是 `--tia`。

## 交叉引用

- 上游：[[平行跑多個-coding-agent-的工具選型]]。該頁選擇平行工具，本頁處理平行跑起來之後的本機資源爭用。
- 上限思維：[[Joey-Wang-agent-量放大後壞掉的周邊系統]]。該頁主張「派工前先設上限」，並估計筆電大約撐 5–10 個 agent；本頁把上限落到測試 worker 這一層。
- 人的上限：[[多-agent-的人類監督與介入]]。機器撐得住幾個是一回事，人審得過來幾個是另一回事，同時開幾個 agent 要取兩者中較小的。
