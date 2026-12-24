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

重點：

- **生成的圖一律當草稿驗證**。語法多半正確，錯在內容；架構圖最常見的毛病是畫成程式碼層級，評測數字見第五節。
- **本 vault 已於 2026-08-06 停用 Mermaid**，現行呈現載體為本地 HTML（見第四節）。Mermaid 的生態收斂事實不受影響。

> 證據來自 2026-07-16 的 deep-research（23 條主張確認、2 條否決），每條主張就地標**證據強度**；被否決主張列於「六、勿引用」節。

## 一、逆向掃 codebase 生架構圖（理解程式專案）

兩條成熟路線並存，皆高信心（工具官方 repo/docs 逐字確認）：

**A. 靜態分析 CLI（無 AI、決定性）**

- `code2flow`：生**呼叫圖**（call graph）。
- `Madge`：JS/TS **依賴圖**，可偵測循環依賴。
- `dependency-cruiser`：依賴圖，可在 CI 用 `severity:error`＋非零 exit code **強制依賴規則**（守門違規依賴）。

**B. LLM coding-agent 整合（幾乎全數輸出 Mermaid）**

- `swark`（VS Code 擴充）：走 GitHub Copilot LLM 生 Mermaid 架構圖，**不建議再採用**。它自 2025-03 起沒有新版，仍相依舊的 `github.copilot` 擴充，而 VS Code 已[把該擴充的功能併入 Copilot Chat 並宣布淘汰](https://code.visualstudio.com/blogs/2025/11/04/openSourceAIEditorSecondMilestone)；多位使用者回報安裝後因相依擴充被停用而無法使用，[issue #35](https://github.com/swark-io/swark/issues/35) 仍開著、沒有維護者回應（停更與相依為 repo 一手；無法使用屬使用者回報，未實測）。
- `oh-my-mermaid`、`walkthrough` skill（皆 Claude Code）：前者生多視角 Mermaid，後者生可點擊的 HTML＋Mermaid 走查。
- `@mermaid-chart`（VS Code 的 GitHub Copilot participant）：對 `#file`／`#selection` 指定的範圍生圖。

## 二、產出語法選型：Mermaid 是預設贏家

文件、GitHub 與 code review 用 Mermaid：學習曲線低、AI 支援最好、原生渲染面最廣（高信心，比較表逐字）。需要精確控制的複雜 UML 才用 PlantUML，非技術成員協作用 Draw.io。

## 三、Obsidian 端（知識筆記視覺化）

- **Mermaid 免外掛**，但 Obsidian 自 [1.15](https://obsidian.md/changelog/2026-11-02-desktop-v1.15.0/) 起改用自家的 Pele 函式庫畫 mermaid 區塊。同一段碼的排版、連線與支援範圍會和 GitHub 不同，所以圖要在實際發佈的平台上驗看（[Pele 官方相容性說明](https://pele.run/compatibility)一手、未實測）。
- 想擺脫手寫語法可用 `obsidian-mermaid-flow`（拖拉編輯、自動寫回 Mermaid code）；它的 AI 生圖不能借用已登入的 coding agent CLI，要有 API key 或跑本機模型（[原始碼](https://github.com/THANSHEER/obsidian-mermaid-flow/blob/HEAD/src/ai/types.ts)與 README 一致，未實測）。

## 四、本 vault 的做法：已停用 Mermaid，改用本地 HTML

⚠️ **使用者於 2026-08-06 表態往後不再使用 Mermaid**——含 mermaid 語法、` ```mermaid ` fenced block 與 mermaid.live 連結，已寫入全域規則。現行做法是寫成可獨立開啟的本地 HTML，或在文字足夠表達時直接用箭頭／縮排清單呈現。

### 已退場的舊做法

以下保留供理解當初為何成立，不再執行：

- **5 步 SOP**（中等信心，來自單一 tutorial repo，非實證研究）：Clarify（釐清範圍）→ Select（選工具與圖型）→ Generate（生 diagram-as-code）→ Present（呈現）→ Iterate（迭代修正）。退場的是後兩步的 Mermaid 呈現方式。
- **三條產圖管道**，對應開頭三用途：掃 codebase 用 `oh-my-mermaid` 或 `walkthrough` skill；把 SOP／決策邏輯文字丟 AI 產 flowchart、sequence 或 state 圖；筆記概念圖用 `obsidian-mermaid-flow`。產物都是貼進 Obsidian 的 Mermaid，停用後不再適用。其中用 `Madge`／`dependency-cruiser` 釐清依賴、掛 CI 守門不靠 Mermaid，仍可用。
- **用 mermaid.live 連結討論草圖**：圖定稿前貼 `mermaid.live/view#pako:…`，對方點開即見渲染，無需伺服器儲存、本機 render 或匯出圖片，定稿後才落地成 `mermaid` fenced code block。這是本 vault 的實踐約定，非查證主張。

### mermaid.live 的隱私與限制（2026-07-17 查證）

這些是工具事實，與本 vault 用不用它無關，日後評估同類線上編輯器仍可回查。

- **貼連結本身不外洩圖內容**（高信心，官方原始碼 `serde.ts`＋維護者 discussion 確認）：pako 把整張圖壓縮後編進 URL 的 **fragment（`#` 之後）**，依 HTTP 規範 **fragment 不送伺服器**，圖在瀏覽器本地渲染。選單裡下載 PNG／SVG 與複製圖片也是[在瀏覽器內產生](https://github.com/mermaid-js/mermaid-live-editor/blob/develop/src/lib/util/export.ts)，不經外部服務（讀官方原始碼，未實際抓封包）。
- **會把圖送給第三方的功能**：[官方隱私說明](https://github.com/mermaid-js/mermaid-live-editor/blob/develop/src/lib/components/Privacy.svelte)寫明 PNG／SVG／Kroki 外部連結、「Save to Mermaid Chart」與「Repair with AI」等都會，含內部資訊的圖都不要用。**已被取代（2026-12-24）**：原寫「唯一外洩例外是存成 GitHub gist」；現行主選單只有「Open from Gist」（載入），沒看到存成 gist 的選項。
- **主要限制是 URL 長度**（中信心，官方 issue mermaid-live-editor [#52](https://github.com/mermaid-js/mermaid-live-editor/issues/52)／[#439](https://github.com/mermaid-js/mermaid-live-editor/issues/439)／[#1176](https://github.com/mermaid-js/mermaid-live-editor/issues/1176) 承認）：複雜大圖產生超長連結而失效，實務安全門檻約 **2000 字元**（長度數字為單一 blog，取保守值）。瓶頸多在中途 CDN/proxy 或聊天平台截斷，非瀏覽器本身，現代瀏覽器可承受 32K–64K+。#1176 是由 mermaid-js/mermaid#1348 轉移而來，live-editor 自身的 #1348 是無關的相依升版 PR，勿引用。
- **⚠️ 認站（高信心）**：官方唯一為 **mermaid.live**（對應 repo `mermaid-js/mermaid-live-editor`）；`mermaidonline.org`、`mermaideditor.com` 等為**非官方第三方 clone**，其隱私政策不適用官方站。`mermaid.ai` 則是官方的：付費服務 Mermaid Chart 已改用這個網域，但它是帳號制服務，不是免登入的 Live Editor。
- **❌ 勿引用（對抗查證否決 1-2）**：「Mermaid 不存在付費層」——核心函式庫確為 MIT 開源，但生態**有**付費 Mermaid Chart，兩者須分清。

### 相關管道

把產物落回 vault 的其他工具（obsidian-claude-code-mcp、Quartz Syncer 等）見 [[第二大腦整合的現成工具與做法]]，本頁補其中「生圖」這條。反方向的問題「怎麼把圖給 agent 看」見 [[WSL-剪貼簿貼圖到-Claude-Code]]。

## 五、準確度與 prompt 減錯（生成物一律驗證）

**AI／靜態生的圖一律當草稿驗證，不當事實。** 依據分三類：

- **靜態呼叫圖會漏邊**。工具自陳「無法對動態語言產生完美呼叫圖」（高信心，code2flow README 列出 function factory、namespace collision、renamed/imported 函式等失敗模式）；第三方在 Java 與 Android 上的實測也支持，漏掉的比例與限定條件見 [[不讀碼時該看哪些圖]] 的「明確不畫」一節。
- **LLM 畫的架構圖語法多半正確，錯在內容，主要毛病是停在程式碼層級**，所以驗圖時先看抽象層級對不對。[arXiv 2603.21178](https://arxiv.org/html/2603.21178v1) 以 340 個開源 repo 的人工原圖為對照，人工評分時各做法的準確度「完全符合」都不到兩成（通用 agent Claude Code 為 0%，專用 agent ArchView 為 18.2%）；層級適當的圖，專用 agent 最好也只有一半。強度 **medium**：單一 preprint，人工評分只抽 22 個 repo，用的是 Claude 3.5 Sonnet、GPT-4o 等舊模型且只餵 repo 摘要，不能外推到現在的 coding agent。
- **圖只反映「設計的架構」而非執行期真實行為**。[第三方部落格](https://codex.danielvaughan.com/2026/05/13/codex-cli-architecture-diagrams-mermaid-c4-plantuml-source-code-visualisation/)對 Codex CLI 產圖也列出同樣限制："Diagrams reflect the designed architecture, not necessarily the deployed one"（二手，查不到 OpenAI 官方有此聲明）。

另有一篇架構恢復評測（ArchAgent）給出 F1 0.966 的高分，但它量的是「與人寫的架構文件多像」，不能拿來主張自動產圖已經可信，數字與限制見 [[架構圖框架採用現況與-AI-時代轉向]] 的 ③ 節。

這與 [[AI-自主工作流的實證檢驗]] 對 benchmark 高估、驗證迴路必要性的結論同源。同一「生成物需外部判準」原則在設計領域的落地見 [[設計品質的可量化檢測]]。

**避免 AI 生圖出錯的 prompt 技法**：

- ✅ **已實證**：用 `#file`／`#selection` 指定範圍、縮小上下文以減錯（@mermaid-chart，本輪唯一經對抗查證的減錯手法）。
- ⚠️ **低強度（blog 級、未經本輪查證，當經驗法則）**：明確鎖定 diagram type 再描述內容（`Output ONLY valid Mermaid code, no explanation. Create a [type] for [desc]`）；要求 `use modern Mermaid syntax`（避免 LLM 吐舊訓練資料的 legacy 語法）；節點多時先讓 AI 列元件清單、再連線，分段生成。
- **用指令驗語法，比只靠提示詞可靠**：Mermaid 13 起主套件內建 CLI，遇到語法錯誤會以 exit code 1 結束，可放進 agent 迴圈或 CI 自動重試（[官方文件](https://github.com/mermaid-js/mermaid/blob/develop/packages/docs/config/mermaidCLI.md)一手、未實測）。它只擋語法錯，擋不了「圖與程式不符」；各平台用的 Mermaid 版本也不同，通過 v13 檢查不代表在 Obsidian 或 GitHub 上一定能顯示。

## 六、勿引用（本輪對抗查證否決，各 0-3）

- ❌ **D2 以「原生 GitHub 渲染」為賣點** — D2 在 GitHub 無原生渲染。
- ❌ **CodeSee 自動生可編輯的 repo 結構圖並整合進 PR review** — 否決。

## 尚待釐清

1. 避免 AI 生圖出錯的具體 prompt 技法缺乏實證來源（僅 #file/#selection 一項確認）。
2. 具體工具（`swark`、`oh-my-mermaid` 等）的準確率、token 成本，以及大型／多語言 monorepo 情境，仍沒有找到獨立評測。靜態呼叫圖與 LLM 生圖兩條路線的整體評測已有，見第五節。
3. 把 AI 生圖固化進 vault 日常（自動為 wiki 概念頁生關係圖並串既有 Mermaid 原生渲染）**無現成方案，需自建**。
4. 「業務流程文字轉圖」相較 codebase 逆向生圖**缺乏專屬工具**——多數工具聚焦程式碼。**已被取代（2026-12-24）**：已有專屬工具，但輸出 BPMN 而非 Mermaid，例如 Camunda 的 [BPMN Copilot](https://docs.camunda.io/docs/components/early-access/alpha/bpmn-copilot/) 可依文字描述或既有流程文件產生 BPMN 流程圖；它只在 Camunda Hub 內使用，屬 alpha 功能、需先開啟（官方文件一手，屬廠商自陳，沒有準確率數字）。
5. mermaid.live 超長 pako 連結的**實務可靠字元上限、與圖節點數的大致換算**未有定論；`view` 與 `edit` 模式除唯讀／可編輯外的行為差異亦未實測。

## 關聯

- [[架構圖框架採用現況與-AI-時代轉向]] — 提供本頁選型直接相關的生態變動：C4 專用工具鏈 Structurizr 的三個舊 repo 已封存並併入單一 repo，C4 語法則被 Mermaid 吸收，舊語法仍不支援自動佈局，新的 `c4-beta` 已隨 Mermaid 13 發布（依據官方 repo，未實測）。
- [[不讀碼時該看哪些圖]] — 本頁的**選層對照**：本頁答「用什麼工具生圖、產出什麼語法」，該頁答「該生哪一層、哪一層根本不該生」。該頁另給出本頁沒有的落地面：從 DB metadata（而非原始碼）反向產 ER 圖這條不受靜態分析限制的路線，以及 `tbls doc` → CI `tbls diff` 的防過期循環。

## 證據限制

逆向工具與 Obsidian 外掛的功能宣稱多為各自 repo README（primary 但屬自陳），適合「工具有什麼功能」、非獨立效能背書。
