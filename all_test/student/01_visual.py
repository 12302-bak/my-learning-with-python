import pandas as pd
import matplotlib.pyplot as plt
from pyecharts.charts import Bar
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, mean_squared_error

# 加载并检查数据
df = pd.read_csv('data/tourism_data.csv')

# 使用Matplotlib绘制游客数量随时间的变化趋势图
plt.figure(figsize=(10, 5))
plt.plot(df['Year'], df['Tourists_Number'])
plt.title('Tourist Numbers Over Years')
plt.xlabel('Year')
plt.ylabel('Number of Tourists')
plt.show()

# 使用 Pyecharts 绘制柱状图展示不同地区的旅游收入
bar = Bar()
bar.add_xaxis(list(df['Region']))
bar.add_yaxis("Income", list(df['Income']))
bar.render("out/01_visual.html")
