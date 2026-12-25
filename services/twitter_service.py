import requests
import os

# Twitter API key loaded from environment variables
TWITTER_API_KEY = os.getenv("TWITTER_API_KEY", "")
BASE_URL = "https://api.twitterapi.io/twitter/tweet/advanced_search"

def fetch_twitter_data(location: dict, radius: int, keywords: list):
    """
    Fetch tweets based on keywords using twitterapi.io advanced search.
    """
    if not TWITTER_API_KEY:
        print("Warning: TWITTER_API_KEY not set; skipping Twitter fetch")
        return []
    results = []
    for keyword in keywords:
        # Build a query string, optionally include city if present
        query = keyword
        if location and location.get('city'):
            query += f" {location['city']}"
        params = {
            "query": query,
            "queryType": "Latest"
        }
        headers = {"x-api-key": TWITTER_API_KEY}
        try:
            resp = requests.get(BASE_URL, params=params, headers=headers)
            print("Twitter API raw response:", resp.text)  # Debug print
            if resp.status_code == 200:
                data = resp.json()
                count = 0
                for tweet in data.get("tweets", []):
                    if count >= 10:
                        break
                    username = tweet.get("user", {}).get("username")
                    tweet_id = tweet.get("id")
                    tweet_url = f"https://twitter.com/{username}/status/{tweet_id}" if username and tweet_id else None
                    results.append({
                        "id": tweet_id,
                        "text": tweet.get("text"),
                        "user": username,
                        "created_at": tweet.get("created_at"),
                        "keyword": keyword,
                        "location": location,
                        "url": tweet_url
                    })
                    count += 1
            else:
                print("Twitter API Error:", resp.text)
        except Exception as e:
            print("Error fetching tweets:", e)
    return results[:10]
