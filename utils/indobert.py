from transformers import pipeline

# Model sentiment Bahasa Indonesia
classifier = pipeline(
    task="sentiment-analysis",
    model="w11wo/indonesian-roberta-base-sentiment-classifier",
    tokenizer="w11wo/indonesian-roberta-base-sentiment-classifier"
)


def predict_sentiment(text):
    """
    Mengembalikan label dan confidence score.
    """

    if text is None:
        return "Unknown", 0

    text = str(text)

    if text.strip() == "":
        return "Unknown", 0

    try:

        # maksimal 512 token
        result = classifier(text[:512])[0]

        llabel = result["label"].lower()

        if label == "positive":
            label = "Positive"

        elif label == "neutral":
            label = "Neutral"

        elif label == "negative":
            label = "Negative"

        score = round(result["score"], 4)

        return label, score

    except Exception as e:

        print(e)

        return "Error", 0