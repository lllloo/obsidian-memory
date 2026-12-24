---
title: Mitchell Troyanovsky 用行為規格讓整間公司信任 agent
description: Basis 以銀行對帳為例，說明由公司定下 agent 的做法、寫成 behavior spec 逐次檢查，再用 fork 與模擬追查出錯的決策
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/JGtkTjn4120-why-ai-makes-you-100x-faster-but
published: 2026-11-04
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - evaluation
---

# Mitchell Troyanovsky 用行為規格讓整間公司信任 agent

用 Cowork、Codex 或 Claude Code 的人覺得自己快了很多，一般公司的生產力卻沒有漲十倍、百倍。Basis 共同創辦人 Mitchell Troyanovsky 在 [[AI-Engineer-Troyanovsky-100x-Faster-but-Not-Your-Company]] 從會計事務所講起（[0:43](https://www.youtube.com/watch?v=JGtkTjn4120&t=43s)）：所長不知道最基層的人今天在做什麼，仍然信任每月的結帳，靠的是公司定下的流程。Basis 做的是給會計事務所用的 agent，這場講他們怎麼把同一種信任搬到 agent 身上。

## 人人發一個 agent 會開出兩個缺口

[3:34](https://www.youtube.com/watch?v=JGtkTjn4120&t=214s) 起：

| 缺口 | 問題 | 要達到的狀態 |
|---|---|---|
| Competency gap | coding agent 式的產品把複雜度丟給使用者：要管 skill 與 memory、判斷何時用、對 agent 有 theory of mind。Troyanovsky 說絕大多數知識工作者不會這些 | 簡單：像交代同事一樣交代工作 |
| Process gap | 每個人自訂 agent，等於每個人自己決定公司怎麼做事；流程應該由資深主管往下定 | 可靠：做法一致，連做不到的地方也一致 |

他強調目標不是每次都對（[6:00](https://www.youtube.com/watch?v=JGtkTjn4120&t=360s)）。人也會錯；一個今天像專家、明天漏掉基本步驟的 agent，比一個能力有限但穩定的 agent 更難放進團隊。

## Opinion：替使用者定下做法

「讀一份 PDF」有很多做法（[6:48](https://www.youtube.com/watch?v=JGtkTjn4120&t=408s)）：直接丟給 VLM、寫 Python 呼叫開源 OCR、用專門的 OCR 服務、OCR 後讓 VLM 檢查、五個或一百個 VLM 取最佳。只說「擷取 PDF」，某一次結果可能不錯，但看不出下一次 agent 會選哪條路。Opinion 就是把這類影響結果的選擇定下來。投影片的例子：依檔名推斷文件類型，半結構化的走 OCR A、結構化的走 OCR B，OCR 可能漏掉表格或圖時再加一道較貴的視覺模型檢查，使用者不必選。

Opinion 從兩處來：

- **領域知識**（[7:45](https://www.youtube.com/watch?v=JGtkTjn4120&t=465s)）：做稅務時先讀一手來源（primary source）再回答會比較準，這不需要 eval 來證明。
- **使用者能接受的取捨**（[8:15](https://www.youtube.com/watch?v=JGtkTjn4120&t=495s)）：做簡報時先截圖檢查版面能抓到格式錯誤，但每份都多等一段時間。假設格式錯誤一百次才一次、使用者也能接受，就可以不檢查。這個比率是假設值。

## 有標準答案的 eval 涵蓋不到的地方

Outcome eval 可能有一百或一千個案例，正式環境卻有幾十萬種情況，任務越長、路徑越多（[9:06](https://www.youtube.com/watch?v=JGtkTjn4120&t=546s)）。沒有每條 trajectory 的標準答案時，仍然可以看 agent 有沒有照預期的做法走。這提供的是「行為有沒有延伸到沒測過的情況」的證據，不證明該次結果正確。

銀行對帳的例子（[10:18](https://www.youtube.com/watch?v=JGtkTjn4120&t=618s)）：帳上和銀行對帳單不一致時，agent 可以補一筆分錄讓數字打平（plug），也可以追查並解釋差異。Troyanovsky 要後者，也承認別的客戶可能要前者；真正不能接受的是這個月解釋、下個月補分錄。投影片的示例是差額 $412.06，原因是 OCR 讀錯一行。

把這條規則寫進 system prompt 不夠。投影片列出同時在影響決定的東西：月結 skill 寫著要讓餘額一致、review 工具只在餘額相符時通過、agent 有權限過帳、模型本身傾向追求通過。Troyanovsky 建議把 agent 工作時看到的所有 context 當成 "runtime training data"（[11:19](https://www.youtube.com/watch?v=JGtkTjn4120&t=679s)），每個 token 都會影響行為。

## 三個工具

| 工具 | 做法 | 限制 |
|---|---|---|
| Behavior spec（[11:49](https://www.youtube.com/watch?v=JGtkTjn4120&t=709s)） | 改 context 之前，先把最重要的幾條行為寫成獨立文件，放在 agent 讀的 prompt、skill、工具描述之外。審 trajectory 時問兩題：該情境有沒有出現？出現時有沒有照做？投影片示例由 model judge 比對：agent 過了一筆 $412.06 的調整、回報差異 $0.00，judge 以這筆調整沒有來源依據為由標記違規 | 只寫最重要的幾條；判斷的是有沒有照做，不是結果對不對 |
| Forking（[13:24](https://www.youtube.com/watch?v=JGtkTjn4120&t=804s)） | 找到 trajectory 中做出壞決定的那一點。在決定之後 fork，問 agent 為什麼這樣做；在決定之前 fork，改 context 讓它重新面對同一情況 | 雲端系統要連資料庫、當時的 prompt 與周邊環境一起重建，否則結果不同不能歸因到改動 |
| Simulation（[15:15](https://www.youtube.com/watch?v=JGtkTjn4120&t=915s)） | 在 coding agent 裡開一個 sub-agent 扮演正式環境的 agent，給它當時會看到的 system prompt 與 skill，描述情境後問它會怎麼做。先確認能重現原本的錯誤，再改 context 重問 | Troyanovsky 自己說保真度遠不如 fork，好處是便宜、快、不用建任何系統 |

Behavior spec 不必自己發明格式。Basis 與 Braintrust 在 2026-07-29（演講前約兩個半月）[公布了開放標準](https://www.braintrust.dev/blog/behavior-specs)，演講沒有提到：

- **檔案**：每份 spec 放在 `.agents/behaviors/<name>/BEHAVIOR.md`，frontmatter 必填 `name` 與 `description`，內文是自由格式的 Markdown。[規格](https://www.agentbehavior.dev/)建議依序想清楚意圖、證據、決策、執行、補救與失敗樣態。
- **判分**：spec 給審 trajectory 的人或 judge 看，不放進 agent 的 prompt。每份判成 true、false 或 NA，NA 代表該情境沒有出現，對應上表的兩個問題。
- **退場**：模型不靠額外指引也能穩定做到的行為，就把那份 spec 拿掉。

[Repo](https://github.com/braintrustdata/agentbehavior)（Apache-2.0）附撰寫 spec 的 skill、檢查檔案結構的 CLI 和可執行的 judge 範例。以上是發布方的官方文件，未實測；Braintrust 賣 eval 平台，文章也沒有給成效數據。

Fork 的價值在定位（[14:53](https://www.youtube.com/watch?v=JGtkTjn4120&t=893s)）：一段五小時、可能有一千次推論呼叫的 trajectory，只知道最後結果錯，很難找出是哪一步。投影片的示例把 $412.06 那個決定各重跑五次：改 skill 與改 prompt 都只是「有時」照做，改 review 工具（接受有來源依據或已標記待審的差異）後才每次照做。Troyanovsky 說 Basis 把 fork 做進內部系統之前，他靠 simulation 做了一年到一年半以上。

## 依紀錄與出錯代價逐步放權

[17:10](https://www.youtube.com/watch?v=JGtkTjn4120&t=1030s) 起：agent 可以從讀對帳單開始，證據累積後再做現金對帳，最後才是整個月結。Troyanovsky 用 PR 比喻審查深度的兩個軸：變更的 blast radius，以及你對作者能力的判斷。能力最弱的人改核心服務要細看，最強的人改內部文件可以少看。

有人會問：讓 agent 自由發揮，會不會找到更好的做法？他的回答是可能會，但 "Nobody wants their agent to move thirty-seven their tax return"（[18:10](https://www.youtube.com/watch?v=JGtkTjn4120&t=1090s)）。事務所要的是可靠、可擴大、員工知道怎麼配合的產出。

## 強度與限制

- **利益關係**：Basis 自己做的就是給會計事務所用、做法由廠商定好的 agent，演講拿來對比的是通用的 coding agent 式產品。
- **沒有成效數據**：沒有採用率、錯誤率，也沒有 behavior spec 上線前後的比較。$412.06、五次 fork 的結果表、模擬的三個打勾例子都是投影片示例，不是量測。
- **Model judge 沒有交代準確度**：演講沒有說 judge 的判定和人的判定有多一致。公開 repo 的稅務 judge 範例也只用[六條手寫的合成 trajectory](https://github.com/braintrustdata/agentbehavior/blob/main/examples/tax-research-behavior-eval/README.md) 校準，不是真實流量，要採用得先拿自己的人工判定比對。
- **勿引用**：「生產力漲了一百倍」是講者對自己的估計，原話是 "maybe a hundred x"；「格式錯誤一百次一次」是假設值。

Model judge 當檢查者的風險，[[Saloni-Gandhi-與-Ziwei-Guo-先驗證-judge-再讓-agent-自改]] 有反面材料：LinkedIn 拿人工審查對 judge，發現它最常在低分一側出錯。Fork 需要連資料與環境一起複製，[[Ankit-Mathur-用分支環境讓-agent-平行試錯]] 講的是這層基礎設施。審查深度看 blast radius 的另一種拆法見 [[Itamar-Friedman-用合併風險決定誰來審]]；該場反對讓寫碼的 agent 自評風險，沒有把作者的過往紀錄當成一個軸。跨場對照見 [[AI-Engineer-演講精華-產碼變快後的人與組織]]。
