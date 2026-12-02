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
