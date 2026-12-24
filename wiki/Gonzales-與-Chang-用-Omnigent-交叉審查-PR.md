---
title: Gonzales 與 Chang 用 Omnigent 交叉審查 PR
description: 兩個 reviewer 都看出匯出範圍錯誤，只有一個指出測試盲點，示範如何保留分歧並驗證修補權限
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/TqWEJhxcWzk-agentic-code-review-omnigent
published: 2026-12-14
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - testing
  - automation
---

# Gonzales 與 Chang 用 Omnigent 交叉審查 PR

兩個人都挑出同一個 bug，是否只留下兩人同意的結論？在這場工作坊，這樣做會保住修補建議，卻丟掉防止同一個 bug 復發的測試建議。

Databricks 的 Elise Gonzales 與 Bradford Chang 示範 Omnigent 如何協調既有 coding harness。原始材料見 [[AI-Engineer-Gonzales-Chang-Agentic-Code-Review-With-Omnigent]]。以下區分[現場畫面](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=1941s)、工作坊公開設定與本機小例子。

## 同一份 diff 為什麼要保留單方發現

Polly 讓 Claude Code 和 Codex 各自看同一份 Notebin 匯出功能的 diff，再合成一則 PR 留言。兩邊都看出匯出忽略了指定的筆記持有人。畫面第一條標示兩者皆發現，第二條標示只有第一位 reviewer 發現。講者在[33:36](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2016s)確認第二條來自 Claude Code，指出新增的測試資料只有一位持有人。

以下為 2026-12-17 本機以 Python 清單做的最小對照，每人各有一筆筆記，只要求匯出 A。表格用持有人代稱各筆資料。

| 測試資料 | 匯出行為 | 實際結果 | 只查含 A | 查完整結果恰為 A |
|---|---|---|---|---|
| A | 全部匯出 | A | 過 | 過 |
| A | 限定 A | A | 過 | 過 |
| A、B | 全部匯出 | A、B | 過 | **失敗** |
| A、B | 限定 A | A | 過 | 過 |

**資料與斷言缺一不可。** 加入 B 但只查 A 存在，錯版仍能通過。只有 A 時，就算逐列比對也分不出來。保留這條單方意見的理由是它能產生可驗證的反例。這個小例子沒執行 Notebin 或線上模型。

## 一則留言能授權到哪一步

依[審查工作流](https://github.com/omnigent-ai/agentic-sdlc-workshop/blob/main/.github/workflows/review.yml)與[修補工作流](https://github.com/omnigent-ai/agentic-sdlc-workshop/blob/main/.github/workflows/repair.yml)回查，練習把幾件事拆開了。

1. 開同一儲存庫內的 PR 會觸發審查。審查只讀 diff，沒有跑過新測試的證據。
2. 符合資格的協作者用 `/repair` 指定要修哪個問題。眼睛表情代表收到請求。修補者改的是副本，通過後由人決定是否接受建議。
3. 測試步驟不帶模型金鑰。測試失敗時發診斷，通過才交出修改建議。回頭看[53:36 的修法](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3216s)，要同時查持有人篩選條件與第二位持有人的反例。
4. [56:44](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=3404s) 畫面能看到搜尋要求遭拒，工作仍繼續。若只看工作成功，就分不出「沒嘗試」與「嘗試後被攔」。[專案說明](https://github.com/omnigent-ai/agentic-sdlc-workshop#policy-scope-and-safety)也限定個別工具規則的適用範圍，不能當成整個執行環境的隔離保證。

把這套流程搬進自己的 repo 前要補兩件事。Omnigent 0.18.0 之前的版本，內建的 GitHub 與工作目錄規則會被部分 shell 指令繞過（[官方資安公告](https://github.com/omnigent-ai/omnigent/security/advisories/GHSA-m3m2-42jg-grrv)），要用已修正的版本；工作坊固定的 0.20.0 已含修正。修補 agent 的[設定](https://github.com/omnigent-ai/agentic-sdlc-workshop/blob/main/agents/repair/config.yaml)是 `sandbox: {type: none}`，等於沒有沙箱，要另外加上隔離。

## 不能從這次比較推出什麼

[第二輪](https://www.youtube.com/watch?v=TqWEJhxcWzk&t=2886s)同時換了 Claude 模型，並要求略過純風格意見。風格留言消失不能單獨歸功於升級模型。第一次審查也只有一份 diff，勿引用成兩種 reviewer 的能力排名。

[[Lucas-Meijer-讓-agent-把驗收畫面留給人]] 要求審查者展示人如何遇到錯誤，正好接在這份反例之後。跨場看 [[AI-Engineer-演講精華-從審查到放權]]。
