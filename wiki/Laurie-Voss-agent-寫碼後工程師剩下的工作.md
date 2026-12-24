---
title: Laurie Voss agent 寫碼後工程師剩下的工作
description: 用約束理論推演瓶頸從產碼移到審查、維運，最後停在定義需求；提出 product engineer 角色與新人訓練缺口，數字多為二手轉述
created: 2026-12-22
updated: 2026-12-24
source: https://ai.engineer/talks/kspZP5BgkEU-ai-writes-code-so-whats-left-engineers
published: 2026-10-25
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
---

# Laurie Voss agent 寫碼後工程師剩下的工作

agent 幾乎不花成本就能寫出程式碼之後，工程師還剩什麼工作？Arize AI 開發者關係主管、npm Inc. 共同創辦人 Laurie Voss 在 [[AI-Engineer-Voss-AI-Writes-the-Code-Whats-Left-for-Engineers]] 用約束理論往下推：產碼加速後卡在審查，審查自動化後卡在維運，最後停在「弄清楚客戶要什麼、寫下什麼算好」。這場是預測加二手數據串講，Voss 開場就說沒時間交代出處，請聽眾 "trust me, bro"（[2:41](https://www.youtube.com/watch?v=kspZP5BgkEU&t=161s)）。

## 瓶頸一站一站往後移

Voss 引 Goldratt《The Goal》的約束理論（[8:01](https://www.youtube.com/watch?v=kspZP5BgkEU&t=481s)）：加速的若不是瓶頸，整體不會變快；瓶頸解掉後會移到下一站。

| 階段 | Voss 的判斷 | 依據 |
|---|---|---|
| 產碼 | 已經便宜 | 口述：開啟自主 coding agent 的開發者多寫 741% 程式碼，出貨只快 30%（[3:03](https://www.youtube.com/watch?v=kspZP5BgkEU&t=183s)）。投影片寫的是 10 萬名以上 GitHub 開發者的 NBER 研究、release 多 30% |
| 審查 | 現在卡在這裡，未來 12 個月會有進展 | Cisco 舊研究：每小時超過約 450 行後，人讀懂程式碼的能力大幅下降；一萬行 diff 要審約一週（[3:33](https://www.youtube.com/watch?v=kspZP5BgkEU&t=213s)）。投影片另列 LinearB：agent 的 PR 等 reviewer 的時間是 4.6 倍 |
| 維運、擴展、安全與隱私 | 下一個瓶頸，要 5 到 10 年 | 自承是 "the big leap"：假設 agent 遲早學得會，理由是人類在這些題目已累積大量資料（[9:01](https://www.youtube.com/watch?v=kspZP5BgkEU&t=541s)、[10:01](https://www.youtube.com/watch?v=kspZP5BgkEU&t=601s)） |
| 決定做什麼、定義成功、讓人喜歡 | 瓶頸會停在這裡，是對未來十年的賭注 | [13:49](https://www.youtube.com/watch?v=kspZP5BgkEU&t=829s) |

整個推論另有一個前提：軟體需求近乎無限。美髮店、銀行、政府網站做得差，是因為做好太貴、會做的人在忙別的；產碼夠便宜後這些才做得起。

## 自動審查還頂不住

- GitHub Copilot 做了 GitHub 上超過五分之一的 code review；OpenAI 說內部的 PR 人可以審、但不強制（[4:32](https://www.youtube.com/watch?v=kspZP5BgkEU&t=272s)）。
- Voss 找到的資料測了四個 AI reviewer：四個都抓到真問題，但彼此沒有在任何一個 bug 上一致。結論是不要只跑一個（[5:02](https://www.youtube.com/watch?v=kspZP5BgkEU&t=302s)）。
- 完全不審的下場，Voss 舉了三例（[6:01](https://www.youtube.com/watch?v=kspZP5BgkEU&t=361s)）：
  - Dexter Horthy 鼓吹不讀碼六個月後收回，被迫 "rip and replace whole systems"。
  - Anthropic 發過一份 postmortem，講的是人與機器 reviewer 都沒攔住的 bug。
  - Voss 說 Amazon 在一連串事故後要求資深工程師簽核。**此例別當證據**：Amazon 早在 2026-03 就[公開否認](https://www.aboutamazon.com/news/company-news/amazon-outage-ai-financial-times-correction)，稱事故都不涉及 AI 寫的程式碼，也沒有為使用 AI 工具的工程師新增核准要求，只承認其中一起是工程師照了 AI 工具給的錯誤建議。這是當事公司的說法，和《金融時報》的報導相反。
- Cognition 的 benchmark 把問題從「測試過不過」換成「維護者會不會合併」。維護者多看的是程式風格、副作用、外部系統與專案歷史，Voss 把這些叫做 agent 還沒有的「什麼算好」。
  - 口述是通過率從 87% 掉到 54%（[7:01](https://www.youtube.com/watch?v=kspZP5BgkEU&t=421s)）；投影片寫的是測試 80%、維護者願意合併 54%。兩組百分比都不能相減，見「強度與限制」。
  - 實際評分不是真人逐一審，而是看有沒有通過維護者事先寫好的[必過判準](https://cognition.com/blog/frontier-code)。
  - [排行榜](https://cognition.com/frontiercode)2026-10 起換成更難的 2.0 版：同一個 SWE-2 在 [1.1 版](https://cognition.com/blog/swe-2)得 50.0%，在 2.0 版只有 24.1%，引用分數要註明版本（基準方一手）。

## 「幫我追蹤訂單」不是規格

[11:50](https://www.youtube.com/watch?v=kspZP5BgkEU&t=710s) 起：麵包店、汽車零件行和大型製造商都要追蹤訂單，需要的軟體完全不同。差別在老闆腦子裡，不在訓練資料或權重裡，只能靠對話問出來（原話是 "flapping your meat parts"）。這種發現工作也搬不到下一個產品：行事曆 app 和排程 app 的「好」不一樣。

Voss 借 Fred Brooks 的區分：工具與語法造成的是 accidental complexity，問題本身的是 essential complexity；產碼快了八倍而出貨沒快多少，正是因為難的是後者。再引 Sean Grove：程式碼是規格的 "lossy projection"（該場深讀見 [[Sean-Grove-規格才是該留下的原始碼]]）。

判斷一旦寫下來就能被自動化（[15:08](https://www.youtube.com/watch?v=kspZP5BgkEU&t=908s)）：Cognition 把「可合併」寫成 benchmark 拿去訓練模型；Cursor Bugbot 把團隊每個倒讚變成規則，口述已有約 44,000 條（投影片補：來自 110,000 個 repo）。所以 Voss 認為安全、維運遲早也能自動化，人的工作是持續產出這些定義。

## Product engineer 與新人從哪裡來

- **角色**：1960 年代的 systems analyst 負責跟業務方談出問題是什麼；投影片說產品經理與工程師自 1980 年代起成為兩條職涯，Voss 認為現在要合回一個人。Voss 稱之為 product engineer："finds out what people need, defines what good looks like, and ships it"，打字交給 agent（[17:08](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1028s)）。Andrew Ng 提過有團隊提議 PM 人數是工程師的兩倍，他的回應是把兩個職務混在一起。
- **市場訊號**：forward deployed engineer 職缺在 2025 年的九個月內增加 800%，平均薪酬 $240,000（[17:38](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1058s)）。
- **新人斷層**：過去新人靠實作明確的 ticket、再被資深同事審來學判斷，現在這種 ticket 交給 agent。就業圖上 22–25 歲的軟體開發者下滑（投影片：較高峰少 19%），41–49 歲上升（[20:41](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1241s)）。
- **訓練量不夠**：Google 的 Associate Product Manager 計畫一年約 50 人，同類計畫合計約 1,000 人，Voss 估計至少要 10,000 人（[21:41](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1301s)）。
- **做法**：沒有人教「去麵包店坐一週，帶一份規格回來」。投影片建議新人第一天就面對客戶，把聽到的寫成 spec 和 eval，再讓 agent 寫碼；導師審 spec、agent 對話紀錄和 diff。Voss 舉 IBM 正把入門職位改成訪談客戶與寫規格。

Voss 也承認喜歡寫程式本身的人會失去東西：手藝會像木工在家具工廠之後那樣留下來，只是不再是高薪的那份工作（[23:57](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1437s)）。

## 現在可以做的三件事

[24:58](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1498s) 起：

1. 寫下 blast radius 高的程式碼範圍，人只審這些。投影片舉的是 public API、auth、schema 的變更。
2. 把驗證便宜的工作交出去：先想出怎麼自動判斷產出好不好，再把這個檢查交給 agent。投影片另建議找兩個 reviewer，要求它們預設程式碼有錯。
3. 把最強的人腦中的判斷寫成 specs、rubrics、evals。

量測改看三項：實際出貨多少、reviewer 的意見多常被採納、「測試通過」與「維護者願意合併」之間的落差。上線後由另一個模型評分線上行為，Voss 稱 "the last reviewer is production"。

## 強度與限制

- **利益關係**：結論落在 evals 與上線後評分。Voss 講完「另一個模型評分線上行為就是 eval」後接著說 "I'm not going to pitch Arize. That's just what we do"，建議的方向與自家業務一致。
- **數字都是二手**，口述沒有給出處。741% 與 30% 這組數字在 Voss 前一場演講就出現過，[[Laurie-Voss-數據檢視-code-review-瓶頸]] 回查後記為不同工具世代的數字混搭並列入勿引用。要引用就改用 [NBER 論文現行摘要](https://www.nber.org/papers/w35275)的同口徑數字：三代工具累計讓 commit 增 240%，專案數增 80%，實際 release 只增 30%（工作論文，2026-09 修訂；只讀到摘要，裡面沒有 741%）。
- **勿引用**：「通過率從 87% 掉到 54%」，87% 查不到出處，閱讀頁也註明兩個百分比沒有共同題數。換成投影片的 80% 一樣不能用：口述裡 80% 是 Claude Fable 5 在另一個標準寫碼基準的成績，不能和 54% 相減。「一萬行 diff 要審一週」是口頭估算，上述既有頁記錄的前一場說法是 3 到 4 個工作天。
- **就業圖**：口述說是 2023 年 1 月以來的勞動統計，閱讀頁的編輯補充說是 ADP 薪資資料、以 2022 年 10 月為基準；閱讀頁同時提醒就業人數看不出 AI 佔多少成因。Stanford 用 ADP 資料做的[開發者就業指數](https://digitaleconomy.stanford.edu/project/indicators/canaries-dashboard/)顯示，2026-11 時 22–25 歲約較 2022-10 高峰少 16%，2025 年 4 月以來在低檔震盪（由官方資料換算，近月可能修訂）。
- **職缺與訓練人數**：800%、$240,000、APM 人數口述都沒給來源，Voss 演講前的[文章](https://seldo.com/posts/we-are-all-product-engineers-now)寫過這些數字。**勿引用**，對照文章後各有問題：
  - 800% 所連的 [Paraform 文](https://www.paraform.com/blog/forward-deployed-engineer-demand-quadrupled)現在查無此數。
  - $240,000 指總薪酬。
  - 同類 APM 計畫合計，文中寫「幾百人」，和演講的約 1,000 人對不上。
- **估計與預測**：10,000 人是講者的需求估計；5 到 10 年與「十年後職業更大、薪資相當」都是預測。
- **講者自己的保留**（[19:13](https://www.youtube.com/watch?v=kspZP5BgkEU&t=1153s)）：AI 圈常見的陷阱是「什麼都能自動化，除了我擅長的那塊」。找出問題正是 Voss 最喜歡的部分，這個判斷要打折看。

同一個「執行便宜後，剩下的是描述什麼算好」的方向，[[Jason-Liu-執行免費後的企圖心與責任]] 從個人職涯的角度講過。Voss 斷言現在卡在 code review，[[AI-產碼加速下的-review-瓶頸]] 則記錄了審完仍排隊等部署的觀測，主張先確認瓶頸位置再投資，兩者有張力。跨場對照見 [[AI-Engineer-演講精華-產碼變快後的人與組織]]。
