import streamlit as st
import pandas as pd
import math

st.set_page_config(page_title="HDI - Well-Being Analyzer", page_icon="🌍")
st.title("🌍 HDI - A Comprehensive Measure of Well-Being")
st.write("Human Development Index ni Health + Education + Income tho calculate chesthundi.")

data = {
    "Country": ["Norway", "USA", "China", "India", "Pakistan", "Bangladesh", "Japan", "Germany", "Brazil", "Nigeria"],
    "Life Expectancy": [83.2, 79.1, 78.6, 71.0, 67.8, 73.8, 84.8, 81.7, 75.5, 54.6],
    "Schooling Years": [13.2, 13.7, 8.3, 7.1, 5.1, 7.1, 13.2, 14.0, 8.9, 6.6],
    "GNI Per Capita": [74500, 69200, 19200, 7200, 5500, 6800, 43500, 54500, 14900, 5100],
    "HDI Rank": [1, 17, 75, 134, 164, 129, 19, 7, 87, 161]
}

df = pd.DataFrame(data)

st.subheader("📊 Countries Data")
st.dataframe(df)

st.divider()
st.subheader("🧮 Nee HDI Calculate Chey")

country = st.selectbox("Country Select Chey", df["Country"])
row = df[df["Country"] == country].iloc[0]

le = st.number_input("Life Expectancy", value=float(row["Life Expectancy"]))
school = st.number_input("Mean Years of Schooling", value=float(row["Schooling Years"]))
income = st.number_input("GNI Per Capita ($)", value=float(row["GNI Per Capita"]))

if st.button("Calculate HDI"):
    health_index = (le - 20) / (85 - 20)
    edu_index = school / 15
    income_index = (math.log(income) - math.log(100)) / (math.log(75000) - math.log(100))
    hdi = (health_index * edu_index * income_index) ** (1/3)
    st.success(f"**{country} HDI Score: {hdi:.3f}**")
    st.write(f"Health Index: {health_index:.3f}")
    st.write(f"Education Index: {edu_index:.3f}")
    st.write(f"Income Index: {income_index:.3f}")
    if hdi >= 0.8:
        st.write("Category: **Very High Human Development 🟢**")
    elif hdi >= 0.7:
        st.write("Category: **High Human Development 🔵**")
    elif hdi >= 0.55:
        st.write("Category: **Medium Human Development 🟡**")
    else:
        st.write("Category: **Low Human Development 🔴**")
    st.bar_chart({"Health": health_index, "Education": edu_index, "Income": income_index})

st.divider()
st.write("Data Source: UNDP Human Development Report 2023-24 | Formula: HDI = (Health x Education x Income)^(1/3)")
