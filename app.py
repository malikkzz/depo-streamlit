import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# --- 1. KONFIGURASI HALAMAN ---
st.set_page_config(page_title="Dashboard Restoran Balikpapan", layout="wide")

# --- SIDEBAR (NAVIGASI - LIST STATIS) ---
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/3170/3170733.png", width=100) 
st.sidebar.title("Navigasi Dashboard")
st.sidebar.info("Berikut adalah daftar fitur visualisasi yang tersedia di dashboard ini:")

# List Statis 
st.sidebar.markdown("""
- 📊 **Bar Chart** (Omzet per Wilayah)
- 📈 **Line Chart** (Tren Keuangan)
- 🟦 **Area Chart** (Kunjungan Pelanggan)
- 🥧 **Pie Chart** (Menu Favorit)
- 🗺️ **Peta Sebaran** (Lokasi Outlet)
""")

st.sidebar.markdown("---")
st.sidebar.caption("Dibuat oleh:\nMaulana Malik Ibrahim\nNIM: 10231051")

# --- HALAMAN UTAMA (MAIN CONTENT) ---
st.title("🦀 Dashboard Restoran Borneo Rasa Balikpapan")
st.markdown("""
**About:**
Dashboard ini dirancang sebagai alat monitoring terpusat untuk menganalisis performa bisnis restoran 'Borneo Rasa' di seluruh wilayah Kota Balikpapan. Fitur visualisasi data di dalamnya menyajikan informasi vital secara lengkap.
""")

# --- CEK GAMBAR LOKAL ---
nama_file_gambar = "fotoresto.jpg"

if os.path.exists(nama_file_gambar):
    st.image(nama_file_gambar, caption="Outlet Borneo Rasa Cabang Sudirman", width=700)
else:
    st.info(f"ℹ️ Tips: Pastikan ada file '{nama_file_gambar}' di folder yang sama agar gambar muncul.")

st.divider()

# --- 2. GENERATE DATA DUMMY ---
np.random.seed(42) 

cabang_list = ['Balikpapan Kota', 'Balikpapan Selatan', 'Balikpapan Tengah', 'Balikpapan Barat']
menu_list = ['Kepiting Asam Manis', 'Ikan Bakar Cianjur', 'Udang Galah Goreng', 'Coto Makassar', 'Mantau Sapi Lada Hitam']

data_resto = pd.DataFrame({
    'Tanggal': pd.date_range(start='2024-10-01', periods=60),
    'Cabang': np.random.choice(cabang_list, 60),
    'Pendapatan (Juta)': np.random.randint(7, 35, 60),
    'Pelanggan': np.random.randint(40, 250, 60),
    'Menu Terlaris': np.random.choice(menu_list, 60),
    'Rating': np.random.uniform(4.0, 5.0, 60).round(1)
})

coords = {
    'Balikpapan Kota':    [-1.2675, 116.8312],
    'Balikpapan Selatan': [-1.2450, 116.8700],
    'Balikpapan Tengah':  [-1.2500, 116.8400],
    'Balikpapan Barat':   [-1.2300, 116.8100]
}

data_resto['lat'] = data_resto['Cabang'].map(lambda x: coords[x][0])
data_resto['lon'] = data_resto['Cabang'].map(lambda x: coords[x][1])

with st.expander("📂 Data (60 Hari Transaksi)"):
    st.dataframe(data_resto)

# --- DROPDOWN DI BAWAH DATA ---
st.markdown("---")
st.subheader("🔍 Pilih Analisis Data")
st.write("Silakan pilih jenis visualisasi yang ingin ditampilkan:")

pilihan = st.selectbox(
    "Jenis Visualisasi:", 
    ["Bar Chart (Omzet per Wilayah)", 
     "Line Chart (Tren Keuangan)", 
     "Area Chart (Kunjungan Pelanggan)", 
     "Pie Chart (Menu Favorit)", 
     "Peta Sebaran Outlet (Map)"]
)

# --- 3. LOGIKA VISUALISASI ---
st.subheader(f"📊 Hasil Analisis: {pilihan}")

if pilihan == "Bar Chart (Omzet per Wilayah)":
    st.write("Perbandingan total pendapatan antar cabang di Balikpapan.")
    df_grouped = data_resto.groupby('Cabang')['Pendapatan (Juta)'].sum().sort_values(ascending=False)
    st.bar_chart(df_grouped, color="#FF5722")

elif pilihan == "Line Chart (Tren Keuangan)":
    st.write("Grafik total pendapatan harian seluruh outlet.")
    df_trend = data_resto.groupby('Tanggal')['Pendapatan (Juta)'].sum()
    st.line_chart(df_trend, color="#4CAF50")

elif pilihan == "Area Chart (Kunjungan Pelanggan)":
    st.write("Total kunjungan pelanggan harian di semua outlet.")
    df_traffic = data_resto.groupby('Tanggal')['Pelanggan'].sum()
    st.area_chart(df_traffic, color="#2196F3")

elif pilihan == "Pie Chart (Menu Favorit)":
    st.write("Persentase menu yang paling sering menjadi Best Seller.")
    menu_counts = data_resto['Menu Terlaris'].value_counts()
    
    fig, ax = plt.subplots()
    ax.pie(menu_counts, labels=menu_counts.index, autopct='%1.1f%%', 
           colors=['#FF9999', '#66B3FF', '#99FF99', '#FFCC99', '#D1C4E9'])
    st.pyplot(fig)

elif pilihan == "Peta Sebaran Outlet (Map)":
    st.write("Lokasi outlet restoran di peta Balikpapan.")
    data_lokasi = data_resto[['Cabang', 'lat', 'lon']].drop_duplicates()
    st.map(data_lokasi, zoom=12) 
    
    st.caption("Keterangan Koordinat:")
    st.table(data_lokasi.reset_index(drop=True))

st.markdown("---")
st.write("© 2025 Restoran Borneo Rasa - Praktikum Administrasi Basis Data")