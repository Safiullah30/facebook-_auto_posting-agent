"""
Test script to verify the complete flow without API quota issues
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

# Test with mock data
print("\n" + "="*80)
print("TESTING FACEBOOK PUBLISHING FUNCTION")
print("="*80 + "\n")

# Test data
test_post = """
Exciting News About AI and Technology!

Artificial Intelligence is revolutionizing how we work and live. From machine learning models to natural language processing, the possibilities are endless!

#AI #Technology #MachineLearning #Innovation #FutureOfTech #ArtificialIntelligence #Python #DataScience
"""

print("Test Data:")
print(f"Post Content:\n{test_post}\n")

# Get credentials from .env
facebook_page_id = os.getenv("FACEBOOK_PAGE_ID")
meta_access_token = os.getenv("META_ACCESS_TOKEN")

print(f"Facebook Page ID: {facebook_page_id}")
print(f"Meta Access Token: {meta_access_token[:30]}...\n")

if not facebook_page_id or not meta_access_token:
    print("ERROR: Facebook credentials not configured in .env")
    sys.exit(1)

# Test the Facebook publishing function
print("Attempting to publish to Facebook...\n")
result = publish_to_facebook(facebook_page_id, meta_access_token, test_post)

print("\n" + "="*80)
print("RESULT:")
print("="*80)
print(f"Success: {result['success']}")
print(f"Post ID: {result.get('post_id', 'N/A')}")
print(f"Error: {result.get('error', 'None')}")
print("="*80 + "\n")

if result['success']:
    print("SUCCESS: FACEBOOK PUBLISHING WORKED!")
    print(f"Post ID: {result['post_id']}")
    print("\nYour content has been successfully posted to Facebook!")
else:
    print("FAILED: FACEBOOK PUBLISHING ENCOUNTERED AN ERROR")
    print(f"Error: {result['error']}")
    print("\nNote: If it's an authentication error, check your Facebook credentials.")
    print("If it's a network error, check your internet connection.")

print("\n" + "="*80)
print("TEST COMPLETE")
print("="*80 + "\n")
