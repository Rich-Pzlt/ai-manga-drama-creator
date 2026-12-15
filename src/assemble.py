#!/usr/bin/env python3
"""分镜组装：storyboard JSON + prompts/templates.json -> 可直接粘贴的镜头提示词。

用法（在仓库根目录）：
  python3 src/assemble.py examples/storyboard.example.json -o prompts.md
  python3 src/assemble.py my-storyboard.json --ratio 9:16 -o prompts-vertical.md

分镜格式：
  {"title": "...", "shots": [{"template": "<模板 id>", "vars": {...}}, ...]}
英文变量与中文不同时，可在镜头里加 "vars_en" 覆盖同名变量。

项目默认画幅为横屏 16:9。--ratio 可强制统一画幅，并同步改写提示词正文
里内嵌的画幅与横/竖屏措辞。缺变量或模板不存在时逐镜头报错中止，
不产出半成品。
"""
import argparse
import json
import sys
from pathlib import Path

RATIOS = ("16:9", "9:16", "4:3")
DEFAULT_RATIO = "16:9"
REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_TEMPLATES = REPO_ROOT / "prompts" / "templates.json"


def rewrite_ratio(text: str, ratio: str) -> str:
    """把提示词正文里内嵌的画幅与横/竖屏措辞改写为目标画幅。"""
    if ratio == "16:9":
        text = text.replace("9:16竖屏", "16:9横屏").replace("9:16 vertical", "16:9 horizontal")
    elif ratio == "9:16":
        text = text.replace("16:9横屏", "9:16竖屏").replace("16:9 horizontal", "9:16 vertical")
    for r in RATIOS:
        if r != ratio:
            text = text.replace(r, ratio)
    return text


def assemble(board: dict, templates: dict, ratio: str) -> tuple[list[str], list[str]]:
    """返回 (错误列表, 渲染行)。有错误时渲染行为空。"""
    errors: list[str] = []
    rendered: list[tuple[int, dict, str, str]] = []
    for i, shot in enumerate(board.get("shots", []), 1):
        template = templates.get(shot.get("template"))
        if template is None:
            errors.append(f"镜头{i}: 未知模板 {shot.get('template')}（可用: {', '.join(templates)}）")
            continue
        variables = shot.get("vars", {})
        missing = [v["name"] for v in template["variables"] if not str(variables.get(v["name"], "")).strip()]
        if missing:
            errors.append(f"镜头{i} [{template['id']}] 缺变量: {', '.join(missing)}")
            continue
        zh = rewrite_ratio(template["prompt_zh"].format(**variables), ratio)
        en = rewrite_ratio(
            template["prompt_en"].format(**{**variables, **shot.get("vars_en", {})}), ratio
        )
        rendered.append((i, template, zh, en))

    if errors:
        return errors, []

    lines = [
        f"# {board.get('title', '分镜提示词')}",
        "",
        f"画幅：{ratio} · 共 {len(rendered)} 个镜头",
        "",
    ]
    for i, template, zh, en in rendered:
        lines += [
            f"## 镜头 {i}｜{template['title_zh']}（{ratio}，{template['duration']}）",
            "",
            "**中文提示词**",
            "",
            zh,
            "",
            "**负面约束**",
            "",
            template["negative"],
            "",
            "**English prompt**",
            "",
            en,
            "",
            "**Negative**",
            "",
            template["negative_en"],
            "",
        ]
    return [], lines


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("storyboard", help="分镜 JSON 文件")
    parser.add_argument("--templates", default=str(DEFAULT_TEMPLATES), help="模板库 JSON 路径")
    parser.add_argument("--ratio", choices=RATIOS, default=DEFAULT_RATIO,
                        help=f"统一画幅（默认 {DEFAULT_RATIO} 横屏）")
    parser.add_argument("-o", "--out", default="prompts.md", help="输出 Markdown 路径")
    args = parser.parse_args()

    templates = {
        t["id"]: t
        for t in json.loads(Path(args.templates).read_text(encoding="utf-8"))["templates"]
    }
    board = json.loads(Path(args.storyboard).read_text(encoding="utf-8"))

    errors, lines = assemble(board, templates, args.ratio)
    if errors:
        print("组装中止，先补齐：\n" + "\n".join(errors), file=sys.stderr)
        return 1

    Path(args.out).write_text("\n".join(lines), encoding="utf-8")
    print(f"OK: {len(board.get('shots', []))} 个镜头 -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
