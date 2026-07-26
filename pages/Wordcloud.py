import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import os

from utils.preprocess import preprocess_text

st.set_page_config(
    page_title="Word Cloud",
    page_icon="☁",
    layout="wide"
)

st.title("☁ Word Cloud Giant Sea Wall")

DATASET = "output/dataset_hasil.xlsx"

if not os.path.exists(DATASET):
    st.error("dataset_hasil.xlsx belum tersedia.")
    st.stop()

df = pd.read_excel(DATASET)

if "Isi" not in df.columns:
    st.error("Kolom 'Isi' tidak ditemukan.")
    st.stop()

if st.button("Generate Word Cloud"):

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
        width=1400,
        height=700,
        background_color="white",
        max_words=200,
        collocations=False
    ).generate(gabungan)

    fig, ax = plt.subplots(figsize=(16,8))

    ax.imshow(wc, interpolation="bilinear")
    ax.axis("off")

    st.pyplot(fig)

    st.success("Word Cloud berhasil dibuat.")