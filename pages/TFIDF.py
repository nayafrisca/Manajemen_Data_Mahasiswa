import streamlit as st
import pandas as pd
import os

from utils.tfidf import extract_keywords

st.set_page_config(
    page_title="TF-IDF",
    page_icon="🔑",
    layout="wide"
)

st.title("🔑 Analisis Keyword TF-IDF")

DATASET = "output/dataset_hasil.xlsx"

if not os.path.exists(DATASET):
    st.error("dataset_hasil.xlsx belum tersedia.")
    st.stop()

df = pd.read_excel(DATASET)

if "Isi" not in df.columns:
    st.error("Kolom 'Isi' tidak ditemukan.")
    st.stop()

if st.button("Hitung TF-IDF"):

    texts = (
        df["Isi"]
        .fillna("")
        .astype(str)
        .tolist()
    )

    keywords = extract_keywords(texts)

    if len(keywords) == 0:
        st.warning("Tidak ada keyword yang dapat dihitung.")
        st.stop()

    keyword_df = pd.DataFrame(
        keywords,
        columns=["Keyword", "Score"]
    )

    st.success("Perhitungan TF-IDF berhasil.")

    st.dataframe(
        keyword_df,
        use_container_width=True
    )

    st.bar_chart(
        keyword_df.set_index("Keyword")
    )

    csv = keyword_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇ Download Hasil TF-IDF (CSV)",
        data=csv,
        file_name="hasil_tfidf.csv",
        mime="text/csv"
    )