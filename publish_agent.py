import os
import tweepy
import requests
from datetime import datetime

# Twitter API credentials
TWITTER_API_KEY = "9gXoQcOWtMvPafo9mLx6MUNEP"
TWITTER_API_SECRET = "3rJHI3EPzTtnIQU0KNt8uP5EENjxBOkfjkAYqNleJXFG5tX3MR"
TWITTER_ACCESS_TOKEN = "3rJHI3EPzTtnIQU0KNt8uP5EENjxBOkfjkAYqNleJXFG5tX3MR"
TWITTER_ACCESS_SECRET = "3rJHI3EPzTtnIQU0KNt8uP5EENjxBOkfjkAYqNleJXFG5tX3MR"

# LinkedIn API credentials
LINKEDIN_ACCESS_TOKEN = "your-linkedin-access-token"
LINKEDIN_PERSON_URN = "urn:li:person:your-person-id"

def post_to_twitter(content):
    """Post to Twitter/X."""
    try:
        client = tweepy.Client(
            consumer_key=TWITTER_API_KEY,
            consumer_secret=TWITTER_API_SECRET,
            access_token=TWITTER_ACCESS_TOKEN,
            access_token_secret=TWITTER_ACCESS_SECRET
        )
        
        # Check if thread (multiple tweets separated by newlines)
        tweets = [t.strip() for t in content.split("\n\n") if t.strip()]
        
        if len(tweets) == 1:
            # Single tweet
            response = client.create_tweet(text=tweets[0][:280])
            return f"https://twitter.com/user/status/{response.data['id']}"
        
        # Thread
        prev_tweet_id = None
        last_id = None
        
        for tweet in tweets:
            tweet_text = tweet[:280]
            if prev_tweet_id:
                response = client.create_tweet(
                    text=tweet_text,
                    in_reply_to_tweet_id=prev_tweet_id
                )
            else:
                response = client.create_tweet(text=tweet_text)
            
            prev_tweet_id = response.data['id']
            last_id = response.data['id']
        
        return f"https://twitter.com/user/status/{last_id}"
        
    except Exception as e:
        return f"Error: {str(e)}"

def post_to_linkedin(content):
    """Post to LinkedIn."""
    try:
        url = "https://api.linkedin.com/v2/ugcPosts"
        
        headers = {
            "Authorization": f"Bearer {LINKEDIN_ACCESS_TOKEN}",
            "Content-Type": "application/json",
            "X-Restli-Protocol-Version": "2.0.0"
        }
        
        payload = {
            "author": LINKEDIN_PERSON_URN,
            "lifecycleState": "PUBLISHED",
            "specificContent": {
                "com.linkedin.ugc.ShareContent": {
                    "shareCommentary": {"text": content},
                    "shareMediaCategory": "NONE"
                }
            },
            "visibility": {
                "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
            }
        }
        
        response = requests.post(url, headers=headers, json=payload)
        
        if response.status_code == 201:
            post_id = response.headers.get("x-restli-id", "unknown")
            return f"https://www.linkedin.com/feed/update/{post_id}"
        else:
            return f"Error: {response.status_code} - {response.text}"
            
    except Exception as e:
        return f"Error: {str(e)}"

def publish_content(drafts_dir, platforms=None):
    """Publish content to specified platforms."""
    if platforms is None:
        platforms = ["twitter", "linkedin"]
    
    results = {}
    date_str = datetime.now().strftime("%Y-%m-%d")
    
    for platform in platforms:
        file_path = f"{drafts_dir}/{platform}-post.md"
        
        # Map file names
        if platform == "twitter":
            file_path = f"{drafts_dir}/x-post.md"
        
        if not os.path.exists(file_path):
            results[platform] = "File not found"
            continue
        
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
        
        if platform == "twitter":
            result = post_to_twitter(content)
        elif platform == "linkedin":
            result = post_to_linkedin(content)
        else:
            result = "Platform not supported"
        
        results[platform] = result
        
        # Log
        os.makedirs("published", exist_ok=True)
        with open(f"published/{date_str}-log.md", "a", encoding="utf-8") as f:
            f.write(f"- [{platform}] {result}\n")
    
    return results