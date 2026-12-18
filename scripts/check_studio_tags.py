"""Check a single YouTube Studio tags line from standard input."""
import sys
import unicodedata


def check(line):
    line = line.rstrip("\r\n")
    if len(line.splitlines()) != 1 or any(c in line for c in "#＃，、"):
        raise ValueError("请提交一行不带 # 的标签，使用英文逗号分隔。")
    seen = set()
    for i, raw in enumerate(line.split(","), 1):
        tag = raw.strip()
        visible = [c for c in unicodedata.normalize("NFC", tag)
                   if unicodedata.category(c)[0] not in "CMZ"]
        if len(visible) < 2:
            raise ValueError(f"第 {i} 项 {tag!r} 少于两个字符，请补全或移除。")
        if tag.casefold() in seen:
            raise ValueError(f"第 {i} 项 {tag!r} 重复。")
        seen.add(tag.casefold())
    if "fotor" not in [t.strip() for t in line.split(",")]:
        raise ValueError("缺少小写 fotor。")
    return len(seen)


if __name__ == "__main__":
    try:
        count = check(sys.stdin.read())
    except ValueError as error:
        sys.exit(str(error))
    print(f"已通过检查，共 {count} 个标签。")
