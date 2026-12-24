from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "fetch_check.mjs"
FILLER = "這一段是正文內容，用來讓擷取器把這個元素判定為主文，長度要超過長段落的門檻才會納入比對。" * 3


def page() -> str:
    sections = [
        ("intro", "開場", "甲"),
        # id 內含 defuddle 部分比對清單上的 -search，整節會被當成搜尋元件刪掉。
        ("measure-the-search-you-want", "量你要的搜尋", "乙"),
        ("closing", "收尾", "丙"),
    ]
    body = "".join(
        f'<section id="{sid}"><h2>{title}</h2><p>{mark}{FILLER}</p><p>{mark}第二段{FILLER}</p></section>'
        for sid, title, mark in sections
    )
    return f"<html><head><title>測試頁</title></head><body><main><article><h1>測試頁</h1>{body}</article></main></body></html>"


class FetchCheckTest(unittest.TestCase):
    def run_check(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["node", str(SCRIPT), *args], capture_output=True, text=True, check=False
        )

    def test_section_removed_by_slug_id_is_reported_and_recovered(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            html = Path(tmp) / "page.html"
            out = Path(tmp) / "out.md"
            html.write_text(page(), encoding="utf-8")

            result = self.run_check(str(html), "--out", str(out), "--relaxed")
            if result.returncode == 3:
                self.skipTest("defuddle 未安裝")

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("MISSING:heading:", result.stdout)
            self.assertIn("RECOVERED:heading:量你要的搜尋", result.stdout)
            self.assertIn("CHECK:complete", result.stdout)
            self.assertIn("量你要的搜尋", out.read_text(encoding="utf-8"))

    def test_missing_source_is_a_usage_error(self) -> None:
        result = self.run_check()
        if result.returncode == 3:
            self.skipTest("defuddle 未安裝")
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
