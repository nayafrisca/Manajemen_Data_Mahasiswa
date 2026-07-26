import streamlit as st
import pandas as pd

from utils.article_scraper import get_article

st.title("📄 Dataset Artikel")

df = pd.read_excel("artikel.xlsx")

st.write(df)

if st.button("Ambil Artikel"):

    hasil = []

    progress = st.progress(0)

    for i, row in df.iterrows():

        success, title, text = get_article(row["url"])

        hasil.append({
            "URL": row["url"],
            "Judul": title,
            "Isi": text,
            "Status": "Berhasil" if success else "Gagal"
        })

        progress.progress((i + 1) / len(df))

    hasil_df = pd.DataFrame(hasil)

    st.success("Selesai")

    st.dataframe(hasil_df)

    hasil_df.to_excel(
        "output/dataset_hasil.xlsx",
        index=False
    )