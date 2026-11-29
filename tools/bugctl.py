#!/usr/bin/env python3
import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path


def get_repo_root() -> Path:
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "--show-toplevel"],
            stderr=subprocess.DEVNULL,
            text=True,
            encoding="utf-8",
            errors="replace",
        ).strip()
        return Path(out)
    except Exception:
        return Path.cwd()


def read_clipboard() -> str:
    if not sys.stdin.isatty():
        return sys.stdin.read()

    commands = [
        ["pbpaste"],
        ["xclip", "-selection", "clipboard", "-o"],
        ["xsel", "--clipboard", "--output"],
        [
            "powershell.exe",
            "-NoProfile",
            "-Command",
            "[Console]::OutputEncoding=[System.Text.Encoding]::UTF8; Get-Clipboard -Raw",
        ],
    ]
    for cmd in commands:
        try:
            res = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                check=True,
            )
            if res.stdout:
                return res.stdout
        except Exception:
            continue
    return ""


def normalize_md_filename(name: str) -> str:
    return name if name.endswith(".md") else f"{name}.md"


def extract_entries(raw_text: str) -> list[str]:
    text = raw_text.strip()
    if not text:
        return []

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


def extract_preamble(raw_text: str) -> str:
    lines = raw_text.splitlines()
    pre: list[str] = []
    for line in lines:
        if re.match(r"^- \[[ xX]\]\s+", line):
            break
        pre.append(line)
    return "\n".join(pre).strip()


def write_entries_file(target: Path, preamble: str, entries: list[str], title_hint: str) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    head = preamble.strip() if preamble.strip() else f"# {title_hint}"
    if entries:
        body = "\n\n".join(entries) + "\n"
        target.write_text(f"{head}\n\n{body}", encoding="utf-8")
    else:
        target.write_text(f"{head}\n", encoding="utf-8")


def entry_fingerprint(entry: str) -> str:
    for line in entry.splitlines()[1:]:
        if "题干要点" in line:
            stem = re.sub(r"^\s*-\s*\*\*题干要点\*\*[：:]\s*", "", line).strip()
            cleaned = re.sub(r"[\s`$|#\-—.,，。:：;；()（）\[\]]+", "", stem).lower()
            if cleaned:
                return f"stem:{cleaned}"

    lines = entry.splitlines()
    if lines:
        head_no_id = re.sub(r"^- \[[ xX]\]\s+`[^`]+`\s*\|\s*[^|]+\|\s*", "", lines[0].strip())
        rest = "\n".join([head_no_id] + [ln for ln in lines[1:] if "重算记录" not in ln])
        cleaned_all = re.sub(r"[\s`$|#\-—.,，。:：;；()（）\[\]]+", "", rest).lower()
        return f"body:{cleaned_all}"
    return ""


def collect_existing_meta(mistake_dir: Path) -> tuple[set[str], set[str]]:
    ids: set[str] = set()
    fps: set[str] = set()
    if not mistake_dir.exists():
        return ids, fps

    id_re = re.compile(r"^- \[[ xX]\]\s+`([^`]+)`")
    for f in sorted(mistake_dir.glob("*.md")):
        content = f.read_text(encoding="utf-8")
        for line in content.splitlines():
            m = id_re.match(line.strip())
            if m:
                ids.add(m.group(1).strip().lower())
        for entry in extract_entries(content):
            fp = entry_fingerprint(entry)
            if fp:
                fps.add(fp)
    return ids, fps


def filter_and_deduplicate(
    entries: list[str], existing_ids: set[str], existing_fps: set[str]
) -> tuple[list[str], list[tuple[str, str]], int]:
    now_tag = dt.datetime.now().strftime("%H%M%S")
    seen_ids = set(existing_ids)
    seen_fps = set(existing_fps)
    out: list[str] = []
    renamed: list[tuple[str, str]] = []
    skipped_dups = 0
    seq = 0

    for entry in entries:
        fp = entry_fingerprint(entry)
        if fp and fp in seen_fps:
            skipped_dups += 1
            continue

        lines = entry.splitlines()
        m = re.match(r"^(-\s*\[[ xX]\]\s+`)([^`]+)(`.*)$", lines[0])
        if m:
            orig_id = m.group(2).strip()
            new_id = orig_id
            if new_id.lower() in seen_ids:
                base = f"{orig_id}-{now_tag}"
                candidate = base
                while candidate.lower() in seen_ids:
                    seq += 1
                    candidate = f"{base}-{seq:02d}"
                new_id = candidate
                renamed.append((orig_id, new_id))
                lines[0] = f"{m.group(1)}{new_id}{m.group(3)}"
            seen_ids.add(new_id.lower())
            entry = "\n".join(lines)

        if fp:
            seen_fps.add(fp)
        out.append(entry)

    return out, renamed, skipped_dups


def ensure_mistake_file(target: Path, title_hint: str) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists():
        target.write_text(f"# {title_hint}\n\n", encoding="utf-8")


def append_entries(target: Path, entries: list[str], title_hint: str) -> None:
    ensure_mistake_file(target, title_hint)
    existing = target.read_text(encoding="utf-8")
    sep = "" if existing.endswith("\n\n") else ("\n" if existing.endswith("\n") else "\n\n")
    block = "\n\n".join(entries) + "\n"
    target.write_text(existing + sep + block, encoding="utf-8")


def extract_answer_block(entry: str) -> str:
    ans_match = re.search(r"<!--\s*ANS:START\s*\n(.*?)\n\s*ANS:END\s*-->", entry, flags=re.DOTALL)
    if not ans_match:
        ans_match = re.search(r"<!--\s*ANS:\s*\n(.*?)\n\s*-->", entry, flags=re.DOTALL)
    if not ans_match:
        return ""
    cleaned = [re.sub(r"^  ", "", line) for line in ans_match.group(1).splitlines()]
    return "\n".join(cleaned).strip()


def cmd_paste(args: argparse.Namespace, repo_root: Path) -> int:
    raw = read_clipboard()
    entries = extract_entries(raw)
    if not entries:
        print("剪贴板或标准输入中没有检测到 '- [ ]' / '- [x]' 错题条目。", file=sys.stderr)
        return 1

    mistake_dir = repo_root / "math" / "mistakes"
    existing_ids, existing_fps = collect_existing_meta(mistake_dir)
    kept, renamed, skipped_dups = filter_and_deduplicate(entries, existing_ids, existing_fps)

    filename = normalize_md_filename(args.file)
    target = mistake_dir / filename
    if kept:
        append_entries(target, kept, filename[:-3])
        print(f"已追加 {len(kept)} 条错题到 {target.relative_to(repo_root)}")
    else:
        print(f"本次内容与已有错题完全重复，未向 {target.relative_to(repo_root)} 追加新条目。")

    if skipped_dups > 0:
        print(f"  - 已自动跳过 {skipped_dups} 条重复错题")
    for old_id, new_id in renamed:
        print(f"  - 题号冲突自动加时间戳：`{old_id}` -> `{new_id}`")
    return 0


def cmd_import_md(args: argparse.Namespace, repo_root: Path) -> int:
    src = Path(args.source)
    if not src.is_absolute():
        src = (Path.cwd() / src).resolve()

    if not src.exists():
        print(f"路径不存在：{src}", file=sys.stderr)
        return 1

    md_files = [src] if src.is_file() else sorted(src.glob("*.md"))
    all_entries: list[str] = []
    for f in md_files:
        all_entries.extend(extract_entries(f.read_text(encoding="utf-8")))

    if not all_entries:
        print("未在目标 Markdown 文件中找到错题条目。", file=sys.stderr)
        return 1

    mistake_dir = repo_root / "math" / "mistakes"
    existing_ids, existing_fps = collect_existing_meta(mistake_dir)
    kept, renamed, skipped_dups = filter_and_deduplicate(all_entries, existing_ids, existing_fps)

    filename = normalize_md_filename(args.out)
    target = mistake_dir / filename
    if kept:
        append_entries(target, kept, filename[:-3])
        print(f"已从 {len(md_files)} 个文件合入 {len(kept)} 条错题到 {target.relative_to(repo_root)}")
    else:
        print(f"合入内容均已存在，未向 {target.relative_to(repo_root)} 追加新条目。")

    if skipped_dups > 0:
        print(f"  - 已自动跳过 {skipped_dups} 条重复错题")
    for old_id, new_id in renamed:
        print(f"  - 题号冲突自动加时间戳：`{old_id}` -> `{new_id}`")
    return 0


def cmd_rm(args: argparse.Namespace, repo_root: Path) -> int:
    mistake_dir = repo_root / "math" / "mistakes"
    if not mistake_dir.exists():
        print("尚未找到 math/mistakes 目录。", file=sys.stderr)
        return 1

    target_ids = {q.strip().lower() for q in args.qids if q.strip()}
    if not target_ids and not args.clear:
        print("请指定要删除的题号（可传多个），或使用 --clear 清空目标文件中的条目。", file=sys.stderr)
        return 1

    if args.clear and not args.file:
        print("使用 --clear 时必须指定目标章节文件名，例如：bugctl.py rm ch0_Chapte1_function.md --clear", file=sys.stderr)
        return 1

    files = [mistake_dir / normalize_md_filename(args.file)] if args.file else sorted(mistake_dir.glob("*.md"))
    header_re = re.compile(r"^- \[[ xX]\]\s+`([^`]+)`")
    removed_total = 0

    for f in files:
        if not f.exists():
            continue
        raw = f.read_text(encoding="utf-8")
        preamble = extract_preamble(raw)
        entries = extract_entries(raw)

        if args.clear:
            removed_here = len(entries)
            kept: list[str] = []
        else:
            kept = []
            removed_here = 0
            for entry in entries:
                lines = entry.splitlines()
                m = header_re.match(lines[0].strip()) if lines else None
                qid = m.group(1).strip().lower() if m else ""
                if qid and qid in target_ids:
                    removed_here += 1
                else:
                    kept.append(entry)

        if removed_here > 0:
            write_entries_file(f, preamble, kept, f.stem)
            removed_total += removed_here
            print(f"[{f.name}] 已删除 {removed_here} 条条目。")

    if removed_total == 0:
        print("未匹配到要删除的条目。")
    else:
        print(f"\n共删除 {removed_total} 条条目。")
    return 0


def parse_all_items(mistake_dir: Path, specific_file: str | None) -> list[dict]:
    if not mistake_dir.exists():
        return []

    files = [mistake_dir / normalize_md_filename(specific_file)] if specific_file else sorted(mistake_dir.glob("*.md"))
    items = []
    header_re = re.compile(r"^- \[([ xX])\]\s+`([^`]+)`\s*\|\s*([^|]+?)\s*\|\s*(.+)$")

    for f in files:
        if not f.exists():
            continue
        for entry in extract_entries(f.read_text(encoding="utf-8")):
            lines = entry.splitlines()
            m = header_re.match(lines[0].strip())
            if not m:
                continue

            checked = m.group(1).lower() == "x"
            qid = m.group(2).strip()
            date_str = m.group(3).strip()
            tags_str = m.group(4).strip()

            stem = ""
            for line in lines[1:]:
                if "题干要点" in line:
                    stem = re.sub(r"^\s*-\s*\*\*题干要点\*\*[：:]\s*", "", line).strip()
                    break

            items.append(
                {
                    "file": f.name,
                    "checked": checked,
                    "id": qid,
                    "date": date_str,
                    "tags": tags_str,
                    "stem": stem,
                    "answer": extract_answer_block(entry),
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


def cmd_ans(args: argparse.Namespace, repo_root: Path) -> int:
    mistake_dir = repo_root / "math" / "mistakes"
    target_id = args.qid.strip()
    items = [x for x in parse_all_items(mistake_dir, args.file) if x["id"].lower() == target_id.lower()]

    if not items:
        print(f"未找到题号 `{target_id}`。", file=sys.stderr)
        return 1

    for idx, item in enumerate(items, 1):
        status = "已完成" if item["checked"] else "待重算"
        if idx > 1:
            print("\n" + "-" * 40)
        print(f"[{item['file']}] `{item['id']}` ({status}) | {item['tags']}")
        if item["stem"]:
            print(f"题干要点：{item['stem']}")
        print("-" * 40)
        print(item["answer"] if item["answer"] else "该题目暂未录入隐藏答案块。")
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
            if re.match(r"^- \[ \]\s+`" + re.escape(target_id) + r"`", lines[i].strip(), flags=re.IGNORECASE):
                lines[i] = re.sub(r"^- \[ \]", "- [x]", lines[i], count=1)
                changed = True
                updated_count += 1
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

    diff_check = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=repo_root)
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
    p_paste.add_argument("file", help="目标章节文件名")

    p_import = sub.add_parser("import-md", help="从本地 .md 文件或目录批量合入错题条目")
    p_import.add_argument("source", help=".md 文件路径或目录路径")
    p_import.add_argument("--out", required=True, help="目标章节文件名")

    p_rm = sub.add_parser("rm", help="删除指定 .md 文件中的指定题号条目，或清空该文件条目")
    p_rm.add_argument("qids", nargs="*", help="要删除的题号（可传多个）")
    p_rm.add_argument("--file", help="限定操作的章节文件名，例如 ch0_Chapte1_function.md")
    p_rm.add_argument("--clear", action="store_true", help="清空指定章节文件中的全部错题条目（保留标题）")

    p_todo = sub.add_parser("todo", help="列出待重算的 - [ ] 题目")
    p_todo.add_argument("file", nargs="?", help="可选：限定单个章节文件名")
    p_todo.add_argument("--tag", help="可选：按标签过滤")
    p_todo.add_argument("--limit", type=int, help="可选：最多显示 N 道题")

    p_ans = sub.add_parser("ans", help="查看指定题号的隐藏答案与解析")
    p_ans.add_argument("qid", help="题号")
    p_ans.add_argument("file", nargs="?", help="可选：限定单个章节文件名")

    p_done = sub.add_parser("done", help="将指定题号标为 - [x] 已完成")
    p_done.add_argument("qid", help="题号")
    p_done.add_argument("--note", help="可选：重算备注")

    p_commit = sub.add_parser("commit", help="单独执行 git add math/mistakes 与本地 git commit")
    p_commit.add_argument("-m", "--message", help="自定义 commit message")

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    repo_root = get_repo_root()

    handlers = {
        "paste": cmd_paste,
        "import-md": cmd_import_md,
        "rm": cmd_rm,
        "todo": cmd_todo,
        "ans": cmd_ans,
        "done": cmd_done,
        "commit": cmd_commit,
    }
    return handlers[args.command](args, repo_root)


if __name__ == "__main__":
    raise SystemExit(main())
