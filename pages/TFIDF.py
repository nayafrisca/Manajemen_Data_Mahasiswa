import streamlit as st
import pandas as pd
import hashlib
import os

from utils.tfidf import extract_keywords

st.set_page_config(
    page_title="TF-IDF",
    page_icon="🔑",
    layout="wide"
)

st.title("🔑 Analisis Keyword TF-IDF")

DATASET = "output/dataset_hasil.xlsx"
OUTPUT = "output/hasil_tfidf.xlsx"

if not os.path.exists(DATASET):
    st.error("dataset_hasil.xlsx belum tersedia.")
    st.stop()

df = pd.read_excel(DATASET)

if "Isi" not in df.columns:
    st.error("Kolom Isi tidak ditemukan.")
    st.stop()

# =====================================
# HASH DATASET
# =====================================

text = (
    df["Isi"]
    .fillna("")
    .astype(str)
    .str.strip()
    .to_json(force_ascii=False)
)

current_hash = hashlib.md5(
    text.encode("utf-8")
).hexdigest()

need_process = True

if os.path.exists(OUTPUT):

    old = pd.read_excel(OUTPUT)

    if (
        "Hash_TFIDF" in old.columns
        and len(old) > 0
        and old.loc[0, "Hash_TFIDF"] == current_hash
    ):
        need_process = False
        keyword_df = old.drop(columns=["Hash_TFIDF"])

# =====================================
# PROSES JIKA DATASET BERUBAH
# =====================================

if need_process:

    st.info("Dataset berubah. Menghitung TF-IDF...")

    texts = (
        df["Isi"]
        .fillna("")
        .astype(str)
        .tolist()
    )

    keywords = extract_keywords(texts)

    keyword_df = pd.DataFrame(
        keywords,
        columns=[
            "Keyword",
            "Score"
        ]
    )

    keyword_df["Hash_TFIDF"] = ""

    keyword_df.loc[
        0,
        "Hash_TFIDF"
    ] = current_hash

    keyword_df.to_excel(
        OUTPUT,
        index=False
    )

    st.success("TF-IDF berhasil dihitung.")

else:

    st.success("✅ Dataset tidak berubah. Menggunakan hasil TF-IDF sebelumnya.")

# =====================================
# TAMPILKAN
# =====================================

st.dataframe(
    keyword_df.drop(
        columns=["Hash_TFIDF"],
        errors="ignore"
    ),
    use_container_width=True,
    hide_index=True
)

st.bar_chart(
    keyword_df.set_index("Keyword")["Score"]
)