import streamlit as st

st.set_page_config(
    page_title="Media Monitoring Giant Sea Wall",
    page_icon="🌊",
    layout="wide"
)

st.title("🌊 Media Monitoring Giant Sea Wall")

st.markdown("""
## Selamat Datang

Aplikasi ini digunakan untuk:

- Mengambil artikel dari URL
- Melakukan preprocessing
- Analisis Sentimen menggunakan IndoBERT
- Ekstraksi Keyword menggunakan TF-IDF
- Named Entity Recognition
- Menampilkan Dashboard

Silakan pilih menu di sebelah kiri.
""")