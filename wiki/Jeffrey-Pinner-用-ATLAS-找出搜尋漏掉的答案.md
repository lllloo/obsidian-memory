---
title: Jeffrey Pinner 用 ATLAS 找出搜尋漏掉的答案
description: 用電池拆解設備商示範漏列與填錯欄位的差異，並核對投影片和講者口述的搜尋分數落差
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/4P4T9fvAsmA-what-your-ai-doesnt-know-latest-trends
published: 2026-12-11
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - evaluation
  - context-engineering
---

# Jeffrey Pinner 用 ATLAS 找出搜尋漏掉的答案

請找出 2018 年後成立、位於美國以外、製造廢電動車電池拆解設備的公司。[Jeffrey Pinner 展示的第三個關鍵字搜尋結果](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=326s)卻是 Reddit 上討論美國換電服務的帖子。地點剛好相反，換電也沒回答誰製造拆解機。來源見 [[AI-Engineer-Pinner-What-Your-AI-Doesnt-Know]]；原檔落地時漏抓的段落（描述這筆搜尋與第三個結果的開場兩句、Resources 連結）另存於 [[AI-Engineer-Pinner-What-Your-AI-Doesnt-Know-Supplement]]，其中列出 Exa benchmark 文章連結的 [Scout 搜尋評測 harness](https://github.com/exa-labs/benchmarks/blob/master/harness/scout.py)，用來在固定 agent 實作的前提下比較搜尋供應商。

## 先查漏了誰，再查哪一格填錯

[ATLAS 的評分方式](https://exa.ai/blog/atlas-benchmark)可以用一張小表理解。假設標準答案有四家公司，agent 回傳其中三家。有一家成立年份填錯，其餘受評欄位都正確。以下為自擬算例。

| 判定方式 | 答對幾列 | 精確率 | 召回率 | F1 |
|---|---:|---:|---:|---:|
| Discovery，找到正確公司即算 | 3 | 3/3 | 3/4 | 6/7 |
| Row，每個受評欄位都要對 | 2 | 2/3 | 2/4 | 4/7 |

改正年份就能把 Row F1 拉回 6/7。再增加這三家的資料，也補不了第四家公司。前一種錯應追查欄位證據，後一種錯要重看候選清單怎麼產生。文件抽取端替欄位證據附引用與信心分數的做法，見 [[Jerry-Liu-先快速解析再挑頁做視覺檢查]]。

## 原問題要用兩次

- [找網頁](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=480s)時，讓整句需求參與比對，才能把「拆開」跟「拆解」連起來。候選公司仍須逐一查驗地點、年份與實際產品，尤其要分清使用設備和製造設備。
- [從頁內取證](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=578s)時，把原問題再交給挑段落的工具。問鋰離子電池的諾貝爾獎得主，電池原理一節或許很相關，能支持答案的段落卻須把得主、獎項與研究連起來。

## 45% 和 56% 指的是什麼

[10:31 的原投影片](https://assets.ai.engineer/sites/aiecode2025/sha256/811f86d0128d8bd86e187ff0bfdb19526411516eede22e3c891a71dc0bd2328a.webp)三根柱子分別標示不搜尋 9%、關鍵字搜尋 28%、語意搜尋 45%。左邊的 **+56%** 標成相對關鍵字搜尋的提升幅度。[口述](https://www.youtube.com/watch?v=4P4T9fvAsmA&t=631s)和主辦方閱讀頁末段卻把 56% 當成最後得分。兩者有出入，勿引用「最後得分 56%、比關鍵字翻倍」。按柱上整數算是增加 17 個百分點，沒有未取整數據可核對相對增幅。

講者同時談到語意搜尋、擴充來源和摘錄，無法把全部改善單獨歸功於向量檢索。[Exa 自家實驗](https://exa.ai/blog/atlas-benchmark)另固定搜尋 agent，遮掉每次前十名中的前七名，分數約減半。這能說明該設定對搜尋結果很敏感，換到其他任務仍須重測。重測可用公開的[評分程式與 Scout 套件](https://github.com/exa-labs/benchmarks)，固定 agent、只換搜尋供應商；但 [ATLAS 題庫](https://huggingface.co/datasets/exa-ai/ATLAS)須人工核准，目前只放行少數申請（2026-12-24 查，官方一手、未實跑）。

讀這些分數要連成本一起看：同一篇 Exa 文章裡，受測系統最好的 Row F1 是 0.66，每題要 8.92 美元、18 分鐘；每題低於 1 美元的系統都不到 0.5（2026-10 廠商自測）。

同樣的漏列問題也會出現在 [[Andrew-Finch-從-PR-審查追到發布與維護]] 的跨 repo 審查。只查到兩個呼叫端時，這兩個都通過測試，還不能排除遺漏第三個。跨場應用見 [[AI-Engineer-演講精華-人離開後的任務邊界]]。
