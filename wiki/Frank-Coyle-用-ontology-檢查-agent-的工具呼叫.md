---
title: Frank Coyle 用 ontology 檢查 agent 的工具呼叫
description: 在 agent 迴圈的工具執行前後各設一道檢查，再用共用詞彙、ontology 與知識圖譜提供可推論、可驗證的領域規則
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/438fSpJ-FjE-ontologies-as-guardrails-agents
published: 2026-11-29
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - knowledge-graph
---

# Frank Coyle 用 ontology 檢查 agent 的工具呼叫

agent 送出的退款 tool call 格式完全正確，訂單編號、金額、理由三個欄位都有值，卻可能每一項都違反公司規則。UC Berkeley 的 Frank Coyle 在 [[AI-Engineer-Coyle-Ontologies-as-Guardrails-for-Agents]] 講兩件事：檢查該插在 agent 迴圈的哪裡，以及「合法的訂單、顧客、退款」這些定義要從哪裡來。Coyle 把這個組合叫 neurosymbolic AI：模型在裡面做機率式推理，邏輯約束放在模型外面（[2:45](https://www.youtube.com/watch?v=438fSpJ-FjE&t=165s)）。

## 迴圈裡有兩個檢查點

Coyle 把 LLM 比作「盒子裡的大腦」：token 進、token 出。embedding 把意義放在高維空間（Coyle 舉 4,096 個數字的向量為例），生成合理的接續不代表查過事實。風險出現在外面的程式照著輸出去執行、把結果餵回去、再讓模型選下一步。

[7:27 起](https://www.youtube.com/watch?v=438fSpJ-FjE&t=447s)把 `while` 迴圈攤成資料流。應用程式先看模型的 stop reason：答完了、token 用完了，還是要求用工具。只有 `tool_use` 走執行分支，這條分支上有兩個位置：

| 位置 | 檢查什麼 | 示例工具 |
|---|---|---|
| 工具執行前 | 模型提出的參數形狀對不對 | Pydantic |
| 工具執行後 | 回傳結果對照領域的事實與規則是否說得通 | 以 ontology 為基礎的檢查 |

工具會改動外部狀態時，要阻止動作的檢查只能放在執行前。迴圈是別人寫的時候（Coyle 以 Claude Code 為例，[11:35](https://www.youtube.com/watch?v=438fSpJ-FjE&t=695s)），用 hook 接事件：`UserPromptSubmit` 處理進來的請求、`PreToolUse` 看參數、`PostToolUse` 看結果。Coyle 提醒可用事件會隨版本變動，以官方文件為準。hook 只決定「何時」檢查，檢查的內容還是要自己定義。

`PostToolUse` 擋不住結果：回傳 `decision: "block"` 只會在結果旁附上理由，Claude 仍讀得到原始輸出，要換掉得用 `updatedToolOutput`；而且工具已經跑完，檔案與外部系統的變更不會撤回（[官方文件](https://code.claude.com/docs/en/hooks)，2026-12-24 查，未實測）。會造成損失的規則要放在 `PreToolUse`。

## 先吵完熱狗算不算三明治

[14:07](https://www.youtube.com/watch?v=438fSpJ-FjE&t=847s) 的故事：烤肉時忘了買熱狗麵包，改用兩片吐司夾，夫妻差點吵翻。在三明治店點牛肉三明治卻拿到熱狗，客人會生氣。定義訂得太寬，檢查實作得再好也會放行客人不要的替代品。Coyle 建議的四步：

1. **詞彙表與分類**：命名概念、記同義詞。各團隊可以保留自己的用字，但要同意指的是同一件事。
2. **ontology**：把類別、屬性、關係定義到軟體能推理的程度。
3. **知識圖譜**：填入實際的人、商品、訂單。
4. **執行約束**：用定義與事實檢查 agent 提出或回傳的東西。

詞彙的來源有兩個方向：請內部專家由上而下講規則，再從客戶提問由下而上找專家漏掉的用語。能借就借（Coyle 稱為 ontology pick and roll）：FOAF 描述人與社交關係、Schema.org 有訂單與顧客、SKOS 組織概念階層、PROV-O 把來源拆成 entity、activity、agent。Coyle 自製的 [OntoExplorer](https://www.codesupreme.ai/ontologies) 輸入領域描述後列出相關的既有詞彙表，示例中 FOAF 有 12 個相關詞。閱讀頁補充：筆數只是起點，詞義合不合用仍要懂業務的人判斷。

## 一筆訂單能推出什麼

[20:34 起](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1234s)的例子：`EliteCustomer` 是 `Customer` 的子類，`Customer` 是 `foaf:Person` 的子類；`orders` 的 domain 是 `Customer`、range 是 `Product`。只寫入一句事實「Ana 訂了一個馬克杯」（閱讀頁的三元組寫成 `Anna orders Mug`）：

| 推出的陳述 | 依據 |
|---|---|
| Ana 是 Customer | RDFS domain |
| Mug 是 Product | RDFS range |
| Ana 是 Person | 子類階層 |
| Mug orderedBy Ana | OWL inverse（要另外宣告） |

投影片說 RDFS 推出三句，閱讀頁的圖把 OWL inverse 也算進去共四句。推不出 Ana 是 EliteCustomer，子類關係只往上走。OWL 還能宣告 transitive（Denver 在 Colorado、Colorado 在 USA，所以 Denver 在 USA）與 functional。`orders` 這個屬性本身也能當主詞，記錄誰定義、何時建立、來源為何。

**推論和驗證會給出不同結果**：functional 屬性遇到兩個名字，OWL 推論成兩者是同一個體（`owl:sameAs`）；SHACL 的 max count 則把它標成違規。宣告 domain 與 range 也不會擋下缺欄位的紀錄，要擋就得另寫驗證。

## 依主張選檢查

[24:19 起](https://www.youtube.com/watch?v=438fSpJ-FjE&t=1459s)的退款例子，投影片上各有一個被擋下的案例：

| 工具 | 回答的問題 | 投影片示例 |
|---|---|---|
| Pydantic | 輸入格式對嗎 | 訂單編號 91 缺 `A-` 前綴、金額 900 超過 500 上限、理由 changed mind 不在允許清單 |
| SHACL | 圖資料的形狀對嗎 | 退款必須剛好對應一筆訂單、理由限 Damaged 或 WrongItem；agent 沒給訂單又用 ChangedMind，兩項違規 |
| SPARQL | 這個主張和圖一致嗎 | agent 說 Raj 下了訂單 A-91，`ASK` 查到下單者是 Ana，擋下 |
| SWRL | 政策規則的條件成立嗎 | refund7 是 Elite 顧客且商品損壞，可自動核准；refund9 沒有 AutoApproved 事實，轉人審 |
| ODRL／PROV-O | 誰可以做、實際誰做的 | 稽核者從 refund7 追到 run 42、執行的 refund agent 與所依據的 refundPolicy |

SPARQL 那格有個容易誤用的地方：圖裡查不到紀錄時 `ASK` 也回 false，這代表「不知道」，不代表主張被否定。

SWRL 的地位和 SHACL 不同：[SWRL](https://www.w3.org/submissions/SWRL/) 只是 2004 年提交給 W3C 的提案，W3C 註明不代表背書；[SHACL](https://www.w3.org/TR/shacl/) 是正式的 W3C Recommendation。W3C 正在訂的規則語言 [SPARQL-RL](https://www.w3.org/TR/sparql12-rl/) 到 2026-12-22 仍是草案。講者的[工作坊 notebook](https://github.com/frankc/compass_ai/blob/main/guardrails_SOLUTION.ipynb) 示範同一條規則可改寫成 SPARQL `CONSTRUCT`，沒有 Java 環境也能跑。

## 強度與限制

這是教學型演講，沒有任何攔截率、誤擋率或推論延遲的量測；退款案例全是投影片示例值。OntoExplorer 與 CodeSupreme 是講者自己的工具與網站。五種檢查工具講者口頭只各帶一句（講到這裡時說時間快用完了），表中的細節來自投影片說明。ontology 的建置與維護成本、reasoner 放進迴圈後的效能，演講都沒有處理；檢查失敗後該重試、拒絕或轉人，閱讀頁明說留給應用程式決定。投影片把顧客寫成 Ana，閱讀頁寫成 Anna，是同一個例子。

規則放在模型外面這個方向有外部數據支持：[2026 年的研究](https://arxiv.org/abs/2604.15579)分析三個 agent benchmark 的安全需求，74% 可以用程式邏輯強制執行，其中 95% 只需要簡單檢查，例如退票前確認申請人就是票主（單一 preprint；測的不是 SHACL 或 OWL）。據此推論，可以先做執行前的參數與權限檢查，剩下的規則再評估要不要建 ontology。

hook 各 type 實際能回傳什麼（能不能擋、能不能改寫輸入）見 [[Claude-Code-Hook-能力邊界]]，那頁的限制決定了 `PreToolUse` 檢查做得到的範圍。[[Rajath-Kotyal-規格先驗再交給-agent]] 同樣把自然語言規則轉成形式邏輯，但檢查對象是交給 agent 之前的規格，Coyle 檢查的是執行期的每一次工具呼叫，兩者可以前後接。跨場對照見 [[AI-Engineer-演講精華-領域規則與文件脈絡]]。 同一位講者同年年中在 World's Fair 有兩場較早的演講：[[Frank-Coyle-用-RDFS-與-OWL-替-agent-迴圈設護欄]] 談 ontology 檢查，那份 raw 還沒出現 SHACL 與 hook；[[Frank-Coyle-從-CCA-考題情境學-agent-工程的反模式]] 用認證考題情境講 agent 迴圈。
