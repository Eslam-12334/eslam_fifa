import streamlit as st
import pandas as pd
import plotly.express as px

# ======================
# إعداد الصفحة
# ======================
st.set_page_config(page_title="Football Clubs Dashboard", layout="wide")
st.title("⚽ Football Clubs ELO Dashboard by Country")

# ======================
# رفع CSV
# ======================
uploaded_file = st.file_uploader("📂 Upload your CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.success("✅ File uploaded successfully!")
else:
    df = pd.read_csv(r"C:\Users\p&p\Downloads\big5.csv")
    st.info("Using local CSV file.")

# ======================
# عرض بيانات أولية
# ======================
st.subheader("📊 Data Preview")
st.dataframe(df.head())

# ======================
# تحليل عمود country
# ======================
st.subheader("🌍 Countries in Dataset")

countries = df["country"].unique().tolist()
st.write(f"Total number of countries: {len(countries)}")
st.write("Countries available:", countries)

# ======================
# Sidebar: اختيار الدولة/الدول
# ======================
selected_countries = st.sidebar.multiselect(
    "Select Countries to Focus On",
    options=countries,
    default=countries[:5]  # ممكن تبدأ بالخمس دول الكبيرة
)

if not selected_countries:
    st.warning("⚠️ Please select at least one country from the sidebar.")
    st.stop()

# نصفي الداتا حسب الدولة المختارة
df_filtered = df[df["country"].isin(selected_countries)].copy()

# ======================
# تحديث التاريخ و السنة
# ======================
df_filtered["date"] = pd.to_datetime(df_filtered["date"])
df_filtered["year"] = df_filtered["date"].dt.year

# ======================
# Treemap
# ======================
st.subheader("🌳 Treemap: Top Clubs by ELO")
latest_per_club = df_filtered.sort_values("date").groupby("club", as_index=False).last()

fig_treemap = px.treemap(
    latest_per_club,
    path=["country", "club"],
    values="elo",
    color="elo",
    color_continuous_scale="Viridis",
    title="Top Clubs by ELO in Selected Countries"
)
st.plotly_chart(fig_treemap, use_container_width=True)

# ======================
# Bar Chart: Top 5 Clubs per Country
# ======================
st.subheader("📊 Top 5 Clubs per Country")
top5_latest = latest_per_club.sort_values(["country", "elo"], ascending=[True, False]).groupby("country").head(5)

fig_bar = px.bar(
    top5_latest,
    x="club",
    y="elo",
    color="country",
    text="elo",
    title="Top 5 Clubs per Selected Country",
    height=600
)
fig_bar.update_traces(textposition="outside")
st.plotly_chart(fig_bar, use_container_width=True)

# ======================
# Pie Chart: Top Clubs ELO Share
# ======================
st.subheader("🥧 Top Clubs ELO Share (Pie Chart)")
top20 = top5_latest.sort_values("elo", ascending=False).head(20)
fig_pie = px.pie(
    top20,
    names="club",
    values="elo",
    color="country",
    hole=0.4,
    title="Top 20 Clubs ELO Share in Selected Countries"
)
st.plotly_chart(fig_pie, use_container_width=True)

# ======================
# Line Chart: Top Club by ELO Each Year Since 2000
# ======================
st.subheader("📈 Top Club by ELO Each Year Since 2000")
df_2000 = df_filtered[df_filtered["year"] >= 2000].copy()
top_club_per_year = df_2000.sort_values(["year", "elo"], ascending=[True, False]).groupby("year").first().reset_index()

fig_line = px.line(
    top_club_per_year,
    x="year",
    y="elo",
    text="club",
    title="Top Club by ELO Each Year Since 2000 (Selected Countries)"
)
fig_line.update_traces(textposition="top center")
st.plotly_chart(fig_line, use_container_width=True)










