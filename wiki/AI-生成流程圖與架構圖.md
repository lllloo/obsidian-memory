---
title: AI 生成流程圖與架構圖
description: 以 Mermaid 為核心，整理程式架構逆向、流程文字轉圖與筆記視覺化的工具選型、工作流及準確度風險
created: 2026-07-16
updated: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - diagram-as-code
  - coding-agent
  - obsidian
  - automation
  - ai-agent
---

讓 AI 生流程圖／架構圖來加速理解**程式專案、業務流程、知識筆記**三種用途，選型收斂到三個層次；關鍵洞察是它們幾乎全部吐同一種格式——**Mermaid（diagram-as-code，文字轉圖）**，而 Obsidian 與 GitHub 都原生渲染 Mermaid，AI 產出的文字碼可直接落地、無需匯出圖片。

> 本頁為 2026-07-16 deep-research 回存（26 來源 → 123 主張 → 對抗查證 25 條，23 確認、2 否決）。每條主張就地標**證據強度**；被否決主張列於「六、勿引用」節。

全景：三用途各有生圖路徑，幾乎全部收斂到 Mermaid，經 GitHub／Obsidian 原生渲染後仍需人眼把關。

> ⚠️ **下方全景圖為 2026-07-16 撰寫時的做法產物，已被取代（2026-08-06）**：使用者當日表態全面停用 Mermaid（含語法與 fenced block，見下方「四、接進本 vault 的工作流」），本 vault 此後不再新增任何 mermaid 區塊，現行呈現載體為本地 HTML。原圖原樣保留供回看，其「以 Mermaid 文字碼直接落地、無需匯出圖片」的自我印證只對撤銷前的做法成立。本節談的**生態收斂事實**（工具幾乎全吐 Mermaid、GitHub／Obsidian 原生渲染）不受影響。

```mermaid
graph TD
    A["AI 生流程圖／架構圖<br/>三種用途"]
    A --> U1["① 理解程式專案"]
    A --> U2["② 理解業務流程"]
    A --> U3["③ 知識筆記視覺化"]

    U1 --> T1["靜態 CLI（決定性）<br/>code2flow · Madge · dependency-cruiser"]
    U1 --> T2["LLM coding-agent<br/>swark · oh-my-mermaid · walkthrough · Codex"]
    U2 --> T3["流程文字丟 AI<br/>flowchart / sequence / state"]
    U3 --> T4["obsidian-mermaid-flow<br/>AI 文字生圖"]

    T1 --> M{{"Mermaid<br/>diagram-as-code 收斂格式"}}
    T2 --> M
    T3 --> M
    T4 --> M

    M --> R["GitHub／Obsidian 原生渲染<br/>文字碼直接落地、無需匯出圖片"]
    R --> V["準確度把關<br/>AI／靜態生的圖一律當草稿驗證"]

    classDef use fill:#e3f2fd,stroke:#1976d2,color:#0d47a1;
    classDef conv fill:#fff3e0,stroke:#f57c00,color:#e65100;
    classDef gate fill:#ffebee,stroke:#c62828,color:#b71c1c;
    class U1,U2,U3 use;
    class M conv;
    class V gate;
```

## 一、逆向掃 codebase 生架構圖（理解程式專案）

兩條成熟路線並存，皆高信心（工具官方 repo/docs 逐字確認）：

**A. 靜態分析 CLI（無 AI、決定性）**

- `code2flow`：掃原始碼經 AST 生**呼叫圖**（call graph），輸出 Graphviz png/svg/dot；定位新人 onboarding、釐清 spaghetti code、找孤立函式。
- `Madge`：JS/TS **依賴圖** SVG/DOT，`--circular` 偵測循環依賴。
- `dependency-cruiser`：依賴圖，可在 CI 用 `severity:error`＋非零 exit code **強制依賴規則**（守門違規依賴）。

**B. LLM coding-agent 整合（幾乎全數輸出 Mermaid）**

- `swark`（VS Code 擴充）：走 GitHub Copilot LLM 生 Mermaid 架構圖，**免 API key、Copilot 免費層可用＝零額外成本**（但受額度上限）。**已被取代（2026-12-24）**：不建議再採用。它自 2025-03 起沒有新版，仍相依舊的 `github.copilot` 擴充，而 VS Code 已[把該擴充的功能併入 Copilot Chat 並宣布淘汰](https://code.visualstudio.com/blogs/2025/11/04/openSourceAIEditorSecondMilestone)；多位使用者回報安裝後因相依擴充被停用而無法使用，[issue #35](https://github.com/swark-io/swark/issues/35) 仍開著、沒有維護者回應（停更與相依為 repo 一手；無法使用屬使用者回報，未實測）。
- `oh-my-mermaid`（Claude Code）：`/omm-scan` 生 structure／data-flow／integrations **多視角** Mermaid。
- `walkthrough` skill（Claude Code）：自然語言觸發、平行 subagent 探索、生**可點擊 HTML＋Mermaid** 走查。
- `@mermaid-chart`（GitHub Copilot participant）：對 `#file`／`#selection` 生 flowchart/class diagram，可在 Mermaid 編輯器續改。這個 VS Code 擴充自 v2.7.7（2026-09）起改名 Mermaid，且必須登入 Mermaid 帳號（免費帳號即可）才能產圖與預覽；產圖仍跑在 GitHub Copilot Chat，修圖與重新產圖另扣 Mermaid 帳號的 AI credits。不想登入可改用同團隊的 Mermaid Preview，但它只做預覽與匯出、沒有 AI 產圖（[官方擴充頁](https://marketplace.visualstudio.com/items?itemName=MermaidChart.vscode-mermaid-chart)一手、未實測）。
- Codex CLI：讀 compose/k8s/IaC/OpenAPI/import graph 生 Mermaid/PlantUML/C4（用法見[第三方部落格](https://codex.danielvaughan.com/2026/05/13/codex-cli-architecture-diagrams-mermaid-c4-plantuml-source-code-visualisation/)，二手，不是 OpenAI 官方文件）。

## 二、產出語法選型：Mermaid 是預設贏家

高信心（比較表逐字＋GitHub 官方 blog 佐證）：

| | Mermaid | PlantUML | Draw.io |
|---|---|---|---|
| 輸入模式 | 文字轉圖 | 文字轉圖 | 視覺拖拉、無需語法 |
| 學習曲線 | **低** | 中高（需 Java 生態） | 低 |
| AI 支援 | **Excellent**（比較表中唯一） | Good | Good |
| 原生渲染面 | **最廣**：GitHub、GitLab、Notion、Obsidian | GitHub 需外部 proxy/預生圖 | 嵌圖非文字渲染 |
| 最適場景 | Docs/GitHub/code review、Markdown 快速文件 | 需精確控制的複雜 UML | 非技術成員協作 |

GitHub 自 **2022-02** 起原生渲染 Mermaid（涵蓋 README/issue/PR/comment/wiki，官方 blog 確認）。另有 Excalidraw（手繪白板草圖）、Lucidchart（付費團隊協作）補位。

表中 PlantUML 的「需 Java 生態」與「GitHub 需外部 proxy/預生圖」**已被取代（2026-12-24）**：官方已把引擎編譯成 JavaScript，agent 可透過只需 Node.js 的 [`@plantuml/mcp-js`](https://www.npmjs.com/package/@plantuml/mcp-js) 檢查語法與產圖；GitHub 仍不原生渲染 PlantUML，但有[官方瀏覽器擴充](https://github.com/plantuml/plantuml-for-github)可在頁面上直接顯示，前提是每位讀者各自安裝（[官方 README](https://github.com/plantuml/plantuml) 一手、未實測；MCP 套件仍在 0.x）。

> 版本註：Mermaid「modern syntax」隨版本演進，確切語法變更以官方 changelog 為準；此處只留「LLM 常吐舊語法」這個行為約束（見「五、準確度與 prompt 減錯」）。

## 三、Obsidian 端（知識筆記視覺化）

高信心（Obsidian 官方 help＋外掛 README 逐字）：

- **Mermaid 免外掛**，reading view 與 live preview **皆原生渲染**（僅特定複雜圖有 edge-case bug）。**已被取代（2026-12-24）**：仍免外掛，但 Obsidian 自 [1.15](https://obsidian.md/changelog/2026-11-02-desktop-v1.15.0/)（2026-11）起不再內建 Mermaid，改用自家的 Pele 函式庫畫 mermaid 區塊，相容目標是 Mermaid 12.1.0 語法。同一段碼的排版與連線會和 GitHub 不同，Mermaid theme、任意 HTML 標籤、JavaScript callback 與 ZenUML 等外部外掛圖型都不支援，所以圖要在實際發佈的平台上驗看（[Pele 官方相容性說明](https://pele.run/compatibility)一手、未實測）。
- 想擺脫手寫語法：`obsidian-mermaid-flow` 這類 **WYSIWYG 拖拉編輯器**——在 SVG 畫布移動節點/連線/縮放/多選，**自動寫回 Mermaid code**；並自帶可選 **AI 文字生圖**（自帶 OpenAI/Gemini/Anthropic/Local CLI provider）。**已被取代（2026-12-24）**：現行版本只剩 Anthropic、Gemini 與 OpenAI 相容端點三類 HTTP API，沒有 Local CLI，因此不能借用已登入的 coding agent CLI，要有 API key 或用 Ollama、LM Studio 跑本機模型（[原始碼](https://github.com/THANSHEER/obsidian-mermaid-flow/blob/HEAD/src/ai/types.ts)與 README 一致，未實測）。

## 四、接進本 vault 的工作流

**可複用 5 步 SOP（中等信心，來自單一 tutorial repo，非實證研究）**：Clarify（釐清範圍）→ Select（選工具與圖型）→ Generate（生 diagram-as-code）→ Present（呈現）→ Iterate（迭代修正）。

貼合本 vault（Obsidian ＋ Claude Code）的三條固化管道，對應開頭三用途：

1. **理解程式專案**：Claude Code 內用 `oh-my-mermaid` 或 `walkthrough` skill 掃 codebase → 生多視角 Mermaid → 貼進該專案 wiki/README；快速釐清依賴則用 `Madge`/`dependency-cruiser`（可掛 CI 守門）。
2. **理解業務流程**：把 SOP/決策邏輯文字丟 AI，要它產 Mermaid `flowchart`/`sequenceDiagram`/`stateDiagram` → 貼進 Obsidian 原生渲染。
3. **知識筆記視覺化**：vault 內用 `obsidian-mermaid-flow` 的 AI assist 從文字 prompt 生概念關係圖，或手動微調。

**呈現與討論：mermaid.live 連結（此做法已於 2026-08-06 撤銷）**

⚠️ **使用者於 2026-08-06 表態往後不再使用 Mermaid**——含 mermaid 語法、` ```mermaid ` fenced block 與 mermaid.live 連結，已寫入全域規則。下段描述的固化做法連同 5 步 SOP 的 Present→Iterate 兩步一併退場；現行做法改為寫成可獨立開啟的本地 HTML，或在文字足夠表達時直接用箭頭／縮排清單呈現。原文保留於下，供理解該做法當初為何成立。



上述管道**生出圖之後、還沒定稿落地時**，要先看渲染結果來討論——典型情境是**使用者要一張架構圖，agent 先生一版範例供討論迭代**——就用官方線上編輯器 [mermaid.live](https://mermaid.live) 呈現：它把整張圖的 state 以 pako（deflate＋base64）編進 URL fragment，連結**自包含、無需伺服器儲存、也無需本機 render 或匯出圖片**，貼 `mermaid.live/view#pako:…` 對方點開即見渲染（`view` 純檢視、`edit` 可續改）。這正落在 5 步 SOP 的 **Present（呈現）→ Iterate（迭代）**：生圖 → 貼連結看範例 → 據此討論修改 → 定稿後才用 `mermaid` fenced code block 落地進 Obsidian／GitHub 原生渲染（本頁開頭全景圖即走完此流程的成品）。此「做法」本身屬本 vault 實踐約定、非查證主張；mermaid.live **工具本身**的可用性與限制見下方 2026-07-17 deep-research 查證。

下方的 mermaid.live 工具查證**仍保留**：它記錄的是工具事實（pako fragment 不上伺服器、可自架、官方站辨識），與本 vault 用不用它無關，日後評估同類線上編輯器仍可回查。

**mermaid.live 可用性與限制（2026-07-17 deep-research 回存：5 搜尋角度、7 主張對抗查證——6 確認（含 1 條中信心）、1 條否決）**

- **可正常使用（高信心，官方 repo＋官網交叉確認）**：mermaid-js 官方團隊維護的 Live Editor，開源 **MIT**、**免費**、基本使用**免註冊登入**；官網 mermaid.js.org 首頁「Open Editor」直連，issue tracker 活躍至 2026-05。
- **隱私＝這條做法的關鍵利多（高信心，官方原始碼 `serde.ts`＋維護者 discussion 確認）**：pako 把整張圖壓縮後編進 URL 的 **fragment（`#` 之後）**，依 HTTP 規範 **fragment 不送伺服器**、圖在瀏覽器本地渲染——貼 `view#pako:`／`edit#pako:` 連結時**圖內容不落任何遠端伺服器**，含專案內部資訊的架構圖可安心分享。**唯一外洩例外**：主動選「存成 GitHub gist」會落到 GitHub 基礎設施，敏感內容勿用此選項。**已被取代（2026-12-24）**：外洩途徑不只一個，[官方隱私說明](https://github.com/mermaid-js/mermaid-live-editor/blob/develop/src/lib/components/Privacy.svelte)寫明 PNG／SVG／Kroki 外部連結、「Save to Mermaid Chart」與「Repair with AI」等都會把圖送給第三方，含內部資訊的圖都不要用；gist 在現行主選單則只有「Open from Gist」（載入），沒看到存成 gist 的選項（讀官方原始碼，未實際抓封包）。
- **主要限制＝URL 長度（中信心，官方 issue mermaid-live-editor [#52](https://github.com/mermaid-js/mermaid-live-editor/issues/52)／[#439](https://github.com/mermaid-js/mermaid-live-editor/issues/439)／[#1176](https://github.com/mermaid-js/mermaid-live-editor/issues/1176) 承認（#1176 原為 mermaid-js/mermaid#1348，2023-03 轉移至 live-editor repo；舊 URL 仍可轉址。注意 live-editor 自身的 #1348 是 renovate 相依升版 PR，與此無關、勿引用——2026-10-13 複核修正，GitHub issue 原頁一手）；長度數字部分為單一 blog，取保守值）**：整張圖編進 URL，**複雜大圖產生超長連結而失效**，實務安全門檻約 **2000 字元**（瓶頸多在中途 CDN/proxy 或聊天平台截斷，非瀏覽器本身——現代瀏覽器可承受 32K–64K+）。超限時改用 `mermaid` fenced code block 貼進 Obsidian／GitHub 原生渲染。
- **可離線／自架（高信心）**：官方 Docker 映像 `ghcr.io/mermaid-js/mermaid-live-editor`，本質純靜態 SPA，核心作圖與渲染 100% client-side（PNG/SVG 匯出預設打 mermaid.ink，~~可用 `MERMAID_RENDERER_URL` 改指自架 renderer~~ **已被取代（2026-10-13）**：`MERMAID_RENDERER_URL` 是 Dockerfile 的 build argument，由 Vite `import.meta.env` 在 `pnpm build` 時烤進 bundle；官方發布的 ghcr.io 映像以預設值建置、`docker run -e` 無法覆寫，要改指自架 renderer 須自行 `docker build --build-arg MERMAID_RENDERER_URL=…`。設空字串可停用 Actions 下的 PNG/SVG 連結。依據[官方 README「Docker」節](https://github.com/mermaid-js/mermaid-live-editor#docker)與 Dockerfile `ARG` 宣告，三份一手來源交叉一致、未實際 docker run 驗證）。「匯出打 mermaid.ink」只指在外部服務開啟的圖片連結，以及選單「Markdown Image」複製出的圖片網址；選單裡下載 PNG／SVG 與複製圖片是[在瀏覽器內產生](https://github.com/mermaid-js/mermaid-live-editor/blob/develop/src/lib/util/export.ts)，不經外部服務（官方原始碼一手，未抓封包）。
- **免費／付費界線（高信心）**：即時協作與版本歷史屬付費 **Mermaid Chart**（同團隊 SaaS），不在免費 Live Editor；免費作圖＋pako 分享已足本 vault 用途。
- **⚠️ 認站（高信心）**：官方唯一為 **mermaid.live**（對應 repo `mermaid-js/mermaid-live-editor`）；`mermaidonline.org`、`mermaideditor.com` 等為**非官方第三方 clone**，其隱私政策不適用官方站。`mermaid.ai` 則是官方的：付費服務 Mermaid Chart 已改用這個網域，舊的 [mermaidchart.com/pricing](https://www.mermaidchart.com/pricing) 會轉址過去，但它是帳號制服務，不是免登入的 Live Editor。
- **❌ 勿引用（本輪對抗查證否決 1-2）**：「Mermaid 不存在付費層」——核心函式庫確為 MIT 開源，但生態**有**付費 Mermaid Chart，兩者須分清。

把生圖接進 vault/coding agent 的實作層，與 [[第二大腦整合的現成工具與做法]]（obsidian-claude-code-mcp、Quartz Syncer 等）同屬「餵知識給 agent、把產物落回 vault」的管道家族；本頁補足其中「生圖」這條。反方向的載體問題見 [[WSL-剪貼簿貼圖到-Claude-Code]]：本頁處理「怎麼把圖給人看」（呈現載體現行為本地 HTML，mermaid.live 固化做法已於 2026-08-06 撤銷，見上節），該頁處理「怎麼把圖給 agent 看」——WSL2 上手動 `Ctrl+V`／`Alt+V` 貼圖這條路徑會因剪貼簿解碼層只給 `image/bmp` 而無聲斷掉（舊版實測，2.1.332 實測已可直接貼；給檔案路徑不受影響）。

## 五、準確度與 prompt 減錯（生成物一律驗證）

> ⚠️ **準確度警訊（高信心，工具自陳非行銷語）**：靜態分析工具坦承「無法對動態語言產生完美呼叫圖」（code2flow README 列出 function factory、namespace collision、renamed/imported 函式等失敗模式），且**只反映「設計的架構」而非執行期真實行為**（[第三方部落格](https://codex.danielvaughan.com/2026/05/13/codex-cli-architecture-diagrams-mermaid-c4-plantuml-source-code-visualisation/)對 Codex CLI 產圖也列出同樣限制："Diagrams reflect the designed architecture, not necessarily the deployed one"；屬二手，查不到 OpenAI 官方有此聲明）。**AI／靜態生的圖一律當草稿驗證，不當事實。** 此懷疑論與 [[AI-自主工作流的實證檢驗]] 對 benchmark 高估、驗證迴路必要性的收斂主軸同源——生成物需人眼把關。同一「生成物需外部判準」原則在設計領域的並行落地見 [[設計品質的可量化檢測]]（眼動／WCAG／CSS 統計四項外部 evaluator）。

**避免 AI 生圖出錯的 prompt 技法**：

- ✅ **已實證**：用 `#file`／`#selection` 指定範圍、縮小上下文以減錯（@mermaid-chart，本輪唯一經對抗查證的減錯手法）。
- ⚠️ **低強度（blog 級、未經本輪查證，當經驗法則）**：明確鎖定 diagram type 再描述內容（`Output ONLY valid Mermaid code, no explanation. Create a [type] for [desc]`）；要求 `use modern Mermaid syntax`（避免 LLM 吐舊訓練資料的 legacy 語法）；節點多時先讓 AI 列元件清單、再連線，分段生成。
- **用指令驗語法，比只靠提示詞可靠**：Mermaid 13（2026-12-16 發布）的主套件內建 CLI，`npx mermaid render <檔> --format svg` 遇到語法錯誤會以 exit code 1 結束，可放進 agent 迴圈或 CI 自動重試（[官方文件](https://github.com/mermaid-js/mermaid/blob/develop/packages/docs/config/mermaidCLI.md)一手、未實測）。它只擋語法錯，擋不了「圖與程式不符」；各平台用的 Mermaid 版本也不同，通過 v13 檢查不代表在 Obsidian 或 GitHub 上一定能顯示。

## 六、勿引用（本輪對抗查證否決，各 0-3）

- ❌ **D2 以「原生 GitHub 渲染」為賣點** — D2 在 GitHub 無原生渲染。
- ❌ **CodeSee 自動生可編輯的 repo 結構圖並整合進 PR review** — 否決。

## 尚待釐清

1. 避免 AI 生圖出錯的具體 prompt 技法缺乏實證來源（僅 #file/#selection 一項確認）。
2. 逆向生圖工具在大型/多語言 monorepo 的實際準確率與 token 成本無獨立 benchmark（各工具僅自陳限制）。**⚠️ 2026-08-10 部分補上**：call graph 這一段已有第三方量化實證，見 [[不讀碼時該看哪些圖]]——ICSE 2020 對 31 個 Java 程式實測靜態 call graph 中位 recall 僅 0.884，ISSTA 2024 在 1000 個 Android app 上測 13 個工具平均漏 61%，且漏因主要是 native 配置與框架/JVM 主動發起、程式中無對應 call site 的呼叫（非反射），換工具補不上。這把上方「無法對動態語言產生完美呼叫圖」的**工具自陳**升級為獨立量測。**仍未解**：token 成本、多語言 monorepo 情境，以及本節談的 LLM 生圖路線（swark／oh-my-mermaid 等）本身仍無任何獨立準確率評測——上述兩篇測的是傳統靜態分析，不是 LLM 生圖。**已被取代（2026-12-24）**：LLM 生圖這條路線已有[獨立評測](https://arxiv.org/html/2603.21178v1)，以 340 個開源 repo 的人工原圖為對照，人工評分時各做法的準確度「完全符合」都不到兩成（通用 agent Claude Code 為 0%，專用 agent ArchView 為 18.2%），主要毛病是畫成程式碼層級而不是架構層級，所以驗圖時先看抽象層級對不對。強度有限：單一 preprint，人工評分只抽 22 個 repo，用的是 Claude 3.5 Sonnet 等舊模型且只餵 repo 摘要，不能外推到現在的 coding agent；swark、oh-my-mermaid 等具體工具的準確率與 token 成本仍沒有找到評測。
3. 把 AI 生圖固化進 vault 日常（自動為 wiki 概念頁生關係圖並串既有 Mermaid 原生渲染）**無現成方案，需自建**。
4. 「業務流程文字轉圖」相較 codebase 逆向生圖**缺乏專屬工具**——多數工具聚焦程式碼。**已被取代（2026-12-24）**：已有專屬工具，但輸出 BPMN 而非 Mermaid，例如 Camunda 的 [BPMN Copilot](https://docs.camunda.io/docs/components/early-access/alpha/bpmn-copilot/) 可依文字描述或既有流程文件產生 BPMN 流程圖；它只在 Camunda Hub 內使用，屬 alpha 功能、需先開啟（官方文件一手，屬廠商自陳，沒有準確率數字）。
5. mermaid.live 超長 pako 連結的**實務可靠字元上限、與圖節點數的大致換算**未有定論（2000 字元為保守值，真正瓶頸常在中途 CDN/proxy 而非瀏覽器）；`view` 與 `edit` 模式除唯讀／可編輯外的行為差異亦未實測。

## 關聯

- [[架構圖框架採用現況與-AI-時代轉向]] — 補上本頁「無獨立 benchmark」缺口的另一半：ArchAgent（arXiv 2601.13007）在 8 個 1k–22k 檔的 production 專案上做**架構恢復**評測，元素層級 F1 0.966 對 DeepWiki 0.860（p=0.0036、30 位資深工程師人工核對）——這是本頁工具類別目前最硬的量化數字，但 ground truth 是「與人寫的架構文件多像」而非執行行為，且論文無 Limitations 章節。該頁另記本頁選型直接相關的生態變動：C4 專用工具鏈 structurizr cli／java／lite 已於 2026-02-01 全數封存，而 C4 語法反被 Mermaid 吸收（仍標 experimental、跑 legacy renderer——已被取代（2026-11-30）：官方文件自 [2026-10-30](https://github.com/mermaid-js/mermaid/commit/0e805c70) 起不再標 experimental，但該改動是統一 beta 標示，不是宣告 C4 語法已穩定；legacy 部分大致仍成立，[邊線](https://github.com/mermaid-js/mermaid/pull/7883)與[佈局](https://github.com/mermaid-js/mermaid/pull/8042)遷移 PR 仍未合併——**已被取代（2026-12-24）**：兩個 PR 已於 2026-12-11 關閉、不會合併，因為 Mermaid 13 [整個重寫](https://github.com/mermaid-js/mermaid/releases/tag/mermaid%4013.0.0)，C4 改用自己的關係線路由，但[仍依敘述順序排格子、不支援自動佈局](https://github.com/mermaid-js/mermaid/pull/8042)；受 Structurizr 啟發的 `c4-beta` 語法則[已隨 v13 發布](https://github.com/mermaid-js/mermaid/pull/7843)。依據為 PR 作者的關閉說明與 v13 套件內容，未實測）。
- [[不讀碼時該看哪些圖]] — 本頁的**選層對照**：本頁答「用什麼工具生圖、產出什麼語法」，該頁答「該生哪一層、哪一層根本不該生」。兩者在準確度上收斂到同一結論但強度不同——本頁是工具自陳的警訊，該頁補上第三方量化實證，並據此把「自動產的呼叫圖」降級為只能探索、不能當依據。該頁另給出本頁沒有的落地面：從 DB metadata（而非原始碼）反向產 ER 圖這條不受靜態分析限制的路線，以及 `tbls doc` → CI `tbls diff` 的防過期循環。

## 時效提醒

AI coding-agent 生圖生態變動極快（swark、oh-my-mermaid、walkthrough 皆 2024–2025 新興 repo/skill），功能與 star 數會快速變動；swark「零成本」僅在 Copilot 免費額度內成立（該工具已停更，見第一節）。逆向工具與 Obsidian 外掛的功能宣稱多為各自 repo README（primary 但屬自陳），適合「工具有什麼功能」、非獨立效能背書。mermaid.live 的授權（MIT）與架構（pako fragment 不上伺服器、靜態 SPA）屬穩定事實，但免費／付費界線與 issue 數屬可能隨版本變動的浮動事實，確切以官方為準。
