import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pyecharts.charts import Line
from pyecharts import options as opts
from sklearn.linear_model import LinearRegression

# 加载数据
df = pd.read_csv('data/tourism_data.csv')

# 假设我们分析 "North" 地区的游客数量随年份的变化
north_df = df[df['Region'] == 'North']

X = north_df[['Year']]
y = north_df['Tourists_Number']

# 创建线性回归模型
model = LinearRegression()
model.fit(X, y)

# 预测未来几年的游客数量
future_years_df = pd.DataFrame({'Year': [2025, 2026, 2027]})
predicted_values = model.predict(future_years_df)

plt.figure(figsize=(10, 6))

# 绘制原始数据
plt.plot(north_df['Year'], north_df['Tourists_Number'], label='Actual Data', color='blue', marker='o')

# 绘制预测数据
future_years_list = [2025, 2026, 2027]
plt.plot(future_years_list, predicted_values, label='Predicted Values', color='red', linestyle='--', marker='x')

# 添加标题和标签
plt.title('Tourist Numbers Prediction for North Region')
plt.xlabel('Year')
plt.ylabel('Number of Tourists')
plt.legend()
plt.grid(True)
plt.show()

# 使用 echarts  展示

# 初始化折线图
line_chart = Line()

# 合并所有年份（原始 + 预测）
all_years = list(north_df['Year'].astype("str")) + list(map(str, future_years_list))  # 确保 future_years_list 是 list 类型

# 只添加一次 x 轴
line_chart.add_xaxis(all_years)

# 添加原始数据
values_actual = list(north_df['Tourists_Number']) + list(predicted_values)
print(len(values_actual))
line_chart.add_yaxis("show", values_actual, is_smooth=True)


# 设置全局选项
line_chart.set_global_opts(
    title_opts=opts.TitleOpts(title="Tourist Numbers Prediction (North Region)"),
    xaxis_opts=opts.AxisOpts(name="Year"),
    yaxis_opts=opts.AxisOpts(name="Number of Tourists"),
    legend_opts=opts.LegendOpts(pos_top="10%"),
    tooltip_opts=opts.TooltipOpts(trigger="axis"),
)
line_chart.set_series_opts(
        markarea_opts=opts.MarkAreaOpts(
            data=[
                opts.MarkAreaItem(name="预测", x=(["2025", "2027"])),
            ]
        )
    )

# 渲染为HTML文件
line_chart.render("out/02_linear_regression_model.html")
