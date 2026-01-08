import streamlit as st
import plotly.express as px

def show(df):
    st.markdown("""
    <h3 style="display:flex;align-items:center;gap:8px">
    <span>Korelasi Faktor Keberhasilan Film</span>
    <span class="info" data-tip="Menganalisis hubungan antar variabel utama film seperti budget, gross, profit, score, dan votes. 
Hasil korelasi menunjukkan bahwa votes dan gross memiliki hubungan paling kuat, yang mengindikasikan bahwa tingkat popularitas penonton sangat berpengaruh terhadap keberhasilan finansial film, sementara budget memiliki pengaruh sedang terhadap profit.
">ⓘ</span>
    </h3>
    """, unsafe_allow_html=True)


    cols = ["budget","gross","profit","score","votes"]
    corr = df[cols].corr()

    fig = px.imshow(
        corr,
        text_auto=True,
        color_continuous_scale="RdBu_r",
        aspect="auto"
    )

    st.plotly_chart(fig, use_container_width=True)

