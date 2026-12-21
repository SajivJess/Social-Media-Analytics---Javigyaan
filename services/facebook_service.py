from apify_client import ApifyClient
import os

# Apify API token loaded from environment variables
APIFY_TOKEN = os.getenv("APIFY_TOKEN", "")

# Initialize the ApifyClient with your API token
client = ApifyClient(APIFY_TOKEN) if APIFY_TOKEN else None

def fetch_facebook_data(location: dict, keywords: list, limit: int = 10):
    """
    Fetch Facebook posts using Apify Facebook Post Scraper actor (KoJrdxJCTtpon81KY).
    Scrapes from provided Facebook pages and normalizes output for frontend.
    """
    if not client:
        print("Warning: APIFY_TOKEN not set; skipping Facebook fetch")
        return []

    print(f"Facebook service called with location: {location}, keywords: {keywords}")

    # Default pages to scrape (can be replaced with user input)
    facebook_pages = [
        "https://www.facebook.com/HQNDRF/",
        "https://www.facebook.com/NDMA.in/"
    ]

    # Optionally, allow frontend to pass custom pages in location or keywords
    # For now, always use the above two

    run_input = {
        "startUrls": [{"url": url} for url in facebook_pages],
        "resultsLimit": limit,
        "captionText": False,
    }

    results = []
    try:
        print(f"Running Facebook actor KoJrdxJCTtpon81KY with input: {run_input}")
        run = client.actor("KoJrdxJCTtpon81KY").call(run_input=run_input)
        for item in client.dataset(run["defaultDatasetId"]).iterate_items():
            # Normalize output for frontend
            results.append({
                "facebookUrl": item.get("facebookUrl"),
                "postId": item.get("postId"),
                "pageName": item.get("pageName"),
                "url": item.get("url"),
                "time": item.get("time"),
                "timestamp": item.get("timestamp"),
                "user": item.get("user"),
                "text": item.get("text"),
                "textReferences": item.get("textReferences", []),
                "likes": item.get("likes", 0),
                "comments": item.get("comments", 0),
                "shares": item.get("shares", 0),
                "topReactionsCount": item.get("topReactionsCount", 0),
                "media": item.get("media", []),
                "feedbackId": item.get("feedbackId"),
                "topLevelUrl": item.get("topLevelUrl"),
                "facebookId": item.get("facebookId"),
                "pageAdLibrary": item.get("pageAdLibrary"),
                "inputUrl": item.get("inputUrl"),
            })
        print(f"Facebook service returning {len(results)} results")
        return results[:limit]
    except Exception as e:
        print(f"Error in Facebook service: {e}")
        return []
