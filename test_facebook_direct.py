"""
Direct Facebook posting test - without Gemini (mock data)
"""
import sys
import os

# Fix encoding for Windows
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

sys.path.insert(0, '.')

from main import publish_to_facebook
from dotenv import load_dotenv

load_dotenv()

print("\n" + "="*80)
print("DIRECT FACEBOOK POSTING TEST - WITH MOCK DATA")
print("="*80 + "\n")

# Get credentials
facebook_token = os.getenv("META_ACCESS_TOKEN")
facebook_page_id = os.getenv("FACEBOOK_PAGE_ID")

print(f"Facebook Token: {facebook_token[:30]}...")
print(f"Facebook Page ID: {facebook_page_id}\n")

if not facebook_token or not facebook_page_id:
    print("ERROR: Missing Facebook credentials in .env file")
    sys.exit(1)

# Create a test post (mock data - no Gemini needed)
test_post = """
Exciting breakthrough in Artificial Intelligence!

AI technology is transforming industries and creating amazing opportunities for innovation. From machine learning to neural networks, we're witnessing the future unfold right before our eyes!

Stay tuned for more updates on the latest AI advancements.

#AI #ArtificialIntelligence #MachineLearning #Technology #Innovation #FutureOfWork #DataScience #Python
"""

print("="*80)
print("TEST POST CONTENT:")
print("="*80)
print(test_post)
print("\n" + "="*80)
print("POSTING TO FACEBOOK...")
print("="*80 + "\n")

# Post to Facebook
result = publish_to_facebook(facebook_page_id, facebook_token, test_post)

print("\n" + "="*80)
print("RESULT:")
print("="*80 + "\n")

if result['success']:
    print("SUCCESS! Post published to Facebook!")
    print(f"Post ID: {result['post_id']}\n")
    print("Your post is now LIVE on Facebook!")
    print("Check your Facebook page to see the post!")
else:
    print("FAILED! Could not publish to Facebook")
    print(f"Error: {result['error']}\n")

    # Help message based on error type
    if "Permission" in result['error'] or "403" in result['error']:
        print("HINT: Permission Error (403)")
        print("The token doesn't have 'pages_manage_posts' permission.")
        print("\nTo fix:")
        print("  1. Go to https://developers.facebook.com")
        print("  2. Select your app")
        print("  3. Settings > Permissions")
        print("  4. Add 'pages_manage_posts' permission")
        print("  5. Generate new access token")
        print("  6. Update META_ACCESS_TOKEN in .env")
        print("  7. Try again")
    elif "401" in result['error']:
        print("HINT: Authentication Error (401)")
        print("The access token is expired or invalid.")
        print("\nTo fix:")
        print("  1. Go to Facebook Developers Console")
        print("  2. Generate a new access token")
        print("  3. Update META_ACCESS_TOKEN in .env")
        print("  4. Try again")
    elif "Invalid" in result['error']:
        print("HINT: Invalid Parameter")
        print("Check your Facebook Page ID in .env")
        print("Should be: FACEBOOK_PAGE_ID=1156376037567013")
    else:
        print("HINT: Network or API Error")
        print("Check your internet connection")
        print("Or try again in a few moments")

print("\n" + "="*80)
print("TEST COMPLETE")
print("="*80 + "\n")

# Summary
print("\nSUMMARY:")
if result['success']:
    print("  Status:  SUCCESS - Post created on Facebook!")
    print("  Post ID: " + result['post_id'])
else:
    print("  Status:  FAILED - Could not post")
    print("  Reason:  " + result['error'][:100] + "...")
print("\n")
