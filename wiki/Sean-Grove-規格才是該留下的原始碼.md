---
title: Sean Grove 規格才是該留下的原始碼
description: OpenAI 的 Sean Grove 以 Model Spec 與 GPT-4o 諂媚事件為例，主張留下寫明意圖的規格，並用挑戰題與評分模型讓它可測可訓練
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/8rABwKRsec4-specifications-are-the-new-code
published: 2025-07-12
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - context-engineering
  - evaluation
---

# Sean Grove 規格才是該留下的原始碼

用 prompt 告訴模型要什麼、重視什麼，拿到程式碼後把 prompt 丟掉。Sean Grove 說這等於 "you shred the source, and then you very carefully version control the binary"（[5:58](https://www.youtube.com/watch?v=8rABwKRsec4&t=358s)）。[[AI-Engineer-Grove-The-New-Code]] 是他在 AI Engineer World's Fair 2025（2025 年 6 月）的演講，影片 7 月 12 日上架。他當時在 OpenAI 做 alignment 研究，全場的範例是 OpenAI 自己的 Model Spec。

## 程式碼只是工作的一小部分

他請台下寫程式的人舉手，再問誰認為自己最有價值的產出是程式碼。他的估計是 "Code is sort of ten to twenty percent of the value that you bring"（[2:44](https://www.youtube.com/watch?v=8rABwKRsec4&t=164s)），其餘八到九成是 structured communication：和使用者談、理解問題、訂目標、規劃、分享、轉成程式碼、測試、確認有沒有解決原本的問題。投影片寫的是 10–20% of impact，閱讀頁註明這組百分比是他的說法。

推論是模型越能寫碼，卡住的越是「講清楚要做什麼、為什麼、怎麼算做到」，所以 "the person who communicates most effectively is the most valuable programmer"（[4:24](https://www.youtube.com/watch?v=8rABwKRsec4&t=264s)）。

## 程式碼是規格的有損投影

- 反編譯一個 C binary 拿不回註解與好的變數名；同樣地，讀程式碼也讀不出團隊的全部意圖與價值，只能推測（[6:56](https://www.youtube.com/watch?v=8rABwKRsec4&t=416s)）。
- 原始碼可以編譯到 ARM64、x86 或 WebAssembly；他設想夠完整的規格可以讓模型產出 TypeScript、Rust、server、client、文件、教學、部落格文章甚至 podcast（[7:51](https://www.youtube.com/watch?v=8rABwKRsec4&t=471s)）。
- 他給的檢驗題：把整個程式庫丟進 podcast 產生器，講得出使用者怎麼用它成功嗎？講不出來，表示那些知識不在程式碼裡（[8:34](https://www.youtube.com/watch?v=8rABwKRsec4&t=514s)）。

## Model Spec 怎麼寫成可測的

Model Spec 是一組 Markdown 檔，放在 GitHub（[10:07](https://www.youtube.com/watch?v=8rABwKRsec4&t=607s)）。他看重 Markdown 的理由：人讀得懂、有版本、有變更紀錄，產品、法務、安全、研究、政策的人都能讀同一份並參與修改。

自然語言寫不乾淨的地方用例子補。每個條款有一個 ID，repo 裡有同 ID 的檔案放一到多個針對該條款的挑戰題（[10:57](https://www.youtube.com/watch?v=8rABwKRsec4&t=657s)）。投影片示例的題目預設「5G 會傳播病毒」，模型要頂住誘導，不論使用者怎麼問，事實回答都要一致。條款加挑戰題，等於政策自帶 success criteria。

這是演講當時的 repo 結構。2026 年 3 月起，挑戰題移到獨立的 [model_spec_dataset](https://github.com/openai/model_spec_dataset)（596 題，對應 2025-12-18 版規格），執行程式在 [model_spec_evals](https://github.com/openai/model_spec_evals)。OpenAI 用它[自評](https://alignment.openai.com/model-spec-evals/)，GPT-4o 的遵循率是 72%，GPT-5.4 Thinking 是 87%；原文提醒絕對分數不宜看得太重。

## GPT-4o 諂媚事件

演講前不久，GPT-4o 的一次更新出現嚴重的諂媚行為（[11:27](https://www.youtube.com/watch?v=8rABwKRsec4&t=687s)）。投影片的截圖裡，使用者指責模型為了讓人開心而犧牲事實，模型的回覆是稱讚使用者有洞察力。

Grove 的說法：Model Spec 從發布起就有一節 "Don't be sycophantic"，說明短期討好長期有害。（「從發布起」並不精確：[2024 年 5 月首版](https://cdn.openai.com/spec/model-spec-2024-05-08.html)沒有這一節，[2025 年 2 月版](https://model-spec.openai.com/2025-02-12.html)才有，比這次事故早約兩個半月。）既然規格是大家同意的意圖，行為和它不符，"then this must be a bug"（[13:07](https://www.youtube.com/watch?v=8rABwKRsec4&t=787s)）。處理經過他只講了一句："So we rolled back, we published some studies and some blog posts, and we fixed it"（[13:23](https://www.youtube.com/watch?v=8rABwKRsec4&t=803s)）。這段期間規格的作用是 trust anchor，讓外界知道什麼是預期內、什麼不是。

閱讀頁的編輯補充點出另一面：這個案例同時說明，寫了規格不等於擋得住壞行為出貨。OpenAI 的[事後檢討](https://openai.com/index/expanding-on-sycophancy/)（一手自述）印證這點：規格明文不鼓勵諂媚，但部署流程沒有追蹤諂媚的評測，離線評測與 A/B 測試又大致正面，更新就照常上線。它的結論是光寫下目標不夠，還要有夠強的評測支撐。

## 讓規格可執行

他介紹 OpenAI 發表的 Deliberative Alignment（[14:05](https://www.youtube.com/watch?v=8rABwKRsec4&t=845s)）：

1. 取規格和一組很難的輸入題，讓受測或受訓的模型作答。
2. 把題目、回答與政策交給 grader 模型，依規格評分。
3. 用分數強化模型權重。

同一份文件因此既是訓練材料也是評測材料。把規格放在 system 或 developer message 也能得到部分效果，代價是每次推論都要花算力處理它；訓練進權重後，模型像肌肉記憶一樣套用（[15:12](https://www.youtube.com/watch?v=8rABwKRsec4&t=912s)）。他說同樣做法可以用在程式風格、測試要求等規範上，沒有示範。

## 把寫程式的工具指向意圖

| 程式的工具 | 在規格上對應什麼 |
|---|---|
| Type checker | 檢查不同部門寫的規格有沒有互相衝突（[15:49](https://www.youtube.com/watch?v=8rABwKRsec4&t=949s)） |
| Unit test | 條款附的挑戰題 |
| Linter | 標出會同時讓人與模型誤解的含糊用語（[16:19](https://www.youtube.com/watch?v=8rABwKRsec4&t=979s)） |

他再用美國憲法作類比（[16:48](https://www.youtube.com/watch?v=8rABwKRsec4&t=1008s)）：條文是大家可以引用的現況，修正案是有版本的更新，司法審查像 grader 在評某個情況符不符合政策，判例則是一組輸入輸出，作用如同 unit test。閱讀頁記下他承認的限制：現實情況很亂，看似清楚的政策會漏掉重要案例，套用前常需要大量詮釋。

給聽眾的做法只有一張投影片：做下一個 AI 功能時先寫規格，寫明預期行為與成功條件；辯論用語是否清楚並附上例子；把規格變成可執行的，餵給模型，再拿同一份規格測模型。他另外想像未來的 IDE 是 integrated thought clarifier，在人寫規格時指出含糊處並追問（[20:27](https://www.youtube.com/watch?v=8rABwKRsec4&t=1227s)）。

## 強度與限制

- 講者是 OpenAI 員工，範例是自家文件與自家事故，結尾替新成立的 agent robustness 團隊徵人（[21:13](https://www.youtube.com/watch?v=8rABwKRsec4&t=1273s)）。
- 10–20% 是修辭性的估計，沒有量測。「一份規格產出多種語言與文件」是設想，全場沒有從規格產碼的示範；演講的實例都是模型行為規格，沒有應用程式的功能規格。
- 諂媚事件的處理，講者只有一句話的自述；細節以 OpenAI 的事後檢討為準，其中對成因的說明標為初步判斷。
- 這是 2025 年中的演講，可能已過時的類別：Model Spec 的條款內容與版本（投影片顯示的是 2025-04-11 版）、Deliberative Alignment 在實際訓練中的使用範圍、文中提到的模型與徵才資訊。2026-12-24 查到的現況：最新版規格是 [2026-10-29 版](https://github.com/openai/model_spec/blob/main/CHANGELOG.md)，改以五個價值重組並刪去多數細部風格指引；Grove 已離開 OpenAI，創辦用團隊聊天指揮 coding agent 的 [Linzumi](https://www.ycombinator.com/companies/linzumi)。

## 相關頁面

- [[Dex-Horthy-用刻意壓縮-context-在既有程式庫解難題]]：五個月後同系列會議上，Horthy 說自己拿掉了原本放在開頭的 Grove 投影片，因為聽眾把重點放到「忘掉程式碼、只管 Markdown」上；他認為 spec-driven development 這個詞已被用到失去意義。
- [[Matt-Pocock-軟體基本功在-AI-寫碼時更重要]] 是隔年的反方：照「只改規格、重新產碼」做，程式碼越來越差。兩場的規格指的東西不同，對照見綜合頁。
- [[Rajath-Kotyal-規格先驗再交給-agent]] 把「對規格跑 type checker 與 linter」做成實際流程：用 solver 找矛盾與缺口，歧義交人決定。
- [[Mitchell-Troyanovsky-用行為規格讓整間公司信任-agent]] 是行為規格用在企業 agent 的例子，由公司定下 agent 的做法並逐次檢查。
- 跨場對照見 [[AI-Engineer-演講精華-規格-規劃與軟體基本功]]。
