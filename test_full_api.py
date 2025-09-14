#!/usr/bin/env python3
"""
Test the full API endpoint to see what data is returned
"""
import requests
import json

def test_api():
    print("🧪 Testing full API endpoint...")
    
    try:
        # Test the API endpoint
        response = requests.post('http://localhost:5000/api/search', 
                               json={'location': {'city': 'Chennai'}, 'keywords': ['flood']},
                               timeout=120)  # 2 minutes timeout for the scraping
        
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            
            print("\n📊 API Response Summary:")
            print(f"- News count: {data.get('news', {}).get('count', 0)}")
            print(f"- Twitter count: {data.get('twitter', {}).get('count', 0)}")  
            print(f"- Facebook count: {data.get('facebook', {}).get('count', 0)}")
            print(f"- Instagram count: {data.get('instagram', {}).get('count', 0)}")
            
            # Check Facebook data specifically
            facebook_data = data.get('facebook', {})
            if facebook_data.get('count', 0) > 0:
                print("\n✅ Facebook data found:")
                posts = facebook_data.get('posts', [])
                for i, post in enumerate(posts[:2], 1):
                    print(f"{i}. Title: {post.get('title', 'No title')}")
                    print(f"   Content: {post.get('content', 'No content')[:100]}...")
                    print(f"   Page: {post.get('page', 'Unknown page')}")
            else:
                print("\n❌ No Facebook data returned")
                print(f"Facebook response: {facebook_data}")
            
        else:
            print(f"❌ API request failed: {response.text}")
            
    except requests.exceptions.Timeout:
        print("⏱️  Request timed out - this is normal for first-time scraping")
    except Exception as e:
        print(f"❌ Error testing API: {e}")

if __name__ == "__main__":
    test_api()