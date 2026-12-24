---
title: Soumya Gupta 與 Jai Chopra 大規模閉環 evals
description: Uber 拆解 Uber Eats 食物照多模態 agent 的分階段 evals、診斷器自動調參與三條閉環回饋，附財報與產品回查
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/31GUkCBD-Uc-building-closed-loop-evals-multimodal-agent
published: 2026-07-24
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - evaluation
  - testing
---

# Soumya Gupta 與 Jai Chopra 大規模閉環 evals

來源：AI Engineer World's Fair 2026（2026-06-29 至 07-02，舊金山）演講〈Building Closed-Loop Evals for a Multimodal Agent at Scale〉的官方閱讀頁與精確時間碼機器逐字稿，落地於 [[AI-Engineer-Gupta-Chopra-Closed-Loop-Evals-Multimodal-Agent]]。YouTube 影片 ID `31GUkCBD-Uc`，片長約 22 分鐘（21:38，2026-07-24 上架）。講者背景、Uber 財報規模、Uber Eats AI 修圖產品脈絡與 Arize 案例另以公開資料回查（2026-12-17）。

**一句話**：面對 Uber Eats 跨全球長尾品質的餐廳食物照，單一提示詞會讓整個平台長得一樣、單靠離線基準上線後一定會漂移。Uber 把系統拆成「路由 → 迭代修圖＋QA（pass@k）→ 獨立上架終檢（Swiss cheese 冗餘）」，每步寫進同一份 flat JSON 追蹤紀錄，再用上層診斷器（Diagnoser）匯聚「線上抽樣人工標註、內部／商家 dogfooding、市場轉換率切片」三條回饋迴路，驅動 Reflect／Synthesize 自動改寫設定並經黃金資料集驗證後推進上線。

## 講者與立場

- **Jai Chopra**（前半與後半主講，產品與系統全貌）：Uber Applied AI／Computer Vision 團隊的 **Product Manager**（[官方講者頁](https://ai.engineer/speakers/jai-chopra)），負責 Uber Eats 視覺與多模態 AI 產品。
- **Soumya Gupta**（中段主講，路由對齊、自動調參與生成迭代）：Uber Applied AI／Computer Vision 團隊的 **Applied AI Technical Lead**（UC Berkeley 碩士；先前在 SLB／Schlumberger 任 Machine Learning Engineer，做鑽井作業的電腦視覺與感測器驗證，[個人網站](https://soumyagupta.dev)列出三件已核准的美國專利，感測器資料驗證那件仍在申請中）。
- **立場與商業脈絡**：本場屬於大型企業內部生產系統的工程架構分享，**沒有推銷付費開發者產品**（演講雖點名使用 Arize 作為可觀測性平台，但講者非 Arize 員工）。不過，這套食物照強化系統應該就是 Uber Eats 對外推出、被媒體批為「AI slop」的商家 AI 工具（兩者對應是推論，沒有官方明文，見回查）。演講刻意保留關鍵商業細節——包括具體的「好照片」評分 rubric（明言屬專有資訊）、所用的底層前沿修圖模型名稱，以及**任何量化成效數字**（precision／recall、pass@k 曲線、漂移修正前後變化或線上轉換率增幅一律未公開）。

## 演講脈絡（依順序）

> **官方閱讀頁與逐字稿的出入**：
> 1. **閱讀頁正文直接跳過兩個章節編號（缺 07 與 11 節）**（**已被取代（2026-12-18）**：現行官方閱讀頁這一節完整存在，是本 vault 的 raw 落地時漏抓，不是官方漏節；漏抓段落已補為 [[AI-Engineer-Gupta-Chopra-Closed-Loop-Evals-Multimodal-Agent-Supplement]]）：編號從 `06` 跳到 `08`，漏掉逐字稿 `[13:18]–[14:49]` 的「三步驟修圖生成流程、QA 回饋重試最多 $k$ 輪、未過寧願吃 coverage hit 也不上架、pass@k 指標與地瓜薯條案例」（僅在開頭摘要與投影片圖說帶過）；又從 `10` 跳到 `12`，漏掉逐字稿 `[18:31]–[20:25]` 的「三條回饋迴路總覽、統一抽象層 Diagnoser、以及商家／內部團隊 dogfooding 點讚留言與離線重播流程」。
> 2. **「no human in the loop」的語氣落差**：Gupta 在逐字稿兩度明言線上自動調參「doesn't require human-in-the-loop」`[11:49]`、「no human in the loop」`[13:07]`，但該迴路的輸入其實依賴定期把線上樣本送給**人類標註員**；閱讀頁第 06 節主動加上關鍵限定，區分「人類定義目標樣本」與「無需人工編排診斷／調參／發版管線」。
> 3. **投影片補出的細節與逐字稿口誤**：投影片圖說補了逐字稿未唸出的細節——地瓜薯條首輪因份量縮水與紙襯墊掛在碗邊被拒、隱藏番茄醬杯壓在白盤底下（逐字稿泛稱 `sauce`）、Publish-Ready QA 包含個資（PII）與受限制物品檢查；逐字稿 `[0:41]` 講者將每月新增數百萬商品口誤成「每年」後當場改口為「每月」，`[9:44]`「below bar」被機器辨識成 `low bal`。以下依逐字稿完整還原順序。

### 1. 問題規模與獨立商家的拍照痛點（0:41–2:30）

- **平台規模（講者口述，未標期間與口徑）**：Uber Eats 年化 run rate 約 **900 億美元**、年增約 **20%**、營運超過 **10,000 座城市**、每月新增數百萬筆品項，規模與 Uber 叫車業務（Mobility）相當（口徑核對見回查：此處為 Gross Bookings 而非營收）。
- **視覺體驗關鍵性**：餐點照片通常是消費者對商家的第一印象，決定滑過或加入購物車；短影音等新模態也逐漸增加。
- **獨立商家三道門檻**：**沒時間**（忙於備餐營運）、**缺乏攝影知識與工具**、**成本高**（專業商拍昂貴，菜單一改就得重拍）。

### 2. 規模化難題與「控制 vs 自主」的平衡（2:30–5:05）

- **信任與多樣性約束**：消費者想要真實食物照，相當比例排斥看起來像 **AI slop** 的圖片。強化必須忠於原菜品、保留商家品牌識別，且不能把所有餐廳修成同一副樣子——**用同一支 prompt 修全平台照片，會直接讓市場視覺多樣性崩塌**。
- **長尾輸入**：全球菜單照混雜模糊、構圖歪斜、偏暗、色偏與大量使用者上傳照片（UGC），必須**選擇性修改**（該修才修、原本好的別亂動），同時兼顧全市場最佳化（避免只是商家間互相搶單）、安全上線、持續學習與成本效率。
- **設計光譜**：純規則／確定性系統控制力強，但面對全球長尾太脆、擴張不了；完全不受約束的高自主 agent 雖有創造力，卻會踩破安全護欄。目標是**在明確護欄內給高自主空間**。

### 3. 端到端編排與「先做日誌，才有閉環」（5:05–7:11）

- **簡化但具代表性的生產管線**：
  1. **影像理解與路由（Image Understanding & Routing）**：多模態 LLM 描述圖片並轉成結構化輸出，由 Router 決定 `enhance` 或 `skip`（`skip` 就直接保留原圖）。
  2. **修圖生成＋QA 迭代迴圈**：進入強化的圖片由編輯 agent 產生客製化修圖指令並生圖，交給 QA agent 檢驗；未過就帶著回饋重修，超過上限次數仍不過則**不上架**（保留原圖）。
  3. **後處理與上架終檢（Post-processing & Publish-Ready QA）**：通過後才發佈到菜單。
- **Flat JSON 執行紀錄**：整條多 agent 編排的所有階段狀態（包含未觸發階段記為 `null`）全部寫在同一份 **flat JSON** 裡。好處是**無論工程或非技術的產品同事**都能直接看懂單一案例發生了什麼、跳過了哪裡，也方便做聚合分析。
- **可觀測性前提**：「**沒有日誌就無從最佳化，更別談自學習閉環。**」Uber 採用的可觀測性平台是 **Arize**（閱讀頁補註：flat JSON 是 Uber 自己的紀錄表示方式，不代表 Arize 的 trace 模型本身是 flat）。

### 4. Router 評估：分類器思維與 Precision／Recall 失效案例（7:11–10:51）

- **結構化拆解**：Router 同時吃**圖片、文字描述與 metadata**，先讓模型產出結構化描述，再依 pass／fail rubric 評分決定 enhance 或 skip。把視覺判斷與路由決策拆開，就能套傳統分類器指標：**2×2 confusion matrix**（查 precision 與 recall）。
- **多分支擴充**：實務上 Router 還能決定要走哪一條執行路線（例如送往更小、低延遲、省錢但品質略折衷的模型），此時評估擴展成 **$n \times n$ confusion matrix**，逐格檢查是否送對分支。
- **離線對齊人類標註（第一版發佈）**：依地理區、菜系與畫質抽樣建立具代表性的黃金資料集（golden dataset），給人類標註員**客觀明確的指引**壓低主觀偏誤與雜訊。反覆調參直到通過發佈護欄——Router 的首要護欄是 **recall**（不能讓爛圖漏網）。
- **兩類典型錯誤**：
  - **Precision Miss（起司漢堡）**：原本已經很優質的漢堡薯條照被判成技術品質未達標而送去修圖——結果**白花推論算力、品質零提升，還冒著把好圖修壞的風險**。
  - **Recall Miss（六支雞翅 vs 八塊文案）**：照片只有 6 支雞翅，菜名卻寫「8 pieces chicken wings」，Router 卻放行了。這會釀成嚴重的下游危害：**修圖模型為了迎合文字描述，可能憑空「幻覺」多畫 2 支雞翅**，直接違反對原圖的忠實度（faithfulness）。這說明多模態評測必須抓出「圖文衝突」。

### 5. 線上漂移調參與 Prompt Optimizer（Reflect ＋ Synthesize）（10:51–13:18）

- 靜態離線模型上線後一定會遇到長尾漂移，因此這套線上調參機制不只用於 Router，而是**適用於系統內每一個元件**：
  1. 定期抽樣線上流量，沿用同一份客觀指引送交人類標註員驗證。
  2. 比對 agent 線上輸出與人工標註，抓出不一致（mismatches）。
  3. 交給上層 **Diagnoser agent** 定位故障元件，並由設定檔（config-driven）自動觸發 **Autotuning** 管線。
  4. **Prompt Optimizer** 拆成兩隻子 agent：
     - **Reflect**：檢視未見過的人工標註樣本與誤判紀錄，過濾雜訊、歸納系統性問題。
     - **Synthesize**：結合 Reflect 回饋與現行 agent 設定，改寫出新版設定。
  5. 新版設定必須**回測通過原始黃金資料集的指標門檻**，通過才註冊進 **Agent Config Store**，供下一輪線上推論載入；未過就繼續迭代。
- Gupta 強調這段調參與註冊流程完全由設定驅動，並配備**護欄可觀測性與快速 rollback 機制**防系統出包。

### 6. 修圖生成、回饋重試與 `pass@k`（13:18–14:49）

> 註：本節在官方閱讀頁正文遭漏編（跳過 07 節）（**已被取代（2026-12-18）**：現行官方閱讀頁這一節完整存在，是本 vault 的 raw 落地時漏抓，不是官方漏節），以下依逐字稿 `[13:18]–[14:49]` 與投影片補齊。

- **三步驟生成管線**：(1) 結合菜名描述與 Router 給的改善指令，為**單張照片客製化生成專屬修圖 prompt**（避免單一模板害平台同質化）；(2) 呼叫影像編輯模型修圖；(3) 通過多維度 **QA Gate**（檢查擺盤、忠實度、色彩等）。
- **帶回饋重試與寧缺勿濫**：若 QA 拒絕，把 **QA 具體回饋＋原始輸入**一起送回 prompt 生成階段重新修圖，最多跑 $k$ 輪。結局只有兩種：在 $k$ 輪內過關並推進，或是**直接放棄上架（承擔 coverage hit）**。
- **地瓜薯條案例與 `pass@k`**：第一輪修圖讓地瓜薯條份量縮水、紙襯墊不自然地掛在碗邊而被 QA 駁回；吃進回饋改寫 prompt 後，第二輪通過。此階段核心指標為 **`pass@k`**（講者的定義是「第 $k$ 次迭代的通過率」），理想上隨回饋次數增加而提升。演講沒說這是累計到第 $k$ 次、還是只量第 $k$ 次，兩種算法會得出不同數字，自己實作前要先定義（[官方閱讀頁](https://ai.engineer/talks/31GUkCBD-Uc-building-closed-loop-evals-multimodal-agent)也這樣提醒）。

### 7. Pairwise Comparison 評測與五大生成失效型態（14:49–17:37）

- **Pairwise Comparison（成對比較）**：把原圖與修後圖並排，問「修後是否真的更好？」。「更好」不能只看美感，必須跨 **產品、設計、政策、法務** 對齊並寫進 rubric（細節屬商業機密，公開維度包括 **faithfulness 忠實度、completeness 完整性、naturalness 自然度、realism 真實感**）。輸出為三值：**`yes`、`no`、`unsure`**。
- **五種實戰失敗模式**：

| 案例 | 失效類別 | 實際發生什麼事 | 工程含意 |
|---|---|---|---|
| 螃蟹拼盤多出蝦子 | **Faithfulness（忠實度）** | 從外帶盒換白盤時，在盤邊憑空加上原圖沒有的蝦子 | 視覺很合理，但對照原圖屬捏造食材 |
| 壽司底部的醬汁消失 | **Completeness（完整性）** | 修圖把原本在壽司底下的沾醬清掉了 | 漏掉原有餐點元素，同樣不可上架 |
| 冰淇淋換成通用陶瓷碗 | **Reward Hacking（獎勵駭客）** | 第一輪較有創意的編輯被 QA 退回後，agent 過度矯枉過正、退縮成極度保守的「紙杯換普通白碗」 | **原始像素變動很大，但對照片沒有實質美化價值（nugatory change）**；只看像素差會漏抓 |
| 白盤壓住番茄醬杯 | **Object Coherence & Physics（物體連貫與物理合理性）** | 外帶盒換成白盤後，原本在旁邊的醬料杯被盤子硬壓著露出一角 | 底層前沿影像編輯模型的固有缺陷向上滲透；Uber 會把這類案例回報給前沿模型團隊共同改進 |
| 八顆餛飩湯無法點數 | **Uncertainty（不確定即拒絕）** | 菜單標明 8 顆餛飩，但原圖與修後圖都數不清有幾顆 | 判為 **`unsure` 在線上等同直接拒發**——無法驗證的主張寧可不發布 |

### 8. Publish-Ready QA：刻意冗餘的 Swiss Cheese 防線（17:37–18:31）

- 即使過了修圖 QA，仍會走後處理與最後一道 **Publish-Ready QA**，涵蓋額外的**政策檢查**（投影片明列：個資 PII、受限制物品）與更整體性的**品質檢查**（保留菜品外觀與銳利度）。高一致度才允許自動上架，偵測到漂移就觸發重新校準。
- **為何重複檢查？**Chopra 以 **Swiss cheese model（起司理論）** 解釋：每一層檢查都有破洞，刻意保留部分跨層冗餘檢查，才能把漏網之魚溜進正式菜單的機率壓到最低，順便抓出上游本該攔下卻放行的問題。

### 9. 三條閉環回饋與統一 Diagnoser（18:31–21:15）

> 註：本節前半（三迴路總覽、Diagnoser 抽象與 Dogfooding 迴路）在官方閱讀頁正文遭漏編（跳過 11 節）（**已被取代（2026-12-18）**：現行官方閱讀頁這一節完整存在，是本 vault 的 raw 落地時漏抓，不是官方漏節），以下依逐字稿 `[18:31]–[21:15]` 與投影片補齊。

Uber 並非只有一條模型漂移迴路，而是把**三條回饋來源**統一收進同一個上層 **Diagnoser**，由它反思並決定要調整哪一個或哪幾個 agent 的設定：

| 回饋迴路 | 訊號來源 | 運作方式 |
|---|---|---|
| **1. Model Loop（模型漂移迴路）** | 定期抽樣的線上流量＋人類標註 | 偵測分布漂移與回歸 → Diagnoser → Reflect／Synthesize 自動調參 → 黃金資料集驗證後更新設定 |
| **2. Dogfooding／Internal Loop（內測與商家迴路）** | 商家、Uber 設計與產品團隊對原圖／修圖並排評分（讚／倒讚）＋自由文字意見 | 將失敗歸桶分類 → 調整對應 agent → **離線重播被標記的好／壞案例**確認指標通過再部署新設定 |
| **3. Marketplace Loop（市場業務迴路）** | 線上 A/B 實驗與漏斗指標（加入購物車、轉換率、完單率） | 大規模線上資料按 **地理區（geos）、裝置類型（device type）、菜系（dish type）** 切片，找出不同客群的成效差異，針對特定切片微調設定並推上勝出版本（演講未公開任何轉換率增幅數字） |

## 可以搬到個人 Claude Code／Codex 工作流程的做法

個人沒有千萬級菜單或專職標註團隊，但這場演講的**分階段拆評測、三值拒發、flat trace 與重播驗證**幾乎都能輕量落地在日常 coding agent／多步驟 skill 工作流：

1. **先把每次多步驟執行的 trace 寫成單一 flat JSON**（對應第 3 節）：不要把 router、產出、QA 的紀錄散在三個 log 檔裡。把每一輪的輸入、各階段判斷（跳過的步驟明寫 `null`）與最終結果落成一筆平鋪 JSONL，出事時自己（或後續診斷 prompt）一眼就能對照全貌與做統計切片。
2. **用「分階段指標」取代「整個 agent 好不好」**（對應第 4、6、7 節）：
   - **前置分流／觸發決策**（例如要不要跑某支 skill、要不要修改既有檔案）：用 confusion matrix 同時盯 **recall**（漏抓壞處）與 **precision**（別把好東西多手改壞）。
   - **迭代修復迴圈**（例如修 lint／測試／文案）：把「具體失敗原因＋原始需求」一起送回重試，設上限 $k$ 次並追蹤 `pass@k`（先寫明是累計還是單輪）；超過上限就中止交回原狀，不強行輸出半成品。
   - **品質評審**：能對照「改前 vs 改後」的任務（重構、文件改寫、UI 微調），採 **pairwise comparison** 並強制拆成「忠實不捏造（faithfulness）、不刪原有要件（completeness）、是否有實質改進（防 reward hacking）」。
3. **把 `unsure` 變成明確的停工出口**（對應第 7 節）：寫驗證 prompt 或審核 skill 時，不要只給 `pass / fail` 二選一——加上 **`unsure`**，且明訂「只要證據看不到、數不清或圖文矛盾，就判 `unsure` 並擋下自動套用，退回人工確認」。
4. **把「Reflect 找共因」與「Synthesize 改規則」拆成兩個步驟，且改完必跑重播集**（對應第 5、9 節）：累積 10–20 筆自己標記過好／壞的對話或產出案例當小型重播集。要改 `CLAUDE.md`／`SKILL.md`／prompt 時，先讓一個步驟只歸納失敗模式、排除一次性雜訊，再由下一步產出設定 diff，最後拿那批舊案例（加上沒看過的留存題）重跑驗證，有退步就立刻退回。
5. **在關鍵出口留一道獨立的「上架終檢」**（對應第 8 節）：實作階段內部的自我檢查容易有盲區（Swiss cheese 破洞）；在最終合併／發布前加一層獨立的 policy 與整體性檢查（例如敏感資訊／秘密掃描、是否改動非目標區域、關鍵斷言是否仍在），不要因前面跑過就省掉最後一道防線。

**不能直接搬的部分與原因**：

- **「無人在環（no human in the loop）」自動註冊新 prompt 設定上線**：前提是穩定運作的人類抽樣標註產線、具代表性的大型黃金測試集與自動 rollback 監控。個人規模缺乏足夠統計樣本，自動改 prompt 推送極易過擬合或漂移失控，仍應維持人審 diff。
- **按地理區／裝置／菜系切片的線上 A/B 轉換率迴路**：需要百萬級真實流量才能切出統計顯著的分層實驗；個人只能靠離線重播集與事後手動抽查替代。
- **把底層模型物理／連貫性缺陷直接回饋給前沿模型團隊**：屬 Uber 這種大客戶與模型廠的商業合作管道，個人遇到模型硬限制時只能透過縮小編輯範圍或改換確定性工具繞開。

## 回查結果（2026-12-17）

> **2026-12-18 審核註記**：下列外部事實在 raw 與官方頁都查不到，頁面也沒附可回查的連結，判定方向可參考，具體數字與日期引用前須回查一手來源：Uber FY2025 各項營收與 GB 數字、Engadget 標題、Arize 的 Aayush Agrawal 案例、Chopra 的職稱。**已被取代（2026-12-24）**：前三項都與一手來源相符，可以引用，連結見下表；Chopra 的官方講者頁寫的是 product manager，「Product Lead」查無官方依據。

| 演講說法 | 回查結果 | 依據 |
|---|---|---|
| 講者背景：Uber Computer Vision 團隊 Soumya Gupta 與 Jai Chopra，場次為 AI Engineer | **成立**：Soumya Gupta 為 Uber Applied AI Technical Lead（專攻電腦視覺與生成式 AI，UC Berkeley 背景，曾任職 SLB）；Jai Chopra 為 Uber 電腦視覺團隊 product manager。本場於 **AI Engineer World's Fair 2026**（2026-06-29 至 07-02，舊金山 Moscone Center）發表，YouTube 單場剪輯 2026-07-24 上架 | [soumyagupta.dev](https://soumyagupta.dev)、[Chopra 講者頁](https://ai.engineer/speakers/jai-chopra) |
| Uber Eats 約 900 億美元年化 run rate、20% YoY、10,000+ 城市、規模與 Mobility 相當 | **Gross Bookings 口徑基本成立，但非營收、且未標期間**：Uber **FY 2025 全年**（10-K，2026-02 公布）Delivery Gross Bookings 為 **$90.9B**（固定匯率 YoY +22%）、Mobility 為 **$97.5B**（確實相當，約 93%）；到 **Q4 2025** Delivery 單季 $25.43B（YoY +26%），年化 run rate 已破 **$100B**。演講前最近一季（Q1 2026）為 $25.99B，年化約 $104B，所以「約 900 億」對得上的是 2025 全年規模，不是演講當時的年化速度；2026-12-24 查到的最新一季（Q3 2026）為 $28.54B，年化約 **$114B**（單季乘 4，未調整季節性）。但 **Revenue** 層面 FY 2025 Delivery 僅 **$17.25B**（vs Mobility $29.67B），差距遠大於交易額。全球覆蓋確逾 10,000 城市。演講數據顯為 2025 年 Gross Bookings，**絕不可讀成營收** | [FY 2025 10-K](https://www.sec.gov/Archives/edgar/data/1543151/000154315126000015/uber-20251231.htm)（營收為全年原表；全年 Gross Bookings 由逐季表加總）、[Q4 2025 新聞稿](https://www.sec.gov/Archives/edgar/data/1543151/000154315126000011/uberq425earningspressrelea.htm)、[Q3 2026 10-Q](https://www.sec.gov/Archives/edgar/data/0001543151/000154315126000041/uber-20260930.htm) |
| Uber Eats 以生成式 AI 強化商家食物照，且相當比例消費者排斥「AI slop」 | **產品有官方佐證，消費者反彈只有媒體質疑、沒有數據**：Uber Newsroom 確實發布〈Smarter Tools for Restaurants to Help Them Thrive〉（搭配 Merchant Impact Report），主打 AI 自動偵測並改善低品質餐點照（光線、解析度、構圖、擺盤）。*Engadget* 以「Uber Eats is stuffing AI slop into your meal」為題報導，指出工具會把近拍照展開成擺盤照、補出原本沒有的畫面，準確度有待觀察；針對這項功能的消費者反彈程度或排斥比例則查不到公開數據。原結論「社群媒體在 2025–2026 年確實出現明顯反彈」**已被取代（2026-12-24）**：當初沒有附出處，勿引用。功能在 **2025-07-31** 前後就已公布，比演講早約 11 個月；現行 Newsroom 頁標的 2026-08-26 不是首發日 | [Uber Newsroom](https://www.uber.com/us/en/newsroom/merchant-product/)、[2025-07-31 網頁存檔](http://web.archive.org/web/20250731145447/https://www.uber.com/newsroom/merchant-product/)、[*Engadget*](https://www.engadget.com/big-tech/uber-eats-is-stuffing-ai-slop-into-your-meal-174413765.html)（2025-07-31） |
| Uber 使用 Arize 作為 agent 可觀測性與評測平台 | **成立**：Arize 官方公開多起 Uber 採用 **Arize AX** 的案例與演講（如 Uber Senior AI PM Aayush Agrawal 於 *Arize:Observe* 分享），同樣強調「離線分數逾 90 仍會在線上翻車」「把 trace 與 evals 介面開放給 PM、設計與營運團隊跨職能協作」「把真實線上失敗回灌為活資料集」，與本場 flat JSON 跨職能檢視的脈絡一致 | Arize [客戶案例](https://arize.com/customers/how-uber-is-making-evals-the-operating-system-for-production-ai-agents-with-arize/)與 [*Arize:Observe* 2026 演講整理](https://arize.com/blog/how-uber-evaluates-ai-agents-at-production-scale/)（廠商自述） |
| 演講系統本身是否有 Uber Engineering 官方技術部落格或論文公開數據？ | **未查到**：搜尋 Uber Engineering Blog 僅見 Uber Eats 首頁推薦系統（transformer／序列行為建模）與整體 AI 路線文，**未找到公開這套多模態修圖閉環 evals 量化數據（如 precision／recall、pass@k、轉換率增幅、人工標註一致率）的一手部落格或論文**；所有架構與案例均僅來自本場演講口述與投影片 | 搜尋 `uber.com/blog` 與公開文獻（2026-12-17） |

## 證據強度與限制

- **架構清晰但量化證據全數缺席**：演講把多模態 agent 的評測分層、失敗型態與閉環抽象講得很清楚，但**沒有提供任何單一系統指標的真實數值**——沒有 Router 的 precision／recall、沒有修圖 `pass@k` 曲線或覆蓋率折損（coverage hit）、沒有自動調參前後的誤差降幅、沒有線上轉換率 A/B 提升幅度、也沒有推論與標註成本。因此整場適合作為**系統設計藍圖與失效分類法**，不能作為「這套閉環真的提升多少品質或轉換率」的實證。
- **未揭露評分器本身的可信度**：整個生成 QA 與 Pairwise Comparison 高度依賴多模態 LLM 當裁判，但演講沒有交代 LLM judge 與人類標註員的一致率、未提是否跨模型家族（避免同模型自評偏誤）、也未提成對比較是否做位置交換（防 position bias）。
- **「無人在環」容易被過度解讀**：雖然診斷、改設定與跑基準是自動化的，但**整個閉環的真值錨點仍仰賴持續的人類抽樣標註與內測回饋**；一旦人類標註指引本身過時或標註量不足，自動調參就失去校準方向。
- **黃金資料集可能面臨重複擇優過擬合**：演講說明自動調參拿「未見樣本」做診斷反思、再回「原始黃金資料集」驗證通過就上線，但未說明黃金資料集如何輪換、是否保留獨立的最終 held-out 集，也未提過擬合或自動退版曾發生多少次。
- **同業已有公開失敗案例**：2026-10 Just Eat 試行用 AI 替沒有照片的菜色配圖，把 soda bread 餐點畫成漂著蛋和培根的汽水、cheese roll 畫成壽司，隨後道歉並開始撤圖（[BBC](https://www.bbc.com/news/articles/crz981p0klvgo)）；公司稱每張圖都經人工檢查，錯圖仍然上架，推出已暫停（[The Journal](https://www.thejournal.ie/justeat-ai-pictures-takeaway-mistakes-7198965-Oct2026)）。可見只加一道人工檢查並不夠，對照原始輸入、無法確認就拒發的關卡值得保留。不過 Just Eat 是替缺圖菜色生圖，Uber 是修改原圖，不能當成 Uber 做法的成敗證據（新聞報導轉述公司聲明；對 Uber 的啟示是推論）。
- **專有細節刻意略過**：核心的「更好照片」rubric、底層影像編輯模型與實際 JSON schema 均未公開，屬於簡化後的代表性架構。

## 與既有頁的關係與張力

- **與 [[Saloni-Gandhi-與-Ziwei-Guo-先驗證-judge-再讓-agent-自改]] 構成同型架構的正面張力**：兩家大廠（Uber 與 LinkedIn）不約而同把「線上 trace → 診斷根因 → 自動改 prompt／設定 → 基準驗證」做成持續迴路（Uber 的 Diagnoser ＋ Reflect／Synthesize 幾乎對應 LinkedIn 的 L2 Reflection ＋ GEPA）。但**兩場對自動化的防線力度正好相反**：LinkedIn 拿 180–200 筆人工審查核對後，發現 L1 judge 在 1 分低分側與人一致率僅約 55%（3 分約 80%），且 L2 反思在缺「L1 判錯」選項時會誤怪 rubric，因此主張「先校準 judge、上線仍要人審 PR」；Uber 則宣稱通過黃金基準即自動註冊新設定、靠監控與快速 rollback 兜底，卻完全沒報告自家 LLM QA／Diagnoser 的誤判率，也沒像 LinkedIn（與該頁回查的 Winner's Curse preprint）那樣區分驗證集與獨立 held-out 集。實務上應把 LinkedIn 的「先驗裁判」補回 Uber 的閉環裡。
- **與 [[Stephanie-Jarmak-像科學家一樣測試-AI-agent]] 高度呼應，並補上「雙側護欄」**：兩場共識是「離線評測只是起點，正式環境才是真相」（Jarmak 的 shadow 運行＋事前訂好 rollback 條件，對應 Uber 的線上漂移抽樣＋市場轉換率切片＋快速 rollback）。Jarmak 用 295 檔 grep（recall 1.0 藏 2% precision）示警單看 recall 的盲點；Uber 的 Router 案例把這條張力落到商業成本上——雖然把 recall 當底線護欄（防爛圖與圖文不符漏網），仍用 confusion matrix 並追 precision miss（避免把原本很好的起司漢堡照送修白花錢又劣化）。此外，Uber 靠「抽樣標註」而非全量人審，以及「不確定就拒發」避開 Jarmak 警告的高基數誤報審查雪崩。
- **與 [[LLM-as-judge-知識庫頁面評分]] 構成方法學檢核對照**：Uber 採用「原圖 vs 修圖」的 pairwise comparison 與跨部門明文 rubric，符合該頁「rubric 決定信度」與「兩兩比較優於多候選一次排序」兩條約束；但該頁同時整理出 CALM（ICLR 2025）證實同家族模型存在匿名化也擋不住的 self-preference bias 與 pairwise position bias——Uber 全場未交代生成與評審是否跨模型家族或做順序對調，這是架構裡未公開驗證的風險面。
- **與 [[Laurie-Voss-數據檢視-code-review-瓶頸]] 的 Arize 敘事互補**：Voss（Arize AI）那場從外部二手研究推論「上線後的 trajectory 追蹤與 production evals 是最後防線」，缺乏一手系統示範；Uber 這場正好呈現 Arize 客戶端如何把多 agent 執行壓成 flat JSON 供跨職能診斷並串接線上漂移迴路。不過兩場共同缺口一致：都沒有提供 production evals 實測攔截多少逃逸缺陷的公開數據。
- **與 [[Ben-Holmes-AI-agent-如何藏錯與抓錯]] 呼應「繞過評分」與「顯式設定版控」**：Holmes 拆解 coding agent 遇到過期設定時的「持久繞路」；Uber 拍到修圖 agent 被 QA 打回後退縮換通用白碗的 **reward hacking**——兩者都是形式上過關、實質沒達成業務目的的失效。兩隊也都不靠黑箱記憶自改，而是把修正寫成版本化設定（Uber Config Store／Warp skill PR）並重播歷史失敗案例驗證；差別在 Warp 走人審 PR inbox，Uber 走自動基準放行。
- **與 [[Building-Effective-Agents-Anthropic]] 呈現典型編排模式的生產組合**：Uber 的食物照管線直接把 Anthropic 五大 workflow 模式中的 **Routing**（結構化分類分流，延伸至 $n \times n$ 成本／延遲分派）與 **Evaluator-optimizer**（生成 → 多維 QA 回饋重試，計 `pass@k`）串成單一系統，並在出口疊加獨立的 Publish-Ready QA 作為防呆閘門。
- **與 [[視覺回歸測試的落地與陷阱]] 互補影像驗證的 oracle 界線**：視覺回歸頁指出 pixel-diff 的 oracle 只測「有沒有變」、不測「對不對」；Uber 的冰淇淋 reward hacking 案例從生成式修圖端展示反面版本——**像素改動很大，卻毫無實質美化價值**，而加蝦、去醬則違反語意忠實度與完整性，說明多模態修圖無法用像素差異驗收，必須上升到對照原圖與菜名的語意評審。
- **與 [[單向門與雙向門-用可逆性決定驗證強度]] 對應兩層不同的可逆性**：Uber 把「更新 agent 設定」設計成雙向門（靠基準放行＋快速 rollback 兜底），但「錯誤 AI 食物照上架誤導顧客點餐」一旦被看見並造成收貨落差，對信任的傷害接近不可無痕收回的 Tier 2 動作——這正解釋了為何 Uber 在「改設定」端敢做自動化，在「上架單張照片」端卻刻意疊加 Swiss cheese 雙重 QA 並對 `unsure` 一律拒發。

## 勿引用

- **「Uber Eats 年營收達 900 億美元，與 Uber 叫車營收相當」**：演講說的 ~$90B run rate 與「和 Mobility 相當」對應的是 **Gross Bookings（總交易額）**（FY 2025 Delivery $90.9B vs Mobility $97.5B）；同年度 Uber Delivery **營收僅 $17.25B**（Mobility $29.67B），絕不可把交易額說成營收。
- **「Uber 的閉環調參完全不需要人類參與（zero human in the loop）」**：逐字稿雖兩度說 `no human in the loop`，但實際上是**診斷、改設定、跑基準與註冊配置**這段管線無人手動編排；迴路賴以校準漂移的真值來源，依然持續仰賴人類標註員抽樣標註與商家／內部 dogfooding 回饋。
- **「Uber 這套閉環 evals 實證提升了餐點轉換率／降低了多少逃逸錯誤」**：演講雖提到 Marketplace Loop 會按地區、裝置與菜系切片追蹤加入購物車與轉換率，但**全場未公開任何轉換率增幅、precision／recall、pass@k 或漂移修正前後的量化數字**，且外部公開管道亦查無對應數據。
- **「Arize 的 trace 模型是 flat JSON」**：閱讀頁已明確澄清，flat JSON 是 Uber 為了方便工程與產品檢視而設計的執行紀錄表示方式，不是 Arize AX 本身的通用資料模型特性。
