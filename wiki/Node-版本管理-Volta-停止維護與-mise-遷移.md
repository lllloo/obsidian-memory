---
title: Node 版本管理：Volta 停止維護與 mise 遷移
description: Volta 停止維護後的替代方案盤點（mise、proto、fnm、nvm 等），以及從 Volta 遷到 mise 的機制差異、限制與隱藏依賴
created: 2026-09-24
updated: 2026-12-24
verified: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - nodejs
  - dev-environment
  - wsl
---

# Node 版本管理：Volta 停止維護與 mise 遷移

Volta 曾是 Node 工具鏈管理的代表作，但**已停止維護**。本頁整理三件事：Volta 現況與它的設計代價、替代方案怎麼選、實際從 Volta 遷到 mise 會碰到什麼。

證據強度逐條就地標：**一手**（官方文件、原始碼、維護者本人發言）、**本機實測**（2026-09-24 在 Ubuntu 24.04／WSL2 上完整遷移一次）、**單一作者意見**（部落格或留言，未經獨立確認）。

## 一、Volta 現況：停止維護（一手）

- 2025-11 維護者在 README 頂端加上 **"Volta is unmaintained"**，並置頂 [issue #2080](https://github.com/volta-cli/volta/issues/2080)，**建議改用 mise**——理由是多數維護者自己已改用它（見 [[Volta-Unmaintained-Issue-2080]]）。最後一個 release 停在 2024-12。
- 官方措辭是「現在能用的應會繼續能用，不必急著遷」，但新 OS 版本或生態變動造成的壞掉**不會再修**，建議排進維護計畫。
- 維護者 chriskrycho 在 issue 中說明為何不交棒：要讓專案恢復健康約需 2–3 個月工程投入、之後每年至少一個月，小額贊助撐不起；**歡迎 fork，但 fork 要自己建立信任**，不承接 Volta 的名聲。
- 已有社群 fork：chawyehsu 於 2026-06 在同一 issue 表示開始維護 [fork](https://github.com/chawyehsu/volta)，預計出 patch release，並打算補上 `devEngines` 支援。他自述沒有大計畫，定位是給偏好較不複雜工具的人的替代選項（依來源落地時的說法，未重測；fork 維護者自述）。
  - 到 2026-12-24 已有兩個正式版：[v2.0.3](https://github.com/chawyehsu/volta/releases/tag/v2.0.3)（2026-06）更新相依套件，並修掉 Windows 上 shim 遞迴造成的 [fork bomb](https://github.com/chawyehsu/volta/pull/41)，維護者強烈建議 Windows 使用者升級；[v2.1.0](https://github.com/chawyehsu/volta/releases/tag/v2.1.0)（2026-11）加入 `volta self-update`，`volta uninstall` 也能移除 Node 與套件管理器。`devEngines` 支援還沒做完（[issue #134](https://github.com/chawyehsu/volta/issues/134) 仍開著），專案約 13 顆星，採用前要自行評估（release note 一手，未實測）。

## 二、Volta 的設計代價：看不見的轉接層

Volta 好用的地方與它難除錯的地方是同一件事（一手＋本機實測）：

- **全部走 shim**：`~/.volta/bin` 下的 `node`、`npm` 乃至每個全域 CLI 都是指向 `volta-shim` 的 symlink，執行時才由 Volta 決定用哪個版本、哪份檔案。`which` 只會查到 shim，要用 `volta which <指令>` 才看得到真實路徑。
- **攔截 `npm i -g`**：全域安裝被導進 `~/.volta/tools/image/packages/`，不在 npm 平常的 global prefix。
- **好處是全域工具被釘在安裝時的 Node 版本**：換專案、升級預設 Node，全域 CLI 都不受影響——這正是遷走後最常被懷念的功能（mise 的對應做法見第四節第 2 點）。
- 代價是「查問題查到最後才發現是 Volta」。本機實測一例：Volta 沒裝 pnpm 時，shim 沿 PATH 往後找，在 WSL 裡落到 **Windows 端 Volta 的 pnpm 腳本**而報錯——兩層看不見的轉接疊在一起。

## 三、替代方案怎麼選

| 工具 | 管理範圍 | `which` 是否直接 | 讀 `package.json` 的 `volta` 欄位 | 備註 |
|---|---|---|---|---|
| **mise** | 多語言（Node、Python、Go…）＋環境變數＋task | ✅ activate 模式指真實路徑；shims 模式否 | ❌（一手：官方文件未支援；`devEngines` 需開 idiomatic 設定） | Volta 維護者推薦；功能多、設定概念多 |
| **proto**（moonrepo，公司已[改名 Titon](https://titon.dev/blog/titon)，工具名與指令不變） | 多語言 | ⚠️ shims 模式指向 `~/.proto/shims`；`proto activate` 模式會把 `.prototools` 所釘版本的實際目錄排到 shims 前面，指真實路徑（一手：[官方文件](https://moonrepo.dev/docs/proto/workflows)與[原始碼](https://github.com/moonrepo/proto/blob/master/crates/cli/src/commands/activate.rs)，未實測） | ✅（一手：node plugin 原始碼 `extract_volta_version`，另讀 `devEngines`、`engines`、`.nvmrc`、`.node-version`） | telemetry **預設開啟**，改 opt-in 的 issue 仍開著（一手） |
| **fnm** | 只管 Node | ⚠️ `fnm env` 替每個 shell 建一個指向所選版本的 symlink 並放進 PATH，所以看到的是 symlink 路徑，不含版本號（一手：[原始碼](https://github.com/Schniz/fnm/blob/master/src/commands/env.rs)，未實測） | ❌ | 讀 `.nvmrc`／`.node-version`，`--use-on-cd` 自動切換，支援 Windows（一手：README）；`--resolve-engines` 可改讀 `engines.node`，官方標為[實驗性](https://github.com/Schniz/fnm/blob/master/docs/configuration.md) |
| **nvm** | 只管 Node | ✅ 直接改 PATH | ❌ | 自動切換要自貼 shell hook；fish 官方不支援；Windows 只能靠 WSL／Git Bash（一手：README）；每個 Node 版本各一份全域套件 |
| **Corepack** | 只管 package manager | — | — | 不能釘 Node 版本，只能搭配其他工具 |
| **Vite+ `vp env`**（VoidZero） | Node 與 npm／pnpm／Yarn／Bun（alpha 時只管 Node，無法釘 npm 版本） | ❌ 走 shim，用 `vp env which` 查真實路徑（一手：[官方文件](https://viteplus.dev/guide/env)） | ❌ 不讀，但 `vp migrate` 會把 `volta.node` 轉成 `.node-version`（一手：[官方文件](https://viteplus.dev/guide/migrate-rules)） | 評測時為 alpha。作者試不出自動切換，進每個 repo 後都要手動 `vp env use <版本>`；`vp env pin latest` 給的是 LTS 版本而非真正的最新版。作者不視為 Volta 替代品（單一作者評測 [[Comparing-Node-Version-Management-Tools]]，依來源落地時的說法，未重測）。**已被取代（2026-12-24）**：[1.0 穩定版](https://github.com/voidzero-dev/vite-plus/releases/tag/v1.0.0)已於 2026-09 推出，shim 會依目前目錄自動切換版本、缺的版本自動安裝，`latest` 也是真正的最新穩定版（[官方文件](https://viteplus.dev/guide/env)一手，未實測） |

選型判準：

- **要「無痛延續 Volta」、不改各 repo**：proto 最接近——它讀既有 `volta` 欄位，也用 shim 模型、全域工具行為相近。單一作者 TheJaredWilcurt 的長篇評比（[[Comparing-Node-Version-Management-Tools]]）結論即「選 proto、但先關 telemetry」，並給了設定步驟（[[Proto-as-Volta-Replacement]]）。**此評比為單一作者主觀意見**，評分重心放在 npm 版本釘選與 `package.json` 標準，且對 mise 措辭強烈。
  - 為何把「釘選 npm 版本」列為不可妥協的條件（單一作者意見）：Node 版本不對只會在自己本機出 runtime 問題，npm 版本不對則會產生 `package-lock` 問題，影響專案裡的所有人；npm 還會提示使用者在本機全域升級，讓團隊成員版本不一致更常發生。
  - proto 設定步驟的要點（單一作者的步驟，依來源落地時的說法，未重測）：安裝**前**先建立 `~/.proto/.prototools`（Windows 為 `%USERPROFILE%\.proto\.prototools`），在 `[settings]` 寫入 `telemetry = false` 與 `auto-install = true`，後者讓 proto 進入 repo 時自動下載並切換到指定的 Node／npm 版本。裝好後必須先跑一次 `proto install node && proto install npm` 建立初始 shim，否則 auto-install 不會生效（作者引 moonrepo/proto issue #818）。
  - 全域安裝的差異（同上來源，未重測）：要用 `npm i -g`，得另外把 `$PROTO_HOME/tools/node/globals/bin`（即 `~/.proto/tools/node/globals/bin`）加進 PATH，預設的 shims 與 bin 兩個目錄不涵蓋全域套件。改用 `proto activate` 時不必手動加，它會把全域套件目錄一併放進 PATH（[官方文件](https://moonrepo.dev/docs/proto/workflows)一手，未實測）。
  - 釘版本（同上來源，未重測）：`proto pin node lts --resolve`（或 `latest`、`npm latest`）預設寫進 `package.json` 旁的 `.prototools`；加上 `--tool-native` 則改寫進 `package.json` 的官方 `devEngines` 欄位，可以不需要 `.prototools` 檔。**已被取代（2026-12-24）**：v0.63 起，不加 `--tool-native` 時預設改的是「最近的」`.prototools`，會一路往上層目錄找，都沒有才在目前目錄建立；專案還沒有這個檔時可能改到上層的共用設定，要寫在專案裡得加 `--to local`（[官方文件](https://moonrepo.dev/docs/proto/commands/pin)一手，未實測）。
- **也想要 shim 自動切換，但不需要沿用 `volta` 欄位**：Vite+ 1.0 之後也可列入。它能釘套件管理器版本；全域 CLI 用 `vp install -g` 安裝時不看專案宣告的 Node，可用 `--node 22` 指定，接近 Volta 的全域工具行為（[官方文件](https://viteplus.dev/guide/package-management/global-packages)一手，未實測）。
- **要「路徑看得見、裝了什麼一目了然」**：mise 的 activate 模式。這是本頁實際採用的路線，理由是 Volta 的痛點正是轉接層不透明。proto 也有 activate 模式，所以這一點不足以排除 proto；但它預設不啟用全域 `~/.proto/.prototools` 釘的版本（要加 `--config-mode all`，見[官方文件](https://moonrepo.dev/docs/proto/commands/activate)），而 `auto-install` 只在 shims 模式有效（見[設定文件](https://moonrepo.dev/docs/proto/config)）。
- **只碰 Node、想最少概念**：fnm 或 nvm。代價是全域 CLI 綁在各 Node 版本上、切版本就「消失」。

關於 mise 的社群爭議（**單一留言者意見，勿當事實引用**）：issue #2080 有留言批評 mise 開發大量依賴 LLM、PR 缺乏 review、採 CalVer 導致回歸多、GitHub Issues 被關閉。其中「Issues 被關閉」一點，2026-09-24 查 GitHub API 為 `has_issues: true`，**至少現況不成立**；其餘屬觀感，無從核實。Rico Sta. Cruz 2024 年的 [mise vs Volta 比較](https://ricostacruz.com/posts/mise-vs-volta)（[[Can-Mise-Replace-Volta]]）結論是「大致可以取代」，但文中「mise 不支援 Windows」**已過時**——#2080 有使用者回報現已在 Windows 上使用 mise。

Windows 支援的時間點（Volta fork 維護者 chawyehsu 在 [[Volta-Unmaintained-Issue-2080]] 的說法，依來源落地時的說法，未重測）：mise 在 Windows 上的原生 shim（類似 `volta-shim` 的機制）是 2026-02 才有良好支援（jdx/mise PR #8045），他認為在那之前很難說 mise 的 Windows 支援夠強。

mise 的 trust 機制也有爭議（同一 issue）：mise 要求對每個 repo 的設定明確給予 trust，有使用者視為遷移的 deal breaker。Volta 維護者 chriskrycho 的回應是這個安全姿態是好的——應明確而非隱含地信任環境設定，而且只有設定會做潛在危險的事時才需要付這個成本，除非自行開啟更嚴格的 paranoid 模式（**維護者個人意見**）。現在多數情況已不必手動 trust，現況與免除做法見第四節第 3 點。

proto 自 v0.63 起也有 trust 機制，所以 trust 不再是捨 mise 選 proto 的理由：專案的 `.prototools` 若含 `[env]`、`[shell]`、`[plugins]` 或多數 `[settings]`，要先 `proto trust` 才會套用，只釘 Node 這類內建工具的版本則不用。v0.65 起可在 `~/.proto/.prototools` 的 `[settings.trust]` 設 `paths = ["~/work"]` 一次信任整個目錄（[官方文件](https://moonrepo.dev/docs/proto/config)一手，未實測）。

## 四、遷到 mise：機制差異與限制

**1. activate 與 shims 要搭配用（一手：官方 shims 文件）**

- activate 模式把各工具的真實 `bin` 目錄直接放進 PATH，`which node` 會是 `~/.local/share/mise/installs/node/<版本>/bin/node`；官方原話是 shims 會 "break" `which`。
- 只用 shims（不 activate）的其他代價（[[mise-Docs-Shims]]，依來源落地時的說法，未重測）：`mise.toml` 定義的環境變數只在 shim 被呼叫時載入、只有 mise 管理的工具看得到，shell 本身（如 `echo $NODE_ENV`）拿不到；`cd`、`enter`、`leave` hooks 與 `watch_files` 也只在 `mise activate` 下觸發，`preinstall`／`postinstall` 則不受影響。
- 兩種模式的開銷（Rico Sta. Cruz 2024 年的量測 [[Can-Mise-Replace-Volta]]，**單一作者、單機**，依來源落地時的說法，未重測）：Volta 的 Rust shim 讓每次 `node` 呼叫多約 1ms，但不增加 shell 啟動時間（只設 `PATH`）；mise 的 `mise activate` 在 shell 啟動與每次切換目錄時各跑一次，約 4ms。
- activate 靠互動 shell 的 prompt hook 運作，**非互動 shell（腳本、SSH exec、IDE 背景程序）拿不到**。官方建議 profile 放 shims、互動 shell 再 activate，後者會把真實路徑排到 shims 前面。
- 腳本與 CI 另有第三條路：官方建議用 `mise exec -- <command>`（或 `mise run <task>`）明確載入工具與環境變數，只要 `mise` 在 PATH 上，不需要 shell activation，也不需要 shims 目錄（[[mise-Docs-Shims]]，依來源落地時的說法，未重測）。
- 官方建議把 shims 放 `.zprofile`，但那只有 login shell 讀。**若有工具走 non-login 的 SSH exec shell**（如某些 IDE 的遠端 relay），shims 要放 `~/.zshenv` 才涵蓋得到（本機實測）。zsh 讀檔範圍與 [[Yazi-設定與踩雷]] 第二節的 snap PATH 陷阱是同一套規則。

**2. 全域 CLI 預設不再釘 Node 版本（一手：官方 npm backend 文件）**

- 用 `"npm:<套件>"` 寫進 `~/.config/mise/config.toml` 可以把全域 CLI 集中宣告，一個檔案看得完。
- 安裝器（[[mise-Docs-npm-Backend]]，依來源落地時的說法，未重測）：npm 工具預設由 mise 內嵌的 aube 安裝，查版本與安裝都不需要另外的 Node.js 或套件管理器執行檔；但裝好的 CLI 執行時仍可能需要 Node，mise 不會自動把 `node` 加進專案，要自己在 `[tools]` 宣告。安裝器可用 `npm.package_manager` 改成 `aube_cli`、`pnpm`、`bun` 或 `npm`（預設 `auto`），明確指定的安裝器優先於 `npm.shell_out`。
- 舊的預設套件檔已被棄用（[[mise-Docs-Node]]，依來源落地時的說法，未重測）：`~/.default-npm-packages`（裝完 Node 後自動安裝其中列的 npm 套件）目前仍支援，官方文件寫明自 `2026.11.0` 起警告、`2027.11.0` 移除支援。官方替代做法是 npm CLI 改用 npm backend（`"npm:typescript" = "latest"`），確實要裝進每個 Node 版本的套件改用工具層級的 `postinstall` hook。
- shims 的重建（[[mise-Docs-Shims]]，依來源落地時的說法，未重測）：mise 在安裝、更新、移除工具時會自動重建 shims；只有別的套件管理器在既有安裝目錄裡新增執行檔時才需要手動 `mise reshim`。Node 核心 plugin 可透過 `node.npm_shim` wrapper 在 `npm install -g` 之後自動做這件事，但這不是所有套件管理器通用的 hook。`mise reshim` 只增刪 shims，不是萬用修復鈕。
- 但**執行時用的是當下目錄生效的 Node**，不是安裝時的版本。在釘了舊 Node 的專案裡跑這些全域 CLI，可能直接壞掉。這是與 Volta 最大的行為差異。
- 補法（優先）：2026-11 下旬起（v2026.11.15），npm 工具可加官方的 [`node` 選項](https://github.com/jdx/mise/blob/main/docs/dev-tools/backends/npm.md#node)，把執行用的 Node 與專案的 Node 分開釘，例如 `"npm:<套件>" = { version = "...", node = "26" }`（[PR #16149](https://github.com/jdx/mise/pull/16149)）。限制：只支援內嵌的 aube installer，改用其他 `npm.package_manager` 會報錯；locked 模式尚不支援。官方文件一手，**未在本機實測**；上一點描述的預設行為沒有變。
- 另一補法：社群工具 [miseo](https://github.com/chancancode/miseo)（[[miseo-README]]）把每個全域 CLI 做成獨立的 mini mise 專案、釘住 runtime，自稱 "Volta lite"。**個人小專案、星數極少，採用前自行評估**；它同樣靠 `~/.miseo/.bin` 的 symlink 轉接。以下四點皆為作者在 README 的說法，依來源落地時的說法，未重測：
  - 取捨：升級（含 runtime）變成明確動作，工具不會跟著預設 runtime 走，要用 `miseo upgrade <工具>`，可加 `--use node@22` 這類參數重新指定 runtime。代價是 shim 每次執行前要先建立該工具的 mise 環境，有少量額外開銷，作者稱多數情況感覺不到。
  - 限制：被包起來的 CLI 若自己去解析或 shell out 呼叫 runtime，拿到的是被釘住的版本。對 http-server、ripgrep 這類通用工具沒問題，但對 tsx 這類 devtool 可能不是想要的行為；作者建議這類工具改用 `mise use -g` 的浮動做法，或加進專案的 dev dependencies 讓專案內版本優先。
  - 沒有 Volta 那種會辨識專案的 shim：全域 shim 一律執行全域安裝的版本，不會自動切到專案內的版本。作者建議的跨生態做法是靠 PATH 順序，在專案的 mise 設定加 `[env] _.path = ["{{config_root}}/node_modules/.bin"]`，搭配 `mise activate` 讓專案內的 bin 排在 `~/.miseo/.bin` 前面。
  - 適用範圍：不綁特定生態、只是轉呼叫 mise 指令，但主要對 npm 這類 runtime 會「浮動」的 backend 有用；Cargo 這類安裝時就編譯成 binary 的 backend，相較 `mise use -g` 加值不大。它與 `mise use -g` 不衝突，可以混用。
- 私有 registry 與 `npm.shell_out`（[[mise-Docs-npm-Backend]]，依來源落地時的說法，未重測）：查版本的內建 HTTP client 與內嵌 aube 都會讀 `~/.npmrc`、`NPM_CONFIG_USERCONFIG`、`NPM_CONFIG_*` 的 registry、scoped registry 與 auth token。需要 `cafile`、client 憑證或 auth token helper 這類內建 client 不支援的 npm 專屬設定時，才設 `npm.shell_out = true` 改呼叫 npm CLI（需已安裝 npm）；在預設 `auto` 下這也會繞過 aube 的 trust policy 檢查，官方定位為最後手段。**已被取代（2026-12-24）**：內建 client 與內嵌 aube 現在都支援 `cafile`、各 registry 的 client 憑證與 `tokenHelper`，從使用者的 `~/.npmrc` 與 `NPM_CONFIG_*` 讀取，但不讀專案內的 `.npmrc`；公司內網 registry 通常不必再開 `npm.shell_out`（[官方文件](https://mise.jdx.dev/dev-tools/backends/npm.html)一手，未實測；從哪一版開始支援查不到，舊版 mise 可能仍不行）。

**3. 專案版本檔不相容（一手：官方 Node 文件）**

- mise **不讀** `package.json` 的 `volta` 欄位。
- 版本指定方式也不同（Rico Sta. Cruz 2024 年的比較 [[Can-Mise-Replace-Volta]]，依來源落地時的說法，未重測）：mise 可以用版本範圍（`mise use node@20` 會用任一 20.x），Volta 則一律把範圍解析成確切版本（`volta pin node@20` 會釘成具體的 patch 版號）。
- `.nvmrc`、`.node-version`、`devEngines` 這類「慣用版本檔」**預設停用**，要先 `mise settings add idiomatic_version_file_enable_tools node`。啟用後 mise 讀的是 `package.json` 的 `devEngines.runtime`（`name` 為 `node` 時），不讀 `engines.node`；官方文件的理由是 `engines.node` 描述相容的版本範圍，不是開發時要用的版本（依 2026-09-24 落地的 [[mise-Docs-Node]]）。
- 套件管理器版本也能從 `package.json` 讀（同一份官方文件，依來源落地時的說法，未重測）：對 `npm`、`pnpm`、`yarn`，mise 先讀名稱相符的 `devEngines.packageManager`，再退回頂層的 `packageManager` 欄位。每個套件管理器要各自啟用慣用版本檔，例如 `mise settings add idiomatic_version_file_enable_tools pnpm`。
- 套件管理器：Rico Sta. Cruz 2024 年的比較（[[Can-Mise-Replace-Volta]]）建議在 mise 上用 Node.js 內建的 Corepack 管 pnpm 與 Yarn，不用 asdf-yarn、asdf-pnpm 這類 plugin。他認為 mise 唯一的缺口是 npm：Corepack 在 mise 上管不了 npm，舊專案沒辦法釘選舊版 npm，只能用 `corepack npm` 或 `npx npm@<版本>` 繞過。所以他的結論「大致可以取代」附兩個不該換的條件：專案依賴舊版 npm，或需要 Windows 支援（後者本頁另有說明：該文的 Windows 說法已過時）。**強度**：單一作者 2024 年的經驗，未重測。**已被取代（2026-12-24）**：Node.js 25 起不再內建 Corepack（24 以前仍有），在 Node 26 上照做會找不到指令；mise 官方現在的做法是不用 Corepack，直接在 `[tools]` 宣告 npm、pnpm、Yarn，或從 `package.json` 讀版本（[mise 文件](https://mise.jdx.dev/mise-cookbook/nodejs.html)、[Node.js 文件](https://nodejs.org/docs/latest-v24.x/api/corepack.html)，皆一手）。npm 的缺口也已補上，見下方。
  - 同一位作者還認為 Corepack 削弱了 Volta 的吸引力：Volta 的賣點是管 npm 與 Yarn，而 Node.js 內建的 Corepack 已能管 pnpm 與 Yarn；Volta 本身與 Corepack 搭配有問題，pnpm 支援仍屬實驗性（單一作者 2024 年的觀察，依來源落地時的說法，未重測；「內建」只適用 Node.js 24 以前）。
  - **上述「mise 釘不了舊版 npm」已被取代（2026-12-24）**（一手：[官方文件](https://mise.jdx.dev/lang/node.html)與 [[mise-Docs-Node]]，未實測）：mise 可以在 `mise.toml` 的 `[tools]` 把 npm 與 Node 並列釘選（例如 `node = "26"`、`npm = "11"`）。在 mise 環境內，另外設定的 npm 優先於 Node 內建的 npm；它只決定用哪個 npm 執行檔，專案的相依套件仍由 lockfile 控制。`mise use --pin node@lts npm@latest` 會把兩者的確切版本一起寫進設定檔，再用 `mise exec -- npm --version` 確認。因此「專案依賴舊版 npm」不再是不該換 mise 的理由。
  - Corepack 相關設定（同一份官方文件，依來源落地時的說法，未重測）：`node.corepack` 預設為 `false`，開啟後才會在安裝任何 Node 版本後安裝預設的 corepack shims（只對仍內建 Corepack 的 Node 版本有作用）。`node.npm_shim` 預設為 `true`，會在 `bin/npm` 放一個 wrapper，於 `npm install -g` 後觸發 `mise reshim`；要讓 corepack 或全域 `npm install -g npm@...` 直接管理 `bin/npm` 時需關閉它。
- 不想動團隊共用的 repo 時，可放不進版控的 `mise.local.toml`。#2080 也有使用者用 `exec` 模板以 `jq` 讀 `volta` 欄位當過渡（單一使用者做法，未驗證）。2026-10 起（v2026.10.15）有官方寫法：在 `[tools]` 寫 `node = "{{ read_json(path='package.json')['volta']['node'] }}"`，就能沿用團隊既有的 `volta` 版本而不必改 repo；含模板的設定檔要先被 trust，欄位不存在會報錯，可加 `| default(value="...")`（[官方文件](https://mise.jdx.dev/templates.html)一手，未實測）。
- 版本放外部檔這件事，Volta 維護者 chriskrycho 自己事後認為才是對的取捨（[[Volta-Unmaintained-Issue-2080]]，**個人意見，不代表團隊**）：寫進 `package.json` 迫使使用者把設定加進幾乎一定進版控的檔案；mise、nvm 用外部檔，保留多數好處又能不 commit（例如用 `.git/info/exclude`）。他表示若能重來，Volta 也會預設用外部檔。
- 免除逐 repo 的 `mise trust`（單一作者做法 [[Comparing-Node-Version-Management-Tools]]，依來源落地時的說法，未重測）：mise 要求每位使用者在每個 repo 各跑一次 `mise trust`。作者的做法是在放 repo 的上層目錄（例如 `~/GitHub/mise.toml`）的 `[settings]` 設 `trusted_config_paths` 指向該目錄，之後新 clone 的 repo 就不必再跑。**已被取代（2026-12-24）**，以下依官方[安全文件](https://mise.jdx.dev/security.html)與[設定文件](https://mise.jdx.dev/configuration/settings.html)（一手，未實測）：
  - 不必每個 repo 手動跑：只釘工具版本、不含模板與工具選項的 `mise.toml` 不需 trust 就會載入；`mise install`、`mise run`、`mise exec` 會直接信任；v2026.11.15 起，在終端機親手輸入 mise 指令也會自動信任該專案並印出提示（[PR #16096](https://github.com/jdx/mise/pull/16096)）。設定含 `[env]`、`[hooks]`、`[settings]` 等內容、又還沒被信任時，activate 會略過該設定，shim 與沒有終端機的腳本、編輯器則會報錯。
  - 代價是在剛 clone 的陌生 repo 裡打一個 mise 指令就等於信任它。想恢復逐一確認，要在全域設定開 `paranoid = ["config"]`。
  - `trusted_config_paths` 仍可一次信任整個目錄，但只能寫在全域設定（`~/.config/mise/config.toml`）或環境變數 `MISE_TRUSTED_CONFIG_PATHS`，寫在 `~/GitHub/mise.toml` 這種專案層設定會被忽略並警告；路徑要用絕對路徑或 `~/` 開頭。

**4. pnpm 走內建 registry 較穩（本機實測）**

pnpm 新版改以原生 binary 發佈，安裝時靠 postinstall 換掉占位檔。用 `"npm:pnpm"` 安裝時這步沒有跑，執行即 `SyntaxError`。改用 mise 內建的 `pnpm`（aqua backend，直接下載獨立 binary）即正常，而且不依賴當下的 Node 版本。

上段現象的成因與 mise 維護者的說明相符：pnpm 12 的 npm 套件先放一個文字占位檔，要由套件自己的安裝腳本換成原生執行檔，而 mise 預設不跑這些腳本。堅持用 `npm:` 安裝時要寫 `"npm:pnpm" = { version = "latest", allow_builds = ["pnpm"] }`；2026-08 時即使放行仍會報同樣的錯，那是內嵌 aube 的 bug，已修正，舊版 mise 要先升級（[官方討論區採用答案](https://github.com/jdx/mise/discussions/12559)一手，放行後的結果未實測）。其他以原生執行檔發佈的 npm CLI 報同樣錯誤時，也可先試 `allow_builds`。

lifecycle scripts 的官方機制與放行選項（[[mise-Docs-npm-Backend]]，依來源落地時的說法，未重測）：npm backend 預設用內嵌的 aube 安裝，aube 預設拒絕相依套件的 lifecycle scripts（`preinstall`、`install`、`postinstall`、`prepare`），要在工具選項用 `allow_builds = ["<套件>"]` 逐一放行，`allow_builds = true` 則全部放行。改用 npm 安裝時 mise 預設帶 `--ignore-scripts=true`，此時 `allow_builds` 需 npm 11.16.0 以上；`allow_builds` 對 bun 無效。**已被取代（2026-12-24）**：v2026.12.11 起 `allow_builds` 對 bun 也有效；同時預設變嚴，沒設這個選項時，連 bun 內建信任清單上的套件（如 argon2、node-pty）也不再跑安裝腳本，升級後原生模組壞掉就用它放行（[PR #16958](https://github.com/jdx/mise/pull/16958) 一手，未實測）。

**5. 全域 CLI 的升級：`latest` 不會自己動，新版還有 24 小時延遲**

- **`"latest"` 只在第一次安裝時解析**（本機實測，2026-10-08）：`"npm:@earendil-works/pi-coding-agent" = "latest"` 裝下去後就停在當時版本，三週後上游已出到 1.x，本機仍是 0.87.1，`mise ls` 照樣顯示 `latest`。要靠 `mise outdated` 查落後的工具，`mise upgrade <工具>` 才會換版。這跟 Volta 的 `volta install` 一樣不會自動追新版，只是設定檔寫著 `latest` 容易讓人誤以為會。
- **`minimum_release_age` 預設 `24h`**（一手：[官方 settings 文件](https://mise.jdx.dev/configuration/settings.html)原文「Defaults to `24h`」）：解析 `latest`、`node@20` 這類模糊版本時，發佈未滿 24 小時的版本會被略過。`mise upgrade` 會印出 `ignored by minimum_release_age (24h)` 與何時可裝，並改裝前一個已滿 24 小時的版本（本機實測）。
  - 範圍：有發佈時間戳的 backend 都套用，含 `npm:`、`aqua:`、`github:` 等；`npm:`／`pypi:` 還會把截止時間傳給相依套件解析。明確寫死的版本（如 `node@22.5.0`）與 `mise.lock` 鎖定的版本不受影響。
  - 要立刻裝：單次加 `--minimum-release-age`，或對單一工具在設定裡覆寫 `minimum_release_age`；全域關閉是設成 `"0s"`，也可用 `minimum_release_age_excludes` 排除特定工具或 backend（環境變數 `MISE_MINIMUM_RELEASE_AGE`／`MISE_MINIMUM_RELEASE_AGE_EXCLUDES`）。這道延遲本身是防供應鏈攻擊的緩衝，沒有急需不必關。
- **內嵌 aube 另有三道供應鏈檢查會直接擋安裝**（一手：[[mise-Docs-npm-Backend]]，依來源落地時的說法，未重測）：信譽檢查（週下載數低於 `lowDownloadThreshold`，預設 1000；名稱近似熱門套件；新註冊的套件名）、`trustPolicy=no-downgrade`（所選版本的 provenance 證據比先前版本弱）、`blockExoticSubdeps`（相依來自 `git+`、`file:` 或 tarball URL）。對應的豁免選項是 `allow_low_downloads`、`trust_policy_excludes`、`allow_exotic_deps`，只對 `aube`／`aube_cli` 有效。
- **mise 自己還有第四道：npm provenance 驗證**，2026-11 起（v2026.11.1）預設開啟。工具本身的套件若附 Sigstore provenance 就必須驗證通過；有用 `mise.lock` 時還會記下建置來源 repo，之後改由別的 repo 發佈或不再附 provenance，安裝就會失敗。從未附 provenance 的套件照常安裝，相依套件不檢查，只對內嵌 aube 有效；上面三個豁免選項解不開它，要關閉得設 `npm.provenance = false`（[release note](https://github.com/jdx/mise/releases/tag/v2026.11.1) 與[官方文件](https://mise.jdx.dev/dev-tools/backends/npm.html)一手，未實測）。
- **`mise use node@lts` 寫進設定檔的是字面值**（單一作者實測 [[Comparing-Node-Version-Management-Tools]]，依來源落地時的說法，未重測）：`mise.toml` 被寫成 `node = "lts"` 而不是確切版本號；而且沒有取最新的 LTS，只沿用作者本機已裝的版本，所以團隊成員可能各自落在同一 major 的不同版本。要像 Volta 一樣寫入確切版本，加 `--pin`（例如 `mise use --pin node@lts`），或設 `MISE_PIN=1` 變成預設；不想改 `mise.toml` 的寫法，就用 `mise.lock` 記錄確切版本並納入版控（[官方文件](https://mise.jdx.dev/cli/use.html)一手，未實測）。

**6. 原生 Windows 的做法（本機實測，2026-09-24，Windows 10）**

- 安裝：`winget install jdx.mise`，執行檔落在 WinGet Links 目錄，不需另外設 PATH。
- 啟用只用 **shims**：把 `%LOCALAPPDATA%\mise\shims` 加到**使用者 PATH 最前面**。IDE、Claude Code 這類工具的 shell 都是非互動的，拿不到 activate（同第 1 點）。shims 目錄裡是 `.exe`，每個全域 CLI 各有一個。
- PATH 順序陷阱：Windows 組 PATH 時**系統層在使用者層前面**，Volta 的 MSI 把 `C:\Program Files\Volta\` 寫在系統層，所以 Volta 沒解除安裝前 `node` 還是會落到 Volta。另外有工具自帶 node 並寫進使用者 PATH 的，shims 要排在它前面。
- 移除 Volta：它是全機 MSI，`winget uninstall Volta.Volta` 在非管理員 shell 會以 1603 失敗，要改在系統管理員終端機跑。
- 驗證法：在當前 shell 把 PATH 組成「不含 Volta」的版本，再逐一跑 `Get-Command <指令>` 和 `--version`，確認都落在 shims，這樣不用先移除 Volta 就能驗證。

## 五、遷移清單：容易漏的隱藏依賴（本機實測）

shell 設定檔之外，還有地方會把 `~/.volta` 寫死，刪 Volta 前要先搜：

- **systemd user service** 的 `Environment="PATH=..."`：安裝時抓當下 PATH 寫死，不讀 shell 設定。
- **工具自動產生的 launcher 腳本**：例如 IDE 的遠端 relay 腳本把 node 路徑預設為 `~/.volta/bin/node`。這類腳本常以「依序找 Volta → asdf → fnm → mise」偵測 node，Volta 還在時會優先選它。
- 搜法：`grep -rIl "\.volta" ~/.config ~/.local/bin <其他工具目錄>`，並用 `ps` 確認沒有程序正跑在 Volta 的 node 上。

**WSL 特有：Windows PATH 會墊底接手。** WSL 預設把 Windows PATH 接在後面，Linux 端找不到的指令會悄悄執行 Windows 版。換掉 Volta 後，常用指令都由 Linux 端的 mise 提供，這個風險大減但沒消失。要徹底切斷可在 `/etc/wsl.conf` 設 `[interop] appendWindowsPath=false`，再手動加回真正需要的 Windows 目錄。要注意有些工具**靠 Windows 端的 `powershell.exe`、`curl.exe` 運作**，例如 [[WSL-剪貼簿貼圖到-Claude-Code]] 的貼圖橋接走 PowerShell，某些 IDE 的 agent hook 在 WSL 連不到 Windows localhost 時會退回用 `curl.exe`。這幾個目錄必須加回。遇到指令行為怪異，先 `which -a <指令>` 看是否落到 `/mnt/c`。

**mise 的 shim 也會悄悄退回別的執行檔**（一手：[[mise-Docs-Shims]]，依來源落地時的說法，未重測）：shim 解析不到 mise 管理的工具時（例如 `mise.toml` 釘的版本還沒安裝，且 `not_found_auto_install` 已關閉），不會報錯，而是退回 PATH 上第一個同名執行檔，可能無聲跑到 OS 自帶的另一個 binary（如 Debian/Ubuntu 的 `python3`）。要它直接失敗，需把 `not_found_system_fallback` 設為 `false`，並同時設 `not_found_auto_install = false`。

## 來源（raw）

- 停止維護公告與社群討論：[[Volta-Unmaintained-Issue-2080]]
- mise 官方文件：[[mise-Docs-Shims]]（activate／shims）、[[mise-Docs-npm-Backend]]（全域 CLI 的 runtime）、[[mise-Docs-Node]]（慣用版本檔預設停用）
- 替代方案評比：[[Comparing-Node-Version-Management-Tools]]、[[Proto-as-Volta-Replacement]]（單一作者）、[[Can-Mise-Replace-Volta]]（2024，部分過時）
- 全域工具釘版本：[[miseo-README]]

## 交叉引用

- zsh 讀檔範圍：[[Yazi-設定與踩雷]]——snap 的 `/snap/bin` 只寫在 bash login 讀的檔，與本頁「非互動 shell 要放 `.zshenv`」是同一套 zsh 啟動檔規則的兩個面。
- Windows 端依賴：[[WSL-剪貼簿貼圖到-Claude-Code]]——其 PowerShell 橋接是關閉 `appendWindowsPath` 時必須保留 Windows 路徑的實例。
