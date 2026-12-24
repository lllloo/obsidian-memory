---
title: Dex Horthy 12-Factor Agents 把 agent 當一般軟體來寫
description: 工具呼叫只是 JSON 加程式碼，提示、context、狀態與迴圈都自己掌握，再把三到十步的小 agent 嵌進確定性流程
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/8kMaTybvDUw-12-factor-agents
published: 2025-07-04
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - agent-framework
  - context-engineering
---

# Dex Horthy 12-Factor Agents 把 agent 當一般軟體來寫

用框架做 agent，很快能到七、八成的品質；要再往上，就得鑽進七層 call stack 去查 prompt 是怎麼組出來的。Dex Horthy 在 [[AI-Engineer-Horthy-12-Factor-Agents]] 從這個經驗講起（[0:41](https://www.youtube.com/watch?v=8kMaTybvDUw&t=41s)）。這場是 2025 年 6 月的 AI Engineer World's Fair，同年 7 月上架，當時他任職 HumanLayer；文中的模型能力與 context 上限都是演講當時的狀態。

他的另一個例子是早期做的 DevOps agent：給它 Makefile、讓它跑 make 指令，結果建置步驟的順序全錯。他花了兩小時把 prompt 改到寫明每一步的確切順序，才想到同一件事寫成 bash script 大約 90 秒（[1:18](https://www.youtube.com/watch?v=8kMaTybvDUw&t=78s)）。

和一百多位創辦人與工程師談過後，他的觀察是 production 裡的 agent 多半沒那麼 agentic，大部分是一般軟體；做得好的團隊沒有整套重寫，而是把幾個還沒有名字的小做法加進既有程式（[1:46](https://www.youtube.com/watch?v=8kMaTybvDUw&t=106s)）。他仿照 Heroku 的 Twelve-Factor App 把這些做法整理成 [12-Factor Agents](https://github.com/humanlayer/12-factor-agents)。他先聲明這不是反框架的演講，而是給框架的功能願望清單（[3:06](https://www.youtube.com/watch?v=8kMaTybvDUw&t=186s)）。

## 演講講到的因子

演講沒有照順序講完十二條，下表只列有講到的；編號依投影片與口述，沒標編號的留空。

| 因子 | 內容 |
|---|---|
| 1 自然語言轉成工具呼叫 | LLM 最有用的能力是把一句話變成 JSON，例如把「幫 Terri 建一個 $750 的贊助付款連結」轉成結構化資料；拿 JSON 去做什麼是其他因子的事（[3:41](https://www.youtube.com/watch?v=8kMaTybvDUw&t=221s)） |
| 4 工具就是 JSON 加程式碼 | 他說加引號的「tool use」是有害的說法，因為聽起來像模型自己在跟環境互動；實際上是 LLM 輸出 JSON，確定性程式碼去執行，結果要不要餵回去由應用決定（[4:21](https://www.youtube.com/watch?v=8kMaTybvDUw&t=261s)） |
| 8 掌握控制流程 | 自己寫迴圈，才能決定何時 break、切換分支、摘要累積的 context，或先請另一個 LLM 評審再繼續 |
| 5、6 合併執行狀態與業務狀態 | 執行狀態是目前步驟、下一步、是否在等待、重試設定；業務狀態是訊息、工具呼叫與結果、待核准事項。兩者一起存，並提供 launch、pause、resume 的簡單 API |
| 2 掌握 prompt | 框架產生的 prompt 是好起點，但要過某個品質門檻，最後會逐個 token 手寫（[8:58](https://www.youtube.com/watch?v=8kMaTybvDUw&t=538s)） |
| 掌握 context 的組法 | 標準 messages 陣列只是一種表示法；可以把至今發生的事用自己的格式塞進單一則 user message |
| 9 把錯誤壓縮進 context | 工具失敗時把呼叫與錯誤放回去讓模型重試；拿到合法呼叫後清掉待處理的錯誤，摘要即可，不放整段 stack trace，並限制重試次數（[11:07](https://www.youtube.com/watch?v=8kMaTybvDUw&t=667s)） |
| 7 用工具聯絡人 | 把「問人」也做成一種工具呼叫，讓模型在輸出一開始就用自然語言的意圖表明是完成、要澄清、還是要找主管（[11:24](https://www.youtube.com/watch?v=8kMaTybvDUw&t=684s)） |
| 從任何地方觸發 | 讓人用 email、Slack、Discord、SMS 和 agent 往來，不必再多開一個聊天分頁 |
| 小而專注的 agent | 見下節 |
| 12 無狀態的 reducer | agent 本身不存狀態，應用擁有狀態並在每一步傳入 |

## 樸素的 agent 迴圈為什麼撐不久

樸素的寫法是：事件進來，問模型下一步，執行，把結果加進 context，重複到模型說做完。他說這在較長的流程行不通，主因是 context 越來越長（[6:25](https://www.youtube.com/watch?v=8kMaTybvDUw&t=385s)）。把兩百萬 token 塞給 Gemini，API 會回你東西，但控制並限制放進去的 token 數，結果會更緊、更可靠。閱讀頁註明這是他的實務主張，這場沒有 benchmark。

把迴圈拆開後，agent 是四個自己擁有的部分：決定下一步的 prompt、解讀 JSON 的 switch 陳述式、組 context 的方法、決定何時繼續或離開的迴圈。

狀態自己存的好處是長時間的工作可以中斷（[7:43 起](https://www.youtube.com/watch?v=8kMaTybvDUw&t=463s)）：agent 放在 REST API 或 MCP server 後面，呼叫長時間工具時把 context 序列化進資料庫；外部工作完成後帶著 state ID 與結果回呼，應用載回狀態、附上結果、再呼叫模型。模型不必知道背景發生過什麼。

他的 context 論點（[10:11](https://www.youtube.com/watch?v=8kMaTybvDUw&t=611s)）："LLMs are pure functions. Token in, tokens out, and everything, everything in making agents good is context engineering." prompt、memory、RAG、歷史紀錄最後都是進模型的 token。投影片的例子：同一段算術請求與工具呼叫，JSON 格式是 87 個 token，改用標籤格式是 57 個。

## Micro agent：三到十步，嵌在確定性流程裡

他認為行得通的結構是大致確定性的 DAG，裡面放很小的 agent 迴圈，每個三到十步（[12:33](https://www.youtube.com/watch?v=8kMaTybvDUw&t=753s)）。HumanLayer 的部署機器人是例子：

1. 確定性的 CI/CD 等 PR 合併、開發環境測試通過。
2. 部署 agent 提議下一步，例如先部署前端。
3. 人在 Slack 回「先部署後端」；這句自然語言被轉成下一步的 JSON。
4. 後端提案獲准、部署，再回頭部署前端。
5. 交還確定性程式碼跑 production 的端對端測試；失敗時交給另一個負責 rollback 的 agent。

模型變強以後怎麼辦？他的回答是界線會移動（[13:37](https://www.youtube.com/watch?v=8kMaTybvDUw&t=817s)）：從大致確定性的流程開始，把 LLM 撒進去，之後它可以接手更大的段落。他引用 NotebookLM 團隊成員的說法：找一件模型無法每次做對的事，靠工程把它做到可靠，就做出了別人沒有的東西。

工具方面他要的是 shadcn 式的腳手架，產出後程式碼歸開發者所有，而不是包住內部實作的 Bootstrap 式包裝（[14:45 起](https://www.youtube.com/watch?v=8kMaTybvDUw&t=885s)）。他認為框架該拿走的是周邊的難事，把 prompt、流程、token 這些 AI 本身的難題留給開發者。

## 強度與限制

- **利益關係**：HumanLayer 當時在做 agent 聯絡人的工具，因子 7 與結尾提到的 A2H 協定和自家產品方向一致；A2H 在這場只有一句帶過。HumanLayer 後來轉做 coding agent 協作平台，2026 年 11 月併入 Factory，代管服務已在 2026-12-04 [關閉](https://www.humanlayer.com/shutdown)；演講當時的 Python SDK 在 [PyPI](https://pypi.org/project/humanlayer/) 停在 2025 年 6 月。因子 7 的設計仍可採用，但聯絡人的管道要自己接（官方公告一手）。
- **數據性質**：全是實務觀察，沒有對照實驗。「談過一百多人」是自述；87 對 57 token 是單一示例。
- **數字不一致**：micro agent 的規模，口述是三到十步，投影片一張寫每個可有 10–100 個工具、只走 3–10 步，另一張寫約 100 個工具、20 步可以管理，口述也說了「hundred tools, twenty steps」。引用時註明出處。
- **勿引用**：repo 一兩個月約 4,000 顆星、社群曝光約 20 萬次（口述 two hundred K）、整天在 Hacker News 首頁，都是講者當場自述的熱度數字，和做法的效果無關。
- **可能已過時的類別**（2025 年的演講）：context 長度對可靠度的影響程度、function calling 與結構化輸出的實際行為、各框架是否仍隱藏 prompt、micro agent 該多小、`create-12-factor-agent` 與 A2H 的狀態。最後一項到 2026-12-24 仍沒有可安裝的成品：npm 與 PyPI 都查無 `create-12-factor-agent`，repo 裡只有自稱還要加工的 [template](https://github.com/humanlayer/12-factor-agents/tree/main/packages/create-12-factor-agent/template)，A2H 在[官方討論串](https://github.com/humanlayer/12-factor-agents/discussions/61)停在待完成的草稿，repo 最後一次 commit 在 2025 年 9 月 21 日。要用就複製 template 或照因子自己寫。

同一位講者一年多後的 [[Dex-Horthy-軟體工廠的十二條做法與反-slop-宣言]] 把對象從單一 agent 換成整條軟體工廠，沿用「確定性檢查包住模型判斷」的思路；他轉到 Factory 之後的工作坊見 [[Ross-Cefalu-與-Dex-Horthy-從提示轉向委派]]。跨場對照見 [[AI-Engineer-演講精華-agent-的建構原則與評估]]。「由簡入繁、可組合模式優於重框架」這條在 [[Agent-Harness-Engineering-框架綜述]] 列為 Anthropic 與 12-Factor Agents 同向的觀點。

同講者在本批的另外兩場：[[Dex-Horthy-用刻意壓縮-context-在既有程式庫解難題]]（2025 年 11 月）、[[Dex-Horthy-軟體工廠為何失敗與訓練訊號的缺口]]（2026 年年中）。三場依序是 agent 的程式結構、在既有程式庫的工作流程、對軟體工廠的警告。
