---
title: Douwe Kiela 企業 RAG agent 上線的十條教訓
description: Contextual AI 前執行長用 context paradox 解釋企業 AI 為何難見回報，給十條教訓：看系統、為正式環境設計、接進流程、讓錯誤可追查
created: 2026-12-22
updated: 2026-12-24
source: https://ai.engineer/talks/kPL-6-9MVyA-production-rag-agents
published: 2025-04-11
parent: "[[wiki/01.index]]"
tags:
  - rag
  - ai-agent
---

# Douwe Kiela 企業 RAG agent 上線的十條教訓

RAG demo 給十個同事試用，人人說好；執行長看完決定三個月內用它取代一半客服。接下來要面對的文件量、使用者數、資安與合規，demo 一樣都沒碰過。時任 Contextual AI 執行長的 Douwe Kiela 在 [[AI-Engineer-Kiela-Specialized-RAG-Agents]] 整理了這類專案的十條教訓。這場是 AI Engineer Summit 2025 的演講（2025 年 2 月場次，影片 2025-04-11 上架）。Kiela 自述 RAG 最初是他在 Facebook AI Research 帶團隊做出來的，Contextual AI 在演講時成立約兩年。全場沒有程式碼與量測，內容是經驗談。

## Context paradox

Kiela 先擺出落差：McKinsey 估計 AI 可為全球經濟增加 4.4 兆美元的價值（[0:52](https://www.youtube.com/watch?v=kPL-6-9MVyA&t=52s)），企業裡負責 AI 的主管卻被追問投資報酬在哪。

他借機器人學的 Moravec's paradox 來解釋（[1:35](https://www.youtube.com/watch?v=kPL-6-9MVyA&t=95s)）：下棋贏人比讓機器人吸地板容易，看起來難的事對電腦反而簡單。企業 AI 的對應版本他稱為 context paradox（[3:11](https://www.youtube.com/watch?v=kPL-6-9MVyA&t=191s)）：模型寫程式、解數學已經比多數人強，卻不擅長把資訊放進正確的情境，而這件事專家做起來毫不費力。

投影片把這畫成兩軸：通用助理在左下角，帶來的是方便；企業要的差異化價值在右上角，越往上走，系統就得越會處理企業內部的 context。

## 十條教訓

| # | 教訓 | 具體內容 |
|---|---|---|
| 1 | 看系統，不看模型（[4:35](https://www.youtube.com/watch?v=kPL-6-9MVyA&t=275s)） | 語言模型常常只占整個系統的 20%。普通模型配很好的 RAG 管線，勝過很強的模型配很差的管線 |
| 2 | 專精勝過通用（[5:43](https://www.youtube.com/watch?v=kPL-6-9MVyA&t=343s)） | 公司內的專業知識是燃料。問題夠難、夠領域專屬、而且已經理解使用情境時，針對它專精化走得更遠。他們內部的說法是 specialization over AGI |
| 3 | 規模化的資料是護城河（[6:45](https://www.youtube.com/watch?v=kPL-6-9MVyA&t=405s)） | 不要等資料清乾淨才開始。難而有價值的能力是讓 AI 在大量雜亂資料上工作 |
| 4 | Pilot 到 production 的距離比想像大（[7:44](https://www.youtube.com/watch?v=kPL-6-9MVyA&t=464s)） | 投影片對照：pilot 是幾百份文件、幾十個使用者；production 是 10K+ 份文件、數千個使用者，加上更多使用情境、資安風險與企業 SLA。建議從第一天就為 production 設計 |
| 5 | 速度比完美重要（[9:06](https://www.youtube.com/watch?v=kPL-6-9MVyA&t=546s)） | 早點交給真正的使用者，不是友善的測試者。勉強能用就上，靠回饋逐步爬到夠好 |
| 6 | 別讓工程師做無聊的事（[9:59](https://www.youtube.com/watch?v=kPL-6-9MVyA&t=599s)） | 最佳切塊策略、prompt 怎麼寫，每個使用情境和框架都不同。能由平台抽象掉的就交出去，工程師把時間放在差異化 |
| 7 | 讓 AI 容易被用（[10:59](https://www.youtube.com/watch?v=kPL-6-9MVyA&t=659s)） | 他常問「實際多少人在用」，答案意外地常是零：不是被風險審查砍到幾乎沒用，就是員工不知道怎麼用。越貼近既有工作流程，實際使用越多 |
| 8 | 盡快讓使用者驚豔（[12:07](https://www.youtube.com/watch?v=kPL-6-9MVyA&t=727s)） | 把上手流程設計成最快出現「原來它做得到」的時刻。例子見下 |
| 9 | 可觀測性比準確率重要（[13:20](https://www.youtube.com/watch?v=kPL-6-9MVyA&t=800s)） | 達到最低準確門檻後，問題變成錯的那幾個百分點怎麼處理。見下 |
| 10 | 要有企圖心（[14:39](https://www.youtube.com/watch?v=kPL-6-9MVyA&t=879s)） | 他看到的失敗多半是目標訂太低：上線了一個只會回答 401(k) 供應商是誰、有幾天假的 bot，沒有回報可言 |

第 4 條裡，Kiela 還說要處理幾萬到幾百萬份文件，當時開源市場上的現成工具都做不到。這是平台供應商的說法，沒有附比較。

第 8 條的例子：Contextual AI 在 Qualcomm 全球上線，使用者是數千名客戶工程師。其中一位用系統問到一份七年前的文件，內部搜尋一直沒找到，長年的疑問因此有了答案。Kiela 把這類小勝利當成內部推廣的材料。

第 9 條的做法（[13:58 起](https://www.youtube.com/watch?v=kPL-6-9MVyA&t=838s)）：

- 準確率做到 100% 很難甚至不可能，做到 95% 或許可以。企業在意的是剩下的 5% 出事時怎麼辦。
- 小心設計評估方式，留下 audit trail，受監管產業尤其需要：這個答案為什麼產生、依據是哪份文件的哪裡。
- 檢查系統產生的主張，用後處理確認附上的出處真的支持該主張，不只是掛一個連結。

## 和同主題演講的關係

第 6 條把切塊策略歸為該交給平台的雜事。較早的 [[Jerry-Liu-上線-RAG-先建評估再調切塊與檢索]] 把調 chunk size 列為 table stakes，建議遇到品質問題先從這裡做起。兩位講者的公司都有平台產品。本頁判讀：差別在設定的聽眾，Liu 對著自己搭管線的工程師，Kiela 對著要向主管交代回報的 AI 負責人；哪一邊適用，要看團隊有沒有人力長期維護這些細節。

## 強度與限制

- 講者當時是 RAG 平台公司的執行長。第 4 條（現成開源工具做不到）與第 6 條（交給平台）直接對應自家產品的賣點。
- **講者已離開這家平台公司**：Kiela 現為 Google DeepMind 研究員（[個人網站](https://douwekiela.github.io/)）。Reuters 2026-05-19 引一名知情人士報導，DeepMind 同意招攬二十多名 Contextual AI 研究員並取得技術授權（[報導](https://finance.yahoo.com/sectors/technology/articles/google-deepmind-hires-staff-contextual-194051475.html)，二手）。網站與定價頁在 2026-12-24 仍可開啟，但官方 [2026 年 release notes](https://docs.contextual.ai/release-notes/2026) 停在 2 月；要採用前先確認維護與支援。
- 十條都是經驗歸納，沒有任何一條附專案數、成功率或對照。Qualcomm 是單一客戶的單一故事，演講只提到數千名客戶工程師；[官方案例頁](https://contextual.ai/case-study/qualcomm)補了規模（數百萬頁文件、每年數萬件支援案件），成效仍只說超過正式環境的準確門檻，沒有數字。
- 語言模型占系統 20% 是講者的概略說法，不是量測值。
- **可能已過時**：對當時模型能力的描述（寫程式與數學強、處理情境弱）、通用助理只能帶來方便的判斷、開源 RAG 工具的規模上限，都是 2025 年初的狀態。2026-12-24 查到的現況：
  - 開源的 Onyx 在[部署文件](https://github.com/onyx-dot-app/onyx/blob/main/documentation/deployment/local/terraform.mdx)列出千名以上使用者、數百萬份文件的規格。這是專案自述，不是壓測，也沒說答案品質。
  - 通用助理已能接公司資料並沿用既有權限，例如 ChatGPT 的 [Company Knowledge](https://help.openai.com/en/articles/12628342-company-knowledge-in-chatgpt)與 Claude 的 [enterprise search](https://support.claude.com/en/articles/12489464-use-enterprise-search)，採購專用 RAG 前可先拿來當比較基準。官方頁沒有與專用系統的對照。
- 閱讀頁標題寫「10 Lessons」，講者口頭沒有逐條編號；上表的編號是依演講順序排的。

**勿引用**：

- 「只有四分之一的企業從 AI 得到價值」。Kiela 口述出自 Forbes 的一項研究，沒有給篇名與年份，閱讀頁沒有採用。
- 「企業可能有兩萬個使用情境」。這是講者舉例用的假設數字。

第 9 條要求答案能追回出處，[[Jerry-Liu-先快速解析再挑頁做視覺檢查]] 的抽取示範是具體做法之一：每個抽取值附回到原文位置的引用。第 3 條主張不必先清資料，[[George-Fraser-讓資料團隊為-AI-提供脈絡]] 的立場相反：分析型問題應該接已經整理好業務規則的資料倉儲。兩人談的資料型態不同（雜亂文件對結構化紀錄），適用範圍要分開看。跨場對照見 [[AI-Engineer-演講精華-RAG-與文件處理的演進]]。
