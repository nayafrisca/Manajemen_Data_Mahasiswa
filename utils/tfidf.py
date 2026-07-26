from sklearn.feature_extraction.text import TfidfVectorizer


def extract_keywords(texts, top_n=10):

    # Hapus data kosong
    texts = [
        str(text).strip()
        for text in texts
        if str(text).strip() != ""
    ]

    if len(texts) == 0:
        return []

    vectorizer = TfidfVectorizer(
        max_features=1000
    )

    tfidf_matrix = vectorizer.fit_transform(texts)

    feature_names = vectorizer.get_feature_names_out()

    scores = tfidf_matrix.sum(axis=0).A1

    keywords = list(zip(feature_names, scores))

    keywords.sort(
        key=lambda x: x[1],
        reverse=True
    )

    return keywords[:top_n]