# age: 年龄（岁）
# sex: 性别（1=男，0=女）
# cp: 胸痛类型（1=典型心绞痛，2=非典型，3=非心绞痛性疼痛，4=无症状）
# trestbps: 静息血压（mm Hg）
# chol: 血清胆固醇（mg/dl）
# fbs: 空腹血糖 >120 mg/dl（1=是，0=否）
# restecg: 静息心电图（0=正常，1=ST-T 异常，2=左心室肥大）
# thalach: 最大心率（次/分）
# exang: 运动诱发心绞痛（1=是，0=否）
# oldpeak: 运动相对静息的 ST 段压低
# slope: 运动时 ST 段斜率（1=上升，2=平坦，3=下降）
# ca: 荧光透照显示的主要血管数（0–3）
# thal: 地中海贫血检测（3=正常，6=固定缺陷，7=可逆缺陷）
# num: 诊断结果（0=无心脏病迹象，1–4=由轻到重）

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('heart_disease_cleveland.csv')
print(df.head())

df.info()
print(df.describe())
print(df.shape)

# print(df.isna().sum())
df['ca'] = df['ca'].fillna(df['ca'].median())
df['thal'] = df['thal'].fillna(df['thal'].median())
# print(df.shape)
# print(df.isna().sum().sum())

print("== 统计 1：按性别 ==")
g1 = df.groupby('sex')['age'].agg(['count', 'mean'])
g1['占比'] = (g1['count'] / len(df) * 100).round(1)
g1['mean'] = g1['mean'].round(1)
print(g1)

print("== 统计 2：按胸痛类型 1–4 ==")
g2 = df.groupby('cp')['chol'].agg(['count', 'mean'])
g2['占比'] = (g2['count'] / len(df) * 100).round(1)
g2['mean'] = g2['mean'].round(1)
print(g2)

print("== 统计 3：按血管狭窄 0–4 级 ==")
g3 = df.groupby('num')['thalach'].agg(['count', 'mean'])
g3['占比'] = (g3['count'] / len(df) * 100).round(1)
g3['mean'] = g3['mean'].round(1)
print(g3)

df['患病'] = (df['num'] > 0).astype(int)
print(df['患病'].value_counts(normalize=True).mul(100).round(1))

plt.figure(figsize=(8, 5))
plt.bar(g3.index.astype(str), g3['count'])
plt.title('Number of patients by num')
plt.xlabel('num (0 = no disease)')
plt.ylabel('Number of patients')
plt.savefig('num_bar.png', dpi=150)
plt.close()

plt.figure(figsize=(8, 5))
plt.hist(df['age'], bins= 10)
plt.title('Age distribution')
plt.xlabel('Age (years)')
plt.ylabel('Number of patients')
plt.savefig('age_hist.png', dpi=150)
plt.close()

df.to_csv('heart_clean.csv', index=False, encoding='utf-8-sig')
