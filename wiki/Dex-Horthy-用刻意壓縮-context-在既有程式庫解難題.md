---
title: Dex Horthy 用刻意壓縮 context 在既有程式庫解難題
description: 把 context 用量壓在約四成以下，用 subagent 查碼，人先審研究與含程式片段的計畫再實作；附 Boundary ML 兩例與一個回到白板的失敗案例
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/rmvDxxNubIg-context-engineering-for-complex-codebases
published: 2025-12-03
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - context-engineering
---

# Dex Horthy 用刻意壓縮 context 在既有程式庫解難題

Coding agent 在新專案很順，一進到有年紀的大程式庫就產出一堆下週要重做的東西。Dex Horthy 在 [[AI-Engineer-Horthy-No-Vibes-Allowed]] 講他的三人團隊怎麼改掉這件事。這是 AI Engineer Code Summit 2025（2025 年 11 月）的演講，影片 12 月 3 日上架，他當時代表 HumanLayer，工具以當時的 Claude Code 為例。

他的答案是管好 context：用量壓在約四成以下，把研究、計畫、實作分開，前一段的結論壓成文件再交給下一段，人先審研究與計畫再動手。這是一個三人團隊的經驗，沒有對照數據。其中「審計畫」的部分他後來改過說法，照做前先看「這套流程後來怎麼改」一節。

## 起點：產出變多，重工也變多

他引用同年 6 月場一份涵蓋 100,000 名開發者的研究（[0:53](https://www.youtube.com/watch?v=rmvDxxNubIg&t=53s)）：用 AI 寫碼時出貨變多，其中一大塊是在重做上週的產出，複雜任務與既有程式庫尤其不順。逐字稿把研究者記為 Igor；同頻道 6 月場的 Stanford 研究 raw 是 [[AI-Engineer-Denisov-Blanch-Does-AI-Boost-Developer-Productivity]]，應為同一場。原研究分析的是 Git 歷史，不是問卷，結論也比這段轉述正面：扣掉重工後，[平均淨生產力仍約增加 15–20%](https://ai.engineer/talks/tbDDYKRFjhk-ai-developer-productivity)（研究者自稱是粗略彙總），只是既有程式庫的複雜任務估計只剩 0–10%。

他自己的經驗是：三人團隊花了八週改掉協作方式，之後產能約為原本的兩到三倍（[1:54](https://www.youtube.com/watch?v=rmvDxxNubIg&t=114s)、[2:12](https://www.youtube.com/watch?v=rmvDxxNubIg&t=132s)）。閱讀頁把這個數字定位為單一團隊的自述。目標有四個：能處理既有程式庫、能解複雜問題、不產 slop、團隊維持 mental alignment。

## Context window 是要管理的資源

模型下一步做什麼，只受目前對話內容影響。他要求從四個面向調整 context（[4:59](https://www.youtube.com/watch?v=rmvDxxNubIg&t=299s)）：

- **排序**：錯的資訊最傷，其次是缺資訊，再來是雜訊太多。投影片有一條示意式：correctness 的平方乘 completeness，除以 size。
- **Trajectory**：一直糾正、罵它，對話就成了「做錯、被罵」的重複，模型接下去最可能的還是做錯（[5:26](https://www.youtube.com/watch?v=rmvDxxNubIg&t=326s)）。
- **Dumb zone**：以 Claude Code 為例，用量過了大約 40% 開始報酬遞減，他同時說 "Your mileage may vary"，要看任務複雜度（[6:05](https://www.youtube.com/watch?v=rmvDxxNubIg&t=365s)）。投影片上系統指示、CLAUDE.md、內建工具與 MCP 工具加起來，在使用者開口前就占到約 40%。
- **Intentional compaction**：把對話裡有用的結論（任務、相關檔案、行號）壓成一份可以審的 Markdown，新的 context 從這份文件開始（[3:39](https://www.youtube.com/watch?v=rmvDxxNubIg&t=219s)）。

Subagent 的用途也在這裡。投影片標題是 "Subagents are not for playing house"：不要分派前端、後端、QA 這類人類職稱，要讓它在自己的 context 裡搜尋、讀檔，只把「檔案在哪」這種短結論交回（[6:34](https://www.youtube.com/watch?v=rmvDxxNubIg&t=394s)）。

## Research、plan、implement

他把這套叫 frequent intentional compaction（[7:28](https://www.youtube.com/watch?v=rmvDxxNubIg&t=448s)）。

| 階段 | 壓縮什麼 | 內容 |
|---|---|---|
| Research | 事實（"We are compressing truth"） | 系統現在怎麼運作、相關檔案在哪；保持客觀，不提意見、不規劃改法 |
| Plan | 意圖（compression of intent） | 研究加上 PRD、ticket 或 bug 報告，寫出確切步驟：檔名、行號、程式片段、每步之後怎麼測 |
| Implement | 無 | 照計畫執行，context 維持在 40% 以下 |

投影片上 research.md 與 plan.md 各約 300 到 1,000 行，人在兩份文件之後各審一次。

**為什麼不靠常駐的說明文件**。在每個 repo 放 onboarding 文件有兩個問題：程式庫大了，文件不是太長就是漏東西；每出一個功能，文件就有一部分失效。他放了一張圖讓聽眾猜 Y 軸，答案是 "the amount of lies"（[13:57](https://www.youtube.com/watch?v=rmvDxxNubIg&t=837s)）：程式碼本身最少，函式名、註解依序增加，文件最多。他偏好隨用隨產的 on-demand compressed context：指個方向，讓 subagent 沿垂直切面讀程式碼，寫出一份只根據程式碼的研究（[14:08](https://www.youtube.com/watch?v=rmvDxxNubIg&t=848s)）。

**計畫要詳細到什麼程度**。只有勾選項目的計畫讀完仍猜不出會改哪些程式碼，所以他的團隊逐步改成在計畫裡放實際的程式片段（[16:11](https://www.youtube.com/watch?v=rmvDxxNubIg&t=971s)）。計畫越長，執行越可靠、可讀性越低，平衡點每個團隊自己找（[16:21](https://www.youtube.com/watch?v=rmvDxxNubIg&t=981s)）。

## 審計畫是為了 mental alignment

他問台下 code review 的用途，自己的答案是 mental alignment：讓團隊每個人知道程式庫怎麼變、為什麼變，排在確認正確、討論設計、找 bug、挑風格之前（[15:04](https://www.youtube.com/watch?v=rmvDxxNubIg&t=904s)）。每週讀上千行 Go 很吃力，投影片寫他讀得動的是 300 行的實作計畫。程式碼仍然全部有人審，計畫讓他能早一點發現問題。他也要求 PR 附上做過的步驟與手動測試方式（[15:51](https://www.youtube.com/watch?v=rmvDxxNubIg&t=951s)）。

投入的位置依槓桿排序（[17:11](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1031s)）："a bad line of code is a bad line of code"，計畫裡錯一處可能是一百行壞程式碼，研究裡一個誤解會讓整件事走錯方向。

## 案例與失敗

- **Boundary ML 的程式庫**：一個程式語言的 300,000 行 Rust 程式庫。他嘗試一次修好一個問題，對方 CTO 看了 PR 說下個版本會收（[8:53](https://www.youtube.com/watch?v=rmvDxxNubIg&t=533s)）。另一次他和該公司 CEO 坐了七小時，對 BAML 出了 35,000 行，他自己補充其中有產生碼與更新的 golden file，其中一個 PR 約一週後合併（[9:15](https://www.youtube.com/watch?v=rmvDxxNubIg&t=555s)、[9:24](https://www.youtube.com/watch?v=rmvDxxNubIg&t=564s)）。
- **Parquet-Java**：想拿掉 Hadoop 相依，沒有成功，最後把研究與計畫全丟掉，回到白板（[9:53](https://www.youtube.com/watch?v=rmvDxxNubIg&t=593s)）。

他從失敗得到的話是 "AI cannot replace thinking, it can only amplify the thinking you have done or the lack of thinking you have done"（[10:07](https://www.youtube.com/watch?v=rmvDxxNubIg&t=607s)）。

## 用語與分寸

- 有人說這就是 spec-driven development，他回 "Spec-driven development is broken. Not the idea, but the phrase"（[10:19](https://www.youtube.com/watch?v=rmvDxxNubIg&t=619s)）。他借 Martin Fowler 的 semantic diffusion 解釋：這個詞現在可以指寫更好的 prompt、寫 PRD，甚至某個函式庫的文件。他因此拿掉了原本放在開頭的 Sean Grove 投影片（[11:07](https://www.youtube.com/watch?v=rmvDxxNubIg&t=667s)）。
- 流程深度看任務：改按鈕顏色直接講；小功能寫個簡單計畫；跨多個 repo 的中型功能先研究再計畫（[17:54](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1074s)）。"Pick one tool and get some reps"，不建議在多個工具之間來回調校。
- 他不認為 research、plan、implement 會是最終的步驟名，重要的是壓縮、context engineering 與留在 smart zone（[18:36](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1116s)）。後續修正見下節。
- 他預期 coding agent 的用法會變成大家都會的事，難的是團隊與流程怎麼調整。他描述的裂痕：資深工程師覺得 AI 沒讓自己快多少而不用；資淺與中階大量使用，也產出 slop；資深的人每週清別人的 slop，越來越反感。他說這不是 AI 或中階工程師的錯，文化改變要從上面開始（[19:21](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1161s)）。

## 這套流程後來怎麼改

結論：本頁「審計畫」的做法不能拿來取代讀程式碼，長計畫也不必逐行審。以下都是講者或公司自述，沒有對照數據。

- **2026 年 3 月，不再逐行審計畫**。他在〈[Everything We Got Wrong About Research-Plan-Implement](https://www.youtube.com/watch?v=YwZR6tc7qYg)〉說 "don't read the plans. Please, read the code."（[8:49](https://www.youtube.com/watch?v=YwZR6tc7qYg&t=529s)，依機器字幕），因為一千行計畫大約對應一千行程式碼，實作還會偏離計畫。他改成先審約 200 行的設計討論與只列簽名、型別的大綱，長計畫抽查即可，深入審查留給程式碼。
- **同一場改推 QRSPI**。他說原本的流程讓團隊把思考外包給 agent，QRSPI 的步驟更明確、人負更多責任（只核對到演講的官方摘要）。他公司的[回顧](https://www.humanlayer.com/blog/humanlayer-resources)把修正後的第一條建議寫成 "read the code"。
- **2026 年 11 月，程式碼也不一定全讀**。[[Dex-Horthy-軟體工廠的十二條做法與反-slop-宣言]] 記錄他說模型變強後，人可能不再讀大部分程式碼，改審計畫、設計或結果，但[目前仍依風險挑一部分審](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1100s)。
- **「程式碼全部有人審」本身也有出入**。他 2026 年 7 月的[文章](https://github.com/humanlayer/advanced-context-engineering-for-coding-agents/blob/main/wsff.md)寫團隊從 2025 年 7 月起只看規格與 ticket、不讀程式碼，到 11 月決定重寫，共同創辦人花了兩週手工重鋪架構。兩種說法可能指不同時段或程式庫，他沒有解釋。

## 強度與限制

- 講者是 HumanLayer 創辦人，結尾徵人並介紹自家在做的 agentic IDE（[19:54](https://www.youtube.com/watch?v=rmvDxxNubIg&t=1194s)）；逐字稿提到有數千人取用他們放在 GitHub 的 Research、Plan、Implement prompt。
- 兩到三倍產能是三人團隊的自述，沒有量法。Boundary ML 兩例是單次經驗，行數含產生碼；閱讀頁註明這些不是受控量測，行數也不等於生產力。
- 引用「兩到三倍」時要附上後續：同一個團隊在 2025 年 11 月決定重寫程式庫，見上節最後一點。
- 勿引用：七小時相當於「一到兩週的工作量」，是合作對象事後的估計（[9:31](https://www.youtube.com/watch?v=rmvDxxNubIg&t=571s)）；「99% 的程式碼由 AI 出貨」是他描述的未來情境，不是當時的數據。
- 40% 是經驗值，講者自己說因模型與任務而異。
- 這是 2025 年底的演講，可能已過時的類別：Claude Code 的 context 大小與自動 compaction 行為、各工具的 subagent 與 skill 功能、HumanLayer 的產品與公司狀態、spec-driven development 一詞的流行用法。
  - 他講的視窗約 168,000 tokens，40% 大約是 6 萬 7 千；現在已有原生 1M 視窗的模型，但 2026-12-24 查不到 40% 在 1M 視窗上的量測，不要直接換算。MCP 工具定義現在也預設[延後載入](https://code.claude.com/docs/en/mcp.md#scale-with-mcp-tool-search)，開場就占掉四成的情況較少見（官方文件一手，未實測）。

## 相關頁面

- [[Ross-Cefalu-與-Dex-Horthy-從提示轉向委派]] 是一年後的工作坊，他的身分已不同；該頁記錄本場的流程後來寫進開源的 `rpi` skill，階段也多了 PRD、技術設計與切片實作。
- [[Dex-Horthy-軟體工廠的十二條做法與反-slop-宣言]] 同樣在一年後。「流程深度看任務」在那裡變成用 expected pain 決定規劃深度，例子同樣是按鈕顏色；審查位置的改變見「這套流程後來怎麼改」。
- [[Jake-Nations-產碼無限快之後的理解落差]] 是同一場會議稍後的演講，Horthy 在台上預告了它；兩人的三階段幾乎相同，Nations 補上「第一次要先手做」。
- [[Context-優先與多-agent-的適用邊界]] 從公開證據整理多 agent 的效益與代價，可對照本場「subagent 只用來隔離 context」的用法。
- 跨場對照見 [[AI-Engineer-演講精華-規格-規劃與軟體基本功]]。

同講者在本批的另外兩場：[[Dex-Horthy-12-Factor-Agents-把-agent-當一般軟體來寫]]（2025 年 6 月）、[[Dex-Horthy-軟體工廠為何失敗與訓練訊號的缺口]]（2026 年年中）。三場依序是 agent 的程式結構、在既有程式庫的工作流程、對軟體工廠的警告。
