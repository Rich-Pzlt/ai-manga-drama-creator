#!/usr/bin/env python3
"""assemble.py 单元测试：在仓库根目录运行 python3 -m unittest discover -s tests"""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from assemble import assemble, rewrite_ratio  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = {
    t["id"]: t
    for t in json.loads((ROOT / "prompts" / "templates.json").read_text(encoding="utf-8"))["templates"]
}
EXAMPLE = json.loads((ROOT / "examples" / "storyboard.example.json").read_text(encoding="utf-8"))


class AssembleTest(unittest.TestCase):
    def test_example_renders_horizontal_by_default(self):
        errors, lines = assemble(EXAMPLE, TEMPLATES, "16:9")
        self.assertEqual(errors, [])
        text = "\n".join(lines)
        self.assertIn("画幅：16:9", text)
        self.assertIn("共 3 个镜头", text)
        self.assertNotIn("9:16", text)
        self.assertNotIn("竖屏", text)

    def test_missing_variables_abort_without_output(self):
        board = {"title": "x", "shots": [{"template": "ancient-giant-reveal", "vars": {}}]}
        errors, lines = assemble(board, TEMPLATES, "16:9")
        self.assertTrue(errors)
        self.assertEqual(lines, [])
        self.assertIn("缺变量", errors[0])

    def test_unknown_template_reported(self):
        board = {"shots": [{"template": "no-such-template", "vars": {}}]}
        errors, lines = assemble(board, TEMPLATES, "16:9")
        self.assertTrue(errors)
        self.assertIn("未知模板", errors[0])
        self.assertEqual(lines, [])

    def test_rewrite_ratio_wording(self):
        self.assertEqual(rewrite_ratio("10秒，9:16竖屏", "16:9"), "10秒，16:9横屏")
        self.assertEqual(rewrite_ratio("10 seconds, 9:16 vertical", "16:9"),
                         "10 seconds, 16:9 horizontal")
        self.assertEqual(rewrite_ratio("10秒，16:9横屏", "9:16"), "10秒，9:16竖屏")

    def test_all_template_defaults_are_horizontal(self):
        for template in TEMPLATES.values():
            self.assertEqual(template["ratio"], "16:9", template["id"])


if __name__ == "__main__":
    unittest.main()
