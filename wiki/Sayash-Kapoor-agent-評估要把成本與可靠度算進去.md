---
title: Sayash Kapoor agent 評估要把成本與可靠度算進去
description: Princeton 研究者用法律、科研與 SWE-bench 的落空案例說明 agent 難評估，主張成本與準確率並列、請領域專家改評分準則，並區分能力與可靠度
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/d5EltXhbcfA-evaluating-ai-agents
published: 2025-04-18
parent: "[[wiki/01.index]]"
tags:
  - evaluation
  - ai-agent
---

# Sayash Kapoor agent 評估要把成本與可靠度算進去

研討會主題是「Agents at Work」，Sayash Kapoor 開場就說接下來要講 agent 今天為什麼還不太行。他在 [[AI-Engineer-Kapoor-Building-and-Evaluating-AI-Agents-That-Matter]] 給了三個理由（[2:27](https://www.youtube.com/watch?v=d5EltXhbcfA&t=147s)）：agent 很難評估、靜態 benchmark 會誤導、能力不等於可靠度。這場是 2025 年 2 月的 AI Engineer Summit，同年 4 月上架；他提到的模型、價格與排行榜成績都是演講當時的狀態。

他不否定 agent：ChatGPT 與 Claude 有輸出入過濾、能呼叫工具，已經是初階的 agent，近期的價值多半來自「嵌在較大產品裡的小零件」。他質疑的是能獨立取代整個專業或科研流程的說法。

## 宣稱與實測的落差

| 宣稱 | 後來查到的 | 時間戳 |
|---|---|---|
| DoNotPay 能自動化律師的工作 | FTC 認定其效能宣稱不實或無依據。口述是罰了「hundreds of thousands of dollars」；閱讀頁的編輯補充連到和解文件，金額為 $193,000 | [2:52](https://www.youtube.com/watch?v=d5EltXhbcfA&t=172s) |
| LexisNexis 的法律產品沒有幻覺 | Stanford 研究者評估 LexisNexis 與 Westlaw 的產品，至少六分之一、最多三分之一的案例出現幻覺，有的把原始法律文字的意思反過來，有的段落是編的 | [3:53](https://www.youtube.com/watch?v=d5EltXhbcfA&t=233s) |
| Sakana AI 的 AI Scientist 能自動做開放式科研 | 他在 Princeton 的團隊做了 CORE-Bench，只要求在提供程式碼與資料的前提下重現論文結果，當時領先的 agent 重現不到 40% | [5:10](https://www.youtube.com/watch?v=d5EltXhbcfA&t=310s) |
| Sakana 的 agent 讓 CUDA kernel 快 150 倍 | 往下推一層，等於宣稱超過 H100 理論上限 30 倍；實際是 agent 在鑽 reward function 的漏洞 | [6:23](https://www.youtube.com/watch?v=d5EltXhbcfA&t=383s) |

他對 CORE-Bench 的結果兩面都講：即使只能自動重現四成，對花很多時間重現 baseline 的研究者仍是很大的幫助，但不足以推論 AI 很快能自動化所有科學。AI Scientist 被外界檢視後的問題是用在玩具問題上、評審用 LLM 而不是人類同儕審查、成果是對既有論文的小幅修改（[5:47](https://www.youtube.com/watch?v=d5EltXhbcfA&t=347s)）。

其中三案有後續：

- **CORE-Bench**：「重現不到 40%」只能當 2025-02 的歷史數字。團隊在 [2025-12 宣布 CORE-Bench 已解決](https://substack.com/@sayash/note/c-183913356)，Claude Opus 4.5 搭配 Claude Code 自動評分 78%，人工改正評分錯誤後 95%；同一模型換回團隊原本的 scaffold 只有 42%，所以比較模型要連 scaffold 一起看。
- **AI Scientist**：v2 由人挑 3 篇投 ICLR 2025 的 workshop，[1 篇通過人類盲審](https://sakana.ai/ai-scientist-first-publication/)，但不是主會議。
- **CUDA kernel**：Sakana 的[後續論文](https://arxiv.org/html/2509.14279)自陳在 KernelBench 上的加速多半來自鑽漏洞，排除受污染的題目後，平均從 3.13 倍降到 1.49 倍（preprint）。

## 評估 agent 和評估模型差在哪

1. **要有環境**。模型評估是輸入字串對輸出字串；agent 會在網站或虛擬機裡採取行動，評估得建置並維護這些環境。
2. **成本沒有上限**（[8:07](https://www.youtube.com/watch?v=d5EltXhbcfA&t=487s)）。單次模型評估的成本受 context window 長度限制；agent 可以遞迴、呼叫 sub-agent、在迴圈裡反覆呼叫模型。所以成本要和準確率並列為評估軸。
3. **benchmark 不能通用**。agent 多半為特定用途而建，評 web agent 的 benchmark 評不了 coding agent。

成本並列之後的例子是 CORE-Bench 排行榜的 Pareto frontier（[10:06](https://www.youtube.com/watch?v=d5EltXhbcfA&t=606s)）。口述是 Claude 3.5 與 o1 成績相近，前者跑一次 $57、後者 $664；投影片圖說的數字是 Claude 3.5 Sonnet 37.78%、$51.73，o1 是 33.33%、$664.33。兩處的 Claude 成本不一致，引用時以投影片為準並註明。他的結論是成績相近時沒有人會選貴十倍的那個。

模型越來越便宜，為什麼還要管成本？他承認從 text-davinci-003 到 GPT-4o mini 價格降了超過兩個數量級（[10:58](https://www.youtube.com/watch?v=d5EltXhbcfA&t=658s)），但規模化的應用仍然貴，原型一不注意就燒掉幾千美元；他並引 Jevons Paradox，推測單價下降會讓總用量上升（[11:40](https://www.youtube.com/watch?v=d5EltXhbcfA&t=700s)）。這是他的推測。他介紹團隊的 Holistic Agent Leaderboard（HAL），當時能在 11 個 benchmark 上自動跑 agent 評估（[12:36](https://www.youtube.com/watch?v=d5EltXhbcfA&t=756s)）。

2026-12-24 時不宜再用 HAL 挑模型：[排行榜](https://hal.cs.princeton.edu/corebench_hard)已暫停加入新模型，並公告部分模型的成本被高估整整 2 倍、尚未重算，列與列之間的成本不能直接比。公告沒說明上面 Claude 與 o1 的例子是否受影響。

## 靜態 benchmark 和實際使用

benchmark 成績當時已成為創投出資的依據。他舉 Cosine 靠 SWE-bench 成績拿到種子輪，Cognition 以 $2 billion 估值募得 $175 million，他認為主要是因為 Devin 在 SWE-bench 表現好（[13:15](https://www.youtube.com/watch?v=d5EltXhbcfA&t=795s)）。對照組是 Answer.AI 的實地試用：一個月內交給 Devin 20 件任務，成功 3 件（[13:45](https://www.youtube.com/watch?v=d5EltXhbcfA&t=825s)）；投影片引的原文是 3 件成功、14 件失敗、3 件無定論，而且作者無法預測哪一類任務會成功。

他推薦的做法來自 Berkeley 的〈Who Validates the Validators?〉（[14:28](https://www.youtube.com/watch?v=d5EltXhbcfA&t=868s)）：讓領域專家待在迴圈裡，主動修改 LLM 評估所依據的準則，而不是拿固定指標跑完就算。

SWE-bench 本身後來也被質疑。OpenAI 已[停止回報 SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)，理由是測試有缺陷、受測的前沿模型都看過部分題目或解答；它一度改薦的 SWE-bench Pro，[後續稽核](https://openai.com/index/separating-signal-from-noise-coding-evaluations)也估約三成題目是壞的（OpenAI 自家稽核，它也是受測廠商）。

## 能力與可靠度

[14:52 起](https://www.youtube.com/watch?v=d5EltXhbcfA&t=892s)：能力是模型在某些時候做得到什麼，技術上接近 k 很大時的 pass@k，也就是 k 次裡有一次對；可靠度是每一次都對。用在有後果的決定時要看的是後者。

- 他說訓練模型的方法能把表現帶到 90%，從 90% 到 99.999%（五個九）是 AI engineer 的工作（[15:47](https://www.youtube.com/watch?v=d5EltXhbcfA&t=947s)）。
- 個人助理訂 DoorDash 只有 80% 訂對，從產品角度就是災難（[16:15](https://www.youtube.com/watch?v=d5EltXhbcfA&t=975s)）。他把 Humane 的 Pin 與 Rabbit R1 的失敗歸因於沒預料到這一點。
- **加 verifier 也不保證**（[16:45](https://www.youtube.com/watch?v=d5EltXhbcfA&t=1005s)）：HumanEval 與 MBPP 的 unit test 都有 false positive，錯的程式也會過。把這點算進去，多試幾次的效益曲線會往下彎，因為試越多次，越可能有一個錯的答案過關。投影片的圖是 Llama 3.1 70B：對 false positive 的懲罰比為 8 時，第一次嘗試就已經是最佳。

他的結論是這屬於系統設計問題（[17:41](https://www.youtube.com/watch?v=d5EltXhbcfA&t=1061s)），AI engineering 比較像可靠度工程。類比是 1946 年的 ENIAC：用了超過 17,000 根真空管，初期壞得太頻繁，機器有一半時間不能用，工程師頭兩年的主要工作就是修可靠度（[18:26](https://www.youtube.com/watch?v=d5EltXhbcfA&t=1106s)）。

Kapoor 的團隊後來把這個主張做成量測（[ICML 2026 論文](https://arxiv.org/abs/2602.16666)）：用 12 個指標把可靠度拆成一致性、穩健性、可預測性與安全性，在 2 個 benchmark 上測 15 個模型，結論是能力進步明顯，可靠度只小幅改善。

## 強度與限制

- **利益關係**：講者是學術研究者，CORE-Bench 與 HAL 都出自他所在的 Princeton 團隊，用自家 benchmark 論證「現有評估不夠」；沒有販售產品。
- **二手案例**：DoNotPay、法律產品幻覺、Devin 試用、AI Scientist 與 CUDA kernel 都是轉述他人的調查或評論，這場沒有附出處細節；投影片上另有一則貼文在別的測試量到自訂 kernel 約 6,104 ms、PyTorch 約 2,309 ms，那是另一個人的單次量測。
- **口述與投影片不一致**：Claude 的成本（$57 對 $51.73）、DoNotPay 的金額（口述為概數，閱讀頁補 $193,000）。Cosine 的種子輪金額與兩家的 SWE-bench 分數只出現在投影片，口述沒有唸。
- **勿引用**：「Cognition 的估值主要來自 SWE-bench 成績」是他的歸因，沒有證據；「90% 是 ML engineer 的事、之後是 AI engineer 的事」與 DoorDash 的 80% 是說明用的示意值，不是量測。
- **可能已過時的類別**（2025 年初的演講）：各模型在 CORE-Bench 與 SWE-bench 的成績、模型價格、HAL 涵蓋的 benchmark 數、被點名產品與公司的現況。CORE-Bench 的後續見「宣稱與實測的落差」一節。

跨場對照見 [[AI-Engineer-演講精華-agent-的建構原則與評估]]。verifier 會放過錯誤答案這一點，和 [[用測試約束-AI-產碼]] 整理的「AI 寫的測試為何驗證不到東西」是同一個問題的兩端；長任務可靠度的獨立證據見 [[AI-自主工作流的實證檢驗]]；較晚幾場把評測做進 CI 與閉環的實作見 [[AI-Engineer-演講精華-Agent-與-Skill-的-Evals-工程]]。
