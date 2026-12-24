---
title: Ruben Casas 生成式 UI 的三個層級與 MCP Apps
description: Postman 工程師把介面在哪裡跑與模型產生什麼分開，比較靜態元件、宣告式描述與執行期產碼三層，主張後者要放進 MCP Apps 的沙箱
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/hCMrEfPG2Yg-generative-ui-for-mcp
published: 2026-06-04
parent: "[[wiki/01.index]]"
tags:
  - mcp
  - ai-agent
---

# Ruben Casas 生成式 UI 的三個層級與 MCP Apps

模型寫前端已經寫得很好，agent 產品的介面為什麼大多還是聊天框加幾個固定元件？Postman 的 staff engineer Ruben Casas 在 AI Engineer Europe 2026（2026-04-08 至 04-10）用約 17 分鐘整理了這個問題，影片 2026-06-04 上架，原料見 [[AI-Engineer-Casas-Generative-UI-for-MCP-Apps]]。他把「模型到底產生了什麼」分成三層，再說明第三層為什麼需要 MCP Apps 這類有邊界的交付方式。

## 起點：模型寫 UI 的能力跑在介面前面

Casas 回顧 2022 年 11 月的做法：請 ChatGPT 寫元件、複製貼上、修、再來一次，他叫它 "poor man's vibe coding"。他認為轉折在 2025 年最後幾個月，點名當時的 GPT 5.2 與 Opus 4.5。他用一句 prompt 請模型重寫自己的部落格，結果多了他沒要求的搜尋框、模糊動畫與無障礙支援（[2:05](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=125s)）。他說模型寫前端已經比他好，他不介意。

他借 Andrej Karpathy 的說法把現況比成 70 年代只有文字的終端機：有了一台新電腦，圖形介面還沒發明。

## 兩個要分開問的問題

[5:26](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=326s) 起他把兩件事拆開：

1. **UI 在哪裡跑**。一種是每個 SaaS 都在自己的首頁加聊天框；另一種是 ChatGPT、Claude、Gemini 這類 super app，用 MCP Apps 把第三方介面嵌進同一個 agent 環境。哪一種會留下來他不預測，原話是 "Consumers will tell us."
2. **模型產生的是什麼**。這和介面放在哪裡無關，是他這場的主題。

## 三個層級

| 層級 | 模型產生什麼 | 元件誰寫 | 他舉的例子 |
|---|---|---|---|
| Static components | 工具呼叫的參數與資料，當成 props 傳給元件 | 開發者事先寫好 | AG-UI protocol（註冊一個 client tool 對應到 React 元件）、Goose Auto Visualizer |
| Declarative UI | 一份描述介面的 JSON、YAML 或 Python descriptor，由 rendering engine 對應到既有元件 | 開發者，沿用自家 design system | Vercel 的 JSON Render、FastMCP 2 的 Python descriptor |
| Generative components | 執行期直接寫出 HTML、CSS、JavaScript | 模型 | 他在 Postman 做的天氣 agent 實驗 |

第一層是當時多數 agent 的做法，和過去由 server 送資料、client 渲染沒有太大差別，只是資料改由 agent 產生。

第二層他拿 Netflix 的 server-driven UI 類比：每個人的首頁排法不同，用的仍是同一批元件。模型產生的是描述，元件本身沒變。他認為這是當時彈性與一致性之間最好的平衡（[9:35](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=575s)）：保有 design system，輸出可預測，也比較快，而且 "potentially cheaper"，因為不必花 token 從頭產生整個介面。

表中的 FastMCP 2 是他的口述；FastMCP 用 Python 元件描述介面的功能（底層是 Prefab）[從 3.1 才有](https://gofastmcp.com/docs/apps/prefab)，裝 2.x 會找不到。[3.2 起](https://gofastmcp.com/docs/apps/generative)模型還能在執行期自己寫 Prefab 程式、放進沙箱執行，已接近第三層。官方提醒 Prefab 常有破壞性變更，部署前要[鎖定版本](https://gofastmcp.com/docs/apps/overview)（官方文件，未實測）。

## 執行期產生的程式碼要當第三方程式碼看

第三層的流程（[10:38](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=638s)）：agent 發出工具呼叫，工具裡用 reverse sampling 叫回同一個模型，或呼叫另一個模型，產生前端程式碼後送到 client。天氣 agent 在一次工具呼叫裡打天氣 API、編一個笑話、寫出整個介面；投影片上是一張巴黎 12.4 °C 的天氣卡。他的描述是 "There is no component. There is no translation."

2026-12-24 查到的現況：如果 reverse sampling 指的是 MCP 的 Sampling（由 server 請 client 的模型產生內容；依上下文推定，他沒有明說），它在 2026-07-28 版規範已[標為棄用](https://modelcontextprotocol.io/specification/2026-07-28/client/sampling)，新實作不應採用，官方建議改為直接呼叫模型供應商的 API。現在要做第三層，該選「工具自己呼叫模型」這條路，並自行承擔 API 金鑰與費用。

問題在信任（[11:25](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=685s)）：不信任第三方程式碼的話，也不該信任 LLM 產生後直接呈現給使用者的程式碼。這一層需要一個交付模型，要有 boundary、containment 與 sandbox。

## 為什麼選 MCP Apps

[11:55](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=715s) 他列的理由：

- 協定本身提供 authentication、tool calling，以及 UI 與 agent 之間的訊息傳遞。
- 預設就有 sandbox，用的是 double iframe。
- 當時已是第三方 UI 交付的預設做法，也能拿來交付第一方 UI。

最後一點他舉 Anthropic 的 visualizer 功能：Anthropic 可以為 Claude 另做一套渲染與交付機制，卻選了 MCP Apps。他的推論是，其他團隊的第一方介面也可以這樣做。

## 下一步是共同編輯

Casas 認為「漂浮視窗」這種想像太直覺。他引用一個類比：電視剛出現時，最早的節目是架了攝影機的廣播節目。他自己押的方向是人與 agent 共用同一份成品（[14:59](https://www.youtube.com/watch?v=hCMrEfPG2Yg&t=899s)）：Excalidraw MCP App 產生一張 canvas，使用者可以叫 agent 改，也可以自己動手點選修改。他明說這段是推測。

## 強度與限制

- 講者任職 Postman，自述過去一年在做生成式 UI 與 MCP Apps；天氣 agent 是內部實驗，演講沒有提供程式碼、使用量或失敗案例。
- 宣告式做法較快、較省 token 是他的判斷，原話帶 "potentially"，沒有量測。
- Anthropic 為什麼選 MCP Apps 是外部人的解讀，不是 Anthropic 的說明。
- double iframe 能擋下哪些攻擊，演講沒有展開。[官方文件](https://modelcontextprotocol.io/extensions/apps/overview)寫的設計目標是：app 不能存取父頁 DOM、讀 host 的 cookie 或 local storage、導向父頁或在父頁執行腳本；這不是獨立的安全測試。各 client 支援不一，2026-12-24 的[社群維護支援表](https://modelcontextprotocol.io/extensions/client-matrix)列了 Claude 網頁版與桌面版、ChatGPT、VS Code GitHub Copilot、Cursor、Goose 等，Claude Code 那格是空的。
- 對模型能力的描述（GPT 5.2、Opus 4.5）是演講當時的觀感，沒有評測。

跨場對照見 [[AI-Engineer-演講精華-MCP-與-agent-平台]]；同一場會議裡 [[David-Soria-Parra-MCP-在-agent-連接層的位置與路線圖]] 從協定維護方說明 MCP applications 的定位，並提到它只有 web 介面能支援。既有頁：[[MCP-無狀態化-2026-07-28]] 記錄 MCP Apps 是需要 client 與 server 雙方 opt-in 的擴充（演講前的 [2026-01-26 穩定版規範](https://github.com/modelcontextprotocol/ext-apps/blob/main/specification/2026-01-26/apps.mdx)就已如此規定），可接這場談的交付機制；[[Robert-Brennan-四種隔離-coding-agent-的沙箱]] 處理的是 agent 執行指令的環境，和這場把產生的介面程式碼關進 sandbox 是同一個原則用在不同層。
