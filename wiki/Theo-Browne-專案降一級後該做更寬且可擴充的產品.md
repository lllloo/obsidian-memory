---
title: Theo Browne 專案降一級後該做更寬且可擴充的產品
description: 以工具呼叫、長時工作、編排三個模型時代說明同樣的專案變小一級，例行服務可縮成 Markdown 加 cron，新創該拚涵蓋面並讓使用者自己補深度
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/xUnRQ9vLXxo-everything-we-knew-about-software-has-changed
published: 2026-07-09
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
---

# Theo Browne 專案降一級後該做更寬且可擴充的產品

拿以前就做得完的工單去試更強的模型，看不出差別。Theo Browne 在 [[AI-Engineer-Browne-Everything-We-Knew-About-Software-Has-Changed]] 主張，模型進步之後該改的是「打算做多大的東西」。這是 AI Engineer World's Fair 2026（2026-06-29 至 07-02）約 15 分鐘的演講，影片 2026-07-09 上架；提到的模型與產品都是演講當時的狀態。

## 三個模型時代

[2:05 起](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=125s)，他用自己的使用經驗把進展分成三段。閱讀頁註明這是他的主觀評估，沒有 benchmark 對照。

| 模型 | 他認為的能力轉折 | 工作方式的變化 |
|---|---|---|
| Sonnet 3.5 | 工具呼叫夠穩，能在程式庫裡天天用 | 多步驟的寫碼任務變得實用 |
| Opus 4.5 | 長時間工作不跟丟，會自己測試 | 講目標就好，不必一步一步指揮；任務從幾分鐘拉到幾小時 |
| Mythos | 編排：拆工作、叫出其他模型、事後驗證 | 提示它去委派與驗證就會做 |

表中的 Mythos 指 Mythos 5，只開放給少數獲准的對象，一般人能用的是同一底層模型、加上安全防護的 Fable 5（[官方公告](https://www.anthropic.com/news/claude-fable-5-mythos-5)）。2026-12-24 仍是這個分法，現行的一般版本是 Fable 5.2（[模型總覽](https://platform.claude.com/docs/en/models/overview.md)）。

第三段他特別說不需要自訂工具或 "some fancy software factory"，提示模型再多走一步就夠（[2:51](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=171s)）。他前一份工作關掉的 Jira 工單，多數 Opus 4.5 就能輕鬆解決，所以拿同樣的工單測 Mythos 看不出差別。他也收回自己以前的判斷："I was wrong when I claimed that we were hitting a wall before."（[3:26](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=206s)）

2026-12-24 的現況：寫提示時宜說明什麼情況值得委派，別一律要求委派。Anthropic 2026-12-08 的測試裡，規定查證必須交給專家 agent，每張客服工單成本多約 55%（[文章](https://claude.dev/blog/unhobbling-agent-harnesses/)；廠商自測的小型 benchmark，數字不可外推）。模型會不會主動委派也看 harness，Fable 5.2 在只有精簡 subagent 工具的短任務裡很少這麼做（[官方指南](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2.md)）。

## 軟體開發還在擬物化階段

iOS 6 以前的指南針 app 畫成一個實體羅盤，目的是說服人手機能取代真羅盤；iOS 7 之後的版本把目前方位放大成數字，另用紅色區塊標出和鎖定方向的偏差，資訊更好讀，看起來卻不像羅盤了。Browne 認為開發者現在處在同一個階段（[6:08](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=368s)）：新能力被塞進大家已經認同的介面與習慣裡。他舉的例子：

- **終端機**：他自己很愛，但認為自然語言互動不該待在那裡。
- **環境變數檔**：其他檔案都走 Git，為什麼這個檔要另建一套分享系統（[7:10](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=430s)）。閱讀頁的編輯補充說明，這個問題質疑的是流程被切碎，不是在說可以提交明文憑證。
- **語言認同**：新人用 JavaScript 介紹自己，資深的人因為對方寫 JavaScript 就看不起。他說這類偏好以前能留下來，是因為公司找人太難；「再花六個月找人」是他舉的情境，不是統計。

對實作的執著是同一類問題。同事花一兩週做的 PR 方向不太對，很多人為了避開一場尷尬的對話就合併了，他稱為 guilt-merge（[9:00](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=540s)）。agent 的產出可以直接丟掉，不必顧慮誰的心情。

## 專案降一級

[9:42 起](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=582s)，他拿自己的三個專案說明分級怎麼變：

| 專案 | 以前的分級 | 現在的分級 |
|---|---|---|
| Reddit 迷因爬蟲（2021，兩到三天做完） | side project | 一個 Markdown 檔 |
| Ping（2021，他帶進 Y Combinator 的直播協作新創） | 新創 | side project |
| 內建驗證與資料庫的 fullstack 雲（演講時進行中，名為 Lakebed） | 太大 | 新創 |

最上面的「太大」空了。從零訓練模型、自己寫作業系統、直接和 npm 與 Node 競爭，他都列為可能的邊界，並說自己不知道現在什麼才算太大（[12:40](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=760s)）。閱讀頁註明降一級是對開發成本的經驗法則，不代表每個產品的營運負擔同步縮小。

## 一個服務變成一份 Markdown

他原本有一個服務負責分流 PR、安排 AI 審查、幫他排優先序。現在換成一份指示檔（[11:41](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=701s)）：

1. 去四個 GitHub repo 看所有開著的 PR。
2. 判斷每件工作的現況，幫忙排優先序。
3. 更新一份靜態 HTML。
4. 上傳到 S3，回傳網址。

cron 每天早上 9 點把這份檔交給 Codex 或 Claude，他說大約 9:15 到 9:20 拿到當天的工作總覽。閱讀頁補充：Markdown 只是任務描述，解讀、工具與執行都在 agent runtime；時間是他個人的情況，不是完成時間的保證。

## 往寬處想，深度讓使用者自己補

他把「做更大」修正成「做更寬」（[13:13](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=793s)）。產品有涵蓋面與單一領域的功能深度兩個軸：AWS 涵蓋面廣，Vercel 在偏前端的 fullstack 代管做得深。以前新創沒有對手那幾千名工程師，只能選窄的領域拚深度。他認為現在涵蓋面變得可行，並說只要提示夠多、夠用心，一兩天就能在產品裡加進一個資料庫平台，同時聲明這不等於做得出 RDS 的可靠度。

缺的深度由使用者補（[14:58](https://www.youtube.com/watch?v=xUnRQ9vLXxo&t=898s)）。Slack 是他的例子：他對產品本身評價很差，但 bot API 讓它成了大家跑 agent 的地方，形狀對了，使用者會做出原廠想不到的功能。結論是可以去挑戰 Slack、AWS、Salesforce 這種以前看來荒謬的對手，投影片寫著 "If your idea doesn't feel stupid, it's not a big enough idea."

## 強度與限制

- 講者是內容創作者兼創辦人，Lakebed 是他自己的產品，演講當時還沒推出，他順帶預告。2026-12-24 的現況是免費的公開 alpha，官方標明不可用於正式環境：定位為做小型全端 TypeScript app 的工具，不支援任意 npm 套件，每個部署預設每天 1,000 次寫入、資料庫存 1 MiB，也沒有備份或復原保證（[支援範圍](https://docs.lakebed.dev/support/)、[限額](https://docs.lakebed.dev/limits/)）。它還不能當作「涵蓋面變得可行」的證據。
- 三個時代、專案降級都是個人經驗，沒有對照實驗；「Mythos 只靠提示就會委派並驗證」沒有示範驗證的品質。
- 「一兩天加進資料庫平台」是未驗證的口述，勿引用為工期；PR 分流的例子沒有說報告的正確率。
- 環境變數檔一段容易被讀成「可以提交憑證」，閱讀頁已明確否定這個讀法。

[[Jason-Liu-執行免費後的企圖心與責任]] 處理同一個問題，答案不同：Liu 把企圖心定義成對出貨結果負責、說得出什麼是好，並明說燒更多 token 不算；Browne 談的是把範圍做寬，兩場可以互相補上對方沒談的那一半。[[AI-Engineer-演講精華-軟體工廠的規則與代價]] 整理的六場都在經營工廠，Browne「不需要 software factory」的說法是反方向的立場，兩邊沒有共同的實驗可比。跨場對照見 [[AI-Engineer-演講精華-團隊實務與開發工具]]。
