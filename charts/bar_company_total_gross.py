import streamlit as st
import plotly.express as px

PALET = ["#F94144","#F3722C","#F8961E","#F9844A","#F9C74F",
         "#90BE6D","#43AA8B","#4D908E","#577590","#277DA1"]

def show(df):
    st.markdown("""
    <h3 style="display:flex;align-items:center;gap:8px">
    <span>Studio Film dengan Total Pendapatan Tertinggi</span>
    <span class="info" data-tip="Menunjukkan studio film yang paling menguasai pasar box office dunia.">ⓘ</span>
    </h3>
    """, unsafe_allow_html=True)



    df["year"] = df["year"].astype(int)

    year_opt = ["All"] + sorted(df["year"].unique().tolist())
    year = st.selectbox("Tahun", year_opt, key="company_year")

    if year != "All":
        df = df[df["year"] == int(year)]

    data = df.groupby("company")["gross"].sum().reset_index()
    data = data.sort_values("gross", ascending=False).head(10)

    fig = px.bar(data, x="company", y="gross",
                 color="company", color_discrete_sequence=PALET)
    fig.update_layout(showlegend=False, yaxis_title="Total Gross")
    st.plotly_chart(fig, use_container_width=True)
