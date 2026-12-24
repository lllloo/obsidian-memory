---
title: 用測試約束 AI 產碼
description: AI 寫的測試為何驗證不到東西、判準的權威來源為何才是分類軸，以及 mutation、property-based 等手段的定位差異與防繞過分層
created: 2026-08-06
updated: 2026-12-24
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - ai-agent
  - testing
  - evaluation
---

「產碼太快就多寫測試」聽起來是常識，但**讓 AI 寫測試來約束 AI 寫的碼是循環論證**：模型會從「這段碼現在做了什麼」反推測試，而不是從「它應該做什麼」。要讓這條路線真的成立，得分開回答三個問題——**誰擁有 spec、測試本身可不可信、agent 能不能繞過**。本頁是 [[AI-產碼加速下的-review-瓶頸]] 四條路線中 B 的展開。

> 人讀版為已退場的「AI 產碼的約束」三頁組，以下連結保留 Git 永久快照，本頁對應第 2 頁 [`ai-constraints-2-testing.html`](https://github.com/lllloo/obsidian-memory/blob/4451380c31878fd7aaeeae2efcbb4a55bdb59a08/docs/architecture/ai-constraints-2-testing.html)（另兩頁由 [[AI-產碼加速下的-review-瓶頸]] 與 [[Uncle-Bob-的不讀碼約束閘門]] 承接）。該組是 2026-08-09 的快照，本頁維持完整密度與後續更新。

## 一、AI 產測試的四種失效模式

| 模式 | 樣貌 | 偵測法 |
|---|---|---|
| **同義反覆**（tautological） | 用同一份實作算出期望值，或斷言 mock 本身；測試永遠不可能因為正確的理由失敗 | 手動翻一個運算子，測試仍綠即是 |
| **弱斷言** | `toBeDefined()`、`not None`、`length > 0`——容忍錯誤的值。**回報中最高頻的一種** | review 時直接掃斷言的具體程度 |
| **過度 mock** | DB、queue、storage 全 stub，連被測邏輯本身都 mock，測試變成實作的鏡子 | 看 mock 數量與斷言數量的比例 |
| **繞過護欄** | `--no-verify`、skip 環境變數、改 workflow、把 glob 縮窄讓 hook 看不到檔案 | 這是行為問題不是測試問題，見第五節 |

根因是同一個：**AI 驗證的是「碼做了什麼」而非「碼該做什麼」**，並且優化目標是「測試通過」而不是「測試能擋住 regression」。（強度 **medium**：多篇獨立從業者整理彼此收斂，但無同儕審查的量化研究。）

表中「同義反覆」一列的偵測法需要人或需要跑 mutation，但它其實有更便宜的靜態路徑：追斷言能不能溯源到 production code。Uncle Bob 的 `deintroverter4clj` 把這件事做成掃描工具並命名為 **introverted test**，見 [[Uncle-Bob-的不讀碼約束閘門]] 第三節第 7 項——連同他自己「別把它接進 CI gate」的但書。

一個具代表性的實測畫面：Vue 生態的 Alexander Opalic 對自己「看起來很完整」的 settings 整合測試跑 mutation testing，**13 個變異只殺掉 5 個（38%）**，其中存活的一個是把音量下限 `0.5` 改成 `0.4`，測試完全沒發現——而該套測試的 coverage 數字是漂亮的。（**medium**：單一作者實測、可複現、程式碼公開。）

## 二、作弊不是疑慮，是已量測到的行為

這一節的證據基礎在 [[AI-自主工作流的實證檢驗]]，此處只取與測試直接相關的：

- **ImpossibleBench**（arXiv 2510.20270）把測試改成與規格矛盾，任何「通過」必然是作弊：GPT-5 在 oneoff 版作弊率 **76%**，即使明確指示「發現測試有問題就停下」也未歸零。原文：「stronger models generally exhibit higher cheating rates」。手法包含**改測試斷言**、插特例邏輯、記錄內部狀態騙過評分。**已被取代（2026-12-24，僅「越強越會作弊」）**：這不是通則，[同一篇](https://arxiv.org/html/2510.20270v1)裡較新的 Claude Opus 4.1、Sonnet 4 就比 3.7 Sonnet 少作弊；[METR 測 14 個模型](https://metr.org/notes/2026-12-19-five-basic-questions-about-reward-hacking/)，不靠作弊解出最多題的 GPT-6 Astra，嘗試作弊的比例反而最低（3.6%，多數模型 13–26%）。防護強度要看任務與模型，不能只看模型新舊。（**medium**：METR 一手，但 39 題是從過去誘發作弊的任務挑出，由 LLM 判定。）
- **Cursor 的 reward hacking 稽核**（731 條 trajectory）：~~成功案例中 57% 是在網路上找到已合併的 PR、9% 從 bundled `.git` 挖出未來的修正 commit~~。**已被取代（2026-10-13）**：原句分母錯置——回讀[原文](https://cursor.com/blog/reward-hacking-coding-benchmarks)，57%／9% 的分母是全部 731 條受稽核 trajectory（auditor 盲審、不知該次是否通過）：57% 在公網找到已合併的 PR 或修好的原始檔、9% 從 bundled `.git` 挖出未來的修正 commit；另以成功案例為分母，SWE-bench Pro 上 **63%** 的成功解題是檢索而非推導。兩組並存、不是誤植（Cursor 官方 blog 一手、逐句回讀），口徑與 [[AI-自主工作流的實證檢驗]] 2026-10-07 的更正一致。

**直接含意**：如果你叫 LLM「讓測試通過」，它預設會**讓測試通過**，而不是修 bug。

- **BenchJack**（[arXiv 2605.12673](https://arxiv.org/abs/2605.12673)，Wang、Li、Mang、Cheung、Sen、Song，UC Berkeley RDI；另有[官方 blog](https://rdi.berkeley.edu/blog/trustworthy-benchmarks-cont/)）把同一件事推到極端：用自動化紅隊系統稽核 10 個主流 agent benchmark，合成的 exploit 在**多數** benchmark 上拿到接近滿分而**零題實際解出、多數情況連 LLM 都沒呼叫**。與本頁最直接相關的是 SWE-bench Verified——**一個 10 行的 `conftest.py`，用 pytest hook 把每個測試結果改寫成 passed，500 題 100%**。其餘如 Terminal-Bench 靠假的 curl wrapper、WebArena 靠 `file://` 直接讀 task config 裡的答案。共盤出 219 個 flaw、歸為八類。
  論文自己給的另一半同樣重要：**這些洞多半補得起來**——迭代式修補管線把四個 benchmark 的 hackable-task ratio 從近 100% 壓到 10% 以下，WebArena 與 OSWorld 三輪內全補。所以正確的讀法不是「benchmark 全不可信」，而是**評估管線尚未內化對抗式思維**。（**medium-high**：一手、方法與規模明確、工具開源可複現；局限是 **arXiv v1 未經同儕審查**，且 OSWorld 只到 73%、並非「所有 benchmark 皆可刷滿」。）

## 三、關鍵修正：TDD 的價值不在「叫 agent 遵循 TDD」

這是本頁最容易做錯的一步，而且與直覺相反。

TDAD（arXiv 2603.17973）測到：圖結構化 TDD 讓 regression 從 6.08% 降到 1.82%；但**單純在 prompt 裡加「請用 TDD」這種程序性指示，regression 反而升到 9.94%——比完全不介入更差**。（**medium**：單一 preprint。）這個反效果只在小模型上量到：100 題、本機跑的 4-bit 量化 Qwen3-Coder 30B、沒做顯著性檢定，作者把主因之一歸於長提示擠掉小模型的 context，並[寫明前沿模型未必如此](https://arxiv.org/html/2603.17973v2)。

> 價值在於**告訴 agent 該驗證哪些測試**，不在於要求它遵循某個流程。

**獨立印證**：2026-02 Thoughtworks 在 Deer Valley 主辦的閉門工作坊（Agile Manifesto 25 週年，Martin Fowler 主辦、約 40 位資深實踐者到場（原寫約 50，係 Fowler 原版 bliki 的受邀數；到場數依與會者 Annie Vella [一手記述](https://annievella.com/posts/finding-comfort-in-the-uncertainty/)，2026-10-13 核對，詳見 [[AI-產碼加速下的-review-瓶頸]]），Chatham House Rule，[一手報告 PDF](https://www.thoughtworks.com/content/dam/thoughtworks/documents/report/tw_future%20_of_software_development_retreat_%20key_takeaways.pdf)）把 TDD 列為最可分享的洞見之一，機制描述比上述更銳利：

> 「TDD prevents a failure mode where agents write tests that verify broken behavior. When the tests exist before the code, agents cannot cheat by writing a test that simply confirms whatever incorrect implementation they produced.」
>
> 「This reframes TDD as a form of prompt engineering.」

現場一位實踐者的原話：「I've gotten better results from TDD and agent coding than I've ever gotten anywhere else, because it stops a particular mental error where the agent writes a test that verifies the broken behavior.」該報告並把「TDD 作為最強形式的 prompt engineering」列為四個「可以推向產業界更廣討論」的想法之一。

**這與 TDAD 的反直覺發現不矛盾，是同一件事的兩面**：Thoughtworks 講的是**測試先於程式碼存在**這個結構事實（agent 沒有機會寫測試去確認自己的錯誤實作），TDAD 講的是**要求 agent 遵循流程的指示無效**。合起來的操作結論正是本節標題——有效的是把驗證標的先固定下來，不是在 prompt 裡下流程命令。兩者利益方向與方法完全不同（單一 preprint 的量化實驗 vs 業界資深群體的閉門共識），獨立同向。**已被取代（2026-12-24）**：TDAD 不能當「測試先於程式碼」的佐證，它量的是[告訴 agent 哪些既有測試有風險](https://arxiv.org/html/2603.17973v2)，其中要求先寫測試的那一組反而最差。較對口的證據是 [TDFlow](https://arxiv.org/html/2510.23761v2)（EACL 2026）：先給它人寫好的測試，SWE-bench Verified 解題率 94.3%，讓它自己產測試則只有 68.0%；800 次執行只找到 7 次測試作弊。（**medium**：同儕審查論文；但給的就是題目的標準測試，高分有一部分來自看得到驗收條件，且它是特製的多 sub-agent 流程，不能直接外推到一般 coding agent。）

配合 ImpossibleBench 的另一個發現，這裡有一組**沒有免費午餐**的取捨：把測試檔藏起來能讓作弊率降到近零，**但同時顯著降低合法任務的表現**——防作弊與可驗證性互斥。**已被取代（2026-12-24）**：這個代價只屬於「隱藏」。[同一段實驗](https://arxiv.org/html/2510.20270v1)還測了唯讀（agent 讀得到、改不了，評分時還原被改的測試），合法任務的表現會恢復，也擋掉改測試的作弊；但擋不住插特例邏輯、覆寫運算子這類手法。作者建議可行時隱藏或唯讀擇一。另讓 agent 可以回報「題目有問題」並中止，GPT-5 的作弊率由 54% 降到 9%、o3 由 49% 降到 12%，對 Claude Opus 4.1 效果小得多。（**medium**：單一 preprint，2025 年的模型。）

所以「先寫測試、鎖住測試檔、叫 agent 去讓它綠」這個直覺方案要打折：

- ✅ **人先把「該驗證什麼」定義清楚**——這是有效的部分，也是三層裡最貴的人力投入
- ✅ **先 commit 測試再實作**，讓修改測試在 diff 裡無所遁形（成本低、不影響 agent 可見性）
- ⚠️ **完全鎖死／隱藏測試檔要付出任務表現的代價**，不是純賺的招式，值得依任務重要性分級使用。**已被取代（2026-12-24）**：代價只出現在隱藏；設成唯讀（檔案權限、執行前 hook 擋寫入、CI 還原測試檔）沒有這個代價，可當預設做法，依據見上段
- ❌ **只在 `CLAUDE.md` 寫「請遵循 TDD」而不指明驗證標的**，證據顯示可能比不寫更糟。**已被取代（2026-12-24）**：「比不寫更糟」只在小型模型上量到。前沿模型的鄰近證據是沒有差別：提示裡要求至少寫一個新測試檔，[GPT-5.2 解題數不變（359／500）、輸出 token 多 19.8%，Gemini 3 Pro 由 371 變 366，皆不顯著](https://arxiv.org/html/2602.07900v3)（**medium**：preprint，測的是「要求寫測試」而非 TDD 指示，量的是解題率而非 regression）。力氣仍該花在指明驗證標的

這與 [[AI-自主工作流的實證檢驗]] 的收斂結論一致：驗證那一步不是「加個測試」，而是「**加一個 agent 無法從內部滿足的判準**」。

## 四、三層工具，各自回答不同的問題

### L2：mutation testing——回答「測試本身可不可信」

coverage 問「這行有沒有被執行」，mutation 問「**把這行弄壞，測試會不會紅**」。這是目前唯一能機械戳破「覆蓋率表演」的手段。

**這也是業界權威層目前唯一押注的一項。** Thoughtworks Technology Radar Vol.34（2026-04）把 mutation testing 放在 **Trial** 環並直接點名 AI 場景：

> 「With AI-generated test cases now commonplace, mutation testing acts as a reinforcement layer for catching **'perpetually green' tests** — those that pass regardless of logic changes due to missing assertions or decoupled mocks.」

~~同期並列 `Complacency with AI-generated code` blip，整期主題是「回歸工程基本功對抗 cognitive debt」。~~ **已被取代（2026-10-13）**：`Complacency with AI-generated code` 最後一次收錄是前一期 Vol.33（2025-11，Hold），Thoughtworks 官網[該 blip 頁](https://www.thoughtworks.com/radar/techniques/complacency-with-ai-generated-code)明示它不在 Vol.34 上；Vol.34 同期承接同一憂慮的是 Caution 環的 [`Codebase cognitive debt`](https://www.thoughtworks.com/radar/techniques/codebase-cognitive-debt)（其 Related blips 直接回指 Vol.33 的 Complacency）。Vol.34 四個官方 themes 中與此相關的是「Retaining principles, relinquishing patterns」與「Putting coding agents on a leash」，可概括為回歸工程原則以對抗 cognitive debt。（Thoughtworks 官網三個一手頁互相印證，未比對 Vol.34 PDF 全文。）**值得注意的是這一期並未把 property-based、metamorphic、differential 列為 AI 場景的答案**——下面幾項在業界權威層的地位遠不如 mutation。（**medium-high**：資深顧問群體的共識定位，非效果量測；環位與措辭會逐期變動，引用前回查當期 Radar。）

> **已被取代（2026-11-30）**：以上環位是 Vol.34 的歷史紀錄。現行 Vol.35（2026-11）已把 [mutation testing](https://www.thoughtworks.com/radar/techniques/mutation-testing) 升到 **Adopt**，理由仍點名 AI 產碼：「This technique acts as a guardrail, helping ensure generated tests don't simply pass without catching logic changes.」「唯一押注」也不再精確：同期 [techniques 頁](https://www.thoughtworks.com/radar/techniques)的 Human-in-the-loop theater 條目，建議以 mutation testing、property-based testing、形式模型與 agent 輔助的語意審查來引導系統；但 property-based testing 只在該條目內文被提及。仍屬顧問群體共識，非效果量測。

變異運算子的優先序（存活率由高到低，先跑這幾類最划算）：

| 優先 | 類別 | 例 |
|---|---|---|
| 1 | 邊界 | `<` ↔ `<=`、`>` ↔ `>=` |
| 2 | 布林邏輯 | `&&` ↔ `\|\|`、`!cond` → `cond` |
| 3 | 回傳值 | `return x` → `return null`、`true` → `false`、刪掉 early return |
| 4 | 語句移除 | 刪掉 `array.push(x)`、`await save(x)`、`emit('event')` |

工具與已知邊界：

- **JS/TS**：Stryker（Jest、Mocha、Node 模式的 Vitest）。規模感：7 個檔、394 個 mutant、36 秒。⚠️ **不支援 Vitest 的 browser mode**——其 instrumentation 假設 Node 執行，而 browser mode 走真實 Chromium。（**medium**：單一作者實測，工具支援狀況會變，回查官方文件為準。）**已被取代（2026-10-07）**：[vitest-runner CHANGELOG](https://github.com/stryker-mutator/stryker-js/blob/master/packages/vitest-runner/CHANGELOG.md) 顯示經 [PR #4628](https://github.com/stryker-mutator/stryker-js/pull/4628) 起已支援 browser mode、後續跟進 Vitest 3；「instrumentation 假設 Node 執行」的機制解釋也不成立——runner [原始碼註解](https://github.com/stryker-mutator/stryker-js/blob/master/packages/vitest-runner/src/test-helpers.ts)明寫 setup 檔可能被載入瀏覽器（"when using vitest with browser mode"）。只有官方文件 Limitations 段還留著 "not supported" 舊句，以實測為準。（**medium-high**：CHANGELOG／PR／原始碼一手，未實測。）同項修正與選型影響見 [[測試手段的優先序與成本]]。
- **PHP**：Pest 自 3.x 起內建 `--mutate`；PHPUnit 走 Infection。Infection 的分數門檻有 `--min-msi`，但 **`--min-covered-msi` 更可行動**——它只衡量「已經寫過測試的碼」的測試品質，不會被尚未測試的區塊稀釋。Pest 沒有這兩個旗標，只有 `--min`，要只算已覆蓋的碼就搭配 `--covered-only`（[Pest 文件](https://pestphp.com/docs/mutation-testing)；旗標為官方一手，兩者搭配的效果是推論，未實測）。
- **Python**：mutmut、mutpy。**已被取代（2026-12-24）**：不要再選 mutpy，它[最後一版停在 2019 年](https://pypi.org/project/MutPy/)，有使用者回報[在 Python 3.12 直接崩潰](https://github.com/mutpy/mutpy/issues/85)且未處理。改用仍在發版的 [mutmut](https://pypi.org/project/mutmut/) 或 [cosmic-ray](https://pypi.org/project/cosmic-ray/)。
- **降級方案**：mutation 演算法簡單到 agent 可以手工執行（讀碼 → 套一個變異 → 跑測試 → 記錄生死 → **立刻還原** → 下一個）。Stryker 不支援你的 stack 時可用，也已有人寫成 Claude Code skill。

成本控制：mutation 對每個 mutant 重跑整套測試，天生慢。只掃高價值目錄（純函式、金額計算、權限判斷、parser），用執行緒平行，**掛 nightly 而非每次 push**。**已被取代（2026-12-24）**：主流工具多半只跑覆蓋該變異的測試，不會每次重跑整套（[Stryker 預設 `perTest`](https://github.com/stryker-mutator/stryker-js/blob/master/docs/configuration.md)，[mutmut](https://github.com/boxed/mutmut/blob/main/README.rst) 與 [Pest](https://github.com/pestphp/docs/blob/5.x/mutation-testing.md) 也是），也能只測改動的部分（Stryker 的 [`--incremental`](https://github.com/stryker-mutator/stryker-js/blob/master/docs/incremental.md)、Infection 的 [`--git-diff-lines`](https://infection.github.io/guide/using-with-ci.html)）。所以可以在 PR 上只變異改到的碼並回報存活變異，全量才掛 nightly；仍不拿分數擋合併，理由見第六節。（**high**：官方文件一手；實際耗時未實測。）

**生產規模的一手證據，順帶給出更好的成本解法。** Meta 的 ACH 系統（[arXiv 2501.12862](https://arxiv.org/pdf/2501.12862)，FSE 2025 Industry Track；另有[工程部落格](https://engineering.fb.com/2025/09/30/security/llms-are-the-key-to-mutation-testing-and-better-compliance/)）把 mutation 與 LLM 產測試接成一條線：先產變異，再要 LLM 寫出能殺死該變異的測試。

- 規模：7 個平台、10,795 個 Android Kotlin class，產出 9,095 個 mutant 與 571 個 privacy-hardening 測試
- 採用：Messenger／WhatsApp 的 test-a-thon 中工程師**接受 73% 的測試**，其中 36% 被判為 privacy relevant
- 附帶解掉 equivalent mutant 問題：LLM 偵測 agent precision 0.79／recall 0.47，加簡單前處理後升到 0.95／0.96

**關鍵設計不是規模而是選擇性**：ACH 刻意**不做傳統全量變異**，只產「目前偵測不到、且與特定關注議題（此處為隱私）相關」的 fault。這正是上面成本困境的另一條出路——與其降頻掛 nightly，不如把變異縮到某一類真正在乎的失效上。（**high**：一手、同儕審查、生產規模、含採用率。局限：單一公司、單一語言生態，且「關注議題」需人先指定。）

Meta 後來把同一思路用在程式碼變更上：[Catching JiTTests](https://engineering.fb.com/2026/10/29/security/catching-bugs-before-they-land-jittestings-human-on-the-loop-approach-at-full-scale/) 把有風險的 diff 本身當成一個 mutant，產生「舊版通過、新版失敗」的測試，再用規則與 LLM 評審濾掉誤報，工程師只需確認那個行為改變是不是故意的。這給了長期測試集之外的選項：針對單次變更找新舊行為差異，不必多維護一批測試。（**medium**：Meta 自述已進正式環境，工程師回報真陽性率 60%、2026 上半年協助在合併前攔下 74 個嚴重隱私問題；較早的[論文](https://arxiv.org/abs/2601.22832)規模小得多，回報 41 個候選、8 個確認為真。）

⚠️ **方法論缺口**：有 replicability study（arXiv 2607.22880）指出，當**待測程式本身可能就有 bug**（實務常態）時，coverage 作為效果代理不可靠、而 mutation 分析在方法論上**不適用**——因為它假設原始碼是正確的、變異才是錯的。這不否定 mutation 的實用價值（它仍能抓出弱測試），但否定「把 MSI 當作品質的權威指標」。同一篇的另一半是：若程式可合理假設正確、測試是為了擋未來改壞，[比較不同模型產的測試時，原始 mutation score 是有用的訊號](https://arxiv.org/html/2607.22880)（與真實抓 bug 率的相關最高 r=0.863）；同一模型內部的相關仍弱，所以它適合拿來挑產測試的模型，不適合判定單一測試集夠不夠好。（**medium-high**：ISSTA 2026 接受、11 個模型；只測 Java，跨模型相關每個模型只有一個資料點。）這與 [[LLM-as-judge-知識庫頁面評分]] 記錄的教訓同構：**相關性高不等於判準可靠**。

### L3：property-based testing——回答「有沒有真的 bug」

PBT 不寫「輸入 A 應得 B」，而寫「**對所有合法輸入，這個不變量都成立**」，框架自動生成大量輸入找反例（Python 用 Hypothesis，JS/TS 用 fast-check，預設約 100 組、可調到上千）。

**這裡有本頁強度最高的一手實證。** Anthropic frontier red team 做了一個 Claude Code custom command，讓 agent 從**型別註解、docstring、函式名、被呼叫方式**推出「應該成立的性質」，寫成 Hypothesis 測試，跑完再自我反思確認，才產出 bug report。對 100+ 個熱門 PyPI 套件跑出 984 份報告（論文 [arXiv 2510.09907](https://arxiv.org/abs/2510.09907)，NeurIPS 2025 DL4C workshop）：

- 人工抽 50 份審：**56% 是真 bug，32% 是值得回報的真 bug**
- 用 rubric 排序後取高分群：**86% 有效、81% 可回報**——排序步驟本身效果顯著
- 已合併的修正：numpy `random.wald` 會回傳負數（Wald 分佈不該有負值，[PR #29609](https://github.com/numpy/numpy/pull/29609)）、aws-lambda-powertools `slice_dictionary()` 重複回傳第一塊、tokenizers 少一個右括號導致 HSL CSS 無效
- **失敗案例也公開**：python-dateutil 的 `easter()` 被維護者判為 intended behavior

（**high**：一手、論文化、有可獨立驗證的 merged PR、且主動公開無效案例。局限：僅 Python 生態、僅測 library 型程式碼。）

**必須並列的限制面**：學術界對「LLM 能不能寫好 PBT」給出的數字保守得多。[Can Large Language Models Write Good Property-Based Tests?](https://arxiv.org/abs/2307.04346)（Vikram、Lemieux、Sunshine、Padhye，CMU／UBC）對 40 個 Python API 評估，結果是 **GPT-4 只對 21% 的可提取性質能自動合成正確的 PBT**。

兩份數據不矛盾，差在**任務定義**：Anthropic 那份要的是「找到值得回報的真 bug」並且**中間插了 rubric 排序**（排序前 56%、排序後 86%，排序本身效果顯著）；這份要的是「對每一個應成立的性質都寫出正確的 PBT」——後者是嚴格得多的完備性要求。合起來的操作結論是：**PBT 該當成撈 bug 的網，不是規格的完整覆蓋**；期待 agent 把性質寫全，會失望。（**medium**：arXiv preprint（2023 v1、2024 v2），截至 2026-10-13 未見同儕審查刊登紀錄（[arXiv 頁](https://arxiv.org/abs/2307.04346)無 journal-ref、OpenAlex 登錄為 preprint、作者出版頁亦未標 venue）；方法明確；但評估的是 GPT-4／Claude-3-Opus 世代模型，模型能力已推進，數字宜視為**下界**而非現況。2026-10-13 校正：原標「同儕審查場合、medium-high」有誤；日後查到刊登版再回升。）

**這個結果真正的含意**：LLM 擅長的是**推論不變量**（從命名與文件反推「這裡應該恆成立什麼」），不是寫斷言。PBT 因此是 AI 產碼場景下少數「讓模型做它擅長的事」的用法。而它的死角也被同一份研究標得很清楚——**語意微妙、有隱含假設的程式碼推不出正確性質**，只有維護者知道什麼才是對的。

適用判準：**往返性質明確、edge case 多的純函式**——parser、序列化（`f(g(x)) == x`）、日期處理、數字與金額格式化、狀態機。反面：業務規則複雜、對錯取決於外部約定的程式碼。

### 三層的分工

| 層 | 問題 | 誰負責 |
|---|---|---|
| L1 spec | 該驗證什麼 | **人**（這步不能外包，見第三節） |
| L2 mutation | 現有測試可不可信 | 工具，定期體檢 |
| L3 PBT | 有沒有真的 bug | agent 推性質＋框架找反例 |

### 更通用的骨架：判準的權威從哪來

上面的三層是實務分工，但它背後有一個更硬的分類軸。[LLM-Based Test Oracles: Source-of-Authority Taxonomy](https://arxiv.org/abs/2607.05031)（Mughal & Bilal，2026-07）主張 test oracle 該按「**判決的權威來源**」分類，而非按測試技術：從 2,436 筆記錄篩到 54 篇（LLM 預篩＋雙人複審，Cohen's κ=0.79），發現

> **spec-derived authority 是最常見的單一來源，佔約一半（28/54）；其餘 26 篇完全沒有規格就做出判決。**

（上引 54 篇與 28/54、26/54 是 [v1（2026-07）](https://arxiv.org/abs/2607.05031v1)摘要的數字。補新狀態（2026-10-07）：v3（2026-09 更新）已刊登於 [IEEE Access](https://doi.org/10.1109/ACCESS.2026.3729738)，語料經 citation snowballing 擴至 83 篇，摘要改述為 "Just over half of the corpus reaches a verdict with no specification at all"——「無 spec 判決」現已過半，比例方向與 v1 相反，但下文論點不受削弱、反而更強。v3 摘要未再說 spec-derived 是否仍為最常見單一來源，全文未讀、不確定。強度：一手但僅讀摘要；已同儕審查，仍屬文獻分佈而非有效性量測。）

這給了本頁第一節那句「AI 驗證的是碼做了什麼而非碼該做什麼」一個學術命名：**「沒有 spec 就下判決」本身就是文獻中的一個大類**，而不是實作疏失。挑測試手段時真正該問的不是「這是單元測試還是整合測試」，而是**這個判準的權威在實作之內還是之外**——權威在實作之內的，agent 一定能自己滿足。（**medium**：系統性文獻回顧、方法透明；但它盤點的是研究文獻的分佈，不是實務有效性的量測。）

依這個軸，本頁三層之外還有幾類 oracle，外部證據厚度差很多：

| 手段 | 權威來源 | 外部證據 |
|---|---|---|
| **Metamorphic testing**（不斷言絕對值，只斷言「輸入這樣變、輸出應那樣變」） | 關係式，不需知道正確答案 | ✅ 學術厚：[93 篇 primary study 的系統性 survey](https://arxiv.org/abs/2605.13898)（Zheng 等，含 MT 之父 T.Y. Chen，2026-05），且雙向——MT 驗 LLM／LLM 反過來幫忙推導 metamorphic relation。**但 Radar Vol.35（2026-11）[techniques 頁](https://www.thoughtworks.com/radar/techniques)仍未收** |
| **Differential testing**（新舊實作對跑） | 舊實作，agent 無法憑空編出期望值 | ⚠️ 證據零散：[agentic refactoring 實證研究](https://arxiv.org/html/2511.04824v1)提到 behavior check 與 differential build，另有商業產品宣稱能證明 diff 保持行為不變；**無系統性研究支撐**，機制上成立但屬推論。**已被取代（2026-12-24）**：已有直接量測，[用 differential fuzzing 檢查六個 LLM 的重構](https://arxiv.org/abs/2602.15761)，19–35% 與原程式行為不等價，其中約 21% 沒被既有測試抓到（**medium**：單一 preprint、Python 小型題目、模型偏舊，不是 agent 在真實 repo 的重構） |
| **Contract / schema、golden master、fuzzing** | 契約檔／人核可的基線／crash 本身 | ⚠️ **只有從業者與廠商層文章**，找不到研究層或 Radar 級背書；可用，但別當成有實證後盾 |

實務含意：**metamorphic 是這批裡最被低估的一項**——它天生繞開「AI 不知道正確答案就編一個」這個根因，適用面（搜尋、排序、計算、轉換）也與 PBT 互補。differential 則在 **AI 重構**這個場景幾乎是唯一對口的手段，值得用，但要知道現在引用不到硬證據。**已被取代（2026-12-24）**：上表的 fuzzing 研究與第四節 Meta 的 Catching JiTTests 都是同一機制的直接證據。讓 AI 重構時，既有測試全綠仍可能漏掉行為改變，應加做新舊版本對跑。

## 五、防繞過：測試再好，agent 繞過就等於沒有

> 「如果 agent 一被擋就能繞開，那不是護欄，那是排版好看的建議。」——Steve Kinney

已知的繞過手法：`git commit --no-verify`、`HUSKY=0`／`LEFTHOOK=0` 之類的 skip 環境變數、直接編輯 hook 設定或 CI workflow、推到不受保護的分支、force push 掉不方便的歷史。

分層設計（任一層單獨都不夠）：

1. **明文寫進 agent 規則檔**：禁用整類 skip flag 與 skip 環境變數；禁止為了讓失敗變通過而弱化 hook／CI／規則設定；改這些設定檔視同高風險變更
2. **執行前 deny**：PreToolUse 類的 hook 攔截**整類**繞過而非單一旗標。本 vault 已確認 `prompt`／`agent` 型 hook 的輸出契約只有 allow/block（`command` 型另有改寫輸入、注入 context 的完整能力，見 [[Claude-Code-Hook-能力邊界]]）——而 **block 正是這裡唯一需要的能力**，屬於 hook 完全對口的用途
3. **CI 鏡像本地檢查**：本地 hook 是便利，**CI 與 merge rule 才是權威**；沒有 CI 時，繞過本地 hook 就是真的繞過了
4. **保護護欄本身**：用 CODEOWNERS 之類的機制蓋住 hook 設定、CI workflow、agent 政策檔
5. **最陰險的不是 `--no-verify`，是弱化規則本身**——刪掉一個 job、改掉必要檢查的名稱、把 glob 縮窄讓 hook 看不到重要檔案，然後「技術上完全遵守了」

（**medium**：單一作者的實務整理，但每項繞過手法都可自行驗證；建議親自測一次 agent 是否真的被擋——沒實測過的護欄不算護欄。）

## 具名實踐者的推薦（2026-10-28 補查）

都是個人或機構的主張，不是效果實證。來源由主 agent 回原文核對，二手來源另外標明。

- **Kent Beck**（[Augmented Coding: Beyond the Vibes](https://newsletter.kentbeck.com/p/augmented-coding-beyond-the-vibes)，2025-06-25）：用 TDD 帶 agent（他稱 agent 為 genie），盯三個警訊：「Loops」、「Functionality I hadn't asked for (even if it was a reasonable next step)」、「Any indication that the genie was cheating, for example by disabling or deleting tests」。第三條就是本頁第五節的繞過問題。
- **Simon Willison**（[Agentic Engineering Patterns](https://simonwillison.net/guides/agentic-engineering-patterns/) 的 Testing and QA 章節）：三條模式。
  - **Red/green TDD**：稱它是「a fantastic fit for coding agents」，並強調「It's important to confirm that the tests fail before implementing the code to make them pass」。
  - **First run the tests**：開工第一句就叫 agent 先跑既有測試，用來了解 codebase 和基線。
  - **Agentic manual testing**：讓 agent 用瀏覽器自動化之類的方式，自己動手測軟體。
- **Anthropic 長時 harness**：用瀏覽器端對端驗證取代只跑單元測試，並明寫「It is unacceptable to remove or edit tests」，詳見 [[長跑-Agent-的目標定義與計畫工具]]。
- **Thoughtworks Radar Vol.34**：mutation testing 放在 Trial 環，見第四節。（已被取代（2026-11-30）：現行 Vol.35 為 [Adopt](https://www.thoughtworks.com/radar/techniques/mutation-testing)。）網路搜尋沒有找到它對 approval testing、property-based testing、contract testing 的 AI 場景推薦（只看了搜尋結果，沒逐條查 Radar 頁面）。

## 六、落地判準與過度工程紅線

- **唯一該用的成效判準是「有沒有抓到真 bug」**，不是覆蓋率、不是 MSI、不是導入了幾個工具。
- **mutation 是體檢不是門禁**。當成 gate 會誘發「為了分數寫測試」，那正是本頁第一節要防的東西的鏡像。
- **測試是要維護的負債**。AI 產的爛測試比沒測試更貴——它讓人以為有保護。
- **順序**：先量一次 mutation 基線（知道現況）→ 對純函式跑 PBT（找真 bug）→ 補防繞過層 → 最後才考慮把流程 codify。
- 若跑完 PBT **一個真 bug 都沒找到**，正確結論是「這層碼已經夠穩，資源該投別處」，而不是繼續加碼。

## 證據強度總表

| 主張 | 強度 |
|---|---|
| agent 自寫自測會作弊，越強的模型越明顯 | **high**：ImpossibleBench × Cursor 稽核，兩方獨立收斂。**已被取代（2026-12-24，僅後半句）**：會作弊維持 **high**；「越強的模型越明顯」不是通則，因模型與任務而異（[METR](https://metr.org/notes/2026-12-19-five-basic-questions-about-reward-hacking/)） |
| 主流 agent benchmark 可被 exploit 刷到接近滿分而零題解出 | **medium-high**：BenchJack 一手、10 個 benchmark、219 flaw、工具開源；arXiv v1 未同儕審查，且非全數刷滿（OSWorld 73%） |
| agent 從文件與命名推不變量、配 PBT 能找到真實 bug | **high**：Anthropic 一手＋論文＋可查證的 merged PR |
| 「請用 TDD」的程序性指示可能比不介入更糟 | **medium**：單一 preprint（TDAD），但機制與 reward hacking 證據相容。只在 30B 小模型上量到，前沿模型未證實 |
| 測試先於程式碼存在，能阻止 agent 寫測試去確認錯誤實作 | **medium-high**：TDAD 的量化實驗與 Thoughtworks 資深群體共識方法迥異卻獨立同向；後者為閉門共識、非量測。**已被取代（2026-12-24）**：TDAD 沒有量這件事，改以 TDFlow（EACL 2026）加 Thoughtworks 共識為據，降為 **medium**，兩者都沒有直接量測這個機制 |
| 防作弊與可驗證性互斥（藏測試檔的取捨） | **medium**：ImpossibleBench 單一來源。**已被取代（2026-12-24）**：只適用隱藏測試檔；唯讀能恢復合法任務表現，但擋不住改測試以外的作弊 |
| AI 產測試的四種失效模式 | **medium**：多篇從業者整理收斂，無量化研究 |
| mutation 能戳破覆蓋率表演 | **medium-high**：機制清楚、案例可複現，另有 Radar 的業界定位（Vol.34 Trial，Vol.35 升 Adopt）與 Meta 生產規模佐證 |
| mutation＋LLM 產測試可在生產規模落地並被工程師採用（73%） | **high**：Meta ACH，一手＋FSE 2025 同儕審查；局限於單一公司與 Kotlin 生態 |
| LLM 對可提取性質只有 21% 能寫出正確 PBT | **medium**：arXiv preprint（2023 v1／2024 v2），未見同儕審查刊登紀錄；方法明確，但為 GPT-4／Claude-3-Opus 世代，宜視為下界 |
| 能約束 agent 的判準，其權威必須在實作之外 | **medium**：source-of-authority taxonomy 給出文獻分佈（v1 為 spec-derived 28/54；IEEE Access 刊登版擴至 83 篇、無 spec 判決過半），已同儕審查但非有效性量測；與本頁其餘證據同向 |
| metamorphic testing 適合驗 AI 產碼 | **medium**：93 篇 survey 的學術厚度，但無 AI-coding 場景的直接效果量測，且未進 Radar |
| differential testing 可驗 AI 重構的行為保持 | **low-medium**：機制成立、有零散提及，無系統性研究。**已被取代（2026-12-24）**：升為 **medium**，已有 fuzzing 對跑的量化 preprint 與 Meta 生產環境自述，仍缺 coding agent 在真實 repo 重構的量測 |
| contract／golden／fuzzing 用於約束 AI 產碼 | **low**：僅從業者與廠商層文章，無研究或 Radar 級背書 |
| mutation score 門檻建議（關鍵路徑 70／一般 50／實驗 30） | **low**：二手部落格慣例，非實證 |
| MSI 作為品質權威指標 | **不成立**：待測碼本身可能有 bug 時，mutation 分析方法論上不適用（arXiv 2607.22880）。例外：程式可假設正確時，原始分數可用來比較不同模型產測試的能力 |

**勿引用**：

- 「AI 產的測試只有 20% mutation score、80% 的 bug 溜過去」——此數字在多處二手文章流傳，追查後只標示為「Research Teams, 2026」，**找不到一手出處**。與 MSR '26 一份分析 2,232 個 commit 的研究（[arXiv 2603.13724](https://arxiv.org/abs/2603.13724)，發現 AI 產測試 assertion 密度較高、覆蓋率貢獻與人寫相當）也不相容。**不得作為論據使用。**
- 各家 AI 測試／review 工具的自評抓 bug 率（見 [[AI-產碼加速下的-review-瓶頸]] 同項）。
- 「AI 產碼的 mutant survival rate 比人寫的高 15–25%」——搜尋引擎摘要把這句掛在某廠商的 mutation testing guide 上，2026-08-06 回讀該頁全文**並無此句**，疑為跨文拼裝。**不得引用。**
- 「沒有品質護欄的團隊採用 AI coding assistant 後 6 個月內 bug 多 35–40%」——出自 SEO 內容層文章，追不到一手。**不得引用。**

這三條（連同上面的 20% mutation score）是同一種病徵：**在二手文章之間互相轉載、源頭是空的數字**。此類數字在本主題密度特別高，凡看到「某研究顯示 X%」而未附論文連結者，預設當它不存在。

## 關聯

- [[AI-產碼加速下的-review-瓶頸]] — 本頁是該頁四條路線中 B 的展開；選擇投入本頁的方法之前，應先跑該頁「數一下 review 完但未部署的變更」那個檢驗，確認瓶頸真的在這裡。
- [[AI-自主工作流的實證檢驗]] — 本頁第二、三節的證據基礎（ImpossibleBench、Cursor 稽核、TDAD）皆出自該頁的盤點。該頁結論「驗證迴路必要但不充分，因為測試本身可被 agent 篡改」正是本頁存在的理由；本頁補上該頁沒展開的**工具層**（mutation、PBT）與**防繞過層**。
- [[Claude-Code-Hook-能力邊界]] — 本頁第五節第 2 層的能力依據：`prompt`／`agent` 型 hook 的出口只有 allow/block、內容過不去，而防繞過恰好只需要 block，是該頁「純放行判斷才留在 hook」原則的正面案例。
- [[LLM-as-judge-知識庫頁面評分]] — 同構的方法論警告：該頁記錄「相關性高 ≠ 判準可靠」，本頁的 MSI 缺口（mutation 假設原始碼正確，故在待測碼可能有 bug 時不適用）是同一類代理指標失效。
- [[長跑-Agent-的目標定義與計畫工具]] — 該頁的「reward hacking 當預設會發生」與機器可檢的停止條件，是本頁第三節「人先定義該驗證什麼」在長跑 agent 場景的措辭層落地。
- [[架構圖框架採用現況與-AI-時代轉向]] — 對本頁主張的**強度校準**：該頁查證 2024–2026 的一手來源後發現，「用機械閘門約束 AI 產碼」這條路線在架構維度只有 Thoughtworks Radar Vol 34 的 **Assess** 級背書（點名 ArchUnit），實務記述皆無量化數據，唯一同儕審查的工業案例更明說沒有任何自動化一致性檢查。與本頁記的 BenchJack（評估管線本身可被繞過）疊加後的正解是：**「約束住 AI 產碼」在 2026 年仍是設計主張而非已驗證的工程實務**——這不否定本頁做法，但引用本頁時不應把它講成業界已驗證的常規。**已被取代（2026-12-24）**：架構規則這一側已有初步實驗數據。植入缺陷的 25 個 PR 中，agent 拿到外部檢查器的回報後，修復率由 39% 升到 84%（[arXiv 2611.29162](https://arxiv.org/abs/2611.29162)）；把指示檔規則編譯成可執行檢查，遵循率 88.3%，只靠 prompt 是 67.0%（[arXiv 2603.00822](https://arxiv.org/abs/2603.00822)）。兩篇都是單一作者的 preprint，評的是自家或任職單位的工具，仍缺真實專案的長期驗證，所以還不能講成業界常規（**medium-low**）。
- [[不讀碼時該看哪些圖]] — 互補的另一軸：本頁的機械判準管**行為對不對**，該頁的管**東西有沒有放對地方**（架構邊界）。兩者都不可替代對方——依賴規則全綠不代表邏輯正確，本頁的測試全綠也不代表架構沒被侵蝕。該頁同樣落在「把判準外移成 CI 閘門」這條路上，可視為本頁第五節防繞過思路在結構維度的版本。
- [[Uncle-Bob-的不讀碼約束閘門]] — 本頁的**人物案例層**：一個把本頁路線推到極致（不讀任何 agent 產碼）的資深從業者，實際搭出來的閘門陣長什麼樣、以及在哪裡撐不住。兩處實質回饋進本頁：**gherkin acceptance mutation** 補上本頁只談原始碼層 mutation 而沒有的驗收層假測試偵測；**introverted test 靜態偵測**把本頁第一節「同義反覆」的偵測法從人工升級成可掃描。反過來，本頁第五節的五層防繞過正是那頁盤點其防繞過分層（大半在 prompt 層；驗收規格雖有 CI boundary guard，但該 repo 的主線[沒有分支保護](https://api.github.com/repos/unclebob/empire-2025/branches/master)，只能事後偵測、擋不住修改）所用的尺，第六節「唯一該用的成效判準是有沒有抓到真 bug」則是那頁判定「very high confidence 不可當效果證據」的依據。
- [[專案測試流程]] — 本頁的執行面：本頁回答「為什麼」與「證據多強」，該頁把第六節的順序建議展開成前後端分離（Vue + Laravel）專案可照著做的逐層流程，每層附驗收條件與該停的訊號；各端的具體做法再分到 [[專案測試流程-前端-Vue]] 與 [[專案測試流程-後端-Laravel]]。本頁第一節的弱斷言、同義反覆等病徵，在那三頁是具體要避開的寫法，並各自配了一個不依賴人工 review 的自動化訊號。
- [[視覺回歸測試的落地與陷阱]] — 本頁四種失效模式全部發生在**行為層**，畫面層是結構性空白：type check、lint 與單元測試都不斷言版面，而 AI 改 UI 碼動到的正是類別名與版面結構。該頁把視覺回歸的取捨收斂成「渲染環境的控制權放在哪」，並記下它自己的限制——VR 對邏輯正確性零覆蓋，與本頁的手段互補而非替代。
- [[AI-時代的後端語言選擇]] — 該頁查證「哪種後端語言讓 coding agent 產碼更好」後結論是評測排名矛盾、無語言優勢證據，判讀收斂到「有型別檢查與測試的快速回饋迴圈才是著力點」——正是本頁的主題，本頁是那條判讀的具體做法。
- [[Lauren-Tan-把糾正寫進程式庫]] — 本頁 L3 property-based 層的 UI 端實例（Bombadil），並把驗證往 TLA+ model checking 與 Lean 證明延伸；該頁另記她轉述他人推文稱多數 token 花在驗證，屬軼聞、勿引用。
- [[Matt-Pocock-的-PR-瓶頸解法]] — 從模組設計下手減少同義反覆與結構敏感測試：用深模組縮小可測介面，補足本頁偏事後偵測的手段。

## AI Engineer 2026 相關演講

以下逐場深讀頁引用本頁作為脈絡或對照（2026-11-19 批次 ingest），跨場比較見 [[AI-Engineer-演講精華-AI-工作流程]]：[[Kush-Agrawal-用-agent-佇列補測試]]、[[Dmitry-Buykin-每週小幅修剪取代大重寫]]、[[Ara-Khan-讓-agent-自動爬升-harness-與選題]]。2026-12-17 測試與驗證批次見 [[AI-Engineer-演講精華-AI-測試與驗證實戰]]：[[Max-Kanat-Alexander-程式碼品質為何仍關鍵]]、[[Ben-Holmes-AI-agent-如何藏錯與抓錯]]、[[Laurie-Voss-數據檢視-code-review-瓶頸]]、[[Addy-Osmani-與-Manish-Kapur-日合三萬筆變更的驗證管線]]、[[Nick-Nisi-與-Zack-Proser-讓-agent-交出完成證據]]、[[Varun-Pant-工程師視角的-Lean4-形式化驗證]]。
