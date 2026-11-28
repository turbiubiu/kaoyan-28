#!/usr/bin/env python3
import argparse
import datetime as dt
import os
import re
import subprocess
import sys
from pathlib import Path


def get_repo_root() -> Path:
    """Locate git repo root if available, otherwise fall back to cwd."""
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "--show-toplevel"],
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
        return Path(out)
    except Exception:
        return Path.cwd()


def read_clipboard() -> str:
    """Read text from system clipboard across macOS, Linux, and Windows."""
    if not sys.stdin.isatty():
        return sys.stdin.read()

    commands = [
        ["pbpaste"],
        ["xclip", "-selection", "clipboard", "-o"],
        ["xsel", "--clipboard", "--output"],
        ["powershell.exe", "-NoProfile", "-Command", "Get-Clipboard"],
    ]
    for cmd in commands:
        try:
            res = subprocess.run(cmd, capture_output=True, text=True, check=True)
            if res.stdout:
                return res.stdout
        except Exception:
            continue
    return ""


def normalize_md_filename(name: str) -> str:
    return name if name.endswith(".md") else f"{name}.md"


def extract_entries(raw_text: str) -> list[str]:
    """Extract '- [ ] ...' or '- [x] ...' blocks from pasted or imported Markdown."""
    text = raw_text.strip()
    if not text:
        return []

    # Strip outer ```markdown ... ``` fence if present
    text = re.sub(r"^```(?:markdown|md)?\s*\n", "", text)
    text = re.sub(r"\n```\s*$", "", text)

    lines = text.splitlines()
    entries: list[str] = []
    current: list[str] = []

    for line in lines:
        if re.match(r"^- \[[ xX]\]\s+", line):
            if current:
                entries.append("\n".join(current).strip())
            current = [line]
        elif current:
            current.append(line)

    if current:
        entries.append("\n".join(current).strip())

    return entries


def ensure_mistake_file(target: Path, title_hint: str) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists():
        heading = f"# {title_hint}\n\n"
        target.write_text(heading, encoding="utf-8")


def cmd_paste(args: argparse.Namespace, repo_root: Path) -> int:
    raw = read_clipboard()
    entries = extract_entries(raw)
    if not entries:
        print("剪贴板或标准输入中没有检测到 '- [ ]' / '- [x]' 错题条目。", file=sys.stderr)
        return 1

    filename = normalize_md_filename(args.file)
    target = repo_root / "math" / "mistakes" / filename
    ensure_mistake_file(target, filename[:-3])

    existing = target.read_text(encoding="utf-8")
    sep = "" if existing.endswith("\n\n") else ("\n" if existing.endswith("\n") else "\n\n")
    block = "\n\n".join(entries) + "\n"
    target.write_text(existing + sep + block, encoding="utf-8")

    print(f"已追加 {len(entries)} 条错题到 {target.relative_to(repo_root)}")
    return 0


def cmd_import_md(args: argparse.Namespace, repo_root: Path) -> int:
    src = Path(args.source)
    if not src.is_absolute():
        src = (Path.cwd() / src).resolve()

    if not src.exists():
        print(f"路径不存在：{src}", file=sys.stderr)
        return 1

    md_files: list[Path] = []
    if src.is_file():
        md_files = [src]
    elif src.is_dir():
        md_files = sorted(src.glob("*.md"))

    all_entries: list[str] = []
    for f in md_files:
        all_entries.extend(extract_entries(f.read_text(encoding="utf-8")))

    if not all_entries:
        print("未在目标 Markdown 文件中找到错题条目。", file=sys.stderr)
        return 1

    filename = normalize_md_filename(args.out)
    target = repo_root / "math" / "mistakes" / filename
    ensure_mistake_file(target, filename[:-3])

    existing = target.read_text(encoding="utf-8")
    sep = "" if existing.endswith("\n\n") else ("\n" if existing.endswith("\n") else "\n\n")
    block = "\n\n".join(all_entries) + "\n"
    target.write_text(existing + sep + block, encoding="utf-8")

    print(f"已从 {len(md_files)} 个文件合入 {len(all_entries)} 条错题到 {target.relative_to(repo_root)}")
    return 0


def parse_all_items(mistake_dir: Path, specific_file: str | None) -> list[dict]:
    if not mistake_dir.exists():
        return []

    if specific_file:
        files = [mistake_dir / normalize_md_filename(specific_file)]
    else:
        files = sorted(mistake_dir.glob("*.md"))

    items = []
    header_re = re.compile(r"^- \[([ xX])\]\s+`([^`]+)`\s*\|\s*([^|]+?)\s*\|\s*(.+)$")

    for f in files:
        if not f.exists():
            continue
        lines = f.read_text(encoding="utf-8").splitlines()
        for idx, line in enumerate(lines):
            m = header_re.match(line.strip())
            if m:
                checked = m.group(1).lower() == "x"
                qid = m.group(2).strip()
                date_str = m.group(3).strip()
                tags_str = m.group(4).strip()
                stem = ""
                for lookahead in range(idx + 1, min(idx + 5, len(lines))):
                    if "题干要点" in lines[lookahead]:
                        stem = re.sub(r"^\s*-\s*\*\*题干要点\*\*[：:]\s*", "", lines[lookahead]).strip()
                        break
                items.append(
                    {
                        "file": f.name,
                        "checked": checked,
                        "id": qid,
                        "date": date_str,
                        "tags": tags_str,
                        "stem": stem,
                    }
                )
    return items


def cmd_todo(args: argparse.Namespace, repo_root: Path) -> int:
    mistake_dir = repo_root / "math" / "mistakes"
    items = [x for x in parse_all_items(mistake_dir, args.file) if not x["checked"]]

    if args.tag:
        tag_query = args.tag if args.tag.startswith("#") else f"#{args.tag}"
        items = [x for x in items if tag_query in x["tags"]]

    if args.limit:
        items = items[: args.limit]

    if not items:
        print("当前没有匹配的待重算 `- [ ]` 错题。")
        return 0

    for item in items:
        print(f"[{item['file']}] `{item['id']}` | {item['tags']} | {item['stem']}")
    print(f"\n共 {len(items)} 道待重算题目。")
    return 0


def cmd_done(args: argparse.Namespace, repo_root: Path) -> int:
    mistake_dir = repo_root / "math" / "mistakes"
    if not mistake_dir.exists():
        print("尚未找到 math/mistakes 目录。", file=sys.stderr)
        return 1

    target_id = args.qid.strip()
    today = dt.date.today().isoformat()
    note = args.note.strip() if args.note else f"{today} 闭卷重算通过"
    updated_count = 0

    for f in sorted(mistake_dir.glob("*.md")):
        lines = f.read_text(encoding="utf-8").splitlines()
        changed = False
        i = 0
        while i < len(lines):
            if re.match(r"^- \[ \]\s+`" + re.escape(target_id) + r"`", lines[i].strip()):
                lines[i] = re.sub(r"^- \[ \]", "- [x]", lines[i], count=1)
                changed = True
                updated_count += 1
                # Update 重算记录 line if present within next 5 lines
                for j in range(i + 1, min(i + 6, len(lines))):
                    if "重算记录" in lines[j]:
                        lines[j] = f"  - **重算记录**：{note}"
                        break
            i += 1
        if changed:
            f.write_text("\n".join(lines) + "\n", encoding="utf-8")

    if updated_count == 0:
        print(f"未找到未完成的题号 `{target_id}`。", file=sys.stderr)
        return 1

    print(f"已标记 `{target_id}` 为已完成 `- [x]`（更新 {updated_count} 处）。")
    return 0


def cmd_commit(args: argparse.Namespace, repo_root: Path) -> int:
    target_path = "math/mistakes"
    subprocess.run(["git", "add", target_path], cwd=repo_root, check=True)

    diff_check = subprocess.run(
        ["git", "diff", "--cached", "--quiet"],
        cwd=repo_root,
    )
    if diff_check.returncode == 0:
        print("math/mistakes 没有新的变更需要提交。")
        return 0

    msg = args.message or f"math(mistakes): update {dt.date.today().isoformat()}"
    subprocess.run(["git", "commit", "-m", msg], cwd=repo_root, check=True)
    print(f"已提交本地变更：{msg}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Kaoyan Math II Bug Tracker CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    p_paste = sub.add_parser("paste", help="从剪贴板或标准输入追加错题条目到指定章节文件")
    p_paste.add_argument("file", help="目标章节文件名，例如 ch01-function-limit-continuity.md")

    p_import = sub.add_parser("import-md", help="从本地 .md 文件或目录批量合入错题条目")
    p_import.add_argument("source", help=".md 文件路径或包含多个 .md 的文件夹路径")
    p_import.add_argument("--out", required=True, help="目标章节文件名")

    p_todo = sub.add_parser("todo", help="列出待重算的 - [ ] 题目")
    p_todo.add_argument("file", nargs="?", help="可选：限定单个章节文件名")
    p_todo.add_argument("--tag", help="可选：按标签过滤，如 极限 或 #泰勒/等价阶数错")
    p_todo.add_argument("--limit", type=int, help="可选：最多显示 N 道题")

    p_done = sub.add_parser("done", help="将指定题号标为 - [x] 已完成")
    p_done.add_argument("qid", help="题号，例如 660-CH01-042")
    p_done.add_argument("--note", help="可选：重算备注")

    p_commit = sub.add_parser("commit", help="单独执行 git add math/mistakes 与本地 git commit")
    p_commit.add_argument("-m", "--message", help="自定义 commit message")

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    repo_root = get_repo_root()

    if args.command == "paste":
        return cmd_paste(args, repo_root)
    if args.command == "import-md":
        return cmd_import_md(args, repo_root)
    if args.command == "todo":
        return cmd_todo(args, repo_root)
    if args.command == "done":
        return cmd_done(args, repo_root)
    if args.command == "commit":
        return cmd_commit(args, repo_root)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())