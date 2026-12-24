---
title: Matt Pocock 用四項清單檢查 agent skill
description: 從誰來觸發、步驟與參考資料怎麼分、用 leading words 與隱藏後續步驟引導行為，到刪重複、沉積與 no-op，檢查一個 skill 好不好
created: 2026-12-22
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/UNzCG3lw6O0-building-great-agent-skills
published: 2026-06-30
parent: "[[wiki/01.index]]"
tags:
  - skill
  - coding-agent
---

# Matt Pocock 用四項清單檢查 agent skill

skill 到處都下載得到，裝了一堆卻拼不出一套能用的流程，Matt Pocock 把這個狀態叫 "skill hell"（[0:48](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=48s)）。他在 [[AI-Engineer-Pocock-Building-Great-Agent-Skills]] 說缺的是一份大家共用的評分標準，並給出四項清單。這場出自 AI Engineer World's Fair 2026（2026-06-29 至 07-02），影片 2026-06-30 上架，講者結尾說自己沒能到場。他維護 `mattpocock/skills`，自稱是當時最受歡迎的工程 skill 集合之一，也說對使用者陷在 skill hell 有點愧疚。

| 檢查項 | 問的是什麼 | 主要手段 |
|---|---|---|
| Trigger | 由模型還是使用者叫用 | 逐個 skill 決定，衡量 context load 與 cognitive load |
| Structure | 指示怎麼組織 | 分成 steps 與 reference，分支才用的參考資料移到外部檔 |
| Steering | agent 有沒有照意思做 | 一致的 leading words；把需要多下工夫的階段拆成獨立 skill |
| Pruning | 哪些內容刪了也沒差 | 單一來源、清沉積、deletion test |

## Trigger：負擔放在誰身上

[3:28 起](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=208s)。model-invoked 的 skill 把 description 放進 agent 的 context，Pocock 稱它是指向 `SKILL.md` 的 context pointer。user-invoked 的 skill 不放這個指標，只能由人叫用；他的 Grill Me skill 就設了 `disable-model-invocation: true`。

兩種各有成本：

- **Context load**：每個 model-invoked skill 都多一段 description，每次請求都花 token，也多一件事讓 agent 考慮。裝 100 個就是 100 段（[5:31](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=331s)）。
- **Cognitive load**：user-invoked 的 skill 越多，使用者要記住的東西越多。

他拿自己的 skill 和 Superpowers 對照：後者以 model-invoked 為主，他偏好自己掌控。理由是 context pointer 帶來不確定性，"the model may just choose not to follow it"（[6:42](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=402s)），就算 skill 完全適用也可能不被叫用；一旦靠模型觸發，就得替「有沒有在對的時機被叫」寫 eval，他寧可整類問題都不要有。閱讀頁註明他沒有說哪一種普遍較好，兩者只是把成本移到不同的人身上。

還有一條功能限制：user-invoked 的 skill，其他 skill 也叫不動。作者現行的判準是，要 agent 自行觸發、或要被別的 skill 呼叫時才用 model-invoked（[SKILL-MECHANICS.md](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL-MECHANICS.md)；作者指引，一手）。

## Structure：steps 與 reference

[7:22 起](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=442s)。多數 skill 可以拆成兩種單位：steps 是程序，reference 是支援程序的資料。他的 `/to-prd` 有三步（找相關脈絡、和使用者確認 test seam、寫 PRD），兩份 reference（test seam 是什麼、PRD 範本）；第二步是人工檢查點。**已被取代（2026-12-24）**：`/to-prd` 已改名 `/to-spec`，產物改叫 spec，三步與 seam 確認不變；下文的 `CONTEXT.md` 也改名 `GLOSSARY.md`，skill 只讀新檔名，既有專案要自己改檔名（[CHANGELOG](https://github.com/mattpocock/skills/blob/main/CHANGELOG.md)；官方一手、未實測）。

主檔 `SKILL.md` 越小越好：好維護、好稽核，每刪一個字都省 token。判準是這份 reference 是否每次都用得到。

- `/to-prd` 只有一條路徑，範本與 test seam 說明每次都要，留在主檔。
- `/domain-modeling` 可能更新 `CONTEXT.md` 詞彙表、可能建 ADR、也可能兩者都不做，所以兩份範本各自放成隨 skill 打包的外部檔，主檔只留一句 context pointer，走到那條分支才讀。

## Steering：leading words 與 legwork

**Leading words**（[12:23](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=743s)）是把很多意思壓進很短的詞。他的說法是 agent 會在思考與輸出裡重複這個詞，行為跟著被帶過去。例子：agent 接到大任務會一層一層做，先做完整個資料庫層，再做 schema、API、前端，很晚才有東西能跑。與其寫一長段警告，他在 skill 裡反覆用 "vertical slice" 這個開發圈熟悉的詞。檢查方法是看 reasoning trace 有沒有出現 "thin vertical slice"；沒有的話換更具體的詞，也可以請 agent 幫忙想候選。

**Legwork**（[14:54](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=894s)）指 agent 在某一步下的工夫不夠。他說試過的每一種 plan mode 都有這個問題：agent 看得到最終目標是產出計畫，問幾個問題就急著寫。他的解法是拆成兩個 skill，`/grill-with-docs` 只負責追問，跑完再由他叫 `/to-prd`；agent 一次只看得到一個階段（[15:46](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=946s)）。他提醒不必把每個 skill 都拆成單步，只用在真的需要多下工夫的階段。他現行的指引補上先後順序：先把該步的完成條件寫明確，條件實在無法更明確、又確實看到 agent 趕工，才拆。拆開後要靠交接或 subagent 換一個 context 才藏得住；在原本的 context 裡直接呼叫，後續步驟仍看得到（[`writing-for-agents`](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md)；經驗法則，沒有量測）。

## Pruning：三種該刪的東西

[16:48 起](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1008s)。他把過大的 skill 當成其他問題的症狀：

- **重複**：每條指示、範本、定義只放一處，跨 reference 檔也一樣。
- **Sediment**：多人往同一份 Markdown 加東西，沒人敢刪改別人寫的，累積出一層和這個 skill 無關或沒整理的內容。處理從結構開始：這段是否每條分支都用得到，不是就移到對應的外部檔，過時的刪掉。
- **No-op**：看起來有作用、實際不改變行為的指示，他說 agent 代寫的 skill 特別常見。例子是 implement skill 裡有一整段要求寫詳細的 commit message；deletion test 問的是刪掉這段會怎樣，他估計 agent 多半還是會寫出像樣的訊息（[18:38](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1118s)）。

他說這套檢查已寫成 repo 裡的 Writing Great Skills skill，可以拿去審自己的 skill，也能在採用社群 skill 前先跑一遍（[19:46](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1186s)）。**已被取代（2026-12-24）**：這個 skill 已改名 `writing-for-agents`，舊名移除且沒有別名，要用新名重裝。範圍擴大到 `AGENTS.md`、`CLAUDE.md` 等給 agent 讀的文件，編輯 skill 或這兩種檔時 agent 會自動叫用（[CHANGELOG](https://github.com/mattpocock/skills/blob/main/CHANGELOG.md)；官方一手、未實測）。

## 強度與限制

- **利益關係**：講者是熱門 skill repo 的作者，清單出自他寫 skill 的經驗，結尾導向自己的 repo、電子報與課程。
- **沒有量測**：整場沒有任何 eval 或前後對照。leading words 的作用機制是他提出的解釋，閱讀頁用的詞是 "proposed mechanism"；deletion test 的 commit message 例子是假設情境，他說的是「大概還是會」。
- **user-invoked 是個人偏好**：他用它換掉「要不要測觸發」這個問題，代價是使用者得熟記每個 skill；這個代價在多人共用或無人值守的情境會放大，演講沒有處理。
- **投影片編號不連續**：投影片上的 Tip 與 Failure Mode 編號有跳號與重號，本頁不沿用編號。

## 相關頁面

- 同一位講者稍晚在 AI Engineer Paris 2026 的一場見 [[Matt-Pocock-的-PR-瓶頸解法]]；那場的 `retro` skill 會檢查指示檔或 skill 是否過大而拖累結果，等於把這裡的 pruning 放進每輪 review 之後。
- 跨場對照見 [[AI-Engineer-演講精華-skill-與-Claude-Code-的設計]]。
- [[Superpowers]]：對照。該頁記錄 Superpowers 用 SessionStart hook 注入「有 1% 可能適用就必須叫用」的規則，是 model-invoked 路線推到底的樣子，也有使用者抱怨小事也被叫出流程 skill。
- [[Philipp-Schmid-別在沒有-evals-前上線-skill]]：延伸。Schmid 引用 Pocock 的 no-op 刪除法，但要求刪完重跑評測再決定。他也肯定 user-invoked 對開發者自用的價值，同時指出面向客戶的 agent 沒有人能手動叫用，Pocock 想避開的觸發評測在那種情境躲不掉。
- [[Nikolay-Petrov-量出-skill-裡模型已知的內容]]：提醒。Petrov 拿 `mattpocock/skills` 當量測對象之一，並發現貪婪刪掉「模型看似已知」的句子時，否定句、版本與順序限制這類保護條款最容易先被刪；deletion test 要逐條實跑，不能只憑感覺。

同講者在本批的另外兩場：[[Matt-Pocock-軟體基本功在-AI-寫碼時更重要]]（主舞台演講）、[[Matt-Pocock-從點子到-AFK-實作的完整工作流]]（同一場活動的工作坊）。
