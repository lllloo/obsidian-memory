---
title: Peter Steinberger OpenClaw 的安全通報洪水與基金會治理
description: OpenClaw 作者報告 69 天收到 1,142 件安全通報的分流方式、嚴重度分數與實際暴露的落差、個人 agent 的信任模型，以及為何成立獨立基金會
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/zgNvts_2TUE-state-of-the-claw
published: 2026-04-17
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - agent-framework
---

# Peter Steinberger OpenClaw 的安全通報洪水與基金會治理

一個五個月大的開源專案，69 天內收到 1,142 件 security advisory，維護者要怎麼活下來？OpenClaw 作者 Peter Steinberger 在 AI Engineer Europe 2026（2026-04-08 至 04-10）做了約 17 分鐘的現況報告，接著是與主持人 swyx 的 AMA，影片 2026-04-17 上架，原料見 [[AI-Engineer-Steinberger-State-of-the-Claw]]。他當時已加入 OpenAI，同時在籌設 OpenClaw Foundation。除另註日期的現況外，以下數字都是 2026 年 4 月的狀態，多數來自投影片。

他的做法是每件通報都由人讀，要求回報者指出跨越了哪一條安全邊界，無法重現就關閉。他認為嚴重度分數和一般安裝的實際暴露有落差；但到 2026-12-14，標為 high 的 813 件已有 250 件公開，不能因為駁回率高就忽略公告。

## 規模與維護者集中度

投影片的數字（[1:51](https://www.youtube.com/watch?v=zgNvts_2TUE&t=111s) 前後）：第一個 commit 之後五個月，350K+ GitHub stars、29,348 個 commit、1,747 位貢獻者、27,771 個已合併的 PR。口頭說的是約三萬 commit、接近兩千位貢獻者。貢獻高度集中：投影片上 steipete 有 26,557 個 commit，第二名 vincentkoc 是 4,256。Steinberger 說工作正慢慢分散出去。

## 1,142 件通報怎麼分流

| 項目 | 數字 | 出處 |
|---|---|---|
| 通報量 | 69 天 1,142 件，約每天 16.6 件 | 投影片與口頭 |
| 標為 critical | 99 件 | 口頭 |
| 已發布／已關閉 | 約 469 件發布，60% 關閉 | 口頭 |
| critical 的去向 | 99 件裡 13 件發布，87% 駁回 | 投影片「The 87% Rule」 |
| 對照 | Linux kernel 每天約 8 到 9 件，curl 約 600 件 | 口頭；投影片註明 curl 是六年累計 |
| 人力成本 | 約 5,700 小時、未編預算的志工分流時間 | 投影片估計 |

到 2026-12-14，[官方安全頁](https://openclaw.ai/security)累計 2,044 件通報、723 件已修並公開。標為 critical 的 145 件關掉 128 件（約 88%），和演講時一致；但[標為 high 的 813 件只關掉 507 件](https://openclaw.ai/security/snapshot.json)（約 62%），已公開的 high 有 250 件。所以駁回率高不代表公告可以忽略（專案自己的分類，無第三方覆核）。

他的經驗法則（[5:07](https://www.youtube.com/watch?v=zgNvts_2TUE&t=307s)）："the higher they are screaming how critical they are, the more likely it's slop"。多數通報看起來是 agent 產生的，但他還不敢讓 agent 自己判定，每件都得有人讀（[14:57](https://www.youtube.com/watch?v=zgNvts_2TUE&t=897s)）。通報很少附修補，附了通常也是很差的修補；早期他趕著修，結果把產品弄壞。

投影片列的處理規則：無法重現就關閉；要求回報者指出跨越了哪一條安全邊界；一位 NVIDIA 工程師每天處理 6 到 12 件新通報，關掉重複的、其餘轉給維護者；不設 bug bounty。

## 嚴重度分數與實際暴露

| 案例 | 內容 | Steinberger 的說法 |
|---|---|---|
| CVSS 10 的權限提升（[7:14](https://www.youtube.com/watch?v=zgNvts_2TUE&t=434s)） | 投影片：配對 token 可以換到 admin 權限，因為程式檢查了裝置的權限、漏了呼叫者的權限。口頭舉的情境是只給讀取權限的裝置拿到寫入權限 | 照評分規則是 10 分，他接受；但一般安裝是使用者要嘛有 gateway 權限要嘛沒有，縮權模式沒人在用 |
| 「1-click RCE」（[12:38](https://www.youtube.com/watch?v=zgNvts_2TUE&t=758s)） | 惡意連結可讓 gateway token 被送給攻擊者，比利時資安單位為此發了公告 | 預設與建議的設定下 token 只在本機或私有網路；投影片記修補加了新 gateway 的確認提示與 WebSocket origin 檢查 |
| 仿冒套件 | 投影片稱 GhostClaw：在 npm 冒名並竊取憑證 | 在專案控制之外，其他專案也遇到 |
| Axios 供應鏈（[9:25](https://www.youtube.com/watch?v=zgNvts_2TUE&t=565s)） | OpenClaw 沒有直接用 Axios，是 MS Teams 或 Slack 的依賴用了、且沒有 pin 版本 | 照樣受影響 |
| NemoClaw 沙箱（[5:57](https://www.youtube.com/watch?v=zgNvts_2TUE&t=357s)） | NVIDIA 為 OpenClaw 做的 plugin 與安全層 | 他把它接上 Codex Security，半小時內找到約五種逃出沙箱的方法 |

他用最後一例說明趨勢：AI 工具找多段串接漏洞的能力變強，軟體的做法得跟著改。

演講後 Trail of Bits 做了審計，24 件有評級的通報沒有 critical、2 件 high，都已修復；[最常見的問題是權限在步驟之間遺失](https://openclaw.ai/blog/openclaw-trail-of-bits-engagement-recap)（2026-09-21，OpenClaw 自己的摘要）。2026-11-19 又公告一個 high：[受限的 agent 可不經核准改設定，進而開啟主機指令執行](https://github.com/openclaw/openclaw/security/advisories/GHSA-pw3x-g8v8-fvj2)，已有修補版。靠縮權限制 agent 的人要更新到修補版，別把它當成足夠的隔離。

## 他承認的風險與他要求的前提

投影片「The honest assessment」把問題分三類：prompt injection 這類 LLM 風險、OpenClaw 自己出的 bug、操作者把 gateway 暴露到網際網路。投影片說明記他承認有些 bug 破壞了專案自己的信任假設，也承認應該從第一天就配專職安全人力。

最大的風險他歸到 Simon Willison 的 **lethal trifecta**（[14:02](https://www.youtube.com/watch?v=zgNvts_2TUE&t=842s)）：能讀你的資料、會接觸不可信內容、又能對外通訊的 agent 都有這個問題，不限 OpenClaw。

OpenClaw 文件寫的信任模型（[11:15](https://www.youtube.com/watch?v=zgNvts_2TUE&t=675s)）：

- 個人 agent 只有本人能對它下指令。
- 放進群組就打開 sandbox，因為能跟 agent 說話的人都能讓它做它做得到的事。
- 團隊 agent 只該知道整個團隊可以知道的資訊。
- 投影片補充：一個 gateway 假設一位可信的操作者，彼此不信任的使用者要分開 gateway 與憑證。

2026-12-24 的[官方文件](https://docs.openclaw.ai/gateway/security/trust-model)容許成員彼此信任的團隊共用一個 gateway，彼此不信任的人則要分開。第三條不會自動成立：沒開 sandbox 的 agent [預設能讀同一個 gateway 上所有 agent 的 session](https://docs.openclaw.ai/gateway/config-tools/sessions-and-subagents)，包括其他使用者的對話。個人與團隊 agent 放在同一個 gateway 時，可以開 sandbox、把 `tools.sessions.visibility` 設為 `agent` 或 `self`，或關掉 `tools.agentToAgent.enabled`（官方文件一手，未實測）。

他對外部報告的不滿集中在「沒照這些前提設定」，舉的例子是論文 Agents of Chaos（投影片：20 位研究者、兩週、六個 OpenClaw agent、11 個案例）：

- **他的批評**：作者用四頁寫架構卻沒提安全文件，還改了程式讓 agent 以 sudo 模式執行，而且沒寫進報告。sudo 一事是他轉述對方的回答，演講裡沒有對方的說法。
- **與論文不符的地方**：[2026-02-23 的 v1](https://arxiv.org/html/2602.20021v1) 已寫明 agent 有不受限的 shell、部分有 sudo、沒有工具限制，但沒提改程式（preprint）。
- **他肯定的部分**：同一張投影片的說明記他認為論文問了對的問題，也就是 agent 怎麼知道自己為誰服務、權限到哪裡為止。

投影片另列 SecurityScorecard 回報 135,000+ 個暴露的 instance、分布 82 國。

關於 prompt injection（[35:55](https://www.youtube.com/watch?v=zgNvts_2TUE&t=2155s)），他說自己想得還不夠多。當時的前緣模型對標成不可信的網頁或 email 內容已經不太會中招；能無限次對 agent 發訊息的人仍有機會成功。沒受過防禦訓練的小模型接上瀏覽器或 email 讓他擔心，所以 OpenClaw 在使用者選小模型時會警告。

## 基金會：不能只屬於一家公司

Steinberger 否認「OpenAI 買下 OpenClaw」的說法。他的理由是專案要成功就不能在單一公司底下，要能接任何模型，包含本機模型，所以他用 "building Switzerland" 形容基金會（[16:52](https://www.youtube.com/watch?v=zgNvts_2TUE&t=1012s)）。基金會成立後能用捐款聘全職維護者。當時手續接近完成，卡在銀行。

基金會已在 [2026-07-08 宣布成立](https://openclaw.ai/blog/introducing-openclaw-foundation)，是美國 501(c)(3) 非營利組織，並聘了全職團隊，宣布時最大捐助者是密西根大學。但公告也寫明技術決定仍由 Steinberger 做，而他在 OpenAI 內帶領 Claw Labs，OpenAI 也是主要捐助者之一（基金會自述，未查登記或財報）。

他刻意不多找 OpenAI 的人，免得看起來像被接管；提到的參與者來自 NVIDIA、Microsoft、Red Hat、Telegram、Salesforce、Slack、Tencent、ByteDance。他把經營基金會比成難度更高的開公司：事情一樣多，人卻是不能直接指揮的志工。

## AMA 裡的開發做法

- **平行 session**（[25:32](https://www.youtube.com/watch?v=zgNvts_2TUE&t=1532s)）：模型慢的時候他同時開近 10 個 session，回應變快後剩五、六個。他說同時做六件事並不自然，是 token 還不夠快時的權宜做法。
- **dark factory**（[26:32](https://www.youtube.com/watch?v=zgNvts_2TUE&t=1592s)）：不看程式碼就合併，他認為越來越做得到。他反對的是一開始就把要做的全部定好，原話 "I just don't think you can build good software in that way"。他的做法是做一段、用一用、有新想法再改 prompt。PR 也不能全自動合併，因為外部貢獻會把產品拉向各種方向，agent 不知道哪個方向對。
- **人該練什麼**：taste（最低標準是聞得出 AI 味）、system design，以及說不。他的理由是單一點子很少出問題，出問題的是很多點子怎麼合在一起。
- **架構**（[39:53](https://www.youtube.com/watch?v=zgNvts_2TUE&t=2393s)）：前一個月把原本的義大利麵程式改成全部是 extension 或 plugin，記憶、wiki、dreaming 都能替換，不必每個實驗都送 PR 進核心。dreaming 是整理 session log 與記憶的功能，他說出貨的只是第一小步。
- **資料掌控**：他做 OpenClaw 的動機之一是資料留在自己手上，需要頂級模型時才送一小部分出去。

## 強度與限制

- 講者是專案作者，對外部批評有明確立場。
- 專案與通報數字多來自投影片，口頭講的是約數；5,700 小時是估計，沒有算法。
- 「半小時約五種逃逸」是他自己的一次操作。他說 Codex Security 用的模型比公開版本強，這點是自述。投影片另寫某個 agent 單一 session 找到 18 種繞過指令混淆偵測的方法、偵測器繞過率 90%，沒有方法說明。
- 他說「99% 的情況」使用者不是有 gateway 權限就是沒有，這是修辭性的數字，**勿引用**。
- 「GitHub 史上成長最快的專案」是他與主持人的說法，沒有附來源，**勿引用**。
- 閱讀頁自註逐字稿的標籤與用字未經逐行編輯審閱；逐字稿有幾處被遮蔽。
- 模型對 prompt injection 的抵抗力是他的使用觀察，沒有測試數據。

## 相關頁

- [[AI-Engineer-演講精華-MCP-與-agent-平台]]：跨場對照。
- [[OpenClaw-與-Hermes-Agent-比較]]：記錄 Gateway 作為信任域的架構與這場之後的版本演變，可接這場的信任模型。
- [[OpenClaw-與-Hermes-的實地使用心得]]：收使用者端的說法。其中「每次更新都有東西壞」的抱怨，可以和 Steinberger 在這場的自述對照：他說前兩三個月很多 release 出問題，原因是被通報淹沒。
- [[Michael-Patterson-用遠端環境拆開致命三要素]]：把同一個 lethal trifecta 用在企業的 coding agent，給的是基礎設施層的做法。
