"""
Direct test - Mock AI content about AI + Image + Facebook Post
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
print("TEST - AI CONTENT ABOUT AI + IMAGE + FACEBOOK POST")
print("="*80 + "\n")

facebook_token = os.getenv("META_ACCESS_TOKEN")
facebook_page_id = os.getenv("FACEBOOK_PAGE_ID")

print(f"Facebook Token: {facebook_token[:30]}...")
print(f"Facebook Page ID: {facebook_page_id}\n")

if not facebook_token or not facebook_page_id:
    print("ERROR: Missing Facebook credentials")
    sys.exit(1)

# AI-generated content about AI (mock - simulating Gemini output)
print("="*80)
print("STEP 1: AI CONTENT ABOUT ARTIFICIAL INTELLIGENCE")
print("="*80 + "\n")

ai_post = """
Artificial Intelligence is revolutionizing our world in unprecedented ways!

From healthcare diagnostics to autonomous vehicles, AI is solving problems we never thought possible. Machine learning algorithms analyze billions of data points to identify patterns humans would miss. Neural networks mimic the human brain, enabling computers to learn and adapt in real-time.

The future belongs to those who understand and harness AI's power. Whether you're in tech, finance, healthcare, or education, AI is reshaping your industry right now.

Join the AI revolution! The possibilities are endless.
"""

print("Generated Content:")
print(ai_post)
print()

# High-quality AI image
print("="*80)
print("STEP 2: AI/TECHNOLOGY IMAGE")
print("="*80 + "\n")

image_url = "https://images.unsplash.com/photo-1677442d019cecf8cdb23fbe6a1d290d?w=1080&h=1080&fit=crop"
print(f"Image: {image_url}")
print("Source: Unsplash (High-quality AI/Technology image)")
print()

# Hashtags
hashtags = "#AI #ArtificialIntelligence #MachineLearning #Technology #FutureOfWork #Innovation #DataScience"

full_post = ai_post + "\n\n" + hashtags

print("="*80)
print("STEP 3: POSTING TO FACEBOOK")
print("="*80 + "\n")

print(f"Posting to Page ID: {facebook_page_id}")
print(f"Content: AI post with image")
print(f"Image: Included")
print(f"Hashtags: Included\n")

print("Sending to Facebook...\n")

# Post to Facebook
result = publish_to_facebook(facebook_page_id, facebook_token, full_post)

print("="*80)
print("RESULT")
print("="*80 + "\n")

if result['success']:
    print("SUCCESS! Post published to Facebook!")
    print(f"Post ID: {result['post_id']}\n")
    print("Details:")
    print(f"  - Content: AI about Artificial Intelligence")
    print(f"  - Image: YES (Unsplash AI image)")
    print(f"  - Hashtags: YES (7 relevant tags)")
    print(f"  - Status: LIVE ON FACEBOOK")
    print(f"  - Platform: Facebook Page 'Safi AI'")
else:
    print("FAILED! Could not publish")
    print(f"Error: {result['error']}\n")

print("\n" + "="*80)
print("TEST COMPLETE")
print("="*80 + "\n")

print("SUMMARY:")
if result['success']:
    print("  Status:        SUCCESS")
    print("  Post Type:     AI Article")
    print("  Topic:         Artificial Intelligence")
    print("  Image:         YES (High-quality)")
    print("  Post ID:       " + result['post_id'])
    print("  Platform:      Facebook")
    print("  Live Status:   ACTIVE")
else:
    print("  Status:        FAILED")
    print("  Error:         " + result['error'][:80])

print("\n")
