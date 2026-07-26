import streamlit as st
import pandas as pd
import plotly.express as px
import os
from datetime import datetime

st.set_page_config(
    page_title="Dashboard",
    page_icon="🌊",
    layout="wide"
)

st.title("🌊 Dashboard Media Monitoring Giant Sea Wall")

DATASET = "output/dataset_hasil.xlsx"
TFIDF = "output/hasil_tfidf.xlsx"
WORDCLOUD = "output/wordcloud.png"

# =====================================================
# DATASET
# =====================================================

if not os.path.exists(DATASET):
    st.warning("Dataset belum tersedia.")
    st.stop()

df = pd.read_excel(DATASET)

# =====================================================
# LAST UPDATE
# =====================================================

last_update = datetime.fromtimestamp(
    os.path.getmtime(DATASET)
)

st.caption(
    f"🕒 Dataset terakhir diperbarui : {last_update.strftime('%d-%m-%Y %H:%M:%S')}"
)

# =====================================================
# KPI
# =====================================================

total = len(df)

berhasil = (
    len(df[df["Status"] == "Berhasil"])
    if "Status" in df.columns
    else 0
)

gagal = (
    len(df[df["Status"] == "Gagal"])
    if "Status" in df.columns
    else 0
)

positive = (
    len(df[df["Sentimen"] == "Positive"])
    if "Sentimen" in df.columns
    else 0
)

neutral = (
    len(df[df["Sentimen"] == "Neutral"])
    if "Sentimen" in df.columns
    else 0
)

negative = (
    len(df[df["Sentimen"] == "Negative"])
    if "Sentimen" in df.columns
    else 0
)

c1, c2, c3, c4, c5, c6 = st.columns(6)

c1.metric("📰 Artikel", total)
c2.metric("✅ Berhasil", berhasil)
c3.metric("❌ Gagal", gagal)
c4.metric("😊 Positive", positive)
c5.metric("😐 Neutral", neutral)
c6.metric("☹️ Negative", negative)

st.divider()

# =====================================================
# VISUALISASI
# =====================================================

left, right = st.columns(2)

# =====================================================
# PIE CHART
# =====================================================

with left:

    st.subheader("📈 Distribusi Sentimen")

    if "Sentimen" in df.columns:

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

        st.info("Belum ada hasil Sentiment.")

# =====================================================
# TOP KEYWORD
# =====================================================

with right:

    st.subheader("🔑 Top Keyword")

    if os.path.exists(TFIDF):

        keyword_df = pd.read_excel(TFIDF)

        if "Hash_TFIDF" in keyword_df.columns:
            keyword_df = keyword_df.drop(
                columns=["Hash_TFIDF"]
            )

        fig = px.bar(
            keyword_df,
            x="Keyword",
            y="Score",
            text_auto=".3f"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.info(
            "Silakan jalankan halaman TF-IDF terlebih dahulu."
        )

st.divider()

# =====================================================
# ENTITY + WORDCLOUD
# =====================================================

left, right = st.columns(2)

# =====================================================
# ENTITY
# =====================================================

with left:

    st.subheader("🏢 Top Entity")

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
                y="Jumlah",
                text_auto=True
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.info("Belum ada Entity.")

    else:

        st.info("NER belum dijalankan.")

# =====================================================
# WORD CLOUD
# =====================================================

with right:

    st.subheader("☁ Word Cloud")

    if os.path.exists(WORDCLOUD):

        st.image(
            WORDCLOUD,
            use_container_width=True
        )

    else:

        st.info(
            "Silakan jalankan halaman WordCloud terlebih dahulu."
        )

st.divider()

# =====================================================
# PREVIEW DATASET
# =====================================================

st.subheader("📄 Preview Dataset")

st.dataframe(
    df.head(20),
    use_container_width=True,
    hide_index=True
)

st.caption(
    f"Menampilkan 20 dari {len(df)} artikel."
)