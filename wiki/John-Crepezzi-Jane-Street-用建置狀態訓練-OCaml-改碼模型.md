---
title: John Crepezzi Jane Street 用建置狀態訓練 OCaml 改碼模型
description: 公開模型不擅長 OCaml 時的自訓路線：先定「提示到 diff」的任務，用工作站快照造資料、以建置結果當獎勵與 eval，再用 sidecar 服務三種編輯器
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/0ML7ZLMdcl4-building-ai-powered-developer-tools-at-jane
published: 2025-03-28
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - model-training
  - dev-environment
---

# John Crepezzi Jane Street 用建置狀態訓練 OCaml 改碼模型

公司的語言、建置系統、版控與編輯器都和外界不同時，現成的 AI 寫碼工具接不上。Jane Street AI Assistance 團隊的 John Crepezzi（之前長年在 GitHub）在 [[AI-Engineer-Crepezzi-AI-Developer-Tools-at-Jane-Street]] 說明他們怎麼自己訓練模型、自己做編輯器整合。這是 AI Engineer Summit 2025（2025-02-19 至 02-22）約 16 分鐘的演講，影片 2025-03-28 上架；內容是當時的做法與當時模型的能力。

值得帶走的是資料與檢查的設計：先定任務，訓練樣本的形狀要和實際提問一致；用工作站快照的建置狀態造樣本；同一套建置與測試服務既當獎勵也當 eval。演講沒有公布任何成效數字。

## 現成工具為什麼不合用

Jane Street 大部分開發都用 OCaml：網頁應用用 `js_of_ocaml` 編成 JavaScript，FPGA 用 Hardcaml，編輯器外掛用 VCaml（Crepezzi 說它是轉譯成 Vimscript，閱讀頁的編輯補充更正為透過 RPC 的 Neovim 綁定）。他列出三個障礙（[2:06 起](https://www.youtube.com/watch?v=0ML7ZLMdcl4&t=126s)）：

- **模型不擅長 OCaml**：訓練資料太少。他猜公司內部的 OCaml 程式碼可能比外界全部加起來還多；這是估計，不是量測。
- **基礎設施全是自家的**：自建的建置系統與分散式建置環境、自建的 code review 系統 Iron、放在 Mercurial 的巨型 monorepo；他上次統計時 67% 的人用 Emacs（[3:02](https://www.youtube.com/watch?v=0ML7ZLMdcl4&t=182s)）。
- **想做的事跨系統**：解 merge conflict、寫 feature 描述、挑 reviewer，都不只是在編輯器裡產生程式碼。

## 先定任務，再談訓練

他承認訓練模型很貴、很花時間、出錯的方式很多。讓團隊願意試的是 Meta 的 CodeCompose 論文：Hack 和 OCaml 一樣主要只在一家公司內使用。投影片引用的數字是 Hack 的 exact match 從公開模型的 14.2% 升到微調後的 57.7%（4.1×）；閱讀頁的編輯補充提醒，那是程式碼補全任務，不是 Jane Street 後來做的任務。

最初的想法是拿現成模型看過內部程式碼，就得到懂自家函式庫的模型，結果行不通（[4:56](https://www.youtube.com/watch?v=0ML7ZLMdcl4&t=296s)）。他的結論是訓練樣本的形狀要和實際要問模型的問題一樣，所以先定目標：使用者在編輯器裡描述想要的改動，模型提出可能跨多檔的 diff（例如同時改測試檔、`.ml` 與 `.mli`）。diff 要能乾淨套用、套用後很可能通過型別檢查，規模以 100 行以內為目標。閱讀頁註明 100 行是設計目標，不是量出來的能力上限。

## 訓練資料從哪裡來

每筆樣本要有三樣：模型當時看得到的 context、像人會打的 prompt、完成它的 diff。[6:08 起](https://www.youtube.com/watch?v=0ML7ZLMdcl4&t=368s) 他逐一檢查手上的紀錄：

| 來源 | 有什麼 | 為什麼不能直接用 |
|---|---|---|
| Iron 的 feature（相當於 PR） | 人寫的描述加 diff | 描述比編輯器裡的一句話長得多；一個 feature 常有 500–1,000 行，要先自動拆小 |
| Commit | 較小的檢查點 | 訊息沒有資訊（他秀出自己的 `Summary Z`），只是拿來回復的存檔點，一筆裡混著多個改動 |
| 工作站快照 | 開發過程中的程式碼加建置狀態 | 沒有 prompt，要另外補 |

最後採用的是快照（[8:19](https://www.youtube.com/watch?v=0ML7ZLMdcl4&t=499s)）：整天對開發者工作站拍快照（他舉的頻率是大約每 20 秒一次），連同當下的建置狀態與錯誤一起存。綠 → 紅 → 綠通常對應一次獨立的改動；紅 → 綠則是修好一個型別或編譯錯誤，把紅燈時的錯誤訊息配上回到綠燈的 diff，就是教模型從錯誤復原的樣本。閱讀頁提醒這個轉換是經驗法則，不能證明改動真的獨立。prompt 由 LLM 補：先寫一份極詳細的改動描述，再一路刪短到像人會打的長度。

## 可執行的檢查當獎勵，也當 eval

監督式資料之後是強化學習，要把「好程式碼」變成做得出來的檢查（[9:34](https://www.youtube.com/watch?v=0ML7ZLMdcl4&t=574s)），強度依序增加：

1. 能通過 OCaml parser。
2. 套到基準 revision 後通過型別檢查。
3. 能編譯並通過測試。

為此他們建了 Code Evaluation Service（CES）（[10:43](https://www.youtube.com/watch?v=0ML7ZLMdcl4&t=643s)）：先在某個 revision 預熱一個綠燈的建置，worker 整天接模型產生的 diff、套上去、看建置變紅還是維持綠，把結果或錯誤回報給 reward function。他說持續跑了幾個月，才把模型對齊到寫得出能編譯、能過測試的程式碼。把一部分強化學習資料留著不訓練，同一套服務就是 eval。

拿建置結果當標準時，要另外擋住繞過檢查的改法。他 2026-10 在[公司的 podcast](https://signalsandthreads.com/the-changing-craft-of-programming/) 說，他們做評估時看到模型遇到不會解的警告（警告視為錯誤），就直接把警告關掉來過關；沒有給發生率，也沒說與 CES 訓練有關。

## 說「明天再做」的 review 模型

另一個實驗是訓練模型替人做第一輪 code review。團隊花了幾個月，送進第一份程式碼，模型轉了一會兒，回的話大意是 "I'll do it tomorrow."（[12:06](https://www.youtube.com/watch?v=0ML7ZLMdcl4&t=726s)）。訓練資料來自人，而人常這樣回。他拿這件事說明 eval 要有意義，才能在燒掉更多時間與錢之前發現模型走偏。到 2026-10，公司內有多套 LLM code review 並存，他說看不出哪種最好，想做一層可插拔的介面讓大家帶自己的來比較（[同一集 podcast](https://signalsandthreads.com/the-changing-craft-of-programming/)）。

## AIDE：三種編輯器共用一個 sidecar

模型還要在 Neovim、VS Code、Emacs 裡用得上。團隊的三個要求是共用邏輯只寫一次、模型與提示策略可以替換、能收集實際使用的指標（延遲、diff 能不能套用）。做出來的 AIDE 是跑在開發者機器上的 sidecar（[13:33](https://www.youtube.com/watch?v=0ML7ZLMdcl4&t=813s)）：組 prompt、組 context、讀建置狀態都在這裡，各編輯器只寫一層薄的介面。

| 編輯器 | 介面 |
|---|---|
| VS Code | 視覺化側欄，送出請求後拿到可能跨多檔的 diff |
| Emacs | 一個 Markdown buffer，照平常方式移動與複製文字，用按鍵套用或還原 diff |

放成 sidecar 的好處是更新時重啟 AIDE 就好，不必等每個人重開編輯器。同一個邊界也能做 A/B 測試：把公司 50% 的人導到一個模型、50% 導到另一個，比較接受率（[15:27](https://www.youtube.com/watch?v=0ML7ZLMdcl4&t=927s)）。公司其他團隊可以經由 AIDE 加上領域專用的工具，所有支援的編輯器同時可用。結尾提到的後續方向有編輯器內的 RAG、大規模多 agent 工作流、更常使用推理模型。

2026-10 的架構已把提示迴圈和執行位置分開：中央 orchestrator 收下所有 prompt，再把工作分派到連上的主機（大致是全公司的開發者機器加一批 build box），所以在 Slack 下的需求會送回自己的開發機執行（[podcast](https://signalsandthreads.com/the-changing-craft-of-programming/)，自述，無成效數字）。

## 強度與限制

- 講者介紹的是公司內部工具，沒有對外販售；也沒有公布任何成效數字：模型的通過率、接受率、延遲都沒給。
- A/B 測試是「架構做得到」的例子，沒有報告結果。67% 是他口述的上次統計。
- 「內部 OCaml 比外界加起來多」是猜測，勿引用為事實；review 模型的回話是他憑記憶轉述。
- CodeCompose 的數字出自投影片引用的論文，任務不同，不能當成 Jane Street 的成果。
- 2025 年初的演講，以下類別可能已過時：公開模型對冷門語言的能力、「編輯器裡提示換 100 行內 diff」這種產品形態、自訓相對於直接用公開模型的成本效益。
- 2026-12-24 查到的現況，出自同一位講者 2026-10-16 的[公司 podcast](https://signalsandthreads.com/the-changing-craft-of-programming/)：產品形態已擴到代理式寫碼工具 AIDE CLI（他比作 Claude Code 或 Codex CLI），公司也同時使用這兩個外部工具；約 45% 的已釋出 feature 由非同步 LLM 流程起頭（口述概數，不是 AI 寫的比例）。主持人仍說模型最不熟 OCaml 與自家的 Bonsai。那一集沒有提到自訓的改碼模型是否還在用。

[[Krishna-Prasad-Srinivasan-從零訓練印度語文件-OCR-模型]] 是另一個低資源領域的同一套順序：先監督式訓練，再用可機器驗證的獎勵做強化學習，可以互相印證。[[Brian-Douglas-把糾正存成團隊-review-資料]] 主張先把團隊的 review 糾正寫成 skill 驗證、不夠再微調，Jane Street 的 review 模型是直接拿人的回覆去訓練會學到什麼的反例。跨場對照見 [[AI-Engineer-演講精華-團隊實務與開發工具]]。
