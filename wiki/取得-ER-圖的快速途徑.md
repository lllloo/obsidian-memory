---
title: 取得 ER 圖的快速途徑
description: 只想要一張 ER 圖又不想碰 diagram 語法時的三條路：GUI 直開、tbls 產 svg、Azimutt 互動切片，兼談 PlantText 的定位
created: 2026-08-11
updated: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - diagram-as-code
  - automation
---

本頁是 [[不讀碼時該看哪些圖]] ② ER 切片圖的**執行面補充**：該頁答「為什麼 ER 圖值得看、為什麼要切片」，本頁答「今天就想看到一張 ER 圖，走哪條路最短」。核心前提沿用該頁查證結論，此處不重複舉證，只標來源；本頁新增的工具事實凡未經查證者一律標註。

## 先釐清：PlantText 這類工具的定位

PlantText（[planttext.com](https://www.planttext.com/)）是 PlantUML 的免費線上編輯器（另有無廣告的付費方案）——寫語法、看渲染結果。把它用在 ER 圖上要注意兩件事：

1. **手寫 ER 圖會過期**：[[不讀碼時該看哪些圖]] 已查證，Mermaid／PlantUML／D2／Structurizr 沒有任何一個能檢查「圖是否還符合實際 schema」，語法驗證只驗語法。ER 圖的價值正在於它是「從 DB metadata 自動產、唯一可信」的圖，手寫即弄丟此性質。
2. 因此這類工具的正確位置是**渲染端而非書寫端**——上游由工具從 DB 重生文字（tbls 可輸出 PlantUML），貼進去只為看圖。而如果目的只是看圖，連這一步都可省：下面三條路全都不需要碰任何 diagram 語法。

**手寫仍有意義的唯一場景**：DB 還不存在、正在設計新表的草稿階段（PlantText／dbdiagram.io／QuickDBD 這類工具在此場景的比較未查證）。

## 三條路（按省事程度排）

| 路徑 | 適用 | 產物去向 |
|---|---|---|
| GUI 直開（DBeaver／phpMyAdmin） | 一次性看懂 | 留在工具裡，不進版控 |
| `tbls doc` 產 svg | 要留檔、要防過期 | commit 進 repo，CI 掛 `tbls diff` |
| Azimutt 互動探索 | 表很多的 legacy 大庫 | 每個 use case 存一張視圖（免費方案不能存，見第 3 節） |

### 1. GUI 直開

- **DBeaver**：連上 DB 後雙擊 schema 或表，切到 Diagram 分頁即有（[官方文件](https://dbeaver.com/docs/dbeaver/ER-Diagrams/)，未實測）；[[不讀碼時該看哪些圖]] 查證中它是唯一提供 ER 記法選項的工具（做成檢視時即時切換）。
- **phpMyAdmin Designer 分頁**：選定資料庫後點 Designer 分頁就能看關聯圖，Laradock 內附 phpMyAdmin、不必另外安裝。要保存手動排好的版面，得先設好 phpMyAdmin 的 configuration storage（[官方文件](https://docs.phpmyadmin.net/en/latest/relations.html)把它列為使用 Designer 的前提；依 [5.2.3 原始碼](https://github.com/phpmyadmin/phpmyadmin/blob/RELEASE_5_2_3/libraries/classes/Database/Designer/Common.php)，沒設時仍會畫出已宣告的 FK，只是位置存不下來；未實測）。[Laradock 的 compose 設定](https://github.com/laradock/laradock/blob/master/phpmyadmin/compose.yml)沒有指定這個儲存庫，所以表多、打算花時間排版時，先到 Operations 分頁讓 phpMyAdmin [建立儲存表](https://docs.phpmyadmin.net/en/latest/setup.html#zero-configuration)。

### 2. tbls 直接吐 svg——預設輸出就是 svg，不經任何 diagram 語言

```bash
tbls doc mysql://user:pass@localhost:3306/mydb docs/schema
```

產出整組 markdown 文件＋每張表一個 ER svg，`distance` 預設 1，天然就是切片。三個提醒（第一、三項出自 [[不讀碼時該看哪些圖]] 的查證）：

- **先確認 schema 有沒有宣告 FK**——如 Laravel migration 沒寫 `foreignId()->constrained()`，圖上會沒有邊；讀圖前先確認每條邊是宣告的還是推論的。
- **沒宣告 FK 也能讓 tbls 依命名補邊**：在 `.tbls.yml` 的 `detectVirtualRelations:` 下設 `enabled: true`、`strategy: default`，就會把 `some_table.user_id` 連到 `users.id`，正好符合 Laravel／Rails 慣例；`original_company_id` 這類對不到表名的欄位，再用 `relations:` 手動宣告（[官方 README](https://github.com/k1LoW/tbls/blob/main/README.md)）。這兩種補出的邊在 svg 上都是虛線、真 FK 是實線（[圖模板原始碼](https://github.com/k1LoW/tbls/blob/v1.97.0/output/dot/templates/table.dot.tmpl)，未實跑），但命名推論仍可能連錯。
- 要與 DB 保持一致就把產物 commit，CI 掛 `tbls diff` 抓漂移（diff 才是漂移偵測、lint 是品質檢查；exit code 行為 README 未載明，非開箱即擋 PR。**已被取代（2026-11-30）**：[原始碼](https://github.com/k1LoW/tbls/blob/main/cmd/diff.go)顯示 `tbls diff` 有差異即 `os.Exit(1)`，放進 CI 該步驟就會失敗；是否真的擋下合併仍看 repo 的必要檢查設定。讀原始碼、未實跑）。

### 2.5 SchemaSpy 實測補充（2026-08-11 本機單次實測，非查證研究）

[[不讀碼時該看哪些圖]] 列的另一條成熟路線，實跑後補三個執行面事實：

- **官方 Docker image 免裝 JVM／Graphviz**，掛進 compose 網路即可連容器內 DB，77 張表約 14 秒跑完：

  ```bash
  docker run --rm --network <compose網路名> -v "$PWD/out:/output" \
    schemaspy/schemaspy -t mariadb -host <db服務名> -port 3306 \
    -db <庫名> -s <庫名> -u <帳號> -p <密碼>
  ```

  `-s`（schema）**必給**，漏了會報 `Bad config: Schema was not provided`。產出為可瀏覽 HTML 站：`index.html`（每表有 degree 1／2 切片圖）、`relationships.html`（real／implied 雙版本）、`orphans.html`（孤島表專頁）、`anomalies.html`（schema 異味清單）。
- **隱含關聯推論對 Laravel／Rails 式命名結構性失效**：推論法是「欄位名＋型別比對他表主鍵名」，而此類慣例的主鍵一律叫 `id`、引用欄叫 `xxx_id`，名字永遠對不上，推論一條真關聯都抓不到；能撞名的反而是 `email` 這類泛用欄（實測 77 表僅推出 4 條、全為誤報，皆為各表 `email` 欄被連到 `password_reset_tokens.email`）。這把 [[不讀碼時該看哪些圖]] 的「誤報實質存在」再收窄一層：對 ORM 慣例命名的庫，**推論不只會誤報、還會漏光真陽性**——孤島表的真實關聯只能回程式碼層查 ORM 關聯宣告（`belongsTo`／`hasMany`／join）。**已被取代（2026-12-24）**：抓不到的只是「預設」推論，而且原因不是名字對不上——它會比對 `*_id` 結尾，但[同時符合多張表的主鍵就放棄](https://github.com/schemaspy/schemaspy/blob/v7.0.2/src/main/java/org/schemaspy/analyzer/ImpliedConstraintsFinder.java)，而每張表的主鍵都叫 `id`。在上面的指令尾端加 [`-rails`](https://schemaspy.readthedocs.io/en/latest/configuration/commandline.html)，就會改用 [Rails 命名慣例](https://github.com/schemaspy/schemaspy/blob/v7.0.2/src/main/java/org/schemaspy/DbAnalyzer.java)把 `user_id` 連到 `users.id`；`original_company_id`、`_uuid` 結尾這類非慣例欄名仍抓不到，才需要回程式碼查。這樣補出的邊畫成實線，和真 FK 看起來一樣，讀圖時別當成已宣告的約束（官方文件與原始碼一手，未對實際 Laravel 庫實跑）。
- 據此修正本頁定位：SchemaSpy 對「沒宣告 FK 的孤島」的價值**僅在孤島清單本身**（`orphans.html`），不在補出關聯。**已被取代（2026-12-24）**：加 `-rails` 就能依命名補出關聯，補到的表也會從孤島清單消失（依[原始碼](https://github.com/schemaspy/schemaspy/blob/v7.0.2/src/main/java/org/schemaspy/SchemaAnalyzer.java)，未實跑）。因此可以加與不加各跑一次：不加時看哪些表沒有宣告 FK 關聯，加了仍孤立的表才回程式碼查。

### 3. Azimutt 互動探索

載入後預設空白 → 搜尋一張起點表 → 沿關聯往外點 → 每個 use case 存一張視圖。比靜態圖更貼近「探索陌生大庫」的需求，同樣讀 metadata、不手寫。

**免費方案只適合當下探索，不能存視圖**：可以建專案但不能儲存，每個專案上限 2 個 layout、每個 layout 10 張表；要長期保留至少得用付費的 Solo 方案（[官方定價頁](https://azimutt.app/pricing)，2026-12-24 的額度，未註冊實測），[自架版](https://azimutt.app/docs/installation)預設也只有免費功能。想免費又能留存每個 use case 的切片，改用 tbls 的 [`viewpoints`](https://github.com/k1LoW/tbls/blob/main/README.md)。

## 與本 vault 呈現拍板的交點

Mermaid 已於 2026-08-06 全面停用（含 mermaid.live，見 [[AI-生成流程圖與架構圖]]），故 tbls 的 mermaid 輸出格式不採用；走 svg（預設）即可，給人看的呈現載體現行為本地 HTML 或直接開 svg。跨 repo 提醒：實際對某專案 DB 產圖，回該專案 repo 的 session 做，不在 vault 內進行。
