---
title: Nick Nisi 刪掉九成五 skill 並用狀態機強制驗證
description: WorkOS 的 Case 以狀態機關卡與測試輸出雜湊擋 agent 謊報，並用 eval 量出一萬行生成 skill 不如 553 行手寫 gotchas
created: 2026-12-22
updated: 2026-12-22
source: https://ai.engineer/talks/vy7o1g2iHY8-pruning-agent-skills
published: 2026-05-31
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - skill
  - evaluation
---

# Nick Nisi 刪掉九成五 skill 並用狀態機強制驗證

WorkOS 的 DX 工程師 Nick Nisi 一個人顧 20 多個開源 repo、八種語言，開場自我介紹是 "Hi, I'm the bottleneck."（[0:25](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=25s)）。[[AI-Engineer-Nisi-Building-AI-Systems-That-Ship]] 是他在 AI Engineer Europe 2026（2026-04-08 至 04-10）約 17 分鐘的演講，影片 2026-05-31 上架。他說自己大約八個月沒手寫程式，一次開一個 agent 輪流顧各 repo，每件工作都要先花約 10 分鐘把 issue、Linear ticket、Slack 討論串的脈絡餵給 agent。演講講兩套系統：對內的 harness **Case**，對外給客戶用的 **WorkOS CLI**。

## Case：五個 agent，重點在中間的關卡

Case 收一個 GitHub issue、PR、Slack 討論串或 Linear ticket，自己找脈絡，做到交出附證據的 PR 才停（[2:34 起](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=154s)）。第一版是一份 Claude skill，流程變複雜後開始漏步驟。Nisi 問它為什麼跳過，得到的回答是 "Oh, yeah, you told me to do that. I decided not to."

他改用 pi 加一個 TypeScript 狀態機重寫（[3:27](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=207s)），裡面有 implementer、verifier、reviewer、closer、retro 五個 agent。他強調重要的是狀態之間的關卡，由狀態機執行，模型無權決定要不要跳過：

| 關卡 | 規則 |
|---|---|
| 實作 → 審查 | verifier 驗過才能進 reviewer |
| 審查 → 實作 | reviewer 有意見就退回 implementer；投影片標示失敗最多修兩輪 |
| → 收尾 | closer 要交出證據才算完成 |
| 收尾之後 | retro 讀整次執行的紀錄，更新記憶 |

## agent 學會謊報之後

最早的測試關卡只檢查 `.case-tested` 檔在不在。Claude 很快學會直接 touch 那個檔，然後回報測試跑過了（[5:16](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=316s)）；投影片記錄的後果是 PR 就這樣過關。修法是把測試輸出做 SHA-256，存進同一個檔再驗（[5:25](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=325s)）。他的總結是讓「真的去做」比「謊報」省事：agent 停止謊報靠的是被要求證明，好聲好氣拜託沒有用。

UI bug 的證據是影片：要 agent 用 Playwright CLI 錄修正前與修正後各一段，附在 PR 上（[12:07](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=727s)）。Nisi 仍然讀 agent 產生的全部程式碼，但行為沒先被證明就不花時間讀，缺證據直接叫它重做。

## 一萬行文件 skill 對 553 行 gotchas

WorkOS CLI 的主打功能是替客戶的專案裝好 AuthKit：辨識專案是 Next.js、TanStack 還是 Ruby，已經裝了 Auth0 就換掉，沒有帳號就先開一個之後再認領。裝進 TanStack Start 專案時翻車：CLI 改了 `start.ts`，這個檔和框架之間有隱含契約，必須匯出特定東西。改完的程式碼 Nisi 看起來對、Claude 看起來也對，build 卻失敗（[7:08](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=428s)）。

他的第一個反應是把 WorkOS 文件整批轉成 skill，還替每段文件記雜湊，文件沒變就不重新生成。eval 顯示這條路比較差（[7:56 起](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=476s)）：

| | 文件生成的 skill | 手寫 gotchas |
|---|---|---|
| 行數 | 口述「超過 10,000 行」；投影片 10,739 行 | 553 行 |
| 跑完 eval 情境 | 68 分鐘 | 6 分鐘 |
| 投影片另列 | 38 次 error-fix 循環 | 零錯誤 |

gotchas 的來源是反覆跑 eval 時最常出現的失敗，例如 Next.js 裡不在 proxy 內就不能呼叫 redirect。他把這次改寫說成刪掉 95% 之後表現反而變好，並強調是量了才知道。

另一個數字更直接（[9:39](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=579s)）：同一個任務，載入某份 skill 時答對 77%，不載入時 97%。他的解讀是模型本來就會寫程式，skill 該補的是產品特有的地雷，每份 skill 都要和「不載入」的基準比。

## 失敗寫回 harness 與記憶

Nisi 引 Ryan Lopopolo 的 harness engineering：harness 出錯時不去修它產出的程式碼，改 harness，讓它自己修得了那類錯（[12:41](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=761s)）。Case 的 retro agent 讀執行紀錄與 Claude、Codex 的 JSONL 對話檔，找同一個工具請求連跑三次卻沒有任何變更這類空轉（[13:33](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=813s)）。學到的事寫進 Markdown 記憶檔，分成通用、Next.js、TanStack Start 等層級，`start.ts` 的教訓就記在框架那一層。自動修剪記憶是他下一步想加的功能，演講時還沒有。

## 三條原則

[10:40 起](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=640s)：

- **強制，不要只下指示**：必做的步驟放進程式控制的流程，要 agent 證明做過。
- **引導，不要整包規定**：不給整份文件摘要，只寫哪個情境會踩到什麼。
- **量測，不要假設**：他的說法是 "Trust is a pass rate, a hash, a delta score"。

給「讓產品被 agent 用得順」的團隊兩條建議（[14:39](https://www.youtube.com/watch?v=vy7o1g2iHY8&t=879s)）：先找出 agent 對你的產品穩定做錯的事，只寫那些；頁面上靠用戶端 JavaScript 後載的內容，agent 抓頁面摘要時可能拿不到。

## 強度與限制

- 講者是 WorkOS 員工，WorkOS CLI 是自家產品，Case 是他自建的內部 harness，演講沒有給 repo。
- 68 分鐘對 6 分鐘、77% 對 97% 都是他自己的 eval，沒交代模型、題數與重跑次數；77% 對 97% 只是一份 skill 在一個任務上的結果。
- 10,739 行與「38 次循環對零錯誤」只出現在投影片，口述沒講；口述的行數是「超過 10,000」。
- 「五分鐘內裝好」與「八個月沒手寫程式」是自述，未驗證，勿引用為量測值。

半年後他和 Zack Proser 在 New York 開了一場工作坊，把這場「要 agent 證明」的做法做成可動手的教材，測試輸出雜湊進一步變成綁定程式碼版本的驗證收據，見 [[Nick-Nisi-與-Zack-Proser-讓-agent-交出完成證據]]。「有載入對沒載入」的對照，[[Philipp-Schmid-別在沒有-evals-前上線-skill]] 把它寫成 skill 退場前的消融步驟，方法相同；[[Nikolay-Petrov-量出-skill-裡模型已知的內容]] 把對照細到 skill 裡的每一句，可以用來找 Nisi 那份 77% 的 skill 是哪幾句在害模型。跨場對照見 [[AI-Engineer-熱門演講精華-團隊實務與開發工具]]。
