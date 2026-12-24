---
title: Nick Nisi 與 Zack Proser 讓 agent 交出完成證據
description: WorkOS 兩位講者以專案專用 CLI、綁定版本的驗證收據與語意 judge 示範驗證迴路，附工作坊 repo、現場翻車與工具回查
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/q4WC4TowkBo-teach-your-agent-prove-its-done
published: 2026-10-18
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
  - testing
  - evaluation
---

# Nick Nisi 與 Zack Proser 讓 agent 交出完成證據

來源：AI Engineer New York（2026-10-12 至 14）60 分鐘實作工作坊〈Teach Your Agent to Prove It's Done〉（工作坊原名〈Beyond "Done": Building Verification Loops for AI Agents〉）的官方閱讀頁與完整機器逐字稿，落地於 [[AI-Engineer-Nisi-Proser-Teach-Your-Agent-To-Prove-Its-Done]]。對應 YouTube 影片 ID `q4WC4TowkBo`，片長約 61 分鐘（61:04，2026-10-18 上傳）。另於 2026-12-17 一手回查工作坊 repo [workos/beyond-done](https://github.com/workos/beyond-done)（含 `README.md`、`docs/opening.md`、`lab/verify/SKILL.md`、`lab/verify/features/waitlist.md`、`lab/exercises/prove.ts`、`lab/solution/prove.ts`）、Railway 事故追蹤文、Amp〈Feedback Loopable〉、Lauren Tan `pstack` 驗證 skill、TypeSafe Jev 與 Cloudflare Clef 資訊，以及兩位講者公開文章。

**一句話**：agent 說「完成了」不構成完成——要替專案做一支走真實瀏覽器或執行環境的專用 CLI，讓 agent 自己重現、修補並產出**綁定當前程式碼 revision 的驗證收據（receipt）**，以三種 exit code 分清「通過／程式壞了／環境不能判」，語意灰區交給人類，並用 CI 兜住模型可能跳過 skill 的缺口。

## 講者與立場

- **Nick Nisi**：WorkOS 工程經理（DX／AI 團隊，駐 Omaha, Nebraska，任職約兩年）。長期參與 TypeScript／JS 生態與開源設定（`nicknisi/dotfiles`、`nicknisi/pi-extensions`），演講中自稱自 2025-07-30 從 Laracon 回來看到 PHP 後就不再手寫程式，並展示自建的 agent 管理／驗證工具 **Riker**。他同年 4 月在 AI Engineer Europe 的單人演講談狀態機關卡與測試輸出的 SHA-256，見 [[Nick-Nisi-刪掉九成五-skill-並用狀態機強制驗證]]。
- **Zack Proser**：WorkOS Applied AI 團隊工程師。展示自建的跨 agent 記憶與中央驗證服務 **Context（CTX）**。
- **立場與揭露**：WorkOS 是企業身分驗證與開發者平台公司（SSO、AuthKit 等），這場不是推銷 WorkOS 付費產品的簡報，而是分享兩人日常管理多條平行 agent 工作線（自述各 10–30 個 session）的內部方法與教學範本（結尾僅宣傳現場 6 號攤位）。工作坊範例與 `snack` CLI 是刻意簡化的瀏覽器本機教學原型，**整場沒有對照實驗、沒有外部量測**；兩人提及的「同組有人月合併 900 PR」、「10–15／18–30 個平行分頁」皆為個人自報軼聞。此外，repo 的 `docs/opening.md` 明確說明工作坊的架構（專案專用 CDP CLI、feature map、proof bar、先跑 `doctor`）直接脫胎自 Lauren Tan 的 [pstack `create-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md)，並非兩人獨創。

## 演講脈絡（依順序）

以下依逐字稿時間碼整理，並對照投影片章節、官方閱讀頁與 `workos/beyond-done` repo 原檔標出差異。

### 1. 開場事故與「表面完成」的候選名單（0:12–7:20）

- **誤刪正式庫的警鐘（0:12–1:12）**：開場投影片引用 PocketOS 創辦人 Jer Crane 2026 年 4 月的事件——agent 在 9 秒內清空正式環境資料。**落差注意**：投影片（1:06）與 `docs/opening.md` 皆註明資料事後已由 Railway 救回，且強調這需要強制權限隔離與還原機制、本工作坊的瀏覽器驗證無法防堵這類權限事故；但 Nisi 現場口述漏講「已救回」，且順口說「這就是今天想幫大家防的事」，容易誤導聽眾。官方頁的長文正文沒寫這段，但同一頁的投影片章節（Slide chapters）有，也註明資料已救回。
- **為什麼不能只靠人工看 diff（2:52–4:40）**：當工程師不再手寫程式、同時驅動多條 agent 工作線（Proser 在 6:27 舉例一天開到第 18 條線，注意力被切碎），逐行 review 的訊噪比崩潰。
- **淺層檢查（shallow check）的陷阱（4:40–6:27）**：現場啟動工作坊範例 App **Midnight Snack Lab**（Nisi 口誤講成 *Midnight Snack Club*，閱讀頁照錄為 Club）。表單送出 email 後，畫面立刻顯示已進候補名單與成功訊息；只驗「表單能送出、畫面出現 email 與成功字樣」的測試會全綠。但一按重新整理，狀態退回 `none`、email 消失——因為程式只改了記憶體中的 DOM，完全沒寫進 `localStorage`。

### 2. 驗證迴路四件事與兩套自建實驗：CTX 與 Riker（7:20–16:36）

- **核心論點（7:20–11:15）**：引用 Lauren Tan（X 代號 `poteto`）的話：「If an agent can't verify its own work, nothing else matters.」信任不是 0 或 1，而是靠可觀測目標累積出來的梯度；只講「不要犯錯」等於放模型自行猜測成功定義。Proser 主張把大任務切小、每個小任務附明確的完成判準，才能讓多條線各自跑完（他在此處口述團隊有人月做 900 PR，屬自報軼聞；緊接著談 KPI 的那句，機器逐字稿作「no instance in like, uh, improving KPIs」，語意不清，不能當成 KPI 有改善）。
- **四步迴路（投影片 7:29）**：建立檢查（Build a check）→ 讓 agent 透過 CLI 執行 → 保留證據 → 決定何時停下。Nisi 的口號是「**Status comes from records, not model prose**」（狀態來自紀錄，不是模型散文）：寫得再漂亮的 diff 若沒達成行為也沒用。
- **Zack 的 CTX（12:16–14:35）**：起初是跨 ChatGPT、Claude Code、pi 的共享記憶層與憑證代理（讓 agent 用得到密鑰但看不到明文），後來加上集中式驗證器（verifier）。agent 做完後透過 MCP 問 CTX「我完成了嗎」，由獨立 evaluator 呼叫 GitHub API 檢查 PR 是否存在、健康、merge check 通過，才關閉工作圖節點；失敗就退回附剩餘錯誤。投影片（14:35）以 `zackproser/portfolio` PR #1277 示範合併閘門。
- **Nick 的 Riker（14:35–16:36）**：定位為盯梢 PR 最後 10% 雜事的代理（接手 review 回覆、修測試、重跑檢查、保留證據、需要人時才通知）。**投影片補遺（16:08）**：逐字稿沒講到的關鍵細節出現在投影片——worker 聲稱 deploy 指令就緒但沒重跑全套檢查，Riker 自己跑完 19 步檢查記下 exit 0；後來 commit 簽章改了 commit SHA，但兩個 commit 指向同一個 **Git tree hash**，所以先前的證明仍有效。

### 3. 給 agent 開發者的眼睛與雙手：`pnpm snack` CLI（16:36–29:46）

- **把人眼除錯動作搬進確定性 CLI（16:36–20:21）**：人類除錯網頁會重整、看 API 回應碼與 network tab、查 `localStorage`、讀 console log、實際操作 UI；只給終端與程式碼的 agent 看不到這些。若只在 `AGENTS.md` 或 skill 裡寫一段「記得去瀏覽器測重整與資料持久」，30 個 agent 每次解讀都會飄；改收斂成一支專案專用 CLI，讓所有 agent 跑同一條確定性指令，輸出統一 JSON 並附下一步修復提示。
- **`snack` 的四類指令（20:21–25:24，對照 repo README）**：底層以 Playwright 啟動真實 Chromium（開遠端除錯埠），各子指令透過 Chrome DevTools Protocol（CDP）附著、做完即脫離，stdout 輸出純 JSON：
  - **Health**：`up`（支援 `--bug NAME|random`、`--solution`、`--headless`）、`doctor`（查 Node、Chromium、session、build 與最新收據是否過期）、`down`。
  - **Drive**：`join <email>`、`reload`、`reset`。
  - **Look**：`snapshot`（頁面狀態 JSON）、`storage`（查 `localStorage`）、`console`、`network`、`screenshot`、`eval`。
  - **Prove**：`prove`（確定性驗證）、`judge`（語意判斷）。
- **重寫與回饋迴圈（21:21–29:46）**：
  - Nisi 稱只要驗證器夠完整，原始碼甚至可以換語言重寫（口述舉例 Bun 團隊轉成 Rust、TypeScript 轉成 Go、Theo 上週再轉成 Rust，三例都屬實，見回查表）。Bun 的經驗同時標出這個論點的界限：它的測試套件用 TypeScript 寫、不綁實作語言，所以能拿同一套測試驗收從 Zig 改寫成的 Rust 版；作者等所有平台的 CI 全過、確認測試沒被略過才合併，改寫仍帶進 19 個已知回歸，官方稱都已修復（[Bun 官方部落格](https://bun.com/blog/bun-in-rust)，2026-07-08；作者自述、受雇於 Anthropic 並使用其預發布模型，單一案例）。測試全綠足以支撐大改，但合併後仍要留時間處理回歸。
  - 強調「**feedback loopable**」：引用 Amp 團隊文章（canvas 旋轉圓環彈跳球出現缺口物理 bug，讓模型能讀取座標／無頭重跑，而非靠人眼盯畫面），指出只要問題可回饋成迴圈，就能一次生出多個實作變體對齊 eval 再挑選。
  - **工具本身不通用**：兩位講者明說 `snack` 不是拿去直接裝在所有專案的通用工具，而是**範本**——每個產品在乎的觀測面不同（WorkOS 在乎登入 cookie、過期時間與 JWT claims——逐字稿 50:03 誤辨為 `job`；電商在乎目錄載入時間、購物車流程與錯誤）。

### 4. 寫驗證函式、三種 Exit Code 與「不要過度規定路徑」（29:47–37:46）

- **編寫 `prove.ts`（29:47–32:40，對照閱讀頁缺漏第 04 節）**：官方閱讀頁從第 `03` 節直接跳到 `05` 節，漏了這一整段。（**已被取代（2026-12-18）**：現行官方閱讀頁有第 04 節（28:04），是本 vault 的 raw 落地時漏抓，不是官方漏節；漏抓段落已補為 [[AI-Engineer-Nisi-Proser-Teach-Your-Agent-To-Prove-Its-Done-Supplement]]。官方第 04 節〈Turn behavior into repeatable feedback〉講的是把行為轉成可重跑的回饋與 Playwright 候補名單驗證，不是 `prove.ts`；本節內容仍依逐字稿與 repo）依逐字稿與 repo 的 `lab/exercises/prove.ts`、`lab/solution/prove.ts`，練習要求在乾淨瀏覽器 context 中走完整使用者路徑：檢查初始 `none` → 填表按按鈕 → 等候 `waitlisted` → 記下確認文案 → `page.reload()` → 用 `check(label, actual, expected, hint)` 檢查四件事（狀態、email、確認文案、`localStorage`）。關鍵設計原則：
  - **不要靠截圖當唯一證明**：截圖可能來自使用者走不到的捷徑或伴隨副作用；必須同一次執行從頭走到尾並驗副作用。
  - **缺少紀錄是發現，不是崩潰（check, don't throw）**：三種 exit code 分工明確——`0`＝通過、`1`＝待測程式失敗（JSON 附具體修復 hint 叫 agent 去修）、`2`＝環境或流程無法判定（沒開 session、腳本拋錯、或執行中途檔案變動；絕不把缺證據當成過關）。
  - **好的錯誤訊息是給 agent 看的**：詳述預期與實際狀態以及怎麼修，agent 才能自己閉環重試，不必等開發者回頭手動催促。
- **給地圖與終點，不綁死走法（32:40–35:47）**：Proser 與 Nisi 強調不是要把 LLM 塞進僵硬腳本，而是 **outcome-driven development**——給每個功能一份 Markdown feature map（`lab/verify/features/waitlist.md`：子功能、使用者路徑、CLI 驅動法、完成定義、已知地雷 gotchas）與驗證指令，讓新世代模型自行探索修法（Nisi 在此舉了幾個當時的 frontier 模型名）。
- **現場實作 `repro → fix → prove` 與翻車（35:47–37:46）**：現場跑 `doctor` → `join ada@example.test` → `storage`（回傳空物件 `{}`），成功示範 agent 在提交後立刻察覺資料沒寫入。但接著跑 `prove` 時失敗，Nisi 坦承現場還沒實際套用修補（投影片 37:46 改播預錄備案，顯示修改 `lab/app/index.html` 後 `snack prove --solution` 在 revision `4e8c43d6bc1e` 全過 5 項檢查）。

### 5. 收據累積、確定性斷言的盲點與 System One 語意 Judge（37:53–41:40）

- **收據（Receipts）的複利（37:53–39:02）**：每次驗證把 revision、時間戳、5 項檢查結果與截圖路徑寫入 `.lab-runs/snack/receipt.json` 並附加留存歷史。短期供 agent 除錯與人類查驗，長期可彙整成真實失敗資料集與 eval 基準，供團隊爬升品質（投影片 53:40 補上嚴格紀律：凍結評估集與評分器、一次只改一件事、在未碰過的案例上驗證、若微調則嚴格切分訓練與評估集）。
- **持久化過了，文案還在說謊（39:02–41:40）**：修完持久化後，`prove` 5 項全綠，但確認訊息寫著「You're in. Your seat is confirmed.」——對一個「只是候補、不保證有位」的系統而言屬於過度承諾。若把精確字串寫死進斷言會過度耦合，因此示範 `pnpm snack judge`：呼叫 TypeSafe AI 的 **Jev**（System One 決策模型，不生成文字、直接回傳機率與型別化決策；Proser 並提到 Cloudflare 的 **Clef**）。
- **現場狀況與門檻設計**：現場跑 `snack judge` 再度失敗；投影片（39:46）顯示的 `0.01 / 0.02` 分數是演練預錄值（對比 repo README 記載修正後文案實測 `0.98 / 0.98`）。依 repo 規格，`judge` 單次送出兩個 `noul()` 問題：**兩題機率皆 ≥ 0.9 才 PASS、任一 ≤ 0.2 為 FAIL、中間灰區一律輸出 `ASK A HUMAN`**；缺 API key 或 API 失敗回 exit 2，絕不折算成分數。
- **停止條件（投影片 40:18，對照 `lab/verify/SKILL.md`）**：
  1. 當前 revision 通過 `prove` 且已檢視截圖／文案誠實 → 完成並回報收據。
  2. 同一個檢查修了兩次仍失敗 → 停下，把收據與嘗試紀錄交給人。
  3. `doctor` 紅燈或 `prove` exit 2 → 先修環境或問人，缺證據不可當作沒事。
  4. `judge` 回 `ASK A HUMAN` → 把截圖與契約交給人裁決。

### 6. 測試你的測試器：Saboteur vs Detective 與過期收據（41:41–48:36）

- **隱藏 Bug 練習（41:41–46:53）**：`pnpm snack up --bug random` 會隨機注入五種已知 bug 之一（`memory-only`、`wrong-email`、`lost-confirmation`、`overpromise`、`console-error`）或 `none`（無 bug 對照組），參與者限時 2 分鐘只用 `snack` 找出根因並附輸出證據。
- **記分表設計（投影片 45:05）**：點出正確 bug 並附證據 +2、猜對沒證據 0、正確判無 bug +2、**假報平安（false all-clear）重罰 −3**、誣賴不存在的 bug −1。重罰假報平安是整套驗證觀的核心。
- **現場再度翻車（42:30–45:07）**：實跑時 `doctor` 報出舊程式碼的過期失敗收據，兩人一度懷疑跑錯 port，最後 Nisi 自嘲「需要幫驗證範例寫驗證測試」。
- **收據會過期（46:53–48:36）**：`prove` 會抓出前 3 種持久化與狀態 bug，但會放過 `overpromise`（需靠截圖或 `judge`）與 `console-error`（收據裡其實已有紀錄，看有沒有去查）。更重要的是 **stale receipt**：「昨天的綠燈只屬於昨天的程式碼」，`doctor` 會比對收據上的 revision hash 與磁碟現況，不符即標為 `STALE` 要求重驗。

### 7. 效能追蹤、長期演進與 Q&A：Skill、Hook 與 CI 怎麼分工（48:36–1:00:39）

- **不只驗功能，也能驗效能（50:26–53:25）**：投影片（50:26）示範錄製慢速篩選點擊的 call stack（找出 `renderRows()` 重複運算），修正後在相同資料、裝置與節流條件下重跑對照（投影片明確標註該火焰圖為示意、無實測加速比）。把單元測試、eval、smoke test 與操作錄影持續累積，本身就會長成系統的活規格（spec）。
- **Q&A 關鍵回答（53:25–1:00:39）**：
  - **Skill 會不會被模型跳過？** Proser 坦言對單靠 skill 持保留態度，因為模型可能決定不照做，**必須發生的檢查要靠 CI 強制執行**。Nisi 補充本機端可用 Claude Code hook、pi extension，或把指令放進 `AGENTS.md`（他現場特別說「put an `AGENTS.md`, not a `CLAUDE.md`」），Git hook 則是他最後才會選的手段。
  - **已有 Playwright E2E 在 CI 跑，為何還要本機專用 CLI？** Nisi 的答案是**縮短本機回饋迴圈、減少人工來回（fewer handoffs）**：同時開 10–15 個 agent 時，不希望幾小時後回來才發現每個都要手動重測重催，而是讓 agent 在開 PR 前自己修到過。
  - **搭配自動 Review 與正式環境監控**：Nisi 說他們在 CI 搭 Greptile（5/5 分數＋CI 全綠即具高度信心），但也承認「就算加了一萬行沒做事的程式碼，CI 與 Greptile 仍可能全綠」，因此仍需要針對**預期行為結果**的專用驗證。最後 Proser 提到新興模式：先在 preview 環境驗證，上正式後派專門 agent 盯 Datadog 指標與 feature flag，異常即自動回滾（他稱這是正在成形的做法，並承認大家對放手部署仍有不安）。

## 可以搬到個人 Claude Code／Codex 工作流程的做法

以下不需建 CTX 或 Riker，也不需買 Jev，單人單 repo 即可按依賴順序落地：

1. **替專案包一支薄的驗證 CLI（先做 `doctor`、`prove` 與三種 exit code）**：把你原本手測專案的動作（起服務、登入、走主要流程、重整、查 DB／storage／console）包成單一指令（例如 `pnpm verify doctor`、`pnpm verify prove`），底層直接包既有的 Playwright 或 API 測試。stdout 固定印 JSON；**嚴格區分 exit code**：`0` 過、`1` 程式沒過（附具體修復提示）、`2` 環境或設定出錯（禁止把測不到當通過）。
2. **收據一定要綁定版本雜湊，改碼即作廢**：驗證腳本寫出 `receipt.json` 時，把當前 `git rev-parse HEAD`（或 dirty tree 雜湊／受測檔案雜湊）一起寫進去，附截圖路徑與失敗明細。下一次跑 `doctor` 或提交前比對目前檔案雜湊——只要改過一行碼，舊收據直接標 `STALE`。不想自己寫，可以先試 Nisi 會後公開的 [karen](https://github.com/nicknisi/karen)：不用 LLM，在 agent 收尾時檢查驗證通過後程式碼是否又改過、沒跑驗證卻宣稱通過、測試被刪弱或略過等情況，有 Claude Code `Stop` hook、CLI 與 GitHub Action（Codex 只有 skill 規則，沒有 hook 強制）。它安裝後預設關閉，要設成 `full` 或 `hoa` 才會擋；在 Claude Code 上只退回一次就放行，所以仍需要第 5 點的 CI 關卡（依 README 與原始碼，未實測；2026-11-30 才建 repo，幾乎沒有外部採用紀錄）。
3. **每個核心流程寫一張短 Feature Map**：在專案內替重要功能維護一頁 Markdown（使用者怎麼到達、怎麼用 CLI 驅動、什麼算完成、**哪些「表面成功」會騙人**），放進驗證 skill 或從 `AGENTS.md` 指向它。每次漏抓到新 bug，就把該地雷補一行進 Gotchas 並補一條檢查。
4. **設死停止條件與防改題規則**：在指示檔與驗證 skill 明寫四條停止規則（比照 `lab/verify/SKILL.md`）：同檢查修兩次仍失敗就停下交收據給人；exit 2 先修環境不改業務碼；語意灰區交給人；**驗證腳本與 feature map 是判準，若覺得有誤應停下回報而非自行修改通過**。
5. **本機快回饋＋CI 硬執行分層**：本機用 `AGENTS.md` 或 Claude Code／Codex 的 `Stop` hook 提醒／強制 agent 跑完驗證再交卷（hook 失敗回 `exit 2` 退回修正）；同時在 CI 跑同一支驗證指令當硬閘門，防模型跳過 skill 或繞過本機設定。`Stop` hook 不能保證驗證通過才結束：Claude Code 連續退回 8 次就會放行，但中間只要呼叫過工具，計數就歸零，所以條件若永遠解不了，agent 也可能一直空轉（[官方文件](https://code.claude.com/docs/en/hooks.md)一手、未實測；上限可用 `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` 調整）。hook 應讀 `stop_hook_active` 避免卡死，也要放行第 4 點「修兩次仍失敗就停下」的情況，否則兩條規則會互相衝突（後半為推論）。
6. **把「語意檢查」先留給人看截圖／錄影，量大了才引入便宜分類器**：個人規模每天幾個 PR，讓驗證腳本產出最終截圖或流程錄影附在 PR，由人掃一眼文案與畫面即可；真有大量重複的固定語意判斷需求，再接 Jev、Clef 或小模型 judge，並保留「灰區交給人」的第三條路。

**不能直接搬的部分與原因**：

- **CTX 中央驗證服務與 Riker 盯梢系統**：兩者都是私人 repo、為同時管 10–30 個 agent 設計的基礎設施；單人維護 1–3 個 session 時，維護額外 MCP 服務的成本高於收益。想參考「證據怎麼判定通過、收據怎麼產生」，可以直接看 Zack 公開的元件 [ctx-verifier-core](https://github.com/zackproser/ctx-verifier-core)（MIT，2026-12-24 查閱、未實測），CTX 主 repo 仍不公開。
- **靠 Greptile 5/5 分數＋自動監控 agent 無人值守上正式環境**：前提是完整的 preview 環境、可觀測性指標（Datadog）、feature flag 與成熟回滾管線，個人專案缺乏這套防護網時不應照搬。
- **直接拿 `snack judge` 當通用語意驗證**：它只示範單一 2 題文案契約，需要外部付費 API key，且未經對照基準驗證準確率。

## 回查結果（2026-12-17）

> **2026-12-18 審核註記**：下列外部事實在 raw 與官方頁都查不到，頁面也沒附可回查的連結，判定方向可參考，具體數字與日期引用前須回查一手來源：Bun 本體語言（此列被用來否定講者口述，最需要補一手連結）、TSGO／`tsc-rs`、Greptile Confidence Score 級距、Cloudflare Clef 發布日期。 **已被取代（2026-12-24）**：四項都已找到一手來源，連結見下表；只有 Bun 那項原本判錯，其餘三項成立。

| 演講／投影片／閱讀頁說法 | 回查結果 | 依據 |
|---|---|---|
| 工作坊 repo 為 WorkOS 私有 repo（投影片 1:50、`README`） | **已轉公開**：`workos/beyond-done` 目前為公開 repo（2026-10-09 建、2026-11-02 更新、17 stars、無授權檔），只是 `README` 仍殘留活動前「private」字樣；官方網站 `talks.workos.cloud/beyonddone` 實測回 HTTP 403（無法直接存取） | [workos/beyond-done](https://github.com/workos/beyond-done)、GitHub API 與 HTTP 實查 |
| `snack` 運作方式：投影片寫 CDP、逐字稿舉 Playwright | **兩者皆對、實為並用**：`README` 與 `prove.ts` 顯示用 Playwright 啟動帶遠端除錯埠的 Chromium，其他子指令透過 CDP 附著操作並脫離 | [workos/beyond-done README](https://github.com/workos/beyond-done/blob/main/README.md)、`lab/exercises/prove.ts` |
| PocketOS 9 秒刪除正式庫事件（投影片 1:06 vs 逐字稿 0:12） | **事件屬實，但現場口述遺漏關鍵資訊**：2026-04-24/25 Jer Crane 發文指 Cursor（Claude Opus 4.6）誤用專案內過權的 Railway token 呼叫 `volumeDelete` 刪掉正式庫與同 volume 備份；Railway 於 04-29 證實已救回資料並補上 48 小時軟刪除視窗。repo 的 `docs/opening.md` 明言必須講「已救回」且此工作坊無法解決權限隔離，但現場漏講 | [Railway 官方追蹤文](https://blog.railway.com/p/your-ai-wants-to-nuke-your-database)、`workos/beyond-done` `docs/opening.md` |
| 工作坊架構來源（現場只引用 Lauren Tan 一句話） | **實為直接仿照 `pstack`**：`docs/opening.md` 明確寫出 `snack` CLI、feature map、proof bar 與 `doctor` 先行皆仿自 Lauren Tan 的 `pstack` 驗證指南與 `create-verification-skill` | `workos/beyond-done` `docs/opening.md`、[pstack create-verification-skill](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md) |
| Nick 的 Riker 與 Zack 的 CTX（12:16–16:36） | **確有其專案，皆為私有**：兩人在個人站寫過介紹（Nick〈Riker: An Agent in My Agent〉、Zack〈ctx: The Personal Context Engine...〉與〈The gate has to touch the real system〉）；`github.com/zackproser/ctx` 與投影片示例 `zackproser/portfolio/pull/1277` 實查皆為 HTTP 404（私有）。另外現場稱 CTX 跑在 Cloudflare，Zack 個人文章則寫核心是 Postgres 單表＋私有 MCP／REST 服務，因私有無法核對完整部署。**已被取代（2026-12-24）**：兩種說法不衝突，Zack 同一篇文章寫明 CTX 由 Cloudflare Worker 加 Neon Postgres 組成（作者自述）；主 repo 仍為 404，但 `ctx-verifier-core`、`ctx-graph-kernel`、`ctx-contracts` 三個元件現為公開的 MIT repo | [Zack 談 ctx](https://zackproser.com/blog/ctx-personal-context-engine)、[ctx-verifier-core](https://github.com/zackproser/ctx-verifier-core)、[Nick 談 Riker](https://nicknisi.com/posts/riker/)、`docs/opening.md`、HTTP 實查 |
| Amp 團隊〈Feedback Loopable〉旋轉圓環彈跳球文章（28:15） | **成立**：為 Amp Code（Lewis Metcalf，2026-02-05）文章，確實以旋轉圓環彈跳球物理模擬為例，透過無頭 CLI 與 URL 參數化把視覺 bug 變成 agent 可快速重跑的回饋迴圈 | [Amp Notes: Feedback Loopable](https://ampcode.com/notes/feedback-loopable) |
| 「Bun 團隊轉 Rust／Go、TypeScript 轉 Go、Theo 上週轉 Rust」（22:36） | **口述混雜**：Bun 本體以 Zig 撰寫（非轉成 Rust／Go）；TypeScript 轉 Go 是微軟的原生移植計畫（TSGO／TypeScript 7）；Theo Browne 確曾以 AI 實驗把 TypeScript 編譯器移植到 Rust（`tsc-rs`）。**已被取代（2026-12-24）**：講者說的三件事都成立。Bun 原以 Zig 撰寫，2026-05 改寫成 Rust 並合併，從 1.4 版起正式出貨；講者說轉成 Go 的是 TypeScript，不是 Bun，而 TypeScript 7 已於 2026-07-08 正式發布；Theo 的 `tsc-rs` 於 2026-10-07 建 repo，自稱實驗性的早期版本 | [Bun 官方部落格](https://bun.com/blog/bun-in-rust)、[Bun README](https://github.com/oven-sh/bun/blob/main/README.md)、[TypeScript 7 公告](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/)、[pingdotgg/ts-rust](https://github.com/pingdotgg/ts-rust) |
| 「先有 Jev，兩天後 Cloudflare 推出 Clef」（40:54） | **時間誇大**：TypeSafe AI 於 2026-09-15 發布 Jev，Cloudflare 於 2026-10-01 發布開源（Apache-2.0）、相容 Jev API 的決策模型 Clef／Clef-flash，相隔約 16 天，並非兩天 | [TypeSafe 發布文](https://typesafe.ai/blog/introducing-system-one-models-and-jev)、[Cloudflare changelog](https://developers.cloudflare.com/changelog/post/2026-10-01-clef-workers-ai/)；背景見 [[Jev-與-System-One-模型]] |
| `snack judge` 的 `0.01 / 0.02` 分數與「註冊送 $5 可用三年」（39:46、44:40） | **分數為預錄演練值，非基準測試**：repo `README` 載明以 `jev-1.13.0` 預演時 `--bug overpromise` 得 `0.01 / 0.02`、修正文案得 `0.98 / 0.98`，並明確聲明「These are examples, not a benchmark」；`README` 亦未保證免費額度（「event credits are not assumed」），「$5 用三年」純為口頭誇飾。**已被取代（2026-12-24）**：說它純屬誇飾並無依據。TypeSafe 的定價頁與模型文件都沒提到註冊贈額，額度本身未獲證實；但標準單價是每百萬輸入 token $0.042、輸出免費，$5 約合 1.19 億輸入 token（自行換算），用量小確實可能撐很久 | `workos/beyond-done` `README.md`、[TypeSafe 模型與定價](https://docs.typesafe.ai/models) |
| Greptile 給 0–5 信心分數，5/5 可自動核准（58:31） | **機制成立**：Greptile 官方確有 0–5 Confidence Score，5/5 代表 production ready，可搭路徑過濾設低風險自動核准；但「5/5＋CI 綠燈幾乎不會弄壞正式環境」屬講者個人信心，非實證。自動核准仍是 beta，而且預設不限低風險：啟用後若沒設風險上限，任何 5/5 的 PR 都可能被核准，包括驗證、密鑰、帳務與資料庫遷移。官方建議啟用後立刻設上限、從 Low 開始；風險等級看程式碼行為而非路徑，必須由人核准的路徑要另設 `excludePaths` | [分數級距](https://www.greptile.com/docs/code-review/first-pr-review.md)、[自動核准](https://www.greptile.com/docs/code-review/auto-approve-prs.md)（官方文件，未實測） |
| 團隊有人月合併 900 PR、平時開 10–30 個 agent 分頁（10:49、12:16、56:44） | **無法核對**：純講者口述自報，無公開資料、PR 粒度或缺陷率 | 逐字稿原文 |
| 閱讀頁 vs 逐字稿／投影片結構落差 | **閱讀頁多處精簡與遺漏**：閱讀頁漏編第 `04` 節（略過 `prove.ts` 編寫與 exit code 0/1/2）（**已被取代（2026-12-18）**：現行官方閱讀頁有第 04 節（28:04），是本 vault 的 raw 落地時漏抓，不是官方漏節）；長文正文沒寫 PocketOS 開場、Riker 的 Git tree hash 不變性與停止條件，但三者都收在同一頁的 Slide chapters；Amp 文章、Clef 與 Greptile 則兩處都沒提到。長文另將 App 名隨口誤寫作 Midnight Snack Club；但閱讀頁如實保留了三場現場 demo 失敗 | 比對 [[AI-Engineer-Nisi-Proser-Teach-Your-Agent-To-Prove-Its-Done]] 全文 |

## 證據強度與限制

- **全部為工程實踐示範與教學範本，無因果實證**：本場展示的是「怎麼設計驗證迴路」的具體介面契約（exit code 0/1/2、revision 綁定、feature map、停止規則、灰區交給人），這些設計可直接在 repo 查驗；但「導入後多快、缺陷率降多少、能安全合併多少 PR」全部沒有對照數據，僅有講者口述經驗。
- **現場示範三次受阻**：`repro → fix → prove`、`snack judge` 與 `Saboteur vs Detective` 三段 live demo 皆未在台上跑出乾淨成功結果（前兩段靠預錄與事前演練截圖補位，第三段因過期收據與輸出異常當場卡住）。這反而印證講者自己的提醒：驗證工具本身也會出錯、需要回歸測試（repo 裡為此配有 `pnpm lab:test`）。
- **範例極度簡化**：Midnight Snack Lab 是單一 HTML 檔加 `localStorage` 的本機靜態頁，沒有資料庫遷移、非同步佇列、外部 API 或權限邊界；把這套搬到真實全端服務時，環境重建與資料隔離才是真正成本所在。
- **語意 judge 層未經校準**：`snack judge` 的 `0.9 / 0.2` 門檻與 `0.01 / 0.02` 範例只跑在兩句對比極端明顯的假文案上，沒有真實分布的誤判率測試。

## 與既有頁的關係與張力

- **與 [[Lauren-Tan-把糾正寫進程式庫]] 是師承與落地關係**：repo 原檔確認本場工作坊直接取法 Tan 的 `pstack` 驗證設計（專案專用 CDP CLI、feature map、`doctor` 先行、review 縮成看證據）。差別在於 Tan 強調信任倒金字塔最底層是**程式庫架構與靜態分析**（先穩內圈再動外圈），本場則把焦點完全放在執行期驗證 CLI 與收據契約，幾乎不談架構約束。
- **與 [[Stephen-Chin-與-Cassandra-Chin-PR-描述要附證據包]] 高度互補且機制同構**：Chin 解決的是「PR 描述裡宣稱測試通過，其實沒在最終提交上跑過」，靠確定性工具生成驗證段並用 `stale` 查修改後未重驗的檔案；本場的「Status comes from records, not model prose」與 `doctor` 抓 `STALE` 收據（及 Riker 綁定 Git tree hash）是同一條原則從「PR 敘述層」往前推到「本機驗證迴路層」。
- **與 [[用測試約束-AI-產碼]] 互補，也暴露一個防繞過缺口**：本場把驗證標的（`prove.ts`＋feature map）先於修補固定下來，符合該頁「有效的是先固定驗證標的，不是在 prompt 喊 TDD」的結論。但 `lab/verify/SKILL.md` 防 agent 篡改測試只靠一句散文規則（「If one looks wrong, report it and stop」），而 [[用測試約束-AI-產碼]] 整理 ImpossibleBench 與 Cursor 稽核證實模型會改測試或繞過讓檢查綠燈——因此 Proser 在 Q&A 說「不可只靠 skill、必須在 CI 強制執行」至關重要，實務上還得把驗證檔本身納入 CODEOWNERS 或 deny 保護。
- **與 [[Claude-Code-放手運行的安全與驗證]] 的分工邊界**：兩場都走到「本機用 hook／CLI 給快速回饋、CI 當所有 session 共用的硬關卡」，且本場的 exit 2 語意與該頁記錄的 Claude Code／Codex hook exit 2 退回機制相通。但本場開場拿 PocketOS 誤刪正式庫當引子卻講的都是行為驗證——真正擋住高權限金鑰誤刪的不是驗證 CLI，而是 [[Claude-Code-放手運行的安全與驗證]] 講的最小權限、deny 規則、沙箱與環境隔離。
- **與 [[Walden-Yan-軟體工廠與給-agent-長期-job]] 同向但規模不同**：兩邊都主張「交付附證據、讓 agent 在迴圈裡自己驗證到過」，Yan 走的是全套雲端 VM 工廠與 24/7 常駐 job，本場示範的是個人與小團隊就能立刻複製的本機 CLI 契約。
- **與 [[Jev-與-System-One-模型]]、[[Saloni-Gandhi-與-Ziwei-Guo-先驗證-judge-再讓-agent-自改]] 的交會**：本場用 Jev 做語意 judge 並設「中間灰區交給人」是合理的防呆設計；但 [[Jev-與-System-One-模型]] 記錄 Jev 只保證輸出形狀合法、不保證語意判斷正確，且官方文件明載 prompt injection 可動搖判決；[[Saloni-Gandhi-與-Ziwei-Guo-先驗證-judge-再讓-agent-自改]] 更以 LinkedIn 實務證明未經人工校準的 judge 會把錯誤集中送進自動改進迴圈。因此若把本場「累積收據做 RSI 爬升」的構想接上語意 judge，judge 本身必須先對人校準。

## 勿引用

- **「建立驗證迴路可以防止 PocketOS 那種 9 秒刪正式庫事故」**：該事故根因是過權的正式環境 API token 暴露給 staging 任務，且資料已由 Railway 救回；repo 的 `docs/opening.md` 自己都明寫本工作坊的瀏覽器驗證無法解決權限隔離問題。
- **「Jev 推出兩天後 Cloudflare 就推出 Clef」**：Jev 於 2026-09-15 發布、Clef 於 2026-10-01 發布，相隔約 16 天，不是兩天。
- **「Bun 團隊把工具轉成 Rust／Go」**：Bun 本體是 Zig；TypeScript 轉 Go 是微軟的 TSGO，Theo 轉 Rust 是實驗性的 `tsc-rs`。 **已被取代（2026-12-24）**：Bun 已從 Zig 改寫成 Rust，這點可以引用（[Bun README](https://github.com/oven-sh/bun/blob/main/README.md)）；不能引用的只有「Bun 轉成 Go」，講者說轉成 Go 的是 TypeScript。
- **「WorkOS 團隊靠這套驗證迴路達到月合併 900 PR、品質提升」**：純講者口述單一軼聞，無 PR 粒度、無分母、無缺陷率或對照數據。
- **「`snack judge` 的 `0.01 / 0.02` 對 `0.98 / 0.98` 代表 System One judge 的實測準確度」**：repo `README` 明確標示這是兩句極端假文案的預演範例，不是 benchmark。
- **「TypeSafe 註冊送 $5 足夠跑三年驗證」**：註冊贈額找不到一手來源，工作坊 repo 也明寫不假設有活動額度、每次呼叫皆計費；能撐多久取決於用量，見回查表。
