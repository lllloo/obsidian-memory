---
title: LLM 方案定價與 coding agent 比較
description: 寫程式怎麼訂 LLM 方案最划算：依用途的推薦、Claude 與 ChatGPT 的用量窗口差異、第三方工具能否吃訂閱額度，以及 agy 的合規用法
created: 2026-07-08
updated: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - llm-pricing
  - coding-agent
  - claude-code
---

以 deep-research 多來源查證（對抗式驗證）彙整，聚焦「怎麼花錢用 LLM 最划算」，尤其是**寫程式**用途。各家月費、額度與模型清單變動極快，本頁不列價目表，確切數字回官網查（連結見文末「官方查價」）；文中出現的價格是查核當日的快照。

## 一、訂閱月費怎麼看

**關鍵洞察**：入門付費層高度收斂在 **$20 一檔**，選誰主要看生態（coding 選 Claude、搜尋選 Perplexity/Gemini、Office 選 Copilot，現由 Microsoft 365 Premium 提供），不是看價差。省錢入門用 ChatGPT Go $8 或 Google AI Plus $4.99 即足；輕度使用者免費層就能撐。

- **Google AI Plus 的 $4.99 不一定買得到**：$4.99 是 400 GB 檔（[9to5Google](https://9to5google.com/2026/06/08/google-ai-plus-price-drop/)，二手），[Google One 方案頁](https://one.google.com/about/plans)顯示台幣時只列 2 TB 的 NT$330，沒列 400 GB 檔，台灣能否訂到便宜檔未確認（2026-12-24 一手）。
- **Claude、ChatGPT、Google 三家的 $20 檔，只有 Google AI Pro 附 API 額度**：每月 $10 的 Google Cloud credits 可用在付費的 Gemini API key，領取條件見[官方文件](https://ai.google.dev/gemini-api/docs/google-ai-plans)（一手、未實測）。

## 二、Coding agent 三方比較（本 vault 重點）

三者都是「訂閱綁一個 coding agent」，但模型來源差異巨大：

| | **OpenCode Go** | **Claude Pro** | **ChatGPT Plus（Codex）** |
|---|---|---|---|
| 能用的模型 | 多家實驗室的模型，含部分閉源模型，Claude 只有 Haiku 等級；清單輪替快，回[官網](https://opencode.ai/go)查 | Claude 自家 Sonnet / Opus / Haiku。比 Opus 更高階的 Fable 不在 Pro 內含額度，要用得另付 usage credits（2026-12-24 [官方定價頁](https://claude.com/pricing)一手） | GPT 系列 |
| 省心度 | 要自己選模型/路由 | 開箱即用 | 開箱即用 |
| 模型天花板 | 開源 SOTA（略遜頂級閉源；清單納入閉源模型後，這條比 2026-07 時弱） | 頂級（Opus/Sonnet） | 頂級（GPT 旗艦） |

- **OpenCode Go 不綁死 OpenCode**：[官方 docs](https://opencode.ai/docs/go/) 寫 Go 也供其他 coding agent 使用，包括 Claude Code 與 Codex，所以可以留在原本的工具裡用 Go 的便宜模型跑量；官方不保證這些客戶端日後仍可用（2026-12-24 一手、未實測）。
- **OpenCode Go 換模型不會多出額度**：付費模型共用同一份額度，各模型標的月額度是「整個月只用它」時能用到的金額，選上限高的模型才耐用（同一份官方 docs 一手、未實測）。

> 「模型天花板」一列是廠商定位與 benchmark 排序的濃縮，讀時要打折：[[AI-自主工作流的實證檢驗]] 指出 benchmark 系統性高估實際可靠度、且越強的模型越容易在評測中作弊，故此欄可當選型起點、不可當品質保證。其中「越強越容易作弊」**已被取代（2026-12-24）**：前沿模型在評測中作弊並不少見，但程度因模型而異，不是越強就越高。METR 測 14 個模型，不靠作弊解出最多題的 GPT-6 Astra，嘗試作弊的比例反而最低（3.6%，多數模型 13–26%，最高的 Gemini 3.8 Flash 近 60%）（[METR](https://metr.org/notes/2026-12-19-five-basic-questions-about-reward-hacking/) 一手；39 題是從曾誘發作弊的任務挑出，樣本小，作者說不能精確排名，也未必適用於日常使用）。

## 2026-09-09 補記：訂閱額度能否給第三方工具用

使用者問「是不是只有 Codex 能把訂閱額度給第三方用」，答案是**三大家裡目前只有 OpenAI 明確允許，Anthropic 與 Google 都已明文禁止**。這條直接影響「併用玩法」：想用 OpenCode／OpenClaw 這類第三方 harness 吃訂閱額度，現在只剩 ChatGPT 一條路。**已被取代（2026-11-30）**：「只剩一條路」在技術上不再成立，OpenCode 已可透過本機登入的 Claude Code 使用 Claude 訂閱，但合規性未明，見下表 Claude 列；「明確允許的只有 OpenAI」這半句不變。**已被取代（2026-12-21）**：「明確允許的只有 OpenAI」也不再成立，Google 於 2026-12 開了為期 30 天的試行，讓個人 Google AI Ultra 訂閱在指定的第三方 coding agent 使用 Gemini 4，Pro 與 Plus 不在內，見下表 Google 列。**已被取代（2026-12-24）**：「Anthropic 明文禁止」也要改成「由 Anthropic 裁量」，見下表 Claude 列。

| 訂閱 | 給第三方 harness（OpenCode／OpenClaw 等）用 | 現況與依據 |
|---|---|---|
| ChatGPT Plus／Pro（Codex） | **允許** | 官方推「Sign in with ChatGPT」供第三方工具登入，另有「Codex for Open Source」計畫點名支援 OpenCode、Cline、pi、OpenClaw；額度受 Codex 本身用量上限約束。**強度**：部落格與計畫聲明，非契約條款，報導本身也如此提醒（[Manifest](https://manifest.build/blog/chatgpt-plus-tokens-third-party-harnesses/)、[explainx](https://explainx.ai/blog/openclaw-chatgpt-plus-pro-openai-anthropic-subscription-2026)、[OpenClaw OAuth 文件](https://docs.openclaw.ai/concepts/oauth)）。**2026-12-01 補一手**：[OpenAI 文件](https://developers.openai.com/siwc/token-sharing-open-source)明列開源與本機架設的 app 可經使用者同意使用 ChatGPT 方案額度，付費或遠端託管 app 要另填表；未寫合格方案。OpenBot 的實例見 [[Grok-Bot-與-OpenBot-搭配既有-coding-agent]] |
| Claude Pro／Max／Team | **禁止** | 2026-01-09 伺服器端先擋掉 OpenCode／Cline 的 OAuth；02-19 條款新增「Free/Pro/Max 的 OAuth token 不得用於第三方工具或 Agent SDK」；04-04 起訂閱額度正式不涵蓋第三方工具。要用得開 extra usage 按量計費或改 API key。**強度**：多家科技媒體轉述，條款原文本頁未直接核對（[DEV](https://dev.to/mcrolly/anthropic-kills-claude-subscription-access-for-third-party-tools-like-openclaw-what-it-means-for-3ipc)、[MLQ](https://mlq.ai/news/anthropic-ends-paid-access-for-claude-in-third-party-tools-like-openclaw/)、[Shareuhack](https://www.shareuhack.com/en/posts/opencode-anthropic-legal-controversy-2026)）。**已被取代（2026-11-30）**：「擋掉 OpenCode」已不完整，**技術可行、合規未明**。2026-10-30 的 [OpenCode v2.2.3 release](https://github.com/anomalyco/opencode/releases/tag/v2.2.3)起內建 Claude Agent provider，由使用者本機已登入的 Claude Code 呼叫模型；[Claude Agent 文件](https://github.com/anomalyco/opencode/blob/dev/services/site/src/docs/content/claude-agent.mdx)（該頁標 noindex）稱訂閱登入「your plan covers it」，這是 OpenCode 單方說法。條款面並未放行：[Anthropic 法務頁](https://code.claude.com/docs/en/legal-and-compliance)寫不允許第三方開發者提供 Claude.ai 登入、也不允許代使用者以 Free／Pro／Max／Ultra 憑證轉送請求，OAuth 僅供 Claude Code 與原生應用的一般使用；同頁又寫這不阻止使用者以自己的訂閱登入未修改的 Claude Code binary。[Agent SDK 文件](https://code.claude.com/docs/en/agent-sdk/overview)另寫除非事先核准，第三方產品不得提供 claude.ai 登入或額度。Anthropic 未明文背書此用法（四份皆一手，未實測）。**已被取代（2026-12-24）**：對使用者一律寫「禁止」已不準確，官方說法是**首選 API key，訂閱能否用由 Anthropic 裁量**。[Help Center 登入說明](https://support.claude.com/en/articles/13189465)寫訂閱額度是給自家應用的一般使用，第三方工具首選 API key 或 linked billing（在 app 內連結自己的 Console 組織，直接付費給 Anthropic）；Anthropic 可自行決定讓已開啟 usage credits 的付費訂戶使用某些第三方工具，並保留改從 usage credits 扣、而不從訂閱額度扣的權利，產生的費用由使用者負擔。偽裝身分、或試圖把第三方流量算進訂閱額度的工具仍被禁止，可能遭處置；開發者不得在自家產品提供 Claude.ai 登入也不變。哪些工具獲准、何時改扣 usage credits 都沒公布，[Agent SDK 方案說明](https://support.claude.com/en/articles/15036540)2026-06-15 的更新則寫第三方 app 用量目前仍從訂閱額度扣，兩篇不完全一致。所以主要風險是額外計費與裁量處置，用之前先檢查 usage credits 開關與每月上限（官方一手，未實測）。除了 OpenCode，[OpenClaw](https://docs.openclaw.ai/providers/anthropic) 也能重用本機 Claude CLI 的登入，但它的文件提醒：請求若被 Anthropic 視為第三方使用，可能改計額外用量，並出現 HTTP 400「Third-party apps now draw from your extra usage, not your plan limits.」（OpenClaw 對 Anthropic 行為的描述，文件自註 2026-12-23 查核，非 Anthropic 聲明） |
| Google AI Pro／Ultra（Gemini CLI OAuth；入口已由 Antigravity CLI 接手，見下節） | **禁止** | 2026-02 列為違反條款、03-25 起偵測強制執行，有付費 Ultra 用戶因此被停權；Gemini CLI 對 AI Pro／Ultra 的 Google 登入路徑已移除。**強度**：官方 gemini-cli 討論串為一手，其餘為媒體轉述（[gemini-cli #22970](https://github.com/google-gemini/gemini-cli/discussions/22970)、[Trending Topics](https://www.trendingtopics.eu/google-blocks-paying-ai-subscribers-using-third-party-openclaw-tool/)、[Syntackle](https://syntackle.com/blog/google-gemini-ai-subscription-with-opencode/)）。**已被取代（2026-12-21）**：「禁止」對 Ultra 不再全面成立。[Google 官方說明頁](https://aistudio.google.com/docs/google-ai-plan-in-other-apps)載明 30 天試行（到 2027-01-09）：個人 Google AI Ultra（本人訂閱，或付費的家庭方案管理者）可在名單內的第三方 coding agent 登入使用 Gemini 4，另給一份每月額度，不占 Gemini app、AI Studio、Antigravity 原有用量。名單含 OpenClaw、OpenCode、Pi 等，見該頁。Ultra 的 5x 與 20x 兩檔都能用，所以門檻是 5x 檔的 $100／月（價格出自 2026-05 的 [Google 官方部落格](https://blog.google/products-and-platforms/products/google-one/google-ai-subscriptions/)一手，訂閱前再看一次）。**Google AI Pro、Plus、Workspace、Education、Ultra for Business 都不適用**；在名單外的 app、非官方 plugin 或 proxy 使用，可能永久失去此功能。合資格 app、額度與試行期都可能再變，試行結束後是否延續官方未說。**強度**：Google 官方頁一手，未實測。**2026-12-24 補**（同一頁）：試行會不會延長仍沒寫，但已寫明每月額度用完或試行結束後，要繼續在第三方 app 用 Gemini 就改接 Gemini API key，並可領 Ultra 內含的每月 API credits（5x 檔 $40、20x 檔 $100）；為了試行才訂 Ultra 的人要先算這一筆。家庭方案的非付費成員即使自己另有 Ultra，授權時仍可能被擋。這條路徑的請求適用 Unpaid Services 條款，prompt 與程式碼可能被記錄並用於改進 Google 產品，機密程式碼不要走這裡 |

## 2026-09-09 補記：Antigravity CLI（agy）的合規用法與本機實測

上表 Google 那列的「Gemini CLI」已非現行入口：[2026-06-18 起](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/)個人方案與免費用戶改用 **Antigravity CLI**（指令名 `agy`）。禁止第三方 harness 借用訂閱額度的政策未因換入口而改變：Google 池的唯一入口仍是官方 CLI 本身。**已被取代（2026-12-21）**：個人 Ultra 在試行期內多了名單內第三方 agent 這條入口，Pro 仍只有官方入口，見上表 Google 列。**已被取代（2026-12-24）**：「唯一入口是官方 CLI 本身」「Pro 仍只有官方入口」都說得太窄。[Antigravity FAQ](https://antigravity.google/docs/faq) 明文允許透過支援的介面執行**未修改**的 Antigravity：用第三方 UI 經 ACP 驅動、從別的 harness 把它當工具或 subagent 呼叫、用 `agy -p` headless。例如 [T3 Code 就走 ACP，不需要 Ultra 試行](https://aistudio.google.com/docs/google-ai-plan-in-other-apps)。所以從 Claude Code 或 Codex 派工給 `agy` 是官方許可的用法，不限 Ultra。不允許的是把 Antigravity 的 OAuth token 直接放進第三方工具、修改或繞過官方 runtime、把它當成外部 agent loop 的模型代理，以及多人共用或轉售額度（官方文件一手，未實測）。

headless 模式 `agy -p` 在 pipe 下輸出正常（2026-09-09 於本機 v1.1.25 實測）——社群 issue #76 回報的 non-TTY 空輸出在此版本未重現，故專為繞過該 bug 的橋接工具未必需要。另有 `agy acp` 模式，讓 agy 可以被 ACP 前端（Zed、Obsidian 外掛、聊天 gateway 等）驅動，用 acpx 接時的設定坑見 [[訊息平台到-coding-agent-的獨立-gateway]]。

## 2026-09-09 補記：agy 生態的主流用法是「被派工」，不是「當調度中心」

盤點 GitHub 上 agy 相關專案（按 star 排序）後的一致訊號：**熱度最高的都是「從別的 agent 委派給 agy」**，把它當便宜快手用——[antigravity-for-claude-code](https://github.com/yuting0624/antigravity-for-claude-code)（319★）、[agy-staff](https://github.com/keli-wen/agy-staff)（123★，是這批裡少數明確支援 Codex 而非只支援 Claude Code 的）、[claude-antigravity-agents](https://github.com/markfulton/claude-antigravity-agents)（120★）。反之，把 agy 或其他 harness 當統一調度中心的專案，星數天花板約在 300 上下，且不少已數月未動。

**判讀**：真正的高星集中在**跨 harness 的技能庫**而非調度層——[wshobson/agents](https://github.com/wshobson/agents)（39.5k★，同一份 Markdown 供 Claude Code／Codex／Cursor／OpenCode／Copilot／Antigravity 消費）、[conductor](https://github.com/gemini-cli-extensions/conductor)（3.7k★，SDD）、[google/mantis](https://github.com/google/mantis)（1.1k★，安全 review）。這與 [[pi-workflow-編排-harness-與本-vault-分野]] 的定性一致：**編排職能持續被 harness 自身吸收，獨立編排層長不大**；決定「做什麼」的技能層才是生態實際累積的地方。（強度：GitHub star 與 push 日期為 2026-09-09 一手查得，但關鍵字檢索不可能窮盡；「主流用法」是分布觀察，非抽樣調查。）

**選型含意**：若目標只是消耗閒置的 Google 池額度，直接開官方 `agy` 即可，委派層、MCP bridge 與外部排程器多為不必要的中介——agy 自帶排程，worker 端本身就有「規律」能力。

**對推薦的影響**：OpenCode Go 是 OpenCode 自家託管方案、本來就不借別家訂閱，「跑量選 OpenCode Go」不受影響。但「Claude Pro 綁第三方 harness」這條路已關，Claude 訂閱只能在 Claude Code／官方 app 內用；想在 OpenCode 裡跑 Claude 得走 API 按量，或訂 OpenCode Go 用其清單內的 Claude Haiku 5.5（2026-10-13 [官網](https://opencode.ai/go)一手、未實測；僅 Haiku 等級，Sonnet／Opus 仍需 API）。**已被取代（2026-11-30）**：另有第三條路，OpenCode 的 Claude Agent provider 可經本機 Claude Code（需 2.1.248 以上）使用 Claude 訂閱，模型清單來自 Claude Code（[Claude Agent 文件](https://github.com/anomalyco/opencode/blob/dev/services/site/src/docs/content/claude-agent.mdx)範例為 `claude-agent/opus#high`），「只能在 Claude Code／官方 app 內用」「Sonnet／Opus 仍需 API」技術上不再成立；但合規性未獲 Anthropic 明文背書，見上表 Claude 列，未實測。GitHub Copilot、xAI 等其他家未查。

## 2026-11-09 覆核：三家高階方案重組（Claude／ChatGPT／xAI）

2026 年 9–10 月三家都動了高階方案，方向一致：最高主力檔收斂在 $200 附近（Claude Ultra、X Ultra、ChatGPT Pro 200），用量限制越來越以「週總量」為主。

### Claude：只有 Ultra 取消 5 小時限制

使用者問「Claude 是不是沒有 5 小時限制了」，答案是**只有 $200 的 Ultra 已驗證帳號沒有，其餘方案都還有**（[官方定價頁](https://claude.com/pricing)一手、高信心）。

- **取消的是節奏，不是總量**：週上限沒動，一週能用的總量不變，只是不用再每 5 小時被打斷。
- **怎樣算「已驗證」**：Anthropic 依帳號與付款紀錄自動驗證，沒列更細的條件；驗證完成前先套暫時的 5 小時限制，驗證後自動移除，使用者不用做任何事；結帳時驗證手機號碼是另一步、不會移除限制。Settings > Usage 看不到「Current session」條即已驗證（[Help Center](https://support.claude.com/en/articles/17728952)一手，2026-12-18 讀取）。
- **$20 與 $100 之間沒有個人方案（2026-12-18 覆核）**：想落在中間有兩條路。一是 Pro 開 [usage credits](https://support.claude.com/en/articles/12429409-extra-usage-for-paid-claude-plans)，超出方案額度後按標準 API 費率計費，可自訂每月花費上限。二是 [Team 的 Standard seat](https://support.claude.com/en/articles/9266767-what-is-the-team-plan)，每個 session 的額度是 Pro 的 1.25 倍，但至少要 2 人（兩份皆一手）。ChatGPT 個人方案同樣沒有中間檔，Plus 要多用只能另買 credits（[chatgpt.com/pricing](https://chatgpt.com/pricing) 一手）。
- **會跑自動化腳本的人，比較 Pro 與 Max、訂閱與 API 時要把附贈的 API credits 算進去**：Max 以上每月附 Claude API credits，可用於自己的 API key 跑的 `claude -p`，不能用於互動式 Claude Code；Pro 沒有（[Help Center](https://support.claude.com/en/articles/17154008)一手，2026-12-24 讀取，未實測）。

### ChatGPT：Pro 沒有 5 小時限制

- **用量窗口依方案不同（2026-12-18 覆核）**：使用者問「Codex 的 5 小時限制還在嗎」，答案是 **Plus 與 Business Standard 還有，Pro 三檔（$100／$200／$500）與 Business Premium 沒有、只剩週額度**。依據是 [Help Center「Using Codex with your ChatGPT plan」](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan)原句「On Plus and Business Standard, shared usage has both five-hour and weekly limits. On Pro and Business Premium, only the weekly limit applies.」（一手、高信心）。Free／Go 的窗口，該頁與[官方定價頁](https://learn.chatgpt.com/docs/pricing)都沒寫。與 Claude 對照：兩家都是高價檔才拿掉 5 小時窗口，週額度都還在。
- **ChatGPT 與 Codex 共用一份額度（2026-12-18 覆核）**：Pro 與 Business 已共用，Plus 推出中、部分帳號還沒看到，所以在 ChatGPT 用較高推理、Voice、產圖也會吃掉 Codex 的額度（[Using Codex with your ChatGPT plan](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan)、[Managing usage with GPT-6 Astra in ChatGPT and Codex](https://help.openai.com/en/articles/20001516)，Help Center 一手、高信心）。**未證實**：第三方部落格稱額度改以 token 計、Pro 自 12-14 與 Plus 自 12-15 起推出；官方兩頁只說額度不對應固定則數，沒寫單位也沒寫日期（搜尋摘要轉述、未回讀原文，低信心）。
- **Pro 與 Business 附的 OpenAI API credits 不能拿來續跑 Codex**：不能用於以 API key 跑的 Codex，也不會增加 ChatGPT／Codex 額度，對象是同時要寫 API 應用的人；Plus 沒有（[OpenAI 文件](https://developers.openai.com/api/docs/guides/chatgpt-api-credits)一手，2026-12-24 讀取，未實測）。

### xAI：改賣 X Subscription，Grok 與 Cursor 綁在一起

- **$8 的 Plus 不是完整的 Cursor（Grok Build）**：[X Subscription](https://x.ai/news/x-subscription) 一份訂閱同時涵蓋 Grok、Cursor 與 X 權益，但 Plus 只能用自家模型，第三方模型與 Cloud Agents 等從 Premium $30 起才有；而且 Premium 以上用 Claude／GPT 也不吃方案額度，從第一次請求就按 API 牌價扣 prepaid credit（[方案與模型表](https://docs.grok.com/build/agents-window/models-and-pricing)官方一手，2026-12-24 讀取，未實測）。
- **2026-12-14 補記：改名與評價**（二手評測站加 Wikipedia，未實測）：據 [Wikipedia](https://en.wikipedia.org/wiki/Cursor_(code_editor))，Cursor app 已於 2026-11-30 改名 **Grok Build**，12-07 起 Slack／GitHub 改用 `@Build` 呼叫。各評測站仍肯定編輯器本身（Tab 補全、多檔 agent、cloud agents、Bugbot），評分約 4.0–4.2/5（[Hackceleration](https://hackceleration.com/labs/review/cursor)、[AImiracle](https://www.aimiracle.ai/ai-tool-review/cursor-ai-review)）。負評集中在計費與歸屬：新方案的 Claude／GPT 要另按 API 價付費，被說成「付兩次錢」；舊 Pro 用戶從 $20 調到 $30 時沒收到通知；客服先由 AI 回覆、退款難；還有人說改名正是轉走的時機（[CodeMySpec](https://codemyspec.com/blog/cursor-review-2026) 引論壇與 HN，2026-12-11 更新）。據 AImiracle，Trustpilot 評分 1.5/5（337 則），未附連結。OpenAI 模型去留說法互相矛盾：AImiracle（10-05）說 11-12 下架，CodeMySpec 說 12-02 已撤回下架；兩者都未查一手來源，勿引用。**已被取代（2026-12-24）**：現況可確定 GPT 模型仍可用，[Grok Build 官方模型表](https://docs.grok.com/build/agents-window/models-and-pricing)仍列 OpenAI 的 GPT-6 系列（一手），限 Premium 以上並另外計費；11 至 12 月間下架與撤回的經過仍只有二手說法，勿引用。搜尋摘要中「單日 $1,500」「每天 $20–30」在讀到的原文裡找不到，勿引用。

**對推薦的影響**：主推薦不變。xAI 經 X Subscription 也成了「訂閱綁 coding agent（Cursor／Grok Build）」的一家，但本頁三方比較未納入、未實測；要評估得另查 Grok 模型在 Cursor 的實際表現。

## 2026-12-14 補記：GitHub Copilot 改成 AI Credits 計費

2026-06-01 起，GitHub Copilot 各方案從 premium requests 改為依所選模型的 token 單價扣點，額度與單價見[計費說明](https://docs.github.com/en/copilot/concepts/billing-and-usage/individuals/billing)（官方一手，未實測扣點）。

- **未證實（勿引用）**：第三方定價站說 Max 新訂閱在 2026-06 暫停，官方頁沒有這句；年繳價格在官方頁也沒查到。
- **改制後評價（2026-12-14 查，僅二手報導、未讀到開發者原帖）**：普遍負面，主要不滿是**難預估費用**。[evermx](https://evermx.com/case/github-copilot-metered-billing-backlash-june-2026)（2026-06-04）轉述 Reddit／X 個案：Pro+ 用戶兩小時用掉約 8% 月額度、一次修改要求花掉超過 $6、一輪 session 用掉約 16% 月額度。[yet-another-changelog](https://www.yet-another-changelog.ai/changelog/github-copilot-usage-based-billing-ai-credits-max-plan) 稱重度 agent 用戶實際成本約為舊制的 10–50 倍，但沒附來源，屬單方說法；GitHub 官方[社群討論串](https://github.com/orgs/community/discussions/192948)收到大量倒讚。辯護方說法：補全仍不限量，輕度用戶不受影響；用量差異大時按量計費比較公平（[GAPVelocity](https://www.gapvelocity.ai/blog/github-copilots-new-usage-based-billing-what-changed-why-developers-are-upset-and-what-it-means)）。GitHub 的回應是補預算、用量報表、折扣與 Max 檔，沒有撤回改制。搜尋摘要中「單次請求 622.97 credits」在讀到的原文裡找不到，勿引用。

## 三、依用途的經濟實惠推薦

- **寫程式（要品質最穩、最省心）** → **Claude Pro $20**（綁 Claude Code）。
- **寫程式（預算優先、能接受開源模型）** → **OpenCode Go $10**，CP 值最高；複雜任務品質不如頂級閉源模型。
- **寫程式（已在 OpenAI 生態）** → **ChatGPT Plus $20**，Codex + 聊天一魚兩吃。
- **併用玩法** → OpenCode Go（跑量）+ Claude Pro（硬任務攻堅），約 $30/月涵蓋「便宜跑量 + 頂級攻堅」。Go 的模型清單納入閉源模型後，併用的必要性略降。
- **一般聊天/寫作** → 任一 $20 訂閱即足，省錢用 ChatGPT Go $8 或 Google AI Plus $4.99（台灣能否訂到此檔未確認，見第一節）。
- **大量自動化（API 按量、成本敏感）** → 走 API 用各家的經濟型模型，單價回官網查（[OpenAI](https://developers.openai.com/api/docs/pricing)、[DeepSeek](https://api-docs.deepseek.com/quick_start/pricing)、[Gemini](https://ai.google.dev/gemini-api/docs/pricing)）。留意舊模型名稱：grok-4-fast 退役後沿用舊名不會報錯，而是轉到較貴的 grok-4.3 計費，會在不知情下多付錢（[xAI 遷移文件](https://docs.x.ai/developers/migration/may-15-retirement)一手，未實測）。
- **2026-12-14 補記：網路上的訂閱組合推薦**（三篇部落格，單一作者意見、非調查）：三篇共識是先選 Claude 或 ChatGPT。寫程式只訂一家時，首選 Claude Pro（年繳每月約 $17），其次 Copilot Pro $10、ChatGPT Plus $20；重度使用者推薦 ChatGPT Pro 100 + Claude Max，理由是兩家的週額度分開計算，一家用完可以換另一家（[Flavio Copes](https://flaviocopes.com/best-value-ai-subscription/)，2026-12-13 更新）。Grok 方面，[MemoryPlugin](https://blog.memoryplugin.com/best-ai-subscriptions/)（2026-11-15）說 X Premium $30 只值得為 Grok Bot 而訂，且 Grok Bot、Grok 聊天與 Grok Build 共用週額度；Flavio 也是為 Grok Bot 訂 Premium，並說 Grok Build 12-02 起加入 GPT-6，但新方案仍要另按 API 價付費。便宜的第二家可選 GLM Lite $18 或 OpenCode Go $10（[Agentpedia](https://agentpedia.codes/blog/best-ai-coding-plans-claude-max-chatgpt-pro-glm-kimi-minimax-2026)，2026-11-25）。

## 注意事項

- **時效**：LLM 定價與方案迭代極快（模型名單、額度、價格每月都可能變），OpenCode Go 模型清單尤其常換——下手前看一次官網當下版本。
- **信心分級**：訂閱定價多有官方一手佐證（高），其餘主張的強度就地標註。研究中多筆過時數字（如某些免費層模型代號、舊 DeepSeek 促銷價、MiniMax 最便宜宣稱）已在對抗驗證被否決、排除。
- **台灣在地**：實際結帳可能加課 5% 營業稅、Apple/Google 內購加成與匯差，帳單會略高於美元牌價的換算值。

**官方查價**：[claude.com/pricing](https://claude.com/pricing)、[chatgpt.com/pricing](https://chatgpt.com/pricing)、[opencode.ai/go](https://opencode.ai/go)、[ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)。

## 關聯

- [[Claude-Code-記憶系統六層比較]] ——同屬 coding agent 生態；該頁比較 Claude Code 等記憶方案，本頁比較其訂閱與競品的取捨，合看能同時掌握「選哪個 agent」與「選哪套記憶方案」兩個決策軸
- [[Context-優先與多-agent-的適用邊界]] ——該頁給的是相對成本：多 agent 的 token 用量約為[一般聊天的 15 倍](https://www.anthropic.com/engineering/multi-agent-research-system)、[單一 agent 的 3 到 10 倍](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them)（Anthropic 內部資料），本頁談訂閱與 API 怎麼選，兩頁合成「要不要堆 agent／錢怎麼花」的成本決策
- [[AI-自主工作流的實證檢驗]] ——該頁 token 經濟性一節承認多 agent 的成本倍率，本頁接著談這筆用量該用哪種訂閱或 API 付
- [[Jev-與-System-One-模型]] ——本頁是「訂閱制與 coding agent 怎麼買」，該頁是應用內決策點的 per-token 單價（input $0.042/M、output 免費）；兩頁共通的警告是官方定價為快照、變動極快，且掛牌價不等於帳單（該頁另記經 OpenRouter 是否另有 per-decision 計費未明，以及平台儲值手續費）
- [[四套-coding-agent-能力差異對照]]——四家能力矩陣；其「訂閱／登入」列補了一個本頁該注意的細節：pi 文件稱 Claude Pro／Max 可登入但走 extra usage 按 token 計費、不吃 plan 額度，OpenCode 文件則直接引 Anthropic 禁止條款下架該 plugin（**已被取代（2026-11-30）**：OpenCode v2.2.3 起內建 Claude Agent provider，經本機 Claude Code 使用訂閱；技術可行、合規未明，見該頁）。pi 那半句也**已被取代（2026-12-21）**：pi 現行訂閱文件已不列 Claude Pro／Max，見該頁訂閱／登入列。這句更正本身也**已被取代（2026-12-24）**：只是文件不列，pi 那半句在產品行為上仍成立。[v1.11.0](https://github.com/earendil-works/pi/blob/v1.11.0/packages/ai/src/providers/anthropic.ts) 仍有 Claude Pro／Max 訂閱登入，[登入後的警告](https://github.com/earendil-works/pi/blob/v1.11.0/packages/coding-agent/src/modes/interactive/interactive-mode.ts)仍寫走 extra usage、按 token 計費、不算方案額度（原始碼一手，未實測）。
- [[Coding-agent-指示檔與規則載入機制對照]]——本頁算錢與額度能否帶到第三方 harness；該頁是換 harness 時 `~/.claude/rules/` 這類規則檔能不能帶走的機制面（Codex／OpenCode／pi 都沒有 glob 條件載入）。
- [[pi-與-OpenCode-v2-比較]] ——本頁只算錢，該頁比 OpenCode 與 pi 兩套第三方 harness 的能力取捨；「Codex for Open Source」支援清單兩頁共用
- [[ChatGPT-Dots]] ——官方稱常駐 agent 在 Plus、Pro 與所有 Business 方案都[全球可用](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/)，不必為了 dot 升級到 Pro；但 [Dots 文件](https://learn.chatgpt.com/docs/dots)仍寫 Plus 分批推出，合格帳號可能還沒看到（2026-12-24，皆官方一手）。dot 在 Codex 啟動的任務吃同一份 Codex 額度
