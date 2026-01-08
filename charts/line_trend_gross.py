import streamlit as st
import plotly.express as px

PALET = ["#F94144","#F3722C","#F8961E","#F9844A","#F9C74F",
         "#90BE6D","#43AA8B","#4D908E","#577590","#277DA1"]

def show(df):
    st.markdown("""
    <h3 style="display:flex;align-items:center;gap:8px">
    <span>Tren Pendapatan Industri Film</span>
    <span class="info" data-tip="Menampilkan perkembangan total pendapatan box office dunia setiap tahun untuk melihat tren pertumbuhan industri film.">ⓘ</span>
    </h3>
    """, unsafe_allow_html=True)


    df["year"] = df["year"].astype(int)

    y = st.slider("Tahun", int(df.year.min()), int(df.year.max()), (2000,2015), key="year_line")
    d = df[(df.year>=y[0]) & (df.year<=y[1])]

    trend = d.groupby("year")["gross"].sum().reset_index()

    fig = px.line(
        trend,
        x="year",
        y="gross",
        color_discrete_sequence=[PALET[0]]  # Strawberry Red (cerah)
    )

    fig.update_layout(
        yaxis_title="Total Gross",
        xaxis_title="Tahun"
    )

    st.plotly_chart(fig, use_container_width=True)
