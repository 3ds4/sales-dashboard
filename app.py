import streamlit as st
import pandas as pd
import numpy as np

# 页面基础配置
st.set_page_config(page_title="销售数据分析看板", page_icon="📊", layout="wide")

st.title("📊 销售数据清洗与分析看板")
st.markdown("上传 CSV 文件，自动进行数据清洗并生成可视化报表。")

# 侧边栏：数据上传
st.sidebar.header("⚙️ 数据输入")
uploaded_file = st.sidebar.file_uploader("请选择包含销售数据的 CSV 文件", type=["csv"])

# 如果没有上传文件，提供一份模拟数据供演示
if uploaded_file is None:
    st.sidebar.info("未上传文件，当前展示系统自动生成的模拟数据。")
    data = {
        '订单日期': pd.date_range(start='2023-01-01', periods=100),
        '产品类别': np.random.choice(['电子产品', '服装', '食品', '家居'], 100),
        '销售额': np.random.randint(100, 2000, 100),
        '地区': np.random.choice(['华北', '华东', '华南', '西南'], 100)
    }
    df = pd.DataFrame(data)
else:
    # 读取上传的 CSV
    df = pd.read_csv(uploaded_file)

# 数据清洗模块
st.subheader("🧹 1. 数据清洗")
with st.expander("查看原始数据", expanded=False):
    st.dataframe(df.head())

# 简单的清洗逻辑演示：去重、处理缺失值
if st.button("执行数据清洗 (去重 & 填充缺失值)"):
    with st.spinner('正在清洗数据...'):
        initial_rows = len(df)
        df = df.drop_duplicates() # 去除重复行
        df = df.fillna(0)        # 将缺失值填充为0
        cleaned_rows = len(df)
        st.success(f"清洗完成！原始数据 {initial_rows} 行，清洗后剩余 {cleaned_rows} 行。")

# 数据分析与可视化模块
st.subheader("📈 2. 数据分析与可视化")

# 侧边栏筛选条件
selected_region = st.sidebar.multiselect("选择地区筛选", options=df['地区'].unique(), default=df['地区'].unique())
filtered_df = df[df['地区'].isin(selected_region)]

# 核心指标展示
col1, col2, col3 = st.columns(3)
col1.metric("总销售额", f"¥{filtered_df['销售额'].sum():,.2f}")
col2.metric("订单总数", f"{len(filtered_df)} 笔")
col3.metric("平均客单价", f"¥{filtered_df['销售额'].mean():,.2f}")

st.markdown("---")

# 图表展示
col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    st.markdown("#### 各地区销售额占比")
    region_sales = filtered_df.groupby('地区')['销售额'].sum()
    st.bar_chart(region_sales)

with col_chart2:
    st.markdown("#### 各产品类别销售额")
    category_sales = filtered_df.groupby('产品类别')['销售额'].sum()
    st.bar_chart(category_sales)

# 数据导出
st.download_button(
    label="📥 下载清洗后的数据",
    data=filtered_df.to_csv(index=False).encode('utf-8'),
    file_name='cleaned_sales_data.csv',
    mime='text/csv'
)