import streamlit as st
import pandas as pd

from charts import (
    line_trend_gross,
    bar_genre_count,
    pie_rating_prop,
    hist_score,
    scatter_budget_gross,
    bubble_score_gross_votes,
    bar_country_total_gross,
    bar_company_total_gross,
    heatmap_correlation
)

st.set_page_config(layout="wide")

df = pd.read_csv("data/movies_cleaned.csv")

# ================= TITLE =================
st.markdown("""
<h1 style='text-align:center'>🎬 MOVIE INDUSTRY ANALYTICS DASHBOARD</h1>
<p style='text-align:center; opacity:0.7'>Global Movie Industry Analysis (Kaggle Dataset)</p>
""", unsafe_allow_html=True)

# ================= KPI CARD STYLE =================
st.markdown("""
<style>
.kpi-card{
    background: linear-gradient(135deg, #1f2933, #111827);
    border-radius: 18px;
    padding: 20px;
    text-align: center;
    color: white;
    box-shadow: 0 0 25px rgba(0,0,0,0.4);
    height: 160px;                    /* ⬅️ tinggi dipaksa sama */
    display: flex;
    flex-direction: column;
    justify-content: center;          /* ⬅️ teks selalu tengah */
}
.kpi-title{font-size:14px; opacity:0.7;}
.kpi-value{
    font-size:24px;
    font-weight:700;
    margin-top:10px;
    word-wrap:break-word;
}
</style>
""", unsafe_allow_html=True)

# ================= INSIGT HOOVER STYLE =================
st.markdown("""
<style>
.info {
  display:inline-block;
  margin-left:6px;
  color:#F9C74F;
  cursor:pointer;
  position:relative;
  font-weight:bold;
}
.info:hover::after {
  content: attr(data-tip);
  position:absolute;
  bottom:125%;
  left:50%;
  transform:translateX(-50%);
  background:#111827;
  color:white;
  padding:10px 12px;
  border-radius:10px;
  width:260px;
  font-size:12px;
  box-shadow:0 0 20px rgba(0,0,0,0.5);
  z-index:999;
}
</style>
""", unsafe_allow_html=True)

# ================= KPI CARDS =================
c1,c2,c3,c4 = st.columns(4)

def kpi(col, title, value):
    col.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">{title}</div>
        <div class="kpi-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)

top_movie = df.loc[df["gross"].idxmax()]["name"]
top_company_profit = df.groupby("company")["profit"].sum().idxmax()
top_company_count = df["company"].value_counts().idxmax()
top_director = df.groupby("director")["gross"].sum().idxmax()

kpi(c1,"🎬 Film Terlaris",top_movie)
kpi(c2,"🏢 Studio Profit Terbesar",top_company_profit)
kpi(c3,"🏭 Studio Produksi Terbanyak",top_company_count)
kpi(c4,"🎥 Director Tersukses",top_director)

st.divider()

# ================= DASHBOARD GRID =================
r1 = st.columns(3)
with r1[0]: line_trend_gross.show(df)
with r1[1]: hist_score.show(df)
with r1[2]: pie_rating_prop.show(df)

r2 = st.columns(3)
with r2[0]: bar_genre_count.show(df)
with r2[1]: bar_country_total_gross.show(df)
with r2[2]: bar_company_total_gross.show(df)

r3 = st.columns(2)
with r3[0]: scatter_budget_gross.show(df)
with r3[1]: bubble_score_gross_votes.show(df)


heatmap_correlation.show(df)

# ================= FOOTER =================
st.markdown("""
<hr>
<div style='text-align:center; opacity:0.7; font-size:13px'>
<b>Final Project Mata Kuliah Visualisasi Data</b><br>
Disusun untuk memenuhi Ujian Akhir Semester (UAS)<br><br>

<b>Kelompok 10</b><br>
HAURA TSABITAH – 0110222242 (Memuat Visualisasi Data)<br>
AHMAD AL-FAQIH ASASI – 0110222190 (Menyusun Laporan & Presentasi)<br>
MUHAMMAD REZA PAHLEVI H – 0110122110 (Menyusun Laporan & Presentasi)
</div>
""", unsafe_allow_html=True)