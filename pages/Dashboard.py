import streamlit as st
import pandas as pd
import plotly.express as px
import os

from utils.tfidf import extract_keywords

st.set_page_config(
    page_title="Dashboard",
    page_icon="🌊",
    layout="wide"
)

st.title("🌊 Dashboard Media Monitoring Giant Sea Wall")

DATASET = "output/dataset_hasil.xlsx"

if not os.path.exists(DATASET):
    st.warning("Dataset belum tersedia.")
    st.stop()

df = pd.read_excel(DATASET)

# ============================
# KPI
# ============================

total = len(df)

berhasil = (
    len(df[df["Status"] == "Berhasil"])
    if "Status" in df.columns else 0
)

gagal = (
    len(df[df["Status"] == "Gagal"])
    if "Status" in df.columns else 0
)

positive = 0
neutral = 0
negative = 0

if "Sentimen" in df.columns:

    positive = len(df[df["Sentimen"] == "Positive"])
    neutral = len(df[df["Sentimen"] == "Neutral"])
    negative = len(df[df["Sentimen"] == "Negative"])

c1, c2, c3, c4, c5, c6 = st.columns(6)

c1.metric("Artikel", total)
c2.metric("Berhasil", berhasil)
c3.metric("Gagal", gagal)
c4.metric("😊 Positive", positive)
c5.metric("😐 Neutral", neutral)
c6.metric("☹ Negative", negative)

st.divider()

# ============================
# PIE CHART
# ============================

if "Sentimen" in df.columns:

    st.subheader("📈 Distribusi Sentimen")

    sentiment = (
        df["Sentimen"]
        .value_counts()
        .reset_index()
    )

    sentiment.columns = [
        "Sentimen",
        "Jumlah"
    ]

    fig = px.pie(
        sentiment,
        names="Sentimen",
        values="Jumlah",
        hole=0.45
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

else:

    st.info("Analisis sentimen belum dijalankan.")

st.divider()

# ============================
# TOP KEYWORD
# ============================

st.subheader("🔑 Top 10 Keyword")

if "Isi" in df.columns:

    texts = df["Isi"].fillna("").tolist()

    keywords = extract_keywords(texts)

    if len(keywords) > 0:

        keyword_df = pd.DataFrame(
            keywords,
            columns=[
                "Keyword",
                "Score"
            ]
        )

        fig = px.bar(
            keyword_df,
            x="Keyword",
            y="Score"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.info("Keyword belum tersedia.")

st.divider()

# ============================
# ENTITY
# ============================

st.subheader("🏢 Named Entity")

if "Entity" in df.columns:

    entity_list = []

    for item in df["Entity"].fillna(""):

        for entity in str(item).split(","):

            entity = entity.strip()

            if entity != "":
                entity_list.append(entity)

    if len(entity_list) > 0:

        entity_df = (
            pd.Series(entity_list)
            .value_counts()
            .reset_index()
        )

        entity_df.columns = [
            "Entity",
            "Jumlah"
        ]

        fig = px.bar(
            entity_df,
            x="Entity",
            y="Jumlah"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.info("Belum ada entity.")

else:

    st.info("NER belum dijalankan.")

st.divider()

# ============================
# PREVIEW
# ============================

st.subheader("📄 Preview Dataset")

st.dataframe(
    df,
    use_container_width=True
)