import streamlit as st

st.set_page_config(
    page_title="Media Monitoring Giant Sea Wall",
    page_icon="🌊",
    layout="wide"
)

# =====================================================
# HEADER
# =====================================================

st.title("🌊 Media Monitoring Giant Sea Wall")
st.markdown(
    """
Sistem berbasis **Text Mining** untuk melakukan analisis sentimen pemberitaan
**Giant Sea Wall** pada media online Indonesia menggunakan **IndoBERT**.
"""
)

st.divider()

# =====================================================
# DESKRIPSI
# =====================================================

st.subheader("📌 Tentang Aplikasi")

st.write(
    """
Aplikasi ini dikembangkan untuk membantu proses monitoring media terhadap
pemberitaan **Giant Sea Wall** secara otomatis.

Pengguna cukup memasukkan daftar URL artikel, kemudian sistem akan melakukan
pengambilan artikel, preprocessing, analisis sentimen, ekstraksi keyword,
Named Entity Recognition (NER), serta menyajikan hasil analisis dalam bentuk
dashboard interaktif.
"""
)

st.divider()

# =====================================================
# FITUR
# =====================================================

st.subheader("✨ Fitur Utama")

col1, col2 = st.columns(2)

with col1:

    st.success("📄 Scraping Artikel")
    st.write(
        "Mengambil judul dan isi artikel dari URL berita secara otomatis."
    )

    st.success("🧹 Preprocessing")
    st.write(
        "Membersihkan teks melalui case folding, tokenizing, stopword removal, dan stemming."
    )

    st.success("😊 Analisis Sentimen")
    st.write(
        "Menggunakan model IndoBERT untuk mengklasifikasikan sentimen menjadi Positive, Neutral, atau Negative."
    )

with col2:

    st.success("🔑 TF-IDF")
    st.write(
        "Menampilkan keyword yang paling dominan pada kumpulan artikel."
    )

    st.success("🏢 Named Entity Recognition")
    st.write(
        "Mengidentifikasi entitas penting seperti organisasi, lokasi, maupun institusi."
    )

    st.success("📊 Dashboard")
    st.write(
        "Menyajikan hasil analisis dalam bentuk grafik dan visualisasi interaktif."
    )

st.divider()

# =====================================================
# ALUR SISTEM
# =====================================================

st.subheader("🔄 Alur Sistem")

st.info(
    """
**Input URL**
⬇

**Scraping Artikel**
⬇

**Preprocessing**
⬇

**Analisis Sentimen (IndoBERT)**
⬇

**TF-IDF**
⬇

**Named Entity Recognition**
⬇

**Dashboard Visualisasi**
"""
)

st.divider()

# =====================================================
# TEKNOLOGI
# =====================================================

st.subheader("🛠 Teknologi yang Digunakan")

tech1, tech2, tech3, tech4 = st.columns(4)

tech1.metric("Python", "3.x")
tech2.metric("Framework", "Streamlit")
tech3.metric("Model AI", "IndoBERT")
tech4.metric("Library", "Scikit-learn")

st.divider()

# =====================================================
# MENU
# =====================================================

st.subheader("📂 Menu Aplikasi")

st.markdown(
    """
Silakan gunakan menu pada **sidebar sebelah kiri** untuk menjalankan proses analisis.

1. 📄 Dataset
2. 🧹 Preprocessing
3. 😊 Sentiment Analysis
4. 🔑 TF-IDF
5. 🏢 Named Entity Recognition
6. ☁ Word Cloud
7. 🌊 Dashboard
"""
)

st.divider()

st.caption(
    "Sistem Media Monitoring Giant Sea Wall © 2026"
)