import streamlit as st
import pandas as pd
from dotenv import load_dotenv
import os
import time
from groq import Groq

# 1. Inisialisasi Environment & Keamanan
load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")

# 2. Konfigurasi Tampilan Halaman
st.set_page_config(page_title="Universal B2B Intelligence", page_icon="🌐", layout="wide")

st.title("Universal B2B Customer Intelligence")
st.markdown("Unggah data historis perusahaan Anda untuk melatih AI secara instan, lalu unggah data pelanggan bulan ini untuk mendapatkan analisis prediksi risiko *churn* (berhenti berlangganan).")
st.markdown("---")

# 3. Area Unggah File (Dibuat Bersebelahan)
col1, col2 = st.columns(2)
with col1:
    st.subheader("1. Data Historis (Panduan AI)")
    st.info("Format wajib: Tanggal_Masalah, Nama_Produk_Layanan, Detail_Keluhan_Pelanggan, Tindakan_Penyelesaian_Perusahaan, Status_Akhir")
    file_historis = st.file_uploader("Unggah data_historis.csv Anda", type=['csv'], key="historis")

with col2:
    st.subheader("2. Data Pelanggan Baru")
    st.info("Format wajib: ID_Pelanggan, Nama_Produk_Layanan, Umpan_Balik_Bulan_Ini")
    file_baru = st.file_uploader("Unggah data_pelanggan_baru.csv Anda", type=['csv'], key="baru")

# 4. Logika Eksekusi Utama (Jika kedua file sudah diunggah)
if file_historis and file_baru:
    # Membaca data CSV yang diunggah
    # Menggunakan engine python agar bisa mendeteksi separator otomatis dan melewati baris yang rusak/error
    df_historis = pd.read_csv(file_historis, sep=None, engine='python', on_bad_lines='skip')
    df_baru = pd.read_csv(file_baru, sep=None, engine='python', on_bad_lines='skip')    
    st.success("Kedua file berhasil dimuat ke dalam sistem!")

    df_historis.columns = df_historis.columns.str.strip()
    df_baru.columns = df_baru.columns.str.strip()
    
    with st.expander("Tinjau Data Mentah yang Diunggah"):
        st.write("**Sampel Data Historis:**", df_historis.head(3))
        st.write("**Sampel Data Baru:**", df_baru.head(3))

    st.markdown("---")
    
    # Tombol Pemicu AI
    if st.button("Mulai Analisis & Prediksi (Groq AI)", type="primary", use_container_width=True):
        if not API_KEY:
            st.error("API Key Groq belum ditemukan di file .env!")
        else:
            client = Groq(api_key=API_KEY)
            
            # Ubah data historis menjadi teks agar bisa dibaca AI sebagai panduan
            konteks_historis = df_historis.to_string(index=False)
            
            # Wadah kosong untuk hasil analisis
            skor_list = []
            alasan_list = []
            
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            # Memproses setiap pelanggan baru baris demi baris
            for idx, row in df_baru.iterrows():
                status_text.text(f"⏳ Menganalisis Klien: {row['ID_Pelanggan']} ({idx+1}/{len(df_baru)})...")
                
                # Prompt Engineering: AI diinstruksikan untuk membaca historis sebelum memprediksi data baru
                prompt = f"""
                Kamu adalah analis B2B senior.
                
                DATA HISTORIS PERUSAHAAN (Sebagai acuan pola penyelesaian dan penentuan status):
                {konteks_historis}
                
                KLIEN YANG HARUS DIANALISIS SAAT INI:
                - Produk: {row['Nama_Produk_Layanan']}
                - Umpan Balik: "{row['Umpan_Balik_Bulan_Ini']}"
                
                TUGAS:
                Berdasarkan pola dari data historis di atas, prediksi status klien ini.
                Format balasanmu HARUS persis seperti ini:
                SKOR: [Angka 1-10, dimana 10 adalah sangat berisiko putus kontrak]
                ALASAN: [1-2 kalimat alasan prediksi dan rekomendasi solusi lokal berdasarkan historis]
                """
                
                try:
                    chat_completion = client.chat.completions.create(
                        messages=[{"role": "user", "content": prompt}],
                        model="llama-3.1-8b-instant", 
                        temperature=0.3
                    )
                    
                    jawaban = chat_completion.choices[0].message.content
                    
                    # Pembersihan teks untuk masuk ke tabel
                    skor = "N/A"
                    alasan = "Gagal memproses alasan"
                    
                    for baris in jawaban.split('\n'):
                        if baris.strip().startswith("SKOR:"):
                            skor = baris.replace("SKOR:", "").strip()
                        elif baris.strip().startswith("ALASAN:"):
                            alasan = baris.replace("ALASAN:", "").strip()
                            
                    skor_list.append(skor)
                    alasan_list.append(alasan)
                    
                except Exception as e:
                    skor_list.append("Error API")
                    alasan_list.append(f"Detail: {str(e)}") # Ini akan memunculkan pesan eror asli dari server Groq
                    
                progress_bar.progress((idx + 1) / len(df_baru))
                time.sleep(0.5) # Jeda ringan menghindari Rate Limit
            
            status_text.text("Analisis Selesai!")
            
            # Memasukkan hasil AI ke dalam tabel baru
            df_baru['Skor_Risiko (1-10)'] = skor_list
            df_baru['Alasan & Rekomendasi Lokal'] = alasan_list
            
            st.subheader("Hasil Analisis Prediksi Universal")
            st.dataframe(df_baru, use_container_width=True)
            
            # Tombol unduh hasil akhir
            csv_hasil = df_baru.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="Unduh Laporan Analisis (CSV)",
                data=csv_hasil,
                file_name="laporan_analisis_klien_terbaru.csv",
                mime="text/csv",
                type="primary"
            )