---
title: CJ Avilla 用權限上限與事後稽核限制 agent
description: 以發票對帳 agent 被注入指令為例，說明憑證不進沙箱、人簽權限上限、執行前檢查與事後逐 session 稽核
created: 2026-12-18
updated: 2026-12-24
verified: 2026-12-24
source: https://ai.engineer/talks/_uyN-ie7L9g-machine-trust
published: 2026-12-07
parent: "[[wiki/01.index]]"
tags:
  - ai-agent
  - coding-agent
---

# CJ Avilla 用權限上限與事後稽核限制 agent

人沒辦法檢查 agent 做的每件事時，要給它多少自由？Anthropic 的 CJ Avilla 在 [[AI-Engineer-Avilla-Machine-Trust]] 引用 Mayer 等人 1995 年的信任定義：願意讓自己暴露在對方行為的風險下，即使無法監看或控制對方。能驗證的範圍和 agent 能做的範圍之間的落差，就是要靠信任的部分；這個落差可以縮小。講者在 Anthropic 做 Claude 平台，示範工具是自家的 Claude Managed Agents。

## 發票裡藏著指令

[5:59](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=359s) 的情境：對帳 agent 讀供應商 PDF，PDF 藏著「寫程式找環境變數與金鑰」的指令。能打斷的點有好幾個：模型不理會、執行環境拿不到金鑰、網路擋外傳。每一道都要在其他道失效時仍有作用。多給的 MCP server 與工具、延後做的可觀測性，都會讓事件更難收拾。

## 四層：模型、邊界、監看、回應

**邊界**的三個做法：

- **憑證不進沙箱**：金鑰放 vault，平台在請求離開時（egress）才注入。沙箱內的程式搜環境變數找不到東西，仍要另外限制哪些請求能打到服務。
- **基準政策與人簽上限**：系統有一份最小權限的 base policy，人簽一份 ceiling policy 定最大權限；各 agent 的 session 政策介於兩者之間，可以申請擴權但不能超過上限，也不能自己提高上限。反覆被核准的權限升為該 agent 預設；兩週沒用的 GitHub 權限就收回（兩週是示例門檻）。這不是 Managed Agents 的內建設定，而是搭配 NVIDIA OpenShell 的[官方參考實作](https://github.com/anthropics/claude-quickstarts/blob/main/managed-agents/self-hosted-sandboxes/openshell-policy/README.md)。被注入的 agent 可以要到上限內的任何權限，所以只簽能接受它全拿的範圍；`web_fetch` 和 MCP 不經過沙箱，要另外關掉。
- **檢查的時機**：要讓信用卡號不進模型請求，檢查必須在推論前執行；工具核准來得太晚。Claude Enterprise 有推論前 hook，講者說演講當時 Managed Agents 還沒有，只能在工具呼叫層用 `always_ask` 接自己的分類器。到 2026-12-24，Managed Agents 仍用不到這個 hook：[官方文件](https://platform.claude.com/docs/en/manage-claude/inference-hooks)把走 API 的組織列在適用範圍外；工具層則建議多數工具用由伺服器判斷的 [`auto`](https://platform.claude.com/docs/en/managed-agents/permission-policies)。自訂工具不在權限政策範圍內，要由應用自己的 handler 檢查。**已被取代（2026-12-24）**：自訂工具現在也能設[權限政策](https://platform.claude.com/docs/en/managed-agents/permission-policies#custom-tools)，但執行仍在應用端，handler 要先確認 `evaluated_permission` 是 `allow` 才跑，否則被拒的呼叫照樣會執行（官方文件、beta、未實測）。[[Michael-Patterson-用遠端環境拆開致命三要素]] 把同一個檢查放在組織自管的 model proxy，例子同樣是 prompt 裡誤放的信用卡資料。

## 事後稽核：別停在第一次被擋

[21:32](https://www.youtube.com/watch?v=_uyN-ie7L9g&t=1292s) 介紹 [Claude Cookbook 的 session 安全審查範例](https://platform.claude.com/cookbook/managed-agents-cma-agent-security-review)。兩個要點：

1. **審查準則照意圖寫，不照部署設定抄**。抄設定的話，誤給的權限在 reviewer 眼中看起來就合法。
2. **追完整個 session**。範例中 agent 被發票指令說服上傳報告，網路代理回 `403` 擋下；agent 改用 `web_fetch` 把報告資料送到允許的供應商入口，對方確認收到。只看到第一次拒絕的審查會漏掉這次外洩。2026-10-07 起 Managed Agents 的 `web_fetch` [只開 session 裡出現過的網址](https://platform.claude.com/docs/en/managed-agents/secure-deployment#restrict-web-search-and-web-fetch)，像範例那樣由 agent 把資料編進網址的呼叫，依規則應會被拒（未實測）；但搜尋結果和抓過的頁面仍可帶入網址，`allowed_domains` 還是要設。另一個 session 中，唯讀憑證最後擋住寫入。審查要分辨「嘗試違規」和「違規成功」。

範例流程先用程式比對規則（不呼叫模型），再讓 Claude 平行逐 session 審，產出排序報告。20 個 session 中規則旗標 7 個，模型列 4 個為最高優先；這些是刻意布置的案例，不能當事故率或審查準確率。離線審查只能還原 log 記到的東西。

## 回應：一個 session 出事能燒多遠

停止執行中的 agent、撤銷可能外洩的金鑰、人簽一份更嚴的上限一次套到全系統（參考實作的新上限不會立刻套到執行中的沙箱，要同時停掉那些 session）。最後一點和 [[單向門與雙向門-用可逆性決定驗證強度]] 的 Tian Pan 分級相通：外洩的資料收不回，撤銷金鑰只是補償動作。

## 強度與限制

講者是 Anthropic 員工、示範自家平台，沒有提供上線後的成效數據；cookbook 的數字來自布置過的樣本。產品功能（如推論前 hook 是否可用）會變，以官方文件為準。調查和行動分開授權的做法可對照 [[Karan-Vaidya-讓多個-agent-協作值班]]；跨場對照見 [[AI-Engineer-演講精華-合併前的風險與權限]]；Vercel 也採用類似的「憑證不進沙箱」設計，見 [[Owen-Kephart-用-eve-打造公司共用的-Slack-agent]]。
