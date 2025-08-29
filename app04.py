import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go

# ----------------
# 1. 数据读取
# ----------------
@st.cache_data
def load_data():
    df = pd.read_csv("C:/Users/56857/Desktop/begin.csv")
    return df

df = load_data()

# ----------------
# 2. 页面标题
# ----------------
st.title(" 效能引擎：新质生产力导航系统")
st.write("policy_x2025@superbshu | 城市新质生产力追踪、对比与可视化")

# ----------------
# 3. 城市输入
# ----------------
city_input = st.text_input("请输入一个城市名称，例如 '西安' 或 '西安市'：")
city = city_input.replace("市", "")  # 去掉“市”字，兼容输入

if city:
    city_data = df[df["city"].str.contains(city, case=False)]
    if not city_data.empty:
        # 找到政策实施年（first_did==1）
        policy_years = city_data.loc[city_data["first_did"] == 1, "year"].tolist()

        # 趋势图
        st.write(f"### {city} 的新质生产力趋势 (综合指标)")
        fig, ax = plt.subplots()
        ax.plot(city_data["year"], city_data["Score1"], marker="o", label=city)
        if policy_years:
            for py in policy_years:
                ax.axvline(x=py, color="red", linestyle="--", alpha=0.7, label="政策实施年" if py == policy_years[0] else "")
        ax.set_xlim(2015, 2022)
        ax.set_xticks(range(2015, 2023))
        ax.set_xlabel("年份")
        ax.set_ylabel("Score1")
        ax.legend()
        st.pyplot(fig)

        # 显示数据表
        st.write("#### 数据面板")
        st.dataframe(city_data)

    else:
        st.warning("数据库中没有找到该城市，请检查拼写。")

# ----------------
# 4. 城市对比
# ----------------
st.write("---")
st.subheader("城市对比")

city1 = st.text_input("请输入第一个城市名称：").replace("市", "")
city2 = st.text_input("请输入第二个城市名称：").replace("市", "")

if city1 and city2:
    city1_data = df[df["city"].str.contains(city1, case=False)]
    city2_data = df[df["city"].str.contains(city2, case=False)]

    if not city1_data.empty and not city2_data.empty:
        st.write(f"### {city1} vs {city2} 的 Score1 对比")
        fig, ax = plt.subplots()
        ax.plot(city1_data["year"], city1_data["Score1"], marker="o", label=city1)
        ax.plot(city2_data["year"], city2_data["Score1"], marker="o", label=city2)
        # 政策线
        for py in city1_data.loc[city1_data["first_did"] == 1, "year"]:
            ax.axvline(x=py, color="red", linestyle="--", alpha=0.5)
        for py in city2_data.loc[city2_data["first_did"] == 1, "year"]:
            ax.axvline(x=py, color="blue", linestyle="--", alpha=0.5)
        ax.set_xlim(2015, 2022)
        ax.set_xticks(range(2015, 2023))
        ax.set_xlabel("年份")
        ax.set_ylabel("Score1")
        ax.legend()
        st.pyplot(fig)
    else:
        st.warning("有城市没找到，请检查输入。")

# ----------------
# 5. 雷达图
# ----------------
st.write("---")
st.subheader("雷达图：新质生产力指标对比")

indicators = ["edu_1_w_score", "entre_1_w_score", "pgdp_1_w_score",
              "patent_1_w_score", "inno_1_w_score", "comp_1_w_score",
              "digi_1_w_score", "co2_1_w_score", "so2_1_w_score",
              "ai_1_w_score", "agri_1_w_score", "net_1_w_score", "ene_1_w_score"]
   
radar_city = st.text_input("请输入雷达图城市：").replace("市", "")
radar_year = st.selectbox("选择年份：", sorted(df["year"].unique()))

if radar_city:
    radar_data = df[(df["city"].str.contains(radar_city, case=False)) & (df["year"] == radar_year)]
    if not radar_data.empty:
        values = radar_data[indicators].iloc[0].tolist()
        fig = go.Figure()
        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=indicators,
            fill='toself',
            name=f"{radar_city}-{radar_year}"
        ))
        fig.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 10])),
            showlegend=True
        )
        st.plotly_chart(fig)
    else:
        st.warning("未找到该城市或年份的数据。")