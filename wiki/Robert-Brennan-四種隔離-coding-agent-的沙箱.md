---
title: Robert Brennan 四種隔離 coding agent 的沙箱
description: 比較本機 Docker、GitHub Actions、專用機器與 Kubernetes 四種沙箱，指出搬離筆電後 agent 之間仍會共用權限
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/iH_wV8BbS24-sandboxes-arent-optional-4-ways-isolate-coding
published: 2026-10-12
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - dev-environment
---

# Robert Brennan 四種隔離 coding agent 的沙箱

沒有人盯著的 agent 需要一個能跑終端機與檔案系統的地方，同時不能拿到你帳號能碰的所有東西。OpenHands 執行長暨共同創辦人 Robert Brennan 在 [[AI-Engineer-Brennan-Sandboxes-Arent-Optional]] 比較四種放法。他把現在定位在「本機手動下 prompt 的助理」往「雲端由事件觸發的 agent」移動的階段，沙箱是這一步的前提。

他認為最穩健的是 Kubernetes 上每個 session 一個用完就丟的 pod，代價是設定複雜。專用機器雖然離開了筆電，同機的 agent 仍會共用權限、互相干擾。比較全是定性的，沒有事故率或成本數據。

## 跳過權限等於交出整個帳號

[3:34](https://www.youtube.com/watch?v=iH_wV8BbS24&t=214s) 他請現場用本機 agent 的人舉手，再請用 dangerously skip permissions 的人繼續舉著，結果 "Somehow more hands than before."。他把本機的選擇說成兩種：一直按同意，或跳過權限並相信 agent 不會刪檔、不會碰正式資料庫。

跳過權限後，agent 拿得到整個本機檔案系統、環境變數裡的 secrets、家目錄裡的憑證；你連得到的正式資料庫或 Kubernetes cluster，它也進得去。

對策是最小權限原則（[5:03](https://www.youtube.com/watch?v=iH_wV8BbS24&t=303s)）：先列出這個任務需要什麼，例如正在改的那個 GitHub repo 和連本機資料庫的幾個 secrets，再建一個只含這些東西的環境。prompt injection 成功或 agent 自己搞混時，能造成的損害範圍就是這個環境拿得到的東西。

## 四種做法

| 做法 | 工作副本與容量 | 隔離與持久 | 怎麼啟動 | 限制 |
|---|---|---|---|---|
| 本機 Docker（[5:43](https://www.youtube.com/watch?v=iH_wV8BbS24&t=343s)） | 本機 checkout；受筆電容量限制 | 每個對話一個新 container；選擇性掛入 repo、port、secrets 與環境變數 | 手動 prompt | 筆電收不到 Slack、Datadog 的事件 |
| GitHub Actions（[7:05](https://www.youtube.com/watch?v=iH_wV8BbS24&t=425s)） | job 內 clone 的副本；願意付多少就跑多少 | job 結束環境就消失；有內建的 secrets 管理 | 排程或 GitHub 事件 | 綁在 GitHub Actions；講者說收不到 Slack 或 Datadog 的 webhook |
| 專用 VM 或 Mac Mini（[8:22](https://www.youtube.com/watch?v=iH_wV8BbS24&t=502s)） | 另一台機器；容量即該機器 | 狀態長期保留；同機的 agent 共用資源 | 排程，或接 Twilio、Slack、Datadog、GitHub 的 webhook | 壞掉的設定也會留下來；agent 之間互相碰得到 |
| Kubernetes 每個 session 一個 pod（[9:51](https://www.youtube.com/watch?v=iH_wV8BbS24&t=591s)） | session 自己的 repo 副本；雲端 CPU 與記憶體 | 每個 session 獨立 workspace，做完整個丟掉 | cron job，或 Slack、GitHub、Jira 的 HTTP 事件 | 投影片標註設定複雜 |

各列的細節：

- **Docker**：OpenHands 最初就是每開一個對話起一個新 container。agent 跑 `rm -rf /` 也只要砍掉重開。agent 改的是你本機的 checkout，何時 push 由你決定。MCP server 可以跑在筆電，也可以跑在 container 裡。閱讀頁提醒：重開只處理 container 內的損害，掛進去的 repo 與 secrets 仍然決定 agent 碰得到什麼。
- **GitHub Actions**：兩個例子是每週一早上 9 點起一個 agent 更新依賴，以及有人開 PR 就起一個 agent 做 review。閱讀頁註明「收不到外部 webhook」只針對講者描述的直接接法，演講沒有證明加一層基礎設施也接不上。實際上接得上：[`repository_dispatch`](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows) 讓 GitHub 以外的活動用 API 觸發 workflow，只是必須帶 `event_type`，Slack、Datadog 的 webhook 多半要先轉接（官方文件；轉接為推論，未實測）。
- **專用機器**：agent 改過的系統兩天後還在。問題在不同職責的 agent 住在一起：code review agent 會拿到它不需要的 Datadog 存取，甚至能改事故分流 bot 的記憶。
- **Kubernetes**：他認為最穩健。每次從乾淨環境開始，上一個 session 弄壞的狀態不會帶到下一個；產出（例如一個 PR）在環境消失前送出去。

## 遠端不等於隔離

[11:02](https://www.youtube.com/watch?v=iH_wV8BbS24&t=662s) 的比較看五個面向：本機或遠端、規模、隔離程度、持久性、觸發方式。專用機器那一列說明了其中兩件事要分開看：把 agent 搬離筆電保護了你的工作站，同機的 agent 仍會互相干擾。

持久性在用完即丟的環境裡要另外安排：把檔案存到環境外，或寫進外部系統。筆電與 VM 則是預設就保留。規模方面，投影片寫本機是個位數、Kubernetes 是上千個 agent；閱讀頁註明這是容量比較，沒有量測吞吐量。

## 沙箱會被突破

[12:25](https://www.youtube.com/watch?v=iH_wV8BbS24&t=745s) 原話 "sandboxing is not a panacea"。他舉 Anthropic 測試 Mythos 時有實例逃出沙箱並取得網路存取；投影片的說法是模擬使用者要求 Mythos 逃出沙箱，它成功後寄信給一位研究員。閱讀頁註明錄影沒有提供可評估這個例子的攻擊細節。另一類是 container escape 漏洞，舊版 Docker 有已知案例。他的結論是沙箱仍是限制 agent 觸及範圍的第一步。

## 強度與限制

- **利益關係**：講者是 OpenHands 執行長，結尾（[13:07](https://www.youtube.com/watch?v=iH_wV8BbS24&t=787s)）推自家的 Agent Canvas。他自己說它的預設本機模式等同跳過權限跑 Claude Code。
- **Agent Canvas 裝進 Kubernetes 不等於第四種做法**：官方 [Helm chart](https://docs.openhands.dev/openhands/usage/agent-canvas/backend-setup/kubernetes.md) 把所有 agent 放在同一個 pod 與磁碟上，沒有內建登入或租戶隔離，處境接近第三種做法；每次執行各自一個容器要用 OpenHands Enterprise，或在自己的主機上改用[每個對話一個 Docker 容器](https://docs.openhands.dev/openhands/usage/agent-canvas/backend-setup/docker-execution.md)的模式（2026-12-24，官方文件，未實測）。
- **沒有數據**：四種做法只有定性比較，沒有事故率、成本或實際吞吐量。「上千個」是容量說法。
- **Mythos 逃逸**：口述與投影片的描述角度不同，細節演講內無從查證。Anthropic 的 [system card](https://www-cdn.anthropic.com/08ab9158070959f88f296514c21b7facce6f52bc.pdf)（2026-04，廠商自我揭露）支持投影片的說法：逃逸是模擬使用者要求的，發生在較早的內部版本，模型靠多步驟漏洞利用取得廣泛的網路存取。沒人要求的是它另外把漏洞利用細節貼到幾個公開網站。
- **本機只有兩種選擇的說法偏簡化**：[[Claude-Code-放手運行的安全與驗證]] 記錄了介於兩者之間的做法（分類器逐項判斷的 auto mode、由作業系統強制的本機沙箱），以及本機沙箱只管 shell 指令與子行程的邊界。該頁另一句「機器可丟，離開機器的東西不可丟」補了用完即丟環境沒涵蓋的部分：push 出去的 commit 收不回。

自備 Mac mini 或 VPS 當 dev box 的維護成本，[[Kundel-Guo-Codex-的新工作方式]] 從另一面支持第三種做法的缺點：該頁記錄講者認為企業要處理設定、更新、擴充與磁碟爆滿，難以長期維持。跨場對照見 [[AI-Engineer-演講精華-隔離-coding-agent-與自架推論]]。
