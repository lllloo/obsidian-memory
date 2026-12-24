---
title: AI Engineer 演講精華：agent 的工作環境與成本
description: 綜合四場演講，對照憑證在哪裡接上請求、哪些狀態要能分支、重複糾正怎麼變成工具，以及成本要算到整件任務
created: 2026-12-18
updated: 2026-12-24
verified: 2026-12-24
source: https://www.youtube.com/@aiDotEngineer/videos
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - agent-framework
  - coding-agent
---

# AI Engineer 演講精華：agent 的工作環境與成本

把一個 agent 從自己的筆電搬到團隊共用、可以連跑幾天的環境，要多準備什麼？這四場在 2026-12-06 至 09 日上架，講者分別來自 Google DeepMind、Vercel、Databricks 與 Baseten，都在介紹自家產品，沒有共同的對照實驗；以下的跨場判讀是本頁推論。

| 場次 | 主要問題 |
|---|---|
| [[Ivan-Leo-把反覆糾正變成檢查與工具]] | 人一再重複的糾正和步驟，該放進 lint、瀏覽器檢查還是腳本 |
| [[Owen-Kephart-用-eve-打造公司共用的-Slack-agent]] | 多人共用的 agent 用誰的權限、等待核准時怎麼不佔算力 |
| [[Ankit-Mathur-用分支環境讓-agent-平行試錯]] | 要讓多個 agent 平行試修法，哪些東西必須一起分支 |
| [[Philip-Kiely-coding-agent-的推論成本]] | 該派哪個模型、何時保留快取、GPU 最佳化怎麼算省 |

## 憑證在沙箱外才接上請求

三家平台各自走到同一個設計：agent 寫的程式碰不到真正的金鑰，請求離開時才由外部加上。

- Vercel 的 eve 把 agent loop 與憑證放主機行程，沙箱只收指令；沙箱要打 GitHub 時，方向是讓外部 proxy 代加憑證（演講當時講者說還在進行中）。2026-12-24 的現況：Vercel Sandbox 後端[已有正式文件](https://eve.dev/docs/concepts/security-model)，由沙箱的網路防火牆對指定網域代加認證標頭，金鑰不進沙箱。規則若含 `*` 全開，SSH 這類辨識不到網域的連線會[原樣放行](https://vercel.com/docs/sandbox/concepts/firewall)、不代加憑證，要擋就用不含 `*` 的允許清單（官方文件，未實測）。
- 上一批 [[CJ-Avilla-用權限上限與事後稽核限制-agent]] 的 Claude Managed Agents 在 egress 注入。
- [[Philipp-Schmid-用-Gemini-Managed-Agents-審查-PR]] 中，沙箱只讀到替代值，代理伺服器在目的地符合時才代入。

Kephart 補了一個上面沒談的維度：共用 agent 要依**當下發問者**取憑證，不能讓同一討論串的後來者繼承前一人的權限。

## 能放手試錯，前提是隔離

Mathur 把資料表、運算與權限一起分支，agent 才能改上游程式重跑而不碰正式環境；Leo 的每個遠端對話各有一台 VM。兩人都在追求同一件事：讓 agent 能試、能錯，而不需要每次實驗都找人核准。Mathur 也說明了邊界：被調查的服務若無法分支，能自由實驗的範圍就縮小。這是 [[單向門與雙向門-用可逆性決定驗證強度]] 的「先把單向門改成雙向門」用在 agent 實驗上。

agent 自己的狀態也算環境的一部分。Mathur 發現分出去的 agent 沒有原本的筆記與腳本就做得比較差；Kephart 用 durable workflow 讓 session 存活過機器；Leo 用每日口述筆記補上合併 PR 清單裡看不到的脈絡。

## 重複的事變成確定性工具

Leo 的門檻是「講到第三次」：程式慣例進 lint、操作流程用 Playwright 驗、熟悉的路徑寫成腳本再長成 CLI。這和上一批 [[AI-Engineer-演講精華-合併前的風險與權限]] 中 Jain 從審查留言萃不變量、Poehnelt 用 ast-grep 規則擋舊寫法是同一個方向。Leo 也提醒反方向：舊限制要定期重測，模型變強後可能已不需要，與 [[Philipp-Schmid-刪掉九成-harness-反而更好]] 一致。

## 成本與正確性都要看整體

- **路由**：Kiely 要預測整件任務的成本，不是每 token 價格；路由本身的延遲也要算進去。
- **快取**：簡單的追問可能該留給已有熱快取的貴模型；子 agent 要不要壓縮 context，看之後幾輪攤不攤得回。
- **算力**：Kephart 讓不需要跑程式的回合用輕量 serverless，不必每則訊息都喚醒沙箱。
- **最佳化**：Kiely 舉的假設例子裡，GEMM 快了三分之一、整個模型沒變快；他要求候選 kernel 通過端到端檢查。
- **評估**：Kephart 的 session 評估同時斷言「用了工具」與「要求了核准」，只看答案對會漏掉兩種錯。

## 搬上共用環境前的檢查清單

1. 金鑰是否在 agent 可讀的環境之外，由 egress 或 proxy 加上？
2. 共用入口是否依發問者取權限？
3. agent 要試錯的對象（資料、服務）能否分支或複製；不能的部分是否留給人核准？
4. 等待人回覆時，session 狀態是否存在持久儲存裡？
5. 加新工具或 skill 後，是否重跑既有流程的評估？
6. 成本比較是否以整件任務、含路由與快取為單位？

這份清單是本頁依四場整理，未經實測。模型變強後哪些限制該拿掉、哪些定義仍要人寫下，見 [[AI-Engineer-演講精華-判斷留給人的地方]]。
