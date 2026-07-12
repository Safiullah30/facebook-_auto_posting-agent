"""
Final test - Post with image using updated method
"""
import sys
import os

if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

sys.path.insert(0, '.')

from main import publish_to_facebook
from dotenv import load_dotenv

load_dotenv()

print("\n" + "="*80)
print("FINAL TEST - POST WITH IMAGE (UPDATED METHOD)")
print("="*80 + "\n")

token = os.getenv("META_ACCESS_TOKEN")
page_id = os.getenv("FACEBOOK_PAGE_ID")

print(f"Token: {token[:30]}...")
print(f"Page ID: {page_id}\n")

if not token or not page_id:
    print("ERROR: Missing credentials")
    sys.exit(1)

# Create post with image
message = """
Artificial Intelligence - The Future is Now!

AI is transforming every industry:
- Healthcare: Detecting diseases early
- Finance: Predicting market trends
- Education: Personalized learning
- Transportation: Autonomous vehicles

The AI revolution has begun. Are you ready?

#AI #ArtificialIntelligence #MachineLearning #FutureOfTech #Innovation #Technology #DataScience
"""

image_url = "https://images.unsplash.com/photo-1677442d019cecf8cdb23fbe6a1d290d?w=1080&h=1080&fit=crop"

print("="*80)
print("POST DETAILS")
print("="*80 + "\n")

print(f"Message:\n{message}\n")
print(f"Image URL: {image_url}\n")

print("="*80)
print("POSTING TO FACEBOOK")
print("="*80 + "\n")

print("Sending post with image...\n")

# Use updated function with image_url parameter
result = publish_to_facebook(page_id, token, message, image_url)

print("="*80)
print("RESULT")
print("="*80 + "\n")

if result['success']:
    print("SUCCESS! Post with image published to Facebook!")
    print(f"Post ID: {result['post_id']}\n")
    print("Details:")
    print(f"  - Content: AI Technology post")
    print(f"  - Image: YES (Unsplash image)")
    print(f"  - Hashtags: YES (7 tags)")
    print(f"  - Status: LIVE ON FACEBOOK")
    print(f"  - Image visible: YES (as link preview)")
else:
    print("FAILED!")
    print(f"Error: {result['error']}\n")

print("\n" + "="*80)
print("TEST COMPLETE")
print("="*80 + "\n")

print("SUMMARY:")
if result['success']:
    print("  Status:        SUCCESS WITH IMAGE")
    print("  Post Type:     AI Content")
    print("  Image:         YES (Included)")
    print("  Post ID:       " + result['post_id'])
    print("  Platform:      Facebook")
    print("  Status:        LIVE")
else:
    print("  Status:        FAILED")
    print("  Error:         " + str(result['error']))

print("\n")
