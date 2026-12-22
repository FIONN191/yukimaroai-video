"""Validate the exact single line pasted into Caption your Short / Title."""
import argparse
import re
import sys


def check(raw, count=5):
    # Accept one file terminator, never discard spaces from the caption.
    line = re.sub(r"(?:\r\n|\r|\n)\Z", "", raw)
    if not line or line.splitlines() != [line] or line != line.strip():
        raise ValueError("标题和 #话题须合并为一行，去掉首尾空白和多余换行。")
    if len(line) > 100:
        raise ValueError(f"整行 {len(line)} 字，超过 100 字。请精简标题或换用更短的完整话题。")
    title, sep, tail = line.partition(" #")
    tags = ("#" + tail).split(" ") if sep else []
    if not title or "#" in title or "＃" in line or not tags:
        raise ValueError("先写标题，再空一格接全部 #话题。")
    if any(not re.fullmatch(r"#[^#\s]+", tag) for tag in tags):
        raise ValueError("每个话题以 # 开头，话题之间用一个空格分隔。")
    if len(tags) != count or len(set(t.casefold() for t in tags)) != len(tags):
        raise ValueError(f"请使用 {count} 个不同的话题。")
    if "#fotor" not in tags:
        raise ValueError("缺少精确小写 #fotor。")
    return len(line)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--count", type=int, default=5, help="用户指定的话题数，默认 5")
    args = parser.parse_args()
    try:
        size = check(sys.stdin.read(), args.count)
    except ValueError as error:
        sys.exit(str(error))
    print(f"Shorts 标题和话题已通过检查，共 {size}/100 字。")
