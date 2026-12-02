#Import Library
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

#Pengaturan Halaman
st.set_page_config(page_tittle="Dashboard Penjualan",layout="wide")
st.title("Dashboard Penjualan")
st.caption("Sales Performance Analysis | Januari-juni 2026")

#Membaca data excel
file= Path(_file_).parent / "13. Data Penjualan (Latihan).xlsx"
@st.cache_data
def load_data():
  waktu = pd.read_excel(file, sheet_name="Dimensi Waktu")
  produk = pd.read_excel(file, sheet_name="Dimensi Produk")
  cabang = pd.read_excel(file, sheet_name="Dimensi Cabang")
  fakta = pd.read_excel(file, sheet_name="Dimensi Penjualan")
  #menggabungkan tabel
data = fakta.marge(waktu, on="ID Waktu", validate="many_to_one")
data = data.marge(produk, on="ID Produk", validate="many_to_one")
data = fakta.marge(cabang, on="ID Cabang", validate="many_to_one")
return data
data = load_data()

# Membuat Filter Dashboard
col1, col2 = st.columns(2)
pilih_cabang = col1.selectbox("Pilih Cabang",["Semua"] + sorted(data["Nama_Cabang"].unique().tolist()))
pilih_kategori = col2.selectbox("Pilih Kategori",["Semua"] + sorted(data["Kategori"].unique().tolist()))
df = data.copy()
if pilih_cabang != "Semua":df = df[df["Nama_Cabang"] == pilih_cabang]
if pilih_kategori != "Semua":df = df[df["Nama_Kategori"] == pilih_Kategori]

# Fungsi format angka indonesia
def format_angka(angka):
    return f"{angka:,.0f}".replace(",", ".")

# Membuat KPI/Scorecard
total_penjualan = df["Total Penjualan"].sum()
total_unit = df["Jumlah Terjual"].sum()
col1, col2 = st.columns(2)
col1.metric("Total Penjualan", "Rp" + format_angka(total_penjualan),border=True)
col2.metric("Jumlah Produk Terjual",format_angka(total_unit) + " unit",border=True)


# Agregasi Penjualan Dalam Bulan
bulanan = df.groupby("Bulan", as_index=False) ["Total Penjualan"].sum()
bulanan = bulanan.sort_values ("Bulan")
bulanan["Bulan"] = bulanan["Bulan"].str.split("-").str[-1]
bulanan ["Penjualan (Juta)"] = (bulanan["Total Penjualan"] / 1000000)
# Agregasi Penjualan per Produk
per_produk = df.groupby("Nama Produk", as_index=False) ["Total Penjualan"].sum()
per_produk["Penjualan (Juta)"] = (per_produk["Total Penjualan"] / 1000000)


# Membuat Grafik
col1, col2 = st.columns(2)
# Grafik 1: Line Chart
with coll:
    st.subheader ("Tren Penjualan Bulanan")
    st.caption ("Dalam juta rupiah")
    fig1 = px.line(bulanan, x="Bulan", y="Penjualan (Juta)", markers=True, text="Penjualan (Juta)")
    figl.update_traces(line_color="#4389cc", fill="tozeroy", fillcolor="rgba(67,137,204,0.12)", texttemplate-"%{text:.1f}", textposition="top center", cliponaxis=False) 
    fig1.update_layout (height=350,xaxis_title=None,yaxis_title=None,margin=dict(l=10,r=15, t=30,b=15), yaxis_rangemode="tozero")
    st.plotly_chart(fig1, width-"stretch")
  
# Grafik 2: Bar Chart
with col2:
    st.subheader("Penjualan per Produk")
    st.caption ("Dalam juta rupiah")
    fig2 = px.bar(per_produk,="Nama Produk", y="Penjualan (Juta)", text="Penjualan (Juta)")
    fig2.update_traces (marker_color="#4389cc", texttemplate="%(text:.1f)",textposition="outside",cliponaxis=False)
    fig2.update_layout (height=350, xaxis_title=None, yaxis_title=None, margin=dict (l=10, r=15, t=30, b=15),yaxis_rangemode="tozero")
    st.plotly_chart(fig2, width="stretch")
