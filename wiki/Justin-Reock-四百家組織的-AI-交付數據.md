---
title: Justin Reock 四百家組織的 AI 交付數據
description: DX 平台資料顯示部署變頻繁、PR 變大、變更信心下降，PR throughput 中位數只增 7.76%；附量測框架與四個公司案例
created: 2026-12-22
updated: 2026-12-24
source: https://ai.engineer/talks/Se8jHLliLXE-state-ai-in-software-development-data
published: 2026-09-30
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - evaluation
---

# Justin Reock 四百家組織的 AI 交付數據

主管會問：花了一千萬美元買 token，十倍生產力在哪（[10:41](https://www.youtube.com/watch?v=Se8jHLliLXE&t=641s)）？DX 副技術長 Justin Reock 在 [[AI-Engineer-Reock-State-of-AI-in-Software-Development]] 用自家平台的資料回答：部署變頻繁了，但 PR 變大、工程師對變更的信心下降，PR throughput 的中位數增幅在 2024 年 11 月到 2026 年 2 月間不到一成，沒有任何公司達到兩倍。DX 之後公布的 2026 Q3 數字高出許多，見下節表後。

## 數據摘要

樣本是 DX 平台上的四百多家公司；其中品質感受那組，Reock 說涵蓋約 20 萬名工程師。

| 面向 | 數字 | 講者的解讀與但書 |
|---|---|---|
| 部署頻率 | 投影片：2025 Q3 的 78 升到 2026 Q2 的 114；歐洲最近一季回落 | 只是工作流動的代理指標，看不出失敗率與價值（[1:12](https://www.youtube.com/watch?v=Se8jHLliLXE&t=72s)） |
| 自覺交付速度 | 一年升約 4.5% | 相對於投入的錢，升得很少（[3:42](https://www.youtube.com/watch?v=Se8jHLliLXE&t=222s)） |
| Change failure rate | 投影片：61 家公司中，用 AI 與不用 AI 的差異正負都有；有的升 2 個百分點，業界基準約 4% | AI 放大了原本就存在的組織差異；發布流程與測試也影響結果（[5:12](https://www.youtube.com/watch?v=Se8jHLliLXE&t=312s)） |
| 可維護性與變更信心 | 自覺可維護性升 3.8%，變更信心降 6.1%（口述是「將近 4%」與「6%」） | 兩者通常同向，這次分岔：程式碼好懂好改，卻不確定改了能不能安全上線（[6:12](https://www.youtube.com/watch?v=Se8jHLliLXE&t=372s)） |
| PR 大小 | 約一年內從 44 行升到 72 行（投影片標中位數，口述說平均） | Reock 稱這是今年最該看的指標之一（[7:11](https://www.youtube.com/watch?v=Se8jHLliLXE&t=431s)） |
| 小步交付 | 「我能以小幅增量工作」的感受降 10% | 小變更才好審、好回退（[8:11](https://www.youtube.com/watch?v=Se8jHLliLXE&t=491s)） |
| PR throughput | 2024 年 11 月到 2026 年 2 月：中位數增 7.76%、平均 13.1%（口述 7.7% 與 13%），表現最好的在 70% 上下 | "Nobody hit 2X."（[15:10](https://www.youtube.com/watch?v=Se8jHLliLXE&t=910s)） |

**7.76% 不宜當成 2026 年底的現況**。DX 2026-10-14 的 [Q3 報告公告](https://getdx.com/news/new-dx-data-finds-94-of-ai-token-usage-is-re-reading-existing-context/)（500 多家公司）寫，每人每週的 TrueThroughput（依 PR 大小與複雜度加權）中位數四季內從 1.43 升到 2.51，增 75.5%；change failure rate 大致持平。壓力移到審查：PR 大小中位數年增 122%，AI 產碼量高的組織等第一次審查的時間[比低的長 105%](https://getdx.com/report/state-of-ai-impact-in-engineering-q3-report/)。這仍是廠商對自家客戶的觀察資料；兩份研究期間部分重疊、樣本不同，查不到 DX 對落差的解釋，不能相減。

## 45 分鐘的 build 讓 PR 變大

[7:41](https://www.youtube.com/watch?v=Se8jHLliLXE&t=461s) 的假想例子：AI 瞬間產出四個函式，build pipeline 要跑 45 分鐘到一小時。開發者可以送四個 PR、等四次，也可以全塞進一個 PR。產碼快而驗證慢，會把人推向第二個選擇，結果是更大的一包東西送去審。Reock 提醒每多一行都是潛在的 bug 與漏洞。閱讀頁的編輯補充說，這個例子說明的是誘因，沒有主張每條 pipeline 都串行跑、或每個人都這樣選。

## 誰用得多不等於誰省得多

- 資淺工程師用 AI 最多；staff 以上的資深工程師省下的時間差不多，用的 token 較少（[9:41](https://www.youtube.com/watch?v=Se8jHLliLXE&t=581s)）。Reock 的解釋是資深者較容易看出幻覺、懂變更周圍的架構。
- 同一個用途，資淺者花的 token 比資深者多。
- 小公司省的時間較多，Reock 歸因於發布流程簡單、組織複雜度低（[10:11](https://www.youtube.com/watch?v=Se8jHLliLXE&t=611s)）。

## 量測框架：使用、影響、成本一起看

DX 的 AI Measurement Framework 保留原有的開發者體驗與生產力指標，再問 AI 使用和它們的關係（[11:11](https://www.youtube.com/watch?v=Se8jHLliLXE&t=671s)）：

| 類別 | 問的是 |
|---|---|
| Utilization | 誰在用、多常用、用在哪些用途 |
| Impact | 使用增加後，速度、品質、業務價值有沒有跟著變 |
| Cost | 這些使用花了多少 token |

做法是把使用者分成 cohort，比較 PR cycle time、PR 大小與 review 被退回的情況（[12:41](https://www.youtube.com/watch?v=Se8jHLliLXE&t=761s)）。投影片的示例是貢獻者從輕度變重度使用後，PR cycle time、PR 大小、review 留言密度都上升，被退回略降。閱讀頁提醒 cohort 比較只得到關聯，不能直接當成 AI 造成的。

另外兩項：

- **AI readiness**（[13:11](https://www.youtube.com/watch?v=Se8jHLliLXE&t=791s)）：清楚的文件、關係單純的資料結構、模組化的程式碼、可靠的本機 CI、不 flaky 的測試。Reock 說這就是以前講的良好開發者體驗，對人好的對 agent 也好。
- **Agent experience**（[14:10](https://www.youtube.com/watch?v=Se8jHLliLXE&t=850s)）：DX 直接問 agent 在人的引導、拿到的 context、回饋循環上遇到什麼問題，再按用途拆開看 token 花得值不值。投影片的儀表板顯示最近三個月分析了 87.6K 個 session，最大的摩擦是產出偏離原目標（41.1K 個 session）；工作類型以更新測試最多（29.8K）。

## 產碼只佔價值流的一小段

Reock 估計，就算模型給出 100% 正確、即時的程式碼，也只碰到整條價值流的 14% 到 16%（[15:10](https://www.youtube.com/watch?v=Se8jHLliLXE&t=910s)）。投影片顯示會議多的日子與被打斷的頻率，各自都超過 AI 省下的時間。他引 Goldratt：在不是瓶頸的地方省一小時毫無價值（[15:40](https://www.youtube.com/watch?v=Se8jHLliLXE&t=940s)）。

把 agent 用在寫碼以外的四個案例：

| 公司 | agent 做什麼 | 自報成效 |
|---|---|---|
| Morgan Stanley | 讀 COBOL、Perl 等舊程式碼，產出規格交給工程師，省掉逆向工程 | 口述一年約 300,000 小時；投影片寫每年超過 280,000 小時（其實不是年率，見「勿引用」） |
| Zapier | 站會摘要、新人上手等行政與協調 | 站會從每週五次減到兩次；新人約兩週上手（業界基準通常超過一個月）；每位工程師多創造約 15% 價值，公司徵才量是歷來最多 |
| Faire | PR 觸發的初步審查，結果留在 PR 留言，人仍要審實質內容 | 每週約 3,000 次 |
| Spotify | 事故發生時從 runbook 收集處置步驟與脈絡，貼進 SRE 的溝通頻道 | 投影片圖說稱平台處理 90% 的事故，口述沒有這個數字 |

Reock 把 Zapier 的例子稱為 "a throughput story"，不是用 AI 取代人頭。

## 強度與限制

- **利益關係**：DX 的產品就是收集這些資料的量測平台，框架與儀表板都出自自家。資料來自 DX 的客戶，不是隨機樣本；raw 沒有交代各指標的抽樣方式與回覆率。
- **7.76% 的適用範圍**：各指標中只有這項查得到[選樣條件](https://getdx.com/blog/ai-productivity-gains-more-modest-than-expected/)：AI 工具月活躍超過 75%、工程師超過 100 人，並排除有併購、上市等重大變動的公司，不能直接套到小團隊或剛導入 AI 的組織。
- **70% 不宜當目標**：同一研究的[公告](https://getdx.com/news/new-data-ais-impact-on-engineering-velocity-is-more-modest-than-expected/)寫第 90 百分位約增 44%，拿口述的 70% 當目標偏高。
- **數據性質**：感受類指標（自覺交付速度、可維護性、變更信心、小步交付）是問卷自評；PR 與部署是系統資料。全部是時間趨勢或 cohort 比較，沒有對照組，同期還有其他因素在變。
- **案例都是轉述**各公司自報的數字，閱讀頁註明沒有共同的評估方法，不能互相比較。
- **勿引用**：
  - 「多出貨 50% 的缺陷」。這是講者把「升 2 個百分點」對 4% 基準做的口頭換算，閱讀頁的編輯補充指出那是失敗變更的相對增幅，不是缺陷數。
  - Morgan Stanley 的 300,000 小時（與投影片的 280,000 不一致）與 Spotify 的 90%（只出現在投影片圖說）。280,000 小時也不是年率：2025 年 6 月的[報導](https://www.entrepreneur.com/business-news/morgan-stanley-builds-ai-tool-that-fixes-major-coding-issue/492697)轉述該公司主管，說的是工具上線五個月的累計（二手，公司自報、無算法）。
  - 「14% 到 16%」是講者的估計，原話帶 "maybe"，沒有說明算法。
  - Reock 順帶提到 METR 一項 16 名工程師的研究（生產力降約 19%、自覺升約 20%），並稱它 "flawed"。這組數字的但書見 [[AI-自主工作流的實證檢驗]]，該頁記錄 METR 已自認結果過時。

[[AI-產碼加速下的-review-瓶頸]] 主張先確認瓶頸位置再投資；Reock 的價值流估計與會議、打斷的比較圖是同方向的廠商數據，可當該頁的補充而非獨立驗證。PR 變大對人工審查的影響，[[Laurie-Voss-數據檢視-code-review-瓶頸]] 整理過單次審查行數上限的舊研究。跨場對照見 [[AI-Engineer-演講精華-產碼變快後的人與組織]]。
