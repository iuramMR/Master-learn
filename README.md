# Master-learn

Python / Git / Linux / 数据分析 / PyTorch 学习练习仓库。

目录按《派大星自救计划 3.6》阶段一（W1–W11）的**周次**划分：一个周一个目录，`wNN` 就是计划里的第 NN 周；总计划没有独立周的提前练习放在 `extra/`。

## 周目录与进度

| 周次 | 日期 | 主题 | 目录 | 状态 |
|---|---|---|---|---|
| W1 | 10.12–10.18 | 装上武器：环境 + 基础语法 + 词频统计 | [`w01/`](w01/) | ✅ |
| W2 | 10.19–10.25 | Python 进阶 + Linux + 批量重命名 | [`w02/`](w02/) | ✅ |
| W3 | 10.26–11.01 | Linux 常用命令 + pandas 统计与出图 | [`w03/`](w03/) | ✅ |
| W4 | 11.02–11.08 | PyTorch 入门：张量与自动求导 | `w04/` | 待做 |
| W5 | 11.09–11.15 | PyTorch 训练循环：MNIST MLP | `w05/` | 待做 |
| W6 | 11.16–11.22 | CNN 与 CIFAR-10 | `w06/` | 未开始 |
| W7 | 11.23–11.29 | SQL 与数据库基础 | `w07/` | 待做 |
| W8 | 11.30–12.06 | Python 工程化（一） | `w08/` | 未开始 |
| W9 | 12.07–12.13 | 工程化（二）：大模型 API + pytest | `w09/` | 未开始 |
| W10 | 12.14–12.20 | 四级冲刺 + 简历投递 | — | 无代码产出 |
| W11 | 12.21–12.27 | 四级考试 + 期末收尾 | — | 无代码产出 |
| 计划外 | — | FastAPI 词频接口（W18 服务化前置） | `extra/wordfreq-api/` | 待建 |

## 运行

**w01 · 词频统计**（Python 3.8+，无第三方依赖）

```bash
cd w01
python word_freq-choose.py input.txt -n 10
python word_freq-choose.py input.txt --stop -o result.csv
```

**w02 · 批量重命名**

```bash
cd w02
python rename.py       # 需要同目录下有 photos/ 文件夹
```

**w03 · 心脏病数据分析**（需要 pandas、matplotlib）

```bash
cd w03
python 1.data_analysis.py
```

数据：UCI Heart Disease（Cleveland），303 行 × 14 列；字段含义见 `w03/数据集说明.md` 与脚本顶部注释。

## 约定

- 一个周一个目录，目录名 `wNN` 对应总计划第 NN 周；目录内带自己的 `README.md`（写清做什么、怎么运行）。
- 总计划里没有独立周的提前练习（FastAPI、CI、Docker）放 `extra/`，并在根 README 标注来源。
- 运行产物（`__pycache__/`、`*.pyc`、`.idea/`、`result.csv`、`data/`）不入库，见 `.gitignore`。
- 提交信息写清「改了哪个文件、做了什么」。

## 环境

- 编辑器：VS Code / PyCharm
- Python：3.13（`w03` 使用装有 pandas / matplotlib 的 DL313 环境，其余仅标准库）
