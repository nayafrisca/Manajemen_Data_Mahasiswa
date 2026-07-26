import streamlit as st
import pandas as pd
import os
import hashlib

from utils.indobert import predict_sentiment

st.set_page_config(
    page_title="Analisis Sentimen",
    page_icon="😊",
    layout="wide"
)

st.title("😊 Analisis Sentimen")

DATASET = "output/dataset_hasil.xlsx"

if not os.path.exists(DATASET):
    st.error("dataset_hasil.xlsx tidak ditemukan.")
    st.stop()

df = pd.read_excel(DATASET)

if "Isi" not in df.columns:
    st.error("Kolom 'Isi' tidak ditemukan.")
    st.stop()

# ==========================================
# Pastikan kolom tersedia
# ==========================================

if "Sentimen" not in df.columns:
    df["Sentimen"] = ""

if "Confidence" not in df.columns:
    df["Confidence"] = ""

if "Hash" not in df.columns:
    df["Hash"] = ""

# ==========================================
# Fungsi Hash
# ==========================================

def generate_hash(text):

    text = "" if pd.isna(text) else str(text)

    return hashlib.md5(
        text.encode("utf-8")
    ).hexdigest()

# ==========================================
# Analisis hanya data baru / berubah
# ==========================================

progress = st.progress(0)
status = st.empty()

total = len(df)

jumlah_dianalisis = 0

for i in range(total):

    text = str(df.at[i, "Isi"]) if pd.notna(df.at[i, "Isi"]) else ""

    current_hash = generate_hash(text)

    saved_hash = str(df.at[i, "Hash"])

    # Jika hash sama dan sudah ada hasil sentiment
    if (
        current_hash == saved_hash
        and str(df.at[i, "Sentimen"]).strip() != ""
    ):

        progress.progress((i + 1) / total)
        continue

    # Jalankan IndoBERT
    label, score = predict_sentiment(text)

    df.at[i, "Sentimen"] = label
    df.at[i, "Confidence"] = round(float(score), 4)
    df.at[i, "Hash"] = current_hash

    jumlah_dianalisis += 1

    progress.progress((i + 1) / total)
    status.text(
        f"Menganalisis artikel {i+1} dari {total}"
    )

# ==========================================
# Simpan
# ==========================================

df.to_excel(DATASET, index=False)

progress.empty()
status.empty()

if jumlah_dianalisis == 0:

    st.success(
        "✅ Semua artikel sudah pernah dianalisis. Tidak ada data baru."
    )

else:

    st.success(
        f"✅ {jumlah_dianalisis} artikel berhasil dianalisis."
    )

# ==========================================
# Statistik
# ==========================================

positive = (
    df["Sentimen"]
    .astype(str)
    .str.lower()
    .eq("positive")
    .sum()
)

neutral = (
    df["Sentimen"]
    .astype(str)
    .str.lower()
    .eq("neutral")
    .sum()
)

negative = (
    df["Sentimen"]
    .astype(str)
    .str.lower()
    .eq("negative")
    .sum()
)

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Artikel", len(df))
c2.metric("😊 Positive", positive)
c3.metric("😐 Neutral", neutral)
c4.metric("☹️ Negative", negative)

st.divider()

st.subheader("📄 Hasil Analisis")

st.dataframe(
    df[
        [
            "Judul",
            "Sentimen",
            "Confidence"
        ]
    ],
    use_container_width=True,
    hide_index=True
)