import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from analysis import load_data

st.set_page_config(page_title="Student Mobile Usage Analysis", layout="wide")

st.title("📱 Student Mobile Usage Survey Analysis")
st.markdown("**Minor 1 – EDA & Visualization Project**")

df = load_data()


st.subheader("📄 Dataset Preview")
st.dataframe(df)


st.subheader("📊 Descriptive Statistics")
st.write(df.describe())


st.subheader("🔎 Usage vs Performance Analysis")

x_axis = st.selectbox(
    "Select X-axis",
    ["Daily_Mobile_Usage_Hours", "Social_Media_Hours", "Online_Study_Hours"]
)

y_axis = st.selectbox(
    "Select Y-axis",
    ["CGPA", "Attendance_Percentage"]
)

fig, ax = plt.subplots()
sns.scatterplot(data=df, x=x_axis, y=y_axis, ax=ax)
ax.set_title(f"{x_axis} vs {y_axis}")
st.pyplot(fig)


st.subheader("📈 Correlation Matrix")
corr = df.corr()
st.dataframe(corr)


st.subheader("🔥 Correlation Heatmap")
fig2, ax2 = plt.subplots(figsize=(8,6))
sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax2)
st.pyplot(fig2)


st.subheader("📝 Conclusion")
st.markdown("""
- Higher **daily mobile usage** generally shows **negative correlation with CGPA**
- **Online study hours** have a **positive impact on performance**
- Social media usage negatively affects attendance & CGPA
""")
