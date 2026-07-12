"""
Complete end-to-end test - Generate content and post to Facebook
"""
import sys
import os

# Fix encoding for Windows
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

sys.path.insert(0, '.')

from main import generate_social_media_content, publish_to_facebook
from dotenv import load_dotenv

load_dotenv()

print("\n" + "="*80)
print("COMPLETE END-TO-END TEST - GENERATE & POST TO FACEBOOK")
print("="*80 + "\n")

# Get credentials
gemini_key = os.getenv("GEMINI_API_KEY")
facebook_token = os.getenv("META_ACCESS_TOKEN")
facebook_page_id = os.getenv("FACEBOOK_PAGE_ID")

print(f"Gemini API Key: {gemini_key[:20]}...")
print(f"Facebook Token: {facebook_token[:30]}...")
print(f"Facebook Page ID: {facebook_page_id}\n")

if not all([gemini_key, facebook_token, facebook_page_id]):
    print("ERROR: Missing credentials in .env file")
    sys.exit(1)

# Step 1: Generate Content
print("="*80)
print("STEP 1: GENERATING CONTENT WITH GEMINI AI")
print("="*80 + "\n")

prompt = "Generate a short engaging social media post about AI technology and 5 hashtags. Keep it under 200 words."
default_image_url = "https://via.placeholder.com/1080x1080?text=AI+Technology"

print(f"Prompt: {prompt}\n")
print("Generating content...\n")

content_result = generate_social_media_content(prompt, image_url=default_image_url)
post_content = content_result.get("post_content", "")
hashtags = content_result.get("hashtags", "")

print(f"Generated Post Content:\n{post_content}\n")
print(f"Generated Hashtags: {hashtags}\n")

if not post_content:
    print("ERROR: Failed to generate content from Gemini")
    print("(This might be due to API quota. Try again in a few seconds.)\n")
    sys.exit(1)

# Combine post and hashtags
full_post = f"{post_content}\n\n{hashtags}"

print("="*80)
print("STEP 2: POSTING TO FACEBOOK")
print("="*80 + "\n")

print(f"Posting to Facebook Page: {facebook_page_id}\n")
print(f"Post Content:\n{full_post}\n")
print("Sending to Facebook...\n")

# Step 2: Publish to Facebook
result = publish_to_facebook(facebook_page_id, facebook_token, full_post)

print("="*80)
print("RESULT")
print("="*80 + "\n")

if result['success']:
    print("SUCCESS! Post published to Facebook!")
    print(f"Post ID: {result['post_id']}\n")
    print("Your post is now live on Facebook!")
else:
    print("FAILED! Could not publish to Facebook")
    print(f"Error: {result['error']}\n")

    # Help message
    if "Permission" in result['error'] or "403" in result['error']:
        print("HINT: This is a permission error.")
        print("To fix:")
        print("  1. Go to https://developers.facebook.com")
        print("  2. Generate a new access token with:")
        print("     - pages_manage_posts")
        print("     - pages_read_engagement")
        print("  3. Update META_ACCESS_TOKEN in .env")
        print("  4. Try again")
    elif "401" in result['error']:
        print("HINT: This is an authentication error.")
        print("The access token might be expired or invalid.")
        print("Generate a new token from Facebook Developers.")
    else:
        print("HINT: Check your internet connection or API status.")

print("\n" + "="*80)
print("TEST COMPLETE")
print("="*80 + "\n")
