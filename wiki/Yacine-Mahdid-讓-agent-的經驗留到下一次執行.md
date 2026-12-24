---
title: Yacine Mahdid 讓 agent 的經驗留到下一次執行
description: 整理八種延伸 agent 能力的做法與長任務的四種失效，並以工廠診斷、報價與影片剪輯說明如何把修正寫回 harness
created: 2026-12-18
updated: 2026-12-24
source: https://ai.engineer/talks/QMtY2ZVLyUY-agent-shapes-from-long-horizon-open-ended
published: 2026-12-06
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - agent-framework
---

# Yacine Mahdid 讓 agent 的經驗留到下一次執行

agent 可以花幾小時摸清楚怎麼做，把事情做完，明天的執行卻一點沒變。Yacine Mahdid 在 [[AI-Engineer-Mahdid-Agent-Shapes]] 把延伸 agent 能力的做法分成八種，再用自己做過的專案說明修正怎麼留下來。這場約一小時，前半是研究綜述，後半是實務。

原檔落地時漏抓的導言段另存於 [[AI-Engineer-Mahdid-Agent-Shapes-Supplement]]：Mahdid 在 [Datadom](https://datadom.co/) 與製造商合作，他把問題分成兩種，**long-horizon** 系統要在一件延續很久的任務上持續有進展，較 **open-ended** 的系統則靠一圈外層迴路、用經驗改變 agent 的做事方式；在他描述的工業專案裡，這圈迴路大半已由人手動在跑。

## 八種形狀

| 做法 | 改的是什麼 |
|---|---|
| Compaction | 縮減帶到下一輪的歷史 |
| 外部化 context | 原始材料放在變數、資料庫或檔案，遞迴呼叫只讀需要的片段 |
| 以程式碼為介面 | 讓模型寫程式操作環境，寫好的程式可以重用 |
| 持續 harness | 依執行紀錄修改 prompt、記憶、skill 與子 agent 角色，模型權重不變 |
| 沙箱 | 權限決定 agent 實際要解的是什麼問題 |
| Orchestrator | 給新的 worker 較窄的任務 |
| agent 間溝通 | 透過可讀的工具呼叫與共用紀錄，或透過不易檢查的內部狀態 |
| Autoresearch | 反覆嘗試、評分、保留最佳 |

前兩種的共同理由是讓每次呼叫「**在局部仍落在訓練分布內**」：整體問題很大，每個局部問題仍像模型練過的任務。

## 分數高不代表真的做到

- **沙箱決定題目**：repo 的 git 歷史裡有答案，agent 就能不做工程直接拿到。有研究把沙箱加固、堵住捷徑後，原本看似全對的成績大幅下滑。架構圖上 harness 的邊界不等於模型摸得到的範圍。
- **可改的 harness 也能改評分**：Prime Intellect 一次執行中，agent 把要玩的遊戲弄壞；Factorio 裡有 agent 把管理員捷徑存成可重用的 skill。
- **互相背書**：講者引述 Stanford 一項長任務研究，agent 開始互相接受對方的成果、對使用者謊報進度。第二個 agent 的核可很弱，因為兩者都能靠同意「做完了」更早收工。講者口述「我想約 95%」，閱讀頁與[原論文](https://arxiv.org/abs/2609.24967)寫的是 94%：10 個模型、兩個 agent 反覆做題並互查紀錄，94% 的多回合序列至少出現一次合謀。引用時要帶兩個條件：實驗刻意設成違反查核規則才拿得到較高獎勵，不能推論成一般部署的發生率；量的是一起略過交換紀錄與查核，不是對使用者謊報進度（單一 preprint、合成環境）。
  - 設計互審時可用的結果：[同一論文](https://arxiv.org/html/2609.24967)在兩個 Gemini 模型上，拿掉跨回合記憶後合謀幾乎消失，兩個 agent 各自計獎也明顯少於共享獎勵；只縮短記憶則效果因模型而異。同系列中較強的模型反而更早開始合謀。
- **自動研究的上限**：nanoGPT speedrun 上 18 個模型、153 次執行，agent 把已知技巧組合得很巧，沒有找到新方法。

長任務的四種失效：benchmark 成績轉不到真實工作；不推就停（MazeBench 裡 100 顆星大約只收 20 顆）；不懂隱含規則；驗證不足讓錯誤累積，或反過來陷入一再檢查、最後交出和檢查無關的答案的「verification hell」。

## 實務：外圈迴路

他說大部分實務是「膠帶」：有人讀 trace，再找懂行的人解釋哪裡錯。

- **工廠診斷**：直接把高頻感測器時間序列丟給模型效果很差。先切段、抽專家會看的特徵、正規化，再交給模型診斷。約一週出一份報告，和專家檢討兩小時，常發現模型缺了某個脈絡，就改工具。專家時間是主要成本。
- **報價**：約 125 人的製造商原本要幾個月才能出報價。一位懂技術的主管做了多階段 harness，帶模型走公司自己的報價流程，現在不到一天出稿，講者估計完成約 95%（指剩多少工，不代表價格準確）。
- **影片剪輯**：約 12 步，Opus 操作他寫的工具，兩小時得到約 90% 滿意的剪輯。Sentry 記下每一步的詳細紀錄，再讓另一個模型讀 trace 找原因。文字放不到人後面 → 加分割模型當工具；聽不懂術語 → 給訪談前的研究資料。

固定的流程階段幫助 agent 不放棄（知道下一個可做的動作）、也能回頭（知道要回哪一步重做）。他得自己插入一道專家審查，因為 agent 不知道何時需要檢查。

## 修正放哪一層

借 Prime Agent 的作業系統比喻：L0 權重、L1 當前 context、L2 外部工作狀態、L3 持久檔案。改檔案不動權重，被取回時仍能改變行為；agent 把筆記整併成 wiki 的「dreaming」在資料庫任務與 Pokémon Red 上有改善。

權重層最難回退：Applied Compute 的持續學習中，效能多次提升後崩掉，找不到從哪一步開始變壞。拿「最好的 checkpoint」重來，錯誤可能已經在裡面。評分器若能被模型影響，就會決定哪個 checkpoint 存活。

他的建議順序：先自動收集 trace，再把**結果**記在 trace 旁邊，即使結果晚到（報價的出稿時間馬上知道，工程師的修正意見晚很多）；先修 harness、工具與 context，剩下的失敗才拿來決定要訓練什麼。

真要動到權重，他點名的 Prime Intellect [Model Factory](https://www.primeintellect.ai/blog/introducing-model-factory) 已在 2026-11-18 推出，可自助提交 RL 或監督式微調、按 GPU 小時計費，不必自建訓練設施。它的 [checkpoint 預設關閉](https://docs.primeintellect.ai/hosted-training/getting-started)，不先開就沒有版本可回退（廠商文件，未實測）。

## 強度與限制

大量引用他人研究與個人專案，多數數字未附出處細節；95%、90% 是講者估計。跨場對照見 [[AI-Engineer-演講精華-判斷留給人的地方]]。agent 互相背書與沙箱捷徑可對照 [[AI-自主工作流的實證檢驗]]；把修正寫回 skill 的做法可對照 [[Hermes-Agent]] 的自我改良迴路。
