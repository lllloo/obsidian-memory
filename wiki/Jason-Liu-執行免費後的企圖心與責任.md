---
title: Jason Liu 執行免費後的企圖心與責任
description: OpenAI 開發者體驗工程師談執行成本趨零後的三項核心能力：產品所有權、品味描述語言與跨領域好奇心，附歷史引文與案例回查
created: 2026-12-17
updated: 2026-12-24
source: https://ai.engineer/talks/bFcob2p6u3A-execution-is-free-ambitious-are-you
published: 2026-11-26
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
---

# Jason Liu 執行免費後的企圖心與責任

來源：AI Engineer 演講〈Execution Is Free. How Ambitious Are You?〉的官方閱讀頁與完整機器逐字稿，落地於 [[AI-Engineer-Liu-Execution-Is-Free]]。YouTube ID `bFcob2p6u3A`，片長約 19 分鐘（19:26）。講者背景、歷史引文、OpenAI 產品時間線與案例於 2026-12-17 以公開來源回查。

**一句話**：當 AI 把執行成本壓到趨近免費，企圖心不是燒更多 token 或開上千個 agent，而是三件事——對出貨結果負起所有權（對抗 slop 與自我抹除）、建立能描述「何謂好」的專業詞彙（把人當成辨別器）、以及帶著好奇心跨出軟體本業。整場屬於觀點、文化與方法論演講，非實證研究。

## 講者與立場

- **Jason Liu**（網路代號 `jxnl`）：2026 年 3 月加入 OpenAI，任職 Codex 團隊的 Developer Experience Engineer。此前以開源結構化輸出套件 **Instructor** 聞名（OpenAI 曾引用其作為官方 Structured Outputs 的靈感來源），曾任 Stitch Fix Staff ML Engineer、待過 Meta，並曾經營獨立顧問 567 Studios 與 Maven 課程；顧問、付費通話與課程報名[都已停止](https://jxnl.co/services/)，課程與顧問內容則在 2026-02 [收掉 567 Labs 時改為公開閱讀](https://jxnl.co/writing/2026/02/02/sunsetting-567-labs/)。他在逐字稿自述曾當過 ML 工程師、物理學家與藝術家，回查確有其脈絡，但「物理學家」說得偏大：據他的[自述文章](https://jxnl.co/writing/2024/10/31/whoami/)，高中讀四年公立藝術學校（數位動畫與設計），進滑鐵盧大學時讀數學物理，後來轉向機器學習；[履歷](https://github.com/jxnl/blog/blob/main/docs/resume.md)上的學位是數學學士，主修計算數學與統計，沒有列出物理相關工作。
- **立場**：他是 OpenAI 開發者體驗團隊成員，也是「raising your ambitions」議程的開場講者。演講刻意淡化工具教學，改走文化與職涯觀點路線，但開場仍細數 OpenAI 當年進展（Codex app、Sites、生物、資安、語音、Computer Use、Navier–Stokes、量子場論、實體工程），結尾則帶回 OpenAI「benefit all」的使命與攤位交流。這本質上是模型廠商的敘事定調——將大眾對 AI 的三大焦慮（slop、思考退化、被取代）轉譯為「需要更多企圖心與責任感」。
- **閱讀頁與逐字稿的出入**：官方閱讀頁是主辦方改寫版，不只修正了多處機器逐字稿辨識錯誤（如 `Navia Stokes`→Navier–Stokes、`slo`/`SL`/`slot`/`slob`→slop、`self-reras`→self-erasure、`the Walt`→DeWalt、`Winstein's`→Wittgenstein's、`CEX app`→Codex app），也**主動過濾或修補了逐字稿的多處爭議細節**：
  1. **時間線出入**：閱讀頁 Slide 2（0:43）寫 OpenAI 這一年從「2 月的 Codex app」一路做到「11 月的 3D 與模擬」，但逐字稿講者口述「我 3 月加入時，Codex app 有幾週還沒成氣候（wasn't really a thing for a couple weeks），那時還沒有 Astra」。回查 Codex macOS app 確於 2026-02-02 推出、Windows 版 2026-03-04 推出，口述較可能指剛推出初期尚未成形。
  2. **引文修補**：逐字稿把 Walter Benjamin 1935 年論文誤稱為「相機剛流行時出版的書」，且把「and to the voice」唸進引文裡；閱讀頁把引文縮回只談手（hand），將「From the hands, to the eye, to the voice」獨立成下一張投影片（4:25）。
  3. **刪去未證實說法**：逐字稿稱 Steve Ruiz 推文底下「留言都在講大家的 app 變快 20%」，以及「分子生物學創始人是物理學家」「數學家開始領導人類基因組計畫」「發現系外行星」；閱讀頁全數省略，只保留「磁鐵數學幫助神經網路」。
  4. **刪去背景自述與攤位收尾**：逐字稿的個人頭銜自述（ML engineer / physicist / artist）與片尾 OpenAI 使命／攤位邀約未出現在閱讀頁。此外，官方 Transcript API 產出的逐字稿所有時間戳均為 `[0:00]`，章節時點需對照閱讀頁的近似時間戳。

## 演講脈絡（依順序）

### 1. 開場：從 Developer Experience 到 Everything Experience（0:00–2:27）

- Liu 開玩笑把自己的團隊改叫「Everything Experience team」，因為 AI 讓不自認是開發者的人也能打造東西。他盤點 OpenAI 這一年從 Codex app、Sites、生物、資安、語音、Computer Use，推進到數學（Navier–Stokes）、物理（量子場論）與實體工程模擬。
- **與技術議程區隔**：他明說這場研討會滿場都在談長跑任務、dark factories、multi-agents，但對多數人而言「背景跑上千個 agent、無限 token」沒有代入感；**燒更多 token 不是他所謂的企圖心**。
- **核心架構**：在執行免費的世界，企圖心受限於三件事——**你擁有什麼（what you own）、你能描述什麼（what you can describe）、你好奇到願意追尋什麼（what you're curious enough to pursue）**——分別對應人們對 AI 的三大恐懼：更多 slop、喪失批判思考、被取代。

### 2. 第一個恐懼：會有更多 slop 嗎？解方是所有權（2:27–7:13）

- 他直接承認「大概率會有更多 slop」，接著用**相機發明的歷史類比**重框問題：
  - 現場調查有多少工程師認為技術工作是創作；他舉手贊同，並放出音樂製作人 Rick Rubin 受訪說「我零技術能力」的梗圖（投影片標「Me too」），自稱現在比較像「把想法化為現實的人」。
  - 以 Louis Daguerre《Boulevard du Temple》（約 1838）為例：靠寫實維生的畫家起初焦慮，但當時沒人想像得到攝影會成為獨立藝術，更沒想到電影。
  - 引述 Walter Benjamin（詳見回查，口述有誤），順勢提出媒介轉移的三階段：**從手（畫筆）→ 眼（相機取景）→ 聲音（導演指揮劇組，或對 AI 語音下指令）**。
  - 談及個人背景：30 年前家裡買不起相機，幾乎沒有童年照；即便手機相簿裡有一千張不看的垃圾照片（slop），只要能留下幾張重要時刻就值得。
- **身分認同與作者歸屬**：你認同自己是「畫寫實畫的畫家」，還是「能選用畫筆、相機、程式碼、黏土的藝術家」？做桌子不會把功勞算給 DeWalt 電鑽、片場上千人仍是導演的電影；開源專案即便有上千位貢獻者或 agent，**核心維護者仍要為品質負責**。
- **真正的風險是自我抹除（self-erasure）**：人退成旁觀者才會產出 slop。開 1,000 個 PR 的兩人差別只在「在不在乎、是不是主動參與者」。工程師的做法就是實際使用自己的產品、抓出哪裡壞掉、決定要不要再改一輪——網路上看似神乎其技的成品大多不是 one-shot，而是多次迭代。他以 OpenAI Codex app 團隊直接上線聽使用者回報、修正脫鉤處為例，主張「治 slop 的解藥是相信自己擁有作品」。

### 3. 第二個恐懼：AI 會毀掉批判思考嗎？當辨別器、補描述語言（7:13–13:00）

- 拿著 iPhone 不用自己洗底片，不代表創作不用費力。Liu 回憶讀藝術學校時，仍得學線條、形狀、色彩、量體、質感、明度、空間（七大設計元素），才能解釋為什麼覺得某張圖不對；他當時的痛點是**「品味超過技術」**，看得出難看卻說不出怎麼改，對鏡子喊一百次「make it pop」也無濟於事。
- **重新定義品味**：他明說自己討厭「taste is the moat」這句空話，改把品味拆成兩項可練習的能力——**描述你喜歡什麼**，以及**預測別人會喜歡什麼**。
- **語言就是邊界**：引用維根斯坦《邏輯哲學論》名句「我的語言的界限就是我的世界的界限」。舉例 Steve Ruiz 的單行 prompt「`find all of the implicit state machines in my app`」：他自己也是先查了什麼是隱式狀態機，才知道怎麼叫 AI 抓出程式裡的漏洞。
- **開發者作為辨別器（discriminator）**：借用機器學習的 generator–discriminator gap 概念——生成器太強、辨別器太弱時，系統就無法再改進。現在人類就是辨別器：當 AI 生成的幾個版本在你眼中看起來差不多好，失效模式就是「分不出它還能更好」。
- **用語言創造差異化**：他認為滿街「千篇一律的紫色 app」不是模型不行，而是作者缺乏語言說出哪裡不對，於是照單全收。他過去一年因嫌自己的網站醜，順藤摸瓜學了四塊詞彙：字體排版（Typography，如字距 kerning）、資訊層級與版面（Hierarchy & layout，如視覺權重）、動效（Motion，如緩動 easing）與互動模式（Interaction，如 affordance、focus states）。
- **如何培養品味：「要好品味就得去吃」（If you want good taste, you have to eat）**：
  - 做遊戲就多玩遊戲，觀察哪種動畫手感好、想說什麼故事；做工具就多試別人的軟體。
  - 他玩 AI 3D 列印時，一開始印出來的東西都像長方體黏在一起，只會喊「做漂亮一點」很挫折；後來刻意去逛商店、看跑車與工業設計，學會描述曲線，下一次 prompt 才真的改觀。
  - 他幫行銷團隊出主意時，發現自己叫行銷用 Codex，卻沒在看廣告；開始看電影與廣告後才有敘事靈感。
  - **給團隊主管的建議**：如果相信 AI 真的提升了生產力，就應該替團隊留出空間去體驗世界、試用外部產品，帶著觀點回來。總結：人不是思考變少，而是把思考移到「為什麼這東西好」，思考反而變多。

### 4. 第三個恐懼：AI 會取代我們嗎？跨領域好奇心與「再當一次新手」（13:00–17:13）

- 提問：「你當初為了當軟體工程師，放下了哪些興趣或領域？」
- **跨領域的歷史門檻與紅利**：藝術界如米開朗基羅橫跨雕塑、繪畫、建築、詩歌；現代技術領域分工太深，一個人不可能讀四個博士。但跨界碰撞常出大成果——他列舉物理學家創辦分子生物學、數學家領導人類基因組計畫、磁鐵數學用於理解神經網路（前兩項過於簡化，見回查）。
- **真實世界案例與新手優勢**：舉澳洲 ML 顧問結合 AI 與分子生物學替愛犬治癌、北海道前公務員用 AI 與視覺模型自動化農場，以及用 AI 造機器人、找系外行星。他主張**「在一個新領域再當一次小孩」的天真反而是優勢**——外行人不知道行內公認的「不可能」，加上軟體工程師原有的判斷力與 AI 壓低入門門檻，就能跨界動手。
- **講者個人實踐**：學打鼓並替自己寫客製打鼓軟體、用 AI 學 Ableton 並把電子鼓接上 MIDI、用 Computer Use 學以前沒時間碰的新軟體，還動手做 3D 列印零件與晶片設計。

### 5. 結語：給下一個新手真實問題（17:13–19:26）

- 以前有人問怎麼學寫程式，他不會叫對方讀 Python 教科書，而是叫對方做天氣 app 或筆記 app；AI 只是把新手能挑戰的真實問題放大了。
- 他把 OpenAI 的 Codex app 與 Sites 稱為團隊「出於熱愛的作品（acts of love）」：PM 動手寫程式、工程師動手做設計，彼此跨界帶動所有權。收尾重申三步：擁有作品、出門找靈感並建立描述語言、保持好奇心去跨界。

## 可以搬到個人 Claude Code／Codex 工作流程的做法

這場演講沒有工具設定步驟，以下是把他的核心論點轉譯為個人 coding agent 流程中可落地的紀律：

1. **把抽象嫌棄轉成可檢索的領域詞彙庫**：下次看到 agent 產出的 UI、動畫或架構覺得「怪怪的但說不出來」，不要輸入「做漂亮一點／再優化一下」。先記下具體症狀（例如「為什麼全部都斜體」「按鈕點完卡住」），花 10 分鐘查對應的精確術語（字距、視覺層級、easing、focus state、implicit state machine），再下指令；把反覆用上的審查詞彙整理成個人 review checklist。
2. **用精準概念做唯讀結構掃描**：直接借用演講提到的 Steve Ruiz 做法——在乾淨分支或指定目錄對 coding agent 下唯讀指令，例如「`find all of the implicit state machines in my app`」，先盤點分散的 boolean flags（如 `isLoading`、`isError` 並存造成的非法狀態），由人判讀哪些值得重構成 discriminated union 或顯式狀態機，不盲目全改。
3. **刻意做「多版本對照」來練辨別力**：在不確定設計或互動方向時，請 agent 產出 2–3 個有具體差異的原型，強迫自己逐條寫下「為什麼喜歡 A 勝過 B」的具體元素（間距、回饋延遲、資訊密度），把隱性感覺翻成顯性判準，再進下一輪迭代。
4. **出貨前親手當使用者走完關鍵路徑（對抗 self-erasure）**：把「自己跑一遍產品、記錄哪裡卡頓或怪異、至少做第二輪打磨」設為正式出貨前的固定步驟，不只看測試綠燈或 diff 就合併。這可搭配 [[Walden-Yan-軟體工廠與給-agent-長期-job]] 的錄影／截圖證據交付一起用。
5. **用真實個人小專案作為跨領域入口**：想碰陌生工具或領域（硬體、音訊、3D CAD、資料分析）時，先訂一個自己真正在乎的小問題，讓 agent 當即時導師與原型助手，但保留「自己驗收與拆解術語」的角色。

**不能直接搬的部分與原因**：

- **「單靠團隊在乎／所有權就能解決 slop」**：這是文化態度，不是工程護欄。在 PR 量暴增的環境下，沒有確定性檢查（型別、lint、測試）與明確 review 分級，維護者只會被驗證稅壓垮（見 [[AI-產碼加速下的-review-瓶頸]] 與 [[Lauren-Tan-把糾正寫進程式庫]]）。
- **「公司留出探索世界與看電影的帶薪時間」**：屬於組織資源與管理文化選擇，多數受交付排程約束的團隊或個人接案者無法直接套用。
- **「用 AI 直接跨入生醫或實體硬體安全領域」**：澳洲救狗疫苗案例背後其實有大學基因組中心、RNA 研究所與獸醫把關，並非個人靠聊天模型就能端到端完成；涉及醫療、安全與實體製造的領域，AI 只能輔助前期學習與原型，不能取代專業機構與實體驗證。
- **「靠純語音下指令管理複雜開發」**：語音適合探索期的方向調整或記錄想法，但不具備精確 diff 檢視與檔案定位能力；工程實作仍須回到可審查的文字與驗證產物。

## 回查結果（2026-12-17）

| 演講說法 | 回查結果 | 依據 |
|---|---|---|
| Jason Liu 為 OpenAI DevEx 工程師、約 3 月加入，過去做過藝術、物理、ML 工程 | **大致成立，物理一項偏大**：創辦開源套件 Instructor，約 2026-03 加入 OpenAI Codex DevEx（加入月份只有他本人口述）；高中讀四年公立藝術學校、曾任 Stitch Fix Staff ML Engineer。物理是大學前段讀數學物理的經歷，畢業學位為計算數學與統計 | [jxnl.co](https://jxnl.co)、[自述文章](https://jxnl.co/writing/2024/10/31/whoami/)、[履歷](https://github.com/jxnl/blog/blob/main/docs/resume.md)，皆為本人自述 |
| Codex app 2 月推出、Sites 推出、3 月加入時還沒有 Astra | **大致成立**：Codex macOS app 2026-02-02、Windows 版 2026-03-04；Codex Sites 2026-06 推出；GPT-6 Astra 2026-09 推出。但逐字稿口述「3 月加入時 Codex app 有幾週還沒成形」與閱讀頁寫「2 月起」略顯模糊 | OpenAI 官方發布紀錄（搜尋摘要） |
| OpenAI 2026 年在 Navier–Stokes、量子場論與 11 月 3D／實體工程模擬有重大進展 | **部分成立，略去重大爭議**：Navier–Stokes（2026-09-08）確有發布（宣稱約萬個 agent 跑 88 小時產出帶平滑外力的 3D 奇異點證明），但引發數學界強烈優先權與歸屬爭議。證明本身附 Lean 形式化，受訪數學家多認為[技術上正確](https://www.npr.org/2026/09/22/nx-s1-5968588/openai-navier-stokes-problem-mathematicians-learn-little)；它符合 Clay 官方敘述中允許外力的選項 C，但專家更在意的無外力問題[仍未解決](https://www.scientificamerican.com/article/did-openai-solve-the-wrong-navier-stokes-problem/)（兩篇都是具名引述專家的媒體報導）。QFT（2026-02 膠子振幅、2026-10-26 存在性證明 raw data）仍屬研究與外部審閱中。**已被取代（2026-12-24）**：QFT 存在性證明的純 Yang–Mills 部分已有外部評估，負責審閱的物理學家小組在 2026-11-10 [公開程式碼與結論](https://github.com/yang-mills-group/YM)，認為它確實構造出四維 Yang–Mills 理論，但沒有證明無限體積極限唯一，也沒有證明質量間隙（mass gap），所以不算解決千禧年問題；[Quanta 2026-12-09 的報導](https://www.quantamagazine.org/ai-comes-for-quantum-field-theory-partially-solving-yang-mills-millennium-problem-20261209/)說法一致。實體工程（2026-11-03 發表、BenchCAD 2.0、Mazda／CGR 合作）屬實 | OpenAI 研究公告與科技媒體報導（搜尋摘要） |
| 投影片「Me too」梗圖人物稱「I have zero technical ability」 | **出處成立、字詞略改**：實為音樂製作人 Rick Rubin 2023-01 接受 CBS《60 Minutes》專訪，原句為「No. I have **no** technical ability. And I know nothing about music.」 | CBS 60 Minutes / Stereogum 逐字節錄 |
| Daguerre《Boulevard du Temple》約 1838 年 | **成立**：公認最早拍到活人的攝影作品之一（約 1838 年，長曝光 10–15 分鐘） | 攝影史公開資料 |
| Walter Benjamin「相機剛流行時出的書」寫攝影「解放手、交給眼與聲音」 | **多處失準**：《機械複製時代的藝術作品》是 1935 年論文（1936 法譯），距達蓋爾近百年、距柯達近半世紀；且原文只寫移交給「看進鏡頭的眼（the eye looking into a lens）」，**沒有「and to the voice」** | Benjamin 論文原文（MIT / Warwick 譯本摘要） |
| 維根斯坦名句「The limits of my language mean the limits of my world.」 | **成立**：出自《邏輯哲學論》（*Tractatus Logico-Philosophicus*）命題 5.6 | 哲學原典公開資料 |
| Steve Ruiz 推文「find all of the implicit state machines in my app」，留言都說 app 變快 20% | **推文成立、20% 加速無根據**：tldraw 創辦人 Steve Ruiz 確於 2026-10-31 發此推文並爆紅，用來抓分散 boolean flags 造成的非法狀態與競態 bug；「大家 app 變快 20%」屬口語誇飾，查無實測依據，閱讀頁亦已刪去 | 開發者社群報導（搜尋摘要） |
| 分子生物學創始人是物理學家；數學家開始領導人類基因組計畫 | **過度簡化／易誤導**：前者常指物理出身的 Max Delbrück（及 Crick 等人），但該領域由多學科共同奠基；後者指純數學博士 Eric Lander（主導 MIT 中心與定序論文），但 HGP 官方首任與核心領導人是生物學家 James Watson 與遺傳學家 Francis Collins | 科學史與 Eric Lander / Max Delbrück 公開傳記 |
| 磁鐵數學用於理解神經網路 | **成立**：統計物理的 Ising model 啟發 John Hopfield 於 1982 年提出 Hopfield network（2024 年諾貝爾物理獎） | 諾貝爾獎官方公告 |
| ML 顧問用 AI 與分子生物學幫狗治癌 | **大致成立但過度個人化**：對應 2026 年初澳洲資料分析師 Paul Conyngham 救愛犬 Rosie（肥大細胞瘤）的案例。他確用 ChatGPT／AlphaFold 查文獻與輔助設計，但腫瘤定序、mRNA-LNP 疫苗製造與臨床施打是由 UNSW 基因組中心、UNSW RNA 研究所與獸醫團隊完成，且報導為腫瘤縮小並暫時恢復行動力 | UNSW 公告、The Scientist 等報導（搜尋摘要） |
| 北海道公務員用聊天與電腦視覺建機器人自動化農場 | **部分成立、細節有落差**：對應前公務員轉務農的北海道 100 公頃農夫冨安（Hiroki Tomiyasu，名字的漢字各報導寫法不一）。他沒受過程式教育，確實用 ChatGPT 與 Codex 自建溫室通風遙控、LINE bot 與衛星植生指數圖，也會拍照問 ChatGPT 作物病害。曳引機自動轉向則不是 AI 從頭寫的：核心是開源的 AgOpenGPS 加上買來的硬體套件，再改成能用 Raspberry Pi 與手機操作，App 由合作者開發，他自己說從零做「我辦不到」。公開資料未見「用電腦視覺自製多台機器人」 | 本人文章（[自動轉向](https://note.com/tomiyasu16/n/n701ad937fdcf)）、[Business Insider Japan 專訪](https://www.businessinsider.jp/article/2606-openai-codex-farm-automation/)、[數位時代](https://www.bnext.com.tw/article/91515/ai-farmer-chatgpt-japan)（二手，病害與衛星圖出處） |

## 證據強度與限制

- **全場為觀點、文化與方法論演講，幾乎沒有實證數據**：三大原則（所有權、描述語言、好奇心）與「治 slop 的解藥是相信自己擁有作品」皆屬講者個人價值主張與創作經驗，沒有對照實驗、團隊指標或失敗案例。
- **類比不等於因果證據**：相機／繪畫、導演／劇組、GAN 的 generator–discriminator gap 都是啟發性隱喻，無法用來推論「軟體工程師不會被取代」或「使用 AI 會讓人思考變多」。
- **個人條件與倖存者偏差**：講者本身具備藝術學校訓練、數學物理底子、資深 ML 工程師歷練，且任職前沿 AI 實驗室（工具與算力條件遠高於一般開發者）；他舉的跨界案例（澳洲救狗疫苗、北海道農夫）屬於媒體高度曝光的少數特例，且實際落地仍高度依賴既有專業機構或領域投入。
- **廠商敘事立場**：開場對 OpenAI 年度成果的盤點單方面呈現正面進展（例如略過 Navier–Stokes 公告引發的數學界爭議），應視為立場鮮明的觀點演講，而非中立產業報告。

## 與既有頁的關係與張力

- **與 [[Walden-Yan-軟體工廠與給-agent-長期-job]] 的路線張力**：Yan 主張預設自駕、軟體工廠、給 agent 24/7 長期 job 並自報高頻合併大量 PR；Liu 在開場就點名與 dark factories、長跑任務、多 agent 拉開距離，反對以 token 數或 PR 量衡量企圖心，強調人必須留在產品體驗與所有權內。兩場代表同一時代兩種截然不同的重心——Yan 押「把人抽出常規迴圈」，Liu 押「人不能退成旁觀者」。
- **與 [[Simon-Willison-2026-LLM-三個轉折點]] 的體感直接相反**：Liu 認為 AI 幫人「拿回時間」，可以多出空間去學打鼓、玩 3D 列印、探索世界；Willison 的親身結論恰恰相反——簡單工作被 agent 吃掉後，留給人的全是高耗神的決策與不確定性，「It doesn't get easier, you just get faster」，甚至因為更有野心開太多專案而感到「kind of horrifying」。這顯示「省下的時間變成餘裕」還是「被更多決策塞滿」，取決於使用者如何設限，並非自動發生。
- **與 [[AI-產碼加速下的-review-瓶頸]] 的實證檢驗**：Liu 認為開源專案即使有上千貢獻者或 agent，靠核心維護者承擔品質所有權就能解決 slop。但該頁整理的實證指向更殘酷的現實：DORA 大樣本觀測到 AI 採用同時伴隨 throughput 與 instability 上升，verification tax 把寫作省下的時間轉成稽核負擔；arXiv 2603.27249 將 AI slop 框成「公地悲劇」（個人收益、維護者吞成本），arXiv 2510.10165 更量到 OSS 核心開發者多 review 6.5% 的碼、自身原創產出掉 19%。單靠號召個人「多在乎一點」不足以解決結構性的審核過載。
- **與 [[Lauren-Tan-把糾正寫進程式庫]] 的互補與重心差異**：Tan 的「信任倒金字塔」把散文（rules／skills／`AGENTS.md`）壓在倒數第二層，主張把糾正沉澱為 API、架構、型別、lint 與執行期驗證，反對靠人口頭提醒或人肉盯場；Liu 則把重心放在最上層的「語言詞彙與品味辨別」。兩者可以分工：探索「要做什麼、什麼感覺才對」時適用 Liu 的詞彙與品味迴路；一旦確定規則與反覆犯錯的工程問題，就應照 Tan 的順序下沉成確定性檢查。
- **與 [[設計品質的可量化檢測]] 高度互補**：Liu 說滿街紫色 app 是因為作者沒有詞彙、辨別器能力低於生成器；[[設計品質的可量化檢測]] 補上了具體工程邊界——壞設計有客觀訊號，眼動熱區、無障礙、任務模擬、CSS 一致性這四類工具就能把頁面推到「及格線」，不必全靠人練出設計詞彙來抓低級錯誤；而「及格線以上、哪些偏離值得保留」才是工具教不了的品味，正對應 Liu 強調的「描述你喜歡什麼並做出差異化」。
- **與同團隊 [[Kundel-Guo-Codex-的新工作方式]] 的內部張力**：兩場皆來自 OpenAI 開發者體驗團隊、共用同一套產品脈絡（Codex app、Sites、Voice、Computer Use）。Kundel 主張從精雕 context engineering 走向「vague prompting（模糊下指令）」，靠 plugin 讓 agent 自己抓背景；Liu 則強調「語言的界限就是世界的界限」，沒學精確詞彙就會得到平庸產出。兩者實務上並不必然矛盾——前者針對「上下文已存在於 Slack／repo 的日常協作」，後者針對「突破模型平均值的設計與品質拉升」——但直接併讀會看出同團隊在兩種情境下對「指令精確度」給出相反的建議。
- **與 [[AI-Engineer-演講精華-AI-工作流程]] 的定位對照**：該綜合頁涵蓋的 28 場絕大多數聚焦於 merge queue、驗證證據、skill 評測與多 agent 協調等「怎麼做對（how）」；Liu 這場是少數刻意把鏡頭拉回「想做什麼（what）與誰負責（who）」的文化場，適合作為工程流程頁的觀點對照，而非操作手冊。

## 勿引用

- **「Walter Benjamin 說攝影把職能從手解放到眼與『聲音』」或稱其為「相機剛流行時出的書」**：原論文發表於 1935 年，且原文只寫移交給「看進鏡頭的眼」，「聲音」是 Liu 自己的延伸，不可歸給 Benjamin。
- **「用了『find all of the implicit state machines』之後大家的 app 變快 20%」**：僅為逐字稿口頭轉述社群留言的誇飾，無量測依據，官方閱讀頁亦已刪除。
- **「數學家開始領導人類基因組計畫」／「分子生物學創始人是物理學家」**：對科學史過度簡化；引用時應具名區分 Eric Lander（主導 MIT 定序中心與核心論文，非 HGP 首任計畫負責人）與 Max Delbrück（早期奠基者之一，非唯一創始人）。
- **「ML 顧問靠 AI 與分子生物學一人治好愛犬癌症」**：實際案例（Paul Conyngham 與 Rosie）由 UNSW 基因組中心、RNA 研究所與獸醫團隊完成定序、製造與施打，且結果為腫瘤縮小與暫時恢復，不可簡化為個人用 AI 獨力治癒。
- **「北海道公務員用電腦視覺造出農業機器人」**：實際案例（冨安，Hiroki Tomiyasu）主要是用 AI 做溫室通風遙控、LINE bot 與衛星圖這類工具，病害是拍照問 ChatGPT；曳引機自動轉向靠的是開源 AgOpenGPS 與現成套件。這些都不是「自製多台電腦視覺機器人」。
