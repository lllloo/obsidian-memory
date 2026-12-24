---
title: Ash Prabaker 與 Andrew Wilson 讓 agent 連跑數小時的 harness
description: Anthropic 工作坊回顧模型與 harness 的共同演化，示範三角色迴圈與寫碼前協商的驗收契約，並列出新模型推出後刪掉的構件
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/mR-WAvEPRwE-build-agents-that-run-hours-without-losing
published: 2026-05-18
parent: "[[wiki/01.index]]"
tags:
  - agent-framework
  - coding-agent
  - evaluation
---

# Ash Prabaker 與 Andrew Wilson 讓 agent 連跑數小時的 harness

廠商展示 agent 用一句 prompt 連跑五、六個小時做出一個應用程式時，沒被展示的是讓它不走偏的那套機制。Anthropic Applied AI 團隊的 Ash Prabaker 與 Andrew Wilson 在 [[AI-Engineer-Prabaker-Wilson-Build-Agents-That-Run-for-Hours]]（AI Engineer Europe 2026，場次在 4 月、影片 5 月上架，約 75 分鐘含問答）把它攤開：前半由 Wilson 回顧一年來模型與 harness 怎麼一起變，後半由 Prabaker 講 generator／evaluator 迴圈怎麼搭、新模型出來後又刪掉哪些。內容對應 Anthropic 工程部落格〈Harness design for long-running application development〉的實驗。以下的模型名稱與功能都是演講當時的狀態。

## 長時執行壞在三個地方

[0:15 起](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=15s)：

| 失效 | 表現 |
|---|---|
| Context | 新 session 不記得先前的事；同一 session 內累積越多越不連貫；接近上限時急著收尾，講者稱為 context anxiety |
| 規劃 | 想一次做完整個專案、功能做一半就停、還沒到可停的地方就用完 context |
| 自我判斷 | 把沒做完的東西當成完成；按鈕看起來在，後面沒有 backend |

改善有兩條路。訓練進權重：每個版本要幾個月，執行時不花額外成本。包一層 harness：幾天就能出貨，但每次執行都多一份成本、延遲與複雜度（[4:14](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=254s)）。

## 一年的共同演化

Wilson 用 METR 的 task-completion time horizon 當背景：50% 成功率下，Claude 能完成的任務長度從 Sonnet 3.7 的約 1 小時升到一年後 Opus 4.6 的約 12 小時（投影片寫 719 分鐘）。閱讀頁提醒這裡的小時是人類專家做該任務所需的時間，衡量的是任務難度，不是 agent 連續跑多久。719 分鐘也是誤差很大的點估計：[METR 公開數據](https://metr.org/time-horizons/)的信賴區間約 5 到 61 小時。

| 時期 | 模型側 | Harness 側 |
|---|---|---|
| Sonnet 3.7 | SWE-bench 成績突出 | Claude Code research preview |
| Opus 4、Sonnet 4 | extended thinking 搭配 tool use；投影片寫比 3.7 少 65% 走捷徑或鑽漏洞 | Claude Code GA 與 SDK |
| 2025 年中 | | Ralph 技巧：反覆把同一段 prompt 餵給 coding agent，每輪做一件事 |
| Sonnet 4.5 | 會追蹤剩餘 token 預算 | checkpoint 與 rewind |
| Haiku 4.5、Opus 4.5 | 便宜的 subagent、較好的規劃 | skill 的漸進載入、programmatic tool calling 把中間結果留在 context 外 |
| Opus 4.6、Sonnet 4.6 | adaptive thinking | Agent Teams、server-side compaction、百萬 token context |

他對 Ralph 的拆解（[7:55](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=475s)）值得記：原版每輪開新 session；Claude Code 的 plugin 版留在同一個 session 靠 compaction，用 stop hook 攔下結束，並以最大輪數與 completion promise 當出口。重複、context 更新、停止條件是三個獨立的設計決定。

2025 年 11 月的做法（[12:05](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=725s)）：initializer 把一句需求轉成持久檔案，包含 `feature_list.json`、進度檔、git repo、初始化腳本。之後每個新 session 讀進度、跑初始化與 smoke test、挑一個 `passes` 為 false 的功能、實作並用瀏覽器驗證、通過才 commit 並改旗標。用 JSON 是因為模型比較不會像對 Markdown 那樣整份覆寫。

## Generator 與 evaluator 分開

Prabaker 要解的是自評：叫 agent 審自己的 PR，它常常放行。做法是兩個 agent 各有自己的 context、system prompt 與職責，evaluator 不只讀 diff，會用 Playwright 開起實際的應用程式，點按鈕、走流程，再把批評寫回給 generator（[17:50](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1070s)）。

他的關鍵觀察：另一個 LLM 也有偏好，同樣容易喜歡 LLM 風格的產出；但把一個獨立的 critic 調嚴格是做得到的，要 generator 可靠地批評自己則難得多。

前端設計的 rubric 有四項：design、originality、craft、functionality，前兩項權重較高，並用參考網站校準品味。純 HTML 與 CSS 的例子跑 5 到 15 輪、約四小時。originality 一直拉不起來時，generator 會放棄整個設計重來。

## 三個 agent 與 sprint contract

要做完整應用程式時再加一個 planner（[23:42](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1422s)），把一句需求展開成高層的工作流與 sprint，刻意不寫技術細節，因為開頭一個錯的實作決定會傳到後面每個 sprint。

寫碼前，generator 與 evaluator 先協商驗收契約：

1. generator 提出這個 sprint 要做什麼、用哪些測試證明做成。
2. evaluator 挑戰範圍過大、測試太弱、漏掉的邊界情況。
3. 雙方在磁碟上交換 Markdown 檔，直到同意。
4. generator 實作，evaluator 依契約評分。

和照著跑的 `plan.md` 不同的地方在於，這份計畫有一個會退件的讀者。

## 同一個 prompt 的兩種結果

Prompt 是 "Build a retro game maker"，同一個模型（[26:46 起](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1606s)）：

| | 單一 agent | 完整 harness |
|---|---|---|
| 時間與花費 | 20 分鐘、$9 | 6 小時、$200 |
| Sprite editor | 可用但版面擠，選色器出現兩個黑色色塊 | 54 色調色盤、依遊戲實際比例預覽 |
| Play mode | 畫面有角色、分數、生命值，方向鍵與空白鍵都沒反應 | 方向鍵能移動，會撞到城牆 |
| 額外功能 | | 新專案對話框、用文字產生關卡的 AI 助手（planner 自己加的） |

Evaluator 靠實際操作抓到的三個問題：拖曳填滿矩形只填到端點；Delete 鍵需要兩個選取旗標但點擊只設了一個；FastAPI 把 reorder 路由當成 frame ID 而回 422。閱讀頁引配套文章，說這個關卡編輯器 sprint 的契約有 27 條驗收條件。

Prabaker 明說完整 harness 是昂貴的實驗，不是做應用程式的預設方式。

## 把 evaluator 調到會退件

獨立的 QA agent 不會自動是好的 QA agent。早期版本會找到真 bug、淡化它、然後還是放行（[31:19 起](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=1879s)）。團隊的除錯迴圈是讀 evaluator 的 log，找出它的判斷和人不同的那一點，針對那個分歧改 prompt，再重複。

讀 trace 這件事他在問答又強調一次（[1:13:36](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=4416s)）："you gotta read the whole thing"，不讀 agent 自己寫的摘要。他們做 Claude for Chrome 時用的比喻是：閉著眼操作網頁，每隔一陣子睜眼看一張靜態截圖。逐行讀才能還原模型當時看得到什麼。

關於要不要把 generator 的 trace 給 critic 看，他們試過，結論是用結構化交接比較好：evaluator 指出產出的缺陷，由 generator 自己診斷原因。把 builder 的推理餵給 critic，也會把它的錯誤信心一起餵進去。

## 新模型出來後刪掉一半

Opus 4.6 推出後，Prabaker 估計前述 harness 有一半變成多餘（[34:14](https://www.youtube.com/watch?v=mR-WAvEPRwE&t=2054s)）：

| 構件 | 原本 | 精簡後 |
|---|---|---|
| Context | session 之間重置 | 單一 session 加 compaction |
| 工作切分 | 明確的 sprint | 連續 build 兩小時以上 |
| 評估時機 | 每個 sprint 後 | build 完成後，再回饋 2 到 3 輪 |
| 共用狀態 | 磁碟上的檔案 | 不變 |
| Planner | 有 | 保留 |

Context 那一列與[配套文章](https://www.anthropic.com/engineering/harness-design-long-running-apps)不同：文章說，做 retro game maker 的 Opus 4.5 版 harness 就已經不做 context 重置，整個 build 是單一 session 加自動 compaction；需要重置的是更早、用 Sonnet 4.5 的版本。

精簡版做瀏覽器音樂製作 app 的帳：第一次 build 花 2 小時 7 分、$71.08；三輪 build 與測試合計 3 小時 50 分、$124.70。講者說約為先前的一半，閱讀頁註明任務不同，不是對等的成本比較。這個例子也露出評估的邊界：evaluator 能操作所有控制項，但聽不到聲音，人去聽之後的評語是音樂很糟。

前半結尾的投影片引 Anthropic 工程文（2026 年 3 月）的一句話：模型進步時，值得嘗試的 harness 組合不會變少，只會移動。連續 session 也沒有取消交接的必要，因為 compaction 的摘要有損而且會漂移。

Evaluator 要不要留，也得按模型重測：配套文章說，任務超出模型單獨能可靠完成的範圍時才划算。[Opus 5 的官方指南](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5)進一步建議刪掉 prompt 裡的驗證指示與舊 harness 另加的驗證步驟，說留著只會多花 token。[Haiku 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5) 與 [Sonnet 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5) 的指南則指出，低 effort 時模型可能沒檢查就回報完成，遇到時要加上驗證指示。這些是廠商自述，沒有點名這種連跑數小時的 evaluator。

## 問答裡的邊界

- **適用範圍**：Wilson 說完整模式主要適合 greenfield；既有產品需要大量專案專屬的測試與客製，或改用較窄的流程（監控開 issue、實作 agent 開 PR、自動與人工審查）。Prabaker 沒有舉出任何用這套 harness 從頭做到尾的內部正式工具。
- **context 門檻**：聽眾提議固定的「聰明區／退化區」門檻，兩位都沒有背書，主張依用途與 eval 決定。
- **人的檢查點**：evaluator 到達指定條件時用 hook 交給人，人給一段訊息後繼續。
- **留給下一個 session 的東西**：有時間戳的工作紀錄（試了什麼、evaluator 找到什麼、修法有沒有用），加一份描述 repo 結構的活文件。
- **rubric 的分數**：只能在同一個產品或同一次 run 內比較進步，跨產品不可比。

## 強度與限制

- 兩位講者是 Anthropic 員工，示範全部建在 Claude 與 Claude Code 上。
- 遊戲製作器與音樂 app 各是單次 run 的結果，沒有重複實驗，也沒有對照不同 harness 的受控比較；時間與金額是投影片上的自報值。
- 勿引用：Sonnet 4.5 可連跑約 30 小時，閱讀頁註明講者沒有指明 benchmark；Boris Cherny 貼文的 30 天 259 個 PR、497 個 commit 是投影片轉述的自述。
- context anxiety 在哪一代消失，演講說是 Opus 4.5 到 4.6，閱讀頁指出配套文章寫的是 Sonnet 4.5 到 Opus 4.5；[[Agent-Harness-Engineering-框架綜述]] 記的是文章的版本。
- auto mode、Agent Teams、Playwright MCP 等功能的行為隨版本而變，以官方文件為準；閱讀頁特別提醒 auto mode 不是全面的安全保證。2026-12-24 查到的現況：
  - 較新版 Claude Code 的互動式終端與 VS Code session，沒有另外設定時預設從 auto mode 開始（模型不支援或被設定關閉時退回 Manual）；`claude -p` 與 Agent SDK 仍從 `default` 開始，無人看管的腳本要自己指定（[權限模式文件](https://code.claude.com/docs/en/permission-modes)）。
  - 只需要由另一個模型判定「做完了沒」時，可用內建的 [`/goal`](https://code.claude.com/docs/en/goal)；它只看對話內容，不會像這裡的 evaluator 去操作應用程式。
  - Sonnet 4.5 已從 Claude API 退役，Opus 4.5 將於 2027-01-22 退役，沿用舊 harness 要換模型（[退役時程](https://platform.claude.com/docs/en/about-claude/model-deprecations)）。

## 相關頁面

- [[Agent-Harness-Engineering-框架綜述]]：整理同一批 Anthropic 工程文，包含「harness 假設會過期」；本場補上了刪除前後的構件對照表與兩個 run 的帳。
- [[長跑-Agent-的目標定義與計畫工具]]：收錄 initializer 加 feature list 的長時 harness，可對照本場把它換成 sprint contract 的理由。
- [[Luke-Alvoeiro-Missions-的三種角色與串行執行]]：另一家廠商的三角色架構；驗收條件一邊由 orchestrator 事先寫，一邊由 generator 與 evaluator 協商。
- 跨場對照見 [[AI-Engineer-演講精華-harness-engineering-與長時-agent]]。
