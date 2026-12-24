---
title: AI Engineer 演講精華：隔離 coding agent 與自架推論
description: 綜合四場演講，分兩條線對照：agent 放在哪裡跑、憑證與指令怎麼管，以及推論自架或託管時延遲與成本該怎麼算
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://www.youtube.com/@aiDotEngineer/videos
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - dev-environment
  - llm-pricing
---

# AI Engineer 演講精華：隔離 coding agent 與自架推論

這四場在 2026-10-10 至 11-27 上架，來自三個場次，談的是兩件不同的事：兩場問 agent 該在哪裡執行、拿得到什麼；兩場問模型推論放在哪裡跑、錢和延遲怎麼算。本頁照兩條線分開整理，再列出真正重疊的地方。四位講者都在介紹自家產品或自家部署，沒有共同的實驗；跨場判讀是本頁推論，未經實測。

| 場次 | 主要問題 | 留下的可檢查材料或做法 |
|---|---|---|
| [[Michael-Patterson-用遠端環境拆開致命三要素]] | 私有資料、不可信內容、對外通訊湊齊後怎麼拆 | 三要素檢查；遠端工作區、model proxy、agent firewall 各管哪個時點 |
| [[Robert-Brennan-四種隔離-coding-agent-的沙箱]] | 沙箱放在哪一層 | 本機 Docker、GitHub Actions、專用機器、Kubernetes 在副本、持久性、觸發方式上的對照 |
| [[David-Abitbol-Revolut-讓兩千名工程師預設用自架-GLM]] | 自架開放模型能不能撐起全公司寫碼 | coding time 與 lead time 兩條線；首 token 延遲目標；context、TP、cache hit 調參清單 |
| [[Michelle-Chen-Cloudflare-用決策與抽取模型減少-LLM-呼叫]] | 哪些步驟不必送進大模型 | CI 分流的兩條路徑與各自的呼叫數、token 數、秒數 |

## 線一：隔離與權限

**共同起點是最小權限。** Brennan 說跳過權限的本機 agent 拿得到你帳號能碰的一切；Patterson 說權限給得寬的理由常是「它需要才能做事」。兩人都要求先列出任務需要的 repo、憑證與資料，再建一個只含這些東西的環境。

**搬離筆電只解決一半。** Patterson 的第一道防線是把 agent 放到遠端工作區。Brennan 的第三種做法顯示這一步不夠：一台專用 VM 上同時住著 code review agent 和事故分流 bot，前者拿到不需要的 Datadog 存取，還能改後者的記憶。Patterson 那場的閱讀頁也補了同一個條件，隔離效果取決於高權限憑證有沒有留在環境外。兩場合起來的說法是：要看的是每個環境裡放了什麼，機器在哪裡是次要的。

**兩場各補了對方沒講的檢查點。**

| 風險 | Patterson | Brennan |
|---|---|---|
| agent 讀到或刪掉本機檔案 | 遠端工作區 | 四種沙箱任一種 |
| 同機 agent 互相干擾 | 未談 | 每個 session 一個用完即丟的環境 |
| 敏感資料隨 prompt 送到模型供應商 | model proxy 在轉送前清洗 | 未談 |
| 破壞性指令 | agent firewall 拒絕未核准的指令 | 未談；靠環境可丟 |
| 資料外送 | 網域白名單、越界告警、可關 VM | 未談 |
| 沙箱本身被突破 | 未談 | 舉 Mythos 逃逸與 container escape，提醒沙箱會失效 |

「拒絕未核准的指令」是 Patterson 的描述，不能當成現成產品的功能。2026-12-24 的現況：他任職的 Coder 自家 [Agent Firewall](https://coder.com/docs/ai-governance/agent-firewall) 不審查指令，[規則](https://coder.com/docs/ai-governance/agent-firewall/rules-engine)只依 method、domain、path 過濾 HTTP／HTTPS 請求；官方並標明它正逐步淘汰，改建議 kernel、網路、憑證三種隔離的[沙箱](https://coder.com/docs/templates/extending-templates/sandbox-agents)（官方文件）。所以刪本機檔案、drop table 這類動作要靠 agent 的權限規則與限縮的憑證去擋（推論，未實測）。

Brennan 與 Patterson 都把收窄後的憑證放進環境。同屬這個主題的 [[CJ-Avilla-用權限上限與事後稽核限制-agent]] 走得更遠：該頁記錄的做法是憑證放 vault、請求離開時才注入，沙箱內的程式搜環境變數找不到金鑰。

## 線二：推論放在哪裡跑、成本怎麼算

**兩場都把延遲拆開看。** Abitbol 分首 token 延遲與輸出速度：首 token 超過 5 秒工程師就抱怨，輸出約 200 tokens／秒就夠。Chen 分網路往返與推論時間：模型大時網路不重要，單次 forward pass 的小模型讓網路比例回升。兩人都據此決定錢花在哪，Abitbol 先調參、不加 GPU，Chen 把小模型放到分散各地的 GPU。

**一個降單價，一個降用量。** Abitbol 自架 GLM，把每百萬 token 壓到 $0.30、帳單變固定，工程師因此把翻信箱、查 Jira 也交給 AI，用量是變多的。這裡的「自架」可能是租用供應商代管的專用 GPU：他在 GTC Berlin 講同一題的場次由 [Together AI 主辦](https://www.nvidia.com/assets/nvod/md/gtcberlin26-sb61234.md)，Together 也有一篇匿名 fintech [案例](https://www.together.ai/blog/global-fintech-scales-coding-agent-traffic-with-dedicated-model-inference)同樣用 56 張 B200 跑 GLM 寫碼（是否同一家是推論，官方未點名）。拿 $0.30 評估自建機房前，先確認硬體與維運由誰負擔。Chen 留著託管的大模型，把選工具與讀 log 搬給小模型與應用程式碼，CI 分流那一題的 LLM token 少約 94%。兩者不衝突，可以疊用；Chen 的全 LLM 對照組用的也是 GLM。

**兩場的成本數字都缺對齊的基準。** Abitbol 的「十分之一」比的是帳單，沒有對齊用量、計費期間與維運成本；Chen 的 72% 來自單一任務跑一次。[[Philip-Kiely-coding-agent-的推論成本]] 主張成本要算到整件任務，是讀這兩組數字時該帶著的條件。自架端的 serving 設定要配合自己的流量，[[Rohan-Pandey-用貝氏最佳化找-serving-設定]] 提出同樣的前提，Abitbol 的清單是人工調、該頁示範用最佳化迴圈找。

## 兩條線的交集

- **Abitbol 的沙箱規則和 Patterson 描述的 agent firewall 在同一層。** 兩者都在執行指令時擋下；Coder 實際的 Agent Firewall 作用在網路請求，和指令規則不同層（見線一）。Abitbol 的例子是允許 grep、不允許 Gradle，Patterson 的例子是拒絕 `gh repo delete`。目的不同：Abitbol 要向歐盟監管機關證明每個 coding 任務都有人在迴圈裡，Patterson 要擋破壞性操作。
- **自架端點本身就是 model proxy 的位置。** Patterson 要求模型流量先過組織自己的 gateway 才能檢查與記錄；Abitbol 的部署裡，走 GLM 的主要寫碼任務會打到自己管的端點，他也要求留足夠的 telemetry 供事故調查。但自架只涵蓋部分流量：他建議把圖片辨識分流到 Gemini 等模型，Codex、Claude Code 與 Gemini 也仍當例外使用，這些送往外部的請求要另外經過 gateway 才檢查得到。這個對應是本頁推論，Abitbol 沒有提到在端點上清洗敏感資料。
- **對 prompt injection 的重視程度有分歧。** Patterson 與 Brennan 都把它當成設計隔離的主要理由。Abitbol 說模型變聰明後它 "not so much a thing"，隨即補一句 "but always a thing"，仍把它列為沙箱的用途之一。
- **小決策模型被提名當護欄。** Chen 的投影片把 tool-call guardrails 列為 Clef 的用途，位置相當於 Patterson 描述的 agent firewall。[[Jev-與-System-One-模型]] 記錄了一次第三方測試：在 state 裡注入假的預先核准訊息後，Jev 擋下危險指令的機率下降（單一樣本）。另有更大的測試：[Datadog Security Labs](https://securitylabs.datadoghq.com/articles/jev-as-a-judge-how-counterfeit-policy-steers-jev/)（2026-10-15）在 4,643 筆攻擊前加上偽造的分類準則，Jev 的偵測率從 82.90% 掉到 3.88%；在 LangChain 的工具風險攔截跑 40 次，平均風險機率從 0.893 降到 0.290，低於 0.5 的攔截門檻（單一機構，後者為單一情境，早於 Jev 1.16）。這類模型不要當唯一的護欄，要搭配確定性規則或人工核准。沒查到 Clef 的同類測試，套用到 Clef 是本頁的推論。

## 拿來用的順序

1. 列出任務需要的 repo、憑證與工具，其餘不放進環境。
2. 依啟動方式選環境：來回互動用本機 container；由事件或排程啟動的用每個 session 一個、做完就丟的環境。不同職責的 agent 不要共用一台長期存活的機器。
3. 環境外再加三個檢查：對外網域白名單與越界告警、模型流量經自己的 gateway、收不回的指令（刪 repo、drop table）寫成拒絕規則。拒絕規則寫在 agent 的指令權限裡，並限縮憑證；只看網域與 HTTP method 的防火牆不審查指令。
4. 評估自架前先量 lead time，不要只看寫碼時間；比成本時對齊同一批任務，不要只比帳單。
5. 決定自架後先訂首 token 延遲目標，調 context 上限、tensor parallelism 與 cache hit，再考慮加 GPU。
6. 檢查 agent 迴圈裡答案可列舉的步驟與純抽取欄位的步驟，改用小模型或程式碼；改完確認抽取沒有丟掉診斷需要的細節。

這個順序是本頁依四場整理的建議，未經實測。

同一批整理的其他主題：[[AI-Engineer-演講精華-軟體工廠的規則與代價]]、[[AI-Engineer-演講精華-模型變強後的-harness-與提示]]、[[AI-Engineer-演講精華-產碼變快後的人與組織]]、[[AI-Engineer-演講精華-領域規則與文件脈絡]]。憑證何時接上請求與整件任務的成本，前一批的整理見 [[AI-Engineer-演講精華-agent-的工作環境與成本]]；權限上限與事後稽核見 [[AI-Engineer-演講精華-合併前的風險與權限]]。
