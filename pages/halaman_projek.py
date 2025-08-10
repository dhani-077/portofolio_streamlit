import streamlit as st 
import pandas as pd 
import plotly.express as px

st.set_page_config(page_title="Data Analysis", page_icon="📈")

st.markdown("# Data Analysis")
st.sidebar.header("Data Analysis")
st.write(
    """
    Pada halaman ini saya akan memperlihatkan analisis data
    dengan menggunakan data Telco Churn.
"""
)

@st.cache_data
def read_data():
    url = ("data/TelcoCustomerChurn.csv")
    return pd.read_csv(url)

df = read_data()

st.markdown("## Data Telco Churn")
st.write(df)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Distribusi Churn")
    df_churn = df["Churn"].value_counts()
    fig_pie = px.pie(
        values=df_churn.values,
        names=df_churn.index,
        title="Customer Churn"
    )
    st.plotly_chart(fig_pie, use_container_width=True)

with col2:
    st.subheader("Churn Berdasarkan Contract")
    df_contract_churn = df.groupby(["Contract", "Churn"]).size().reset_index(name="Count")
    fig_bar = px.bar(
        df_contract_churn,
        x="Contract",
        y="Count",
        color="Churn",
        barmode="group",
        title="Churn Berdasarkan Contract"
    )
    st.plotly_chart(fig_bar, use_container_width=True)

st.markdown("### Analisis Dari Grafik Diatas")
st.markdown(
    """
    1. Dari pie chart menunjukkan persentase pelanggan yang churn dan tidak churn. Dari pie
    chart menunjukkan 26% "Yes" dan 74% "No". Ini Mengindikasikan bahwa seperempat pelanggan
    memilih untuk berhenti. Ini angka yang lumayan Signifikan dan perlu diperhatikan.

    2. Bar chart memperlihatkan bahwa pelanggan dengan kontrak bulanan cenderung memiliki
    tingkat churn lebih tinggi dibanding dengan kontrak jangka panjang. Sebagian besar 
    pelanggan yang churn mungkin berasal dari kelompok kontrak bulanan, sementara pelanggan
    dengan kontrak dua tahun memiliki tingkat churn yang jauh lebih rendah.
"""
)