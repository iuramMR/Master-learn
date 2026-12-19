# 心脏病数据分析

用 pandas 读取 UCI 心脏病数据集（Cleveland），做基础统计。

## 文件
- `heart_disease_cleveland.csv`：数据，303 行 × 14 列
- `1.data_analysis.py`：分析脚本（14 列含义见脚本顶部注释）
- `README.md`：本文件

## 缺失值处理
我选择：fillna（用中位数填补 ca、thal 两列）
理由：删掉会损失 2% 样本；填中位数能保留全部行，但等于把「未知」当成「典型值」，是一种猜测；

## 统计结果
1. 性别：男性 206 人（68.0%）明显多于女性 97 人（32.0%），女性平均年龄 55.7 岁，比男性（53.8 岁）高约 2 岁。
2. 胸痛类型：类型 4（无症状）最多，144 人（47.5%），类型 1（典型心绞痛）最少，23 人（7.6%）；
四组平均胆固醇在 237.1~250.5 之间，差别不大，类型 4 略高（250.5）。
3. 血管狭窄程度：0 级（无心脏病迹象）最多，164 人（54.1%）；4 级最少，13 人（4.3%）。五组平均最大心率在 132.1~158.4 之间，0 级最高（158.4）。
补充：把 `num > 0` 合并为「患病」，患者 139 人，占 45.9%。

## 怎么复现
环境：DL313（Python 3.13，pandas 3.1.1，matplotlib 3.11.2；需要时 `pip install pandas matplotlib`）
```bash
python 1.data_analysis.py
```

## 数据集
- 来源：UCI Machine Learning Repository · Heart Disease（Cleveland）
  https://archive.ics.uci.edu/dataset/45/heart+disease
- 规模：303 行 × 14 列
- 目标列 `num`：0 = 无心脏病迹象，1–4 = 血管狭窄程度（越大约重）；`num > 0` 视为患病
- 各字段含义见 `数据集说明.md` 与脚本顶部注释

## 文件
- `heart_disease_cleveland.csv`：原始数据（303 行 × 14 列）
- `1.data_analysis.py`：分析脚本（读数据 → 处理缺失 → 3 个统计 → 2 张图 → 导出 CSV）
- `num_bar.png`：图 1，`num` 各等级人数柱状图（164 / 55 / 36 / 35 / 13）
- `age_hist.png`：图 2，年龄分布直方图（30–77 岁）
- `heart_clean.csv`：清洗后数据（fillna 后 303 行，新增 `患病` 列，共 15 列）
- `README.md`：本文件