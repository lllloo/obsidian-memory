---
title: AI Engineer 演講精華：模型變強後的 harness 與提示
description: 綜合兩場演講，對照模型變強後哪些提示與 harness 護欄該刪、哪些要為新任務加回，以及 runtime、權限、快取與 eval 為何留下
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://www.youtube.com/@aiDotEngineer/videos
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - context-engineering
  - agent-framework
---

# AI Engineer 演講精華：模型變強後的 harness 與提示

模型一代比一代強，上一代留下的 prompt 與 harness 護欄哪些該刪、哪些要留、哪些反而要加？這兩場都出自 AI Engineer New York 2026（2026-10-12 至 14），影片分別在 2026-10-20 與 2026-11-07 上架。Katz 從 harness 工程師的角度講，Martin 從 prompt 與 eval 的角度講；兩人都在介紹自家產品，數據各自獨立。以下的跨場判讀是本頁推論，未經實測。

| 場次 | 主要問題 | 留下的可檢查材料或做法 |
|---|---|---|
| [[Jediah-Katz-模型吃掉寫碼技巧後-harness-還剩什麼]] | 模型會寫碼之後，harness 哪些部分還有用 | runtime 與 context 兩層的分法、shim 觸發紀錄與自動開的刪除 PR、`subscriptions` 這類 primitive |
| [[Lance-Martin-舊提示讓新模型變貴變差]] | 舊 prompt 在新模型上要付多少代價，怎麼安全地改 | prompt audit 前後的成本與正確率、cache hit rate、train／test 分開的 hill climbing 紀錄 |

## 該刪的：替模型補弱點的指示與機制

兩場點名的刪除對象是同一類東西，只是一個在 harness、一個在 prompt：

| | Katz（Cursor 的 harness） | Martin（應用的 prompt） |
|---|---|---|
| 刪掉什麼 | 專門套用 edit 的小模型；教模型探索 codebase 與檢查工作的指示 | think step by step、double check your work、be maximally thorough、互相矛盾的規則 |
| 刪的理由 | 模型已內建這些動作，鷹架不再增加寫碼能力 | 新模型會照做，多花 token；矛盾規則讓它無所適從 |
| 有沒有量 | 引兩項外部研究，分數不因 harness 而有顯著差異 | 自建約 50 張工單的合成評測，投影片給了成本與正確率 |

兩場互補的地方在代價。Katz 只說這些鷹架不再加分；Martin 的投影片進一步記到留著會變貴（要求驗證兩次讓每張工單成本多 48%）甚至變差（一組矛盾規則掉 9 個百分點）。Martin 的解釋是舊模型遵循指示的能力較弱，會忽略矛盾規則的其中一條，prompt 看起來還能用；新模型常被這種規則搞混，升級讓原本就在的問題現形。

Katz 提到 Anthropic 砍掉 Claude Code 大半 system prompt 當作風向之一；該事件的查證在 [[Claude-5-世代的指示精簡原則]]。

## 該加回的：新任務裡模型還不會的行為

兩場都沒有主張「越少越好」：

- **Katz**：Grok Bot 做的是通用知識工作，團隊反而在加新的 prompt 與護欄，對象是何時該先問再寄信、多久回報一次、怎麼記住使用者的習慣。
- **Martin**：降成本的 hill climbing 換到較便宜的 Sonnet 5 low 後表現下滑，是靠改 prompt 救回來的。他也說遷到 Haiku 時是否需要較明確的指示，自己不確定。

本頁的推論：刪除的對象是「教模型怎麼想、怎麼檢查」的通用指示，加回的對象是「這個任務的邊界在哪」的具體規則，後者模型無從自己得知。Katz 的資料飛輪把兩者接成一個循環：今天為新任務加的護欄，等模型學會後也會輪到被刪。兩位講者都沒有直接做這個區分，這是從兩場的例子歸納的。

## 留下的：模型權重管不到的地方

Katz 列了三項模型吸收不了的責任，Martin 的後半段剛好各給了一個具體設計：

| Katz 的分類 | Katz 的理由 | Martin 的對應做法 |
|---|---|---|
| 基礎設施與 runtime | 任務拉長到幾小時、幾天，筆電會睡 | session log 獨立於 harness 與 sandbox、append-only；任一方死掉都能重開並從 log 復原 |
| 信任與安全 | 給模型全部 API key 也能解題，但不能這樣上線 | secret 放 vault，Claude 能引用但看不到值 |
| 效率 | harness 之間分數相近，成本差很多 | 快取前綴由不變到常變排序；有 eval 時搜模型與 effort 的組合 |

效率這一項兩場的證據強度不同。Katz 說調了 cache hit rate、token 效率與 model mix，口述沒有數字；Martin 給了做法與內部 benchmark 的上限（成本最多降 72%，來自原本沒用好快取的 harness）。同一方向的另一組量測見 [[Philipp-Schmid-刪掉九成-harness-反而更好]]，該頁同樣主張 harness 不能只比準確率，要看每題 token 與成本。

Katz 的「分數相近、成本差很多」引用時要加兩個條件：

- **分數相近不能推到所有模型與 harness**：一份 SWE-bench 稽核看到同一模型換 scaffold，分數最多差 29.8 個百分點（[arXiv 2609.17394](https://arxiv.org/abs/2609.17394)；單一 preprint、觀察性資料，不能認定因果，只核對摘要）。
- **刪到最簡不保證省錢**：Katz 引的 MLE 研究裡，極簡 harness 以 GLM 5.2 跑時推估每次 12.12 美元，約為 AiScientist 的 6.2 倍，因為單一 session 每輪重送全部 context（[arXiv 2609.40303](https://arxiv.org/html/2609.40303v1)；preprint，費用為推估，總成本仍以硬體為主）。修 bug 這類寫碼題則相反，幾個模型平均下來，Claude Code 的成本約為極簡的 Pi 的 2 倍（[HarnessTax](https://arena.ai/blog/coding-agents-harness-tax/)，SWE-bench Lite 抽 30 題）。

## 怎麼知道可以刪

兩場給的訊號來源不同：

- **Katz 看線上觸發紀錄**：每個 shim 觸發都記 log，bot 發現某個 shim 不再觸發就開 PR 提議刪掉。
- **Martin 看離線 eval**：升級時先用舊 prompt 在新模型上跑一次，再跑稽核後的版本，比較成本與分數。

本頁的推論：兩種訊號各有盲區。shim 不再觸發，可能只是近期流量沒遇到那種情況；eval 分數持平，可能只是題目沒涵蓋被刪指示保護的行為。Martin 自己對 eval 這一側提了警告：只收某個模型答錯的題、題目含糊、optimizer 過擬合，都會讓分數失真。兩種訊號一起用比較穩，但兩場都沒有示範合併使用。

## 拿來用的順序

1. 換模型時，先讓舊 prompt 在新模型上跑一次固定的題組，留下中間點，再清 prompt（Martin）。
2. 刪掉叫模型思考、重複驗證、加強語這三類句子；矛盾的規則只留一條或寫清楚適用條件（Martin）。
3. 檢查連續兩次請求的前綴在哪個位置開始不同，把會變的內容移到後面，再看 cache hit rate（Martin）。
4. 為補模型行為而加的臨時護欄集中登記、記錄觸發次數，定期看哪些不再觸發（Katz）。
5. 權限範圍、secret 隔離、花費上限、可復原的 session 紀錄不列入刪除清單（兩場）。
6. 接新類型的任務（對外寄信、長時間回報進度）時，預期要加新的指示，並照第 4 點登記，方便日後移除（Katz）。
7. 有 eval 之後再搜模型與 effort；沒有 eval 時 Martin 的起點是強模型配 low effort，不夠再調高。這是他的個人起點；2026-12-24 的[官方 effort 文件](https://platform.claude.com/docs/en/build-with-claude/effort)建議 Opus 5.5、Opus 5.6、Sonnet 5.6 從預設的 `medium` 起步，Fable 5.1 從 `high` 起步，確認品質撐得住才用 `low`。沒有 eval 就無法確認，照官方起點較穩。

這是本頁依兩場整理的建議順序，未經實測。同一次活動的其他主題見 [[AI-Engineer-演講精華-軟體工廠的規則與代價]]（Katz 只用一段帶過的軟體工廠是那批的主題）與 [[AI-Engineer-演講精華-隔離-coding-agent-與自架推論]]（沙箱與隔離是那批的主題）。較早一批談「模型變強時該拿掉哪些限制」的整理見 [[AI-Engineer-演講精華-判斷留給人的地方]]。
