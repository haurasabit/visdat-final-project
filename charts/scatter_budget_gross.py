import streamlit as st
import plotly.express as px

PALET = ["#F94144","#F3722C","#F8961E","#F9844A","#F9C74F",
         "#90BE6D","#43AA8B","#4D908E","#577590","#277DA1"]

def show(df):
    st.markdown("""
    <h3 style="display:flex;align-items:center;gap:8px">
    <span>Hubungan Budget Produksi dan Gross</span>
    <span class="info" data-tip="Menganalisis apakah peningkatan biaya produksi berbanding lurus dengan pendapatan film.">ⓘ</span>
    </h3>
    """, unsafe_allow_html=True)


    g = st.selectbox("Genre", ["All"] + sorted(df.genre.unique()), key="scatter_genre")
    if g != "All":
        df = df[df.genre == g]

    fig = px.scatter(df, x="budget", y="gross", color_discrete_sequence=[PALET[1]])
    fig.update_layout(xaxis_title="Budget", yaxis_title="Gross")
    st.plotly_chart(fig, use_container_width=True)
