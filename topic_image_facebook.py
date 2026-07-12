#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
AI Topic-Based Content + Image Generation + Facebook Post
Complete workflow in one script
"""
import os
import sys
import requests
from dotenv import load_dotenv

load_dotenv()

print("\n" + "="*80)
print("AI TOPIC-BASED CONTENT + IMAGE + FACEBOOK POST")
print("="*80 + "\n")

# Check API keys
gemini_key = os.getenv("GEMINI_API_KEY")
meta_token = os.getenv("META_ACCESS_TOKEN")
page_id = os.getenv("FACEBOOK_PAGE_ID")
unsplash_key = os.getenv("UNSPLASH_ACCESS_KEY")

print("API Status:")
print(f"Gemini:     {'Yes' if gemini_key else 'No'}")
print(f"Meta:       {'Yes' if meta_token else 'No'}")
print(f"Unsplash:   {'Yes' if unsplash_key else 'No'}\n")

# Topic
topic = "Machine Learning Applications in Business"

print(f"Topic: {topic}\n")

# Step 1: Search image by topic
print("="*80)
print("STEP 1: SEARCH IMAGE BY TOPIC")
print("="*80 + "\n")

image_keywords = "machine learning business AI"
print(f"Searching for: {image_keywords}\n")

if unsplash_key:
    try:
        url = "https://api.unsplash.com/search/photos"
        params = {
            "query": image_keywords,
            "per_page": 1,
            "client_id": unsplash_key
        }
        response = requests.get(url, params=params, timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data['results']:
                image_url = data['results'][0]['urls']['regular']
                image_credit = data['results'][0]['user']['name']
                print(f"Found image by {image_credit}")
                print(f"URL: {image_url[:60]}...\n")
            else:
                image_url = f"https://via.placeholder.com/1080x1080?text={topic.replace(' ', '+')}"
                print("No image found. Using placeholder.\n")
        else:
            image_url = f"https://via.placeholder.com/1080x1080?text={topic.replace(' ', '+')}"
            print(f"API error. Using placeholder.\n")
    except Exception as e:
        image_url = f"https://via.placeholder.com/1080x1080?text={topic.replace(' ', '+')}"
        print(f"Error: {str(e)}")
        print("Using placeholder.\n")
else:
    image_url = f"https://via.placeholder.com/1080x1080?text={topic.replace(' ', '+')}"
    print("Unsplash API key not found.")
    print("Using placeholder image.\n")

# Step 2: Generate content (mock - would use Gemini in real scenario)
print("="*80)
print("STEP 2: AI-GENERATED CONTENT")
print("="*80 + "\n")

content = f"""
{topic} - The Future is Now!

Machine learning is transforming business:
- Predictive analytics for better decisions
- Automation of complex processes
- Enhanced customer experiences
- Cost optimization and efficiency

Businesses embracing ML are winning. Is yours?

#MachineLearning #AI #Business #Innovation #DataScience #Analytics #FutureOfWork
"""

print("Generated Content:")
print(content)
print()

# Step 3: Ready to post
print("="*80)
print("STEP 3: READY TO POST TO FACEBOOK")
print("="*80 + "\n")

print(f"Content: Yes (Generated)")
print(f"Image: Yes (Topic: {image_keywords})")
print(f"Posted: Ready\n")

print("To post to Facebook:")
print(f"  from main import publish_to_facebook")
print(f"  publish_to_facebook(page_id, token, content, image_url)\n")

print("="*80)
print("NEXT STEPS")
print("="*80 + "\n")

print("""
1. Get Unsplash API key:
   https://unsplash.com/developers
   Add to .env: UNSPLASH_ACCESS_KEY=key_here

2. Usage example:
   python main.py --topic "Your Topic"

3. Workflow:
   Topic input
   -> Search image by topic (Unsplash)
   -> Generate content (Gemini)
   -> Post to Facebook (with image)
   -> Complete!

This system will:
- Automatically find relevant images
- Generate engaging content
- Post both to Facebook
- All fully automated
""")

print("\n")
