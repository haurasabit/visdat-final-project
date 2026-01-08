import streamlit as st
import pandas as pd
import plotly.express as px

PALET = ["#90BE6D", "#F9C74F", "#F8961E", "#F3722C", "#F94144"]
LABELS = ["Very Low","Low","Medium","High","Very High"]

def show(df):
    st.markdown("""
    <h3 style="display:flex;align-items:center;gap:8px">
    <span>Popularitas vs Pendapatan</span>
    <span class="info" data-tip="Menunjukkan hubungan antara tingkat popularitas film dan pendapatan yang dihasilkan.">ⓘ</span>
    </h3>
    """, unsafe_allow_html=True)


    year = st.selectbox("Tahun", ["All"] + sorted(df.year.unique()), key="bubble_year")
    if year != "All":
        df = df[df.year == year]

    df = df.copy()
    df["popularity"] = pd.qcut(df["votes"], q=5, labels=LABELS)

    fig = px.scatter(
        df,
        x="score",
        y="gross",
        size="votes",
        color="popularity",
        color_discrete_sequence=PALET
    )

    fig.update_layout(
    xaxis_title="IMDb Score",
    yaxis_title="Gross",
    legend_title_text="Popularity Level",
    legend_title_side="left",      # ⬅️ judul legend nempel kiri
    legend=dict(
        orientation="h",
        yanchor="top",
        y=-0.25,
        xanchor="center",
        x=0.5
    ),
    margin=dict(b=120)
)


    # HILANGKAN legend ukuran (votes)
    fig.update_traces(marker=dict(line=dict(width=0)))

    st.plotly_chart(fig, use_container_width=True)
