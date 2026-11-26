import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pyecharts.charts import Scatter
from pyecharts import options as opts
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split

# 加载数据
df = pd.read_csv('data/tourism_data.csv')

# 构造目标变量：是否热门（Income 是否高于平均）
df['is_popular'] = (df['Income'] > df['Income'].mean()).astype(int)

# 特征：年份 + 游客数量
X = df[['Year', 'Tourists_Number']]
y = df['is_popular']

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 创建决策树模型（最大深度设为3防止过拟合）
tree_model = DecisionTreeClassifier(max_depth=3, random_state=42)
tree_model.fit(X_train, y_train)

# 在整个数据集上做预测
df['predicted'] = tree_model.predict(X)  # 创建决策树模型（最大深度设为3防止过拟合）
tree_model = DecisionTreeClassifier(max_depth=3, random_state=42)
tree_model.fit(X_train, y_train)

# 在整个数据集上做预测
df['predicted'] = tree_model.predict(X)

plt.figure(figsize=(10, 6))

# 真实值
for label, color in zip([0, 1], ['red', 'blue']):
    subset = df[df['is_popular'] == label]
    plt.scatter(subset['Year'], subset['Tourists_Number'],
                color=color, label=f'Actual {label}', alpha=0.7)

# 预测值（空心圆）
for label, color in zip([0, 1], ['orange', 'green']):
    subset = df[df['predicted'] == label]
    plt.scatter(subset['Year'], subset['Tourists_Number'],
                edgecolor=color,
                facecolors='none',
                linewidth=1.5,
                label=f'Predicted {label}',
                s=100)

plt.title("Decision Tree Classification: Actual vs Predicted")
plt.xlabel("Year")
plt.ylabel("Tourists Number")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# 初始化图表
chart = Scatter()

# 准备数据
years = df['Year'].tolist()
tourists = df['Tourists_Number'].tolist()
actual_labels = df['is_popular'].tolist()
predicted_labels = df['predicted'].tolist()

# 将实际值分为两类
actual_0 = [(years[i], tourists[i]) for i in range(len(df)) if actual_labels[i] == 0]
actual_1 = [(years[i], tourists[i]) for i in range(len(df)) if actual_labels[i] == 1]

# 预测值也分两类
predicted_0 = [(years[i], tourists[i]) for i in range(len(df)) if predicted_labels[i] == 0]
predicted_1 = [(years[i], tourists[i]) for i in range(len(df)) if predicted_labels[i] == 1]

# 添加 x 轴
chart.add_xaxis(years)

# 添加实际值
chart.add_yaxis("Actual: Not Popular (0)", actual_0, symbol_size=12, color='red')
chart.add_yaxis("Actual: Popular (1)", actual_1, symbol_size=12, color='blue')

# 添加预测值（空心圆）
chart.add_yaxis("Predicted: Not Popular (0)", predicted_0,
                symbol="circle",
                itemstyle_opts=opts.ItemStyleOpts(border_color="orange", color="transparent"),
                symbol_size=15)
chart.add_yaxis("Predicted: Popular (1)", predicted_1,
                symbol="circle",
                itemstyle_opts=opts.ItemStyleOpts(border_color="green", color="transparent"),
                symbol_size=15)

# 设置全局选项
chart.set_global_opts(
    title_opts=opts.TitleOpts(title="Decision Tree - Actual vs Predicted (Pyecharts)"),
    xaxis_opts=opts.AxisOpts(name="Year"),
    yaxis_opts=opts.AxisOpts(name="Tourists Number"),
    legend_opts=opts.LegendOpts(pos_top="10%"),
    tooltip_opts=opts.TooltipOpts(trigger="item")
)

# 渲染 HTML
chart.render("out/05_decision_tree_model.html")
