---
title: 平行 agent 同時跑測試的 CPU 超額分配
description: 多個 coding agent 各自跑平行測試造成 CPU 超額分配的成因與解法：減量、限 worker、號誌排隊、cgroup 總量上限、環境隔離與外移
created: 2026-12-09
updated: 2026-12-24
verified: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - coding-agent
  - testing
---

本頁回答：在本機同時開 A、B、C、D 多個 coding agent，每個都跑測試，CPU 被吃滿怎麼辦。技術棧以 Node／前端（Vitest、Jest、Playwright）與 Laravel／PHP（Pest、ParaTest）為主。2026-12-09 輕量查證：主 agent 直接讀官方文件，沒有跑對抗式驗證；強度逐條標註。2026-12-11 再上網補一輪：新增現成排隊工具、不改指令的限 worker 做法、cgroup 總量上限與遠端外移工具，同樣是主 agent 回讀原文加本機實測，沒有對抗式驗證。

## 一句話

問題出在兩層平行相乘：外層有 N 個 agent，每個測試在內層又開 M 個 worker。解法照效益排序：先減少要跑的量，再固定每份測試的 worker 數，接著用**計數號誌**限制同時跑幾份；要硬性保住桌面不卡，再加一層 cgroup 總量上限；最後才考慮外移到 CI 或雲端。

## 成因：巢狀平行造成超額分配

- 術語：**nested parallelism**（巢狀平行）導致 **oversubscription**（超額分配）。git worktree 只隔離檔案，不隔離機器，CPU、記憶體、port、本機資料庫仍然共用。Northflank 文章的原話是 "Git worktrees keep the agents' working files separate, but they don't isolate the underlying machine."（[Northflank, 2026-10-01](https://northflank.com/blog/how-to-run-multiple-coding-agents-in-parallel)。**廠商文章，該公司賣雲端隔離方案，偏向明顯。**）
- 各測試工具的預設 worker 數都跟著核心數走，所以實際情況比「4 個 agent × 4 個 worker = 16」更糟：
  - Vitest：非 watch 模式為「all available parallelism minus one core」（[Vitest maxWorkers](https://vitest.dev/config/maxworkers)，一手）
  - Jest：single run 為「number of the cores available on your machine minus one」（[Jest CLI](https://jestjs.io/docs/cli)，一手）
  - Laravel `--parallel`：「as many processes as there are available CPU cores」（[Laravel Testing](https://laravel.com/docs/testing)，一手）；Pest `--parallel` 同樣每個核心開一個 process（[Pest Optimizing Tests](https://pestphp.com/docs/optimizing-tests)，一手）
  - Playwright：「half of the number of logical CPU cores」，14 核機器一份測試就開 7 個 worker，每個 worker 還會各開自己的瀏覽器（[TestConfig.workers](https://playwright.dev/docs/api/class-testconfig#test-config-workers)、[Playwright Parallelism](https://playwright.dev/docs/test-parallel)，一手）
  - 以 14 核機器為例，4 個 agent 同時跑 Vitest 或 Jest，最多可能開到 4 × 13 = 52 個 worker（依上列預設值推算）
- 記憶體常常比 CPU 先撐不住：每個 worker 都會把整套測試環境載入記憶體，一旦開始 swap，卡頓會比 CPU 滿載嚴重。（**本機未實測。** 2026-12-11 補兩篇第一手經驗佐證，都是單一作者經驗、非量測：[koenvg](https://dev.to/koenvg/when-worktrees-share-ram-gba) 描述兩個 agent 先後跑 type-check 就把機器推進 swap，並指出 `tsc`、Vitest、帶型別規則的 ESLint 都可能各佔數 GB；[hopbox 作者](https://hackernoon.com/i-built-hopbox-to-stop-claude-code-from-killing-my-laptop)在 8 GB 筆電上被 OOM killer 砍程序。）

## 解法一：減少要跑的量（效益最大）

| 工具 | 只跑受影響的測試 | 依據（一手） |
|---|---|---|
| Vitest | `vitest related <檔案> --run`；依 git 變更用 `vitest run --changed [since]`。`related` 追得到靜態 import 和路徑寫死的 `import('./x.js')`，追不到路徑是變數的 `import(filepath)` | [Vitest CLI](https://vitest.dev/guide/cli) |
| Jest | `--findRelatedTests <檔案>`、`-o`（未 commit 的變更）、`--changedSince <分支或 commit>`；需要靜態相依圖 | [Jest CLI](https://jestjs.io/docs/cli) |
| Pest | `--tia`（Test Impact Analysis）：第一次記錄相依圖，之後只重跑受影響的測試，其餘重播快取結果 | [Pest Tia Engine](https://pestphp.com/docs/tia) |

agent 常在任務中途 commit，這時不帶參數的 `vitest run --changed` 會選不到任何測試。Vitest 5.1 起有實驗性的 `vitest run --since-last-run`，改以「每個測試上次執行後，它載入過的檔案有沒有變」來挑，不看 Git；第一次會全跑。它偵測不到新增的 `.env`、`__mocks__` 檔，所以收尾仍要跑一次全套（[Vitest Running Only Affected Tests](https://vitest.dev/guide/recipes/affected-tests)，官方文件一手、未實測）。

Pest `--tia` 的限制（[Pest Tia Engine](https://pestphp.com/docs/tia)）：
- 必須裝 PCOV 或 Xdebug 才會運作
- 官方定位為本機開發用，不要加在 CI 指令；唯一例外是專門錄製共享 baseline 的 CI 工作
- 相依圖與快取預設放在 `~/.pest/tia/<project-key>/`，key 由 git remote URL 算出，所以同一 repo 的所有 worktree 共用一份。想讓各 worktree 分開存，用 `pest()->tia()->directory('.pest/tia')` 指到專案內並加進 `.gitignore`，代價是每個新 worktree 要重錄 baseline 或從 CI 下載。多個 worktree 同時寫同一份快取會不會互相干擾，文件沒說、未實測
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

### 不改測試指令的做法（2026-12-11 補）

- **環境變數**：Vitest 讀 `VITEST_MAX_WORKERS`。官方效能指南的分片範例直接用它（[Vitest Improving Performance](https://vitest.dev/guide/improving-performance)，一手），原始碼 `packages/vitest/src/node/config/resolveConfig.ts` 也搜得到這個名稱。寫進 shell profile 或 agent 的環境設定，所有 worktree 都會套用。ParaTest 沒有對應的環境變數：`src/Options.php` 只有 `--processes` 與 `--max-processes` 兩個選項，未見讀取環境變數（2026-12-11 讀原始碼）。
- **CPU 親和性**：用 `taskset -c 0-3 <測試指令>` 把測試釘在 4 顆核心上。依核心數決定 worker 數的工具會跟著縮小，同時測試最多只吃這 4 顆，其餘核心留給桌面和 agent 本身。
  - **實測（2026-12-11，WSL2，14 核，Node 24）**：`nproc` 由 14 變 4；Node 的 `os.availableParallelism()` 由 14 變 4，`os.cpus().length` 仍是 14。所以效果取決於工具用哪個 API 數核心。
  - libuv 文件寫明 Linux 上會檢查呼叫執行緒的 CPU 親和性（[libuv misc](https://docs.libuv.org/en/v1.x/misc.html)，一手）。Jest（[getMaxWorkers.ts](https://github.com/jestjs/jest/blob/main/packages/jest-config/src/getMaxWorkers.ts)）與 Vitest（[maxWorkers 文件](https://vitest.dev/config/maxworkers)）都用 `os.availableParallelism()`，預設 worker 數會跟著縮小。**Playwright 不會**：它用 `os.cpus().length` 換算（[config.ts](https://github.com/microsoft/playwright/blob/v1.66.1/packages/playwright/src/common/config.ts)），仍照整機核心數開 worker、全擠在這 4 顆上，所以一定要另外設 `--workers`。（依原始碼與官方文件，未實跑三個工具。）
  - ParaTest 用 `fidry/cpu-core-counter` 的 `getCount()` 數核心（`src/Options.php`），該套件 README 說 Linux 上預設先用的 `nproc` 與 CPU 親和性 finder 會把計數限制在可用的 CPU（[cpu-core-counter README](https://github.com/theofidry/cpu-core-counter)，一手）。**推論 `taskset` 對 Laravel／Pest 平行測試同樣有效，本機沒有 PHP、未實測。**
  - 限制：所有 agent 的測試擠在同一組核心上，彼此仍會互搶，只是不拖累其他核心；記憶體不受限。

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
  - `composer.json`：`"test": ["Composer\\Config::disableProcessTimeout", "scripts/heavy php artisan test --parallel --processes=4"]`（第一項用來關掉 Composer 的逾時，理由見下方限制）
- 限制：
  - 不要用它包 dev server 這類常駐程序，會一直佔著名額
  - 包住的指令如果自己 fork 出背景常駐子程序，子程序會繼承鎖、一直不釋放
  - 排隊時間算在指令的執行時間內。Composer script 預設 300 秒逾時，排隊加執行超過就會被中斷。可像上面範例針對單一 script 關掉，也可設環境變數 `COMPOSER_PROCESS_TIMEOUT=0`，或用 `composer run-script --timeout=0 test`（[Composer Scripts](https://getcomposer.org/doc/articles/scripts.md#managing-the-process-timeout)，官方文件一手、未實測）
- **現成工具（2026-12-11 補）**，兩個都是互斥鎖，同名的鎖一次只放行 1 份，不是多名額：
  - [agent-flock](https://github.com/koenvg/agent-flock)：Rust 寫的小型 CLI，可經 npm 安裝（`@koenvg/agent-flock`），用法是 `agent-flock --lock high-memory -- vitest run`。鎖放在 `/tmp/agent-flock-<uid>`，跨所有 worktree 與 repo；等待沒有逾時；exit code 原樣回傳。作者建議依瓶頸命名鎖，例如型別檢查、測試、lint、build 共用一把 `high-memory`。（README 一手。**強度：2026-08 建立、查詢時 0 顆星，作者自述還在個人 repo 試用。**）
  - [claude-code-merge-queue](https://github.com/funador/claude-code-merge-queue) 的 `build-lock -- <指令>`：以 repo 為單位的 FIFO 鎖，不設逾時，改用持有者 PID 是否還活著判斷鎖有沒有失效，所以 `kill -9` 之後不會卡死。它主要是本機 merge queue，鎖只是其中一個指令。（README 與[作者文章](https://dev.to/jesse_heaslip/does-your-git-log-look-like-a-rebase-fight-club-for-claude-agents-514h)，一手；查詢時 132 顆星。）
  - [block/agent-task-queue](https://github.com/block/agent-task-queue)（2026-12-14 補）：Block 開源的 MCP server，agent 呼叫 `run_task` 工具送指令，排進 SQLite 管理的 FIFO 佇列；另有 CLI `tq` 給人手動排同一個佇列。預設所有指令共用一個全域佇列、一次 1 份；可用 `queue_name` 分佇列並行，或用 `--queue-capacity` 讓同一類佇列合計最多 N 份。排隊沒有逾時，逾時只從開始執行算起；agent 程序死掉時，下一個任務會偵測到、清掉孤兒程序與失效的鎖。完整輸出寫進檔案，只回傳一行結果，失敗時附最後 50 行，用來省 token。走 MCP 而不是包裝腳本的理由：agent 工具的 shell 有內建逾時，排隊久了會被砍。**已被取代（2026-12-24，僅限 Claude Code）**：前景指令到逾時後，Claude Code 可以把它移到背景繼續跑，本機互動 session 的背景指令也沒有時間上限，所以用包裝腳本排隊不一定會被砍；`-p`、SDK、CI、雲端這類無人值守的 session 仍有背景時限，一般 30 分鐘、`-p` 直接帶文字 prompt 時 10 分鐘（[Claude Code tools reference](https://code.claude.com/docs/en/tools-reference)；官方文件一手，用字是「can move」、未實測，其他 agent 未查）。**繞過問題**：Claude Code 若有 `Bash(./gradlew:*)` 這類允許規則，agent 會直接用 Bash 跑、完全不經佇列，README 要求刪掉這類規則並在 `CLAUDE.md` 要求優先用 MCP 工具；沒有用 hook 強制擋。（README 與 [Block 部落格 2026-01-14](https://engineering.block.xyz/blog/the-missing-piece-for-local-ai-development)，一手。**強度**：Block 自述「平常不到 3 分鐘的 build 被拖到 15 分鐘」、上線後「同時跑兩三個 agent 機器仍順」，屬單一公司自述、非量測報告；README 的「第二份 build 快 6 倍」作者自己歸因於 Gradle 快取，不是佇列本身。查詢時 82 顆星；README 列 macOS／Linux，沒列 Windows。）
  - **成熟的通用任務佇列（2026-12-14 補，星數與日期以 GitHub API 查詢當日為準）**：不是為 agent 寫的，但專案規模和維護年資遠大於上面幾個 agent 專用工具。
    - [pueue](https://github.com/Nukesor/pueue)（2015 年建立、約 6.5k 顆星、2026-11 仍有發版）：常駐 daemon 管佇列，可分多個 group、每個 group 各設同時跑幾份（`pueue parallel --group <名稱> <數量>`），日誌寫到磁碟、當機後仍在，有 `wait`、`follow`、`status` 子命令；README 寫 Linux、macOS、Windows 都支援。`pueue add` 有 `--group`、`-w`（工作目錄）、`--print-task-id`（只回傳 task id）等參數（讀 `pueue/src/client/cli.rs`）。因為 `add` 會立刻回傳，agent 可以先拿 task id、再分次查狀態，不會撞到 shell 逾時。**不要用不帶參數的 `pueue wait` 判斷成敗**：它只等任務結束，任務失敗也正常返回。要寫 `pueue wait --status success <id>`，任務失敗時會以 1 結束；原始 exit code 不會傳出來，要另外看 `status` 或 `log`（[CHANGELOG](https://github.com/Nukesor/pueue/blob/main/CHANGELOG.md) 與 [wait.rs](https://github.com/Nukesor/pueue/blob/main/pueue/src/client/commands/wait.rs)，一手、未實跑）。
    - [nq](https://github.com/leahneukirchen/nq)（2015 年建立、約 3.1k 顆星）：極簡的排隊工具，不需要 daemon。同一個佇列嚴格一次只跑 1 份，**沒有多名額**；佇列預設以目前目錄為單位，各 worktree 要共用就得把 `$NQDIR` 指到同一個目錄，否則各排各的、等於沒限制。送出後立即返回，用 `nq -w` 等待（README 一手、未實測）。
    - task-spooler（`ts`／`tsp`，Debian／Ubuntu 有套件）：`-S <數量>` 設同時跑幾份，`-N <數量>` 讓一份任務佔多個名額，適合「重測試算 2 份」這種情況（[tsp man page](https://manpages.ubuntu.com/manpages/jammy/man1/tsp.1.html)，一手）。單一使用者、單機。
    - 這些工具都不會阻止 agent 直接跑測試，繞路問題和 agent-task-queue 一樣，要另外用 hook 擋。
  - 取捨：互斥鎖最省記憶體，但 3 分鐘的測試排 4 份就是 12 分鐘。機器核心多、記憶體夠時，上面的多名額腳本吞吐量較高；記憶體吃緊時用互斥鎖。
- 另一個選擇是 GNU parallel 的 `sem`（`sem --fg --id <名稱> -j 3 <指令>`）。`-j` 預設 1，等於互斥鎖。**`--fg` 不能省**：預設會把指令丟到背景就返回，agent 會在測試還沒跑完時以為成功。`--semaphoretimeout` 設正數是等太久就強行開跑，負數是等太久就放棄退出（[sem man page](https://manpages.debian.org/unstable/parallel/sem.1.en.html)，官方手冊、未實測）。
- 正統名稱：這類全域名額池在 build 系統裡叫 **jobserver**（GNU make）。主流測試工具不支援，所以實務上用外層號誌代替。依當下負載決定要不要開跑的 **load-based scheduling** 有先搶先贏和 thundering herd 的問題，不建議用。（**通用知識，未另查。**）

## 解法四：隔離共用資源

- Laravel 平行測試會替每個 process 建一個加 token 後綴的資料庫，例如 `your_db_test_1`、`your_db_test_2`（[Laravel Testing](https://laravel.com/docs/testing)，一手）。
- **推論，未實測**：這個後綴只在單次執行內區分 process。兩個 worktree 如果共用同一份 DB 設定，可能撞到同名的 `_test_1`。要讓每個 worktree 的 `.env.testing` 各用自己的 `DB_DATABASE`。
- dev server 與 E2E 測試的 port 也要每個 worktree 各自分配，否則可能測到別的 worktree 的 server。
- 新建的 worktree 不會帶出 `.env`、`node_modules` 這類 untracked 檔案，每個都要重新複製和安裝，而重新安裝本身也吃 CPU。

## 解法四之二：用 cgroup 設總量上限（2026-12-11 補）

排隊靠的是每個指令都乖乖走包裝腳本；cgroup 是作業系統強制的上限，繞不過去，適合當最後一道保險。

- **systemd slice**：把所有 agent 的測試丟進同一個 slice，上限設在 slice 上，裡面不管開幾個 worker，合計都超不過。
  - 設上限：`systemctl --user set-property agent-tests.slice CPUQuota=800% MemoryMax=12G`
  - 跑測試：`systemd-run --user --scope --quiet --slice=agent-tests.slice <測試指令>`
  - `CPUQuota` 的百分比以單顆核心為單位，800% 就是 8 顆核心的量（[systemd.resource-control](https://www.freedesktop.org/software/systemd/man/latest/systemd.resource-control.html)，一手）。
  - **實測（2026-12-11，WSL2，systemd user session）**：slice 設 `CPUQuota=200%` 後，在裡面開 2 個 scope、共 8 個忙迴圈跑 4 秒，slice 的 `cpu.stat` 只累計約 8.2 秒 CPU 時間（不設上限約 32 秒）；`memory.max` 也寫入成功；被包住的指令 `exit 7`，外層拿到 7。
  - 限制：cgroup 只限用量，不會讓測試工具少開 worker，所以 worker 仍然超開、只是被節流，測試會變慢但機器不卡。要搭配解法二。**已被取代（2026-12-24）**：這句對較新 Node 上的 Vitest、Jest 不成立。libuv 1.51 起（[Node 22.17 以上、24.2 以上](https://nodejs.org/dist/index.json)）計算可用核心數時會從所在 cgroup 逐層往上讀 CPU 配額，slice 設 800% 時這兩個工具的預設 worker 會依 8 核計算（[linux.c](https://github.com/libuv/libuv/blob/v1.51.0/src/unix/linux.c)，原始碼一手；本機只測過把 `CPUQuota=800%` 直接設在 scope 上，Node 24 的 `availableParallelism()` 由 14 變 8，未測 slice、未實跑測試工具）。更早的版本（含 Node 20）看不到設在 slice 上的配額。
    - 仍不會縮小的：Playwright（用 `os.cpus().length`）、上述更早的 Node，以及 ParaTest／Pest（`getCount()` 不計 CPU 配額）。
    - 解法二、三仍然需要：每份測試看到的都是整個 slice 的配額，N 份同時跑還是會超開 N 倍。
  - 超過 `MemoryMax` 的程序會被 OOM kill，測試會以失敗收場。官方建議以 `MemoryHigh`（超過時減速並回收記憶體）為主要手段，`MemoryMax` 當最後防線（同一份 man page）。
- **測試跑在容器裡時，主機端的限制管不到**：每個 worktree 各起一組 Docker Compose 時，測試程序是 Docker daemon 的子孫，不是你下指令那個 shell 的子孫，所以主機端的 `taskset` 和 `systemd-run` 都套不上去。
  - **實測（2026-12-11，WSL2＋Docker Desktop）**：主機用 `taskset -c 0-3 docker exec <容器> nproc`，容器內仍回報 14。
  - 上限要改設在 Compose 的 service 上：`cpuset: "0-3"` 指定可用的核心，`cpus` 設 CPU 配額，`mem_limit` 設記憶體上限（[Compose 檔案參考](https://docs.docker.com/reference/compose-file/services/)，一手，讀的是 docker/docs 原始檔）。要讓測試工具跟著少開 worker，用 `cpuset`：`cpu-core-counter` README 明寫 `nproc` 與親和性 finder 會反映 `docker run --cpuset-cpus`。`cpus` 配額只有部分工具看得到：
    - **Vitest、Jest**：`cpus` 或 `cpuset` 都行，但只設 `cpus` 時需要 Node 22.12 以上。實測（2026-12-24，14 核、`docker run --cpus=2`）Node 22、24 的 `availableParallelism()` 回報 2，Node 20 仍回報 14；改用 `--cpuset-cpus=0-3` 時三個版本都回報 4。
    - **ParaTest、Pest**：用 `cpuset` 或 `--processes`。它們呼叫的 `getCount()` 不計 `--cpus` 配額（[cpu-core-counter README](https://github.com/theofidry/cpu-core-counter)，一手）。
    - **Playwright**：兩者都沒用，要自己設 `workers`。它用的 `os.cpus().length` 在上述實測中一律是 14。
  - **跨所有 Compose 專案的總量上限（2026-12-14 實測）**：Docker 的 `--cgroup-parent`（Compose 的 `cgroup_parent`）可以把各 worktree 的容器放進同一個父 cgroup，再對父 cgroup 設上限，等於 Docker 版的 systemd slice。
    - **實測（WSL2＋Docker Desktop，cgroup v2、cgroupfs 驅動）**：兩個容器都用 `--cgroup-parent=/agenttest`、合計 8 個忙迴圈；不設上限時 4 秒累計約 27 秒 CPU，對父 cgroup 寫 `cpu.max` 為 `200000 100000`（2 顆核心）後降到約 8.1 秒。
    - 設上限要進 Docker Desktop 的 VM：開一個 `--privileged --cgroupns=host` 的容器，在裡面 `mount -t cgroup2 none /m`，再寫 `/m/agenttest/cpu.max`、`memory.max`。直接 bind mount `/sys/fs/cgroup` 看不到這個目錄，因為 Docker Desktop 的 dockerd 本身跑在容器裡。
    - 限制：父 cgroup 在第一個容器啟動時才建立；Docker Desktop 重啟後設定是否保留**未測，推論會消失**，要在啟動流程裡重設。它只節流、不讓工具少開 worker，因為容器預設看不到自己 cgroup namespace 之外的配額（[cpu-core-counter README](https://github.com/theofidry/cpu-core-counter) 有同樣說明；對 Node 屬推論、未實測），要搭配 `cpuset` 或解法二。
  - 排隊腳本不受影響：把 `docker compose exec ... <測試指令>` 整條包進解法三的腳本即可，鎖由主機端的 docker CLI 程序持有。（**推論，未實測。**）
  - 每組 Compose 本身也佔記憶體，閒置的 worktree 環境要記得 `docker compose down`。
- **WSL2 整機上限**：`%UserProfile%\.wslconfig` 的 `[wsl2]` 區段可設 `processors`（預設等於 Windows 的邏輯處理器數）與 `memory`（預設為 Windows 總記憶體的 50%）（[Microsoft WSL 設定文件](https://learn.microsoft.com/en-us/windows/wsl/wsl-config)，一手）。把 `processors` 設得比實體核心少，Windows 端就一定留有核心，而且 WSL 裡所有工具看到的核心數都跟著變小，worker 數自動縮。代價是 WSL 裡所有工作都受限，改完要 `wsl --shutdown` 再重啟才生效（同一頁）。

## 解法五：在 agent 層設上限

- Claude Code 有環境變數 `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`，限制單一 session 同時跑的 subagent 數（預設至少 20），workflow 另有 `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS`（[env-vars 文件](https://code.claude.com/docs/en/env-vars)）。**已被取代（2026-12-24）**：v2.1.349 起 subagent 預設上限提高到 64（記憶體 4 GB 以下為 32），不主動調低就幾乎沒有保護；ultracode session 不受這個上限限制，workflow 的 agent 也不計入。workflow 單次執行預設最多 16 個 agent，CPU 較少時更少，可設 1–256（[sub-agents 文件](https://code.claude.com/docs/en/sub-agents#concurrent-subagent-limit)與 env-vars 文件，官方一手）。
- 它只管 subagent 數，不管每個 subagent 跑的測試開幾個 worker，所以仍要搭配解法二和三。
- **限制指令的記憶體**：Linux 與 WSL 上啟動 Claude Code 前設 `CLAUDE_CODE_TOOL_MEMORY_LIMIT=4G`（需 v2.1.233 以上），就會用 cgroup 限制該 session 所有 shell 指令合計的記憶體，超過時由 kernel 砍掉指令，不必自己建 systemd slice。它按 session 計算，開 N 個 session 要自己把總量除以 N；cgroup 建不起來時指令會不受限地執行，原因只寫在 debug log（[tools reference](https://code.claude.com/docs/en/tools-reference#memory-limit-on-linux-and-wsl)，官方文件一手、未實測）。測試跑在 Docker 容器裡時，推論同樣管不到，理由見上一節。

## 解法六：外移

- 把 build 和測試交給 CI，或在遠端 VM、雲端環境跑 agent 本身。這是成本與設定最高的一步，前面幾條仍不夠時才考慮。
- **只外移重指令，agent 留在本機（2026-12-11 補）**：[hopbox](https://github.com/Itz-Agasta/hopbox) 把指令前面加上 `hopbox run`，就會用 rsync 把 repo 同步到一台 SSH 連得到的機器、在那邊跑、把輸出串回來並回傳原 exit code。每個 worktree 在遠端各有一份副本，每個工作跑在自己的 systemd scope 裡並設記憶體上限；遠端連不上時直接報錯，不會偷偷改在本機跑。作者列出自己手寫 `rsync`＋`ssh` 時踩過的坑：多個 agent 同步到同一個遠端資料夾互相蓋檔、每個新 worktree 都是冷啟動 build、本機 ssh 被砍後遠端工作繼續佔記憶體、用 `| tail` 截輸出會把失敗的 exit code 蓋成 0。（[作者文章](https://hackernoon.com/i-built-hopbox-to-stop-claude-code-from-killing-my-laptop)，一手、單一作者經驗；**repo 2026-11 建立、查詢時 3 顆星，作者的例子是 Rust 專案，Node／PHP 專案未見實例。**）文中另提到同類工具 `rr` 與 [Offload](https://github.com/srawlin/offload)，本輪只確認 Offload 的 repo 存在，沒有讀內容。
- **Vercel 的現成做法，適合 Node／前端專案**：安裝 Vercel Plugin（`npx plugins add vercel/vercel-plugin`）後，要求 agent 用其中的 `offload-to-sandbox` skill 把 build 與測試送到 Vercel Sandbox 跑，再把結果收回來，需要有 Vercel 專案（[Vercel Plugin 文件](https://vercel.com/docs/agent-resources/vercel-plugin)，官方一手、未實測）。Vercel CTO Malte Ubl 說 sandbox 從已裝好相依套件的快照啟動，再複製目前的原始碼，未 commit 的變更也包含在內；報導同時指出 Vercel 沒有提供本機與遠端的總時間或成本比較，只跑少數 agent、程式碼不大時本機可能更划算（[The New Stack](https://thenewstack.io/ai-agents-remote-sandboxes/)，[存檔](https://web.archive.org/web/20261204050416/https://thenewstack.io/ai-agents-remote-sandboxes/)；媒體轉述，Vercel 是 sandbox 賣方）。

## 主流做法：照規模分三級（2026-12-14 補）

公開資料幾乎都是廠商部落格與個人心得，沒有系統性調查，以下是常見的實務做法，不是有數據的業界標準。

1. **少量 agent：本機 worktree＋少開幾個。** 多數文章停在這一級。Northflank 的建議是少開幾個或換更強的機器（[Northflank](https://northflank.com/blog/how-to-run-multiple-coding-agents-in-parallel)，廠商文章）；Emdash 文件建議盯著 CPU、記憶體並錯開啟動（**勿引用**：原文件頁已下架，當初也只看到搜尋摘要，現在查不到出處）。同時開幾個的經驗值多落在 3–4 個，但理由不同：[gitworktree.org Codex 指南](https://gitworktree-org.pages.dev/ai-tools/codex-docker)說的是多數開發機器的實際上限，[jcamarate](https://dev.to/jcamarate/claude-code-worktrees-parallel-agents-without-the-conflicts-3fnl) 說的是人追蹤分支與合併順序的負擔（**都是作者意見、非量測**）。
2. **中量 agent：本機排隊，重指令輪流跑。** 有公司級實例的是上面的 block/agent-task-queue；其餘是 agent-flock、claude-code-merge-queue 這類個人專案，以及針對模擬器與實體測試機的 [mic-lock](https://github.com/blink22/mic-lock)。共同弱點是 agent 可以繞過：只有經過包裝腳本或 MCP 工具的指令才會排隊。
3. **大量 agent：重指令外移到遠端 sandbox。** Vercel 讓 agent 留在本機、build 與測試送到遠端（做法與限制見解法六）。sandbox 供應商有 E2B、Daytona、Modal 等，比較文多由 Modal 自己寫，偏向明顯（[Modal](https://modal.com/resources/best-code-execution-sandboxes-ai-agents)）。

**agent 廠商沒有官方的本機資源協調方案**（2026-12-14 查）。**已被取代（2026-12-24）**：Claude Code 已能限制單一 session 的指令記憶體（見解法五），但三家的文件仍沒有 CPU 上限，也沒有跨 session 的排隊機制（官方文件一手；「沒有」只代表在下列頁面沒看到）。Claude Code（[worktrees 文件](https://code.claude.com/docs/en/worktrees)）、Codex（[worktrees](https://developers.openai.com/codex/app/worktrees)、[local environments](https://developers.openai.com/codex/app/local-environments)）、Cursor（[worktrees 文件](https://docs.grok.com/build/agents-window/configuration/worktrees)，已移到 docs.grok.com，產品名改寫為 Grok Build）的 worktree 文件都只用 worktree 隔離檔案，再加上新 worktree 的 setup script，沒有提到同時跑測試的 CPU、記憶體排程。三家官方對重負載的答案都是第 3 級：把 agent 整個移到雲端環境跑（Codex 的 [cloud environments](https://developers.openai.com/codex/environments/cloud-environments)、Cursor 的 cloud agents）。所以除了上述記憶體上限，「官方」只存在於元件層：測試工具的 worker 參數、Compose 的資源限制、systemd／cgroup、`.wslconfig`，要自己組起來。

每個 worktree 各起一組 Docker Compose 時，Compose 會依專案名稱區分 container、volume、network，名稱預設取自專案目錄名（[Compose project name](https://docs.docker.com/compose/how-tos/project-name/)，官方一手），剩下要處理的是寫死的主機 port（[Atomic Object](https://spin.atomicobject.com/?p=3674367)，**只看到搜尋摘要**）。compose 檔若寫死頂層 `name:`，各 worktree 會變成同一個專案，要改用 `COMPOSE_PROJECT_NAME` 或 `-p` 各自指定。這是最重也最完整的隔離；另一派主張共用一組 stack、只依 worktree 分 DB 名稱與快取 namespace，以免每份都複製一套資料庫（[piechowski.io](https://piechowski.io/post/setup-script-git-worktrees/)，單一作者經驗；代價是重啟共用資料庫會中斷所有 worktree，需要不同服務版本的分支也不能共用）。每個 worktree 一組的現成工具有 [worktree-compose](https://github.com/mostafasudo/worktree-compose)，會讀既有的 compose 檔，替每個 worktree 配置獨立的主機 port、容器、資料庫 volume 與 env 檔（README 自述、未實測）。

## 勿引用

- 「Pest 有 `--dirty` 可以只跑未 commit 的變更」：主 agent 先前依記憶寫的，在 Pest CLI 參考頁、Optimizing Tests 頁和 TIA 頁都找不到（2026-12-09 查）。Pest 對應的功能是 `--tia`。**已被取代（2026-12-24）**：`--dirty` 確實存在，可以引用，但它只挑「測試檔本身有未 commit 變更」的測試，改了 `app/` 的程式碼不會選到受影響的測試，PHPUnit 語法的測試則一律會跑；要跑受影響的測試仍用 `--tia`（[Pest Filtering Tests](https://pestphp.com/docs/filtering-tests) 與 [GitDirtyTestCaseFilter.php](https://github.com/pestphp/pest/blob/5.x/src/TestCaseFilters/GitDirtyTestCaseFilter.php)，官方文件與原始碼，未實測）。

## 交叉引用

- 上游：[[平行跑多個-coding-agent-的工具選型]]。該頁選擇平行工具，本頁處理平行跑起來之後的本機資源爭用。
- 上限思維：[[Joey-Wang-agent-量放大後壞掉的周邊系統]]。該頁主張「派工前先設上限」，並估計筆電大約撐 5–10 個 agent；本頁把上限落到測試 worker 這一層。
- 人的上限：[[多-agent-的人類監督與介入]]。機器撐得住幾個是一回事，人審得過來幾個是另一回事，同時開幾個 agent 要取兩者中較小的。
