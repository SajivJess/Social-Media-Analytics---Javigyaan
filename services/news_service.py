from gnews import GNews

# Initialize GNews client
google_news = GNews(language='en', country='IN', max_results=10)

def fetch_news_data(location, keywords):
    city = location.get('city', '') if location else ''
    # Build search query from city and keywords
    query_parts = []
    if city:
        query_parts.append(city)
    if keywords:
        query_parts.extend(keywords)
    query = ' '.join(query_parts)
    if not query:
        query = 'India'  # fallback default
    # Try 2 hours, then 24 hours, then 3 days
    articles = []
    for when in ['2h', '1d', '3d']:
        google_news.when = when
        articles = google_news.get_news(query)
        if articles:
            break
    results = []
    for article in articles:
        results.append({
            'title': article.get('title', ''),
            'url': article.get('url', ''),
            'summary': article.get('description', ''),
            'published': article.get('published date', ''),
            'source': article.get('publisher', {}).get('title', '')
        })
    return results
