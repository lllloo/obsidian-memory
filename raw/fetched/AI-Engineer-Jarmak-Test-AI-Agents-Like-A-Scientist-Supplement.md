---
title: Don't Trust Your AI Agents. Test Them Like a Scientist — Stephanie Jarmak（補漏段落）
description: Jarmak 演講官方閱讀頁的補漏段落：grep 回傳 295 檔含 6 個標準答案時 recall 與 precision 的取捨
created: 2026-12-18
updated: 2026-12-18
source: https://ai.engineer/talks/A3FL_zTQKU0-dont-trust-your-ai-agents-test-them
published: 2026-10-23
tags:
  - ai-agent
  - testing
  - evaluation
---

> 本檔補 [[AI-Engineer-Jarmak-Test-AI-Agents-Like-A-Scientist]] 落地時 defuddle 漏抓的官方閱讀頁 05 節。2026-12-18 取現行官方網頁 HTML，依頁面目錄的章節 id 截出該節，移除內嵌 SVG 後以 defuddle 轉 markdown，圖片的 `/api/` 相對路徑改成絕對網址，文字未改。官方頁沒有修改日期，無法確認這些段落是原檔落地時就有、還是之後才補寫。

05 [8:35 ↗](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=515s)

### Returning 295 files is not the same as finding the right six

The search-tool comparison also exposes a measurement choice. In Jarmak's example, **Claude** used `grep` and returned 295 files—the “entire kitchen sink” approach. All six files in the answer key were present. The other 289 files did not affect recall.

![Scoring audit shows 295 returned files, six reference files found, recall 1.0, precision 0.020339 and an F-beta score of 0.025295 with beta 0.5.](https://ai.engineer/api/talk-essay-media/c5bc0ac0f90f6efb3e323d92f526571341fe7d8fbf89aebdce43b7fd0dd16acb)

The example finds all six reference files among 295 returned files. The slide specifies recall 1.0, precision 0.020339 and an F-beta score of 0.025295 with beta 0.5; relevance beyond the reference set was not established.

Two retrieval measures answer different questions:

- **Recall:** What fraction of the reference files did the search retrieve? Here it found six out of six, for a recall of one.
- **Precision:** What fraction of the returned files matched the reference set? Here six out of 295 matched, or about 2%.

Jarmak describes wanting a balance of precision and recall. The scorer used an F-beta score with beta 0.5, which gives precision more weight than recall.

The business objective decides which tradeoff matters. A search that returns every possibly relevant item can be appropriate under a recall-focused objective and poor under a precision-sensitive one. Before adopting a single benchmark score, ask what its validator measures and why that criterion was chosen. A higher score answers the validator's question; it only answers yours if those questions align.
