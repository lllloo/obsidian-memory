---
title: John Ousterhout 用 Homa 降低短訊息的尾延遲
description: 一則慢的協調訊息會讓整組 GPU 空等；拆解 incast、傳送端壅塞控制與 byte stream 三個成因，並標出 benchmark 只比 TCP 的邊界
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/eZ8WWZzoaR0-homa-end-tcp-ai-clusters
published: 2026-09-17
parent: "[[wiki/01.index]]"
tags:
  - model-training
---

# John Ousterhout 用 Homa 降低短訊息的尾延遲

GPU 叢集的網路向來只比 throughput。Stanford 榮譽教授 John Ousterhout 在 AI Engineer World's Fair 2026（2026 年 6 月底至 7 月初，影片 9 月上架）的 [[AI-Engineer-Ousterhout-Homa-The-End-of-TCP-for-AI-Clusters]] 提出另一個指標：推論與 agentic 工作負載裡，小訊息的尾延遲開始決定 GPU 有多少時間在空等，而 TCP 與 RoCE 在大小訊息混流時尾延遲很高。他介紹自己實驗室設計的傳輸協定 Homa，並請聽眾先量自己的瓶頸在不在這裡。

## 一則慢訊息讓整組 GPU 等

[2:01 起](https://www.youtube.com/watch?v=eZ8WWZzoaR0&t=121s)：過去的 AI 工作負載是 GB 級的傳輸，例如 weight gradients 與 checkpoint。建立連線的時間被長時間傳輸攤掉，只要看每秒幾 Gb。Ousterhout 承認 TCP 與 RDMA 在這類負載表現不錯（他說的 RDMA 指 RoCE），訓練至今仍以大量傳輸為主。

變的是推論與 agentic 負載（[3:03](https://www.youtube.com/watch?v=eZ8WWZzoaR0&t=183s)）：運算切得更細，中間夾著中繼資料與協調用的小交換，例如查分散式 KV cache 裡有沒有某一筆、每輪運算結束的 barrier synchronization。這類交換要看來回一趟的時間，而且要看 P99，因為平均值會蓋住真正卡住進度的那一則。

他的例子（[4:33](https://www.youtube.com/watch?v=eZ8WWZzoaR0&t=273s)）：幾個節點各自用 GPU 算一段，全部算完後交換資料，再進下一輪。交換期間 GPU 閒置，而且要等每一則交換都完成。運算階段若是五秒，同步花幾毫秒無所謂；運算階段縮到毫秒級時，同步也花毫秒，就有可觀比例的 GPU 時間在等。投影片的示意是 5 ms 運算配上最多 2 ms 同步。

他現場請懷疑自己應用受小訊息延遲影響的人舉手，舉手的比他預期多。閱讀頁註明這不能當作普及率的證據。

## 短訊息卡在哪裡

| 成因 | 機制 |
|---|---|
| Incast（[6:03](https://www.youtube.com/watch?v=eZ8WWZzoaR0&t=363s)） | 多個節點同時送大訊息給同一個目的地，三條鏈路的到達速度是目的地下行鏈路的三倍，封包堆在 top-of-rack 交換器往該節點的 egress queue。這時送來的短訊息排在後面；緩衝區滿了就掉封包，再加上逾時與重傳 |
| 壅塞控制放在傳送端（[7:03](https://www.youtube.com/watch?v=eZ8WWZzoaR0&t=423s)） | 交換器的 queue 超過門檻後用 ECN 標記封包，經接收端回傳給傳送端。傳送端只拿到一個 bit，不知道要降多少、何時能加回來；多個傳送端同時各自調整，通常要好幾個 round trip 才收斂，這段時間流量已經變了，速率就在太多與太少之間擺盪 |
| 資料模型是 byte stream（[10:04](https://www.youtube.com/watch?v=eZ8WWZzoaR0&t=604s)） | TCP 把訊息串成位元組流，傳輸層不知道訊息邊界，也就不知道還剩多少資料、無法讓短訊息先走。兩則大訊息後面的小訊息只能等，稱為 head-of-line blocking |

第二項的根本問題是訊號來源：要有 queue 才知道壅塞，知道時延遲已經發生。Ousterhout 說這個問題研究界已知超過二十年，有改善，但放在傳送端這件事本身就不合適。第三項閱讀頁有編輯補充：RoCE 單一 reliable connection 上的 SEND 承載的是依序抵達的個別訊息。

## Homa 的三個機制

Homa 是針對資料中心重新設計的傳輸協定，源自學生 Behnam Montazeri 的博士論文（[11:35](https://www.youtube.com/watch?v=eZ8WWZzoaR0&t=695s)）。

1. **以訊息為單位**（[12:35](https://www.youtube.com/watch?v=eZ8WWZzoaR0&t=755s)）。基本單位是一次 RPC：一則 request 加一則 response。訊息長度一路帶到傳輸層，接收端收到第一個封包就知道對方還要送多少。Homa 用 SRPT（Shortest Remaining Processing Time）讓剩餘量少的訊息優先；訊息彼此獨立，短的可以越過長的。
2. **接收端發 grant**（[13:29](https://www.youtube.com/watch?v=eZ8WWZzoaR0&t=809s)）。壅塞主要發生在通往接收端的最後一段下行鏈路，所以由接收端控制。傳送端只先送開頭幾個封包（unscheduled packets），其餘（scheduled packets）要等接收端分批發回的 grant。同時有十則訊息進來時，接收端不會全部放行，並優先放行較短的。
3. **交換器的優先佇列**（[14:57](https://www.youtube.com/watch?v=eZ8WWZzoaR0&t=897s)）。資料中心交換器每個 egress port 通常有八個 queue。Homa 動態指定封包進哪一個：長訊息堆在最低優先的 queue，短訊息走較高優先的 queue，越過已經在排隊的封包。

Ousterhout 自己寫了 Linux kernel module，放在 [GitHub](https://github.com/PlatformLab/HomaModule)，演講當時正在走併入 kernel 上游的流程。到 2026-12-24 還沒併入：[2026-12-15 送出的第 21 版](https://patchwork.kernel.org/project/netdevbpf/cover/20261215214635.67984-1-ouster@cs.stanford.edu/)被標為要求修改。作者在[該版說明](https://patchwork.kernel.org/project/netdevbpf/cover/20261215214635.67984-1-ouster@cs.stanford.edu/mbox/)裡寫，這批只是約 8,000 行的精簡版（完整版約 20,000 行），效能和 TCP 差不多，其餘要等它被接受後才分批送。所以等到第一版進主線也得不到演講裡的尾延遲改善，要試仍得用 GitHub 上的模組。

## Benchmark 說了什麼

[15:57](https://www.youtube.com/watch?v=eZ8WWZzoaR0&t=957s) 只展示一個他用來調校 Homa 的 workload：多台機器互送等長的 request 與 response，長度從約 50 bytes 到 1 MB，量來回時間。

| 項目 | TCP | Homa | 出處 |
|---|---|---|---|
| 短訊息 P99 | 口述超過 1 毫秒；投影片圖說 1.2 ms | 口述低於一百微秒；投影片圖說 92 µs | 口述 "about thirteen times faster"；投影片條件是 100 Gbps 鏈路、80% 利用率 |
| 最長訊息 | 基準 | 口述好將近兩倍 | 他歸因於 run-to-completion，對照 TCP 的 fair scheduling，沒有展開 |

開場投影片另把 TCP 與 RDMA 的尾延遲寫成 1–10 ms、Homa 約 100 µs。結尾的建議是先診斷：量自己的應用，確認短訊息的高延遲有沒有壓低 throughput；有的話再試 Homa，他願意協助安裝、回答問題與修 bug。

## 強度與限制

- **利益關係**：Homa 出自講者的實驗室，kernel module 是他本人寫的。他說自己從 Stanford 半退休，好把全部時間花在 Homa（"Homa is basically my life mission right now"）。這是開源研究專案，沒有商業產品。
- **benchmark 範圍窄**：單一 workload、講者自己調校用的測試，只和 TCP 比。閱讀頁指出圖上沒有量化對 RoCE 的優勢，也不能推成 AI 應用端到端快 13 倍；只有短訊息的等待落在關鍵路徑上時，傳輸層的改善才會變成 GPU 時間。
- **趨勢是預測**：「短訊息的比重會繼續增加」他自己說要看接下來一兩年。現場舉手不是量測。
- **實作缺口**：閱讀頁補充，kernel module 的 README 寫明 SIGCOMM 論文裡的 incast 最佳化尚未實作，要做大型 incast 測試的團隊請先聯絡維護者；incast 正是這場的核心情境。Homa 的 API 也和 TCP socket 不同。
- **試用前先對環境**：[README](https://github.com/PlatformLab/HomaModule)（2026-12-24 查）寫主分支在 Linux 6.17.8 開發，RHEL 8 與 9.5 有持續回補的分支，其他版本多半未測；已知可用的網卡只列 Mellanox ConnectX-4／5／6 與 Intel E810。API 也還在變，2026-12 才改過 `sendmsg` 的呼叫方式，README 也說上游審查很可能帶來更多變動，現在寫的整合程式要預留修改。

[[Philip-Kiely-coding-agent-的推論成本]] 從 GPU kernel 的角度給了同方向的提醒：單一環節變快要通過端到端效能檢查才算數，可接在這場「13 倍不等於應用快 13 倍」之後讀。[[Harshul-Jain-與-Parv-Khatri-自架-LLM-要會說不]] 處理的是推論服務入口的 request 排隊，和這場的封包排隊在不同層，兩場都把排隊當成尾延遲的來源。跨場對照見 [[AI-Engineer-演講精華-模型訓練與基礎設施]]。
