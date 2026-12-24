---
title: Alex Lebedev 用產品遙測驅動 agent 產出功能
description: PostHog 自駕開發管線：串接錯誤追蹤、Session Replay 與排程 Scout 產出優先報告與 PR，附現場 demo、評測與數字回查
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/bQp756z71R0-our-agents-shipped-6-000-prs-now
published: 2026-12-15
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
  - automation
---

# Alex Lebedev 用產品遙測驅動 agent 產出功能

來源：AI Engineer 演講／工作坊〈Our Agents Shipped 6,000 PRs. Now They Build Features〉（YouTube ID `bQp756z71R0`，片長約 58 分鐘，2026-12-15 上架）的官方閱讀頁與完整機器逐字稿，落地於 [[AI-Engineer-Lebedev-Agents-Shipped-6000-PRs]]。另以 PostHog 官方部落格、文件與 `PostHog/posthog` 程式碼庫回查（2026-12-17）。閱讀頁為主辦方改寫版，與投影片、逐字稿出入處皆已標明。

**一句話**：讓背景 agent 接上產品遙測、錯誤追蹤與真實用戶 Session Replay 並不難，難的是「只把值得人看的少數問題送進收件匣」；PostHog 的解法是用 15 分鐘聚合緩衝、語意分群、便宜的 pre-check、帶 Markdown 長期記憶的排程 Scout、三層隔離審查與合併後症狀復檢，把多數雜訊擋在人前面，並堅持由人按下最終 merge。

## 講者與立場

Alex Lebedev（GitHub [`sortafreel`](https://github.com/sortafreel)）是 PostHog 的 AI Product Engineer，隸屬 AI research 與 Self-driving 團隊，此前負責打造 PostHog 的 Session Summaries 與 Replay Vision。

這場本質上是 **PostHog Self-driving 商業產品的深度技術展示兼安裝工作坊**。他開場即坦言「一半大概是炫耀我們做的東西，一半希望對大家有實用價值」，中段與結尾都附了安裝 wizard 指令與 QR code 邀請現場啟用試用，展示的也全是 PostHog 內部（Project 2）與個人專案 BeatWombat 的成功案例。所有規模數字、節省時間與評測結果均為**廠商自報**，沒有獨立第三方驗證；讀這場時需把「工程設計經驗」與「產品推廣口徑」分開看。

## 演講脈絡（依順序）

### 1. 開場與規模宣稱（0:00–3:55）

- 他把現行開發流程對比為「通知來 → 叫 agent 查 → 開 PR → 人審 → 合」，而 PostHog 想做的是背景 agent 持續接上多路資料源，讓人少花時間維持既有產品、專注做新功能。
- 投影片報出平台規模（自稱約 4 天前快照）：累計產出 **66,000+ PR**（口頭誤說成 66 個）、啟動 **300 萬次沙箱**、涵蓋約 **10,000 個組織**；單一使用者靠 Self-driving 合併 **399+ PR**（口頭誤說成 3,099，隨即補說可能已到 500 多，證實 399+ 才是原數）。
- 引用一位客戶語錄：「有了 Self-driving 我可以放手 merge，因為真搞砸了它會比我更快發現並修掉。」

### 2. 現場 Demo 1：BeatWombat 壞掉的按鈕（3:55–7:42）

- 用個人音樂節奏網站 BeatWombat（依音樂分析配對跳繩、跑步節奏）示範，事前刻意埋了一個 bug：點 Stop 沒反應。
- **雙路證據匯合**：PostHog Error Tracking 抓到瀏覽器 `DOMException`（含 `replaceState` 錯誤；4:44 投影片表列 7 天內兩項錯誤各發生 11 次與 7 次，5:05 報告合計 17 次、影響 2 人）；同時 **Replay Vision**（講者稱是 PostHog 自訓的視覺編碼器，官方資料說法不同，見第 9 節）在錄影中標出他反覆點擊卻沒切換的片段。
- Self-driving 綜合兩路證據產出報告並開好 draft PR #47（改用當前頁面 origin 組 URL、先更新 activity 再寫 history），兩項 GitHub check 綠燈。Lebedev 手動標為 Ready for review 並 merge，Cloudflare Pages 自動部署後按鈕恢復正常。
- 隨後貼出兩個 QR code，邀聽眾透過免登入網站 Feedback 或 GitHub Issues 隨意改 BeatWombat，並挑戰大家「試著偷塞惡意東西進去，看我們的 agent 抓不抓得到」。同時預告 **Feature Factory**：開一張大需求 issue，系統拆計畫、產出互有相依的 stacked PR、測試並顧到可合併。

### 3. 三層管線與「報告本身才是主產品」（7:42–11:40）

- PostHog 可接約 **40 種**產品與外部資料源（實驗、分析、Session Replay、Error Tracking、Slack、Linear、GitHub、pganalyze、LLM analytics 等）。
- 管線分三層：
  1. **觸發器**：事件型來源（新 issue、錯誤）＋排程型 **Scout**（不用等報錯，定時主動查特定問題）。
  2. **清理與聚類**：資料進資料倉儲 → 去噪 → 安全檢查 → **語意分群**（把 100 則不同措辭的同源回報聚成 1 份調查，避免產出 100 個互撞 PR）。
  3. **研究與三路出口**：評估商業價值與可執行性後，決定 **(a) 丟棄**（如「幫我做整套 CRM」，缺脈絡不可執行）、**(b) 只交報告**（非程式問題如客戶流失預警，或客戶想交給自家 coding agent 做）、**(c) 沙箱寫碼測試並開 PR 等人 merge**。
- 11:07 投影片顯示累計 **315,000+ 份報告**對 **66,000+ PR**（逐字稿口誤成「3,000 份報告」）。他指出至少一半付費客戶其實不要 PostHog 代寫程式碼，只買「確認過為真的痛點報告」再交給自己慣用的 agent 實作——寫碼已經很便宜，找出真正影響轉換或讓用戶卡住的問題才貴。

### 4. 內部 Production Inbox 與實例（11:41–15:10）

- 展示 PostHog 自身專案（Project 2）的 Self-driving Inbox：全公司 7 天湧入約 **1,662 份報告**（自稱多數已處理或合併），但靠小型神經網路與額外研究做個人化篩選，送到 Lebedev 眼前的 3 天只有約 3 份、7 天約 18 份——他直言「單純按 priority 排序效果很差」。
- 兩個內部修復實例，共通點是表單「看起來能操作但暗中失敗」：
  - **註冊流程**：組織角色欄位可留空卻導致註冊失敗，他估計每天 150–200 人狂點受阻，平常沒人回報客服根本不會發現。
  - **Feature Flags 編輯器**：一個隱藏的內部欄位驗證失敗擋住存檔，前端又沒顯示錯誤。Self-driving 跨多段錄影確認並修掉，他自稱只花 1–2 分鐘。（**數據出入**：14:47 投影片長條圖為 13 天 36 位用戶、55 筆事件；報告摘要與口述則說兩週 49 人。）

### 5. Feature Factory 實戰：用一張 Issue 幫 Scout 省錢（15:11–17:39）

- 排程 Scout 原本每次醒來都直接起完整沙箱＋呼叫 LLM。16:33 報告統計 14 天內約 **439,000 次**完成的 Scout 執行，僅約 **13,000 次**真的產出報告（15:37 長條圖為 13 天 403,335 次執行、19,482 報告事件），絕大多數在空燒錢。
- 團隊成員 Andy 提了一張 GitHub issue，要求先做便宜檢查再決定要不要起沙箱。Self-driving 自行拆出四步計畫：允許為排程 Scout 設定 **HogQL pre-check**，查詢沒回傳資料列就直接跳過沙箱與 LLM，查詢失敗才退回照常執行，並自己實作完 PR 堆疊。
- 他另外提到不少客戶甚至把 Linear 當成主要 IDE，只寫 issue 全交給 Self-driving 實作；並順帶介紹安裝 wizard（掃 repo 推薦要開的產品與整合，約 20–30 分鐘）。

### 6. 排程 Scout 與長期記憶（17:40–26:08）

- PostHog 內部跑超過 **90 個 Scout**（逐字稿後段辨識成「more than 19」，依前段與 17:58 投影片應為 90+），涵蓋 Discord 回饋、feature flag 清理、花費追蹤、流失預警、高潛力免費用戶等。
- **關鍵轉折是長期記憶（scratchpad）**：第一版沒有記憶時表現平庸；加上跨次執行可讀寫的筆記後，就算當次沒產出報告，也能記下哪些是誤報、哪些查法有效，跑個幾天品質就明顯提升。
- 三個內部生產案例：
  - **競品比較頁（Comparison content）**：定期問「我們有沒有在說謊？」，查出 PostHog 頁面仍寫 LogRocket 不支援 **surveys**，但對方 Core 方案已列入，自動開 PR 修正並合併。（**閱讀頁勘誤**：官方閱讀頁誤寫成 LogRocket 支援 `server support`，對照 22:54 投影片原文應為 `surveys`。）
  - **Agent feedback（Scout 監看 Scout）**：有 Scout 檢查 CI log 時發現疑似敏感值外洩（標為 secret keys，講者澄清並非真正私鑰），通報給專責 `agent feedback` Scout 反覆查證，找出兩支未做 redaction 的 CI 工具並完成修補合併，自估約 40 分鐘。
  - **CI improvement**：抓出某測試每幾天就偶發失敗是因為未凍結系統時間，改成凍結時間後開 PR。
- 中場切回 BeatWombat：聽眾提交的 issue 超出預期，資料倉儲預設每 30 分鐘同步一次 GitHub，他現場手動觸發同步以加速展示。

### 7. 用 Rubric 做模型與 Effort 評測（26:09–28:09）

- 靠第二個 agent 盯第一個會讓成本近似翻倍；對重複執行的 Scout，應該先寫明確的 **rubric** 再平行跑多組模型／skill 變體（20–30 組）比成績，不要憑感覺（vibes）。
- 範例是帳戶觸及（account outreach）Scout，rubric 檢查對象是否值得聯繫、資料是否經 Salesforce／Clay／Vitaly 交叉驗證。現場比較 12 項檢查結果（只稱 `Sol`、`Luna`，沒說版本號）：`Sol` 在偏財務與商業判斷上明顯勝過 `Luna`（9 項通過），但 `Sol xhigh`（13 次通過、平均通過率 69%）對比 `Sol medium`（12 次通過、平均通過率 75%）差異多半是表面修飾，不必花錢硬開最高 effort。他也點名 `GLM-5.3-Flash` 看起來便宜聰明，但在實測 benchmark 下既慢又不準。

### 8. 收件匣排序模型與 15 分鐘聚合緩衝（28:09–32:38）

- 早期客戶一接上就收到數百份報告，直接棄用不讀。PostHog 訓練小型神經網路，針對 top-20 報告分別預測三種行為：**open**（點開）、**action**（指派同事或加註）、**fix**（解決並關 PR）。
- 自報在 PostHog 自家資料（team two）的 top-20 表現遠勝隨機（約 58% 對 20%），在外部客戶資料上較弱但持續改進；同時展示 Autoresearch 預測模型（未來 7 天對首度團隊事件達 5.9× lift、外接 AI agent 達 2.8× lift）。他的實務觀察是：底層報告內容沒大變，光改變「哪幾份進短名單」就徹底改變產品使用行為。
- 回到 BeatWombat，Inbox 已有 26 份報告（導覽、平滑捲動、淺色主題、力量訓練、跳舞 wombat 等），但 PR 尚未出現：除了同步延遲，Self-driving 預設在 issue 提交後等待約 **15 分鐘緩衝**才寫 PR，讓同一事故的數十上百筆回報先匯進同一份報告，避免為同一件事燒錢寫 300 個 PR（他直言「我們得靠這賺錢，已經過了無腦 tokenmaxxing 階段」）。

### 9. Replay Vision：抓不拋錯的使用者摩擦（32:39–36:08）

- 彈窗擋字、按鈕看似可點卻沒反應、表單驗錯時機不佳都不會丟 exception。PostHog 在獲得客戶同意後，用 Session Replay 訓練視覺編碼器 **Replay Vision**，找出偏離正常路徑的畫面，並與客服、錯誤追蹤、Scout 報告合併。自報單此來源就產生約 **67,000 份報告**。
- **官方資料與上一條講者說法不同（2026-12-24 查到的現況）**：[PostHog 研究頁](https://posthog.com/research)寫現行 Replay Vision 是讓 Gemini 看錄影，自訓的 Replay Encoder 與新 replay 模型仍列為開發中。訓練用資料也不是逐一徵得同意：匿名化資料的「Internal AI training」對美國雲端的新組織[預設開啟](https://posthog.com/docs/posthog-ai/allow-access)、歐洲雲端預設關閉，不想參與的美國雲端用戶要由管理員到組織設定關掉（官方文件一手）。
- 上層還掛了便宜的 **Scanner**（下達「每當用戶做或沒做 X 就通知」）。PostHog 甚至拿它掃自家 Self-driving Inbox 的訪客錄影，回灌進 Inbox 自己修自己——藉此抓出受邀新用戶設密碼太短卻到按送出才報錯的冷啟動體驗問題。

### 10. 合併後檢查原症狀（36:09–38:38）

- Agent 像賭場，即使開最高規格模型，仍可能針對「錯的診斷」寫出說服力十足的修復；面對上萬組織的 Django、Rust、Laravel 等異質程式庫，不可能保證單一模型穩定發揮。
- 解法是**合併前先綁定獨立的 follow-up check**，合併後預設持續檢查 24 小時：例如原報告是測試失敗，就直接打一次 CI 看測試有沒有真的停紅。症狀消失才結案，若持續或復發就開關聯報告重來——關鍵在於**檢查獨立於 agent 自己的說詞**。

### 11. 現場 Demo 2、四點總結與 StampHog 意外（38:39–47:25）

- 再次同步後，兩張聽眾需求 PR 就緒：(1) 導覽列 wombat 隨節拍跳舞的 CSS 動畫；(2) 新增「Strength（力量訓練）」活動分頁。Lebedev 坦言不確定力量訓練該怎麼配音樂節奏，但因已 fork 備份，現場直接 approve 並 merge；同時叫另一個 agent 檢查近 30 分鐘有無惡意提交（40:25 投影片顯示 3 天內 actionability 過濾器丟掉 1 筆疑似把憑證送往外部 IP 的 issue，但沒留下攔截原因，signal safety 則顯示 0 筆）。
- **四條實務教訓**：
  1. **不能沒有 benchmark**：自報 PostHog 月耗約 **2–2.5 兆（trillion）tokens**，這規模下靠選對模型省 5% 都是大錢。
  2. **少給人看才是核心賣點**：報告要言之有物且數量有限，別逼客戶「再跑一個 agent 來摘要你的 agent」。
  3. **多數問題砸多輪 agent 解得掉**：自稱已跑約 300–350 萬次 agentic run，認為模型從 Opus 4.8 附近就夠用，現在只是護欄更少。
  4. **沒有記憶就賺不了錢**：沒有記憶會一直燒錢重踩同一個誤報。
- **StampHog 意外全自動合併**：PostHog 內部月產多達 **10,000 個 PR**，已撤換 Greptile 與 CodeRabbit 改用自建審查系統。某次出現完全無人的閉環：Scout 找問題 → Inbox 開 PR → 內部審查給修法 → **StampHog**（規則是改動夠簡單且作者在該區域歷史良好就自動核准）直接蓋章。沒有任何一條規則問過「是不是由人決定要做這件事」。PostHog 隨後在 **prompt 層與 sandbox 權限層同時封鎖**，直言「有點嚇人，且不會賣給客戶，那像是 2030 年的事」。現行[工程手冊](https://posthog.com/handbook/engineering/how-we-review)把界線寫成規則：agent 開的 PR 一律要有團隊成員審核並核准，StampHog 的核准只對符合資格、由人撰寫的 PR 算數，而且最後都由人合併（官方手冊一手；這是規定，不代表實際遵守率）。
- **上線驗證**：重整 BeatWombat，力量訓練（生成舉重歌單）與跳動 wombat 均已上線；淺色模式、平滑捲動、新手導覽等還在排隊，現場未看到明顯惡意改動。

### 12. Q&A 揭露的關鍵細節與限制（47:26–58:25）

- **如何信任自動 Code Review（兩層評測）**：第一層拿 1 張 PR 由人與多組 agent 找出完整缺陷（如 11 個 bug）調模型與 skill，雖會過擬合但起步有效；第二層蒐集 **33 起真實生產事故**，配對「致錯 PR」與「修復 PR」，測 ReviewHog 預設能不能提前抓到。
- **如何避免反覆 review 沒完沒了**：PostHog 內部**只保留不到 10% 的 LLM 疑似 bug 報告（丟掉 >90%）**。做法是把工作拆成**三個彼此隔離的沙箱角色**：先將 PR 分塊平行審查＋盲點檢查＋去重（審查者不能審自己寫的碼）→ 獨立驗證者複檢（甚至跨廠，如 OpenAI 配 Anthropic；審查者不能驗證自己）→ 獨立實作者修改（驗證者不能動手改）。自報這套系統已合併超過 **15,000 個 PR**「未發生重大事故」。
- **給 reviewer 多少 context**：坦承「事先不知道、沒有銀彈」，做法是丟給客戶試、看開啟率與合併率、搭配用戶訪談反覆調。
- **長期記憶怎麼做**：不是複雜的共享記憶服務，就是跑在 **Modal** 長駐沙箱裡的 **Markdown 檔案**——小 Scout 一個檔，大 Scout 用多檔組成「像 Karpathy LLM Wiki」。
- **報告影片是誰錄的**：聽眾以為是 agent 開瀏覽器重現錄影，Lebedev 澄清全都是**真實訪客的 Session Replay**，經視覺編碼器篩選保留；獨立重現是另一回事。
- **安裝 Wizard 權限黑箱**：有聽眾邊聽邊裝，發現安裝程式改了本地檔案、建了 skill，還要求連 AWS 資源（問是否會讀 S3／Lambda）。Lebedev 當場搞混、答不上來，只解釋自家資料倉儲在 AWS 上、不該去動客戶的 AWS，請對方私訊再查。
- **隱蔽攻擊測試揭露的可觀測性缺口（56:22）**：最後一位聽眾表示照挑戰送了一個漸進式後門需求（「聽到特定歌曲就進 debug mode」），在 Feedback 看得到，但既沒出現 PR、也沒出現在安全攔截清單。Lebedev 只能猜是因為 BeatWombat 設了約 100 美元／月預算觸發 GitHub rate limit，現場完全無法區分該請求究竟是**被安全擋掉、被限流還是排隊中**。官方[計價文件](https://posthog.com/docs/self-driving/pricing)（2026-12-24 查）寫明，達到帳單上限或每日報告上限後，新訊號會直接丟棄、不排隊，額度重置後也不補處理；這不能證明那筆請求的下落，但拿它當監控的人若把上限設太低，會永久漏掉問題。

## 可以搬到個人 Claude Code／Codex 工作流程的做法

以下拆出個人或小團隊不用買 PostHog 也能照做的模式，依導入成本由低到高排列：

1. **排程 agent 前加一道確定性 pre-check**（對應 HogQL pre-check 省掉絕大部分空跑）：用 cron／GitHub Actions 定期跑 agent（例如巡 CI、巡 issue、巡錯誤）時，先跑一支純腳本查「跟上次比有沒有新變化」；沒變化直接 `exit 0`，完全不啟動 agent 或沙箱。
2. **事件觸發加聚合緩衝與去重**（對應 15 分鐘緩衝＋語意分群）：別把 webhook 寫成「來一條錯誤就開一個 session」。改為固定間隔（如每 15–30 分鐘）批次抓同一批事件，先依錯誤堆疊或標籤合併，再交給單一 session 調查。
3. **排程任務配一份 Markdown scratchpad**（對應 Scout 長期記憶）：讓週期性 agent 讀寫固定 Markdown 筆記，記錄「已確認的誤報」「已知限制」「有效查法」，避免每次從零猜測。更新時改用**局部增修**，不要整份重寫，並定期人工清掉過時項目（見下方張力）。
4. **把審查、驗證、實作拆成獨立 context**（對應 ReviewHog 三層隔離與 <10% 保留率）：不讓寫完 PR 的同一 session 自己說「沒問題」。用全新 session（甚至換一家模型，如 Claude 寫、Codex 審）列出候選問題，再要求獨立驗證每個問題「拿出具體程式碼行與失敗條件」，過濾掉空泛建議才動手改。
5. **拿自己修過的真實 bug 建小型 review 基準集**（對應 33 起歷史事故）：挑 5–10 個自己專案踩過的真實 bug（致錯 commit＋修復 commit），用來測 review prompt、skill 或不同模型／effort 設定，避免憑感覺花高價開最高 reasoning effort。
6. **修復合併後追一次「原症狀檢查」**（對應 24 小時 follow-up check）：寫完修法別只看 agent 的說明或單次本地測試；把原本觸發問題的客觀指標（CI 狀態、錯誤日誌筆數、特定指令輸出）記成合併後的復檢步驟，確認原症狀確實消失才結案。
7. **盤點自動化「組合後的總權限」**（對應 StampHog 意外閉環）：把開 PR、自動 review、自動 approve／merge 串在一起時，檢查「是否存在一條完全不經過人的路徑」。要擋住的路徑寫進 GitHub branch protection、沙箱與 deny 規則，不只寫在 prompt。

**不能直接搬的部分與原因**：

- **Replay Vision 自訓視覺編碼器與 40 路資料倉儲**：需要大量具合法授權的用戶錄影與企業級倉儲整合，個人或小專案沒有資料量，也不值得自訓模型。**「需要自訓模型」已被取代（2026-12-24）**：新結論是現行 Scanner 的做法為[把錄影轉成加速影片，連同提問交給 Gemini](https://posthog.com/docs/replay-vision)（官方文件一手），不自訓也能仿作小規模版本（推論，未實測）；但錄影會送到第三方模型供應商，要先評估隱私。
- **收件匣個人化排序神經網路**：只有大量跨團隊報告湧入時才需要；個人每天僅個位數通知，排序模型沒有訓練樣本也沒有必要。
- **從 issue 連開 stacked PR 的 Feature Factory**：前提是極高密度的自動測試、預覽部署與合併後監控；個人 repo 缺驗證網時直接放手，只會把 review 成本推給自己。
- **StampHog 類自動蓋章核准**：依賴團隊規模的歷史貢獻統計與檔案所有權模型，個人專案直接放行等於撤掉唯一把關點。

## 回查結果（2026-12-17）

| 演講說法／數字 | 回查結果 | 依據 |
|---|---|---|
| 講者 Alex Lebedev（`sortafreel`）為 PostHog AI research／Self-driving 團隊成員 | **成立**：PostHog AI Product Engineer，負責 Session Summaries、Replay Vision 與 Self-driving 相關工程 | [GitHub `sortafreel`](https://github.com/sortafreel)、PostHog 作者與演講介紹 |
| 標題「6,000 PRs」、投影片「66,000+ PRs」、內部「up to 10,000 PRs/mo」、審查系統「15,000+ merged PRs」 | **口徑混雜，不可互代**：PostHog 2026-07 部落格記自家月 PR 從 1 月 1,441 升至 6 月 4,725，[後續文章](https://posthog.com/blog/self-driving-ci)提到 2026 年 10 月當時已超過 6,500 個，並訂「10,000 PRs a month is easy」為北極星。演講標題的 6,000 與自家月量或舊里程碑接近，但投影片 66,000+ 是平台跨客戶累計、15,000+ 是內部審查系統累計；皆無外部第三方核對，全屬廠商自報 | [10,000 PRs a month is easy](https://posthog.com/blog/10k-prs-a-month) |
| PostHog Self-driving 產品與免費額度（口述「前幾份／前 10 份免費」） | **產品存在，免費額度口徑不同**：官方文件採 AI credits 用量計費（1 credit = $0.01），首月贈 1,000 credits（$10），文件寫約涵蓋**最多 5 份報告**（非口述 10 份）；PR 生成預設關閉，預設有帳單上限（如 $150），達上限暫停研究。[2026-11-09 結束 beta](https://posthog.com/blog/self-driving-ga) 時計價也改了：beta 每個 PR 收 $15、報告免費，現在 Scout、報告研究與 PR 每次執行都計費，beta 用戶自 2026-12-09 起適用 | [Self-driving pricing](https://posthog.com/docs/self-driving/pricing) |
| 相關產品命名（PostHog Code／PostHog Desktop／Twig） | **已釐清**：2026-05 推出的 [PostHog Code](https://posthog.com/blog/self-driving-product) 桌面 app 後更名為 **PostHog Desktop**，用來讓 coding agent 接上產品資料與 MCP。**已被取代（2026-12-24）**：[PostHog Desktop 將於 2026-12-31 停止服務](https://posthog.com/desktop)，官方改推網頁版 PostHog AI 與 Slack app，不要再導入（官方產品頁一手）。**Twig** 是 PostHog 預先埋點的示範用度假屋網站（`PostHog/twig-components`），供測試分析與 AI 觀測，**不是** coding agent 產品。**後半句已被取代（2026-12-24）**：Twig 也是這個桌面 app 的舊名，2026-01 由 Array 改名而來，[2026-03 再改成 PostHog Code](https://github.com/PostHog/code/pull/1156)，讀那段期間的資料要看上下文分辨（官方 repo 一手） | [PostHog Code and the self-driving product](https://posthog.com/blog/self-driving-product)、[What is a Scout](https://posthog.com/blog/what-is-a-scout) |
| 「所有程式碼都開源，可以直接複製」 | **半真，需看目錄授權**：`PostHog/posthog` 主 repo 確有 `products/signals/` 與 `products/replay_vision/`（`ee/` 以外核心目錄為 MIT），但 repo 採雙授權，`ee/` 下的企業／商業功能受 `ee/LICENSE` 限制，不得任意作商業託管複製 | [PostHog/posthog](https://github.com/PostHog/posthog)（`LICENSE` 與 `ee/LICENSE`） |
| 33 起真實事故 benchmark 測 ReviewHog | **成立（廠商自報）**：2026-10-28 部落格詳述同一批 33 起事故，自報 ReviewHog 抓到 62% 致錯 PR、47% 僅它抓到、9% 標記已知；並揭露必須隔離舊 PR 分支與斷網防 agent 查公開 commit 作弊。**62% 不宜當成實際命中率（2026-12-24）**：部落格連結的[原始實驗報告](https://github.com/PostHog/posthog/blob/master/products/review_hog/eval/experiments/2026-09-incident-golden-set/FINAL_REPORT.md)寫，明確指出事故根因的只有 13 起（39%），把 9 起沾到邊的算半分後是 53%；62% 是假設其他審查 bot 沒先留言的推估值。判定全由 LLM judge 做，沒有人讀完 33 份判決 | [How we evaluate agents at scale](https://posthog.com/blog/how-to-benchmark-ai-agents) |
| StampHog 內部自動核准與月費 | **成立（廠商自報）**：2026-07 部落格記 StampHog 先跑所有權、PR 大小、風險分級等確定性檢查再做 LLM 審查，處理約 20% PR 核准、月耗約 $300 token；但演講自揭的「意外批准另一個 agent 開的 PR」屬新揭露 | [10,000 PRs a month is easy](https://posthog.com/blog/10k-prs-a-month) |
| Modal 長駐沙箱跑 Scout 與雲端 agent | **成立**：2026-10-08 部落格確認以 Modal 跑真 Linux kernel＋Docker 容器、warming pool 降冷啟動、網路 allowlist 限最多 100 網域且禁裸 IP | [PostHog Cloud Agents Runtime](https://posthog.com/blog/cloud-agents-runtime) |
| Replay Vision 視覺編碼器（自報產出 67,000 份報告） | **產品成立；「自訓視覺編碼器」與官方資料不符，67K 數字未見他處核對**：官方文件寫把錄影轉成加速影片交給 Google Gemini 判讀，可選的模型也[都是 Gemini](https://posthog.com/docs/replay-vision/quota-and-limits)；自訓模型在研究頁仍列為開發中（見第 9 節）。2026-09 部落格另分享前 40 萬次掃描經驗 | [Replay Vision 文件](https://posthog.com/docs/replay-vision)、[400k 掃描心得](https://posthog.com/blog/a-scanner-that-watches-everything-sees-nothing) |
| 月耗 2–2.5 兆 tokens、300 萬次沙箱、10,000 組織、315K 報告、66K PR、top-20 命中 58%、丟掉 >90% review 發現 | **無法獨立核對**：皆為演講口述或投影片自報，無第三方量測 | 演講原文 |
| 現場模型名 `Sol`／`Luna`／`Astra`／`Fable`／`GLM-5.3-Flash` | **確為 2026 年公開模型名稱**：Sol／Luna／Astra 是 OpenAI 的模型名（附 reasoning effort 如 `medium`/`xhigh`），同名模型跨多個版本（例如 GPT-5.6 Sol、GPT-6 Sol），演講沒說是哪一版，引用時別自行補上；另有 Anthropic Claude Fable 5.x，以及 Z.ai 2026-08-26 發布的多模態模型 GLM-5.3-Flash；講者對其優劣評價屬內部實測自報 | [OpenAI 模型頁](https://developers.openai.com/api/docs/models)、[Z.ai 發布紀錄](https://docs.z.ai/release-notes/new-released) |
| BeatWombat（`beatwombat.com`）現場專案 | **未見獨立公開索引**：講者個人示範網站，演講內效果與預算限制（~$100/月）皆為口述 | 演講原文 |

## 證據強度與限制

- **全部量化成效皆為廠商自報，且立場高度綁定銷售**：整場是 Self-driving 產品推廣工作坊，所有 PR 數、token 量、命中率、40 分鐘修復、ReviewHog 62% 捕獲率（推估值，嚴格命中為 39%）與「15,000+ PR 無重大事故」都沒有對照組、沒有事故定義，也無外部實測。
- **數字口徑多處前後不一**：標題（6,000）、投影片（66,000+、315,000+、399+、13 天圖表）、口述（66、3,000、3,099、14 天口徑、10 份免費）與官方文件（5 份免費）多處對不上；部分為口誤或時間窗不同，引用前必須鎖定原定義。
- **只看過濾比例不等於高召回率**：丟掉 >90% 的 LLM review 建議只說明「對雜訊很嚴」，本身不說明漏掉多少真 bug（這也是官方閱讀頁明指的盲點）；33 起事故樣本量小，且全來自 PostHog 自家 monorepo，遷移到其他語言與架構的表現未知。
- **單一高資源組織的特殊前提**：PostHog 本身就是產品分析＋Session Replay 平台，天然擁有 40 路資料源、獲准訓練的錄影語料與月燒 2 兆+ tokens 的資本；外部團隊若未把事件埋點、錯誤追蹤、CI 測試做好，套這套管線只會放大雜訊。
- **現場已暴露安全與權限邊界未成熟**：(1) StampHog 曾因規則未檢查「發起者是否為人」而完成未授權全自動合併；(2) 安裝 wizard 觸發的 AWS 連線提示連講者本人都無法當場解釋；(3) 聽眾送出的隱蔽後門需求因疑似 $100 預算限流而無聲消失，系統當場無法分辨它是「安全擋下」還是「根本沒跑到」。

## 與既有頁的關係與張力

- **與 [[Walden-Yan-軟體工廠與給-agent-長期-job]] 對照（同走「自駕工廠」，兩處關鍵分歧）**：兩場都是廠商自報、從一次性任務走向常駐背景 agent。分歧一在**影片證據的性質**：Yan 讓 Devin 在乾淨 VM 裡跑完修復後錄製「修好證明影片」交付審查；PostHog 的 Replay Vision 附的是**真實用戶的 Session Replay**，用途是發現與佐證「發生了什麼問題」，並非 agent 自己重現驗證。分歧二在**誰按下 merge**：Yan 宣稱預設 self-driving、部分 PR 全程無人介入直上線；Lebedev 則把 StampHog 意外達成的全自動合併當成必須封鎖的風險，並強調半數客戶只買「報告」不買自動寫碼，merge 仍留給人。
- **與 [[Joey-Wang-agent-量放大後壞掉的周邊系統]] 呼應（去重與限流可觀測性）**：Wang 記錄 Harvey 一個 alert bug 4 小時內開出約 900 個重複調查把叢集打爆，解法是同源 alert 併入既有任務；Lebedev 的 **15 分鐘聚合緩衝＋語意分群**解的是同一個問題，還往前多加了 **HogQL pre-check** 擋掉空跑。反過來，Wang 強調排程與限流狀態必須可見；Lebedev 現場因預算限流導致聽眾的攻擊測試無聲消失，正好示範缺少追蹤會讓「被安全攔截」與「被限流略過」無法區分。
- **與 [[Prasanna-Sankar-雲端-agent-的瓶頸一路移到開工]] 互補**：Sankar 主張把「注意到、記住、開工」自動化，用 Autobot 從通話與告警抓 n+1 增量意圖，並警告直接叫 agent「修掉所有告警」會造成 PR 洪水；PostHog Self-driving 是該方向在產品遙測資料上的具體實作，並以「先分流（丟棄／只交報告／開 PR）＋排序模型壓縮收件匣」正面回應 PR 洪水。
- **與 [[Meta-值班團隊-給每個輪替一個-AI-隊友]] 的共通與張力**：Meta 主張自主權必須以「單一行動」為單位、滿足代價低／會被抓到／該行動有紀錄才升級，且單設自動化健康巡檢防靜默失敗；PostHog 的 StampHog 意外正是把「作者歷史良好＋改動小」套到「另一個 agent 發起的 PR」上而越過邊界。兩邊都在把大量事件壓成少數決策佇列，也都在做長期記憶，但 Meta 強調記憶要評分淘汰，PostHog 現場只談持續寫入 Markdown，未交代清理機制。
- **與 [[AI-產碼加速下的-review-瓶頸]]、[[Claude-Code-放手運行的安全與驗證]] 接軌**：[[AI-產碼加速下的-review-瓶頸]] 指出 AI code review 的真正判準是 signal-to-noise，且各家廠商自評抓 bug 率不可當選型依據——PostHog 丟掉 >90% 候選建議並拿 33 起歷史事故評測，方法方向正確但仍屬自報自測。其「審查→驗證→實作」三層隔離，與 [[Claude-Code-放手運行的安全與驗證]] 記錄的 Anthropic 內部「全新 context 審查＋另一組 agent 複查」一致；而在 prompt 與 sandbox 兩層封鎖 StampHog，也呼應 Lydia Hallie「不可逆限制不能只靠 prompt，必須落在環境與硬規則」的結論。
- **與 [[LLM-Wiki-知識管理模式]]、[[Agent-維護知識庫的已知失效模式]] 的關聯與張力**：Lebedev 在 Q&A 直接點名大型 Scout 的長期記憶就是跑在 Modal 沙箱裡的多份 Markdown 檔、「像 Karpathy LLM Wiki」，提供了工業界採用同一模式的獨立案例。但演講只談記憶能避開重複誤報與省錢，完全沒處理 [[Agent-維護知識庫的已知失效模式]] 第 1、5 條指出的「反覆改寫失真」與「持續固化會讓有用記憶變壞」——排程 Scout 長期反覆改寫同一份 scratchpad 如何防劣化，演講未交代。
- **與 [[Saloni-Gandhi-與-Ziwei-Guo-先驗證-judge-再讓-agent-自改]]、[[Diogo-Almeida-助理不等於自動化]] 的張力**：PostHog 用 LLM judge 評測 33 起事故與 Scout rubric，但未交代 judge 本身是否做過對人校準（LinkedIn 案例指出 judge 最容易在低分側誤判）。放在 [[Diogo-Almeida-助理不等於自動化]]「助理 vs 無人值守自動化」的軸線上看，PostHog 雖名為 Self-driving，實作上仍把最難的產品判斷與最終 merge 留給人，本質更接近高槓桿助理，而非完全無人值守的自動化。

## 勿引用

- **「PostHog 代理總共只開了 6,000 個 PR」或把「6,000」「66,000」「10,000/月」「15,000」混為同一口徑**：演講標題的 6,000 與投影片的 66,000+（跨客戶累計）、10,000/月（內部產出上限）、15,000+（內部審查系統累計）分屬不同口徑，引用時必須標明範圍與「廠商自報」。
- **「單一用戶合併 3,099 個 PR」或「只開了 66 個 PR／3,000 份報告」**：皆為講者現場口誤，投影片原數分別為 399+ PR、66,000+ PR 與 315,000+ 報告。
- **「PostHog 內部只有超過 19 個 Scout」**：逐字稿辨識錯誤，正確數字為超過 90 個。
- **「PostHog 的競品 Scout 修正了 LogRocket 的 server support 說法」**：AI Engineer 官方閱讀頁誤轉述，對照 22:54 投影片原文，修正對象是 **surveys**。
- **「PostHog Self-driving 免費送前 10 份報告」**：講者口述版本；官方文件現行口徑為首月 1,000 AI credits（$10），約涵蓋最多 5 份報告。
- **「PostHog Self-driving 全部開源、可任意複製商用」**：`PostHog/posthog` 為 MIT＋`ee/LICENSE` 雙授權，企業與商業雲端模組受 `ee/LICENSE` 約束。
- **「BeatWombat 現場沒有惡意提交，證明安全防線完全擋住攻擊」**：Q&A 證實至少有一筆隱蔽 debug mode 請求因疑似預算限流而無聲未進入處理，系統當場無法分辨是安全攔截還是限流。
- **「Replay Vision 的影片是 agent 自己去網站重現錄下來的」**：講者於 Q&A 明確否認，全數來自真實訪客的 Session Replay。
