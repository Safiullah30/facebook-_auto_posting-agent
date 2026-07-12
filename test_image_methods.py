"""
Test with proper image posting to Facebook
"""
import sys
import os

if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import requests
from dotenv import load_dotenv

load_dotenv()

print("\n" + "="*80)
print("FACEBOOK POST WITH IMAGE - PROPER METHOD")
print("="*80 + "\n")

token = os.getenv("META_ACCESS_TOKEN")
page_id = os.getenv("FACEBOOK_PAGE_ID")

print(f"Token: {token[:30]}...")
print(f"Page ID: {page_id}\n")

if not token or not page_id:
    print("ERROR: Missing credentials")
    sys.exit(1)

# Test 1: Post with message only
print("="*80)
print("TEST 1: Post with Message + Image URL")
print("="*80 + "\n")

message = """
AI ke bare mein interesting post!

Artificial Intelligence is revolutionizing our world. From machine learning to neural networks, AI is solving impossible problems.

Join the AI revolution!

#AI #ArtificialIntelligence #MachineLearning #Technology #Innovation
"""

image_url = "https://images.unsplash.com/photo-1677442d019cecf8cdb23fbe6a1d290d?w=1080&h=1080&fit=crop"

print(f"Message: {message[:100]}...\n")
print(f"Image URL: {image_url}\n")

# Method 1: Post with image URL in message
print("Attempting to post with image URL...\n")

url = f"https://graph.facebook.com/v19.0/{page_id}/feed"
params = {
    "message": message,
    "link": image_url,
    "access_token": token
}

try:
    response = requests.post(url, data=params, timeout=10)
    data = response.json()

    if "error" in data:
        print(f"Method 1 Error: {data['error'].get('message', 'Unknown')}\n")
    else:
        print(f"SUCCESS - Method 1!")
        print(f"Post ID: {data.get('id', 'N/A')}\n")
except Exception as e:
    print(f"Error: {str(e)}\n")

# Test 2: Try with picture parameter
print("="*80)
print("TEST 2: Post with Picture Parameter")
print("="*80 + "\n")

params2 = {
    "message": message,
    "picture": image_url,
    "access_token": token
}

print("Attempting with picture parameter...\n")

try:
    response = requests.post(url, data=params2, timeout=10)
    data = response.json()

    if "error" in data:
        print(f"Method 2 Error: {data['error'].get('message', 'Unknown')}\n")
    else:
        print(f"SUCCESS - Method 2!")
        print(f"Post ID: {data.get('id', 'N/A')}\n")
except Exception as e:
    print(f"Error: {str(e)}\n")

# Test 3: Simple post with just message (what's working)
print("="*80)
print("TEST 3: Simple Text Post (Known Working)")
print("="*80 + "\n")

simple_message = message + "\n\n[Image: " + image_url + "]"

params3 = {
    "message": simple_message,
    "access_token": token
}

print("Posting simple text...\n")

try:
    response = requests.post(url, data=params3, timeout=10)
    data = response.json()

    if "error" in data:
        print(f"Error: {data['error'].get('message', 'Unknown')}\n")
    else:
        print(f"SUCCESS!")
        print(f"Post ID: {data.get('id', 'N/A')}\n")
        print("Note: Image URL included in text\n")
except Exception as e:
    print(f"Error: {str(e)}\n")

print("="*80)
print("ANALYSIS")
print("="*80 + "\n")

print("""
FINDINGS:

1. Facebook Graph API /feed endpoint accepts:
   - message (text content)
   - link (URL to share)
   - picture (image URL)
   - But image display depends on permissions

2. For full image posting, you need:
   - pages_read_engagement permission
   - pages_manage_posts permission
   - Proper image URL (must be accessible)

3. Current workaround:
   - Include image URL in the message text
   - Facebook will show preview if URL is valid

4. For native image upload:
   - Need to upload image file first
   - Get image ID from Facebook
   - Then post with image ID
   - This requires different API method

RECOMMENDATION:
- Use image URL in message text (currently working)
- Or upgrade to Instagram (better image support)
- Or use pages API with native upload
""")

print("\n")
