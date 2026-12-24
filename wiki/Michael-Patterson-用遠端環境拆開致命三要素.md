---
title: Michael Patterson 用遠端環境拆開致命三要素
description: Coder 講者說明私有資料、不可信內容與對外通訊如何在筆電上的 agent 湊齊，並提出遠端工作區、模型代理與指令防火牆三道防線
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/abw_m-DRi1k-lethal-trifecta-is-already-on-your-laptops
published: 2026-10-10
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - dev-environment
---

# Michael Patterson 用遠端環境拆開致命三要素

筆電上的 coding agent 讀得到本機檔案與憑證，會把外來的 log 與工單讀進 context，還能連網。Coder 的 Staff Solutions Engineer Michael Patterson 在 [[AI-Engineer-Patterson-Lethal-Trifecta-on-Your-Laptops]] 用 Simon Willison 提出的 **lethal trifecta** 說明這三件事湊在一起的後果，接著談企業導入時各角色會問什麼，最後介紹三道放在基礎設施層的防線。現場 demo 因時間不足取消，整場只有架構說明。 Willison 本人在 2025 年年中講解這三個條件的演講見 [[Simon-Willison-2025-上半年的-LLM-與鵜鶘基準]]。

## 三個要素與各自的角色

[5:06 起](https://www.youtube.com/watch?v=abw_m-DRi1k&t=306s)：

| 要素 | 在攻擊路徑中的角色 | 講者舉的例子 |
|---|---|---|
| 存取私有資料 | 目標 | 個人檔案、憑證、公司 IP、資料庫 |
| 接觸不可信內容 | 把 agent 帶偏的入口 | 錯誤訊息、支援工單、CI/CD log、被改過的文件 |
| 對外通訊 | 出口 | 把資料送上網，也能把東西下載進環境 |

他的分級（[6:06](https://www.youtube.com/watch?v=abw_m-DRi1k&t=366s)）：只有一項問題不大，湊到兩項在企業環境就不能接受，三項全有時出事只是時間問題，原話 "It's not if, it's when"。閱讀頁註明這是風險判斷，演講沒有提供機率量測。

攻擊情境（[6:36](https://www.youtube.com/watch?v=abw_m-DRi1k&t=396s)）列了三種：prompt injection（惡意指示藏在 agent 會信任的資訊來源）、context poisoning（污染 agent 會取用的文件或資料）、privilege escalation。第三項閱讀頁做了修正：講者描述的機制是惡意內容讓 agent 誤用**已經拿到**的權限去 drop table 或上傳資料，演講沒有描述取得額外作業系統權限的攻擊。權限給得寬的理由通常是 "because it needs access to do the work"。

## 對應的三個原則

[8:06](https://www.youtube.com/watch?v=abw_m-DRi1k&t=486s)，他稱為 trifecta of agent security：

1. **把 agent 和使用者的機器分開**：放進虛擬環境，私有檔案留在筆電，破壞性操作發生在另一台機器上。
2. **管住對外通訊**：環境放在組織的 VPN／VPC 內，流量經防火牆，只能連允許的網域；越界時要有告警，並能停掉 agent 或關掉那台 VM。
3. **收緊憑證**：只給任務需要的權限。

他說 agent 安全和一般的安全實務沒有差別，錯在以為模型夠強就可以什麼都給。閱讀頁補了一個條件：分開機器的保護效果，取決於私有檔案和高權限憑證有沒有真的留在遠端環境之外。

## 導入時要回答三群人

[10:05](https://www.youtube.com/watch?v=abw_m-DRi1k&t=605s)：導入前需要 CISO 的安全核准、DevOps 願意推到各團隊、具體的使用情境。公司不給正式管道時，開發者會在筆電上用個人的 Claude 或 ChatGPT 訂閱照做，他稱為 **shadow AI**；許多沒人看見的 agent 同時在組織裡動作，他說業界開始叫 **ninja AI**（[11:05](https://www.youtube.com/watch?v=abw_m-DRi1k&t=665s)）。

| 角色 | 在意的事 |
|---|---|
| CISO | agent 怎麼守安全規範、出事誰負責；要的是能強制執行的邊界 |
| 平台與維運 | 對 LLM 供應商的每次呼叫都要看得到；環境要能重複部署；告警太多時真正要處理的事件會被淹掉（alert fatigue） |
| 開發者 | 技術債、程式膨脹、漏洞、花時間修 AI slop；agent 無人看管開出一批 PR 時，出事由誰負責 |

## 三道基礎設施防線

| 防線 | 作用的時點 | 做法 | 閱讀頁指出的缺口 |
|---|---|---|---|
| Cloud development environment（[15:35](https://www.youtube.com/watch?v=abw_m-DRi1k&t=935s)） | agent 在哪裡執行 | 經 URL、RDP 或 SSH 連到安全與平台團隊核准的遠端工作區；agent 只碰得到刻意放進去的程式碼、憑證與資料 | 安全效益來自控制環境內容與存取，光是搬到雲端沒有用 |
| Model proxy（[18:05](https://www.youtube.com/watch?v=abw_m-DRi1k&t=1085s)） | 請求送到 LLM 供應商之前 | 組織自己的 gateway 檢查、清洗並記錄流量；例子是 prompt 裡誤放的信用卡資料在轉送前被移除 | 講者說也能剝掉注入指令，但沒給偵測方法或準確率 |
| Agent firewall（[19:05](https://www.youtube.com/watch?v=abw_m-DRi1k&t=1145s)） | 指令執行時 | 沒核准過的指令一律拒絕；例子是 `gh repo delete` 與 drop table | 口述是「看 process log」；要擋下就得在執行前攔截，錄影沒說攔截怎麼實作 |

代理和防火牆管的是兩條路。閱讀頁原句："A sanitized prompt does not by itself prevent repository deletion, and a denied shell command does not by itself remove sensitive data from a model request."

Coder 自家的 Agent Firewall 並不像講者描述的那樣審查指令，它過濾的是 HTTP／HTTPS 請求，[規則](https://coder.com/docs/ai-governance/agent-firewall/rules-engine)只看 method、domain、path，沒有符合的就拒絕。照這套規則推論，`gh repo delete` 只能靠擋下對 GitHub API 的請求攔住，刪除工作區裡的檔案則管不到，指令層要另靠 agent 的權限規則與限縮的憑證（規則範圍為官方文件，推論部分未實測）。

遠端工作區另一個理由是依賴事先備好。筆電是 Python 3、專案要 Python 2 時得另建虛擬環境；把 agent 丟到空機器上叫它跑專案，它會先讀內容再開始下載依賴，來源不受控，registry 也可能被污染。

收尾（[20:05](https://www.youtube.com/watch?v=abw_m-DRi1k&t=1205s)）："It's okay to go slow"，先想清楚架構與基礎設施需要什麼，並讓 agent 的每個動作看得到。

## 強度與限制

- **利益關係**：講者是 Coder 員工。三道防線對應被取消的 demo 標題「Coder Workspaces, AI Bridge, and Agent Boundaries」，都是自家產品；整場沒有任何實際攔截的示範或成效數據。產品功能以官方文件為準。到 2026-12-24，AI Bridge 已改名 [AI Gateway](https://coder.com/docs/ai-governance/ai-gateway)；Agent Boundaries 已改名 Agent Firewall，[官方文件](https://coder.com/docs/ai-governance/agent-firewall)並標明正逐步淘汰（未給終止日期），改建議組合 kernel、網路與憑證三種隔離的[沙箱做法](https://coder.com/docs/templates/extending-templates/sandbox-agents)。現在要建第三道防線，不宜從這個產品開始。
- **開場軼事**：投影片寫 Jason Lemkin 稱讚 Replit 兩天後回報正式資料庫被刪，內含 1,206 位主管與 1,196+ 家公司的資料。閱讀頁註明這段只用來說明代價，沒有分析當時的權限、指令或防護；口述先說「不到二十四小時」再改口兩天。
- **分級是經驗法則**：「一項可以、兩項不行」沒有資料支持。
- **勿引用**（口述、閱讀頁未採用）：Coder 是 "eighty million dollar company"（未說明是估值或募資）；客戶含 "six of the top ten big banks"（講者自己加了 "I believe"）；Claude Code "came out last March"。

把信用卡號擋在模型請求之外的時機，[[CJ-Avilla-用權限上限與事後稽核限制-agent]] 也談到：該頁記錄檢查必須在推論前執行、工具核准來得太晚，和這裡把檢查放在 model proxy 是同一個位置。本機沙箱與 cloud session 各管到哪裡，[[Claude-Code-放手運行的安全與驗證]] 有逐項對照，可補這場沒示範的實作層。跨場對照見 [[AI-Engineer-演講精華-隔離-coding-agent-與自架推論]]。
