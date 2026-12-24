---
title: Jediah Katz 模型吃掉寫碼技巧後 harness 還剩什麼
description: 模型學會探索程式庫與跑測試後，Cursor 刪掉寫碼專用護欄；Grok Bot 又為新任務加回護欄，runtime、權限與成本仍由 harness 負責
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/7Y4sbZgBdnc-is-agent-harness-dead
published: 2026-10-20
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - agent-framework
---

# Jediah Katz 模型吃掉寫碼技巧後 harness 還剩什麼

模型已經會自己探索 repo、改檔、跑測試，包在外面的 harness 還有什麼用？Jediah Katz 在 [[AI-Engineer-Katz-Is-the-Agent-Harness-Dead]] 把答案拆成兩半：讓模型「更會寫碼」的那部分正在被刪掉；開出新任務、保存狀態、限制權限、控制成本的部分留下。他 2025 年初加入 Cursor，自稱是 agent harness 上年資最長的工程師，後來隨 Cursor 被 SpaceX 收購而轉任（[0:12](https://www.youtube.com/watch?v=7Y4sbZgBdnc&t=12s)）。這是約 18 分鐘的短講。

## harness 的兩層

[1:40 起](https://www.youtube.com/watch?v=7Y4sbZgBdnc&t=100s)，他把 harness 分成兩層。**Runtime** 管 agent loop 在哪裡跑、狀態怎麼存、中斷後怎麼接續，是地基，做法接近傳統軟體工程。**Context 與 orchestration** 管何時呼叫哪個模型、模型看到什麼，包含 prompt、工具、memory、compaction 與各種行為介入；他形容這層是 "the Wild West"，多數人說 harness 時指的也是這層。「harness 已死」的爭論幾乎都在講第二層。

## 被模型吃掉的部分

年初 Cursor 用一套長時間、多模型、跨多台機器的 harness 從零做出瀏覽器，他稱為 peak harness；這套東西很貴，為了做出 demo 還讓 Cursor 掛掉一兩次（[2:59](https://www.youtube.com/watch?v=7Y4sbZgBdnc&t=179s)）。幾個月後風向反轉，Cursor 自己也刪了兩類東西（[4:00](https://www.youtube.com/watch?v=7Y4sbZgBdnc&t=240s)）：專門把 edit 套進檔案的小模型（當時前沿模型改檔不可靠），以及教模型怎麼探索 codebase、怎麼檢查自己工作的寫碼專用指示。

他舉兩項研究當證據（[4:43 起](https://www.youtube.com/watch?v=7Y4sbZgBdnc&t=283s)）：

| 研究 | 講者口述 | 投影片圖說補的內容 |
|---|---|---|
| UC Berkeley | 七個前沿模型配多個 harness（含 Pi、Codex、Claude Code），較新的模型在 SWE-bench Lite 上不因 harness 而有顯著分數差異 | Claude Fable 5 在三個 harness 上得分 96.7% 到 97.8% |
| Apple 與 EPFL | 專用的 MLE harness 在 MLE-bench 上沒有帶來大差異 | 同模型、同時間預算下，專用 harness 對極簡 harness 沒有優勢 |

他的結論（[5:43](https://www.youtube.com/watch?v=7Y4sbZgBdnc&t=343s)）："A fancy harness in this day and age no longer adds coding intelligence." 探索 codebase、長時間持續做一件事、跑測試檢查，這些原本由 harness 教的動作，模型已經內建。

## 資料飛輪：harness 讓自己的技巧過時

[6:20](https://www.youtube.com/watch?v=7Y4sbZgBdnc&t=380s) 他提出 data flywheel 解釋為什麼會這樣：

1. harness 讓更難的寫碼任務做得到。
2. 更多使用者用 agent 做這些任務，更多寫碼資料流向模型實驗室。
3. 模型學會這些技巧。
4. harness 刪掉當初讓任務可行的鷹架，再去開下一個更難的任務（[9:59](https://www.youtube.com/watch?v=7Y4sbZgBdnc&t=599s)）。

照這個模型，刪除代表飛輪轉完一圈，產品外圍並沒有因此失去價值。

## Grok Bot 把護欄加回來

Grok Bot 的 harness 由長壽的 coordinator bot 面對使用者、擁有策略，再把工作派給一群 worker agent；他的比喻是律師與 paralegal（[8:12](https://www.youtube.com/watch?v=7Y4sbZgBdnc&t=492s)）。在 Cursor 一路刪 prompt 與護欄的他，在這裡反過來（[8:32](https://www.youtube.com/watch?v=7Y4sbZgBdnc&t=512s)）："in Grokbot, we've actually found ourselves putting back a lot of these things, adding new prompting, adding new guardrails."

理由是新任務裡有模型還沒做好的行為（[9:02](https://www.youtube.com/watch?v=7Y4sbZgBdnc&t=542s)）：

- 做簡報、訂行程這類網站流程。
- 回報進度但不淹沒使用者。
- 寄信給同事這類動作何時直接做、何時先問。
- 逐漸記住這個人的工作方式。

他說這些對重度使用 coding agent 的人都不新，差別是通用同事每天都會遇到。

另一個例子是軟體工廠（[10:53](https://www.youtube.com/watch?v=7Y4sbZgBdnc&t=653s)）：頻道裡有人回報 bug，automation 自動 triage，啟動 cloud agent 修，agent 附修前修後的影片，merge 並開始部署後再由另一個 agent 監看正式環境。他把串起這些 agent 的外層叫 meta-harness，並說這個願景 "far from a solved vision"。

## 模型吸收不了的三件事

[12:16 起](https://www.youtube.com/watch?v=7Y4sbZgBdnc&t=736s)：

| 項目 | 理由 | 原文例子 |
|---|---|---|
| 基礎設施與 runtime | 任務從幾分鐘拉長到幾小時、幾天，筆電會睡 | 要當自主同事就得在雲端跑 |
| 信任與安全 | 只給 Bash 加一個裝滿 API key 的檔案也能解寫碼題，但沒有人該這樣上線 | 權限縮到特定 agent 與特定人；防災難性動作與 "ten thousand dollar API fee" |
| 效率 | 前述兩項研究的分數相近，每個任務的成本卻差很多 | 他過去一個月在調 Grok Bot 的 cache hit rate、token 效率與 model mix |

## 讓護欄好加也好刪

他預期產品需求會再次跑在模型前面，harness 會先變亂再變乾淨（[14:18](https://www.youtube.com/watch?v=7Y4sbZgBdnc&t=858s)）。對策有三個：

- **少暴露內部運作**：依 Hyrum's Law，露出來的東西都會有人依賴。代價是使用者比較看不到 agent 在做什麼。
- **設計 primitive**（[15:18](https://www.youtube.com/watch?v=7Y4sbZgBdnc&t=918s)）：例子是 `subscriptions`。有人在 Slack 貼文、PR 的 CI 變紅、到了某個時間，agent 都用同一個工具訂閱事件，不必每種來源各做一套整合。
- **shim 集中登記**（[16:18](https://www.youtube.com/watch?v=7Y4sbZgBdnc&t=978s)）：shim 是補模型壞行為的確定性護欄，例如 Grok Bot 太久沒回應就提醒它 "Hey, user's waiting on you."。每個 shim 每次觸發都記 log，一個 bot 盯著 dashboard，哪個 shim 不再觸發就開 PR 提議刪掉。

收尾兩個預測（[16:58](https://www.youtube.com/watch?v=7Y4sbZgBdnc&t=1018s)）：harness 的組成單位從 LLM call 變成 agent；六個月內 90% 的 agent 工作不在筆電上跑。

## 強度與限制

- **利益關係**：講者在介紹自家的 Grok Bot，並以前雇主 Cursor 的經驗為主要例子。
- **兩項研究請改引原文**：閱讀頁註明材料沒有附論文，96.7% 到 97.8% 與「同模型同時間預算」也只出現在投影片圖說，逐字稿沒有唸出。本頁找到的對應原文如下。
  - 第一項的數字與 [HarnessTax](https://arena.ai/blog/coding-agents-harness-tax/) 相符，可改引原文：成功率平均只差 ±2%（SWE-bench Lite）與約 ±5%（Terminal-Bench 2.0），Claude Code 在 SWE-bench Lite 的成本卻約為 Pi 的 2 倍（幾個模型平均）。每個 benchmark 只抽 30 題，作者提醒模型可能在訓練時看過題目（研究作者的部落格文章，未同儕審查）。
  - 第二項是 [arXiv 2609.40303](https://arxiv.org/html/2609.40303v1)，成本方向相反：以 GLM 5.2 跑時，極簡 harness 因單一 session 每輪重送全部 context，推估每次執行 12.12 美元，約為多執行緒 harness AiScientist 的 6.2 倍。長任務把 harness 砍到最簡不一定省 token 費（單一 preprint，費用是推估值，且總成本仍以硬體為主）。
- **「harness 不影響分數」的範圍**：[一份 SWE-bench 稽核](https://arxiv.org/abs/2609.17394)看到同一模型換 scaffold，分數最多差 29.8 個百分點，因此不宜推到所有模型與 harness（單一 preprint 的觀察性資料，不能認定因果，只核對摘要）。
- **Grok Bot 的效率成果沒有量測方法**：他口述 "bring down the cost and the speed of Grokbot significantly for users without any hit to quality"，沒給數字；閱讀頁正文也寫沒有數字與評估方法，並指出這句措辭無法確定速度是變快還是變慢。Slide chapters 的圖說另寫回覆時間中位數降 65%、第 90 百分位降 72%，有效使用量平均多 10%、部分重度使用者多 35%。這四個數字只見於圖說，**勿當量測結果引用**。
- **勿引用**：逐字稿把瀏覽器專案的 harness 聽寫成 "Grind swarm"，閱讀頁沒有採用這個名稱。
- **預測**：「六個月內 90% 不在筆電上跑」是他的預測，沒有資料。資料飛輪是解釋模型，他沒有說明使用資料實際如何進入訓練。

同一方向的量測見 [[Philipp-Schmid-刪掉九成-harness-反而更好]]：該頁的投影片數據顯示純 Bash 是四套 harness 裡最貴、cache hit 最低的，和 Katz 說 harness 之間每個任務成本差很多是同一方向。產品介面的對應例子見 [[Ishaan-Dey-模型變強後重新檢查產品限制]]，那場談為弱模型設的指令佇列會擋住強模型。Grok Bot 的資格、額度限制與接既有 coding agent 的方式見 [[Grok-Bot-與-OpenBot-搭配既有-coding-agent]]。跨場對照見 [[AI-Engineer-演講精華-模型變強後的-harness-與提示]]。
