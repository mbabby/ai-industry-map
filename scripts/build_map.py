#!/usr/bin/env python3
"""
AI 产业链研究地图自动化构建与校验脚本（纯 Python 3 标准库，无第三方依赖）

功能：
1. 解析 notes/*.md 与 companies/*.md 的 YAML frontmatter；
2. 将带 frontmatter 的新笔记自动补入对应 topics/*/README.md 与 notes/README.md；
3. 自动同步所有 topics/*/README.md 中的“共N个入口”计数；
4. 基于 companies/*.md 的 aliases 与笔记 frontmatter 自动生成每家公司的反向关联笔记与 companies/README.md 总表；
5. 自动重建 catalog.json 与根目录 README.md 的版本统计行；
6. 执行发布前硬校验：JSON 合法性、相对链接完整性、隐私与内部链接脱敏检查。

用法：
  python3 scripts/build_map.py          # 自动更新索引并校验
  python3 scripts/build_map.py --check  # 仅校验，不改文件
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import re
import sys
from typing import Dict, List, Tuple

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOPICS_DIR = ROOT / "topics"
NOTES_DIR = ROOT / "notes"
COMPANIES_DIR = ROOT / "companies"

PRIVACY_PATTERNS = [
    "/Users/lijie",
    "app.notion.com",
    "notion.so",
]


def parse_frontmatter(text: str) -> Tuple[Dict[str, object], str]:
    """轻量解析极简 YAML frontmatter（支持标量与 [a, b] 行内列表）。"""
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text
    raw = text[4:end]
    body = text[end + 5 :]
    meta: Dict[str, object] = {}
    for line in raw.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        k, v = line.split(":", 1)
        k = k.strip()
        v = v.strip()
        if v.startswith("[") and v.endswith("]"):
            inner = v[1:-1].strip()
            if not inner:
                meta[k] = []
            else:
                meta[k] = [
                    item.strip().strip('"').strip("'")
                    for item in inner.split(",")
                    if item.strip()
                ]
        else:
            meta[k] = v.strip('"').strip("'")
    return meta, body


def extract_h1(text: str, fallback: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def replace_between(text: str, start_marker: str, end_marker: str, replacement: str) -> str:
    pattern = re.compile(
        re.escape(start_marker) + r".*?" + re.escape(end_marker),
        re.DOTALL,
    )
    new_block = f"{start_marker}\n{replacement}\n{end_marker}"
    if pattern.search(text):
        return pattern.sub(lambda _: new_block, text, count=1)
    return text.rstrip() + "\n\n" + new_block + "\n"


def sync_notes_index(notes_meta: List[Dict[str, object]], check_only: bool) -> None:
    index_path = NOTES_DIR / "README.md"
    if not index_path.exists():
        return
    content = index_path.read_text(encoding="utf-8")
    existing_files = set(re.findall(r"\[阅读全文\]\(([^)]+)\)", content))
    added_lines = []
    for n in notes_meta:
        fname = str(n["filename"])
        if fname not in existing_files:
            added_lines.append(f"| {n['title']} | [阅读全文]({fname}) |")
    if added_lines and not check_only:
        content = content.rstrip() + "\n" + "\n".join(added_lines) + "\n"
        index_path.write_text(content, encoding="utf-8")


def sync_topics(notes_meta: List[Dict[str, object]], check_only: bool) -> List[Dict[str, str]]:
    topic_records: List[Dict[str, str]] = []
    for topic_dir in sorted(TOPICS_DIR.iterdir()):
        readme = topic_dir / "README.md"
        if not topic_dir.is_dir() or not readme.exists():
            continue
        slug = topic_dir.name
        text = readme.read_text(encoding="utf-8")
        title = extract_h1(text, slug)
        topic_records.append(
            {
                "title": title,
                "path": f"topics/{slug}/README.md",
                "kind": "topic",
            }
        )

        # 检查带 frontmatter 的笔记是否已挂载到该板块表格
        existing_links = set(re.findall(r"\(\.\./\.\./notes/([^)]+)\)", text))
        to_add: List[str] = []
        for n in notes_meta:
            meta = n["meta"]
            primary = meta.get("primary_topic", "")
            cross = meta.get("cross_topics", [])
            if not isinstance(cross, list):
                cross = []
            if slug != primary and slug not in cross:
                continue
            fname = str(n["filename"])
            if fname in existing_links:
                continue
            summary = str(meta.get("summary") or "新增归档笔记。")
            prefix = "跨环节关联：" if slug != primary else ""
            to_add.append(
                f"| [{n['title']}](../../notes/{fname}) | {prefix}{summary} |"
            )

        if to_add:
            # 插入到已有笔记表格末尾
            table_pattern = re.compile(
                r"(\| 原笔记 \| 阅读用途 \|\n\| --- \| --- \|\n(?:(?:\|.*\n)+))",
                re.MULTILINE,
            )
            m = table_pattern.search(text)
            if m:
                block = m.group(1).rstrip("\n") + "\n" + "\n".join(to_add) + "\n"
                text = text[: m.start(1)] + block + text[m.end(1) :]

        # 自动校正“共N个入口。”计数
        table_match = re.search(
            r"\| 原笔记 \| 阅读用途 \|\n\| --- \| --- \|\n((?:\|.*\n?)+)",
            text,
        )
        if table_match:
            rows = [
                ln for ln in table_match.group(1).splitlines() if ln.strip().startswith("|")
            ]
            count = len(rows)
            text = re.sub(r"共\d+个入口。", f"共{count}个入口。", text, count=1)

        if not check_only:
            readme.write_text(text, encoding="utf-8")

    return topic_records


def sync_companies(notes_meta: List[Dict[str, object]], check_only: bool) -> List[Dict[str, str]]:
    company_records: List[Dict[str, str]] = []
    if not COMPANIES_DIR.exists():
        return company_records

    summary_rows: List[str] = []
    for cpath in sorted(COMPANIES_DIR.glob("*.md")):
        if cpath.name == "README.md":
            continue
        raw = cpath.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(raw)
        name = str(meta.get("name") or extract_h1(body, cpath.stem))
        ticker = str(meta.get("ticker") or "未上市")
        sector = str(meta.get("sector") or "-")
        role = str(meta.get("role") or "-")
        updated = str(meta.get("updated") or dt.date.today().isoformat())
        aliases = meta.get("aliases", [])
        if not isinstance(aliases, list):
            aliases = []
        alias_lowers = [a.lower() for a in aliases if a]

        matched_notes: List[Dict[str, object]] = []
        for n in notes_meta:
            nmeta = n["meta"]
            n_companies = nmeta.get("companies", [])
            if not isinstance(n_companies, list):
                n_companies = []
            n_companies_low = [str(c).lower() for c in n_companies]
            title_low = str(n["title"]).lower()
            hit = any(a in n_companies_low for a in alias_lowers) or any(
                a in title_low for a in alias_lowers
            )
            if hit:
                matched_notes.append(n)

        if matched_notes:
            lines = [
                f"- [{n['title']}](../notes/{n['filename']})"
                for n in matched_notes
            ]
            backlinks_md = "\n".join(lines)
        else:
            backlinks_md = "- 暂无直接关联笔记。"

        updated_text = replace_between(
            raw,
            "<!-- AUTO-BACKLINKS-START -->",
            "<!-- AUTO-BACKLINKS-END -->",
            backlinks_md,
        )
        if not check_only and updated_text != raw:
            cpath.write_text(updated_text, encoding="utf-8")

        company_records.append(
            {
                "title": f"公司雷达｜{name}",
                "path": f"companies/{cpath.name}",
                "kind": "company",
            }
        )
        summary_rows.append(
            f"| [{name}]({cpath.name}) | {ticker} | {sector} | {role} | {len(matched_notes)} 篇 | {updated} |"
        )

    # 自动生成 companies/README.md
    companies_readme = COMPANIES_DIR / "README.md"
    readme_md = (
        "# 核心公司横向雷达\n\n"
        "按公司/标的横向串联十个产业链板块中的分散笔记，聚焦**当前定位、核心判断、关键指标与证伪线**，避免按时间线翻找零散播客。\n\n"
        "上级：[AI产业链｜总览、技术路线与公司地图](../README.md) · 新增卡片参考：[公司卡片模板](../templates/company.md)\n\n"
        "## 已建档标的\n\n"
        "| 公司 | 代码/状态 | 核心所在板块 | 产业链角色 | 自动关联笔记 | 最近更新 |\n"
        "| --- | --- | --- | --- | --- | --- |\n"
        + "\n".join(summary_rows)
        + "\n\n"
        "## 使用约定\n\n"
        "- 本目录及每家公司底部的关联笔记列表均由 `python3 scripts/build_map.py` 自动维护，无需手工更新链接。\n"
        "- 公司卡片仅记录公开事实、行业判断与证伪信号；个人仓位、买卖计划与风控规则保留在私人 Notion 投资系统，不写入公开仓库。\n"
    )
    if not check_only:
        companies_readme.write_text(readme_md, encoding="utf-8")

    return company_records


def update_root_readme(
    snapshot_date: str,
    topic_count: int,
    company_count: int,
    note_count: int,
    check_only: bool,
) -> None:
    readme_path = ROOT / "README.md"
    text = readme_path.read_text(encoding="utf-8")
    new_line = (
        f"- 当前版本：{snapshot_date}，{topic_count} 个专题入口、"
        f"{company_count} 家核心公司雷达、{note_count} 份归档笔记（含原始素材记录）。"
    )
    updated = re.sub(
        r"^- 当前版本：.*$",
        new_line,
        text,
        count=1,
        flags=re.MULTILINE,
    )
    if not check_only and updated != text:
        readme_path.write_text(updated, encoding="utf-8")


def update_catalog(
    snapshot_date: str,
    topic_records: List[Dict[str, str]],
    company_records: List[Dict[str, str]],
    notes_meta: List[Dict[str, object]],
    check_only: bool,
) -> None:
    note_records = [
        {
            "title": str(n["title"]),
            "path": f"notes/{n['filename']}",
            "kind": "note",
        }
        for n in notes_meta
    ]
    payload = {
        "snapshot_date": snapshot_date,
        "topics": len(topic_records),
        "companies": len(company_records),
        "notes": len(note_records),
        "records": topic_records + company_records + note_records,
    }
    if not check_only:
        (ROOT / "catalog.json").write_text(
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )


def validate_repo() -> List[str]:
    errors: List[str] = []
    # 1. JSON 校验
    try:
        catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
        for rec in catalog.get("records", []):
            p = ROOT / rec["path"]
            if not p.exists():
                errors.append(f"catalog.json 指向不存在文件: {rec['path']}")
    except Exception as exc:
        errors.append(f"catalog.json 解析失败: {exc}")

    # 2. 相对链接与隐私检查
    md_files = (
        [ROOT / "README.md", ROOT / "CHANGELOG.md", NOTES_DIR / "README.md"]
        + sorted(TOPICS_DIR.glob("*/README.md"))
        + (sorted(COMPANIES_DIR.glob("*.md")) if COMPANIES_DIR.exists() else [])
        + sorted(NOTES_DIR.glob("*.md"))
    )
    seen = set()
    for p in md_files:
        if not p.exists() or p in seen:
            continue
        seen.add(p)
        text = p.read_text(encoding="utf-8")
        # 跳过代码块检查
        cleaned = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        for m in re.findall(r"\]\(([^)]+)\)", cleaned):
            if m.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_str = m.split("#", 1)[0]
            if not target_str:
                continue
            target = (p.parent / target_str).resolve()
            if not target.exists():
                errors.append(f"断链 [{p.relative_to(ROOT)}] -> {m}")
        for pat in PRIVACY_PATTERNS:
            if pat in text:
                errors.append(f"疑似隐私/内部链接泄露 [{p.relative_to(ROOT)}]: 包含 '{pat}'")

    return errors


def load_notes() -> List[Dict[str, object]]:
    # 尽量沿用 notes/README.md 的既有顺序，新增文件追加在末尾
    index_path = NOTES_DIR / "README.md"
    ordered_names: List[str] = []
    if index_path.exists():
        ordered_names = re.findall(r"\[阅读全文\]\(([^)]+)\)", index_path.read_text(encoding="utf-8"))

    all_files = {p.name: p for p in NOTES_DIR.glob("*.md") if p.name != "README.md"}
    final_order = [n for n in ordered_names if n in all_files]
    for name in sorted(all_files.keys()):
        if name not in final_order:
            final_order.append(name)

    notes_meta: List[Dict[str, object]] = []
    for name in final_order:
        p = all_files[name]
        raw = p.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(raw)
        title = extract_h1(body, p.stem)
        notes_meta.append({"filename": name, "title": title, "meta": meta})
    return notes_meta


def main() -> int:
    parser = argparse.ArgumentParser(description="Build and validate AI industry map.")
    parser.add_argument("--check", action="store_true", help="仅校验，不修改文件")
    parser.add_argument(
        "--date",
        default=dt.date.today().isoformat(),
        help="快照日期（默认今天 YYYY-MM-DD）",
    )
    args = parser.parse_args()

    notes_meta = load_notes()
    sync_notes_index(notes_meta, args.check)
    topic_records = sync_topics(notes_meta, args.check)
    company_records = sync_companies(notes_meta, args.check)
    update_root_readme(
        args.date,
        len(topic_records),
        len(company_records),
        len(notes_meta),
        args.check,
    )
    update_catalog(args.date, topic_records, company_records, notes_meta, args.check)

    errors = validate_repo()
    if errors:
        print(f"校验失败（共 {len(errors)} 处）：")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(
        f"校验通过！topics={len(topic_records)}, companies={len(company_records)}, "
        f"notes={len(notes_meta)}, date={args.date}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
