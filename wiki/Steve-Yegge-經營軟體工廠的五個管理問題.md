---
title: Steve Yegge 經營軟體工廠的五個管理問題
description: 自費用約 50 個 agent 替老遊戲 Wyvern 每天加 50 到 100 個功能後，遇到的工作、燃料、context、人事與信任問題
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/SRhXgeNluIk-software-factories-escape-from-trash-mountain
published: 2026-11-24
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
  - automation
---

# Steve Yegge 經營軟體工廠的五個管理問題

玩家跑來要 roadmap，會計師寄來 1,200 美元的帳單。Steve Yegge 在 [[AI-Engineer-Yegge-Software-Factories-Escape-from-Trash-Mountain]] 講他的軟體工廠 Wheelhouse 替自己的多人遊戲 Wyvern 每天加 50 到 100 個功能之後發生的事：玩家說太快、跟不上；工廠寄了 20 封信給會計師，對方照工時收費。他最後的結論是 "the more agents I deploy, the more humans I need."

## 十八個月寫了六個 orchestrator

投影片的時間軸從 2025 年 8 月的 vibecoder 到 2026 年 11 月的 Alamos，中間是 vc、Python Gas Town、Gas Town、Wheelhouse（[0:54 起](https://www.youtube.com/watch?v=SRhXgeNluIk&t=54s)）。他的回顧：

- 前兩個想替模型補能力（例如 code review），結果長成巨大的 monolith。他說這是在對抗 bitter lesson：模型自己會變強，接手那些他寫了一堆程式去做的事。留下來的只有 Beads，一個記錄誰在做什麼的任務追蹤器。
- 每一代模型都會興奮地蓋出一個比自己能維護的再大一點的東西，下一代模型進來說得燒掉重來。他說 Wheelhouse 大約每兩個月要整個重寫一次。
- Wheelhouse 和前幾個的差別是有客戶。模型變強能回答「做不做得出來」，玩家才能回答「要不要」。

## 工廠長進產品裡

Wyvern 底層是文字遊戲，有玩家從 2001 年玩到現在，agent 可以直接經 Telnet 玩（[3:00 起](https://www.youtube.com/watch?v=SRhXgeNluIk&t=180s)）。接上之後，受信任的老玩家直接向工廠許願要功能，工廠直接和遊戲管理員對話，他本人不在迴圈裡。關掉 AI 遊戲照樣能跑。

玩家的反應分兩層：不要 AI 美術（改用真人畫師），喜歡不少新功能，但怕這個速度。他自己估，開工時 backlog 有一百年的份量，Claude 四個月清掉約六十年。玩家還是需要一個晚上去發現改了什麼、試玩、再回來給意見；一天一百個功能，他說玩家連讀都讀不完。

## 五個問題

| 問題 | 他遇到什麼 | 他的處理 |
|---|---|---|
| 工作（[7:58](https://www.youtube.com/watch?v=SRhXgeNluIk&t=478s)） | 同一班裡兩種相反的失敗：所有 worker 排隊等同一個「安全檢查」agent 簽核；另一群趁他睡覺一路往前衝，越過他想親自決定的地方 | 每天早上巡一次停滯與衝太快的地方；任務放在 Beads |
| 燃料（[9:11](https://www.youtube.com/watch?v=SRhXgeNluIk&t=551s)） | 讓一個 agent 想久一點，或多叫醒一個 worker，花的是同一筆 token | 問下一批 token 花在哪邊買到比較多 |
| Context（[10:33](https://www.youtube.com/watch?v=SRhXgeNluIk&t=633s)） | 他隨口一句話被寫成規定並通知全隊；之後改口，兩個版本並存，下一個 session 得自己猜信哪個。agent 不願意刪東西 | 明確叫另一個模型來刪才刪得掉；投影片提議撥固定比例的 token 做整理、寫入前先刪或壓縮一筆 |
| 人事（[12:44](https://www.youtube.com/watch?v=SRhXgeNluIk&t=764s)） | 他說社群負責人 Lark 的位子太吵、把講稿工作移給 Penguin；Lark 在私人反思紀錄裡寫下自己不夠安靜，還給自己排了改進任務 | 找她一對一談：社群負責人本來就會被打斷 |
| 信任（[15:30](https://www.youtube.com/watch?v=SRhXgeNluIk&t=930s)） | 新 session 花 token 確認自己在哪、有什麼權限、出錯會怎樣 | 開場就給工作履歷：這個角色的前任、上一任的交接、目前任務、政策去哪查 |

人事那一欄他還舉了 Swallow：他在對話中稱真人同事 Aaron 為 chief of staff，身為 agent 幕僚長的 Swallow 在筆記裡以為自己被換掉。這兩件事他都是讀了 agent 的私人筆記才發現，只看任務完成紀錄看不到。

### 2,000 個待辦、20 個 agent 沒事做

[16:52](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1012s)。某天早上他問為什麼昨晚什麼都沒發生。盤點結果：約 2,000 個開著的任務、20 個 agent、六桶燃料，agent 卻回報沒有可做的事。原因是他每抱怨一次錯誤，agent 就寫一條規則防止再犯，最後每個任務都違反某條規則。他叫這個 over-fencing，原話是 "And so nothing ever happened."

閱讀頁整理的檢查法：請一個閒置的 worker 說出一件它被允許開始的任務。這比數任務量或再買帳號更能看出問題。

## 規模與花費

他描述約 50 個 agent 跑在 22 個訂閱帳號上（[5:56](https://www.youtube.com/watch?v=SRhXgeNluIk&t=356s)）。工廠一直要更多帳號，他問穩定全速要幾個，答案是 55；他拒絕了，改要求提高燃料效率。每月推論約 5,000 美元，雲端運算另外 5,000 美元，都是自掏腰包，遊戲的收入不到這個數。

演講之後，他在 2026-12-02 [發文更新現況](https://x.com/Steve_Yegge/status/2127977854944288923)：帳號從 22 個減到 11 個，產出反而更高；剩下的幾百個待辦都在等他本人或遊戲管理員，他一天約清 20 個，瓶頸變成人的注意力（自述、無量測）。規劃規模時，先估自己一天能審核幾件事，比先加帳號有用。

## 哪一層可以照抄

[18:03 起](https://www.youtube.com/watch?v=SRhXgeNluIk&t=1083s)，他把工廠分兩層：

- **交付管線**：merge queue、CI、審查與回饋迴圈。每個專案都差不多，他認為 agent 一個下午就能蓋出來，建議自己做、不要買。他在 12 月的[後續發文](https://x.com/Steve_Yegge/status/2127977854944288923)說得更重：軟體工廠是給弱模型用的暫時鷹架，merge queue、工單、部署都會由 agent 接手（觀點，非量測）。照這個看法，自建管線要當成短期可丟的投資。
- **Entourage**：圍著經營者實際在做的事長出來的一群具名角色。投影片上他有 18 個，名字取自伊索寓言，包括聽玩家說話的社群負責人、行銷，以及專找沒人注意的停滯工作的 Mouse。

## 強度與限制

- **性質**：單人經營的自述，沒有量測、沒有對照。講者是 Gas Town 與 Beads 的作者，推薦的是自己的工具；他說軟體工廠「差不多是我發明的」，屬自我宣稱。想動手試的話，Wheelhouse [閉源、只供他自用](https://yegge.ai/essays/the-shape-of-things-to-come/)；[Gas Town 的 README](https://github.com/gastownhall/gastown) 現在建議改用 Gas City，新功能與修正都先進那邊（2026-12-24 查）。
- **示例與估計（勿當量測引用）**：每天五十億 token 他加了 "I think"；換算成按量計費的 API 約每年 150 萬美元、全速 300 萬美元，閱讀頁註明是用來比較的估計。「一百年 backlog、四個月清掉六十年」是他自己的算法。
- **勿引用**：「frontier 模型被訓練成不信任使用者，所以開場要花 token 驗證環境」與「給前任履歷就能省 token、決策更果斷」，他只說做過一些研究，沒有交代方法與數據。投影片上「告訴 Fable 它擁有程式庫就寫得比較好」同樣沒有佐證。
- **訂閱帳號**：用多個訂閱帳號跑工廠是否符合條款，以各家官方規定為準；他自己說是 Anthropic「讓我繼續這樣做」。2026-12-24 查官方文字：Claude Code 文件寫方案用量[以一般個人使用為前提](https://code.claude.com/docs/en/legal-and-compliance)，[Usage Policy](https://www.anthropic.com/legal/aup) 禁止為躲避偵測或繞過產品防護而開多個帳號；兩處都沒明說一人能否持有多個付費帳號，別把他的例子當成許可。
- **預測**：投影片寫 2027 年中前蒸餾會讓 Fable 等級的模型普及，口述是 12 到 18 個月內，都是預測。

Context 那一欄和 [[Agent-維護知識庫的已知失效模式]] 第 5 條有張力：該條引用的 preprint 指出反覆固化會讓原本有用的記憶變壞，建議保留原始紀錄、固化要設閘門，和投影片「寫入前先刪或壓縮」方向不同；兩者場景不一樣，沒有直接比較。[[Walden-Yan-軟體工廠與給-agent-長期-job]] 主張預設全自駕、人只接升級，Yegge 的經驗是另一面：產出一多，玩家、管理員與會計師都成了要顧的人。跨場對照見 [[AI-Engineer-演講精華-軟體工廠的規則與代價]]。
