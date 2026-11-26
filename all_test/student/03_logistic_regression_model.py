import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pyecharts.charts import Scatter, Line
from pyecharts import options as opts
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

# 加载数据
df = pd.read_csv('data/tourism_data.csv')

# 选择 North 地区做演示
north_df = df[df['Region'] == 'North'].copy()

# 构造目标变量：是否热门（Income 是否高于平均）
north_df['is_popular'] = (north_df['Income'] > north_df['Income'].mean()).astype(int)

# 特征：年份 + 游客数量
X = north_df[['Year', 'Tourists_Number']]
y = north_df['is_popular']

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LogisticRegression()
model.fit(X_train, y_train)

# 在整个数据集上做预测（用于可视化）
north_df['predicted'] = model.predict(X)

plt.figure(figsize=(10, 6))

# 真实值
for label, color in zip([0, 1], ['red', 'blue']):
    subset = north_df[north_df['is_popular'] == label]
    plt.scatter(subset['Year'], subset['Tourists_Number'],
                color=color, label=f'Actual {label}', alpha=0.7)

# 预测值
for label, color in zip([0, 1], ['lightcoral', 'cornflowerblue']):
    subset = north_df[north_df['predicted'] == label]
    plt.scatter(subset['Year'], subset['Tourists_Number'],
                edgecolor='black', linewidth=1,
                facecolor='none', label=f'Predicted {label}', s=100)

plt.title("Actual vs Predicted (Logistic Regression)")
plt.xlabel("Year")
plt.ylabel("Tourists Number")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# 初始化图表
chart = Scatter()

# 准备数据（将 pandas Series 转为 list）
years = north_df['Year'].tolist()
tourists = north_df['Tourists_Number'].tolist()
actual_labels = north_df['is_popular'].tolist()
predicted_labels = north_df['predicted'].tolist()

# 将实际值分为两类：0 和 1
actual_0_x = [years[i] for i in range(len(years)) if actual_labels[i] == 0]
actual_0_y = [tourists[i] for i in range(len(years)) if actual_labels[i] == 0]

actual_1_x = [years[i] for i in range(len(years)) if actual_labels[i] == 1]
actual_1_y = [tourists[i] for i in range(len(years)) if actual_labels[i] == 1]

# 预测值也分两类
pred_0_x = [years[i] for i in range(len(years)) if predicted_labels[i] == 0]
pred_0_y = [tourists[i] for i in range(len(years)) if predicted_labels[i] == 0]

pred_1_x = [years[i] for i in range(len(years)) if predicted_labels[i] == 1]
pred_1_y = [tourists[i] for i in range(len(years)) if predicted_labels[i] == 1]

# 添加实际值（实心圆）
chart.add_xaxis(years)  # 所有年份作为 x 轴
chart.add_yaxis("Actual: Not Popular (0)", list(zip(actual_0_x, actual_0_y)), symbol_size=15, color='red')
chart.add_yaxis("Actual: Popular (1)", list(zip(actual_1_x, actual_1_y)), symbol_size=15, color='blue')

# 添加预测值（空心圆）
chart.add_yaxis("Predicted: Not Popular (0)", list(zip(pred_0_x, pred_0_y)),
                symbol="circle",
                itemstyle_opts=opts.ItemStyleOpts(border_color="orange", color="transparent"),
                symbol_size=15)
chart.add_yaxis("Predicted: Popular (1)", list(zip(pred_1_x, pred_1_y)),
                symbol="circle",
                itemstyle_opts=opts.ItemStyleOpts(border_color="green", color="transparent"),
                symbol_size=15)

# 设置全局选项
chart.set_global_opts(
    title_opts=opts.TitleOpts(title="Logistic Regression - Actual vs Predicted"),
    xaxis_opts=opts.AxisOpts(name="Year"),
    yaxis_opts=opts.AxisOpts(name="Tourists Number"),
    legend_opts=opts.LegendOpts(pos_top="10%"),
    tooltip_opts=opts.TooltipOpts(trigger="item")
)

# 渲染 HTML 文件
chart.render("out/03_logistic_regression_model.html")
