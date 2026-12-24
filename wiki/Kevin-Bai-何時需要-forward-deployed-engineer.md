---
title: Kevin Bai 何時需要 forward deployed engineer
description: Kevin Bai 以產品複雜度與買方技術能力兩軸判斷何時該設 FDE，並說明缺少共用平台元件的 FDE 團隊只是接案公司
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/KwhgfwOSToQ-forward-deployed-engineering-101
published: 2026-07-28
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - automation
---

# Kevin Bai 何時需要 forward deployed engineer

客戶買了一個功能很強的平台，實際得到什麼？Kevin Bai 在 AI Engineer World's Fair 2026（2026-06-29 至 2026-07-02，影片 7 月上架）把 forward deployed engineering（FDE）當成一種 go-to-market 做法來講。他的判斷是兩個條件都要成立才設 FDE：技術上複雜的產品要賣給非技術買方，而且公司有共用平台，或承諾要蓋。沒有共用的平台元件，FDE 團隊就只是接案公司。

[[AI-Engineer-Bai-Forward-Deployed-Engineering-101]] 是官方閱讀頁與逐字稿。他自我介紹是 Anthropic applied AI 團隊的 member of technical staff，之前是 Rippling FDE 團隊的第一人，更早在 Palantir（[0:16](https://www.youtube.com/watch?v=KwhgfwOSToQ&t=16s)）；問答時他聲明不談目前的工作。

## FDE 賣的是結果

他用 Palantir 的 Foundry 起頭：它集中組織的資料、建立 ontology、提供開發應用的平台。買方還是會問，資料整理好了對生意有什麼用。平台成不成功取決於客戶會不會用，員工要先學會平台才做得出應用，這是買價之外的採用成本。

FDE 把軟體和工程服務合成一個買得到的結果：工程師去學客戶的生意，在平台上蓋出解法。消費品公司要的是更多貨架位置或更高的銷量，資料怎麼組織只是實作細節。

## 兩軸判斷

[4:03](https://www.youtube.com/watch?v=KwhgfwOSToQ&t=243s)：他用 Punnett square 比喻，一軸是賣什麼，一軸是誰來買。

| 賣的東西 | 買方或使用者 | 複雜度誰吸收 |
|---|---|---|
| GitHub、Datadog | CTO、CIO、軟體工程師 | 技術使用者自己學、自己操作 |
| Rippling、Jira、Slack | 非技術買方 | 使用者自己設定 |
| 需要客製開發的平台 | 非技術的業務買方 | FDE 替客戶蓋出解法 |

產品複雜本身不構成理由，要看客戶吸收得了嗎。Google、Meta 與 AI lab 有工程師能自己蓋內部應用；做油氣的 Fortune 500 公司沒有這種工程深度。FDE 提供客戶不必自己招募、管理、留任的工程師。他比喻成高級餐廳的服務生：弄清楚客人要什麼，本身就是服務的一部分。

## 沒有平台就只是接案公司

運作方式像新創早期的 design partnership：客戶出問題的脈絡，廠商出時間、技術與工程師。FDE 把這種合作延伸到企業級客戶。

維護是明顯的反對理由。每個客戶都從零蓋一套，公司會累積一堆沒人想學的客製系統，他舉的數字是 55 個 repo。原話（[8:27](https://www.youtube.com/watch?v=KwhgfwOSToQ&t=507s)）："If you were to implement an FDE function where each FDE is building entirely from scratch, my friends, you do not have an FDE function, you have a dev shop." 接案公司可以賺錢，他不否認。差別在共用的 primitives：FDE 用平台既有的能力組出客戶的應用與流程，客製的部分疊在有人維護的底座上。少了底座，維護成本會吃掉損益。

## 設 FDE 之前的兩道關卡

[9:29](https://www.youtube.com/watch?v=KwhgfwOSToQ&t=569s)：

1. **生意需要這種做法嗎？** 要有「技術上複雜的產品賣給非技術買方」這個落差。沒有的話，技術買方用 DevRel，傳統 SaaS 用業務主導的銷售。
2. **有平台嗎，或承諾要蓋嗎？** 工程師直接帶進營收，不會讓他們蓋的東西免於維護。平台是管理這份負擔的前提，負擔不會因此消失。

為什麼這時候大家都在談 FDE？他的個人假說（[12:02](https://www.youtube.com/watch?v=KwhgfwOSToQ&t=722s)）：寫程式與客製軟體變容易，平台變得 agentic、更能客製，於是更多客戶面對一個不知道能做什麼、也不知道怎麼實作的產品。把成敗全留給客戶的實作能力，往大客戶走或擴到新市場就更難。

## 問答

- **primitive 要多細**（[13:10](https://www.youtube.com/watch?v=KwhgfwOSToQ&t=790s)）：有資料模型的平台，至少不要讓人從零定義資料模型。再往上看產業：有些可以 60% 預先做好、40% 客製（他舉例用的比例），有些需要細粒度的積木。AWS 面對的客群很廣，所以給的是 DynamoDB 這類通用積木。
- **一個專案放幾位 FDE**（[14:52](https://www.youtube.com/watch?v=KwhgfwOSToQ&t=892s)）：多於一位，免得唯一知情的人休假時沒人接。跨公司合作時，先弄清楚誰是包商。
- **改動放平台還是放客戶端**（[15:58](https://www.youtube.com/watch?v=KwhgfwOSToQ&t=958s)）：只屬於一個客戶的行為留在該客戶的實作；能通用的長期要回到平台。早期 primitive 不多沒關係，FDE 本來就是替產品探路。
- **找什麼人**（[16:59](https://www.youtube.com/watch?v=KwhgfwOSToQ&t=1019s)）：他的定義是 "customer-facing software engineer"，要過團隊的軟體工程師錄取標準，也要是公司放心派到客戶面前的人。

## 強度與限制

- **利益關係**：講者是 FDE 從業者，另有一篇同主題的入門文章；這場沒有推銷產品，也不談現職。但他的雇主就在做這門生意：Anthropic 在 2026-05-04 宣布與 Blackstone 等投資方[成立企業 AI 服務公司](https://www.anthropic.com/news/enterprise-ai-services-company)，由 Applied AI 工程師一起替客戶做客製系統；OpenAI 同月成立以 FDE 為核心的 [Deployment Company](https://openai.com/index/openai-launches-the-deployment-company)。買方因此多了向模型商購買這種服務的選項；兩則都是廠商公告，不是成效證明。
- **數據性質**：全場是經驗談與判斷框架，沒有成效數據。Rippling 的 FDE 團隊「一年長到約 25 人」是自述。
- **勿引用**：他為了說明商業成績，口述了上市 SaaS 公司的平均合約金額（[6:52](https://www.youtube.com/watch?v=KwhgfwOSToQ&t=412s)）：Palantir $4 million（「上次查的時候」）、ServiceNow $1.2 million、Workday $600,000（原話 "I wanna say"），其餘沒有一家超過 $500,000。閱讀頁註明這組數字沒有日期、算法與獨立查核，只能當成他的論據；ACV 在這裡指 average contract value。
  - 「其餘沒有一家超過 $500,000」可能有反例：[Veeva 2026 會計年度](https://www.veeva.com/resources/veeva-announces-fourth-quarter-and-fiscal-year-2026-results/)訂閱營收 26.8 億美元、客戶 1,552 家，平均約 173 萬美元，高於他排第二的 ServiceNow；不過他開頭限定 Fortune 500 內的 SaaS 公司，Veeva 未必在這個範圍。
  - Palantir 的平均值由少數大客戶拉高：[2025 年 10-K](https://investors.palantir.com/files/2025%20FY%20PLTR%2010-K.pdf) 營收約 44.8 億美元、客戶 954 家，平均約 470 萬美元，但前 20 大客戶平均 9,390 萬美元，約占四成營收。以上平均值是用公司自報數字相除，營收不等於合約金額。
- **閱讀頁的編輯補充**：ontology 不只是合併資料表，還包含業務物件、關係、動作與函式；他把 Palantir 早期市場放在 2004 或 2005 年前後，是不確定的回想。
- **AI 讓 FDE 需求變多**是講者標明的個人假說。

跨場對照見 [[AI-Engineer-演講精華-生產力數據與工程師角色]]。[[Laurie-Voss-agent-寫碼後工程師剩下的工作]] 推演瓶頸最後停在弄清楚客戶要什麼，並提出 product engineer 角色；Bai 講的是一個已經存在、專做這件事的職位，以及它成立的商業條件。ontology 用在 agent 迴圈裡的做法見 [[Frank-Coyle-用-ontology-檢查-agent-的工具呼叫]]，和這裡當成資料平台賣點的 ontology 是同一個詞的不同用途。
