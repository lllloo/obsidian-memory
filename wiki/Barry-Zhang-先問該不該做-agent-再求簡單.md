---
title: Barry Zhang 先問該不該做 agent 再求簡單
description: 延伸 Building effective agents：用四項檢查決定要不要做 agent、只留環境、工具與提示三元件，並從模型看得到的 context 除錯
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/D7_ipDqhtwk-effective-ai-agents
published: 2025-04-05
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - agent-framework
---

# Barry Zhang 先問該不該做 agent 再求簡單

Anthropic 的 Barry Zhang 在 [[AI-Engineer-Zhang-How-We-Build-Effective-Agents]] 把他和 Erik Schluntz 合寫的文章〈Building effective agents〉濃縮成三句話（[0:51](https://www.youtube.com/watch?v=D7_ipDqhtwk&t=51s)）：不要什麼都做成 agent、保持簡單、站在 agent 的位置想。這場是 2025 年 2 月的 AI Engineer Summit，同年 4 月上架；文中提到的模型能力、token 預算與 context 大小都是演講當時的狀態。文章本身的整理見 [[Building-Effective-Agents-Anthropic]]，本頁只記演講多講的部分。

## 一、四項檢查：要不要做 agent

他先回顧三個階段：單次模型呼叫、用程式碼預先排好流程的 workflow、自己決定路徑的 agent。自主程度越高，能力、成本、延遲與出錯的後果一起上升。agent 在他的說法裡是用來放大複雜且有價值的任務，不該是每個用例的直接升級（[2:35](https://www.youtube.com/watch?v=D7_ipDqhtwk&t=155s)）。

| 檢查項 | 問的是什麼 | 不符合時 |
|---|---|---|
| 任務複雜度 | 問題空間是否模糊到畫不出完整決策樹 | 畫得出來就直接寫成 workflow，逐個節點最佳化 |
| 任務價值 | 探索花掉的 token 值不值得 | 每件任務預算約 $0.10 的大量客服，只夠 30,000 到 50,000 個 token，用 workflow 解掉最常見情境即可（[3:29](https://www.youtube.com/watch?v=D7_ipDqhtwk&t=209s)） |
| 關鍵能力是否可行 | 例如 coding agent 要能寫好程式、除錯、從錯誤恢復 | 有瓶頸不致命，但會讓成本與延遲成倍增加；縮小範圍、簡化任務再試（[4:16](https://www.youtube.com/watch?v=D7_ipDqhtwk&t=256s)） |
| 出錯的代價與能否發現 | 錯誤是否高風險又難察覺 | 可改成唯讀或多加人審，但這也限制了 agent 能放大的程度（[4:45](https://www.youtube.com/watch?v=D7_ipDqhtwk&t=285s)） |

寫程式四項都過：從設計文件到 PR 夠模糊、好程式碼有價值、當時的 Claude 已擅長流程中許多部分，而且輸出可以用 unit test 與 CI 驗證（[5:16](https://www.youtube.com/watch?v=D7_ipDqhtwk&t=316s)）。

## 二、保持簡單：三個元件加一個迴圈

他的定義是 "models using tools in a loop"（[5:47](https://www.youtube.com/watch?v=D7_ipDqhtwk&t=347s)），由三樣東西決定：

- **環境**：agent 運作所在的系統。
- **工具**：讓 agent 採取行動並拿到回饋的介面。
- **System prompt**：目標、限制與在這個環境裡理想的行為。

他說團隊是吃過虧才學到要簡單，前期的複雜度會拖垮迭代速度（[6:26](https://www.youtube.com/watch?v=D7_ipDqhtwk&t=386s)）。coding、computer use、search 三種 agent 在產品表面差很多，骨幹幾乎是同一份程式碼；環境由用例決定，真正要設計的只剩給哪些工具、prompt 怎麼寫。

行為穩定之後才做最佳化（[7:35](https://www.youtube.com/watch?v=D7_ipDqhtwk&t=455s)）：coding 與 computer use 快取 trajectory 降成本，search 把工具呼叫平行化降延遲，並把 agent 的進度呈現給使用者以建立信任。

## 三、站在 agent 的 context window 裡看

[8:04 起](https://www.youtube.com/watch?v=D7_ipDqhtwk&t=484s)：開發者常用自己的視角設計，agent 出錯時覺得不可思議。他提醒模型每一步只是對一小段 context 做推論，它對世界現況的全部認識就在那 10,000 到 20,000 個 token 裡（原話是 "ten to twenty k tokens"），值得把自己限制在同一段 context 裡，看它是否足夠且前後一致。

他用 computer use 示範：拿到的只有一張靜態截圖和一段寫得很差的任務說明；點下去之後，推論與工具執行期間等於閉上眼睛 3 到 5 秒摸黑操作，下一張截圖才知道成功了還是把電腦關了（[9:26](https://www.youtube.com/watch?v=D7_ipDqhtwk&t=566s)）。走過一次就知道 agent 缺什麼：螢幕解析度（才知道點哪裡）、建議的動作與限制（減少不必要的探索）。

另一個做法是直接問模型（[10:39](https://www.youtube.com/watch?v=D7_ipDqhtwk&t=639s)）：把 system prompt 丟給 Claude 問哪裡模糊、把工具說明丟進去看它會不會用、把整段 trajectory 丟進去問它為什麼做這個決定。他強調這不能取代開發者自己對 context 的理解。

## 他自己沒有答案的三題

[11:43 起](https://www.youtube.com/watch?v=D7_ipDqhtwk&t=703s)：

1. **預算意識**：workflow 的成本與延遲好控制，agent 不行；怎麼用時間、金錢、token 定義並強制預算仍是開放問題。
   - 現況（2026-12-24）：Anthropic 的預算機制軟硬不同。Managed Agents 的 [session budget](https://platform.claude.com/docs/en/managed-agents/budgets)（beta）是美元硬上限；Claude Code 的 [`--max-budget-usd`](https://code.claude.com/docs/en/cli-reference) 只在 print mode 生效；兩者都可能略為超出。Messages API 的 [task budget](https://platform.claude.com/docs/en/build-with-claude/task-budgets)（beta）只給模型參考，不會強制停止（官方文件，未實測）。
2. **自我演化的工具**：團隊已用模型改寫工具說明，他設想推廣成讓 agent 自己設計與改進工具的 meta-tool。
3. **多 agent 協作**：他個人預期「今年底前」production 會出現更多多 agent 協作，理由是好平行化、職責分離、sub-agent 能保護主 agent 的 context；未解的是 agent 之間怎麼溝通，當時的系統多半困在同步的 user／assistant 輪替。
   - 現況（2026-12-24）：Claude Code 的 [agent teams](https://code.claude.com/docs/en/agent-teams) 讓隊友直接互傳訊息並共用任務清單，但仍是實驗功能、預設關閉。官方文件提醒它的 token 用量明顯較高，循序任務或改同一個檔案時，單一 session 或 subagent 較有效（沒有成效數據）。

## 強度與限制

- **利益關係**：講者任職 Anthropic，例子以 Claude 為主；內容是設計原則，沒有推銷特定付費功能。
- **數據性質**：全場沒有實驗或對照數據。$0.10 對應 30,000 到 50,000 token 是當時價格下的示意換算；10,000 到 20,000 token 的 context 與 3 到 5 秒的等待是口頭描述，不是量測。
- **可能已過時的類別**（2025 年初的演講）：token 價格與預算換算、單步 context 的大小、哪些能力算瓶頸、computer use 的互動延遲，以及多 agent 協作的時間預測。三個開放問題在演講時是未解狀態，第 1、3 題的現況見上一節，第 2 題的進展要另查。
- **$0.10 現在買得到多少**（2026-12-24）：全算輸入時，Haiku 5.5 約 100 萬 token（prompt 不超過 10 萬 token 的費率），Sonnet 5.6 約 5 萬（依[官方定價](https://platform.claude.com/docs/en/about-claude/pricing)換算，未計快取與工具費）。輸出單價是輸入的五倍。用小模型時預算已寬鬆許多，要拿實際選用的模型重算，並確認它做得來。
- 閱讀頁把後三題標為開放的工程問題，不是已成立的 production 能力，引用時要保留這個限定。

跨場對照見 [[AI-Engineer-演講精華-agent-的建構原則與評估]]。他對多 agent 的樂觀預期，可對照 [[Context-優先與多-agent-的適用邊界]] 整理的代價與邊界；挑選 workflow pattern 的清單見 [[Agent-工作流-Pattern-藍本庫]]。

同講者同年 11 月與 Mahesh Murag 合講的一場見 [[Barry-Zhang-與-Mahesh-Murag-把領域專長包成-skill]]，主題從 agent 本身轉到用 skill 提供專長。
