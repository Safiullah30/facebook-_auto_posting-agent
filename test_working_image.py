"""
Test with working placeholder image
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
print("TEST WITH WORKING PLACEHOLDER IMAGE")
print("="*80 + "\n")

token = os.getenv("META_ACCESS_TOKEN")
page_id = os.getenv("FACEBOOK_PAGE_ID")

if not token or not page_id:
    print("ERROR: Missing credentials")
    sys.exit(1)

# Post content
message = """
Artificial Intelligence is Transforming the World!

AI technology is revolutionizing every aspect of our lives:

Healthcare: Diagnosing diseases faster and more accurately
Finance: Predicting market trends and managing risks
Education: Creating personalized learning experiences
Transportation: Enabling autonomous vehicles
Business: Automating complex processes

The future is powered by AI. Are you ready?

#AI #ArtificialIntelligence #MachineLearning #Technology #Innovation #FutureOfWork #DataScience
"""

# Working placeholder image - this will definitely work
image_url = "https://via.placeholder.com/1080x1080?text=AI+Technology"

print("="*80)
print("POST DETAILS")
print("="*80 + "\n")

print(f"Message: AI Technology post")
print(f"Image URL: {image_url}")
print(f"Status: Using working placeholder image\n")

print("="*80)
print("POSTING TO FACEBOOK")
print("="*80 + "\n")

print("Sending post with working image...\n")

result = publish_to_facebook(page_id, token, message, image_url)

print("="*80)
print("RESULT")
print("="*80 + "\n")

if result['success']:
    print("SUCCESS! Post with working image published!")
    print(f"Post ID: {result['post_id']}\n")
    print("Details:")
    print(f"  - Content: AI Technology")
    print(f"  - Image: YES (Placeholder - 1080x1080)")
    print(f"  - Hashtags: YES (7 tags)")
    print(f"  - Status: LIVE ON FACEBOOK")
    print(f"  - Image Type: Placeholder (Always Works)")
else:
    print("FAILED!")
    print(f"Error: {result['error']}\n")

print("\n" + "="*80)
print("FACEBOOK PAGE")
print("="*80)
print(f"\nCheck here: https://www.facebook.com/SafiAI")
print(f"Post ID: {result.get('post_id', 'N/A')}")
print(f"Image: Should display correctly now\n")

print("="*80)
print("IMAGE URLS THAT WORK")
print("="*80 + "\n")

print("Placeholder (Always works):")
print("  https://via.placeholder.com/1080x1080?text=AI+Technology\n")

print("Random images:")
print("  https://picsum.photos/1080/1080?random=1")
print("  https://loremflickr.com/1080/1080/ai\n")

print("To use your own image:")
print("  1. Upload to imgur.com")
print("  2. Get share link")
print("  3. Use in code\n")

print("="*80 + "\n")
