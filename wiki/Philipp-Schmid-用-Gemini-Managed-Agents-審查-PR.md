---
title: Philipp Schmid 用 Gemini Managed Agents 審查 PR
description: 以 GitHub 審查員區分檔案、對話與帳號如何接續，核對代理伺服器代入密鑰和憑證輪替的限制
created: 2026-12-17
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/8y9S9nh60zQ-afk-engineering-part-2-gemini-managed-agents
published: 2026-12-10
parent: "[[wiki/01.index]]"
tags:
  - coding-agent
  - agent-framework
  - mcp
---

# Philipp Schmid 用 Gemini Managed Agents 審查 PR

兩個 agent 要共用剛裝好的 GitHub CLI，第二個卻不需要讀第一個的整段對話。Philipp Schmid 在 AFK Engineering 第二場示範，把檔案、對話和身分分開處理，就能具體說明下一次審查會繼承什麼。來源見 [[AI-Engineer-Schmid-AFK-Engineering-Part-2-Gemini-Managed-Agents]] 與 [Google 工作坊練習](https://github.com/google-gemini/gemini-managed-agents-workshop/blob/main/PROMPTS.md)。

## 重用哪一部分

| 要接續的工作 | 需要指明的東西 | 還要另行決定 |
|---|---|---|
| [讀前一輪的檔案或使用已安裝的 CLI](https://www.youtube.com/watch?v=8y9S9nh60zQ&t=312s) | `environment_id` 指向遠端工作環境 | 平行審不同 PR 時，是否分開工作目錄或環境，避免共用中的檔案互相覆寫 |
| [繼續上次的追問](https://www.philschmid.de/managed-agents-gh) | `previous_interaction_id` 接續互動歷史 | 若還要用舊檔案，也要指定對應環境。左列文章範例用的 `antigravity-preview-05-2026` 已[停止服務](https://aistudio.google.com/docs/deprecations#managed-agents)，要改成 `antigravity-preview-09-2026` |
| [套用同一套審查規則](https://www.youtube.com/watch?v=8y9S9nh60zQ&t=1254s) | 儲存的 `pr-reviewer` 設定 | GitHub 看到哪個帳號，取決於實際授權的憑證 |

兩種 ID 都會過期：託管環境閒置後[只保留 7 天](https://aistudio.google.com/docs/agent-environment#limitations)，互動紀錄[付費層預設留 55 天、免費層 1 天](https://aistudio.google.com/docs/interactions-overview)。隔更久才審一次時，不能只靠記下的 ID 接續（官方文件，2026-12-24 查，預覽期可能再變）。

[第一個練習](https://www.youtube.com/watch?v=8y9S9nh60zQ&t=1104s)要求串流顯示審查公開 PR 的過程。第二個練習才將審查者存起來。任何 PR 內容都應視為不受信任的材料，這條規則放在每次都讀的 `AGENTS.md`。具體怎麼審查則放在需要時才載入的 skill。

## 能送出請求，誰看得到密鑰

[28:41](https://www.youtube.com/watch?v=8y9S9nh60zQ&t=1721s) 的環境變數範例裡，sandbox 只讀到替代值。對外連線經過代理伺服器，目的地符合指定範圍才代入真正的密鑰。[31:41](https://www.youtube.com/watch?v=8y9S9nh60zQ&t=1901s) 的遠端 MCP 練習則讓應用程式完成 GitHub OAuth，將取得的 token 存入憑證庫，再把憑證參照交給 GitHub MCP 設定。

應用程式在登入時仍接觸真實 token。即使模型讀不到它，送到 GitHub 的請求仍可行使帳號權限。只需讀取變更時，應選用對應的唯讀權限。[工作坊解答](https://github.com/google-gemini/gemini-managed-agents-workshop/blob/solution/server/auth.ts)卻要求 `repo` scope，[依 GitHub 文件](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/scopes-for-oauth-apps)可寫入公開與私有倉庫的程式碼；要唯讀，可改用只給 Read 權限的 fine-grained token。練習也把「成功讀取 PR」與「確認 sandbox 中看不到真實 token」分成兩項檢查，最後要求刪除測試憑證。

**憑證輪替有兩種說法（2026-12-17 查核）。** [33:21 口述](https://www.youtube.com/watch?v=8y9S9nh60zQ&t=2001s)建議建立新憑證、換掉參照後淘汰舊憑證。[講者文章](https://www.philschmid.de/managed-agents-credentials)和 [Google 輪替文件](https://aistudio.google.com/docs/agent-credentials#rotate-a-credential)也示範依原 ID 呼叫 `credentials.update` 更新密鑰。因此勿引用「只能換 ID」。此處依文件核對，未實際輪替帳號憑證。

若從語音啟動審查，[[Thor-Schaeff-用-Gemini-Live-把語音交給遠端-agent]] 說明應用程式何時才真的送出工作。如何限制這份工作可做的事，見 [[AI-Engineer-演講精華-人離開後的任務邊界]]。
