"""
Direct native image upload - Simple method
"""
import requests
import os
from dotenv import load_dotenv
from io import BytesIO
from PIL import Image

load_dotenv()

token = os.getenv("META_ACCESS_TOKEN")
page_id = os.getenv("FACEBOOK_PAGE_ID")

print("\n" + "="*80)
print("DIRECT NATIVE IMAGE UPLOAD TO FACEBOOK")
print("="*80 + "\n")

print(f"Token: {token[:30]}...")
print(f"Page ID: {page_id}\n")

if not token or not page_id:
    print("ERROR: Missing credentials")
    exit(1)

# Message
message = """
Artificial Intelligence - Shaping Our Future!

AI is revolutionizing:
- Healthcare Diagnostics
- Financial Forecasting
- Education Personalization
- Autonomous Vehicles

Join the AI revolution today!

#AI #ArtificialIntelligence #MachineLearning #Technology #Innovation #FutureOfTech #DataScience
"""

print("="*80)
print("Creating and uploading native image post")
print("="*80 + "\n")

try:
    # Create a simple image using PIL
    print("Creating image...\n")

    img = Image.new('RGB', (1080, 1080), color='#1f77b4')

    # Save to bytes
    img_bytes = BytesIO()
    img.save(img_bytes, format='PNG')
    img_bytes.seek(0)

    print("Image created successfully\n")

    # Method: Use /photos endpoint for native image post
    url = f"https://graph.facebook.com/v19.0/{page_id}/photos"

    files = {
        'source': ('image.png', img_bytes, 'image/png')
    }

    data = {
        'caption': message,
        'access_token': token
    }

    print("Uploading to Facebook (native image post)...\n")

    response = requests.post(url, files=files, data=data, timeout=10)
    result = response.json()

    print("="*80)
    print("RESULT")
    print("="*80 + "\n")

    if "error" in result:
        error = result['error']
        print(f"Error: {error.get('message', 'Unknown')}\n")
        print(f"Code: {error.get('code', 'N/A')}\n")
    else:
        photo_id = result.get('id', 'N/A')
        print("SUCCESS! Native image uploaded!")
        print(f"Photo ID: {photo_id}\n")
        print("Details:")
        print(f"  - Type: Native image post (not link)")
        print(f"  - Caption: Included with hashtags")
        print(f"  - Status: LIVE ON FACEBOOK")
        print(f"  - Display: Full image (not thumbnail)\n")

except Exception as e:
    print(f"Error: {type(e).__name__}")
    print(f"Message: {str(e)}\n")

print("="*80)
print("ABOUT NATIVE IMAGE POSTS")
print("="*80 + "\n")

print("""
Native Image Post = Direct image upload (like regular Facebook photos)

How it works:
1. Create/prepare image file
2. Upload via /photos endpoint
3. Add caption/message
4. Image appears as native post (full size, not thumbnail)

Advantages:
- Full resolution image
- Better appearance
- More engagement
- Looks like regular Facebook photo

In your agent:
- Download image or create from URL
- Upload via Facebook Photos API
- Add caption
- Post goes live as native image
""")

print("\n")
