from gnews import GNews

news = GNews()

def get_finance_news():
    """Fetches latest finance news from google."""
    result = news.get_news("finance")
    return result

articles = get_finance_news()
print(articles)