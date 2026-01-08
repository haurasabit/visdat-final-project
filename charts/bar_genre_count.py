import streamlit as st
import plotly.express as px

PALET = ["#F94144","#F3722C","#F8961E","#F9844A","#F9C74F",
         "#90BE6D","#43AA8B","#4D908E","#577590","#277DA1"]

def show(df):
    st.markdown("""
    <h3 style="display:flex;align-items:center;gap:8px">
    <span>Jumlah Produksi Film per Genre</span>
    <span class="info" data-tip="Menunjukkan genre yang paling banyak diproduksi sehingga dapat melihat preferensi pasar terhadap jenis film tertentu.">ⓘ</span>
    </h3>
    """, unsafe_allow_html=True)


    country = st.selectbox("Negara", ["All"] + sorted(df.country.dropna().unique()), key="genre_country")
    if country != "All":
        df = df[df.country == country]

    data = df.groupby("genre").size().reset_index(name="count").sort_values("count", ascending=False)

    fig = px.bar(
        data,
        x="genre",
        y="count",
        color="genre",
        color_discrete_sequence=PALET
    )

    fig.update_layout(showlegend=False, xaxis_title="Genre", yaxis_title="Jumlah Film")
    st.plotly_chart(fig, use_container_width=True)
