import streamlit as st
import pandas as pd
import os

from utils.article_scraper import get_article

st.set_page_config(
    page_title="Dataset",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Dataset Artikel")

INPUT = "artikel.xlsx"
OUTPUT = "output/dataset_hasil.xlsx"

df_url = pd.read_excel(INPUT)

st.subheader("Daftar URL")

st.dataframe(
    df_url,
    use_container_width=True,
    hide_index=True
)

if st.button("Ambil Artikel"):

    # ===============================
    # Baca dataset lama
    # ===============================

    if os.path.exists(OUTPUT):

        dataset = pd.read_excel(OUTPUT)

    else:

        dataset = pd.DataFrame()

    progress = st.progress(0)

    total = len(df_url)

    for i, row in df_url.iterrows():

        url = str(row["url"]).strip()

        # ===============================
        # URL sudah ada?
        # ===============================

        if (
            not dataset.empty
            and "URL" in dataset.columns
            and url in dataset["URL"].astype(str).values
        ):

            progress.progress((i + 1) / total)
            continue

        success, title, text = get_article(url)

        new_row = {

            "URL": url,

            "Judul": title,

            "Isi": text,

            "Status": "Berhasil" if success else "Gagal"

        }

        dataset = pd.concat(
            [
                dataset,
                pd.DataFrame([new_row])
            ],
            ignore_index=True
        )

        progress.progress((i + 1) / total)

    dataset.to_excel(
        OUTPUT,
        index=False
    )

    st.success("Dataset berhasil diperbarui.")

    st.dataframe(
        dataset,
        use_container_width=True,
        hide_index=True
    )