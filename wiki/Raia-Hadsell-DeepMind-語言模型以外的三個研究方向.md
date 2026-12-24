---
title: Raia Hadsell DeepMind 語言模型以外的三個研究方向
description: 跨模態的 Gemini Embedding 2、從 GraphCast 到 FGN 的天氣預報、可互動且有記憶的 Genie 3，並列口述與公告的落差
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/zZsTVBXcbow-google-deepmind-is-researching-next-frontier-ai
published: 2026-04-19
parent: "[[wiki/01.index]]"
tags:
  - model-training
  - rag
---

# Raia Hadsell DeepMind 語言模型以外的三個研究方向

Google DeepMind 研究副總裁 Raia Hadsell 在 AI Engineer Europe 2026（2026 年 4 月，倫敦）的 [[AI-Engineer-Hadsell-DeepMind-Next-Frontier-of-AI-for-Gemini]] 刻意不談語言模型，挑了三項工作：做檢索用的 embedding 模型、天氣預報、world model。這是一場二十分鐘的研究導覽，數字多為口述；官方閱讀頁逐項對照了公開文件，有出入的地方本頁兩邊並列。

## 講者與選題方式

Hadsell 說自己在 DeepMind 將近 13 年。大學念宗教哲學，博士跟 Yann LeCun 做卷積網路與機器人，加入 DeepMind 時團隊約 30 到 40 人，做過 Atari、Go、StarCraft 與機器人；演講時協助帶領約 1,200 位科學家與工程師、10 個實驗室（[2:32](https://www.youtube.com/watch?v=zZsTVBXcbow&t=152s)）。

她描述的選題方式是找 **root nodes**（[3:59](https://www.youtube.com/watch?v=zZsTVBXcbow&t=239s)）：不在葉子上花時間，找一個還沒解決的大問題裡最深的那一層，解掉之後下游很多應用跟著打開；合作夥伴幫忙找問題，也把成果帶到實際用途。

## Embedding：一個語意空間，可調的向量長度

[5:18 起](https://www.youtube.com/watch?v=zZsTVBXcbow&t=318s)。她用神經科學的「Jennifer Aniston cell」當類比：一小組神經元只對某個人或某個地方反應，聽到名字、看到照片或影片、聽到聲音都會啟動同一組，供大腦快速辨識、檢索與比較。embedding 模型要的是同一個性質，用 contrastive loss 訓練。她的定位是 embedding 是生成式 AI 的搭檔：有時要生成，有時要檢索。

**Gemini Embedding 2**（[7:33](https://www.youtube.com/watch?v=zZsTVBXcbow&t=453s)）由 Gemini 衍生，文字、影像、影片、音訊與 PDF 進同一個語意空間，不必各自編碼後再對映，少了對映步驟的資訊損失。演講時在 Vertex 與 Gemini API 提供預覽；現況是 `gemini-embedding-2` 已於 2026-04-22 [正式推出](https://ai.google.dev/gemini-api/docs/changelog)。從預覽版改過來不必重建索引，從舊的 `gemini-embedding-001` 升級則向量不相容，要全部重新嵌入。品質她只說是 state of the art，沒有給 benchmark 數字。

單一向量能涵蓋多少輸入，口述與公告不同：

| 項目 | Hadsell 口述 | 閱讀頁引用的 2026 年 3 月發布公告 |
|---|---|---|
| 文字 | 最多 8K token | 8,192 token |
| 影片 | 128 秒 | 120 秒 |
| 音訊 | 80 秒 | 公告未能佐證這個上限 |
| PDF | 整份 | 最多六頁 |

閱讀頁的建議是準備輸入時以公告為準。[官方文件](https://ai.google.dev/gemini-api/docs/embeddings)現行上限（2026-12-24）是音訊 180 秒、影片 120 秒、PDF 六頁，所有模態共用 8,192 token，超過會靜默截斷；影片不處理檔內音軌，要檢索聲音得另外送音訊。

**Matryoshka Representation Learning**（[9:00](https://www.youtube.com/watch?v=zZsTVBXcbow&t=540s)）讓同一個模型學出巢狀的表示：向量的前段就能用。她的例子是先用 256 維做檢索，再擴充到更多維度；投影片寫的是 256 維粗篩後以 3,072 維重排。閱讀頁附了一段示意程式並提醒兩點：要保留完整向量，短的那段只是取前 256 個座標；第一輪被排除的文件，第二輪救不回來，所以 shortlist 的大小會影響檢索品質。

## 天氣：從全球預報到直接預測氣旋

起點是英國氣象局一位科學家的問題：AI 預測降雨能不能贏過物理模型（[10:00](https://www.youtube.com/watch?v=zZsTVBXcbow&t=600s)）。Hadsell 說大氣的物理模擬很難，但有四十年的全球氣象資料，對神經網路是可處理的問題。

| 模型 | 做法 | 演講中的說法 | 閱讀頁的核對 |
|---|---|---|---|
| GraphCast | 包住地球的球面 graph neural network，自回歸預測全球大氣狀態 | 約 100 個大氣變數；最長預報 15 天；Hurricane Lee 的登陸地點提前九天預測到，物理模型是六天 | [發布文](https://deepmind.google/blog/graphcast-ai-model-for-faster-and-more-accurate-global-weather-forecasting/)寫每個格點 5 個地表變數，加 37 個高度層各 6 個大氣變數；原始發布記載的是 10 天；她說事件在 2024 年底，有紀錄的是 2023 年 9 月，且 Lee 登陸前已轉為後熱帶氣旋 |
| GenCast | 同樣基於 mesh，改成機率式，取樣多個可能的未來 | 對約 1,300 個基準的比較中 97% 較準；15 天預報在單一晶片上八分鐘 | 發表的評估是 1,320 個「變數與預報時距」目標中 97.2% 優於 ECMWF ENS，以 2019 年資料測試；八分鐘是一個 ensemble 成員在一顆 Cloud TPU v5 上的時間 |
| FGN（Functional Generative Network） | 把氣旋的辨識、分級、路徑、風速與風眼形成直接放進訓練目標，不再先預報天氣、再外掛偵測器 | 美國 National Hurricane Center 已經用過，反應很好 | 她沒說是實驗性使用還是例行作業（見下方「NHC 怎麼用」） |

機率式的理由：天氣是混沌系統，使用者要知道分布的尾端，也就是機率低但後果嚴重的情況（[12:39](https://www.youtube.com/watch?v=zZsTVBXcbow&t=759s)）。閱讀頁另外釐清，97% 指的是勝出的評估目標比例，不是「有 97% 的預報正確」；機率預報要跑多個成員，所以單一成員的成本影響實際能跑多少。

**NHC 怎麼用**：[NHC 官方說明](https://www.weather.gov/news/261102-AI-Hurricane-Forecasting)是 2025 年颶風季先實驗性使用，季中起當作業預報的參考指引之一，官方預報仍比任何單一模型準。這個用到 FGN 的模型叫 WeatherNext Cyclones，[2026 年的 Nature 論文](https://www.nature.com/articles/s41586-026-10953-2)說它的路徑、強度與風圈預報平均領先主要作業模型一天以上（同儕審查，依摘要；作者含開發方與 NHC，非獨立評測）。

**現在能用什麼**（2026-12-24）：WeatherNext 2 與 WeatherNext Cyclones 的程式與權重已[開源](https://github.com/google-deepmind/weathernext)，Mini 版可在免費 Colab 跑。只要預報資料，可查更新的 [WeatherNext 3](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/introducing-weathernext-3/)，每小時更新、溫度與濕度達 5 公里解析度（廠商公告）。

## World model：從訓練 agent 到生成環境

[14:33 起](https://www.youtube.com/watch?v=zZsTVBXcbow&t=873s)。這條線來自 DeepMind 在遊戲與模擬的累積。Hadsell 說重心逐漸從訓練 agent 移到製造數量不設限的環境。

| 模型 | 能做的 | 演講中講的限制 |
|---|---|---|
| Genie 1 | 依要求生成 2D 平台遊戲環境，會回應左右操作 | 只能維持幾秒 |
| Genie 2 | 可互動的 3D 環境 | 還不是即時，要操作得很慢；畫質達不到真實世界的水準 |
| Genie 3 | 720p、可互動、持續數分鐘的環境 | 閱讀頁引發布文：一致性維持幾分鐘，不是無限期 |

**演講之後**：後繼的 Genie 4 自 2026-11-19 起在 Gemini API 付費層[正式提供](https://ai.google.dev/gemini-api/docs/changelog)，每秒約 0.10 美元。但[每個 session 最長 120 秒](https://ai.google.dev/gemini-api/docs/models/genie-4)，且[轉身再轉回來，背景建築可能重新排列](https://ai.google.dev/gemini-api/docs/genie)，所以下面折返後起點不變的示範不能當成 API 的保證（官方文件一手、未實測）。

她在 Genie 2 與 Genie 3 之間提到 Veo 3 的出現是轉折，但沒有說明兩者怎麼結合。Genie 3 的四段示範：

- **有身體**：要求「走在 Kent 的泥濘小路上」，低頭看得到自己的身體，往前走水會動（[16:38](https://www.youtube.com/watch?v=zZsTVBXcbow&t=998s)）。
- **接續影片**：藝術家只做了開頭幾秒，模型接下去變成可以飛行穿越的世界，撞到一個結構後飛走，還能飛回同一個結構（[17:39](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1059s)）。
- **記憶測試**：prompt 是 "I'm an origami lizard in an origami world."，朝一個方向跑一分鐘再跑回起點，起點和原來一樣。閱讀頁把這個做法列為可照做的檢查：折返後看起點有沒有變。
- **進行中改寫世界**：走在倫敦街上時再下 prompt，世界當場改變，投影片的例子是 "A person in a chicken suit runs by"（[18:50](https://www.youtube.com/watch?v=zZsTVBXcbow&t=1130s)）。

她提到的用途是兩個設想：別人對你的世界下對抗式 prompt 的新型遊戲，以及走進一個世界去學習它的教育用途。

## 強度與限制

- **利益關係**：Google DeepMind 是這屆的 presenting sponsor，Hadsell 介紹的全是自家模型。embedding 沒有 benchmark 數字；Genie 3 的示範是挑選過的片段。
- **口述與公開文件的落差**：見上面兩張表。這場適合當作方向導覽，要用數字請回查各模型的發布文。
- **設想與成果要分開**：遊戲與教育用途、FGN 在全球採用，都是她說的期待。
- **勿引用**（口述，閱讀頁核對後不採用或無法佐證）：影片 128 秒與音訊 80 秒的輸入上限；Hurricane Lee 發生在 2024 年底；GraphCast 原始版本的預報長度 15 天；把 GenCast 的 97% 說成預報正確率。

[[Jerry-Liu-先快速解析再挑頁做視覺檢查]] 把向量搜尋列為 agent 文件搜尋工具組的一項，這場講的是那一項背後的模型往多模態走；兩場可以接著讀。[[Simon-Willison-2026-LLM-三個轉折點]] 記錄另一條做出可玩世界的路：讓 coding agent 寫遊戲程式再用模擬對局調整，和 Genie 直接生成畫面是不同做法（這個對照是本頁的整理，兩位講者沒有互相提及）。跨場對照見 [[AI-Engineer-演講精華-模型訓練與基礎設施]]。
