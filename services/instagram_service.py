from apify_client import ApifyClient
import os

# Apify API token loaded from environment variables
APIFY_TOKEN = os.getenv("APIFY_TOKEN", "")

# Initialize the ApifyClient with your API token
client = ApifyClient(APIFY_TOKEN) if APIFY_TOKEN else None

# Map city names to direct Instagram URLs
CITY_INSTAGRAM_URLS = {
    "chennai": [
        "https://www.instagram.com/chennaicorp/",
        "https://www.instagram.com/mycitychennai/"
    ],
    "mumbai": ["https://www.instagram.com/mumbaipolice/", "https://www.instagram.com/mumbai_diaries/"],
    "delhi": ["https://www.instagram.com/delhipolice/", "https://www.instagram.com/delhidiaries/"],
    "kolkata": ["https://www.instagram.com/calcutta_ports_trust/"],
    "bangalore": ["https://www.instagram.com/bangalorepolice/"],
    "hyderabad": ["https://www.instagram.com/hyderabadpolice/"],
    # Add more city-URL mappings as needed
}

def fetch_instagram_data(location: dict, keywords: list, limit: int = 10):
    """
    Fetch Instagram posts using direct URLs approach with Apify Instagram Post Scraper.
    Uses city-based Instagram URLs and gets all content (no keyword filtering).
    """
    if not client:
        print("Warning: APIFY_TOKEN not set; skipping Instagram fetch")
        return []

    print(f"Instagram service called with location: {location}, keywords: {keywords}")
    print("Note: Getting all posts from Chennai accounts using direct URLs")
    
    city = location.get('city', '').lower() if location else ''
    urls = CITY_INSTAGRAM_URLS.get(city, [])
    
    if not urls:
        print(f"No Instagram URLs found for city: {city}")
        return []

    results = []
    
    try:
        for url in urls[:2]:  # Limit to first 2 URLs to avoid too many API calls
            print(f"Fetching Instagram data from URL: {url}")
            
            # Prepare the Actor input using direct URLs approach
            run_input = {
                "directUrls": [url],
                "resultsType": "posts", 
                "resultsLimit": max(limit // len(urls), 20),  # Distribute limit across URLs
                "searchType": "hashtag",
                "searchLimit": 1,
                "addParentData": False,
            }
            
            # Run the Actor and wait for it to finish
            run = client.actor("shu8hvrXbJbY3Eb9W").call(run_input=run_input)
            
            # Fetch results from the run's dataset
            for item in client.dataset(run["defaultDatasetId"]).iterate_items():
                caption = item.get('caption', '')
                # Get all posts from Chennai accounts (no keyword filtering)
                results.append({
                    "id": item.get("id"),
                    "caption": caption,
                    "url": item.get("url"),
                    "timestamp": item.get("timestamp"),
                    "likes": item.get("likesCount"),
                    "comments": item.get("commentsCount"),
                    "image": item.get("displayUrl"),
                    "hashtag": url.split('/')[-2],  # Extract account name from URL
                    "keyword": None,  # No keyword filtering for Chennai accounts
                    "source": "Instagram"
                })
                    
            if len(results) >= limit:
                break
                    
        print(f"Instagram service returning {len(results)} results")
        return results[:limit]
        
    except Exception as e:
        print(f"Error in Instagram service: {e}")
        return []
