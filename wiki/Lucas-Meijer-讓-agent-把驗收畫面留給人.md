---
title: Lucas Meijer 讓 agent 把驗收畫面留給人
description: 用依序決策、可重現的 review 意見和停在改動位置的預覽，減少人為了驗收而重建現場的時間
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/-ZQHi-OiED0-forget-agi-youre-surrounded-by-low-hanging
published: 2026-12-12
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - testing
  - dev-environment
---

# Lucas Meijer 讓 agent 把驗收畫面留給人

點一杯拿鐵，單價 3.50。按兩次加號，數量依序變成 11、111，總額則是 38.50、388.50。每次乘法都對，客人卻只想買三杯。

[44:55 的錄影](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2695s)讓人兩次點擊就看到問題。Lucas Meijer 要測試者先按顧客看得到的介面走，不能查原始碼。畫面支持「數量看起來像接上字元 1」這個假設，還不足以確認程式內的成因。完整演講見 [[AI-Engineer-Meijer-Forget-AGI-Low-Hanging-Fruit]]。

**重點**：agent 交付時要停在人能直接判斷的畫面，不能只給網址。開工前先問會影響最多後續選擇的決定，審查意見則要附上人怎麼走到那個錯誤。這些是講者的個人做法，沒有證據證明整體審查時間縮短多少。

要做這種錄影，可參考他的 [narrated-video skill](https://github.com/lucasmeijer/lucas-skills/blob/main/skills/narrated-video/SKILL.md)：照一般使用者操作、畫出游標、字幕放上方，遇到登入牆就停下並照實說明（repo 沒標授權，未實測）。

## 開工前，讓第一個分歧就能停住計畫

[14:05](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=845s) 的 LPlan 先列出會改變最多後續選擇的決定。假設第三項是要不要換掉編輯器，後面四項全談新編輯器的細節。人選了保留原編輯器，就不必逐項批改已經失去前提的安排。

回查作者的 [LPlan 原始規格](https://github.com/lucasmeijer/lucas-skills/blob/main/skills/lplan/SKILL.md)，回覆 `3b` 表示接受 1、2，拒絕第 3 項原案並採用替案 b，後續項目視為尚未讀取。下一輪還要帶回未決事項。**沉默不代表後續決策已通過。** 這個縮寫依賴雙方先約定的回覆方式。

## 寫完後，先讓機器減少人要看的東西

- [2:12](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=132s) 的[精簡提示](https://github.com/lucasmeijer/lucas-skills/blob/main/prompts/simplify.md)請 agent 回頭看整份改動，移除先前嘗試的殘留，找可共用的部分。把正式程式和測試分開計算，簡單需求多出八百行實作，和多出八百行測試，值得追問的事情不同。行數只能提示去哪裡看。
- [4:08 起](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=248s) 另開沒有實作者對話歷史的 reviewer。每條發現要說明人怎麼走到那個失敗狀態，能跑整合測試或 Playwright 就交出重現步驟。[6:38](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=398s) 他也說這很慢、很花 token。若要看簡單資料如何讓疑慮變成確定反例，見 [[Gonzales-與-Chang-用-Omnigent-交叉審查-PR]]。

## 驗收時，把畫面停在做決定的位置

| 交付的改動 | 只給網址還缺什麼 | 示範怎麼交 |
|---|---|---|
| [數學課程的彩虹拋物線](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=997s) | 課程已進行到哪一題 | 開啟程式並走到拋物線出現的步驟，人一接手就能判斷效果 |
| 終端機 Pi 的設定畫面 | 新編譯的版本是否啟動、要進哪個選單 | agent 啟動程式，用 tmux 傳按鍵進入設定 |
| [手機鍵盤遮住送出鍵](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=1584s) | 輸入框要先取得焦點、鍵盤已展開 | Linux 工作機透過 SSH 操作共用 Mac 上的 iOS 模擬器，畫面傳回瀏覽器，讓 agent 也看得到鍵盤位置 |

最後一例的投入時機很具體。當人已經反覆傳同一類截圖給 agent，才值得把缺的環境接給它。這是個人經驗，沒有量測裝置覆蓋率，模擬器也只證明在該環境看到的行為。

## 哪些工作可以從待辦消失

[34:15](https://www.youtube.com/watch?v=-ZQHi-OiED0&t=2055s) 他讀出個人 `land` 流程。成功提交並推送後才清掉工作區，遇到 rebase 衝突就留給人處理。他多為單人開發，可直接推主線。若團隊以 PR 合併為完成條件，推送成功還少了審查和整合結果。跨場對照見 [[AI-Engineer-演講精華-從審查到放權]]。

**證據限制**：規劃與精簡之外，驗收、審查和清理工作區的提示也能在他以 MIT 授權公開的 [AgentsInTheCloud](https://github.com/lucasmeijer/AgentsInTheCloud) 核對，可直接改寫。[AGENTS.md](https://github.com/lucasmeijer/AgentsInTheCloud/blob/main/AGENTS.md) 要求交付時把程式帶到能立即驗收的狀態；`land.md` 沒有明文規定衝突時交還給人，那是講者口述。未實測他的雲端工具，也沒有證據證明整體審查時間縮短多少。
