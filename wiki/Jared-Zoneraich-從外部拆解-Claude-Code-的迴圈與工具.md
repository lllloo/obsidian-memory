---
title: Jared Zoneraich 從外部拆解 Claude Code 的迴圈與工具
description: PromptLayer 創辦人的第三方拆解：單一 while 迴圈、少量工具與 Bash、to-do 與 context 壓縮，並主張把嚴格要求收進可測的工具
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/RFKCzGlAU6Q-claude-code-works
published: 2025-12-27
parent: "[[wiki/01.index]]"
tags:
  - claude-code
  - agent-framework
---

# Jared Zoneraich 從外部拆解 Claude Code 的迴圈與工具

coding agent 從「跑不完一個任務」變成「值得為它改組工程團隊」，中間變了什麼？PromptLayer 共同創辦人兼執行長 Jared Zoneraich 在 [[AI-Engineer-Zoneraich-How-Claude-Code-Works]] 用約一小時講他的研究。這是 AI Engineer Code 2025（2025-11-19 至 22）的工作坊，影片 2025-12-27 上架。**這場是第三方的拆解，不是 Anthropic 的官方說法**：主持人開場就說未經 Anthropic 背書（[0:47](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=47s)），Zoneraich 也說自己和 Anthropic 沒有關係，全場多次強調是個人看法。

## 哪些說法來自哪裡

| 說法 | 依據的性質 |
|---|---|
| 主迴圈在內部叫 `N0`、非同步緩衝叫 `H2A` | 他對實作的分析；閱讀頁註明這些名稱不是公開介面，相關文章的拼法也不同 |
| context 用到約 92% 時開始壓縮 | 他的估計，原話是 "Ninety-two percent it seems like something like that"；沒有說明測的是哪一版。2026-12-24 的現況：官方文件已寫明門檻，而且不是固定百分比。原生 1M context 的現行模型預設在約 400K tokens 壓縮（實際約 367K），拿 92% 去推算會高估可用空間；可用 `/autocompact` 調整，其他模型與例外見[官方文件](https://code.claude.com/docs/en/model-config#default-auto-compact-thresholds) |
| to-do 規則只寫在 prompt、程式不檢查 | 他讀外流 system prompt 與工具說明得到的結論 |
| system prompt 的內容（回覆精簡、少寫註解等） | 網路上流出的 prompt（[32:03](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1923s)） |
| `think` 到 `ultrathink` 的 token 預算 | 投影片上的表；閱讀頁標為錄影當時的歷史資料，不是現行設定指引。2026-12-24 的現況：只剩 `ultrathink` 會被辨識，作用是加一段要求深入推理的指示，在支援的介面與較新模型上另把該輪 effort 提到 `xhigh`；`think`、`think hard` 只是一般文字，平時的推理深度改由 effort 等級控制（[官方文件](https://code.claude.com/docs/en/model-config#use-ultrathink-for-one-off-deep-reasoning)） |
| 權限與沙箱的流程 | 他的描述；閱讀頁另補 Anthropic 已有公開的沙箱文件。2026-12-24 的現況：Bash 沙箱預設關閉，要自己開；開了也只涵蓋 Bash、PowerShell、Monitor 執行的指令。官方明說它不是安全邊界，惡意 repo 可以繞過，要限制 Claude Code 本身得放進容器或 VM（[官方文件](https://code.claude.com/docs/en/sandboxing)） |

問答最後有人問 system prompt 是藏在伺服器還是就在本機的 JavaScript bundle 裡。他先猜是藏起來的，被追問後說 "I actually don't know that answer"，接著轉述在場的 Nico 說就在本機，並承認自己看的外流 prompt 可能是舊版（[1:03:46 起](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3826s)）。閱讀頁因此把整場的內部名稱與 prompt 細節定位為一次歷史性的調查。

## 他認為變好的原因

[5:47](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=347s)。兩件事：架構變簡單，模型變好；投影片把「better models」重複列了三次。他的一句話版本是 "give it tools and then get out of the way"（[6:24](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=384s)）。為了補模型弱點而寫的分類器、特例 prompt、路由分支，模型變強後就成了多餘的 scaffolding。他舉的對照是 Claude Code 執行時用 grep 搜尋，沒有把 embedding 索引放在架構中心；`CLAUDE.md` 則把專案慣例寫成人與 agent 都能改的 Markdown。

## 迴圈、工具與 context

**主迴圈**（[11:52](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=712s)）。只要模型還要呼叫工具，就執行、把結果交回模型、再問一次；沒有工具呼叫時把控制權還給使用者。工具出錯也當成結果交回去，由模型自己修正，不必為每種失敗另開分支。

**工具各有存在的理由**（依他看到的當時版本）：

| 工具 | 為什麼獨立成工具 |
|---|---|
| Read | 限制一次進 context 的檔案內容 |
| Grep／Glob | 重現開發者在終端機的搜尋動作 |
| Edit | 只表達要改的幾行，不重寫整個檔 |
| Bash | 組合指令、寫臨時腳本再刪掉 |
| Web search／fetch | 交給較便宜、較快的模型處理 |
| To-do | 留一份看得見的計畫，方便使用者引導 |
| Task | 在另一個 context 裡做事 |

表中有三項**已被取代（2026-12-24）**，依據都是官方文件，未實測：

- **Grep／Glob**：在 macOS、Linux、WSL 上預設不再提供，Claude 改用 Bash 執行 `find` 與 `grep`；Windows 仍預設提供。只比對 Grep／Glob 的 hook 或權限規則因此攔不到這些搜尋，要改看 Bash 呼叫（[工具文件](https://code.claude.com/docs/en/tools-reference#glob-tool-behavior)）。
- **To-do**：`TodoWrite` 已由 `TaskCreate`、`TaskUpdate` 等四個工具接手，而且這組工具預設只給 Opus 4.7、Sonnet 4.6、Haiku 4.5 與更早的模型。官方的理由是新模型不寫清單也能追蹤多步驟工作，工具定義和提醒反而占 context。背景與雲端工作階段仍一律提供；其他情況要用時設 `CLAUDE_CODE_ENABLE_TODO_TOOLS=1`（[工具文件](https://code.claude.com/docs/en/tools-reference#task-tool-availability)）。
- **Task**：派 sub-agent 的工具改名為 `Agent`，舊的 `Task(...)` 寫法仍可當別名（[sub-agent 文件](https://code.claude.com/docs/en/sub-agents)）。現在名稱以 `Task` 開頭的 `TaskCreate` 等工具管的是待辦清單，不是 sub-agent。

他把 Bash 稱為通用轉接頭（[14:53](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=893s)）：一個介面能做很多事，訓練資料裡也有大量 Bash。

**To-do 有結構、沒有強制**（[18:09](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1089s)）。規則是一次只有一項進行中、做完立刻標記、遇到阻礙就保留原項並新增一項。他認為最有趣的是這些規則完全靠 prompt，client 不驗證。好處除了規劃，還有當機後可接續、使用者看得到長時間執行的進度、可以中途引導。

**Context**（[20:52](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1252s)）。他描述兩個機制：把完整工具輸出留在磁碟、只把裁過的版本交給模型的緩衝；以及接近上限時丟掉中段、摘要頭尾的壓縮器。sub-agent 是另一條路：`Task` 有給使用者看的短 `description` 與給 sub-agent 的長 `prompt`，兩者都由主 agent 呼叫時當場寫，細節留在子 context，只回結果。

**Skill** 他看成可延伸的 system prompt（[33:41](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2021s)），任務需要時才載入。現場有聽眾說 `CLAUDE.md` 超過約 40K 字元被警告，拆成 skill 後 skill 卻沒被叫用；Zoneraich 回答理論上每個 skill 有一行描述供模型挑選，但他自己通常也得手動叫（[36:39](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2199s)）。這段對話沒有得出修法。

現行[官方文件](https://code.claude.com/docs/en/skills#skill-descriptions-are-cut-short)（2026-12-24 查閱）列了幾個可以檢查的原因，但沒有證據說明當時那位聽眾遇到的就是這些：

- skill 清單有字數預算，約為 context window 的 1%。超出時會從最少叫用的 skill 開始拿掉描述，模型就看不到用來比對的關鍵字。用 `/doctor` 或 `/skill-doctor` 查看占用，用 `skillListingBudgetFraction` 調高預算。
- 每個 skill 的 `description` 加 `when_to_use` 預設超過 1,536 字元會被截斷，關鍵用途要寫在最前面。
- 放在 plugin 裡的 skill 可以用 `claude plugin eval` 量觸發率。

## 把嚴格要求收進工具

[22:12 起](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1332s)。他拿過去兩年多常見的做法對照：客服系統用數百個節點的 DAG，先分類再路由到各自的 prompt。他主張改成一個彈性的主迴圈，配上嚴格的工具：

- 探索與選擇下一步交給模型。
- 必須照固定順序或固定格式的部分，寫成一個可以測試、可以管版本的工具，工具裡面可以是一整個 DAG。他的例子是 email 稽核流程（檢查有沒有問候、正文、署名，缺的先補再修）與一個約二十個節點的 SEO 文章流程。
- 用途決定要多嚴：銀行客服比開放式的開發助手需要更多管控。

他也舉了一個反直覺的觀察：替瀏覽器 agent 在按鈕上加標題、寫逐步操作指示之後，agent 在自家 dashboard 上導航得更差。他當場說這個實驗可能有瑕疵，值得重做（[23:36 起](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=1416s)）。

## 怎麼測

[48:42 起](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=2922s)。他說公開 benchmark 已經變成行銷，建議做自己的 eval：

| 測法 | 問的問題 |
|---|---|
| End-to-end | agent 有沒有把問題解掉 |
| Point-in-time | 給定對話中途的 context，它會不會選對下一個工具 |
| Historical backtest | 改動之後，過去的真實輸入跑出來有什麼不同 |
| Trace 檢查（他稱 agent smell） | 工具呼叫次數、重試、耗時有沒有異常 |

工具有明確輸入輸出，可以像函式一樣測；工具本身是 sub-agent 時，回到 end-to-end。他另外示範把 headless 的 Claude Code 當成元件：每天由 GitHub Action 檢查各 repo 的新 commit、對照 `CLAUDE.md` 決定要不要更新文件並開 PR，合併仍由人來做（[54:04 起](https://www.youtube.com/watch?v=RFKCzGlAU6Q&t=3244s)）。

## 其他 agent 的對照

他強調這是各產品重心的印象，不是排名：Claude Code 重簡單，Codex 重 context 管理，Cursor 重速度與模型選擇，Factory 用專門的 sub-agent，Devin 追求端到端自主，Amp 重免費層與使用體驗。他自己說拿不出 Codex 比較強的證據，只是感覺。context 滿了之後，他偏好 Amp 的 hand-off（開新對話、只帶需要的資訊）勝過 compact。

這個偏好引用時要附但書：Amp 自己後來改了方向。2026-05 重寫的 CLI 改成 context 用到 90% 時自動壓縮，[公告](https://ampcode.com/news/neo)直說「handoff is out. Compaction is in.」，理由是前沿模型已經很會處理壓縮；[現行文件](https://ampcode.com/docs/threads)仍寫可以口頭請 agent handoff 到新對話。免費層也變了：[廣告在 2026-03 取消](https://ampcode.com/news/amp-free-is-ad-free)，2026-09 起改為[自備算力與模型訂閱或 key 就免費](https://ampcode.com/news/free-agent)。以上都是 Amp 官方公告。

## 強度與限制

- **利益關係**：講者是 PromptLayer 執行長，eval 截圖都來自自家產品，結尾直接推銷並自嘲 "that was my shill"；閱讀頁另記 PromptLayer 是 Amp 的廣告主。以上是演講當時的關係；到 2026-12-24，Zoneraich 的[個人網站](https://imjaredz.com/)把 PromptLayer 列為過去經歷（2021–2026），現職寫 National Design Studio 與做 Devin 的 Cognition（單一自述）。
- **PromptLayer 已結束營業，不要再照著用**：[官網公告](https://www.promptlayer.com/)說 dashboard 與 API 永久離線，起因是 2026-12-18 至 19 遭入侵，客戶存放的第三方模型 API key 被竊（細節見官方[事故報告](https://docs.google.com/document/d/16wFwo4O3GJU-HvmZ2vqo0UtzBjVEdu6rI_wLTUm_1Zs)）。曾把 key 存進 PromptLayer 的人要立刻到各供應商撤銷並更換。「怎麼測」一節的四種測法不依賴這個產品，仍可參考。
- **第三方、來源偏舊**：內部名稱、壓縮門檻、system prompt 內容都不是官方資訊，他自己承認不確定 prompt 的來源位置與新舊。
- **勿引用**：他說迴圈式架構「10X easier to develop、10X more maintainable」，閱讀頁註明沒有量測。email 範例的 eval 他說做到「a hundred」，沒有樣本數、評分尺度與是否為 held-out。
- **閱讀頁的更正**：他把作業系統層的沙箱講成 Codex 的特色，閱讀頁指出 Anthropic 當時已公開 Claude Code 的檔案系統與網路沙箱；他稱 Cursor 的 Composer 是 distilled，閱讀頁指出 Cursor 原始報告的描述不同，不支持這個說法。
- **公司內規是自述**：「一小時內能用 Claude Code 做完的事直接做，不排優先序」是他描述的 PromptLayer 做法，沒有成效數據。
- **可能過時的類別**：2025 年 11 月的工作坊，Claude Code 的工具清單、think 關鍵字、壓縮行為、skill 的觸發表現，以及各家 agent 的功能與模型名稱都可能已變。前四項與 Amp 的現況已補在上文各處；Codex、Cursor、Factory、Devin 的重心仍是當時印象，沒有逐一對照官方文件。

## 相關頁面

- 跨場對照見 [[AI-Engineer-演講精華-skill-與-Claude-Code-的設計]]；同批的 Cherny 與 Shihipar 是 Anthropic 自己的說法，可以和這頁的推測互相比對。
- [[Agent-Harness-Engineering-框架綜述]]：官方側的對照。該頁以 Anthropic 的工程文章為主幹整理 harness 的範疇與做法；本頁的內部細節只能當第三方觀察。
- [[Tejas-Kumar-從空迴圈建立-coding-agent-harness]]：延伸。Kumar 在 2026 年的工作坊從空迴圈實作出工具註冊、權限、壓縮與 sub-agent，可以對照這頁每個元件「為什麼存在」。
- [[四套-coding-agent-能力差異對照]]：補充。Zoneraich 的六家對照是 2025 年底的個人印象；該頁逐維度比較四套 coding agent 的機制。
