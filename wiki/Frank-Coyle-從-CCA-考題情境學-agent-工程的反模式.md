---
title: Frank Coyle 從 CCA 考題情境學 agent 工程的反模式
description: 以 Claude Certified Architect 考試的六個情境當教材，指出 stop_reason、指示檔範圍、context 隔離與 CI 的反模式
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/Z-c11pV_uvU-anthropics-cca-exam-as-field-guide-agentic
published: 2026-08-09
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - claude-code
  - context-engineering
---

# Frank Coyle 從 CCA 考題情境學 agent 工程的反模式

Frank Coyle 在 UC Berkeley 教電腦科學，要替學生準備一個學位不再保證有工作的就業市場。[[AI-Engineer-Coyle-CCA-Exam-as-Field-Guide-for-Agentic-Engineering]] 的做法是拿 Anthropic 的 Claude Certified Architect（CCA）考試當課綱：考題掛在實務情境上，而 Anthropic 看得到客戶在哪裡出問題。這是 AI Engineer World's Fair 2026（2026 年 6 月底至 7 月初）的 20 分鐘演講，影片 2026-08 上架。考試規格與產品行為都是演講當時投影片上的版本，以官方公告與文件為準。

Coyle 選反模式當切入點（[2:27](https://www.youtube.com/watch?v=Z-c11pV_uvU&t=147s)）："understanding what you should not do is the key to leading you to what you should do"。

## 考試長什麼樣（演講當時）

- CCA Foundations：60 題選擇題、120 分鐘，計分範圍 100–1,000、720 分通過（投影片）。2026 年 3 月推出，先開放給合作夥伴（[2:44](https://www.youtube.com/watch?v=Z-c11pV_uvU&t=164s)）。
- 每次從六個情境隨機抽四個，題目都掛在情境上；投影片註明情境池可能擴充（[4:13](https://www.youtube.com/watch?v=Z-c11pV_uvU&t=253s)）。

| 領域 | 配分 |
|---|---|
| Agentic architecture and orchestration | 27% |
| Claude Code configuration and workflows | 20% |
| Prompt engineering and structured output | 20% |
| Tool design and MCP integration | 18% |
| Context management and reliability | 15% |

## 六個情境與反模式

| 情境 | 反模式 | Coyle 的建議 |
|---|---|---|
| 客服處理 | 模型回了就當完成；一次呼叫了事，或完全放任 | 迴圈裡看 `stop_reason`：`tool_use` 就執行工具、把結果放回對話再呼叫，`end_turn` 才是回答；低信心或高風險轉人（[7:51](https://www.youtube.com/watch?v=Z-c11pV_uvU&t=471s)） |
| Claude Code 產碼 | 所有指示塞進單一檔案，不看計畫就執行 | `CLAUDE.md` 依 user、project、directory 分層；非小改動先審計畫（[11:12](https://www.youtube.com/watch?v=Z-c11pV_uvU&t=672s)） |
| 多 agent 研究 | 一個 agent 掛滿所有工具 | 每個 agent 一個職責、一兩個工具；critic 只拿主張與證據（[12:18](https://www.youtube.com/watch?v=Z-c11pV_uvU&t=738s)） |
| 開發者生產力 | 子任務把全部輸出倒回主對話，主對話無限增長 | 吵雜的工作 fork 出去、只回摘要；長 session 做 compaction（[16:06](https://www.youtube.com/watch?v=Z-c11pV_uvU&t=966s)） |
| CI/CD | pipeline 裡用互動模式 | headless 執行並輸出 JSON；能等的工作改走 batch（[18:24](https://www.youtube.com/watch?v=Z-c11pV_uvU&t=1104s)） |
| 結構化抽取 | 只出現在情境總覽 | 這場沒有展開 |

### 逐項細節

**工具呼叫是提案。** 模型只準備工具名稱與參數，執行的是應用程式。回答完成後 Coyle 再加一步：看信心，不夠就轉人（[10:43](https://www.youtube.com/watch?v=Z-c11pV_uvU&t=643s)）；他沒有給分數或門檻。閱讀頁編輯補充：這段說的是 client tools，server-side tools 另有支援；`max_tokens` 代表輸出達到要求的上限，回應可能只有半截，要先復原或審視再當成答案。[現行文件](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons)列出九種 `stop_reason`（2026-12-24），只分 `tool_use` 與其他會把沒完成的回應當成答案：`pause_turn` 要把內容送回去繼續，`refusal` 是模型拒答，`model_context_window_exceeded` 要當成截斷，`schema_enforcement_failed` 要丟棄回應、不執行其中的工具呼叫。

**指示檔分層。** 投影片寫編輯 `/api` 時三層都生效，衝突時 directory 規則優先。閱讀頁編輯補充：這是 Coyle 的說法；官方文件描述的範圍更多，巢狀指示在讀到相關檔案時才載入，而且這些檔是給模型的 context，不是強制生效的設定。可帶走的原則是指示放在它描述的工作旁邊。

**critic 不看推理過程。** Coyle 的理由是 groupthink（[14:24](https://www.youtube.com/watch?v=Z-c11pV_uvU&t=864s)）：一群 agent 共用對話會收斂到同一個想法，像派對上唯一不想吃 pizza 的人最後也跟著吃。critic 仍要拿到證據，只是不給產生主張的那段討論。水電木工全包的師傅是「一個 agent 掛滿工具」的比喻：做木工找專門的木匠。

**fork 與 compaction。** 例子是掃 log：skill frontmatter 寫 `context: fork`，子 agent 的思考與 token 不回主 context，只回錯誤摘要。Coyle 示範超過 150,000 token 就跑 `/compact`（[16:54](https://www.youtube.com/watch?v=Z-c11pV_uvU&t=1014s)）；閱讀頁註明這是示意門檻，不是產品預設值，Coyle 也說自己不清楚 compaction 的實作。他另外提到會場發送的 Sam Bhagwat 著作約第 32 頁談自訂的 context 壓縮邏輯，並聲明與作者無關。

2026-12-24 查到的現況有兩點影響照做的結果（官方文件一手、未實測）：

- `context: fork` 的 skill [預設在背景跑](https://code.claude.com/docs/en/skills)，互動式終端裡要在同一回合等到摘要，得在 frontmatter 加 `background: false`。名稱雖叫 fork，子 agent 看不到先前的對話，skill 的指示必須自足。
- 自己用 Messages API 寫迴圈時不必手動數 token：[門檻壓縮](https://platform.claude.com/docs/en/build-with-claude/compaction-threshold)（beta）開啟後，預設就在 150,000 輸入 token 觸發。這是 API 的預設值，不是 Claude Code `/compact` 的。

**有人在等就 headless，沒人等就 batch。** 投影片的 CI 例子用 `claude -p` 同步執行，`jq` 檢查 JSON 裡的通過與否；隔夜審查當天的 PR 改走 Message Batches API。時限有兩個版本：Coyle 口述 "at least twenty-four hours"（[18:41](https://www.youtube.com/watch?v=Z-c11pV_uvU&t=1121s)），投影片寫 `≤24h`、50% off，閱讀頁引官方公告為 24 小時內處理完。閱讀頁另補充：折扣是輸入與輸出 token 的單價打五折，token 用量沒有變少；它是 API 服務，不是 Claude Code 的通用 batch 模式。

## 迴圈是舊東西

[6:53](https://www.youtube.com/watch?v=Z-c11pV_uvU&t=413s)，Coyle 引 Böhm 與 Jacopini 1966 年的論文：sequence、conditional、iteration 三種結構。他用這個順序解釋 agent：一串 prompt、條件分流、依新結果反覆行動的迴圈。投影片引 Boris Cherny 與 Peter Steinberger 談設計 agent 迴圈的話，說明這是重新發現。閱讀頁編輯補充：那個歷史結果預設有合適的運算與狀態，光加一個迴圈並不證明任意的 prompt 系統是 Turing complete。

結尾 Coyle 改寫開場引用的 Sister Corita Kent："there's no exam, only make"。考題提供練習的問題，動手做才會變成理解。

## 強度與限制

- 講者以教師身分整理備考內容，考試規格出自他的投影片。全場沒有量測，六個情境的建議是設計原則與示例程式。
- 勿引用為報名規則：Coyle 口述個人可付 $99 應考、每六個月一次（[2:57](https://www.youtube.com/watch?v=Z-c11pV_uvU&t=177s)）；閱讀頁註明這是講者的說法，沒有確認為現行報名政策。[官方 FAQ](https://anthropic-partners.skilljar.com/page/faq-certifications)（2026-12-24 查）的規則不同：只開放 Claude Partner Network 組織的人員，要用公司網域 email，個人信箱不能報名；定價 $125，2026-06-30 由 $99 調漲；沒通過依次等 14、30、90 天才能重考，12 個月內最多四次。題數、時間、配分與及格分數和上節相同。
- 三處講者說法被閱讀頁修正或加註：directory 規則「優先」、batch 的「至少 24 小時」與 token 變少、迴圈與 Turing complete。引用時用加註後的版本。
- `stop_reason` 的取值、`CLAUDE.md` 的載入方式、`context: fork` 與 batch 折扣都是當時的產品狀態，以官方文件為準。
- 講者有自己的網站 codesupremeai，演講最後請聽眾去看。

Claude Code 指示檔實際怎麼載入，見 [[Coding-agent-指示檔與規則載入機制對照]]：那頁記的是子目錄 `CLAUDE.md` 在讀寫該處檔案時才觸發載入，支持閱讀頁對「優先序」說法的修正。[[Context-優先與多-agent-的適用邊界]] 收了反方：Cognition 主張 agent 之間要分享完整軌跡而不只是個別訊息，和「critic 只拿主張與證據」方向相反，兩種立場各自適用的範圍在那頁有整理。

同場次、同講者的另一場把同一個迴圈接上 ontology 檢查，見 [[Frank-Coyle-用-RDFS-與-OWL-替-agent-迴圈設護欄]]；本場投影片也提到把反模式寫成 ontology 與 OWL 的護欄。同年 11 月的後續場改用 Claude Code 的 hook 接檢查，見 [[Frank-Coyle-用-ontology-檢查-agent-的工具呼叫]]。跨場對照見 [[AI-Engineer-演講精華-記憶與領域知識]]。
