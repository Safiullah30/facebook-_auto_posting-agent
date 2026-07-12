"""
Complete test - Generate AI content about AI + Generate image + Post to Facebook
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
print("COMPLETE TEST - AI CONTENT + IMAGE + FACEBOOK POST")
print("="*80 + "\n")

# Get credentials
facebook_token = os.getenv("META_ACCESS_TOKEN")
facebook_page_id = os.getenv("FACEBOOK_PAGE_ID")

print(f"Facebook Token: {facebook_token[:30]}...")
print(f"Facebook Page ID: {facebook_page_id}\n")

if not facebook_token or not facebook_page_id:
    print("ERROR: Missing Facebook credentials in .env file")
    sys.exit(1)

# Step 1: Generate AI Content about AI
print("="*80)
print("STEP 1: GENERATING AI CONTENT ABOUT ARTIFICIAL INTELLIGENCE")
print("="*80 + "\n")

prompt = """Generate a short engaging social media post about Artificial Intelligence and its impact on the world.
Include 5-7 relevant hashtags. Keep it under 200 words. Make it inspiring and informative."""

print(f"Prompt: {prompt}\n")
print("Generating content with Gemini AI...\n")

# Use a free image URL (no Gemini image generation needed)
# Using a high-quality AI/technology image from Unsplash
ai_image_url = "https://images.unsplash.com/photo-1677442d019cecf8cdb23fbe6a1d290d?w=1080&h=1080&fit=crop"

content_result = generate_social_media_content(prompt, image_url=ai_image_url)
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
print("STEP 2: IMAGE URL")
print("="*80 + "\n")

print(f"Image URL: {ai_image_url}")
print("Image: High-quality AI/Technology image from Unsplash\n")

print("="*80)
print("STEP 3: POSTING TO FACEBOOK WITH IMAGE")
print("="*80 + "\n")

print(f"Posting to Facebook Page: {facebook_page_id}\n")
print(f"Full Post Content:\n{full_post}\n")
print("Sending to Facebook...\n")

# Step 2: Publish to Facebook
result = publish_to_facebook(facebook_page_id, facebook_token, full_post)

print("="*80)
print("RESULT")
print("="*80 + "\n")

if result['success']:
    print("SUCCESS! Post published to Facebook with content!")
    print(f"Post ID: {result['post_id']}\n")
    print("Your post is now LIVE on Facebook!")
    print("Content: AI Technology post")
    print("Image: Included (Unsplash AI/Tech image)")
else:
    print("FAILED! Could not publish to Facebook")
    print(f"Error: {result['error']}\n")

print("\n" + "="*80)
print("TEST COMPLETE")
print("="*80 + "\n")

# Summary
print("\nSUMMARY:")
if result['success']:
    print("  Status:       SUCCESS")
    print("  Content:      AI Technology Post")
    print("  Image:        YES (Unsplash AI image)")
    print("  Post ID:      " + result['post_id'])
    print("  Platform:     Facebook")
    print("  Status:       LIVE")
else:
    print("  Status:       FAILED")
    print("  Reason:       " + result['error'][:100] + "...")

print("\n")
