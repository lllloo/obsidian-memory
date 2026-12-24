#!/usr/bin/env python3
"""vault-lint 機械層掃描：死連結、孤立頁、frontmatter、tag 盤點、raw 消化缺口。

在 vault root 執行；輸出 machine-readable lines（一行一發現），由主 agent 組裝報告：

  DEADLINK:<file>:<target>   wikilink 或 markdown 式內部連結指向不存在的檔案
  ORPHAN:<file>              wiki 內容頁無其他 wiki 內容頁入連（index/raw/schema/自連不算）
  FM:<file>:<問題>           frontmatter 缺欄、wiki metadata 約束、tags 格式錯誤，或 wiki 檔名含空格
  TAG:<tag>:<count>          tag 盤點（同義異寫漂移由主 agent 判讀）
  RAWGAP:<file>              raw 檔未被任何 wiki 頁引用（待消化原料）
  INDEXGAP:<dir>:<file>      index 漏登（wiki 索引缺失時另列 INDEXGAP:wiki:01.index.md；
                             wiki 頁登在主索引或任一子索引都算，子索引本身要被主索引連到）
  INDEXDRIFT:wiki:<file>     wiki 索引行（主索引與子索引）摘要與該頁 description 不一致（以 description 為準）
  BASEIDX:<dir>              該 index 用 .base 動態清單，跳過漏登檢查
  SUMMARY:<key>=<value>      各類計數
  SCAN:complete              掃描正常跑完的標記（熔斷用：無此行或有 ERROR: 行 → 該輪不退場）

用法：python3 .agents/skills/vault-lint/scripts/lint_scan.py
"""

import argparse
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# 掃描邊界：cards/topics 與系統外 feeds 不掃、不解析。
EXCLUDED_TOP = {
    "cards", "topics", "feeds",
    ".obsidian", ".clipper", ".agents", ".claude", ".git",
    "node_modules", "public", "quartz",
}

REQUIRED_FIELDS = ("title", "created", "updated", "tags")
WIKI_REQUIRED_FIELDS = ("title", "description", "created", "updated", "parent", "tags")
FRONTMATTER_ORDER = (
    "title", "description", "created", "updated", "verified", "source", "published",
    "parent", "last_sync_id", "draft", "tags",
)
VERIFIED_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
WIKI_PARENT = "[[wiki/01.index]]"
WIKI_PARENT_YAML = f'"{WIKI_PARENT}"'
DESCRIPTION_MIN = 30
DESCRIPTION_MAX = 80

WIKILINK_RE = re.compile(r"\[\[([^\[\]]+?)\]\]")
MDLINK_RE = re.compile(r"\]\(([^)]+)\)")
FENCE_RE = re.compile(r"^```.*?^```", re.MULTILINE | re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
INDEX_ENTRY_RE = re.compile(r"^- \[\[([^\[\]|#]+)(?:\|[^\[\]]*)?\]\] — (.+)$", re.MULTILINE)
# wiki 目錄頁：主索引 01.index.md，以及子索引 NN.index-<slug>.md（如 02.index-ai-engineer.md）。
# 子索引收系列型來源的單場頁，讓主索引維持在每次 Query 都讀得起的大小。
WIKI_INDEX_NAME_RE = re.compile(r"^\d{2}\.index(-[a-z0-9-]+)?\.md$")


def is_excluded(path: Path) -> bool:
    parts = path.parts
    if not parts:
        return False
    if parts[0] in EXCLUDED_TOP or parts[0].startswith("."):
        return True
    return False


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def parse_frontmatter(text: str) -> dict:
    """極簡 frontmatter 解析：取 top-level key、原始順序與 tags list。"""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    fm: dict = {"_field_order": []}
    current_key = None
    for line in lines[1:]:
        if line.strip() == "---":
            break
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            current_key = m.group(1)
            fm["_field_order"].append(current_key)
            fm[current_key] = m.group(2).strip()
            if current_key == "tags":
                fm.setdefault("_tag_items", [])
        elif current_key == "tags":
            item = re.match(r"^\s+-\s+(.+)$", line)
            if item:
                fm["_tag_items"].append(item.group(1).strip().strip('"'))
    return fm


def unquote_scalar(value: str) -> str:
    """移除簡單 YAML scalar 的一層成對引號，供值與字數驗證。"""
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] == '"':
        try:
            decoded = json.loads(value)
            return decoded if isinstance(decoded, str) else value
        except json.JSONDecodeError:
            return value[1:-1]
    if len(value) >= 2 and value[0] == value[-1] == "'":
        return value[1:-1].replace("''", "'")
    return value


def extract_links(text: str) -> list:
    """抽 wikilink 目標；先剝 code fence 與 inline code 避免範例誤判。"""
    body = FENCE_RE.sub("", text)
    body = INLINE_CODE_RE.sub("", body)
    targets = []
    for raw in WIKILINK_RE.findall(body):
        t = raw.split("|", 1)[0].split("#", 1)[0].strip()
        if t:
            targets.append(t)
    return targets


def extract_md_targets(text: str) -> list:
    """抽 markdown 式內部 .md/.base 連結目標；剝 code 後濾外部 URL 與純錨點。

    治理層（AGENTS.md、schema/*）的互連按慣例是 markdown 式而非 wikilink，
    這些連結不在 extract_links 的偵測面內，故另抽並以相對路徑解析。
    """
    body = FENCE_RE.sub("", text)
    body = INLINE_CODE_RE.sub("", body)
    targets = []
    for raw in MDLINK_RE.findall(body):
        t = raw.strip()
        if t.startswith(("http://", "https://", "mailto:", "#")):
            continue
        t = t.split("#", 1)[0].strip()
        if t.endswith(".md") or t.endswith(".base"):
            targets.append(t)
    return targets


def main() -> int:
    argparse.ArgumentParser().parse_args()

    root = Path(".")
    if not (root / "schema" / "vault-map.md").is_file():
        print("ERROR:not-vault-root（找不到 schema/vault-map.md，請在 vault root 執行）")
        return 1

    # ---- 收集檔案宇宙（連結解析範圍：全 vault 減去排除區）----
    universe = [
        p for p in root.rglob("*")
        if p.suffix in (".md", ".base") and p.is_file() and not is_excluded(p.relative_to(root))
    ]
    rel = {p: p.relative_to(root).as_posix() for p in universe}

    # 限定路徑精確比對 vault-relative 路徑；無路徑者沿用檔名解析。
    # .base 必須帶副檔名，.md 則可省略。
    by_path: dict = {}
    by_name: dict = {}
    for p in universe:
        if p.suffix == ".md":
            name, path = p.stem, rel[p][:-3]
        else:
            name, path = p.name, rel[p]
        by_name.setdefault(name, set()).add(p)
        by_path.setdefault(path, set()).add(p)

    def resolve_wikilink(target: str) -> set:
        """死連結與入連共用解析結果，無效路徑不降級為檔名。"""
        key = target[:-3] if target.endswith(".md") else target
        lookup = by_path if "/" in key else by_name
        return lookup.get(key, set())

    # ---- 逐檔抽連結、frontmatter ----
    texts, fms, outlinks, mdlinks = {}, {}, {}, {}
    for p in universe:
        if p.suffix != ".md":
            continue
        texts[p] = read_text(p)
        fms[p] = parse_frontmatter(texts[p])
        outlinks[p] = extract_links(texts[p])
        mdlinks[p] = extract_md_targets(texts[p])

    inbound: dict = {}
    for p, targets in outlinks.items():
        for t in targets:
            for target in resolve_wikilink(t):
                inbound.setdefault(target, set()).add(p)

    findings = {k: [] for k in ("DEADLINK", "ORPHAN", "FM", "RAWGAP", "INDEXGAP", "INDEXDRIFT", "BASEIDX")}

    def top_of(p: Path) -> str:
        return rel[p].split("/", 1)[0]

    def is_wiki_content_page(p: Path) -> bool:
        """wiki 知識圖譜中的內容頁；目錄頁只負責導航，不算知識互連。"""
        return top_of(p) == "wiki" and not WIKI_INDEX_NAME_RE.match(p.name)

    # ---- DEADLINK：wiki/raw/schema + root AGENTS.md 內指向不存在檔案的連結 ----
    # wikilink 用上述共用解析器；markdown 式連結用相對 containing file 的路徑解析。
    def is_linkcheck_target(p: Path) -> bool:
        return top_of(p) in ("wiki", "raw", "schema") or rel[p] == "AGENTS.md"

    for p in texts:
        if not is_linkcheck_target(p):
            continue
        for t in outlinks[p]:
            if resolve_wikilink(t):
                continue
            findings["DEADLINK"].append(f"DEADLINK:{rel[p]}:{t}")
        for t in mdlinks[p]:
            if not (p.parent / t).is_file():
                findings["DEADLINK"].append(f"DEADLINK:{rel[p]}:{t}")

    # ---- ORPHAN：wiki 內容頁無其他 wiki 內容頁入連 ----
    # index 是每頁必登錄的導航入口；raw/schema 也不是知識圖譜中的內容頁。
    # 若把它們算成有效入連，只有目錄或治理文件指向的頁會被誤判為已互連。
    for p in texts:
        if not is_wiki_content_page(p):
            continue
        linkers = {
            q for q in inbound.get(p, set()) - {p}
            if is_wiki_content_page(q)
        }
        if not linkers:
            findings["ORPHAN"].append(f"ORPHAN:{rel[p]}")

    # ---- FM：基本缺欄 / tags 格式 + wiki 內容頁 metadata 約束 ----
    # raw 維持 write-once，且 Web Clipper description 有明確豁免；wiki-only
    # 約束不可套到 raw，避免每輪產生無法合法修補的固定噪音。
    for p in texts:
        if top_of(p) not in ("wiki", "raw"):
            continue
        fm = fms[p]
        # 檔名規則只管 agent 自己命名的 wiki 頁；raw 的檔名可能來自 Web Clipper，且 write-once 不能改名。
        if top_of(p) == "wiki" and any(ch.isspace() for ch in p.name):
            findings["FM"].append(f"FM:{rel[p]}:filename-space")
        if top_of(p) == "raw" and fm.get("draft") == "true":
            continue
        required = WIKI_REQUIRED_FIELDS if is_wiki_content_page(p) else REQUIRED_FIELDS
        missing = [f for f in required if f not in fm]
        if missing:
            findings["FM"].append(f"FM:{rel[p]}:missing={','.join(missing)}")
        if "tags" in fm and fm.get("tags") and not fm.get("_tag_items"):
            findings["FM"].append(f"FM:{rel[p]}:tags-not-list")
        if not is_wiki_content_page(p):
            continue

        if "description" in fm:
            description_length = len(unquote_scalar(fm["description"]))
            if not DESCRIPTION_MIN <= description_length <= DESCRIPTION_MAX:
                findings["FM"].append(
                    f"FM:{rel[p]}:description-length={description_length}"
                )
        if "parent" in fm and fm["parent"] != WIKI_PARENT_YAML:
            findings["FM"].append(f"FM:{rel[p]}:parent-invalid")
        # verified 是選填的最後核對日；有寫就必須是日期，否則無法拿來排序抽查。
        if "verified" in fm and not VERIFIED_DATE.fullmatch(
            unquote_scalar(fm["verified"])
        ):
            findings["FM"].append(f"FM:{rel[p]}:verified-invalid")

        rank = {field: index for index, field in enumerate(FRONTMATTER_ORDER)}
        ordered_fields = [
            field for field in fm.get("_field_order", []) if field in rank
        ]
        positions = [rank[field] for field in ordered_fields]
        if positions != sorted(positions):
            findings["FM"].append(f"FM:{rel[p]}:field-order")

    # ---- TAG 盤點（wiki + raw）----
    tag_counts: dict = {}
    for p in texts:
        if top_of(p) in ("wiki", "raw"):
            for t in fms[p].get("_tag_items", []):
                tag_counts[t] = tag_counts.get(t, 0) + 1
    tag_lines = [f"TAG:{t}:{c}" for t, c in sorted(tag_counts.items(), key=lambda x: (-x[1], x[0]))]

    # ---- RAWGAP：raw 檔未被任何 wiki 頁引用 ----
    # clippings 落地不自動 ingest（使用者明指才處理），未被 wiki 引用是正常狀態、不是缺口
    for p in texts:
        if top_of(p) != "raw" or p.name == "01.index.md" or fms[p].get("draft") == "true":
            continue
        if rel[p].startswith("raw/clippings/"):
            continue
        linkers = inbound.get(p, set())
        if not any(top_of(q) == "wiki" for q in linkers):
            findings["RAWGAP"].append(f"RAWGAP:{rel[p]}")

    # ---- INDEXGAP / BASEIDX：raw 各資料夾 index 漏登 ----
    for idx in sorted((root / "raw").rglob("01.index.md")):
        folder = idx.parent
        idx_text = texts.get(idx, "")
        drel = folder.relative_to(root).as_posix()
        if ".base" in idx_text:
            findings["BASEIDX"].append(f"BASEIDX:{drel}")
            continue
        for f in sorted(folder.glob("*.md")):
            if f.name == "01.index.md":
                continue
            if f.stem not in idx_text:
                findings["INDEXGAP"].append(f"INDEXGAP:{drel}:{f.name}")

    # ---- INDEXGAP（wiki）：wiki 頁存在但未登錄主索引或任一子索引 ----
    # wiki 索引是查詢入口與去重防線,漏登的頁對 Query 形同不存在。
    # 子索引要從主索引走得到，否則登在裡面的頁一樣找不到。
    wiki_idx = root / "wiki" / "01.index.md"
    wiki_idx_text = texts.get(wiki_idx, "")
    sub_indexes = sorted(
        p for p in texts
        if top_of(p) == "wiki" and p != wiki_idx and WIKI_INDEX_NAME_RE.match(p.name)
    )
    if (root / "wiki").is_dir() and wiki_idx not in texts:
        findings["INDEXGAP"].append("INDEXGAP:wiki:01.index.md")
    for sub in sub_indexes:
        if sub.stem not in wiki_idx_text:
            findings["INDEXGAP"].append(f"INDEXGAP:wiki:{sub.name}")
    all_idx_text = "\n".join([wiki_idx_text] + [texts[sub] for sub in sub_indexes])
    for p in texts:
        if is_wiki_content_page(p) and p.stem not in all_idx_text:
            findings["INDEXGAP"].append(f"INDEXGAP:wiki:{p.name}")

    # ---- INDEXDRIFT：索引行摘要必須等於該頁 description ----
    # 兩處手抄會各自漂移；description 是單一事實來源，索引行照抄。
    for target, summary in INDEX_ENTRY_RE.findall(all_idx_text):
        for page in resolve_wikilink(target.strip()):
            if not is_wiki_content_page(page) or "description" not in fms.get(page, {}):
                continue
            if summary.strip() != unquote_scalar(fms[page]["description"]):
                findings["INDEXDRIFT"].append(f"INDEXDRIFT:wiki:{page.name}")

    # ---- 輸出 ----
    for key in ("DEADLINK", "ORPHAN", "FM", "RAWGAP", "INDEXGAP", "INDEXDRIFT", "BASEIDX"):
        for line in findings[key]:
            print(line)
    for line in tag_lines:
        print(line)
    for key in ("DEADLINK", "ORPHAN", "FM", "RAWGAP", "INDEXGAP", "INDEXDRIFT"):
        print(f"SUMMARY:{key.lower()}={len(findings[key])}")
    print(f"SUMMARY:tags={len(tag_counts)}")
    scanned_targets = sum(1 for p in texts if is_linkcheck_target(p))
    print(f"SUMMARY:scanned={scanned_targets}")
    print("SCAN:complete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
