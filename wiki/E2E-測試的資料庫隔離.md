---
title: E2E 測試的資料庫隔離
description: 端到端測試為什麼必須用獨立資料庫、獨立到什麼程度、重置點該放哪，以及平行執行與誤刪正式資料的防線
created: 2026-08-28
updated: 2026-12-24
verified: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - testing
  - laravel
  - vue
---

> [[專案測試流程|總覽]] 第 3 層（最外層）的環境問題。本頁只談**資料庫**，不談 E2E 該測哪些路徑。

**本頁狀態**：內容為通用工程實務的綜合，**尚未在本專案實測**；下面的做法在落地時要按實際環境驗證，尤其是平行 worker 與守衛那兩節。

## 結論

E2E 的資料庫要獨立。這裡的「獨立」指**獨立的 database**，不必是獨立的 DB server——同一台 MySQL 開一個只給 E2E 用的 database 就滿足了。

## 為什麼不能跟開發環境共用

關鍵在於 E2E 收尾**不能靠交易回滾**。第 2 層的整合測試（[[專案測試流程-後端-Laravel]] 的 `Feature` testsuite）可以用 `RefreshDatabase` 把每條測試包在交易裡跑完就退回，因為測試碼與被測碼在同一個進程、同一條連線上。E2E 不是：瀏覽器發出的請求由另一個進程、另一條連線處理，測試端開的交易根本包不住它。

**已被取代（2026-12-24）**：能不能靠交易回滾，取決於請求由哪個進程處理。Dusk（[官方文件](https://laravel.com/docs/dusk#resetting-the-database-after-each-test)明寫不可用 `RefreshDatabase`），以及獨立執行、打另一個 server 的 Playwright，仍然不行，以下各節都以這種情況為前提。Pest 4 起的瀏覽器測試在測試進程內處理請求，可以直接用 `RefreshDatabase` 回滾，見「工具選擇補記」；但它第一次執行會用 `migrate:fresh` 重建整個 schema，所以一樣需要獨立的 database。（強度：官方文件與[原始碼](https://github.com/laravel/framework/blob/13.x/src/Illuminate/Foundation/Testing/RefreshDatabase.php)一手，未實測。）

所以在請求跨進程的情況下，**E2E 寫進去的資料是真的留下來的**。跟開發用的 database 共用會出現三種痛：

- 手上的開發資料被測試的清理動作掃掉，或被測試造的假資料污染到難以分辨
- 測試因為 database 裡剛好存在某筆手動建的資料而通過或失敗，換一台機器就重現不出來
- 完全沒辦法平行跑——兩個 worker 同時造資料就互相踩

第二點是最貴的：它讓失敗變成不可信的訊號，而不可信的測試很快就會被整批忽略，這正是 [[專案測試流程]] 說的「測試寫了但沒人跑，比沒有測試更糟」。

## 獨立到什麼程度

| 情境 | 做法 |
|---|---|
| 本機跑 E2E | 同一台 DB server 上另開一個 database，用專屬的環境設定檔指向它 |
| CI | 每次跑起一個乾淨的 DB 容器，跑完即丟——隔離最徹底，也不必寫清理邏輯 |
| 平行 worker | **每個 worker 一個 database**，開跑前依 worker 編號建立 |

平行那條是硬需求，不是優化。E2E 慢，遲早會想開平行；只要多個 worker 共用同一個 database，flaky 就是時間問題，而且症狀是隨機的、很難歸因到「共用 DB」這個原因上。要開平行就先把 database 拆開。例外是只有少數測試會動到全域狀態的情況，可以不拆，做法見下方 `lock` 一段。

用 Playwright 自行分庫時，編號要取 `parallelIndex`（環境變數 `TEST_PARALLEL_INDEX`），不要取 `workerIndex`：測試失敗後 worker 會重啟，[前者不變、後者換新號](https://playwright.dev/docs/test-parallel)，用後者會連到沒有事先建好的 database。（索引行為為官方文件一手，連不到庫是由此推得。）

如果只有少數幾條測試會動到全域狀態，可以不分庫：Playwright 能替測試宣告同名的 [`lock`](https://playwright.dev/docs/test-parallel#test-locks)，同名的不會同時執行，其他照常平行，所以會讀到那份狀態的測試也要掛同一個 lock。其餘測試仍要各用各的資料，官方範例就是共用一個資料庫、每個 worker 一個使用者。（官方文件一手，未實測。）

## 不要用 SQLite

第 2 層為了速度改用 in-memory SQLite（第 1 層本就不碰資料庫）是可接受的取捨，E2E 不是。E2E 存在的理由就是驗證**真實堆疊**；換掉資料庫等於在最外層親手拆掉它唯一的價值。

差異不是理論上的：型別轉換、外部鍵約束的實際執行、鎖的行為、分組查詢的嚴格程度（MySQL 的 `ONLY_FULL_GROUP_BY` 這類 SQL mode）在兩者之間都不一樣。用 SQLite 跑 E2E，測到的是一個不存在的系統，而且它會綠。

## 重置點放在套件開始，不是每條測試之間

本節適用於請求由另一個進程處理的工具（Dusk、獨立執行的 Playwright）；Pest 的瀏覽器測試可以逐條回滾，不需要這套節奏。

E2E 昂貴，逐條 refresh database 會慢到沒人願意跑，於是就沒人跑。可行的節奏是：

1. **整套開始前**跑一次 migration，並灌入一份固定 fixture（角色、基礎設定、必要的關聯資料）
2. **每條測試自己造自己要的資料**，並用唯一值（時間戳、UUID）避開撞名，讓同時跑的測試互不干擾
3. 測試之間**不重置**

代價是測試之間有殘留資料，所以斷言不能寫成「列表共有 3 筆」這種依賴全域狀態的形式——要斷言的是**自己剛造的那筆**存不存在、值對不對。這跟 [[專案測試流程]] 的「斷言要具體」是同一條紀律在 E2E 的形態：弱斷言在這裡不只是容忍錯誤，還會直接變成隨殘留量增加而崩掉的 flaky。

這個節奏與 Playwright 官方的隔離原則相容：官方要求 "Each test should be completely isolated from another test and should run independently with its own local storage, session storage, data, cookies etc."（[best practices](https://playwright.dev/docs/best-practices)，**high**），談資料時只要求控制資料，沒規定每條測試都重置 database。「每條自己造、只斷言自己那筆」就是 E2E 能做到的隔離。

**fixture 要固定、可重現**。用寫死的 seeder，不要用隨機 factory 灌初始資料——隨機資料讓失敗無法重現，而 E2E 的失敗本來就最難查。

## 防止跑到正式資料庫

E2E 的清理動作（重建 schema、清表）具破壞性，一旦環境設定檔選錯就是不可逆的事故。靠紀律記得不夠，要有機器擋。

做法是在執行破壞性動作前加一道守衛：檢查目前連線的 database 名稱是否符合約定（例如必須含 `_e2e` 字樣），不符合就直接中止。這條檢查很便宜，而且它擋的是那種只會發生一次、但發生就無法補救的錯誤。

同一個理由，E2E 用的環境設定檔要進版控忽略清單、或至少與正式設定明確分檔，不讓「複製一份改一改」變成預設操作。

## 擋住刪除與付款請求的漏洞（2026-11-23）

不想讓 E2E 觸發刪除或真實付款時，常見做法是用 Playwright 的 `page.route` 攔截：`route.abort()` 讓請求失敗，`route.fulfill()` 回假回應且不經網路（[network 文件](https://playwright.dev/docs/network)，**high**）。但它至少有三個攔不到的地方：

- **只攔瀏覽器發出的請求。** 若是 Laravel 後端去呼叫金流 API，瀏覽器端看不到那個請求，要在後端用 `Http::fake` 或金流商 sandbox 金鑰。（推論：由攔截的作用範圍推出，非該頁原文。）
- **Service Worker 會接管請求。** 前台若註冊了 Service Worker（例如 MSW），請求會 "invisible to browserContext.route() and page.route()"，官方建議把 `serviceWorkers` 設為 `'block'`（同上，**high**）。
- **重新導向之後的請求。** Playwright 只對原始請求呼叫一次攔截函式，之後的重新導向由瀏覽器自行跟隨（[Redirects 一節](https://playwright.dev/docs/network#redirects)，**high**）。所以前端先打自己的後端、後端再用 302 導向金流頁時，只攔金流網址不會觸發，要攔最初那個請求，或讓後端改用 sandbox。（金流情境為推論。）

## 工具選擇補記

Laravel 官方 Dusk 文件現在寫 "For new projects, we recommend using Pest for browser testing"（[Dusk 文件](https://laravel.com/docs/dusk)，**high**）。Pest 4 起的 [browser testing](https://pestphp.com/docs/browser-testing) 底層是 Playwright，可與 Unit／Feature 測試放同一套件。資料庫隔離上，它比 Dusk 或獨立執行的 Playwright 省事：

- **可以沿用 `RefreshDatabase`。** 它在測試進程內起 HTTP server，用同一個 Laravel 容器處理瀏覽器的請求，所以測試端的交易包得住；官方範例也假設已啟用這個 trait。（官方文件加 [plugin 原始碼](https://github.com/pestphp/pest-plugin-browser/blob/5.x/src/Drivers/LaravelHttpServer.php)，未實測。）
- **平行時自動分庫。** 用 `--parallel` 執行時，Laravel 會[替每個進程建立並遷移一個測試庫](https://laravel.com/docs/testing#parallel-testing-and-databases)（如 `your_db_test_1`），不必自己寫；前提是測試用了 `RefreshDatabase` 這類資料庫 trait，且不是 in-memory 資料庫。（官方文件加[原始碼](https://github.com/laravel/framework/blob/13.x/src/Illuminate/Testing/Concerns/TestDatabases.php)，未實測。）這個編號只區分同一次執行內的進程；多個 git worktree 共用同一份 DB 設定時仍可能撞名（推論），做法見 [[平行-agent-同時跑測試的-CPU-超額分配]] 的「隔離共用資源」。
- **前後端分離是例外。** Vue 另跑 dev server、API 指向另一個 Laravel 進程時，交易一樣包不住；要讓前端的 API 位址指到測試進程內的那個 server，目前得自己接。（依架構推論；讓 plugin 代為啟動前端的 [PR](https://github.com/pestphp/pest-plugin-browser/pull/335) 在 2026-12-24 仍未合併。）

## 關聯

- [[專案測試流程]] — 總覽頁定義的第 3 層就是本頁的射程。原分層為四層、E2E 是第 4 層，2026-08-28 移除契約層後遞補為第 3 層。本頁補的是該層的**環境前提**：分層判準回答「哪些測試該進 E2E」，本頁回答「進去之後資料放哪」。
- [[專案測試流程-後端-Laravel]] — 對照組。該頁第 2 層用 `RefreshDatabase` 靠交易回滾隔離，正是請求跨進程的 E2E 工具用不了的那個機制（Pest 瀏覽器測試除外）；兩層的隔離策略不同，根因是進程邊界。該頁同時展開了整合測試該覆蓋到哪。
- [[測試手段的優先序與成本]] — 本頁講的資料狀態管理，正是該頁把 E2E 標為「維護成本高」的具體內容；該頁並說明 E2E 為何排在第 4 位、只該留關鍵路徑。
- [[用測試約束-AI-產碼]] — 本頁「斷言自己造的那筆」對應該頁的弱斷言問題。AI 產 E2E 時最容易寫出依賴全域狀態的斷言（「應該有幾筆」），在不重置的套件裡那是一定會爛的寫法。
