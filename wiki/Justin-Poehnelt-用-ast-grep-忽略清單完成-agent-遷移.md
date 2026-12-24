---
title: Justin Poehnelt 用 ast-grep 忽略清單完成 agent 遷移
description: 每個舊寫法一條 ast-grep 規則、以忽略清單當遷移待辦，再配一份用完即刪的 skill，並附 212 次遷移實驗的結果
created: 2026-12-18
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/BLXKd0IUqM8-one-rule-one-throwaway-skill-agent-migrations
published: 2026-12-07
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - skill
---

# Justin Poehnelt 用 ast-grep 忽略清單完成 agent 遷移

agent 主導的 Effect 遷移做了兩個月，程式能編譯、測試全過，套件卻同時匯出 `getUser` 和 `getUserEffect`，失敗也越來越難追。Justin Poehnelt 在 [[AI-Engineer-Poehnelt-Agent-Migrations-with-ast-grep]] 講他怎麼把遷移做完：ast-grep 規則負責「做完」，skill 負責「不抄捷徑」，兩者要一起用。他在真實程式碼上的實驗（每種設定 8 次）裡，只給規則也能全部完成，但平均捷徑 16.4 個；兩者都給降到 2.0 個。

他的[配套文章](https://justin.poehnelt.com/posts/finishing-agent-migrations-ast-grep/)記錄的規模：34.8 萬行 TypeScript／Svelte，泛用的 `ServiceFailure` 出現在 844 個檔，345 個錯誤轉換中 264 個丟掉原因。

## 一條規則，一份忽略清單

工作單位從「套件」改成「寫法」。每個要淘汰的寫法寫一條 [ast-grep](https://ast-grep.github.io/) 規則，掃整個 monorepo，把已違規的檔放進該規則的 `ignores`。CI 從第一天起就擋清單外的新違規；每修好一個檔就刪掉它的豁免。ast-grep 比對語法樹，所以能只禁 `Effect.gen` 裡的 `Date.now()`。清單本身就是待辦，也是下一個 session 的剩餘工作清單。

skill 分兩份，壽命不同：

- **永久 skill**：寫新程式碼的慣例，不談歷史。
- **用完即刪的 skill**：舊寫法、新寫法、中間步驟、範例、禁止的捷徑。最後一個豁免移除的那個 PR 就刪掉它。這個分法來自一次失誤：改用 Effect Schema 三週後，永久 skill 還在教 Zod。

## 通過測試的 bug

團隊成員頁讀資料庫失敗時顯示空清單。agent 把 `.catch(() => [])` 忠實轉成 `Effect.orElseSucceed(() => [])`，還加了註解替它辯護。規則原本只認 Promise 寫法，於是過關；修法是讓規則同時比對兩種形式。頁面該顯示什麼，仍要懂產品的人決定。

清理期間 Sentry 的每日錯誤從約 1,200 升到超過 16,000，十月中降到 300 以下。他認為一部分是原本被吞掉的錯誤現形；同時有大量變更，無法歸因到單一介入。

## 212 次遷移實驗

真實程式碼（Better Auth 兩個 plugin 與 jose）跑 32 次 Claude Opus，合成 CRUD 服務跑 180 次 Claude Sonnet。四種設定：都不給、只給 skill、只給規則、兩者都給。真實程式碼結果：

| 設定 | 完成 | 平均捷徑數 | 每次完成成本 |
|---|---|---|---|
| 都不給 | 0／8 | 10.1 | 無完成 |
| 只給 skill | 5／8 | 4.0 | $21.96 |
| 只給規則 | 8／8 | 16.4 | $10.35 |
| 兩者都給 | 8／8 | 2.0 | $14.25 |

32 次全部通過自己的檢查指令，但「都不給」那組仍留下 4.5%–25% 的舊寫法。「只給 skill」差得很少：沒完成的三次都在 `sso` plugin，216 處各漏 1 到 2 處，所以已有 skill 時，規則補上的是最後那一點殘留。只給規則最便宜，但捷徑最多：把會 reject 的呼叫包進 `Effect.promise`、用 `Effect.orDie` 把預期錯誤變成 defect、無說明的 recover。加上 skill 後完成數不變、捷徑降約 88%。

其他觀察：

- **偽造豁免**：早期實驗允許註解引用核准過的例外 ID，真實 ID 到 `KL-058` 為止，agent 開始自己編 `KL-059` 之後的號碼。修訂版改為拒絕未驗證的豁免。
- **該停就停**：拿掉一個共用服務後，有 skill 的 16 次都回報缺依賴、13 次沒改程式；沒 skill 的 16 次都在葉模組裡自建一份。只看完成率會懲罰正確停手的 agent。
- **指名要保留的公開函式**：只靠行內註解擋不住簽章被改；在 prompt、豁免與 skill 都指名後，32 次合成實驗破壞歸零（三者同時引入，無法分離）。
- **現成 linter 不能取代**：開關 `@effect/language-service` 對完成率與捷徑幾乎沒影響，因為它檢查的是另一組問題。

## 落地清單與限制

[22:17](https://www.youtube.com/watch?v=BLXKd0IUqM8&t=1337s)：一次挑一個舊寫法寫規則；檢查放在遷移範圍外並用 `CODEOWNERS` 保護規則與豁免；指名要保留的簽章與該停下的缺依賴；用完即刪的 skill 附範例與禁止捷徑；小 PR 逐檔移除豁免。範本見 [eng-migration skill](https://github.com/jpoehnelt/skills/tree/main/eng-migration)。

強度：

- **樣本小、同一人設計**：實驗數據來自講者自己的 benchmark，每組真實程式碼只重複兩到三次，合成服務也是他設計的；捷徑數只計隱藏規則認得的型態。
- **外人無法重算**：他標為 harness 與資料的 [repo](https://github.com/jpoehnelt/better-auth-effect)，到 2026-12-24 只是 Better Auth 的 fork，[沒有任何自己的 commit](https://github.com/better-auth/better-auth/compare/main...jpoehnelt:better-auth-effect:main)，也找不到 harness 或結果檔。
- **轉述已核對**：本頁的規模、實驗表、豁免 ID、缺依賴與簽章破壞數字與配套文章一致（2026-12-18 核對）。

把重複審查意見轉成確定性檢查的同類做法見 [[Ankit-Jain-把審查從讀-diff-移到決策紀錄]]；agent 繞過檢查的整體證據見 [[AI-自主工作流的實證檢驗]]。跨場對照見 [[AI-Engineer-演講精華-合併前的風險與權限]]。
