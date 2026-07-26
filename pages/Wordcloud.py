import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import hashlib
import os

from utils.preprocess import preprocess_text

st.set_page_config(
    page_title="Word Cloud",
    page_icon="☁",
    layout="wide"
)

st.title("☁ Word Cloud Giant Sea Wall")

DATASET = "output/dataset_hasil.xlsx"
IMAGE = "output/wordcloud.png"
HASHFILE = "output/wordcloud.hash"

if not os.path.exists(DATASET):
    st.error("dataset_hasil.xlsx belum tersedia.")
    st.stop()

df = pd.read_excel(DATASET)

if "Isi" not in df.columns:
    st.error("Kolom 'Isi' tidak ditemukan.")
    st.stop()

# ==========================================
# HASH DATASET
# ==========================================

text_hash = (
    df["Isi"]
    .fillna("")
    .astype(str)
    .str.strip()
    .to_json(force_ascii=False)
)

current_hash = hashlib.md5(
    text_hash.encode("utf-8")
).hexdigest()

need_generate = True

if os.path.exists(HASHFILE) and os.path.exists(IMAGE):

    with open(HASHFILE, "r") as f:
        saved_hash = f.read()

    if saved_hash == current_hash:
        need_generate = False

# ==========================================
# GENERATE WORD CLOUD
# ==========================================

if need_generate:

    st.info("Dataset berubah. Membuat Word Cloud...")

    texts = (
        df["Isi"]
        .fillna("")
        .astype(str)
        .tolist()
    )

    hasil = []

    for text in texts:

        clean = preprocess_text(text)

        if clean.strip() != "":
            hasil.append(clean)

    if len(hasil) == 0:
        st.warning("Tidak ada teks yang dapat diproses.")
        st.stop()

    gabungan = " ".join(hasil)

    wc = WordCloud(
        width=1600,
        height=800,
        background_color="white",
        max_words=200,
        collocations=False
    ).generate(gabungan)

    wc.to_file(IMAGE)

    with open(HASHFILE, "w") as f:
        f.write(current_hash)

    st.success("Word Cloud berhasil dibuat.")

else:

    st.success("✅ Dataset tidak berubah. Menggunakan Word Cloud sebelumnya.")

# ==========================================
# TAMPILKAN
# ==========================================

fig, ax = plt.subplots(figsize=(16,8))

img = plt.imread(IMAGE)

ax.imshow(img)

ax.axis("off")

st.pyplot(fig)