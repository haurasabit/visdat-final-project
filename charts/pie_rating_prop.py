import streamlit as st
import plotly.express as px

PALET = [
    "#F94144", "#F3722C", "#F8961E", "#F9844A", "#F9C74F",
    "#90BE6D", "#43AA8B", "#4D908E", "#577590", "#277DA1"
]

def show(df):
    st.markdown("""
    <h3 style="display:flex;align-items:center;gap:8px">
    <span>Proporsi Rating Usia Film</span>
    <span class="info" data-tip="Menampilkan distribusi klasifikasi usia film untuk mengetahui segmentasi pasar berdasarkan usia penonton.">ⓘ</span>
    </h3>
    """, unsafe_allow_html=True)


    year = st.selectbox("Tahun", ["All"] + sorted(df.year.unique().tolist()), key="pie_year")
    if year != "All":
        df = df[df.year == year]

    data = df.groupby("rating")["name"].count().reset_index(name="count")

    fig = px.pie(
        data,
        names="rating",
        values="count",
        color="rating",
        color_discrete_sequence=PALET
    )

    fig.update_traces(textinfo="none", hovertemplate="%{label}<br>%{percent:.1%}<br>Count: %{value}")
    fig.update_layout(
        legend_title_text="Rating",
        legend=dict(
            orientation="h",
            yanchor="top",
            y=-0.15,
            xanchor="center",
            x=0.5,
            font=dict(size=10)
        ),
        margin=dict(t=40,b=80)
    )

    st.plotly_chart(fig, use_container_width=True)
