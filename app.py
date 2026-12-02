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

# Membuat KPI
total_penjualan = df["Total Penjualan"].sum()
total_unit = df["Jumlah Terjual"].sum()
col1, col2 = st.columns(2)
col1.metric("Total Penjualan", "Rp" + format_angka(total_penjualan),border=True)
col2.metric("Jumlah Produk Terjual",format_angka(total_unit) + " unit",border=True)
