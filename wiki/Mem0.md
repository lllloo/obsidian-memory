---
title: Mem0
description: AI agent 記憶層工具的整合路徑（plugin／MCP／CLI）、hook 實測消耗與失效模式證據，含本 vault 採 MCP-only 的拍板理由
created: 2026-07-20
updated: 2026-12-24
verified: 2026-12-24
source: https://github.com/mem0ai/mem0
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - memory
  - mcp
  - claude-code
  - coding-agent
---

# Mem0

雲端 AI agent 記憶層，把對話抽取成「原子事實」存進向量庫，供跨 session／跨工具召回。Apache 2.0 開源＋託管 Platform 的 open-core 模式。本頁重點在**整合路徑的實際差異**與**失效模式的證據強度**，不是功能介紹；主要查證於 2026-07-20（含本機 CLI 驗證），之後的變動就地標日期。

**重點**：

- **本 vault 採 MCP-only、不裝 plugin**，只當全域隨手記的收件匣，嚴謹知識仍走本 vault（2026-07-20 拍板）。
- **抽取污染是設計層級的問題**：抽取 prompt 過寬，換更強的模型救不了；存進去的幻覺會被召回後再抽一次，自我放大（依據是單一部署的稽核，垃圾比率不可外推）。
- **官方 benchmark 不可引用**；現有反證方向一致：記憶系統不如直接塞完整歷史（多為單一模型或單一 benchmark）。
- **軟體可以自架，但官方整合路徑全部綁雲端**，實際採用體驗等於租。軟體本身是真 Apache 2.0（raw LICENSE 檔實查，無 Commons Clause／BUSL 附加）。

在 [[Claude-Code-記憶系統六層比較]] 的座標裡它屬 Level 6（跨工具單一大腦）。

自架還要注意預設模型：截至 2026-12-24，PyPI 與 npm 的最新正式版在沒指定 LLM 時仍預設用 `gpt-5-mini`，而 OpenAI 的[停用時程](https://developers.openai.com/api/docs/deprecations)把它列在 2026-12-11 關閉，照預設值執行 add 預期會在抽取階段失敗。main 分支已由 [PR #8306](https://github.com/mem0ai/mem0/pull/8306) 把預設改成 `gpt-6-luna`（README 也已這樣寫）但尚未發版，在那之前自架必須自己指定 LLM 的 model〔發行版原始碼與官方公告一手比對，未實際執行〕。

## 三條整合路徑

差別主要在**誰觸發記憶**。下表的 Plugin 欄是 **0.3 之前的舊版**，當時三條路徑的工具集幾乎一樣：

| | Plugin（0.3 之前） | MCP-only | CLI |
|---|---|---|---|
| 9 個記憶工具 | ✅ | ✅ | ✅（13 子指令） |
| Lifecycle hooks | ✅ | ❌ | ❌（原始碼無 hook 機制） |
| 觸發 | 自動捕捉 | 全手動 | agent 須主動叫 |
| 後端 | 雲端 only | 雲端 only | 雲端 only |

- **MCP-only 要自己叫**：官方警語是「MCP-only installs require manual memory operations」〔官方文件逐字〕。
- **舊 plugin 與 MCP 不可並用**：plugin manifest 會自動註冊 MCP server，兩邊都加會 tool collision（Codex 端的排除法：把 `~/.codex/config.toml` 的 `[mcp_servers.mem0]` 區塊刪掉，留 plugin 自動註冊的那份）。
- **現行 plugin 的工具變少（2026-10-07 查）**：[`.mcp.json`](https://github.com/mem0ai/mem0/blob/main/integrations/claude-code-plugin/.mcp.json) 只註冊一個本地 stdio server，只提供 `search_memories`，不再接託管端點的完整工具集；要完整工具集得接[託管 MCP](https://docs.mem0.ai/platform/mem0-mcp)（一手來源已回讀原文）。兩者並裝是否仍會 tool collision 未查證，實裝時再驗。

CLI（`@mem0/cli`）**不是替代品**：原始碼 `cli/node/src/plugin-sync.ts` 註解寫明設計假設是兩者同裝（CLI 管認證、MCP 管 agent 呼叫）。其 `src/backend/` 工廠函式無條件回傳 `PlatformBackend`，`MEM0_BASE_URL` 可改主機但改不了協定，**無法指向自架後端**〔repo 原始碼〕。

## Plugin hook 的實際消耗（原始碼實測）

**現行 plugin（0.3.x）已大幅收斂**（2026-10-07 回讀原始碼與 README，消耗未實測）：2026-08-31 的 [PR #7106](https://github.com/mem0ai/mem0/pull/7106) 把它搬到 `integrations/claude-code-plugin/` 並重寫。

- capture 只在本地、不呼叫模型，**每 5 個 exchange 批次 flush 一次 add**；只在首則 ≥20 字的 prompt 自動 search 一次（[README](https://github.com/mem0ai/mem0/blob/main/integrations/claude-code-plugin/README.md)）。
- [hooks.json](https://github.com/mem0ai/mem0/blob/main/integrations/claude-code-plugin/hooks/hooks.json) **沒有 `PreToolUse`(Read) hook，不擋 `MEMORY.md`**，README 也寫明「does not... edit CLAUDE.md」。

### 0.3 之前的舊 plugin（已被取代，2026-10-07）

留著是因為 2026-07-20 的拍板以它為依據。官方文件把 hooks 描述成「session start／compaction／task completion／session end」四個觸發點，**原始碼是 7 個事件、9 個 handler**〔`integrations/mem0-plugin/hooks/hooks.json`，現已 404〕：

| 事件 | 時機 | 消耗 |
|---|---|---|
| `Stop` | **每個 assistant turn 結束**（非 session 結束） | 1 add（`infer:true`） |
| `UserPromptSubmit` | 每則 ≥20 字元訊息 | 1 search；每 3 則 +1 add |
| `PreToolUse`/`Read` | **每次讀 ≥1.5KB 檔案** | 1 search |
| `PostToolUse`/`Bash` | 輸出含錯誤時 | 2 search |
| `SessionStart` | 啟動／resume／compact 後 | 1 count＋背景 import＋誘發 agent 2 次 search |
| `PreCompact` | 壓縮前 | 1 add |

- **「task completion」＝ `Stop`，即每輪回應**，不是粗粒度的任務完成。
- **綁死額度的是 retrieval 而非 add**：agent 讀檔頻率遠高於使用者發話，而當時免費層的 retrieval 額度比 add 少一個級距（2026-07-20 快照；免費層後來已改制，兩種額度不再差一個級距，現況見[官方 Pricing FAQ](https://docs.mem0.ai/platform/pricing)，2026-12-24 查、未以帳號實測）。
- **Read 與 Bash 兩條無開關**，只能改 `hooks.json`；可關的旋鈕只有 `MEM0_AUTO_SAVE=false`、`MEM0_PREFETCH=false`。
- **直接擋 `MEMORY.md` 寫入**〔官方文件逐字〕。`schema/MEMORY.md` 正是本 vault 跨 session 記憶的載體，這在當時是明確的排斥訊號；現行版已不擋，此訊號不再成立。

## Benchmark 宣稱：不可引用

官方數字（LoCoMo 92.5、LongMemEval 94.4、p95 延遲 -91%、token -90%）**全部是廠商自報、未同儕審查**，作者五人皆 Mem0 團隊，baseline 由作者自行實作。README 自承免責：「Scores reflect Mem0's managed platform, which includes proprietary optimizations not available in the open-source SDK」，其自家 benchmark repo 實測 OSS 比託管低 3.4–5.8 個百分點。

**獨立反證方向一致——「不如直接塞完整歷史」**：

- HN `cpluss` 在 MemBench 跑 4,000 案例（harness 開源）：記憶系統「14–77× more expensive... and 31–33% less accurate at recalling facts than just passing the full history」〔獨立第三方 benchmark，單一模型／單一 benchmark〕
- **Mem0 論文自己的 Table 2** 就顯示 full-context baseline 較高：J 72.90 對 Mem0ᵍ 68.44（[arXiv 2504.19413](https://arxiv.org/abs/2504.19413)）。這是自報且對己不利，證據強度高於競品重算。本頁原把這組數字記成「Zep 的重算」，2026-10-13 回讀兩個一手來源後更正：[Zep 文章](https://www.getzep.com/blog/lies-damn-lies-statistics-is-mem0-really-sota-in-agent-memory/)只是引述它，Zep 唯一重算的是自己的分數（Mem0 報 65.99，Zep 重跑 75.14），那才是競品廠商的利益相關數字〔未自行重跑 benchmark〕
- [issue #2800](https://github.com/mem0ai/mem0/issues/2800)：多位研究者本地跑 LoCoMo 分數遠低於論文，**連用平台版也拿不到**
- Penfield Labs 稽核 LoCoMo：6.4% 答案 key 有誤、LLM judge 接受最多 63% 的刻意錯誤答案

⚠️ **勿引用**：「p95 延遲降 91%」「token 省 90%」至今零獨立複現。「LongMemEval 63.8% vs 49.0%」在內容農場流傳但追不到原始出處。雙方唯一共識是 **LoCoMo 不足以支撐任何 SOTA 宣稱**。

## 失效模式：核心設計層級，非成熟度問題

最強的一筆是 [issue #4573](https://github.com/mem0ai/mem0/issues/4573)——生產環境 32 天後全量拉出 10,134 筆逐筆審查〔**單一部署 n=1，早期用 gemma2:2b 抽取屬不合理配置，不可外推成普遍比率**〕：

> 224 entries survived... That's 97.8% junk... Only 38 entries were clean enough to keep as-is.

垃圾來源：**system prompt／boot file 反覆重抽 52.7%**、cron/heartbeat 噪音 11.5%、系統架構 dump 8.2%、暫時任務狀態 7.4%、幻覺使用者輪廓 5.2%、隱私外洩 2.1%。**這批分佈是 coding／ops agent 特有的**，聊天機器人場景不會出現。

兩個**機制性**發現不依賴其配置，是本頁最該記的部分：

1. **換更強的模型救不了**——「A better model follows the extraction prompt more faithfully, which means it extracts more indiscriminately. **The extraction prompt is the bottleneck, not the model.**」
2. **幻覺會自我複製**——召回的記憶被當成新輸入再抽一次，形成放大迴圈：808 筆「User prefers Vim」（191 筆逐字重複），系統裡沒人用 Vim，源頭是一次幻覺。「Any hallucination that gets stored once will be re-extracted indefinitely.」

這個 issue 已於 2026-06-05 以 completed 關閉，但不代表上面兩點已修好：[關閉留言](https://github.com/mem0ai/mem0/issues/4573#issuecomment-4631344261)仍把抽取 prompt 過寬與回饋迴圈防護列為「ongoing areas of improvement」〔專案貢獻者一手留言；之後是否修正未確認〕。

### 其他結構性缺陷

皆為 GitHub issue 實證。託管 Platform 已補上其中幾項，OSS 多半沒有：

- **矛盾事實共存**（[#4956](https://github.com/mem0ai/mem0/issues/4956)）：v3 變 ADD-only，不再發 UPDATE/DELETE，檢索也不含 recency。OSS 仍是如此。
  - 託管 Platform 的部分**已被取代（2026-12-24）**：[Dream](https://docs.mem0.ai/platform/features/dream) 的 Supersede 會在新增記憶時把被推翻的舊事實標為 superseded，2026-12-04 起 search 預設隱藏它們，要看歷史得用 `get` 或傳 `latest_only=false`（[官方 changelog](https://docs.mem0.ai/changelog/platform)）。
  - 文件寫所有方案常開，但[定價頁](https://mem0.ai/pricing)的免費方案不含 Dream，兩處不一致；託管 MCP 的 `search_memories` 是否照此行為未驗證，成效未實測。
- **不會自動遺忘**（[#5330](https://github.com/mem0ai/mem0/issues/5330)）：原記「原生無 TTL／decay」，已部分被取代。
  - TTL（2026-09-17）：Platform 與 OSS 都已有 [memory expiration](https://docs.mem0.ai/platform/features/memory-expiration)，過期記憶是從 search／get_all 隱藏而非刪除。
  - decay（2026-11-30）：[Memory Decay](https://docs.mem0.ai/platform/features/memory-decay) 只有託管版提供，只調排名不過濾，成效未實測；OSS 設定 `decay=True` 會直接拋出 `ValueError`（[原始碼](https://github.com/mem0ai/mem0/blob/main/mem0/memory/main.py)）。
- **必須永遠生效的約束可能沒被召回**（[#4926](https://github.com/mem0ai/mem0/issues/4926)）：走 cosine 排名可能擠不進 top_k，這類約束該進 system prompt。
- **託管版 `delete_all()` 刪不乾淨**（[#3695](https://github.com/mem0ai/mem0/issues/3695)）：從 dashboard 移除但 search 仍撈得到。issue 已於 2026-03-20 以 completed 關閉，官方回覆指向 OSS 修補 #4349，但其描述的 root cause 是 OSS 版 `vector_store.reset()`，與回報的託管版症狀對不上，託管版是否修復未明。
- **每次 add 都等 LLM 抽取**（[#2813](https://github.com/mem0ai/mem0/issues/2813)）：20 秒以上是設計非 bug。這是自架版接本地 Ollama 的回報（2025-10-02 關閉）；託管版的 add 預設非同步，先回 `PENDING` 與 `event_id`，抽取在背景跑（[官方 API 文件](https://docs.mem0.ai/api-reference/memory/add-memories)，2026-12-24 查、未實測延遲）。呼叫端不必等，但**收到回應不代表已寫入**，要用 event 狀態確認，MCP 端對應的工具是 `get_event_status`。

### 棄用證詞

兩筆都是單一當事人經驗，非實證：

- **OpenClaw 使用者 `endymi0n`**〔[HN](https://news.ycombinator.com/item?id=47770220)；他是使用者，不是 OpenClaw 的作者 Peter Steinberger，2026-09-02 回查原留言更正〕：「stopped using it very soon... after the third injected wrong fact I went back to QMD and prose / summarization」。其失敗模式對「只記簡單內容」的用法特別重要——**內容簡單不等於抽取不出錯**：反諷被字面抽取（跟胖朋友開六塊肌玩笑 →「interested in achieving an athletic form」）、連抽一個明確日期都常錯。
- **#4573 的作者 `jamebobob`**：2026-04-18 [回報](https://github.com/mem0ai/mem0/issues/4573#issuecomment-4274702908)發文後幾天內就拔掉 mem0，理由是「the audit data kept looking worse the more I looked」，長期記憶改用接近 markdown 的 typed-link graph；issue 本文那句「We still use mem0」因此不再適用。

## 資訊生態污染警告

搜「mem0 best practices」第一頁幾乎全是廠商內容（`mem0.ai/blog`、`mem0.ai/compare/*` 整批 SEO 對打頁）與 AI 生成內容農場，互抄同一組數字、敘事結構雷同、無可驗證的第一手部署細節。**有價值的獨立來源只有三處：GitHub issues、Hacker News、少數個人 blog。** 查 mem0 相關主張時直接去這三處，別信搜尋結果第一頁。

同理，**官方文件本身也不可盡信**：整合索引頁漏列 Claude Code／Codex（頁面實際存在，見 `llms.txt`）、`codex mcp add` 是否支援 HTTP 兩頁互相打臉（本機 `--help` 證實**支援**，文件那句「only supports stdio」是錯的）、hook 數量文件說 4 個原始碼是 9 個。**優先信 CLI `--help` 與 repo 原始碼。**

## 本 vault 的拍板（2026-07-20）

採 **MCP-only、不裝 plugin**，定位為**全域隨手記的收件匣**（跨機器、簡單紀錄），嚴謹知識仍走本 vault。理由：

- **MCP-only 手動叫，不產生 #4573 垃圾來源的前三名**（system prompt／cron／架構 dump），那正是 plugin 自動捕捉造成的。此理由以舊 plugin 的每輪 add 為前提；0.3.x 改為本地 capture、每 5 輪批次 add，自動捕捉仍在但頻率與路徑已變（2026-10-07 註）。MCP-only 結論本身不受影響，未重新評估。
- **兩者不爭權威，層級不同**：有內容值得長期保存，再由人工撿選搬進 wiki。
- **mem0 補的是真缺口**：寫入，以及沒有 vault 的機器。拍板時跨專案查詢已由唯讀的 `ask-vault` 解決；`ask-vault` 於 2026-08-14 撤銷（見 [[跨專案第二大腦整合模式]]），「跨專案查詢」不再有現成入口，mem0 的相對缺口比當初大。拍板結論未據此重新評估，它主要靠上面兩條成立。

已接受的代價：`infer:true` 的抽取可能扭曲原文（見上 `endymi0n` 條）。因屬隨手記、vault 才是權威，此代價可接受。

拍板之後多了一項代價（2026-12-24 查）：免費帳號過了前 30 天要接自己的 LLM key 才能寫入，而收件匣的用途正是寫入。寫入的內容會送到該 LLM 供應商並由使用者付費（[官方 Pricing FAQ](https://docs.mem0.ai/platform/pricing)，未實測）；拍板結論尚未據此重新評估。

`--scope user` 為跨專案必要（`claude mcp add` 預設 `local`）；header 用單引號讓 `${MEM0_API_KEY}` 存為變數參照而非明文烤進設定檔。

此拍板走的是純使用端路徑，因此不受 [[MCP-無狀態化-2026-07-28]] 的協議改版影響——版本協商逐請求進行，client 升級時無感；要主動處理只在自建 server 或改用新擴充時才發生。

## MCP-only 安裝時要注意的兩點

安裝步驟以[現行官方頁](https://docs.mem0.ai/platform/mem0-mcp)為準。以下兩點對照的是 2026-07-21 落地的兩份官方整合頁存檔：[[Mem0-Claude-Code-Integration]]、[[Mem0-Codex-Integration]]〔廠商官方文件，非獨立驗證〕。

1. **認證以 bearer token 為準**——存檔的 Claude Code 頁寫的是 `Authorization: Token ${MEM0_API_KEY}` header，現行官方頁已改為「send your API key as a bearer token」並主推瀏覽器 OAuth 登入；端點 `https://mcp.mem0.ai/mcp/` 無金鑰時回 401、`WWW-Authenticate: Bearer`，`.well-known/oauth-protected-resource` 宣告 `bearer_methods_supported: ["header"]`（2026-10-13 實測）。`Token ` 前綴是否仍被後端接受未驗證（無金鑰）〔官方文件一手＋端點 401 標頭與 OAuth well-known 實測三方一致〕。
2. **存檔的 Claude Code 頁給的手動路徑是專案級 `.mcp.json`**，只在該 repo 生效；本 vault 要的是**跨專案隨手記**，必須走 `claude mcp add --scope user`（見上節），照文件抄 `.mcp.json` 會得到一個只在單一專案能用的收件匣。Codex 端 `~/.codex/config.toml` 本來就是使用者級，無此問題。

⚠️ **一個類別錯置的釐清**：[OpenSpec](https://github.com/Fission-AI/OpenSpec) 不是 mem0 的整合對象。它不是 agent host（不跑 MCP／不裝 plugin），而是**裝進** host 的 workflow 框架，裝進去的是 skill 檔（[`docs/supported-tools.md`](https://github.com/Fission-AI/OpenSpec/blob/main/docs/supported-tools.md)）。兩者若同在一個 host，是**爭同一個位置**——OpenSpec 用 checked-in 可 review 的 spec 檔決定 agent 該遵守什麼，mem0 用雲端不可 review 的記憶做同件事，權威來源會分裂。查無任何 mem0×OpenSpec／spec-kit 的 prior art。

## 相關頁

- [[Claude-Code-記憶系統六層比較]] — mem0 在儲存／召回光譜上的 Level 6 定位；本頁是該頁那格的展開與證據補強
- [[Agent-記憶兩大路線-知識庫與-memory-bank]] — 本頁「隨手記 vs 嚴謹知識」的分工，正是該頁 A／B 兩路線分野在單一工具上的落地
- [[LLM-Wiki-生態實作比較]] — mem0 自家 repo 的 [discussion #4051](https://github.com/mem0ai/mem0/discussions/4051) 有人（自稱 mem0 fan）推薦 `MEMORY.md`＋git 作輕量替代，與本 vault `schema/MEMORY.md` 近乎同構；其自劃界線值得記：該路在「大量語意檢索」會斷，在「agent 接上進度」剛好
- [[Agent-維護知識庫的已知失效模式]] — 本頁的「抽取污染、幻覺自我複製」與該頁「迭代重寫累積失真、壓縮偏食限定詞」同屬**反覆重編碼**家族，是同一機制在向量／自動抽取路線與 markdown wiki 路線上的兩種面貌；該頁另判定 model collapse 類比不成立，本頁的失效模式敘述亦不應援引該概念
- [[ChatGPT-Dots]] — 同一類「agent 自行累積記憶」的商用產品；dot 無法逐條檢視或刪除記憶（[官方 FAQ](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs) 到 2026-12-24 仍如此寫），且與主 ChatGPT Memory 雙向回寫，是本頁污染擴散顧慮的另一種形態。
