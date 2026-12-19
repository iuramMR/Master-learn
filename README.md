# python-learning

Python / Git / 数据分析学习练习仓库。按学习阶段组织，每个阶段一个目录，持续更新。

## 目录

| 目录 | 内容 | 说明 |
|---|---|---|
| [`w1/`](w1/) | 第 1 周 · 英文文本词频统计 | 多文件合并、停用词过滤、CSV 导出（仅标准库） |
| [`git-local/`](git-local/) | Git 本地仓库练习 | 三次提交、查看历史（原 git-drill） |
| [`rename-script/`](rename-script/) | Python 批量重命名图片脚本 | pathlib、dry run、幂等保护（原 rename-drill） |
| [`data-analysis/`](data-analysis/) | 心脏病数据分析（pandas） | 缺失值处理 + 三组 groupby 统计（原 data-analysis-drill） |

## 运行

**w1 · 词频统计**（Python 3.8+，无第三方依赖）

```bash
cd w1
python word_freq-choose.py input.txt -n 10
python word_freq-choose.py input.txt --stop -o result.csv
```

**data-analysis · 心脏病数据分析**（需要 pandas）

```bash
cd data-analysis
python 1.data_analysis.py
```

数据：UCI Heart Disease（Cleveland），303 行 × 14 列；字段含义见 `data-analysis/数据集说明.md` 与脚本顶部注释。

**rename-script · 批量重命名**

```bash
cd rename-script
python rename.py       # 需要同目录下有 photos/ 文件夹
```

**git-local**

```bash
cat git-local/hello.txt
git log -- git-local/hello.txt
```

## 进度

- [x] 第 1 周 · 英文文本词频统计（`w1/`）
- [x] Git 本地仓库练习（`git-local/`）
- [x] Python 批量重命名图片（`rename-script/`）
- [x] 第 2 周 · 心脏病数据分析（`data-analysis/`）
- [ ] 后续练习直接在本仓库新增目录（NumPy / Pandas / Matplotlib …）

## 约定

- 每个主题一个目录，目录内带走自己的 `README.md`（写清做什么、怎么运行）。
- 运行产物（`__pycache__/`、`*.pyc`、`.idea/`、`result.csv`）不入库，见 `.gitignore`。
- 提交信息写清「改了哪个文件、做了什么」。

## 环境

- 编辑器：VS Code / PyCharm
- Python：3.13（`data-analysis` 使用装有 pandas 的 DL313 环境，其余仅标准库）
