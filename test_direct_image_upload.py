"""
Upload image directly to Facebook (Native image, not link preview)
"""
import requests
import os
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("META_ACCESS_TOKEN")
page_id = os.getenv("FACEBOOK_PAGE_ID")

print("\n" + "="*80)
print("DIRECT IMAGE UPLOAD TO FACEBOOK")
print("="*80 + "\n")

print(f"Token: {token[:30]}...")
print(f"Page ID: {page_id}\n")

if not token or not page_id:
    print("ERROR: Missing credentials")
    exit(1)

# Message
message = """
Artificial Intelligence - Shaping Our Future!

AI is revolutionizing the world:
- Faster Healthcare
- Smarter Finance
- Better Education
- Autonomous Vehicles

Join the AI revolution!

#AI #ArtificialIntelligence #MachineLearning #Technology #Innovation #FutureOfTech
"""

# Method 1: Upload image file directly
print("="*80)
print("METHOD 1: Upload Image File Directly")
print("="*80 + "\n")

# Download placeholder image first
image_url = "https://via.placeholder.com/1080x1080?text=AI+Technology"
print(f"Downloading image from: {image_url}\n")

try:
    img_response = requests.get(image_url, timeout=10)
    if img_response.status_code == 200:
        print("Image downloaded successfully\n")

        # Save temporarily
        temp_file = "/tmp/ai_post_image.png"
        with open(temp_file, 'wb') as f:
            f.write(img_response.content)
        print(f"Image saved to: {temp_file}\n")

        # Upload to Facebook
        url = f"https://graph.facebook.com/v19.0/{page_id}/photos"

        files = {
            'source': open(temp_file, 'rb')
        }

        data = {
            'caption': message,
            'access_token': token
        }

        print("Uploading to Facebook...\n")
        response = requests.post(url, files=files, data=data, timeout=10)
        result = response.json()

        if "error" in result:
            print(f"Error: {result['error'].get('message', 'Unknown')}\n")
        else:
            print("SUCCESS! Image uploaded directly!")
            print(f"Photo ID: {result.get('id', 'N/A')}\n")
            print("Details:")
            print(f"  - Image: Uploaded directly (native)")
            print(f"  - Caption: Included")
            print(f"  - Status: LIVE ON FACEBOOK")
            print(f"  - Type: Native image post (not link)\n")
    else:
        print(f"Failed to download image: {img_response.status_code}\n")

except Exception as e:
    print(f"Error: {str(e)}\n")

# Method 2: Alternative - Use page videos endpoint (supports images too)
print("="*80)
print("METHOD 2: Using /feed with file upload")
print("="*80 + "\n")

try:
    img_response = requests.get(image_url, timeout=10)
    if img_response.status_code == 200:
        temp_file = "/tmp/ai_post_image2.png"
        with open(temp_file, 'wb') as f:
            f.write(img_response.content)

        url = f"https://graph.facebook.com/v19.0/{page_id}/feed"

        files = {
            'picture': open(temp_file, 'rb')
        }

        data = {
            'message': message,
            'access_token': token
        }

        print("Uploading with picture parameter...\n")
        response = requests.post(url, files=files, data=data, timeout=10)
        result = response.json()

        if "error" in result:
            print(f"Error: {result['error'].get('message', 'Unknown')}\n")
        else:
            print("SUCCESS! Direct image upload!")
            print(f"Post ID: {result.get('id', 'N/A')}\n")

except Exception as e:
    print(f"Error: {str(e)}\n")

print("="*80)
print("SUMMARY")
print("="*80 + "\n")

print("""
For DIRECT IMAGE UPLOAD (not link preview):

1. Use /photos endpoint:
   - Better for single images
   - Native Facebook image post
   - Best quality

2. Use /feed with 'picture' parameter:
   - Can include caption
   - Direct image upload
   - Also native format

Key difference:
- Link: Shows thumbnail (preview)
- Direct: Shows full image (native post)

To use in production:
- Download/prepare image file
- Upload via /photos or /feed with files parameter
- Image will appear as native post
""")

print("\n")
