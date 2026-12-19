# w01 · 英文文本词频统计

读取英文文本，统计每个单词出现的次数，支持多文件合并、停用词过滤与 CSV 导出。

## 功能

- 清除标点、统一小写后统计词频
- 按「次数降序、同次数按字母升序」排序输出
- 支持一次统计多个文件，词频累加
- 可选过滤英文停用词（the / a / is 等）
- 可导出 CSV，Excel 直接打开不乱码

## 运行方式

需要 Python 3.8+，无第三方依赖。

```bash
# 默认输出前 20 名
python word_freq-choose.py input.txt

# 只看前 5 名
python word_freq-choose.py input.txt -n 5

# 过滤停用词后再统计
python word_freq-choose.py input.txt --stop

# 多个文件合并统计，并导出 CSV
python word_freq-choose.py a.txt b.txt --stop -o result.csv
```

`input.txt` 是随仓库附带的示例文本，可直接用于测试。

不给参数时打印用法提示并以退出码 2 结束；文件不存在时给出提示、退出码 1，不会抛出异常堆栈。

## 参数

| 参数 | 说明 |
|---|---|
| `files` | 一个或多个文本文件，空格分隔 |
| `-n`, `--top N` | 输出前 N 名，默认 20 |
| `--stop` | 过滤英文停用词 |
| `-o`, `--out PATH` | 导出 CSV 的路径 |

## 输出示例

`python word_freq.py input.txt`：

```
共 15 个不同的词，以下是全部：
fox         4
the         4
quick       3
a           2
dog         2
and         1
away        1
barks       1
brown       1
is          1
jumps       1
lazy        1
over        1
runs        1
still       1
```

`python word_freq.py input.txt --stop`：

```
共 11 个不同的词（已过滤停用词），以下是全部：
fox         4
quick       3
dog         2
away        1
barks       1
brown       1
jumps       1
lazy        1
over        1
runs        1
still       1
```

两者对比：过滤后 `the`（4 次）、`a`（2 次）、`and`（1 次）、`is`（1 次）全部消失，不同词数由 15 降到 11，实词排名整体前移。

多文件合并（同一文件传两次，次数翻倍）：

```
合并 2 个文件，共 15 个不同的词，以下是词频前 3 名：
fox         8
the         8
quick       6
```

左列固定 12 字符宽，不足补空格，因此右侧次数列上下对齐。

`-o result.csv` 导出的内容：

```
rank,word,count
1,fox,4
2,quick,3
3,dog,2
```

## 实现要点

- `str.maketrans` + `translate` 一次性删除所有英文标点（`strip` 只能去首尾）
- `lower()` 统一大小写，避免 `The` 与 `the` 被算成两个词
- 停用词用 `frozenset` 存储，成员判断 O(1)，且不可变、可安全用作默认参数
- 过滤顺序必须是「lower → 去标点 → split → 过滤停用词」：先转小写才能匹配大小写混写的停用词，先删标点才能让 `the,` 匹配上 `the`
- `collections.Counter` 统计词频，多文件用 `+=` 累加
- `sorted(key=lambda kv: (-kv[1], kv[0]))` 双关键字排序，负号把升序翻转为降序
- `argparse` 解析参数，`nargs="+"` 支持任意个文件名，`type=int` 保证 `--top` 拿到整数
- CSV 用 `utf-8-sig`（带 BOM，Excel 不乱码）与 `newline=""`（避免 Windows 下每行多空行）
- 拆分为 `read_text` / `count_words` / `top_words` / `write_csv` / `main`，配合 `if __name__ == "__main__"` 守卫，便于被其他模块导入复用

## 待扩展

- 中文分词版本（需 `jieba`，当前环境未安装）
