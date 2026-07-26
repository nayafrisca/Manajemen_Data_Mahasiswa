from newspaper import Article


def get_article(url):
    """
    Mengambil judul dan isi artikel dari URL.
    Mengembalikan:
        success, title, text
    """

    try:
        article = Article(url, language="id")

        article.download()
        article.parse()

        return True, article.title, article.text

    except Exception as e:

        return False, "", str(e)