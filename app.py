from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from services.news_service import fetch_news_data
from services.twitter_service import fetch_twitter_data
from services.facebook_service import fetch_facebook_data
from services.instagram_service import fetch_instagram_data
import os
import requests
import time

load_dotenv()

app = Flask(__name__)
allowed_origins = [o.strip() for o in os.getenv("ALLOWED_ORIGINS", "*").split(",") if o.strip()]
CORS(app, resources={r"/*": {"origins": allowed_origins or "*"}})

def fetch_apify_facebook_instagram(city, keywords):
    APIFY_TOKEN = os.getenv("APIFY_TOKEN", "")
    ACTOR_ID = os.getenv("APIFY_ACTOR_ID", "VYWtT8wJIcrI5CQz1")  # Updated to new actor ID
    if not APIFY_TOKEN:
        return [], []
    url = f"https://api.apify.com/v2/acts/{ACTOR_ID}/runs?token={APIFY_TOKEN}"
    payload = {
        "city": city,
        "keywords": keywords
    }
    print(f"Starting Apify actor with payload: {payload}")
    run = requests.post(url, json=payload).json()
    print(f"Apify run response: {run}")
    run_id = run.get("data", {}).get("id")
    if not run_id:
        print("ERROR: No run_id returned from Apify actor start")
        return [], []
    status_url = f"https://api.apify.com/v2/actor-runs/{run_id}?token={APIFY_TOKEN}"
    for i in range(60):
        status = requests.get(status_url).json()
        current_status = status.get("data", {}).get("status")
        print(f"Apify actor status check {i+1}/60: {current_status}")
        if current_status == "SUCCEEDED":
            break
        elif current_status in ["FAILED", "ABORTED", "TIMED-OUT"]:
            print(f"ERROR: Apify actor failed with status: {current_status}")
            return [], []
        time.sleep(2)
    
    if current_status != "SUCCEEDED":
        print(f"ERROR: Apify actor did not complete successfully. Final status: {current_status}")
        return [], []
    
    dataset_id = status.get("data", {}).get("defaultDatasetId")
    if not dataset_id:
        print("ERROR: No dataset_id returned from Apify actor")
        return [], []
    dataset_url = f"https://api.apify.com/v2/datasets/{dataset_id}/items?token={APIFY_TOKEN}"
    items = requests.get(dataset_url).json()
    print('APIFY RAW ITEMS:', items)  # Debug print to see what is returned
    print(f'APIFY ITEMS COUNT: {len(items) if isinstance(items, list) else "Not a list"}')
    
    # Try different approaches to extract Facebook/Instagram data
    facebook_results = []
    instagram_results = []
    
    if isinstance(items, list):
        for item in items:
            print(f"Item structure: {list(item.keys()) if isinstance(item, dict) else type(item)}")
            if isinstance(item, dict):
                # Check if item has a source field
                if item.get("source") == "Facebook":
                    facebook_results.append(item)
                elif item.get("source") == "Instagram":
                    instagram_results.append(item)
                # Also check platform field (alternative naming)
                elif item.get("platform") == "Facebook":
                    facebook_results.append(item)
                elif item.get("platform") == "Instagram":
                    instagram_results.append(item)
    
    print(f'Facebook results: {len(facebook_results)}, Instagram results: {len(instagram_results)}')
    return facebook_results, instagram_results

@app.route("/api/search", methods=["POST"])
def search():
    """
    Example request body:
    {
        "location": {"city": "Chennai", "lat": 13.08, "lon": 80.27},
        "radius": 50,
        "keywords": ["flood", "tsunami"]
    }
    """
    data = request.json
    location = data.get("location", {"city": ""})
    radius = data.get("radius", 50)   # not used in news, but kept for future
    keywords = data.get("keywords", [])
    city = location.get("city", "")

    # Fetch from news service
    news_results = fetch_news_data(location, keywords)
    twitter_results = fetch_twitter_data(location, radius, keywords)
    
    # Use individual services directly instead of the failing Apify actor
    print("=== STARTING FACEBOOK/INSTAGRAM FETCH ===")
    
    print("Using individual Facebook service...")
    try:
        facebook_results = fetch_facebook_data(location, keywords)
        print(f"Individual Facebook service returned: {len(facebook_results)} results")
    except Exception as e:
        print(f"Facebook service error: {e}")
        facebook_results = []
    
    print("Using individual Instagram service...")
    try:
        instagram_results = fetch_instagram_data(location, keywords)
        print(f"Individual Instagram service returned: {len(instagram_results)} results")
    except Exception as e:
        print(f"Instagram service error: {e}")
        instagram_results = []
    
    print(f"=== FINAL RESULTS - Facebook: {len(facebook_results)}, Instagram: {len(instagram_results)} ===")

    return jsonify({
        "news": {
            "source": "Google News",
            "count": len(news_results),
            "results": news_results
        },
        "twitter": {
            "source": "Twitter",
            "count": len(twitter_results),
            "results": twitter_results
        },
        "facebook": {
            "source": "Facebook",
            "count": len(facebook_results),
            "results": facebook_results
        },
        "instagram": {
            "source": "Instagram",
            "count": len(instagram_results),
            "results": instagram_results
        }
    })

@app.route("/api/search", methods=["GET"])
def search_get():
    return jsonify({"error": "Please use POST to access this endpoint."}), 405

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Welcome to the Jalvigyaan API. Use /api/search for news search."})

if __name__ == "__main__":
    # For dev only, in production use gunicorn
    port = int(os.getenv("PORT", 5000))
    debug_mode = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    app.run(host="0.0.0.0", port=port, debug=debug_mode)
