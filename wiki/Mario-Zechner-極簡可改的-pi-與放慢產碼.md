---
title: Mario Zechner 極簡可改的 pi 與放慢產碼
description: pi 作者說明為何離開黑箱 harness、只留四個工具與千 token 內的提示，再談用人工閘門擋自動化 PR，以及把產碼量限制在審得完的範圍
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/RjfbvDXpFls-pi-coding-agent
published: 2026-04-17
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - agent-framework
---

# Mario Zechner 極簡可改的 pi 與放慢產碼

Mario Zechner 在 [[AI-Engineer-Zechner-Building-pi-in-a-World-of-Slop]]（AI Engineer Europe 2026，2026 年 4 月）用 18 分鐘講了三幕：為什麼自己寫 coding agent pi、開源專案怎麼被自動化貢獻淹沒、以及後來被 Dex Horthy 在演講中引用的那句 "slow the fuck down"。三幕共用一個前提：工具應該擴大人的控制，人要留在看得懂程式碼的位置。

## 第一幕：context 不在自己手上

他先稱讚 Claude Code 團隊開創了這個類別，再說明自己離開的理由（[0:15 起](https://www.youtube.com/watch?v=RjfbvDXpFls&t=15s)）。以下都是演講當時他對各工具的描述：

| 對象 | 他的不滿 |
|---|---|
| Claude Code | system prompt 與工具定義隨版本變動；插入的提醒寫著內容 "may or may not be relevant"，他說這讓模型困惑、弄壞他的流程（[2:22](https://www.youtube.com/watch?v=RjfbvDXpFls&t=142s)）；看不到 agent 實際看到什麼、不能選模型、hook 每次另起一個 process |
| OpenCode | 每輪結束後修剪舊的工具輸出（投影片寫保護門檻 40,000 token），他認為會丟掉模型還需要的資訊並打壞 prompt cache；每次編輯後就把 LSP 錯誤餵回去，改到一半的程式本來就不合法 |

他的結論是：看起來有幫助的 harness 功能，只要在不看任務的情況下插手 context，就可能變成干擾。

支持「不需要複雜 harness」的證據是 Terminal-Bench（[5:06](https://www.youtube.com/watch?v=RjfbvDXpFls&t=306s)）。Terminus 只給模型一條路：對 tmux session 送按鍵、讀輸出，沒有檔案工具也沒有 subagent。在他引用的 2025 年 12 月排行榜上，Terminus 2 搭 Claude Opus 4.5 排第四；同樣用 GPT-5-Codex 時，Codex CLI 是 44.3% ± 2.7，Terminus 2 是 43.4% ± 2.9，閱讀頁指出這 0.9 個百分點的差距小於兩邊各自的誤差範圍。

## pi 的設計

[5:13 起](https://www.youtube.com/watch?v=RjfbvDXpFls&t=313s) 他提出兩個論點：coding agent 的形態還沒定下來，所以開發者需要容易做實驗的工具。pi 的對應做法：

- **四個套件**：模型供應商抽象層（投影片寫 15 家以上）、以 tool-calling 迴圈為核心的 agent core、自寫的 TUI、coding agent 本體。
- **四個內建工具**：read、write、edit、bash。
- **短提示**：他估 pi 每個新 session 的 system prompt 加工具定義不到 1,000 token，對照 Codex 約 3,000、OpenCode 約 7,000、Claude Code 約 10,000。理由是模型已經在訓練中學會 coding agent 怎麼運作（[7:21](https://www.youtube.com/watch?v=RjfbvDXpFls&t=441s)）。2026-12 的[第三方實測](https://upstash.com/blog/claude-code-vs-opencode-vs-pi-vs-fx)中，第一次請求 pi 是 2,382 token、OpenCode 7,240、Claude Code 17,639：pi 仍明顯較小，但估成本時別再用「不到 1,000」（單一廠商、只測 Claude Opus 5.5）。
- **刻意不內建**：MCP、subagent、plan mode、背景工作。他自己用 CLI 工具加 skill、tmux、Markdown 檔取代，使用者也可以叫 pi 自己把缺的功能做出來。**已被取代（2026-12-24）**：MCP 從 2026-09-29 的 v0.99.0 起成為可停用的內建 extension，工具預設不塞進 context，由模型寫 JavaScript 在沙箱裡呼叫；團隊說明是 MCP 變了，而且 pi 本來就需要這種沙箱（[公告](https://earendil.com/posts/you-said-no-mcp/)、[文件](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/mcp.md)；官方一手、未實測）。subagent 與 plan mode 仍不內建。
- **預設不問權限**：他不認為每次 bash 都跳確認框是好的安全模型，改由使用者依自己的需求建控制。這等於把安全責任交給使用者。

擴充靠 TypeScript 模組，一個檔就能加工具、slash command、事件處理、自訂 compaction 或換掉 TUI。pi 隨附自己的文件與 extension 範例，system prompt 指示 agent 需要時去讀，所以流程是：使用者寫規格 → agent 讀文件寫 extension → hot reload 在同一個 session 生效 → 看效果再改。他舉的例子是 Claude Code 推出 `/btw` 後，他把需求寫成一段 prompt 貼出來，有人讓 agent 在五分鐘內做出功能更多的版本，不必 fork pi（[9:29](https://www.youtube.com/watch?v=RjfbvDXpFls&t=569s)）。套件經 npm 或 git 散布，他不想再做一個 marketplace。

成績方面，pi 在 10 月的 Terminal-Bench 2.0 排行榜搭 Claude Opus 4.5 排第六（61 筆中），297 題過 152 題，51.2% ± 2.9%，那時 pi 還沒有 compaction（[10:24](https://www.youtube.com/watch?v=RjfbvDXpFls&t=624s)）。**已被取代（2026-12-24）**：引用成績請改用第七名、49.8% ± 2.4%，那是[他自己部落格](https://mariozechner.at/posts/2025-11-30-pi-coding-agent/)列的完整測試（每題五次，對照 2025-12-02 的排行榜）。第六名那組出自同一篇，是只在歐洲時段跑、當時還沒跑完的第二輪，297 應是測試次數而非題數。口述的「10 月」也對不上，Claude Opus 4.5 在 [2025-11-24](https://www.anthropic.com/news/claude-opus-4-5) 才發佈。

## 第二幕：把人放回 PR 的入口

pi 被放進 OpenClaw 當 agent 核心之後，他的 repo 開始收到 OpenClaw instance 送來的低品質 issue 與 PR。投影片上 pi-mono 有 1,034 個已關閉的 PR、只有六個開著，他估其中一半來自 OpenClaw（[11:07](https://www.youtube.com/watch?v=RjfbvDXpFls&t=667s)）。他的做法：

1. 新貢獻者的 PR 由 bot 自動關閉，留言請對方先用自己的話開一個不超過一個螢幕長的 issue。
2. 維護者回 lgtm 之後，帳號寫進 repo 裡的一個檔，之後的 PR 才放行。
3. 疑似自動化的 issue 貼標籤、排到後面；把 issue 與 PR 文字做 embedding 找出成群的相似件；需要休息時直接關掉 tracker。

這個閘門有效的原因是自動化 agent 送出 PR 後不會回來讀留言（[11:31](https://www.youtube.com/watch?v=RjfbvDXpFls&t=691s)）。他自己的評語是 "Yes, sort of"。

之後閘門收得更緊：新貢獻者的 issue 現在也會自動關閉，由維護者每天翻看、重開值得的。回 `lgtmi` 只放行之後的 issue，回 `lgtm` 才連 PR 一起放行（[CONTRIBUTING](https://github.com/earendil-works/pi/blob/main/CONTRIBUTING.md)，2026-12-24 查）。想仿效的維護者要預期只擋 PR 不夠。

## 第三幕：放慢

[12:58 起](https://www.youtube.com/watch?v=RjfbvDXpFls&t=778s) 的論證分四步：

- **量**：示意圖把每天產出設為人約 1,500 行、一個 agent 15,000 行、十個 agent 150,000 行；錯誤是人 5 個、一個 agent 25 個、十個 agent 250 個。每行錯誤率較低，總量仍超過人審得完的範圍。
- **review agent 不夠**：能抓到一些，但兩個 agent 可能有同樣的盲點。他稱 agent 是 "merchants of learned complexity"，複雜度學自網路上的舊程式碼。
- **規格填不滿**：夠詳細的規格本身就是程式；留白的地方模型會用學來的模式補（[14:23](https://www.youtube.com/watch?v=RjfbvDXpFls&t=863s)）。程式庫大到放不進 context 時，各處的決定互相看不到，就出現重複與多餘的抽象。
- **人有兩個 agent 沒有的性質**：一天能加進去的錯有上限；會痛，痛夠了就會學、重構或換人修（[14:45](https://www.youtube.com/watch?v=RjfbvDXpFls&t=885s)）。

適合交給 agent 的工作（[16:31](https://www.youtube.com/watch?v=RjfbvDXpFls&t=991s)）：範圍夠窄、agent 找得到所有相關程式碼；有客觀的評估函數；非關鍵或重複性的；從不完整的使用者回報重現 bug；沒有人可討論時當對話對象。最後一步都是人看過、留下合理的部分、自己收尾。

他的處方是少做功能、用 agent 把重要的功能磨好、產碼量不超過審得完的量。關鍵程式碼逐行讀；重要的決定自己動手寫，agent 只當幫手。怎麼知道哪些是關鍵？他的回答是自己去讀程式碼（[17:38](https://www.youtube.com/watch?v=RjfbvDXpFls&t=1058s)）。

## 強度與限制

- 講者是 pi 的作者，對 Claude Code 與 OpenCode 的批評是競品作者的個人觀察，描述的是演講當時的版本；各工具的 context 處理、hook 與權限機制之後可能已改，以官方文件為準。2026-12-24 查到兩處已不適用：OpenCode v2 沒有 `prune`，也不跑 language server、不回饋 LSP 診斷（[遷移文件](https://github.com/anomalyco/opencode/blob/dev/services/site/src/docs/content/migrate-v1.mdx)）；Claude Code 新增在自身程序內執行的 [mods](https://code.claude.com/docs/en/plugins/mods/overview)，可攔改工具呼叫與重畫介面，不過 command 型 hook 仍會另起 process。
- Terminal-Bench 的名次是特定月份的排行榜快照，他用來支持「設計尚未定型」，閱讀頁也註明這不能證明極簡 harness 在所有情境都較好。
- 各家 system prompt 的 token 數是講者估計值；產碼行數與錯誤數是示意圖的假設值，不是量測。
- 「公司把 token 用量當績效指標」「團隊連最重要的程式碼都審不完」是他聽同行說的，無出處，勿引用為調查結果。
- 第三幕沒有實驗，是一位長期開源維護者的經驗判斷；他自己在投影片上標明那是目前的個人看法。

## 相關頁面

- [[Dex-Horthy-軟體工廠為何失敗與訓練訊號的缺口]]：三個月後的演講直接引用本場的放慢呼籲，並用訓練獎勵解釋「複雜度從哪裡學來」。
- [[pi-與-OpenCode-v2-比較]]、[[四套-coding-agent-能力差異對照]]：pi 後來的功能與其他 agent 的逐項對照；本場講的是設計動機，現況以那兩頁與官方文件為準。
- [[Armin-Ronacher-先建工坊再建軟體工廠]]：另一位長期用 Pi 的講者，用自己一年的 session 統計談人的注意力，可接本場第三幕。
- 跨場對照見 [[AI-Engineer-演講精華-harness-engineering-與長時-agent]]。
