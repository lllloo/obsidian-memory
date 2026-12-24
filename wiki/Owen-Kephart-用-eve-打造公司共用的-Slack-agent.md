---
title: Owen Kephart 用 eve 打造公司共用的 Slack agent
description: 共用 Slack agent 要解決的事：依提問者的身分取憑證、session 存活過機器、憑證不進沙箱，並分層測試核准流程
created: 2026-12-18
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/8ySD9XA19_Y-build-your-own-agent-harness-eve-vercel
published: 2026-12-09
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - agent-framework
---

# Owen Kephart 用 eve 打造公司共用的 Slack agent

在 Vercel，公司 Slack bot 回得慢就可能開事故。Owen Kephart 在 [[AI-Engineer-Kephart-Build-Your-Own-Agent-Harness-with-eve]] 介紹 Vercel 開源的 agent framework [eve](https://github.com/vercel/eve)（演講時是 1.0 候選版，[正式版](https://github.com/vercel/eve/releases/tag/eve%401.0.0)已於 2026-11-15 發布，`experimental` 介面仍不保證相容），現場做了溫度轉換、多人國旗問答與人工核准。本機 agent 只服務坐在前面的人；放進全公司共用的 Slack，就多出下面幾個問題。 Vercel 內部資料 agent D0 幾次重寫、最後走到 Eve 的經過，見 [[Andrew-Qu-資料-agent-從大提示到檔案系統與-skill-的重寫]]。

## 誰在問，用誰的權限

共用 service account 的兩難：權限開大，工程師可能撈到財務資料；收到人人都安全的程度，agent 幾乎做不了事。Vercel 內部做法是用**發問者本人的權限**（[10:11](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=611s)）。第一次用 Notion 工具時，框架攔下工具呼叫、要求連結帳號；同事加入同一串問「把 Owen 看得到的都拿來」，必須連自己的帳號，拿到的是自己的權限。討論串決定對話，當下這則訊息的作者決定用誰的憑證。

連結帳號和核准呼叫是兩件事：前者決定工具能用誰的權限，後者讓人看過這次呼叫的參數再放行。核准由框架在模型提出呼叫和實際執行之間強制，不靠模型自律。

## 等人核准時釋放算力

一個 Slack 討論串就是一個 session，不能每串都佔一個行程。eve 用 serverless 函式加 durable workflow：每一步的開始、完成與輸出寫進持久儲存。遇到要核准的操作，函式可以整個退出；幾天後有人按核准，新的呼叫讀事件紀錄接著做。按鈕帶來決定，紀錄帶來脈絡。這份紀錄也是 session 歷史；被問到刪除時，講者說託管版加密儲存，刪除的單位是 workflow run。2026-12-24 查到的現況：eve [不能隨需刪除某個 session 或某人的全部 session](https://eve.dev/docs/guides/deployment/data-storage-and-residency)；[刪 workflow run](https://workflow-sdk.dev/docs/observability/retention) 只對已結束的有效，等核准中的要先取消；trace、Slack 訊息與 memory 要各自刪。

## 憑證不放沙箱

把整個 agent 塞進沙箱很方便，但憑證檔也在裡面。agent 工具失敗後可能自己找別的方式認證，普通的大量讀檔指令也可能意外讀到金鑰；一旦進了模型輸入就得換金鑰，兩種情況都不需要 agent 有惡意。eve 把 agent loop 與憑證放在 serverless 主機行程，只把要執行的指令送進沙箱。沙箱裡的程式要打 GitHub 時，講者描述的方向是在沙箱外放 proxy 代為加上憑證；他說這還在進行中，有些服務不適用。這和 [[CJ-Avilla-用權限上限與事後稽核限制-agent]] 的 egress 注入是同一個設計。2026-12-24 查到的現況：[Vercel Sandbox 後端](https://eve.dev/docs/concepts/security-model)已能為指定網域設 `transform`，由沙箱防火牆代加憑證；但規則若含 `*` 全開，SSH 這類[辨識不到網域的連線會原樣放行](https://vercel.com/docs/sandbox/concepts/firewall)，要擋就用不含 `*` 的允許清單（官方文件，未實測）。

## 新 skill 會搶走舊流程

一個新 skill 的描述寫得太熱情，模型就開始拿它回答原本由財務 skill 處理的問題，財務 skill 一行沒改。加了一堆不相關的工具也會佔 context，讓原本的流程變差（十個加五十個是講者的假設例子，不是量測門檻）。所以每次加工具或 skill 都要重跑既有的 session 評估，檢查載入了哪個 skill、跑了哪個工具。

## 三層測試

[41:24](https://www.youtube.com/watch?v=8ySD9XA19_Y&t=2484s)：單元測試管確定性程式碼；session 評估管 agent 行為，例如問 15°C 時要同時斷言「模型呼叫了轉換工具」和「框架要求了核准」；channel 測試管人看到的介面，Vercel 用內部的 Slack 模擬器在 PR preview 裡測。只看答案對不對，可能藏住兩種錯：模型沒用工具自己算，或工具沒經核准就跑了。這個分層可對照 [[Ido-Pesok-Evals-不是單元測試]]。

## 強度與限制

講者是 eve 開發者。現場最後一段（討論串內不必 @ 也能回應）因搜尋工具故障沒做出來，現在[官方 Slack 文件](https://eve.dev/docs/channels/slack)有完整寫法，前提是 Slack app 訂閱 `message.channels` 並有 `channels:history` 權限；Slack 模擬器當時是內部工具。對外產品的建議是用應用程式碼包住 agent 回應，在轉送前攔下失敗，不要讓模型自己說「出錯了」。跨場對照見 [[AI-Engineer-演講精華-agent-的工作環境與成本]]。
