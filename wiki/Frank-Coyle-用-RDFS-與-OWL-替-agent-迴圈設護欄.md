---
title: Frank Coyle 用 RDFS 與 OWL 替 agent 迴圈設護欄
description: World's Fair 2026 的入門場：以圖描述領域、用 RDFS 推論與 OWL 約束，並在 agent 迴圈的工具執行後加一道 ontology 檢查
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/Sir59K8ZDPU-ontologies-for-agentic-systems
published: 2026-07-23
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - knowledge-graph
---

# Frank Coyle 用 RDFS 與 OWL 替 agent 迴圈設護欄

模型提出一個退款動作，誰來判斷它合不合公司的規則？UC Berkeley 的 Frank Coyle 在 [[AI-Engineer-Coyle-Why-Agentic-Systems-Need-Ontologies]] 的答案是把領域規則寫成 ontology，放在模型外面檢查。這是 AI Engineer World's Fair 2026（2026 年 6 月底至 7 月初）的 20 分鐘入門場，影片 2026-07 上架。閱讀頁對投影片的描述是 "the agent proposes, and the ontology permits"；Coyle 把這個組合叫 neurosymbolic AI，也就是神經網路接上規則系統與知識圖譜這類符號式 AI（[4:22](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=262s)）。

Coyle 不把幻覺當缺陷（[5:02](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=302s)）："People worry about hallucinations, but that's the feature." 模型本質是機率式的，會想像不存在的東西，所以不能當領域決策的唯一依據。

## 用圖描述領域

ontology 記三樣東西：實體、屬性、實體之間的關係。投影片的例子是顧客下訂單、訂單含商品、訂單可以退款。Coyle 偏好圖的理由是關聯式資料表加一種新資訊就要加欄位、重整結構（[5:38](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=338s)）。

| 建法 | 做什麼 | Coyle 的說明 |
|---|---|---|
| Top-down | 專家定義 purchase order、customer、customer representative 等概念與關係 | 這是八〇年代 expert system 的做法，當年的問題是無法擴展（[6:51](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=411s)） |
| Bottom-up | 從文件、評論與客戶互動抽出實體與關係 | 補專家沒列到的東西 |
| 借用既有詞彙 | Schema.org、FOAF、Dublin Core、DBpedia | 不必重新發明用語（[8:14](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=494s)） |

## RDFS 推論，OWL 約束

[9:18 起](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=558s)，Coyle 用幾個小例子說明圖上的規則能推出沒有明寫的事實：

| 機制 | 例子 | 得到什麼 |
|---|---|---|
| RDFS domain | `teaches` 的 domain 是 teacher；寫入 Bob teaches Scooter | Bob 是 teacher |
| 子類 | teacher 都是 person | Bob 是 person |
| RDFS range | `teaches` 的 range 是 student | Scooter 是 student |
| OWL transitive | Sue 是 Mary 的祖先，Mary 是 Anne 的祖先 | Sue 是 Anne 的祖先 |
| OWL functional | 父親只能有一個；Bob 與 BB 都被寫成 Jim 的父親 | Bob 與 BB 是同一個人（[11:21](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=681s)） |

這些推導與約束不存在圖裡，放在圖的旁邊（[11:53](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=713s)）；圖提供事實，規則決定哪些結論與領域模型一致。

## 檢查放在迴圈的哪裡

Coyle 先回顧 Böhm 與 Jacopini 的 sequence、conditional、loop（[12:42](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=762s)），說 agent 有了迴圈才補齊最後一塊。迴圈的風險有三個（[13:38](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=818s)）：跑不完、agent 互相對話後漂移、token 費用一路累積。

[14:39 起](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=879s)的 Claude agent 範例是一個 `while True`：

1. 模型拿到 prompt 與工具說明，只能提出要呼叫哪個工具、帶什麼參數。Coyle 替模型配的台詞是 "I'm just locked in this box"。
2. 應用程式看 `stop_reason`，是 `tool_use` 才去執行工具；投影片在執行前先用 Pydantic 檢查輸入。
3. 工具跑完後，把回傳資訊轉成 validator 能用的形式，對照 ontology（[16:45](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1005s)）。
4. 結果合理就繼續；不合理就退回模型，或找人介入（[17:32](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1052s)）。

Coyle 的口訣是 "Pydantic at the door, ontology at the ledger"（[18:23](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1103s)）：Pydantic 查參數型別，ontology 查結果合不合領域規則。型別正確只代表形狀對。他另外要求 agent 盡量沒有 side effect，先過 ontology，再去改資料庫（[18:32](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1112s)）。

## OWL 抓得到的三種錯

[19:12](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1152s) 的投影片把英文規則、OWL 宣告與會被抓到的錯誤並列：

| 錯誤 | 用哪種宣告 |
|---|---|
| 同一筆訂單退第二次款 | functional property（投影片） |
| 款項匯給客服人員而不是買家 | disjoint：customer 與 support rep 是互斥的類別 |
| 編出來的訂單狀態，例如 probably shipped | `owl:oneOf`：狀態只能是 paid、shipped、refunded |

下一張投影片把 reasoner 畫成驗證層：LLM 產生的 triple 對照 ontology 後，標記、拒絕或送去修正，檢查項包含 transitivity、inverse、asymmetry、disjointness 與 domain／range。講者口頭只帶一句，用建在 ontology 上的 reasoner 讓 LLM 不脫軌（[20:00](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=1200s)）。

## 強度與限制

- 教學型演講，沒有攔截率、誤擋率或延遲的量測；退款例子全是投影片示例。講者有自己的網站 codesupreme.ai。
- 時間不夠：OWL 那張表講者請聽眾自己看投影片，reasoner 流程來自閱讀頁對投影片的描述。
- functional property 在同一場有兩種用法沒有接起來：父親的例子是推論兩個名字指同一人，退款表卻把它當成擋下第二筆退款的檢查。推論結果怎麼變成拒絕，這場沒說。講者 2026 年 9 月上傳的[工作坊 notebook](https://github.com/frankc/compass_ai/blob/main/guardrails_SOLUTION.ipynb) 補了答案：RDFS 只補推論、不會擋，顧客自己核准自己的退款時，它只會推出這位顧客是員工；要擋得靠 SHACL。做法是 agent 先把打算做的動作寫成 triples，執行前併入知識庫推論，再用 SHACL 驗證，不合規就附理由擋下（講者教材，沒有攔截率量測，未實測）。
- ontology 檢查放在工具執行之後，靠 agent 先不產生 side effect 來保證來得及退回；工具本身就會改動外部狀態時怎麼辦，沒有處理。
- 勿引用：講者口述 Wikipedia 建立在一個叫 DBpedia 的 ontology 上（[8:50](https://www.youtube.com/watch?v=Sir59K8ZDPU&t=530s)）；閱讀頁沒有採用這句，只把 DBpedia 列為可參考的既有詞彙。方向其實相反：[DBpedia](https://www.dbpedia.org/about/) 是從 Wikipedia 等 Wikimedia 專案抽取結構化內容的社群計畫。
- ontology 的建置與維護成本、reasoner 放進迴圈後的延遲都沒有提。

同一位講者同年 11 月的後續場見 [[Frank-Coyle-用-ontology-檢查-agent-的工具呼叫]]：工具執行前後各設一道檢查的架構兩場相同，後續場新增的是用 SHACL 把 functional 屬性出現兩個值標成違規、用 Claude Code 的 hook 接上檢查，並講明要阻止動作的檢查只能放在執行前。同場次的另一場把同一個 `stop_reason` 迴圈放進認證考題情境，見 [[Frank-Coyle-從-CCA-考題情境學-agent-工程的反模式]]。規則改從成功的執行軌跡蒸餾、而非由專家先定義的對照，見 [[AI-Engineer-演講精華-領域規則與文件脈絡]]。跨場對照見 [[AI-Engineer-演講精華-記憶與領域知識]]。
