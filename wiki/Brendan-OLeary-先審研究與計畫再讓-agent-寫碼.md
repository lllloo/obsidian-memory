---
title: Brendan OLeary 先審研究與計畫再讓 agent 寫碼
description: 把 agent 當成博學但常自信犯錯的新人，整理 context 的四種處理、研究計畫實作三階段，以及模式、指示檔、skill 與 MCP 的取捨
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/BEKc4P87XKo-agentic-engineering-working-ai-not-just-using
published: 2026-04-08
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - context-engineering
  - mcp
---

# Brendan OLeary 先審研究與計畫再讓 agent 寫碼

「AI 讓我寫得比較快」回答不了三個問題：你交出去什麼、自己留什麼、怎麼決定。Brendan O'Leary 在 [[AI-Engineer-OLeary-Agentic-Engineering-Working-With-AI]] 從這裡開場。這是 AI Engineer Europe 2026（2026 年 4 月）的演講，影片 4 月 8 日上架。他在 Kilo Code 任職，後半場用 Kilo 的功能示範，他說其中不少做法不限哪一個 agent。

## 把 agent 當成哪一種同事

交付單位在幾年內變了三次：2020 年代初的 autocomplete 是交出半行程式、拿回建議的接續；2022 年的 copilot 是交出函式描述、拿回可能的實作；2025 年起的 agent 是交出一件任務，拿回檔案變更、測試結果，可能還有 PR。

他建議的心智模型是 "an energetic, enthusiastic, extremely well-read, often confidently wrong junior developer"（[3:09](https://www.youtube.com/watch?v=BEKc4P87XKo&t=189s)）：很快、不累、重寫六次也沒有情緒，但不知道你的業務脈絡，也不知道三個月前為什麼選了那個架構，所以會寫出 "technically correct and contextually wrong" 的程式碼（[3:47](https://www.youtube.com/watch?v=BEKc4P87XKo&t=227s)）。

他用自己早年當主管的事說明這是誰的責任（[9:06](https://www.youtube.com/watch?v=BEKc4P87XKo&t=546s)）。他用 Balsamiq 畫了 iPad 病史表單的線框圖，交給暑期實習生；幾週後拿回能動的原型，字型是 Comic Sans，笑臉佔位圖也原封不動，因為線框圖上就是那樣。他說錯在自己沒交代哪些是重點、哪些只是佔位（[10:20](https://www.youtube.com/watch?v=BEKc4P87XKo&t=620s)）。

## Context 的三個問題與四種處理

- **貴**：對話歷史每次請求都會重送成輸入 token。投影片的示例值是 10K tokens 約 $0.03，600K 是 $1.50 以上。
- **多了會變笨**：他說用量過了大約 50%，品質可能下降（[5:26](https://www.youtube.com/watch?v=BEKc4P87XKo&t=326s)）。常駐開啟的 MCP server 是常見的來源。2026-12-24 的 [Claude Code 官方建議](https://code.claude.com/docs/en/best-practices.md#what-you-can-stop-doing)已把「積極管理 context」列為可以放下的舊習慣，因為多數現行模型有 1M 視窗又會自動壓縮；但換任務仍值得 `/clear`，答案較好也較便宜。所以「一個 session 一件事」照做，不必死守 50%（廠商建議，未附量測）。
- **壞 context 會汙染後面全部**：混在一起的任務、過時的註解、agent 自己先前走錯的路，都會被當成事實繼續用。糾正它並不會把那段歷史移除。

四種處理（[7:11](https://www.youtube.com/watch?v=BEKc4P87XKo&t=431s)）：

| 動作 | 做法 |
|---|---|
| Persist | 耐久的資訊放在對話外：scratchpad、記憶檔、`AGENTS.md` |
| Select | 只帶進這一步需要的：用 `@` 指定檔案、關掉用不到的 MCP server |
| Compress | 除錯查出問題與解法後，把結論摘要下來；實作的 session 只需要結論 |
| Isolate | 不相干的任務分到不同 session 或 agent |

日常習慣是一個 session 一件事、盯著用量表。走偏時請目前的 agent 寫一份給接手者的摘要，**自己讀過並改掉不符的地方**，再用它開新 session。閱讀頁強調摘要本身是要審的交付物，否則只是把同一個誤解搬進較小的 context。

## Research、plan、implement

他把各種工作流整理在 path.kilo.ai，最常回到這一套（[11:19](https://www.youtube.com/watch?v=BEKc4P87XKo&t=679s)）。該站 2026 年 9 月起轉址到 Kilo 首頁，內容改看 [GitHub 原始檔](https://github.com/Kilo-Org/agentic-path/blob/main/src/content/docs/introduction/patterns/rpi.md)。他明說借自 Dex Horthy，並轉述為 "A bad line of research can potentially be hundreds of lines of bad code"（[13:17](https://www.youtube.com/watch?v=BEKc4P87XKo&t=797s)）。

| 階段 | 做法 | 他加的細節 |
|---|---|---|
| Research | 找出現有行為、相關檔案、既有寫法、資料流、edge case，產出研究文件給人審 | 用不能寫檔的模式做。Kilo 叫 Ask mode，只能聊天與讀允許的檔案（[13:45](https://www.youtube.com/watch?v=BEKc4P87XKo&t=825s)） |
| Plan | 列出要建或改的檔案、步驟與預期影響、範圍內外、要加的測試與驗證指令，寫成 plan file | 投影片還列了 rollback strategy。程式片段可放可不放 |
| Implement | 開新 session，只帶審過的計畫；逐步看變更、常 commit | 計畫夠清楚時，可以交給較小、較快或較便宜的模型（[15:54](https://www.youtube.com/watch?v=BEKc4P87XKo&t=954s)） |

他對三階段的分工有一句明確的排序：人的時間花在研究與規劃階段槓桿最高，困難的決定要在動手實作之前就寫明（閱讀頁原句 "The highest-leverage human work happens during research and planning."，講者口述見 [16:55](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1015s)）。

照做時別把時間花在逐行審長計畫。Horthy 在 2026 年 3 月的[演講](https://www.youtube.com/watch?v=YwZR6tc7qYg&t=529s)已修正自己的說法："don't read the plans. Please, read the code."，因為一千行計畫大約對應一千行程式碼，實作還會偏離計畫。他改成先審約 200 行的設計討論與只列簽名、型別的大綱，長計畫抽查即可，深入審查留給程式碼；11 月他又補充，模型變強後可能不再讀大部分程式碼，人改審計畫、設計或成果，但[目前仍依風險挑一部分審](https://www.youtube.com/watch?v=-NFMsM2y0Vk&t=1100s)（都是個人經驗，依機器字幕，沒有對照數據）。

實作階段他把本機的 Git 檢視當成第一輪 PR review，之後才送真正的 PR 給同事（[16:21](https://www.youtube.com/watch?v=BEKc4P87XKo&t=981s)）。閱讀頁把這個習慣整理成一串指令：`git status --short`、`git diff --stat`、`git diff`，看完用 `git add -p` 只挑要的片段，再用 `git diff --cached` 確認下一個 commit 的內容。這串指令是編輯補充的具體化，不是投影片原文。

## 設定：模式、指示檔、skill、MCP

| 層 | 用途 | 內容 |
|---|---|---|
| Modes | 決定目前的角色 | Ask 對應研究、Architect 對應規劃、Code 對應實作 |
| `AGENTS.md` | 每次都要的專案指引 | 怎麼 build 與測試、慣例、commit 前要檢查什麼；保持精簡 |
| Skills | 需要時才載入的流程 | 例如做 changelog 這類重複性的程序 |

現行 Kilo 把 modes 改稱 [agents](https://kilo.ai/docs/code-with-ai/agents/using-agents)，Architect 對應現在的 plan，只能編輯 `.kilo/plans/` 裡的計畫檔，正好符合規劃階段不改碼的要求（官方文件，2026-12-24）。

他口頭把 skill 的檔名說成 `SKILLS.md`（[19:35](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1175s)）；閱讀頁的編輯補充指出 Agent Skills 規格用的是單數的 `SKILL.md`。

自動核准要分開決定：讀工作區內與工作區外、讀檔與跑測試或其他工具，各自放多寬。他建議從自己看得懂的權限開始，再依經驗調整。

MCP 的取捨（[24:13](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1453s)）：只做前端時還開著 Postgres MCP，工具說明白佔 token，還可能暗示 agent 去動資料庫，該關掉。編輯補充提醒，工具說明佔多少 context 取決於 client 的載入策略，不是每種實作都要預先付這筆成本。

內部平台 API 不一定要自建 MCP server：

| 手上有什麼或需要什麼 | 接法 |
|---|---|
| 已有 API 規格 | 直接給 OpenAPI 或 Swagger 規格 |
| 穩定、需要本地可讀的文件 | Markdown 放進 repo |
| 資訊常變 | 讓 agent 每次去抓參考網址 |
| 跨多步驟、多系統的流程 | 才考慮自建 MCP server |

最後一個做法是把人和 agent 的工作分開：agent 在另一個 Git worktree 改，改完當成獨立的 PR 來審，像審新人的 PR 一樣（[25:22](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1522s)）。收尾建議是 "pick a tool and get lots of reps"（[26:16](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1576s)），靠次數校準哪些事能信任模型。

## 強度與限制

- 講者在 Kilo Code 任職，自述做 developer relations。後半場是 Kilo 的模式、指令與 roadmap 介紹，結尾請聽眾試用。
- 沒有成效數據，全場是做法整理與個人經驗。research、plan、implement 與「AI 放大你做過的思考」兩處都來自 Horthy。
- 開場的「九成工程師用過 AI 工具、約一半固定使用」：閱讀頁寫明講者沒有指出調查來源。投影片另引 Google DORA 報告的 90%，對象是在工作中使用 AI 的 tech workers，和口述的對象不同，兩個數字不要混用。
- 勿引用為量測：他轉述 Armin Ronacher 靠機器協助每天多出超過 30% 的時間（[4:01](https://www.youtube.com/watch?v=BEKc4P87XKo&t=241s)），閱讀頁註明沒有量法與任務拆解。
- 50% 是他用的警戒點，閱讀頁註明未經證實、也不保證跨模型適用。成本數字是投影片示例，不是任何模型的報價。
- 產品資訊會變：閱讀頁的編輯補充記錄，他在結尾提到的 KiloClaw 在 2026-08-28 查核時文件已標為 end of life、不收新用戶；之後 Kilo [以產品已停止為由](https://github.com/Kilo-Org/kilocode/pull/14658)把它移出公開文件，舊連結會轉到入門頁。Kilo 的模式名稱與功能以官方文件為準。

## 相關頁面

- [[Dex-Horthy-用刻意壓縮-context-在既有程式庫解難題]] 是這套三階段的出處。Horthy 當時的門檻是約 40%，原話分了三級：壞程式碼一行、壞計畫一百行、壞研究整件事走錯；O'Leary 把它合成一句。
- [[Coding-agent-指示檔與規則載入機制對照]] 整理各家工具的指示檔階層與條件載入，可用來把本場「全域、工作區、模式」三層規則對到自己用的工具。
- [[Sarah-Simionescu-讓-agent-找得到工具並跨-app-帶資料]] 談接上大量 MCP server 之後的問題，從工具搜尋的方向處理本場「用不到就關掉」想解的同一件事。
- 跨場對照見 [[AI-Engineer-演講精華-規格-規劃與軟體基本功]]。
