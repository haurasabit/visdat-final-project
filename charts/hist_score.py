import streamlit as st
import plotly.express as px

PALET = ["#F94144","#F3722C","#F8961E","#F9844A","#F9C74F",
         "#90BE6D","#43AA8B","#4D908E","#577590","#277DA1"]

def show(df):
    st.markdown("""
    <h3 style="display:flex;align-items:center;gap:8px">
    <span>Distribusi Skor IMDb Film</span>
    <span class="info" data-tip="Menunjukkan sebaran kualitas film berdasarkan skor IMDb (Internet Movie Database), yaitu platform penilaian film global yang menggunakan rating dari jutaan pengguna untuk merepresentasikan tingkat kepuasan penonton terhadap sebuah film.
">ⓘ</span>
    </h3>
    """, unsafe_allow_html=True)


    rating = st.selectbox("Rating", ["All"] + sorted(df.rating.unique()), key="hist_rating")
    if rating != "All":
        df = df[df.rating == rating]

    fig = px.histogram(
        df,
        x="score",
        nbins=40,
        color_discrete_sequence=[PALET[7]]
    )

    # 👇 INI YANG BALIKIN JARAK ANTAR BATANG
    fig.update_layout(
        bargap=0.2,                 # jarak antar bar
        xaxis_title="IMDb Score",
        yaxis_title="Jumlah Film"
    )

    st.plotly_chart(fig, use_container_width=True)
