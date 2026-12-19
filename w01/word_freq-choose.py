"""英文文本词频统计。

用法示例：
    python word_freq-choose.py input.txt
    python word_freq-choose.py a.txt b.txt
    python word_freq-choose.py input.txt --stop
    python word_freq-choose.py input.txt -n 50 -o result.csv
"""
import argparse
import csv
import string
import sys
from collections import Counter

# 常见英文虚词。不过滤的话 the / a / is 永远占据榜首，实词排名看不出意义。
STOP_WORDS = frozenset("""
a an the is are was were be been being am
of to in on at by for with from about as into
and or but not no nor so if then than
it its this that these those there here
i you he she we they me him her us them my your his
""".split())


def read_text(path):
    """读取 UTF-8 文本；文件不存在或编码不符时提示并退出。"""
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"找不到文件：{path}", file=sys.stderr)
        sys.exit(1)
    except UnicodeDecodeError:
        print(f"编码无法识别，请先转成 UTF-8：{path}", file=sys.stderr)
        sys.exit(1)


def count_words(text, stop_words=frozenset()):
    """清标点、统一小写、去掉停用词，返回词频 Counter。

    顺序不能变：先 lower 才能过滤大小写混写的停用词，
    先去标点才能让 "the," 匹配上 "the"。
    """
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    return Counter(w for w in text.split() if w and w not in stop_words)


def top_words(counter, n=20):
    """按次数降序、同次数按字母升序，返回前 n 名。"""
    return sorted(counter.items(), key=lambda kv: (-kv[1], kv[0]))[:n]


def write_csv(rows, path):
    """导出为 CSV。

    utf-8-sig 带 BOM，Excel 打开才不会乱码；
    newline="" 避免 Windows 下每行之间多出空行。
    """
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["rank", "word", "count"])
        for i, (word, count) in enumerate(rows, 1):
            writer.writerow([i, word, count])


def build_parser():
    ap = argparse.ArgumentParser(description="统计英文文本词频")
    ap.add_argument("files", nargs="+", help="一个或多个文本文件")
    ap.add_argument("-n", "--top", type=int, default=20, metavar="N",
                    help="输出前 N 名，默认 20")
    ap.add_argument("--stop", action="store_true", help="过滤英文停用词")
    ap.add_argument("-o", "--out", metavar="PATH", help="导出 CSV 的路径")
    return ap


def main():
    args = build_parser().parse_args()

    if args.top < 1:
        print("--top 必须是正整数", file=sys.stderr)
        sys.exit(1)

    stop = STOP_WORDS if args.stop else frozenset()

    # 多个文件的词频累加进同一个 Counter
    total = Counter()
    for path in args.files:
        total += count_words(read_text(path), stop)

    if not total:
        print("没有统计到任何单词", file=sys.stderr)
        sys.exit(1)

    rows = top_words(total, args.top)

    if len(args.files) > 1:
        head = f"合并 {len(args.files)} 个文件，共 {len(total)} 个不同的词"
    else:
        head = f"共 {len(total)} 个不同的词"
    if args.stop:
        head += "（已过滤停用词）"

    if len(rows) < len(total):
        tail = f"以下是词频前 {len(rows)} 名"
    else:
        tail = "以下是全部"
    print(f"{head}，{tail}：")
    for word, count in rows:
        print(f"{word:<12}{count}")

    if args.out:
        write_csv(rows, args.out)
        print(f"\n已导出 {args.out}")


if __name__ == "__main__":
    main()
