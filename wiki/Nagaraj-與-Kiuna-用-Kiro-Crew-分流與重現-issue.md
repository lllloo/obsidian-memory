---
title: Nagaraj 與 Kiuna 用 Kiro Crew 分流與重現 issue
description: 以一百筆練習通報拆解分類、重現與限次修復，實跑 jot 確認九個測試全綠仍能產生重複 ID
created: 2026-12-17
updated: 2026-12-17
verified: 2026-12-24
source: https://ai.engineer/talks/5jxA7FRxFso-build-your-first-kiro-crew-app
published: 2026-12-16
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - automation
  - testing
---

# Nagaraj 與 Kiuna 用 Kiro Crew 分流與重現 issue

「刪錯筆記」和「兩筆筆記的 ID 一樣」看起來應該交給兩個人。先重現就能看出，刪除指令只要碰到兩筆同號的資料，就可能選錯目標。**一個能重跑的反例，可以改變接下來要派幾份工。**

來源為 AWS 的 Arundeep Nagaraj 與 Dan Kiuna 示範的 [[AI-Engineer-Nagaraj-Kiuna-Build-Your-First-Kiro-Crew-App]]。工作坊用一個引導 app 建另一個 Backlog Factory app，讓維護者在看板核對命令、輸出和 diff。以下分開記錄示範、[練習專案](https://github.com/kirodotdev-labs/sample-kiro-crew-app-workshop)規格與本機實測。

## 同一個錯誤，四張卡

[標準答案](https://github.com/kirodotdev-labs/sample-kiro-crew-app-workshop/blob/main/answer-key.md)把第 7、19、32、60 號通報歸為同一組。第 7 號負責修，其他卡分別描述完成錯筆、編號重用、刪錯筆。原始標籤刻意有噪音，單靠文字相似度容易漏掉共同原因。

2026-12-17 在暫存目錄取官方範例的 `jot/` 與 `tests/`，指定全新的 `JOT_FILE`，執行以下步驟。用 Python 模組執行，無須安裝 Kiro Crew。

```sh
export JOT_FILE="$(mktemp -d)/jot.json"
python3 -m unittest discover -s tests
python3 -m jot add a
python3 -m jot add b
python3 -m jot add c
python3 -m jot rm 2
python3 -m jot add d
python3 -m jot list
```

**本機結果**：既有 9 項測試全過。最後三筆是 `1 a`、`3 c`、`3 d`。回查 [next_id](https://github.com/kirodotdev-labs/sample-kiro-crew-app-workshop/blob/main/jot/cli.py#L49-L52)，刪除中間一筆後剩兩筆，`len(notes) + 1` 又分到 3。答案建議改取現存最大值加一，這能處理本例。若產品另外承諾已刪除的 ID 永不重用，還得測刪掉最大值後再新增，兩項要求不能混用。

## 從報告到人工合併

| 階段 | 什麼時候能往下走 | 卡住時留下什麼 |
|---|---|---|
| [分類](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1170s) | 一組問題選一張主卡，附理由，標出重複件 | 缺資料要追問，涉及改變產品行為交給人選。兩者雖都可能在 Needs you，下一步不同 |
| [重現](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1260s) | 卡片附實際指令與失敗輸出，獨立案件可平行跑 | 當前環境無法重現的 Windows 問題留待合適環境驗證 |
| [修復與審查](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1444s) | 人同意後在本機分支修，另開 reviewer 看 diff、重跑原案例和既有測試，至少補一個測試 | [第三階段 skill](https://github.com/kirodotdev-labs/sample-kiro-crew-app-workshop/blob/main/checkpoints/lab-3/skills/factory-fix-review/SKILL.md)規定每輪換新 reviewer，最多三輪，仍未過就退回 Needs you |
| 交付 | 收到 `VERDICT: GREEN` 才顯示差異與本機合併命令 | 到 Ready to merge 即停。練習不替人合併，也不寫 GitHub |

**數字怎麼讀。** 100 筆是練習資料量。答案列 13 張 bug 主卡、19 筆重複件。[27:46](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1666s) 畫面上的 fixer 因記憶體不足仍在排隊。[32:34](https://www.youtube.com/watch?v=5jxA7FRxFso&t=1954s) 講者回顧約十二件帶有重現證據的 bug，勿引用成現場修好十二件。這次只實跑範例 CLI，未操作 Crew 或量測分類準確率。

工作坊限制修補輪數，Crew 團隊另有一套[判斷哪些意見會擋住合併的做法](https://www.youtube.com/watch?v=dhlpFrzDyoU&t=733s)。六位審查者如何分工見 [[Doug-Clauson-用-Kiro-Crew-決定審查何時結束]]。

對照 [[Taylor-Luttrell-Williams-用-Gitar-驗證票務變更]]，兩邊都能由失敗範例決定修補是否有效，合併權分配不同。跨場交接問題見 [[AI-Engineer-演講精華-從重現到合併]]。
